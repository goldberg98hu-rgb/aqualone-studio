# THE WATERLINE - Season 5, Episode 23: "The Town Hall"
# Continues Ep 22's hook: a desk lamp switched on in the drowned town hall, 7 m under the invisible lake.
# New set pieces: a raffle-prize garden shed on hot-dog-cart wheels used as a diving bell (Rule 2: new = dry);
# Hill Street under 7 m of water; docking dry room to dry room; the whole hill lights up as a decoy;
# 600 people haul the shed back up on a rope. New character: ABEL QUILL, town clerk, 84.
# DRYDEN RULE 3: THEY COME TO THE LIGHT.
# (Foreshadowed twice: the eyes gather under the deck lanterns at dawn; every town hall window faces Quill's lamp.)
# Hook: the spillway that would save the hill pours the lake onto Lower Dryden, the village the leavers built.
from common import *
from core import B
from ep05 import june, JUNE_RIM
from ep07 import s_radio
from ep09 import s_june_close, SODIUM
from ep21 import (split, dsky, far_hills, rosa, gauge_close, rosa_close, dry_street, GY, BP,
                  TEAL, TEAL_D, ROSA_RIM, AMB_TOWN, AMB_IN, AMB_LINE, _depth_badge)
from ep22 import summit, townhall, plank, SG, WOOD, WOOD_D, FOLK, AMB_HILL

EP = dict(num=23, file="WL23_TheTownHall", title="I Walked Down A Street Seven Metres Underwater", card="THE TOWN HALL")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "HALE_R": ("bm_george", 0.92, "radio", "HALE (RADIO)"),
          "EDMUND_R": ("bm_daniel", 0.84, "radio", "EDMUND (RADIO)"), "ROSA": ("af_sarah", 0.9, "narrator", "ROSA"),
          "QUILL": ("bm_fable", 0.86, "narrator", "MR QUILL")}

QUILL_RIM = (0.72, 0.8, 0.52)
CARDIGAN = (0.4, 0.43, 0.28)
PINE = (0.78, 0.62, 0.4)
PINE_D = (0.6, 0.45, 0.28)
AMB_DEEP = dict(deep=0.8, wind=0.0, water=0.0, room=0.3)

def quill(c, x, gy, s, pose, face=1, t=0.0):
    j = fig(c, x, gy, s, pose, face, rim=QUILL_RIM, rimw=0.7, glasses=True)
    nx, ny = j["neck"]; px, py = j["hip"]
    c.set_source_rgba(*CARDIGAN, 1)
    c.move_to(nx - s * 0.1, ny); c.line_to(nx + s * 0.1, ny); c.line_to(px + s * 0.12, py + s * 0.03); c.line_to(px - s * 0.12, py + s * 0.03); c.close_path(); c.fill()
    return j

# ---------------- the dry shed ----------------
def shed(c, x, gy, s, t, people=True, torch=0.0, quill_in=False, label=True):
    """Raffle-prize garden shed on hot-dog-cart wheels. Returns its outline polygon (the dry pocket)."""
    w = 200 * s; h = 150 * s; base = gy - 30 * s; top = base - h; x0 = x - w / 2; x1 = x + w / 2
    for wx in (x - 62 * s, x + 62 * s):
        c.set_source_rgb(0.05, 0.05, 0.06); c.arc(wx, gy - 15 * s, 15 * s, 0, 2 * PI); c.fill()
        c.set_source_rgb(0.5, 0.5, 0.52); c.arc(wx, gy - 15 * s, 5 * s, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.75, 0.2, 0.15); c.rectangle(x0 - 6 * s, base, w + 12 * s, 10 * s); c.fill()
    c.set_source_rgb(*PINE); c.rectangle(x0, top, w, h); c.fill()
    c.set_source_rgba(*PINE_D, 0.8); c.set_line_width(max(1, 2 * s))
    for k in range(1, 9): c.move_to(x0, top + k * h / 9); c.line_to(x1, top + k * h / 9); c.stroke()
    c.set_source_rgb(0.32, 0.24, 0.18)
    c.move_to(x0 - 14 * s, top + 2); c.line_to(x, top - 44 * s); c.line_to(x1 + 14 * s, top + 2); c.close_path(); c.fill()
    # window
    wx0, wy0, ww, wh = x - 46 * s, top + 26 * s, 92 * s, 56 * s
    c.set_source_rgb(0.22, 0.18, 0.13); c.rectangle(wx0, wy0, ww, wh); c.fill()
    if torch > 0: glow(c, x, wy0 + wh / 2, 90 * s, (1, 0.95, 0.8), 0.7 * torch)
    if people:
        c.save(); c.rectangle(wx0, wy0, ww, wh); c.clip()
        hero(c, x + 24 * s, wy0 + wh * 2.0, 150 * s, STAND, -1, t)
        june(c, x - 22 * s, wy0 + wh * 2.0, 145 * s, STAND, 1, t, tablet=False)
        if quill_in: quill(c, x, wy0 + wh * 2.3, 140 * s, STAND, 1, t)
        c.restore()
    c.set_source_rgb(0.4, 0.3, 0.2); c.set_line_width(max(1, 4 * s)); c.rectangle(wx0, wy0, ww, wh); c.stroke()
    c.move_to(x, wy0); c.line_to(x, wy0 + wh); c.stroke()
    if label: text(c, "DRYDEN", x, top + h - 18 * s, 18 * s, (0.95, 0.95, 0.9), 0.85, shadow=False, spacing=3)
    return [(x0 - 16 * s, gy + 2), (x0 - 16 * s, top), (x, top - 48 * s), (x1 + 16 * s, top), (x1 + 16 * s, gy + 2)]

def split_cut(c, t, ly, polys, y1=H + 300, seed=0, edge=1.0):
    """The invisible lake with dry pockets of any shape (polygons) cut out of it, edged like glass."""
    c.save()
    c.rectangle(-400, -400, W + 800, H + 800)
    for pts in polys:
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
    split(c, t, ly, 1.0, y1=y1, seed=seed)
    c.restore()
    if edge <= 0: return
    for pts in polys:
        for lw, col, a in ((10, TEAL, 0.14), (2, (0.75, 1, 1), 0.55)):
            c.set_source_rgba(*col, a * edge); c.set_line_width(lw)
            c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            c.close_path(); c.stroke()

def bicycle(c, x, y, s, ang, a=0.8):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgba(0.08, 0.08, 0.1, a); c.set_line_width(3 * s)
    for wx in (-30, 30): c.arc(wx * s, 0, 18 * s, 0, 2 * PI); c.stroke()
    c.move_to(-30 * s, 0); c.line_to(-5 * s, -26 * s); c.line_to(18 * s, -26 * s); c.line_to(30 * s, 0); c.stroke()
    c.move_to(-5 * s, -26 * s); c.line_to(0, 0); c.line_to(18 * s, -26 * s); c.stroke()
    c.restore()

def shirt(c, x, y, s, ang, col):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgba(*col, 0.75)
    c.move_to(-20 * s, -18 * s); c.line_to(-34 * s, -6 * s); c.line_to(-26 * s, 4 * s); c.line_to(-16 * s, -2 * s); c.line_to(-16 * s, 24 * s)
    c.line_to(16 * s, 24 * s); c.line_to(16 * s, -2 * s); c.line_to(26 * s, 4 * s); c.line_to(34 * s, -6 * s); c.line_to(20 * s, -18 * s); c.close_path(); c.fill()
    c.restore()

STREET_EYES = [(150, 520), (260, 430), (430, 560), (520, 300), (980, 470), (1100, 560), (1180, 380), (760, 250), (60, 350), (1050, 250), (330, 230), (880, 330)]
def under_street(c, t, shed_x=640, eyes_k=0.0, gather=0.0, rise=0.0, torch=0.0, floaters=True, quill_in=False, decoy=None):
    """Hill Street, 7 m under the invisible lake. Downhill = left. rise sends the eyes up the hill (up-right)."""
    dry_street(c, t, "day", ly=-300, sk=0.0)
    c.set_source_rgba(0.02, 0.2, 0.24, 0.42); c.paint()
    if floaters:
        bicycle(c, 330 + 12 * math.sin(t * 0.3), 380 + 8 * math.sin(t * 0.5), 1.1, 0.25 + 0.05 * math.sin(t * 0.4))
        for i, (sx, sy, col) in enumerate([(820, 190, (0.8, 0.8, 0.85)), (900, 230, (0.75, 0.4, 0.35)), (980, 205, (0.4, 0.55, 0.75))]):
            shirt(c, sx + 10 * math.sin(t * 0.4 + i), sy + 6 * math.sin(t * 0.6 + i), 1.0, 0.2 * math.sin(t * 0.5 + i), col)
        c.set_source_rgba(0.1, 0.1, 0.12, 0.6); c.set_line_width(1.5); c.move_to(760, 170); c.curve_to(860, 200, 940, 200, 1040, 180); c.stroke()
    poly = shed(c, shed_x, GY, 0.95, t, torch=torch, quill_in=quill_in)
    wy = GY - 30 * 0.95 - 150 * 0.95 + 26 * 0.95 + 28
    if eyes_k > 0:
        for i, (ex, ey) in enumerate(STREET_EYES):
            if decoy is not None: tx, ty = decoy
            else: tx, ty = shed_x + (i % 2 * 2 - 1) * (115 + (i % 3) * 18), wy + (i % 4 - 1.5) * 34
            x = lerp(ex, tx, ease(gather)) + 400 * ease(rise) + 10 * math.sin(t * 0.4 + i)
            y = lerp(ey, ty, ease(gather)) - 560 * ease(rise)
            under_eyes(c, x, y, 15, t, eyes_k * clamp(eyes_k * 3 - i * 0.12), 1100 + i, 0.5)
    split_cut(c, t, -60, [poly], seed=31)

