# The Waterline - episode builder.
# Usage: python3 core.py ep01 tts | sheet | stills i:t ... | video | audio | mux | thumbs | all
import sys, os, re, json, hashlib, importlib, subprocess, math, time
import numpy as np
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gfx import *
import audio as A

CACHE = os.path.join(HERE, "cache", "tts"); os.makedirs(CACHE, exist_ok=True)
MODEL = "/home/claude/models/kokoro-v1.0.onnx"; VOICEBIN = "/home/claude/models/voices-v1.0.bin"

# speaker -> (kokoro voice, speed, processing kind, caption label)
VOICES = {None: ("af_heart", 0.9, "narrator", None), "RADIO": ("am_michael", 0.95, "radio", "RADIO")}

def B(shot, vo=None, **kw):
    d = dict(shot=shot, vo=vo); d.update(kw); return d

# ---------------- TTS ----------------
_K = None
def kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro(MODEL, VOICEBIN)
    return _K

def say(text, voice, speed):
    import soundfile as sf
    h = hashlib.md5(f"{voice}|{speed}|{text}".encode()).hexdigest()[:16]
    p = os.path.join(CACHE, h + ".wav")
    if not os.path.exists(p):
        s, sr = kokoro().create(text, voice=voice, speed=speed, lang="en-us")
        s = np.asarray(s, dtype=np.float64)
        a = np.abs(s); thr = 0.012 * a.max()
        idx = np.where(a > thr)[0]
        if len(idx): s = s[max(0, idx[0] - 240): idx[-1] + 1200]
        sf.write(p, s, 24000)
    x, sr = sf.read(p)
    return x

def split_sent(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if p]

def gap_after(s):
    if s.endswith("..."): return 0.62
    if s.endswith("?"): return 0.48
    if s.endswith("!"): return 0.34
    return 0.42

class Ctx:  # passed to shots
    def __init__(self, d, v, ve, gstart):
        self.d = d; self.v = v; self.ve = ve; self.g = gstart
    def vs(self, i, default=0.0): return self.v[i] if i < len(self.v) else default
    def vend(self): return self.ve[-1] if self.ve else 0.0

def build_timeline(ep, voices):
    tl = []; t0 = 0.0
    for bi, b in enumerate(ep.BEATS):
        items = b.get("vo") or []
        if isinstance(items, str): items = [(None, items)]
        items = [(it if isinstance(it, tuple) else (None, it)) for it in items]
        cur = b.get("lead", 0.45); chunks = []
        for (who, txt) in items:
            voice, speed, kind, label = voices[who]
            for s in split_sent(txt):
                x = say(s, voice, speed)
                dur = len(x) / 24000
                chunks.append(dict(who=who, text=s, start=cur, dur=dur, kind=kind, label=label, voice=voice, speed=speed))
                cur += dur + gap_after(s)
            cur += 0.18
        vend = chunks[-1]["start"] + chunks[-1]["dur"] if chunks else 0.0
        d = max(b.get("min", 2.5), vend + b.get("tail", 0.8))
        if "dur" in b: d = b["dur"]
        tl.append(dict(i=bi, start=t0, d=d, chunks=chunks))
        t0 += d
    return tl, t0

# ---------------- time specs ----------------
def tspec(spec, d, chunks):
    if isinstance(spec, (int, float)): return float(spec)
    m = re.match(r"^(v\d*|ve\d*|e|s)([+-][\d.]+)?$", spec)
    if not m: raise ValueError(spec)
    base, off = m.group(1), float(m.group(2) or 0)
    if base == "e": b = d
    elif base == "s": b = 0.0
    elif base.startswith("ve"):
        k = int(base[2:] or -1) if base[2:] else -1
        b = chunks[k]["start"] + chunks[k]["dur"] if chunks else 0.0
    else:
        k = int(base[1:]) if base[1:] else 0
        b = chunks[k]["start"] if chunks and k < len(chunks) else 0.0
    return b + off

