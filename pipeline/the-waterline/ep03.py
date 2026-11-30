# THE WATERLINE - Episode 3: "The Bridge"
from common import *
from core import B
from ep02 import hale, greenhouse, generator, hale_bld, roof_hale_bg, PURPLE, HALE_RIM, raft_travel, spotlight_cone

EP = dict(num=3, file="WL03_The_Bridge", title="The Only Way Across Was The Cable",
          card="THE BRIDGE")
VOICES = {"HALE": ("bm_george", 0.9, "narrator", "HALE")}
YS = 170; DS = 80

# ---------------- bridge geometry ----------------
T1, T2, TOP, DY = 250, 1030, 60, 520
GAP = (500, 780)
CARS = [-220, -70, 80, 225, 375, 840, 985, 1130, 1290, 1445]

def cable_y(x):
    if T1 <= x <= T2:
        return TOP + 10 + (440 - TOP - 10) * (1 - ((x - 640) / 390.0) ** 2)
    if x < T1:
        return lerp(470, TOP + 10, clamp((x + 300) / (T1 + 300)))
    return lerp(TOP + 10, 470, clamp((x - T2) / 550.0))

def cable_ang(x):
    return math.atan2(cable_y(x + 2) - cable_y(x - 2), 4)

def car(c, x, y, s=1.0, col=(0.1, 0.09, 0.13), ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgb(*col)
    c.rectangle(-45 * s, -36 * s, 90 * s, 24 * s); c.fill()
    c.move_to(-28 * s, -36 * s); c.line_to(-18 * s, -54 * s); c.line_to(20 * s, -54 * s); c.line_to(30 * s, -36 * s); c.close_path(); c.fill()
    c.set_source_rgba(0.5, 0.55, 0.7, 0.25); c.rectangle(-14 * s, -50 * s, 14 * s, 12 * s); c.fill(); c.rectangle(4 * s, -50 * s, 14 * s, 12 * s); c.fill()
    c.set_source_rgb(0.03, 0.03, 0.04)
    for wx in (-28, 28): c.arc(wx * s, -12 * s, 10 * s, 0, 2 * PI); c.fill()
    c.restore()

def bridge_set(c, t, mood="day", wy=565, gap=True, cars=True, eyes=0.0, deck_eyes=0.0, lights=(), spire_x=1250, beam=False, sink=0.0):
    sky(c, t, mood)
    far_city(c, t, wy, mood, spire_x=spire_x, beam=beam, spire_scale=0.95)
    tc = mixc(MOODS[mood]["bld"], (0.3, 0.3, 0.38), 0.25)
    for tx in (T1, T2):
        c.set_source_rgb(*tc); c.rectangle(tx - 28, TOP, 56, 900); c.fill()
        c.set_source_rgb(*mixc(tc, (0, 0, 0), 0.3)); c.rectangle(tx - 44, TOP - 12, 88, 20); c.fill()
        c.rectangle(tx - 40, 300, 80, 14); c.fill()
    refl = [(lx, col, a * 0.8, 120) for (lx, ly, lr, col, a) in lights]
    water(c, t, wy, mood, refl=refl, seed=31)
    if eyes > 0:
        lit = [(lx, lr) for (lx, ly, lr, col, a) in lights]
        eyes_rise(c, t, wy, [-200 + i * 70 for i in range(26)], 40, 10, eyes, s=11, seed=12, body=0.5, lit=lit)
    dc = mixc(MOODS[mood]["bld"], (0.25, 0.24, 0.3), 0.3)
    c.set_source_rgb(*dc)
    if gap:
        c.move_to(-400, DY); c.line_to(GAP[0], DY); c.line_to(GAP[0] - 12, DY + 12); c.line_to(GAP[0] + 6, DY + 22); c.line_to(GAP[0] - 20, DY + 26); c.line_to(-400, DY + 26); c.close_path(); c.fill()
        c.move_to(GAP[1], DY); c.line_to(1800, DY); c.line_to(1800, DY + 26); c.line_to(GAP[1] + 20, DY + 26); c.line_to(GAP[1] - 4, DY + 18); c.line_to(GAP[1] + 10, DY + 8); c.close_path(); c.fill()
    else:
        c.rectangle(-400, DY, 2200, 26); c.fill()
    c.set_source_rgba(1, 1, 1, 0.08); c.rectangle(-400, DY, 2200, 2); c.fill()
    if cars:
        for i, cx in enumerate(CARS):
            if gap and GAP[0] - 50 < cx < GAP[1] + 50: continue
            yy = DY + sink * (30 + 25 * (i % 3)); ang = sink * 0.15 * (1 if i % 2 else -1)
            c.set_source_rgba(0, 0, 0.02, 0.5); c.save(); c.translate(cx, DY + 2); c.scale(1, 0.18); c.arc(0, 0, 60, 0, 2 * PI); c.restore(); c.fill()
            car(c, cx, yy, 1.0, ang=ang)
    if deck_eyes > 0:
        for i, cx in enumerate(CARS):
            if gap and GAP[0] - 50 < cx < GAP[1] + 50: continue
            a = deck_eyes
            for (lx, ly, lr, col, la) in lights:
                if abs(cx - lx) < lr * 0.7: a *= clamp(abs(cx - lx) / (lr * 0.7) * 1.4 - 0.4)
            under_eyes(c, cx + 10 * math.sin(i), DY - 8, 7, t, a, i + 30, 0.0)
    c.set_source_rgba(*mixc(tc, (0, 0, 0), 0.2), 0.9); c.set_line_width(1.5)
    x = -300
    while x < 1600:
        cy = cable_y(x)
        if cy < DY - 4 and not (gap and GAP[0] < x < GAP[1] and False):
            c.move_to(x, cy); c.line_to(x, DY); c.stroke()
        x += 24
    c.set_source_rgb(*mixc(tc, (0, 0, 0), 0.35)); c.set_line_width(7)
    c.move_to(-300, cable_y(-300))
    for xx in range(-300, 1601, 10): c.line_to(xx, cable_y(xx))
    c.stroke()
    c.set_line_width(2); c.set_source_rgba(*mixc(tc, (0.6, 0.6, 0.7), 0.2), 0.9)
    c.move_to(-300, cable_y(-300) - 30)
    for xx in range(-300, 1601, 10): c.line_to(xx, cable_y(xx) - 30)
    c.stroke()
    for (lx, ly, lr, col, a) in lights: glow(c, lx, ly, lr, col, 0.25 * a)

def on_cable(c, x, t, who="you", s=34, pose=None, face=1, **kw):
    y = cable_y(x) - 2
    lean = cable_ang(x) * face * -1
    p = pose or walk(t * 5, 0.3, lean * 0.6)
    if who == "you": return hero(c, x, y, s, p, face, t, **kw)
    if who == "hale": return hale(c, x, y, s * 0.95, p, face, t)
    if who == "dog": return dog(c, x, y, s * 0.45, face, t, "walk")

def uv_cone(c, x, y, ang, L=520, a=1.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang)
    g = cairo.LinearGradient(0, 0, L, 0)
    g.add_color_stop_rgba(0, *PURPLE, 0.55 * a); g.add_color_stop_rgba(1, *PURPLE, 0)
    c.set_source(g); c.move_to(0, -4); c.line_to(L, -L * 0.28); c.line_to(L, L * 0.28); c.line_to(0, 4); c.close_path(); c.fill()
    c.restore()
    glow(c, x, y, 40, PURPLE, 0.8 * a)

def deck_close(c, t, mood="night", dark_k=0.0, flare_x=None, flare_life=1.0, uv=None, climbers=0.0, wy=640, cars_x=(180, 980), seed=0):
    """Close on the road deck: big cars, railing, water beyond."""
    sky(c, t, mood)
    far_city(c, t, 430, mood, spire_x=1100, beam=False, spire_scale=0.8)
    water(c, t, 430, mood, refl=((flare_x, FLARE, 0.7 * flare_life, 120),) if flare_x is not None else (), seed=33)
    c.set_source_rgb(0.08, 0.075, 0.1); c.rectangle(-400, 470, W + 800, 12); c.fill()
    for x in range(-400, W + 400, 60): c.rectangle(x, 470, 6, 60); c.fill()
    c.set_source_rgb(*mixc(MOODS[mood]["bld"], (0.25, 0.24, 0.3), 0.3)); c.rectangle(-400, 560, W + 800, H); c.fill()
    c.set_source_rgba(1, 1, 1, 0.1)
    for x in range(-400, W + 400, 140): c.rectangle(x + (t * 0), 620, 70, 6); c.fill()
    for i, cx in enumerate(cars_x):
        c.set_source_rgba(0, 0, 0.02, 0.6); c.save(); c.translate(cx, 562); c.scale(1, 0.12); c.arc(0, 0, 220, 0, 2 * PI); c.restore(); c.fill()
        car(c, cx, 562, 3.6)
    lights = []
    if flare_x is not None:
        glow(c, flare_x, 540, 520 * flare_life, FLARE, 0.22 * flare_life); flare_fx(c, flare_x, 545, 8, t, 3, flare_life); lights.append((flare_x, 330 * flare_life))
    if uv is not None:
        ux, uy, ua, ul = uv; uv_cone(c, ux, uy, ua, 640, ul); lights.append((ux + math.cos(ua) * 300, 260 * ul))
    if climbers > 0:
        rng = random.Random(seed)
        for i in range(7):
            x = rng.uniform(-50, W + 50)
            a = climbers
            for (lx, lr) in lights:
                if abs(x - lx) < lr: a *= clamp(abs(x - lx) / lr * 1.5 - 0.5)
            if a > 0.02:
                climber(c, x, 560, 210, walk(t * 2 + i, 0.25, 0.15), 1 if x < 640 else -1, t, a=a)
    if dark_k > 0: dark(c, dark_k)

def binoculars(c, t, inner):
    surf = c.get_target()
    c.save(); c.push_group(); inner(c); pat = c.pop_group()
    c.set_source_rgb(0, 0, 0); c.paint()
    c.new_path(); c.arc(480, 360, 300, 0, 2 * PI); c.new_sub_path(); c.arc(800, 360, 300, 0, 2 * PI)
    c.set_fill_rule(cairo.FILL_RULE_WINDING); c.clip()
    c.set_source(pat); c.paint(); c.restore()
    g = cairo.RadialGradient(640, 360, 200, 640, 360, 470)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.7)
    c.set_source(g); c.paint()

