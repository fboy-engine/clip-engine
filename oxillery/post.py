"""Post what you approved on the Oxillery page. One approved row = one post attempt, ever.

Sheet tab "Oxillery": clip, account, state, link, approved_utc, posted_utc, note, submitted.
States: APPROVED (written by the page) -> POSTING -> POSTED | FAILED | UNCERTAIN | POSTED_ERROR.
FAILED, UNCERTAIN, POSTED_ERROR (and a left-over POSTING) STOP all posting until you press "I checked" on the page.
Nothing is ever retried: every request is sent exactly once."""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from calendar import timegm

from campaign_lib import composio, ig_composio

from . import edit

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STOP = ("POSTING", "FAILED", "UNCERTAIN", "POSTED_ERROR")
USED = ("POSTING", "POSTED", "UNCERTAIN", "POSTED_ERROR", "SEEN_UNCERTAIN")      # a clip here can never go out again
LIVE = USED                                                                      # these count against timers and caps
NAME_RE = re.compile(r"^ox-[A-Za-z0-9_-]+\.mp4$")
POOL = "https://github.com/%s/releases/download/oxillery-pool/" % os.environ.get("GITHUB_REPOSITORY", "fboy-engine/clip-engine")
COMMENT = "INSTAGRAM_POST_IG_MEDIA_COMMENTS"


def config():
    with open(os.path.join(HERE, "campaigns", "oxillery", "config.json")) as f:
        return json.load(f)


def stamp(t):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


def parse(s):
    try:
        return timegm(time.strptime(str(s)[:19], "%Y-%m-%dT%H:%M:%S"))
    except ValueError:
        return None


def rows_of(values):
    return [dict(zip(("clip", "account", "state", "link", "approved", "posted", "note"),
                     [str(c).strip() for c in list(r) + [""] * 7]), n=i + 1) for i, r in enumerate(values) if i > 0]


def decide(rows, cfg, now):
    """(action, row, reason). action: "idle", "halt", "refuse", "wait" or "post"."""
    bad = next((r for r in rows if r["state"] in STOP), None)
    if bad:
        return "halt", bad, "stopped by row %d (%s)" % (bad["n"], bad["state"])
    row = next((r for r in rows if r["state"] == "APPROVED"), None)
    if row is None:
        return "idle", None, ""
    if not NAME_RE.match(row["clip"]):
        return "refuse", row, "bad clip name"
    if row["account"] not in cfg["accounts"]:
        return "refuse", row, "unknown account"
    if any(r["clip"] == row["clip"] and r["state"] in USED for r in rows):
        return "refuse", row, "clip already used"
    approved = parse(row["approved"])
    if approved is None or now - approved > 3600:
        return "refuse", row, "approval older than 1 hour, approve again"
    times = [parse(r["posted"]) or parse(r["approved"]) or now for r in rows
             if r["account"] == row["account"] and r["state"] in LIVE]
    if times and now - max(times) < cfg["gap_hours"] * 3600:
        return "refuse", row, "account timer still running"
    if sum(now - t < 86400 for t in times) >= cfg["max_per_day"]:
        return "refuse", row, "daily limit for this account"
    return "post", row, ""


