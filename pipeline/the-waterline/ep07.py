# THE WATERLINE - Episode 7: "Lily"
from common import *
from core import B
from ep02 import hale, HALE_RIM
from ep04 import lantern_draw, LANT, belfry, wren, harbor_gate_under, s_hale_close, s_wren_close
from ep05 import vane, june, VANE_RIM, JUNE_RIM, s_vane_close
from ep06 import lily, motorboat, gate_house, ring_of_them, control_flooded, YELLOW

EP = dict(num=7, file="WL07_Lily", title="She Held The Gate For Three Years", card="LILY")
VOICES = {"HALE_R": ("bm_george", 0.92, "radio", "HALE (RADIO)"), "WREN_R": ("bf_emma", 0.94, "radio", "WREN (RADIO)"),
          "VANE_R": ("am_onyx", 0.9, "radio", "VANE (RADIO)"), "JUNE_R": ("af_bella", 0.95, "radio", "JUNE (RADIO)"),
          "LILY": ("af_sky", 0.95, "child", "LILY")}
ICE = (0.75, 0.9, 1.0)

# ---------------- shots ----------------
def room(c, t, lily_pose=None, you=True, you_pose=None, water_y=430, climbers=0.0, hands=0.0, moving=0.0, flare=None, glow_k=1.0, radar=True, lily_face=1, radar_x=600, radar_face=1, zoom=1.6, extra=None):
    c.set_source_rgb(0.05, 0.06, 0.08); c.paint()
    c.save(); c.translate(640, 360); c.scale(zoom, zoom); c.translate(-750, -400)
    _room(c, t, lily_pose, you, you_pose, water_y, climbers, hands, moving, flare, glow_k, radar, lily_face, radar_x, radar_face, extra)
    c.restore()

def _room(c, t, lily_pose, you, you_pose, water_y, climbers, hands, moving, flare, glow_k, radar, lily_face, radar_x, radar_face, extra=None):
    c.set_source_rgb(0.05, 0.06, 0.08); c.rectangle(-400, -400, W + 800, H + 800); c.fill()
    glow(c, 820, 300, 520, ICE, 0.2 * glow_k)
    c.set_source_rgb(0.12, 0.13, 0.16); c.rectangle(80, 120, 1120, 260); c.fill()
    for i in range(10):
        for j in range(3):
            on = (i * 7 + j * 3) % 5 == 0
            c.set_source_rgba(0.3, 0.9, 0.6, 0.7) if on else c.set_source_rgba(0.2, 0.2, 0.25, 1)
            c.arc(140 + i * 105, 170 + j * 50, 8, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.02, 0.03, 0.05); c.rectangle(1040, 40, 160, 70); c.fill()
    c.set_source_rgb(0.35, 0.33, 0.3); c.rectangle(800, 260, 24, 240); c.fill()
    c.set_source_rgb(0.7, 0.15, 0.12); c.arc(812, 255, 26, 0, 2 * PI); c.fill()
    text(c, "GATE  MANUAL", 812, 220, 16, (0.9, 0.9, 0.9), 0.7, shadow=False, spacing=3)
    if flare:
        glow(c, flare[0], flare[1], 700, FLARE, 0.3); tint(c, FLARE, 0.08)
    if climbers > 0:
        c.save(); c.rectangle(-100, -100, W + 200, water_y + 100); c.clip()
        for i, x in enumerate((380, 470, 1010, 1110, 580)):
            u = clamp(climbers * 1.4 - i * 0.12)
            if u > 0: climber(c, x, water_y + 120, 170, STAND, 1 if x < 640 else -1, t, a=u)
        c.restore()
    if lily_pose is not None:
        lily(c, 740, water_y + 110, 150, lily_pose, lily_face, t, eyes="white")
    if extra: extra(c)
    if you:
        hero(c, 880, water_y + 140, 190, you_pose or P(lean=0.1, a1=(1.6, 0.4), a2=(0.2, 0.2)), -1, t)
    if radar:
        dog(c, radar_x + 10 * math.sin(t), water_y + 34, 70, radar_face, t, "walk")
    if hands > 0:
        for i in range(10):
            u = clamp(hands * 1.6 - i * 0.07)
            if u <= 0: continue
            sx = 620 + (i % 5) * 75 + (-30 if i < 5 else 30); sy = water_y + 10
            ex, ey = lerp(sx, 812 + (i - 5) * 4, u), lerp(sy, 300 + (i % 5) * 30, u)
            c.set_source_rgba(*UNDER_FILL, 0.9); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(sx, sy + 40); c.line_to(ex, ey); c.stroke()
            c.set_source_rgba(*UNDER_RIM, 0.7); c.set_line_width(2); c.move_to(sx - 4, sy + 40); c.line_to(ex - 4, ey); c.stroke()
    water(c, t, water_y, "night", refl=((800, ICE, 0.4, 200),), seed=92, alpha=0.8, calm=1.0 + 3 * moving)
    if moving > 0:
        c.set_source_rgba(0.8, 0.85, 1, 0.25 * moving); c.set_line_width(2)
        for k in range(8):
            y = water_y + 20 + k * 30; off = (t * 200 * moving + k * 90) % 300
            c.move_to(-50 + off, y); c.line_to(100 + off, y); c.move_to(400 + off, y); c.line_to(560 + off, y); c.move_to(900 + off, y); c.line_to(1040 + off, y); c.stroke()

