# The Waterline - procedural sound design + score + mixer (numpy/scipy). 48 kHz stereo.
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly

SR = 48000
_rng = np.random.default_rng(7)

def secs(n): return np.arange(n) / SR
def nz(sec, rng=None): return (rng or _rng).standard_normal(max(1, int(round(sec * SR)))).astype(np.float64)
def _sos(kind, f, order=2):
    return butter(order, f, btype=kind, fs=SR, output="sos")
def lp(x, f, o=2): return sosfilt(_sos("low", min(f, SR / 2 - 100), o), x)
def hp(x, f, o=2): return sosfilt(_sos("high", f, o), x)
def bp(x, lo, hi, o=2): return sosfilt(_sos("band", [lo, min(hi, SR / 2 - 100)], o), x)
def ad(n, a=0.005, d=0.3):
    t = secs(n); return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))
def asr(n, a=0.3, r=0.3):
    t = secs(n); T = n / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.clip((T - t) / max(r, 1e-4), 0, 1)
def sweep(f0, f1, sec, kind="exp"):
    n = int(round(sec * SR))
    f = np.geomspace(f0, f1, n) if kind == "exp" else np.linspace(f0, f1, n)
    return 2 * np.pi * np.cumsum(f) / SR
def saw(ph, harm=12):
    return sum(np.sin(ph * h) / h for h in range(1, harm + 1))
def norm(x, p=1.0):
    m = np.max(np.abs(x)) + 1e-9; return x / m * p

# ---------------- sound effects (mono) ----------------
def bell(nominal=262.0, dur=7.0):
    n = int(round(dur * SR)); t = secs(n)
    parts = [(0.5, 0.55, 6.5), (1.0, 0.6, 4.5), (1.19, 0.55, 3.2), (1.5, 0.25, 2.6), (2.0, 0.75, 2.2), (2.51, 0.3, 1.4),
             (2.66, 0.22, 1.2), (3.01, 0.2, 1.0), (4.17, 0.12, 0.6), (5.43, 0.08, 0.4)]
    x = np.zeros(n)
    for r, a, d in parts:
        f = nominal * r
        x += a * (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * (f + 0.8) * t)) * np.exp(-t / d)
    strike = bp(nz(0.05), 1500, 6000) * ad(int(round(0.05 * SR)), 0.0005, 0.01)
    x[:len(strike)] += strike * 2
    x *= np.minimum(1, t / 0.002)
    return norm(x, 0.9)

def tick(f=2600):
    n = int(round(0.04 * SR)); return bp(nz(0.04), f * 0.7, f * 1.4) * ad(n, 0.0003, 0.006) * 3 + np.sin(2 * np.pi * f * secs(n)) * ad(n, 0.0003, 0.004) * 0.4

def impact(size=1.0, tail=1.2):
    n = int(round((0.6 + tail) * SR)); t = secs(n)
    sub = np.sin(sweep(70, 32, n / SR)) * ad(n, 0.002, 0.35 * size)
    body = lp(nz(n / SR), 300) * ad(n, 0.001, 0.09 * size) * 3
    trans = bp(nz(n / SR), 1500, 8000) * ad(n, 0.0002, 0.012) * 1.5
    tl = lp(nz(n / SR), 900) * ad(n, 0.05, tail * 0.45) * 0.25
    return norm(sub * 1.1 + body + trans + tl, 0.95)

def braam(f=55.0, dur=3.5):
    n = int(round(dur * SR)); t = secs(n); x = np.zeros(n)
    for m, a in ((1, 1), (1.5, 0.6), (2, 0.7), (3, 0.3)):
        for det in (-0.6, 0.6):
            x += a * saw(2 * np.pi * (f * m + det) * t, 10)
    x = lp(x, 700) * ad(n, 0.03, dur * 0.4)
    x += np.sin(2 * np.pi * f * 0.5 * t) * ad(n, 0.01, dur * 0.35) * 2
    return norm(x, 0.9)

