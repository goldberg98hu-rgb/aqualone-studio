"""THE ROUNDS thumbnail: video frame (captions cropped off) + red ROUND badge top-left + 2-3 word rule.
usage: python3 rounds_thumb.py video.mp4 seconds ROUND_NUMBER "RULE TEXT" out.jpg [crop_x_center]"""
import sys, subprocess, cairo, os
v, sec, rnd, rule, out = sys.argv[1:6]; cx = float(sys.argv[6]) if len(sys.argv) > 6 else .5
W, H = 1280, 720
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", sec, "-i", v, "-frames:v", "1",
                "-vf", f"scale=1280:720,crop=1040:585:{int(max(0, min(240, cx * 1280 - 520)))}:0,scale=1280:720,eq=contrast=1.12:saturation=1.15", "/tmp/_rf.png"], check=True)
img = cairo.ImageSurface.create_from_png("/tmp/_rf.png")
s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
c.set_source_surface(img, 0, 0); c.paint()
g = cairo.LinearGradient(0, 0, W * .6, 0); g.add_color_stop_rgba(0, 0, 0, 0, .75); g.add_color_stop_rgba(1, 0, 0, 0, 0)
c.set_source(g); c.paint()
g = cairo.RadialGradient(W / 2, H / 2, H * .3, W / 2, H / 2, W * .75); g.add_color_stop_rgba(0, .6, 0, 0, 0); g.add_color_stop_rgba(1, .35, 0, 0, .55)
c.set_source(g); c.paint()
c.select_font_face("Anton")
def txt(t, x, y, size, col, stroke=10):
    c.set_font_size(size); c.move_to(x, y); c.text_path(t)
    c.set_source_rgb(0, 0, 0); c.set_line_width(stroke); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
# badge
c.set_font_size(110); bw = c.text_extents(f"ROUND {rnd}").x_advance + 60
c.rectangle(36, 36, bw, 150); c.set_source_rgb(.86, .06, .06); c.fill()
c.rectangle(36, 36, bw, 150); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke()
c.set_font_size(110); c.move_to(66, 160); c.set_source_rgb(1, 1, 1); c.show_text(f"ROUND {rnd}")
y = 330
for line in rule.split("|"):
    txt(line.strip(), 52, y, 128, (1, 1, 1)); y += 140
s.write_to_png("/tmp/_rt.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_rt.png", "-q:v", "2", out], check=True); print(out)
