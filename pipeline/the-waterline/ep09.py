# THE WATERLINE - Season 2, Episode 9: "Port Hollow"
from common import *
from core import B
from ep02 import hale, HALE_RIM, greenhouse
from ep05 import vane, june, VANE_RIM, JUNE_RIM
from ep06 import lily, motorboat, YELLOW
from ep08 import thermal_fig

EP = dict(num=9, file="WL09_Port_Hollow", title="The Fog Came Over The Dam", card="PORT HOLLOW")
VOICES = {"HALE": ("bm_george", 0.92, "narrator", "HALE"), "VANE": ("am_onyx", 0.9, "narrator", "VANE"),
          "JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "LILY": ("af_sky", 0.95, "child", "LILY"),
          "TOBIAS_R": ("bm_lewis", 0.92, "radio", "TOBIAS (RADIO)"), "TOBIAS": ("bm_lewis", 0.92, "narrator", "TOBIAS"),
          "TOBIAS_W": ("bm_lewis", 0.86, "narrator", "TOBIAS (WHISPER)"), "JUNE_W": ("af_bella", 0.9, "narrator", "JUNE (WHISPER)")}
FOG = (0.55, 0.7, 0.72)
SODIUM = (1.0, 0.62, 0.25)
TOB_RIM = (0.55, 0.85, 0.8)
AMB_NIGHT = dict(water=0.5, wind=0.45, room=0.0, deep=0.0, rain=0.0)
AMB_IN = dict(room=0.7, wind=0.2, water=0.0, deep=0.0)

# ---------------- art ----------------
def tobias(c, x, gy, s, pose, face=1, t=0.0, lantern=0.0):
    j = fig(c, x, gy, s, pose, face, rim=TOB_RIM, rimw=0.85, cap=True)
    hx, hy = j["head"]; r = j["r"]
    c.set_source_rgba(0.12, 0.1, 0.08, 1); c.arc(hx + face * r * 0.25, hy + r * 0.55, r * 0.55, 0, PI); c.fill()
    nx, ny = j["neck"]; px, py = j["hip"]
    c.set_source_rgba(0.1, 0.14, 0.16, 1)
    c.move_to(nx - s * 0.07, ny); c.line_to(nx + s * 0.07, ny); c.line_to(px + s * 0.1, py + s * 0.12); c.line_to(px - s * 0.1, py + s * 0.12); c.close_path(); c.fill()
    if lantern > 0:
        lx, ly = j["hand1"]
        glow(c, lx, ly, s * 1.2, SODIUM, 0.35 * lantern)
        c.set_source_rgba(1, 0.75, 0.4, lantern); c.rectangle(lx - s * 0.03, ly, s * 0.06, s * 0.09); c.fill()
    return j

def fog_band(c, t, y0, y1, a=1.0, seed=0, x0=-200, x1=W + 200, col=FOG, speed=12):
    for i in range(5):
        base = lerp(y0, y1, i / 5.0)
        g = cairo.LinearGradient(0, base - 40, 0, y1 + 40)
        g.add_color_stop_rgba(0, *col, 0.0); g.add_color_stop_rgba(0.35, *col, 0.16 * a); g.add_color_stop_rgba(1, *col, 0.22 * a)
        c.set_source(g)
        c.move_to(x0, y1 + 60)
        for k in range(0, int(x1 - x0) + 41, 40):
            x = x0 + k
            y = base + 18 * math.sin(x * 0.011 + t * 0.35 * (1 + i * 0.2) + seed + i * 1.7) + 10 * math.sin(x * 0.027 - t * 0.5 + i)
            c.line_to(x + (t * speed * (1 + i * 0.3)) % 40 - 20, y)
        c.line_to(x1, y1 + 60); c.close_path(); c.fill()

def fog_front(c, t, xf, y0, y1, a=1.0, seed=3):
    """Fog occupying x < xf with a soft rolling edge."""
    c.save()
    c.move_to(-300, y0 - 80)
    for k in range(0, int(y1 - y0) + 161, 30):
        y = y0 - 80 + k
        c.line_to(xf + 40 * math.sin(y * 0.03 + t * 0.8 + seed) + 25 * math.sin(y * 0.071 - t), y)
    c.line_to(-300, y1 + 80); c.close_path(); c.clip()
    fog_band(c, t, y0, y1, a * 1.4, seed)
    c.set_source_rgba(*FOG, 0.12 * a); c.paint()
    c.restore()

def dam(c, t, x0=420, x1=860, crest=170, base=470, spill=0.0):
    c.set_source_rgb(0.2, 0.21, 0.24)
    c.move_to(x0 - 40, base); c.line_to(x0, crest); c.line_to(x1, crest); c.line_to(x1 + 40, base); c.close_path(); c.fill()
    c.set_source_rgba(0.05, 0.05, 0.08, 0.5); c.set_line_width(2)
    for i in range(1, 9):
        x = lerp(x0, x1, i / 9.0); c.move_to(x, crest); c.line_to(lerp(x0 - 40, x1 + 40, i / 9.0), base)
    for j in range(1, 6):
        y = lerp(crest, base, j / 6.0); c.move_to(lerp(x0, x0 - 40, j / 6.0), y); c.line_to(lerp(x1, x1 + 40, j / 6.0), y)
    c.stroke()
    c.set_source_rgb(0.28, 0.29, 0.32); c.rectangle(x0 - 6, crest - 10, x1 - x0 + 12, 12); c.fill()
    for i in range(6):
        lx = lerp(x0 + 20, x1 - 20, i / 5.0)
        c.set_source_rgb(0.15, 0.15, 0.17); c.rectangle(lx - 2, crest - 36, 4, 26); c.fill()
        on = clamp(1.0 - spill * 1.6 + i * 0.08) if spill > 0 else 1.0
        glow(c, lx, crest - 38, 26, SODIUM, 0.5 * on); c.set_source_rgba(*SODIUM, on); c.arc(lx, crest - 38, 3, 0, 2 * PI); c.fill()
    if spill > 0:
        c.save(); c.rectangle(x0 - 60, crest - 60, x1 - x0 + 120, base - crest + 80); c.clip()
        h = (base - crest) * clamp(spill * 1.3)
        for i in range(14):
            x = lerp(x0, x1, (i + 0.5) / 14)
            g = cairo.LinearGradient(0, crest - 30, 0, crest + h)
            g.add_color_stop_rgba(0, *FOG, 0.0); g.add_color_stop_rgba(0.2, *FOG, 0.35); g.add_color_stop_rgba(1, *FOG, 0.12)
            c.set_source(g)
            w = 34 + 10 * math.sin(t * 1.3 + i)
            c.rectangle(x - w / 2 + 6 * math.sin(t * 0.7 + i * 2), crest - 30, w, h + 30); c.fill()
        c.restore()
        fog_band(c, t, crest - 50, crest + 10, 0.8 * clamp(spill * 2), seed=11, x0=x0 - 80, x1=x1 + 80)

