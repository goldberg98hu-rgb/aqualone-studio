"""Procedural score + SFX + voice mix, loudnorm to -14 LUFS / -1.5 dBTP. No third-party audio."""
import wave, subprocess, os, math
import numpy as np
SR = 48000
rng = np.random.default_rng(3)

def load(f):
    with wave.open(f) as w:
        sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    n = int(len(a) * SR / sr); return np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)

def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)

def noise(n): return rng.standard_normal(n).astype(np.float32)

def lp(x, k=8):
    return np.convolve(x, np.ones(k) / k, "same").astype(np.float32)

def sfx(name):
    t = lambda s: np.arange(int(s * SR)) / SR
    if name == "stamp":
        n = int(.5 * SR); return (np.sin(2 * np.pi * 70 * t(.5)) * env(n, .002, .12) * .9 + lp(noise(n), 6) * env(n, .001, .04) * .6)
    if name == "tick":
        n = int(.12 * SR); return np.sin(2 * np.pi * 2400 * t(.12)) * env(n, .0005, .01) * .5
    if name == "bell":
        x = t(4.0); return sum(np.sin(2 * np.pi * f * x) * a for f, a in ((392, .5), (784 * 1.01, .25), (1175, .15), (515, .2))) * np.exp(-x / 1.4) * .35
    if name in ("quill", "sweep"):
        n = int(1.6 * SR); m = (np.sin(2 * np.pi * (3 if name == "quill" else 1.2) * t(1.6)) > .2).astype(np.float32)
        return (noise(n) - lp(noise(n), 4)) * lp(m, 400) * (.07 if name == "quill" else .12)
    if name == "book":
        n = int(1.0 * SR); return lp(noise(n), 3) * env(n, .2, .3) * .25
    if name == "steps":
        out = np.zeros(int(3 * SR), np.float32)
        for k in range(6):
            i = int(k * .5 * SR); n = int(.15 * SR); out[i:i + n] += lp(noise(n), 30) * env(n, .002, .03) * .5
        return out
    if name == "shovel":
        out = np.zeros(int(3.2 * SR), np.float32)
        for k in range(2):
            i = int(k * 1.6 * SR); n = int(.4 * SR); out[i:i + n] += lp(noise(n), 40) * env(n, .01, .12) * .4
        return out
    if name == "cart":
        n = int(4 * SR); return lp(noise(n), 200) * (1 + .5 * np.sin(2 * np.pi * 3 * t(4))) * np.minimum(1, t(4)) * np.minimum(1, 4 - t(4)) * 1.5
    if name == "water":
        n = int(5 * SR); return lp(noise(n), 60) * .18 * np.minimum(1, t(5) / 1) * np.minimum(1, (5 - t(5)))
    if name in ("coins", "clink"):
        out = np.zeros(int(1.5 * SR), np.float32)
        for k in range(5 if name == "coins" else 1):
            i = int(k * .13 * SR); x = t(.5); n = len(x)
            out[i:i + n] += (np.sin(2 * np.pi * (3100 + 300 * k) * x) + .5 * np.sin(2 * np.pi * 4700 * x)) * np.exp(-x / .08) * .2
        return out
    if name in ("creak", "rope"):
        x = t(1.2); f = 180 + 60 * np.sin(2 * np.pi * .8 * x); ph = np.cumsum(2 * np.pi * f / SR)
        return np.sign(np.sin(ph)) * lp(noise(len(x)), 20) * .08 * np.sin(np.pi * x / 1.2)
    if name == "cough":
        out = np.zeros(int(2 * SR), np.float32)
        for k in range(3):
            i = int(k * .45 * SR); n = int(.25 * SR); out[i:i + n] += lp(noise(n), 12) * env(n, .01, .07) * .35
        return out
    if name == "fire":
        n = int(5 * SR); o = lp(noise(n), 80) * .1
        for _ in range(40): i = rng.integers(0, n - 400); o[i:i + 300] += noise(300) * env(300, .0002, .002) * .4
        return o * np.minimum(1, t(5)) * np.minimum(1, 5 - t(5))
    if name == "hum":
        x = t(6); return (np.sin(2 * np.pi * 55 * x) * .08 + lp(noise(len(x)), 300) * .2) * np.minimum(1, x) * np.minimum(1, 6 - x)
    if name == "buzz":  # phone vibration pattern
        x = t(3.0); g = ((x % .6) < .35).astype(np.float32)
        return (np.sign(np.sin(2 * np.pi * 150 * x)) * .25 + np.sin(2 * np.pi * 300 * x) * .1) * lp(g, 200) * .35
    if name == "tap":  # wire tip rattling on glass
        out = np.zeros(int(2.4 * SR), np.float32)
        for k in range(6):
            i = int((k * .32 + (.05 if k % 2 else 0)) * SR); x = t(.08); n = len(x)
            out[i:i + n] += (np.sin(2 * np.pi * 3900 * x) + .6 * np.sin(2 * np.pi * 5200 * x) + .5 * noise(n)) * np.exp(-x / .012) * .22
        return out
    if name == "ring":  # tin alarm clock bell
        x = t(2.2); trem = (np.sin(2 * np.pi * 18 * x) > 0).astype(np.float32)
        return (np.sin(2 * np.pi * 2350 * x) + .5 * np.sin(2 * np.pi * 3350 * x)) * lp(trem, 60) * .16 * np.minimum(1, (2.2 - x) * 4)
    if name == "clogs":
        out = np.zeros(int(3.2 * SR), np.float32)
        for k in range(8):
            i = int(k * .38 * SR); x = t(.09); n = len(x)
            out[i:i + n] += (lp(noise(n), 6) * .5 + np.sin(2 * np.pi * (900 + 80 * (k % 2)) * x) * .5) * np.exp(-x / .018) * .45
        return out
    if name == "knock":
        out = np.zeros(int(1.6 * SR), np.float32)
        for k in range(4):
            i = int(k * .28 * SR); n = int(.2 * SR)
            out[i:i + n] += (lp(noise(n), 25) * .7 + np.sin(2 * np.pi * 110 * t(.2)) * .6) * env(n, .001, .04) * .8
        return out
    if name == "hooter":
        x = t(3.5); f = 220 + 8 * np.sin(2 * np.pi * .5 * x)
        ph = np.cumsum(2 * np.pi * f / SR)
        return (np.sin(ph) + .4 * np.sin(2 * ph) + .2 * np.sin(3 * ph)) * np.minimum(1, x / .4) * np.minimum(1, (3.5 - x) / .6) * .18
    return np.zeros(1, np.float32)

