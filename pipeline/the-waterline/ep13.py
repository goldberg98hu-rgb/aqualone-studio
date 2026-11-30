# THE WATERLINE - Season 3, Episode 13: "Saltmarsh"
from common import *
from core import B
from ep05 import vane, june, VANE_RIM, JUNE_RIM
from ep09 import fog_band, s_june_close, SODIUM
from ep12 import edmund, s_ed_close, s_vane_house, ED_RIM

EP = dict(num=13, file="WL13_Saltmarsh", title="The Town Below The Sea", card="SALTMARSH")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "VANE": ("am_onyx", 0.9, "narrator", "VANE"),
          "EDMUND": ("bm_daniel", 0.84, "narrator", "EDMUND"), "MAREN": ("bf_lily", 0.9, "narrator", "MAREN (LOGBOOK)")}
SEA_G = (0.45, 1.0, 0.75)
SEA_RIM = (0.3, 0.7, 0.6)
SEA_FILL = (0.02, 0.07, 0.07)
AMB_SEA = dict(water=0.8, wind=0.5, room=0.0, deep=0.0, rain=0.0)
AMB_TOWN = dict(wind=0.5, water=0.2, room=0.0, deep=0.0)
AMB_IN = dict(room=0.7, wind=0.4, water=0.2, deep=0.0)

# ---------------- art ----------------
def sea_eyes(c, x, y, s, t, a=1.0, seed=0):
    if a <= 0: return
    wob = math.sin(t * 1.1 + seed) * s * 0.1
    for dx in (-0.32, 0.32):
        ex = x + wob + dx * s
        glow(c, ex, y, s * 0.8, SEA_G, 0.5 * a)
        c.set_source_rgba(0.75, 1, 0.85, a); c.arc(ex, y, s * 0.12, 0, 2 * PI); c.fill()

def sea_one(c, x, gy, s, pose, face=1, t=0.0, a=1.0):
    j = fig(c, x, gy, s, pose, face, rim=SEA_RIM, eyes=(0.75, 1.0, 0.85), fill=SEA_FILL, alpha=0.9 * a, rimw=0.6)
    hx, hy = j["head"]; r = j["r"]
    glow(c, hx + face * r * 0.4, hy - r * 0.1, r * 1.6, SEA_G, 0.25 * a)
    return j

def waves(c, t, y, x0=-20, x1=W + 20, amp=10, col=(0.8, 0.9, 1.0), a=0.35, speed=1.6):
    c.set_source_rgba(*col, a); c.set_line_width(3)
    c.move_to(x0, y)
    for x in range(int(x0), int(x1) + 20, 20):
        c.line_to(x, y + amp * math.sin(x * 0.03 + t * speed) + amp * 0.5 * math.sin(x * 0.071 - t * 2.1))
    c.stroke()

def cross(c, t, tide=0.6, knock=0.0):
    sky(c, t, "night", moon_xy=(1100, 90))
    sea_y = lerp(520, 330, tide)
    c.set_source_rgb(0.05, 0.08, 0.13); c.rectangle(-20, sea_y, 620, H); c.fill()
    g = cairo.LinearGradient(0, sea_y, 0, H); g.add_color_stop_rgba(0, 0.12, 0.2, 0.3, 1); g.add_color_stop_rgba(1, 0.01, 0.02, 0.04, 1)
    c.set_source(g); c.rectangle(-20, sea_y, 620, H); c.fill()
    waves(c, t, sea_y, -20, 600, 8)
    for i in range(10):
        sea_eyes(c, 40 + i * 55, sea_y + 120 + (i % 3) * 60, 10, t, 0.4 + 0.5 * knock, 600 + i)
    c.set_source_rgb(0.42, 0.42, 0.44)
    c.move_to(560, 250); c.line_to(660, 250); c.line_to(760, 720); c.line_to(520, 720); c.close_path(); c.fill()
    c.set_source_rgb(0.5, 0.5, 0.52); c.rectangle(550, 240, 120, 14); c.fill()
    text(c, "THE SEA", 280, sea_y - 40, 30, (0.6, 0.85, 1.0), 0.85, spacing=5)
    text(c, "SALTMARSH", 1000, 700, 26, (1, 0.8, 0.5), 0.85, spacing=5)
    c.set_source_rgb(0.12, 0.11, 0.1); c.rectangle(690, 620, 620, 120); c.fill()
    for i in range(6):
        x = 720 + i * 95; h = 80 + (i % 3) * 20
        c.set_source_rgb(0.09, 0.085, 0.12); c.rectangle(x, 620 - h, 80, h); c.fill()
        c.move_to(x - 6, 620 - h); c.line_to(x + 40, 620 - h - 34); c.line_to(x + 86, 620 - h); c.close_path(); c.fill()
        c.set_source_rgba(1, 0.75, 0.4, 0.25); c.rectangle(x + 30, 620 - h + 25, 16, 18); c.fill()
    c.set_source_rgba(0.45, 0.8, 1.0, 0.5); c.set_line_width(2); c.set_dash([8, 6])
    c.move_to(560, sea_y); c.line_to(1280, sea_y); c.stroke(); c.set_dash([])
    text(c, "HIGH TIDE", 1180, sea_y - 12, 18, (0.45, 0.8, 1.0), 0.8 * tide, shadow=False, spacing=3)
    if knock > 0:
        for i in range(6):
            p = pulses(t, [0.3 + i * 0.37 + (i % 2) * 0.1], 0.35)
            if p > 0:
                y = 320 + i * 60
                c.new_path(); c.set_source_rgba(1, 1, 1, 0.7 * p * knock); c.set_line_width(3); c.arc(640, y, 20 + 40 * (1 - p), -PI / 2, PI / 2); c.stroke()

