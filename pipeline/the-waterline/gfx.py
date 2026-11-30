# The Waterline - drawing library (pycairo). Shared by every episode.
import cairo, math, random

W, H, FPS = 1280, 720, 30
PI = math.pi
GOLD = (1.0, 0.784, 0.29)      # #FFC84A hero rim
RED = (1.0, 0.165, 0.165)      # #FF2A2A enemy eyes
INK = (0.025, 0.025, 0.04)
ORANGE = (1.0, 0.48, 0.12)
FLARE = (1.0, 0.32, 0.16)
WHITE = (1, 1, 1)
FONT = "DejaVu Sans"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x):
    x = clamp(x); return x * x * (3 - 2 * x)
def eout(x):
    x = clamp(x); return 1 - (1 - x) ** 3
def ein(x):
    x = clamp(x); return x ** 3
def lerp(a, b, t): return a + (b - a) * t
def seg(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= a)
def fade(t, a, b, fi=0.4, fo=0.4): return clamp((t - a) / fi) * clamp((b - t) / fo)
def mixc(a, b, t): return tuple(lerp(a[i], b[i], t) for i in range(3))
def noise1(x, seed=0):
    return (math.sin(x * 1.7 + seed * 1.3) * 0.5 + math.sin(x * 3.1 + seed * 2.7) * 0.3 + math.sin(x * 7.3 + seed) * 0.2)

# ---------------- poses (side view) ----------------
def P(lean=0.0, l1=(0.08, 0.05), l2=(-0.08, 0.05), a1=(0.15, 0.2), a2=(-0.15, 0.2)):
    return dict(lean=lean, l1=l1, l2=l2, a1=a1, a2=a2)
STAND = P()
CROUCH = P(lean=0.35, l1=(1.2, 2.1), l2=(0.9, 1.9), a1=(0.6, 0.8), a2=(0.3, 0.9))
SIT = P(lean=-0.05, l1=(1.5, 1.4), l2=(1.4, 1.6), a1=(0.4, 0.3), a2=(-0.2, 0.3))
KNEEL = P(lean=0.15, l1=(1.4, 2.6), l2=(0.2, 1.6), a1=(0.1, 0.1), a2=(-0.1, 0.1))
ARMSUP = P(a1=(2.9, 0.1), a2=(2.7, 0.2))
REACH = P(lean=0.25, a1=(1.6, 0.1), a2=(1.3, 0.2), l1=(0.3, 0.2), l2=(-0.2, 0.1))
HOLDUP = P(lean=0.02, a1=(2.6, 0.3), a2=(0.2, 0.3))          # flare raised in a1
CARRY = P(lean=0.05, a1=(0.9, 1.4), a2=(0.8, 1.5))            # holding something to chest
WAVE = P(a1=(2.7, 0.6), a2=(-0.1, 0.2))
LOOKDOWN = P(lean=0.35, a1=(0.4, 0.2), a2=(0.2, 0.3), l1=(0.15, 0.1), l2=(-0.1, 0.1))
PUSH = P(lean=0.5, l1=(0.5, 0.3), l2=(-0.6, 0.2), a1=(1.5, 0.05), a2=(1.4, 0.1))
PADDLE1 = P(lean=0.3, l1=(1.4, 2.4), l2=(0.3, 1.7), a1=(1.9, 0.6), a2=(1.2, 0.8))
PADDLE2 = P(lean=0.4, l1=(1.4, 2.4), l2=(0.3, 1.7), a1=(0.6, 0.4), a2=(0.2, 0.5))
SWIM = P(lean=1.35, l1=(0.3, 0.1), l2=(-0.3, 0.1), a1=(2.8, 0.1), a2=(1.2, 0.3))

def walk(ph, amp=0.45, lean=0.05):
    s = math.sin(ph)
    k1 = 0.15 + 0.6 * max(0, math.sin(ph + 1.3)); k2 = 0.15 + 0.6 * max(0, math.sin(ph + 1.3 + PI))
    return P(lean, (amp * s, k1), (-amp * s, k2), (-0.5 * amp * s, 0.35), (0.5 * amp * s, 0.35))

def run(ph):
    s = math.sin(ph)
    k1 = 0.3 + 1.2 * max(0, math.sin(ph + 1.2)); k2 = 0.3 + 1.2 * max(0, math.sin(ph + 1.2 + PI))
    return P(0.32, (0.8 * s, k1), (-0.8 * s, k2), (-0.9 * s, 1.5), (0.9 * s, 1.5))

def mix(p, q, t):
    t = clamp(t); o = {}
    for k in p:
        o[k] = lerp(p[k], q[k], t) if k == "lean" else (lerp(p[k][0], q[k][0], t), lerp(p[k][1], q[k][1], t))
    return o

def breathe(p, t, k=0.03):
    q = dict(p); q["lean"] = p["lean"] + k * math.sin(t * 2.1)
    return q

# ---------------- stickman (side view) ----------------
def fig(c, x, gy, s, pose, face=1, rim=None, eyes="white", fill=INK, alpha=1.0, wmul=1.0, hmul=1.0,
        rot=0.0, glasses=False, pack=False, cane=False, cap=False, rimw=1.0, look=0.0, blink=False):
    """Draws a stickman. Returns dict of joint positions in screen space (head, hand1, hand2, neck, hip)."""
    L = 0.21 * s; T = 0.30 * s; r = 0.115 * s * hmul; w = 0.055 * s * wmul
    lean = pose["lean"]
    def leg(th, k):
        kx, ky = L * math.sin(th) * face, L * math.cos(th)
        return (kx, ky), (kx + L * math.sin(th - k) * face, ky + L * math.cos(th - k))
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
        if cane:
            h = arms[1][1]; c.move_to(*h); c.line_to(h[0] + 0.04 * s * face, 0)

    def packshape():
        # backpack: rounded block behind the upper back
        mx, my = lerp(hx, nx, 0.6), lerp(hy, ny, 0.6)
        c.save(); c.translate(mx, my); c.rotate(lean * face)
        bw, bh = 0.11 * s, 0.17 * s
        c.rectangle(-face * (0.03 * s + bw) if face > 0 else 0.03 * s, -bh / 2, bw, bh)
        c.restore()

    c.save(); c.translate(x, gy); c.rotate(rot)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if rim:
        off = max(1.2, 0.012 * s) * rimw
        c.save(); c.translate(-off * face, -off)
        c.set_source_rgba(*rim, 0.95 * alpha); c.set_line_width(w + off)
        path(); c.stroke()
        c.arc(hcx, hcy, r + off * 0.5, 0, 2 * PI); c.fill()
        if pack: packshape(); c.fill()
        c.restore()
    c.set_source_rgba(*fill, alpha); c.set_line_width(w)
    path(); c.stroke()
    c.arc(hcx, hcy, r, 0, 2 * PI); c.fill()
    if pack:
        packshape(); c.fill()
    if cap:
        c.move_to(hcx - r * 1.0, hcy - r * 0.35); c.line_to(hcx + face * r * 1.55, hcy - r * 0.45)
        c.set_line_width(r * 0.28); c.stroke()
    if glasses:
        c.set_source_rgba(1, 1, 1, 0.9 * alpha); c.set_line_width(max(1, 0.012 * s))
        for dx in (0.15, 0.6):
            c.arc(hcx + face * dx * r, hcy - 0.05 * r, 0.22 * r, 0, 2 * PI); c.stroke()
    if eyes and not blink:
        ex = [hcx + face * (0.2 + look * 0.15) * r, hcx + face * (0.62 + look * 0.15) * r]; ey = hcy - 0.1 * r
        if eyes == "red":
            for e in ex:
                g = cairo.RadialGradient(e, ey, 0, e, ey, r * 0.7)
                g.add_color_stop_rgba(0, 1, 0.2, 0.15, 0.8 * alpha); g.add_color_stop_rgba(1, 1, 0, 0, 0)
                c.set_source(g); c.arc(e, ey, r * 0.7, 0, 2 * PI); c.fill()
            c.set_source_rgba(1, 0.35, 0.3, alpha)
        elif isinstance(eyes, tuple): c.set_source_rgba(*eyes, alpha)
        else: c.set_source_rgba(1, 1, 1, alpha)
        for e in ex:
            c.arc(e, ey, max(1.2, 0.13 * r), 0, 2 * PI); c.fill()
    c.restore()
    cr, sr_ = math.cos(rot), math.sin(rot)
    def tw(px, py): return (x + px * cr - py * sr_, gy + px * sr_ + py * cr)
    return dict(head=tw(hcx, hcy), r=r, hand1=tw(*arms[0][1]), hand2=tw(*arms[1][1]), neck=tw(nx, ny), hip=tw(hx, hy))

