# THE WATERLINE - Episode 4: "The Clock Tower"
from common import *
from core import B
from ep02 import hale, PURPLE, HALE_RIM
from ep03 import s_tower_top as ep3_tower_top, spire_lit

EP = dict(num=4, file="WL04_The_Clock_Tower", title="Someone Rings The Bell Every Midnight",
          card="THE CLOCK TOWER")
VOICES = {"HALE": ("bm_george", 0.9, "narrator", "HALE"), "WREN": ("bf_emma", 0.92, "narrator", "WREN"),
          "WATER": ("af_sky", 0.85, "far", "THE WATER")}
YS = 170; DS = 80
LANT = (1.0, 0.72, 0.38)
WREN_RIM = (1.0, 0.78, 0.5)
BRICK = (0.11, 0.08, 0.09)

# ---------------- props ----------------
def wren(c, x, gy, s, pose, face=1, t=0.0, hood=True, lantern=True, a=1.0):
    j = fig(c, x, gy, s, pose, face, rim=WREN_RIM, rimw=0.8, eyes="white", alpha=a)
    hx, hy = j["head"]; r = j["r"]
    if hood:
        c.set_source_rgba(0.16, 0.12, 0.1, a)
        c.move_to(hx - face * r * 1.4, hy + r * 1.2); c.curve_to(hx - face * r * 1.8, hy - r * 1.6, hx + face * r * 0.9, hy - r * 1.9, hx + face * r * 1.25, hy - r * 0.2)
        c.line_to(hx + face * r * 0.7, hy - r * 0.9); c.curve_to(hx - face * r * 0.3, hy - r * 1.2, hx - face * r * 0.9, hy, hx - face * r * 0.6, hy + r * 1.2)
        c.close_path(); c.fill()
    if lantern:
        lx, ly = j["hand1"]
        lantern_draw(c, lx, ly + s * 0.06, s * 0.09, t, a)
    return j

def lantern_draw(c, x, y, s, t, a=1.0):
    glow(c, x, y, s * 14, LANT, 0.3 * a)
    c.set_source_rgba(0.1, 0.08, 0.06, a); c.set_line_width(max(1, s * 0.15))
    c.move_to(x, y - s * 1.6); c.line_to(x, y - s * 1.1); c.stroke()
    c.rectangle(x - s * 0.7, y - s * 1.1, s * 1.4, s * 0.25); c.fill(); c.rectangle(x - s * 0.7, y + s * 0.85, s * 1.4, s * 0.25); c.fill()
    c.set_source_rgba(1, 0.85 + 0.1 * math.sin(t * 9), 0.55, a); c.rectangle(x - s * 0.55, y - s * 0.85, s * 1.1, s * 1.7); c.fill()

def gear(c, x, y, r, teeth, ang, col=(0.22, 0.18, 0.15)):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgb(*col)
    c.new_path()
    for i in range(teeth * 2):
        a0 = i * PI / teeth; rr = r if i % 2 == 0 else r * 0.88
        c.arc(0, 0, rr, a0, a0 + PI / teeth)
    c.close_path(); c.fill()
    c.set_source_rgb(*mixc(col, (0, 0, 0), 0.45)); c.arc(0, 0, r * 0.62, 0, 2 * PI); c.fill()
    c.set_source_rgb(*col)
    for k in range(5):
        c.save(); c.rotate(k * 2 * PI / 5); c.rectangle(-r * 0.06, 0, r * 0.12, r * 0.62); c.restore(); c.fill()
    c.arc(0, 0, r * 0.14, 0, 2 * PI); c.fill()
    c.restore()