def s_cross(c, t, d, K): cross(c, t, tide=seg(t, 0.0, d) * 0.6)
def s_cross_high(c, t, d, K): cross(c, t, tide=0.6 + 0.4 * seg(t, 0.0, d))
def s_cross_knock(c, t, d, K): cross(c, t, tide=1.0, knock=1.0)

def wall_close(c, t, knocks=1.0, n=6):
    c.set_source_rgb(0.38, 0.38, 0.4); c.paint()
    vgrad(c, [(0, (0.3, 0.31, 0.35)), (1, (0.22, 0.22, 0.26))])
    c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(2)
    for j in range(8): c.move_to(0, j * 95); c.line_to(W, j * 95)
    c.stroke()
    for i in range(30):
        c.set_source_rgba(0.85, 0.85, 0.8, 0.12); c.arc((i * 211) % W, 80 + (i * 97) % 520, 14 + i % 20, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.12, 0.11, 0.1); c.rectangle(0, 640, W, 80); c.fill()
    times = [0.4 + k * 0.55 for k in range(int(n))]
    for k, tk in enumerate(times):
        p = pulses(t, [tk], 0.5) * knocks
        if p <= 0: continue
        x = 200 + (k * 337) % 900; y = 160 + (k * 173) % 380
        c.new_path(); c.set_source_rgba(0.95, 0.95, 0.9, 0.8 * p); c.set_line_width(4)
        c.arc(x, y, 20 + 50 * (1 - p), 0, 2 * PI); c.stroke()
        for q in range(8):
            a = q * PI / 4 + k
            c.new_path(); c.arc(x + math.cos(a) * 40 * (1.4 - p), y + math.sin(a) * 40 * (1.4 - p), 5, 0, 2 * PI); c.fill()
    dark(c, 0.15)

def s_wall(c, t, d, K): wall_close(c, t, 1.0, 5)
def s_wall_many(c, t, d, K): wall_close(c, t, 1.0, 40)

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 3  /  EPISODE 1", name=EP["card"])

def coast_road(c, t, d):
    sky(c, t, "dawn", moon_xy=None)
    glow(c, 1000, 420, 300, (1.0, 0.7, 0.45), 0.35)
    c.set_source_rgb(0.25, 0.22, 0.3); c.rectangle(-20, 430, W + 40, 300); c.fill()
    water(c, t, 430, "dawn", seed=160, x1=W + 20)
    c.set_source_rgb(0.12, 0.1, 0.14)
    c.move_to(-20, 560); c.curve_to(300, 520, 900, 520, W + 20, 560); c.line_to(W + 20, H); c.line_to(-20, H); c.close_path(); c.fill()
    c.set_source_rgb(0.2, 0.2, 0.22); c.rectangle(-20, 575, W + 40, 30); c.fill()
    x = lerp(-200, 1400, seg(t, 0.0, d))
    c.set_source_rgb(0.08, 0.08, 0.1); c.rectangle(x - 110, 520, 220, 60); c.fill()
    c.move_to(x - 70, 520); c.line_to(x - 40, 480); c.line_to(x + 60, 480); c.line_to(x + 90, 520); c.close_path(); c.fill()
    c.set_source_rgba(1, 0.8, 0.5, 0.5); c.rectangle(x - 30, 488, 40, 28); c.fill(); c.rectangle(x + 18, 488, 36, 28); c.fill()
    for wx in (x - 70, x + 70):
        c.set_source_rgb(0.03, 0.03, 0.04); c.arc(wx, 585, 22, 0, 2 * PI); c.fill()

def s_coast(c, t, d, K): coast_road(c, t, d)

def s_car_in(c, t, d, K):
    c.set_source_rgb(0.1, 0.09, 0.11); c.paint()
    c.save(); c.rectangle(80, 80, 1120, 300); c.clip()
    sky(c, t, "dawn", moon_xy=None)
    off = (t * 120) % 300
    water(c, t, 260, "dawn", seed=161)
    for i in range(6):
        x = i * 300 - off
        c.set_source_rgb(0.15, 0.13, 0.18); c.rectangle(x, 200, 8, 70); c.fill()
    c.restore()
    c.set_source_rgb(0.06, 0.055, 0.07); c.set_line_width(26); c.rectangle(80, 80, 1120, 300); c.stroke()
    c.move_to(640, 80); c.line_to(640, 380); c.stroke()
    vane(c, 400, 700, 300, SIT, 1, t)
    c.set_source_rgb(0.05, 0.05, 0.06); c.set_line_width(12); c.arc(470, 470, 60, 0, 2 * PI); c.stroke()
    hero(c, 860, 700, 300, SIT, -1, t)
    dog(c, 980, 650, 80, -1, t, "sit")

