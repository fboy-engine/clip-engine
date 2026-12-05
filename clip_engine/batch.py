"""Batch over the whole stream and the short clips: plan the windows, then collect every result. Stdlib only.

python -m clip_engine.batch finds   -> matrix of find jobs
python -m clip_engine.batch renders -> matrix of render jobs from the find artifacts
python -m clip_engine.batch summary -> results.json + RESULTS.md from the render artifacts and the run's jobs
Every render is a dry run through clip.yml. No gate lives here: this file only chooses windows and reads logs.
"""
import argparse
import json
import os
import re
import sys
import urllib.request

VOD = "https://m.twitch.tv/videos/2934045907"
VOD_LEN = 3772
SECTIONS = [(0, 600), (600, 1200), (1200, 1800), (1800, 2400), (2100, 2700), (2400, 3000), (3000, 3600), (3172, VOD_LEN)]
SRC = os.environ.get("BATCH_SRC", "").strip()      # another stream of the same campaign: its own sections, records and results
if SRC:
    VOD = f"https://m.twitch.tv/videos/{SRC}"
    VOD_LEN = int(os.environ.get("BATCH_LEN") or 0)
    if VOD_LEN < 60:
        raise SystemExit("BATCH_SRC needs BATCH_LEN (the stream length in seconds)")
    SECTIONS = [(a, min(a + 600, VOD_LEN)) for a in range(0, VOD_LEN, 600)]      # the whole stream, 10 min at a time
SSUF = f"_v{SRC}" if SRC else ""
CAMPAIGN = "campaigns/lauren-hamden/campaign.json"
PAD, MIN_WINDOW, TOP = 14, 54, 5
PICKS = os.environ.get("BATCH_PICKS") == "1"          # picks mode: render the scenes a person listed (picks file), levels 0 -> 7, stop at first pass
PICKS_FILE = f"campaigns/lauren-hamden/picks{SSUF}.json"          # [{"id","start","end","cam":"A|B|auto|x0,y0,x1,y1","note"}] absolute stream seconds
CAM_LAYOUTS = {"A": "0.757,0,1,0.42", "B": "0.679,0,1,0.393"}     # stream 2: borderless top-right cam, one person / two people
REGRESSION = {"tag": "regression", "source": "stream 2465-2519 s (known passing window)", "url": VOD,
              "start_sec": "2100", "end_sec": "2700", "render_start": "365", "render_end": "419",
              "dense_cut": True, "cam_rect": ""}


def _round():
    try:
        return int(os.environ.get("BATCH_ROUND", "0") or 0)
    except ValueError:
        return 0


def pick_window(p, level, duration=None):
    """The window for one pick at one level. Each level reshapes it so a cut-planner miss gets a different cut space.
    A pick with "exact": true starts AT the given second (never earlier) and only grows later / shifts later per level, capped at "cap";
    otherwise it is padded both sides. Variants only change where the planner may look; every gate and boundary still applies."""
    a, b = float(p["start"]), float(p["end"])
    lv = level % 8
    if p.get("exact"):
        length = [70, 90, 70, 110, 80, 120, 90, 130][lv]
        shift = [0, 0, 4, 0, 8, 0, 12, 0][lv]
        a = a + shift
        b = a + length
        if p.get("cap"):
            b = min(b, float(p["cap"]))
        if duration and b > duration:
            b = duration
        return int(a), int(b * 10) / 10
    pad, minw, shift = [(14, 54, 0), (24, 90, 0), (14, 60, -8), (14, 60, 8), (30, 110, 0), (20, 80, -15), (20, 80, 15), (40, 130, 0)][lv]
    a, b = a - pad + shift, b + pad + shift
    if b - a < minw:
        e = (minw - (b - a)) / 2
        a, b = a - e, b + e
    if a < 0:
        a, b = 0, b - a
    if duration and b > duration:
        a, b = max(0, a - (b - duration)), duration
    return int(a), int(b * 10) / 10


def pick_cams(p):
    c = str(p.get("cam", "auto")).strip()
    if c.upper() in ("AUTO", ""):
        return [CAM_LAYOUTS["A"], CAM_LAYOUTS["B"]] if SRC else [""]      # borderless cam: a wrong rect fails the face check, the right one passes
    return [CAM_LAYOUTS.get(c.upper(), c)]


