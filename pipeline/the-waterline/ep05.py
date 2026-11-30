# THE WATERLINE - Episode 5: "The Spire"
from common import *
from core import B
from ep02 import hale, PURPLE, HALE_RIM
from ep03 import spire_lit
from ep04 import wren, belfry, belfry_group, lantern_draw, lifeboat, sky_flare, cafe_flashback, LANT, WREN_RIM, s_hale_close, s_wren_close

EP = dict(num=5, file="WL05_The_Spire", title="The Tower Kept The Light For Itself", card="THE SPIRE")
VOICES = {"HALE": ("bm_george", 0.9, "narrator", "HALE"), "WREN": ("bf_emma", 0.92, "narrator", "WREN"),
          "HALE_R": ("bm_george", 0.92, "radio", "HALE (RADIO)"), "VANE": ("am_onyx", 0.9, "narrator", "VANE"),
          "JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "GUARD": ("am_eric", 1.0, "narrator", "GUARD")}
YS = 170; DS = 80
COAT = (1.0, 0.82, 0.22)
VANE_RIM = (0.92, 0.92, 0.98)
JUNE_RIM = (0.4, 0.9, 0.85)

# ---------------- characters & sets ----------------
def guard(c, x, gy, s, pose, face=1, t=0.0, lamp=True):
    j = fig(c, x, gy, s, pose, face, rim=COAT, rimw=0.9, cap=True)
    if lamp:
        hx, hy = j["head"]
        glow(c, hx + face * j["r"], hy, s * 0.5, (1, 0.95, 0.8), 0.5)
    return j

def vane(c, x, gy, s, pose, face=1, t=0.0):
    j = fig(c, x, gy, s * 1.08, pose, face, rim=VANE_RIM, rimw=0.8)
    nx, ny = j["neck"]
    c.set_source_rgb(0.75, 0.1, 0.12)
    c.move_to(nx - 3, ny + 2); c.line_to(nx + 3, ny + 2); c.line_to(nx + face * 2, ny + s * 0.14); c.close_path(); c.fill()
    return j

def june(c, x, gy, s, pose, face=1, t=0.0, tablet=True):
    j = fig(c, x, gy, s * 0.95, pose, face, rim=JUNE_RIM, rimw=0.8, glasses=True)
    if tablet:
        hx, hy = j["hand1"]
        glow(c, hx, hy, s * 0.35, (0.5, 0.9, 1.0), 0.4)
        c.set_source_rgb(0.6, 0.95, 1.0); c.rectangle(hx - s * 0.06, hy - s * 0.08, s * 0.12, s * 0.09); c.fill()
    return j

def thermal(c, t, blobs, label="THERMAL CAM 04", scan=True):
    """blobs: list of (x, y, w, h, temp 0..1). temp<0.3 renders blue/cold."""
    c.set_source_rgb(0.02, 0.03, 0.18); c.paint()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.05, 0.05, 0.3); g.add_color_stop_rgb(1, 0.0, 0.02, 0.12)
    c.set_source(g); c.paint()
    for (x, y, w, h, tmp) in blobs:
        if w < 0.5 or h < 0.5: continue
        col = (0.1, 0.35, 0.9) if tmp < 0.3 else ((1.0, 0.85, 0.2) if tmp < 0.8 else (1.0, 0.95, 0.85))
        c.save(); c.translate(x, y); c.scale(w, h)
        gg = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
        if tmp < 0.3:
            gg.add_color_stop_rgba(0, 0.15, 0.45, 1.0, 0.9); gg.add_color_stop_rgba(1, 0.05, 0.1, 0.5, 0)
        else:
            gg.add_color_stop_rgba(0, 1, 1, 0.9, 1); gg.add_color_stop_rgba(0.35, 1, 0.75, 0.15, 0.95)
            gg.add_color_stop_rgba(0.7, 0.9, 0.2, 0.1, 0.7); gg.add_color_stop_rgba(1, 0.4, 0.0, 0.4, 0)
        c.set_source(gg); c.arc(0, 0, 1, 0, 2 * PI); c.fill(); c.restore()
    if scan:
        c.set_source_rgba(1, 1, 1, 0.04)
        for y in range(0, H, 4): c.rectangle(0, y, W, 1); c.fill()
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(2)
    for (x, y) in ((40, 40), (W - 40, 40), (40, H - 40), (W - 40, H - 40)):
        c.move_to(x, y); c.line_to(x + (30 if x < W / 2 else -30), y); c.move_to(x, y); c.line_to(x, y + (30 if y < H / 2 else -30)); c.stroke()
    text(c, label, 70, 80, 20, (1, 1, 1), 0.85, center=False, shadow=False, spacing=3)
    text(c, "REC", W - 140, 80, 20, (1, 0.3, 0.3), 0.6 + 0.4 * (int(t * 2) % 2), center=False, shadow=False)

def boat_blobs(t, you_temp=0.1, x0=640, y0=420, s=1.0):
    return [(x0 - 150 * s, y0 + 90 * s, 300 * s, 30 * s, 0.35),       # boat
            (x0 - 60 * s, y0, 34 * s, 90 * s, 0.9),                    # Hale
            (x0 + 40 * s, y0 + 10, 30 * s, 80 * s, 0.9 if you_temp > 0.5 else you_temp),  # you
            (x0 + 120 * s, y0 + 55 * s, 34 * s, 22 * s, 0.85)]         # Radar

