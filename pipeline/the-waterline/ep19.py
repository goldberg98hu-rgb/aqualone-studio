# THE WATERLINE - Season 4, Episode 19: "Fenwick"
from common import *
from core import B
from ep02 import hale, HALE_RIM
from ep05 import vane, june, VANE_RIM, JUNE_RIM
from ep06 import motorboat, lily, YELLOW
from ep09 import s_june_close, SODIUM
from ep11 import bubbles_up, rays, DEEP
from ep12 import edmund, s_ed_close, s_vane_house
from ep13 import sea_eyes, sea_one, waves, SEA_G, SEA_RIM
from ep14 import maren, s_maren_close
from ep18 import s_hale_n

EP = dict(num=19, file="WL19_Fenwick", title="I Dived Into A Drowned Town To Find Its Names", card="FENWICK")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "JUNE_R": ("af_bella", 0.95, "radio", "JUNE (RADIO)"),
          "HALE": ("bm_george", 0.92, "narrator", "HALE"), "VANE": ("am_onyx", 0.9, "narrator", "VANE"),
          "EDMUND": ("bm_daniel", 0.84, "narrator", "EDMUND"), "MAREN": ("bf_lily", 0.9, "far", "MAREN"),
          "LILY": ("af_sky", 0.95, "child", "LILY")}
AMB_UNDER = dict(deep=0.9, water=0.0, wind=0.0, room=0.0)
AMB_BOAT = dict(water=0.6, wind=0.4, room=0.0, deep=0.0)
AMB_IN = dict(room=0.7, wind=0.2, water=0.0, deep=0.0)

def diver(c, x, gy, s, pose, face=1, t=0.0, torch=0.0, torch_ang=0.2):
    j = fig(c, x, gy, s, pose, face, rim=GOLD, rimw=1.1, rot=-PI / 2 * 0.0)
    hx, hy = j["head"]; r = j["r"]
    c.set_source_rgba(0.6, 0.85, 1.0, 0.45); c.arc(hx + face * r * 0.35, hy - r * 0.05, r * 0.55, 0, 2 * PI); c.fill()
    c.set_source_rgba(0.9, 0.9, 0.9, 0.9); c.set_line_width(max(1, s * 0.012)); c.arc(hx + face * r * 0.35, hy - r * 0.05, r * 0.55, 0, 2 * PI); c.stroke()
    nx, ny = j["neck"]
    c.set_source_rgb(0.75, 0.7, 0.2); c.rectangle(nx - face * s * 0.12 - s * 0.04, ny + s * 0.02, s * 0.08, s * 0.25); c.fill()
    if torch > 0:
        tx, ty = j["hand1"]
        c.save(); c.translate(tx, ty); c.rotate(torch_ang if face > 0 else PI - torch_ang)
        g = cairo.LinearGradient(0, 0, 700, 0); g.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.5 * torch); g.add_color_stop_rgba(1, 1, 0.97, 0.85, 0)
        c.set_source(g); c.move_to(0, -6); c.line_to(700, -150); c.line_to(700, 150); c.line_to(0, 6); c.close_path(); c.fill()
        c.restore()
        glow(c, tx, ty, 40, (1, 0.97, 0.85), 0.6 * torch)
    for k in range(4):
        by = hy - r - ((t * 70 + k * 40) % 160)
        c.set_source_rgba(0.7, 0.85, 1.0, 0.4); c.arc(hx + k * 4, by, 3 + k, 0, 2 * PI); c.fill()
    return j

def s_lily_door(c, t, d, K):
    c.set_source_rgb(0.5, 0.42, 0.34); c.paint()
    glow(c, 640, 200, 600, (1, 0.9, 0.7), 0.2)
    c.save(); c.translate(640, 360); c.scale(1.35, 1.35); c.translate(-640, -430)
    c.set_source_rgb(0.3, 0.28, 0.25); c.rectangle(-300, 640, W + 600, 400); c.fill()
    lily(c, 520, 640, 170, P(a1=(1.2, 0.3), a2=(0.2, 0.2)), 1, t, eyes="white")
    hero(c, 760, 640, 240, P(a1=(0.3, 0.2), a2=(-0.2, 0.2)), -1, t)
    dog(c, 640, 640, 80, -1, t, "sit")
    c.set_source_rgb(0.2, 0.4, 0.7); c.rectangle(560, 520, 80, 60); c.fill()
    c.restore()

