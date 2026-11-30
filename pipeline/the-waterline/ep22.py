# THE WATERLINE - Season 5, Episode 22: "Top Water Level"
# Continues Ep 21's hook: midnight on Dryden hilltop (412 m), the invisible lake tops the hill.
# New set pieces: 600 people standing on cars, tables and a bus; the dry bandstand; building a deck island
# out of the summer fair; Rosa reaches into the lake for a boy; dawn on the island.
# DRYDEN RULE 2: IF IT'S NOT ON THE PLAN, IT STAYS DRY.
# (Foreshadowed twice: the bandstand June's father built, and Rosa's dry sunroom.)
from common import *
from core import B
from ep05 import june, JUNE_RIM
from ep07 import s_radio
from ep09 import s_june_close, SODIUM
from ep18 import s_hale_n
from ep21 import (split, wet_mark, dsky, wallc, far_hills, rosa, straw_hat, gauge_close, rosa_close, plans, BP,
                  TEAL, TEAL_D, ROSA_RIM, APRON, AMB_TOWN, AMB_LINE, AMB_IN, _depth_badge)

EP = dict(num=22, file="WL22_TopWaterLevel", title="600 People Built An Island In One Night", card="TOP WATER LEVEL")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "HALE_R": ("bm_george", 0.92, "radio", "HALE (RADIO)"),
          "EDMUND_R": ("bm_daniel", 0.84, "radio", "EDMUND (RADIO)"), "ROSA": ("af_sarah", 0.9, "narrator", "ROSA"),
          "TEO": ("af_sky", 1.0, "child", "TEO")}

TEO_RIM = (0.55, 0.78, 1.0)
FOLK = (0.75, 0.6, 0.45)
WOOD = (0.55, 0.42, 0.28)
WOOD_D = (0.36, 0.27, 0.18)
AMB_HILL = dict(wind=0.5, deep=0.35, water=0.0, room=0.0)

def teo(c, x, gy, s, pose, face=1, t=0.0, a=1.0):
    return fig(c, x, gy, s * 0.62, pose, face, rim=TEO_RIM, rimw=0.8, cap=True, alpha=a)

# ---------------- dry pockets in the lake ----------------
def split_holes(c, t, ly, k, holes, y1=H + 300, seed=0, edge=1.0):
    """The invisible lake with dry pockets: holes = [(x0, x1)] columns the water bends around, like glass."""
    c.save()
    c.rectangle(-400, -400, W + 800, H + 800)
    for (x0, x1) in holes: c.rectangle(x0, ly - 30, x1 - x0, y1 - ly + 60)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
    split(c, t, ly, k, y1=y1, seed=seed)
    c.restore()
    if edge <= 0 or ly >= y1: return
    for (x0, x1) in holes:
        for x, sgn in ((x0, -1), (x1, 1)):
            sh = 2.5 * math.sin(t * 1.4 + x * 0.05)
            c.set_source_rgba(*TEAL, 0.14 * k * edge); c.set_line_width(10)
            c.move_to(x + sgn * 4, ly + 6); c.line_to(x + sh, y1); c.stroke()
            c.set_source_rgba(0.75, 1, 1, 0.7 * k * edge); c.set_line_width(2)
            c.move_to(x + sgn * 10, ly); c.curve_to(x + sgn * 2, ly + 2, x, ly + 8, x + sh * 0.3, ly + 18)
            c.line_to(x + sh, y1); c.stroke()

# ---------------- props ----------------
def plank(c, x, y, w, h=9, ang=0.0, col=WOOD):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgb(*col); c.rectangle(-w / 2, -h / 2, w, h); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(-w / 2, h / 2 - 2, w, 2); c.fill()
    c.restore()

def trestle(c, x0, x1, gy, top, tip=0.0):
    """A fair trestle table, top surface at y=top. tip rotates it about the right foot."""
    c.save()
    if tip: c.translate(x1, gy); c.rotate(tip); c.translate(-x1, -gy)
    c.set_source_rgb(*WOOD_D); c.set_line_width(4)
    for lx in (x0 + 10, x1 - 10):
        c.move_to(lx - 8, gy); c.line_to(lx + 8, top); c.stroke(); c.move_to(lx + 8, gy); c.line_to(lx - 8, top); c.stroke()
    c.set_source_rgb(*WOOD); c.rectangle(x0, top - 7, x1 - x0, 8); c.fill()
    c.restore()

def car_roofed(c, x, gy, s, mood="night"):
    col = (0.11, 0.12, 0.17)
    by = gy - 4 * s
    c.set_source_rgb(*col)
    c.move_to(x - 120 * s, by); c.line_to(x - 120 * s, by - 34 * s); c.line_to(x - 70 * s, by - 40 * s); c.line_to(x - 40 * s, by - 72 * s)
    c.line_to(x + 50 * s, by - 72 * s); c.line_to(x + 85 * s, by - 40 * s); c.line_to(x + 125 * s, by - 34 * s); c.line_to(x + 125 * s, by); c.close_path(); c.fill()
    c.set_source_rgba(0.35, 0.45, 0.55, 0.5)
    c.move_to(x - 30 * s, by - 66 * s); c.line_to(x + 5 * s, by - 66 * s); c.line_to(x + 5 * s, by - 42 * s); c.line_to(x - 55 * s, by - 42 * s); c.close_path(); c.fill()
    for wx in (x - 72 * s, x + 80 * s):
        c.set_source_rgb(0.04, 0.04, 0.05); c.arc(wx, by, 20 * s, 0, 2 * PI); c.fill()
    return by - 72 * s  # roof y

def bus(c, x0, x1, gy, mood="night"):
    top = gy - 130
    c.set_source_rgb(0.62, 0.48, 0.12) if mood != "night" else c.set_source_rgb(0.3, 0.24, 0.08)
    c.rectangle(x0, top, x1 - x0, 112); c.fill()
    c.set_source_rgba(0.1, 0.12, 0.16, 0.9)
    for k in range(int((x1 - x0 - 40) / 44)):
        c.rectangle(x0 + 20 + k * 44, top + 16, 34, 30); c.fill()
    c.set_source_rgba(0, 0, 0, 0.5); c.rectangle(x0, top + 70, x1 - x0, 5); c.fill()
    text(c, "DRYDEN SCHOOL", (x0 + x1) / 2, top + 98, 14, (0.08, 0.06, 0.02), 0.8, shadow=False, spacing=2)
    for wx in (x0 + 50, x1 - 55):
        c.set_source_rgb(0.04, 0.04, 0.05); c.arc(wx, gy - 18, 18, 0, 2 * PI); c.fill()
    return top

def water_tower(c, x, gy, s=1.0, col=(0.08, 0.07, 0.1), people=0):
    c.set_source_rgb(*col); c.set_line_width(6 * s)
    for dx in (-48, 48):
        c.move_to(x + dx * s, gy); c.line_to(x + dx * 0.6 * s, gy - 260 * s); c.stroke()
    c.set_line_width(3 * s)
    for k in range(3):
        y0 = gy - 30 * s - k * 80 * s; y1 = y0 - 70 * s
        c.move_to(x - 44 * s + k * 6 * s, y0); c.line_to(x + 40 * s - k * 6 * s, y1); c.stroke()
        c.move_to(x + 44 * s - k * 6 * s, y0); c.line_to(x - 40 * s + k * 6 * s, y1); c.stroke()
    # ladder
    c.set_source_rgba(0.3, 0.28, 0.3, 1); c.set_line_width(2 * s)
    c.move_to(x + 14 * s, gy); c.line_to(x + 14 * s, gy - 262 * s); c.stroke(); c.move_to(x + 26 * s, gy); c.line_to(x + 26 * s, gy - 262 * s); c.stroke()
    for k in range(18): c.move_to(x + 14 * s, gy - k * 14.5 * s); c.line_to(x + 26 * s, gy - k * 14.5 * s); c.stroke()
    c.set_source_rgb(*col); c.rectangle(x - 70 * s, gy - 350 * s, 140 * s, 90 * s); c.fill()
    c.move_to(x - 76 * s, gy - 350 * s); c.line_to(x, gy - 392 * s); c.line_to(x + 76 * s, gy - 350 * s); c.close_path(); c.fill()
    c.set_source_rgb(*mixc(col, (1, 1, 1), 0.12)); c.rectangle(x - 84 * s, gy - 262 * s, 168 * s, 5 * s); c.fill()
    text(c, "DRYDEN", x, gy - 296 * s, 18 * s, (0.5, 0.45, 0.5), 0.8, shadow=False, spacing=3)

