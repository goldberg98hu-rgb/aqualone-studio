# THE WATERLINE - Season 5 premiere, Episode 21: "Dryden"
# New place: Dryden, a hill town 400 m up and 300 km from the sea, in a 200-day drought.
# New threat: a wet line on every wall, dead level across the hill. Below it is an invisible lake.
# DRYDEN RULE 1: BELOW THE LINE IS WATER. (Foreshadowed: the floating ball, the gauge, the slow spoon, Radar.)
from common import *
from core import B
from ep02 import hale, HALE_RIM
from ep05 import june, JUNE_RIM
from ep06 import lily, YELLOW
from ep07 import s_radio
from ep09 import s_june_close, SODIUM
from ep18 import s_hale_n
from ep19 import s_lily_close

EP = dict(num=21, file="WL21_Dryden", title="This Town Is Drowning In Water Nobody Can See", card="DRYDEN")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "HALE": ("bm_george", 0.92, "narrator", "HALE"),
          "HALE_R": ("bm_george", 0.92, "radio", "HALE (RADIO)"), "EDMUND_R": ("bm_daniel", 0.84, "radio", "EDMUND (RADIO)"),
          "ROSA": ("af_sarah", 0.9, "narrator", "ROSA"), "ROSA_P": ("af_sarah", 0.9, "radio", "ROSA (PHONE)"),
          "LILY": ("af_sky", 0.95, "child", "LILY")}

TEAL = (0.3, 0.88, 0.86)
TEAL_D = (0.03, 0.3, 0.34)
ROSA_RIM = (0.95, 0.58, 0.42)
STRAW = (0.86, 0.72, 0.4)
APRON = (0.52, 0.62, 0.5)
AMB_TOWN = dict(wind=0.6, water=0.0, room=0.0, deep=0.0)
AMB_IN = dict(room=0.7, wind=0.2, water=0.0, deep=0.0)
AMB_LINE = dict(wind=0.4, deep=0.5, water=0.0, room=0.0)
AMB_HARB = dict(water=0.5, wind=0.3, room=0.3, deep=0.0)

# ---------------- look: the invisible lake ----------------
def split(c, t, ly, k=1.0, x0=-300, x1=W + 300, y1=H + 300, seed=0):
    """Waterline split: below ly the invisible lake shows as a teal tint, caustics, drifting specks and a shimmering surface."""
    if k <= 0 or ly >= y1: return
    c.save(); c.rectangle(x0, ly, x1 - x0, y1 - ly); c.clip()
    g = cairo.LinearGradient(0, ly, 0, ly + 420)
    g.add_color_stop_rgba(0, *TEAL_D, 0.34 * k); g.add_color_stop_rgba(1, 0.01, 0.07, 0.11, 0.5 * k)
    c.set_source(g); c.paint()
    rng = random.Random(seed + 77)
    c.set_line_width(2)
    for i in range(30):
        x = rng.uniform(x0, x1); y = ly + 14 + rng.uniform(0, 380); ln = rng.uniform(30, 90)
        ph = t * rng.uniform(0.5, 1.2) + i
        c.set_source_rgba(*TEAL, 0.09 * k)
        c.move_to(x, y)
        for q in range(1, 7):
            c.line_to(x + ln * q / 6, y + 4 * math.sin(ph + q * 1.1))
        c.stroke()
    for i in range(26):
        x = rng.uniform(x0, x1) + 10 * math.sin(t * 0.4 + i); y = ly + 10 + (rng.uniform(0, 400) - t * 6) % 400
        c.set_source_rgba(0.7, 1, 1, 0.22 * k); c.arc(x, y, 1.5, 0, 2 * PI); c.fill()
    c.restore()
    c.set_source_rgba(*TEAL, 0.16 * k); c.set_line_width(9); _wavy(c, t, ly, x0, x1)
    c.set_source_rgba(0.75, 1, 1, 0.8 * k); c.set_line_width(2.2); _wavy(c, t, ly, x0, x1)

def _wavy(c, t, y, x0, x1):
    c.move_to(x0, y)
    for xx in range(int(x0), int(x1) + 20, 20):
        c.line_to(xx, y + 1.2 * math.sin(xx * 0.04 + t * 1.6))
    c.stroke()

def wet_mark(c, x, top, w, h, ly, a=1.0):
    """The dark wet stain at the line on a wall, with damp below it."""
    if ly > top + h: return
    c.save(); c.rectangle(x, top, w, h); c.clip()
    c.set_source_rgba(0.04, 0.07, 0.09, 0.2 * a); c.rectangle(x, ly, w, h + 400); c.fill()
    c.set_source_rgba(0.06, 0.1, 0.12, 0.8 * a); c.rectangle(x, ly - 2, w, 6); c.fill()
    c.restore()

def dsky(c, t, mood):
    if mood == "day":
        vgrad(c, [(0, (0.42, 0.55, 0.72)), (0.7, (0.83, 0.77, 0.62)), (1, (0.93, 0.83, 0.6))])
        glow(c, 1000, 110, 240, (1, 0.96, 0.8), 0.45)
    elif mood == "dusk":
        sky(c, t, "sunset", moon_xy=None)
    else:
        sky(c, t, "night", moon_xy=(190, 95))

def wallc(mood):
    return {"day": (0.74, 0.62, 0.45), "dusk": (0.46, 0.3, 0.3), "night": (0.17, 0.15, 0.21)}[mood]

def far_hills(c, y, mood, seed=0):
    col = {"day": (0.7, 0.58, 0.42), "dusk": (0.3, 0.16, 0.24), "night": (0.08, 0.07, 0.13)}[mood]
    c.set_source_rgb(*col); c.move_to(-20, H)
    for x in range(-20, W + 40, 40):
        c.line_to(x, y - 40 * math.sin(x * 0.006 + seed) - 25 * math.sin(x * 0.017 + seed * 2))
    c.line_to(W + 40, H); c.close_path(); c.fill()

def ball(c, x, y, r, t, a=1.0):
    if a <= 0: return
    c.set_source_rgba(0.85, 0.2, 0.16, a); c.arc(x, y, r, 0, 2 * PI); c.fill()
    c.set_source_rgba(1, 1, 1, 0.9 * a); c.set_line_width(r * 0.3)
    c.save(); c.translate(x, y); c.rotate(t * 0.8); c.scale(1, 0.35); c.arc(0, 0, r * 0.95, 0, PI); c.restore(); c.stroke()

def straw_hat(c, x, y, r, a=1.0, tilt=0.0):
    c.save(); c.translate(x, y); c.rotate(tilt)
    c.set_source_rgba(*STRAW, a)
    c.save(); c.scale(1, 0.24); c.arc(0, 0, r * 1.75, 0, 2 * PI); c.restore(); c.fill()
    c.arc(0, -r * 0.05, r * 0.85, PI, 2 * PI); c.fill()
    c.set_source_rgba(0.75, 0.3, 0.25, a); c.rectangle(-r * 0.85, -r * 0.3, r * 1.7, r * 0.22); c.fill()
    c.restore()

def rosa(c, x, gy, s, pose, face=1, t=0.0, hat=True):
    j = fig(c, x, gy, s * 0.93, pose, face, rim=ROSA_RIM, rimw=0.85)
    nx, ny = j["neck"]; px, py = j["hip"]
    c.set_source_rgb(*APRON)
    c.move_to(nx - s * 0.06, ny + s * 0.05); c.line_to(nx + s * 0.06, ny + s * 0.05); c.line_to(px + s * 0.11, py + s * 0.1); c.line_to(px - s * 0.11, py + s * 0.1)
    c.close_path(); c.fill()
    if hat:
        hx, hy = j["head"]; r = j["r"]
        straw_hat(c, hx, hy - r * 0.62, r)
    return j

def crawl(ph=0.0):
    s = math.sin(ph) * 0.25
    return P(lean=1.25, l1=(1.5 + s, 2.1), l2=(1.3 - s, 2.2), a1=(1.75 - s, 0.15), a2=(1.55 + s, 0.2))

# ---------------- the dry street (cold open) ----------------
GY = 600
FACADES = [(-30, 330, 300), (320, 300, 250), (640, 330, 330), (990, 320, 280)]
def dry_street(c, t, mood="dusk", ly=470, sk=0.8, eyes=0.0, eye_pts=(), ball_xy=None, ball_a=1.0, people=None):
    dsky(c, t, mood)
    far_hills(c, 420, mood, 1.0)
    wc = wallc(mood)
    for i, (x, w, h) in enumerate(FACADES):
        col = mixc(wc, (0, 0, 0), 0.08 * (i % 2))
        c.set_source_rgb(*col); c.rectangle(x, GY - h, w, h); c.fill()
        c.set_source_rgb(*mixc(col, (0, 0, 0), 0.3)); c.rectangle(x - 4, GY - h - 10, w + 8, 12); c.fill()
        for k in range(3):
            wx = x + 40 + k * (w - 110) / 2
            c.set_source_rgba(0.05, 0.05, 0.08, 0.9); c.rectangle(wx, GY - h + 40, 34, 56); c.fill()
        c.set_source_rgb(*mixc(col, (0, 0, 0), 0.45)); c.rectangle(x + w / 2 - 28, GY - 120, 56, 120); c.fill()
        c.set_source_rgba(0.05, 0.05, 0.08, 0.9); c.rectangle(x + 30, GY - 150, 60, 70); c.fill(); c.rectangle(x + w - 90, GY - 150, 60, 70); c.fill()
        if i == 2:
            c.set_source_rgb(*mixc(col, (0.2, 0.1, 0.05), 0.5)); c.rectangle(x + 60, GY - h + 112, w - 120, 36); c.fill()
            text(c, "GENERAL STORE", x + w / 2, GY - h + 138, 20, (0.95, 0.88, 0.7), 0.9, shadow=False, spacing=3)
        wet_mark(c, x, GY - h, w, h, ly)
    c.set_source_rgb(0.12, 0.1, 0.1); c.set_line_width(7); c.move_to(615, GY); c.line_to(615, 250); c.stroke()
    c.set_line_width(4); c.move_to(585, 270); c.line_to(645, 270); c.stroke()
    c.set_line_width(1.5); c.move_to(-20, 300); c.curve_to(300, 330, 450, 330, 600, 272); c.stroke(); c.move_to(630, 272); c.curve_to(800, 330, 1000, 330, W + 20, 300); c.stroke()
    road = {"day": (0.62, 0.5, 0.36), "dusk": (0.3, 0.2, 0.2), "night": (0.1, 0.09, 0.12)}[mood]
    c.set_source_rgb(*mixc(road, (1, 1, 1), 0.08)); c.rectangle(-300, GY, W + 600, 14); c.fill()
    c.set_source_rgb(*road); c.rectangle(-300, GY + 14, W + 600, H); c.fill()
    rng = random.Random(3)
    for i in range(14):
        x = rng.uniform(0, W); y = rng.uniform(GY + 30, H)
        c.set_source_rgba(0, 0, 0, 0.15); c.rectangle(x, y, rng.uniform(30, 90), 2); c.fill()
    if people: people(c)
    if eyes > 0:
        for i, (ex, ey) in enumerate(eye_pts):
            under_eyes(c, ex, ey, 13, t, eyes * clamp(eyes * 3 - i * 0.25), 40 + i, 0.5)
    if ball_xy: ball(c, ball_xy[0], ball_xy[1], 15, t, ball_a)
    split(c, t, ly, sk, y1=GY, seed=1)

