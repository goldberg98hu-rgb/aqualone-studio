# THE WATERLINE - Episode 2: "Don't Swim After Dark"
from common import *
from core import B

EP = dict(num=2, file="WL02_Dont_Swim_After_Dark", title="Something In The Water Is Copying Voices",
          card="DON'T SWIM AFTER DARK")

VOICES = {"MAN": ("am_adam", 0.98, "far", "IN THE WATER"), "HALE": ("bm_george", 0.9, "narrator", "HALE")}

YS = 170; DS = 80
PURPLE = (0.85, 0.35, 1.0)
HALE_RIM = (0.86, 0.84, 0.96)
MAN_RIM = (0.8, 0.78, 0.9)

# ---------------- ep2 props & sets ----------------
def hale(c, x, gy, s, pose, face=1, t=0.0, **kw):
    p = dict(pose); p["lean"] = p["lean"] + 0.12
    return fig(c, x, gy, s, p, face, rim=HALE_RIM, glasses=True, cane=True, rimw=0.8, **kw)

def greenhouse(c, t, x, roof_y, s=1.0, light=1.0, flick=1.0):
    """Glass greenhouse with purple grow lights. x = left edge."""
    w, h = 420 * s, 170 * s
    k = light * flick
    glow(c, x + w / 2, roof_y - h * 0.6, 900 * s, PURPLE, 0.28 * k)
    c.set_source_rgba(*mixc(PURPLE, (0.1, 0.05, 0.15), 0.55), 0.55 + 0.25 * k)
    c.move_to(x, roof_y); c.line_to(x, roof_y - h); c.line_to(x + w / 2, roof_y - h - 70 * s); c.line_to(x + w, roof_y - h); c.line_to(x + w, roof_y); c.close_path(); c.fill()
    rng = random.Random(3)
    for i in range(9):
        px = x + 30 * s + i * 44 * s; ph = rng.uniform(60, 120) * s
        c.set_source_rgba(0.04, 0.02, 0.06, 0.95); c.set_line_width(4 * s)
        c.move_to(px, roof_y); c.line_to(px, roof_y - ph); c.stroke()
        for j in range(3):
            c.arc(px + rng.uniform(-14, 14) * s, roof_y - ph + rng.uniform(0, 50) * s, rng.uniform(9, 16) * s, 0, 2 * PI); c.fill()
        if i % 2 == 0:
            c.set_source_rgba(1, 0.25, 0.2, 0.9); c.arc(px + 8 * s, roof_y - ph + 30 * s, 5 * s, 0, 2 * PI); c.fill()
    for j in range(3):
        yy = roof_y - h + 20 * s + j * 6 * s
        c.set_source_rgba(1, 0.6, 1.0, 0.9 * k); c.rectangle(x + 40 * s, yy, w - 80 * s, 4 * s); c.fill()
    c.set_source_rgba(0.1, 0.07, 0.13, 1); c.set_line_width(5 * s)
    c.move_to(x, roof_y); c.line_to(x, roof_y - h); c.line_to(x + w / 2, roof_y - h - 70 * s); c.line_to(x + w, roof_y - h); c.line_to(x + w, roof_y); c.stroke()
    for i in range(1, 6):
        c.move_to(x + i * w / 6, roof_y); c.line_to(x + i * w / 6, roof_y - h - (70 * s) * (1 - abs(i - 3) / 3)); c.stroke()

def generator(c, t, x, roof_y, s=1.0, run_=1.0):
    c.set_source_rgb(0.12, 0.12, 0.1); c.rectangle(x - 50 * s, roof_y - 70 * s, 100 * s, 70 * s); c.fill()
    c.set_source_rgb(0.5, 0.42, 0.12); c.rectangle(x - 50 * s, roof_y - 70 * s, 100 * s, 10 * s); c.fill()
    c.set_source_rgb(0.08, 0.08, 0.08); c.rectangle(x + 30 * s, roof_y - 100 * s, 10 * s, 32 * s); c.fill()
    if run_ > 0: smoke(c, x + 35 * s, roof_y - 100 * s, t, 0.5 * run_, (0.35, 0.33, 0.4), 4)
    sh = math.sin(t * 50) * 1.2 * run_
    c.set_source_rgba(0.3, 1, 0.4, 0.8 * run_); c.arc(x - 30 * s + sh, roof_y - 40 * s, 4 * s, 0, 2 * PI); c.fill()

def hale_bld(c, t, mood="night", wl=4.5, x=560, w=440, gy=1000, fh=64, light=1.0, flick=1.0, eyes=0.0, ladder=0.0, raft_x=None, flare=0.0):
    """Hale's 12-floor building with the greenhouse roof. Returns roof y, water y."""
    sky(c, t, mood)
    wy = wl_y(gy, fh, wl)
    far_city(c, t, wy, mood, spire_x=1180, beam=False, spire_scale=0.7)
    building(c, 60, 300, gy, 9, fh, mood, seed=7, wall=mixc(MOODS[mood]["bld"], (0, 0, 0), 0.25))
    top = building(c, x, w, gy, 12, fh, mood, seed=12)
    gk = light * flick
    c.set_source_rgba(*PURPLE, 0.12 * gk); c.rectangle(x - 6, top, w + 12, 12 * fh); c.fill()
    greenhouse(c, t, x + 10, top, 0.75, light, flick)
    generator(c, t, x + w - 60, top, 0.7, light)
    refl = [(x + w / 2, PURPLE, 0.75 * gk, 260)]
    if flare > 0: refl.append((raft_x or 300, FLARE, 0.7 * flare, 90))
    water(c, t, wy, mood, refl=refl, seed=14)
    if ladder > 0:
        lx = x + w * 0.3; bot = lerp(top, wy - 10, ease(ladder))
        c.set_source_rgba(0.62, 0.55, 0.42, 0.95); c.set_line_width(3)
        c.move_to(lx - 14, top); c.line_to(lx - 14, bot); c.move_to(lx + 14, top); c.line_to(lx + 14, bot); c.stroke()
        yy = top + 20
        while yy < bot:
            c.move_to(lx - 14, yy); c.line_to(lx + 14, yy); c.stroke(); yy += 22
    if eyes > 0:
        xs = [60 + i * 70 for i in range(18)]
        lit = [(x + w / 2, 380 * gk)]
        if flare > 0: lit.append((raft_x or 300, 240 * flare))
        eyes_rise(c, t, wy, xs, 40, 12, eyes, s=11, seed=3, body=0.5, lit=lit)
    if raft_x is not None:
        raft_side(c, raft_x, wy, 0.5, t)
    return top, wy

def water_man(c, x, wy, s, t, red=0.0, wave=1.0, sink=0.0, a=1.0):
    """The neighbour's shape standing chest-deep in deep water."""
    c.save(); c.rectangle(-500, -500, W + 1000, wy + 500); c.clip()
    pose = mix(STAND, WAVE, wave) if int(t * 2.5) % 2 or wave < 0.5 else mix(STAND, P(a1=(2.3, 0.9), a2=(-0.1, 0.2)), wave)
    fig(c, x, wy + s * 0.55 + sink * s, s, pose, -1, rim=mixc(MAN_RIM, UNDER_RIM, red), rimw=0.7, cap=True,
        eyes="red" if red > 0.5 else "white", fill=mixc(INK, UNDER_FILL, red), alpha=a)
    c.restore()
    c.set_source_rgba(0.75, 0.78, 1, 0.35 * a); c.set_line_width(2)
    c.save(); c.translate(x, wy + 2); c.scale(3.2, 0.5); c.arc(0, 0, s * 0.1, 0, 2 * PI); c.restore(); c.stroke()