def s_c1(c, t, d, K): under_street(c, t, shed_x=lerp(980, 700, seg(t, 0, d)), eyes_k=0.6)
def s_c2(c, t, d, K): under_street(c, t, shed_x=700, eyes_k=1.0, gather=seg(t, 0.3, d))

def shed_in(c, t, d, eyes_k=0.5, torch=0.0, quill_in=False, hands=0.0):
    """Inside the shed: new pine, a window onto the green street, eyes at the glass."""
    c.set_source_rgb(*mixc(PINE, (0, 0, 0), 0.35)); c.paint()
    c.set_source_rgba(*PINE_D, 0.7); c.set_line_width(3)
    for k in range(1, 12): c.move_to(0, k * 62); c.line_to(W, k * 62); c.stroke()
    c.set_source_rgb(*mixc(PINE_D, (0, 0, 0), 0.4)); c.rectangle(0, 660, W, 60); c.fill()
    X0, Y0, X1, Y1 = 560, 120, 1080, 440
    c.save(); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.clip()
    vgrad(c, [(0, (0.05, 0.3, 0.32)), (1, (0.01, 0.1, 0.13))])
    c.set_source_rgba(0.02, 0.08, 0.1, 0.8)
    for k, (fx, fw, fh) in enumerate([(540, 160, 210), (720, 140, 160), (880, 220, 240)]): c.rectangle(fx, Y1 - fh, fw, fh); c.fill()
    for i in range(30):
        x = X0 + (i * 71 + t * 9) % (X1 - X0); y = Y0 + (i * 37 - t * 5) % (Y1 - Y0)
        c.set_source_rgba(0.7, 1, 1, 0.25); c.arc(x, y, 1.6, 0, 2 * PI); c.fill()
    n = int(2 + 10 * eyes_k)
    for i in range(n):
        ex = X0 + 50 + ((i * 0.618) % 1) * (X1 - X0 - 100) + 8 * math.sin(t * 0.5 + i)
        ey = Y0 + 70 + ((i * 0.37) % 1) * (Y1 - Y0 - 120)
        s_ = 26 + 16 * (i % 3) + 18 * torch
        under_eyes(c, ex, ey, s_, t, clamp(eyes_k * 2.5 - i * 0.12) * (0.6 + 0.4 * max(torch, 0.5)), 1200 + i, 0.8)
    if hands > 0:
        for i, (hx, hy) in enumerate([(680, 300), (930, 260)]):
            c.set_source_rgba(0.12, 0.2, 0.4, 0.55 * hands)
            c.save(); c.translate(hx, hy); c.scale(1, 1.25); c.arc(0, 0, 32, 0, 2 * PI); c.restore(); c.fill()
            for f in range(4):
                c.save(); c.translate(hx - 24 + f * 16, hy - 40); c.scale(0.35, 1); c.arc(0, 0, 18, 0, 2 * PI); c.restore(); c.fill()
    if torch > 0:
        g = cairo.RadialGradient(820, 300, 10, 820, 300, 320); g.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.35 * torch); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.paint()
    c.restore()
    c.set_source_rgb(0.4, 0.3, 0.2); c.set_line_width(14); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.stroke()
    c.set_line_width(8); c.move_to((X0 + X1) / 2, Y0); c.line_to((X0 + X1) / 2, Y1); c.stroke()
    glow(c, 640, 300, 700, (1, 0.85, 0.6), 0.08)
    j = june(c, 330, 700, 330, P(lean=0.15, a1=(1.2, 0.4), a2=(0.2, 0.2)), 1, t, tablet=False)
    hx, hy = j["head"]
    c.set_source_rgb(0.85, 0.85, 0.8); c.rectangle(hx - 4, hy - 46, 30, 16); c.fill()
    if torch > 0:
        c.save(); c.move_to(hx + 26, hy - 38); c.line_to(X0 + 260, Y0 - 20); c.line_to(X0 + 260, Y1 + 20); c.close_path()
        c.set_source_rgba(1, 0.97, 0.8, 0.2 * torch); c.fill(); c.restore()
        glow(c, hx + 24, hy - 38, 40, (1, 1, 0.9), 0.9 * torch)
    if quill_in:
        quill(c, 820, 700, 230, SIT, -1, t)
        dog(c, 730, 690, 90, 1, t, "sit")
    else:
        dog(c, 520, 700, 100, 1, t, "growl" if eyes_k > 0.4 else "sit")
    hero(c, 1180, 720, 360, P(a1=(0.4, 0.3), a2=(0.1, 0.2)), -1, t)

def s_c3(c, t, d, K): shed_in(c, t, d, eyes_k=lerp(0.2, 0.55, seg(t, 0, d)), hands=seg(t, 1.0, 2.5))
def s_c4(c, t, d, K): shed_in(c, t, d, eyes_k=lerp(0.55, 1.0, seg(t, 0.6, d)), torch=seg(t, 0.4, 0.6), hands=1.0)

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 5  /  EPISODE 3", name=EP["card"])

# ---------------- morning on the island ----------------
def island_m(c, t, mood="dawn", depth=0.8, lan=0.0, cluster=0.0, shed_at=None, shed_build=None, rope=False, pull=0.0,
             lights_all=0.0, people=True, quill_on=False):
    def ex(c_, ly):
        if lan > 0 or lights_all > 0:
            for k, lx in enumerate((190, 690, 330, 560)):
                if k >= 2 and lights_all <= 0: continue
                a = max(lan, lights_all)
                glow(c_, lx, 520, 80, SODIUM, 0.55 * a)
                c_.set_source_rgb(0.2, 0.18, 0.16); c_.rectangle(lx - 8, 518, 16, 20); c_.fill()
                c_.set_source_rgba(1, 0.82, 0.45, a); c_.rectangle(lx - 5, 521, 10, 13); c_.fill()
        if lights_all > 0:
            for i in range(22):
                px = 180 + (i * 0.618 % 1) * 510; py = 470 + (i % 3) * 8
                glow(c_, px, py, 22, (1, 0.95, 0.85), 0.6 * lights_all * clamp(lights_all * 3 - i * 0.08))
            for bx in (760,):
                c_.set_source_rgba(1, 0.95, 0.75, 0.18 * lights_all)
                c_.move_to(bx + 110, 520); c_.line_to(W + 40, 470); c_.line_to(W + 40, 600); c_.close_path(); c_.fill()
        if cluster > 0:
            for i in range(10):
                side = 150 if i % 2 == 0 else 720
                exx = side + (i % 5 - 2) * 12 + 6 * math.sin(t * 0.6 + i)
                under_eyes(c_, exx, 560 + (i % 3) * 14, 12, t, cluster, 1300 + i, 0.5)
        if shed_build is not None:
            k = shed_build
            x = 600
            if k < 0.98:
                for q in range(int(k * 6)): plank(c_, x - 70 + q * 26, 520 - (q % 2) * 6, 90, 10, 1.2 + q * 0.1, PINE)
                c_.set_source_rgb(*PINE); c_.rectangle(x - 55, 540 - 90 * k, 110, 90 * k); c_.fill()
            else:
                shed(c_, x, 540, 0.55, t, people=False)
            text(c_, "1ST PRIZE", x, 420, 14, (1, 0.9, 0.5), 0.8 * (1 - k * 0.5), shadow=False, spacing=2)
        if shed_at is not None:
            sx, sy = shed_at
            shed(c_, sx, sy, 0.55, t, people=False)
        if rope:
            c_.set_source_rgb(0.85, 0.78, 0.55); c_.set_line_width(2.5)
            if pull > 0:
                c_.move_to(-20, 690); c_.curve_to(80, 620, 150, 520, 200, 506); c_.line_to(560, 506); c_.stroke()
            else:
                c_.move_to(shed_at[0] if shed_at else 200, 520); c_.curve_to(300, 525, 420, 525, 470, 520); c_.stroke()
        if pull > 0:
            for q in range(8):
                px = 230 + q * 44 + 6 * math.sin(t * 3 + q) * pull
                pose = P(lean=-0.35, l1=(0.5, 0.3), l2=(-0.5, 0.2), a1=(1.4, 0.1), a2=(1.3, 0.1))
                if q == 0: rosa(c_, px, 540, 78, pose, -1, t, hat=False)
                else: fig(c_, px, 540, 76, pose, -1, rim=FOLK, rimw=0.5)
        if quill_on:
            quill(c_, 520, 540, 82, STAND, 1, t)
    summit(c, t, depth=depth, deck=1.0, crowd="deck" if people else "things", you_on="deck" if shed_build is None and pull <= 0 and not shed_at else None,
           bus_people=False, deck_full=people, mood=mood, light=max(lan, lights_all, 0.2), eyes=0.35 * (1 - lights_all), extra=ex)

