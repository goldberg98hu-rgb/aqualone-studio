# THE WATERLINE - Season 2, Episode 10: "The Dam"
from common import *
from core import B
from ep05 import june, JUNE_RIM
from ep08 import thermal_fig
from ep09 import (tobias, TOB_RIM, fog_band, fog_front, dam, stilt_house, church, hills, valley, drowned_trees,
                  s_tobias_close, s_tobias_fear, s_june_close, FOG, SODIUM)

EP = dict(num=10, file="WL10_The_Dam", title="Someone Rings The Bell From The Dam", card="THE DAM")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "TOBIAS": ("bm_lewis", 0.92, "narrator", "TOBIAS"),
          "NELL": ("bf_isabella", 0.9, "narrator", "NELL"), "NELL_W": ("bf_isabella", 0.85, "narrator", "NELL (WHISPER)")}
SEPIA = (0.62, 0.46, 0.3)
NELL_SCARF = (0.55, 0.2, 0.18)
AMB_DAY = dict(water=0.4, wind=0.45, room=0.0, deep=0.0)
AMB_IN = dict(room=0.7, wind=0.25, water=0.0, deep=0.0)
AMB_LAKE = dict(water=0.3, wind=0.5, room=0.0, deep=0.2)

# ---------------- art ----------------
def nell(c, x, gy, s, pose, face=1, t=0.0, lantern=1.0):
    j = fig(c, x, gy, s, pose, face, rim=GOLD, rimw=1.0)
    hx, hy = j["head"]; r = j["r"]
    nx, ny = j["neck"]; px, py = j["hip"]
    c.set_source_rgb(0.1, 0.14, 0.16)
    c.move_to(nx - s * 0.07, ny); c.line_to(nx + s * 0.07, ny); c.line_to(px + s * 0.11, py + s * 0.14); c.line_to(px - s * 0.11, py + s * 0.14); c.close_path(); c.fill()
    c.set_source_rgb(*NELL_SCARF)
    c.move_to(hx - r * 1.12, hy + r * 0.5); c.curve_to(hx - r * 1.3, hy - r * 1.45, hx + r * 1.3, hy - r * 1.45, hx + r * 1.12, hy + r * 0.5)
    c.line_to(hx + r * 0.8, hy + r * 0.1); c.curve_to(hx + r * 0.7, hy - r * 0.9, hx - r * 0.7, hy - r * 0.9, hx - r * 0.8, hy + r * 0.1); c.close_path(); c.fill()
    if lantern > 0:
        lx, ly = j["hand1"]
        glow(c, lx, ly, s * 1.3, SODIUM, 0.4 * lantern)
        c.set_source_rgba(1, 0.78, 0.4, lantern); c.rectangle(lx - s * 0.035, ly, s * 0.07, s * 0.1); c.fill()
    return j

def mud(c, t, k, pan=0.0):
    c.set_source_rgb(0.22, 0.17, 0.13); c.paint()
    for i in range(9):
        y = 60 + i * 76
        c.set_source_rgb(0.3, 0.23, 0.17) if i % 2 else c.set_source_rgb(0.27, 0.21, 0.16)
        c.rectangle(-50, y, W + 100, 70); c.fill()
        c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(-50, y + 68, W + 100, 8); c.fill()
    for i in range(5):
        c.set_source_rgba(0.45, 0.5, 0.58, 0.35); c.save(); c.translate(150 + i * 270 - pan * 200, 200 + (i * 173) % 400); c.scale(1.0, 0.35); c.arc(0, 0, 90, 0, 2 * PI); c.restore(); c.fill()
    n = 9
    for i in range(n):
        if i / n > k: break
        x = 1240 - i * 150 - pan * 300; y = 520 - i * 40 + (30 if i % 2 else -30)
        c.set_source_rgba(0.1, 0.07, 0.05, 0.85)
        c.save(); c.translate(x, y); c.rotate(-0.25)
        c.save(); c.scale(1.0, 0.85); c.arc(0, 0, 18, 0, 2 * PI); c.restore(); c.fill()
        for (dx, dy) in ((-18, -22), (-6, -30), (8, -30), (20, -22)):
            c.arc(dx, dy, 7, 0, 2 * PI); c.fill()
        c.restore()

STAIR = [(400, 700), (900, 600), (380, 480), (900, 360), (380, 240), (900, 120), (640, 40)]
def stair_pt(u):
    n = len(STAIR) - 1; f = clamp(u) * n; i = min(n - 1, int(f)); k = f - i
    (x0, y0), (x1, y1) = STAIR[i], STAIR[i + 1]
    return lerp(x0, x1, k), lerp(y0, y1, k), (1 if x1 > x0 else -1)

def dam_face(c, t, mood="day", people=(), seep=1.0, crack=0.0):
    sky(c, t, mood, moon_xy=None)
    c.set_source_rgb(0.33, 0.33, 0.36); c.rectangle(120, 0, 1040, H); c.fill()
    c.set_source_rgba(0.1, 0.1, 0.12, 0.4); c.set_line_width(2)
    for i in range(1, 10): c.move_to(120 + i * 104, 0); c.line_to(120 + i * 104, H)
    for j in range(1, 8): c.move_to(120, j * 90); c.line_to(1160, j * 90)
    c.stroke()
    for i in range(10):
        x = 160 + i * 103 + 20 * math.sin(i)
        c.set_source_rgba(0.12, 0.16, 0.2, 0.35 * seep); c.rectangle(x, 0, 6 + (i % 3) * 3, H); c.fill()
    if crack > 0:
        c.set_source_rgba(0.05, 0.05, 0.06, 0.9); c.set_line_width(4)
        pts = [(700, 300), (690, 330), (715, 360), (700, 400), (725, 440), (710, 480)]
        n = max(2, int(len(pts) * crack))
        c.move_to(*pts[0])
        for p in pts[1:n]: c.line_to(*p)
        c.stroke()
    c.set_source_rgba(0.55, 0.55, 0.58, 0.9); c.set_line_width(10)
    c.move_to(*STAIR[0])
    for p in STAIR[1:]: c.line_to(*p)
    c.stroke()
    c.set_source_rgba(0.15, 0.15, 0.17, 0.9); c.set_line_width(2)
    for k in range(len(STAIR) - 1):
        (x0, y0), (x1, y1) = STAIR[k], STAIR[k + 1]
        c.move_to(x0, y0 - 30); c.line_to(x1, y1 - 30); c.stroke()
        for q in range(9):
            u = q / 8.0; c.move_to(lerp(x0, x1, u), lerp(y0, y1, u)); c.line_to(lerp(x0, x1, u), lerp(y0, y1, u) - 30); c.stroke()
    for (kind, u) in people:
        x, y, f = stair_pt(u)
        ph = walk(t * 1.4 + u * 9)
        if kind == "you": hero(c, x, y, 105, ph, f, t)
        elif kind == "june": june(c, x, y, 100, ph, f, t, tablet=False)
        elif kind == "tob": tobias(c, x, y, 105, ph if u < 0.99 else STAND, f, t)
        elif kind == "nell": nell(c, x, y, 100, ph, f, t, lantern=1.0)