def pick_jobs(picks, level, vod_len, passed):
    """Render jobs for the picks that have not passed yet at an earlier level (one job per cam rect to try)."""
    jobs = []
    for p in picks:
        if p["id"] in passed:
            continue
        a, b = pick_window(p, level, vod_len)
        for k, cam in enumerate(pick_cams(p)):
            tag = f"p{p['id']}-c{k}" + (f"-L{level}" if level else "")
            jobs.append({"tag": tag, "source": f"stream {a:g}-{b:g} s", "url": VOD, "start_sec": str(a), "end_sec": _num(b),
                         "render_start": "0", "render_end": _num(b - a), "dense_cut": True, "cam_rect": cam, "pick": p["id"]})
    return jobs


def finds(campaign, rnd=None):
    rnd = _round() if rnd is None else rnd
    if PICKS:     # one cheap find (its candidates are ignored): the plan job needs a matrix entry
        pk = (_json(PICKS_FILE) or [{"start": 0, "end": 60}])[0]
        a, b = int(float(pk["start"])) - 30, int(float(pk["end"])) + 30
        return [{"tag": "s0", "kind": "stream", "url": VOD, "start_sec": str(max(a, 0)), "end_sec": str(b), "cam_rect": "", "top": "1"}]
    jobs = [{"tag": f"s{a}", "kind": "stream", "url": VOD, "start_sec": str(a), "end_sec": str(b), "cam_rect": "",
             "top": str(TOP if rnd == 0 else 30 + 10 * rnd)} for a, b in SECTIONS]
    if rnd or campaign.get("use_shorts") is False:
        return jobs                                   # short clips and the regression window are round 0 only
    jobs += [{"tag": f"c{s['n']}", "kind": "clip", "url": s["url"], "start_sec": "0", "end_sec": "0",
              "cam_rect": s.get("cam_rect", ""), "top": str(TOP)}
             for s in campaign["sources"] if s.get("kind") == "clip"]
    return jobs


def _passed_picks():
    return {w for w in (_json(PASS_FILE) or []) if isinstance(w, str)}


def window(start, end, duration):
    """Candidate padded by PAD s each side, at least MIN_WINDOW wide, kept inside the file."""
    a, b = start - PAD, end + PAD
    if b - a < MIN_WINDOW:
        extra = (MIN_WINDOW - (b - a)) / 2
        a, b = a - extra, b + extra
    if a < 0:
        a, b = 0, b - a
    if duration and b > duration:
        a, b = max(0, a - (b - duration)), duration
    return int(a), int(b * 10) / 10          # round down so the window never passes the end of the file


def _num(x):
    return f"{x:g}"


REDO = os.environ.get("BATCH_REDO") == "1"      # redo round: try the earlier misses again under the looser gates, never a passed window
LEVEL = int(os.environ.get("BATCH_LEVEL", "0") or 0)    # gate level of this chain (0 = strict); its clips are tagged -L<n>
LSUF = f"_L{LEVEL}" if LEVEL else ""
DONE_FILE = f"campaigns/lauren-hamden/batch_done{SSUF}{'_redo' if REDO else ''}{LSUF}.json"
PASS_FILE = f"campaigns/lauren-hamden/batch_pass{SSUF}{'_picks' if PICKS else ''}.json"    # every window / short that PASSED at any level: later levels never redo them
_WIN = re.compile(r"stream (\d+(?:\.\d+)?)-(\d+(?:\.\d+)?) s")


def done_windows(paths=(() if SRC else ("docs/BATCH_RESULTS.md", "docs/BATCH_RESULTS_run1.md")) + ((f"docs/BATCH_RESULTS{SSUF}{LSUF}.md",) if LEVEL or SRC else ())):
    """Absolute stream windows already rendered (earlier batches), so a later round never repeats one."""
    out = []
    for pth in paths:
        try:
            with open(pth, encoding="utf-8") as f:
                for line in f:
                    if REDO and "| PASS |" not in line:
                        continue                      # redo: only windows that already passed count as done
                    out += [(float(a), float(b)) for a, b in _WIN.findall(line)]
        except OSError:
            pass
    for fn in (DONE_FILE, PASS_FILE):
        for w in _json(fn) or []:
            if isinstance(w, list):
                out.append((float(w[0]), float(w[1])))
    return out


