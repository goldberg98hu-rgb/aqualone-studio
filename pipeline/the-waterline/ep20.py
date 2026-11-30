# THE WATERLINE - Season 4 finale / series finale, Episode 20: "Names Night"
from common import *
from core import B
from ep02 import hale, HALE_RIM
from ep04 import wren, WREN_RIM
from ep05 import vane, june, VANE_RIM, JUNE_RIM
from ep06 import motorboat, lily, YELLOW
from ep07 import s_radio
from ep09 import s_june_close, SODIUM, tobias
from ep10 import nell
from ep12 import edmund, s_ed_close, s_vane_house
from ep13 import sea_eyes, sea_one, waves, lighthouse, SEA_G
from ep14 import maren, s_maren_close
from ep15 import wall_people
from ep16 import coastline
from ep17 import mudflats
from ep18 import s_hale_n
from ep19 import under_town, s_lily_close

EP = dict(num=20, file="WL20_Names_Night", title="The Whole Coast Read The Names Of The Drowned (Series Finale)", card="NAMES NIGHT")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "HALE": ("bm_george", 0.92, "narrator", "HALE"), "VANE": ("am_onyx", 0.9, "narrator", "VANE"),
          "EDMUND": ("bm_daniel", 0.84, "narrator", "EDMUND"), "BRIDGET": ("af_nicole", 0.9, "narrator", "BRIDGET"),
          "LILY_R": ("af_sky", 0.95, "radio", "LILY (ON AIR)"), "WREN_R": ("bf_emma", 0.94, "radio", "WREN (ON AIR)"),
          "TOBIAS_R": ("bm_lewis", 0.92, "radio", "TOBIAS (ON AIR)"), "GULL_R": ("am_eric", 0.92, "radio", "GULLHAVEN (ON AIR)"),
          "HALE_R": ("bm_george", 0.92, "radio", "HALE (ON AIR)"), "MAREN": ("bf_lily", 0.9, "far", "MAREN"), "WREN": ("bf_emma", 0.94, "narrator", "WREN"), "EDMUND_R": ("bm_daniel", 0.84, "radio", "EDMUND (ON AIR)")}
BRIDGET_RIM = (0.95, 0.75, 0.55)
AMB_SEA = dict(water=0.6, wind=0.4, room=0.0, deep=0.0)
AMB_IN = dict(room=0.7, wind=0.25, water=0.0, deep=0.0)

def bridget(c, x, gy, s, pose, face=1, t=0.0):
    j = fig(c, x, gy, s, pose, face, rim=BRIDGET_RIM, rimw=0.9)
    nx, ny = j["neck"]; px, py = j["hip"]
    c.set_source_rgb(0.35, 0.22, 0.28)
    c.move_to(nx - s * 0.08, ny); c.line_to(nx + s * 0.08, ny); c.line_to(px + s * 0.12, py + s * 0.08); c.line_to(px - s * 0.12, py + s * 0.08); c.close_path(); c.fill()
    hx, hy = j["head"]; r = j["r"]
    c.set_source_rgba(0.85, 0.85, 0.85, 0.9); c.set_line_width(r * 0.35); c.arc(hx, hy, r * 1.02, PI * 1.05, PI * 1.6); c.stroke()
    return j

