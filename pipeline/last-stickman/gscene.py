"""Data-driven scene renderer for LAST STICKMAN episodes.
spec keys:
  bg: 'side' | 'top' | 'tunnel' | 'store' | 'roof' | 'alley' | 'hall' | 'tower' | 'stairs' | 'clock' | 'black' | 'water' | 'interior'
  tod: night|day|dawn|dusk|red ; camx: (a,b) ; zoom: (z0,z1[,cx,cy])
  actors: [dict(k=zero|hollow|pip|civ|nine, a=action, x=(x0,x1), y=(y0,y1)|y, h, f=face, w=(p0,p1) visible window,
                 eyes=RED|WHITE|'flip:p', rifle, beam, look)]
  top: [dict(k, x=(..), y=(..), r, ang, a=move|aim|idle)]  for bg=='top'
  ring: dict(n, r0, r1, k)  top-down ring of hollows
  props: [('bus',x0,x1,y), ('clock',x,y,s), ('bench',x), ('cup',x,y), ('fire',x,y,s), ('streetlight',x), ('car',x,col), ('radio',x,y,s), ('watch',)]
  fx: [('flash',p,color), ('shake',p,amt), ('boom',x,y,p0), ('reset',p0,p1), ('fade',p0,p1), ('glow',x,y,r,color,a), ('rain',)]
"""
from engine import *
from scenes import tunnel_bg, store_bg, roof_bg, alley_bg, hall_bg, stairs_bg, tower_ext, water_tower, dawn_sky, radio, zoom_at, shake, hit, counter, car_interior, bus_bg, crowd_front
import math

TEAL = (.1, .85, .85)

def pose_for(a, t, p):
    if a == "run": return pose_run(t * 10)
    if a == "walk": return pose_walk(t * 6)
    if a == "sneak": return pose_crouch(t * 6, moving=True)
    if a == "crouch": return pose_crouch()
    if a == "hunch": return pose_hunch(t, .05)
    if a == "twitch": return pose_hunch(t, .3)
    if a == "gallop": return pose_gallop(t * 11)
    if a == "aim": return pose_aim(t)
    if a == "kneel": return pose_kneel(t)
    if a == "sit": return pose_sit(t)
    if a == "climb": return pose_climb(t * 5)
    if a == "throw": return pose_throw(seg(p, .3, .7))
    if a == "wave": q = pose_idle(t); q["arms"][0] = (2.6 + math.sin(t * 8) * .3, 2.9); return q
    if a == "reach": q = pose_idle(t); q["arms"][0] = (1.5, 1.6); return q
    if a == "point": q = pose_idle(t); q["arms"][0] = (1.6, 1.6); return q
    if a == "cower": return dict(pose_hunch(t, .3), lean=-.3, arms=[(2.6, 2.9), (2.4, 2.8)])
    if a == "float":
        return dict(lean=math.sin(t) * .3, legs=[(.4 + math.sin(t * 1.3) * .3, .2), (-.3, -.5)], arms=[(2.0 + math.sin(t * 1.7) * .4, 2.3), (1.2, 1.6)], drop=0, tilt=math.sin(t * .8) * .3)
    if a == "hold": q = pose_idle(t); q["arms"] = [(2.8, 3.0), (2.7, 3.0)]; return q
    if a == "hug": q = pose_idle(t); q["arms"] = [(1.4, 1.7), (1.3, 1.6)]; return q
    return pose_idle(t)

def draw_actor(c, A, u, D, t):
    p = u / D
    w = A.get("w", (0, 1))
    if not (w[0] <= p <= w[1]): return
    lp = seg(p, w[0], w[1])
    e = A.get("ease", True)
    k = ease(lp) if e else lp
    x = A["x"]; y = A.get("y", 820)
    x = lerp(x[0], x[1], k) if isinstance(x, tuple) else x
    y = lerp(y[0], y[1], k) if isinstance(y, tuple) else y
    if A.get("bob"): y += math.sin(t * 2 + x) * 25
    kind = A.get("k", "zero")
    eyes = A.get("eyes")
    if isinstance(eyes, str) and eyes.startswith("flip:"):
        fp = float(eyes[5:]); eyes = WHITE if p > fp else RED
    elif isinstance(eyes, str) and eyes.startswith("flipr:"):
        fp = float(eyes[6:]); eyes = RED if p > fp else WHITE
    rim = None
    if kind == "nine": kind_draw = "civ"; rim = TEAL
    else: kind_draw = kind
    pose = pose_for(A.get("a", "idle"), (A["frozen"] if A.get("frozen") is not None else t) + A.get("ph", 0), lp if A.get("frozen") is None else .5)
    cl = A.get("clip")
    if cl: c.save(); c.rectangle(*cl); c.clip()
    if A.get("flip"): c.save(); c.translate(x, y); c.scale(1, -1); c.translate(-x, -y)
    if A.get("rot"): c.save(); c.translate(x, y - A.get("h", 300) / 2); c.rotate(A["rot"] * (t if A.get("spin") else 1)); c.translate(-x, -(y - A.get("h", 300) / 2))
    info = stick(c, x, y, A.get("h", 300), pose, face=A.get("f", 1), kind=kind_draw, rifle=A.get("rifle", False),
                 beam_on=A.get("beam", False), eyes=eyes, rim=A.get("rim", rim), look=A.get("look", 0), eye_a=A.get("eye_a", 1))
    if A.get("rot"): c.restore()
    if A.get("flip"): c.restore()
    if A.get("rope"):
        rx, ry = A["rope"]; hx, hy = info["hand"] if not A.get("flip") else (x, y)
        c.move_to(hx, hy); c.curve_to(hx, (hy + ry) / 2 + 40, rx, (hy + ry) / 2 + 40, rx, ry); c.set_line_width(6); rgb(c, (1, .55, .1)); c.stroke()
    if cl: c.restore()
    if A.get("k") == "nine":  # teal scarf
        nx, ny = info["neck"]; f = A.get("f", 1); h = A.get("h", 300)
        line(c, [(nx - 18 * f, ny + 4), (nx + 14 * f, ny + 6)], h * .07, TEAL)
        line(c, [(nx - 14 * f, ny + 6), (nx - 60 * f - math.sin(t * 6) * 10, ny + 40 + math.sin(t * 5) * 8)], h * .05, TEAL)
    return info

def clock_tower(c, x, y, s, t, hand=None, glowc=None):
    rrect(c, x - 120 * s, y - 900 * s, 240 * s, 900 * s, 6, (.12, .1, .16))
    c.move_to(x - 140 * s, y - 900 * s); c.line_to(x, y - 1080 * s); c.line_to(x + 140 * s, y - 900 * s); rgb(c, (.1, .08, .14)); c.fill()
    cy = y - 720 * s
    if glowc: glow(c, x, cy, 260 * s, glowc, .5)
    circle(c, x, cy, 95 * s, (.92, .88, .75)); c.set_line_width(8 * s); rgb(c, INK); c.arc(x, cy, 95 * s, 0, 2 * pi); c.stroke()
    for i in range(12):
        a = i / 12 * 2 * pi; line(c, [(x + math.cos(a) * 78 * s, cy + math.sin(a) * 78 * s), (x + math.cos(a) * 88 * s, cy + math.sin(a) * 88 * s)], 5 * s)
    mins = hand if hand is not None else (t * 3) % 60
    am = mins / 60 * 2 * pi - pi / 2; ah = (8 + mins / 60) / 12 * 2 * pi - pi / 2
    line(c, [(x, cy), (x + math.cos(ah) * 50 * s, cy + math.sin(ah) * 50 * s)], 10 * s)
    line(c, [(x, cy), (x + math.cos(am) * 78 * s, cy + math.sin(am) * 78 * s)], 6 * s, (.6, .05, .05))
    circle(c, x, cy, 8 * s)

def bus(c, x, y, col=(.85, .65, .1)):
    rrect(c, x, y - 230, 620, 200, 24, col)
    for k in range(5): rrect(c, x + 30 + k * 115, y - 205, 90, 80, 8, (.12, .15, .22))
    for wx in (x + 110, x + 500): circle(c, wx, y - 25, 40, (.05, .05, .07)); circle(c, wx, y - 25, 16, (.35, .35, .38))
    circle(c, x + 610, y - 70, 14, (1, .95, .7))

def bench(c, x, y=820):
    line(c, [(x - 150, y - 90), (x + 150, y - 90)], 18, (.35, .22, .12)); line(c, [(x - 150, y - 150), (x + 150, y - 150)], 14, (.35, .22, .12))
    for k in (-130, 130): line(c, [(x + k, y - 90), (x + k, y)], 10, (.15, .15, .17)); line(c, [(x + k, y - 90), (x + k, y - 160)], 8, (.15, .15, .17))

def reset_wave(c, k):
    if k <= 0 or k >= 1: return
    x = lerp(-300, W + 300, k)
    g = cairo.LinearGradient(x - 500, 0, x + 60, 0)
    g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.85, .85, 1, 1, .85); g.add_color_stop_rgba(1, 1, 1, 1, 1)
    c.set_source(g); c.rectangle(x - 500, 0, 560, H); c.fill()
    c.rectangle(x + 60, 0, W, H); c.set_source_rgba(1, 1, 1, .05); c.fill()

def rain(c, t):
    for i in range(160):
        x = (hsh(i) * W + t * 200) % W; y = (hsh(i, 2) * H + t * 1400) % H
        line(c, [(x, y), (x - 8, y + 30)], 2, (.6, .7, .9), .35)


# --- EP19 (erased town) ---
def blank(c, x0, y0, x1, y1, a=1.0):  # unloaded-map white with a faint grid: where the world was erased
    if a <= 0: return
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    c.set_source_rgba(.92, .93, .95, a); c.paint()
    for gx in range(int(x0) - int(x0) % 60, int(x1) + 1, 60): line(c, [(gx, y0), (gx, y1)], 2, (.7, .72, .78), .6 * a)
    for gy in range(int(y0) - int(y0) % 60, int(y1) + 1, 60): line(c, [(x0, gy), (x1, gy)], 2, (.7, .72, .78), .6 * a)
    c.restore()

