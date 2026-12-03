"""Add the hook text (0-3s) and a 3.5s final-ranking end card (blurred last frame) to the captioned cut.
  python3 finish.py <captioned.mp4> <final.mp4> <work-folder>
Hook text, ranking rows and the comment question are hard-coded below."""
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
IN, OUT, WORK = sys.argv[1:4]
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".claude", "skills", "talking-head-captions",
                    "assets", "fonts", "Montserrat-VariableFont_wght.ttf")
W, H = 1080, 1920; YEL = (255, 216, 77); WHITE = (255, 255, 255)
def font(s, wt=800):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_axes([wt]); return f
def box_text(d, cx, cy, lines, size, pad=26):
    f = font(size); hs = [d.textbbox((0, 0), t, font=f) for t, _ in lines]
    lh = size * 1.18; tw = max(b[2] - b[0] for b in hs); th = lh * len(lines)
    d.rounded_rectangle([cx - tw / 2 - pad, cy - th / 2 - pad * 0.7, cx + tw / 2 + pad, cy + th / 2 + pad * 0.7], 28, fill=(0, 0, 0, 215))
    for i, ((t, c), b) in enumerate(zip(lines, hs)):
        d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - th / 2 + i * lh + (lh - size) / 2 - b[1] + 4), t, font=f, fill=c)
# hook
hook = Image.new("RGBA", (W, H), (0, 0, 0, 0))
box_text(ImageDraw.Draw(hook), W / 2, H * 0.535, [("FREE WNBA CARDS,", WHITE), ("RANKED", YEL)], 92)
hook.save(f"{WORK}/hook.png")
# end card from the last frame, blurred and darkened
subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.05", "-i", IN, "-frames:v", "1", f"{WORK}/last.png"], check=True)
bg = Image.open(f"{WORK}/last.png").convert("RGB").filter(ImageFilter.GaussianBlur(28))
bg = Image.blend(bg, Image.new("RGB", (W, H)), 0.62)
d = ImageDraw.Draw(bg)
def center(t, y, size, c, wt=800):
    f = font(size, wt); b = d.textbbox((0, 0), t, font=f); d.text(((W - (b[2] - b[0])) / 2 - b[0], y), t, font=f, fill=c)
center("FINAL RANKING", H * 0.17, 96, YEL)
rows = [("1", "Nneka Ogwumike"), ("2", "Ariel Atkins"), ("3", "Georgia Amoore"),
        ("–", "Katie Lou Samuelson"), ("–", "Jacy Sheldon"), ("LAST", "Nika Mühl")]
y = H * 0.27
for k, name in rows:
    if k == "–" and name == "Katie Lou Samuelson":
        center("doesn't matter tier", y + 10, 40, (200, 200, 200), 600); y += 70
    if k == "LAST": y += 30
    fk, fn = font(70), font(70, 700)
    d.text((150, y), k, font=fk, fill=YEL); d.text((150 + (230 if k == "LAST" else 110), y), name, font=fn, fill=WHITE)
    y += 100
center("Who's your #1?", H * 0.715, 64, WHITE)
bg.save(f"{WORK}/endcard.png")
fps = "60"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", fps, "-t", "3.5", "-i", f"{WORK}/endcard.png",
    "-f", "lavfi", "-t", "3.5", "-i", "anullsrc=r=48000:cl=stereo", "-vf", "fade=t=in:d=0.2,format=yuv420p",
    "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", f"{WORK}/end.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", IN, "-i", f"{WORK}/hook.png", "-filter_complex",
    "[0:v][1:v]overlay=0:0:enable='lt(t,3.0)',format=yuv420p[v]", "-map", "[v]", "-map", "0:a",
    "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-threads", "2", "-r", fps, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", f"{WORK}/main.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/main.mp4", "-i", f"{WORK}/end.mp4", "-filter_complex",
    "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "fast",
    "-threads", "2", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