# ---------------- frame rendering ----------------
def cam_at(b, t, d):
    cam = b.get("cam", "auto")
    if cam is None or cam is False: return 1.0, W / 2, H / 2, False
    if cam == "auto":
        k = b["_i"] % 4
        cam = [dict(z=(1.0, 1.06)), dict(z=(1.06, 1.0)), dict(z=(1.03, 1.03), c0=(610, 360), c1=(670, 360)), dict(z=(1.0, 1.05), c0=(640, 380), c1=(640, 340))][k]
    z0, z1 = cam.get("z", (1.0, 1.0))
    c0 = cam.get("c0", (W / 2, H / 2)); c1 = cam.get("c1", c0)
    a, bb = cam.get("t", (0, d))
    u = (ease if cam.get("ease", True) else clamp)((t - a) / max(1e-3, bb - a))
    z = lerp(z0, z1, u); cx = lerp(c0[0], c1[0], u); cy = lerp(c0[1], c1[1], u)
    free = cam.get("free", False)
    if not free and z >= 1:
        hw, hh = W / (2 * z), H / (2 * z)
        cx = clamp(cx, hw, W - hw); cy = clamp(cy, hh, H - hh)
    return z, cx, cy, free

def view_rect(z, cx, cy):
    return (cx - W / (2 * z), cy - H / (2 * z), cx + W / (2 * z), cy + H / (2 * z))

VIEW = [0, 0, W, H]
def draw_frame(surf, ep, tl, bi, t):
    b = ep.BEATS[bi]; T = tl[bi]; d = T["d"]
    c = cairo.Context(surf)
    c.set_source_rgb(0, 0, 0); c.paint()
    z, cx, cy, free = cam_at(b, t, d)
    sx = sy = 0.0
    for (ts, amp, dur) in b.get("shake", ()):
        ts = tspec(ts, d, T["chunks"])
        if ts <= t < ts + dur:
            k = (1 - (t - ts) / dur) * amp
            sx += k * math.sin(t * 61) ; sy += k * math.cos(t * 47)
    v = view_rect(z, cx, cy); VIEW[:] = v
    K = Ctx(d, [ch["start"] for ch in T["chunks"]], [ch["start"] + ch["dur"] for ch in T["chunks"]], T["start"])
    K.view = v
    c.save(); c.translate(W / 2 + sx, H / 2 + sy); c.scale(z, z); c.translate(-cx, -cy)
    b["shot"](c, t, d, K)
    c.restore()
    for fs in b.get("flash", ()):
        fs = tspec(fs, d, T["chunks"])
        if fs <= t < fs + 0.25:
            c.set_source_rgba(1, 0.97, 0.9, 0.85 * (1 - (t - fs) / 0.25)); c.paint()
    vg = b.get("vig", 0.62)
    if vg: vignette(c, vg)
    if b.get("plate"):
        pl = b["plate"]; plate(c, t, min(d, pl[3]) if len(pl) > 3 else d, pl[0], pl[1], pl[2] if len(pl) > 2 else "rule")
    hd = b.get("_hud")
    if hd:
        ha = clamp(t / 0.4) if b.get("_hud_new") else 1.0
        if b.get("hud_out"): ha *= clamp((d - t) / 0.4)
        fp = 0.0
        if "flare_pulse" in b:
            fp = clamp(1 - abs(t - tspec(b["flare_pulse"], d, T["chunks"])) / 0.6)
        hud(c, t, a=ha, flare_pulse=fp, **{k: v_ for k, v_ in hd.items()})
    if b.get("cap", True):
        for ch in T["chunks"]:
            a0, a1 = ch["start"], ch["start"] + ch["dur"]
            if a0 - 0.05 <= t <= a1 + 0.15:
                lines = wrap(ch["text"], 40)
                pages = [lines[i:i + 2] for i in range(0, len(lines), 2)]
                if len(pages) > 1:
                    tot = sum(len(" ".join(p)) for p in pages); acc = a0; pg = pages[-1]
                    for p in pages:
                        ln = (a1 - a0) * len(" ".join(p)) / tot
                        if t < acc + ln: pg = p; break
                        acc += ln
                else: pg = pages[0]
                caption(c, pg, clamp((t - a0 + 0.05) / 0.1) * clamp((a1 + 0.15 - t) / 0.12), ch["label"])
    fi = b.get("fadein", 0); fo = b.get("fadeout", 0)
    if fi and t < fi:
        c.set_source_rgba(0, 0, 0, 1 - t / fi); c.paint()
    if fo and t > d - fo:
        c.set_source_rgba(0, 0, 0, (t - (d - fo)) / fo); c.paint()
    surf.flush()

