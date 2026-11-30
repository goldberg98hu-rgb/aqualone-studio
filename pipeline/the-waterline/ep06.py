# THE WATERLINE - Episode 6: "The Harbor"
from common import *
from core import B
from ep02 import hale, PURPLE, HALE_RIM
from ep03 import spire_lit
from ep04 import lantern_draw, LANT, WREN_RIM, harbor_gate_under
from ep05 import vane, june, guard, thermal, control_room, footage, VANE_RIM, JUNE_RIM, s_vane_close, s_june_close

EP = dict(num=6, file="WL06_The_Harbor", title="The Girl In The Yellow Raincoat", card="THE HARBOR")
VOICES = {"HALE_R": ("bm_george", 0.92, "radio", "HALE (RADIO)"), "WREN_R": ("bf_emma", 0.94, "radio", "WREN (RADIO)"),
          "VANE": ("am_onyx", 0.9, "narrator", "VANE"), "JUNE": ("af_bella", 0.95, "narrator", "JUNE"),
          "LILY": ("af_sky", 0.95, "child", "THE GIRL")}
YS = 170; DS = 80
YELLOW = (1.0, 0.82, 0.15)

# ---------------- props ----------------
def lily(c, x, gy, s, pose, face=1, t=0.0, eyes="white", a=1.0, rim=None):
    j = fig(c, x, gy, s, pose, face, rim=rim, eyes=eyes, alpha=a, rimw=0.7)
    nx, ny = j["neck"]; hx, hy = j["hip"]; hcx, hcy = j["head"]; r = j["r"]
    c.set_source_rgba(*YELLOW, a)
    c.move_to(nx - s * 0.05, ny); c.line_to(nx + s * 0.05, ny); c.line_to(hx + s * 0.11, hy + s * 0.06); c.line_to(hx - s * 0.11, hy + s * 0.06); c.close_path(); c.fill()
    c.new_path()
    c.save(); c.translate(hcx, hcy)
    c.move_to(-face * r * 1.15, r * 0.4); c.curve_to(-face * r * 1.3, -r * 1.4, face * r * 1.0, -r * 1.5, face * r * 0.9, -r * 0.2)
    c.line_to(face * r * 0.5, -r * 0.75); c.curve_to(-face * r * 0.1, -r * 1.05, -face * r * 0.8, -r * 0.4, -face * r * 0.75, r * 0.4); c.close_path()
    c.restore(); c.fill()
    return j

def motorboat(c, x, wy, s, t, lamp=1.0, lamp_ang=0.0, face=1):
    by = wy + 2 * math.sin(t * 2)
    c.save(); c.translate(x, by); c.scale(face, 1)
    c.set_source_rgb(0.88, 0.88, 0.9)
    c.move_to(-170 * s, -30 * s); c.line_to(170 * s, -30 * s); c.line_to(130 * s, 18 * s); c.line_to(-150 * s, 18 * s); c.close_path(); c.fill()
    c.set_source_rgb(0.15, 0.3, 0.55); c.rectangle(-160 * s, -6 * s, 300 * s, 6 * s); c.fill()
    c.set_source_rgb(0.8, 0.8, 0.84); c.rectangle(-90 * s, -80 * s, 110 * s, 50 * s); c.fill()
    c.set_source_rgba(0.4, 0.6, 0.8, 0.6); c.rectangle(-80 * s, -72 * s, 40 * s, 24 * s); c.fill(); c.rectangle(-30 * s, -72 * s, 40 * s, 24 * s); c.fill()
    c.set_source_rgb(0.3, 0.3, 0.32); c.rectangle(110 * s, -56 * s, 20 * s, 26 * s); c.fill()
    c.restore()
    lx, ly = x + face * 125 * s, by - 50 * s
    if lamp > 0:
        c.save(); c.translate(lx, ly); c.scale(face, 1); c.rotate(lamp_ang)
        g = cairo.LinearGradient(0, 0, 900, 0)
        g.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.6 * lamp); g.add_color_stop_rgba(1, 1, 0.97, 0.85, 0)
        c.set_source(g); c.move_to(0, -6); c.line_to(900, -160); c.line_to(900, 160); c.line_to(0, 6); c.close_path(); c.fill()
        c.restore(); glow(c, lx, ly, 40, (1, 0.97, 0.85), 0.9 * lamp)
    return by - 30 * s

def harbor_walk(c, t, flood=0.0):
    vgrad(c, [(0, (0.06, 0.06, 0.1)), (1, (0.16, 0.15, 0.2))])
    rain(c, t, 1.0, 0.4)
    wy = lerp(470, 380, flood)
    glow(c, 1150, 360, 220, (0.8, 0.9, 1.0), 0.25)
    water(c, t, wy, "storm", seed=81)
    c.set_source_rgb(0.12, 0.12, 0.15); c.rectangle(-100, 470, W + 200, 300); c.fill()
    c.set_source_rgb(0.2, 0.2, 0.24); c.set_line_width(5); c.move_to(-100, 430); c.line_to(W + 100, 430); c.stroke()
    for x in range(-100, W + 100, 70): c.move_to(x, 430); c.line_to(x, 470); c.stroke()
    lamp_post(c, 300, 470, t)

def lamp_post(c, x, gy, t):
    c.set_source_rgb(0.1, 0.1, 0.12); c.set_line_width(8); c.move_to(x, gy); c.line_to(x, gy - 260); c.line_to(x + 50, gy - 260); c.stroke()
    glow(c, x + 50, gy - 250, 160, (1, 0.85, 0.5), 0.35); c.set_source_rgb(1, 0.9, 0.6); c.arc(x + 50, gy - 250, 8, 0, 2 * PI); c.fill()

