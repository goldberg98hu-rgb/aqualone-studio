# THE WATERLINE - Season 2, Episode 11: "Old Hollow"
from common import *
from core import B
from ep05 import june, JUNE_RIM
from ep07 import s_radio
from ep09 import tobias, TOB_RIM, fog_band, church, hills, s_tobias_close, s_tobias_fear, s_june_close, FOG, SODIUM
from ep10 import nell, s_nell_close, ctrl_in, s_gauge, reservoir, NELL_SCARF

EP = dict(num=11, file="WL11_Old_Hollow", title="I Walked Into The Lake To Find Who Rings The Bell", card="OLD HOLLOW")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "TOBIAS": ("bm_lewis", 0.92, "narrator", "TOBIAS"),
          "NELL": ("bf_isabella", 0.9, "narrator", "NELL"), "AGNES": ("bf_alice", 0.84, "far", "AGNES"),
          "VANE_R": ("am_onyx", 0.9, "radio", "VANE (RADIO)")}
DEEP = (0.01, 0.025, 0.06)
SHAWL = (0.42, 0.42, 0.46)
AMB_UNDER = dict(deep=0.9, water=0.0, wind=0.0, room=0.0)
AMB_SHORE = dict(water=0.5, wind=0.4, deep=0.0, room=0.0)
AMB_IN = dict(room=0.7, wind=0.25, water=0.0, deep=0.0)

# ---------------- art ----------------
def bubbles_up(c, t, n=24, speed=60, a=0.25, x0=40, x1=1240):
    for i in range(n):
        y = H - (t * speed + i * 47) % (H + 40); x = x0 + (i * 157) % (x1 - x0) + 6 * math.sin(t * 2 + i)
        c.new_path(); c.set_source_rgba(0.6, 0.75, 1.0, a); c.set_line_width(1.5); c.arc(x, y, 2 + i % 4, 0, 2 * PI); c.stroke()

def rays(c, t, n=5, a=0.04):
    for k in range(n):
        x = 150 + k * 260 + 30 * math.sin(t * 0.3 + k)
        c.set_source_rgba(0.5, 0.65, 0.9, a); c.move_to(x - 20, 0); c.line_to(x + 20, 0); c.line_to(x + 140, H); c.line_to(x - 70, H); c.close_path(); c.fill()

def agnes(c, x, gy, s, pose, face=1, t=0.0, a=1.0):
    j = fig(c, x, gy, s, pose, face, rim=UNDER_RIM, eyes="red", fill=UNDER_FILL, alpha=0.95 * a, rimw=0.7)
    hx, hy = j["head"]; r = j["r"]; nx, ny = j["neck"]
    c.set_source_rgba(*SHAWL, 0.9 * a)
    c.move_to(hx - r * 1.15, hy + r * 0.3); c.curve_to(hx - r * 1.3, hy - r * 1.5, hx + r * 1.3, hy - r * 1.5, hx + r * 1.15, hy + r * 0.3)
    c.line_to(nx + s * 0.16, ny + s * 0.2); c.line_to(nx - s * 0.16, ny + s * 0.2); c.close_path()
    c.move_to(hx - r * 0.75, hy + r * 0.2); c.curve_to(hx - r * 0.7, hy - r * 0.9, hx + r * 0.7, hy - r * 0.9, hx + r * 0.75, hy + r * 0.2); c.line_to(hx + r * 0.6, hy + r * 0.9); c.line_to(hx - r * 0.6, hy + r * 0.9); c.close_path()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    return j

