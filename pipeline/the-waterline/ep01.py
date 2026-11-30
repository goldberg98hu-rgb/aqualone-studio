# THE WATERLINE - Episode 1: "One Floor A Night"
from common import *
from core import B

EP = dict(num=1, file="WL01_One_Floor_A_Night", title="The Water Rises One Floor Every Night",
          card="ONE FLOOR A NIGHT")

YS = 170        # hero size in roof shots
DS = 80         # dog size in roof shots

# ---------------- shots ----------------
def s_clock_open(c, t, d, K):
    st = pulses(t, [0.25, 2.7, 5.1], 1.6)
    clock_set(c, t, "night", st, hour=12.0)

def s_jump(c, t, d, K):
    jt = K.vs(0) + 1.7
    wl = lerp(2.5, 3.5, eout((t - jt) / 0.55))
    wide_bld(c, t, "night", wl, eyes=0.35 + 0.5 * seg(t, jt, jt + 1), eye_depth=(50, 18), beam=True)
    ripples(c, 640, wl_y(760, 64, wl) + 3, t, jt, 3, 0.4, 3.0, 0.15, 260)

def s_six(c, t, d, K):
    g = wide_bld(c, t, "night", 3.5, eyes=0.7, eye_depth=(40, 16), fire=1.0)
    hero(c, 600, g["roof"], 58, breathe(STAND, t), 1, t)
    dog(c, 650, g["roof"], 26, 1, t, "sit")

def s_hand3(c, t, d, K):
    roof_bg(c, t, "night", fire=1.0, eyes=0.0, show_radio=False)
    dark(c, 0.55)
    hand_close(c, t, 3, False, x=700, y=520 + 6 * math.sin(t * 1.5))

def s_dog_open(c, t, d, K):
    roof_bg(c, t, "night", fire=1.0, show_radio=False)
    dark(c, 0.5)
    dog_close(c, t, 560 + 10 * math.sin(t), 450, 1.0, "calm", 1)

def s_two_nights(c, t, d, K):
    g = wide_bld(c, t, "night", 3.5, eyes=0.8, eye_rows=2, eye_depth=(40, 14), fire=1.0)
    hero(c, 600, g["roof"], 58, STAND, 1, t)
    dog(c, 650, g["roof"], 26, 1, t, "sit")
    # dashed lines marking the 2 floors left
    c.set_source_rgba(*RED, 0.8); c.set_line_width(2); c.set_dash([10, 8])
    for f in (4.5, 5.5):
        y = wl_y(760, 64, f); c.move_to(400, y); c.line_to(880, y); c.stroke()
    c.set_dash([])
    a = seg(t, K.vs(2), K.vs(2) + 0.6)
    text(c, "2 NIGHTS", 980, wl_y(760, 64, 5.0) + 10, 26, RED, a)

def s_ring_td(c, t, d, K):
    cx, cy = you_roof_td()
    ek = seg(t, K.vs(1) - 1.0, K.vs(1) + 0.2)
    td_set(c, t, K, "night", 3.5, lights=[(cx + 70, cy - 20, 230, ORANGE, 0.5)], eyes=ring_eyes(cx, cy, 250, 22, 3, 50), eye_k=ek)
    td(c, cx, cy + 10, 9, -0.3, 0, rim=GOLD, pack=True)
    td_dog(c, cx + 26, cy + 26, 6, 0.4, t)

def s_title(c, t, d, K):
    title_card(c, t, d, ep="EPISODE 1", name=EP["card"])

def s_wake(c, t, d, K):
    roof_bg(c, t, "dawn", show_radio=True, drum_x=None if False else 820, fire=0)
    k = seg(t, K.vs(1) - 0.4, K.vs(1) + 1.6)
    rot = lerp(-PI / 2 * 0.97, 0, k)
    pose = mix(P(lean=0, l1=(0.1, 0.1), l2=(-0.1, 0.1), a1=(0.4, 0.5), a2=(0.2, 0.4)), SIT, k)
    hero(c, 640 - 40 * (1 - k), ROOF_Y - 6 * (1 - k), YS, pose, 1, t, rot=rot, eyes="white" if t > 1.4 else None)

def s_city_pan(c, t, d, K):
    sky(c, t, "dawn")
    far_city(c, t, 400, "dawn", off=-60 + 120 * ease(t / d), spire_x=900, beam=False, spire_scale=0.7)
    water(c, t, 400, "dawn", refl=((220, (1, 0.8, 0.6), 0.4, 200),), seed=2)
    for i, x in enumerate((120, 420, 760, 1010)):
        bw = 150 + 40 * (i % 2)
        c.set_source_rgb(*mixc(MOODS["dawn"]["bld"], (0, 0, 0), 0.1)); c.rectangle(x, 470 + (i % 3) * 30, bw, 40); c.fill()
    c.set_source_rgb(0.05, 0.04, 0.08); c.rectangle(-200, 640, W + 400, 200); c.fill()
    hero(c, 260, 640, 150, breathe(STAND, t), 1, t)

def s_streets_td(c, t, d, K):
    td_set(c, t, K, "day", 2.5, beam=False)

def s_numbers(c, t, d, K):
    gy = lerp(1625, 935, ease(t / d))
    ledge_set(c, t, "day", 2.42, gy=gy)

def s_three(c, t, d, K):
    wy, sill = ledge_set(c, t, "day", 2.42 + 0.02 * math.sin(t), gy=935)
    ripples(c, 120, wy + 2, t, 0.3, 3, 0.5, 2.5, 0.3, 120)

def s_spire_look(c, t, d, K):
    roof_bg(c, t, "day", show_radio=True, fire=0)
    hero(c, 520, ROOF_Y, YS, mix(STAND, P(lean=-0.05, a1=(1.5, 0.6), a2=(0.1, 0.2)), seg(t, 1.5, 2.5)), 1, t)

def s_spire_big(c, t, d, K):
    sky(c, t, "day")
    far_city(c, t, 560, "day", spire_x=None)
    spire(c, t, 640, 560, 1.15, "day", beam=False)
    water(c, t, 560, "day", seed=7)

def s_radio_close(c, t, d, K, talk_from=None):
    roof_bg(c, t, "day", show_radio=False)
    dark(c, 0.55)
    talk = 0.0
    for a, e in zip(K.v, K.ve):
        if talk_from is not None and a >= talk_from - 0.01 and a <= t <= e: talk = 1.0
    radio(c, 640, 560, 4.0, t, talk)

def s_radio_talk(c, t, d, K):
    roof_bg(c, t, "day", show_radio=False)
    dark(c, 0.55)
    radio(c, 640, 560, 4.0, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.0)

def s_repeats(c, t, d, K):
    roof_bg(c, t, "day", radio_talk=0.6, show_radio=True)
    hero(c, 430, ROOF_Y, YS, SIT, 1, t)

def s_still_water(c, t, d, K):
    g = wide_bld(c, t, "day", 2.5, neighbors=True, beam=False)
    hero(c, 820, g["roof"], 58, LOOKDOWN, 1, t)

def s_bottle(c, t, d, K):
    sky(c, t, "day")
    building(c, -100, 600, 2000, 30, 70, "day", seed=9)
    wy = 430
    water(c, t, wy, "day", seed=4, calm=0.3)
    ht = K.vs(1) - 0.2
    if t < ht:
        y = lerp(-60, wy, ein((t - ht + 0.9) / 0.9)); a = 1.0
    else:
        y = wy + 6 + (t - ht) * 180; a = clamp(1 - (t - ht) / 1.4)
    c.save(); c.translate(760, y); c.rotate(0.4 + t * 0.6)
    c.set_source_rgba(0.35, 0.55, 0.45, 0.85 * a); c.rectangle(-9, -32, 18, 40); c.fill(); c.rectangle(-4, -44, 8, 14); c.fill()
    c.restore()
    ripples(c, 760, wy + 2, t, ht, 3, 0.6, 2.4, 0.3, 160)

MAN_RIM = (0.8, 0.78, 0.9)
def s_man_waves(c, t, d, K):
    wy, ry = across_set(c, t, "day", 2.5)
    hero(c, 260, ry, 95, mix(STAND, WAVE, seg(t, K.vs(1), K.vs(1) + 0.5)), 1, t)
    w = WAVE if int(t * 3) % 2 else P(a1=(2.4, 0.9), a2=(-0.1, 0.2))
    fig(c, 1030, ry, 95, w, -1, rim=MAN_RIM, rimw=0.7, cap=True)

def s_man_swim_says(c, t, d, K):
    wy, ry = across_set(c, t, "day", 2.5)
    hero(c, 260, ry, 95, STAND, 1, t)
    fig(c, 1030 - 60 * seg(t, 1, 2.5), ry, 95, mix(STAND, P(lean=0.1, a1=(1.2, 0.4), a2=(0.9, 0.5)), seg(t, 0.5, 1.2)), -1, rim=MAN_RIM, rimw=0.7, cap=True)

def s_shout(c, t, d, K):
    wy, ry = across_set(c, t, "day", 2.5)
    hero(c, 260, ry, 95, mix(STAND, REACH, seg(t, 0.2, 0.6)), 1, t)
    dv = seg(t, 1.0, 1.9)
    x = lerp(960, 900, dv); y = lerp(ry, wy + 10, ein(dv))
    if dv < 1:
        fig(c, x, y, 95, mix(STAND, P(lean=1.2, a1=(3.0, 0), a2=(2.9, 0)), dv), -1, rim=MAN_RIM, rimw=0.7, cap=True, rot=-dv * 1.2)
    else:
        fig(c, 880 - (t - 1.9) * 40, wy + 22, 95, SWIM, -1, rim=MAN_RIM, rimw=0.7, cap=True, rot=-PI / 2 * 0.9)
    if 1.85 < t < 2.6: ripples(c, 895, wy + 3, t, 1.85, 2, 0.6, 2.5, 0.3, 90)