def splash(size=1.0):
    d = 0.5 + 0.6 * size; n = int(round(d * SR))
    x = bp(nz(d), 250, 5000) * ad(n, 0.004, 0.14 * size + 0.05) * 1.5
    x += lp(nz(d), 200) * ad(n, 0.002, 0.08 * size) * 2
    x += np.sin(sweep(160, 50, d)) * ad(n, 0.002, 0.1 * size) * 0.6
    r = np.random.default_rng(int(size * 100))
    for k in range(int(25 * size)):
        st = int(r.uniform(0.05, d * 0.9) * SR); ln = int(round(0.012 * SR))
        if st + ln >= n: continue
        f = r.uniform(1500, 4500)
        x[st:st + ln] += np.sin(sweep(f, f * 1.6, ln / SR)) * ad(ln, 0.001, 0.004) * r.uniform(0.1, 0.35)
    return norm(x, 0.9)

def plop():
    n = int(round(0.25 * SR))
    return norm(np.sin(sweep(1100, 280, 0.25)) * ad(n, 0.001, 0.04) + bp(nz(0.25), 400, 3000) * ad(n, 0.001, 0.02) * 0.5, 0.8)

def bubbles(dur=1.2, rate=14):
    n = int(round(dur * SR)); x = np.zeros(n); r = np.random.default_rng(int(dur * 77))
    for k in range(int(rate * dur)):
        st = int(r.uniform(0, dur * 0.95) * SR); ln = int(r.uniform(0.02, 0.06) * SR)
        if st + ln >= n: continue
        f = r.uniform(180, 700)
        x[st:st + ln] += np.sin(sweep(f, f * 1.8, ln / SR)) * ad(ln, 0.002, ln / SR / 3) * r.uniform(0.3, 1)
    return norm(x * asr(n, 0.05, dur * 0.6), 0.8)

def surge(dur=4.0):
    """The water rising one floor: rushing swell, groan, wash."""
    n = int(round(dur * SR)); t = secs(n)
    e = np.interp(t, [0, dur * 0.55, dur * 0.7, dur], [0.0, 0.8, 1.0, 0.0]) ** 1.5
    rush = (lp(nz(dur), 900) * 1.2 + bp(nz(dur), 300, 2500) * 0.5) * e
    sub = np.sin(2 * np.pi * (38 + 4 * np.sin(2 * np.pi * 0.7 * t)) * t) * e * 1.2
    groan = lp(saw(sweep(110, 55, dur, "lin") + 0.3 * np.sin(2 * np.pi * 5 * t), 8), 600) * e * 0.35
    wash = bp(nz(dur), 500, 4000) * np.interp(t, [0, dur * 0.65, dur * 0.72, dur], [0, 0, 0.9, 0]) * 0.8
    return norm(rush + sub + groan + wash, 0.95)

def riser(dur=3.0):
    n = int(round(dur * SR)); t = secs(n); u = t / dur
    x = bp(nz(dur), 200, 900) * (1 - u) * u * 2 + bp(nz(dur), 900, 3500) * u ** 2 + bp(nz(dur), 3500, 9000) * u ** 4
    x += np.sin(sweep(120, 900, dur)) * u ** 2 * 0.25
    return norm(x * np.minimum(1, (dur - t) / 0.03), 0.8)

def whoosh(dur=0.7, lo=300, hi=3000):
    n = int(round(dur * SR)); t = secs(n); e = np.sin(np.pi * t / dur) ** 2
    a = bp(nz(dur), lo, lo * 3) * np.clip(1 - t / dur * 1.5, 0, 1)
    b = bp(nz(dur), hi / 3, hi) * np.clip(t / dur * 1.5 - 0.2, 0, 1)
    return norm((a + b) * e, 0.85)

def thunder(dur=5.0):
    n = int(round(dur * SR)); t = secs(n)
    crack = bp(nz(dur), 800, 7000) * ad(n, 0.001, 0.12) * 2
    rum = lp(nz(dur), 140, 4) * np.interp(t, [0, 0.2, 1.0, dur], [0, 1, 0.7, 0]) * (0.6 + 0.4 * lp(np.abs(nz(dur)), 3)) * 3
    return norm(crack + rum, 0.95)

def flare_ignite():
    d = 0.9; n = int(round(d * SR)); t = secs(n)
    scrape = bp(nz(d), 2000, 7000) * np.interp(t, [0, 0.02, 0.18, 0.22, d], [0, 1, 0.8, 0, 0]) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 37 * t)))
    pop = lp(nz(d), 500) * ad(n, 0.001, 0.05) * 2
    pop = np.roll(pop, int(round(0.22 * SR))); pop[:int(round(0.22 * SR))] = 0
    hiss = hp(nz(d), 2500) * np.clip((t - 0.22) / 0.1, 0, 1) * 0.6
    return norm(scrape + pop + hiss, 0.9)

