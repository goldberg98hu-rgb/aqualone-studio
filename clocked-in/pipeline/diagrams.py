"""Stroke-reveal ink diagrams (the clerk's quill draws them line by line). Bespoke per episode.
Each diagram = list of strokes (point lists) + labels; draw(c, name, k 0..1, t, text, quill)."""
import math, cairo

INK = (.17, .11, .07); RED = (.7, .08, .06)

def arc(cx, cy, r, a0, a1, n=40, sy=1.0):
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + sy * r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]

def rect(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]

def spiral(cx, cy, r0, r1, turns, n=160, sy=.45):
    return [(cx + (r0 + (r1 - r0) * i / n) * math.cos(i / n * turns * 2 * math.pi), cy + sy * (r0 + (r1 - r0) * i / n) * math.sin(i / n * turns * 2 * math.pi)) for i in range(n + 1)]

def dashed(a, b, n=14):
    return [[(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n), (a[0] + (b[0] - a[0]) * (i + .5) / n, a[1] + (b[1] - a[1]) * (i + .5) / n)] for i in range(n)]

def D_tools():
    s = []
    # bucket
    s += [[(230, 420), (430, 420), (405, 720), (255, 720), (230, 420)], [(236, 500), (424, 500)], [(246, 640), (414, 640)], arc(330, 420, 100, math.pi, 2 * math.pi, sy=.9)]
    # rope coil
    s += [spiral(660, 640, 20, 150, 5)]
    # spade
    s += [rect(955, 260, 22, 360), [(920, 620), (1012, 620), (1000, 760), (932, 760), (920, 620)], [(930, 250), (1002, 250)]]
    # hand cart with barrels
    s += [rect(1270, 560, 470, 120), arc(1505, 730, 70, 0, 2 * math.pi), [(1270, 600), (1140, 560)],
          [(1310, 560), (1450, 560), (1435, 380), (1325, 380), (1310, 560)], [(1520, 560), (1660, 560), (1645, 380), (1535, 380), (1520, 560)]]
    labels = [(330, 820, "bucket", .25), (660, 820, "long rope", .45), (966, 820, "short spade", .62), (1505, 860, "hand cart & barrels", .95)]
    return s, labels, "THE KIT"

def D_pit():
    s = [rect(400, 180, 1100, 160), rect(1180, 280, 160, 60), [(1260, 340), (1120, 520)], [(1160, 340), (1040, 520)],
         [(250, 520), (760, 520)], [(1240, 520), (1680, 520)], [(760, 520), (780, 900), (1220, 900), (1240, 520)],
         [(790, 640), (1225, 640)]]
    for x in range(800, 1220, 70): s += [[(x, 900), (x - 15, 950), (x + 5, 990)]]
    labels = [(560, 160, "upper floor", .1), (1260, 260, "privy seat", .2), (1230, 450, "wooden chute", .35),
              (500, 500, "cellar floor", .5), (1000, 780, "CESSPIT (not watertight)", .75), (1000, 1035, "liquid seeps into the ground", .95)]
    return s, labels, "WHERE IT GOES"

def D_map():
    s = [[(200, 880 + 30 * math.sin(i / 3)) if False else (200 + i * 60, 860 - 40 * math.sin(i / 6)) for i in range(27)],  # river bank
         arc(960, 900, 820, math.pi * 1.08, math.pi * 1.92, 60, sy=.75)]  # city wall arc
    for (a, b) in (((420, 760), (1500, 520)), ((600, 360), (700, 820)), ((1100, 330), (1050, 800)), ((1500, 380), (1400, 800)), ((300, 600), (1650, 640))):
        s += [[a, b]]
    house = (1180, 560); wharf = (560, 840)
    s += [rect(house[0] - 25, house[1] - 25, 50, 50), rect(wharf[0] - 40, wharf[1] - 30, 80, 30)]
    route = [(1180, 590), (1080, 650), (900, 700), (760, 760), (600, 810)]
    for a, b in zip(route, route[1:]): s += dashed(a, b, 5)
    labels = [(1180, 520, "Bucklersbury", .45), (560, 920, "Dung Wharf", .6), (1300, 960, "River Thames", .25),
              (960, 300, "City wall", .3), (960, 1040, "(not to scale)", 1.0)]
    return s, labels, "TONIGHT'S ROUTE"