def swim_x(t, d): return lerp(820, 620, ease(t / d))
def s_halfway(c, t, d, K):
    wy, ry = across_set(c, t, "day", 2.5, eyes=0.25 * seg(t, d * 0.6, d))
    hero(c, 260, ry, 95, REACH, 1, t)
    x = swim_x(t, d)
    ph = math.sin(t * 6)
    fig(c, x, wy + 20, 95, mix(SWIM, P(lean=1.35, l1=(0.3, 0.1), l2=(-0.3, 0.1), a1=(1.2, 0.3), a2=(2.8, 0.1)), (ph + 1) / 2), -1,
        rim=MAN_RIM, rimw=0.7, cap=True, rot=-PI / 2 * 0.9)

def s_stops(c, t, d, K):
    wy, ry = across_set(c, t, "day", 2.5, eyes=seg(t, 0.4, 1.6), ex=(600, 680))
    x = 620
    fig(c, x, wy + 20, 95, SWIM, -1, rim=MAN_RIM, rimw=0.7, cap=True, rot=-PI / 2 * 0.9)

def s_closes(c, t, d, K):
    wy, ry = across_set(c, t, "day", 2.5, eyes=clamp(1 - seg(t, 2.5, 4.0)), ex=(600, 680))
    k = seg(t, 0.4, 2.2)
    col = mixc(INK, (0.4, 0.42, 0.48), k)
    c.save(); c.rectangle(-500, -500, W + 1000, wy - (-500)); c.clip()
    fig(c, 620, wy + 20 + 40 * k, 95, SWIM, -1, rim=MAN_RIM, rimw=0.7, cap=True, rot=-PI / 2 * 0.9, alpha=1 - k, fill=col)
    c.restore()
    c.set_source_rgba(*mixc(MOODS["day"]["water"][0], (0, 0, 0), 0.2), 0.6 * k); c.rectangle(500, wy, 260, 60); c.fill()
    ripples(c, 620, wy + 2, t, 1.2, 3, 0.5, 2.6, 0.25, 140)

def s_rule1(c, t, d, K):
    roof_bg(c, t, "day", show_radio=False)
    dark(c, 0.6)
    face_close(c, t, look=(-0.6, 0.3), light="moon", fear=0.4, blink_at=(1.2,))

def s_bark_turn(c, t, d, K):
    roof_bg(c, t, "day", show_radio=True)
    turn = t > K.vs(0) + 0.8
    hero(c, 640, ROOF_Y, YS, mix(SIT, STAND, seg(t, 0.6, 1.4)), -1 if not turn else 1, t, look=0.5)

def s_dog_ledge(c, t, d, K):
    wy, sill = ledge_set(c, t, "day", 2.42, gy=935)
    sh = 2 * math.sin(t * 40) * (0.5 + 0.5 * math.sin(t * 2))
    dog(c, 840 + sh, sill(4), 120, -1, t, "stand")
    glow(c, 840, sill(4) - 60, 120, (1, 1, 1), 0.06)

STAIRS = None
def stair_path(u, ly):
    pts = [(300, ly(6)), (980, ly(5)), (330, ly(5)), (980, ly(4)), (760, ly(4))]
    segs = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    L = sum(segs) * clamp(u); acc = 0
    for i, sl in enumerate(segs):
        if acc + sl >= L:
            k = (L - acc) / sl
            return lerp(pts[i][0], pts[i + 1][0], k), lerp(pts[i][1], pts[i + 1][1], k), (1 if pts[i + 1][0] > pts[i][0] else -1)
        acc += sl
    return pts[-1][0], pts[-1][1], 1

def s_down(c, t, d, K):
    ly, wy = stair_set(c, t, 2.5, eyes=0.0, door_light=0.9)
    x, y, f = stair_path(t / d, ly)
    hero(c, x, y, 150, walk(t * 7, 0.4), f, t)

def s_watching(c, t, d, K):
    ly, wy = stair_set(c, t, 2.5, eyes=0.35, door_light=0.5)
    hero(c, 760, ly(4), 150, LOOKDOWN, 1, t)

def s_window(c, t, d, K):
    wy, sill = ledge_set(c, t, "day", 2.42, gy=935)
    y = sill(4)
    k = seg(t, K.vs(0) + 0.5, K.vs(0) + 1.6)
    c.save(); c.rectangle(760, y - 230 * 0.6 - 10, 160, 230 * 0.6 + 10); c.clip()
    c.set_source_rgb(0.03, 0.03, 0.05); c.paint()
    j = hero(c, 840, y + 70, 160, mix(STAND, P(lean=0.3, a1=(1.7, 0.2), a2=(1.5, 0.3)), seg(t, 0.3, 1.0)), 1, t)
    c.restore()
    if k < 1:
        dog(c, lerp(880, 850, k), y - 60 * k, 120, -1, t, "stand" if k < 0.1 else "carried")
    else:
        pass

def s_tag(c, t, d, K):
    c.set_source_rgb(0.03, 0.03, 0.05); c.paint()
    glow(c, 900, 200, 600, (0.6, 0.6, 0.8), 0.12)
    sh = 4 * math.sin(t * 38) * (1 - seg(t, 2, 5))
    dog_close(c, t, 540 + sh, 440, 1.0, "calm", 1)
    tx, ty = 690, 610
    c.set_source_rgb(0.5, 0.15, 0.15); c.set_line_width(14); c.move_to(470, 560); c.curve_to(560, 640, 660, 630, 720, 560); c.stroke()
    a = seg(t, K.vs(2) - 0.4, K.vs(2) + 0.2)
    glow(c, tx, ty, 80, GOLD, 0.5 * a)
    c.set_source_rgb(*GOLD); c.arc(tx, ty, 38, 0, 2 * PI); c.fill()
    text(c, "RADAR", tx, ty + 7, 18, (0.25, 0.18, 0.05), a, shadow=False)

def s_growl_stairs(c, t, d, K):
    ly, wy = stair_set(c, t, 2.5, eyes=0.35, door_light=0.5)
    hero(c, 760, ly(4), 150, CARRY, 1, t)
    dog(c, 790, ly(4) - 95, 62, 1, t, "growl")

def s_why(c, t, d, K):
    ly, wy = stair_set(c, t, 2.5, eyes=0.35 + 0.65 * seg(t, 0.2, 1.4), door_light=0.5)
    hero(c, 760, ly(4), 150, CARRY, 1, t)
    dog(c, 790, ly(4) - 95, 62, 1, t, "growl")

def s_big_eyes(c, t, d, K):
    vgrad(c, [(0, (0.02, 0.03, 0.07)), (1, (0.0, 0.0, 0.02))])
    for i in range(30):
        y = (H - (t * 60 + i * 47) % (H + 40)); x = 100 + (i * 197) % 1100
        c.set_source_rgba(0.5, 0.6, 0.9, 0.25); c.arc(x, y, 2 + i % 4, 0, 2 * PI); c.stroke()
    for (x, y, s_, sd) in ((420, 330, 70, 1), (860, 380, 55, 2), (640, 560, 40, 3), (180, 520, 30, 4), (1100, 220, 34, 5)):
        under_eyes(c, x, y, s_, t, seg(t, sd * 0.25, sd * 0.25 + 0.6), sd, 0.7)

def s_run_up(c, t, d, K):
    ly, wy = stair_set(c, t, 2.5, eyes=1.0, door_light=0.7)
    x, y, f = stair_path(1 - t / d, ly)
    hero(c, x, y, 150, run(t * 13), -f, t)
    dog(c, x - (-f) * 10, y - 95, 62, -f, t, "carried")

def s_sunset_eyes(c, t, d, K):
    g = wide_bld(c, t, "sunset", 2.5, eyes=seg(t, 0.3, 3.0), eye_rows=2, eye_depth=(70, 14), beam=True)
    hero(c, 600, g["roof"], 58, STAND, 1, t)
    dog(c, 645, g["roof"], 26, 1, t, "sit")

def shadow_eyes():
    pts = []
    cx, cy = you_roof_td()
    for (rx, ry, rw, rh, fl) in ROOFS:
        if abs(rx + rw / 2 - cx) < 900 and abs(ry + rh / 2 - cy) < 600 and fl > 2.5:
            pts.append((rx + rw + 18, ry + rh * 0.6)); pts.append((rx + rw * 0.45, ry + rh + 18))
    return pts
SHADOW_EYES = shadow_eyes()

def s_shadows_td(c, t, d, K):
    td_set(c, t, K, "sunset", 2.5, eyes=SHADOW_EYES, eye_k=seg(t, 0.5, 2.0), beam=True)
    cx, cy = you_roof_td()
    td(c, cx, cy, 9, -0.3, 0, rim=GOLD, pack=True); td_dog(c, cx + 24, cy + 20, 6, 0.4, t)

def s_kit(c, t, d, K):
    roof_bg(c, t, "sunset", door=0.85, show_radio=True)
    j = hero(c, lerp(400, 270, seg(t, 0, 1.5)), ROOF_Y, YS, walk(t * 7) if t < 1.5 else mix(STAND, REACH, seg(t, 1.6, 2.3)), -1, t)
    a = seg(t, 2.0, 2.8)
    c.set_source_rgba(0.75, 0.12, 0.1, a); c.rectangle(170, ROOF_Y - 60, 70, 45); c.fill()
    c.set_source_rgba(1, 1, 1, a); c.rectangle(198, ROOF_Y - 52, 14, 30); c.fill(); c.rectangle(190, ROOF_Y - 44, 30, 14); c.fill()

def s_three_flares(c, t, d, K):
    roof_bg(c, t, "sunset", show_radio=False)
    dark(c, 0.55)
    hand_close(c, t, 3, False, x=700, y=500)

def s_fire_start(c, t, d, K):
    mood = "sunset"
    fire = seg(t, K.vs(1) + 0.6, K.vs(1) + 2.6) if len(K.v) > 1 else seg(t, d * 0.6, d)
    roof_bg(c, t, mood, fire=fire, show_radio=True)
    dark(c, 0.25 * seg(t, 0, d))
    hero(c, 740, ROOF_Y, YS, KNEEL, 1, t)
    if fire < 0.2:
        for k in range(3):
            c.set_source_rgb(0.3, 0.22, 0.16); c.save(); c.translate(700 + k * 16, ROOF_Y - 14); c.rotate(0.3 * k); c.rectangle(-20, -3, 40, 6); c.restore(); c.fill()

def s_fire_push(c, t, d, K):
    fire = 0.4 + 0.6 * seg(t, 0.3, 2.5)
    wide_bld(c, t, "night", 2.5, eyes=1.0, eye_rows=2, eye_depth=(40, 14), fire=fire)