def flare_hiss(dur=4.0, seed=3):
    n = int(round(dur * SR)); t = secs(n); r = np.random.default_rng(seed)
    x = hp(nz(dur, r), 2200) * (0.7 + 0.3 * lp(nz(dur, r), 8) * 3)
    for k in range(int(dur * 9)):
        st = int(r.uniform(0, dur - 0.05) * SR); ln = int(round(0.01 * SR))
        x[st:st + ln] += bp(nz(0.01, r), 1500, 6000)[:ln] * r.uniform(1, 3)
    return x * asr(n, 0.15, 0.4) * 0.5

def crackle(dur=4.0, seed=4, rate=12):
    n = int(round(dur * SR)); r = np.random.default_rng(seed)
    x = lp(nz(dur, r), 600) * 0.25
    for k in range(int(dur * rate)):
        st = int(r.uniform(0, dur - 0.03) * SR); ln = int(r.uniform(0.003, 0.02) * SR)
        x[st:st + ln] += bp(nz(ln / SR + 0.01, r), 800, 7000)[:ln] * r.uniform(0.5, 3)
    return x * asr(n, 0.3, 0.3)

def door_slam(metal=True):
    d = 1.2; n = int(round(d * SR)); t = secs(n)
    x = impact(0.6, 0.6)[:n] if len(impact(0.6, 0.6)) >= n else np.pad(impact(0.6, 0.6), (0, n))[:n]
    if metal:
        for f in (420, 655, 1130):
            x += np.sin(2 * np.pi * f * t) * ad(n, 0.001, 0.35) * 0.15
    return norm(x, 0.95)

def thump(f=60, d=0.25):
    n = int(d * 4 * SR)
    return norm(np.sin(sweep(f * 2.2, f, n / SR)) * ad(n, 0.002, d) + lp(nz(n / SR), 300) * ad(n, 0.001, 0.04), 0.9)

def door_bang():
    d = 0.9; n = int(round(d * SR)); t = secs(n)
    x = thump(55, 0.18)[:n]; x = np.pad(x, (0, max(0, n - len(x))))[:n]
    for f in (310, 470, 890):
        x += np.sin(2 * np.pi * f * t) * ad(n, 0.001, 0.2) * 0.12
    x += bp(nz(d), 1000, 5000) * ad(n, 0.001, 0.05) * 0.3
    return norm(x, 0.9)

def step(kind="concrete", seed=0):
    r = np.random.default_rng(seed); d = 0.2; n = int(round(d * SR))
    x = lp(nz(d, r), 400) * ad(n, 0.002, 0.03) * 2 + bp(nz(d, r), 1500, 5000) * ad(n, 0.001, 0.01) * 0.6
    if kind == "metal":
        x += np.sin(2 * np.pi * r.uniform(900, 1400) * secs(n)) * ad(n, 0.001, 0.06) * 0.3
    if kind == "wet":
        x += splash(0.15)[:n] * 0.4 if len(splash(0.15)) >= n else 0
    return norm(x, 0.7)

def footsteps(dur, rate=1.8, kind="concrete"):
    n = int(round(dur * SR)); x = np.zeros(n); k = 0; tt = 0.05
    while tt < dur - 0.2:
        s = step(kind, k); st = int(tt * SR); ln = min(len(s), n - st); x[st:st + ln] += s[:ln] * (0.8 + 0.2 * (k % 2)); k += 1
        tt += 1 / rate
    return x

def growl(dur=2.0, f0=88, seed=5):
    n = int(round(dur * SR)); t = secs(n); r = np.random.default_rng(seed)
    jit = lp(nz(dur, r), 6) * 25
    ph = 2 * np.pi * np.cumsum(f0 + jit) / SR
    src = saw(ph, 20)
    am = 0.55 + 0.45 * np.clip(lp(nz(dur, r), 30) * 4, -1, 1)
    x = bp(src * am, 150, 1400) + bp(nz(dur, r), 200, 900) * 0.25 * am
    return norm(x * asr(n, 0.15, 0.25), 0.8)

