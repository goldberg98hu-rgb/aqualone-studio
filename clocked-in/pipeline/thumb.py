#!/usr/bin/env python3
"""Clocked In thumbnails (1280x720): parchment, one huge cut-out worker mid-task, red-ink circle/arrow, 2-3 words.
usage: thumb.py <outdir> [ep01|ep02]  -> thumb_A.png, thumb_B.png, thumb_C.png (variants per episode in EPVARIANTS)"""
import sys, os, math, cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import parchment, RED, INK
from rig import draw_fig
import scenes

TW, TH = 1280, 720
# (pose, fig x, fig y, scale, circle (x, y, r) or arrow ((x0,y0),(x1,y1)), words, word x, word y, bg scene)
VARIANTS = {
    "A": ("carry", 380, 690, 2.25, ("circle", 385, 585, 125), ["PAID", "PER TON"], 930, 250, "pit"),
    "B": ("give", 420, 690, 2.25, ("circle", 648, 302, 72), ["FOUND IN", "THE PIT"], 990, 250, "yard"),
    "C": ("shovel", 360, 690, 2.1, ("arrow", (1080, 560), (850, 640)), ["NIGHT", "SHIFT ONLY"], 950, 200, "street"),
}
# EP02 knocker-up: circle/arrow on an upstairs window (upper right), never lower-left (EP01 used lower-left)
def _lit(*wins):
    def f(c):
        scenes.terrace(c, False, lit=wins)
        for i in wins:
            x, y = scenes.win_xy(i); scenes._face(c, x, y, "nellie", 0)
    return f
EPVARIANTS = {
    "ep01": ("wat", VARIANTS),
    "ep02": ("ada", {
        "A": ("tap", 735, 715, 1.5, ("circle", 900, 157, 82), ["HUMAN", "ALARM"], 290, 330, _lit(3)),
        "B": ("tap", 735, 715, 1.5, ("circle", 900, 157, 82), ["PAID TO", "WAKE YOU"], 300, 330, _lit(3)),
        "C": ("tap", 735, 715, 1.5, ("arrow", (1120, 470), (960, 220)), ["3 AM", "KNOCK"], 290, 330, _lit(3)),
    }),
}
WHO = "wat"
WASH = .55

def word(c, s, x, y, size):
    c.select_font_face("Anton"); c.set_font_size(size); e = c.text_extents(s)
    c.move_to(x - e.x_advance / 2, y); c.text_path(s)
    c.set_source_rgb(.97, .93, .8); c.set_line_width(size * .16); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*INK); c.fill()

def make(key, out):
    pose, fx, fy, sc, mark, words, wx, wy, scene = VARIANTS[key]
    scene = scene if callable(scene) else scenes.SCENES[scene]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, TW, TH); c = cairo.Context(s)
    big = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); bc = cairo.Context(big)
    bc.set_source_surface(parchment(11)); bc.paint(); scene(bc)
    c.save(); c.scale(TW / 1920, TH / 1080); c.set_source_surface(big); c.paint(); c.restore()
    c.set_source_rgba(.93, .85, .68, WASH); c.rectangle(0, 0, TW, TH); c.fill()  # wash back to parchment so the worker pops
    draw_fig(c, WHO, pose, fx, fy, sc, 1, 0.55, 0.0)
    c.set_source_rgba(*RED, .92); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if mark[0] == "circle":
        _, x, y, r = mark
        c.move_to(x + r, y)
        for i in range(1, 61):
            a = i / 60 * 2.15 * math.pi; rr = r * (1 + .06 * math.sin(a * 3))
            c.line_to(x + rr * math.cos(a), y + rr * .9 * math.sin(a))
        c.stroke()
    else:
        _, (x0, y0), (x1, y1) = mark
        c.move_to(x0, y0); c.curve_to(x0 - 60, y0 + 20, x1 + 80, y1 - 60, x1, y1); c.stroke()
        a = math.atan2(y1 - (y1 - 60), x1 - (x1 + 80))
        for d in (.5, -.5): c.move_to(x1, y1); c.line_to(x1 - 50 * math.cos(a + d), y1 - 50 * math.sin(a + d)); c.stroke()
    fs = 150 if max(len(w) for w in words) <= 6 else 125
    for i, w in enumerate(words): word(c, w, wx, wy + i * (fs + 15), fs)
    c.set_source_rgb(*INK); c.set_line_width(12); c.rectangle(6, 6, TW - 12, TH - 12); c.stroke()
    s.write_to_png(out)

if __name__ == "__main__":
    od = sys.argv[1]; os.makedirs(od, exist_ok=True)
    WASH = .55 if (sys.argv[2:] or ["ep01"])[0] == "ep01" else .22
    WHO, VARIANTS = EPVARIANTS[sys.argv[2] if len(sys.argv) > 2 else "ep01"]
    for k in VARIANTS: make(k, f"{od}/thumb_{k}.png")
    print("ok")
