# Episode 2 — "Round 14: Fifty Lanterns". Shot list built on render.py + full.py helpers.
import cairo, math, random, subprocess, os, sys, json
from multiprocessing import Pool
import render as R
from render import (W, H, FPS, GOLD, RED, INK, PI, clamp, ease, lerp, seg, fade, P, STAND, CROUCH, SIT, KNEEL,
                    ARMSUP, WHISTLE, walk, run, mix, fig, td, glow, flame, brazier, vignette, vgrad, skyline,
                    purple_sky, arches, red_hall, text, counter, spotlight)
import full as F
from full import cam, flash, black, impact, grey_fig, bighead, smoke, desat, wrap, BULL, ALLY, CROWDRIM, GREY, SIDE

OUT = "/home/claude/vid/ep02"
os.makedirs(OUT, exist_ok=True)
FOGC = (1.0, 0.8, 0.42)
LAMP = (1.0, 0.75, 0.35)
PIPRIM = (1.0, 0.86, 0.55)
WARD = dict(rim=RED, eyes="red", rimw=0.6)

HOLD = P(a1=(1.3, 0.3), a2=(-0.1, 0.2))
RAISE = P(a1=(2.9, 0.1), a2=(2.7, 0.2))
HUG = P(lean=0.1, a1=(1.6, 1.2), a2=(1.4, 1.3))
POINT = P(a1=(1.6, 0.0), a2=(-0.1, 0.2))
SHIELD = P(lean=0.1, a1=(2.0, 0.2), a2=(1.9, 0.3), l1=(0.35, 0.2), l2=(-0.35, 0.2))

def arm(p, a1=None, a2=None):
    q = dict(p)
    if a1: q["a1"] = a1
    if a2: q["a2"] = a2
    return q

def hand(x, gy, s, face=1, raised=False):
    return (x + 0.07 * s * face, gy - 1.05 * s) if raised else (x + 0.36 * s * face, gy - 0.645 * s)

def camc(c, z, fx, fy, shake=0.0, t=0.0):
    """camera that never shows past the frame edge (z >= 1, focus clamped)"""
    z = max(1.0, z); hw, hh = W / (2 * z), H / (2 * z)
    if shake: z = max(z, 1.03)
    cam(c, z, clamp(fx, hw, W - hw), clamp(fy, hh, H - hh), shake=shake, t=t)

def mmss(v):
    v = max(0, int(v)); return f"{v // 60}:{v % 60:02d}"

# ---------- props ----------
def lantern(c, x, y, s=30, lit=1.0, t=0.0, seed=0, gr=None, ga=0.35):
    """y = top of handle"""
    if lit > 0: glow(c, x, y + s * 0.75, gr or s * 3.4, LAMP, ga * lit)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(0.07, 0.06, 0.09); c.set_line_width(max(1.5, s * 0.07))
    c.arc(x, y + s * 0.2, s * 0.2, PI, 2 * PI); c.stroke()
    if lit > 0: c.set_source_rgba(1, 0.85, 0.5, 0.3 + 0.5 * lit)
    else: c.set_source_rgb(0.16, 0.15, 0.2)
    c.rectangle(x - s * 0.27, y + s * 0.3, s * 0.54, s * 0.85); c.fill()
    if lit > 0.05: flame(c, x, y + s * 1.0, s * 0.17 * lit, t, seed)
    c.set_source_rgb(0.07, 0.06, 0.09)
    c.move_to(x - s * 0.34, y + s * 0.32); c.line_to(x + s * 0.34, y + s * 0.32); c.line_to(x + s * 0.2, y + s * 0.18)
    c.line_to(x - s * 0.2, y + s * 0.18); c.close_path(); c.fill()
    c.rectangle(x - s * 0.34, y + s * 1.12, s * 0.68, s * 0.12); c.fill()
    c.set_line_width(max(1, s * 0.05))
    for dx in (-0.27, 0, 0.27): c.move_to(x + dx * s, y + s * 0.3); c.line_to(x + dx * s, y + s * 1.14); c.stroke()

def lens(c, x, y, r=34, a=1.0, t=0.0, pole=True, gy=540, look=0.0, pulse=0.0):
    if pole:
        c.set_source_rgb(0.06, 0.05, 0.08); c.rectangle(x - 6, y, 12, gy - y); c.fill()
    glow(c, x, y, r * 5, GOLD, 0.45 * a * (1 + 0.3 * pulse * math.sin(t * 9)))
    c.set_source_rgb(0.1, 0.09, 0.12); c.arc(x, y, r + 6, 0, 2 * PI); c.fill()
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, 2, x, y, r)
    g.add_color_stop_rgba(0, 1, 0.97, 0.8, a); g.add_color_stop_rgba(1, 1, 0.72, 0.2, a)
    c.set_source(g); c.arc(x, y, r, 0, 2 * PI); c.fill()
    c.set_source_rgba(0.35, 0.2, 0.05, 0.8 * a); c.arc(x + look * r * 0.35, y, r * 0.32, 0, 2 * PI); c.fill()

def waves(c, x, y, t, t0, dirn=1, col=(1, 0.92, 0.7), n=3, a=0.6, span=0.6):
    """sound arcs from a whistle"""
    if t < t0: return
    c.set_line_width(3)
    for k in range(n):
        r = (t - t0) * 160 - k * 40
        if r <= 0: continue
        c.set_source_rgba(*col, max(0, a - r / 500))
        c.new_path(); c.arc(x, y, r, -span if dirn > 0 else PI - span, span if dirn > 0 else PI + span); c.stroke()

# ---------- fog (the tide) ----------
FR = random.Random(21)
FOGB = []
for gx in range(-120, W + 360, 95):
    for gy_ in range(-60, H + 120, 85):
        FOGB.append((gx + FR.uniform(-30, 30), gy_ + FR.uniform(-25, 25), FR.uniform(0.7, 1.3), FR.uniform(0, 6)))

def fog(c, t, front, axis="x", y0=-100, y1=H + 100, holes=(), a=0.85, dense=1.0, edge=150):
    """golden fog. axis x: fills x < front. axis y: fills y > front. holes: (x, y, r) punched by lantern light"""
    c.push_group()
    for (bx, by, k, ph) in FOGB:
        x = bx + 35 * math.sin(t * 0.6 + ph); y = by + 18 * math.cos(t * 0.5 + ph)
        if not (y0 - 80 < y < y1 + 80): continue
        d = (front - x) if axis == "x" else (y - front)
        if d < -60: continue
        glow(c, x, y, 125 * k, FOGC, 0.32 * dense * clamp((d + 60) / edge))
    if holes:
        c.set_operator(cairo.OPERATOR_DEST_OUT)
        for (hx, hy, hr) in holes:
            g = cairo.RadialGradient(hx, hy, hr * 0.6, hx, hy, hr)
            g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0)
            c.set_source(g); c.arc(hx, hy, hr, 0, 2 * PI); c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
        for (hx, hy, hr) in holes:  # bright bubble edge
            if hr < 40: continue
            c.set_source_rgba(1, 0.85, 0.5, 0.35 * a); c.set_line_width(2.5); c.arc(hx, hy, hr * 0.8, 0, 2 * PI); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a)

# ---------- side-view hill ----------
SR_ = random.Random(8)
STONES = []
x = -500
while x < 3400:
    STONES.append((x, SR_.uniform(40, 70), SR_.uniform(110, 210), SR_.uniform(-0.08, 0.08))); x += SR_.uniform(260, 420)

def stone(c, x, gy, w, h, tilt=0.0, col=(0.1, 0.09, 0.14)):
    c.save(); c.translate(x, gy); c.rotate(tilt)
    c.set_source_rgb(*col)
    c.move_to(-w / 2, 0); c.line_to(-w / 2 + 4, -h); c.line_to(w / 2 - 6, -h - 8); c.line_to(w / 2, 0); c.close_path(); c.fill()
    c.set_source_rgba(1, 0.75, 0.4, 0.12); c.rectangle(-w / 2 + 4, -h, 4, h); c.fill()
    c.restore()

def hill_bg(c, t, gy=540, off=0.0, stones=True, lensk=0.0, lx=250, ly=120, look=0.0, mist=0.0, braz=True):
    purple_sky(c, t, gy)
    c.set_source_rgb(0.16, 0.14, 0.22)  # hill crest
    c.move_to(0, gy - 30); c.curve_to(400, gy - 60, 900, gy - 40, W, gy - 70); c.line_to(W, gy); c.line_to(0, gy); c.fill()
    if lensk > 0: lens(c, lx, ly, 30, lensk, t, gy=gy - 30, look=look)
    if stones:
        for (sx, w, h, tl) in STONES:
            xx = sx - off * 0.7
            if -100 < xx < W + 100: stone(c, xx, gy - 20, w * 0.6, h * 0.55, tl, (0.13, 0.11, 0.18))
    c.set_source_rgb(0.1, 0.09, 0.13); c.rectangle(0, gy, W, H - gy); c.fill()
    c.set_source_rgba(1, 0.55, 0.25, 0.18); c.rectangle(0, gy, W, 3); c.fill()
    if braz:
        for bx in (-200, 1500, 3200):
            xx = bx - off
            if -100 < xx < W + 100: brazier(c, xx, gy, 120, t, int(bx))
    if mist > 0: glow(c, W / 2, gy, 900, FOGC, 0.12 * mist)

def fg_stones(c, off, gy, k=1.25):
    for (sx, w, h, tl) in STONES[::2]:
        xx = sx * 1.3 - off * k
        if -150 < xx < W + 150: stone(c, xx, gy + 60, w * 1.4, h * 1.3, tl, (0.04, 0.035, 0.06))

def wide_slope(c, t, fogy=None, holes=(), lensk=1.0, crowd=True):
    """wide: ring on the hilltop, slope down to the camera, fog climbing from the bottom"""
    vgrad(c, [(0, (0.1, 0.07, 0.2)), (0.7, (0.27, 0.19, 0.4)), (1, (0.33, 0.26, 0.44))])
    skyline(c, 330, 600, (0.18, 0.14, 0.27), light=True)
    c.set_source_rgb(0.12, 0.1, 0.17)
    c.move_to(-50, H); c.curve_to(200, 420, 420, 300, 640, 300); c.curve_to(860, 300, 1080, 420, W + 50, H); c.close_path(); c.fill()
    c.set_source_rgba(0.2, 0.17, 0.28, 0.8); c.save(); c.translate(640, 300); c.scale(1, 0.16)
    c.set_line_width(14); c.arc(0, 0, 230, 0, 2 * PI); c.stroke(); c.restore()
    for i in range(4):
        brazier(c, 430 + i * 140, 300 + (8 if i in (0, 3) else -6), 40, t, i)
    if crowd:
        rr = random.Random(4)
        for i in range(40):
            fig(c, 440 + rr.uniform(0, 400), 300 + rr.uniform(-12, 14), 26, P(lean=0.04 * math.sin(t + i)), face=rr.choice([-1, 1]),
                rim=CROWDRIM, rimw=0.4, eyes=None)
    if lensk: lens(c, 640, 120, 22, lensk, t, gy=290)
    if fogy is not None: fog(c, t, fogy, "y", holes=holes, a=0.9)

# ---------- top-down hill ring ----------
HCX, HCY, HR = 640, 370, 300
PED = [(HCX + 0.9 * HR * math.cos(2 * PI * i / 50 + 0.05), HCY + 0.9 * HR * math.sin(2 * PI * i / 50 + 0.05)) for i in range(50)]

