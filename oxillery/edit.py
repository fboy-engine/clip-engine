"""Pure editing decisions for Oxillery clips: trim, crop, captions, filter graph, score, caption text, gate verdicts."""
import re

W, H, FPS = 1080, 1920, 30
PIC_TOP, PIC_MAXH = 300, 1020          # picture band; all text sits outside it, so it can never cover her face
HOOK_Y, CAP_Y, HANDLE_Y = 170, 1420, 1545   # handle stays above Instagram's bottom overlay
BANNED = re.compile(r"only\s?fans|fansly|\bnsfw\b|\bporn|\bnudes?\b|\bsex(y|ual)?\b|\bboobs?\b|\btits\b|paypig|"
                    r"subscribe to my|link in (my )?bio|exclusive content|custom (video|content)|buy my", re.I)
FILLER = {"um", "uh", "uhm", "so", "okay", "ok", "like", "and", "well", "yeah", "hmm"}


def clean(word):
    return re.sub(r"[^a-z']", "", word.lower())


def speech_ok(words, dur):
    """Clear English speech: enough words, said confidently enough by the English-only model."""
    if len(words) < 12 or dur <= 0:
        return False
    return len(words) / dur >= 1.0 and sum(w["p"] for w in words) / len(words) >= 0.55


def apply_fixes(words, fixes):
    """Correct misheard phrases [[heard, meant], ...], keeping the time span. Returns (words, phrases not found)."""
    words, missing = list(words), []
    for old, new in fixes:
        o = old.split()
        i = next((i for i in range(len(words) - len(o) + 1) if [w["w"] for w in words[i:i + len(o)]] == o), None)
        if i is None:
            missing.append(old)
            continue
        n = new.split()
        a, b = words[i]["s"], words[i + len(o) - 1]["e"]
        step = (b - a) / len(n)
        words[i:i + len(o)] = [{"w": t, "s": round(a + k * step, 2), "e": round(a + (k + 1) * step, 2), "p": 1.0}
                               for k, t in enumerate(n)]
    return words, missing


def trim(words, dur, start=None, end=None):
    strong = next((w for w in words if clean(w["w"]) not in FILLER), words[0])
    s = max(0.0, strong["s"] - 0.12) if start is None else start
    e = min(dur, words[-1]["e"] + 0.35) if end is None else end
    if e - s < 10:
        e = min(dur, s + 10.05)
        s = max(0.0, min(s, e - 10.05))
    if e - s > 35:
        stops = [w["e"] for w in words if w["e"] <= s + 34.6 and w["w"].rstrip()[-1:] in ".?!"]
        e = (stops[-1] + 0.35) if stops and stops[-1] - s >= 12 else s + 35
    return round(s, 3), round(min(e, dur), 3)


def punch_time(words, s, e):
    """Start of the last sentence, kept at least 1 s before the end."""
    inside = [w for w in words if s <= w["s"] < e]
    t = None
    for a, b in zip(inside, inside[1:]):
        if a["w"].rstrip()[-1:] in ".?!" and b["s"] <= e - 1:
            t = b["s"]
    return t if t is not None and t > s + 2 else max(s, e - 2.0)