def soft_fail(r):
    """Rendered but refused only on loudness / ending / captions: it goes to the page marked, so it counts as done too."""
    if r.get("result") != "FAIL" or not r.get("artifact") or "GRADE: FAIL" not in (r.get("grade") or ""):
        return False
    names = re.findall(r"FAIL\s+([^:]+):", r.get("gate") or "")
    return bool(names) and all(n.strip().lower().startswith(("loudness", "ending", "caption")) for n in names)


def passed_clips():
    return {w for w in (_json(PASS_FILE) or []) if isinstance(w, str)}


def _overlaps(a, b, wins):
    """Mostly the same moment (more than 40% of the window already done); a neighbour that only touches is new."""
    return any(min(b, d) - max(a, c) > 0.4 * (b - a) for c, d in wins)


NEAR_S = 20.0           # a window whose middle lies this close to a done window is the same scene, not a new one


def _same(a, b, wins):
    """Same moment: mostly overlapping a done window, or its middle within NEAR_S seconds of one (a neighbour showing the same scene)."""
    mid = (a + b) / 2
    return _overlaps(a, b, wins) or any(c - NEAR_S <= mid <= d + NEAR_S for c, d in wins)


def _gaps(lo, hi, wins, min_gap=20.0):
    """Stretches of [lo, hi] that no window covers (and that are long enough to hold a moment)."""
    cur, out = lo, []
    for c, d in sorted(w for w in wins if w[1] > lo and w[0] < hi):
        if c - cur >= min_gap:
            out.append((cur, min(c, hi)))
        cur = max(cur, d)
    if hi - cur >= min_gap:
        out.append((cur, hi))
    return out


def _gap_jobs(f, dur, rnd, seen, picked):
    """Sweep: tile every stretch of the section that no earlier window covered, so no part of the stream is skipped just because
    the finder did not rank it. Tiles are about 50 s of stream (plus the usual padding)."""
    off = float(f["start_sec"])
    out = []
    for g0, g1 in _gaps(off, off + dur, sorted(seen + picked)):
        n = max(1, round((g1 - g0) / 50.0))
        step = (g1 - g0) / n
        for k in range(n):
            a, b = window(g0 + k * step - off, g0 + (k + 1) * step - off, dur)
            if _overlaps(off + a, off + b, seen):
                continue
            picked.append((off + a, off + b))
            out.append({"tag": f"{f['tag']}-r{rnd}g{len(out) + 1}", "source": f"stream {off + a:g}-{off + b:g} s", "url": f["url"],
                        "start_sec": f["start_sec"], "end_sec": f["end_sec"], "render_start": _num(a), "render_end": _num(b),
                        "dense_cut": True, "cam_rect": f["cam_rect"]})
    return out


def renders(find_jobs, load, done=None, rnd=0, regression=True):
    """load(job) -> (candidates best first or None, file duration or None). Returns (render jobs, skipped rows)."""
    jobs, skipped = ([dict(REGRESSION)] if regression and not rnd else []), []
    seen = list(done or [])
    picked = []
    for f in find_jobs:
        cands, dur = load(f)
        label = f"clip #{f['tag'][1:]}" if f["kind"] == "clip" else f"stream section {f['start_sec']}-{f['end_sec']} s"
        if not cands:
            why = "find gave no candidate window" if cands is not None else "find did not finish (see its job)"
            skipped.append({"tag": f["tag"], "source": label, "window": "-", "result": "SKIP" if cands is not None else "CRASH",
                            "gate": "find", "detail": why, "grade": "", "artifact": ""})
            if f["kind"] == "stream" and rnd and cands is not None:
                jobs += _gap_jobs(f, dur or float(f["end_sec"]) - float(f["start_sec"]), rnd, seen, picked)
            continue
        if f["kind"] == "stream" and not dur:
            dur = float(f["end_sec"]) - float(f["start_sec"])
        if f["kind"] == "clip" and f["tag"] in passed_clips():
            continue                                  # this short already passed at an earlier level
        picks = cands[:1] if f["kind"] == "clip" else cands
        n = 0
        for i, c in enumerate(picks, 1):
            a, b = window(c["start"], c["end"], dur)
            if f["kind"] == "stream":
                off = float(f["start_sec"])
                if n >= TOP or _same(off + a, off + b, seen) or _same(off + a, off + b, picked):
                    continue                          # already rendered in an earlier round, or enough for this section
                picked.append((off + a, off + b))
                n += 1
            for dense in ((False, True) if f["kind"] == "clip" else (True,)):
                if f["kind"] == "clip":
                    tag, src = f"{f['tag']}-{'dense' if dense else 'plain'}", label
                else:
                    off = float(f["start_sec"])
                    tag, src = f"{f['tag']}-r{rnd}w{i}" if rnd else f"{f['tag']}-w{i}", f"stream {off + a:g}-{off + b:g} s"
                jobs.append({"tag": tag, "source": src, "url": f["url"], "start_sec": f["start_sec"],
                             "end_sec": f["end_sec"], "render_start": _num(a), "render_end": _num(b),
                             "dense_cut": dense, "cam_rect": f["cam_rect"]})
        if f["kind"] == "stream" and rnd:
            jobs += _gap_jobs(f, dur, rnd, seen, picked)
    only = {t.strip() for t in os.environ.get("BATCH_ONLY", "").split(",") if t.strip()}
    if LEVEL:                                  # a level chain has no regression job; every clip carries its level in the name
        jobs = [j for j in jobs if j["tag"] != "regression"]
        for j in jobs:
            j["tag"] += f"-L{LEVEL}"
    if only:                                   # resume: render only these tags, never redo finished windows
        jobs = [j for j in jobs if j["tag"] in only]
    return jobs, skipped