def hill_td(c, t, ped_lit=0, dark=0.0):
    c.set_source_rgb(0.05, 0.06, 0.07); c.paint()
    c.set_source_rgba(0.12, 0.14, 0.14, 0.7); c.set_line_width(1.5)
    for k in range(1, 9):
        c.arc(HCX + 10 * math.sin(k), HCY + 8 * math.cos(k), HR + 30 + k * 55, 0, 2 * PI); c.stroke()
    k = 1 - 0.5 * dark
    g = cairo.RadialGradient(HCX, HCY, 40, HCX, HCY, HR)
    g.add_color_stop_rgb(0, 0.27 * k, 0.27 * k, 0.33 * k); g.add_color_stop_rgb(1, 0.16 * k, 0.16 * k, 0.22 * k)
    c.set_source(g); c.arc(HCX, HCY, HR, 0, 2 * PI); c.fill()
    c.set_source_rgba(0.08, 0.07, 0.12, 0.55); c.set_line_width(1)
    for i in range(1, 5): c.arc(HCX, HCY, HR * i / 5, 0, 2 * PI); c.stroke()
    c.set_source_rgb(0.12, 0.11, 0.16); c.rectangle(HCX - 16, HCY - 16, 32, 32); c.fill()  # centre stone
    c.set_source_rgb(0.1, 0.09, 0.14); c.set_line_width(24); c.arc(HCX, HCY, HR + 12, 0, 2 * PI); c.stroke()
    for i, (px, py) in enumerate(PED):
        c.set_source_rgb(0.32 * k, 0.32 * k, 0.38 * k); c.rectangle(px - 5, py - 5, 10, 10); c.fill()
        if i < ped_lit:
            glow(c, px, py, 24, LAMP, 0.55); c.set_source_rgb(1, 0.88, 0.5); c.arc(px, py, 3.2, 0, 2 * PI); c.fill()
    for j, a in enumerate((PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4)):
        bx, by = HCX + (HR + 14) * math.cos(a), HCY + (HR + 14) * math.sin(a)
        glow(c, bx, by, 70, (1, 0.45, 0.1), 0.35)
        c.set_source_rgb(1, 0.55 + 0.15 * math.sin(t * 9 + j), 0.15); c.arc(bx, by, 7, 0, 2 * PI); c.fill()

# people model: 0 Ash, 1 Rook, 2 Mara, 3 Bull, 4 Pip, 5.. strangers
PR = random.Random(14)
PEOPLE = []
for i in range(100):
    while True:
        rr = HR * 0.72 * math.sqrt(PR.random()); a = PR.random() * 2 * PI
        x, y = HCX + rr * math.cos(a), HCY + rr * math.sin(a)
        if all(math.hypot(x - q["sx"], y - q["sy"]) > 15 for q in PEOPLE): break
    PEOPLE.append(dict(sx=x, sy=y, ang=PR.uniform(0, 2 * PI), ph=PR.uniform(0, 6), dl=PR.uniform(0, 0.9),
                       hold=None, partner=None, fall=9, lit_until=9))
# Pip starts on the far side, heroes together near the south
PEOPLE[4]["sx"], PEOPLE[4]["sy"] = HCX + 150, HCY - 140
for i, (dx, dy) in enumerate([(-20, 120), (0, 132), (22, 118), (-6, 104)]):
    PEOPLE[i]["sx"], PEOPLE[i]["sy"] = HCX + dx, HCY + dy
free = set(range(50))
def take(i, j=None):
    if j is None: j = min(free, key=lambda k: math.hypot(PED[k][0] - PEOPLE[i]["sx"], PED[k][1] - PEOPLE[i]["sy"]))
    free.discard(j); PEOPLE[i]["hold"] = j
take(2); take(1)
order = sorted(range(5, 100), key=lambda i: PR.random())
holders = [1, 2]
for i in order:
    if not free: break
    take(i); holders.append(i)
KID = min((h for h in holders if h > 4), key=lambda h: math.hypot(PEOPLE[h]["sx"] - PEOPLE[3]["sx"], PEOPLE[h]["sy"] - PEOPLE[3]["sy"]))
TALL = min((h for h in holders if h > 4 and h != KID), key=lambda h: math.hypot(PEOPLE[h]["sx"] - PEOPLE[4]["sx"], PEOPLE[h]["sy"] - PEOPLE[4]["sy"]))
PEOPLE[0]["partner"], PEOPLE[3]["partner"], PEOPLE[4]["partner"] = 1, KID, TALL
lone = [i for i in range(5, 100) if PEOPLE[i]["hold"] is None]
taken = {1, KID, TALL}
for i in lone[:10]:
    h = min((h for h in holders if h not in taken), key=lambda h: math.hypot(PEOPLE[h]["sx"] - PEOPLE[i]["sx"], PEOPLE[h]["sy"] - PEOPLE[i]["sy"]))
    taken.add(h); PEOPLE[i]["partner"] = h
for i in lone[10:]: PEOPLE[i]["fall"] = 1           # 37 converted by tide 1
alive2 = [i for i in range(5, 100) if PEOPLE[i]["fall"] == 9 and i not in (KID, TALL)]
PR.shuffle(alive2)
for i in alive2[:22]: PEOPLE[i]["fall"] = 2          # 22 lose their light to Wardens
for i in alive2[22:33]: PEOPLE[i]["fall"] = 3        # 11 more at tide 2
lit_h = [2, KID, TALL] + [h for h in holders if PEOPLE[h]["fall"] == 9 and h not in (1, 2, KID, TALL)]  # Rook's light dies in scene 5
for h in holders: PEOPLE[h]["lit_until"] = 2 if h not in lit_h[:12] else 9  # 12 lanterns survive scene 5
for h in lit_h[10:12]: PEOPLE[h]["lit_until"] = 3                            # 10 survive tide 2
assert sum(p["fall"] > 1 for p in PEOPLE) == 63 and sum(p["fall"] > 2 for p in PEOPLE) == 41 and sum(p["fall"] > 3 for p in PEOPLE) == 30

def post(i):
    p = PEOPLE[i]
    if p["hold"] is not None:
        px, py = PED[p["hold"]]; return (HCX + (px - HCX) * 0.8, HCY + (py - HCY) * 0.8)
    if p["partner"] is not None:
        hx, hy = post(p["partner"]); a = p["ph"]; return (hx + 11 * math.cos(a), hy + 11 * math.sin(a))
    return (p["sx"], p["sy"])

POST = [post(i) for i in range(100)]
RIMS = {0: GOLD, 1: ALLY, 2: ALLY, 3: ALLY, 4: PIPRIM}

def td_people(c, t, phase, scram=1.0, conv=None, gather=0.0, free_k=None, wander=1.0, lamp=None):
    """phase: how many conversions already happened (0..3). conv(i, x, y) -> seconds since converting (or None).
    gather: 0..1 pull of the living toward the centre. free_k(i, x, y) -> 0..1 un-conversion"""
    holes = []
    for i, p in enumerate(PEOPLE):
        k = seg(scram, p["dl"] * 0.4, p["dl"] * 0.4 + 0.6)
        x = lerp(p["sx"], POST[i][0], k) + wander * 3 * math.sin(t * 1.3 + p["ph"])
        y = lerp(p["sy"], POST[i][1], k) + wander * 3 * math.cos(t * 1.1 + p["ph"])
        moving = 0 < k < 1
        warden = p["fall"] <= phase
        d = conv(i, x, y) if conv and p["fall"] == phase + 1 else None
        if d is not None and d > 0: warden = True
        fk = free_k(i, x, y) if (free_k and warden) else 0
        if gather and (not warden or fk > 0):
            g = gather if not warden else gather * fk
            ang = math.atan2(y - HCY, x - HCX); rr = 14 + (i * 7.3) % 70
            x, y = lerp(x, HCX + rr * math.cos(ang), g), lerp(y, HCY + rr * math.sin(ang), g)
        big = 1.6 if i == 3 else (0.7 if i == 4 else 1.0)
        if warden and fk < 0.5:
            td(c, x, y, 5.5, p["ang"], 0, rim=RED, red=True, big=big)
        else:
            td(c, x, y, 5.5 if i else 6.2, p["ang"] + (t * 4 if moving else 0), t * 12 + p["ph"] if moving else 0,
               rim=RIMS.get(i, CROWDRIM), big=big)
        litnow = p["hold"] is not None and k > 0.95 and p["lit_until"] > (lamp(i) if lamp else phase) and not warden
        if litnow and gather < 0.5:
            glow(c, x + 6, y, 26, LAMP, 0.55); c.set_source_rgb(1, 0.9, 0.55); c.arc(x + 6, y, 3, 0, 2 * PI); c.fill()
            holes.append((x + 6, y, 30))
        elif p["hold"] is not None and k <= 0.95 and phase == 0:
            c.set_source_rgb(1, 0.9, 0.55); c.arc(x + 5, y, 2.5, 0, 2 * PI); c.fill()
    return holes

def td_hud(c, n, timer=None, lanterns=None):
    counter(c, 640, 62, n, 38)
    if timer is not None: counter(c, 1150, 62, mmss(timer), 34, (1, 0.2, 0.2))
    if lanterns is not None:
        lantern(c, 120, 26, 26, 1.0, 0); text(c, f"x{lanterns}", 175, 62, 26, GOLD)

# ---------- shared side-view helpers ----------
def heroes_walk(c, t, x0, gy, sp=60, s=1.0, ph=6, rook_lamp=False, mara_lamp=False):
    """Ash, Rook, Mara, Bull walking right in a line"""
    xs = [x0, x0 - 90 * s, x0 - 170 * s, x0 - 300 * s]
    for k, x in enumerate(xs):
        xx = x + sp * t
        if k == 0: fig(c, xx, gy, 150 * s, walk(t * ph, 0.35), rim=GOLD, whistle=True)
        if k == 1: fig(c, xx, gy, 100 * s, walk(t * ph * 1.3 + 1, 0.4), rim=ALLY, glasses=True, rimw=0.7)
        if k == 2: fig(c, xx, gy, 150 * s, walk(t * ph + 2, 0.35), rim=ALLY, ponytail=True, rimw=0.7)
        if k == 3: fig(c, xx, gy, 220 * s, walk(t * ph * 0.8 + 3, 0.3), **BULL)

def warden_fig(c, x, gy, s, pose=None, face=1, t=0.0, a=1.0):
    fig(c, x, gy, s, pose or P(lean=0.03 * math.sin(t)), face=face, alpha=a, **WARD)

def ash(c, x, gy, s=150, pose=STAND, face=1, ring=0.0, **k):
    eyes = (1, 1 - 0.85 * ring, 1 - 0.85 * ring) if ring > 0 else "white"
    return fig(c, x, gy, s, pose, face=face, rim=GOLD, whistle=True, eyes=eyes, **k)

def pip(c, x, gy, s=85, pose=STAND, face=1, **k):
    return fig(c, x, gy, s, pose, face=face, rim=PIPRIM, whistle=True, rimw=0.8, **k)

def rook(c, x, gy, s=100, pose=STAND, face=1, **k): return fig(c, x, gy, s, pose, face=face, rim=ALLY, glasses=True, rimw=0.7, **k)
def mara(c, x, gy, s=150, pose=STAND, face=1, **k): return fig(c, x, gy, s, pose, face=face, rim=ALLY, ponytail=True, rimw=0.7, **k)
def bull(c, x, gy, s=220, pose=STAND, face=1, **k): return fig(c, x, gy, s, pose, face=face, **BULL, **k)

def held_lantern(c, x, gy, s, face, t, lit=1.0, raised=False, ls=None, seed=0):
    hx, hy = hand(x, gy, s, face, raised); lantern(c, hx, hy, ls or s * 0.22, lit, t, seed)
    return (hx, hy + (ls or s * 0.22) * 0.75)

def stranger_line(c, t, gy, xs, s=120, red=(), mode="mill", off=0.0):
    for k, x in enumerate(xs):
        p = SIDE[k % len(SIDE)]
        pose = P(lean=0.03 * math.sin(t + p["ph"])) if mode == "mill" else run(t * 11 + p["ph"])
        if k in red: warden_fig(c, x - off, gy, p["s"] * s / 120, face=p["face"], t=t + k)
        else: fig(c, x - off + (8 * math.sin(t * 0.7 + p["ph"]) if mode == "mill" else 0), gy, p["s"] * s / 120, pose,
                  face=p["face"] if mode == "mill" else 1, rim=CROWDRIM, rimw=0.6, eyes=None)