def s_mud(c, t, d, K): mud(c, t, seg(t, 0.3, d))
def s_mud_pan(c, t, d, K): mud(c, t, 1.0, pan=seg(t, 0.0, d))
def s_dam_up(c, t, d, K): dam_face(c, t, "dawn")
def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 2  /  EPISODE 2", name=EP["card"])

def dock(c, t, extra=None, mood="day"):
    sky(c, t, mood, moon_xy=None)
    dam(c, t, 420, 860, 170, 470)
    hills(c, 470)
    church(c, 1060, 300, 0.75, t, lit=0.0)
    water(c, t, 520, mood, seed=130)
    c.set_source_rgb(0.24, 0.18, 0.13); c.rectangle(-20, 560, W + 40, 30); c.fill()
    c.set_source_rgb(0.16, 0.12, 0.09)
    for k in range(9): c.rectangle(40 + k * 150, 585, 14, 140); c.fill()
    tobias(c, 420, 562, 200, SIT, 1, t)
    c.set_source_rgb(0.85, 0.85, 0.85); c.rectangle(505, 520, 18, 24); c.fill()
    hero(c, 720, 562, 200, breathe(STAND, t), -1, t)
    june(c, 860, 562, 185, STAND, -1, t, tablet=False)
    if extra: extra(c)

def s_dock(c, t, d, K): dock(c, t)

def sepia(c, k=0.45):
    tint(c, SEPIA, k); vignette(c, 0.55)
    for i in range(40):
        x = (i * 397 + int(c.__hash__() % 7)) % W
        c.set_source_rgba(0, 0, 0, 0.05); c.rectangle(x, 0, 1, H); c.fill()

def village(c, t, wy=None, people=True):
    sky(c, t, "day", moon_xy=None)
    c.set_source_rgb(0.28, 0.32, 0.22)
    c.move_to(-20, 420); c.curve_to(300, 360, 800, 380, W + 20, 400); c.line_to(W + 20, H); c.line_to(-20, H); c.close_path(); c.fill()
    for i in range(8):
        x = 80 + i * 150; y = 470 + (i % 3) * 30
        c.set_source_rgb(0.5, 0.42, 0.33); c.rectangle(x, y - 70, 110, 70); c.fill()
        c.set_source_rgb(0.35, 0.22, 0.18); c.move_to(x - 10, y - 70); c.line_to(x + 55, y - 115); c.line_to(x + 120, y - 70); c.close_path(); c.fill()
        c.set_source_rgb(0.2, 0.18, 0.16); c.rectangle(x + 15, y - 50, 20, 22); c.fill()
    church(c, 640, 440, 1.2, t, lit=0.0, col=(0.8, 0.78, 0.72))
    if people:
        for i in range(7):
            fig(c, 140 + i * 170, 640, 120, breathe(STAND, t + i), 1 if i % 2 else -1, rim=(0.9, 0.85, 0.7), rimw=0.6)
    if wy is not None:
        water(c, t, wy, "day", seed=131)

def s_village(c, t, d, K): village(c, t); sepia(c)
def s_village_flood(c, t, d, K): village(c, t, wy=lerp(720, 380, ease(seg(t, 0.3, d))), people=False); sepia(c)

def s_letter(c, t, d, K):
    c.set_source_rgb(0.2, 0.17, 0.15); c.paint()
    c.save(); c.translate(640, 370); c.rotate(-0.04)
    c.set_source_rgb(0.88, 0.84, 0.72); c.rectangle(-300, -320, 600, 640); c.fill()
    text(c, "VANE & SON ENGINEERING", 0, -250, 28, (0.25, 0.2, 0.15), 1.0, shadow=False, spacing=3)
    text(c, "NOTICE OF RELOCATION", 0, -190, 34, (0.5, 0.1, 0.08), 1.0, shadow=False, spacing=2)
    text(c, "OLD HOLLOW", 0, -140, 26, (0.25, 0.2, 0.15), 1.0, shadow=False, spacing=5)
    c.set_source_rgba(0.3, 0.25, 0.2, 0.5)
    for k in range(9): c.rectangle(-240, -90 + k * 34, 480 - (k % 3) * 60, 8); c.fill()
    text(c, "30 DAYS", 0, 250, 44, (0.5, 0.1, 0.08), fade(t, 1.0, 99, 0.3, 0.1), shadow=False, spacing=4)
    c.set_source_rgba(0.15, 0.15, 0.3, 0.9); c.set_line_width(3)
    k = seg(t, 2.0, 3.2)
    c.move_to(60, 190)
    for q in range(int(24 * k)):
        c.line_to(60 + q * 8, 190 + 10 * math.sin(q * 1.3))
    c.stroke()
    c.restore()
    sepia(c, 0.3)

def s_photo(c, t, d, K):
    c.set_source_rgb(0.15, 0.13, 0.12); c.paint()
    c.save(); c.translate(640, 360); c.rotate(0.05)
    c.set_source_rgb(0.9, 0.88, 0.82); c.rectangle(-250, -300, 500, 560); c.fill()
    c.set_source_rgb(0.4, 0.5, 0.55); c.rectangle(-220, -270, 440, 440); c.fill()
    c.restore()
    c.save(); c.translate(640, 360); c.rotate(0.05); c.translate(-640, -360)
    tobias(c, 560, 600, 300, STAND, 1, t)
    nell(c, 720, 600, 280, P(a1=(0.3, 0.2), a2=(-1.0, 0.3)), -1, t, lantern=0.0)
    c.restore()
    tint(c, SEPIA, 0.2)
    text(c, "NELL & TOBY", 660, 650, 30, (0.25, 0.2, 0.15), 0.9, shadow=False, spacing=4)

def s_nell_storm(c, t, d, K):
    k = seg(t, 0.0, d)
    dam_face(c, t, "storm", people=[("nell", lerp(0.1, 0.5, k))])
    rain(c, t, 1.2, 0.3)
    if (t % 3.3) < 0.1: tint(c, (0.8, 0.85, 1), 0.3)
    tint(c, (0.4, 0.45, 0.6), 0.15)

def s_climb(c, t, d, K, u0=0.0, u1=0.2, tob=True):
    k = seg(t, 0.0, d)
    u = lerp(u0, u1, k)
    ppl = [("you", u + 0.02), ("june", u)]
    if tob is True: ppl.append(("tob", u - 0.02))
    elif tob: ppl.append(("tob", tob))
    dam_face(c, t, "day", people=ppl, crack=0.0)

