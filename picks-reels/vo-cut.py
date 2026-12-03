"""Cut a voiceover down to chosen segments, with short silences between them.
  python3 vo-cut.py <raw.m4a> <out.m4a>
Pick SEGS from transcribe.py word timings, but put each cut inside a real pause: check the audio level
(word timings can be off by 0.1-0.4s). Re-transcribe the output to confirm every join still reads cleanly."""
import subprocess, sys
SEGS = [  # (start, end, silence after), Grizzlies take 3
    (0.00, 5.13, 0.25),   # Two weeks ago ... got four straight. ("at one point" cut)
    (8.22, 10.66, 0.22),  # Thought the Wizards ... clearly they're not,
    (11.82, 14.15, 0.25), # Cleveland, typically regular season juggernaut.
    (15.40, 16.06, 0.04), # And overall, I
    (16.38, 18.15, 0.35), # couldn't have seen us losing Cam Boozer,
    (25.84, 27.22, 0.10), # Saw them losing to the Lakers, talk
    (27.96, 28.72, 0.0),  # me out of it.
]
parts, f = [], 0.012
for i, (a, b, g) in enumerate(SEGS):
    d = b - a
    parts.append(f"[0:a]atrim={a}:{b},asetpts=N/SR/TB,afade=t=in:d={f},afade=t=out:st={d-f:.3f}:d={f},apad=pad_dur={g}[s{i}]")
fc = ";".join(parts) + ";" + "".join(f"[s{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=0:a=1[out]"
subprocess.run(["ffmpeg","-v","error","-y","-i",sys.argv[1],"-filter_complex",fc,"-map","[out]","-ar","48000","-c:a","aac","-b:a","192k",sys.argv[2]],check=True)