# ================= SCENE 1 — the hill =================
def sh1_1(c, t):
    c.save(); camc(c, lerp(1.0, 1.25, ease(t / 6)), 900, 330)
    vgrad(c, [(0, (0.08, 0.06, 0.16)), (1, (0.3, 0.22, 0.38))])
    c.set_source_rgb(0.1, 0.08, 0.15)
    c.move_to(0, 520); c.curve_to(400, 460, 700, 520, 900, 380); c.curve_to(1000, 330, 1100, 360, W, 420)
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    fx, fy = 980, 360
    g = cairo.LinearGradient(0, 0, 0, fy); g.add_color_stop_rgba(0, *GOLD, 0.0); g.add_color_stop_rgba(1, *GOLD, 0.35 + 0.05 * math.sin(t * 3))
    c.set_source(g); c.move_to(fx - 3, 0); c.line_to(fx + 3, 0); c.line_to(fx + 14, fy); c.line_to(fx - 14, fy); c.close_path(); c.fill()
    glow(c, fx, fy, 30, GOLD, 0.7)
    for k in range(4):
        x = 520 + 22 * t - k * 24
        fig(c, x, 488 - (x - 520) * 0.18, [24, 17, 24, 34][k], walk(t * 6 + k, 0.35), rim=GOLD if k == 0 else ALLY, rimw=0.5,
            eyes=None, wmul=2.1 if k == 3 else 1)
    c.restore(); vignette(c, 0.7)

def sh1_2(c, t):
    off = t * 70
    c.save(); camc(c, 1.05, 640 + t * 4, 360)
    hill_bg(c, t, 560, off, braz=False)
    heroes_walk(c, t, 720 - 70 * t, 560, sp=70)
    fg_stones(c, off, 560)
    c.restore(); vignette(c, 0.7)

def sh1_3(c, t):
    hill_bg(c, t, 600, 0, braz=False)
    c.save(); camc(c, lerp(1.8, 2.1, t / 6), 640, 430)
    spotlight(c, 640, 600, 0, 30, 110, 0.12 + 0.03 * math.sin(t * 2))
    ash(c, 640, 600, 190, P(lean=-0.15 + 0.04 * math.sin(t), a1=(0.5, 0.9), a2=(-0.1, 0.3)))
    c.restore(); vignette(c, 0.7)

def sh1_4(c, t):
    # climbing the slope: tilted ground
    c.save(); camc(c, 1.1, 640, 360 - t * 6)
    purple_sky(c, t, 700)
    c.set_source_rgb(0.12, 0.1, 0.17); c.move_to(-50, 720); c.line_to(1330, 330); c.line_to(1330, 760); c.line_to(-50, 760); c.fill()
    for i, sx in enumerate((300, 650, 1000)): stone(c, sx, 720 - (sx + 50) * 0.282, 40, 120, -0.1, (0.13, 0.11, 0.18))
    c.set_source_rgba(1, 0.8, 0.4, 0.25 + 0.1 * math.sin(t * 2)); c.rectangle(1150, 300, 180, 80); c.fill()
    glow(c, 1240, 330, 220, GOLD, 0.35)
    x = 380 + 55 * t; ash(c, x, 720 - (x + 50) * 0.282, 150, walk(t * 5, 0.4, 0.25))
    for k, (dx, s) in enumerate([(-110, 100), (-210, 150), (-360, 220)]):
        x = 380 + 55 * t + dx; gy = 720 - (x + 50) * 0.282
        pose = walk(t * 5 + k + 1, 0.4, 0.25)
        [rook, mara, bull][k](c, x, gy, s, pose)
    c.restore(); vignette(c, 0.7)

def sh1_5(c, t):
    c.save(); camc(c, lerp(2.2, 1.15, ease(t / 7)), HCX, lerp(470, HCY, ease(t / 7)))
    hill_td(c, t, 0)
    for i, p in enumerate(PEOPLE):
        if i < 4:
            k = seg(t, 0.5 + i * 0.2, 4 + i * 0.2)
            x = p["sx"]; y = lerp(HCY + HR + 60 + i * 12, p["sy"], k)
            td(c, x, y, 6.2 if i == 0 else 5.5, -PI / 2, t * 12, rim=RIMS[i], big=1.6 if i == 3 else 1)
        else:
            td(c, p["sx"] + 2 * math.sin(t + p["ph"]), p["sy"], 5.5 if i != 4 else 4, p["ang"] + 0.3 * math.sin(t + p["ph"]), 0,
               rim=CROWDRIM, big=0.7 if i == 4 else 1)
    k = seg(t, 4.6, 6.4)
    if k > 0:
        c.set_source_rgba(*GOLD, 0.9); c.set_line_width(5); c.new_path()
        c.arc(HCX, HCY, HR + 12, PI / 2, PI / 2 + 2 * PI * k); c.stroke()
        glow(c, HCX + (HR + 12) * math.cos(PI / 2 + 2 * PI * k), HCY + (HR + 12) * math.sin(PI / 2 + 2 * PI * k), 40, GOLD, 0.8)
    c.restore(); vignette(c, 0.8)

def sh1_6(c, t):
    black(c)
    c.save(); camc(c, lerp(1.0, 1.15, t / 7), W / 2, 400)
    n = 96 + min(4, int(t / 0.7))
    counter(c, W / 2, 470, n, 240 if n < 100 else 260 + 10 * math.sin(t * 6))
    c.restore(); vignette(c, 0.6)

# ================= SCENE 2 — the rules =================
def sh2_1(c, t):
    c.save(); camc(c, lerp(1.0, 1.12, t / 8), HCX, HCY)
    hill_td(c, t, ped_lit=int(seg(t, 0.4, 6.5) * 50))
    for i, p in enumerate(PEOPLE):
        td(c, p["sx"], p["sy"], 5.5, p["ang"] + 0.5 * math.sin(t * 0.7 + p["ph"]), 0, rim=RIMS.get(i, CROWDRIM),
           big=1.6 if i == 3 else (0.7 if i == 4 else 1))
    td_hud(c, 100)
    c.restore(); vignette(c, 0.8)

def sh2_2(c, t):
    hill_bg(c, t, 600, t * 10, braz=True)
    c.save(); camc(c, lerp(1.0, 1.6, ease(t / 8)), 640, 260)
    lens(c, 640, 150, 50, 1.0, t, gy=600, look=0.4 * math.sin(t * 0.8), pulse=1)
    for sx in (520, 760):
        c.set_source_rgb(0.1, 0.1, 0.12); c.rectangle(sx - 18, 230, 36, 44); c.fill()
        glow(c, sx, 252, 50, (1, 0.5, 0.15), 0.4 + 0.3 * math.sin(t * 12))
    c.restore()
    stranger_line(c, t, 600, [100, 220, 330, 950, 1060, 1180], 120)
    vignette(c, 0.7)

def sh2_3(c, t):
    hill_bg(c, t, 560, 200, braz=False)
    c.save(); camc(c, lerp(2.6, 3.2, t / 9), lerp(600, 680, t / 9), 420)
    c.set_source_rgb(0.2, 0.19, 0.25); c.rectangle(610, 450, 60, 110); c.fill()
    c.set_source_rgb(0.28, 0.27, 0.33); c.rectangle(600, 440, 80, 14); c.fill()
    lantern(c, 640, 372, 60, 1.0, t, 3)
    c.set_source_rgb(0.4, 0.38, 0.42); c.rectangle(618, 436, 44, 8); c.fill()  # clamp
    c.restore(); vignette(c, 0.75)

def sh2_4(c, t):
    c.save(); camc(c, lerp(1.0, 1.1, t / 8), 640, 360)
    wide_slope(c, t, fogy=lerp(780, 560, ease(t / 8)))
    c.restore(); vignette(c, 0.7)

def sh2_5(c, t):
    hill_bg(c, t, 600, 400 + t * 8)
    stranger_line(c, t, 600, [80, 190, 300, 420, 860, 980, 1100, 1210], 125)
    c.save(); camc(c, lerp(1.0, 1.1, t / 7), 640, 300)
    counter(c, W / 2, 200, mmss(180 - t), 92, (1, 0.2, 0.2))
    c.restore(); vignette(c, 0.7)

def sh2_6(c, t):
    off = t * 90
    hill_bg(c, t, 560, off + 600)
    xs = [x for x in range(-100, 2200, 105)]
    stranger_line(c, t, 560, xs, 115, off=off)
    px = 1500 - off
    pip(c, px, 560, 70, P(lean=0.05 * math.sin(t)), face=-1, alpha=0.9, eyes=None)
    if 4.0 < t < 8: glow(c, px - 4, 560 - 0.62 * 70, 14, GOLD, 0.8 * fade(t, 4.0, 8, 0.3, 0.5))
    fg_stones(c, off + 300, 560)
    vignette(c, 0.75)

def rook_counting(c, t, gy=560, lamp=False):
    fing = 0.5 + 0.5 * math.sin(t * 5)
    rook(c, 430, gy, 100, P(lean=0.05, a1=(1.5 + 0.4 * fing, 0.6), a2=(1.2, 0.4)), face=1)

def sh2_7(c, t):
    hill_bg(c, t, 560, 900, braz=False)
    c.save(); camc(c, lerp(1.25, 1.4, t / 6), 600, 400)
    rook_counting(c, t)
    ash(c, 560, 560, 150, P(lean=-0.05, a1=(0.3, 0.3), a2=(-0.2, 0.3)), face=-1)
    mara(c, 700, 560, 150, P(lean=0.15 + 0.05 * math.sin(t * 3), a1=(0.4, 0.3)), face=1 if t < 3 else -1)
    bull(c, 860, 560, 220, P(lean=0.02, a1=(0.5, 1.4), a2=(0.4, 1.5)), face=-1)
    c.restore(); vignette(c, 0.7)

def sh2_8(c, t):
    if t < 2.5:
        hill_bg(c, t, 560, 200, braz=False)
        c.save(); camc(c, 3.0, 640, 420, shake=2 if t > 1.6 else 0, t=t)
        c.set_source_rgb(0.2, 0.19, 0.25); c.rectangle(610, 450, 60, 110); c.fill()
        c.set_source_rgb(0.28, 0.27, 0.33); c.rectangle(600, 440, 80, 14); c.fill()
        lantern(c, 640, 372, 60, 1.0, t, 3)
        o = seg(t, 1.5, 1.8) * 40
        c.set_source_rgb(0.4, 0.38, 0.42); c.rectangle(618 - o, 436, 22, 8); c.fill(); c.rectangle(640 + o, 436, 22, 8); c.fill()
        c.restore()
    else:
        tt = t - 2.5
        c.save(); camc(c, lerp(1.6, 1.15, ease(tt / 3.5)), HCX, HCY, shake=3, t=t)
        hill_td(c, t, 50); td_people(c, t, 0, scram=tt / 6)
        c.restore()
    impact(c, t, [1.6]); vignette(c, 0.8)

# ================= SCENE 3 — the scramble =================
def sh3_1(c, t):
    c.save(); camc(c, 1.12, HCX, HCY, shake=2, t=t)
    hill_td(c, t, 0); td_people(c, t, 0, scram=0.6 + t / 8 * 1.2)
    c.restore()
    td_hud(c, 100, 180 - 3 - t, 50); vignette(c, 0.8)