def s_climb_a(c, t, d, K): s_climb(c, t, d, K, 0.02, 0.18)
def s_climb_b(c, t, d, K): s_climb(c, t, d, K, 0.18, 0.32)
def s_climb_stop(c, t, d, K): s_climb(c, t, d, K, 0.45, 0.47, tob=0.44)
def s_climb_c(c, t, d, K):
    k = seg(t, 0.0, d)
    dam_face(c, t, "day", people=[("you", lerp(0.5, 0.72, k)), ("june", lerp(0.48, 0.7, k)), ("tob", lerp(0.44, 0.6, seg(t, 2.0, d)))])
def s_climb_top(c, t, d, K):
    k = seg(t, 0.0, d)
    dam_face(c, t, "day", people=[("you", lerp(0.85, 1.0, k)), ("june", lerp(0.83, 0.98, k)), ("tob", lerp(0.8, 0.96, k))])

def s_gauge(c, t, d, K):
    c.set_source_rgb(0.3, 0.3, 0.33); c.paint()
    c.set_source_rgb(0.85, 0.85, 0.82); c.arc(640, 360, 250, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(6); c.arc(640, 360, 250, 0, 2 * PI); c.stroke()
    for i in range(11):
        a = PI * 0.75 + i * PI * 1.5 / 10
        c.move_to(640 + math.cos(a) * 200, 360 + math.sin(a) * 200); c.line_to(640 + math.cos(a) * 235, 360 + math.sin(a) * 235); c.stroke()
    c.set_source_rgba(0.8, 0.1, 0.08, 0.6); c.set_line_width(26); c.arc(640, 360, 215, PI * 0.75 + PI * 1.5 * 0.9, PI * 0.75 + PI * 1.5); c.stroke()
    v = lerp(0.6, 0.98, ease(seg(t, 0.3, 1.8))) + 0.004 * math.sin(t * 9)
    a = PI * 0.75 + v * PI * 1.5
    c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(10); c.move_to(640, 360); c.line_to(640 + math.cos(a) * 190, 360 + math.sin(a) * 190); c.stroke()
    c.arc(640, 360, 20, 0, 2 * PI); c.fill()
    text(c, "RESERVOIR  %d%%" % int(v * 100), 640, 520, 36, (0.15, 0.15, 0.15), 1.0, shadow=False, spacing=2)

def s_crack(c, t, d, K):
    c.set_source_rgb(0.34, 0.34, 0.37); c.paint()
    for i in range(60):
        c.set_source_rgba(0, 0, 0, 0.04); c.arc((i * 211) % W, (i * 137) % H, 10 + i % 30, 0, 2 * PI); c.fill()
    k = seg(t, 0.3, d - 0.5)
    pts = [(560, -10), (600, 120), (580, 230), (650, 330), (630, 430), (700, 540), (690, 730)]
    n = 2 + int((len(pts) - 2) * k)
    c.set_source_rgb(0.05, 0.05, 0.06); c.set_line_width(14); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pts[0])
    for p in pts[1:n]: c.line_to(*p)
    c.stroke()
    for i in range(6):
        y = (t * 120 + i * 120) % 760
        c.set_source_rgba(0.5, 0.6, 0.75, 0.6); c.arc(600 + 20 * math.sin(i), y, 6, 0, 2 * PI); c.fill()
    c.set_source_rgba(0.2, 0.25, 0.3, 0.4); c.rectangle(560, 0, 140, H); c.fill()

def reservoir(c, t, mood="day", eyes=0.0, bell=0.0, fog=0.0, zoom_steeple=False):
    sky(c, t, mood, moon_xy=(1100, 90) if mood == "night" else None)
    c.set_source_rgb(0.12, 0.12, 0.17) if mood != "day" else c.set_source_rgb(0.28, 0.3, 0.36)
    c.move_to(-20, 200); c.line_to(560, 370); c.line_to(-20, 420); c.close_path(); c.fill()
    c.move_to(W + 20, 180); c.line_to(720, 370); c.line_to(W + 20, 430); c.close_path(); c.fill()
    m = MOODS[mood]
    g = cairo.LinearGradient(0, 370, 0, H)
    g.add_color_stop_rgb(0, *mixc(m["water"][0], (0.6, 0.6, 0.7), 0.15)); g.add_color_stop_rgb(1, *m["water"][1])
    c.set_source(g); c.rectangle(-20, 370, W + 40, H); c.fill()
    c.set_source_rgba(1, 1, 1, 0.06); c.set_line_width(1)
    for k in range(14):
        y = 380 + k * k * 2.2; c.move_to(-20, y); c.line_to(W + 20, y + 0.5 * math.sin(t + k)); c.stroke()
    sx, sy = 640, 372
    c.set_source_rgb(0.08, 0.08, 0.1)
    c.move_to(sx - 7, sy + 4); c.line_to(sx - 7, sy - 26); c.line_to(sx, sy - 44); c.line_to(sx + 7, sy - 26); c.line_to(sx + 7, sy + 4); c.close_path(); c.fill()
    for (rx, rw) in ((560, 26), (700, 30), (600, 18)):
        c.move_to(rx, sy + 4); c.line_to(rx + rw / 2, sy - 9); c.line_to(rx + rw, sy + 4); c.close_path(); c.fill()
    if bell > 0:
        for r in range(4):
            rr = ((t * 60 + r * 40) % 160)
            c.set_source_rgba(0.8, 0.85, 1.0, bell * 0.4 * (1 - rr / 160)); c.set_line_width(2)
            c.save(); c.translate(sx, sy + 4); c.scale(1.0, 0.25); c.arc(0, 0, rr * 3, 0, 2 * PI); c.restore(); c.stroke()
    if eyes > 0:
        for i in range(70):
            row = i // 14; x = 30 + (i % 14) * 92 + row * 20; y = 400 + row * row * 30 + row * 30
            a = eyes * clamp((t * 3 - (i % 9) * 0.1)) * (0.7 + 0.3 * math.sin(t + i))
            under_eyes(c, x, y, 4 + row * 2.5, t, a, 300 + i)
    if fog > 0:
        fog_band(c, t, lerp(560, 300, fog), 720, fog * 1.2, seed=31)
    c.set_source_rgb(0.3, 0.3, 0.33); c.rectangle(-20, 640, W + 40, 100); c.fill()
    c.set_source_rgb(0.38, 0.38, 0.41); c.rectangle(-20, 630, W + 40, 14); c.fill()

def s_res(c, t, d, K): reservoir(c, t, "day")
def s_res_night(c, t, d, K): reservoir(c, t, "night")
def s_res_bell(c, t, d, K): reservoir(c, t, "night", bell=1.0)
def s_res_eyes(c, t, d, K): reservoir(c, t, "night", bell=0.5, eyes=seg(t, 0.4, d))
def s_res_fog(c, t, d, K): reservoir(c, t, "night", fog=seg(t, 0.3, d))