def D_cart():
    s = [rect(520, 560, 880, 160), arc(760, 790, 110, 0, 2 * math.pi), arc(1160, 790, 110, 0, 2 * math.pi),
         [(520, 610), (300, 560)], [(520, 660), (300, 640)]]
    for bx in (580, 820, 1060):
        s += [[(bx, 560), (bx + 220, 560), (bx + 200, 320), (bx + 20, 320), (bx, 560)], [(bx + 8, 470), (bx + 212, 470)], [(bx + 14, 400), (bx + 206, 400)], [(bx + 30, 310), (bx + 190, 310)]]
    labels = [(300, 520, "pulled by hand", .25), (960, 960, "two wheels, no springs", .4), (930, 260, "barrels with lids", .9)]
    return s, labels, "THE CART"

def D_barge():
    s = [[(150, 640), (700, 640)], [(150, 700), (700, 700)], rect(200, 520, 120, 120), rect(360, 520, 120, 120),
         [(760, 640), (1100, 640), (1060, 720), (800, 720), (760, 640)], rect(820, 560, 90, 80), rect(950, 560, 90, 80),
         [(1150, 600), (1350, 600)], [(1320, 570), (1350, 600), (1320, 630)]]
    for k in range(6): s += [[(1420, 760 - k * 45), (1820, 720 - k * 45)]]
    s += [arc(1700, 450, 40, 0, 2 * math.pi), [(1700, 490), (1700, 600)], [(1700, 520), (1650, 570)], [(1700, 520), (1760, 480)]]
    labels = [(330, 780, "Dung Wharf", .25), (930, 790, "barge", .5), (1620, 850, "farm fields", .85), (1620, 900, "sold as fertiliser", 1.0)]
    return s, labels, "WHERE IT ENDED UP"

# ---------- EP02: the knocker-up ----------
def D_kit():
    s = [[(200, 900), (520, 220)], [(520, 220), (560, 190)], [(520, 220), (565, 225)], [(520, 220), (545, 170)]]  # pole + wires
    for k in range(1, 6): s += [[(200 + 64 * k - 10, 900 - 136 * k - 4), (200 + 64 * k + 10, 900 - 136 * k + 4)]]  # bamboo joints
    s += [[(700, 880), (760, 560)], [(690, 870), (720, 890), (770, 870)]]  # short stick
    s += [rect(930, 560, 120, 170), [(930, 560), (990, 500), (1050, 560)], arc(990, 490, 22, math.pi, 2 * math.pi), [(955, 600), (1025, 690)], [(1025, 600), (955, 690)]]  # lantern
    s += [rect(1220, 560, 220, 300), [(1330, 560), (1330, 860)]] + [[(1240, 600 + 40 * k), (1315, 600 + 40 * k)] for k in range(6)] + [[(1345, 600 + 40 * k), (1420, 600 + 40 * k)] for k in range(6)]  # the book
    s += [[(1560, 860), (1600, 760), (1760, 760), (1800, 860), (1560, 860)], [(1560, 880), (1800, 880)]]  # clog
    labels = [(400, 160, "bamboo pole + wires", .3), (730, 960, "short stick", .42), (990, 800, "lantern", .6), (1330, 930, "the book of times", .85),
              (1680, 960, "iron-rimmed clogs", 1.0)]
    return s, labels, "THE KIT"

def D_round():
    s = []
    for y in (300, 470, 640, 810): s += [[(160, y), (1760, y)]]  # streets (rows of terraces)
    s += [[(360, 220), (360, 900)], [(1060, 220), (1060, 900)], [(1560, 220), (1560, 900)]]
    s += [rect(1620, 860, 220, 120), [(1660, 860), (1660, 760), (1700, 760), (1700, 860)]]  # mill + chimney
    stops = [(300, 330), (700, 330), (1000, 500), (1300, 500), (600, 670), (900, 670), (1200, 840), (1500, 840)]
    for a, b in zip(stops, stops[1:]): s += dashed(a, b, 6)
    for x, y in stops: s += [arc(x, y, 18, 0, 2 * math.pi, 16)]
    labels = [(300, 290, "3:00 baker", .35), (700, 290, "3:40 gasworks", .45), (1150, 460, "4:15 railway", .55),
              (750, 630, "4:40 weavers", .7), (1350, 800, "5:20 piecers", .85), (1730, 1030, "MILL GATE 6:00", .98)]
    return s, labels, "THE ROUND: DRAWN BY TIME"