COLD_EYES = [(250, 545), (360, 520), (900, 540), (1010, 512), (180, 500), (1120, 548)]
def s_c1(c, t, d, K):
    x = lerp(-30, 640, eout(seg(t, 0.0, 2.4) * 1.0))
    y = lerp(GY - 15, 470, ease(seg(t, 2.6, d)))
    dry_street(c, t, ly=470, ball_xy=(x, y))
def s_c2(c, t, d, K):
    dry_street(c, t, ly=470, eyes=0.35 * seg(t, 1.0, 3.0), eye_pts=COLD_EYES[4:], ball_xy=(640 + 6 * math.sin(t * 0.9), 470 + 3 * math.sin(t * 2.2)))
def s_c3(c, t, d, K):
    dry_street(c, t, ly=470, eyes=seg(t, 0.3, 2.0), eye_pts=COLD_EYES, ball_xy=(640 + 6 * math.sin(t * 0.9), 470 + 3 * math.sin(t * 2.2)))
def s_c4(c, t, d, K):
    k = ease(seg(t, 1.0, 2.6))
    bx = lerp(640, 470, k); by = lerp(470, 560, k)
    dry_street(c, t, ly=470, eyes=1.0, eye_pts=COLD_EYES, ball_xy=(bx, by), ball_a=1 - seg(t, 1.8, 2.8))
    ripples(c, 640, 470, t, 1.0, a=0.7, sy=0.18, max_r=120)

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 5  /  EPISODE 1", name=EP["card"])

# ---------------- June's workshop (harbor city) ----------------
def workshop(c, t, phone=0.0, june_pose=None, lily_on=False, hale_on=False):
    c.set_source_rgb(0.36, 0.3, 0.26); c.paint()
    c.save(); c.rectangle(760, 80, 440, 270); c.clip()
    sky(c, t, "day", moon_xy=None); water(c, t, 270, "day", seed=240)
    c.restore()
    c.set_source_rgb(0.24, 0.18, 0.14); c.set_line_width(14); c.rectangle(760, 80, 440, 270); c.stroke()
    c.set_line_width(6); c.move_to(980, 80); c.line_to(980, 350); c.stroke()
    glow(c, 980, 220, 520, (1, 0.92, 0.75), 0.2)
    for i in range(6):
        gx = 110 + i * 105; gy_ = 150 + (i % 2) * 95; r = 36 + (i % 3) * 6
        c.set_source_rgb(0.88, 0.85, 0.76); c.arc(gx, gy_, r, 0, 2 * PI); c.fill()
        c.set_source_rgb(0.2, 0.16, 0.12); c.set_line_width(4); c.arc(gx, gy_, r, 0, 2 * PI); c.stroke()
        a = PI * 0.8 + (0.5 + 0.4 * math.sin(t * 0.3 + i * 1.7)) * PI * 1.4
        c.set_source_rgb(0.75, 0.12, 0.1); c.set_line_width(3); c.move_to(gx, gy_); c.line_to(gx + math.cos(a) * r * 0.8, gy_ + math.sin(a) * r * 0.8); c.stroke()
    c.set_source_rgb(0.28, 0.2, 0.15); c.rectangle(60, 330, 600, 12); c.fill(); c.rectangle(60, 400, 600, 12); c.fill()
    for i in range(9):
        c.set_source_rgb(*[(0.5, 0.45, 0.35), (0.3, 0.4, 0.45), (0.6, 0.3, 0.2)][i % 3]); c.rectangle(80 + i * 62, 300, 40, 30); c.fill()
    c.set_source_rgb(0.32, 0.23, 0.17); c.rectangle(60, 480, 560, 18); c.fill(); c.rectangle(80, 498, 14, 142); c.fill(); c.rectangle(590, 498, 14, 142); c.fill()
    c.set_source_rgb(0.22, 0.19, 0.17); c.rectangle(-300, 640, W + 600, 400); c.fill()
    hero(c, 900, 640, 215, SIT, -1, t)
    dog(c, 770, 640, 72, -1, t, "sit")
    j = june(c, 520, 640, 225, june_pose or P(a1=(2.4, 0.5), a2=(0.2, 0.2)), 1, t, tablet=False)
    if phone > 0:
        hx, hy = j["hand1"]
        glow(c, hx, hy - 6, 60, (0.7, 0.9, 1.0), 0.6 * phone)
        c.set_source_rgba(0.75, 0.92, 1.0, phone); c.rectangle(hx - 6, hy - 18, 12, 20); c.fill()
    if lily_on: lily(c, 1090, 640, 140, P(a1=(1.4, 0.3), a2=(0.2, 0.2)), -1, t)
    if hale_on: hale(c, 300, 640, 205, SIT, 1, t)

def s_work(c, t, d, K): workshop(c, t)
def s_work_phone(c, t, d, K): workshop(c, t, phone=1.0)
def s_work_all(c, t, d, K): workshop(c, t, phone=0.0, june_pose=P(a1=(0.3, 0.2), a2=(-0.2, 0.2)), lily_on=True, hale_on=True)
def s_work_pack(c, t, d, K):
    workshop(c, t, june_pose=P(lean=0.4, a1=(1.2, 0.3), a2=(1.0, 0.4)), lily_on=True, hale_on=True)

def phone_photo(c, t, line=1.0):
    c.set_source_rgb(0.12, 0.1, 0.1); c.paint()
    glow(c, 640, 360, 500, (0.7, 0.85, 1.0), 0.15)
    c.set_source_rgb(0.03, 0.03, 0.04); c.rectangle(440, 30, 400, 660); c.fill()
    c.save(); c.rectangle(462, 70, 356, 580); c.clip()
    c.set_source_rgb(0.9, 0.84, 0.62); c.paint()
    rng = random.Random(5)
    for i in range(70):
        x = 470 + (i * 53) % 350; y = 80 + (i * 97) % 560
        c.set_source_rgba(0.75, 0.45, 0.4, 0.7); c.arc(x, y, 5, 0, 2 * PI); c.fill()
        c.set_source_rgba(0.45, 0.6, 0.4, 0.7); c.arc(x + 8, y + 5, 3, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.95, 0.95, 0.92); c.rectangle(520, 140, 110, 130); c.fill()
    c.set_source_rgb(0.7, 0.15, 0.12); c.rectangle(520, 140, 110, 26); c.fill()
    for r_ in range(4):
        for q in range(5): c.set_source_rgb(0.6, 0.6, 0.6); c.rectangle(526 + q * 21, 176 + r_ * 22, 14, 14); c.fill()
    c.set_source_rgb(0.25, 0.25, 0.28); c.rectangle(462, 500, 356, 150); c.fill()
    c.set_source_rgb(0.15, 0.15, 0.17); c.rectangle(500, 520, 70, 30); c.fill(); c.rectangle(700, 520, 70, 30); c.fill()
    c.set_source_rgba(0.08, 0.12, 0.14, 0.85 * line); c.rectangle(462, 380, 356, 7); c.fill()
    c.set_source_rgba(0.05, 0.1, 0.12, 0.25 * line); c.rectangle(462, 387, 356, 300); c.fill()
    c.restore()
    c.set_source_rgba(1, 1, 1, 0.08); c.rectangle(462, 70, 356, 580); c.fill()
    text(c, "MOM", 640, 58, 16, (0.8, 0.8, 0.85), 0.8, shadow=False, spacing=4)

def s_photo(c, t, d, K): phone_photo(c, t, line=seg(t, 0.6, 1.6))
def s_photo_full(c, t, d, K): phone_photo(c, t)

# ---------------- the drive ----------------
def car(c, x, gy, s, t):
    by = gy - 4 * s + 1.5 * math.sin(t * 9)
    c.set_source_rgb(0.12, 0.14, 0.2)
    c.move_to(x - 120 * s, by); c.line_to(x - 120 * s, by - 34 * s); c.line_to(x - 70 * s, by - 40 * s); c.line_to(x - 40 * s, by - 72 * s)
    c.line_to(x + 50 * s, by - 72 * s); c.line_to(x + 85 * s, by - 40 * s); c.line_to(x + 125 * s, by - 34 * s); c.line_to(x + 125 * s, by); c.close_path(); c.fill()
    c.set_source_rgba(0.6, 0.75, 0.85, 0.7)
    c.move_to(x - 30 * s, by - 66 * s); c.line_to(x + 5 * s, by - 66 * s); c.line_to(x + 5 * s, by - 42 * s); c.line_to(x - 55 * s, by - 42 * s); c.close_path(); c.fill()
    c.move_to(x + 15 * s, by - 66 * s); c.line_to(x + 45 * s, by - 66 * s); c.line_to(x + 72 * s, by - 42 * s); c.line_to(x + 15 * s, by - 42 * s); c.close_path(); c.fill()
    fig(c, x + 40 * s, by - 20 * s, 60 * s, SIT, 1, rim=JUNE_RIM, rimw=0.6, glasses=True)
    for wx in (x - 72 * s, x + 80 * s):
        c.set_source_rgb(0.04, 0.04, 0.05); c.arc(wx, by, 20 * s, 0, 2 * PI); c.fill()
        c.set_source_rgb(0.5, 0.5, 0.52); c.arc(wx, by, 8 * s, 0, 2 * PI); c.fill()
    dog(c, x - 18 * s, by - 48 * s, 34 * s, 1, t, "stand")
    glow(c, x - 160 * s, by - 10 * s, 70 * s, (0.8, 0.7, 0.5), 0.3)

