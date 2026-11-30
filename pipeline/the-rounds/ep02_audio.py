# Episode 2 audio, modelled on audio_full.py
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

# ---------- Episode 2 score + SFX, keyed to ep02_shots.STARTS ----------
ST = [0, 40, 100, 170, 230, 290, 345, 405, 460, 515, 575, 630]
def tide(t0, sec, g=0.25):
    """rising golden fog: filtered noise swell + low shimmer"""
    x = lowpass(noise(sec), 25); n = len(x); e = np.interp(tt(n), [0, sec * 0.4, sec * 0.8, sec], [0, 1, 1, 0])
    add(t0, x * e, g * 2.5); tone(t0, [220, 277.2, 329.6, 440], sec, g * 0.25, sec * 0.3)
def lamp_on(t0, g=0.12): tone(t0, [1318.5, 1975.5], 0.6, g, 0.005, 0.25)
def lamp_out(t0, g=0.1):
    n = int(0.25 * SR); add(t0, lowpass(noise(0.25), 3) * env(n, 0.002, 0.06), g * 3); tone(t0, [660], 0.3, g * 0.4, 0.005, 0.08)
def call(t0, g=0.2, pitch=1.0):  # short-long whistle call
    for dt, ln in ((0, 0.18), (0.32, 0.65)):
        n = int(ln * SR); tw = tt(n)
        wh = np.sin(2 * np.pi * np.cumsum(1800 * pitch + 25 * np.sin(2 * np.pi * 7 * tw)) / SR) * np.minimum(1, tw / 0.02) * np.minimum(1, (ln - tw) / 0.06)
        add(t0 + dt, wh, g)

t = tt(N)
pts = [(0, .25), (26, .35), (40, .45), (100, .8), (131, .9), (160, .5), (170, .3), (230, .5), (245, .8), (290, .3), (345, .25),
       (376, .5), (405, .35), (440, .6), (460, .9), (515, .5), (545, .85), (575, 1.0), (583, .6), (620, .3), (630, .2),
       (651, .5), (667, .3), (675, 0)]
inten = np.interp(t, [p[0] for p in pts], [p[1] for p in pts])
drone = np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 82.5 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * t))
out += drone * 0.1 * inten
out += lowpass(rng.standard_normal(N), 80) * 0.6 * inten