GATES = [("tracking gate", "tracking"), ("panel check", "panel check"), ("captions check", "captions"),
         ("no facecam", "no facecam"), ("cam-bench", "cam benchmark"), ("rendered output gate", "rendered output"), ("overlay", "overlay"),
         ("cam quality", "cam quality"), ("cam enhance", "cam enhance"),
         ("true peak", "loudness"), ("dense cut", "cut planner"), ("no start in", "cut planner"),
         ("cut point", "cut planner"), ("shorter than", "too short"), ("clip would be", "too short"),
         ("frozen or silent", "opening"), ("silent", "silent"), ("hook", "hook")]


def gate_of(line):
    low = line.lower()
    return next((name for key, name in GATES if key in low), "other")


def classify(log, bench_error, conclusion, annotations):
    """(result, gate, detail, grade line). A PASS needs both a PASS grade and a green job."""
    lines = (log or "").splitlines()
    grade = next((l.strip() for l in reversed(lines) if l.startswith("GRADE:")), "")
    note = " | ".join(annotations)[:400]
    fail = next((l.strip() for l in lines if l.startswith("FAIL render:")), "")
    if fail:
        if "timed out" in fail:
            return "TIMEOUT", "timeout", fail, grade
        if "memory exhausted" in fail:
            return "CRASH", "memory", fail, grade
        return "FAIL", gate_of(fail), fail, grade
    if grade.startswith("GRADE: FAIL"):
        bad = [l.strip() for l in lines if l.startswith("FAIL  ")]
        name = bad[0][6:].split(":", 1)[0] if bad else "?"
        return "FAIL", f"grade: {name}", " ; ".join(bad) or grade, grade
    if grade.startswith("GRADE: PASS") and conclusion == "success":
        return "PASS", "", "", grade
    if bench_error:
        return "FAIL", gate_of(bench_error), bench_error.splitlines()[0], grade
    if re.search(r"exceeded the maximum|timed out|has timed out", note, re.I):
        return "TIMEOUT", "timeout", note, grade
    return "CRASH", "crash", note or f"job conclusion: {conclusion or 'unknown'}, no verdict in the log", grade


def _cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")[:600]