def lily_close(c, t, look=(-0.2, 0.0), fear=0.0, blink=(2.6,)):
    c.set_source_rgb(0.04, 0.05, 0.07); c.paint()
    glow(c, 800, 300, 500, ICE, 0.25)
    x, y, r = 640, 440, 170
    c.set_source_rgb(*YELLOW); c.arc(x, y - 14, r * 1.32, 0, 2 * PI); c.fill()
    c.set_source_rgba(0.55, 0.42, 0.05, 0.9); c.set_line_width(5); c.arc(x, y - 14, r * 1.32, 0, 2 * PI); c.stroke()
    face_close(c, t, x=x, y=y, r=r, look=look, light="moon", rimcol=ICE, blink_at=blink, fear=fear)
    c.save()
    c.rectangle(0, y + r * 0.5, W, H); c.arc(x, y, r + 8, 0, 2 * PI); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
    c.set_source_rgb(*YELLOW)
    c.move_to(x - 360, H + 10); c.curve_to(x - 330, y + r * 0.95, x + 330, y + r * 0.95, x + 360, H + 10); c.close_path(); c.fill()
    c.restore()
    c.set_source_rgba(0.55, 0.42, 0.05, 0.9); c.set_line_width(5)
    c.move_to(x, y + r * 1.02); c.line_to(x, H); c.stroke()
    for k in range(2):
        c.arc(x + 26, y + r * 1.25 + k * 50, 7, 0, 2 * PI); c.fill()
    water(c, t, 660, "night", seed=88, alpha=0.75)

def lever_close(c, t, hands_k=0.0, pull=0.0, lily_hand=True, you_hand=False, glow_gold=0.0):
    c.set_source_rgb(0.05, 0.06, 0.08); c.paint()
    glow(c, 640, 200, 500, ICE, 0.18)
    if glow_gold > 0: glow(c, 640, 300, 500, GOLD, 0.3 * glow_gold)
    ang = lerp(-0.5, 0.6, pull)
    c.save(); c.translate(640, 620); c.rotate(ang)
    c.set_source_rgb(0.35, 0.33, 0.3); c.rectangle(-22, -520, 44, 520); c.fill()
    c.set_source_rgb(0.7, 0.15, 0.12); c.arc(0, -530, 60, 0, 2 * PI); c.fill()
    c.restore()
    gx, gy = 640 + math.sin(ang) * 420, 620 - math.cos(ang) * 420
    def arm(x0, y0, col_fill, col_rim, w=46):
        c.set_source_rgb(*col_fill); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x0, y0); c.line_to(gx, gy); c.stroke()
        c.set_source_rgba(*col_rim, 0.9); c.set_line_width(4); c.move_to(x0 - w / 2, y0); c.line_to(gx - w / 2, gy); c.stroke()
        c.set_source_rgb(*col_fill); c.arc(gx, gy, w * 0.75, 0, 2 * PI); c.fill()
    if lily_hand: arm(200, 760, INK, YELLOW, 34)
    if you_hand: arm(1080, 760, INK, GOLD, 46)
    if hands_k > 0:
        for i in range(8):
            u = clamp(hands_k * 1.5 - i * 0.1)
            if u <= 0: continue
            x0 = 100 + i * 150; y0 = 780
            ex, ey = lerp(x0, gx + (i - 4) * 6, u), lerp(y0, gy + 40 + (i % 3) * 25, u)
            c.set_source_rgba(*UNDER_FILL, 0.92); c.set_line_width(28); c.move_to(x0, y0); c.line_to(ex, ey); c.stroke()
            c.set_source_rgba(*UNDER_RIM, 0.8); c.set_line_width(3); c.move_to(x0 - 14, y0); c.line_to(ex - 14, ey); c.stroke()
    water(c, t, 620, "night", seed=93, alpha=0.7)

def s_c_lily(c, t, d, K): lily_close(c, t)
def s_c_lever(c, t, d, K): lever_close(c, t, pull=0.05 * math.sin(t * 3))

def s_c_clock(c, t, d, K):
    c.set_source_rgb(0.04, 0.03, 0.04); c.paint()
    c.save(); c.translate(640, 360); c.scale(5.2, 5.2); c.translate(-470, -440)
    clock_tower(c, 470, 760, 1.0, t, "night", 0.0, 11.0 + 40 / 60.0)
    c.restore()

def s_title(c, t, d, K): title_card(c, t, d, ep="EPISODE 7", name=EP["card"])

def s_room(c, t, d, K): room(c, t, lily_pose=P(a1=(1.6, 0.2), a2=(0.2, 0.2)))
def s_room_lily_turned(c, t, d, K): room(c, t, lily_pose=P(a1=(0.3, 0.2), a2=(-0.2, 0.2)))
def s_lily_c(c, t, d, K): lily_close(c, t, look=(0.5, 0.0))

def s_follow_mem(c, t, d, K):
    c.set_source_rgb(0.02, 0.03, 0.06); c.paint()
    water(c, t, 120, "storm", seed=94, alpha=0.95)
    k = seg(t, 0.3, d)
    lily(c, lerp(760, 900, k), 470 + 60 * k, 190, P(lean=0.6, a1=(2.8, 0.2), a2=(2.6, 0.3)), 1, t, eyes=None, rim=YELLOW)
    hero(c, lerp(260, 560, k), 520 + 40 * k, 230, SWIM, 1, t, rot=-PI / 2 * 0.8)
    for i in range(20):
        y = (H - (t * 70 + i * 47) % (H + 40)); x = 100 + (i * 197) % 1100
        c.set_source_rgba(0.5, 0.6, 0.9, 0.25); c.arc(x, y, 2 + i % 4, 0, 2 * PI); c.stroke()
    tint(c, (0.4, 0.4, 0.5), 0.2)

def s_held(c, t, d, K):
    room(c, t, lily_pose=P(lean=0.2, a1=(1.6, 0.2), a2=(1.5, 0.3)), you=False, radar=False)
    for k in range(3):
        text(c, ["1 YEAR", "2 YEARS", "3 YEARS"][k], 640, 80, 30, WHITE, fade(t, k * d / 3, (k + 1) * d / 3, 0.3, 0.3), spacing=4)