def sh3_2(c, t):
    off = t * 260
    hill_bg(c, t, 560, off)
    stranger_line(c, t, 560, [300, 520, 700, 1000, 1250], 120, mode="run", off=-t * 200 + 300)
    k = seg(t, 3.8, 4.4)
    mx = lerp(200, 640, seg(t, 0, 3.8))
    # pedestal slides in with the world
    px = 640 + (4.1 - t) * 260
    c.set_source_rgb(0.2, 0.19, 0.25); c.rectangle(px - 15, 500, 30, 60); c.fill()
    if t < 4.1: lantern(c, px, 460, 34, 1, t, 2)
    pose = run(t * 13) if t < 3.8 else mix(P(lean=0.5, a1=(1.5, 0.1), a2=(-0.5, 0.3), l1=(0.7, 0.4), l2=(-0.5, 0.3)), HOLD, seg(t, 4.4, 5.5))
    mara(c, mx, 560, 150, pose)
    if t >= 4.1: held_lantern(c, mx, 560, 150, 1, t, 1)
    fg_stones(c, off, 560)
    vignette(c, 0.7)

def sh3_3(c, t):
    hill_bg(c, t, 560, 1200 + t * 20)
    c.save(); camc(c, lerp(1.3, 1.5, t / 7), 620, 420, shake=3 * (1 - seg(t, 1, 2)), t=t)
    fall = seg(t, 0.6, 1.0)
    rx = 560
    stranger_line(c, t, 560, [lerp(400, 900, seg(t, 0.3, 1.5))], 130, mode="run")
    pose = mix(STAND, P(lean=0, a1=(2.9, 0.3), a2=(2.4, 0.3), l1=(1.5, 0.2), l2=(1.3, 0.3)), fall)
    up = seg(t, 3.4, 5.0)
    if up > 0: pose = mix(pose, RAISE, up)
    rook(c, rx, 560 - 6 * fall * (1 - up), 100, pose, rot=-PI / 2 * 0.9 * fall * (1 - up))
    if up < 0.5:
        lantern(c, rx - 90 * fall + 10, 540 - 30 * fall, 24, 1, t, 1)
    else:
        held_lantern(c, rx, 560, 100, 1, t, 1, raised=True, ls=24)
    c.restore(); impact(c, t, [0.8]); vignette(c, 0.7)

def sh3_4(c, t):
    hill_bg(c, t, 560, 1600)
    c.save(); camc(c, lerp(1.2, 1.45, t / 8), 640, 400)
    give = seg(t, 4.0, 5.6)
    kx = 760
    fig(c, kx, 560, 75, P(lean=0.1, a1=(1.5 + 0.2 * math.sin(t * 9) * (1 - give), 0.6), a2=(1.0, 0.8)), face=-1, rim=CROWDRIM, rimw=0.6)
    bpose = mix(HOLD, P(lean=0.25, a1=(1.2, 0.5), a2=(0.3, 0.3)), give)
    bull(c, 600, 560, 220, bpose)
    if give < 0.9:
        bx, by = hand(600, 560, 220, 1); lantern(c, lerp(bx, kx + 20, give), lerp(by, 560 - 0.645 * 75, give), 34, 1, t, 2)
    else:
        lantern(c, kx - 26, 560 - 0.645 * 75, 34, 1, t, 2)
    c.restore(); vignette(c, 0.7)

def sh3_5(c, t):
    c.save(); camc(c, lerp(1.0, 1.08, t / 9), 640, 380, shake=1.5 * seg(t, 3, 9), t=t)
    holes = [(440 + i * 50, 300, 28) for i in range(9)]
    wide_slope(c, t, fogy=lerp(560, 270, ease(t / 9)), holes=holes)
    for (hx, hy, _) in holes: glow(c, hx, hy, 18, LAMP, 0.6)
    c.restore()
    counter(c, 1150, 62, mmss(max(0, 12 - t * 1.4)), 34, (1, 0.2, 0.2))
    vignette(c, 0.7)

def sh3_6(c, t):
    hill_bg(c, t, 560, 2000, mist=seg(t, 0, 3))
    c.save(); camc(c, lerp(1.3, 1.5, t / 10), 640, 400)
    back = seg(t, 0.5, 2.5)
    ax = lerp(820, 690, back)
    rook(c, 590, 560, 100, HOLD, face=1)
    ash(c, ax, 560, 150, mix(P(lean=0.1), P(lean=-0.1, a1=(0.4, 0.4), a2=(-0.3, 0.4)), back), face=1 if t < 0.8 else -1)
    lx, ly = held_lantern(c, 590, 560, 100, 1, t, 1, ls=24)
    stranger_line(c, t, 560, [1050, 1180], 120, red=(0, 1) if t > 7 else ())
    c.restore()
    front = lerp(-200, W + 300, seg(t, 3.5, 9.5))
    fog(c, t, front, "x", y0=150, y1=700, holes=[(ln, 420, 190) for ln in [640]], a=0.85)
    vignette(c, 0.7)

def tide_conv(front_fn):
    def conv(i, x, y):
        f = front_fn()
        return (f - x - 30) / 120.0
    return conv

def sh3_7(c, t):
    front = lerp(-250, W + 250, seg(t, 0.3, 8.5))
    c.save(); camc(c, lerp(1.05, 1.2, t / 10), HCX, HCY)
    hill_td(c, t, 0)
    holes = td_people(c, t, 0, conv=lambda i, x, y: (front - x - 30) / 120.0, wander=0.4)
    fog(c, t, front, "x", holes=holes, a=0.8)
    dead = sum(1 for i, p in enumerate(PEOPLE) if p["fall"] == 1 and front > POST[i][0] + 30)
    c.restore()
    td_hud(c, 100 - dead); vignette(c, 0.8)

def sh3_8(c, t):
    hill_bg(c, t, 700, 2400, stones=False, braz=False, mist=1)
    c.save(); camc(c, lerp(1.0, 1.15, t / 6), 640, 360)
    ring = seg(t, 0.5, 3.5)
    bighead(c, 640, 330, 170, rim=CROWDRIM if ring < 0.9 else RED, ring=ring if ring < 0.9 else 0, red=ring >= 0.9)
    c.restore()
    fog(c, t, W + 300, "x", a=0.4 * (1 - seg(t, 3.5, 6)))
    vignette(c, 0.75)

def sh3_9(c, t):
    black(c)
    c.save(); camc(c, lerp(1.0, 1.1, t / 4), W / 2, 400)
    n = int(lerp(100, 63, seg(t, 0.2, 2.6)))
    counter(c, W / 2, 470, n, 240)
    c.restore(); vignette(c, 0.6)

# ================= SCENE 4 — two in one light =================
def sh4_1(c, t):
    off = 2600 + t * 40
    hill_bg(c, t, 560, off, mist=0.5)
    xs = [120, 260, 400, 560, 700, 860, 1000, 1140]
    stranger_line(c, t, 560, xs, 120, red=(0, 2, 3, 5, 7))
    for k in (1, 4, 6): held_lantern(c, xs[k] + 8 * math.sin(t * 0.7 + SIDE[k]["ph"]), 560, SIDE[k]["s"], SIDE[k]["face"], t, 1, seed=k)
    vignette(c, 0.75)

def dirt(c, t, k_draw, scene="two"):
    c.set_source_rgb(0.22, 0.2, 0.26); c.paint()
    rr = random.Random(5)
    for i in range(300):
        c.set_source_rgba(0.1, 0.09, 0.12, 0.3); c.arc(rr.uniform(0, W), rr.uniform(0, H), rr.uniform(1, 3), 0, 2 * PI); c.fill()
    c.set_source_rgba(0.08, 0.07, 0.1, 0.9); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if scene == "two":
        c.new_path(); c.arc(640, 330, 170, -PI / 2, -PI / 2 + 2 * PI * seg(k_draw, 0, 0.5)); c.stroke()
        if k_draw > 0.55: c.arc(640, 330, 18, 0, 2 * PI); c.fill()
        for j, dx in enumerate((-70, 70)):
            if k_draw > 0.7 + j * 0.1: c.arc(640 + dx, 330, 26, 0, 2 * PI); c.fill()
    else:  # many circles merging into one
        for j in range(10):
            a = j * 2 * PI / 10
            m = seg(k_draw, 0.5, 1.0)
            cx = 640 + lerp(230, 40, m) * math.cos(a); cy = 330 + lerp(200, 30, m) * math.sin(a)
            if k_draw > j * 0.04:
                c.new_path(); c.arc(cx, cy, 70, 0, 2 * PI); c.stroke()
        if k_draw > 0.8:
            c.new_path(); c.arc(640, 330, 250 * seg(k_draw, 0.8, 1.0), 0, 2 * PI); c.stroke()

def sh4_2(c, t):
    c.save(); camc(c, lerp(1.0, 1.15, t / 8), 640, 340)
    dirt(c, t, seg(t, 0.3, 6.5), "two")
    sx = 640 + 170 * math.cos(-PI / 2 + 2 * PI * seg(t, 0.3, 3.5)); sy = 330 + 170 * math.sin(-PI / 2 + 2 * PI * seg(t, 0.3, 3.5))
    c.set_source_rgb(0.3, 0.27, 0.22); c.set_line_width(8); c.move_to(sx, sy); c.line_to(sx + 90, sy - 160); c.stroke()
    c.restore(); vignette(c, 0.8)

def sh4_3(c, t):
    hill_bg(c, t, 560, 2700, mist=0.3)
    c.save(); camc(c, lerp(1.5, 1.8, t / 8), 520, 430)
    fing = 0.5 + 0.5 * math.sin(t * 4)
    rook(c, 430, 560, 100, P(lean=0.1, a1=(1.5 + 0.4 * fing, 0.6), a2=(1.3, 0.3)), face=1)
    lantern(c, 395, 520, 24, 1, t, 1)
    ash(c, 580, 560, 150, P(lean=0.12, a1=(0.6, 0.4), a2=(0.2, 0.3)), face=-1)
    c.restore(); vignette(c, 0.75)

def sh4_4(c, t):
    hill_bg(c, t, 560, 2750, mist=0.3)
    c.save(); camc(c, lerp(1.35, 1.25, t / 7), 600, 420)
    rook(c, 430, 560, 100, STAND, face=1); ash(c, 560, 560, 150, STAND, face=1)
    mx = lerp(1000, 760, seg(t, 0, 2.5))
    mara(c, mx, 560, 150, walk(t * 6, 0.35) if t < 2.5 else mix(HOLD, P(a1=(1.3, 0.3), a2=(1.8, 1.6)), seg(t, 3, 4)), face=-1)
    held_lantern(c, mx, 560, 150, -1, t, 1)
    c.restore(); vignette(c, 0.75)

def sh4_5(c, t):
    hill_bg(c, t, 560, 2800, mist=0.4)
    c.save(); camc(c, lerp(1.6, 2.2, seg(t, 3, 7)), 600, 400)
    turn = t > 3.5
    ash(c, 600, 560, 150, P(lean=0.05 if turn else 0, a1=(0.2, 0.2), a2=(-0.1, 0.2)), face=1 if turn else -1)
    c.restore()
    waves(c, W, 330, t, 0.3, dirn=-1, a=0.5); waves(c, W, 330, t, 1.6, dirn=-1, a=0.5)
    vignette(c, 0.75)

def sh4_6(c, t):
    off = 3000 + t * 120
    hill_bg(c, t, 560, off, mist=0.8)
    stranger_line(c, t, 560, [x for x in range(0, 2400, 150)], 110, red=(1, 3, 4, 8, 10, 13), off=t * 120)
    px = 1250 - t * 120 + 140 * seg(t, 3, 5)
    pip(c, px, 560, 70, walk(t * 7, 0.4) if 3 < t < 5 else STAND, face=1, alpha=0.8 * (1 - seg(t, 4.5, 5.5)), eyes=None)
    fog(c, t, W + 300, "x", y0=300, y1=700, a=0.35)
    vignette(c, 0.75)

def sh4_7(c, t):
    hill_bg(c, t, 560, 2800, mist=0.4)
    c.save(); camc(c, lerp(1.4, 1.6, t / 8), 640, 410)
    ash(c, 640, 560, 150, P(lean=0.15 * (1 - seg(t, 3, 4)), a1=(0.3, 0.2)), face=1 if t < 4.5 else -1)
    mara(c, 500, 560, 150, P(lean=0.1, a1=(1.6, 0.3), a2=(1.3, 0.4)), face=1)
    lantern(c, 470, 470, 32, 1, t, 2)
    c.restore(); vignette(c, 0.75)