def shore(c, t, rope=True, mood="dawn", you_k=0.0, people=True):
    sky(c, t, mood, moon_xy=None)
    c.set_source_rgb(0.14, 0.13, 0.18)
    c.move_to(-20, 330); c.line_to(1300, 380); c.line_to(1300, 420); c.line_to(-20, 420); c.close_path(); c.fill()
    wy = 470
    c.set_source_rgb(0.2, 0.17, 0.15)
    c.move_to(-20, 520); c.line_to(560, 520); c.line_to(1300, 760); c.line_to(-20, 760); c.close_path(); c.fill()
    c.set_source_rgb(0.32, 0.3, 0.3)
    c.move_to(-20, 515); c.line_to(560, 515); c.line_to(1300, 740); c.line_to(1300, 760); c.line_to(560, 535); c.line_to(-20, 535); c.close_path(); c.fill()
    m = MOODS[mood]
    g = cairo.LinearGradient(0, wy, 0, H); g.add_color_stop_rgb(0, *m["water"][0]); g.add_color_stop_rgb(1, *m["water"][1])
    c.set_source(g); c.move_to(620, wy); c.line_to(W + 20, wy); c.line_to(W + 20, H + 20); c.line_to(840, H + 20); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.15); c.set_line_width(2); c.move_to(620, wy); c.line_to(W + 20, wy); c.stroke()
    c.set_source_rgb(0.25, 0.2, 0.16); c.rectangle(500, 380, 10, 140); c.fill()
    c.set_source_rgb(0.85, 0.82, 0.72); c.rectangle(410, 380, 190, 60); c.fill()
    text(c, "OLD HOLLOW  2 KM", 505, 418, 20, (0.15, 0.15, 0.15), 1.0, shadow=False, spacing=1)
    ux = lerp(420, 760, you_k); uy = lerp(520, 600, clamp((ux - 560) / 400)) if ux > 560 else 520
    if people:
        june(c, 220, 520, 175, P(lean=-0.15, a1=(1.4, 0.3), a2=(1.3, 0.3)), 1, t, tablet=False)
        tobias(c, 110, 520, 185, STAND, 1, t)
        dog(c, 320, 520, 70, 1, t, "sit")
    hero(c, ux, uy, 185, walk(t * 1.1) if 0 < you_k < 1 else STAND, 1, t)
    if rope:
        c.set_source_rgba(0.85, 0.78, 0.6, 0.9); c.set_line_width(3)
        c.move_to(250, 430); c.curve_to(350, 560, ux - 100, uy - 20, ux, uy - 90); c.stroke()

def s_shore(c, t, d, K): shore(c, t, you_k=0.0)
def s_shore_walk(c, t, d, K): shore(c, t, you_k=seg(t, 0.3, d))

def descent(c, t, k):
    sky(c, t, "dawn", moon_xy=None)
    wy = 250
    g = cairo.LinearGradient(0, wy, 0, H); g.add_color_stop_rgb(0, 0.12, 0.15, 0.25); g.add_color_stop_rgb(1, *DEEP)
    c.set_source(g); c.rectangle(-20, wy, W + 40, H); c.fill()
    rays(c, t, 4, 0.05)
    c.set_source_rgb(0.08, 0.08, 0.1)
    c.move_to(-20, 200); c.line_to(1300, 760); c.line_to(-20, 760); c.close_path(); c.fill()
    c.set_source_rgb(0.22, 0.22, 0.24); c.set_line_width(10); c.move_to(-20, 196); c.line_to(1300, 756); c.stroke()
    x = lerp(100, 1000, k); y = 196 + (x + 20) * (560 / 1320)
    hero(c, x, y, 210, walk(t * 0.8), 1, t)
    c.set_source_rgba(0.85, 0.78, 0.6, 0.8); c.set_line_width(3); c.move_to(x, y - 75); c.curve_to(x - 200, y - 200, 0, 220, -20, 180); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(2); c.move_to(-20, wy); c.line_to(W + 20, wy); c.stroke()
    bubbles_up(c, t, 14, 50, 0.2)
    dark(c, 0.3 * k)

def s_descent(c, t, d, K): descent(c, t, seg(t, 0.0, d) * 0.5)
def s_descent2(c, t, d, K): descent(c, t, 0.5 + seg(t, 0.0, d) * 0.5)

def road(c, t, k=0.0, props=True, figures=0.0, rope=True, you=True):
    c.set_source_rgb(*DEEP); c.paint()
    rays(c, t)
    c.set_source_rgb(0.05, 0.07, 0.1); c.rectangle(-20, 560, W + 40, 200); c.fill()
    c.set_source_rgba(0.5, 0.55, 0.6, 0.3); c.set_line_width(4)
    for i in range(8):
        x = ((i * 220) - k * 600) % 1600 - 160
        c.move_to(x, 640); c.line_to(x + 100, 640); c.stroke()
    if props:
        off = k * 600
        for i in range(4):
            x = 200 + i * 420 - off % 420
            c.set_source_rgb(0.1, 0.12, 0.16); c.rectangle(x, 300, 10, 270); c.fill(); c.rectangle(x - 30, 296, 70, 10); c.fill()
        bx = 900 - off * 0.6
        c.set_source_rgb(0.1, 0.12, 0.16); c.rectangle(bx, 380, 180, 12); c.fill(); c.rectangle(bx, 380, 8, 190); c.fill(); c.rectangle(bx + 172, 380, 8, 190); c.fill()
        c.set_source_rgba(0.6, 0.7, 0.8, 0.4); c.rectangle(bx + 20, 400, 140, 50); c.fill()
        text(c, "BUS", bx + 90, 432, 24, (0.1, 0.12, 0.16), 1.0, shadow=False, spacing=3)
        cx = 500 - off * 0.8
        c.set_source_rgba(0.5, 0.55, 0.6, 0.6); c.set_line_width(4)
        c.arc(cx, 550, 26, 0, 2 * PI); c.stroke(); c.arc(cx + 80, 550, 26, 0, 2 * PI); c.stroke()
        c.move_to(cx, 550); c.line_to(cx + 30, 510); c.line_to(cx + 80, 550); c.move_to(cx + 30, 510); c.line_to(cx + 60, 510); c.stroke()
    if figures > 0:
        for i in range(5):
            climber(c, 150 + i * 240, 560, 120, STAND, 1 if i % 2 else -1, t, a=figures * 0.7)
    if you:
        hero(c, 640, 600, 190, walk(t * 0.7), 1, t)
        if rope:
            c.set_source_rgba(0.85, 0.78, 0.6, 0.7); c.set_line_width(3); c.move_to(640, 510); c.curve_to(560, 400, 420, 200, 300, -20); c.stroke()
    bubbles_up(c, t)