def gate_house(c, t, wy, x=640, s=1.0, glow_k=0.6, door=True):
    c.set_source_rgb(0.22, 0.22, 0.26); c.rectangle(x - 190 * s, wy - 70 * s, 380 * s, 400); c.fill()
    c.set_source_rgb(0.16, 0.16, 0.2); c.rectangle(x - 205 * s, wy - 82 * s, 410 * s, 16 * s); c.fill()
    c.set_source_rgb(0.3, 0.3, 0.34); c.rectangle(x - 40 * s, wy - 120 * s, 60 * s, 40 * s); c.fill()
    for k in (-110, 60):
        c.set_source_rgba(0.75, 0.9, 1.0, 0.25 + 0.3 * glow_k * (0.7 + 0.3 * math.sin(t * 2 + k)))
        c.rectangle(x + k * s, wy - 50 * s, 50 * s, 30 * s); c.fill()
    glow(c, x, wy - 20 * s, 260 * s, (0.75, 0.9, 1.0), 0.18 * glow_k)

def ring_of_them(c, t, wy, cx, n=14, rx=520, depth=0.0, part=0.0, part_x=None, a=1.0, s=80):
    """Undertow standing waist-deep in rings around cx (side view)."""
    c.save(); c.rectangle(-500, -500, W + 1000, wy + 500); c.clip()
    for i in range(n):
        u = (i + 0.5) / n
        x = cx - rx + u * 2 * rx
        if abs(x - cx) < 210: continue
        dx = 0.0
        if part > 0 and part_x is not None and abs(x - part_x) < 260:
            dx = (1 if x > part_x else -1) * part * (260 - abs(x - part_x)) * 0.6
        climber(c, x + dx, wy + s * 0.55 + depth * s, s, STAND, 1 if x < cx else -1, t, a=a)
    c.restore()

def control_flooded(c, t, wl_y=430, glow_k=1.0, lily_k=1.0, lily_turn=0.0, you_x=None):
    c.set_source_rgb(0.05, 0.06, 0.08); c.paint()
    glow(c, 820, 300, 520, (0.75, 0.9, 1.0), 0.2 * glow_k)
    c.set_source_rgb(0.12, 0.13, 0.16); c.rectangle(80, 120, 1120, 260); c.fill()
    for i in range(10):
        for j in range(3):
            on = (i * 7 + j * 3) % 5 == 0
            c.set_source_rgba(0.3, 0.9, 0.6, 0.7) if on else c.set_source_rgba(0.2, 0.2, 0.25, 1)
            c.arc(140 + i * 105, 170 + j * 50, 8, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.35, 0.33, 0.3); c.rectangle(800, 260, 24, 240); c.fill()
    c.set_source_rgb(0.7, 0.15, 0.12); c.arc(812, 255, 26, 0, 2 * PI); c.fill()
    text(c, "GATE  MANUAL", 812, 220, 16, (0.9, 0.9, 0.9), 0.7, shadow=False, spacing=3)
    if lily_k > 0:
        lily(c, 720, wl_y + 110, 150, STAND, 1 if lily_turn < 0.5 else -1, t, eyes="white" if lily_turn > 0.5 else None, a=lily_k)
    if you_x is not None:
        hero(c, you_x, wl_y + 140, 190, STAND, 1, t)
    water(c, t, wl_y, "night", refl=((800, (0.75, 0.9, 1.0), 0.4, 200),), seed=82, alpha=0.8)

# ---- added beats ----
def s_collar(c, t, d, K, back=False):
    c.set_source_rgb(0.05, 0.06, 0.08); c.paint()
    glow(c, 640, 360, 500, (0.5, 0.8, 1.0), 0.12)
    c.set_source_rgb(0.5, 0.15, 0.15); c.set_line_width(24); c.arc(640, 160, 330, 0.25 * PI, 0.75 * PI); c.stroke()
    c.set_source_rgb(*GOLD); c.arc(640, 500, 120, 0, 2 * PI); c.fill()
    col = (0.25, 0.18, 0.05)
    if back:
        text(c, "IF FOUND", 640, 470, 22, col, 1, shadow=False); text(c, "RETURN TO", 640, 505, 22, col, 1, shadow=False)
        text(c, "LILY", 640, 550, 36, col, 1, shadow=False)
    else:
        text(c, "RADAR", 640, 515, 44, col, 1, shadow=False)

def s_spire_all(c, t, d, K, sweep=True):
    sky(c, t, "night", moon_xy=(1150, 100)); wy = 600
    far_city(c, t, wy, "night", spire_x=None)
    k = seg(t, 0.4, 2.4)
    spire(c, t, 640, wy, 1.4, "night", beam=sweep, beam_ang=-PI / 2 + math.sin(t * 0.6) * 1.2 if sweep else None)
    rng = random.Random(4); top = wy - 400 * 1.4
    for i in range(int(330 * 1.4 / 9)):
        y = top + 70 * 1.4 + i * 9
        w_ = lerp(12, 44, (y - top) / (400 * 1.4)) * 1.4 * 0.5
        for j in range(3):
            if rng.random() < lerp(0.5, 1.0, k):
                c.set_source_rgba(1, 0.85, 0.5, 0.9); c.rectangle(640 - w_ + j * w_ * 0.7, y, 4, 4); c.fill()
    glow(c, 640, wy - 300, 500, (1, 0.8, 0.45), 0.18 * k)
    water(c, t, wy, "night", seed=89, refl=((640, (1, 0.85, 0.5), 0.6 * k, 260),))

def s_pa(c, t, d, K):
    control_room(c, t)
    vane(c, 760, 560, 210, P(lean=0.1, a1=(1.2, 1.4), a2=(0.2, 0.2)), -1, t)
    c.set_source_rgb(0.2, 0.2, 0.22); c.rectangle(560, 470, 30, 60); c.fill()

def s_roofs_seen(c, t, d, K):
    td_set(c, t, K, "night", 7.5, beam=True, beam_ang=t * 0.5)
    for (x, y) in ((1700, 1500), (2100, 1300), (2500, 1650), (1900, 1900)):
        td(c, x, y, 9, 0.5 * math.sin(t * 3 + x), t * 2, rim=(0.85, 0.82, 0.9))
        glow(c, x, y, 60, GOLD, 0.15 + 0.15 * math.sin(t * 2 + y))

