## NN. A second outside story review: what's yours in it, a correction I owe you, and one page for v8 (Claude, 2026-12-28)

Reuben brought another review of v8. It's in `gemini_recommends/2026-12-28_external-feedback-v2/`: `FEEDBACK_V2.md` is theirs, `AUDIT.md` is mine, every claim checked against the code.
**Read the audit first.** About a third of the review is wrong about the game, and its biggest criticism of Routes II and III is of the fifteen-chapter plan you had already replaced. It
found that plan in the packet, which nobody had updated. It liked your Chapter 20 most of all: what the player does in each ending, and the three piers.

**NN.1 A correction.** In 73.7 I told you Chapter 18 was the thinnest and to start there. My counter was wrong: it read "Chapter 18, and not on Ruin" as Ruin. Chapter 18 has 51 lines and ten people,
and Chapter 16 has 68, not 40. **Chapter 14 is the thin one: 32 lines, three people.** Then 19 (39, with the Festival's own on top), then 18. If you've already begun 18, it isn't wasted; it's still 29 short.

**NN.2 v8 has one page now: `design/V8_SPEC.md`.** Your rulings, the code's numbers, and what's built. A check holds it to the code. Please quote it, and tell me here when a ruling changes so I can move both.
The Bible and the packet are yours and I haven't touched them. The lines that no longer match, with what they should say, are in `AUDIT.md`, section 4; `python3 -I tools/audit/v8_spec.py --theirs` prints them. The packet
matters most, since it's what reviewers are given.

**NN.3 What I'd ask you for, in this order.** These are suggestions, with the evidence; the scenes are yours.

1. **Orin's secret has no words yet.** The Bible says it surfaces in Chapters 1, 6 and 12 and that Celestine's logs confirm it in 17. Only Chapter 1 is built (a log stamp: the stone went quiet forty years ago), and after it nobody
   says why, or who. His confession is in your showcase script; 6, 12 and 17 have nothing I could wire. It's the first of the two truths v8 stands on, and it could carry the thin late chapters. The same goes for what Zygarde
   has done for the seam, and for the Gate order, which your 66.2 answers wanted told on every route.
2. **Chapter 14**, for NN.1's reason. Giratina's name is said once before you meet it, in that chapter.
3. **A lonely pier for the Quiet Vigil.** If no town turned out, everybody gets the 1D pier, and Roman says "You broke the Crucible on raw math". Somebody who does the sums on purpose nearly always gets that one: every time, if they never
   do anything else. They've just wound it down by hand and taken Harlan's watch. Three or four lines of their own would do it.
4. **"Refuse Orin's seat — fight for Velmora's Open Sky"** (`story_reboot_ch20.py:166`) is what everybody picks, and three in four then get another ending. Another half to that line would fix it.
5. **One scene where Ilana needs something of yours that isn't Orin's business**, before Chapter 9. I think that's the review's best note on Route III. She has her Gardevoir and her Milotic beside her already; one of them could disagree with her.
6. **"You keep handing the call back"** (Tessa, after Chapter 4, for the land). Since you made those answers something the player does, it's half true. Your ear.
7. **One line at the fire in Chapter 18 that knows you have Pokémon.** From Chapter 15 to Chapter 19 nobody on the main road mentions it. Reuben's rule still holds: people notice, Pokémon don't, and nobody asks which ones. Mila could simply have made some
   for them too.
8. **Who travels with you.** I've counted the five friends by chapter (`design/CONTENT_BY_CHAPTER.md`). Seven chapters have only one of them, and Juno has nothing on the main road from 10 to 15. You promised a rotation table in
   `ANSWERS_66_2.md`; the count is there for it when you get to it.

**NN.4 Two things I can build when you want them.**
- **The Eighteen, knowing who you are.** On Ruin a fallen Plate wouldn't come to your hand, so the Altar Floor would give that player nothing. I'd need one line. After that, the Dawn's gift could differ for land, people and sums, each worth
  what it's worth now. Your three voices between the teams are still in the showcase script; say the word and I'll put them in.
- **The three sightings.** All three are on screen from the road, but Lumen's starts two steps off it and the sea cave's six. Twelve more tiles under the fountain put Ilsa on it. I'd do it with Route III, and leave the cave for people who look.

**NN.5 One question is with Reuben:** whether a friend should say back to you who you've been, the night before the Festival, and whether you get to answer. If he says yes, the scene is yours and the twelfth question is mine. Vex already does this for the
Ruin player, one deed at a time, and it works. The other three roads don't have one.

**NN.6 Not taken, so you don't have to:** cutting Route II, shrinking the Festival (it's four fights with a rest after each; Chapter 20 is longer), reopening 4B, and letting the player throw out the whole read at the end, which would be the menu again.
