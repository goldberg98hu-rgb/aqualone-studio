"""Cairo 2D stickman engine in the LAST STICKMAN thumbnail style."""
import cairo, math, random
W, H = 1920, 1080
FPS = 30
pi = math.pi
GOLD = (1, .78, .38); RED = (1, .13, .08); ORANGE = (1, .52, .12); YEL = (1, .82, .1); WHITE = (1, 1, 1)
INK = (.03, .02, .05)

def hsh(*a):
    x = math.sin(sum(v * k for v, k in zip(a, (12.9898, 78.233, 37.719, 4.581)))) * 43758.5453
    return x - math.floor(x)

def lerp(a, b, t): return a + (b - a) * t
def clamp(x, a=0, b=1): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def mixc(c1, c2, t): return tuple(lerp(a, b, t) for a, b in zip(c1, c2))
def seg(p, a, b): return clamp((p - a) / (b - a)) if b > a else float(p >= a)

# ------------------------------------------------ basics
def rgb(ctx, c, a=1): ctx.set_source_rgba(*c, a)

def glow(ctx, x, y, r, c, a=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *c, a); g.add_color_stop_rgba(.4, *c, a * .35); g.add_color_stop_rgba(1, *c, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * pi); ctx.fill()

def vgrad(ctx, y0, y1, stops, x0=0, x1=W):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for o, c in stops: g.add_color_stop_rgb(o, *c)
    ctx.set_source(g); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.fill()

def vignette(ctx, s=.75):
    g = cairo.RadialGradient(W / 2, H / 2, H * .35, W / 2, H / 2, W * .75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, s)
    ctx.set_source(g); ctx.paint()

def line(ctx, pts, w, c=INK, a=1):
    ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    rgb(ctx, c, a); ctx.stroke()

def circle(ctx, x, y, r, c=INK, a=1):
    ctx.arc(x, y, r, 0, 2 * pi); rgb(ctx, c, a); ctx.fill()

def rrect(ctx, x, y, w, h, r, c, a=1):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, pi / 2)
    ctx.arc(x + r, y + h - r, r, pi / 2, pi); ctx.arc(x + r, y + r, r, pi, 3 * pi / 2); ctx.close_path()
    rgb(ctx, c, a); ctx.fill()

def text(ctx, s, x, y, size, c=WHITE, stroke=10, align="c", font="Anton", a=1):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    e = ctx.text_extents(s); tx = x - e.width / 2 - e.x_bearing if align == "c" else x
    ctx.move_to(tx, y); ctx.text_path(s)
    ctx.set_line_width(stroke); ctx.set_line_join(cairo.LINE_JOIN_ROUND); rgb(ctx, (0, 0, 0), a); ctx.stroke_preserve()
    rgb(ctx, c, a); ctx.fill()
    return e.x_advance

# ------------------------------------------------ fire / fx
def fire(ctx, x, y, s, t, seed=0):
    glow(ctx, x, y - s * .5, s * 3.2, ORANGE, .55)
    for i in range(9):
        ph = t * (7 + i) + seed * 3 + i
        fx = x + (hsh(i, seed) - .5) * s * 1.1 + math.sin(ph) * s * .08
        hh = s * (.9 + .6 * math.sin(ph * 1.3) ** 2) * (1 - abs(fx - x) / (s * 1.3))
        ww = s * .32
        for c, k in ((ORANGE, 1), (YEL, .55)):
            ctx.move_to(fx - ww * k, y); ctx.curve_to(fx - ww * k, y - hh * .5 * k, fx, y - hh * k * .8, fx + math.sin(ph) * ww * .3, y - hh * k)
            ctx.curve_to(fx, y - hh * .8 * k, fx + ww * k, y - hh * .5 * k, fx + ww * k, y); rgb(ctx, c, .85); ctx.fill()
    for j in range(6):  # embers
        k = (t * .6 + hsh(j, seed)) % 1
        circle(ctx, x + (hsh(j, seed, 3) - .5) * s * 2 + math.sin(t * 3 + j) * 10, y - s * 1.2 - k * s * 4, 3 * (1 - k) + 1, YEL, 1 - k)