def you(c, x, gy, s, pose, face=1, t=0.0, **kw):
    kw.setdefault("rim", GOLD); kw.setdefault("pack", True)
    return fig(c, x, gy, s, pose, face, **kw)

# ---------------- dog (side view) ----------------
def dog(c, x, gy, s, face=1, t=0.0, mode="stand", rim=(0.82, 0.76, 0.68), alpha=1.0, eyes="white", fill=INK):
    """Small scruffy dog. s = body length. mode: stand, walk, run, sit, growl, carried"""
    c.save(); c.translate(x, gy); c.scale(face, 1)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    lw = 0.2 * s; lh = 0.34 * s
    ph = t * (16 if mode == "run" else 9)
    low = 0.07 * s if mode == "growl" else 0.0
    hip = (-0.32 * s, -lh - 0.05 * s); sh = (0.26 * s, -lh - 0.08 * s + low)
    if mode == "sit": hip = (-0.25 * s, -0.16 * s); sh = (0.2 * s, -lh - 0.2 * s)
    head = (sh[0] + 0.2 * s, sh[1] - 0.2 * s + low * 2.2)
    def legs():
        out = []
        for i, (bx, by) in enumerate((hip, hip, sh, sh)):
            if mode in ("walk", "run"):
                a = math.sin(ph + i * PI * (0.5 if mode == "run" else 1.0) + (PI if i % 2 else 0)) * (0.6 if mode == "run" else 0.35)
            else: a = (0.1 if i % 2 else -0.1)
            fx, fy = bx + math.sin(a) * lh, 0
            if mode == "sit" and i < 2: fx, fy = bx + 0.22 * s, 0
            if mode == "carried": fx, fy = bx + (0.05 * s if i < 2 else -0.05 * s), by + lh * 0.55
            out.append(((bx, by), (fx, fy)))
        return out
    tail_a = math.sin(t * 14) * 0.5 if mode not in ("growl",) else -0.3
    def shape(ox=0.0, oy=0.0, grow=0.0):
        c.new_path()
        c.move_to(hip[0] + ox, hip[1] + oy); c.line_to(sh[0] + ox, sh[1] + oy)
        c.set_line_width(lw + grow); c.stroke()
        c.set_line_width(0.07 * s + grow)
        for (b, f) in legs():
            c.move_to(b[0] + ox, b[1] + oy); c.line_to(f[0] + ox, f[1] + oy)
        c.move_to(sh[0] + ox, sh[1] + oy); c.line_to(head[0] + ox, head[1] + oy)
        tx = hip[0] - 0.08 * s
        c.move_to(tx + ox, hip[1] + oy)
        c.curve_to(tx - 0.12 * s + ox, hip[1] - 0.1 * s + oy, tx - 0.2 * s + ox, hip[1] - 0.25 * s * math.cos(tail_a) + oy,
                   tx - 0.17 * s + ox + 0.1 * s * math.sin(tail_a), hip[1] - 0.32 * s * (1 if mode != "growl" else -0.2) + oy)
        c.stroke()
        c.arc(head[0] + ox, head[1] + oy, 0.13 * s + grow / 2, 0, 2 * PI); c.fill()
        # snout
        c.set_line_width(0.11 * s + grow)
        c.move_to(head[0] + ox, head[1] + 0.02 * s + oy); c.line_to(head[0] + 0.18 * s + ox, head[1] + 0.05 * s + oy); c.stroke()
        # floppy ear
        c.move_to(head[0] - 0.05 * s + ox, head[1] - 0.08 * s + oy)
        c.line_to(head[0] - 0.15 * s + ox, head[1] + 0.1 * s + oy); c.line_to(head[0] - 0.01 * s + ox, head[1] - 0.02 * s + oy)
        c.close_path(); c.fill()
        # scruff
        for k in range(5):
            c.move_to(head[0] - 0.04 * s + k * 0.03 * s + ox, head[1] - 0.12 * s + oy)
            c.line_to(head[0] - 0.06 * s + k * 0.035 * s + ox, head[1] - 0.19 * s + oy)
        c.set_line_width(0.03 * s); c.stroke()
    if rim:
        c.set_source_rgba(*rim, 0.9 * alpha); shape(-0.015 * s, -0.015 * s, 0.02 * s)
    c.set_source_rgba(*fill, alpha); shape()
    if eyes:
        c.set_source_rgba(*(eyes if isinstance(eyes, tuple) else WHITE), alpha)
        c.arc(head[0] + 0.05 * s, head[1] - 0.03 * s, 0.022 * s, 0, 2 * PI); c.fill()
    if mode == "growl":
        c.set_source_rgba(1, 1, 1, 0.8 * alpha)
        for k in range(3):
            c.move_to(head[0] + 0.1 * s + k * 0.025 * s, head[1] + 0.07 * s); c.line_to(head[0] + 0.11 * s + k * 0.025 * s, head[1] + 0.1 * s)
        c.set_line_width(0.015 * s); c.stroke()
    c.restore()
    return (x + face * head[0], gy + head[1])

# ---------------- top-down figures ----------------
def td(c, x, y, r, ang=0.0, ph=0.0, rim=None, fill=INK, alpha=1.0, big=1.0, pack=False):
    c.save(); c.translate(x, y); c.rotate(ang)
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
    if pack:
        c.rectangle(-r * 1.5, -r * 0.6, r * 0.8, r * 1.2); c.fill()
    c.restore()

def td_dog(c, x, y, r, ang=0.0, t=0.0, rim=(0.82, 0.76, 0.68), alpha=1.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    for col, g in ((rim, 1.5), (INK, 0)):
        c.set_source_rgba(*col, alpha)
        c.save(); c.scale(1.6, 0.8); c.arc(0, 0, r + g * 0.6, 0, 2 * PI); c.restore(); c.fill()
        c.arc(r * 1.7, 0, r * 0.65 + g * 0.5, 0, 2 * PI); c.fill()
        c.set_line_width(r * 0.3 + g); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-r * 1.5, 0); c.line_to(-r * 2.4, math.sin(t * 14) * r * 0.6); c.stroke()
    c.restore()

# ---------------- light & atmosphere ----------------
def glow(c, x, y, rad, col, a):
    if rad <= 0 or a <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, rad)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.arc(x, y, rad, 0, 2 * PI); c.fill()