def bandstand(c, x0, x1, gy, mood="night", lamp=1.0):
    col = (0.14, 0.12, 0.15) if mood == "night" else (0.5, 0.36, 0.3)
    rc = (0.32, 0.12, 0.14) if mood == "night" else (0.6, 0.22, 0.2)
    c.set_source_rgb(*mixc(col, (1, 1, 1), 0.15)); c.rectangle(x0 - 6, gy - 10, x1 - x0 + 12, 10); c.fill()
    c.set_source_rgb(*col); c.set_line_width(6)
    n = 4
    for k in range(n + 1):
        px = lerp(x0 + 6, x1 - 6, k / n); c.move_to(px, gy - 10); c.line_to(px, gy - 150); c.stroke()
    c.set_line_width(2)
    for k in range(n):
        a = lerp(x0 + 6, x1 - 6, k / n); b = lerp(x0 + 6, x1 - 6, (k + 1) / n)
        c.move_to(a, gy - 48); c.line_to(b, gy - 48); c.stroke(); c.move_to(a, gy - 30); c.line_to(b, gy - 30); c.stroke()
    c.set_source_rgb(*rc); c.move_to(x0 - 24, gy - 150); c.line_to((x0 + x1) / 2, gy - 215); c.line_to(x1 + 24, gy - 150); c.close_path(); c.fill()
    c.set_source_rgb(0.85, 0.8, 0.6); c.set_line_width(2)
    for k in range(10):
        bx = lerp(x0 - 20, x1 + 20, k / 9); c.move_to(bx, gy - 150); c.line_to(bx, gy - 142); c.stroke()
    if lamp > 0:
        glow(c, (x0 + x1) / 2, gy - 130, 140, SODIUM, 0.45 * lamp)
        c.set_source_rgba(1, 0.82, 0.5, lamp); c.arc((x0 + x1) / 2, gy - 140, 6, 0, 2 * PI); c.fill()

# ---------------- the summit (wide) ----------------
SG = 600            # summit ground line
PXM = 75            # pixels per metre in the wide
BAND = (400, 560)
def summit(c, t, depth=0.1, mood="night", eyes=1.0, deck=0.0, crowd="things", lantern=None, band_dry=True,
           you_on="car", tower_people=0, bus_people=True, extra=None, light=1.0, deck_full=False):
    """Dryden hilltop. depth in metres above the hilltop (line = SG - depth*PXM).
    crowd: 'ground' (standing on grass) / 'climb' / 'things' (on cars, tables, bus) / 'deck'."""
    if mood == "dawn": sky(c, t, "sunset", moon_xy=None)
    else: sky(c, t, "night", moon_xy=(190, 95))
    far_hills(c, 470, "night" if mood != "dawn" else "dusk", 6.0)
    ly = SG - depth * PXM
    c.set_source_rgb(0.14, 0.12, 0.13) if mood != "dawn" else c.set_source_rgb(0.3, 0.2, 0.22)
    c.move_to(-20, H + 20); c.line_to(-20, SG + 20); c.curve_to(300, SG - 4, 900, SG - 4, W + 20, SG + 20); c.line_to(W + 20, H + 20); c.close_path(); c.fill()
    water_tower(c, 1080, SG)
    bt = bus(c, 10, 300, SG, mood)
    cr = car_roofed(c, 760, SG, 0.9)
    tables = [(600, 670), (900, 980), (1160, 1250)]
    for (a, b) in tables: trestle(c, a, b, SG, SG - 56)
    # the deck: fair tables laid around the bandstand
    dx0 = lerp(BAND[0], 170, deck); dx1 = lerp(BAND[1], 700, deck)
    dtop = SG - 60
    if deck > 0:
        k = 0
        x = BAND[1]
        while x < dx1 - 2:
            w_ = min(64, dx1 - x); plank(c, x + w_ / 2, dtop, w_ - 3, 10, 0.0, WOOD if k % 2 else mixc(WOOD, (0, 0, 0), 0.15)); x += 64; k += 1
        x = BAND[0]
        while x > dx0 + 2:
            w_ = min(64, x - dx0); plank(c, x - w_ / 2, dtop, w_ - 3, 10, 0.0, WOOD if k % 2 else mixc(WOOD, (0, 0, 0), 0.15)); x -= 64; k += 1
        c.set_source_rgb(*WOOD_D); c.set_line_width(4)
        xx = dx0 + 14
        while xx < dx1 - 10:
            if not (BAND[0] - 4 < xx < BAND[1] + 4): c.move_to(xx, dtop + 4); c.line_to(xx, SG); c.stroke()
            xx += 52
    bandstand(c, BAND[0], BAND[1], SG, "night" if mood != "dawn" else "day", lamp=light)
    # people
    rng = random.Random(4)
    def folk(x, gy, s, i, pose=None):
        fig(c, x, gy, s, pose or breathe(ARMSUP if i % 7 == 3 else STAND, t + i), 1 if i % 2 else -1, rim=FOLK, rimw=0.5)
        if i % 4 == 0:
            glow(c, x + s * 0.25, gy - s * 0.55, 26, SODIUM, 0.35 * light)
    if crowd == "ground":
        for i in range(30):
            x = rng.uniform(30, 1250); s_ = rng.uniform(70, 92)
            if 980 < x < 1180: continue
            folk(x, SG + rng.uniform(0, 12), s_, i)
    elif crowd in ("things", "climb", "deck"):
        spots = []
        if bus_people:
            spots += [(x, bt) for x in range(40, 290, 38)]
        spots += [(x, cr) for x in (720, 755, 800)]
        for (a, b) in tables: spots += [(a + 15, SG - 56), (b - 15, SG - 56)]
        if crowd == "deck" or deck > 0.05:
            n = int(14 * deck) + (10 if deck_full else 0)
            for q in range(n):
                spots.append((lerp(dx0 + 20, dx1 - 20, (q * 0.618) % 1), dtop - 4))
        if band_dry:
            spots += [(BAND[0] + 40, SG - 10), (BAND[1] - 40, SG - 10)]
        for i, (x, gy) in enumerate(spots):
            k_ = 1.0
            if crowd == "climb": k_ = seg(t, 0.2 + (i % 9) * 0.25, 1.2 + (i % 9) * 0.25)
            yy = lerp(SG + 6, gy, k_)
            folk(x + 6 * math.sin(i), yy, 72 + (i % 4) * 5, i)
    if you_on == "car":
        hero(c, 790, cr, 92, breathe(STAND, t), -1, t)
        june(c, 735, cr, 88, breathe(P(a1=(0.9, 0.4), a2=(0.2, 0.2)), t), 1, t, tablet=False)
        dog(c, 760, cr, 30, 1, t, "stand")
    elif you_on == "deck":
        hero(c, 610, dtop - 4, 92, breathe(STAND, t), -1, t)
        june(c, 520, dtop - 4, 88, breathe(STAND, t), 1, t, tablet=False)
        rosa(c, 470, dtop - 4, 84, breathe(STAND, t), 1, t, hat=False)
        dog(c, 565, dtop - 4, 30, 1, t, "sit")
    if tower_people:
        for q in range(tower_people):
            fig(c, 1080 - 70 + q * 14, SG - 262, 44, STAND, 1, rim=FOLK, rimw=0.4)
    if extra: extra(c, ly)
    if eyes > 0:
        rng2 = random.Random(11)
        for i in range(18):
            ex = rng2.uniform(20, 1260) + 30 * math.sin(t * 0.25 + i)
            ey = lerp(ly + 6, SG + 30, rng2.random()) if depth > 0.25 else SG - 4 + rng2.uniform(0, 30)
            if deck > 0 and dx0 - 10 < ex < dx1 + 10: continue
            if band_dry and BAND[0] - 10 < ex < BAND[1] + 10: continue
            under_eyes(c, ex, ey, 8 + 6 * clamp(depth), t, eyes * clamp(eyes * 2 - i * 0.04), 300 + i, 0.4)
    if lantern:
        lx, lyy = lantern
        glow(c, lx, lyy - 10, 70, SODIUM, 0.6)
        c.set_source_rgb(0.2, 0.18, 0.16); c.rectangle(lx - 9, lyy - 22, 18, 22); c.fill()
        c.set_source_rgb(1, 0.82, 0.45); c.rectangle(lx - 6, lyy - 19, 12, 15); c.fill()
    holes = []
    if band_dry: holes.append(BAND)
    if deck > 0: holes = [(dx0, dx1)]
    split_holes(c, t, ly, 1.0, holes, y1=SG + 40, seed=21)
    return ly