def s_rule2(c, t, d, K):
    roof_bg(c, t, "night", fire=1.0, show_radio=True)
    hero(c, 700, ROOF_Y, YS, SIT, 1, t)
    dog(c, 610, ROOF_Y, DS, 1, t, "sit")

def s_fire_night(c, t, d, K):
    roof_bg(c, t, "night", fire=1.0, show_radio=True, eyes=0.5)
    hero(c, 700, ROOF_Y, YS, breathe(SIT, t), 1, t)
    dog(c, 640, ROOF_Y, DS, 1, t, "sit", eyes=None if t > K.vs(1) else "white")

def s_bell_starts(c, t, d, K):
    st = pulses(t, [K.vs(0) + 1.2, K.vs(0) + 3.4], 1.5)
    clock_set(c, t, "night", st, hour=12.0)

def s_count(c, t, d, K):
    st = pulses(t, [K.vs(i) for i in range(len(K.v))], 1.0)
    clock_set(c, t, "night", st, hour=12.0)
    for i in range(len(K.v)):
        if K.vs(i) <= t < (K.vs(i + 1) if i + 1 < len(K.v) else d):
            text(c, str(9 + i), 470, 330, 60, GOLD, fade(t, K.vs(i), K.vs(i) + 1.0, 0.1, 0.3))

def s_jump2(c, t, d, K, mood="night", w0=2.5, w1=3.5, raft=None, flare=0.0, rain_k=0.0, hero_on=True, fire=1.0):
    jt = K.vs(0) + 1.2
    wl = lerp(w0, w1, eout((t - jt) / 0.55))
    g = wide_bld(c, t, mood, wl, eyes=0.6 + 0.4 * seg(t, jt, jt + 1), eye_rows=2, eye_depth=(40, 14), fire=fire,
                 raft=raft, flare=flare, flare_xy=(600, 376))
    ripples(c, 640, g["wy"] + 3, t, jt, 3, 0.4, 3.0, 0.15, 260)
    if hero_on:
        hero(c, 600, g["roof"], 58, STAND, 1, t, flare="lit" if flare > 0 else None)
        dog(c, 650, g["roof"], 26, 1, t, "growl" if flare > 0 else "sit")
    post(c, t, rain_k)

def s_floor_gone(c, t, d, K):
    wl = lerp(2.42, 3.42, eout((t - 0.2) / 1.0))
    wy, sill = ledge_set(c, t, "night", wl, gy=1165, eyes=0.8)
    dark(c, 0.15)

def s_rule3(c, t, d, K):
    g = wide_bld(c, t, "night", 3.5, eyes=0.9, eye_rows=2, fire=0.8)

def s_radio_night(c, t, d, K):
    talk = 1.0 if (K.vs(0) <= t <= (K.ve[1] if len(K.ve) > 1 else K.vend())) else 0.0
    roof_bg(c, t, "night", fire=0.8, radio_talk=talk, show_radio=True, eyes=0.4)
    hero(c, 470, ROOF_Y, YS, SIT, 1, t)
    dog(c, 560, ROOF_Y, DS, 1, t, "sit", eyes=None)

def s_map(c, t, d, K):
    td_set(c, t, K, "day", 3.5, beam=False)
    cx, cy = you_roof_td(); sx, sy = SPIRE_TD
    k = seg(t, 0.6, d * 0.75)
    pts = [(cx, cy), (1300, 2050), (1900, 1700), (2500, 1400), (3000, 1050), (sx, sy)]
    L = len(pts) - 1
    c.set_source_rgba(*GOLD, 0.95); c.set_line_width(14); c.set_dash([40, 28])
    c.move_to(*pts[0])
    upto = k * L
    for i in range(1, len(pts)):
        if i <= upto: c.line_to(*pts[i])
        else:
            f = upto - (i - 1)
            if f > 0: c.line_to(lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f))
            break
    c.stroke(); c.set_dash([])
    glow(c, cx, cy, 160, GOLD, 0.6); glow(c, sx, sy, 220, GOLD, 0.6)
    a = seg(t, K.vs(0) + 1.0, K.vs(0) + 1.6)
    text(c, "2 KM", 2100, 1500, 170, WHITE, a)
    text(c, "YOU", cx, cy - 170, 110, GOLD, seg(t, 0.2, 0.8))
    text(c, "THE SPIRE", sx, sy - 220, 110, GOLD, seg(t, 1.2, 1.8))

def raft_parts_on_deck(c, t, stage):
    if stage >= 1:
        for k in range(3): door_box(c, 900 + k * 12, ROOF_Y - k * 14, 120, 18)
    if stage >= 2:
        barrel(c, 1040, ROOF_Y, 0.9); barrel(c, 1090, ROOF_Y, 0.9)
    if stage >= 3:
        rope_coil(c, 860, ROOF_Y, 1.0)

def s_build_carry(c, t, d, K):
    roof_bg(c, t, "day", door=0.85, show_radio=True)
    x = lerp(250, 760, ease(t / d))
    j = hero(c, x, ROOF_Y, YS, mix(walk(t * 6, 0.3), CARRY, 0.7), 1, t)
    door_box(c, j["hand1"][0] + 10, j["hand1"][1] + 40, 60, 120, 0.1)

def s_build_parts(c, t, d, K):
    roof_bg(c, t, "day", door=0.85, show_radio=True, drum_x=None)
    stage = 1 + sum(1 for v in K.v[1:] if t >= v)
    raft_parts_on_deck(c, t, stage)
    xs = [880, 1060, 850]
    x = xs[min(stage, 3) - 1]
    hero(c, x - 90, ROOF_Y, YS, mix(STAND, KNEEL, 0.6 + 0.4 * math.sin(t * 6)), 1, t)

def s_raft_done(c, t, d, K):
    roof_bg(c, t, "day", door=0.85, show_radio=False, drum_x=None)
    top = raft_side(c, 900, ROOF_Y - 22, 1.0, t, bob=0.0)
    radio(c, 980, top, 0.5, t, 0.0)
    hero(c, 620, ROOF_Y, YS, mix(STAND, P(lean=-0.05, a1=(0.6, -1.2), a2=(-0.6, -1.2)), seg(t, 0.6, 1.3)), 1, t)
    dog(c, 860, top, DS * 0.8, 1, t, "walk" if t < d * 0.6 else "stand")

def s_unimpressed(c, t, d, K):
    roof_bg(c, t, "day", show_radio=False, drum_x=None)
    dark(c, 0.35)
    top = raft_side(c, 640, ROOF_Y + 40, 2.2, t, bob=0.0)
    dog(c, 640, top, 210, -1, t, "sit")

def s_lower(c, t, d, K):
    g = wide_bld(c, t, "day", 3.5, raft=780, beam=False)
    hero(c, 820, g["roof"], 58, LOOKDOWN, 1, t)
    if t < 1.2: ripples(c, 780, g["wy"] + 2, t, 0.1, 3, 0.6, 2.4, 0.3, 120)

def s_sundown(c, t, d, K):
    roof_bg(c, t, "sunset", show_radio=False, drum_x=820, fire=0.0)
    hero(c, 560, ROOF_Y, YS, STAND, -1, t)
    dog(c, 470, ROOF_Y, DS, -1, t, "sit")
    tint(c, (0.1, 0.0, 0.2), 0.3 * seg(t, 0, d))

def s_dark_td(c, t, d, K):
    mood = "night"
    cx, cy = you_roof_td()
    td_set(c, t, K, mood, 3.5, eyes=SHADOW_EYES + ring_eyes(cx, cy, 260, 14, 9, 40), eye_k=seg(t, 0.5, 2.5))
    td(c, cx, cy, 9, -0.3, 0, rim=GOLD, pack=True); td_dog(c, cx + 24, cy + 20, 6, 0.4, t)
    raft_td(c, cx + 170, cy + 40, 0.5, 0.2)

def s_wait(c, t, d, K):
    roof_bg(c, t, "night", fire=1.0, show_radio=True, eyes=0.6)
    hero(c, 700, ROOF_Y, YS, breathe(SIT, t), 1, t)
    dog(c, 640, ROOF_Y, DS, 1, t, "sit")

def s_rain_starts(c, t, d, K):
    rk = seg(t, K.vs(0) + 0.4, K.vs(0) + 2.0)
    roof_bg(c, t, "storm", fire=1.0 - 0.3 * rk, show_radio=True, eyes=0.6)
    hero(c, 700, ROOF_Y, YS, mix(SIT, STAND, seg(t, d * 0.6, d)), 1, t, look=-0.5)
    dog(c, 640, ROOF_Y, DS, 1, t, "sit")
    post(c, t, rk, light_at=d * 0.7)

def s_fire_out(c, t, d, K):
    f = 0.7 * (1 - seg(t, K.vs(0) + 0.2, K.vend()))
    roof_bg(c, t, "storm", fire=f, show_radio=True, eyes=0.9)
    smoke(c, 820, ROOF_Y - 70, t, clamp(1 - f), (0.4, 0.4, 0.45))
    hero(c, 700, ROOF_Y, YS, STAND, 1, t)
    dog(c, 640, ROOF_Y, DS, 1, t, "growl")
    dark(c, 0.35 * (1 - f))
    post(c, t, 1.0)

def s_dark_rise(c, t, d, K):
    g = wide_bld(c, t, "storm", 3.5, eyes=1.0, eye_rows=3, eye_depth=(70, 4), fire=0.0, beam=True)
    hero(c, 600, g["roof"], 58, STAND, 1, t)
    dog(c, 650, g["roof"], 26, 1, t, "growl")
    post(c, t, 1.0)

def s_strike(c, t, d, K):
    roof_bg(c, t, "storm", show_radio=False, fire=0.0, eyes=0.8)
    dark(c, 0.6)
    st = K.vs(0) + 1.0
    hand_close(c, t, 3, t > st, x=700, y=500)
    post(c, t, 0.6)

