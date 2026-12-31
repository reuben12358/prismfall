# Every ending, and how to reach it (Claude, 2026-12-22)

**This is what's built today, and how to reach it.** What v8 is, and which of it is built, is one page: `design/V8_SPEC.md`. `tools/audit/v8_spec.py --check` holds both to the code.

The new story (S195). Checked against the built maps, not the scripts. Choice keys are in `Core 053`; early endings in
`Core 057` (`WORLD_GAME_OVERS`), all kept in the Ledger.

## The four endings (Chapter 20)

| Ending | How |
|---|---|
| **The Open Sky** | Refuse Orin's seat, beat him, beat the Eighteen, and be somebody who left things to the people and the Pokémon who live there (`:land` leads, 26%) |
| **The Quiet Vigil** | The same, and be somebody who did the sums (`:sums` leads, 36%) |
| **The Seven Hearths** | The same, and be somebody who looked after people (`:people` leads, 38%) |
| **The Hollow Jewel** | Ruin. Pass the tipping point (below), take the Plate in Ch12, and win everything after it. No post-game |

The first three open the post-game. Nobody picks one: `Prismfall::EarnedEnding` (Core 099) reads who you became (Core 085, `WHO_YOU_BECOME.md`).
The last word on that is in Chapter 18, by the fire on the Rimed Sands: a friend says who you've been, and you own it or push back. Owning it changes nothing. Pushing back only
makes you somebody else if you were level with that, or a point away (32% of histories).
Three things change what you see inside whichever it is, and none of them changes which it is. If **nobody turned out for you** in Chapter 16 and you got through anyway
(2.9%), the case on Tessa's porch stays shut, Harlan and Orin say less, and only Roman and Tessa are on the pier. That's nearly always the Quiet Vigil (1,300 of the 1,458 histories, before the fire), and somebody who does the sums every single time always gets it: signing for the convoy, guarding the
vault and stopping Dr. Solis leave no town that owes them anything. If **all three towns** turned out, you told the truth on Reid's bridge, and Astrid respects you
(5.1%), you can send your friend up to clear the stands and take Dr. Solis and Ilana alone. And if you stood with the outer towns **three times out of four** (the
dockworkers' survey, Maren's strike, Astrid, Frostwick) the Plates part seven ways as they leave in the Open Sky. That used to be the hidden gate of the Seven Hearths. (Shares count every answer as equally likely. Players don't: see the end of this page.)

### The tipping point (`Core 079`)

Never shown to the player. **8 or more** by the Veiled Throne, and Vex makes his offer there. Under 8, the choice isn't on screen.

| What | Weight |
|---|---|
| Each of Vex's five offers taken: Lumen (Ch5), Mirefen (Ch6), Cindervault (Ch7), Verdance (Ch9), Skyreach (Ch11) | 2 |
| Let Reid cross over to the Mandate (Ch8) | 2 |
| Covered for Reid (Ch8) | 1 |
| Rushed the vault and left the square (Ch4) | 1 |
| Backed Hollis at the border (Ch10) | 1 |

So: four offers, or three and Reid, or two and every bad call the story had. No route there without Vex. Pulling Harlan clear
is always possible, whatever you've done.

## Early endings by choice

| Ending | Where | How |
|---|---|---|
| The Quiet Ledger | Ch2, playing Tessa | hand over the badge clip |
| Unshielded Voltage | Ch4, Lumen | dive down the service shaft alone |
| The Fixer's Offer | Ch7, playing Reid | take Ilana's hand on the spot |
| Broken Span | Ch8, the ore bridge | vault the truss |
| Under the Shelf | Ch10, the ice vault | cut Solis's drill cables |
| The Early Compact | Ch12, the Veiled Throne | kneel to Orin |
| Premature Crucible Ignition | end of Ch16 | 7 or more Plates lost **and** no town turned out for you (`Tallies.ignition?`). Four always go. Two more go unless you took the filter towers (Ch6) and the Plate off the Throne (Ch12). The rest go one a choice: Tide Stone turned in (Ch1), let Reid cross (Ch8), held the gates instead of the vault (Ch9), saved Frostwick (Ch10). Nadir comes for the strike or the towers, Verdance for the gates or Juno, Frostwick if you saved it, and one of them is enough. Not on Ruin |
| Warfront Collapse | Ch18, the dunes | push through without Astrid's ceasefire. The ceasefire needs you not to have backed Hollis (Ch10), and the Bone-Carters' White Banner quest done |
| The Gilded Seat | Ch20 | accept Orin's seat |

## Early endings by losing

*Stand again* is offered on Casual and Standard. On Hard the run goes back to the save.

| Ending | Lost to |
|---|---|
| The Tide Takes Its Due | Kyogre, Ch10 |
| The Sands Rise | Groudon, Ch13 |
| The Depths Open | Giratina, Ch14 |
| The Lamps Stay Lit | Zekrom, Ch15 |
| The Water Closes | the Zoroark under the Dread Plate, Ch16 (Ruin) |
| Wyrmrest Burns | Reshiram, Ch18 |
| The Gates Stay Shut | Hollis at the Gates, Ch19 |
| The Crucible Holds | Orin, Ch20 (both routes) |
| Found Wanting | the Eighteen, Ch20 |

## Off the road

| Ending | Where | How |
|---|---|---|
| Curtain Call | Thistledown Manor (547) | finish the three scenes, then stay with Dame Rosamund |
| Sinkfield | Sinkfield (628) | step off the bones for the glint |
| Fair Bargain | Gloaming (440) | buy from the Lantern-Moth Vendor without asking the price |
| The Throne | the Gilded Throne vault (826) | sit |

`Overtime` is off the list: its door belonged to the old story, so it couldn't be earned, and the Ledger could never be full.

## Not built, for Reuben and Gemini to decide

Two more on Ruin, from `RUIN_OUTLINE.md`: **The Boat** (Ch16, sell the lot with Vex and sail) and **Put It Back** (Ch20, at the
plinth, the last chance not to).

## What those shares are, and what they aren't

They are shares of **histories**: the 51,030 sets of answers a new save can carry past Chapter 16, each counted once. They show that a thing can be reached. They
don't say how many people will reach it, because nobody answers like that. For somebody who has a character, `tools/audit/endings_reach.py --player`: of the people who
answer one way on purpose half the time and anyhow the other half, 88 to 95% end as who they are. Two of the numbers turn over:

- **Nobody turning out isn't rare for somebody who does the sums.** It's 2.9% of histories, a quarter of their Quiet Vigils, and every one if they never do anything else.
- **Route III's belief gate (land and people at 5 or more together by Chapter 8) isn't half open.** 69% of histories, but 91% of the kind and of those who leave it to
  the locals, and 18% of those who do the sums.

## Gates of routes that aren't built (Gemini's rulings, `design/V8_SPEC.md` section 2; nothing reads them yet)

- **Route II**: the sums at 3 or more in Act I, and saying yes in Chapter 5. In answers that means the proof in Chapter 2 **and** at least one of the survey (Chapter 1) and
  the vault (Chapter 4): those two without the proof come to 2.
- **Route III**: two of the three sightings of Act I, the belief gate above, and following Ilana at Prism Falls. The sightings are `:rb_anom_1`, `:rb_anom_2` and
  `:rb_anom_3` (149, 160, 180). It was one of four for a day (REVIEW 91), and is two of three again (REVIEW 92). When the route is built, Lumen's gets twelve more squares
  to start from (43 to 46, 20 to 22), so the shortest walk through the city sets it off, and with Ebbmouth's that makes two on the road. The sea cave stays for people who look.
  `:rb_anom_prism` (681, Chapter 9, at the foot of the stairs the story sends you up) is there so everybody has seen the glass go thin before Chapter 14. It doesn't count.