def island(c, t, mood="sunset", lamp=0.0, boat_x=None, moorings=True):
    sky(c, t, mood, moon_xy=(1100, 90) if mood == "night" else None)
    water(c, t, 470, mood, seed=230, refl=((860, (1, 0.9, 0.6), 0.5 * lamp, 120),))
    c.set_source_rgb(0.16, 0.14, 0.18)
    c.move_to(200, 480); c.curve_to(300, 330, 520, 300, 700, 330); c.curve_to(860, 300, 1000, 360, 1100, 480); c.close_path(); c.fill()
    for i, x in enumerate((420, 500, 590, 680)):
        c.set_source_rgb(0.75, 0.72, 0.66); c.rectangle(x, 360, 60, 40); c.fill()
        c.set_source_rgb(0.3, 0.25, 0.25); c.move_to(x - 6, 360); c.line_to(x + 30, 336); c.line_to(x + 66, 360); c.close_path(); c.fill()
        c.set_source_rgba(1, 0.8, 0.45, 0.8 * lamp) if lamp > 0 else c.set_source_rgb(0.1, 0.1, 0.12)
        c.rectangle(x + 22, 372, 14, 14); c.fill()
    lighthouse(c, t, 860, 340, 0.4, lamp=lamp)
    if lamp > 0:
        k = 1.0 if (t % 2.0) < 1.2 else 0.0
        if (t % 2.0) < 0.15 or 0.3 < (t % 2.0) < 0.45 or 0.6 < (t % 2.0) < 0.75: glow(c, 860, 160, 120, (1, 0.95, 0.7), 0.5)
    if moorings:
        c.set_source_rgb(0.25, 0.2, 0.16); c.rectangle(260, 470, 200, 10); c.fill()
        for k in range(6):
            c.rectangle(270 + k * 35, 480, 6, 40); c.fill()
            c.set_source_rgba(0.6, 0.55, 0.4, 0.8); c.set_line_width(2); c.move_to(273 + k * 35, 482); c.curve_to(280 + k * 35, 520, 260 + k * 35, 540, 250 + k * 35, 560); c.stroke()
            c.set_source_rgb(0.25, 0.2, 0.16)
    if boat_x is not None:
        top = motorboat(c, boat_x, 470, 0.7, t, lamp=0.4)
        vane(c, boat_x + 30, top, 80, STAND, -1, t)

def s_island_cold(c, t, d, K): island(c, t, "night", lamp=1.0)
def s_island_approach(c, t, d, K): island(c, t, "sunset", lamp=0.0, boat_x=lerp(1300, 760, seg(t, 0, d)))
def s_moorings(c, t, d, K):
    island(c, t, "sunset", lamp=0.0)
def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 4  /  FINALE", name=EP["card"])

def radio_room(c, t, key=False, bridget_on=True, people=True, night=True):
    c.set_source_rgb(0.25, 0.22, 0.22) if night else c.set_source_rgb(0.45, 0.4, 0.36); c.paint()
    c.set_source_rgb(0.2, 0.17, 0.16); c.arc(640, 360, 720, 0, PI); c.fill()
    c.set_source_rgb(0.12, 0.14, 0.2); c.arc(980, 220, 80, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.3, 0.22, 0.15); c.rectangle(380, 470, 400, 18); c.fill(); c.rectangle(400, 488, 12, 120); c.fill(); c.rectangle(750, 488, 12, 120); c.fill()
    c.set_source_rgb(0.15, 0.15, 0.17); c.rectangle(420, 400, 160, 70); c.fill()
    on = key and ((t % 2.0) < 0.15 or 0.3 < (t % 2.0) < 0.45 or 0.6 < (t % 2.0) < 0.75 or 1.0 < (t % 2.0) < 1.15 or 1.3 < (t % 2.0) < 1.45)
    glow(c, 640, 430, 60, (1, 0.9, 0.6), 0.6 if on else 0.1)
    c.set_source_rgb(1, 0.9, 0.6) if on else c.set_source_rgb(0.3, 0.28, 0.2); c.arc(640, 430, 10, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.85, 0.82, 0.72)
    for k in range(8): c.rectangle(110 + k * 24, 220 + (k % 3) * 6, 18, 120); c.fill()
    if bridget_on:
        bridget(c, 560, 640, 230, P(a1=(1.4, 0.4), a2=(0.2, 0.2)) if key else SIT, 1, t)
    if people:
        hero(c, 900, 640, 220, breathe(STAND, t), -1, t); june(c, 1010, 640, 205, STAND, -1, t, tablet=False)
        hale(c, 1120, 640, 205, STAND, -1, t); dog(c, 800, 640, 70, -1, t, "sit")

