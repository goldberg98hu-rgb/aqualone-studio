# THE WATERLINE - Season 3, Episode 14: "The Keeper"
from common import *
from core import B
from ep05 import vane, june, VANE_RIM, JUNE_RIM
from ep09 import s_june_close, SODIUM
from ep10 import SEPIA
from ep11 import bubbles_up, rays
from ep12 import edmund, s_ed_close, s_vane_house, ED_RIM
from ep13 import (sea_eyes, sea_one, waves, lighthouse, keeper_room, lamp_room, beam_sea, breakwater, s_stairs_down, cross,
                  SEA_G, SEA_RIM, SEA_FILL, AMB_SEA, AMB_IN)

EP = dict(num=14, file="WL14_The_Keeper", title="She Lived In The Sea For Three Weeks", card="THE KEEPER")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "VANE": ("am_onyx", 0.9, "narrator", "VANE"),
          "EDMUND": ("bm_daniel", 0.84, "narrator", "EDMUND"), "MAREN": ("bf_lily", 0.9, "narrator", "MAREN"),
          "LILY_R": ("af_sky", 0.95, "radio", "LILY (PHONE)"), "SEA": ("af_sky", 0.8, "far", None)}
AMB_UNDER = dict(deep=0.9, water=0.0, wind=0.0, room=0.0)

def maren(c, x, gy, s, pose, face=1, t=0.0, a=1.0):
    j = fig(c, x, gy, s, pose, face, rim=SEA_RIM, rimw=1.1, alpha=a)
    hx, hy = j["head"]; r = j["r"]
    c.set_source_rgba(0.06, 0.1, 0.1, a)
    c.move_to(hx - face * r * 0.9, hy - r * 0.6)
    c.curve_to(hx - face * r * 1.5, hy + r * 0.2, hx - face * r * 1.3, hy + r * 1.8, hx - face * r * 1.0, hy + r * 2.4)
    c.line_to(hx - face * r * 0.5, hy + r * 1.6); c.curve_to(hx - face * r * 0.6, hy + r * 0.6, hx, hy - r * 0.2, hx + face * r * 0.6, hy - r * 0.9)
    c.close_path(); c.fill()
    for k in range(3):
        dx = hx + (k - 1) * r * 0.6; dy = hy + r * 2.6 + ((t * 80 + k * 40) % 120)
        if dy < gy: c.set_source_rgba(0.6, 0.9, 0.85, 0.5 * a); c.arc(dx, dy, 3, 0, 2 * PI); c.fill()
    glow(c, hx, hy, r * 3, SEA_G, 0.12 * a)
    return j

def s_knock(c, t, d, K): s_stairs_down(c, t, d, K)

def door_open(c, t, k):
    c.set_source_rgb(0.05, 0.05, 0.07); c.paint()
    sky_w = 260 * k
    c.save(); c.rectangle(640 - sky_w / 2, 120, sky_w, 560); c.clip()
    sky(c, t, "night", moon_xy=(700, 200)); water(c, t, 520, "night", seed=170)
    maren(c, 640, 680, 360, breathe(STAND, t), -1, t)
    c.restore()
    c.set_source_rgb(0.25, 0.3, 0.35); c.rectangle(640 - 130 - (1 - k) * 0, 120, 130 - sky_w / 2, 560); c.fill()
    c.rectangle(640 + sky_w / 2, 120, 130 - sky_w / 2, 560); c.fill()
    vane(c, 300, 760, 420, P(a1=(1.4, 0.3), a2=(0.2, 0.2)), 1, t)
    glow(c, 380, 520, 200, SODIUM, 0.4); c.set_source_rgba(1, 0.8, 0.45, 1); c.rectangle(370, 500, 22, 32); c.fill()

def s_door(c, t, d, K): door_open(c, t, ease(seg(t, 0.6, 2.2)))
def s_door_open(c, t, d, K): door_open(c, t, 1.0)

