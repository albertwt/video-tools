"""Caption words + caption config for the cut, timed from the known cut points.
  python3 words.py <cut.segments.json> <words.json> <config.json>
then: python3 ../.claude/skills/talking-head-captions/scripts/caption.py <cut.mp4> <words.json> <config.json> <captioned.mp4>
Whisper's word times on the cut drifted up to 0.5s, so each phrase is placed from the cut points in cut.py
(speech start/end of each segment, on the planned timeline) and shifted to the segment's real start.
One phrase = one caption. Fix mishearings here; the ranking lines are labels on purpose (#1 Nneka ...)."""
import json, sys
PH = [  # (text, start, end) on the cut timeline; each phrase is one caption
    ("Ranking the", 0.00, 1.23), ("free cards I", 1.70, 3.04), ("got at the WNBA game.", 3.40, 5.56),
    ("Georgia Amoore.", 5.74, 7.39), ("Rookie.", 8.17, 8.58), ("Average 20 at Kentucky.", 8.73, 10.09),
    ("Katie Lou", 10.16, 12.28), ("Samuelson.", 12.39, 13.03), ("Averages 4 a game,", 13.16, 14.27),
    ("I think that's", 14.65, 14.88), ("alright,", 14.97, 15.5), ("rank that lower.", 15.6, 16.75),
    ("Jacy Sheldon.", 16.86, 18.42), ("Average is five.", 19.09, 19.83),
    ("I've heard this lady,", 19.92, 20.61), ("Nneka.", 21.31, 21.71), ("17 last season.", 22.41, 23.35),
    ("I think I heard", 23.45, 24.6), ("this girl", 24.7, 25.62), ("on social media.", 26.47, 27.31),
    ("0.1,", 27.42, 28.19), ("0.1 points per game", 28.31, 30.0), ("and you got a card.", 30.57, 31.24),
    ("Ariel Atkins,", 31.34, 32.30), ("I bet on this girl", 32.40, 33.24), ("before, she gets buckets.", 33.24, 33.86),
    ("#1 Nneka", 34.05, 34.30), ("#2 Atkins", 34.45, 35.34), ("#3 Amoore,", 35.45, 35.90),
    ("even though she's a rookie.", 35.90, 36.66), ("Last: Mühl", 36.81, 37.31), ("The rest: doesn't matter", 37.41, 37.97),
]
SEG = json.load(open(sys.argv[1]))
def real(t):
    i = max(k for k, p in enumerate(SEG["planned"]) if p <= t + 1e-6)
    return round(t - SEG["planned"][i] + SEG["real"][i], 3)
words, starts = [], []
for text, a, b in PH:
    ws = text.split(); step = (b - a) / len(ws); starts.append(len(words))
    words += [{"text": w, "start": real(a + i * step), "end": real(a + (i + 1) * step)} for i, w in enumerate(ws)]
json.dump({"words": words}, open(sys.argv[2], "w"), indent=0)
conf = {"y": 0.76, "size": 66, "max_words": 5, "max_chars": 26, "starts": starts, "box_opacity": 215,
        "keep_together": ["The rest: doesn't matter", "even though she's a rookie."]}
json.dump(conf, open(sys.argv[3], "w"), indent=1)