def s_radio_room(c, t, d, K): radio_room(c, t, key=True, people=False)
def s_radio_room_all(c, t, d, K): radio_room(c, t, key=False)

def s_bridget_close(c, t, d, K, look=(0.4, 0.0)):
    c.set_source_rgb(0.25, 0.22, 0.22); c.paint()
    glow(c, 900, 500, 500, SODIUM, 0.25)
    face_close(c, t, x=640, look=look, light="fire", rimcol=BRIDGET_RIM, blink_at=(1.9, 4.4))
    c.set_source_rgba(0.85, 0.85, 0.85, 0.9); c.set_line_width(40); c.arc(640, 420, 196, PI * 1.05, PI * 1.6); c.stroke()

def s_boats_flash(c, t, d, K):
    sky(c, t, "storm", moon_xy=None)
    water(c, t, 450, "storm", seed=231, calm=2.5)
    waves(c, t, 450, amp=24, a=0.4, speed=3)
    for i in range(7):
        x = lerp(200, 1300, seg(t, 0, d)) - i * 140
        top = motorboat(c, x, 450 + (i % 2) * 20, 0.5, t, lamp=1.0)
    rain(c, t, 1.2, 0.4)
    tint(c, (0.62, 0.46, 0.3), 0.3); vignette(c, 0.5)
    text(c, "40 YEARS AGO", 640, 80, 30, WHITE, fade(t, 0.3, d, 0.4, 0.4), spacing=5)

def s_little_girl(c, t, d, K):
    sky(c, t, "storm", moon_xy=None)
    water(c, t, 470, "storm", seed=232, calm=2.0)
    c.set_source_rgb(0.25, 0.2, 0.16); c.rectangle(-20, 500, 700, 20); c.fill()
    fig(c, 400, 500, 120, P(a1=(2.6, 0.2), a2=(0.2, 0.2)), 1, rim=BRIDGET_RIM, rimw=0.8)
    fig(c, 300, 500, 190, STAND, 1, rim=(0.85, 0.85, 0.85), rimw=0.7)
    rain(c, t, 1.0, 0.4)
    tint(c, (0.62, 0.46, 0.3), 0.3); vignette(c, 0.5)

def s_list(c, t, d, K, title="SAINT BRIDE'S  /  THE BOATS", names=("THE CONNOR BOYS", "MARY ROSE CREW", "OLD PADDY WALSH", "SIOBHAN & DAN", "THE HARBOUR PILOT", "...107 MORE")):
    c.set_source_rgb(0.12, 0.1, 0.1); c.paint()
    c.save(); c.translate(640, 380); c.rotate(-0.02)
    c.set_source_rgb(0.86, 0.82, 0.7); c.rectangle(-320, -340, 640, 700); c.fill()
    text(c, title, 0, -280, 26, (0.3, 0.2, 0.15), 1.0, shadow=False, spacing=3)
    for i, n in enumerate(names):
        a = fade(t, 0.3 + i * 0.5, 999, 0.3, 0.1)
        text(c, n, 0, -190 + i * 70, 32, (0.2, 0.15, 0.12), a, shadow=False, spacing=2)
    c.restore()

def s_coast_n(n0, n1):
    def f(c, t, d, K): coastline(c, t, int(lerp(n0, n1, seg(t, 0.2, d - 0.3))))
    return f

def s_wall_reading(town, n=10):
    def f(c, t, d, K): wall_people(c, t, d, town, lamps=1.0, n=n, tide=0.5)
    return f