def clock_bino(c, t, figure=1.0, look=0.0):
    sky(c, t, "night", moon_xy=(1000, 120))
    far_city(c, t, 700, "night", spire_x=None)
    c.save(); c.translate(640, 0); c.scale(2.2, 2.2); c.translate(-470, -150)
    clock_tower(c, 470, 760, 1.0, t, "night", 0.0, 12.02)
    by = 760 - 520 + 60
    glow(c, 470, by + 20, 70 * figure, (1, 0.7, 0.35), 0.6 * figure)
    if figure > 0:
        fig(c, 478, by + 48, 36, P(a1=(2.0, 0.6), a2=(0.2, 0.2)), -1 if look < 0.5 else 1, rim=(1, 0.75, 0.4), rimw=0.6, alpha=figure,
            eyes=(1, 0.85, 0.5) if look > 0.5 else None)
        c.set_source_rgba(1, 0.8, 0.4, figure); c.arc(462, by + 28, 3, 0, 2 * PI); c.fill()
    c.restore()

def spire_lit(c, t, x, base, s, mood="night"):
    spire(c, t, x, base, s, mood, beam=False)
    rng = random.Random(4)
    top = base - 400 * s
    for k in range(int(330 * s / 9)):
        y = top + 70 * s + k * 9
        w_ = lerp(12, 44, (y - top) / (400 * s)) * s * 0.5
        for j in range(3):
            if rng.random() < 0.8:
                c.set_source_rgba(1, 0.82, 0.5, 0.85); c.rectangle(x - w_ + j * w_ * 0.7, y, 3 * s, 3 * s); c.fill()
    glow(c, x, base - 200 * s, 260 * s, (1, 0.75, 0.4), 0.18)

# ---- added beats ----
def s_note(c, t, d, K):
    roof_hale_bg(c, t, 1.0, mood="day"); dark(c, 0.5)
    c.save(); c.translate(640, 380); c.rotate(0.03)
    c.set_source_rgb(0.92, 0.9, 0.7); c.rectangle(-230, -150, 460, 300); c.fill()
    col = (0.15, 0.12, 0.2)
    text(c, "GONE TO THE SPIRE.", 0, -60, 34, col, 1, shadow=False)
    text(c, "PLEASE WATER", 0, 0, 30, col, 1, shadow=False)
    text(c, "THE TOMATOES.", 0, 45, 30, col, 1, shadow=False)
    text(c, "- R. HALE", 120, 110, 22, col, 1, shadow=False)
    c.restore()

def s_old_pass(c, t, d, K):
    sky(c, t, "day"); wy = 520
    far_city(c, t, wy, "day", spire_x=1100, beam=False, spire_scale=0.7)
    x = 700 - t * 25
    water_tank(c, x, wy + 40, 1.4, (0.13, 0.12, 0.19))
    antenna(c, x - 200, wy + 10, 120, (0.13, 0.12, 0.19), t)
    water(c, t, wy, "day", seed=44)
    top = raft_side(c, 300, wy, 1.0, t)
    hero(c, 340, top, 110, mix(PADDLE1, PADDLE2, (math.sin(t * 3) + 1) / 2), 1, t)
    hale(c, 270, top, 100, SIT, 1, t)
    dog(c, 220, top, 46, 1, t, "sit")

def s_car_radio(c, t, d, K):
    deck_close(c, t, "day", cars_x=(640,))
    glow(c, 690, 450, 60, GOLD, 0.4 + 0.2 * math.sin(t * 8))
    hero(c, 360, 640, 200, LOOKDOWN, 1, t)

def s_rail(c, t, d, K):
    s_cold_cable(c, t, d, K)

def s_dark_shape(c, t, d, K):
    s_halfway_dark(c, t, d, K, eyes=1.0, deck_eyes=1.0, climbers=1.0, flare=True)

def s_hands(c, t, d, K):
    s_collapse(c, t, d, K)
    glow(c, 560, 300, 90, FLARE, 0.2)

def s_rest(c, t, d, K):
    s_tower_top(c, t, d, K)
    dark(c, 0.1)

# ---------------- shots ----------------
def s_cold_wide(c, t, d, K):
    bridge_set(c, t, "sunset", 565, eyes=0.6)
    x0 = lerp(80, 150, t / d)
    on_cable(c, x0 + 40, t, "hale", 30, face=1)
    on_cable(c, x0, t, "you", 32, face=1)
    on_cable(c, x0 - 30, t, "dog", 30, face=1)

def s_cold_deck(c, t, d, K):
    deck_close(c, t, "sunset", wy=640)
    water(c, t, 600, "sunset", x0=-400, x1=W + 400, seed=34, alpha=0.6)

def s_cold_cable(c, t, d, K):
    sky(c, t, "sunset")
    far_city(c, t, 620, "sunset", spire_x=1150, beam=False)
    water(c, t, 620, "sunset", seed=35)
    eyes_rise(c, t, 620, [100 + i * 90 for i in range(13)], 40, 12, 0.7, s=10, seed=3, body=0.4)
    c.save(); c.translate(640, 330); c.rotate(-0.32)
    c.set_source_rgb(0.12, 0.1, 0.15); c.set_line_width(26); c.move_to(-900, 0); c.line_to(900, 0); c.stroke()
    c.set_line_width(4); c.set_source_rgb(0.3, 0.28, 0.35); c.move_to(-900, -90); c.line_to(900, -90); c.stroke()
    for x in range(-900, 900, 120): c.move_to(x, 0); c.line_to(x, -90); c.stroke()
    off = t * 20
    hero(c, -80 + off, -13, 150, walk(t * 4, 0.3, 0.2), 1, t)
    hale(c, 120 + off, -13, 145, walk(t * 4 + 1, 0.25, 0.2), 1, t)
    dog(c, -220 + off, -13, 70, 1, t, "walk")
    c.restore()

def s_cold_below(c, t, d, K):
    sky(c, t, "night")
    vgrad(c, [(0, (0.05, 0.04, 0.1)), (1, (0.01, 0.01, 0.03))])
    water(c, t, 80, "night", seed=36)
    for i in range(30):
        x = 60 + (i * 137) % 1180; y = 160 + (i * 89) % 520
        under_eyes(c, x, y, 10 + (y / 60), t, seg(t, 0.2 + (i % 7) * 0.15, 1.2 + (i % 7) * 0.15), i, 0.5)
    tint(c, (0.1, 0.0, 0.05), 0.2)