def drive(c, t, d, sign=0.0):
    dsky(c, t, "day")
    off = t * 40
    far_hills(c, 400, "day", 0.3 + off * 0.0005)
    c.set_source_rgb(0.78, 0.64, 0.42); c.move_to(-20, H)
    for x in range(-20, W + 40, 30):
        c.line_to(x, 520 - 30 * math.sin((x + off * 2) * 0.008))
    c.line_to(W + 40, H); c.close_path(); c.fill()
    rng = random.Random(8)
    for i in range(18):
        x = (rng.uniform(0, W * 2) - off * 4) % (W + 200) - 100; y = 540 + rng.uniform(0, 20)
        c.set_source_rgba(0.55, 0.45, 0.28, 0.8); c.set_line_width(2)
        for k in range(4): c.move_to(x + k * 4, y); c.line_to(x + k * 6 - 6, y - 14); c.stroke()
    c.set_source_rgb(0.32, 0.3, 0.3); c.rectangle(-20, 575, W + 40, 50); c.fill()
    c.set_source_rgba(0.9, 0.85, 0.6, 0.8)
    for k in range(12):
        x = (k * 160 - off * 8) % (W + 160) - 80; c.rectangle(x, 598, 70, 4); c.fill()
    if sign > 0:
        sx = lerp(W + 150, 220, seg(t, 0.4, d))
        c.set_source_rgb(0.3, 0.25, 0.2); c.rectangle(sx - 4, 470, 8, 110); c.fill()
        c.set_source_rgb(0.15, 0.4, 0.25); c.rectangle(sx - 130, 410, 260, 80); c.fill()
        c.set_source_rgb(0.95, 0.95, 0.9); c.set_line_width(3); c.rectangle(sx - 124, 416, 248, 68); c.stroke()
        text(c, "DRYDEN  12", sx, 446, 26, WHITE, 1.0, shadow=False, spacing=2)
        text(c, "ELEV. 400 M", sx, 474, 18, (0.9, 0.9, 0.85), 1.0, shadow=False, spacing=3)
    car(c, 620, 600, 1.4, t)
    glow(c, 640, 620, 800, (1, 0.9, 0.6), 0.08)

def s_drive(c, t, d, K): drive(c, t, d)
def s_drive_sign(c, t, d, K): drive(c, t, d, sign=1.0)

# ---------------- Dryden on the hill (wide) ----------------
def slope_y(x): return 640 - 0.25 * x
SLOPE_H = [(-30, 130, 105), (95, 120, 120), (225, 125, 110), (355, 120, 125), (485, 130, 110), (620, 120, 120), (750, 125, 105), (880, 120, 115)]
def town_slope(c, t, mood="day", ly=470, sk=0.3, eyes=0.0, people=False, rosa_x=None, lamps=0.0):
    dsky(c, t, mood)
    far_hills(c, 380, mood, 2.0)
    wc = wallc(mood)
    for i, (x, w, h) in enumerate(SLOPE_H):
        base = slope_y(x + w / 2) + 8
        col = mixc(wc, (1, 1, 1) if mood == "day" else (0, 0, 0), 0.06 * (i % 3))
        top = base - h
        c.set_source_rgb(*col); c.rectangle(x, top, w, h + 60); c.fill()
        c.set_source_rgb(*mixc(col, (0.35, 0.12, 0.08), 0.45))
        c.move_to(x - 10, top); c.line_to(x + w / 2, top - 38); c.line_to(x + w + 10, top); c.close_path(); c.fill()
        for k in range(2):
            wx = x + 22 + k * (w - 62)
            lit = lamps > 0 and (i + k) % 2 == 0 and ly > top + 40
            c.set_source_rgba(1, 0.7, 0.35, 0.9 * lamps) if lit else c.set_source_rgba(0.05, 0.05, 0.08, 0.85)
            c.rectangle(wx, top + 20, 20, 26); c.fill()
        c.set_source_rgb(*mixc(col, (0, 0, 0), 0.45)); c.rectangle(x + w / 2 - 12, base - 50, 24, 50); c.fill()
        wet_mark(c, x, top, w, h + 60, ly)
    tx = 1100; tg = slope_y(tx)
    tc = {"day": (0.45, 0.4, 0.38), "dusk": (0.2, 0.12, 0.17), "night": (0.08, 0.07, 0.12)}[mood]
    c.set_source_rgb(*tc); c.set_line_width(6)
    for dx in (-40, 40): c.move_to(tx + dx, tg); c.line_to(tx + dx * 0.6, tg - 130); c.stroke()
    c.set_line_width(3); c.move_to(tx - 34, tg - 40); c.line_to(tx + 34, tg - 90); c.stroke(); c.move_to(tx + 34, tg - 40); c.line_to(tx - 34, tg - 90); c.stroke()
    c.rectangle(tx - 60, tg - 200, 120, 72); c.fill()
    c.move_to(tx - 66, tg - 200); c.line_to(tx, tg - 232); c.line_to(tx + 66, tg - 200); c.close_path(); c.fill()
    text(c, "DRYDEN", tx, tg - 156, 20, (0.85, 0.8, 0.7) if mood == "day" else (0.5, 0.45, 0.5), 0.8, shadow=False, spacing=3)
    gcol = {"day": (0.78, 0.64, 0.42), "dusk": (0.34, 0.2, 0.22), "night": (0.1, 0.09, 0.13)}[mood]
    c.set_source_rgb(*gcol); c.move_to(-20, slope_y(-20)); c.line_to(W + 20, slope_y(W + 20)); c.line_to(W + 20, H + 20); c.line_to(-20, H + 20); c.close_path(); c.fill()
    c.set_source_rgba(0, 0, 0, 0.18); c.set_line_width(3)
    for k in range(10):
        x0 = k * 140 - 40
        c.move_to(x0, slope_y(x0) + 40); c.line_to(x0 + 90, slope_y(x0 + 90) + 40); c.stroke()
    if people:
        for i, x in enumerate((1010, 1060, 1180, 1220)):
            fig(c, x, slope_y(x) + 6, 46, walk(t * 4 + i) if i % 2 else STAND, 1, rim=(0.8, 0.7, 0.6), rimw=0.5)
    if eyes > 0:
        rng = random.Random(9)
        for i in range(22):
            ex = rng.uniform(-10, 900); ey = rng.uniform(ly + 20, ly + 220)
            if ey > slope_y(ex) - 6: continue
            under_eyes(c, ex + 10 * math.sin(t * 0.3 + i), ey, 9, t, eyes * clamp(eyes * 2.5 - i * 0.06), 60 + i, 0.4)
    split(c, t, ly, sk, seed=2)

def s_town(c, t, d, K): town_slope(c, t, "day", 470, sk=0.15, people=True)
def s_town_split(c, t, d, K): town_slope(c, t, "day", 470, sk=lerp(0.15, 1.0, seg(t, 0.5, d - 0.5)), people=True)
def s_town_dusk(c, t, d, K): town_slope(c, t, "dusk", lerp(470, 400, ease(seg(t, 0.8, d))), sk=1.0, lamps=0.6)
def s_town_eyes(c, t, d, K): town_slope(c, t, "dusk", 400, sk=1.0, eyes=seg(t, 0.2, 2.5), lamps=0.6)

# ---------------- Rosa's kitchen ----------------
KLY = 470
def kitchen(c, t, ly=KLY, sk=0.8, people=True, rosa_pose=None):
    c.set_source_rgb(0.9, 0.84, 0.62); c.paint()
    for i in range(140):
        x = 20 + (i * 53) % 1260; y = 20 + (i * 97) % 600
        c.set_source_rgba(0.75, 0.45, 0.4, 0.55); c.arc(x, y, 6, 0, 2 * PI); c.fill()
        c.set_source_rgba(0.45, 0.6, 0.4, 0.55); c.arc(x + 9, y + 6, 3.5, 0, 2 * PI); c.fill()
    glow(c, 1050, 200, 500, (1, 0.95, 0.8), 0.25)
    c.set_source_rgb(0.98, 0.96, 0.9); c.rectangle(960, 120, 220, 190); c.fill()
    c.save(); c.rectangle(972, 132, 196, 166); c.clip(); dsky(c, t, "day"); c.restore()
    c.set_source_rgb(0.95, 0.95, 0.92); c.rectangle(160, 170, 120, 150); c.fill()
    c.set_source_rgb(0.7, 0.15, 0.12); c.rectangle(160, 170, 120, 28); c.fill()
    for r_ in range(4):
        for q in range(5): c.set_source_rgb(0.6, 0.6, 0.6); c.rectangle(167 + q * 23, 208 + r_ * 26, 15, 16); c.fill()
    c.set_source_rgb(0.4, 0.3, 0.2); c.rectangle(700, 180, 110, 130); c.fill()
    c.set_source_rgb(0.85, 0.85, 0.9); c.rectangle(712, 192, 86, 106); c.fill()
    fig(c, 755, 292, 80, STAND, 1, rim=JUNE_RIM, rimw=0.6)
    c.set_source_rgb(1, 0.82, 0.2); c.move_to(740, 213); c.line_to(744, 200); c.line_to(752, 208); c.line_to(758, 198); c.line_to(764, 208); c.line_to(770, 200); c.line_to(772, 213); c.close_path(); c.fill()
    c.set_source_rgb(0.3, 0.3, 0.33); c.rectangle(40, 470, 300, 170); c.fill()
    c.set_source_rgb(0.15, 0.15, 0.17); c.rectangle(60, 490, 260, 120); c.fill()
    for k in range(4): c.set_source_rgb(0.1, 0.1, 0.1); c.arc(90 + k * 70, 465, 14, PI, 2 * PI); c.fill()
    c.set_source_rgb(0.75, 0.75, 0.78); c.arc(150, 440, 22, PI, 2 * PI); c.fill(); c.rectangle(128, 440, 44, 22); c.fill()
    c.set_source_rgb(0.5, 0.42, 0.36); c.rectangle(-300, 640, W + 600, 400); c.fill()
    for k in range(12): c.set_source_rgba(0, 0, 0, 0.12); c.rectangle(k * 120, 640, 2, 200); c.fill()
    wet_mark(c, -10, 0, W + 20, 640, ly)
    if people:
        rosa(c, 420, 640, 215, rosa_pose or breathe(P(a1=(0.5, 1.2), a2=(-0.3, 1.0)), t), 1, t)
        june(c, 640, 640, 225, P(lean=0.1, a1=(0.4, 0.3), a2=(-0.2, 0.2)), -1, t, tablet=False)
        hero(c, 860, 640, 225, breathe(STAND, t), -1, t)
        dog(c, 1040, 640, 72, -1, t, "sit")
    split(c, t, ly, sk, y1=640, seed=3)

def s_kitchen(c, t, d, K): kitchen(c, t)
def s_kitchen_door(c, t, d, K): kitchen(c, t, sk=0.5)