def raft_travel(c, t, mood="night", life=1.0, off=0.0, eyes=1.0, paddle=True, beam=False, purple=0.0, bump=0.0, flare_on=True):
    """Side view: you + Radar on the raft at night, roofs drifting past."""
    sky(c, t, mood)
    wy = 500
    far_city(c, t, wy, mood, off=off * 0.3, spire_x=1100, beam=beam, spire_scale=0.6)
    rng = random.Random(5)
    for i in range(8):
        bx = (i * 330 - off) % 2600 - 600; bh = rng.uniform(40, 150); bw = rng.uniform(140, 240)
        c.set_source_rgb(*mixc(MOODS[mood]["bld"], (0, 0, 0), 0.15)); c.rectangle(bx, wy - bh, bw, bh + 4); c.fill()
    if purple > 0: glow(c, 1150, wy - 120, 500, PURPLE, 0.3 * purple)
    lit = life if flare_on else 0.0
    refl = [(470, FLARE, 0.8 * lit, 110)] if lit > 0 else []
    if purple > 0: refl.append((1150, PURPLE, 0.6 * purple, 200))
    water(c, t, wy, mood, refl=refl, seed=19)
    if eyes > 0:
        eyes_rise(c, t, wy, [60, 150, 240, 340, 760, 860, 960, 1070, 1180], 40, 10, eyes, s=12, seed=6, body=0.5,
                  lit=[(470, 460 * lit)] if lit > 0 else [])
    rx = 560 + bump * 6 * math.sin(t * 40)
    top = raft_side(c, rx, wy, 1.4, t, tilt=bump * 0.04 * math.sin(t * 30))
    radio(c, rx + 130, top, 0.55, t, 0.0)
    pose = mix(PADDLE1, PADDLE2, (math.sin(t * 3.2) + 1) / 2) if paddle else KNEEL
    hero(c, rx + 10, top, 170, pose, -1, t)
    dog(c, rx - 110, top, 70, -1, t, "growl" if eyes > 0.6 and lit < 0.5 else "sit")
    if flare_on:
        fx, fy = flare_stick(c, rx - 170, top, -0.5, 52, lit=lit > 0.05, t=t, seed=5, life=max(0.05, lit))
        if lit > 0: glow(c, fx, fy, 520 * lit, FLARE, 0.16 * lit)
    return wy, top

def blueprint(c, t, k=1.0):
    c.set_source_rgb(0.05, 0.12, 0.26); c.paint()
    c.set_source_rgba(0.6, 0.75, 1, 0.12); c.set_line_width(1)
    for x in range(0, W, 40): c.move_to(x, 0); c.line_to(x, H); c.stroke()
    for y in range(0, H, 40): c.move_to(0, y); c.line_to(W, y); c.stroke()
    c.set_source_rgba(0.85, 0.92, 1, 0.85 * k); c.set_line_width(3)
    c.move_to(120, 520); c.line_to(1160, 520); c.stroke()
    for i in range(5):
        x = 200 + i * 220
        c.rectangle(x, 300, 120, 220); c.stroke()
        c.move_to(x + 60, 300); c.line_to(x + 60, 260); c.stroke()
    c.set_dash([12, 8]); c.move_to(120, 340); c.line_to(1160, 340); c.stroke(); c.set_dash([])
    text(c, "HARBOR GATE", 640, 160, 54, (0.9, 0.95, 1), k, spacing=8, shadow=False)
    text(c, "FLOOD BARRIER  -  SECTION A-E", 640, 205, 18, (0.7, 0.8, 1), k, spacing=4, shadow=False)
    text(c, "DESIGN: R. HALE", 1040, 640, 18, (0.7, 0.8, 1), k, shadow=False)

def receipt(c, t, show_date=0.0, purple=0.0):
    c.set_source_rgb(0.03, 0.02, 0.05); c.paint()
    if purple > 0: glow(c, 640, 360, 700, PURPLE, 0.25 * purple)
    c.save(); c.translate(640, 380); c.rotate(-0.04 + 0.01 * math.sin(t))
    paper = mixc((0.82, 0.8, 0.74), (0.85, 0.7, 0.95), 0.25 * purple)
    c.set_source_rgb(*paper); c.rectangle(-170, -260, 340, 520); c.fill()
    c.set_source_rgba(0.5, 0.5, 0.6, 0.25)
    for k in range(6): c.arc(-120 + k * 50, 160 - k * 20, 40 + k * 6, 0, 2 * PI); c.fill()
    col = (0.15, 0.13, 0.15)
    text(c, "HARBOR CAFE", 0, -200, 30, col, 1, shadow=False)
    text(c, "TABLE 6", 0, -150, 20, col, 0.8, shadow=False)
    for k, (a, b_) in enumerate((("COFFEE", "2.50"), ("TOAST", "3.00"), ("TOTAL", "5.50"))):
        text(c, a, -120, -80 + k * 44, 20, col, 0.8, center=False, shadow=False)
        text(c, b_, 70, -80 + k * 44, 20, col, 0.8, center=False, shadow=False)
    text(c, "11:58 PM", 0, 195, 34, (0.75, 0.1, 0.1), 1.0, shadow=False)
    if show_date > 0:
        c.restore()
        glow(c, 640, 640, 170, RED, 0.3 * show_date)
        text(c, "OCT 14  -  3 YEARS AGO", 640, 655, 22, (0.6, 0.1, 0.1), show_date, shadow=False)
        return
    c.restore()

# ---------------- shots ----------------
def s_c_flare_low(c, t, d, K):
    raft_travel(c, t, life=lerp(0.45, 0.15, t / d), off=t * 20, eyes=1.0)
    post(c, t, 0.0)

def s_c_voice(c, t, d, K):
    wy, top = raft_travel(c, t, life=0.12, off=0, eyes=0.8, paddle=False)
    water_man(c, 1030, wy, 120, t, red=0.0)

def s_c_know(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.04); c.paint()
    face_close(c, t, look=(0.7, 0.0), light="moon", fear=0.5, blink_at=(1.6,))

def s_c_growl(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.04); c.paint()
    glow(c, 900, 200, 600, (0.6, 0.6, 0.9), 0.1)
    dog_close(c, t, 560, 450, 1.0, "growl", 1)

def s_c_who(c, t, d, K):
    wy, top = raft_travel(c, t, life=0.1, off=0, eyes=0.9, paddle=False)
    water_man(c, 1030, wy, 120, t, red=seg(t, K.vs(0) + 0.5, K.vs(0) + 0.7), wave=1 - seg(t, 0.2, 0.8))

def s_title(c, t, d, K):
    title_card(c, t, d, ep="EPISODE 2", name=EP["card"])

def s_dark_paddle(c, t, d, K):
    raft_travel(c, t, life=0.95, off=t * 30, eyes=0.8, beam=False)

def s_radio_dead(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.04); c.paint()
    glow(c, 250, 300, 700, FLARE, 0.22)
    radio(c, 640, 560, 4.0, t, 0.0)

def s_td_follow(c, t, d, K):
    cx, cy = 1900, 1700
    rx, ry = cx + 80 * t, cy - 30 * t
    eyes = [(rx + 230 * math.cos(a + t * 0.2), ry + 230 * math.sin(a + t * 0.2)) for a in [i * 0.42 for i in range(15)]]
    td_set(c, t, K, "night", 4.5, lights=[(rx, ry, 280, FLARE, 0.5)], eyes=eyes, eye_k=1.0, beam=False)
    raft_td(c, rx, ry, 0.5, -0.4); td(c, rx - 5, ry, 8, -0.4 + 0.3 * math.sin(t * 3), t * 4, rim=GOLD, pack=True)
    td_dog(c, rx + 18, ry + 10, 5, -0.4, t); flare_fx(c, rx + 28, ry - 18, 5, t, 1, 0.9)

def s_fifteen(c, t, d, K):
    raft_travel(c, t, life=lerp(0.8, 0.6, t / d), off=t * 30 + 200, eyes=0.9)

def s_aim(c, t, d, K):
    raft_travel(c, t, life=0.55, off=t * 30 + 400, eyes=0.9, purple=0.0)

def s_sputter(c, t, d, K):
    fl = 0.5 * (1 - seg(t, K.vs(0) + 0.6, K.vend() + 0.3)) * (0.6 + 0.4 * (math.sin(t * 37) > 0))
    raft_travel(c, t, life=fl, off=600, eyes=1.0, paddle=False)