def s_flare_push(c, t, d, K):
    fl = clamp((t - 0.2) / 0.4)
    g = wide_bld(c, t, "storm", 3.5, eyes=1.0, eye_rows=3, eye_depth=(30, 6), flare=fl, flare_xy=(600, 376))
    hero(c, 600, g["roof"], 58, HOLDUP, 1, t, flare="lit")
    dog(c, 650, g["roof"], 26, 1, t, "growl")
    post(c, t, 1.0)

def s_flare_hold(c, t, d, K, life=1.0):
    roof_bg(c, t, "storm", show_radio=True, fire=0.0, eyes=0.9, flare_light=life, flare_x=640)
    hero(c, 640, ROOF_Y, YS, breathe(HOLDUP, t), 1, t, flare="lit", life=life)
    dog(c, 740, ROOF_Y, DS, 1, t, "sit")
    post(c, t, 1.0)

def s_door_growl(c, t, d, K):
    roof_bg(c, t, "storm", show_radio=True, fire=0.0, eyes=0.9, flare_light=1.0, flare_x=640)
    turn = seg(t, K.vs(1), K.vs(1) + 0.4) if len(K.v) > 1 else 0
    hero(c, 640, ROOF_Y, YS, HOLDUP, -1 if turn > 0.5 else 1, t, flare="lit")
    dog(c, 470, ROOF_Y, DS, -1, t, "growl")
    post(c, t, 1.0)

def s_stair_dark(c, t, d, K):
    ly, wy = stair_set(c, t, 3.5, eyes=1.0, door_light=0.0, light=0.0)
    k = seg(t, 1.0, d)
    for i, (fl, x0) in enumerate(((4, 860), (4, 620), (5, 980))):
        u = clamp(k * 1.2 - i * 0.15)
        y0 = ly(fl) + (980 - x0) / 680 * 0 if False else ly(fl)
        xx = x0 - u * 220
        yy = ly(fl) + (xx - 300) / 680 * 210 if False else ly(fl) + max(0, (xx - 300)) / 680 * 210 - 210 + 210
        climber(c, xx, min(wy - 5, ly(fl) + (xx - 300) / 680 * 210), 150, walk(t * 4 + i, 0.3, 0.2), -1, t, a=u)

def s_rule4(c, t, d, K):
    s_stair_dark(c, t + 3, d, K)

def s_barricade(c, t, d, K):
    roof_bg(c, t, "storm", show_radio=True, drum_x=None, eyes=0.9, flare_light=0.9, flare_x=500)
    k = seg(t, K.vs(1) - 0.2, K.vs(1) + 1.5) if len(K.v) > 1 else seg(t, d * 0.4, d * 0.8)
    dx = lerp(520, 330, k)
    drum(c, dx, ROOF_Y, 1.0, t, 0.0)
    flare_stick(c, 560, ROOF_Y - 4, 1.2, 40, lit=True, t=t)
    hero(c, dx + 90, ROOF_Y, YS, PUSH if 0 < k < 1 else STAND, -1, t)
    dog(c, 760, ROOF_Y, DS, -1, t, "growl")
    post(c, t, 1.0)

def s_bell_storm(c, t, d, K):
    st = pulses(t, [K.vs(0) + 1.0, K.vs(0) + 3.2], 1.5)
    clock_set(c, t, "storm", st, hour=12.0)
    post(c, t, 1.0, light_at=0.4, lx=300)

def s_jump3(c, t, d, K):
    s_jump2(c, t, d, K, "storm", 3.5, 4.5, raft=780, flare=0.8, rain_k=1.0, fire=0.0)

def s_dying(c, t, d, K):
    life = lerp(0.8, 0.3, t / d)
    roof_bg(c, t, "storm", show_radio=False, drum_x=None, eyes=1.0, flare_light=life, flare_x=640, door=0.03 * (math.sin(t * 30) > 0.6))
    drum(c, 330, ROOF_Y, 1.0, t, 0.0)
    hero(c, 640, ROOF_Y, YS, HOLDUP, -1, t, flare="lit", life=life)
    dog(c, 760, ROOF_Y, DS, -1, t, "growl")
    post(c, t, 1.0)

def s_raft_below(c, t, d, K):
    g = wide_bld(c, t, "storm", 4.5, raft=780, eyes=1.0, eye_rows=2, eye_depth=(30, 8), flare=0.5, flare_xy=(780, 376))
    hero(c, 800, g["roof"], 58, LOOKDOWN, 1, t, flare="lit", life=0.5)
    dog(c, 760, g["roof"], 26, 1, t, "growl")
    post(c, t, 1.0)

def s_face_fear(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.04); c.paint()
    face_close(c, t, look=(0.4, 0.5), light="flare", fear=0.6, wet=1.0, blink_at=(0.9,))
    post(c, t, 0.7)

def s_leap(c, t, d, K):
    g = wide_bld(c, t, "storm", 4.5, raft=780, eyes=1.0, eye_rows=2, eye_depth=(30, 8), flare=0.4, flare_xy=(780, 376))
    jt = K.vs(1) if len(K.v) > 1 else d * 0.5
    u = clamp((t - jt) / 0.8)
    x0, y0 = 790, g["roof"]; x1, y1 = 780, g["wy"] - 8
    if t < jt:
        hero(c, lerp(700, 790, seg(t, 0, jt)), y0, 58, run(t * 12) if t < jt - 0.2 else CROUCH, 1, t, radar=True)
    elif u < 1:
        x = lerp(x0, x1, u) + 40 * math.sin(u * PI); y = lerp(y0, y1, u) - 70 * math.sin(u * PI)
        hero(c, x, y, 58, ARMSUP if u < 0.5 else CROUCH, 1, t, radar=True)
    else:
        hero(c, x1, y1, 58, KNEEL, 1, t, radar=True)
    post(c, t, 1.0)

def s_raft_flare(c, t, d, K):
    sky(c, t, "storm")
    far_city(c, t, 470, "storm", spire_x=1050, beam=True, spire_scale=0.6)
    lit = t > (K.vs(1) + 0.4 if len(K.v) > 1 else d * 0.5)
    water(c, t, 470, "storm", refl=((470, FLARE, 0.9 if lit else 0.0, 150),), seed=21)
    eyes_rise(c, t, 470, [140, 240, 330, 870, 980, 1090, 1180], 40, 14, 1.0, s=12, seed=4, body=0.5,
              lit=[(470, 360)] if lit else [])
    top = raft_side(c, 560, 470, 1.6, t)
    radio(c, 700, top, 0.6, t, 0.0)
    hero(c, 560, top, 190, KNEEL, 1, t)
    dog(c, 640, top, 80, 1, t, "growl")
    fx, fy = flare_stick(c, 420, top, -0.5, 60, lit=lit, t=t, seed=5)
    if lit: glow(c, fx, fy, 520, FLARE, 0.18)
    post(c, t, 1.0)

def s_paddle_td(c, t, d, K):
    cx, cy = you_roof_td()
    u = t / d
    rx, ry = lerp(cx + 170, cx + 700, u), lerp(cy + 40, cy - 260, u)
    eyes = ring_eyes(cx, cy, 260, 16, 9, 40) + [(rx + 260 * math.cos(a), ry + 260 * math.sin(a)) for a in [i * 0.55 for i in range(12)]]
    td_set(c, t, K, "storm", 4.5, lights=[(rx, ry, 300, FLARE, 0.55)], eyes=eyes, eye_k=1.0)
    raft_td(c, rx, ry, 0.5, -0.5)
    td(c, rx - 5, ry, 8, -0.5 + 0.3 * math.sin(t * 3), t * 4, rim=GOLD, pack=True)
    td_dog(c, rx + 18, ry + 10, 5, -0.5, t)
    flare_fx(c, rx + 28, ry - 18, 5, t, 1, 1.0)
    rain(c, t, 0.6)

def s_roof_taken(c, t, d, K):
    sky(c, t, "storm")
    gy = 700; fh = 40; x = 520
    wy = wl_y(gy, fh, 4.5)
    far_city(c, t, wy, "storm", spire_x=None)
    top = building(c, x, 240, gy, 6, fh, "storm", numbers=False, seed=1)
    water(c, t, wy, "storm", seed=9, refl=((300, FLARE, 0.6, 90),))
    k = seg(t, 0.4, 1.0)
    for i in range(6):
        u = clamp((t - 0.6 - i * 0.25) / 0.8)
        if u > 0: climber(c, x + 40 + i * 32, top, 40, STAND if u >= 1 else walk(t * 5 + i, 0.3), 1 if i % 2 else -1, t, a=u)
    raft_side(c, 300, wy, 0.35, t)
    flare_fx(c, 265, wy - 12, 3, t, 2, 0.8)
    post(c, t, 1.0)

def s_spire_ahead(c, t, d, K):
    sky(c, t, "storm")
    far_city(c, t, 520, "storm", spire_x=None)
    spire(c, t, 960, 520, 1.1, "storm", beam=True, beam_ang=math.sin(t * 0.4) * 0.6 + PI * 0.55)
    water(c, t, 520, "storm", refl=((300, FLARE, 0.6, 80),), seed=17)
    raft_side(c, 300, 520, 0.45, t)
    flare_fx(c, 255, 505, 3.5, t, 2, 0.8)
    post(c, t, 0.7)

def s_raft_radio(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.04); c.paint()
    glow(c, 300, 300, 700, FLARE, 0.25)
    radio(c, 640, 560, 4.0, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.0)
    post(c, t, 0.6)

def s_face_stunned(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.04); c.paint()
    face_close(c, t, look=(0.7, -0.3), light="flare", fear=0.3, wet=0.6)
    post(c, t, 0.6)

def s_beam_on_you(c, t, d, K, off=False):
    sky(c, t, "storm")
    far_city(c, t, 470, "storm", spire_x=None)
    k = seg(t, 0.4, 2.4)
    ba = lerp(PI * 0.55, PI * 0.79, k)
    lx, ly = spire(c, t, 1100, 470, 0.9, "storm", beam=not off, beam_ang=ba)
    water(c, t, 470, "storm", refl=((470, FLARE, 0.6, 100),) + (((470, GOLD, 0.7 * k, 200),) if not off else ()), seed=21)
    eyes_rise(c, t, 470, [120, 230, 760, 860, 960], 40, 14, 1.0 if off else 1 - k * 0.7, s=12, seed=4, body=0.5)
    top = raft_side(c, 470, 470, 1.4, t)
    if not off:
        spotlight(c, 470, top, -100, 60, 200, 0.26 * k)
    hero(c, 470, top, 170, mix(KNEEL, P(lean=-0.15, l1=(1.4, 2.6), l2=(0.2, 1.6), a1=(2.2, 0.6), a2=(0.2, 0.3)), k), 1, t)
    dog(c, 560, top, 70, 1, t, "sit")
    flare_stick(c, 360, top, -0.5, 50, lit=True, t=t, seed=5, life=0.8)
    post(c, t, 0.8)