def s_road(c, t, d, K): road(c, t, seg(t, 0, d))
def s_road_far(c, t, d, K): road(c, t, 1.0 + seg(t, 0, d), figures=0.0)

HOUSE_COLS = [(0.06, 0.08, 0.12), (0.07, 0.09, 0.13), (0.05, 0.07, 0.11)]
def village_street(c, t, back=0.0, blocker=None, swing=True, you_x=640, sign=True):
    c.set_source_rgb(*DEEP); c.paint()
    rays(c, t)
    for i in range(6):
        x = -40 + i * 230; w = 200; h = 240 + (i % 3) * 40
        c.set_source_rgb(*HOUSE_COLS[i % 3]); c.rectangle(x, 560 - h, w, h); c.fill()
        c.set_source_rgba(0.3, 0.45, 0.7, 0.35); c.set_line_width(3); c.move_to(x - 10, 560 - h); c.line_to(x + w / 2, 560 - h - 70); c.line_to(x + w + 10, 560 - h); c.stroke()
        c.move_to(x - 10, 560 - h); c.line_to(x + w / 2, 560 - h - 70); c.line_to(x + w + 10, 560 - h); c.close_path(); c.fill()
        for (wx, wy_) in ((x + 30, 560 - h + 40), (x + 120, 560 - h + 40), (x + 30, 560 - h + 130), (x + 120, 560 - h + 130)):
            c.set_source_rgba(0.12, 0.18, 0.28, 0.9); c.rectangle(wx, wy_, 50, 66); c.fill()
            sx = wx + 25 + (back * 20 if ((wx + wy_) % 3) else -back * 20)
            c.save(); c.rectangle(wx, wy_, 50, 66); c.clip()
            if (int(wx) + int(wy_)) % 4 != 0:
                climber(c, sx, wy_ + 110, 120, STAND, 1, t, a=0.9 * (1 - back * 0.7))
            c.restore()
    if sign:
        c.set_source_rgb(0.35, 0.3, 0.22); c.rectangle(500, 330, 150, 40); c.fill()
        text(c, "BAKER", 575, 358, 24, (0.1, 0.08, 0.06), 1.0, shadow=False, spacing=4)
    if swing:
        ang = 0.4 * math.sin(t * 0.9)
        c.set_source_rgba(0.4, 0.45, 0.55, 0.7); c.set_line_width(3)
        c.move_to(1080, 380); c.line_to(1080 + 110 * math.sin(ang), 380 + 110 * math.cos(ang)); c.stroke()
        c.move_to(1160, 380); c.line_to(1160 + 110 * math.sin(ang), 380 + 110 * math.cos(ang)); c.stroke()
        c.rectangle(1070 + 110 * math.sin(ang), 486 + 110 * (math.cos(ang) - 1), 100, 8); c.fill()
    c.set_source_rgb(0.05, 0.07, 0.1); c.rectangle(-20, 560, W + 40, 200); c.fill()
    if blocker is not None:
        bx, bk = blocker
        climber(c, bx, 700, 380, STAND, -1, t, a=1.0)
    hero(c, you_x, 690, 200, walk(t * 0.7), 1, t)
    bubbles_up(c, t, 18, 40)

def s_street(c, t, d, K): village_street(c, t)
def s_street_back(c, t, d, K): village_street(c, t, back=seg(t, 0.3, 1.6))
def s_block(c, t, d, K): village_street(c, t, back=1.0, blocker=(lerp(980, 900, seg(t, 0.2, d)), 0), you_x=lerp(560, 680, seg(t, 0.2, d)), sign=False)
def s_block_step(c, t, d, K):
    k = ease(seg(t, 1.6, 2.6))
    village_street(c, t, back=1.0, blocker=(lerp(900, 1180, k), 0), you_x=lerp(680, 860, seg(t, 1.8, d)), sign=False)