def s_radio(c, t, d, K):
    c.set_source_rgb(0.04, 0.05, 0.07); c.paint()
    glow(c, 640, 360, 500, ICE, 0.1)
    radio(c, 640, 560, 4.0, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.0)

def s_slip(c, t, d, K):
    lever_close(c, t, pull=lerp(0.05, -0.6, seg(t, 1.0, 1.6)) + 0.5, lily_hand=t < 1.0)
    if t > 1.0: tint(c, (0.4, 0.5, 0.8), 0.15 * seg(t, 1.0, 1.6))

def s_city_flood(c, t, d, K):
    sky(c, t, "storm", moon_xy=None)
    far_city(c, t, 470, "storm", spire_x=None, beam=False, lit=0.6)
    clock_tower(c, 980, 520, 0.55, t, "storm", 0.0, 0.0)
    k = eout(seg(t, 0.3, d - 0.3))
    water(c, t, lerp(640, 470, k), "storm", seed=96, calm=1.0 + 2 * k)
    if t % 3.1 < 0.12: lightning(c, t, 300, 0, 0.8) if False else tint(c, (0.8, 0.85, 1), 0.25)

def s_sorry(c, t, d, K): lily_close(c, t, look=(0.0, 0.4), blink=(1.2,))

def s_window_ring(c, t, d, K):
    c.set_source_rgb(0.05, 0.06, 0.08); c.paint()
    c.save(); c.rectangle(240, 120, 800, 420); c.clip()
    sky(c, t, "night", moon_xy=(900, 180)); wy = 420
    water(c, t, wy, "night", seed=95)
    c.save(); c.rectangle(0, 0, W, wy + 6); c.clip()
    for i in range(10):
        x = 270 + i * 82 + (20 if i % 2 else 0)
        climber(c, x, wy + 40, 80, STAND, 1 if x < 640 else -1, t, a=0.8)
    for i in range(6):
        x = 300 + i * 140
        climber(c, x, wy + 95, 150, STAND, 1 if x < 640 else -1, t, a=1.0)
    c.restore()
    c.restore()
    c.set_source_rgb(0.2, 0.2, 0.24); c.set_line_width(16); c.rectangle(240, 120, 800, 420); c.stroke()
    c.move_to(640, 120); c.line_to(640, 540); c.stroke()

def s_hum(c, t, d, K):
    s_window_ring(c, t, d, K)
    for i in range(6):
        y = 300 + 30 * math.sin(t + i); x = 300 + i * 120
        c.set_source_rgba(*ICE, 0.25 * (0.5 + 0.5 * math.sin(t * 2 + i))); c.set_line_width(2)
        c.arc(x, y, 20 + 10 * math.sin(t * 3 + i), 0, PI); c.stroke()

def s_boat_wait(c, t, d, K, eyes_turn=0.0):
    sky(c, t, "night", moon_xy=(1100, 110)); wy = 500
    far_city(c, t, wy, "night", spire_x=None)
    gate_house(c, t, wy, 760, 1.0)
    water(c, t, wy, "night", seed=86, refl=((760, ICE, 0.4, 200),))
    ring_of_them(c, t, wy, 760, 16, 560)
    for i in range(12):
        x = 80 + i * 40
        under_eyes(c, x + 30, wy + 40 + 10 * math.sin(i), 10, t, eyes_turn, i + 50, 0.5)
    top = motorboat(c, 160, wy, 0.7, t, lamp=0.0)
    vane(c, 210, top, 90, STAND, 1, t); june(c, 130, top, 85, STAND, 1, t, tablet=False)

def s_vane_r(c, t, d, K):
    sky(c, t, "night", moon_xy=None); dark(c, 0.3)
    face_close(c, t, x=640, look=(0.5, 0.15), light="moon", rimcol=VANE_RIM, blink_at=(2.4,))
    c.set_source_rgb(0.75, 0.1, 0.12); c.move_to(625, 640); c.line_to(655, 640); c.line_to(640, 760); c.close_path(); c.fill()
    c.set_source_rgb(0.12, 0.12, 0.14); c.rectangle(830, 380, 60, 120); c.fill()

def s_radar_bark(c, t, d, K):
    room(c, t, lily_pose=P(a1=(0.3, 0.2), a2=(-0.2, 0.2)))
    glow(c, 600, 430, 120, GOLD, 0.25 * pulses(t, [0.4, 0.9], 0.5))

def s_lily_hope(c, t, d, K): lily_close(c, t, look=(0.4, -0.3), blink=(3.0,))

def s_plan(c, t, d, K):
    room(c, t, lily_pose=P(a1=(1.6, 0.2), a2=(0.2, 0.2)), you_pose=P(lean=0.15, a1=(1.6, 0.3), a2=(1.5, 0.3)))

def s_bell_ready(c, t, d, K):
    belfry(c, t, 0.0, lantern_xy=(780, 470), wy_out=440, eyes_out=1.0)
    wren(c, 520, 600, 200, P(lean=0.05, a1=(2.8, 0.3), a2=(2.6, 0.4)), 1, t, lantern=False)
    hale(c, 220, 600, 160, SIT, 1, t)

def s_moving(c, t, d, K):
    room(c, t, lily_pose=P(a1=(1.6, 0.2), a2=(0.2, 0.2)), moving=seg(t, 0.5, 2.5))

def s_come_in(c, t, d, K):
    room(c, t, lily_pose=P(a1=(1.6, 0.2), a2=(0.2, 0.2)), climbers=seg(t, 0.3, d), moving=1.0)