def spotlight(c, x, gy, top=0, wtop=36, wbot=120, a=0.22):
    g = cairo.LinearGradient(0, top, 0, gy)
    g.add_color_stop_rgba(0, *GOLD, a * 1.3); g.add_color_stop_rgba(1, *GOLD, a * 0.5)
    c.set_source(g); c.move_to(x - wtop + 300, top); c.line_to(x + wtop + 300, top); c.line_to(x + wbot, gy); c.line_to(x - wbot, gy); c.close_path(); c.fill()
    c.save(); c.translate(x, gy); c.scale(1, 0.18); glow(c, 0, 0, wbot * 1.25, GOLD, a * 2.2); c.restore()

def s_goes_out(c, t, d, K):
    s_beam_on_you(c, t, d, K, off=t > 0.6)
    if t > 0.6: dark(c, 0.35)

def s_one_left(c, t, d, K):
    cx, cy = you_roof_td()
    rx, ry = cx + 700, cy - 260
    eyes = [(rx + rr * math.cos(a), ry + rr * math.sin(a)) for rr in (240, 330, 430) for a in [i * 0.42 + rr for i in range(15)]]
    td_set(c, t, K, "storm", 4.5, lights=[(rx, ry, 230, FLARE, 0.5)], eyes=eyes, eye_k=seg(t, 0.2, 1.2), beam=False)
    raft_td(c, rx, ry, 0.5, -0.5)
    td(c, rx - 5, ry, 8, -0.5, 0, rim=GOLD, pack=True); td_dog(c, rx + 18, ry + 10, 5, -0.5, t)
    flare_fx(c, rx + 28, ry - 18, 5, t, 1, 0.8)
    rain(c, t, 0.5)

def s_end(c, t, d, K):
    end_card(c, t, d, "WOULD YOU HAVE LEFT THE ROOF?", "NEXT: EPISODE 2", "DON'T SWIM AFTER DARK")

# ---- added beats ----
def s_receipt(c, t, d, K):
    c.set_source_rgb(0.03, 0.03, 0.05); c.paint()
    glow(c, 640, 360, 600, (0.8, 0.7, 0.9), 0.1)
    c.save(); c.translate(640, 380); c.rotate(-0.05 + 0.01 * math.sin(t))
    c.set_source_rgb(0.82, 0.8, 0.74); c.rectangle(-170, -260, 340, 520); c.fill()
    c.set_source_rgba(0.5, 0.5, 0.6, 0.25)
    for k in range(6): c.arc(-120 + k * 50, 160 - k * 20, 40 + k * 6, 0, 2 * PI); c.fill()
    col = (0.15, 0.13, 0.15)
    text(c, "HARBOR CAFE", 0, -200, 30, col, 1, shadow=False)
    text(c, "TABLE 6", 0, -150, 20, col, 0.8, shadow=False)
    for k, (a, b_) in enumerate((("COFFEE", "2.50"), ("TOAST", "3.00"), ("TOTAL", "5.50"))):
        text(c, a, -120, -80 + k * 44, 20, col, 0.8, center=False, shadow=False)
        text(c, b_, 70, -80 + k * 44, 20, col, 0.8, center=False, shadow=False)
    a = seg(t, K.vs(3) - 0.3, K.vs(3) + 0.3) if len(K.v) > 3 else 0
    c.restore()
    glow(c, 640, 560, 160, RED, 0.35 * a)
    text(c, "11:58 PM", 640, 575, 34, (0.75, 0.1, 0.1), 1.0, shadow=False)

def s_no_mic(c, t, d, K):
    roof_bg(c, t, "day", show_radio=False)
    j = hero(c, 600, ROOF_Y, YS, P(lean=0.12, a1=(1.3, 1.0), a2=(1.1, 1.1)), 1, t, look=0.3)
    radio(c, j["hand1"][0] + 10, j["hand1"][1] + 14, 0.5, t, 0.4)

def s_sit_after(c, t, d, K):
    roof_bg(c, t, "day", show_radio=True)
    tint(c, (0.05, 0.05, 0.12), 0.35)
    hero(c, 900, ROOF_Y, YS, breathe(SIT, t, 0.02), 1, t)

def s_count_eyes(c, t, d, K):
    g = wide_bld(c, t, "night", 2.5, eyes=1.0, eye_rows=3, eye_depth=(40, 14), fire=1.0)
    stop = K.vs(1) if len(K.v) > 1 else d * 0.7
    n = int(60 * clamp((t - 0.6) / max(0.1, stop - 0.6)))
    counter(c, 640, 130, n, 64, RED if n >= 60 else GOLD)

def s_morning4(c, t, d, K):
    wy, sill = ledge_set(c, t, "dawn", 3.42 + 0.02 * math.sin(t), gy=1165)
    ripples(c, 120, wy + 2, t, 0.5, 3, 0.4, 2.5, 0.3, 120)

def s_test_raft(c, t, d, K):
    g = wide_bld(c, t, "day", 3.5, raft=780, beam=False)
    k = seg(t, 0.4, 2.0)
    top = g["wy"] - 8
    hero(c, lerp(835, 790, k), lerp(top - 70, top, k), 58, mix(P(lean=0.1, a1=(2.8, 0.3), a2=(2.6, 0.3)), CROUCH, seg(t, 1.6, 2.4)), 1, t)
    c.set_source_rgba(0.6, 0.55, 0.45, 0.9); c.set_line_width(2); c.move_to(835, wl_y(760, 64, 4.3)); c.line_to(830, top); c.stroke()

def s_drum_slide(c, t, d, K):
    roof_bg(c, t, "storm", show_radio=True, drum_x=None, eyes=0.9, flare_light=0.9, flare_x=500, door=0.08 * seg(t, 0.5, d))
    jerks = sum(seg(t, v + 0.1, v + 0.35) for v in K.v[1:])
    dx = 330 + 22 * jerks
    drum(c, dx, ROOF_Y, 1.0, t, 0.0)
    flare_stick(c, 560, ROOF_Y - 4, 1.2, 40, lit=True, t=t)
    hero(c, dx + 90, ROOF_Y, YS, PUSH, -1, t)
    dog(c, 760, ROOF_Y, DS, -1, t, "growl")
    post(c, t, 1.0)

def s_look_dog(c, t, d, K):
    roof_bg(c, t, "storm", show_radio=False, drum_x=None, eyes=1.0, flare_light=0.4, flare_x=640)
    dark(c, 0.3)
    hero(c, 560, ROOF_Y, YS, KNEEL, 1 if t < K.vs(1) else 1, t, flare="lit", life=0.4, look=-0.6 if t < K.vs(1) else 0.8)
    dog(c, 700, ROOF_Y, DS * 1.2, -1, t, "sit")
    post(c, t, 1.0)

def s_edge_eyes(c, t, d, K):
    cx, cy = you_roof_td(); rx, ry = cx + 600, cy - 220
    eyes = [(rx + 205 * math.cos(a + t * 0.25), ry + 205 * math.sin(a + t * 0.25)) for a in [i * 0.45 for i in range(14)]]
    td_set(c, t, K, "storm", 4.5, lights=[(rx, ry, 300, FLARE, 0.55)], eyes=eyes, eye_k=1.0, beam=True)
    raft_td(c, rx, ry, 0.5, -0.5)
    td(c, rx - 5, ry, 8, -0.5 + 0.3 * math.sin(t * 3), t * 4, rim=GOLD, pack=True); td_dog(c, rx + 18, ry + 10, 5, -0.5, t)
    flare_fx(c, rx + 28, ry - 18, 5, t, 1, 1.0)
    rain(c, t, 0.5)

# ---------------- cam presets ----------------
def td_cam(z0, z1, c0, c1=None):
    return dict(z=(z0, z1), c0=c0, c1=c1 or c0, free=True)
YOUC = (YOU_BLD[0] + YOU_BLD[2] / 2, YOU_BLD[1] + YOU_BLD[3] / 2)

AMB_NIGHT = dict(water=0.6, wind=0.45)
AMB_DAY = dict(water=0.55, wind=0.6)
AMB_FIRE = dict(water=0.5, wind=0.35, fire=0.7)
AMB_STAIR = dict(room=0.8, deep=0.4, water=0.2)
AMB_STORM = dict(water=0.5, wind=0.7, rain=0.9)

H_NIGHT2 = dict(water=4, flares=3)