def spill_top(c, t, under=False, hands=0.0):
    sky(c, t, "day", moon_xy=None)
    c.set_source_rgb(0.3, 0.3, 0.33); c.rectangle(-20, 420, W + 40, 300); c.fill()
    for i in range(4):
        x = 140 + i * 280
        c.set_source_rgb(0.35, 0.35, 0.38); c.rectangle(x - 30, 140, 40, 300); c.fill()
        c.set_source_rgba(0.6, 0.7, 0.8, 0.55)
        for w in range(6):
            c.rectangle(x + 14 + w * 38, 330 + 6 * math.sin(t * 4 + w), 22, 400); c.fill()
        c.save(); c.translate(x + 120, 250); c.rotate(0.06 * (1 if i % 2 else -1))
        c.set_source_rgb(0.45, 0.25, 0.15); c.rectangle(-112, -60, 224, 120); c.fill()
        c.set_source_rgba(0.25, 0.12, 0.08, 0.8); c.set_line_width(4); c.rectangle(-112, -60, 224, 120); c.stroke()
        for q in range(6):
            c.arc(-95 + q * 38, -45, 4, 0, 2 * PI); c.fill(); c.arc(-95 + q * 38, 45, 4, 0, 2 * PI); c.fill()
        c.set_source_rgba(0.15, 0.08, 0.05, 0.6); c.set_line_width(6); c.move_to(-60, -30); c.line_to(20, 40); c.stroke()
        c.restore()
    for i in range(4):
        c.set_source_rgba(0.7, 0.75, 0.8, 0.25); c.rectangle(-20, 440 + i * 60 + 10 * math.sin(t * 3 + i), W + 40, 6); c.fill()

def s_spill(c, t, d, K): spill_top(c, t)

def s_gates_under(c, t, d, K):
    c.set_source_rgb(0.01, 0.03, 0.06); c.paint()
    for i in range(3):
        x0 = 100 + i * 420
        c.set_source_rgb(0.25, 0.16, 0.12); c.rectangle(x0, 80, 320, 60); c.fill()
        c.set_source_rgba(0.6, 0.4, 0.3, 0.6); c.set_line_width(3); c.rectangle(x0, 80, 320, 60); c.stroke()
    glow(c, 640, 300, 700, (0.15, 0.3, 0.6), 0.22)
    k = seg(t, 0.4, d - 0.5)
    for i in range(30):
        u = clamp(k * 1.5 - (i % 10) * 0.05)
        if u <= 0: continue
        gx = 120 + (i // 10) * 420 + (i % 10) * 30
        x0, y0 = gx + 40 * math.sin(i), 760
        ex, ey = gx, lerp(760, 150, u)
        c.set_source_rgba(*UNDER_FILL, 0.95); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x0, y0); c.line_to(ex, ey); c.stroke()
        c.set_source_rgba(*UNDER_RIM, 0.8); c.set_line_width(2); c.move_to(x0 - 9, y0); c.line_to(ex - 9, ey); c.stroke()
    for i in range(10):
        under_eyes(c, 80 + i * 120, 640 + (i % 2) * 40, 12, t, k * 0.9, 330 + i)
    for i in range(25):
        y = H - (t * 70 + i * 47) % (H + 40); x = 40 + (i * 157) % 1200
        c.set_source_rgba(0.6, 0.75, 1.0, 0.25); c.set_line_width(1.5); c.arc(x, y, 2 + i % 4, 0, 2 * PI); c.stroke()

def ctrl_ext(c, t, mood="day", glow_k=0.6):
    sky(c, t, mood, moon_xy=(1100, 90) if mood == "night" else None)
    c.set_source_rgb(0.3, 0.3, 0.33); c.rectangle(-20, 520, W + 40, 200); c.fill()
    c.set_source_rgb(0.4, 0.4, 0.42); c.rectangle(380, 250, 520, 270); c.fill()
    c.set_source_rgb(0.32, 0.32, 0.35); c.rectangle(360, 230, 560, 30); c.fill()
    glow(c, 520, 380, 160, GOLD, 0.4 * glow_k)
    c.set_source_rgba(1, 0.82, 0.45, 0.5 + 0.5 * glow_k); c.rectangle(440, 320, 160, 110); c.fill()
    c.set_source_rgb(0.18, 0.16, 0.15); c.rectangle(700, 340, 100, 180); c.fill()
    c.set_source_rgba(0.6, 0.55, 0.4, 0.8); c.set_line_width(3); c.move_to(880, 300); c.curve_to(1000, 330, 1100, 450, W + 20, 560); c.stroke()

def s_ctrl_ext(c, t, d, K):
    ctrl_ext(c, t)
    hero(c, 300, 520, 170, breathe(STAND, t), 1, t); june(c, 200, 520, 160, STAND, 1, t, tablet=False); tobias(c, 100, 520, 165, STAND, 1, t)

def ctrl_in(c, t, nell_pose=SIT, radar=True, lever=0.0, fog=0.0, faces=0.0, you=True, others=True, dusk=0.0, zoom=1.35):
    c.set_source_rgb(0.22, 0.22, 0.24); c.paint()
    c.save(); c.translate(640, 360); c.scale(zoom, zoom); c.translate(-690, -460)
    _ctrl_in(c, t, nell_pose, radar, lever, fog, faces, you, others, dusk)
    c.restore()

