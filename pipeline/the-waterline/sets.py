# The Waterline - reusable sets (backgrounds) built from gfx primitives.
from gfx import *

ROOF_Y = 560          # rooftop deck line in roof shots
HORIZON = 455

def post(c, t, rain_k=0.0, light_at=None, lx=900):
    if rain_k: rain(c, t, rain_k)
    if light_at is not None: lightning(c, t, light_at, lx)

def roof_bg(c, t, mood="day", fire=0.0, door=0.0, radio_talk=0.0, show_radio=True, eyes=0.0, beam=True, beam_ang=None,
            drum_x=820, hut_x=90, tank=True, eye_seed=0, flare_light=0.0, flare_x=640, deck_items=()):
    sky(c, t, mood)
    far_city(c, t, HORIZON, mood, spire_x=SPIRE_FAR_X, beam=beam and mood in ("night", "storm", "dawn", "sunset"), beam_ang=beam_ang, spire_scale=0.55)
    refl = []
    if fire > 0: refl.append((drum_x, ORANGE, 0.6 * fire, 90))
    if flare_light > 0: refl.append((flare_x, FLARE, 0.8 * flare_light, 120))
    if MOODS[mood]["moon"]: refl.append((1060, (0.8, 0.8, 1.0), 0.35, 60))
    water(c, t, HORIZON, mood, refl=refl, seed=3, calm=0.6)
    if eyes > 0:
        rng = random.Random(eye_seed)
        for i in range(14):
            x = rng.uniform(40, W - 40); y = rng.uniform(HORIZON + 30, ROOF_Y - 12)
            a = eyes
            if fire > 0: a *= clamp(abs(x - drum_x) / 260)
            if flare_light > 0: a *= clamp(abs(x - flare_x) / 330 * (1.4 - 0.4 * flare_light) - 0.2)
            under_eyes(c, x, y, 6 + (y - HORIZON) * 0.08, t, a * clamp((t * 1.5) - i * 0.06 + 0.4), i + eye_seed, 0.3)
    m = MOODS[mood]
    deck = mixc(m["bld"], (0, 0, 0), 0.15)
    c.set_source_rgb(*deck); c.rectangle(-400, ROOF_Y, W + 800, H); c.fill()
    c.set_source_rgb(*mixc(deck, (0.5, 0.45, 0.6), 0.25)); c.rectangle(-400, ROOF_Y - 6, W + 800, 8); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25)
    for k in range(8):
        c.rectangle(-400 + k * 260, ROOF_Y + 30 + (k % 2) * 40, 160, 3); c.fill()
    hx, hy = roof_hut(c, hut_x, ROOF_Y, 1.25, door, col=mixc(m["bld"], (0, 0, 0), 0.05))
    antenna(c, hut_x + 40, ROOF_Y - 120, 110, mixc(m["bld"], (0, 0, 0), 0.1), t)
    if tank: water_tank(c, 1150, ROOF_Y, 1.1, mixc(m["bld"], (0, 0, 0), 0.1))
    if show_radio:
        c.set_source_rgb(*mixc(m["bld"], (0.2, 0.15, 0.1), 0.4)); c.rectangle(300, ROOF_Y - 40, 70, 40); c.fill()
        radio(c, 335, ROOF_Y - 40, 0.55, t, radio_talk)
    for it in deck_items: it(c, t)
    if fire > 0 or drum_x is not None:
        drum(c, drum_x, ROOF_Y, 1.0, t, fire)
    return hx