def spire_base(c, t, mood="day", wy=560, ring=0.0, dock=True, guards=0, lamps_on=None):
    sky(c, t, mood, moon_xy=(1150, 100) if mood == "night" else None)
    far_city(c, t, wy, mood, spire_x=None)
    col = mixc(MOODS[mood]["bld"], (0.35, 0.33, 0.42), 0.25)
    c.set_source_rgb(*col); c.move_to(360, wy + 50); c.line_to(470, -200); c.line_to(810, -200); c.line_to(920, wy + 50); c.close_path(); c.fill()
    rng = random.Random(5)
    for y in range(-180, wy, 26):
        w_ = lerp(170, 280, (y + 200) / (wy + 250))
        for k in range(9):
            if rng.random() < 0.75:
                c.set_source_rgba(1, 0.82, 0.5, 0.85 if mood != "day" else 0.35)
                c.rectangle(640 - w_ + 14 + k * (2 * w_ - 28) / 8.0 - 5, y, 10, 12); c.fill()
    refl = [(640, (1, 0.85, 0.5), 0.6, 300)] if ring > 0 else []
    water(c, t, wy, mood, refl=refl, seed=71)
    if ring > 0:
        for k in range(8):
            lx = 380 + k * 75; glow(c, lx, wy - 10, 180, (1, 0.9, 0.6), 0.25 * ring)
            c.set_source_rgba(1, 0.95, 0.8, ring); c.arc(lx, wy - 12, 6, 0, 2 * PI); c.fill()
    if dock:
        c.set_source_rgb(0.18, 0.17, 0.22); c.rectangle(300, wy - 40, 680, 18); c.fill()
        for k in range(6): c.rectangle(320 + k * 128, wy - 40, 10, 60); c.fill()
    for i in range(guards):
        guard(c, 420 + i * 150, wy - 40, 70, STAND, 1 if i < guards / 2 else -1, t)
    return wy - 40

def control_room(c, t, graph=0.0, footage=None, map_=True, glow_k=1.0):
    c.set_source_rgb(0.04, 0.05, 0.07); c.paint()
    for i in range(3):
        for j in range(2):
            x = 120 + i * 360; y = 70 + j * 200
            glow(c, x + 150, y + 80, 260, (0.4, 0.7, 1.0), 0.06 * glow_k)
            c.set_source_rgb(0.08, 0.12, 0.18); c.rectangle(x, y, 300, 170); c.fill()
            c.set_source_rgba(0.5, 0.8, 1.0, 0.25); c.set_line_width(2); c.rectangle(x, y, 300, 170); c.stroke()
            if (i, j) == (0, 0) and map_:
                c.set_source_rgba(0.5, 0.8, 1.0, 0.5)
                for k in range(8):
                    for m in range(5): c.rectangle(x + 14 + k * 35, y + 14 + m * 30, 26, 22); c.fill()
                glow(c, x + 250, y + 40, 30, GOLD, 0.8)
            if (i, j) == (1, 0):
                c.set_source_rgba(0.5, 0.9, 1.0, 0.9); c.set_line_width(3)
                c.move_to(x + 10, y + 150)
                for k in range(7): c.line_to(x + 10 + k * 40, y + 150 - k * 18)
                if graph > 0: c.line_to(x + 10 + 6 * 40 + 30 * graph, y + 150 - 6 * 18 + 30 * graph)
                c.stroke()
                text(c, "WATER LEVEL", x + 150, y + 26, 14, (0.7, 0.9, 1.0), 0.9, shadow=False, spacing=2)
            if (i, j) == (2, 0):
                thermal_mini(c, t, x, y)
    c.set_source_rgb(0.09, 0.1, 0.13); c.rectangle(0, 560, W, 200); c.fill()
    c.set_source_rgb(0.14, 0.16, 0.2); c.rectangle(80, 520, 1120, 40); c.fill()

def thermal_mini(c, t, x, y):
    c.save(); c.rectangle(x, y, 300, 170); c.clip()
    c.set_source_rgb(0.03, 0.05, 0.25); c.rectangle(x, y, 300, 170); c.fill()
    for i in range(6):
        glow(c, x + 30 + i * 45, y + 120 + 10 * math.sin(i), 18, (0.2, 0.5, 1.0), 0.7)
    c.restore()

def footage(c, t, walk_k=0.0, flood=0.6):
    cafe_flashback(c, t, flood)
    c.set_source_rgba(0.5, 0.5, 0.5, 0.35); c.paint()
    if walk_k > 0:
        x = lerp(300, 900, walk_k)
        glow(c, 1000, 260, 260, (0.8, 0.9, 1.0), 0.35 * walk_k)
        fig(c, x, 640, 200, walk(t * 3, 0.25, 0.05), 1, rim=(0.8, 0.8, 0.8), rimw=0.8, pack=True)
    c.set_source_rgba(1, 1, 1, 0.05)
    for y in range(0, H, 3): c.rectangle(0, y, W, 1); c.fill()
    text(c, "HARBOR CAFE  CAM 3", 60, 60, 22, WHITE, 0.85, center=False, shadow=False, spacing=2)
    text(c, "10/14  23:59:0" + str(int(t) % 10), 60, H - 40, 22, WHITE, 0.85, center=False, shadow=False, spacing=2)

# ---- added beats ----
def s_eyes_under_boat(c, t, d, K):
    sky(c, t, "day"); wy = 300
    vgrad(c, [(0, (0.35, 0.35, 0.47)), (1, (0.45, 0.43, 0.55))], 0, wy)
    water(c, t, wy, "day", seed=78, alpha=0.9)
    lifeboat(c, 640, wy, 1.5)
    for i in range(10):
        x = 640 + 380 * math.cos(i * 0.63 + t * 0.15); y = wy + 140 + 120 * math.sin(i * 1.3)
        under_eyes(c, x, y, 14, t, 0.8, i, 0.6)

