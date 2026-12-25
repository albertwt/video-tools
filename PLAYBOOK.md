# video-tools playbook
How Claude works in this repo: where each kind of video starts, what every script does, and the lessons learned
from past videos. `CLAUDE.md` loads this file into every session. (The public overview is `README.md`.)

What's here: a caption skill, the editing scripts behind past videos (`picks-reels/`, `talking-head-edits/`,
`story-reels/`, `game-clips/`), briefs from videos that worked (`briefs/`) and lessons learned (below).

## Starting a new video (next session)
1. Start a session on this repo (the "Test" environment installs Whisper automatically).
2. Attach your files in chat. For big ones on Google Drive, set sharing to **"Anyone with the link"** and paste
   the link (the Drive connector alone can't pull large videos).
3. Say what you want, for example:
   - "caption this"
   - "new video, use the Rock vs Evo brief as a template, here's my brief: ..."
   - No brief yet? Fill in `briefs/_TEMPLATE.md` first.
4. Download the finished video from the chat; the session's files are deleted when it ends.

## Skills (load automatically when a Claude Code session starts with this repo)
- `.claude/skills/talking-head-captions/`: word-timed captions for vertical talking-head videos with
  free local Whisper. Avoids the face, on-screen overlays and the TikTok/IG UI.
  Say: "caption this video" and attach the clip.

## Picks reels (one screenshot + voiceover)
`picks-reels/` holds the scripts behind the Grizzlies 4-3 picks video (`briefs/grizzlies-picks-4-3.md`):
- `vo-cut.py <raw.m4a> <out.m4a>`: keep chosen voiceover segments, shorten the pauses between them
- `schedule-reel.py <screenshot.jpg> <voiceover.m4a|none> <out.mp4>`: zooms/pans over the screenshot, ✅/❌ badges,
  recolors W picks green, text cards. Add `--frames 1,5,9` to write stills instead of a video.
- `captions-config.json`: config for the caption skill's `caption.py`, run on the output for word captions.
- `cover.py <screenshot.jpg> <cover.jpg> [--title "line 1|line 2"] [--score 4-3]`: cover image (full schedule +
  title + record) and a `_grid` preview of the 3:4 profile-grid crop. IG takes the image; TikTok only takes a video frame.

Order: transcribe the raw take (`transcribe.py`) → `vo-cut.py` → transcribe the cut → `schedule-reel.py` → `caption.py`.
Box coordinates, camera moves and timings are hard-coded for that screenshot and take (CONFIG sections in the script).

## Talking-head edits (an unscripted take, cut tight)
`talking-head-edits/` holds the scripts behind the WNBA cards ranking video (`briefs/wnba-cards-ranking.md`):
- `cut.py <raw.mov> <cut.mp4>`: keeps the chosen segments, alternates a 1.0x/1.08x punch-in at each cut, can put
  other footage under a line of audio. Writes `<cut>.segments.json` (real segment starts, for caption timing).
- `words.py <cut.segments.json> <words.json> <config.json>`: caption phrases timed from the cut points, plus the
  config for the caption skill's `caption.py`.
- `finish.py <captioned.mp4> <final.mp4> <work-folder>`: hook text (0-3s) and a final-ranking end card.

Order: `transcribe.py` on the raw take → pick segments in `cut.py` → `cut.py` → `words.py` → `caption.py` → `finish.py`.
Segment times, caption phrases, hook and ranking are hard-coded for that take.

## Story reels (my own footage + a news moment)
`story-reels/bones-hyland.py` is the script behind the Bones Hyland comeback video (`briefs/bones-hyland-comeback.md`):
my 2024 pro-am footage, my talking head and a game-winner clip, timed to a voiceover, with captions and text cards.
Run: `python3 story-reels/bones-hyland.py <workdir>` (inputs listed at the top of the script). It fits each piece of
footage (slow-mo, punch-in, blurred fill) to a section of the voiceover, ducks the clip's broadcast call under the
voice, then captions and adds the cards. Section times, source times and text are hard-coded for that video.

## Game clips (reference scripts, not a skill yet)
`game-clips/` holds the ffmpeg + Python scripts behind two finished reels:
- `big-miss.py`: punch-in, captions, half-speed replay with a freeze on the miss, comment CTA
- `kon-knueppel.py`: crowd clip, punch-in, timed captions with color emoji, arena audio only

Run: `python3 game-clips/<script>.py <clip.mov> <output-folder>`. The output folder needs `edit/` inside it;
the video lands in `<output-folder>/renders/`. They use the font in the caption skill, so nothing else is needed.
`big-miss.py` adds music only if `MUSIC=/path/to/licensed-track.m4a` is set.
Crop boxes, cut times and caption lines are still hard-coded for those two clips.

**Next:** once there are 2-3 more game clips, turn this pattern into `.claude/skills/game-clip-editor/`
in this repo. Inputs per clip: the video + what happens and roughly when + the caption lines (or the story,
and Claude drafts them). No voiceover needed.

## Briefs
`briefs/` holds video briefs that worked, to copy for the next video. Start with
`briefs/ball-comparison-rock-vs-evo.md`: files, concept, format, a beat table (visual + voiceover),
edit rules and a DON'T list. For an unscripted take with no separate voiceover (talking through items, a ranking),
use `briefs/wnba-cards-ranking.md`.

## Lessons learned (read before editing a new video)
**Footage**
- Front-camera clips are **often mirrored, not always**. Check text on the ball/shirt/card first; flip (`hflip`) only
  if it reads backwards (the WNBA cards clip was fine). Upside-down text is not mirroring; mirroring applies to the whole clip at once.
- A **3:4 photo in a 9:16 frame** crops anything wide (two balls side by side). Show the photo full-width with a
  blurred, darkened copy filling above and below, so push-ins keep both subjects in frame.
- Phone clips are often 4K / 60fps HEVC: plenty of room to punch in 1.2-1.4x on the action.

**Voiceover-driven edits**
- Transcribe the voiceover first; its word timings decide every cut.
- Long pauses: cut each to ~0.2s (keep ~0.5s before the payoff line). 42s became 26s with every word kept.
- Script length: ~55-65 words for 20-25s. A 110-word take runs ~40s.
- Cut only inside a real pause, found from the audio level: Whisper word times can be off by 0.1-0.4s.
- **Removing a phrase can blur the join** ("price suggests it is" was heard as "such as it is"). Leave a short
  breath at the cut and re-check that spot with Whisper before rendering.
- Slow a close-up slightly (0.8x on 60fps footage looks smooth) rather than repeating footage to fill a line.

**Unscripted talking-head takes** (`briefs/wnba-cards-ranking.md`)
- Most of a casual take is silence and fumbling: 88s with 127 words became 38s. Keep ~0.5s of each thing being
  shown (the reaction comes a beat after the name), and alternate a slight punch-in (1.0x / 1.08x) at every cut.
- A vague spoken payoff ("one… two… she's last") needs on-screen labels and an end card, or the hook doesn't pay off.
- Check that the footage matches each line: put other footage under the audio when the hand holds the wrong item.
- Names trip Whisper up. Re-run it on short chunks with the names as an `initial_prompt` to find out what was said.
- Count the items from the footage before writing a title ("5 cards" was 6).
- Prefer cutting a weak beat over speeding the whole video up: 1.3x makes speech rushed and hand movement frantic.

**Story reels: own footage + a news clip** (`briefs/bones-hyland-comeback.md`)
- Lead with the footage only you have; the viral highlight goes later as the payoff (everyone already posted it).
- Ask which person in your footage is the player before building around a wide shot.
- Footage with a face box (picture-in-picture) shows the wrong lip movements under an edited voiceover: crop above it
  onto a full-width panel over a blurred copy of the same footage.
- A fact the voiceover gets wrong or leaves out goes on screen as a text card ("FEB 2025: TRADED, THEN CUT"); cut the wrong phrase.
- A clip's broadcast call is great payoff audio: duck it (~15%) under the voice, then bring it up (~+8 dB) for the make.
- Don't crop out another creator's watermark; credit them, or use the league/team's own post.

**App reviews from a screen recording** (`briefs/hoopy-app-review.md`)
- Check every claim in the brief against what the app's own screen shows, before editing. "It tracked nothing" was
  wrong on screen, and the true version was funnier.
- Ask what happened in the recording: the best joke may not be in the brief.
- App buttons sit under the IG/TikTok caption: shift the picture up so the taps stay visible.
- Text-only pacing: ~2.5s per two-line card, one idea per card. ~65-70 words fits in ~21s.
- Free product: say so on screen, and give the date it was tested.

**Audio**
- If a background sound is the joke, turn the clip's sound down ~20 dB everywhere except under that line.
- Echo comes from the room; fixing it afterwards only goes so far. An ffmpeg chain (highpass, -3 to -4 dB at 300 Hz,
  `afftdn`, soft `agate`, compressor, `loudnorm`) cuts the tails between words by 8-10 dB. WPE dereverb did nothing on a
  single phone mic, and PyTorch models can't install here. Record somewhere soft, on camera, phone close.
- A voiceover re-recorded over the finished draft is already on the final timeline: fit the footage to its word times.

**Rendering**
- Many trims of a 60fps HEVC clip in one ffmpeg filter graph runs out of memory. Render each segment with `-ss`,
  then join them with the concat demuxer.
- Each segment rounds up to a whole frame, so after 20+ cuts the video drifts ~0.3s from the planned times. Time
  captions from the real segment lengths (ffprobe each one).
  Even a few parts drift enough (0.07s) to leak a caption or label onto the next shot's first frames.

**Captions and text**
- Captions go where nothing important is: check frames for every shot, not just one. When the subject moves
  into the caption band (ball lifted toward the lens), move captions for that time window (`avoid` in config).
- TikTok covers roughly the top 10% (tabs) and bottom 22% (username, description). Hook text goes high
  (~0.15-0.30 of the height), on screen for 2.5-3s. If the face fills that area, put it over the chest (~0.5).
- Keep a CTA on one line (`keep_together`); overlong captions shrink to fit.

**Captions over screenshots**
- A busy screenshot (dark cards, white text) needs a near-solid caption box (`box_opacity` ~240).
- Zoom a low-res screenshot (~900px wide) to ~2x at most; draw text and badges at full resolution.
- Put ✅/❌ badges INSIDE the game box. On a box's corner they sit on the row line and read as the box above.

**Content**
- Check numbers, prices, results and player/team facts before they go on screen; a wrong stat takes over the comments.
  "Last season" means the latest finished season, not the season printed on a card; check the player's current team too.
- Use the same comment question in the end card and the post description, so the comments don't split.
- Sports picks: say the real date the picks were made. An unplayed game in the screenshot is the proof.
- Write the voiceover around one pattern ("every miss = me doubting them"), not a list of every game.
- Honest > hype: no fake reactions, no effects that undercut what you're saying.

## Setup
`setup.sh` installs `faster-whisper` and pre-downloads the model. The cloud environment runs it
at the start of each session. On a restricted network, Hugging Face hosts must be allowed
(see the skill's SKILL.md).