def brick_wall(c, light=0.0, col=BRICK, lcol=FLARE):
    c.set_source_rgb(*col); c.rectangle(-400, -2000, W + 800, 5000); c.fill()
    c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(2)
    for y in range(-2000, 3000, 34):
        c.move_to(-400, y); c.line_to(W + 400, y); c.stroke()
        off = 0 if (y // 34) % 2 else 40
        for x in range(-400 + off, W + 400, 80): c.move_to(x, y); c.line_to(x, y + 34); c.stroke()

def interior_lower(c, t, light=0.0, flare_xy=None, flare_life=1.0, wy=600, eyes=0.0, climbers=0.0, shafts=0.6, lantern_xy=None, seed=0):
    brick_wall(c)
    for k in range(4):
        x = 150 + k * 320
        c.set_source_rgba(1, 0.95, 0.85, 0.05 * shafts)
        c.move_to(x, -200); c.line_to(x + 20, -200); c.line_to(x + 160, wy); c.line_to(x + 120, wy); c.close_path(); c.fill()
    for i in range(5):
        y0 = wy - i * 220
        x0, x1 = (120, 1160) if i % 2 == 0 else (1160, 120)
        c.set_source_rgb(0.2, 0.16, 0.15)
        c.move_to(x0, y0 + 40); c.line_to(x1, y0 - 180); c.line_to(x1, y0 - 162); c.line_to(x0, y0 + 58); c.close_path(); c.fill()
        c.set_source_rgba(0.6, 0.5, 0.45, 0.5); c.set_line_width(2); c.move_to(x0, y0 + 40); c.line_to(x1, y0 - 180); c.stroke()
        c.rectangle(min(x0, x1) - 60 if x1 < x0 else x1 - 20, y0 - 180, 80, 14) if False else None
    lights = []
    if flare_xy:
        fx, fy = flare_xy
        glow(c, fx, fy, 900 * flare_life, FLARE, 0.35 * flare_life)
        tint(c, FLARE, 0.12 * flare_life)
        lights.append((fx, 700 * flare_life))
    if lantern_xy:
        glow(c, lantern_xy[0], lantern_xy[1], 600, LANT, 0.3); lights.append((lantern_xy[0], 420))
    refl = [(flare_xy[0], FLARE, 0.8 * flare_life, 160)] if flare_xy else []
    water(c, t, wy, "night", refl=refl, seed=51, alpha=0.92)
    if eyes > 0:
        eyes_rise(c, t, wy, [140 + i * 110 for i in range(10)], 50, 14, eyes, s=14, seed=seed, body=0.6, lit=lights)
    if climbers > 0:
        for i in range(5):
            u = clamp(climbers * 1.4 - i * 0.15)
            x = 1120 - i * 150 - u * 60
            y = wy + 40 - (1160 - x) / 1040 * 220
            a = u
            for (lx, lr) in lights:
                a *= clamp(abs(x - lx) / lr * 1.6 - 0.6) if lr > 0 else 1
            if a > 0.02: climber(c, x, min(y, wy - 4), 120, walk(t * 3 + i, 0.25, 0.2), -1, t, a=a)
    if light > 0: dark(c, 0.0)

def gears_set(c, t, light=0.3, flare_xy=None, flare_life=1.0, lantern_xy=None):
    brick_wall(c, col=(0.09, 0.07, 0.08))
    sp = t * 0.15
    gear(c, 330, 260, 230, 24, sp)
    gear(c, 640, 120, 140, 16, -sp * 230 / 140 + 0.1)
    gear(c, 980, 330, 260, 28, sp * 0.8)
    gear(c, 760, 520, 110, 12, -sp * 2.0)
    pa = math.sin(t * 1.7) * 0.35
    c.save(); c.translate(640, -40); c.rotate(pa)
    c.set_source_rgb(0.25, 0.2, 0.15); c.set_line_width(8); c.move_to(0, 0); c.line_to(0, 620); c.stroke()
    c.arc(0, 640, 45, 0, 2 * PI); c.fill(); c.restore()
    c.set_source_rgb(0.06, 0.05, 0.06)
    c.move_to(-100, 700); c.line_to(1400, 360); c.line_to(1400, 380); c.line_to(-100, 720); c.close_path(); c.fill()
    if flare_xy:
        glow(c, flare_xy[0], flare_xy[1], 900 * flare_life, FLARE, 0.3 * flare_life); tint(c, FLARE, 0.1 * flare_life)
    if lantern_xy: glow(c, lantern_xy[0], lantern_xy[1], 600, LANT, 0.3)
    dark(c, clamp(0.55 - light))

def stair_y(x):  # gears_set stair line
    return 700 - (x + 100) / 1500 * 340

def belfry(c, t, swing=0.0, lantern_xy=(320, 420), louver_view=True, wy_out=None, eyes_out=0.0, gold=0.0):
    c.set_source_rgb(0.07, 0.055, 0.06); c.paint()
    if louver_view:
        c.save(); c.rectangle(860, 160, 320, 360); c.clip()
        sky(c, t, "night", moon_xy=(1100, 200)); water(c, t, wy_out or 420, "night", seed=52)
        if eyes_out > 0: eyes_rise(c, t, wy_out or 420, [880 + i * 40 for i in range(8)], 40, 10, eyes_out, s=8, seed=7, body=0.4)
        c.restore()
        c.set_source_rgb(0.05, 0.04, 0.05)
        for k in range(9): c.rectangle(860, 160 + k * 40, 320, 14); c.fill()
        c.set_line_width(8); c.rectangle(860, 160, 320, 360); c.stroke()
    brick_wall(c, col=(0.08, 0.06, 0.07)) if False else None
    c.set_source_rgb(0.12, 0.1, 0.1); c.rectangle(0, 600, W, 200); c.fill()
    c.set_source_rgb(0.05, 0.04, 0.05); c.rectangle(560, 0, 160, 60); c.fill()
    c.save(); c.translate(640, 60); c.rotate(swing)
    if gold > 0: glow(c, 0, 220, 420 + 200 * gold, GOLD, 0.35 * gold)
    g = cairo.LinearGradient(-170, 0, 170, 0)
    g.add_color_stop_rgb(0, 0.45, 0.3, 0.12); g.add_color_stop_rgb(0.5, 0.85, 0.62, 0.28); g.add_color_stop_rgb(1, 0.4, 0.27, 0.1)
    c.set_source(g)
    c.move_to(-60, 20); c.curve_to(-70, 120, -120, 200, -170, 300); c.line_to(170, 300); c.curve_to(120, 200, 70, 120, 60, 20); c.close_path(); c.fill()
    c.set_source_rgb(0.3, 0.2, 0.08); c.rectangle(-178, 292, 356, 18); c.fill()
    c.set_source_rgb(0.2, 0.15, 0.08); c.arc(0, 300, 26, 0, PI); c.fill()
    c.restore()
    c.set_source_rgb(0.55, 0.48, 0.36); c.set_line_width(5)
    c.move_to(640 + 150 * math.sin(swing), 60 + 150); c.curve_to(560, 400, 520, 520, 500, 620); c.stroke()
    if lantern_xy:
        glow(c, lantern_xy[0], lantern_xy[1], 700, LANT, 0.32)
    c.set_source_rgb(0.1, 0.08, 0.08); c.rectangle(180, 596, 220, 12); c.fill()

def lifeboat(c, x, y, s=1.0, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgb(0.95, 0.45, 0.12)
    c.move_to(-110 * s, -30 * s); c.line_to(110 * s, -30 * s); c.curve_to(100 * s, 10 * s, 60 * s, 22 * s, 0, 22 * s); c.curve_to(-60 * s, 22 * s, -100 * s, 10 * s, -110 * s, -30 * s); c.fill()
    c.set_source_rgb(0.9, 0.9, 0.9); c.rectangle(-104 * s, -30 * s, 208 * s, 5 * s); c.fill()
    c.set_source_rgba(0, 0, 0, 0.3); c.rectangle(-80 * s, -18 * s, 160 * s, 3 * s); c.fill()
    c.restore()

def flare_gun(c, x, y, s=1.0, t=0.0, fire=0.0):
    c.save(); c.translate(x, y)
    c.set_source_rgb(0.95, 0.42, 0.1)
    c.rectangle(-140 * s, -40 * s, 220 * s, 70 * s); c.fill()
    c.arc(80 * s, -5 * s, 35 * s, -PI / 2, PI / 2); c.fill()
    c.move_to(-120 * s, 30 * s); c.line_to(-60 * s, 30 * s); c.line_to(-80 * s, 160 * s); c.line_to(-150 * s, 160 * s); c.close_path(); c.fill()
    c.set_source_rgb(0.1, 0.1, 0.1); c.arc(110 * s, -5 * s, 18 * s, 0, 2 * PI); c.fill()
    c.restore()

def sky_flare(c, x, y, t, life=1.0, chute=True):
    if life <= 0: return
    glow(c, x, y, 1100 * life, FLARE, 0.28 * life)
    if chute:
        c.set_source_rgba(0.9, 0.9, 0.9, 0.6 * life); c.arc(x, y - 60, 30, PI, 2 * PI); c.fill()
        c.set_line_width(1); c.move_to(x - 30, y - 60); c.line_to(x, y); c.move_to(x + 30, y - 60); c.line_to(x, y); c.stroke()
    flare_fx(c, x, y, 7, t, 9, life)

def harbor_gate_under(c, t, wy, k=1.0):
    for i in range(5):
        x = 120 + i * 240
        c.set_source_rgba(0.25, 0.3, 0.4, 0.28 * k); c.rectangle(x, wy + 70, 150, 200); c.fill()
        c.set_source_rgba(0.6, 0.7, 0.9, 0.15 * k); c.rectangle(x, wy + 70, 150, 4); c.fill()

def cafe_flashback(c, t, flood=0.0):
    c.set_source_rgb(0.16, 0.15, 0.17); c.paint()
    c.set_source_rgb(0.08, 0.08, 0.1); c.rectangle(700, 80, 460, 300); c.fill()
    c.save(); c.rectangle(700, 80, 460, 300); c.clip()
    vgrad(c, [(0, (0.05, 0.05, 0.08)), (1, (0.12, 0.12, 0.16))], 80, 380)
    rain(c, t, 1.0, 0.4)
    if flood > 0:
        water(c, t, lerp(380, 60, flood), "storm", seed=53)
    c.restore()
    c.set_source_rgb(0.2, 0.19, 0.21); c.set_line_width(10); c.rectangle(700, 80, 460, 300); c.stroke()
    c.move_to(930, 80); c.line_to(930, 380); c.stroke()
    c.set_source_rgb(0.1, 0.09, 0.11); c.rectangle(300, 470, 300, 14); c.fill(); c.rectangle(440, 484, 20, 160); c.fill()
    c.set_source_rgb(0.85, 0.85, 0.8); c.rectangle(410, 450, 26, 20); c.fill()
    text(c, "6", 450, 440, 26, (0.8, 0.8, 0.8), 0.7, shadow=False)
    fig(c, 300, 640, 210, SIT, 1, rim=(0.75, 0.75, 0.78), rimw=0.8, pack=True)
    fig(c, 760, 640, 200, P(a1=(1.3, 0.6), a2=(0.2, 0.2)), -1, rim=(0.75, 0.75, 0.78), rimw=0.8)
    text(c, "11:58", 1060, 60, 30, (0.9, 0.3, 0.3), 0.8, shadow=False)
    if flood > 0:
        water(c, t, lerp(H + 20, 380, flood), "storm", seed=54, alpha=0.85)
    tint(c, (0.5, 0.5, 0.55), 0.25)

# ---------------- shots ----------------
def s_c_gears(c, t, d, K): gears_set(c, t, light=0.35, lantern_xy=(1000, 80))
def s_c_stairs(c, t, d, K): interior_lower(c, t, wy=560, eyes=1.0, shafts=0.2, climbers=seg(t, 1.0, d) * 0.6)

def s_c_ringer(c, t, d, K):
    sw = 0.25 * math.sin(t * 2.2) * seg(t, 1.0, 2.0)
    belfry(c, t, sw, lantern_xy=(470, 430), wy_out=430, eyes_out=1.0)
    wren(c, 480, 600, 230, P(a1=(2.6, 0.4), a2=(0.2, 0.3)), 1, t, lantern=False)
    lantern_draw(c, 400, 560, 14, t)
    dark(c, 0.15)

def s_c_bell(c, t, d, K):
    sw = 0.3 * math.sin(t * 2.2)
    belfry(c, t, sw, lantern_xy=None, louver_view=False, gold=pulses(t, [0.3, 2.2], 1.2))

def s_title(c, t, d, K):
    title_card(c, t, d, ep="EPISODE 4", name=EP["card"])

def s_tower_dawn(c, t, d, K, pose_h=None):
    sky(c, t, "dawn", moon_xy=None)
    far_city(c, t, 560, "dawn", spire_x=None)
    water(c, t, 560, "dawn", seed=42, refl=((1000, (1, 0.8, 0.5), 0.4, 160),))
    spire_lit(c, t, 1000, 560, 1.15, "dawn")
    c.save(); c.translate(250, 0); clock_tower(c, 0, 760, 0.55, t, "dawn", 0.0, 7.2); c.restore()
    c.set_source_rgb(0.12, 0.1, 0.15); c.rectangle(-100, 520, 720, 300); c.fill()
    hero(c, 360, 520, 160, STAND, 1, t)
    dog(c, 440, 520, 70, 1, t, "sit")
    hale(c, 230, 520, 150, pose_h or SIT, 1, t)

def s_hale_ankle(c, t, d, K):
    k = seg(t, 0.4, 1.2) * (1 - seg(t, 1.8, 2.4))
    s_tower_dawn(c, t, d, K, pose_h=mix(SIT, STAND, k))

def s_hale_close(c, t, d, K, light="gold"):
    c.set_source_rgb(0.05, 0.04, 0.08); c.paint()
    vgrad(c, [(0, (0.16, 0.13, 0.3)), (1, (0.5, 0.38, 0.5))])
    dark(c, 0.3)
    face_close(c, t, x=600, look=(0.6, 0.1), light=light, rimcol=HALE_RIM, blink_at=(1.4,))
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(5)
    for ex in (572, 682): c.arc(ex, 410, 32, 0, 2 * PI); c.stroke()

def s_choice(c, t, d, K):
    sky(c, t, "dawn", moon_xy=None)
    far_city(c, t, 560, "dawn", spire_x=None)
    water(c, t, 560, "dawn", seed=42)
    spire_lit(c, t, 980, 560, 1.0, "dawn")
    c.save(); c.translate(300, 0); clock_tower(c, 0, 760, 0.55, t, "dawn", 0.0, 7.2); c.restore()
    a1 = seg(t, K.vs(0), K.vs(0) + 0.5) if K.v else 1; a2 = seg(t, K.vs(1), K.vs(1) + 0.5) if len(K.v) > 1 else 1
    glow(c, 980, 300, 200, GOLD, 0.3 * a1); glow(c, 300, 380, 200, GOLD, 0.3 * a2)
    text(c, "THE SPIRE", 980, 500, 30, WHITE, a1); text(c, "THE CLOCK TOWER", 300, 500, 30, WHITE, a2)

def s_dog_choice(c, t, d, K):
    s_tower_dawn(c, t, d, K)
    glow(c, 250, 300, 150, GOLD, 0.2 * seg(t, K.vs(1), K.vs(1) + 1.0) if len(K.v) > 1 else 0)

def s_platform(c, t, d, K, lower=0.0):
    sky(c, t, "day"); wy = 600
    far_city(c, t, wy, "day", spire_x=1150, beam=False, spire_scale=0.7)
    c.set_source_rgb(0.3, 0.29, 0.36); c.rectangle(560, -100, 120, 900); c.fill()
    c.set_source_rgb(0.22, 0.21, 0.27); c.rectangle(500, 250, 420, 16); c.fill()
    c.set_line_width(5); c.move_to(880, 266); c.line_to(880, 200); c.line_to(820, 200); c.stroke()
    by = lerp(320, wy - 6, ease(lower))
    c.set_source_rgb(0.4, 0.38, 0.36); c.set_line_width(2); c.move_to(820, 200); c.line_to(820, by - 30); c.stroke()
    water(c, t, wy, "day", seed=55)
    lifeboat(c, 820, by, 0.9, 0.02 * math.sin(t * 2))
    hero(c, 760, 250, 70, P(lean=0.2, a1=(1.4, 0.5), a2=(1.2, 0.6)), 1, t)

def s_kit(c, t, d, K):
    c.set_source_rgb(0.12, 0.11, 0.14); c.paint()
    glow(c, 640, 360, 600, (1, 0.9, 0.8), 0.08)
    c.set_source_rgb(0.95, 0.45, 0.12); c.rectangle(260, 380, 760, 260); c.fill()
    c.set_source_rgb(0.2, 0.2, 0.22); c.rectangle(300, 420, 300, 160); c.fill()
    c.set_source_rgb(1, 1, 1); c.rectangle(430, 450, 40, 100); c.fill(); c.rectangle(400, 480, 100, 40); c.fill()
    c.set_source_rgb(0.55, 0.4, 0.25)
    for k in range(2): c.save(); c.translate(780, 440 + k * 60); c.rotate(-0.1); c.rectangle(-150, -10, 300, 20); c.restore(); c.fill()
    c.set_source_rgb(0.85, 0.85, 0.85); c.rectangle(660, 560, 200, 60); c.fill()

def s_gun(c, t, d, K):
    c.set_source_rgb(0.08, 0.07, 0.1); c.paint()
    glow(c, 640, 360, 600, FLARE, 0.12)
    flare_gun(c, 600, 340, 1.6, t)
    for k in range(3):
        a = seg(t, 1.0 + k * 0.4, 1.4 + k * 0.4)
        c.set_source_rgba(0.85, 0.15, 0.1, a); c.rectangle(860 + k * 70, 480, 40, 110); c.fill()
        c.set_source_rgba(0.9, 0.8, 0.3, a); c.rectangle(860 + k * 70, 480, 40, 22); c.fill()

def s_row(c, t, d, K, mood="day", harbor=0.0, eyes=0.0):
    sky(c, t, mood); wy = 500
    far_city(c, t, wy, mood, off=t * 10, spire_x=None)
    c.save(); c.translate(1100, 0); clock_tower(c, 0, 760, 0.6, t, mood, 0.0, 14.5); c.restore()
    water(c, t, wy, mood, seed=56)
    if harbor > 0: harbor_gate_under(c, t, wy, harbor)
    if eyes > 0: eyes_rise(c, t, wy, [80 + i * 100 for i in range(12)], 150, 110, eyes, s=10, seed=9, body=0.4)
    by = wy + 2 * math.sin(t * 1.5)
    lifeboat(c, 560, by, 1.6)
    top = by - 46
    hero(c, 580, top, 150, mix(PADDLE1, PADDLE2, (math.sin(t * 2.6) + 1) / 2), -1, t)
    hale(c, 740, top, 140, SIT, -1, t)
    dog(c, 420, top, 64, -1, t, "sit")

def s_td_row(c, t, d, K):
    td_set(c, t, K, "day", 7.5, beam=False)
    x = lerp(3500, 3000, t / d); y = lerp(1500, 1900, t / d)
    c.set_source_rgb(0.95, 0.45, 0.12); c.save(); c.translate(x, y); c.rotate(2.4); c.scale(1.8, 0.7); c.arc(0, 0, 20, 0, 2 * PI); c.restore(); c.fill()

def s_tower_day(c, t, d, K, mood="day", boat=True):
    sky(c, t, mood); wy = 560
    far_city(c, t, wy, mood, spire_x=None)
    clock_tower(c, 640, 760 + 260, 1.25, t, mood, 0.0, 15.2)
    water(c, t, wy, mood, seed=57, refl=((640, GOLD, 0.25, 120),))
    c.set_source_rgb(0.02, 0.02, 0.03); c.rectangle(705, 400, 50, 70); c.fill()
    if boat: lifeboat(c, 840, wy + 2 * math.sin(t * 1.5), 0.8)

def s_window_in(c, t, d, K):
    s_tower_day(c, t, d, K)
    k = seg(t, 0.6, d - 0.5)
    hero(c, lerp(820, 730, k), lerp(540, 470, k), 50, CROUCH if k < 0.9 else STAND, -1, t)

def s_dark_inside(c, t, d, K):
    interior_lower(c, t, wy=640, shafts=1.0)
    hero(c, 300, 600, 150, STAND, 1, t); hale(c, 200, 600, 140, STAND, 1, t); dog(c, 400, 600, 60, 1, t, "sit")
    dark(c, 0.25)

def s_gears_look(c, t, d, K):
    gears_set(c, t, light=0.5)
    hero(c, 300, stair_y(300), 130, P(lean=-0.25), 1, t)
    hale(c, 190, stair_y(190), 120, P(lean=-0.15), 1, t)

def s_down_dark(c, t, d, K, climb=0.0):
    interior_lower(c, t, wy=560, eyes=1.0, shafts=0.15, climbers=climb)
    dark(c, 0.25)

def s_fire_up(c, t, d, K):
    ft = K.vs(0) + 1.0 if K.v else 1.0
    fy = lerp(560, -300, eout((t - ft) / 1.2)) if t > ft else 560
    interior_lower(c, t, wy=560, eyes=1.0, shafts=0.15, climbers=1.0, flare_xy=(640, fy) if t > ft else None, flare_life=1.0)
    if t > ft: sky_flare(c, 640, fy, t, 1.0, chute=False)
    if abs(t - ft) < 0.15: c.set_source_rgba(1, 0.7, 0.5, 0.6); c.paint()

def s_red_inside(c, t, d, K):
    interior_lower(c, t, wy=560, eyes=1.0, shafts=0.15, climbers=1.0 - seg(t, 0.2, 2.0), flare_xy=(640, 80 + t * 20), flare_life=1.0)
    sky_flare(c, 640, 80 + t * 20, t, 1.0)

def s_climb_up(c, t, d, K, life=1.0):
    gears_set(c, t, light=0.4, flare_xy=(640, 300 + t * 15), flare_life=life)
    x = lerp(100, 700, t / d)
    hero(c, x, stair_y(x), 130, walk(t * 5, 0.3, 0.1), 1, t)
    hale(c, x - 80, stair_y(x - 80), 120, walk(t * 5 + 1, 0.25, 0.1), 1, t)
    dx = x + 90 + 60 * math.sin(t * 2)
    dog(c, dx, stair_y(dx), 56, 1 if math.cos(t * 2) > 0 else -1, t, "run")
    sky_flare(c, 640, 300 + t * 15, t, life)

def s_tooth(c, t, d, K):
    gears_set(c, t, light=0.5, flare_xy=(500, 200), flare_life=0.6)
    hero(c, 820, stair_y(820), 130, CROUCH, 1, t)
    hale(c, 700, stair_y(700), 120, mix(STAND, CROUCH, 0.5), 1, t)

def s_flare_out(c, t, d, K):
    interior_lower(c, t, wy=560, eyes=1.0, shafts=0.1, flare_xy=(640, 520), flare_life=clamp(1 - t / 2.0))
    sky_flare(c, 640, 520 + min(t, 2) * 20, t, clamp(1 - t / 2.0))
    dark(c, 0.3 * seg(t, 1.5, 2.5))

def s_wet_steps(c, t, d, K):
    interior_lower(c, t, wy=560, eyes=1.0, shafts=0.05, climbers=0.4 + 0.6 * seg(t, 0.5, d))
    dark(c, 0.5)

def s_lantern_above(c, t, d, K):
    gears_set(c, t, light=0.1, lantern_xy=(1100, -40 + 40 * seg(t, 0.3, 1.5)))
    hero(c, 600, stair_y(600), 130, P(lean=-0.3), 1, t)
    hale(c, 480, stair_y(480), 120, P(lean=-0.2), 1, t)
    dog(c, 690, stair_y(690), 56, 1, t, "sit")
    lantern_draw(c, 1100, -40 + 40 * seg(t, 0.3, 1.5) + 80, 12, t)

def s_trapdoor(c, t, d, K):
    belfry(c, t, 0.0, lantern_xy=(480, 420))
    k = seg(t, 0.3, 1.6)
    c.set_source_rgb(0.02, 0.02, 0.03); c.rectangle(180, 598, 220, 10); c.fill()
    hero(c, 290, lerp(760, 600, k), 170, mix(CROUCH, STAND, k), 1, t)
    wren(c, 470, 600, 190, P(lean=0.3, a1=(1.6, 0.4), a2=(1.4, 0.4)), -1, t)
    if t > 1.8:
        c.save(); c.translate(180, 600); c.rotate(-1.4 * (1 - seg(t, 1.8, 2.1))); c.set_source_rgb(0.16, 0.12, 0.1); c.rectangle(0, -10, 220, 12); c.restore(); c.fill()

def belfry_group(c, t, wren_pose=None, hero_pose=None, hale_pose=None, gold=0.0, swing=0.0, radar_mode="sit"):
    belfry(c, t, swing, lantern_xy=(780, 470), gold=gold, wy_out=440, eyes_out=1.0)
    hale(c, 230, 600, 160, hale_pose or SIT, 1, t)
    hero(c, 400, 600, 170, hero_pose or STAND, 1, t)
    dog(c, 500, 600, 72, 1, t, radar_mode)
    return wren(c, 780, 600, 175, wren_pose or P(a1=(1.0, 0.8), a2=(0.2, 0.2)), -1, t)

def s_belfry(c, t, d, K): belfry_group(c, t)

def s_wren_close(c, t, d, K, look=(-0.5, 0.1), fear=0.0):
    c.set_source_rgb(0.07, 0.055, 0.06); c.paint()
    glow(c, 400, 500, 500, LANT, 0.35)
    face_close(c, t, x=660, look=look, light="fire", rimcol=WREN_RIM, blink_at=(1.6, 4.4), fear=fear)
    c.set_source_rgb(0.16, 0.12, 0.1)
    c.move_to(660 - 260, 640); c.curve_to(660 - 330, 120, 660 + 300, 80, 660 + 270, 520)
    c.line_to(660 + 200, 360); c.curve_to(660 + 150, 230, 660 - 200, 220, 660 - 210, 640); c.close_path(); c.fill()

def s_full_flood(c, t, d, K):
    for side in (0, 1):
        c.save(); c.rectangle(side * 640, 0, 640, H); c.clip(); c.translate(side * 640 - 320, 0)
        sky(c, t, "night", moon_xy=None)
        wy = 260 if side == 0 else 470
        for i in range(6):
            bh = 150 + (i * 53) % 160
            c.set_source_rgb(0.12, 0.1, 0.18); c.rectangle(340 + i * 100, 560 - bh, 80, bh + 200); c.fill()
        water(c, t, wy, "night", seed=60 + side, alpha=0.95)
        eyes_rise(c, t, wy, [360 + i * 70 for i in range(9)], 40, 10, 1.0, s=10, seed=side, body=0.4)
        c.restore()
    c.set_source_rgb(0, 0, 0); c.rectangle(636, 0, 8, H); c.fill()
    text(c, "NO BELL", 320, 120, 34, RED, 1.0); text(c, "BELL", 960, 120, 34, GOLD, 1.0)
    text(c, "EVERY FLOOR", 320, 170, 20, WHITE, 0.9, spacing=3); text(c, "ONE FLOOR", 960, 170, 20, WHITE, 0.9, spacing=3)

def s_lantern_face(c, t, d, K):
    belfry(c, t, 0, lantern_xy=None, wy_out=440)
    k = seg(t, 0.4, 1.4)
    hero(c, 560, 600, 190, STAND, 1, t)
    j = wren(c, 760, 600, 180, mix(P(a1=(1.0, 0.8), a2=(0.2, 0.2)), P(a1=(2.0, 0.3), a2=(0.2, 0.2)), k), -1, t)
    glow(c, 600, 380, 300, LANT, 0.25 * k)

def s_receipt_show(c, t, d, K):
    c.set_source_rgb(0.05, 0.04, 0.05); c.paint()
    glow(c, 640, 360, 600, LANT, 0.18)
    c.save(); c.translate(640, 380); c.rotate(-0.04)
    c.set_source_rgb(0.85, 0.8, 0.7); c.rectangle(-170, -260, 340, 520); c.fill()
    col = (0.15, 0.13, 0.15)
    text(c, "HARBOR CAFE", 0, -200, 30, col, 1, shadow=False); text(c, "TABLE 6", 0, -150, 22, col, 1, shadow=False)
    text(c, "11:58 PM", 0, 195, 34, (0.75, 0.1, 0.1), 1.0, shadow=False)
    c.restore()

def s_cafe(c, t, d, K, flood=0.0):
    cafe_flashback(c, t, flood)

def s_cafe_flood(c, t, d, K):
    cafe_flashback(c, t, seg(t, 0.5, d - 0.5))
    if t > d - 0.6: c.set_source_rgba(1, 1, 1, seg(t, d - 0.6, d)); c.paint()

def s_you_shock(c, t, d, K):
    c.set_source_rgb(0.07, 0.055, 0.06); c.paint()
    glow(c, 900, 500, 500, LANT, 0.3)
    face_close(c, t, look=(0.3, 0.2), light="fire", fear=0.5, blink_at=(2.2,))

def s_radar_calm(c, t, d, K):
    belfry(c, t, 0, lantern_xy=(780, 470), wy_out=440)
    hero(c, 560, 600, 190, STAND, 1, t)
    dog(c, 640, 600, 100, -1, t, "sit")
    glow(c, 640, 560, 160, GOLD, 0.15)

def s_wren_tired(c, t, d, K):
    belfry_group(c, t, wren_pose=mix(P(a1=(1.0, 0.8), a2=(0.2, 0.2)), SIT, seg(t, 0.3, 1.2)))

def s_clock_face(c, t, d, K):
    c.set_source_rgb(0.04, 0.03, 0.04); c.paint()
    c.save(); c.translate(640, 360); c.scale(5.2, 5.2); c.translate(-470, -440)
    clock_tower(c, 470, 760, 1.0, t, "night", 0.0, lerp(11.983, 12.0, seg(t, K.vs(0), K.vend() + 0.4) if K.v else 1))
    c.restore()

def s_hale_falls(c, t, d, K):
    k = seg(t, 0.3, 1.0) * (1 - seg(t, 1.4, 2.0))
    belfry_group(c, t, wren_pose=SIT, hale_pose=mix(SIT, STAND, k))

def s_rope(c, t, d, K):
    belfry(c, t, 0, lantern_xy=(780, 470), wy_out=440)
    hero(c, 520, 600, 200, P(lean=0.05, a1=(2.8, 0.3), a2=(2.6, 0.4)), 1, t)
    wren(c, 820, 600, 160, SIT, -1, t)

def s_ring(c, t, d, K):
    times = [K.vs(i) for i in range(len(K.v))]
    p = pulses(t, times, 1.4)
    belfry(c, t, 0.3 * math.sin(t * 2.6) * min(1, len([x for x in times if t > x])), lantern_xy=(780, 470), wy_out=440, eyes_out=1.0, gold=p)
    pull = max([clamp(1 - abs(t - x) / 0.5) for x in times] + [0])
    hero(c, 520, 600, 200, mix(P(lean=0.05, a1=(2.8, 0.3), a2=(2.6, 0.4)), P(lean=0.35, l1=(0.6, 0.6), l2=(-0.3, 0.3), a1=(2.0, 0.3), a2=(1.8, 0.4)), pull), 1, t)

def s_eyes_up(c, t, d, K):
    sky(c, t, "night"); wy = 420
    vgrad(c, [(0, (0.03, 0.03, 0.08)), (1, (0.0, 0.0, 0.02))])
    water(c, t, 60, "night", seed=61)
    for i in range(40):
        x = 50 + (i * 131) % 1180; y = 140 + (i * 83) % 560
        under_eyes(c, x, y, 9 + y / 70, t, 1.0, i, 0.5)
    glow(c, 640, -60, 400, GOLD, 0.3 * pulses(t, [0.3, 2.0, 3.7], 1.2))

def s_water_down(c, t, d, K):
    sky(c, t, "night", moon_xy=(1050, 110)); jt = K.vs(0) + 0.6 if K.v else 0.6
    wy = lerp(560, 640, eout((t - jt) / 1.2))
    far_city(c, t, wy, "night", spire_x=1150, beam=False, spire_scale=0.7)
    clock_tower(c, 470, 760 + 120, 0.9, t, "night", 0.4, 12.0)
    c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(2); c.set_dash([10, 8]); c.move_to(0, 560); c.line_to(W, 560); c.stroke(); c.set_dash([])
    water(c, t, wy, "night", seed=62, refl=((470, GOLD, 0.5, 130),))
    eyes_rise(c, t, wy, [700 + i * 80 for i in range(7)], 40, 12, 1.0, s=11, seed=6, body=0.5)

def s_stunned(c, t, d, K):
    belfry_group(c, t, wren_pose=mix(SIT, STAND, seg(t, 0.3, 1.2)), hale_pose=SIT, hero_pose=P(lean=-0.1, a1=(0.5, 0.2), a2=(0.3, 0.2)))

def s_voices(c, t, d, K):
    s_eyes_up(c, t + 5, d, K)
    tint(c, (0.1, 0.0, 0.05), 0.2)

def s_radar_growl_water(c, t, d, K):
    belfry(c, t, 0, lantern_xy=(780, 470), wy_out=440, eyes_out=1.0)
    hero(c, 560, 600, 190, STAND, 1, t)
    dog(c, 760, 600, 100, 1, t, "growl")

def s_end(c, t, d, K):
    end_card(c, t, d, "WHAT CAME OUT OF THE WATER?", "NEXT: EPISODE 5", "THE SPIRE")

AMB_TOWER = dict(room=0.7, deep=0.4, water=0.3)

BEATS = [
    # ---- COLD OPEN ----
    B(s_c_gears, "Inside the clock tower, everything is moving.", fadein=0.8, mus="dread", amb=AMB_TOWER, chapter="The clock tower",
      sfx=[(0.0, "tick", dict(g=0.3, f=1800)), (1.0, "tick", dict(g=0.3, f=1800)), (2.0, "tick", dict(g=0.3, f=1800)), (3.0, "tick", dict(g=0.3, f=1800))]),
    B(s_c_stairs, "The gears. The pendulum. And the black water at the bottom of the stairs.", cam=dict(z=(1.0, 1.15), c0=(640, 420)),
      sfx=[(1.0, "eyes", dict(g=0.4))]),
    B(s_c_ringer, "Every night at midnight, someone climbs to the very top. And rings the bell.", sfx=[("v+2.0", "bell", dict(g=0.45))]),
    B(s_c_bell, "Tonight, you're going to find out who.", min=4.0, sfx=[(0.3, "bell", dict(g=0.55)), (2.2, "bell", dict(g=0.5))]),
    B(s_title, None, dur=4.3, cam=None, mus="silence", vig=0.3, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=196))]),
    # ---- DAWN ----
    B(s_tower_dawn, "Morning comes slowly on top of the bridge tower.", mus="tender", amb=dict(water=0.4, wind=0.7), fadein=0.5,
      chapter="The choice", hud=dict(water=7, flares=0)),
    B(s_hale_ankle, "Hale tries to stand. His ankle won't let him.", sfx=[(0.5, "thump", dict(g=0.3, f=80))]),
    B(s_hale_close, [("HALE", "Twisted it pulling you up. Worth it. Don't tell anyone.")], lead=0.4, hud=None),
    B(s_hale_close, [("HALE", "If somebody rings that bell by hand... then the water isn't rising on its own.")], lead=0.4, mus="mystery"),
    B(s_hale_close, [("HALE", "Somebody is doing this. And somebody can stop it.")], lead=0.3),
    B(s_choice, ["The Spire is one way.", "The clock tower is the other."]),
    B(s_tower_dawn, "Hale points at the Spire. Then at the clock tower. And he lets you choose.", cam=dict(z=(1.0, 1.1), c0=(400, 420))),
    B(s_dog_choice, ["You look at Radar.", "Radar looks at the clock tower."], cam=dict(z=(1.1, 1.3), c0=(400, 420), c1=(330, 380)), mus="tender"),
    B(s_tower_dawn, [("HALE", "Well. The dog has spoken.")], lead=0.4, min=3.4),
    # ---- THE LIFEBOAT ----
    B(s_platform, "Below the top of the tower there's a maintenance platform. And hanging from it, a small orange lifeboat.", mus="hope",
      chapter="The lifeboat", amb=dict(water=0.5, wind=0.6), cam=dict(z=(1.0, 1.15), c0=(760, 330))),
    B(s_kit, "Inside it: a first aid kit, two oars, and a plastic case.", cam=dict(z=(1.0, 1.08))),
    B(s_gun, "A flare gun. Three shots.", hud=dict(water=7, flares=3), flare_pulse="v+1.4", min=4.0,
      sfx=[(1.0, "knock", dict(g=0.2)), (1.4, "knock", dict(g=0.2, seed=2)), (1.8, "knock", dict(g=0.2, seed=3))]),
    B(s_gun, [("HALE", "Those go up high and come down slowly. A little sun on a parachute.")], lead=0.4),
    B(lambda c, t, d, K: s_platform(c, t, d, K, lower=t / d), "You lower the boat with the crank. It takes forever. The chain screams the whole way down.",
      sfx=[(0.3, "steps", dict(dur=6, rate=8, kind="metal", g=0.2)), ("e-0.6", "splash", dict(size=0.7, g=0.45))]),
    B(s_row, "Hale sits in the back with his bad leg up. Radar takes the front, like always.",
      sfx=[(0.4, "paddle", dict(g=0.3, seed=41)), (1.8, "paddle", dict(g=0.3, seed=42)), (3.2, "paddle", dict(g=0.3, seed=43))]),
    B(s_row, "Hale insists on rowing for ten minutes. He lasts four.", mus="tender", sfx=[(0.5, "paddle", dict(g=0.3, seed=44))]),
    B(s_row, [("HALE", "Four is a good number. Very round.")], lead=0.4, sfx=[(0.6, "paddle", dict(g=0.3, seed=45))]),
    B(s_td_row, "The clock tower is on the old harbor side. Where the water started.", cam=dict(z=(0.55, 0.6), c0=(3300, 1700), c1=(3100, 1800), free=True)),
    B(lambda c, t, d, K: s_row(c, t, d, K, "day", harbor=seg(t, 0.5, 2.5)), "Here, the water is darker. And under it, you can see the top of the old Harbor Gate.",
      mus="mystery", cam=dict(z=(1.0, 1.15), c0=(640, 470))),
    B(lambda c, t, d, K: s_row(c, t, d, K, "day", harbor=1.0), [("HALE", "Thirty years of my life. Look at it now.")], lead=0.4),
    B(lambda c, t, d, K: s_row(c, t, d, K, "day", harbor=1.0, eyes=seg(t, 0.5, 3.0)), "Even in daylight, the eyes are here. Deep down. Hundreds of them. Watching the boat go by.",
      mus="dread", sfx=[(0.6, "eyes", dict(g=0.35))]),
    # ---- ENTRY ----
    B(s_tower_day, "The clock tower rises out of the water like a lighthouse. The water is halfway up it now.", chapter="Inside the tower",
      mus="mystery", cam=dict(z=(1.0, 1.15), c0=(640, 360), c1=(640, 300))),
    B(s_tower_day, "There's a window open on the side. Like somebody uses it.", cam=dict(z=(1.3, 1.6), c0=(730, 430))),
    B(s_window_in, "You tie up the boat and help Hale through the window. Radar jumps in by himself.", cam=dict(z=(1.4, 1.6), c0=(760, 460)),
      sfx=[(0.6, "knock", dict(g=0.2)), (2.5, "thump", dict(g=0.3, f=80))]),
    B(s_dark_inside, "Inside, it's dark. Just thin lines of light through the cracks.", amb=AMB_TOWER),
    B(s_dark_inside, "It smells like oil and old rain. And somewhere above you, something ticks.", sfx=[(0.5, "tick", dict(g=0.3, f=1500)), (1.5, "tick", dict(g=0.3, f=1500)), (2.5, "tick", dict(g=0.3, f=1500))],
      cam=dict(z=(1.0, 1.1), c0=(640, 300))),
    B(s_gears_look, "Above you, the giant gears of the clock turn. Slowly. Patiently.",
      sfx=[(0.0, "tick", dict(g=0.25, f=1500)), (1.2, "tick", dict(g=0.25, f=1500)), (2.4, "tick", dict(g=0.25, f=1500)), (3.6, "tick", dict(g=0.25, f=1500))]),
    B(s_gears_look, [("HALE", "This mechanism is newer than the tower. Somebody rebuilt it.")], lead=0.4),
    B(s_down_dark, "Below you, the stairs go down into the water. And it's dark down there.", mus="dread", cam=dict(z=(1.0, 1.15), c0=(640, 420))),
    B(s_down_dark, "Rule four. In the dark... they climb.", cam=dict(z=(1.15, 1.2), c0=(640, 440))),
    B(lambda c, t, d, K: s_down_dark(c, t, d, K, climb=seg(t, 0.3, d)), "Something on the stairs below starts to climb.",
      sfx=[(0.3, "steps", dict(dur=4, rate=1.2, kind="wet", g=0.35)), (0.5, "eyes", dict(g=0.4))]),
    # ---- THE CLIMB ----
    B(s_fire_up, "You fire the first flare straight up the middle of the tower.", hud=dict(water=7, flares=2), flare_pulse="v+1.0",
      mus="tension", chapter="The climb", sfx=[("v+1.0", "impact", dict(g=0.6, size=0.6)), ("v+1.0", "whoosh", dict(g=0.5, dur=1.0, lo=500, hi=6000)),
                                              ("v+1.1", "hiss", dict(dur=4, g=0.4))], shake=[("v+1.0", 5, 0.3)]),
    B(s_red_inside, "Red light fills the tower. The shapes on the stairs fold back into the water.", sfx=[(0.0, "hiss", dict(dur=7, g=0.35, seed=31)), (0.5, "splash", dict(size=0.4, g=0.3))]),
    B(s_climb_up, "You climb. Hale leans on you. Radar runs ahead, comes back, runs ahead again.", cam=dict(z=(1.0, 1.1), c0=(500, 420), c1=(700, 360)),
      sfx=[(0.0, "steps", dict(dur=7, rate=2.2, kind="metal", g=0.3)), (0.0, "hiss", dict(dur=7, g=0.3, seed=32))]),
    B(lambda c, t, d, K: s_climb_up(c, t + 3, d, K, life=0.8), "The flare drifts down on its little parachute. Slower than you'd like. Faster than you'd like.",
      sfx=[(0.0, "steps", dict(dur=6, rate=2.2, kind="metal", g=0.25)), (0.0, "hiss", dict(dur=6, g=0.25, seed=33))]),
    B(s_tooth, "Halfway up, the stairs pass right between the gears. You duck under a tooth as big as a door.", sfx=[(0.8, "whoosh", dict(g=0.3, dur=0.8, lo=100, hi=800))]),
    B(s_tooth, [("HALE", "Mind the clock. It doesn't mind you.")], lead=0.4),
    B(s_flare_out, "The flare touches the water. And goes out.", sfx=[(0.6, "bubbles", dict(dur=1.0, g=0.25)), (1.0, "click", dict(g=0.2))]),
    B(s_wet_steps, "Down in the dark, the wet footsteps start again. Closer than before.", mus="silence",
      sfx=[(0.2, "steps", dict(dur=5, rate=1.6, kind="wet", g=0.4)), (0.4, "heart", dict(dur=5, bpm=100, g=0.45))]),
    B(s_lantern_above, "And then, from above, a warm light. A lantern.", mus="hope", sfx=[(0.4, "sting", dict(g=0.2, chord=[261.6, 329.6, 392]))]),
    B(s_lantern_above, [("WREN", "Up! Quickly! Don't stop on the stairs!")], lead=0.3, mus="panic", sfx=[(0.6, "steps", dict(dur=3, rate=5, kind="metal", g=0.4))]),
    # ---- THE KEEPER ----
    B(s_trapdoor, "A hooded figure pulls you through a trapdoor and slams it shut.", chapter="The Keeper", mus="mystery",
      sfx=[("e-1.5", "slam", dict(g=0.55))], shake=[("e-1.5", 5, 0.3)]),
    B(s_belfry, "The belfry. A huge bronze bell. A lantern. And a woman in a raincoat with the hood up.", cam=dict(z=(1.0, 1.1), c0=(560, 380))),
    B(s_wren_close, [("WREN", "You came from the bridge. I saw your flares.")], lead=0.4),
    B(s_wren_close, [("WREN", "My name is Wren. I keep the clock.")], lead=0.4),
    B(s_belfry, [("HALE", "You're the one ringing the bell.")], lead=0.3),
    B(s_wren_close, [("WREN", "Every night. For six nights.")], lead=0.3),
    B(s_wren_close, [("WREN", "For three years, the old gate timer rang it by itself. Six nights ago, it stopped.")], lead=0.4),
    B(s_full_flood, [("WREN", "That night, half the city went under before I could climb up here.")], lead=0.4),
    B(s_belfry, [("HALE", "Then stop! Every time you ring it, the water rises!")], lead=0.3, mus="tension"),
    B(s_wren_close, [("WREN", "No. You've got it backwards.")], lead=0.4, mus="dread"),
    B(s_wren_close, [("WREN", "The water wants to come up all at once. Every floor. Every roof. In one night.")], lead=0.3),
    B(s_full_flood, "If the bell doesn't ring at midnight, the water won't rise one floor. It will rise all of them.", cam=dict(z=(1.0, 1.05))),
    B(s_wren_close, [("WREN", "The bell holds them back. Twelve rings. One floor. That's the deal.")], lead=0.3),
    B(s_c_bell, "Rule seven. The bell holds them back.", plate=("RULE 7", "THE BELL HOLDS THEM BACK"), cam=None,
      sfx=[(0.05, "impact", dict(g=0.45, size=0.6)), (0.3, "bell", dict(g=0.3))]),
    B(s_belfry, [("HALE", "A deal. With who?")], lead=0.3),
    B(s_wren_close, [("WREN", "With them.")], lead=0.6, min=3.2, sfx=[("ve+0.2", "eyes", dict(g=0.4))]),
    # ---- TABLE SIX ----
    B(s_lantern_face, "Then Wren lifts her lantern. And looks at you. Really looks.", chapter="Table six", mus="mystery"),
    B(s_wren_close, [("WREN", "...Table six.")], lead=0.8, min=3.6, sfx=[("ve+0.2", "sting", dict(g=0.25, chord=[110, 130.8, 164.8]))]),
    B(s_receipt_show, "You take out the receipt.", min=3.4, sfx=[(0.5, "knock", dict(g=0.12))]),
    B(s_wren_close, [("WREN", "I was a waitress at the Harbor Cafe. You were my last customer that night. Coffee and toast.")], lead=0.4),
    B(s_cafe, "She remembers the night the Harbor Gate failed. The rain. The wind. And you, at table six, paying at two minutes to midnight.",
      mus="tender", amb=dict(rain=0.8, room=0.5), sfx=[(1.0, "thunder", dict(g=0.3))]),
    B(s_cafe, [("WREN", "When the water came through the windows, I made it to the roof.")], lead=0.4),
    B(s_wren_close, [("WREN", "You didn't.")], lead=0.6, min=3.2, mus="silence"),
    B(s_cafe_flood, "You went into the water that night. Three years ago.", mus="dread", sfx=[(0.5, "surge", dict(dur=3, g=0.6)), ("e-0.6", "impact", dict(g=0.5))]),
    B(s_you_shock, "And you don't remember any of it.", amb=AMB_TOWER),
    B(s_belfry, [("HALE", "That's impossible.")], lead=0.3),
    B(s_wren_close, [("WREN", "Is it? Look at the dog.")], lead=0.3),
    B(s_radar_calm, "Radar is leaning against your leg. Calm. Tail wagging.", mus="tender"),
    B(s_wren_close, [("WREN", "Dogs know what comes out of the water. And he chose you anyway.")], lead=0.4),
    # ---- MIDNIGHT ----
    B(s_wren_tired, "Wren sits down hard. She's shaking. Six nights of climbing those stairs.", chapter="Midnight", mus="tension"),
    B(s_wren_close, [("WREN", "I can't pull the rope tonight. My arms are finished.")], lead=0.4),
    B(s_clock_face, "Outside, the big hand touches twelve.", hud=dict(water=7, flares=2, clock="11:59 PM"),
      sfx=[(0.3, "tick", dict(g=0.4, f=1500)), (1.3, "tick", dict(g=0.4, f=1500)), (2.3, "tick", dict(g=0.4, f=1500))]),
    B(s_wren_close, [("WREN", "Someone has to ring it. Twelve times. Or everything goes under.")], lead=0.3, hud=None),
    B(s_hale_falls, "Hale gets up. And falls right back down.", sfx=[(1.6, "thump", dict(g=0.35, f=70))]),
    B(s_rope, "So it's you.", min=3.2, mus="dread"),
    B(s_rope, "You grab the rope. It's wet, and heavy, and colder than it should be.", cam=dict(z=(1.0, 1.2), c0=(560, 360))),
    B(s_ring, ["One.", "Two.", "Three."], lead=0.8, sfx=[("v0", "bell", dict(g=0.5)), ("v1", "bell", dict(g=0.5)), ("v2", "bell", dict(g=0.5))]),
    B(s_eyes_up, "Below the tower, every pair of red eyes turns up toward the sound.", sfx=[(0.3, "bell", dict(g=0.4)), (2.0, "bell", dict(g=0.4)), (3.7, "bell", dict(g=0.4))]),
    B(s_ring, ["Eight.", "Nine.", "Ten.", "Eleven."], lead=0.6, sfx=[("v0", "bell", dict(g=0.5)), ("v1", "bell", dict(g=0.5)), ("v2", "bell", dict(g=0.55)), ("v3", "bell", dict(g=0.55))]),
    B(s_ring, ["Twelve."], lead=0.8, min=4.0, sfx=[("v0", "bell", dict(g=0.65)), ("v0+0.3", "braam", dict(g=0.3, dur=3))]),
    B(s_water_down, "And the water doesn't rise.", min=4.0, mus="silence"),
    B(s_water_down, "It goes down. One whole floor.", hud=dict(water=6, flares=2), sfx=[("v+0.6", "surge", dict(dur=1.5, g=0.5)), ("v+1.3", "sting", dict(g=0.3, chord=[261.6, 329.6, 392, 523.3]))],
      mus="hope"),
    B(s_stunned, [("WREN", "That has never happened.")], lead=0.5, hud=None),
    B(s_stunned, [("HALE", "Seven... six. It went down.")], lead=0.3),
    B(s_water_down, "For the first time in six nights, the water is going the right way.", mus="hope", cam=dict(z=(1.0, 1.1))),
    B(s_voices, "And from the water, a hundred quiet voices whisper the same two words.", mus="dread", chapter="Come home",
      sfx=[(0.4, "bubbles", dict(dur=3, g=0.2))]),
    B(s_voices, [("WATER", "Come home.")], lead=0.6, min=3.6, sfx=[(0.0, "eyes", dict(g=0.35))]),
    B(s_radar_growl_water, "Radar steps in front of you. And growls at the water. Not at you.", sfx=[(0.6, "growl", dict(dur=3, g=0.5))], fadeout=0.8),
    B(s_end, "Episode five. The Spire.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=196))], fadeout=1.0, cap=False),
]