def markdown(rows, run_url):
    count = lambda r: sum(x["result"] == r for x in rows)
    gates = {}
    for x in rows:
        if x["result"] != "PASS":
            gates[x["gate"]] = gates.get(x["gate"], 0) + 1
    reg = next((x for x in rows if x["tag"] == "regression"), None)
    out = ["# Batch results (dry run, nothing was uploaded)", "", f"Run: {run_url}", "",
           f"**PASS {count('PASS')} / FAIL {count('FAIL')} / SKIP {count('SKIP')} / CRASH {count('CRASH')} / "
           f"TIMEOUT {count('TIMEOUT')}** out of {len(rows)}", "",
           f"Regression window (must pass): **{reg['result'] if reg else 'MISSING'}**", "",
           "Passing windows from overlapping stream times can be the same moment: watch them before using two.", "",
           "## Not passed, by gate", ""]
    out += [f"- {g}: {n}" for g, n in sorted(gates.items(), key=lambda kv: (-kv[1], kv[0]))] or ["- none"]
    out += ["", "## Every window", "", "| job | source | window in file (s) | result | gate line | grade | artifact |",
            "|---|---|---|---|---|---|---|"]
    order = {"PASS": 0, "FAIL": 1, "SKIP": 2, "CRASH": 3, "TIMEOUT": 4}
    for x in sorted(rows, key=lambda x: (order.get(x["result"], 9), x["tag"])):
        out.append("| " + " | ".join(_cell(x[k]) for k in ("tag", "source", "window", "result", "detail", "grade", "artifact")) + " |")
    return "\n".join(out) + "\n"


def _read(path):
    try:
        with open(path, errors="replace") as f:
            return f.read()
    except OSError:
        return None


def _json(path):
    try:
        return json.loads(_read(path) or "")
    except ValueError:
        return None


def _api(path):
    req = urllib.request.Request(f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}{path}",
                                 headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
                                          "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def run_jobs(run_id, api=_api):
    """{render tag: (conclusion, [failure annotations])}. Never raises: the report is written even without the API."""
    out = {}
    try:
        page = 1
        while True:
            got = api(f"/actions/runs/{run_id}/jobs?per_page=100&page={page}")["jobs"]
            for j in got:
                m = re.match(r"render (\S+) / clip$", j["name"])
                if not m:
                    continue
                notes = []
                if j.get("conclusion") != "success":
                    try:
                        notes = [a["message"] for a in api(f"/check-runs/{j['id']}/annotations")
                                 if a.get("annotation_level") == "failure"]
                    except Exception as e:
                        notes = [f"annotations unavailable: {type(e).__name__}"]
                out[m.group(1)] = (j.get("conclusion"), notes)
            if len(got) < 100:
                return out
            page += 1
    except Exception as e:
        print(f"jobs API unavailable: {type(e).__name__}: {str(e)[:200]}")
        return out


def summarize(jobs, skipped, art_dir, run_id, states):
    rows = list(skipped)
    for j in jobs:
        name = f"clip-{run_id}-{j['tag']}"
        d = os.path.join(art_dir, name)
        log = _read(os.path.join(d, "render_step.log"))
        bench = (_json(os.path.join(d, "cam_bench.json")) or {}).get("error")
        if bench and not str(bench).startswith("FAIL"):
            bench = f"FAIL cam-bench: {bench}"
        conclusion, notes = states.get(j["tag"], (None, []))
        if conclusion is None and log is not None and "GRADE: PASS" in log:
            notes = notes + ["job state unknown (jobs API)"]
        result, gate, detail, grade = classify(log, bench, conclusion, notes)
        rows.append({"tag": j["tag"], "source": j["source"],
                     "window": f"{j['render_start']}-{j['render_end']}{' dense' if j['dense_cut'] else ''}",
                     "result": result, "gate": gate, "detail": detail, "grade": grade,
                     "artifact": name if os.path.isdir(d) else ""})
    return rows


def _output(name, value):
    line = f"{name}={json.dumps(value, separators=(',', ':'))}"
    print(line)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(line + "\n")


