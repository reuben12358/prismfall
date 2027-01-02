# Who you've become by Chapter 12 (Claude, 2026-12-23)

**Built the same day** ("fix these first then and then lets start to think about endings"). What changed is at the end, under "Fixed".

Reuben, 2026-12-23: "you tell me what are the possible routes the player character is supposed to psychologically go down based on the
decisions made by them in acts 1-2-3 until the point of no return / and then we can start building the endings based on that" / "review
all the decisions being made in acts 1-2-3 to ensure that we are on the correct path".

Read for it: every decision in `story_reboot_ch1` to `ch12`, Vex's five offers, the tallies (Core 052), and every later line that looks
back at them. The endings in `ENDINGS_WRITTEN.md` are **on hold**: the endings get rebuilt from this.

## Everybody starts in the same place
A rookie who thinks the grown-ups have it handled. Orin is kind in Chapter 1 and hands out lamps in Chapter 4. Then it turns out he's
the one who put the lights out. So the question under Acts I to III is: **once nobody's in charge that you can trust, what do you trust instead?**

| | What you tell yourself | How you get there | What it keeps teaching you | What you're scared of | Gone too far | Your mirror |
|---|---|---|---|---|---|---|
| **1** | "I'll look after them." | hold the square, cover for Reid, hold the gates, save Frostwick | people thank you, and the big thing gets away | somebody getting hurt because you weren't there | you can't let anybody else carry anything | Reid |
| **2** | "Somebody has to do the sums." | the vault, turn Reid in, the Rootdeep, stop Solis | you're right every time, and somebody's always left standing alone behind you | being the fool who was nice while it all burned | you're Orin | Orin |
| **3** | "It isn't up to us." | the dockers, the strike, let Reid choose, Astrid | the people who live there know better than the people with stamps | turning into the one with the stamp | you won't decide, and somebody pays for that | Astrid |
| **Ruin** | "What's one more?" | Vex's five offers | nothing happens when you do it | being seen | there's nothing you wouldn't take | Vex |

Ruin isn't a fourth kind of person. It can happen to any of the three, and each has its own excuse: "after all I've done for them", "I'd
use it better than they would", "nobody tells me what to do".

## The decisions, one at a time (as they were that morning)
| Decision | Really asking | Verdict |
|---|---|---|
| Ch1 the Tide Stone survey | do you trust the people in charge? | **Good.** Fair both ways, Tessa brings it up |
| Ch2 the cages or the ledger | what's in front of you, or the proof? | **Broken.** You're playing Tessa, so it says nothing about you. And if she takes the ledger, the caged Pokémon are left there and nobody ever mentions them |
| Ch4 the square or the vault | people, or the thing? | **Good scene,** but nobody mentions it after Chapter 4 |
| Ch6 Mirefen | whose side are you on? | **Has a right answer.** The third road saves the Plate and pleases everyone |
| Ch8 Reid on the bridge | your friend, or the truth? | **The best one we have.** But covering for him also saves Frostwick and the Plate in Chapter 10, so the game quietly says it was right |
| Ch9 the siege | people, or the thing, again | **Nobody ever mentions it.** It only moves the Plate count |
| Ch10 the border | whose side, again | Counts in the background (the Ch18 ceasefire). **No one ever brings it up** |
| Ch10 Frostwick or Solis | people, or the thing, a third time | **Good,** but it's remembered once, in Chapter 19 |
| Ch12 the throne | | **Asks you nothing** unless you're on Ruin. It's pull Harlan clear, or a game over |
| Vex's five offers | what's one more? | **The best-built thing in the three Acts.** Small, tempting, and you meet the person it hurt |

## What was wrong overall
1. **The Plate count punishes kindness.** Eight Plates lost by the end of Act IV is a game over (Core 052, Ch16). Dockers, square, strike, honest
   about Reid, gates, Frostwick is eight. Handing Orin's people everything they ask for and always picking the Plate is seven, and you live.
   Of every combination, 72% of those that choose people all three times end in that game over, and 17% of those that never do
   (`tools/audit/plate_ledger.py`; combinations, not real players).
2. **The same question three times, the others barely.** "People or the thing" is Ch4, Ch9 and Ch10. Scored by belief, 1 wins 28% of histories, 2
   wins 52% and 3 wins 6% (14% dead level). The third route hardly exists yet.
3. **Not one of them is about a Pokémon.** The cages come closest, and that's Tessa's.
4. **Chapters 3, 5, 7 and 11 have no story decision,** only Vex's offers in three of them.
5. **"I'll do it myself" is always death:** the shaft (Ch4), the truss (Ch8), the ice (Ch10). Kept on purpose or not, the game has an opinion about going alone.
   Worth using.