def s_title(c, t, d, K):
    title_card(c, t, d, ep="EPISODE 3", name=EP["card"])

def s_beam_roof(c, t, d, K, on=True):
    top, wy = hale_bld(c, t, "dawn", 5.5, eyes=0.0)
    if on: spotlight_cone(c, 780, top, 0.3)
    spire(c, t, 1180, wy, 0.7, "dawn", beam=on, beam_ang=PI * 1.08)

def s_radio_purple(c, t, d, K):
    roof_hale_bg(c, t, 1.0, mood="dawn")
    dark(c, 0.5)
    talk = 1.0 if K.vs(0) <= t <= K.vend() else 0.0
    radio(c, 640, 560, 4.0, t, talk)

def s_you_face(c, t, d, K):
    roof_hale_bg(c, t, 1.0, mood="dawn"); dark(c, 0.4)
    face_close(c, t, look=(-0.4, 0.1), light="gold", fear=0.15, blink_at=(1.8,))

def s_hale_two(c, t, d, K, pose=None):
    roof_hale_bg(c, t, 1.0, mood="dawn")
    hale(c, 560, ROOF_Y, YS * 0.95, pose or breathe(STAND, t), 1, t)
    hero(c, 860, ROOF_Y, YS, breathe(STAND, t), -1, t)
    dog(c, 720, ROOF_Y, DS, 1, t, "sit")

def s_hale_face(c, t, d, K):
    roof_hale_bg(c, t, 1.0, mood="dawn"); dark(c, 0.45)
    face_close(c, t, x=600, look=(0.6, 0.1), light="gold", rimcol=HALE_RIM, blink_at=(1.4,))
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(5)
    for ex in (572, 682): c.arc(ex, 410, 32, 0, 2 * PI); c.stroke()

def s_radar_feet(c, t, d, K):
    roof_hale_bg(c, t, 1.0, mood="dawn")
    k = seg(t, K.vs(2) if len(K.v) > 2 else d * 0.6, (K.vs(2) if len(K.v) > 2 else d * 0.6) + 1.2)
    hale(c, 520, ROOF_Y, YS * 0.95, STAND, 1, t)
    hero(c, 860, ROOF_Y, YS, STAND, -1, t)
    dx = lerp(700, 830, k)
    dog(c, dx, ROOF_Y, DS, 1 if k > 0 else -1, t, "sit" if k < 0.05 or k >= 1 else "walk")

def s_pack(c, t, d, K):
    roof_hale_bg(c, t, 1.0, mood="day")
    hale(c, 600, ROOF_Y, YS * 0.95, mix(STAND, P(lean=0.4, a1=(1.0, 0.5), a2=(0.6, 0.6)), 0.5 + 0.5 * math.sin(t * 2)), 1, t)
    rope_coil(c, 720, ROOF_Y, 1.4)
    for i in range(2): flare_stick(c, 780 + i * 14, ROOF_Y - 4, 1.4, 50)
    c.set_source_rgb(0.15, 0.15, 0.18); c.rectangle(830, ROOF_Y - 16, 60, 14); c.fill()
    hero(c, 960, ROOF_Y, YS, STAND, -1, t)

def s_uv(c, t, d, K):
    roof_hale_bg(c, t, 1.0, mood="day"); dark(c, 0.55)
    c.set_source_rgb(0.15, 0.15, 0.18); c.save(); c.translate(420, 470); c.rotate(-0.15)
    c.rectangle(-140, -26, 220, 52); c.fill(); c.rectangle(80, -36, 50, 72); c.fill(); c.restore()
    on = seg(t, 0.6, 0.8)
    uv_cone(c, 545, 452, -0.15, 760, on)

def s_gen_leave(c, t, d, K):
    roof_hale_bg(c, t, 1.0, mood="day")
    hale(c, 900, ROOF_Y, YS * 0.95, P(lean=0.1, a1=(1.2, 0.5), a2=(0.2, 0.2)), -1, t)

def s_raft_day(c, t, d, K):
    sky(c, t, "day"); wy = 500
    far_city(c, t, wy, "day", off=t * 10, spire_x=1100, beam=False, spire_scale=0.7)
    water(c, t, wy, "day", seed=37)
    top = raft_side(c, 600, wy, 1.6, t)
    hero(c, 700, top, 160, mix(PADDLE1, PADDLE2, (math.sin(t * 3) + 1) / 2), -1, t)
    hale(c, 530, top, 150, SIT, 1, t)
    dog(c, 430, top, 64, -1, t, "sit")

def s_td_bridge(c, t, d, K):
    td_set(c, t, K, "day", 6.5, beam=False)
    c.set_source_rgb(0.25, 0.24, 0.3); c.rectangle(3300, 1500, 1500, 60); c.fill()
    for tx in (3600, 4300): c.set_source_rgb(0.35, 0.34, 0.42); c.rectangle(tx - 40, 1470, 80, 120); c.fill()
    raft_td(c, lerp(2900, 3200, t / d), lerp(1700, 1600, t / d), 0.5, -0.3)

def s_bridge_day(c, t, d, K):
    bridge_set(c, t, "day", 565)

def s_onto_deck(c, t, d, K):
    bridge_set(c, t, "day", 565)
    k = seg(t, 0.5, 2.5)
    raft_side(c, -40, 565, 0.5, t)
    hero(c, lerp(0, 40, k), lerp(565, DY, k), 40, mix(CROUCH, STAND, k), 1, t)
    hale(c, 90, DY, 38, STAND, 1, t)
    dog(c, 60, DY, 16, 1, t, "sit")

def s_deck_walk(c, t, d, K, mood="day", dk=0.0):
    deck_close(c, t, mood, cars_x=(260 - t * 30, 1100 - t * 30), dark_k=dk)
    x = 560
    hero(c, x, 600, 200, walk(t * 6, 0.35), 1, t)
    hale(c, x + 140, 600, 190, walk(t * 6 + 1, 0.3), 1, t)
    dog(c, x - 120, 600, 80, 1, t, "walk")

def s_doors_open(c, t, d, K):
    deck_close(c, t, "day", cars_x=(400, 1150))
    c.set_source_rgb(0.1, 0.09, 0.13); c.save(); c.translate(400 + 3.6 * 30, 562 - 3.6 * 34); c.rotate(-0.9); c.rectangle(0, -10, 90, 80); c.restore(); c.fill()
    glow(c, 470, 450, 30, (1, 0.9, 0.6), 0.5 + 0.3 * math.sin(t * 6))

def s_radar_shadow(c, t, d, K):
    deck_close(c, t, "day", cars_x=(640,))
    dog(c, lerp(300, 240, seg(t, 0.5, 1.2)), 640, 120, -1, t, "growl" if t > 1.0 else "walk")
    under_eyes(c, 640, 560, 14, t, 0.25 * seg(t, 1.5, 2.5), 3, 0.0)

def s_walk_hour(c, t, d, K):
    bridge_set(c, t, "sunset", 565)
    x = lerp(860, 1180, t / d)
    hero(c, x, DY, 40, walk(t * 6, 0.35), -1, t); hale(c, x - 50, DY, 38, walk(t * 6 + 1), -1, t); dog(c, x + 40, DY, 16, -1, t, "walk")

def s_gap(c, t, d, K, mood="sunset"):
    bridge_set(c, t, mood, 565)
    hero(c, 820, DY, 40, STAND, -1, t); hale(c, 870, DY, 38, STAND, -1, t); dog(c, 790, DY, 16, -1, t, "sit")

def s_gap_close(c, t, d, K):
    sky(c, t, "sunset")
    far_city(c, t, 560, "sunset", spire_x=None)
    water(c, t, 560, "sunset", seed=38)
    c.set_source_rgb(0.15, 0.13, 0.18)
    c.move_to(-50, 380); c.line_to(300, 380); c.line_to(280, 400); c.line_to(310, 420); c.line_to(270, 440); c.line_to(-50, 440); c.close_path(); c.fill()
    c.move_to(980, 380); c.line_to(1350, 380); c.line_to(1350, 440); c.line_to(1000, 440); c.line_to(970, 415); c.line_to(995, 395); c.close_path(); c.fill()
    for k in range(4):
        x = 420 + k * 120; y = 560 + 20 + 30 * math.sin(k)
        c.save(); c.translate(x, y); c.rotate(0.3 * k); c.rectangle(-50, -10, 100, 20); c.restore(); c.fill()
    hero(c, 220, 380, 150, LOOKDOWN, 1, t)
    text(c, "30 M", 640, 330, 40, WHITE, seg(t, 1.0, 1.6))
    c.set_source_rgba(1, 1, 1, 0.6 * seg(t, 1.0, 1.6)); c.set_line_width(2); c.move_to(320, 350); c.line_to(960, 350); c.stroke()

