# THE WATERLINE - Season 2 finale, Episode 12: "Gate Three"
from common import *
from core import B
from ep05 import vane, june, VANE_RIM, JUNE_RIM
from ep06 import motorboat
from ep08 import s_vane_close
from ep09 import tobias, fog_band, church, hills, valley, s_tobias_close, s_tobias_fear, s_june_close, FOG, SODIUM
from ep10 import nell, s_nell_close, ctrl_in, ctrl_ext, reservoir, dam_face, s_dusk, s_nell_lever_ready, s_down_valley, NELL_SCARF
from ep11 import bubbles_up, rays, agnes, s_agnes_close, outlet_diagram, village_street, DEEP, SHAWL

EP = dict(num=12, file="WL12_Gate_Three", title="The Man Who Drowned A Village (Season 2 Finale)", card="GATE THREE")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "TOBIAS": ("bm_lewis", 0.92, "narrator", "TOBIAS"),
          "NELL": ("bf_isabella", 0.9, "narrator", "NELL"), "AGNES": ("bf_alice", 0.84, "far", "AGNES"),
          "VANE": ("am_onyx", 0.9, "narrator", "VANE"), "VANE_R": ("am_onyx", 0.9, "radio", "VANE (RADIO)"),
          "EDMUND": ("bm_daniel", 0.84, "narrator", "EDMUND"), "WATER": ("af_sky", 0.85, "far", None)}
ED_RIM = (0.75, 0.75, 0.8)
AMB_LAKE = dict(water=0.4, wind=0.4, room=0.0, deep=0.1)
AMB_IN = dict(room=0.7, wind=0.25, water=0.0, deep=0.0)
AMB_UNDER = dict(deep=0.9, water=0.0, wind=0.0, room=0.0)

# ---------------- art ----------------
def edmund(c, x, gy, s, pose, face=1, t=0.0, blanket=True):
    j = fig(c, x, gy, s, pose, face, rim=ED_RIM, rimw=0.7, cane=True, glasses=True)
    if blanket:
        nx, ny = j["neck"]; px, py = j["hip"]
        c.set_source_rgba(0.35, 0.28, 0.25, 1)
        c.move_to(nx - s * 0.12, ny - s * 0.02); c.line_to(nx + s * 0.12, ny - s * 0.02); c.line_to(px + s * 0.14, py + s * 0.05); c.line_to(px - s * 0.14, py + s * 0.05); c.close_path(); c.fill()
    return j

def island(c, t, boat_x=None, door=0.0, lights=1.0):
    sky(c, t, "night", moon_xy=(1100, 90))
    hills(c, 430, (0.05, 0.05, 0.09), (0.06, 0.055, 0.1))
    water(c, t, 460, "night", seed=150, refl=((640, SODIUM, 0.6 * lights, 260),))
    c.set_source_rgb(0.06, 0.06, 0.08)
    c.move_to(420, 470); c.curve_to(480, 420, 800, 420, 860, 470); c.close_path(); c.fill()
    c.set_source_rgb(0.1, 0.09, 0.12); c.rectangle(530, 330, 220, 120); c.fill()
    c.move_to(515, 330); c.line_to(640, 260); c.line_to(765, 330); c.close_path(); c.fill()
    glow(c, 640, 380, 320, SODIUM, 0.45 * lights)
    for (wx, wy_) in ((550, 350), (600, 350), (680, 350), (720, 350), (560, 400), (720, 400)):
        c.set_source_rgba(1, 0.78, 0.4, lights); c.rectangle(wx, wy_, 26, 30); c.fill()
    c.set_source_rgba(1, 0.85, 0.5, 0.4 + 0.6 * door); c.rectangle(625, 400, 30, 50); c.fill()
    for i in range(8):
        a = (i / 8.0) * 2 * PI
        x = 640 + 330 * math.cos(a); y = 470 + 40 * math.sin(a)
        if y > 462: under_eyes(c, x, y + 10, 8, t, 0.7, 500 + i)
    if boat_x is not None:
        top = motorboat(c, boat_x, 460, 0.6, t, lamp=0.6)
        vane(c, boat_x + 20, top, 70, STAND, -1, t)

def s_island(c, t, d, K): island(c, t)
def s_island_boat(c, t, d, K): island(c, t, boat_x=lerp(1250, 900, seg(t, 0.0, d)))

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 2  /  FINALE", name=EP["card"])

def s_crest_plan(c, t, d, K):
    ctrl_ext(c, t, "sunset", glow_k=0.8)
    hero(c, 300, 520, 170, breathe(STAND, t), 1, t); june(c, 200, 520, 160, STAND, 1, t, tablet=False)
    tobias(c, 100, 520, 165, STAND, 1, t); dog(c, 370, 520, 60, 1, t, "sit")

