import cairo, math, random, subprocess, os, sys
from multiprocessing import Pool

W, H, FPS = 1280, 720, 30
OUT = "/home/claude/vid/out"
os.makedirs(OUT, exist_ok=True)

GOLD = (1.0, 0.78, 0.29)
RED = (1.0, 0.16, 0.16)
INK = (0.025, 0.025, 0.04)
PI = math.pi

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x):
    x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t
def seg(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= a)
def fade(t, a, b, fi=0.4, fo=0.4):
    return clamp((t - a) / fi) * clamp((b - t) / fo)

# ---------------- poses ----------------
def P(lean=0.0, l1=(0.08, 0.05), l2=(-0.08, 0.05), a1=(0.15, 0.2), a2=(-0.15, 0.2)):
    return dict(lean=lean, l1=l1, l2=l2, a1=a1, a2=a2)
STAND = P()
CROUCH = P(lean=0.35, l1=(1.2, 2.1), l2=(0.9, 1.9), a1=(0.6, 0.8), a2=(0.3, 0.9))
SIT = P(lean=-0.05, l1=(1.5, 1.4), l2=(1.4, 1.6), a1=(0.4, 0.3), a2=(-0.2, 0.3))
KNEEL = P(lean=0.15, l1=(1.4, 2.6), l2=(0.2, 1.6), a1=(0.1, 0.1), a2=(-0.1, 0.1))
ARMSUP = P(a1=(2.9, 0.1), a2=(2.7, 0.2))
WHISTLE = P(a1=(1.8, 2.6), a2=(-0.1, 0.2))

def walk(ph, amp=0.45, lean=0.05):
    s = math.sin(ph)
    k1 = 0.15 + 0.6 * max(0, math.sin(ph + 1.3))
    k2 = 0.15 + 0.6 * max(0, math.sin(ph + 1.3 + PI))
    return P(lean, (amp * s, k1), (-amp * s, k2), (-0.5 * amp * s, 0.35), (0.5 * amp * s, 0.35))

def run(ph):
    s = math.sin(ph)
    k1 = 0.3 + 1.2 * max(0, math.sin(ph + 1.2))
    k2 = 0.3 + 1.2 * max(0, math.sin(ph + 1.2 + PI))
    return P(0.32, (0.8 * s, k1), (-0.8 * s, k2), (-0.9 * s, 1.5), (0.9 * s, 1.5))

def mix(p, q, t):
    o = {}
    for k in p:
        if k == "lean": o[k] = lerp(p[k], q[k], t)
        else: o[k] = (lerp(p[k][0], q[k][0], t), lerp(p[k][1], q[k][1], t))
    return o

# ---------------- stickman (side view) ----------------
def fig(c, x, gy, s, pose, face=1, rim=None, eyes="white", fill=INK, alpha=1.0,
        wmul=1.0, hmul=1.0, rot=0.0, number=None, ponytail=False, glasses=False,
        whistle=False, rimw=1.0):
    L = 0.21 * s; T = 0.30 * s; r = 0.115 * s * hmul; w = 0.055 * s * wmul
    lean = pose["lean"]
    def leg(th, k):
        kx, ky = L * math.sin(th) * face, L * math.cos(th)
        fx, fy = kx + L * math.sin(th - k) * face, ky + L * math.cos(th - k)
        return (kx, ky), (fx, fy)
    legs = [leg(*pose["l1"]), leg(*pose["l2"])]
    hipy = -max(l[1][1] for l in legs)
    hx, hy = 0.0, hipy
    nx, ny = hx + T * math.sin(lean) * face, hy - T * math.cos(lean)
    hcx, hcy = nx + (r + 0.02 * s) * math.sin(lean) * face, ny - (r + 0.02 * s) * math.cos(lean)
    sx, sy = nx - 0.03 * s * math.sin(lean) * face, ny + 0.03 * s * math.cos(lean)
    def arm(ua, e):
        ex, ey = sx + 0.19 * s * math.sin(ua) * face, sy + 0.19 * s * math.cos(ua)
        return (ex, ey), (ex + 0.18 * s * math.sin(ua + e) * face, ey + 0.18 * s * math.cos(ua + e))
    arms = [arm(*pose["a1"]), arm(*pose["a2"])]

    def path():
        c.new_path()
        for (k, f) in legs:
            c.move_to(hx, hy); c.line_to(hx + k[0], hy + k[1]); c.line_to(hx + f[0], hy + f[1])
        c.move_to(hx, hy); c.line_to(nx, ny)
        for (e, h) in arms:
            c.move_to(sx, sy); c.line_to(*e); c.line_to(*h)
        if ponytail:
            bx = hcx - face * r * 0.8; by = hcy - r * 0.3
            c.move_to(bx, by); c.curve_to(bx - face * r * 1.2, by - r * 0.2, bx - face * r * 1.4, by + r * 1.2, bx - face * r * 0.9, by + r * 1.6)

    c.save()
    c.translate(x, gy); c.rotate(rot)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if rim:
        off = max(1.2, 0.012 * s) * rimw
        c.save(); c.translate(-off * face, -off)
        c.set_source_rgba(*rim, 0.95 * alpha); c.set_line_width(w + off)
        path(); c.stroke()
        c.arc(hcx, hcy, r + off * 0.5, 0, 2 * PI); c.fill()
        c.restore()
    c.set_source_rgba(*fill, alpha); c.set_line_width(w)
    path(); c.stroke()
    c.arc(hcx, hcy, r, 0, 2 * PI); c.fill()
    if whistle:
        c.set_source_rgba(0.78, 0.63, 0.42, alpha); c.set_line_width(max(1, 0.012 * s))
        c.move_to(nx - 0.02 * s, ny); c.line_to(nx + 0.03 * s * face, ny + 0.08 * s); c.stroke()
        c.arc(nx + 0.035 * s * face, ny + 0.09 * s, 0.018 * s, 0, 2 * PI); c.fill()
    if number is not None:
        c.set_source_rgba(1, 1, 1, 0.8 * alpha)
        c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(0.09 * s)
        tx = c.text_extents(str(number))
        mx, my = (hx + nx) / 2, (hy + ny) / 2
        c.move_to(mx - tx.width / 2 - face * 0.03 * s, my + tx.height / 2); c.show_text(str(number))
    if glasses:
        c.set_source_rgba(1, 1, 1, 0.9 * alpha); c.set_line_width(max(1, 0.012 * s))
        for dx in (0.15, 0.6):
            c.arc(hcx + face * dx * r, hcy - 0.05 * r, 0.22 * r, 0, 2 * PI); c.stroke()
    if eyes:
        ex = [hcx + face * 0.2 * r, hcx + face * 0.62 * r]; ey = hcy - 0.1 * r
        if eyes == "red":
            for e in ex:
                g = cairo.RadialGradient(e, ey, 0, e, ey, r * 0.7)
                g.add_color_stop_rgba(0, 1, 0.2, 0.15, 0.8 * alpha); g.add_color_stop_rgba(1, 1, 0, 0, 0)
                c.set_source(g); c.arc(e, ey, r * 0.7, 0, 2 * PI); c.fill()
            c.set_source_rgba(1, 0.35, 0.3, alpha)
        elif isinstance(eyes, tuple):
            c.set_source_rgba(*eyes, alpha)
        else:
            c.set_source_rgba(1, 1, 1, alpha)
        for e in ex:
            c.arc(e, ey, max(1.2, 0.13 * r), 0, 2 * PI); c.fill()
    c.restore()
    return (x + hcx, gy + hcy)

