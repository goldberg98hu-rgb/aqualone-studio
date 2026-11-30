# THE WATERLINE - Season 4, Episode 17: "Marrow Sound"
from common import *
from core import B
from ep02 import hale, HALE_RIM
from ep05 import vane, june, VANE_RIM, JUNE_RIM
from ep06 import lily, motorboat, YELLOW
from ep08 import thermal_fig
from ep09 import s_june_close, s_hale_close_day, roof_day, SODIUM
from ep12 import edmund, s_ed_close
from ep13 import waves

EP = dict(num=17, file="WL17_Marrow_Sound", title="A Town Comes Out Of The Mud Every Low Tide", card="MARROW SOUND")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "HALE": ("bm_george", 0.92, "narrator", "HALE"),
          "LILY": ("af_sky", 0.95, "child", "LILY"), "EDMUND": ("bm_daniel", 0.84, "narrator", "EDMUND"),
          "RAY_R": ("am_puck", 0.95, "radio", "MARROW SOUND RADIO"), "WREN": ("bf_emma", 0.94, "narrator", "WREN")}
MUD = (0.24, 0.2, 0.15)
MUD_D = (0.15, 0.12, 0.09)
WEED = (0.2, 0.28, 0.16)
AMB_FLATS = dict(wind=0.6, water=0.25, room=0.0, deep=0.0)
AMB_IN = dict(room=0.7, wind=0.2, water=0.0, deep=0.0)

# ---------------- art ----------------
def mudflats(c, t, mood="day", buried=1.0, lamp_on=False, people=(), antenna=True, tide=0.0, eyes=0.0):
    sky(c, t, mood, moon_xy=(1100, 90) if mood == "night" else None)
    c.set_source_rgb(0.18, 0.18, 0.22) if mood != "night" else c.set_source_rgb(0.06, 0.06, 0.1)
    c.move_to(-20, 330); c.line_to(300, 250); c.line_to(420, 360); c.close_path(); c.fill()
    c.move_to(W + 20, 300); c.line_to(980, 240); c.line_to(860, 360); c.close_path(); c.fill()
    g = cairo.LinearGradient(0, 360, 0, H); g.add_color_stop_rgb(0, *mixc(MUD, (0.5, 0.5, 0.55), 0.3)); g.add_color_stop_rgb(1, *MUD_D)
    c.set_source(g); c.rectangle(-20, 360, W + 40, H); c.fill()
    for i in range(9):
        y = 380 + i * i * 4.5
        c.set_source_rgba(0.6, 0.65, 0.7, 0.25); c.save(); c.translate((i * 223) % W, y); c.scale(1.0, 0.18); c.arc(0, 0, 60 + i * 12, 0, 2 * PI); c.restore(); c.fill()
    houses = [(120, 440, 0.6), (330, 420, 0.5), (520, 400, 0.4), (760, 405, 0.42), (930, 425, 0.52), (1110, 450, 0.65)]
    for (x, y, s) in houses:
        h = 120 * s * buried
        c.set_source_rgb(0.2, 0.2, 0.2); c.rectangle(x, y - h, 150 * s, h); c.fill()
        c.set_source_rgb(0.16, 0.18, 0.14); c.move_to(x - 10 * s, y - h); c.line_to(x + 75 * s, y - h - 60 * s); c.line_to(x + 160 * s, y - h); c.close_path(); c.fill()
        c.set_source_rgba(*WEED, 0.9); c.rectangle(x, y - h * 0.35, 150 * s, 10 * s); c.fill()
        wx = x + 40 * s; wy = y - h + 25 * s
        if lamp_on:
            glow(c, wx + 15 * s, wy + 15 * s, 60 * s, SODIUM, 0.4); c.set_source_rgba(1, 0.78, 0.4, 0.9)
        else:
            c.set_source_rgb(0.08, 0.08, 0.08)
        c.rectangle(wx, wy, 30 * s, 30 * s); c.fill()
    for (x, y) in ((250, 470), (640, 440), (1000, 470)):
        c.set_source_rgb(0.12, 0.12, 0.12); c.rectangle(x, y - 110, 6, 110); c.fill(); c.rectangle(x - 16, y - 114, 38, 8); c.fill()
        if lamp_on: glow(c, x + 3, y - 104, 50, SODIUM, 0.5)
    if antenna:
        ax = 640; ay = 300
        c.set_source_rgb(0.25, 0.25, 0.27); c.set_line_width(4)
        c.move_to(ax - 30, ay + 80); c.line_to(ax, ay - 150); c.line_to(ax + 30, ay + 80); c.stroke()
        for k in range(6):
            yy = ay + 80 - k * 38; c.move_to(ax - 30 + k * 5, yy); c.line_to(ax + 30 - k * 5, yy); c.stroke()
        blink = 1.0 if (t % 1.6) < 0.8 else 0.2
        glow(c, ax, ay - 152, 30, RED, 0.6 * blink); c.set_source_rgba(1, 0.2, 0.2, blink); c.arc(ax, ay - 152, 5, 0, 2 * PI); c.fill()
        c.set_source_rgb(0.22, 0.22, 0.24); c.rectangle(ax - 60, ay + 80, 120, 70); c.fill()
    if tide > 0:
        water(c, t, lerp(H + 20, 380, tide), mood, seed=200)
    if eyes > 0:
        for i in range(10):
            under_eyes(c, 80 + i * 120, 600 + (i % 2) * 40, 12, t, eyes, 900 + i)
    for (kind, x, y, s) in people:
        ph = walk(t * 0.9 + x * 0.01)
        if kind == "you": hero(c, x, y, s, ph, 1, t)
        elif kind == "june": june(c, x, y, s, ph, 1, t, tablet=False)
        elif kind == "hale": hale(c, x, y, s, ph, 1, t)
        elif kind == "dog": dog(c, x, y, s, 1, t, "walk")