def edge_wall(c, ex, t, ground=820):  # soft-edged blank from x=ex to the right, with drifting grid flakes at the seam
    g = cairo.LinearGradient(ex - 160, 0, ex + 40, 0); g.add_color_stop_rgba(0, .92, .93, .95, 0); g.add_color_stop_rgba(1, .92, .93, .95, 1)
    c.set_source(g); c.rectangle(ex - 160, 0, 200, H); c.fill(); blank(c, ex + 40, 0, W + 10, H)
    for i in range(16):
        y = (hsh(i, 21) * H - t * 30 * (1 + hsh(i, 22))) % H; x = ex - 40 - hsh(i, 23) * 220
        rrect(c, x, y, 18, 18, 2, (.92, .93, .95), .5 + .4 * hsh(i, 24))

def house(c, x, ground, s, col, tod, lit=False):
    w, h = 300 * s, 210 * s; dk = tod in ("night", "dusk")
    cc = mixc(col, (.08, .06, .14), .55) if dk else col
    c.rectangle(x, ground - h, w, h); rgb(c, cc); c.fill()
    c.move_to(x - 25 * s, ground - h); c.line_to(x + w / 2, ground - h - 120 * s); c.line_to(x + w + 25 * s, ground - h); c.close_path(); rgb(c, mixc(cc, (0, 0, 0), .35)); c.fill()
    c.rectangle(x + w * .42, ground - 110 * s, 55 * s, 110 * s); rgb(c, mixc(cc, (0, 0, 0), .5)); c.fill()
    for wx in (x + 30 * s, x + w - 85 * s):
        c.rectangle(wx, ground - h + 50 * s, 55 * s, 50 * s); rgb(c, (1, .85, .5) if lit and dk else ((.12, .1, .16) if dk else (.55, .65, .8))); c.fill()

HCOL = [(.75, .55, .45), (.55, .65, .7), (.8, .75, .55), (.6, .5, .65), (.5, .65, .5), (.85, .6, .5), (.65, .6, .55)]
def town_bg(c, t, camx, tod, ground=820, gone=(), edge=None, lit=True):
    sky(c, tod, ground)
    for i in range(14):  # far hills
        x = ((i * 300 - camx * .2) % 4200) - 300; circle(c, x, ground + 40, 260 + 60 * hsh(i, 31), mixc(BLDC[tod][0], (.1, .15, .1), .3))
    street(c, camx, ground, tod)
    for i in range(16):
        x = ((i * 380 - camx) % 6080) - 400
        if -400 < x < W + 100:
            if i in gone: blank(c, x - 20, ground - 360, x + 340, ground + 4)
            else: house(c, x, ground, 1, HCOL[i % len(HCOL)], tod, lit=lit and hsh(i, 32) > .4)
    if edge is not None: edge_wall(c, edge, t, ground)

def mailtruck(c, x, y, s=1, tod="day"):
    c.save(); c.translate(x, y); c.scale(s, s)
    body = (.92, .92, .94) if tod != "night" else (.55, .55, .62)
    rrect(c, 0, -230, 280, 200, 14, body); rrect(c, 280, -170, 120, 140, 18, body)
    c.rectangle(300, -160, 70, 60); rgb(c, (.12, .15, .22)); c.fill()
    c.rectangle(0, -110, 400, 16); rgb(c, (.15, .3, .7)); c.fill(); c.rectangle(0, -90, 400, 8); rgb(c, (.8, .12, .12)); c.fill()
    for wx in (80, 330): circle(c, wx, -25, 32, (.05, .05, .07)); circle(c, wx, -25, 13, (.35, .35, .38))
    circle(c, 395, -60, 12, (1, .95, .7)); c.restore()

def wall_map(c, x, y, w, h, gone=0.0, drawn=False, t=0):  # paper map of the town; `gone` erases from the right
    rrect(c, x - 12, y - 12, w + 24, h + 24, 6, (.25, .18, .12)); c.rectangle(x, y, w, h); rgb(c, (.93, .88, .74) if drawn else (.86, .9, .88)); c.fill()
    for k in range(1, 5): line(c, [(x, y + h * k / 5 + (8 * math.sin(k) if drawn else 0)), (x + w, y + h * k / 5)], 6 if k == 2 else 3, (.55, .45, .4) if drawn else (.95, .8, .4))
    for k in range(1, 6): line(c, [(x + w * k / 6, y), (x + w * k / 6 + (10 * math.sin(k * 2) if drawn else 0), y + h)], 3, (.55, .45, .4) if drawn else (.95, .8, .4))
    for i in range(14):
        hx = x + 20 + hsh(i, 41) * (w - 60); hy = y + 20 + hsh(i, 42) * (h - 60)
        c.rectangle(hx, hy, 26, 22); rgb(c, (.45, .35, .3) if drawn else (.6, .62, .66)); c.fill()
    if drawn:
        line(c, [(x + w * .7, y + h * .25), (x + w * .76, y + h * .33)], 5, RED); line(c, [(x + w * .76, y + h * .25), (x + w * .7, y + h * .33)], 5, RED)
        circle(c, x + w * .3, y + h * .62, 10, (.1, .1, .1)); line(c, [(x + w * .3, y + h * .62 + 8), (x + w * .3, y + h * .62 + 34)], 4, (.1, .1, .1))
    if gone > 0: blank(c, x + w * (1 - gone), y, x + w, y + h)

def town_sign(c, x, ground, txt, a=1.0):
    for k in (-110, 110): line(c, [(x + k, ground), (x + k, ground - 220)], 12, (.3, .22, .15), a)
    rrect(c, x - 170, ground - 330, 340, 130, 10, (.15, .35, .2), a); text(c, txt, x, ground - 250, 40, WHITE, 6, a=a)
    text(c, "POP. 2,140", x, ground - 212, 24, (.9, .9, .8), 4, a=a)

def post_office(c, t, tod="day"):
    vgrad(c, 0, H, [(0, (.3, .25, .22)), (1, (.18, .14, .13))] if tod != "night" else [(0, (.12, .1, .12)), (1, (.07, .06, .08))])
    for r in range(5):
        for k in range(10): rrect(c, 120 + k * 72, 120 + r * 72, 64, 64, 4, (.42, .32, .22) if tod != "night" else (.2, .15, .12))
    for i in range(18): rrect(c, 130 + int(hsh(i, 51) * 10) * 72, 140 + int(hsh(i, 52) * 5) * 72, 44, 26, 2, (.95, .93, .85), .9)
    c.rectangle(0, 820, W, H); rgb(c, (.2, .15, .12) if tod != "night" else (.08, .06, .07)); c.fill()
    rrect(c, 0, 700, W, 130, 4, (.35, .25, .18) if tod != "night" else (.15, .11, .1)); line(c, [(0, 700), (W, 700)], 12, (.45, .33, .22) if tod != "night" else (.2, .15, .12))
    text(c, "U.S. POST OFFICE  -  MILLBROOK", 1400, 90, 40, (.95, .85, .55), 6)

def vesuvius(c, x, ground, plume, t, tod):  # twin-humped mountain; plume 0..1 grows the eruption column + umbrella cloud
    dk = tod in ("night", "dusk", "red")
    c.save(); c.translate(x, ground); c.scale(1.25, 1.55); c.translate(-x, -ground)
    c.move_to(x - 900, ground); c.curve_to(x - 500, ground - 200, x - 260, ground - 420, x - 120, ground - 440)
    c.line_to(x + 60, ground - 430); c.curve_to(x + 180, ground - 400, x + 260, ground - 360, x + 330, ground - 330)
    c.curve_to(x + 500, ground - 250, x + 700, ground - 120, x + 950, ground); c.close_path()
    rgb(c, (.16, .13, .18) if dk else (.36, .42, .3)); c.fill()
    if not dk:  # vineyard rows on the slopes
        for k in range(9): line(c, [(x - 640 + k * 150, ground - 30), (x - 560 + k * 140, ground - 150 + abs(k - 4) * 20)], 5, (.28, .36, .22), .7)
    c.restore()
    if plume <= 0: return
    top = lerp(ground - 680, 40, plume); cx = x - 120
    for i in range(26):  # column
        f = i / 25; y = lerp(ground - 670, top + 120, f); r = 50 + 90 * f + 20 * math.sin(t * 2 + i)
        circle(c, cx + math.sin(i * 1.3 + t) * 20 * f, y, r, mixc((.62, .5, .45), (.42, .4, .42), f), .95)
    for i in range(14):  # umbrella-pine top
        a_ = i / 13; circle(c, cx + (a_ - .5) * 1100 * plume + math.sin(t + i) * 15, top + 60 + 40 * math.sin(i * 2.1), 140 * plume + 40, (.38, .36, .38), .95)
    glow(c, cx, ground - 670, 260, ORANGE, .5 * plume)