# cold open
def s_c1(c, t, d, K): summit(c, t, depth=0.55, band_dry=False)
def s_c2(c, t, d, K): summit(c, t, depth=0.55, band_dry=False, eyes=1.0)
def s_c3(c, t, d, K):
    k = seg(t, 0.4, d)
    summit(c, t, depth=0.55, band_dry=False, eyes=1.0, lantern=(lerp(690, 560, k), lerp(SG - 56, SG - 0.55 * PXM, ease(clamp(k * 2.5))) + 2 * math.sin(t * 2)))
def s_c4(c, t, d, K):
    summit(c, t, depth=0.55, band_dry=False, eyes=1.0, lantern=(560 + 4 * math.sin(t * 0.8), SG - 0.55 * PXM + 2 * math.sin(t * 2)))
    for i, (ex, ey) in enumerate([(520, SG - 20), (610, SG - 8)]):
        under_eyes(c, ex + 20 * seg(t, 0.5, d), ey, 14, t, seg(t, 0.4, 1.4), 400 + i, 0.6)

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 5  /  EPISODE 2", name=EP["card"])

# midnight continuation
def grass_close(c, t, d, depth=0.1, eyes=1.0, legs_k=0.0):
    c.set_source_rgb(0.05, 0.05, 0.08); c.paint()
    glow(c, 300, 300, 600, SODIUM, 0.22); glow(c, 1000, 250, 500, SODIUM, 0.16)
    c.set_source_rgb(0.13, 0.11, 0.1); c.rectangle(-20, 600, W + 40, 200); c.fill()
    for i in range(150):
        x = i * 8.7; c.set_source_rgba(0.34, 0.29, 0.18, 0.9); c.set_line_width(2)
        c.move_to(x, 602); c.line_to(x + 3 * math.sin(i), 584 - (i % 5) * 5); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, x in enumerate((110, 300, 900, 1120)):
        lift = clamp(legs_k * 3 - i * 0.5)
        for dx in (-26, 26):
            lx = x + dx; fy = 590 - 300 * ease(lift)
            c.set_source_rgba(0.85, 0.62, 0.4, 0.8); c.set_line_width(15); c.move_to(lx - 3, -20); c.line_to(lx - 3 + dx * 0.15, fy); c.stroke()
            c.set_source_rgb(*INK); c.set_line_width(12); c.move_to(lx, -20); c.line_to(lx + dx * 0.15, fy); c.stroke()
            c.save(); c.translate(lx + dx * 0.15 + (14 if i % 2 else -14), fy + 6); c.scale(1.6, 0.6); c.arc(0, 0, 16, 0, 2 * PI); c.restore(); c.fill()
    dog(c, 640, 600, 170, -1, t, "growl")
    c.set_source_rgb(*INK); c.set_line_width(11); c.move_to(600, 545); c.line_to(586, 562); c.stroke()
    ly = 612 - depth * 470
    for i, ex in enumerate((220, 470, 790, 1010, 380, 1200)):
        under_eyes(c, ex + 14 * math.sin(t * 0.4 + i), ly + 22 + (i % 2) * 8, 11, t, eyes, 120 + i, 0.4)
    split(c, t, ly, 1.0, y1=600, seed=12)

def s_grass(c, t, d, K): grass_close(c, t, d)
def s_grass_up(c, t, d, K): grass_close(c, t, d, legs_k=seg(t, 0.8, d))

def s_rosa(c, t, d, K): rosa_close(c, t, d, K, look=(0.4, 0.0), bg="night", hat=False)
def s_rosa_l(c, t, d, K): rosa_close(c, t, d, K, look=(-0.4, 0.1), bg="night", hat=False)
def s_rosa_cold(c, t, d, K):
    rosa_close(c, t, d, K, look=(0.1, 0.3), bg="night", hat=False, fear=0.15)
    c.set_source_rgba(0.6, 0.85, 1.0, 0.18 + 0.08 * math.sin(t * 3)); c.set_line_width(40); c.move_to(780, 760); c.line_to(900, 560); c.stroke()

def s_sum_climb(c, t, d, K): summit(c, t, depth=0.1, crowd="climb", band_dry=False, you_on=None, eyes=0.8)
def s_sum_things(c, t, d, K): summit(c, t, depth=0.15, band_dry=False)
def s_sum_rise(c, t, d, K): summit(c, t, depth=lerp(0.15, 0.25, seg(t, 0, d)), band_dry=False)
def s_sum_band(c, t, d, K): summit(c, t, depth=0.25, band_dry=True)
def s_sum_radar(c, t, d, K):
    def ex(c_, ly):
        k = seg(t, 0.3, d - 0.5)
        if k < 0.5: x = lerp(760, 635, k * 2); y = lerp(SG - 4 * 0.9 - 72 * 0.9, SG - 56, k * 2) - 30 * math.sin(k * 2 * PI)
        else: x = lerp(635, 480, (k - 0.5) * 2); y = lerp(SG - 56, SG - 10, (k - 0.5) * 2) - 30 * math.sin((k - 0.5) * 2 * PI)
        dog(c_, x, y, 30, -1, t, "run" if 0 < k < 1 else "stand")
    summit(c, t, depth=0.25, band_dry=True, extra=ex)

def band_close(c, t, d, ly=560, radar=True, june_in=False):
    sky(c, t, "night", moon_xy=(1100, 90))
    c.set_source_rgb(0.14, 0.12, 0.13); c.rectangle(-20, 640, W + 40, 100); c.fill()
    x0, x1, gy = 300, 980, 640
    c.set_source_rgb(0.22, 0.19, 0.2); c.rectangle(x0 - 10, gy - 16, x1 - x0 + 20, 16); c.fill()
    c.set_source_rgb(0.14, 0.12, 0.15); c.set_line_width(12)
    for k in range(4): px = lerp(x0 + 10, x1 - 10, k / 3); c.move_to(px, gy - 16); c.line_to(px, 120); c.stroke()
    c.set_line_width(4)
    for k in range(3):
        a = lerp(x0 + 10, x1 - 10, k / 3); b = lerp(x0 + 10, x1 - 10, (k + 1) / 3)
        c.move_to(a, gy - 90); c.line_to(b, gy - 90); c.stroke(); c.move_to(a, gy - 60); c.line_to(b, gy - 60); c.stroke()
    c.set_source_rgb(0.32, 0.12, 0.14); c.move_to(x0 - 40, 120); c.line_to(640, 20); c.line_to(x1 + 40, 120); c.close_path(); c.fill()
    glow(c, 640, 160, 260, SODIUM, 0.5)
    text(c, "BUILT BY R. ROSS", 640, gy + 50, 18, (0.75, 0.7, 0.6), 0.6, shadow=False, spacing=4)
    if radar: dog(c, 640, gy - 16, 110, -1, t, "sit")
    if june_in: june(c, 520, gy - 16, 300, P(lean=0.3, a1=(0.9, 0.3), a2=(0.6, 0.4)), 1, t, tablet=False)
    for i, ex in enumerate((120, 200, 1080, 1170)):
        under_eyes(c, ex + 10 * math.sin(t * 0.5 + i), ly + 50 + i * 12, 16, t, 1.0, 500 + i, 0.5)
    split_holes(c, t, ly, 1.0, [(x0 - 10, x1 + 10)], y1=gy + 2, seed=22)

def s_band(c, t, d, K): band_close(c, t, d)
def s_band_june(c, t, d, K): band_close(c, t, d, june_in=True)

