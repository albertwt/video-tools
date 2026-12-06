# VIDEO BRIEF: Bones Hyland, from a pro-am to a game-winner (IG Reels + TikTok)

> **Use this as a template** for a "then vs now" story: my own footage of a player from before they made it,
> plus the news moment that pays it off. Finished Dec 6, 2026: 16s, word captions, text cards, no end card.
> Script: `story-reels/bones-hyland.py`.

## FILES I SENT
1. One phone clip (1080x1920, 30fps HEVC, 31s): my Aug 2024 pro-am footage (Nike, Victory Park) with my face in a
   picture-in-picture box, then me talking to camera. My voice runs over all of it.
2. The game-winner (576x1024, 10s, from TikTok, with the broadcast call and another creator's watermark).
3. A re-recorded voiceover: same script, recorded in TikTok over the draft (so already on the final timeline).

## CONCEPT
I filmed Bones Hyland at a pro-am when people called him a bust; two years later he hit a game-winner against
his old team. A comeback story for casual hoopers; my being there is the edge, so my footage leads.

## FORMAT
- Vertical 1080x1920, 16s. Word captions. No music; the broadcast call is the only other sound.

## STRUCTURE (final)
| Time | Visual | Voiceover | Text |
|---|---|---|---|
| 0-4.95 | Bones's free throw at the pro-am, slow-mo (~0.67x), punched in 1.25x, face box cropped out | "Two years ago, I went to this Nike Victory Park event. Bones Hyland was there." | Hook 0-2.9 "I FILMED BONES HYLAND WHEN THEY CALLED HIM A BUST", then "NIKE PRO-AM · VICTORY PARK" |
| 4.95-7.3 | Wide pro-am shot, packed crowd | "At that point, people saying he's a bust," | "FEB 2025: TRADED, THEN CUT 2 DAYS LATER" |
| 7.3-9.0 | Me | "and now we see two years later," | |
| 9.0-12.9 | Game-winner from :03.3 to the make at :00.6; the call ducked under my line, then full ("wicked angle") | "he's hitting game-winning shots on the Timberwolves." | "vs the Clippers, his OLD team" (top-left, clear of the rim) |
| 12.9-16 | Me, one shot | "You gotta keep fighting and keep believing in your dream." | |

## DON'T
- No "out of the league": he never was (Clippers until the Feb 6, 2025 trade, waived Feb 8, Wolves two-way Feb 26).
  "Bust" is fine because it's what people said; the card is the fact.
- Don't open on the NBA highlight: everyone posted it. My footage is what nobody else has.
- Don't describe the shot type: reports disagreed (baseline jumper / fadeaway / step-back).
- Don't crop out another creator's watermark; credit them in the description.

---

## How it actually went (notes for next time)
- **Order decided by the feed, not the story.** A cold open on the game-winner was considered; the user pointed out
  the highlight was everywhere, so the pro-am footage leads and the game-winner is the payoff. Right call.
- **Identify the player in your own footage.** I couldn't tell which pro-am player was Bones until the user said
  "the free-throw shooter". Ask before building the opening around a wide shot.
- **Footage with a picture-in-picture face:** the face box mouthed the old words under the edited audio. Crop above it
  (a full-width panel over a blurred, darkened copy of the same footage) instead of showing a lip-sync mismatch.
- **Captions over people:** the first caption band (0.58) sat on Bones's chest. On footage, put captions where nobody is.
- **Two facts were wrong or vague in the voiceover.** "Out of the league" was cut (a real pause made it clean); the
  setting ("pro-am teams" sounded odd) and the "he got cut" fact went on screen as text instead of being re-recorded.
- **Echo:** the first take was recorded in a bare room. An ffmpeg chain (low-mid cut, light noise reduction, soft gate,
  compression) cut the echo tails between words by 8-10 dB; WPE dereverb (`nara_wpe`) did nothing measurable on one
  phone mic; PyTorch-based models couldn't install (download.pytorch.org blocked). The user re-recorded over the draft.
  Next time: record somewhere soft (closet, couch, blanket behind the camera), on camera, phone close.
- **A voiceover recorded over the draft is already on the final timeline.** Fit each piece of footage to the new
  word times (speed it ±20%); the old talking-head shots still look synced because the words are the same.
- **The game-winner clip from TikTok** had the broadcast call (not music: Whisper transcribed it). Duck it to ~15% under
  the voice and bring it up ~+8 dB for the make; without the boost the payoff was 10 dB quieter than the voice.
- **A label or caption leaked a frame onto the next shot** because each part rounds to whole frames (the cut came 0.07s
  early). Time overlays and caption changes from the real part durations (ffprobe), not the planned ones.
- **Joining two pieces of the old take for one line** ("you" … 2.5s pause … "gotta keep fighting") made a visible jump
  cut; once the new voice said it in one go, one continuous shot replaced both.