def church_under(c, t, swing=0.0, ring=0.0):
    c.set_source_rgb(*DEEP); c.paint()
    rays(c, t, 4, 0.05)
    c.set_source_rgb(0.05, 0.07, 0.1); c.rectangle(-20, 600, W + 40, 200); c.fill()
    church(c, 640, 640, 1.8, t, swing=swing, lit=0.0, col=(0.14, 0.17, 0.22))
    if ring > 0:
        for r in range(5):
            rr = ((t * 90 + r * 60) % 320)
            c.set_source_rgba(0.7, 0.8, 1.0, ring * 0.35 * (1 - rr / 320)); c.set_line_width(3); c.arc(640, 210, rr, 0, 2 * PI); c.stroke()
    bubbles_up(c, t, 20, 40)

def s_church_under(c, t, d, K):
    church_under(c, t)
    hero(c, 360, 700, 170, walk(t * 0.6), 1, t)

def belfry_under(c, t, agnes_pose=None, rope_pull=0.0, you=True):
    c.set_source_rgb(0.02, 0.04, 0.08); c.paint()
    rays(c, t, 3, 0.05)
    c.set_source_rgb(0.06, 0.08, 0.12)
    for k in range(4): c.rectangle(80 + k * 330, 120, 40, 520); c.fill()
    c.rectangle(0, 620, W, 120); c.fill()
    sw = 0.25 * math.sin(t * 1.5) + rope_pull * 0.3
    c.save(); c.translate(640, 140); c.rotate(sw)
    c.set_source_rgb(0.4, 0.36, 0.28); c.move_to(-90, 210); c.line_to(-60, 0); c.line_to(60, 0); c.line_to(90, 210); c.close_path(); c.fill()
    c.set_source_rgba(0.6, 0.55, 0.4, 0.6); c.set_line_width(4); c.move_to(-88, 205); c.line_to(88, 205); c.stroke()
    c.restore()
    c.set_source_rgba(0.75, 0.6, 0.3, 0.8); c.set_line_width(5)
    c.move_to(640 + 210 * math.sin(sw), 340); c.line_to(820, 420 + 40 * rope_pull); c.stroke()
    if agnes_pose is not None:
        agnes(c, 860, 620, 230, agnes_pose, -1, t)
    if you:
        hero(c, 330, 620, 230, breathe(STAND, t), 1, t)
    bubbles_up(c, t, 16, 35)

def s_belfry(c, t, d, K): belfry_under(c, t, agnes_pose=P(a1=(2.6, 0.3), a2=(2.4, 0.4)))
def s_belfry_turn(c, t, d, K): belfry_under(c, t, agnes_pose=P(a1=(0.3, 0.2), a2=(-0.2, 0.2)))

def s_agnes_close(c, t, d, K, look=(-0.5, 0.0)):
    c.set_source_rgb(0.02, 0.04, 0.08); c.paint()
    glow(c, 640, 300, 500, (0.2, 0.35, 0.7), 0.18)
    face_close(c, t, x=640, look=look, light="moon", rimcol=UNDER_RIM, eyes="red", blink_at=(2.4,))
    x, y, r = 640, 420, 190
    c.set_source_rgba(*SHAWL, 0.95)
    c.move_to(x - r * 1.15, y + r * 0.9); c.curve_to(x - r * 1.4, y - r * 1.5, x + r * 1.4, y - r * 1.5, x + r * 1.15, y + r * 0.9)
    c.line_to(x + r * 0.9, y + r * 0.2); c.curve_to(x + r * 0.8, y - r * 1.05, x - r * 0.8, y - r * 1.05, x - r * 0.9, y + r * 0.2); c.close_path(); c.fill()
    bubbles_up(c, t, 10, 30, 0.2)

def s_rope_tug(c, t, d, K):
    c.set_source_rgb(*DEEP); c.paint()
    rays(c, t, 3, 0.06)
    tug = pulses(t, [0.6, 1.4, 2.2], 0.4)
    j = fig(c, 600, 690 - 20 * tug, 300, P(lean=-0.1 * tug, a1=(0.3, 0.2), a2=(-0.3, 0.2)), 1, rim=GOLD, rimw=1.2)
    hx, hy = j["hip"]
    c.new_path(); c.set_source_rgb(0.85, 0.78, 0.6); c.set_line_width(10)
    c.move_to(hx - 50, hy - 20); c.line_to(hx + 50, hy - 20); c.stroke()
    c.move_to(hx + 10, hy - 20); c.curve_to(hx + 60, 200 - 40 * tug, hx + 160, 60, hx + 260 + 30 * tug, -20); c.stroke()
    n = min(3, sum(1 for q in (0.6, 1.4, 2.2) if t > q))
    if n: text(c, str(n), 960, 360, 110, WHITE, 0.85)
    bubbles_up(c, t, 14, 40)