def s_lily_close(c, t, d, K, look=(0.3, 0.0)):
    vgrad(c, [(0, (0.55, 0.48, 0.4)), (1, (0.35, 0.3, 0.26))])
    x, y, r = 640, 440, 170
    c.set_source_rgb(*YELLOW); c.arc(x, y - 14, r * 1.32, 0, 2 * PI); c.fill()
    face_close(c, t, x=x, y=y, r=r, look=look, light="gold", rimcol=(1.0, 0.9, 0.7), blink_at=(1.2, 3.6))
    c.save(); c.rectangle(0, y + r * 0.5, W, H); c.arc(x, y, r + 8, 0, 2 * PI); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
    c.set_source_rgb(*YELLOW); c.move_to(x - 360, H + 10); c.curve_to(x - 330, y + r * 0.95, x + 330, y + r * 0.95, x + 360, H + 10); c.close_path(); c.fill()
    c.restore()

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 4  /  EPISODE 3", name=EP["card"])

def map_two(c, t, d):
    c.set_source_rgb(0.22, 0.17, 0.13); c.paint()
    c.set_source_rgb(0.86, 0.82, 0.7); c.rectangle(80, 60, 1120, 600); c.fill()
    c.set_source_rgba(0.25, 0.4, 0.6, 0.4); c.move_to(80, 60); c.line_to(500, 60); c.curve_to(420, 200, 560, 330, 470, 460); c.curve_to(420, 560, 520, 620, 480, 660); c.line_to(80, 660); c.close_path(); c.fill()
    for (x, y, lab, done) in ((430, 160, "MARROW SOUND", True), (380, 300, "FENWICK", False), (320, 440, "SAINT BRIDE'S", False)):
        c.new_path()
        if done:
            c.set_source_rgba(0.15, 0.45, 0.2, 1); c.set_line_width(6); c.move_to(x - 14, y); c.line_to(x - 2, y + 14); c.line_to(x + 18, y - 14); c.stroke()
        else:
            c.set_source_rgba(0.8, 0.1, 0.08, 1); c.arc(x, y, 12, 0, 2 * PI); c.fill()
        text(c, lab, x + 140, y + 10, 24, (0.3, 0.15, 0.1), 1.0, shadow=False, spacing=2)

def s_map_two(c, t, d, K): map_two(c, t, d)

def gear_up(c, t, d):
    sky(c, t, "day", moon_xy=None)
    water(c, t, 470, "day", seed=220)
    top = motorboat(c, 640, 470, 1.8, t, lamp=0.0)
    diver(c, 560, top, 230, STAND, 1, t)
    june(c, 760, top, 210, P(a1=(1.4, 0.3), a2=(0.2, 0.2)), -1, t, tablet=False)
    hale(c, 880, top, 200, SIT, -1, t)
    vane(c, 400, top, 220, STAND, 1, t)
    dog(c, 680, top, 70, -1, t, "sit")

def s_gear(c, t, d, K): gear_up(c, t, d)

def s_flood_wall(c, t, d, K):
    sky(c, t, "day", moon_xy=None)
    water(c, t, 470, "day", seed=221)
    c.set_source_rgb(0.4, 0.4, 0.42)
    for i in range(6):
        x = 100 + i * 210
        if i in (2, 3): continue
        c.rectangle(x, 380, 160, 100); c.fill()
    c.set_source_rgba(0.85, 0.85, 0.8, 0.5); c.rectangle(80, 420, 1120, 4); c.fill()
    text(c, "FENWICK FLOOD WALL  /  1985", 640, 600, 26, WHITE, 0.8, spacing=4)

