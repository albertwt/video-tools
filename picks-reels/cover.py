"""Cover image for a picks reel: the full schedule with every ✅/❌, plus a title and the record.
  python3 cover.py <screenshot.jpg> <cover.jpg> [--title "I predicted every|Grizzlies game"] [--score 4-3]
Reuses schedule-reel.py's world, badges and W recolor, so set those up there first.
Also writes <cover>_grid.jpg: the 3:4 centre crop that IG/TikTok profile grids show. Check the title fits in it.
IG: upload as the cover. TikTok only takes a frame from the video (use the end card)."""
import argparse, os, runpy, sys
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument("screenshot"); ap.add_argument("out")
ap.add_argument("--title", default="I predicted every|Grizzlies game", help="lines split with |")
ap.add_argument("--score", default="4-3")
a = ap.parse_args()

sys.argv = ["schedule-reel.py", a.screenshot, "none", "unused"]
m = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "schedule-reel.py"), run_name="cover")
W, H, L, card = m["W"], m["H"], m["L"], m["card"]
m["CARDS"].clear()
im = m["frame"](m["DUR"] - 0.1).convert("RGBA")  # final full-schedule shot: every badge is up

shade = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(shade)
for y in range(0, 820):  # fade the header to dark so the title pops; the ✅/❌ rows stay bright
    d.line([(0, y), (W, y)], fill=(0, 0, 0, int(190 * min(1, (820 - y) / 300))))
im.alpha_composite(shade)
im.alpha_composite(card([L(t) for t in a.title.split("|")], size=80, y=262))
im.alpha_composite(card([L("{%s} so far" % a.score)], size=150, y=500))

rgb = im.convert("RGB"); rgb.save(a.out, quality=92)
root, ext = os.path.splitext(a.out)
rgb.crop((0, 240, W, H - 240)).resize((360, 480)).save(f"{root}_grid{ext}", quality=85)
print(a.out)