def s_look_up(c, t, d, K):
    bridge_set(c, t, "sunset", 565)
    hale(c, 870, DY, 38, P(lean=-0.3, a1=(2.6, 0.2), a2=(0.2, 0.2)), -1, t)
    hero(c, 820, DY, 40, P(lean=-0.2), -1, t); dog(c, 790, DY, 16, -1, t, "sit")

def s_path_over(c, t, d, K):
    bridge_set(c, t, "sunset", 565)
    k = seg(t, 0.3, d - 0.5)
    c.set_source_rgba(*GOLD, 0.9); c.set_line_width(4); c.set_dash([10, 8])
    xs = list(range(840, 1031, 10)) if False else list(range(1030, 790, -10))
    pts = [(820, DY)] + [(x, cable_y(x) - 32) for x in range(1060, 1030, -10)]
    c.move_to(820, DY); c.line_to(1060, cable_y(1060) - 32)
    n = int(k * 60)
    path = [(1060 - i * 5, cable_y(1060 - i * 5) - 32) for i in range(0, 120)]
    for (x, y) in path[:int(k * len(path))]: c.line_to(x, y)
    c.stroke(); c.set_dash([])

def s_cane(c, t, d, K):
    sky(c, t, "sunset"); far_city(c, t, 560, "sunset", spire_x=1150, beam=False); water(c, t, 560, "sunset", seed=39)
    c.set_source_rgb(0.2, 0.19, 0.25); c.rectangle(-100, 520, W + 200, 300); c.fill()
    look = 0 if t < K.vs(1) else (1 if t < K.vs(2) else 2) if len(K.v) > 2 else 0
    hale(c, 640, 520, 260, P(lean=[0.3, -0.35, 0.0][look], a1=[(0.9, 0.3), (0.4, 0.2), (0.4, 0.2)][look], a2=(0.2, 0.2)), [1, 1, -1][look], t)

def s_climb_start(c, t, d, K):
    bridge_set(c, t, "sunset", 565)
    u = t / d
    on_cable(c, lerp(1110, 1080, u) - 0, t, "hale", 36, face=-1)
    on_cable(c, lerp(1170, 1130, u), t, "you", 38, face=-1, radar=False)
    on_cable(c, lerp(1200, 1160, u), t, "dog", 36, face=-1)

def s_halfway_dark(c, t, d, K, mood="night", eyes=1.0, deck_eyes=0.0, flare=False, climbers=0.0):
    lights = [(1060, cable_y(1060) - 50, 300, FLARE, 1.0)] if flare else []
    bridge_set(c, t, mood, 565, eyes=eyes, deck_eyes=deck_eyes, lights=lights)
    on_cable(c, 1045, t, "hale", 36, face=-1, pose=STAND)
    on_cable(c, 1075, t, "you", 38, face=-1, pose=HOLDUP if flare else STAND, flare="lit" if flare else None)
    on_cable(c, 1100, t, "dog", 36, face=-1)
    if climbers > 0:
        for i, cx in enumerate((900, 1170, 1320, 1440)):
            u = clamp(climbers * 1.3 - i * 0.12)
            if u > 0: climber(c, cx, DY, 40, walk(t * 3 + i, 0.25, 0.1), -1 if cx > 1075 else 1, t, a=u)

def s_reach(c, t, d, K):
    deck_close(c, t, "night", flare_x=520, flare_life=1.0)
    k = (math.sin(t * 1.2) + 1) / 2
    base = 900
    tip = lerp(830, lerp(760, 700, clamp(t / d)), k)
    climber(c, base + 60, 560, 220, P(lean=0.1, a1=(1.5, 0.05), a2=(0.2, 0.2)), -1, t, a=1.0)
    c.set_source_rgba(*UNDER_FILL, 0.9); c.set_line_width(12); c.move_to(base + 20, 430); c.line_to(tip, 430 + 10 * math.sin(t * 3)); c.stroke()

def s_wait_shadow(c, t, d, K):
    deck_close(c, t, "night", flare_x=640, flare_life=lerp(1.0, 0.75, t / d), climbers=1.0, seed=4)

def s_wind(c, t, d, K):
    sky(c, t, "night"); far_city(c, t, 620, "night", spire_x=1150, beam=False); water(c, t, 620, "night", seed=40)
    eyes_rise(c, t, 620, [100 + i * 90 for i in range(13)], 40, 12, 1.0, s=10, seed=3, body=0.4)
    c.save(); c.translate(640, 330); c.rotate(-0.32 + 0.03 * math.sin(t * 2))
    c.set_source_rgb(0.12, 0.1, 0.15); c.set_line_width(26); c.move_to(-900, 0); c.line_to(900, 0); c.stroke()
    c.set_line_width(4); c.set_source_rgb(0.3, 0.28, 0.35); c.move_to(-900, -90); c.line_to(900, -90); c.stroke()
    for x in range(-900, 900, 120): c.move_to(x, 0); c.line_to(x, -90); c.stroke()
    hero(c, -40, -13, 150, P(lean=0.3, a1=(2.4, 0.4), a2=(0.4, 0.3)), 1, t, flare="lit", life=0.6)
    hale(c, 160, -13, 145, P(lean=0.3, a1=(2.4, 0.4), a2=(0.4, 0.3)), 1, t)
    dog(c, -180, -13, 70, 1, t, "walk")
    c.restore()
    c.set_source_rgba(0.8, 0.8, 1, 0.15); c.set_line_width(1.5)
    for i in range(20):
        y = (i * 47 + t * 300) % H; c.move_to((t * 900 + i * 133) % (W + 200) - 200, y); c.line_to((t * 900 + i * 133) % (W + 200) - 120, y - 6); c.stroke()

def s_slip(c, t, d, K):
    sky(c, t, "night"); far_city(c, t, 620, "night", spire_x=1150, beam=False); water(c, t, 620, "night", seed=40)
    c.save(); c.translate(640, 330); c.rotate(-0.32)
    c.set_source_rgb(0.12, 0.1, 0.15); c.set_line_width(26); c.move_to(-900, 0); c.line_to(900, 0); c.stroke()
    c.set_line_width(4); c.set_source_rgb(0.3, 0.28, 0.35); c.move_to(-900, -90); c.line_to(900, -90); c.stroke()
    hero(c, -40, -13, 150, mix(STAND, REACH, seg(t, 0.6, 1.0)), -1, t, flare="lit", life=0.5)
    st = 0.4
    if t < st: dog(c, -180, -13, 70, 1, t, "walk")
    else:
        u = t - st; dx = -180 + 60 * u; dy = -13 + 400 * u * u
        c.save(); c.translate(dx, dy); c.rotate(u * 5); dog(c, 0, 0, 70, 1, t, "carried"); c.restore()
    c.restore()

def s_radar_alone(c, t, d, K):
    deck_close(c, t, "night", climbers=seg(t, 1.0, 3.0) * 0.8, seed=6, dark_k=0.15)
    sh = 2 * math.sin(t * 30)
    dog(c, 640 + sh, 640, 120, 1, t, "sit")

def s_decide(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.04); c.paint()
    face_close(c, t, look=(0.0, 0.8), light="flare", fear=0.1, blink_at=(0.8,))

def s_slide(c, t, d, K):
    bridge_set(c, t, "night", 565, eyes=1.0, deck_eyes=0.8, lights=[(1075, cable_y(1075) - 50, 260, FLARE, 0.7)])
    on_cable(c, 1045, t, "hale", 36, face=-1, pose=P(lean=0.4, a1=(1.6, 0.3), a2=(0.3, 0.2)))
    k = seg(t, 0.4, d - 0.4)
    x = 1150; y = lerp(cable_y(1150) - 2, DY, k)
    c.set_source_rgba(1, 0.6, 0.3, 0.6 * (1 - k)); c.set_line_width(2); c.move_to(x, cable_y(x)); c.line_to(x, y - 30); c.stroke()
    hero(c, x, y, 38, P(a1=(3.0, 0.1), a2=(2.9, 0.1), l1=(0.2, 0.4), l2=(-0.1, 0.3)), -1, t)