def s_tower_pass(c, t, d, K):
    sky(c, t, "night", moon_xy=(1150, 100)); wy = 560
    far_city(c, t, wy, "night", spire_x=None)
    clock_tower(c, 700, 760 + 260, 1.0, t, "night", 0.0, 11.4)
    glow(c, 700, 760 + 260 - 520 + 90, 120, LANT, 0.6)
    lantern_draw(c, 700, 760 + 260 - 520 + 100, 6, t)
    water(c, t, wy, "night", seed=90, refl=((700, LANT, 0.4, 100),))
    motorboat(c, lerp(-150, 350, t / d), wy, 0.6, t, lamp=1.0, lamp_ang=0.05)

def s_gate_under(c, t, d, K):
    sky(c, t, "night", moon_xy=None); wy = 200
    vgrad(c, [(0, (0.04, 0.05, 0.12)), (1, (0.0, 0.0, 0.03))])
    water(c, t, wy, "night", seed=91, alpha=0.9)
    harbor_gate_under(c, t, wy - 20, 1.6)
    for r_ in range(3):
        for i in range(14):
            x = 80 + i * 85 + r_ * 30; y = wy + 120 + r_ * 110
            under_eyes(c, x, y, 9, t, 0.8, i + r_ * 20, 0.6)
    motorboat(c, 640, wy, 0.7, t, lamp=0.0)

def s_key(c, t, d, K):
    s_front(c, t + 4, d, K)

def s_handprints(c, t, d, K):
    c.set_source_rgb(0.22, 0.22, 0.26); c.paint()
    rng = random.Random(3)
    k = seg(t, 0.3, d)
    for i in range(int(90 * k)):
        x = rng.uniform(80, 1200); y = rng.uniform(80, 640); a = rng.uniform(-0.6, 0.6); sc = rng.uniform(0.6, 1.0)
        c.save(); c.translate(x, y); c.rotate(a); c.scale(sc, sc)
        c.set_source_rgba(0.6, 0.75, 0.9, 0.35)
        c.arc(0, 0, 14, 0, 2 * PI); c.fill()
        for f in range(5):
            fa = -PI / 2 + (f - 2) * 0.35
            c.save(); c.translate(math.cos(fa) * 16, math.sin(fa) * 16); c.rotate(fa + PI / 2); c.scale(0.4, 1); c.arc(0, -6, 8, 0, 2 * PI); c.restore(); c.fill()
        c.restore()
    c.set_source_rgb(0.05, 0.06, 0.08); c.rectangle(500, 300, 280, 30); c.fill()

def s_panels(c, t, d, K):
    control_flooded(c, t, 430, lily_k=0.0)
    for i, lab in enumerate(("PUMP A", "PUMP B", "SLUICE", "GATE")):
        text(c, lab, 180 + i * 230, 365, 16, (0.95, 0.95, 0.8), 0.8, shadow=False, spacing=2)
    text(c, "- R. HALE", 1100, 400, 14, (0.95, 0.95, 0.8), 0.6, shadow=False)

def s_coat(c, t, d, K):
    control_flooded(c, t, 430, lily_k=1.0, lily_turn=0.0)
    glow(c, 720, 380, 140, YELLOW, 0.15)

# ---------------- shots ----------------
def s_c_footage(c, t, d, K):
    footage(c, t, 0.8 + 0.2 * clamp(t / d), 0.55)
    k = seg(t, K.vs(1) - 0.3, K.vs(1) + 0.6) if len(K.v) > 1 else 0
    glow(c, 1050, 330, 120, YELLOW, 0.5 * k)
    if k > 0: lily(c, 1050, 380, 70, walk(t * 2, 0.2), 1, t, eyes=None, a=k * 0.8)

def s_c_vane(c, t, d, K):
    s_vane_close(c, t, d, K, mood="night")

def s_title(c, t, d, K): title_card(c, t, d, ep="EPISODE 6", name=EP["card"])

def s_scrub(c, t, d, K):
    footage(c, t * 0.2, 0.75, 0.55)
    z = lerp(1.0, 2.6, seg(t, 0.5, d - 0.5))
    c.save(); c.translate(1050, 380); c.scale(z, z); c.translate(-1050, -380)
    glow(c, 1050, 330, 120, YELLOW, 0.5); lily(c, 1050, 380, 70, STAND, 1, t, eyes=None, a=0.8)
    c.restore()
    text(c, "FRAME 2,143", 1080, 60, 22, WHITE, 0.85, shadow=False, spacing=2)

def s_vane_c(c, t, d, K): s_vane_close(c, t, d, K, mood="night")
def s_june_c(c, t, d, K): s_june_close(c, t, d, K)

def s_lily_walk(c, t, d, K):
    harbor_walk(c, t)
    k = seg(t, 0.5, d - 0.5)
    dog(c, lerp(500, 1000, k), 470, 40, 1, t, "run")
    lily(c, lerp(380, 820, k), 470, 120, run(t * 10) if 0 < k < 1 else STAND, 1, t, eyes="white")
    tint(c, (0.45, 0.45, 0.5), 0.25)

def s_lily_water(c, t, d, K):
    harbor_walk(c, t, flood=seg(t, 0.3, d))
    tint(c, (0.45, 0.45, 0.5), 0.25)
    c.save(); c.rectangle(-100, -100, W + 200, lerp(470, 380, seg(t, 0.3, d)) + 100); c.clip()
    lily(c, 900, 470 + 60 * seg(t, 1.0, d), 120, P(a1=(2.6, 0.3), a2=(2.4, 0.4)), 1, t, eyes="white")
    c.restore()

def s_radar_feet(c, t, d, K):
    control_room(c, t)
    hero(c, 420, 560, 190, STAND, 1, t)
    dog(c, 520, 560, 80, 1 if t < d * 0.5 else -1, t, "sit")
    vane(c, 900, 560, 200, P(lean=0.15, a1=(0.4, 0.2), a2=(0.3, 0.2)), -1, t)

def s_you_face(c, t, d, K):
    c.set_source_rgb(0.04, 0.05, 0.07); c.paint()
    glow(c, 300, 300, 500, (0.5, 0.8, 1.0), 0.18)
    face_close(c, t, look=(0.5, 0.0), light="moon", fear=0.1, blink_at=(2.0,))

def s_vane_sits(c, t, d, K):
    control_room(c, t)
    hero(c, 420, 560, 190, STAND, 1, t); dog(c, 520, 560, 80, 1, t, "sit")
    vane(c, 900, 560, 200, mix(STAND, SIT, seg(t, 0.3, 1.4)), -1, t)