# ---------------- beats ----------------
BEATS = [
    # ---- COLD OPEN ----
    B(s_clock_open, "At midnight, the clock tower bell rings twelve times.", min=6.6, fadein=0.8, mus="dread", amb=AMB_NIGHT,
      sfx=[(0.25, "bell", dict(g=0.55)), (2.7, "bell", dict(g=0.5)), (5.1, "bell", dict(g=0.45))],
      cam=dict(z=(1.18, 1.0), c0=(470, 330), c1=(640, 360)), chapter="The bell"),
    B(s_jump, "And every time it does... the water rises exactly one floor.",
      sfx=[("v+0", "surge", dict(dur=2.4, g=0.8)), ("v+1.72", "impact", dict(g=0.6, size=0.8)), ("v+1.9", "eyes", dict(g=0.3))],
      shake=[("v+1.7", 7, 0.7)]),
    B(s_six, "Your building has six floors. Tonight, the water is at floor four.", hud=dict(water=4),
      cam=dict(z=(1.0, 1.35), c0=(640, 360), c1=(620, 330)), sfx=[("v1", "tick", dict(g=0.3))]),
    B(s_hand3, "You have three flares.", hud=dict(water=4, flares=3), flare_pulse="v+0.4", min=2.6, sfx=[("v+0.3", "knock", dict(g=0.25))]),
    B(s_dog_open, "One dog.", min=2.0, sfx=[("v+0.1", "bark", dict(g=0.35, pan=0.2))], cam=dict(z=(1.0, 1.08))),
    B(s_two_nights, "And two nights left before the roof goes under.", cam=dict(z=(1.15, 1.0), c0=(640, 330))),
    B(s_ring_td, "And the water... isn't empty.", hud=None, cam=td_cam(1.6, 0.9, YOUC), min=4.5,
      sfx=[("v1-1.2", "eyes", dict(g=0.55)), ("v1-0.2", "braam", dict(g=0.35, dur=3))]),
    B(s_title, None, dur=4.3, cam=None, mus="silence", sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=196))], vig=0.3),
    # ---- DAY ONE ----
    B(s_wake, ["Two days earlier.", "You wake up on a roof. You don't remember climbing up here."], mus="mystery", amb=AMB_DAY,
      fadein=0.6, cam=None, chapter="Two days earlier", plate=("", "TWO DAYS EARLIER", "time", 3.2), sfx=[(0.4, "whoosh", dict(g=0.2, dur=1.0))]),
    B(s_receipt, ["You check your pockets.", "No phone. No keys.", "Just a wet receipt from a café you don't remember.", "Paid at two minutes to midnight."],
      cam=dict(z=(1.0, 1.12), c0=(640, 380), c1=(640, 520)), sfx=[("v0", "knock", dict(g=0.15)), ("v3", "tick", dict(g=0.3, f=1800))]),
    B(s_city_pan, "Below you, the whole city is gone. Not destroyed. Just... underwater.",
      cam=dict(z=(1.18, 1.18), c0=(560, 360), c1=(720, 360)), sfx=[("v2", "whoosh", dict(g=0.15, dur=1.4, lo=150, hi=900))]),
    B(s_streets_td, "No streets. No cars. Just still, black water, and rooftops, like stepping stones.",
      cam=td_cam(0.62, 0.7, (900, 2000), (1500, 1700))),
    B(s_numbers, "Someone painted numbers on the side of your building. One for each floor.", cam=None,
      sfx=[("v0", "whoosh", dict(g=0.12, dur=2.5, lo=120, hi=600))]),
    B(s_three, "The water is touching the three.", cam=dict(z=(1.0, 1.8), c0=(640, 360), c1=(160, 360)), min=3.6,
      hud=dict(water=3), sfx=[("v+0.2", "plop", dict(g=0.15))]),
    B(s_spire_look, "Far away, in the middle of the city, one tower stands taller than all the others.", hud=None,
      cam=dict(z=(1.0, 1.25), c0=(640, 380), c1=(800, 300))),
    B(s_spire_big, "On the old maps, it's called the Spire.", cam=dict(z=(1.25, 1.05), c0=(640, 300), c1=(640, 360)),
      sfx=[("v+0.2", "sting", dict(g=0.18, chord=[146.8, 220, 293.7], dur=3))]),
    B(s_radio_close, "On the roof, there's a little radio. It's still on.", cam=dict(z=(1.0, 1.1)),
      sfx=[(0.0, "static", dict(dur=4, g=0.12))]),
    B(s_radio_talk, [("RADIO", "If you can hear this... come to the Spire. The water stops at the Spire.")], cam=dict(z=(1.1, 1.25)),
      sfx=[("v-0.2", "click", dict(g=0.4)), ("ve+0.2", "click", dict(g=0.4)), (0.0, "static", dict(dur=9, g=0.08))], lead=0.6),
    B(s_repeats, "The message repeats every hour. Same voice. Same words.",
      sfx=[("v1", "click", dict(g=0.25)), ("v1+0.1", "static", dict(dur=1.2, g=0.08))]),
    # ---- RULE 1 ----
    B(s_no_mic, "You try to answer. But the radio has no microphone. Whoever is talking... can't hear you.",
      cam=dict(z=(1.0, 1.2), c0=(640, 400), c1=(620, 420)), sfx=[("v0+0.4", "click", dict(g=0.3)), ("v1+0.3", "click", dict(g=0.3))]),
    B(s_still_water, "By noon, you notice something. The water doesn't move. No waves. No current.",
      chapter="The man across the street", cam=dict(z=(1.0, 1.4), c0=(640, 360), c1=(760, 470)), mus="mystery"),
    B(s_bottle, "Anything that falls in doesn't float. It sinks. Fast.", cam=None,
      sfx=[("v1-0.2", "splash", dict(size=0.35, g=0.45)), ("v1+0.1", "bubbles", dict(dur=1.2, g=0.25))]),
    B(s_man_waves, "On the next roof over, there's a man. He waves. You wave back.", cam=dict(z=(1.0, 1.05))),
    B(s_man_swim_says, "He shouts that he's going to swim over. It's only thirty meters.", mus="tension",
      cam=dict(z=(1.05, 1.15), c0=(800, 400), c1=(900, 420))),
    B(s_shout, "You yell at him to wait. He doesn't hear you.", cam=dict(z=(1.0, 1.05)),
      sfx=[(1.85, "splash", dict(size=0.9, g=0.6, pan=0.5))]),
    B(s_halfway, "Halfway across, he swims into the shadow of your building.", cam=dict(z=(1.1, 1.3), c0=(820, 560), c1=(640, 560)),
      sfx=[(0.2, "paddle", dict(g=0.3, seed=1)), (1.4, "paddle", dict(g=0.3, seed=2)), (2.6, "paddle", dict(g=0.3, seed=3))]),
    B(s_stops, "And he stops swimming.", min=3.4, cam=dict(z=(1.4, 1.9), c0=(640, 560), c1=(630, 580)),
      sfx=[(0.3, "eyes", dict(g=0.5)), (0.3, "heart", dict(dur=3, g=0.5))]),
    B(s_closes, "No splash. No sound. The water just... closes.", mus="silence", min=6.0,
      cam=dict(z=(1.6, 1.3), c0=(630, 580), c1=(640, 540)), sfx=[(1.2, "bubbles", dict(dur=1.6, g=0.2, rate=8))]),
    B(s_rule1, "Rule one. Never go in the water.", plate=("RULE 1", "NEVER GO IN THE WATER"), cam=None, mus="dread",
      sfx=[(0.05, "impact", dict(g=0.5, size=0.7))]),
    # ---- RADAR ----
    B(s_sit_after, "For a long time after that, you just sit there.", mus="tender", min=5.0, cam=dict(z=(1.0, 1.08), c0=(900, 420))),
    B(s_bark_turn, "In the afternoon, you hear barking.", chapter="Radar", mus="mystery",
      sfx=[("v+0.6", "bark", dict(g=0.3, pan=0.6, seed=1)), ("v+0.95", "bark", dict(g=0.28, pan=0.6, seed=2))]),
    B(s_dog_ledge, "A little dog is stuck on a window ledge. One floor above the water.",
      cam=dict(z=(1.0, 1.35), c0=(640, 360), c1=(840, 260)), sfx=[("v1", "whimper", dict(g=0.25)), ("v1+0.9", "whimper", dict(g=0.2))]),
    B(s_down, ["You go down the stairwell.", "Six.", "Five.", "Four."], amb=AMB_STAIR, mus="tension",
      cam=dict(z=(1.0, 1.0), c0=(640, 360), c1=(640, 760), free=True), sfx=[(0.3, "steps", dict(dur=8, rate=2.4, kind="metal", g=0.35))]),
    B(s_watching, "The stairs to floor three end in black water. And something down there is watching the stairs.",
      cam=dict(z=(1.0, 1.15), c0=(640, 820), c1=(700, 860), free=True), sfx=[("v1", "eyes", dict(g=0.3))]),
    B(s_window, "You climb onto the sill, grab the dog, and pull him inside.", amb=AMB_DAY,
      cam=dict(z=(1.3, 1.5), c0=(800, 240), c1=(830, 220)), sfx=[("v+1.1", "whimper", dict(g=0.2)), ("v+1.8", "thump", dict(g=0.3))]),
    B(s_tag, "He's shaking. There's a tag on his collar. Radar.", mus="tender", cam=dict(z=(1.0, 1.15), c0=(640, 400), c1=(680, 500)),
      sfx=[("v2", "tick", dict(g=0.2, f=3400))]),
    B(s_growl_stairs, "Radar won't stop growling at the stairs.", amb=AMB_STAIR, mus="tension",
      cam=dict(z=(1.2, 1.3), c0=(760, 560), c1=(770, 600), free=True), sfx=[(0.3, "growl", dict(dur=3.5, g=0.4))]),
    B(s_why, "And then you see why.", cam=dict(z=(1.0, 1.1), c0=(640, 760), c1=(640, 820), free=True), min=3.2,
      sfx=[(0.2, "eyes", dict(g=0.6)), (0.2, "riser", dict(dur=2.6, g=0.3))]),
    B(s_big_eyes, "Red eyes. Under the water. And every one of them is looking at you.", cam=dict(z=(1.0, 1.12)),
      sfx=[(0.0, "impact", dict(g=0.6)), (0.1, "bubbles", dict(dur=3, g=0.2)), (0.4, "heart", dict(dur=4, bpm=96, g=0.5))]),
    B(s_run_up, "You run.", mus="panic", min=3.4, cam=dict(z=(1.0, 1.0), c0=(640, 760), c1=(640, 360), free=True),
      sfx=[(0.0, "steps", dict(dur=3.3, rate=6, kind="metal", g=0.4)), (3.1, "slam", dict(g=0.6))], shake=[(3.1, 6, 0.4)]),
    # ---- RULE 2 ----
    B(s_sunset_eyes, "At sunset, the eyes come out. Dozens of them. All around your building.", amb=AMB_DAY, mus="dread",
      chapter="Sunset", hud=dict(water=3), cam=dict(z=(1.25, 1.0), c0=(640, 400)),
      sfx=[(0.3, "eyes", dict(g=0.45)), ("v1", "eyes", dict(g=0.3))]),
    B(s_shadows_td, "They only come up where it's dark. In the shadows of the rooftops.", cam=td_cam(0.85, 1.05, YOUC, (YOUC[0] + 120, YOUC[1] - 60))),
    B(s_kit, "In the maintenance hut, you find an emergency kit.", hud=None, mus="mystery",
      sfx=[(0.2, "steps", dict(dur=1.4, rate=2.2, g=0.3)), (2.1, "knock", dict(g=0.3, seed=4))]),
    B(s_three_flares, "Inside are three road flares.", hud=dict(water=3, flares=3), flare_pulse="v+0.6", cam=dict(z=(1.0, 1.1))),
    B(s_fire_start, ["You save them.", "Instead, you break up an old pallet and light a fire in a metal drum."], amb=AMB_FIRE,
      sfx=[("v1+0.2", "knock", dict(g=0.35, seed=1)), ("v1+0.6", "knock", dict(g=0.35, seed=2)), ("v1+1.0", "knock", dict(g=0.35, seed=3)),
           ("v1+2.4", "whoosh", dict(g=0.3, dur=0.6, lo=200, hi=1200))]),
    B(s_fire_push, "Where the firelight touches the water, the eyes sink away.", cam=dict(z=(1.0, 1.3), c0=(640, 450), c1=(760, 520))),
    B(s_rule2, "Rule two. Light keeps them under.", plate=("RULE 2", "LIGHT KEEPS THEM UNDER"), cam=None, sfx=[(0.05, "impact", dict(g=0.45, size=0.6))]),
    B(s_count_eyes, "You try to count the eyes. You stop at sixty.", mus="dread", sfx=[("v1", "tick", dict(g=0.35, f=1600))]),
    B(s_fire_night, "You keep the fire going all night. Radar falls asleep against your leg.", mus="tender",
      cam=dict(z=(1.0, 1.15), c0=(640, 420), c1=(680, 470))),
    # ---- MIDNIGHT ----
    B(s_bell_starts, "Then the bell starts ringing.", mus="dread", chapter="Midnight", amb=AMB_NIGHT,
      sfx=[("v+1.2", "bell", dict(g=0.5)), ("v+3.4", "bell", dict(g=0.5))], min=5.0, cam=dict(z=(1.0, 1.2), c0=(640, 360), c1=(470, 300))),
    B(s_count, ["Nine.", "Ten.", "Eleven.", "Twelve."], cam=dict(z=(1.25, 1.45), c0=(470, 330)), lead=0.6,
      sfx=[("v0", "bell", dict(g=0.4)), ("v1", "bell", dict(g=0.45)), ("v2", "bell", dict(g=0.5)), ("v3", "bell", dict(g=0.6))]),
    B(s_jump2, "On the twelfth ring, the water jumps one whole floor.", hud=dict(water=4),
      sfx=[("v+0", "surge", dict(dur=1.9, g=0.85)), ("v+1.22", "impact", dict(g=0.65)), ("v+1.4", "eyes", dict(g=0.3))],
      shake=[("v+1.2", 8, 0.8)]),
    B(s_floor_gone, "Floor three is gone. And the eyes are one floor closer.", cam=None,
      sfx=[(0.2, "bubbles", dict(dur=1.5, g=0.25))]),
    B(s_rule3, "Rule three. Every midnight, it rises.", plate=("RULE 3", "EVERY MIDNIGHT, IT RISES"), cam=None, sfx=[(0.05, "impact", dict(g=0.45, size=0.6))]),
    B(s_radio_night, [("RADIO", "If you can hear this... come to the Spire."), (None, "Two floors left. Two nights.")],
      sfx=[(0.3, "click", dict(g=0.35)), (0.3, "static", dict(dur=5, g=0.08))], lead=0.6, cam=dict(z=(1.0, 1.12), c0=(400, 470))),
    # ---- THE RAFT ----
    B(s_morning4, ["In the morning, the eyes are gone. The water is calm again.", "And it's touching the four."], hud=dict(water=4), mus="mystery",
      cam=dict(z=(1.0, 1.6), c0=(640, 360), c1=(170, 360)), amb=AMB_DAY),
    B(s_map, "The Spire is two kilometers away. Between you and it, rooftops. And a lot of water.", amb=AMB_DAY, mus="hope",
      chapter="The raft", hud=None, cam=td_cam(0.75, 0.29, YOUC, (2000, 1500)), sfx=[(0.6, "riser", dict(dur=3, g=0.15))]),
    B(s_build_carry, "You can't swim it. So you build.", sfx=[(0.2, "steps", dict(dur=3, rate=2, g=0.3))]),
    B(s_build_parts, ["Doors, from the empty apartments.", "Plastic barrels, from the hut.", "Rope, from the elevator shaft."],
      sfx=[("v0+0.3", "woodthud", dict(g=0.4)), ("v1+0.3", "thump", dict(g=0.35, f=90)), ("v2+0.3", "knock", dict(g=0.3))]),
    B(s_raft_done, "By evening, you have a raft. It's ugly. But it floats.",
      sfx=[("v+0.2", "knock", dict(g=0.35, seed=7)), ("v+0.5", "knock", dict(g=0.35, seed=8))], cam=dict(z=(1.0, 1.1), c0=(760, 400))),
    B(s_unimpressed, "Radar is not impressed.", min=3.2, cam=dict(z=(1.0, 1.06)), sfx=[("v+1.0", "whimper", dict(g=0.12))]),
    B(s_lower, "You lower it from a window on floor five. It sits on the water like it belongs there.",
      cam=dict(z=(1.0, 1.4), c0=(640, 400), c1=(780, 500)), sfx=[(0.1, "splash", dict(size=0.8, g=0.5))]),
    B(s_test_raft, "You climb down the rope and test it with your weight. It holds. Barely.", cam=dict(z=(1.3, 1.7), c0=(760, 480), c1=(790, 500)),
      sfx=[(1.9, "woodthud", dict(g=0.5)), (2.0, "splash", dict(size=0.4, g=0.35))]),
    B(s_sundown, "But building it took too long. The sun is already going down.", mus="tension", amb=AMB_NIGHT),
    B(s_dark_td, "Crossing the water in the dark means crossing it with them.", cam=td_cam(1.2, 0.85, YOUC),
      sfx=[(0.5, "eyes", dict(g=0.45))]),
    B(s_wait, "So you light the fire again. And you wait for morning.", amb=AMB_FIRE, mus="night"),
    # ---- THE RAIN ----
    B(s_rain_starts, "At eleven o'clock, it starts to rain.", amb=AMB_STORM, mus="dread", chapter="The rain",
      hud=dict(water=4, flares=3, clock="11:02 PM"), sfx=[("v+2.6", "thunder", dict(g=0.6))]),
    B(s_fire_out, "The fire hisses. Smokes. And goes out.", amb=AMB_STORM,
      sfx=[("v0", "static", dict(dur=1.4, g=0.15)), ("v1", "crackle", dict(dur=2, g=0.2, rate=20))]),
    B(s_dark_rise, "Everything goes dark. And the eyes begin to rise.", cam=dict(z=(1.0, 1.25), c0=(640, 460)),
      sfx=[(0.3, "eyes", dict(g=0.55)), (0.3, "riser", dict(dur=3.5, g=0.3))]),
    B(s_strike, "You strike your first flare.", min=3.6, flare_pulse="v+1.0",
      sfx=[("v+0.75", "ignite", dict(g=0.7)), ("v+1.0", "hiss", dict(dur=2.6, g=0.5))], flash=["v+1.0"]),
    B(s_flare_push, "Bright red light. The eyes drop away from the walls. For now.", hud=dict(water=4, flares=2, clock="11:03 PM"),
      sfx=[(0.0, "hiss", dict(dur=7, g=0.4, seed=4))], mus="tension"),
    B(s_flare_hold, "A road flare burns for about fifteen minutes.", sfx=[(0.0, "hiss", dict(dur=5, g=0.35, seed=5))],
      hud=dict(water=4, flares=2, clock="11:41 PM")),
    B(s_door_growl, "Radar is growling at the roof door. Not at the water. At the door.",
      sfx=[(0.0, "hiss", dict(dur=7, g=0.3, seed=6)), (0.3, "growl", dict(dur=5, g=0.45))]),
    B(s_stair_dark, "Inside the building, there's no light at all. And the stairs go all the way down to the water.",
      amb=AMB_STAIR, cam=dict(z=(1.0, 1.0), c0=(640, 360), c1=(640, 700), free=True), hud=None,
      sfx=[(1.0, "eyes", dict(g=0.4)), (2.0, "steps", dict(dur=4, rate=1.3, kind="wet", g=0.3))]),
    B(s_rule4, "Rule four. In the dark... they climb.", plate=("RULE 4", "IN THE DARK, THEY CLIMB"), cam=dict(z=(1.0, 1.0), c0=(640, 700), free=True),
      sfx=[(0.05, "impact", dict(g=0.55, size=0.8))]),
    B(s_barricade, ["You slam the door shut.", "Then you drag the drum against it."], amb=AMB_STORM, mus="panic",
      hud=dict(water=4, flares=2, clock="11:58 PM"),
      sfx=[("v0+0.6", "slam", dict(g=0.6)), ("v1+0.3", "steps", dict(dur=1.4, rate=3, g=0.3)), ("ve+0.2", "bang", dict(g=0.55)),
           ("ve+0.9", "bang", dict(g=0.6))], shake=[("v0+0.6", 6, 0.4), ("ve+0.2", 4, 0.3), ("ve+0.9", 4, 0.3)]),
    B(s_drum_slide, ["Something on the other side pushes back.", "The drum slides an inch.", "Then another."], amb=AMB_STORM,
      sfx=[("v0+0.5", "bang", dict(g=0.5)), ("v1+0.1", "bang", dict(g=0.55)), ("v1+0.15", "whoosh", dict(g=0.3, dur=0.3, lo=100, hi=500)),
           ("v2+0.1", "bang", dict(g=0.6)), ("v2+0.15", "whoosh", dict(g=0.3, dur=0.3, lo=100, hi=500))], shake=[("v1+0.1", 4, 0.3), ("v2+0.1", 5, 0.3)]),
    B(s_bell_storm, "And the bell starts ringing again.", amb=AMB_STORM, hud=None,
      sfx=[("v+1.0", "bell", dict(g=0.5)), ("v+3.2", "bell", dict(g=0.55)), (0.4, "thunder", dict(g=0.5))], min=5),
    # ---- THE JUMP ----
    B(s_jump3, "The water jumps again. Floor five.", chapter="The jump", hud=dict(water=5, flares=2),
      sfx=[("v+0", "surge", dict(dur=1.9, g=0.85)), ("v+1.22", "impact", dict(g=0.65))], shake=[("v+1.2", 8, 0.8)]),
    B(s_dying, "Your flare is dying. The door is shaking.",
      sfx=[(0.2, "bang", dict(g=0.5)), (1.1, "bang", dict(g=0.55)), (1.9, "bang", dict(g=0.6)), (2.6, "bang", dict(g=0.6)),
           (0.0, "hiss", dict(dur=5, g=0.25, seed=7))], shake=[(1.9, 3, 0.3), (2.6, 3, 0.3)]),
    B(s_raft_below, "And the raft... the raft rose with the water. It's right below the edge of the roof.",
      cam=dict(z=(1.0, 1.5), c0=(640, 380), c1=(780, 420))),
    B(s_look_dog, ["Radar looks at you.", "You look at the water."], cam=dict(z=(1.1, 1.25), c0=(620, 460)), sfx=[(0.2, "whimper", dict(g=0.2))]),
    B(s_face_fear, "One floor down. One jump.", cam=dict(z=(1.0, 1.12)), sfx=[(0.0, "heart", dict(dur=4, bpm=110, g=0.6))]),
    B(s_leap, ["You hold Radar tight.", "And you jump."], cam=dict(z=(1.3, 1.5), c0=(760, 400), c1=(780, 440)),
      sfx=[("v1", "whoosh", dict(g=0.5, dur=0.8)), ("v1+0.8", "woodthud", dict(g=0.75)), ("v1+0.8", "splash", dict(size=1.0, g=0.6))],
      shake=[("v1+0.8", 10, 0.5)]),
    B(s_raft_flare, ["You land hard.", "You strike your second flare, and jam it into the front of the raft."], hud=dict(water=5, flares=1),
      flare_pulse="v1+0.6", sfx=[("v1+0.2", "ignite", dict(g=0.7)), ("v1+0.5", "hiss", dict(dur=4, g=0.4))], flash=["v1+0.45"]),
    B(s_paddle_td, "And you paddle. Away from the building. Into the dark.", cam=td_cam(1.0, 0.9, (YOUC[0] + 300, YOUC[1] - 80), (YOUC[0] + 600, YOUC[1] - 220)),
      sfx=[(0.3, "paddle", dict(g=0.4, seed=1)), (1.5, "paddle", dict(g=0.4, seed=2)), (2.7, "paddle", dict(g=0.4, seed=3)),
           (3.9, "paddle", dict(g=0.4, seed=4)), (5.1, "paddle", dict(g=0.4, seed=5))]),
    B(s_edge_eyes, "The eyes follow the edge of the light. Close enough to touch.", cam=td_cam(1.6, 1.8, (YOUC[0] + 600, YOUC[1] - 220)),
      sfx=[(0.3, "eyes", dict(g=0.35)), (0.5, "paddle", dict(g=0.35, seed=8)), (1.9, "paddle", dict(g=0.35, seed=9))]),
    B(s_roof_taken, ["Behind you, the roof door bursts open.", "Red eyes fill the roof. Right where you were standing."],
      cam=dict(z=(1.6, 1.3), c0=(640, 420)), sfx=[("v0+1.0", "slam", dict(g=0.5)), ("v1", "eyes", dict(g=0.5))]),
    # ---- THE SPIRE ----
    B(s_spire_ahead, "Ahead of you, the Spire's searchlight sweeps slowly across the city.", mus="mystery", chapter="The Spire",
      hud=None, cam=dict(z=(1.0, 1.15), c0=(640, 360), c1=(820, 340))),
    B(s_raft_radio, [("RADIO", "...We see your flare.")], lead=0.8, sfx=[(0.3, "click", dict(g=0.4)), (0.3, "static", dict(dur=3, g=0.12))]),
    B(s_raft_radio, [("RADIO", "Hello there... The one with the dog.")], lead=0.4, cam=dict(z=(1.1, 1.3)),
      sfx=[(0.0, "static", dict(dur=4, g=0.12)), ("ve+0.3", "click", dict(g=0.4))]),
    B(s_face_stunned, "Nobody out there should know about Radar.", cam=dict(z=(1.0, 1.1)), mus="dread"),
    B(s_beam_on_you, "The searchlight swings around... and stops on you.", sfx=[(0.3, "riser", dict(dur=2.4, g=0.35)), ("ve+0.2", "sting", dict(g=0.3, chord=[110, 155.6, 220]))]),
    B(s_goes_out, "Then it goes out.", min=3.6, sfx=[(0.6, "impact", dict(g=0.6, size=1.2)), (0.62, "click", dict(g=0.5))], mus="silence"),
    B(s_one_left, "One flare left. Two kilometers to go.", hud=dict(water=5, flares=1), cam=td_cam(1.3, 0.8, (YOUC[0] + 700, YOUC[1] - 260)),
      sfx=[(0.2, "eyes", dict(g=0.5)), (0.5, "heart", dict(dur=4, bpm=70, g=0.4))], fadeout=0.8, mus="dread"),
    B(s_end, "Episode two. Don't swim after dark.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=196))], fadeout=1.0, cap=False),
]

