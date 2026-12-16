"""Picks reel: animate ONE schedule screenshot into a 9:16 video (zooms/pans, ✅/❌ badges, text cards),
synced to a cut voiceover. Built for the Grizzlies 4-3 picks video (Nov 2026).

  python3 schedule-reel.py <screenshot.jpg> <voiceover.m4a | none> <out.mp4>
  python3 schedule-reel.py <screenshot.jpg> none <prefix> --frames 1,5.6,9   # stills to check placement

Everything specific to that video is in the CONFIG sections below, in screenshot pixels (920x2000):
W_MARKS (red W picks to recolor green), KEYS (camera), BADGES, RING, CARDS, DUR.
For a new screenshot: find box coordinates on the image, re-time KEYS/BADGES to the voiceover's
word timings (transcribe.py), render --frames, look, then render the video.
Word captions are added afterwards with the caption skill's caption.py (see PLAYBOOK.md)."""
import sys, math, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, DUR = 1080, 1920, 30, 17.35
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".claude", "skills", "talking-head-captions",
                    "assets", "fonts", "Montserrat-VariableFont_wght.ttf")
AUDIO = sys.argv[2]  # cut voiceover, or 'none' for a silent render
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
YEL, WHITE = (255, 216, 77), (255, 255, 255)
AR = W / H  # 0.5625

src = Image.open(sys.argv[1]).convert("RGB")
SW, SH = src.size  # 920x2000

# recolor the hand-drawn red W picks to green (L picks and the WAS slash stay red)
W_MARKS = [(195, 1075, 290, 1205), (775, 1090, 875, 1195), (190, 1290, 290, 1420),
           (805, 1585, 900, 1690), (215, 1805, 310, 1910)]  # GSW 19, CHA 23, LAC 25, MIL Dec 12, GSW Dec 14
_a = np.asarray(src).astype(float)
for x0, y0, x1, y1 in W_MARKS:
    r = _a[y0:y1, x0:x1]
    alpha = np.clip((r[..., 0] - np.maximum(r[..., 1], r[..., 2])) / 181.0, 0, 1)[..., None]
    r += alpha * (np.array([40, 200, 80]) - np.array([185, 4, 4]))
src = Image.fromarray(np.clip(_a, 0, 255).astype(np.uint8))
TOP = 130  # crop the phone status bar

# world = screenshot surrounded by a blurred, darkened copy (fills the edges on wide/low views)
P = 400
bg = src.resize((SW + 2 * P, SH + 2 * P), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
bg = ImageEnhance.Brightness(bg).enhance(0.35)
world = bg.copy(); world.paste(src, (P, P))
draw_w = ImageDraw.Draw(world)
draw_w.rectangle([P, P, P + SW, P + TOP], fill=(0, 0, 0))  # hide status bar even when padding shows above

def font(size):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_axes([800]); return f

# ---------- camera: (cx, cy, view height) in screenshot pixels ----------
def cam(cx, cy, vh, clamp=True):
    vw = vh * AR
    if clamp and vw <= SW: cx = min(max(cx, vw / 2), SW - vw / 2)
    return (cx, cy, vh)

FULL = cam(460, 1080, 1900)
FULL2 = cam(460, 1060, 1790)
WIDE = cam(460, 1110, 1530)
KEYS = [  # (time, camera) synced to vo_cut.m4a
    (0.0, FULL), (2.9, FULL2),
    (3.2, WIDE), (5.15, cam(460, 1110, 1480)),                          # "4-3, got four straight"
    (5.55, cam(460, 840, 960)), (7.83, cam(460, 846, 920)),              # "I thought the Wizards ... not"
    (8.18, cam(748, 840, 960)), (10.23, cam(748, 846, 920)),             # "Cleveland ... juggernaut"
    (10.63, cam(460, 1240, 1500)), (12.78, cam(460, 1320, 1500)),        # "...losing Cam Boozer": December
    (13.23, cam(748, 1270, 960)), (14.73, cam(748, 1276, 920)),         # "I still have them losing to the Lakers"
    (15.33, FULL), (DUR, FULL),                                          # "talk me out of it" + hold
]
def ease(u): return u * u * (3 - 2 * u)
def camera(t):
    for (t0, a), (t1, b) in zip(KEYS, KEYS[1:]):
        if t0 <= t <= t1:
            u = (t - t0) / (t1 - t0)
            hold = (t1 - t0) > 1.0  # long segments = slow linear drift; short = eased move
            u = u if hold else ease(u)
            vh = math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * u)
            return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, vh)
    return KEYS[-1][1]

