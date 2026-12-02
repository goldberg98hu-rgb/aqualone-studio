#!/usr/bin/env python3
"""Benson Shorts renderer: pycairo frames -> ffmpeg, piper voice, JSON-ish beat lists.
usage: render.py <script_id> <outdir>      (ids are keys of SCRIPTS in scripts.py)"""
import sys, os, math, json, wave, subprocess, random, hashlib
import cairo, numpy as np
from scripts import SCRIPTS

W, H, FPS = 1080, 1920, 30
FONT = "Anton"
VOICE = os.environ.get("PIPER_VOICE", "/tmp/voice/en_US-ryan-high.onnx")
GAP = 0.28

def tts(text, cache="/tmp/ttscache"):
    os.makedirs(cache, exist_ok=True)
    f = f"{cache}/{hashlib.md5((VOICE+text).encode()).hexdigest()}.wav"
    if not os.path.exists(f):
        subprocess.run(["python3", "-m", "piper", "-m", VOICE, "-f", f], input=text.encode(), check=True, capture_output=True)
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
    c.move_to(px, y); c.set_source_rgb(*rgb); c.show_text(txt)

def benson(c, cx, cy, R, expr, t, pop=0.0, look=(0, 0)):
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

SCENES = dict(venus=sc_venus, goldfish=sc_goldfish, banana=sc_banana, tunnel=sc_tunnel, count=sc_count, none=lambda *a: None)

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
        c.new_path(); SCENES[b.get("scene", "none")](c, ts, ts / max(d, .1), b, t)
        c.new_path(); benson(c, 540, 720 if b.get("scene", "none") != "none" else 1000, 150 if b.get("scene", "none") != "none" else 230, b.get("expr", "neutral"), t, 1 - ease(ts / .25), (math.sin(t), 0))
        words = b["say"].split()
        wi = min(len(words) - 1, int(max(0, ts) / max(d, .1) * len(words))) if ts < d else len(words) - 1
        wl = [len(w) + 1 for w in words]; acc = 0; wi = len(words) - 1
        for i, l in enumerate(wl):
            acc += l
            if ts / max(d, .1) * sum(wl) < acc: wi = i; break
        captions(c, words, wi)
        if f == 0: surf.write_to_png(f"{out}/{sid}_f0.png")
        if f == int(1.2 * FPS): surf.write_to_png(f"{out}/{sid}_f1.png")
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    print(sid, "done", round(total, 1), "s")

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