def s_harbor_lily(c, t, d, K):
    def ppl(cc):
        for i in range(8):
            x = 90 + i * 150
            j = fig(cc, x, 470, 140, P(a1=(2.6, 0.2), a2=(0.15, 0.2)), -1, rim=(0.9, 0.8, 0.6), rimw=0.7)
            lx, ly = j["hand1"]; glow(cc, lx, ly, 80, SODIUM, 0.5); cc.set_source_rgba(1, 0.8, 0.45, 1); cc.rectangle(lx - 6, ly, 12, 18); cc.fill()
        lily(cc, 700, 470, 120, P(a1=(1.8, 0.3), a2=(1.6, 0.3)), -1, t, eyes="white")
        cc.set_source_rgb(0.86, 0.82, 0.7); cc.rectangle(640, 380, 40, 50); cc.fill()
    wall_people(c, t, d, "THE HARBOR CITY", people=ppl, tide=0.5)

def s_under_lights(c, t, d, K):
    under_town(c, t, d, torch=0.0, depth=0.5, you_x=-400, hall=True)
    for i in range(12):
        x = 60 + i * 105; y = 250 + (i % 4) * 60
        a = clamp((t - 0.4 - i * 0.25) / 0.5)
        glow(c, x, y, 50, SODIUM, 0.5 * a); c.set_source_rgba(1, 0.8, 0.45, a); c.rectangle(x - 10, y - 12, 20, 24); c.fill()

def s_flats_lights(c, t, d, K):
    mudflats(c, t, "night", lamp_on=t > 1.0, tide=0.45)

def s_sea_bow(c, t, d, K):
    sky(c, t, "night", moon_xy=(1100, 90))
    water(c, t, 380, "night", seed=233)
    for row in range(3):
        for i in range(10):
            x = 80 + i * 125 + row * 30; y = 420 + row * 90; s = 70 + row * 40
            pose = P(lean=0.35 * seg(t, 1.0 + i * 0.1, 2.5 + i * 0.1))
            c.save(); c.rectangle(-20, -20, W + 40, y - s * 0.3); c.clip()
            sea_one(c, x, y + s * 0.3, s, pose, -1, t, a=0.85)
            c.restore()
    waves(c, t, 380, amp=8, a=0.3)

def cafe(c, t, people=True):
    c.set_source_rgb(0.55, 0.42, 0.3); c.paint()
    c.save(); c.translate(640, 360); c.scale(1.15, 1.15); c.translate(-640, -410)
    _cafe(c, t, people)
    c.restore()

def _cafe(c, t, people=True):
    c.set_source_rgb(0.55, 0.42, 0.3); c.rectangle(-300, -300, W + 600, H + 600); c.fill()
    glow(c, 900, 200, 600, (1, 0.9, 0.7), 0.25)
    c.save(); c.rectangle(700, 80, 480, 300); c.clip()
    sky(c, t, "day", moon_xy=None); water(c, t, 300, "day", seed=234)
    c.restore()
    c.set_source_rgb(0.35, 0.25, 0.18); c.set_line_width(14); c.rectangle(700, 80, 480, 300); c.stroke()
    c.set_source_rgb(0.4, 0.28, 0.18); c.rectangle(300, 470, 520, 20); c.fill(); c.rectangle(320, 490, 14, 150); c.fill(); c.rectangle(786, 490, 14, 150); c.fill()
    c.set_source_rgb(0.8, 0.7, 0.3); c.rectangle(520, 476, 80, 10); c.fill()
    text(c, "TABLE 6", 560, 462, 14, (0.3, 0.2, 0.1), 0.9, shadow=False, spacing=2)
    c.set_source_rgb(0.3, 0.26, 0.22); c.rectangle(-300, 640, W + 600, 400); c.fill()
    if people:
        hero(c, 360, 640, 200, SIT, 1, t); lily(c, 760, 640, 140, SIT, -1, t, eyes="white"); dog(c, 560, 640, 70, 1, t, "sit")
        wren(c, 1000, 640, 210, P(a1=(1.4, 0.3), a2=(0.2, 0.2)), -1, t, hood=False, lantern=False)
        hale(c, 160, 640, 190, SIT, 1, t); june(c, 1150, 640, 190, STAND, -1, t, tablet=False)
        bridget(c, 890, 640, 180, SIT, -1, t)

