# THE WATERLINE - Season 3 finale, Episode 16: "Forty-One Lights"
from common import *
from core import B
from ep05 import vane, june, VANE_RIM, JUNE_RIM
from ep06 import lily, motorboat, YELLOW
from ep07 import s_radio
from ep08 import thermal_fig
from ep09 import s_june_close, SODIUM
from ep11 import bubbles_up, rays
from ep12 import edmund, s_ed_close, s_vane_house
from ep13 import sea_eyes, sea_one, waves, lighthouse, beam_sea, breakwater, SEA_G, SEA_RIM, AMB_SEA, AMB_IN
from ep14 import maren, s_maren_close, sea_floor, s_lily_phone
from ep15 import arch_you, coast_map, wall_people, s_wall_salt, s_tide_gap

EP = dict(num=16, file="WL16_Forty_One_Lights", title="Every Town On The Coast Turned On A Light (Season 3 Finale)", card="FORTY-ONE LIGHTS")
VOICES = {"JUNE": ("af_bella", 0.95, "narrator", "JUNE"), "VANE": ("am_onyx", 0.9, "narrator", "VANE"), "VANE_R": ("am_onyx", 0.9, "radio", "VANE (RADIO)"),
          "EDMUND": ("bm_daniel", 0.84, "narrator", "EDMUND"), "MAREN": ("bf_lily", 0.9, "narrator", "MAREN"),
          "LILY_R": ("af_sky", 0.95, "radio", "LILY (RADIO)"), "HALE_R": ("bm_george", 0.92, "radio", "HALE (RADIO)"),
          "WREN_R": ("bf_emma", 0.94, "radio", "WREN (RADIO)"), "TOBIAS_R": ("bm_lewis", 0.92, "radio", "TOBIAS (RADIO)"),
          "GULL_R": ("am_eric", 0.92, "radio", "GULLHAVEN (RADIO)"), "BRACK_R": ("af_nova", 0.92, "radio", "BRACK POINT (RADIO)"),
          "MARROW_R": ("am_fenrir", 0.85, "radio", "UNKNOWN (RADIO)"), "JUNE_R": ("af_bella", 0.95, "radio", "JUNE (RADIO)"), "SAND_R": ("am_liam", 0.92, "radio", "SANDS END (RADIO)"), "SEA": ("af_sky", 0.8, "far", None)}
AMB_UNDER = dict(deep=0.9, water=0.0, wind=0.0, room=0.0)

def coastline(c, t, n_lit=0, total=41):
    sky(c, t, "night", moon_xy=(1120, 80))
    c.set_source_rgb(0.03, 0.03, 0.06); c.rectangle(-20, 0, W + 40, H); c.fill()
    for i in range(80):
        c.set_source_rgba(1, 1, 1, 0.3 + 0.3 * math.sin(i)); c.arc((i * 233) % W, (i * 97) % 300, 1.2, 0, 2 * PI); c.fill()
    m = MOODS["night"]
    c.set_source_rgb(*m["water"][1]); c.rectangle(-20, 380, W + 40, H); c.fill()
    pts = []
    for i in range(total):
        u = i / (total - 1.0)
        x = 60 + u * 1160; y = 400 + 140 * math.sin(u * 3.0 + 0.5) + 60 * u
        pts.append((x, y))
    c.set_source_rgb(0.07, 0.07, 0.1)
    c.move_to(-20, 330)
    for (x, y) in pts: c.line_to(x, y - 10)
    c.line_to(W + 20, 330); c.close_path(); c.fill()
    for i, (x, y) in enumerate(pts):
        if i < n_lit:
            glow(c, x, y - 14, 40, SODIUM, 0.7); c.set_source_rgb(1, 0.85, 0.5); c.arc(x, y - 14, 4, 0, 2 * PI); c.fill()
            c.set_source_rgba(1, 0.8, 0.4, 0.25); c.move_to(x - 3, y - 4); c.line_to(x + 3, y - 4); c.line_to(x + 8, y + 50); c.line_to(x - 8, y + 50); c.close_path(); c.fill()

def s_coast_n(n0, n1):
    def f(c, t, d, K): coastline(c, t, int(lerp(n0, n1, seg(t, 0.2, d - 0.3))))
    return f

