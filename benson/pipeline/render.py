#!/usr/bin/env python3
"""Benson Shorts renderer: pycairo frames -> ffmpeg, piper voice, JSON-ish beat lists.
usage: render.py <script_id> <outdir>      (ids are keys of SCRIPTS in scripts.py)"""
import sys, os, math, json, wave, subprocess, random, hashlib
import cairo, numpy as np
from scripts import SCRIPTS

W, H, FPS = 1080, 1920, 30
FONT = "Anton"
VOICE = os.environ.get("PIPER_VOICE", "/tmp/voice/en-us-ryan-high.onnx")
GAP = float(os.environ.get("BJ_GAP", "0.34"))
LEN = os.environ.get("BJ_LEN", "1.08")  # piper length scale (1.0 = default pace)

def tts(text, cache="/tmp/ttscache"):
    os.makedirs(cache, exist_ok=True)
    f = f"{cache}/{hashlib.md5((VOICE+LEN+text).encode()).hexdigest()}.wav"
    if not os.path.exists(f):
        subprocess.run(["python3", "-m", "piper", "-m", VOICE, "--length-scale", LEN, "-f", f], input=text.encode(), check=True, capture_output=True)
    with wave.open(f) as w:
        sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return a, sr

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)

class Bg:
    def __init__(self, top, bot, seed):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
        c.set_source(g); c.paint()
        r = random.Random(seed)
        for _ in range(140):
            c.set_source_rgba(1, 1, 1, r.uniform(.15, .7)); c.arc(r.uniform(0, W), r.uniform(0, H), r.uniform(1, 2.6), 0, 7); c.fill()
        self.s = s

def text_path_w(c, txt, size):
    c.select_font_face(FONT); c.set_font_size(size); return c.text_extents(txt).x_advance

def draw_text(c, txt, x, y, size, rgb=(1, 1, 1), center=True, stroke=True):
    c.new_path()
    c.select_font_face(FONT); c.set_font_size(size)
    w = c.text_extents(txt).x_advance
    px = x - w / 2 if center else x
    if stroke:
        c.move_to(px, y); c.text_path(txt); c.set_source_rgba(0, 0, 0, .85); c.set_line_width(size * .12); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.move_to(px, y); c.set_source_rgb(*rgb); c.show_text(txt); c.new_path()

def benson(c, cx, cy, R, expr, t, pop=0.0, look=(0, 0), closed=False):
    c.save()
    cy += 14 * math.sin(t * 2 * math.pi * .8)
    s = 1 + .12 * pop
    c.translate(cx, cy); c.scale(s, s)
    for k, a in ((1.55, .10), (1.3, .16)):
        c.set_source_rgba(.2, .9, 1, a); c.arc(0, 0, R * k, 0, 7); c.fill()
    g = cairo.RadialGradient(-R * .3, -R * .35, R * .1, 0, 0, R)
    g.add_color_stop_rgb(0, .72, 1, 1); g.add_color_stop_rgb(1, .0, .62, .88)
    c.set_source(g); c.arc(0, 0, R, 0, 7); c.fill()
    blink = 1 if (t % 3.2) > .12 else .1
    if closed: blink = .08
    ex = R * .38
    for sx in (-1, 1):
        c.save(); c.translate(sx * ex, -R * .12); c.scale(1, blink)
        sz = R * (.30 if expr == "shock" else .24)
        c.set_source_rgb(1, 1, 1); c.arc(0, 0, sz, 0, 7); c.fill()
        c.set_source_rgb(.05, .1, .2); c.arc(look[0] * sz * .45, look[1] * sz * .45, sz * (.34 if expr == "shock" else .5), 0, 7); c.fill()
        c.restore()
        c.set_source_rgb(.04, .2, .3); c.set_line_width(R * .07); c.set_line_cap(cairo.LINE_CAP_ROUND)
        by = -R * .5
        if expr in ("worried", "sad"): a0, a1 = (sx * -.12, 0)
        elif expr in ("angry", "smug"): a0, a1 = (sx * .12, 0)
        else: a0, a1 = (0, 0)
        if expr == "shock": by -= R * .1
        c.move_to(sx * ex - R * .2, by + R * (a0 if sx < 0 else a1) * -1 * 0); c.move_to(sx * ex - sx * R * .2, by - sx * a0 * R * -1 * 0 + (R * .1 if expr in ("worried", "sad") and sx > 0 else 0))
        c.line_to(sx * ex + sx * R * .2, by + (R * .1 if expr in ("worried", "sad") and sx < 0 else 0) - (R * .08 if expr in ("angry", "smug") and sx > 0 else 0)); c.stroke()
    c.set_source_rgb(.04, .2, .3); c.set_line_width(R * .07)
    my = R * .42
    if expr == "happy": c.arc(0, my - R * .15, R * .3, .15, math.pi - .15); c.stroke()
    elif expr == "smug": c.move_to(-R * .25, my); c.curve_to(-R * .1, my + R * .12, R * .2, my + R * .02, R * .32, my - R * .12); c.stroke()
    elif expr in ("worried", "sad"): c.arc(0, my + R * .25, R * .27, math.pi + .3, 2 * math.pi - .3); c.stroke()
    elif expr == "shock": c.arc(0, my, R * .13, 0, 7); c.fill()
    else: c.move_to(-R * .22, my); c.line_to(R * .22, my); c.stroke()
    c.restore()

def captions(c, words, idx, y=1560):
    lines, cur = [], []
    for i, w in enumerate(words):
        cur.append((i, w))
        if len(cur) >= 3 or (len(" ".join(x for _, x in cur)) > 16): lines.append(cur); cur = []
    if cur: lines.append(cur)
    size = 92
    c.select_font_face(FONT); c.set_font_size(size)
    for li, ln in enumerate(lines[:3]):
        parts = [w.upper() for _, w in ln]
        total = sum(c.text_extents(p + " ").x_advance for p in parts)
        x = W / 2 - total / 2; yy = y + li * 112
        for (i, _), p in zip(ln, parts):
            col = (1, .87, .2) if i == idx else (1, 1, 1)
            draw_text(c, p, x, yy, size, col, center=False)
            c.select_font_face(FONT); c.set_font_size(size)
            x += c.text_extents(p + " ").x_advance

# ---------------- scenes: draw(c, ts, p, beat) ts=time in beat, p=0..1 ----------------
def sc_venus(c, ts, p, b, t):
    cx, cy = 560, 1140
    g = cairo.RadialGradient(-80, cy, 10, -80, cy, 330); g.add_color_stop_rgba(0, 1, .9, .4, 1); g.add_color_stop_rgba(1, 1, .5, .1, 0)
    c.set_source(g); c.arc(-80, cy, 330, 0, 7); c.fill()
    c.set_source_rgba(1, 1, 1, .25); c.set_dash([10, 14]); c.set_line_width(3); c.arc(-80, cy, 640, -.6, .6); c.stroke(); c.set_dash([])
    R = 190
    gr = cairo.RadialGradient(cx - 60, cy - 70, 20, cx, cy, R); gr.add_color_stop_rgb(0, 1, .92, .65); gr.add_color_stop_rgb(1, .78, .55, .25)
    c.set_source(gr); c.arc(cx, cy, R, 0, 7); c.fill()
    spin = b.get("spin", 1) * t * .6
    c.save(); c.arc(cx, cy, R, 0, 7); c.clip()
    for k in range(5):
        ph = (spin + k * .55) % 2.8 - 1.4
        c.set_source_rgba(.55, .35, .15, .35); c.save(); c.translate(cx + ph * R * .9, cy); c.scale(.28, 1); c.arc(0, 0, R, 0, 7); c.set_line_width(14); c.stroke(); c.restore()
    c.restore()
    if b.get("badge"):
        draw_text(c, b["badge"], cx, cy + R + 130, 120, (1, .87, .2))

def sc_goldfish(c, ts, p, b, t):
    cx, cy, R = 540, 1170, 250
    c.set_source_rgba(.3, .7, 1, .35); c.rectangle(cx - R, cy - R * .55, 2 * R, R * 1.55); c.save(); c.arc(cx, cy, R, 0, 7); c.clip(); c.paint(); c.restore()
    c.set_source_rgba(1, 1, 1, .8); c.set_line_width(10); c.arc(cx, cy, R, 0, 7); c.stroke()
    fx = cx + 130 * math.sin(t * 1.3); fy = cy + 40 * math.sin(t * 2.1) + 30; d = 1 if math.cos(t * 1.3) > 0 else -1
    c.set_source_rgb(1, .55, .1); c.save(); c.translate(fx, fy); c.scale(d, 1)
    c.save(); c.scale(1.6, 1); c.arc(0, 0, 38, 0, 7); c.restore(); c.fill()
    c.move_to(-60, 0); c.line_to(-100, -32 + 8 * math.sin(t * 9)); c.line_to(-100, 32 + 8 * math.sin(t * 9)); c.close_path(); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(30, -8, 9, 0, 7); c.fill(); c.set_source_rgb(0, 0, 0); c.arc(33, -8, 4, 0, 7); c.fill(); c.restore()
    if b.get("bell"):
        c.save(); c.translate(cx + 300, cy - 280); c.rotate(.35 * math.sin(t * 9)); c.set_source_rgb(1, .85, .2)
        c.arc(0, 0, 55, math.pi, 2 * math.pi); c.rel_line_to(0, 40); c.line_to(-55, 40); c.close_path(); c.fill(); c.arc(0, 50, 12, 0, 7); c.fill(); c.restore()
    if b.get("badge"): draw_text(c, b["badge"], cx, cy + R + 140, 120, b.get("bc", (1, .87, .2)))

