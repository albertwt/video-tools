"""Cut an unscripted talking-head take into a tight reel (WNBA cards ranking, briefs/wnba-cards-ranking.md).
  python3 cut.py <raw.mov> <cut.mp4>
Keeps the SEGS below in order, alternating a slight punch-in at every cut to hide jump cuts.
Pick SEGS from transcribe.py word times, but put every cut inside a real pause (check the audio level).
A third value in a segment puts footage from another time under that audio (show the card being talked about).
Also writes <cut>.segments.json with each segment's planned and real start, for words.py."""
import json, os, subprocess, sys, tempfile
SRC, OUT = sys.argv[1], sys.argv[2]
SEGS = [  # (start, end[, video start]) in the raw clip; a 3rd value puts other footage under that audio
    (1.74, 7.40),   # ranking the free cards I got at the WNBA game
    (8.80, 10.60),  # Georgia Amoore
    (12.50, 13.70), # (card) rookie
    (14.45, 15.88), # average 20 at Kentucky
    (19.40, 21.65), # Katie Lou
    (22.45, 23.20), # Samuelson
    (25.30, 27.12), # just 4 a game, I think that's
    (28.50, 30.40), # alright, rank that lower
    (31.28, 33.50), # Jacy Sheldon (+ card)
    (36.28, 37.12), # average is five
    (41.30, 43.18), # I've heard of this lady, Nneka
    (44.00, 44.60), # (card up)
    (46.42, 47.45), # 17 last season
    (51.22, 55.20), # I think I've heard of this girl on social media
    (57.28, 58.15), # point one
    (60.50, 63.55), # 0.1 points per game and you got a card
    (66.12, 68.80), # Ariel Atkins, I bet on this girl before, she gets buckets
    (72.98, 73.40), # one
    (74.92, 75.94), # two
    (77.08, 78.42, 78.00), # probably three, even though she's a rookie (video: Amoore card held up)
    (81.60, 82.24, 52.30), # she's last (video: Mühl card, matches the ranking)
    (83.92, 84.54), # it doesn't matter
]
ZOOM = [1.0, 1.08]
f = 0.015
tmp = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(OUT)))
names = []
for i, seg in enumerate(SEGS):
    a, b = seg[:2]; va = seg[2] if len(seg) > 2 else a
    z = ZOOM[i % 2]; d = b - a
    cw, ch = int(1080 / z) // 2 * 2, int(1920 / z) // 2 * 2
    x, y = (1080 - cw) // 2, int((1920 - ch) * 0.45)
    n = os.path.join(tmp, f"s{i:02d}.mp4"); names.append(n)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{va}", "-t", f"{d}", "-i", SRC, "-ss", f"{a}", "-t", f"{d}", "-i", SRC, "-map", "0:v:0", "-map", "1:a:0",
        "-vf", f"crop={cw}:{ch}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1,fps=60",
        "-af", f"afade=t=in:d={f},afade=t=out:st={d-f:.3f}:d={f}",
        "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", "-threads", "2",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", n], check=True)
lst = os.path.join(tmp, "list.txt")
open(lst, "w").write("".join(f"file '{n}'\n" for n in names))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", OUT], check=True)
# each segment's video rounds up to a whole frame, so real starts drift from the planned ones (~0.3s after 22 cuts)
planned, real, p, r = [], [], 0.0, 0.0
for g, n in zip(SEGS, names):
    planned.append(round(p, 3)); real.append(round(r, 3)); p += g[1] - g[0]
    r += float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration",
                               "-of", "csv=p=0", n], capture_output=True, text=True).stdout)
json.dump({"planned": planned, "real": real}, open(os.path.splitext(OUT)[0] + ".segments.json", "w"))
print("total", round(p, 2), "s planned,", round(r, 2), "s real")
