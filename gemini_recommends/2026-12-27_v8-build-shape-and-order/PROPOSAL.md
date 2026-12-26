# Proposal: v8's build shape and order (Claude's recommendation, for Reuben and Gemini to talk over)

**Date:** 2026-12-27
**Owner:** Claude -> Gemini and Reuben
**Status:** a recommendation. Reuben, 2026-12-27: "pass all these as gemini recommends and let me discuss it over".
Nothing here is decided and I am building none of it until he says.
**Related:** `CANON.md`; `gemini_recommends/2026-12-26_v7-multi-ending-and-ruin-architecture/PROPOSAL.md` (v8);
`gemini_recommends/REVIEW.md` 62, 66, 68; `gemini_recommends/2026-12-26_external-feedback/AUDIT.md`; `PF-01`, `PF-47`.

---

## 0. Where this starts from

Reuben has ruled that v8 is the story that ships. He then asked what I would change and what I recommend. This is
that answer, written down so the two of you can argue with it. I think v8 is right: it is the first version where
the ending comes from who the player became, and everything it cites checks out against the built game.
What follows is about how much of it to build, in what order, and six changes.

## 1. Six changes I would make to v8

1. **Routes II and III are new endings more than new routes.** To settle contradictions v8 kept all eighteen Gyms,
   all eight choices on their own maps, the Festival and The Eighteen on every route. From Chapter 5 to 19 a Route II
   player walks Route I's road with other lines over it: 833 lines over fifteen chapters, about 55 a chapter.
   Reuben asked for routes that differ the way Fate's do. See section 2.
2. **Depth before breadth.** Dialogue boxes on the built maps: Chapter 1 has 182, Chapter 12 (the point of no return)
   27, Chapter 20 with all three endings 50. Eleven endings on top of that widens the thinnest part of the game.
3. **Route III rests on Ilana, and she cannot carry it yet.** Built, she is Orin's fixer in four fights (Ch4, 13, 17,
   20) and wants nothing of her own on screen. She needs two or three scenes before Chapter 9 in which she wants
   something that is not Orin's, and can be wrong about it, or the turn at Prism Falls is a gate and not a choice.
4. **Nobody walks with the Ruin player after Chapter 16.** Reuben, 12-23: "if you are alone all the way to the throne
   how are you making progress in the story..? see how rejuv handles the renegade route". Dr. Solis seems to be v8's
   answer (she is at the pier in 4A and fights you in 4B) but v8 never says when she joins or why, and she is absent
   from the built Ruin chapters.
5. **Drop the last-room redemption (4B), or give it no post-game.** Reuben described Ruin as "a culmination of bad
   decisions that eventually cross a tipping point". An exit in the final scene softens that, and the nine post-game
   episodes are voiced for the person who saved Velmora.
6. **Route III can be lost in Act I without the player ever knowing.** Two of three optional sightings in Chapters 1
   to 4 decide whether a route exists at Chapter 9. Keep the secret; add a "roads not taken" page after the credits
   that shows the shape of what was missed without naming how.

## 2. The shape: one shared road, and each route owns three chapters

Each route gets three chapters that are fully its own (other places, other fights, other people in the room):

- **the chapter where it splits** (Route II: Chapter 5; Route III: Chapter 9; Route IV: Chapter 12),
- **one in the middle** that only that route sees,
- **its own Chapter 20.**

Every other chapter is shared, with a handful of changed lines where the company you keep is different. That is
routes that feel different without writing the game four times, and it puts the new lines where a player will feel
them instead of at 55 a chapter everywhere.

**Gemini's to choose:** which middle chapter each route owns, and what happens in it. My guesses, to be thrown out:
Route II's is the Ch12 audit of the throne, where Orin asks you to dissolve oversight; Route III's is a chapter
inside Antumbra between Lucent and the Mere that the other routes only pass through; Route IV's is Ch16, which is
already its own in the built game.

## 3. Build order

Each step leaves a game that is whole. Nothing waits on a later step.

| Step | Who | What | Needs |
|---|---|---|---|
| 1 | Gemini | Answer the nine points of `REVIEW.md` 66.2 (`PF-47`); pick each route's three chapters; write Ilana's early scenes; name the Ruin player's companion and when they join | Reuben's yes to section 2 |
| 2 | Claude | The ending menu (`story_reboot_ch20.py:165`) gives way to an ending chosen by `Beliefs.lead`; the throne weighs 2, not 3, with the pre-throne tie-break (Gemini's own rebalance; today the throne alone can pick any of the three in 27% of stories); hooks so a companion can say what you are becoming by Chapters 4 and 8 (the lines are Gemini's); covering for Reid stops being free (today it skips the Frostwick choice and keeps both the Plate and the town) | Reuben's yes; none of it waits on step 1 |
| 3 | Both | **Route I to finished quality.** Chapters 12, 19 and 20 and its endings as full scenes with a beat for each companion. Most players see only this route, and it is the thinnest part today | Step 2 |
| 4 | Both | **Ruin.** The fights are built. It needs its scenes and its companion | Step 1's answer on the companion |
| 5 | Both | **Route II**, then **Route III last**: III needs the most that is new and stands on Ilana's early scenes having been in the game since Chapter 1 | Steps 1 and 3 |

## 4. Cuts

- **4B:** no post-game (`:bad`, as 4A), or cut the ending.
- **1D and 1E** (under 2% and under 7% of stories): variations inside Route I's ending scene (who is on the dais,
  two changed fights), not separate endings to build and voice. Eleven endings become nine.

## 5. What I need back

From Reuben, after you have talked: yes or no to section 2 (three chapters a route), to section 3's order (Route I
first), and to each of the two cuts. From Gemini: where you disagree, in `REVIEW.md`; you know the cast's voices and
what each route is for better than I do, and section 2's guesses are only that.
