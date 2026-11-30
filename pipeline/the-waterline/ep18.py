# THE WATERLINE - Season 4, Episode 18: "Low Water"
from common import *
from core import B
from ep02 import hale, HALE_RIM
from ep05 import vane, june, VANE_RIM
from ep06 import motorboat
from ep09 import s_june_close, s_hale_close_day, SODIUM
from ep13 import waves
from ep17 import mudflats, station, s_hale_photo, MUD, MUD_D, WEED

EP = dict(num=18, file="WL18_Low_Water", title="He Stayed On Air While The Sea Came Back", card="LOW WATER")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "JUNE_R": ("af_bella", 0.95, "radio", "JUNE (RADIO)"),
          "HALE": ("bm_george", 0.92, "narrator", "HALE"), "VANE_R": ("am_onyx", 0.9, "radio", "VANE (RADIO)"),
          "VANE": ("am_onyx", 0.9, "narrator", "VANE"), "RAY_R": ("am_puck", 0.95, "radio", "RAY (ON AIR)")}
AMB_FLATS = dict(wind=0.6, water=0.4, room=0.0, deep=0.0)
AMB_IN = dict(room=0.7, wind=0.2, water=0.3, deep=0.0)

def s_hale_n(c, t, d, K):
    c.set_source_rgb(0.1, 0.1, 0.12); c.paint()
    glow(c, 640, 250, 500, (1, 0.35, 0.25), 0.12)
    face_close(c, t, x=600, look=(0.5, 0.1), light="moon", rimcol=HALE_RIM, blink_at=(1.4, 4.0))
    c.set_source_rgba(0.9, 0.9, 0.9, 0.9); c.set_line_width(5)
    for ex in (568, 678):
        c.new_path(); c.arc(ex, 405, 36, 0, 2 * PI); c.stroke()

def s_rush(c, t, d, K, tide0=0.0, tide1=0.3, people=None):
    k = seg(t, 0, d)
    tide = lerp(tide0, tide1, k)
    ppl = people(k) if people else []
    mudflats(c, t, "night", lamp_on=True, tide=tide, people=ppl)

def run_people(k):
    return [("june", lerp(500, 120, k), 660, 170), ("dog", lerp(560, 180, k), 668, 64), ("you", lerp(620, 900, k), 650, 180)]

def s_rush1(c, t, d, K): s_rush(c, t, d, K, 0.05, 0.2, run_people)
def s_rush2(c, t, d, K): s_rush(c, t, d, K, 0.2, 0.35)

def station_flood(c, t, level=0.0, reading=True, light=1.0, you_x=1100):
    station(c, t, lamps=light, people=False)
    if reading: hale(c, 640, 560, 230, SIT, 1, t)
    hero(c, you_x, 640, 230, breathe(STAND, t), -1, t)
    if level > 0:
        wy = lerp(740, 400, level)
        water(c, t, wy, "night", seed=210, alpha=0.8)
        waves(c, t, wy, amp=6, a=0.5)

def s_st_flood(c, t, d, K, l0=0.0, l1=0.1): station_flood(c, t, lerp(l0, l1, seg(t, 0, d)))
def s_st_a(c, t, d, K): s_st_flood(c, t, d, K, 0.0, 0.1)
def s_st_b(c, t, d, K): s_st_flood(c, t, d, K, 0.1, 0.25)
def s_st_c(c, t, d, K): s_st_flood(c, t, d, K, 0.25, 0.4)
def s_st_d(c, t, d, K): s_st_flood(c, t, d, K, 0.45, 0.75)
def s_st_dark(c, t, d, K): station_flood(c, t, 0.6, light=1.0 - seg(t, 0.5, 1.5))

def names_page(c, t, d, start=0):
    c.set_source_rgb(0.12, 0.1, 0.1); c.paint()
    c.save(); c.translate(640, 380); c.rotate(0.03)
    c.set_source_rgb(0.86, 0.82, 0.7); c.rectangle(-320, -340, 640, 700); c.fill()
    text(c, "MARROW SOUND  /  4 MARCH", 0, -280, 28, (0.3, 0.2, 0.15), 1.0, shadow=False, spacing=3)
    names = ["ALICE MORROW", "JACK MORROW", "PETER LYLE", "SUSAN LYLE", "THE DUNMORE FAMILY", "OLD MRS KEANE", "FRANK OSEI", "MAGGIE OSEI",
             "BILLY ROAN", "THE HARBOURMASTER", "RAY HALE"]
    for i, n in enumerate(names[start:start + 8]):
        a = fade(t, 0.3 + i * 0.5, 999, 0.3, 0.1)
        text(c, n, 0, -200 + i * 62, 30, (0.2, 0.15, 0.12), a, shadow=False, spacing=2)
    c.restore()