def sc_banana(c, ts, p, b, t):
    cx, cy = 540, 1230
    for k in range(3 if b.get("rings") else 0):
        ph = ((ts * .8) + k / 3) % 1
        c.set_source_rgba(.4, 1, .4, (1 - ph) * .6); c.set_line_width(8); c.arc(cx, cy - 120, 120 + ph * 280, 0, 7); c.stroke()
    c.set_source_rgb(1, .86, .15); c.set_line_width(90); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.arc(cx, cy - 130, 250, math.radians(25), math.radians(155)); c.stroke()
    c.set_source_rgb(.45, .3, .1); c.set_line_width(40); c.arc(cx, cy - 130, 250, math.radians(150), math.radians(156)); c.stroke()
    if b.get("badge"): draw_text(c, b["badge"], cx, cy + 250, 110, b.get("bc", (.5, 1, .5)))

def sc_tunnel(c, ts, p, b, t):
    cx, cy, R = 540, 1180, 330
    g = cairo.RadialGradient(cx, cy, 20, cx, cy, R); g.add_color_stop_rgb(0, 1, .6, .1); g.add_color_stop_rgb(.45, .75, .25, .1); g.add_color_stop_rgb(.7, .35, .2, .1); g.add_color_stop_rgb(.88, .2, .5, .25); g.add_color_stop_rgb(1, .15, .4, .85)
    c.set_source(g); c.arc(cx, cy, R, 0, 7); c.fill()
    c.set_source_rgba(0, 0, 0, .7); c.set_line_width(22); c.move_to(cx, cy - R); c.line_to(cx, cy + R); c.stroke()
    ph = (ts / 6.0) % 1
    y = cy - R * math.cos(2 * math.pi * ph * (1 if b.get("fall", True) else 0))
    if b.get("fall", True):
        c.set_source_rgb(.4, 1, 1); c.arc(cx, y, 26, 0, 7); c.fill()
        draw_text(c, f"T+{int(ph*84):02d} MIN", cx, cy - R - 40, 70, (1, 1, 1))
    if b.get("badge"): draw_text(c, b["badge"], cx, cy + R + 130, 110, b.get("bc", (1, .87, .2)))

def sc_count(c, ts, p, b, t):
    cx, cy = 540, 1180
    n = b.get("n")
    if n is not None: draw_text(c, n, cx, cy, 260, (1, .87, .2))
    frac = b.get("bar")
    if frac is not None:
        x0, w, y = 140, 800, cy + 160
        c.set_source_rgba(1, 1, 1, .2); c.rectangle(x0, y, w, 50); c.fill()
        f = frac * ease(ts / 1.2) if b.get("anim", True) else frac
        c.set_source_rgb(.3, .9, 1); c.rectangle(x0, y, w * f, 50); c.fill()
        draw_text(c, b.get("barlabel", ""), cx, y + 140, 90, (1, 1, 1))
    if b.get("badge"): draw_text(c, b["badge"], cx, cy + 420, 110, b.get("bc", (1, .87, .2)))

def badge(c, b, x, y, size=110, col=(1, .87, .2)):
    if b.get("badge"): draw_text(c, b["badge"], x, y, size if len(b["badge"]) < 14 else int(size * .72), b.get("bc", col))

def sc_mars(c, ts, p, b, t):
    c.set_source_rgb(.62, .22, .1); c.move_to(0, 1150)
    for x in range(0, W + 60, 60): c.line_to(x, 1150 + 40 * math.sin(x / 140 + 1) + 20 * math.sin(x / 47))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    c.set_source_rgb(.45, .14, .07); r = random.Random(7)
    for _ in range(9): c.save(); c.translate(r.uniform(60, W - 60), r.uniform(1260, 1400)); c.scale(1, .5); c.arc(0, 0, r.uniform(18, 45), 0, 7); c.fill(); c.restore()
    for k in range(25):  # blowing dust
        x = (k * 97 + t * 160) % (W + 100) - 50; y = 1000 + (k * 53) % 380
        c.set_source_rgba(1, .7, .5, .25); c.arc(x, y, 3, 0, 7); c.fill()
    if b.get("bubbles"):
        for k in range(6):
            ph = (ts * .9 + k / 6) % 1
            c.set_source_rgba(.8, .95, 1, 1 - ph); c.set_line_width(4); c.arc(540 + 60 * math.sin(k * 2.1), 760 - ph * 260, 10 + 8 * (k % 3), 0, 7); c.stroke()
    if b.get("read"): draw_text(c, b["read"], 540, 1120, 170, (.6, .9, 1))
    if b.get("timer") is not None:
        sec = min(b["timer"], int(ts / max(.1, 2.2) * b["timer"]))
        draw_text(c, f"0:{sec:02d}", 540, 1120, 200, (1, .35, .3) if sec >= b["timer"] else (1, 1, 1))
    badge(c, b, 540, 1120 if not (b.get("read") or b.get("timer")) else 1260)

def sc_octo(c, ts, p, b, t):
    cx, cy = 540, 1180
    sw = 120 * math.sin(t * 1.6) if b.get("swim") else 0
    hearts = b.get("hearts", 0)
    for i in range(hearts):
        hx = 330 + i * 210; hy = 960
        dead = b.get("stop") and i == 2
        beat = 0 if dead else max(0, math.sin(t * 7 + i)) ** 6 * .18
        c.save(); c.translate(hx, hy); c.scale(1 + beat, 1 + beat)
        c.set_source_rgb(*((.4, .4, .45) if dead else ((.25, .5, 1) if b.get("blue") else (1, .3, .4))))
        c.move_to(0, 30); c.curve_to(-70, -20, -40, -70, 0, -35); c.curve_to(40, -70, 70, -20, 0, 30); c.fill(); c.restore()
        draw_text(c, "BODY" if i == 2 else "GILL", hx, hy + 80, 44, (1, 1, 1))
    c.save(); c.translate(cx + sw, cy + 60)
    col = (.75, .3, .7)
    for k in range(8):
        a = math.pi * (.15 + .7 * k / 7)
        c.set_source_rgb(*col); c.set_line_width(26 - k % 2 * 4); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(0, 40)
        x1, y1 = math.cos(a) * 160, math.sin(a) * 150 + 40
        c.curve_to(x1 * .5, y1 * .6, x1 + 30 * math.sin(t * 3 + k), y1 + 30, x1 * 1.2 + 25 * math.sin(t * 2.5 + k), y1 + 90)
        c.stroke()
    c.set_source_rgb(*col); c.save(); c.scale(1, 1.15); c.arc(0, -30, 120, 0, 7); c.restore(); c.fill()
    for sx in (-1, 1):
        c.set_source_rgb(1, 1, 1); c.arc(sx * 45, -10, 22, 0, 7); c.fill(); c.set_source_rgb(0, 0, 0); c.arc(sx * 45, -6, 10, 0, 7); c.fill()
    c.restore()
    for k in range(10):
        ph = (t * .3 + k / 10) % 1
        c.set_source_rgba(1, 1, 1, .4 * (1 - ph)); c.set_line_width(3); c.arc((k * 131) % W, H - ph * 900, 8 + k % 3 * 4, 0, 7); c.stroke()
    badge(c, b, 540, 1560 - 150)

def sc_paper(c, ts, p, b, t):
    n = b.get("folds", 0)
    c.set_source_rgb(.35, .22, .12); c.rectangle(0, 1250, W, H); c.fill()
    w, h = 520.0, 330.0
    for i in range(n):
        if i % 2 == 0: w /= 2
        else: h /= 2
    sh = 10 * math.sin(t * 40) if b.get("shake") else 0
    thick = min(80, 2 * (2 ** n) ** .5)
    x, y = 540 - w / 2 + sh, 1250 - h - thick * .2
    for k in range(int(min(12, 2 ** n))):
        c.set_source_rgb(.85 - k * .02, .85 - k * .02, .82 - k * .02); c.rectangle(x + k * 2, y + k * thick / 12, w, h); c.fill()
    c.set_source_rgb(.97, .97, .94); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgba(0, 0, 0, .25); c.set_line_width(3); c.rectangle(x, y, w, h); c.stroke()
    draw_text(c, f"{2 ** n} LAYER{'S' if n else ''}", 540, 1380, 110, (1, .87, .2))
    badge(c, b, 540, 1120, 110, (1, .5, .4))

def sc_hum(c, ts, p, b, t):
    cx, cy = 540, 1160
    if not b.get("nonose"):
        c.set_source_rgb(.95, .72, .58)
        c.move_to(cx - 20, cy - 170); c.curve_to(cx + 40, cy - 60, cx + 110, cy + 40, cx + 60, cy + 80)
        c.curve_to(cx + 20, cy + 110, cx - 60, cy + 100, cx - 80, cy + 60); c.curve_to(cx - 60, cy, cx - 50, cy - 100, cx - 20, cy - 170); c.fill()
        c.set_source_rgb(.4, .2, .15)
        for sx in (-1, 1): c.save(); c.translate(cx - 10 + sx * 38, cy + 80); c.scale(1, .55); c.arc(0, 0, 16, 0, 7); c.fill(); c.restore()
        if b.get("pinch"):
            c.set_source_rgb(.9, .2, .25); c.rectangle(cx - 150, cy + 10, 300, 40); c.fill()
            c.set_source_rgb(.3, .3, .35); c.arc(cx, cy + 30, 18, 0, 7); c.fill()
            draw_text(c, "...", cx + 250, cy - 120, 120, (.6, .6, .7))
        if b.get("arrows"):
            for sx in (-1, 1):
                ph = (ts * 1.5) % 1
                c.set_source_rgba(.6, .9, 1, 1 - ph); c.set_line_width(10)
                c.move_to(cx - 10 + sx * 38, cy + 110 + ph * 120); c.rel_line_to(sx * 30, 60); c.stroke()
    if b.get("notes"):
        for k in range(5):
            ph = (ts * .6 + k / 5) % 1
            x = cx + 300 * math.sin(k * 1.7 + ph * 2) ; y = cy + 200 - ph * 500
            c.set_source_rgba(1, .87, .2, 1 - ph); c.arc(x, y, 22, 0, 7); c.fill(); c.set_line_width(7); c.move_to(x + 20, y); c.rel_line_to(0, -80); c.rel_line_to(30, 20); c.stroke()
    badge(c, b, 540, 1440, 96)