def s_flats_cold(c, t, d, K): mudflats(c, t, "night", lamp_on=True)
def s_flats_tide(c, t, d, K): mudflats(c, t, "night", lamp_on=True, tide=seg(t, 0.4, d) * 0.4)

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 4  /  EPISODE 1", name=EP["card"])

def kitchen(c, t, extra=None):
    c.set_source_rgb(0.5, 0.42, 0.34); c.paint()
    c.save(); c.translate(640, 360); c.scale(1.35, 1.35); c.translate(-600, -430)
    _kitchen(c, t, extra)
    c.restore()

def _kitchen(c, t, extra=None):
    c.set_source_rgb(0.5, 0.42, 0.34); c.rectangle(-300, -300, W + 600, H + 600); c.fill()
    c.save(); c.rectangle(760, 90, 400, 300); c.clip()
    sky(c, t, "day", moon_xy=None); far_city(c, t, 330, "day", spire_x=1000, beam=False, lit=0.0, spire_scale=0.8)
    c.restore()
    c.set_source_rgb(0.3, 0.24, 0.2); c.set_line_width(14); c.rectangle(760, 90, 400, 300); c.stroke()
    glow(c, 960, 240, 400, (1.0, 0.9, 0.7), 0.25)
    c.set_source_rgb(0.36, 0.26, 0.18); c.rectangle(240, 480, 560, 22); c.fill(); c.rectangle(270, 502, 16, 140); c.fill(); c.rectangle(754, 502, 16, 140); c.fill()
    c.set_source_rgb(0.9, 0.9, 0.88); c.arc(400, 470, 22, PI, 2 * PI); c.fill(); c.arc(620, 470, 22, PI, 2 * PI); c.fill()
    c.set_source_rgb(0.3, 0.28, 0.25); c.rectangle(-300, 640, W + 600, 400); c.fill()
    if extra: extra(c)

def s_kitchen(c, t, d, K):
    def ex(cc):
        hero(cc, 340, 640, 230, SIT, 1, t); lily(cc, 680, 640, 160, SIT, -1, t, eyes="white"); dog(cc, 520, 640, 80, 1, t, "sit")
    kitchen(c, t, ex)

def s_th_normal(c, t, d, K): thermal_fig(c, t, d, "you", 36, 37, "YOU  /  NORMAL")