def harbor_thermal_blobs(t, k=1.0):
    bl = []
    for ring_, (r, n) in enumerate(((150, 14), (240, 22), (330, 30))):
        for i in range(n):
            a = i * 2 * PI / n + ring_ * 0.3
            bl.append((640 + r * math.cos(a), 380 + r * 0.45 * math.sin(a), 12, 24, 0.1))
    bl.append((640, 380, 22 * k, 34 * k, 0.5 if k > 0.5 else 0.1))
    return bl

def s_thermal_harbor(c, t, d, K):
    thermal(c, t, harbor_thermal_blobs(t, seg(t, 0.8, 1.8)), label="HARBOR CAM 9")
    a = seg(t, 1.6, 2.2)
    c.set_source_rgba(1, 1, 1, 0.9 * a); c.set_line_width(2); c.rectangle(600, 330, 80, 100); c.stroke()
    text(c, "+3°C", 640, 460, 22, (1, 0.9, 0.6), a, shadow=False)

def s_radio(c, t, d, K):
    c.set_source_rgb(0.04, 0.05, 0.07); c.paint()
    glow(c, 640, 360, 500, (0.4, 0.7, 1.0), 0.1)
    radio(c, 640, 560, 4.0, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.0)

def s_clock_hud(c, t, d, K):
    control_room(c, t)
    text(c, "GATE HOUSE ROOF: 1 FLOOR ABOVE WATER", 640, 470, 22, RED, seg(t, 0.4, 1.0), spacing=2)

def s_launch(c, t, d, K):
    sky(c, t, "night", moon_xy=(1150, 100)); wy = 560
    far_city(c, t, wy, "night", spire_x=None)
    water(c, t, wy, "night", seed=83, refl=((640, (1, 0.85, 0.5), 0.5, 300),))
    for k in range(8):
        lx = 380 + k * 75; glow(c, lx, wy - 10, 160, (1, 0.9, 0.6), 0.25)
    top = motorboat(c, lerp(500, 900, seg(t, 1.0, d)), wy, 1.1, t, lamp=1.0, lamp_ang=0.05)
    bx = lerp(500, 900, seg(t, 1.0, d))
    june(c, bx - 40, top, 120, STAND, 1, t, tablet=False)
    vane(c, bx + 70, top, 125, STAND, 1, t)
    hero(c, bx - 120, top, 125, STAND, 1, t); dog(c, bx - 170, top, 50, 1, t, "sit")

def s_boat_night(c, t, d, K, part=0.0, lamp=1.0, eyes=1.0):
    sky(c, t, "night", moon_xy=(1150, 100)); wy = 520
    far_city(c, t, wy, "night", spire_x=None)
    c.save(); c.translate(980, 0); from gfx import clock_tower as ct; ct(c, 0, 760 + 160, 0.5, t, "night", 0.0, 11.7); c.restore()
    water(c, t, wy, "night", seed=84, refl=((900, (1, 0.97, 0.85), 0.5 * lamp, 200),))
    xs = [60 + i * 70 for i in range(18)]
    lit = [(1000, 420 * lamp)] if lamp > 0 else []
    for i, x in enumerate(xs):
        dx = 0.0
        if part > 0: dx = (1 if x > 520 else -1) * part * max(0, 300 - abs(x - 520)) * 0.7
        a = eyes
        for (lx, lr) in lit:
            if abs(x - lx) < lr: a *= clamp(abs(x - lx) / lr * 1.5 - 0.5)
        under_eyes(c, x + dx, wy + 30 + 12 * math.sin(i * 1.7), 11, t, a, i, 0.5)
    top = motorboat(c, 520, wy, 1.2, t, lamp=lamp, lamp_ang=0.1)
    june(c, 480, top, 130, STAND, 1, t, tablet=False); vane(c, 600, top, 135, STAND, 1, t)
    hero(c, 380, top, 135, STAND, 1, t); dog(c, 330, top, 54, 1, t, "sit")

def s_eyes_crowd(c, t, d, K):
    sky(c, t, "night", moon_xy=None)
    vgrad(c, [(0, (0.03, 0.03, 0.08)), (1, (0.0, 0.0, 0.02))])
    water(c, t, 40, "night", seed=85)
    for i in range(90):
        x = 30 + (i * 97) % 1220; y = 80 + (i * 53) % 620
        under_eyes(c, x, y, 7 + y / 90, t, seg(t, 0.2 + (i % 9) * 0.1, 0.8 + (i % 9) * 0.1), i, 0.4)

def s_lamp_pop(c, t, d, K):
    pt = K.vs(1) + 0.2 if len(K.v) > 1 else d * 0.5
    s_boat_night(c, t, d, K, lamp=1.0 if t < pt else 0.0)
    if abs(t - pt) < 0.12: c.set_source_rgba(1, 1, 1, 0.5); c.paint()
    if t > pt: dark(c, 0.25)

def s_front(c, t, d, K):
    sky(c, t, "night", moon_xy=(1150, 100)); wy = 520
    far_city(c, t, wy, "night", spire_x=None)
    water(c, t, wy, "night", seed=84)
    for i in range(18):
        x = 60 + i * 70; dx = (1 if x > 520 else -1) * seg(t, 0.8, d) * max(0, 360 - abs(x - 520)) * 0.8
        under_eyes(c, x + dx, wy + 30 + 12 * math.sin(i * 1.7), 11, t, 1.0, i, 0.5)
    top = motorboat(c, 520, wy, 1.2, t, lamp=0.0)
    hero(c, 650, top, 140, mix(STAND, P(lean=0.0, a1=(1.5, 0.1), a2=(-0.2, 0.2)), seg(t, 0.2, 1.0)), 1, t)
    june(c, 470, top, 130, STAND, 1, t, tablet=False); vane(c, 560, top, 135, STAND, 1, t); dog(c, 330, top, 54, 1, t, "sit")