def s_stand_round(c, t, d, K):
    room(c, t, lily_pose=P(a1=(1.6, 0.2), a2=(0.2, 0.2)), climbers=1.0, moving=0.6)

def s_lever_two(c, t, d, K, strain=0.0):
    lever_close(c, t, pull=0.05 + 0.04 * math.sin(t * 20) * strain, lily_hand=True, you_hand=True)

def s_bell_count(c, t, d, K):
    times = [K.vs(i) for i in range(len(K.v))]
    p = pulses(t, times, 1.2)
    belfry(c, t, 0.3 * math.sin(t * 2.6), lantern_xy=(780, 470), wy_out=440, eyes_out=1.0, gold=p)
    wren(c, 520, 600, 200, P(lean=0.3, l1=(0.6, 0.6), l2=(-0.3, 0.3), a1=(2.0, 0.3), a2=(1.8, 0.4)), 1, t, lantern=False)

def s_strain(c, t, d, K):
    times = [K.vs(i) for i in range(len(K.v))]
    lever_close(c, t, pull=0.05 + 0.05 * math.sin(t * 25), lily_hand=True, you_hand=True, glow_gold=pulses(t, times, 0.8))

def s_hands(c, t, d, K):
    lever_close(c, t, hands_k=seg(t, 0.8, d - 0.5), pull=0.05 + 0.04 * math.sin(t * 25), lily_hand=True, you_hand=True)

def s_end(c, t, d, K):
    end_card(c, t, d, "WOULD YOU LET THEM HELP?", "NEXT: EPISODE 8 (FINALE)", "THE TWELFTH BELL")

def s_radar_to_lily(c, t, d, K):
    k = eout(seg(t, 0.3, min(d - 0.5, 3.2)))
    room(c, t, lily_pose=P(a1=(0.3, 0.2), a2=(-0.2, 0.2)), lily_face=1, radar_x=lerp(560, 660, k))

def s_radar_pat(c, t, d, K):
    room(c, t, lily_pose=P(lean=0.25, a1=(1.0, 0.3), a2=(0.2, 0.2)), lily_face=-1, radar_x=665, radar_face=1)
    glow(c, 690, 450, 140, GOLD, 0.12 + 0.05 * math.sin(t * 2))

UC = [(30, 120, 300), (170, 95, 430), (285, 140, 260), (445, 110, 390), (575, 165, 300), (760, 100, 470), (880, 135, 280), (1035, 115, 370), (1165, 110, 300)]
def s_under_city(c, t, d, K):
    c.set_source_rgb(0.01, 0.025, 0.06); c.paint()
    for k in range(5):
        x = 150 + k * 260 + 30 * math.sin(t * 0.3 + k)
        c.set_source_rgba(0.5, 0.65, 0.9, 0.05); c.move_to(x - 20, 0); c.line_to(x + 20, 0); c.line_to(x + 140, H); c.line_to(x - 70, H); c.close_path(); c.fill()
    for i, (bx, bw, bh) in enumerate(UC):
        c.set_source_rgb(0.04, 0.07, 0.13); c.rectangle(bx, H - bh, bw, bh); c.fill()
        c.set_source_rgba(0.15, 0.3, 0.55, 0.5); c.set_line_width(2); c.rectangle(bx, H - bh, bw, bh); c.stroke()
        for wy_ in range(int(H - bh + 30), H - 60, 50):
            for wx in range(int(bx + 14), int(bx + bw - 20), 34):
                r = (wx * 7 + wy_ * 13 + i) % 9
                if r == 0:
                    under_eyes(c, wx + 7, wy_ + 9, 5, t, 0.6 + 0.3 * math.sin(t * 0.7 + wx), wx + wy_)
                else:
                    c.set_source_rgba(0.1, 0.18, 0.3, 0.8); c.rectangle(wx, wy_, 14, 18); c.fill()
    for i in range(13):
        climber(c, 50 + i * 98, H + 8, 62, STAND, 1 if i % 2 else -1, t, a=0.65)
    for i in range(26):
        y = H - (t * 50 + i * 61) % (H + 40); x = 40 + (i * 173) % 1200 + 6 * math.sin(t * 2 + i)
        c.set_source_rgba(0.6, 0.75, 1.0, 0.3); c.set_line_width(1.5); c.arc(x, y, 2 + i % 4, 0, 2 * PI); c.stroke()
    c.set_source_rgba(0.6, 0.75, 0.95, 0.18); c.rectangle(0, 0, W, 26); c.fill()
    tint(c, (0.2, 0.35, 0.7), 0.1)

BP = (0.06, 0.16, 0.32)
def s_two_levers(c, t, d, K):
    c.set_source_rgb(*BP); c.paint()
    c.set_source_rgba(0.6, 0.75, 1, 0.12); c.set_line_width(1)
    for x in range(0, W, 40): c.move_to(x, 0); c.line_to(x, H)
    for y in range(0, H, 40): c.move_to(0, y); c.line_to(W, y)
    c.stroke()
    text(c, "HARBOR GATE  /  SLUICE CONTROL  /  REV. C", 640, 70, 24, (0.85, 0.92, 1), 0.9, shadow=False, spacing=3)
    c.set_source_rgba(0.85, 0.92, 1, 0.8); c.set_line_width(3)
    c.rectangle(140, 480, 1000, 30); c.stroke()
    for i, lx in enumerate((420, 860)):
        c.move_to(lx, 480); c.line_to(lx + 60, 250); c.stroke(); c.arc(lx + 60, 240, 16, 0, 2 * PI); c.stroke()
        fig(c, lx - 80, 480, 170, P(lean=0.15, a1=(1.7, 0.3), a2=(1.6, 0.3)), 1, rim=(0.85, 0.92, 1), fill=BP, rimw=1.0)
        text(c, "OPERATOR %d" % (i + 1), lx - 20, 545, 22, (0.85, 0.92, 1), 0.9, shadow=False, spacing=2)
    k = seg(t, 2.0, 2.4)
    if k > 0:
        c.set_source_rgba(0.95, 0.2, 0.15, k); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(730, 250); c.line_to(990, 520); c.move_to(990, 250); c.line_to(730, 520); c.stroke()
    k2 = seg(t, 2.6, 3.0)
    if k2 > 0:
        c.save(); c.translate(860, 160); c.rotate(-0.12); c.scale(lerp(1.4, 1.0, k2), lerp(1.4, 1.0, k2))
        c.set_source_rgba(0.95, 0.2, 0.15, k2); c.set_line_width(5); c.rectangle(-170, -40, 340, 80); c.stroke()
        text(c, "CUT  -  BUDGET", 0, 14, 38, (0.95, 0.2, 0.15), k2, shadow=False, spacing=4)
        c.restore()