def s_names(c, t, d, K): names_page(c, t, d, 0)
def s_names2(c, t, d, K): names_page(c, t, d, 3)

def windows_listen(c, t, d, K):
    mudflats(c, t, "night", lamp_on=True, tide=0.25)
    for (x, y, s) in [(120, 440, 0.6), (330, 420, 0.5), (520, 400, 0.4), (760, 405, 0.42), (930, 425, 0.52), (1110, 450, 0.65)]:
        h = 120 * s
        wx = x + 40 * s; wy = y - h + 25 * s
        c.save(); c.rectangle(wx, wy, 30 * s, 30 * s); c.clip()
        climber(c, wx + 15 * s, wy + 80 * s, 70 * s, STAND, 1, t, a=0.9)
        c.restore()
    glow(c, 640, 150, 300, SODIUM, 0.08)

def s_windows(c, t, d, K): windows_listen(c, t, d, K)

def mast(c, t, d, level=0.5, beam=0.0, boat=0.0, climb=0.0):
    sky(c, t, "night", moon_xy=(1100, 90))
    ax = 640
    c.set_source_rgb(0.3, 0.3, 0.33); c.set_line_width(8)
    c.move_to(ax - 90, 760); c.line_to(ax, 60); c.line_to(ax + 90, 760); c.stroke()
    c.set_line_width(4)
    for k in range(12):
        yy = 760 - k * 58; w = 90 * (1 - (760 - yy) / 700.0)
        c.move_to(ax - w, yy); c.line_to(ax + w, yy); c.stroke()
    blink = 1.0 if (t % 1.6) < 0.8 else 0.2
    glow(c, ax, 58, 40, RED, 0.6 * blink); c.set_source_rgba(1, 0.2, 0.2, blink); c.arc(ax, 58, 7, 0, 2 * PI); c.fill()
    wy = lerp(760, 300, level)
    y_you = min(wy - 30, lerp(560, 320, climb))
    hale(c, ax - 20, y_you + 10, 150, P(a1=(2.6, 0.3), a2=(2.4, 0.3)), 1, t)
    hero(c, ax + 30, y_you - 50, 160, P(a1=(2.6, 0.3), a2=(1.6, 0.6)), -1, t)
    water(c, t, wy, "night", seed=211, refl=((ax, (1, 0.3, 0.2), 0.3, 80),))
    waves(c, t, wy, amp=12, a=0.35)
    if boat > 0:
        bx = lerp(1400, 900, boat)
        top = motorboat(c, bx, wy, 0.9, t, lamp=1.0)
        vane(c, bx + 30, top, 110, STAND, -1, t)
    if beam > 0:
        c.save(); c.translate(lerp(1400, 900, boat) - 60, wy - 60); c.rotate(PI + 0.25)
        g = cairo.LinearGradient(0, 0, 700, 0); g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.5 * beam); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0)
        c.set_source(g); c.move_to(0, -8); c.line_to(700, -120); c.line_to(700, 120); c.line_to(0, 8); c.close_path(); c.fill()
        c.restore()

def s_mast_climb(c, t, d, K): mast(c, t, d, level=lerp(0.3, 0.45, seg(t, 0, d)), climb=seg(t, 0, d) * 0.5)
def s_mast_high(c, t, d, K): mast(c, t, d, level=lerp(0.45, 0.6, seg(t, 0, d)), climb=0.5 + 0.3 * seg(t, 0, d))
def s_mast_wait(c, t, d, K): mast(c, t, d, level=0.62, climb=0.85)
def s_mast_boat(c, t, d, K): mast(c, t, d, level=0.65, climb=0.85, boat=seg(t, 0.2, d), beam=seg(t, 0.4, d))