def town(c, t, d, laundry=True, sign=False, lighthouse=True):
    sky(c, t, "day", moon_xy=None)
    c.set_source_rgb(0.42, 0.42, 0.44); c.rectangle(-20, 120, W + 40, 120); c.fill()
    c.set_source_rgb(0.5, 0.5, 0.52); c.rectangle(-20, 110, W + 40, 14); c.fill()
    if lighthouse:
        c.set_source_rgb(0.85, 0.85, 0.85); c.rectangle(1080, 20, 30, 92); c.fill()
        c.set_source_rgb(0.7, 0.15, 0.12); c.rectangle(1080, 50, 30, 18); c.fill()
        c.set_source_rgb(0.2, 0.2, 0.22); c.rectangle(1076, 6, 38, 16); c.fill()
    for i in range(7):
        x = -30 + i * 200; h = 230 + (i % 3) * 40
        c.set_source_rgb(0.3 + 0.04 * (i % 2), 0.27, 0.3); c.rectangle(x, 600 - h, 180, h); c.fill()
        c.set_source_rgb(0.22, 0.18, 0.2); c.move_to(x - 10, 600 - h); c.line_to(x + 90, 600 - h - 60); c.line_to(x + 190, 600 - h); c.close_path(); c.fill()
        c.set_source_rgb(0.18, 0.16, 0.18)
        for (wx, wy_) in ((x + 25, 600 - h + 40), (x + 110, 600 - h + 40)):
            c.rectangle(wx, wy_, 45, 60); c.fill()
    c.set_source_rgb(0.25, 0.24, 0.26); c.rectangle(-20, 600, W + 40, 120); c.fill()
    for i in range(10):
        c.set_source_rgb(0.5, 0.44, 0.32); c.rectangle(80 + i * 110, 570, 90, 30); c.fill()
    if laundry:
        c.set_source_rgba(0.2, 0.2, 0.2, 0.8); c.set_line_width(2); c.move_to(160, 360); c.curve_to(400, 400, 600, 400, 840, 360); c.stroke()
        cols = [(0.8, 0.3, 0.3), (0.85, 0.85, 0.8), (0.3, 0.5, 0.8), (0.9, 0.8, 0.3), (0.85, 0.85, 0.8)]
        for k in range(5):
            x = 230 + k * 120; y = 385 + 8 * math.sin(k)
            sw = 8 * math.sin(t * 3 + k)
            c.set_source_rgb(*cols[k]); c.move_to(x, y); c.line_to(x + 60, y); c.line_to(x + 60 + sw, y + 70); c.line_to(x + sw, y + 70); c.close_path(); c.fill()
    if sign:
        c.set_source_rgb(0.25, 0.2, 0.16); c.rectangle(1000, 430, 10, 170); c.fill()
        c.set_source_rgb(0.85, 0.82, 0.72); c.move_to(940, 430); c.line_to(1160, 430); c.line_to(1190, 460); c.line_to(1160, 490); c.line_to(940, 490); c.close_path(); c.fill()
        text(c, "LIGHTHOUSE  /  GATE 1", 1060, 468, 18, (0.15, 0.15, 0.15), 1.0, shadow=False, spacing=1)

def s_town(c, t, d, K): town(c, t, d)
def s_town_sign(c, t, d, K):
    town(c, t, d, laundry=False, sign=True)
    hero(c, 600, 640, 180, walk(t), 1, t); june(c, 480, 640, 170, walk(t + 0.3), 1, t, tablet=False)
    vane(c, 360, 640, 180, walk(t + 0.6), 1, t); edmund(c, 250, 640, 160, P(lean=0.2), 1, t); dog(c, 700, 640, 64, 1, t, "walk")

def lighthouse(c, t, x=640, base=560, s=1.0, lamp=0.0, beam_ang=None):
    c.set_source_rgb(0.85, 0.85, 0.85)
    c.move_to(x - 60 * s, base); c.line_to(x - 40 * s, base - 380 * s); c.line_to(x + 40 * s, base - 380 * s); c.line_to(x + 60 * s, base); c.close_path(); c.fill()
    c.set_source_rgb(0.7, 0.15, 0.12)
    for k in range(3):
        y0 = base - (60 + k * 110) * s
        c.move_to(x - 58 * s + k * 6 * s, y0); c.line_to(x - 54 * s + k * 6 * s, y0 - 40 * s); c.line_to(x + 54 * s - k * 6 * s, y0 - 40 * s); c.line_to(x + 58 * s - k * 6 * s, y0); c.close_path(); c.fill()
    c.set_source_rgb(0.2, 0.2, 0.22); c.rectangle(x - 55 * s, base - 395 * s, 110 * s, 15 * s); c.fill()
    c.set_source_rgba(0.6, 0.7, 0.75, 0.5) if lamp <= 0 else c.set_source_rgba(1, 0.92, 0.7, 1)
    c.rectangle(x - 34 * s, base - 455 * s, 68 * s, 60 * s); c.fill()
    c.set_source_rgb(0.15, 0.15, 0.17); c.move_to(x - 44 * s, base - 455 * s); c.line_to(x, base - 495 * s); c.line_to(x + 44 * s, base - 455 * s); c.close_path(); c.fill()
    if lamp > 0:
        glow(c, x, base - 425 * s, 200 * s, (1, 0.92, 0.7), 0.6 * lamp)
        if beam_ang is not None:
            c.save(); c.translate(x, base - 425 * s); c.rotate(beam_ang)
            g = cairo.LinearGradient(0, 0, 1400, 0); g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.45 * lamp); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.0)
            c.set_source(g); c.move_to(0, -10); c.line_to(1400, -160); c.line_to(1400, 160); c.line_to(0, 10); c.close_path(); c.fill()
            c.restore()