def bark(seed=0):
    r = np.random.default_rng(seed); d = 0.22; n = int(round(d * SR))
    f0 = r.uniform(380, 460)
    src = saw(sweep(f0, f0 * 0.62, d), 25)
    x = bp(src, 350, 3200) + bp(nz(d, r), 600, 2500) * 0.35
    x = x * ad(n, 0.004, 0.06)
    return norm(x, 0.85)

def whimper(seed=0):
    d = 0.55; n = int(round(d * SR)); t = secs(n)
    f = np.interp(t, [0, 0.2, 0.55], [850, 1250, 700]) + 30 * np.sin(2 * np.pi * 9 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return norm(x * asr(n, 0.05, 0.25), 0.5)

def radio_static(dur=1.0):
    n = int(round(dur * SR))
    return bp(nz(dur), 1200, 5000) * (0.6 + 0.4 * lp(nz(dur), 20) * 4) * asr(n, 0.02, 0.05) * 0.5

def radio_click():
    n = int(round(0.03 * SR)); return bp(nz(0.03), 800, 6000) * ad(n, 0.0002, 0.004) * 2

def heartbeat(dur, bpm=62, g=1.0):
    n = int(round(dur * SR)); x = np.zeros(n); k = 0.0
    while k < dur - 0.6:
        for off, a in ((0, 1), (0.22, 0.65)):
            s = thump(48, 0.12); st = int((k + off) * SR); ln = min(len(s), n - st)
            if ln > 0: x[st:st + ln] += s[:ln] * a * g
        k += 60 / bpm
    return x

def knock(seed=0):
    r = np.random.default_rng(seed); d = 0.25; n = int(round(d * SR)); t = secs(n)
    f = r.uniform(550, 750)
    x = (np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * f * 1.62 * t)) * ad(n, 0.0005, 0.05)
    x += bp(nz(d, r), 1500, 6000) * ad(n, 0.0002, 0.006) * 1.2 + lp(nz(d, r), 250) * ad(n, 0.001, 0.03)
    return norm(x, 0.8)

def eyes_open():
    """Signature cue when the red eyes appear: reversed shimmer swell + low pulse."""
    d = 1.6; n = int(round(d * SR)); t = secs(n)
    sh = sum(np.sin(2 * np.pi * f * t + i) for i, f in enumerate((1760, 1864.7, 2349.3, 2489))) * 0.25
    e = np.interp(t, [0, 1.1, 1.18, d], [0, 1, 0.3, 0]) ** 2
    low = np.sin(2 * np.pi * 46 * t) * np.interp(t, [0, 1.1, 1.2, d], [0, 0, 1, 0])
    rev = bp(nz(d), 400, 4000) * np.interp(t, [0, 1.1, 1.15, d], [0, 0.6, 0, 0]) ** 2
    return norm(sh * e + low * 0.9 + rev, 0.8)

def paddle(seed=0):
    r = np.random.default_rng(seed); d = 0.8; n = int(round(d * SR)); t = secs(n)
    x = bp(nz(d, r), 300, 2500) * np.interp(t, [0, 0.1, 0.4, d], [0, 1, 0.3, 0]) * 0.8
    x += bubbles(0.8, 8)[:n] * 0.3
    return norm(x, 0.7)

def wood_thud():
    d = 0.6; n = int(round(d * SR)); t = secs(n)
    x = thump(70, 0.15)[:n]; x = np.pad(x, (0, max(0, n - len(x))))[:n]
    x += (np.sin(2 * np.pi * 180 * t) + 0.5 * np.sin(2 * np.pi * 290 * t)) * ad(n, 0.001, 0.12) * 0.5
    return norm(x, 0.95)

def sting(chord=(110, 130.8, 164.8), dur=3.0):
    n = int(round(dur * SR)); t = secs(n); x = np.zeros(n)
    for f in chord:
        x += lp(saw(2 * np.pi * f * t, 14), 1800) * ad(n, 0.004, dur * 0.35)
        x += np.sin(2 * np.pi * f * 2 * t) * ad(n, 0.002, 0.6) * 0.3
    x += np.sin(2 * np.pi * chord[0] / 2 * t) * ad(n, 0.003, 0.9) * 1.5
    return norm(x, 0.9)

def piano_note(f, dur=2.5, v=1.0):
    n = int(round(dur * SR)); t = secs(n)
    x = (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.5) + 0.2 * np.sin(6 * np.pi * f * t) * np.exp(-t / 0.3))
    return x * ad(n, 0.003, dur * 0.35) * v

