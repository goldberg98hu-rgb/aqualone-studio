#!/usr/bin/env python3
"""Clocked In renderer: pycairo frames -> ffmpeg (1920x1080, 30 fps). Parchment comic panels, paper-cutout rigs.
usage: render.py <ep_module> <outdir> [--sheet]   (ep_module in episodes/, e.g. ep01)
Writes <outdir>/video.mp4 (or contact sheet with --sheet). Voice: piper via tts.py (hash cache)."""
import sys, os, math, random, subprocess, importlib, json
import cairo, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodes"))
import tts, scenes, diagrams
from rig import draw_fig, ease

W, H, FPS = 1920, 1080, 30
INK = (0.17, 0.11, 0.07); RED = (0.70, 0.08, 0.06)
LEAD, TAIL = 0.25, 0.7
CARD_MIN = {"title": 5.2, "myth0": 2.6, "wage0": 2.4, "verdict0": 2.4, "sources": 8.0, "board": 5.0}

def parchment(seed=7):
    r = np.random.default_rng(seed)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    n = np.zeros((H, W), np.float32)
    for sc, a in ((240, .5), (90, .3), (30, .15), (6, .08)):
        g = r.standard_normal((H // sc + 2, W // sc + 2)).astype(np.float32)
        gy, gx = np.linspace(0, H / sc, H), np.linspace(0, W / sc, W)
        iy, ix = gy.astype(int), gx.astype(int); fy, fx = (gy - iy)[:, None], (gx - ix)[None, :]
        v = (g[iy][:, ix] * (1 - fy) * (1 - fx) + g[iy + 1][:, ix] * fy * (1 - fx) + g[iy][:, ix + 1] * (1 - fy) * fx + g[iy + 1][:, ix + 1] * fy * fx)
        n += a * v
    vig = np.clip(((x / W - .5) ** 2 + (y / H - .5) ** 2) * 2.2, 0, 1)
    base = np.array([0.93, 0.85, 0.68], np.float32)
    img = base[None, None, :] * (1 - 0.06 * n[..., None]) - vig[..., None] * np.array([.28, .25, .2])
    img = np.clip(img, 0, 1)
    a = np.zeros((H, W, 4), np.uint8)
    a[..., 0] = (img[..., 2] * 255); a[..., 1] = (img[..., 1] * 255); a[..., 2] = (img[..., 0] * 255); a[..., 3] = 255
    s = cairo.ImageSurface.create_for_data(bytearray(a.tobytes()), cairo.FORMAT_ARGB32, W, H)
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(out); c.set_source_surface(s); c.paint()
    return out

def text(c, s, x, y, size, rgb=INK, font="FreeSerif", bold=True, italic=False, center=True, alpha=1.0):
    c.select_font_face(font, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); e = c.text_extents(s)
    c.move_to(x - (e.x_advance / 2 if center else 0), y); c.set_source_rgba(*rgb, alpha); c.show_text(s); c.new_path()
    return e.x_advance

def stamp(c, s, x, y, size, k, rot=-0.06):
    """red rubber stamp landing: k 0..1"""
    if k <= 0: return
    sc = 1 + 1.4 * (1 - ease(min(1, k * 2.5))); a = min(1, k * 3)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.select_font_face("Anton"); c.set_font_size(size); e = c.text_extents(s)
    pad = size * .25
    c.set_source_rgba(*RED, .85 * a); c.set_line_width(size * .08)
    c.rectangle(-e.x_advance / 2 - pad, -size * .95, e.x_advance + 2 * pad, size * 1.25); c.stroke()
    c.move_to(-e.x_advance / 2, size * .05); c.show_text(s); c.restore()

def quill_lines(c, lines, x, y, size, k, box=True):
    """hand-written lines revealed by k (0..1); returns pen pos"""
    total = sum(len(l) for l in lines); n = int(total * k); pen = None
    if box and n > 0:
        wmax = max(len(l) for l in lines) * size * .52 + 60
        c.set_source_rgba(.97, .92, .78, .92); c.rectangle(x - 30, y - size - 20, wmax, len(lines) * size * 1.25 + 30); c.fill()
        c.set_source_rgba(*INK, .7); c.set_line_width(3); c.rectangle(x - 30, y - size - 20, wmax, len(lines) * size * 1.25 + 30); c.stroke()
    for i, l in enumerate(lines):
        if n <= 0: break
        part = l[:n]; n -= len(l)
        adv = text(c, part, x, y + i * size * 1.25, size, INK, italic=True, center=False)
        pen = (x + adv, y + i * size * 1.25)
    return pen

def draw_quill(c, x, y, t):
    c.save(); c.translate(x, y + 4 * math.sin(t * 30)); c.rotate(-0.9)
    c.set_source_rgb(.95, .93, .88); c.move_to(0, 0); c.curve_to(20, -60, 60, -150, 30, -230); c.curve_to(10, -150, -5, -60, 0, 0); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(2.5); c.move_to(0, 0); c.line_to(22, -200); c.stroke(); c.restore()

def clock(c, hour, k):
    """HUD clock top-right. hour in 0..23, k = hand sweep progress from previous"""
    cx, cy, R = 1790, 120, 70
    c.new_path()
    c.set_source_rgba(.96, .9, .74, .95); c.arc(cx, cy, R, 0, 7); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(5); c.arc(cx, cy, R, 0, 7); c.stroke()
    for i in range(12):
        a = i / 12 * 2 * math.pi; c.set_line_width(4 if i % 3 == 0 else 2)
        c.move_to(cx + math.sin(a) * R * .78, cy - math.cos(a) * R * .78); c.line_to(cx + math.sin(a) * R * .9, cy - math.cos(a) * R * .9); c.stroke()
    a = (hour % 12 - 1 + ease(k)) / 12 * 2 * math.pi
    c.set_source_rgb(*RED); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(cx, cy); c.line_to(cx + math.sin(a) * R * .6, cy - math.cos(a) * R * .6); c.stroke()
    c.set_source_rgb(*INK); c.arc(cx, cy, 6, 0, 7); c.fill()
    h12 = hour % 12 or 12
    c.set_source_rgba(.96, .9, .74, .95); c.rectangle(cx - 52, cy + R + 8, 104, 46); c.fill()
    text(c, f"{h12} {'AM' if hour < 12 else 'PM'}", cx, cy + R + 44, 36, INK, font="Anton", bold=False)

def panel_border(c):
    c.set_source_rgb(*INK); c.set_line_width(10); c.rectangle(18, 18, W - 36, H - 36); c.stroke()

# ---------- cards ----------
def card(c, kind, lt, dur, ep, paper):
    c.set_source_surface(paper); c.paint()
    k = lambda a, b: max(0, min(1, (lt - a) / max(.01, b - a)))
    if kind == "title":
        o = ease(k(0, 1.2))  # book opens
        c.save(); c.translate(W / 2, H / 2 + 40)
        for side in (-1, 1):
            c.save(); c.scale(side * (1 if side < 0 else max(.02, o)), 1)
            c.set_source_rgb(.36, .18, .08) if (side > 0 and o < .5) else c.set_source_rgb(.97, .93, .8)
            c.rectangle(0, -360, -600, 720); c.fill(); c.set_source_rgb(*INK); c.set_line_width(5); c.rectangle(0, -360, -600, 720); c.stroke()
            c.restore()
        c.restore()
        if o > .95:
            for i in range(9):
                c.set_source_rgba(*INK, .18); c.set_line_width(2); c.move_to(W / 2 - 560, 300 + i * 60); c.line_to(W / 2 - 60, 300 + i * 60); c.stroke()
        stamp(c, "CLOCKED IN", W / 2 + 300, 430, 110, k(1.3, 2.2))
        if lt > 2.4:
            a = k(2.4, 3.0)
            text(c, f"LEDGER {ep['ledger_no']}", W / 2 - 310, 380, 52, INK, alpha=a)
            text(c, ep["job"], W / 2 - 310, 520, 70, INK, font="Anton", bold=False, alpha=a)
            text(c, f"{ep['place']}, {ep['era']}", W / 2 - 310, 610, 50, INK, italic=True, alpha=a)
            text(c, ep.get("shift", "Shift: 9 PM to 5 AM"), W / 2 + 300, 640, 46, INK, italic=True, alpha=k(3.0, 3.6))
        return
    if kind in ("myth0", "myth", "myth2"):
        stamp(c, "MYTH vs. LEDGER", W / 2, 190, 100, 1 if kind != "myth0" else k(.2, 1.0), rot=-.03)
        if kind == "myth0": return
        c.set_source_rgb(*INK); c.set_line_width(4); c.move_to(W / 2, 270); c.line_to(W / 2, 930); c.stroke()
        text(c, "THE MYTH", W / 4, 340, 60, INK, font="Anton", bold=False)
        text(c, "THE LEDGER", 3 * W / 4, 340, 60, INK, font="Anton", bold=False)
        my = ep.get("myth")
        left = my["left"] if my else ["“Paid in scraps.”", "“The poorest in the city.”"]
        for i, l in enumerate(left): text(c, l, W / 4, 470 + i * 90, 64 if (not my and i == 0) else 56, INK, italic=True)
        sk = 1 if kind == "myth2" else k(dur * .25, dur * .4)
        if sk > 0:
            c.set_source_rgba(*RED, .9); c.set_line_width(10)
            for i in range(len(left)): yy = 450 + i * 90; c.move_to(W / 4 - 300, yy); c.line_to(W / 4 - 300 + 600 * sk, yy - 10); c.stroke()
        lines = my["right"] if my else ["2 shillings per ton", "(late 1400s)", "builder: about 6d a day", "1 ton = 4 days' wages"]
        pen = quill_lines(c, lines, W / 2 + 120, 470, 54, 1 if kind == "myth2" else k(dur * .35, dur * .9), box=False)
        if pen and kind == "myth": draw_quill(c, *pen, lt)
        if kind == "myth2":
            text(c, my["verdict"] if my else "Outcasts? Yes.   Poor? No.", W / 2, 880, 70, RED, font="Anton", bold=False, alpha=k(.3, 1.2))
        return
    if kind in ("wage0", "wage"):
        stamp(c, "WAGE LEDGER", W / 2, 180, 100, 1 if kind == "wage" else k(.2, 1.0), rot=-.03)
        if kind == "wage0": return
        wg = ep.get("wage")
        lines = wg["lines"] if wg else ["3 tons x 2s = 6s for the crew", "Wat 3s   Simkin 2s   Hob 1s", "+ 1s for returning the ring",
                 "Builder's wage: 6d a day", "Wat's 4s = 8 days' wages", "Today: roughly $2,000*"]
        pen = quill_lines(c, lines, 420, 340, wg.get("size", 62) if wg else 62, k(.3, dur * .85), box=False)
        if pen: draw_quill(c, *pen, lt)
        text(c, wg["foot"] if wg else "*measured by a skilled tradesperson's day rate today", W / 2, 1000, 30, INK, italic=True, alpha=k(dur * .8, dur * .9))
        return
    if kind == "verdict0":
        stamp(c, "ARCHIVIST'S VERDICT", W / 2, H / 2, 110, k(.2, 1.0), rot=-.04); return
    if kind == "board":
        text(c, "WORST JOBS LEADERBOARD", W / 2, 200, 90, INK, font="Anton", bold=False)
        rows = list(ep.get("board", [("1", "Gong Farmer", "London, 1480s")])); nb = ep.get("board_new", 0)
        rows += [(str(i), "...", "") for i in range(len(rows) + 1, 6)]
        for i, (n, j, p) in enumerate(rows):
            y = 340 + i * 120; a = k(.3 + i * .25, .8 + i * .25)
            c.set_source_rgba(*INK, .4 * a); c.set_line_width(2); c.move_to(400, y + 30); c.line_to(1520, y + 30); c.stroke()
            text(c, n, 460, y, 70, RED if i == nb else INK, font="Anton", bold=False, alpha=a)
            text(c, j, 560, y, 64, INK, center=False, alpha=a); text(c, p, 1160, y, 44, INK, italic=True, center=False, alpha=a)
        stamp(c, f"No. {nb + 1}", 1640, 470 + nb * 120, 70, k(1.2, 2.0), rot=.12)
        return
    if kind == "sources":
        text(c, "Sources consulted", W / 2, 170, 80, INK, font="Anton", bold=False)
        for i, s in enumerate(ep["sources"]):
            text(c, s, W / 2, 290 + i * 78, 40, INK, italic=True, alpha=k(.2 + i * .2, .6 + i * .2))
        text(c, "Characters and story are original. Facts from the sources above.", W / 2, 820, 34, INK, alpha=k(2, 2.5))
        stamp(c, ep.get("next_ledger", "NEXT LEDGER: THE KNOCKER-UPPER"), W / 2, 960, 64, k(2.5, 3.3), rot=-.02)

# ---------- timeline ----------
def build(ep_mod, cache):
    m = importlib.import_module(ep_mod)
    beats, t, hour = [], 0.0, None
    for b in m.BEATS:
        b = dict(b); wav = tts.say(b["t"], cache) if b["t"] else None
        sp = tts.dur(wav) if wav else 0
        d = max(sp + LEAD + TAIL, CARD_MIN.get(b.get("card"), 0), 2.0)
        if "d" in b: d = max(d, 7.0)
        b.update(start=t, dur=d, wav=wav, prev_hour=hour)
        if "hour" in b: hour = b["hour"]
        b["cur_hour"] = hour
        beats.append(b); t += d
    ep = dict(m.EP); ep["sources"] = m.SOURCES; ep["title"] = m.TITLE
    return beats, t, ep

CAMS = {"in": (1.0, 1.08, 0, 0), "out": (1.08, 1.0, 0, 0), "panR": (1.07, 1.07, -50, 50), "panL": (1.07, 1.07, 50, -50), "still": (1.02, 1.03, 0, 0)}

class Ctx:
    def __init__(self, beats, ep):
        self.paper = parchment(); self.bg = {}; self.beats = beats; self.ep = ep
    def scene_bg(self, name):
        if name not in self.bg:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
            c.set_source_surface(self.paper); c.paint(); scenes.SCENES[name](c); self.bg[name] = s
        return self.bg[name]

def frame(cx, bi, lt, surf):
    b = cx.beats[bi]; c = cairo.Context(surf); dur = b["dur"]; p = lt / dur
    if "card" in b:
        card(c, b["card"], lt, dur, cx.ep, cx.paper)
    elif "d" in b:
        c.set_source_surface(cx.paper); c.paint()
        diagrams.draw(c, b["d"], min(1, lt / (dur * .72)), lt, text, draw_quill)
    else:
        z0, z1, x0, x1 = CAMS[b.get("cam", "still")]; z = z0 + (z1 - z0) * ease(p); dx = x0 + (x1 - x0) * ease(p)
        c.save(); c.translate(W / 2 + dx, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        c.set_source_surface(cx.scene_bg(b["s"])); c.paint()
        if b["s"] == "pit":
            prev = next((cx.beats[j].get("fill") for j in range(bi - 1, -1, -1) if "fill" in cx.beats[j]), b.get("fill", .9))
            cur_fill = prev + (b.get("fill", prev) - prev) * ease(min(1, lt / 1.5)); scenes.pit_fill(c, cur_fill)
        scenes.CUR = b
        scenes.animate(c, b["s"], b["start"] + lt)
        gs = scenes.FIGSCALE.get(b["s"], 1.2)
        for f in b.get("figs", []):
            who, pose, x, y, sc, face = f
            if b["s"] == "pit" and y <= 400: y = 360
            if b["s"] == "pit" and y > 400:  # inside the pit: stand on the muck surface / dangle just above it
                y = scenes.level(cur_fill) - (40 if pose == "hang" else -6)
            draw_fig(c, who, pose, x, y, sc * gs, face, b["start"] + lt, lt)
        scenes.front(c, b["s"], b["start"] + lt)
        c.restore()
        if b.get("ink"):
            pen = quill_lines(c, b["ink"], 90, 240, 52, min(1, max(0, (lt - .6) / max(1, dur * .45))))
            if pen and lt < dur * .5 + .6: draw_quill(c, *pen, lt)
    if b.get("cur_hour") is not None and "card" not in b and "d" not in b and b["s"] not in cx.ep.get("noclock", ("modern", "archive", "sewer")):
        kk = 1.0 if b.get("prev_hour") == b["cur_hour"] or "hour" not in b else min(1, lt / .8)
        clock(c, b["cur_hour"], kk)
    panel_border(c)

def render_range(args):
    ep_mod, cache, out, i0, i1 = args
    os.nice(10)
    beats, total, ep = build(ep_mod, cache); cx = Ctx(beats, ep)
    n0, n1 = int(round(beats[i0]["start"] * FPS)), int(round((beats[i1 - 1]["start"] + beats[i1 - 1]["dur"]) * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-threads", "2", out], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); bi = i0
    for n in range(n0, n1):
        t = n / FPS
        while bi < i1 - 1 and t >= beats[bi]["start"] + beats[bi]["dur"]: bi += 1
        frame(cx, bi, t - beats[bi]["start"], surf); surf.flush()
        ff.stdin.write(surf.get_data())
    ff.stdin.close(); ff.wait(); return out

def main():
    ep_mod, outdir = sys.argv[1], os.path.abspath(sys.argv[2]); os.makedirs(outdir, exist_ok=True)
    cache = os.environ.get("TTS_CACHE", "/tmp/ci_tts")
    beats, total, ep = build(ep_mod, cache)
    print(f"{len(beats)} beats, {total/60:.2f} min", flush=True)
    if "--sheet" in sys.argv:
        cx = Ctx(beats, ep); cols, sw = 6, 320; rows = math.ceil(len(beats) / cols)
        sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * sw, rows * 180); sc = cairo.Context(sheet)
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        for i, b in enumerate(beats):
            frame(cx, i, b["dur"] * .7, surf)
            sc.save(); sc.translate((i % cols) * sw, (i // cols) * 180); sc.scale(sw / W, 180 / H); sc.set_source_surface(surf); sc.paint(); sc.restore()
            text(sc, str(i), (i % cols) * sw + 20, (i // cols) * 180 + 30, 24, RED)
        sheet.write_to_png(f"{outdir}/sheet.png"); return
    json.dump([dict(i=i, start=b["start"], dur=b["dur"], hour=b.get("hour")) for i, b in enumerate(beats)], open(f"{outdir}/timeline.json", "w"))
    import audio
    audio.mix(beats, total, f"{outdir}/audio.wav")
    half = len(beats) // 2
    while half < len(beats) and beats[half]["start"] < total / 2: half += 1
    parts = [(ep_mod, cache, f"{outdir}/part{i}.mp4", a, b) for i, (a, b) in enumerate(((0, half), (half, len(beats))))]
    with Pool(2) as pool: outs = pool.map(render_range, parts)
    open(f"{outdir}/parts.txt", "w").write("".join(f"file '{o}'\n" for o in outs))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{outdir}/parts.txt", "-i", f"{outdir}/audio.wav",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest", f"{outdir}/video.mp4"], check=True)
    print("done", f"{outdir}/video.mp4")

if __name__ == "__main__":
    main()
