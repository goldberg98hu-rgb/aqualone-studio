"""Builds narration/dialogue (Kokoro TTS), synth SFX + music, timeline.json and mix.wav."""
import re, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

SR = 24000
rng = np.random.default_rng(7)
K = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
VOICE = {"NARR": ("BLEND", 1.0), "ZERO": ("am_michael", 1.0), "MARA": ("af_bella", 0.95),
         "HOLLOW": ("af_bella", 0.9), "RADIO": ("am_michael", 1.0)}

def parse(path="../clips.txt"):
    clips = []
    for blk in open(path).read().split("@")[1:]:
        L = blk.strip().split("\n"); n, d, title = L[0].split("|")
        f = {l[0]: l[3:] for l in L[1:]}
        clips.append(dict(n=int(n), base=int(d), title=title, **f))
    return clips

def clean(t):
    t = re.sub(r"\[(?!pause)[^\]]*\]", "", t)
    return re.sub(r"\s+", " ", t).strip(" —")

def tts(text, who):
    v, sp = VOICE[who]
    if v == "BLEND": v = K.get_voice_style("am_michael") * .55 + K.get_voice_style("am_fenrir") * .45
    parts = [p.strip() for p in re.split(r"\[pause[^\]]*\]|\.\.\.", text) if p.strip(" .")]
    out = []
    for i, p in enumerate(parts):
        if p[-1] not in ".?!,": p += "."
        a, sr = K.create(p, voice=v, speed=sp, lang="en-us")
        a = a.astype(np.float32); nz = np.where(np.abs(a) > .01)[0]
        if len(nz): a = a[max(0, nz[0]-480): nz[-1]+2400]
        out.append(a)
        if i < len(parts)-1: out.append(np.zeros(int(SR*.55), np.float32))
    a = np.concatenate(out)
    if who in ("NARR", "ZERO"):  # subtle room
        ir = rng.normal(0, 1, int(SR*.25)).astype(np.float32) * np.exp(-np.arange(int(SR*.25))/(SR*.05)); ir[0] = 25
        a = np.convolve(a, ir)[:len(a)+int(SR*.15)]; a = a - np.convolve(a, np.ones(80)/80, "same")*.0
    if who == "HOLLOW":  # pitch down + distort
        idx = np.arange(0, len(a), 0.82); a = np.interp(idx, np.arange(len(a)), a)
        a = np.tanh(a * 3) * 0.5
    if who in ("MARA", "HOLLOW", "RADIO"):  # radio band-pass + static
        a = bandpass(a, 400, 3200) * 1.6 + rng.normal(0, 0.012, len(a))
    return a / (np.abs(a).max() + 1e-9) * 0.9

def fft_filter(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x)).astype(np.float32)
bandpass = fft_filter
def lowpass(x, hi): return fft_filter(x, 0, hi)

def env(n, a=0.005, r=0.3):
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * np.exp(-t / r); return e.astype(np.float32)
def noise(s): return rng.normal(0, 1, int(s * SR)).astype(np.float32)
def sine(fr, s):
    t = np.arange(int(s * SR)) / SR
    return np.sin(2*np.pi*fr*t).astype(np.float32)

def sweep(f0, f1, s):
    n = int(s * SR); fr = np.geomspace(f0, f1, n); return np.sin(2 * np.pi * np.cumsum(fr) / SR).astype(np.float32)

# ---------------- SFX ----------------
def sfx_whoomp(): s = 2.2; return (sweep(90, 28, s) * env(int(s*SR), .02, .8) + lowpass(noise(s), 200) * env(int(s*SR), .01, .5) * .4)
def sfx_shriek():
    s = 1.1; n = int(s*SR); t = np.arange(n)/SR
    fr = 900 + 500*np.sin(2*np.pi*23*t) + 300*np.sin(2*np.pi*7*t)
    a = np.sin(2*np.pi*np.cumsum(fr)/SR) * .5 + bandpass(noise(s), 1500, 5000) * .5
    return np.tanh(a*3) * env(n, .02, .45) * .7