def s_maren_close(c, t, d, K, look=(-0.4, 0.0)):
    c.set_source_rgb(0.12, 0.14, 0.16); c.paint()
    glow(c, 640, 360, 500, SEA_G, 0.12)
    face_close(c, t, x=640, look=look, light="moon", rimcol=SEA_RIM, blink_at=(2.3, 5.0), wet=1.0)
    x, y, r = 640, 420, 190
    c.set_source_rgba(0.06, 0.1, 0.1, 1)
    c.move_to(x - r * 1.05, y - r * 0.2); c.curve_to(x - r * 1.4, y + r * 0.8, x - r * 1.3, y + r * 1.8, x - r * 1.1, y + r * 2.2)
    c.line_to(x - r * 0.7, y + r * 1.4); c.curve_to(x - r * 0.9, y + r * 0.5, x - r * 0.6, y - r * 0.7, x + r * 0.2, y - r * 1.05)
    c.curve_to(x - r * 0.6, y - r * 1.2, x - r * 1.0, y - r * 0.8, x - r * 1.05, y - r * 0.2); c.fill()
    for k in range(5):
        dy = (t * 60 + k * 70) % 300
        c.set_source_rgba(0.6, 0.9, 0.85, 0.5); c.arc(x - r * 1.0 + k * 8, y + r * 1.2 + dy, 4, 0, 2 * PI); c.fill()

def s_maren_room(c, t, d, K):
    keeper_room(c, t, people=False)
    maren(c, 640, 640, 230, SIT, -1, t)
    hero(c, 300, 640, 220, breathe(STAND, t), 1, t); june(c, 180, 640, 205, STAND, 1, t, tablet=False)
    vane(c, 960, 640, 220, STAND, -1, t); edmund(c, 1080, 640, 190, P(lean=0.2), -1, t); dog(c, 520, 640, 70, 1, t, "sit")

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 3  /  EPISODE 2", name=EP["card"])

def s_th_maren(c, t, d, K):
    c.set_source_rgb(0.02, 0.02, 0.09); c.paint()
    glow(c, 640, 430, 420, (0.3, 0.5, 1.0), 0.35)
    maren(c, 600, 700, 340, breathe(STAND, t), 1, t)
    tint(c, (0.2, 0.35, 1.0), 0.4)
    text(c, "9°C", 1030, 220, 96, (0.6, 0.75, 1), fade(t, 0.3, d, 0.4, 0.3), spacing=2)
    text(c, "COLDER THAN THE SEA", 1030, 290, 22, (0.6, 0.75, 1), fade(t, 1.0, d, 0.4, 0.3), shadow=False, spacing=3)

def storm_flash(c, t, d, rows=0.0):
    sky(c, t, "storm", moon_xy=None)
    wy = 470
    water(c, t, wy, "storm", seed=171, calm=2.5)
    waves(c, t, wy, amp=24, a=0.4, speed=3)
    c.set_source_rgb(0.3, 0.3, 0.32)
    c.move_to(-20, 640); c.line_to(1300, 520); c.line_to(1300, 760); c.line_to(-20, 760); c.close_path(); c.fill()
    edmund(c, 700, 580, 200, P(a1=(2.6, 0.3), a2=(0.2, 0.2)), 1, t, blanket=False)
    glow(c, 735, 410, 160, SODIUM, 0.5); c.set_source_rgba(1, 0.8, 0.45, 1); c.rectangle(728, 396, 16, 24); c.fill()
    for i in range(14):
        u = clamp(rows * 1.6 - i * 0.07)
        if u <= 0: continue
        x = 60 + i * 90
        sea_one(c, x, wy + 160 - 120 * u, 150, STAND, 1, t, a=u)
    water(c, t, wy + 40, "storm", seed=172, alpha=0.5)
    rain(c, t, 1.3, 0.4)
    if (t % 2.7) < 0.1: tint(c, (0.8, 0.85, 1), 0.3)
    tint(c, SEPIA, 0.3); vignette(c, 0.5)
    text(c, "50 YEARS AGO", 640, 80, 30, WHITE, fade(t, 0.3, d, 0.4, 0.4), spacing=5)

def s_storm(c, t, d, K): storm_flash(c, t, d, rows=0.0)
def s_storm_rows(c, t, d, K): storm_flash(c, t, d, rows=seg(t, 0.4, d))