def s_title(c, t, d, K): title_card(c, t, d, ep="SEASON 3  /  FINALE", name=EP["card"])

def arch_light(c, t, d, light=0.0, tide=0.0, cold=0.8):
    arch_you(c, t, d, tide=tide, cold=cold)
    if light > 0:
        for k in range(6):
            x = 100 + k * 220 + 30 * math.sin(t * 0.4 + k)
            c.set_source_rgba(1, 0.85, 0.5, 0.06 * light); c.move_to(x - 30, -20); c.line_to(x + 30, -20); c.line_to(x + 160, H); c.line_to(x - 100, H); c.close_path(); c.fill()
        glow(c, 640, 0, 700, (1, 0.85, 0.5), 0.25 * light)

def s_arch_dark(c, t, d, K): arch_light(c, t, d, 0.0, tide=1.0)
def s_arch_first(c, t, d, K): arch_light(c, t, d, seg(t, 0.5, d) * 0.3, tide=1.0)
def s_arch_more(c, t, d, K): arch_light(c, t, d, 0.3 + 0.5 * seg(t, 0.2, d), tide=1.0 - 0.3 * seg(t, 0.2, d), cold=0.6)
def s_arch_full(c, t, d, K): arch_light(c, t, d, 1.0, tide=0.7 - 0.7 * seg(t, 0.4, d), cold=0.4)

def boats(c, t, d):
    sky(c, t, "night", moon_xy=(1100, 90))
    water(c, t, 420, "night", seed=190)
    for i in range(9):
        x = 80 + i * 140 + 10 * math.sin(t + i); y = 420 + (i % 3) * 60
        k = clamp(seg(t, 0.2 + i * 0.25, 0.6 + i * 0.25))
        top = motorboat(c, x, y, 0.45 + 0.1 * (i % 3), t, lamp=0.0)
        if k > 0:
            glow(c, x, top - 20, 80, SODIUM, 0.6 * k); c.set_source_rgba(1, 0.8, 0.45, k); c.rectangle(x - 6, top - 30, 12, 16); c.fill()
    text(c, "BRACK POINT", 640, 680, 30, WHITE, 0.85, spacing=6)

def s_boats(c, t, d, K): boats(c, t, d)
def s_wall_gull(c, t, d, K): wall_people(c, t, d, "GULLHAVEN", lamps=seg(t, 0.3, 1.2), n=11)
def s_wall_kell(c, t, d, K): wall_people(c, t, d, "KELL BAY", lamps=1.0, n=14)
def s_wall_sands(c, t, d, K): wall_people(c, t, d, "SANDS END", lamps=1.0, n=8)

def s_wall_harbor(c, t, d, K):
    def ppl(cc):
        for i in range(8):
            x = 90 + i * 150
            fig(cc, x, 470, 140, P(a1=(1.9, 0.3), a2=(0.2, 0.2)), 1 if i % 2 else -1, rim=(0.9, 0.8, 0.6), rimw=0.7)
            glow(cc, x + 15, 385, 80, SODIUM, 0.5); cc.set_source_rgba(1, 0.8, 0.45, 1); cc.rectangle(x + 9, 375, 12, 18); cc.fill()
        lily(cc, 700, 470, 110, P(a1=(2.6, 0.2), a2=(0.2, 0.2)), 1, t, eyes="white")
        j_x, j_y = 700 + 40, 470 - 110 * 0.95
        cc.save(); cc.translate(j_x, j_y); cc.rotate(-0.6)
        g = cairo.LinearGradient(0, 0, 500, 0); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.6); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        cc.set_source(g); cc.move_to(0, -4); cc.line_to(500, -60); cc.line_to(500, 60); cc.line_to(0, 4); cc.close_path(); cc.fill()
        cc.restore()
    wall_people(c, t, d, "THE HARBOR CITY", people=ppl)

def s_wall_hollow(c, t, d, K): wall_people(c, t, d, "PORT HOLLOW (ON THE COAST ROAD)", lamps=1.0, n=10)

def s_th_up(t0, t1, who="you", label="YOU"):
    def f(c, t, d, K): thermal_fig(c, t, d, who, t0, t1, label)
    return f