SFX = {
    "bell": lambda **k: bell(k.get("f", 262), k.get("dur", 7)),
    "tick": lambda **k: tick(k.get("f", 2600)),
    "impact": lambda **k: impact(k.get("size", 1), k.get("tail", 1.2)),
    "braam": lambda **k: braam(k.get("f", 55), k.get("dur", 3.5)),
    "splash": lambda **k: splash(k.get("size", 1)),
    "plop": lambda **k: plop(),
    "bubbles": lambda **k: bubbles(k.get("dur", 1.2), k.get("rate", 14)),
    "surge": lambda **k: surge(k.get("dur", 4)),
    "riser": lambda **k: riser(k.get("dur", 3)),
    "whoosh": lambda **k: whoosh(k.get("dur", 0.7), k.get("lo", 300), k.get("hi", 3000)),
    "thunder": lambda **k: thunder(k.get("dur", 5)),
    "ignite": lambda **k: flare_ignite(),
    "hiss": lambda **k: flare_hiss(k.get("dur", 4), k.get("seed", 3)),
    "crackle": lambda **k: crackle(k.get("dur", 4), k.get("seed", 4), k.get("rate", 12)),
    "slam": lambda **k: door_slam(k.get("metal", True)),
    "bang": lambda **k: door_bang(),
    "thump": lambda **k: thump(k.get("f", 60), k.get("d", 0.25)),
    "steps": lambda **k: footsteps(k.get("dur", 2), k.get("rate", 1.8), k.get("kind", "concrete")),
    "growl": lambda **k: growl(k.get("dur", 2), k.get("f0", 88), k.get("seed", 5)),
    "bark": lambda **k: bark(k.get("seed", 0)),
    "whimper": lambda **k: whimper(),
    "static": lambda **k: radio_static(k.get("dur", 1)),
    "click": lambda **k: radio_click(),
    "heart": lambda **k: heartbeat(k.get("dur", 4), k.get("bpm", 62)),
    "knock": lambda **k: knock(k.get("seed", 0)),
    "eyes": lambda **k: eyes_open(),
    "paddle": lambda **k: paddle(k.get("seed", 0)),
    "woodthud": lambda **k: wood_thud(),
    "sting": lambda **k: sting(tuple(k.get("chord", (110, 130.8, 164.8))), k.get("dur", 3)),
    "piano": lambda **k: piano_note(k.get("f", 440), k.get("dur", 2.5)),
}

# ---------------- ambience beds (stereo, full length) ----------------
def _bed(n, fn):
    r = np.random.default_rng(len(_BED_CACHE) + 11)
    return np.stack([fn(n, r), fn(n, np.random.default_rng(int(r.integers(1e9))))], axis=1)
_BED_CACHE = {}
def amb_water(n, r):
    t = secs(n); x = lp(r.standard_normal(n), 380) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * t + r.uniform(0, 6)))
    laps = np.zeros(n)
    for k in range(int(n / SR * 0.8)):
        st = int(r.uniform(0, n / SR - 1) * SR); ln = int(round(0.5 * SR))
        laps[st:st + ln] += bp(r.standard_normal(ln), 180, 900) * np.sin(np.pi * secs(ln) / 0.5) ** 2 * r.uniform(0.5, 1.2)
    return x * 1.6 + laps * 0.5
def amb_wind(n, r):
    t = secs(n); lfo = 0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * t + r.uniform(0, 6))
    return bp(r.standard_normal(n), 180, 500) * (1 - lfo) * 1.4 + bp(r.standard_normal(n), 400, 1200) * lfo * 0.9
def amb_rain(n, r):
    x = hp(r.standard_normal(n), 1800) * 0.35 + bp(r.standard_normal(n), 500, 2500) * 0.25
    for k in range(int(n / SR * 30)):
        st = int(r.uniform(0, n / SR - 0.02) * SR); ln = int(round(0.006 * SR))
        x[st:st + ln] += bp(r.standard_normal(ln + 200), 2000, 8000)[:ln] * r.uniform(0.3, 1.2)
    return x
def amb_fire(n, r): return crackle(n / SR, int(r.integers(1000)), 10)[:n] * 0.9
def amb_room(n, r):
    t = secs(n); x = lp(r.standard_normal(n), 160) * 0.8
    for k in range(int(n / SR * 0.3)):
        st = int(r.uniform(0, n / SR - 0.3) * SR); d = plop()[:int(round(0.25 * SR))] * 0.25
        x[st:st + len(d)] += d
    return x