# 1 the hill
s = ST[0]
tone(s, [65.4, 98], 26, 0.1, 3, saw=True); heart(s + 13, s + 26, 0.35)
for k in range(10): chirp(s + rng.uniform(0, 12), 0.03)
bed(s + 26, 7, 0.1, "crowd", 6)
tone(s + 30, [130.8, 196, 261.6], 3.5, 0.08, 0.5)
for k in range(4): tick(s + 33.2 + k * 0.7, 0.3, 1500)
hit(s + 36, 0.9); tone(s + 36, [110, 220], 4, 0.06, 0.01, 1.5)
# 2 rules
s = ST[1]
for k in (0.5, 8.3, 12.8, 16.3, 20.8, 54.3): crackle(s + k, 0.3, 0.3)
for k in range(30): lamp_on(s + 0.4 + k * 0.2, 0.05)
tone(s + 8, [73.4, 110], 22, 0.1, 2, saw=True)
tide(s + 25, 8, 0.15)
k = s + 33
while k < s + 54: tick(k, 0.2); k += 0.5
whistle(s + 44.2, 0.03)
thump(s + 55.6, 70, 0.8, 0.1); hit(s + 56.5, 1.0); bed(s + 56.5, 4, 0.22, "crowd")
# 3 scramble + tide 1
s = ST[2]
bed(s, 31, 0.22, "crowd"); drums(s, s + 31, 0.5, 0.55)
for k in [1, 2.5, 4, 12, 16.8, 17.2]: hit(s + k, 0.5)
whoosh(s + 9, 0.4, 0.5); lamp_on(s + 12.1, 0.12)
tone(s + 26, [196, 246.9, 293.7], 5, 0.07, 1)
tide(s + 31, 19, 0.3); heart(s + 40, s + 50, 0.5)
for k in range(37): tick(s + 51 + k * 0.22, 0.12, 900)
tone(s + 60, [55, 58.3], 6, 0.12, 0.5, saw=True)
for k in range(8): tick(s + 66.2 + k * 0.3, 0.2, 1200)
# 4 two in one light
s = ST[3]
tone(s, [146.8, 174.6, 220], 30, 0.07, 3)
for k in range(8): thump(s + 9 + k * 0.4, 70, 0.15, 0.05)
call(s + 31.6, 0.05, 1.0); call(s + 35, 0.05)
tone(s + 39, [523.3, 659.3, 784], 7, 0.05, 1.5)
tone(s + 46, [196, 233, 293.7], 14, 0.07, 3)
buzz(s + 54, 6, 0.05, 90, 110)
# 5 lights go out
s = ST[4]
crackle(s + 0.5, 0.3, 0.3); crackle(s + 3.9, 0.3, 0.3)
for k in range(24): lamp_out(s + 8.5 + k * 0.24, 0.08)
drums(s + 15, s + 46, 0.5, 0.5); tone(s + 15, [110, 164.8], 31, 0.08, 2, saw=True)
hit(s + 24.7, 0.6); lamp_out(s + 26, 0.2)
for k in range(5): hit(s + 33.2 + k * 0.9, 0.5)
whoosh(s + 46.4, 0.3); lamp_on(s + 51, 0.15); thump(s + 49.4, 60, 0.6, 0.1)
for k in range(6): tick(s + 54.5 + k * 0.3, 0.2, 1200)
# 6 the call
s = ST[5]
bed(s, 55, 0.08, "noise", 60)
tone(s, [98, 146.8], 30, 0.06, 4)
call(s + 10.9, 0.2); call(s + 23.5, 0.05, 1.0)
tone(s + 30, [110, 138.6], 9, 0.08, 1, saw=True); drums(s + 30, s + 39, 0.35, 0.35)
tone(s + 39, [392, 493.9, 587.3], 8, 0.06, 2); call(s + 40.5, 0.06, 1.05); call(s + 43.5, 0.05, 1.2)
heart(s + 47, s + 55, 0.35)
# 7 Pip
s = ST[6]
tone(s, [261.6, 329.6, 392, 523.3], 30, 0.09, 3)
for k in (31.3, 35.9, 49.9): crackle(s + k, 0.3, 0.3)
tone(s + 31, [55, 82.5], 24, 0.14, 2, saw=True); thump(s + 35.9, 40, 0.8, 0.4)
tone(s + 39, [3000], 7, 0.02, 1.0)
drums(s + 54, s + 60, 0.4, 0.35)
# 8 the plan
s = ST[7]
tone(s, [196, 246.9, 293.7], 37, 0.07, 3)
for k in range(10): thump(s + 7.5 + k * 0.35, 70, 0.12, 0.05)
call(s + 26.5, 0.08, 1.2)
tide(s + 37, 8, 0.2); k = s + 40.9
while k < s + 55: tick(k, 0.25); k += 0.4
heart(s + 45, s + 55, 0.5)
# 9 second tide
s = ST[8]
tide(s, 14, 0.4); hit(s + 0.3, 1.0)
tone(s + 14, [110, 116.5], 8, 0.08, 1, saw=True); buzz(s + 14, 8, 0.07, 110, 220)
call(s + 22.3, 0.22, 1.25); call(s + 23.4, 0.22, 1.25); call(s + 25.9, 0.2, 1.25); call(s + 27, 0.2, 1.25)
hit(s + 33.5, 0.8); whoosh(s + 33.2, 0.4)
tone(s + 37, [261.6, 329.6, 392], 7, 0.07, 1.5)
tide(s + 44, 6, 0.25)
for k in range(11): tick(s + 50.3 + k * 0.2, 0.2, 1200)
# 10 follow the whistle
s = ST[9]
for k in (0.5, 3.9, 53.3): crackle(s + k, 0.35, 0.3)
tide(s + 7, 8, 0.3); k = s + 7
while k < s + 60: tick(k, 0.16); k += 0.5
drums(s + 15, s + 60, 0.5, 0.45)
call(s + 18.3, 0.22); call(s + 20.6, 0.1, 1.25); call(s + 23, 0.2); call(s + 26, 0.1, 1.25); call(s + 29, 0.2)
tone(s + 23, [146.8, 185, 220], 23, 0.08, 3, saw=True)
tone(s + 46, [196, 246.9, 293.7, 392], 14, 0.12, 2, saw=True)
hit(s + 57, 0.6)
# 11 the dome
s = ST[10]
tide(s, 8, 0.45); hit(s + 2.2, 1.4); thump(s + 2.2, 35, 1.0, 0.6)
tone(s + 2.2, [261.6, 329.6, 392, 523.3], 36, 0.12, 2)
for k in range(5): tone(s + 26.5 + k * 0.5, [783.99 * (1 + k * 0.12)], 0.8, 0.05, 0.01, 0.3)
for k in range(10): lamp_on(s + 30 + k * 0.7, 0.06)
buzz(s + 38, 6, 0.1, 160, 60)
for k in range(6): crackle(s + 38.3 + k * 0.9, 0.25, 0.3)
for k in range(40): chirp(s + 44 + rng.uniform(0, 6), 0.03)
for k in range(14): tick(s + 50.2 + k * 0.22, 0.18, 900 + k * 90)
tone(s + 53.5, [523.3, 659.3, 784, 1046.5], 2.5, 0.08, 0.05, 1.2)
# 12 dawn + Round 15
s = ST[11]
tone(s, [196, 246.9, 293.7, 392], 21, 0.1, 3)
for k in range(25): chirp(s + rng.uniform(0, 20), 0.04)
crackle(s + 21.3, 0.35, 0.3); crackle(s + 25.9, 0.35, 0.3)
tone(s + 21, [65.4], 24, 0.14, 1.0, saw=True); thump(s + 29.3, 40, 0.9, 0.6)
bed(s + 29, 8, 0.12, "noise", 8)
thump(s + 32.6, 50, 0.6, 0.3); tick(s + 32.6, 0.4, 1600)
lamp_out(s + 43, 0.2)

out = np.tanh(out * 1.2) * 0.85
f = np.ones(N); f[-int(2 * SR):] = np.linspace(1, 0, int(2 * SR)); out *= f
with wave.open("/home/claude/vid/ep02/audio.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print("ok", float(np.abs(out).max()))