def s_lily_warm(c, t, d, K):
    vgrad(c, [(0, (0.55, 0.48, 0.4)), (1, (0.35, 0.3, 0.26))])
    x, y, r = 640, 440, 170
    c.set_source_rgb(*YELLOW); c.arc(x, y - 14, r * 1.32, 0, 2 * PI); c.fill()
    face_close(c, t, x=x, y=y, r=r, look=(-0.3, 0.1), light="gold", rimcol=(1.0, 0.9, 0.7), blink_at=(1.2, 3.6))
    c.save(); c.rectangle(0, y + r * 0.5, W, H); c.arc(x, y, r + 8, 0, 2 * PI); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
    c.set_source_rgb(*YELLOW); c.move_to(x - 360, H + 10); c.curve_to(x - 330, y + r * 0.95, x + 330, y + r * 0.95, x + 360, H + 10); c.close_path(); c.fill()
    c.restore()

def s_radio_kitchen(c, t, d, K):
    c.set_source_rgb(0.45, 0.38, 0.32); c.paint()
    glow(c, 640, 360, 500, (1, 0.85, 0.6), 0.15)
    radio(c, 640, 560, 4.0, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.0)
    text(c, "CH 41", 640, 150, 28, (0.25, 0.2, 0.15), 0.8, shadow=False, spacing=6)

def s_radio_night(c, t, d, K):
    c.set_source_rgb(0.05, 0.05, 0.08); c.paint()
    glow(c, 640, 400, 400, (0.4, 0.5, 0.9), 0.12)
    radio(c, 640, 560, 4.0, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.0)
    text(c, "CH 41", 640, 150, 28, (0.7, 0.75, 0.85), 0.7, shadow=False, spacing=6)

def s_hale_roof(c, t, d, K):
    def ex(cc):
        hero(cc, 200, 560, 190, breathe(STAND, t), 1, t); dog(cc, 270, 560, 70, 1, t, "sit")
        june(cc, 980, 560, 175, STAND, -1, t, tablet=False)
    roof_day(c, t, hale_pose=SIT, extra=ex)

def s_hale_photo(c, t, d, K):
    c.set_source_rgb(0.2, 0.17, 0.15); c.paint()
    c.save(); c.translate(640, 360); c.rotate(-0.04)
    c.set_source_rgb(0.9, 0.88, 0.82); c.rectangle(-260, -290, 520, 560); c.fill()
    c.set_source_rgb(0.45, 0.55, 0.6); c.rectangle(-230, -260, 460, 430); c.fill()
    c.restore()
    c.save(); c.translate(640, 360); c.rotate(-0.04); c.translate(-640, -360)
    fig(c, 560, 560, 260, STAND, 1, rim=HALE_RIM, rimw=0.8)
    fig(c, 720, 560, 230, P(a1=(2.6, 0.2), a2=(0.2, 0.2)), -1, rim=(0.9, 0.7, 0.4), rimw=0.8, cap=True)
    c.restore()
    tint(c, (0.62, 0.46, 0.3), 0.25)
    text(c, "TOM & RAY  /  MARROW SOUND", 650, 640, 26, (0.25, 0.2, 0.15), 0.9, shadow=False, spacing=3)

def tide_table(c, t, d):
    c.set_source_rgb(0.88, 0.86, 0.78); c.paint()
    text(c, "MARROW SOUND  /  LOW WATER", 640, 80, 28, (0.2, 0.25, 0.35), 1.0, shadow=False, spacing=3)
    rows = [("MON", "-0.4 M"), ("TUE", "-1.1 M"), ("WED", "-2.6 M"), ("THU", "-1.0 M")]
    for i, (dname, v) in enumerate(rows):
        y = 200 + i * 100
        a = fade(t, 0.3 + i * 0.4, 99, 0.3, 0.1)
        text(c, dname, 460, y, 40, (0.2, 0.25, 0.35), a, shadow=False, spacing=3)
        text(c, v, 800, y, 40, (0.7, 0.12, 0.08) if dname == "WED" else (0.2, 0.25, 0.35), a, shadow=False)
    if t > 2.2:
        c.set_source_rgba(0.7, 0.12, 0.08, 1); c.set_line_width(4); c.rectangle(360, 345, 560, 70); c.stroke()
        text(c, "LOWEST IN 40 YEARS", 640, 600, 30, (0.7, 0.12, 0.08), 1.0, shadow=False, spacing=3)

