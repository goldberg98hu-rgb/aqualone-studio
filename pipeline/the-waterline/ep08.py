# THE WATERLINE - Episode 8 (Season 1 finale): "The Twelfth Bell"
from common import *
from core import B
from ep02 import hale, HALE_RIM, td_cam
from ep04 import lantern_draw, LANT, belfry, wren, s_hale_close, s_wren_close, WREN_RIM
from ep05 import vane, june, VANE_RIM, JUNE_RIM
from ep06 import lily, motorboat, gate_house, YELLOW
from ep07 import room, lily_close, lever_close, s_vane_r, s_radio, ICE, s_window_ring

EP = dict(num=8, file="WL08_The_Twelfth_Bell", title="The Twelfth Bell (Season Finale)", card="THE TWELFTH BELL")
VOICES = {"HALE_R": ("bm_george", 0.92, "radio", "HALE (RADIO)"), "WREN_R": ("bf_emma", 0.94, "radio", "WREN (RADIO)"),
          "VANE_R": ("am_onyx", 0.9, "radio", "VANE (RADIO)"), "JUNE_R": ("af_bella", 0.95, "radio", "JUNE (RADIO)"),
          "HALE": ("bm_george", 0.92, "narrator", "HALE"), "VANE": ("am_onyx", 0.9, "narrator", "VANE"),
          "JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "LILY": ("af_sky", 0.95, "child", "LILY"),
          "WATER": ("af_sky", 0.85, "far", None), "STRANGER_R": ("bm_lewis", 0.92, "radio", "UNKNOWN (RADIO)")}
WARM = (1.0, 0.72, 0.4)
AMB_ROOM = dict(room=0.6, deep=0.5, water=0.3)
AMB_DAWN = dict(water=0.6, wind=0.35, room=0.0, deep=0.0)

# ---------------- shots ----------------
def s_c_hands(c, t, d, K): lever_close(c, t, hands_k=1.0, pull=0.05 + 0.04 * math.sin(t * 25), lily_hand=True, you_hand=True)

def s_bell12(c, t, d, K):
    p = pulses(t, [0.9], 2.0)
    belfry(c, t, 0.45 * math.sin(t * 2.2), lantern_xy=(-900, -900), wy_out=440, eyes_out=1.0, gold=p)
    wren(c, 520, 600, 200, P(lean=0.35, l1=(0.6, 0.6), l2=(-0.3, 0.3), a1=(1.6, 0.3), a2=(1.4, 0.4)), 1, t, lantern=False)
    hale(c, 220, 600, 160, SIT, 1, t)
    dark(c, 0.35 * (1 - p))

def s_title(c, t, d, K): title_card(c, t, d, ep="EPISODE 8  /  SEASON FINALE", name=EP["card"])

def s_pull(c, t, d, K):
    k = ease(seg(t, 0.5, 1.6))
    lever_close(c, t, hands_k=1.0, pull=lerp(0.05, 1.0, k), lily_hand=True, you_hand=True, glow_gold=pulses(t, [1.6], 1.5))

def gate_scene(c, t, k, eyes_a=1.0, weights=0.0):
    c.set_source_rgb(0.01, 0.025, 0.06); c.paint()
    for i in range(4):
        x = 200 + i * 300 + 20 * math.sin(t * 0.4 + i)
        c.set_source_rgba(0.5, 0.65, 0.9, 0.04); c.move_to(x - 20, 0); c.line_to(x + 20, 0); c.line_to(x + 140, H); c.line_to(x - 80, H); c.close_path(); c.fill()
    c.set_source_rgb(0.05, 0.08, 0.13); c.rectangle(0, 640, W, 80); c.fill()
    for (hx, sgn) in ((150, 1), (1130, -1)):
        c.set_source_rgb(0.12, 0.14, 0.18); c.rectangle(hx - 40 if sgn > 0 else hx, 160, 40, 480); c.fill()
        ang = lerp(1.25, 0.0, k) * sgn
        c.save(); c.translate(hx, 640); c.rotate(-ang)
        c.set_source_rgb(0.22, 0.25, 0.3); c.rectangle(0 if sgn > 0 else -490, -470, 490, 460); c.fill()
        c.set_source_rgba(0.5, 0.6, 0.75, 0.35); c.set_line_width(4)
        for j in range(1, 5):
            c.move_to(0, -470 + j * 92); c.line_to(490 * sgn, -470 + j * 92)
        c.stroke()
        c.restore()
    for (wx, delay) in ((420, 0.0), (860, 0.15)):
        y = lerp(-60, 360, ein(clamp((weights - delay) / 0.85)))
        c.set_source_rgba(0.6, 0.6, 0.65, 0.6); c.set_line_width(3); c.move_to(wx, -20); c.line_to(wx, y); c.stroke()
        c.set_source_rgb(0.3, 0.3, 0.34); c.rectangle(wx - 70, y, 140, 120); c.fill()
        c.set_source_rgba(0.7, 0.7, 0.75, 0.5); c.set_line_width(3); c.rectangle(wx - 70, y, 140, 120); c.stroke()
    for i in range(16):
        x = 60 + i * 76
        under_eyes(c, x, 560 + (i % 3) * 30, 9, t, eyes_a * (0.6 + 0.3 * math.sin(t + i)), 120 + i)
    for i in range(30):
        y = H - (t * 80 + i * 47) % (H + 40); x = 40 + (i * 157) % 1200 + 8 * math.sin(t * 2 + i)
        c.set_source_rgba(0.6, 0.75, 1.0, 0.25); c.set_line_width(1.5); c.arc(x, y, 2 + i % 4, 0, 2 * PI); c.stroke()