def breakwater(c, t, d, walk_k=0.0, tide=0.3, eyes=0.0, mood="sunset", people=True, lamp=0.0):
    sky(c, t, mood, moon_xy=(1100, 90) if mood == "night" else None)
    wy = lerp(470, 430, tide)
    water(c, t, wy, mood, seed=162, refl=((1000, (1, 0.9, 0.6), 0.5 * lamp, 120),))
    waves(c, t, wy, amp=12, a=0.3)
    c.set_source_rgb(0.3, 0.3, 0.32)
    c.move_to(-20, 600); c.line_to(940, 470); c.line_to(1060, 470); c.line_to(1300, 760); c.line_to(-20, 760); c.close_path(); c.fill()
    c.set_source_rgb(0.4, 0.4, 0.42); c.move_to(-20, 600); c.line_to(940, 470); c.line_to(950, 476); c.line_to(-20, 612); c.close_path(); c.fill()
    lighthouse(c, t, 1000, 480, 0.7, lamp=lamp)
    for i in range(12):
        sea_eyes(c, 60 + i * 80, wy + 60 + (i % 3) * 40, 10, t, eyes * (0.6 + 0.3 * math.sin(t + i)), 620 + i)
    if people:
        u = walk_k
        for k, (kind, off) in enumerate((("you", 0.0), ("june", -0.06), ("vane", -0.12), ("ed", -0.16), ("dog", 0.04))):
            uu = clamp(u + off)
            x = lerp(100, 860, uu); y = lerp(590, 486, uu); s = lerp(1.0, 0.45, uu)
            ph = walk(t * 1.1 + k)
            if kind == "you": hero(c, x, y, 170 * s, ph, 1, t)
            elif kind == "june": june(c, x, y, 160 * s, ph, 1, t, tablet=False)
            elif kind == "vane": vane(c, x, y, 170 * s, ph, 1, t)
            elif kind == "ed": edmund(c, x, y, 150 * s, P(lean=0.2), 1, t)
            else: dog(c, x, y, 60 * s, 1, t, "walk")

def s_lighthouse_far(c, t, d, K): breakwater(c, t, d, people=False, mood="day")
def s_bw_walk(c, t, d, K): breakwater(c, t, d, walk_k=lerp(0.0, 0.35, seg(t, 0, d)), tide=0.3)
def s_bw_walk2(c, t, d, K): breakwater(c, t, d, walk_k=lerp(0.35, 0.6, seg(t, 0, d)), tide=0.5, eyes=seg(t, 0.5, d), mood="sunset")
def s_bw_eyes(c, t, d, K): breakwater(c, t, d, walk_k=0.6, tide=0.6, eyes=1.0, mood="night")
def s_bw_walk3(c, t, d, K): breakwater(c, t, d, walk_k=lerp(0.6, 0.95, seg(t, 0, d)), tide=0.7, eyes=1.0, mood="night")

def s_sea_close(c, t, d, K):
    sky(c, t, "night", moon_xy=None)
    water(c, t, 300, "night", seed=163)
    waves(c, t, 300, amp=14, a=0.3)
    c.save(); c.rectangle(-20, 300, W + 40, H); c.clip()
    for i in range(4):
        sea_one(c, 200 + i * 300, 820, 420, STAND, 1 if i % 2 else -1, t, a=0.8)
    c.restore()
    waves(c, t, 300, amp=14, a=0.5)

def s_dog_growl(c, t, d, K):
    c.set_source_rgb(0.08, 0.08, 0.12); c.paint()
    glow(c, 300, 600, 400, SEA_G, 0.15)
    dog_close(c, t, mode="growl", look=-1)

def s_door_lh(c, t, d, K):
    c.set_source_rgb(0.1, 0.1, 0.13); c.paint()
    c.set_source_rgb(0.82, 0.82, 0.82); c.rectangle(340, -20, 600, 760); c.fill()
    c.set_source_rgb(0.7, 0.15, 0.12); c.rectangle(340, 120, 600, 90); c.fill()
    k = ease(seg(t, 0.6, 2.0))
    c.set_source_rgb(0.02, 0.02, 0.03); c.rectangle(530, 300, 220, 420); c.fill()
    c.set_source_rgb(0.25, 0.3, 0.35)
    c.save(); c.translate(530, 300); c.scale(lerp(1.0, 0.15, k), 1.0); c.rectangle(0, 0, 220, 420); c.restore(); c.fill()
    c.set_source_rgb(0.75, 0.6, 0.3); c.arc(lerp(720, 560, k), 520, 10, 0, 2 * PI); c.fill()

def keeper_room(c, t, log_k=0.0, people=True):
    c.set_source_rgb(0.32, 0.3, 0.3); c.paint()
    c.set_source_rgb(0.22, 0.2, 0.2); c.arc(640, 360, 700, 0, PI); c.fill()
    c.set_source_rgb(0.15, 0.17, 0.22); c.arc(640, 200, 90, 0, 2 * PI); c.fill()
    c.set_source_rgba(0.4, 0.5, 0.6, 0.5); c.arc(640, 200, 80, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.3, 0.22, 0.15); c.rectangle(420, 470, 440, 20); c.fill(); c.rectangle(440, 490, 14, 120); c.fill(); c.rectangle(826, 490, 14, 120); c.fill()
    c.set_source_rgb(0.85, 0.82, 0.72); c.rectangle(560, 440, 160, 30); c.fill()
    c.set_source_rgb(0.2, 0.15, 0.12); c.rectangle(1000, 220, 60, 200); c.fill()
    c.set_source_rgb(0.15, 0.2, 0.3); c.move_to(990, 230); c.line_to(1070, 230); c.line_to(1090, 420); c.line_to(970, 420); c.close_path(); c.fill()
    c.set_source_rgb(0.85, 0.85, 0.8); c.rectangle(200, 260, 80, 100); c.fill()
    if people:
        hero(c, 300, 640, 220, breathe(STAND, t), 1, t); june(c, 180, 640, 205, STAND, 1, t, tablet=False)
        vane(c, 960, 640, 220, STAND, -1, t); edmund(c, 1080, 640, 190, P(lean=0.2), -1, t); dog(c, 400, 640, 70, 1, t, "sit")