# ---------------- top-down figure ----------------
def td(c, x, y, r, head_ang=0.0, ph=0.0, rim=None, fill=INK, alpha=1.0, red=False, big=1.0):
    c.save(); c.translate(x, y); c.rotate(head_ang)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    sw = math.sin(ph) * 0.5
    def body():
        c.new_path()
        for side in (-1, 1):
            c.move_to(0, 0); c.line_to(r * 1.6 * big * math.cos(side * (1.2 + sw)), r * 1.6 * big * math.sin(side * (1.2 + sw)))
            c.move_to(-r * 0.4, 0); c.line_to(-r * 2.2, side * r * 0.7 + sw * r * side)
    if rim:
        c.set_source_rgba(*rim, 0.9 * alpha); c.set_line_width(r * 0.75 * big); body(); c.stroke()
        c.arc(0, 0, r * big + 1.6, 0, 2 * PI); c.fill()
    c.set_source_rgba(*fill, alpha); c.set_line_width(r * 0.45 * big); body(); c.stroke()
    c.arc(0, 0, r * big, 0, 2 * PI); c.fill()
    if red:
        for s in (-1, 1):
            g = cairo.RadialGradient(r * 0.5, s * r * 0.35, 0, r * 0.5, s * r * 0.35, r * 1.4)
            g.add_color_stop_rgba(0, 1, 0.15, 0.1, 0.7 * alpha); g.add_color_stop_rgba(1, 1, 0, 0, 0)
            c.set_source(g); c.arc(r * 0.5, s * r * 0.35, r * 1.4, 0, 2 * PI); c.fill()
            c.set_source_rgba(1, 0.4, 0.35, alpha); c.arc(r * 0.5, s * r * 0.35, r * 0.18, 0, 2 * PI); c.fill()
    c.restore()

# ---------------- environment ----------------
def glow(c, x, y, rad, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, rad)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.arc(x, y, rad, 0, 2 * PI); c.fill()

def flame(c, x, y, sz, t, seed=0):
    glow(c, x, y - sz * 0.5, sz * 4, (1, 0.45, 0.1), 0.28)
    for i, (col, k) in enumerate([((1, 0.42, 0.08), 1.0), ((1, 0.65, 0.15), 0.72), ((1, 0.9, 0.55), 0.4)]):
        fl = 1 + 0.15 * math.sin(t * 13 + seed * 3 + i) + 0.1 * math.sin(t * 21 + seed)
        hh = sz * 1.6 * k * fl; ww = sz * 0.55 * k
        sway = math.sin(t * 7 + seed) * sz * 0.15
        c.set_source_rgba(*col, 0.95)
        c.move_to(x - ww, y)
        c.curve_to(x - ww, y - hh * 0.5, x + sway, y - hh * 0.7, x + sway, y - hh)
        c.curve_to(x + sway, y - hh * 0.7, x + ww, y - hh * 0.5, x + ww, y)
        c.close_path(); c.fill()

def brazier(c, x, gy, s, t, seed=0, lit=True):
    c.set_source_rgb(0.06, 0.05, 0.07); c.set_line_width(s * 0.05)
    c.move_to(x - s * 0.3, gy); c.line_to(x, gy - s * 0.7); c.line_to(x + s * 0.3, gy); c.stroke()
    c.move_to(x - s * 0.35, gy - s * 0.75); c.line_to(x + s * 0.35, gy - s * 0.75)
    c.line_to(x + s * 0.25, gy - s * 0.62); c.line_to(x - s * 0.25, gy - s * 0.62); c.close_path(); c.fill()
    if lit: flame(c, x, gy - s * 0.75, s * 0.3, t, seed)

def vignette(c, k=0.75):
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, W * 0.72)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, k)
    c.set_source(g); c.paint()