def sfx_gun(): s = 1.8; n = int(s*SR); return np.tanh((noise(s)*env(n,.001,.06)*3 + sweep(120,40,s)*env(n,.001,.25)*2 + lowpass(noise(s),900)*env(n,.01,.6)*.8))*.9
def sfx_boom(): s = 3.5; n = int(s*SR); return np.tanh(lowpass(noise(s), 400)*env(n,.01,1.1)*4 + sweep(70,25,s)*env(n,.01,1.2)*1.5)*.95
def sfx_crunch(): s = .5; n=int(s*SR); return bandpass(noise(s),2000,9000)*env(n,.001,.07)*(1+ (rng.random(n)>.97)*3)*.6
def sfx_clang():
    s = 2; n = int(s*SR); a = sum(sine(f, s)*w for f, w in [(523,1),(1170,.6),(1860,.4),(2730,.3)])
    return a*env(n,.001,.5)*.4
def sfx_static(s=1.2): n=int(s*SR); return bandpass(noise(s),800,6000)*.25*(0.6+0.4*(rng.random(n)>.5))
def sfx_heart():
    out = np.zeros(int(1.0*SR), np.float32)
    for o in (0, .22):
        k = sine(55, .25) * env(int(.25*SR), .005, .07); i = int(o*SR); out[i:i+len(k)] += k
    return out * .9
def sfx_steps(s=2.0, rate=3.2, hard=False):
    out = np.zeros(int(s*SR), np.float32); k = bandpass(noise(.08), 150 if not hard else 600, 2500) * env(int(.08*SR), .001, .025)
    for t in np.arange(0, s-.1, 1/rate): i = int(t*SR); out[i:i+len(k)] += k * (0.5 + .3*rng.random())
    return out
def sfx_fire(s=4): n=int(s*SR); a = lowpass(noise(s), 500)*.15; cr = (rng.random(n) > .9993).astype(np.float32); return a + bandpass(cr*3, 1500, 7000)
def sfx_wind(s=4): n=int(s*SR); t=np.arange(n)/SR; return lowpass(noise(s), 350)*(.25+.15*np.sin(2*np.pi*.2*t))
def sfx_slam(): s=1.5; n=int(s*SR); return np.tanh(lowpass(noise(s),600)*env(n,.001,.2)*5 + sfx_clang()[:n]*.6)*.8
def sfx_flare(): s=2; n=int(s*SR); return bandpass(noise(s),1000,8000)*np.minimum(1,np.arange(n)/SR/.05)*.25
def sfx_whoosh(): s=.7; n=int(s*SR); t=np.arange(n)/SR; return bandpass(noise(s),300,3000)*np.sin(np.pi*t/s)**2*.6
def sfx_click(): s=.08; return bandpass(noise(s),2000,8000)*env(int(s*SR),.0005,.01)
def sfx_tick(s=5):
    out=np.zeros(int(s*SR),np.float32); k=sfx_click()*1.2
    for t in np.arange(0,s-.1,1.0): i=int(t*SR); out[i:i+len(k)]+=k
    return out
def sfx_chime(): s=1.2; return (sine(880,s)+sine(1320,s)*.5)*env(int(s*SR),.005,.4)*.2
def sfx_alarm(s=3): t=np.arange(int(s*SR))/SR; return sine(700,s)*(np.sin(2*np.pi*2*t)>0)*.18
def sfx_ring(s=2.4):
    t=np.arange(int(s*SR))/SR; gate=((t%1.2)<.8)*(np.sin(2*np.pi*20*t)>0)
    return (sine(440,s)+sine(480,s))*gate*.12
def sfx_rewind(): return np.tanh(sweep(200, 2500, .9)*3)*.25
def sfx_stampede(s=4): return lowpass(noise(s), 250)*.5 + sfx_steps(s, 14)