def s_isl(c, t, d, K): island_m(c, t, lan=1.0, cluster=0.3)
def s_isl_cluster(c, t, d, K): island_m(c, t, lan=1.0, cluster=lerp(0.3, 1.0, seg(t, 0.4, 2.0)))
def s_isl_out(c, t, d, K): island_m(c, t, lan=1.0 - seg(t, 0.4, 2.2), cluster=1.0 - seg(t, 1.6, d))

# binoculars on the town hall
def binos(c, t, d, z=1.0, sign=0.0, cx=840, cy=370):
    c.save(); c.translate(640, 360); c.scale(z, z); c.translate(-cx, -cy)
    townhall(c, t, d, lamp=1.0, eyes=1.0)
    c.save(); c.rectangle(814, 330, 52, 80); c.clip()
    quill(c, 846, 420, 70, HOLDUP if sign > 0 else STAND, -1, t)
    if sign > 0:
        c.set_source_rgba(0.98, 0.97, 0.92, sign); c.rectangle(818, 340, 40, 24); c.fill()
        text(c, "STILL HERE.", 838, 350, 5.4, (0.1, 0.1, 0.1), sign, shadow=False)
        text(c, "HAVE KETTLE.", 838, 359, 5.4, (0.1, 0.1, 0.1), sign, shadow=False)
    c.restore()
    c.set_source_rgba(*TEAL_D, 0.2); c.rectangle(814, 330, 52, 80); c.fill()
    c.restore()
    # mask: paint black outside the two lenses
    c.push_group(); c.set_source_rgb(0, 0, 0); c.paint()
    c.set_operator(cairo.OPERATOR_CLEAR); c.arc(470, 360, 300, 0, 2 * PI); c.fill(); c.arc(810, 360, 300, 0, 2 * PI); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
    c.set_source_rgba(1, 1, 1, 0.08); c.set_line_width(6); c.arc(470, 360, 296, 0, 2 * PI); c.stroke(); c.arc(810, 360, 296, 0, 2 * PI); c.stroke()

def s_binos_wide(c, t, d, K): binos(c, t, d, z=1.15, cx=640, cy=380)
def s_binos(c, t, d, K): binos(c, t, d, z=lerp(1.15, 3.2, seg(t, 0.3, 2.2)), cx=lerp(640, 840, seg(t, 0.3, 2.2)), cy=lerp(380, 370, seg(t, 0.3, 2.2)))
def s_binos_sign(c, t, d, K): binos(c, t, d, z=lerp(3.2, 4.6, seg(t, 0, d)), sign=seg(t, 0.4, 1.0), cx=840, cy=360)

def s_rosa(c, t, d, K): rosa_close(c, t, d, K, look=(0.4, 0.0), bg="night", hat=False)
def s_rosa_l(c, t, d, K): rosa_close(c, t, d, K, look=(-0.4, 0.1), bg="night", hat=False)
def s_rosa_cold(c, t, d, K):
    rosa_close(c, t, d, K, look=(0.1, 0.3), bg="night", hat=False, fear=0.1)
    c.set_source_rgba(0.6, 0.85, 1.0, 0.18 + 0.08 * math.sin(t * 3)); c.set_line_width(40); c.move_to(780, 760); c.line_to(900, 560); c.stroke()

# ---------------- the shed ----------------
def s_isl_box(c, t, d, K): island_m(c, t, lan=0.0, shed_build=0.0)
def s_isl_build(c, t, d, K): island_m(c, t, lan=0.0, shed_build=seg(t, 0.3, d - 0.3) * 0.97)
def s_isl_built(c, t, d, K): island_m(c, t, lan=0.0, shed_build=1.0)
def s_isl_rope(c, t, d, K): island_m(c, t, lan=0.0, shed_at=(240, 540), rope=True, people=True)

def edge_roll(c, t, d, k=0.0):
    """Side close of the deck edge: the shed rolls off the boards and down into the lake."""
    dsky(c, t, "dusk"); c.set_source_rgba(0.4, 0.3, 0.4, 0.3); c.paint()
    far_hills(c, 380, "dusk", 3.0)
    gy0 = 520
    c.set_source_rgb(0.3, 0.2, 0.22); c.move_to(-20, 700); c.line_to(700, 560); c.line_to(W + 20, 560); c.line_to(W + 20, H + 20); c.line_to(-20, H + 20); c.close_path(); c.fill()
    for q in range(8): plank(c, 760 + q * 70, gy0, 66, 18, 0.0, WOOD if q % 2 else mixc(WOOD, (0, 0, 0), 0.15))
    c.set_source_rgb(*WOOD_D); c.set_line_width(8)
    for x in (780, 900, 1020, 1140, 1260): c.move_to(x, gy0 + 9); c.line_to(x, 560); c.stroke()
    for q in range(5): fig(c, 900 + q * 70, gy0 - 9, 150, ARMSUP if q % 2 else WAVE, -1, rim=FOLK, rimw=0.5)
    kk = ease(k)
    sx = lerp(760, 180, kk); sy = lerp(gy0 - 9, 660, kk) if kk > 0.12 else gy0 - 9
    poly = shed(c, sx, sy, 1.0, t)
    ly = 520
    for i, ex in enumerate((120, 300, 520)):
        under_eyes(c, ex + 10 * math.sin(t + i), 640 + (i % 2) * 20, 16, t, 0.8, 1400 + i, 0.5)
    split_cut(c, t, ly, [poly, [(700, 400), (W + 40, 400), (W + 40, 560), (700, 560)]], y1=H + 40, seed=32)
    if 0.25 < k < 0.6: ripples(c, sx, ly, t, 1.5, a=0.5, sy=0.2, max_r=120)

def s_roll(c, t, d, K): edge_roll(c, t, d, seg(t, 0.8, d - 0.4))

# ---------------- Hill Street ----------------
def s_in_pine(c, t, d, K): shed_in(c, t, d, eyes_k=0.0)
def s_street(c, t, d, K): under_street(c, t, shed_x=lerp(1100, 950, seg(t, 0, d)), eyes_k=0.0)
def s_street2(c, t, d, K): under_street(c, t, shed_x=lerp(950, 820, seg(t, 0, d)), eyes_k=0.0)
def s_street_eyes(c, t, d, K): under_street(c, t, shed_x=lerp(820, 760, seg(t, 0, d)), eyes_k=seg(t, 0.2, 1.6), gather=seg(t, 0.8, d) * 0.7)
def s_in_eyes(c, t, d, K): shed_in(c, t, d, eyes_k=lerp(0.3, 0.6, seg(t, 0, d)))
def s_in_hands(c, t, d, K): shed_in(c, t, d, eyes_k=0.6, hands=seg(t, 0.3, 1.2))
def s_dog_growl(c, t, d, K):
    c.set_source_rgb(*mixc(PINE, (0, 0, 0), 0.4)); c.paint()
    under = (0.05, 0.25, 0.28)
    c.set_source_rgb(*under); c.rectangle(860, 80, 420, 360); c.fill()
    under_eyes(c, 1060, 240, 40, t, 1.0, 1500, 0.7)
    dog_close(c, t, x=560, y=430, s=1.1, mode="growl", look=1)
def s_in_torch(c, t, d, K): shed_in(c, t, d, eyes_k=lerp(0.3, 1.0, seg(t, 0.6, d)), torch=seg(t, 0.2, 0.5), hands=seg(t, 1.5, 2.5))
def s_in_off(c, t, d, K): shed_in(c, t, d, eyes_k=lerp(1.0, 0.25, seg(t, 0.5, d)), torch=1.0 - seg(t, 0.2, 0.4), hands=1.0 - seg(t, 0.6, 1.6))
def s_in_rule(c, t, d, K): shed_in(c, t, d, eyes_k=0.25)
def s_street_far(c, t, d, K): under_street(c, t, shed_x=lerp(700, 560, seg(t, 0, d)), eyes_k=0.0)