def flame(c, x, y, sz, t, seed=0, cols=None):
    glow(c, x, y - sz * 0.5, sz * 4, (1, 0.45, 0.1), 0.28)
    cols = cols or [((1, 0.42, 0.08), 1.0), ((1, 0.65, 0.15), 0.72), ((1, 0.9, 0.55), 0.4)]
    for i, (col, k) in enumerate(cols):
        fl = 1 + 0.15 * math.sin(t * 13 + seed * 3 + i) + 0.1 * math.sin(t * 21 + seed)
        hh = sz * 1.6 * k * fl; ww = sz * 0.55 * k
        sway = math.sin(t * 7 + seed) * sz * 0.15
        c.set_source_rgba(*col, 0.95)
        c.move_to(x - ww, y)
        c.curve_to(x - ww, y - hh * 0.5, x + sway, y - hh * 0.7, x + sway, y - hh)
        c.curve_to(x + sway, y - hh * 0.7, x + ww, y - hh * 0.5, x + ww, y)
        c.close_path(); c.fill()

def flare_fx(c, x, y, sz, t, seed=0, life=1.0):
    """Burning road flare tip: hot core, red-orange glow, sparks."""
    fl = 0.85 + 0.15 * math.sin(t * 31 + seed) * math.sin(t * 17)
    glow(c, x, y, sz * 9 * life * fl, FLARE, 0.22 * life)
    glow(c, x, y, sz * 3 * life, (1, 0.6, 0.35), 0.55 * life)
    c.set_source_rgba(1, 0.95, 0.85, life); c.arc(x, y, sz * 0.5, 0, 2 * PI); c.fill()
    rng = random.Random(int(t * 30) + seed * 1000)
    for k in range(int(9 * life)):
        a = rng.uniform(-PI, 0); d = rng.uniform(0.5, 3.5) * sz
        c.set_source_rgba(1, rng.uniform(0.6, 0.95), 0.4, rng.uniform(0.4, 1) * life)
        c.arc(x + math.cos(a) * d, y + math.sin(a) * d - sz * 0.3, max(0.7, sz * 0.09), 0, 2 * PI); c.fill()

def flare_stick(c, x, y, ang, s, lit=False, t=0.0, seed=0, life=1.0):
    """A road flare held at (x,y) pointing by ang (0 = up)."""
    tx, ty = x + math.sin(ang) * s, y - math.cos(ang) * s
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.set_source_rgb(0.75, 0.12, 0.1); c.set_line_width(s * 0.16)
    c.move_to(x - math.sin(ang) * s * 0.2, y + math.cos(ang) * s * 0.2); c.line_to(tx, ty); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if lit: flare_fx(c, tx, ty, s * 0.16, t, seed, life)
    return (tx, ty)

def vignette(c, k=0.75):
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, W * 0.72)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, k)
    c.set_source(g); c.paint()

def vgrad(c, stops, y0=0, y1=H, x0=-2000, x1=4000):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for p, col in stops: g.add_color_stop_rgb(p, *col)
    c.set_source(g); c.rectangle(x0, y0 - 3000, x1 - x0, (y1 - y0) + 6000); c.fill()

def rain(c, t, k=1.0, wind=0.25, seed=1):
    if k <= 0: return
    rng = random.Random(seed)
    c.set_line_width(1.2); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(int(170 * k)):
        x0 = rng.uniform(-100, W + 100); sp = rng.uniform(900, 1300); ln = rng.uniform(14, 28)
        y = (rng.uniform(0, H + 60) + t * sp) % (H + 60) - 30
        x = x0 + wind * (y + t * sp * 0.2) % W * 0.0 + wind * y * 0.4
        c.set_source_rgba(0.75, 0.75, 0.9, rng.uniform(0.15, 0.35) * k)
        c.move_to(x, y); c.line_to(x + wind * ln, y + ln); c.stroke()

def lightning(c, t, at, x=900, seed=3):
    d = t - at
    if 0 <= d < 0.35:
        a = (1 - d / 0.35) * (1 if d < 0.08 or 0.14 < d < 0.2 else 0.4)
        c.set_source_rgba(0.8, 0.8, 1, 0.45 * a); c.paint()
        rng = random.Random(seed); px, py = x, 0
        c.set_source_rgba(1, 1, 1, a); c.set_line_width(3)
        c.move_to(px, py)
        while py < 300:
            px += rng.uniform(-35, 35); py += rng.uniform(25, 50); c.line_to(px, py)
        c.stroke()

def smoke(c, x, y, t, k=1.0, col=(0.55, 0.5, 0.6), seed=0):
    rng = random.Random(seed)
    for i in range(10):
        ph = (t * 0.25 + i / 10) % 1
        sx = x + rng.uniform(-10, 10) + math.sin(ph * 6 + i) * 15 + ph * 40
        glow(c, sx, y - ph * 220, 18 + ph * 60, col, 0.18 * (1 - ph) * k)

# ---------------- moods ----------------
MOODS = {
    "night":  dict(sky=[(0, (0.035, 0.03, 0.09)), (0.65, (0.12, 0.09, 0.24)), (1, (0.2, 0.15, 0.33))],
                   water=((0.07, 0.07, 0.15), (0.01, 0.01, 0.035)), bld=(0.075, 0.065, 0.13), far=(0.11, 0.09, 0.2), moon=True),
    "storm":  dict(sky=[(0, (0.02, 0.02, 0.05)), (1, (0.09, 0.08, 0.16))],
                   water=((0.05, 0.05, 0.1), (0.005, 0.005, 0.02)), bld=(0.06, 0.055, 0.1), far=(0.08, 0.07, 0.14), moon=False),
    "dawn":   dict(sky=[(0, (0.16, 0.13, 0.3)), (0.6, (0.5, 0.38, 0.55)), (1, (0.86, 0.6, 0.6))],
                   water=((0.27, 0.22, 0.36), (0.05, 0.04, 0.09)), bld=(0.12, 0.1, 0.18), far=(0.3, 0.24, 0.38), moon=False),
    "day":    dict(sky=[(0, (0.3, 0.3, 0.42)), (1, (0.56, 0.53, 0.63))],
                   water=((0.2, 0.21, 0.29), (0.04, 0.045, 0.08)), bld=(0.13, 0.12, 0.19), far=(0.36, 0.35, 0.47), moon=False),
    "sunset": dict(sky=[(0, (0.16, 0.08, 0.26)), (0.55, (0.55, 0.22, 0.36)), (0.85, (0.98, 0.5, 0.25)), (1, (1, 0.7, 0.35))],
                   water=((0.32, 0.16, 0.24), (0.04, 0.02, 0.06)), bld=(0.1, 0.06, 0.13), far=(0.3, 0.14, 0.3), moon=False),
}

def sky(c, t, mood="night", moon_xy=(1060, 110)):
    m = MOODS[mood]
    vgrad(c, m["sky"])
    if mood in ("night",):
        rng = random.Random(11)
        for i in range(90):
            x, y = rng.uniform(0, W), rng.uniform(0, H * 0.55)
            c.set_source_rgba(1, 1, 1, rng.uniform(0.15, 0.6) * (0.7 + 0.3 * math.sin(t * rng.uniform(1, 3) + i)))
            c.arc(x, y, rng.uniform(0.6, 1.4), 0, 2 * PI); c.fill()
    if m["moon"] and moon_xy:
        mx, my = moon_xy
        glow(c, mx, my, 150, (0.75, 0.7, 1.0), 0.25)
        c.set_source_rgb(0.92, 0.9, 1.0); c.arc(mx, my, 30, 0, 2 * PI); c.fill()
        c.set_source_rgba(0.75, 0.72, 0.9, 0.5); c.arc(mx - 8, my - 6, 6, 0, 2 * PI); c.fill(); c.arc(mx + 9, my + 8, 4, 0, 2 * PI); c.fill()
    if mood == "sunset":
        glow(c, 300, 520, 260, (1, 0.6, 0.25), 0.45)
    if mood == "dawn":
        glow(c, 200, 560, 300, (1, 0.75, 0.55), 0.35)

