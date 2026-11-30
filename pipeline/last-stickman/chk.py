import sys, cairo, traceback
EP = sys.argv[1]; sys.argv = [sys.argv[0], EP]
import rend
from engine import W, H
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 4, H // 4); c = cairo.Context(s); c.scale(.25, .25)
bad = set(); t = 0.0
while t < rend.TL["total"]:
    try: rend.frame(c, t)
    except Exception as e:
        T = [x for x in rend.TL["clips"] if x["start"] <= t < x["start"] + x["dur"]]
        k = (T[0]["n"] if T else -1, repr(e)[:120])
        if k not in bad: bad.add(k); print("ERR t=%.1f clip %s %s" % (t, *k))
    t += 0.7
print("checked", EP, len(bad), "errors")