def door_scene(c, t, open_k=1.0, ed_pose=None, vane_on=True):
    c.set_source_rgb(0.06, 0.06, 0.08); c.paint()
    c.set_source_rgb(0.12, 0.11, 0.14); c.rectangle(300, 60, 680, 620); c.fill()
    w = 280 * open_k
    glow(c, 640, 380, 420, SODIUM, 0.55 * open_k)
    c.set_source_rgba(1, 0.82, 0.5, 1); c.rectangle(640 - w / 2, 120, w, 560); c.fill()
    c.set_source_rgb(0.2, 0.15, 0.12); c.rectangle(500, 120, 140 - w / 2, 560); c.fill(); c.rectangle(640 + w / 2, 120, 140 - w / 2, 560); c.fill()
    if ed_pose is not None and open_k > 0.3:
        edmund(c, 640, 680, 330, ed_pose, -1, t)
    if vane_on:
        vane(c, 1050, 760, 420, STAND, -1, t)

def s_door(c, t, d, K): door_scene(c, t, open_k=ease(seg(t, 0.6, 2.0)), ed_pose=P(lean=0.2, a1=(0.4, 0.2), a2=(-0.4, 0.2)))
def s_door_open(c, t, d, K): door_scene(c, t, 1.0, ed_pose=P(lean=0.25, a1=(0.4, 0.2), a2=(-0.4, 0.2)))

def house_in(c, t, vane_x=880, ed_pose=SIT):
    c.set_source_rgb(0.3, 0.24, 0.18); c.paint()
    for k in range(6):
        x = 100 + k * 210
        glow(c, x, 120, 200, SODIUM, 0.35); c.set_source_rgba(1, 0.85, 0.5, 1); c.arc(x, 120, 14, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.2, 0.16, 0.12); c.rectangle(0, 560, W, 200); c.fill()
    c.set_source_rgb(0.18, 0.12, 0.1); c.rectangle(80, 200, 360, 300); c.fill()
    c.set_source_rgb(0.85, 0.82, 0.72); c.rectangle(100, 220, 320, 260); c.fill()
    c.set_source_rgba(0.2, 0.3, 0.45, 0.6); c.set_line_width(3)
    c.move_to(110, 260); c.curve_to(200, 300, 260, 260, 300, 340); c.curve_to(340, 400, 380, 380, 410, 460); c.stroke()
    for i in range(14):
        x = 130 + (i * 53) % 270; y = 240 + (i * 37) % 220
        c.set_source_rgb(0.8, 0.1, 0.08); c.arc(x, y, 6, 0, 2 * PI); c.fill()
    edmund(c, 640, 600, 260, ed_pose, 1, t)
    vane(c, vane_x, 600, 280, STAND, -1, t)

def s_house(c, t, d, K): house_in(c, t)

def s_ed_close(c, t, d, K, look=(0.5, 0.0), fear=0.3):
    c.set_source_rgb(0.3, 0.24, 0.18); c.paint()
    glow(c, 640, 200, 500, SODIUM, 0.3)
    face_close(c, t, x=640, look=look, light="fire", rimcol=ED_RIM, blink_at=(1.6, 3.9), fear=fear)
    c.set_source_rgba(0.85, 0.85, 0.85, 0.95); c.set_line_width(5)
    for ex in (585 + look[0] * 45, 695 + look[0] * 45):
        c.arc(ex, 405 + look[1] * 25, 38, 0, 2 * PI); c.stroke()
    c.set_source_rgba(0.85, 0.85, 0.85, 0.8)
    c.arc(640, 300, 150, PI * 1.15, PI * 1.85); c.set_line_width(14); c.stroke()

def s_vane_house(c, t, d, K):
    c.set_source_rgb(0.3, 0.24, 0.18); c.paint()
    glow(c, 640, 200, 500, SODIUM, 0.3)
    face_close(c, t, x=640, look=(-0.5, 0.1), light="fire", rimcol=VANE_RIM, blink_at=(2.2,))
    c.set_source_rgb(0.75, 0.1, 0.12); c.move_to(625, 640); c.line_to(655, 640); c.line_to(640, 760); c.close_path(); c.fill()