def prep(ep):
    last = None
    for i, b in enumerate(ep.BEATS):
        b["_i"] = i
        if "hud" in b: cur = b["hud"] or None
        else: cur = last
        b["_hud"] = cur; b["_hud_new"] = ("hud" in b and cur is not None and cur != last and (last is None))
        last = cur

def render_chunk(args):
    epname, outdir, b0, b1, idx = args
    ep = load(epname); tl = json.load(open(os.path.join(outdir, "timeline.json")))["tl"]
    prep(ep)
    tmp = os.path.join(outdir, "seg", f"s{idx:03d}.tmp.mp4"); dst = os.path.join(outdir, "seg", f"s{idx:03d}.mp4")
    if os.path.exists(dst): return idx
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for bi in range(b0, b1):
        T = tl[bi]
        f0 = round(T["start"] * FPS); f1 = round((T["start"] + T["d"]) * FPS)
        for f in range(f0, f1):
            t = f / FPS - T["start"]
            draw_frame(surf, ep, tl, bi, t)
            p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    os.replace(tmp, dst)
    return idx

def load(epname):
    return importlib.import_module(epname)

# ---------------- audio mix ----------------
_sfx_cache = {}
def sfx_wave(name, kw):
    key = name + json.dumps(kw, sort_keys=True)
    if key not in _sfx_cache: _sfx_cache[key] = A.SFX[name](**kw)
    return _sfx_cache[key]

def place(buf, x, t, g=1.0, pan=0.0):
    i = int(t * A.SR)
    if i >= len(buf) or i + len(x) <= 0: return
    if i < 0: x = x[-i:]; i = 0
    x = x[: len(buf) - i]
    lg = math.cos((pan + 1) * PI / 4) * 1.414; rg = math.sin((pan + 1) * PI / 4) * 1.414
    buf[i:i + len(x), 0] += x * g * lg; buf[i:i + len(x), 1] += x * g * rg

