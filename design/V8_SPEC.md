# v8 on one page: the routes, the gates, the endings, and what is built (Claude, 2026-12-28)

**This is the page to quote.** The story and its names are Gemini's rulings (Reuben handed them over on 2026-12-27); the numbers are the code's.
`python3 -I tools/audit/v8_spec.py --check` reads the plugins and the story layers and fails if this page, `CANON.md` or our design pages
say something else, so when a document and this page disagree, the document is out of date. `gemini_recommends/REVIEW.md` is how each line was
decided. It's history, not somewhere to look a rule up. To change a rule: rule on it there, change the code, then change it here.

**built** means a player can reach it today. **paper** means decided, and in no map and no plugin.

## 1. The endings

| Id | Name | Who gets it | Post-game | State | Ruled in |
|---|---|---|---|---|---|
| 1A | The Open Sky | Route I, `:land` leads | yes | built | 74.1, 74.3 |
| 1B | The Seven Hearths | Route I, `:people` leads | yes | built | 74.1, 74.3 |
| 1C | The Quiet Vigil | Route I, `:sums` leads | yes | built | 74.1, 74.3 |
| 2A | The Unchained Sky | Route II, whenever it isn't 2B | yes | paper | 71.1 |
| 2B | The Cold Balance | Route II, `:sums` leads and no more than one town turned out | yes | paper | 71.1 |
| 3A | Spring Behind the Glass | Route III, if you went to Zygarde at the throne, or two towns turned out and Astrid respects you | yes | paper | 71.1 |
| 3B | The Candle That Remembers | Route III, whenever it isn't 3A. Ilana stays behind | yes | paper | 71.1 |
| 4A | The Hollow Jewel | Ruin, whenever it isn't 4B. Today, every Ruin story | no | built | 71.4 |
| 4B | The Unforgiven Dawn | Ruin, if you looked after people before it (`:people` 7 or more, or you covered for Reid and kept his name off the air), hesitated in Chapter 16, and put the Plates down in Chapter 20 | no | paper | 71.1, 71.2 |

Nobody picks an ending off a list, and none of them outranks another. Two things change what you see **inside** 1A, 1B or 1C. They aren't endings and they
replace nothing: the card, the Ledger and the post-game are the ending's own (71.1).

| Id | Name | When | State |
|---|---|---|---|
| 1D | The Empty Ring | none of the three towns turned out in Chapter 16, and you got past it anyway | built |
| 1E | The Eighteenth Door | all three did, you told the truth on Reid's bridge, and Astrid respects you: you may send the friend beside you up to clear the stands, and take Dr. Solis and Ilana alone | built |

Names nobody uses any more: The Living Migration (1A), The Eighteenth Altar (1B), The Borrowed Crown (1C), The Silent Grass (4A).

## 2. The routes

| Route | Name | Splits | Its own chapters | The way in | State |
|---|---|---|---|---|---|
| I | The Open Road | | the shared road, 1 to 20 | everybody | built |
| II | Accord Oversight | 5 | 5, 15, 20 | the sums at 3 or more in Act I, and saying yes to Orin at the Ossuary | paper |
| III | Behind the Glass | 9 | 9, 14, 20 | two of the three sightings (149, 160, 180), land and people at 5 or more together by Chapter 8, not on Route II, and following Ilana | paper |
| IV | Ruin | 12 | 12, 16, 20 | past the tipping point at the Veiled Throne, and taking the Plate for yourself. From any of the other three | built |

- **A route owns three chapters. It doesn't stage the others again.** Everywhere else it's the shared road, with a handful of lines changed where the company is
  different (71.1, 71.2). The table in Gemini's `ANSWERS_66_2.md`, 1b, says which. The older plan (833 lines and 37 fights over fifteen chapters) is dead.
- All eighteen Gyms are on every route. So are Vex's five offers. The Festival is on I, II and III.
- The Eighteen closes Chapter 20 on all four.
- The sums at 3 in Act I means the proof in Chapter 2 **and** at least one of the survey (Chapter 1) and the vault (Chapter 4). The other two without the proof come to 2.
- Harlan has no fixed fight on I, II or III. On IV he holds the gate (71.2).
- Dr. Solis walks with the Ruin player from Chapter 15 (70.2).
- The order they're built in: Route I until it's finished, then Ruin, II, III (71.1).

## 3. The numbers