def s_rope_pull(c, t, d, K):
    sky(c, t, "night", moon_xy=(1100, 90))
    c.set_source_rgb(0.3, 0.3, 0.32); c.rectangle(-20, 520, W + 40, 200); c.fill()
    water(c, t, 560, "night", x0=700, seed=191)
    june(c, 380, 520, 230, P(lean=-0.3, a1=(1.3, 0.4), a2=(1.2, 0.4)), 1, t, tablet=False)
    vane(c, 240, 520, 240, P(lean=-0.3, a1=(1.3, 0.4), a2=(1.2, 0.4)), 1, t)
    k = ease(seg(t, 0.4, d - 0.4))
    hero(c, lerp(980, 760, k), lerp(680, 520, k), 240, P(lean=0.3) if k < 1 else STAND, -1, t)
    c.set_source_rgb(0.85, 0.78, 0.6); c.set_line_width(5); c.move_to(300, 400); c.curve_to(500, 430, 600, 430, lerp(980, 760, k), lerp(600, 420, k)); c.stroke()

def s_whistle_blow(c, t, d, K):
    vgrad(c, [(0, (0.2, 0.18, 0.3)), (1, (0.08, 0.07, 0.12))])
    face_close(c, t, x=600, look=(0.5, 0.0), light="moon", rimcol=GOLD, blink_at=(3.0,))
    c.set_source_rgb(0.75, 0.75, 0.78); c.rectangle(660, 470, 120, 34); c.fill()
    c.set_source_rgb(*YELLOW); c.set_line_width(4); c.move_to(670, 490); c.curve_to(640, 600, 560, 640, 520, 700); c.stroke()
    for k in range(3):
        rr = ((t * 160 + k * 60) % 180)
        c.set_source_rgba(1, 1, 1, 0.5 * (1 - rr / 180)); c.set_line_width(3); c.arc(800, 487, 20 + rr, -0.6, 0.6); c.stroke()

def s_radar_runs(c, t, d, K):
    breakwater(c, t, d, people=False, mood="night", tide=0.6, lamp=1.0)
    k = seg(t, 0.2, d)
    x = lerp(860, 200, k); y = lerp(486, 610, k); s = lerp(0.45, 1.2, k)
    dog(c, x, y, 70 * s, -1, t, "run")
    hero(c, 120, 620, 220, P(a1=(1.0, 0.3), a2=(-1.0, 0.3)), 1, t)

def s_dawn_sea(c, t, d, K, maren_k=0.0):
    sky(c, t, "dawn", moon_xy=None)
    glow(c, 640, 400, 500, (1.0, 0.75, 0.45), 0.4)
    water(c, t, 420, "dawn", seed=192, refl=((640, (1, 0.75, 0.45), 0.6, 300),))
    c.set_source_rgb(0.3, 0.3, 0.32)
    c.move_to(-20, 620); c.line_to(700, 470); c.line_to(760, 470); c.line_to(760, 760); c.line_to(-20, 760); c.close_path(); c.fill()
    for i in range(10):
        x = 820 + i * 50; y = 440 + (i % 3) * 25
        sea_one(c, x, y + 60, 70, STAND, -1, t, a=0.7)
    if maren_k >= 0:
        mx = lerp(620, 900, maren_k); my = lerp(490, 560, maren_k)
        c.save(); c.rectangle(-20, -20, W + 40, 440 if maren_k > 0.4 else 800); c.clip()
        maren(c, mx, my, 160, walk(t * 0.6), 1, t)
        c.restore()

def s_maren_go(c, t, d, K): s_dawn_sea(c, t, d, K, seg(t, 0.4, d))
def s_maren_stand(c, t, d, K): s_dawn_sea(c, t, d, K, 0.0)

def s_sunrise_wall(c, t, d, K):
    sky(c, t, "dawn", moon_xy=None)
    glow(c, 900, 300, 500, (1.0, 0.8, 0.5), 0.45)
    c.set_source_rgb(0.5, 0.48, 0.46); c.rectangle(-20, 260, W + 40, 460); c.fill()
    for f in range(7):
        y = 330 + f * 45
        c.set_source_rgba(0.85, 0.8, 0.7, 0.45); c.rectangle(-20, y, W + 40, 4); c.fill()
    c.set_source_rgb(0.56, 0.54, 0.52); c.rectangle(-20, 250, W + 40, 14); c.fill()
    for i, (kind, x) in enumerate((("june", 300), ("you", 480), ("dog", 560), ("vane", 700), ("ed", 840))):
        if kind == "june": june(c, x, 252, 150, STAND, 1, t, tablet=False)
        elif kind == "you": hero(c, x, 252, 160, breathe(STAND, t), 1, t)
        elif kind == "dog": dog(c, x, 252, 56, 1, t, "sit")
        elif kind == "vane": vane(c, x, 252, 160, STAND, -1, t)
        else: edmund(c, x, 252, 140, P(lean=0.2), -1, t)

