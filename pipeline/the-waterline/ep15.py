# THE WATERLINE - Season 3, Episode 15: "Spring Tide"
from common import *
from core import B
from ep05 import vane, june, VANE_RIM, JUNE_RIM
from ep07 import s_radio
from ep08 import thermal_fig
from ep09 import s_june_close, SODIUM
from ep11 import bubbles_up, rays
from ep12 import edmund, s_ed_close, s_vane_house
from ep13 import sea_eyes, sea_one, waves, lighthouse, keeper_room, beam_sea, cross, wall_close, SEA_G, SEA_RIM, AMB_SEA, AMB_IN
from ep14 import maren, s_maren_close, sea_floor, s_lily_phone

EP = dict(num=15, file="WL15_Spring_Tide", title="Forty-One Towns Got The Same Radio Call", card="SPRING TIDE")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "VANE": ("am_onyx", 0.9, "narrator", "VANE"), "VANE_R": ("am_onyx", 0.9, "radio", "VANE (RADIO)"),
          "EDMUND": ("bm_daniel", 0.84, "narrator", "EDMUND"), "MAREN": ("bf_lily", 0.9, "narrator", "MAREN"),
          "LILY_R": ("af_sky", 0.95, "radio", "LILY (RADIO)"), "HALE_R": ("bm_george", 0.92, "radio", "HALE (RADIO)"),
          "TOBIAS_R": ("bm_lewis", 0.92, "radio", "TOBIAS (RADIO)"), "NELL_R": ("bf_isabella", 0.9, "radio", "NELL (RADIO)"),
          "GULL_R": ("am_eric", 0.92, "radio", "GULLHAVEN (RADIO)"), "BRACK_R": ("af_nova", 0.92, "radio", "BRACK POINT (RADIO)"),
          "SAND_R": ("am_liam", 0.92, "radio", "SANDS END (RADIO)"), "JUNE_R": ("af_bella", 0.95, "radio", "JUNE (RADIO)"), "SEA": ("af_sky", 0.8, "far", None)}
AMB_UNDER = dict(deep=0.9, water=0.0, wind=0.0, room=0.0)

def s_th_drop(c, t, d, K): thermal_fig(c, t, d, "you", 21, 17, "YOU")
def s_th_drop2(c, t, d, K): thermal_fig(c, t, d, "you", 17, 13, "YOU")
def s_th_drop3(c, t, d, K): thermal_fig(c, t, d, "you", 13, 11, "YOU")

def arch_you(c, t, d, tide=0.0, cold=0.0, maren_on=False):
    sea_floor(c, t, d, walk_k=0.0, tide_eyes=tide, rows=1.0, maren_on=False, you_on=False)
    ax = 640 + 0
    c.set_source_rgba(0.6, 0.8, 1.0, 0.25 * cold); c.rectangle(-20, -20, W + 40, H + 40); c.fill()
    j = fig(c, 640, 610, 240, P(a1=(1.9, 0.3), a2=(1.2, 0.3)), 1, rim=mixc(GOLD, (0.6, 0.8, 1.0), cold), rimw=1.3)
    if maren_on: maren(c, 420, 640, 220, STAND, 1, t)
    if tide > 0:
        c.set_source_rgba(0.0, 0.02, 0.03, 0.6 * tide); c.arc(980, 380, 340 * tide, 0, 2 * PI); c.fill()
        sea_eyes(c, 980, 330, 70 * tide + 10, t, tide, 801)

def s_arch(c, t, d, K): arch_you(c, t, d, cold=0.2)
def s_arch_cold(c, t, d, K): arch_you(c, t, d, cold=0.4 + 0.4 * seg(t, 0, d))
def s_arch_tide(c, t, d, K): arch_you(c, t, d, tide=seg(t, 0.3, d), cold=0.8)
def s_arch_maren(c, t, d, K): arch_you(c, t, d, cold=0.2, maren_on=True)

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 3  /  EPISODE 3", name=EP["card"])

