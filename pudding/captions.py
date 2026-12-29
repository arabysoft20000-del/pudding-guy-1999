"""captions.py - build captions.ass (word-timed, karaoke gold) from assets/words.json.
python3 pudding/captions.py [out=captions.ass] [maxwords=4] [maxdur=2.3]
"""
import json, os, sys, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__)); PUD = os.path.dirname(HERE)
args = sys.argv[1:]
out = (args[0] if len(args) > 0 and "=" not in args[0] else None) or os.path.join(PUD, "captions.ass")
MAXW = int(next((a.split("=")[1] for a in args if a.startswith("maxwords=")), 4))
MAXD = float(next((a.split("=")[1] for a in args if a.startswith("maxdur=")), 2.3))
W = json.load(open(os.path.join(PUD, "assets", "words.json"), encoding="utf8"))

def tc(t):
    t = max(0.0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return "%d:%02d:%05.2f" % (h, m, s)

PUNCT_END = re.compile(r"[.؟?!:؛]$")
cues = []; cur = []
for i, w in enumerate(W):
    cur.append(w)
    nxt = W[i + 1] if i + 1 < len(W) else None
    dur = w["e"] - cur[0]["s"]
    gap = (nxt["s"] - w["e"]) if nxt else 9
    end_now = (nxt is None) or PUNCT_END.search(w["t"]) or len(cur) >= MAXW or dur >= MAXD or gap > 0.35
    if end_now:
        cues.append(cur); cur = []

def karaoke(cue):
    parts = []
    for j, w in enumerate(cue):
        if j == 0: d = w["e"] - w["s"]
        else: d = w["e"] - cue[j - 1]["e"]
        cs = max(1, int(round(max(0.02, d) * 100)))
        parts.append("{\\kf%d}%s" % (cs, w["t"]))
    return " ".join(parts)

try:
    from PIL import ImageFont
    _FONT = ImageFont.truetype(os.path.join(PUD, "assets", "Cairo.ttf"), 100)
except Exception:
    _FONT = None

def fit_size(text, max_px, want):
    """largest font size (<= want, >= 62) whose rendered line fits max_px at 1080 wide."""
    if _FONT is None: return want if len(text) <= 18 else (76 if len(text) <= 23 else 66)
    for fs in (want, 82, 78, 74, 70, 66, 62):
        if _FONT.getlength(text) * fs / 100.0 <= max_px: return fs
    return 62

hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Cairo,84,&H004FD4FF,&H00F6F6F6,&H00160A08,&H90000000,-1,0,0,0,100,100,0,0,1,8,4,2,60,60,285,1
Style: Cap2,Cairo,64,&H004FD4FF,&H00F6F6F6,&H00160A08,&H90000000,-1,0,0,0,100,100,0,0,1,7,3,2,60,60,285,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
lines = [hdr]
for ci, cue in enumerate(cues):
    t0 = cue[0]["s"]; t1 = cue[-1]["e"]
    nxt = cues[ci + 1][0]["s"] if ci + 1 < len(cues) else None
    if nxt is not None: t1 = min(max(t1, t0 + 0.3), nxt - 0.02)
    txt = karaoke(cue)
    plain = " ".join(w["t"] for w in cue)
    fs = fit_size(plain, 940, 86)
    lines.append("Dialogue: 0,%s,%s,Cap,,0,0,0,,{\\fs%d}%s\n" % (tc(t0), tc(t1), fs, txt))
open(out, "w", encoding="utf8").write("".join(lines))
print("CAPTIONS", out, "cues", len(cues), "words", len(W), "maxlen", max(len(c) for c in cues))