def spoon_shot(c, t, d, drop=True):
    c.set_source_rgb(0.9, 0.84, 0.62); c.paint()
    for i in range(50):
        x = 20 + (i * 53) % 1260; y = 20 + (i * 97) % 300
        c.set_source_rgba(0.75, 0.45, 0.4, 0.55); c.arc(x, y, 10, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.5, 0.42, 0.36); c.rectangle(-300, 620, W + 600, 400); c.fill()
    ly = 300
    wet_mark(c, -10, 0, W + 20, 620, ly)
    c.set_source_rgb(*INK); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(60); c.move_to(400, -40); c.line_to(560, 160); c.stroke()
    c.set_source_rgba(*ROSA_RIM, 0.9); c.set_line_width(5); c.move_to(372, -40); c.line_to(530, 150); c.stroke()
    k = seg(t, 0.5, d - 0.3) if drop else 0.0
    sx = 600 + 60 * math.sin(k * 5) * (1 - k * 0.5); sy = lerp(190, 605, k if k < 0.1 else 0.1 + (k - 0.1) * 1.0)
    if k <= 0: sx, sy = 590, 190
    ang = 0.3 + k * 9
    c.save(); c.translate(sx, sy); c.rotate(ang)
    c.set_source_rgb(0.82, 0.84, 0.88); c.set_line_width(8); c.move_to(0, -55); c.line_to(0, 30); c.stroke()
    c.save(); c.translate(0, 45); c.scale(1, 1.4); c.arc(0, 0, 18, 0, 2 * PI); c.restore(); c.fill()
    c.restore()
    if k > 0.15:
        for q in range(6):
            yy = sy - 30 - ((t * 40 + q * 30) % 140)
            if yy > ly: c.set_source_rgba(0.8, 1, 1, 0.4); c.arc(sx + q * 3 - 8, yy, 3, 0, 2 * PI); c.fill()
    split(c, t, ly, 0.9, y1=620, seed=4)

def s_spoon(c, t, d, K): spoon_shot(c, t, d)
def s_spoon_floor(c, t, d, K): spoon_shot(c, t, 0.01)

def gauge_close(c, t, val, bg="kitchen", label=True, line_y=None):
    if bg == "kitchen":
        c.set_source_rgb(0.5, 0.42, 0.36); c.paint()
        for k in range(8): c.set_source_rgba(0, 0, 0, 0.12); c.rectangle(k * 170, 0, 3, H); c.fill()
    else:
        c.set_source_rgb(0.08, 0.07, 0.1); c.paint()
        glow(c, 300, 200, 500, SODIUM, 0.25); glow(c, 1050, 150, 400, SODIUM, 0.18)
    cx, cy, r = 640, 330, 230
    c.set_source_rgba(0, 0, 0, 0.35); c.arc(cx + 14, cy + 18, r + 14, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.2, 0.22, 0.24); c.arc(cx, cy, r + 16, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.92, 0.9, 0.84); c.arc(cx, cy, r, 0, 2 * PI); c.fill()
    a0, a1 = PI * 0.75, PI * 2.25
    c.set_source_rgba(*TEAL_D, 0.5); c.set_line_width(24); c.arc(cx, cy, r - 34, a0 + (a1 - a0) * 0.0, a1); c.stroke()
    c.set_source_rgb(0.12, 0.12, 0.14); c.set_line_width(4)
    for i in range(26):
        a = a0 + (a1 - a0) * i / 25; ln = 30 if i % 5 == 0 else 14
        c.move_to(cx + math.cos(a) * (r - 10), cy + math.sin(a) * (r - 10)); c.line_to(cx + math.cos(a) * (r - 10 - ln), cy + math.sin(a) * (r - 10 - ln)); c.stroke()
    for i in range(6):
        a = a0 + (a1 - a0) * i / 5
        text(c, str(i), cx + math.cos(a) * (r - 66), cy + math.sin(a) * (r - 66) + 12, 30, (0.12, 0.12, 0.14), 1.0, shadow=False)
    text(c, "DEPTH (M)", cx, cy - 70, 20, (0.2, 0.3, 0.32), 1.0, shadow=False, spacing=4)
    a = a0 + (a1 - a0) * clamp(val / 5.0) + 0.006 * math.sin(t * 13)
    c.set_source_rgb(0.75, 0.12, 0.1); c.set_line_width(9)
    c.move_to(cx - math.cos(a) * 30, cy - math.sin(a) * 30); c.line_to(cx + math.cos(a) * (r - 46), cy + math.sin(a) * (r - 46)); c.stroke()
    c.set_source_rgb(0.15, 0.15, 0.17); c.arc(cx, cy, 20, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.05, 0.08, 0.1); c.rectangle(cx - 90, cy + 70, 180, 56); c.fill()
    text(c, "%.1f M" % val, cx, cy + 112, 40, TEAL, 1.0, shadow=False)
    if label: text(c, "J. ROSS  /  HARBOR CITY WATER", cx, cy + r + 50, 16, (0.85, 0.82, 0.75), 0.7, shadow=False, spacing=3)
    if line_y is not None:
        split(c, t, line_y, 1.0, seed=5)

def s_gauge_zero(c, t, d, K): gauge_close(c, t, 0.0)
def s_gauge_up(c, t, d, K): gauge_close(c, t, lerp(0.0, 1.4, eout(seg(t, 0.3, 1.6))))
def s_gauge_hill(c, t, d, K): gauge_close(c, t, 0.0, bg="night", label=False)
def s_gauge_tick(c, t, d, K): gauge_close(c, t, lerp(0.0, 0.1, ease(seg(t, 0.8, 1.6))), bg="night", label=False, line_y=lerp(H + 10, 560, ease(seg(t, 1.0, d))))

def rosa_close(c, t, d, K, look=(0.4, 0.0), bg="kitchen", hat=True, fear=0.0):
    if bg == "kitchen":
        c.set_source_rgb(0.86, 0.8, 0.6); c.paint()
        for i in range(60):
            x = 20 + (i * 53) % 1260; y = 20 + (i * 97) % 700
            c.set_source_rgba(0.75, 0.45, 0.4, 0.3); c.arc(x, y, 9, 0, 2 * PI); c.fill()
        light = "gold"
    else:
        c.set_source_rgb(0.1, 0.09, 0.12); c.paint(); glow(c, 900, 500, 500, SODIUM, 0.3); light = "fire"
    face_close(c, t, x=640, look=look, light=light, rimcol=ROSA_RIM, blink_at=(1.7, 4.2), fear=fear)
    c.set_source_rgb(*APRON); c.move_to(560, 650); c.line_to(720, 650); c.line_to(760, H + 10); c.line_to(520, H + 10); c.close_path(); c.fill()
    if hat: straw_hat(c, 640, 292, 190)
    else:
        c.set_source_rgba(0.82, 0.8, 0.78, 0.9); c.set_line_width(30); c.arc(640, 420, 196, PI * 1.08, PI * 1.92); c.stroke()

def s_rosa(c, t, d, K): rosa_close(c, t, d, K)
def s_rosa_l(c, t, d, K): rosa_close(c, t, d, K, look=(-0.3, 0.1))
def s_rosa_win(c, t, d, K): rosa_close(c, t, d, K, look=(0.2, 0.3), bg="night", fear=0.3)
def s_rosa_night(c, t, d, K): rosa_close(c, t, d, K, look=(0.4, 0.0), bg="night", hat=False)

# ---------------- the steps (Radar won't go down) ----------------
def stair_top(x): return 360 + int(max(0, (1280 - x)) / 90) * 28
def steps(c, t, d, ly=520, mood="dusk", radar_x=None, radar_mode="walk", you_x=980, june_x=1080, sk=0.9, eyes=0.0):
    dsky(c, t, mood)
    far_hills(c, 330, mood, 3.0)
    wc = wallc(mood)
    for i, (x, w, h) in enumerate([(-20, 260, 360), (250, 240, 330), (500, 260, 300)]):
        top = 640 - h - i * 60
        c.set_source_rgb(*mixc(wc, (0, 0, 0), 0.15 + 0.05 * i)); c.rectangle(x, top, w, 900); c.fill()
        for k in range(2):
            c.set_source_rgba(0.05, 0.05, 0.08, 0.85); c.rectangle(x + 40 + k * 120, top + 40, 40, 56); c.fill()
        wet_mark(c, x, top, w, 900, ly)
    sc = {"day": (0.7, 0.6, 0.48), "dusk": (0.4, 0.28, 0.27), "night": (0.13, 0.12, 0.16)}[mood]
    for k in range(16):
        x1 = 1280 - k * 90; y = stair_top(x1 - 1)
        c.set_source_rgb(*mixc(sc, (1, 1, 1), 0.08)); c.rectangle(x1 - 90, y, 90, 6); c.fill()
        c.set_source_rgb(*sc); c.rectangle(x1 - 90, y + 6, 90, 900); c.fill()
    hero(c, you_x, stair_top(you_x), 200, walk(t * 4) if radar_mode == "walk" else breathe(STAND, t), -1, t)
    june(c, june_x, stair_top(june_x), 195, walk(t * 4 + 1) if radar_mode == "walk" else breathe(STAND, t), -1, t, tablet=False)
    if radar_x is not None:
        rx = radar_x if not callable(radar_x) else radar_x(t)
        dog(c, rx, stair_top(rx), 66, -1, t, radar_mode if radar_mode != "paw" else "stand")
        if radar_mode == "paw":
            c.set_source_rgb(*INK); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
            py = stair_top(rx) + lerp(-14, 6, 0.5 + 0.5 * math.sin(t * 2.4))
            c.move_to(rx - 18, stair_top(rx) - 22); c.line_to(rx - 34, py); c.stroke()
    if eyes > 0:
        for i, (ex, ey) in enumerate([(200, 600), (420, 650), (640, 610), (90, 690)]):
            under_eyes(c, ex, ey, 12, t, eyes, 70 + i, 0.5)
    split(c, t, ly, sk, seed=6)

def s_steps_walk(c, t, d, K):
    steps(c, t, d, radar_x=lerp(920, 790, seg(t, 0, d * 0.7)), you_x=lerp(1100, 1000, seg(t, 0, d)), june_x=lerp(1200, 1100, seg(t, 0, d)))
def s_steps_stop(c, t, d, K): steps(c, t, d, radar_x=790, radar_mode="paw", you_x=1000, june_x=1100)
def s_steps_growl(c, t, d, K): steps(c, t, d, radar_x=790, radar_mode="growl", you_x=1000, june_x=1100, eyes=0.25 * seg(t, 1.0, d))