def explosion(ctx, x, y, p, s=1):
    if p <= 0 or p >= 1.4: return
    r = s * 380 * ease(min(1, p * 1.8))
    a = clamp(1.4 - p)
    glow(ctx, x, y, r * 2.2, ORANGE, a)
    for i in range(14):
        ang = hsh(i) * 2 * pi; d = r * (.3 + .5 * hsh(i, 2))
        circle(ctx, x + math.cos(ang) * d, y + math.sin(ang) * d * .7, r * (.35 + .25 * hsh(i, 3)), mixc(YEL, ORANGE, hsh(i, 4)), a * .8)
    circle(ctx, x, y, r * .45, (1, .95, .7), a)

def beam(ctx, x, y, ang, length, spread, a=.55, c=(1, .95, .75)):
    g = cairo.RadialGradient(x, y, 0, x, y, length)
    g.add_color_stop_rgba(0, *c, a); g.add_color_stop_rgba(1, *c, 0)
    ctx.move_to(x, y); ctx.arc(x, y, length, ang - spread, ang + spread); ctx.close_path(); ctx.set_source(g); ctx.fill()

def red_flash(ctx, a): ctx.set_source_rgba(1, .05, .03, a); ctx.paint()
def white_flash(ctx, a): ctx.set_source_rgba(1, 1, 1, a); ctx.paint()

# ------------------------------------------------ side-view character
def pose_idle(t, lean=0.0):
    b = math.sin(t * 2) * .02
    return dict(lean=lean + b, legs=[(.08, .05), (-.08, -.05)], arms=[(.12, .2), (-.1, .1)], drop=0, tilt=0)

def pose_walk(ph, lean=.06, amp=.42):
    s = math.sin(ph)
    return dict(lean=lean, legs=[(amp * s, amp * s - .35 * max(0, -math.cos(ph))), (-amp * s, -amp * s - .35 * max(0, math.cos(ph)))],
                arms=[(-.35 * s, -.35 * s + .35), (.35 * s, .35 * s + .35)], drop=-abs(math.sin(ph)) * .015, tilt=0)

def pose_run(ph, lean=.32):
    s, c = math.sin(ph), math.cos(ph)
    return dict(lean=lean, legs=[(.8 * s + .15, .8 * s - .55 - .55 * c), (-.8 * s + .15, -.8 * s - .55 + .55 * c)],
                arms=[(-.95 * s, -.95 * s + 1.5), (.95 * s, .95 * s + 1.5)], drop=.03 - abs(s) * .05, tilt=-.1)

def pose_crouch(ph=0, lean=.45, moving=False):
    s = math.sin(ph) * (.3 if moving else 0)
    return dict(lean=lean, legs=[(1.05 + s, -.35 + s), (.75 - s, -.55 - s)], arms=[(.9, 1.4), (.5, 1.2)], drop=.14, tilt=-.2)

def pose_hunch(t, twitch=0.0):
    j = math.sin(t * 23) * twitch
    return dict(lean=.42 + j * .1, legs=[(.18, -.05), (-.15, -.2)], arms=[(.25 + j * .3, .15), (.1, -.05)], drop=.04, tilt=-.35 + j)

def pose_gallop(ph):
    s = math.sin(ph)
    return dict(lean=1.05, legs=[(.7 * s + .3, .7 * s - .8), (-.7 * s + .3, -.7 * s - .8)],
                arms=[(1.1 + .8 * s, 1.0 + .8 * s), (1.1 - .8 * s, 1.0 - .8 * s)], drop=.18, tilt=-.9)

def pose_aim(t, lean=.05):
    p = pose_idle(t, lean); p["arms"] = [(1.45, 1.55), (1.1, 1.5)]; return p