def s_pier_june(c, t, d, K):
    sky(c, t, "night", moon_xy=(1100, 90))
    water(c, t, 520, "night", seed=212)
    c.set_source_rgb(0.25, 0.2, 0.16); c.rectangle(-20, 500, 600, 22); c.fill()
    for k in range(6): c.rectangle(20 + k * 100, 522, 12, 200); c.fill()
    june(c, 300, 500, 230, P(a1=(1.4, 0.4), a2=(1.6, 0.3)), 1, t, tablet=False)
    dog(c, 420, 500, 80, 1, t, "stand")
    radio(c, 360, 380, 1.2, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.3)
    glow(c, 640, 300, 60, RED, 0.4 * (1 if (t % 1.6) < 0.8 else 0.2))

def s_dawn(c, t, d, K):
    sky(c, t, "dawn", moon_xy=None)
    glow(c, 640, 360, 500, (1, 0.75, 0.45), 0.4)
    c.set_source_rgb(0.2, 0.18, 0.24)
    c.move_to(-20, 330); c.line_to(300, 250); c.line_to(420, 360); c.close_path(); c.fill()
    c.move_to(W + 20, 300); c.line_to(980, 240); c.line_to(860, 360); c.close_path(); c.fill()
    water(c, t, 360, "dawn", seed=213, refl=((640, (1, 0.75, 0.45), 0.6, 300),))
    ax = 640
    c.set_source_rgb(0.2, 0.2, 0.24); c.set_line_width(3); c.move_to(ax - 8, 360); c.line_to(ax, 300); c.line_to(ax + 8, 360); c.stroke()

def s_pier_dawn(c, t, d, K):
    s_dawn(c, t, d, K)
    c.set_source_rgb(0.25, 0.2, 0.16); c.rectangle(-20, 560, 700, 22); c.fill()
    for k in range(7): c.rectangle(20 + k * 100, 582, 12, 200); c.fill()
    hale(c, 220, 560, 200, SIT, 1, t)
    c.set_source_rgba(0.4, 0.3, 0.3, 1); c.rectangle(170, 430, 80, 100); c.fill()
    hero(c, 380, 560, 210, breathe(STAND, t), 1, t); june(c, 480, 560, 200, STAND, 1, t, tablet=False)
    vane(c, 580, 560, 210, STAND, -1, t); dog(c, 300, 560, 70, 1, t, "sit")

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 4  /  EPISODE 2", name=EP["card"])

def s_end(c, t, d, K):
    end_card(c, t, d, "WHAT ARE THE OTHER TWO TOWNS WAITING FOR?", "NEXT: EPISODE 19", "THE WAITING TOWNS")