ASHC = (.62, .6, .58)
def roman_street(c, t, camx, tod, ground=820, ruin=False, ash=0.0, forum=False, outside=False, gate=None):
    if forum:  # colonnade with a temple front
        for i in range(12):
            x = ((i * 190 - camx * .8) % 2400) - 200; h = 520 if not ruin else 300 + 200 * hsh(i, 61)
            c.rectangle(x, ground - h, 46, h); rgb(c, (.86, .82, .72) if not tod in ("night", "red") else (.3, .27, .3)); c.fill()
            if not ruin: c.rectangle(x - 14, ground - h - 26, 74, 26); c.fill()
        if not ruin: c.rectangle(-50, ground - 546, W + 100, 34); rgb(c, (.8, .75, .65) if tod not in ("night", "red") else (.26, .23, .27)); c.fill()
    elif outside:  # road out of town, tombs and cypress trees
        for i in range(8):
            x = ((i * 330 - camx) % 2640) - 300; h = 140 + 80 * hsh(i, 62)
            rrect(c, x, ground - h, 150, h, 6, (.78, .74, .66) if tod == "day" else (.22, .2, .25))
            c.move_to(x + 220, ground); c.curve_to(x + 190, ground - 200, x + 235, ground - 320, x + 245, ground - 340); c.curve_to(x + 255, ground - 320, x + 300, ground - 200, x + 270, ground); c.close_path(); rgb(c, (.12, .22, .12) if tod == "day" else (.05, .08, .07)); c.fill()
    else:
        for i in range(14):
            x = ((i * 300 - camx) % 4200) - 300
            if not -320 < x < W + 20: continue
            dk = tod in ("night", "red", "dusk"); h = 300 + 50 * hsh(i, 63)
            if ruin: h = 180 + 200 * hsh(i, 64)
            upc = (.86, .78, .6) if not ruin else (.6, .56, .5); loc = (.62, .12, .1) if not ruin else (.45, .3, .28)
            if dk: upc = mixc(upc, (.05, .03, .08), .65); loc = mixc(loc, (.05, .03, .08), .6)
            c.rectangle(x, ground - h, 296, h); rgb(c, upc); c.fill(); c.rectangle(x, ground - 150, 296, 150); rgb(c, loc); c.fill()
            if ruin:  # broken top edge
                c.move_to(x, ground - h)
                for k in range(7): c.line_to(x + k * 49, ground - h - 30 * hsh(i, k + 70))
                c.line_to(x + 296, ground - h); c.close_path(); rgb(c, upc); c.fill()
            else:
                c.move_to(x - 16, ground - h); c.line_to(x + 148, ground - h - 50); c.line_to(x + 312, ground - h); c.close_path(); rgb(c, (.62, .28, .18) if not dk else (.2, .1, .1)); c.fill()
            c.rectangle(x + 110, ground - 220, 76, 220); rgb(c, (.08, .05, .06)); c.fill()  # doorway
            if not ruin and hsh(i, 65) > .45:  # painted election notice
                for k in range(3): line(c, [(x + 30, ground - h + 70 + k * 26), (x + 30 + 60 + 140 * hsh(i, k + 80), ground - h + 70 + k * 26)], 9, (.72, .08, .06) if not dk else (.3, .05, .05), .85)
            if hsh(i, 66) > .6 and not ruin: c.rectangle(x + 20, ground - 240, 26, 240); rgb(c, mixc(upc, WHITE, .3)); c.fill()  # column
    if gate is not None:  # arched city gate
        gx = gate - camx; c.rectangle(gx - 260, ground - 520, 520, 520); rgb(c, (.55, .5, .44) if tod == "day" else (.18, .16, .2)); c.fill()
        c.move_to(gx - 110, ground); c.line_to(gx - 110, ground - 260); c.arc(gx, ground - 260, 110, math.pi, 0); c.line_to(gx + 110, ground); c.close_path(); rgb(c, (.06, .04, .06)); c.fill()
        for k in range(8): line(c, [(gx - 260, ground - 60 - k * 58), (gx + 260, ground - 60 - k * 58)], 2, (0, 0, 0), .25)
    # stone road, raised curbs, stepping stones
    base = {"day": (.5, .48, .46), "dawn": (.4, .34, .36), "dusk": (.25, .18, .22), "night": (.15, .13, .18), "red": (.22, .08, .08)}[tod]
    c.rectangle(0, ground, W, H - ground); rgb(c, base); c.fill(); c.rectangle(0, ground, W, 28); rgb(c, mixc(base, WHITE, .2)); c.fill()
    for i in range(40):
        x = ((i * 113 - camx) % (W + 200)) - 100; y = ground + 50 + (i % 5) * 46
        line(c, [(x, y), (x + 60, y + 6), (x + 90, y - 10)], 3, (0, 0, 0), .3)
    if not outside:
        for k in range(3):
            sx = ((900 + k * 110 - camx) % 2400) - 200; rrect(c, sx, ground + 110, 80, 50, 18, mixc(base, WHITE, .25))
    if ash > 0:  # pumice drifts
        top = ground + 60 - ash * 260; c.move_to(0, H); c.line_to(0, top)
        for i in range(25): c.line_to(i * 80, top + 14 * math.sin(i * 1.9 + camx * .01))
        c.line_to(W, H); c.close_path(); rgb(c, ASHC if tod == "day" else (.3, .29, .3)); c.fill()

def pompeii_bg(c, S, t, camx, tod, p):
    sky(c, tod, 820)
    pl = S.get("plume", 0); pl = lerp(pl[0], pl[1], ease(p)) if isinstance(pl, tuple) else pl
    if S.get("dark"): pass
    vesuvius(c, S.get("mx", 1300) - camx * .08, 820, pl, t, tod)
    a_ = S.get("ash", 0); a_ = lerp(a_[0], a_[1], ease(p)) if isinstance(a_, tuple) else a_
    roman_street(c, t, camx, tod, ruin=S.get("ruin", False), ash=a_, forum=S.get("forum", False), outside=S.get("outside", False), gate=S.get("gate"))