def main(argv=None):
    p = argparse.ArgumentParser(prog="clip_engine.batch")
    p.add_argument("cmd", choices=["finds", "renders", "summary", "next"])
    p.add_argument("--artifacts", default="arts")
    p.add_argument("--plan", default="plan.json")
    p.add_argument("--out", default="batch_out")
    a = p.parse_args(argv)
    run_id = os.environ.get("GITHUB_RUN_ID", "0")
    campaign = _json(CAMPAIGN)
    if a.cmd == "finds":
        _output("matrix", finds(campaign))
        return 0
    if a.cmd == "renders":
        def load(f):
            c = _json(os.path.join(a.artifacts, f"find-{run_id}-{f['tag']}", "candidates.json"))
            pr = _json(os.path.join(a.artifacts, f"dl-check-{run_id}-{f['tag']}", "probe.json")) or {}
            if c is not None:
                return c["candidates"], pr.get("duration")
            # find exits 1 without a file when there is no window to rank (short or flat source)
            if pr.get("duration") and pr["duration"] < 25:
                return [], pr["duration"]
            return None, pr.get("duration")
        if PICKS:
            jobs, skipped = pick_jobs(_json(PICKS_FILE) or [], LEVEL, VOD_LEN, _passed_picks()), []
            only = {t.strip() for t in os.environ.get("BATCH_ONLY", "").split(",") if t.strip()}
            jobs = [j for j in jobs if not only or j["tag"] in only]
        else:
            jobs, skipped = renders(finds(campaign), load, done_windows(), _round(), campaign.get("regression", True))
        with open(a.plan, "w") as f:
            json.dump({"jobs": jobs, "skipped": skipped}, f, indent=1)
        _output("matrix", jobs)
        return 0
    if a.cmd == "next" and PICKS:                     # picks: record passed picks; rc 4 = every pick passed (chain ends), 3 = next level
        plan = _json(a.plan) or {"jobs": []}
        have = _json(PASS_FILE) or []
        tags = {j["tag"]: j.get("pick") for j in plan["jobs"]}
        for r in (_json(os.path.join(a.out, "results.json")) or {}).get("results", []):
            pid = tags.get(r.get("tag"))
            if pid and (r.get("result") == "PASS" or soft_fail(r)) and pid not in have:
                have.append(pid)
        os.makedirs(os.path.dirname(PASS_FILE), exist_ok=True)
        with open(PASS_FILE, "w") as f:
            json.dump(have, f)
        left = [p["id"] for p in (_json(PICKS_FILE) or []) if p["id"] not in have]
        print("PICKS PASSED", have, "LEFT", left)
        return 3 if left else 4
    if a.cmd == "next":                               # after a round: record its windows, say whether another round has work
        plan = _json(a.plan) or {"jobs": []}
        new = []
        for j in plan["jobs"]:
            if j["tag"] == "regression" or "render_start" not in j:
                continue
            o = float(j["start_sec"])
            new.append((o + float(j["render_start"]), o + float(j["render_end"])))
        old = _json(DONE_FILE) or []
        os.makedirs(os.path.dirname(DONE_FILE), exist_ok=True)
        with open(DONE_FILE, "w") as f:
            json.dump(old + [list(w) for w in new if list(w) not in old], f)
        got = []
        for r in (_json(os.path.join(a.out, "results.json")) or {}).get("results", []):
            if r.get("result") != "PASS" and not soft_fail(r):
                continue
            m = _WIN.search(r.get("source", ""))
            if m:
                got.append([float(m.group(1)), float(m.group(2))])
            elif r.get("tag", "").startswith("c"):
                got.append(r["tag"].split("-")[0])
        if got:
            have = _json(PASS_FILE) or []
            with open(PASS_FILE, "w") as f:
                json.dump(have + [g for g in got if g not in have], f)
        wins = sorted((float(c), float(d)) for c, d in (_json(DONE_FILE) or []) + (_json(PASS_FILE) or []) if not isinstance(c, str))
        cov, end = 0.0, 0.0
        for c, d in wins:                                 # share of the whole stream that some window already covered
            cov += max(0.0, d - max(c, end))
            end = max(end, d)
        msg = f"COVERAGE {100 * cov / VOD_LEN:.0f}% of the stream has been looked at by this level ({len(wins)} windows)"
        print(msg)
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
                f.write("\n" + msg + "\n")
        print("NEXT_ROUND", "yes" if new else "no", len(new))
        return 0 if new else 3
    plan = _json(a.plan)
    os.makedirs(a.out, exist_ok=True)
    url = f"https://github.com/{os.environ.get('GITHUB_REPOSITORY', '')}/actions/runs/{run_id}"
    if plan is None:
        rows = [{"tag": "plan", "source": "-", "window": "-", "result": "CRASH", "gate": "plan",
                 "detail": "the plan step produced no job list", "grade": "", "artifact": ""}]
    else:
        rows = summarize(plan["jobs"], plan["skipped"], a.artifacts, run_id, run_jobs(run_id))
    md = markdown(rows, url)
    with open(os.path.join(a.out, "results.json"), "w") as f:
        json.dump({"run": url, "results": rows}, f, indent=1)
    with open(os.path.join(a.out, "RESULTS.md"), "w") as f:
        f.write(md)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
            f.write(md[:900000])
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