def s_cafe(c, t, d, K): cafe(c, t)
def s_th_final(c, t, d, K):
    from ep08 import thermal_fig
    thermal_fig(c, t, d, "you", 37, 37, "YOU")

def s_stains(c, t, d, K):
    sky(c, t, "dawn", moon_xy=None)
    glow(c, 900, 300, 500, (1.0, 0.8, 0.5), 0.45)
    c.set_source_rgb(0.5, 0.48, 0.46); c.rectangle(-20, 260, W + 40, 460); c.fill()
    for f in range(7):
        y = 330 + f * 45
        c.set_source_rgba(0.85, 0.8, 0.7, 0.45); c.rectangle(-20, y, W + 40, 4); c.fill()
    text(c, "WE CAME", 900, 300, 40, WHITE, 0.85, spacing=6)

def s_end(c, t, d, K):
    c.set_source_rgb(0.01, 0.01, 0.03); c.paint()
    water(c, t, 520, "night", refl=((640, GOLD, 0.4, 200),), seed=31)
    for i in range(41):
        x = 40 + i * 30; y = 500 - 20 * math.sin(i * 0.3)
        a = clamp((t - i * 0.08) / 0.4)
        glow(c, x, y, 20, SODIUM, 0.5 * a); c.set_source_rgba(1, 0.85, 0.5, a); c.arc(x, y, 3, 0, 2 * PI); c.fill()
    text(c, "THE WATERLINE", 640, 220, 60, WHITE, fade(t, 0.8, d, 0.8, 0.8), spacing=8)
    text(c, "THANK YOU FOR WATCHING", 640, 300, 26, GOLD, fade(t, 1.6, d, 0.8, 0.8), spacing=6)
    text(c, "WHICH NAME WOULD YOU READ?", 640, 380, 22, (0.85, 0.85, 0.95), fade(t, 2.4, d, 0.8, 0.8), spacing=4)