def stilt_house(c, x, wy, s=1.0, lit=1.0, t=0.0, col=(0.09, 0.08, 0.12)):
    w, h = 120 * s, 80 * s
    top = wy - 30 * s - h
    c.set_source_rgb(0.12, 0.1, 0.1)
    for k in range(3):
        c.rectangle(x + 10 * s + k * (w - 26 * s) / 2, wy - 30 * s, 6 * s, 80 * s); c.fill()
    c.set_source_rgb(*col); c.rectangle(x, top, w, h); c.fill()
    c.move_to(x - 10 * s, top); c.line_to(x + w / 2, top - 45 * s); c.line_to(x + w + 10 * s, top); c.close_path(); c.fill()
    c.set_source_rgb(0.12, 0.11, 0.14); c.rectangle(x - 10 * s, wy - 34 * s, w + 20 * s, 6 * s); c.fill()
    if lit > 0:
        glow(c, x + w * 0.3, top + h * 0.45, 60 * s, SODIUM, 0.35 * lit)
        c.set_source_rgba(1, 0.72, 0.35, lit); c.rectangle(x + w * 0.2, top + h * 0.3, w * 0.22, h * 0.3); c.fill()
    else:
        c.set_source_rgba(0.04, 0.04, 0.06, 1); c.rectangle(x + w * 0.2, top + h * 0.3, w * 0.22, h * 0.3); c.fill()
    return top

def church(c, x, base, s=1.0, t=0.0, swing=0.0, lit=1.0, col=(0.78, 0.8, 0.82)):
    w = 150 * s
    c.set_source_rgb(*col); c.rectangle(x - w / 2, base - 110 * s, w, 110 * s); c.fill()
    c.move_to(x - w / 2 - 10 * s, base - 110 * s); c.line_to(x, base - 170 * s); c.line_to(x + w / 2 + 10 * s, base - 110 * s); c.close_path(); c.fill()
    c.rectangle(x - 22 * s, base - 260 * s, 44 * s, 100 * s); c.fill()
    c.move_to(x - 30 * s, base - 260 * s); c.line_to(x, base - 330 * s); c.line_to(x + 30 * s, base - 260 * s); c.close_path(); c.fill()
    c.set_source_rgb(0.1, 0.1, 0.12); c.rectangle(x - 13 * s, base - 245 * s, 26 * s, 30 * s); c.fill()
    c.save(); c.translate(x, base - 242 * s); c.rotate(swing)
    c.set_source_rgb(0.75, 0.6, 0.3); c.move_to(-9 * s, 20 * s); c.line_to(-5 * s, 0); c.line_to(5 * s, 0); c.line_to(9 * s, 20 * s); c.close_path(); c.fill()
    c.restore()
    for k in range(3):
        wx = x - w / 2 + 25 * s + k * 45 * s
        if lit > 0: glow(c, wx + 8 * s, base - 60 * s, 30 * s, SODIUM, 0.3 * lit)
        c.set_source_rgba(1, 0.75, 0.4, 0.3 + 0.7 * lit) if lit > 0 else c.set_source_rgb(0.1, 0.1, 0.12)
        c.rectangle(wx, base - 85 * s, 16 * s, 36 * s); c.fill()
    c.set_source_rgb(0.12, 0.1, 0.1); c.rectangle(x - 14 * s, base - 44 * s, 28 * s, 44 * s); c.fill()

def hills(c, wy, col_l=(0.06, 0.06, 0.1), col_r=(0.07, 0.065, 0.11)):
    c.set_source_rgb(*col_l)
    c.move_to(-50, 120); c.curve_to(150, 160, 330, 300, 460, wy); c.line_to(-50, wy + 10); c.close_path(); c.fill()
    c.set_source_rgb(*col_r)
    c.move_to(W + 50, 150); c.curve_to(1150, 190, 950, 300, 820, wy); c.line_to(W + 50, wy + 10); c.close_path(); c.fill()

HOUSES = [(60, 0.75), (230, 0.8), (930, 0.85), (1110, 0.7), (360, 0.55), (840, 0.55)]
def valley(c, t, mood="night", wy=500, spill=0.0, lamps=1.0, fog_x=None, fog_k=0.0, church_lit=1.0, swing=0.0, eyes=0.0):
    sky(c, t, mood, moon_xy=(1120, 90) if mood == "night" else None)
    dam(c, t, spill=spill)
    hills(c, wy)
    church(c, 1060, 300, 0.75, t, swing=swing, lit=church_lit)
    water(c, t, wy, mood, seed=120, refl=((1060, SODIUM, 0.3 * church_lit, 90),))
    for i, (hx, hs) in enumerate(HOUSES):
        lit = lamps
        if fog_x is not None and hx < fog_x: lit = 0.0
        stilt_house(c, hx, wy + 30, hs, lit, t)
    if eyes > 0:
        for i in range(12):
            under_eyes(c, 80 + i * 100, wy + 50 + (i % 3) * 20, 9, t, eyes * (0.6 + 0.3 * math.sin(t + i)), 200 + i)
    if fog_k > 0:
        if fog_x is not None: fog_front(c, t, fog_x, 150, wy + 60, fog_k)
        else: fog_band(c, t, 200, wy + 40, fog_k, seed=5)

def drowned_trees(c, t, wy, xs, s=1.0):
    c.set_source_rgb(0.05, 0.05, 0.07); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, x in enumerate(xs):
        h = (120 + (i * 37) % 90) * s
        c.set_line_width(10 * s); c.move_to(x, wy + 10); c.line_to(x + 6 * math.sin(i), wy - h); c.stroke()
        c.set_line_width(5 * s)
        for k in range(3):
            by = wy - h * (0.45 + k * 0.18); d = 1 if (i + k) % 2 else -1
            c.move_to(x, by); c.line_to(x + d * (36 - k * 8) * s, by - (26 - k * 4) * s); c.stroke()

# ---------------- shots ----------------
def s_ph_wide(c, t, d, K): valley(c, t, "night", spill=0.0)
def s_ph_spill(c, t, d, K): valley(c, t, "night", spill=seg(t, 0.3, d))