def vgrad(c, stops, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for p, col in stops: g.add_color_stop_rgb(p, *col)
    c.set_source(g); c.paint()

rng = random.Random(7)
SKY = []
x = -40
while x < W * 2.5:
    bw = rng.randint(50, 140); bh = rng.randint(60, 260)
    SKY.append((x, bw, bh, rng.random())); x += bw + rng.randint(-10, 20)

def skyline(c, gy, off=0, col=(0.13, 0.1, 0.2), light=True):
    for (bx, bw, bh, r) in SKY:
        xx = bx - off
        if xx > W or xx + bw < 0: continue
        c.set_source_rgb(*col); c.rectangle(xx, gy - bh, bw, bh); c.fill()
        if light and r > 0.75:
            c.set_source_rgba(0.95, 0.5, 0.3, 0.35); c.rectangle(xx + bw * 0.3, gy - bh + 20, 5, 7); c.fill()

def purple_sky(c, t, gy=560):
    vgrad(c, [(0, (0.12, 0.08, 0.22)), (0.6, (0.27, 0.19, 0.4)), (1, (0.33, 0.26, 0.44))])
    glow(c, 1100, 60, 60, (1, 0.15, 0.15), 0.7 + 0.3 * math.sin(t * 3))
    skyline(c, gy, 0, (0.2, 0.16, 0.3))
    skyline(c, gy + 1, 300, (0.14, 0.11, 0.21))
    c.set_source_rgb(0.22, 0.2, 0.3); c.rectangle(0, gy, W, H - gy); c.fill()

def arches(c, t, gy=540, off=0):
    vgrad(c, [(0, (0.07, 0.09, 0.08)), (1, (0.11, 0.13, 0.12))])
    c.set_source_rgba(0.25, 0.3, 0.27, 0.55); c.set_line_width(3)
    for i in range(-1, 8):
        cx = i * 300 - (off % 300) + 150
        c.arc(cx, gy, 240, PI, 2 * PI); c.stroke()
        c.arc(cx, gy, 228, PI, 2 * PI); c.stroke()
    glow(c, 1050, 120, 420, (0.75, 0.08, 0.08), 0.35)
    c.set_source_rgb(0.05, 0.06, 0.06); c.rectangle(0, gy, W, H - gy); c.fill()
    c.set_source_rgba(0.3, 0.35, 0.32, 0.6); c.set_line_width(2)
    c.move_to(0, gy + 2); c.line_to(W, gy + 2); c.stroke()
    c.move_to(0, gy + 14); c.line_to(W, gy + 14); c.stroke()

def red_hall(c, t):
    vgrad(c, [(0, (0.06, 0.02, 0.03)), (0.6, (0.22, 0.03, 0.05)), (1, (0.08, 0.02, 0.03))])
    c.set_source_rgb(0.04, 0.04, 0.05); c.rectangle(0, 0, W, 70); c.fill()
    for i in range(12):
        c.set_source_rgb(0.18, 0.18, 0.2); c.rectangle(40 + i * 110, 28, 70, 26); c.fill()
        c.set_source_rgba(0.3, 0.9, 0.5, 0.7); c.rectangle(52 + i * 110, 36, 4, 4); c.fill()
    glow(c, W / 2, 360, 520, (0.9, 0.08, 0.1), 0.3)

def text(c, s, x, y, size, col=(1, 1, 1), a=1.0, bold=True, center=True, spacing=0):
    c.select_font_face("DejaVu Sans", 0, 1 if bold else 0); c.set_font_size(size)
    ext = c.text_extents(s)
    tw = ext.x_advance + spacing * (len(s) - 1)
    xx = x - tw / 2 if center else x
    for (ox, oy, cc, aa) in ((3, 3, (0, 0, 0), 0.8 * a), (0, 0, col, a)):
        cx = xx + ox
        for ch in s:
            c.move_to(cx, y + oy); c.set_source_rgba(*cc, aa); c.show_text(ch)
            cx += c.text_extents(ch).x_advance + spacing

def caption(c, t, a, b, label, main):
    al = fade(t, a, b, 0.3, 0.3)
    if al <= 0: return
    if label: text(c, label, W / 2, 600, 15, GOLD, al, spacing=3)
    text(c, main, W / 2, 640, 34, (1, 1, 1), al)

def counter(c, x, y, val, size=40, col=GOLD, a=1.0):
    glow(c, x, y - size * 0.35, size * 1.6, col, 0.25 * a)
    text(c, str(val), x, y, size, col, a)

def spotlight(c, x, gy, top=0, wtop=36, wbot=120, a=0.22):
    g = cairo.LinearGradient(0, top, 0, gy)
    g.add_color_stop_rgba(0, *GOLD, a * 1.3); g.add_color_stop_rgba(1, *GOLD, a * 0.4)
    c.set_source(g)
    c.move_to(x - wtop, top); c.line_to(x + wtop, top); c.line_to(x + wbot, gy); c.line_to(x - wbot, gy); c.close_path(); c.fill()
    c.save(); c.translate(x, gy); c.scale(1, 0.18)
    glow(c, 0, 0, wbot * 1.25, GOLD, a * 2.2); c.restore()

# ---------------- top-down arena ----------------
ACX, ACY, AR = 640, 380, 300
PILLARS = [(ACX + 170 * math.cos(a), ACY + 170 * math.sin(a)) for a in [i * PI / 3 + 0.3 for i in range(6)]]
BRAZ = [(ACX + (AR + 8) * math.cos(a), ACY + (AR + 8) * math.sin(a)) for a in [i * PI / 4 + PI / 8 for i in range(8)]]

def arena_td(c, t, dark=0.0):
    c.set_source_rgb(0.05, 0.04, 0.08); c.paint()
    g = cairo.RadialGradient(ACX, ACY, 40, ACX, ACY, AR)
    k = 1 - 0.55 * dark
    g.add_color_stop_rgb(0, 0.3 * k, 0.28 * k, 0.36 * k); g.add_color_stop_rgb(1, 0.18 * k, 0.16 * k, 0.24 * k)
    c.set_source(g); c.arc(ACX, ACY, AR, 0, 2 * PI); c.fill()
    c.set_source_rgba(0.08, 0.07, 0.12, 0.6); c.set_line_width(1)
    for i in range(1, 6):
        c.arc(ACX, ACY, AR * i / 6, 0, 2 * PI); c.stroke()
    for i in range(16):
        a = i * PI / 8
        c.move_to(ACX, ACY); c.line_to(ACX + AR * math.cos(a), ACY + AR * math.sin(a)); c.stroke()
    c.set_source_rgb(0.1, 0.09, 0.14); c.set_line_width(26)
    c.arc(ACX, ACY, AR + 13, 0, 2 * PI); c.stroke()
    for (px, py) in PILLARS:
        c.set_source_rgba(0, 0, 0, 0.4); c.rectangle(px - 12 + 6, py - 12 + 6, 24, 24); c.fill()
        c.set_source_rgb(0.42 * k, 0.42 * k, 0.48 * k); c.rectangle(px - 12, py - 12, 24, 24); c.fill()
    c.set_source_rgb(0.2, 0.2, 0.25); c.rectangle(ACX - 30, ACY - AR - 26, 60, 18); c.fill()
    for i, (bx, by) in enumerate(BRAZ):
        glow(c, bx, by, 80, (1, 0.45, 0.1), 0.35)
        c.set_source_rgb(1, 0.55 + 0.15 * math.sin(t * 9 + i), 0.15); c.arc(bx, by, 7, 0, 2 * PI); c.fill()

# ---------------- scenes ----------------
crowd_rng = random.Random(3)
CROWD = []
for i in range(99):
    while True:
        rr = AR * 0.92 * math.sqrt(crowd_rng.random()); a = crowd_rng.random() * 2 * PI
        x, y = ACX + rr * math.cos(a), ACY + rr * math.sin(a)
        if math.hypot(x - ACX, y - (ACY + 40)) > 40: break
    CROWD.append(dict(x=x, y=y, ang=crowd_rng.random() * 2 * PI, ph=crowd_rng.random() * 6,
                      die=crowd_rng.uniform(1.2, 7.4) if i < 36 else 99,
                      vx=crowd_rng.uniform(-1, 1), vy=crowd_rng.uniform(-1, 1)))

def s01(c, t):
    c.set_source_rgb(0, 0, 0); c.paint()
    on = t > 0.7
    gy = 520
    if on:
        a = 0.22 * (1 + 0.6 * max(0, 1 - (t - 0.7) * 4))
        c.set_source_rgba(0.25, 0.2, 0.35, 0.5); c.set_line_width(2); c.move_to(300, gy); c.line_to(980, gy); c.stroke()
        spotlight(c, 640, gy, 0, 30, 130, a)
        k = seg(t, 2.6, 4.2)
        rot = lerp(-PI / 2 * 0.98, 0, k)
        pose = mix(P(lean=0, l1=(0.1, 0.1), l2=(-0.1, 0.1), a1=(0.4, 0.5), a2=(0.2, 0.4)), SIT, k)
        if t < 1.9: pose = P(lean=0, l1=(0.1, 0.1), l2=(-0.1, 0.1), a1=(0.4, 0.5), a2=(0.2, 0.4))
        fig(c, 640 - 40 * (1 - k), gy - 6 * (1 - k), 150, pose, face=1, rim=GOLD, eyes="white" if t > 2.2 else None,
            rot=rot, whistle=True)
    caption(c, t, 3.4, 6.0, "ROUND 13", "100 STICKMEN WOKE UP HERE.")
    vignette(c, 0.8)

def s02(c, t):
    z = lerp(1.7, 1.0, seg(t, 0, 4))
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-ACX, -(ACY + 40 * (z - 1)))
    arena_td(c, t)
    for p in CROWD:
        jx = math.sin(t * 2 + p["ph"]) * 2
        td(c, p["x"] + jx, p["y"], 5.5, p["ang"] + math.sin(t + p["ph"]) * 0.4, t * 2 + p["ph"], rim=(0.5, 0.45, 0.65))
    glow(c, ACX, ACY + 40, 55, GOLD, 0.55)
    td(c, ACX, ACY + 40, 6, -PI / 2, 0, rim=GOLD)
    counter(c, ACX, ACY - AR - 34, 100, 26)
    c.restore()
    caption(c, t, 2.0, 8.0, "ONE DOOR", "ONLY ONE CAN LEAVE.")
    vignette(c, 0.7)