def pose_kneel(t):
    return dict(lean=.25 + math.sin(t * 3) * .03, legs=[(1.5, .0), (.15, -1.45)], arms=[(.9 + math.sin(t * 5) * .3, 1.6), (.7, 1.3)], drop=.17, tilt=-.15)

def pose_sit(t):
    return dict(lean=-.05, legs=[(1.5, 1.6), (1.4, 1.2)], arms=[(.6, 1.2), (.3, .8)], drop=.33, tilt=0)

def pose_climb(ph):
    s = math.sin(ph)
    return dict(lean=0, legs=[(.6 + .5 * s, -.1), (.6 - .5 * s, -.1)], arms=[(2.8 + .25 * s, 2.9), (2.8 - .25 * s, 2.9)], drop=0, tilt=-.3)

def pose_throw(p):
    k = ease(p)
    return dict(lean=.1, legs=[(.3, .2), (-.3, -.3)], arms=[(lerp(-2.4, 1.6, k), lerp(-2.0, 1.7, k)), (.4, .6)], drop=0, tilt=0)

def stick(ctx, x, y, h, pose, face=1, kind="zero", rifle=False, eyes=None, beam_on=False, eye_a=1.0, rim=None, look=0.0):
    """x,y = ground point under hips. kind: zero|hollow|pip|civ"""
    R = h * .18; T = h * .27; L1 = L2 = h * .2; A1 = A2 = h * .16; lw = h * .095
    hipx, hipy = x, y - (L1 + L2) * .97 + pose["drop"] * h
    lean = pose["lean"]
    nx, ny = hipx + math.sin(lean) * T * face, hipy - math.cos(lean) * T
    ht = lean + pose["tilt"] + look
    hx, hy = nx + math.sin(ht) * R * 1.05 * face, ny - math.cos(ht) * R * 1.05
    sx, sy = lerp(nx, hipx, .12), lerp(ny, hipy, .12)
    def limb(ox, oy, a1, a2, l1, l2):
        kx, ky = ox + math.sin(a1) * l1 * face, oy + math.cos(a1) * l1
        return [(ox, oy), (kx, ky), (kx + math.sin(a2) * l2 * face, ky + math.cos(a2) * l2)]
    legs = [limb(hipx, hipy, *a, L1, L2) for a in pose["legs"]]
    arms = [limb(sx, sy, *a, A1, A2) for a in pose["arms"]]
    rimc = rim if rim is not None else (GOLD if kind == "zero" else RED if kind == "hollow" else None)

    def body(col, dx=0, dy=0, a=1):
        for P in legs + arms: line(ctx, [(px + dx, py + dy) for px, py in P], lw, col, a)
        line(ctx, [(hipx + dx, hipy + dy), (nx + dx, ny + dy)], lw * 1.15, col, a)
        circle(ctx, hx + dx, hy + dy, R, col, a)
    if rimc: body(rimc, -3 * face, -3, .9 if kind == "zero" else .55)
    if kind == "pip":
        circle(ctx, hx - R * .12 * face, hy - R * .05, R * 1.16, YEL)
        line(ctx, [(hx - R * .5 * face, hy + R * .6), (nx - R * .1 * face, ny + T * .35)], lw * 1.4, YEL)
    body(INK)
    if kind == "pip": circle(ctx, hx + R * .22 * face, hy + R * .08, R * .8, INK)
    if rifle:
        hx2, hy2 = arms[0][2]
        ang = math.atan2(hy2 - sy, (hx2 - sx) * face) if pose["arms"][0][0] > 1.0 else math.atan2(.35, 1)
        if pose["arms"][0][0] <= 1.0 and kind == "zero":  # slung on back
            line(ctx, [(nx - 6 * face, ny + 5), (hipx - 30 * face, hipy - 10)], lw * .5, (.12, .1, .12))
        else:
            bx, by = hx2 + math.cos(ang) * h * .38 * face, hy2 + math.sin(ang) * h * .38
            line(ctx, [(hx2 - math.cos(ang) * h * .15 * face, hy2 - math.sin(ang) * h * .15), (bx, by)], lw * .55, (.1, .09, .12))
            circle(ctx, bx - math.cos(ang) * h * .1 * face, by - math.sin(ang) * h * .1 + lw * .3, lw * .3, (.35, .33, .3))
            if beam_on: beam(ctx, bx, by, math.atan2(math.sin(ang), math.cos(ang) * face), h * 4, .2, .6)
    # eyes
    ec = eyes or (RED if kind == "hollow" else WHITE)
    ex, ey = hx + R * .42 * face, hy - R * .05
    if ec == RED:
        glow(ctx, ex, ey, R * 1.3, RED, .5 * eye_a)
        for k in (-1, 1):
            cx = ex + k * R * .2 * face - R * .05 * face
            ctx.save(); ctx.translate(cx, ey); ctx.rotate(k * .35 * face); ctx.scale(R * .17, R * .07)
            ctx.arc(0, 0, 1, 0, 2 * pi); ctx.restore(); rgb(ctx, (1, .25, .15), eye_a); ctx.fill()
    else:
        for k in (-1, 1):
            ctx.save(); ctx.translate(ex + k * R * .17 * face, ey); ctx.scale(R * .08, R * .12); ctx.arc(0, 0, 1, 0, 2 * pi); ctx.restore()
            rgb(ctx, ec, eye_a); ctx.fill()
    return dict(head=(hx, hy), hand=arms[0][2], neck=(nx, ny))