def _ctrl_in(c, t, nell_pose, radar, lever, fog, faces, you, others, dusk):
    c.set_source_rgb(0.22, 0.22, 0.24); c.rectangle(-300, -300, W + 600, H + 600); c.fill()
    c.set_source_rgb(0.16, 0.16, 0.18); c.rectangle(-300, 560, W + 600, 400); c.fill()
    c.save(); c.rectangle(360, 110, 560, 300); c.clip()
    reservoir(c, t, "night" if dusk > 0.5 else "day", fog=fog)
    if faces > 0:
        for i in range(5):
            x = 420 + i * 110; climber(c, x, 520, 260, STAND, -1 if x > 640 else 1, t, a=faces)
    c.restore()
    c.set_source_rgb(0.12, 0.12, 0.13); c.set_line_width(16); c.rectangle(360, 110, 560, 300); c.stroke()
    c.move_to(640, 110); c.line_to(640, 410); c.stroke()
    c.set_source_rgb(0.3, 0.3, 0.33); c.rectangle(60, 200, 220, 260); c.fill()
    for i in range(3):
        for j in range(4):
            c.set_source_rgba(0.3, 0.9, 0.5, 0.6) if (i + j) % 3 == 0 else c.set_source_rgba(0.6, 0.6, 0.6, 0.6)
            c.arc(100 + i * 70, 240 + j * 55, 9, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.25, 0.25, 0.27); c.set_line_width(14); c.arc(1110, 330, 80, 0, 2 * PI); c.stroke()
    for a in range(4):
        ang = a * PI / 2 + t * 0.0
        c.move_to(1110, 330); c.line_to(1110 + 80 * math.cos(ang), 330 + 80 * math.sin(ang)); c.stroke()
    lx = 1000
    ang = lerp(-0.4, 0.5, lever)
    c.save(); c.translate(lx, 560); c.rotate(ang)
    c.set_source_rgb(0.35, 0.33, 0.3); c.rectangle(-10, -200, 20, 200); c.fill()
    c.set_source_rgb(0.75, 0.15, 0.12); c.arc(0, -210, 20, 0, 2 * PI); c.fill()
    c.restore()
    c.set_source_rgba(0.6, 0.55, 0.4, 0.8); c.set_line_width(3); c.move_to(lx, 540); c.line_to(W + 20, 520); c.stroke()
    c.set_source_rgb(0.28, 0.22, 0.16); c.rectangle(470, 470, 260, 16); c.fill(); c.rectangle(490, 486, 12, 80); c.fill(); c.rectangle(700, 486, 12, 80); c.fill()
    lantern_x = 600
    glow(c, lantern_x, 450, 260, SODIUM, 0.35); c.set_source_rgba(1, 0.78, 0.4, 1); c.rectangle(lantern_x - 12, 436, 24, 34); c.fill()
    if nell_pose is not None:
        if nell_pose == "lever":
            nell(c, lx - 70, 640, 230, P(lean=0.2, a1=(1.6 + 0.3 * lever, 0.3), a2=(1.5 + 0.3 * lever, 0.3)), 1, t, lantern=0.0)
        else:
            nell(c, 780, 640, 220, nell_pose, -1, t, lantern=0.0)
    if radar:
        dog(c, 700, 645, 80, -1, t, "sit")
    if you and others:
        hero(c, 300, 650, 210, breathe(STAND, t), 1, t)
        june(c, 180, 650, 195, STAND, 1, t, tablet=False)
        tobias(c, 420, 650, 205, STAND, 1, t)
    if fog > 0.3: tint(c, FOG, 0.06 * fog)
    dark(c, 0.3 * dusk)

def s_ctrl_in(c, t, d, K): ctrl_in(c, t)
def s_ctrl_door(c, t, d, K):
    ctrl_in(c, t, others=False)
    k = ease(seg(t, 0.2, 1.4))
    c.set_source_rgb(0.18, 0.16, 0.15); c.rectangle(-20, -20, lerp(700, 0, k), H + 40); c.fill()
    c.rectangle(lerp(580, W + 20, k), -20, W, H + 40); c.fill()

def s_nell_close(c, t, d, K, look=(0.5, 0.0)):
    c.set_source_rgb(0.2, 0.2, 0.22); c.paint()
    glow(c, 900, 500, 500, SODIUM, 0.3)
    face_close(c, t, x=640, look=look, light="fire", rimcol=GOLD, blink_at=(2.0, 4.6))
    x, y, r = 640, 420, 190
    c.set_source_rgb(*NELL_SCARF)
    c.move_to(x - r * 1.12, y + r * 0.6); c.curve_to(x - r * 1.35, y - r * 1.5, x + r * 1.35, y - r * 1.5, x + r * 1.12, y + r * 0.6)
    c.line_to(x + r * 0.9, y + r * 0.1); c.curve_to(x + r * 0.8, y - r * 1.05, x - r * 0.8, y - r * 1.05, x - r * 0.9, y + r * 0.1); c.close_path(); c.fill()

def s_th_nell(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.09); c.paint()
    glow(c, 640, 430, 420, (0.45, 0.65, 1.0), 0.35)
    nell(c, 600, 700, 340, breathe(SIT, t), 1, t, lantern=0.0)
    tint(c, (0.2, 0.35, 1.0), 0.4)
    text(c, "11°C", 1030, 220, 96, (0.6, 0.75, 1), fade(t, 0.3, d, 0.4, 0.3), spacing=2)
    text(c, "LAKE BOTTOM: 11°C", 1030, 290, 24, (0.6, 0.75, 1), fade(t, 1.0, d, 0.4, 0.3), shadow=False, spacing=3)

def s_radar_knee(c, t, d, K):
    ctrl_in(c, t, radar=False, you=False)
    dog(c, 740, 600, 90, 1, t, "stand")
    glow(c, 770, 560, 120, GOLD, 0.15)

def s_cable(c, t, d, K):
    ctrl_in(c, t, others=False, radar=False)
    k = seg(t, 0.4, d)
    glow(c, lerp(1000, 1280, k), lerp(540, 520, k), 60, GOLD, 0.5)

def s_cable_valley(c, t, d, K):
    valley(c, t, "day", lamps=0.0, church_lit=0.0)
    c.set_source_rgba(0.8, 0.7, 0.45, 0.9); c.set_line_width(3)
    c.move_to(760, 160); c.curve_to(900, 200, 1000, 260, 1060, 140); c.stroke()
    k = seg(t, 0.3, d - 0.3)
    bx = 760 + 300 * k; by = 160 + 60 * math.sin(k * PI) - 20 * k
    glow(c, bx, by, 50, GOLD, 0.6)

def s_lever(c, t, d, K, rings=()):
    p = pulses(t, list(rings), 0.6)
    ctrl_in(c, t, nell_pose="lever", lever=p, dusk=1.0, fog=1.0, faces=0.7)

def s_lever_n(c, t, d, K): s_lever(c, t, d, K, [K.vs(i) for i in range(len(K.v))])

def s_dusk(c, t, d, K): ctrl_in(c, t, dusk=seg(t, 0.0, d))
def s_ctrl_fog(c, t, d, K): ctrl_in(c, t, dusk=1.0, fog=1.0, faces=seg(t, 0.4, d))
def s_nell_lever_ready(c, t, d, K): ctrl_in(c, t, nell_pose="lever", lever=0.0, dusk=1.0, fog=1.0, faces=0.7)

def s_down_valley(c, t, d, K):
    times = [K.vs(i) for i in range(len(K.v))]
    p = pulses(t, times + [0.8, 2.2, 3.6], 1.0)
    valley(c, t, "night", spill=0.6, lamps=0.0, church_lit=0.3 + 0.6 * p, swing=0.3 * math.sin(t * 2.4),
           fog_k=lerp(1.0, 0.3, seg(t, 0.4, d)))
    glow(c, 1060, 120, 160, GOLD, 0.4 * p)