def gaps_beam(c, t, d, gap_k=1.0):
    beam_sea(c, t, d, rows=1.0, ang0=-0.05, ang1=0.05)
    c.save()
    for (gx, gw) in ((380, 140), (760, 200), (980, 110)):
        g = cairo.LinearGradient(0, 330, 0, H)
        g.add_color_stop_rgba(0, 0.03, 0.03, 0.05, 0.0); g.add_color_stop_rgba(0.15, 0.03, 0.03, 0.05, 0.9 * gap_k); g.add_color_stop_rgba(1, 0.03, 0.03, 0.05, 0.9 * gap_k)
        c.set_source(g); c.move_to(gx, 340); c.line_to(gx + gw * 0.3, 340); c.line_to(gx + gw, H); c.line_to(gx - gw * 0.5, H); c.close_path(); c.fill()
    c.restore()

def s_gaps(c, t, d, K): gaps_beam(c, t, d, seg(t, 0.3, 1.5))

def tide_chart(c, t, d):
    c.set_source_rgb(0.88, 0.86, 0.78); c.paint()
    c.set_source_rgba(0.3, 0.4, 0.5, 0.3); c.set_line_width(1)
    for x in range(80, 1220, 60): c.move_to(x, 120); c.line_to(x, 620)
    for y in range(120, 621, 50): c.move_to(80, y); c.line_to(1200, y)
    c.stroke()
    text(c, "SALTMARSH  /  TIDE TABLE", 640, 80, 28, (0.2, 0.25, 0.35), 1.0, shadow=False, spacing=3)
    k = seg(t, 0.2, d - 0.5)
    c.set_source_rgba(0.15, 0.35, 0.6, 1); c.set_line_width(5)
    n = int(120 * k)
    for i in range(n):
        x = 80 + i * (1120 / 120.0)
        amp = 120 + 110 * (i / 120.0)
        y = 370 - amp * math.sin(i * 0.33)
        (c.move_to if i == 0 else c.line_to)(x, y)
    c.stroke()
    if k > 0.95:
        c.set_source_rgba(0.8, 0.15, 0.1, 1); c.set_line_width(4); c.arc(1150, 140, 36, 0, 2 * PI); c.stroke()
        text(c, "SPRING TIDE  /  3 NIGHTS", 980, 210, 24, (0.7, 0.12, 0.08), 1.0, shadow=False, spacing=2)

def s_tide(c, t, d, K): tide_chart(c, t, d)

def sea_floor(c, t, d, walk_k=0.0, tide_eyes=0.0, rows=1.0, maren_on=True, you_on=True):
    c.set_source_rgb(0.02, 0.07, 0.09); c.paint()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0.1, 0.3, 0.32, 0.6); g.add_color_stop_rgba(1, 0.0, 0.02, 0.03, 0.0)
    c.set_source(g); c.paint()
    rays(c, t, 5, 0.05)
    c.set_source_rgb(0.08, 0.12, 0.12); c.rectangle(-20, 600, W + 40, 200); c.fill()
    for i in range(5):
        ax = 80 + i * 280
        c.set_source_rgb(0.12, 0.17, 0.17)
        c.rectangle(ax, 300, 40, 300); c.fill(); c.rectangle(ax + 180, 300, 40, 300); c.fill()
        c.arc(ax + 110, 300, 110, PI, 2 * PI); c.set_line_width(40); c.stroke()
    if tide_eyes > 0:
        c.set_source_rgba(0.0, 0.02, 0.03, 0.8 * tide_eyes); c.rectangle(-20, -20, W + 40, 240); c.fill()
        sea_eyes(c, 640, 120, 90, t, tide_eyes, 777)
    for i in range(9):
        if rows <= 0: break
        x = 140 + i * 140
        if i in (3, 6): continue
        sea_one(c, x, 610, 200, STAND, -1 if x < 640 else 1, t, a=0.8 * rows)
    for k in range(7):
        kx = 60 + k * 190
        c.set_source_rgba(0.15, 0.35, 0.25, 0.8); c.set_line_width(8)
        c.move_to(kx, 620)
        for q in range(8): c.line_to(kx + 15 * math.sin(t * 1.2 + q * 0.8 + k), 620 - q * 30)
        c.stroke()
    if maren_on:
        maren(c, lerp(300, 620, walk_k), 640, 220, walk(t * 0.7), 1, t)
    if you_on:
        hero(c, lerp(180, 500, walk_k), 640, 230, walk(t * 0.7), 1, t)
    bubbles_up(c, t, 20, 40)