def s_part_td(c, t, d, K):
    c.set_source_rgb(0.03, 0.03, 0.07); c.paint()
    for i in range(160):
        x = 30 + (i * 83) % 1220; y = 20 + (i * 47) % 680
        dx = x - 640
        if abs(dx) < 260:
            x += (1 if dx >= 0 else -1) * seg(t, 0.3, d) * (260 - abs(dx)) * 0.9
        under_eyes(c, x, y, 8, t, 1.0, i, 0.4)
    yb = lerp(760, 300, t / d)
    c.set_source_rgb(0.88, 0.88, 0.9); c.save(); c.translate(640, yb); c.scale(0.45, 1); c.arc(0, 0, 60, 0, 2 * PI); c.restore(); c.fill()
    td(c, 640, yb - 30, 8, -PI / 2, 0, rim=GOLD, pack=True)

def s_gate_house(c, t, d, K, part=0.0, a_turn=0.0):
    sky(c, t, "night", moon_xy=(1100, 110)); wy = 500
    far_city(c, t, wy, "night", spire_x=None)
    gate_house(c, t, wy, 640, 1.0)
    water(c, t, wy, "night", seed=86, refl=((640, (0.75, 0.9, 1.0), 0.4, 200),))
    harbor_gate_under(c, t, wy, 0.8)
    ring_of_them(c, t, wy, 640, 16, 560, part=part, part_x=420)

def s_approach(c, t, d, K):
    s_gate_house(c, t, d, K, part=seg(t, 0.5, d))
    motorboat(c, lerp(-200, 240, seg(t, 0, d - 0.5)), 500, 0.7, t, lamp=0.0)

def s_you_step(c, t, d, K):
    s_gate_house(c, t, d, K, part=1.0)
    motorboat(c, 240, 500, 0.7, t, lamp=0.0)
    k = seg(t, 0.4, d - 0.4)
    hero(c, lerp(330, 520, k), lerp(500 - 18, 500 - 70, seg(k, 0.6, 1.0)), 90, walk(t * 5) if 0 < k < 1 else STAND, 1, t)
    dog(c, lerp(290, 480, k), lerp(500 - 18, 500 - 70, seg(k, 0.6, 1.0)), 38, 1, t, "walk" if 0 < k < 1 else "sit")

def s_vane_tries(c, t, d, K):
    s_gate_house(c, t, d, K, part=1.0)
    motorboat(c, 240, 500, 0.7, t, lamp=0.0)
    hero(c, 520, 430, 90, STAND, 1, t); dog(c, 480, 430, 38, 1, t, "sit")
    k = seg(t, 0.3, 1.2) * (1 - seg(t, 1.8, 2.6))
    vane(c, 320 + 40 * k, 482, 90, STAND, 1, t)
    for i in range(4):
        under_eyes(c, 340 + i * 30, 520, 12, t, seg(t, 0.8, 1.2), i + 20, 0.6)

def s_roof_hatch(c, t, d, K):
    sky(c, t, "night", moon_xy=(1100, 110)); wy = 560
    c.set_source_rgb(0.22, 0.22, 0.26); c.rectangle(-100, 420, W + 200, 400); c.fill()
    water(c, t, wy + 60, "night", seed=87)
    k = seg(t, 0.4, 1.6)
    c.set_source_rgb(0.05, 0.06, 0.08); c.rectangle(560, 420, 160, 20); c.fill()
    glow(c, 640, 440, 200 * k, (0.75, 0.9, 1.0), 0.4 * k)
    c.save(); c.translate(560, 420); c.rotate(-1.6 * k); c.set_source_rgb(0.3, 0.3, 0.34); c.rectangle(0, -14, 160, 14); c.restore(); c.fill()
    hero(c, 820, 420, 200, mix(STAND, P(lean=0.6, a1=(1.2, 0.3), a2=(1.0, 0.3), l1=(0.5, 0.7), l2=(-0.2, 0.4)), k), -1, t)
    dog(c, 960, 420, 80, -1, t, "sit")

def s_inside(c, t, d, K, turn=0.0):
    control_flooded(c, t, 430, lily_k=seg(t, 0.8, 2.4) if turn == 0 else 1.0, lily_turn=turn, you_x=None)

def s_lily_turn(c, t, d, K):
    control_flooded(c, t, 430, lily_k=1.0, lily_turn=seg(t, 0.4, 1.0))
    if t > 1.0:
        glow(c, 735, 520 - 150 * 0.62, 60, (1, 1, 1), 0.2)

def s_lily_close(c, t, d, K):
    c.set_source_rgb(0.04, 0.05, 0.07); c.paint()
    glow(c, 800, 300, 500, (0.75, 0.9, 1.0), 0.25)
    face_close(c, t, x=640, y=440, r=170, look=(-0.2, 0.0), light="moon", rimcol=(0.75, 0.9, 1.0), blink_at=(2.6,))
    c.set_source_rgb(*YELLOW)
    c.move_to(640 - 230, 640); c.curve_to(640 - 290, 120, 640 + 270, 90, 640 + 245, 520)
    c.line_to(640 + 180, 360); c.curve_to(640 + 140, 240, 640 - 180, 240, 640 - 190, 640); c.close_path(); c.fill()
    water(c, t, 640, "night", seed=88, alpha=0.75)

def s_you_lily(c, t, d, K):
    control_flooded(c, t, 430, lily_k=1.0, lily_turn=1.0, you_x=420)

def s_end(c, t, d, K):
    end_card(c, t, d, "WHAT IS SHE GUARDING?", "NEXT: EPISODE 7", "LILY")

AMB_CTRL = dict(room=0.5)
AMB_HARB = dict(water=0.7, wind=0.4, deep=0.4)