def s_elevator(c, t, d, K):
    c.set_source_rgb(0.12, 0.12, 0.14); c.paint()
    c.set_source_rgb(0.2, 0.2, 0.23); c.rectangle(340, 60, 600, 560); c.fill()
    c.set_source_rgba(1, 0.9, 0.7, 0.15); c.rectangle(340, 60, 600, 40); c.fill()
    fl = 9 + int(21 * clamp(t / d))
    text(c, str(fl), 640, 92, 26, (1, 0.6, 0.3), 1.0, shadow=False)
    hero(c, 520, 600, 200, STAND, 1, t)
    dog(c, 620, 600, 80, 1, t, "sit" if int(t * 3) % 2 else "growl")
    vane(c, 820, 600, 200, STAND, -1, t)

def s_yellow(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.05); c.paint()
    water(c, t, 120, "storm", seed=79, alpha=0.95)
    k = seg(t, 0.6, 2.4)
    glow(c, 900, 380, 200, (1, 0.85, 0.2), 0.3 * k)
    c.set_source_rgba(1, 0.85, 0.2, 0.7 * k); c.save(); c.translate(900, 380); c.scale(0.6, 1); c.arc(0, 0, 40, 0, 2 * PI); c.restore(); c.fill()
    tint(c, (0.4, 0.4, 0.5), 0.2)

# ---------------- shots ----------------
def s_c_thermal(c, t, d, K):
    thermal(c, t, boat_blobs(t, 0.1, 640 - 30 * t, 430))
    a = seg(t, K.vs(1) - 0.2, K.vs(1) + 0.4) if len(K.v) > 1 else 0
    c.set_source_rgba(1, 1, 1, 0.9 * a); c.set_line_width(2); c.rectangle(640 - 30 * t + 10, 380, 60, 120); c.stroke()

def s_c_cold(c, t, d, K):
    thermal(c, t, boat_blobs(t, 0.1, 560, 430, 1.6))
    c.set_source_rgba(0.6, 0.8, 1.0, 0.9); c.set_line_width(3); c.rectangle(600, 330, 110, 200); c.stroke()
    text(c, "TEMP: 11°C", 660, 560, 24, (0.5, 0.8, 1.0), seg(t, 0.4, 0.8), shadow=False)

def s_title(c, t, d, K):
    title_card(c, t, d, ep="EPISODE 5", name=EP["card"])

def s_belfry_dawn(c, t, d, K):
    belfry_group(c, t, wren_pose=SIT, hale_pose=SIT)

def s_lantern_low(c, t, d, K):
    c.set_source_rgb(0.06, 0.05, 0.05); c.paint()
    lantern_draw(c, 640, 380, 60, t, 0.6 + 0.4 * (math.sin(t * 7) > -0.6))

def s_plan(c, t, d, K):
    belfry_group(c, t, wren_pose=SIT, hale_pose=SIT, hero_pose=P(a1=(1.4, 0.6), a2=(0.2, 0.2)))

def s_boat_go(c, t, d, K, mood="day", spire_k=0.0):
    sky(c, t, mood); wy = 500
    far_city(c, t, wy, mood, off=t * 10, spire_x=None)
    spire_lit(c, t, lerp(1000, 900, spire_k), wy, lerp(0.9, 1.3, spire_k), mood)
    water(c, t, wy, mood, seed=72)
    by = wy + 2 * math.sin(t * 1.5)
    lifeboat(c, 520, by, 1.5)
    top = by - 44
    hero(c, 540, top, 150, mix(PADDLE1, PADDLE2, (math.sin(t * 2.6) + 1) / 2), 1, t)
    dog(c, 680, top, 64, 1, t, "sit")

def s_tower_wave(c, t, d, K):
    sky(c, t, "dawn"); wy = 600
    far_city(c, t, wy, "dawn", spire_x=None)
    clock_tower(c, 470, 760 + 280, 1.0, t, "dawn", 0.0, 8.0)
    water(c, t, wy, "dawn", seed=73)
    wren(c, 470, 780 - 520 + 100, 30, WAVE, 1, t, lantern=False)
    lifeboat(c, 900 + t * 20, wy, 0.6)

def s_spire_near(c, t, d, K):
    spire_base(c, t, "day", 560, ring=0.0, dock=True, guards=0)
    lifeboat(c, lerp(150, 260, t / d), 562, 0.6)

def s_lamps_on(c, t, d, K):
    k = seg(t, 0.3, 1.0)
    spire_base(c, t, "sunset", 560, ring=k, dock=True, guards=3)
    lifeboat(c, 260, 562, 0.6)
    for i in range(3):
        if k > 0: spotlight_beam(c, 420 + i * 150, 520 - 40, 260, 560, 0.25 * k)

def spotlight_beam(c, x0, y0, x1, y1, a):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, 1, 0.95, 0.8, a * 1.6); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
    c.set_source(g); c.move_to(x0, y0 - 4); c.line_to(x1 - 60, y1 - 40); c.line_to(x1 + 60, y1 + 30); c.line_to(x0, y0 + 4); c.close_path(); c.fill()