def s_uv_sweep(c, t, d, K, life=1.0):
    ua = -0.25 + 0.35 * math.sin(t * 0.9)
    deck_close(c, t, "night", uv=(560, 470, ua + (PI if math.cos(t * 0.5) < -0.6 else 0), life), climbers=1.0, seed=8)
    hero(c, 500, 640, 200, P(lean=0.1, a1=(1.6, 0.1), a2=(0.2, 0.2)), 1, t)

def s_reunion(c, t, d, K):
    deck_close(c, t, "night", uv=(520, 470, 0.0, 0.8), climbers=0.6, seed=9)
    k = seg(t, 0.3, 1.2)
    hero(c, 560, 640, 200, mix(STAND, P(lean=-0.6, l1=(0.3, 0.2), l2=(0.6, 0.3), a1=(2.0, 0.6), a2=(1.8, 0.6)), seg(t, 1.1, 1.5)), 1, t,
         rot=-0.5 * seg(t, 1.1, 1.5))
    if k < 1: dog(c, lerp(1100, 640, k), 640 - 40 * math.sin(k * PI), 110, -1, t, "run")
    else: dog(c, 640, 560, 100, -1, t, "carried")

def s_torch_flicker(c, t, d, K, die=False):
    f = 1.0 if (int(t * 12) % 4) else 0.2
    if die: f = 0.0 if t > K.vs(0) + 0.3 else f
    deck_close(c, t, "night", uv=(560, 470, -0.1, f), climbers=1.0, seed=10, dark_k=0.3 if f < 0.5 else 0.0)
    hero(c, 500, 640, 200, P(lean=0.1, a1=(1.6, 0.1), a2=(0.2, 0.2)), 1, t, radar=True)

def s_footsteps(c, t, d, K):
    deck_close(c, t, "night", climbers=1.0, seed=11, dark_k=0.55)
    hero(c, 600, 640, 200, CROUCH, 1, t, radar=True)

def s_look_up_shout(c, t, d, K):
    bridge_set(c, t, "night", 565, eyes=1.0, deck_eyes=1.0, lights=[(1050, cable_y(1050) - 40, 240, FLARE, 0.5)])
    on_cable(c, 1045, t, "hale", 40, face=-1, pose=P(lean=0.5, a1=(1.8, 0.4), a2=(0.2, 0.2)))
    hero(c, 1150, DY, 40, P(lean=-0.3), -1, t, radar=True)

def s_drop_flare(c, t, d, K):
    bridge_set(c, t, "night", 565, eyes=1.0, deck_eyes=1.0, lights=[(1150, lerp(cable_y(1045), DY, seg(t, K.vs(1), K.vs(1) + 1.2)) if len(K.v) > 1 else DY, 300, FLARE, 1.0)])
    on_cable(c, 1045, t, "hale", 40, face=-1, pose=P(lean=0.3, a1=(2.3, 0.4), a2=(0.2, 0.2)))
    lt = K.vs(1) if len(K.v) > 1 else d * 0.5
    u = seg(t, lt, lt + 1.2)
    fx = lerp(1045, 1150, u); fy = lerp(cable_y(1045) - 30, DY - 6, ein(u))
    if t > lt - 0.6: flare_fx(c, fx, fy, 5, t, 7, 1.0)
    hero(c, 1180, DY, 40, P(lean=-0.3), -1, t, radar=True)

def s_star(c, t, d, K):
    deck_close(c, t, "night", flare_x=620, flare_life=1.0, climbers=1.0, seed=12)
    hero(c, 720, 640, 200, mix(CROUCH, STAND, seg(t, 0.8, 1.6)), 1, t, radar=True)

def s_rope_pull(c, t, d, K, hk=0.0):
    bridge_set(c, t, "night", 565, eyes=1.0, deck_eyes=1.0, lights=[(1150, DY - 6, 280, FLARE, 0.9)])
    on_cable(c, 1045, t, "hale", 40, face=1, pose=mix(P(lean=-0.45, l1=(0.5, 0.3), l2=(-0.5, 0.2), a1=(1.0, 0.2), a2=(0.9, 0.3)),
                                                       P(lean=-0.3, l1=(0.4, 0.3), l2=(-0.4, 0.2), a1=(1.3, 0.2), a2=(1.2, 0.3)), (math.sin(t * 3) + 1) / 2))
    k = seg(t, 0.3, d) * 0.6 + hk
    y = lerp(DY, cable_y(1100) - 4, clamp(k))
    c.set_source_rgba(0.62, 0.55, 0.42, 0.9); c.set_line_width(2); c.move_to(1060, cable_y(1060) - 30); c.line_to(1100, y - 40); c.stroke()
    hero(c, 1100, y, 40, P(a1=(2.9, 0.1), a2=(2.8, 0.2), l1=(0.3, 0.6), l2=(-0.2, 0.4)), -1, t, radar=True)
    flare_fx(c, 1150, DY - 6, 5, t, 7, 0.9)

def s_bell_far3(c, t, d, K):
    st = pulses(t, [K.vs(0) + 1.0, K.vs(0) + 3.2], 1.5)
    clock_set(c, t, "night", st, hour=12.0, wl_y_=600)

def s_flood_deck(c, t, d, K):
    jt = K.vs(0) + 1.0 if K.v else 1.0
    k = eout((t - jt) / 1.6)
    wy = lerp(565, DY - 30, k)
    bridge_set(c, t, "night", wy, eyes=1.0, deck_eyes=0.0, sink=k, lights=[(1150, max(DY - 6, wy), 280 * (1 - k * 0.8), FLARE, 1 - k)])
    on_cable(c, 1045, t, "hale", 40, face=1, pose=P(lean=-0.45, l1=(0.5, 0.3), l2=(-0.5, 0.2), a1=(1.0, 0.2), a2=(0.9, 0.3)))
    hero(c, 1100, cable_y(1100) - 30, 40, P(a1=(2.9, 0.1), a2=(2.8, 0.2), l1=(0.3, 0.6), l2=(-0.2, 0.4)), -1, t, radar=True)

def s_flare_sinks(c, t, d, K):
    sky(c, t, "night")
    vgrad(c, [(0, (0.02, 0.02, 0.06)), (1, (0.0, 0.0, 0.01))])
    y = 200 + t * 60
    glow(c, 640, y, 300 * clamp(1 - t / d), FLARE, 0.4 * clamp(1 - t / d))
    flare_fx(c, 640, y, 7, t, 2, clamp(1 - t / d))
    for i in range(10):
        under_eyes(c, 200 + i * 100, 500 + 60 * math.sin(i), 16, t, 0.8, i, 0.6)
    for i in range(12):
        yy = (y - (t * 80 + i * 40) % 400); c.set_source_rgba(0.7, 0.7, 1, 0.3); c.arc(640 + 20 * math.sin(i), yy, 3, 0, 2 * PI); c.stroke()

def s_collapse(c, t, d, K):
    sky(c, t, "night"); far_city(c, t, 620, "night", spire_x=1150, beam=False); water(c, t, 620, "night", seed=41)
    eyes_rise(c, t, 620, [100 + i * 90 for i in range(13)], 20, 8, 1.0, s=10, seed=3, body=0.4)
    c.save(); c.translate(640, 330); c.rotate(-0.32)
    c.set_source_rgb(0.12, 0.1, 0.15); c.set_line_width(26); c.move_to(-900, 0); c.line_to(900, 0); c.stroke()
    c.set_line_width(4); c.set_source_rgb(0.3, 0.28, 0.35); c.move_to(-900, -90); c.line_to(900, -90); c.stroke()
    hale(c, 120, -13, 145, P(lean=-1.3, l1=(1.3, 0.2), l2=(1.2, 0.4), a1=(2.6, 0.3), a2=(-2.0, 0.2)), 1, t, rot=-1.2)
    hero(c, -60, -13, 150, KNEEL, 1, t)
    dog(c, -170, -13, 70, 1, t, "sit")
    c.restore()

def s_tower_top(c, t, d, K, mood="night"):
    sky(c, t, mood, moon_xy=(200, 110))
    far_city(c, t, 560, mood, spire_x=None)
    water(c, t, 560, mood, seed=42, refl=((1000, (1, 0.8, 0.5), 0.5, 160),))
    spire_lit(c, t, 1000, 560, 1.15, mood)
    eyes_rise(c, t, 560, [80 + i * 85 for i in range(9)], 30, 10, 1.0, s=10, seed=4, body=0.4)
    c.set_source_rgb(0.1, 0.09, 0.13); c.rectangle(-100, 520, 720, 300); c.fill()
    hero(c, 300, 520, 160, SIT, 1, t)
    dog(c, 380, 520, 70, 1, t, "sit")
    hale(c, 200, 520, 150, SIT, 1, t)

