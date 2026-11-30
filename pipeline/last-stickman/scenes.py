from engine import *

G = 820  # ground line

def zoom_at(c, z, cx=W / 2, cy=H / 2):
    c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)

def shake(c, amt, t):
    if amt > 0: c.translate((hsh(int(t * 60), 1) - .5) * amt * 2, (hsh(int(t * 60), 2) - .5) * amt * 2)

def hit(p, at, dur=.06):  # decaying 1..0 pulse after `at`
    return clamp(1 - (p - at) / dur) if p >= at else 0

# ---------------- environments ----------------
def tunnel_bg(c, t, camx=0, lamp=True, red=False):
    vgrad(c, 0, H, [(0, (.05, .07, .07)), (1, (.1, .12, .11))])
    off = -(camx % 600)
    for i in range(5):  # arches
        x = off + i * 600
        c.set_line_width(28); rgb(c, (.13, .15, .14)); c.arc(x + 300, 900, 760, pi, 2 * pi); c.stroke()
        for r in range(12):
            for k in range(-10, 11, 2):
                bx = x + 300 + k * 30 + (r % 2) * 15
                c.rectangle(bx, 140 + r * 55, 26, 22); rgb(c, (.12, .14, .13), .5); c.fill()
    c.rectangle(0, G, W, H - G); rgb(c, (.07, .08, .08)); c.fill()
    for i in range(2): line(c, [(0, G + 40 + i * 70), (W, G + 40 + i * 70)], 10, (.2, .2, .18))
    if lamp:
        sw = math.sin(t * 1.6) * 60
        line(c, [(W / 2, 0), (W / 2 + sw, 230)], 4, (.2, .2, .2)); glow(c, W / 2 + sw, 240, 520, (1, .7, .35), .45); circle(c, W / 2 + sw, 240, 16, (1, .85, .5))
    if red: glow(c, 1600, 200, 600, RED, .35)

def store_bg(c, t):
    vgrad(c, 0, H, [(0, (.08, .09, .15)), (1, (.12, .12, .18))])
    for wx in (250, 900):  # windows with moonlight
        c.rectangle(wx, 150, 380, 300); rgb(c, (.25, .32, .5), .6); c.fill()
        c.move_to(wx, 450); c.line_to(wx + 380, 450); c.line_to(wx + 620, G); c.line_to(wx + 160, G); c.close_path(); rgb(c, (.5, .6, .9), .08); c.fill()
    for sx in (100, 1350):  # shelves
        for sy in range(250, G, 140):
            c.rectangle(sx, sy, 420, 14); rgb(c, (.2, .18, .2)); c.fill()
            for k in range(6): rrect(c, sx + 20 + k * 65, sy - 60, 40, 58, 6, mixc((.3, .3, .35), (.5, .3, .2), hsh(k, sy)), .8)
    c.rectangle(0, G, W, H - G); rgb(c, (.1, .09, .12)); c.fill()
    # gun rack
    c.rectangle(1000, 220, 300, 260); rgb(c, (.22, .15, .1)); c.fill()
    for k in range(4): line(c, [(1030 + k * 70, 250), (1060 + k * 70, 450)], 10, (.05, .05, .06))

def counter(c, x=760, w=700):
    rrect(c, x, G - 220, w, 230, 8, (.3, .2, .14)); c.rectangle(x - 10, G - 230, w + 20, 22); rgb(c, (.4, .27, .18)); c.fill()

def roof_bg(c, t, tod="night", ground=760):
    sky(c, tod, ground); skyline(c, 300, ground + 120, tod, par=(.2, .3), redlight=True, t=t)
    c.rectangle(0, ground, W, H - ground); rgb(c, (.12, .1, .16) if tod == "night" else (.25, .17, .22)); c.fill()
    line(c, [(0, ground), (W, ground)], 10, (.2, .17, .24))

def alley_bg(c, t, sun_x=760):
    vgrad(c, 0, H, [(0, (.25, .2, .22)), (1, (.35, .3, .3))])
    for r in range(18):
        for k in range(14):
            c.rectangle(k * 150 + (r % 2) * 75, r * 50, 140, 42); rgb(c, (.45, .25, .2), .35); c.fill()
    c.rectangle(0, G, W, H - G); rgb(c, (.3, .27, .27)); c.fill()
    c.rectangle(sun_x, 0, W - sun_x, H); rgb(c, (.02, .01, .04), .82); c.fill()
    g = cairo.LinearGradient(0, 0, sun_x, 0); g.add_color_stop_rgba(0, 1, .9, .6, .25); g.add_color_stop_rgba(1, 1, .9, .6, .05)
    c.set_source(g); c.rectangle(0, 0, sun_x, H); c.fill()

def hall_bg(c, t):
    vgrad(c, 0, H, [(0, (.05, .03, .06)), (1, (.12, .05, .07))])
    c.rectangle(0, 640, W, 440); rgb(c, (.08, .04, .06)); c.fill()
    glow(c, W / 2, 560, 700, RED, .25)
    for k in range(6): rrect(c, 120 + k * 300, 180, 200, 120, 10, (.12, .1, .12)); circle(c, 160 + k * 300, 220, 8, (.2, 1, .4) if hsh(k, int(t * 2)) > .5 else (1, .3, .2), .7)

def stairs_bg(c, t, up=True):
    vgrad(c, 0, H, [(0, (.12, .06, .08)), (1, (.05, .05, .07))])
    for i in range(14):
        x = i * 150; y = H - i * 80 if up else 200 + i * 80
        c.rectangle(x, y, 160, H); rgb(c, (.16, .15, .18)); c.fill(); line(c, [(x, y), (x + 150, y)], 6, (.25, .23, .27))
    glow(c, W, 0, 700, RED, .4)