## What I'd change (Claude the rules, Gemini the scenes)
- **Ch2:** give it to you, and make it about them. Open the cages now and lose the proof, or take the proof and leave them there tonight.
- **Ch6:** the third road costs something. **Ch8:** Reid's help covers Frostwick or the vault, not both. **Ch9:** picking the vault costs somebody something real.
- **Ch10:** after the fight, Kyogre's lying there. What do you do with it?
- **Ch12:** the throne asks everybody. Harlan's down, the Plate's loose and Zygarde's in pieces. You can only reach one. That's the moment you find out which of the three you are.
- **Every decision** gets brought up at least twice later, once by somebody who thinks you were wrong.
- **The Plate count** stops being a straight punishment for helping people.

## Fixed (2026-12-23)
`mapgen/layouts/story_zzz_who_you_become.py`, Core 085 and 052. Test: `run_who_you_become.rb` plays every answer of every scene on the built maps. Seen in
the real engine with `RB_WYB=1|2|3`.

| Was wrong | Now |
|---|---|
| Kindness ended the game | When Orin tries the Crucible early (Ch16), whoever you stood with turns out: Nadir's dockers, Verdance's market, Frostwick. The game over is only for the player **nobody comes for** who has also lost seven Plates. It was 42% of all combinations and most of them were kind players; it's 2.6%, and none who chose people twice |
| The throne asked nothing | Harlan, the Mind Plate or Zygarde. You can only reach one. All three live; what it costs them is with them until Chapter 19 |
| People or the Plate, three times | Verdance has a third answer: "It's your town, Juno. Send me where you need me." |
| Mirefen's right answer | Those barges came for Lumen's lamps. Reid says so in Chapter 8, and Rook in Chapter 15 |
| The vault cost nothing | Perrin's oven was under that arch |
| No decision about a Pokémon | The moths in the cages (Ch2, yours now), Kyogre after the fight (Ch10), Zygarde (Ch12) |
| Nobody brings it up | Everybody does: Hollis, Perrin, Reid, Rook, a skipper, Anja, Bastian, Mila's gran, Tamsin, Ilsa. Five of those are Gym Leaders who used to vanish after their own chapter |
| The third belief hardly existed (28 / 52 / 6, 14% dead level) | 35 / 36 / 29 over every history, and a tie always goes to what you did at the throne |

Left alone: covering for Reid still saves Frostwick in Chapter 10. It already costs you Tessa, in the same chapter. Chapters 3, 5, 7 and 11 still have no
decision of their own.

## Changed again (2026-12-27, v8 and `PF-54`)
- **Covering for Reid isn't free any more.** He still rides into the ice vault, but Frostwick's sled-pack has an hour in them and not the night, so you're asked what
  everybody is asked: the town or the Plate. Before, he saved both and nobody asked you. His coming back is a deed of its own (`:rb_ch10_reid_back`), whatever you
  then choose. A save that already holds `:reid_returns` keeps the town and the Plate.
- **The throne weighs 2, like everything else** (it was 3), and a tie goes to who you were when you walked in. On its own it could make you any of the three in 27% of
  stories. Now it's 5%, and it still turns a third of them.
- **Who you became picks the ending.** There's no menu at the end of Chapter 20 (Core 099): land is the Open Sky, people the Seven Hearths, sums the Quiet Vigil.
- People 38%, sums 36%, land 26% of the 51,030 histories a save can hold (`tools/audit/endings_reach.py`). For somebody who has a character, and not a coin: `--player`.
- **Every land answer is something you do** (PF-65, the evening of 2026-12-27). They used to be ways of saying "you choose". Now you go up with Tamsin, go where Juno
  sends you, hold Mila's deck, put the lamps out and clear the ice. What they're worth hasn't changed.

**Chapter 11 has one of its own since the evening of 2026-12-23** (`:ch11_broadcast`). Before Mila goes up to the relay she asks whether to say it was Reid who
pulled the deep-rail codes. *Say all of it* is sums, *leave Reid out of it* is people, *your broadcast, your call; I'll hold the deck* is land. Mina rings in the same night, Rook brings it up in Chapter 15 and Reid in Chapter
17. (That night the three were at 35, 36 and 29% of 43,740 histories. The numbers now are above, and in `design/V8_SPEC.md`.)

## The fire (2026-12-31, `PF-79`; Gemini's REVIEW 93)
Until now nothing in the game ever told you which of the three you were, and by the ending it was settled. So the night before Crownhaven, round the skald's fire on the Rimed
Sands, a friend tells you, from three things you really did, and a friend who doesn't agree answers them. Then it's yours: *that's who I've been*, or *no*, and which of the other two
you mean to be from tomorrow. It's the twelfth question (`:ch18_fire`) and it weighs 2, like the rest.

- **Who tells you.** Roman, if he turned Orin down (you gave Reid up on the bridge, and beat Roman in Cogsworth; he's read Tessa's notes), and Mila won't have it. Mila, if Reid is with you
  (you covered for him or let him cross), and it's Reid across the fire. And Mila with neither of them, if you gave Reid up and then lost to Roman: he's in Orin's chair. Tessa puts a word in
  if she's still with you, and in that third camp hers is the only other voice; if she's gone too, it's Mila and you.