def outlet_diagram(c, t, wheel=0.0):
    BP = (0.06, 0.16, 0.32)
    c.set_source_rgb(*BP); c.paint()
    c.set_source_rgba(0.6, 0.75, 1, 0.12); c.set_line_width(1)
    for x in range(0, W, 40): c.move_to(x, 0); c.line_to(x, H)
    for y in range(0, H, 40): c.move_to(0, y); c.line_to(W, y)
    c.stroke()
    text(c, "PORT HOLLOW DAM  /  SECTION A-A", 640, 60, 24, (0.85, 0.92, 1), 0.9, shadow=False, spacing=3)
    c.set_source_rgba(0.85, 0.92, 1, 0.9); c.set_line_width(4)
    c.move_to(520, 120); c.line_to(640, 120); c.line_to(820, 620); c.line_to(400, 620); c.close_path(); c.stroke()
    c.set_source_rgba(0.3, 0.5, 0.8, 0.35); c.move_to(60, 140); c.line_to(500, 140); c.line_to(420, 620); c.line_to(60, 620); c.close_path(); c.fill()
    text(c, "RESERVOIR  99%", 240, 300, 26, (0.85, 0.92, 1), 0.9, shadow=False, spacing=2)
    c.set_source_rgba(0.85, 0.92, 1, 0.9); c.rectangle(430, 560, 420, 28); c.stroke()
    k = seg(t, 1.0, 2.0)
    c.set_source_rgba(1.0, 0.8, 0.3, k); c.set_line_width(6); c.rectangle(430, 560, 420, 28); c.stroke()
    c.save(); c.translate(640, 574); c.rotate(wheel * 6)
    c.set_source_rgba(1.0, 0.8, 0.3, 0.9); c.set_line_width(4); c.arc(0, 0, 40, 0, 2 * PI); c.stroke()
    for a in range(4): c.move_to(0, 0); c.line_to(40 * math.cos(a * PI / 2), 40 * math.sin(a * PI / 2)); c.stroke()
    c.restore()
    text(c, "BOTTOM OUTLET", 1040, 470, 34, (1.0, 0.8, 0.3), k, shadow=False, spacing=4)
    text(c, "NEVER OPENED", 1040, 515, 24, (0.95, 0.35, 0.3), fade(t, 2.2, 99, 0.3, 0.1), shadow=False, spacing=4)
    c.set_source_rgba(1.0, 0.8, 0.3, k); c.set_line_width(2); c.move_to(900, 480); c.line_to(860, 565); c.stroke()

def s_outlet(c, t, d, K): outlet_diagram(c, t)

def s_surface(c, t, d, K):
    k = seg(t, 0.3, d)
    shore(c, t, you_k=lerp(1.0, 0.55, k), mood="sunset")

def s_ctrl(c, t, d, K): ctrl_in(c, t)
def s_ctrl_dusk(c, t, d, K): ctrl_in(c, t, dusk=0.7)

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 2  /  EPISODE 3", name=EP["card"])

def s_end(c, t, d, K):
    end_card(c, t, d, "WHERE IS GATE THREE?", "NEXT: EPISODE 12", "GATE THREE")