def s_tide_table(c, t, d, K): tide_table(c, t, d)

def s_drive(c, t, d, K):
    sky(c, t, "sunset", moon_xy=None)
    c.set_source_rgb(0.15, 0.12, 0.16)
    c.move_to(-20, 380); c.line_to(250, 220); c.line_to(500, 360); c.line_to(800, 240); c.line_to(1100, 330); c.line_to(W + 20, 260); c.line_to(W + 20, H); c.line_to(-20, H); c.close_path(); c.fill()
    c.set_source_rgb(0.22, 0.2, 0.22); c.rectangle(-20, 560, W + 40, 40); c.fill()
    x = lerp(-200, 1400, seg(t, 0, d))
    c.set_source_rgb(0.08, 0.08, 0.1); c.rectangle(x - 110, 510, 220, 60); c.fill()
    c.move_to(x - 70, 510); c.line_to(x - 40, 470); c.line_to(x + 60, 470); c.line_to(x + 90, 510); c.close_path(); c.fill()
    c.set_source_rgba(1, 0.8, 0.5, 0.5); c.rectangle(x - 30, 478, 40, 28); c.fill(); c.rectangle(x + 18, 478, 36, 28); c.fill()
    for wx in (x - 70, x + 70):
        c.set_source_rgb(0.03, 0.03, 0.04); c.arc(wx, 572, 22, 0, 2 * PI); c.fill()

def s_sound_view(c, t, d, K):
    mudflats(c, t, "sunset", buried=0.0, antenna=False, tide=0.35)
    c.set_source_rgb(0.25, 0.2, 0.16); c.rectangle(100, 560, 360, 20); c.fill()
    for k in range(5): c.rectangle(120 + k * 80, 580, 12, 140); c.fill()
    hero(c, 280, 560, 170, breathe(STAND, t), 1, t); june(c, 180, 560, 160, STAND, 1, t, tablet=False)
    hale(c, 380, 560, 165, STAND, 1, t); dog(c, 330, 560, 60, 1, t, "sit")

def s_flats_walk(c, t, d, K):
    k = seg(t, 0, d)
    mudflats(c, t, "day", people=[("hale", lerp(100, 300, k), 640, 170), ("june", lerp(180, 380, k), 650, 165), ("you", lerp(260, 460, k), 660, 180), ("dog", lerp(330, 530, k), 660, 64)])

def s_flats_wide(c, t, d, K): mudflats(c, t, "day")
def s_flats_close(c, t, d, K):
    c.set_source_rgb(*MUD); c.paint()
    vgrad(c, [(0, (0.3, 0.26, 0.2)), (1, MUD_D)])
    c.set_source_rgb(0.22, 0.22, 0.22); c.rectangle(200, 100, 600, 520); c.fill()
    c.set_source_rgba(*WEED, 0.9); c.rectangle(200, 380, 600, 40); c.fill()
    for k in range(3):
        c.set_source_rgb(0.1, 0.1, 0.1); c.rectangle(240 + k * 190, 160, 120, 150); c.fill()
    text(c, "MARROW SOUND POST OFFICE", 500, 360, 26, (0.75, 0.72, 0.6), 0.8, shadow=False, spacing=2)
    c.set_source_rgb(0.85, 0.82, 0.72); c.rectangle(860, 300, 240, 160); c.fill()
    text(c, "4 MARCH", 980, 360, 36, (0.6, 0.1, 0.08), 1.0, shadow=False, spacing=3)
    text(c, "CALENDAR", 980, 410, 20, (0.2, 0.2, 0.2), 0.8, shadow=False, spacing=3)
    c.set_source_rgb(*MUD_D); c.rectangle(-20, 560, W + 40, 200); c.fill()