def s_all_at_once(c, t, d, K):
    cx, cy = 2300, 1550
    eyes = [(cx + rr * math.cos(a), cy + rr * math.sin(a)) for rr in (90, 150, 230, 320) for a in [i * 0.5 + rr for i in range(13)]]
    td_set(c, t, K, "night", 4.5, lights=[], eyes=eyes, eye_k=seg(t, 0.3, 2.0), beam=False)
    raft_td(c, cx, cy, 0.5, -0.4); td(c, cx - 5, cy, 8, -0.4, 0, rim=GOLD, pack=True); td_dog(c, cx + 18, cy + 10, 5, -0.4, t)

def s_still(c, t, d, K):
    raft_travel(c, t, life=0.0, off=600, eyes=1.0, paddle=False, flare_on=True)

def s_bump(c, t, d, K):
    bp_ = max(pulses(t, [K.vs(0) + 0.3, K.vs(1) + 0.2], 0.6), 0)
    raft_travel(c, t, life=0.0, off=600, eyes=1.0, paddle=False, bump=bp_)

def s_growl_raft(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.04); c.paint()
    glow(c, 900, 200, 600, (0.6, 0.6, 0.9), 0.08)
    dog_close(c, t, 600, 460, 1.0, "growl", -1)

def s_man_far(c, t, d, K, red=0.0):
    wy, top = raft_travel(c, t, life=0.0, off=600, eyes=0.6, paddle=False)
    water_man(c, 1030, wy, 120, t, red=red)

def s_man_close(c, t, d, K, red=0.0):
    sky(c, t, "night", moon_xy=(1000, 120))
    wy = 520
    far_city(c, t, wy, "night", spire_x=None)
    water(c, t, wy, "night", refl=((1000, (0.8, 0.8, 1), 0.45, 70),), seed=22)
    water_man(c, 640, wy, 330, t, red=red, wave=1.0 if red < 0.5 else 0.0)

def s_six_deep(c, t, d, K):
    sky(c, t, "night")
    wy = 260
    far_city(c, t, wy, "night", spire_x=None)
    building(c, 820, 360, 260 + 6 * 64 + 64 * 0.5, 9, 64, "night", numbers=True, seed=2)
    water(c, t, wy, "night", seed=23, alpha=0.82)
    water_man(c, 420, wy, 150, t, red=0.0, wave=0.6)
    a = seg(t, K.vs(0) + 0.3, K.vs(0) + 1.0)
    c.set_source_rgba(*RED, 0.8 * a); c.set_line_width(3); c.set_dash([10, 8])
    c.move_to(420, wy + 30); c.line_to(420, H); c.stroke(); c.set_dash([])
    text(c, "6 FLOORS DEEP", 560, 520, 30, RED, a)

def s_why(c, t, d, K):
    s_man_close(c, t, d, K, red=seg(t, K.vend() + 0.1, K.vend() + 0.35))

def s_rule5(c, t, d, K):
    s_man_close(c, t, d, K, red=1.0)
    dark(c, 0.3)

def s_sinks(c, t, d, K):
    wy, top = raft_travel(c, t, life=0.0, off=600, eyes=0.8, paddle=False)
    k = seg(t, 0.3, 2.0)
    if k < 1: water_man(c, 1030, wy, 120, t, red=1.0, wave=0.0, sink=k * 0.9, a=1 - k * 0.5)

def s_purple_seen(c, t, d, K):
    raft_travel(c, t, life=0.0, off=600, eyes=0.8, paddle=False, purple=seg(t, 0.5, 2.5))

def s_hale_far(c, t, d, K):
    hale_bld(c, t, "night", 4.5, eyes=0.8, raft_x=200 + 40 * t / d)

def s_paddle_hard(c, t, d, K):
    raft_travel(c, t, life=0.0, off=600 + t * 140, eyes=1.0, purple=0.6 + 0.3 * seg(t, 0, d))
    rain(c, t, 0.0)

def s_td_chase(c, t, d, K):
    hx, hy = 2700, 1250
    u = t / d
    rx, ry = lerp(hx - 520, hx - 160, ease(u)), lerp(hy + 300, hy + 90, ease(u))
    eyes = [(rx - 120 - k * 50 + 30 * math.sin(t * 2 + k), ry + 60 * math.sin(k * 1.7) + 40) for k in range(14)]
    td_set(c, t, K, "night", 4.5, lights=[(hx, hy, 520, PURPLE, 0.55)], eyes=eyes, eye_k=1.0, beam=False)
    raft_td(c, rx, ry, 0.5, -0.6); td(c, rx - 5, ry, 8, -0.6 + 0.4 * math.sin(t * 5), t * 8, rim=GOLD, pack=True)
    td_dog(c, rx + 18, ry + 10, 5, -0.6, t)

def s_purple_water(c, t, d, K):
    hale_bld(c, t, "night", 4.5, eyes=1.0, raft_x=lerp(330, 480, ease(t / d)))

def s_ladder(c, t, d, K):
    top, wy = hale_bld(c, t, "night", 4.5, eyes=1.0, ladder=seg(t, 0.4, 1.6), raft_x=480)

def s_climb(c, t, d, K):
    top, wy = hale_bld(c, t, "night", 4.5, eyes=1.0, ladder=1.0, raft_x=lerp(480, 380, seg(t, 2.5, d)))
    lx = 560 + 440 * 0.3
    k = seg(t, 0.5, d - 0.3)
    y = lerp(wy - 12, top, k)
    hero(c, lx, y, 60, mix(P(a1=(2.8, 0.2), a2=(2.5, 0.4), l1=(0.6, 1.2), l2=(0.0, 0.3)), P(a1=(2.5, 0.4), a2=(2.8, 0.2), l1=(0.0, 0.3), l2=(0.6, 1.2)),
         (math.sin(t * 6) + 1) / 2), 1, t, radar=True)
    hale(c, lx + 70, top, 60, P(lean=0.3, a1=(1.8, 0.4), a2=(0.2, 0.2)), -1, t)

def roof_hale_bg(c, t, flick=1.0, eyes=0.0, mood="night"):
    sky(c, t, mood)
    far_city(c, t, HORIZON, mood, spire_x=SPIRE_FAR_X, beam=False, spire_scale=0.55)
    water(c, t, HORIZON, mood, refl=((640, PURPLE, 0.5 * flick, 240),), seed=3, calm=0.6)
    if eyes > 0:
        rng = random.Random(9)
        for i in range(14):
            x = rng.uniform(40, W - 40); y = rng.uniform(HORIZON + 30, ROOF_Y - 12)
            a = eyes * clamp(abs(x - 640) / 500 * (1.6 - flick) - 0.1) if flick > 0.2 else eyes
            under_eyes(c, x, y, 6 + (y - HORIZON) * 0.08, t, a, i, 0.3)
    deck = mixc(MOODS[mood]["bld"], (0, 0, 0), 0.15)
    c.set_source_rgb(*deck); c.rectangle(-400, ROOF_Y, W + 800, H); c.fill()
    c.set_source_rgb(*mixc(deck, (0.5, 0.45, 0.6), 0.25)); c.rectangle(-400, ROOF_Y - 6, W + 800, 8); c.fill()
    greenhouse(c, t, 150, ROOF_Y, 1.2, 1.0, flick)
    generator(c, t, 1100, ROOF_Y, 1.0, flick)
    c.set_source_rgba(*PURPLE, 0.1 * flick); c.paint()

def flick_at(t, events):
    """events: list of (start, dur) where the lights stutter."""
    f = 1.0
    for (s_, dur) in events:
        if s_ <= t < s_ + dur:
            f = 0.15 if (int((t - s_) * 14) % 3 == 0) else 0.55
    return f

def s_meet(c, t, d, K):
    roof_hale_bg(c, t)
    hero(c, 820, ROOF_Y, YS, breathe(STAND, t), -1, t)
    dog(c, 920, ROOF_Y, DS, -1, t, "sit")
    hale(c, 640, ROOF_Y, YS * 0.95, P(a1=(1.3, 0.6), a2=(0.2, 0.2)), 1, t)

def s_hale_talk(c, t, d, K, flick=1.0, pose=None, hero_pose=None):
    roof_hale_bg(c, t, flick)
    hale(c, 560, ROOF_Y, YS * 0.95, pose or breathe(STAND, t), 1, t)
    hero(c, 860, ROOF_Y, YS, hero_pose or breathe(STAND, t), -1, t)
    dog(c, 960, ROOF_Y, DS, -1, t, "sit")