def bakery(c, t, tod="day", fire_on=True, loaves=8, ash=0.0):
    vgrad(c, 0, H, [(0, (.42, .3, .22)), (1, (.26, .18, .14))] if tod == "day" else [(0, (.16, .11, .1)), (1, (.08, .06, .06))])
    for r in range(9):
        for k in range(14): rrect(c, k * 140 + (70 if r % 2 else 0) - 40, r * 70, 132, 62, 4, (.5, .26, .18) if tod == "day" else (.2, .11, .09), .5)
    c.rectangle(0, 820, W, H); rgb(c, (.32, .26, .22) if tod == "day" else (.12, .1, .1)); c.fill()
    ox = 1350; rrect(c, ox - 260, 340, 520, 480, 30, (.62, .52, .44) if tod == "day" else (.25, .2, .18))  # oven
    c.move_to(ox - 120, 700); c.arc(ox, 700, 120, math.pi, 0); c.close_path(); rgb(c, (.05, .03, .03)); c.fill()
    if fire_on: fire(c, ox, 700, .8, t); glow(c, ox, 650, 260, ORANGE, .45)
    for mx in (320, 640):  # hourglass lava-stone mills
        c.move_to(mx - 110, 820); c.line_to(mx - 40, 640); c.line_to(mx - 110, 460); c.line_to(mx + 110, 460); c.line_to(mx + 40, 640); c.line_to(mx + 110, 820); c.close_path(); rgb(c, (.2, .19, .2)); c.fill()
        line(c, [(mx - 40, 560), (mx - 170, 560)], 14, (.35, .25, .15))
    for i in range(loaves):  # round loaves cut in eight on a shelf
        lx = 860 + (i % 9) * 66 - 380 * (i // 9 % 2) * 0; ly = 250 - (i // 9) * 60
        circle(c, lx, ly, 26, (.72, .48, .24));
        for k in range(4): a_ = k * math.pi / 4; line(c, [(lx - math.cos(a_) * 22, ly - math.sin(a_) * 22), (lx + math.cos(a_) * 22, ly + math.sin(a_) * 22)], 2, (.45, .28, .12))
    if loaves: line(c, [(820, 282), (1460, 282)], 10, (.35, .24, .16))
    if ash > 0: c.rectangle(0, 820 - ash * 200, W, H); rgb(c, (.32, .3, .3)); c.fill()

def dog(c, x, y, s=1, f=1, t=0, a=1.0):  # small black stick dog
    c.save(); c.translate(x, y); c.scale(s * f, s)
    rrect(c, -60, -90, 120, 40, 20, INK, a); circle(c, 72, -110, 26, INK, a); line(c, [(84, -132), (96, -150)], 10, INK, a)
    for k, lx in enumerate((-46, -20, 30, 52)): line(c, [(lx, -60), (lx + 10 * math.sin(t * 8 + k * 1.6), 0)], 10, INK, a)
    line(c, [(-58, -84), (-96, -120 + 10 * math.sin(t * 10))], 8, INK, a); circle(c, 80, -114, 4, WHITE, a)
    c.restore()

def mosaic(c, x, y, w, glow_a=0.0):  # dog-and-chain floor mosaic, words CAVE CANEM
    rrect(c, x - w / 2, y - w * .32, w, w * .64, 6, (.9, .88, .8))
    for i in range(int(w // 18)): line(c, [(x - w / 2 + i * 18, y - w * .32), (x - w / 2 + i * 18, y + w * .32)], 1, (0, 0, 0), .15)
    dog(c, x - w * .08, y + w * .12, w / 520, 1)
    text(c, "CAVE CANEM", x, y + w * .27, w * .09, INK, 0)
    if glow_a > 0: glow(c, x, y, w * .8, GOLD, glow_a)

def draw_bg(c, S, u, D, t):
    p = u / D; bg = S.get("bg", "side"); tod = S.get("tod", "night")
    cx = S.get("camx", (0, 0)); camx = lerp(cx[0], cx[1], p) if isinstance(cx, tuple) else cx
    if bg == "side": side_scene(c, camx, t, tod, cars=S.get("cars", True), lights=S.get("lights", True), redlight=S.get("redlight", False))
    elif bg == "tunnel": tunnel_bg(c, t, camx=camx, lamp=S.get("lamp", True), red=S.get("red", False))
    elif bg == "store": store_bg(c, t)
    elif bg == "roof": roof_bg(c, t, tod)
    elif bg == "alley": alley_bg(c, t, S.get("sun", 760))
    elif bg == "hall": hall_bg(c, t)
    elif bg == "stairs": stairs_bg(c, t, S.get("up", True))
    elif bg == "tower": tower_ext(c, t)
    elif bg == "dawnsky":
        kk = S.get("kk", (1, 1)); dawn_sky(c, lerp(kk[0], kk[1], p)); skyline(c, 0, 920, "dawn")
    elif bg == "bus": bus_bg(c, t)
    elif bg == "black": c.set_source_rgb(0, 0, 0); c.paint()
    elif bg == "car": car_interior(c, t)
    elif bg == "water":
        sky(c, tod, 640); skyline(c, camx, 640, tod)
        vgrad(c, 640, H, [(0, (.15, .2, .35)), (1, (.05, .07, .15))])
        for i in range(20): line(c, [(((i * 137 - camx * .5) % (W + 200)) - 100, 680 + (i % 6) * 70), (((i * 137 - camx * .5) % (W + 200)) - 20, 680 + (i % 6) * 70)], 4, (.5, .6, .8), .4)
    elif bg == "snow":  # buried city: S['drift'] snow surface height
        side_scene(c, camx, t, tod, cars=False, lights=S.get("lights", False))
        dr = S.get("drift", 760)
        c.move_to(0, dr)
        for i in range(13): c.line_to(i * 160, dr + math.sin(i * 1.7 + camx * .002) * 18)
        c.line_to(W, H); c.line_to(0, H); c.close_path()
        gg = cairo.LinearGradient(0, dr, 0, H)
        if tod == "night": gg.add_color_stop_rgb(0, .55, .58, .75); gg.add_color_stop_rgb(1, .25, .27, .4)
        else: gg.add_color_stop_rgb(0, .93, .95, 1); gg.add_color_stop_rgb(1, .7, .75, .85)
        c.set_source(gg); c.fill()
    elif bg == "park":  # abandoned theme park; S['lit'] 0..1 (or (p0,p1)) rides lit up
        lit = S.get("lit", 0); lit = ease(seg(p, lit[0], lit[1])) if isinstance(lit, tuple) else lit
        sky(c, tod, 820)
        ox = -camx * .25
        # distant coaster
        c.move_to(ox + 1100, 820)
        for i in range(40):
            xx = ox + 1100 + i * 30; yy = 820 - 260 - math.sin(i * .35) * 180 - (i < 8) * (8 - i) * 30
            c.line_to(xx, yy)
        c.set_line_width(6); c.set_source_rgb(.09, .07, .12); c.stroke()
        for i in range(0, 40, 3):
            xx = ox + 1100 + i * 30; yy = 820 - 260 - math.sin(i * .35) * 180 - (i < 8) * (8 - i) * 30
            line(c, [(xx, yy), (xx, 820)], 3, (.09, .07, .12))
        # ferris wheel
        wx, wy, R = ox + 520, 470, 280
        line(c, [(wx - 150, 820), (wx, wy), (wx + 150, 820)], 10, (.09, .07, .12))
        c.arc(wx, wy, R, 0, 2 * pi); c.set_line_width(8); c.set_source_rgb(.09, .07, .12); c.stroke()
        rot = t * .15 * lit
        for k in range(12):
            a_ = rot + k * pi / 6; px, py = wx + math.cos(a_) * R, wy + math.sin(a_) * R
            line(c, [(wx, wy), (px, py)], 3, (.09, .07, .12))
            rrect(c, px - 22, py, 44, 34, 6, (.1, .08, .13))
            if lit > 0: glow(c, px, py, 30, (1, .75 - .4 * (k % 2), .3 + .5 * (k % 3 == 0)), .8 * lit)
        # fence + string lights
        for i in range(25): line(c, [(i * 80, 820), (i * 80, 760)], 4, (.12, .1, .14))
        line(c, [(0, 770), (W, 770)], 3, (.12, .1, .14))
        for i in range(30):
            xx = (i * 70 + ox * 2) % (W + 70); yy = 150 + math.sin(i * .9) * 40
            circle(c, xx, yy, 6, (.2, .18, .2)) if lit <= 0 else glow(c, xx, yy, 26, (1, .85 - .35 * (i % 3 == 1), .4 + .4 * (i % 3 == 2)), .85 * lit)
        c.rectangle(0, 820, W, H - 820); rgb(c, (.13, .11, .14)); c.fill()
        for i in range(10): line(c, [(i * 230 + ox % 230, 900 + (i % 3) * 50), (i * 230 + 120 + ox % 230, 905 + (i % 3) * 50)], 3, (.2, .18, .2))
    elif bg == "desert":  # dunes; S['road'] draws a highway; heat shimmer by day
        hz = 640; sky(c, tod, hz + 140)
        if tod in ("day", "dusk", "dawn"): glow(c, 1500, 220, 260, (1, .9, .6), .5 if tod == "day" else .3)
        for layer in range(3):
            par = (.15, .35, .7)[layer]; base = hz + layer * 90
            col = {"night": ((.16, .12, .22), (.13, .1, .18), (.1, .08, .14)), "day": ((.85, .7, .5), (.8, .62, .42), (.74, .55, .36))}.get(tod, ((.6, .38, .32), (.52, .32, .28), (.44, .27, .24)))[layer]
            c.move_to(0, H)
            for i in range(0, W + 41, 40): c.line_to(i, base + math.sin((i + camx * par) * .004 + layer * 2) * (40 - layer * 8) + math.sin((i + camx * par) * .011) * 12)
            c.line_to(W, H); c.close_path(); rgb(c, col); c.fill()
        if S.get("road"):
            c.rectangle(0, 860, W, 90); rgb(c, (.2, .19, .2) if tod != "night" else (.08, .07, .1)); c.fill()
            for i in range(10): line(c, [(((i * 260 - camx) % (W + 260)) - 130, 905), (((i * 260 - camx) % (W + 260)) - 10, 905)], 5, (.95, .8, .3), .8)
        if tod == "day" and S.get("heat", True):
            for i in range(6): line(c, [(0, 700 + i * 30 + math.sin(t * 3 + i) * 4), (W, 700 + i * 30 + math.sin(t * 3 + i + 1) * 4)], 2, (1, 1, 1), .05)
    elif bg == "giant":  # the world seen by a 1-inch person: S['level'] = "floor" or "desk"
        lv = S.get("level", "floor"); ox = -camx * .5
        vgrad(c, 0, H, [(0, (.16, .15, .2)), (1, (.08, .07, .1))])
        if lv == "floor":
            for k in range(3): c.rectangle(ox + 200 + k * 700, 0, 120, 860); rgb(c, (.07, .06, .08)); c.fill()
            c.rectangle(0, 0, W, 90); rgb(c, (.22, .17, .13)); c.fill()
            c.rectangle(0, 860, W, H - 860); rgb(c, (.32, .32, .36)); c.fill()
            for i in range(-4, 9): line(c, [(960 + i * 160, 860), (960 + i * 520 + ox, H)], 4, (.2, .2, .24))
            line(c, [(0, 960), (W, 960)], 4, (.2, .2, .24))
        else:
            for k in range(4): c.rectangle(ox + 150 + k * 520, 120, 360, 640); rgb(c, (.9, .9, .86) if k % 2 else (.82, .84, .8)); c.fill()
            rrect(c, ox + 1300, 200, 520, 420, 14, (.06, .06, .08)); glow(c, ox + 1560, 410, 300, (.3, .5, 1), .25)
            c.rectangle(0, 760, W, H - 760); rgb(c, (.42, .28, .17)); c.fill()
            for i in range(9): line(c, [(0, 790 + i * 34), (W, 785 + i * 34 + math.sin(i) * 6)], 2, (.33, .21, .12), .7)
            rrect(c, ox - 200, 690, 900, 70, 35, (.95, .75, .15)); c.move_to(ox + 700, 690); c.line_to(ox + 820, 725); c.line_to(ox + 700, 760); c.close_path(); rgb(c, (.9, .75, .55)); c.fill()
            if S.get("panel"): rrect(c, 1450, 520, 420, 240, 16, (.15, .15, .17)); rrect(c, 1500, 560, 120, 160, 10, (.2, .35, .9)); rrect(c, 1680, 560, 120, 160, 10, (.85, .15, .1)); glow(c, 1660, 640, 260, (.3, 1, .5), .25)
    elif bg == "moon":  # lunar surface; S['earth'] lights: 1 lit, 0 dark, or (p0, p1) relight
        c.set_source_rgb(.01, .01, .02); c.paint()
        for i in range(160): circle(c, (hsh(i, 21) * W * 1.3 - camx * .05) % W, hsh(i, 22) * 700, .8 + 1.6 * hsh(i, 23), WHITE, .3 + .6 * hsh(i, 24))
        el = S.get("earth", 1); el = ease(seg(p, el[0], el[1])) if isinstance(el, tuple) else el
        if S.get("earthoff"): el = 1 - ease(seg(p, *S["earthoff"]))
        ex, ey, er = S.get("ex", 1450) - camx * .03, S.get("ey", 260), S.get("er", 150)
        glow(c, ex, ey, er * 1.6, (.3, .5, 1), .35); circle(c, ex, ey, er, (.12, .3, .65))
        for k in range(5): circle(c, ex + (hsh(k, 31) - .5) * er * 1.2, ey + (hsh(k, 32) - .5) * er * 1.2, er * (.18 + .15 * hsh(k, 33)), (.15, .45, .25), .9)
        c.save(); c.arc(ex, ey, er, 0, 2 * pi); c.clip(); c.rectangle(ex - er * .1, ey - er, er * 1.2, er * 2); c.set_source_rgba(0, 0, .02, .7); c.fill()
        for k in range(26):
            lx = ex + er * (.05 + .8 * hsh(k, 41)); ly = ey + (hsh(k, 42) - .5) * er * 1.7
            circle(c, lx, ly, 2.5, (1, .85, .4), .9 * el)
        c.restore()
        c.move_to(0, 760)
        for i in range(0, W + 41, 40): c.line_to(i, 760 + math.sin((i + camx * .6) * .006) * 25)
        c.line_to(W, H); c.line_to(0, H); c.close_path(); rgb(c, (.42, .42, .45)); c.fill()
        for k in range(9):
            cx_ = ((hsh(k, 51) * 2400 - camx * .6) % 2400) - 200; cy_ = 830 + hsh(k, 52) * 200; rr = 40 + 80 * hsh(k, 53)
            c.save(); c.translate(cx_, cy_); c.scale(1, .3); circle(c, 0, 0, rr, (.3, .3, .33)); circle(c, 0, -rr * .2, rr * .8, (.36, .36, .4)); c.restore()
    elif bg == "ocean":  # open sea, no city; S['hz'] horizon
        hz = S.get("hz", 600); sky(c, tod, hz)
        vgrad(c, hz, H, [(0, (.2, .26, .4) if tod != "night" else (.1, .1, .2)), (1, (.03, .05, .12))])
        for i in range(28):
            yy = hz + 15 + (i % 7) ** 1.6 * 22; xx = ((i * 211 - camx * (.2 + (i % 7) * .1) + math.sin(t + i) * 20) % (W + 300)) - 150
            line(c, [(xx, yy), (xx + 40 + (i % 7) * 18, yy)], 2 + (i % 7) * .7, (.55, .65, .85), .35)
    elif bg == "sky":
        vgrad(c, 0, H, [(0, (.35, .45, .7)), (1, (.75, .78, .85))] if tod != "night" else [(0, (.05, .04, .12)), (1, (.2, .14, .3))])
        for i in range(9):
            cx_ = ((hsh(i, 9) * 2600 - camx * .3 - t * 15) % 2600) - 300; cy_ = 120 + hsh(i, 8) * 700
            for k in range(4): circle(c, cx_ + k * 70, cy_ + math.sin(k) * 15, 70 + 20 * hsh(i, k), (.95, .95, 1) if tod != "night" else (.25, .2, .35), .8)
        if S.get("city", True): skyline(c, camx, 1150, tod)
    elif bg == "hill":
        side_scene(c, camx, t, tod, cars=False, lights=False)
        c.move_to(0, 900); c.curve_to(500, 700, 1100, 420, 1500, 430); c.line_to(W, 430); c.line_to(W, H); c.line_to(0, H); c.close_path()
        rgb(c, (.2, .22, .2) if tod == "day" else (.1, .09, .12)); c.fill()
        rrect(c, 1450, 260, 400, 180, 8, (.3, .3, .34)); c.arc(1650, 260, 200, pi, 2 * pi); rgb(c, (.4, .4, .45)); c.fill()
        if S.get("domered", True): glow(c, 1650, 200, 260, RED, .35 + .25 * math.sin(t * 3))
    elif bg == "lab":
        vgrad(c, 0, H, [(0, (.05, .04, .07)), (1, (.1, .07, .1))]); c.rectangle(0, 860, W, H); rgb(c, (.08, .07, .09)); c.fill()
        dead = S.get("dead", 2); live = p < dead
        cx_, cy_ = S.get("mx", 960), S.get("my", 520)
        if live: glow(c, cx_, cy_, 520, RED, .45 + .2 * math.sin(t * 3))
        for r_, w_ in ((300, 40), (220, 26)):
            c.save(); c.translate(cx_, cy_); c.rotate(t * (1.2 if live else 0) * (1 if r_ > 250 else -1.6)); c.scale(1, .35)
            c.set_line_width(w_); rgb(c, (.35, .33, .38)); c.arc(0, 0, r_, 0, 2 * pi); c.stroke()
            for k in range(8): a = k / 8 * 2 * pi; circle(c, math.cos(a) * r_, math.sin(a) * r_, w_ * .5, (.5, .48, .52))
            c.restore()
        circle(c, cx_, cy_, 70, (1, .2, .12) if live else (.25, .2, .22))
        if live: glow(c, cx_, cy_, 140, RED, .9)
        line(c, [(cx_, cy_ + 120), (cx_, 860)], 60, (.2, .19, .22)); line(c, [(0, 140), (W, 140)], 30, (.18, .17, .2))
    elif bg == "seabed":
        sky(c, tod, 600); 
        if tod == "night": pass
        # far cliff town on left
        c.move_to(-50, 600); c.line_to(-50, 300); c.line_to(250 - camx * .2, 330); c.line_to(420 - camx * .2, 600); c.close_path(); rgb(c, (.1, .08, .14)); c.fill()
        base = {"night": (.2, .16, .22), "day": (.62, .52, .4), "dawn": (.45, .33, .36), "dusk": (.4, .26, .25)}.get(tod, (.4, .3, .3))
        vgrad(c, 600, H, [(0, mixc(base, (0, 0, 0), .2)), (1, mixc(base, (0, 0, 0), .55))])
        for i in range(26):
            yy = 620 + (i * 37) % 440; xx = ((i * 211 - camx) % 2400) - 200
            line(c, [(xx, yy), (xx + 60, yy - 6), (xx + 120, yy)], 3, (0, 0, 0), .25)
        for i in range(7):
            xx = ((i * 520 + 300 - camx * .8) % 3600) - 400; yy = 700 + (i % 3) * 90
            c.save(); c.translate(xx, yy); c.scale(1, .25); circle(c, 0, 0, 90 + i * 10, (.35, .45, .6) if tod != "night" else (.15, .18, .3), .7); c.restore()
        for i in range(4):  # fish skeletons
            xx = ((i * 700 + 500 - camx) % 2800) - 200; yy = 860 + (i % 2) * 120
            line(c, [(xx, yy), (xx + 90, yy)], 4, (.9, .88, .8), .7)
            for k in range(5): line(c, [(xx + 15 + k * 15, yy - 15), (xx + 15 + k * 15, yy + 15)], 3, (.9, .88, .8), .7)
    elif bg == "train":
        tod_ = tod; skyc = SKY.get(tod_, SKY["day"])
        vgrad(c, 0, H, [(0, (.16, .14, .2)), (1, (.1, .09, .13))])
        for k in range(4):  # windows with scrolling landscape
            wx = 120 + k * 450; c.save(); c.rectangle(wx, 200, 330, 260); c.clip()
            vgrad(c, 200, 460, skyc, wx, wx + 330)
            off = (t * 900 + k * 330) % 3000
            c.rectangle(wx, 400, 330, 60); rgb(c, (.25, .35, .2) if tod_ == "day" else (.08, .1, .08)); c.fill()
            for j in range(6):
                bx = wx + ((j * 520 - off) % 3000) - 200
                if j == 0 and S.get("barn"): rrect(c, bx, 330, 90, 80, 4, (.6, .1, .08)); c.move_to(bx - 10, 330); c.line_to(bx + 45, 290); c.line_to(bx + 100, 330); rgb(c, (.45, .07, .05)); c.fill()
                else: circle(c, bx, 395, 30, (.12, .25, .12) if tod_ == "day" else (.05, .07, .05))
            c.restore(); c.set_line_width(14); rgb(c, (.3, .28, .32)); c.rectangle(wx, 200, 330, 260); c.stroke()
        c.rectangle(0, 820, W, H); rgb(c, (.2, .18, .2)); c.fill()
        for k in range(8): rrect(c, 60 + k * 240, 600, 150, 220, 14, (.35, .12, .14))
        for k in range(5): line(c, [(240 + k * 380, 120), (240 + k * 380, 820)], 10, (.55, .55, .6))
        c.rectangle(0, 100, W, 30); rgb(c, (.25, .23, .28)); c.fill()
        lamp = S.get("lamp", (1, .95, .8)); glow(c, W / 2, 110, 900, lamp, .15)
    elif bg == "trainext":
        sky(c, tod, 760); skyline(c, camx, 760, tod, par=(.05, .1))
        c.rectangle(0, 760, W, H); rgb(c, (.2, .28, .15) if tod == "day" else (.08, .1, .08)); c.fill()
        line(c, [(0, 870), (W, 870)], 8, (.3, .28, .3))
        for k in range(20): line(c, [(((k * 110 - camx * 3) % (W + 110)) - 55, 860), (((k * 110 - camx * 3) % (W + 110)) - 55, 880)], 10, (.25, .18, .12))
        if S.get("barn"): bx = ((900 - camx * .6) % 2600) - 300; rrect(c, bx, 640, 180, 130, 6, (.6, .1, .08)); c.move_to(bx - 20, 640); c.line_to(bx + 90, 570); c.line_to(bx + 200, 640); rgb(c, (.45, .07, .05)); c.fill()
        tx = S.get("tx", 200)
        for k in range(5):
            x = tx + k * 380; rrect(c, x, 690, 360, 170, 16, (.25, .25, .32)); 
            for j in range(4): rrect(c, x + 20 + j * 85, 720, 60, 50, 6, (1, .9, .6) if tod == "night" else (.6, .75, .9))
            circle(c, x + 70, 865, 18, INK); circle(c, x + 290, 865, 18, INK)
    elif bg == "ruins":
        sky(c, tod, 820); skyline(c, camx, 820, tod)
        for i in range(40):  # vines
            x = ((i * 97 - camx * .35) % (W + 200)) - 100; y0 = 300 + hsh(i) * 300
            line(c, [(x, y0), (x + 8 * math.sin(i), y0 + 120), (x - 5, y0 + 260), (x + 6, 820)], 5, (.15, .4, .18) if tod != "night" else (.07, .16, .09), .8)
        c.rectangle(0, 820, W, H); rgb(c, (.2, .35, .15) if tod != "night" else (.07, .12, .07)); c.fill()
        for i in range(30): line(c, [(((i * 67 - camx) % (W + 100)) - 50, 830), (((i * 67 - camx) % (W + 100)) - 45, 800)], 4, (.3, .5, .2), .8)
        for i in range(5):
            x = ((i * 470 + 200 - camx * 1.2) % (W + 600)) - 300
            line(c, [(x, 830), (x, 560)], 26, (.18, .12, .08)); circle(c, x, 520, 120, (.12, .32, .12) if tod != "night" else (.05, .12, .06)); circle(c, x - 60, 560, 80, (.15, .38, .15) if tod != "night" else (.06, .14, .07))
    elif bg == "pods":
        vgrad(c, 0, H, [(0, (.08, .12, .14)), (1, (.04, .06, .08))]); c.rectangle(0, 820, W, H); rgb(c, (.1, .13, .15)); c.fill()
        for k in range(6):
            x = 140 + k * 300; rrect(c, x, 380, 160, 440, 70, (.2, .3, .35)); rrect(c, x + 25, 420, 110, 300, 50, (.4, .75, .85) if k != S.get("open", -1) else (.05, .08, .1), .6)
            circle(c, x + 80, 760, 10, (1, .2, .1) if S.get("alarm") and math.sin(t * 6) > 0 else (.2, 1, .5))
        for i in range(25): line(c, [(hsh(i) * W, 0), (hsh(i) * W + 30, 380)], 3, (.15, .35, .15), .7)
        if S.get("alarm"): c.set_source_rgba(1, .1, .05, .15 * (math.sin(t * 6) > 0)); c.paint()
    elif bg == "town":  # small town street; S['gone'] erased house indices, S['edge'] x of the blank wall (or (x0,x1))
        e = S.get("edge"); e = lerp(e[0], e[1], ease(p)) if isinstance(e, tuple) else e
        town_bg(c, t, camx, tod, gone=S.get("gone", ()), edge=e, lit=S.get("lit", True))
    elif bg == "postoffice": post_office(c, t, tod)
    elif bg == "pompeii": pompeii_bg(c, S, t, camx, tod, p)  # S: plume, ash (num or tuple), ruin, forum, outside, gate x, mx mountain x
    elif bg == "bakery":
        a_ = S.get("ash", 0); a_ = lerp(a_[0], a_[1], ease(p)) if isinstance(a_, tuple) else a_
        bakery(c, t, tod, S.get("fire", True), S.get("loaves", 9), a_)
    elif bg == "interior":
        vgrad(c, 0, H, [(0, (.18, .15, .2)), (1, (.1, .08, .12))]); c.rectangle(0, 820, W, H); rgb(c, (.12, .1, .12)); c.fill()
        for k in range(3): rrect(c, 200 + k * 600, 200, 360, 300, 10, (.3, .35, .5) if tod != "night" else (.08, .08, .16))

def elevator(c, u, D, t, S):
    p = u / D; V = S.get("view")
    if V:
        c.save(); gscene(c, u, D, t, dict(V, vig=0)); c.restore()
    else:
        c.set_source_rgb(.02, .02, .03); c.paint()
    op = S.get("open", (0, 0, 1, 1))  # p_open_start, p_open_end, p_close_start, p_close_end
    k = op if isinstance(op, (int, float)) else ease(seg(p, op[0], op[1])) * (1 - ease(seg(p, op[2], op[3])))
    gap = 900 * k; cx = W / 2
    metal = (.42, .43, .47)
    c.rectangle(0, 0, cx - gap / 2, H); c.rectangle(cx + gap / 2, 0, W, H); rgb(c, (.2, .2, .23)); c.fill()
    for sx in (-1, 1):
        x0 = cx + sx * gap / 2; x1 = x0 + sx * 450
        c.rectangle(min(x0, x1), 120, 450, 760); rgb(c, metal); c.fill()
        line(c, [(x0, 120), (x0, 880)], 8, (.25, .25, .28))
    c.rectangle(0, 0, W, 120); rgb(c, (.15, .15, .18)); c.fill(); c.rectangle(0, 880, W, H); rgb(c, (.12, .12, .14)); c.fill()
    rrect(c, cx - 120, 20, 240, 80, 8, (.05, .05, .05)); text(c, str(S.get("floor", "")), cx, 88, 64, RED, 2)
    rrect(c, 1720, 380, 90, 260, 10, (.3, .3, .33))
    for i in range(6): circle(c, 1765, 420 + i * 38, 12, (1, .85, .4) if i == S.get("btn", -1) else (.6, .6, .62))
    glow(c, cx, 0, 700, (1, .95, .8), .12)

def gscene(c, u, D, t, S):
    p = u / D
    if S.get("bg") == "elevator":
        c.save(); z = S.get("zoom")
        if z: zoom_at(c, lerp(z[0], z[1], ease(p)), *(z[2:] if len(z) > 2 else (W / 2, H / 2)))
        for f in S.get("fx", []):
            if f[0] == "shake": shake(c, f[2] * hit(p, f[1], .12), t)
        elevator(c, u, D, t, S)
        for A_ in S.get("actors", []): draw_actor(c, A_, u, D, t)
        c.restore()
        for f in S.get("fx", []):
            if f[0] == "flash": (red_flash if f[2] == "red" else white_flash)(c, .6 * hit(p, f[1], .06))
            if f[0] == "fade": fade(c, seg(p, f[1], f[2]))
            if f[0] == "glow": glow(c, f[1], f[2], f[3], f[4], f[5])
        vignette(c, .75); return
    c.save()
    z = S.get("zoom")
    if z: zoom_at(c, lerp(z[0], z[1], ease(p)), *(z[2:] if len(z) > 2 else (W / 2, H / 2)))
    for f in S.get("fx", []):
        if f[0] == "shake": shake(c, f[2] * hit(p, f[1], .12), t)
    bg = S.get("bg", "side")
    if bg == "top":
        zz = S.get("tz", (.9, 1.0)); topdown_city(c, t, ox=S.get("ox", 0), oy=S.get("oy", 0), zoom=lerp(zz[0], zz[1], ease(p)), fires=S.get("fires", True),
                                                 casings=S.get("casings", False), spotlight=S.get("spot", True), tod=S.get("tod", "night") if S.get("tod") in ("night", "dawn") else "night")
        R = S.get("ring")
        if R:
            n = R.get("n", 24); rad = lerp(R["r0"], R["r1"], ease(p))
            for i in range(n):
                a = i / n * 2 * pi
                topchar(c, math.cos(a) * rad * 1.25, math.sin(a) * rad, 26, a + pi, R.get("k", "hollow"), ph=t * 8 + i, moving=True)
        for T in S.get("top", []):
            w = T.get("w", (0, 1))
            if not (w[0] <= p <= w[1]): continue
            k = ease(seg(p, *w)); xx = T["x"]; yy = T.get("y", 0)
            x = lerp(*xx, k) if isinstance(xx, tuple) else xx; y = lerp(*yy, k) if isinstance(yy, tuple) else yy
            if T.get("glow"): glow(c, x, y, 150, GOLD, .45)
            topchar(c, x, y, T.get("r", 28), T.get("ang", 0), T.get("k", "zero"), ph=t * 9, moving=T.get("a") == "move", aim=T.get("a") == "aim")
        for f in S.get("fx", []):
            if f[0] == "boom": explosion(c, f[1], f[2], (p - f[3]) * 3)
        c.restore()
    else:
        draw_bg(c, S, u, D, t)
        for pr in S.get("props", []):
            if False: pass
            elif pr[0] == "mailtruck":  # x or (x0,x1), y, scale
                x = lerp(pr[1][0], pr[1][1], ease(p)) if isinstance(pr[1], tuple) else pr[1]; mailtruck(c, x, pr[2], pr[3], S.get("tod", "night"))
            elif pr[0] == "map":  # x, y, w, h, gone (num or (p0,p1,g0,g1)), drawn
                g_ = pr[5] if len(pr) > 5 else 0
                if isinstance(g_, tuple): g_ = lerp(g_[2], g_[3], ease(seg(p, g_[0], g_[1])))
                wall_map(c, pr[1], pr[2], pr[3], pr[4], g_, len(pr) > 6 and pr[6], t)
            elif pr[0] == "blank":  # x0, y0, x1, y1, alpha (num or (p0, p1) fade-in)
                a_ = pr[5] if len(pr) > 5 else 1
                if isinstance(a_, tuple): a_ = ease(seg(p, a_[0], a_[1]))
                blank(c, pr[1], pr[2], pr[3], pr[4], a_)
            elif pr[0] == "sign": town_sign(c, pr[1], pr[2] if len(pr) > 2 else 820, pr[3] if len(pr) > 3 else "MILLBROOK")
            elif pr[0] == "mailbox":
                line(c, [(pr[1], 820), (pr[1], 700)], 12, (.2, .2, .22)); rrect(c, pr[1] - 45, 610, 90, 100, 30, (.15, .3, .7)); line(c, [(pr[1] + 45, 640), (pr[1] + 45, 600), (pr[1] + 75, 600)], 6, RED)
            elif pr[0] == "dog":  # x (or (x0,x1)), y, scale, face
                x = lerp(pr[1][0], pr[1][1], ease(p)) if isinstance(pr[1], tuple) else pr[1]; dog(c, x, pr[2], pr[3], pr[4] if len(pr) > 4 else 1, t)
            elif pr[0] == "mosaic":  # x, y, w [, glow (num or (p0,p1))]
                g_ = pr[4] if len(pr) > 4 else 0
                if isinstance(g_, tuple): g_ = ease(seg(p, g_[0], g_[1]))
                mosaic(c, pr[1], pr[2], pr[3], g_)
            elif pr[0] == "loaf":  # x, y, scale (carbonized if 4th is True)
                col = (.12, .1, .09) if len(pr) > 4 and pr[4] else (.72, .48, .24); circle(c, pr[1], pr[2], 26 * pr[3], col)
                for k in range(4): a_ = k * math.pi / 4; line(c, [(pr[1] - math.cos(a_) * 22 * pr[3], pr[2] - math.sin(a_) * 22 * pr[3]), (pr[1] + math.cos(a_) * 22 * pr[3], pr[2] + math.sin(a_) * 22 * pr[3])], 2 * pr[3], (.3, .2, .1))
            elif pr[0] == "case":  # museum glass case x, y, w, h
                rrect(c, pr[1], pr[2], pr[3], pr[4], 6, (.6, .8, .9), .18); line(c, [(pr[1], pr[2]), (pr[1] + pr[3], pr[2]), (pr[1] + pr[3], pr[2] + pr[4]), (pr[1], pr[2] + pr[4]), (pr[1], pr[2])], 4, (.7, .85, .95), .6)
            elif pr[0] == "scratch":  # wall graffiti: stick figure + small one + a loaf, x, y, scale
                sc = pr[3]; x0, y0 = pr[1], pr[2]; col = (.15, .12, .12)
                for fx_, hh in ((0, 1), (70, .55)):
                    circle(c, x0 + fx_ * sc, y0 - 120 * hh * sc, 14 * hh * sc, col, .0); c.arc(x0 + fx_ * sc, y0 - 120 * hh * sc, 14 * hh * sc, 0, 2 * math.pi); c.set_line_width(3 * sc); rgb(c, col); c.stroke()
                    line(c, [(x0 + fx_ * sc, y0 - 105 * hh * sc), (x0 + fx_ * sc, y0 - 50 * hh * sc)], 3 * sc, col); line(c, [(x0 + fx_ * sc - 20 * hh * sc, y0), (x0 + fx_ * sc, y0 - 50 * hh * sc), (x0 + fx_ * sc + 20 * hh * sc, y0)], 3 * sc, col)
                c.arc(x0 + 140 * sc, y0 - 40 * sc, 22 * sc, 0, 2 * math.pi); c.set_line_width(3 * sc); rgb(c, col); c.stroke()
            elif pr[0] == "letter":  # x, y (or tuples), scale
                x = lerp(pr[1][0], pr[1][1], ease(p)) if isinstance(pr[1], tuple) else pr[1]; y = lerp(pr[2][0], pr[2][1], ease(p)) if isinstance(pr[2], tuple) else pr[2]; sc = pr[3]
                glow(c, x, y, 90 * sc, GOLD, .4); rrect(c, x - 60 * sc, y - 38 * sc, 120 * sc, 76 * sc, 4, (.96, .94, .86)); line(c, [(x - 60 * sc, y - 38 * sc), (x, y + 4 * sc), (x + 60 * sc, y - 38 * sc)], 3 * sc, (.5, .45, .4))
            elif pr[0] == "bus": bus(c, lerp(pr[1], pr[2], p), pr[3] if len(pr) > 3 else 826)
            elif pr[0] == "clock": clock_tower(c, pr[1], pr[2], pr[3], t, hand=(pr[4] if len(pr) > 4 else None), glowc=(pr[5] if len(pr) > 5 else None))
            elif pr[0] == "bench": bench(c, pr[1])
            elif pr[0] == "cup":
                cy = pr[2] if len(pr) < 4 else lerp(pr[2], pr[3], ease(seg(p, .2, .45)))
                rrect(c, pr[1] - 16, cy - 40, 32, 44, 6, (.95, .95, .92)); rrect(c, pr[1] - 16, cy - 30, 32, 12, 2, (.45, .25, .12))
            elif pr[0] == "fire": fire(c, pr[1], pr[2], pr[3], t)
            elif pr[0] == "streetlight": streetlight(c, pr[1], 820, t, flicker=len(pr) > 2)
            elif pr[0] == "car": car(c, lerp(pr[1][0], pr[1][1], ease(p)) if isinstance(pr[1], tuple) else pr[1], 826, col=pr[2])
            elif pr[0] == "radio": radio(c, pr[1], pr[2], pr[3], t)
            elif pr[0] == "watertower": water_tower(c, t, top=pr[1])
            elif pr[0] == "ship":  # wreck silhouette x, y, scale, tilt
                c.save(); c.translate(pr[1], pr[2]); c.rotate(pr[4] if len(pr) > 4 else -.15); sc = pr[3]
                c.move_to(-300 * sc, -120 * sc); c.line_to(300 * sc, -120 * sc); c.line_to(220 * sc, 40 * sc); c.line_to(-240 * sc, 40 * sc); c.close_path(); rgb(c, (.12, .09, .1)); c.fill()
                line(c, [(0, -120 * sc), (0, -420 * sc)], 14 * sc, (.12, .09, .1)); line(c, [(-120 * sc, -330 * sc), (130 * sc, -330 * sc)], 8 * sc, (.12, .09, .1))
                for k in range(3): circle(c, (-150 + k * 140) * sc, -60 * sc, 18 * sc, (.25, .2, .2))
                c.restore()
            elif pr[0] == "planet":
                glow(c, pr[1], pr[2], pr[3] * 2.2, RED, .55); circle(c, pr[1], pr[2], pr[3], (.55, .06, .05))
                for i in range(5): circle(c, pr[1] + (hsh(i) - .5) * pr[3], pr[2] + (hsh(i, 2) - .5) * pr[3], pr[3] * (.1 + .15 * hsh(i, 3)), (.35, .03, .03), .8)
            elif pr[0] == "floatcar":
                k = ease(seg(p, pr[4] if len(pr) > 4 else 0, 1)); c.save(); cx_ = pr[1]; cy_ = lerp(pr[2], pr[3], k)
                c.translate(cx_ + 165, cy_ - 80); c.rotate(math.sin(t * .7 + cx_) * .3 * k); c.translate(-cx_ - 165, -cy_ + 80); car(c, cx_, cy_, col=pr[5] if len(pr) > 5 else (.3, .35, .5)); c.restore()
            elif pr[0] == "rope":
                line(c, [(pr[1], pr[2]), ((pr[1] + pr[3]) / 2, max(pr[2], pr[4]) + 40), (pr[3], pr[4])], 6, (.75, .6, .35))
            elif pr[0] == "debris":
                for i in range(18):
                    x = hsh(i, 7) * W; y = (hsh(i, 8) * H - t * 40 * (1 + hsh(i))) % (H + 100) - 50
                    c.save(); c.translate(x, y); c.rotate(t * (hsh(i, 9) - .5) * 2); rrect(c, -20, -12, 40, 24, 4, mixc((.4, .35, .3), (.6, .5, .4), hsh(i))); c.restore()
            elif pr[0] == "phone":  # x, y, scale [, ringing, screen color]
                sc = pr[3]; ring = len(pr) > 4 and pr[4]; col = pr[5] if len(pr) > 5 else (.55, .8, 1)
                jx = math.sin(t * 60) * 4 * sc if ring and (t * 2) % 1 < .6 else 0
                c.save(); c.translate(pr[1] + jx, pr[2])
                glow(c, 0, 0, 120 * sc, col, .45 if ring else .25)
                rrect(c, -34 * sc, -60 * sc, 68 * sc, 120 * sc, 12 * sc, (.04, .04, .05)); rrect(c, -28 * sc, -52 * sc, 56 * sc, 100 * sc, 6 * sc, col)
                if ring:
                    for k in range(3):
                        ph_ = (t * 1.5 + k / 3) % 1; c.arc(0, 0, (70 + ph_ * 90) * sc, 0, 2 * math.pi); c.set_source_rgba(*col, (1 - ph_) * .6); c.set_line_width(5 * sc); c.stroke()
                c.restore()
            elif pr[0] == "phones":  # n scattered glowing phones on ground, ringing
                for i in range(pr[1]):
                    x = 80 + hsh(i, 11) * (W - 160); y = 850 + hsh(i, 12) * 180; on = (t * 2 + hsh(i, 13)) % 1 < .55
                    glow(c, x, y, 50, (.55, .8, 1), .35 if on else .12); rrect(c, x - 14, y - 8, 28, 16, 3, (.55, .8, 1) if on else (.15, .2, .25))
            elif pr[0] == "island":  # x, y_waterline, scale [, palm]
                x, y0, sc = pr[1], pr[2], pr[3]
                if isinstance(y0, tuple): y0 = lerp(y0[0], y0[1], ease(p))
                c.save(); c.translate(x, y0); c.scale(sc, sc)
                c.move_to(-420, 10); c.curve_to(-300, -70, 300, -80, 420, 10); c.close_path(); rgb(c, (.78, .66, .45)); c.fill()
                for k in range(7): circle(c, -330 + k * 110, 4, 22 + 8 * hsh(k, 4), (.18, .17, .2))
                c.move_to(-420, 10); c.line_to(420, 10); c.set_line_width(6); c.set_source_rgba(.8, .9, 1, .5); c.stroke()
                if len(pr) <= 4 or pr[4]:
                    sw = math.sin(t * 1.2) * .05
                    c.move_to(40, -50); c.curve_to(60, -200, 20 + sw * 400, -330, 60 + sw * 600, -420); c.set_line_width(18); rgb(c, (.25, .18, .12)); c.stroke()
                    for k in range(5):
                        a_ = -2.6 + k * .55 + sw; c.move_to(60 + sw * 600, -420)
                        c.curve_to(60 + sw * 600 + math.cos(a_) * 90, -420 + math.sin(a_) * 90 - 40, 60 + sw * 600 + math.cos(a_) * 170, -420 + math.sin(a_) * 170 + 40, 60 + sw * 600 + math.cos(a_) * 200, -420 + math.sin(a_) * 200 + 70)
                        c.set_line_width(14); rgb(c, (.12, .22, .14)); c.stroke()
                c.restore()
            elif pr[0] == "bigeyes":  # x, y, scale, open (number or (p0, p1)) ; giant eyes under the water
                sc = pr[3]; op = pr[4] if len(pr) > 4 else 1
                op = ease(seg(p, op[0], op[1])) if isinstance(op, tuple) else op
                c.save(); c.translate(pr[1], pr[2])
                c.save(); c.scale(1, .35); circle(c, 0, 0, 900 * sc, (.02, .03, .07), .55); c.restore()
                for sx in (-1, 1):
                    glow(c, sx * 360 * sc, 0, 260 * sc * (.3 + op), RED, .7 * op)
                    c.save(); c.translate(sx * 360 * sc, 0); c.scale(1, max(.02, .45 * op)); circle(c, 0, 0, 110 * sc, (1, .15, .1), .95); circle(c, 0, 0, 40 * sc, (.2, 0, 0)); c.restore()
                c.restore()
            elif pr[0] == "burrow":  # x0, x1, y : a moving mound under the snow, red eyes peek at the end
                k = ease(seg(p, pr[4] if len(pr) > 4 else 0, pr[5] if len(pr) > 5 else 1)); x = lerp(pr[1], pr[2], k); y = pr[3]
                c.move_to(pr[1], y); c.line_to(x, y); c.set_line_width(10); c.set_source_rgba(.6, .62, .75, .6); c.stroke()
                c.save(); c.translate(x, y); c.scale(1, .45); circle(c, 0, 0, 70, (.85, .88, .97)); c.restore()
                pk = seg(p, .75, .9) if len(pr) > 6 and pr[6] else 0
                if pk > 0:
                    for sx in (-1, 1): glow(c, x + sx * 22, y - 20, 40, RED, .8 * pk); circle(c, x + sx * 22, y - 20, 9, RED, pk)
            elif pr[0] == "plane":  # x, y, scale [, x1] (moves to x1)
                sc = pr[3]; x = lerp(pr[1], pr[4], ease(p)) if len(pr) > 4 else pr[1]; y = pr[2]
                c.save(); c.translate(x, y); c.scale(sc, sc)
                rrect(c, -300, -45, 600, 90, 45, (.82, .83, .87)); c.move_to(-260, -40); c.line_to(-330, -150); c.line_to(-240, -150); c.line_to(-170, -40); c.close_path(); rgb(c, (.7, .1, .1)); c.fill()
                c.move_to(-40, 10); c.line_to(80, 10); c.line_to(-60, 120); c.line_to(-140, 120); c.close_path(); rgb(c, (.6, .62, .68)); c.fill()
                for k in range(8): circle(c, -180 + k * 50, -10, 11, (.25, .35, .5))
                rrect(c, 200, -30, 40, 70, 6, (.15, .15, .18)); circle(c, 285, -8, 18, (.3, .4, .6))
                c.restore()
            elif pr[0] == "rail":  # polyline coaster track with supports: list of points
                pts = pr[1]; line(c, pts, 10, (.12, .1, .14)); line(c, [(x_, y_ - 12) for x_, y_ in pts], 4, (.35, .3, .35))
                for x_, y_ in pts: line(c, [(x_, y_), (x_, H)], 6, (.1, .08, .12))
            elif pr[0] == "cart":  # coaster cart: x (or (x0,x1)), y (or (y0,y1)), scale [, tilt]
                x = pr[1]; y = pr[2]
                if isinstance(x, tuple): x = lerp(x[0], x[1], ease(p))
                if isinstance(y, tuple): y = lerp(y[0], y[1], ease(p))
                sc = pr[3]; c.save(); c.translate(x, y); c.rotate(pr[4] if len(pr) > 4 else 0); c.scale(sc, sc)
                rrect(c, -170, -70, 340, 90, 20, (.7, .1, .12)); rrect(c, -170, -70, 340, 18, 8, (.9, .75, .2))
                for k in (-110, 110): circle(c, k, 30, 26, (.1, .1, .12))
                c.restore()
            elif pr[0] == "door":  # x, y_bottom, scale, open 0..1 (or (p0, p1))
                sc = pr[3]; op = pr[4] if len(pr) > 4 else 0
                op = ease(seg(p, op[0], op[1])) if isinstance(op, tuple) else op
                dw, dh = 220 * sc, 420 * sc; x0 = pr[1] - dw / 2; y0 = pr[2] - dh
                glow(c, pr[1], y0 + dh / 2, dh * (.6 + op), (1, .9, .6), .2 + .6 * op)
                c.rectangle(x0 - 14 * sc, y0 - 14 * sc, dw + 28 * sc, dh + 14 * sc); rgb(c, (.08, .06, .08)); c.fill()
                c.rectangle(x0, y0, dw, dh); c.set_source_rgb(1, .93, .75); c.fill()
                c.rectangle(x0, y0, dw * (1 - op), dh); rgb(c, (.22, .16, .14)); c.fill()
                circle(c, x0 + dw * (1 - op) - 26 * sc, y0 + dh * .55, 9 * sc, GOLD)
            elif pr[0] == "mirror":  # x, y, w, h [, cracked]
                x, y, w_, h_ = pr[1:5]
                rrect(c, x - 18, y - 18, w_ + 36, h_ + 36, 14, (.3, .22, .15))
                g2 = cairo.LinearGradient(x, y, x + w_, y + h_); g2.add_color_stop_rgb(0, .55, .6, .7); g2.add_color_stop_rgb(1, .25, .28, .36)
                c.set_source(g2); c.rectangle(x, y, w_, h_); c.fill()
                line(c, [(x + w_ * .15, y + 20), (x + w_ * .45, y + h_ * .4)], 6, WHITE, .25)
                if len(pr) > 5 and pr[5]:
                    for k in range(7): a_ = k / 7 * 2 * pi; line(c, [(x + w_ / 2, y + h_ / 2), (x + w_ / 2 + math.cos(a_) * w_ * .6, y + h_ / 2 + math.sin(a_) * h_ * .5)], 3, WHITE, .7)
            elif pr[0] == "shards":
                for i in range(20):
                    c.save(); c.translate(hsh(i, 3) * W, 830 + hsh(i, 4) * 200); c.rotate(hsh(i, 5) * 6)
                    c.move_to(0, 0); c.line_to(30, 8); c.line_to(10, 26); c.close_path(); rgb(c, (.7, .8, .95), .7); c.fill(); c.restore()
            elif pr[0] == "lighthouse":
                x, y0, sc = pr[1], pr[2], pr[3]
                c.move_to(x - 70 * sc, y0); c.line_to(x - 45 * sc, y0 - 600 * sc); c.line_to(x + 45 * sc, y0 - 600 * sc); c.line_to(x + 70 * sc, y0); c.close_path(); rgb(c, (.85, .82, .78)); c.fill()
                for k in range(3): c.rectangle(x - 60 * sc + k * 4 * sc, y0 - (150 + k * 170) * sc, (120 - k * 8) * sc, 50 * sc); rgb(c, (.75, .12, .1)); c.fill()
                rrect(c, x - 55 * sc, y0 - 690 * sc, 110 * sc, 90 * sc, 8, (.15, .13, .16)); glow(c, x, y0 - 645 * sc, 140 * sc, GOLD, .8)
                if len(pr) > 4 and pr[4]: beam(c, x, y0 - 645 * sc, math.sin(t * .8) * 1.2 + pi * (math.sin(t * .8) < 0), 1600, .12, .35)
            elif pr[0] == "wave":  # giant wave wall: p0,p1 height grows; x side
                k = ease(seg(p, pr[1], pr[2])); top = lerp(600, pr[3] if len(pr) > 3 else 80, k) if (pr[3] if len(pr) > 3 else 80) >= 0 else lerp(600, pr[3], k)
                tgt = pr[3] if len(pr) > 3 else 80; bot = H if tgt < 0 else 660
                c.move_to(W + 50, bot); c.line_to(-50, bot); c.line_to(-50, top + 60)
                for i in range(13): c.line_to(i * 160, top + math.sin(t * 3 + i) * 20)
                c.line_to(W + 50, top); c.close_path()
                gg = cairo.LinearGradient(0, top, 0, bot); gg.add_color_stop_rgba(0, .55, .8, .95, .95); gg.add_color_stop_rgba(.15, .15, .35, .55, .97); gg.add_color_stop_rgba(1, .04, .1, .2, 1)
                c.set_source(gg); c.fill()
                for i in range(25): circle(c, i * 80 + math.sin(t * 4 + i) * 10, top + 5, 18, (1, 1, 1), .7)
            elif pr[0] == "floatcar":
                k = ease(seg(p, pr[4], pr[5])); yy = lerp(pr[2], pr[3], k)
                c.save(); c.translate(pr[1] + 165, yy - 80); c.rotate(math.sin(t * .7 + pr[1]) * .3 * k); c.translate(-pr[1] - 165, -(yy - 80)); car(c, pr[1], yy, col=pr[6] if len(pr) > 6 else (.3, .35, .5)); c.restore()
            elif pr[0] == "rope": line(c, [(pr[1], pr[2]), (pr[3], pr[4])], 6, (1, .55, .1))
            elif pr[0] == "pole": line(c, [(pr[1], 820), (pr[1], 520)], 16, (.15, .14, .18))
            elif pr[0] == "bullet":
                k = seg(p, pr[5], pr[6]); bx, by = lerp(pr[1], pr[3], k), lerp(pr[2], pr[4], k)
                if 0 < k < 1: line(c, [(bx - 60, by + 10), (bx, by)], 6, (1, .9, .5)); glow(c, bx, by, 40, YEL, .8)
        for A in S.get("actors", []): draw_actor(c, A, u, D, t)
        for f in S.get("fx", []):
            if f[0] == "boom": explosion(c, f[1], f[2], (p - f[3]) * 3)
            if f[0] == "glow": glow(c, f[1], f[2], f[3], f[4], f[5])
        c.restore()
    for f in S.get("fx", []):
        if f[0] == "flash": (red_flash if f[2] == "red" else white_flash)(c, .6 * hit(p, f[1], .06))
        if f[0] == "reset": reset_wave(c, seg(p, f[1], f[2]))
        if f[0] == "fade": fade(c, seg(p, f[1], f[2]))
        if f[0] == "rain": rain(c, t)
        if f[0] == "snow":
            for i in range(140):
                x = (hsh(i) * W + math.sin(t + i) * 40 + t * 30) % W; y = (hsh(i, 2) * H + t * 120 * (.5 + hsh(i, 3))) % H
                circle(c, x, y, 2 + 3 * hsh(i, 4), WHITE, .7)
        if f[0] == "ash":  # falling pumice; f[1] density 0..1
            for i in range(int(220 * f[1])):
                x = (hsh(i, 91) * W + math.sin(t * .7 + i) * 30) % W; y = (hsh(i, 92) * H + t * 260 * (.6 + hsh(i, 93))) % H
                circle(c, x, y, 2 + 5 * hsh(i, 94), (.7, .68, .66) if hsh(i, 95) > .3 else (.35, .33, .33), .85)
        if f[0] == "whiteout": c.set_source_rgba(1, 1, 1, seg(p, f[1], f[2])); c.paint()
        if f[0] == "tint": c.set_source_rgba(*f[1], f[2]); c.paint()
        if f[0] == "blink":  # eyelids close and open around p = f[1]
            k = max(0., 1 - abs(p - f[1]) / f[2]) if len(f) > 2 else max(0., 1 - abs(p - f[1]) / .04)
            hh = H / 2 * min(1., k * 1.6)
            c.rectangle(0, 0, W, hh); c.rectangle(0, H - hh, W, hh); c.set_source_rgb(0, 0, 0); c.fill()
    vignette(c, S.get("vig", .75))