def wide_bld(c, t, mood="night", wl=3.5, x=440, w=400, gy=760, fh=64, floors=6, neighbors=True, eyes=0.0, eye_rows=1,
             refl=(), lit=(), raft=None, fire=0.0, flare=0.0, flare_xy=None, beam=True, beam_ang=None, eye_spread=None, eye_depth=(60, 14),
             numbers=True, far=True):
    sky(c, t, mood)
    wy = wl_y(gy, fh, wl)
    if far: far_city(c, t, wy, mood, spire_x=1080, beam=beam and mood != "day", beam_ang=beam_ang, spire_scale=0.75)
    if neighbors:
        building(c, -60, 330, gy, 9, fh, mood, seed=2, wall=mixc(MOODS[mood]["bld"], (0, 0, 0), 0.25))
        building(c, 930, 300, gy, 5, fh, mood, seed=3, wall=mixc(MOODS[mood]["bld"], (0, 0, 0), 0.2))
    top = building(c, x, w, gy, floors, fh, mood, numbers=numbers, seed=1, lit=lit)
    roof_y = top
    c.set_source_rgb(*mixc(MOODS[mood]["bld"], (0, 0, 0), 0.25)); c.rectangle(x + 20, top - 50, 60, 50); c.fill()
    if fire > 0: drum(c, x + w - 70, top, 0.6, t, fire)
    rf = list(refl)
    if fire > 0: rf.append((x + w - 70, ORANGE, 0.5 * fire, 70))
    if flare > 0 and flare_xy: rf.append((flare_xy[0], FLARE, 0.8 * flare, 110))
    if raft is not None:
        rx = raft
    water(c, t, wy, mood, refl=rf, seed=5)
    if raft is not None:
        raft_side(c, rx, wy, 0.55, t)
        c.set_source_rgba(0.6, 0.55, 0.45, 0.8); c.set_line_width(2)
        c.move_to(rx - 40, wy - 8); c.line_to(x + w - 10, wl_y(gy, fh, 4.3)); c.stroke()
    if eyes > 0:
        xs = eye_spread or [x - 120 + i * 62 for i in range(int((w + 240) / 62))]
        lights = []
        if fire > 0: lights.append((x + w - 70, 260))
        if flare > 0 and flare_xy: lights.append((flare_xy[0], 380 * flare))
        for r_ in range(eye_rows):
            eyes_rise(c, t, wy, [xx + r_ * 31 for xx in xs], eye_depth[0] + r_ * 50, eye_depth[1] + r_ * 30, eyes, s=11 - r_ * 2, seed=r_ * 40, body=0.5, lit=lights)
    return dict(roof=roof_y, wy=wy, x=x, w=w, gy=gy, fh=fh)

def clock_set(c, t, mood="night", strike=0.0, hour=11.95, wl_y_=600, eyes=0.0):
    sky(c, t, mood, moon_xy=(1050, 120))
    far_city(c, t, wl_y_, mood, spire_x=None)
    cy = clock_tower(c, 470, 760, 1.0, t, mood, strike, hour)
    water(c, t, wl_y_, mood, refl=((470, GOLD, 0.35 + 0.4 * strike, 120), (1050, (0.8, 0.8, 1), 0.3, 50)), seed=8)
    if eyes > 0:
        eyes_rise(c, t, wl_y_, [700 + i * 85 for i in range(7)], 70, 18, eyes, s=12, seed=5, body=0.5)
    return cy

def stair_set(c, t, wl=3.5, eyes=0.0, light=0.3, door_light=1.0, floor_top=6, fh=210, top_y=40, flare_xy=None):
    """Interior stairwell, side cutaway. Floors floor_top..down; returns function floor->landing y."""
    c.set_source_rgb(0.055, 0.055, 0.07); c.paint()
    def ly(f): return top_y + (floor_top - f) * fh + fh
    for f in range(floor_top, floor_top - 5, -1):
        y = ly(f)
        c.set_source_rgb(0.12, 0.12, 0.15); c.rectangle(0, y, W, 14); c.fill()
        text(c, str(f), 120, y - fh * 0.45, 80, (0.7, 0.68, 0.6), 0.5, shadow=False)
        c.set_source_rgb(0.1, 0.1, 0.13)
        c.move_to(300, y); c.line_to(980, y + fh); c.line_to(980, y + fh + 14); c.line_to(300, y + 14); c.close_path(); c.fill()
        c.set_source_rgba(0.35, 0.35, 0.4, 0.6); c.set_line_width(3)
        c.move_to(300, y - 70); c.line_to(980, y + fh - 70); c.stroke()
        for k in range(8):
            xx = 300 + k * 85; c.move_to(xx, y - 70 + k * fh * 85 / 680); c.line_to(xx, y + k * fh * 85 / 680); c.stroke()
    glow(c, 640, -40, 520, GOLD, 0.2 * door_light)
    glow(c, 640, 300, 700, (0.6, 0.6, 0.8), 0.06 * light)
    if flare_xy:
        glow(c, flare_xy[0], flare_xy[1], 520, FLARE, 0.28)
    wy = top_y + (floor_top - wl) * fh + fh
    water(c, t, wy, "night", refl=((640, GOLD, 0.2 * door_light, 200),), seed=12, alpha=0.9)
    if eyes > 0:
        lights = [(flare_xy[0], 380)] if flare_xy else []
        eyes_rise(c, t, wy, [380, 520, 690, 820, 940], 120, 26, eyes, s=16, seed=8, body=0.8, lit=lights)
    return ly, wy

