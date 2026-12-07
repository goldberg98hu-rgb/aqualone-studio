"""Paper-cutout character rigs: circle head, rectangle torso, limb strips, swappable era costumes.
draw_fig(c, who, pose, x, y, scale, face, t, lt): feet at (x, y); face 1 = right, -1 = left."""
import math, cairo

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)

INK = (.17, .11, .07)
SKIN = (.93, .76, .6)
# costume library: tunic, legs, hat kind, hat colour, extras
CAST = {
    "wat":    dict(tunic=(.62, .45, .22), legs=(.33, .25, .16), hat="hood", hatc=(.42, .3, .17), apron=(.5, .42, .3), beard=False),
    "simkin": dict(tunic=(.36, .45, .3), legs=(.3, .28, .22), hat="hood", hatc=(.45, .44, .4), apron=None, beard=True, bc=(.6, .58, .55)),
    "hob":    dict(tunic=(.3, .42, .62), legs=(.35, .3, .25), hat="cap", hatc=(.72, .2, .16), apron=None, beard=False, small=True),
    "agnes":  dict(tunic=(.28, .4, .66), legs=(.28, .4, .66), hat="coif", hatc=(.97, .96, .92), dress=True, beard=False),
    "fenn":   dict(tunic=(.42, .17, .38), legs=(.2, .14, .2), hat="hat", hatc=(.15, .12, .14), gown=True, beard=True, bc=(.35, .25, .18)),
    # EP02 (Lancashire 1899)
    "ada":    dict(tunic=(.32, .26, .3), legs=(.22, .2, .22), hat="shawl", hatc=(.46, .3, .26), dress=True, apron=(.78, .74, .66), beard=False),
    "tom":    dict(tunic=(.4, .36, .3), legs=(.25, .24, .3), hat="cap", hatc=(.3, .28, .26), apron=None, beard=False, small=True),
    "nellie": dict(tunic=(.36, .44, .56), legs=(.36, .44, .56), hat="shawl", hatc=(.6, .55, .45), dress=True, apron=(.92, .9, .84), beard=False),
    "baker":  dict(tunic=(.95, .94, .9), legs=(.4, .36, .3), hat="cap", hatc=(.95, .94, .9), apron=None, beard=True, bc=(.35, .25, .18)),
    "bobby":  dict(tunic=(.12, .14, .26), legs=(.12, .14, .26), hat="bobby", hatc=(.1, .12, .22), gown=True, beard=True, bc=(.3, .22, .15), buttons=True),
    "shopman": dict(tunic=(.3, .3, .32), legs=(.22, .22, .24), hat="bowler", hatc=(.12, .1, .1), apron=None, beard=False, specs=True, waistcoat=(.55, .2, .15)),
    "clerk":  dict(tunic=(.16, .17, .22), legs=(.12, .12, .15), hat="clerk", hatc=(.12, .12, .16), gown=True, beard=False, specs=True),
}
U = 100  # px per unit at scale 1