def s_hale_close(c, t, d, K):
    roof_hale_bg(c, t)
    dark(c, 0.45)
    face_close(c, t, x=600, look=(0.6, 0.1), light="gold", rimcol=HALE_RIM, blink_at=(1.4, 5.2))
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(5)
    for ex in (600 - 55 + 27, 600 + 55 + 27):
        c.arc(ex, 410, 32, 0, 2 * PI); c.stroke()

def s_blueprint(c, t, d, K):
    blueprint(c, t, seg(t, 0.2, 1.0))

def s_harbor_fail(c, t, d, K):
    sky(c, t, "storm")
    k = seg(t, 0.8, d - 0.5)
    wy = lerp(560, 420, k)
    far_city(c, t, 420, "storm", spire_x=1100, beam=False, spire_scale=0.7)
    for i in range(5):
        x = 140 + i * 220
        c.set_source_rgb(0.12, 0.12, 0.16); c.rectangle(x, 470 - (60 if i != 2 else 60 * (1 - k)), 120, 200); c.fill()
    water(c, t, wy, "storm", seed=24)
    c.set_source_rgb(0.18, 0.13, 0.12); c.rectangle(700, wy - 120 + 60 * k, 180, 120); c.fill()
    text(c, "HARBOR CAFE", 790, wy - 80 + 60 * k, 16, (1, 0.8, 0.5), 1 - k * 0.8)
    post(c, t, 0.7, light_at=0.5, lx=500)
    text(c, "3 YEARS AGO", 640, 120, 30, WHITE, fade(t, 0.3, d, 0.4, 0.4), spacing=5)

def s_six_nights(c, t, d, K):
    cx, cy = 2100, 1500
    wl = 5.5 - 5 * clamp(1 - t / d)
    td_set(c, t, K, "day", wl, beam=False)
    text(c, f"NIGHT {1 + int(5 * clamp(t / d))}", cx, cy - 650, 150, WHITE, 0.9)

def s_dog_look(c, t, d, K):
    roof_hale_bg(c, t)
    dark(c, 0.3)
    hale(c, 520, ROOF_Y, YS * 0.95, P(lean=0.35, a1=(0.9, 0.5), a2=(0.2, 0.2)), 1, t)
    dog(c, 700, ROOF_Y, DS * 1.2, -1, t, "sit")

def s_spire_balcony(c, t, d, K):
    sky(c, t, "dawn")
    water(c, t, 640, "dawn", seed=25)
    spire(c, t, 640, 640, 1.6, "dawn", beam=False)
    a = seg(t, 0.4, 1.4)
    c.set_source_rgba(1, 1, 1, 0.08 * a); c.paint()
    dog(c, 690, 640 - 400 * 1.6 + 120, 30, 1, t, "sit", alpha=0.8 * a)
    fig(c, 660, 640 - 400 * 1.6 + 120, 60, STAND, 1, rim=(0.8, 0.8, 0.85), alpha=0.7 * a, eyes=None)
    tint(c, (0.4, 0.35, 0.45), 0.25)
    text(c, "YEARS AGO", 640, 680, 22, WHITE, a * 0.8, spacing=5)

def s_radio_ask(c, t, d, K):
    s_hale_talk(c, t, d, K, hero_pose=P(a1=(1.2, 1.0), a2=(1.1, 1.1)))
    radio(c, 880, ROOF_Y - YS * 0.48, 0.45, t, 0.0)

def s_light_off_mem(c, t, d, K):
    sky(c, t, "storm")
    far_city(c, t, 470, "storm", spire_x=None)
    off = t > K.vs(0) + 1.6 if len(K.v) else t > d / 2
    spire(c, t, 1100, 470, 0.9, "storm", beam=not off, beam_ang=PI * 0.79)
    water(c, t, 470, "storm", seed=21)
    raft_side(c, 470, 470, 1.4, t)
    if off: dark(c, 0.3)
    tint(c, (0.3, 0.25, 0.4), 0.2)

def s_night_on_roof(c, t, d, K):
    roof_hale_bg(c, t, 1.0, eyes=0.4)
    hero(c, 860, ROOF_Y, YS, breathe(SIT, t), -1, t)
    dog(c, 950, ROOF_Y, DS, -1, t, "sit", eyes=None)
    hale(c, 560, ROOF_Y, YS * 0.95, SIT, 1, t)

def s_cough(c, t, d, K):
    f = flick_at(t, [(K.vs(0) + 0.4, 1.2), (K.vs(1) + 0.2, 2.0) if len(K.v) > 1 else (d * 0.6, 1.0)])
    roof_hale_bg(c, t, f, eyes=1.0)
    hero(c, 860, ROOF_Y, YS, STAND if f < 0.9 else SIT, -1, t)
    dog(c, 950, ROOF_Y, DS, -1, t, "growl" if f < 0.9 else "sit")
    hale(c, 560, ROOF_Y, YS * 0.95, STAND if f < 0.9 else SIT, 1, t)
    if f < 0.9: dark(c, 0.35 * (1 - f))

def s_flicker_wide(c, t, d, K):
    f = flick_at(t, [(0.3, 1.0), (1.8, 0.6), (3.0, 1.5)])
    top, wy = hale_bld(c, t, "night", 4.5, flick=f, eyes=1.0)
    for i in range(6):
        u = clamp(t / d * 1.4 - i * 0.12) * (1 - f) * 2
        if u > 0: climber(c, 600 + i * 60, wy - u * 120, 40, walk(t * 4 + i, 0.3, 0.2), 1, t, a=clamp(u))
    if f < 0.9: dark(c, 0.3 * (1 - f))

def s_kick(c, t, d, K):
    kt = K.vs(0) + 0.8
    f = 1.0 if t > kt else flick_at(t, [(0, kt)])
    roof_hale_bg(c, t, f, eyes=1.0 if t < kt else 0.3)
    kick = seg(t, kt - 0.3, kt) * (1 - seg(t, kt + 0.2, kt + 0.6))
    hale(c, 1000, ROOF_Y, YS * 0.95, mix(STAND, P(lean=-0.1, l1=(1.3, 0.2), l2=(-0.1, 0.1), a1=(0.6, 0.2), a2=(-0.4, 0.2)), kick), 1, t)
    hero(c, 760, ROOF_Y, YS, STAND, 1, t)
    dog(c, 680, ROOF_Y, DS, 1, t, "sit")

def s_bell_far(c, t, d, K):
    st = pulses(t, [K.vs(0) + 1.0, K.vs(0) + 3.2], 1.5)
    clock_set(c, t, "night", st, hour=12.0, wl_y_=560)
    tint(c, PURPLE, 0.06)

def s_rise_hale(c, t, d, K):
    jt = K.vs(0) + 1.0
    wl = lerp(4.5, 5.5, eout((t - jt) / 0.55))
    top, wy = hale_bld(c, t, "night", wl, eyes=1.0)
    ripples(c, 780, wy + 3, t, jt, 3, 0.4, 3.0, 0.15, 300)

def s_hale_wide6(c, t, d, K):
    hale_bld(c, t, "night", 5.5, eyes=1.0)

def s_old_roof(c, t, d, K):
    g = wide_bld(c, t, "night", 5.5, eyes=1.0, eye_rows=2, eye_depth=(30, 8), fire=0.0, beam=False)
    for i in range(5): climber(c, 500 + i * 70, g["roof"], 40, STAND, 1 if i % 2 else -1, t, a=0.9)

def s_dawn_receipt_give(c, t, d, K):
    roof_hale_bg(c, t, 1.0, mood="dawn")
    j = hero(c, 760, ROOF_Y, YS, P(a1=(1.5, 0.3), a2=(0.2, 0.2)), -1, t)
    c.set_source_rgb(0.85, 0.83, 0.76); c.rectangle(j["hand1"][0] - 22, j["hand1"][1] - 30, 30, 44); c.fill()
    hale(c, 560, ROOF_Y, YS * 0.95, P(a1=(1.2, 0.6), a2=(0.2, 0.2)), 1, t)
    dog(c, 860, ROOF_Y, DS, -1, t, "sit")