def amb_deep(n, r):
    t = secs(n)
    return (np.sin(2 * np.pi * 41 * t) * 0.6 + np.sin(2 * np.pi * 41.7 * t) * 0.5) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t)) + lp(r.standard_normal(n), 90) * 0.6
AMB = dict(water=amb_water, wind=amb_wind, rain=amb_rain, fire=amb_fire, room=amb_room, deep=amb_deep)
AMB_GAIN = dict(water=0.05, wind=0.035, rain=0.05, fire=0.06, room=0.03, deep=0.04)

# ---------------- score ----------------
def n2f(n): return 440.0 * 2 ** ((n - 69) / 12)
MOODS = {
    # chords as MIDI note lists, seconds per chord, extras
    "dread":   dict(ch=[[38, 45, 53, 64], [34, 46, 53, 62], [31, 43, 50, 58, 62], [33, 45, 52, 61]], sec=8, pulse=None, lpf=700, gain=1.0, shimmer=0.0),
    "mystery": dict(ch=[[40, 52, 59, 62, 66], [36, 52, 55, 59, 64], [33, 52, 57, 60, 64], [35, 51, 54, 57, 64]], sec=7, pulse=None, lpf=1400, gain=0.8, shimmer=0.5),
    "tension": dict(ch=[[33, 45, 52, 60], [29, 45, 53, 60], [26, 45, 53, 57], [28, 44, 52, 59]], sec=5.33, pulse=(90, [33, 45]), lpf=900, gain=0.9, shimmer=0.0),
    "panic":   dict(ch=[[33, 45, 48, 52], [34, 46, 49, 53], [33, 45, 48, 52], [31, 43, 50, 55]], sec=4, pulse=(126, [33, 45, 33, 40]), lpf=1100, gain=1.0, shimmer=0.0, stab=True),
    "tender":  dict(ch=[[36, 48, 55, 64], [31, 47, 55, 62], [33, 48, 57, 64], [29, 45, 53, 60]], sec=6, pulse=None, lpf=1600, gain=0.75, piano=True, shimmer=0.0),
    "hope":    dict(ch=[[36, 48, 55, 64, 67], [33, 48, 57, 64], [29, 48, 53, 60, 65], [31, 47, 55, 62, 67]], sec=6, pulse=None, lpf=2200, gain=0.8, piano=True, shimmer=0.3),
    "night":   dict(ch=[[36, 48, 51, 55, 62], [32, 48, 51, 56, 60], [29, 48, 53, 56, 60], [31, 47, 50, 55, 62]], sec=8, pulse=None, lpf=1000, gain=0.75, piano=True, shimmer=0.2),
    "silence": dict(ch=[], sec=8, pulse=None, lpf=500, gain=0.0),
}

def pad_chord(notes, dur, lpf, seed):
    n = int(round(dur * SR)); t = secs(n); x = np.zeros(n); r = np.random.default_rng(seed)
    for k, m in enumerate(notes):
        f = n2f(m)
        for det in (-0.004, 0.004):
            ph0 = r.uniform(0, 6)
            x += saw(2 * np.pi * f * (1 + det) * t + ph0, 8 if f < 200 else 5) * (1.3 if k == 0 else 0.8)
    x = lp(x, lpf)
    return x / max(1, len(notes))