# ---------------- far city ----------------
_FR = random.Random(5)
FAR = []
_x = -200
while _x < W * 3:
    bw = _FR.randint(40, 120); bh = _FR.randint(40, 220)
    FAR.append((_x, bw, bh, _FR.random())); _x += bw + _FR.randint(-8, 30)
SPIRE_FAR_X = 820

def far_city(c, t, horizon, mood="night", off=0, spire_x=SPIRE_FAR_X, beam=True, beam_ang=None, spire_scale=1.0, lit=0.35):
    m = MOODS[mood]
    for (bx, bw, bh, r) in FAR:
        xx = bx - off
        if xx > W + 200 or xx + bw < -200: continue
        c.set_source_rgb(*m["far"]); c.rectangle(xx, horizon - bh * 0.6, bw, bh * 0.6 + 4); c.fill()
        if r > 0.7 and mood in ("night", "storm"):
            c.set_source_rgba(1, 0.55, 0.25, lit * (0.6 + 0.4 * math.sin(t * 2 + r * 9)))
            c.rectangle(xx + bw * 0.4, horizon - bh * 0.6 + 8, 4, 5); c.fill()
    if spire_x is not None:
        spire(c, t, spire_x - off, horizon, 1.0 * spire_scale, mood, beam, beam_ang)

def spire(c, t, x, base, s, mood="night", beam=True, beam_ang=None, beam_a=1.0):
    m = MOODS[mood]
    top = base - 400 * s
    col = mixc(m["far"], (0, 0, 0), 0.35)
    c.set_source_rgb(*col)
    c.move_to(x - 26 * s, base); c.line_to(x - 16 * s, top + 60 * s); c.line_to(x - 6 * s, top + 20 * s)
    c.line_to(x + 6 * s, top + 20 * s); c.line_to(x + 16 * s, top + 60 * s); c.line_to(x + 26 * s, base); c.close_path(); c.fill()
    c.set_line_width(3 * s); c.move_to(x, top + 20 * s); c.line_to(x, top - 40 * s); c.stroke()
    for k in range(9):
        c.set_source_rgba(1, 0.8, 0.45, 0.5); c.rectangle(x - 3 * s, top + 70 * s + k * 32 * s, 6 * s, 3 * s); c.fill()
    lx, ly = x, top + 14 * s
    if beam:
        a = beam_ang if beam_ang is not None else math.sin(t * 0.35) * 0.9
        L = 1600
        c.save(); c.translate(lx, ly); c.rotate(a)
        g = cairo.LinearGradient(0, 0, L, 0)
        g.add_color_stop_rgba(0, *GOLD, 0.55 * beam_a); g.add_color_stop_rgba(1, *GOLD, 0)
        c.set_source(g); c.move_to(0, -2); c.line_to(L, -110); c.line_to(L, 110); c.line_to(0, 2); c.close_path(); c.fill()
        c.restore()
        glow(c, lx, ly, 40 * s + 20, GOLD, 0.8 * beam_a)
    else:
        c.set_source_rgba(0.3, 0.3, 0.35, 1); c.arc(lx, ly, 5 * s, 0, 2 * PI); c.fill()
    c.set_source_rgba(1, 0.2, 0.2, 0.6 + 0.4 * (math.sin(t * 4) > 0)); c.arc(x, top - 40 * s, 3 * s, 0, 2 * PI); c.fill()
    return (lx, ly)

# ---------------- buildings & water (side view) ----------------
def building(c, x, w, gy, floors, fh, mood="night", numbers=False, seed=0, lit=(), wall=None, num_x=None, paint=(0.9, 0.88, 0.8)):
    m = MOODS[mood]
    col = wall or m["bld"]
    top = gy - floors * fh
    c.set_source_rgb(*col); c.rectangle(x, top, w, floors * fh + 600); c.fill()
    c.set_source_rgba(1, 1, 1, 0.035); c.rectangle(x, top, w * 0.06, floors * fh + 600); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(2)
    rng = random.Random(seed)
    for f in range(floors + 3):
        y = gy - f * fh
        c.move_to(x, y); c.line_to(x + w, y); c.stroke()
        nwin = max(1, int(w / 70))
        for k in range(nwin):
            wx = x + 28 + k * (w - 56) / max(1, nwin - 1) if nwin > 1 else x + w / 2
            if numbers and k == 0 and w > 150: continue
            wy = y - fh * 0.72
            on = (f + 1, k) in lit
            c.set_source_rgba(1, 0.62, 0.3, 0.85) if on else c.set_source_rgba(0.02, 0.02, 0.05, 0.85)
            c.rectangle(wx - 11, wy, 22, fh * 0.45); c.fill()
            if on: glow(c, wx, wy + fh * 0.2, 50, (1, 0.5, 0.2), 0.25)
    c.set_source_rgb(*mixc(col, (0, 0, 0), 0.3)); c.rectangle(x - 4, top - 8, w + 8, 10); c.fill()
    if numbers:
        nx = num_x if num_x is not None else x + 34
        for f in range(1, floors + 1):
            y = gy - (f - 1) * fh - fh * 0.5
            text(c, str(f), nx, y + fh * 0.18, fh * 0.42, paint, 0.75, shadow=False)
    return top

def wl_y(gy, fh, wl):
    return gy - wl * fh

def water(c, t, y, mood="night", x0=-400, x1=W + 400, refl=(), seed=0, calm=1.0, alpha=0.94):
    """Side-view water surface at y. refl: list of (x, col, strength, width)."""
    m = MOODS[mood]
    top, deep = m["water"]
    g = cairo.LinearGradient(0, y, 0, y + 260)
    g.add_color_stop_rgba(0, *top, alpha); g.add_color_stop_rgba(1, *deep, min(1, alpha + 0.04))
    c.set_source(g); c.rectangle(x0, y, x1 - x0, 2000); c.fill()
    for (rx, col, k, wd) in refl:
        for i in range(14):
            yy = y + 4 + i * 9 * (1 + i * 0.08)
            ww = wd * (0.6 + 0.4 * math.sin(t * 2.2 + i * 1.7 + rx)) * (1 + i * 0.05)
            c.set_source_rgba(*col, k * 0.55 * (1 - i / 14))
            c.rectangle(rx - ww / 2 + math.sin(t * 1.4 + i) * 4, yy, ww, 2.2); c.fill()
    rng = random.Random(seed)
    c.set_line_width(1.4)
    for i in range(60):
        rx = rng.uniform(x0, x1); dy = rng.uniform(4, 220) ** 1.08
        ln = rng.uniform(20, 90) * (1 + dy / 200)
        sh = math.sin(t * rng.uniform(0.6, 1.4) + i) * 12 * calm
        c.set_source_rgba(0.6, 0.6, 0.85, 0.09 * (1 - min(1, dy / 260)))
        c.move_to(rx + sh, y + dy); c.line_to(rx + sh + ln, y + dy); c.stroke()
    c.set_source_rgba(0.75, 0.75, 1, 0.22); c.set_line_width(1.6)
    c.move_to(x0, y + 0.5)
    for xx in range(int(x0), int(x1) + 20, 20):
        c.line_to(xx, y + 0.5 + math.sin(xx * 0.05 + t * 1.5) * 0.9 * calm)
    c.stroke()