def s03(c, t):
    red_hall(c, t)
    off = lerp(0, 900, ease(t / 8))
    gy = 600
    for i in range(12):
        x = 140 + i * 150 - off
        if -100 < x < W + 100:
            fig(c, x, gy, 260, P(lean=0.05, a1=(0.05, 0.05), a2=(-0.05, 0.05)), face=1, rim=RED, eyes="red",
                number=i + 1, rimw=0.7)
    caption(c, t, 0.6, 4.0, "COUNT THEM", "12 GUARDS.")
    caption(c, t, 4.4, 8.0, "THE DOOR PLATE SAYS", "ROUND 13.")
    vignette(c, 0.75)

def s04(c, t):
    purple_sky(c, t, 560)
    for i in range(14):
        x = 60 + i * 90 + (i % 3) * 10
        fig(c, x, 560, 110 + (i % 3) * 8, P(lean=0.02 * math.sin(t + i)), face=1 if i % 2 else -1,
            rim=GOLD if i == 7 else (0.45, 0.38, 0.6), eyes="white" if i == 7 else None, whistle=(i == 7), rimw=0.6)
    v = max(0, 60 - int(t / 4.3 * 60))
    counter(c, W / 2, 330, f"0:{v:02d}", 70, (1, 0.2, 0.2))
    if t > 4.35:
        c.set_source_rgb(0, 0, 0); c.paint()
    vignette(c, 0.6)