def s_dock_close(c, t, d, K, light_on_you=1.0, guard_pose=None):
    sky(c, t, "sunset"); wy = 560
    far_city(c, t, wy, "sunset", spire_x=None)
    c.set_source_rgb(0.2, 0.19, 0.25); c.rectangle(-100, 380, W + 200, 600); c.fill()
    water(c, t, wy, "sunset", seed=74)
    c.set_source_rgb(0.15, 0.14, 0.19); c.rectangle(600, 440, 800, 24); c.fill()
    guard(c, 820, 440, 180, guard_pose or P(a1=(1.5, 0.1), a2=(0.2, 0.2)), -1, t)
    guard(c, 1000, 440, 180, P(a1=(1.4, 0.2), a2=(0.2, 0.2)), -1, t)
    lifeboat(c, 340, wy, 1.4)
    top = wy - 40
    hero(c, 360, top, 170, P(a1=(2.7, 0.3), a2=(2.6, 0.4)), 1, t)
    dog(c, 230, top, 72, 1, t, "growl")
    if light_on_you > 0: spotlight_beam(c, 780, 360, 380, 520, 0.35 * light_on_you)

def s_scan(c, t, d, K):
    thermal(c, t, boat_blobs(t, 0.1, 640, 420, 1.4), label="DOCK CAM 1")
    a = seg(t, 1.0, 1.6)
    text(c, "NO HEAT SIGNATURE", 640, 640, 26, (0.5, 0.8, 1.0), a, shadow=False, spacing=3)

def s_guard_fear(c, t, d, K):
    s_dock_close(c, t, d, K, 1.0, guard_pose=P(lean=-0.2, a1=(1.6, 0.1), a2=(1.4, 0.2)))

def s_light_fine(c, t, d, K):
    s_dock_close(c, t, d, K, 1.0 + 0.3 * math.sin(t * 6))
    glow(c, 360, 420, 240, (1, 0.95, 0.8), 0.25)

def s_vane_arrives(c, t, d, K):
    sky(c, t, "sunset"); wy = 560
    far_city(c, t, wy, "sunset", spire_x=None)
    c.set_source_rgb(0.2, 0.19, 0.25); c.rectangle(-100, 380, W + 200, 600); c.fill()
    water(c, t, wy, "sunset", seed=74)
    c.set_source_rgb(0.15, 0.14, 0.19); c.rectangle(600, 440, 800, 24); c.fill()
    k = seg(t, 0.4, 2.0)
    vane(c, lerp(1300, 900, k), 440, 190, walk(t * 4) if k < 1 else STAND, -1, t)
    guard(c, 1080, 440, 170, STAND, -1, t)
    lifeboat(c, 340, wy, 1.4)
    top = wy - 40
    hero(c, 360, top, 170, STAND, 1, t)
    dog(c, 230, top, 72, 1, t, "sit")

def s_vane_close(c, t, d, K, mood="sunset"):
    sky(c, t, mood); dark(c, 0.4)
    face_close(c, t, x=640, look=(-0.6, 0.15), light="gold", rimcol=VANE_RIM, blink_at=(2.0, 5.0))
    c.set_source_rgb(0.75, 0.1, 0.12); c.move_to(625, 640); c.line_to(655, 640); c.line_to(640, 760); c.close_path(); c.fill()

def s_vane_mid(c, t, d, K):
    c.save(); c.translate(W / 2, H / 2); z = lerp(1.25, 1.35, t / d); c.scale(z, z); c.translate(-760, -330)
    s_vane_arrives(c, t + 5, d, K)
    c.restore()

def s_radar_hides(c, t, d, K):
    sky(c, t, "sunset"); wy = 560
    far_city(c, t, wy, "sunset", spire_x=None)
    water(c, t, wy, "sunset", seed=74)
    lifeboat(c, 520, wy, 1.6)
    top = wy - 44
    hero(c, 560, top, 180, STAND, 1, t)
    k = seg(t, 0.6, 1.5)
    dog(c, lerp(700, 470, k), top, 80, -1, t, "walk" if 0 < k < 1 else "sit")

def s_vane_dock(c, t, d, K):
    s_vane_arrives(c, t + 5, d, K)

def s_climb_out(c, t, d, K):
    sky(c, t, "night", moon_xy=(1150, 100)); wy = 560
    far_city(c, t, wy, "night", spire_x=None)
    water(c, t, wy, "night", seed=75)
    eyes_rise(c, t, wy, [100 + i * 90 for i in range(13)], 40, 12, 1.0, s=10, seed=8, body=0.5)
    c.set_source_rgb(0.08, 0.07, 0.12); c.rectangle(380, 400, 520, 400); c.fill()
    k = seg(t, 0.6, d - 0.5)
    fig(c, 560, lerp(560 + 100, 400, k), 120, mix(P(a1=(2.9, 0.2), a2=(2.8, 0.2), l1=(0.2, 0.2), l2=(-0.2, 0.2)), STAND, seg(k, 0.8, 1.0)), 1,
        rim=(0.6, 0.7, 0.95), rimw=0.7, pack=True, eyes="white")
    c.set_source_rgba(0.6, 0.7, 1.0, 0.6)
    for i in range(6):
        c.arc(560 + 10 * math.sin(i), lerp(560, 400, k) - 40 + ((t * 80 + i * 20) % 80), 2, 0, 2 * PI); c.fill()
    clock_tower(c, 1100, 900, 0.5, t, "night", pulses(t, [0.2], 1.4), 12.0)
    text(c, "NIGHT 1  -  00:00", 640, 120, 24, WHITE, 0.8, spacing=4)

def s_returners(c, t, d, K):
    sky(c, t, "night", moon_xy=None); wy = 520
    far_city(c, t, wy, "night", spire_x=None)
    water(c, t, wy, "night", seed=76)
    for i in range(4):
        x = 200 + i * 260
        a = seg(t, 0.5 + i * 0.5, 1.2 + i * 0.5)
        fig(c, x, wy - 4, 140, STAND, 1 if i % 2 else -1, rim=(0.6, 0.7, 0.95), rimw=0.7, eyes="white", alpha=a)
        under_eyes(c, x, wy + 60, 12, t, a, i, 0.5)