def sunroom(c, t, d, rosa_on=True):
    # Rosa's kitchen (left) and the sunroom June's father built (right), last week
    c.set_source_rgb(0.9, 0.84, 0.62); c.rectangle(0, 0, 760, H); c.fill()
    for i in range(80):
        x = 20 + (i * 53) % 730; y = 20 + (i * 97) % 600
        c.set_source_rgba(0.75, 0.45, 0.4, 0.55); c.arc(x, y, 6, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.3, 0.3, 0.33); c.rectangle(60, 470, 300, 170); c.fill()
    c.set_source_rgb(0.15, 0.15, 0.17); c.rectangle(80, 490, 260, 120); c.fill()
    c.save(); c.rectangle(760, 0, W - 760, H); c.clip()
    dsky(c, t, "day"); far_hills(c, 470, "day", 1.5)
    c.restore()
    c.set_source_rgb(0.95, 0.95, 0.92); c.set_line_width(10)
    for x in (770, 940, 1110, 1275): c.move_to(x, 90); c.line_to(x, 640); c.stroke()
    c.move_to(760, 90); c.line_to(W, 60); c.stroke(); c.set_line_width(6); c.move_to(760, 360); c.line_to(W, 360); c.stroke()
    c.set_source_rgb(0.44, 0.34, 0.26); c.rectangle(760, 0, 14, H); c.fill()
    for k, px in enumerate((850, 1020, 1190)):
        c.set_source_rgb(0.65, 0.35, 0.25); c.rectangle(px - 26, 560, 52, 80); c.fill()
        c.set_source_rgb(0.3, 0.55, 0.3)
        for q in range(5): c.save(); c.translate(px, 560); c.rotate(-0.8 + q * 0.4); c.scale(0.35, 1); c.arc(0, -50, 40, 0, 2 * PI); c.restore(); c.fill()
    c.set_source_rgb(0.5, 0.42, 0.36); c.rectangle(-300, 640, W + 600, 400); c.fill()
    wet_mark(c, -10, 0, 770, 640, 470)
    if rosa_on:
        c.set_source_rgb(0.45, 0.32, 0.24); c.rectangle(940, 520, 120, 18); c.fill(); c.rectangle(950, 538, 10, 102); c.fill(); c.rectangle(1040, 538, 10, 102); c.fill()
        rosa(c, 1000, 640, 210, SIT, -1, t, hat=True)
    split(c, t, 470, 1.0, x0=-300, x1=766, y1=640, seed=23)
    c.set_source_rgba(0.75, 1, 1, 0.7); c.set_line_width(2); c.move_to(766, 470); c.line_to(766, 640); c.stroke()
    text(c, "LAST WEEK", 640, 52, 22, (0.3, 0.25, 0.2), 0.7, shadow=False, spacing=6)

def s_sunroom(c, t, d, K): sunroom(c, t, d)

def s_tower(c, t, d, K):
    sky(c, t, "night", moon_xy=(1100, 90))
    c.set_source_rgb(0.14, 0.12, 0.13); c.rectangle(-20, 680, W + 40, 60); c.fill()
    water_tower(c, 640, 690, 1.75, people=0)
    for i, x in enumerate((300, 380, 900, 980, 1060)):
        fig(c, x, 690, 120, P(a1=(0.3, 0.2), a2=(-0.2, 0.2)), 1 if x < 640 else -1, rim=FOLK, rimw=0.5)
    for q in range(6):
        fig(c, 560 + q * 32, 690 - 262 * 1.75, 60, STAND, 1, rim=FOLK, rimw=0.4, alpha=seg(t, 0.8 + q * 0.3, 1.4 + q * 0.3))
    split(c, t, 690 - 0.3 * 140, 1.0, y1=692, seed=24)