def s_binoc_hale(c, t, d, K):
    s_tower_top(c, t, d, K)
    j = hale(c, 200, 520, 150, P(lean=-0.05, a1=(2.2, 1.4), a2=(2.0, 1.5)), -1 if t > d * 0.6 else 1, t)

def s_bino_view(c, t, d, K, fig_k=None, look=0.0):
    binoculars(c, t, lambda cc: clock_bino(cc, t, seg(t, 0.4, 1.4) if fig_k is None else fig_k, look))

def s_bino_look(c, t, d, K):
    s_bino_view(c, t, d, K, 1.0, seg(t, K.vs(0) + 1.0, K.vs(0) + 1.4) if K.v else 1.0)

def s_end(c, t, d, K):
    end_card(c, t, d, "WHO RINGS THE BELL?", "NEXT: EPISODE 4", "THE CLOCK TOWER")

def td_cam(z0, z1, c0, c1=None): return dict(z=(z0, z1), c0=c0, c1=c1 or c0, free=True)
WIDE = dict(z=(0.62, 0.62), c0=(640, 330), free=True)
AMB_DAYW = dict(water=0.5, wind=0.7)
AMB_NIGHTW = dict(water=0.5, wind=0.9, deep=0.3)

BEATS = [
    # ---- COLD OPEN ----
    B(s_cold_wide, "The Harbor Bridge is the only road left to the Spire.", fadein=0.8, mus="dread", amb=AMB_DAYW,
      cam=dict(z=(0.62, 0.8), c0=(560, 330), c1=(200, 250), free=True), chapter="The bridge", hud=dict(water=6, flares=2)),
    B(s_cold_deck, "By midnight, the water will be over the road.", cam=dict(z=(1.0, 1.08)), sfx=[(0.3, "plop", dict(g=0.12))]),
    B(s_cold_cable, "So you won't walk the road. You'll walk the cables. Three hundred feet up.", cam=dict(z=(1.0, 1.1)),
      sfx=[(0.0, "steps", dict(dur=5, rate=1.6, kind="metal", g=0.25))]),
    B(s_cold_below, "And below you, they're waiting for the dark.", hud=None, sfx=[(0.2, "eyes", dict(g=0.6)), (0.4, "braam", dict(g=0.35, dur=3))]),
    B(s_title, None, dur=4.3, cam=None, mus="silence", vig=0.3, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=196))]),
    # ---- THE OFFER ----
    B(s_beam_roof, "That morning, the Spire's light lands on Hale's roof like a hand.", mus="mystery", amb=dict(water=0.4, wind=0.4, room=0.2),
      fadein=0.5, chapter="The offer", sfx=[(0.3, "riser", dict(dur=2, g=0.2))]),
    B(s_radio_purple, [("RADIO", "Hale. We see you.")], lead=0.6, sfx=[(0.3, "click", dict(g=0.4)), (0.3, "static", dict(dur=3, g=0.1))]),
    B(s_radio_purple, [("RADIO", "You can come to the Spire. Bring the dog.")], lead=0.3, sfx=[(0.0, "static", dict(dur=4, g=0.1))]),
    B(s_radio_purple, [("RADIO", "Not the other one.")], lead=0.7, min=3.6, sfx=[(0.0, "static", dict(dur=3, g=0.1)), ("ve+0.3", "click", dict(g=0.4))],
      cam=dict(z=(1.0, 1.2))),
    B(s_hale_two, "Hale looks at the radio. Then at you. Then he switches it off.", sfx=[("ve-0.4", "click", dict(g=0.4))]),
    B(s_you_face, "The other one. That's you.", mus="dread", sfx=[(0.2, "heart", dict(dur=3, bpm=70, g=0.35))]),
    B(s_hale_two, [("HALE", "Well. That's rude.")], lead=0.6, mus="tender"),
    B(s_hale_face, [("HALE", "We go together. Or we don't go at all.")], lead=0.4),
    B(s_beam_roof, "The light snaps off. As if the Spire heard him.", sfx=[("v+0.1", "click", dict(g=0.4))], cam=dict(z=(1.0, 1.05))),
    B(s_radar_feet, ["Radar looks at you for a long time.", "Then he walks over.", "And lies down on your feet."], mus="tender"),
    # ---- PREP ----
    B(s_pack, "Hale packs what he can carry. A coil of rope. His two flares. And a strange little flashlight.", amb=dict(water=0.4, wind=0.5),
      chapter="The purple torch", hud=dict(water=6, flares=2), sfx=[(0.6, "knock", dict(g=0.2)), (2.0, "knock", dict(g=0.2, seed=2))]),
    B(s_uv, [("HALE", "Ultraviolet. For checking my tomato leaves. It glows purple.")], lead=0.4, sfx=[(0.6, "click", dict(g=0.4))], hud=None),
    B(s_uv, [("HALE", "Old batteries, though. Don't ask it for miracles.")], lead=0.3),
    B(s_gen_leave, "The generator can't come. Hale leaves the grow lights running for his tomatoes.", sfx=[(0.0, "static", dict(dur=0.1, g=0.0))]),
    B(s_gen_leave, [("HALE", "Somebody in this city should have a nice night.")], lead=0.3),
    # ---- TRAVEL ----
    B(s_note, "On the greenhouse door, he leaves a note.", cam=dict(z=(1.0, 1.1))),
    B(s_note, [("HALE", "In case anyone needs tomatoes.")], lead=0.4, cam=dict(z=(1.1, 1.15))),
    B(s_raft_day, "You paddle. Hale gives directions. And complains about the raft.", mus="hope", amb=dict(water=0.8, wind=0.5), chapter="The crossing",
      sfx=[(0.4, "paddle", dict(g=0.3, seed=31)), (1.7, "paddle", dict(g=0.3, seed=32)), (3.0, "paddle", dict(g=0.3, seed=33))]),
    B(s_raft_day, [("HALE", "Who built this thing?")], lead=0.3, sfx=[(0.4, "paddle", dict(g=0.3, seed=34))]),
    B(s_raft_day, "You tell him you did.", min=3.0, sfx=[(0.4, "paddle", dict(g=0.3, seed=35))]),
    B(s_raft_day, [("HALE", "Hm. It shows.")], lead=0.5, min=3.2),
    B(s_old_pass, "On the way, you pass your old building. Only the water tank and the antenna stick out now.", mus="tender",
      sfx=[(0.4, "paddle", dict(g=0.3, seed=36)), (1.8, "paddle", dict(g=0.3, seed=37))]),
    B(s_old_pass, "Radar watches it go by. He doesn't bark.", cam=dict(z=(1.1, 1.25), c0=(280, 420))),
    B(s_raft_day, [("HALE", "My wife used to say I loved that gate more than her.")], lead=0.4),
    B(s_raft_day, [("HALE", "She was wrong. Mostly.")], lead=0.4, min=3.4, sfx=[(0.6, "paddle", dict(g=0.25, seed=38))]),
    B(s_td_bridge, "At noon, the bridge comes into view. Two huge towers standing in the sea.", cam=td_cam(0.5, 0.6, (3200, 1600), (3600, 1550))),
    B(s_bridge_day, "The road is still above the water. Barely. Maybe one floor of air left.", cam=WIDE, mus="mystery"),
    B(s_onto_deck, "You tie up the raft and climb onto the road.", cam=dict(z=(1.6, 1.8), c0=(80, 470), c1=(100, 480), free=True),
      sfx=[(0.6, "steps", dict(dur=2, rate=2, g=0.3))]),
    B(s_deck_walk, "It's full of cars. Left exactly where they stopped, six nights ago.", amb=AMB_DAYW,
      sfx=[(0.0, "steps", dict(dur=6, rate=1.8, g=0.25))]),
    B(s_doors_open, "Doors open. Keys still in. Like everyone stepped out for a minute, and never came back.", sfx=[(0.5, "tick", dict(g=0.15, f=4000))]),
    B(s_radar_shadow, "Radar won't go near the shadows under the cars.", sfx=[(1.0, "growl", dict(dur=2, g=0.35))]),
    B(s_car_radio, ["In one car, the radio is still on.", "Very quietly. The same message."], sfx=[(0.0, "static", dict(dur=7, g=0.06))]),
    B(s_car_radio, [("RADIO", "...come to the Spire... the water stops at the Spire...")], lead=0.4, sfx=[(0.0, "static", dict(dur=6, g=0.08))]),
    B(s_deck_walk, [("HALE", "Smart dog. Stay in the sun, boy.")], lead=0.4),
    # ---- THE GAP ----
    B(s_walk_hour, "You walk for an hour. With every step, the Spire gets bigger.", mus="tension", amb=AMB_DAYW, cam=WIDE,
      chapter="The gap", sfx=[(0.0, "steps", dict(dur=6, rate=1.6, g=0.2))]),
    B(s_gap, "Then the road just... ends.", cam=dict(z=(0.9, 1.1), c0=(640, 420), c1=(640, 470), free=True), min=3.6,
      sfx=[("v+1.3", "sting", dict(g=0.25, chord=[110, 116.5, 164.8]))]),
    B(s_gap_close, "A whole section of the bridge has fallen into the sea. Thirty meters of nothing.", cam=dict(z=(1.0, 1.1))),
    B(s_look_up, [("HALE", "There's a maintenance walkway on the main cable. Up and over the tower.")], lead=0.4, cam=dict(z=(0.85, 0.75), c0=(900, 330), free=True)),
    B(s_path_over, "Up the cable. Over the top of the tower. And down the other side.", cam=dict(z=(0.75, 0.75), c0=(800, 320), free=True)),
    B(s_cane, ["Hale looks at his cane.", "Then at the cable.", "Then at you."], cam=dict(z=(1.0, 1.1)), mus="tender"),
    B(s_cane, [("HALE", "I'll go first. If I'm slow, you push.")], lead=0.4),
    B(s_climb_start, "You start climbing just as the sun touches the sea.", mus="tension", cam=dict(z=(1.2, 1.4), c0=(1100, 330), c1=(1080, 300), free=True),
      sfx=[(0.3, "steps", dict(dur=5, rate=1.4, kind="metal", g=0.3))]),
    # ---- NIGHT ON THE CABLE ----
    B(s_rail, "The walkway is narrow. One hand on the rail. One step at a time.", cam=dict(z=(1.05, 1.15)),
      sfx=[(0.0, "steps", dict(dur=5, rate=1.3, kind="metal", g=0.3)), (0.0, "whoosh", dict(dur=4, g=0.15, lo=100, hi=500))]),
    B(s_rail, [("HALE", "Don't look down. I looked down. Don't.")], lead=0.4, cam=dict(z=(1.15, 1.2))),
    B(s_halfway_dark, "Halfway up, the sun goes down.", amb=AMB_NIGHTW, mus="dread", chapter="Night on the cable", cam=WIDE),
    B(lambda c, t, d, K: s_halfway_dark(c, t, d, K, eyes=1.0, deck_eyes=seg(t, 0.5, 2.5)),
      "Below you, the eyes gather. In the shadows of the towers. In the dark under the cars.", cam=WIDE, sfx=[(0.5, "eyes", dict(g=0.45))]),
    B(lambda c, t, d, K: s_halfway_dark(c, t, d, K, eyes=1.0, deck_eyes=1.0, climbers=seg(t, 0.4, d)),
      "And then they climb up onto the road you just walked.", cam=dict(z=(0.8, 0.95), c0=(1100, 420), free=True),
      sfx=[(0.6, "steps", dict(dur=4, rate=1.1, kind="wet", g=0.25))]),
    B(lambda c, t, d, K: s_halfway_dark(c, t, d, K, eyes=1.0, deck_eyes=1.0, climbers=1.0, flare=t > K.vs(0) + 1.0),
      "You strike your first flare.", hud=dict(water=6, flares=1), flare_pulse="v+1.0", cam=dict(z=(0.95, 1.1), c0=(1080, 300), free=True),
      sfx=[("v+0.75", "ignite", dict(g=0.6)), ("v+1.0", "hiss", dict(dur=3, g=0.4))], flash=["v+1.0"]),
    B(s_reach, "At the edge of the light, one of them reaches out a hand. It pulls back. Then reaches again. A little further.",
      sfx=[(0.0, "hiss", dict(dur=9, g=0.3, seed=21))], cam=dict(z=(1.0, 1.15), c0=(760, 420))),
    B(s_halfway_dark, [("HALE", "They didn't do that last night.")], lead=0.4, sfx=[(0.0, "hiss", dict(dur=4, g=0.25, seed=22))],
      cam=dict(z=(1.4, 1.5), c0=(1060, 260), free=True)),
    B(lambda c, t, d, K: s_reach(c, t + 4, d, K), "Rule six. They learn.", plate=("RULE 6", "THEY LEARN"), cam=None,
      sfx=[(0.05, "impact", dict(g=0.45, size=0.6))]),
    B(s_wait_shadow, "They're not afraid of the flare anymore. They're just waiting for it to burn out.",
      sfx=[(0.0, "hiss", dict(dur=7, g=0.25, seed=23))]),
    # ---- RADAR FALLS ----
    B(s_dark_shape, "The flare only reaches so far. Past it, the whole bridge is a black shape full of red eyes.", cam=WIDE,
      sfx=[(0.0, "hiss", dict(dur=7, g=0.25, seed=25)), (1.0, "eyes", dict(g=0.3))]),
    B(s_wind, "Near the top of the tower, the wind picks up.", amb=dict(water=0.4, wind=1.0, deep=0.3), chapter="Radar falls",
      sfx=[(0.0, "whoosh", dict(dur=3, g=0.3, lo=100, hi=600))]),
    B(s_slip, "Radar slips.", min=2.4, mus="panic", sfx=[(0.4, "whimper", dict(g=0.4)), (0.4, "whoosh", dict(g=0.4, dur=0.8))]),
    B(s_radar_alone, "He lands on the road below. In the dark. Alone.", sfx=[(0.1, "thump", dict(g=0.4, f=80)), (0.9, "whimper", dict(g=0.3))]),
    B(s_radar_alone, "And the shapes between the cars all turn toward him.", sfx=[(0.3, "eyes", dict(g=0.4))], cam=dict(z=(1.0, 1.15), c0=(640, 520))),
    B(s_decide, "You don't think. You go down.", min=3.0, sfx=[(0.1, "heart", dict(dur=3, bpm=120, g=0.5))]),
    B(s_halfway_dark, [("HALE", "Take the torch! Go!")], lead=0.2, cam=dict(z=(1.4, 1.5), c0=(1060, 260), free=True)),
    B(s_slide, "You slide down a suspender cable so fast it burns your hands.", cam=dict(z=(1.0, 1.1), c0=(1100, 320), c1=(1140, 420), free=True),
      sfx=[(0.3, "whoosh", dict(dur=1.6, g=0.35, lo=800, hi=5000)), ("e-0.4", "thump", dict(g=0.4, f=70))]),
    B(s_uv_sweep, "The purple beam cuts through the dark. Wherever it lands, they fold back like paper.", sfx=[(0.1, "click", dict(g=0.4))]),
    B(s_reunion, "Radar runs to you so fast he knocks you flat.", mus="tender", sfx=[(0.5, "bark", dict(g=0.35)), (1.2, "thump", dict(g=0.35, f=80))]),
    B(s_torch_flicker, "Then the torch flickers.", mus="dread", min=3.0, sfx=[(0.3, "static", dict(dur=1.5, g=0.15))]),
    B(lambda c, t, d, K: s_torch_flicker(c, t, d, K, die=True), "And dies.", min=2.8, sfx=[("v+0.3", "click", dict(g=0.4))]),
    B(s_footsteps, "In the dark, all around you, comes the sound of wet footsteps.", mus="silence",
      sfx=[(0.2, "steps", dict(dur=5, rate=2.5, kind="wet", g=0.4)), (0.5, "heart", dict(dur=5, bpm=110, g=0.5))]),
    B(s_look_up_shout, [("HALE", "Look up!")], lead=0.2, min=2.4, cam=dict(z=(0.9, 1.0), c0=(1100, 330), free=True)),
    B(s_drop_flare, ["Hale strikes the last flare.", "And drops it."], hud=dict(water=6, flares=0), flare_pulse="v0+0.6",
      cam=dict(z=(0.9, 0.95), c0=(1100, 330), free=True), sfx=[("v0+0.3", "ignite", dict(g=0.6)), ("v1", "whoosh", dict(g=0.4, dur=1.2))]),
    B(s_star, "It lands at your feet like a falling star.", mus="hope", sfx=[(0.1, "impact", dict(g=0.4, size=0.5)), (0.2, "hiss", dict(dur=6, g=0.4, seed=24))]),
    B(s_rope_pull, "Hale throws down the rope. You tie it around you and Radar. And he pulls.", cam=dict(z=(1.0, 1.1), c0=(1100, 330), free=True),
      sfx=[(0.3, "whoosh", dict(g=0.2, dur=0.6))]),
    B(s_rope_pull, "An old man with a cane, pulling you up the side of a bridge.", cam=dict(z=(1.2, 1.3), c0=(1080, 290), free=True)),
    B(s_rope_pull, [("HALE", "Don't... help... too... much.")], lead=0.3, cam=dict(z=(1.3, 1.4), c0=(1070, 270), free=True)),
    # ---- MIDNIGHT ----
    B(s_hands, "Your hands burn from the cable. You don't even feel it.", mus="tender", min=4.0),
    B(s_bell_far3, "And then, far away, the bell begins to ring.", mus="dread", chapter="Midnight on the bridge",
      sfx=[("v+1.0", "bell", dict(g=0.4)), ("v+3.2", "bell", dict(g=0.45))], min=5.0),
    B(s_flood_deck, "On the twelfth ring, the water comes over the road.", hud=dict(water=7, flares=0), cam=WIDE,
      sfx=[("v+0", "surge", dict(dur=1.8, g=0.85)), ("v+1.2", "impact", dict(g=0.6))], shake=[("v+1.1", 7, 0.7)]),
    B(lambda c, t, d, K: s_flood_deck(c, t + 3, d, K), ["The cars float.", "Then they don't."], cam=dict(z=(0.9, 1.0), c0=(1100, 420), free=True),
      sfx=[("v0", "bubbles", dict(dur=1.5, g=0.25)), ("v1", "bubbles", dict(dur=2, g=0.3))]),
    B(s_flare_sinks, "Your falling star goes under with them. A red glow, sinking into the black.", sfx=[(0.3, "bubbles", dict(dur=3, g=0.2))]),
    B(s_collapse, "You climb back onto the walkway. Hale is lying on his back, breathing like he just ran a marathon.", mus="tender",
      amb=dict(water=0.4, wind=0.8)),
    B(s_collapse, [("HALE", "Seven floors. I hate this city.")], lead=0.4),
    # ---- THE TOWER TOP ----
    B(s_tower_top, "You climb to the top of the tower. From here, the Spire is so close you can see the lights in its windows.", mus="mystery",
      chapter="The tower", hud=None),
    B(s_tower_top, "Every window. Every floor. All of them on.", cam=dict(z=(1.0, 1.35), c0=(640, 360), c1=(1000, 340))),
    B(s_tower_top, [("HALE", "Electricity. They've had power this whole time.")], lead=0.4),
    B(s_tower_top, [("HALE", "And they turn the searchlight off on people like us.")], lead=0.3, mus="dread"),
    # ---- HOOK ----
    B(s_rest, "Radar falls asleep between you. For a while, nobody says anything.", mus="tender"),
    B(s_rest, [("HALE", "Three nights ago, I was alone on a roof, talking to tomatoes.")], lead=0.5),
    B(s_rest, [("HALE", "This is better.")], lead=0.4, min=3.2),
    B(s_binoc_hale, "Hale pulls out an old pair of binoculars. He looks at the Spire. Then he turns. Toward the clock tower.",
      chapter="The bell", sfx=[(0.4, "knock", dict(g=0.12))]),
    B(s_bino_view, "At the top of the clock tower, there's a light.", sfx=[(0.3, "sting", dict(g=0.2, chord=[146.8, 174.6, 220]))]),
    B(lambda c, t, d, K: s_bino_view(c, t, d, K, 1.0), "A lantern. And someone holding it.", cam=dict(z=(1.0, 1.2))),
    B(lambda c, t, d, K: s_bino_view(c, t, d, K, 1.0), [("HALE", "The bell isn't automatic.")], lead=0.4, cam=dict(z=(1.2, 1.25))),
    B(lambda c, t, d, K: s_bino_view(c, t, d, K, 1.0), [("HALE", "Somebody rings it. By hand. Every night.")], lead=0.3,
      cam=dict(z=(1.25, 1.3)), sfx=[("ve+0.2", "bell", dict(g=0.2, f=196))]),
    B(lambda c, t, d, K: s_bino_view(c, t, d, K, 1.0), "You think about the first night. The bell. The water jumping on exactly the twelfth ring.",
      cam=dict(z=(1.3, 1.3))),
    B(lambda c, t, d, K: s_bino_view(c, t, d, K, 1.0), [("HALE", "If somebody rings it... then somebody could stop.")], lead=0.4, cam=dict(z=(1.3, 1.3))),
    B(s_bino_look, "And whoever it is... is looking straight back at you.", min=5.0, fadeout=0.8, cam=dict(z=(1.3, 1.6)),
      sfx=[("v+1.0", "eyes", dict(g=0.4)), ("ve+0.3", "impact", dict(g=0.55))]),
    B(s_end, "Episode four. The Clock Tower.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=196))], fadeout=1.0, cap=False),
]

