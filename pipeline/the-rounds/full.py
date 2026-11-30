import cairo, math, random, subprocess, os, sys, json
from multiprocessing import Pool
import render as R
from render import (W, H, FPS, GOLD, RED, INK, PI, clamp, ease, lerp, seg, fade, P, STAND, CROUCH, SIT, KNEEL,
                    ARMSUP, WHISTLE, walk, run, mix, fig, td, glow, flame, brazier, vignette, vgrad, skyline,
                    purple_sky, arches, red_hall, text, counter, spotlight, arena_td, ACX, ACY, AR, CROWD, PILLARS)
R.caption = lambda *a, **k: None  # old baked captions off; subtitles replace them

OUT = "/home/claude/vid/full"
os.makedirs(OUT, exist_ok=True)
GREY = (0.45, 0.45, 0.5)
ALLY = (0.8, 0.75, 0.9)
CROWDRIM = (0.45, 0.38, 0.6)

# ---------- helpers ----------
def cam(c, z=1.0, fx=W / 2, fy=H / 2, rot=0.0, shake=0.0, t=0.0):
    c.translate(W / 2 + shake * math.sin(t * 47), H / 2 + shake * 0.7 * math.cos(t * 53))
    c.scale(z, z); c.rotate(rot); c.translate(-fx, -fy)

def flash(c, a):
    if a > 0: c.set_source_rgba(1, 1, 1, clamp(a)); c.paint()

def black(c, a=1.0):
    c.set_source_rgba(0, 0, 0, clamp(a)); c.paint()

def impact(c, t, times, a=0.7):
    for tt in times:
        if 0 <= t - tt < 2 / FPS: flash(c, a)

def grey_fig(c, x, gy, s, pose, d, face=1, rot=0.0):
    """grey-drain: d = seconds since elimination"""
    g = clamp(d / 0.35); a = 1 - clamp((d - 0.35) / 0.5)
    if a <= 0: return
    col = (lerp(INK[0], 0.48, g), lerp(INK[1], 0.48, g), lerp(INK[2], 0.52, g))
    fig(c, x, gy, s, pose, face=face, fill=col, alpha=a, eyes=None, rot=rot)

def bighead(c, cx, cy, r, rim=GOLD, ring=0.0, red=False, look=0.0, alpha=1.0, neck=True):
    c.save(); c.translate(-r * 0.035, -r * 0.035)
    c.set_source_rgba(*rim, 0.95 * alpha); c.arc(cx, cy, r + 3, 0, 2 * PI); c.fill(); c.restore()
    c.set_source_rgba(*INK, alpha); c.arc(cx, cy, r, 0, 2 * PI); c.fill()
    if neck: c.rectangle(cx - r * 0.16, cy + r * 0.9, r * 0.32, r * 1.4); c.fill()
    for ex in (cx - r * 0.27 + look * r * 0.15, cx + r * 0.27 + look * r * 0.15):
        ey = cy - r * 0.06
        if red:
            glow(c, ex, ey, r * 0.45, (1, 0.1, 0.1), 0.7 * alpha)
            c.set_source_rgba(1, 0.3, 0.25, alpha); c.arc(ex, ey, r * 0.09, 0, 2 * PI); c.fill()
            continue
        if ring > 0:
            glow(c, ex, ey, r * (0.15 + 0.2 * ring), (1, 0.1, 0.1), 0.6 * ring * alpha)
            c.set_source_rgba(1, 0.15, 0.12, ring * alpha); c.arc(ex, ey, r * (0.085 + 0.04 * ring), 0, 2 * PI); c.fill()
        c.set_source_rgba(1, 1, 1, alpha); c.arc(ex, ey, r * 0.07, 0, 2 * PI); c.fill()