def porch(c, t, fog_x, lamp=1.0, man=1.0, eyes=0.0):
    sky(c, t, "night", moon_xy=(1120, 100))
    hills(c, 520)
    wy = 560
    water(c, t, wy, "night", seed=121)
    c.set_source_rgb(0.08, 0.075, 0.11); c.rectangle(520, 230, 520, 300); c.fill()
    c.move_to(500, 230); c.line_to(780, 120); c.line_to(1060, 230); c.close_path(); c.fill()
    c.set_source_rgb(0.12, 0.1, 0.1)
    for k in range(5): c.rectangle(530 + k * 120, wy - 40, 10, 90); c.fill()
    c.set_source_rgb(0.13, 0.12, 0.15); c.rectangle(500, wy - 44, 560, 14); c.fill()
    if lamp > 0:
        glow(c, 900, 420, 260, SODIUM, 0.45 * lamp); c.set_source_rgba(1, 0.75, 0.4, lamp); c.rectangle(880, 300, 44, 60); c.fill()
    else:
        c.set_source_rgb(0.05, 0.05, 0.07); c.rectangle(880, 300, 44, 60); c.fill()
    if man > 0:
        fig(c, 760, wy - 44, 170, breathe(STAND, t), -1, rim=(0.75, 0.7, 0.6), alpha=man)
        lx = 700; glow(c, lx, 420, 160, SODIUM, 0.4 * lamp * man)
        c.set_source_rgba(1, 0.8, 0.45, lamp * man); c.rectangle(lx - 8, 410, 16, 22); c.fill()
    if eyes > 0:
        for i in range(4):
            climber(c, 300 + i * 110 + 60 * eyes, wy - 44 + (40 if i % 2 else 0), 170, walk(t * 0.8 + i), 1, t, a=eyes)
    fog_front(c, t, fog_x, 100, 650, 1.0)

def s_porch(c, t, d, K): porch(c, t, lerp(-200, 200, seg(t, 0, d)))
def s_porch_lamp(c, t, d, K):
    fx = lerp(200, 980, seg(t, 0.2, d - 0.3))
    porch(c, t, fx, lamp=0.0 if fx > 880 else 1.0, man=1.0)
def s_porch_gone(c, t, d, K):
    k = seg(t, 0.5, d - 1.0)
    porch(c, t, 1300, lamp=0.0, man=1.0 - k, eyes=clamp(k * 1.5))

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 2  /  EPISODE 1", name=EP["card"])

def s_city_day(c, t, d, K):
    from sets import wide_bld
    wide_bld(c, t, "day", wl=1.4, x=440, w=400, gy=760, fh=56, floors=9, neighbors=True, beam=False)
    for f in range(1, 8):
        y = wl_y(760, 56, f)
        for (bx, bw) in ((440, 400), (-60, 330), (930, 300)):
            c.set_source_rgba(0.85, 0.8, 0.7, 0.45); c.rectangle(bx, y - 2, bw, 4); c.fill()

def s_th_you16(c, t, d, K): thermal_fig(c, t, d, "you", 14, 16, "YOU  /  DAY 3")

def roof_day(c, t, hale_pose=SIT, extra=None):
    sky(c, t, "day", moon_xy=None)
    far_city(c, t, 470, "day", spire_x=1080, beam=False, lit=0.0, spire_scale=0.8)
    c.set_source_rgb(0.12, 0.11, 0.17); c.rectangle(-20, 560, W + 40, 200); c.fill()
    greenhouse(c, t, 600, 560, 1.1, light=0.6, flick=1.0)
    hale(c, 420, 560, 180, hale_pose, 1, t)
    radio(c, 330, 540, 1.2, t, 0.0)
    if extra: extra(c)

def s_hale_roof(c, t, d, K): roof_day(c, t)
def s_radio_day(c, t, d, K):
    c.set_source_rgb(0.12, 0.12, 0.16); c.paint()
    glow(c, 640, 360, 500, (0.7, 0.7, 0.8), 0.12)
    radio(c, 640, 560, 4.0, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.0)
    text(c, "CH 19", 640, 150, 28, (0.8, 0.85, 0.9), 0.7, shadow=False, spacing=6)

PAPER = (0.86, 0.82, 0.7)
def s_map(c, t, d, K, mark=0):
    c.set_source_rgb(0.2, 0.17, 0.15); c.paint()
    c.set_source_rgb(*PAPER); c.rectangle(120, 70, 1040, 580); c.fill()
    c.set_source_rgba(0.3, 0.25, 0.2, 0.5); c.set_line_width(1)
    for x in range(120, 1161, 52): c.move_to(x, 70); c.line_to(x, 650)
    for y in range(70, 651, 52): c.move_to(120, y); c.line_to(1160, y)
    c.stroke()
    c.set_source_rgba(0.25, 0.4, 0.6, 0.8); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(200, 600); c.curve_to(400, 520, 420, 330, 620, 300); c.curve_to(800, 270, 860, 160, 1000, 120); c.stroke()
    c.set_source_rgba(0.25, 0.4, 0.6, 0.5); c.rectangle(130, 560, 200, 85); c.fill()
    pts = [(240, 580, "HARBOR GATE"), (840, 200, "PORT HOLLOW DAM"), (1080, 560, "GATE 3  ?")]
    for i, (x, y, lab) in enumerate(pts):
        a = fade(t, 0.3 + i * 1.6, 999, 0.4, 0.1) if mark else 1.0
        if mark and i > mark - 1: a = 0.0
        c.new_path(); c.set_source_rgba(0.6, 0.12, 0.1, a); c.set_line_width(5); c.arc(x, y, 34, 0, 2 * PI); c.stroke()
        text(c, lab, x, y + 66, 24, (0.35, 0.1, 0.08), a, shadow=False, spacing=2)
    if mark >= 1:
        c.set_source_rgba(0.15, 0.45, 0.2, 1); c.set_line_width(6); c.move_to(222, 582); c.line_to(236, 598); c.line_to(262, 560); c.stroke()
    if mark >= 3:
        c.set_source_rgb(0.2, 0.17, 0.15)
        c.move_to(1000, 460); c.line_to(1170, 440); c.line_to(1170, 660); c.line_to(960, 660); c.line_to(990, 600); c.line_to(970, 540); c.close_path(); c.fill()
    text(c, "VANE & SON ENGINEERING  /  FLOOD WORKS", 640, 110, 22, (0.3, 0.25, 0.2), 0.8, shadow=False, spacing=3)

def s_map1(c, t, d, K): s_map(c, t, d, K, 1)
def s_map2(c, t, d, K): s_map(c, t, d, K, 2)
def s_map3(c, t, d, K): s_map(c, t, d, K, 3)

def s_vane_day(c, t, d, K):
    vgrad(c, [(0, (0.4, 0.4, 0.52)), (1, (0.25, 0.24, 0.32))])
    face_close(c, t, x=640, look=(-0.4, 0.1), light="gold", rimcol=VANE_RIM, blink_at=(2.0,))
    c.set_source_rgb(0.75, 0.1, 0.12); c.move_to(625, 640); c.line_to(655, 640); c.line_to(640, 760); c.close_path(); c.fill()

def s_roof_group(c, t, d, K, look=0.0):
    def extra(cc):
        vane(cc, 880, 560, 185, STAND, -1, t); june(cc, 980, 560, 170, STAND, -1, t, tablet=False)
        lily(cc, 790, 560, 115, STAND, -1, t, eyes="white")
        hero(cc, 200, 560, 190, breathe(STAND, t), 1, t)
        dog(cc, 270, 560, 70, 1, t, "sit")
    roof_day(c, t, hale_pose=STAND, extra=extra)