def s_radio_dawn(c, t, d, K):
    c.set_source_rgb(0.25, 0.22, 0.28); c.paint()
    glow(c, 640, 360, 500, (1, 0.8, 0.5), 0.12)
    radio(c, 640, 560, 4.0, t, 1.0 if K.vs(0) <= t <= K.vend() else 0.0)

def s_end(c, t, d, K):
    end_card(c, t, d, "WHERE IS MARROW SOUND?", "SEASON 4", "MARROW SOUND")

BEATS = [
    # ---- COLD OPEN ----
    B(s_arch_dark, "Midnight. The highest tide of the year. Green eyes as big as a door, right beside you.", fadein=0.8, mus="dread", amb=AMB_UNDER,
      chapter="Midnight", hud=dict(tide="+5.1 M", clock="12:00 AM"), sfx=[(0.4, "heart", dict(dur=6, bpm=50, g=0.4))]),
    B(s_arch_dark, "Your hands don't move. You're eleven degrees. You're one of them again.", cam=dict(z=(1.0, 1.12))),
    B(s_coast_n(3, 3), "And the coast is dark. Three lights. Out of forty-one.", amb=AMB_SEA),
    B(s_wall_salt, "On the Saltmarsh wall, June is shouting into the radio."),
    B(s_radio, [("JUNE_R", "Gullhaven! Brack Point! Anyone! Please!")], lead=0.3, sfx=[(0.1, "static", dict(dur=3, g=0.1))]),
    B(s_arch_first, "And then, very far above you... a light.", mus="silence", amb=AMB_UNDER, min=4.0),
    B(s_title, None, dur=4.4, cam=None, mus="silence", vig=0.3, hud=None, sfx=[(0.1, "impact", dict(g=0.75)), (0.2, "bell", dict(g=0.3, f=110))]),
    # ---- THE LIGHTS ----
    B(s_wall_gull, [("GULL_R", "Gullhaven is lit! Sorry! The road flooded. We ran the last mile with the candles!")], lead=0.3, chapter="One by one", mus="hope",
      amb=AMB_SEA, hud=dict(tide="+5.1 M", clock="12:01 AM"), sfx=[(0.1, "static", dict(dur=4, g=0.08))]),
    B(s_wall_gull, "Thirty people promised. Ninety came.", cam=dict(z=(1.0, 1.1))),
    B(s_wall_gull, "They brought their neighbours. Their neighbours brought theirs.", cam=dict(z=(1.1, 1.15))),
    B(s_coast_n(4, 9), "Then another light. And another.", sfx=[(0.8 + k * 0.4, "click", dict(g=0.15)) for k in range(6)]),
    B(s_boats, [("BRACK_R", "Brack Point. Every boat in the harbor. Lamps on.")], lead=0.4),
    B(s_boats, "Forty fishing boats, rocking on the black water, each one holding up a little light.", cam=dict(z=(1.0, 1.1))),
    B(s_boats, [("BRACK_R", "The sea's been wrong all month. Now we know why. We're not going anywhere.")], lead=0.4),
    B(s_wall_kell, "Kell Bay. A whole school's worth of bike lamps, blinking along the top of the wall."),
    B(s_wall_kell, "A teacher counts heads every five minutes. Nobody stands closer than two steps from the edge.", cam=dict(z=(1.0, 1.1))),
    B(s_wall_sands, "Sands End. Old men with torches. Nurses still in their uniforms."),
    B(s_wall_sands, [("SAND_R", "My grandmother came. She's ninety-one. She heard them knock when she was a girl, and she wanted to knock back.")], lead=0.4),
    B(s_coast_n(9, 24), "Fifteen. Twenty. Twenty-four.", sfx=[(0.4 + k * 0.2, "click", dict(g=0.12)) for k in range(14)]),
    B(s_wall_harbor, [("HALE_R", "Saltmarsh, this is the harbor city. We said we'd be loud.")], lead=0.4),
    B(s_wall_harbor, [("HALE_R", "Wren rang the bell the whole way down to the wall. Half the city followed it.")], lead=0.4),
    B(s_wall_harbor, "Along the harbor wall: hundreds of people. And at the end of it, on her father's old tower lamp... a little girl with a flashlight, pointing it at the sea.",
      cam=dict(z=(1.0, 1.15), c0=(700, 400))),
    B(s_radio, [("LILY_R", "Can you see it? Can you see my light?")], lead=0.4),
    B(s_radio, [("WREN_R", "And this is for you, table six.")], lead=0.4, sfx=[("ve+0.3", "bell", dict(g=0.5)), ("ve+2.0", "bell", dict(g=0.45))]),
    B(s_wall_hollow, [("TOBIAS_R", "Port Hollow's here. Nell says to tell you: hold on with both hands.")], lead=0.4),
    B(s_wall_hollow, "Nell is on the wall too. Warm enough, now, to hold her own lantern.", cam=dict(z=(1.0, 1.1))),
    B(s_coast_n(24, 38), "Thirty. Thirty-five. Thirty-eight.", sfx=[(0.4 + k * 0.2, "click", dict(g=0.12)) for k in range(14)]),
    B(s_coast_n(38, 38), "The whole coast, lit up like a necklace in the dark.", mus="tender", cam=dict(z=(1.0, 1.08))),
    B(s_coast_n(38, 38), "Three towns never answer. Three dark gaps in the necklace. But thirty-eight is enough.", cam=dict(z=(1.08, 1.12))),
    # ---- UNDER ----
    B(s_arch_more, "Down in the arches, the light comes through the water. Thin. Gold. From everywhere at once.", chapter="Under", amb=AMB_UNDER),
    B(s_arch_more, "And the rows... straighten. Shoulders back. Heads up.", sfx=[(0.6, "sting", dict(g=0.2, chord=[220, 277.2, 329.6], dur=5))]),
    B(s_arch_more, "Your fingers twitch. Then they move.", min=3.4),
    B(s_arch_more, "The lights don't bring back the ones that were taken. But the ones that are left stand taller than you've ever seen them."),
    B(s_arch_full, "And the tide... hesitates.", min=3.6, mus="silence"),
    B(s_arch_full, "In the next arch, Maren is laughing. You've never heard her laugh before."),
    B(s_arch_full, [("MAREN", "Fifty years I waited for this. I didn't think I'd ever see it.")], lead=0.4),
    B(s_arch_full, "For the first time in fifty years, it has to look at a whole coast that's awake. Listening. Not alone.", mus="hope"),
    B(s_arch_full, "It pulls back. Slowly. Like something deciding it's not worth the trouble tonight.", sfx=[(0.5, "surge", dict(dur=5, g=0.4))]),
    B(s_arch_full, "Its eyes close. One. Then the other.", min=3.6),
    B(s_arch_full, [("SEA", "Keepers. Keepers. Keepers.")], lead=0.5),
    B(s_arch_full, "Not keeper. Keepers. All of them.", min=3.6, mus="tender"),
    B(s_arch_full, "And then the knocking starts again. Not three and two. One long knock, all together. Like a thank you.",
      sfx=[(1.6, "knock", dict(g=0.6)), (1.62, "impact", dict(g=0.3, size=0.8))]),
    # ---- UP ----
    B(s_rope_pull, "Three tugs on the rope. This time you go.", chapter="Up", amb=AMB_SEA, mus="tender", hud=dict(tide="+3.8 M", clock="2:40 AM"),
      sfx=[(0.3, "knock", dict(g=0.3)), (0.7, "knock", dict(g=0.3)), (1.1, "knock", dict(g=0.3))]),
    B(s_rope_pull, "June and Vane pull you up onto the stones. June doesn't let go of the rope for a long time after."),
    B(s_th_up(11, 12), [("JUNE", "Eleven. Twelve. Come on. Come on...")], lead=0.4),
    B(s_th_up(12, 14), "Thirteen. Fourteen.", min=3.6),
    B(s_th_up(14, 15), "Your heart is beating like a person's heart again."),
    B(s_june_close, [("JUNE", "You promised. You promised and you did it.")], lead=0.5),
    B(s_rope_pull, "Edmund is sitting on the wet stones with his head in his hands. Vane has his arm around him.", mus="tender"),
    B(s_ed_close, [("EDMUND", "Thirty-eight towns. For a man who lied to every one of them.")], lead=0.4),
    B(s_vane_house, [("VANE", "They didn't come for you, Dad. They came for each other.")], lead=0.4),
    B(s_rope_pull, "Radar isn't there.", min=3.2, mus="dread"),
    B(s_rope_pull, "He ran off down the breakwater when you went under. Nobody could catch him.", amb=AMB_SEA),
    B(s_whistle_blow, "So you take Lily's whistle. Your hands are still too cold to feel it. And you blow.",
      sfx=[(1.0, "riser", dict(dur=1.4, g=0.3))]),
    B(s_whistle_blow, "If you blow it, he always comes back. That's the rule.", min=4.0),
    B(s_radar_runs, "And out of the dark, down the whole length of the breakwater, a dog comes running.", mus="hope",
      sfx=[(0.5, "steps", dict(dur=4, rate=3.0, g=0.3)), (2.4, "bark", dict(g=0.5, seed=41)), (3.0, "bark", dict(g=0.5, seed=42))]),
    B(s_radar_runs, "He hits you so hard you both fall over. He's warm. You're starting to be."),
    B(s_radar_runs, "Lily's rule works both ways. He comes back. So do you."),
    # ---- MAREN ----
    B(s_maren_stand, "At dawn, Maren stands at the end of the breakwater.", chapter="The keepers", mus="tender", amb=dict(water=0.6, wind=0.3, room=0.0, deep=0.0),
      hud=dict(tide="+0.8 M", clock="6:05 AM")),
    B(s_maren_close, [("MAREN", "Once a month. Every town. Lights on the wall. And somebody who just... listens. That's the deal now.")], lead=0.4),
    B(s_ed_close, [("EDMUND", "I'll be on the Saltmarsh wall every one of them. For as long as I've got.")], lead=0.4),
    B(s_maren_close, [("MAREN", "I know you will, Edmund.")], lead=0.5, min=3.0),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(-0.4, 0.0)), [("MAREN", "And you. You were a good keeper. For one night. That's all anyone has to be.")], lead=0.4),
    B(lambda c, t, d, K: s_maren_close(c, t, d, K, look=(0.3, 0.0)), [("MAREN", "I'm not the only keeper anymore. So I can finally go home.")], lead=0.5),
    B(s_maren_stand, "Radar walks with her to the end of the stones. Then he sits down, and watches her go.", cam=dict(z=(1.0, 1.1))),
    B(s_maren_go, "And she walks down the stones and into the sea. And the sea ones bow their heads to let her through.", sfx=[(0.6, "splash", dict(g=0.2)), (1.2, "sting", dict(g=0.2))]),
    B(s_maren_go, "She doesn't look back. She doesn't need to.", min=4.0),
    B(s_maren_go, "Out on the horizon, the last green eyes sink under. And the sea is just the sea.", cam=dict(z=(1.0, 1.1))),
    # ---- MORNING ----
    B(s_sunrise_wall, "Morning on the Saltmarsh wall. Seven pale lines on the stone, from the night the sea almost won.", chapter="Morning", mus="hope", hud=None),
    B(s_th_up(14, 16), "You're sixteen degrees. Going up.", min=3.6),
    B(s_sunrise_wall, "People walk along the top of the wall in the morning light. Fishermen. Nurses. A football team, still holding their lamps."),
    B(s_sunrise_wall, "Somebody has painted a line on the wall, higher than all the others. And next to it, in white letters: WE CAME.", cam=dict(z=(1.0, 1.1))),
    B(s_lily_phone, [("LILY_R", "Did you see my flashlight? Did you see it from down there?")], lead=0.4, mus="tender"),
    B(s_lily_phone, "You tell her yes. It was the first light you saw.", min=3.6),
    B(s_lily_phone, [("LILY_R", "Is Radar okay? Did the whistle work?")], lead=0.4),
    B(s_sunrise_wall, "Radar is asleep on your feet. The whistle worked. It always does.", cam=dict(z=(1.0, 1.15), c0=(520, 300))),
    B(s_lily_phone, [("LILY_R", "Daddy says you can come home now. Are you coming home?")], lead=0.4),
    B(s_lily_phone, "You say yes. And this time, you know it's true.", min=3.8),
    # ---- HOOK ----
    B(s_radio_dawn, "And then the radio crackles. On the channel the three dark towns used to use.", chapter="Marrow Sound", mus="mystery",
      sfx=[(0.6, "static", dict(dur=4, g=0.12))]),
    B(s_radio_dawn, [("MARROW_R", "...Saltmarsh? This is Marrow Sound. We saw your lights.")], lead=0.5, mus="dread"),
    B(s_radio_dawn, [("MARROW_R", "We saw them from under the water.")], lead=0.8, min=3.6),
    B(s_radio_dawn, [("MARROW_R", "...We're coming up.")], lead=0.8, min=3.4),
    B(s_ed_close, [("EDMUND", "...Marrow Sound went under forty years ago. There's nobody there. There hasn't been for forty years.")], lead=0.5, fadeout=0.8),
    B(s_end, "The Waterline will be back. Season four. Marrow Sound.", hud=None, dur=14.0, lead=1.2, cam=None, vig=0.3, mus="mystery",
      sfx=[(0.2, "sting", dict(g=0.35)), (0.5, "bell", dict(g=0.25, f=110))], fadeout=1.0, cap=False),
]