def plan_detail(c, t, d, show=("lake", "hill", "tower"), spill=0.0, crest=0.0):
    c.set_source_rgb(*BP); c.paint()
    c.set_source_rgba(1, 1, 1, 0.06); c.set_line_width(1)
    for k in range(0, W, 40): c.move_to(k, 0); c.line_to(k, H); c.stroke()
    for k in range(0, H, 40): c.move_to(0, k); c.line_to(W, k); c.stroke()
    a = seg(t, 0.2, 1.0)
    c.set_source_rgba(0.3, 0.75, 0.95, 0.32 * a); c.rectangle(0, 120, W, H); c.fill()
    # the hilltop island (contour 412.0)
    c.set_source_rgb(*BP); c.save(); c.translate(560, 400); c.scale(1.5, 1); c.arc(0, 0, 130, 0, 2 * PI); c.restore(); c.fill()
    c.set_source_rgba(0.4, 0.85, 1.0, 0.9); c.set_line_width(3)
    c.save(); c.translate(560, 400); c.scale(1.5, 1); c.arc(0, 0, 130, 0, 2 * PI); c.restore(); c.stroke()
    c.set_source_rgba(0.85, 0.9, 1, 0.7); c.set_line_width(1.5)
    for r_ in (90, 50):
        c.save(); c.translate(560, 400); c.scale(1.5, 1); c.arc(0, 0, r_, 0, 2 * PI); c.restore(); c.stroke()
    text(c, "412.0", 560 + 130 * 1.5 - 40, 400 - 70, 18, (0.6, 0.95, 1.0), a, shadow=False)
    c.set_source_rgba(0.9, 0.92, 1, 0.9); c.set_line_width(2); c.arc(620, 380, 18, 0, 2 * PI); c.stroke()
    text(c, "WATER TOWER", 620, 350, 14, (0.9, 0.92, 1), 0.9, shadow=False, spacing=2)
    c.rectangle(470, 410, 30, 24); c.stroke()
    text(c, "CHAPEL", 485, 455, 14, (0.9, 0.92, 1), 0.9, shadow=False, spacing=2)
    for i in range(14):
        c.rectangle(60 + (i % 7) * 50, 560 + (i // 7) * 40, 32, 20); c.stroke()
    text(c, "DRYDEN (TO BE CLEARED)", 230, 660, 16, (0.9, 0.92, 1), 0.8, shadow=False, spacing=2)
    c.rectangle(940, 600, 70, 46); c.stroke()
    text(c, "TOWN HALL", 975, 670, 14, (0.9, 0.92, 1), 0.8, shadow=False, spacing=2)
    text(c, "DRYDEN VALLEY SCHEME  /  SHEET 3", 640, 60, 30, (0.92, 0.95, 1), 1.0, shadow=False, spacing=4)
    text(c, "VANE & SON  /  RESERVOIR No. 4", 640, 96, 16, (0.8, 0.85, 0.95), 0.9, shadow=False, spacing=4)
    if spill > 0:
        c.set_source_rgba(0.95, 0.85, 0.3, 0.9 * spill); c.set_line_width(3); c.set_dash([10, 8])
        c.move_to(1120, 140); c.line_to(1180, 260); c.line_to(1260, 300); c.stroke(); c.set_dash([])
        c.save(); c.translate(1080, 330); c.rotate(-0.12)
        c.set_source_rgba(0.85, 0.15, 0.12, 0.85 * spill); c.set_line_width(3); c.rectangle(-150, -24, 300, 48); c.stroke()
        text(c, "SPILLWAY: NOT APPROVED", 0, 8, 18, (0.95, 0.3, 0.25), spill, shadow=False, spacing=1)
        c.restore()
    if crest > 0:
        c.set_source_rgba(0.9, 0.95, 1, crest); c.set_line_width(8); c.move_to(1200, 140); c.line_to(1200, H); c.stroke()
        text(c, "DAM CREST 420.0", 1090, 690, 20, (0.6, 0.95, 1.0), crest, shadow=False, spacing=2)

def s_plan_hill(c, t, d, K): plan_detail(c, t, d)
def s_plan_spill(c, t, d, K): plan_detail(c, t, d, spill=seg(t, 0.3, 1.2), crest=seg(t, 1.6, 2.6))

# ---------------- building the island ----------------
def build(c, t, d, depth=0.3, k0=0.2, k1=0.5, chain=True):
    sky(c, t, "night", moon_xy=(190, 95))
    far_hills(c, 450, "night", 6.5)
    gy = 640; dtop = gy - 80
    c.set_source_rgb(0.14, 0.12, 0.13); c.rectangle(-20, gy, W + 40, 100); c.fill()
    k = lerp(k0, k1, seg(t, 0.3, d - 0.3))
    dx0 = 120; dx1 = lerp(320, 1160, k)
    # laid boards
    x = dx0; i = 0
    while x < dx1:
        w_ = min(80, dx1 - x)
        plank(c, x + w_ / 2, dtop, w_ - 4, 14, 0.0, WOOD if i % 2 else mixc(WOOD, (0, 0, 0), 0.15)); x += 80; i += 1
    c.set_source_rgb(*WOOD_D); c.set_line_width(6)
    xx = dx0 + 20
    while xx < dx1 - 10: c.move_to(xx, dtop + 6); c.line_to(xx, gy); c.stroke(); xx += 70
    # incoming board at the edge
    land = (t * 0.55) % 1.0
    bx = dx1 + 40 - 40 * ease(clamp(land * 2)); by = lerp(dtop - 90, dtop, ease(clamp(land * 2)))
    plank(c, bx + 40, by, 76, 14, 0.25 * (1 - ease(clamp(land * 2))))
    # crowd on the deck
    for q in range(int(4 + 10 * k)):
        px = lerp(dx0 + 30, dx1 - 60, (q * 0.618) % 1)
        fig(c, px, dtop - 7, 100, breathe(STAND, t + q), 1 if q % 2 else -1, rim=FOLK, rimw=0.5)
    if chain:
        june(c, dx1 - 20, dtop - 7, 150, P(lean=0.4, a1=(1.4, 0.3), a2=(1.2, 0.4)), 1, t, tablet=False)
        rosa(c, dx1 - 120, dtop - 7, 140, P(a1=(1.6, 0.4), a2=(0.3, 0.3)), 1, t, hat=False)
        hero(c, dx1 - 230, dtop - 7, 150, CARRY, 1, t)
        plank(c, dx1 - 230 + 20, dtop - 95, 110, 12, -0.08)
    ly = gy - depth * 180
    for i, ex in enumerate((1180, 1240, 1130, 60)):
        under_eyes(c, ex + 10 * math.sin(t * 0.5 + i), ly + 40 + (i % 2) * 20, 13, t, 1.0, 600 + i, 0.5)
    split_holes(c, t, ly, 1.0, [(dx0 - 60, dx1 + 2)], y1=gy + 2, seed=25)

def s_build(c, t, d, K): build(c, t, d, 0.3, 0.15, 0.35)
def s_build2(c, t, d, K): build(c, t, d, 0.35, 0.35, 0.6)
def s_build3(c, t, d, K): build(c, t, d, 0.45, 0.6, 0.8)

def board_close(c, t, d):
    """One board goes down; the lake slides away from it."""
    sky(c, t, "night", moon_xy=(1100, 90))
    gy = 660; ly = 520
    c.set_source_rgb(0.14, 0.12, 0.13); c.rectangle(-20, gy, W + 40, 100); c.fill()
    k = ease(seg(t, 0.8, 2.0))
    edge = lerp(520, 860, k)
    plank(c, 260, ly - 20, 520, 26)
    c.set_source_rgb(*WOOD_D); c.set_line_width(10)
    for x in (60, 300, 500): c.move_to(x, ly - 8); c.line_to(x, gy); c.stroke()
    by = lerp(ly - 230, ly - 20, k)
    plank(c, 690, by, 340, 26, 0.1 * (1 - k))
    if k > 0.98:
        c.move_to(820, ly - 8); c.line_to(820, gy); c.stroke()
    for i, ex in enumerate((960, 1100, 1200)):
        under_eyes(c, ex + 6 * math.sin(t + i), ly + 60 + i * 20 + 40 * k * (i == 0), 16, t, 1.0, 700 + i, 0.5)
    split_holes(c, t, ly, 1.0, [(-100, edge)], y1=gy + 2, seed=26)
    ripples(c, edge, ly, t, 2.0, a=0.5, sy=0.2, max_r=90)

def s_board(c, t, d, K): board_close(c, t, d)

# ---------------- Teo ----------------
TB = [(260, 360), (420, 520), (580, 680)]   # chain of tables from the bus to the deck
def chain(c, t, d, depth=0.5, teo_k=0.0, tip=0.0, teo_in=0.0, rosa_reach=0.0, pull=0.0, eyes_k=0.0):
    sky(c, t, "night", moon_xy=(190, 95))
    far_hills(c, 450, "night", 7.0)
    gy = 640; ttop = gy - 70
    c.set_source_rgb(0.14, 0.12, 0.13); c.rectangle(-20, gy, W + 40, 100); c.fill()
    bt = gy - 170
    c.set_source_rgb(0.3, 0.24, 0.08); c.rectangle(-40, bt, 260, 150); c.fill()
    c.set_source_rgba(0.1, 0.12, 0.16, 0.9)
    for k in range(4): c.rectangle(-20 + k * 56, bt + 18, 42, 36); c.fill()
    for i, (a, b) in enumerate(TB):
        trestle(c, a, b, gy, ttop, tip=(tip if i == 1 else 0.0))
    dx0 = 760; dtop = gy - 80
    c.set_source_rgb(*WOOD); c.rectangle(dx0, dtop - 7, W - dx0 + 40, 14); c.fill()
    c.set_source_rgb(*WOOD_D); c.set_line_width(6)
    for x in (790, 900, 1010, 1120, 1230): c.move_to(x, dtop + 7); c.line_to(x, gy); c.stroke()
    for q in range(5):
        fig(c, 1000 + q * 50, dtop - 7, 120, breathe(STAND, t + q), -1, rim=FOLK, rimw=0.5)
    fig(c, 60, bt, 120, STAND, 1, rim=FOLK, rimw=0.5); fig(c, 150, bt, 115, WAVE, 1, rim=FOLK, rimw=0.5)
    hero(c, 900, dtop - 7, 160, P(lean=0.2, a1=(1.6, 0.4), a2=(1.3, 0.5)), -1, t)
    dog(c, 960, dtop - 7, 54, -1, t, "growl" if eyes_k > 0.3 else "stand")
    ly = gy - depth * 180
    # Teo
    if teo_in <= 0:
        x = lerp(300, 470, teo_k); y = ttop - 7 - 20 * abs(math.sin(teo_k * PI * 2))
        teo(c, x, y, 150, walk(t * 4) if 0 < teo_k < 1 else breathe(STAND, t), 1, t)
    else:
        tx = 520; ty = lerp(gy, ttop + 40, pull) - 0 * teo_in
        teo(c, tx + 220 * ease(pull), lerp(gy - 2, dtop - 7, ease(pull)), 150, ARMSUP if pull < 0.6 else STAND, 1, t)
    if rosa_reach > 0:
        rx = 790
        j = fig(c, rx + 70, dtop - 10, 140, P(lean=1.45, l1=(0.1, 0.05), l2=(-0.1, 0.05), a1=(1.6 + 1.2 * rosa_reach, 0.1), a2=(1.0, 0.5)), -1, rim=ROSA_RIM, rimw=0.85)
    if eyes_k > 0:
        for i, ex in enumerate((300, 380, 650, 700)):
            tx_ = lerp(ex, 520 + (i - 1.5) * 50, eyes_k * (1 - pull))
            under_eyes(c, tx_, ly + 40 + (i % 2) * 18, 14, t, 1.0, 800 + i, 0.6)
    split_holes(c, t, ly, 1.0, [(dx0 - 2, W + 60)], y1=gy + 2, seed=27)

def s_chain(c, t, d, K): chain(c, t, d, teo_k=0.0, eyes_k=0.0)
def s_chain_walk(c, t, d, K): chain(c, t, d, teo_k=seg(t, 0.3, d), eyes_k=0.0)
def s_chain_tip(c, t, d, K):
    k = seg(t, 0.2, 1.0)
    if k < 1: chain(c, t, d, teo_k=1.0, tip=0.35 * k)
    else: chain(c, t, d, teo_in=1.0, tip=0.6, eyes_k=0.1)
    if 0.9 < t < 1.6: ripples(c, 520, 640 - 0.5 * 180, t, 1.0, a=0.7, sy=0.2, max_r=140)
def s_chain_eyes(c, t, d, K): chain(c, t, d, teo_in=1.0, tip=0.6, eyes_k=lerp(0.1, 0.7, seg(t, 0, d)))
def s_chain_reach(c, t, d, K): chain(c, t, d, teo_in=1.0, tip=0.6, eyes_k=0.75, rosa_reach=seg(t, 0.3, 1.2))
def s_chain_pull(c, t, d, K): chain(c, t, d, teo_in=1.0, tip=0.6, eyes_k=0.8, rosa_reach=1.0, pull=seg(t, 0.4, d - 0.6))

def arm_close(c, t, d, grip=0.0, pull=0.0, eyes=1.0):
    c.set_source_rgb(0.05, 0.05, 0.08); c.paint()
    glow(c, 640, 150, 600, SODIUM, 0.25)
    ly = 300
    c.set_source_rgb(*WOOD); c.rectangle(-20, ly - 120, W + 40, 40); c.fill()
    c.set_source_rgba(0, 0, 0, 0.3); c.rectangle(-20, ly - 84, W + 40, 4); c.fill()
    hy = lerp(560, 520, grip) - 260 * ease(pull)
    # Teo's small hand reaching up
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(*TEO_RIM, 0.8); c.set_line_width(26); c.move_to(700, H + 40); c.line_to(660, hy + 20); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(22); c.move_to(700, H + 40); c.line_to(660, hy + 20); c.stroke()
    c.arc(660, hy + 14, 20, 0, 2 * PI); c.fill()
    # Rosa's arm from the deck down through the line
    ax = lerp(560, 650, grip)
    c.set_source_rgba(*ROSA_RIM, 0.9); c.set_line_width(48); c.move_to(300, ly - 100); c.line_to(ax, hy - 14); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(42); c.move_to(300, ly - 100); c.line_to(ax, hy - 14); c.stroke()
    c.arc(ax, hy - 14, 30, 0, 2 * PI); c.fill()
    if eyes > 0:
        for i, (ex, ey) in enumerate([(300, 560), (980, 520), (860, 640), (420, 660)]):
            ex2 = lerp(ex, 660 + (ex - 660) * 0.45, eyes)
            under_eyes(c, ex2, ey + 30 * pull, 30, t, 1.0 - pull * 0.6, 900 + i, 0.7)
    split(c, t, ly, 1.0, y1=H + 50, seed=28)

def s_arm(c, t, d, K): arm_close(c, t, d, grip=seg(t, 0.6, 1.6), eyes=lerp(0.3, 0.8, seg(t, 0, d)))
def s_arm_pull(c, t, d, K): arm_close(c, t, d, grip=1.0, pull=seg(t, 0.5, d - 0.4), eyes=0.85)

# ---------------- dawn ----------------
def s_island(c, t, d, K): summit(c, t, depth=0.5, deck=1.0, crowd="deck", you_on="deck", bus_people=False, deck_full=True)
def s_island_close(c, t, d, K): summit(c, t, depth=lerp(0.45, 0.55, seg(t, 0, d)), deck=1.0, crowd="deck", you_on="deck", bus_people=False, deck_full=True)
def s_dawn(c, t, d, K): summit(c, t, depth=0.8, deck=1.0, crowd="deck", you_on="deck", bus_people=False, deck_full=True, mood="dawn", light=0.3, eyes=0.7)
def s_dawn_gauge(c, t, d, K): gauge_close(c, t, 0.4 + 0.004 * math.sin(t), bg="night", label=False, line_y=330)
def s_gauge_20(c, t, d, K): gauge_close(c, t, lerp(0.1, 0.2, seg(t, 0.4, 1.4)), bg="night", label=False, line_y=lerp(560, 520, seg(t, 0.4, 1.4)))

def townhall(c, t, d, lamp=0.0, eyes=1.0):
    # the bottom of the hill at dawn, under the invisible lake
    dsky(c, t, "day"); c.set_source_rgba(0.5, 0.4, 0.5, 0.25); c.paint()
    far_hills(c, 330, "day", 8.0)
    gy = 640
    c.set_source_rgb(0.62, 0.52, 0.4); c.rectangle(-20, gy, W + 40, 100); c.fill()
    wc = (0.7, 0.6, 0.46)
    c.set_source_rgb(*wc); c.rectangle(340, 250, 600, 390); c.fill()
    c.move_to(320, 250); c.line_to(640, 150); c.line_to(960, 250); c.close_path(); c.fill()
    c.set_source_rgb(*mixc(wc, (1, 1, 1), 0.25))
    for k in range(6): c.rectangle(370 + k * 104, 300, 24, 340); c.fill()
    c.set_source_rgb(0.95, 0.93, 0.85); c.arc(640, 205, 34, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(4); c.move_to(640, 205); c.line_to(640, 182); c.stroke(); c.move_to(640, 205); c.line_to(656, 210); c.stroke()
    text(c, "TOWN HALL", 640, 285, 22, (0.3, 0.22, 0.15), 0.9, shadow=False, spacing=6)
    wins = [(420, 330), (530, 330), (730, 330), (840, 330), (420, 470), (840, 470)]
    for i, (wx, wy) in enumerate(wins):
        lit = (i == 3) and lamp > 0
        c.set_source_rgb(0.05, 0.05, 0.07); c.rectangle(wx - 26, wy, 52, 80); c.fill()
        if lit:
            glow(c, wx, wy + 40, 90, (1, 0.85, 0.5), 0.7 * lamp)
            c.set_source_rgba(1, 0.8, 0.45, 0.85 * lamp); c.rectangle(wx - 22, wy + 4, 44, 72); c.fill()
            c.set_source_rgba(0.2, 0.15, 0.1, lamp); c.move_to(wx - 10, wy + 70); c.line_to(wx, wy + 40); c.line_to(wx + 10, wy + 46); c.stroke()
        elif eyes > 0:
            under_eyes(c, wx + 4 * math.sin(t + i), wy + 34, 14, t, eyes * clamp(eyes * 2 - i * 0.15), 950 + i, 0.0)
    c.set_source_rgb(0.25, 0.18, 0.12); c.rectangle(600, 540, 80, 100); c.fill()
    for k in range(4):
        c.set_source_rgb(*mixc(wc, (0, 0, 0), 0.1 * k)); c.rectangle(560 - k * 20, gy - 8 + k * 0, 160 + k * 40, 8); c.fill()
    split(c, t, 60, 1.8, y1=H + 40, seed=29)

def s_townhall(c, t, d, K): townhall(c, t, d, lamp=0.0, eyes=seg(t, 0.5, 2.0))
def s_townhall_lamp(c, t, d, K): townhall(c, t, d, lamp=seg(t, 1.0, 1.8), eyes=1.0)

def s_end(c, t, d, K):
    end_card(c, t, d, "WOULD YOU HAVE REACHED IN FOR TEO?", "NEXT: EPISODE 23", "THE TOWN HALL")

# ---------------- beats ----------------
BEATS = [
    # ---- COLD OPEN ----
    B(s_c1, "The highest point in Dryden is four hundred and twelve metres. At three in the morning, the water is four hundred and twelve and a half.",
      fadein=0.6, mus="dread", amb=AMB_HILL, chapter="Dryden hill", hud=dict(depth="0.5 M", clock="3:04 AM"), cam=dict(z=(1.0, 1.08), c0=(640, 470))),
    B(s_c2, "Six hundred people are standing on anything they can find. Car roofs. Picnic tables. The roof of the school bus.", cam=dict(z=(1.08, 1.0), c0=(400, 470))),
    B(s_c3, "A little boy drops his lantern. It doesn't hit the grass. It floats.", sfx=[(0.6, "plop", dict(g=0.4))], cam=dict(z=(1.15, 1.3), c0=(600, 500))),
    B(s_c4, "And underneath it, between six hundred pairs of feet, red eyes swim through the grass.", sfx=[(0.4, "eyes", dict(g=0.5))], min=4.6,
      cam=dict(z=(1.3, 1.4), c0=(580, 540))),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=123.5))]),
    # ---- MIDNIGHT ----
    B(s_grass, "Three hours earlier. Midnight. The needle on June's gauge has just moved, and Radar is standing on three legs.",
      chapter="Midnight", mus="tension", amb=AMB_HILL, hud=dict(depth="0.1 M", clock="12:00 AM"), sfx=[(0.5, "growl", dict(dur=2.2, g=0.35))]),
    B(s_grass, "Around your shoes, in the dry grass, the eyes are small. There isn't much room for them yet. Ten centimetres.", cam=dict(z=(1.0, 1.15), c0=(640, 560))),
    B(s_rosa, [("ROSA", "Everybody up! On something! Anything! Now!")], lead=0.3),
    B(s_grass_up, "And Dryden, which has never taken an order from anyone, does exactly what Rosa says.", sfx=[(0.6, "steps", dict(dur=2.5, rate=5, g=0.35))]),
    B(s_sum_climb, "Rosa ran the hardware shop for thirty one years. Every person on this hill owes her money, or a favour, or both.",
      sfx=[(0.3, "woodthud", dict(g=0.3)), (1.4, "woodthud", dict(g=0.25))]),
    B(s_sum_things, "Up onto the cars. The tables from the summer fair. The roof of the school bus. You lift Radar onto the roof of Vane's car, and June climbs up after him with the gauge.",
      hud=dict(depth="0.2 M", clock="12:55 AM"), cam=dict(z=(1.2, 1.4), c0=(760, 470))),
    B(s_gauge_20, "June times it. One hour, ten centimetres. Steady as a clock.", sfx=[(0.6, "tick", dict(g=0.3))]),
    B(s_june_close, [("JUNE", "If it keeps going like this, by sunrise it's at our waists. By tomorrow night, it's over the cars.")], lead=0.4),
    B(s_sum_rise, "And the deeper it gets, the bigger the eyes get. There's more room for them now.", sfx=[(0.5, "eyes", dict(g=0.35))], mus="dread"),
    # ---- THE TOWER ----
    B(s_radio, [("HALE_R", "June. Talk to me. What's the highest thing you've got up there?")], lead=0.4, chapter="The tower", mus="mystery",
      sfx=[(0.1, "static", dict(dur=3, g=0.06))]),
    B(s_june_close, [("JUNE", "The water tower. The catwalk holds forty people. Maybe fifty, if they like each other.")], lead=0.4),
    B(s_tower, "The tank has been empty for thirty years. It's the only thing on the hill that's taller than tomorrow.", cam=dict(z=(1.0, 1.15), c0=(640, 300))),
    B(s_tower, "Forty places. Six hundred people. Somebody has to choose, and everybody is looking at Rosa."),
    B(s_rosa_l, [("ROSA", "Nobody goes up that tower. Not until everybody can.")], lead=0.4, mus="tender"),
    B(s_rosa, [("ROSA", "Mrs Pell, put the baby down, she's fine. She's on a table.")], lead=0.4),
    # ---- THE BANDSTAND ----
    B(s_sum_band, "That's when you notice the bandstand.", chapter="The bandstand", mus="mystery", hud=dict(depth="0.25 M", clock="1:20 AM"), min=3.0),
    B(s_sum_band, "Everywhere else, the line is at your shins. But around the bandstand, it bends. Like water around a glass.",
      cam=dict(z=(1.0, 1.5), c0=(480, 500))),
    B(s_sum_radar, "Radar sees it too. He jumps from the car to a table, from the table to the step, and sits down in the middle of the bandstand floor.",
      sfx=[(0.8, "woodthud", dict(g=0.25)), (2.4, "woodthud", dict(g=0.25))], cam=dict(z=(1.2, 1.35), c0=(600, 500))),
    B(s_band, "The floor is dry. Bone dry. The invisible lake goes all the way round it, and stops at the edge, and doesn't come in.",
      sfx=[(0.3, "bubbles", dict(dur=2.0, g=0.15))]),
    B(s_band, "Radar looks at you like he's been waiting for you to catch up.", cam=dict(z=(1.0, 1.25), c0=(640, 520))),
    B(s_rosa_l, [("ROSA", "June's father built that bandstand. The summer she was born. He never let me forget it.")], lead=0.4, mus="tender"),
    B(s_june_close, [("JUNE", "Mom. Last week, in the kitchen. When the line was up to your chest. Was the sunroom wet?")], lead=0.4),
    B(s_rosa, [("ROSA", "No. That's where I sat all week, with my tea. That's how I knew I wasn't going mad.")], lead=0.4),
    B(s_sunroom, "The sunroom. Glass walls, tomato plants. Her father built that too, the year June went to school.",
      sfx=[(0.4, "bubbles", dict(dur=1.5, g=0.12))], amb=AMB_IN),
    B(s_sunroom, "In the kitchen, the line was at Rosa's chest. One step through the sunroom door... and it simply wasn't there.", cam=dict(z=(1.0, 1.25), c0=(770, 470))),
    B(s_june_close, [("JUNE", "Hale. Put Edmund on.")], lead=0.4, min=2.6, amb=AMB_HILL),
    # ---- THE DRAWING ----
    B(s_radio, [("EDMUND_R", "I'm here, June. I have the drawings on Tom's kitchen table.")], lead=0.4, chapter="The drawing", mus="mystery",
      sfx=[(0.1, "static", dict(dur=3, g=0.06))]),
    B(s_june_close, [("JUNE", "Is there a bandstand on your plan? On the top of the hill?")], lead=0.4),
    B(s_radio, [("EDMUND_R", "No. There's a water tower. A chapel. Nothing else. We drew that plan fifty years ago.")], lead=0.4),
    B(s_plan_hill, "On sheet three of the Dryden Valley Scheme, the top of the hill is a little island in a blue lake. The water tower. The chapel.",
      sfx=[(0.5, "sting", dict(g=0.12))]),
    B(s_plan_hill, "No bandstand. No sunroom. Nothing anyone built in this town after the day it was drawn.", cam=dict(z=(1.0, 1.25), c0=(560, 400))),
    B(s_june_close, [("JUNE", "It isn't a lake. It's a drawing of a lake. And it only fills what was drawn.")], lead=0.4),
    B(s_band_june, "Rule two. Learned from a dog and a bandstand and a pot of tea.", plate=("DRYDEN RULE 2", "IF IT'S NOT ON THE PLAN, IT STAYS DRY", "rule", 4.2),
      min=5.4, sfx=[(0.2, "sting", dict(g=0.2))]),
    B(s_radio, [("HALE_R", "So you don't need higher ground, love. You need newer ground.")], lead=0.4, mus="hope"),
    B(s_radio, [("EDMUND_R", "Anything you build tonight, I never drew.")], lead=0.5),
    # ---- THE ISLAND ----
    B(s_rosa_l, [("ROSA", "Right. Who's got wood?")], lead=0.3, min=2.6, chapter="The island"),
    B(s_sum_band, "Dryden has no water. But it does have the summer fair. Forty trestle tables. A stage. Two hundred folding chairs.",
      mus="tension", hud=dict(depth="0.3 M", clock="1:45 AM"), cam=dict(z=(1.0, 1.1), c0=(640, 440))),
    B(s_sum_band, "And a woman who knows where every hammer in town is. Most of them are in the boots of cars that never gave them back."),
    B(s_build, "They build out from the bandstand. Table tops for a floor. Chair legs. The fence from the fair. Every board passes through Rosa's hands.",
      sfx=[(0.6, "woodthud", dict(g=0.3)), (2.4, "woodthud", dict(g=0.3)), (4.2, "woodthud", dict(g=0.3))]),
    B(s_board, "And every time a new board goes down, the water slides away from it. Like it's been told to move.",
      sfx=[(1.9, "woodthud", dict(g=0.45)), (2.0, "bubbles", dict(dur=1.4, g=0.2))], min=4.4),
    B(s_build2, "June shouts measurements. You carry. Radar supervises from the dry floor and barks at anybody who drops a nail.",
      hud=dict(depth="0.35 M", clock="2:30 AM"), sfx=[(0.8, "bark", dict(g=0.25)), (2.0, "woodthud", dict(g=0.3))]),
    B(s_island_close, "One hundred people on the deck. Two hundred. Three hundred. They walk across the tables in a line, one at a time, and step on.",
      cam=dict(z=(1.0, 1.15), c0=(450, 480))),
    B(s_build3, "But the boards are running out, and the line is at your knees, and the people on the school bus are last.", hud=dict(depth="0.45 M", clock="3:10 AM")),
    # ---- TEO ----
    B(s_chain, "From the bus to the deck there's a chain of three tables. A step, a step, a step. Then the deck.", chapter="Teo", hud=dict(depth="0.5 M", clock="3:22 AM")),
    B(s_chain_walk, "A little boy called Teo goes across first, because he's six and he's not afraid of anything.", sfx=[(0.3, "steps", dict(dur=2, rate=4, kind="wood", g=0.3))]),
    B(s_chain_tip, "The middle table tips.", sfx=[(0.3, "woodthud", dict(g=0.6)), (0.95, "splash", dict(size=0.5, g=0.4))], min=3.0, mus="panic",
      shake=[(0.95, 6, 0.5)]),
    B(s_chain_eyes, "He doesn't go under. He's standing in it, up to his chest, in water that isn't there. And every eye in the grass turns toward him.",
      sfx=[(0.5, "eyes", dict(g=0.5)), (0.2, "heart", dict(dur=6, bpm=120, g=0.4))]),
    B(s_chain_eyes, [("TEO", "It's cold! Mum, it's really cold!")], lead=0.3),
    B(s_chain_eyes, "You can't go in after him. Not anymore. You're thirty seven degrees. The water would take you as fast as it takes anyone."),
    B(s_chain_reach, "Rosa doesn't think about it. She lies down flat on the deck and reaches into the lake, all the way to her shoulder.",
      sfx=[(1.0, "bubbles", dict(dur=1.6, g=0.25))]),
    B(s_arm, "For a week she's done the washing up with her elbows in the air. Tonight she puts her whole arm in.", sfx=[(0.6, "plop", dict(g=0.3))]),
    B(s_arm_pull, "She gets his collar. And she pulls.", min=4.2, sfx=[(0.6, "surge", dict(dur=2.5, g=0.35)), (2.2, "woodthud", dict(g=0.4))],
      shake=[(0.6, 4, 1.0)]),
    B(s_chain_pull, "Teo comes up out of the line like a cork. Bone dry. Shivering. The eyes close round the place where he was, and find nothing.",
      sfx=[(1.0, "whimper", dict(g=0.25))]),
    B(s_rosa, [("ROSA", "Your mother still owes me for a hosepipe.")], lead=0.4, mus="hope"),
    B(s_rosa_cold, "Rosa's arm comes out dry. Not a drop on it. And as cold as the bottom of a lake.", mus="tender"),
    B(s_june_close, [("JUNE", "Mom.")], lead=0.5, min=2.2),
    B(s_rosa_cold, [("ROSA", "It's only cold, June. I'll put it in my armpit.")], lead=0.4),
    B(s_island, "The last person off the bus is the driver. The last ones onto the deck are you and Radar. Then the line closes in around the edges. And stops.",
      hud=dict(depth="0.5 M", clock="3:40 AM"), cam=dict(z=(1.0, 1.1), c0=(500, 470))),
    # ---- DAWN ----
    B(s_island_close, "Six hundred people. On a floor made of fair tables. On top of a hill. In the middle of a lake.", chapter="Dawn", mus="night"),
    B(s_island_close, "All night, the eyes circle the edge of the deck. All night, they can't come up. The water doesn't know the deck is there.",
      sfx=[(0.6, "eyes", dict(g=0.25))]),
    B(s_dawn_gauge, [("ROSA", "What does it say now?")], lead=0.4),
    B(s_june_close, [("JUNE", "Forty centimetres over the hilltop. Still rising.")], lead=0.4),
    B(s_rosa, [("ROSA", "Then we'll build higher. Show me how.")], lead=0.4),
    B(s_june_close, [("JUNE", "You believe the gauge now?")], lead=0.4, min=2.6),
    B(s_rosa_l, [("ROSA", "I believe you. The gauge can get in line.")], lead=0.4),
    B(s_dawn, "At sunrise, the line stops climbing. It always does. Everything on the hill is standing in it now. The cars. The bus. The tables. Everything except the deck.",
      hud=dict(depth="0.8 M", clock="6:12 AM"), mus="hope", amb=AMB_TOWN),
    B(s_dawn, "Teo is asleep against Radar. Radar is pretending not to notice.", cam=dict(z=(1.2, 1.4), c0=(560, 520))),
    # ---- TOP WATER LEVEL ----
    B(s_radio, [("EDMUND_R", "June. That island buys you a day. Perhaps two. Then the lake goes over it.")], lead=0.4, chapter="Top water level", mus="mystery",
      sfx=[(0.1, "static", dict(dur=3, g=0.06))]),
    B(s_plan_spill, "Edmund holds the drawing up to the light. A spillway, drawn in pencil on the far ridge. Stamped, not approved. Never built.",
      sfx=[(0.4, "sting", dict(g=0.15))]),
    B(s_radio, [("EDMUND_R", "The lake has no way out. It will fill to the top of the dam. Four hundred and twenty metres.")], lead=0.4),
    B(s_june_close, [("JUNE", "Eight metres over our heads. Then we change the drawing.")], lead=0.4, mus="dread"),
    B(s_radio, [("EDMUND_R", "Only the original. The one with the town's stamp on it. A copy won't do.")], lead=0.4),
    B(s_june_close, [("JUNE", "Where is it?")], lead=0.5, min=2.4),
    B(s_radio, [("EDMUND_R", "Where we left it. In the town hall.")], lead=0.6, min=3.6),
    B(s_townhall, "The town hall is at the very bottom of the hill. Under seven metres of water that nobody can see.", hud=dict(depth="7.2 M", clock="6:30 AM"),
      cam=dict(z=(1.0, 1.1), c0=(640, 380)), sfx=[(0.6, "eyes", dict(g=0.4))]),
    B(s_townhall, "Red eyes in every window. Except one.", min=3.6, cam=dict(z=(1.1, 1.25), c0=(760, 380))),
    B(s_townhall_lamp, "On the second floor, at the bottom of the lake, somebody has switched on a desk lamp.", min=6.0, mus="dread",
      cam=dict(z=(1.25, 1.6), c0=(840, 370)), sfx=[(1.0, "click", dict(g=0.3)), (1.4, "sting", dict(g=0.3))], fadeout=0.8),
    B(s_end, "Next time. The town hall.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=123.5))], fadeout=1.0, cap=False),
]