def s_june_close(c, t, d, K):
    vgrad(c, [(0, (0.4, 0.4, 0.52)), (1, (0.25, 0.24, 0.32))])
    face_close(c, t, x=640, look=(-0.5, 0.0), light="gold", rimcol=JUNE_RIM, blink_at=(1.8,))
    c.set_source_rgba(*JUNE_RIM, 0.9); c.set_line_width(5)
    for ex in (585, 695):
        c.arc(ex - 22, 405, 34, 0, 2 * PI); c.stroke()

def s_hale_close_day(c, t, d, K):
    vgrad(c, [(0, (0.4, 0.4, 0.52)), (1, (0.25, 0.24, 0.32))])
    face_close(c, t, x=600, look=(0.5, 0.1), light="gold", rimcol=HALE_RIM, blink_at=(1.4,))
    c.set_source_rgba(0.9, 0.9, 0.9, 0.9); c.set_line_width(5)
    for ex in (568, 678):
        c.arc(ex, 405, 36, 0, 2 * PI); c.stroke()

def s_lily_day(c, t, d, K):
    vgrad(c, [(0, (0.45, 0.45, 0.58)), (1, (0.28, 0.26, 0.34))])
    x, y, r = 640, 440, 170
    c.set_source_rgb(*YELLOW); c.arc(x, y - 14, r * 1.32, 0, 2 * PI); c.fill()
    face_close(c, t, x=x, y=y, r=r, look=(0.2, 0.1), light="gold", rimcol=(1.0, 0.9, 0.7), blink_at=(1.2, 3.6))
    c.save(); c.rectangle(0, y + r * 0.5, W, H); c.arc(x, y, r + 8, 0, 2 * PI); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
    c.set_source_rgb(*YELLOW); c.move_to(x - 360, H + 10); c.curve_to(x - 330, y + r * 0.95, x + 330, y + r * 0.95, x + 360, H + 10); c.close_path(); c.fill()
    c.restore()

def s_whistle(c, t, d, K):
    vgrad(c, [(0, (0.5, 0.5, 0.62)), (1, (0.3, 0.28, 0.36))])
    k = ease(seg(t, 0.2, 1.2))
    c.set_source_rgb(*INK); c.set_line_width(110); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(1400, 760); c.line_to(760, 470); c.stroke()
    c.set_source_rgba(*GOLD, 0.9); c.set_line_width(5); c.move_to(1400, 700); c.line_to(760, 415); c.stroke()
    c.set_source_rgb(*INK); c.arc(720, 450, 95, 0, 2 * PI); c.fill()
    wx, wy = lerp(400, 690, k), lerp(330, 400, k)
    c.set_source_rgb(*YELLOW); c.set_line_width(4); c.move_to(wx - 30, wy); c.curve_to(wx - 120, wy + 120, wx + 60, wy + 160, wx + 40, wy + 10); c.stroke()
    c.set_source_rgb(0.75, 0.75, 0.78); c.rectangle(wx - 40, wy - 16, 110, 32); c.fill()
    c.set_source_rgb(0.4, 0.4, 0.45); c.arc(wx + 60, wy, 22, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.2, 0.2, 0.22); c.rectangle(wx - 4, wy - 10, 22, 10); c.fill()

def river(c, t, d, mood="dawn", eyes_k=0.0, part=0.0, sign=0.0, lamp=0.0):
    sky(c, t, mood, moon_xy=(1100, 100) if mood == "night" else None)
    hills(c, 470, (0.08, 0.07, 0.12), (0.09, 0.08, 0.13))
    wy = 500
    off = (t * 60) % 400
    drowned_trees(c, t, wy, [x - off for x in range(0, 1800, 200)], 1.0)
    water(c, t, wy, mood, seed=125, refl=((640, SODIUM, 0.5 * lamp, 160),))
    bx = 640
    for i in range(14):
        x = 100 + i * 80; dx = x - bx
        if part > 0 and abs(dx) < 260: x += (1 if dx > 0 else -1) * part * (260 - abs(dx)) * 0.8
        yy = wy + 40 + (i % 3) * 25
        under_eyes(c, x, yy, 15, t, eyes_k * (0.6 + 0.3 * math.sin(t + i)) * (1 - 0.8 * lamp * (abs(x - bx) < 300)), 220 + i)
    top = motorboat(c, bx, wy, 1.35, t, lamp=lamp)
    june(c, bx - 80, top, 150, STAND, 1, t, tablet=False)
    hero(c, bx + 60, top, 165, STAND, 1, t); dog(c, bx + 140, top, 62, 1, t, "sit")
    if sign > 0:
        sx = lerp(1300, 900, seg(t, 0.0, d))
        c.set_source_rgb(0.2, 0.17, 0.14); c.rectangle(sx, wy - 200, 10, 210); c.fill()
        c.set_source_rgb(0.85, 0.82, 0.72); c.rectangle(sx - 90, wy - 220, 200, 70); c.fill()
        text(c, "PORT HOLLOW", sx + 10, wy - 190, 22, (0.15, 0.15, 0.15), 1.0, shadow=False, spacing=2)
        text(c, "5 KM", sx + 10, wy - 162, 20, (0.15, 0.15, 0.15), 1.0, shadow=False)

def s_river_dawn(c, t, d, K): river(c, t, d, "dawn")
def s_river_part(c, t, d, K): river(c, t, d, "sunset", eyes_k=1.0, part=seg(t, 0.4, 2.0))
def s_river_sign(c, t, d, K): river(c, t, d, "night", eyes_k=0.6, sign=1.0)
def s_river_close(c, t, d, K): river(c, t, d, "night", eyes_k=1.0, part=0.0)
def s_river_lamp(c, t, d, K): river(c, t, d, "night", eyes_k=1.0, lamp=seg(t, 0.4, 1.0))

def s_arrive(c, t, d, K): valley(c, t, "night", spill=0.0, eyes=0.3)

def church_roof(c, t, tob_pose=WAVE):
    sky(c, t, "night", moon_xy=(1100, 90))
    hills(c, 560)
    water(c, t, 640, "night", seed=126)
    church(c, 640, 720, 2.2, t, lit=1.0)
    tobias(c, 760, 446, 190, tob_pose, -1, t, lantern=1.0)

def s_church_roof(c, t, d, K): church_roof(c, t, WAVE if (t % 1.0) < 0.5 else ARMSUP)
def s_tobias_close(c, t, d, K, look=(-0.5, 0.1), fear=0.0):
    sky(c, t, "night", moon_xy=None); dark(c, 0.3)
    glow(c, 400, 500, 400, SODIUM, 0.3)
    face_close(c, t, x=640, look=look, light="fire", rimcol=TOB_RIM, blink_at=(1.7, 4.2), fear=fear)
    c.set_source_rgb(0.12, 0.1, 0.08); c.arc(640 + look[0] * 40, 520, 100, 0, PI); c.fill()
    c.set_source_rgb(0.1, 0.14, 0.16)
    c.move_to(470, 330); c.curve_to(500, 160, 780, 160, 810, 330); c.close_path(); c.fill()
    c.rectangle(440, 320, 400, 26); c.fill()