def even(v):
    return max(2, int(v) // 2 * 2)


def crop_box(sw, sh, content, face, bottom=None, top=None):
    """Source rectangle (x, y, w, h). content = (y0, y1) real picture rows, face = (x, y, w, h), all fractions.
    The bottom stops just under her chin (removes old captions, chat lines and chest); `bottom` can only cut more."""
    cy0, cy1 = content[0] * sh, content[1] * sh
    fx, fy, fw, fh = face[0] * sw, face[1] * sh, face[2] * sw, face[3] * sh
    y1 = min(cy1, fy + fh * 1.55)
    if bottom is not None:
        y1 = min(y1, bottom * sh)
    y0 = cy0 if top is None else max(cy0, top * sh)
    maxh = sw * PIC_MAXH / W
    if y1 - y0 > maxh:
        y0 = max(y0, min(y1 - maxh, fy - fh * 0.45))
        y1 = min(y1, y0 + maxh)
    h, w = y1 - y0, sw
    if h < w * 0.75:                    # a wide short strip: narrow it around her face
        w = min(sw, h / 0.8)
    x = min(max(0, fx + fw / 2 - w / 2), sw - w)
    return int(x), int(y0), even(w), even(h)


def pic_box(cw, ch):
    k = min(W / cw, PIC_MAXH / ch)
    pw, ph = even(cw * k), even(ch * k)
    return (W - pw) // 2, PIC_TOP + (PIC_MAXH - ph) // 2, pw, ph


def _t(sec):
    cs = int(round(max(0, sec) * 100))
    return "%d:%02d:%02d.%02d" % (cs // 360000, cs // 6000 % 60, cs // 100 % 60, cs % 100)


def chunks(words):
    out = []
    for w in words:
        if out and len(out[-1]) < 3 and w["s"] - out[-1][-1]["e"] < 0.6 and out[-1][-1]["w"].rstrip()[-1:] not in ".?!":
            out[-1].append(w)
        else:
            out.append([w])
    return out


def _safe(s):
    return re.sub(r"[{}\\]", "", s).strip().upper()


def wrap(text, n=20):
    lines = [""]
    for word in text.split():
        if lines[-1] and len(lines[-1]) + 1 + len(word) > n:
            lines.append(word)
        else:
            lines[-1] = (lines[-1] + " " + word).strip()
    return lines


def ass(words, s, e, hook, handle="oxillery"):
    head = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: %d" % W, "PlayResY: %d" % H, "WrapStyle: 2", "",
            "[V4+ Styles]", "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,"
            "Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding"]
    for name, size, outline, align in (("cap", 88, 7, 5), ("hook", 76, 6, 5), ("handle", 44, 4, 4)):
        head.append("Style: %s,Anton,%d,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,%d,2,%d,40,40,40,1"
                    % (name, size, outline, align))
    head += ["", "[Events]", "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text"]
    dur = e - s
    ev = lambda a, b, st, txt: "Dialogue: 0,%s,%s,%s,,0,0,0,,%s" % (_t(a), _t(b), st, txt)
    out = [ev(0, min(2.4, dur), "hook", "{\\pos(%d,%d)}%s" % (W // 2, HOOK_Y, "\\N".join(map(_safe, wrap(hook))))),
           ev(0, dur, "handle", "{\\pos(48,%d)}@%s" % (HANDLE_Y, handle))]
    inside = [w for w in words if w["s"] >= s - 0.05 and w["s"] < e - 0.05]
    groups = chunks(inside)
    for gi, g in enumerate(groups):
        nxt = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else e
        for i, w in enumerate(g):
            a = w["s"] - s
            b = (g[i + 1]["s"] if i + 1 < len(g) else min(nxt, w["e"] + 0.25)) - s
            txt = " ".join(("{\\c&H00FFFF&}%s{\\c&HFFFFFF&}" if j == i else "%s") % _safe(x["w"]) for j, x in enumerate(g))
            if b > a:
                out.append(ev(a, min(b, dur), "cap", "{\\pos(%d,%d)}%s" % (W // 2, CAP_Y, txt)))
    return "\n".join(head + out) + "\n"


def video_graph(box, face_xy, dur, punch, ass_path, fonts_dir):
    x, y, cw, ch = box
    px, py, pw, ph = pic_box(cw, ch)
    N, P = max(1, int(dur * FPS)), int(punch * FPS)
    # one lanczos resample straight from the source pixels (no double scaling), zoom decided per frame, so the push-in is
    # smooth to the pixel instead of zoompan's integer jumps. The punch zoom eases in and out (triangle) instead of a step.
    z = "(1+0.05*min(n/%d,1)+0.05*max(0,1-abs(n-%d)/9))" % (N, P + 9)
    crop = "crop=%d:%d:%d:%d" % (cw, ch, x, y)
    return (
        "[0:v]fps=%d,setsar=1,split[a][b];" % FPS +
        "[a]%s,scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,gblur=sigma=40,eq=brightness=-0.25:saturation=0.9[bg];"
        % (crop, W, H, W, H) +
        # hqdn3d removes the blocky compression noise before the picture is enlarged; a little fine grain afterwards hides
        # what is left, which is how real colourists hide upscaling
        "[b]%s,hqdn3d=1.6:1.6:6:6,scale=w='ceil(%d*%s/2)*2':h='ceil(%d*%s/2)*2':eval=frame:flags=lanczos+accurate_rnd,"
        "crop=%d:%d:'(in_w-out_w)*%.4f':'(in_h-out_h)*%.4f',"
        "eq=contrast=1.06:saturation=1.12,unsharp=5:5:0.45:5:5:0,noise=c0s=3:c0f=t,vignette=PI/6[fg];"
        % (crop, pw, z, ph, z, pw, ph, face_xy[0], face_xy[1]) +
        "[bg][fg]overlay=%d:%d,ass=%s:fontsdir=%s,format=yuv420p[v]" % (px, py, ass_path, fonts_dir))


ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-tune", "film", "-profile:v", "high",
       "-maxrate", "14M", "-bufsize", "28M"]
PREVIEW = ["-vf", "scale=608:1080:flags=lanczos", "-c:v", "libx264", "-preset", "medium", "-crf", "25",
           "-maxrate", "1600k", "-bufsize", "3200k", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart"]


def words_of(text):
    return [t for t in re.sub(r"[^a-z0-9' ]", " ", text.lower()).split() if t]


def shingles(text, k=4):
    w = words_of(text)
    return {" ".join(w[i:i + k]) for i in range(max(1, len(w) - k + 1))}


def duplicate_of(text, used):
    """Code of an already used clip that says the same thing (same words, or a big overlap of 4-word runs), else None.
    Catches the same moment re-posted by another account under a different reel code."""
    mine, w = shingles(text), words_of(text)
    for code, other in used.items():
        ow = words_of(other)
        if len(w) >= 8 and w[:8] == ow[:8]:
            return code
        theirs = shingles(other)
        if mine and theirs and len(mine & theirs) / min(len(mine), len(theirs)) >= 0.5:
            return code
    return None


AUDIO_PRE = "highpass=f=80,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=200"
LOUD = "loudnorm=I=-14:TP=-1.5:LRA=11"


def score(src, plays_all, dur, ratings):
    """0-100: performance 35, hook 25, fit 20, length 10, edit potential 10. ratings = hook_score/fit/edit, 0-10."""
    rank = sum(p <= src.get("plays", 0) for p in plays_all) / max(1, len(plays_all))
    length = 10 if 15 <= dur <= 25 else max(0, 10 - (15 - dur if dur < 15 else dur - 25))
    return round(35 * rank + 2.5 * ratings.get("hook_score", 0) + 2.0 * ratings.get("fit", 0) + length + ratings.get("edit", 0), 1)


def post_caption(hook, handle="oxillery"):
    line = hook.strip()[:1].upper() + hook.strip()[1:]
    cap = "%s @%s\nfollow @%s for more\n#%s #streamer" % (line, handle, handle, handle)
    if not line or not line.isascii() or BANNED.search(cap):
        raise ValueError("caption not allowed")
    return cap


def gate_failures(m):
    """m = measurements of the finished file. Empty list = every automatic gate passed."""
    bad = []
    if not 10 <= m["dur"] <= 35.5:
        bad.append("length %.1fs" % m["dur"])
    if m["size"] != [W, H]:
        bad.append("size %s" % m["size"])
    if abs(m["lufs"] + 14) > 1.5:
        bad.append("loudness %.1f LUFS" % m["lufs"])
    if m["peak"] > -0.5:
        bad.append("clipping: true peak %.1f" % m["peak"])
    if m["silent_start"]:
        bad.append("silent start")
    if m["silent_end"]:
        bad.append("silent end")
    if m["first_word"] > 2.0:
        bad.append("no hook in first 2s")
    if m["face_ratio"] < 0.9:
        bad.append("face visible only %d%%" % (100 * m["face_ratio"]))
    if m["banned"]:
        bad.append("banned content: %s" % m["banned"])
    return bad