def s_receipt_read(c, t, d, K):
    receipt(c, t, 0.0, 1.0)

def s_receipt_date(c, t, d, K):
    receipt(c, t, seg(t, K.vs(0) - 0.2, K.vs(0) + 0.6) if K.v else 1.0, 1.0)

def s_hale_shock(c, t, d, K):
    s_hale_close(c, t, d, K)

def s_you_close(c, t, d, K):
    roof_hale_bg(c, t, 1.0, mood="dawn")
    dark(c, 0.4)
    face_close(c, t, look=(-0.5, 0.2), light="gold", fear=0.25, blink_at=(2.0,))

def s_radar_looks(c, t, d, K):
    roof_hale_bg(c, t, 1.0, mood="dawn")
    dark(c, 0.45)
    dog_close(c, t, 760, 450, 1.0, "growl" if t > K.vs(1) + 0.5 and len(K.v) > 1 else "calm", -1)

def s_beam_back(c, t, d, K):
    top, wy = hale_bld(c, t, "dawn", 5.5, eyes=0.0)
    k = seg(t, 0.6, 2.6)
    lx, ly = spire(c, t, 1180, wy, 0.7, "dawn", beam=True, beam_ang=lerp(PI * 0.6, PI * 1.08, k))
    if k > 0.95: spotlight_cone(c, 780, top, 0.3)

def spotlight_cone(c, x, gy, a):
    g = cairo.LinearGradient(0, 0, 0, gy)
    g.add_color_stop_rgba(0, *GOLD, a); g.add_color_stop_rgba(1, *GOLD, a * 0.4)
    c.set_source(g); c.move_to(x + 330, 0); c.line_to(x + 380, 0); c.line_to(x + 160, gy); c.line_to(x - 160, gy); c.close_path(); c.fill()

def s_end(c, t, d, K):
    end_card(c, t, d, "WHERE WERE YOU FOR 3 YEARS?", "NEXT: EPISODE 3", "THE BRIDGE")

def s_flare_out_hud(c, t, d, K):
    raft_travel(c, t, life=0.0, off=600, eyes=1.0, paddle=False)

# ---- added beats ----
def s_swing(c, t, d, K):
    sky(c, t, "night"); wy = 470
    far_city(c, t, wy, "night", spire_x=None)
    water(c, t, wy, "night", refl=((300, FLARE, 0.6, 90),), seed=26)
    c.set_source_rgb(0.12, 0.11, 0.16); c.set_line_width(10)
    c.move_to(560, wy + 40); c.line_to(640, wy - 160); c.line_to(720, wy + 40); c.stroke()
    c.move_to(800, wy + 40); c.line_to(880, wy - 160); c.line_to(960, wy + 40); c.stroke()
    c.move_to(630, wy - 150); c.line_to(890, wy - 150); c.stroke()
    sw = math.sin(t * 1.3) * 0.35
    c.set_line_width(3)
    for i, px in enumerate((700, 820)):
        a_ = sw if i == 0 else 0.02 * math.sin(t)
        bx = px + math.sin(a_) * 120; by = wy - 150 + math.cos(a_) * 120
        c.move_to(px - 10, wy - 150); c.line_to(bx - 10, by); c.move_to(px + 10, wy - 150); c.line_to(bx + 10, by); c.stroke()
        c.rectangle(bx - 16, by - 3, 32, 6); c.fill()
    raft_side(c, 260, wy, 0.6, t); flare_fx(c, 200, wy - 20, 4, t, 2, 0.8)

def s_captain(c, t, d, K):
    raft_travel(c, t, life=0.85, off=t * 30 + 120, eyes=0.7)

def s_breaths(c, t, d, K):
    c.set_source_rgb(0.01, 0.01, 0.03); c.paint()
    face_close(c, t, look=(0.2, 0.1), light="moon", fear=0.4)
    for i in range(1, len(K.v)):
        if K.vs(i) <= t < K.vs(i) + 1.0:
            text(c, str(i), 640, 150, 60, WHITE, fade(t, K.vs(i), K.vs(i) + 1.0, 0.1, 0.4))

def s_paddle_up(c, t, d, K):
    sky(c, t, "night"); wy = 500
    far_city(c, t, wy, "night", spire_x=1100, beam=False, spire_scale=0.6)
    water(c, t, wy, "night", seed=19)
    eyes_rise(c, t, wy, [60, 160, 260, 760, 880, 1000, 1120], 30, 8, 1.0, s=12, seed=6, body=0.5)
    top = raft_side(c, 560, wy, 1.4, t)
    j = hero(c, 570, top, 170, P(lean=0.0, l1=(0.6, 1.2), l2=(-0.4, 0.8), a1=(2.7, 0.2), a2=(2.5, 0.3)), -1, t)
    c.set_source_rgb(0.35, 0.25, 0.18); c.set_line_width(8)
    c.move_to(j["hand1"][0] - 20, j["hand1"][1] + 30); c.line_to(j["hand1"][0] + 40, j["hand1"][1] - 120); c.stroke()
    dog(c, 450, top, 70, -1, t, "growl")

def s_no_name(c, t, d, K):
    wy, top = raft_travel(c, t, life=0.0, off=600, eyes=0.7, paddle=False)
    under_eyes(c, 1100, wy + 25, 14, t, 0.5 + 0.5 * math.sin(t * 3), 5, 0.6)

def s_beautiful(c, t, d, K):
    raft_travel(c, t, life=0.0, off=600 + t * 60, eyes=0.5, purple=1.0)
    tint(c, PURPLE, 0.06)

def s_fuel(c, t, d, K):
    roof_hale_bg(c, t)
    dark(c, 0.5)
    c.save(); c.translate(640, 420); c.scale(3.2, 3.2); generator(c, t, 0, 60, 1.0, 1.0); c.restore()
    c.set_source_rgb(0.9, 0.9, 0.85); c.arc(560, 400, 48, PI, 2 * PI); c.fill()
    text(c, "E", 525, 395, 18, RED, 1, shadow=False); text(c, "F", 595, 395, 18, (0.2, 0.6, 0.2), 1, shadow=False)
    a = PI + 0.35 + 0.05 * math.sin(t * 2)
    c.set_source_rgb(0.8, 0.1, 0.1); c.set_line_width(4); c.move_to(560, 400); c.line_to(560 + 40 * math.cos(a), 400 + 40 * math.sin(a)); c.stroke()

def s_gate_timer(c, t, d, K):
    blueprint(c, t, 1.0)
    a = seg(t, 0.6, 1.4)
    glow(c, 640, 420, 160, GOLD, 0.25 * a)
    c.set_source_rgba(1, 0.85, 0.4, a); c.set_line_width(5); c.arc(640, 420, 70, 0, 2 * PI); c.stroke()
    c.move_to(640, 420); c.line_to(640, 362); c.stroke(); c.move_to(640, 420); c.line_to(640, 372); c.stroke()
    text(c, "AUTO-OPEN  00:00", 640, 540, 26, (1, 0.85, 0.4), a, spacing=3, shadow=False)

def s_flares_give(c, t, d, K):
    roof_hale_bg(c, t)
    k = seg(t, 0.6, 1.8)
    j = hale(c, 600, ROOF_Y, YS * 0.95, mix(STAND, P(a1=(1.5, 0.3), a2=(0.2, 0.2)), k), 1, t)
    hero(c, 820, ROOF_Y, YS, mix(STAND, P(a1=(1.5, 0.3), a2=(0.2, 0.2)), k), -1, t)
    hx, hy = j["hand1"]
    for i in range(2):
        flare_stick(c, hx + 4 + i * 10, hy + 10, 1.4, 50, lit=False)
    dog(c, 940, ROOF_Y, DS, -1, t, "sit")

def s_day_city(c, t, d, K):
    td_set(c, t, K, "day", 5.5, beam=False)