def s05(c, t):
    sh = 4 * math.sin(t * 40) * (1 - seg(t, 5, 8))
    c.save(); c.translate(sh, sh * 0.6)
    arena_td(c, t, dark=1.0)
    ax = ACX + 120 * math.sin(t * 0.7) - 60; ay = ACY + 60 + 60 * math.cos(t * 0.9)
    for p in CROWD:
        pull = seg(t, 0, 2)
        x = p["x"] + (ACX - p["x"]) * 0.25 * pull + p["vx"] * 25 * math.sin(t * 1.5 + p["ph"])
        y = p["y"] + (ACY - p["y"]) * 0.25 * pull + p["vy"] * 25 * math.cos(t * 1.3 + p["ph"])
        d = t - p["die"]
        if d > 0:
            a = 1 - clamp((d - 0.3) / 0.6)
            if a > 0:
                g = clamp(d / 0.3)
                td(c, x, y, 5.5, p["ang"], 0, fill=(lerp(0.03, 0.48, g), lerp(0.03, 0.48, g), lerp(0.04, 0.52, g)), alpha=a)
        else:
            td(c, x, y, 5.5, p["ang"] + t * 3 * p["vx"], t * 12 + p["ph"], rim=(0.45, 0.4, 0.6))
    glow(c, ax, ay, 50, GOLD, 0.5)
    td(c, ax, ay, 6, t * 1.2, t * 14, rim=GOLD)
    dead = sum(1 for p in CROWD if t > p["die"])
    counter(c, ACX, ACY - AR - 34, 100 - dead, 26)
    c.restore()
    caption(c, t, 0.4, 3.6, "LIGHTS OUT", "CHAOS.")
    caption(c, t, 4.4, 8.0, "", "ASH DIDN'T FIGHT. HE HID.")
    vignette(c, 0.8)

def s06(c, t):
    arches(c, t, 540)
    wx = lerp(1350, -150, t / 8)
    fig(c, wx, 505, 85, walk(t * 5, 0.3), face=-1, rim=RED, eyes="red", alpha=0.55, rimw=0.6)
    fig(c, wx + 110, 503, 80, P(lean=0, a1=(PI, 0), a2=(PI - 0.2, 0)), face=1,
        fill=(0.42, 0.42, 0.46), eyes=None, rot=-PI / 2 * 0.97, alpha=0.5)
    c.set_source_rgb(0.62, 0.64, 0.66); c.rectangle(560, 40, 60, 500); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(600, 40, 20, 500); c.fill()
    spotlight(c, 470, 540, 0, 20, 70, 0.12)
    fig(c, 470, 540, 150, CROUCH, face=1, rim=GOLD, whistle=True)
    rk = mix(CROUCH, P(lean=0.1, a1=(2.4, 0.3), a2=(0.2, 0.3), l1=(1.0, 1.8), l2=(0.8, 1.6)), seg(t, 1.5, 2.2))
    fig(c, 380, 540, 100, rk, face=1, rim=(0.75, 0.7, 0.85), glasses=True, rimw=0.7)
    caption(c, t, 0.6, 8.0, "ROOK", "WHERE DID THE FIRST 12 WINNERS GO?")
    vignette(c, 0.75)

def s07(c, t):
    purple_sky(c, t, 560)
    gy = 560
    tip = seg(t, 3.4, 4.2)
    for i in range(7):
        sx = 1350 + i * 70
        x = sx - 120 * min(t, 3.9) * (1.6 + i * 0.05)
        if t > 3.9: x = sx - 120 * 3.9 * (1.6 + i * 0.05) + 10 * math.sin(t * 8 + i)
        x = max(x, 760 + i * 55)
        p = run(t * 12 + i) if t < 4.2 else mix(run(0), STAND, seg(t, 4.2, 4.6))
        fig(c, x, gy, 130, p, face=-1, rim=(0.5, 0.4, 0.65), rimw=0.6)
    bx = 600
    if tip < 1:
        c.save(); c.translate(bx, gy); c.rotate(tip * PI / 2); brazier(c, 0, 0, 120, t, 1); c.restore()
    else:
        c.save(); c.translate(bx, gy); c.rotate(PI / 2); brazier(c, 0, 0, 120, t, 1, lit=False); c.restore()
    if t > 3.9:
        k = seg(t, 3.9, 4.6)
        for i in range(9):
            flame(c, 640 + i * 22, gy, 26 * k * (1 + 0.3 * math.sin(i * 2.1)), t, i)
    ap = run(t * 12) if t < 2.8 else (mix(STAND, P(lean=0.4, a1=(1.5, 0.1), a2=(1.3, 0.2), l1=(0.6, 0.3), l2=(-0.4, 0.2)), seg(t, 2.8, 3.4)))
    ax = lerp(200, 520, seg(t, 0, 2.8))
    fig(c, ax, gy, 150, ap, face=1, rim=GOLD, whistle=True)
    if t > 6.3:
        my = lerp(-100, gy, seg(t, 6.3, 6.9))
        fig(c, 430, my, 150, mix(ARMSUP, CROUCH, seg(t, 6.7, 7.0)), face=1, rim=(0.8, 0.75, 0.9), ponytail=True, rimw=0.7)
    counter(c, 1180, 70, 64 if t < 4.5 else 41, 32)
    caption(c, t, 0.4, 3.0, "", "THEY HUNTED THE ONE IN THE LIGHT.")
    caption(c, t, 6.6, 9.0, "MARA", "CAME BACK FOR THEM.")
    vignette(c, 0.7)