def sc_floor(c, ts, p, b, t):
    carpet = b.get("carpet")
    fy = 1250
    if carpet:
        c.set_source_rgb(.45, .15, .2); c.rectangle(0, fy, W, H); c.fill(); r = random.Random(3)
        for _ in range(500): c.set_source_rgba(.6, .25, .3, .7); c.rectangle(r.uniform(0, W), r.uniform(fy, H), 3, 10); c.fill()
    else:
        for i in range(0, W, 180):
            for j in range(fy, H, 180):
                c.set_source_rgb(*((.82, .82, .78) if ((i + j) // 180) % 2 else (.6, .62, .6))); c.rectangle(i, j, 180, 180); c.fill()
    oy = fy - 40
    if b.get("drop"): oy = 900 + (fy - 40 - 900) * min(1, (ts / .6) ** 2)
    if b.get("melon"):
        c.set_source_rgb(.15, .6, .2); c.arc(540, oy + 20, 120, math.pi, 2 * math.pi); c.fill()
        c.set_source_rgb(1, .3, .35); c.arc(540, oy + 20, 100, math.pi, 2 * math.pi); c.fill()
    else:
        c.set_source_rgb(.75, .5, .25); c.save(); c.translate(540, oy); c.scale(1, .45); c.arc(0, 0, 110, 0, 7); c.restore(); c.fill()
        c.set_source_rgb(.3, .15, .05)
        for dx, dy in ((-40, -10), (30, -15), (0, 15), (55, 10), (-60, 12)): c.arc(540 + dx, oy + dy, 9, 0, 7); c.fill()
    if b.get("germs"):
        r = random.Random(11)
        for k in range(14):
            sx = r.uniform(150, 930); ph = (ts * .8 + r.random()) % 1
            x = sx + (540 - sx) * ph; y = fy + 60 - 200 * math.sin(math.pi * ph)
            c.set_source_rgb(.4, 1, .3); c.arc(x, y, 14, 0, 7); c.fill()
    if b.get("clock"): draw_text(c, b["clock"], 540, 1120, 150)
    badge(c, b, 540, 1090, 100)

def sc_strip(c, ts, p, b, t):
    n = b.get("folds", 0); fy = 1250
    c.set_source_rgb(.42, .3, .18); c.rectangle(0, fy, W, H); c.fill()
    c.set_source_rgba(0, 0, 0, .25); c.set_line_width(4)
    for k in range(-6, 7):  # hallway floor boards in perspective
        c.move_to(540 + k * 40, fy); c.line_to(540 + k * 260, H); c.stroke()
    L = max(90, 3000 / 2 ** n)  # strip halves in length each fold
    th = min(170, 16 * 2 ** (n / 2))  # and doubles in layers (sqrt to keep it on screen)
    sh = 10 * math.sin(t * 40) if b.get("shake") else 0
    x0 = 540 - L / 2 + sh - (ts * 120 % 240 if n == 0 else 0)
    c.set_source_rgb(.97, .97, .94); c.rectangle(x0, fy - th, L, th); c.fill()
    c.set_source_rgba(0, 0, 0, .18); c.set_line_width(2)
    for k in range(1, min(14, 2 ** n)): c.move_to(x0, fy - th * k / min(14, 2 ** n)); c.rel_line_to(L, 0); c.stroke()
    if b.get("tear"):
        c.set_source_rgb(.42, .3, .18); c.move_to(540, fy - th - 5)
        for k in range(8): c.line_to(540 + (12 if k % 2 else -12), fy - th + k * th / 7)
        c.line_to(560, fy); c.line_to(560, fy - th - 5); c.close_path(); c.fill()
    draw_text(c, f"{2 ** n:,} LAYER{'S' if n else ''}", 540, 1420, 110, (1, .87, .2))
    badge(c, b, 540, 1100, 120)

def sc_earth(c, ts, p, b, t):
    cx, cy, R = 540, 1180, 260
    g = cairo.RadialGradient(cx - 80, cy - 90, 30, cx, cy, R); g.add_color_stop_rgb(0, .35, .65, 1); g.add_color_stop_rgb(1, .05, .22, .6)
    c.set_source(g); c.arc(cx, cy, R, 0, 7); c.fill()
    spin = (0 if b.get("stop") else t) * .5 + 1.3
    c.save(); c.arc(cx, cy, R, 0, 7); c.clip(); c.set_source_rgb(.25, .7, .3)
    for k, (yy, rr) in enumerate(((-120, 70), (10, 95), (120, 60), (-30, 50))):
        ph = (spin + k * .8) % 3.2 - 1.6
        c.save(); c.translate(cx + ph * R, cy + yy); c.scale(.6 + .4 * math.cos(ph), 1); c.arc(0, 0, rr, 0, 7); c.restore(); c.fill()
    c.restore()
    c.set_source_rgba(1, 1, 1, .5); c.set_dash([14, 12]); c.set_line_width(4); c.move_to(cx - R, cy); c.line_to(cx + R, cy); c.stroke(); c.set_dash([])
    if not b.get("stop"):
        c.set_source_rgb(1, .87, .2); c.set_line_width(10); c.arc(cx, cy, R + 40, math.pi * 1.15, math.pi * 1.85); c.stroke()
        c.move_to(cx + (R + 40) * math.cos(math.pi * 1.85) + 30, cy + (R + 40) * math.sin(math.pi * 1.85) + 10); c.rel_line_to(-50, -30); c.rel_line_to(5, 55); c.close_path(); c.fill()
    if b.get("fling"):
        r = random.Random(5)
        for k in range(16):
            ph = (ts * .9 + r.random()) % 1; y = cy - R + r.uniform(0, 2 * R); x = cx - 200 + ph * 900
            c.set_source_rgba(1, 1, 1, .6 * (1 - ph)); c.set_line_width(5); c.move_to(x - 120, y); c.line_to(x, y); c.stroke()
            c.set_source_rgb(*((.9, .4, .3) if k % 3 == 0 else (.95, .95, .9))); c.rectangle(x, y - 14, 28, 28); c.fill()
    badge(c, b, 540, 1560 - 120, 110)

def lemon_at(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    g = cairo.RadialGradient(-40, -40, 10, 0, 0, 150); g.add_color_stop_rgb(0, 1, 1, .55); g.add_color_stop_rgb(1, .95, .8, .05)
    c.set_source(g); c.save(); c.scale(1.45, 1); c.arc(0, 0, 110, 0, 7); c.restore(); c.fill()
    c.move_to(150, -10); c.line_to(190, 0); c.line_to(150, 10); c.fill()
    c.restore()

def sc_lemon(c, ts, p, b, t):
    if b.get("many"):
        k = int(min(48, 2 + ts * 16))
        for i in range(k): lemon_at(c, 150 + (i % 8) * 112, 990 + (i // 8) * 80, .32)
        badge(c, b, 540, 1520 - 80, 120); return
    cx, cy = 400, 1230
    lemon_at(c, cx, cy, 1)
    if b.get("wires"):
        c.set_source_rgb(.6, .62, .65); c.rectangle(cx - 70, cy - 190, 20, 150); c.fill()
        c.set_source_rgb(.85, .5, .25); c.arc(cx + 60, cy - 100, 38, 0, 7); c.fill()
        for (x0, col) in ((cx - 60, (.2, .2, .2)), (cx + 60, (.9, .2, .2))):
            c.set_source_rgb(*col); c.set_line_width(8); c.move_to(x0, cy - 190 if x0 < cx else cy - 138)
            c.curve_to(x0, 900, 820, 900, 820, 1080); c.stroke()
        flick = .5 + .5 * math.sin(t * 20)
        c.set_source_rgba(1, 1, .4, .4 * flick); c.arc(cx, cy - 150, 40, 0, 7); c.fill()
    px, py = 820, 1150
    c.set_source_rgb(.12, .12, .14); c.rectangle(px - 80, py - 70, 160, 290); c.fill()
    c.set_source_rgb(.2, .25, .3); c.rectangle(px - 66, py - 52, 132, 250); c.fill()
    lvl = 0 if b.get("phone") else .02
    c.set_source_rgb(1, 1, 1); c.set_line_width(5); c.rectangle(px - 34, py + 40, 68, 32); c.stroke()
    c.set_source_rgb(1, .3, .3); c.rectangle(px - 31, py + 43, max(2, 62 * lvl), 26); c.fill()
    if b.get("phone"): draw_text(c, "0%", px, py + 150, 60, (1, .4, .3))
    badge(c, b, 540, 1520 - 80, 120)

def sc_shadow(c, ts, p, b, t):
    fy = 1250
    noon = b.get("noon")
    sx = 540 if noon else 160
    c.set_source_rgb(1, .95, .6); c.arc(sx, 230 if noon else 420, 70, 0, 7); c.fill()
    c.set_source_rgb(.85, .72, .45); c.rectangle(0, fy, W, H); c.fill()
    off = (t * 600) % 240 if b.get("run") else 0
    c.set_source_rgba(0, 0, 0, .15)
    for k in range(-1, 6): c.rectangle(k * 240 - off, fy + 60, 120, 14); c.fill()
    s = 1.0
    if b.get("stretch"): s = 1.6 + .2 * math.sin(t * 6)
    if noon: s = .55
    if b.get("vanish"): s = .55 * (1 - ease(ts / 2.5))
    if b.get("gone"): s = 0
    if s > .01:
        dx = 0 if noon else 120 * s
        c.save(); c.translate(540 + dx, fy + 40); c.scale(1, .22); c.set_source_rgba(.1, .08, .05, .8); c.arc(0, 0, 150 * max(s, .3) * (1 if not noon else s / .55), 0, 7); c.restore(); c.fill()
        if b.get("run"):
            for sxn in (-1, 1): c.set_source_rgba(.1, .08, .05, .8); c.arc(540 + dx + sxn * 60, fy + 20, 14, 0, 7); c.fill()
    if b.get("flag") or b.get("run"):
        fxp = 900 if b.get("flag") else 1000 - (ts * 40)
        c.set_source_rgb(.3, .3, .3); c.rectangle(fxp, fy - 260, 10, 260); c.fill()
        c.set_source_rgb(1, .3, .3); c.move_to(fxp + 10, fy - 260); c.line_to(fxp + 120, fy - 225 + 8 * math.sin(t * 8)); c.line_to(fxp + 10, fy - 190); c.close_path(); c.fill()
    badge(c, b, 540, 1100, 120)

def sc_storm(c, ts, p, b, t):
    bx, top = 820, 820
    c.set_source_rgb(.18, .18, .22)
    for (w, h) in ((260, 0), (190, 120), (130, 220), (80, 300)):
        c.rectangle(bx - w / 2, top + h + 160, w, H)
    c.fill(); c.rectangle(bx - 8, top, 16, 200); c.fill()
    c.set_source_rgba(1, .9, .5, .5)
    for i in range(6):
        for j in range(10): c.rectangle(bx - 100 + i * 36, 1220 + j * 70, 14, 30)
    c.fill()
    r = random.Random(9)
    for k in range(18):
        c.set_source_rgba(.35, .35, .42, .9); c.arc(r.uniform(0, W), r.uniform(-90, 30), r.uniform(60, 120), 0, 7); c.fill()
    period = 2.2
    ph = (ts % period) / period
    if b.get("hit") and ph < .18:
        tx, ty = (540, 720) if b.get("zap") else (bx, top)
        rr = random.Random(int(t * 30))
        c.set_source_rgb(1, 1, .8); c.set_line_width(14); c.move_to(tx + rr.uniform(-80, 80), 0)
        for k in range(1, 7): c.line_to(tx + rr.uniform(-70, 70) * (1 - k / 7), ty * k / 7)
        c.line_to(tx, ty); c.stroke()
        c.set_source_rgba(1, 1, 1, .35 * (1 - ph / .18)); c.paint()
    badge(c, b, 540, 1100, 100)

def sc_deep(c, ts, p, b, t):
    d = b.get("depth", 0)
    if b.get("sink"): d = d + 2500 * ease(ts / 3)
    if b.get("rise"): d = 4000 * (1 - ease(ts / 1.5))
    dark = min(.85, d / 11000)
    c.set_source_rgba(0, 0, .02, dark); c.paint()
    for k in range(12):  # bubbles rise past
        ph = (t * .4 + k / 12) % 1
        c.set_source_rgba(.7, .9, 1, .5 * (1 - ph)); c.set_line_width(3); c.arc(120 + (k * 173) % 840, 1500 - ph * 900, 6 + k % 3 * 5, 0, 7); c.stroke()
    x0, y0, h = 960, 880, 560  # depth bar
    c.set_source_rgba(1, 1, 1, .25); c.rectangle(x0 - 10, y0, 20, h); c.fill()
    m = y0 + h * min(1, d / 11000)
    c.set_source_rgb(1, .87, .2); c.arc(x0, m, 22, 0, 7); c.fill()
    draw_text(c, f"{int(d):,} M", 540, 1250, 150, (.6, .9, 1))
    if b.get("glow"):
        for k, (x, y) in enumerate(((220, 1000), (760, 1080), (330, 1400))):
            pulse = .5 + .5 * math.sin(t * 3 + k)
            g = cairo.RadialGradient(x, y, 2, x, y, 60); g.add_color_stop_rgba(0, .5, 1, .9, .9 * pulse); g.add_color_stop_rgba(1, .5, 1, .9, 0)
            c.set_source(g); c.arc(x, y, 60, 0, 7); c.fill()
            c.set_source_rgba(.3, .5, .6, .8); c.save(); c.translate(x + 40, y + 60); c.scale(1.6, 1); c.arc(0, 0, 30, 0, 7); c.restore(); c.fill()
    badge(c, b, 540, 1420, 110)

def sc_wombat(c, ts, p, b, t):
    fy = 1250
    c.set_source_rgb(.35, .5, .2); c.rectangle(0, fy, W, H); c.fill()
    if b.get("rock"):
        c.set_source_rgb(.5, .5, .52); c.save(); c.translate(760, fy + 10); c.scale(1.6, 1); c.arc(0, 0, 90, math.pi, 2 * math.pi); c.restore(); c.fill()
    wx, wy = 330, fy - 80  # wombat
    c.set_source_rgb(.45, .33, .22); c.save(); c.translate(wx, wy); c.scale(1.5, 1); c.arc(0, 0, 110, 0, 7); c.restore(); c.fill()
    c.arc(wx + 150, wy - 40, 70, 0, 7); c.fill()
    for ex in (125, 175): c.arc(wx + ex, wy - 105, 22, 0, 7); c.fill()
    c.set_source_rgb(.15, .1, .08); c.arc(wx + 205, wy - 30, 20, 0, 7); c.fill()
    c.set_source_rgb(0, 0, 0); c.arc(wx + 165, wy - 55, 8, 0, 7); c.fill()
    for lx in (-90, -30, 60, 110): c.set_source_rgb(.38, .28, .18); c.rectangle(wx + lx, wy + 70, 34, 50 + 6 * math.sin(t * 6 + lx)); c.fill()
    n = b.get("cubes", 0); shown = min(n, 1 + int(ts * 6))
    for i in range(shown):
        if b.get("rock"): x, y = 680 + (i % 4) * 52, fy - 80 - (i // 4) * 52
        else: x, y = 520 + (i % 6) * 70, fy - 50 - (i // 6) * 55
        c.set_source_rgb(.33, .22, .12); c.rectangle(x, y, 48, 48); c.fill()
        c.set_source_rgba(0, 0, 0, .3); c.set_line_width(3); c.rectangle(x, y, 48, 48); c.stroke()
    badge(c, b, 540, 1440, 110)

def egg_at(c, x, y, s, crack=False):
    c.save(); c.translate(x, y); c.scale(s * .78, s)
    g = cairo.RadialGradient(-30, -40, 10, 0, 0, 130); g.add_color_stop_rgb(0, 1, .97, .9); g.add_color_stop_rgb(1, .9, .78, .6)
    c.set_source(g); c.arc(0, 0, 120, 0, 7); c.fill(); c.restore()

def sc_egg(c, ts, p, b, t):
    fy = 1300
    c.set_source_rgb(.45, .3, .18); c.rectangle(0, fy, W, H); c.fill()
    if b.get("carton"):
        c.set_source_rgb(.75, .7, .62); c.rectangle(170, fy - 70, 740, 90); c.fill()
        for i in range(6): egg_at(c, 230 + i * 124, fy - 100, .45)
        c.set_source_rgb(.6, .42, .25); c.rectangle(150, fy - 190 - 8 * math.sin(t * 3), 780, 30); c.fill()
        draw_text(c, "?", 540, fy - 260, 160, (1, .87, .2))
    else:
        p1 = b.get("press", 0); p0 = b.get("pfrom", p1)
        pr = p0 + (p1 - p0) * ease(ts / .8)
        sq = 1 - .02 * pr + .008 * math.sin(t * 30) * pr
        ex, ey = 540, 1150
        egg_at(c, ex, ey, sq)
        if b.get("spot"):  # one sharp point -> crack
            c.set_source_rgb(1, .4, .3); c.set_line_width(14); c.move_to(ex + 200, ey - 40); c.line_to(ex + 105, ey - 15); c.stroke()
            c.move_to(ex + 95, ey - 12); c.line_to(ex + 130, ey - 40); c.line_to(ex + 130, ey + 10); c.close_path(); c.fill()
            if ts > .6:
                c.set_source_rgb(.35, .25, .15); c.set_line_width(5); c.move_to(ex + 88, ey - 15)
                for k in range(5): c.line_to(ex + 88 - 18 * (k + 1), ey - 15 + (20 if k % 2 else -18))
                c.stroke()
        elif pr > 0:  # even squeeze: arrows all around
            for k in range(10):
                a0 = 2 * math.pi * k / 10; r0 = 220 - 25 * pr + 6 * math.sin(t * 12)
                x1, y1 = ex + r0 * math.cos(a0) * .85, ey + r0 * math.sin(a0)
                x2, y2 = ex + (r0 - 55) * math.cos(a0) * .85, ey + (r0 - 55) * math.sin(a0)
                c.set_source_rgba(1, .55, .2, .4 + .6 * pr); c.set_line_width(10); c.move_to(x1, y1); c.line_to(x2, y2); c.stroke()
        bx, by = 830, 1000  # squeeze meter
        c.set_source_rgba(1, 1, 1, .25); c.rectangle(bx, by, 40, 300); c.fill()
        c.set_source_rgb(1, .5, .25); c.rectangle(bx, by + 300 * (1 - pr), 40, 300 * pr); c.fill()
        draw_text(c, "SQUEEZE", bx + 20, by + 350, 44, (1, 1, 1))
    badge(c, b, 540, 1420, 100)

def sc_brain(c, ts, p, b, t):
    cx, cy = 540, 1140
    s = .35 if b.get("tiny") else 1
    s = s if not b.get("tiny") else 1 - .65 * ease(ts / .8)
    lit = b.get("lit", 0)
    c.save(); c.translate(cx, cy); c.scale(s, s)
    c.set_source_rgb(.95, .6, .7)
    for (x, y, r) in ((-120, -40, 120), (0, -90, 130), (120, -40, 120), (-60, 50, 110), (70, 50, 110)):
        c.arc(x, y, r, 0, 7); c.fill()
    c.set_source_rgba(.6, .25, .35, .7); c.set_line_width(9)
    for k in range(7):
        c.move_to(-200 + k * 60, -120 + (k % 2) * 40); c.curve_to(-170 + k * 60, -40, -230 + k * 60, 40, -190 + k * 60, 110); c.stroke()
    n = 20
    for i in range(n):
        on = i < n * lit if lit < 1 else True
        x = -180 + (i * 97) % 360; y = -130 + (i * 61) % 230
        pulse = .5 + .5 * math.sin(t * 5 + i)
        if on:
            g = cairo.RadialGradient(x, y, 2, x, y, 50); g.add_color_stop_rgba(0, 1, 1, .5, .9 * pulse); g.add_color_stop_rgba(1, 1, 1, .5, 0)
            c.set_source(g); c.arc(x, y, 50, 0, 7); c.fill()
    c.restore()
    if not b.get("tiny"): draw_text(c, f"{int(lit * 100)}%", 540, 1190, 150, (1, 1, 1))
    badge(c, b, 540, 1435, 96)

def sc_ice(c, ts, p, b, t):
    fy = 1230
    c.set_source_rgb(.3, .3, .32); c.rectangle(0, fy + 120, W, H); c.fill()
    g = cairo.LinearGradient(80, 0, 500, 0); g.add_color_stop_rgb(0, .55, .58, .62); g.add_color_stop_rgb(.5, .85, .88, .9); g.add_color_stop_rgb(1, .55, .58, .62)
    c.set_source(g); c.rectangle(80, fy, 420, 70); c.fill()
    c.set_source_rgb(.6, .4, .22); c.rectangle(580, fy, 420, 70); c.fill()
    c.set_source_rgba(.35, .22, .1, .6); c.set_line_width(4)
    for k in range(4): c.move_to(580, fy + 12 + k * 15); c.curve_to(720, fy + 5 + k * 15, 860, fy + 25 + k * 15, 1000, fy + 12 + k * 15); c.stroke()
    m0 = b.get("melt", (0, 0)); prev = b.get("prev", (max(0, m0[0] - .3), max(0, m0[1] - .08)))
    k = ease(ts / 2)
    for j, cx in enumerate((290, 790)):
        m = prev[j] + (m0[j] - prev[j]) * k
        sz = 150 * (1 - m)
        c.set_source_rgba(.5, .75, 1, .5); c.save(); c.translate(cx, fy); c.scale(1, .18); c.arc(0, 0, 60 + 160 * m, 0, 7); c.restore(); c.fill()
        if sz > 4:
            c.set_source_rgba(.85, .95, 1, .9); c.rectangle(cx - sz / 2, fy - sz, sz, sz); c.fill()
            c.set_source_rgba(1, 1, 1, .9); c.set_line_width(4); c.rectangle(cx - sz / 2, fy - sz, sz, sz); c.stroke()
        draw_text(c, ("METAL", "WOOD")[j], cx, fy + 150, 70, (1, 1, 1))
    badge(c, b, 540, 1060, 110)

def sc_carton(c, ts, p, b, t):
    fy = 1330
    c.set_source_rgb(.4, .28, .16); c.rectangle(0, fy, W, H); c.fill()
    c.set_source_rgb(.78, .72, .62); c.rectangle(120, fy - 120, 840, 140); c.fill()
    c.set_source_rgba(0, 0, 0, .15)
    for i in range(1, 6): c.rectangle(120 + i * 140, fy - 120, 6, 140)
    c.fill()
    for row in range(2):
        for i in range(9 if row == 0 else 9):
            x = 170 + i * 92 + (46 if row else 0) * 0; y = fy - 150 + row * 30
            if row == 1: continue
            egg_at(c, x, y, .36)
    if b.get("cracked") and ts > .25:
        x, y = 538, fy - 150
        c.set_source_rgb(.35, .25, .15); c.set_line_width(5); c.move_to(x - 30, y - 30)
        for k in range(5): c.line_to(x - 30 + 14 * (k + 1), y - 30 + (16 if k % 2 else -12))
        c.stroke()
        c.set_source_rgba(1, .85, .2, .9); c.save(); c.translate(x, fy - 100); c.scale(2.2, .5); c.arc(0, 0, 40 * ease((ts - .25) / .6), 0, 7); c.restore(); c.fill()
    if b.get("share"):
        for i in range(9):
            x = 170 + i * 92; yy = fy - 250 + 12 * math.sin(t * 6 + i)
            c.set_source_rgba(1, .87, .2, .9); c.set_line_width(7); c.move_to(x, yy - 50); c.line_to(x, yy); c.stroke()
            c.move_to(x - 16, yy - 14); c.line_to(x, yy + 6); c.line_to(x + 16, yy - 14); c.stroke()
    badge(c, b, 540, 1440, 100)

def sc_sneeze(c, ts, p, b, t):
    c.set_source_rgb(.3, .27, .32); c.rectangle(0, 1250, W, H); c.fill()
    c.set_source_rgb(.55, .4, .3); c.rectangle(380, 1150, 320, 30); c.fill()
    c.set_source_rgb(.15, .15, .15); c.rectangle(500, 1060, 80, 90); c.fill()  # pepper shaker
    c.set_source_rgb(.85, .85, .85); c.arc(540, 1060, 40, math.pi, 2 * math.pi); c.fill()
    if b.get("pepper"):
        r = random.Random(3)
        for k in range(30):
            ph = (ts * .8 + k / 30) % 1
            c.set_source_rgba(.1, .1, .1, .8); c.arc(540 + r.uniform(-60, 60) * (1 - ph), 1000 - ph * 180, 4, 0, 7); c.fill()
    bl = b.get("build", 0)
    if bl:
        c.set_source_rgba(1, .4, .3, .5 * bl); c.set_line_width(8)
        for k in range(3): c.arc(540, 720, 200 + k * 40 + 10 * math.sin(t * 9), -2.4, -.7); c.stroke()
    if b.get("blast"):
        k = ease(ts / .5)
        for i in range(16):
            a = -math.pi / 2 + (i - 8) * .12
            rr = 200 + 450 * k
            c.set_source_rgba(.8, .95, 1, .7 * (1 - k * .6)); c.arc(540 + rr * math.cos(a) * .9, 800 + rr * .5 + 60 * math.sin(i), 18 + i % 4 * 8, 0, 7); c.fill()
    if b.get("tally"):
        n = min(b["tally"], 1 + int(ts * 6))
        c.set_source_rgb(1, 1, 1); c.set_line_width(10)
        for i in range(n):
            g, j = divmod(i, 5)
            x0 = 200 + g * 220
            if j < 4: c.move_to(x0 + j * 36, 1300); c.line_to(x0 + j * 36, 1420)
            else: c.move_to(x0 - 20, 1400); c.line_to(x0 + 130, 1320)
            c.stroke()
    badge(c, b, 540, 1430, 100)

def sc_moon(c, ts, p, b, t):
    m1 = b.get("moon", 1); m0 = b.get("mfrom", m1); m = m0 + (m1 - m0) * ease(ts / 1.2)
    c.set_source_rgba(0, 0, 0, .55 * (1 - m)); c.paint()
    if m > .02 and not b.get("carry"):
        g = cairo.RadialGradient(900, 560, 10, 900, 560, 230); g.add_color_stop_rgba(0, 1, 1, .9, .35 * m); g.add_color_stop_rgba(1, 1, 1, .9, 0)
        c.set_source(g); c.arc(900, 560, 230, 0, 7); c.fill()
        c.set_source_rgba(.92, .92, .86, m); c.arc(900, 560, 110, 0, 7); c.fill()
        c.set_source_rgba(.7, .7, .66, m)
        for (x, y, r) in ((870, 530, 22), (930, 590, 16), (920, 520, 10)): c.arc(x, y, r, 0, 7); c.fill()
    elif not b.get("carry"):
        c.set_source_rgba(1, 1, 1, .5); c.set_line_width(4); c.set_dash([14, 12]); c.arc(900, 560, 110, 0, 7); c.stroke(); c.set_dash([])
    if b.get("carry"):
        x = 300 + 380 * ease(ts / 1.5); y = 560 - 260 * ease(ts / 1.5)
        c.set_source_rgb(.92, .92, .86); c.arc(x + 240, y, 90, 0, 7); c.fill()
    td1 = b.get("tide", 1); td0 = b.get("tfrom", td1); td = td0 + (td1 - td0) * ease(ts / 1.5)
    if b.get("tide") is not None or b.get("crab"):
        sea = 1260 - 120 * td * (.5 + .5 * math.sin(t * 1.6))
        c.set_source_rgb(.55, .45, .28); c.rectangle(0, 1330, W, H); c.fill()
        c.set_source_rgba(.15, .45, .8, .9); c.move_to(0, sea)
        for x in range(0, W + 40, 40): c.line_to(x, sea + 14 * math.sin(x / 70 + t * 3))
        c.line_to(W, 1330); c.line_to(0, 1330); c.close_path(); c.fill()
        if b.get("crab"):
            cx = 300 + 160 * math.sin(t * 1.3)
            c.set_source_rgb(.9, .3, .2); c.save(); c.translate(cx, 1370); c.scale(1.4, 1); c.arc(0, 0, 40, 0, 7); c.restore(); c.fill()
            for sx in (-1, 1): c.arc(cx + sx * 75, 1335, 18, 0, 7); c.fill()
            draw_text(c, "?", cx + 70, 1300, 90, (1, 1, 1))
    if b.get("tilt"):
        a = math.radians(23.4 + 12 * math.sin(t * 1.4))
        c.save(); c.translate(540, 1180); c.rotate(a)
        c.set_source_rgb(.2, .5, .9); c.arc(0, 0, 150, 0, 7); c.fill()
        c.set_source_rgb(.3, .7, .35); c.arc(-40, -30, 60, 0, 7); c.arc(60, 50, 45, 0, 7); c.fill()
        c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.move_to(0, -220); c.line_to(0, 220); c.stroke()
        c.restore()
    badge(c, b, 540, 1440 if (b.get("tide") is not None or b.get("tilt")) else 1180, 100)

def sc_honey(c, ts, p, b, t):
    fy = 1340
    if b.get("tomb"):
        c.set_source_rgb(.55, .42, .22); c.move_to(80, fy); c.line_to(330, fy - 330); c.line_to(580, fy); c.close_path(); c.fill()
        c.set_source_rgb(.45, .34, .18); c.move_to(520, fy); c.line_to(720, fy - 260); c.line_to(920, fy); c.close_path(); c.fill()
    c.set_source_rgb(.35, .22, .12); c.rectangle(0, fy, W, H); c.fill()
    jx, jy = (820, 1160) if b.get("tomb") else (540, 1150)
    c.set_source_rgba(.95, .95, 1, .35); c.rectangle(jx - 130, jy - 160, 260, 300); c.fill()
    lvl = jy - 120 + 6 * math.sin(t * 2)
    g = cairo.LinearGradient(0, lvl, 0, jy + 140); g.add_color_stop_rgb(0, 1, .75, .15); g.add_color_stop_rgb(1, .8, .45, .05)
    c.set_source(g); c.rectangle(jx - 118, lvl, 236, jy + 140 - lvl); c.fill()
    c.set_source_rgb(.85, .3, .2); c.rectangle(jx - 140, jy - 200, 280, 44); c.fill()
    if b.get("crystal"):
        r = random.Random(5)
        for _ in range(26):
            c.set_source_rgba(1, 1, .9, .85); x = jx + r.uniform(-100, 100); y = jy + r.uniform(-90, 120)
            c.move_to(x, y - 10); c.line_to(x + 8, y); c.line_to(x, y + 10); c.line_to(x - 8, y); c.close_path(); c.fill()
    if b.get("germs"):
        k = ease(ts / 2)
        for i in range(6):
            a = i * 1.05 + t * .6; rr = 260
            x, y = jx + rr * math.cos(a), jy + rr * math.sin(a) * .6
            sz = 34 * (1 - .7 * k)
            c.set_source_rgba(.4, .9, .3, .9); c.arc(x, y, sz, 0, 7); c.fill()
            c.set_source_rgb(0, 0, 0); c.arc(x - sz * .3, y - sz * .2, sz * .15, 0, 7); c.arc(x + sz * .3, y - sz * .2, sz * .15, 0, 7); c.fill()
    if b.get("bee"):
        bx, by = jx - 260 + 60 * math.sin(t * 2.3), jy - 260 + 40 * math.sin(t * 3.1)
        c.set_source_rgba(1, 1, 1, .7); c.arc(bx - 10, by - 40 + 8 * math.sin(t * 40), 26, 0, 7); c.arc(bx + 22, by - 40 - 8 * math.sin(t * 40), 26, 0, 7); c.fill()
        c.set_source_rgb(1, .8, .1); c.save(); c.translate(bx, by); c.scale(1.4, 1); c.arc(0, 0, 34, 0, 7); c.restore(); c.fill()
        c.set_source_rgb(.1, .1, .1)
        for dx in (-18, 6): c.rectangle(bx + dx, by - 32, 12, 64)
        c.fill()
    badge(c, b, 540, 1440, 100)

def sc_dollar(c, ts, p, b, t):
    fy = 1450
    c.set_source_rgb(.18, .3, .2); c.rectangle(0, fy, W, H); c.fill()
    def bill(x, y, a=0):
        c.save(); c.translate(x, y); c.rotate(a)
        c.set_source_rgb(.55, .75, .5); c.rectangle(-55, -125, 110, 250); c.fill()
        c.set_source_rgb(.3, .5, .3); c.set_line_width(5); c.rectangle(-45, -115, 90, 230); c.stroke()
        c.arc(0, 0, 30, 0, 7); c.stroke(); draw_text(c, "$1", 0, 18, 44, (.2, .4, .2), stroke=False)
        c.restore()
    if b.get("hand"):
        c.set_source_rgb(.95, .78, .62)
        c.rectangle(700, 1100, 140, 90); c.fill()
        for k, dy in enumerate((-34, 34)):
            gap = 70 if not b.get("miss") else 70 - 45 * ease((ts - .35) / .2)
            c.arc(760 if k == 0 else 760, 1145 + (dy * gap / 70), 26, 0, 7); c.fill()
            c.rectangle(600, 1145 + (dy * gap / 70) - 22, 160, 44); c.fill()
    if b.get("drop"):
        y = 1050 + .5 * 9.81 * 900 * max(0, ts - .1) ** 2
        if y < fy + 200: bill(600, min(y, fy - 125))
    elif b.get("bill") is not None and not b.get("stack"):
        bill(600 if b["bill"] == 0 else 930, 1050 if b["bill"] == 0 else 1320, 0 if b["bill"] == 0 else 1.45)
    if b.get("timer") is not None:
        sec = b["timer"] * ease(ts / 1.2)
        c.set_source_rgba(1, 1, 1, .2); c.arc(540, 1150, 170, 0, 7); c.fill()
        c.set_source_rgb(1, .87, .2); c.move_to(540, 1150); c.arc(540, 1150, 170, -math.pi / 2, -math.pi / 2 + 2 * math.pi * sec / .3); c.close_path(); c.fill()
        draw_text(c, f"{sec:.2f} S", 540, 1180, 90, (1, 1, 1))
    if b.get("stack"):
        n = min(b["stack"], 1 + int(ts * 5))
        for i in range(n): bill(240 + i * 72, 1180 - 8 * (i % 2), .12 * math.sin(i))
    badge(c, b, 540, 1430, 100)

def therm(c, x, y, val, lo=-90, hi=100, label=None):
    c.set_source_rgba(1, 1, 1, .9); c.rectangle(x - 22, y - 300, 44, 300); c.fill(); c.arc(x, y + 10, 44, 0, 7); c.fill()
    f = max(0, min(1, (val - lo) / (hi - lo)))
    col = (.3, .7, 1) if val < 30 else (1, .35, .25)
    c.set_source_rgb(*col); c.arc(x, y + 10, 34, 0, 7); c.fill(); c.rectangle(x - 12, y - 300 * f, 24, 300 * f + 10); c.fill()
    draw_text(c, f"{val:.0f}°C" if abs(val - round(val)) < .05 else f"{val:.1f}°C", x, y + 130, 70, (1, 1, 1))
    if label: draw_text(c, label, x, y - 330, 48, (1, 1, 1))

def penguin(c, x, y, s=1, flip=1):
    c.save(); c.translate(x, y); c.scale(s * flip, s)
    c.set_source_rgb(.08, .09, .12); c.save(); c.scale(1, 1.6); c.arc(0, 0, 50, 0, 7); c.restore(); c.fill()
    c.arc(0, -95, 36, 0, 7); c.fill()
    c.set_source_rgb(.97, .97, .95); c.save(); c.translate(6, 8); c.scale(.7, 1.3); c.arc(0, 0, 44, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(1, .7, .15); c.arc(14, -88, 12, 0, 7); c.fill()
    c.move_to(30, -98); c.line_to(52, -92); c.line_to(30, -86); c.close_path(); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(16, -104, 6, 0, 7); c.fill(); c.set_source_rgb(0, 0, 0); c.arc(18, -104, 3, 0, 7); c.fill()
    c.restore()

def sc_polar(c, ts, p, b, t):
    fy = 1260
    c.set_source_rgb(.88, .93, .98); c.move_to(0, fy)
    for x in range(0, W + 60, 60): c.line_to(x, fy + 18 * math.sin(x / 120))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    r = random.Random(11)
    for k in range(60):  # blowing snow
        x = (r.uniform(0, W) + t * 260 * r.uniform(.6, 1.4)) % W; y = r.uniform(300, 1300)
        c.set_source_rgba(1, 1, 1, .7); c.arc(x, y, r.uniform(2, 5), 0, 7); c.fill()
    if b.get("temp") is not None:
        v1 = b["temp"]; v0 = b.get("tfrom", v1); therm(c, 900, 1120, v0 + (v1 - v0) * ease(ts / 1.2), -90, 30)
    if b.get("breath"):
        for k in range(14):
            ph = (ts * .7 + k / 14) % 1
            c.set_source_rgba(1, 1, 1, .8 * (1 - ph)); c.arc(560 + 260 * ph + 30 * math.sin(k), 760 + 40 * math.sin(k * 2) - 80 * ph, 6 + 10 * ph, 0, 7); c.fill()
    fr = b.get("frost", 0)
    if fr:
        c.set_source_rgba(.8, .95, 1, .35 * fr); c.arc(540, 720, 175, 0, 7); c.fill()
        c.set_source_rgba(1, 1, 1, .9); c.set_line_width(4)
        for k in range(8):
            a = k * .785; c.move_to(540 + 150 * math.cos(a), 720 + 150 * math.sin(a)); c.line_to(540 + 190 * math.cos(a), 720 + 190 * math.sin(a)); c.stroke()
    if b.get("penguins"):
        sh = b.get("shuffle")
        spots = [(-330, 0), (-200, 20), (200, 20), (330, 0), (-260, -90), (260, -90), (-130, -110), (130, -110), (-400, 60), (400, 60)]
        for i, (dx, dy) in enumerate(spots):
            ox = 18 * math.sin(t * 2 + i) if sh else 3 * math.sin(t * 3 + i)
            penguin(c, 540 + dx + ox, 1210 + dy, .95, 1 if dx < 0 else -1)
        if b.get("warm"):
            g = cairo.RadialGradient(540, 1100, 20, 540, 1100, 260); g.add_color_stop_rgba(0, 1, .6, .2, .45); g.add_color_stop_rgba(1, 1, .6, .2, 0)
            c.set_source(g); c.arc(540, 1100, 260, 0, 7); c.fill()
    badge(c, b, 540, 1440, 100)

def sc_bull(c, ts, p, b, t):
    fy = 1250
    c.set_source_rgb(.78, .62, .38); c.rectangle(0, fy, W, H); c.fill()
    c.set_source_rgb(.55, .15, .12); c.rectangle(0, fy - 120, W, 30); c.fill()
    c.set_source_rgb(.95, .9, .8); c.rectangle(0, fy - 90, W, 90); c.fill()
    ch = b.get("charge")
    bx = 220 + (260 * ease(ts / .8) if ch else 0); by = fy - 40
    if ch: bx += 8 * math.sin(t * 40)
    c.save(); c.translate(bx, by)
    c.set_source_rgb(.15, .1, .08); c.save(); c.scale(1.7, 1); c.arc(0, 0, 85, 0, 7); c.restore(); c.fill()
    c.arc(150, -30 + (20 if ch else 0), 55, 0, 7); c.fill()
    for lx in (-100, -50, 60, 110): c.rectangle(lx, 50, 26, 90); c.fill()
    c.set_source_rgb(.95, .92, .85); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sy in (-1, 1): c.move_to(160, -70 + (20 if ch else 0)); c.curve_to(160 + 30, -110, 160 + 70 * sy * 0 + 60, -130, 200, -150 + (20 if ch else 0)); c.stroke()
    c.set_source_rgb(1, .3, .2) if ch else c.set_source_rgb(1, 1, 1); c.arc(175, -45 + (20 if ch else 0), 8, 0, 7); c.fill()
    if ch:
        for k in range(6):
            ph = (t * 2 + k / 6) % 1; c.set_source_rgba(.8, .7, .5, .6 * (1 - ph)); c.arc(-170 - 120 * ph, 120 - 30 * ph, 20 + 30 * ph, 0, 7); c.fill()
    c.restore()
    cape = b.get("cape")
    if cape:
        col = {"red": (.85, .1, .12), "blue": (.15, .3, .9)}[cape]
        wv = b.get("wave")
        c.set_source_rgb(.4, .3, .2); c.set_line_width(10); c.move_to(700, 1000); c.line_to(980, 1000); c.stroke()
        c.set_source_rgb(*col); c.move_to(710, 1000)
        for i in range(0, 11):
            x = 710 + i * 26; yy = 1000 + (40 * math.sin(t * 9 + i * .7) * (i / 10) if wv else 0)
            c.line_to(x, yy)
        for i in range(10, -1, -1):
            x = 710 + i * 26; c.line_to(x, 1230 + (50 * math.sin(t * 9 + i * .7 + 1) * (i / 10) if wv else 0))
        c.close_path(); c.fill()
    if b.get("swatch"):
        k = ease((ts - .8) / .8)
        for j, col in enumerate(((.85, .15, .12), (.2, .7, .2))):
            g = .5
            mix = tuple(col[i] * (1 - k) + (g + .02 * j) * k * (.95 if i == 2 else 1) for i in range(3))
            c.set_source_rgb(.5 * (1 - k) + mix[0] * 0 + mix[0], mix[1], mix[2]) if False else c.set_source_rgb(*mix)
            c.rectangle(250 + j * 330, 960, 250, 250); c.fill()
        draw_text(c, "BULL VIEW" if k > .5 else "YOUR VIEW", 540, 940, 70, (1, 1, 1))
    badge(c, b, 540, 1440, 100)

def sc_summit(c, ts, p, b, t):
    c.set_source_rgb(.55, .6, .7); c.move_to(0, 1500); c.line_to(300, 1050); c.line_to(540, 1180); c.line_to(820, 980); c.line_to(W, 1350); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    c.set_source_rgb(.95, .97, 1); c.move_to(300, 1050); c.line_to(380, 1120); c.line_to(330, 1110); c.line_to(250, 1120); c.close_path(); c.fill()
    c.move_to(820, 980); c.line_to(900, 1060); c.line_to(840, 1050); c.line_to(760, 1065); c.close_path(); c.fill()
    c.set_source_rgb(.35, .38, .45); c.rectangle(0, 1330, W, H); c.fill()
    px, py = 400, 1250  # stove + pot
    c.set_source_rgb(.25, .25, .28); c.rectangle(px - 90, py, 180, 60); c.fill()
    for k in range(5):
        c.set_source_rgba(.3, .6, 1, .8); c.move_to(px - 60 + k * 30, py); c.line_to(px - 50 + k * 30, py - 30 - 8 * math.sin(t * 20 + k)); c.line_to(px - 40 + k * 30, py); c.fill()
    c.set_source_rgb(.7, .72, .75); c.rectangle(px - 120, py - 190, 240, 160); c.fill()
    c.set_source_rgb(.5, .52, .55); c.rectangle(px - 140, py - 200, 280, 22); c.fill()
    if b.get("bubbles"):
        for k in range(12):
            ph = (t * 1.2 + k / 12) % 1
            c.set_source_rgba(1, 1, 1, .7 * (1 - ph)); c.set_line_width(3); c.arc(px - 100 + (k * 37) % 200, py - 210 - ph * 160, 8 + k % 3 * 4, 0, 7); c.stroke()
    if b.get("tea"):
        c.set_source_rgb(.95, .95, .95); c.rectangle(560, 1160, 120, 130); c.fill()
        c.set_source_rgb(.75, .65, .35); c.rectangle(572, 1172, 96, 30); c.fill()
    if b.get("temp") is not None:
        v1 = b["temp"]; v0 = b.get("tfrom", v1); therm(c, 880, 1150, v0 + (v1 - v0) * ease(ts / 1.5), 0, 110, b.get("tl"))
    if b.get("pressure") is not None:
        f = b["pressure"]; x0 = 140
        c.set_source_rgba(1, 1, 1, .25); c.rectangle(x0, 440, 600, 44); c.fill()
        c.set_source_rgb(.3, .9, 1); c.rectangle(x0, 440, 600 * (1 - (1 - f) * ease(ts / 1.2)), 44); c.fill()
        draw_text(c, "AIR PRESSURE", x0 + 300, 420, 52, (1, 1, 1))
    badge(c, b, 540, 1440, 100)

def sc_balloon(c, ts, p, b, t):
    fy = 1350
    c.set_source_rgb(.6, .42, .26); c.rectangle(0, fy, W, H); c.fill()
    bx, by = 540, 1120
    if b.get("popped"):
        k = ease(ts / .4)
        r = random.Random(2)
        for i in range(10):
            a = r.uniform(0, 6.28); d = 60 + 420 * k
            c.set_source_rgba(.95, .2, .3, 1 - .5 * k); c.save(); c.translate(bx + d * math.cos(a), by + d * math.sin(a)); c.rotate(a + t * 4); c.rectangle(-30, -12, 60, 24); c.restore(); c.fill()
        if ts < .4:
            c.set_source_rgba(1, 1, 1, 1 - ts / .4); c.set_line_width(10)
            for i in range(12): a = i * .52; c.move_to(bx + 80 * math.cos(a), by + 80 * math.sin(a)); c.line_to(bx + 220 * math.cos(a), by + 220 * math.sin(a)); c.stroke()
    else:
        c.set_source_rgb(.95, .2, .3); c.save(); c.translate(bx, by); c.scale(.85, 1); c.arc(0, 0, 200, 0, 7); c.restore(); c.fill()
        c.set_source_rgba(1, 1, 1, .35); c.save(); c.translate(bx - 70, by - 90); c.scale(.6, 1); c.arc(0, 0, 40, 0, 7); c.restore(); c.fill()
        c.set_source_rgb(.8, .12, .2); c.move_to(bx - 20, by + 215); c.line_to(bx + 20, by + 215); c.line_to(bx, by + 195); c.close_path(); c.fill()
        c.set_source_rgb(.9, .9, .9); c.set_line_width(4); c.move_to(bx, by + 215); c.curve_to(bx + 30, by + 260, bx - 30, by + 300, bx, fy); c.stroke()
        if b.get("spots"):
            for (sx, sy) in ((bx, by - 195), (bx, by + 185)):
                pu = .5 + .5 * math.sin(t * 6)
                c.set_source_rgba(1, .87, .2, .5 + .5 * pu); c.set_line_width(8); c.arc(sx, sy, 34 + 6 * pu, 0, 7); c.stroke()
        if b.get("tight"):
            c.set_source_rgba(1, 1, 1, .8); c.set_line_width(7)
            for sx in (-1, 1):
                x = bx + sx * 200; c.move_to(x - sx * 60, by); c.line_to(x + sx * 20, by); c.stroke()
                c.move_to(x + sx * 20, by); c.line_to(x - sx * 5, by - 18); c.move_to(x + sx * 20, by); c.line_to(x - sx * 5, by + 18); c.stroke()
    sk = b.get("skewer")
    c.set_source_rgb(.85, .7, .45); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if sk == "side":
        x = 1020 - 300 * ease(ts / .6); c.move_to(x, by); c.line_to(x + 420, by); c.stroke()
    elif sk == "top":
        f1 = b.get("depth", 1); f0 = b.get("dfrom", 0); f = f0 + (f1 - f0) * ease(ts / 2)
        tip = by - 420 + 840 * f
        c.save(); c.translate(bx, 0); c.rotate(.15 * math.sin(t * 5) * (1 if f < 1 else 0) * .1); c.restore()
        c.move_to(bx, tip - 560); c.line_to(bx, tip); c.stroke()
        if b.get("oil"):
            c.set_source_rgba(1, .85, .3, .9); c.arc(bx, tip, 12, 0, 7); c.fill()
        if b.get("seal") and f > .25:
            c.set_source_rgba(1, 1, 1, .8); c.set_line_width(5)
            for sy in (by - 195, by + 185):
                if tip > sy: c.arc(bx, sy, 22 + 4 * math.sin(t * 8), 0, 7); c.stroke()
    badge(c, b, 540, 1440 if not b.get("popped") else 1200, 100)

def sc_tickle(c, ts, p, b, t):
    fy = 1350
    c.set_source_rgb(.32, .25, .4); c.rectangle(0, fy, W, H); c.fill()
    if b.get("feather"):
        fx = 760 + 30 * math.sin(t * 9); fyy = 760 + 40 * math.sin(t * 7)
        c.save(); c.translate(fx, fyy); c.rotate(-.6 + .3 * math.sin(t * 9))
        c.set_source_rgb(1, .95, .85); c.save(); c.scale(.35, 1); c.arc(0, 0, 110, 0, 7); c.restore(); c.fill()
        c.set_source_rgb(.8, .7, .5); c.set_line_width(5); c.move_to(0, -110); c.line_to(0, 160); c.stroke()
        c.restore()
    if b.get("predict"):
        c.set_source_rgba(1, 1, 1, .9); c.rectangle(180, 1000, 720, 200); c.fill()
        draw_text(c, "BRAIN: SAW IT COMING", 540, 1080, 60, (.2, .2, .3), stroke=False)
        if ts > .8: draw_text(c, "TICKLE: -90%", 540, 1170, 60, (.85, .2, .2), stroke=False)
    if b.get("robot"):
        rx, ry = 200, 1350
        c.set_source_rgb(.6, .62, .66); c.rectangle(rx - 60, ry - 120, 120, 120); c.fill()
        c.set_source_rgb(.8, .2, .2); c.arc(rx, ry - 140, 22, 0, 7); c.fill()
        a = -.9 + .2 * math.sin(t * (8 if b.get("go") else 2))
        c.set_source_rgb(.55, .57, .6); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
        ex, ey = rx + 260 * math.cos(a), ry - 120 + 260 * math.sin(a)
        c.move_to(rx, ry - 120); c.line_to(ex, ey); c.line_to(ex + 120, ey - 80); c.stroke()
        c.set_source_rgb(1, .95, .85); c.save(); c.translate(ex + 150, ey - 100); c.rotate(.8); c.scale(.3, 1); c.arc(0, 0, 70, 0, 7); c.restore(); c.fill()
        c.set_source_rgb(.3, .3, .35); c.rectangle(820, 1240, 140, 110); c.fill()
        c.set_source_rgb(.9, .8, .2); c.set_line_width(14); lv = 40 * math.sin(t * 3)
        c.move_to(890, 1240); c.line_to(890 + lv, 1150); c.stroke()
        draw_text(c, "LEVER", 890, 1420, 50, (1, 1, 1))
    if b.get("delay") is not None:
        sec = b["delay"] * ease(ts / 1.2)
        c.set_source_rgba(0, 0, 0, .5); c.rectangle(340, 1150, 400, 120); c.fill()
        draw_text(c, f"DELAY {sec:.1f}S", 540, 1235, 72, (1, .87, .2))
    if b.get("haha"):
        r = random.Random(int(t * 4))
        for k in range(4):
            draw_text(c, "HA", 300 + r.uniform(-80, 520), 500 + r.uniform(0, 500), 90, (1, .87, .2))
    badge(c, b, 540, 1440, 100)

SCENES = dict(polar=sc_polar, bull=sc_bull, summit=sc_summit, balloon=sc_balloon, tickle=sc_tickle, carton=sc_carton, sneeze=sc_sneeze, moon=sc_moon, honey=sc_honey, dollar=sc_dollar, deep=sc_deep, wombat=sc_wombat, egg=sc_egg, brain=sc_brain, ice=sc_ice, strip=sc_strip, earth=sc_earth, lemon=sc_lemon, shadow=sc_shadow, storm=sc_storm, venus=sc_venus, goldfish=sc_goldfish, banana=sc_banana, tunnel=sc_tunnel, count=sc_count, mars=sc_mars, octo=sc_octo, paper=sc_paper, hum=sc_hum, floor=sc_floor, none=lambda *a: None)

def build(sid, out):
    S = SCRIPTS[sid]; os.makedirs(out, exist_ok=True)
    beats = S["beats"]; sr = 22050
    audio, times, t0 = [], [], 0.0
    for b in beats:
        a, sr = tts(b["say"])
        dur = len(a) / sr; times.append((t0, dur)); t0 += dur + GAP
        audio += [a, np.zeros(int(GAP * sr), dtype=np.float32)]
    total = t0 + .5
    nar = np.concatenate(audio + [np.zeros(int(.5 * sr), dtype=np.float32)])
    tt = np.arange(len(nar)) / sr
    bed = sum(np.sin(2 * math.pi * f * tt) for f in (110, 164.8, 220, 261.6)) * .018 * (.7 + .3 * np.sin(2 * math.pi * .15 * tt))
    pops = np.zeros_like(nar)
    for (s, d) in times:
        i = int(s * sr); n = int(.18 * sr); seg = np.arange(n) / sr
        pops[i:i + n] += np.sin(2 * math.pi * 660 * seg) * np.exp(-seg * 22) * .06
    mix = np.clip(nar * .95 + bed + pops, -1, 1)
    wavf = f"{out}/{sid}.wav"
    with wave.open(wavf, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    bg = Bg(S["top"], S["bot"], sid)
    n = int(total * FPS)
    mp4 = f"{out}/{sid}.mp4"
    ff = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", wavf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "44100",
                           "-movflags", "+faststart", "-shortest", mp4], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    first = None
    for f in range(n):
        t = f / FPS
        bi = max(i for i, (s, d) in enumerate(times) if s <= t) if t >= times[0][0] else 0
        b = beats[bi]; s0, d = times[bi]; ts = t - s0
        c.set_source_surface(bg.s, 0, 0); c.paint()
        big = b.get("big")
        if big:
            pop = ease(ts / .18)
            c.save(); c.translate(W / 2, 330); c.scale(.85 + .15 * pop, .85 + .15 * pop); c.translate(-W / 2, -330)
            lines = big.split("|")
            for li, ln in enumerate(lines): draw_text(c, ln, W / 2, 300 + li * 150, 140 if len(ln) < 11 else 112, (1, 1, 1) if li == 0 else (1, .35, .35))
            c.restore()
        z = 1 + .05 * ease(ts / max(d, .1)) if bi % 2 else 1.05 - .05 * ease(ts / max(d, .1))  # slow push/pull camera per beat
        c.save(); c.translate(W / 2, 1100); c.scale(z, z); c.translate(-W / 2, -1100)
        c.new_path(); SCENES[b.get("scene", "none")](c, ts, ts / max(d, .1), b, t)
        by = 720 if b.get("scene", "none") != "none" else 1000
        if "h" in b:  # stand height above carton (1 = hovering, 0 = standing)
            h1 = b["h"]; h0 = b.get("hfrom", h1); by = 985 - 260 * (h0 + (h1 - h0) * ease(ts / 1.2))
        if "by" in b: by = b["by"]
        if b.get("hop"): by = 985 - 300 * math.sin(math.pi * min(1, ts / 1.1))
        if b.get("cracked"): by = 1000
        bx = b.get("bx", 540) + b.get("slide", 0) * ease(ts / max(d, .1))
        if b.get("shake"): bx += 14 * math.sin(t * 70)
        c.new_path(); benson(c, bx, by, 150 if b.get("scene", "none") != "none" else 230, b.get("expr", "neutral"), t, 1 - ease(ts / .25), (math.sin(t), 0), closed=(b.get("eye") == 0))
        words = b["say"].split()
        wi = min(len(words) - 1, int(max(0, ts) / max(d, .1) * len(words))) if ts < d else len(words) - 1
        wl = [len(w) + 1 for w in words]; acc = 0; wi = len(words) - 1
        for i, l in enumerate(wl):
            acc += l
            if ts / max(d, .1) * sum(wl) < acc: wi = i; break
        c.restore()
        captions(c, words, wi)
        if f == 0: surf.write_to_png(f"{out}/{sid}_f0.png")
        if f == int(1.2 * FPS): surf.write_to_png(f"{out}/{sid}_f1.png")
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    tmp = mp4 + ".ln.mp4"  # loudness to -14 LUFS, video untouched
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", tmp], check=True); os.replace(tmp, mp4)
    print(sid, "done", round(total, 1), "s")

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