def score(total):
    """slow modal pad (D dorian), chords every 8 s, very quiet."""
    n = int(total * SR); x = np.arange(n) / SR; out = np.zeros(n, np.float32)
    chords = [(146.8, 220.0, 293.7), (130.8, 196.0, 261.6), (174.6, 261.6, 349.2), (146.8, 220.0, 329.6)]
    seg = 8.0
    for i in range(int(total / seg) + 1):
        a, b = int(i * seg * SR), min(n, int((i + 1) * seg * SR + 2 * SR))
        if a >= n: break
        xx = x[a:b] - x[a]; e = np.minimum(1, xx / 2) * np.minimum(1, (b - a) / SR - xx) ** 1
        for f in chords[i % len(chords)]:
            out[a:b] += (np.sin(2 * np.pi * f * xx) + .3 * np.sin(2 * np.pi * f * 2.003 * xx)) * e * .02
    return out

def mix(beats, total, path):
    n = int((total + 1) * SR); v = np.zeros(n, np.float32); fx = np.zeros(n, np.float32)
    for b in beats:
        i = int((b["start"] + .25) * SR)
        if b.get("wav"):
            a = load(b["wav"]); v[i:i + len(a)] += a[:n - i]
        for k, s in enumerate(b.get("sfx", [])):
            a = sfx(s); j = int((b["start"] + (0.0 if s in ("stamp", "book", "bell") else 0.3 + k * .4)) * SR)
            if s == "stamp" and b.get("card") == "title": j = int((b["start"] + 1.3) * SR)
            fx[j:j + len(a)] += a[:max(0, n - j)]
    duck = 1 - 0.55 * np.minimum(1, np.convolve(np.abs(v), np.ones(4800) / 4800, "same") * 25)
    m = v * 1.0 + fx * .8 + score(n / SR) * duck
    m = np.clip(m / max(1e-6, np.abs(m).max()) * .9, -1, 1)
    raw = path + ".raw.wav"
    with wave.open(raw, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    import json; j = json.loads(r[r.rfind("{"):r.rfind("}") + 1])
    af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", af, "-ar", str(SR), "-ac", "2", path], check=True); os.remove(raw)