def s08(c, t):
    vgrad(c, [(0, (0.05, 0.02, 0.06)), (1, (0.18, 0.03, 0.06))])
    glow(c, 640, 300, 500, (0.7, 0.05, 0.1), 0.3)
    hx, hy, r = 640, 360, 170
    c.save(); c.translate(-6, -6); c.set_source_rgba(*GOLD, 0.95); c.arc(hx, hy, r + 3, 0, 2 * PI); c.fill(); c.restore()
    c.set_source_rgb(*INK); c.arc(hx, hy, r, 0, 2 * PI); c.fill()
    c.rectangle(hx - 28, hy + r - 10, 56, 200); c.fill()
    ring = seg(t, 1.6, 5.2)
    for ex in (hx - 45, hx + 45):
        ey = hy - 10
        if ring > 0:
            glow(c, ex, ey, 26 + 30 * ring, (1, 0.1, 0.1), 0.6 * ring)
            c.set_source_rgba(1, 0.15, 0.12, ring); c.arc(ex, ey, 14 + 6 * ring, 0, 2 * PI); c.fill()
        c.set_source_rgb(1, 1, 1); c.arc(ex, ey, 12, 0, 2 * PI); c.fill()
    caption(c, t, 0.5, 3.6, "", "THE LIGHT ISN'T CHOOSING HIM.")
    caption(c, t, 3.9, 7.0, "", "IT'S CHANGING HIM.")
    vignette(c, 0.7)

def s09(c, t):
    arches(c, t, 540, 120)
    gy = 540
    lunge = seg(t, 0.3, 1.2)
    bx = lerp(1100, 760, lunge)
    bp = run(t * 9) if t < 1.2 else (mix(P(lean=0.55, a1=(1.6, 0.4), a2=(1.4, 0.5), l1=(0.7, 0.9), l2=(-0.3, 0.3)), SIT, seg(t, 5.6, 6.6)))
    fig(c, bx, gy, 230, bp, face=-1, wmul=2.1, hmul=1.15, rim=(0.6, 0.5, 0.7), rimw=0.8)
    down = seg(t, 1.1, 1.5)
    ap = mix(STAND, P(lean=0, l1=(0.3, 0.2), l2=(0.1, 0.4), a1=(2.2, 0.3), a2=(1.2, 0.2)), down)
    rise = seg(t, 6.2, 7.0)
    if rise > 0: ap = mix(ap, P(lean=0.1, a1=(1.4, 0.1), a2=(0.1, 0.2)), rise)
    fig(c, 640 - 40 * down, gy - 6 * down * (1 - rise), 150, ap, face=1, rim=GOLD,
        rot=-PI / 2 * 0.95 * down * (1 - rise), whistle=True)
    if t < 4.6:
        c.set_source_rgb(0.3, 0.3, 0.33); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
        a = seg(t, 2.0, 2.8)
        c.move_to(530, gy - 12); c.line_to(530 + 120 * (0.4 + 0.6 * a), gy - 12 - 110 * (0.4 + 0.6 * a)); c.stroke()
    else:
        y = min(gy - 4, lerp(gy - 100, gy - 4, seg(t, 4.6, 5.0)))
        c.set_source_rgb(0.3, 0.3, 0.33); c.set_line_width(6)
        c.move_to(500, y); c.line_to(600, y + 2); c.stroke()
    counter(c, 1180, 70, 27 if t < 5 else 12, 32)
    caption(c, t, 2.4, 4.8, "BULL", "HE COULD HAVE ENDED IT.")
    caption(c, t, 5.0, 8.0, "", "HE DIDN'T.")
    vignette(c, 0.75)

def s10(c, t):
    c.save(); z = lerp(1.0, 1.35, seg(t, 0, 8))
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-ACX, -ACY)
    arena_td(c, t, dark=0.6)
    for p in CROWD[:36]:
        td(c, p["x"], p["y"], 5.5, p["ang"], 0, fill=(0.42, 0.42, 0.46), alpha=0.35)
    glow(c, ACX, ACY, 80, GOLD, 0.55)
    c.set_source_rgba(*GOLD, 0.6)
    for i in range(40):
        a = i * 0.6 + t; rr = 20 + (i * 13) % 50
        c.arc(ACX + rr * math.cos(a), ACY + rr * math.sin(a), 1.2, 0, 2 * PI); c.fill()
    heroes = [(-12, -8, 6, GOLD, 1), (14, -12, 5, (0.8, 0.8, 0.9), 0.8), (12, 14, 6, (0.8, 0.8, 0.9), 1), (-14, 14, 6, (0.8, 0.8, 0.9), 1.6)]
    for (dx, dy, r, rim, big) in heroes:
        td(c, ACX + dx, ACY + dy, r, math.atan2(dy, dx), t * 6, rim=rim, big=big)
    R = lerp(290, 85, seg(t, 0.5, 7.5))
    for i in range(12):
        a = i * PI / 6 + t * 0.15
        x, y = ACX + R * math.cos(a), ACY + R * math.sin(a)
        td(c, x, y, 7, a + PI, t * 8 + i, rim=RED, red=True)
    n = [12, 9, 7, 5, 4][min(4, int(t / 1.6))]
    counter(c, ACX, ACY - AR - 34, n, 26)
    c.restore()
    caption(c, t, 0.6, 7.6, "PARTICIPATION HAS SLOWED", "THE GUARDS STEPPED IN.")
    vignette(c, 0.8)