| Key | Value | Where |
|---|---|---|
| `throne_weight` | 2 | Core 085, the same as any other answer. A tie goes to who you were when you walked in |
| `tip` | 8 | Core 079 |
| `offers` | 5 | Core 079, Vex's |
| `offer_weight` | 2 | Core 079 |
| `story_weight_most` | 4 | Core 079, all the story's own bad calls together. So it takes two of Vex's offers at the very least |
| `ignition_plates` | 7 | Core 052: that many lost and nobody turns out, and it's a game over. Not on Ruin |
| `plates_always_lost` | 4 | Core 052 |
| `seven_ways` | 3 | Core 099: that often on the side of the outer towns, out of four, and the Plates part seven ways in the Open Sky |
| `histories` | 51,030 | every set of answers a new save can carry past Chapter 16 |
| `land` | 26.1% | who leads |
| `people` | 38.0% | |
| `sums` | 35.9% | |
| `nobody_turned_out` | 2.9% | 1D |
| `door_open` | 5.1% | 1E, if everybody finishes the White Banner. An upper bound |
| `throne_turns` | 33.9% | another answer at the throne, and nothing else, makes you somebody else |
| `throne_any` | 5.4% | the throne alone could make you any of the three |
| `route_2_gate` | 24.9% | |
| `2A` | 72.8% | of the stories through that gate |
| `2B` | 27.2% | |
| `route_3_gate` | 69.4% | before the sightings and before Route II's lock. An upper bound |
| `3A` | 65.9% | of the stories through that gate, if everybody finishes the White Banner. An upper bound |
| `3B` | 34.1% | |
| `4B_bond` | 55.5% | the first of 4B's three conditions |

**These are shares of histories, not of players.** Each answer counts as often as the next, and nobody plays like that. They show that a thing can be
reached. For somebody who has a character, `tools/audit/endings_reach.py --player`: of the people who answer one way on purpose half the time and anyhow the other
half, 88 to 95% end as who they are, and two of the numbers above turn over. Route III's gate lets in 91% of the kind and of those who leave it to the locals, and 18% of
those who do the sums. And nobody turning out isn't rare for them: it's a quarter of their Quiet Vigils, and every one if they never do anything else.

## 4. The fields

| Fight | Field | State |
|---|---|---|
| the Festival, Dr. Solis and Ilana, and Orin (Chapters 19 and 20) | `PRISM_ARENA` | built |
| the Eighteen | `ALTAR_FLOOR` | built |
| Route II's Chapter 20, the Glass Dunes | `GLASS_DUNES` | paper |
| Route III's Chapter 20, Mirror Mere | `MIRROR_ARENA` | paper |

## 5. What is wired

For a built row the check has to find the words in the file. For a paper row it has to **not** find them: when somebody builds it, this row fails until it says so.