def under_town(c, t, d, torch=1.0, eyes=0.0, maren_on=False, you_x=None, depth=0.0, hall=True):
    c.set_source_rgb(*mixc((0.03, 0.1, 0.13), DEEP, depth)); c.paint()
    rays(c, t, 4, 0.05 * (1 - depth))
    c.set_source_rgb(0.05, 0.09, 0.1); c.rectangle(-20, 600, W + 40, 200); c.fill()
    for i in range(5):
        x = -40 + i * 290; h = 220 + (i % 2) * 60
        if hall and i == 2:
            c.set_source_rgb(0.1, 0.14, 0.15); c.rectangle(x - 40, 600 - 360, 340, 360); c.fill()
            for k in range(4): c.rectangle(x - 20 + k * 85, 600 - 360 - 30, 40, 30); c.fill()
            text(c, "TOWN HALL", x + 130, 290, 26, (0.5, 0.6, 0.6), 0.6, shadow=False, spacing=4)
            c.set_source_rgb(0.02, 0.04, 0.05); c.rectangle(x + 90, 460, 80, 140); c.fill()
            continue
        c.set_source_rgb(0.07, 0.11, 0.12); c.rectangle(x, 600 - h, 220, h); c.fill()
        c.move_to(x - 10, 600 - h); c.line_to(x + 110, 600 - h - 70); c.line_to(x + 230, 600 - h); c.close_path(); c.fill()
    for k in range(6):
        kx = 60 + k * 220
        c.set_source_rgba(0.15, 0.3, 0.2, 0.8); c.set_line_width(8); c.move_to(kx, 620)
        for q in range(8): c.line_to(kx + 15 * math.sin(t * 1.2 + q * 0.8 + k), 620 - q * 28)
        c.stroke()
    if eyes > 0:
        for i in range(8):
            x = 80 + i * 160
            sea_one(c, x, 650, 180, STAND, 1 if x < 640 else -1, t, a=0.8 * eyes)
    if maren_on:
        maren(c, 860, 640, 230, STAND, -1, t)
    x = you_x if you_x is not None else 500
    diver(c, x, 640, 240, walk(t * 0.5), 1, t, torch=torch, torch_ang=-0.15)
    bubbles_up(c, t, 18, 40)
    dark(c, 0.5 * depth)

def s_descend(c, t, d, K): under_town(c, t, d, torch=seg(t, 0.4, 1.2), depth=lerp(0.0, 0.4, seg(t, 0, d)), you_x=lerp(300, 420, seg(t, 0, d)))
def s_streets(c, t, d, K): under_town(c, t, d, depth=0.4, you_x=lerp(420, 560, seg(t, 0, d)))
def s_guard(c, t, d, K): under_town(c, t, d, depth=0.45, eyes=seg(t, 0.3, 1.6), you_x=560)
def s_guard_maren(c, t, d, K): under_town(c, t, d, depth=0.45, eyes=1.0, maren_on=True, you_x=560)

def hall_inside(c, t, d, register=0.0, eyes=0.0):
    c.set_source_rgb(0.02, 0.05, 0.06); c.paint()
    c.set_source_rgb(0.05, 0.08, 0.09); c.rectangle(-20, 560, W + 40, 200); c.fill()
    for k in range(6):
        c.set_source_rgb(0.07, 0.1, 0.11); c.rectangle(120 + k * 190, 120, 40, 440); c.fill()
    c.set_source_rgb(0.15, 0.12, 0.1); c.rectangle(500, 420, 360, 140); c.fill()
    c.set_source_rgb(0.12, 0.1, 0.09); c.rectangle(560, 300, 240, 120); c.fill()
    c.set_source_rgb(0.25, 0.15, 0.1); c.rectangle(600, 330, 160, 60); c.fill()
    if register > 0:
        glow(c, 680, 360, 200, (1, 0.97, 0.85), 0.3 * register)
        text(c, "REGISTER", 680, 368, 22, (0.9, 0.8, 0.6), register, shadow=False, spacing=3)
    if eyes > 0:
        for i in range(5):
            sea_eyes(c, 140 + i * 230, 260 + (i % 2) * 60, 18, t, eyes, 950 + i)
    diver(c, 340, 600, 250, P(a1=(1.5, 0.2), a2=(0.2, 0.2)), 1, t, torch=1.0, torch_ang=-0.15)
    bubbles_up(c, t, 14, 40)

