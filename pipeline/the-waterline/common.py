# Shared character helpers for The Waterline episodes.
from gfx import *
from sets import *

DOGRIM = (0.82, 0.76, 0.68)
UNDER_FILL = (0.02, 0.04, 0.1)
UNDER_RIM = (0.18, 0.32, 0.6)

def hero(c, x, gy, s, pose, face=1, t=0.0, flare=None, life=1.0, radar=False, **kw):
    """Draw the hero ('you'). flare: None / 'held' (unlit) / 'lit'. radar: carry the dog on the chest."""
    j = you(c, x, gy, s, pose, face, t, **kw)
    if flare:
        hx, hy = j["hand1"]
        flare_stick(c, hx, hy, 0.15 * face, s * 0.22, lit=(flare == "lit"), t=t, seed=2, life=life)
    if radar:
        nx, ny = j["neck"]
        dog(c, nx + face * s * 0.08, ny + s * 0.2, s * 0.42, face, t, "carried", eyes="white")
    return j

def climber(c, x, gy, s, pose, face=1, t=0.0, a=1.0):
    """An Undertow shape out of the water: dark-blue stickman, faint rim, red eyes, dripping."""
    j = fig(c, x, gy, s, pose, face, rim=UNDER_RIM, eyes="red", fill=UNDER_FILL, alpha=0.88 * a, rimw=0.6)
    rng = random.Random(int(x))
    for k in range(4):
        ph = (t * 1.3 + k * 0.25 + rng.random()) % 1
        c.set_source_rgba(0.4, 0.5, 0.8, 0.6 * (1 - ph) * a)
        c.arc(x + rng.uniform(-s * 0.1, s * 0.1), gy - s * 0.5 + ph * s * 0.5, max(1, s * 0.012), 0, 2 * PI); c.fill()
    return j

def ripples(c, x, y, t, t0, n=3, a=0.6, sx=1.0, sy=0.25, max_r=160):
    for k in range(n):
        u = (t - t0 - k * 0.45) / 2.2
        if 0 < u < 1:
            c.save(); c.translate(x, y); c.scale(sx, sy)
            c.set_source_rgba(0.75, 0.78, 1, a * (1 - u)); c.set_line_width(3 / max(sx, sy))
            c.arc(0, 0, 10 + u * max_r, 0, 2 * PI); c.restore(); c.stroke()

def pulses(t, times, d=1.2):
    return max([clamp(1 - (t - s) / d) for s in times if t >= s] + [0.0])

def door_box(c, x, y, w=60, h=110, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgb(0.2, 0.15, 0.13); c.rectangle(-w / 2, -h, w, h); c.fill()
    c.set_source_rgba(0, 0, 0, 0.4); c.rectangle(-w / 2 + 8, -h + 10, w - 16, 30); c.fill(); c.rectangle(-w / 2 + 8, -h + 50, w - 16, 50); c.fill()
    c.restore()

def barrel(c, x, y, s=1.0):
    c.set_source_rgb(0.22, 0.25, 0.37); c.rectangle(x - 22 * s, y - 56 * s, 44 * s, 56 * s); c.fill()
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(x - 22 * s, y - 40 * s, 44 * s, 4 * s); c.fill(); c.rectangle(x - 22 * s, y - 18 * s, 44 * s, 4 * s); c.fill()

def rope_coil(c, x, y, s=1.0):
    c.set_source_rgb(0.62, 0.55, 0.42); c.set_line_width(4 * s)
    for k in range(4):
        c.save(); c.translate(x, y - 8 * s); c.scale(1, 0.35); c.arc(0, 0, (22 - k * 4) * s, 0, 2 * PI); c.restore(); c.stroke()

def dark(c, k):
    if k > 0: c.set_source_rgba(0, 0, 0.02, k); c.paint()

def tint(c, col, k):
    if k > 0: c.set_source_rgba(*col, k); c.paint()

def end_card(c, t, d, question, next_ep, next_title):
    c.set_source_rgb(0.01, 0.01, 0.03); c.paint()
    water(c, t, 520, "night", refl=((640, GOLD, 0.4, 200),), seed=31)
    eyes_rise(c, t, 520, [140, 260, 1020, 1150], 60, 20, 1.0, s=12, seed=3, body=0.4)
    a = fade(t, 0.2, d, 0.6, 0.6)
    text(c, question, W / 2, 150, 44, WHITE, a)
    text(c, "TELL US IN THE COMMENTS", W / 2, 200, 18, GOLD, a, spacing=5)
    # end-screen space: two empty frames for YouTube elements
    c.set_source_rgba(1, 1, 1, 0.08 * a); c.set_line_width(2)
    c.rectangle(170, 260, 420, 236); c.stroke(); c.rectangle(690, 260, 420, 236); c.stroke()
    text(c, next_ep, 380, 540, 16, GOLD, a, spacing=4)
    text(c, next_title, 380, 575, 26, WHITE, a)