def s11(c, t):
    c.set_source_rgb(0.1, 0.1, 0.13); c.paint()
    for i in range(0, W, 160):
        for j in range(0, H, 120):
            c.set_source_rgb(0.2, 0.2, 0.24); c.arc(i + 40, j + 30, 4, 0, 2 * PI); c.fill()
    sh = lerp(8, 300, seg(t, 0.8, 3.2))
    c.save(); c.rectangle(80, H / 2 - sh / 2 - 30, W - 160, sh); c.clip()
    vgrad(c, [(0, (0.08, 0.05, 0.06)), (1, (0.2, 0.06, 0.07))])
    glow(c, 960, 140, 360, (0.8, 0.1, 0.1), 0.3)
    c.set_source_rgb(0.22, 0.2, 0.23)
    steps = 10
    for i in range(steps):
        c.rectangle(260 + i * 50, 560 - i * 30, W, 30); c.fill()
    c.set_source_rgba(0.05, 0.05, 0.06, 0.6)
    for i in range(steps):
        c.rectangle(260 + i * 50, 560 - i * 30, W, 3); c.fill()
    ty = 560 - (steps - 1) * 30
    spotlight(c, 900, ty, 0, 26, 100, 0.22)
    c.save(); c.translate(900, ty + 2); c.scale(1, 0.22)
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(6); c.arc(0, 0, 85, 0, 2 * PI); c.stroke(); c.restore()
    text(c, "13", 900, ty + 2, 40, (1, 1, 1), 0.95)
    fig(c, 1030, ty, 115, P(lean=0.03), face=-1, rim=RED, eyes="red", number=12, rimw=0.7)
    c.restore()
    c.set_source_rgba(0, 0, 0, 0.5); c.set_line_width(10)
    c.rectangle(80, H / 2 - sh / 2 - 30, W - 160, sh); c.stroke()
    caption(c, t, 3.4, 6.0, "THROUGH THE SLIT", "THE DOOR DOESN'T LEAD OUT.")
    caption(c, t, 6.2, 9.0, "", "IT LEADS TO SPOT 13.")
    vignette(c, 0.6)

SMOKE = [(random.Random(i).uniform(0, W), random.Random(i + 50).uniform(150, 600), random.Random(i + 99).uniform(80, 200)) for i in range(26)]

def s12(c, t):
    purple_sky(c, t, 560)
    gy = 560
    hit = 4.4
    free = seg(t, 4.9, 6.4)
    for i in range(8):
        x = 900 + i * 48
        p = mix(P(lean=0.05), KNEEL, seg(t, 6.3 + i * 0.08, 7.0 + i * 0.08))
        eye = "red" if free < 0.5 else "white"
        fig(c, x, gy - 30, 120, p, face=-1, rim=RED if free < 0.5 else (0.6, 0.55, 0.7), eyes=eye, rimw=0.6,
            alpha=0.9, number=i + 3)
    lx, ly = 760, 200
    c.set_source_rgb(0.08, 0.07, 0.1); c.rectangle(lx - 10, ly + 20, 20, gy - ly - 20); c.fill()
    if t < hit:
        spotlight(c, 700, gy, ly, 22, 110, 0.18 + 0.05 * math.sin(t * 20))
        glow(c, lx, ly, 120, GOLD, 0.6)
        c.set_source_rgb(1, 0.9, 0.6); c.arc(lx, ly, 30, 0, 2 * PI); c.fill()
    else:
        c.set_source_rgb(0.25, 0.22, 0.2); c.arc(lx, ly, 30, 0, 2 * PI); c.fill()
        c.set_source_rgb(0.9, 0.85, 0.7); c.set_line_width(2)
        for k in range(7):
            a = k * 0.9 + 0.3
            c.move_to(lx, ly); c.line_to(lx + 32 * math.cos(a), ly + 32 * math.sin(a)); c.stroke()
        if t - hit < 1.5: flame(c, lx, ly + 10, 20 * (1 - (t - hit) / 1.5), t, 4)
    walk_k = seg(t, 0, 3.0)
    bx = lerp(-120, 700, walk_k)
    bp = walk(t * 7, 0.4, 0.08) if t < 3.0 else STAND
    fig(c, bx, gy, 210, mix(bp, P(lean=0.05, a1=(2.6, 0.6), a2=(2.4, 0.6), l1=bp["l1"], l2=bp["l2"]), 1.0),
        face=1, wmul=2.1, hmul=1.15, rim=(0.6, 0.5, 0.7), rimw=0.8)
    sh_y = gy - 0.66 * 210
    thrust = seg(t, 3.4, hit)
    ap = mix(P(lean=0, l1=(0.05, 0), l2=(-0.05, 0), a1=(2.7, 0.3), a2=(2.5, 0.4)), P(lean=0.15, l1=(0.05, 0), l2=(-0.05, 0), a1=(3.0, 0.0), a2=(2.9, 0.1)), thrust)
    eyes = (1, lerp(1, 0.2, seg(t, 0, hit)), lerp(1, 0.2, seg(t, 0, hit))) if t < hit + 0.6 else "white"
    head = fig(c, bx, sh_y, 130, ap, face=1, rim=GOLD, eyes=eyes, whistle=True)
    if t < hit:
        brx, bry = bx + lerp(0, 50, thrust), head[1] - 70 - lerp(0, 40, thrust)
        c.save(); c.translate(brx, bry + 45); brazier(c, 0, 0, 60, t, 2); c.restore()
    if t > hit:
        sm = seg(t, hit, hit + 3)
        for (x, y, r) in SMOKE:
            glow(c, x + math.sin(t + x) * 20, y - (t - hit) * 10, r * (0.6 + sm), (0.55, 0.52, 0.6), 0.32 * sm)
    if hit < t < hit + 0.15:
        c.set_source_rgb(1, 1, 1); c.paint()
    caption(c, t, 0.6, 4.0, "ROOK", "BREAK THE LIGHT.")
    caption(c, t, 6.6, 10.0, "", "THE GUARDS WOKE UP.")
    vignette(c, 0.7)