def s_dive(c, t, d, K):
    c.set_source_rgb(0.05, 0.12, 0.15); c.paint()
    rays(c, t, 4, 0.08)
    k = seg(t, 0.0, d)
    hero(c, 560, lerp(200, 600, k), 220, SWIM, 1, t, rot=PI / 2 * 0.9)
    maren(c, 760, lerp(120, 520, k), 210, P(a1=(2.6, 0.2), a2=(2.4, 0.3)), 1, t)
    bubbles_up(c, t, 30, 90, 0.35)

def s_floor(c, t, d, K): sea_floor(c, t, d, walk_k=seg(t, 0.0, d) * 0.5)
def s_floor_rows(c, t, d, K): sea_floor(c, t, d, walk_k=0.5)
def s_floor_tide(c, t, d, K): sea_floor(c, t, d, walk_k=0.5, tide_eyes=seg(t, 0.5, d))

def s_lily_phone(c, t, d, K):
    c.set_source_rgb(0.3, 0.3, 0.33); c.paint()
    glow(c, 640, 360, 400, (1, 0.9, 0.6), 0.15)
    c.set_source_rgb(0.08, 0.08, 0.1); c.rectangle(520, 140, 240, 440); c.fill()
    c.set_source_rgb(0.95, 0.85, 0.4); c.rectangle(536, 170, 208, 360); c.fill()
    text(c, "LILY", 640, 300, 40, (0.2, 0.15, 0.05), 1.0, shadow=False, spacing=4)
    talk = 1.0 if K.vs(0) <= t <= K.vend() else 0.0
    for k in range(3):
        c.set_source_rgba(0.2, 0.15, 0.05, 0.6 * talk); c.arc(640, 400, 20 + k * 16 + 6 * math.sin(t * 9), 0.6, PI - 0.6); c.set_line_width(3); c.stroke()

def s_sea_turn(c, t, d, K):
    beam_sea(c, t, d, rows=1.0, ang0=0.0, ang1=0.0)
    glow(c, 640, 100, 300, SEA_G, 0.15 * seg(t, 0.4, d))

def s_end(c, t, d, K):
    end_card(c, t, d, "WOULD YOU BECOME THE KEEPER?", "NEXT: EPISODE 15", "SPRING TIDE")