SFX = {"whoomp": sfx_whoomp, "shriek": sfx_shriek, "gun": sfx_gun, "boom": sfx_boom, "crunch": sfx_crunch,
       "clang": sfx_clang, "static": sfx_static, "heart": sfx_heart, "steps": sfx_steps, "run": lambda: sfx_steps(4, 6),
       "fire": sfx_fire, "wind": sfx_wind, "slam": sfx_slam, "flare": sfx_flare, "whoosh": sfx_whoosh,
       "click": sfx_click, "tick": sfx_tick, "chime": sfx_chime, "alarm": sfx_alarm, "rewind": sfx_rewind,
       "stampede": sfx_stampede, "ring": sfx_ring}

# per clip: list of (sfx, relative time 0..1)
CUES = {1:[("heart",0),("heart",.35),("heart",.7),("fire",0),("rewind",.92)],2:[("clang",.2),("clang",.6)],3:[("whoomp",.15)],
 4:[("slam",.1),("wind",.3)],5:[("wind",0)],6:[("steps",0),("steps",.45)],7:[("steps",.5)],8:[("crunch",.15),("shriek",.4)],
 9:[("run",0),("shriek",.2),("shriek",.6)],10:[("slam",.12)],11:[("static",.62)],12:[("static",0)],13:[("wind",0)],14:[("click",.4)],
 15:[("crunch",.1)],16:[("click",.2),("click",.3),("click",.4),("clang",.7)],17:[("slam",.08),("click",.25),("shriek",.3)],
 18:[("click",.4),("click",.6)],19:[("static",.75)],20:[("fire",0),("wind",0)],22:[("chime",.55)],24:[("run",0),("clang",.5)],
 25:[("shriek",.5)],26:[("flare",.7)],27:[("whoosh",.2),("shriek",.3),("shriek",.6)],29:[("crunch",.1)],31:[("static",.1)],
 32:[("stampede",0),("stampede",.45)],33:[("click",.35),("shriek",.75)],34:[("run",0),("clang",.35),("shriek",.5),("whoosh",.8)],
 35:[("run",0),("shriek",.4)],36:[("click",.2),("slam",.45)],39:[("wind",0)],41:[("steps",.1)],42:[("static",.5)],
 43:[("static",.1)],44:[("clang",.2),("shriek",.5)],45:[("run",0),("slam",.6)],46:[("stampede",0),("stampede",.4)],
 47:[("heart",0),("heart",.3),("heart",.6),("fire",0)],48:[("tick",0),("tick",.5)],49:[("tick",0)],50:[("gun",.2),("boom",.45)],
 51:[("stampede",0)],52:[("steps",0),("steps",.5)],53:[("gun",.15),("alarm",.2),("flare",.5),("shriek",.6)],54:[("whoosh",.5)],
 55:[("chime",.2),("chime",.4),("chime",.6)],57:[("wind",0)],59:[("static",.2)],60:[("whoomp",.6)],61:[("wind",0),("wind",.3)]}

# music mood per clip: d=dread drone, t=tension pulse, a=action, h=hope, s=silence
MOOD = "d d s d d d d s a t t d t t d t a s d t t d s h t t a a h d d d t s a a a h h d d s s d s a a a d t t a a a a s h h h h s d d".split()

