# video-tools
An agentic workflow on Claude Code that edits my short-form basketball videos for TikTok and Instagram: I send raw
footage and a short brief, and Claude cuts, captions and finishes the video.

## What it does
- **Transcribes speech** word by word with Whisper, run locally, and uses those word timings to place every cut and caption.
- **Cuts long takes** down to the lines worth keeping, shortens the pauses and adds a slight zoom at each cut.
- **Adds captions** 2–4 words at a time, timed to the speech and placed clear of the speaker's face and of TikTok's and Instagram's buttons.
- **Edits the footage:** zoom-ins, slow motion, freeze frames, hook text, fact cards and end cards. It can also animate
  a still screenshot with camera moves and ✅/❌ badges.
- **Mixes the audio:** reduces background noise, and lowers a game clip's commentary under the voiceover, then raises it for the key play.

## How it works
1. **Brief and files:** I write a short brief (template in `briefs/`) and send the raw clips, voiceover or screenshot.
2. **Plan:** Claude reads its instructions (`CLAUDE.md`), the closest past brief and the lessons learned
   (`PLAYBOOK.md`). It checks the facts and flags gaps before editing.
3. **Edit:** transcribe → choose cuts → render a draft → check frames for anything covered.
4. **Review:** I watch the draft in chat and ask for changes until it's right.
5. **Deliver:** Claude sends the final MP4 (plus a cover image for picks reels), and I post it myself.
6. **Learn:** Claude saves the brief and any new lessons to the repo, so the next video starts from them.

**Today:** the caption tool works on any talking-head clip. The editing scripts rebuild specific past videos
(their timings are hard-coded), so for each new video Claude adapts the closest one. Posting isn't automated.

## Example
<a href="https://www.tiktok.com/t/ZT5QxoA8r/"><img src="examples/bones-thumb.jpg" width="250" alt="Bones Hyland comeback reel"></a>

A 16-second story reel: my 2024 pro-am footage of Bones Hyland, then his game-winner two years later.
Cut, captioned and mixed with this workflow ([brief](briefs/bones-hyland-comeback.md)).
[Watch on TikTok](https://www.tiktok.com/t/ZT5QxoA8r/) · [Instagram](https://www.instagram.com/reel/Dgk96-JTtLu/)

## Setup
Needs [Claude Code](https://claude.com/claude-code), Python 3.10+ and ffmpeg.
1. Clone this repo and run `bash setup.sh`. It installs Whisper (`faster-whisper`) and downloads its model, about 1.5 GB.
2. Open Claude Code in the repo, attach a clip and say "caption this", or "new video" with a brief.