def s_tobias_fear(c, t, d, K): s_tobias_close(c, t, d, K, look=(0.2, 0.0), fear=0.6)

def church_in(c, t, candles=1.0, fog=0.0, walker=None, rope=0.0, radar_mode="sit", you_x=980):
    c.set_source_rgb(0.08, 0.07, 0.08); c.paint()
    c.set_source_rgb(0.14, 0.13, 0.14); c.rectangle(0, 0, W, 520); c.fill()
    for k in range(4):
        x = 140 + k * 330
        c.set_source_rgb(0.06, 0.05, 0.07); c.move_to(x, 130); c.curve_to(x, 40, x + 90, 40, x + 90, 130); c.line_to(x + 90, 330); c.line_to(x, 330); c.close_path(); c.fill()
        c.set_source_rgba(0.35, 0.45, 0.6, 0.35); c.move_to(x + 6, 132); c.curve_to(x + 6, 50, x + 84, 50, x + 84, 132); c.line_to(x + 84, 324); c.line_to(x + 6, 324); c.close_path(); c.fill()
    c.set_source_rgb(0.2, 0.15, 0.12); c.rectangle(0, 520, W, 200); c.fill()
    c.set_source_rgba(0.75, 0.6, 0.3, 0.7 + 0.3 * rope); c.set_line_width(5)
    rx = 1180 + 14 * math.sin(t * 6) * rope
    c.move_to(1180, -10); c.line_to(rx, 470); c.stroke()
    c.set_source_rgba(0.75, 0.6, 0.3, 1); c.arc(rx, 480, 10, 0, 2 * PI); c.fill()
    for row in range(2):
        for k in range(5):
            x = 80 + k * 150 + row * 30; gy = 560 + row * 90
            fig(c, x, gy, 120 + row * 20, SIT, 1, rim=(0.7, 0.6, 0.5), rimw=0.6)
            c.set_source_rgb(0.25, 0.18, 0.13); c.rectangle(x - 60, gy - 30, 140, 12); c.fill()
    hero(c, you_x, 650, 190, SIT, -1, t)
    june(c, you_x + 120, 650, 175, SIT, -1, t, tablet=False)
    dog(c, you_x - 70, 655, 70, -1, t, radar_mode)
    tobias(c, 860, 650, 180, STAND, 1, t)
    for k in range(12):
        x = 60 + k * 105; y = 500
        a = candles * clamp(1.0 - fog * 1.5 + (k % 3) * 0.1)
        if a > 0.02: flame(c, x, y, 10, t, seed=k); glow(c, x, y, 70, SODIUM, 0.25 * a)
        c.set_source_rgb(0.85, 0.82, 0.72); c.rectangle(x - 4, y, 8, 22); c.fill()
    if fog > 0:
        fog_band(c, t, lerp(700, 240, fog), 720, fog * 1.3, seed=9)
    dark(c, 0.45 * (1 - candles))
    if walker is not None:
        glow(c, walker, 470, 220, RED, 0.12)
        climber(c, walker, 650, 230, walk(t * 0.5), -1, t, a=1.0)
        fog_band(c, t, 560, 720, 0.5, seed=10)

def s_church_in(c, t, d, K): church_in(c, t)
def s_fog_in(c, t, d, K): church_in(c, t, candles=1.0 - seg(t, 0.3, d) * 0.85, fog=seg(t, 0.3, d))
def s_walker(c, t, d, K): church_in(c, t, candles=0.15, fog=1.0, walker=lerp(300, 700, seg(t, 0.2, d)))
def s_walker_you(c, t, d, K): church_in(c, t, candles=0.15, fog=1.0, walker=lerp(700, 890, ease(seg(t, 0.2, d))), radar_mode="growl")
def s_walker_still(c, t, d, K): church_in(c, t, candles=0.15, fog=1.0, walker=890, radar_mode="growl")
def s_walker_go(c, t, d, K): church_in(c, t, candles=0.15, fog=1.0, walker=lerp(890, 1150, seg(t, 0.4, d)))
def s_rope(c, t, d, K): church_in(c, t, candles=0.15, fog=1.0 - 0.3 * seg(t, 1.0, d), rope=seg(t, 0.8, 1.4))

def s_dog_growl(c, t, d, K):
    c.set_source_rgb(0.06, 0.06, 0.08); c.paint()
    fog_band(c, t, 200, 720, 0.8, seed=13)
    dog_close(c, t, mode="growl", look=-1)

def s_hand_muzzle(c, t, d, K):
    s_dog_growl(c, t, d, K)
    k = ease(seg(t, 0.2, 1.0))
    c.set_source_rgb(*INK); c.set_line_width(120); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(1500, 300); c.line_to(lerp(1300, 760, k), lerp(330, 440, k)); c.stroke()
    c.set_source_rgba(*GOLD, 0.9); c.set_line_width(5); c.move_to(1500, 242); c.line_to(lerp(1300, 760, k), lerp(272, 382, k)); c.stroke()

def s_fog_close(c, t, d, K):
    c.set_source_rgb(0.05, 0.06, 0.07); c.paint()
    fog_band(c, t, 100, 720, 1.2, seed=14)
    c.set_source_rgb(*UNDER_FILL); c.arc(640, 420, 230, 0, 2 * PI); c.fill()
    c.set_source_rgba(*UNDER_RIM, 0.8); c.set_line_width(6); c.arc(640, 420, 232, PI * 1.1, PI * 1.9); c.stroke()
    tilt = 0.25 * math.sin(t * 0.6)
    for ex in (-70, 70):
        x = 640 + ex * math.cos(tilt); y = 400 + ex * math.sin(tilt)
        glow(c, x, y, 120, RED, 0.6); c.set_source_rgb(1, 0.4, 0.35); c.arc(x, y, 20, 0, 2 * PI); c.fill()
    fog_band(c, t, 450, 720, 0.8, seed=15)

def s_dam_fog(c, t, d, K): valley(c, t, "night", spill=seg(t, 0.2, d))
def s_fog_roll(c, t, d, K):
    valley(c, t, "night", spill=1.0, fog_x=lerp(-100, 1300, seg(t, 0.3, d)), fog_k=1.0)
def s_fog_eyes(c, t, d, K):
    valley(c, t, "night", spill=1.0, fog_x=1400, fog_k=1.0, lamps=0.0, church_lit=1.0)
    for i in range(8):
        x = 80 + i * 120 + 20 * math.sin(t * 0.5 + i); y = 330 + (i % 3) * 60
        climber(c, x, y + 120, 90, walk(t * 0.6 + i), 1, t, a=0.8)
    fog_band(c, t, 250, 560, 0.7, seed=16)