def _pose(pose, t, lt):
    """returns angles (rad, 0 = straight down, + = forward) and flags"""
    s = math.sin; P = dict(hipL=.05, kneeL=0, hipR=-.05, kneeR=0, shL=.1, elL=.15, shR=-.1, elR=.15, lean=0, head=0, sit=False, hang=False, bob=0, prop=None)
    br = .015 * s(t * 2.1)
    if pose in ("stand", "give", "point"):
        P.update(shL=.08 + br, shR=-.05 - br, bob=3 * s(t * 2.1))
        if pose == "point": P.update(shR=1.45 + .05 * s(t * 3), elR=.05)
        if pose == "give": P.update(shR=1.2, elR=.25, prop="ring")
    elif pose in ("walk", "carry", "push", "lantern"):
        w = s(t * 2 * math.pi * 1.4); P.update(hipL=.45 * w, kneeL=max(0, -.6 * w), hipR=-.45 * w, kneeR=max(0, .6 * w), shL=-.35 * w, shR=.35 * w, bob=-6 * abs(w))
        if pose == "carry": P.update(shR=.05, elR=0, prop="bucket")
        if pose == "push": P.update(lean=.35, shL=1.25, elL=.1, shR=1.3, elR=.1)
        if pose == "lantern": P.update(shR=1.9, elR=-.3, prop="lantern")
    elif pose == "sit":
        P.update(hipL=1.5, kneeL=1.5, hipR=1.45, kneeR=1.45, sit=True, shL=.3, elL=.9, shR=.35, elR=.9, bob=2 * s(t * 2))
    elif pose == "slump":
        P.update(hipL=1.45, kneeL=1.2, hipR=1.3, kneeR=1.0, sit=True, lean=-.35, head=-.25, shL=-.2, shR=.1, elL=.1, elR=.2)
    elif pose == "kneel":
        P.update(hipL=1.4, kneeL=1.5, hipR=.1, kneeR=1.55, lean=.45, shL=1.0, elL=.3, shR=1.1, elR=.4, kneel=True)
    elif pose == "shovel":
        k = (math.sin(t * 2 * math.pi / 1.6) + 1) / 2
        P.update(lean=.25 + .35 * k, hipL=.35, kneeL=.35, hipR=-.25, shL=.6 + .9 * k, elL=.5, shR=.9 + .7 * k, elR=.2, prop="spade", spade=.3 + 1.2 * k)
    elif pose == "haul":
        k = (math.sin(t * 2 * math.pi / 1.4) + 1) / 2
        P.update(lean=-.15, hipL=.35, kneeL=.3, hipR=-.3, shL=2.6 - .9 * k, elL=-.1 - .5 * k, shR=2.8 - .9 * k, elR=-.1 - .5 * k, prop="rope")
    elif pose == "hang":
        sw = .06 * s(t * 1.3)
        P.update(hang=True, shL=2.9, elL=0, shR=3.0, elR=0, hipL=.3, kneeL=.5, hipR=.1, kneeR=.3, lean=sw, prop="rope_up")
    elif pose == "eat":
        k = (math.sin(t * 2 * math.pi / 2.2) + 1) / 2
        P.update(shR=.4 + 1.6 * k, elR=1.6 * k + .4, prop="bread", bob=2 * s(t * 2))
    elif pose == "sweep":
        k = math.sin(t * 2 * math.pi / 1.5)
        P.update(lean=.25, shL=.7 + .3 * k, elL=.3, shR=.5 + .3 * k, elR=.2, prop="broom", broom=.5 + .35 * k)
    elif pose == "cheer":
        k = abs(math.sin(t * 2 * math.pi * .9)); P.update(shL=2.7, shR=2.8, elL=-.2, elR=-.2, bob=-18 * k)
    elif pose == "tap":  # long pole up to an upper window, tapping
        k = abs(math.sin(t * 2 * math.pi * 1.6)) ** 3
        P.update(shR=2.45 + .05 * k, elR=-.15, shL=2.2 + .05 * k, elL=.15, lean=-.08, head=-.25, prop="pole", pole=.39 - .04 * k)
    elif pose == "knock":
        k = abs(math.sin(t * 2 * math.pi * 1.8)) ** 2
        P.update(shR=1.0 + .7 * k, elR=.3 + .6 * k, lean=.12, prop="stick")
    elif pose == "run":
        w = s(t * 2 * math.pi * 2.2); P.update(hipL=.7 * w, kneeL=max(0, -.9 * w), hipR=-.7 * w, kneeR=max(0, .9 * w), shL=-.7 * w, elL=.9, shR=.7 * w, elR=.9, lean=.22, bob=-10 * abs(w))
    elif pose == "write":
        k = math.sin(t * 7); P.update(sit=True, hipL=1.5, kneeL=1.5, hipR=1.5, kneeR=1.5, lean=.25, shR=1.0 + .08 * k, elR=.9, shL=.9, elL=1.1, prop="quill")
    return P

def _limb(c, x, y, a1, l1, a2, l2, w, col):
    x1, y1 = x + math.sin(a1) * l1, y + math.cos(a1) * l1
    x2, y2 = x1 + math.sin(a2) * l2, y1 + math.cos(a2) * l2
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(x, y); c.line_to(x1, y1); c.line_to(x2, y2)
    c.set_source_rgb(*INK); c.set_line_width(w + 7); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    return x2, y2