def sh4_8(c, t):
    hill_bg(c, t, 600, 2900, stones=True, braz=False)
    c.save(); camc(c, lerp(1.3, 2.4, ease(t / 6)), lerp(600, 380, ease(t / 6)), 260)
    lens(c, 380, 220, 46, 1.0, t, gy=600, look=lerp(-1, 1, seg(t, 1, 4)), pulse=1)
    c.restore(); vignette(c, 0.75)

# ================= SCENE 5 — the lights go out =================
def sh5_1(c, t):
    hill_bg(c, t, 560, 3100, stones=False, braz=False)
    c.save(); camc(c, lerp(2.6, 3.0, t / 7), 640, 430)
    lit = 1.0 - 0.6 * seg(t, 2, 6) + 0.1 * math.sin(t * 17) * seg(t, 2, 6)
    lantern(c, 640, 380, 60, lit, t, 4)
    c.restore(); vignette(c, 0.75)

def sh5_2(c, t):
    c.save(); camc(c, lerp(1.05, 1.2, t / 8), HCX, HCY)
    hill_td(c, t, 0)
    ph = 1 if t < 5 else 2
    # lanterns blink out one by one (only visuals: holders whose light dies in phase 2)
    holes = td_people(c, t, 1, conv=lambda i, x, y: (t - 1.5 - (i % 17) * 0.3), wander=1,
                      lamp=lambda i: 2 if t > 1.5 + (i % 23) * 0.24 else 1)
    out = int(lerp(50, 12, seg(t, 1.5, 7.0)))
    c.restore()
    td_hud(c, 63, lanterns=out); vignette(c, 0.8)

def sh5_3(c, t):
    off = 3300 + t * 30
    hill_bg(c, t, 560, off, mist=0.4)
    wake = seg(t, 0.5, 2.5)
    for k, x in enumerate((200, 420, 980)):
        wx = x + (t - 2.5) * 50 * (1 if k < 2 else -1) if t > 2.5 else x
        warden_fig(c, wx, 560, 170, walk(t * 4 + k, 0.3) if t > 2.5 else P(lean=0.03), face=1 if k < 2 else -1, t=t, a=0.6 + 0.4 * wake)
    for k, x in enumerate((640, 760)):
        fig(c, x, 560, 120, HOLD, face=1 if k else -1, rim=CROWDRIM, rimw=0.6)
        held_lantern(c, x, 560, 120, 1 if k else -1, t, 1, seed=k)
    vignette(c, 0.75)

def sh5_4(c, t):
    hill_bg(c, t, 560, 3500)
    c.save(); camc(c, lerp(1.3, 1.45, t / 8), 640, 420)
    swat = seg(t, 1.5, 2.0)
    warden_fig(c, 780, 560, 175, mix(P(lean=0.1, a1=(2.2, 0.2)), P(lean=0.3, a1=(1.0, 0.1)), swat), face=-1, t=t)
    sx = 600
    turn = seg(t, 4.5, 6.5)
    eyes = (1, 1 - 0.85 * turn, 1 - 0.85 * turn) if turn < 0.95 else "red"
    fig(c, sx, 560, 120, mix(HOLD, P(lean=-0.1, a1=(0.4, 0.4)), swat), face=1, rim=CROWDRIM if turn < 0.95 else RED, rimw=0.6, eyes=eyes)
    if swat < 1:
        held_lantern(c, sx, 560, 120, 1, t, 1)
    else:
        k = seg(t, 2.0, 3.5); lx = lerp(sx + 43, 380, k); ly = 560 - 34 - abs(math.sin(k * 7)) * 30 * (1 - k)
        c.save(); c.translate(lx, ly + 18); c.rotate(k * 6); lantern(c, 0, -18, 26, max(0, 1 - seg(t, 2.5, 3.6)), t, 2); c.restore()
    c.restore(); impact(c, t, [1.8], 0.4); vignette(c, 0.75)

def sh5_5(c, t):
    hill_bg(c, t, 560, 3700)
    c.save(); camc(c, lerp(1.2, 1.3, t / 8), 640, 420, shake=2 * (seg(t, 2, 2.3) - seg(t, 2.6, 3)), t=t)
    for k, x in enumerate((420, 470, 520)):
        fig(c, x, 560, 95 + k * 10, P(lean=0.4, l1=(1.2, 2.0), l2=(0.9, 1.8), a1=(0.9, 0.9)), face=1, rim=CROWDRIM, rimw=0.6)
    lantern(c, 470, 500, 26, 1, t, 3)
    bull(c, 640, 560, 230, SHIELD, face=1)
    for k in range(2):
        wx = lerp(1100 + k * 150, 820 + k * 140, seg(t, 0, 2.2)) + (10 * math.sin(t * 5) if t > 2.2 else 0)
        warden_fig(c, wx, 560, 175, walk(t * 5 + k, 0.3) if t < 2.2 else P(lean=0.3, a1=(1.8, 0.2)), face=-1, t=t)
    c.restore(); vignette(c, 0.75)

def sh5_6(c, t):
    off = 4000 + t * 300
    hill_bg(c, t, 560, off)
    ash(c, 760, 560, 150, run(t * 12))
    rook(c, 620, 560, 100, arm(run(t * 14 + 1), a1=(1.3, 0.3)))
    lantern(c, 656, 495, 22, 0.25 + 0.1 * math.sin(t * 20), t, 1)
    for k in range(2): warden_fig(c, 200 - k * 160 + 30 * math.sin(t), 560, 175, walk(t * 9 + k, 0.45), t=t)
    fg_stones(c, off, 560, 1.4)
    vignette(c, 0.7)

def sh5_7(c, t):
    hill_bg(c, t, 560, 4600)
    c.save(); camc(c, lerp(1.2, 1.35, t / 8), 640, 400)
    stone(c, 700, 560, 110, 180, 0.0)
    k = seg(t, 0.2, 3.2)
    lx = lerp(360, 820, k); lit = max(0.08, 0.9 - k * 0.8)
    if t < 3.4:
        c.save(); c.translate(lx, 545); c.rotate(k * 9); lantern(c, 0, -18, 24, lit, t, 2); c.restore()
    jump = seg(t, 1.2, 3.4)
    mx = lerp(700, 830, jump); my = 560 - 180 * math.sin(PI * min(1, jump)) * (1 - seg(t, 3.0, 3.4)) - 180 * (1 - jump) * (t < 1.2)
    my = 380 if t < 1.2 else lerp(380, 560, seg(t, 1.8, 3.4))
    mpose = STAND if t < 1.2 else (P(lean=0.6, a1=(1.8, 0.2), l1=(1.3, 1.5), l2=(0.6, 0.6)) if t < 3.4 else mix(HOLD, P(a1=(1.3, 0.3), a2=(1.5, 1.0)), seg(t, 4.5, 5.5)))
    mara(c, mx, my, 150, mpose, face=1 if t < 3.4 else -1)
    if t > 3.4:
        hx, hy = hand(mx, my, 150, -1)
        lantern(c, hx, hy, 33, 1, t, 2)
        relit = seg(t, 5.0, 6.0)
        lantern(c, hx - 30, hy + 8, 24, lerp(0.08, 1, relit), t, 5)
        if 4.8 < t < 6.2: flame(c, hx - 15, hy + 26, 6, t, 1)
    c.restore(); vignette(c, 0.75)

def sh5_8(c, t):
    black(c)
    c.save(); camc(c, lerp(1.0, 1.1, t / 6), W / 2, 400)
    counter(c, W / 2, 470, int(lerp(63, 41, seg(t, 0.2, 2.6))), 240)
    c.restore(); vignette(c, 0.6)

# ================= SCENE 6 — the call =================
def misty(c, t, off, wardens=(), gy=560, mist=1.0):
    hill_bg(c, t, gy, off, mist=mist)
    for k, (x, s) in enumerate(wardens):
        warden_fig(c, x - off * 0.4 + 20 * math.sin(t * 0.4 + k), gy - 10, s, walk(t * 2 + k, 0.15), face=-1 if k % 2 else 1, t=t, a=0.45)
    fog(c, t, W + 400, "x", y0=250, y1=720, a=0.4 * mist, dense=0.8)

def sh6_1(c, t):
    misty(c, t, 5000 + t * 40, [(300, 130), (1100, 140)])
    c.save(); camc(c, lerp(1.2, 1.35, t / 7), 640, 420)
    ash(c, lerp(500, 760, t / 7), 560, 150, walk(t * 4, 0.3))
    c.restore(); vignette(c, 0.8)

def sh6_2(c, t):
    misty(c, t, 5300, [(200, 130)])
    c.save(); camc(c, lerp(1.6, 1.9, t / 8), 640, 400)
    ash(c, 640, 560, 150, mix(STAND, WHISTLE, seg(t, 0.8, 1.8)))
    c.restore()
    for k in (3.3, 4.6): waves(c, 760, 300, t, k, dirn=1, a=0.55)
    vignette(c, 0.8)

def sh6_3(c, t):
    off = 5400 + t * 60
    misty(c, t, off, [(200, 150), (520, 170), (900, 160), (1300, 150)], mist=1.0)
    vignette(c, 0.85)

def sh6_4(c, t):
    misty(c, t, 5600, [(1000, 140)])
    c.save(); camc(c, lerp(1.8, 1.5, t / 8), 640, 400)
    turn = t > 3.0
    ash(c, 640, 560, 150, P(lean=0.1 if turn else -0.05, a1=(0.3, 0.2)), face=-1 if turn else 1)
    c.restore()
    waves(c, 0, 320, t, 1.2, dirn=1, a=0.5); waves(c, 0, 320, t, 2.0, dirn=1, a=0.5, n=2)
    vignette(c, 0.8)

def sh6_5(c, t):
    off = 5800 - t * 280
    misty(c, t, off, [(300, 140), (900, 160)])
    ash(c, 560, 560, 150, run(t * 12), face=-1)
    fg_stones(c, off, 560, 1.4)
    vignette(c, 0.8)

def home_step(c, t):
    vgrad(c, [(0, (0.3, 0.3, 0.32)), (1, (0.45, 0.45, 0.47))])
    c.set_source_rgb(0.25, 0.25, 0.27); c.rectangle(0, 0, W, 430); c.fill()
    c.set_source_rgb(0.18, 0.18, 0.2); c.rectangle(860, 120, 200, 310); c.fill()
    c.set_source_rgb(0.55, 0.55, 0.57); c.rectangle(380, 430, 520, 40); c.fill(); c.rectangle(340, 470, 600, 40); c.fill()

def sh6_6(c, t):
    c.save(); camc(c, lerp(1.1, 1.3, t / 8), 640, 380)
    home_step(c, t)
    a_ = seg(t, 0.5, 1.2) - seg(t, 2.0, 2.6); b_ = seg(t, 3.0, 3.6) - seg(t, 4.6, 5.2)
    fig(c, 560, 470, 150, mix(SIT, arm(SIT, a1=(1.8, 2.6)), clamp(a_)), face=1, eyes=None, whistle=True, fill=(0.12, 0.12, 0.13))
    fig(c, 720, 470, 90, mix(SIT, arm(SIT, a1=(1.8, 2.6)), clamp(b_)), face=-1, eyes=None, whistle=True, fill=(0.12, 0.12, 0.13))
    waves(c, 600, 360, t, 1.0, 1, (0.9, 0.9, 0.9), 2, 0.4); waves(c, 690, 400, t, 3.6, -1, (0.9, 0.9, 0.9), 2, 0.4)
    c.restore()
    desat(c, 1.0); c.set_source_rgba(0.5, 0.5, 0.5, 0.15); c.paint()
    vignette(c, 0.9)

