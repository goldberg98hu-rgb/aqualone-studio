"""python3 sheet2.py ep02 pos out.png [ids]"""
import sys, cairo, json
sys.argv_saved = list(sys.argv)
EP, pos, outp = sys.argv[1], float(sys.argv[2]), sys.argv[3]
sys.argv = [sys.argv[0], EP]
import rend
from engine import W, H
ids = [int(x) for x in sys.argv_saved[4].split(",")] if len(sys.argv_saved) > 4 else [c["n"] for c in rend.TL["clips"]]
rows = (len(ids) + 5) // 6
S = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); O = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 182 * rows); oc = cairo.Context(O)
for k, n in enumerate(ids):
    T = [x for x in rend.TL["clips"] if x["n"] == n][0]; c = cairo.Context(S); c.set_source_rgb(0, 0, 0); c.paint()
    rend.frame(c, T["start"] + T["dur"] * pos); S.flush()
    oc.save(); oc.translate((k % 6) * 320, (k // 6) * 182); oc.scale(1 / 6, 1 / 6); oc.set_source_surface(S); oc.paint(); oc.restore()
    oc.move_to((k % 6) * 320 + 6, (k // 6) * 182 + 20); oc.set_source_rgb(1, 1, 0); oc.set_font_size(18); oc.show_text(str(n))
O.write_to_png(outp)