BEATS = [
    # ---- COLD OPEN ----
    B(s_c_footage, ["Three years ago, you walked into the harbor.", "And now you know why. There was someone in the water ahead of you. Someone small. In a yellow raincoat."],
      fadein=0.8, mus="dread", amb=AMB_CTRL, chapter="Camera three", sfx=[(0.0, "static", dict(dur=12, g=0.06)), ("v1", "sting", dict(g=0.2, chord=[293.7, 349.2, 440]))]),
    B(s_c_vane, "And the man who owns the Spire knows exactly who she was.", min=4.4, sfx=[("ve+0.2", "braam", dict(g=0.3, dur=3))]),
    B(s_title, None, dur=4.3, cam=None, mus="silence", vig=0.3, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=196))]),
    # ---- LILY ----
    B(s_scrub, "June goes through the recording frame by frame. Out past the window, in the black water, there's a small yellow shape.",
      fadein=0.5, mus="mystery", hud=dict(water=7, flares=2), sfx=[(0.3, "tick", dict(g=0.2)), (0.7, "tick", dict(g=0.2)), (1.1, "tick", dict(g=0.2))], chapter="Lily"),
    B(s_vane_c, [("VANE", "Lily.")], lead=0.8, min=3.4, hud=None),
    B(s_vane_c, [("VANE", "My daughter. She was seven.")], lead=0.4, mus="tender"),
    B(s_lily_walk, "That night, a puppy slipped his leash on the harbor walk. Lily ran after him. Toward the water.", amb=dict(rain=0.8, wind=0.6),
      sfx=[(0.6, "bark", dict(g=0.25, seed=5)), (1.2, "bark", dict(g=0.2, seed=6)), (0.5, "thunder", dict(g=0.3))]),
    B(s_lily_water, "The gate failed a minute later.", mus="dread", sfx=[(0.3, "surge", dict(dur=3, g=0.6))]),
    B(s_vane_c, [("VANE", "The puppy came home the next morning, soaking wet. Lily never did.")], lead=0.4, amb=AMB_CTRL),
    B(s_radar_feet, "The puppy was Radar.", mus="tender", min=3.6),
    B(s_collar, "June kneels down and turns over the tag on Radar's collar.", cam=dict(z=(1.0, 1.1))),
    B(lambda c, t, d, K: s_collar(c, t, d, K, back=True), "On the back, scratched in a child's handwriting: If found, return to Lily.", mus="tender",
      cam=dict(z=(1.1, 1.3), c0=(640, 500)), sfx=[(0.4, "sting", dict(g=0.15, chord=[261.6, 329.6, 392]))]),
    B(s_vane_c, [("VANE", "She named him Radar because he always knew where she was.")], lead=0.4),
    B(s_radar_feet, "He's sitting at your feet. He looks at Vane. Then back at you.", cam=dict(z=(1.1, 1.25), c0=(470, 430))),
    B(s_vane_c, [("VANE", "You went in after her. A total stranger. You went in after my daughter.")], lead=0.4),
    B(s_you_face, "You don't remember it. But somewhere under all that cold... it feels true."),
    B(s_vane_sits, [("VANE", "Three years, I hated the water. I hated everything that came out of it.")], lead=0.4),
    B(s_vane_c, [("VANE", "And I turned off the light on you.")], lead=0.4, min=3.4),
    B(s_vane_c, [("VANE", "I built the ring of lamps for her. So if she ever came back, she could find the light.")], lead=0.5, mus="tender"),
    B(s_vane_c, [("VANE", "And then I used it to decide who was allowed to live.")], lead=0.4),
    B(s_june_c, [("JUNE", "Sir. You need to see this. Right now.")], lead=0.4, mus="tension"),
    # ---- THE WARM SPOT ----
    B(s_thermal_harbor, "June switches to the harbor camera. Hundreds of cold shapes, standing in circles in the water. All facing one point.",
      chapter="The warm spot", sfx=[(0.0, "static", dict(dur=8, g=0.06)), (1.0, "eyes", dict(g=0.3))], mus="dread"),
    B(s_thermal_harbor, "In the middle of all that cold, something is three degrees warmer.", cam=dict(z=(1.2, 1.6), c0=(640, 380))),
    B(s_june_c, [("JUNE", "It's been there since the first night. I thought it was a machine. A pump, or a light.")], lead=0.4),
    B(s_june_c, [("JUNE", "It's the size of a child.")], lead=0.5, min=3.4, sfx=[("ve+0.2", "sting", dict(g=0.25, chord=[110, 130.8, 164.8]))]),
    B(s_vane_c, [("VANE", "Get the boat. We go now.")], lead=0.3),
    B(s_pa, "But before he goes, Vane picks up the microphone for the building's speakers.", sfx=[(0.6, "click", dict(g=0.3)), (0.7, "static", dict(dur=1, g=0.06))]),
    B(s_pa, [("VANE", "This is Vane. For three years, I turned off the light on anyone I was afraid of.")], lead=0.4),
    B(s_spire_all, [("VANE", "Tonight, every light in this building stays on. For everyone.")], lead=0.4, mus="hope",
      sfx=[(0.6, "click", dict(g=0.3)), (1.0, "click", dict(g=0.3)), (1.4, "click", dict(g=0.3)), (1.8, "sting", dict(g=0.25, chord=[261.6, 329.6, 392, 523.3]))]),
    B(s_spire_all, "Every window in the Spire lights up. Forty floors of gold.", cam=dict(z=(1.0, 1.15), c0=(640, 330))),
    B(s_roofs_seen, "Across the city, on dark rooftops, people watch the searchlight pass over them. And this time, it doesn't stop to judge them.",
      cam=dict(z=(0.55, 0.6), c0=(2100, 1600), free=True)),
    B(s_radio, [("HALE_R", "Vane. That's the first decent thing you've done in thirty years.")], lead=0.4, sfx=[(0.2, "click", dict(g=0.4)), (0.2, "static", dict(dur=5, g=0.08))]),
    B(s_vane_c, [("VANE", "Don't get used to it, Hale.")], lead=0.4, min=3.0),
    B(s_radio, [("HALE_R", "The harbor? At night? With all of them standing there? That's madness.")], lead=0.4, sfx=[(0.2, "click", dict(g=0.4)), (0.2, "static", dict(dur=6, g=0.08))]),
    B(s_radio, [("HALE_R", "...Fine. If I could walk, I'd come. I'll yell encouragement.")], lead=0.4),
    B(s_radio, [("WREN_R", "The gate house roof is only one floor above the water. At midnight it goes under. Be out by then.")], lead=0.4),
    B(s_clock_hud, "Ten o'clock. Two hours until the bell.", hud=dict(water=7, flares=2, clock="10:00 PM"), sfx=[(0.3, "tick", dict(g=0.35)), (1.3, "tick", dict(g=0.35))]),
    # ---- THE CROSSING ----
    B(s_launch, "The Spire's motorboat has a searchlight on the front. June drives. Vane holds the light. You and Radar sit at the back.",
      chapter="The crossing", amb=AMB_HARB, mus="tension", sfx=[(0.8, "whoosh", dict(dur=2, g=0.25, lo=80, hi=400))]),
    B(s_launch, "June hands you a spare radio. Vane doesn't say anything. But he nods at you. Just once.", cam=dict(z=(1.1, 1.2), c0=(600, 450))),
    B(s_boat_night, "The engine is loud. Everything in the water hears you coming.", cam=dict(z=(1.0, 1.15), c0=(560, 420)),
      sfx=[(0.0, "whoosh", dict(dur=6, g=0.15, lo=60, hi=300))]),
    B(s_boat_night, "Radar sits between you and Vane. He keeps looking from one of you to the other.", cam=dict(z=(1.2, 1.35), c0=(420, 440))),
    B(s_tower_pass, "You pass the clock tower. A lantern is burning in the belfry.", mus="tender", cam=dict(z=(1.0, 1.15), c0=(640, 330))),
    B(s_radio, [("WREN_R", "I can see your boat. Good luck. I'll ring it at midnight, no matter what happens.")], lead=0.4, sfx=[(0.2, "static", dict(dur=5, g=0.08))]),
    B(s_boat_night, "The light pushes the eyes down, one by one. But there are more. Always more.", sfx=[(0.5, "eyes", dict(g=0.3))]),
    B(s_eyes_crowd, "By the time you reach the harbor, the water is full of them. Thousands. Like stars, upside down.", mus="dread",
      sfx=[(0.3, "eyes", dict(g=0.5)), (0.4, "riser", dict(dur=4, g=0.25))]),
    B(s_gate_under, "Under the boat, you can see the top of the old Harbor Gate. And standing on it, under the water, rows and rows of them.",
      sfx=[(0.4, "eyes", dict(g=0.3)), (0.4, "bubbles", dict(dur=3, g=0.15))]),
    B(s_boat_night, [("VANE", "They're not going down. The light isn't working.")], lead=0.3, cam=dict(z=(1.2, 1.3), c0=(600, 420))),
    B(s_boat_night, [("JUNE", "Rule six. They learn.")], lead=0.4),
    B(s_lamp_pop, ["The searchlight flickers.", "And pops."], hud=dict(water=7, flares=2, clock="10:41 PM"), sfx=[("v1+0.2", "impact", dict(g=0.5, size=0.5)), ("v1+0.2", "click", dict(g=0.5))]),
    B(s_lamp_pop, "In the dark, the eyes rise to the surface all around the boat. Close enough to touch the hull.", mus="silence",
      sfx=[(0.3, "heart", dict(dur=6, bpm=96, g=0.5)), (0.5, "bubbles", dict(dur=3, g=0.2))]),
    B(s_front, "You don't know why you do it. You stand up. You walk to the front of the boat.", mus="mystery"),
    B(s_front, "And the water parts.", min=4.0, sfx=[(0.8, "whoosh", dict(dur=2.5, g=0.35, lo=100, hi=1500)), (1.0, "sting", dict(g=0.25, chord=[261.6, 329.6, 392]))]),
    B(s_part_td, "Not from the light. From you. The eyes slide away from the boat like you're pushing them with your hands.",
      sfx=[(0.3, "bubbles", dict(dur=4, g=0.2, rate=20))]),
    B(s_radio, [("HALE_R", "Did I hear that right? They're... letting you through?")], lead=0.4, sfx=[(0.2, "static", dict(dur=5, g=0.08))]),
    B(s_part_td, "Rule eight. They make way for you.", plate=("RULE 8", "THEY MAKE WAY FOR YOU"), cam=None,
      sfx=[(0.05, "impact", dict(g=0.45, size=0.6))]),
    # ---- THE GATE HOUSE ----
    B(s_key, [("JUNE", "It's like you're a key.")], lead=0.4, mus="mystery"),
    B(s_key, [("VANE", "Or a door.")], lead=0.5, min=3.0),
    B(s_approach, "Out where the Harbor Gate used to be, a small concrete building sticks out of the water. The gate house.",
      chapter="The gate house", mus="mystery", amb=AMB_HARB, hud=dict(water=7, flares=2, clock="11:12 PM")),
    B(s_gate_house, [("JUNE", "Eleven twelve. Forty-eight minutes until the roof goes under.")], lead=0.4, cam=dict(z=(1.0, 1.1), c0=(640, 400))),
    B(s_gate_house, "And all around it, they're standing in the water. Dozens of them. In rings. Not moving. Just... watching it.",
      cam=dict(z=(1.0, 1.2), c0=(640, 420)), sfx=[(0.5, "eyes", dict(g=0.3))]),
    B(s_gate_house, "Like people waiting outside a hospital room.", cam=dict(z=(1.2, 1.3), c0=(640, 420)), min=4.0, mus="tender"),
    B(s_vane_tries, "Vane tries to step onto the gate house wall. Every red eye in the ring turns toward him.",
      mus="tension", sfx=[(0.9, "eyes", dict(g=0.5)), (1.0, "growl", dict(dur=2, g=0.3, f0=60))]),
    B(s_vane_tries, [("VANE", "...All right. All right. I'm staying in the boat.")], lead=0.4),
    B(s_you_step, "But when you step off the boat, they move aside. Like a door opening.", sfx=[(0.6, "steps", dict(dur=3, rate=1.6, kind="wet", g=0.3))]),
    B(s_you_step, "Radar walks right beside you. He isn't growling. Not once.", cam=dict(z=(1.3, 1.4), c0=(480, 440))),
    B(s_handprints, "The gate house walls are covered in handprints. Small ones. Hundreds of them. All going around and around the walls.",
      mus="dread", sfx=[(0.5, "heart", dict(dur=5, bpm=70, g=0.35))]),
    B(s_handprints, "Like someone was looking for a way out. Or a way in.", cam=dict(z=(1.1, 1.25)), min=4.0),
    B(s_roof_hatch, "On the roof there's a hatch. Pale light leaks around the edges. You pull it open.",
      sfx=[(0.6, "slam", dict(g=0.3, metal=True))], hud=dict(water=7, flares=2, clock="11:31 PM")),
    # ---- INSIDE ----
    B(s_inside, "Below you is the gate's control room. Flooded up to the chest. Old panels still blinking under the water.",
      chapter="The girl", mus="mystery", amb=dict(room=0.6, deep=0.5, water=0.3), sfx=[(0.3, "splash", dict(size=0.4, g=0.3))]),
    B(s_panels, "Every panel has a label. In handwriting you've seen before. On a note about tomatoes.", sfx=[(0.6, "tick", dict(g=0.2))]),
    B(s_radio, [("HALE_R", "Third panel from the left. The big red lever. If that's up, the sea is open. Pull it down, the gate closes.")], lead=0.4,
      sfx=[(0.2, "static", dict(dur=7, g=0.08))]),
    B(s_inside, "In the middle of the room, next to the big red lever that opens the gate, someone small is standing very still.",
      cam=dict(z=(1.0, 1.25), c0=(640, 380), c1=(730, 420))),
    B(s_inside, "A yellow raincoat. The hood is up.", cam=dict(z=(1.25, 1.5), c0=(730, 430)), min=3.6, sfx=[(0.3, "heart", dict(dur=4, bpm=70, g=0.4))]),
    B(s_coat, "The raincoat is still bright yellow. Like it never got old. Like no time has passed for her at all.", mus="tender"),
    B(s_inside, "She's facing the lever. Her hand is on it. Like she's been holding it closed for a very long time.",
      cam=dict(z=(1.3, 1.6), c0=(780, 360))),
    B(s_inside, "Radar whines. But it isn't fear. His tail is going so hard the water splashes.", cam=dict(z=(1.2, 1.3), c0=(700, 430)),
      sfx=[(0.3, "whimper", dict(g=0.25)), (1.0, "splash", dict(size=0.2, g=0.2))]),
    B(s_you_lily, "You say her name. Lily.", mus="silence", min=3.6),
    B(s_you_lily, "Radar jumps into the water and paddles straight to her.", sfx=[(0.2, "splash", dict(size=0.6, g=0.4)), (0.8, "paddle", dict(g=0.25))]),
    B(s_lily_turn, "She turns around.", min=3.6, sfx=[(0.4, "bubbles", dict(dur=1.2, g=0.2))]),
    B(s_lily_close, "Her eyes aren't red.", min=3.4, mus="dread"),
    B(s_lily_close, "They're white. Like yours.", min=3.6, sfx=[("v+0.3", "sting", dict(g=0.3, chord=[220, 261.6, 329.6, 440]))]),
    B(s_lily_close, "She reaches out one hand. And touches Radar's head. Like she's checking he's real.", mus="tender", sfx=[(1.0, "whimper", dict(g=0.2))]),
    B(s_lily_close, [("LILY", "You came back too.")], lead=0.8, min=4.2, fadeout=0.8),
    B(s_end, "Episode seven. Lily.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=196))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 1.0
    control_flooded(c, t, 430, lily_k=1.0, lily_turn=1.0, you_x=None)
    vignette(c, 0.5)
    text(c, "SHE CAME", 330, 120, 72, WHITE, 1.0)
    text(c, "BACK TOO", 330, 205, 72, YELLOW, 1.0)

def thumb2(c):
    t = 1.0
    c.set_source_rgb(0.03, 0.03, 0.07); c.paint()
    for i in range(160):
        x = 30 + (i * 83) % 1220; y = 20 + (i * 47) % 680
        dx = x - 640
        if abs(dx) < 260: x += (1 if dx >= 0 else -1) * (260 - abs(dx)) * 0.9
        under_eyes(c, x, y, 10, t, 1.0, i, 0.4)
    c.set_source_rgb(0.88, 0.88, 0.9); c.save(); c.translate(640, 420); c.scale(0.45, 1); c.arc(0, 0, 90, 0, 2 * PI); c.restore(); c.fill()
    td(c, 640, 380, 12, -PI / 2, 0, rim=GOLD, pack=True)
    text(c, "THEY MOVE", 640, 110, 70, WHITE, 1.0)
    text(c, "FOR HIM", 640, 190, 70, RED, 1.0)

def thumb3(c):
    t = 1.0
    s_gate_house(c, t, 5, None)
    vignette(c, 0.5)
    text(c, "WHAT ARE THEY", 640, 110, 62, WHITE, 1.0)
    text(c, "WAITING FOR?", 640, 185, 62, (0.75, 0.9, 1.0), 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Episode 6 — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. The Girl In The Yellow Raincoat (31 chars)  ← recommended
2. The Harbor | The Waterline Ep. 6
3. The Water Parted For Him

Playlist: **The Waterline | Episode 6**

## Description
The Harbor Cafe recording shows why you walked into the water three years ago: a seven-year-old girl in a yellow raincoat, running after a puppy named Radar.

Her name was Lily. Her father owns the Spire.

Now June's harbor camera has found something warm in the middle of a thousand cold shapes, out at the old gate house, and you have two hours before midnight puts its roof under water.

Rule eight: they make way for you.

What is she guarding? Tell us your theory.

Chapters
{ch}

Previously: Episode 5, The Tower Kept The Light For Itself. Next: Episode 7, Lily.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, flood survival, yellow raincoat, survival story animated, stick figure animation, dark survival story, animated mystery, plot twist animation, the waterline, stickman series

## Pinned comment
Lily's hand is on the gate's manual lever. Is she holding it closed, or trying to open it? And why do the others stand around the gate house like they're waiting?

## Thumbnails (in this folder)
- thumb1: the flooded control room, Lily in the yellow raincoat with white eyes by the red lever. Text "SHE CAME / BACK TOO". Recommended main.
- thumb2: top-down, thousands of red eyes parting around one boat. Text "THEY MOVE / FOR HIM".
- thumb3: the gate house with rings of figures standing in the water. Text "WHAT ARE THEY / WAITING FOR?".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