def to_screen(c, x, y):
    cx, cy, vh = c; s = H / vh
    return (x - cx) * s + W / 2, (y - cy) * s + H / 2, s

# ---------- ✅ / ❌ badges, pinned to the games' top-right corners ----------
def badge(ok, px=600):
    ss = 4; n = px * ss; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    col = (46, 190, 84) if ok else (226, 40, 40)
    d.rounded_rectangle([0, 0, n - 1, n - 1], radius=n // 5, fill=WHITE)
    b = n // 16
    d.rounded_rectangle([b, b, n - 1 - b, n - 1 - b], radius=n // 6, fill=col)
    lw = n // 9
    if ok:
        pts = [(n * .26, n * .53), (n * .43, n * .70), (n * .75, n * .32)]
        d.line(pts, fill=WHITE, width=lw, joint="curve")
        for p in pts: d.ellipse([p[0] - lw / 2, p[1] - lw / 2, p[0] + lw / 2, p[1] + lw / 2], fill=WHITE)
    else:
        for a, b2 in [((n * .3, n * .3), (n * .7, n * .7)), ((n * .7, n * .3), (n * .3, n * .7))]:
            d.line([a, b2], fill=WHITE, width=lw)
            for p in (a, b2): d.ellipse([p[0] - lw / 2, p[1] - lw / 2, p[0] + lw / 2, p[1] + lw / 2], fill=WHITE)
    return im.resize((px, px), Image.LANCZOS)
BADGE = {True: badge(True), False: badge(False)}
BSIZE = 70  # in screenshot pixels; badges sit INSIDE their game box (on a corner they read as the box above)
BADGES = [  # pops in game order on "four straight", then the misses on their own lines
    ((262, 1022), True, 4.4),    # GSW
    ((550, 1022), True, 4.55),   # MIN 21
    ((839, 1022), True, 4.7),    # CHA
    ((262, 1237), True, 4.85),  # LAC
    ((550, 1237), False, 5.05), # MIN 27: the streak ends
    ((492, 905), False, 7.45),   # WAS (bottom middle: the hand-drawn slash fills the top right), on "they're not"
    ((839, 807), False, 9.53),  # CLE, on "juggernaut"
]
RING = ((615, 1192, 882, 1385), 13.83, 15.43)  # LAL box: pulsing yellow outline
RING = ((615, 1192, 882, 1385), 11.4, 15.3)  # LAL box: pulsing yellow outline
RING = ((615, 1192, 882, 1385), 13.7, 16.5)  # LAL box: pulsing yellow outline
def pop_scale(t, t0):  # ease-out-back: 0 -> ~1.1 -> 1 over 0.3s
    u = (t - t0) / 0.3
    if u <= 0: return 0.0
    if u >= 1: return 1.0
    c1 = 1.70158; return 1 + (c1 + 1) * (u - 1) ** 3 + c1 * (u - 1) ** 2

# ---------- captions ----------
def emoji_img(ch, h):
    e = ImageFont.truetype(EMOJI, 109); im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=e, embedded_color=True)
    im = im.crop(im.getbbox()); r = h / im.height
    return im.resize((int(im.width * r), int(h)), Image.LANCZOS)

def is_emoji(tok): return any(ord(c) > 0x2500 for c in tok)

def card(lines, size=72, y=215):
    """lines: list of lists of (text, color). One dark rounded box per line, centered."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img); f = font(size)
    asc, desc = f.getmetrics(); lh = asc + desc; pad = 24; cy = y; rows = []
    for ln in lines:
        parts = []
        for i, (txt, col) in enumerate(ln):
            if is_emoji(txt): im = emoji_img(txt, size * 1.0); parts.append(("img", im, im.width))
            else: parts.append(("txt", (txt, col), d.textlength(txt, font=f)))
        sp = d.textlength(" ", font=f)
        tw = sum(p[2] for p in parts) + sp * (len(parts) - 1)
        x = (W - tw) / 2
        rows.append((x, tw, cy, parts, sp))
        cy += lh + 16
    mw = max(r[1] for r in rows)
    d.rounded_rectangle([(W - mw) / 2 - pad - 4, y - pad + 6, (W + mw) / 2 + pad + 4, cy - 16 + lh * 0 + pad - 6 + 0], radius=26, fill=(0, 0, 0, 215))
    for x, tw, cy, parts, sp in rows:
        for kind, val, w in parts:
            if kind == "txt": d.text((x, cy), val[0], font=f, fill=val[1])
            else: img.alpha_composite(val, (int(x), int(cy + (lh - val.height) / 2)))
            x += w + sp
    return img

def L(s):
    """'{yellow} plain 🤷' -> tokens. Words in {} are yellow."""
    out = []; yel = False
    for w in s.split(" "):
        o = w
        if w.startswith("{"): yel = True; w = w[1:]
        end = w.endswith("}")
        if end: w = w[:-1]
        out.append((w, YEL if yel else WHITE))
        if end: yel = False
    # merge consecutive same-color words
    merged = []
    for w, c in out:
        if merged and merged[-1][1] == c and not is_emoji(w) and not is_emoji(merged[-1][0]):
            merged[-1] = (merged[-1][0] + " " + w, c)
        else: merged.append((w, c))
    return merged

CARDS = [  # (start, end, image); word captions (caption.py) cover the voiceover from 3.0s
    (0.0, 3.0, card([L("{2 weeks ago,} I predicted"), L("every Grizzlies game")], size=74)),
    (5.2, 10.33, card([L("every miss ="), L("me doubting them 😭")], size=76)),
    (15.48, DUR + 1, card([L("{4-3} so far"), L("Lakers today: W or L? 👇")], size=76)),
]

def frame(t):
    c = camera(t); cx, cy, vh = c; vw = vh * AR
    x0, y0 = cx - vw / 2 + P, cy - vh / 2 + P; s = vh / H
    im = world.transform((W, H), Image.AFFINE, (s, 0, x0, 0, s, y0), resample=Image.BICUBIC).convert("RGBA")
    for (bx, by), ok, t0 in BADGES:
        k = pop_scale(t, t0)
        if k <= 0: continue
        sx, sy, sc = to_screen(c, bx, by); size = max(2, int(BSIZE * sc * k))
        b = BADGE[ok].resize((size, size), Image.LANCZOS)
        im.alpha_composite(b, (int(sx - size / 2), int(sy - size / 2)))
    (rx0, ry0, rx1, ry1), r0, r1 = RING
    if r0 <= t < r1:
        ax, ay, _ = to_screen(c, rx0, ry0); bx2, by2, sc = to_screen(c, rx1, ry1)
        a = min(1, (t - r0) / 0.25) * (0.65 + 0.35 * math.sin((t - r0) * 2 * math.pi * 1.2))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).rounded_rectangle([ax - 6, ay - 6, bx2 + 6, by2 + 6], radius=int(22 * sc), outline=(255, 216, 77, int(255 * a)), width=max(4, int(5 * sc)))
        im.alpha_composite(ov)
    for t0, t1, cimg in CARDS:
        if t0 <= t < t1:
            a = 1.0 if t0 == 0 else min(1.0, (t - t0) / 0.12)
            if a < 1: cimg = cimg.copy(); cimg.putalpha(cimg.getchannel("A").point(lambda v: int(v * a)))
            im.alpha_composite(cimg)
    return im.convert("RGB")

if __name__ == "__main__":
    out = sys.argv[3]
    if len(sys.argv) > 4 and sys.argv[4] == "--frames":
        for ts in sys.argv[5].split(","):
            frame(float(ts)).save(f"{out}_{ts}.jpg", quality=85)
        sys.exit()
    n = int(DUR * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-"] + (["-i", AUDIO] if AUDIO != "none" else
                          ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]) + [
                          "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                          "-af", "apad", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