def s_walk_back(c, t, d, K):
    sky(c, t, "night", moon_xy=None); wy = 520
    far_city(c, t, wy, "night", spire_x=None)
    water(c, t, wy, "night", seed=77)
    k = seg(t, 0.5, d - 0.5)
    c.save(); c.rectangle(-100, -100, W + 200, wy + 100); c.clip()
    fig(c, lerp(500, 700, k), wy - 4 + 200 * k, 150, walk(t * 3, 0.3), 1, rim=(0.6, 0.7, 0.95), rimw=0.7, eyes="red" if k > 0.5 else "white")
    fig(c, lerp(560, 760, k), wy - 4 + 200 * k, 140, walk(t * 3 + 1, 0.3), 1, rim=(0.85, 0.82, 0.9), rimw=0.7)
    c.restore()
    ripples(c, 700, wy + 2, t, d - 1.2, 3, 0.4, 3, 0.25, 150)

def s_bell_q(c, t, d, K):
    s_vane_arrives(c, t + 5, d, K)

def s_radio_hale(c, t, d, K):
    c.set_source_rgb(0.05, 0.04, 0.06); c.paint()
    glow(c, 300, 300, 600, LANT, 0.15)
    radio(c, 640, 560, 4.0, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.0)

def s_june(c, t, d, K):
    s_vane_arrives(c, t + 5, d, K)
    june(c, lerp(1300, 1160, seg(t, 0.2, 1.4)), 440, 170, P(a1=(1.3, 0.8), a2=(0.2, 0.2)), -1, t)

def s_june_close(c, t, d, K):
    c.set_source_rgb(0.04, 0.05, 0.07); c.paint()
    glow(c, 900, 500, 500, (0.5, 0.9, 1.0), 0.18)
    face_close(c, t, x=640, look=(-0.5, 0.2), light="moon", rimcol=JUNE_RIM, blink_at=(1.2, 3.8))
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(5)
    for ex in (640 - 55 - 22, 640 + 55 - 22): c.arc(ex, 410, 32, 0, 2 * PI); c.stroke()

def s_graph(c, t, d, K):
    control_room(c, t, graph=seg(t, 0.8, 2.0))
    c.save(); c.translate(640, 360); c.scale(2.2, 2.2); c.translate(-630, -155)
    control_room(c, t, graph=seg(t, 0.8, 2.0))
    c.restore()

def s_let_in(c, t, d, K):
    sky(c, t, "night", moon_xy=(1150, 100)); wy = 560
    far_city(c, t, wy, "night", spire_x=None)
    c.set_source_rgb(0.2, 0.19, 0.25); c.rectangle(-100, 380, W + 200, 600); c.fill()
    water(c, t, wy, "night", seed=74)
    c.set_source_rgb(0.15, 0.14, 0.19); c.rectangle(200, 440, 1200, 24); c.fill()
    k = seg(t, 0.4, d - 0.4)
    hero(c, lerp(360, 760, k), 440, 170, walk(t * 5) if 0 < k < 1 else STAND, 1, t)
    dog(c, lerp(260, 660, k), 440, 72, 1, t, "walk" if 0 < k < 1 else "sit")
    vane(c, 1000, 440, 180, STAND, -1, t); june(c, 1150, 440, 165, STAND, -1, t)

def s_inside(c, t, d, K):
    control_room(c, t)
    hero(c, 300, 560, 180, STAND, 1, t); dog(c, 200, 560, 70, 1, t, "sit")
    vane(c, 900, 560, 190, STAND, -1, t); june(c, 1060, 560, 170, P(a1=(1.3, 0.8), a2=(0.2, 0.2)), -1, t)

def s_footage(c, t, d, K, wk=None):
    footage(c, t, wk if wk is not None else 0.0, 0.5)

def s_footage_walk(c, t, d, K):
    footage(c, t, seg(t, 0.5, d - 0.5), 0.55)

def s_you_face(c, t, d, K):
    c.set_source_rgb(0.04, 0.05, 0.07); c.paint()
    glow(c, 300, 300, 500, (0.5, 0.8, 1.0), 0.18)
    face_close(c, t, look=(-0.6, 0.0), light="moon", fear=0.4, blink_at=(2.5,))

def s_gate_glow(c, t, d, K):
    footage(c, t, 1.0, 0.55)
    glow(c, 1000, 260, 300, (0.8, 0.9, 1.0), 0.4 + 0.2 * math.sin(t * 3))

def s_end(c, t, d, K):
    end_card(c, t, d, "WHY DID YOU WALK IN?", "NEXT: EPISODE 6", "THE HARBOR")

AMB_TOWER = dict(room=0.6, deep=0.3, water=0.3)
AMB_SEA = dict(water=0.7, wind=0.5)
AMB_CTRL = dict(room=0.5)