def s_keeper_all(c, t, d, K):
    keeper_room(c, t, people=False)
    maren(c, 640, 640, 230, SIT, -1, t)
    hero(c, 300, 640, 220, breathe(STAND, t), 1, t); june(c, 180, 640, 205, STAND, 1, t, tablet=False)
    vane(c, 960, 640, 220, STAND, -1, t); edmund(c, 1080, 640, 190, P(lean=0.2), -1, t); dog(c, 520, 640, 70, 1, t, "sit")

PINS = [(470 + 40 * math.sin(i * 1.7) + (i * 37) % 600 * (0.3 if i % 3 else 1.0), 90 + (i * 61) % 560) for i in range(41)]
def coast_map(c, t, lit_n=0, flash=None, count=True):
    c.set_source_rgb(0.22, 0.17, 0.13); c.paint()
    c.set_source_rgb(0.86, 0.82, 0.7); c.rectangle(80, 60, 1120, 600); c.fill()
    c.set_source_rgba(0.25, 0.4, 0.6, 0.4); c.move_to(80, 60); c.line_to(500, 60); c.curve_to(420, 200, 560, 330, 470, 460); c.curve_to(420, 560, 520, 620, 480, 660); c.line_to(80, 660); c.close_path(); c.fill()
    for i, (x, y) in enumerate(PINS):
        if i < lit_n:
            glow(c, x, y, 30, (1, 0.85, 0.4), 0.6); c.set_source_rgb(1, 0.85, 0.35)
        else:
            c.set_source_rgb(0.8, 0.1, 0.08)
        c.arc(x, y, 8, 0, 2 * PI); c.fill()
    if not count: return
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(110, 560, 230, 80); c.fill()
    text(c, "%d / 41" % lit_n, 225, 615, 44, (1, 0.85, 0.4), 1.0, spacing=2)

def s_map0(c, t, d, K): coast_map(c, t, 0)
def s_map_n(n0, n1):
    def f(c, t, d, K): coast_map(c, t, int(lerp(n0, n1, seg(t, 0.3, d - 0.3))))
    return f

def s_radio_room(c, t, d, K):
    keeper_room(c, t, people=False)
    vane(c, 760, 640, 240, SIT, -1, t)
    radio(c, 620, 470, 1.6, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.0)
    june(c, 1000, 640, 210, STAND, -1, t, tablet=False)

def wall_people(c, t, d, town="SALTMARSH", lamps=1.0, n=9, mood="night", tide=0.8, people=None):
    sky(c, t, mood, moon_xy=(1100, 90))
    wy = lerp(520, 400, tide)
    water(c, t, wy, mood, seed=180)
    waves(c, t, wy, amp=14, a=0.35)
    c.set_source_rgb(0.4, 0.4, 0.42); c.rectangle(-20, 470, W + 40, 300); c.fill()
    c.set_source_rgb(0.48, 0.48, 0.5); c.rectangle(-20, 462, W + 40, 14); c.fill()
    if people is None:
        for i in range(n):
            x = 90 + i * (1100 / max(1, n - 1)); s = 140 + 20 * ((i * 7) % 3)
            j = fig(c, x, 470, s, P(a1=(2.6 + 0.1 * (i % 2), 0.2), a2=(0.15, 0.2)), -1, rim=(0.9, 0.8, 0.6), rimw=0.7)
            if lamps > 0:
                lx, ly = j["hand1"]
                glow(c, lx, ly, 90, SODIUM, 0.5 * lamps); c.set_source_rgba(1, 0.8, 0.45, lamps); c.rectangle(lx - 7, ly, 14, 20); c.fill()
    else:
        people(c)
    text(c, town, 640, 680, 30, WHITE, 0.85, spacing=6)

def s_wall_salt(c, t, d, K):
    def ppl(cc):
        june(cc, 300, 470, 170, P(a1=(1.9, 0.3), a2=(0.2, 0.2)), 1, t, tablet=False)
        vane(cc, 520, 470, 180, P(a1=(1.9, 0.3), a2=(0.2, 0.2)), 1, t)
        edmund(cc, 700, 470, 160, P(lean=0.2, a1=(1.9, 0.3)), 1, t)
        dog(cc, 400, 470, 66, 1, t, "sit")
        for lx, ly in ((345, 365), (570, 360), (745, 380)):
            glow(cc, lx, ly, 90, SODIUM, 0.5); cc.set_source_rgba(1, 0.8, 0.45, 1); cc.rectangle(lx - 7, ly - 10, 14, 20); cc.fill()
    wall_people(c, t, d, "SALTMARSH", people=ppl, tide=0.6 + 0.4 * seg(t, 0, d))

