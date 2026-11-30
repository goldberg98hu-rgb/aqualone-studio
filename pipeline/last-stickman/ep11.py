"""LAST STICKMAN Ep 11: Every Phone On Earth Rang At Once."""
from engine import RED, WHITE, GOLD, YEL, ORANGE
TITLE = "Every Phone On Earth Rang At The Same Time. Nobody Should Have Answered."
SPEAKERS = {"ZERO": "ZERO", "PIP": "PIP", "DANA": "DANA", "RADIO": "RADIO", "MOM": "PIP'S MOM"}
VOICES = {"PIP": ("am_puck", 1.05), "DANA": ("af_bella", 1.0), "MOM": ("af_sarah", .95)}

def A(k="zero", a="idle", x=960, **kw): d = dict(k=k, a=a, x=x); d.update(kw); return d
BLUE = (.55, .8, 1)
def L(x, f=-1, h=260, y=820, flip=None, a="idle", ph=0):
    """A listener: phone at the ear, red eyes (or turning red at flip)."""
    d = A("hollow" if flip is None else "civ", a, x, y=y, h=h, f=f, ph=ph)
    if flip is not None: d = A("hollow", a, x, y=y, h=h, f=f, ph=ph, eyes=f"flipr:{flip}")
    return d
def PH(x, f=-1, h=260, y=820, ring=True): return ("phone", x + 22 * f, y - h * .86, .22, ring)
def crowd(n, x0, step, h=250, f=-1, y=820):
    acts = [L(x0 + i * step, f=f, h=h - (i % 3) * 15, y=y + (i % 2) * 20, ph=i) for i in range(n)]
    props = [PH(x0 + i * step, f=f, h=h - (i % 3) * 15, y=y + (i % 2) * 20, ring=False) for i in range(n)]
    return acts, props
def day(**kw): d = dict(bg="side", tod="day", lights=False); d.update(kw); return d
def night(**kw): d = dict(bg="side", tod="night"); d.update(kw); return d
TOWER = lambda a=.7: ("glow", 960, 160, 90, RED, a)

C1a, C1p = crowd(9, 150, 200, h=200, y=900)
C7a, C7p = crowd(7, 200, 240)
C11a, C11p = crowd(10, 120, 190, h=220, f=1, y=880)
C19a, C19p = crowd(6, 900, 160, f=1)
C24a, C24p = crowd(7, 150, 240, f=1)