def bridge(c, t, wy, mood="day"):
    col = mixc(MOODS[mood]["far"], (0, 0, 0), 0.4)
    c.set_source_rgb(*col)
    for tx in (380, 900):
        c.rectangle(tx - 26, wy - 330, 52, 340); c.fill()
        c.rectangle(tx - 40, wy - 340, 80, 18); c.fill()
    c.set_line_width(5)
    c.move_to(-60, wy - 60); c.curve_to(150, wy - 50, 300, wy - 200, 380, wy - 320)
    c.curve_to(560, wy - 120, 720, wy - 120, 900, wy - 320)
    c.curve_to(1000, wy - 200, 1160, wy - 60, W + 80, wy - 60); c.stroke()
    c.set_line_width(2)
    for i in range(30):
        x = 400 + i * 16
        yc = wy - 320 + 200 * math.sin((x - 380) / 520 * PI)
        c.move_to(x, yc); c.line_to(x, wy); c.stroke()

def s_bridge_far(c, t, d, K):
    sky(c, t, "day"); wy = 560
    far_city(c, t, wy, "day", spire_x=1150, beam=False, spire_scale=0.75)
    bridge(c, t, wy, "day")
    water(c, t, wy, "day", seed=27)

# ---------------- presets ----------------
def td_cam(z0, z1, c0, c1=None): return dict(z=(z0, z1), c0=c0, c1=c1 or c0, free=True)
AMB_RAFT = dict(water=0.8, wind=0.4)
AMB_HALE = dict(water=0.4, wind=0.4, room=0.3)
H5 = dict(water=5, flares=1)
H50 = dict(water=5, flares=0)