# ---------------- the back door ----------------
def dock(c, t, d, k=0.0, eyes_k=1.0, rise=0.0, lamp=1.0, open_=0.0):
    dsky(c, t, "day"); far_hills(c, 330, "day", 8.0)
    road = (0.62, 0.5, 0.36)
    c.set_source_rgb(*road); c.rectangle(-20, GY, W + 40, H); c.fill()
    wc = (0.7, 0.6, 0.46)
    c.set_source_rgb(*wc); c.rectangle(880, 80, 420, GY - 80); c.fill()
    for k_ in range(3):
        c.set_source_rgb(0.05, 0.05, 0.07); c.rectangle(940 + k_ * 110, 130, 50, 80); c.fill()
    # the 1979 extension
    ex0, ex1, et = 780, 1180, 380
    c.set_source_rgb(0.56, 0.3, 0.24); c.rectangle(ex0, et, ex1 - ex0, GY - et); c.fill()
    c.set_source_rgba(0, 0, 0, 0.15); c.set_line_width(1)
    for r in range(int((GY - et) / 16)):
        c.move_to(ex0, et + r * 16); c.line_to(ex1, et + r * 16); c.stroke()
    c.set_source_rgb(0.55, 0.57, 0.6); c.move_to(ex0 - 14, et + 6); c.line_to(ex1 + 10, et - 24); c.line_to(ex1 + 10, et - 10); c.line_to(ex0 - 14, et + 20); c.close_path(); c.fill()
    c.set_source_rgb(0.28, 0.2, 0.14); c.rectangle(ex0 + 14, GY - 120, 54, 120); c.fill()
    if open_ > 0:
        c.set_source_rgba(1, 0.85, 0.55, 0.8 * open_); c.rectangle(ex0 + 14, GY - 120, 54 * open_, 120); c.fill()
    text(c, "RECORDS", 1010, et + 46, 20, (0.95, 0.9, 0.8), 0.9, shadow=False, spacing=4)
    text(c, "1979", 1010, et + 72, 14, (0.95, 0.9, 0.8), 0.8, shadow=False, spacing=4)
    wx, wy = 1060, et + 100
    c.set_source_rgb(0.05, 0.05, 0.07); c.rectangle(wx, wy, 80, 64); c.fill()
    if lamp > 0:
        glow(c, wx + 40, wy + 32, 110, (1, 0.85, 0.5), 0.7 * lamp)
        c.set_source_rgba(1, 0.8, 0.45, 0.85 * lamp); c.rectangle(wx + 4, wy + 4, 72, 56); c.fill()
    c.set_source_rgba(0.02, 0.2, 0.24, 0.3); c.paint()
    sx = lerp(180, ex0 - 112, ease(k))
    poly = shed(c, sx, GY, 0.95, t)
    if eyes_k > 0:
        rng = random.Random(41)
        for i in range(16):
            if i % 2: tx, ty = wx + 40 + rng.uniform(-90, 90), wy + 32 + rng.uniform(-70, 70)
            else: tx, ty = ex0 + 30 + rng.uniform(-60, 40), GY - 60 + rng.uniform(-70, 40)
            x = tx - 700 * ease(rise) * (0.6 + 0.4 * (i % 3) / 2) + 8 * math.sin(t * 0.5 + i)
            y = ty - 600 * ease(rise)
            under_eyes(c, x, y, 15, t, eyes_k * clamp(eyes_k * 3 - i * 0.1), 1600 + i, 0.5)
    ext = [(ex0, GY + 2), (ex0 - 14, et + 20), (ex1 + 10, et - 24), (ex1 + 10, GY + 2)]
    split_cut(c, t, -60, [poly, ext], seed=33)

def s_hall_front(c, t, d, K): townhall(c, t, d, lamp=1.0, eyes=1.0)
def s_dock_far(c, t, d, K): dock(c, t, d, k=0.0, eyes_k=0.0)
def s_dock_eyes(c, t, d, K): dock(c, t, d, k=0.25, eyes_k=seg(t, 0.2, 1.4))
def s_isl_lights(c, t, d, K): island_m(c, t, mood="dawn", lights_all=seg(t, 0.4, d - 0.5), cluster=0.0)
def s_dock_rise(c, t, d, K): dock(c, t, d, k=0.25, eyes_k=1.0, rise=seg(t, 0.5, d))
def s_dock_push(c, t, d, K): dock(c, t, d, k=lerp(0.25, 1.0, seg(t, 0.3, d - 0.5)), eyes_k=0.0)
def s_dock_open(c, t, d, K): dock(c, t, d, k=1.0, eyes_k=0.0, open_=seg(t, 0.8, 1.8))

# ---------------- the records room ----------------
def room(c, t, d, visitors=False, lamp=1.0, eyes_k=1.0, safe=0.0, qpose=None, qx=820, packed=False):
    c.set_source_rgb(0.42, 0.36, 0.28); c.paint()
    glow(c, 860, 430, 700, (1, 0.8, 0.5), 0.22 * lamp + 0.05)
    # shelves of ledgers
    for sx0 in (180, 1120):
        c.set_source_rgb(0.3, 0.22, 0.15); c.rectangle(sx0, 60, 160, 560); c.fill()
        for r in range(6):
            y = 80 + r * 90
            for q in range(9):
                col = [(0.5, 0.15, 0.12), (0.15, 0.25, 0.4), (0.25, 0.35, 0.2), (0.45, 0.38, 0.2)][(q + r) % 4]
                if packed and r == 2 and q in (3, 4) and sx0 == 180: continue
                c.set_source_rgb(*col); c.rectangle(sx0 + 8 + q * 16.5, y, 13, 70); c.fill()
            c.set_source_rgb(0.22, 0.16, 0.1); c.rectangle(sx0, y + 70, 160, 8); c.fill()
    # window onto the lake
    WX0, WY0, WX1, WY1 = 900, 100, 1080, 280
    c.save(); c.rectangle(WX0, WY0, WX1 - WX0, WY1 - WY0); c.clip()
    vgrad(c, [(0, (0.05, 0.3, 0.32)), (1, (0.01, 0.1, 0.13))], y0=WY0, y1=WY1)
    n = int(1 + 7 * eyes_k)
    for i in range(n):
        under_eyes(c, WX0 + 25 + ((i * 0.618) % 1) * 130, WY0 + 30 + ((i * 0.41) % 1) * 120, 22, t, clamp(eyes_k * 2 - i * 0.1), 1700 + i, 0.8)
    c.restore()
    c.set_source_rgb(0.25, 0.2, 0.15); c.set_line_width(10); c.rectangle(WX0, WY0, WX1 - WX0, WY1 - WY0); c.stroke()
    # back door (left)
    c.set_source_rgb(0.28, 0.2, 0.14); c.rectangle(30, 300, 120, 340); c.fill()
    if visitors:
        c.set_source_rgb(*PINE); c.rectangle(40, 310, 100, 330); c.fill()
        c.set_source_rgba(*PINE_D, 0.8); c.set_line_width(2)
        for k in range(1, 8): c.move_to(40, 310 + k * 40); c.line_to(140, 310 + k * 40); c.stroke()
    # floor
    c.set_source_rgb(0.3, 0.25, 0.2); c.rectangle(0, 640, W, 80); c.fill()
    # cot, stove, kettle
    c.set_source_rgb(0.35, 0.4, 0.3); c.rectangle(380, 560, 260, 30); c.fill()
    c.set_source_rgb(0.2, 0.2, 0.2); c.rectangle(390, 590, 8, 50); c.fill(); c.rectangle(622, 590, 8, 50); c.fill()
    c.set_source_rgb(0.85, 0.85, 0.8); c.rectangle(390, 548, 60, 16); c.fill()
    c.set_source_rgb(0.25, 0.25, 0.3); c.rectangle(680, 600, 60, 40); c.fill()
    c.set_source_rgb(0.7, 0.7, 0.72); c.arc(710, 584, 18, PI, 2 * PI); c.fill(); c.rectangle(692, 584, 36, 16); c.fill()
    c.set_line_width(3); c.move_to(728, 590); c.line_to(744, 578); c.stroke()
    if lamp > 0:
        for i in range(3):
            yy = 560 - ((t * 30 + i * 20) % 60)
            c.set_source_rgba(1, 1, 1, 0.25 * (1 - ((t * 30 + i * 20) % 60) / 60)); c.arc(712 + 6 * math.sin(t + i), yy, 5, 0, 2 * PI); c.fill()
    # desk + lamp
    c.set_source_rgb(0.35, 0.25, 0.16); c.rectangle(780, 500, 300, 20); c.fill()
    c.rectangle(790, 520, 14, 120); c.fill(); c.rectangle(1056, 520, 14, 120); c.fill()
    c.set_source_rgb(0.9, 0.88, 0.8)
    for q in range(4): c.rectangle(860 + q * 4, 488 - q * 4, 120, 6); c.fill()
    c.set_source_rgb(0.15, 0.3, 0.2); c.set_line_width(5); c.move_to(1020, 500); c.line_to(1000, 440); c.line_to(1030, 420); c.stroke()
    c.move_to(1016, 410); c.line_to(1050, 410); c.line_to(1040, 432); c.close_path(); c.fill()
    if lamp > 0:
        glow(c, 1034, 440, 160, (1, 0.85, 0.5), 0.7 * lamp)
    # safe
    c.set_source_rgb(0.18, 0.2, 0.22); c.rectangle(500, 420, 120, 120); c.fill()
    if safe > 0:
        c.set_source_rgb(0.08, 0.08, 0.1); c.rectangle(510, 430, 100, 100); c.fill()
        c.set_source_rgb(0.26, 0.28, 0.3); c.rectangle(510 - 90 * safe, 430, 90 * safe + 4, 100); c.fill()
        if safe > 0.6:
            c.set_source_rgba(0.85, 0.8, 0.7, 1); c.rectangle(530, 480, 60, 40); c.fill()
    else:
        c.set_source_rgb(0.6, 0.6, 0.62); c.arc(560, 480, 12, 0, 2 * PI); c.fill()
    quill(c, qx, 640, 230, qpose or breathe(P(a1=(0.5, 0.3), a2=(0.2, 0.3)), t), -1, t)
    if visitors:
        june(c, 250, 640, 230, breathe(STAND, t), 1, t, tablet=False)
        hero(c, 170, 640, 240, breathe(STAND, t), 1, t)
        dog(c, 320, 640, 70, 1, t, "sit")