def station(c, t, lamps=1.0, ray=0.0, people=True):
    c.set_source_rgb(0.18, 0.17, 0.16); c.paint()
    c.set_source_rgba(*WEED, 0.6); c.rectangle(0, 470, W, 30); c.fill()
    c.set_source_rgb(0.3, 0.26, 0.22); c.rectangle(380, 380, 520, 20); c.fill()
    c.set_source_rgb(0.12, 0.12, 0.13); c.rectangle(440, 300, 400, 80); c.fill()
    for i in range(12):
        c.set_source_rgba(0.3, 0.9, 0.5, 0.7 * lamps) if (i * 7 + int(t * 3)) % 4 else c.set_source_rgba(1, 0.3, 0.2, 0.7 * lamps)
        c.arc(470 + i * 30, 330, 6, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.2, 0.2, 0.22); c.arc(640, 250, 26, 0, 2 * PI); c.fill(); c.rectangle(636, 270, 8, 40); c.fill()
    glow(c, 640, 250, 60, (1, 0.3, 0.2), 0.4 * lamps * (1 if (t % 1.2) < 0.6 else 0.3))
    text(c, "ON AIR", 640, 190, 30, (1, 0.3, 0.2), lamps * (1 if (t % 1.2) < 0.6 else 0.35), shadow=False, spacing=4)
    if ray > 0:
        fig(c, 640, 500, 220, SIT, 1, rim=(0.9, 0.7, 0.4), rimw=0.8, cap=True, alpha=ray)
    if people:
        hale(c, 220, 640, 220, STAND, 1, t); june(c, 1060, 640, 210, STAND, -1, t, tablet=False)
        hero(c, 1180, 640, 220, STAND, -1, t)
    c.set_source_rgb(0.12, 0.11, 0.1); c.rectangle(-20, 640, W + 40, 120); c.fill()

def s_station(c, t, d, K): station(c, t)
def s_station_empty(c, t, d, K): station(c, t, people=False)

def s_watch(c, t, d, K):
    c.set_source_rgb(0.2, 0.18, 0.16); c.paint()
    glow(c, 640, 360, 300, (0.9, 0.9, 0.8), 0.15)
    c.set_source_rgb(0.85, 0.85, 0.82); c.arc(640, 360, 200, 0, 2 * PI); c.fill()
    c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(6); c.arc(640, 360, 200, 0, 2 * PI); c.stroke()
    a1 = -PI / 2 + (6.25 / 12) * 2 * PI; a2 = -PI / 2 + (15 / 60) * 2 * PI
    c.set_line_width(12); c.move_to(640, 360); c.line_to(640 + 110 * math.cos(a1), 360 + 110 * math.sin(a1)); c.stroke()
    c.set_line_width(6); c.move_to(640, 360); c.line_to(640 + 170 * math.cos(a2), 360 + 170 * math.sin(a2)); c.stroke()
    text(c, "STOPPED", 640, 620, 28, (0.9, 0.85, 0.7), 0.8, spacing=5)

def s_end(c, t, d, K):
    end_card(c, t, d, "WHO IS RAY TALKING TO?", "NEXT: EPISODE 18", "LOW WATER")