BEATS = [
    # ---- COLD OPEN ----
    B(s_c_flare_low, "Your last flare is almost gone.", fadein=0.8, hud=H5, mus="dread", amb=AMB_RAFT, flare_pulse="v+0.5",
      sfx=[(0.0, "hiss", dict(dur=4, g=0.3)), (0.2, "paddle", dict(g=0.3))], chapter="The last flare"),
    B(s_c_voice, [("MAN", "Hey! Over here! Help me!")], hud=None, lead=0.5, sfx=[(0.3, "eyes", dict(g=0.25))]),
    B(s_c_know, "You know that voice. Yesterday, you watched the water take him.", cam=dict(z=(1.0, 1.1))),
    B(s_c_growl, "Radar is growling.", min=3.0, sfx=[(0.2, "growl", dict(dur=2.6, g=0.5))]),
    B(s_c_who, "So who's calling you from the water?", min=4.2, sfx=[("ve+0.2", "eyes", dict(g=0.6)), ("ve+0.25", "braam", dict(g=0.35, dur=3))],
      cam=dict(z=(1.0, 1.5), c0=(800, 420), c1=(1030, 440))),
    B(s_title, None, dur=4.3, cam=None, mus="silence", vig=0.3, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=196))]),
    # ---- PADDLING ----
    B(s_dark_paddle, "The Spire's light is gone. All you have is one burning flare, and the dark.", hud=H5, mus="tension", amb=AMB_RAFT,
      fadein=0.5, sfx=[(0.3, "paddle", dict(g=0.3, seed=1)), (1.6, "paddle", dict(g=0.3, seed=2)), (2.9, "paddle", dict(g=0.3, seed=3)),
                       (4.2, "paddle", dict(g=0.3, seed=4)), (0.0, "hiss", dict(dur=7, g=0.25, seed=8))]),
    B(s_radio_dead, "You whisper to the radio. Hello? Hello? Nothing. Just static.", sfx=[(0.0, "static", dict(dur=6, g=0.1)), ("v2", "click", dict(g=0.3))]),
    B(s_swing, "You pass the roof of a school. The top of a swing set sticks out of the water. One swing is still moving.",
      sfx=[(0.3, "paddle", dict(g=0.25, seed=21)), (1.5, "knock", dict(g=0.08, seed=3)), (3.5, "knock", dict(g=0.08, seed=4))], cam=dict(z=(1.0, 1.2), c0=(760, 380))),
    B(s_captain, "Radar stands at the front of the raft like a tiny captain. He won't take his eyes off the water.",
      sfx=[(0.5, "paddle", dict(g=0.3, seed=22)), (1.8, "paddle", dict(g=0.3, seed=23)), (0.0, "hiss", dict(dur=6, g=0.2, seed=12))]),
    B(s_td_follow, "The eyes follow you. Always at the edge of the light. Never inside it.", cam=td_cam(1.3, 1.1, (1950, 1680), (2150, 1600)),
      sfx=[(0.5, "eyes", dict(g=0.3))]),
    B(s_fifteen, "A road flare burns for fifteen minutes. You've been paddling for twelve.", hud=dict(water=5, flares=1, clock="12:14 AM"),
      sfx=[(0.0, "hiss", dict(dur=6, g=0.25, seed=9)), (0.5, "paddle", dict(g=0.3, seed=5)), (1.9, "paddle", dict(g=0.3, seed=6)), ("v1", "tick", dict(g=0.3))]),
    B(s_aim, "You aim for the tallest dark shape you can see. Anything high is safer than this.",
      sfx=[(0.0, "hiss", dict(dur=7, g=0.2, seed=10)), (0.6, "paddle", dict(g=0.3, seed=7)), (2.0, "paddle", dict(g=0.3, seed=8))]),
    # ---- THE DARK ----
    B(s_aim, "You don't know where you're going. You only know where you can't stay.", cam=dict(z=(1.1, 1.2), c0=(560, 420)),
      sfx=[(0.0, "hiss", dict(dur=6, g=0.2, seed=13)), (0.8, "paddle", dict(g=0.3, seed=24))]),
    B(s_sputter, "Then the flare sputters... and dies.", hud=dict(water=5, flares=0, clock="12:17 AM"), mus="silence",
      sfx=[(0.0, "hiss", dict(dur=3, g=0.3, seed=11)), ("ve+0.3", "click", dict(g=0.2))], chapter="The dark"),
    B(s_all_at_once, "The dark comes all at once. And so do they.", mus="dread", cam=td_cam(1.6, 1.2, (2300, 1550)),
      sfx=[(0.3, "eyes", dict(g=0.6)), (0.4, "riser", dict(dur=2.5, g=0.3))]),
    B(s_still, "You stop paddling. You don't move. Any sound could be the wrong one.", hud=None, cam=dict(z=(1.0, 1.15), c0=(560, 420)),
      sfx=[(0.5, "heart", dict(dur=6, bpm=80, g=0.45))]),
    B(s_breaths, ["You count your breaths.", "One.", "Two.", "Three."], min=5.0, cam=dict(z=(1.0, 1.1))),
    B(s_bump, ["Something bumps the raft.", "Then something else."], sfx=[("v0+0.3", "woodthud", dict(g=0.5)), ("v1+0.2", "woodthud", dict(g=0.6))],
      shake=[("v0+0.3", 5, 0.4), ("v1+0.2", 6, 0.4)]),
    B(s_growl_raft, "Radar presses against your leg, growling so low you can feel it.", sfx=[(0.2, "growl", dict(dur=5, g=0.45, f0=75))]),
    # ---- THE VOICE ----
    B(s_paddle_up, "You grab the paddle and hold it up like a weapon. It is not a weapon.", sfx=[(0.4, "whoosh", dict(g=0.25, dur=0.5))]),
    B(s_man_far, [("MAN", "Hey! Hey, over here!")], lead=0.6, chapter="The voice", sfx=[(0.0, "bubbles", dict(dur=1.5, g=0.15))],
      cam=dict(z=(1.0, 1.25), c0=(700, 420), c1=(900, 430))),
    B(s_man_far, "You know that voice. It's the man from across the street. The one the water took.", cam=dict(z=(1.25, 1.35), c0=(900, 430))),
    B(s_man_close, [("MAN", "Please! I'm right here! Help me!")], lead=0.4, cam=dict(z=(1.0, 1.15))),
    B(s_man_close, "He's standing in the water up to his chest. Waving at you.", cam=dict(z=(1.15, 1.25))),
    B(s_six_deep, ["But the water here is six floors deep.", "Nobody stands in water that deep."], mus="dread",
      sfx=[("v0+0.3", "sting", dict(g=0.25, chord=[110, 116.5, 164.8], dur=3))]),
    B(s_growl_raft, "Radar growls. And doesn't stop.", sfx=[(0.1, "growl", dict(dur=3.5, g=0.5))], min=3.0),
    B(s_why, [("MAN", "Why won't you help me?")], lead=0.4, min=4.0, cam=dict(z=(1.0, 1.4), c0=(640, 360), c1=(640, 300)),
      sfx=[("ve+0.1", "eyes", dict(g=0.65)), ("ve+0.15", "impact", dict(g=0.5, size=0.8))]),
    B(s_rule5, "Rule five. They use voices.", plate=("RULE 5", "THEY USE VOICES"), cam=None, sfx=[(0.05, "impact", dict(g=0.45, size=0.6))]),
    B(s_sinks, ["The shape sinks without a ripple.", "And the voice keeps calling. From somewhere else now."],
      sfx=[("v1+1.2", "static", dict(dur=0.1, g=0.0))]),
    B(s_man_far, [("MAN", "Over here... over here...")], lead=0.4, min=3.5, sfx=[(0.0, "bubbles", dict(dur=1.0, g=0.1))], cam=dict(z=(1.0, 1.0))),
    # ---- PURPLE LIGHT ----
    B(s_no_name, "And you notice something. The voice never says your name. It doesn't know it. It only knows his.",
      sfx=[(0.6, "bubbles", dict(dur=1.2, g=0.12))]),
    B(s_purple_seen, "Then you see it. A glow on a rooftop, two blocks away. Not orange. Purple.", mus="mystery", chapter="The purple light",
      cam=dict(z=(1.0, 1.3), c0=(640, 380), c1=(1000, 320)), sfx=[(0.6, "sting", dict(g=0.18, chord=[196, 246.9, 293.7, 392], dur=4))]),
    B(s_hale_far, "A tall building. Twelve floors. And on top, something glowing like a lantern.", cam=dict(z=(1.0, 1.15), c0=(760, 300))),
    B(s_beautiful, "You have never seen anything so beautiful in your life.", min=4.0, cam=dict(z=(1.0, 1.15), c0=(900, 360))),
    B(s_paddle_hard, "You paddle like your arms are on fire.", mus="panic",
      sfx=[(0.2, "paddle", dict(g=0.4, seed=11)), (0.9, "paddle", dict(g=0.4, seed=12)), (1.6, "paddle", dict(g=0.4, seed=13)),
           (2.3, "paddle", dict(g=0.4, seed=14)), (3.0, "paddle", dict(g=0.4, seed=15))]),
    B(s_td_chase, "Behind you, the eyes are coming. Fast.", cam=td_cam(0.9, 1.0, (2400, 1400), (2600, 1300)),
      sfx=[(0.2, "eyes", dict(g=0.4)), (0.0, "bubbles", dict(dur=3, g=0.2, rate=20))]),
    B(s_purple_water, "The purple light spills over the roof and onto the water. And the eyes won't go near it.",
      cam=dict(z=(1.0, 1.2), c0=(640, 520), c1=(700, 560)), mus="hope"),
    B(s_purple_water, "They stop right at the edge of the purple. Like it's a wall they can't see.", cam=dict(z=(1.2, 1.35), c0=(700, 560)),
      sfx=[(0.4, "eyes", dict(g=0.25))]),
    B(s_ladder, "A rope ladder drops down the wall, right in front of you.", sfx=[(0.4, "whoosh", dict(g=0.35, dur=1.0)), (1.6, "knock", dict(g=0.3))]),
    B(s_ladder, [("HALE", "Climb! The dog first, if he'll go!")], lead=0.3, cam=dict(z=(1.2, 1.4), c0=(700, 300))),
    B(s_climb, "You climb with Radar under one arm. Every rung, you can feel the water watching.",
      sfx=[(0.5, "steps", dict(dur=4, rate=2, kind="metal", g=0.25))], cam=dict(z=(1.3, 1.3), c0=(692, 560), c1=(692, 230))),
    # ---- MR. HALE ----
    B(s_meet, "At the top, an old man with a cane pulls you over the edge.", amb=AMB_HALE, mus="tender", chapter="Mr. Hale",
      sfx=[(0.6, "thump", dict(g=0.4, f=70))]),
    B(s_meet, "He smells like engine oil and tomatoes. He's the best thing you've ever seen.", cam=dict(z=(1.1, 1.2), c0=(700, 430))),
    B(s_hale_talk, [("HALE", "Grow lights. For my tomatoes.")], lead=0.4),
    B(s_hale_talk, [("HALE", "Turns out the things in the water hate them even more than I do.")], lead=0.3),
    B(s_meet, "His name is Hale. He's been alone on this roof for six nights.", cam=dict(z=(1.0, 1.15), c0=(640, 420))),
    B(s_hale_close, [("HALE", "I used to build the Harbor Gate. The big floodwall at the harbor.")], lead=0.4),
    B(s_blueprint, [("HALE", "Thirty years of my life. It was supposed to hold back the sea.")], lead=0.4, cam=dict(z=(1.0, 1.1))),
    B(s_harbor_fail, [("HALE", "It failed three years ago. The harbor went under in one night.")], lead=0.4, mus="dread",
      sfx=[(0.5, "thunder", dict(g=0.4)), (1.2, "surge", dict(dur=3, g=0.5))]),
    B(s_six_nights, [("HALE", "Just the harbor. The rest of the city held... until six nights ago.")], lead=0.4, cam=td_cam(0.38, 0.38, (2100, 1500))),
    B(s_dog_look, "Then he looks at Radar for a long time.", mus="mystery", sfx=[(0.6, "whimper", dict(g=0.15))]),
    B(s_dog_look, [("HALE", "I've seen this dog before. On the Spire's top balcony. Years ago.")], lead=0.3, cam=dict(z=(1.1, 1.2), c0=(620, 460))),
    B(s_spire_balcony, "Someone up there once had a scruffy little dog.", sfx=[(0.3, "sting", dict(g=0.15, chord=[261.6, 329.6, 392], dur=3))]),
    B(s_radio_ask, "You ask him about the voice on the radio.", sfx=[(0.3, "click", dict(g=0.2))]),
    B(s_hale_talk, [("HALE", "Everybody hears the radio. Not everybody gets there.")], lead=0.3, mus="dread"),
    B(s_hale_close, [("HALE", "When the Spire sees something it doesn't like... it turns off the light.")], lead=0.3),
    B(s_light_off_mem, "Like it did for you.", min=3.6, sfx=[("v+0.9", "click", dict(g=0.3)), ("v+0.9", "impact", dict(g=0.35, size=0.6))]),
    # ---- THE GENERATOR ----
    B(s_hale_close, [("HALE", "They don't hate light, you know. They hate being seen.")], lead=0.4, mus="mystery"),
    B(s_gate_timer, [("HALE", "And here's the part that keeps me up. The Harbor Gate opened on a timer. Every night. At midnight.")], lead=0.4,
      sfx=[(0.8, "tick", dict(g=0.3)), (1.8, "tick", dict(g=0.3)), (2.8, "tick", dict(g=0.3))]),
    B(s_hale_close, [("HALE", "The gate is gone. But somebody... is still keeping time.")], lead=0.3, sfx=[("ve+0.2", "bell", dict(g=0.2, f=196))]),
    B(s_night_on_roof, "You sit with Hale under the purple lights. For the first time in two days, you feel almost safe.", mus="tender",
      chapter="The generator"),
    B(s_night_on_roof, "Radar falls asleep with his head on your boot.", cam=dict(z=(1.1, 1.3), c0=(900, 470))),
    B(s_cough, ["Then the generator coughs.", "The lights stutter."], mus="tension",
      sfx=[("v0+0.3", "thump", dict(g=0.4, f=50)), ("v0+0.5", "static", dict(dur=1.0, g=0.15)), ("v1+0.2", "static", dict(dur=1.8, g=0.2))]),
    B(s_flicker_wide, "Every time the light blinks out, the eyes move closer. And something starts climbing the wall.",
      sfx=[(0.3, "eyes", dict(g=0.45)), (1.5, "static", dict(dur=1.0, g=0.15)), (3.0, "static", dict(dur=1.5, g=0.15))]),
    B(s_cough, [("HALE", "Not now. Not now, you old bucket!")], lead=0.3, sfx=[(0.5, "static", dict(dur=1.4, g=0.2)), (0.6, "growl", dict(dur=2, g=0.3))]),
    B(s_kick, "Hale walks over and kicks the generator. Hard.", sfx=[("v+0.8", "bang", dict(g=0.6)), ("v+1.0", "thump", dict(g=0.3, f=45))],
      shake=[("v+0.8", 4, 0.3)]),
    B(s_kick, "It roars back to life. The climbing shapes fall back into the water.", mus="hope",
      sfx=[(0.2, "splash", dict(size=0.5, g=0.3, pan=-0.5)), (0.8, "splash", dict(size=0.4, g=0.25, pan=0.4))]),
    B(s_kick, [("HALE", "Old trick. Kick it where it hurts.")], lead=0.3, mus="tender"),
    # ---- MIDNIGHT 3 ----
    B(s_fuel, [("HALE", "Fuel for two more nights. Maybe three if we're lucky. We're never lucky.")], lead=0.4, mus="tension"),
    B(s_bell_far, "Far away, the clock tower starts to ring.", mus="dread", amb=AMB_HALE, chapter="Midnight",
      sfx=[("v+1.0", "bell", dict(g=0.35)), ("v+3.2", "bell", dict(g=0.4))], min=5.0),
    B(s_rise_hale, "On the twelfth ring, the water climbs another floor. Floor six.", hud=dict(water=6, flares=0),
      sfx=[("v+0", "surge", dict(dur=1.5, g=0.75)), ("v+1.02", "impact", dict(g=0.5))], shake=[("v+1.0", 6, 0.6)]),
    B(s_hale_wide6, [("HALE", "Six floors. Tomorrow, seven. My roof isn't as tall as it used to be.")], lead=0.4, cam=dict(z=(1.0, 1.15), c0=(780, 300))),
    B(s_old_roof, "Somewhere behind you, your old roof is barely above the water. They're standing on it, waiting.",
      sfx=[(0.5, "eyes", dict(g=0.35))], cam=dict(z=(1.0, 1.4), c0=(640, 380), c1=(640, 360))),
    B(s_hale_talk, "Hale doesn't sleep. He just watches the water and the dark Spire.", hud=None, mus="night"),
    # ---- THE RECEIPT ----
    B(s_day_city, "When the sun comes up, the eyes sink out of sight. In daylight, the city looks almost peaceful.", amb=dict(water=0.5, wind=0.6),
      mus="hope", cam=td_cam(0.6, 0.7, (2500, 1300), (2700, 1250))),
    B(s_flares_give, [("HALE", "Take these. My last two flares. You'll need them more than my tomatoes do.")], lead=0.4, hud=dict(water=6, flares=2),
      flare_pulse="ve+0.2", mus="tender"),
    B(s_bridge_far, [("HALE", "If you want the Spire, you'll have to cross the Harbor Bridge. Its towers are still above water. For now.")], lead=0.4,
      cam=dict(z=(1.0, 1.15), c0=(640, 360), c1=(640, 330)), hud=None),
    B(s_dawn_receipt_give, "Before you go, you show him the receipt from your pocket.", mus="mystery", chapter="The receipt",
      amb=dict(water=0.4, wind=0.5), sfx=[(0.8, "knock", dict(g=0.12))]),
    B(s_receipt_read, [("HALE", "Harbor Cafe. Table six. Eleven fifty-eight.")], lead=0.4, cam=dict(z=(1.0, 1.1), c0=(640, 380))),
    B(s_hale_close, [("HALE", "Where did you get this?")], lead=0.3),
    B(s_you_close, "It was in your pocket when you woke up on the roof.", cam=dict(z=(1.0, 1.08))),
    B(s_hale_close, [("HALE", "The Harbor Cafe was the first building to go under. The night the gate failed.")], lead=0.3, mus="dread"),
    B(s_receipt_date, [("HALE", "At midnight. Three years ago.")], lead=0.4, sfx=[("v+0.2", "sting", dict(g=0.3, chord=[110, 130.8, 155.6], dur=3.5))],
      cam=dict(z=(1.0, 1.3), c0=(640, 400), c1=(640, 560))),
    B(s_receipt_date, "Your receipt was printed two minutes before the harbor drowned.", cam=dict(z=(1.3, 1.3), c0=(640, 560))),
    B(s_hale_close, [("HALE", "So where have you been... for three years?")], lead=0.4, sfx=[("ve+0.3", "heart", dict(dur=4, bpm=70, g=0.45))]),
    B(s_you_close, "You don't have an answer.", min=3.6, mus="silence"),
    B(s_radar_looks, ["And Radar is looking at you.", "The same way he looks at the water."], mus="dread",
      sfx=[("v1+0.5", "growl", dict(dur=2.6, g=0.4, f0=80))]),
    B(s_beam_back, "Across the city, the Spire's light switches back on. And it turns... toward Hale's roof.",
      sfx=[(0.5, "click", dict(g=0.4)), (0.6, "riser", dict(dur=2.6, g=0.3)), ("ve+0.3", "impact", dict(g=0.5))], fadeout=0.8,
      cam=dict(z=(1.0, 1.1), c0=(800, 360))),
    B(s_end, "Episode three. The Bridge.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=196))], fadeout=1.0, cap=False),
]