def across_set(c, t, mood="day", wl=2.5, shadow=True, gy=760, fh=64, eyes=0.0, ex=(560, 640)):
    """Two buildings across a flooded street, side view. Left = yours (x 0..380), right = theirs (x 900..1280)."""
    sky(c, t, mood)
    wy = wl_y(gy, fh, wl)
    far_city(c, t, wy, mood, spire_x=700, beam=False, spire_scale=0.5)
    building(c, -40, 420, gy, 6, fh, mood, seed=1)
    building(c, 900, 420, gy, 6, fh, mood, seed=4, wall=mixc(MOODS[mood]["bld"], (0.2, 0.2, 0.25), 0.15))
    water(c, t, wy, mood, seed=6)
    if shadow:
        c.set_source_rgba(0, 0, 0.02, 0.45)
        c.move_to(380, wy); c.line_to(660, wy); c.line_to(560, H); c.line_to(380, H); c.close_path(); c.fill()
    if eyes > 0:
        for i, x in enumerate(ex): under_eyes(c, x, wy + 30 + i * 8, 13, t, eyes, i + 3, 0.6)
    return wy, wl_y(gy, fh, 6)

def ledge_set(c, t, mood="day", wl=2.5, gy=1300, fh=230, x0=-100, eyes=0.0):
    """Close on the wall: floors as big bands. Returns (water y, func floor->sill y)."""
    sky(c, t, mood)
    m = MOODS[mood]
    c.set_source_rgb(*m["bld"]); c.rectangle(0, 0, W, H); c.fill()
    def sill(f): return gy - (f - 1) * fh - fh * 0.22
    for f in range(1, 9):
        y = gy - f * fh
        c.set_source_rgba(0, 0, 0, 0.3); c.rectangle(0, y - 4, W, 6); c.fill()
        for wx in (250, 760):
            c.set_source_rgb(0.02, 0.02, 0.05); c.rectangle(wx, y + fh * 0.18, 160, fh * 0.6); c.fill()
            c.set_source_rgb(*mixc(m["bld"], (0.6, 0.6, 0.65), 0.2)); c.rectangle(wx - 14, sill(f), 188, 12); c.fill()
        text(c, str(f), 100, y + fh * 0.62, 110, (0.9, 0.88, 0.8), 0.75, shadow=False)
    wy = gy - wl * fh
    water(c, t, wy, mood, seed=10)
    if eyes > 0:
        for i, x in enumerate((420, 600, 900)): under_eyes(c, x, wy + 50 + i * 20, 20, t, eyes, i, 0.6)
    return wy, sill

def td_view(K):
    return K.view

def td_set(c, t, K, mood="night", wl=3.5, lights=(), eyes=(), eye_k=1.0, beam=True, beam_ang=None):
    city_td(c, t, K.view, wl, mood, lights=lights, eyes=eyes, eye_k=eye_k, spire_beam=beam, beam_ang=beam_ang)

def you_roof_td():
    x, y, w, h = YOU_BLD
    return x + w / 2, y + h / 2

def ring_eyes(cx, cy, r, n, seed=0, jitter=40):
    rng = random.Random(seed)
    return [(cx + (r + rng.uniform(-jitter, jitter)) * math.cos(i * 2 * PI / n + rng.uniform(-0.1, 0.1)),
             cy + (r + rng.uniform(-jitter, jitter)) * math.sin(i * 2 * PI / n + rng.uniform(-0.1, 0.1))) for i in range(n)]
