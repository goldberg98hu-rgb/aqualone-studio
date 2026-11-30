"""python3 rend.py ep02 f0 f1 out.mp4"""
import sys, os, json, importlib, subprocess, re, cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from gscene import gscene
EP = sys.argv[1]; M = importlib.import_module(EP); OUT = EP + "_out/"
TL = json.load(open(OUT + "timeline.json")); CL = {c["n"]: c for c in M.CLIPS}
RED_W = set("run gone them hunt sound red trap never hundreds surrounded bullet bullets light noise shade radio reset dead die wardens loop".split())
YEL_W = set("alive sunrise sun awake safe white subscribe day remember nine free".split())
SUBS = []
for T in TL["clips"]:
    for s in T["speech"]:
        words = re.sub(r"\[[^\]]*\]", "", s["text"]).split(); chunks = []; cur = []
        for w in words:
            cur.append(w)
            if len(cur) >= 4 or re.search(r"[.?!,]$", w) and len(cur) >= 2: chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        tot = sum(len(" ".join(ch)) for ch in chunks) or 1; t0 = s["start"]
        for ch in chunks: d = s["dur"] * len(" ".join(ch)) / tot; SUBS.append((t0, t0 + d, ch, s["who"])); t0 += d
NAMES = getattr(M, "SPEAKERS", {})
def subtitle(c, t):
    for a, b, ch, who in SUBS:
        if a <= t < b:
            c.select_font_face("Anton", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(68)
            ws = [w.upper() for w in ch]; widths = [c.text_extents(w).x_advance + 24 for w in ws]
            x = W / 2 - sum(widths) / 2; pop = clamp((t - a) / .1)
            for w, wd in zip(ws, widths):
                key = re.sub(r"[^a-z]", "", w.lower())
                col = RED if key in RED_W else YEL if key in YEL_W else WHITE
                if who != "NARR": col = (.75, .9, 1) if who == "ZERO" else (.6, 1, 1) if who == "NINE" else (1, .55, .5)
                c.save(); c.translate(0, (1 - pop) * 12); text(c, w, x, 1010, 68, col, 11, align="l"); c.restore(); x += wd
            if who != "NARR": text(c, NAMES.get(who, who), W / 2, 925, 36, (.8, .8, .8), 6)
            return
def frame(c, t):
    T = TL["clips"][-1]
    for X in TL["clips"]:
        if X["start"] <= t < X["start"] + X["dur"]: T = X; break
    C = CL[T["n"]]; u = t - T["start"]; D = T["dur"]
    c.save(); gscene(c, u, D, t, C["S"]); c.restore()
    ov = C.get("over")
    if ov and u < 2.8: text(c, ov, W / 2, 170, 120, WHITE, 14, a=clamp(u / .3) * clamp((2.8 - u) / .4))
    big = C.get("big")
    if big:
        c.save()
        if len(big) > 3 and big[3]: c.translate(W, 0); c.scale(-1, 1)
        text(c, big[0], W / 2, big[2] if len(big) > 2 else 560, big[1], RED, 14, a=clamp(u / .3)); c.restore()
    if C.get("end"):
        text(c, "LAST STICKMAN", W / 2, 160, 110, WHITE, 12); text(c, "SUBSCRIBE FOR THE NEXT EPISODE", W / 2, 1000, 60, YEL, 10)
    if C.get("fadein"): fade(c, clamp(1 - u / .4))
    subtitle(c, t)
if __name__ == "__main__":
    f0, f1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    if out.endswith(".png"):
        for i, f in enumerate(range(f0, f1)): pass
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        c.set_source_rgb(0, 0, 0); c.paint(); frame(c, f / 30); s.flush(); ff.stdin.write(s.get_data())
    ff.stdin.close(); ff.wait()