def s_window_lamp(c, t, d, K):
    c.set_source_rgb(0.08, 0.07, 0.08); c.paint()
    c.save(); c.rectangle(380, 120, 520, 400); c.clip()
    sky(c, t, "night", moon_xy=None)
    k = seg(t, 0.3, d - 0.5)
    fog_band(c, t, lerp(520, 120, k), 560, 1.4, seed=17)
    c.restore()
    c.set_source_rgb(0.2, 0.18, 0.18); c.set_line_width(18); c.rectangle(380, 120, 520, 400); c.stroke()
    lamp = 1.0 if k < 0.75 else (0.4 * (1 if (t * 20) % 2 < 1 else 0) if k < 0.85 else 0.0)
    june(c, 300, 720, 330, P(a1=(1.7, 0.3), a2=(0.2, 0.2)), 1, t, tablet=False)
    lx, ly = 600, 400
    if lamp > 0: glow(c, lx, ly, 300, SODIUM, 0.5 * lamp)
    c.set_source_rgba(1, 0.75, 0.4, max(0.15, lamp)); c.rectangle(lx - 20, ly - 26, 40, 52); c.fill()
    c.set_source_rgb(0.15, 0.13, 0.12); c.rectangle(lx - 24, ly - 34, 48, 8); c.fill()

def s_church_ext_fog(c, t, d, K):
    church_roof(c, t, STAND)
    fog_band(c, t, lerp(720, 350, seg(t, 0.2, d)), 760, 1.3, seed=18)

def s_bell_out(c, t, d, K):
    times = [K.vs(i) for i in range(len(K.v))] + [0.8, 2.6]
    p = pulses(t, times, 1.0)
    sky(c, t, "night", moon_xy=(1100, 90))
    hills(c, 560)
    water(c, t, 640, "night", seed=126)
    church(c, 640, 720, 2.2, t, swing=0.35 * math.sin(t * 2.4), lit=0.2 + 0.5 * p)
    glow(c, 640, 190, 300, GOLD, 0.35 * p)
    fog_band(c, t, lerp(380, 640, seg(t, 0.2, d)), 760, 1.2, seed=19)

def s_dam_crest(c, t, d, K, close=False):
    sky(c, t, "night", moon_xy=(1100, 90))
    if not close:
        valley(c, t, "night", spill=0.2, lamps=0.0)
        x, y = 640, 160
        glow(c, x, y, 120, GOLD, 0.5)
        fig(c, x, y, 34, STAND, -1, rim=GOLD, rimw=1.0)
        glow(c, x - 10, y - 14, 40, SODIUM, 0.6)
    else:
        c.set_source_rgb(0.2, 0.21, 0.24); c.rectangle(-20, 520, W + 40, 220); c.fill()
        c.set_source_rgb(0.28, 0.29, 0.32); c.rectangle(-20, 510, W + 40, 16); c.fill()
        fog_band(c, t, 420, 720, 0.9, seed=20)
        glow(c, 640, 330, 380, GOLD, 0.35)
        j = fig(c, 640, 520, 300, P(a1=(2.4, 0.3), a2=(0.2, 0.2)), -1, rim=GOLD, rimw=1.3)
        lx, ly = j["hand1"]
        glow(c, lx, ly, 200, SODIUM, 0.55); c.set_source_rgba(1, 0.78, 0.4, 1); c.rectangle(lx - 12, ly, 24, 34); c.fill()
        fog_band(c, t, 560, 720, 0.6, seed=21)

def s_dam_far(c, t, d, K): s_dam_crest(c, t, d, K, False)
def s_dam_near(c, t, d, K): s_dam_crest(c, t, d, K, True)

def s_radar_run(c, t, d, K):
    church_roof(c, t, STAND)
    fog_band(c, t, 380, 760, 1.0, seed=22)
    k = seg(t, 0.3, d)
    dog(c, lerp(640, 1200, k), 700, 90, 1, t, "run", alpha=1.0 - 0.6 * k)

def s_end(c, t, d, K):
    end_card(c, t, d, "WHO IS ON THE DAM?", "NEXT: EPISODE 10", "THE DAM")