def s_weights(c, t, d, K): gate_scene(c, t, 0.0, weights=seg(t, 0.4, d - 0.5))
def s_gate_close(c, t, d, K):
    k = ein(seg(t, 0.3, 2.4))
    gate_scene(c, t, k, weights=1.0)
    if 2.3 < t < 2.6: tint(c, (0.7, 0.8, 1.0), 0.3)

def s_lever_down(c, t, d, K): lever_close(c, t, hands_k=1.0, pull=1.0, lily_hand=True, you_hand=True, glow_gold=0.4 + 0.2 * math.sin(t))

def s_room_still(c, t, d, K): room(c, t, lily_pose=P(a1=(1.6, 0.2), a2=(0.2, 0.2)), climbers=1.0, moving=0.0)
def s_lily_c(c, t, d, K): lily_close(c, t, look=(0.4, -0.1))
def s_lily_warm(c, t, d, K):
    lily_close(c, t, look=(0.3, -0.2), blink=(1.4, 3.8))
    glow(c, 640, 420, 420, WARM, 0.12 * seg(t, 0.0, d))

def s_tower_cheer(c, t, d, K):
    belfry(c, t, 0.05 * math.sin(t), lantern_xy=(-900, -900), wy_out=440, eyes_out=0.4)
    glow(c, 640, 0, 600, (0.6, 0.7, 1.0), 0.15)
    wren(c, 520, 600, 200, P(a1=(2.8, 0.2), a2=(2.6, 0.3)), 1, t, lantern=False)
    hale(c, 300, 600, 170, ARMSUP if (t % 1.2) < 0.6 else STAND, 1, t)

def s_release(c, t, d, K):
    k = seg(t, 0.4, d - 0.3)
    room(c, t, lily_pose=P(a1=(1.6, 0.2), a2=(0.2, 0.2)), climbers=1.0, hands=1.0 - k)

def s_sink(c, t, d, K):
    k = seg(t, 0.3, d)
    room(c, t, lily_pose=P(a1=(0.3, 0.2), a2=(-0.2, 0.2)), climbers=1.0 - k)

def s_room_empty(c, t, d, K): room(c, t, lily_pose=P(a1=(1.0, 0.3), a2=(0.2, 0.2)), lily_face=1)

