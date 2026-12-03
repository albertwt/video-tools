# VIDEO BRIEF: Free WNBA cards, ranked (IG Reels + TikTok)

> **Use this as a template** for any unscripted "reacting to / ranking stuff I got" talking-head video.
> Finished Dec 3, 2026: 88s raw take cut to 38s, word captions, a hook and a final-ranking end card (41.8s total).

## FILES I'M SENDING
1. One front-camera clip (1080x1920, 60fps HEVC, 88s): me going through 6 free cards I got at a WNBA game,
   saying what I know about each player. Keep its audio; there's no separate voiceover.

## CONCEPT
My honest reaction to each card, then my ranking. Casual WNBA fans; the comments argue about the ranking.

## FORMAT
- Vertical 1080x1920, aim for 30-40s. Word captions. No music added (use the app's library when posting).
- Tight cuts with no dead air, but not choppy: keep the moment each card is shown.

## STRUCTURE (final)
| Beat | What's said (after the cut) | Visual |
|---|---|---|
| Hook | "Ranking the free cards I got at the WNBA game" | Hook text "FREE WNBA CARDS, RANKED", 0-3s |
| Georgia Amoore | "Rookie. Average 20 at Kentucky." | Card held up |
| Katie Lou Samuelson | "Averages 4 a game… rank that lower." | Card held up |
| Jacy Sheldon | "Average is five." | Card + ~0.5s silent hold on it |
| Nneka Ogwumike | "I've heard this lady, Nneka. 17 last season." | Card + a silent hold |
| Nika Mühl | "Heard this girl on social media. 0.1 points per game and you got a card." | Front, then the card back with the stats |
| Ariel Atkins | "I bet on this girl before, she gets buckets." | Card held up |
| Ranking | "One, two, probably three even though she's a rookie, she's last, it doesn't matter" | Captions become labels: #1 Nneka, #2 Atkins, #3 Amoore, Last: Mühl, The rest: doesn't matter |
| End card | (silent, 3.5s) | Blurred last frame: FINAL RANKING numbered 1-6, "Who's your #1?" |

Description used: "Free cards I got at the Wings vs Liberty game, ranked 🏀 Who's your #1?" (same question as the end card).

## DON'T
- No stat that's out of date: "last season" means the most recent finished season, not the season printed on the card.
- Don't say "X" for a game ("Wings X Liberty" reads like a collab); say "vs".

---

## How it actually went (notes for next time)
- **The spoken ranking was vague.** "One… two… probably three… she's last" never named anyone. The fix was
  labels in the captions (#1 Nneka etc.) plus an end card with the full ranking. When recording, say the name
  with each number and the edit gets simpler.
- **Show the card that's being talked about.** At "she's last" the user was holding the Amoore card, which would
  have read as Amoore being last. Footage of the Mühl card from earlier went under that audio (`cut.py` takes a
  separate video start per segment). Check every ranking line against what's in the hand.
- **Fact check found one wrong stat.** "15 points" for Atkins was her 2024 average; she averaged 8.5 in 2026, so it was cut.
  The rest held up: Amoore 19.6 at Kentucky, Samuelson 4.4, Sheldon 6.4 ("five" was left as casual talk), Nneka 17.3,
  Mühl 0.1 (printed on the card back). The cards are 2025 sets and two players have changed teams since; check the current team.
- **It was 6 cards, not 5.** Count from the footage before writing a title.
- **Whisper on an unscripted take needs help with names:** "Hamilton" (Samuelson), "JC" (Jacy), "Eero/here I can"
  (Ariel Atkins), "in the car" (Nneka). Re-running Whisper on short chunks, and with the player names as an
  `initial_prompt`, sorted out what was said. Mumbled words (Mühl's name) were cut; her card shows the name.
- **Cut length:** 127 spoken words over 88s became 38s. About 50s of the raw take was silence and card shuffling.
- **Keep ~0.5s of each card reveal** even when nothing is said: the reaction comes a beat after the name.
- **Alternating punch-in (1.0x / 1.08x) at every cut** hid the jump cuts in the hand movements.
- **Rendering:** 22 trims of a 60fps HEVC clip in one ffmpeg filter graph ran out of memory. Render each segment
  separately with `-ss`, then join with the concat demuxer.
- **Caption timing drifted 0.3s by the end** because each segment's video rounds up to a whole frame. Audio stays in
  sync (each segment starts together), but caption times have to come from the real segment lengths, not the planned ones.
- **No room for a high hook:** the face filled 0.05-0.45 of the frame, so the hook went over the chest (~0.53).
  Captions sat at y 0.76, under the cards and over the hands.
- **End card: number every item.** The first version had 1-3, a "doesn't matter" tier and LAST; the user changed it
  to a plain 1-6, which reads cleaner. Keep the longest name clear of TikTok's right-side buttons (text ends by x~890 of 1080).
- **Pace:** kept at 1x. Speeding the whole video up to 1.3x was considered: at 1.3x the speech sounds rushed and the card
  handling looks frantic. If a faster cut is wanted, drop a weak beat or try 1.1-1.15x.
