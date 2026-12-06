"""Then-vs-now story reel: Bones Hyland, pro-am (Aug 2024) -> game-winner vs the Clippers (Dec 2, 2026).
Brief: briefs/bones-hyland-comeback.md
  python3 story-reels/bones-hyland.py <workdir>
Inputs in <workdir>/in: raw.mov (first take: pro-am footage + talking head), gw.mov (game-winner clip, 576x1024),
take2.mov (the voiceover re-recorded over the draft, so it is already on the final timeline);
<workdir>/words2.json = transcribe.py on take2.mov. Output: <workdir>/out2/bones-final.mp4.
Sections are timed from the voice (A..E below); each piece of footage is sped/slowed to fill its section.
Source times, overlays and caption breaks are hard-coded for this video."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
WD = sys.argv[1]; IN = f"{WD}/in"; OUT = f"{WD}/out2"; os.makedirs(OUT, exist_ok=True)
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAP = f"{REPO}/.claude/skills/talking-head-captions/scripts/caption.py"
FONT = f"{REPO}/.claude/skills/talking-head-captions/assets/fonts/Montserrat-VariableFont_wght.ttf"
W, H, FPS = 1080, 1920, 30
YEL, WHITE = (255, 216, 77), (255, 255, 255)
END = 16.0
# section boundaries on the new voice (pauses between words in take2)
A, B, C, D, BEAT, E1, E2 = 0.0, 4.95, 7.30, 9.00, 11.40, 12.90, 13.34
GW0 = 1.2       # game-winner clip time at D: the voice ends at clip 3.6s, the make lands at ~4.0s
def run(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
VENC = ["-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", str(FPS)]
PANEL = "split[a][b];[a]scale=1080:1920,boxblur=40:2,eq=brightness=-0.22[bg];[b]scale=1080:1290:flags=lanczos[fg];[bg][fg]overlay=0:100"
def fit(src, s0, s1, t0, t1, vf, name):
    """source s0-s1 played to fill t0-t1 on the timeline"""
    k = (t1 - t0) / (s1 - s0); mi = f",minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1" if k > 1.15 else ""
    n = f"{OUT}/{name}.mp4"
    run("-ss", f"{s0}", "-t", f"{s1-s0}", "-i", src, "-filter_complex",
        f"[0:v]setpts=PTS-STARTPTS,{vf},setpts=PTS*{k:.4f}{mi},fps={FPS},trim=duration={t1-t0:.3f},setsar=1[v]", "-map", "[v]", *VENC, n)
    return n
def face(z):
    cw, ch = int(W / z) // 2 * 2, int(H / z) // 2 * 2
    return f"crop={cw}:{ch}:{(W-cw)//2}:{int((H-ch)*0.45)},scale={W}:{H}:flags=lanczos"
raw, gw = f"{IN}/raw.mov", f"{IN}/gw.mov"
parts = [
    fit(raw, 0.667, 4.0, A, B, "crop=864:1032:48:258," + PANEL, "a_ft"),          # Bones free throw, slow-mo
    fit(raw, 5.4, 5.4 + (C - B), B, C, "crop=1080:1290:0:0," + PANEL, "b_proam"),  # crowd shot, real speed
    fit(raw, 17.28, 18.70, C, D, face(1.0), "c_face"),                            # "and now we see two years later"
    fit(gw, GW0, GW0 + (E1 - D), D, E1, f"scale={W}:{H}:flags=lanczos", "d_gw"),  # game-winner, real speed
    fit(raw, 26.0, 29.10, E1, END, face(1.08), "e_face"),                          # one shot: "(you) gotta keep fighting ... dream"; old "gotta" lands with the new one
]
open(f"{OUT}/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
run("-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt", "-c", "copy", f"{OUT}/video.mp4")
# each part rounds to whole frames, so the real cut to the ending face lands a little before the planned E1
dur = lambda p: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                     capture_output=True, text=True).stdout)
E1_REAL = sum(dur(p) for p in parts[:4]); print("ending face starts at", round(E1_REAL, 3))

# audio: new voice, noise reduced; game-winner call ducked under the voice, full from the make
voice = ("highpass=f=90,afftdn=nr=14:nf=-35:tn=1,equalizer=f=300:t=q:w=1.2:g=-3,equalizer=f=3500:t=q:w=1:g=2,"
         "agate=threshold=0.04:ratio=2:attack=3:release=120:range=0.35,acompressor=threshold=0.1:ratio=3:attack=5:release=80,"
         f"loudnorm=I=-16:TP=-1.5,aresample=48000,aformat=channel_layouts=stereo,atrim=0:{END}")
run("-i", f"{IN}/take2.mov", "-ss", f"{GW0}", "-t", f"{E1-D}", "-i", gw, "-filter_complex",
    f"[0:a]{voice}[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,"
    f"volume='if(lt(t,{BEAT-D:.2f}),0.15,min(2.5,0.15+(t-{BEAT-D:.2f})*12))':eval=frame,"
    f"afade=t=out:st={E1-D-0.25:.2f}:d=0.25,adelay={int(D*1000)}:all=1,apad=whole_dur={END}[g];"
    "[v][g]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9[a]",
    "-map", "[a]", "-c:a", "aac", "-b:a", "192k", f"{OUT}/audio.m4a")
run("-i", f"{OUT}/video.mp4", "-i", f"{OUT}/audio.m4a", "-map", "0:v", "-map", "1:a", "-c", "copy", "-shortest", f"{OUT}/cut.mp4")

# captions from the new take's words, with the two mishearings fixed
ws = json.load(open(f"{WD}/words2.json"))["words"]
fixed = []
for i, w in enumerate(ws):
    t = w["text"]
    if t == "Island": w = dict(w, text="Hyland")
    if t == "in" and i + 1 < len(ws) and ws[i+1]["text"] == "-game":
        fixed.append(dict(w, text="hitting", end=ws[i+1]["start"])); continue
    if t == "-game": w = dict(w, text="game-winning", end=ws[i+1]["end"])
    if t == "winning" and ws[i-1]["text"] == "-game": continue
    if t == "You" and abs(w["start"] - E1) < 0.3: w = dict(w, start=E1_REAL)   # caption changes on the cut
    fixed.append(w)
json.dump({"words": fixed}, open(f"{OUT}/words.json", "w"), indent=0)
print(" ".join(w["text"] for w in fixed))
conf = {"y": 0.73, "size": 68, "max_words": 4, "max_chars": 26, "box_opacity": 215,
        "avoid": [{"from": A, "to": C, "y": 0.77}],
        "starts": [0, 3, 7, 11, 15, 18, 20, 23, 27, 30, 32, 34, 37, 41, 44]}
json.dump(conf, open(f"{OUT}/capconf.json", "w"), indent=1)
subprocess.run(["python3", CAP, f"{OUT}/cut.mp4", f"{OUT}/words.json", f"{OUT}/capconf.json", f"{OUT}/captioned.mp4"], check=True)

def font(s, wt=800):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_axes([wt]); return f
def box_png(lines, cy, size, name, left=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font(size); bbs = [d.textbbox((0, 0), t, font=f) for t, _ in lines]
    lh = size * 1.2; tw = max(b[2] - b[0] for b in bbs); th = lh * len(lines); pad = 28
    cx = W/2 if left is None else left + pad + tw/2
    d.rounded_rectangle([cx - tw/2 - pad, cy - th/2 - pad*0.7, cx + tw/2 + pad, cy + th/2 + pad*0.7], 28, fill=(0, 0, 0, 215))
    for i, ((t, c), b) in enumerate(zip(lines, bbs)):
        d.text((cx - (b[2]-b[0])/2 - b[0], cy - th/2 + i*lh + (lh - size)/2 - b[1] + 4), t, font=f, fill=c)
    p = f"{OUT}/{name}.png"; im.save(p); return p
ov = [  # (png, from, to)
    (box_png([("I FILMED BONES HYLAND", WHITE), ("WHEN THEY CALLED", WHITE), ("HIM A BUST", YEL)], H*0.265, 74, "hook"), 0, 2.9),
    (box_png([("NIKE PRO-AM", YEL), ("VICTORY PARK", WHITE)], H*0.265, 74, "proam"), 2.9, B),
    (box_png([("FEB 2025:", YEL), ("TRADED, THEN CUT", WHITE), ("2 DAYS LATER", WHITE)], H*0.265, 74, "cutcard"), B, C),
    (box_png([("vs the Clippers,", WHITE), ("his OLD team", YEL)], H*0.17, 62, "oldteam", left=36), D, E1_REAL - 0.04),
]
ins = sum((["-i", p] for p, _, _ in ov), [])
chain, last = [], "0:v"
for i, (_, a, b) in enumerate(ov):
    chain.append(f"[{last}][{i+1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[o{i}]"); last = f"o{i}"
chain[-1] = chain[-1][:-len(f"[o{len(ov)-1}]")] + ",format=yuv420p[v]"
run("-i", f"{OUT}/captioned.mp4", *ins, "-filter_complex", ";".join(chain), "-map", "[v]", "-map", "0:a",
    "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-c:a", "copy", "-movflags", "+faststart", f"{OUT}/bones-final.mp4")
print("done", f"{OUT}/bones-final.mp4")