class OneShot(composio.Client):
    """Composio client for one named Instagram account. Unlike the base client it never retries a request."""

    def _call(self, method, path, body=None, timeout=360):
        req = urllib.request.Request(composio.BASE + path, data=None if body is None else json.dumps(body).encode(),
                                     method=method, headers={"x-api-key": self.api_key, "Content-Type": "application/json",
                                                             "User-Agent": "oxillery/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode() or "{}")
        except urllib.error.HTTPError as e:
            raise composio.ComposioError("HTTP %s: %s" % (e.code, composio.scrub(e.read().decode(errors="replace"), self.api_key)[:300]))


def publish(client, username, url, caption, sleep=time.sleep):
    """Returns (state, link, note). Never raises."""
    find = composio.find_key
    try:
        me = client.execute(ig_composio.WHOAMI, {"ig_user_id": "me", "fields": "id,username"})
        uid = str(find(me, "id") or "")
        if str(find(me, "username")) != username or not uid:
            return "FAILED", "", "connection is %s, not %s" % (find(me, "username"), username)
        cid = find(client.execute(ig_composio.CREATE, {"ig_user_id": uid, "video_url": url, "caption": caption,
                                                       "media_type": "REELS", "share_to_feed": True}), "id")
        if not cid:
            return "FAILED", "", "no container id"
    except Exception as e:
        return "FAILED", "", "before publish: %s" % str(e)[:200]
    try:
        mid = find(client.execute(ig_composio.PUBLISH, {"ig_user_id": uid, "creation_id": str(cid), "max_wait_seconds": 300}), "id")
    except Exception as e:
        return "UNCERTAIN", "", "publish: %s" % str(e)[:200]
    if not mid:
        return "UNCERTAIN", "", "publish gave no media id"
    link = ""
    for _ in range(4):                                  # reading the link back is safe to repeat
        try:
            link = str(find(client.execute(ig_composio.GET_MEDIA, {"ig_media_id": str(mid), "fields": "id,permalink"}), "permalink") or "")
        except Exception:
            pass
        if ig_composio.PERMALINK.match(link):
            break
        sleep(5)
    if not ig_composio.PERMALINK.match(link):
        return "UNCERTAIN", "", "published (media %s) but no link" % mid
    try:
        client.execute(COMMENT, {"ig_media_id": str(mid), "message": caption[:300]})
    except Exception as e:
        return "POSTED_ERROR", link, "posted, but the comment failed: %s" % str(e)[:200]
    return "POSTED", link, "comment added; pin it by hand (Instagram's API cannot pin)"


def pool_index():
    with urllib.request.urlopen(POOL + "index.json", timeout=60) as r:
        return {i["name"]: i for i in json.loads(r.read().decode())}


def run(sheets=None, cfg=None, make_client=None, index=pool_index, resolve=ig_composio.resolve_url, now=None, log=print):
    cfg = cfg or config()
    sheets = sheets or composio.Client()
    now = now or time.time()
    sid, tab = cfg["sheet_id"], cfg["tab"]
    try:
        data = sheets.execute("GOOGLESHEETS_BATCH_GET", {"spreadsheet_id": sid, "ranges": ["%s!A1:H500" % tab]})
    except composio.ComposioError as e:
        log("OX no tab yet or sheet unreadable: %s" % str(e)[:100])
        return "no-tab"
    values = (composio.find_key(data, "valueRanges") or [{}])[0].get("values") or []
    action, row, why = decide(rows_of(values), cfg, now)
    if action in ("idle", "halt"):
        log("OX %s %s" % (action, why))
        return action

    def write(state, link="", posted="", note=""):
        sheets.execute("GOOGLESHEETS_UPDATE_VALUES_BATCH", {"spreadsheet_id": sid, "valueInputOption": "RAW", "data": [
            {"range": "%s!C%d:D%d" % (tab, row["n"], row["n"]), "values": [[state, link]]},
            {"range": "%s!F%d:G%d" % (tab, row["n"], row["n"]), "values": [[posted, note]]}]})

    if action == "refuse":
        write("REFUSED", note=why)
        log("OX refused: " + why)
        return "refused"
    try:                                                # nothing has touched Instagram yet
        item = index()[row["clip"]]
        caption = edit.post_caption(item["hook"])
        url = resolve(POOL + row["clip"])
    except Exception as e:
        write("REFUSED", note="clip not available in the pool (%s)" % type(e).__name__)
        return "refused"
    write("POSTING")                                    # intent first: a crash from here halts, it never re-posts
    make_client = make_client or (lambda acc: OneShot(toolkit="instagram", account_id=acc))
    state, link, note = publish(make_client(cfg["accounts"][row["account"]]), row["account"], url, caption)
    write(state, link, stamp(time.time()), note)
    log("OX %s %s %s" % (state, row["account"], note))
    return state


if __name__ == "__main__":
    run()
    sys.exit(0)