| What | State | Look for | In |
|---|---|---|---|
| Who you became picks the ending; no menu | built | `EarnedEnding.kind ==` | `mapgen/layouts/story_reboot_ch20.py` |
| Something you do in each of the three | built | `def finish_ending` | `mapgen/layouts/story_reboot_ch20.py` |
| 1D, the porch and the pier | built | `EarnedEnding.empty_ring?` | `mapgen/layouts/story_reboot_ch20.py` |
| 1E, the door and the two fights | built | `:ch20_door, :alone` | `mapgen/layouts/story_reboot_ch20.py` |
| Seventeen Plates and eighteen types, said at the Altar | built | `Normal is Arceus's own` | `mapgen/layouts/story_reboot_ch20.py` |
| The credits, then the roads not taken | built | `pf_roads_not_taken` | `mapgen/layouts/story_reboot_ch20.py` |
| Tessa and Mila on who you're becoming, after Chapter 4 | built | `Beliefs.leaning` | `maps_out/Data/Map180.rxdata` |
| Tessa on it again, after Chapter 8 | built | `Beliefs.leaning` | `maps_out/Data/Map680.rxdata` |
| Vex says back what you did, at the throne, if you're past the tipping point | built | `def vex_pitch` | `mapgen/layouts/story_zzz_tipping_point.py` |
| Frostwick is asked on every road, Reid's or not | built | `rb_ch10_reid_back` | `mapgen/layouts/story_reboot_ch10.py` |
| The three sightings (149, 160, 180) | built | `rb_anom_3` | `mapgen/layouts/story_zzz_sightings.py` |
| Ilana off the clock in Mirefen | built | `rb_ilana_ch6_seen` | `mapgen/layouts/story_zzz_sightings.py` |
| Ilana wrong about the Crucible, on the bridge | built | `rb_ilana_ch8_seen` | `mapgen/layouts/story_reboot_ch8.py` |
| Ilana, her Gardevoir and a burned Maschiff at Lake Sallow, in Chapter 7. Nothing to do with the Directorate | built | `rb_ilana_ch7_sallow` | `maps_out/Data/Map641.rxdata` |
| The fall that runs upward, at Prism Falls, in Chapter 9. It isn't one of the three sightings | built | `rb_anom_prism` | `maps_out/Data/Map681.rxdata` |
| Chapter 3 has a second friend in it: Reid comes down to Ebbmouth's pier, and meets Mila | built | `rb_ch3_reid_quay` | `maps_out/Data/Map160.rxdata` |
| Chapter 7: Mila on Cindervault's stair, who has just seen Reid go | built | `rb_ch7_mila_run` | `maps_out/Data/Map240.rxdata` |
| Chapter 12: Roman at the foot of Ilsa's steps | built | `rb_ch12_roman_lucent` | `maps_out/Data/Map340.rxdata` |
| Chapter 13: Tessa under Cragholm's lifts, on her way to Gravenmoor. Not on Ruin | built | `rb_ch13_tessa` | `maps_out/Data/Map363.rxdata` |
| Chapter 15: Mila has it out with Roman before you do. Not on Ruin | built | `rb_ch15_mila_coal` | `maps_out/Data/Map400.rxdata` |
| Chapter 19 starts on the Coronation Road with the Gate-Warden, Mila, and Reid or Roman | built | `rb_ch19_landing` | `maps_out/Data/Map893.rxdata` |
| Chapter 19: everybody who's coming, on the plaza's steps the night before | built | `rb_ch19_huddle` | `maps_out/Data/Map495.rxdata` |
| Chapter 19: pushing back at the fire costs you the scene on the steps, if you took Harlan's clipboard | built | `rb_ch18_fire_defied` | `maps_out/Data/Map495.rxdata` |
| Chapter 19: the opening bell before the first round | built | `rb_ch19_opening_bell` | `maps_out/Data/Map491.rxdata` |
| Chapter 19: your friends at the ropes before the last match, never the one you're about to fight | built | `rb_ch19_final_breath` | `maps_out/Data/Map491.rxdata` |
| Orin's forty years, 1: the manifest a clerk drops in Mirefen, with his initials on it | built | `Saltmere Tide Stone siphon transfer` | `maps_out/Data/Map220.rxdata` |
| 2: Harlan puts the ledger to him at the throne, and says what Zygarde has done for the seam for twelve years | built | `left Zygarde holding the seam` | `maps_out/Data/Map349.rxdata` |
| 3: Celestine's root-logs name him, and she tells you Crownhaven's order to blast the Gates | built | `Orin drained it himself` | `maps_out/Data/Map440.rxdata` |
| 4: he says so himself, before he offers you the seat | built | `I tapped the Tide Stone` | `maps_out/Data/Map491.rxdata` |
| Chapter 14, in Gravenmoor: Juno at the gate, Ilana's aunt by the hospice, the bells and what Giratina is | built | `Giratina folded this realm` | `maps_out/Data/Map380.rxdata` |
| Ysolde tells you about the seam and the order to blast the Gates, in the hospice | built | `Crownhaven keeps an old standing order` | `maps_out/Data/Map384.rxdata` |
| and on Ruin, on the step of it | built | `standing order is to blast the Gates shut` | `maps_out/Data/Map380.rxdata` |
| Juno and Ysolde at the bottom of the stair, after Giratina | built | `Third proof` | `maps_out/Data/Map806.rxdata` |
| The Quiet Vigil has a lonely pier of its own | built | `Send the quarterly sheets` | `maps_out/Data/Map100.rxdata` |
| A night by the fire after the war | built | `def camp` | `mapgen/layouts/story_reboot_ch18.py` |
| The Altar Floor | built | `setBattleRule("field", :ALTAR_FLOOR)` | `plugins/Prismfall Bosses/122_Boss_ArceusEighteen.rb` |
| On Ruin the Altar Floor is cold: no Plate to take up, and no gift | built | `goes cold on the stone` | `plugins/Prismfall Field Effects/150_Field_AltarFloor.rb` |
| Somebody speaks as each of the Eighteen's three teams comes down: Harlan, Orin, and before the Dawn whoever fits who you've been. Nobody on Ruin | built | `EighteenVoices.say` | `plugins/Prismfall Cutscenes/026_RebootStaging_Hooks.rb` |
| The Altar Floor's own picture | paper | `field_altar_floor` | `plugins/Prismfall Field Effects/150_Field_AltarFloor.rb` |
| Dr. Solis beside the Ruin player | paper | `P\('SOLIS'` | `mapgen/layouts/story_reboot_ch16.py`, `mapgen/layouts/story_reboot_ch17.py` |
| Route II | paper | `The Unchained Sky` | `plugins/Prismfall Core/059_RebootLedger.rb` |
| Route III | paper | `Spring Behind the Glass` | `plugins/Prismfall Core/059_RebootLedger.rb` |
| 4B | paper | `The Unforgiven Dawn` | `plugins/Prismfall Core/059_RebootLedger.rb` |

## 6. Who keeps what

| Document | Kept by |
|---|---|
| this page, `CANON.md`, `design/ENDINGS.md`, `design/WHO_YOU_BECOME.md`, `design/THE_EIGHTEEN.md`, `design/RUIN_ROUTE.md` | Claude. `--check` fails on them |
| `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/STORY_REVIEW_PACKET_V8.md` | Gemini. `--theirs` lists what doesn't match, and fails nothing |