def s_room(c, t, d, K): room(c, t, d, visitors=True)
def s_room_tell(c, t, d, K): room(c, t, d, visitors=True, qpose=P(a1=(1.3, 0.4), a2=(0.2, 0.3)))
def s_room_safe(c, t, d, K): room(c, t, d, visitors=True, safe=seg(t, 0.6, 1.8), qx=640, qpose=P(lean=0.2, a1=(1.1, 0.3), a2=(0.9, 0.3)))
def s_room_pack(c, t, d, K): room(c, t, d, visitors=True, safe=1.0, packed=True, qpose=CARRY)
def s_room_lamp(c, t, d, K): room(c, t, d, visitors=True, safe=1.0, packed=True, lamp=1.0 - seg(t, 0.8, 1.0), eyes_k=0.0, qpose=P(a1=(1.6, 0.2), a2=(0.2, 0.3)))

def quill_close(c, t, d, look=(-0.4, 0.1), fear=0.0, bg="room"):
    if bg == "room":
        c.set_source_rgb(0.3, 0.24, 0.18); c.paint()
        for q in range(14):
            col = [(0.5, 0.15, 0.12), (0.15, 0.25, 0.4), (0.25, 0.35, 0.2), (0.45, 0.38, 0.2)][q % 4]
            c.set_source_rgba(*col, 0.6); c.rectangle(40 + q * 26, 80, 20, 110); c.fill(); c.rectangle(40 + q * 26, 230, 20, 110); c.fill()
        glow(c, 1080, 300, 400, (1, 0.85, 0.5), 0.35); light = "gold"
    else:
        sky(c, t, "sunset", moon_xy=None); c.set_source_rgba(0, 0, 0, 0.35); c.paint(); light = "fire"
    face_close(c, t, x=640, look=look, light=light, rimcol=QUILL_RIM, blink_at=(1.3, 3.9), fear=fear)
    c.set_source_rgba(0.9, 0.9, 0.88, 0.95); c.set_line_width(5)
    for ex in (585 + look[0] * 45, 695 + look[0] * 45):
        c.arc(ex, 405 + look[1] * 25, 34, 0, 2 * PI); c.stroke()
    c.set_source_rgba(0.88, 0.88, 0.86, 0.9)
    for sgn in (-1, 1):
        for q in range(3): c.arc(640 + sgn * (178 + q * 6), 360 + q * 24, 16, 0, 2 * PI); c.fill()
    c.set_source_rgb(*CARDIGAN); c.move_to(520, 640); c.line_to(760, 640); c.line_to(840, H + 10); c.line_to(440, H + 10); c.close_path(); c.fill()
    c.set_source_rgb(0.8, 0.75, 0.6)
    for q in range(2): c.arc(640, 670 + q * 30, 5, 0, 2 * PI); c.fill()

def s_quill(c, t, d, K): quill_close(c, t, d)
def s_quill_r(c, t, d, K): quill_close(c, t, d, look=(0.4, 0.15))
def s_quill_sad(c, t, d, K): quill_close(c, t, d, look=(0.1, 0.35))
def s_quill_dusk(c, t, d, K): quill_close(c, t, d, look=(0.2, 0.3), bg="dusk", fear=0.15)

REG = [("PORCH, 3 MILL LANE", "J. PELL", "1981"), ("RECORDS ROOM", "A. QUILL", "1979"), ("GARAGE, 12 HILL ST", "M. OKAFOR", "1990"),
       ("BANDSTAND", "R. ROSS", "1996"), ("SUNROOM, 7 VINE ST", "R. ROSS", "2002"), ("SKATE RAMP", "TOWN YOUTH CLUB", "2015")]
def register(c, t, d, hi=0.0):
    c.set_source_rgb(0.18, 0.14, 0.1); c.paint()
    c.save(); c.translate(640, 380); c.rotate(-0.03)
    c.set_source_rgb(0.93, 0.9, 0.8); c.rectangle(-520, -300, 1040, 600); c.fill()
    c.set_source_rgba(0, 0, 0, 0.2); c.rectangle(-4, -300, 8, 600); c.fill()
    text(c, "DRYDEN  /  PERMISSIONS  REGISTER", -260, -250, 22, (0.3, 0.2, 0.15), 0.9, shadow=False, spacing=2)
    c.set_source_rgba(0.3, 0.4, 0.6, 0.35); c.set_line_width(1)
    for r in range(12): c.move_to(-500, -200 + r * 40); c.line_to(500, -200 + r * 40); c.stroke()
    for i, (what, who, yr) in enumerate(REG):
        a = seg(t, 0.2 + i * 0.35, 0.6 + i * 0.35)
        y = -170 + i * 70
        text(c, what, -480, y, 22, (0.12, 0.12, 0.25), a, bold=False, center=False, shadow=False)
        text(c, who, 60, y, 22, (0.12, 0.12, 0.25), a, bold=False, center=False, shadow=False)
        text(c, yr, 380, y, 22, (0.12, 0.12, 0.25), a, bold=False, center=False, shadow=False)
        if who == "R. ROSS" and hi > 0:
            c.set_source_rgba(*TEAL_D, 0.8 * hi); c.set_line_width(4); c.move_to(-480, y + 10); c.line_to(-480 + 900 * hi, y + 10); c.stroke()
    c.restore()

def s_register(c, t, d, K): register(c, t, d)
def s_register_hi(c, t, d, K): register(c, t + 4, d, hi=seg(t, 0.4, 1.6))

