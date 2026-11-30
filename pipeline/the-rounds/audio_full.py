import numpy as np, wave
SR = 44100
DUR = 675.0
N = int(SR * DUR)
out = np.zeros(N)
rng = np.random.default_rng(2)
ST = [0, 40, 100, 170, 230, 300, 360, 420, 480, 530, 580, 630]

def tt(n): return np.arange(n) / SR
def add(t0, sig, g=1.0):
    i = int(t0 * SR)
    if i >= N or i < 0: return
    sig = sig[: N - i]; out[i:i + len(sig)] += sig * g
def env(n, a=0.01, d=0.3):
    t = tt(n); return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def lowpass(x, k):
    k = max(1, int(k)); return np.convolve(x, np.ones(k) / k, mode="same")
def noise(sec): return rng.standard_normal(int(sec * SR))
def thump(t0, f=55, g=0.8, d=0.25):
    n = int(SR * d * 4); t = tt(n); fr = f * (1 + 1.5 * np.exp(-t * 30))
    add(t0, np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(n, 0.002, d), g)
def hit(t0, g=0.6):
    thump(t0, 60, g, 0.18); add(t0, lowpass(noise(0.3), 6) * env(int(0.3 * SR), 0.001, 0.06), g * 0.6)
def tick(t0, g=0.25, f=2200):
    n = int(0.05 * SR); add(t0, np.sin(2 * np.pi * f * tt(n)) * env(n, 0.0005, 0.01), g)
def whoosh(t0, g=0.3, d=0.4):
    x = noise(d); x = lowpass(x, 3) - lowpass(x, 30)
    add(t0, x * np.sin(np.linspace(0, np.pi, len(x))), g)
def crackle(t0, g=0.25, d=0.5):
    x = noise(d) - lowpass(noise(d), 4); add(t0, x * env(len(x), 0.002, d / 3), g)
def tone(t0, freqs, sec, g, a=0.5, d=None, saw=False):
    n = int(sec * SR); t = tt(n); s = np.zeros(n)
    for f in freqs:
        if saw:
            for h in range(1, 7): s += np.sin(2 * np.pi * f * h * t) / h
        else: s += np.sin(2 * np.pi * f * t)
    e = np.minimum(1, t / a) * np.minimum(1, (sec - t) / min(a, sec / 2))
    if d: e *= np.exp(-t / d)
    add(t0, s / len(freqs) * e, g)
def bed(t0, sec, g, kind="noise", lp=40):
    x = noise(sec)
    x = lowpass(x, lp) if kind == "noise" else lowpass(x, 3) - lowpass(x, 60)
    n = len(x); e = np.minimum(1, tt(n) / 0.5) * np.minimum(1, (sec - tt(n)) / 0.5)
    add(t0, x * e, g)
def drums(t0, t1, step=0.5, g=0.5, f=55):
    k = t0
    while k < t1: thump(k, f, g, 0.16); k += step
def heart(t0, t1, g=0.45):
    k = t0
    while k < t1: thump(k, 50, g); thump(k + 0.25, 45, g * 0.6); k += 1.0
def buzz(t0, sec, g, f0=110, f1=140):
    n = int(sec * SR); t = tt(n)
    b = np.sign(np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, n)) / SR)) * 0.5
    add(t0, lowpass(b, 8) * np.minimum(1, t / 0.3) * np.minimum(1, (sec - t) / 0.3), g)
def whistle(t0, g=0.18):
    n = int(0.7 * SR); tw = tt(n)
    wh = np.sin(2 * np.pi * np.cumsum(1800 + 25 * np.sin(2 * np.pi * 7 * tw)) / SR) * np.minimum(1, tw / 0.04) * np.minimum(1, (0.7 - tw) / 0.15)
    add(t0, wh, g)
def chirp(t0, g=0.05):
    n = int(0.12 * SR); t = tt(n)
    add(t0, np.sin(2 * np.pi * np.cumsum(3000 + 1500 * np.sin(2 * np.pi * 12 * t)) / SR) * env(n, 0.005, 0.05), g)

# ---------- drone bed driven by scene intensity ----------
t = tt(N)
pts = [(0, .25), (27, .35), (40, .45), (88, .6), (100, .85), (139, .5), (170, .3), (230, .8), (300, .45), (360, .75),
       (380, .4), (420, .9), (480, .45), (530, .8), (580, .95), (607, 1.0), (608, .05), (630, .35), (663, .25), (675, 0)]
inten = np.interp(t, [p[0] for p in pts], [p[1] for p in pts])
drone = np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 82.5 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * t))
out += drone * 0.1 * inten
out += lowpass(rng.standard_normal(N), 80) * 0.6 * inten