def stone_bg(c, t, gy=560, red=0.0):
    vgrad(c, [(0, (0.09, 0.07, 0.13)), (1, (0.15, 0.12, 0.2))])
    c.set_source_rgba(0.2, 0.17, 0.27, 0.6); c.set_line_width(2)
    for j in range(0, gy, 46):
        c.move_to(0, j); c.line_to(W, j); c.stroke()
        for i in range(-1, 15):
            x = i * 96 + (48 if (j // 46) % 2 else 0)
            c.move_to(x, j); c.line_to(x, j + 46); c.stroke()
    if red: glow(c, W * 0.5, 200, 600, (0.8, 0.08, 0.1), 0.3 * red)
    c.set_source_rgb(0.12, 0.1, 0.16); c.rectangle(0, gy, W, H - gy); c.fill()

def door_view(c, t, count=100, lens=1.0, plate="ROUND 13", open_k=0.0, cracked=False, cglitch=False,
              speaker=0.0, braz=True):
    stone_bg(c, t, 620)
    if braz:
        brazier(c, 250, 620, 150, t, 1); brazier(c, 1030, 620, 150, t, 2)
    # lens tower
    c.set_source_rgb(0.08, 0.07, 0.1); c.rectangle(632, 40, 16, 120); c.fill()
    lx, ly = 640, 70
    if lens > 0 and not cracked:
        glow(c, lx, ly, 130, GOLD, 0.6 * lens)
        c.set_source_rgba(1, 0.9, 0.6, lens); c.arc(lx, ly, 28, 0, 2 * PI); c.fill()
    else:
        c.set_source_rgb(0.25, 0.22, 0.2); c.arc(lx, ly, 28, 0, 2 * PI); c.fill()
        if cracked:
            c.set_source_rgb(0.9, 0.85, 0.7); c.set_line_width(2)
            for k in range(7):
                a = k * 0.9 + 0.3; c.move_to(lx, ly); c.line_to(lx + 30 * math.cos(a), ly + 30 * math.sin(a)); c.stroke()
    # counter box
    c.set_source_rgb(0.05, 0.05, 0.07); c.rectangle(575, 150, 130, 62); c.fill()
    if cglitch:
        if int(t * 20) % 3: text(c, random.Random(int(t * 20)).choice(["4", "3", "#", "?!", "--"]), 640, 198, 40, GOLD, 0.8)
    elif count is not None:
        counter(c, 640, 198, count, 42)
    # door frame + door
    c.set_source_rgb(0.07, 0.07, 0.09); c.rectangle(470, 225, 340, 395); c.fill()
    ow = 300 * open_k
    if open_k > 0:
        g = cairo.LinearGradient(0, 240, 0, 620)
        g.add_color_stop_rgb(0, 0.85, 0.7, 0.72); g.add_color_stop_rgb(1, 0.55, 0.5, 0.62)
        c.set_source(g); c.rectangle(490, 240, 300, 380); c.fill()
    c.set_source_rgb(0.17, 0.17, 0.21); c.rectangle(490 + ow, 240, 300 - ow * 0.999, 380); c.fill()
    if open_k < 0.95:
        c.set_source_rgba(1, 0.55, 0.2, 0.25); c.set_line_width(3); c.rectangle(490 + ow, 240, 300 - ow, 380); c.stroke()
        for i in range(4):
            for j in range(6):
                x = 510 + ow + i * ((260 - ow) / 3)
                c.set_source_rgb(0.3, 0.3, 0.35); c.arc(x, 260 + j * 68, 4, 0, 2 * PI); c.fill()
        c.set_source_rgb(0.02, 0.02, 0.02); c.rectangle(520 + ow, 395, max(0, 240 - ow), 12); c.fill()
        c.set_source_rgb(0.3, 0.28, 0.24); c.rectangle(565 + ow, 440, 150, 34); c.fill()
        if ow < 60: text(c, plate, 640 + ow, 465, 20, (0.95, 0.9, 0.8), 1.0)
    # speakers
    for sx in (360, 920):
        c.set_source_rgb(0.1, 0.1, 0.12); c.rectangle(sx - 20, 250, 40, 50); c.fill()
        if speaker > 0: glow(c, sx, 275, 60, (1, 0.5, 0.15), 0.6 * speaker)

def dust_floor(c):
    vgrad(c, [(0, (0.24, 0.21, 0.27)), (1, (0.18, 0.16, 0.22))])
    rr = random.Random(11)
    for i in range(500):
        c.set_source_rgba(0.1, 0.09, 0.12, 0.25); c.arc(rr.uniform(0, W), rr.uniform(0, H), rr.uniform(1, 3), 0, 2 * PI); c.fill()

def low_wall(c, x0, x1, gy, h=90):
    c.set_source_rgb(0.2, 0.18, 0.26); c.rectangle(x0, gy - h, x1 - x0, h); c.fill()
    c.set_source_rgba(0.35, 0.32, 0.42, 0.7); c.set_line_width(2)
    for j in range(int(gy - h), int(gy), 22): c.move_to(x0, j); c.line_to(x1, j); c.stroke()
    c.set_source_rgba(1, 0.5, 0.2, 0.25); c.rectangle(x0, gy - h, x1 - x0, 3); c.fill()

def fire_line(c, x0, x1, gy, k, t):
    n = int((x1 - x0) / 24)
    for i in range(n):
        flame(c, x0 + i * 24, gy, 24 * k * (1 + 0.3 * math.sin(i * 2.1)), t, i)

SMOKE = [(random.Random(i).uniform(0, W), random.Random(i + 50).uniform(100, 650), random.Random(i + 99).uniform(90, 220)) for i in range(30)]
def smoke(c, t, k, drift=10):
    for (x, y, r) in SMOKE:
        glow(c, (x + t * drift + math.sin(t * 0.5 + x) * 30) % (W + 200) - 100, y, r * (0.6 + 0.6 * k), (0.55, 0.52, 0.6), 0.35 * k)

def timer_text(v): return f"0:{max(0, int(v)):02d}"

# ---------- crowds ----------
CR = random.Random(5)
SIDE = [dict(x=CR.uniform(-100, W + 100), s=CR.uniform(100, 135), ph=CR.uniform(0, 6), face=CR.choice([-1, 1]),
             sp=CR.uniform(0.7, 1.3)) for _ in range(40)]

def side_crowd(c, t, gy, n=14, mode="mill", focus=None, off=0, rim=CROWDRIM, scale=1.0, alpha=1.0):
    for i, p in enumerate(SIDE[:n]):
        x = (p["x"] - off) % (W + 300) - 150
        if mode == "mill":
            x += 18 * math.sin(t * 0.6 * p["sp"] + p["ph"]); pose = P(lean=0.03 * math.sin(t + p["ph"]))
            face = p["face"]
        elif mode == "run":
            x = (p["x"] - off - t * 220 * p["sp"]) % (W + 300) - 150; pose = run(t * 11 * p["sp"] + p["ph"]); face = -1
        elif mode == "lookup":
            x += 5 * math.sin(t + p["ph"]); pose = P(lean=-0.25, a1=(0.3, 0.2), a2=(-0.2, 0.2)); face = p["face"]
        fig(c, x, gy, p["s"] * scale, pose, face=face, rim=rim, rimw=0.6, alpha=alpha, eyes=None)

# ================= SCENE 1 =================
def sh1_1(c, t):
    black(c)
    if t > 0.9:
        a = 0.22 * (1 + 0.8 * max(0, 1 - (t - 0.9) * 4))
        spotlight(c, 640, 520, 0, 30, 130, a)
        fig(c, 600, 514, 150, P(a1=(0.4, 0.5), a2=(0.2, 0.4)), rim=GOLD, eyes=None, rot=-PI / 2 * 0.98, whistle=True)
        if 2.3 < t < 2.6: pass
    vignette(c, 0.85)

def sh1_2(c, t):
    black(c); c.save(); cam(c, 1.7, 620, 450)
    spotlight(c, 640, 520, 0, 30, 130, 0.22)
    k = seg(t, 1.0, 4.5)
    base = P(a1=(0.4, 0.5), a2=(0.2, 0.4))
    pose = mix(base, SIT, k)
    if t > 4.6: pose = mix(SIT, P(lean=0.1, l1=(1.5, 1.4), l2=(1.4, 1.6), a1=(0.9, 1.9), a2=(-0.2, 0.3)), seg(t, 4.6, 5.4))
    fig(c, 640 - 40 * (1 - k), 520 - 6 * (1 - k), 150, pose, rim=GOLD, eyes="white" if t > 0.8 else None,
        rot=lerp(-PI / 2 * 0.98, 0, k), whistle=True)
    c.restore(); vignette(c, 0.85)

def sh1_3(c, t):
    z = lerp(4.0, 1.5, ease(t / 8))
    c.save(); cam(c, z, ACX, ACY + 40)
    arena_td(c, t, dark=0.8)
    for i, p in enumerate(CROWD):
        d = math.hypot(p["x"] - ACX, p["y"] - ACY) / AR
        a = seg(t, 1 + d * 5, 2 + d * 5)
        if a > 0: td(c, p["x"], p["y"], 5.5, p["ang"] + (1 - a) * 2, t * 2 + p["ph"], rim=CROWDRIM, alpha=a)
    glow(c, ACX, ACY + 40, 55, GOLD, 0.6); td(c, ACX, ACY + 40, 6, -PI / 2, 0, rim=GOLD)
    c.restore(); vignette(c, 0.8)

def sh1_4(c, t):
    c.save(); cam(c, 1.25, ACX, ACY, rot=lerp(0, 0.26, t / 10))
    arena_td(c, t, dark=0.5)
    for p in CROWD:
        td(c, p["x"] + math.sin(t * 2 + p["ph"]) * 3, p["y"], 5.5, p["ang"] + math.sin(t + p["ph"]) * 0.6, t * 3 + p["ph"], rim=CROWDRIM)
    glow(c, ACX, ACY + 40, 55, GOLD, 0.6); td(c, ACX, ACY + 40, 6, -PI / 2, 0, rim=GOLD)
    c.restore(); vignette(c, 0.8)

def sh1_5(c, t):
    c.save(); cam(c, lerp(1.0, 1.6, ease(t / 8)), 640, 280)
    door_view(c, t, count=100 if t > 3.0 else None)
    c.restore(); vignette(c, 0.7)

def sh1_6(c, t):
    black(c)
    if t < 3.2 and int(t * 4) % 2 == 0 or t < 1:
        counter(c, W / 2, 430, 100, 260)
    vignette(c, 0.6)

# ================= SCENE 2 =================
def sh2_1(c, t):
    c.save(); cam(c, 1.15, ACX, ACY)
    arena_td(c, t, 0.3)
    for p in CROWD:
        td(c, p["x"], p["y"], 5.5, -PI / 2 + math.sin(p["ph"]) * 0.3, 0, rim=CROWDRIM)
    for (px, py) in PILLARS:
        glow(c, px, py, 40, (1, 0.55, 0.15), 0.5 * (0.5 + 0.5 * math.sin(t * 9)))
    glow(c, ACX, ACY + 40, 55, GOLD, 0.6); td(c, ACX, ACY + 40, 6, -PI / 2, 0, rim=GOLD)
    counter(c, ACX, ACY - AR - 34, 100, 26)
    c.restore(); vignette(c, 0.8)

def sh2_2(c, t):
    red_hall(c, t)
    off = lerp(-200, 1100, t / 14)
    for i in range(12):
        x = 140 + i * 160 - off
        if -120 < x < W + 120:
            fig(c, x, 620, 280, P(lean=0.05, a1=(0.05, 0.05), a2=(-0.05, 0.05)), face=-1, rim=RED, eyes="red",
                number=i + 1, rimw=0.7)
    vignette(c, 0.75)

def sh2_3(c, t):
    c.save(); cam(c, lerp(2.6, 3.4, t / 4), 640, 455, shake=1.5, t=t)
    door_view(c, t, count=100); c.restore(); vignette(c, 0.7)

def ash_mid(c, t, ring=0.0, look=0.0, bg="sky"):
    if bg == "sky": purple_sky(c, t, 600)
    c.save(); cam(c, 1.9, 640, 430)
    spotlight(c, 640, 600, 0, 30, 110, 0.2)
    fig(c, 640, 600, 190, P(lean=-0.15 + 0.05 * math.sin(t), a1=(0.5, 0.9), a2=(-0.1, 0.3)), rim=GOLD,
        eyes=(1, 1 - 0.8 * ring, 1 - 0.8 * ring) if ring else "white", whistle=True, face=1)
    c.restore()

def sh2_4(c, t):
    ash_mid(c, t); vignette(c, 0.7)

def crowd_groups(c, t, gy, tv, flee=0.0):
    purple_sky(c, t, gy)
    groups = [(140, 4), (420, 5), (760, 4), (1080, 5)]
    k = 0
    for gx, n in groups:
        for j in range(n):
            p = SIDE[k]; k += 1
            x = gx + (j - n / 2) * 42 + 6 * math.sin(t * 1.3 + p["ph"])
            face = 1 if x < gx else -1
            fig(c, x, gy, p["s"], P(lean=0.12, a1=(0.6, 1.6), a2=(0.3, 1.8)), face=face, rim=CROWDRIM, rimw=0.6, eyes=None)
    counter(c, W / 2, 140, timer_text(tv), 64, (1, 0.2, 0.2))

def sh2_5(c, t):
    crowd_groups(c, t, 600, 60 - t * 1.0); vignette(c, 0.7)

def sh2_6(c, t):
    off = t * 60
    purple_sky(c, t, 600)
    for gx, face in [(900, -1), (1250, -1), (1600, -1)]:
        for j in range(4):
            p = SIDE[j + 10]
            fig(c, gx + j * 45 - off, 600, p["s"], P(lean=0.15, a1=(1.2, 0.4), a2=(1.0, 0.6)), face=face, rim=CROWDRIM, rimw=0.6, eyes=None)
    ax = 520 - t * 15
    spotlight(c, ax, 600, 0, 26, 100, 0.2)
    fig(c, ax, 600, 160, mix(walk(-t * 5, 0.25), P(lean=-0.15, a1=(1.6, -0.3), a2=(1.3, -0.2)), 0.6), face=1, rim=GOLD, whistle=True)
    counter(c, W / 2, 140, timer_text(42 - t * 4.2), 64, (1, 0.2, 0.2))
    vignette(c, 0.7)

def sh2_7(c, t):
    crowd_groups(c, t, 600, 3 - t)
    if t > 2.6: black(c)
    vignette(c, 0.7)

# ================= SCENE 3 =================
def td_chaos(c, t, t0=0.0, dead_cap=None, follow=False, z=1.0):
    tt = t + t0
    ax = ACX + 120 * math.sin(tt * 0.7) - 60; ay = ACY + 60 + 60 * math.cos(tt * 0.9)
    c.save()
    if follow: cam(c, z, ax, ay, shake=3, t=tt)
    else: cam(c, z, ACX, ACY, shake=3 * (1 - seg(tt, 5, 8)), t=tt)
    arena_td(c, tt, dark=1.0)
    dead = 0
    for p in CROWD:
        pull = seg(tt, 0, 2)
        x = p["x"] + (ACX - p["x"]) * 0.25 * pull + p["vx"] * 25 * math.sin(tt * 1.5 + p["ph"])
        y = p["y"] + (ACY - p["y"]) * 0.25 * pull + p["vy"] * 25 * math.cos(tt * 1.3 + p["ph"])
        die = p["die"] if dead_cap is None or p["die"] < 99 else 99
        d = tt - die
        if d > 0:
            dead += 1
            a = 1 - clamp((d - 0.3) / 0.6)
            if a > 0:
                g = clamp(d / 0.3)
                td(c, x, y, 5.5, p["ang"], 0, fill=(lerp(0.03, 0.48, g), lerp(0.03, 0.48, g), lerp(0.04, 0.52, g)), alpha=a)
        else:
            td(c, x, y, 5.5, p["ang"] + tt * 3 * p["vx"], tt * 12 + p["ph"], rim=CROWDRIM)
    glow(c, ax, ay, 50, GOLD, 0.5); td(c, ax, ay, 6, tt * 1.2, tt * 14, rim=GOLD)
    c.restore()
    return dead

def sh3_1(c, t):
    td_chaos(c, t, 0, z=1.1); impact(c, t, [0.1, 1.4, 3.2]); vignette(c, 0.8)

def sh3_2(c, t):
    td_chaos(c, t, 2.0, follow=True, z=2.4); vignette(c, 0.8)

def sh3_3(c, t):
    purple_sky(c, t, 600)
    c.save(); cam(c, 1.15, 640, 420)
    bx = lerp(1300, 200, t / 8)
    for i in range(5):
        hx = 1000 - i * 140
        if bx > hx + 40:
            fig(c, hx, 600, 125, P(lean=0.05), face=1, rim=CROWDRIM, rimw=0.6, eyes=None)
        else:
            d = (hx + 40 - bx) / 220
            fx, fy = hx - d * 260, 600 - 180 * math.sin(clamp(d) * PI) * (1 if d < 1 else 0)
            rot = -d * 4
            if i in (1, 3) and d > 0.7:
                grey_fig(c, hx - 230, 600, 125, P(), (d - 0.7) * 2, rot=-PI / 2 * 0.97)
            elif d < 1.2:
                fig(c, fx, fy, 125, P(a1=(2.4, 0.2), a2=(2.0, 0.3)), face=1, rim=CROWDRIM, rimw=0.6, rot=rot, eyes=None)
    fig(c, bx, 600, 230, run(t * 9), face=-1, wmul=2.1, hmul=1.15, rim=(0.6, 0.5, 0.7), rimw=0.8)
    c.restore()
    impact(c, t, [1.4, 2.5, 3.6, 4.7, 5.8])
    vignette(c, 0.75)

def sh3_4(c, t):
    purple_sky(c, t, 600); c.save(); cam(c, 1.8, 640, 480)
    c.set_source_rgb(0.55, 0.55, 0.6); c.rectangle(700, 220, 70, 380); c.fill()
    for i, x in enumerate((560, 660)):
        d = max(0, (t - 0.8) * 0.5) if t > 0.8 else 0
        if t < 0.8: fig(c, x, 600, 130, P(a1=(2.4, 0.2), a2=(2.0, 0.3)), rot=-0.5 - i * 0.3, rim=CROWDRIM, eyes=None)
        else: grey_fig(c, x, 600, 130, P(a1=(2.4, 0.2), a2=(2.0, 0.3)), d * 1.4, rot=-0.5 - i * 0.3)
    c.restore(); vignette(c, 0.8)

def sh3_5(c, t):
    black(c)
    c.save(); c.rectangle(560, 0, W - 560, H); c.clip()
    c.translate(320, 0); td_chaos(c, t, 3.5, z=1.0); c.restore()
    c.set_source_rgb(0.03, 0.03, 0.05); c.rectangle(0, 0, 560, H); c.fill()
    v = int(lerp(88, 71, seg(t, 0.5, 9.5)))
    counter(c, 280, 400, v, 160)
    vignette(c, 0.6)

def pillar_side(c, x=560):
    c.set_source_rgb(0.62, 0.64, 0.66); c.rectangle(x, 40, 60, 500); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(x + 40, 40, 20, 500); c.fill()

def sh3_6(c, t):
    arches(c, t, 540)
    side_crowd(c, t, 540, 6, "run", alpha=0.45, scale=0.7)
    pillar_side(c)
    pull = seg(t, 3.0, 3.6)
    ax = lerp(1200, 680, seg(t, 0, 3.0)) if t < 3.0 else lerp(680, 470, pull)
    ap = run(t * 11) if t < 3.0 else mix(run(0), CROUCH, pull)
    fig(c, ax, 540, 150, ap, face=-1 if t < 3.6 else 1, rim=GOLD, whistle=True)
    rk = mix(CROUCH, P(lean=0.4, a1=(1.4, 0.0), a2=(1.2, 0.1), l1=(1.0, 1.8), l2=(0.8, 1.6)), seg(t, 2.6, 3.0) * (1 - seg(t, 4, 4.5)))
    if t > 5.5: rk = mix(CROUCH, P(lean=0.2, a1=(1.6, 0.0), a2=(0.2, 0.3), l1=(1.0, 1.8), l2=(0.8, 1.6)), 0.5 + 0.5 * math.sin(t * 8))
    fig(c, 380, 540, 100, rk, face=1, rim=ALLY, glasses=True, rimw=0.7)
    spotlight(c, ax, 540, 0, 18, 60, 0.1)
    impact(c, t, [3.0])
    vignette(c, 0.75)

def sh3_7(c, t):
    arches(c, t, 540, t * 30)
    side_crowd(c, t, 540, 6, "run", alpha=0.4, scale=0.7)
    crawl = P(lean=1.1, l1=(1.4, 1.9), l2=(0.6, 1.7), a1=(1.7, 0.2), a2=(1.2, 0.3))
    cr2 = P(lean=1.1, l1=(0.8, 1.7), l2=(1.4, 1.9), a1=(1.2, 0.3), a2=(1.7, 0.2))
    k = 0.5 + 0.5 * math.sin(t * 6)
    fig(c, 700 - t * 25, 540, 150, mix(crawl, cr2, k), face=-1, rim=GOLD, whistle=True)
    fig(c, 560 - t * 25, 540, 100, mix(cr2, crawl, k), face=-1, rim=ALLY, glasses=True, rimw=0.7)
    spotlight(c, 700 - t * 25, 540, 0, 18, 60, 0.1)
    vignette(c, 0.75)

def sh3_8(c, t):
    vgrad(c, [(0, (0.08, 0.04, 0.08)), (1, (0.2, 0.08, 0.12))])
    c.save(); cam(c, lerp(1.0, 1.3, t / 6), 640, 360)
    c.set_source_rgb(*INK); c.set_line_cap(cairo.LINE_CAP_ROUND)
    tr = 3 * math.sin(t * 40)
    c.set_line_width(110); c.move_to(-50, 700); c.line_to(560 + tr, 380); c.stroke()
    c.set_source_rgba(0.6, 0.5, 0.7, 0.8); c.set_line_width(4); c.move_to(-50, 640); c.line_to(530 + tr, 335); c.stroke()
    c.set_source_rgb(*INK); c.arc(600 + tr, 360, 85, 0, 2 * PI); c.fill()
    c.restore(); vignette(c, 0.8)

def sh3_9(c, t):
    black(c)
    if t < 1.5: counter(c, W / 2, 420, 64, 200)
    else:
        a = math.sin((t - 1.5) * 6) * 0.5
        c.save(); c.translate(640, 200); c.rotate(a)
        c.set_source_rgb(0.78, 0.63, 0.42); c.set_line_width(3); c.move_to(0, 0); c.line_to(0, 220); c.stroke()
        c.rectangle(-14, 220, 28, 60); c.fill(); c.restore()
    vignette(c, 0.6)

# ================= SCENE 4 =================
def sh4_1(c, t):
    dust_floor(c)
    k = seg(t, 0.5, 9.0)
    c.set_source_rgba(0.08, 0.07, 0.1, 0.9); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.arc(640, 360, 230, -PI / 2, -PI / 2 + 2 * PI * clamp(k * 2)); c.stroke()
    for i, (px, py) in enumerate(PILLARS):
        if k > 0.5 + i * 0.06:
            c.rectangle(640 + (px - ACX) * 0.75 - 10, 360 + (py - ACY) * 0.75 - 10, 20, 20); c.stroke()
    if k > 0.9:
        c.rectangle(615, 105, 50, 20); c.stroke()
    ang = -PI / 2 + 2 * PI * clamp(k * 2) if k < 0.5 else 0
    fx = 640 + 230 * math.cos(ang) if k < 0.5 else 640 + (PILLARS[min(5, int((k - 0.5) / 0.06))][0] - ACX) * 0.75
    fy = 360 + 230 * math.sin(ang) if k < 0.5 else 360 + (PILLARS[min(5, int((k - 0.5) / 0.06))][1] - ACY) * 0.75
    c.set_source_rgb(*INK); c.set_line_width(30); c.move_to(fx, fy); c.line_to(fx + 300, fy + 500); c.stroke()
    vignette(c, 0.8)

def rook_ash_two(c, t, count_fingers=True, push=0.0, ash_pose=CROUCH):
    arches(c, t, 540)
    pillar_side(c)
    c.save(); cam(c, lerp(1.4, 1.9, push), 450, 440)
    spotlight(c, 480, 540, 0, 18, 70, 0.12)
    fig(c, 480, 540, 150, ash_pose, face=-1, rim=GOLD, whistle=True)
    fing = 0.5 + 0.5 * math.sin(t * 5) if count_fingers else 0
    rk = P(lean=0.1, a1=(1.5 + 0.4 * fing, 0.6), a2=(1.2, 0.4), l1=(1.0, 1.8), l2=(0.8, 1.6))
    fig(c, 380, 540, 100, rk, face=1, rim=ALLY, glasses=True, rimw=0.7)
    c.restore()

def sh4_2(c, t):
    rook_ash_two(c, t, True, seg(t, 6, 12)); vignette(c, 0.75)

def sh4_3(c, t):
    arches(c, t, 540)
    my = lerp(-200, 540, seg(t, 0.3, 1.2))
    p = ARMSUP if t < 1.0 else mix(CROUCH, P(lean=0, a1=(0.4, 1.6), a2=(-0.4, 1.8)), seg(t, 2, 3))
    fig(c, 640, my, 160, p, face=-1, rim=ALLY, ponytail=True, rimw=0.7)
    fig(c, 400, 540, 150, CROUCH, face=1, rim=GOLD, whistle=True)
    fig(c, 300, 540, 100, CROUCH, face=1, rim=ALLY, glasses=True, rimw=0.7)
    if 1.15 < t < 1.6:
        c.set_source_rgba(0.6, 0.55, 0.65, 0.5 * (1.6 - t) / 0.45)
        c.arc(640, 540, 60 * (t - 1.1) * 3, PI, 2 * PI); c.fill()
    vignette(c, 0.75)

def sh4_4(c, t):
    purple_sky(c, t, 600)
    side_crowd(c, t, 470, 8, "run", scale=0.7, alpha=0.8)
    low_wall(c, 250, 1030, 560, 150)
    for x, extra in ((450, dict(rim=GOLD, whistle=True)), (560, dict(rim=ALLY, ponytail=True, rimw=0.7)),
                     (360, dict(rim=ALLY, glasses=True, rimw=0.7))):
        fig(c, x, 560, 150 if x != 360 else 100, CROUCH, face=1, **extra)
    vignette(c, 0.75)

def sh4_5(c, t):
    vgrad(c, [(0, (0.3, 0.3, 0.32)), (1, (0.18, 0.18, 0.2))])
    c.set_source_rgb(0.22, 0.22, 0.24); c.rectangle(560, 200, 200, 360); c.fill()
    c.set_source_rgb(0.4, 0.4, 0.42); c.rectangle(560, 560, 200, 20); c.fill()
    c.set_source_rgb(0.36, 0.36, 0.38); c.rectangle(820, 280, 80, 80); c.fill()
    c.set_source_rgb(0.26, 0.26, 0.28); c.rectangle(0, 580, W, 140); c.fill()
    wave = math.sin(t * 7) * 0.7
    fig(c, 660, 580, 170, P(a1=(2.4 + wave, 0.4), a2=(-0.1, 0.2)), face=1, fill=(0.08, 0.08, 0.09), rim=(0.7, 0.7, 0.72), whistle=True, rimw=0.5)
    rr = random.Random(int(t * 12))
    for i in range(140):
        c.set_source_rgba(1, 1, 1, 0.05); c.rectangle(rr.uniform(0, W), rr.uniform(0, H), 2, 2); c.fill()
    g = cairo.RadialGradient(W / 2, H / 2, 200, W / 2, H / 2, 720)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.95); c.set_source(g); c.paint()

def drag_scene(c, t, dur, num=12):
    arches(c, t, 540, 60)
    c.set_source_rgb(0.02, 0.02, 0.02); c.rectangle(1100, 430, 90, 110); c.fill()
    glow(c, 1145, 480, 90, (0.8, 0.1, 0.1), 0.3)
    wx = lerp(250, 1110, t / dur)
    fig(c, wx, 540, 210, walk(t * 4, 0.3), face=1, rim=RED, eyes="red", number=num, rimw=0.7)
    fig(c, wx - 220, 535, 150, P(a1=(PI, 0), a2=(PI - 0.2, 0)), face=1, fill=(0.42, 0.42, 0.46), eyes=None,
        rot=PI / 2 * 0.97, alpha=0.8)
    low_wall(c, 0, 220, 600, 150)
    vignette(c, 0.75)

def sh4_6(c, t): drag_scene(c, t, 10, 12)

def sh4_7(c, t):
    purple_sky(c, t, 600)
    side_crowd(c, t, 600, 16, "lookup")
    c.save(); c.translate(0, lerp(0, 120, seg(t, 0, 6)))
    glow(c, 640, -40, 260, GOLD, 0.35); c.restore()
    vignette(c, 0.75)

# ================= SCENE 5 =================
def sh5_1(c, t):
    c.save(); cam(c, 1.7, ACX, ACY + 20)
    arena_td(c, t, 1.0)
    ax, ay = ACX - 20, ACY + 30
    for i in range(20):
        lane = i % 3; ang = [-PI / 2, PI / 6, 5 * PI / 6][lane]
        dist = lerp(260, 70, seg(t, 0, 8)) + (i // 3) * 16
        x = ax + dist * math.cos(ang + (i % 5 - 2) * 0.08); y = ay + dist * math.sin(ang + (i % 5 - 2) * 0.08)
        td(c, x, y, 5.5, ang + PI, t * 10 + i, rim=CROWDRIM)
    glow(c, ax, ay, 50, GOLD, 0.55); td(c, ax, ay, 6, PI / 2, 0, rim=GOLD)
    c.restore(); vignette(c, 0.8)

def sh5_2(c, t):
    purple_sky(c, t, 600)
    off = t * 300
    fig(c, 640, 600, 160, run(t * 13), face=1, rim=ALLY, ponytail=True, rimw=0.7)
    for (bx, bw, bh, r) in R.SKY[:6]: pass
    c.set_source_rgba(0.2, 0.18, 0.28, 0.6)
    for i in range(6):
        x = (i * 260 - off) % (W + 260) - 130
        c.rectangle(x, 560, 30, 40); c.fill()
    fig(c, 200 - t * 30, 600, 150, P(a1=(1.4, 0.3), a2=(1.2, 0.3)), face=1, rim=GOLD, whistle=True, alpha=0.9)
    vignette(c, 0.75)

def sh5_3(c, t):
    purple_sky(c, t, 600)
    c.save(); cam(c, 1.35, 640, 450)
    beats = [0.8, 2.2, 3.6, 5.0, 6.4, 7.8, 9.2, 10.6]
    att = [(800, 0.0), (900, 1.0), (470, 2.0)]
    for i, (hx, ph) in enumerate(att):
        lunge = 0.5 + 0.5 * math.sin(t * 2.2 + ph)
        x = hx + (-60 if hx > 640 else 60) * lunge
        down = any(0 < t - b < 1.0 and (j % 3) == i for j, b in enumerate(beats))
        p = P(lean=0.4, a1=(1.6, 0.2), a2=(1.0, 0.5), l1=(0.6, 0.4), l2=(-0.4, 0.2)) if not down else KNEEL
        fig(c, x, 600, 140, p, face=-1 if hx > 640 else 1, rim=CROWDRIM, rimw=0.6, eyes=None)
    sw = math.sin(t * 4.4)
    ap = P(lean=0.2, a1=(1.4 + 0.6 * sw, 0.4), a2=(0.9 - 0.5 * sw, 0.6), l1=(0.5, 0.4), l2=(-0.5, 0.3))
    face = 1 if math.sin(t * 2.2) > -0.3 else -1
    fig(c, 640, 600, 160, ap, face=face, rim=GOLD, whistle=True)
    c.set_source_rgb(0.32, 0.32, 0.36); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(640 + face * 30, 520); c.line_to(640 + face * (100 + 30 * sw), 470 + 40 * sw); c.stroke()
    c.restore()
    impact(c, t, beats)
    vignette(c, 0.75)

def sh5_4(c, t):
    purple_sky(c, t, 600)
    low_wall(c, 100, 500, 600, 220)
    th = math.sin(t * 3)
    fig(c, 300, 380, 110, P(a1=(2.6 * (0.5 + 0.5 * th), 0.3), a2=(0.2, 0.3)), face=1, rim=ALLY, glasses=True, rimw=0.7)
    for k in range(4):
        tt = (t - k * 1.4)
        if 0 < tt < 1.4:
            x = 330 + tt * 600; y = 330 - 300 * tt + 330 * tt * tt
            c.set_source_rgb(0.4, 0.38, 0.45); c.arc(x, y, 11, 0, 2 * PI); c.fill()
    side_crowd(c, t, 600, 5, "mill", off=-500, scale=1.0)
    vignette(c, 0.75)

def sh5_5(c, t):
    purple_sky(c, t, 600); c.save(); cam(c, 1.5, 640, 470)
    tip = seg(t, 1.0, 5.0)
    c.save(); c.translate(640, 600); c.rotate(tip * PI / 2.2); brazier(c, 0, 0, 160, t, 1, lit=tip < 0.6); c.restore()
    if tip > 0.4:
        for i in range(18):
            k = seg(t, 2.6 + i * 0.05, 4.8)
            c.set_source_rgb(1, 0.5 + 0.3 * math.sin(i), 0.1)
            c.arc(660 + i * 14 * k + 30 * k, 520 + 80 * k * k - 40 * k * math.sin(i), 5, 0, 2 * PI); c.fill()
    fig(c, 520, 600, 160, mix(STAND, P(lean=0.5, a1=(1.5, 0.1), a2=(1.3, 0.2), l1=(0.7, 0.3), l2=(-0.5, 0.2)), seg(t, 0, 1.2)), face=1, rim=GOLD, whistle=True)
    c.restore(); vignette(c, 0.75)

def sh5_6(c, t):
    c.save(); cam(c, 1.8, ACX, ACY)
    arena_td(c, t, 1.0)
    k = seg(t, 0, 1.2)
    for i in range(24):
        x = ACX - 140 + i * 12; y = ACY + 30 * math.sin(i * 0.5)
        glow(c, x, y, 26 * k, (1, 0.45, 0.1), 0.6)
        c.set_source_rgb(1, 0.6 + 0.3 * math.sin(t * 10 + i), 0.15); c.arc(x, y, 4 * k + 1, 0, 2 * PI); c.fill()
    for i in range(12):
        td(c, ACX - 100 + i * 18, ACY - 60 - (i % 2) * 14, 5.5, PI / 2, t * 3 + i, rim=CROWDRIM)
    glow(c, ACX + 10, ACY + 70, 45, GOLD, 0.55); td(c, ACX + 10, ACY + 70, 6, -PI / 2, 0, rim=GOLD)
    c.restore(); impact(c, t, [0.05]); vignette(c, 0.8)

def sh5_7(c, t):
    stone_bg(c, t, 600)
    fire_line(c, 760, 1100, 600, 0.8, t)
    side_crowd(c, t, 600, 6, "mill", off=-1100, scale=1.0)
    c.save(); cam(c, lerp(1.0, 1.25, t / 10), 400, 420, shake=2, t=t)
    fig(c, 300, 600, 160, P(lean=-0.1, a1=(1.5, -0.4), a2=(1.2, 0.2)), face=1, rim=GOLD, whistle=True)
    fig(c, 200, 600, 100, P(lean=-0.2, a1=(0.4, 1.5), a2=(0.2, 1.6)), face=1, rim=ALLY, glasses=True, rimw=0.7)
    for i in range(4):
        x = lerp(700, 470 + i * 60, seg(t, 0, 6))
        fig(c, x, 600, 140, walk(t * 4 + i, 0.3, 0.2), face=-1, rim=CROWDRIM, rimw=0.6, eyes=None)
    c.restore()
    counter(c, 1180, 70, 41, 32)
    vignette(c, 0.75)

def sh5_8(c, t):
    stone_bg(c, t, 600)
    fire_line(c, 380, 820, 600, 0.9, t)
    my = lerp(-200, 600, seg(t, 0.2, 1.0))
    drag = seg(t, 2.5, 8.5)
    mx = lerp(240, 1100, drag)
    pm = ARMSUP if t < 0.9 else (CROUCH if t < 2.5 else run(t * 10))
    fig(c, mx if t > 2.5 else 240, my, 160, pm, face=1, rim=ALLY, ponytail=True, rimw=0.7)
    if t > 2.5:
        fig(c, mx - 90, 600, 155, run(t * 10 + 1), face=1, rim=GOLD, whistle=True)
        fig(c, mx - 170, 600, 100, run(t * 12 + 2), face=1, rim=ALLY, glasses=True, rimw=0.7)
    else:
        fig(c, 160, 600, 155, P(lean=-0.1, a1=(1.5, -0.4), a2=(1.2, 0.2)), face=1, rim=GOLD, whistle=True)
        fig(c, 80, 600, 100, P(lean=-0.2, a1=(0.4, 1.5), a2=(0.2, 1.6)), face=1, rim=ALLY, glasses=True, rimw=0.7)
    fire_line(c, 560, 640, 600, 0.3 + 0.6 * (1 - seg(t, 2.5, 4)), t)
    vignette(c, 0.75)

def sh5_9(c, t):
    stone_bg(c, t, 600); fire_line(c, 300, 980, 600, 0.6, t)
    smoke(c, t, seg(t, 0, 4) * 2)
    vignette(c, 0.75)

# ================= SCENE 6 =================
def corner(c, t, ash_x=470, ring=0.0, beam=True):
    arches(c, t, 540)
    c.set_source_rgb(0.2, 0.2, 0.24)
    c.move_to(700, 540); c.line_to(700, 320); c.line_to(740, 300); c.line_to(760, 360); c.line_to(800, 340); c.line_to(820, 540); c.fill()
    if beam: spotlight(c, 470, 540, 0, 22, 90, 0.14)

def sh6_1(c, t):
    corner(c, t)
    h = math.sin(t * 5) * 0.08
    fig(c, 470, 540, 150, mix(SIT, P(lean=0.2 + h, l1=(1.5, 1.4), l2=(1.4, 1.6), a1=(0.6, 0.8), a2=(0.3, 0.9)), 0.6), face=1, rim=GOLD, whistle=True)
    fig(c, 370, 540, 100, mix(SIT, CROUCH, 0.5 + h), face=1, rim=ALLY, glasses=True, rimw=0.7)
    fig(c, 600, 540, 155, P(lean=-0.05, a1=(0.6, 1.6), a2=(0.4, 1.8)), face=-1, rim=ALLY, ponytail=True, rimw=0.7)
    vignette(c, 0.75)

def sh6_2(c, t):
    black(c); vgrad(c, [(0, (0.06, 0.05, 0.08)), (1, (0.1, 0.08, 0.12))])
    c.save(); cam(c, 1.0, 640 + t * 20, 360)
    spotlight(c, 640, 720, 0, 60, 220, 0.25)
    for i in range(7):
        y = (i * 110 + t * 40) % 760 - 20
        c.set_source_rgba(0.05, 0.04, 0.07, 0.75); c.rectangle(300, y, 700, 40 + 20 * math.sin(i + t)); c.fill()
    smoke(c, t, 1.0, 40)
    c.restore(); vignette(c, 0.75)

def sh6_3(c, t):
    red_hall(c, t)
    on = not (int(t * 6) % 3 == 0 and 1 < t < 5)
    bighead(c, 640, 330, 200, rim=RED, red=on, neck=True)
    if not on:
        for ex in (640 - 54, 640 + 54): c.set_source_rgb(0.2, 0.05, 0.05); c.arc(ex, 318, 14, 0, 2 * PI); c.fill()
    vignette(c, 0.75)

def sh6_4(c, t):
    black(c); vgrad(c, [(0, (0.05, 0.04, 0.06)), (1, (0.12, 0.1, 0.14))])
    c.save(); cam(c, lerp(1.0, 1.2, t / 10), 640, 360)
    for gx in (440, 840):
        c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(18); c.arc(gx, 360, 180, 0, 2 * PI); c.stroke()
        c.save(); c.arc(gx, 360, 171, 0, 2 * PI); c.clip()
        vgrad(c, [(0, (0.3, 0.24, 0.12)), (1, (0.12, 0.09, 0.05))])
        bighead(c, gx, 400, 110, rim=GOLD, ring=seg(t, 2, 6) * 0.3)
        c.restore()
    c.restore(); vignette(c, 0.8)

def sh6_5(c, t):
    vgrad(c, [(0, (0.05, 0.04, 0.07)), (1, (0.1, 0.08, 0.12))])
    c.set_source_rgba(*GOLD, 0.2); c.rectangle(0, 0, 640, H); c.fill()
    x = lerp(470, 820, seg(t, 3, 6))
    lit = x < 640
    bighead(c, x, 330, 160, rim=GOLD if lit else (0.5, 0.45, 0.6), ring=0.3 * (1 - seg(t, 5.5, 8.5)))
    if 1.5 < t < 4: fig(c, x + 80, 700, 300, P(a1=(2.6, 1.5), a2=(0, 0)), face=-1, alpha=0)
    vignette(c, 0.75)

def sh6_6(c, t):
    corner(c, t, beam=False)
    c.save(); cam(c, lerp(1.4, 1.9, t / 12), 560, 430)
    fig(c, 680, 540, 150, P(lean=0.05, a1=(1.2, 1.9), a2=(0.1, 0.2)), face=-1, rim=GOLD, whistle=True)
    fig(c, 560, 540, 100, CROUCH, face=1, rim=ALLY, glasses=True, rimw=0.7)
    pm = P(lean=0, a1=(0.6, 1.6), a2=(0.4, 1.8)) if t < 7 else P(lean=0.05, a1=(0.2, 0.2), a2=(-0.1, 0.2))
    fig(c, 800, 540, 155, pm, face=-1, rim=ALLY, ponytail=True, rimw=0.7)
    c.restore()
    counter(c, 1180, 70, 27 if t > 5 else 41, 32)
    vignette(c, 0.75)

def sh6_7(c, t):
    corner(c, t, beam=False)
    if t > 1.0:
        bx = lerp(900, 760, seg(t, 1, 1.6))
        fig(c, bx, 540, 240, P(lean=0.3, a1=(1.8, 0.4), a2=(1.6, 0.5), l1=(0.5, 0.3), l2=(-0.3, 0.2)), face=-1, wmul=2.1, hmul=1.15, rim=(0.6, 0.5, 0.7), rimw=0.8)
        rr = random.Random(3)
        for i in range(16):
            k = (t - 1.0)
            x = 760 + rr.uniform(-60, 60) + rr.uniform(-1, 1) * 300 * k
            y = 380 + rr.uniform(-80, 80) - 300 * k + 500 * k * k
            if y < 540: c.set_source_rgb(0.25, 0.24, 0.3); c.rectangle(x, y, 14, 12); c.fill()
    else:
        fig(c, 470, 540, 150, CROUCH, face=1, rim=GOLD, whistle=True)
    impact(c, t, [1.0], 0.9)
    c.save(); c.restore()
    vignette(c, 0.75)

# ================= SCENE 7 =================
BULL = dict(wmul=2.1, hmul=1.15, rim=(0.6, 0.5, 0.7), rimw=0.8)

def sh7_1(c, t):
    arches(c, t, 540, 120)
    fig(c, 640, 540, 230, P(lean=0.3, a1=(1.8, 0.4), a2=(1.6, 0.5)), face=-1, **BULL)
    fig(c, lerp(560, 100, seg(t, 0.2, 2)), 540, 155, run(t * 12), face=-1, rim=ALLY, ponytail=True, rimw=0.7)
    fig(c, lerp(700, 1200, seg(t, 0.2, 2)), 540, 100, run(t * 14), face=1, rim=ALLY, glasses=True, rimw=0.7)
    fig(c, 420, 540, 150, P(lean=-0.2, a1=(1.4, 0.3), a2=(1.2, 0.2)), face=1, rim=GOLD, whistle=True)
    vignette(c, 0.75)

def sh7_2(c, t):
    arches(c, t, 540, 120)
    pillar_side(c, 980)
    c.save(); cam(c, 1.3, 640, 420)
    beats = [1.0, 3.0, 5.0, 7.0, 9.0, 11.0, 13.0]
    k = (t % 2.0) / 2.0
    swing = math.sin(k * PI)
    bx = 760 + 40 * math.sin(t * 0.8)
    fig(c, bx, 540, 230, P(lean=0.3 + 0.2 * swing, a1=(0.6 + 1.4 * swing, 0.3), a2=(1.4, 0.5), l1=(0.5, 0.3), l2=(-0.3, 0.2)), face=-1, **BULL)
    duck = clamp(swing * 1.5)
    ap = mix(P(lean=0.1, a1=(1.2, 1.4), a2=(0.9, 1.6)), P(lean=0.8, l1=(1.2, 2.0), l2=(0.8, 1.8), a1=(1.0, 0.8), a2=(0.6, 0.8)), duck)
    fig(c, 560 - 30 * duck, 540, 150, ap, face=1, rim=GOLD, whistle=True)
    c.restore()
    impact(c, t, beats)
    vignette(c, 0.75)

def pinned(c, t, bar_k=0.0, bar_drop=0.0, bull_sit=0.0, slow=False):
    arches(c, t, 540, 120)
    c.save(); cam(c, 1.5 if not slow else 1.9, 640, 470)
    bp = mix(P(lean=0.75, a1=(1.8, 0.5), a2=(1.6, 0.6), l1=(0.9, 1.2), l2=(-0.2, 0.3)), SIT, bull_sit)
    fig(c, 760, 540, 230, bp, face=-1, **BULL)
    fig(c, 600, 535, 150, P(l1=(0.3, 0.2), l2=(0.1, 0.4), a1=(2.2, 0.3), a2=(1.2, 0.2)), face=1, rim=GOLD, rot=-PI / 2 * 0.95, whistle=True)
    c.set_source_rgb(0.32, 0.32, 0.36); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if bar_drop <= 0:
        c.move_to(520, 528); c.line_to(520 + 140 * (0.3 + 0.7 * bar_k), 528 - 120 * (0.3 + 0.7 * bar_k)); c.stroke()
    else:
        y = lerp(440, 536, bar_drop)
        c.move_to(500, y); c.line_to(620, min(536, y + 10)); c.stroke()
    c.restore()

def sh7_3(c, t): pinned(c, t, seg(t, 3, 5.5)); impact(c, t, [0.2]); vignette(c, 0.8)
def sh7_4(c, t): pinned(c, t, 1.0, slow=True); vignette(c, 0.85)
def sh7_5(c, t): pinned(c, t, 1.0, seg(t, 0.5, 1.1)); vignette(c, 0.8)

def sh7_6(c, t):
    arches(c, t, 540, 120)
    c.save(); cam(c, lerp(1.4, 1.0, seg(t, 0, 6)), 640, 400)
    shake = math.sin(t * 18) * 0.06
    fig(c, 760, 540, 230, P(lean=0.35 + shake, l1=(1.5, 1.4), l2=(1.4, 1.6), a1=(0.5, 0.8), a2=(0.3, 1.0)), face=-1, **BULL)
    up = seg(t, 2, 4)
    ap = mix(P(l1=(0.3, 0.2), l2=(0.1, 0.4), a1=(2.2, 0.3), a2=(1.2, 0.2)), P(lean=0.15, a1=(1.4, 0.1), a2=(0.1, 0.2)), up)
    fig(c, lerp(600, 560, up), 540 - 5 * (1 - up), 150, ap, face=1, rim=GOLD, rot=-PI / 2 * 0.95 * (1 - up), whistle=True)
    if t > 7:
        rx = lerp(1200, 850, seg(t, 7, 9.5))
        rp = walk(t * 6, 0.3) if t < 9.5 else P(a1=(1.9, 0.3), a2=(0.1, 0.2))
        fig(c, rx, 540, 100, rp, face=-1, rim=ALLY, glasses=True, rimw=0.7)
    if t > 9:
        fig(c, lerp(1300, 1000, seg(t, 9, 11)), 540, 155, P(lean=0, a1=(0.6, 1.6), a2=(0.4, 1.8)), face=-1, rim=ALLY, ponytail=True, rimw=0.7)
    c.restore()
    counter(c, 1180, 70, 27 if t < 6 else 12, 32)
    vignette(c, 0.75)

def sh7_7(c, t):
    arches(c, t, 540, 120)
    look = seg(t, 0.8, 1.6)
    up = P(lean=-0.3 * look)
    fig(c, 520, 540, 150, up, face=1, rim=GOLD, whistle=True)
    fig(c, 760, 540, 230, mix(SIT, P(lean=-0.3), look), face=-1, **BULL)
    fig(c, 420, 540, 100, up, face=1, rim=ALLY, glasses=True, rimw=0.7)
    fig(c, 900, 540, 155, up, face=-1, rim=ALLY, ponytail=True, rimw=0.7)
    c.set_source_rgb(0.1, 0.1, 0.12); c.rectangle(620, 60, 50, 60); c.fill()
    glow(c, 645, 90, 80, (1, 0.5, 0.15), 0.6 * (0.5 + 0.5 * math.sin(t * 9)) * seg(t, 0.5, 1))
    vignette(c, 0.75)

# ================= SCENE 8 =================
def sh8_1(c, t):
    red_hall(c, t)
    step = seg(t, 1.5, 3.0)
    c.set_source_rgb(0.1, 0.05, 0.06); c.rectangle(0, 470, W, 30); c.fill()
    for i in range(8):
        x = 120 + i * 150
        gy = lerp(470, 640, step)
        p = walk(step * PI * 2, 0.4) if 0 < step < 1 else P(lean=0.05)
        fig(c, x, gy, 220, p, face=1, rim=RED, eyes="red", number=i + 1, rimw=0.7)
    vignette(c, 0.75)

def ring_scene(c, t, R0, R1, nleft=4, z=1.0, dur=8, crowd_left=None):
    c.save(); cam(c, z, ACX, ACY)
    arena_td(c, t, 0.6)
    for p in CROWD[:36]: td(c, p["x"], p["y"], 5.5, p["ang"], 0, fill=GREY, alpha=0.3)
    if crowd_left:
        for p in CROWD[40:40 + crowd_left]:
            x = ACX + (p["x"] - ACX) * 0.6; y = ACY + (p["y"] - ACY) * 0.6
            td(c, x, y, 5.5, p["ang"] + t, t * 9, rim=CROWDRIM)
    glow(c, ACX, ACY, 80, GOLD, 0.55)
    heroes = [(-12, -8, 6, GOLD, 1), (14, -12, 5, ALLY, 0.8), (12, 14, 6, ALLY, 1), (-14, 14, 6, ALLY, 1.6)]
    for (dx, dy, r, rim, big) in heroes[:nleft]:
        td(c, ACX + dx, ACY + dy, r, math.atan2(dy, dx), t * 6, rim=rim, big=big)
    Rr = lerp(R0, R1, seg(t, 0.3, dur - 0.5))
    for i in range(12):
        a = i * PI / 6 + t * 0.15
        td(c, ACX + Rr * math.cos(a), ACY + Rr * math.sin(a), 7, a + PI, t * 8 + i, rim=RED, red=True)
    c.restore()

def sh8_2(c, t):
    ring_scene(c, t, AR + 10, 230, z=1.05, dur=6, crowd_left=8); counter(c, 640, 70, 12, 30); vignette(c, 0.8)

def sh8_3(c, t):
    purple_sky(c, t, 600)
    kneel = seg(t, 0.5, 1.5)
    if t < 2.4: fig(c, 640, 600, 150, mix(STAND, KNEEL, kneel), face=1, rim=CROWDRIM, eyes="white", rimw=0.7)
    else: grey_fig(c, 640, 600, 150, KNEEL, (t - 2.4))
    wx = lerp(1000, 760, seg(t, 0.5, 2.3))
    fig(c, wx, 600, 230, walk(t * 5, 0.3) if t < 2.3 else P(lean=0.4, a1=(1.6, 0.1), a2=(1.4, 0.2)), face=-1, rim=RED, eyes="red", number=4, rimw=0.7)
    impact(c, t, [2.4]); vignette(c, 0.75)

def sh8_4(c, t):
    arches(c, t, 540, 200)
    pillar_side(c, 860)
    sh = 3 if t > 4 else 0
    c.save(); cam(c, 1.2, 640, 420, shake=sh, t=t)
    grab = seg(t, 1, 2)
    fig(c, lerp(900, 640, seg(t, 0, 1.2)), 540, 220, P(lean=0.3, a1=(1.6, 0.1), a2=(1.0, 0.3)), face=-1, rim=RED, eyes="red", number=7, rimw=0.7,
        rot=0 if t < 4.3 else -0.5 * seg(t, 4.3, 4.8))
    rk = mix(run(t * 12), P(lean=-0.3, a1=(2.4, 0.2), a2=(0.4, 1.5)), grab)
    rx = 520 if t < 5.2 else lerp(520, 100, seg(t, 5.2, 7))
    fig(c, rx, 540, 100, rk if t < 5.2 else run(t * 13), face=1 if t < 5.2 else -1, rim=ALLY, glasses=True, rimw=0.7)
    bx = lerp(-150, 660, seg(t, 2.5, 4.3))
    fig(c, bx, 540, 230, run(t * 9) if t < 4.3 else P(lean=0.7, a1=(1.6, 0.1), a2=(1.4, 0.2), l1=(0.8, 0.5), l2=(-0.4, 0.2)), face=1, **BULL)
    c.restore()
    impact(c, t, [4.3], 0.9); vignette(c, 0.75)

def sh8_5(c, t): drag_scene(c, t, 8, 12)

def sh8_6(c, t):
    i = min(4, int(t / 2))
    n = [12, 9, 7, 5, 4][i]
    ring_scene(c, t, lerp(230, 90, (t / 10)), lerp(220, 85, (t / 10)), z=1.0 + 0.15 * (i % 2), crowd_left=[8, 5, 3, 1, 0][i])
    counter(c, 640, 70, n, 34); impact(c, t, [2, 4, 6, 8]); vignette(c, 0.8)

def sh8_7(c, t):
    vgrad(c, [(0, (0.12, 0.08, 0.05)), (1, (0.2, 0.06, 0.06))])
    glow(c, 640, 0, 700, GOLD, 0.25 + 0.3 * seg(t, 0, 6))
    stag = math.sin(t * 3) * 20
    bighead(c, 640 + stag, 340, 170, rim=GOLD, ring=lerp(0.4, 0.9, seg(t, 0, 7)))
    c.set_source_rgb(*INK); c.set_line_width(40); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if t > 3: c.move_to(400 + stag, 720); c.line_to(560 + stag, 280); c.stroke()
    vignette(c, 0.75)

def sh8_8(c, t):
    door_view(c, t, count=4)
    c.save(); cam(c, lerp(1.3, 1.0, t / 6), 640, 420)
    ax = lerp(-100, 470, seg(t, 0, 5.5))
    fig(c, ax, 620, 170, run(t * 12), face=1, rim=GOLD, whistle=True, eyes=(1, 0.3, 0.3))
    c.restore(); vignette(c, 0.75)

# ================= SCENE 9 =================
def sh9_1(c, t):
    c.save(); cam(c, lerp(2.2, 3.0, t / 5), 640, 400)
    door_view(c, t, count=4)
    bighead(c, 560, 400, 60, rim=GOLD, ring=0.7, look=1.0)
    c.restore(); vignette(c, 0.8)

def sh9_2(c, t):
    R.s11(c, lerp(0.8, 9.0, t / 12)); vignette(c, 0.3)

def sh9_3(c, t):
    red_hall(c, t)
    c.save(); cam(c, lerp(1.1, 1.0, t / 8), 640 + lerp(-120, 120, t / 8), 360)
    for i in range(12):
        x = 80 + i * 105
        fig(c, x, 640, 220, P(lean=-0.03), face=-1, rim=RED, eyes=None, number=i + 1, rimw=0.7)
    c.restore(); vignette(c, 0.75)

def desat(c, a=0.55):
    c.set_source_rgba(0.5, 0.5, 0.5, a); c.set_operator(cairo.OPERATOR_HSL_SATURATION); c.paint()
    c.set_operator(cairo.OPERATOR_OVER)

def sh9_4(c, t):
    k = int(t / 2)
    tt = t - k * 2
    if k == 0: c.save(); cam(c, 3.2, 640, 455); door_view(c, tt, count=100); c.restore()
    elif k == 1: sh2_2(c, 6 + tt)
    elif k == 2: sh4_2(c, 2 + tt)
    else: sh6_4(c, 8 + tt)
    desat(c, 1.0); c.set_source_rgba(0, 0, 0, 0.25); c.paint()
    flash(c, 0.5 * max(0, 1 - tt * 6))
    vignette(c, 0.8)

def sh9_5(c, t):
    door_view(c, t, count=4)
    c.save(); cam(c, lerp(1.3, 1.6, t / 12), 600, 470)
    buck = seg(t, 7, 8.5)
    fig(c, 470, 620, 160, mix(P(lean=0.1, a1=(0.9, 1.6), a2=(0.2, 0.3)), KNEEL, buck), face=1, rim=GOLD, whistle=True, eyes=(1, 0.3, 0.3))
    fig(c, lerp(-80, 330, seg(t, 0.5, 3)), 620, 105, walk(t * 7) if t < 3 else P(lean=0.1, a1=(0.4, 1.5), a2=(0.2, 1.6)), face=1, rim=ALLY, glasses=True, rimw=0.7)
    fig(c, lerp(-200, 200, seg(t, 1.2, 4)), 620, 230, walk(t * 5) if t < 4 else P(lean=0.05), face=1, **BULL)
    c.restore(); vignette(c, 0.75)

def sh9_6(c, t):
    door_view(c, t, count=4)
    c.save(); cam(c, 1.6, 560, 470, shake=4 if t > 1 else 0, t=t)
    thrown = seg(t, 1.0, 1.8)
    fig(c, lerp(470, 230, thrown), 620 - 120 * math.sin(thrown * PI), 160, P(a1=(2.4, 0.2), a2=(2.0, 0.3)), face=1, rim=GOLD, whistle=True,
        rot=-1.4 * thrown)
    fig(c, lerp(800, 560, seg(t, 0, 1.0)), 620, 160, run(t * 13) if t < 1 else P(lean=0.4, a1=(1.6, 0.0), a2=(1.4, 0.1)), face=-1, rim=ALLY, ponytail=True, rimw=0.7)
    c.restore(); impact(c, t, [1.0]); vignette(c, 0.75)

# ================= SCENE 10 =================
def sh10_1(c, t):
    stone_bg(c, t, 620)
    c.save(); cam(c, 1.3, 640, 460)
    beats = [0.6 + i * 1.0 for i in range(13)]
    k = (t % 1.0)
    kick = math.sin(k * PI)
    mx = 760 - t * 15
    fig(c, mx, 620, 160, P(lean=-0.2, l1=(1.6 * kick, 0.1), l2=(-0.2, 0.2), a1=(0.8, 1.2), a2=(-0.3, 1.0)), face=-1, rim=ALLY, ponytail=True, rimw=0.7)
    ax = 560 - t * 15
    fig(c, ax, 620, 160, P(lean=-0.15 - 0.15 * kick, a1=(1.8, 1.2), a2=(1.5, 1.4), l1=(0.3, 0.3), l2=(-0.4, 0.2)), face=1, rim=GOLD, whistle=True, eyes=(1, 0.35, 0.35))
    c.restore(); impact(c, t, beats, 0.45); vignette(c, 0.75)

def sh10_2(c, t):
    stone_bg(c, t, 620)
    c.save(); cam(c, 1.3, 640, 460)
    down = seg(t, 0.3, 0.9)
    fig(c, 380, 620 - 5 * down, 160, P(l1=(0.3, 0.2), l2=(0.1, 0.4), a1=(2.2, 0.3), a2=(1.2, 0.2)), face=1, rim=GOLD, whistle=True, rot=-PI / 2 * 0.95 * down)
    fig(c, 560, 620, 160, P(lean=0.2, l1=(1.2, 0.2), l2=(-0.2, 0.2), a1=(1.0, 1.2), a2=(0.4, 1.0)), face=-1, rim=ALLY, ponytail=True, rimw=0.7)
    c.restore(); impact(c, t, [0.6], 0.9); vignette(c, 0.75)

def sh10_3(c, t):
    c.save(); cam(c, lerp(2.4, 3.0, t / 8), 640, 400)
    door_view(c, t, count=4)
    bighead(c, 580, 400, 60, rim=ALLY, look=1.0)
    c.set_source_rgb(*INK); c.set_line_width(10)
    c.move_to(530, 380); c.curve_to(480, 390, 470, 440, 490, 470); c.stroke()
    c.restore(); vignette(c, 0.8)

def sh10_4(c, t):
    ring_scene(c, t, 200, 80, z=1.5, dur=8); counter(c, 640, 70, 4, 30); vignette(c, 0.8)

def tower_low(c, t, lens=1.0, point=0.0):
    vgrad(c, [(0, (0.08, 0.06, 0.12)), (1, (0.18, 0.14, 0.24))])
    c.set_source_rgb(0.06, 0.05, 0.08); c.move_to(560, H); c.line_to(600, 120); c.line_to(680, 120); c.line_to(720, H); c.fill()
    glow(c, 640, 110, 220, GOLD, 0.55 * lens)
    c.set_source_rgba(1, 0.9, 0.6, lens); c.arc(640, 110, 60, 0, 2 * PI); c.fill()

def sh10_5(c, t):
    tower_low(c, t)
    c.save(); cam(c, 1.0, 640, lerp(500, 360, seg(t, 0, 5)))
    fig(c, 330, 700, 260, P(lean=-0.2, a1=(2.4 * seg(t, 3, 4), 0.0), a2=(0.2, 0.3)), face=1, rim=ALLY, glasses=True, rimw=0.7)
    c.restore(); vignette(c, 0.7)

def sh10_6(c, t):
    k = seg(t, 2.5, 4.0)
    if k < 0.5:
        stone_bg(c, t, 620); c.save(); cam(c, 2.2, 640, 470); brazier(c, 640, 620, 200, t, 5); c.restore()
    else:
        tower_low(c, t)
    flash(c, 0.6 * (1 - abs(k - 0.5) * 2) if 0 < k < 1 else 0)
    vignette(c, 0.7)

# ================= SCENE 11 =================
def sh11_1(c, t):
    off = t * 160
    arches(c, t, 540, off)
    for i in range(3): pillar_side(c, (300 + i * 450 - off) % (W + 300) - 150)
    fig(c, 900, 540, 155, run(t * 13), face=1, rim=ALLY, ponytail=True, rimw=0.7)
    for i in range(8):
        fig(c, 700 - i * 90, 540, 210, run(t * 11 + i * 0.4), face=1, rim=RED, eyes="red", number=i + 1, rimw=0.7)
    vignette(c, 0.75)

def sh11_2(c, t):
    vgrad(c, [(0, (0.05, 0.04, 0.07)), (1, (0.15, 0.1, 0.12))])
    bighead(c, 640, 360, 200, rim=ALLY)
    for gx in (640 - 54, 640 + 54):
        c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(8); c.arc(gx, 348, 44, 0, 2 * PI); c.stroke()
    n = max(0, 3 - int(t / 1.0))
    text(c, str(n) if n else "NOW!", 640, 580, 60, GOLD)
    vignette(c, 0.75)

def sh11_3(c, t):
    purple_sky(c, t, 600)
    lift = seg(t, 0.5, 2.5)
    bx = 300 + t * 50
    fig(c, bx, 600, 230, mix(P(lean=0.6, a1=(1.2, 0.3), a2=(1.0, 0.4), l1=(0.8, 1.2), l2=(0.3, 0.6)), P(lean=0.05, a1=(2.8, 0.4), a2=(2.6, 0.5)), lift), face=1, **BULL)
    c.save(); c.translate(bx + 30, lerp(600, 380, lift)); brazier(c, 0, 0, 150, t, 6); c.restore()
    vignette(c, 0.75)

def climb(c, t, thrust=0.0, ring=0.9, beam=1.0):
    purple_sky(c, t, 560); gy = 560
    lx, ly = 760, 200
    c.set_source_rgb(0.08, 0.07, 0.1); c.rectangle(lx - 10, ly + 20, 20, gy - ly - 20); c.fill()
    spotlight(c, 700, gy, ly, 22, 110, 0.18 * beam)
    glow(c, lx, ly, 120, GOLD, 0.6 * beam)
    c.set_source_rgb(1, 0.9, 0.6); c.arc(lx, ly, 30, 0, 2 * PI); c.fill()
    fig(c, 700, gy, 210, P(lean=0.05, a1=(2.6, 0.6), a2=(2.4, 0.6)), face=1, **BULL)
    ap = mix(P(l1=(0.05, 0), l2=(-0.05, 0), a1=(2.7, 0.3), a2=(2.5, 0.4)), P(lean=0.15, l1=(0.05, 0), l2=(-0.05, 0), a1=(3.0, 0.0), a2=(2.9, 0.1)), thrust)
    head = fig(c, 700, gy - 0.66 * 210, 130, ap, face=1, rim=GOLD, eyes=(1, 1 - ring, 1 - ring), whistle=True)
    c.save(); c.translate(700 + 50 * thrust, head[1] - 25 - 40 * thrust); brazier(c, 0, 0, 60, t, 2); c.restore()

def sh11_4(c, t):
    c.save(); cam(c, lerp(1.0, 1.6, seg(t, 0, 8)), 700, 300)
    climb(c, t, 0.0, lerp(0.7, 0.95, t / 8))
    c.restore(); vignette(c, 0.75)

def sh11_5(c, t):
    c.save(); cam(c, 1.6, 740, 260)
    climb(c, t, seg(t, 0, 3.4), 0.97)
    c.restore()
    if t > 3.4: flash(c, 1.0)
    vignette(c, 0.6)

def sh11_6(c, t):
    vgrad(c, [(0, (0.1, 0.08, 0.14)), (1, (0.2, 0.16, 0.26))])
    c.save(); cam(c, 3.0, 760, 200)
    c.set_source_rgb(0.25, 0.22, 0.2); c.arc(760, 200, 30, 0, 2 * PI); c.fill()
    k = seg(t, 0, 1.2)
    c.set_source_rgb(0.95, 0.9, 0.75); c.set_line_width(1.5)
    for i in range(9):
        a = i * 0.7 + 0.3
        c.move_to(760, 200); c.line_to(760 + 30 * k * math.cos(a), 200 + 30 * k * math.sin(a)); c.stroke()
    flame(c, 760, 215, 18 * (1 - seg(t, 2, 6)), t, 4)
    for i in range(20):
        rr = random.Random(i)
        d = t * rr.uniform(20, 60)
        c.set_source_rgba(0.9, 0.9, 1, 1 - seg(t, 1, 4))
        c.rectangle(760 + d * math.cos(rr.uniform(0, 6.28)), 200 + d * math.sin(rr.uniform(0, 6.28)) + 10 * t * t, 2, 2); c.fill()
    c.restore(); vignette(c, 0.7)

def sh11_7(c, t):
    R.s12(c, lerp(4.6, 9.4, t / 8))
    smoke(c, t, seg(t, 0, 3))
    vignette(c, 0.6)

def sh11_8(c, t):
    c.save(); cam(c, 2.2, 640, 200)
    door_view(c, t, count=4 if t < 1 else (3 if t < 1.6 else None), cglitch=1.6 < t < 3.2, lens=0, cracked=True)
    c.restore(); smoke(c, t, 0.8)
    if t > 3.2: c.set_source_rgba(0, 0, 0, 0.3); c.paint()
    vignette(c, 0.7)

def sh11_9(c, t):
    door_view(c, t, count=None, lens=0, cracked=True, open_k=seg(t, 0.8, 3.5))
    smoke(c, t, 0.7)
    vignette(c, 0.7)

# ================= SCENE 12 =================
def sh12_1(c, t):
    purple_sky(c, t, 600)
    smoke(c, t, 0.4 * (1 - seg(t, 0, 8)))
    for i in range(8):
        up = seg(t, 0.5 + i * 0.3, 2.5 + i * 0.3)
        fig(c, 380 + i * 110, 600, 200, mix(KNEEL, STAND, up), face=-1, rim=(0.6, 0.55, 0.7), eyes="white", number=i + 5, rimw=0.6)
    fig(c, 220, 600, 160, P(lean=0.1, a1=(1.5, 0.2), a2=(0.1, 0.2)), face=1, rim=GOLD, whistle=True)
    vignette(c, 0.7)

def sh12_2(c, t):
    c.save(); cam(c, lerp(1.0, 1.12, t / 10), 640, 420)
    R.s13(c, lerp(0, 5.0, t / 10))
    c.restore(); vignette(c, 0.5)

def sh12_3(c, t):
    vgrad(c, [(0, (0.4, 0.3, 0.5)), (1, (0.85, 0.6, 0.65))])
    c.save(); cam(c, 2.0, 640, 400)
    fig(c, 640, 600, 170, mix(STAND, WHISTLE, seg(t, 0.8, 1.6)), face=1, rim=GOLD, whistle=True)
    c.restore()
    if 2.0 < t < 4.0:
        for k in range(3):
            r = (t - 2) * 120 + k * 40
            c.set_source_rgba(1, 0.9, 0.7, max(0, 0.5 - r / 600)); c.set_line_width(3)
            c.arc(800, 260, r, -0.6, 0.6); c.stroke()
    vignette(c, 0.5)

def sh12_4(c, t):
    c.save(); cam(c, lerp(1.3, 1.0, t / 7), 640, lerp(520, 380, t / 7))
    R.s13(c, 5.6 + 0.5 * t)
    c.restore(); vignette(c, 0.5)

def sh12_5(c, t): R.s14(c, lerp(1.6, 6.0, t / 8))

def sh12_6(c, t):
    black(c)
    al = fade(t, 0.2, 4.0, 0.4, 0.2)
    text(c, "WOULD YOU HAVE LOOKED", W / 2, 340, 40, (1, 1, 1), al)
    text(c, "THROUGH THE DOOR?", W / 2, 395, 40, GOLD, al)

# ================= assembly =================
SCENES = [
    [(3, sh1_1), (6, sh1_2), (8, sh1_3), (10, sh1_4), (8, sh1_5), (5, sh1_6)],
    [(8, sh2_1), (14, sh2_2), (4, sh2_3), (4, sh2_4), (18, sh2_5), (9, sh2_6), (3, sh2_7)],
    [(6, sh3_1), (12, sh3_2), (8, sh3_3), (3, sh3_4), (10, sh3_5), (12, sh3_6), (10, sh3_7), (6, sh3_8), (3, sh3_9)],
    [(10, sh4_1), (12, sh4_2), (6, sh4_3), (8, sh4_4), (8, sh4_5), (10, sh4_6), (6, sh4_7)],
    [(8, sh5_1), (5, sh5_2), (12, sh5_3), (6, sh5_4), (6, sh5_5), (8, sh5_6), (10, sh5_7), (10, sh5_8), (5, sh5_9)],
    [(8, sh6_1), (8, sh6_2), (6, sh6_3), (10, sh6_4), (10, sh6_5), (12, sh6_6), (6, sh6_7)],
    [(5, sh7_1), (15, sh7_2), (6, sh7_3), (6, sh7_4), (5, sh7_5), (15, sh7_6), (8, sh7_7)],
    [(6, sh8_1), (6, sh8_2), (6, sh8_3), (10, sh8_4), (8, sh8_5), (10, sh8_6), (8, sh8_7), (6, sh8_8)],
    [(5, sh9_1), (12, sh9_2), (8, sh9_3), (8, sh9_4), (12, sh9_5), (5, sh9_6)],
    [(14, sh10_1), (4, sh10_2), (8, sh10_3), (8, sh10_4), (10, sh10_5), (6, sh10_6)],
    [(6, sh11_1), (4, sh11_2), (6, sh11_3), (8, sh11_4), (4, sh11_5), (6, sh11_6), (8, sh11_7), (4, sh11_8), (4, sh11_9)],
    [(8, sh12_1), (10, sh12_2), (8, sh12_3), (7, sh12_4), (8, sh12_5), (4, sh12_6)],
]

# subtitles: (scene-relative start, end, speaker, text). speaker "" = narrator
CUES = json.load(open("/home/claude/vid/cues.json"))

def wrap(c, s, size, maxw):
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(size)
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        tryl = (cur + " " + w_).strip()
        if c.text_extents(tryl).x_advance > maxw and cur: lines.append(cur); cur = w_
        else: cur = tryl
    lines.append(cur); return lines

def subtitle(c, si, t):
    for (a, b, who, s) in CUES[si]:
        if a <= t < b:
            al = fade(t, a, b, 0.15, 0.15)
            lines = wrap(c, s, 30, 1000)
            y0 = 690 - 40 * len(lines) - (24 if who else 0)
            c.set_source_rgba(0, 0, 0, 0.45 * al)
            c.rectangle(110, y0 - 8, W - 220, 40 * len(lines) + (26 if who else 0) + 14); c.fill()
            if who: text(c, who.upper(), W / 2, y0 + 16, 16, GOLD, al, spacing=3); y0 += 26
            for k, ln in enumerate(lines):
                text(c, ln, W / 2, y0 + 30 + k * 40, 30, (1, 1, 1) if who else (0.92, 0.9, 1.0), al)

def render_scene(si):
    shots = SCENES[si]
    n = int(sum(d for d, _ in shots) * FPS)
    tmp = f"{OUT}/sc{si:02d}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    starts = []; acc = 0
    for d, _ in shots: starts.append(acc); acc += d
    for f in range(n):
        t = f / FPS
        k = max(i for i, s in enumerate(starts) if s <= t + 1e-9)
        d, fn = shots[k]; lt = t - starts[k]
        c = cairo.Context(surf); c.set_source_rgb(0, 0, 0); c.paint()
        fn(c, lt)
        subtitle(c, si, t)
        if f < 8: black(c, 1 - f / 8)
        if f >= n - 8: black(c, (f - (n - 9)) / 8)
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, f"{OUT}/sc{si:02d}.mp4")
    return si

def still(si, t, path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); c.set_source_rgb(0, 0, 0); c.paint()
    acc = 0
    for d, fn in SCENES[si]:
        if t < acc + d: fn(c, t - acc); break
        acc += d
    subtitle(c, si, t); surf.write_to_png(path)

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        # one still at the middle of every shot, as contact sheets per scene
        for si in [int(x) for x in sys.argv[2:]]:
            acc = 0
            for k, (d, fn) in enumerate(SCENES[si]):
                still(si, acc + d * 0.6, f"{OUT}/st_{si:02d}_{k:02d}.png"); acc += d
    else:
        idx = list(range(len(SCENES))) if sys.argv[1] == "all" else [int(x) for x in sys.argv[1:]]
        with Pool(2) as pool:
            for i in pool.imap_unordered(render_scene, idx): print("done", i, flush=True)