def score_segment(mood, dur, seed=0):
    M = MOODS[mood]; n = int(round(dur * SR)); out = np.zeros(n)
    if not M["ch"] or M["gain"] <= 0: return out
    t = secs(n); sec = M["sec"]; nc = int(np.ceil(dur / sec)) + 1
    xf = 1.2
    for i in range(nc):
        st = i * sec; ln = sec + xf
        ch = M["ch"][i % len(M["ch"])]
        seg_ = pad_chord(ch, ln, M["lpf"], seed + i) * asr(int(round(ln * SR)), xf, xf)
        a = int(st * SR); b = min(n, a + len(seg_))
        if a >= n: break
        out[a:b] += seg_[:b - a]
        out[a:b] += np.sin(2 * np.pi * n2f(ch[0] - 12) * secs(b - a)) * 0.5 * asr(len(seg_), xf, xf)[:b - a]
    if M.get("pulse"):
        bpm, notes = M["pulse"]; step = 60 / bpm / 2; k = 0; tt = 0.0
        while tt < dur - 0.3:
            ci = int(tt // sec) % len(M["ch"]); root = M["ch"][ci][0]
            f = n2f(root + (12 if k % 4 == 2 else 0)); ln = int(round(0.22 * SR)); a = int(tt * SR)
            nt = lp(saw(2 * np.pi * f * secs(ln), 10), 420) * ad(ln, 0.003, 0.08) * (1.4 if k % 4 == 0 else 0.9)
            b = min(n, a + ln); out[a:b] += nt[:b - a]
            k += 1; tt += step
        if M.get("stab"):
            tt = 0.0
            while tt < dur - 1:
                ci = int(tt // sec) % len(M["ch"]); s_ = sting([n2f(m) for m in M["ch"][ci][:3]], 1.2) * 0.5
                a = int(tt * SR); b = min(n, a + len(s_)); out[a:b] += s_[:b - a]; tt += sec
    if M.get("piano"):
        r = np.random.default_rng(seed + 99); tt = 0.8
        while tt < dur - 2.5:
            ci = int(tt // sec) % len(M["ch"]); ch = M["ch"][ci]
            m = r.choice(ch[1:]) + 12
            nt = piano_note(n2f(m), 3.0, r.uniform(0.35, 0.6)); a = int(tt * SR); b = min(n, a + len(nt)); out[a:b] += nt[:b - a]
            tt += r.choice([1.5, 2.0, 3.0])
    if M.get("shimmer", 0) > 0:
        sh = sum(np.sin(2 * np.pi * f * t + i) for i, f in enumerate((1318.5, 1567.98, 1975.5)))
        out += sh * (0.5 + 0.5 * np.sin(2 * np.pi * 0.13 * t)) * 0.04 * M["shimmer"]
    return out * M["gain"]

# ---------------- voice processing ----------------
def to48(x24):
    return resample_poly(x24, 2, 1)

def room_ir(dur=0.45, seed=2, dec=0.09):
    n = int(round(dur * SR)); r = np.random.default_rng(seed)
    ir = r.standard_normal(n) * np.exp(-secs(n) / dec); ir = lp(ir, 3500); ir[0] = 0
    return ir / np.sqrt(np.sum(ir ** 2)) * 0.18

def proc_voice(x, kind="narrator"):
    x = hp(x, 75)
    if kind == "child":
        y = resample_poly(x, 20, 23)          # pitch up ~2.4 semitones (also slightly faster)
        y = lp(y, 7000)
        wet = fftconvolve(y, room_ir(1.2, 9, 0.3) * 1.2)[:len(y)]
        return y * 0.8 + wet
    if kind == "far":
        x = lp(bp(x, 150, 3800), 2600)
        wet = fftconvolve(x, room_ir(1.4, 5, 0.38) * 1.6)[:len(x)]
        return x * 0.7 + wet
    if kind == "radio":
        x = bp(x, 380, 3200, 3); x = np.tanh(x * 3.0) / 1.8
        x = x + radio_static(len(x) / SR)[:len(x)] * 0.05
        return x
    # gentle compression (RMS envelope)
    env = np.sqrt(np.maximum(lp(x ** 2, 12), 0) + 1e-9)
    thr = np.percentile(env, 70)
    gain = np.where(env > thr, (thr / env) ** 0.35, 1.0)
    x = x * gain
    wet = fftconvolve(x, room_ir())[:len(x)]
    return x + wet * 0.6

def duck_env(vo, depth=0.6, att=0.12, rel=0.6):
    """vo: mono voice track. returns gain curve for music (1 = no duck)."""
    a = np.abs(vo); hop = 480
    m = a[: len(a) // hop * hop].reshape(-1, hop).max(axis=1)
    m = np.concatenate([m, [0]])
    act = (m > 0.02).astype(float)
    g = np.zeros_like(act); cur = 0.0
    ka = 1 - np.exp(-hop / SR / att); kr = 1 - np.exp(-hop / SR / rel)
    for i, v in enumerate(act):
        cur += (v - cur) * (ka if v > cur else kr); g[i] = cur
    g = np.repeat(g, hop)[: len(vo)]
    if len(g) < len(vo): g = np.pad(g, (0, len(vo) - len(g)), constant_values=g[-1] if len(g) else 0)
    return 1 - depth * g
