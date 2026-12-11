"""Runner stages. scan: download candidates, transcribe, find face/bars, make sheets to look at.
render: edit the picked ones and run the automatic gates. publish: only clips that passed BOTH the automatic gates and
the visual check (picks.json "final_ok": true) go to the release the review page reads."""
import json
import os
import re
import subprocess
import sys
import urllib.request

import cv2
import numpy as np

from . import edit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAMP = os.path.join(ROOT, "campaigns", "oxillery")
FONTS = os.path.join(ROOT, "clip_engine", "fonts")
OUT = os.environ.get("OX_OUT", "ox-out")
YUNET = ("https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/"
         "face_detection_yunet/face_detection_yunet_2023mar.onnx")


def load(name):
    with open(os.path.join(CAMP, name), encoding="utf-8") as f:
        return json.load(f)


def sh(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True, errors="replace")


def download(url, path):
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path + ".part", "wb") as f:
            f.write(r.read())
        os.replace(path + ".part", path)
    return path


def probe(path):
    j = json.loads(sh("ffprobe", "-v", "error", "-show_entries", "stream=width,height,codec_type:format=duration",
                      "-of", "json", path).stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    return v["width"], v["height"], float(j["format"]["duration"]), any(s["codec_type"] == "audio" for s in j["streams"])


def frames(path, step, dur):
    cap = cv2.VideoCapture(path)
    t = 0.1
    while t < dur - 0.05:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, f = cap.read()
        if ok:
            yield t, f
        t += step
    cap.release()


_det = None


def faces(img):
    global _det
    if _det is None:
        _det = cv2.FaceDetectorYN.create(download(YUNET, os.path.join(OUT, "yunet.onnx")), "", (320, 320), 0.6)
    k = 640 / max(img.shape[:2])
    small = cv2.resize(img, None, fx=k, fy=k)
    _det.setInputSize((small.shape[1], small.shape[0]))
    res = _det.detect(small)[1]
    h, w = small.shape[:2]
    return [] if res is None else [(r[0] / w, r[1] / h, r[2] / w, r[3] / h) for r in res]


def content_rows(samples, face):
    """(y0, y1) of the real picture: rows with almost no detail above/below her face are black or blur bars."""
    d = np.mean([np.abs(np.diff(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32), axis=1)).mean(axis=1)
                 for f in samples], axis=0)
    n = len(d)
    d = np.convolve(d, np.ones(5) / 5, mode="same")
    mid = int((face[1] + face[3] / 2) * n)
    low = d < max(1.2, 0.25 * np.median(d))
    top = bottom = None
    for i in range(min(mid, n - 1), -1, -1):
        if low[i:max(0, i - int(n * 0.05)):-1].all() and i > 0:
            top = i
            break
    for i in range(mid, n):
        if low[i:i + int(n * 0.05)].all() and i < n - 1:
            bottom = i
            break
    y0 = 0.0 if top is None or top / n < 0.03 else top / n
    y1 = 1.0 if bottom is None or bottom / n > 0.97 else bottom / n
    return round(float(y0), 3), round(float(y1), 3)


