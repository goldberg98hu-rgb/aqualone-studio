"""Static backgrounds (drawn once over parchment) + per-frame animated layers for Clocked In EP scenes.
Ground line ~ y 800. Bespoke per episode: add scenes here keyed by name."""
import math, random, cairo

W, H = 1920, 1080
INK = (.17, .11, .07)
FIGSCALE = {"pit": .8, "archive": 1.0}

def poly(c, pts, fill=None, a=1.0, lw=5, close=True):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    if close: c.close_path()
    if fill: c.set_source_rgba(*fill, a); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()

def wash(c, rgb, a, y0=0, y1=H):
    c.set_source_rgba(*rgb, a); c.rectangle(0, y0, W, y1 - y0); c.fill()

def label(c, s, x, y, size=34):
    c.select_font_face("FreeSerif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    c.move_to(x, y); c.set_source_rgba(*INK, .85); c.show_text(s)

def night_sky(c, seed=1, y1=700):
    wash(c, (.08, .12, .3), .55, 0, y1)
    r = random.Random(seed)
    for _ in range(70):
        c.set_source_rgba(1, .97, .85, r.uniform(.4, .9)); c.arc(r.uniform(40, W - 40), r.uniform(40, y1 * .6), r.uniform(1.5, 3), 0, 7); c.fill()
    c.set_source_rgba(1, .96, .82, .95); c.arc(1500, 190, 60, 0, 7); c.fill(); c.set_source_rgb(*INK); c.set_line_width(4); c.arc(1500, 190, 60, 0, 7); c.stroke()

def timber_house(c, x, w, h, base=800, col=(.86, .8, .66), seed=0, lit=()):
    r = random.Random(seed); fl = h / 2
    poly(c, [(x, base), (x + w, base), (x + w, base - fl), (x, base - fl)], col, .95)
    poly(c, [(x - 25, base - fl), (x + w + 25, base - fl), (x + w + 25, base - h), (x - 25, base - h)], col, .95)  # jetty
    poly(c, [(x - 40, base - h), (x + w / 2, base - h - w * .55), (x + w + 40, base - h)], (.45, .28, .18), .95)
    c.set_source_rgb(*INK); c.set_line_width(7)
    for yy in (base - fl, base - h):
        c.move_to(x - 25, yy); c.line_to(x + w + 25, yy); c.stroke()
    for i in range(4):
        xx = x + 10 + i * (w - 20) / 3; c.move_to(xx, base - h); c.line_to(xx, base - fl); c.stroke()
        c.move_to(xx, base - fl); c.line_to(xx + (w - 20) / 6 * (1 if i % 2 else -1), base - h); c.set_line_width(4); c.stroke(); c.set_line_width(7)
    for j in range(2):
        wx, wy = x + w * (.22 + .4 * j), base - h * .78
        poly(c, [(wx, wy), (wx + 55, wy), (wx + 55, wy + 60), (wx, wy + 60)], (1, .82, .4) if (seed + j) in lit else (.2, .2, .28), .9, 4)
    poly(c, [(x + w * .4, base), (x + w * .4, base - 140), (x + w * .62, base - 140), (x + w * .62, base)], (.4, .26, .16), .95, 5)

def cobbles(c, y0=800, seed=3, dark=True):
    wash(c, (.35, .3, .25), .55, y0, H)
    r = random.Random(seed); c.set_line_width(2.5)
    for _ in range(160):
        x, y = r.uniform(30, W - 30), r.uniform(y0 + 15, H - 30)
        c.set_source_rgba(*INK, .35); c.save(); c.translate(x, y); c.scale(1, .45); c.arc(0, 0, r.uniform(14, 26), 0, 7); c.restore(); c.stroke()
    if dark: wash(c, (.05, .08, .2), .3, y0, H)

def s_modern(c):
    wash(c, (.06, .08, .18), .75)
    r = random.Random(5)
    for i, (x, w, h) in enumerate(((60, 380, 640), (470, 520, 760), (1030, 400, 600), (1460, 420, 700))):
        poly(c, [(x, 820), (x + w, 820), (x + w, 820 - h), (x, 820 - h)], (.25, .27, .33), .95, 5)
        for gx in range(x + 30, x + w - 40, 70):
            for gy in range(820 - h + 40, 760, 80):
                lit = r.random() < .22
                c.set_source_rgba(*((1, .9, .55) if lit else (.12, .14, .2)), .95); c.rectangle(gx, gy, 44, 52); c.fill()
    wash(c, (.22, .23, .26), .95, 820, H)
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(0, 900); c.line_to(W, 900); c.stroke()
    c.save(); c.translate(960, 980); c.scale(1, .32); c.arc(0, 0, 150, 0, 7); c.set_source_rgb(.33, .33, .35); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    for k in range(-4, 5): c.move_to(k * 30, -140); c.line_to(k * 30, 140); c.set_line_width(5); c.stroke()
    c.restore()
    c.set_source_rgb(*INK); c.rectangle(1500, 420, 14, 480); c.fill(); c.rectangle(1440, 410, 120, 18); c.fill()
    g = cairo.RadialGradient(1450, 440, 5, 1450, 440, 380); g.add_color_stop_rgba(0, 1, .9, .6, .55); g.add_color_stop_rgba(1, 1, .9, .6, 0)
    c.set_source(g); c.arc(1450, 440, 380, 0, 7); c.fill()
    label(c, "LONDON, TODAY", 70, 110, 44)

def s_street(c):
    night_sky(c, 2)
    poly(c, [(130, 800), (130, 260), (230, 260), (230, 800)], (.6, .58, .52), .95)  # church tower
    poly(c, [(110, 260), (180, 120), (250, 260)], (.4, .38, .35), .95)
    c.arc(180, 330, 30, 0, 7); c.set_source_rgb(*INK); c.fill()
    for i, x in enumerate((330, 640, 950, 1260, 1570)):
        timber_house(c, x, 260, 420 + 40 * (i % 2), seed=i, lit=(1, 4))
    cobbles(c)
    label(c, "LONDON, 1480s", 70, 110, 44)

def s_home(c):
    wash(c, (.5, .36, .22), .55, 0, 800)
    c.set_source_rgba(*INK, .35); c.set_line_width(3)
    for x in range(0, W, 120): c.move_to(x, 0); c.line_to(x, 800); c.stroke()
    poly(c, [(1350, 220), (1600, 220), (1600, 470), (1350, 470)], (.08, .12, .3), .95, 7)
    c.set_source_rgba(1, .96, .82, .95); c.arc(1520, 290, 28, 0, 7); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(6); c.move_to(1475, 220); c.line_to(1475, 470); c.stroke(); c.move_to(1350, 345); c.line_to(1600, 345); c.stroke()
    poly(c, [(150, 800), (150, 480), (520, 480), (520, 800)], (.5, .48, .44), .95, 7)  # hearth
    poly(c, [(210, 800), (210, 590), (460, 590), (460, 800)], (.12, .08, .06), .95, 5)
    wash(c, (.45, .32, .2), .8, 800, H)
    c.set_source_rgba(*INK, .4); c.set_line_width(3)
    for y in range(830, H, 50): c.move_to(0, y); c.line_to(W, y); c.stroke()
    poly(c, [(700, 760), (1050, 760), (1050, 790), (700, 790)], (.55, .38, .2), .95, 5)

def s_archive(c):
    wash(c, (.3, .2, .12), .55, 0, 800)
    for row in range(4):
        y = 120 + row * 165
        c.set_source_rgb(*INK); c.rectangle(80, y + 135, W - 160, 14); c.fill()
        r = random.Random(row)
        x = 100
        while x < W - 160:
            w = r.uniform(28, 55); h = r.uniform(95, 132)
            poly(c, [(x, y + 135), (x + w, y + 135), (x + w, y + 135 - h), (x, y + 135 - h)], (r.uniform(.35, .6), r.uniform(.15, .3), r.uniform(.08, .2)), .95, 3)
            x += w + 4
    wash(c, (.4, .28, .17), .85, 800, H)
    label(c, "THE HALL OF RECORDS", 70, 90, 40)

def s_yard(c):
    night_sky(c, 4, 800)
    poly(c, [(100, 800), (100, 230), (1050, 230), (1050, 800)], (.82, .76, .62), .95)  # merchant house back wall
    for x in range(200, 1000, 200):
        poly(c, [(x, 320), (x + 80, 320), (x + 80, 410), (x, 410)], (.2, .2, .28), .9, 4)
    poly(c, [(420, 800), (420, 640), (640, 640), (640, 800)], (1, .78, .42), .9, 6)  # open cellar door
    label(c, "cellar", 470, 620, 30)
    poly(c, [(1060, 520), (1230, 520), (1230, 300), (1060, 300)], (.55, .4, .26), .95)  # privy shed
    poly(c, [(1040, 300), (1145, 220), (1250, 300)], (.4, .26, .16), .95)
    label(c, "privy", 1090, 290, 30)
    poly(c, [(1140, 520), (1170, 520), (1090, 800), (1060, 800)], (.5, .36, .22), .95, 4)  # chute down
    cobbles(c, 800, 7)

def s_pit(c):
    wash(c, (.42, .3, .2), .5, 0, H)  # earth around
    poly(c, [(150, 0), (1700, 0), (1700, 140), (150, 140)], (.82, .76, .62), .95)  # upper floor
    label(c, "upper floor", 180, 60, 30)
    poly(c, [(1360, 140), (1560, 140), (1560, 90), (1360, 90)], (.55, .38, .2), .95, 5)  # privy seat
    c.set_source_rgb(*INK); c.save(); c.translate(1460, 115); c.scale(1, .35); c.arc(0, 0, 40, 0, 7); c.restore(); c.fill()
    label(c, "privy", 1400, 75, 30)
    poly(c, [(1440, 140), (1480, 140), (1300, 400), (1260, 400)], (.55, .4, .26), .95, 4)  # chute
    label(c, "chute", 1390, 300, 30)
    poly(c, [(150, 140), (1700, 140), (1700, 360), (150, 360)], (.15, .12, .1), .55, 3)  # cellar air
    poly(c, [(150, 360), (690, 360), (690, 385), (150, 385)], (.55, .5, .45), .95, 5)  # cellar floor L
    poly(c, [(1310, 360), (1700, 360), (1700, 385), (1310, 385)], (.55, .5, .45), .95, 5)
    poly(c, [(690, 360), (700, 1000), (1300, 1000), (1310, 360)], (.25, .2, .16), .6, 7)  # pit
    c.set_source_rgba(*INK, .5); c.set_line_width(3)
    for y in range(400, 1000, 45):
        off = 25 if (y // 45) % 2 else 0
        for x in (660, 1320):
            c.rectangle(x + off * (1 if x < 900 else -1) - 20, y, 40, 40); c.stroke()
    c.set_source_rgb(.5, .36, .2); c.rectangle(430, 170, 900, 18); c.fill()  # beam
    c.set_source_rgb(*INK); c.arc(900, 190, 24, 0, 7); c.fill(); c.set_source_rgb(.7, .6, .45); c.arc(900, 190, 12, 0, 7); c.fill()
    for i in range(8):  # seepage
        x = 720 + i * 75; c.set_source_rgba(.35, .28, .1, .5); c.set_line_width(4)
        c.move_to(x, 1000); c.curve_to(x - 10, 1030, x + 15, 1050, x, 1075); c.stroke()

def level(f): return 1000 - f * 560

def pit_fill(c, f):
    y = level(f); x0 = 690 + (y - 360) / 640 * 10; x1 = 1310 - (y - 360) / 640 * 10
    c.move_to(x0, y); c.line_to(x1, y); c.line_to(1300, 1000); c.line_to(700, 1000); c.close_path()
    c.set_source_rgba(.36, .27, .1, .95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.set_source_rgba(.25, .18, .06, .9); c.set_line_width(3)
    for k in range(6):
        yy = y + 40 + k * 60
        if yy < 990: c.move_to(x0 + 20, yy); c.line_to(x1 - 20, yy + 8); c.stroke()

def s_cart(c):
    night_sky(c, 6)
    for i, x in enumerate((60, 380, 700)): timber_house(c, x, 240, 380 + 50 * (i % 2), seed=10 + i, lit=(10,))
    wash(c, (.2, .3, .45), .6, 560, 800)  # glimpse of river at right
    c.set_source_rgb(*INK); c.set_line_width(4); c.move_to(1000, 560); c.line_to(W, 560); c.stroke()
    cobbles(c, 800, 9)

def s_wharf(c):
    night_sky(c, 8, 760)
    poly(c, [(1050, 600), (1900, 600), (1900, 640), (1050, 640)], (.3, .3, .3), .8, 3)  # far bank
    wash(c, (.12, .2, .35), .85, 820, H)
    poly(c, [(0, 800), (1000, 800), (1000, 840), (0, 840)], (.55, .4, .25), .95)  # wharf planks
    for x in range(40, 1000, 160): poly(c, [(x, 840), (x + 22, 840), (x + 22, 1080), (x, 1080)], (.4, .28, .16), .95, 4)
    poly(c, [(1060, 880), (1700, 880), (1640, 960), (1120, 960)], (.45, .32, .2), .95, 6)  # barge
    for bx in (1180, 1300, 1420, 1540):
        poly(c, [(bx, 880), (bx + 90, 880), (bx + 90, 800), (bx, 800)], (.55, .38, .2), .95, 5)
    c.set_source_rgb(*INK); c.rectangle(300, 560, 16, 240); c.fill()
    poly(c, [(180, 560), (440, 560), (440, 640), (180, 640)], (.85, .78, .6), .95, 5)
    label(c, "DUNG WHARF", 205, 612, 38)
    label(c, "THE THAMES", 1400, 1040, 40)

def s_payday(c):
    for i, col in enumerate(((.95, .7, .55), (.98, .82, .6), (.96, .9, .72))):
        wash(c, col, .55, i * 260, (i + 1) * 260)
    poly(c, [(500, 800), (500, 200), (1500, 200), (1500, 800)], (.8, .74, .6), .95)
    poly(c, [(1150, 800), (1150, 470), (1210, 400), (1330, 400), (1390, 470), (1390, 800)], (.3, .2, .14), .95, 7)
    for x in range(600, 1100, 220): poly(c, [(x, 290), (x + 90, 290), (x + 90, 390), (x, 390)], (.9, .85, .6), .9, 4)
    cobbles(c, 800, 11, dark=False)
    poly(c, [(1120, 800), (1420, 800), (1440, 830), (1100, 830)], (.6, .58, .55), .95, 5)  # step

def s_sewer(c):
    wash(c, (.25, .15, .1), .6)
    c.set_source_rgb(.55, .3, .2); c.arc(960, 640, 620, math.pi, 2 * math.pi); c.line_to(1580, 1080); c.line_to(340, 1080); c.close_path(); c.fill()
    c.set_source_rgb(.18, .12, .1); c.arc(960, 660, 520, math.pi, 2 * math.pi); c.line_to(1480, 1080); c.line_to(440, 1080); c.close_path(); c.fill()
    c.set_source_rgba(*INK, .6); c.set_line_width(3)
    for k in range(40):
        a = math.pi + k / 40 * math.pi; c.move_to(960 + math.cos(a) * 520, 660 + math.sin(a) * 520); c.line_to(960 + math.cos(a) * 620, 640 + math.sin(a) * 620); c.stroke()
    wash(c, (.2, .25, .3), .8, 900, H)
    label(c, "LONDON'S SEWERS, 1860s", 70, 110, 44)

SCENES = dict(modern=s_modern, street=s_street, home=s_home, archive=s_archive, yard=s_yard, pit=s_pit, cart=s_cart, wharf=s_wharf, payday=s_payday, sewer=s_sewer)

def animate(c, name, t):
    if name in ("home", "archive"):
        x, y = (335, 760) if name == "home" else (1300, 700)
        fl = .8 + .2 * math.sin(t * 11) * math.sin(t * 7.3)
        g = cairo.RadialGradient(x, y - 40, 5, x, y - 40, 420 if name == "home" else 300); g.add_color_stop_rgba(0, 1, .7, .3, .45 * fl); g.add_color_stop_rgba(1, 1, .7, .3, 0)
        c.set_source(g); c.arc(x, y - 40, 420, 0, 7); c.fill()
        if name == "home":
            for k in range(3):
                h = 90 + 40 * math.sin(t * (6 + k) + k); c.move_to(270 + k * 60, 800); c.curve_to(250 + k * 60, 800 - h, 330 + k * 60, 800 - h * .7, 300 + k * 60, 800 - h * 1.2)
                c.line_to(340 + k * 60, 800); c.close_path(); c.set_source_rgba(1, .55 + .1 * k, .15, .9); c.fill()
        else:
            c.set_source_rgb(.95, .92, .8); c.rectangle(1290, 700, 22, 60); c.fill()
            c.move_to(1301, 700); c.curve_to(1290, 685, 1305, 670, 1301, 655 - 6 * fl); c.curve_to(1310, 670, 1312, 685, 1301, 700); c.set_source_rgb(1, .75, .3); c.fill()
    if name == "pit":
        yb = 560 + 160 * math.sin(t * 2 * math.pi / 1.4)
        c.set_source_rgb(.55, .42, .25); c.set_line_width(5); c.move_to(912, 190); c.line_to(912, yb); c.stroke()
        c.move_to(885, yb); c.line_to(940, yb); c.line_to(932, yb + 55); c.line_to(893, yb + 55); c.close_path()
        c.set_source_rgb(.55, .38, .2); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if name == "cart":
        x, y = 1150, 800
        poly(c, [(x, y - 70), (x + 330, y - 70), (x + 330, y - 160), (x, y - 160)], (.55, .38, .2), .95, 6)
        for bx in (x + 30, x + 180):
            poly(c, [(bx, y - 160), (bx + 120, y - 160), (bx + 110, y - 280), (bx + 10, y - 280)], (.5, .34, .18), .95, 5)
        c.set_source_rgb(*INK); c.set_line_width(7); c.move_to(x, y - 120); c.line_to(x - 200, y - 150); c.stroke()
        c.save(); c.translate(x + 165, y - 45); c.rotate(t * 1.2)
        c.arc(0, 0, 50, 0, 7); c.set_source_rgb(.5, .36, .22); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        for k in range(4): c.rotate(math.pi / 4); c.move_to(-50, 0); c.line_to(50, 0); c.stroke()
        c.restore()
    if name in ("wharf", "sewer"):
        c.set_source_rgba(.8, .9, 1, .5); c.set_line_width(3)
        y0 = 860 if name == "wharf" else 930
        for k in range(6):
            y = y0 + k * 34; ph = t * (1.5 if name == "wharf" else 4) + k
            c.move_to(0, y)
            for x in range(0, W + 40, 40): c.line_to(x, y + 5 * math.sin(x / 70 + ph))
            c.stroke()
    if name == "modern":
        c.set_source_rgba(1, .9, .6, .05 + .03 * math.sin(t * 3)); c.rectangle(0, 0, W, H); c.fill()

def front(c, name, t):
    if name == "archive":
        poly(c, [(560, 720), (1360, 720), (1360, 760), (560, 760)], (.45, .28, .15), .97, 6)
        poly(c, [(600, 760), (640, 760), (640, 1000), (600, 1000)], (.4, .25, .13), .97, 5)
        poly(c, [(1280, 760), (1320, 760), (1320, 1000), (1280, 1000)], (.4, .25, .13), .97, 5)
        poly(c, [(760, 720), (950, 700), (1140, 720), (950, 712)], (.97, .93, .8), 1, 4)