def thumb1(c):
    t = 2.0
    coastline(c, t, 41)
    vignette(c, 0.35)
    text(c, "41 LIGHTS", 640, 130, 96, WHITE, 1.0)

def thumb2(c):
    t = 2.0
    arch_light(c, t, 4.0, 1.0, tide=0.6, cold=0.4)
    vignette(c, 0.4)
    c.set_source_rgba(0, 0, 0, 0.45); c.rectangle(0, 590, W, 130); c.fill()
    text(c, "THEY CAME FOR US", 640, 675, 72, GOLD, 1.0)

def thumb3(c):
    t = 2.0
    s_radar_runs(c, t, 3.0, None)
    vignette(c, 0.4)
    text(c, "HE ALWAYS", 420, 140, 74, WHITE, 1.0)
    text(c, "COMES BACK", 420, 225, 74, YELLOW, 1.0)

THUMBS = [thumb1, thumb2, thumb3]

def package(chapters, total):
    ch = "\n".join(chapters)
    return f"""# THE WATERLINE — Season 3 finale (Ep 16) — YouTube package

## Title (pick one; test thumbnails with Test & Compare)
1. Every Town On The Coast Turned On A Light (41 chars)  ← recommended
2. Forty-One Lights | The Waterline Season 3 Finale
3. The Whole Coast Showed Up

Playlist: **The Waterline | Episode 16**

## Description
Midnight on the spring tide. You're standing in an empty arch under the sea, eleven degrees, with the tide's eyes beside you, and the coast above is still dark. Then, one by one, the towns come.

Season 3 finale. Thank you for watching all sixteen episodes. Which light was your favourite? Tell us in the comments.

Chapters
{ch}

Previously: Episode 15, Forty-One Towns Got The Same Radio Call. Season 4: Marrow Sound.

#stickman #animation #whatif #survival #TheWaterline

## Tags
stickman animation, stickman story, what if animation, season finale animation, emotional animation, lighthouse story, stick figure animation, dark survival story, animated mystery, the waterline season 3

## Pinned comment
Season 3 is done. Marrow Sound went under forty years ago. So who's on the radio?

## Thumbnails (in this folder)
- thumb1: the whole coastline lit with 41 lights. Text "41 LIGHTS". Recommended main.
- thumb2: gold light pouring down through the sea onto the arches. Text "THEY CAME / FOR US".
- thumb3: Radar running down the breakwater toward you. Text "HE ALWAYS / COMES BACK".

## Upload settings
- Altered or synthetic content: No (clearly unrealistic stickman animation).
- Made for kids: No. Non-graphic.
- Upload the .srt as English subtitles. Original synthesized music and SFX.
- End screen: last ~14 s, two empty frames (link Episode 13 to start Season 3).
- Runtime: {int(total // 60)}:{int(total % 60):02d}
"""