def outlet_under(c, t, turn=0.0, big=0.0, you=True, flow=0.0):
    c.set_source_rgb(*DEEP); c.paint()
    rays(c, t, 3, 0.04)
    c.set_source_rgb(0.12, 0.12, 0.15); c.rectangle(-20, -20, 380, H + 40); c.fill()
    c.set_source_rgba(0.05, 0.05, 0.07, 0.6); c.set_line_width(2)
    for j in range(8): c.move_to(-20, j * 100); c.line_to(360, j * 100)
    c.stroke()
    c.set_source_rgb(0.05, 0.06, 0.08); c.rectangle(-20, 600, W + 40, 200); c.fill()
    c.set_source_rgb(0.25, 0.16, 0.1); c.rectangle(330, 380, 300, 120); c.fill()
    c.set_source_rgb(0.02, 0.03, 0.05); c.arc(330, 440, 56, PI / 2, PI * 1.5); c.fill()
    wx, wy = 520, 330
    c.save(); c.translate(wx, wy); c.rotate(turn * 4.0)
    c.set_source_rgb(0.45, 0.28, 0.15); c.set_line_width(22); c.arc(0, 0, 120, 0, 2 * PI); c.stroke()
    for a in range(6):
        ang = a * PI / 3; c.set_line_width(14); c.move_to(0, 0); c.line_to(120 * math.cos(ang), 120 * math.sin(ang)); c.stroke()
    c.set_source_rgb(0.35, 0.2, 0.1); c.arc(0, 0, 24, 0, 2 * PI); c.fill()
    c.restore()
    if flow > 0:
        for i in range(12):
            x = 300 - ((t * 400 + i * 70) % 600); y = 440 + 30 * math.sin(i)
            c.set_source_rgba(0.7, 0.8, 1.0, 0.35 * flow); c.set_line_width(4); c.move_to(x, y); c.line_to(x - 80, y); c.stroke()
    if you:
        j = fig(c, 700, 640, 300, P(lean=-0.25, a1=(2.2, 0.3), a2=(2.0, 0.4)), -1, rim=GOLD, rimw=1.2)
    if big > 0:
        climber(c, lerp(1250, 830, ease(big)), 650, 400, P(lean=-0.2, a1=(2.3, 0.3), a2=(2.1, 0.4)), -1, t, a=1.0)
    bubbles_up(c, t, 18, 40 + 80 * flow)

def s_outlet_find(c, t, d, K): outlet_under(c, t)
def s_outlet_pull(c, t, d, K): outlet_under(c, t, turn=0.004 * math.sin(t * 25))
def s_outlet_big(c, t, d, K): outlet_under(c, t, big=seg(t, 0.4, d))
def s_outlet_turn(c, t, d, K): outlet_under(c, t, turn=ease(seg(t, 0.8, d)) * 0.5, big=1.0, flow=seg(t, 2.0, d))
def s_outlet_open(c, t, d, K): outlet_under(c, t, turn=0.5 + seg(t, 0, d) * 0.5, big=1.0, flow=1.0)

def s_outlet_out(c, t, d, K):
    valley(c, t, "night", spill=0.8, lamps=0.0, church_lit=0.4)
    k = seg(t, 0.3, d)
    for i in range(16):
        x = 640 + 40 * math.sin(i); y = 470 - ((t * 200 + i * 30) % 120) * k
        c.set_source_rgba(0.75, 0.85, 1.0, 0.5 * k); c.arc(x + (i - 8) * 8, 470, 30 + i * 3 * k, PI, 2 * PI); c.stroke()
    glow(c, 640, 470, 200, (0.6, 0.75, 1.0), 0.3 * k)

def s_boat_dam(c, t, d, K):
    valley(c, t, "night", spill=0.8, lamps=0.0, church_lit=0.4)
    x = lerp(1100, 700, seg(t, 0.0, d))
    top = motorboat(c, x, 500, 0.6, t, lamp=0.6)
    vane(c, x + 20, top, 66, STAND, -1, t); edmund(c, x - 20, top, 56, SIT, -1, t)

def s_carry(c, t, d, K):
    u = lerp(0.2, 0.95, seg(t, 0.0, d))
    dam_face(c, t, "night", people=[])
    from ep10 import stair_pt
    x, y, f = stair_pt(u)
    vane(c, x, y, 120, walk(t * 1.2), f, t)
    edmund(c, x + 10 * f, y - 70, 70, P(lean=0.3, l1=(0.8, 0.8), l2=(0.6, 0.8)), f, t)
    dark(c, 0.2)

def crest_lake(c, t, ed=True, fog=0.0, eyes=0.0, bell=0.0, gates=0.0):
    reservoir(c, t, "night", fog=fog, eyes=eyes, bell=bell)
    if ed:
        edmund(c, 640, 640, 300, P(lean=0.15, a1=(1.3, 0.4), a2=(-0.4, 0.2)), 1, t)
        vane(c, 860, 640, 330, STAND, -1, t)
        hero(c, 380, 640, 300, breathe(STAND, t), 1, t)
        c.set_source_rgb(0.88, 0.84, 0.72); c.rectangle(700, 380, 70, 90); c.fill()

def s_crest(c, t, d, K): crest_lake(c, t)
def s_crest_fog(c, t, d, K): crest_lake(c, t, fog=seg(t, 0.3, d) * 0.7, eyes=seg(t, 0.3, d))
def s_crest_names(c, t, d, K): crest_lake(c, t, fog=0.7, eyes=1.0)
def s_crest_bell(c, t, d, K): crest_lake(c, t, fog=0.7 * (1 - seg(t, 1.0, d)), eyes=1.0 - seg(t, 1.0, d), bell=1.0)