def s_dog_growl(c, t, d, K):
    dsky(c, t, "dusk")
    dog_close(c, t, x=560, y=380, s=1.0, mode="growl", look=-1)
    split(c, t, 600, 1.0, seed=7)

# ---------------- the ladder ----------------
LADDER = ((420, 398), (850, 404))
def ladder_set(c, t, ly=430, ext=1.0, june_k=None, rosa_k=None, rosa_win=True, hat=None, eyes=1.0, you_pose=None, sheets=True, june_on_roof=True):
    sky(c, t, "night", moon_xy=(190, 95))
    glow(c, 200, 600, 500, (0.5, 0.2, 0.3), 0.2)
    far_hills(c, 360, "night", 4.0)
    # garden ground
    c.set_source_rgb(0.12, 0.11, 0.1); c.rectangle(-20, 690, W + 40, 60); c.fill()
    for i in range(30):
        x = 420 + i * 12; c.set_source_rgba(0.3, 0.28, 0.18, 0.8); c.set_line_width(2); c.move_to(x, 690); c.line_to(x + 3, 678 - (i % 3) * 4); c.stroke()
    # gnome
    c.set_source_rgb(0.75, 0.15, 0.12); c.move_to(560, 640); c.line_to(575, 600); c.line_to(590, 640); c.close_path(); c.fill()
    c.set_source_rgb(0.85, 0.75, 0.6); c.arc(575, 648, 12, 0, 2 * PI); c.fill(); c.set_source_rgb(0.2, 0.3, 0.5); c.rectangle(562, 656, 26, 34); c.fill()
    # washing line with sheets swaying like in water
    c.set_source_rgb(0.25, 0.22, 0.2); c.set_line_width(5); c.move_to(470, 690); c.line_to(470, 520); c.stroke(); c.move_to(740, 690); c.line_to(740, 520); c.stroke()
    c.set_line_width(1.5); c.move_to(470, 524); c.line_to(740, 524); c.stroke()
    if sheets:
        for k, sx in enumerate((500, 610)):
            sw = 18 * math.sin(t * 0.7 + k)
            c.set_source_rgba(0.85, 0.85, 0.8, 0.85)
            c.move_to(sx, 524); c.line_to(sx + 90, 524); c.curve_to(sx + 95 + sw, 560, sx + 90 + sw * 1.5, 600, sx + 85 + sw * 2, 630)
            c.line_to(sx + 5 + sw * 2, 630); c.curve_to(sx + sw * 1.5, 600, sx + sw, 560, sx, 524); c.close_path(); c.fill()
    # garage (left)
    gc = (0.14, 0.13, 0.17)
    c.set_source_rgb(*gc); c.rectangle(40, 400, 390, 300); c.fill()
    c.set_source_rgb(0.2, 0.19, 0.23); c.rectangle(30, 392, 410, 10); c.fill()
    c.set_source_rgb(0.1, 0.1, 0.12); c.rectangle(110, 520, 240, 170); c.fill()
    # Rosa's house (right)
    hc = (0.2, 0.17, 0.22)
    c.set_source_rgb(*hc); c.rectangle(760, 330, 460, 400); c.fill()
    c.set_source_rgb(0.26, 0.15, 0.16); c.move_to(740, 330); c.line_to(990, 230); c.line_to(1240, 330); c.close_path(); c.fill()
    c.set_source_rgb(0.04, 0.04, 0.06); c.rectangle(1020, 360, 100, 80); c.fill(); c.rectangle(900, 560, 110, 90); c.fill(); c.rectangle(1080, 540, 70, 150); c.fill()
    glow(c, 900, 370, 120, (1, 0.8, 0.5), 0.5)
    c.set_source_rgb(1, 0.82, 0.55); c.rectangle(845, 330, 115, 76); c.fill()
    if rosa_win:
        rosa(c, 905, 470, 140, P(a1=(1.5, 0.3), a2=(0.3, 0.3)), -1, t)
        c.set_source_rgb(*hc); c.rectangle(840, 406, 125, 70); c.fill()
    c.set_source_rgb(0.3, 0.27, 0.3); c.rectangle(836, 404, 132, 8); c.fill()
    wet_mark(c, 40, 400, 390, 300, ly); wet_mark(c, 760, 330, 460, 400, ly)
    # eyes circling in the garden
    if eyes > 0:
        for i in range(9):
            a = t * 0.35 + i * 2 * PI / 9
            ex = 600 + 170 * math.cos(a); ey = 565 + 70 * math.sin(a) + 8 * math.sin(t + i)
            under_eyes(c, ex, ey, 13, t, eyes, 80 + i, 0.6)
    # ladder
    (lx0, ly0), (lx1, ly1) = LADDER
    ex_ = lerp(lx0 - 300, lx1, ext); ey_ = lerp(ly0, ly1, ext)
    sx_ = ex_ - (lx1 - lx0) - 40
    c.set_source_rgb(0.55, 0.42, 0.28); c.set_line_width(5)
    c.move_to(max(sx_, 60), ly0 - 2); c.line_to(ex_, ey_ - 2); c.stroke(); c.move_to(max(sx_, 60), ly0 + 6); c.line_to(ex_, ey_ + 6); c.stroke()
    c.set_line_width(3)
    xx = max(sx_, 60)
    while xx < ex_:
        yy = lerp(ly0, ly1, clamp((xx - lx0) / (lx1 - lx0))); c.move_to(xx, yy - 2); c.line_to(xx, yy + 6); c.stroke(); xx += 26
    def on_ladder(k): return lerp(lx0, lx1, k), lerp(ly0, ly1, k) - 4
    hero(c, 360, 398, 170, you_pose or P(lean=0.5, l1=(1.2, 2.0), l2=(0.9, 1.8), a1=(1.6, 0.3), a2=(1.4, 0.4)), 1, t)
    dog(c, 140, 398, 60, 1, t, "growl" if eyes > 0.5 else "stand")
    if june_k is not None:
        x, y = on_ladder(june_k)
        fig(c, x, y, 150, crawl(t * 2.2), 1 if june_k < 0.999 and rosa_k is None else -1, rim=JUNE_RIM, rimw=0.8, glasses=True)
    elif june_on_roof:
        june(c, 250, 398, 170, P(a1=(1.3, 0.3), a2=(0.3, 0.2)), 1, t, tablet=False)
    if rosa_k is not None:
        x, y = on_ladder(rosa_k)
        j = fig(c, x, y, 140, crawl(t * 2.0 + 1), -1, rim=ROSA_RIM, rimw=0.8)
        if hat is None:
            hx, hy = j["head"]; straw_hat(c, hx, hy - j["r"] * 0.6, j["r"])
    if hat is not None:
        straw_hat(c, hat[0], hat[1], 15, tilt=hat[2] if len(hat) > 2 else 0.0, a=hat[3] if len(hat) > 3 else 1.0)
    split(c, t, ly, 1.0, y1=690, seed=8)

def s_win(c, t, d, K): ladder_set(c, t, ext=0.0, eyes=seg(t, 0.0, 1.5), june_on_roof=False, you_pose=STAND)
def s_win_eyes(c, t, d, K): ladder_set(c, t, ext=0.0, eyes=1.0, june_on_roof=False, you_pose=STAND)
def s_ladder_push(c, t, d, K): ladder_set(c, t, ext=ease(seg(t, 0.4, d - 0.6)))
def s_ladder(c, t, d, K): ladder_set(c, t, ext=1.0)
def s_ladder_june(c, t, d, K): ladder_set(c, t, june_k=lerp(0.05, 0.55, seg(t, 0.2, d)), june_on_roof=False)
def s_ladder_june2(c, t, d, K): ladder_set(c, t, june_k=lerp(0.55, 0.92, seg(t, 0.0, d)), june_on_roof=False)
def s_ladder_june_end(c, t, d, K): ladder_set(c, t, june_k=0.92, june_on_roof=False)
def s_ladder_back(c, t, d, K): ladder_set(c, t, june_k=lerp(0.85, 0.5, seg(t, 0.2, d)), rosa_k=lerp(0.98, 0.62, seg(t, 0.2, d)), rosa_win=False, june_on_roof=False)
def s_ladder_hat(c, t, d, K):
    k = seg(t, 0.3, d)
    hx = lerp(650, 610, k); hy = lerp(380, 430, eout(k)) + 3 * math.sin(t * 2)
    ladder_set(c, t, june_k=0.42, rosa_k=0.55, rosa_win=False, june_on_roof=False, hat=(hx, hy, 0.4 * math.sin(t * 3)))
def s_ladder_home(c, t, d, K):
    ladder_set(c, t, june_k=None, rosa_k=None, rosa_win=False, june_on_roof=False, eyes=0.6,
               you_pose=P(lean=0.1, a1=(1.2, 0.3), a2=(0.9, 0.4)))
    rosa(c, 240, 398, 140, SIT, 1, t, hat=False)
    june(c, 300, 398, 160, KNEEL, -1, t, tablet=False)

def hat_close(c, t, d, sink=0.0, eyes=0.0):
    sky(c, t, "night", moon_xy=(190, 95))
    ly = 330
    c.set_source_rgb(0.12, 0.11, 0.1); c.rectangle(-20, 650, W + 40, 100); c.fill()
    for i in range(80):
        x = i * 17; c.set_source_rgba(0.3, 0.28, 0.18, 0.8); c.set_line_width(2); c.move_to(x, 650); c.line_to(x + 4, 630 - (i % 4) * 5); c.stroke()
    c.set_source_rgb(0.25, 0.22, 0.2); c.set_line_width(8); c.move_to(1120, 650); c.line_to(1120, 260); c.stroke()
    hx = 640 + 10 * math.sin(t * 0.7); hy = ly - 4 + 4 * math.sin(t * 2.0) + sink * 220
    if eyes > 0:
        for i, (dx, dy) in enumerate([(-60, 150), (50, 190), (-140, 230), (150, 160)]):
            yy = lerp(ly + dy + 160, ly + dy * 0.45, eyes)
            under_eyes(c, hx + dx, yy, 18, t, clamp(eyes * 1.5), 90 + i, 0.7)
    straw_hat(c, hx, hy, 60, a=1 - seg(sink, 0.5, 1.0), tilt=0.1 * math.sin(t * 1.3))
    split(c, t, ly, 1.0, y1=650, seed=9)

def s_hat_float(c, t, d, K): hat_close(c, t, d)
def s_hat_sink(c, t, d, K):
    hat_close(c, t, d, sink=ease(seg(t, 1.4, d - 0.4)), eyes=seg(t, 0.1, 1.4))
    ripples(c, 640, 330, t, 1.5, a=0.7, sy=0.18, max_r=140)