def plan_orig(c, t, d, stamp=0.0, spill=0.0, village=0.0, approve=0.0):
    c.set_source_rgb(*BP); c.paint()
    c.set_source_rgba(1, 1, 1, 0.06); c.set_line_width(1)
    for k in range(0, W, 40): c.move_to(k, 0); c.line_to(k, H); c.stroke()
    for k in range(0, H, 40): c.move_to(0, k); c.line_to(W, k); c.stroke()
    # lake
    c.set_source_rgba(0.3, 0.75, 0.95, 0.3); c.move_to(80, 200)
    c.curve_to(300, 130, 700, 140, 900, 220); c.curve_to(980, 300, 960, 480, 820, 560); c.curve_to(560, 640, 200, 600, 90, 480); c.close_path(); c.fill()
    c.set_source_rgb(*BP); c.save(); c.translate(470, 380); c.scale(1.5, 1); c.arc(0, 0, 70, 0, 2 * PI); c.restore(); c.fill()
    c.set_source_rgba(0.4, 0.85, 1.0, 0.9); c.set_line_width(3); c.save(); c.translate(470, 380); c.scale(1.5, 1); c.arc(0, 0, 70, 0, 2 * PI); c.restore(); c.stroke()
    text(c, "DRYDEN (TO BE CLEARED)", 470, 470, 15, (0.9, 0.92, 1), 0.8, shadow=False, spacing=2)
    # dam
    c.set_source_rgba(0.9, 0.95, 1, 0.9); c.set_line_width(8); c.move_to(940, 230); c.line_to(980, 420); c.stroke()
    text(c, "DAM", 1010, 330, 16, (0.9, 0.92, 1), 0.9, shadow=False, spacing=3)
    text(c, "DRYDEN VALLEY SCHEME  /  SHEET 1", 560, 60, 30, (0.92, 0.95, 1), 1.0, shadow=False, spacing=4)
    text(c, "VANE & SON  /  RESERVOIR No. 4  /  ORIGINAL", 560, 96, 16, (0.8, 0.85, 0.95), 0.9, shadow=False, spacing=4)
    # river and the resettlement village below
    c.set_source_rgba(0.5, 0.8, 1.0, 0.7); c.set_line_width(3)
    c.move_to(980, 420); c.curve_to(1040, 500, 1080, 560, 1150, 700); c.stroke()
    for i in range(12):
        c.set_source_rgba(0.9, 0.92, 1, 0.85); c.set_line_width(1.5); c.rectangle(1050 + (i % 4) * 44, 560 + (i // 4) * 34, 30, 20); c.stroke()
    text(c, "RESETTLEMENT VILLAGE", 1110, 680, 14, (0.9, 0.92, 1), 0.85, shadow=False, spacing=2)
    if village > 0:
        c.set_source_rgba(0.95, 0.85, 0.3, village); c.set_line_width(4); c.arc(1116, 600, 120, 0, 2 * PI); c.stroke()
    if spill > 0:
        c.set_source_rgba(0.95, 0.85, 0.3, 0.95 * spill); c.set_line_width(4); c.set_dash([12, 9])
        c.move_to(900, 220); c.curve_to(980, 170, 1060, 240, 1080, 330); c.line_to(1110, 520); c.stroke(); c.set_dash([])
        c.move_to(1110, 520); c.line_to(1098, 498); c.line_to(1124, 500); c.close_path(); c.fill()
        text(c, "SPILLWAY (PENCIL)", 1120, 180, 15, (0.95, 0.85, 0.3), spill, shadow=False, spacing=2)
    # approval box
    c.set_source_rgba(0.9, 0.92, 1, 0.8); c.set_line_width(2); c.rectangle(640, 600, 330, 70); c.stroke()
    text(c, "APPROVED BY THE TOWN:", 805, 625, 14, (0.9, 0.92, 1), 0.85, shadow=False, spacing=2)
    if approve > 0:
        text(c, "?", 805, 660, 28, (0.95, 0.85, 0.3), approve, shadow=False)
    if stamp > 0:
        c.save(); c.translate(200, 610); c.rotate(-0.18)
        c.set_source_rgba(0.85, 0.15, 0.12, 0.85 * stamp); c.set_line_width(4)
        c.arc(0, 0, 78, 0, 2 * PI); c.stroke(); c.arc(0, 0, 66, 0, 2 * PI); c.stroke()
        text(c, "DRYDEN TOWN", 0, -26, 13, (0.95, 0.3, 0.25), stamp, shadow=False, spacing=1)
        text(c, "RECEIVED", 0, 6, 18, (0.95, 0.3, 0.25), stamp, shadow=False, spacing=2)
        text(c, "14 MAR 1976", 0, 34, 13, (0.95, 0.3, 0.25), stamp, shadow=False, spacing=1)
        c.restore()

def s_plan(c, t, d, K): plan_orig(c, t, d)
def s_plan_stamp(c, t, d, K): plan_orig(c, t, d, stamp=seg(t, 0.5, 1.0))
def s_plan_spill(c, t, d, K): plan_orig(c, t, d, stamp=1.0, spill=seg(t, 0.4, 2.4))
def s_plan_village(c, t, d, K): plan_orig(c, t, d, stamp=1.0, spill=1.0, village=seg(t, 0.4, 1.4))
def s_plan_end(c, t, d, K): plan_orig(c, t, d, stamp=1.0, spill=1.0, village=1.0, approve=seg(t, 0.6, 1.4))

# ---------------- the rope ----------------
def s_isl_pull(c, t, d, K): island_m(c, t, mood="dawn", pull=1.0, rope=True, lan=0.0)
def s_street_up(c, t, d, K): under_street(c, t, shed_x=lerp(300, 1250, seg(t, 0.2, d)), eyes_k=0.0, quill_in=True)
def s_in_up(c, t, d, K): shed_in(c, t, d, eyes_k=0.0, quill_in=True)
def s_isl_arrive(c, t, d, K): island_m(c, t, mood="dawn", depth=0.9, shed_at=(lerp(40, 240, seg(t, 0.2, 1.6)), lerp(660, 540, seg(t, 0.2, 1.6))), people=True)
def s_isl_quill(c, t, d, K): island_m(c, t, mood="dawn", depth=0.9, shed_at=(240, 540), quill_on=True)

def stamp_close(c, t, d, lower=0.0):
    sky(c, t, "sunset", moon_xy=None); c.set_source_rgba(0, 0, 0, 0.3); c.paint()
    c.set_source_rgb(*BP); c.rectangle(140, 380, 1000, 360); c.fill()
    c.set_source_rgba(0.9, 0.92, 1, 0.8); c.set_line_width(3); c.rectangle(380, 470, 520, 130); c.stroke()
    text(c, "APPROVED BY THE TOWN:", 640, 515, 26, (0.9, 0.92, 1), 0.9, shadow=False, spacing=3)
    y = 260 + 60 * lower + 4 * math.sin(t * 9) * (1 - lower)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(*QUILL_RIM, 0.8); c.set_line_width(46); c.move_to(900, -40); c.line_to(700, y - 30); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(40); c.move_to(900, -40); c.line_to(700, y - 30); c.stroke()
    c.set_source_rgb(0.4, 0.28, 0.18); c.rectangle(610, y - 60, 60, 70); c.fill()
    c.arc(640, y - 66, 22, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.15, 0.12, 0.1); c.rectangle(590, y + 10, 100, 24); c.fill()
    c.set_source_rgb(*INK); c.arc(690, y - 30, 34, 0, 2 * PI); c.fill()

def s_stamp(c, t, d, K): stamp_close(c, t, d)
def s_gauge_dusk(c, t, d, K): gauge_close(c, t, lerp(0.9, 1.0, seg(t, 0.6, d)), bg="night", label=False, line_y=lerp(330, 300, seg(t, 0.6, d)))

def s_end(c, t, d, K):
    end_card(c, t, d, "WOULD YOU STAMP IT?", "NEXT: EPISODE 24", "LOWER DRYDEN")

# ---------------- beats ----------------
DEEP = dict(depth="7.0 M", clock="9:40 AM")
BEATS = [
    # ---- COLD OPEN ----
    B(s_c1, "You are seven metres underwater. You are walking down the middle of Hill Street. And you are completely dry.",
      fadein=0.6, mus="dread", amb=AMB_DEEP, chapter="Hill Street", hud=DEEP, cam=dict(z=(1.0, 1.08), c0=(760, 420))),
    B(s_c2, "Because you're inside a garden shed. On wheels. A shed that nobody in Dryden had built until last night.",
      sfx=[(0.6, "eyes", dict(g=0.35))], cam=dict(z=(1.1, 1.35), c0=(700, 470))),
    B(s_c3, "Outside the little window, something with red eyes puts its hands on the glass...", sfx=[(1.0, "bubbles", dict(dur=1.5, g=0.2))]),
    B(s_c4, "And June has just switched on her torch.", sfx=[(0.4, "click", dict(g=0.4)), (0.8, "eyes", dict(g=0.55))], min=4.6,
      cam=dict(z=(1.0, 1.12), c0=(800, 300))),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=123.5))]),
    # ---- MORNING ----
    B(s_isl, "Three hours earlier. Sunrise on the deck island. Nobody has slept.",
      chapter="Morning", mus="night", amb=AMB_HILL, hud=dict(depth="0.8 M", clock="6:40 AM"), cam=dict(z=(1.0, 1.08), c0=(460, 470))),
    B(s_isl_cluster, "The lanterns on the edge of the deck are still burning. And under every one, the eyes have gathered. Like moths.",
      sfx=[(0.8, "eyes", dict(g=0.3))], cam=dict(z=(1.1, 1.35), c0=(250, 520))),
    B(s_rosa, [("ROSA", "Put those lanterns out. They're bringing them in.")], lead=0.4),
    B(s_isl_out, "One by one, the lanterns go out. And the eyes drift away from the edge, as if they've lost interest.",
      sfx=[(0.6, "click", dict(g=0.2)), (1.4, "click", dict(g=0.2))], cam=dict(z=(1.35, 1.15), c0=(250, 520))),
    B(s_june_close, [("JUNE", "Huh. In the city, light pushed them under.")], min=3.0, lead=0.4),
    B(s_binos_wide, "At the bottom of the hill, in the town hall, the desk lamp is still on. It's been on all night.",
      mus="mystery", sfx=[(0.3, "sting", dict(g=0.12))]),
    B(s_binos, "Through Vane's old binoculars: an old man in a cardigan, standing at a window. Seven metres under the lake."),
    B(s_binos_sign, "He's holding up a sheet of paper. In big, careful capitals, it says: STILL HERE. HAVE KETTLE.", min=5.4),
    B(s_rosa_l, [("ROSA", "That's Abel Quill. The town clerk.")], lead=0.4, mus="tender"),
    B(s_rosa, [("ROSA", "He stamped my marriage licence. He's been clerk since before I was born.")], lead=0.4),
    B(s_binos_wide, "Every other window in the town hall is full of red eyes. And every one of them is turned toward his lamp.",
      sfx=[(0.5, "eyes", dict(g=0.35))], mus="dread"),
    B(s_june_close, [("JUNE", "He's seven metres under. How is he breathing?")], lead=0.4),
    B(s_radio, [("EDMUND_R", "The records room. At the back. Somebody built it after we drew the plan.")], lead=0.4,
      sfx=[(0.1, "static", dict(dur=3, g=0.06))]),
    # ---- THE SHED ----
    B(s_rosa_l, [("ROSA", "Anything new stays dry. Fine. What's the newest thing on this hill?")], lead=0.3, chapter="The shed", mus="hope"),
    B(s_isl_box, "The newest thing on the hill is still in its box. First prize in the summer fair raffle. A garden shed. Flat-packed. Never opened.",
      hud=dict(depth="0.8 M", clock="7:20 AM"), cam=dict(z=(1.0, 1.3), c0=(600, 470))),
    B(s_isl_box, "It was won by Mr Pell. Mr Pell lives in a flat.", min=3.4),
    B(s_isl_build, "They build it in forty minutes, on the wheels of the hot dog cart. Rosa reads the instructions out loud, and ignores them.",
      sfx=[(0.6, "woodthud", dict(g=0.3)), (2.0, "woodthud", dict(g=0.3)), (3.6, "woodthud", dict(g=0.3))], cam=dict(z=(1.2, 1.35), c0=(600, 480))),
    B(s_isl_built, "June cuts a window into the door. Somebody paints DRYDEN on the side. Nobody remembers who.",
      cam=dict(z=(1.35, 1.5), c0=(600, 490))),
    B(s_rosa, [("ROSA", "I'm coming with you.")], lead=0.3),
    B(s_june_close, [("JUNE", "Mom. Your arm.")], lead=0.5, min=2.4),
    B(s_rosa_cold, [("ROSA", "Fine. Then I'll hold the rope.")], lead=0.4),
    B(s_isl_rope, "Two hundred metres of rope from the hardware shop. One end on the shed. The other round Rosa. Three tugs means pull.",
      hud=dict(depth="0.8 M", clock="8:05 AM"), cam=dict(z=(1.0, 1.15), c0=(400, 470))),
    B(s_isl_rope, "You, June and Radar climb in. You're thirty seven degrees now. One crack in those walls, and the lake takes you like anyone."),
    B(s_roll, "Then the town gives the shed a push. It rolls off the end of the deck... and down into the lake.",
      sfx=[(1.0, "woodthud", dict(g=0.4)), (1.6, "surge", dict(dur=2.0, g=0.3)), (1.8, "bubbles", dict(dur=2.0, g=0.3))], mus="tension", min=5.0),
    # ---- HILL STREET ----
    B(s_in_pine, "Inside, it smells of new pine. Outside the window, the light turns green.", chapter="Under the lake", amb=AMB_DEEP,
      hud=dict(depth="2.0 M", clock="8:30 AM"), mus="mystery"),
    B(s_street, "Hill Street is exactly where it always was. But nothing on it is touching the ground anymore.", hud=dict(depth="3.5 M", clock="8:50 AM"),
      sfx=[(0.5, "bubbles", dict(dur=1.5, g=0.15))]),
    B(s_street2, "A bicycle hangs in the middle of the road. Somebody's washing floats off the line like slow flags.", cam=dict(z=(1.1, 1.25), c0=(560, 330))),
    B(s_street_eyes, "And then the eyes find you.", sfx=[(0.4, "eyes", dict(g=0.45))], min=4.2, mus="dread", hud=dict(depth="5.0 M", clock="9:05 AM")),
    B(s_in_eyes, "They come right up to the window. Close enough to see they have faces. Ordinary faces, under the red."),
    B(s_in_hands, "They put their hands flat on the glass of a shed from a raffle. And they can't come in.", sfx=[(0.5, "bubbles", dict(dur=1.2, g=0.2))]),
    B(s_dog_growl, "Radar growls at every single one of them. Very quietly. Like he doesn't want to be rude.", sfx=[(0.3, "growl", dict(dur=2.5, g=0.35))]),
    B(s_in_eyes, "It gets darker near the bottom. June switches on her head torch.", hud=dict(depth="6.2 M", clock="9:20 AM")),
    B(s_in_torch, "Every eye on Hill Street turns toward it. From the windows, the doorways, the gardens. All at once.",
      sfx=[(0.3, "click", dict(g=0.35)), (0.8, "eyes", dict(g=0.6)), (0.5, "heart", dict(dur=5, bpm=120, g=0.35))], mus="panic"),
    B(s_in_off, "June switches it off. And slowly, very slowly, they drift back to where they were.", sfx=[(0.2, "click", dict(g=0.35))], mus="dread"),
    B(s_june_close, [("JUNE", "The lanterns on the deck. The lamp in the town hall. They're not afraid of light here. They want it.")], lead=0.4),
    B(s_in_rule, "Rule three. Learned from a raffle shed and a head torch.", plate=("DRYDEN RULE 3", "THEY COME TO THE LIGHT", "rule", 4.2),
      min=5.4, sfx=[(0.2, "sting", dict(g=0.2))]),
    B(s_street_far, "Which means that every red eye in Dryden is sitting round one desk lamp, at the town hall. Where you're going.",
      hud=DEEP, cam=dict(z=(1.0, 1.1), c0=(500, 400))),
    # ---- THE BACK DOOR ----
    B(s_hall_front, "The town hall. The steps, the clock, the columns. All of it on the plan. All of it under the lake.", chapter="The back door",
      cam=dict(z=(1.0, 1.1), c0=(640, 380)), sfx=[(0.5, "eyes", dict(g=0.3))]),
    B(s_dock_far, "But round the back there's a flat brick room with a tin roof that doesn't match anything. RECORDS. Nineteen seventy nine.",
      cam=dict(z=(1.0, 1.2), c0=(900, 460))),
    B(s_dock_eyes, "The only way in is the back door. And the eyes are packed round it, three deep, staring at Mr Quill's lamp.",
      sfx=[(0.4, "eyes", dict(g=0.45))], mus="dread"),
    B(s_june_close, [("JUNE", "We need them looking somewhere else.")], lead=0.4),
    B(s_june_close, [("JUNE", "Mom. Light everything. Every lantern on the hill.")], lead=0.4, sfx=[(0.1, "static", dict(dur=2.5, g=0.06))]),
    B(s_isl_lights, "At the top of the hill, six hundred people switch on everything they've got. Lanterns. Car headlights. Phone torches. Teo's night light.",
      amb=AMB_HILL, hud=dict(depth="0.8 M", clock="9:42 AM"), mus="hope", cam=dict(z=(1.0, 1.1), c0=(500, 470))),
    B(s_dock_rise, "And all around the shed, the eyes turn, and rise, and drift away up the hill toward it. Like sparks going the wrong way.",
      amb=AMB_DEEP, hud=DEEP, sfx=[(0.6, "bubbles", dict(dur=2.5, g=0.2))], min=5.0),
    B(s_dock_push, "You push. The shed rolls the last ten metres and bumps flush against the back door. Dry wall against dry wall.",
      sfx=[(2.6, "woodthud", dict(g=0.5))], shake=[(2.6, 4, 0.4)], mus="tension"),
    B(s_dock_open, "Mr Quill opens his door. June opens hers. And for one second, two dry rooms at the bottom of a lake become one.",
      sfx=[(0.8, "click", dict(g=0.3))], min=5.0, cam=dict(z=(1.1, 1.35), c0=(700, 520))),
    # ---- THE CLERK ----
    B(s_room, "The records room. Shelves to the ceiling. A camp bed. A kettle. And a man of eighty four in a cardigan, who has been down here for nine days.",
      chapter="The clerk", mus="tender", amb=AMB_IN),
    B(s_quill, [("QUILL", "You'll be Rosa's girl. From the newspaper. Tea?")], lead=0.4),
    B(s_june_close, [("JUNE", "Mr Quill, you're seven metres underwater.")], lead=0.4),
    B(s_quill_r, [("QUILL", "So I gather. The milk's off, I'm afraid.")], lead=0.4),
    B(s_room_tell, "When the line came up the hill, he came down to save the records. He shut the door behind him, and then the corridor wasn't there anymore."),
    B(s_quill, [("QUILL", "I knew this room would stay dry. I signed the permission for it myself.")], lead=0.4),
    B(s_register, "He keeps a register. Everything anyone has built in Dryden for fifty years. A porch. A garage. A skate ramp.",
      sfx=[(0.4, "click", dict(g=0.15))]),
    B(s_register_hi, "Bandstand. R. Ross. Nineteen ninety six. Sunroom. R. Ross. Two thousand and two. In his handwriting."),
    B(s_june_close, [("JUNE", "That's a map. That's a map of every dry place in Dryden.")], lead=0.4),
    B(s_room_safe, "Then he opens the safe. Inside, wrapped in a tea towel, is the drawing. Sheet one. The original.", mus="mystery",
      sfx=[(0.6, "click", dict(g=0.3))]),
    B(s_plan, "The lake. The hill. The town, marked to be cleared. Exactly as Edmund drew it, fifty years ago.", sfx=[(0.4, "sting", dict(g=0.12))]),
    B(s_plan_stamp, "And in the corner, a red stamp. Dryden Town Council. Received. The fourteenth of March, nineteen seventy six.",
      cam=dict(z=(1.0, 1.4), c0=(260, 560))),
    B(s_quill_sad, [("QUILL", "I stamped that. I was twenty four. And then I read the letter out to the whole town.")], lead=0.4, mus="tender"),
    B(s_quill_sad, [("QUILL", "Half of them left. They did exactly what the paper told them.")], lead=0.5),
    # ---- THE ROPE ----
    B(s_room_pack, "He takes three things. The drawing. The register. And the town stamp. He leaves the kettle.", chapter="The rope",
      hud=dict(depth="7.0 M", clock="10:30 AM")),
    B(s_room_lamp, "Last of all, he switches off the desk lamp. For the first time in nine days.", sfx=[(0.9, "click", dict(g=0.4))], min=4.0),
    B(s_isl_pull, "At the top of the hill, the rope tugs three times. Rosa wraps it round her good arm.", amb=AMB_HILL, hud=dict(depth="0.8 M", clock="10:40 AM"),
      cam=dict(z=(1.1, 1.25), c0=(360, 500))),
    B(s_rosa, [("ROSA", "PULL!")], lead=0.2, min=2.0, mus="hope"),
    B(s_isl_pull, "Six hundred people pull.", min=3.0, sfx=[(0.3, "surge", dict(dur=2.0, g=0.3))], cam=dict(z=(1.0, 1.1), c0=(400, 470))),
    B(s_street_up, "The shed goes up Hill Street faster than anything has ever gone up Hill Street.", amb=AMB_DEEP, hud=dict(depth="4.0 M", clock="10:44 AM"),
      sfx=[(0.3, "woodthud", dict(g=0.3)), (1.2, "woodthud", dict(g=0.3))], shake=[(0.3, 3, 2.5)]),
    B(s_in_up, "Mr Quill sits on the floor with Radar's head in his lap and does not let go of the tube.", shake=[(0.0, 2, 3.0)]),
    B(s_isl_arrive, "It comes up out of the line at the edge of the deck, bone dry, and six hundred people cheer a garden shed.",
      amb=AMB_HILL, hud=dict(depth="0.9 M", clock="10:51 AM"), sfx=[(1.0, "woodthud", dict(g=0.5)), (1.2, "bubbles", dict(dur=1.5, g=0.25))]),
    B(s_rosa_l, [("ROSA", "Abel.")], lead=0.5, min=2.2, mus="tender"),
    B(s_quill_r, [("QUILL", "Rosa. Your husband's bandstand is in excellent condition.")], lead=0.4),
    # ---- THE SPILLWAY ----
    B(s_radio, [("EDMUND_R", "Find the spillway. If the town approves it, with its own stamp, the lake has somewhere to go.")], lead=0.4,
      chapter="The spillway", mus="mystery", hud=dict(depth="0.9 M", clock="5:40 PM"), sfx=[(0.1, "static", dict(dur=3, g=0.06))]),
    B(s_plan_spill, "Somewhere to go. June follows the pencil line of the spillway with her finger. Over the far ridge. And down the valley.",
      cam=dict(z=(1.0, 1.25), c0=(1000, 400))),
    B(s_june_close, [("JUNE", "Mr Quill. What's this? At the bottom, where the spillway goes?")], lead=0.4),
    B(s_plan_village, "Little squares, drawn in neat rows. And a label. Resettlement village.", cam=dict(z=(1.2, 1.5), c0=(1110, 600)), sfx=[(0.5, "sting", dict(g=0.2))]),
    B(s_quill_sad, [("QUILL", "That's where they went. The ones who left. They built it exactly where the drawing told them to.")], lead=0.4, mus="dread"),
    B(s_quill_sad, [("QUILL", "We call it Lower Dryden. Three hundred and ten people.")], lead=0.4),
    B(s_stamp, "Mr Quill holds the town stamp over the empty box. He doesn't bring it down.", sfx=[(0.6, "tick", dict(g=0.25))]),
    B(s_gauge_dusk, "The sun touches the hill. And the needle on June's gauge starts to climb.", hud=dict(depth="1.0 M", clock="6:02 PM"), sfx=[(0.6, "tick", dict(g=0.3))]),
    B(s_quill_dusk, [("QUILL", "If I stamp it, the lake goes down the valley. Onto the people who did what they were told.")], lead=0.4),
    B(s_plan_end, "Six hundred people on the hill. Three hundred and ten in the valley. And the only man who can choose is holding a rubber stamp.",
      min=6.4, mus="dread", cam=dict(z=(1.0, 1.15), c0=(800, 560)), sfx=[(1.0, "sting", dict(g=0.3))], fadeout=0.8),
    B(s_end, "Next time. Lower Dryden.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=123.5))], fadeout=1.0, cap=False),
]