def mix_audio(ep, tl, total, outdir, voices):
    import soundfile as sf
    N = int((total + 1.0) * A.SR)
    vo = np.zeros(N); sfx = np.zeros((N, 2))
    for b, T in zip(ep.BEATS, tl):
        for ch in T["chunks"]:
            x = say(ch["text"], ch["voice"], ch["speed"])
            x = A.to48(x)
            rms = np.sqrt(np.mean(x ** 2)) + 1e-9
            x = x / rms * 0.1
            x = A.proc_voice(x, ch["kind"])
            i = int((T["start"] + ch["start"]) * A.SR); j = min(N, i + len(x))
            vo[i:j] += x[: j - i]
        for item in b.get("sfx", ()):
            ts, name = item[0], item[1]; kw = dict(item[2]) if len(item) > 2 else {}
            g = kw.pop("g", 1.0); pan = kw.pop("pan", 0.0)
            at = T["start"] + tspec(ts, T["d"], T["chunks"])
            place(sfx, sfx_wave(name, kw), at, g, pan)
    # score
    segs = []; cur = None
    for b, T in zip(ep.BEATS, tl):
        if "mus" in b and b["mus"] != cur:
            if segs: segs[-1][1] = T["start"]
            cur = b["mus"]; segs.append([T["start"], None, cur])
    if segs: segs[-1][1] = total
    mus = np.zeros(N)
    for k, (a, e, mood) in enumerate(segs):
        dur = e - a + 1.6
        x = A.score_segment(mood, dur, seed=k * 7)
        if not np.any(x): continue
        x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.045 * A.MOODS[mood]["gain"]
        x *= A.asr(len(x), 1.2 if k else 0.4, 1.4)
        i = int(max(0, a - 0.4) * A.SR); j = min(N, i + len(x)); mus[i:j] += x[: j - i]
    mg = A.duck_env(vo, 0.55)
    mus *= mg
    musst = np.stack([mus, np.roll(mus, int(0.011 * A.SR))], axis=1)
    # ambience
    amb = np.zeros((N, 2))
    allk = set()
    for b in ep.BEATS: allk |= set((b.get("amb") or {}).keys())
    keys = {k_: [] for k_ in allk}
    cur = {}
    for b, T in zip(ep.BEATS, tl):
        if "amb" in b: cur = dict(b["amb"])
        for k_ in allk:
            keys[k_].append((T["start"], cur.get(k_, 0.0)))
    tt = np.arange(N) / A.SR
    ag = A.duck_env(vo, 0.3)
    for k_, pts in keys.items():
        if max(p[1] for p in pts) <= 0: continue
        xs, ys = [], []
        for (s_, g_) in pts:
            if xs: xs.append(s_); ys.append(ys[-1])
            xs.append(s_ + 0.8); ys.append(g_)
        curve = np.interp(tt, xs, ys)
        bed = np.stack([A.AMB[k_](N, np.random.default_rng(len(k_) * 13 + j)) for j in range(2)], axis=1)
        bed = bed / (np.sqrt(np.mean(bed ** 2)) + 1e-9) * A.AMB_GAIN[k_]
        amb += bed * (curve * ag)[:, None]
    mixd = np.stack([vo, vo], axis=1) + musst + amb + sfx
    fo = int(1.5 * A.SR); mixd[-fo:] *= np.linspace(1, 0, fo)[:, None]
    raw = os.path.join(outdir, "mix_raw.wav"); sf.write(raw, mixd.astype(np.float32), A.SR, subtype="FLOAT")
    # two-pass loudnorm to -14 LUFS, TP -1.5
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    js = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
          f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,alimiter=limit=0.84:level=false")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", af, "-ar", "48000", "-c:a", "pcm_s16le",
                    os.path.join(outdir, "mix.wav")], check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", os.path.join(outdir, "mix.wav"), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    summ = r.stderr[r.stderr.rfind("Summary:"):]
    I = re.search(r"I:\s+(-?[\d.]+) LUFS", summ); TP = re.search(r"Peak:\s+(-?[\d.]+) dBFS", summ)
    return dict(I=I.group(1) if I else "?", TP=TP.group(1) if TP else "?")

# ---------------- outputs ----------------
def ts_srt(x):
    ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"

def write_srt(tl, path):
    out = []; k = 1
    for T in tl:
        for ch in T["chunks"]:
            a = T["start"] + ch["start"]; b = a + ch["dur"]
            txt = ("RADIO: " if ch["label"] == "RADIO" else (ch["label"] + ": " if ch["label"] else "")) + ch["text"]
            out.append(f"{k}\n{ts_srt(a)} --> {ts_srt(b)}\n{txt}\n"); k += 1
    open(path, "w").write("\n".join(out))

def chapters(ep, tl):
    out = []
    for b, T in zip(ep.BEATS, tl):
        if b.get("chapter"):
            s = int(T["start"]); out.append(f"{s // 60}:{s % 60:02d} {b['chapter']}")
    return out