# ---------------- rooftops ----------------
def roofs_run(c, t, d, k=0.0, ly=470):
    dsky(c, t, "dusk")
    far_hills(c, 330, "dusk", 5.0)
    tops = [(860, 1300, 300), (560, 860, 350), (280, 560, 400), (0, 280, 430)]
    for i, (x0, x1, y) in enumerate(tops):
        col = mixc(wallc("dusk"), (0, 0, 0), 0.25 + 0.06 * i)
        c.set_source_rgb(*col); c.rectangle(x0, y, x1 - x0 + 2, 900); c.fill()
        c.set_source_rgb(*mixc(col, (0, 0, 0), 0.3)); c.rectangle(x0, y - 6, x1 - x0 + 2, 8); c.fill()
        for q in range(3):
            c.set_source_rgba(0.05, 0.05, 0.08, 0.85); c.rectangle(x0 + 40 + q * 90, y + 50, 36, 50); c.fill()
        wet_mark(c, x0, y, x1 - x0, 900, ly)
    for (lx, ly_, r) in ((400, 600, 12), (700, 640, 14), (150, 650, 12), (1000, 620, 13)):
        under_eyes(c, lx + 10 * math.sin(t + lx), ly_, r, t, 0.9, lx, 0.5)
    def roof_at(x):
        for (x0, x1, y) in tops:
            if x0 <= x < x1: return y - 2
        return 430
    x = lerp(1180, 160, k)
    hero(c, x, roof_at(x), 190, run(t * 9), -1, t)
    dx = x + 130
    dog(c, dx, roof_at(dx), 60, -1, t, "run")
    split(c, t, ly, 1.0, seed=10)

def s_roofs(c, t, d, K): roofs_run(c, t, d, seg(t, 0.0, d))
def s_roofs2(c, t, d, K): roofs_run(c, t, d, 0.55 + 0.35 * seg(t, 0, d))

# ---------------- the hill ----------------
HILL_TOP = 560
def hill(c, t, d, people=True, close=True, scrap=False):
    sky(c, t, "night", moon_xy=(190, 95))
    far_hills(c, 470, "night", 6.0)
    c.set_source_rgb(0.14, 0.12, 0.13); c.move_to(-20, H + 20); c.line_to(-20, 600); c.curve_to(300, HILL_TOP - 10, 900, HILL_TOP - 10, W + 20, 600); c.line_to(W + 20, H + 20); c.close_path(); c.fill()
    tx = 980; c.set_source_rgb(0.08, 0.07, 0.1); c.set_line_width(7)
    for dx in (-45, 45): c.move_to(tx + dx, HILL_TOP); c.line_to(tx + dx * 0.6, 330); c.stroke()
    c.rectangle(tx - 65, 250, 130, 85); c.fill(); c.move_to(tx - 70, 250); c.line_to(tx, 212); c.line_to(tx + 70, 250); c.close_path(); c.fill()
    rng = random.Random(12)
    for i in range(46):
        x = rng.uniform(20, 1260); s = rng.uniform(40, 62); y = HILL_TOP + rng.uniform(-6, 14)
        if close and 260 < x < 760 and y > HILL_TOP: continue
        glow(c, x + s * 0.3, y - s * 0.4, 34, SODIUM, 0.35)
        fig(c, x, y, s, SIT if i % 3 else STAND, 1 if i % 2 else -1, rim=(0.75, 0.6, 0.45), rimw=0.5)
        c.set_source_rgba(1, 0.8, 0.45, 0.9); c.arc(x + s * 0.3, y - s * 0.35, 3, 0, 2 * PI); c.fill()
    if close:
        glow(c, 520, 600, 220, SODIUM, 0.35)
        c.set_source_rgb(1, 0.8, 0.45); c.rectangle(512, 610, 16, 24); c.fill()
        rosa(c, 380, 660, 175, SIT, 1, t, hat=False)
        june(c, 470, 660, 185, P(lean=-0.05 + (0.25 if scrap else 0.0), l1=(1.5, 1.4), l2=(1.4, 1.6), a1=(0.5, 0.4), a2=(0.2, 0.3)), -1 if scrap else 1, t, tablet=False)
        dog(c, 560, 660, 66, 1, t, "sit")
        hero(c, 690, 660, 190, SIT, -1, t)
        if scrap:
            c.set_source_rgb(0.86, 0.82, 0.7); c.rectangle(405, 560, 46, 34); c.fill()

def s_hill(c, t, d, K): hill(c, t, d)
def s_hill_scrap(c, t, d, K): hill(c, t, d, scrap=True)