def s_two_levers_cut(c, t, d, K): s_two_levers(c, t + 3.0, d, K)

def s_wren_oil(c, t, d, K, hale_on=False):
    belfry(c, t, 0.0, lantern_xy=(-900, -900), wy_out=440, eyes_out=1.0)
    fl = clamp(0.55 + 0.25 * math.sin(t * 13) + 0.15 * math.sin(t * 31) - 0.05 * t)
    if hale_on: hale(c, 220, 600, 160, SIT, 1, t)
    wren(c, 520, 600, 200, P(lean=0.05, a1=(2.8, 0.3), a2=(0.9, 0.4)), 1, t, lantern=False)
    lantern_draw(c, 640, 500, 18, t, a=max(0.2, fl))
    dark(c, 0.4 * (1 - fl))
    for i in range(3):
        u = 0.6 + 0.4 * math.sin(t * 1.3 + i)
        under_eyes(c, 60 + i * 50, 470 + i * 30, 8, t, (1 - fl) * u, 70 + i)

def s_wren_oil_hale(c, t, d, K): s_wren_oil(c, t, d, K, hale_on=True)

def s_thermal_self(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.09); c.paint()
    glow(c, 640, 430, 420, (0.2, 0.35, 1.0), 0.35)
    fig(c, 640, 690, 330, breathe(STAND, t), 1, rim=(0.45, 0.65, 1.0), fill=(0.08, 0.16, 0.55), pack=True, rimw=1.1)
    for i in range(40):
        y = (i * 37) % H; c.set_source_rgba(0.4, 0.6, 1, 0.05); c.rectangle(0, y + (t * 30) % 37, W, 2); c.fill()
    text(c, "11°C", 1030, 220, 96, ICE, fade(t, 0.3, d, 0.4, 0.3), spacing=2)
    text(c, "HARBOR FLOOR: 11°C", 1030, 290, 24, (0.6, 0.75, 1), fade(t, 1.2, d, 0.4, 0.3), shadow=False, spacing=3)

def s_room_rising(c, t, d, K):
    room(c, t, lily_pose=P(a1=(1.6, 0.2), a2=(0.2, 0.2)), you_pose=P(lean=0.15, a1=(1.6, 0.3), a2=(1.5, 0.3)))
    water(c, t, lerp(425, 395, seg(t, 0.2, d)), "night", seed=97, alpha=0.55, refl=((800, ICE, 0.3, 160),))

def s_wren_dark(c, t, d, K):
    times = [K.vs(i) for i in range(len(K.v))] + [0.6, 2.4, 4.2]
    p = pulses(t, times, 0.9)
    belfry(c, t, 0.3 * math.sin(t * 2.6), lantern_xy=(-900, -900), wy_out=440, eyes_out=1.0, gold=p * 0.6)
    wren(c, 520, 600, 200, P(lean=0.3, l1=(0.6, 0.6), l2=(-0.3, 0.3), a1=(2.0, 0.3), a2=(1.8, 0.4)), 1, t, lantern=False)
    dark(c, 0.55 - 0.25 * p)
    for i in range(5):
        under_eyes(c, 80 + i * 70, 430 + (i % 2) * 40, 9, t, 0.9, 80 + i)

AMB_ROOM = dict(room=0.6, deep=0.5, water=0.3)