def contact_sheet(ep, tl, outdir, cols=8, frac=0.55):
    prep(ep)
    n = len(tl); rows = (n + cols - 1) // cols
    tw, th = 320, 180
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, tw * cols, th * rows)
    sc = cairo.Context(sheet); sc.set_source_rgb(0.2, 0.2, 0.2); sc.paint()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for bi, T in enumerate(tl):
        draw_frame(surf, ep, tl, bi, T["d"] * frac)
        sc.save(); sc.translate((bi % cols) * tw, (bi // cols) * th); sc.scale(tw / W, th / H)
        sc.set_source_surface(surf, 0, 0); sc.paint(); sc.restore()
        sc.set_source_rgb(1, 1, 0); sc.select_font_face(FONT, 0, 1); sc.set_font_size(18)
        sc.move_to((bi % cols) * tw + 6, (bi // cols) * th + 20); sc.show_text(str(bi))
    p = os.path.join(outdir, "sheet.png"); sheet.write_to_png(p); return p

def main():
    epname = sys.argv[1]; stage = sys.argv[2]
    ep = load(epname)
    voices = dict(VOICES); voices.update(getattr(ep, "VOICES", {}))
    outdir = os.path.join(HERE, "out", epname); os.makedirs(os.path.join(outdir, "seg"), exist_ok=True)
    tlp = os.path.join(outdir, "timeline.json")
    if stage in ("tts", "all") or not os.path.exists(tlp):
        tl, total = build_timeline(ep, voices)
        json.dump(dict(tl=tl, total=total), open(tlp, "w"))
        print("timeline", len(tl), "beats", round(total, 1), "s", flush=True)
    D = json.load(open(tlp)); tl, total = D["tl"], D["total"]
    if stage == "sheet":
        frac = float(sys.argv[3]) if len(sys.argv) > 3 else 0.55
        print(contact_sheet(ep, tl, outdir, frac=frac))
    if stage == "stills":
        prep(ep); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        for spec in sys.argv[3:]:
            i, t = spec.split(":"); draw_frame(surf, ep, tl, int(i), float(t))
            p = os.path.join(outdir, f"still_{i}_{t}.png"); surf.write_to_png(p); print(p)
    if stage in ("video", "all"):
        from multiprocessing import Pool
        jobs = []; b0 = 0; acc = 0.0; idx = 0
        for bi, T in enumerate(tl):
            acc += T["d"]
            if acc > 25 or bi == len(tl) - 1:
                jobs.append((epname, outdir, b0, bi + 1, idx)); idx += 1; b0 = bi + 1; acc = 0.0
        t0 = time.time()
        with Pool(2) as pool:
            for i in pool.imap_unordered(render_chunk, jobs):
                print("seg", i, "/", len(jobs), round(time.time() - t0), "s", flush=True)
        with open(os.path.join(outdir, "concat.txt"), "w") as f:
            for j in range(len(jobs)): f.write(f"file 'seg/s{j:03d}.mp4'\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(outdir, "concat.txt"),
                        "-c", "copy", os.path.join(outdir, "video.mp4")], check=True)
        print("video ok", flush=True)
    if stage in ("audio", "all"):
        r = mix_audio(ep, tl, total, outdir, voices); print("audio", r, flush=True)
        json.dump(r, open(os.path.join(outdir, "loudness.json"), "w"))
    if stage in ("mux", "all"):
        fn = ep.EP["file"] + ".mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(outdir, "video.mp4"), "-i", os.path.join(outdir, "mix.wav"),
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
                        os.path.join(outdir, fn)], check=True)
        write_srt(tl, os.path.join(outdir, ep.EP["file"] + ".srt"))
        print("mux ok", fn, flush=True)
    if stage in ("thumbs", "all"):
        for k, fn in enumerate(ep.THUMBS):
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
            c.set_source_rgb(0, 0, 0); c.paint(); fn(c); surf.flush()
            p = os.path.join(outdir, f"{ep.EP['file']}_thumb{k + 1}.png"); surf.write_to_png(p); print(p)
    if stage in ("package", "all"):
        ch = chapters(ep, tl)
        txt = ep.package(ch, total)
        open(os.path.join(outdir, ep.EP["file"] + "_youtube_package.md"), "w").write(txt); print("package ok")

if __name__ == "__main__":
    main()