def s_wall_dark(c, t, d, K): wall_people(c, t, d, "GULLHAVEN", lamps=0.0, n=7)

def s_rope(c, t, d, K):
    c.set_source_rgb(0.08, 0.08, 0.12); c.paint()
    sky(c, t, "sunset", moon_xy=None)
    c.set_source_rgb(0.3, 0.3, 0.32); c.rectangle(-20, 520, W + 40, 200); c.fill()
    water(c, t, 560, "sunset", x0=700, seed=181)
    june(c, 420, 520, 230, P(a1=(1.3, 0.4), a2=(1.2, 0.4)), 1, t, tablet=False)
    hero(c, 700, 520, 240, breathe(STAND, t), -1, t)
    maren(c, 880, 560, 230, STAND, -1, t)
    c.set_source_rgb(0.85, 0.78, 0.6); c.set_line_width(5); c.move_to(470, 380); c.curve_to(560, 450, 640, 420, 700, 420); c.stroke()
    dog(c, 300, 520, 80, 1, t, "sit")

def s_tide_gap(c, t, d, K):
    sea_floor(c, t, d, tide_eyes=1.0, rows=1.0, maren_on=False, you_on=False)
    k = seg(t, 0.3, d)
    c.set_source_rgba(0.0, 0.02, 0.03, 0.85); c.move_to(W + 20, 100); c.curve_to(1000, 200, 900 - 300 * k, 400, 800 - 400 * k, 620); c.line_to(W + 20, 640); c.close_path(); c.fill()
    sea_eyes(c, 1000 - 300 * k, 300 + 100 * k, 60, t, 1.0, 802)

def s_end(c, t, d, K):
    end_card(c, t, d, "WILL THE COAST LIGHT UP?", "NEXT: EPISODE 16 (FINALE)", "FORTY-ONE LIGHTS")