# ---------------- thumbnails ----------------
def thumb1(c):
    t = 1.0
    belfry(c, t, 0.25, lantern_xy=(780, 470), wy_out=440, eyes_out=1.0, gold=1.0)
    hero(c, 520, 600, 200, P(lean=0.35, l1=(0.6, 0.6), l2=(-0.3, 0.3), a1=(2.0, 0.3), a2=(1.8, 0.4)), 1, t)
    wren(c, 860, 600, 170, SIT, -1, t)
    vignette(c, 0.5)
    text(c, "DON'T STOP", 320, 120, 72, WHITE, 1.0)
    text(c, "RINGING", 320, 205, 72, GOLD, 1.0)

def thumb2(c):
    t = 1.0
    s_full_flood(c, t, 5, None)

def thumb3(c):
    t = 1.0
    cafe_flashback(c, t, 0.6)
    vignette(c, 0.5)
    text(c, "3 YEARS", 960, 520, 70, WHITE, 1.0)
    text(c, "UNDERWATER", 960, 600, 60, RED, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Episode 4 — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. Someone Rings The Bell Every Midnight (38 chars)  ← recommended
2. The Clock Tower | The Waterline Ep. 4
3. If The Bell Stops, Everything Goes Under

Playlist: **The Waterline | Episode 4**

## Description
Every midnight, the bell rings twelve times and the water rises one floor. Hale thinks that if someone rings it by hand, someone can stop it.

So you take a lifeboat and a flare gun with three shots to the clock tower on the old harbor side, climb through the gears in the dark, and meet the Keeper. Her name is Wren. She has rung the bell for six nights, and she says you have it backwards.

Rule seven: the bell holds them back.

And then she recognises you.

What came out of the water? Tell us your theory.

Chapters
{ch}

Previously: Episode 3, The Only Way Across Was The Cable. Next: Episode 5, The Spire.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, flood survival, clock tower, survival story animated, stick figure animation, dark survival story, animated mystery, plot twist animation, the waterline, stickman series

## Pinned comment
Rule seven: the bell holds them back. When you rang it, the water went DOWN. Wren says you went into the water three years ago. What do you think "come home" means?

## Thumbnails (in this folder)
- thumb1: you pulling the bell rope in a gold glow, Wren exhausted, red eyes through the louvers. Text "DON'T STOP / RINGING". Recommended main.
- thumb2: split screen, NO BELL (every floor) vs BELL (one floor).
- thumb3: grey flashback of the Harbor Cafe flooding at table six. Text "3 YEARS / UNDERWATER".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