def sh6_7(c, t):
    misty(c, t, 6100, [])
    c.save(); camc(c, lerp(1.3, 1.6, t / 8), 680, 420)
    stone(c, 800, 560, 160, 250, 0.03, (0.08, 0.07, 0.11))
    ash(c, lerp(420, 640, seg(t, 0, 3.5)), 560, 150, walk(t * 4, 0.25) if t < 3.5 else mix(STAND, KNEEL, seg(t, 5, 6.5)))
    if t > 1.5: fig(c, 885, 560, 70, P(lean=-0.2 + 0.05 * math.sin(t * 6)), face=-1, eyes=None, alpha=0.9, rim=PIPRIM, rimw=0.3)
    c.restore(); vignette(c, 0.8)

# ================= SCENE 7 — Pip =================
def sh7_1(c, t):
    misty(c, t, 6100, [], mist=0.7)
    c.save(); camc(c, lerp(1.6, 1.9, t / 8), 720, 450)
    stone(c, 800, 560, 160, 250, 0.03, (0.08, 0.07, 0.11))
    ash(c, 640, 560, 150, KNEEL)
    px = lerp(880, 740, seg(t, 0.5, 3.5))
    fig(c, px, 560, 85, walk(t * 5, 0.3) if t < 3.5 else STAND, face=-1, rim=PIPRIM, whistle=True,
        rimw=lerp(0.2, 0.8, seg(t, 2, 5)), eyes="white")
    if 4 < t: glow(c, px - 5, 560 - 0.62 * 85, 12, GOLD, 0.6)
    c.restore(); vignette(c, 0.75)

def sh7_2(c, t):
    misty(c, t, 6150, [], mist=0.5)
    c.save(); camc(c, lerp(1.0, 1.1, t / 7), 640, 360)
    bighead(c, 430, 330, 150, rim=GOLD, look=0.4)
    bighead(c, 870, 380, 95, rim=PIPRIM, look=-0.4 + 0.1 * math.sin(t * 2))
    c.restore(); vignette(c, 0.75)

def sh7_3(c, t):
    misty(c, t, 6200, [], mist=0.5)
    c.save(); camc(c, lerp(1.6, 1.85, t / 8), 660, 440)
    k = seg(t, 0.5, 2.0)
    ash(c, 620, 560, 150, mix(KNEEL, arm(KNEEL, (1.5, 1.4), (1.3, 1.5)), k))
    pip(c, lerp(760, 700, k), 560, 85, mix(STAND, HUG, k), face=-1)
    c.restore(); vignette(c, 0.75)

def sh7_4(c, t):
    misty(c, t, 6300, [(1150, 140)], mist=0.4)
    c.save(); camc(c, lerp(1.25, 1.15, t / 8), 640, 400)
    ash(c, 480, 560, 150, KNEEL)
    pip(c, 580, 560, 85, mix(STAND, POINT, seg(t, 1, 2)), face=1)
    tx = 900
    fig(c, tx, 560, 190, arm(HOLD, a2=(0.6 + 0.2 * math.sin(t * 2), 0.6)), face=-1, rim=CROWDRIM, rimw=0.6, hmul=0.9)
    held_lantern(c, tx, 560, 190, -1, t, 1)
    c.restore(); vignette(c, 0.75)

def sh7_5(c, t):
    hill_bg(c, t, 560, 6400, lensk=1.0, lx=lerp(900, 980, t / 8), ly=120, look=-1)
    c.save(); camc(c, lerp(1.0, 1.15, t / 8), 640, 360)
    spotlight(c, 560, 560, 0, 20, 110, 0.18 + 0.06 * seg(t, 0, 4))
    ash(c, 520, 560, 150, KNEEL); pip(c, 610, 560, 85, STAND, face=-1)
    c.restore(); vignette(c, 0.75)

def sh7_6(c, t):
    vgrad(c, [(0, (0.08, 0.05, 0.12)), (1, (0.2, 0.12, 0.2))])
    c.save(); camc(c, lerp(1.0, 1.3, t / 7), 640, 360)
    glow(c, 640, 360, 500, GOLD, 0.25)
    lens(c, 640, 360, 210, 1.0, t, pole=False, look=0.3 * math.sin(t))
    ir = lerp(0.32, 0.18, seg(t, 2, 4))
    c.set_source_rgba(0.25, 0.12, 0.02, 0.9); c.arc(640, 360, 210 * ir, 0, 2 * PI); c.fill()
    c.restore(); vignette(c, 0.7)

def sh7_7(c, t):
    hill_bg(c, t, 560, 6500, lensk=1.0, lx=1000, ly=110, look=-1)
    c.save(); camc(c, lerp(1.5, 1.3, t / 8), 600, 400)
    up = seg(t, 0.5, 2.5)
    ash(c, 600, 560, 150, mix(KNEEL, P(lean=-0.15, a1=(0.4, 0.3), a2=(1.6, 0.2)), up), face=1)
    pip(c, lerp(660, 520, seg(t, 1.5, 3)), 560, 85, STAND, face=1)
    c.restore(); vignette(c, 0.75)

def sh7_8(c, t):
    hill_bg(c, t, 560, 6550)
    c.save(); camc(c, 1.15, 640, 400)
    ash(c, 760, 560, 150, STAND, face=-1); pip(c, 850, 560, 85, STAND, face=-1)
    k = seg(t, 0, 3)
    bull(c, lerp(-200, 330, k), 560, 220, run(t * 9) if t < 3 else STAND)
    mara(c, lerp(-60, 470, k), 560, 150, run(t * 12) if t < 3 else HOLD)
    if True: held_lantern(c, lerp(-60, 470, k), 560, 150, 1, t, 1)
    rook(c, lerp(-140, 570, k), 560, 100, run(t * 13) if t < 3 else P(lean=0.2, a1=(0.4, 0.3)))
    c.restore(); vignette(c, 0.75)

# ================= SCENE 8 — the plan =================
def huddle(c, t, gy=560, pipx=760):
    rook(c, 450, gy, 100, P(lean=0.1, a1=(1.5 + 0.3 * math.sin(t * 4), 0.6)))
    mara(c, 560, gy, 150, HOLD); held_lantern(c, 560, gy, 150, 1, t, 1)
    ash(c, 700, gy, 150, STAND, face=-1); pip(c, pipx, gy, 85, STAND, face=-1)
    bull(c, 880, gy, 220, HOLD, face=-1); held_lantern(c, 880, gy, 220, -1, t, 1, ls=34)

def sh8_1(c, t):
    hill_bg(c, t, 560, 6700, mist=0.3)
    c.save(); camc(c, lerp(1.0, 1.25, t / 7), 660, 400)
    huddle(c, t)
    c.restore(); vignette(c, 0.75)

def sh8_2(c, t):
    c.save(); camc(c, lerp(1.0, 1.12, t / 8), 640, 340)
    dirt(c, t, seg(t, 0.3, 7.0), "many")
    c.restore()
    counter(c, 200, 90, 12, 40); lantern(c, 120, 52, 26, 1, t)
    counter(c, 1080, 90, 41, 40)
    vignette(c, 0.8)

def sh8_3(c, t):
    hill_bg(c, t, 560, 6750)
    c.save(); camc(c, lerp(1.4, 1.55, t / 7), 560, 410)
    mara(c, 560, 560, 150, mix(HOLD, arm(HOLD, a2=(1.65, 0.0)), seg(t, 0.5, 1.2)), face=-1 if t < 3.5 else 1)
    held_lantern(c, 560, 560, 150, -1 if t < 3.5 else 1, t, 1)
    ash(c, 700, 560, 150, STAND, face=-1)
    c.restore(); vignette(c, 0.75)

def sh8_4(c, t):
    hill_bg(c, t, 560, 6800)
    c.save(); camc(c, lerp(1.25, 1.45, t / 8), 680, 420)
    huddle(c, t, pipx=780)
    if t > 3.5:
        c.restore(); c.save(); camc(c, lerp(1.25, 1.45, t / 8), 680, 420)
        pip(c, 780, 560, 85, mix(STAND, RAISE, seg(t, 3.5, 4.5)), face=-1)
    c.restore(); vignette(c, 0.75)

def sh8_5(c, t):
    hill_bg(c, t, 560, 6850)
    c.save(); camc(c, lerp(1.5, 1.7, t / 7), 760, 400)
    bull(c, 820, 560, 220, mix(STAND, P(lean=-0.1, a1=(1.6, 2.0), a2=(1.6, 2.0)), seg(t, 0.5, 1.5)), face=-1)
    mara(c, 620, 560, 150, mix(HOLD, P(lean=0.05, a1=(1.3, 0.3), a2=(0.2, 0.2)), seg(t, 3.5, 4.5)), face=1)
    held_lantern(c, 620, 560, 150, 1, t, 1)
    c.restore(); vignette(c, 0.75)

def sh8_6(c, t):
    c.save(); camc(c, lerp(1.0, 1.1, t / 8), 640, 380, shake=1.0, t=t)
    wide_slope(c, t, fogy=lerp(740, 480, ease(t / 8)))
    c.restore()
    counter(c, 1150, 62, mmss(40 - t), 40, (1, 0.2, 0.2)); vignette(c, 0.7)

def sh8_7(c, t):
    hill_bg(c, t, 560, 6900 + t * 20, mist=seg(t, 4, 10))
    c.save(); camc(c, lerp(1.15, 1.3, t / 10), 640, 400)
    k = seg(t, 3, 9)
    rook(c, lerp(450, 520, k), 560, 100, walk(t * 6, 0.3) if 3 < t < 9 else STAND)
    mara(c, lerp(560, 590, k), 560, 150, HOLD); held_lantern(c, lerp(560, 590, k), 560, 150, 1, t, 1)
    ash(c, lerp(700, 660, k), 560, 150, STAND, face=-1); pip(c, lerp(760, 720, k), 560, 85, STAND, face=-1)
    bull(c, lerp(880, 800, k), 560, 220, HOLD, face=-1); held_lantern(c, lerp(880, 800, k), 560, 220, -1, t, 1, ls=34)
    c.restore()
    fog(c, t, lerp(-300, 300, seg(t, 4, 10)), "x", a=0.6)
    vignette(c, 0.75)

# ================= SCENE 9 — the second tide =================
def sh9_1(c, t):
    c.save(); camc(c, lerp(1.05, 1.15, t / 6), 640, 380, shake=2.5, t=t)
    wide_slope(c, t, fogy=lerp(520, 120, ease(t / 6)), holes=[(560, 300, 40), (700, 300, 40)])
    for hx in (560, 700): glow(c, hx, 300, 30, LAMP, 0.7)
    c.restore(); vignette(c, 0.7)

def bubble_scene(c, t, ash_x, ash_ring=0.0, ash_pose=STAND, pip_x=600, bull_x=520, pull=0.0, r=170):
    hill_bg(c, t, 560, 7200, mist=1)
    bull(c, bull_x, 560, 220, arm(HOLD, a2=(lerp(0.2, 1.6, pull), lerp(0.2, 0.1, pull))), face=1)
    lx, ly = held_lantern(c, bull_x, 560, 220, 1, t, 1, ls=34)
    pip(c, pip_x, 560, 85, P(lean=-0.1, a1=(1.8, 2.6)) if pull == 0 and ash_ring > 0.3 else STAND, face=1)
    ash(c, ash_x, 560, 150, ash_pose, face=-1, ring=ash_ring)
    fog(c, t, W + 400, "x", y0=150, y1=720, holes=[(lx + 20, 470, r)], a=0.85)
    return lx

def sh9_2(c, t):
    c.save(); camc(c, lerp(1.2, 1.35, t / 8), 640, 420, shake=1, t=t)
    k = seg(t, 4.5, 6.5)
    bubble_scene(c, t, lerp(690, 830, k), ash_pose=walk(t * 4, 0.3) if 4.5 < t < 6.5 else (P(lean=0.3, a1=(1.6, 0.2)) if 3.5 < t < 4.5 else STAND),
                 pip_x=lerp(650, 610, seg(t, 3.5, 4.5)))
    c.restore(); vignette(c, 0.75)