def s_under_bell(c, t, d, K):
    c.set_source_rgb(0.01, 0.025, 0.05); c.paint()
    for k in range(4):
        x = 300 + k * 230 + 20 * math.sin(t * 0.3 + k)
        c.set_source_rgba(0.5, 0.65, 0.9, 0.03); c.move_to(x - 20, 0); c.line_to(x + 20, 0); c.line_to(x + 120, H); c.line_to(x - 60, H); c.close_path(); c.fill()
    c.set_source_rgb(0.08, 0.1, 0.14)
    c.rectangle(560, 200, 160, 520); c.fill()
    c.move_to(540, 200); c.line_to(640, 40); c.line_to(740, 200); c.close_path(); c.fill()
    c.set_source_rgb(0.03, 0.04, 0.06); c.rectangle(590, 230, 100, 130); c.fill()
    sw = 0.4 * math.sin(t * 2.2)
    c.save(); c.translate(640, 240); c.rotate(sw)
    c.set_source_rgb(0.45, 0.4, 0.3); c.move_to(-40, 100); c.line_to(-26, 0); c.line_to(26, 0); c.line_to(40, 100); c.close_path(); c.fill()
    c.restore()
    for r in range(5):
        rr = ((t * 90 + r * 60) % 300)
        c.set_source_rgba(0.7, 0.8, 1.0, 0.35 * (1 - rr / 300)); c.set_line_width(3); c.arc(640, 290, rr, 0, 2 * PI); c.stroke()
    under_eyes(c, 640, 300, 10, t, 0.9, 340)
    for i in range(20):
        y = H - (t * 60 + i * 47) % (H + 40); x = 100 + (i * 157) % 1100
        c.set_source_rgba(0.6, 0.75, 1.0, 0.25); c.set_line_width(1.5); c.arc(x, y, 2 + i % 4, 0, 2 * PI); c.stroke()

def s_end(c, t, d, K):
    end_card(c, t, d, "WHO RINGS THE BELL UNDER THE LAKE?", "NEXT: EPISODE 11", "OLD HOLLOW")