BEATS = [
    # ---- COLD OPEN ----
    B(s_island_cold, "Saint Bride's. An island the flood never touched.", fadein=1.0, mus="mystery", amb=AMB_SEA, chapter="Saint Bride's", hud=dict(clock="10:00 PM")),
    B(s_island_cold, "For forty years, every night at ten, its lighthouse has blinked the same message into the dark. Three, then two.", cam=dict(z=(1.0, 1.3), c0=(860, 300))),
    B(s_island_cold, "Nobody ever answered it. Not once.", min=3.4),
    B(s_radio_room, "And tonight, for the first time, someone knocks on the lighthouse door.", amb=AMB_IN, sfx=[(1.2, "knock", dict(g=0.5)), (1.6, "knock", dict(g=0.5)), (2.0, "knock", dict(g=0.5))]),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=123.5))]),
    # ---- THE ISLAND ----
    B(s_island_approach, "Vane brings the boat in at sunset. The island is green, and quiet, and perfectly dry.", chapter="The island", mus="mystery", amb=AMB_SEA,
      hud=dict(clock="7:40 PM")),
    B(s_moorings, "The harbour has moorings for forty boats. Forty ropes, hanging into the water. No boats.", cam=dict(z=(1.0, 1.4), c0=(360, 500))),
    B(s_moorings, "But there's washing on a line. Fresh washing. And a vegetable garden in neat little rows.", cam=dict(z=(1.0, 1.3), c0=(560, 380))),
    B(s_june_close, [("JUNE", "Someone lives here.")], lead=0.5, min=3.0),
    B(s_ed_close, [("EDMUND", "...I never told anyone this part.")], lead=0.6, min=3.2),
    B(s_boats_flash, "Forty years ago, on the night of the flood, Saint Bride's heard Ray Hale's broadcast. Marrow Sound and Fenwick were going under.", mus="dread",
      amb=dict(rain=0.8, wind=0.7, water=0.6, room=0.0, deep=0.0), sfx=[(0.5, "thunder", dict(g=0.35))]),
    B(s_boats_flash, "So every boat on the island went out into the storm to help. Fishermen. Ferrymen. Anyone who could steer."),
    B(s_boats_flash, "They got hundreds of people out. And then the sea took the boats.", min=4.6, sfx=[(1.4, "surge", dict(dur=4, g=0.5))]),
    B(s_ed_close, [("EDMUND", "My company called it an accident at sea. We never wrote down their names. They weren't our town.")], lead=0.4, amb=AMB_IN, mus="tender"),
    B(s_ed_close, [("EDMUND", "A hundred and twelve people. And I let the world forget them, because it was cheaper.")], lead=0.4),
    # ---- BRIDGET ----
    B(s_radio_room_all, "In the lighthouse, a woman sits at an old signal lamp. Grey hair. A cardigan with holes in the elbows.", chapter="Bridget", amb=AMB_IN, mus="tender", hud=dict(clock="10:05 PM")),
    B(s_bridget_close, [("BRIDGET", "You came. Somebody actually came.")], lead=0.6),
    B(s_bridget_close, [("BRIDGET", "My name's Bridget. I was eight. My gran kept me home that night. Everyone else went out in the boats.")], lead=0.4),
    B(s_little_girl, "A little girl on the harbour wall in the rain, waving at forty boats. Waiting for them to come back.", mus="dread"),
    B(s_bridget_close, [("BRIDGET", "They didn't come back. So I kept the light on. And every night I sent three-then-two. Like Ray taught us on the radio.")], lead=0.4),
    B(s_hale_n, [("HALE", "Ray taught you that?"), ("BRIDGET", "Every Saturday night. The request show. The whole island listened.")], lead=0.4),
    B(s_bridget_close, [("BRIDGET", "Gran died when I was twenty. After that it was just me, and the light, and the supply boat once a month.")], lead=0.4),
    B(s_bridget_close, [("BRIDGET", "We're still here. We're waiting. Somebody, please, come.")], lead=0.6),
    B(s_hale_n, [("HALE", "Forty years. On your own.")], lead=0.5, min=3.2),
    B(s_hale_n, [("HALE", "He'd have been so proud of you. My brother. He'd have played you a record.")], lead=0.5),
    B(s_bridget_close, [("BRIDGET", "Not on my own. I had their names.")], lead=0.6, mus="tender"),
    B(s_list, "She's written them on the wall. All of them. Every person who went out in the boats. A hundred and twelve names.", sfx=[(0.6, "sting", dict(g=0.15))]),
    B(s_list, "She never told the supply boat about them. She thought they'd laugh."),
    B(s_bridget_close, [("BRIDGET", "I read them every night. To the sea. I didn't know if anyone was listening.")], lead=0.4),
    B(s_june_close, [("JUNE", "Someone was. Someone always is. That's the whole point.")], lead=0.5),
    # ---- NAMES NIGHT ----
    B(s_ed_close, [("EDMUND", "Three lists now. Marrow Sound. Fenwick. Saint Bride's boats. Every name that was ever left behind.")], lead=0.4,
      chapter="Names Night", mus="mystery"),
    B(s_vane_house, [("VANE", "Forty-one towns. One night. Every wall lit. And this time everybody reads.")], lead=0.4),
    B(s_coast_n(0, 41), "And a week later, on the first night of the new moon, the coast lights up. Not thirty-eight lights. Forty-one.", mus="hope", amb=AMB_SEA,
      hud=dict(clock="10:00 PM"), sfx=[(0.4 + k * 0.15, "click", dict(g=0.12)) for k in range(16)]),
    B(s_coast_n(41, 41), "Thousands of people. Every wall from Gullhaven to Saint Bride's. Some of them are reading the names of grandparents they never met.", cam=dict(z=(1.0, 1.08))),
    B(s_radio, [("HALE_R", "This is Tom Hale, on Marrow Sound radio. Ray's station. Reading the names. Starting now.")], lead=0.4, sfx=[(0.1, "static", dict(dur=4, g=0.06))]),
    B(s_wall_reading("GULLHAVEN", 11), [("GULL_R", "Alice Morrow. Jack Morrow. Peter Lyle.")], lead=0.4),
    B(s_wall_reading("PORT HOLLOW", 9), [("TOBIAS_R", "Frank Osei. Maggie Osei. Billy Roan.")], lead=0.4),
    B(s_wall_reading("PORT HOLLOW", 9), "In Port Hollow, Nell reads with one hand holding Tobias's. Her hand is warm now."),
    B(s_wall_reading("KELL BAY", 14), "At Kell Bay, the children take turns. Very slowly. Very carefully. Nobody hurries them."),
    B(s_harbor_lily, "On the harbor wall, Lily climbs onto a crate so everyone can see her. She has one name on a card. She's been practising all week.", mus="tender"),
    B(s_harbor_lily, [("LILY_R", "...Ray Hale.")], lead=0.8, min=3.6),
    B(s_radio, [("HALE_R", "...Thank you, Lily. He'd have liked that.")], lead=0.6),
    B(s_harbor_lily, "After every town finishes, Wren rings the harbor bell. Once.", sfx=[(1.4, "bell", dict(g=0.5)), (3.6, "bell", dict(g=0.4))]),
    B(s_wall_reading("SALTMARSH", 12), "Fenwick's three hundred and forty names. Read by three hundred and forty different voices, one each.", mus="hope"),
    B(s_radio_room_all, [("BRIDGET", "The Connor boys. The crew of the Mary Rose. Old Paddy Walsh. Siobhan and Dan.")], lead=0.4, amb=AMB_IN),
    B(s_radio_room_all, "Bridget reads the boats' names herself. Into the lamp. Into the radio. To the whole coast. Her voice doesn't shake once."),
    B(s_radio, [("EDMUND_R", "And the last names. The engineers who built the walls that didn't hold. Thomas Brandt. William Okafor. Edmund Vane.")], lead=0.4, mus="tender"),
    B(s_ed_close, "He reads his own name last. Then he sits down on the wall and doesn't get up for a long time.", min=4.4),
    # ---- UNDER ----
    B(s_flats_lights, "And on Marrow Sound, under the water, the street lamps come on.", chapter="Listening", amb=AMB_SEA, mus="mystery",
      sfx=[(1.0, "click", dict(g=0.2)), (1.4, "click", dict(g=0.2))]),
    B(s_under_lights, "In drowned Fenwick, window after window. Little lights. Like somebody's home.", amb=dict(deep=0.8, water=0.0, wind=0.0, room=0.0)),
    B(s_under_lights, "They hold on for one breath. One long, warm breath."),
    B(s_under_lights, "And then they go out. Gently. Like someone turning off a lamp before they finally go to sleep.", mus="tender", min=5.0),
    B(s_sea_bow, "Out past the walls, in the beam of forty-one lights, the sea ones bow their heads.", amb=AMB_SEA),
    B(s_maren_close, [("MAREN", "Listen. Do you hear it?")], lead=0.6, min=3.2),
    B(s_sea_bow, "Nothing. No knocking. No humming. No voices. For the first time since all of this began... the sea is quiet.", mus="silence", min=6.0),
    B(s_bridget_close, [("BRIDGET", "...They heard us.")], lead=0.8, min=3.4, mus="hope"),
    B(s_sea_bow, "The sea ones are still there. Still standing. But they don't knock anymore. Once a month they see the lights, and that's enough."),
    B(s_maren_close, [("MAREN", "Goodbye, keeper. Come and visit. Bring the dog.")], lead=0.5),
    # ---- AFTER ----
    B(s_island_cold, "Bridget leaves the lighthouse on. But she leaves the island with you. Vane gives her the best cabin on the boat.", chapter="After", mus="tender",
      amb=AMB_SEA),
    B(s_stains, "The Saltmarsh wall still has its seven pale lines. Nobody paints over them. WE CAME is still there too.", amb=dict(wind=0.3, water=0.3, room=0.0, deep=0.0)),
    B(s_ed_close, [("EDMUND", "I'll read the boats every year. On Names Night. Until I can't. Then Arthur will.")], lead=0.4),
    B(s_vane_house, [("VANE", "And then Lily. She's already asked.")], lead=0.5),
    B(s_bridget_close, [("BRIDGET", "I've never been off the island. What's a cafe like?")], lead=0.4, amb=AMB_IN),
    B(s_cafe, "And on a Sunday morning, in Wren's cafe, table six is full.", mus="hope", amb=AMB_IN, hud=None),
    B(s_cafe, "Bridget has found out what a cafe is like. She's on her third hot chocolate.", cam=dict(z=(1.0, 1.08))),
    B(s_cafe, "Hale, still squinting without his old glasses. June, pretending she isn't checking your temperature. Lily, reading the menu out loud to Radar.",
      cam=dict(z=(1.0, 1.1))),
    B(s_cafe, [("WREN", "Same as always, table six? On the house. Forever, remember.")], lead=0.4),
    B(s_th_final, "June checks anyway. Thirty-seven degrees. Exactly where you belong.", min=4.0),
    B(s_cafe, "Outside the window, the sea goes in and out, the way the sea is supposed to.", cam=dict(z=(1.0, 1.25), c0=(940, 240))),
    B(s_cafe, "And every year, on Names Night, the whole coast lights up. And somewhere under the water, someone is listening.", mus="tender", fadeout=1.0),
    B(s_end, "The Waterline. Thank you for watching.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="hope",
      sfx=[(0.2, "sting", dict(g=0.3, chord=[220, 277.2, 329.6], dur=6)), (0.5, "bell", dict(g=0.25, f=123.5))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 3.0
    coastline(c, t, 41)
    vignette(c, 0.35)
    text(c, "READ", 640, 110, 90, WHITE, 1.0)
    text(c, "THE NAMES", 640, 200, 72, GOLD, 1.0)

def thumb2(c):
    t = 1.0
    c.save(); c.translate(-230, 0); s_bridget_close(c, t, 4.0, None, look=(0.4, 0.0)); c.restore()
    vignette(c, 0.45)
    text(c, "40 YEARS", 990, 300, 70, WHITE, 1.0)
    text(c, "ALONE", 990, 390, 86, SODIUM, 1.0)

def thumb3(c):
    t = 2.0
    island(c, t, "night", lamp=1.0)
    vignette(c, 0.35)
    text(c, "3 THEN 2", 640, 640, 90, WHITE, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 4 finale / series finale (Ep 20) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. The Whole Coast Read The Names Of The Drowned (44 chars)  ← recommended
2. Names Night | The Waterline Series Finale
3. She Kept The Light On For 40 Years

Playlist: **The Waterline | Episode 20**

## Description
Saint Bride's never flooded. On the night of the storm, every boat on the island went out to rescue Marrow Sound and Fenwick, and none came back. One little girl stayed home, and for forty years she kept the lighthouse on and sent three-then-two into the dark.

Then the whole coast lit its walls for Names Night, and every name was read.

Series finale. Thank you for watching all twenty episodes. Which name would you read? Tell us in the comments.

Chapters
{ch}

Previously: Episode 19, I Dived Into A Drowned Town To Find Its Names.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, series finale animation, emotional animation, lighthouse story, stick figure animation, dark survival story, animated mystery, the waterline

## Pinned comment
Thank you for twenty episodes. Who should get their own story next?

## Thumbnails (in this folder)
- thumb1: the whole coast lit with 41 lights. Text "READ / THE NAMES". Recommended main.
- thumb2: Bridget's face, grey hair, warm lamplight. Text "40 YEARS / ALONE".
- thumb3: Saint Bride's island at night with the lighthouse blinking. Text "3 THEN 2".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames (link Episode 1 to restart the series).
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