# ---------------- thumbnails ----------------
def thumb1(c):
    t = 1.0
    sky(c, t, "night", moon_xy=(1050, 110))
    wy = 470
    far_city(c, t, wy, "night", spire_x=None)
    water(c, t, wy, "night", refl=((1050, (0.8, 0.8, 1), 0.4, 70),), seed=22)
    water_man(c, 860, wy, 300, t, red=1.0, wave=1.0)
    raft_side(c, 300, wy, 0.9, t)
    hero(c, 300, wy - 20, 120, KNEEL, 1, t)
    dog(c, 360, wy - 20, 50, 1, t, "growl")
    vignette(c, 0.6)
    text(c, "HE'S NOT", 300, 140, 80, WHITE, 1.0)
    text(c, "HIM", 300, 230, 80, RED, 1.0)

def thumb2(c):
    t = 1.0
    hale_bld(c, t, "night", 4.5, eyes=1.0, raft_x=380)
    vignette(c, 0.55)
    text(c, "THEY HATE", 280, 130, 70, WHITE, 1.0)
    text(c, "PURPLE", 280, 215, 70, PURPLE, 1.0)

def thumb3(c):
    receipt(c, 1.0, 1.0, 1.0)
    vignette(c, 0.5)
    text(c, "3 YEARS", 220, 300, 70, WHITE, 1.0)
    text(c, "AGO?", 220, 390, 70, RED, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Episode 2 — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. Something In The Water Is Copying Voices (41 chars)  ← recommended
2. Don't Swim After Dark | The Waterline Ep. 2
3. He Was Waving From Six Floors Deep

Playlist: **The Waterline | Episode 2**

## Description
Your last flare is dying, the Spire's light just went out, and somewhere in the dark water a man you watched drown is calling for help.

Rule five: they use voices.

Then a purple glow on a rooftop. An old man named Hale, a greenhouse full of grow lights, a generator that won't stay on, and a receipt in your pocket that should not exist.

Where were you for three years? Tell us in the comments.

Chapters
{ch}

Previously: Episode 1, The Water Rises One Floor Every Night. Next: Episode 3, The Bridge.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, flood survival, survival story animated, voices in the water, stick figure animation, dark survival story, animated horror story, the waterline, rooftop survival, plot twist animation, stickman series

## Pinned comment
Rule five: they use voices. Radar knew before you did. Hale says he has seen Radar on the Spire's balcony, and your receipt is from the night the harbor drowned. Theories?

## Thumbnails (in this folder)
- thumb1: the neighbour chest-deep in black water with red eyes, raft with you and Radar. Text "HE'S NOT / HIM". Recommended main.
- thumb2: Hale's tower with the purple greenhouse, eyes avoiding the purple light. Text "THEY HATE / PURPLE".
- thumb3: the receipt with the date. Text "3 YEARS / AGO?".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames (left: Episode 3 / playlist, right: Episode 1 or Subscribe).
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