def music(mood, s, seed):
    n = int(s*SR); t = np.arange(n)/SR; r = np.random.default_rng(seed)
    if mood == "s": return np.zeros(n, np.float32)
    if mood == "d":
        a = sum(np.sin(2*np.pi*f*t + r.random()*6) * w for f, w in [(55,.5),(55.4,.4),(82.4,.25),(110.8,.12),(130.8,.08)])
        return (a * (.6+.4*np.sin(2*np.pi*.07*t))).astype(np.float32) * .22
    if mood == "t":
        a = music("d", s, seed) * .8
        pulse = np.sin(2*np.pi*73.4*t) * (np.exp(-((t % .5))/.08))
        return (a + pulse*.25).astype(np.float32)
    if mood == "a":
        a = music("d", s, seed) * .6; out = a.copy(); beat = .3
        kick = sweep(110, 40, .25) * env(int(.25*SR), .002, .09)
        hat = bandpass(noise(.05), 6000, 11000) * env(int(.05*SR), .001, .01)
        for k, tt in enumerate(np.arange(0, s-.3, beat)):
            i = int(tt*SR); out[i:i+len(kick)] += kick * (.9 if k % 2 == 0 else .5)
            j = int((tt+beat/2)*SR); out[j:j+len(hat)] += hat * .5
        out += np.sign(np.sin(2*np.pi*55*t))*.04*(np.sin(2*np.pi*.25*t)>0)
        return out.astype(np.float32)
    if mood == "h":
        chords = [(220,277.2,329.6),(196,246.9,293.7),(174.6,220,261.6),(196,246.9,293.7)]
        out = np.zeros(n, np.float32)
        for i, ch in enumerate(chords * 10):
            a0 = i*3.0
            if a0 >= s: break
            seg = t[(t >= a0) & (t < a0+3.2)] - a0
            v = sum(np.sin(2*np.pi*f*seg)+.3*np.sin(4*np.pi*f*seg) for f in ch) * np.minimum(1, seg/.8) * np.exp(-np.maximum(0, seg-2.4)*3)
            idx = np.where((t >= a0) & (t < a0+3.2))[0]; out[idx] += v.astype(np.float32)*.06
        return out

def place(buf, a, t, gain=1.0):
    i = int(t*SR); a = a[:max(0, len(buf)-i)]; buf[i:i+len(a)] += a*gain

if __name__ == "__main__":
    OLD = {x["n"]: x["dur"] for x in json.load(open("timeline_v1.json"))["clips"]}
    clips = parse(); tl = []; t0 = 0.0; speech = []
    for c in clips:
        items = []
        n = clean(c["N"])
        if n: items.append(("NARR", n))
        for who, txt in re.findall(r'([A-Z]+)[^:"]*:\s*"([^"]+)"', c["D"]):
            if c["n"] == 43: who = "RADIO"
            items.append((who if who in VOICE else "NARR", txt))
        aud = [(w, txt, tts(txt, w)) for w, txt in items]
        need = 0.5 + sum(len(a)/SR + .45 for _, _, a in aud) + .3
        dur = OLD[c["n"]]
        if need > dur: print("OVERFLOW", c["n"], need, dur)
        cur = t0 + 0.5; segs = []
        for w, txt, a in aud:
            speech.append((a, cur, w)); segs.append(dict(who=w, text=txt, start=round(cur,3), dur=round(len(a)/SR,3)))
            cur += len(a)/SR + .45
        tl.append(dict(n=c["n"], title=c["title"], start=round(t0,3), dur=dur, speech=segs))
        t0 += dur
    total = t0; N = int((total+1)*SR)
    vo, mu, fx = (np.zeros(N, np.float32) for _ in range(3))
    for a, st, w in speech: place(vo, a, st, .95 if w == "NARR" else .85)
    for c, cc in zip(tl, clips):
        M = cc["M"]; d = "s" if any(k in M.lower() for k in ("cut","silen","stinger")) and "M" not in M[:2] else ("h" if "M4" in M else "a" if "M3" in M else "t" if "M2" in M else "d")
        m = music(d, c["dur"]+1.0, c["n"]); fade = np.minimum(1, np.minimum(np.arange(len(m)), len(m)-np.arange(len(m)))/(.5*SR))
        place(mu, m*fade, c["start"])
        for name, rt in CUES.get(c["n"], []): place(fx, SFX[name](), c["start"] + rt*c["dur"], .7)
    # duck music under voice
    e = np.convolve(np.abs(vo), np.ones(SR//5)/(SR//5), "same"); duck = 1 - .6*np.clip(e*8, 0, 1)
    mix = vo + mu*duck*.9 + fx*.8
    mix = np.tanh(mix*1.1)/np.tanh(1.1); mix /= np.abs(mix).max()/.89
    sf.write("mix.wav", mix, SR)
    json.dump(dict(total=total, clips=tl), open("timeline.json", "w"), indent=1)
    print("total", total, "s =", int(total//60), "min", int(total % 60), "s; clips", len(tl))
