# VIDEO BRIEF: Grizzlies picks, 4-3 so far (IG Reels + TikTok)

> **Use this as a template** for any "my predictions so far" update built from one screenshot.
> Finished Nov 29, 2026, before the Lakers game: 17.3s, voiceover + captions, made with `picks-reels/`.

## FILES I'M SENDING
1. Screenshot: the Grizzlies schedule with my hand-drawn W/L picks (red marks). The only visual.
2. Voiceover (voice memo), recorded after seeing a draft of the video.

## CONCEPT
I picked every game two weeks ago; here's how it's going. Proof first (the screenshot is dated by what's
still unplayed), then the pattern in the misses, then a question about tonight's game to drive comments.

## FORMAT
- Vertical 1080x1920, ~18s. Voiceover drives the timing; word captions; music added in the app.
- Crop the phone status bar. Text never covers the game box being zoomed in on.

## STRUCTURE (final)
| Voiceover | Visual |
|---|---|
| "2 weeks ago, I predicted every Grizzlies game" | Full schedule, slow zoom; same words as a hook card |
| "4-3, got four straight" | Wide on November; ✅ pop in game order, then ❌ on the game that ended the streak |
| "I thought the Wizards… clearly they're not" | Zoom on WAS, ❌ on "not"; card "every miss = me doubting them 😭" |
| "Cleveland, typically regular season juggernaut" | Zoom on CLE, ❌ on "juggernaut" |
| "…couldn't have seen us losing Cam Boozer" | Slow pan over December |
| "I still have them losing to the Lakers, talk me out of it" | Zoom on tonight's game with a pulsing yellow outline, then full schedule; end card "4-3 so far / Lakers today: W or L? 👇" |

## DON'T
- No unverified claims (coach firings, who was injured): check them or cut them.
- Don't go team by team: 7 games in 20s turns into reading a list.

---

## How it actually went (notes for next time)
- **The screenshot dates the picks.** It showed Nov 16 as the next game, so "picks locked Nov 23" would have
  looked like predicting games already played. Say the real date; it's also the stronger claim.
- **Check every result and claim before it goes on screen.** Caught: LaMelo named as a Minnesota player
  (he's on Charlotte), a coach firing that couldn't be confirmed, and a game assumed upcoming that was already played.
- **Voiceover length:** the practice run was ~110 words (~40s). The used take was 78 words / 29s raw, cut to
  15.7s ("at one point" was cut last). Aim for 55-65 words for 20-25s.
- **Lead with the pattern, not the list:** "every miss = me doubting them" made the misses one story.
- **Cuts need real pauses.** "And overall, I" had no gap between "overall" and "I", so it stayed in. Whisper's word
  times were off by up to 0.4s; the cut points came from the audio level, then the cut audio was re-transcribed.
- **Whisper heard "talked me out of it"** where the audio is "talk… me out of it", and "I saw them losing" where
  the user said "I still have them losing". Both fixed in `captions-config.json`; always show the user the transcript.
- **Red marks read as "wrong".** The user's W picks were recolored green (L stays red) so ✅/❌ read clearly.
- **Low-res screenshot (920px wide):** zoom to ~2x at most; text is drawn at full resolution so it stays sharp.
- **Captions over a busy screenshot** need a near-solid box (`box_opacity` 240); 200 disappeared on dark cards.
- **Time-sensitive ending:** "Lakers today" goes stale at tip-off, so post before it.