def transcribe(model, path):
    """tiny.en on raw 16 kHz audio decoded by ffmpeg (no PyAV: its newer versions break faster-whisper's reader)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    segs, _ = model.transcribe(np.frombuffer(raw, np.float32).copy(), word_timestamps=True, language="en", vad_filter=True)
    return [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 3)}
            for s in segs for w in (s.words or []) if w.word.strip()]


def analyse(model, src):
    path = download(src["video"], os.path.join(OUT, src["code"] + ".src.mp4"))
    w, h, dur, audio = probe(path)
    words = transcribe(model, path) if audio else []
    samples, found, many, ft, mt = [], [], 0, [], []
    for _, f in frames(path, 0.5, dur):
        samples.append(f)
        fs = faces(f)
        if fs:
            found.append(max(fs, key=lambda b: b[2] * b[3]))
        mflag = sum(b[2] * b[3] > 0.01 for b in fs) > 1
        many += mflag
        ft.append(1 if fs else 0)
        mt.append(1 if mflag else 0)
    face = [round(float(v), 4) for v in np.median(np.array(found), axis=0)] if found else None
    rec = {"code": src["code"], "w": w, "h": h, "dur": round(dur, 2), "words": words, "face": face,
           "face_ratio": round(len(found) / max(1, len(samples)), 2), "multi_ratio": round(many / max(1, len(samples)), 2),
           "ft": ft, "mt": mt, "long": dur > 35.5}      # ft/mt: per half-second face / more-than-one-person flags, so a clean window can be chosen later
    rec["content"] = content_rows(samples, face) if face else (0.0, 1.0)
    text = " ".join(x["w"] for x in words) + " " + src.get("caption", "")
    why = []
    if not 10 <= dur <= 130:                          # a long reel is allowed: a clean 12-35 s window is cut out of it with pick start/end
        why.append("length")
    if not edit.speech_ok(words, dur):
        why.append("no clear English speech")
    if edit.BANNED.search(text):
        why.append("banned words")
    if rec["face_ratio"] < 0.85 and not rec["long"]:
        why.append("face not visible throughout")
    if rec["multi_ratio"] > 0.25 and not rec["long"]:
        why.append("more than one person")
    rec["reject"] = why
    return rec, samples


def strip(samples, label, n=8, width=200):
    idx = np.linspace(0, len(samples) - 1, n).astype(int)
    cells = [cv2.resize(samples[i], (width, int(samples[i].shape[0] * width / samples[i].shape[1]))) for i in idx]
    height = 356
    cells = [cv2.copyMakeBorder(c, 0, max(0, height - c.shape[0]), 0, 2, cv2.BORDER_CONSTANT)[:height] for c in cells]
    row = np.hstack(cells)
    bar = np.zeros((34, row.shape[1], 3), np.uint8)
    cv2.putText(bar, label, (8, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    return np.vstack([bar, row])


def scan(limit, skip=0):
    from faster_whisper import WhisperModel
    model = WhisperModel("tiny.en", device="cpu", compute_type="int8")
    picks = load("picks.json")
    seen = set(load("seen.json"))                    # every reel already looked at in an earlier batch: never scanned twice
    used = load("used.json")                         # code -> what was said, for every clip rendered, approved or posted
    texts = dict(used)
    recs, rows = [], []
    for src in load("sources.json")[skip:]:
        if len(rows) >= limit:
            break
        if src["code"] in picks or src["code"] in seen or src["code"] in used:
            continue
        try:
            rec, samples = analyse(model, src)
        except Exception as e:                       # one broken file never stops the batch
            recs.append({"code": src["code"], "reject": ["error %s: %s" % (type(e).__name__, str(e)[:120])]})
            continue
        said = " ".join(x["w"] for x in rec["words"])
        twin = edit.duplicate_of(said, texts) if said else None
        if twin:
            rec["reject"].append("duplicate of " + twin)
        elif not rec["reject"]:
            texts[src["code"]] = said                # two candidates in one batch that say the same thing: only the first
        recs.append(rec)
        print(src["code"], rec["dur"], "face", rec["face_ratio"], "REJECT " + ", ".join(rec["reject"]) if rec["reject"] else "ok")
        if not rec["reject"]:
            rows.append(strip(samples, "%s  %.1fs  %d views" % (src["code"], rec["dur"], src["plays"])))
    for i in range(0, len(rows), 5):
        cv2.imwrite(os.path.join(OUT, "scan-%02d-%02d.jpg" % (skip, i // 5)), np.vstack(rows[i:i + 5]),
                    [cv2.IMWRITE_JPEG_QUALITY, 80])
    with open(os.path.join(OUT, "scan-%02d.json" % skip), "w") as f:
        json.dump(recs, f)
    if recs and all(r["reject"] and r["reject"][0].startswith("error") for r in recs):
        sys.exit("every candidate errored: " + recs[0]["reject"][0])


def contact_sheet(samples, label, n=8):
    row = np.hstack([cv2.resize(samples[i], (270, 480)) for i in np.linspace(0, len(samples) - 1, n).astype(int)])
    bar = np.zeros((34, row.shape[1], 3), np.uint8)
    cv2.putText(bar, label, (8, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    return np.vstack([bar, row])


def ebur(path):
    err = sh("ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-").stderr
    tail = err[err.rfind("Summary:"):]
    return (float(re.search(r"I:\s+(-?[\d.]+) LUFS", tail).group(1)),
            float(re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", tail).group(1)))


def silences(path, dur):
    err = sh("ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "silencedetect=n=-40dB:d=0.7", "-f", "null", "-").stderr
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    spans = list(zip(starts, ends + [dur] * (len(starts) - len(ends))))
    return any(a <= 0.1 for a, _ in spans), any(b >= dur - 0.1 and dur - a > 1.0 for a, b in spans)


def render_clip(src_path, rec, pick, out):
    words, missing = edit.apply_fixes(rec["words"], pick.get("fix", []))
    if missing:
        print("fixes not found:", missing)
    s, e = edit.trim(words, rec["dur"], pick.get("start"), pick.get("end"))
    dur = e - s
    box = edit.crop_box(rec["w"], rec["h"], pick.get("content", rec["content"]), rec["face"],
                        pick.get("bottom"), pick.get("top"))
    fx = (rec["face"][0] + rec["face"][2] / 2) * rec["w"] - box[0]
    fy = (rec["face"][1] + rec["face"][3] / 2) * rec["h"] - box[1]
    anchor = (min(max(fx / box[2], 0), 1), min(max(fy / box[3], 0), 1))
    ass_path = out + ".ass"
    with open(ass_path, "w", encoding="utf-8") as f:
        f.write(edit.ass(words, s, e, pick["hook"]))
    punch = pick.get("punch", edit.punch_time(words, s, e)) - s
    head = ["ffmpeg", "-y", "-hide_banner", "-ss", "%.3f" % s, "-t", "%.3f" % dur, "-i", src_path]
    first = sh(*head, "-vn", "-af", edit.AUDIO_PRE + "," + edit.LOUD + ":print_format=json", "-f", "null", "-").stderr
    m = json.loads(first[first.rfind("{"):first.rfind("}") + 1])
    loud = edit.LOUD + (":measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true" % (
        m["input_i"], m["input_tp"], m["input_lra"], m["input_thresh"], m["target_offset"]))
    af = "%s,%s,aresample=48000,afade=t=out:st=%.3f:d=0.25" % (edit.AUDIO_PRE, loud, max(0, dur - 0.25))
    sh(*head, "-filter_complex", edit.video_graph(box, anchor, dur, punch, ass_path, FONTS), "-map", "[v]", "-map", "0:a",
       "-af", af, *edit.ENC, "-c:a", "aac", "-b:a", "192k",
       "-movflags", "+faststart", "-t", "%.3f" % dur, out)
    os.remove(ass_path)
    first_word = next((w["s"] - s for w in words if w["s"] >= s - 0.05), 99)
    said = " ".join(w["w"] for w in words if s <= w["s"] < e)
    return box, first_word, said


def measure(out, box, first_word, said, pick):
    w, h, dur, _ = probe(out)
    px, py, pw, ph = edit.pic_box(box[2], box[3])
    samples = [f for _, f in frames(out, 0.5, dur)]
    seen = sum(bool(faces(f[py:py + ph, px:px + pw])) for f in samples)
    lufs, peak = ebur(out)
    start, end = silences(out, dur)
    hit = edit.BANNED.search(said + " " + pick["hook"])
    return {"dur": dur, "size": [w, h], "lufs": lufs, "peak": peak, "silent_start": start, "silent_end": end,
            "first_word": first_word, "face_ratio": seen / max(1, len(samples)), "banned": hit.group(0) if hit else ""}, samples


def render():
    from faster_whisper import WhisperModel
    model = WhisperModel("tiny.en", device="cpu", compute_type="int8")
    sources = {s["code"]: s for s in load("sources.json")}
    plays = [s["plays"] for s in sources.values()]
    batch = os.environ.get("OX_BATCH", "")
    old = os.path.join(OUT, "render.json")
    keep = json.load(open(old)) if batch and os.path.exists(old) else []    # earlier clips stay in the report untouched
    report = []
    for code, pick in load("picks.json").items():
        if "hook" not in pick or (batch and str(pick.get("batch", "")) != batch):
            continue
        name = "ox-%s.mp4" % code
        out = os.path.join(OUT, name)
        try:
            rec, _ = analyse(model, sources[code])
            box, first_word, said = render_clip(os.path.join(OUT, code + ".src.mp4"), rec, pick, out)
            m, samples = measure(out, box, first_word, said, pick)
            bad = edit.gate_failures(m)
            cv2.imwrite(os.path.join(OUT, "ox-%s.jpg" % code), contact_sheet(
                samples, "%s  %.1fs  %s" % (code, m["dur"], "PASS" if not bad else "; ".join(bad))),
                [cv2.IMWRITE_JPEG_QUALITY, 82])
            sh("ffmpeg", "-y", "-v", "error", "-i", out, *edit.PREVIEW, os.path.join(OUT, "ox-%s.pv.mp4" % code))
            report.append({"code": code, "name": name, "dur": round(m["dur"], 1), "hook": pick["hook"], "fail": bad,
                           "score": edit.score(sources[code], plays, m["dur"], pick), "said": said, "measure": m,
                           "caption": edit.post_caption(pick["hook"]), "source": "https://www.instagram.com/reel/%s/" % code})
            print(code, "PASS" if not bad else "FAIL " + "; ".join(bad))
        except Exception as e:
            detail = getattr(e, "stderr", "") or str(e)
            report.append({"code": code, "fail": ["error %s: %s" % (type(e).__name__, str(detail)[-400:])]})
            print(code, report[-1]["fail"][0])
    redone = {x["code"] for x in report}
    with open(os.path.join(OUT, "render.json"), "w") as f:
        json.dump([x for x in keep if x["code"] not in redone] + report, f, indent=1)
    if report and not any("measure" in x for x in report):
        sys.exit("every render errored: " + report[0]["fail"][0])


def poolable(report, picks):
    """Clips allowed into the pool: automatic gates passed AND the frames were looked at and approved."""
    keys = ("name", "code", "dur", "hook", "score", "caption", "source")
    return [{k: r[k] for k in keys} for r in report if not r.get("fail") and picks.get(r["code"], {}).get("final_ok") is True]


def publish():
    """Expects the oxillery-render release downloaded into OUT; writes index.json and the list of files to upload."""
    with open(os.path.join(OUT, "render.json")) as f:
        items = poolable(json.load(f), load("picks.json"))
    with open(os.path.join(OUT, "index.json"), "w") as f:
        json.dump(items, f)
    batch = os.environ.get("OX_BATCH", "")
    fresh = [it for it in items if not batch or str(load("picks.json")[it["code"]].get("batch", "")) == batch]
    with open(os.path.join(OUT, "upload.txt"), "w") as f:      # earlier clips in the pool are left exactly as they are
        for it in fresh:
            stem = it["name"][:-4]
            f.write("".join(os.path.join(OUT, stem + ext) + "\n" for ext in (".mp4", ".pv.mp4", ".jpg")))
        f.write(os.path.join(OUT, "index.json") + "\n")
    print("pool:", len(items))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    stage = sys.argv[1]
    if stage == "scan":
        scan(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 0)
    elif stage == "render":
        render()
    else:
        publish()