def D_slates():
    s = []
    for i, x in enumerate((260, 760, 1260)):
        s += [rect(x, 330, 400, 560), rect(x + 60, 420, 280, 200)]  # door frame + slate
        s += [[(x + 280, 700), (x + 280, 720)]]
    s += [[(330, 500), (360, 470), (360, 560)], [(380, 500), (430, 500), (410, 480)]]  # chalk scribbles (decor)
    labels = [(460, 540, "4:15", .3), (960, 540, "4:40", .55), (1460, 540, "5:10", .8), (960, 960, "chalked on the door frame", 1.0)]
    return s, labels, "A STREET THAT READS LIKE A TIMETABLE"

def D_millrules():
    s = [rect(560, 230, 800, 740), [(600, 320), (1320, 320)]]
    s += [arc(1600, 420, 120, 0, 2 * math.pi), [(1600, 420), (1600, 330)], [(1600, 420), (1670, 420)]]  # clock
    s += [rect(160, 520, 260, 360), [(290, 520), (290, 880)]]  # locked gate
    s += [arc(290, 700, 30, 0, 2 * math.pi, 16), [(270, 700), (310, 700)]]
    labels = [(960, 300, "MILL RULES", .15), (960, 420, "5:55  bell rings", .3), (960, 510, "6:00  engine starts", .42),
              (960, 620, "2-3 min late: lose 15 min pay", .6), (960, 720, "15 min late: lose 1/4 day", .75),
              (960, 830, "10 min: some gates locked", .88), (290, 940, "LOCKED OUT", .98), (1600, 600, "no mercy", .5)]
    return s, labels, "WHY A MINUTE MATTERED"

def D_alarm():
    s = [arc(960, 600, 230, 0, 2 * math.pi, 60), arc(960, 600, 190, 0, 2 * math.pi, 60),
         arc(800, 330, 70, math.pi, 2 * math.pi, 20), arc(1120, 330, 70, math.pi, 2 * math.pi, 20), [(800, 330), (1120, 330)],
         [(960, 330), (960, 370)], [(940, 300), (980, 300)],
         [(960, 600), (960, 460)], [(960, 600), (1060, 640)],
         [(800, 820), (760, 900)], [(1120, 820), (1160, 900)]]
    s += [spiral(1460, 560, 10, 90, 3.5, sy=1.0)]  # spring
    for k in range(10): a = k / 10 * 2 * math.pi; s += [[(470 + 70 * math.cos(a), 600 + 70 * math.sin(a)), (470 + 90 * math.cos(a), 600 + 90 * math.sin(a))]]  # gear
    s += [arc(470, 600, 70, 0, 2 * math.pi, 30)]
    labels = [(960, 240, "BELL + HAMMER", .4), (1460, 720, "mainspring", .9), (470, 750, "gear train", .97), (960, 1000, "set once. never late. never tired.", 1.0)]
    return s, labels, "WHAT ADA WAS UP AGAINST"

DIAGRAMS = dict(tools=D_tools, pit=D_pit, map=D_map, cart=D_cart, barge=D_barge,
                kit=D_kit, round=D_round, slates=D_slates, millrules=D_millrules, alarm=D_alarm)

def _len(p): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:]))

def draw(c, name, k, t, text, quill):
    strokes, labels, title = DIAGRAMS[name]()
    text(c, title, 960, 120, 72, INK, font="Anton", bold=False)
    total = sum(_len(s) for s in strokes); budget = total * k; pen = None
    c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for s in strokes:
        if budget <= 0: break
        L = _len(s); c.move_to(*s[0]); pen = s[0]
        for a, b in zip(s, s[1:]):
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            if budget >= d: c.line_to(*b); budget -= d; pen = b
            else:
                f = budget / max(d, 1e-6); pen = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); c.line_to(*pen); budget = 0; break
        c.stroke()
    for x, y, s, at in labels:
        if k >= at * .98: text(c, s, x, y, 44, RED if s.isupper() else INK, italic=True, alpha=min(1, (k - at * .98) * 8 + .2))
    if pen and k < 1: quill(c, *pen, t)