# ---------------- thumbnails ----------------
def thumb1(c):
    t = 1.0
    z = 1.2; cx, cy = 980, 285
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    bridge_set(c, t, "night", 565, eyes=1.0, deck_eyes=1.0, lights=[(1075, cable_y(1075) - 50, 300, FLARE, 1.0)])
    on_cable(c, 1040, t, "hale", 64, face=-1, pose=STAND)
    on_cable(c, 1085, t, "you", 68, face=-1, pose=HOLDUP, flare="lit")
    on_cable(c, 1125, t, "dog", 62, face=-1)
    for i, x in enumerate((760, 880, 1180, 1300)): climber(c, x, DY, 70, STAND, -1 if x > 1075 else 1, t)
    c.restore()
    vignette(c, 0.55)
    text(c, "300 FEET UP", 300, 130, 66, WHITE, 1.0)
    text(c, "NO WAY BACK", 300, 210, 56, RED, 1.0)

def thumb2(c):
    t = 1.0
    deck_close(c, t, "night", uv=(560, 470, -0.1, 1.0), climbers=1.0, seed=8)
    hero(c, 500, 640, 200, P(lean=0.1, a1=(1.6, 0.1), a2=(0.2, 0.2)), 1, t, radar=True)
    vignette(c, 0.5)
    text(c, "THEY", 1000, 150, 90, WHITE, 1.0)
    text(c, "LEARN", 1000, 250, 90, RED, 1.0)