BEATS = [
    # ---- COLD OPEN ----
    B(s_ph_wide, "This is Port Hollow. A town at the bottom of a valley. And at the end of the valley, a wall of concrete forty floors high.", fadein=1.0,
      mus="dread", amb=AMB_NIGHT, chapter="Port Hollow", cam=dict(z=(1.0, 1.1)), sfx=[(1.0, "piano", dict(g=0.12))]),
    B(s_ph_spill, "Every night at eleven, fog comes over the top of the dam.", sfx=[(0.5, "whoosh", dict(dur=4, g=0.25, lo=80, hi=400))]),
    B(s_porch, "It rolls down the valley. House by house.", cam=dict(z=(1.0, 1.05))),
    B(s_porch_lamp, "When it touches a light... the light goes out.", sfx=[("ve-0.6", "hiss", dict(g=0.3, dur=0.8))]),
    B(s_porch_gone, "And whatever is inside the fog walks right up the steps.", sfx=[(0.4, "steps", dict(dur=3, rate=1.2, kind="wet", g=0.3)), (1.2, "eyes", dict(g=0.4))], fadeout=0.6),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=174.6))]),
    # ---- THREE DAYS LATER ----
    B(s_city_day, "Three days after the gate closed, your city is drying out. Floor two. Floor one. Mud everywhere.", chapter="Three days later",
      mus="hope", amb=dict(wind=0.3, water=0.3, room=0.0, deep=0.0), fadein=0.5),
    B(s_city_day, "And seven pale lines on every wall.", cam=dict(z=(1.05, 1.12))),
    B(s_th_you16, "You're sixteen degrees now. Nobody knows what normal is for someone like you. But it's going up."),
    B(s_hale_roof, "On Hale's roof, the tomatoes are doing fine. Hale isn't.", mus="mystery"),
    B(s_hale_close_day, [("HALE", "Every night at midnight. Same channel. Same man.")], lead=0.5),
    B(s_radio_day, [("TOBIAS_R", "This is Tobias Reed, Port Hollow. If anyone is receiving... the fog came over the dam again.")], lead=0.5,
      sfx=[(0.2, "static", dict(dur=7, g=0.1))]),
    B(s_radio_day, [("TOBIAS_R", "We lost the Petersen house last night. We're down to the church and nine families.")], lead=0.4),
    B(s_radio_day, [("TOBIAS_R", "Light doesn't help. Please. If anyone knows the rules, tell us the rules.")], lead=0.4),
    B(s_map, "Hale spreads Vane's old company plans across the greenhouse table.", chapter="Three gates", cam=dict(z=(1.0, 1.06))),
    B(s_map1, [("HALE", "The harbor gate. Here. Closed, thanks to you.")], lead=0.5),
    B(s_map2, [("HALE", "Port Hollow dam. A day up the river. Same company. Same design. Same bell on the hill.")], lead=0.5),
    B(s_map3, [("HALE", "And gate three... somebody tore that page out.")], lead=0.5, sfx=[(0.6, "sting", dict(g=0.2))]),
    B(s_vane_day, [("VANE", "My father built them. He never told me where the third one went. I never asked.")], lead=0.5),
    B(s_roof_group, "Somebody has to go up that river. Someone the water doesn't hurt.", mus="tension"),
    B(s_roof_group, "One by one, everybody on the roof looks at you.", cam=dict(z=(1.0, 1.12), c0=(400, 420))),
    B(s_june_close, [("JUNE", "I'm coming. You'll need someone who can read a dam gauge.")], lead=0.5),
    B(s_hale_close_day, [("HALE", "And take the dog. That dog knows things the rest of us don't.")], lead=0.5),
    B(s_lily_day, [("LILY", "Wait! Take this. It's Radar's whistle.")], lead=0.4, mus="tender"),
    B(s_whistle, "A tin whistle on a yellow string.", min=3.6),
    B(s_lily_day, [("LILY", "If you blow it, he always comes back. So you have to come back too. That's the rule.")], lead=0.5),
    # ---- UP THE RIVER ----
    B(s_river_dawn, "The river runs north out of the city, through a forest that's been underwater for six nights.", chapter="Up the river",
      mus="mystery", amb=dict(water=0.6, wind=0.3, room=0.0, deep=0.0), sfx=[(0.3, "paddle", dict(g=0.15))]),
    B(s_river_dawn, "The trees stick up out of the water like hands.", cam=dict(z=(1.05, 1.12))),
    B(s_river_dawn, [("JUNE", "Sixteen degrees, huh? You're still colder than this river.")], lead=0.4),
    B(s_river_part, "At sunset, the eyes come. They see the boat... and they move aside.", sfx=[(0.4, "eyes", dict(g=0.3)), (0.8, "bubbles", dict(dur=2, g=0.2))]),
    B(s_river_part, "Rule eight. They make way for you.", plate=("RULE 8", "THEY MAKE WAY FOR YOU", "rule", 3.4), min=4.0),
    B(s_river_part, [("JUNE", "Still works. Good.")], lead=0.4, min=3.0),
    B(s_river_sign, "Then, after dark, the river bends. And you pass a sign.", mus="dread"),
    B(s_river_close, "The eyes here don't move aside.", min=3.6, sfx=[(0.4, "eyes", dict(g=0.4)), (0.5, "growl", dict(dur=2, g=0.2, f0=55))]),
    B(s_river_close, "They follow. Close. Closer than any of them ever came in the city.", cam=dict(z=(1.0, 1.15)), sfx=[(0.3, "heart", dict(dur=5, bpm=100, g=0.4))]),
    B(s_river_close, [("JUNE", "Why aren't they moving? Why aren't they moving?")], lead=0.3),
    B(s_river_close, "Because these aren't Lily's. Up here, you're nobody's. You're a stranger."),
    B(s_river_lamp, "June hits the boat lamp. The eyes sink, the way they always did. Light still works.", sfx=[(0.4, "click", dict(g=0.4)), (0.5, "ignite", dict(g=0.3))]),
    B(s_river_lamp, "For now.", min=2.8),
    # ---- PORT HOLLOW ----
    B(s_arrive, "And then the valley opens up.", chapter="Tobias", mus="mystery", amb=AMB_NIGHT, cam=dict(z=(1.15, 1.0))),
    B(s_arrive, "Houses on stilts, half underwater. A white church on the hill. And at the very end of the valley... the dam."),
    B(s_arrive, [("JUNE", "Hale was right. Same dam. Same bell. Same everything.")], lead=0.4),
    B(s_arrive, "The water here isn't rising from the sea. It's spilling over the top of that wall.", cam=dict(z=(1.0, 1.15), c0=(640, 300))),
    B(s_church_roof, [("TOBIAS", "Over here! Over here, quick! It's ten fifty!")], lead=0.3, mus="tension", sfx=[(0.4, "bell", dict(g=0.1, f=440))]),
    B(s_tobias_close, "Tobias Reed. Ferry captain. He hasn't slept in six nights, and it shows."),
    B(s_tobias_close, [("TOBIAS", "You came up the river? Through them? Nobody comes up the river.")], lead=0.4),
    B(s_tobias_fear, [("TOBIAS", "...Why are you so cold? You're cold like the water.")], lead=0.5),
    B(s_june_close, [("JUNE", "Long story.")], lead=0.4, min=2.6),
    B(s_tobias_close, [("TOBIAS", "Then tell it inside. Fog comes at eleven. Every night. Like a train.")], lead=0.4),
    # ---- THE FOG ----
    B(s_church_in, "Inside the church: nine families. Forty-one people. Every candle in Port Hollow.", chapter="The fog", mus="dread", amb=AMB_IN,
      hud=dict(water=2, flares=0, clock="10:57 PM")),
    B(s_church_in, [("TOBIAS", "You know the water rules? Forget them. The fog has its own.")], lead=0.4),
    B(s_church_in, "The oldest people sit on the outside of the pews. Nobody explains why. Nobody has to.", cam=dict(z=(1.05, 1.12))),
    B(s_dam_fog, "At eleven exactly, the fog comes over the dam.", amb=AMB_NIGHT, hud=dict(water=2, flares=0, clock="11:00 PM"),
      sfx=[(0.3, "whoosh", dict(dur=4, g=0.35, lo=60, hi=300)), (0.4, "riser", dict(dur=3, g=0.2))]),
    B(s_dam_fog, "It doesn't blow. It pours. Like water over a spillway.", cam=dict(z=(1.1, 1.25), c0=(640, 300))),
    B(s_fog_roll, "It rolls down the valley, and every lamp it touches goes out.", sfx=[(1.2, "hiss", dict(g=0.2, dur=0.6)), (2.4, "hiss", dict(g=0.2, dur=0.6)), (3.6, "hiss", dict(g=0.2, dur=0.6))]),
    B(s_fog_roll, "Fog is water too.", plate=("PORT HOLLOW  /  RULE 1", "FOG IS WATER TOO", "rule", 3.4), min=4.0),
    B(s_fog_eyes, "And inside it, red eyes. Walking. Above the waterline. Across roofs. Up the stairs.", sfx=[(0.4, "eyes", dict(g=0.4)), (0.6, "steps", dict(dur=4, rate=1.0, kind="wet", g=0.25))]),
    B(s_church_in, [("TOBIAS", "Light doesn't stop them in the fog. We tried. Flares, lamps, everything.")], lead=0.4, amb=AMB_IN),
    B(s_window_lamp, "June tries anyway. She holds her lamp up to the window.", sfx=[(0.4, "ignite", dict(g=0.2))]),
    B(s_window_lamp, "The fog touches the glass. The lamp flickers once... and dies.", sfx=[("ve-0.8", "hiss", dict(g=0.35, dur=0.8))]),
    B(s_window_lamp, "Light doesn't work in the fog.", plate=("PORT HOLLOW  /  RULE 2", "LIGHT DOESN'T WORK IN THE FOG", "rule", 3.4), min=4.0),
    B(s_tobias_fear, [("TOBIAS_W", "Now. Nobody. Makes. A sound.")], lead=0.5, mus="silence", min=4.0),
    B(s_church_ext_fog, "The fog reaches the church.", amb=dict(wind=0.3, water=0.2, room=0.0, deep=0.0), mus="dread"),
    B(s_fog_in, "It comes in under the door. The candles go out, one row at a time.", amb=AMB_IN, hud=dict(water=2, flares=0, clock="11:40 PM")),
    B(s_fog_in, "Forty-one people hold their breath.", min=3.6, mus="silence"),
    B(s_walker, "Something walks down the aisle. Slowly. Listening.", mus="dread", sfx=[(0.3, "steps", dict(dur=5, rate=0.7, kind="wet", g=0.3)), (0.4, "heart", dict(dur=6, bpm=70, g=0.4))]),
    B(s_walker, "It stops at the end of every pew. It tilts its head. Then it moves on."),
    B(s_walker, "In the fog, don't make a sound.", plate=("PORT HOLLOW  /  RULE 3", "IN THE FOG, DON'T MAKE A SOUND", "rule", 3.4), min=4.0),
    B(s_dog_growl, "And then Radar sees it.", min=3.2, sfx=[(0.4, "growl", dict(dur=3, g=0.15, f0=70))]),
    B(s_dog_growl, "His lip curls. His chest fills up with a growl that's about to come out."),
    B(s_hand_muzzle, "You close your hand around his muzzle. Please. Please, not now.", sfx=[(0.3, "heart", dict(dur=5, bpm=120, g=0.5))]),
    B(s_walker_you, "It turns toward you.", min=3.6, sfx=[(0.6, "eyes", dict(g=0.3))]),
    B(s_walker_still, "It comes closer. Right in front of you. Close enough to touch."),
    B(s_fog_close, "It leans down. And it looks at you for a long, long time.", cam=dict(z=(1.0, 1.15)), sfx=[(0.5, "sting", dict(g=0.2, dur=5))]),
    B(s_walker_go, "Then it moves on. Toward the back of the church. Toward the bell rope."),
    # ---- MIDNIGHT ----
    B(s_rope, "And at midnight, with every person in that church holding their breath, the bell rope starts to move.", chapter="The bell", mus="tension",
      hud=dict(water=2, flares=0, clock="12:00 AM"), sfx=[(1.0, "knock", dict(g=0.2))]),
    B(s_rope, "By itself.", min=3.2, sfx=[(0.6, "bell", dict(g=0.55, f=174.6))]),
    B(s_tobias_fear, [("TOBIAS_W", "Every night. Nobody rings it. It rings itself.")], lead=0.5, sfx=[(0.3, "bell", dict(g=0.35, f=174.6))]),
    B(s_bell_out, "Twelve rings. And with each one, the fog pulls back. Like a tide going out.", amb=AMB_NIGHT,
      sfx=[(0.8, "bell", dict(g=0.5, f=174.6)), (2.6, "bell", dict(g=0.5, f=174.6)), (4.4, "bell", dict(g=0.45, f=174.6)), (6.2, "bell", dict(g=0.4, f=174.6))]),
    B(s_dam_far, "And when it pulls back over the dam, you see someone up there.", chapter="The dam", mus="mystery", hud=dict(water=2, flares=0, clock="12:01 AM")),
    B(s_dam_far, "Standing on the dam. Holding a lantern that didn't go out in the fog.", cam=dict(z=(1.0, 1.6), c0=(640, 300), c1=(640, 170))),
    B(s_dam_near, "And around them, the light has a gold edge.", min=4.0, sfx=[(0.4, "sting", dict(g=0.25))]),
    B(s_dam_near, "The same gold edge as you.", min=3.6, mus="dread"),
    B(s_june_close, [("JUNE_W", "...There's another one. Another one like you.")], lead=0.5),
    B(s_tobias_fear, [("TOBIAS_W", "That's who rings the bell?")], lead=0.4),
    B(s_dam_near, "The figure raises the lantern. Slowly. Like a signal.", sfx=[(0.4, "whoosh", dict(dur=1.2, g=0.15))]),
    B(s_radar_run, "And Radar pulls out of your hands, and runs out into the fog. Barking.", mus="panic",
      sfx=[(0.3, "bark", dict(g=0.5, seed=21)), (1.0, "bark", dict(g=0.45, seed=22)), (1.9, "bark", dict(g=0.35, seed=23))]),
    B(s_whistle, "You blow Lily's whistle as hard as you can.", sfx=[(0.6, "riser", dict(dur=1.4, g=0.3))]),
    B(s_radar_run, "Somewhere in the fog, the barking stops.", min=3.6, mus="silence"),
    B(s_radar_run, "He doesn't come back.", min=3.6, fadeout=0.8),
    B(s_end, "Next time. Episode ten. The Dam.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=174.6))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 2.0
    valley(c, t, "night", spill=1.0, fog_x=700, fog_k=1.0)
    for i in range(4):
        climber(c, 160 + i * 130, 470, 110, STAND, 1, t, a=0.9)
    vignette(c, 0.4)
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(0, 560, W, 160); c.fill()
    text(c, "FOG IS WATER TOO", 640, 660, 84, WHITE, 1.0)

def thumb2(c):
    t = 1.0
    s_fog_close(c, t, 4.0, None)
    vignette(c, 0.45)
    text(c, "DON'T MAKE", 640, 90, 66, WHITE, 1.0)
    text(c, "A SOUND", 640, 660, 74, RED, 1.0)

def thumb3(c):
    t = 1.0
    s_dam_crest(c, t, 4.0, None, close=True)
    vignette(c, 0.45)
    text(c, "ANOTHER", 330, 140, 70, WHITE, 1.0)
    text(c, "ONE?", 330, 230, 86, GOLD, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 2, Episode 1 (Ep 9) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. The Fog Came Over The Dam (25 chars)  ← recommended
2. Port Hollow | The Waterline Season 2
3. In This Town, The Fog Is Water Too

Playlist: **The Waterline | Episode 9** (also start a "Season 2" playlist)

## Description
Three days after the harbor gate closed, a voice on Hale's radio asks for help: Port Hollow, a valley town under a huge dam built by the same company.

You, June and Radar go up the river. The eyes don't make way for you here. Every night at eleven, fog pours over the dam, and the fog has its own rules.

Would you have kept Radar quiet? Tell us in the comments.

Chapters
{ch}

Season 1 recap: Episodes 1 to 8 in the playlist. Next: Episode 10, The Dam.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, fog horror animation, survival story animated, stick figure animation, dark survival story, animated mystery, the waterline season 2, stickman series

## Pinned comment
Port Hollow rules so far: fog is water too, light doesn't work in the fog, don't make a sound. What do you think rule 4 is?

## Thumbnails (in this folder)
- thumb1: the valley with fog rolling over the dam and figures walking inside it. Text "FOG IS / WATER TOO". Recommended main.
- thumb2: a huge dark head with red eyes in the fog. Text "DON'T MAKE / A SOUND".
- thumb3: a gold-rimmed figure with a lantern on the dam. Text "ANOTHER / ONE?".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
