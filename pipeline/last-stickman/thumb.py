"""python3 thumb.py ep02 -> epXX_out/thumbnail.jpg  (uses M.THUMB = dict(clip, pos, lines=[(text,color)], side='l'|'r', arrow=(x,y)))"""
import sys, os, importlib, json, subprocess, cairo, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from gscene import gscene
EP = sys.argv[1]; M = importlib.import_module(EP); OUT = EP + "_out/"
T = M.THUMB; TL = json.load(open(OUT + "timeline.json"))
X = [x for x in TL["clips"] if x["n"] == T["clip"]][0]; C = [c for c in M.CLIPS if c["n"] == T["clip"]][0]
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
D = X["dur"]; u = D * T.get("pos", .5)
c.save(); gscene(c, u, D, X["start"] + u, C["S"]); c.restore()
side = T.get("side", "l")
g = cairo.LinearGradient(0 if side == "l" else W, 0, 1000 if side == "l" else W - 1000, 0)
g.add_color_stop_rgba(0, 0, 0, 0, .8); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.paint()
y = T.get("y0", 330)
for i, (txt, col, size) in enumerate(T["lines"]):
    # Step down by the NEW line's cap height (Anton ~0.86 em) + stroke, so a bigger second line never covers the first.
    if i: y += size * .86 + 34
    c.save(); x = 80 if side == "l" else W - 80
    c.select_font_face("Anton"); c.set_font_size(size); w = c.text_extents(txt).x_advance
    c.translate(x if side == "l" else x - w, y); c.rotate(-.035); text(c, txt, 0, 0, size, col, 24, align="l"); c.restore()
if T.get("arrow"):
    ax, ay = T["arrow"]; sx, sy = T.get("arrow_from", (560, 820))
    for col, lw in (((0, 0, 0), 46), (RED, 28)):
        c.move_to(sx, sy); c.curve_to(sx + 150, sy + 160, ax - 300, ay + 200, ax - 60, ay + 40); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); rgb(c, col); c.stroke()
        ang = math.atan2(40 - 200, 240); hx, hy = ax - 30, ay + 25
        c.move_to(hx + 45, hy - 20); c.line_to(hx - 45, hy - 60); c.line_to(hx - 25, hy + 55); c.close_path(); rgb(c, col)
        if col == RED: c.fill()
        else: c.set_line_width(18); c.stroke_preserve(); c.fill()
s.write_to_png(OUT + "thumb.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT + "thumb.png", "-q:v", "2", OUT + "thumbnail.jpg"], check=True)
print("thumb ok")