- **What they say you did** (`Beliefs::DEED_LINES`, Core 085): an early one, one from the middle and the latest, out of those that made you who you are. One line for each of the 31 answers, and
  another for seven of them when the teller was there (`IN_IT`: Mila says "my gran", Roman says "against me"). There are always at least four to choose from.
- **Owning it changes nothing**, on any history. The friend who doesn't agree says what it's going to cost.
- **Pushing back** makes you what you said if you were level with it or a point behind (31.8% of histories). If you were two or more away it doesn't: you've said it, and you haven't done it. The friend can tell
  which it was (`Beliefs.turned?`): "you were halfway there already", or "eighteen badges don't flip on one sentence". So it isn't a menu for the ending, and it isn't a trick either.
- **What it costs** (REVIEW 94, after the third outside review called a points-only flip "a menu in a trench coat"). You do something about it there and then: a League ribbon into
  the ash (land), Harlan's watch clipboard picked up (sums), your seat on the dawn flight given to the sleds (people). Whoever told you says what they think of that, walks out of the
  firelight, and isn't there for the rest of the night; if that was Mila, it's Reid who sets the bowls out. The one who stays calls after them, and doesn't agree. In the morning somebody asks
  if you still mean it, and if you gave the seat away Sigrun has flown the sleds first and you fly last. Chapter 19 picks each of the three up (`:rb_ch18_fire_defied` with `:ch18_fire`).
- **The switch.** `Beliefs::FIRE_TURNS` in Core 085, one word. `true` (today): as above. `false`: recognition only. You're still asked, the friend still walks out, the acts still happen,
  and nothing said there is weighed: nobody turns, the road doesn't bend, and `endings_reach.py` reads the same line.
- **A save that was never asked is who it always was.** `lead` without an answer at the fire is the rule of 2026-12-27, checked against a copy of it on all 52,488 histories and 4,000 half-finished
  ones. A save already in Chapter 19 isn't asked.
- After it: people 37.8%, sums 35.8%, land 26.4% (before it 38.0, 35.9 and 26.1).

What was changed in the deeds so that each is true whenever it's said:

| Answer | It was written | Why it isn't always so | Now |
|---|---|---|---|
| `:them` (Ch2) | "...to pull those moth cages open" | if Tessa sprang the ambush, the cages were open already | went back up "for twelve moths in cages" |
| `:proof` (Ch2) | "left twelve moths caged till dawn so Tessa could map four more woods" | the same: open, and they wouldn't come out | followed the cart, and left them "sat in their cages till morning" |
| `:strike` (Ch6) | "sent Zenith's barges back dry" | they came for salts; everybody else says empty | "empty" |
| `:convoy` (Ch6) | "signed Mirefen's quay over so Zenith's convoy could keep Lumen lit" | you signed nothing, and it lit one street (Reid, Ch8; Rook, Ch15) | backed the convoy. "One barge got through, and it lit one street" |
| `:turn_in` (Ch8) | "on the Ironway Bridge" | it's the Ore-Bridge in the other two, and in the game | "the Ore-Bridge" |
| `:cover` (Ch8) | "lied to Kaito's face" | Kaito isn't there. It's Tessa: "Don't lie to my face, \PN" | "lied to Tessa's face" |
| `:gates` (Ch9) | "let Hollis walk off with the Plate" | Juno fought him for it and lost | "and Hollis walked off with the Plate" |
| `:vault` (Ch9) | "while the market stalls burned" | the stalls stood. The east gate came down, and Perrin's oven was under it | "while the east gate came down on a baker's oven" |
| `:hollis` (Ch10) | "and shut the northern pass" | he shut the road (Anja, Ch13) | "and he shut the road" |
| `:save_frostwick` (Ch10) | "rode the sled-track back to Frostwick" | Mila goes down; the scene never shows you there | "picked Frostwick over the Icicle Plate, and Solis crated it up and left" |
| `:stop_solis` (Ch10) | "while Frostwick's roof fell" | one roof did, the waystation's, and everybody got out | "while a roof came down in Frostwick" |
| `:ch11_broadcast`, all three | "On Skyreach's roof" | she asks you down in the Mast Ward | "At Skyreach" |

## The Gates' standing order (2027-01-02, `PF-78` as rewritten in REVIEW 94): asked, and not weighed
In Chapter 14 Corvin finds Crownhaven's order to blast the Gates in his crates, and you say what's done with it: warn the square, wire it to Mila, or seal it (`:ch14_gate_order`, Core 053). Mrs. Mara, the
sexton, the stair under the Barrow and Celestine all answer for it, and it's a fork on the roads page. It doesn't lean on a belief. The numbers would bear it (`V8_SPEC.md`, section 3). The
meaning wouldn't: Gemini's reading is warn = people, broadcast = land, seal = sums, and putting a hard truth on every radio has already been weighed once, in Chapter 11, as **sums**. And warning a town so that it
can decide for itself is as much *it isn't up to us* as it is *I'll look after them*. A question two beliefs can both claim tells you nothing about which you are.