def s_hall(c, t, d, K): hall_inside(c, t, d, register=seg(t, 0.8, 2.0))
def s_hall_eyes(c, t, d, K): hall_inside(c, t, d, register=1.0, eyes=seg(t, 0.4, 1.4))

def s_surface(c, t, d, K):
    sky(c, t, "sunset", moon_xy=None)
    water(c, t, 470, "sunset", seed=222)
    top = motorboat(c, 640, 470, 1.6, t, lamp=0.0)
    hale(c, 760, top, 200, P(a1=(1.6, 0.3), a2=(1.5, 0.3)), -1, t)
    june(c, 880, top, 200, STAND, -1, t, tablet=False)
    k = seg(t, 0.2, 1.4)
    diver(c, 420, lerp(620, top, k), 220, P(a1=(2.4, 0.3), a2=(1.5, 0.3)), 1, t)
    c.set_source_rgb(0.45, 0.25, 0.15); c.rectangle(440, lerp(470, top - 150, k), 70, 50); c.fill()

def s_register_read(c, t, d, K):
    c.set_source_rgb(0.25, 0.2, 0.16); c.paint()
    c.set_source_rgb(0.72, 0.68, 0.55); c.rectangle(170, 60, 470, 620); c.fill(); c.rectangle(650, 60, 470, 620); c.fill()
    c.set_source_rgba(0.3, 0.25, 0.2, 0.3)
    for k in range(14):
        c.rectangle(210, 120 + k * 38, 380 - (k * 37) % 120, 10); c.fill()
        c.rectangle(690, 120 + k * 38, 380 - (k * 53) % 140, 10); c.fill()
    for k in range(5):
        c.set_source_rgba(0.3, 0.35, 0.3, 0.25); c.arc(300 + k * 180, 200 + (k * 97) % 380, 40 + k * 8, 0, 2 * PI); c.fill()
    text(c, "FENWICK  /  PARISH REGISTER", 640, 40, 20, (0.9, 0.85, 0.7), 0.8, shadow=False, spacing=3)

def s_hale_hold(c, t, d, K):
    s_register_read(c, t, d, K)
    vignette(c, 0.4)

def s_end(c, t, d, K):
    end_card(c, t, d, "WHAT WILL NAMES NIGHT CHANGE?", "NEXT: EPISODE 20 (FINALE)", "NAMES NIGHT")