def draw_fig(c, who, pose, x, y, sc, face, t, lt, absolute_top=150):
    cs = CAST[who]; P = _pose(pose, t + hash(who) % 7, lt)
    if pose in ("walk", "carry", "lantern"): x += face * min(lt, 8) * 6
    if pose == "run": x += face * min(lt, 6) * 22
    c.save(); c.translate(x, y); s = sc * (0.78 if cs.get("small") else 1.0); c.scale(s * face, s)
    leg, th, arm = 1.0 * U, .95 * U, .42 * U
    # pelvis height from the lowest foot
    def foot(h, k): return math.cos(h) * leg / 2 + math.cos(h - k) * leg / 2
    py = -max(foot(P["hipL"], P["kneeL"]), foot(P["hipR"], P["kneeR"]))
    if P.get("kneel"): py = -leg * .55
    if P["sit"]: py = -leg * .5
    py += P["bob"]
    # shadow
    c.set_source_rgba(0, 0, 0, .18); c.save(); c.scale(1, .18); c.arc(0, 0, 55, 0, 7); c.fill(); c.restore()
    if P["hang"]:
        c.set_source_rgb(.55, .42, .25); c.set_line_width(5); c.move_to(0, py - th - .7 * U); c.line_to(0, py - th - 9 * U); c.stroke()
    c.translate(0, py)
    lc = cs["legs"]
    for side in ("R", "L"):  # back leg first
        _limb(c, 0, 0, P["hip" + side], leg / 2, P["hip" + side] - P["knee" + side], leg / 2, 22, tuple(v * (.85 if side == "R" else 1) for v in lc))
    c.rotate(P["lean"])
    # back arm
    sx, sy = 0, -th * .92
    _limb(c, sx, sy, P["shL"], arm, P["shL"] + P["elL"], arm, 18, tuple(v * .8 for v in cs["tunic"]))
    # torso (rectangle, gown flares)
    c.set_source_rgb(*INK); c.set_line_width(7)
    if cs.get("dress") or cs.get("gown"):
        c.move_to(-34, -th); c.line_to(34, -th); c.line_to(58, 30 if cs.get("gown") else 10); c.line_to(-58, 30 if cs.get("gown") else 10); c.close_path()
    else:
        c.rectangle(-36, -th, 72, th + 8)
    c.set_source_rgb(*cs["tunic"]); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    if cs.get("apron"):
        c.rectangle(-26, -th * .55, 52, th * .6); c.set_source_rgb(*cs["apron"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if cs.get("waistcoat"):
        c.rectangle(-22, -th, 44, th * .7); c.set_source_rgb(*cs["waistcoat"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if cs.get("buttons"):
        c.set_source_rgb(.85, .8, .55)
        for k in range(4): c.arc(0, -th * .85 + k * 22, 5, 0, 7); c.fill()
    c.set_source_rgb(*INK); c.rectangle(-37, -th * .42, 74, 9); c.fill()  # belt
    # head
    c.save(); c.translate(0, -th - .3 * U); c.rotate(P["head"]); R = .27 * U
    if cs["hat"] == "hood":
        c.move_to(-R * 1.25, R * 1.1); c.curve_to(-R * 1.5, -R * 1.2, R * .2, -R * 2.0, R * 1.1, -R * .7); c.line_to(R * 1.15, R * 1.1); c.close_path()
        c.set_source_rgb(*cs["hatc"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    if cs["hat"] == "shawl":
        c.move_to(-R * 1.35, R * 1.5); c.curve_to(-R * 1.7, -R * 1.3, R * .4, -R * 2.1, R * 1.2, -R * .8); c.curve_to(R * 1.3, R * .2, R * 1.0, R * .9, R * 1.4, R * 1.6); c.close_path()
        c.set_source_rgb(*cs["hatc"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    if cs["hat"] == "coif":
        c.arc(R * .1, -R * .05, R * 1.3, 0, 7); c.set_source_rgb(*cs["hatc"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.arc(R * .15, 0, R, 0, 7); c.set_source_rgb(*SKIN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    blink = .12 if (t % 3.7) < .12 else 1
    c.save(); c.translate(R * .55, -R * .1); c.scale(1, blink); c.arc(0, 0, R * .11, 0, 7); c.fill(); c.restore()
    c.move_to(R * .35, R * .45); c.line_to(R * .75, R * .42); c.set_line_width(4); c.stroke()
    if cs.get("beard"):
        c.move_to(-R * .3, R * .3); c.curve_to(0, R * 1.5, R * .9, R * 1.4, R * 1.05, R * .3); c.set_source_rgb(*cs["bc"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if cs.get("specs"):
        c.set_line_width(4); c.arc(R * .58, -R * .1, R * .22, 0, 7); c.stroke()
    if cs["hat"] == "cap":
        c.move_to(-R * .9, -R * .4); c.curve_to(-R * .8, -R * 1.5, R * 1.1, -R * 1.5, R * 1.2, -R * .4); c.close_path()
        c.set_source_rgb(*cs["hatc"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    elif cs["hat"] == "bobby":
        c.move_to(-R * 1.0, -R * .55); c.curve_to(-R * 1.0, -R * 2.6, R * 1.3, -R * 2.6, R * 1.3, -R * .55); c.close_path()
        c.set_source_rgb(*cs["hatc"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.set_source_rgb(.85, .8, .55); c.arc(R * .15, -R * 1.25, R * .22, 0, 7); c.fill()
    elif cs["hat"] == "bowler":
        c.rectangle(-R * 1.25, -R * .8, R * 2.8, R * .22); c.set_source_rgb(*cs["hatc"]); c.fill()
        c.arc(R * .15, -R * .8, R * 1.0, math.pi, 2 * math.pi); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    elif cs["hat"] in ("hat", "clerk"):
        c.rectangle(-R * 1.3, -R * .95, R * 2.9, R * .3); c.rectangle(-R * .8, -R * 1.9, R * 1.9, R * 1.0)
        c.set_source_rgb(*cs["hatc"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()
    # front arm + prop
    hx, hy = _limb(c, sx, sy, P["shR"], arm, P["shR"] + P["elR"], arm, 18, cs["tunic"])
    c.arc(hx, hy, 11, 0, 7); c.set_source_rgb(*SKIN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    _prop(c, P, hx, hy, t)
    c.restore()

def _prop(c, P, hx, hy, t):
    p = P["prop"]
    if not p: return
    c.set_line_width(5)
    if p == "spade":
        a = P.get("spade", .8); c.save(); c.translate(hx, hy); c.rotate(-a)
        c.set_source_rgb(.55, .38, .2); c.rectangle(-5, -10, 10, 150); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        c.move_to(-26, 140); c.line_to(26, 140); c.line_to(20, 195); c.line_to(-20, 195); c.close_path(); c.set_source_rgb(.45, .45, .45); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        c.set_source_rgb(.32, .24, .12); c.arc(0, 180, 16, 0, 7); c.fill(); c.restore()
    elif p == "bucket":
        c.move_to(hx, hy); c.line_to(hx, hy + 20); c.set_source_rgb(*INK); c.stroke()
        c.move_to(hx - 32, hy + 20); c.line_to(hx + 32, hy + 20); c.line_to(hx + 25, hy + 85); c.line_to(hx - 25, hy + 85); c.close_path()
        c.set_source_rgb(.55, .38, .2); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        for yy in (40, 68): c.move_to(hx - 30, hy + yy); c.line_to(hx + 30, hy + yy); c.stroke()
    elif p == "lantern":
        fl = .85 + .15 * math.sin(t * 13)
        g = cairo.RadialGradient(hx, hy + 30, 5, hx, hy + 30, 170); g.add_color_stop_rgba(0, 1, .85, .4, .55 * fl); g.add_color_stop_rgba(1, 1, .8, .3, 0)
        c.set_source(g); c.arc(hx, hy + 30, 170, 0, 7); c.fill()
        c.rectangle(hx - 16, hy + 8, 32, 44); c.set_source_rgb(1, .86, .45); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    elif p in ("rope", "rope_up"):
        c.set_source_rgb(.55, .42, .25); c.set_line_width(5); c.move_to(hx, hy); c.line_to(hx + 10, hy - 900); c.stroke()
    elif p == "bread":
        c.arc(hx + 8, hy - 6, 18, 0, 7); c.set_source_rgb(.8, .6, .3); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    elif p == "broom":
        a = P.get("broom", .5); c.save(); c.translate(hx, hy); c.rotate(-a)
        c.set_source_rgb(.55, .38, .2); c.rectangle(-4, -30, 8, 170); c.fill()
        c.move_to(-28, 140); c.line_to(28, 140); c.line_to(38, 190); c.line_to(-38, 190); c.close_path(); c.set_source_rgb(.85, .72, .35); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.restore()
    elif p == "ring":
        c.set_source_rgb(.85, .85, .9); c.set_line_width(6); c.arc(hx + 18, hy - 8, 11, 0, 7); c.stroke()
        c.set_source_rgba(1, 1, 1, .5 + .5 * math.sin(t * 6)); c.arc(hx + 22, hy - 14, 3, 0, 7); c.fill()
    elif p == "pole":  # bamboo pole, rattling wires at the tip
        a = P.get("pole", .4); L = 215
        tx, ty = hx + math.sin(a) * L, hy - math.cos(a) * L
        c.set_source_rgb(*INK); c.set_line_width(13); c.move_to(hx - math.sin(a) * 60, hy + math.cos(a) * 60); c.line_to(tx, ty); c.stroke()
        c.set_source_rgb(.82, .72, .42); c.set_line_width(7); c.move_to(hx - math.sin(a) * 60, hy + math.cos(a) * 60); c.line_to(tx, ty); c.stroke()
        for j in range(1, 6):
            px, py = hx + math.sin(a) * L * j / 6, hy - math.cos(a) * L * j / 6
            c.set_source_rgb(*INK); c.set_line_width(3); c.move_to(px - 6, py - 2); c.line_to(px + 6, py + 2); c.stroke()
        c.set_line_width(3)
        for j in range(4):
            jit = 6 * math.sin(t * 40 + j)
            c.move_to(tx, ty); c.line_to(tx + 18 + jit, ty - 10 + j * 8); c.stroke()
    elif p == "stick":
        c.save(); c.translate(hx, hy); c.rotate(-.6)
        c.set_source_rgb(.4, .26, .14); c.rectangle(-6, -100, 12, 120); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()
    elif p == "quill":
        c.set_source_rgb(.95, .93, .88); c.move_to(hx, hy); c.curve_to(hx + 20, hy - 50, hx + 50, hy - 110, hx + 30, hy - 160); c.curve_to(hx + 10, hy - 110, hx - 5, hy - 50, hx, hy); c.fill()