def stair_y(x, up=True): return H - (x // 150) * 80 if up else 200 + (x // 150) * 80

def tower_ext(c, t):
    sky(c, "night"); skyline(c, 0, 800, "night")
    for k in (-1, 1): line(c, [(960 + k * 160, 760), (960 + k * 20, 40)], 12, (.1, .08, .14))
    for y in range(80, 760, 70):
        f = (y - 40) / 720; line(c, [(960 - 20 - 140 * f, y), (960 + 20 + 140 * f, y + 70)], 5, (.1, .08, .14)); line(c, [(960 + 20 + 140 * f, y), (960 - 20 - 140 * f, y + 70)], 5, (.1, .08, .14))
    if math.sin(t * 3) > 0: glow(c, 960, 40, 90, RED, .9); circle(c, 960, 40, 12, RED)
    rrect(c, 650, 520, 620, 300, 6, (.15, .14, .18)); c.rectangle(900, 640, 110, 180); rgb(c, (.02, .01, .03)); c.fill()
    c.rectangle(0, 800, W, 280); rgb(c, (.12, .11, .16)); c.fill()
    for i in range(5): c.rectangle(0, 0, W, H); rgb(c, (.5, .45, .6), .025 * (1 + math.sin(t * .5 + i))); c.fill()

def water_tower(c, t, x=960, top=330, tod="night", sun=0.0):
    legs_y = top + 230
    for k in (-1, 1): line(c, [(x + k * 170, H + 50), (x + k * 120, legs_y)], 16, INK)
    for y in range(legs_y + 60, H, 140): line(c, [(x - 160, y), (x + 160, y + 120)], 6, INK); line(c, [(x + 160, y), (x - 160, y + 120)], 6, INK)
    rrect(c, x - 220, top, 440, 240, 30, (.06, .05, .08)); c.move_to(x - 240, top + 10); c.line_to(x, top - 90); c.line_to(x + 240, top + 10); rgb(c, (.06, .05, .08)); c.fill()
    line(c, [(x - 250, top + 230), (x + 250, top + 230)], 10, INK)
    for k in range(-5, 6): line(c, [(x + k * 48, top + 230), (x + k * 48, top + 180)], 5, INK)
    line(c, [(x + 120, top + 230), (x + 120, H)], 6, (.2, .18, .22)); line(c, [(x + 170, top + 230), (x + 170, H)], 6, (.2, .18, .22))
    for y in range(top + 250, H, 45): line(c, [(x + 120, y), (x + 170, y)], 5, (.2, .18, .22))

def dawn_sky(c, k, ground=820):
    sky(c, "night", ground); c.push_group(); sky(c, "dawn", ground); c.pop_group_to_source(); c.paint_with_alpha(clamp(k))
    if k > 0: glow(c, 1500, ground, 700 * k + 50, (1, .85, .5), .8 * k)
    c.rectangle(0, ground, W, H); rgb(c, mixc((.1, .08, .13), (.35, .25, .3), clamp(k))); c.fill()

def radio(c, x, y, s=1, t=0, blink=True):
    rrect(c, x - 40 * s, y - 80 * s, 80 * s, 160 * s, 10 * s, (.08, .08, .1)); line(c, [(x + 25 * s, y - 80 * s), (x + 25 * s, y - 160 * s)], 8 * s, (.08, .08, .1))
    for k in range(4): line(c, [(x - 25 * s, y - 40 * s + k * 16 * s), (x + 25 * s, y - 40 * s + k * 16 * s)], 4 * s, (.2, .2, .24))
    if blink and math.sin(t * 6) > 0: glow(c, x - 20 * s, y - 62 * s, 40 * s, RED, .9); circle(c, x - 20 * s, y - 62 * s, 6 * s, RED)

def crowd_front(c, t, n=7, rows=5, eye_a=1.0, look=0.0, zoom=1.0, center_mic=True, glowp=0):
    for r in range(rows, 0, -1):
        s = 1 / (1 + r * .45) * zoom; y = 640 + 300 * s
        cnt = n + r * 3
        for i in range(cnt):
            x = W / 2 + (i - (cnt - 1) / 2) * 260 * s * 1.1
            if r == 1 and abs(i - (cnt - 1) / 2) < 1: continue
            stick(c, x, y, 520 * s, pose_hunch(t + i, .02), face=1 if (i + r) % 2 else -1, kind="hollow", eye_a=eye_a, look=look)
    if center_mic:
        line(c, [(W / 2 + 60, 900), (W / 2 + 60, 640), (W / 2 + 10, 610)], 8, (.25, .25, .28))
        info = stick(c, W / 2 - 20, 905, 380 * zoom, pose_hunch(t, 0), kind="hollow", eye_a=eye_a)
        hx, hy = info["head"]; glow(c, hx + 30, hy + 30, 80, RED, glowp)

# ---------------- scenes: f(c, u, D, t) ----------------
def ring_scene(c, u, D, t, pip=False, r0=560, r1=330, z0=.9, z1=1.08):
    p = u / D
    topdown_city(c, t, zoom=lerp(z0, z1, ease(p)))
    n = 26; rad = lerp(r0, r1, ease(p))
    for i in range(n):
        a = i / n * 2 * pi + .05 * math.sin(t + i)
        tw = math.sin(t * 9 + i * 3) * 6 * (hsh(i, int(t * 4)) > .7)
        topchar(c, math.cos(a) * rad * 1.25 + tw, math.sin(a) * rad + tw, 27, a + pi, "hollow", ph=t * 8 + i, moving=True)
    if pip: topchar(c, -55, 45, 19, .8 + math.sin(t) * .3, "pip")
    topchar(c, 0, 0, 31, t * .35, "zero", aim=True)
    c.restore(); vignette(c, .8)

def s1(c, u, D, t): ring_scene(c, u, D, t)

def s2(c, u, D, t):
    tunnel_bg(c, t)
    rrect(c, 1000, 560, 330, 260, 30, (.3, .32, .3)); line(c, [(1300, 620), (1700, 620), (1700, 0)], 40, (.25, .27, .25))
    circle(c, 1160, 680, 70, (.22, .24, .22)); circle(c, 1160, 680, 30, (.4, .42, .4))
    i = stick(c, 820, G, 300, pose_kneel(t))
    hx, hy = i["hand"]; line(c, [(hx, hy), (hx + 90 + math.sin(t * 5) * 25, hy - 20)], 16, (.5, .5, .55))
    vignette(c)

def s3(c, u, D, t):
    p = u / D
    if p < .42:
        tunnel_bg(c, t, lamp=p < .3 or hsh(int(t * 20)) > .6)
        c.rectangle(860, 0, 200, 40); rgb(c, (.1, .1, .1)); c.fill()
        for k in range(6): line(c, [(870 + k * 32, 0), (870 + k * 32, 40)], 6, (.3, .3, .3))
        fl = seg(p, .1, .14) * (1 - seg(p, .3, .36))
        if fl > 0:
            c.move_to(860, 40); c.line_to(1060, 40); c.line_to(1400, G); c.line_to(520, G); c.close_path(); rgb(c, RED, .5 * fl); c.fill(); red_flash(c, .35 * fl)
        stick(c, 820, G, 300, pose_kneel(t) if p < .12 else dict(pose_kneel(0), tilt=-.9), rim=RED if fl > 0 else None)
        if p > .3: fade(c, seg(p, .3, .42) * .97)
        vignette(c)
    else:
        c.set_source_rgb(0, 0, 0); c.paint(); z = lerp(1, 2.2, ease(seg(p, .42, 1)))
        c.save(); zoom_at(c, z, 900, 520)
        bl = 0 if abs(math.sin(t * 1.3)) < .08 else 1
        for k in (-1, 1):
            c.save(); c.translate(900 + k * 22, 520); c.scale(9, 14 * bl + .5); c.arc(0, 0, 1, 0, 2 * pi); c.restore(); rgb(c, WHITE); c.fill()
        c.restore()

def s4(c, u, D, t):
    p = u / D; side_scene(c, 400, t)
    rise = ease(seg(p, .05, .45))
    c.save(); c.rectangle(0, 0, W, G + 5); c.clip()
    look = math.sin(t * 1.5) * .5 * seg(p, .5, .6)
    stick(c, 900, G + 300 * (1 - rise), 300, pose_climb(t * 4) if rise < 1 else pose_idle(t), look=look, face=1 if math.sin(t * .8) > 0 or p < .5 else -1)
    c.restore()
    c.save(); c.translate(900 + 220 * ease(seg(p, 0, .12)), G + 20); c.scale(1, .22); circle(c, 0, 0, 140, (.1, .1, .12)); circle(c, 0, 0, 120, (.18, .17, .2)); c.restore()
    vignette(c)

def s5(c, u, D, t):
    p = u / D
    topdown_city(c, t, zoom=lerp(.55, .3, ease(p)), fires=False, casings=False, spotlight=False)
    glow(c, 0, 0, 160, GOLD, .5)
    topchar(c, 0, 0, 30, t * .9, "zero")
    c.restore(); vignette(c, .85)

def s6(c, u, D, t):
    camx = 200 + u * 160; side_scene(c, camx, t)
    pose = pose_walk(t * 6); pose["arms"][0] = (1.6, 2.4 + math.sin(t * 3) * .3 * (math.sin(t * 2) > .3))
    i = stick(c, 860, G, 300, pose)
    hx, hy = i["hand"]; rrect(c, hx - 14, hy - 40, 28, 50, 5, (.05, .05, .07)); rrect(c, hx - 10, hy - 36, 20, 38, 3, (.12, .12, .15))
    vignette(c)

def s7(c, u, D, t):
    p = u / D; side_scene(c, 600, t)
    streetlight(c, 1430, G, t, flicker=True)
    stick(c, 1520, G, 310, pose_hunch(t * .2, 0), face=1, kind="hollow", eye_a=.0)
    zx = lerp(250, 760, ease(seg(p, .3, 1)))
    pose = pose_walk(t * 7) if p > .3 else pose_idle(t)
    if p > .45: pose["arms"][0] = (2.6 + math.sin(t * 8) * .3, 2.9)
    stick(c, zx, G, 300, pose); vignette(c)

def s8(c, u, D, t):
    p = u / D
    if p < .38:
        vgrad(c, 0, H, [(0, (.1, .09, .14)), (1, (.18, .16, .22))])
        for i in range(18):
            x, y = 600 + hsh(i) * 800, 700 + hsh(i, 2) * 250; c.move_to(x, y); c.line_to(x + 40 * hsh(i, 3) + 10, y - 20); c.line_to(x + 30, y + 15); c.close_path(); rgb(c, (.7, .8, .95), .6); c.fill()
        fy = lerp(200, 700, ease(seg(p, 0, .15)))
        line(c, [(960, -100), (960, fy - 60), (1100, fy)], 120)
        if p > .15:
            for k in range(7): a = k / 7 * pi; line(c, [(1000, 760), (1000 + math.cos(a) * 260, 760 + math.sin(a) * 80)], 3, (.85, .9, 1), .7)
    else:
        side_scene(c, 600, t); streetlight(c, 900, G, t, flicker=True)
        c.save(); zoom_at(c, 2.4, 1000, 450); shake(c, 10 * hit(p, .45, .15), t)
        k = seg(p, .43, .47)
        stick(c, 1000, G, 310, pose_hunch(t, .0), face=1 if k < .5 else -1, kind="hollow", eye_a=seg(p, .46, .55), look=(1 - k) * .0)
        c.restore(); red_flash(c, .5 * hit(p, .46, .08)); white_flash(c, .4 * hit(p, .45, .03))
    vignette(c)

def chase(c, u, D, t, tod="night", nh=3, zero_x=1250, pip=False):
    p = u / D; camx = u * 900; side_scene(c, camx, t, tod)
    c.save(); shake(c, 4, t)
    for k in range(nh):
        hx = zero_x - 520 - k * 330 + math.sin(t * 2 + k) * 40 + (1 - seg(p, k * .15, k * .15 + .2)) * -900
        stick(c, hx, G, 290, pose_gallop(t * 11 + k * 2), kind="hollow")
    if pip: stick(c, zero_x + 230, G, 170, pose_run(t * 13), kind="pip")
    stick(c, zero_x, G, 300, pose_run(t * 10), rifle=True)
    c.restore(); vignette(c)

def s9(c, u, D, t): chase(c, u, D, t)

def car_interior(c, t, outside=True):
    vgrad(c, 0, H, [(0, (.1, .07, .18)), (1, (.25, .15, .3))])
    if outside: skyline(c, 0, 640, "night", redlight=True, t=t)
    c.rectangle(0, 0, W, 90); rgb(c, (.03, .02, .04)); c.fill()
    c.move_to(0, 0); c.line_to(220, 0); c.line_to(80, H); c.line_to(0, H); c.fill(); c.move_to(W, 0); c.line_to(W - 220, 0); c.line_to(W - 80, H); c.line_to(W, H); c.fill()
    c.rectangle(0, 640, W, 120); rgb(c, (.25, .28, .38)); c.fill()  # hood
    c.rectangle(0, 760, W, 320); rgb(c, (.05, .04, .06)); c.fill()  # dash
    rrect(c, 1400, 800, 300, 120, 14, (.1, .09, .12))

def s10(c, u, D, t):
    p = u / D; car_interior(c, t)
    land = ease(seg(p, .05, .15)); c.save(); shake(c, 12 * hit(p, .15, .1), t)
    stick(c, 900, lerp(200, 650, land), 380, pose_crouch(), face=-1, kind="hollow", look=math.sin(t * 1.4) * .5)
    c.restore()
    stick(c, 400, 1010, 330, pose_sit(t), eye_a=1)
    vignette(c, .9)

def s11(c, u, D, t):
    p = u / D; car_interior(c, t)
    off = ease(seg(p, .08, .35))
    if off < 1: stick(c, 900 + off * 1200, 650 + off * 200, 380, pose_crouch(t * 6, moving=True), face=1, kind="hollow")
    pose = pose_sit(t)
    if p > .62: pose["arms"][0] = (2.2, 2.2)
    stick(c, lerp(400, 900, seg(p, .6, .66)), 1010, 330, pose)
    radio(c, 1550, 870, .6, t, blink=p > .58); vignette(c, .9)

def s12(c, u, D, t):
    car_interior(c, t); c.save(); zoom_at(c, 1.3, 1500, 400); c.restore()
    for k in (0,):
        line(c, [(1500, 500), (1500, 200)], 10, (.12, .1, .14)); glow(c, 1500, 200, 60, RED, .9 * (math.sin(t * 3) > 0))
    line(c, [(500, H + 50), (720, 760)], 90)
    radio(c, 720, 700, 2.4, t); vignette(c, .9)

def s13(c, u, D, t):
    p = u / D; topdown_city(c, t, zoom=.62, fires=False, casings=False, spotlight=False)
    for i in range(22):
        x, y = (hsh(i, 21) - .5) * 2600, (hsh(i, 22) - .5) * 1500
        topchar(c, x, y, 26, hsh(i, 23) * 6, "hollow")
    zx = lerp(-1400, 900, p); zy = math.sin(p * 9) * 140
    glow(c, zx, zy, 140, GOLD, .45); topchar(c, zx, zy, 27, math.atan2(math.cos(p * 9) * 140 * 9 / 2300, 1), "zero", ph=t * 8, moving=True)
    c.restore(); vignette(c)

def s14(c, u, D, t):
    p = u / D; side_scene(c, 1100, t, cars=False)
    c.rectangle(1000, 300, 500, G - 300); rgb(c, (.13, .1, .17)); c.fill()
    line(c, [(1700, 300), (1700, 600)], 18, (.25, .25, .28))
    dy = (t * 300) % 220; circle(c, 1700, 600 + dy, 7, (.6, .7, .9), .8)
    sp = pose_sit(t); sp["lean"] = -.25
    stick(c, 1150, G, 300, sp, face=-1, kind="hollow", look=(-.8 if p > .4 else 0) * (1 if hsh(int(t * 8)) > .2 else 1.2))
    zx = lerp(500, 1650, ease(p))
    pz = pose_crouch(t * 6, moving=True); stick(c, zx, G - 20 * math.sin(seg(p, .35, .65) * pi), 300, pz)
    vignette(c)

def s15(c, u, D, t):
    p = u / D; store_bg(c, t); counter(c)
    zx = lerp(-100, 600, ease(seg(p, 0, .6)))
    stick(c, zx, G, 300, pose_walk(t * 6) if p < .6 else pose_idle(t), look=-.3 * seg(p, .6, .8))
    for i in range(8): x = 150 + hsh(i, 9) * 300; line(c, [(x, G), (x + 20, G - 15)], 4, (.7, .8, 1), .5)
    vignette(c)

def s16(c, u, D, t):
    p = u / D; vgrad(c, 0, H, [(0, (.35, .23, .15)), (1, (.28, .18, .12))])
    for k in range(12): line(c, [(0, k * 95), (W, k * 95 + 20)], 3, (.2, .12, .08), .5)
    rrect(c, 300, 460, 900, 50, 20, (.08, .07, .09)); rrect(c, 300, 450, 200, 70, 12, (.08, .07, .09))
    for k in range(3):
        if p > .08 + k * .07: c.save(); c.translate(560 + k * 60, 650); rrect(c, -14, -40, 28, 80, 12, (.95, .72, .25)); c.restore()
    if p > .35: rrect(c, 900, 520, 220, 60, 20, (.25, .25, .3)); circle(c, 1120, 550, 34, (.9, .9, .8))
    if p > .45: rrect(c, 1000, 505, 60, 90, 10, (.6, .6, .62), .9)
    for k in range(6):
        if p > .55 + k * .04: c.save(); c.translate(1350 + k * 70, 400); c.rotate(.2); rrect(c, -15, -110, 30, 220, 8, (.85, .12, .1)); c.restore()
    for k in range(3):
        if p > .8 + k * .05: circle(c, 600 + k * 170, 900, 70, (.6, .6, .65)); circle(c, 600 + k * 170, 900, 52, (.7, .55, .3))
    hx = 700 + math.sin(t * 4) * 200; line(c, [(hx, H + 50), (hx + 60, 700)], 80)
    glow(c, W / 2, H / 2, 900, (.5, .6, 1), .1); vignette(c)

def s17(c, u, D, t):
    p = u / D; store_bg(c, t)
    c.save(); shake(c, 14 * hit(p, .08, .1) + 8 * hit(p, .25, .1), t)
    c.rectangle(1700, 300, 180, G - 300); rgb(c, (.02, .01, .03)); c.fill()
    dk = seg(p, .06, .1); c.save(); c.translate(1700, 300); c.scale(1 - dk * .8, 1); c.rectangle(0, 0, 180, G - 300); rgb(c, (.3, .22, .16)); c.fill(); c.restore()
    hx = lerp(1780, 1150, ease(seg(p, .08, .25))) + ease(seg(p, .3, .6)) * 750
    hp = pose_gallop(t * 10) if p < .25 else dict(pose_hunch(t, .3), lean=-.3, arms=[(2.6, 2.9), (2.4, 2.8)])
    stick(c, hx, G, 300, hp, face=-1 if p < .3 else -1, kind="hollow")
    stick(c, 700, G, 300, pose_aim(t) if p > .12 else pose_idle(t), rifle=True, beam_on=p > .25)
    c.restore(); white_flash(c, .5 * hit(p, .25, .05)); vignette(c)

def s18(c, u, D, t):
    p = u / D; store_bg(c, t)
    c.save(); zoom_at(c, 1.9, 900, 450)
    on = not (.4 < p < .5) and p > .2
    ps = pose_idle(t); ps["arms"][0] = (1.1, 1.4)
    stick(c, 900, G, 300, ps, rifle=True, beam_on=on, look=.35)
    c.restore(); vignette(c)

def s19(c, u, D, t):
    p = u / D; store_bg(c, t)
    i = stick(c, 1000, G, 300, dict(pose_crouch(), arms=[(2.4, 3.0), (.5, 1.2)]), look=-.25 * seg(p, .7, .8))
    radio(c, i["hand"][0], i["hand"][1], .45, t)
    counter(c, 1080, 800); vignette(c)

def s20(c, u, D, t, aimp=None):
    p = u / D; roof_bg(c, t)
    line(c, [(1350, 780), (1920, 780)], 0)
    c.rectangle(1300, 560, 620, 520); rgb(c, (.1, .08, .14)); c.fill()  # far roof
    c.rectangle(1560, 420, 90, 140); rgb(c, (.08, .06, .11)); c.fill()  # chimney
    rrect(c, 1450, 500, 70, 60, 6, (.2, .2, .22)); fire(c, 1485, 505, 38, t, 9)
    duck = seg(p, .35, .45) if aimp else 0
    c.save(); c.rectangle(0, 0, W, 560); c.clip()
    stick(c, 1600, 560 + duck * 180, 150, pose_crouch(), face=-1, kind="pip", eyes=RED)
    c.restore()
    if aimp is None:
        rise = ease(seg(p, 0, .4)); c.save(); c.rectangle(0, 0, W, 765); c.clip()
        stick(c, 500, 760 + 300 * (1 - rise), 300, pose_climb(t * 4) if rise < 1 else pose_idle(t)); c.restore()
    else:
        stick(c, 500, 760, 300, pose_aim(t) if p < .6 else pose_idle(t), rifle=True)
    vignette(c)

def s21(c, u, D, t): s20(c, u, D, t, aimp=True)

def s22(c, u, D, t):
    p = u / D; k = ease(seg(p, 0, .5))
    dawn_sky(c, k); skyline(c, 300, G, "night"); street(c, 300, G, "dawn" if k > .5 else "night")
    for d in (200, 700, 1250): c.rectangle(d, G - 230, 130, 230); rgb(c, (.02, .01, .03)); c.fill()
    for i in range(5):
        x = lerp(400 + i * 280, [265, 765, 1315, 265, 765][i], ease(seg(p, .1 + i * .05, .5 + i * .05)))
        a = 1 - seg(p, .45 + i * .05, .55 + i * .05)
        if a > 0: c.push_group(); stick(c, x, G, 280, pose_walk(t * 5 + i), face=-1, kind="hollow"); c.pop_group_to_source(); c.paint_with_alpha(a)
    c.move_to(1500, 0); c.line_to(1700, 0); c.line_to(1800, G); c.line_to(1450, G); c.close_path(); rgb(c, (1, .9, .6), .25 * k); c.fill()
    fl = seg(p, .55, .58) * (1 - seg(p, .62, .66))
    hx = 1620 - ease(seg(p, .68, 1)) * 400
    stick(c, hx, G, 290, pose_hunch(t, .1 if fl else .0), face=-1, kind="hollow", eyes=WHITE if fl > .5 else RED)
    vignette(c, .6)

def bus_bg(c, t):
    vgrad(c, 0, H, [(0, (.55, .6, .65)), (1, (.4, .4, .42))])
    for k in range(5): rrect(c, 80 + k * 380, 160, 320, 260, 14, (.8, .85, .9))
    c.rectangle(0, 420, W, 660); rgb(c, (.3, .3, .34)); c.fill()
    for k in range(5): rrect(c, 120 + k * 380, 520, 240, 200, 20, (.2, .25, .45))
    c.rectangle(0, G + 60, W, H); rgb(c, (.22, .22, .25)); c.fill()

def s23(c, u, D, t):
    p = u / D; bus_bg(c, t)
    stick(c, 640, 760, 280, pose_sit(t), eye_a=0 if p < .82 else 1)
    bx = 840 if p < .45 else lerp(840, 2100, ease(seg(p, .45, .9)))
    px = lerp(2000, 900, ease(seg(p, .05, .4))) if p < .45 else bx + 40
    stick(c, px, G + 60, 160, pose_crouch(t * 6, moving=True), face=-1 if p < .45 else 1, kind="pip")
    rrect(c, bx - 60, 640 if p < .45 else 760, 120, 140, 20, (.35, .25, .15))
    vignette(c, .4)

def s24(c, u, D, t):
    p = u / D; camx = u * 1000; side_scene(c, camx, t, "day", lights=False)
    for i in range(4):
        x = ((i * 700 + 400 - camx) % 2800) - 300; rrect(c, x, G - 110, 80, 110, 8, (.35, .38, .36))
    stick(c, 1350, G, 170, pose_run(t * 14), kind="pip"); rrect(c, 1300, G - 160, 70, 80, 14, (.35, .25, .15))
    stick(c, 750, G - 60 * max(0, math.sin(t * 2.2)) ** 6, 300, pose_run(t * 10), rifle=True); vignette(c, .4)

def s25(c, u, D, t):
    p = u / D; alley_bg(c, t)
    px = lerp(400, 1200, ease(seg(p, 0, .3)))
    stick(c, px, G, 170, pose_run(t * 13) if p < .3 else pose_idle(t), kind="pip", look=.3 * seg(p, .35, .4))
    for i in range(12):
        if p > .35 + i * .04:
            x, y = 900 + hsh(i, 1) * 950, 220 + hsh(i, 2) * 500; glow(c, x, y, 50, RED, .5)
            for k in (-1, 1): c.save(); c.translate(x + k * 16, y); c.rotate(k * .4); c.scale(12, 5); c.arc(0, 0, 1, 0, 2 * pi); c.restore(); rgb(c, (1, .25, .15)); c.fill()
    stick(c, 300, G, 300, pose_idle(t)); vignette(c, .7)

def s26(c, u, D, t):
    p = u / D; alley_bg(c, t, 1500)
    c.save(); zoom_at(c, 1.5, 700, 820)
    fp = seg(p, .6, .8)
    pose = pose_throw(fp) if p > .55 else (pose_idle(t) if p > .3 else dict(pose_idle(t), lean=0))
    i = stick(c, 700, G, 330, pose, face=-1 if p < .3 else 1, look=-.4 * (p < .3))
    c.restore()
    if .5 < p < .62: glow(c, 700 + 120, 480, 80, RED, .9)
    if p > .8:
        k = seg(p, .8, 1); fx = lerp(900, 1800, k); fy = 600 - math.sin(k * pi) * 300
        glow(c, fx, fy, 150, RED, .8); circle(c, fx, fy, 12, (1, .8, .7))
    vignette(c, .6)

def s27(c, u, D, t):
    p = u / D; alley_bg(c, t)
    glow(c, 1400, G - 20, 500, RED, .6); circle(c, 1400, G - 10, 10, (1, .8, .6))
    for i in range(5):
        x = 1100 + i * 170; stick(c, x + 80 * ease(seg(p, 0, .3)), G, 280, dict(pose_hunch(t, .3), lean=-.2, arms=[(2.5, 2.9), (2.2, 2.7)]), face=-1, kind="hollow")
    zx = lerp(200, 980, ease(seg(p, .1, .45))) if p < .5 else lerp(980, 300, ease(seg(p, .5, .9)))
    stick(c, 1050 if p < .5 else zx + 120, G, 170, pose_idle(t) if p < .5 else pose_run(t * 12), face=-1, kind="pip")
    stick(c, zx, G, 300, pose_run(t * 10), face=1 if p < .5 else -1)
    vignette(c, .6)

def s28(c, u, D, t):
    p = u / D; side_scene(c, 900, t, "day", lights=False)
    c.save(); zoom_at(c, 1.4, 900, 800)
    stick(c, 760, G + 20, 300, pose_sit(t), look=.2)
    stick(c, 1080, G + 20, 170, pose_sit(t), face=-1, kind="pip" if p < .5 else "civ")
    c.restore(); vignette(c, .4)

def s29(c, u, D, t):
    p = u / D; vgrad(c, 0, H, [(0, (.55, .3, .25)), (1, (.4, .22, .2))])
    for r in range(20):
        for k in range(14): c.rectangle(k * 150 + (r % 2) * 75, r * 50, 140, 42); rgb(c, (.65, .35, .28), .5); c.fill()
    c.rectangle(0, G + 60, W, H); rgb(c, (.35, .3, .3)); c.fill()
    k = seg(p, .05, .45)
    msg = "DON'T TRUST THE RADIO"; n = int(len(msg) * seg(p, .05, .5))
    if n: text(c, msg[:n], 880, 560, 120, (.97, .97, .95), 6)
    look = math.sin(t * 14) * .5 * seg(p, .7, .72)
    stick(c, 1500, G + 60, 180, dict(pose_idle(t), arms=[(2.3 + math.sin(t * 10) * .3 * (p < .45), 2.6), (.1, .2)]), face=-1 if p < .5 else 1, kind="pip", look=look)
    stick(c, 1800, G + 60, 300, pose_idle(t), face=-1); vignette(c, .5)

def s30(c, u, D, t):
    p = u / D; vgrad(c, 0, H, [(0, (.3, .3, .32)), (1, (.2, .2, .22))])
    rrect(c, 360, 120, 1200, 860, 20, (.93, .9, .8)); line(c, [(960, 120), (960, 980)], 6, (.7, .65, .55))
    for i in range(int(seg(p, 0, .5) * 40)):
        x = 420 + (i % 10) * 50; y = 200 + (i // 10) * 110
        for k in range(5): line(c, [(x + k * 8, y), (x + k * 8, y + 60)], 4, (.2, .2, .25))
        line(c, [(x - 5, y + 50), (x + 40, y + 10)], 4, (.2, .2, .25))
    line(c, [(1260, 880), (1300, 300), (1340, 880)], 8, (.2, .2, .25)); line(c, [(1270, 700), (1330, 700)], 6, (.2, .2, .25))
    for i in range(int(seg(p, .3, .9) * 40)):
        a = hsh(i) * 2 * pi; d = 120 + hsh(i, 2) * 200; circle(c, 1300 + math.cos(a) * d, 760 + math.sin(a) * d * .5, 10, RED)
    line(c, [(1500, H + 50), (1330, 740)], 70); vignette(c, .5)

def s31(c, u, D, t):
    roof_bg(c, t, "dusk")
    c.save(); zoom_at(c, 3.2, 960, 470)
    i = stick(c, 960, 760, 300, dict(pose_idle(t), arms=[(2.4, 3.0), (.1, .2)]), look=.15)
    radio(c, i["hand"][0] + 10, i["hand"][1], .4, t)
    c.restore(); glow(c, 1100, 400, 700, RED, .2 * (math.sin(t * 6) > 0)); vignette(c)

def s32(c, u, D, t):
    p = u / D; topdown_city(c, t, zoom=.55, fires=False, casings=False, spotlight=False)
    for i in range(90):
        x = (hsh(i, 41) - .5) * 360; y = ((hsh(i, 42) * 3600 - t * 120) % 3600) - 1800
        topchar(c, x, y, 24, -pi / 2, "hollow", ph=t * 6 + i, moving=True)
    rrect(c, -700, -700, 520, 260, 10, (.12, .1, .14)); line(c, [(-700, -560), (-180, -560)], 6, (.3, .28, .32))
    topchar(c, -500, -600, 26, pi / 2, "zero"); topchar(c, -400, -600, 18, pi / 2, "pip")
    c.restore(); vignette(c, .85)

def s33(c, u, D, t):
    p = u / D
    if p < .65:
        vgrad(c, 0, H, [(0, (.08, .06, .12)), (1, (.18, .12, .22))])
        for k in range(30): line(c, [(k * 70, 0), (k * 70, 140)], 6, (.3, .3, .35))
        line(c, [(0, 140), (W, 140)], 14, (.3, .3, .35))
        stick(c, 900, 140, 260, pose_sit(t), kind="pip") if p < .1 else None
        k = seg(p, .05, .62); y = lerp(150, 1100, k * k)
        c.save(); c.translate(960, y); c.rotate(t * 3); rrect(c, -40, -12, 80, 24, 8, (.98, .98, .95)); c.restore()
    else:
        c.set_source_rgb(.06, .04, .08); c.paint()
        c.save(); shake(c, 10 * hit(p, .72, .1), t)
        for r in range(4, 0, -1):
            s = 1 / (1 + r * .4); y = 1100 - 200 * s
            for i in range(int(16 / s)):
                x = (i + .5) * 220 * s * .95 - 60
                circle(c, x, y, 170 * s)
                if p > .72: glow(c, x, y - 40 * s, 120 * s, RED, .5)
                if p > .72:
                    for k in (-1, 1): c.save(); c.translate(x + k * 45 * s, y - 50 * s); c.rotate(k * .4); c.scale(28 * s, 10 * s); c.arc(0, 0, 1, 0, 2 * pi); c.restore(); rgb(c, (1, .25, .15)); c.fill()
        c.restore(); red_flash(c, .4 * hit(p, .72, .08))
    vignette(c)

def s34(c, u, D, t):
    p = u / D; sky(c, "night"); skyline(c, u * 200, 1000, "night")
    cw = 520; c.rectangle(0, cw, 1400, 20); rgb(c, (.25, .24, .3)); c.fill()
    for k in range(0, 1400, 120): line(c, [(k, cw + 20), (k + 60, H)], 8, (.2, .19, .24)); line(c, [(k + 120, cw + 20), (k + 60, H)], 8, (.2, .19, .24))
    rrect(c, 1650, 600, 270, 480, 4, (.12, .1, .16))
    for i in range(5):
        hy = lerp(H, cw + 100, seg(p, i * .05, .35 + i * .05)); hx = 300 + i * 180
        fall = seg(p, .4, .6) if i in (2, 3) else 0
        stick(c, hx, hy + fall * 600, 260, pose_climb(t * 5 + i), kind="hollow")
    jx = lerp(200, 1300, ease(seg(p, 0, .75))); jy = cw
    if p > .75: k = seg(p, .75, 1); jx = lerp(1300, 1760, k); jy = lerp(cw, 600, k) - math.sin(k * pi) * 200
    c.save(); shake(c, 5, t)
    stick(c, jx + 60, jy, 160, pose_run(t * 13), kind="pip"); stick(c, jx, jy, 280, pose_run(t * 10), rifle=True)
    c.restore(); vignette(c)

def s35(c, u, D, t):
    p = u / D; tunnel_bg(c, t, camx=u * 900, lamp=False)
    for k in range(3): stick(c, 300 - k * 260 + seg(p, 0, .3) * 200, G, 280, pose_gallop(t * 11 + k), kind="hollow")
    stick(c, 1350, G, 160, pose_run(t * 13), kind="pip"); stick(c, 1100, G, 300, pose_aim(t, .2), rifle=True, beam_on=True)
    vignette(c, .9)

def s36(c, u, D, t):
    p = u / D; tunnel_bg(c, t, lamp=False, red=True)
    c.save(); shake(c, 18 * hit(p, .45, .15), t)
    dy = lerp(0, G, ease(seg(p, .25, .45)))
    for k in range(3): stick(c, 400 + k * 150, G, 280, dict(pose_hunch(t, .3), arms=[(1.6, 1.7), (1.4, 1.6)]), kind="hollow")
    c.rectangle(860, 0, 120, dy); rgb(c, (.35, .35, .38)); c.fill()
    for k in range(int(dy // 80)): line(c, [(860, k * 80 + 40), (980, k * 80 + 40)], 6, (.5, .45, .2))
    line(c, [(1350, 500), (1350 + 80 * math.sin(-1 + 2 * seg(p, .1, .25)), 400)], 18, (.7, .1, .1))
    stick(c, 1250, G, 300, pose_kneel(0) if p > .47 else pose_idle(t)); stick(c, 1550, G, 160, pose_idle(t), face=-1, kind="pip")
    c.restore(); white_flash(c, .4 * hit(p, .45, .04)); vignette(c, .9)

def s37(c, u, D, t):
    p = u / D; tunnel_bg(c, t, lamp=False, red=True)
    c.rectangle(860, 0, 120, G); rgb(c, (.35, .35, .38)); c.fill()
    stick(c, 1200, G + 20, 300, pose_sit(t))
    stick(c, 1520, G, 160, pose_kneel(t * 2), face=-1, kind="pip")
    for k in range(int(seg(p, .45, .75) * 4)): circle(c, 1420 - k * 50, G + 10, 22, (.6, .6, .65))
    vignette(c)

def s38(c, u, D, t):
    p = u / D; tunnel_bg(c, t, lamp=False, red=True)
    c.rectangle(860, 0, 120, G); rgb(c, (.35, .35, .38)); c.fill()
    c.set_line_width(6); rgb(c, (.95, .95, .9)); c.arc(1450, G + 60, 35, 0, 2 * pi); c.stroke()
    for k in range(8): a = k / 8 * 2 * pi; line(c, [(1450 + math.cos(a) * 48, G + 60 + math.sin(a) * 48), (1450 + math.cos(a) * 75, G + 60 + math.sin(a) * 75)], 6, (.95, .95, .9))
    stick(c, 1150, G + 20 - 20 * ease(seg(p, .7, .85)), 300, pose_sit(t) if p < .7 else pose_idle(t))
    stick(c, 1600, G, 160, dict(pose_idle(t), arms=[(1.4, 1.9), (.1, .2)]), face=-1, kind="pip")
    vignette(c)

def s39(c, u, D, t):
    p = u / D; tower_ext(c, t)
    stick(c, lerp(-100, 600, p), 900, 220, pose_walk(t * 4.5, .1), face=1); stick(c, lerp(-250, 450, p), 900, 130, pose_walk(t * 6), kind="pip")
    vignette(c)

def s40(c, u, D, t):
    p = u / D; tower_ext(c, t)
    c.save(); zoom_at(c, 2.0, 960, 800)
    zx = lerp(860, 955, ease(seg(p, .6, .9)))
    a = 1 - seg(p, .85, 1)
    c.push_group(); stick(c, zx, 820, 160, pose_walk(t * 4) if p > .6 else pose_idle(t)); c.pop_group_to_source(); c.paint_with_alpha(a)
    stick(c, 780 + 40 * (p < .55), 820, 95, dict(pose_idle(t), arms=[(1.5, 1.6), (1.4, 1.5)]) if p < .55 else pose_idle(t), kind="pip", look=math.sin(t * 12) * .3 * (p < .5))
    c.restore(); vignette(c)

def s41(c, u, D, t):
    p = u / D; stairs_bg(c, t)
    x = lerp(200, 1300, p); stick(c, x, stair_y(x), 300, pose_crouch(t * 5, moving=True), rifle=True, look=-.3)
    vignette(c)

def s42(c, u, D, t):
    p = u / D; hall_bg(c, t)
    c.save(); zoom_at(c, lerp(1, 1.5, ease(p)), W / 2, 600)
    crowd_front(c, t, glowp=.5 + .4 * math.sin(t * 9))
    c.restore()
    c.rectangle(0, 0, 230, H); rgb(c, (.01, 0, .02)); c.fill()
    stick(c, 260, H + 120, 600, pose_idle(t), face=1, look=.1)
    vignette(c, .9)

def s43(c, u, D, t):
    p = u / D; hall_bg(c, t)
    if p < .55:
        c.save(); zoom_at(c, 3.2, 950, 520)
        crowd_front(c, t, glowp=.6 + .4 * math.sin(t * 10)); c.restore()
    else:
        c.save(); zoom_at(c, 3, 600, 500)
        stick(c, 600, 900, 400, dict(pose_idle(t), lean=-.15), face=1); c.restore()
    vignette(c, .9)

def s44(c, u, D, t):
    p = u / D; hall_bg(c, t)
    c.save(); shake(c, 10 * hit(p, .25, .15), t)
    k = seg(p, .3, .35)
    crowd_front(c, t, look=-.9 * k if k else 0, eye_a=1)
    c.restore(); c.rectangle(0, 0, 230, H); rgb(c, (.01, 0, .02)); c.fill()
    stick(c, 260, H + 120, 600, pose_kneel(0) if p > .2 else pose_idle(t), face=1)
    red_flash(c, .35 * hit(p, .3, .1)); vignette(c, .9)

def s45(c, u, D, t):
    p = u / D
    if p < .55:
        stairs_bg(c, t, up=False); x = lerp(200, 1500, seg(p, 0, .55))
        stick(c, x, stair_y(x, False), 300, pose_run(t * 10), rifle=True)
        for k in range(3): xx = x - 400 - k * 230; stick(c, xx, stair_y(max(0, xx), False), 280, pose_gallop(t * 11 + k), kind="hollow")
    else:
        tower_ext(c, t); c.save(); shake(c, 6, t)
        k = seg(p, .55, 1); stick(c, lerp(960, 1700, k), 900, 220, pose_run(t * 10), rifle=True); stick(c, lerp(900, 1850, k), 900, 130, pose_run(t * 13), kind="pip")
        c.restore()
    vignette(c)

def s46(c, u, D, t):
    p = u / D; topdown_city(c, t, zoom=.5, fires=True, casings=False, spotlight=False)
    zy = lerp(1500, 200, p); glow(c, 0, zy, 160, GOLD, .5)
    topchar(c, 0, zy, 26, -pi / 2, "zero", ph=t * 9, moving=True); topchar(c, 40, zy + 60, 18, -pi / 2, "pip", ph=t * 11, moving=True)
    for i in range(40):
        side = 1 if i % 2 else -1; base_y = (hsh(i, 61) - .5) * 3000
        x = side * lerp(1800, 260 + hsh(i, 62) * 300, ease(seg(p, hsh(i, 63) * .4, .6 + hsh(i, 63) * .4)))
        topchar(c, x, base_y, 24, pi if side > 0 else 0, "hollow", ph=t * 8 + i, moving=True)
    c.restore(); vignette(c, .85)

def s47(c, u, D, t): ring_scene(c, u, D, t, pip=True, r0=620, r1=300)

def s48(c, u, D, t):
    p = u / D
    if p < .6:
        vgrad(c, 0, H, [(0, (.1, .08, .16)), (1, (.18, .12, .22))])
        line(c, [(-100, 640), (W + 100, 520)], 260)
        rrect(c, 760, 340, 400, 400, 60, (.15, .15, .18)); circle(c, 960, 540, 160, (.85, .82, .7))
        a = t * 2 * pi / 1.0 - pi / 2; line(c, [(960, 540), (960 + math.cos(a) * 130, 540 + math.sin(a) * 130)], 6, (.8, .1, .1))
        line(c, [(960, 540), (960 + 90, 540 - 40)], 12, (.1, .1, .1)); circle(c, 960, 540, 12, (.1, .1, .1))
    else:
        k = seg(p, .6, 1); dawn_sky(c, .15 + .1 * k); skyline(c, 0, G + 200, "night")
    vignette(c)

def s49(c, u, D, t):
    p = u / D; side_scene(c, 2500, t, cars=False)
    rrect(c, 1650, 650, 230, 170, 30, (.75, .75, .78)); circle(c, 1560, 760, 45, (.75, .1, .06))
    for k in range(4): stick(c, 150 + k * 140, G, 280, pose_hunch(t + k, .1), kind="hollow")
    stick(c, 900, G, 300, pose_aim(t), face=-1 if p < .45 else 1, rifle=True)
    vignette(c)

def s50(c, u, D, t):
    p = u / D; side_scene(c, 2500, t, cars=False)
    c.save(); shake(c, 25 * hit(p, .45, .3), t)
    rrect(c, 1650, 650, 230, 170, 30, (.75, .75, .78))
    if p < .45: circle(c, 1560, 760, 45, (.75, .1, .06))
    stick(c, 900, G, 300, pose_aim(t), rifle=True)
    if .2 < p < .45: k = seg(p, .2, .45); line(c, [(lerp(1100, 1560, k) - 80, lerp(600, 760, k) - 20), (lerp(1100, 1560, k), lerp(600, 760, k))], 6, (1, .9, .5))
    if .18 < p < .23: glow(c, 1120, 600, 120, YEL, 1)
    explosion(c, 1560, 720, seg(p, .45, 1) * 1.4, 1.3)
    c.restore(); white_flash(c, .7 * hit(p, .45, .05)); vignette(c)

def s51(c, u, D, t):
    p = u / D; topdown_city(c, t, zoom=lerp(.8, .55, p), casings=True)
    glow(c, 2200, -300, 900, ORANGE, .6)
    for i in range(26):
        a = i / 26 * 2 * pi; r0 = 330; k = ease(seg(p, .05 + hsh(i) * .2, .9))
        x, y = math.cos(a) * r0 * 1.25, math.sin(a) * r0
        x, y = lerp(x, 2600, k), lerp(y, -300 + (hsh(i, 2) - .5) * 600, k)
        topchar(c, x, y, 27, lerp(a + pi, -.1, seg(p, 0, .1)), "hollow", ph=t * 10 + i, moving=True)
    topchar(c, -55, 45, 19, 0, "pip"); topchar(c, 0, 0, 31, 0, "zero", aim=True)
    c.restore(); vignette(c, .8)

def s52(c, u, D, t):
    p = u / D; dawn_sky(c, .15 + .1 * p); skyline(c, 0, G, "night")
    water_tower(c, t)
    stick(c, 1095, lerp(1250, 620, ease(seg(p, 0, .8))), 140, pose_climb(t * 7), kind="pip")
    stick(c, 1095, lerp(1350, 850, ease(seg(p, .05, 1))), 240, pose_climb(t * 4.5))
    vignette(c)

def s53(c, u, D, t):
    p = u / D; dawn_sky(c, .25); skyline(c, 0, G, "night"); water_tower(c, t)
    c.save(); shake(c, 12 * hit(p, .15, .1), t)
    if .14 < p < .18: glow(c, 1050, 560, 120, YEL, 1)
    if p > .2: glow(c, 300, 1000, 300, RED if math.sin(t * 10) > 0 else ORANGE, .5)
    stick(c, 1095, 580, 240, pose_climb(t * 2)); stick(c, 1095, 380, 140, pose_idle(t), kind="pip")
    fy = 810 + ease(seg(p, .55, .8)) * 500
    stick(c, 1100, fy, 240, pose_climb(t * 6), kind="hollow")
    for k in range(2): stick(c, 1095, 1150 + k * 200 + seg(p, .2, .5) * 600, 240, pose_climb(t * 6 + k), kind="hollow")
    if p > .5: glow(c, 1120, 650, 260, RED, .8 * (1 - seg(p, .75, 1))); circle(c, 1120, 650, 12, (1, .8, .7))
    c.restore(); vignette(c)

def s54(c, u, D, t):
    p = u / D; k = ease(seg(p, .45, 1)); dawn_sky(c, .3 + .7 * k); skyline(c, 0, G + 100, "dawn" if k > .5 else "night")
    c.save(); zoom_at(c, 1.6, 960, 520); water_tower(c, t, top=430)
    stick(c, 900, 660, 220, pose_aim(t), rifle=True); stick(c, 790, 660, 130, pose_idle(t), kind="pip")
    for i in range(3): stick(c, 1150 + i * 70, 660 + 30 * (1 - seg(p, 0, .4)), 220, pose_hunch(t + i, .2 * (1 - k)), face=-1, kind="hollow")
    c.restore()
    if k > 0:
        g = cairo.LinearGradient(W * (1 - k * 1.2), 0, W, 0); g.add_color_stop_rgba(0, 1, .85, .5, 0); g.add_color_stop_rgba(1, 1, .85, .5, .45); c.set_source(g); c.paint()
    vignette(c, .5)

def s55(c, u, D, t):
    p = u / D
    if p < .5:
        dawn_sky(c, 1); skyline(c, 0, G + 100, "dawn")
        c.save(); zoom_at(c, 1.9, 1100, 560); water_tower(c, t, top=430)
        for i in range(3):
            e = seg(p, .1 + i * .08, .2 + i * .08)
            stick(c, 1150 + i * 70, 660 + 40 * seg(p, .35, .5), 220, pose_sit(t) if p > .35 else pose_hunch(t, 0), face=-1,
                  kind="hollow" if e < 1 else "civ", eyes=WHITE if e > .5 else RED, rim=(1, .85, .5) if e > .5 else None)
        c.restore()
    else:
        k = seg(p, .5, 1); topdown_city(c, t, zoom=.22, fires=False, casings=False, spotlight=False, tod="dawn")
        for i in range(160):
            x, y = (hsh(i, 71) - .5) * 7000, (hsh(i, 72) - .5) * 4500
            if hsh(i, 73) > k: glow(c, x, y, 90, RED, .9); circle(c, x, y, 26, RED)
            else: circle(c, x, y, 22, WHITE, .8)
        c.restore(); c.set_source_rgba(1, .8, .5, .2); c.paint()
    vignette(c, .4)

def s56(c, u, D, t):
    p = u / D; side_scene(c, 800, t, "day", lights=False)
    for i in range(6):
        x = 200 + i * 300; up = seg(p, .05 + i * .06, .3 + i * .06)
        pose = pose_sit(t) if up < .5 else pose_idle(t + i)
        if i == 4 and p > .6: pose["arms"] = [(1.4, 1.6), (1.3, 1.5)]
        stick(c, x if not (i == 4 and p > .6) else x + 40 * seg(p, .6, .7), G + (20 if up < .5 else 0), 260, pose, face=-1 if i % 2 else 1, kind="civ", look=math.sin(t + i) * .3, rim=(1, .85, .5))
    c.set_source_rgba(1, .85, .55, .12); c.paint(); vignette(c, .4)

def s57(c, u, D, t):
    p = u / D; dawn_sky(c, 1); skyline(c, 0, G + 100, "dawn")
    c.save(); zoom_at(c, 1.7, 960, 500); water_tower(c, t, top=430)
    stick(c, 900, 690, 220, pose_sit(t)); stick(c, 1030, 690, 130, pose_sit(t), kind="pip")
    c.restore(); glow(c, 1500, 820, 600, (1, .85, .5), .4); vignette(c, .4)

def s58(c, u, D, t):
    p = u / D; side_scene(c, u * 120, t, "day", lights=False)
    for i in range(8):
        x = ((i * 280 + u * (40 + i * 10)) % 2200) - 140
        stick(c, x, G, 150 + (i % 3) * 30, pose_walk(t * 5 + i), face=1, kind="civ")
    c.set_source_rgba(1, .85, .55, .1); c.paint(); vignette(c, .3)

def s59(c, u, D, t):
    p = u / D; dawn_sky(c, 1); skyline(c, 0, G + 100, "dawn")
    if p < .5:
        c.rectangle(0, 300, W, 500); rgb(c, INK); c.fill(); line(c, [(0, 560), (W, 560)], 40, (.2, .15, .1))
        radio(c, 960, 600, 2.6, t)
    else:
        c.save(); zoom_at(c, 2.2, 960, 560)
        stick(c, 900, 690, 220, pose_sit(t), look=.5 * seg(p, .5, .6)); stick(c, 1030, 690, 130, pose_sit(t), face=-1, kind="pip", look=.5 * seg(p, .55, .65))
        c.restore()
    vignette(c, .5)

def s60(c, u, D, t):
    p = u / D; k = seg(p, .4, .7)
    vgrad(c, 0, H, [(0, (.3, .3, .5)), (.6, (1, .75, .5)), (1, (1, .85, .6))])
    c.rectangle(0, 0, W * .35, 700); g = cairo.LinearGradient(0, 0, W * .4, 0); g.add_color_stop_rgba(0, 1, .1, .05, .6 * k * (math.sin(t * 7) > -.2)); g.add_color_stop_rgba(1, 1, .1, .05, 0); c.set_source(g); c.fill()
    c.save(); zoom_at(c, lerp(1.6, .7, ease(p)), 960, 700)
    skyline(c, 0, 820, "dawn"); c.rectangle(-2000, 820, 6000, 2000); rgb(c, (.3, .24, .3)); c.fill()
    c.restore()
    for i in range(10): rrect(c, 60 + i * 50, 640 - hsh(i) * 120, 40, 200, 4, (.25, .05, .08))
    vignette(c, .6)

def s61(c, u, D, t):
    roof_bg(c, t)
    glow(c, 960, 760, 320, GOLD, .5); stick(c, 960, 780, 200, pose_sit(t))
    glow(c, 1500, 150, 120, RED, .8 * (math.sin(t * 2) > 0))
    text(c, "LAST STICKMAN", 960, 160, 110, WHITE, 12); text(c, "SUBSCRIBE FOR EPISODE 2", 960, 1000, 64, YEL, 10)
    vignette(c, .7)

SCENES = {i: globals()[f"s{i}"] for i in range(1, 62)}