def s_keeper(c, t, d, K): keeper_room(c, t)

def s_log(c, t, d, K, page=0):
    c.set_source_rgb(0.25, 0.2, 0.16); c.paint()
    c.set_source_rgb(0.88, 0.85, 0.74); c.rectangle(170, 60, 470, 620); c.fill(); c.rectangle(650, 60, 470, 620); c.fill()
    c.set_source_rgba(0, 0, 0, 0.2); c.rectangle(636, 60, 18, 620); c.fill()
    entries = [["DAY 1", "Knocking at high tide.", "Under the wall."], ["DAY 9", "They knock in rhythm.", "Three, then two."],
               ["DAY 20", "I think I understand", "them now."], ["DAY 26", "They are not knocking", "to get in."]]
    for k, e in enumerate(entries):
        if k > page: break
        px = 200 if k < 2 else 680; py = 110 + (k % 2) * 290
        for li, line in enumerate(e):
            text(c, line, px + 200, py + li * 46, 30 if li == 0 else 26, (0.2, 0.15, 0.3), fade(t, 0.2, 99, 0.5, 0.1) if k == page else 1.0, shadow=False, font="DejaVu Serif")
    text(c, "KEEPER'S LOG  /  SALTMARSH LIGHT", 640, 40, 20, (0.9, 0.85, 0.7), 0.8, shadow=False, spacing=3)

def s_log0(c, t, d, K): s_log(c, t, d, K, 0)
def s_log1(c, t, d, K): s_log(c, t, d, K, 1)
def s_log2(c, t, d, K): s_log(c, t, d, K, 2)
def s_log3(c, t, d, K): s_log(c, t, d, K, 3)

def lamp_room(c, t, lit=0.0):
    sky(c, t, "night", moon_xy=(1100, 90))
    c.set_source_rgb(0.08, 0.08, 0.1)
    for k in range(5): c.rectangle(100 + k * 270, 0, 20, H); c.fill()
    c.set_source_rgb(0.12, 0.12, 0.14); c.rectangle(0, 560, W, 160); c.fill()
    c.set_source_rgba(0.6, 0.75, 0.8, 0.35 + 0.5 * lit); c.save(); c.translate(640, 360); c.scale(1.0, 1.4); c.arc(0, 0, 150, 0, 2 * PI); c.restore(); c.fill()
    c.set_source_rgba(0.9, 0.95, 1.0, 0.4); c.set_line_width(3)
    for k in range(7): c.move_to(640 - 150 + k * 50, 160); c.line_to(640 - 150 + k * 50, 560); c.stroke()
    if lit > 0:
        glow(c, 640, 360, 500, (1, 0.92, 0.7), 0.7 * lit)
    hero(c, 360, 640, 230, P(a1=(1.6, 0.3), a2=(0.2, 0.2)), 1, t)

def s_lamp_dark(c, t, d, K): lamp_room(c, t, 0.0)
def s_lamp_light(c, t, d, K): lamp_room(c, t, ease(seg(t, 0.6, 1.8)))

def beam_sea(c, t, d, rows=1.0, giant=0.0, ang0=-0.3, ang1=0.3):
    sky(c, t, "night", moon_xy=None)
    dark(c, 0.3)
    wy = 330
    water(c, t, wy, "night", seed=164)
    ang = lerp(ang0, ang1, seg(t, 0.0, d))
    bx = 640 + math.tan(ang) * 900
    c.save()
    c.move_to(480, H + 40); c.line_to(800, H + 40); c.line_to(bx + 620, wy - 10); c.line_to(bx - 620, wy - 10); c.close_path(); c.clip()
    g = cairo.LinearGradient(0, H, 0, wy); g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.35); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.08)
    c.set_source(g); c.paint()
    for row in range(5):
        y = wy + 20 + row * row * 14 + row * 20; s = 30 + row * 26
        for i in range(-12, 13):
            x = 640 + i * (40 + row * 40) * 0.8
            sea_one(c, x, y + s, s, STAND, 1, t, a=rows * 0.9)
    c.restore()
    if giant > 0:
        gy = wy + 10 - 120 * giant
        c.new_path(); c.set_source_rgba(0.02, 0.05, 0.06, giant); c.arc(bx, wy + 10, 260 * giant + 40, PI, 2 * PI); c.close_path(); c.fill()
        c.new_path(); c.set_source_rgba(*SEA_RIM, 0.6 * giant); c.set_line_width(4); c.arc(bx, wy + 10, 260 * giant + 40, PI * 1.05, PI * 1.95); c.stroke()
        sea_eyes(c, bx, gy + 10, 110, t, giant, 999)
        water(c, t, wy + 8, "night", seed=165, alpha=0.6)
    c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(1)
    for k in range(10):
        y = wy + 4 + k * k * 5; c.move_to(-20, y); c.line_to(W + 20, y); c.stroke()

def s_beam(c, t, d, K): beam_sea(c, t, d, rows=1.0)
def s_beam_turn(c, t, d, K): beam_sea(c, t, d, rows=1.0, ang0=0.3, ang1=0.0)
def s_beam_far(c, t, d, K): beam_sea(c, t, d, rows=0.9, giant=seg(t, 1.0, d), ang0=0.0, ang1=0.0)