def hill_view(c, t, d, moon=1.0, eyes=1.0):
    sky(c, t, "night", moon_xy=(190, 95))
    ly = 390
    rng = random.Random(14)
    for i in range(24):
        x = (i % 8) * 170 - 40 + (i // 8) * 60; y = 470 + (i // 8) * 80
        c.set_source_rgb(0.1, 0.09, 0.13); c.rectangle(x, y, 120, 400); c.fill()
        c.set_source_rgb(0.12, 0.08, 0.1); c.move_to(x - 8, y); c.line_to(x + 60, y - 34); c.line_to(x + 128, y); c.close_path(); c.fill()
        c.set_source_rgba(0.03, 0.03, 0.05, 0.9); c.rectangle(x + 20, y + 22, 18, 22); c.fill(); c.rectangle(x + 80, y + 22, 18, 22); c.fill()
    if eyes > 0:
        for i in range(30):
            ex = rng.uniform(0, W); ey = rng.uniform(ly + 60, 700)
            under_eyes(c, ex + 14 * math.sin(t * 0.25 + i), ey, 8, t, eyes * clamp(eyes * 2 - i * 0.03), 100 + i, 0.3)
    split(c, t, ly, 0.8, seed=11)
    if moon > 0:
        c.save(); c.rectangle(0, ly - 3, W, 10); c.clip()
        for i in range(30):
            x = (i * 47 + t * 20) % W
            c.set_source_rgba(0.9, 0.95, 1.0, 0.6 * moon * (0.5 + 0.5 * math.sin(t * 2 + i))); c.rectangle(x, ly - 1, 30, 2.5); c.fill()
        c.restore()
        glow(c, 190, ly, 300, (0.8, 0.9, 1.0), 0.12 * moon)

def s_hill_view(c, t, d, K): hill_view(c, t, d, moon=seg(t, 0.8, 2.2), eyes=0.3)
def s_hill_view_eyes(c, t, d, K): hill_view(c, t, d, moon=1.0, eyes=seg(t, 0.2, 2.0))

def scrapbook(c, t, d):
    c.set_source_rgb(0.16, 0.12, 0.1); c.paint()
    glow(c, 640, 360, 600, SODIUM, 0.2)
    c.save(); c.translate(640, 380); c.rotate(-0.02)
    c.set_source_rgb(0.86, 0.82, 0.7); c.rectangle(-560, -320, 1120, 640); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(-3, -320, 6, 640); c.fill()
    clips = [(-520, -280, 460, 170, "SPIRE LIGHTS UP FOR WHOLE CITY"), (-500, -70, 420, 160, "41 LIGHTS ON THE COAST"),
             (60, -290, 440, 250, "LOCAL GIRL, ENGINEER"), (80, 0, 420, 170, "NAMES NIGHT")]
    for i, (x, y, w, h, head) in enumerate(clips):
        a = fade(t, 0.3 + i * 0.6, 999, 0.3, 0.1)
        c.set_source_rgba(0.95, 0.93, 0.86, a); c.rectangle(x, y, w, h); c.fill()
        text(c, head, x + w / 2, y + 36, 20, (0.15, 0.12, 0.1), a, shadow=False)
        c.set_source_rgba(0.4, 0.38, 0.35, 0.5 * a)
        for q in range(4): c.rectangle(x + 20, y + 60 + q * 22, w - 40 - (q * 37) % 90, 7); c.fill()
        if i == 2:
            c.set_source_rgba(0.3, 0.32, 0.36, a); c.rectangle(x + 150, y + 140, 140, 100); c.fill()
            fig(c, x + 220, y + 236, 90, STAND, 1, rim=JUNE_RIM, rimw=0.7, glasses=True, alpha=a)
    c.restore()

def s_scrap(c, t, d, K): scrapbook(c, t, d)

BP = (0.06, 0.16, 0.32)
def plans(c, t, d, lake=1.0):
    c.set_source_rgb(*BP); c.paint()
    c.set_source_rgba(1, 1, 1, 0.06); c.set_line_width(1)
    for k in range(0, W, 40): c.move_to(k, 0); c.line_to(k, H); c.stroke()
    for k in range(0, H, 40): c.move_to(0, k); c.line_to(W, k); c.stroke()
    c.set_source_rgba(0.85, 0.9, 1, 0.5); c.set_line_width(1.5)
    for r_ in range(6):
        c.save(); c.translate(640, 400); c.scale(1.6, 1); c.arc(0, 0, 80 + r_ * 45, 0, 2 * PI); c.restore(); c.stroke()
    c.set_source_rgba(0.9, 0.92, 1, 0.8)
    for i in range(7):
        for j in range(4):
            c.rectangle(440 + i * 56, 330 + j * 40, 34, 22); c.stroke()
    a = seg(t, 0.4, 1.6) * lake
    c.set_source_rgba(0.3, 0.75, 0.95, 0.35 * a)
    c.save(); c.translate(640, 400); c.scale(1.6, 1); c.arc(0, 0, 250, 0, 2 * PI); c.restore(); c.fill()
    c.set_source_rgba(0.4, 0.85, 1.0, 0.8 * a); c.set_line_width(3)
    c.save(); c.translate(640, 400); c.scale(1.6, 1); c.arc(0, 0, 250, 0, 2 * PI); c.restore(); c.stroke()
    text(c, "DRYDEN VALLEY SCHEME", 640, 70, 40, (0.92, 0.95, 1), 1.0, shadow=False, spacing=4)
    text(c, "VANE & SON  /  RESERVOIR No. 4", 640, 110, 20, (0.8, 0.85, 0.95), 0.9, shadow=False, spacing=4)
    text(c, "TOP WATER LEVEL  412.0 M", 640, 690, 28, (0.6, 0.95, 1.0), a, shadow=False, spacing=4)
    c.save(); c.translate(1050, 200); c.rotate(-0.2)
    c.set_source_rgba(0.85, 0.15, 0.12, 0.85); c.set_line_width(4); c.rectangle(-110, -30, 220, 56); c.stroke()
    text(c, "CANCELLED", 0, 10, 30, (0.85, 0.15, 0.12), 0.85, shadow=False, spacing=3)
    c.restore()

def s_plans(c, t, d, K): plans(c, t, d)

def grass(c, t, d, rise=0.0, eyes=0.0, paw=0.0):
    c.set_source_rgb(0.05, 0.05, 0.08); c.paint()
    glow(c, 300, 300, 600, SODIUM, 0.22); glow(c, 1000, 250, 500, SODIUM, 0.16)
    c.set_source_rgb(0.13, 0.11, 0.1); c.rectangle(-20, 600, W + 40, 200); c.fill()
    for i in range(150):
        x = i * 8.7; c.set_source_rgba(0.34, 0.29, 0.18, 0.9); c.set_line_width(2)
        c.move_to(x, 602); c.line_to(x + 3 * math.sin(i), 584 - (i % 5) * 5); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, x in enumerate((110, 300, 900, 1120)):
        for dx in (-26, 26):
            lx = x + dx
            c.set_source_rgba(0.85, 0.62, 0.4, 0.8); c.set_line_width(15); c.move_to(lx - 3, -20); c.line_to(lx - 3 + dx * 0.15, 590); c.stroke()
            c.set_source_rgb(*INK); c.set_line_width(12); c.move_to(lx, -20); c.line_to(lx + dx * 0.15, 590); c.stroke()
            c.save(); c.translate(lx + dx * 0.15 + (14 if i % 2 else -14), 596); c.scale(1.6, 0.6); c.arc(0, 0, 16, 0, 2 * PI); c.restore(); c.fill()
    dog(c, 640, 600, 170, -1, t, "growl" if eyes > 0.3 else "stand")
    if paw > 0:
        c.set_source_rgb(*INK); c.set_line_width(11); c.move_to(600, 545); c.line_to(586, lerp(600, 560, paw)); c.stroke()
    ly = lerp(612, 565, rise)
    if eyes > 0:
        for i, ex in enumerate((220, 470, 790, 1010, 380, 1200)):
            under_eyes(c, ex, ly + 22 + (i % 2) * 8, 11, t, eyes * clamp(eyes * 3 - i * 0.3), 120 + i, 0.4)
    if rise > 0: split(c, t, ly, clamp(rise * 3), y1=600, seed=12)

def s_grass(c, t, d, K): grass(c, t, d, rise=seg(t, 0.0, 1.5), paw=seg(t, 0.6, 1.4), eyes=seg(t, 2.0, 3.4))

def s_end(c, t, d, K):
    end_card(c, t, d, "WOULD YOU HAVE CROSSED THE LADDER?", "NEXT: EPISODE 22", "TOP WATER LEVEL")

def s_radio_hill(c, t, d, K): s_radio(c, t, d, K)

# ---------------- beats ----------------
H_DAY = dict(depth="0.0 M", clock="1:20 PM")
BEATS = [
    # ---- COLD OPEN ----
    B(s_c1, "There is no water in Dryden. It hasn't rained here in two hundred days.", fadein=0.6, mus="mystery", amb=AMB_LINE,
      chapter="Dryden", hud=dict(depth="1.2 M", clock="7:52 PM"), cam=dict(z=(1.0, 1.06), c0=(640, 400))),
    B(s_c2, "So a ball that rolls into the street shouldn't float. And it shouldn't stop, in the empty air, on a line.", cam=dict(z=(1.06, 1.12), c0=(640, 440)),
      sfx=[(0.4, "bubbles", dict(dur=2.0, g=0.25))]),
    B(s_c3, "Every wall in town has that line. And below it, in the dry street, something opens its eyes.", mus="dread",
      sfx=[(0.5, "eyes", dict(g=0.5))], cam=dict(z=(1.0, 1.04))),
    B(s_c4, "Six hundred people live in Dryden. Not one of them can see the water.", min=4.2, sfx=[(1.0, "plop", dict(g=0.5)), (1.2, "bubbles", dict(dur=1.5, g=0.3))]),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=123.5))]),
    # ---- HOME ----
    B(s_work, "Six months after Names Night, the harbor city is dry. You're thirty-seven degrees. The worst thing in your week is June's coffee.",
      chapter="Home", mus="tender", amb=AMB_HARB, hud=dict(clock="8:10 AM")),
    B(s_work_phone, "On Tuesday, her phone rings. She looks at the name for a long time before she answers.", sfx=[(0.3, "click", dict(g=0.2))]),
    B(s_june_close, [("JUNE", "...Mom?")], lead=0.6, min=2.8),
    B(s_photo, "It's a photo. A kitchen wall. Flowered wallpaper. And across it, perfectly straight, a dark, wet line."),
    B(s_photo_full, [("ROSA_P", "It's on every wall in the house, June. It's higher every morning. And there's no water. Not a drop.")], lead=0.4,
      sfx=[(0.1, "static", dict(dur=3, g=0.05))]),
    B(s_photo_full, [("ROSA_P", "You're the only person I know who knows about water.")], lead=0.3),
    B(s_work, "June grew up in Dryden. Three hundred kilometres from the sea. The driest town in the country.",
      cam=dict(z=(1.0, 1.1), c0=(520, 400))),
    B(s_june_close, [("JUNE", "There's never been a flood in Dryden. There's never been enough water in Dryden to fill a bath.")], lead=0.4),
    B(s_hale_n, [("HALE", "Water doesn't draw lines on walls by itself, love. Something's holding it there.")], lead=0.4),
    B(s_lily_close, [("LILY", "Is your mum nice?")], lead=0.5, min=2.6),
    B(s_june_close, [("JUNE", "...She's very Dryden.")], lead=0.6, min=2.8),
    B(s_work_pack, "June never talks about her mother. Not once, in two years. She's already packing the gauges."),
    # ---- DRYDEN ----
    B(s_drive_sign, "Vane lends you his car. The grass turns yellow, then brown, then there's no grass at all. A sign. Dryden. Four hundred metres up.",
      chapter="The line", mus="mystery", amb=AMB_TOWN, hud=dict(clock="1:20 PM")),
    B(s_town, "A little town on a dry hill. And on every wall of every house... the same dark, wet line.", hud=dict(depth="0.0 M", clock="1:48 PM"),
      cam=dict(z=(1.0, 1.3), c0=(400, 480))),
    B(s_town, "At the top of the hill, it's at your ankles. At the bottom, it's over the doors.", cam=dict(z=(1.25, 1.0), c0=(400, 480))),
    B(s_june_close, [("JUNE", "It's level. It's dead level, all the way across the hill.")], lead=0.4),
    B(s_june_close, [("JUNE", "That's not a stain. That's a surface. That's a lake.")], lead=0.4, mus="dread"),
    B(s_town_split, "A lake that fills the whole valley. A lake that nobody can see.", min=4.6, sfx=[(0.6, "sting", dict(g=0.18))]),
    # ---- ROSA ----
    B(s_kitchen_door, "Rosa's house is the lowest one on the hill. She opens the door in a sun hat and an apron, and looks at June, and you, and Radar.",
      chapter="Rosa", mus="tender", amb=AMB_IN, hud=dict(depth="1.4 M", clock="2:05 PM")),
    B(s_rosa, [("ROSA", "You never phone. You never visit. And you've brought a dog.")], lead=0.4),
    B(s_june_close, [("JUNE", "Hi, Mom.")], lead=0.5, min=2.4),
    B(s_kitchen, "Inside, the line runs across the kitchen at the height of your chest. Over the cooker. Through the calendar.",
      cam=dict(z=(1.0, 1.12), c0=(500, 420))),
    B(s_kitchen, "Across a photo of June at seven years old, in a paper crown.", cam=dict(z=(1.3, 1.45), c0=(755, 250))),
    B(s_rosa_l, [("ROSA", "A week ago it was at my ankles. Now I do the washing up with my elbows in the air.")], lead=0.4),
    B(s_gauge_zero, "June puts her depth gauge on the kitchen floor. In a dry kitchen, it should read zero.", sfx=[(0.4, "click", dict(g=0.3))], mus="mystery"),
    B(s_gauge_up, "It reads one point four metres.", min=3.8, sfx=[(0.3, "tick", dict(g=0.3)), (1.3, "sting", dict(g=0.2))]),
    B(s_june_close, [("JUNE", "Mom. According to this, your kitchen is underwater.")], lead=0.4),
    B(s_rosa, [("ROSA", "According to my eyes, it's a kitchen.")], lead=0.4),
    B(s_spoon, "So Rosa drops a teaspoon to prove it. It doesn't fall. It sinks. Slowly. Turning over and over, all the way down to the floor.",
      sfx=[(0.6, "bubbles", dict(dur=2.5, g=0.25))]),
    B(s_spoon_floor, "Nobody says anything for a while.", min=3.2, mus="silence"),
    B(s_rosa_l, [("ROSA", "I'm not leaving my house because of a line, June. Your father painted this kitchen.")], lead=0.4, mus="tender"),
    B(s_june_close, [("JUNE", "Dad would have left.")], lead=0.4, min=2.6),
    B(s_rosa, [("ROSA", "Your father would have stayed to argue with it.")], lead=0.4),
    # ---- THE STEPS ----
    B(s_steps_walk, "You walk the town with June as the sun goes down. Half the houses are packed. Cars wait at the top of the hill.",
      chapter="Below the line", mus="mystery", amb=AMB_TOWN, hud=dict(depth="0.0 M", clock="6:40 PM")),
    B(s_steps_walk, "Radar trots ahead of you down the old stone steps. Until he gets to the line. Then he stops."),
    B(s_steps_stop, "He won't go one step lower. He touches the line with one paw, and pulls it back, like the step is cold.",
      cam=dict(z=(1.1, 1.3), c0=(800, 480))),
    B(s_dog_growl, "And he does something he hasn't done in months. He growls at the ground.", mus="dread", sfx=[(0.6, "growl", dict(dur=2.6, g=0.5))]),
    B(s_town_dusk, "Then the sun touches the hills. And all across Dryden, the line moves.", sfx=[(0.8, "surge", dict(dur=4.5, g=0.45))], amb=AMB_LINE),
    B(s_town_dusk, "Up the walls. Over the doors. Over the windows. Not one drop of water anywhere."),
    B(s_town_eyes, "And under it, in the dry streets, the red eyes open.", sfx=[(0.3, "eyes", dict(g=0.55))], min=4.0),
    B(s_town_eyes, "Rule one. The very first one you ever learned. Never go in the water. Even when there isn't any.",
      plate=("DRYDEN RULE 1", "BELOW THE LINE IS WATER", "rule", 3.8), min=5.0),
    B(s_june_close, [("JUNE", "Mom's house.")], lead=0.4, min=2.4, mus="tension"),
    # ---- THE LADDER ----
    B(s_win, "Rosa's house is under the line now. The whole ground floor. She's at the upstairs window in her sun hat, holding a torch.",
      chapter="The ladder", amb=AMB_LINE, hud=dict(depth="3.2 M", clock="7:58 PM")),
    B(s_win_eyes, "Between you and her, there's the garden. A gnome. A washing line. And red eyes, circling, just under the line.",
      cam=dict(z=(1.0, 1.2), c0=(600, 520))),
    B(s_roofs, "You don't think. You run along the roofs of the houses, above the line, down the hill toward her.", sfx=[(0.2, "steps", dict(dur=4, rate=4.5, g=0.4))]),
    B(s_roofs2, "For years, the water couldn't touch you. Not anymore. You're warm now. You're just a person.", mus="tension"),
    B(s_ladder_push, "On the garage roof next door there's an old wooden ladder. You push it out across the garden until it knocks against her windowsill.",
      sfx=[(2.5, "woodthud", dict(g=0.5))]),
    B(s_ladder, "It holds. Just. It's above the line by the width of a hand.", cam=dict(z=(1.15, 1.3), c0=(640, 420))),
    B(s_june_close, [("JUNE", "I'll go. She won't come for you. She barely comes for me.")], lead=0.4),
    B(s_ladder_june, "June has never climbed anything in her life. She crawls out on her hands and knees.", sfx=[(0.3, "heart", dict(dur=6, bpm=96, g=0.4))]),
    B(s_ladder_june2, "Underneath her, the eyes follow. Patient. Like they have all the time in the world.", cam=dict(z=(1.1, 1.2), c0=(640, 470))),
    B(s_rosa_win, [("ROSA", "June, go back. It's not safe.")], lead=0.4),
    B(s_june_close, [("JUNE", "Mom. You don't have to see it. You just have to trust me.")], lead=0.4),
    B(s_rosa_win, [("ROSA", "I've never trusted anything I couldn't see.")], lead=0.4),
    B(s_june_close, [("JUNE", "You trusted me. When I was seven, and I told everyone I'd be an engineer. You were the only one who didn't laugh.")], lead=0.4, mus="tender"),
    B(s_ladder_june_end, "Rosa looks at her daughter for a long time. Then she climbs out of the window.", sfx=[(1.6, "woodthud", dict(g=0.3))]),
    B(s_ladder_back, "They come back together. June first. Rosa behind her. One rung at a time.", mus="tension", sfx=[(0.2, "heart", dict(dur=6, bpm=100, g=0.4))]),
    B(s_ladder_hat, "Halfway across, the wind takes Rosa's hat.", sfx=[(0.3, "whoosh", dict(dur=1.2, g=0.3))], min=3.4),
    B(s_hat_float, "It drifts down into the garden. And it doesn't land. It floats. Right on the line. Bobbing in the empty air.", amb=AMB_LINE),
    B(s_hat_sink, "The eyes come up underneath it. And the hat goes under, and it doesn't come back up.", mus="dread",
      sfx=[(0.2, "eyes", dict(g=0.4)), (1.5, "plop", dict(g=0.5))], min=4.6),
    B(s_ladder_home, "You pull them both onto the garage roof. Radar licks every hand he can find.", mus="hope", sfx=[(0.8, "whimper", dict(g=0.25))]),
    B(s_rosa_night, [("ROSA", "...That was my good hat.")], lead=0.6, min=3.0),
    # ---- THE HILL ----
    B(s_hill, "By midnight, all six hundred people in Dryden are on top of the hill, round the old water tower, with every torch in town.",
      chapter="The hill", mus="night", amb=AMB_TOWN, hud=dict(depth="0.0 M", clock="11:40 PM")),
    B(s_hill, "The water tower's been empty for thirty years. Tonight it's the only dry place left.", cam=dict(z=(1.0, 1.2), c0=(980, 380))),
    B(s_hill_view, "Below you, the town is gone. When the moon comes out, you can see the surface for a second. Silver, over the rooftops."),
    B(s_hill_view_eyes, "And beneath it, hundreds of red eyes, drifting through the streets like they live there.", sfx=[(0.4, "eyes", dict(g=0.35))]),
    B(s_rosa_night, [("ROSA", "I kept everything, you know. Every newspaper. The Spire. The coast. Forty-one lights.")], lead=0.4, mus="tender"),
    B(s_scrap, "From her bag she takes out a scrapbook. It's the only thing she saved from the house. Every single page is June."),
    B(s_rosa_night, [("ROSA", "My daughter, the engineer. I told everybody at the shop. I just never told you.")], lead=0.4),
    B(s_june_close, [("JUNE", "Why not?")], lead=0.5, min=2.4),
    B(s_rosa_night, [("ROSA", "Because I'm terrible at it, June. I'm Dryden.")], lead=0.4),
    B(s_hill_scrap, "June laughs, and cries a bit, and puts her head on her mother's shoulder. Radar squeezes in between them. He has never once been left out of a hug.",
      cam=dict(z=(1.1, 1.35), c0=(470, 560))),
    # ---- TOP WATER LEVEL ----
    B(s_radio, [("HALE_R", "June. Edmund's here. He heard the name and went white as a sheet.")], lead=0.4, chapter="Top water level", mus="mystery",
      sfx=[(0.1, "static", dict(dur=3, g=0.06))]),
    B(s_radio, [("EDMUND_R", "Dryden. We drew a lake there, fifty years ago. A reservoir for the coast. It was never built.")], lead=0.4),
    B(s_plans, "Edmund still has the plans. A blue lake, drawn right over the town. Every street. Every house. Under it.", sfx=[(0.5, "sting", dict(g=0.15))]),
    B(s_radio, [("EDMUND_R", "We told them all to leave. Then the money ran out. And we never told them they could stay.")], lead=0.4),
    B(s_june_close, [("JUNE", "Edmund. What was the top water level?")], lead=0.4),
    B(s_radio, [("EDMUND_R", "Four hundred and twelve metres.")], lead=0.6, min=3.4),
    B(s_hill, "June doesn't need to check. She was born here. The top of this hill is four hundred and twelve metres.", mus="dread"),
    B(s_gauge_hill, "At her feet, the gauge reads zero. You're above the line. All six hundred of you. Just.", hud=dict(depth="0.0 M", clock="11:59 PM")),
    B(s_gauge_tick, "Then the needle moves.", min=4.2, sfx=[(0.8, "tick", dict(g=0.4)), (1.0, "surge", dict(dur=3.5, g=0.35))], hud=dict(depth="0.1 M", clock="12:00 AM")),
    B(s_grass, "Radar lifts one paw off the ground. And in the grass, between six hundred pairs of feet... the red eyes open.", min=6.0,
      sfx=[(0.4, "growl", dict(dur=2, g=0.4)), (2.0, "eyes", dict(g=0.6))], fadeout=0.8),
    B(s_end, "Next time. Top water level.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=123.5))], fadeout=1.0, cap=False),
]