BEATS = [
    # ---- COLD OPEN ----
    B(s_c_lily, "She's been standing in this room for three years.", fadein=0.8, mus="dread", amb=AMB_ROOM, chapter="The gate house",
      hud=dict(water=7, flares=2, clock="11:38 PM")),
    B(s_c_lever, "Holding one lever. With both hands.", sfx=[(0.4, "knock", dict(g=0.2))]),
    B(s_c_lever, "If she lets go, the sea comes in.", cam=dict(z=(1.1, 1.25)), sfx=[("ve+0.2", "surge", dict(dur=2, g=0.35))]),
    B(s_c_clock, "And in twenty minutes, this room will be under water.", sfx=[(0.4, "tick", dict(g=0.4, f=1500)), (1.4, "tick", dict(g=0.4, f=1500)),
                                                                           ("ve+0.2", "braam", dict(g=0.3, dur=3))]),
    B(s_title, None, dur=4.3, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=196))]),
    # ---- LILY ----
    B(s_radar_to_lily, "Radar doesn't wait for you. He paddles straight past you, across the flooded room, right up to her.", lead=0.6, fadein=0.5,
      mus="tender", chapter="Lily", hud=dict(water=7, flares=2, clock="11:39 PM"), sfx=[(0.4, "paddle", dict(g=0.2)), (1.6, "paddle", dict(g=0.2))]),
    B(s_radar_pat, [("LILY", "Radar? You got so big.")], lead=0.6, min=3.6, sfx=[(0.3, "whimper", dict(g=0.3))]),
    B(s_radar_pat, "The dog who waited three years presses his head into her hand. Her hand is ice cold. He doesn't care."),
    B(s_room_lily_turned, [("LILY", "I knew you'd come back. You followed me in.")], lead=0.6),
    B(s_follow_mem, "She remembers you. The stranger with the backpack who ran into the water after her.", sfx=[(0.3, "bubbles", dict(dur=3, g=0.2))]),
    B(s_lily_c, [("LILY", "It was so cold. And then it wasn't cold anymore. And then I was here.")], lead=0.5),
    B(s_lily_c, [("LILY", "Did you see it? Down there?")], lead=0.5, min=3.2),
    B(s_under_city, "Under the harbor there's another city. The same streets. The same windows. Everyone who ever went into the water is still standing in them.",
      chapter="Under the harbor", mus="mystery", cam=dict(z=(1.0, 1.15)), amb=dict(deep=0.8, water=0.1, room=0.0),
      sfx=[(0.3, "bubbles", dict(dur=4, g=0.25)), (1.0, "eyes", dict(g=0.25))]),
    B(s_under_city, [("LILY", "Nobody sleeps down there. They just stand and wait for the bell.")], lead=0.4, cam=dict(z=(1.15, 1.25))),
    B(s_under_city, "Three years ago, you were down there too. Standing in a window. Until six nights ago, when the bell stopped, and you walked back up.",
      cam=dict(z=(1.25, 1.4), c0=(760, 420)), sfx=[(0.5, "heart", dict(dur=5, bpm=60, g=0.35))]),
    B(s_lily_c, [("LILY", "I called you. When I got tired, I called and called. You were the only one who came up.")], lead=0.5, amb=AMB_ROOM),
    B(s_lily_c, [("LILY", "The big gate was breaking. So I held it.")], lead=0.4, min=3.6),
    B(s_held, "Three years ago, the Harbor Gate didn't fail all at once. A seven-year-old in a yellow raincoat held it shut. With both hands.",
      mus="hope", sfx=[(0.5, "tick", dict(g=0.2)), (2.5, "tick", dict(g=0.2)), (4.5, "tick", dict(g=0.2))]),
    B(s_radio, [("HALE_R", "That's the sluice lever. If it stayed half-closed all this time, only the harbor flooded. That's why the city held.")], lead=0.4,
      sfx=[(0.2, "static", dict(dur=7, g=0.08))]),
    B(s_radio, [("HALE_R", "My gate didn't hold the sea for three years. She did.")], lead=0.4),
    B(s_two_levers, "But that gate was never meant to be held by one person.", chapter="The second lever", mus="mystery", min=4.0),
    B(s_two_levers, [("HALE_R", "I designed it for two operators. Every midnight. One on the bell, one on the lever.")], lead=0.4,
      sfx=[(0.2, "static", dict(dur=5, g=0.06)), ("ve-0.3", "impact", dict(g=0.4, size=0.5)), ("ve+0.1", "sting", dict(g=0.2))]),
    B(s_two_levers_cut, [("HALE_R", "Somebody decided one was enough. To save money.")], lead=0.4),
    B(s_vane_r, [("VANE_R", "...It was me. I cut the second operator. I signed it myself.")], lead=0.8, mus="tender"),
    B(s_vane_r, [("VANE_R", "And my little girl ended up doing both jobs for three years.")], lead=0.5),
    B(s_hale_close, [("HALE_R", "I quit over it, Vane. I should have done a lot more than quit.")], lead=0.5),
    B(s_lily_c, [("LILY", "Six nights ago, I got so tired. I let go. Just for one second.")], lead=0.5, mus="dread"),
    B(s_slip, "The lever slipped up.", min=3.6, sfx=[(1.0, "impact", dict(g=0.4, size=0.6)), (1.1, "surge", dict(dur=2, g=0.4))]),
    B(s_city_flood, "And that was the night the old clock stopped. And the water came for the whole city.", cam=dict(z=(1.0, 1.08)),
      sfx=[(0.5, "surge", dict(dur=4, g=0.5)), (1.0, "bell", dict(g=0.15, f=196))]),
    B(s_sorry, [("LILY", "I'm sorry.")], lead=0.8, min=3.4),
    B(s_room_lily_turned, "You tell her it isn't her fault. She was seven. She held back the sea for three years.", mus="tender"),
    B(s_room_lily_turned, "Nobody could have held on longer than that. Nobody.", cam=dict(z=(1.1, 1.2), c0=(760, 430))),
    B(s_lily_c, [("LILY", "You're nice. Daddy said strangers weren't nice.")], lead=0.5),
    # ---- THE OTHERS ----
    B(s_lily_c, [("LILY", "They're not bad, you know. The ones outside.")], lead=0.5, chapter="The others", mus="mystery"),
    B(s_window_ring, [("LILY", "They're just cold. They want everybody to be together. They don't understand that it hurts.")], lead=0.4),
    B(s_window_ring, "The rings of them outside. Hundreds. Standing in the water all night. Not waiting to get in. Waiting for her.",
      cam=dict(z=(1.0, 1.1), c0=(640, 330))),
    B(s_hum, [("LILY", "They hum to me at night. So I'm not lonely.")], lead=0.5, sfx=[(0.3, "sting", dict(g=0.12, chord=[196, 246.9, 293.7], dur=4))]),
    B(s_hum, "Rule eight was never about you. They make way for you because you're one of hers.", min=5.0),
    # ---- VANE ----
    B(s_radio, [("JUNE_R", "Is she there? Is it really her?")], lead=0.4, chapter="Daddy", sfx=[(0.2, "static", dict(dur=4, g=0.08))]),
    B(s_radio, "You don't answer. You just hold the radio out toward Lily.", min=4.0),
    B(s_boat_wait, "Out in the boat, Vane takes the radio from June. His hands are shaking.", cam=dict(z=(1.2, 1.5), c0=(300, 420), c1=(220, 420))),
    B(s_vane_r, [("VANE_R", "Lily? ...It's Daddy.")], lead=0.8, min=4.0, mus="tender"),
    B(s_lily_hope, [("LILY", "Daddy?")], lead=0.8, min=3.4),
    B(s_lily_hope, [("LILY", "Is Radar okay? I lost him.")], lead=0.5),
    B(s_radar_bark, "Radar barks so loud it echoes off every wall.", sfx=[(0.4, "bark", dict(g=0.5, seed=7)), (0.9, "bark", dict(g=0.5, seed=8))]),
    B(s_vane_r, [("VANE_R", "He's okay, sweetheart. He found his way home. And then he went out and found you.")], lead=0.5),
    B(s_lily_hope, [("LILY", "Are you mad at me?")], lead=0.5),
    B(s_vane_r, [("VANE_R", "No. Never. Not for one second. I'm coming to get you.")], lead=0.4),
    B(lambda c, t, d, K: s_boat_wait(c, t, d, K, eyes_turn=seg(t, 0.5, 2.0)), "Outside, a thousand red eyes turn toward the boat.", mus="dread",
      sfx=[(0.5, "eyes", dict(g=0.5)), (0.6, "growl", dict(dur=2.5, g=0.25, f0=55))]),
    B(lambda c, t, d, K: s_boat_wait(c, t, d, K, eyes_turn=1.0), [("JUNE_R", "Vane, sit down. Sit down! They're all looking at us.")], lead=0.3,
      sfx=[(0.2, "static", dict(dur=3, g=0.08))]),
    B(s_lily_c, [("LILY", "Daddy, don't come in the water! They'll want you to stay!")], lead=0.3),
    B(s_vane_r, [("VANE_R", "...Okay. Okay. Then tell me what to do.")], lead=0.5),
    # ---- THE PLAN ----
    B(s_radio, [("HALE_R", "Listen to me. All of you. The gate was built to close on the twelfth bell.")], lead=0.4, chapter="The plan", mus="tension",
      hud=dict(water=7, flares=2, clock="11:51 PM"), sfx=[(0.2, "static", dict(dur=6, g=0.08))]),
    B(s_radio, [("HALE_R", "The counterweights drop on the last ring. Pull the lever at that exact moment and the gate seals. Forever.")], lead=0.3),
    B(s_radio, [("HALE_R", "Pull it at any other time, and it won't hold.")], lead=0.3),
    B(s_bell_ready, [("WREN_R", "Then I ring. You pull. On twelve.")], lead=0.4, amb=dict(room=0.6, deep=0.3)),
    B(s_plan, "Wren in the tower. Hale counting. Vane and June in the boat. You and Lily on the lever.", amb=AMB_ROOM),
    B(s_plan, "You ask her what happens to her when the gate closes.", mus="tender"),
    B(s_lily_c, [("LILY", "I don't know. Maybe I get to be warm again.")], lead=0.6),
    B(s_lily_c, [("LILY", "What happens to you?")], lead=0.6, min=3.2),
    B(s_thermal_self, "You don't know either. You're eleven degrees. The same as the bottom of the harbor.", mus="dread",
      sfx=[(0.3, "heart", dict(dur=6, bpm=48, g=0.4))]),
    B(s_thermal_self, "Maybe when the gate closes, you go back down with the others. You decide you'll pull anyway."),
    B(s_radio, [("JUNE_R", "We're holding the boat right outside the door. We are not leaving without you. Either of you.")], lead=0.4,
      sfx=[(0.2, "static", dict(dur=5, g=0.07))]),
    B(s_plan, "Eight minutes.", min=3.0, hud=dict(water=7, flares=2, clock="11:52 PM"), sfx=[(0.3, "tick", dict(g=0.35)), (1.3, "tick", dict(g=0.35))]),
    B(s_wren_oil, "In the clock tower, Wren's lantern is down to the last inch of oil.", mus="tension", amb=dict(room=0.6, wind=0.4),
      sfx=[(0.5, "crackle", dict(dur=3, g=0.2))]),
    B(s_wren_oil, [("WREN_R", "Lantern's going. They're on the stairs. I'll hold the rope in the dark if I have to.")], lead=0.4),
    B(s_wren_oil_hale, [("HALE_R", "Then I'll count for you. Out loud. Don't you dare stop.")], lead=0.4),
    B(s_room_rising, "Eleven fifty-five. The water in the room is up to Lily's chest.", amb=AMB_ROOM, hud=dict(water=7, flares=2, clock="11:55 PM"),
      sfx=[(0.4, "surge", dict(dur=3, g=0.25))]),
    B(s_room_rising, [("LILY", "It's okay. It doesn't hurt me anymore.")], lead=0.5),
    # ---- MIDNIGHT ----
    B(s_moving, "Then something happens that hasn't happened since you woke up on that roof.", chapter="Midnight", mus="dread"),
    B(s_moving, "The water starts to move.", min=3.8, sfx=[(0.5, "whoosh", dict(dur=3, g=0.3, lo=80, hi=500)), (0.6, "bubbles", dict(dur=3, g=0.25, rate=20))]),
    B(s_come_in, "Through the door. Through the windows. The others are coming in.", sfx=[(0.3, "steps", dict(dur=5, rate=1.4, kind="wet", g=0.35)), (0.5, "eyes", dict(g=0.4))]),
    B(s_come_in, "They don't touch you. They don't touch Lily. They stand around you in the water. Close. Closer.", cam=dict(z=(1.0, 1.1)),
      sfx=[(0.4, "heart", dict(dur=6, bpm=96, g=0.45))]),
    B(s_stand_round, [("LILY", "It's okay. They just want to watch.")], lead=0.4),
    B(s_lever_two, "You put your hands on the lever, next to hers. It's cold. Colder than the water.", hud=dict(water=7, flares=2, clock="11:59 PM")),
    B(s_lever_two, [("LILY", "On twelve. Not before.")], lead=0.4),
    B(s_lever_two, "And far away, across the harbor, the bell begins to ring.", mus="tension",
      sfx=[("v+1.8", "bell", dict(g=0.4))], cam=dict(z=(1.0, 1.1))),
    B(s_bell_count, [("HALE_R", "One. Two. Three.")], lead=0.4, hud=None,
      sfx=[("v0", "bell", dict(g=0.5)), ("v1", "bell", dict(g=0.5)), ("v2", "bell", dict(g=0.5))]),
    B(lambda c, t, d, K: s_lever_two(c, t, d, K, strain=1.0), "You pull. The lever doesn't move. Not an inch.", sfx=[(0.3, "knock", dict(g=0.3)), (0.4, "growl", dict(dur=2, g=0.1, f0=60))]),
    B(s_strain, [("HALE_R", "Four. Five.")], lead=0.3, sfx=[("v0", "bell", dict(g=0.5)), ("v1", "bell", dict(g=0.5))]),
    B(s_strain, [("HALE_R", "Six. Seven. Eight.")], lead=0.3, sfx=[("v0", "bell", dict(g=0.5)), ("v1", "bell", dict(g=0.55)), ("v2", "bell", dict(g=0.55))]),
    B(s_strain, "Lily pulls so hard her feet come off the floor. You pull until your arms shake.", sfx=[(0.5, "heart", dict(dur=4, bpm=130, g=0.5))]),
    B(s_wren_dark, "In the tower, the lantern goes out. Wren keeps ringing in total darkness. Hale keeps counting.", amb=dict(room=0.5, wind=0.4),
      sfx=[(0.3, "hiss", dict(g=0.25, dur=1.0)), (0.6, "bell", dict(g=0.3)), (2.4, "bell", dict(g=0.3)), (4.2, "bell", dict(g=0.3))]),
    B(s_strain, [("HALE_R", "Nine. Ten.")], lead=0.3, sfx=[("v0", "bell", dict(g=0.6)), ("v1", "bell", dict(g=0.6))]),
    B(s_strain, "It won't move. Not with just the two of you.", mus="silence", min=3.6),
    B(s_strain, [("HALE_R", "Eleven.")], lead=0.4, min=2.8, sfx=[("v0", "bell", dict(g=0.65))]),
    B(s_hands, "And then, all around you, cold hands rise out of the water.", mus="dread",
      sfx=[(0.5, "bubbles", dict(dur=3, g=0.3, rate=25)), (0.8, "riser", dict(dur=3, g=0.35))]),
    B(s_hands, "And close around the lever. Right beside yours.", min=4.6, fadeout=0.8, sfx=[("ve+0.3", "impact", dict(g=0.6, size=1.1))]),
    B(s_end, "Episode eight. The finale. The Twelfth Bell.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=196))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 1.0
    lever_close(c, t, hands_k=1.0, pull=0.05, lily_hand=True, you_hand=True)
    vignette(c, 0.5)
    text(c, "THEY", 1000, 120, 80, WHITE, 1.0)
    text(c, "HELPED?", 1000, 210, 80, ICE, 1.0)

def thumb2(c):
    t = 1.0
    c.save(); c.translate(-250, 0); lily_close(c, t, look=(0.3, 0.0), blink=()); c.restore()
    vignette(c, 0.45)
    text(c, "3 YEARS", 960, 300, 76, WHITE, 1.0)
    text(c, "HOLDING ON", 960, 390, 60, YELLOW, 1.0)

def thumb3(c):
    t = 1.0
    room(c, t, lily_pose=P(a1=(1.6, 0.2), a2=(0.2, 0.2)), climbers=1.0, moving=0.6)
    vignette(c, 0.5)
    text(c, "DON'T LET GO", 640, 640, 72, WHITE, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Episode 7 — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. She Held The Gate For Three Years (33 chars)  ← recommended
2. Lily | The Waterline Ep. 7
3. A Seven-Year-Old Held Back The Sea

Playlist: **The Waterline | Episode 7**

## Description
Lily has been standing in the flooded gate house for three years, holding the sluice lever with both hands. Six nights ago she let go for one second.

Now her father is on the radio from the boat outside, Wren is in the clock tower waiting to ring, Hale is counting, and the room goes under water at midnight. The gate only seals on the twelfth bell, and the lever won't move.

Would you let them help? Tell us in the comments.

Chapters
{ch}

Previously: Episode 6, The Girl In The Yellow Raincoat. Next: the finale, Episode 8, The Twelfth Bell.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, flood survival, emotional animation, survival story animated, stick figure animation, dark survival story, animated mystery, plot twist animation, the waterline, stickman series

## Pinned comment
Lily says the ones in the water aren't bad, just cold. Now their hands are on the lever. What happens on the twelfth bell?

## Thumbnails (in this folder)
- thumb1: the red lever with Lily's hand, your hand, and cold blue hands rising from the water. Text "THEY / HELPED?". Recommended main.
- thumb2: Lily's face in her yellow hood, white eyes. Text "3 YEARS / HOLDING ON".
- thumb3: the gate room with the others standing in the water. Text "DON'T LET GO".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