# ---------------- thumbnails ----------------
def thumb1(c):
    t = 2.0
    sky(c, t, "storm")
    gy, fh = 900, 95
    wy = wl_y(gy, fh, 4.6)
    far_city(c, t, wy, "storm", spire_x=1150, beam=True, beam_ang=PI * 0.7, spire_scale=0.6)
    top = building(c, 300, 560, gy, 6, fh, "storm", numbers=True, seed=1, num_x=360)
    water(c, t, wy, "storm", refl=((640, FLARE, 1.0, 180),), seed=4)
    for i, x in enumerate(range(60, 1260, 75)):
        if abs(x - 640) < 170: continue
        under_eyes(c, x, wy + 50 + (i % 3) * 55, 24, t, 1.0, i, 0.5)
    glow(c, 640, top - 160, 520, FLARE, 0.35)
    hero(c, 640, top, 190, HOLDUP, 1, t, flare="lit")
    dog(c, 760, top, 80, 1, t, "growl")
    vignette(c, 0.6)
    text(c, "ONE FLOOR", 320, 150, 82, WHITE, 1.0)
    text(c, "A NIGHT", 320, 245, 82, GOLD, 1.0)

def thumb2(c):
    t = 1.0
    class Kx: pass
    K = Kx(); cx, cy = 2400, 1600; z = 1.15
    K.view = (cx - W / (2 * z), cy - H / (2 * z), cx + W / (2 * z), cy + H / (2 * z))
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    eyes = [(cx + rr * math.cos(a), cy + rr * math.sin(a)) for rr in (170, 280) for a in [i * 0.62 + rr for i in range(10)]]
    city_td(c, t, K.view, 4.5, "storm", lights=[(cx, cy, 170, FLARE, 0.65)], eyes=eyes, eye_k=1.0, spire_beam=False, eye_s=17)
    raft_td(c, cx, cy, 0.7, -0.4)
    td(c, cx - 8, cy, 11, -0.4, 0, rim=GOLD, pack=True); td_dog(c, cx + 22, cy + 14, 7, -0.4, t)
    flare_fx(c, cx + 35, cy - 24, 7, t, 1, 1.0)
    c.restore()
    vignette(c, 0.7)
    text(c, "DON'T LET IT", W / 2, 110, 80, WHITE, 1.0)
    text(c, "GO OUT", W / 2, 200, 80, FLARE, 1.0)