def sh9_3(c, t):
    hill_bg(c, t, 700, 7300, stones=False, braz=False, mist=1)
    c.save(); camc(c, lerp(1.0, 1.25, t / 8), 640, 360)
    ring = seg(t, 0.5, 7.5) * 0.85
    bighead(c, 640, 330, 170, rim=GOLD, ring=ring)
    c.restore()
    fog(c, t, W + 400, "x", a=0.55)
    vignette(c, 0.8)

def sh9_4(c, t):
    c.save(); camc(c, lerp(1.6, 1.9, t / 7), 600, 410)
    bubble_scene(c, t, 830, ash_ring=0.5, ash_pose=P(lean=-0.2, a1=(0.2, 0.2)))
    c.restore()
    for k in (0.8, 1.6, 2.4, 3.2): waves(c, 640, 330, t, k, 1, a=0.6)
    vignette(c, 0.75)

def sh9_5(c, t):
    c.save(); camc(c, lerp(1.3, 1.2, t / 8), 640, 420)
    pull = seg(t, 1.5, 3.0); drag = seg(t, 3.0, 5.0)
    bubble_scene(c, t, lerp(830, 660, drag), ash_ring=0.6 * (1 - seg(t, 5, 7.5)), ash_pose=P(lean=-0.35 * (1 - drag), a1=(0.2, 0.2)),
                 pull=pull * (1 - seg(t, 5, 6)), bull_x=lerp(520, 560, pull))
    c.restore(); vignette(c, 0.75)

def sh9_6(c, t):
    c.save(); camc(c, lerp(1.55, 1.75, t / 7), 590, 430)
    bubble_scene(c, t, 655 - 5 * math.sin(t), pip_x=600, bull_x=545, r=lerp(170, 185, t / 7))
    c.restore(); vignette(c, 0.75)

def sh9_7(c, t):
    front = lerp(-250, W + 250, seg(t, 0.2, 5.5))
    c.save(); camc(c, lerp(1.1, 1.2, t / 6), HCX, HCY)
    hill_td(c, t, 0, dark=0.3)
    holes = td_people(c, t, 2, conv=lambda i, x, y: (front - x - 30) / 120.0, wander=0.3)
    fog(c, t, front, "x", holes=holes, a=0.8)
    c.restore(); vignette(c, 0.8)

def sh9_8(c, t):
    black(c)
    c.save(); camc(c, lerp(1.0, 1.1, t / 5), W / 2, 400)
    counter(c, W / 2, 470, int(lerp(41, 30, seg(t, 0.2, 2.4))), 240)
    c.restore(); vignette(c, 0.6)

# ================= SCENE 10 — follow the whistle =================
def sh10_1(c, t):
    hill_bg(c, t, 600, 7600, braz=True)
    c.save(); camc(c, lerp(1.2, 1.9, ease(t / 7)), 640, 250)
    lens(c, 640, 160, 56, 1.0, t, gy=600, pulse=1.5)
    c.restore(); vignette(c, 0.7)

def sh10_2(c, t):
    c.save(); camc(c, lerp(1.0, 1.08, t / 8), 640, 380, shake=1.5, t=t)
    wide_slope(c, t, fogy=lerp(700, 360, ease(t / 8)), holes=[(560 + i * 18, 300, 22) for i in range(10)])
    c.restore()
    counter(c, 1130, 80, mmss(60 - t), 56, (1, 0.2, 0.2)); vignette(c, 0.7)

def sh10_3(c, t):
    hill_bg(c, t, 560, 8000, mist=0.6)
    c.save(); camc(c, lerp(1.3, 1.5, t / 8), 640, 380)
    c.set_source_rgb(0.12, 0.11, 0.16); c.rectangle(560, 470, 160, 90); c.fill()
    climb = seg(t, 0, 2)
    ash(c, 640, lerp(560, 470, climb), 150, mix(walk(t * 5, 0.3), WHISTLE, seg(t, 2, 3)))
    c.restore()
    for k in (3.2, 4.5): waves(c, 700, 260, t, k, 1)
    for k in (5.6, 6.6): waves(c, W, 300, t, k, -1, a=0.4)
    vignette(c, 0.75)

def sh10_4(c, t):
    c.save(); camc(c, lerp(1.15, 1.3, t / 8), HCX, HCY)
    hill_td(c, t, 0, dark=0.4)
    td_people(c, t, 3, gather=seg(t, 0.5, 7.5), wander=0.5)
    for k in range(4):
        r = ((t * 120 + k * 90) % 360)
        c.set_source_rgba(1, 0.92, 0.7, max(0, 0.5 - r / 720)); c.set_line_width(3); c.arc(HCX, HCY, r, 0, 2 * PI); c.stroke()
    fog(c, t, W + 300, "x", a=0.25, holes=[(HCX, HCY, 130)])
    c.restore(); vignette(c, 0.8)

def sh10_5(c, t):
    off = 8300 + t * 260
    hill_bg(c, t, 560, off, mist=0.6)
    mara(c, 700, 560, 150, arm(run(t * 12), a2=(1.6 + 0.3 * math.sin(t * 2), 0.0)))
    for k in range(4): fig(c, 420 - k * 110, 560, 115 + k * 5, run(t * 10 + k), face=1, rim=CROWDRIM, rimw=0.6)
    fg_stones(c, off, 560)
    vignette(c, 0.75)

def sh10_6(c, t):
    hill_bg(c, t, 560, 8700, mist=0.4)
    c.save(); camc(c, lerp(1.4, 1.6, t / 7), 560, 420)
    rook(c, 520, 560, 100, P(lean=0.1, a1=(1.5 + 0.4 * math.sin(t * 6), 0.6), a2=(1.3, 0.3)), face=1)
    for k in range(5):
        x = lerp(1100 + k * 80, 640 + k * 55, seg(t, k * 0.8, k * 0.8 + 3))
        fig(c, x, 560, 115, walk(t * 6 + k, 0.35), face=-1, rim=CROWDRIM, rimw=0.6)
    c.restore()
    counter(c, 1150, 70, 22 + min(8, int(t * 1.3)), 40); vignette(c, 0.75)