def thumb3(c):
    t = 1.0
    binoculars(c, t, lambda cc: clock_bino(cc, t, 1.0, 1.0))
    text(c, "WHO RINGS", 640, 110, 70, WHITE, 1.0)
    text(c, "THE BELL?", 640, 680, 70, GOLD, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Episode 3 — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. The Only Way Across Was The Cable (34 chars)  ← recommended
2. The Bridge | The Waterline Ep. 3
3. They Stopped Being Afraid Of The Light

Playlist: **The Waterline | Episode 3**

## Description
The Spire finally answers: Hale can come, and so can the dog. "Not the other one."

So the three of you go together, across the Harbor Bridge, with two flares, a purple torch with old batteries, and a broken road. The only way over is the main cable, three hundred feet above the water, and night is coming.

Rule six: they learn.

Who rings the bell? Tell us your theory in the comments.

Chapters
{ch}

Previously: Episode 2, Something In The Water Is Copying Voices. Next: Episode 4, The Clock Tower.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, flood survival, bridge survival, survival story animated, stick figure animation, dark survival story, animated horror story, the waterline, stickman series, plot twist animation

## Pinned comment
"Not the other one." Why doesn't the Spire want you? And who has been ringing the clock tower bell by hand every midnight?

## Thumbnails (in this folder)
- thumb1: the three on the cable with a lit flare, red-eyed climbers on the road below. Text "300 FEET UP / NO WAY BACK". Recommended main.
- thumb2: you and Radar on the dark road with the purple torch, shapes all around. Text "THEY / LEARN".
- thumb3: binocular view of the clock tower with a lantern-holder. Text "WHO RINGS / THE BELL?".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