def s_stairs_down(c, t, d, K):
    c.set_source_rgb(0.05, 0.05, 0.07); c.paint()
    for k in range(14):
        a = k * 0.55 + t * 0.05
        r = 300 - k * 14
        x = 640 + r * math.cos(a); y = 360 + r * 0.35 * math.sin(a) + k * 20
        c.set_source_rgba(0.4, 0.4, 0.45, 0.8 - k * 0.04); c.rectangle(x - 40, y, 80, 10); c.fill()
    glow(c, 640, 640, 220, SEA_G, 0.1 + 0.25 * pulses(t, [1.6], 0.8))

def s_end(c, t, d, K):
    end_card(c, t, d, "WHAT ARE THEY WARNING US ABOUT?", "NEXT: EPISODE 14", "THE KEEPER")

BEATS = [
    # ---- COLD OPEN ----
    B(s_cross, "This is Saltmarsh. The sea is on one side of that wall. The town is on the other.", fadein=1.0, mus="mystery", amb=AMB_SEA,
      chapter="Below the sea", hud=dict(tide="+1.0 M", clock="9:40 PM")),
    B(s_cross, "Saltmarsh has been here three hundred years. Below the sea, the whole time.", cam=dict(z=(1.0, 1.1), c0=(760, 520))),
    B(s_cross, "The wall is seven metres tall and fifty years old.", cam=dict(z=(1.1, 1.25), c0=(620, 420))),
    B(s_cross_high, "And the town is lower. At high tide, the sea is four metres higher than the roofs.", hud=dict(tide="+4.2 M", clock="11:58 PM"),
      sfx=[(0.5, "surge", dict(dur=4, g=0.3))]),
    B(s_wall, "For the last month, at every high tide, something has been knocking on the other side of that wall.",
      sfx=[(0.4, "knock", dict(g=0.4)), (0.95, "knock", dict(g=0.35)), (1.5, "knock", dict(g=0.4)), (2.05, "knock", dict(g=0.35)), (2.6, "knock", dict(g=0.4))]),
    B(s_wall_many, "Not one knock. Thousands.", min=3.6, mus="dread",
      sfx=[(0.2 + k * 0.12, "knock", dict(g=0.15 + 0.03 * (k % 3))) for k in range(26)]),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=110))]),
    # ---- THE ROAD ----
    B(s_coast, "Two weeks after Port Hollow, Vane drives his father to the coast.", chapter="The coast road", mus="tender",
      amb=dict(wind=0.4, water=0.4, room=0.0, deep=0.0), fadein=0.4),
    B(s_car_in, "You, June, and Radar in the back seat. Edmund in the front, under a blanket, watching the sea like it might come through the window."),
    B(s_ed_close, [("EDMUND", "I haven't seen the sea in thirty years, Arthur.")], lead=0.4),
    B(s_vane_house, [("VANE", "You told everyone gate one was concrete and steel.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "Saltmarsh. The first town I ever saved. And the first one I ever lied to.")], lead=0.4),
    B(s_vane_house, [("VANE", "Lied about what, Dad?")], lead=0.5, min=3.0),
    B(s_ed_close, [("EDMUND", "About what was on the other side of the wall.")], lead=0.5, mus="mystery"),
    B(s_car_in, "Nobody asks what he means. Nobody wants to be the first."),
    B(s_car_in, "You're twenty-one degrees now. Your hands are warm. Radar sleeps on your feet like any ordinary dog.", mus="tender"),
    B(s_car_in, "Lily made you promise to call her every night. You have. Every single night. She always asks about Radar first."),
    B(s_june_close, [("JUNE", "Forty-one towns below sea level. If gate one goes, the sea walks right into every one of them.")], lead=0.4),
    # ---- SALTMARSH ----
    B(s_town, "Saltmarsh is empty. Evacuated three weeks ago. Laundry still on the lines.", chapter="Saltmarsh", mus="mystery", amb=AMB_TOWN,
      hud=dict(tide="-0.8 M", clock="2:15 PM")),
    B(s_town, "Sandbags in every doorway. Every shutter closed. The wall at the end of every street.", cam=dict(z=(1.0, 1.1))),
    B(s_town, "A dog bowl on a step. A bicycle chained to a railing. Like everybody meant to come back by dinner.", cam=dict(z=(1.1, 1.18), c0=(500, 420))),
    B(s_june_close, [("JUNE", "Where did they all go?"), ("VANE", "Inland. Anywhere higher than the sea.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "I poured that wall myself. Fifty years ago. It was supposed to be the only one I ever built.")], lead=0.4),
    B(s_town_sign, "A sign points down to the harbor. Lighthouse. Gate one."),
    B(s_lighthouse_far, "At the end of a long stone breakwater, the lighthouse. Dark."),
    B(s_ed_close, [("EDMUND", "That light has been on every night for fifty years. It's how the gate knows we're still here.")], lead=0.4),
    B(s_lighthouse_far, "Gate one doesn't answer a bell. It answers a light.", plate=("SEA RULE 1", "THE LIGHTHOUSE MUST NOT GO DARK", "rule", 3.6), min=4.6),
    B(s_june_close, [("JUNE", "Then who turned it off?")], lead=0.5, min=3.0),
    # ---- THE BREAKWATER ----
    B(s_bw_walk, "The tide turns at six. You start walking.", chapter="The breakwater", mus="tension", amb=AMB_SEA, hud=dict(tide="+0.4 M", clock="6:05 PM"),
      sfx=[(0.3, "steps", dict(dur=5, rate=1.6, kind="stone", g=0.25))]),
    B(s_bw_walk, "The breakwater is a kilometre long. Halfway out, the sea is on both sides of you, and it's rising."),
    B(s_bw_walk, "Vane holds his father's arm the whole way. Neither of them says anything about it.", cam=dict(z=(1.1, 1.2), c0=(300, 520))),
    B(s_bw_walk2, "And as the tide comes in, it starts. Under the stones. Under your feet.", hud=dict(tide="+2.1 M", clock="7:30 PM"),
      sfx=[(0.6 + k * 0.5, "knock", dict(g=0.25)) for k in range(6)]),
    B(s_bw_walk2, [("JUNE", "Tide's at plus two and climbing. We have an hour, maybe less.")], lead=0.4),
    B(s_bw_walk2, "Every high tide, they knock.", plate=("SEA RULE 2", "EVERY HIGH TIDE, THEY KNOCK", "rule", 3.6), min=4.4,
      sfx=[(0.4 + k * 0.45, "knock", dict(g=0.22)) for k in range(8)]),
    B(s_bw_walk2, "Three knocks, then two. Three, then two. Like a heartbeat under the stones.", sfx=[(0.5, "knock", dict(g=0.25)), (0.8, "knock", dict(g=0.25)), (1.1, "knock", dict(g=0.25)), (1.6, "knock", dict(g=0.25)), (1.9, "knock", dict(g=0.25))]),
    B(s_dog_growl, "Radar stops. Growls at the water.", min=3.4, sfx=[(0.3, "growl", dict(dur=3, g=0.3, f0=60))]),
    B(s_sea_close, "And you see them. These eyes aren't red. They're green. Pale, sea green.", mus="dread", sfx=[(0.5, "eyes", dict(g=0.35)), (0.6, "sting", dict(g=0.2))]),
    B(s_ed_close, [("EDMUND", "Don't look at them. They're not like the ones you know. They were never people.")], lead=0.4),
    B(s_bw_eyes, "Rule eight doesn't work here. They don't make way for you. They don't even seem to notice you.", hud=dict(tide="+3.0 M", clock="8:40 PM")),
    B(s_bw_eyes, "They're all looking the same way. Not at the town. Not at you. Out. At the sea.", cam=dict(z=(1.0, 1.15), c0=(400, 520))),
    B(s_bw_walk3, "You walk the last of the breakwater with the water splashing over the stones.", sfx=[(0.6, "splash", dict(g=0.3)), (2.2, "splash", dict(g=0.3))]),
    B(s_bw_walk3, "The waves hit the stones and throw spray higher than your head. Radar stays pressed against your leg.", sfx=[(0.8, "splash", dict(g=0.35))]),
    # ---- THE KEEPER'S ROOM ----
    B(s_door_lh, "The lighthouse door is unlocked.", chapter="The keeper", amb=AMB_IN, mus="mystery", sfx=[(0.6, "click", dict(g=0.3))]),
    B(s_keeper, "The keeper's room. A cold stove. A coat on a hook. A cup of tea, three weeks old. Nobody here."),
    B(s_keeper, "Her boots are by the door. Wherever she went, she went barefoot.", mus="dread", cam=dict(z=(1.0, 1.1))),
    B(s_keeper, [("EDMUND", "The keeper's name is Maren. Maren Holt. She's been here since she was nineteen.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "I hired her. She was the only one who was never afraid of them.")], lead=0.4),
    B(s_log0, "On the table, her logbook. Open.", sfx=[(0.4, "whoosh", dict(dur=0.6, g=0.1))]),
    B(s_log0, [("MAREN", "Day one. Knocking at high tide. Under the wall.")], lead=0.4),
    B(s_log1, [("MAREN", "Day nine. They knock in rhythm. Three, then two. Three, then two.")], lead=0.4, sfx=[(1.6, "knock", dict(g=0.2)), (1.9, "knock", dict(g=0.2)), (2.2, "knock", dict(g=0.2)), (2.7, "knock", dict(g=0.2)), (3.0, "knock", dict(g=0.2))]),
    B(s_log1, [("MAREN", "Day fourteen. One of them waved at me today. I waved back.")], lead=0.4),
    B(s_log2, [("MAREN", "Day twenty. I think I understand them now.")], lead=0.4),
    B(s_log2, [("MAREN", "Day twenty-two. Something is coming. They are afraid. I didn't know they could be afraid.")], lead=0.4),
    B(s_log3, [("MAREN", "Day twenty-six. They are not knocking to get in.")], lead=0.5, mus="dread"),
    B(s_log3, "The page after that is blank.", min=3.6),
    B(s_keeper, [("JUNE", "Then what are they knocking for?")], lead=0.4),
    B(s_keeper, "Outside, the tide keeps rising. Plus three point five. Plus three point eight.", hud=dict(tide="+3.8 M", clock="10:50 PM")),
    B(s_ed_close, [("EDMUND", "...Light the lamp. Light the lamp first. Then we'll know.")], lead=0.4),
    # ---- THE LIGHT ----
    B(s_lamp_dark, "You climb to the lamp room. A lens as big as a car, cold and dark.", chapter="The light", mus="tension", hud=dict(tide="+3.9 M", clock="11:20 PM"),
      sfx=[(0.3, "steps", dict(dur=4, rate=1.6, kind="metal", g=0.25))]),
    B(s_lamp_dark, [("EDMUND", "Maren used to say the light was the only conversation she ever needed.")], lead=0.4),
    B(s_lamp_light, "You find the switch. And for the first time in a month, the Saltmarsh light comes on.",
      sfx=[(0.6, "click", dict(g=0.4)), (0.7, "ignite", dict(g=0.4)), (0.8, "riser", dict(dur=2, g=0.25))]),
    B(s_lamp_light, "The lens starts to turn. Slowly. Like it's been waiting.", sfx=[(0.4, "growl", dict(dur=3, g=0.08, f0=90))]),
    B(s_beam, "The beam swings out over the water.", mus="mystery", amb=AMB_SEA),
    B(s_beam, "And it shows you what's out there.", min=3.6, cam=dict(z=(1.0, 1.1))),
    B(s_beam, "Rows of them. Hundreds of rows. Standing in the sea, shoulder to shoulder, facing out. Away from the town.", mus="dread"),
    B(s_beam, "When the light passes over them, some of them turn their heads. They look up at the lighthouse. At you.", cam=dict(z=(1.1, 1.2))),
    B(s_june_close, [("JUNE", "They're... glad. They're glad the light is back.")], lead=0.5),
    B(s_beam_turn, "They aren't attacking the wall. They're standing in front of it.", sfx=[(0.6, "sting", dict(g=0.2))]),
    B(s_june_close, [("JUNE", "They're not knocking to get in. They're knocking to tell us they're still there.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "...Gate one was never concrete, Arthur. It was them. I made a deal with them. Fifty years ago.")], lead=0.5),
    B(s_ed_close, [("EDMUND", "They kept their side for fifty years. I never came back to check on them. Not once.")], lead=0.4),
    B(s_vane_house, [("VANE", "A deal for what?")], lead=0.5, min=3.0),
    B(s_ed_close, [("EDMUND", "To hold back something worse.")], lead=0.8, min=3.6),
    B(s_vane_house, [("VANE", "What's worse than them?")], lead=0.5, min=3.0),
    B(s_ed_close, [("EDMUND", "The sea, Arthur. Just the sea. With nothing standing in front of it.")], lead=0.5),
    B(s_beam_far, "And way out past the last row, where the beam only just reaches...", mus="silence", hud=dict(tide="+4.2 M", clock="11:58 PM")),
    B(s_beam_far, "...something rises out of the sea. And opens its eyes.", min=4.2, mus="dread", sfx=[(1.0, "braam", dict(g=0.6, dur=5)), (1.2, "eyes", dict(g=0.5))], shake=[(1.2, 6, 1.0)]),
    B(s_wall_many, "And at midnight, at the highest tide of the year, the knocking stops. All at once.", sfx=[(0.2 + k * 0.1, "knock", dict(g=0.15)) for k in range(12)]),
    B(s_stairs_down, "Silence.", min=3.2, mus="silence"),
    B(s_stairs_down, "Radar's ears go flat. June grabs your arm. Vane steps in front of his father."),
    B(s_stairs_down, "Then one knock. Not on the wall. On the lighthouse door. Below you.", min=4.4, fadeout=0.8,
      sfx=[(1.6, "knock", dict(g=0.6)), (1.65, "impact", dict(g=0.3, size=0.6))]),
    B(s_end, "Next time. Episode fourteen. The Keeper.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=110))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 2.0
    cross(c, t, tide=1.0, knock=1.0)
    vignette(c, 0.4)
    text(c, "THE SEA IS", 960, 215, 66, WHITE, 1.0)
    text(c, "HIGHER", 960, 300, 84, (0.45, 0.8, 1.0), 1.0)

def thumb2(c):
    t = 1.0
    s_sea_close(c, t, 4.0, None)
    vignette(c, 0.45)
    text(c, "THEY WERE NEVER", 640, 100, 62, WHITE, 1.0)
    text(c, "PEOPLE", 640, 185, 86, SEA_G, 1.0)

def thumb3(c):
    t = 3.0
    beam_sea(c, t, 4.0, rows=1.0, giant=1.0, ang0=0.0, ang1=0.0)
    vignette(c, 0.4)
    c.set_source_rgba(0, 0, 0, 0.5); c.rectangle(0, 590, W, 130); c.fill()
    text(c, "WHAT ARE THEY HOLDING BACK?", 640, 675, 60, WHITE, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 3, Episode 1 (Ep 13) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. The Town Below The Sea (22 chars)  ← recommended
2. Saltmarsh | The Waterline Season 3
3. Something Knocks On This Sea Wall Every High Tide

Playlist: **The Waterline | Episode 13** (start a "Season 3" playlist)

## Description
Saltmarsh is a town below sea level, behind a wall. At high tide the sea is four metres higher than the roofs. For a month, something has been knocking on the other side of that wall, and the lighthouse has been dark.

Edmund Vane built gate one fifty years ago. Now he has to tell his son what it really is.

What do you think rises out of the sea? Tell us in the comments.

Chapters
{ch}

Previously: Episode 12, The Man Who Drowned A Village (Season 2 finale). Next: Episode 14, The Keeper.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, sea wall, lighthouse horror animation, survival story animated, stick figure animation, dark survival story, animated mystery, the waterline season 3

## Pinned comment
Sea rule 1: the lighthouse must not go dark. Sea rule 2: every high tide, they knock. Who's knocking on the lighthouse door?

## Thumbnails (in this folder)
- thumb1: cross-section of the sea wall, the sea higher than the town's roofs. Text "THE SEA IS / HIGHER". Recommended main.
- thumb2: green-eyed sea ones standing in the water. Text "THEY WERE NEVER / PEOPLE".
- thumb3: the lighthouse beam on rows of them and a giant shape with green eyes far out. Text "WHAT ARE THEY / HOLDING BACK?".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
