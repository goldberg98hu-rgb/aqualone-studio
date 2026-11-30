"""python3 build.py ep02  -> audio + render + mux + thumbnail in ep02/"""
import sys, os, json, importlib, subprocess, re, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio as AU
EP = sys.argv[1]; stage = sys.argv[2] if len(sys.argv) > 2 else "audio"
M = importlib.import_module(EP); AU.VOICE.update(getattr(M, "VOICES", {})); os.makedirs(EP + "_out", exist_ok=True); OUT = EP + "_out/"
SR = AU.SR

def polish(x):
    """broadcast-style voice chain: HPF, warmth, de-harsh, presence, compression"""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    g *= 1 / (1 + (70 / np.maximum(f, 1)) ** 4)            # high-pass 70 Hz
    g *= 1 + .45 * np.exp(-((f - 150) / 80) ** 2)            # warmth / chest
    g *= 1 - .25 * np.exp(-((f - 450) / 150) ** 2)           # de-box
    g *= 1 + .25 * np.exp(-((f - 3000) / 900) ** 2)          # presence
    g *= 1 - .35 * np.exp(-((f - 7500) / 1800) ** 2)         # de-harsh / de-ess
    y = np.fft.irfft(X * g, len(x)).astype(np.float32)
    w = int(.02 * SR); rms = np.sqrt(np.convolve(y * y, np.ones(w) / w, "same") + 1e-9)
    thr = .08; ratio = 3.0
    gain = np.where(rms > thr, (rms / thr) ** (1 / ratio - 1), 1.0)
    gain = np.convolve(gain, np.ones(w) / w, "same")
    y = y * gain
    # small-room reverb, about 12% wet, so the voice sits in the mix (playbook section 7)
    n = int(.35 * SR); rr = np.random.default_rng(7); ir = rr.standard_normal(n) * np.exp(-np.arange(n) / (.07 * SR))
    ir[:int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
    from scipy.signal import fftconvolve
    wet = fftconvolve(y, ir)[:len(y)].astype(np.float32)
    y = y + .12 * wet * (np.abs(y).max() / (np.abs(wet).max() + 1e-9))
    return (y / (np.abs(y).max() + 1e-9) * .9).astype(np.float32)

def build_audio():
    tl = []; t0 = 0.0; speech = []
    for c in M.CLIPS:
        items = []
        if c.get("N") and re.sub(r"\[[^\]]*\]", "", c["N"]).strip(" .\u2014"): items.append(("NARR", c["N"]))
        for who, txt in c.get("D", []): items.append((who, txt))
        aud = [(w, txt, AU.tts(txt, w)) for w, txt in items]
        need = .5 + sum(len(a) / SR + .45 for *_, a in aud) + .3
        dur = max(c["dur"], round(need + .5)); cur = t0 + .5; segs = []
        for w, txt, a in aud:
            speech.append((a, cur, w)); segs.append(dict(who=w, text=txt, start=round(cur, 3), dur=round(len(a) / SR, 3))); cur += len(a) / SR + .45
        tl.append(dict(n=c["n"], start=round(t0, 3), dur=dur, speech=segs)); t0 += dur
    N = int((t0 + 1) * SR); vo, mu, fx = (np.zeros(N, np.float32) for _ in range(3))
    for a, st, w in speech: AU.place(vo, a, st, .95 if w == "NARR" else .85)
    for c, T in zip(M.CLIPS, tl):
        m = AU.music(c.get("mood", "d"), T["dur"] + 1, T["n"]); ln = len(m); fd = np.minimum(1, np.minimum(np.arange(ln), ln - np.arange(ln)) / (.5 * SR))
        AU.place(mu, m * fd, T["start"])
        for name, rt in c.get("sfx", []): AU.place(fx, AU.SFX[name](), T["start"] + rt * T["dur"], .7)
    vo = polish(vo)
    e = np.convolve(np.abs(vo), np.ones(SR // 5) / (SR // 5), "same"); duck = 1 - .6 * np.clip(e * 8, 0, 1)
    mix = vo + mu * duck * .9 + fx * .8; mix = np.tanh(mix * 1.1) / np.tanh(1.1); mix /= np.abs(mix).max() / .89
    sf.write(OUT + "mix.wav", mix, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT + "mix.wav", "-af", "loudnorm=I=-14:TP=-1:LRA=11", "-ar", "48000", OUT + "mix48.wav"], check=True)
    json.dump(dict(total=t0, clips=tl), open(OUT + "timeline.json", "w"))
    print("total", t0)

if stage == "audio": build_audio()