# ---------------- thumbnails ----------------
def thumb1(c):
    t = 2.0
    c.save(); c.translate(640, 380); c.scale(1.35, 1.35); c.translate(-700, -470)
    under_street(c, t, shed_x=700, eyes_k=1.0, gather=0.85, torch=1.0)
    c.restore()
    vignette(c, 0.45)
    text(c, "7 METRES", 640, 110, 92, WHITE, 1.0)
    text(c, "UNDERWATER", 640, 205, 84, TEAL, 1.0)
    _depth_badge(c, 1110, 640, "7.0 M", 0.9)

def thumb2(c):
    t = 1.6
    shed_in(c, t, 2.0, eyes_k=1.0, torch=1.0, hands=1.0)
    vignette(c, 0.35)
    text(c, "DON'T TURN", 640, 100, 84, WHITE, 1.0)
    text(c, "IT ON", 640, 190, 90, TEAL, 1.0)

def thumb3(c):
    t = 2.0
    c.save(); c.translate(640, 380); c.scale(1.3, 1.3); c.translate(-760, -420)
    dock(c, t, 2.0, k=0.25, eyes_k=1.0)
    c.restore()
    vignette(c, 0.4)
    text(c, "HE NEVER", 640, 100, 84, WHITE, 1.0)
    text(c, "LEFT", 640, 190, 96, TEAL, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

TITLE_ALTS = ["The Town Clerk Lived 9 Days Under A Lake", "The Town Hall | The Waterline Season 5"]
DESC = """Seven metres under an invisible lake, the town clerk of Dryden has been living in a dry room for nine days, with the only drawing that can stop the water.

To reach him you have to walk down Hill Street inside a raffle-prize garden shed, while every red eye in town looks for the nearest light.

Would you stamp it? Tell us in the comments.

The Waterline, Season 5, Episode 3. Previously: 600 People Built An Island In One Night. Next: Lower Dryden.

#stickman #animation #thewaterline"""
TAGS = ["stickman animation", "stickman story", "the waterline", "invisible flood", "underwater town", "stick figure animation",
        "dark survival story", "animated mystery", "what if animation", "the waterline season 5", "town hall mystery"]
PINNED = "Rule 3: in Dryden they come to the light. Mr Quill can save the hill or Lower Dryden, not both. Would you stamp it, or is there another way?"

def package(chapters, total):
    return f"""# THE WATERLINE — Season 5, Episode 3 (Ep 23) — YouTube package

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
- thumb1: the shed on Hill Street under the teal lake, eyes pressing at its torch-lit window, depth badge 7.0 M. Text "7 METRES / UNDERWATER".
- thumb2: inside the shed, June's torch on, red-eyed faces and hands on the glass. Text "DON'T TURN / IT ON".
- thumb3: the shed outside the 1979 records room, its lamp in the window and eyes packed round it. Text "HE NEVER / LEFT".

## Behind the scenes
Every Waterline episode is written, drawn and animated in our own Python and Cairo pipeline: one script, hand-built sets and the same narrator every week.

- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