BEATS = [
    # ---- COLD OPEN ----
    B(s_shore, "There's a road that goes into the lake.", fadein=1.0, mus="mystery", amb=AMB_SHORE, chapter="The road",
      hud=dict(water=2, flares=0, clock="6:30 AM")),
    B(s_shore, "Thirty years ago it went to a village. Now it just goes down.", cam=dict(z=(1.0, 1.15), c0=(560, 420))),
    B(s_shore_walk, "June ties a rope around your waist. Tobias holds the other end. Nobody says anything.", sfx=[(0.4, "steps", dict(dur=4, rate=1.3, kind="wet", g=0.25))]),
    B(s_shore_walk, [("JUNE", "Three tugs. Remember. Three tugs, and you come straight back up.")], lead=0.4),
    B(s_descent, "And you walk down the road. Into the water.", sfx=[(0.6, "splash", dict(g=0.3)), (1.4, "bubbles", dict(dur=3, g=0.3))], amb=dict(water=0.4, deep=0.4, wind=0.1, room=0.0)),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=98))]),
    # ---- THE NIGHT BEFORE ----
    B(s_gauge, [("JUNE", "Ninety-nine percent. One more night. Maybe two.")], lead=0.4, chapter="The night before", mus="tension", amb=AMB_IN,
      hud=dict(water=2, flares=0, clock="1:20 AM")),
    B(s_nell_close, [("NELL", "The bell under the lake rings back every night. Somebody down there is still listening.")], lead=0.4),
    B(s_tobias_close, [("TOBIAS", "My grandmother rang that bell. Agnes. Every Sunday, for forty years.")], lead=0.5),
    B(s_tobias_fear, [("TOBIAS", "She was one of the ones who stayed.")], lead=0.5),
    B(s_nell_close, [("NELL", "Toby. Look at me. I'm still here because of a bell. Maybe they are too.")], lead=0.4),
    B(s_ctrl, "Somebody has to go down there and ask what they want. Somebody the water can't hurt.", mus="dread"),
    B(s_ctrl, "Everybody in the room looks at you. Again.", cam=dict(z=(1.0, 1.12), c0=(420, 420))),
    B(s_tobias_fear, [("TOBIAS", "No. No, you saw them on those gates. They'll keep you.")], lead=0.4),
    B(s_nell_close, [("NELL", "Let them go, Toby. They're like me. The lake can't keep what doesn't belong to it.")], lead=0.4),
    B(s_june_close, [("JUNE", "Then we do it properly. A rope. Three tugs means come up. No arguments.")], lead=0.4),
    B(s_ctrl, "You take Lily's whistle off your neck and hang it around June's. If Radar runs, blow it.", mus="tender"),
    # ---- DOWN ----
    B(s_descent, "At first the water is just cold. Then it's dark. Then it's quiet.", chapter="Down", mus="mystery", amb=AMB_UNDER, hud=dict(water=2, flares=0, clock="6:41 AM")),
    B(s_descent2, "You don't need to breathe down here. You remember that now.", sfx=[(0.5, "heart", dict(dur=5, bpm=50, g=0.3))]),
    B(s_descent2, "That's the worst part.", min=3.2),
    B(s_descent2, "Somewhere in the harbor, you stood in a window like this for three years. You don't remember any of it. Maybe that's a mercy."),
    B(s_road, "The road keeps going. Street lamps that haven't been lit in thirty years."),
    B(s_road, "A bus stop. A bicycle, still leaning where somebody left it.", cam=dict(z=(1.05, 1.12))),
    B(s_road, "A car with its doors open. A suitcase on the back seat, packed for a trip that never happened.", cam=dict(z=(1.12, 1.05))),
    B(s_road_far, "The rope trails up behind you, toward a surface you can't see anymore.", cam=dict(z=(1.1, 1.0))),
    # ---- OLD HOLLOW ----
    B(s_street, "And then you're in Old Hollow.", chapter="Old Hollow", mus="dread", hud=dict(water=2, flares=0, clock="9:15 AM"), sfx=[(0.5, "sting", dict(g=0.15))]),
    B(s_street, "Every window has someone standing in it. Red eyes. Watching you walk by.", cam=dict(z=(1.0, 1.1)), sfx=[(0.4, "eyes", dict(g=0.3))]),
    B(s_street_back, "And when you look at them... they step back from the glass.", sfx=[(0.6, "whoosh", dict(dur=1.0, g=0.12))]),
    B(s_street_back, "Nell was right. They're afraid of you."),
    B(s_street_back, "A whole village. Two hundred people. Standing exactly where they stood the day the water came.", cam=dict(z=(1.0, 1.08))),
    B(s_street, "A swing in a garden moves by itself. A sign over a door still says BAKER.", cam=dict(z=(1.1, 1.2), c0=(800, 400))),
    B(s_block, "Not all of them are afraid.", mus="tension", min=3.4, sfx=[(0.3, "growl", dict(dur=3, g=0.3, f0=45))]),
    B(s_block, "One of them is standing in the middle of the road. Bigger than the others. Waiting.", sfx=[(0.4, "heart", dict(dur=5, bpm=96, g=0.45))]),
    B(s_block_step, "You don't stop. You keep walking straight at it. And at the last second... it steps aside.", sfx=[(1.6, "whoosh", dict(dur=1.0, g=0.25))]),
    B(s_church_under, "At the end of the street is the church. The bell is still in the tower.", mus="mystery"),
    # ---- AGNES ----
    B(s_belfry, "You climb the stairs. And at the top, holding the bell rope with both hands, is an old woman in a shawl.", chapter="Agnes", amb=AMB_UNDER, hud=dict(water=2, flares=0, clock="11:02 AM")),
    B(s_belfry_turn, "She turns around.", min=3.2, sfx=[(0.4, "eyes", dict(g=0.3))]),
    B(s_agnes_close, [("AGNES", "You're the one who came up. At the harbor.")], lead=0.6, mus="dread"),
    B(s_agnes_close, [("AGNES", "They talk about you, you know. The one who made the cold ones let go.")], lead=0.4),
    B(s_agnes_close, "Her eyes are red. But they're not empty. She remembers.", plate=("PORT HOLLOW  /  RULE 5", "THEY REMEMBER WHO THEY WERE", "rule", 3.6), min=4.6),
    B(s_agnes_close, [("AGNES", "My name is Agnes. I rang this bell every Sunday for forty years.")], lead=0.5, mus="tender"),
    B(s_agnes_close, [("AGNES", "Then they came with their letters. And I said no. And the water came anyway.")], lead=0.4),
    B(s_belfry, [("AGNES", "Every night, a girl rings the bell up on the dam. So I ring back. So she knows she isn't alone up there.")], lead=0.4),
    B(s_agnes_close, "You tell her the girl is Nell. Tobias's wife. Her grandson's wife.", cam=dict(z=(1.0, 1.1))),
    B(lambda c, t, d, K: s_agnes_close(c, t, d, K, look=(0.0, 0.3)), [("AGNES", "...Little Toby. He was five. He watched from the hill.")], lead=0.8, min=4.0),
    B(s_belfry, [("AGNES", "Tell him I waved. Right before the water came. Tell him I waved.")], lead=0.5),
    # ---- WHAT THEY WANT ----
    B(s_agnes_close, "You ask her why they're holding the gates open. Why they're drowning the valley.", chapter="What they want", mus="mystery"),
    B(s_agnes_close, [("AGNES", "We don't want to drown anybody. We want to see the sky. Thirty years in the dark.")], lead=0.4),
    B(s_agnes_close, [("AGNES", "Those gates are the only way the water goes down. So we hold them open.")], lead=0.4),
    B(s_belfry, "They aren't trying to flood Port Hollow. They're trying to empty the lake. Port Hollow is just in the way."),
    B(s_agnes_close, [("AGNES", "We never chose the valley. The valley chose to sit below us.")], lead=0.4),
    B(s_rope_tug, "The rope around your waist goes tight. One. Two. Three.", mus="tension", sfx=[(0.6, "knock", dict(g=0.3)), (1.4, "knock", dict(g=0.3)), (2.2, "knock", dict(g=0.3))]),
    B(s_agnes_close, [("AGNES", "Your friends want you back. Go on. But listen first.")], lead=0.4),
    B(s_agnes_close, [("AGNES", "There's another way. The gate at the bottom. The one they built and never once opened.")], lead=0.4),
    B(s_outlet, "The bottom outlet. A pipe through the foot of the dam. Into the river. Not over the town.", mus="hope"),
    B(s_agnes_close, [("AGNES", "Open it, and the lake goes down slowly. And Old Hollow sees the sun again.")], lead=0.4),
    B(s_agnes_close, [("AGNES", "Do that... and we'll let go of the gates.")], lead=0.5, min=3.6),
    B(s_belfry, "A deal with the drowned. You've made worse ones. Probably.", mus="tender"),
    B(lambda c, t, d, K: s_agnes_close(c, t, d, K, look=(-0.6, -0.1)), [("AGNES", "And one more thing. Bring us the man who signed the letter.")], lead=0.6, mus="dread"),
    B(s_belfry, "You tell her he's dead. He must be. That was thirty years ago."),
    B(lambda c, t, d, K: s_agnes_close(c, t, d, K, look=(-0.2, 0.0)), [("AGNES", "He isn't dead. He's at the third gate.")], lead=0.8, min=4.0),
    B(lambda c, t, d, K: s_agnes_close(c, t, d, K, look=(-0.2, 0.0)), [("AGNES", "Sometimes, at night, he calls to us. He's very afraid of the water.")], lead=0.5),
    B(s_rope_tug, "One. Two. Three. Harder this time.", sfx=[(0.6, "knock", dict(g=0.4)), (1.4, "knock", dict(g=0.4)), (2.2, "knock", dict(g=0.4))]),
    # ---- UP ----
    B(s_descent2, "You walk back up the road. The faces in the windows watch you go.", chapter="Up", mus="tension", amb=AMB_UNDER),
    B(s_road_far, "The big one is still standing in the road. This time it moves aside before you even get close."),
    B(s_surface, "When you come out of the water, the sun is going down. You were gone all day.", amb=AMB_SHORE, hud=dict(water=2, flares=0, clock="7:52 PM"),
      sfx=[(0.4, "splash", dict(g=0.35))]),
    B(s_surface, [("JUNE", "Eight hours. Eight hours! I was about to come down after you!")], lead=0.3),
    B(s_tobias_close, [("TOBIAS", "...Did you see her?")], lead=0.6, min=3.2),
    B(s_tobias_fear, "You tell him. She remembers him. Five years old. Watching from the hill.", mus="tender"),
    B(s_tobias_fear, [("TOBIAS", "She waved to me. Right before. I always thought I imagined it.")], lead=0.5),
    B(s_tobias_close, "Tobias sits down on the wet concrete and doesn't say anything for a long time."),
    B(s_outlet, [("JUNE", "The bottom outlet. Of course. It's on every plan and nobody's ever touched it.")], lead=0.4, mus="hope"),
    B(s_outlet, [("JUNE", "Open that wheel even halfway, and the lake drops a metre a day. Into the river. The valley stays dry.")], lead=0.4),
    B(s_june_close, [("JUNE", "But the wheel's at the foot of the dam. Underwater. Thirty years of rust.")], lead=0.4),
    B(s_june_close, "You don't have to say it. Underwater is where you're useful."),
    B(s_ctrl_dusk, [("NELL", "And the man who signed the letter? Vane's father?")], lead=0.4, amb=AMB_IN),
    B(s_ctrl_dusk, "Nobody has an answer. And then Hale's radio, in June's bag, starts to crackle.", mus="mystery", sfx=[(1.4, "static", dict(dur=4, g=0.12))]),
    B(s_radio, [("VANE_R", "June? June, it's Vane. Can you hear me?")], lead=0.5, sfx=[(0.2, "static", dict(dur=4, g=0.1))]),
    B(s_radio, [("VANE_R", "I went through my father's papers. The torn page. I found it.")], lead=0.4),
    B(s_radio, [("VANE_R", "Gate three isn't a gate. It's a house. On an island. In the middle of a lake.")], lead=0.4, mus="dread"),
    B(s_radio, [("VANE_R", "And somebody's been paying the electric bill. Every month. For thirty years.")], lead=0.5),
    B(s_radio, [("VANE_R", "I'm going there. Tonight. And I need someone who knows the water.")], lead=0.5, fadeout=0.8),
    B(s_end, "Next time. Episode twelve. Gate Three.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=98))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 1.0
    village_street(c, t, back=0.0, sign=True)
    vignette(c, 0.4)
    text(c, "A WHOLE TOWN", 640, 100, 66, WHITE, 1.0)
    text(c, "UNDER THE LAKE", 640, 180, 66, (0.6, 0.75, 1.0), 1.0)

def thumb2(c):
    t = 1.0
    s_agnes_close(c, t, 4.0, None, look=(-0.3, 0.0))
    vignette(c, 0.45)
    text(c, "SHE", 1070, 300, 70, WHITE, 1.0)
    text(c, "REMEMBERS", 1070, 380, 54, (0.6, 0.75, 1.0), 1.0)

def thumb3(c):
    t = 2.0
    village_street(c, t, back=1.0, blocker=(900, 0), you_x=680, sign=False)
    vignette(c, 0.4)
    text(c, "DON'T", 320, 120, 80, WHITE, 1.0)
    text(c, "STOP", 320, 210, 90, RED, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 2, Episode 3 (Ep 11) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. I Walked Into The Lake To Find Who Rings The Bell (48 chars)  ← recommended
2. Old Hollow | The Waterline Season 2
3. There's A Whole Town Under This Lake

Playlist: **The Waterline | Episode 11**

## Description
The reservoir is at 99 percent. One more night, maybe two. Somebody has to walk down the old road into the lake and ask the drowned village of Old Hollow what it wants. You're the only one the water can't hurt.

At the bottom: street lamps, a bus stop, faces in every window, and an old woman in a shawl still holding the bell rope.

Would you have walked straight at the big one? Tell us in the comments.

Chapters
{ch}

Previously: Episode 10, Someone Rings The Bell From The Dam. Next: Episode 12, Gate Three.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, underwater town, drowned village animation, survival story animated, stick figure animation, dark survival story, animated mystery, the waterline season 2

## Pinned comment
Port Hollow rule 5: they remember who they were. Who do you think lives in the house on the island?

## Thumbnails (in this folder)
- thumb1: the drowned street with red eyes in every window and the BAKER sign. Text "A WHOLE TOWN / UNDER THE LAKE". Recommended main.
- thumb2: Agnes in her shawl, red eyes. Text "SHE / REMEMBERS".
- thumb3: the big one blocking the road, you walking at it. Text "DON'T / STOP".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