BEATS = [
    # ---- COLD OPEN ----
    B(s_c_thermal, ["From the top of the Spire, they can see heat.", "Hale is warm. Radar is warm."], fadein=0.8, mus="dread", amb=AMB_SEA,
      chapter="The camera", sfx=[(0.0, "static", dict(dur=6, g=0.05))]),
    B(s_c_cold, "And you... are the same temperature as the water.", min=4.6, sfx=[("ve+0.1", "eyes", dict(g=0.5)), ("ve+0.2", "braam", dict(g=0.35, dur=3))],
      cam=dict(z=(1.0, 1.3), c0=(640, 400), c1=(655, 430))),
    B(lambda c, t, d, K: s_c_cold(c, t + 3, d, K), "That's why the Spire turned off its light.", cam=dict(z=(1.3, 1.3), c0=(655, 430)), min=3.6),
    B(s_title, None, dur=4.3, cam=None, mus="silence", vig=0.3, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=196))]),
    # ---- BELFRY MORNING ----
    B(s_belfry_dawn, "Nobody sleeps in the belfry. Wren keeps looking at you. Then at the water. Then at you again.", mus="tender",
      amb=AMB_TOWER, fadein=0.5, chapter="The morning after", hud=dict(water=6, flares=2)),
    B(s_wren_close, [("WREN", "Six nights I've been ringing that bell, just to slow it down.")], lead=0.4, hud=None),
    B(s_wren_close, [("WREN", "You rang it once, and the water went backwards.")], lead=0.3),
    B(s_wren_close, [("WREN", "You always tipped too much. At the cafe. I remember that.")], lead=0.5, mus="tender"),
    B(s_belfry_dawn, "You don't remember being kind. But it's nice to hear it.", min=4.0),
    B(s_hale_close, [("HALE", "Then we need the people in the Spire. They have power. Fuel. Radios.")], lead=0.4),
    B(s_lantern_low, "Wren's lantern is low. One more night of oil. Maybe less.", mus="tension", sfx=[(0.5, "static", dict(dur=0.6, g=0.05))]),
    B(s_wren_close, [("WREN", "Someone has to stay and ring it at midnight. If I'm not here, everything goes under.")], lead=0.4),
    B(s_hale_close, [("HALE", "And I can't climb a single stair with this ankle. I'll stay with her.")], lead=0.4),
    B(s_plan, "So it's decided. Hale and Wren keep the bell. You and Radar take the boat to the Spire.", mus="hope"),
    B(s_hale_close, [("HALE", "Bring back fuel. And answers. Mostly fuel.")], lead=0.4),
    B(s_plan, "Hale gives you the radio. He keeps the one in the belfry. Same channel.", sfx=[(0.6, "click", dict(g=0.3))]),
    # ---- THE CROSSING ----
    B(s_tower_wave, "Wren waves from the belfry until you can't see her anymore.", amb=AMB_SEA, mus="tender", chapter="The crossing",
      cam=dict(z=(1.0, 1.1), c0=(560, 360))),
    B(s_boat_go, "It's just you and Radar now. And the quiet.", sfx=[(0.4, "paddle", dict(g=0.3, seed=51)), (1.8, "paddle", dict(g=0.3, seed=52))]),
    B(s_eyes_under_boat, "Under the boat, the eyes follow you. All the way. They never come closer. And they never leave.", mus="mystery",
      sfx=[(0.5, "eyes", dict(g=0.25)), (1.0, "bubbles", dict(dur=2, g=0.15))]),
    B(s_boat_go, "You think about what Wren said. The night the harbor drowned. Table six.",
      sfx=[(0.4, "paddle", dict(g=0.3, seed=53)), (1.8, "paddle", dict(g=0.3, seed=54)), (3.2, "paddle", dict(g=0.3, seed=55))]),
    B(s_boat_go, "You try to remember anything from before the roof. A face. A street. Your own name.", mus="mystery",
      sfx=[(0.4, "paddle", dict(g=0.3, seed=56)), (1.8, "paddle", dict(g=0.3, seed=57))]),
    B(s_boat_go, "There's nothing there. Just water.", min=3.6, cam=dict(z=(1.1, 1.25), c0=(560, 420))),
    B(lambda c, t, d, K: s_boat_go(c, t, d, K, "day", seg(t, 0, d)), "By afternoon, the Spire fills the whole sky.", cam=dict(z=(1.0, 1.1), c0=(800, 300)),
      sfx=[(0.4, "paddle", dict(g=0.3, seed=58))]),
    B(s_spire_near, "Up close, it's even bigger. Forty floors. A dock around the ninth. And every window lit.", chapter="The Spire",
      cam=dict(z=(1.0, 1.1), c0=(640, 300), c1=(640, 360))),
    B(s_lamps_on, "As the sun goes down, a ring of lamps switches on all around the base. The water inside the ring is gold.", mus="hope",
      sfx=[(0.3, "click", dict(g=0.3)), (0.5, "click", dict(g=0.3)), (0.7, "click", dict(g=0.3)), (0.9, "sting", dict(g=0.2, chord=[261.6, 329.6, 392]))]),
    B(s_lamps_on, "Not one red eye inside it. Not one.", cam=dict(z=(1.1, 1.3), c0=(640, 520))),
    # ---- THE DOCK ----
    B(s_lamps_on, "Radar barks once at the lights. Like he's saying hello to somewhere he knows.", cam=dict(z=(1.3, 1.3), c0=(640, 520)),
      sfx=[(0.6, "bark", dict(g=0.3, seed=4))]),
    B(s_dock_close, [("GUARD", "Stop right there! Hands where we can see them!")], lead=0.3, mus="tension", chapter="The dock",
      sfx=[(0.1, "click", dict(g=0.4))], amb=dict(water=0.6, wind=0.4)),
    B(s_dock_close, "Two guards in yellow raincoats. Lamps on their heads. One of them is holding a tablet.", cam=dict(z=(1.0, 1.15), c0=(700, 400))),
    B(s_scan, "He points it at you. On the screen, the boat is warm. Radar is warm.", sfx=[(0.3, "static", dict(dur=4, g=0.06))]),
    B(s_scan, "You're not.", min=3.6, sfx=[("v+0.3", "eyes", dict(g=0.4))], cam=dict(z=(1.2, 1.4), c0=(660, 430))),
    B(s_guard_fear, [("GUARD", "It's one of them. It's one of them! Light it up!")], lead=0.3, mus="panic", sfx=[(0.3, "click", dict(g=0.4))]),
    B(s_light_fine, "Both lamps swing onto you. Full beam. The kind of light that sends the eyes straight to the bottom.",
      sfx=[(0.0, "whoosh", dict(g=0.3, dur=0.6)), (0.2, "riser", dict(dur=3, g=0.25))]),
    B(s_light_fine, "And nothing happens. You just stand there. Squinting.", mus="silence", min=4.4),
    B(s_guard_fear, [("GUARD", "Why isn't it working?")], lead=0.3),
    # ---- VANE ----
    B(s_vane_arrives, "Then a tall man in a suit walks down the dock. Everyone steps out of his way.", mus="mystery", chapter="The man on the radio",
      sfx=[(0.4, "steps", dict(dur=2, rate=2, g=0.3))]),
    B(s_vane_close, [("VANE", "Put the lamps down. You're embarrassing yourselves.")], lead=0.4),
    B(s_vane_close, "You know that voice. It's the voice on the radio. The one that said, not the other one.", cam=dict(z=(1.0, 1.08))),
    B(s_vane_mid, [("VANE", "My name is Vane. This is my building.")], lead=0.4),
    B(s_vane_close, [("VANE", "And that... is my dog. Radar! Here, boy!")], lead=0.3, sfx=[("ve-0.4", "whimper", dict(g=0.2))]),
    B(s_radar_hides, "Radar doesn't go to him. He walks behind your legs. And sits.", mus="tender"),
    B(s_vane_mid, [("VANE", "Six nights he's been gone. He ran off the night the water came.")], lead=0.4),
    B(s_vane_close, [("VANE", "And he came back with you. Of all people.")], lead=0.3, mus="dread"),
    # ---- WHAT YOU ARE ----
    B(s_vane_mid, [("VANE", "We have generators. Fuel for a year. Three hundred people inside.")], lead=0.4),
    B(s_vane_close, [("VANE", "Every one of them is alive because I chose who to turn the light on for.")], lead=0.3),
    B(s_vane_dock, "You ask him why he turned off the light. Why not you.", chapter="What you are"),
    B(s_vane_mid, [("VANE", "Because we watch everything from up here. Every roof. Every night.")], lead=0.4),
    B(s_vane_close, [("VANE", "Six nights ago, at midnight, our camera saw something climb out of the water onto a six-floor roof.")], lead=0.3),
    B(s_climb_out, "It was you.", min=5.0, sfx=[(0.2, "bell", dict(g=0.35)), (0.6, "bubbles", dict(dur=2, g=0.25))]),
    B(s_vane_mid, [("VANE", "You don't remember. They never do.")], lead=0.5),
    B(s_returners, [("VANE", "Every few nights, one of them comes back up. They look like people. They talk like people.")], lead=0.4,
      sfx=[(0.5, "eyes", dict(g=0.25))]),
    B(s_walk_back, [("VANE", "And then one night, they walk back into the water. And they take someone with them.")], lead=0.4,
      sfx=[("e-1.2", "bubbles", dict(dur=1.4, g=0.3))]),
    B(s_vane_close, [("VANE", "So no. I don't turn on the light for the other one.")], lead=0.3),
    B(s_you_face, "You want to say he's wrong. But you remember the cold. And the roof. And nothing before it.", mus="dread"),
    # ---- THE BELL ----
    B(s_bell_q, "So you tell him about the bell. About the water going down.", mus="mystery"),
    B(s_vane_mid, [("VANE", "That's impossible. The water doesn't go down.")], lead=0.4),
    B(s_radio_hale, [("HALE_R", "It does when your friend rings the bell. I watched it. Floor seven to floor six.")], lead=0.4,
      sfx=[(0.2, "click", dict(g=0.4)), (0.2, "static", dict(dur=6, g=0.08))]),
    B(s_radio_hale, [("HALE_R", "Hello, Vane. It's Hale. You still owe me for the gate.")], lead=0.4, sfx=[(0.0, "static", dict(dur=5, g=0.08))]),
    B(s_vane_close, [("VANE", "Hale. You're alive.")], lead=0.6, min=3.0),
    B(s_june, "Then a young woman with a tablet pushes past the guards.", sfx=[(0.3, "steps", dict(dur=1.4, rate=3, g=0.3))]),
    B(s_june_close, [("JUNE", "Sir, he's telling the truth. Our gauge dropped at midnight. Three meters. Exactly one floor.")], lead=0.4),
    B(s_june_close, [("JUNE", "My name is June. I watch the water levels. It has never gone down. Not once.")], lead=0.4),
    B(s_june_close, [("JUNE", "And by the way. You're eleven degrees. That's the temperature at the bottom of the harbor.")], lead=0.4, mus="dread"),
    B(s_graph, "On her screen, a line that has only ever climbed... suddenly drops.", sfx=[(0.8, "tick", dict(g=0.3)), (1.4, "sting", dict(g=0.2, chord=[220, 261.6, 329.6]))]),
    B(s_june_close, [("JUNE", "Whatever you did up there... do it again. Please.")], lead=0.4),
    B(s_vane_close, "Vane looks at the screen for a long time.", mus="tension", cam=dict(z=(1.0, 1.05))),
    B(s_vane_mid, [("VANE", "Let them in. Both of them.")], lead=0.4, min=3.2),
    B(s_vane_close, [("VANE", "There's something you need to see.")], lead=0.3),
    # ---- INSIDE ----
    B(s_let_in, "You step onto the dock. Nobody points a lamp at you this time. But nobody gets close, either.", chapter="Inside the Spire",
      mus="mystery", amb=AMB_CTRL, sfx=[(0.3, "steps", dict(dur=3, rate=2, g=0.3))]),
    B(s_inside, "The control room is on the thirtieth floor. Screens everywhere. Every roof in the city. Every camera.",
      sfx=[(0.0, "static", dict(dur=7, g=0.04))]),
    B(s_elevator, "The elevator still works. Radar has never been in one. He hates it.", mus="tender", sfx=[(0.2, "static", dict(dur=5, g=0.03)), (1.0, "growl", dict(dur=1.2, g=0.2))]),
    B(s_vane_close, [("VANE", "Before the city flooded, we had cameras on everything. Including the harbor.")], lead=0.4, mood="night"),
    B(s_vane_close, [("VANE", "I've watched this a hundred times. I never knew who it was.")], lead=0.3, mood="night"),
    B(s_footage, "He presses play. Harbor Cafe. Camera three. Three years ago.", mus="dread", sfx=[(0.3, "click", dict(g=0.4)), (0.3, "static", dict(dur=5, g=0.1))],
      chapter="Camera three"),
    B(s_footage, "Table six. A person in a backpack, paying for coffee and toast.", cam=dict(z=(1.0, 1.4), c0=(640, 360), c1=(380, 520))),
    B(s_you_face, "You.", min=3.2),
    B(s_footage, "Then the windows break. The water comes in. The waitress runs for the stairs.", sfx=[(0.3, "surge", dict(dur=3, g=0.5)), (0.6, "thunder", dict(g=0.3))]),
    B(s_footage_walk, "And you don't run. You stand up. And you walk toward the water.", sfx=[(0.3, "steps", dict(dur=4, rate=1.2, kind="wet", g=0.3))]),
    B(s_gate_glow, "Toward something glowing, far out, where the Harbor Gate used to be.", mus="mystery"),
    B(s_june_close, [("JUNE", "You didn't fall in.")], lead=0.6, min=3.2),
    B(s_vane_close, [("VANE", "You walked in.")], lead=0.6, min=3.6, mood="night", sfx=[("ve+0.3", "impact", dict(g=0.5))]),
    B(s_vane_close, [("VANE", "Why? Why would anyone walk into that?")], lead=0.4),
    B(s_yellow, "You don't know. But one thing comes back to you now. Something small. And yellow. In the water ahead of you.", mus="mystery",
      sfx=[(0.6, "sting", dict(g=0.2, chord=[293.7, 349.2, 440]))]),
    B(s_you_face, "And somewhere far away, the clock tower starts to ring. Without you.",
      sfx=[("v+1.2", "bell", dict(g=0.3)), ("v+3.4", "bell", dict(g=0.3))]),
    B(s_radio_hale, [("HALE_R", "Bell's done. Twelve rings. Water's up one. Wren's asleep on the floor. We're fine.")], lead=0.5, hud=dict(water=7, flares=2),
      sfx=[(0.3, "click", dict(g=0.4)), (0.3, "static", dict(dur=6, g=0.08))], fadeout=0.8),
    B(s_end, "Episode six. The Harbor.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=196))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 1.0
    thermal(c, t, boat_blobs(t, 0.1, 560, 430, 1.6))
    c.set_source_rgba(0.6, 0.8, 1.0, 0.9); c.set_line_width(4); c.rectangle(600, 330, 110, 200); c.stroke()
    text(c, "WHY IS HE", 930, 180, 70, WHITE, 1.0)
    text(c, "COLD?", 930, 265, 76, (0.4, 0.75, 1.0), 1.0)

def thumb2(c):
    t = 1.0
    spire_base(c, t, "night", 560, ring=1.0, dock=True, guards=3)
    lifeboat(c, 200, 562, 0.6)
    vignette(c, 0.5)
    text(c, "THEY KEPT", 1000, 140, 66, WHITE, 1.0)
    text(c, "THE LIGHT", 1000, 220, 66, GOLD, 1.0)

def thumb3(c):
    t = 2.0
    footage(c, t, 0.7, 0.55)
    text(c, "YOU WALKED", 640, 470, 70, WHITE, 1.0)
    text(c, "IN", 640, 560, 80, RED, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Episode 5 — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. The Tower Kept The Light For Itself (36 chars)  ← recommended
2. The Spire | The Waterline Ep. 5
3. Their Camera Says You're Not Alive

Playlist: **The Waterline | Episode 5**

## Description
Hale and Wren stay to keep the bell. You and Radar take the lifeboat to the Spire: forty floors, every window lit, and a ring of lamps that keeps the water gold.

Then the guards point a thermal camera at you. Hale is warm. Radar is warm. You are the same temperature as the water.

Vane, the voice on the radio, explains why he turned the light off on "the other one". And then he shows you a recording from the Harbor Cafe, three years ago.

Why did you walk in? Tell us your theory.

Chapters
{ch}

Previously: Episode 4, Someone Rings The Bell Every Midnight. Next: Episode 6, The Harbor.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, flood survival, thermal camera, survival story animated, stick figure animation, dark survival story, animated mystery, plot twist animation, the waterline, stickman series

## Pinned comment
Vane says the ones who come back walk into the water one night and take someone with them. But the water went DOWN when you rang the bell. Who's right?

## Thumbnails (in this folder)
- thumb1: thermal camera view, the boat warm, you blue. Text "WHY IS HE / COLD?". Recommended main.
- thumb2: the Spire at night with its gold ring of lamps and guards. Text "THEY KEPT / THE LIGHT".
- thumb3: grey CCTV of the Harbor Cafe, you walking toward the water. Text "YOU WALKED / IN".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