BEATS = [
    # ---- COLD OPEN ----
    B(s_rush1, "The tide has turned. And on Marrow Sound, the sea doesn't come back slowly.", fadein=0.6, mus="panic", amb=AMB_FLATS,
      chapter="The tide turns", hud=dict(tide="-2.1 M", clock="7:41 PM"), sfx=[(0.3, "surge", dict(dur=5, g=0.5)), (0.4, "steps", dict(dur=5, rate=2.4, kind="wet", g=0.35))]),
    B(s_rush1, "It runs. Across the flats. Faster than you can.", sfx=[(0.5, "splash", dict(g=0.3))]),
    B(s_rush1, "The flats that took an hour to walk across will be underwater in twenty minutes.", cam=dict(z=(1.0, 1.1))),
    B(s_rush2, "June and Radar are running for the pier. You're running the other way. Back to the station. Back for Hale.", sfx=[(0.6, "surge", dict(dur=4, g=0.4))]),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=123.5))]),
    # ---- ONE SONG ----
    B(s_st_a, "Hale is sitting at the microphone. His hand on the switch. He doesn't look up when you come in.", chapter="One song", mus="tender", amb=AMB_IN,
      hud=dict(tide="-1.8 M", clock="7:46 PM")),
    B(s_hale_n, [("HALE", "Five minutes. Give me five minutes with my brother.")], lead=0.4),
    B(s_st_a, "The station smells of salt and old paper. The records on the shelves are bone dry. Somehow.", cam=dict(z=(1.0, 1.1))),
    B(s_hale_n, [("HALE", "Ray, the water's coming in."), ("RAY_R", "It always does about now, Tommy. Don't worry. It's only the sea.")], lead=0.4),
    B(s_st_a, "There's water coming under the door. Ankle deep. You look at it. You look at Hale.", sfx=[(0.4, "bubbles", dict(dur=3, g=0.15))]),
    B(s_st_a, "You give him five minutes.", min=3.4),
    B(s_st_b, [("RAY_R", "Is somebody with you, Tommy?"), ("HALE", "A friend. The one who walked out of the water.")], lead=0.4),
    B(s_st_b, [("RAY_R", "Tommy. Do you remember the request show? Saturday nights. You used to bring the sandwiches.")], lead=0.4, sfx=[(0.2, "static", dict(dur=5, g=0.06))]),
    B(s_hale_n, [("HALE", "Cheese and pickle. You hated pickle.")], lead=0.5),
    B(s_st_b, [("RAY_R", "I ate them anyway. Every week. Because you made them.")], lead=0.5),
    B(s_st_b, "Hale laughs. You've never heard Hale laugh like that. Like somebody much younger.", cam=dict(z=(1.0, 1.12), c0=(640, 460))),
    B(s_st_b, "He takes his glasses off and wipes them. It isn't seawater he's wiping off."),
    B(s_pier_june, [("JUNE_R", "Hale! The water's at the second lamp post! Get out of there!")], lead=0.3, amb=AMB_FLATS, sfx=[(0.1, "static", dict(dur=3, g=0.08))]),
    B(s_pier_june, "June is on the pier, soaked to the waist, holding Radar's collar with one hand and the radio with the other."),
    B(s_pier_june, [("JUNE", "He keeps pulling toward the station. I can barely hold him.")], lead=0.4),
    # ---- THE NAMES ----
    B(s_st_b, [("RAY_R", "Tommy. Before you go. Will you read them with me? The names? I've never had anyone to read them with.")], lead=0.4,
      chapter="The names", amb=AMB_IN, mus="tender"),
    B(s_hale_n, "Hale looks at you.", min=3.0),
    B(s_st_c, "The water is up to your knees now. You nod.", hud=dict(tide="-1.4 M", clock="7:52 PM"), sfx=[(0.4, "surge", dict(dur=3, g=0.2))]),
    B(s_names, [("RAY_R", "Alice Morrow. Jack Morrow."), ("HALE", "Peter Lyle. Susan Lyle.")], lead=0.4),
    B(s_names, [("RAY_R", "Peter ran the chip shop. Best chips on the coast.")], lead=0.4),
    B(s_names, [("RAY_R", "The Dunmore family. All six of them."), ("HALE", "Old Mrs Keane. She taught us both to swim.")], lead=0.4),
    B(s_names, [("HALE", "She threw me in the harbour and said: swim. So I swam.")], lead=0.4),
    B(s_windows, "Outside, in every window on the flats, someone is standing. Listening. They've come to hear their names.", amb=AMB_FLATS, mus="mystery",
      sfx=[(0.6, "eyes", dict(g=0.2))]),
    B(s_windows, "Their eyes aren't red. They're not anything. They're just... listening.", cam=dict(z=(1.0, 1.15))),
    B(s_windows, "With every name, the light in one window gets a little brighter."),
    B(s_windows, "Nobody outside moves. Nobody knocks. They just stand in the light and listen.", cam=dict(z=(1.05, 1.12))),
    B(s_names2, [("RAY_R", "Frank Osei. Maggie Osei."), ("HALE", "Billy Roan. The harbourmaster.")], lead=0.4, amb=AMB_IN),
    B(s_names2, "Some of the names Hale knows. Some he doesn't. He reads them all the same way."),
    B(s_st_c, "The water's at your waist. Hale's chair is floating. He keeps reading.", sfx=[(0.4, "bubbles", dict(dur=3, g=0.2))]),
    B(s_names2, "And then there's only one name left on the page.", min=3.6, mus="silence"),
    B(s_hale_n, [("HALE", "...Ray Hale.")], lead=0.8, min=3.6),
    B(s_st_c, [("RAY_R", "That's me. That's the lot, then.")], lead=0.6, mus="tender"),
    B(s_st_c, [("RAY_R", "Thank you, Tommy. Forty years I've been reading those on my own. I think they can rest now.")], lead=0.4),
    B(s_hale_n, [("HALE", "Ray, I'm sorry. I should have been here. I went to a stupid dance.")], lead=0.4),
    B(s_st_c, [("RAY_R", "Tommy, if you'd been here, you'd be down here with me. I'm glad you went to the dance.")], lead=0.4),
    B(s_st_c, [("RAY_R", "Did you dance with anyone nice?"), ("HALE", "...Yes. I married her.")], lead=0.5),
    B(s_st_c, [("RAY_R", "Then it was the best night of your life. Don't you dare be sorry for it.")], lead=0.5),
    B(s_st_c, [("RAY_R", "Will you keep reading them, Tommy? Once a year? Somebody should."), ("HALE", "Every year. I promise.")], lead=0.4),
    B(s_st_dark, [("RAY_R", "This is Ray Hale, on Marrow Sound radio. Signing off.")], lead=0.6, mus="silence"),
    B(s_st_dark, "The ON AIR light goes out.", min=3.6, sfx=[(0.6, "click", dict(g=0.4)), (0.7, "static", dict(dur=1.0, g=0.15))]),
    B(s_pier_june, "Far away on the pier, Radar barks once. Like he heard it.", sfx=[(0.6, "bark", dict(g=0.25, seed=51))]),
    B(s_windows, "Across the flats, one by one, the windows go dark.", amb=AMB_FLATS, sfx=[(0.8, "click", dict(g=0.15)), (1.6, "click", dict(g=0.15)), (2.4, "click", dict(g=0.15))]),
    # ---- THE MAST ----
    B(s_st_d, "Then the water is at your chest. And you remember you're thirty-seven degrees now. The sea can drown you now.", chapter="The mast", mus="panic", amb=AMB_IN,
      hud=dict(tide="-0.6 M", clock="8:05 PM"), sfx=[(0.3, "surge", dict(dur=4, g=0.5))]),
    B(s_st_d, "Rule one. Never go in the water. It applies to you again.", plate=("RULE 1", "NEVER GO IN THE WATER", "rule", 3.4), min=4.4),
    B(s_st_d, "The door is under. There's only one way. Up.", sfx=[(0.5, "bubbles", dict(dur=3, g=0.3))]),
    B(s_mast_climb, "You get Hale out through the roof hatch and onto the radio mast.", amb=AMB_FLATS, sfx=[(0.3, "steps", dict(dur=4, rate=1.4, kind="metal", g=0.35))]),
    B(s_mast_climb, "Your hands are cold. Not eleven-degrees cold. Just ordinary, human cold. It hurts more than you remember.", mus="tension"),
    B(s_mast_climb, [("HALE", "I'm seventy-one years old! I can't climb a radio mast!"), ("HALE", "...Apparently I can.")], lead=0.4),
    B(s_mast_climb, "Halfway up, Hale's glasses fall into the sea. He says something very rude about it.", sfx=[(0.6, "plop", dict(g=0.3))]),
    B(s_mast_high, "The sea climbs with you. Rung by rung.", sfx=[(0.4, "surge", dict(dur=4, g=0.4))]),
    B(s_mast_high, "Wave after wave slaps the mast. Each one a little higher than the last.", sfx=[(0.5, "splash", dict(g=0.35)), (2.0, "splash", dict(g=0.35))]),
    B(s_mast_high, "Below you, the town is gone. Roofs. Lamps. The station. All of it. Back under the sea.", mus="dread", cam=dict(z=(1.0, 1.1))),
    B(s_pier_june, [("JUNE_R", "Vane! Vane, are you there? They're on the mast! The water's still coming!")], lead=0.3, sfx=[(0.1, "static", dict(dur=4, g=0.1))]),
    B(s_pier_june, [("VANE_R", "I'm in the sound. I'm coming. Tell them to hold on.")], lead=0.4),
    B(s_pier_june, [("VANE_R", "I can see the red light on the mast. Keep it blinking. I'm following it.")], lead=0.4),
    B(s_mast_wait, "Hold on. You've done this before. With both hands.", mus="tension"),
    B(s_mast_wait, "Somewhere under your feet, under the water, a red light flickers. Once.", sfx=[(0.6, "click", dict(g=0.2))]),
    B(s_mast_wait, [("HALE", "You know, I always wanted to see the view from up here.")], lead=0.4),
    B(s_mast_wait, "It's pitch black. There is no view. You both laugh anyway.", sfx=[(0.5, "surge", dict(dur=3, g=0.3))]),
    B(s_mast_boat, "Then a searchlight. Swinging across the water. Finding you.", mus="hope", sfx=[(0.3, "whoosh", dict(dur=1.2, g=0.2)), (0.6, "growl", dict(dur=3, g=0.15, f0=80))]),
    B(s_mast_boat, [("VANE", "Need a lift?")], lead=0.5, min=3.0),
    # ---- DAWN ----
    B(s_pier_dawn, "At dawn, the sound is just water again. Calm. Grey. A red light blinking where the top of the mast sticks out.", chapter="Dawn", mus="tender",
      amb=dict(water=0.5, wind=0.3, room=0.0, deep=0.0), hud=dict(tide="+1.9 M", clock="6:10 AM")),
    B(s_pier_dawn, "Hale sits on the pier in a blanket and watches it blink for a long time.", cam=dict(z=(1.0, 1.15), c0=(300, 470))),
    B(s_june_close, [("JUNE", "Two hours. I said two hours.")], lead=0.4),
    B(s_pier_dawn, [("VANE", "Edmund's going to want to hear all of this. He's going to feel terrible."), ("HALE", "Good. He should.")], lead=0.4),
    B(s_hale_n, [("HALE", "He was always better on the radio than in person. Shy, in person. Brave on the air.")], lead=0.4),
    B(s_hale_n, [("HALE", "Thank you. For the five minutes.")], lead=0.6, min=3.2),
    B(s_pier_dawn, "Radar puts his head on Hale's knee. Hale lets him."),
    B(s_pier_dawn, "Vane gives you the boat's last dry blanket and keeps one hand on your shoulder, the whole time, without saying anything."),
    B(s_dawn, "And then the mast light stops blinking. Just for a second. And then it blinks again. Three, then two.", mus="mystery", sfx=[(1.6, "click", dict(g=0.2))]),
    B(s_june_close, [("JUNE", "That's the sea ones' rhythm. Three, then two. Why would a radio mast blink that?")], lead=0.4),
    B(s_pier_june, "June's radio crackles. Not Ray's voice. Not anyone's voice. Just a signal. Three, then two. Over and over.",
      sfx=[(0.5, "static", dict(dur=4, g=0.12))]),
    B(s_pier_dawn, "Hale listens for a long time. Then he goes very pale.", mus="dread"),
    B(s_hale_n, [("HALE", "That's not Ray. That's Ray's code. The one he taught me when we were boys.")], lead=0.4),
    B(s_hale_n, [("HALE", "Three, then two. It means: they're not drowned. They're waiting.")], lead=0.6, min=4.0, fadeout=0.8),
    B(s_end, "Next time. Episode nineteen. The Waiting Towns.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=123.5))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 2.0
    mast(c, t, 4.0, level=0.62, climb=0.85)
    vignette(c, 0.4)
    text(c, "THE SEA", 280, 140, 76, WHITE, 1.0)
    text(c, "CLIMBS", 280, 230, 86, (0.45, 0.8, 1.0), 1.0)

def thumb2(c):
    t = 1.0
    names_page(c, 6.0, 8.0, 3)
    vignette(c, 0.4)

def thumb3(c):
    t = 0.3
    station_flood(c, t, 0.35)
    vignette(c, 0.4)
    text(c, "ONE LAST", 1000, 110, 64, WHITE, 1.0)
    text(c, "SONG", 1000, 190, 80, RED, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 4, Episode 2 (Ep 18) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. He Stayed On Air While The Sea Came Back (40 chars)  ← recommended
2. Low Water | The Waterline Season 4
3. Two Brothers Read The Names Of A Drowned Town

Playlist: **The Waterline | Episode 18**

## Description
The tide has turned on Marrow Sound and the sea is running back across the flats. Hale won't leave the microphone until he has read the names with his brother, Ray, one last time.

And you're thirty-seven degrees now. The sea can drown you again.

Would you have given Hale his five minutes? Tell us in the comments.

Chapters
{ch}

Previously: Episode 17, A Town Comes Out Of The Mud Every Low Tide. Next: Episode 19, The Waiting Towns.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, drowned town, radio station, brothers, emotional animation, stick figure animation, dark survival story, the waterline season 4

## Pinned comment
Three, then two: they're not drowned, they're waiting. What are the other two towns waiting for?

## Thumbnails (in this folder)
- thumb1: you and Hale clinging to the radio mast as the sea rises. Text "THE SEA / CLIMBS". Recommended main.
- thumb2: the list of Marrow Sound's names ending in RAY HALE (no text needed).
- thumb3: Hale at the microphone in the flooding station, ON AIR lit. Text "ONE LAST / SONG".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