def sh10_7(c, t):
    hill_bg(c, t, 560, 9000, mist=0.6)
    c.save(); camc(c, lerp(1.15, 1.3, t / 7), 640, 380)
    for k, x in enumerate([380, 450, 820, 890, 960, 330, 1010]):
        fig(c, lerp(x, 640 + (x - 640) * 0.7, seg(t, 0, 3)), 560, 115 + (k % 3) * 8, P(lean=-0.15, a1=(2.4, 0.3)), face=1 if x < 640 else -1, rim=CROWDRIM, rimw=0.6)
    up = seg(t, 1.5, 3.5)
    bull(c, 640, 560, 230, mix(HOLD, RAISE, up))
    hx, hy = hand(640, 560, 230, 1, raised=up > 0.5) if up > 0.5 else hand(640, 560, 230, 1)
    for j in range(10):
        lantern(c, hx - 60 + (j % 5) * 30, hy - 20 + (j // 5) * 38 - 10, 26, 1, t, j, gr=60 + 60 * up, ga=0.25)
    glow(c, hx, hy, 160 + 200 * up, LAMP, 0.25 * up)
    mara(c, 500, 560, 150, STAND); rook(c, 560, 560, 100, STAND)
    ash(c, 760, 560, 150, STAND, face=-1); pip(c, 710, 560, 85, STAND, face=-1)
    c.restore(); vignette(c, 0.75)

def sh10_8(c, t):
    hill_bg(c, t, 700, 9100, stones=False, braz=False, lensk=1.0, lx=980, ly=150, look=-1)
    c.save(); camc(c, lerp(1.0, 1.12, t / 7), 640, 360)
    bighead(c, 480, 380, 170, rim=GOLD, look=lerp(0, 0.9, seg(t, 0.5, 2.5)))
    c.restore()
    fog(c, t, lerp(-200, 500, t / 7), "x", a=0.6)
    vignette(c, 0.7)

# ================= SCENE 11 — the dome =================
def dome_side(c, t, r, front, freed=0.0, gy=560):
    hill_bg(c, t, gy, 9200, braz=False)
    for k, x in enumerate([330, 400, 470, 820, 890, 960, 1030]):
        fig(c, x, gy, 115 + (k % 3) * 8, P(lean=-0.1), face=1 if x < 640 else -1, rim=CROWDRIM, rimw=0.6)
    mara(c, 520, gy, 150, STAND); rook(c, 575, gy, 100, STAND)
    bull(c, 640, gy, 230, RAISE)
    hx, hy = hand(640, gy, 230, 1, raised=True)
    for j in range(10): lantern(c, hx - 60 + (j % 5) * 30, hy - 30 + (j // 5) * 38, 26, 1, t, j, gr=90, ga=0.25)
    ash(c, 760, gy, 150, STAND, face=-1); pip(c, 705, gy, 85, STAND, face=-1)
    for k, x in enumerate([140, 1180]):
        wx = lerp(x, 640 + (x - 640) * 0.85, freed)
        fig(c, wx, gy, 165, walk(t * 3 + k, 0.2) if freed > 0 else P(), face=1 if x < 640 else -1,
            rim=RED if freed < 0.5 else ALLY, eyes="red" if freed < 0.5 else "white", rimw=0.6)
    glow(c, 640, gy - 170, r * 1.1, LAMP, 0.25)
    fog(c, t, front, "x", y0=-100, y1=720, holes=[(640, gy - 120, r)], a=0.9)
    c.set_source_rgba(1, 0.85, 0.5, 0.5); c.set_line_width(4); c.new_path(); c.arc(640, gy - 120, r * 0.8, PI, 2 * PI); c.stroke()

def sh11_1(c, t):
    c.save(); camc(c, lerp(1.0, 1.08, t / 7), 640, 360, shake=3 * seg(t, 1.5, 2.2) * (1 - seg(t, 3, 5)), t=t)
    dome_side(c, t, lerp(200, 420, seg(t, 1.5, 3.0)), lerp(-300, W + 400, seg(t, 0, 2.5)))
    c.restore(); impact(c, t, [2.2], 0.5); vignette(c, 0.7)

def sh11_2(c, t):
    c.save(); camc(c, lerp(1.2, 1.05, t / 8), HCX, HCY)
    hill_td(c, t, 0, dark=0.4)
    td_people(c, t, 3, gather=1.0, wander=0.5)
    glow(c, HCX, HCY, 160, LAMP, 0.4)
    fog(c, t + t * 0.8, W + 400, "x", holes=[(HCX, HCY, 150)], a=0.85)
    c.restore(); vignette(c, 0.8)

def sh11_3(c, t):
    c.save(); camc(c, lerp(1.8, 2.1, t / 7), 730, 420)
    dome_side(c, t, 420, W + 400)
    c.restore(); vignette(c, 0.7)

def sh11_4(c, t):
    hill_bg(c, t, 560, 9300, braz=False)
    c.save(); camc(c, lerp(1.25, 1.35, t / 8), 700, 400)
    glow(c, 300, 450, 500, LAMP, 0.4)
    for k in range(3):
        x = lerp(1150 + k * 120, 620 + k * 110, seg(t, 0, 5))
        fr = seg(t, 3.5 + k * 0.4, 4.5 + k * 0.4)
        fig(c, x, 560, 170, walk(t * 3 + k, 0.2), face=-1, rim=RED if fr < 0.5 else ALLY, rimw=0.6,
            eyes=(1, lerp(0.3, 1, fr), lerp(0.3, 1, fr)) if fr > 0 else "red")
    fig(c, 380, 560, 120, STAND, face=1, rim=CROWDRIM, rimw=0.6); lantern(c, 420, 470, 26, 1, t)
    c.restore()
    fog(c, t, W + 400, "x", holes=[(380, 400, 520)], a=0.85)
    vignette(c, 0.75)

def sh11_5(c, t):
    c.save(); camc(c, lerp(1.05, 1.15, t / 8), HCX, HCY)
    hill_td(c, t, 0, dark=0.4)
    rad = lerp(150, 330, seg(t, 0.5, 7.5))
    def fk(i, x, y):
        return seg(t, 0.5 + 7 * math.hypot(x - HCX, y - HCY) / (HR * 1.05), 1.5 + 7 * math.hypot(x - HCX, y - HCY) / (HR * 1.05))
    td_people(c, t, 3, gather=1.0, free_k=fk, wander=0.5)
    glow(c, HCX, HCY, rad, LAMP, 0.35)
    fog(c, t * 1.8, W + 400, "x", holes=[(HCX, HCY, rad)], a=0.85 * (1 - seg(t, 6, 8)))
    n = sum(1 for i, p in enumerate(PEOPLE) if p["fall"] > 3) + sum(1 for i, p in enumerate(PEOPLE) if p["fall"] <= 3 and fk(i, *POST[i]) > 0.5)
    c.restore()
    td_hud(c, n); vignette(c, 0.8)

def sh11_6(c, t):
    hill_bg(c, t, 600, 9400, braz=False)
    c.save(); camc(c, lerp(1.6, 2.0, t / 6), 640, 220, shake=2 * seg(t, 2, 4), t=t)
    a = 1.0 if int(t * 12) % 4 else 0.25
    lens(c, 640, 160, 52, a * (1 - 0.5 * seg(t, 3, 6)), t, gy=600)
    c.restore(); vignette(c, 0.7)

SPARK = [(random.Random(i).uniform(0, W), random.Random(i + 7).uniform(0, H), random.Random(i + 13).uniform(-1, 1)) for i in range(160)]
def sh11_7(c, t):
    hill_bg(c, t, 560, 9500, braz=False)
    k = seg(t, 0, 4)
    fog(c, t, W + 400, "x", a=0.85 * (1 - k))
    for (x, y, v) in SPARK:
        al = clamp(k * 2) * (1 - seg(t, 3.5, 6))
        c.set_source_rgba(1, 0.9, 0.6, al); c.arc(x + v * t * 60, y - t * 40 * (0.5 + abs(v)), 2, 0, 2 * PI); c.fill()
    c.save(); camc(c, lerp(1.1, 1.2, t / 6), 640, 400)
    for k2, x in enumerate([300, 420, 540, 760, 880, 1000]):
        fig(c, x, 560, 120 + (k2 % 3) * 10, mix(P(lean=-0.1), P(lean=-0.25, a1=(2.6, 0.3), a2=(2.4, 0.3)), seg(t, 2 + k2 * 0.2, 3 + k2 * 0.2)),
            face=1 if x < 640 else -1, rim=CROWDRIM, rimw=0.6)
    ash(c, 640, 560, 150, STAND); pip(c, 690, 560, 85, STAND)
    c.restore(); vignette(c, 0.7)

def sh11_8(c, t):
    black(c)
    c.save(); camc(c, lerp(1.0, 1.15, t / 5), W / 2, 400)
    n = int(lerp(30, 100, seg(t, 0.2, 3.5)))
    counter(c, W / 2, 470, n, 240 + 20 * seg(t, 3.4, 3.8))
    c.restore(); vignette(c, 0.6)

# ================= SCENE 12 — dawn, and Round 15 =================
def dawn_bg(c, t, gy=600):
    vgrad(c, [(0, (0.22, 0.18, 0.38)), (0.55, (0.55, 0.42, 0.6)), (0.8, (0.86, 0.62, 0.66)), (1, (0.5, 0.4, 0.5))])
    glow(c, 1000, 460, 300, (1, 0.8, 0.5), 0.4)
    c.set_source_rgb(0.2, 0.15, 0.27)
    c.move_to(0, 470); c.curve_to(300, 400, 600, 480, 900, 420); c.curve_to(1050, 390, 1200, 440, W, 430)
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    c.set_source_rgb(0.08, 0.06, 0.1); c.rectangle(0, gy, W, H - gy); c.fill()

def sh12_1(c, t):
    c.save(); camc(c, lerp(1.0, 1.1, t / 8), 640, 400)
    dawn_bg(c, t)
    rr = random.Random(9)
    for i in range(34):
        x = (i * 44 + 40 * t) % (W + 200) - 100
        s = rr.uniform(70, 110)
        fig(c, x, 600 - rr.uniform(0, 60), s, walk(t * 5 + i, 0.3), face=1, rim=(0.95, 0.75, 0.75), rimw=0.4, eyes=None)
    c.restore(); vignette(c, 0.55)

def sh12_2(c, t):
    dawn_bg(c, t)
    c.save(); camc(c, lerp(1.7, 1.9, t / 7), 640, 430)
    ash(c, 600 + 20 * t, 600, 150, arm(walk(t * 4, 0.25), a2=(0.6, 0.2)))
    pip(c, 680 + 20 * t, 600, 85, arm(walk(t * 5, 0.3), a2=(1.3, 0.2)))
    c.restore(); vignette(c, 0.55)

def sh12_3(c, t):
    dawn_bg(c, t)
    c.save(); camc(c, lerp(1.4, 1.55, t / 6), 600, 430)
    rook(c, 480 + 15 * t, 600, 100, P(lean=0.05, a1=(1.5 + 0.4 * math.sin(t * 5), 0.6)))
    mara(c, 620 + 15 * t, 600, 150, walk(t * 4, 0.25), face=1)
    bull(c, 790 + 15 * t, 600, 220, walk(t * 3.5, 0.25))
    c.restore(); vignette(c, 0.55)

def sh12_4(c, t):
    dawn_bg(c, t)
    c.save(); camc(c, lerp(1.3, 1.6, t / 8), 640, 420)
    g = 1 - seg(t, 0.5, 3)
    spotlight(c, 640, 600, 0, 20, 100, 0.25 * seg(t, 0.3, 1.5))
    ash(c, 640, 600, 150, P(lean=-0.15, a1=(0.3, 0.3)), face=1 if t < 3 else -1)
    pip(c, 560, 600, 85, STAND, face=1, alpha=0.6 + 0.4 * g)
    c.restore()
    c.set_source_rgba(0.05, 0.04, 0.1, 0.35 * seg(t, 0.5, 3)); c.paint()
    vignette(c, 0.7)

def sh12_5(c, t):
    arches(c, t, 560, t * 30)
    c.save(); camc(c, lerp(1.0, 1.6, ease(t / 8)), 640, 360)
    c.set_source_rgb(0.03, 0.03, 0.04); c.rectangle(500, 300, 280, 260); c.fill()
    for i in range(7):
        c.set_source_rgb(0.18, 0.2, 0.19); c.rectangle(500 + i * 18, 560 - i * 34, 280 - i * 36, 8); c.fill()
    c.set_source_rgb(0.3, 0.28, 0.24); c.rectangle(565, 250, 150, 34); c.fill()
    text(c, "ROUND 15", 640, 275, 20, (0.95, 0.9, 0.8))
    c.set_source_rgb(0.05, 0.05, 0.07); c.rectangle(590, 170, 100, 60); c.fill()
    if t > 2.5: counter(c, 640, 216, 1, 44, GOLD, seg(t, 2.5, 3.5))
    c.restore(); vignette(c, 0.75)

def sh12_6(c, t):
    black(c)
    c.save(); camc(c, lerp(1.0, 1.06, t / 8), W / 2, 360)
    lantern(c, W / 2, 140, 60, 1 - seg(t, 5, 7.5), t, 1)
    al = fade(t, 0.8, 8.0, 0.5, 0.3)
    text(c, "WOULD YOU HAVE SHARED", W / 2, 360, 40, (1, 1, 1), al)
    text(c, "YOUR LANTERN?", W / 2, 415, 40, GOLD, al)
    c.restore()

# ================= assembly =================
SCENES = [
    [(6, sh1_1), (7, sh1_2), (6, sh1_3), (7, sh1_4), (7, sh1_5), (7, sh1_6)],
    [(8, sh2_1), (8, sh2_2), (9, sh2_3), (8, sh2_4), (7, sh2_5), (8, sh2_6), (6, sh2_7), (6, sh2_8)],
    [(8, sh3_1), (8, sh3_2), (7, sh3_3), (8, sh3_4), (9, sh3_5), (10, sh3_6), (10, sh3_7), (6, sh3_8), (4, sh3_9)],
    [(8, sh4_1), (8, sh4_2), (8, sh4_3), (7, sh4_4), (8, sh4_5), (7, sh4_6), (8, sh4_7), (6, sh4_8)],
    [(7, sh5_1), (8, sh5_2), (8, sh5_3), (8, sh5_4), (8, sh5_5), (7, sh5_6), (8, sh5_7), (6, sh5_8)],
    [(7, sh6_1), (8, sh6_2), (7, sh6_3), (8, sh6_4), (9, sh6_5), (8, sh6_6), (8, sh6_7)],
    [(8, sh7_1), (7, sh7_2), (8, sh7_3), (8, sh7_4), (8, sh7_5), (7, sh7_6), (8, sh7_7), (6, sh7_8)],
    [(7, sh8_1), (8, sh8_2), (7, sh8_3), (8, sh8_4), (7, sh8_5), (8, sh8_6), (10, sh8_7)],
    [(6, sh9_1), (8, sh9_2), (8, sh9_3), (7, sh9_4), (8, sh9_5), (7, sh9_6), (6, sh9_7), (5, sh9_8)],
    [(7, sh10_1), (8, sh10_2), (8, sh10_3), (8, sh10_4), (8, sh10_5), (7, sh10_6), (7, sh10_7), (7, sh10_8)],
    [(7, sh11_1), (8, sh11_2), (7, sh11_3), (8, sh11_4), (8, sh11_5), (6, sh11_6), (6, sh11_7), (5, sh11_8)],
    [(8, sh12_1), (7, sh12_2), (6, sh12_3), (8, sh12_4), (8, sh12_5), (8, sh12_6)],
]
STARTS = []
_acc = 0
for _sc in SCENES: STARTS.append(_acc); _acc += sum(d for d, _ in _sc)

CUES = json.load(open("/home/claude/vid/ep02_cues.json")) if os.path.exists("/home/claude/vid/ep02_cues.json") else [[] for _ in SCENES]
F.CUES = CUES  # full.subtitle reads the module-level CUES

def render_scene(si):
    shots = SCENES[si]
    n = int(sum(d for d, _ in shots) * FPS)
    tmp = f"{OUT}/sc{si:02d}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    starts = []; acc = 0
    for d, _ in shots: starts.append(acc); acc += d
    for f in range(n):
        t = f / FPS
        k = max(i for i, s in enumerate(starts) if s <= t + 1e-9)
        d, fn = shots[k]; lt = t - starts[k]
        c = cairo.Context(surf); c.set_source_rgb(0, 0, 0); c.paint()
        c.save(); fn(c, lt); c.restore()
        F.subtitle(c, si, t)
        if f < 8: black(c, 1 - f / 8)
        if f >= n - 8: black(c, (f - (n - 9)) / 8)
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, f"{OUT}/sc{si:02d}.mp4")
    return si

def still(si, t, path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); c.set_source_rgb(0, 0, 0); c.paint()
    acc = 0
    for d, fn in SCENES[si]:
        if t < acc + d: c.save(); fn(c, t - acc); c.restore(); break
        acc += d
    F.subtitle(c, si, t); surf.write_to_png(path)

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for si in [int(x) for x in sys.argv[2:]]:
            acc = 0
            for k, (d, fn) in enumerate(SCENES[si]):
                still(si, acc + d * 0.6, f"{OUT}/st_{si:02d}_{k:02d}.png"); acc += d
    else:
        idx = list(range(len(SCENES))) if sys.argv[1] == "all" else [int(x) for x in sys.argv[1:]]
        with Pool(2) as pool:
            for i in pool.imap_unordered(render_scene, idx): print("done", i, flush=True)