# ---------------- thumbnails ----------------
def _depth_badge(c, x, y, val, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.6); c.rectangle(-130, -46, 260, 92); c.fill()
    c.set_source_rgba(*TEAL, 0.9); c.set_line_width(3); c.rectangle(-130, -46, 260, 92); c.stroke()
    text(c, "DEPTH", 0, -14, 20, (0.85, 0.9, 0.95), 1.0, shadow=False, spacing=5)
    text(c, val, 0, 32, 42, TEAL, 1.0, shadow=False)
    c.restore()

def thumb1(c):
    t = 2.0
    c.save(); c.translate(640, 360); c.scale(1.12, 1.12); c.translate(-640, -380)
    dry_street(c, t, "dusk", ly=430, sk=1.4)
    for i, (ex, ey) in enumerate([(230, 515), (420, 545), (930, 520), (1100, 550), (650, 575)]):
        under_eyes(c, ex, ey, 26, t, 1.0, 200 + i, 0.6)
    glow(c, 800, 430, 90, (1, 0.5, 0.4), 0.25)
    ripples(c, 800, 432, 1.5, 0.0, n=2, a=0.45, sy=0.18, max_r=150)
    ball(c, 800, 424, 24, t)
    c.restore()
    vignette(c, 0.45)
    text(c, "AN INVISIBLE", 640, 115, 84, WHITE, 1.0)
    text(c, "FLOOD", 640, 215, 100, TEAL, 1.0)
    _depth_badge(c, 1110, 640, "2.1 M", 0.9)

def thumb2(c):
    t = 2.0
    c.save(); c.translate(640, 360); c.scale(1.25, 1.25); c.translate(-640, -440)
    ladder_set(c, t, june_k=0.5, june_on_roof=False, eyes=1.0)
    c.restore()
    vignette(c, 0.4)
    text(c, "DON'T LOOK", 640, 110, 84, WHITE, 1.0)
    text(c, "DOWN", 640, 200, 84, TEAL, 1.0)

def thumb3(c):
    t = 1.0
    gauge_close(c, t, 1.4, label=False)
    c.save(); c.rectangle(0, 0, W, H); c.clip()
    split(c, t, 470, 1.0, seed=5)
    c.restore()
    vignette(c, 0.4)
    text(c, "DRY KITCHEN", 640, 90, 74, WHITE, 1.0)
    text(c, "1.4 M DEEP", 640, 690, 74, TEAL, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 5 premiere (Ep 21) — YouTube package

## Title (pick one)
1. This Town Is Drowning In Water Nobody Can See (46 chars)  <- recommended
2. The Flood Nobody Can See
3. Below The Line Is Water | The Waterline Season 5

## Description
There is no water in Dryden. It hasn't rained in two hundred days. But every wall in town has a wet line on it, and below the line, things float.

June's mother won't leave her kitchen. June's gauge says it's 1.4 metres deep.

Would you have crossed the ladder? Tell us in the comments.

The Waterline, Season 5, Episode 1.

#stickman #animation #thewaterline

## Pinned comment
Rosa trusts her eyes. June trusts her gauge. Who would you trust when the line reaches the top of the hill?

## Thumbnails
- thumb1: dry street at dusk, waterline split, ball floating on the line, red eyes below, depth badge 2.1 M. Text "INVISIBLE / FLOOD".
- thumb2: June crawling across the ladder over the garden, red eyes circling below the line. Text "DON'T LOOK / DOWN".
- thumb3: the depth gauge reading 1.4 M on a dry kitchen floor. Text "DRY KITCHEN / 1.4 M DEEP".

- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