def s13(c, t):
    vgrad(c, [(0, (0.22, 0.18, 0.38)), (0.55, (0.55, 0.42, 0.6)), (0.8, (0.86, 0.62, 0.66)), (1, (0.5, 0.4, 0.5))])
    c.set_source_rgb(0.2, 0.15, 0.27)
    c.move_to(0, 470); c.curve_to(300, 400, 600, 480, 900, 420); c.curve_to(1050, 390, 1200, 440, W, 430)
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    gy = 600
    c.set_source_rgb(0.08, 0.06, 0.1); c.rectangle(0, gy, W, H - gy); c.fill()
    stop = seg(t, 5.0, 5.6)
    for i in range(16):
        x = 320 + 70 * min(t, 5.3) + 260 - i * 62
        if x < -80: continue
        ward = i >= 4
        if i == 0:
            p = walk(t * 6) if t < 5.3 else mix(STAND, WHISTLE, seg(t, 5.5, 6.0))
            fig(c, x, gy, 140, p, face=1, rim=GOLD, whistle=True)
        else:
            p = walk(t * 6 + i * 0.7) if t < 5.3 else walk(t * 3 + i, 0.15)
            fig(c, x, gy, 150 if ward else (100 if i == 1 else (175 if i == 3 else 140)),
                p, face=1, wmul=2.1 if i == 3 else 1, hmul=1.15 if i == 3 else 1,
                rim=(0.95, 0.75, 0.75), rimw=0.5, glasses=(i == 1), ponytail=(i == 2),
                number=(i - 3) if ward else None, eyes="white")
    caption(c, t, 0.6, 4.6, "SUNRISE", "SIXTEEN WALKED OUT.")
    caption(c, t, 5.8, 9.0, "", "ASH KEPT HIS PROMISE.")
    vignette(c, 0.55)

def s14(c, t):
    z = lerp(1.0, 4.0, seg(t, 2.4, 5.8))
    fx, fy = 980, 360
    c.save(); c.translate(fx, fy); c.scale(z, z); c.translate(-fx, -fy)
    vgrad(c, [(0, (0.08, 0.06, 0.16)), (1, (0.3, 0.22, 0.38))])
    c.set_source_rgb(0.1, 0.08, 0.15)
    c.move_to(0, 520); c.curve_to(400, 460, 700, 520, 900, 380); c.curve_to(1000, 330, 1100, 360, W, 420)
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    c.set_source_rgb(0.2, 0.18, 0.25); c.save(); c.translate(fx, fy - 2); c.scale(1, 0.3)
    c.set_line_width(6); c.arc(0, 0, 26, 0, 2 * PI); c.stroke(); c.restore()
    if t > 2.0:
        a = 0.3 + 0.4 * max(0, 1 - (t - 2) * 3)
        g = cairo.LinearGradient(0, 0, 0, fy)
        g.add_color_stop_rgba(0, *GOLD, 0.0); g.add_color_stop_rgba(1, *GOLD, a)
        c.set_source(g); c.move_to(fx - 3, 0); c.line_to(fx + 3, 0); c.line_to(fx + 14, fy); c.line_to(fx - 14, fy); c.close_path(); c.fill()
        glow(c, fx, fy, 30, GOLD, 0.7)
        al = seg(t, 3.0, 4.0)
        counter(c, fx, fy - 30, 100, 10, GOLD, al)
        text(c, "ROUND 14", fx, fy + 16, 5, (1, 1, 1), al)
    c.restore()
    if t > 6.0:
        c.set_source_rgba(0, 0, 0, seg(t, 6.0, 6.6)); c.paint()
        al = fade(t, 6.6, 9.5, 0.4, 0.2)
        text(c, "WOULD YOU HAVE LOOKED", W / 2, 340, 40, (1, 1, 1), al)
        text(c, "THROUGH THE DOOR?", W / 2, 395, 40, GOLD, al)
    vignette(c, 0.6)

SCENES = [(s01, 6), (s02, 8), (s03, 8), (s04, 5), (s05, 8), (s06, 8), (s07, 9), (s08, 7),
          (s09, 8), (s10, 8), (s11, 9), (s12, 10), (s13, 9), (s14, 8)]

def render_scene(i):
    fn, dur = SCENES[i]
    n = int(dur * FPS)
    tmp = f"{OUT}/s{i:02d}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for f in range(n):
        c = cairo.Context(surf)
        c.set_source_rgb(0, 0, 0); c.paint()
        fn(c, f / FPS)
        if f < 6:  # fade in from black
            c.set_source_rgba(0, 0, 0, 1 - f / 6); c.paint()
        if f >= n - 6:
            c.set_source_rgba(0, 0, 0, (f - (n - 7)) / 6); c.paint()
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, f"{OUT}/s{i:02d}.mp4")
    return i

def still(i, t, path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); c.set_source_rgb(0, 0, 0); c.paint()
    SCENES[i][0](c, t); surf.write_to_png(path)

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for spec in sys.argv[2:]:
            i, t = spec.split(":")
            still(int(i), float(t), f"{OUT}/still_{i}_{t}.png")
    else:
        idx = list(range(len(SCENES))) if sys.argv[1] == "all" else [int(x) for x in sys.argv[1:]]
        with Pool(2) as pool:
            for i in pool.imap_unordered(render_scene, idx):
                print("done", i, flush=True)