def thumb3(c):
    t = 0.3
    clock_set(c, t, "night", 1.0, hour=12.0, wl_y_=560, eyes=1.0)
    g = 0
    building(c, 760, 360, 900, 6, 80, "night", numbers=True, seed=3)
    water(c, t, 560, "night", refl=((470, GOLD, 0.6, 140),), seed=8)
    for i, x in enumerate(range(700, 1250, 70)): under_eyes(c, x, 610 + (i % 2) * 40, 14, t, 1.0, i, 0.5)
    vignette(c, 0.55)
    text(c, "12:00 =", 960, 150, 84, WHITE, 1.0)
    text(c, "+1 FLOOR", 960, 250, 84, RED, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Episode 1 — YouTube package

## Title (pick one; test the others with Test & Compare on the thumbnail)
1. The Water Rises One Floor Every Night (38 chars)  ← recommended
2. What If The Water Rose One Floor Every Night?
3. Never Go In The Water After Dark

Playlist: **The Waterline | Episode 1**

## Description
Every midnight, the clock tower bell rings twelve times, and the flooded city's water rises exactly one floor.

You wake up on the roof of a six-floor building with no memory of climbing up. The streets are gone. Something with red eyes lives in the dark water, and it only comes up where the light doesn't reach. You have a radio that keeps repeating one message, a scruffy dog named Radar, and three road flares.

Would you have left the roof? Tell us in the comments.

Chapters
{ch}

Next: Episode 2, Don't Swim After Dark.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, what if the water rose, flood survival, survival story animated, stick figure animation, dark survival story, animated horror story, the waterline, rooftop survival, red eyes, stickman series

## Pinned comment
The rules so far: 1) never go in the water, 2) light keeps them under, 3) every midnight it rises, 4) in the dark they climb. Who do you think is talking on the radio, and how do they know about Radar?

## Thumbnails (in this folder)
- thumb1: hero with lit flare on the roof, floor numbers, red eyes in the water. Text "ONE FLOOR / A NIGHT". Recommended main.
- thumb2: top-down raft in a tiny circle of flare light, rings of red eyes. Text "DON'T LET IT / GO OUT".
- thumb3: clock tower at midnight, building with numbers, eyes. Text "12:00 = / +1 FLOOR".
Run all three in Test & Compare (YouTube picks by watch-time share).

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation; AI-assisted script and voice for a fictional narrator are not covered).
- Made for kids: No (dark themes; non-graphic).
- Captions are burned in; also upload the .srt in this folder as English subtitles.
- All music and sound effects are synthesized in the pipeline (original, no third-party tracks), so no Content ID claims are expected.
- End screen: last ~14 s have two empty frames (left: Episode 2 / playlist, right: Subscribe or best video).
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