BEATS = [
    # ---- COLD OPEN ----
    B(s_th_drop, "Twenty-one degrees. Twenty. Nineteen.", fadein=0.8, mus="dread", amb=AMB_UNDER, chapter="Cold again",
      hud=dict(tide="+5.1 M", clock="11:52 PM"), sfx=[(0.4, "heart", dict(dur=5, bpm=60, g=0.35))]),
    B(s_th_drop2, "Seventeen. Fifteen. Thirteen.", sfx=[(0.4, "heart", dict(dur=5, bpm=52, g=0.35))]),
    B(s_arch_cold, "This is what it costs to stand in one of the arches. The cold comes back, like an old coat you thought you'd thrown away."),
    B(s_arch_cold, "And the spring tide is almost here.", min=3.6, cam=dict(z=(1.0, 1.15))),
    B(s_arch_cold, "Down here there's no clock. Just the tide, pressing on your back.", cam=dict(z=(1.15, 1.2))),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=110))]),
    # ---- THE IDEA ----
    B(s_keeper_all, "Two days earlier. Morning. Maren finally tells you the thing she was too afraid to try.", chapter="The idea", mus="mystery", amb=AMB_IN,
      hud=dict(tide="+0.9 M", clock="8:10 AM"), fadein=0.4),
    B(s_keeper_all, "Radar watches Maren the whole time. He has decided she's family.", cam=dict(z=(1.05, 1.12), c0=(580, 480))),
    B(s_maren_close, [("MAREN", "The light was never so they could see us. It's how they know somebody up here is listening.")], lead=0.4),
    B(s_maren_close, [("MAREN", "One light. One keeper. For fifty years. It was never enough. It was never meant to be one person.")], lead=0.4),
    B(s_vane_house, [("VANE", "Then what was it meant to be?")], lead=0.5, min=3.0),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(0.3, 0.0)), [("MAREN", "Everyone. Everyone who lives behind a wall.")], lead=0.6, mus="tender"),
    B(s_ed_close, [("EDMUND", "...Fifty years. And I could have just asked them.")], lead=0.5),
    B(s_map0, "Edmund's map. Forty-one red pins. Forty-one towns behind forty-one walls.", sfx=[(0.5, "sting", dict(g=0.15))]),
    B(s_map0, "Some of the names aren't on any modern map. Edmund's map is fifty years old.", cam=dict(z=(1.0, 1.15), c0=(560, 360))),
    B(s_june_close, [("JUNE", "So not one keeper. Thousands. People on every wall. With lights. Listening.")], lead=0.4),
    B(s_june_close, [("JUNE", "Forty-one towns. Two days. And most of them think the knocking is a fairy tale.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "They'll think we're mad.")], lead=0.5, min=3.0),
    B(s_vane_house, [("VANE", "They'll be right. We do it anyway.")], lead=0.5),
    B(s_vane_house, [("VANE", "And we tell them the truth. All of it. Including what my father did.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "Yes. Including that.")], lead=0.6, min=3.0),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(-0.4, 0.1)), [("MAREN", "And someone has to stand in the gaps down there until the lights come on. Someone who can come back up.")], lead=0.4, mus="dread"),
    B(s_keeper_all, "Everybody looks at you. You're getting used to that.", cam=dict(z=(1.0, 1.15), c0=(320, 460))),
    B(s_keeper_all, "You nod. For one night. Only one."),
    # ---- THE CALLS ----
    B(s_radio_room, [("VANE_R", "This is Arthur Vane, at the Saltmarsh light. If you can hear this, I need your help. And I need you to believe me.")], lead=0.4,
      chapter="Forty-one calls", mus="tension", sfx=[(0.2, "static", dict(dur=7, g=0.08))]),
    B(s_radio_room, "The first town hangs up on him. The second one laughs.", sfx=[(0.6, "click", dict(g=0.3))]),
    B(s_radio_room, [("VANE_R", "My father built your wall. And he lied to you about what holds it up. I'm asking you to stand on it anyway.")], lead=0.4),
    B(s_radio_room, "And then, an hour later, the radio crackles back.", sfx=[(0.8, "static", dict(dur=3, g=0.1))]),
    B(s_radio_room, "Vane talks for two days. Town by town. Wall by wall. He doesn't sleep. Neither does June.", cam=dict(z=(1.0, 1.1))),
    B(s_radio_room, [("GULL_R", "Gullhaven here. We've got thirty people and a church full of candles. Tell us when.")], lead=0.4, sfx=[(0.1, "static", dict(dur=4, g=0.08))]),
    B(s_map_n(0, 6), "One pin turns gold. Then another.", sfx=[(1.0, "click", dict(g=0.2)), (2.0, "click", dict(g=0.2))]),
    B(s_radio_room, [("BRACK_R", "Brack Point. We're fishermen. We'll bring every boat lamp we've got.")], lead=0.4),
    B(s_radio_room, [("SAND_R", "Sands End. My grandmother says she heard the knocking when she was a girl. We'll be there.")], lead=0.4),
    B(s_radio_room, "Old men with torches. Nurses coming off night shift. A whole football team.", cam=dict(z=(1.0, 1.1))),
    B(s_radio_room, "By the second night Vane has lost his voice. June does the talking.", cam=dict(z=(1.1, 1.18), c0=(900, 470))),
    B(s_radio_room, [("JUNE_R", "Kell Bay, this is the Saltmarsh light. Midnight. One light each. That's all we're asking.")], lead=0.4),
    B(s_map_n(6, 19), "Twelve. Fifteen. Nineteen.", sfx=[(0.6, "click", dict(g=0.2)), (1.4, "click", dict(g=0.2)), (2.2, "click", dict(g=0.2))]),
    B(s_radio, [("HALE_R", "Vane. It's Hale. The whole harbor city is coming down to the sea wall. Wren's bringing the bell.")], lead=0.4, mus="hope"),
    B(s_radio, [("TOBIAS_R", "Port Hollow too. Nell and me and forty-one people from the church. We know about holding on.")], lead=0.4),
    B(s_radio, [("LILY_R", "I'm bringing my flashlight! And my dad. And everybody from the tower!")], lead=0.4),
    B(s_radio, [("VANE_R", "Lily... stay back from the edge, okay?"), ("LILY_R", "I know the rules, Daddy.")], lead=0.4),
    B(s_radio, [("HALE_R", "We'll be loud. Tell them we'll be loud.")], lead=0.4),
    B(s_map_n(19, 38), "Thirty. Thirty-five. Thirty-eight.", sfx=[(0.6 + k * 0.3, "click", dict(g=0.18)) for k in range(8)]),
    B(s_map_n(38, 38), "Three towns never answer. Three red pins. Nobody knows why.", min=4.4, mus="dread"),
    # ---- THE NIGHT ----
    B(s_rope, "The night of the spring tide. June ties the rope around your waist again. Her hands are shaking.", chapter="Spring tide", mus="tender",
      amb=AMB_SEA, hud=dict(tide="+3.2 M", clock="9:40 PM")),
    B(s_june_close, [("JUNE", "Three tugs. Same as the lake. Three tugs and you come straight back. Promise.")], lead=0.4),
    B(s_june_close, [("JUNE", "And take this back. Lily's whistle. You're the one who has to come home.")], lead=0.4),
    B(s_rope, "You promise. Radar doesn't whine this time. He just sits down next to June, like he's taking over your job.", cam=dict(z=(1.0, 1.1))),
    B(s_ed_close, [("EDMUND", "...Thank you. I should have said that to Maren fifty years ago. I'm saying it to you now.")], lead=0.4),
    B(s_arch_maren, "Maren walks you down. Through the rows. To the widest gap. An empty arch.", amb=AMB_UNDER, mus="mystery"),
    B(s_arch_maren, "The rows open for you now. They know who you are down here."),
    B(s_arch, "You step into it. The sea one in the next arch turns its head. And leans, just a little, toward you.", sfx=[(0.6, "sting", dict(g=0.15))]),
    B(s_arch, [("MAREN", "Listen to them. That's all a keeper does. Listen.")], lead=0.5),
    B(s_arch_maren, "Maren steps into the arch on your other side. For the first time in fifty years, she isn't the only keeper.", mus="tender"),
    B(s_arch, "So you listen. And under the hum, you hear it. Thousands of them. Tired. Afraid. Holding on.", mus="tender"),
    B(s_arch, "Far above you, a light moves across the surface. Then it's gone.", cam=dict(z=(1.0, 1.1), c0=(640, 260))),
    B(s_arch_cold, "The cold comes slowly. Your fingers first. Then your arms.", sfx=[(0.4, "heart", dict(dur=5, bpm=56, g=0.3))]),
    B(s_arch_cold, "You think about Lily's rule. You have to come back. That's the rule."),
    B(s_wall_salt, "Up on the Saltmarsh wall, June, Vane and Edmund hold up their lamps. Three lights.", amb=AMB_SEA, hud=dict(tide="+4.6 M", clock="11:30 PM")),
    B(s_wall_salt, "Below them the sea is higher than they've ever seen it. Higher than the town. Almost higher than the wall."),
    B(s_wall_salt, [("JUNE", "Three lights. That's all we have so far. Where is everybody?")], lead=0.4),
    B(s_ed_close, [("EDMUND", "Fifty years ago I stood here alone with one lantern. I never want anyone to stand here alone again.")], lead=0.4),
    B(s_radio_room, [("VANE_R", "All towns, all towns. Midnight. Lights on the walls at midnight. Please confirm.")], lead=0.4, amb=AMB_IN),
    B(s_radio_room, [("VANE_R", "Gullhaven? Brack Point? Sands End? Anyone?")], lead=0.4),
    B(s_radio_room, "Static.", min=3.0, mus="silence", sfx=[(0.2, "static", dict(dur=3, g=0.15))]),
    B(s_radio_room, "Vane tries again. And again. His voice is almost gone. He keeps trying.", sfx=[(0.3, "static", dict(dur=4, g=0.1))]),
    B(s_wall_dark, "At Gullhaven, the wall is dark.", amb=AMB_SEA),
    B(s_wall_dark, "Thirty people promised. Nobody is there.", min=3.6),
    # ---- MIDNIGHT ----
    B(s_th_drop3, "Thirteen. Twelve. Eleven.", chapter="Midnight", mus="dread", amb=AMB_UNDER, hud=dict(tide="+5.1 M", clock="11:58 PM")),
    B(s_arch_tide, "And then the tide comes.", min=3.6, sfx=[(0.5, "surge", dict(dur=5, g=0.5)), (0.6, "braam", dict(g=0.5, dur=5))]),
    B(s_arch_tide, "Not a wave. A weight. The whole sea, leaning on the rows.", shake=[(0.5, 6, 2.0)]),
    B(s_arch_tide, "Your hands don't feel like hands anymore."),
    B(s_arch_tide, "Three tugs on the rope. June wants you up. You don't go.", sfx=[(0.6, "knock", dict(g=0.3)), (1.2, "knock", dict(g=0.3)), (1.8, "knock", dict(g=0.3))]),
    B(s_tide_gap, "It finds the gaps. It pushes through the one beside yours.", sfx=[(0.4, "surge", dict(dur=4, g=0.5)), (1.0, "eyes", dict(g=0.5))]),
    B(s_tide_gap, "The one that leaned toward you is gone. Its arch is empty. Taken.", mus="dread"),
    B(s_arch_maren, [("MAREN", "Hold on. Hold on. They're coming. They promised.")], lead=0.4),
    B(s_arch_tide, [("SEA", "Keeper. Keeper. Keeper.")], lead=0.5, sfx=[(0.3, "knock", dict(g=0.4)), (0.6, "knock", dict(g=0.4)), (0.9, "knock", dict(g=0.4))]),
    B(s_tide_gap, "Two green eyes. Right next to you. As big as a door.", min=4.0, shake=[(0.6, 5, 1.0)]),
    B(s_map_n(3, 3), "And up on the coast, at midnight, almost every wall is still dark.", min=4.4, mus="silence", fadeout=0.8),
    B(s_end, "Next time. The finale. Forty-One Lights.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=110))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 2.0
    arch_you(c, t, 4.0, tide=1.0, cold=0.8)
    vignette(c, 0.4)
    text(c, "HOLD THE", 330, 110, 70, WHITE, 1.0)
    text(c, "GAP", 330, 200, 96, GOLD, 1.0)

def thumb2(c):
    t = 1.0
    coast_map(c, t, 38, count=False)
    vignette(c, 0.35)
    text(c, "38 / 41", 640, 360, 120, (0.5, 0.1, 0.08), 1.0)

def thumb3(c):
    t = 1.0
    c.save(); c.translate(-230, 0); thermal_fig(c, 5.0, 4.0, "you", 11, 11, ""); c.restore()
    vignette(c, 0.4)
    text(c, "COLD", 980, 290, 90, WHITE, 1.0)
    text(c, "AGAIN", 980, 390, 90, (0.45, 0.65, 1.0), 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 3, Episode 3 (Ep 15) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. Forty-One Towns Got The Same Radio Call (39 chars)  ← recommended
2. Spring Tide | The Waterline Season 3
3. I Stood In The Gap Under The Sea

Playlist: **The Waterline | Episode 15**

## Description
Maren's idea: the light was never for the sea ones to see. It tells them someone is listening. One keeper was never enough, so Vane radios forty-one towns and asks every one of them to stand on their sea wall with a light at midnight on the spring tide.

And until the lights come on, someone has to stand in the gaps under the sea.

Would your town show up? Tell us in the comments.

Chapters
{ch}

Previously: Episode 14, She Lived In The Sea For Three Weeks. Next: the Season 3 finale, Episode 16, Forty-One Lights.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, spring tide, sea wall, survival story animated, stick figure animation, dark survival story, animated mystery, the waterline season 3

## Pinned comment
38 towns said yes. Three never answered. What do you think happened to them?

## Thumbnails (in this folder)
- thumb1: you standing in an arch on the sea floor with the tide's green eyes beside you. Text "HOLD THE / GAP". Recommended main.
- thumb2: Edmund's coast map, 38 gold pins and 3 red. Text "38 / 41".
- thumb3: thermal silhouette back to blue. Text "COLD / AGAIN".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames.
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