def s_eyes_close(c, t, d, K):
    c.set_source_rgb(0.05, 0.06, 0.08); c.paint()
    c.save(); c.rectangle(240, 120, 800, 420); c.clip()
    sky(c, t, "night", moon_xy=(900, 180)); wy = 420
    water(c, t, wy, "night", seed=95, calm=0.5)
    for i in range(18):
        x = 270 + (i % 9) * 88 + (20 if i >= 9 else 0); y = wy + 20 + (i // 9) * 40
        a = 1.0 - clamp((t - 0.6 - i * 0.22) / 0.5)
        under_eyes(c, x, y, 10 - 3 * (i // 9), t, a, 140 + i)
    c.restore()
    c.set_source_rgb(0.2, 0.2, 0.24); c.set_line_width(16); c.rectangle(240, 120, 800, 420); c.stroke()
    c.move_to(640, 120); c.line_to(640, 540); c.stroke()

def s_calm_water(c, t, d, K):
    sky(c, t, "night", moon_xy=(900, 160))
    far_city(c, t, 470, "night", spire_x=1080, beam=False, lit=0.6)
    water(c, t, 470, "night", seed=98, calm=0.3, refl=((900, (0.9, 0.9, 1.0), 0.5, 120),))

def vane_wade(c, t, x, pose=None):
    def extra(cc):
        vane(cc, x, 430 + 140, 200, pose or walk(t * 1.2), 1, t)
    return extra

def s_door(c, t, d, K):
    k = seg(t, 0.3, d)
    room(c, t, lily_pose=P(a1=(0.3, 0.2), a2=(-0.2, 0.2)), lily_face=-1, extra=vane_wade(c, t, lerp(360, 560, k)))

def s_door_still(c, t, d, K):
    room(c, t, lily_pose=P(a1=(0.3, 0.2), a2=(-0.2, 0.2)), lily_face=-1, extra=vane_wade(c, t, 600, P(a1=(1.2, 0.3), a2=(1.0, 0.3))))

def s_hug(c, t, d, K, radar_run=False):
    c.set_source_rgb(0.05, 0.06, 0.08); c.paint()
    glow(c, 640, 380, 520, WARM, 0.16 + 0.04 * math.sin(t))
    glow(c, 640, 300, 600, ICE, 0.12)
    lily(c, 650, 560, 300, P(lean=-0.15, l1=(0.4, 0.5), l2=(-0.4, 0.5), a1=(2.4, 1.0), a2=(2.2, 1.1)), -1, t, eyes="white")
    vane(c, 520, 800, 520, P(lean=0.12, l1=(0.3, 0.2), l2=(-0.2, 0.2), a1=(1.15, 1.7), a2=(0.95, 1.9)), 1, t)
    if radar_run:
        rx = 640 + 360 * math.cos(t * 1.4); ry = 640 + 30 * math.sin(t * 1.4)
        dog(c, rx, ry + 20, 110, 1 if math.sin(t * 1.4) < 0 else -1, t, "run")
    water(c, t, 640, "night", seed=99, alpha=0.75, calm=0.6)

def s_hug_radar(c, t, d, K): s_hug(c, t, d, K, radar_run=True)

def thermal_fig(c, t, d, who, t0, t1, label):
    c.set_source_rgb(0.02, 0.02, 0.09); c.paint()
    k = seg(t, 0.6, d - 0.4)
    temp = lerp(t0, t1, k)
    u = clamp((temp - 11) / 8)
    col = mixc((0.45, 0.65, 1.0), (1.0, 0.55, 0.2), u); fill = mixc((0.08, 0.16, 0.55), (0.6, 0.2, 0.1), u)
    glow(c, 640, 430, 420, col, 0.35)
    if who == "lily":
        lily(c, 600, 700, 440, breathe(STAND, t), 1, t, eyes="white", rim=col)
    else:
        fig(c, 600, 690, 330, breathe(STAND, t), 1, rim=col, fill=fill, pack=True, rimw=1.1)
    for i in range(40):
        y = (i * 37) % H; c.set_source_rgba(0.4, 0.6, 1, 0.05); c.rectangle(0, y + (t * 30) % 37, W, 2); c.fill()
    text(c, "%d°C" % int(round(temp)), 1030, 220, 96, col, fade(t, 0.3, d, 0.4, 0.3), spacing=2)
    text(c, label, 1030, 290, 24, (0.6, 0.75, 1), fade(t, 1.0, d, 0.4, 0.3), shadow=False, spacing=3)
    text(c, "THERMAL", 120, 60, 22, (0.6, 0.75, 1), 0.6, shadow=False, spacing=4)

def s_th_lily(c, t, d, K): thermal_fig(c, t, d, "lily", 11, 13, "LILY")
def s_th_lily2(c, t, d, K): thermal_fig(c, t, d, "lily", 13, 15, "LILY")
def s_th_you(c, t, d, K): thermal_fig(c, t, d, "you", 11, 11, "YOU")
def s_th_you_up(c, t, d, K): thermal_fig(c, t, d, "you", 11, 12, "YOU")
def s_th_you_up2(c, t, d, K): thermal_fig(c, t, d, "you", 12, 14, "YOU")

def s_dawn_boat(c, t, d, K):
    sky(c, t, "dawn", moon_xy=None)
    glow(c, 1050, 470, 300, (1.0, 0.7, 0.4), 0.4)
    far_city(c, t, 480, "dawn", spire_x=1080, beam=False, lit=0.2)
    gate_house(c, t, 480, 200, 0.7, glow_k=0.2)
    water(c, t, 480, "dawn", seed=101, calm=0.6, refl=((1050, (1.0, 0.7, 0.4), 0.5, 200),))
    x = lerp(300, 820, seg(t, 0.0, d))
    top = motorboat(c, x, 480, 0.9, t, lamp=0.0)
    vane(c, x + 40, top, 100, STAND, 1, t); lily(c, x + 75, top, 62, STAND, 1, t, eyes="white")
    june(c, x - 40, top, 95, STAND, 1, t, tablet=False)
    hero(c, x - 95, top, 105, STAND, 1, t); dog(c, x + 5, top, 42, 1, t, "sit")

def stains(c, x, w, gy, fh, wl_now, upto=7):
    for f in range(1, upto + 1):
        y = wl_y(gy, fh, f)
        if y >= wl_y(gy, fh, wl_now): continue
        c.set_source_rgba(0.85, 0.8, 0.7, 0.5); c.rectangle(x, y - 3, w, 5); c.fill()
        for k in range(0, int(w), 37):
            c.rectangle(x + k + (f * 13) % 20, y, 3, 8 + (k * 7 + f) % 14); c.fill()

def s_waterline_bld(c, t, d, K, wl0=7.0, wl1=6.0):
    wl = lerp(wl0, wl1, ease(seg(t, 0.3, d)))
    wide_bld(c, t, "dawn", wl=wl, x=440, w=400, gy=760, fh=56, floors=9, neighbors=True, beam=False)
    stains(c, 440, 400, 760, 56, wl)
    stains(c, -60, 330, 760, 56, wl)
    stains(c, 930, 300, 760, 56, wl, upto=5)

def s_wl_a(c, t, d, K): s_waterline_bld(c, t, d, K, 7.0, 6.0)
def s_wl_b(c, t, d, K): s_waterline_bld(c, t, d, K, 6.0, 4.6)

def s_stain_wall(c, t, d, K):
    c.set_source_rgb(0.42, 0.36, 0.32); c.paint()
    vgrad(c, [(0, (0.5, 0.42, 0.36)), (1, (0.3, 0.26, 0.24))])
    for j in range(8):
        for i in range(10):
            c.set_source_rgba(0, 0, 0, 0.08); c.rectangle(i * 130 + (j % 2) * 65, j * 90, 128, 88); c.stroke()
    for f in range(7):
        y = 60 + f * 92
        c.set_source_rgba(0.12, 0.1, 0.09, 0.5 + 0.05 * f); c.rectangle(0, y, W, 8); c.fill()
        for k in range(0, W, 29):
            c.rectangle(k + (f * 11) % 17, y + 8, 3, 10 + (k * 7 + f * 3) % 26); c.fill()
    c.set_source_rgba(0.2, 0.18, 0.16, 0.9); c.rectangle(500, 150, 200, 260); c.fill()
    c.set_source_rgba(0.75, 0.85, 1, 0.25); c.rectangle(510, 160, 180, 240); c.fill()
    n = min(7, 1 + int(t / max(0.4, (d - 0.5) / 7)))
    for f in range(n):
        text(c, str(f + 1), 1180, 60 + (6 - f) * 92 + 6, 30, WHITE, 0.8, shadow=True)

def s_td_drop(c, t, d, K):
    td_set(c, t, K, "day", lerp(4.5, 2.0, ease(seg(t, 0.2, d))), beam=False)

def s_tower_dawn(c, t, d, K):
    sky(c, t, "dawn", moon_xy=None)
    glow(c, 1050, 480, 320, (1.0, 0.7, 0.4), 0.35)
    far_city(c, t, 560, "dawn", spire_x=1080, beam=False, lit=0.1)
    clock_tower(c, 560, 640, 1.1, t, "dawn", pulses(t, [1.0, 3.0], 1.4), 6.0 + t / 600)
    water(c, t, 600, "dawn", seed=102, calm=0.5)

def s_boat_side(c, t, d, K, lean=0.0, eyes_k=0.0, radar_block=0.0):
    sky(c, t, "dawn", moon_xy=None)
    glow(c, 1050, 420, 300, (1.0, 0.7, 0.4), 0.35)
    far_city(c, t, 430, "dawn", spire_x=None, beam=False, lit=0.1)
    wy = 470
    for i in range(7):
        under_eyes(c, 200 + i * 140, wy + 120 + (i % 2) * 40, 12, t, eyes_k * (0.5 + 0.3 * math.sin(t * 0.8 + i)), 160 + i)
    top = motorboat(c, 640, wy, 1.6, t, lamp=0.0)
    hero(c, lerp(760, 900, lean), top, 220, P(lean=0.5 * lean, a1=(0.4 + lean, 0.2), a2=(0.2, 0.2)), 1, t)
    if radar_block > 0:
        dog(c, lerp(700, 960, ease(radar_block)), top, 85, -1, t, "growl" if radar_block > 0.9 else "run")
    water(c, t, wy, "dawn", seed=103, calm=0.6, alpha=0.85)

def s_boat_look(c, t, d, K): s_boat_side(c, t, d, K, lean=0.2)
def s_boat_edge(c, t, d, K): s_boat_side(c, t, d, K, lean=seg(t, 0.2, d) * 0.9, eyes_k=seg(t, 0.5, d))
def s_boat_radar(c, t, d, K): s_boat_side(c, t, d, K, lean=0.9, eyes_k=1.0, radar_block=seg(t, 0.3, 1.6))

def s_hands_hold(c, t, d, K):
    c.set_source_rgb(0.25, 0.2, 0.25); c.paint()
    vgrad(c, [(0, (0.95, 0.6, 0.4)), (1, (0.25, 0.2, 0.3))])
    k = ease(seg(t, 0.3, 1.6))
    def arm(x0, y0, x1, y1, w, rim):
        c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
        c.set_source_rgba(*rim, 0.9); c.set_line_width(4); c.move_to(x0, y0 - w / 2); c.line_to(x1, y1 - w / 2); c.stroke()
        c.set_source_rgb(*INK); c.arc(x1, y1, w * 0.8, 0, 2 * PI); c.fill()
    arm(1400, 560, 700, 430, 70, GOLD)
    sx = lerp(-200, 640, k)
    c.set_source_rgb(*YELLOW); c.set_line_width(64); c.move_to(-300, 520); c.line_to(sx - 70, 450); c.stroke()
    arm(-100, 500, sx, 440, 38, YELLOW)

def s_you_face(c, t, d, K):
    vgrad(c, [(0, (0.95, 0.6, 0.38)), (1, (0.35, 0.22, 0.3))])
    glow(c, 1000, 200, 500, (1.0, 0.85, 0.5), 0.5)
    face_close(c, t, x=600, look=(0.5, -0.2), light="gold", rimcol=GOLD, blink_at=(2.2,))

def s_group(c, t, d, K):
    c.save(); c.translate(640, 360); c.scale(1.4, 1.4); c.translate(-540, -440)
    _group(c, t, d)
    c.restore()

def _group(c, t, d):
    sky(c, t, "dawn", moon_xy=None)
    sun_y = lerp(520, 430, seg(t, 0.0, d))
    glow(c, 900, sun_y, 380, (1.0, 0.75, 0.4), 0.55)
    c.set_source_rgb(1.0, 0.85, 0.55); c.arc(900, sun_y, 46, 0, 2 * PI); c.fill()
    far_city(c, t, 540, "dawn", spire_x=1150, beam=False, lit=0.0)
    water(c, t, 560, "dawn", seed=104, calm=0.4, refl=((900, (1.0, 0.75, 0.4), 0.6, 220),))
    c.set_source_rgb(0.08, 0.06, 0.08); c.rectangle(-200, 600, W + 400, 400); c.fill()
    c.set_source_rgba(1.0, 0.7, 0.4, 0.5); c.rectangle(-200, 600, W + 400, 3); c.fill()
    gy = 604
    hale(c, 170, gy, 170, STAND, 1, t)
    wren(c, 300, gy, 175, STAND, 1, t, lantern=False)
    june(c, 430, gy, 170, STAND, 1, t, tablet=False)
    hero(c, 600, gy, 190, breathe(STAND, t), 1, t)
    dog(c, 690, gy, 70, 1, t, "sit")
    lily(c, 780, gy, 120, P(a1=(1.2, 0.3), a2=(0.2, 0.2)), -1, t, eyes="white")
    vane(c, 880, gy, 185, P(a1=(0.3, 0.2), a2=(-1.0, 0.3)), -1, t)

def s_radio_night(c, t, d, K):
    c.set_source_rgb(0.03, 0.03, 0.06); c.paint()
    glow(c, 640, 400, 400, (0.4, 0.5, 0.9), 0.12)
    radio(c, 640, 560, 4.0, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.0)

def s_vane_close(c, t, d, K):
    vgrad(c, [(0, (0.12, 0.1, 0.2)), (1, (0.3, 0.2, 0.3))]); dark(c, 0.2)
    face_close(c, t, x=640, look=(-0.5, 0.15), light="moon", rimcol=VANE_RIM, blink_at=(2.0,))
    c.set_source_rgb(0.75, 0.1, 0.12); c.move_to(625, 640); c.line_to(655, 640); c.line_to(640, 760); c.close_path(); c.fill()

def s_hale_night(c, t, d, K): s_hale_close(c, t, d, K, light="moon")

def s_spire_dawn(c, t, d, K):
    sky(c, t, "dawn", moon_xy=None)
    glow(c, 300, 460, 300, (1.0, 0.7, 0.4), 0.35)
    far_city(c, t, 560, "dawn", spire_x=760, beam=False, lit=0.0, spire_scale=2.1)
    water(c, t, 560, "dawn", seed=105, calm=0.5)
    for i in range(14):
        x = 640 + (i % 7) * 34 - 100; y = 300 + (i // 7) * 90
        fig(c, x, y, 26, STAND, 1, rim=(1.0, 0.75, 0.45), rimw=0.6)

def s_end(c, t, d, K):
    end_card(c, t, d, "WHERE IS THE NEXT GATE?", "SEASON 2", "PORT HOLLOW")

BEATS = [
    # ---- COLD OPEN ----
    B(s_c_hands, "Hundreds of cold hands. One lever. Yours in the middle.", fadein=0.6, mus="dread", amb=AMB_ROOM, chapter="The twelfth bell",
      hud=dict(water=7, flares=2, clock="12:00 AM"), sfx=[(0.3, "heart", dict(dur=5, bpm=120, g=0.45))]),
    B(s_c_hands, "Eleven rings are gone. There is one left.", cam=dict(z=(1.05, 1.2))),
    B(s_c_hands, "Lily looks at you. You look at her. Nobody breathes.", cam=dict(z=(1.2, 1.3))),
    B(s_bell12, "In the tower, in the dark, Wren pulls the rope one last time.", amb=dict(room=0.5, wind=0.4), sfx=[(0.3, "whoosh", dict(dur=1.2, g=0.2))]),
    B(s_bell12, [("HALE_R", "Twelve!")], lead=0.9, min=3.4, mus="silence", sfx=[(0.9, "bell", dict(g=0.8, f=196)), (0.95, "impact", dict(g=0.6, size=1.2))], shake=[(0.95, 8, 0.7)]),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=196))]),
    # ---- THE PULL ----
    B(s_pull, "And everyone pulls. You. Lily. And every cold hand in the water.", mus="panic", amb=AMB_ROOM, hud=dict(water=7, flares=2, clock="12:00 AM"),
      sfx=[(0.5, "growl", dict(dur=1.4, g=0.2, f0=50)), (1.6, "impact", dict(g=0.7, size=1.2)), (1.6, "slam", dict(g=0.5))], shake=[(1.6, 9, 0.6)]),
    B(s_weights, "Under the harbor, two hundred tons of counterweight drop through the dark.", sfx=[(0.6, "riser", dict(dur=2.5, g=0.3)), ("ve", "thump", dict(g=0.6))]),
    B(s_gate_close, "And the Harbor Gate swings shut. For the first time in three years.", mus="dread",
      sfx=[(0.3, "surge", dict(dur=3, g=0.5)), (2.4, "slam", dict(g=0.8)), (2.4, "braam", dict(g=0.5, dur=4)), (2.45, "bubbles", dict(dur=3, g=0.35, rate=30))], shake=[(2.4, 10, 0.9)]),
    B(s_lever_down, "Then... nothing.", mus="silence", min=3.6),
    B(s_lever_down, "You don't let go. Neither does Lily. Neither do they.", min=4.4),
    B(s_room_still, "The water in the room stops moving. Completely still. Like a mirror.", amb=dict(room=0.4, deep=0.2, water=0.1)),
    B(s_lily_c, [("LILY", "Did it work?")], lead=0.6, min=3.2),
    B(s_radio, [("HALE_R", "...Counterweights are down. The seal is holding. It's holding!")], lead=0.6, mus="hope", sfx=[(0.2, "static", dict(dur=5, g=0.08))]),
    B(s_tower_cheer, [("WREN_R", "Hale's crying."), ("HALE_R", "I am not.")], lead=0.4, amb=dict(room=0.5, wind=0.3)),
    B(s_radio, [("JUNE_R", "Vane, the gauge! It's not rising. For the first time in six nights, it is not rising.")], lead=0.4, amb=AMB_ROOM,
      sfx=[(0.2, "static", dict(dur=5, g=0.07))]),
    B(s_room_still, "Twelve rings. And the water stays exactly where it is.", min=4.2),
    # ---- THEY LET GO ----
    B(s_release, "One by one, the cold hands let go of the lever.", chapter="They let go", mus="tender", amb=AMB_ROOM),
    B(s_sink, "And the others step back into the water. Slowly. Like people leaving a room after a very long night."),
    B(s_lily_c, [("LILY", "They're tired too. Three years is a long time to be cold.")], lead=0.5),
    B(s_sink, [("LILY", "Thank you. You can sleep now.")], lead=0.6),
    B(s_lily_c, [("LILY", "Some of them were my friends. The lady from the bakery. Mister Okafor with the boat.")], lead=0.5),
    B(s_sink, "Somewhere down there are the people from your street. The neighbour from the very first night. You hope they're sleeping too."),
    B(s_eyes_close, "Outside, a thousand red eyes close. Not all at once. One... by one.", sfx=[(0.6, "sting", dict(g=0.12, chord=[196, 246.9, 293.7], dur=5))]),
    B(s_calm_water, "And for the first time since you woke up on that roof, the water is just water.", mus="hope", amb=dict(water=0.4, wind=0.2, room=0.0, deep=0.0)),
    B(s_calm_water, "No ripples. No eyes. Just the moon on the water, the way a harbor is supposed to look.", cam=dict(z=(1.0, 1.08))),
    # ---- DADDY ----
    B(s_door, "Then the door bangs open. Vane doesn't wait for the boat to stop. He walks straight into the water.", chapter="Daddy", mus="tension", amb=AMB_ROOM, hud=dict(water=7, flares=2, clock="12:06 AM"),
      sfx=[(0.3, "bang", dict(g=0.4)), (0.8, "steps", dict(dur=4, rate=1.6, kind="wet", g=0.35))]),
    B(s_door_still, "Rule one. Never go in the water.", min=3.6, plate=("RULE 1", "NEVER GO IN THE WATER", "rule", 3.4)),
    B(s_door_still, "Nothing rises. Nothing reaches for him."),
    B(s_lily_c, [("LILY", "Daddy... I'm cold. I'm really, really cold.")], lead=0.6, mus="tender"),
    B(s_door_still, [("VANE", "I don't care.")], lead=0.5, min=3.0),
    B(s_door_still, [("VANE", "Three years, I kept every light in that tower on. So you could find your way home.")], lead=0.5),
    B(s_lily_c, [("LILY", "I saw it. Every night. I saw the light.")], lead=0.6),
    B(s_hug, "He lifts her out of the water and holds her. Yellow raincoat and all.", sfx=[(0.4, "splash", dict(g=0.25))]),
    B(s_hug_radar, "Radar swims circles around them, barking at nothing. At everything.", sfx=[(0.5, "bark", dict(g=0.4, seed=11)), (1.4, "bark", dict(g=0.4, seed=12)), (2.6, "bark", dict(g=0.35, seed=13))]),
    B(s_hug_radar, [("LILY", "Radar! You're all wet!")], lead=0.4, min=3.2),
    B(s_hug, [("JUNE", "Vane. Vane, look at her.")], lead=0.5),
    B(s_th_lily, "June's thermal camera. Eleven degrees. Twelve. Thirteen.", sfx=[(1.5, "tick", dict(g=0.3, f=1800)), (3.0, "tick", dict(g=0.3, f=1800))]),
    B(s_lily_warm, [("LILY", "Daddy, my hands are all tingly.")], lead=0.5),
    B(s_hug, [("VANE", "That means they're waking up, sweetheart.")], lead=0.5),
    B(s_th_lily2, "Fourteen. Fifteen. She's warming up.", min=4.4),
    # ---- LOW TIDE ----
    B(s_dawn_boat, "Dawn. The motorboat crosses the harbor one more time. Nothing follows it.", chapter="Low tide", mus="hope", amb=AMB_DAWN,
      hud=dict(water=7, flares=2, clock="6:12 AM")),
    B(s_dawn_boat, [("JUNE", "Gauge says down one floor. One and a half. It's draining. The whole harbor is draining!")], lead=0.4),
    B(s_wl_a, "And the water is going down. Not one floor. Not two.", hud=dict(water=6, flares=2, clock="6:20 AM"), sfx=[(0.3, "surge", dict(dur=4, g=0.2))]),
    B(s_wl_b, "By the time the sun is up, it's back below the fifth floor.", hud=dict(water=5, flares=2, clock="6:41 AM")),
    B(s_stain_wall, "Every building in the city has seven dark lines on it now. One for every night.", cam=dict(z=(1.0, 1.12))),
    B(s_stain_wall, "Seven waterlines.", min=3.0, cam=dict(z=(1.12, 1.18))),
    B(s_stain_wall, "Some people will paint over them. Some won't. Some people will want to remember.", cam=dict(z=(1.18, 1.22))),
    B(s_td_drop, "Rooftops come up out of the harbor like stepping stones. Then streets. Then cars. Then a bus stop.", cam=td_cam(0.42, 0.5, (2100, 1500)),
      hud=dict(water=3, flares=2, clock="7:05 AM")),
    B(s_td_drop, "Somewhere out there, on a greenhouse roof, the tomatoes made it.", cam=td_cam(0.5, 0.58, (2100, 1500))),
    B(s_spire_dawn, "At the Spire, three hundred people walk out onto the balconies. The guards take off their yellow raincoats.", amb=AMB_DAWN),
    B(s_spire_dawn, "Across the whole city, people who hid on rooftops for six nights walk down the stairs into daylight.", cam=dict(z=(1.0, 1.1))),
    B(s_tower_dawn, "In the clock tower, Wren rings the bell once more. Not because she has to. Because she can.", sfx=[(1.0, "bell", dict(g=0.45)), (3.0, "bell", dict(g=0.35))]),
    B(s_radio, [("WREN_R", "Table six! Your coffee is on the house. Forever.")], lead=0.4, sfx=[(0.2, "static", dict(dur=4, g=0.06))]),
    # ---- HALE AND VANE ----
    B(s_vane_close, [("VANE_R", "Hale. It's Vane.")], lead=0.5, chapter="The gate", mus="tender"),
    B(s_hale_close, [("HALE_R", "I know who it is.")], lead=0.5, min=3.0),
    B(s_vane_close, [("VANE_R", "I owe you a gate. And three years. I don't know how to pay that back.")], lead=0.4),
    B(s_hale_close, [("HALE_R", "Start with my tomatoes. They need watering.")], lead=0.5),
    B(s_vane_close, [("VANE_R", "...Deal.")], lead=0.7, min=2.8),
    B(s_hale_close, [("HALE_R", "And Vane. She held my gate for three years. Tell her thank you. From me.")], lead=0.5),
    B(s_lily_warm, [("LILY", "You're welcome, Mister Hale.")], lead=0.5),
    # ---- ELEVEN DEGREES ----
    B(s_boat_look, "And then June points the thermal camera at you.", chapter="Eleven degrees", mus="mystery", amb=AMB_DAWN),
    B(s_th_you, "Eleven degrees. Still.", min=3.6, sfx=[(0.4, "heart", dict(dur=4, bpm=52, g=0.4))]),
    B(s_th_you, "Lily is getting warmer. You aren't."),
    B(s_boat_edge, "You look down at the water. It's calm now. But it still knows you.", mus="dread"),
    B(s_boat_edge, [("WATER", "Come home. Come home.")], lead=0.6, sfx=[(0.3, "eyes", dict(g=0.2))]),
    B(s_boat_edge, "Part of you wants to. It would be easy. You were down there for three years."),
    B(s_boat_edge, "It's quiet down there. Nobody is ever afraid. Nobody is ever cold, once you stop noticing."),
    B(s_boat_radar, "Radar puts himself between you and the water. The same way he did on the very first night.", sfx=[(0.3, "growl", dict(dur=3, g=0.35))]),
    B(s_hands_hold, "And a small, cold hand takes yours.", mus="tender", min=4.0),
    B(s_lily_warm, [("LILY", "Stay. You came back. So stay.")], lead=0.5),
    B(s_lily_warm, [("LILY", "Promise?")], lead=0.6, min=3.0),
    B(s_boat_look, "You promise. And you step back from the edge.", min=3.6),
    B(s_th_you_up, [("JUNE", "...Twelve degrees.")], lead=0.6, mus="hope"),
    B(s_th_you_up2, "Thirteen. Fourteen.", min=3.6),
    B(s_th_you_up2, "It's slow. It'll take days. But you're warming up."),
    B(s_you_face, "And for the first time in three years, the sun on your face feels warm.", cam=dict(z=(1.0, 1.08))),
    # ---- MORNING ----
    B(s_group, "Seven nights. Seven floors. Seven lines on every wall.", chapter="Morning", mus="hope", amb=AMB_DAWN, hud=None),
    B(s_group, "And six people and one very good dog on a roof, watching the sun come up over a city that is still here.", cam=dict(z=(1.0, 1.06))),
    B(s_group, [("JUNE", "So what do we do now?"), ("VANE", "Now? We drain a city.")], lead=0.4),
    B(s_group, "Wren wants her cafe back. Hale wants his tomatoes. Vane wants to sleep for a week. Lily wants pancakes.", cam=dict(z=(1.06, 1.1))),
    B(s_group, [("LILY", "Can Radar have pancakes too?")], lead=0.5),
    B(s_group, "And you? You just want to stay warm."),
    B(s_group, [("HALE", "There should be one more rule, you know. The last one.")], lead=0.5),
    B(s_group, [("HALE", "Don't let go. Of anybody.")], lead=0.5, plate=("THE LAST RULE", "DON'T LET GO", "rule", 4.0), min=4.6),
    # ---- SEASON 2 HOOK ----
    B(s_radio_night, "That night, Hale's old radio crackles on a channel nobody uses.", chapter="Port Hollow", mus="mystery", fadein=0.5,
      amb=dict(room=0.5, wind=0.2, water=0.0, deep=0.0), sfx=[(0.5, "static", dict(dur=4, g=0.12))]),
    B(s_radio_night, [("STRANGER_R", "Hello? Is anyone receiving? This is Port Hollow.")], lead=0.4),
    B(s_radio_night, [("STRANGER_R", "The water started rising here six nights ago. One floor a night.")], lead=0.4, mus="dread"),
    B(s_radio_night, [("STRANGER_R", "And there's a bell. Somebody keeps ringing it.")], lead=0.4),
    B(s_radio_night, [("STRANGER_R", "If anyone can hear this... please. We don't know the rules.")], lead=0.4),
    B(s_hale_night, [("HALE", "...Vane. How many gates did your company build?")], lead=0.6),
    B(s_vane_close, [("VANE", "...Three.")], lead=1.0, min=3.6, fadeout=0.8, sfx=[("ve+0.3", "impact", dict(g=0.6, size=1.1)), ("ve+0.3", "bell", dict(g=0.3, f=196))]),
    B(s_end, "The Waterline will be back. Season two. Port Hollow.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=196))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 1.0
    lever_close(c, t, hands_k=1.0, pull=0.2, lily_hand=True, you_hand=True, glow_gold=0.8)
    vignette(c, 0.5)
    text(c, "THE LAST", 1000, 120, 76, WHITE, 1.0)
    text(c, "BELL", 1000, 210, 96, GOLD, 1.0)

def thumb2(c):
    t = 1.0
    c.save(); c.translate(-420, -280); c.scale(1.4, 1.4); thermal_fig(c, 5.0, 4.0, "you", 11, 11, ""); c.restore()
    vignette(c, 0.4)
    text(c, "STILL", 960, 290, 80, WHITE, 1.0)
    text(c, "11°C", 960, 420, 130, (0.45, 0.65, 1.0), 1.0)

def thumb3(c):
    t = 2.0
    s_waterline_bld(c, t, 4.0, None, 6.0, 4.6)
    vignette(c, 0.4)
    text(c, "IT'S GOING", 640, 100, 66, WHITE, 1.0)
    text(c, "DOWN", 640, 180, 80, GOLD, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Episode 8 (Season 1 finale) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. The Twelfth Bell | The Waterline Season Finale (47 chars)  ← recommended
2. The Gate Closes On The Twelfth Bell
3. What Happens When The Water Goes Down?

Playlist: **The Waterline | Episode 8**

## Description
Twelve rings. One lever. Hundreds of cold hands in the water pulling with you and Lily.

The Harbor Gate closes, the water finally goes down, and Lily starts to warm up in her father's arms. But June's thermal camera still reads eleven degrees for you, and the water still knows your name.

Season 1 finale. Thank you for watching all eight nights. What did you think of the ending? Tell us in the comments.

Chapters
{ch}

Previously: Episode 7, She Held The Gate For Three Years. Season 2: Port Hollow.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, flood survival, season finale animation, emotional animation, stick figure animation, dark survival story, animated mystery, plot twist animation, the waterline, stickman series

## Pinned comment
Season 1 is done. A new city, a new bell, a second gate. Who should we meet first in Port Hollow?

## Thumbnails (in this folder)
- thumb1: the red lever pulled down by Lily's hand, your hand and the cold blue hands, gold glow. Text "THE LAST / BELL". Recommended main.
- thumb2: thermal camera silhouette of you in blue. Text "STILL / 11°C".
- thumb3: the building at dawn with waterline stains as the water drops. Text "IT'S GOING / DOWN".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames (link Episode 1 to restart the series binge).
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