BEATS = [
    # ---- COLD OPEN ----
    B(s_flats_cold, "This is Marrow Sound. It went under forty years ago.", fadein=1.0, mus="mystery", amb=AMB_FLATS, chapter="Low water",
      hud=dict(tide="-2.6 M", clock="6:15 PM")),
    B(s_flats_cold, "But on the lowest tides of the year, the water goes out so far... that the town comes back up.", cam=dict(z=(1.0, 1.15))),
    B(s_flats_cold, "Twice a year, maybe. For an hour or two. Then the sea takes it back.", cam=dict(z=(1.15, 1.2))),
    B(s_flats_cold, "Streets of mud. Roofs full of seaweed. Street lamps that turn on by themselves.", cam=dict(z=(1.15, 1.25), c0=(640, 420))),
    B(s_radio_night, [("RAY_R", "Good evening, Marrow Sound! It's a quarter past six on Tuesday the fourth of March. Tide's out. Lovely night for it.")], lead=0.5,
      sfx=[(0.2, "static", dict(dur=6, g=0.1))]),
    B(s_flats_tide, "The fourth of March was forty years ago.", min=3.8, mus="dread", fadeout=0.4, sfx=[(0.5, "surge", dict(dur=3, g=0.25))]),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=123.5))]),
    # ---- HOME ----
    B(s_kitchen, "Two months after the spring tide, you live in the harbor city. In a real flat. With a kitchen.", chapter="Home", mus="tender",
      amb=AMB_IN, fadein=0.4, hud=dict(clock="8:05 AM")),
    B(s_th_normal, "June checks every morning anyway. Thirty-six point eight. Normal. Boringly normal."),
    B(s_th_normal, "June calls it aftercare. You call it breakfast."),
    B(s_kitchen, "Lily comes for breakfast most days. Radar sits between you, pretending he isn't waiting for toast.", cam=dict(z=(1.0, 1.12), c0=(520, 520))),
    B(s_kitchen, "Wren's cafe reopened. Table six has a little brass sign on it now. Nobody else is allowed to sit there."),
    B(s_kitchen, "Vane and Edmund play cards on Sundays. Edmund loses on purpose. Everyone knows.", cam=dict(z=(1.12, 1.0), c0=(520, 520))),
    B(s_lily_warm, [("LILY", "Did the radio do it again last night? The man with the funny voice?")], lead=0.4),
    B(s_kitchen, "It did. Every night since the spring tide. On the channel the three dark towns used to use."),
    B(s_radio_kitchen, [("RAY_R", "...and that was the weather. Rain later, sun tomorrow, tide's out. This is Ray, on Marrow Sound radio. Good night, everybody.")], lead=0.5,
      sfx=[(0.2, "static", dict(dur=7, g=0.08))]),
    B(s_lily_warm, [("LILY", "He sounds nice. He sounds lonely.")], lead=0.5),
    B(s_lily_warm, [("LILY", "Can I come next time? On an adventure?")], lead=0.4),
    B(s_kitchen, "Absolutely not, says everybody in the room at once. Including Radar, probably."),
    # ---- HALE ----
    B(s_hale_roof, "Then one morning, Hale calls you up to his roof. He hasn't watered the tomatoes. That's how you know.", chapter="Tom and Ray", mus="mystery",
      amb=dict(wind=0.3, water=0.1, room=0.0, deep=0.0)),
    B(s_hale_close_day, [("HALE", "I didn't want to say anything until I was sure. I'm sure.")], lead=0.4),
    B(s_hale_photo, [("HALE", "Ray Hale. My little brother. He ran the radio station at Marrow Sound.")], lead=0.5, mus="tender"),
    B(s_hale_photo, [("HALE", "He was on the air the night the water came. He stayed on the air so people would know where to go.")], lead=0.4, cam=dict(z=(1.0, 1.1))),
    B(s_hale_photo, [("HALE", "He played records for the fishing boats. Requests. He read out every single name.")], lead=0.4),
    B(s_hale_close_day, [("HALE", "That's his voice. Forty years. I'd know it anywhere.")], lead=0.5),
    B(s_hale_close_day, [("HALE", "I was supposed to be on the air with him that night. I went to a dance instead.")], lead=0.5),
    B(s_hale_roof, "Hale has never told anyone that. Not in forty years.", mus="tender"),
    B(s_june_close, [("JUNE", "Hale... it might not be him. Things in the water copy voices. You know that. Rule five.")], lead=0.4),
    B(s_hale_close_day, [("HALE", "I know. That's why I need someone who can go and look.")], lead=0.5),
    B(s_hale_roof, "He doesn't say who. He doesn't have to.", cam=dict(z=(1.0, 1.15), c0=(300, 440))),
    B(s_hale_close_day, [("HALE", "And I'm coming. Don't argue. I'm old, I'm not dead.")], lead=0.4),
    # ---- THE TIDE TABLE ----
    B(s_tide_table, [("JUNE", "Marrow Sound. Low water on Wednesday is minus two point six. The lowest in forty years.")], lead=0.4, chapter="The lowest tide", mus="tension"),
    B(s_tide_table, [("JUNE", "That's the night the whole town comes out of the mud. For about two hours.")], lead=0.4),
    B(s_june_close, [("JUNE", "Two hours. Not a minute more. I'm setting an alarm.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "Marrow Sound was on my list. My first attempt. Before the sea ones. Before the deal.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "I built them a wall that didn't hold. They were the town I couldn't save.")], lead=0.4, mus="tender"),
    B(s_ed_close, [("EDMUND", "Be off the mud before the tide turns. Whatever you see. Whatever you hear.")], lead=0.4, mus="dread"),
    # ---- THE ROAD ----
    B(s_drive, "So on Wednesday, Vane lends you his car. You, June, Hale, and Radar.", chapter="The sound", mus="mystery",
      amb=dict(wind=0.4, water=0.2, room=0.0, deep=0.0), hud=dict(tide="+0.4 M", clock="3:40 PM")),
    B(s_drive, "Hale doesn't talk for two hours. Then he talks about Ray for two more."),
    B(s_drive, "Radar rides with his head out of the window the whole way. Some things never change."),
    B(s_drive, [("HALE", "He'd be sixty-two now. Sixty-two. Can you imagine Ray at sixty-two?")], lead=0.4),
    B(s_drive, "The town signs along the coast road get older. Peeling paint. Names you've never heard of."),
    B(s_sound_view, "Marrow Sound is a long, narrow inlet between two cliffs. At high tide it looks like any other water.", amb=AMB_FLATS),
    B(s_sound_view, "Then the tide starts going out. And it doesn't stop.", hud=dict(tide="-1.2 M", clock="5:10 PM"), sfx=[(0.5, "surge", dict(dur=4, g=0.2))]),
    B(s_flats_wide, "And out of the mud... a town.", min=3.6, mus="dread", hud=dict(tide="-2.4 M", clock="5:55 PM"), sfx=[(0.6, "sting", dict(g=0.2))]),
    B(s_flats_wide, "Roofs first. Then windows. Then a radio mast with a red light, still blinking.", cam=dict(z=(1.0, 1.3), c0=(640, 260))),
    B(s_flats_wide, "Marrow Rule one. Be off the flats before the tide turns.", plate=("MARROW RULE 1", "BE OFF THE MUD BEFORE THE TIDE TURNS", "rule", 3.6), min=4.6),
    # ---- THE MUD ----
    B(s_flats_walk, "You walk out onto the mud. It holds. Just.", chapter="The mud", mus="tension", hud=dict(tide="-2.6 M", clock="6:02 PM"),
      sfx=[(0.3, "steps", dict(dur=5, rate=1.2, kind="wet", g=0.35))]),
    B(s_flats_walk, "Every step sucks at your boots. Radar keeps his nose down the whole way. Hale keeps his eyes on the mast."),
    B(s_flats_walk, "There are footprints in the mud already. Bare feet. All going toward the station. None coming back.", mus="dread"),
    B(s_flats_walk, "Radar won't step on them. He walks around every single one."),
    B(s_flats_close, "A post office. A calendar on the wall. Fourth of March. Nobody ever turned the page.", cam=dict(z=(1.0, 1.1))),
    B(s_flats_close, "In the window next door, a table set for dinner. Plates. Cups. All full of mud.", cam=dict(z=(1.1, 1.15))),
    B(s_watch, "Every clock in town stopped at six fifteen.", min=3.6),
    B(s_flats_cold, "And then the street lamps come on. All by themselves. One after another down the street.", mus="dread",
      sfx=[(0.8, "click", dict(g=0.2)), (1.4, "click", dict(g=0.2)), (2.0, "click", dict(g=0.2))]),
    B(s_flats_cold, [("RAY_R", "Evening, Marrow Sound. It's a quarter past six. Tide's out. Lovely night for it.")], lead=0.4, sfx=[(0.2, "static", dict(dur=4, g=0.08))]),
    B(s_flats_cold, "The voice isn't coming from June's radio. It's coming from the mast. From the station. Right in front of you."),
    # ---- THE STATION ----
    B(s_station, "The door of the radio station is open. Inside, the equipment is on. Mud on the floor. The ON AIR light blinking.", chapter="On air", amb=AMB_IN, mus="mystery"),
    B(s_station, "Nobody at the microphone.", min=3.4),
    B(s_station, "On the shelves, records. Hundreds of them. All labelled in the same careful handwriting.", cam=dict(z=(1.0, 1.1))),
    B(s_hale_close_day, [("HALE", "That's his writing.")], lead=0.6, min=3.0),
    B(s_station, [("RAY_R", "...and here's one for the folks up on the hill. Hope you got your boats up. Looks like weather.")], lead=0.4, sfx=[(0.2, "static", dict(dur=4, g=0.06))]),
    B(s_hale_close_day, [("HALE", "Ray? Ray, it's Tom. It's your brother.")], lead=0.6, mus="tender"),
    B(s_station, "The voice stops.", min=3.4, mus="silence"),
    B(s_station, "Then, very quietly, from the speakers:", min=3.4),
    B(s_station, [("RAY_R", "...Tommy?")], lead=0.8, min=3.4),
    B(s_station, [("RAY_R", "Tommy... you sound old."), ("HALE", "So would you, you idiot.")], lead=0.5),
    B(s_hale_close_day, [("HALE", "I'm here. I'm right here, Ray. Where are you?")], lead=0.4),
    B(s_station, [("RAY_R", "I'm right here too, Tommy. I never left the station. I'm just a bit further down than you.")], lead=0.4, mus="dread"),
    B(s_station, [("RAY_R", "Every night I read the names. Everyone who didn't get out. So nobody forgets them.")], lead=0.4),
    B(s_flats_tide, "Outside, June's watch beeps. The tide has turned.", amb=AMB_FLATS, hud=dict(tide="-2.2 M", clock="7:40 PM"), sfx=[(0.3, "tick", dict(g=0.4, f=2000))]),
    B(s_june_close, [("JUNE", "We have to go. Now. Hale. Hale!")], lead=0.3),
    B(s_station, [("RAY_R", "Stay for one song, Tommy. Just one. For old times.")], lead=0.4, amb=AMB_IN),
    B(s_hale_close_day, "Hale looks at the door. Then at the microphone.", min=3.6),
    B(s_station, "He puts his hand on the microphone. The ON AIR light blinks.", min=3.6),
    B(s_station, [("RAY_R", "This one's for my big brother. He was late. But he came.")], lead=0.5),
    B(s_flats_tide, "And out on the flats, in the dark, the water is coming back. Fast. Faster than walking.", mus="panic", amb=AMB_FLATS,
      sfx=[(0.3, "surge", dict(dur=5, g=0.5))], fadeout=0.8),
    B(s_end, "Next time. Episode eighteen. Low Water.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=123.5))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 2.0
    mudflats(c, t, "night", lamp_on=True)
    vignette(c, 0.4)
    text(c, "A TOWN IN", 640, 560, 70, WHITE, 1.0)
    text(c, "THE MUD", 640, 650, 84, (1, 0.78, 0.4), 1.0)

def thumb2(c):
    t = 0.3
    station(c, t, people=False)
    vignette(c, 0.4)
    text(c, "NOBODY AT", 1000, 120, 60, WHITE, 1.0)
    text(c, "THE MIC", 1000, 200, 70, RED, 1.0)

def thumb3(c):
    t = 1.0
    s_hale_photo(c, t, 4.0, None)
    vignette(c, 0.45)
    text(c, "40", 190, 330, 130, WHITE, 1.0)
    text(c, "YEARS", 190, 420, 64, WHITE, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 4, Episode 1 (Ep 17) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. A Town Comes Out Of The Mud Every Low Tide (42 chars)  ← recommended
2. Marrow Sound | The Waterline Season 4
3. The Radio Station Under The Sea Is Still On Air

Playlist: **The Waterline | Episode 17** (start a "Season 4" playlist)

## Description
Two months after the spring tide, you're warm, you have a kitchen, and Lily comes for breakfast. But every night, the radio plays a cheerful voice from Marrow Sound, a town that went under forty years ago. Hale knows the voice. It's his little brother.

On the lowest tide in forty years, the town comes back out of the mud for two hours.

Would you have stayed for one song? Tell us in the comments.

Chapters
{ch}

Previously: Season 3 finale, Every Town On The Coast Turned On A Light. Next: Episode 18, Low Water.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, drowned town, low tide, radio horror animation, stick figure animation, dark survival story, animated mystery, the waterline season 4

## Pinned comment
Marrow rule 1: be off the mud before the tide turns. Should Hale stay for one song?

## Thumbnails (in this folder)
- thumb1: the drowned town on the mudflats with lamps lit and the radio mast blinking. Text "A TOWN IN / THE MUD". Recommended main.
- thumb2: the empty radio station with the ON AIR light. Text "NOBODY AT / THE MIC".
- thumb3: the old photo of Tom and Ray Hale. Text "40 YEARS".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