def under_eyes(c, x, y, s, t, a=1.0, seed=0, body=0.0):
    """A pair of red eyes under the surface (s = scale). body adds a faint shape under them."""
    if a <= 0: return
    wob = math.sin(t * 1.3 + seed) * s * 0.12
    blink = 1.0 if (math.sin(t * 0.7 + seed * 3.1) > -0.97) else 0.15
    if body > 0:
        c.set_source_rgba(0, 0, 0.02, 0.45 * a * body)
        c.arc(x + wob, y + s * 0.1, s * 0.9, 0, 2 * PI); c.fill()
        c.save(); c.translate(x + wob, y + s * 1.9); c.scale(1.6, 1)
        c.arc(0, 0, s * 0.9, PI, 2 * PI); c.restore(); c.fill()
    for dx in (-0.32, 0.32):
        ex, ey = x + wob + dx * s, y
        glow(c, ex, ey, s * 0.7, (1, 0.12, 0.1), 0.55 * a)
        c.set_source_rgba(1, 0.4, 0.35, a * blink)
        c.save(); c.translate(ex, ey); c.scale(1, blink); c.arc(0, 0, s * 0.12, 0, 2 * PI); c.restore(); c.fill()

def eyes_rise(c, t, wy, xs, depth0, depth1, k, s=14, seed=0, body=0.6, lit=()):
    """Many eyes; k 0..1 moves them from depth0 to depth1 below surface wy. lit: (x,rad) light pools that push them down."""
    for i, x in enumerate(xs):
        d = lerp(depth0, depth1, k) + 10 * math.sin(i * 2.3)
        a = 1.0
        for (lx, lr) in lit:
            if abs(x - lx) < lr: a *= clamp(abs(x - lx) / lr * 1.3 - 0.3)
        under_eyes(c, x, wy + d, s, t, a, seed + i, body)

# ---------------- roofs & props ----------------
def roof_hut(c, x, roof_y, s=1.0, door_open=0.0, col=(0.06, 0.055, 0.1)):
    w, h = 120 * s, 95 * s
    c.set_source_rgb(*col); c.rectangle(x, roof_y - h, w, h); c.fill()
    c.set_source_rgb(*mixc(col, (0, 0, 0), 0.4)); c.rectangle(x - 6, roof_y - h - 8, w + 12, 10); c.fill()
    dx = x + w * 0.55; dw = w * 0.3
    c.set_source_rgb(0.01, 0.01, 0.02); c.rectangle(dx, roof_y - h * 0.8, dw, h * 0.8); c.fill()
    c.set_source_rgb(*mixc(col, (0.3, 0.3, 0.35), 0.4))
    c.rectangle(dx + dw * door_open, roof_y - h * 0.8, dw * (1 - door_open), h * 0.8); c.fill()
    return (dx + dw / 2, roof_y)

def drum(c, x, roof_y, s, t, fire=1.0, seed=0):
    c.set_source_rgb(0.08, 0.07, 0.09); c.rectangle(x - 22 * s, roof_y - 62 * s, 44 * s, 62 * s); c.fill()
    c.set_source_rgba(0.3, 0.25, 0.3, 0.6); c.set_line_width(2)
    for k in (0.3, 0.7):
        c.move_to(x - 22 * s, roof_y - 62 * s * k); c.line_to(x + 22 * s, roof_y - 62 * s * k); c.stroke()
    if fire > 0:
        flame(c, x, roof_y - 60 * s, 18 * s * fire, t, seed)
        glow(c, x, roof_y - 70 * s, 320 * fire, (1, 0.45, 0.12), 0.18 * fire)

def water_tank(c, x, roof_y, s=1.0, col=(0.07, 0.06, 0.11)):
    c.set_source_rgb(*col); c.set_line_width(5 * s)
    for dx in (-30, 30):
        c.move_to(x + dx * s, roof_y); c.line_to(x + dx * 0.8 * s, roof_y - 60 * s); c.stroke()
    c.rectangle(x - 42 * s, roof_y - 150 * s, 84 * s, 92 * s); c.fill()
    c.move_to(x - 46 * s, roof_y - 150 * s); c.line_to(x, roof_y - 185 * s); c.line_to(x + 46 * s, roof_y - 150 * s); c.close_path(); c.fill()

def antenna(c, x, roof_y, h=160, col=(0.07, 0.06, 0.11), t=0.0):
    c.set_source_rgb(*col); c.set_line_width(4); c.move_to(x, roof_y); c.line_to(x, roof_y - h); c.stroke()
    c.set_line_width(2)
    for k in range(3):
        y = roof_y - h + 20 + k * 22; c.move_to(x - 20 + k * 4, y); c.line_to(x + 20 - k * 4, y); c.stroke()
    c.set_source_rgba(1, 0.2, 0.2, 0.5 + 0.5 * (math.sin(t * 3) > 0)); c.arc(x, roof_y - h, 3, 0, 2 * PI); c.fill()

def radio(c, x, y, s, t, talk=0.0):
    c.set_source_rgb(0.09, 0.08, 0.1); c.rectangle(x - 40 * s, y - 50 * s, 80 * s, 50 * s); c.fill()
    c.set_source_rgba(0.6, 0.55, 0.6, 0.6); c.set_line_width(2 * s)
    c.move_to(x + 25 * s, y - 50 * s); c.line_to(x + 50 * s, y - 110 * s); c.stroke()
    for i in range(5):
        for j in range(4):
            c.arc(x - 28 * s + i * 7 * s, y - 38 * s + j * 8 * s, 1.8 * s, 0, 2 * PI); c.fill()
    lit = 0.4 + 0.6 * talk * (0.6 + 0.4 * math.sin(t * 25))
    glow(c, x + 18 * s, y - 32 * s, 30 * s, GOLD, 0.45 * lit)
    c.set_source_rgba(*GOLD, 0.9); c.rectangle(x + 8 * s, y - 38 * s, 22 * s, 10 * s); c.fill()
    c.set_source_rgb(0.9, 0.2, 0.2); c.rectangle(x + 10 * s + 18 * s * (0.5 + 0.5 * math.sin(t * 0.3)), y - 38 * s, 1.5 * s, 10 * s); c.fill()

def raft_side(c, x, wy, s, t, tilt=0.0, bob=1.0):
    by = wy + math.sin(t * 1.6) * 3 * bob
    c.save(); c.translate(x, by); c.rotate(tilt + math.sin(t * 1.1) * 0.02 * bob)
    c.set_source_rgb(0.18, 0.13, 0.11); c.rectangle(-110 * s, -14 * s, 220 * s, 16 * s); c.fill()
    c.set_source_rgba(0, 0, 0, 0.5); c.set_line_width(2)
    for k in (-37, 37):
        c.move_to(k * s, -14 * s); c.line_to(k * s, 2 * s); c.stroke()
    c.set_source_rgb(0.2, 0.22, 0.32)
    for k in (-80, 80):
        c.save(); c.translate(k * s, 8 * s); c.scale(1, 0.6); c.arc(0, 0, 22 * s, 0, 2 * PI); c.restore(); c.fill()
    c.restore()
    return by - 14 * s