CLIPS = [
 dict(n=1, dur=11, mood="t", sfx=[("ring", 0), ("ring", .5), ("heart", .3)],
      N="Day four. Every phone on Earth is ringing. It hasn't stopped in four days. [pause] And everyone who answered is still standing in the street, listening.",
      S=dict(bg="roof", tod="night", props=[("phones", 40)], actors=[A("zero", "crouch", 960, y=760, h=240, rifle=False)], fx=[("glow", 960, 700, 280, GOLD, .45), TOWER()])),
 dict(n=2, dur=11, mood="d", over="DAY 1  -  2:59 PM", fadein=True,
      N="Day one. You're stacking shelves at a corner store. Totally normal Tuesday. A kid named Pip is trying to buy eleven bags of chips with a jar of coins.",
      S=dict(bg="store", actors=[A("zero", "reach", 800, h=300), A("pip", "idle", 1150, h=160, f=-1)])),
 dict(n=3, dur=11, mood="s", sfx=[("ring", .15), ("ring", .55)],
      N="Then, at exactly three o'clock, every phone in the store rings. At the same second. Yours. The owner's. The landline on the wall.",
      S=dict(bg="store", zoom=(1, 1.15), props=[("phone", 1500, 520, .6, True)], actors=[A("zero", "idle", 800, h=300, look=.3), A("pip", "idle", 1150, h=160, f=-1)])),
 dict(n=4, dur=12, mood="t", sfx=[("ring", 0)],
      N="You pull yours out of your pocket. The caller ID doesn't say unknown. [pause] It's your own number. Calling you.",
      S=dict(bg="black", props=[("phone", 960, 540, 2.6, True, BLUE)], fx=[("glow", 960, 540, 500, BLUE, .2)])),
 dict(n=5, dur=12, mood="t", D=[("PIP", "Don't! My phone's doing it too. Everybody's is. That's not normal.")],
      N="Your thumb is already on the green button when Pip grabs your wrist.",
      S=dict(bg="store", zoom=(1.2, 1.4, 950, 520), props=[PH(800, f=1, h=300)], actors=[A("zero", "hold", 800, h=300), A("pip", "reach", 1000, h=160, f=-1)])),
 dict(n=6, dur=12, mood="s", sfx=[("ring", 0), ("click", .45)],
      N="Behind the counter, the owner answers. He says hello. [pause] Then he stops talking. He just listens. And his eyes... change.",
      S=dict(bg="store", zoom=(1, 1.3, 1300, 450), props=[PH(1350, f=-1, h=290)], actors=[L(1350, f=-1, h=290, flip=.55), A("zero", "idle", 700, h=300, look=.2)])),
 dict(n=7, dur=12, mood="t", sfx=[("steps", 0), ("steps", .5)],
      N="He walks out the door with the phone still pressed to his ear. He doesn't look at you. He doesn't look at anything. And outside, he isn't alone.",
      S=day(camx=(0, 500), props=C7p, actors=[dict(c, a="walk", x=(c["x"], c["x"] - 300)) for c in C7a])),
 dict(n=8, dur=12, mood="a", sfx=[("ring", 0), ("crunch", .4)],
      N="The whole street is walking. Hundreds of people. Cars stopped in the middle of the road with the doors hanging open. Every one of them holding a phone to their ear. All going the same way.",
      S=dict(bg="top", tod="day", tz=(.6, .5), fires=False, spot=False, top=[dict(k="hollow", x=-700 + (i % 8) * 180, y=-300 + (i // 8) * 150 + (i % 3) * 20, r=20, ang=0, a="move") for i in range(32)] + [dict(k="zero", x=-200, y=420, r=28, glow=True), dict(k="pip", x=-140, y=450, r=20)])),
 dict(n=9, dur=12, mood="a", sfx=[("shriek", .45), ("run", .55)],
      N="You try to help one of them. A woman. You reach for her phone, just to pull it away from her ear. [pause] Every head on the street turns toward you at once.",
      S=day(camx=300, actors=[A("zero", "reach", 800, h=300), L(1000, f=-1, h=270)] + [dict(L(x, f=-1 if x > 900 else 1, h=250, ph=x), look=.3) for x in (300, 1300, 1550, 1750)], props=[PH(1000, f=-1, h=270)], fx=[("shake", .45, 20)])),
 dict(n=10, dur=11, mood="a", sfx=[("run", 0), ("slam", .7)],
      N="You run. Pip runs. You don't stop until you're back in the store with the shutter down.",
      S=day(camx=(300, 1200), actors=[A("zero", "run", (700, 1500), h=290), A("pip", "run", (850, 1650), h=160)] + [dict(L(x, f=1, h=250), a="run", x=(x, x + 700)) for x in (100, 300)])),
 dict(n=11, dur=12, mood="d", D=[("PIP", "Rule one. Never touch their phones. Rule two. Never, ever answer.")],
      N="That night you sit on the floor in the dark, and Pip writes rules on the back of a chip bag.",
      S=dict(bg="store", actors=[A("zero", "sit", 800, y=830, h=260), A("pip", "sit", 1000, y=830, h=150)], fx=[("tint", (0, 0, .2), .35), ("glow", 900, 760, 260, GOLD, .3)])),
 dict(n=12, dur=12, mood="t", over="DAY 2", sfx=[("ring", .1), ("ring", .5), ("crunch", .8)],
      N="Day two. The phones never stop ringing. Every time you walk past one, it rings louder. Like it knows you're there. So you smash every phone in the building.",
      S=dict(bg="store", props=[("phone", 1450, 560, .6, True)], actors=[A("zero", "throw", 1200, h=300), A("pip", "cower", 800, h=150)], fx=[("shake", .8, 15)])),
 dict(n=13, dur=12, mood="d",
      N="Silence. For the first time in a day. And in the silence, you can hear the city. Not cars. Not voices. Just a million phones, ringing, from every direction at once.",
      S=night(camx=1500, props=[("phones", 30)], actors=[A("zero", "idle", 960, h=300, look=-.2)], fx=[("glow", 960, 700, 260, GOLD, .35)])),
 dict(n=14, dur=12, mood="t", sfx=[("steps", 0)],
      N="On the roof you finally see where they all went. Downtown. Thousands of them, packed shoulder to shoulder around the old radio tower. Facing it. Not moving.",
      S=dict(bg="tower", props=C11p, actors=C11a + [A("zero", "idle", 1700, y=900, h=200, f=-1)], fx=[TOWER(.8)])),
 dict(n=15, dur=12, mood="t", D=[("PIP", "It's not a phone call. It's a signal. And it's all coming from one place.")],
      N="And the red light at the top of the tower is blinking. Ring. Blink. Ring. Blink. Perfectly in time.",
      S=dict(bg="tower", zoom=(1, 1.5, 960, 200), actors=[], fx=[TOWER(.9), ("glow", 960, 160, 180, RED, .4)], sfx=[("ring", 0), ("ring", .5)])),
 dict(n=16, dur=12, mood="t", over="DAY 3", sfx=[("ring", .3), ("slam", .6)],
      N="Day three. The ringing is louder. People who held out for two days are answering in their sleep. You wake up to the sound of the guy across the street saying hello. [pause] Then nothing.",
      S=night(camx=800, props=[PH(1300, f=-1, h=270)], actors=[L(1300, f=-1, h=270, flip=.6), A("zero", "crouch", 600, h=280)])),
 dict(n=17, dur=12, mood="d", D=[("DANA", "Every phone in this city routes through relay towers. That tower is the oldest one. Something's using it to call everybody at once.")],
      N="That's when you meet Dana. She used to fix cell towers for a living. She's been hiding in a parking garage with her phone wrapped in tinfoil.",
      S=dict(bg="hall", actors=[A("civ", "idle", 1150, h=290, f=-1), A("zero", "idle", 800, h=300), A("pip", "idle", 950, h=160)])),
 dict(n=18, dur=12, mood="t", D=[("DANA", "If we cut the power, the call stops. I'd bet my life on it.")],
      N="The tower has a substation at its base. One breaker. One switch. Problem is, there are about forty thousand people standing between you and it.",
      S=dict(bg="tower", props=C11p, actors=C11a, fx=[TOWER(.6), ("glow", 960, 860, 120, GOLD, .5)])),
 dict(n=19, dur=12, mood="t",
      N="But you've noticed something. The listeners only react to two things. Someone touching their phone. Or the sound of a phone ringing that nobody's answering.",
      S=day(camx=900, props=C19p + [("phone", 600, 700, .5, True)], actors=[dict(c, look=-.3) for c in C19a] + [A("zero", "crouch", 300, h=280, f=1)])),
 dict(n=20, dur=12, mood="d", D=[("PIP", "So we give them something louder to look at. Me.")],
      N="Pip has an idea. You hate it immediately.",
      S=dict(bg="store", zoom=(1.2, 1.4, 960, 500), actors=[A("pip", "point", 1050, h=160, f=-1), A("zero", "idle", 800, h=300)])),
 dict(n=21, dur=12, mood="t", over="DAY 4",
      N="Which brings us back to now. Day four. A backpack full of every phone you could find. All switched on. All about to ring.",
      S=dict(bg="roof", tod="night", props=[("phones", 40)], actors=[A("zero", "kneel", 860, y=760, h=240), A("pip", "hold", 1040, y=760, h=150)], fx=[("glow", 1040, 640, 160, BLUE, .5), TOWER()])),
 dict(n=22, dur=12, mood="a", sfx=[("ring", 0), ("ring", .4), ("run", .2)],
      N="Pip runs out onto the boulevard on the far side of the crowd, opens the backpack, and lets fifty phones ring at once.",
      S=night(camx=(0, 700), props=[("phone", 1150, 600, .5, True)], actors=[A("pip", "run", (700, 1200), h=160)], fx=[("glow", 1150, 600, 260, BLUE, .5)])),
 dict(n=23, dur=12, mood="s", sfx=[("stampede", .3)],
      N="Forty thousand heads turn. [pause] And the crowd starts to move. Away from the tower. Toward him.",
      S=dict(bg="top", tod="night", tz=(.6, .5), fires=False, spot=False, top=[dict(k="hollow", x=(-500 + (i % 8) * 140, -900 + (i % 8) * 60), y=(-200 + (i // 8) * 120, -100 + (i // 8) * 60), r=20, ang=3.14, a="move") for i in range(32)] + [dict(k="pip", x=-1100, y=0, r=22, glow=True)])),
 dict(n=24, dur=12, mood="a", sfx=[("steps", 0), ("heart", .5)],
      N="You and Dana go the other way. Straight through the gap. Past listeners close enough to touch. Nobody looks at you. You don't have a phone. You're invisible.",
      S=night(camx=600, props=C24p, actors=C24a + [A("zero", "sneak", (200, 1500), h=290), A("civ", "sneak", (60, 1360), h=280)])),
 dict(n=25, dur=12, mood="t", D=[("DANA", "It's not on the grid. That breaker did nothing. It's running on something else.")],
      N="Dana gets the substation open. She throws the main breaker. The lights in the substation die. [pause] The red light on top of the tower keeps blinking.",
      S=dict(bg="tower", zoom=(1.1, 1.3, 960, 700), actors=[A("civ", "reach", 1050, y=900, h=260, f=-1), A("zero", "idle", 850, y=900, h=270, look=-.6)], fx=[TOWER(.9)], sfx=[("clang", .3)])),
 dict(n=26, dur=12, mood="t",
      N="There's only one way left. Climb to the transmitter at the top and pull the cable out with your hands. Three hundred feet. In the dark.",
      S=dict(bg="tower", zoom=(1.3, 1.0, 960, 300), actors=[A("zero", "climb", 960, y=(900, 760), h=220)], fx=[TOWER(.9)])),
 dict(n=27, dur=12, mood="a", D=[("DANA", "Pip's trapped! They're all around him! Hurry!")], sfx=[("static", .1), ("shriek", .6)],
      N="Halfway up, Dana's voice comes over the walkie.",
      S=night(camx=300, props=[("phone", 960, 620, .5, True)] + [PH(960 + (i - 3) * 230, f=1 if i < 3 else -1, h=250) for i in range(7) if i != 3], actors=[A("pip", "cower", 960, h=150)] + [dict(L(960 + (i - 3) * 230, f=1 if i < 3 else -1, h=250, ph=i), a="walk", x=(960 + (i - 3) * 300, 960 + (i - 3) * 230)) for i in range(7) if i != 3], fx=[("glow", 960, 620, 260, BLUE, .5)])),
 dict(n=28, dur=12, mood="a", sfx=[("clang", .2), ("clang", .5), ("wind", 0)],
      N="You climb faster than you've ever done anything. Your hands are bleeding. The ringing gets louder with every rung, until it's inside your teeth.",
      S=dict(bg="tower", zoom=(1.6, 2.2, 960, 260), actors=[A("zero", "climb", 960, y=(560, 360), h=200)], fx=[TOWER(1), ("shake", 0, 6)])),
 dict(n=29, dur=12, mood="s", sfx=[("ring", 0), ("heart", .5)],
      N="At the top there's a metal box bolted to the transmitter. Inside it, there's no computer. No wires. Just one old phone handset. Off the hook. Ringing.",
      S=dict(bg="black", props=[("phone", 960, 560, 2.2, True, RED)], fx=[("glow", 960, 560, 500, RED, .25)])),
 dict(n=30, dur=11, mood="s", big=("IT'S CALLING FROM YOUR NUMBER", 84, 300),
      N="[pause]",
      S=dict(bg="black", props=[("phone", 960, 640, 1.8, True, RED)], fx=[("glow", 960, 640, 400, RED, .3)])),
 dict(n=31, dur=12, mood="a", sfx=[("crunch", .3), ("whoomp", .35)],
      N="You don't answer it. You rip the cord out of the wall. [pause] And every phone in the city goes dark at the same time.",
      S=dict(bg="roof", tod="night", props=[("phones", 40)], actors=[A("zero", "throw", 960, y=760, h=240)], fx=[("flash", .35, "white"), ("glow", 960, 700, 220, GOLD, .4)])),
 dict(n=32, dur=12, mood="h",
      N="Silence. Real silence. Down on the boulevard, forty thousand people blink. They lower their phones. They look around like they just woke up in the wrong place.",
      S=night(camx=300, props=[PH(960 + (i - 3) * 230, f=1 if i < 3 else -1, h=250, ring=False) for i in range(7) if i != 3], actors=[A("pip", "idle", 960, h=150)] + [A("hollow", "idle", 960 + (i - 3) * 230, h=250, f=1 if i < 3 else -1, ph=i, eyes="flip:.15") for i in range(7) if i != 3])),
 dict(n=33, dur=12, mood="h", D=[("MOM", "Pip? Pip! Oh my god. Where have you been?"), ("PIP", "Where have YOU been?")],
      N="One of the women standing over Pip drops her phone. She knows him.",
      S=night(camx=300, zoom=(1.2, 1.4, 960, 600), actors=[A("pip", "hug", 920, h=160), A("civ", "hug", 1040, h=260, f=-1)], fx=[("glow", 980, 640, 280, GOLD, .35)])),
 dict(n=34, dur=12, mood="d", D=[("DANA", "Whoever made that call wanted every person in one place. Facing one direction. That's not a glitch. That's a gathering.")],
      N="You climb down at sunrise. Dana is waiting at the bottom, holding the handset you threw.",
      S=dict(bg="tower", tod="dawn", actors=[A("civ", "hold", 1050, y=900, h=260, f=-1), A("zero", "idle", 850, y=900, h=270)])),
 dict(n=35, dur=12, mood="h", over="DAY 9",
      N="Day nine. The phones work again. The news calls it a network fault. And for the first time in history, nobody on Earth answers a call from an unknown number. [pause] Okay. That part was already true.",
      S=day(camx=1600, actors=[A("civ", "walk", (300 + i * 300, 500 + i * 300), h=250 + (i % 3) * 15, ph=i) for i in range(5)] + [A("zero", "idle", 1700, h=300, f=-1)])),
 dict(n=36, dur=12, mood="s", D=[("RADIO", "Is anyone out there?")], sfx=[("ring", 0), ("static", .55)],
      N="That night, the handset from the tower is sitting on your table. It isn't connected to anything. [pause] It rings. You pick it up.",
      S=dict(bg="interior", tod="night", props=[("phone", 960, 640, .9, True, RED)], fx=[("glow", 960, 640, 260, RED, .35)])),
 dict(n=37, dur=12, mood="d", sfx=[("whoomp", .6)],
      N="Your voice. Again. [pause] Would you have answered that first call? Be honest. Tell me in the comments. Next time on Last Stickman. Everyone on Earth Fell Asleep But Me.",
      S=dict(bg="top", tod="dawn", tz=(.9, .3), fires=False, spot=False, top=[dict(k="zero", x=0, y=0, r=28, glow=True), dict(k="pip", x=60, y=40, r=20)], fx=[("tint", (1, .1, .05), .12)])),
 dict(n=38, dur=20, mood="d", end=True, sfx=[("wind", 0)],
      S=dict(bg="roof", tod="night", actors=[A("zero", "sit", 900, y=780, h=200), A("pip", "sit", 1050, y=780, h=120)], fx=[("glow", 960, 760, 320, GOLD, .5), ("glow", 1500, 150, 120, RED, .7)])),
]
for c in CLIPS:
    c["D"] = [d for d in c.get("D", []) if d[1] != "..."]
    if "sfx" in c.get("S", {}): c["sfx"] = c.get("sfx", []) + c["S"].pop("sfx")
    if not c.get("end"): c["dur"] += 2
THUMB = dict(clip=9, pos=.6, side="l", lines=[("DON'T", RED, 230), ("ANSWER", WHITE, 210)], y0=330)