BEATS = [
    # ---- COLD OPEN ----
    B(s_knock, "One knock on the lighthouse door. Then nothing.", fadein=0.6, mus="dread", amb=AMB_IN, chapter="The knock",
      hud=dict(tide="+4.2 M", clock="12:01 AM"), sfx=[(0.5, "knock", dict(g=0.6))]),
    B(s_knock, "Vane takes the lantern and goes down the stairs. Nobody stops him.", sfx=[(0.6, "steps", dict(dur=4, rate=1.4, kind="metal", g=0.3))]),
    B(s_knock, "Wet footprints come up out of the sea, up the stone steps, and stop at the door.", cam=dict(z=(1.0, 1.1))),
    B(s_door, "He opens the door.", sfx=[(0.6, "click", dict(g=0.3)), (0.9, "whoosh", dict(dur=1.2, g=0.2))], amb=AMB_SEA),
    B(s_door_open, "A woman. Barefoot. Soaking wet. Her hair full of seaweed. And around her, a pale green edge.", mus="mystery"),
    B(s_maren_close, [("MAREN", "Hello, Mister Vane. You're late. About fifty years late.")], lead=0.6, min=4.0),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=110))]),
    # ---- MAREN ----
    B(s_maren_room, "Maren Holt sits by the cold stove and drips on the floor.", chapter="Maren", mus="mystery", amb=AMB_IN, fadein=0.4,
      hud=dict(tide="+3.6 M", clock="12:20 AM")),
    B(s_maren_room, "Radar sniffs her bare feet. Then he lies down next to her, the way he did for Lily. The way he did for Nell.", cam=dict(z=(1.05, 1.15), c0=(580, 500))),
    B(s_ed_close, [("EDMUND", "Maren. You were nineteen.")], lead=0.6, min=3.2),
    B(s_maren_close, [("MAREN", "I was nineteen. You gave me a key and a logbook and said you'd come back in a year.")], lead=0.4),
    B(s_maren_close, [("MAREN", "That was fifty years ago.")], lead=0.6, min=3.2),
    B(s_ed_close, [("EDMUND", "...I know.")], lead=0.8, min=3.0, mus="tender"),
    B(s_ed_close, [("EDMUND", "Why didn't you leave? You could have left any time.")], lead=0.4),
    B(s_maren_close, [("MAREN", "Because you told me not to. And because they asked me to stay.")], lead=0.4),
    B(s_th_maren, "June points the thermal camera at her. Nine degrees. Colder than you ever were. Colder than the sea.", mus="dread",
      sfx=[(0.4, "heart", dict(dur=4, bpm=44, g=0.35))]),
    B(s_maren_room, "She hasn't eaten in three weeks. She doesn't need to anymore."),
    B(s_maren_close, [("MAREN", "On day twenty-six I stopped writing and walked into the water. I wanted to understand them.")], lead=0.4),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(0.3, 0.0)), [("MAREN", "They let me in. The same way the lake let you in.")], lead=0.5),
    B(s_maren_room, "She's looking at you when she says it. She knows exactly what you are.", cam=dict(z=(1.0, 1.15), c0=(400, 460))),
    B(s_june_close, [("JUNE", "Then tell us what they are. Edmund says they were never people.")], lead=0.4),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(-0.2, 0.1)), [("MAREN", "He's right. They're older than people. Older than towns. They don't even have names.")], lead=0.4),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(-0.2, 0.1)), [("MAREN", "They're what stands between the land and the sea. They always have been.")], lead=0.4),
    # ---- THE DEAL ----
    B(s_storm, "Fifty years ago, a storm hit Saltmarsh. The old wall broke in two places.", chapter="The deal", mus="dread",
      amb=dict(rain=0.8, wind=0.7, water=0.6, room=0.0, deep=0.0), sfx=[(0.4, "thunder", dict(g=0.35)), (2.7, "thunder", dict(g=0.3))]),
    B(s_storm, "A young engineer walked out onto the breakwater with a lantern. Alone."),
    B(s_storm_rows, "And he asked the sea for help.", sfx=[(0.6, "surge", dict(dur=4, g=0.4)), (1.2, "eyes", dict(g=0.4))]),
    B(s_storm_rows, "They stood up out of the water. Hundreds of them. And they stood in front of the town.", mus="hope"),
    B(s_storm_rows, "He promised them the light would never go out. He promised them a keeper who would never leave."),
    B(s_storm, "And then he went home. And he never came back.", min=4.0, mus="tender"),
    B(s_ed_close, [("EDMUND", "They asked for two things. A light, every night, so they'd know we were still here.")], lead=0.4, amb=AMB_IN, mus="tender"),
    B(s_ed_close, [("EDMUND", "And a keeper. Someone who would listen to them. Talk to them. Never leave them alone.")], lead=0.4),
    B(s_maren_close, [("MAREN", "That was me. For fifty years. And then, a month ago, they started to disappear.")], lead=0.4),
    B(s_maren_close, "Rule three.", plate=("SEA RULE 3", "THE KEEPER MUST LISTEN", "rule", 3.6), min=4.4),
    # ---- THE GAPS ----
    B(s_gaps, "At dawn, Maren takes you up to the lamp. And shows you the rows.", chapter="The gaps", mus="mystery", amb=AMB_SEA,
      hud=dict(tide="+0.6 M", clock="5:50 AM")),
    B(s_gaps, "There are gaps in them now. Holes, where there used to be shoulders touching.", cam=dict(z=(1.0, 1.15))),
    B(s_gaps, "Maren counts them every morning. Four hundred and twelve, she says. When she started, there were over a thousand.", cam=dict(z=(1.15, 1.2))),
    B(s_june_close, [("JUNE", "How many does it take to hold the wall?"), ("MAREN", "All of them.")], lead=0.4, amb=AMB_IN),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(0.5, 0.0)), [("MAREN", "Every big tide, the sea takes a few of them. They don't come back.")], lead=0.4, amb=AMB_IN),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(0.5, 0.0)), [("MAREN", "That's what the knocking was. They weren't asking to come in. They were asking for help.")], lead=0.4),
    B(s_tide, [("JUNE", "Spring tide is in three nights. The biggest tide of the year.")], lead=0.4, mus="tension"),
    B(s_tide, [("JUNE", "If those gaps open up... the sea comes straight through. Into the wall.")], lead=0.4),
    B(s_vane_house, [("VANE", "And forty-one towns after it.")], lead=0.5, min=3.2),
    # ---- DOWN ----
    B(s_maren_room, [("MAREN", "Come with me. Underneath. You should see it for yourself.")], lead=0.4, chapter="Gate one", mus="mystery", amb=AMB_IN),
    B(s_june_close, [("JUNE", "Absolutely not. You just got warm.")], lead=0.4),
    B(s_maren_room, "But you already know you're going. So does Radar. He lies down by the door and puts his head on his paws.", cam=dict(z=(1.0, 1.1), c0=(500, 460))),
    B(s_dive, "Off the end of the breakwater, into the grey morning sea.", amb=AMB_UNDER, sfx=[(0.3, "splash", dict(g=0.4)), (0.5, "bubbles", dict(dur=3, g=0.35))]),
    B(s_dive, "The sea is colder than the lake. Heavier. And it is not quiet. It hums.", sfx=[(0.6, "sting", dict(g=0.12, dur=5))]),
    B(s_floor, "And on the sea floor, under Saltmarsh, there's a gate."),
    B(s_floor, "Stone arches. Older than the town. Older than anything with a name.", cam=dict(z=(1.0, 1.12))),
    B(s_floor, "No fish come near the arches. Nothing does.", cam=dict(z=(1.12, 1.18))),
    B(s_floor_rows, "And in every arch, one of them. Standing. Holding.", mus="dread", sfx=[(0.5, "eyes", dict(g=0.3))]),
    B(s_floor_rows, "Some arches are empty.", min=3.4),
    B(s_floor_rows, "Maren puts her hand on one of them. It leans its head against her palm. Like a tired horse.", mus="tender"),
    B(s_floor_rows, "Then it looks at you. Then up at the surface. Then at you again.", sfx=[(0.6, "eyes", dict(g=0.2))]),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(0.2, 0.0)), [("MAREN", "This is gate one. It isn't something Edmund built. It's something Edmund found.")], lead=0.4),
    B(s_floor_tide, "And far out, past the last arch, the water goes dark. Darker than water should be.", mus="dread"),
    B(s_floor_tide, "Two green eyes, as big as houses, open in the dark.", min=4.0, sfx=[(0.6, "braam", dict(g=0.5, dur=5)), (0.8, "eyes", dict(g=0.5))], shake=[(0.8, 5, 1.0)]),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(0.5, -0.1)), [("MAREN", "The tide. The sea's own will. It wants the land back. It always has.")], lead=0.4),
    B(s_floor_tide, "It doesn't come any closer. It doesn't need to. It's patient. It's the sea."),
    B(s_floor_tide, [("SEA", "Keeper. Keeper. Keeper.")], lead=0.5, sfx=[(0.3, "eyes", dict(g=0.3))]),
    # ---- THE CHOICE ----
    B(s_maren_room, "Back in the lighthouse, Maren can barely stand. Being out of the water is hurting her.", chapter="The choice", mus="tender", amb=AMB_IN,
      hud=dict(tide="+1.8 M", clock="1:30 PM")),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(-0.3, 0.1)), [("MAREN", "I can't go back up anymore. Not for long. Every time I come out, I'm colder.")], lead=0.4),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(-0.3, 0.1)), [("MAREN", "They need a new keeper. Someone who can go down to them, and come back up to the light.")], lead=0.4),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(-0.6, 0.0)), [("MAREN", "They've already chosen.")], lead=0.8, min=3.4, mus="dread"),
    B(s_maren_room, "Nobody has to ask who.", min=3.4, cam=dict(z=(1.0, 1.2), c0=(300, 460))),
    B(s_june_close, [("JUNE", "No. No! You have a life up here now. You're twenty-one degrees!")], lead=0.3),
    B(s_lily_phone, [("LILY_R", "Hi! Is Radar there? Can you put Radar on?")], lead=0.4, mus="tender", sfx=[(0.1, "click", dict(g=0.2))]),
    B(s_lily_phone, "Lily's nightly call. Right on time. You hold the phone to Radar's ear and he wags at her voice.", cam=dict(z=(1.0, 1.08))),
    B(s_lily_phone, [("LILY_R", "When are you coming home? You promised. That's the rule.")], lead=0.4),
    B(s_lily_phone, "You tell her soon. You don't know if it's true.", min=3.6),
    B(s_lily_phone, [("LILY_R", "Radar says goodnight. Goodnight, Radar!")], lead=0.4),
    B(s_ed_close, [("EDMUND", "Take me instead. It was my deal. Let it be my debt.")], lead=0.4, mus="tension"),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(0.4, 0.0)), [("MAREN", "They don't want you, Edmund. You can't go down. You can't come back.")], lead=0.4),
    B(s_vane_house, [("VANE", "Then we find another way. There's always another way.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "You can't make more of them, Arthur. Nobody can. I asked them fifty years ago.")], lead=0.4),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(-0.1, 0.3)), [("MAREN", "There is one thing I never tried. Something I was too afraid to do.")], lead=0.5, mus="mystery"),
    B(s_maren_room, "She won't say what it is. Not yet.", min=3.6),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(-0.3, 0.0)), [("MAREN", "You have three nights to find it.")], lead=0.6, min=3.6),
    B(s_gaps, "That night you can't sleep. You sit up by the lamp and watch the rows.", mus="tender", amb=AMB_SEA, hud=dict(tide="+3.0 M", clock="10:55 PM")),
    B(s_june_close, [("JUNE", "If you say yes... I'm coming down every single day. I mean it.")], lead=0.4, amb=AMB_IN),
    B(s_sea_turn, "That night, when the beam swings over the water, every one of them turns.", mus="dread", amb=AMB_SEA, hud=dict(tide="+3.9 M", clock="11:40 PM")),
    B(s_sea_turn, "Not out to sea. Toward the lighthouse. Toward the window. Toward you.", min=4.4, sfx=[(0.5, "eyes", dict(g=0.5)), (0.6, "braam", dict(g=0.4, dur=4))]),
    B(s_sea_turn, "And they knock. Not three and two. Once. All of them together. Like a question.", sfx=[(1.4, "knock", dict(g=0.7)), (1.42, "impact", dict(g=0.4, size=0.8))]),
    B(s_sea_turn, [("SEA", "Keeper.")], lead=0.6, min=3.4, fadeout=0.8),
    B(s_end, "Next time. Episode fifteen. Spring Tide.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=110))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 1.0
    door_open(c, t, 1.0)
    vignette(c, 0.4)
    text(c, "3 WEEKS", 1000, 120, 76, WHITE, 1.0)
    text(c, "IN THE SEA", 1000, 200, 60, SEA_G, 1.0)

def thumb2(c):
    t = 3.0
    sea_floor(c, t, 4.0, walk_k=0.5, tide_eyes=1.0)
    vignette(c, 0.4)
    text(c, "GATE ONE", 640, 330, 86, WHITE, 1.0)

def thumb3(c):
    t = 1.0
    c.save(); c.translate(-220, 0); s_maren_close(c, t, 4.0, None, look=(0.4, 0.0)); c.restore()
    vignette(c, 0.45)
    text(c, "THEY CHOSE", 990, 300, 64, WHITE, 1.0)
    text(c, "YOU", 990, 400, 96, SEA_G, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 3, Episode 2 (Ep 14) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. She Lived In The Sea For Three Weeks (36 chars)  ← recommended
2. The Keeper | The Waterline Season 3
3. The Sea Ones Chose Me

Playlist: **The Waterline | Episode 14**

## Description
The knock on the lighthouse door is Maren Holt, the keeper, barefoot and soaked after three weeks living in the sea. She tells Edmund what his deal really was, fifty years ago in a storm, and takes you down to see gate one: stone arches on the sea floor, older than anything with a name.

Spring tide is in three nights. And the sea ones have chosen a new keeper.

Would you become the keeper? Tell us in the comments.

Chapters
{ch}

Previously: Episode 13, The Town Below The Sea. Next: Episode 15, Spring Tide.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, lighthouse keeper story, underwater gate, survival story animated, stick figure animation, dark survival story, animated mystery, the waterline season 3

## Pinned comment
Sea rule 3: the keeper must listen. Should you say yes, or is there another way?

## Thumbnails (in this folder)
- thumb1: Maren barefoot in the lighthouse doorway with the green rim. Text "3 WEEKS / IN THE SEA". Recommended main.
- thumb2: the stone arches of gate one on the sea floor with giant green eyes beyond. Text "GATE ONE".
- thumb3: Maren's face, wet hair, green rim. Text "THEY CHOSE / YOU".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