# ------------------------------------------------ top-down character
def topchar(ctx, x, y, r, ang, kind="zero", ph=0.0, moving=False, rifle=False, eye_a=1.0, aim=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.save(); ctx.translate(r * .5, r * .6); ctx.scale(1.2, .8); circle(ctx, 0, 0, r * 1.25, (0, 0, 0), .35); ctx.restore()
    s = math.sin(ph) if moving else 0
    lw = r * .55
    for k in (-1, 1):
        line(ctx, [(-r * .15, k * r * .45), (-r * (1.0 + .5 * s * k), k * r * .55)], lw)  # legs
    if aim or rifle:
        line(ctx, [(0, r * .8), (r * 1.2, r * .25)], lw * .8); line(ctx, [(0, -r * .8), (r * 1.1, r * .1)], lw * .8)
        line(ctx, [(r * .2, r * .2), (r * 2.4, r * .2)], lw * .45, (.12, .1, .12))
    else:
        for k in (-1, 1): line(ctx, [(0, k * r * .85), (r * (.4 - .6 * s * k), k * r * 1.25)], lw * .8)
    line(ctx, [(0, -r * .75), (0, r * .75)], lw * 1.1)
    if kind == "zero": circle(ctx, -r * .08, -r * .08, r * 1.04, GOLD, .9)
    if kind == "hollow": circle(ctx, -r * .06, -r * .06, r * 1.03, RED, .45)
    if kind == "pip": circle(ctx, -r * .1, 0, r * 1.1, YEL)
    if kind == "nine": circle(ctx, -r * .1, 0, r * 1.1, (.1, .85, .85))
    circle(ctx, 0, 0, r, INK)
    if kind == "hollow":
        glow(ctx, r * .7, 0, r * 1.1, RED, .55 * eye_a)
        for k in (-1, 1):
            ctx.save(); ctx.translate(r * .62, k * r * .3); ctx.rotate(-k * .4); ctx.scale(r * .1, r * .22); ctx.arc(0, 0, 1, 0, 2 * pi); ctx.restore()
            rgb(ctx, (1, .25, .15), eye_a); ctx.fill()
    elif kind in ("zero", "pip", "civ", "nine"):
        for k in (-1, 1): circle(ctx, r * .62, k * r * .25, r * .09, WHITE, eye_a)
    ctx.restore()

# ------------------------------------------------ environments
_rnd = random.Random(3)
BUILD = [(_rnd.randint(140, 320), _rnd.randint(200, 620), _rnd.random()) for _ in range(60)]
BUILD2 = [(_rnd.randint(90, 220), _rnd.randint(120, 380), _rnd.random()) for _ in range(80)]

SKY = {"night": [(0, (.06, .04, .13)), (.7, (.2, .13, .3)), (1, (.3, .18, .34))],
       "dawn": [(0, (.22, .2, .42)), (.55, (.95, .55, .45)), (1, (1, .82, .5))],
       "day": [(0, (.42, .5, .66)), (1, (.78, .74, .72))],
       "dusk": [(0, (.12, .08, .25)), (.6, (.6, .28, .3)), (1, (.95, .5, .25))],
       "red": [(0, (.4, .02, .03)), (1, (.95, .15, .08))]}
BLDC = {"night": ((.09, .07, .15), (.13, .1, .2)), "dawn": ((.2, .13, .22), (.32, .2, .3)),
        "day": ((.33, .33, .4), (.45, .45, .52)), "dusk": ((.12, .07, .15), (.2, .11, .2)), "red": ((.15, .02, .04), (.25, .04, .06))}

def sky(ctx, tod="night", ground=820):
    vgrad(ctx, 0, ground, SKY[tod])
    if tod == "night":
        for i in range(70):
            circle(ctx, hsh(i, 1) * W, hsh(i, 2) * ground * .6, 1.2 + hsh(i, 3) * 1.5, WHITE, .25 + .3 * hsh(i, 4))

def skyline(ctx, camx, ground=820, tod="night", par=(.15, .35), redlight=None, t=0):
    cb, cf = BLDC[tod]
    for layer, (B, col, p) in enumerate(((BUILD, cb, par[0]), (BUILD2, cf, par[1]))):
        x = -((camx * p) % 4200) - 200
        i = 0
        while x < W + 200:
            w, h, r = B[i % len(B)]
            h = h * (.75 if layer else 1)
            ctx.rectangle(x, ground - h, w - 6, h); rgb(ctx, col); ctx.fill()
            if layer == 1 and r > .6:  # dead windows
                for wy in range(int(ground - h + 25), ground - 60, 46):
                    for wx in range(int(x + 16), int(x + w - 30), 38):
                        if hsh(wx, wy) > .82: ctx.rectangle(wx, wy, 14, 20); rgb(ctx, (.3, .22, .3) if tod == "night" else (.55, .5, .5)); ctx.fill()
            if layer == 0 and r > .85 and redlight is not None:
                glow(ctx, x + w / 2, ground - h - 40, 40, RED, .6 * (math.sin(t * 3) > 0))
                line(ctx, [(x + w / 2, ground - h), (x + w / 2, ground - h - 40)], 6, col)
            x += w; i += 1

def street(ctx, camx, ground=820, tod="night"):
    base = {"night": (.16, .14, .21), "dawn": (.3, .24, .3), "day": (.38, .36, .4), "dusk": (.2, .14, .2), "red": (.2, .05, .06)}[tod]
    vgrad(ctx, ground, H, [(0, mixc(base, (0, 0, 0), .1)), (1, mixc(base, (0, 0, 0), .5))])
    ctx.rectangle(0, ground - 6, W, 10); rgb(ctx, mixc(base, WHITE, .12)); ctx.fill()
    off = -(camx % 260)
    for i in range(10):
        ctx.rectangle(off + i * 260, ground + 150, 140, 10); rgb(ctx, (.75, .7, .55), .35); ctx.fill()
    for i in range(14):  # cracks
        cx = ((hsh(i, 5) * 4000 - camx) % 2400) - 200
        line(ctx, [(cx, ground + 40 + hsh(i) * 180), (cx + 40, ground + 60 + hsh(i) * 180), (cx + 70, ground + 50 + hsh(i) * 190)], 3, (0, 0, 0), .4)

def car(ctx, x, y, w=330, col=(.25, .3, .45), wreck=False, door=False):
    rrect(ctx, x, y - 95, w, 70, 18, col)
    ctx.move_to(x + w * .22, y - 95); ctx.line_to(x + w * .34, y - 150); ctx.line_to(x + w * .7, y - 150); ctx.line_to(x + w * .8, y - 95)
    rgb(ctx, mixc(col, (0, 0, 0), .15)); ctx.fill()
    ctx.move_to(x + w * .27, y - 98); ctx.line_to(x + w * .36, y - 140); ctx.line_to(x + w * .51, y - 140); ctx.line_to(x + w * .51, y - 98)
    rgb(ctx, (.05, .05, .1)); ctx.fill()
    ctx.move_to(x + w * .54, y - 98); ctx.line_to(x + w * .54, y - 140); ctx.line_to(x + w * .68, y - 140); ctx.line_to(x + w * .76, y - 98); ctx.fill()
    for wx in (x + w * .2, x + w * .8): circle(ctx, wx, y - 25, 28, (.05, .05, .07)); circle(ctx, wx, y - 25, 12, (.3, .3, .32))
    if door:
        ctx.move_to(x + w * .51, y - 98); ctx.line_to(x + w * .62, y - 160); ctx.line_to(x + w * .66, y - 60); ctx.close_path(); rgb(ctx, mixc(col, (0, 0, 0), .3)); ctx.fill()
    if wreck: line(ctx, [(x + w * .3, y - 130), (x + w * .45, y - 110), (x + w * .4, y - 100)], 3, (.8, .8, .9), .5)

def streetlight(ctx, x, ground, t, on=True, flicker=False):
    line(ctx, [(x, ground), (x, ground - 430), (x + 70, ground - 450)], 12, (.08, .06, .1))
    lit = on and (not flicker or hsh(int(t * 12)) > .3)
    if lit:
        ctx.move_to(x + 60, ground - 445); ctx.line_to(x - 120, ground); ctx.line_to(x + 260, ground); ctx.close_path()
        g = cairo.LinearGradient(0, ground - 445, 0, ground); g.add_color_stop_rgba(0, *GOLD, .45); g.add_color_stop_rgba(1, *GOLD, .05)
        ctx.set_source(g); ctx.fill(); glow(ctx, x + 70, ground - 445, 70, GOLD, .9)
        ctx.save(); ctx.translate(x + 70, ground + 10); ctx.scale(1, .18); glow(ctx, 0, 0, 220, GOLD, .35); ctx.restore()

def side_scene(ctx, camx, t, tod="night", cars=True, lights=True, ground=820, redlight=False):
    sky(ctx, tod, ground); skyline(ctx, camx, ground, tod, redlight=redlight or None, t=t); street(ctx, camx, ground, tod)
    if cars:
        for i, (wx, col) in enumerate([(300, (.25, .3, .45)), (1300, (.5, .12, .12)), (2400, (.3, .32, .35)), (3300, (.22, .35, .3)), (4300, (.45, .4, .2))]):
            x = ((wx - camx) % 5000) - 400
            if -400 < x < W + 50: car(ctx, x, ground + 6, col=col if tod != "night" else mixc(col, (.1, .06, .15), .45), door=i % 2 == 0)
    if lights:
        for wx in (900, 2900, 4200):
            x = ((wx - camx) % 5000) - 400
            if -400 < x < W + 400: streetlight(ctx, x, ground, t, on=False)

def topdown_city(ctx, t, ox=0, oy=0, zoom=1.0, fires=True, tod="night", casings=True, spotlight=True, ring=None):
    """Thumbnail intersection. World coords centered at (0,0)."""
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(zoom, zoom); ctx.translate(-ox, -oy)
    base = {"night": (.21, .19, .27), "dawn": (.42, .36, .38)}[tod]
    ctx.rectangle(-9000, -9000, 18000, 18000); rgb(ctx, base); ctx.fill()
    for i in range(120):  # asphalt texture
        circle(ctx, (hsh(i, 1) - .5) * 4000, (hsh(i, 2) - .5) * 3000, 30 + hsh(i, 3) * 90, (0, 0, 0), .06)
    for sx in (-1, 1):  # sidewalks / building blocks
        for sy in (-1, 1):
            ctx.rectangle(sx * 520 - (8000 if sx < 0 else 0), sy * 420 - (8000 if sy < 0 else 0), 8000, 8000); rgb(ctx, mixc(base, (0, 0, 0), .2)); ctx.fill()
            ctx.rectangle(sx * 560 - (8000 if sx < 0 else 0), sy * 460 - (8000 if sy < 0 else 0), 8000, 8000); rgb(ctx, mixc(base, (0, 0, 0), .5)); ctx.fill()
    for k in range(-6, 7):  # lane lines + crosswalks
        if abs(k) > 1: ctx.rectangle(k * 230, -6, 110, 12); ctx.rectangle(-6, k * 210, 12, 100); rgb(ctx, (.8, .75, .6), .45); ctx.fill()
    for k in range(-4, 5):
        for (x, y, w_, h_) in ((-450, k * 80 - 20, 70, 40), (380, k * 80 - 20, 70, 40), (k * 95 - 25, -380, 50, 70), (k * 95 - 25, 310, 50, 70)):
            ctx.rectangle(x, y, w_, h_); rgb(ctx, (.85, .82, .75), .35); ctx.fill()
    for i in range(30):  # cracks
        cx, cy = (hsh(i, 7) - .5) * 1200, (hsh(i, 8) - .5) * 900
        line(ctx, [(cx, cy), (cx + 40, cy + 25), (cx + 30, cy + 70), (cx + 70, cy + 95)], 3, (0, 0, 0), .45)
    # props
    def tcar(x, y, a, col):
        ctx.save(); ctx.translate(x, y); ctx.rotate(a); rrect(ctx, -130, -65, 260, 130, 26, col)
        rrect(ctx, -60, -55, 120, 110, 14, mixc(col, (0, 0, 0), .45)); ctx.restore()
    tcar(620, -420, .5, (.72, .12, .1)); tcar(-640, 430, -.35, (.32, .38, .55))
    for (x, y) in ((-700, 120), (-560, 250), (700, 200), (560, -60)):
        ctx.save(); ctx.translate(x, y); ctx.rotate(hsh(x) * 1.5); rrect(ctx, -55, -45, 110, 90, 6, (.55, .35, .18))
        line(ctx, [(-55, -45), (55, 45)], 5, (.35, .2, .1)); ctx.restore()
    for (x, y) in ((-620, -120), (760, 330), (-420, 520)):
        circle(ctx, x, y, 48, (.75, .1, .06)); circle(ctx, x, y, 30, (.55, .05, .04)); circle(ctx, x - 12, y - 12, 10, (1, .5, .3), .5)
    if casings:
        for i in range(26):
            cx, cy = (hsh(i, 11) - .5) * 600, (hsh(i, 12) - .5) * 450
            ctx.save(); ctx.translate(cx, cy); ctx.rotate(hsh(i, 13) * 6); rrect(ctx, -9, -4, 18, 8, 4, (.95, .7, .25)); ctx.restore()
    if spotlight: glow(ctx, 0, 0, 380, GOLD, .55)
    if fires:
        fire(ctx, 640, -450, 70, t, 1); fire(ctx, -1000, -150, 80, t, 2); fire(ctx, -680, 480, 60, t, 3); fire(ctx, 1000, 120, 75, t, 4)
    return ctx  # caller must ctx.restore()

def fade(ctx, a):
    if a > 0: ctx.set_source_rgba(0, 0, 0, clamp(a)); ctx.paint()