# ---------------- thumbnails ----------------
def thumb1(c):
    t = 2.0
    c.save(); c.translate(640, 360); c.scale(1.18, 1.18); c.translate(-560, -420)
    summit(c, t, depth=0.55, deck=1.0, crowd="deck", you_on="deck", bus_people=False, deck_full=True, eyes=1.0)
    for i, (ex, ey) in enumerate([(120, 590), (760, 600), (900, 585)]):
        under_eyes(c, ex, ey, 22, t, 1.0, 210 + i, 0.6)
    c.restore()
    vignette(c, 0.45)
    text(c, "ISLAND BY", 640, 112, 88, WHITE, 1.0)
    text(c, "SUNRISE", 640, 210, 100, TEAL, 1.0)
    _depth_badge(c, 1110, 640, "0.5 M", 0.9)

def thumb2(c):
    t = 1.6
    arm_close(c, t, 2.0, grip=1.0, pull=0.0, eyes=0.9)
    vignette(c, 0.35)
    text(c, "DON'T LET", 640, 100, 84, WHITE, 1.0)
    text(c, "HIM SINK", 640, 190, 84, TEAL, 1.0)

def thumb3(c):
    t = 2.0
    c.save(); c.translate(640, 360); c.scale(1.2, 1.2); c.translate(-640, -380)
    band_close(c, t, 2.0)
    c.restore()
    vignette(c, 0.4)
    text(c, "THE ONLY DRY", 640, 96, 76, WHITE, 1.0)
    text(c, "FLOOR LEFT", 640, 180, 76, TEAL, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

TITLE_ALTS = ["The Water Rises Ten Centimetres An Hour", "Top Water Level | The Waterline Season 5"]
DESC = """At midnight, the invisible lake reached the top of the hill. Six hundred people had nowhere higher to go.

So they built somewhere. Out of the summer fair, one table at a time, before the water reached their waists.

Would you have reached in for Teo? Tell us in the comments.

The Waterline, Season 5, Episode 2.

#stickman #animation #thewaterline"""
TAGS = ["stickman animation", "stickman story", "the waterline", "invisible flood", "flood survival story", "stick figure animation",
        "dark survival story", "animated mystery", "what if animation", "the waterline season 5", "build an island"]
PINNED = "The bandstand stayed dry because it isn't on the 50-year-old plan. Who do you think switched on the lamp in the drowned town hall?"

def package(chapters, total):
    return f"""# THE WATERLINE — Season 5, Episode 2 (Ep 22) — YouTube package

## Title (pick one)
1. {EP['title']} ({len(EP['title'])} chars)  <- recommended
2. {TITLE_ALTS[0]}
3. {TITLE_ALTS[1]}

## Description
{DESC}

## Tags
{", ".join(TAGS)}

## Pinned comment
{PINNED}

## Thumbnails
- thumb1: the deck island on the hilltop at night, crowd on it, red eyes below the waterline split, depth badge. Text "ISLAND BY / SUNRISE".
- thumb2: Rosa's arm reaching down through the waterline to Teo's hand, red eyes closing in. Text "DON'T LET / HIM SINK".
- thumb3: Radar alone on the dry bandstand floor, the lake bending round it. Text "THE ONLY DRY / FLOOR LEFT".

- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