# ---------- scene 1 ----------
s = ST[0]
heart(s + 0.2, s + 17); hit(s + 0.9, 0.7); tone(s + 0.9, [110], 2.5, 0.05, 0.01, 0.8)
tone(s + 9, [65.4], 18, 0.12, 2.0, saw=True)
tone(s + 30, [100, 200], 9, 0.05, 0.02); thump(s + 30, 50, 0.6, 0.3)
for k in range(5): tick(s + 35 + k * 0.5, 0.2, 1200)
crackle(s + 39.6, 0.4)
# ---------- scene 2 ----------
s = ST[1]
for k in (0.5, 4.7, 30.3, 34.8): crackle(s + k, 0.35, 0.3)
for k in range(12): thump(s + 8.5 + k * 1.15, 42, 0.35, 0.35)
tone(s + 8, [73.4, 110], 14, 0.1, 2, saw=True)
tone(s + 22, [180], 1.5, 0.05, 0.2, 0.6, saw=True)
k = s + 30
while k < s + 48: tick(k, 0.22); k += 0.5
while k < s + 57: tick(k, 0.26); k += 0.24
for k in range(3): tick(s + 57 + k, 0.45, 1800)
# ---------- scene 3 ----------
s = ST[2]
hit(s, 1.0); bed(s, 39, 0.2, "crowd"); drums(s, s + 39, 0.5, 0.55); drums(s + 39, s + 61, 1.0, 0.3)
for k in [0.1, 1.4, 3.2, 19.4, 20.5, 21.6, 22.7, 23.8, 42.0]: hit(s + k, 0.6)
for k in range(14): hit(s + 6 + rng.uniform(0, 12), 0.2)
whoosh(s + 26.8, 0.4, 0.6); whoosh(s + 27.2, 0.3, 0.6)
for k in range(10): tick(s + 29.5 + k * 0.9, 0.18, 1400)
heart(s + 61, s + 67, 0.5); tick(s + 67, 0.3, 1400)
# ---------- scene 4 ----------
s = ST[3]
tone(s, [220, 261.6, 329.6], 36, 0.07, 3.0)
bed(s, 10, 0.12, "crowd")
thump(s + 23.2, 70, 0.4, 0.08)
for k in range(16): thump(s + 28.3 + k * 0.45, 70, 0.25, 0.06)
tone(s + 36, [523.3, 659.3, 784], 8, 0.05, 1.5)
whistle(s + 38.5, 0.07); whistle(s + 41.2, 0.05)
bed(s + 44, 10, 0.12, "crowd", 6)
tone(s + 44, [196, 233, 293.7], 16, 0.07, 3.0)
# ---------- scene 5 ----------
s = ST[4]
bed(s, 8, 0.25, "crowd"); drums(s, s + 37, 0.5, 0.55); drums(s + 45, s + 65, 0.5, 0.5)
for k in [0.8, 2.2, 3.6, 5.0, 6.4, 7.8, 9.2, 10.6]: hit(s + 13 + k, 0.5); tone(s + 13 + k, [2100, 3150], 0.6, 0.05, 0.002, 0.15)
for k in range(4): tick(s + 25 + k * 1.4 + 1.2, 0.3, 700)
thump(s + 35, 40, 1.0, 0.5); crackle(s + 35, 0.5, 1.2)
fire = lowpass(noise(35), 2) * (rng.random(int(35 * SR)) > 0.9985) * 6 + lowpass(noise(35), 40)
add(s + 35, fire * np.interp(tt(len(fire)), [0, 0.5, 30, 35], [0, 1, 0.8, 0]), 0.22)
hit(s + 37.05, 0.7); bed(s + 45, 10, 0.22, "crowd"); thump(s + 55.6, 60, 0.6, 0.1)
whoosh(s + 65, 0.35, 1.5)
tone(s + 13, [110, 164.8], 24, 0.08, 2, saw=True)
# ---------- scene 6 ----------
s = ST[5]
tone(s, [146.8, 174.6, 220], 16, 0.07, 3)
buzz(s + 8, 8, 0.06)
for k in range(12): buzz(s + 16.5 + k * 0.45, 0.15, 0.12, 300, 300)
buzz(s + 22, 13, 0.08, 110, 160); buzz(s + 35, 7, 0.04, 160, 100)
tone(s + 42, [110, 130.8, 164.8], 12, 0.1, 2.0, saw=True)
hit(s + 55, 1.2); crackle(s + 55, 0.6, 1.5)
# ---------- scene 7 ----------
s = ST[6]
for k in range(7): hit(s + 6 + k * 2, 0.7)
drums(s + 5, s + 20, 0.5, 0.45); hit(s + 20.2, 0.9)
heart(s + 26, s + 32, 0.6)
tone(s + 26, [220, 261.6, 329.6], 6, 0.08, 0.5)
tone(s + 33.1, [2100, 3150], 1.5, 0.12, 0.002, 0.4)
tone(s + 37, [146.8, 220, 293.7], 15, 0.08, 3)
crackle(s + 52.8, 0.35, 0.4)
# ---------- scene 8 ----------
s = ST[7]
for k in range(4): thump(s + 1.5 + k * 0.4, 70, 0.6, 0.08)
for k in range(15): thump(s + 6.2 + k * 0.38, 70, 0.5, 0.08); tick(s + 6.2 + k * 0.38, 0.05)
whoosh(s + 14.4, 0.4, 0.6); hit(s + 22.3, 1.0); drums(s + 18, s + 28, 0.5, 0.5)
bed(s + 28, 8, 0.1, "crowd", 6)
for k in range(5): hit(s + 36 + k * 2, 0.5); tick(s + 36 + k * 2, 0.35, 1400)
buzz(s + 46, 8, 0.12, 110, 220)
for k in range(14): thump(s + 54 + k * 0.4, 65, 0.4, 0.06)
tone(s, [55, 82.5, 110], 46, 0.1, 3, saw=True)
# ---------- scene 9 ----------
s = ST[8]
tone(s + 0.5, [3000], 32, 0.02, 2.0)
for k in range(4): thump(s + 25 + k * 2, 40, 0.6, 0.4)
for i, f in enumerate([110, 220]): tone(s + 33.3 + i * 0.02, [f, f * 2, f * 3], 6, 0.12, 0.005, 2.0)
tone(s + 36, [130.8, 155.6, 196], 9, 0.06, 2)
hit(s + 46, 0.9); whoosh(s + 45.8, 0.35)
# ---------- scene 10 ----------
s = ST[9]
for k in range(13): whoosh(s + 0.6 + k, 0.3, 0.25); hit(s + 0.75 + k, 0.35)
tone(s, [110, 116.5], 14, 0.07, 1, saw=True)
hit(s + 14.6, 1.0)
tone(s + 18, [3000], 8, 0.02, 1.0)
for k in range(20): thump(s + 26.2 + k * 0.38, 70, 0.4, 0.08)
crackle(s + 26.3, 0.35, 0.4)
tone(s + 37, [130.8, 164.8, 196, 261.6], 13, 0.13, 4, saw=True)
crackle(s + 44, 0.3, 6)
# ---------- scene 11 ----------
s = ST[10]
drums(s, s + 27.4, 0.5, 0.6); bed(s, 6, 0.1, "crowd", 6)
for k in range(4): tick(s + 6.3 + k, 0.4, 1600)
for k in range(10): thump(s + 10.3 + k * 0.55, 45, 0.6, 0.15)
buzz(s + 16, 11.4, 0.14, 120, 320)
tone(s, [110, 138.6, 164.8], 27.4, 0.13, 3, saw=True)
hit(s + 27.4, 1.4)
sh = noise(3); sh = sh - lowpass(sh, 4); add(s + 27.4, sh * env(len(sh), 0.001, 0.6), 0.5)
fire2 = lowpass(noise(6), 40); add(s + 28, fire2 * np.interp(tt(len(fire2)), [0, 0.3, 4, 6], [0, 1, 0.6, 0]), 0.2)
bed(s + 34, 8, 0.12, "crowd", 3)
for k in range(12): tick(s + 43.6 + k * 0.13, 0.15, rng.uniform(400, 3000))
thump(s + 46.8, 35, 1.0, 0.6); crackle(s + 46.8, 0.3, 0.6)
tone(s + 28.5, [261.6, 329.6, 392], 21.5, 0.1, 3)
# ---------- scene 12 ----------
s = ST[11]
tone(s, [196, 246.9, 293.7, 392], 33, 0.1, 3)
for k in range(30): chirp(s + 8 + rng.uniform(0, 25), 0.04)
whistle(s + 19.6, 0.2); whistle(s + 21.2, 0.05)
thump(s + 33.7, 50, 0.6, 0.3); tone(s + 33.7, [100, 200], 6, 0.05, 0.01)
tone(s + 34, [65.4], 8, 0.14, 1.0, saw=True)

out = np.tanh(out * 1.2) * 0.85
f = np.ones(N); f[-int(2 * SR):] = np.linspace(1, 0, int(2 * SR)); out *= f
with wave.open("/home/claude/vid/full/audio.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print("ok", float(np.abs(out).max()))