def s_names(c, t, d, K):
    c.set_source_rgb(0.12, 0.1, 0.1); c.paint()
    c.save(); c.translate(640, 380); c.rotate(-0.03)
    c.set_source_rgb(0.86, 0.82, 0.7); c.rectangle(-320, -340, 640, 700); c.fill()
    text(c, "OLD HOLLOW  /  RESIDENTS", 0, -280, 28, (0.3, 0.2, 0.15), 1.0, shadow=False, spacing=3)
    names = ["AGNES REED", "THOMAS REED", "MARY OKAFOR", "SAMUEL OKAFOR", "IDA PETERSEN", "WALTER BAKER", "ROSE BAKER", "FATHER DUNN", "...198 MORE"]
    for i, n in enumerate(names):
        a = fade(t, 0.3 + i * 0.5, 999, 0.3, 0.1)
        text(c, n, 0, -200 + i * 56, 30, (0.2, 0.15, 0.12), a, shadow=False, spacing=2)
    c.restore()

def s_gates_release(c, t, d, K): gates_scene(c, t, 0.0, 1.0 - seg(t, 0.8, 3.2))
def s_gates_close(c, t, d, K): gates_scene(c, t, ease(seg(t, 0.6, 1.8)), 0.0)

def gates_scene(c, t, k, hands):
    c.set_source_rgb(0.01, 0.03, 0.06); c.paint()
    for i in range(3):
        x0 = 100 + i * 420
        y = lerp(80, 400, k)
        c.set_source_rgb(0.45, 0.28, 0.18); c.rectangle(x0, y - 200, 320, 260); c.fill()
        c.set_source_rgba(0.8, 0.6, 0.4, 0.8); c.set_line_width(4); c.rectangle(x0, y - 200, 320, 260); c.stroke()
        for q in range(7):
            c.arc(x0 + 20 + q * 47, y + 40, 5, 0, 2 * PI); c.fill()
    glow(c, 640, 0, 700, (0.5, 0.65, 0.9), 0.18)
    for i in range(30):
        u = hands
        if u <= 0: continue
        gx = 120 + (i // 10) * 420 + (i % 10) * 30
        c.set_source_rgba(*UNDER_FILL, 0.95 * u); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(gx + 40 * math.sin(i), 760); c.line_to(gx, lerp(760, 150, u)); c.stroke()
    bubbles_up(c, t, 30, 120 * k, 0.3)
    glow(c, 640, 400, 600, (0.15, 0.3, 0.6), 0.15)

def lake_dawn(c, t, drop=0.0, agnes_a=0.0, wave=False):
    sky(c, t, "dawn", moon_xy=None)
    glow(c, 640, 330, 500, (1.0, 0.75, 0.45), 0.4)
    c.set_source_rgb(0.25, 0.22, 0.3)
    c.move_to(-20, 200); c.line_to(560, 370); c.line_to(-20, 420); c.close_path(); c.fill()
    c.move_to(W + 20, 180); c.line_to(720, 370); c.line_to(W + 20, 430); c.close_path(); c.fill()
    wl = 370 + 140 * drop
    c.set_source_rgb(0.2, 0.18, 0.2); c.rectangle(-20, 370, W + 40, H); c.fill()
    for i in range(9):
        x = 140 + i * 120; h = 60 + (i % 3) * 25; y = 520
        c.set_source_rgb(0.18, 0.2, 0.26); c.rectangle(x, y - h, 90, h + 200); c.fill()
        c.move_to(x - 8, y - h); c.line_to(x + 45, y - h - 40); c.line_to(x + 98, y - h); c.close_path(); c.fill()
    c.set_source_rgb(0.22, 0.24, 0.3); c.rectangle(615, 300, 50, 240); c.fill()
    c.move_to(608, 300); c.line_to(640, 230); c.line_to(672, 300); c.close_path(); c.fill()
    m = MOODS["dawn"]
    g = cairo.LinearGradient(0, wl, 0, H); g.add_color_stop_rgb(0, *m["water"][0]); g.add_color_stop_rgb(1, *m["water"][1])
    c.set_source(g); c.rectangle(-20, wl, W + 40, H); c.fill()
    c.set_source_rgba(1, 0.8, 0.6, 0.3); c.set_line_width(2); c.move_to(-20, wl); c.line_to(W + 20, wl); c.stroke()
    if agnes_a > 0:
        pose = P(a1=(2.6 + 0.4 * math.sin(t * 4), 0.2), a2=(0.2, 0.2)) if wave else STAND
        agnes(c, 905, 520 - 85 - 0, 80, pose, -1, t, a=agnes_a)
    c.set_source_rgb(0.3, 0.3, 0.33); c.rectangle(-20, 640, W + 40, 100); c.fill()
    c.set_source_rgb(0.38, 0.38, 0.41); c.rectangle(-20, 630, W + 40, 14); c.fill()

def s_dawn_lake(c, t, d, K): lake_dawn(c, t, drop=seg(t, 0.0, d) * 0.3)
def s_dawn_roofs(c, t, d, K): lake_dawn(c, t, drop=0.3 + seg(t, 0.0, d) * 0.4)
def s_agnes_sun(c, t, d, K): lake_dawn(c, t, drop=0.75, agnes_a=1.0)
def s_agnes_wave(c, t, d, K): lake_dawn(c, t, drop=0.75, agnes_a=1.0, wave=True)
def s_toby_wave(c, t, d, K):
    lake_dawn(c, t, drop=0.75, agnes_a=1.0, wave=True)
    tobias(c, 300, 640, 320, P(a1=(2.6 + 0.4 * math.sin(t * 4), 0.2), a2=(0.2, 0.2)), 1, t)
    nell(c, 160, 640, 290, STAND, 1, t, lantern=0.0)

def s_th_nell12(c, t, d, K):
    from ep08 import thermal_fig
    c.set_source_rgb(0.02, 0.02, 0.09); c.paint()
    k = seg(t, 0.6, d - 0.4); temp = lerp(11, 13, k)
    col = mixc((0.45, 0.65, 1.0), (1.0, 0.55, 0.2), clamp((temp - 11) / 8))
    glow(c, 640, 430, 420, col, 0.35)
    nell(c, 600, 700, 340, breathe(STAND, t), 1, t, lantern=0.0)
    tint(c, col, 0.3)
    text(c, "%d°C" % int(round(temp)), 1030, 220, 96, col, fade(t, 0.3, d, 0.4, 0.3), spacing=2)
    text(c, "NELL", 1030, 290, 24, (0.6, 0.75, 1), fade(t, 1.0, d, 0.4, 0.3), shadow=False, spacing=3)

def s_map_wall(c, t, d, K):
    c.set_source_rgb(0.22, 0.17, 0.13); c.paint()
    c.set_source_rgb(0.86, 0.82, 0.7); c.rectangle(80, 60, 1120, 600); c.fill()
    c.set_source_rgba(0.25, 0.4, 0.6, 0.4); c.move_to(80, 60); c.line_to(500, 60); c.curve_to(420, 200, 560, 330, 470, 460); c.curve_to(420, 560, 520, 620, 480, 660); c.line_to(80, 660); c.close_path(); c.fill()
    c.set_source_rgba(0.2, 0.3, 0.45, 0.7); c.set_line_width(3)
    c.move_to(500, 60); c.curve_to(420, 200, 560, 330, 470, 460); c.curve_to(420, 560, 520, 620, 480, 660); c.stroke()
    n = int(41 * seg(t, 0.4, d - 0.6))
    for i in range(n):
        x = 470 + 40 * math.sin(i * 1.7) + (i * 37) % 600 * (0.3 if i % 3 else 1.0); y = 90 + (i * 61) % 560
        c.set_source_rgb(0.8, 0.1, 0.08); c.arc(x, y, 8, 0, 2 * PI); c.fill()
    k = seg(t, 1.0, 2.0)
    c.set_source_rgba(0.9, 0.7, 0.2, k); c.set_line_width(6); c.arc(250, 380, 44, 0, 2 * PI); c.stroke()
    text(c, "GATE 1", 250, 460, 28, (0.5, 0.1, 0.08), k, shadow=False, spacing=3)

def s_end(c, t, d, K):
    end_card(c, t, d, "WHERE IS THE FIRST GATE?", "SEASON 3", "THE FIRST GATE")

BEATS = [
    # ---- COLD OPEN ----
    B(s_island, "In the middle of a lake nobody visits, there's a house where the lights have been on for thirty years.", fadein=1.0, mus="mystery",
      amb=AMB_LAKE, chapter="The island", hud=dict(water=2, flares=0, clock="9:05 PM")),
    B(s_island, "Every lamp. Every bulb. All night, every night.", cam=dict(z=(1.0, 1.3), c0=(640, 380))),
    B(s_island_boat, "Tonight, a boat is coming across the water.", sfx=[(0.3, "paddle", dict(g=0.15))]),
    B(s_island, "Nobody has knocked on that door in thirty years.", cam=dict(z=(1.3, 1.5), c0=(640, 380))),
    B(s_door, "And someone is knocking on the door.", sfx=[(0.3, "knock", dict(g=0.5)), (0.7, "knock", dict(g=0.5)), (1.1, "knock", dict(g=0.5))], amb=AMB_IN),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=98))]),
    # ---- THE PLAN ----
    B(s_crest_plan, "Three hours earlier, on top of the dam, June lays out the plan.", chapter="The plan", mus="tension", amb=AMB_LAKE,
      hud=dict(water=2, flares=0, clock="6:10 PM")),
    B(s_crest_plan, [("JUNE", "Ninety-nine point six. Tonight is the last night. There isn't another one.")], lead=0.4),
    B(s_june_close, [("JUNE", "Midnight. Three things at once. The outlet opens. Nell rings. And Vane's father is standing on this dam.")], lead=0.4),
    B(s_june_close, [("JUNE", "Miss one, and the lake goes over the top. With everybody in that church underneath it.")], lead=0.4),
    B(s_crest_plan, [("VANE_R", "I'm on the lake. I can see the house. Every single window is lit.")], lead=0.4, sfx=[(0.2, "static", dict(dur=4, g=0.08))]),
    B(s_june_close, [("JUNE", "Then bring him by midnight, Vane. With or without his permission.")], lead=0.4),
    B(s_nell_close, [("NELL", "I'll ring. I always ring.")], lead=0.5),
    B(s_tobias_close, [("TOBIAS", "And I'll be right next to you. As close as the cold lets me.")], lead=0.4),
    B(s_crest_plan, "And you go back into the lake. To the bottom of the dam. To a wheel nobody has touched in thirty years."),
    B(s_crest_plan, "Radar watches you walk down the stairs. He doesn't bark. He just watches.", cam=dict(z=(1.1, 1.25), c0=(330, 440))),
    B(s_crest_plan, "June has Lily's whistle around her neck. Just in case.", cam=dict(z=(1.25, 1.3), c0=(260, 440))),
    # ---- THE MAN ON THE ISLAND ----
    B(s_door_open, "The door opens. An old man in a blanket, holding a cane. Behind him, every light in the house is on.", chapter="Edmund", mus="mystery", amb=AMB_IN,
      hud=dict(water=2, flares=0, clock="9:12 PM")),
    B(s_ed_close, [("EDMUND", "Get away from the water. Get away from the water, boy!")], lead=0.3),
    B(s_vane_house, [("VANE", "Dad. It's me.")], lead=0.6, min=3.2),
    B(lambda c, t, d, K: s_ed_close(c, t, d, K, look=(0.2, 0.0)), [("EDMUND", "...Arthur?")], lead=0.8, min=3.2),
    B(s_house, "Edmund Vane. The man who signed the letter. Everybody was told he died thirty years ago.", mus="tender"),
    B(s_house, "On the wall behind him, a map. Covered in red pins.", cam=dict(z=(1.0, 1.4), c0=(400, 360))),
    B(s_ed_close, [("EDMUND", "They call me at night. From the water. They know my name, Arthur. All of them know my name.")], lead=0.4),
    B(s_house, "He hasn't left the island in thirty years. Groceries come by boat. He never opens the door until the boat is gone."),
    B(s_vane_house, [("VANE", "Then tonight, we're going to answer them.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "No. No, I can't. I won't go near that water.")], lead=0.4),
    B(lambda c, t, d, K: s_ed_close(c, t, d, K, look=(0.2, 0.1), fear=0.2), [("EDMUND", "Your mother... is she...")], lead=0.5),
    B(s_vane_house, [("VANE", "She died ten years ago, Dad. You weren't there.")], lead=0.6),
    B(s_vane_house, [("VANE", "I kept every light in my tower on for three years. For my daughter.")], lead=0.5),
    B(s_vane_house, [("VANE", "You kept every light on for thirty years. For yourself. That's the difference between us.")], lead=0.5),
    B(lambda c, t, d, K: s_ed_close(c, t, d, K, look=(0.0, 0.3), fear=0.1), "Edmund looks at his son for a long time.", min=3.8),
    B(lambda c, t, d, K: s_ed_close(c, t, d, K, look=(0.0, 0.3), fear=0.1), [("EDMUND", "...Get my coat.")], lead=0.8, min=3.4),
    B(s_house, "Vane wraps the coat around his father. His father's hands won't stop shaking.", mus="tender"),
    # ---- THE WHEEL ----
    B(s_outlet_find, "At the bottom of the dam, in the dark, you find the outlet.", chapter="The wheel", mus="dread", amb=AMB_UNDER,
      hud=dict(water=2, flares=0, clock="11:20 PM")),
    B(s_outlet_find, "A steel wheel as wide as a car. Thirty years of rust holding it shut.", cam=dict(z=(1.0, 1.15), c0=(560, 360))),
    B(s_outlet_pull, "You pull. Nothing.", min=3.2, sfx=[(0.4, "knock", dict(g=0.3)), (0.5, "growl", dict(dur=1.5, g=0.15, f0=40))]),
    B(s_outlet_pull, "You pull again, until something in your arms feels like it's going to tear. Nothing.",
      sfx=[(0.6, "heart", dict(dur=5, bpm=120, g=0.45))], hud=dict(water=2, flares=0, clock="11:41 PM")),
    B(s_outlet_pull, "Up on the crest, the lake is lapping at the very top of the spillway.", hud=dict(water=2, flares=0, clock="11:45 PM")),
    B(s_outlet_big, "Then the water behind you goes darker.", mus="silence", min=3.6),
    B(s_outlet_big, "The big one from the road. Standing right behind you.", mus="dread", sfx=[(0.3, "eyes", dict(g=0.4))]),
    B(s_outlet_big, "You think about running. You don't.", min=3.4),
    B(s_outlet_big, "It looks at you. Then it looks at the wheel.", cam=dict(z=(1.0, 1.12))),
    B(s_outlet_turn, "And it puts its hands on the wheel. Next to yours.", mus="tension", sfx=[(0.8, "growl", dict(dur=2.5, g=0.3, f0=45)), (2.0, "slam", dict(g=0.5))]),
    B(s_outlet_turn, "Again. Cold hands, helping.", min=4.0, sfx=[(0.5, "knock", dict(g=0.3)), (1.4, "knock", dict(g=0.3))]),
    B(s_outlet_open, "The wheel screams. Rust flakes off like snow. And the bottom outlet opens for the first time in thirty years.",
      sfx=[(0.3, "surge", dict(dur=5, g=0.6)), (0.3, "braam", dict(g=0.4, dur=4)), (0.6, "bubbles", dict(dur=4, g=0.4, rate=35))], shake=[(0.4, 8, 1.2)]),
    B(s_outlet_out, "Below the dam, the river starts to roar.", amb=dict(water=0.9, wind=0.3, room=0.0, deep=0.0)),
    # ---- MIDNIGHT ----
    B(s_boat_dam, "Vane's boat reaches the dam at eleven fifty.", chapter="Midnight", mus="tension", amb=AMB_LAKE, hud=dict(water=2, flares=0, clock="11:50 PM")),
    B(s_carry, "Edmund can't climb four hundred steps. So his son carries him.", sfx=[(0.3, "steps", dict(dur=6, rate=1.6, kind="metal", g=0.3))]),
    B(s_carry, [("EDMUND", "Put me down, Arthur. I'm too heavy."), ("VANE", "You're not. You never were.")], lead=0.4),
    B(s_crest_fog, "The fog is already rising off the lake. And so are the eyes.", sfx=[(0.4, "whoosh", dict(dur=4, g=0.3, lo=60, hi=300)), (0.8, "eyes", dict(g=0.4))]),
    B(s_crest_fog, [("WATER", "Edmund. Edmund. Edmund.")], lead=0.5, sfx=[(0.2, "eyes", dict(g=0.25))]),
    B(lambda c, t, d, K: s_ed_close(c, t, d, K, look=(0.3, -0.1), fear=0.8), "His hands are shaking so badly he almost drops the paper.", amb=AMB_LAKE),
    B(s_nell_lever_ready, "In the control house, Nell puts her hands on the signal lever. Midnight.", amb=AMB_IN, hud=dict(water=2, flares=0, clock="12:00 AM")),
    B(s_crest_names, [("EDMUND", "My name is Edmund Vane. I signed the letter. I drowned your village.")], lead=0.5, mus="tender", amb=AMB_LAKE),
    B(s_crest_names, [("EDMUND", "I told myself it was for the valley. It was for the money. I'm sorry.")], lead=0.5),
    B(s_names, "Then he does the only thing he can. He reads their names. Out loud. Every one.", sfx=[(0.6, "bell", dict(g=0.2, f=174.6))]),
    B(s_names, [("EDMUND", "Agnes Reed. Thomas Reed. Mary Okafor. Samuel Okafor. Ida Petersen.")], lead=0.4,
      sfx=[("v0", "bell", dict(g=0.2, f=174.6))]),
    B(s_names, [("EDMUND", "Walter Baker. Rose Baker. Father Dunn...")], lead=0.4),
    B(s_names, "With every name, the bell on the dam rings. And with every ring... one less pair of eyes on the lake.", cam=dict(z=(1.0, 1.1))),
    B(s_crest_bell, "Two hundred names. It takes a long time. Nobody interrupts him.", sfx=[(0.6, "bell", dict(g=0.3, f=174.6)), (2.4, "bell", dict(g=0.3, f=174.6))]),
    B(s_crest_bell, "And when he reads the last one... from the middle of the lake, a bell rings back. Once.", sfx=[("ve-0.5", "bell", dict(g=0.55, f=98))], mus="silence"),
    B(s_agnes_close, [("AGNES", "That's enough, Edmund. That's enough now.")], lead=0.6, amb=AMB_UNDER),
    B(s_gates_release, "Under the spillway gates, the hands let go.", mus="hope", amb=AMB_UNDER, sfx=[(0.4, "bubbles", dict(dur=3, g=0.35))]),
    B(s_gates_close, "And the gates come crashing down. Closed.", min=3.8, sfx=[(1.8, "slam", dict(g=0.8)), (1.85, "impact", dict(g=0.6, size=1.2))], shake=[(1.8, 9, 0.8)]),
    # ---- DAWN ----
    B(s_dawn_lake, "By dawn, the lake is lower. Not by much. A metre. But it's going down.", chapter="Old Hollow sees the sun", mus="hope", amb=AMB_LAKE,
      hud=dict(water=1, flares=0, clock="6:20 AM")),
    B(s_dawn_lake, [("JUNE", "Ninety-four percent. Ninety-three. The valley's drying out.")], lead=0.4),
    B(s_dawn_roofs, "And over the next few days, out of the water come rooftops. Chimneys. The top of a church.", cam=dict(z=(1.0, 1.1))),
    B(s_dawn_roofs, "Old Hollow sees the sun for the first time in thirty years."),
    B(s_dawn_roofs, "The fog doesn't come that night. Or the next."),
    B(s_agnes_sun, "On one of the roofs, in the morning light, an old woman in a shawl is standing. Looking up.", cam=dict(z=(1.2, 1.8), c0=(905, 430))),
    B(s_toby_wave, "On the dam, Tobias sees her.", min=3.6, cam=dict(z=(1.0, 1.0))),
    B(s_agnes_wave, "She waves.", min=3.0, cam=dict(z=(1.8, 2.0), c0=(905, 430)), sfx=[(0.4, "sting", dict(g=0.2))]),
    B(s_toby_wave, "And this time, Tobias knows he isn't imagining it. He waves back until his arm hurts.", mus="tender"),
    B(s_th_nell12, [("JUNE", "Nell... Twelve degrees. Thirteen.")], lead=0.4),
    B(s_nell_close, [("NELL", "I can feel my fingers, Toby. I can feel my fingers.")], lead=0.4),
    B(s_tobias_fear, [("TOBIAS", "Then hold on to mine.")], lead=0.4),
    B(s_toby_wave, "You stand on the dam with Radar, watching the water go down."),
    B(s_toby_wave, "You're nineteen degrees now. Almost normal. Whatever normal is for someone like you."),
    # ---- THE FIRST GATE ----
    B(s_house, "A week later, Vane goes back to the island to fetch his father's things.", chapter="The first gate", mus="mystery", amb=AMB_IN,
      hud=None),
    B(s_vane_house, [("VANE", "Dad. The house on the island. The lights. What were you guarding?")], lead=0.4),
    B(lambda c, t, d, K: s_ed_close(c, t, d, K, look=(-0.3, 0.1), fear=0.2), [("EDMUND", "Gate three was never a gate, Arthur. Gate three was me. Watching.")], lead=0.5),
    B(lambda c, t, d, K: s_ed_close(c, t, d, K, look=(-0.3, 0.1), fear=0.2), [("EDMUND", "Watching the first one. The one I built before any of them.")], lead=0.4),
    B(s_map_wall, "The map on the wall. Forty-one red pins up and down the coast.", sfx=[(0.6, "sting", dict(g=0.2))]),
    B(s_map_wall, [("VANE", "Forty-one what, Dad?"), ("EDMUND", "Towns. Forty-one towns below the level of the sea.")], lead=0.4),
    B(s_map_wall, [("EDMUND", "Gate one isn't on any plan. It's under the sea. And it's older than all of us.")], lead=0.4, mus="dread"),
    B(lambda c, t, d, K: s_ed_close(c, t, d, K, look=(0.0, 0.0), fear=0.6), [("EDMUND", "And last month... it stopped answering.")], lead=0.8, min=4.0, fadeout=0.8,
      sfx=[("ve+0.3", "impact", dict(g=0.6, size=1.1)), ("ve+0.3", "bell", dict(g=0.3, f=98))]),
    B(s_end, "The Waterline will be back. Season three. The First Gate.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=98))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 2.0
    outlet_under(c, t, turn=0.2, big=1.0, flow=0.3)
    vignette(c, 0.4)
    text(c, "IT HELPED", 1000, 110, 70, WHITE, 1.0)
    text(c, "AGAIN?", 1000, 195, 70, (0.6, 0.75, 1.0), 1.0)

def thumb2(c):
    t = 1.0
    c.save(); c.translate(-220, 0); s_ed_close(c, t, 4.0, None, look=(0.3, -0.1), fear=0.6); c.restore()
    vignette(c, 0.45)
    text(c, "HE DROWNED", 990, 300, 64, WHITE, 1.0)
    text(c, "A VILLAGE", 990, 380, 64, RED, 1.0)

def thumb3(c):
    t = 1.0
    c.save(); c.translate(640, 400); c.scale(2.2, 2.2); c.translate(-860, -420)
    lake_dawn(c, t, drop=0.75, agnes_a=1.0, wave=True)
    c.restore()
    vignette(c, 0.4)
    text(c, "SHE WAVED", 640, 110, 76, WHITE, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 2 finale (Ep 12) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. The Man Who Drowned A Village (29 chars)  ← recommended
2. Gate Three | The Waterline Season 2 Finale
3. He Read All 200 Names Out Loud

Playlist: **The Waterline | Episode 12**

## Description
Midnight, three things at once: you open the bottom outlet under the lake, Nell rings the bell, and Vane brings his father, the man who signed the letter that drowned Old Hollow, to the top of the dam.

Season 2 finale. Thank you for watching. Did Edmund deserve forgiveness? Tell us in the comments.

Chapters
{ch}

Previously: Episode 11, I Walked Into The Lake To Find Who Rings The Bell. Season 3: The First Gate.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, season finale animation, drowned village, emotional animation, stick figure animation, dark survival story, animated mystery, the waterline season 2

## Pinned comment
Season 2 is done. Gate one is under the sea, and it stopped answering. Where do you think it is?

## Thumbnails (in this folder)
- thumb1: you and the big one turning the rusted outlet wheel underwater. Text "IT HELPED / AGAIN?". Recommended main.
- thumb2: Edmund's frightened face with glasses. Text "HE DROWNED / A VILLAGE".
- thumb3: Agnes waving from a rooftop as the lake drops at dawn. Text "SHE WAVED".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames (link Episode 9 to start Season 2).
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