def raft_td(c, x, y, s, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(-55 * s + 6, -40 * s + 6, 110 * s, 80 * s); c.fill()
    for k in range(3):
        c.set_source_rgb(0.22 + 0.02 * k, 0.16, 0.13); c.rectangle(-55 * s, -40 * s + k * 27 * s, 110 * s, 25 * s); c.fill()
        c.set_source_rgba(0, 0, 0, 0.4); c.rectangle(-30 * s, -36 * s + k * 27 * s, 4 * s, 4 * s); c.fill()
    c.set_source_rgb(0.22, 0.25, 0.36)
    for (bx, by) in ((-50, -36), (50, -36), (-50, 36), (50, 36)):
        c.arc(bx * s, by * s, 9 * s, 0, 2 * PI); c.fill()
    c.restore()

def clock_tower(c, x, base, s, t, mood="night", strike=0.0, hour=12.0):
    m = MOODS[mood]; col = mixc(m["bld"], (0, 0, 0), 0.2)
    top = base - 520 * s
    c.set_source_rgb(*col)
    c.rectangle(x - 70 * s, top + 120 * s, 140 * s, 420 * s + 600); c.fill()
    c.move_to(x - 85 * s, top + 125 * s); c.line_to(x, top - 40 * s); c.line_to(x + 85 * s, top + 125 * s); c.close_path(); c.fill()
    c.set_line_width(4 * s); c.move_to(x, top - 40 * s); c.line_to(x, top - 90 * s); c.stroke()
    cy = top + 200 * s
    glow(c, x, cy, 150 * s + 90 * strike * s, GOLD, 0.25 + 0.4 * strike)
    c.set_source_rgb(0.95, 0.8, 0.45); c.arc(x, cy, 52 * s, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.1, 0.08, 0.1); c.set_line_width(4 * s); c.arc(x, cy, 52 * s, 0, 2 * PI); c.stroke()
    for k in range(12):
        a = k * PI / 6
        c.move_to(x + math.sin(a) * 44 * s, cy - math.cos(a) * 44 * s); c.line_to(x + math.sin(a) * 50 * s, cy - math.cos(a) * 50 * s); c.stroke()
    ha = (hour % 12) / 12 * 2 * PI; ma = (hour % 1) * 2 * PI
    c.set_line_width(6 * s); c.move_to(x, cy); c.line_to(x + math.sin(ha) * 26 * s, cy - math.cos(ha) * 26 * s); c.stroke()
    c.set_line_width(4 * s); c.move_to(x, cy); c.line_to(x + math.sin(ma) * 40 * s, cy - math.cos(ma) * 40 * s); c.stroke()
    # belfry arch
    c.set_source_rgba(1, 0.75, 0.4, 0.15 + 0.6 * strike)
    c.rectangle(x - 26 * s, top + 140 * s - 120 * s + 120 * s, 52 * s, 0); c.fill()
    by = top + 60 * s
    c.set_source_rgb(0.02, 0.02, 0.03); c.arc(x, by + 10 * s, 26 * s, PI, 2 * PI); c.rectangle(x - 26 * s, by + 10 * s, 52 * s, 40 * s); c.fill()
    sw = math.sin(t * 9) * 0.35 * strike
    c.save(); c.translate(x, by - 8 * s); c.rotate(sw)
    c.set_source_rgb(0.85, 0.65, 0.3)
    c.move_to(-16 * s, 34 * s); c.curve_to(-14 * s, 0, 14 * s, 0, 16 * s, 34 * s); c.close_path(); c.fill()
    c.restore()
    return cy

# ---------------- top-down city ----------------
CITY_W, CITY_H = 4200, 3000
YOU_BLD = (520, 2300, 260, 200)      # x, y, w, h of your roof (top-down)
SPIRE_TD = (3300, 820)
def _gen_city(seed=21):
    rng = random.Random(seed); roofs = []
    for bx in range(0, CITY_W, 360):
        for by in range(0, CITY_H, 320):
            x = bx + 50; y = by + 50; bw = 260; bh = 220
            if rng.random() < 0.12: continue
            if rng.random() < 0.5:
                roofs.append((x, y, bw, bh, rng.randint(2, 9)))
            else:
                sp = rng.uniform(0.35, 0.65)
                if rng.random() < 0.5:
                    roofs.append((x, y, bw * sp - 8, bh, rng.randint(2, 9))); roofs.append((x + bw * sp + 8, y, bw * (1 - sp) - 8, bh, rng.randint(2, 9)))
                else:
                    roofs.append((x, y, bw, bh * sp - 8, rng.randint(2, 9))); roofs.append((x, y + bh * sp + 8, bw, bh * (1 - sp) - 8, rng.randint(2, 9)))
    roofs = [r for r in roofs if not (abs(r[0] + r[2] / 2 - YOU_BLD[0] - YOU_BLD[2] / 2) < 200 and abs(r[1] + r[3] / 2 - YOU_BLD[1] - YOU_BLD[3] / 2) < 180)]
    roofs = [r for r in roofs if math.hypot(r[0] + r[2] / 2 - SPIRE_TD[0], r[1] + r[3] / 2 - SPIRE_TD[1]) > 230]
    roofs.append((YOU_BLD[0], YOU_BLD[1], YOU_BLD[2], YOU_BLD[3], 6))
    props = []
    for (x, y, w, h, fl) in roofs:
        if w > 90 and h > 80:
            props.append((x + rng.uniform(10, w - 50), y + rng.uniform(10, h - 50), rng.uniform(20, 40), rng.uniform(20, 40)))
    return roofs, props
ROOFS, ROOF_PROPS = _gen_city()

def city_td(c, t, view, wl=3.5, mood="night", lights=(), eyes=(), eye_k=1.0, spire_beam=True, beam_ang=None, sub=0.0, eye_s=9):
    """Top-down flooded city. view = (x0,y0,x1,y1) visible world rect. wl = water floor. lights = [(x,y,r,col,a)]
    eyes = [(x,y)]; sub dims roofs that are close to the waterline."""
    x0, y0, x1, y1 = view
    m = MOODS[mood]
    top, deep = m["water"]
    c.set_source_rgb(*mixc(top, deep, 0.5)); c.rectangle(x0 - 50, y0 - 50, x1 - x0 + 100, y1 - y0 + 100); c.fill()
    rng = random.Random(4)
    c.set_line_width(1.5)
    gx0 = int(x0 // 90) * 90
    gy0 = int(y0 // 70) * 70
    for gx in range(gx0, int(x1) + 90, 90):
        for gy in range(gy0, int(y1) + 70, 70):
            h = (gx * 73856093 ^ gy * 19349663) & 0xffff
            ox = (h % 60); oy = (h // 60) % 40
            sh = math.sin(t * 0.8 + h) * 6
            c.set_source_rgba(0.55, 0.55, 0.85, 0.06)
            c.move_to(gx + ox + sh, gy + oy); c.line_to(gx + ox + sh + 30 + h % 25, gy + oy); c.stroke()
    for (lx, ly, lr, col, a) in lights:
        glow(c, lx, ly, lr, col, a)
    for (rx, ry, rw, rh, fl) in ROOFS:
        if rx > x1 or ry > y1 or rx + rw < x0 or ry + rh < y0: continue
        above = fl - wl
        if above <= 0: continue
        sd = 10 + above * 4
        c.set_source_rgba(0, 0, 0.02, 0.5); c.rectangle(rx + sd, ry + sd, rw, rh); c.fill()
    for (lx, ly, lr, col, a) in lights:
        glow(c, lx, ly, lr * 0.6, col, a * 0.5)
    for i, (ex, ey) in enumerate(eyes):
        if not (x0 - 40 < ex < x1 + 40 and y0 - 40 < ey < y1 + 40): continue
        a = eye_k
        for (lx, ly, lr, col, la) in lights:
            dd = math.hypot(ex - lx, ey - ly)
            if dd < lr * 0.8: a *= clamp(dd / (lr * 0.8) * 1.4 - 0.4)
        under_eyes(c, ex, ey, eye_s, t, a, i, 0.5)
    for (rx, ry, rw, rh, fl) in ROOFS:
        if rx > x1 or ry > y1 or rx + rw < x0 or ry + rh < y0: continue
        above = fl - wl
        if above <= 0: continue
        k = clamp(0.25 + fl * 0.035)
        base = mixc(m["bld"], (0.35, 0.33, 0.45), k)
        if above < 1.05: base = mixc(base, top, 0.35)
        c.set_source_rgb(*base); c.rectangle(rx, ry, rw, rh); c.fill()
        c.set_source_rgba(1, 1, 1, 0.07); c.set_line_width(5); c.rectangle(rx + 3, ry + 3, rw - 6, rh - 6); c.stroke()
    for (px, py, pw, ph) in ROOF_PROPS:
        if px > x1 or py > y1 or px + pw < x0 or py + ph < y0: continue
        c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(px + 5, py + 5, pw, ph); c.fill()
        c.set_source_rgba(*m["bld"], 1); c.rectangle(px, py, pw, ph); c.fill()
    sx, sy = SPIRE_TD
    if x0 - 400 < sx < x1 + 400 and y0 - 400 < sy < y1 + 400:
        c.set_source_rgba(0, 0, 0, 0.5); c.arc(sx + 40, sy + 40, 90, 0, 2 * PI); c.fill()
        c.set_source_rgb(0.3, 0.28, 0.38); c.arc(sx, sy, 90, 0, 2 * PI); c.fill()
        c.set_source_rgb(0.42, 0.4, 0.5); c.arc(sx, sy, 50, 0, 2 * PI); c.fill()
        if spire_beam:
            a = beam_ang if beam_ang is not None else t * 0.4
            c.save(); c.translate(sx, sy); c.rotate(a)
            g = cairo.LinearGradient(0, 0, 1800, 0)
            g.add_color_stop_rgba(0, *GOLD, 0.45); g.add_color_stop_rgba(1, *GOLD, 0)
            c.set_source(g); c.move_to(0, 0); c.line_to(1800, -260); c.line_to(1800, 260); c.close_path(); c.fill()
            c.restore()
            glow(c, sx, sy, 90, GOLD, 0.9)

# ---------------- text & HUD ----------------
def text(c, s, x, y, size, col=(1, 1, 1), a=1.0, bold=True, center=True, spacing=0, shadow=True, font=FONT):
    if a <= 0: return
    c.select_font_face(font, 0, 1 if bold else 0); c.set_font_size(size)
    if spacing == 0:
        ext = c.text_extents(s); xx = x - ext.x_advance / 2 if center else x
        if shadow:
            c.set_source_rgba(0, 0, 0, 0.8 * a); c.move_to(xx + size * 0.07, y + size * 0.07); c.show_text(s)
        c.set_source_rgba(*col, a); c.move_to(xx, y); c.show_text(s)
        return
    tw = sum(c.text_extents(ch).x_advance + spacing for ch in s) - spacing
    xx = x - tw / 2 if center else x
    for (ox, oy, cc, aa) in (((2, 2, (0, 0, 0), 0.8 * a),) if shadow else ()) + ((0, 0, col, a),):
        cx = xx + ox
        for ch in s:
            c.move_to(cx, y + oy); c.set_source_rgba(*cc, aa); c.show_text(ch)
            cx += c.text_extents(ch).x_advance + spacing

def text_w(c, s, size, bold=True):
    c.select_font_face(FONT, 0, 1 if bold else 0); c.set_font_size(size)
    return c.text_extents(s).x_advance

def counter(c, x, y, val, size=40, col=GOLD, a=1.0):
    glow(c, x, y - size * 0.35, size * 1.6, col, 0.25 * a)
    text(c, str(val), x, y, size, col, a)

def hud(c, t, water=None, flares=None, clock=None, a=1.0, flare_pulse=0.0, tide=None, depth=None):
    """Top-right HUD. water: floor number shown red; flares: count in gold; clock: string; tide: string like '+4.2 M';
    depth: string like '1.4 M' (Season 5 depth gauge, teal)."""
    if a <= 0: return
    x = W - 40; y = 52
    if depth is not None:
        c.set_source_rgba(0, 0, 0, 0.45 * a); c.rectangle(x - 220, y - 34, 220, 46); c.fill()
        text(c, "DEPTH", x - 205, y - 4, 15, (0.85, 0.85, 0.95), a, center=False, spacing=3, shadow=False)
        text(c, depth, x - 112, y + 2, 25, (0.35, 0.92, 0.9), a, center=False, shadow=False)
        y += 54
    if tide is not None:
        c.set_source_rgba(0, 0, 0, 0.45 * a); c.rectangle(x - 220, y - 34, 220, 46); c.fill()
        text(c, "TIDE", x - 205, y - 4, 15, (0.85, 0.85, 0.95), a, center=False, spacing=3, shadow=False)
        text(c, tide, x - 130, y + 2, 25, (0.45, 0.8, 1.0), a, center=False, shadow=False)
        y += 54
    if water is not None:
        c.set_source_rgba(0, 0, 0, 0.45 * a); c.rectangle(x - 220, y - 34, 220, 46); c.fill()
        text(c, "WATER", x - 205, y - 4, 15, (0.85, 0.85, 0.95), a, center=False, spacing=3, shadow=False)
        text(c, f"FLOOR {water}", x - 112, y + 2, 25, RED, a, center=False, shadow=False)
        y += 54
    if flares is not None:
        c.set_source_rgba(0, 0, 0, 0.45 * a); c.rectangle(x - 220, y - 34, 220, 46); c.fill()
        glow(c, x - 60, y - 10, 60, GOLD, (0.15 + 0.5 * flare_pulse) * a)
        text(c, "FLARES", x - 205, y - 4, 15, (0.85, 0.85, 0.95), a, center=False, spacing=3, shadow=False)
        text(c, str(flares), x - 60, y + 4, 30, GOLD, a, shadow=False)
        for k in range(3):
            on = k < flares
            c.set_source_rgba(*(FLARE if on else (0.3, 0.3, 0.35)), a * (1 if on else 0.6))
            c.rectangle(x - 34 + k * 10, y - 24, 6, 26); c.fill()
        y += 54
    if clock is not None:
        text(c, clock, x - 110, y + 4, 26, (1, 0.25, 0.22), a, shadow=True)

def plate(c, t, d, small, big, kind="rule", a_max=1.0):
    """Full-screen title plate: kind 'rule' (gold label + big white), 'time' (white small caps)."""
    a = fade(t, 0, d, 0.35, 0.35) * a_max
    if a <= 0: return
    c.set_source_rgba(0, 0, 0, 0.62 * a); c.rectangle(0, H / 2 - 95, W, 190); c.fill()
    c.set_source_rgba(*GOLD, 0.9 * a); c.rectangle(W / 2 - 140 * ease(t / 0.6), H / 2 - 95, 280 * ease(t / 0.6), 3); c.fill()
    c.rectangle(W / 2 - 140 * ease(t / 0.6), H / 2 + 92, 280 * ease(t / 0.6), 3); c.fill()
    if kind == "rule":
        text(c, small, W / 2, H / 2 - 30, 22, GOLD, a, spacing=6)
        text(c, big, W / 2, H / 2 + 38, 50, WHITE, a)
    else:
        text(c, big, W / 2, H / 2 + 16, 46, WHITE, a, spacing=4)
        if small: text(c, small, W / 2, H / 2 - 42, 18, GOLD, a, spacing=5)

def caption(c, lines, a=1.0, who=None):
    if a <= 0 or not lines: return
    y0 = H - 78 - (len(lines) - 1) * 40
    if who:
        text(c, who, W / 2, y0 - 34, 16, GOLD, a, spacing=4)
    for i, ln in enumerate(lines):
        w = text_w(c, ln, 31)
        c.set_source_rgba(0, 0, 0, 0.42 * a); c.rectangle(W / 2 - w / 2 - 14, y0 + i * 40 - 30, w + 28, 40); c.fill()
        text(c, ln, W / 2, y0 + i * 40, 31, WHITE, a, shadow=True)

def wrap(s, n=38):
    words = s.split(); lines = []; cur = ""
    for w_ in words:
        if len(cur) + len(w_) + 1 > n and cur: lines.append(cur); cur = w_
        else: cur = (cur + " " + w_).strip()
    if cur: lines.append(cur)
    return lines

# ---------------- close-ups ----------------
def face_close(c, t, x=640, y=420, r=190, look=(1, 0), light="fire", rimcol=GOLD, eyes="white", blink_at=(), fear=0.0, dog=False, wet=0.0):
    """Big head close-up of a stickman. light: fire / flare / gold / moon / red."""
    lc = {"fire": ORANGE, "flare": FLARE, "gold": GOLD, "moon": (0.7, 0.7, 1.0), "red": RED}[light]
    glow(c, x + look[0] * 260, y - 60, 520, lc, 0.18)
    c.set_source_rgb(*INK); c.rectangle(x - 60, y + r * 0.85, 120, H); c.fill()
    c.move_to(x - 330, H + 10); c.curve_to(x - 300, y + r * 1.05, x + 300, y + r * 1.05, x + 330, H + 10); c.fill()
    c.save(); c.translate(-look[0] * 7, -6); c.set_source_rgba(*rimcol, 0.95); c.arc(x, y, r + 4, 0, 2 * PI); c.fill(); c.restore()
    c.set_source_rgb(*INK); c.arc(x, y, r, 0, 2 * PI); c.fill()
    c.set_source_rgba(0.25, 0.2, 0.15, 0.9); c.set_line_width(14)
    c.move_to(x - 120, y + r * 0.9); c.line_to(x - 60, H); c.stroke()
    bl = any(abs(t - b) < 0.09 for b in blink_at)
    ex = [x - 55 + look[0] * 45, x + 55 + look[0] * 45]; ey = y - 15 + look[1] * 25
    for e in ex:
        if eyes == "red":
            glow(c, e, ey, 60, RED, 0.6); c.set_source_rgb(1, 0.4, 0.35)
        else:
            c.set_source_rgb(1, 1, 1)
        rr = 17 * (1 + 0.35 * fear)
        c.save(); c.translate(e, ey); c.scale(1, 0.08 if bl else 1); c.arc(0, 0, rr, 0, 2 * PI); c.restore(); c.fill()
    if wet > 0:
        for k in range(3):
            yy = y - r * 0.4 + ((t * 40 + k * 70) % (r * 1.2))
            c.set_source_rgba(0.8, 0.85, 1, 0.5 * wet); c.arc(x + r * 0.5 - k * 30, yy, 3, 0, 2 * PI); c.fill()

def dog_close(c, t, x=640, y=430, s=1.0, mode="calm", look=1):
    """Big dog head in profile facing look (1 right)."""
    c.save(); c.translate(x, y); c.scale(look * s, s)
    rim = (0.82, 0.76, 0.68)
    low = 18 if mode == "growl" else 0
    for col, g in ((rim, 6), (INK, 0)):
        c.set_source_rgb(*col)
        c.move_to(-260, 400); c.curve_to(-200, 120, -120, 40, -60, 20 + low); c.line_to(40, 140); c.line_to(80, 400); c.close_path(); c.fill()
        c.arc(-30, -40 + low, 120 + g, 0, 2 * PI); c.fill()
        c.set_line_width(110 + g * 2); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-10, 0 + low); c.line_to(160, 30 + low); c.stroke()
        c.move_to(-110, -110 + low); c.line_to(-200 - g, 80 + low); c.line_to(-60, -60 + low); c.close_path(); c.fill()
    c.set_source_rgb(0.02, 0.02, 0.02); c.arc(205, 15 + low, 22, 0, 2 * PI); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(30, -55 + low, 14, 0, 2 * PI); c.fill()
    if mode == "growl":
        c.set_source_rgb(0.95, 0.95, 0.9)
        for k in range(5):
            c.move_to(80 + k * 22, 62 + low); c.line_to(90 + k * 22, 82 + low); c.line_to(100 + k * 22, 62 + low); c.close_path(); c.fill()
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(4)
        for k in range(3):
            c.move_to(60 + k * 30, -45 + low); c.line_to(80 + k * 30, -32 + low); c.stroke()
    c.restore()

def hand_close(c, t, n_flares=3, lit=False, strike=0.0, x=640, y=470, s=1.0):
    """Close-up of a hand holding road flares (red sticks)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(n_flares):
        a = -0.25 + k * 0.25
        c.save(); c.rotate(a)
        c.set_source_rgb(0.72, 0.1, 0.09); c.rectangle(-18, -260, 36, 280); c.fill()
        c.set_source_rgb(0.9, 0.85, 0.75); c.rectangle(-18, -236, 36, 46); c.fill()
        c.set_source_rgb(0.3, 0.05, 0.05); c.rectangle(-19, -270, 38, 18); c.fill()
        if lit and k == n_flares - 1:
            flare_fx(c, 0, -275, 22, t, 3, 1.0)
        c.restore()
    c.set_source_rgb(*INK); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(70); c.move_to(-60, 120); c.line_to(-10, -10); c.stroke()
    c.set_line_width(120); c.move_to(-180, 400); c.line_to(-60, 120); c.stroke()
    c.set_source_rgba(*GOLD, 0.9); c.set_line_width(6); c.move_to(-212, 380); c.line_to(-95, 110); c.line_to(-48, -20); c.stroke()
    c.restore()

# ---------------- title / end cards ----------------
def title_card(c, t, d, series="THE WATERLINE", ep="EPISODE 1", name="ONE FLOOR A NIGHT"):
    c.set_source_rgb(0.01, 0.01, 0.03); c.paint()
    wy = lerp(H + 20, H * 0.62, eout(t / (d * 0.6)))
    water(c, t, wy, "night", refl=((W / 2, GOLD, 0.6, 160),), seed=9)
    a = fade(t, 0.2, d, 0.5, 0.4)
    glow(c, W / 2, H * 0.42, 420, GOLD, 0.12 * a)
    text(c, series, W / 2, H * 0.43, 86, WHITE, a, spacing=10)
    c.set_source_rgba(*GOLD, a); c.rectangle(W / 2 - 260 * ease(t / 1.2), H * 0.47, 520 * ease(t / 1.2), 3); c.fill()
    text(c, ep, W / 2, H * 0.53, 18, GOLD, a * seg(t, 0.8, 1.4), spacing=6)
    text(c, name, W / 2, H * 0.585, 30, (0.92, 0.92, 1), a * seg(t, 1.0, 1.6), spacing=4)