BEATS = [
    # ---- COLD OPEN ----
    B(s_mud, "Dawn in Port Hollow. The fog is gone. And in the mud on the boardwalk, there are paw prints.", fadein=1.0, mus="mystery",
      amb=AMB_DAY, chapter="Paw prints", hud=dict(water=2, flares=0, clock="5:48 AM")),
    B(s_mud, "Lily's whistle is still around your neck. You blew it until sunrise.", cam=dict(z=(1.05, 1.12))),
    B(s_mud_pan, "They only go one way. Toward the dam.", cam=dict(z=(1.0, 1.1))),
    B(s_dam_up, "Up four hundred steps of wet concrete.", cam=dict(z=(1.0, 1.3), c0=(640, 600), c1=(640, 200))),
    B(s_dam_up, "And somewhere at the very top, a dog is barking.", sfx=[(0.6, "bark", dict(g=0.12, seed=31)), (1.4, "bark", dict(g=0.1, seed=32))],
      cam=dict(z=(1.3, 1.5), c0=(640, 200), c1=(640, 120))),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=174.6))]),
    # ---- TOBIAS'S STORY ----
    B(s_dock, "Tobias doesn't sleep. He makes coffee nobody drinks, and he tells you about the dam.", chapter="Old Hollow", mus="tender", amb=AMB_DAY, fadein=0.4),
    B(s_dock, [("TOBIAS", "Dogs don't last in the fog. I'm sorry.")], lead=0.4),
    B(s_dock, "You don't believe him. Neither does June.", cam=dict(z=(1.05, 1.12))),
    B(s_tobias_close, [("TOBIAS", "Thirty years ago there was no lake up there. There was a village. Old Hollow.")], lead=0.4),
    B(s_village, "Old Hollow. Two hundred people. A school. A church. A bell.", mus="mystery", sfx=[(0.6, "bell", dict(g=0.15, f=220))]),
    B(s_tobias_close, [("TOBIAS", "The company needed a reservoir. So they gave everybody a letter and thirty days.")], lead=0.4),
    B(s_letter, "The letter was signed by Vane's father.", min=4.4, sfx=[(2.0, "click", dict(g=0.15))]),
    B(s_village_flood, "Most people left. Some didn't believe the water would really come.", sfx=[(0.5, "surge", dict(dur=4, g=0.3))]),
    B(s_tobias_close, [("TOBIAS", "My grandmother was one of the ones who stayed.")], lead=0.5),
    B(s_tobias_close, [("TOBIAS", "It came.")], lead=0.6, min=3.0),
    B(s_june_close, [("JUNE", "Vane never told us that.")], lead=0.4),
    B(s_tobias_close, [("TOBIAS", "Vane was ten years old. I don't blame the boy. I blame the dam.")], lead=0.4),
    B(s_photo, [("TOBIAS", "Six nights ago, the spillway gates jammed open. My wife, Nell, runs the control house.")], lead=0.5, mus="tender"),
    B(s_photo, [("TOBIAS", "She went up in the storm to close them. She didn't come down.")], lead=0.4, cam=dict(z=(1.05, 1.15))),
    B(s_nell_storm, "That was the first night the fog came. And the first night the bell rang by itself.", mus="dread",
      sfx=[(0.3, "thunder", dict(g=0.3)), (3.3, "thunder", dict(g=0.25))], amb=dict(rain=0.7, wind=0.5, water=0.2, room=0.0, deep=0.0)),
    B(s_tobias_fear, [("TOBIAS", "I've climbed halfway up those stairs every day since. I never make it to the top.")], lead=0.4, amb=AMB_DAY, mus="tender"),
    B(s_tobias_fear, [("TOBIAS", "Because I'm scared of what's waiting up there.")], lead=0.5),
    # ---- THE CLIMB ----
    B(s_climb_a, "So you go. You, June, and Tobias. Four hundred steps.", chapter="The climb", mus="tension",
      sfx=[(0.3, "steps", dict(dur=6, rate=2.0, kind="metal", g=0.3))], hud=dict(water=2, flares=0, clock="7:10 AM")),
    B(s_climb_b, "The face of the dam is wet. Water seeps through the concrete, in long dark stripes.", cam=dict(z=(1.2, 1.3), c0=(600, 560))),
    B(s_gauge, [("JUNE", "Reservoir's at ninety-eight percent. Over a hundred, it doesn't spill anymore. It breaks.")], lead=0.4,
      sfx=[(0.3, "tick", dict(g=0.2)), (1.8, "knock", dict(g=0.25))]),
    B(s_gauge, [("TOBIAS", "How long until a hundred?"), ("JUNE", "At this rate? Two nights. Maybe three.")], lead=0.4),
    B(s_crack, "And there are cracks. Small ones. Getting bigger.", sfx=[(0.5, "growl", dict(dur=3, g=0.12, f0=40))]),
    B(s_climb_stop, "Halfway up, Tobias stops. Exactly where he always stops.", mus="tender", cam=dict(z=(1.4, 1.5), c0=(640, 400))),
    B(s_tobias_fear, [("TOBIAS", "I can't. I'm sorry. I can't.")], lead=0.5),
    B(s_climb_c, "You don't push him. You just keep climbing. After a minute, you hear his boots on the stairs behind you.",
      sfx=[(2.5, "steps", dict(dur=4, rate=1.8, kind="metal", g=0.3))]),
    B(s_climb_top, "Three hundred ninety-eight. Three hundred ninety-nine. Four hundred.", cam=dict(z=(1.2, 1.4), c0=(640, 200), c1=(640, 100))),
    # ---- THE LAKE ----
    B(s_res, "And from the top of the dam, you see the other side.", chapter="The lake", mus="mystery", amb=AMB_LAKE),
    B(s_res, "A black lake, still as glass. Twenty kilometres long.", cam=dict(z=(1.0, 1.1))),
    B(s_res, "And in the middle, sticking up out of the water... a church steeple.", cam=dict(z=(1.1, 2.4), c0=(640, 380))),
    B(s_res, "Old Hollow is still down there. Every street. Every house.", cam=dict(z=(2.4, 2.6), c0=(640, 380))),
    B(s_res, [("TOBIAS", "My grandmother's house is down there. Third street from the church.")], lead=0.5, cam=dict(z=(1.2, 1.0))),
    B(s_spill, "On the crest, the spillway gates are jammed wide open. Rusted. Bent. Water pouring through.",
      sfx=[(0.3, "surge", dict(dur=5, g=0.3))], amb=dict(water=0.8, wind=0.4, room=0.0, deep=0.0)),
    B(s_spill, "June leans over the rail and looks down into the water behind the gates. And sees why.", cam=dict(z=(1.0, 1.15))),
    B(s_gates_under, "Hands. Hundreds of them. Holding the gates open from underneath.", mus="dread", amb=dict(deep=0.8, water=0.1, wind=0.0, room=0.0),
      sfx=[(0.5, "bubbles", dict(dur=3, g=0.3)), (0.8, "eyes", dict(g=0.4))]),
    B(s_june_close, [("JUNE", "They're doing it on purpose. They want it open.")], lead=0.4, amb=AMB_LAKE),
    B(s_gates_under, "Lily's ones were lonely. These ones are angry.", plate=("PORT HOLLOW  /  RULE 4", "THEY WANT THE VALLEY BACK", "rule", 3.6), min=4.4),
    # ---- NELL ----
    B(s_ctrl_ext, "Then you hear it. From inside the control house. Barking.", chapter="Nell", mus="tension", amb=AMB_DAY,
      sfx=[(0.5, "bark", dict(g=0.35, seed=33)), (1.2, "bark", dict(g=0.3, seed=34))]),
    B(s_ctrl_door, "You open the door.", min=3.2, sfx=[(0.2, "click", dict(g=0.3))], amb=AMB_IN),
    B(s_ctrl_in, "Radar is sitting on the floor, wagging his tail. Next to a woman in a ferry coat.", mus="mystery"),
    B(s_ctrl_in, "Her lantern is lit. And around her, the light has a gold edge.", cam=dict(z=(1.1, 1.3), c0=(760, 480))),
    B(s_tobias_fear, [("TOBIAS", "...Nell?")], lead=0.8, min=3.2),
    B(s_nell_close, [("NELL", "Hello, Toby.")], lead=0.6, mus="tender", min=3.2),
    B(s_nell_close, [("NELL", "Don't come any closer, love. I'm cold. You won't like how cold.")], lead=0.4),
    B(s_th_nell, "June's thermal camera. Eleven degrees. The temperature of the bottom of the lake.", sfx=[(0.4, "heart", dict(dur=4, bpm=50, g=0.35))]),
    B(s_nell_close, [("NELL", "Your dog found me. He walked straight through the fog. They don't touch animals.")], lead=0.4),
    B(s_radar_knee, "Radar puts his head on her knee. The same way he did for Lily."),
    B(s_tobias_fear, [("TOBIAS", "Six nights. I walked halfway up every single day. And you were right here.")], lead=0.4),
    B(s_nell_close, [("NELL", "I know, love. I heard you on the stairs. Every day.")], lead=0.5),
    B(lambda c, t, d, K: s_nell_close(c, t, d, K, look=(-0.4, 0.0)), [("NELL", "And you're the one from the harbor. The one who came back up and closed the gate.")], lead=0.4),
    B(lambda c, t, d, K: s_nell_close(c, t, d, K, look=(-0.4, 0.0)), [("NELL", "They talk about you down there. All night long.")], lead=0.4),
    B(lambda c, t, d, K: s_nell_close(c, t, d, K, look=(-0.4, 0.1)), [("NELL", "You frighten them.")], lead=0.6, min=3.4, mus="dread"),
    B(s_ctrl_in, "You ask her why."),
    B(lambda c, t, d, K: s_nell_close(c, t, d, K, look=(-0.4, 0.1)), [("NELL", "Because you got out. Because you made them let go. Nobody has ever done that.")], lead=0.4),
    # ---- THE SIGNAL CABLE ----
    B(s_cable, "Nell shows you an old signal lever. A steel cable runs out through the wall.", chapter="The signal cable", mus="mystery"),
    B(s_cable_valley, "Down the face of the dam, across the valley, all the way to the church.", amb=AMB_DAY),
    B(s_nell_close, [("NELL", "When the dam was new, this lever rang the church bell for floods. Everybody forgot about it.")], lead=0.4, amb=AMB_IN),
    B(s_nell_close, [("NELL", "I didn't. Every midnight I ring it. Twelve times. It's the only thing that pushes the fog back.")], lead=0.4),
    B(s_tobias_close, [("TOBIAS", "Then come home. Come home, and we'll ring it together.")], lead=0.4),
    B(s_nell_close, [("NELL", "If I leave this room, Toby, the bell doesn't ring. And then the dam doesn't hold.")], lead=0.4),
    B(s_nell_close, [("NELL", "I can't close those gates. They're too strong. All I can do is hold them back. One night at a time.")], lead=0.4),
    B(s_june_close, [("JUNE", "Two nights. Maybe three. That's how long that dam has left.")], lead=0.4),
    B(s_nell_close, [("NELL", "Then we'd better think of something, hadn't we.")], lead=0.5),
    B(s_ctrl_in, "Like Lily. Holding on, for everyone, with both hands.", mus="tender"),
    # ---- MIDNIGHT ----
    B(s_dusk, "The sun goes down. Nobody leaves.", chapter="Midnight", mus="dread", hud=dict(water=2, flares=0, clock="9:40 PM")),
    B(s_res_fog, "At eleven, the fog doesn't come over the dam from somewhere else. It rises out of the lake. Right beside you.",
      amb=AMB_LAKE, hud=dict(water=2, flares=0, clock="11:00 PM"), sfx=[(0.4, "whoosh", dict(dur=4, g=0.3, lo=60, hi=300))]),
    B(s_res_fog, "It slides over the crest, past the control house, and pours down into the valley.", cam=dict(z=(1.0, 1.1))),
    B(s_ctrl_fog, "Faces at the window. Red eyes. Watching Nell. Watching you.", amb=AMB_IN, sfx=[(0.6, "eyes", dict(g=0.35)), (0.5, "heart", dict(dur=5, bpm=88, g=0.4))]),
    B(s_ctrl_fog, [("NELL_W", "Don't worry. They don't come in here. Not while I'm ringing.")], lead=0.4),
    B(s_ctrl_fog, "Tobias stands right beside her. As close as the cold will let him."),
    B(s_nell_lever_ready, "Eleven fifty-nine. Nell puts both hands on the signal lever.", hud=dict(water=2, flares=0, clock="11:59 PM"), mus="tension"),
    B(s_lever_n, "One.", min=2.6, hud=dict(water=2, flares=0, clock="12:00 AM"), sfx=[("v0", "knock", dict(g=0.3)), ("v0+0.6", "bell", dict(g=0.2, f=174.6))]),
    B(s_lever_n, "Two. Three.", min=3.2, sfx=[("v0", "knock", dict(g=0.3)), ("v0+0.6", "bell", dict(g=0.2, f=174.6)), ("v1", "knock", dict(g=0.3)), ("v1+0.6", "bell", dict(g=0.2, f=174.6))]),
    B(s_lever_n, "Four. Five. Six.", min=3.4, sfx=[("v0", "knock", dict(g=0.3)), ("v1", "knock", dict(g=0.3)), ("v2", "knock", dict(g=0.3)), ("v2+0.6", "bell", dict(g=0.2, f=174.6))]),
    B(s_down_valley, "Far below, the church bell answers the cable. And the fog in the valley pulls back.", amb=dict(wind=0.4, water=0.3, room=0.0, deep=0.0),
      sfx=[(0.8, "bell", dict(g=0.35, f=174.6)), (2.2, "bell", dict(g=0.35, f=174.6)), (3.6, "bell", dict(g=0.3, f=174.6))]),
    B(s_lever_n, "Ten. Eleven. Twelve.", min=4.0, amb=AMB_IN, sfx=[("v0", "knock", dict(g=0.3)), ("v0+0.6", "bell", dict(g=0.2, f=174.6)), ("v1", "knock", dict(g=0.3)),
      ("v1+0.6", "bell", dict(g=0.2, f=174.6)), ("v2", "knock", dict(g=0.3)), ("v2+0.6", "bell", dict(g=0.25, f=174.6))]),
    B(s_nell_lever_ready, "Silence.", min=3.4, mus="silence"),
    B(s_res_night, "And then, from the middle of the lake...", mus="dread", amb=AMB_LAKE, cam=dict(z=(1.2, 2.2), c0=(640, 380))),
    B(s_res_bell, "...a bell rings back.", min=4.0, cam=dict(z=(2.2, 2.4), c0=(640, 380)), sfx=[(0.6, "bell", dict(g=0.5, f=98)), (0.65, "sting", dict(g=0.2))]),
    B(lambda c, t, d, K: s_nell_close(c, t, d, K, look=(0.6, 0.0)), [("NELL_W", "Every night. I ring twelve. And it rings twelve back.")], lead=0.4, amb=AMB_IN,
      sfx=[(0.3, "bell", dict(g=0.25, f=98))]),
    B(s_under_bell, "Under the water, in a church that drowned thirty years ago...", amb=dict(deep=0.9, water=0.0, wind=0.0, room=0.0),
      sfx=[(0.5, "bell", dict(g=0.45, f=98)), (2.7, "bell", dict(g=0.4, f=98))]),
    B(s_under_bell, "...somebody is ringing the bell of Old Hollow.", sfx=[(0.8, "bell", dict(g=0.45, f=98))], cam=dict(z=(1.0, 1.2), c0=(640, 300))),
    B(s_res_eyes, "And all across the lake, a thousand red eyes open at once.", amb=AMB_LAKE, sfx=[(0.4, "eyes", dict(g=0.6)), (0.5, "braam", dict(g=0.5, dur=4))]),
    B(s_res_eyes, [("NELL_W", "That's new. That has never happened before.")], lead=0.5, fadeout=0.8),
    B(s_end, "Next time. Episode eleven. Old Hollow.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=98))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 2.0
    reservoir(c, t, "night", bell=1.0, eyes=1.0)
    for i in range(9):
        under_eyes(c, 90 + i * 140, 560 + (i % 2) * 30, 16, t, 1.0, 400 + i)
    vignette(c, 0.4)
    text(c, "A BELL", 640, 120, 80, WHITE, 1.0)
    text(c, "UNDER THE LAKE", 640, 210, 66, (0.6, 0.75, 1.0), 1.0)

def thumb2(c):
    t = 1.0
    s_nell_close(c, t, 4.0, None, look=(-0.3, 0.0))
    vignette(c, 0.45)
    text(c, "SHE NEVER", 1060, 300, 54, WHITE, 1.0)
    text(c, "CAME DOWN", 1060, 370, 54, GOLD, 1.0)

def thumb3(c):
    t = 2.6
    s_gates_under(c, t, 3.0, None)
    vignette(c, 0.4)
    text(c, "THEY WANT IT", 640, 330, 70, WHITE, 1.0)
    text(c, "OPEN", 640, 430, 96, RED, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 2, Episode 2 (Ep 10) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. Someone Rings The Bell From The Dam (35 chars)  ← recommended
2. The Dam | The Waterline Season 2
3. There's A Bell Under This Lake

Playlist: **The Waterline | Episode 10**

## Description
Radar's paw prints lead up four hundred steps to the top of the Port Hollow dam. Behind it: a black lake, and the steeple of Old Hollow, the village the dam drowned thirty years ago.

In the control house, Tobias finally finds out what happened to Nell. Every midnight she rings the church bell down the old signal cable. And every midnight, something under the lake rings back.

Should Nell leave the control house? Tell us in the comments.

Chapters
{ch}

Previously: Episode 9, The Fog Came Over The Dam. Next: Episode 11, Old Hollow.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, dam disaster animation, drowned village, survival story animated, stick figure animation, dark survival story, animated mystery, the waterline season 2

## Pinned comment
Port Hollow rule 4: they want the valley back. Who do you think is ringing the bell under the lake?

## Thumbnails (in this folder)
- thumb1: the black lake at night, ripples around the drowned steeple, red eyes across the water. Text "A BELL / UNDER THE LAKE". Recommended main.
- thumb2: Nell's face in her red headscarf with the gold rim. Text "SHE NEVER / CAME DOWN".
- thumb3: drowned hands holding the spillway gates open. Text "THEY WANT IT / OPEN".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
