# Every ending, and how to reach it (Claude, 2026-12-22)

**This is what's built today, and how to reach it.** What v8 adds, and which of it is built, is one page: `design/V8_SPEC.md`. `tools/audit/v8_spec.py --check` holds both to the code.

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
Three things change what you see inside whichever it is, and none of them changes which it is. If **nobody turned out for you** in Chapter 16 and you got through anyway
(2.9%), the case on Tessa's porch stays shut, Harlan and Orin say less, and only Roman and Tessa are on the pier. That's nearly always the Quiet Vigil (1,300 of the 1,458 histories), and somebody who does the sums every single time always gets it: signing for the convoy, guarding the
vault and stopping Dr. Solis leave no town that owes them anything. If **all three towns** turned out, you told the truth on Reid's bridge, and Astrid respects you
(5.1%), you can send your friend up to clear the stands and take Dr. Solis and Ilana alone. And if you stood with the outer towns **three times out of four** (the
dockworkers' survey, Maren's strike, Astrid, Frostwick) the Plates part seven ways as they leave in the Open Sky. That used to be the hidden gate of the Seven Hearths. (Shares count every answer as equally likely. Players don't: `V8_SPEC.md`, section 3.)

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