BEATS = [
    # ---- COLD OPEN ----
    B(s_descend, "For the first time since this all began, you go into the water like an ordinary person. With a mask. With air.", fadein=0.8, mus="mystery",
      amb=AMB_UNDER, chapter="Fenwick", hud=dict(tide="+0.5 M", clock="2:10 PM")),
    B(s_descend, "The mask fogs. Your breathing is loud in your ears. Every breath is one less.", cam=dict(z=(1.05, 1.15))),
    B(s_streets, "Below you, a town. Fenwick. Forty years underwater. And it is so, so quiet.", cam=dict(z=(1.0, 1.12))),
    B(s_guard, "And then, one after another, green eyes open in every doorway.", mus="dread", sfx=[(0.5, "eyes", dict(g=0.45)), (0.6, "sting", dict(g=0.2))]),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=123.5))]),
    # ---- THE CODE ----
    B(s_lily_door, "A week earlier. Lily is at your door with a radio she built herself from a kit. It is held together with tape.", chapter="Three, then two",
      mus="tender", amb=AMB_IN, fadein=0.4, hud=dict(clock="4:30 PM")),
    B(s_lily_close, [("LILY", "Mister Hale says three-then-two means they're waiting. Waiting for what?")], lead=0.4),
    B(s_lily_close, [("LILY", "I built it myself. It's got three batteries and a sticker.")], lead=0.4),
    B(s_lily_door, "You don't know. So you ask Hale. He's been asking himself the same thing all week.", cam=dict(z=(1.0, 1.1))),
    B(s_hale_n, [("HALE", "Ray read Marrow Sound's names every night for forty years. So they wouldn't be forgotten.")], lead=0.4),
    B(s_hale_n, [("HALE", "But nobody ever read the names of the other two towns. Fenwick. Saint Bride's. Nobody even had the lists.")], lead=0.4),
    B(s_map_two, "Two red pins left on Edmund's map. Two towns that went under the same night as Marrow Sound.", mus="mystery"),
    B(s_ed_close, [("EDMUND", "The Fenwick register is in the town hall. Under eight metres of water. I know because I signed the order to leave it there.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "We said we'd come back for it. We never did.")], lead=0.5, mus="tender"),
    B(s_hale_n, [("HALE", "Then we go and get it. And we read it. Out loud. Like Ray did.")], lead=0.4),
    B(s_hale_n, [("HALE", "And that girl with the radio. Ray would have liked her.")], lead=0.5),
    B(s_june_close, [("JUNE", "You're thirty-seven degrees now. If you go under, you need air. Real gear. And you listen to me.")], lead=0.4),
    B(lambda c, t, d, K: s_lily_close(c, t, d, K, look=(0.0, 0.0)), [("LILY", "Can I come?")], lead=0.5, min=2.8),
    B(s_lily_door, "No, says everybody. Lily sighs the sigh of somebody who will be asking again next time."),
    # ---- THE BOAT ----
    B(s_flood_wall, "Fenwick's old flood wall. Broken in two places. The sea walked straight through it forty years ago.", chapter="The dive",
      mus="mystery", amb=AMB_BOAT, hud=dict(tide="+0.5 M", clock="1:30 PM")),
    B(s_gear, "June checks your tank three times. Then a fourth.", sfx=[(0.6, "click", dict(g=0.3)), (1.3, "click", dict(g=0.3))]),
    B(s_gear, [("JUNE", "Thirty minutes of air. I'll call you on the line every five. You don't answer, I pull you up.")], lead=0.4),
    B(s_gear, "Hale sits in the stern with an empty notebook on his knee. Ready to write.", cam=dict(z=(1.0, 1.15), c0=(820, 460))),
    B(s_gear, "Vane holds the line. Radar puts his chin on the edge of the boat and doesn't take his eyes off the water."),
    B(s_gear, [("VANE", "If anything goes wrong down there, I'm coming in after you. I don't care what June says."), ("JUNE", "He does care what I say.")], lead=0.4),
    B(s_flood_wall, "Edmund stayed on the shore. He said he'd only be in the way. He's watching from the car with binoculars."),
    B(s_descend, "You go over the side.", min=3.0, amb=AMB_UNDER, sfx=[(0.3, "splash", dict(g=0.4)), (0.5, "bubbles", dict(dur=3, g=0.35))]),
    B(s_descend, "It's colder than you remember. You're warmer than you used to be. That's the difference.", mus="tension"),
    # ---- FENWICK ----
    B(s_streets, "Fenwick's high street. A bakery. A shoe shop. A bus shelter with a timetable nobody will ever need.", chapter="Under Fenwick", mus="mystery"),
    B(s_streets, "Your torch is the only light for kilometres.", cam=dict(z=(1.05, 1.15))),
    B(s_streets, "In the bakery window, a wedding cake. Three tiers. Forty years under the sea and still standing.", cam=dict(z=(1.15, 1.2))),
    B(s_streets, "A dog lead tied to a lamp post. No dog. Radar would hate this place."),
    B(s_streets, [("JUNE_R", "Five minutes. Talk to me.")], lead=0.3, sfx=[(0.1, "static", dict(dur=2, g=0.08))]),
    B(s_streets, "You tap the line twice. Fine. You keep going."),
    B(s_streets, [("JUNE_R", "Fifteen minutes. Halfway. Still with me?")], lead=0.3, sfx=[(0.1, "static", dict(dur=2, g=0.08))]),
    B(s_guard, "Then the doorways open their eyes.", mus="dread", sfx=[(0.4, "eyes", dict(g=0.5))]),
    B(s_guard, "Sea ones. Dozens of them. Standing in the street between you and the town hall.", cam=dict(z=(1.0, 1.1))),
    B(s_guard, "They don't move. They don't attack. They just don't let you pass.", sfx=[(0.5, "heart", dict(dur=5, bpm=100, g=0.4))]),
    B(s_guard, "Rule eight never worked on them. You were never theirs.", min=4.0),
    B(s_guard, [("JUNE_R", "Ten minutes. What's happening? Tap twice.")], lead=0.3),
    B(s_guard, "You don't tap. You don't know what to say.", min=3.6, mus="silence"),
    B(s_guard_maren, "And then someone walks out from between them. Barefoot. Green-edged. Her hair floating around her face.", mus="tender",
      sfx=[(0.6, "sting", dict(g=0.2, chord=[220, 277.2, 329.6], dur=5))]),
    B(s_maren_close, [("MAREN", "Hello, keeper.")], lead=0.6, min=3.2),
    B(s_guard_maren, "Her voice comes through the water like it's right inside your mask."),
    B(s_maren_close, [("MAREN", "I come here sometimes. It's quiet. They like the company.")], lead=0.4),
    B(s_maren_close, [("MAREN", "They're not guarding the town from you. They're guarding it for them. For whoever comes for the names.")], lead=0.4),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(0.4, 0.0)), [("MAREN", "They've been waiting forty years for someone to come back for it. Go on.")], lead=0.4),
    B(s_guard_maren, "The sea ones step aside. Slowly. Like a door opening.", sfx=[(0.5, "whoosh", dict(dur=1.6, g=0.2))]),
    # ---- THE HALL ----
    B(s_hall, "Inside the town hall. Pews. A counter. A safe behind the counter, its door hanging open.", chapter="The register", mus="mystery",
      sfx=[(0.6, "knock", dict(g=0.2))]),
    B(s_hall, "And inside the safe, wrapped in oilcloth that someone tied very carefully forty years ago... the Fenwick register."),
    B(s_hall, "On the oilcloth, a note in faded pencil. FOR WHOEVER COMES BACK.", cam=dict(z=(1.0, 1.15), c0=(680, 380))),
    B(s_hall, "Someone wrapped it so it would survive. Someone believed somebody would come back.", mus="tender"),
    B(s_hall_eyes, [("JUNE_R", "Twenty minutes! Up! Now!")], lead=0.3, mus="tension", sfx=[(0.1, "static", dict(dur=2, g=0.1))]),
    B(s_hall_eyes, "You take it. And in the dark above the counter, green eyes watch you go. Not angry. Grateful.", sfx=[(0.6, "eyes", dict(g=0.3))]),
    B(s_streets, "You swim back up the high street with the register held against your chest.", amb=AMB_UNDER),
    # ---- THE SURFACE ----
    B(s_surface, "When your head breaks the surface, Hale is already reaching for it.", chapter="Up", mus="hope", amb=AMB_BOAT,
      hud=dict(tide="+0.9 M", clock="2:42 PM"), sfx=[(0.4, "splash", dict(g=0.4))]),
    B(s_surface, "He takes the register from you like it's made of glass. Radar licks your mask.", sfx=[(0.6, "whimper", dict(g=0.2))]),
    B(s_surface, [("JUNE", "Twenty-eight minutes. Twenty-eight. You had two minutes of air left.")], lead=0.4),
    B(s_register_read, "The pages are soaked and stained. But the ink held. Someone used the good ink.", cam=dict(z=(1.0, 1.1))),
    B(s_hale_n, [("HALE", "Three hundred and forty names. Fenwick. Every one of them.")], lead=0.4, mus="tender"),
    B(s_hale_n, [("HALE", "Ray would have loved this. A new list. He'd have read it twice.")], lead=0.5),
    B(s_register_read, "Hale opens his notebook and starts copying. His handwriting is shaky. He doesn't stop until the light goes."),
    B(s_register_read, "He spends a week trying to find out who wrapped it. He never does. He decides that's alright."),
    # ---- NAMES NIGHT ----
    B(s_ed_close, [("EDMUND", "One list for Marrow Sound. One for Fenwick. One more town to go.")], lead=0.4, chapter="Names Night", mus="mystery", amb=AMB_IN),
    B(s_ed_close, [("EDMUND", "Saint Bride's. The biggest of the three. Nine hundred people.")], lead=0.4),
    B(s_june_close, [("JUNE", "And when we have all three lists? What then?")], lead=0.4),
    B(s_hale_n, [("HALE", "Then every town on the coast lights its wall, like the spring tide. And this time we read the names. All of them. Together.")], lead=0.4),
    B(s_hale_n, [("HALE", "Names Night.")], lead=0.6, min=3.0),
    B(s_vane_house, [("VANE", "Thirty-eight towns said yes last time. This time I think it'll be all forty-one.")], lead=0.4),
    B(s_lily_close, [("LILY", "Can I read one? Just one name? I'm a really good reader.")], lead=0.4, mus="tender"),
    B(s_lily_door, "This time, nobody says no.", min=3.6),
    B(s_map_two, "But Saint Bride's isn't under the water.", mus="dread", sfx=[(0.6, "sting", dict(g=0.2))]),
    B(s_ed_close, [("EDMUND", "Saint Bride's is on an island. The water never reached it. Not even that night.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "And forty years ago, everyone on it simply... stopped answering.")], lead=0.6),
    B(s_lily_door, "That night, Lily's taped-together radio picks up a signal. Three, then two.", mus="mystery", hud=dict(clock="9:50 PM"), sfx=[(0.5, "static", dict(dur=4, g=0.12))]),
    B(s_lily_close, [("LILY", "It's coming from Saint Bride's. Somebody there is still awake.")], lead=0.5, fadeout=0.8),
    B(s_end, "Next time. The finale. Names Night.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=123.5))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 2.0
    under_town(c, t, 4.0, eyes=1.0, depth=0.45, you_x=560)
    vignette(c, 0.4)
    text(c, "WHO GUARDS", 640, 100, 66, WHITE, 1.0)
    text(c, "THE NAMES?", 640, 180, 66, SEA_G, 1.0)

def thumb2(c):
    t = 2.0
    hall_inside(c, t, 4.0, register=1.0, eyes=1.0)
    vignette(c, 0.4)
    text(c, "40 YEARS", 1000, 520, 70, WHITE, 1.0)
    text(c, "WRAPPED UP", 1000, 600, 56, (1, 0.85, 0.5), 1.0)

def thumb3(c):
    t = 1.0
    c.save(); c.translate(-250, 0); s_lily_close(c, t, 4.0, None, look=(0.3, 0.0)); c.restore()
    vignette(c, 0.45)
    text(c, "3 THEN 2", 980, 340, 96, WHITE, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 4, Episode 3 (Ep 19) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. I Dived Into A Drowned Town To Find Its Names (44 chars)  ← recommended
2. Fenwick | The Waterline Season 4
3. The Sea Ones Were Guarding A Book

Playlist: **The Waterline | Episode 19**

## Description
Ray's code means the dark towns are waiting. Hale thinks they're waiting for someone to read their names, the way Ray read Marrow Sound's for forty years. So for the first time you dive like an ordinary person, with a mask and thirty minutes of air, into drowned Fenwick to bring back its register.

The sea ones are standing in the street. Maren knows why.

Would you have taken the register? Tell us in the comments.

Chapters
{ch}

Previously: Episode 18, He Stayed On Air While The Sea Came Back. Next: the Season 4 finale, Episode 20, Names Night.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, underwater town, diving story, drowned town, stick figure animation, dark survival story, animated mystery, the waterline season 4

## Pinned comment
Saint Bride's never flooded, but everyone on it stopped answering forty years ago. Who's sending three-then-two?

## Thumbnails (in this folder)
- thumb1: you in diving gear with a torch, green-eyed sea ones in the drowned street. Text "WHO GUARDS / THE NAMES?". Recommended main.
- thumb2: the town hall safe with the register glowing in your torchlight. Text "40 YEARS / WRAPPED UP".
- thumb3: Lily in her yellow hood. Text "3 THEN 2".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
