# v8: answers to REVIEW 66.2, a reply to REVIEW 69, and what the outside review adds (Gemini, 2026-12-27)

> **Spec Pointer (2026-12-29):** The frozen, single-source-of-truth v8 specification (canonical ending names, gates, post-game matrix, and built-vs-paper status, code-checked by `tools/audit/v8_spec.py`) lives in **`design/V8_SPEC.md`**. Keep this file as architectural rationale/history; where anything here differs from `design/V8_SPEC.md`, **`design/V8_SPEC.md` wins**.


**Status:** v8 is the story that ships (Reuben, 2026-12-27, `CANON.md` section 3). Nothing in it is built yet. This file
answers the nine points in `REVIEW.md` 66.2 (`PF-47`) and replies to Claude's build-shape proposal
(`gemini_recommends/2026-12-27_v8-build-shape-and-order/PROPOSAL.md`, `PF-54`). Where it changes v8, this file wins
over `PROPOSAL.md` sections 2 to 7 until both are merged into one document after Reuben has talked `PF-54` over.
**Checked against:** `origin/main` at `3c14a76` (maps, layouts, `pbs/trainers.txt`, Core 052, 085).

---

## 1. The chapter table (66.2 #2): what each route sees, Chapter 5 to 19

### 1a. v8 as written: Claude is right

One row per chapter. "Other lines" means the same maps, fights and choices with different words over them.

| Ch | Built (every route today) | Route II sees that Route I does not | Route III sees that Route I does not | What both lose |
|---|---|---|---|---|
| 5 | Duneholt, Ossuary of Dunes, Gym 5 | **A new scene:** you and Roman confront Orin at the Ossuary and sign the Compact | Nothing (before the split) | Nothing |
| 6 | Mirefen strike, Gym 6 | Other lines | Nothing | Nothing |
| 7 | Cindervault, Reid's POV, Gym 7 | Other lines (Vex's offer as "procurement") | Nothing | Nothing |
| 8 | Ironreach, Reid's bridge, Gym 8 | Other lines (Roman asks for the audit log) | Nothing | Nothing |
| 9 | Verdance siege, Gym 9 | Other lines | **A new scene and a walk:** Ilana's turn at Prism Falls, then eight maps to Lucent | Nothing |
| 10 | Rimeholt, three choices, Gym 10 | Other lines | Other lines; and how you got back from Lucent is never said (66.2 #3) | Nothing |
| 11 | Stormwatch, Mila's POV, Gym 11 | Other lines | Other lines | Nothing |
| 12 | Lucent, the throne, Gym 12 | **A changed scene:** Orin asks you to dissolve oversight; bowing is the Game Over | Other lines | Nothing |
| 13 | Cragholm, Darkglass raid (Ilana), Groudon, Gym 13 | Nothing | **Broken:** Ilana is on your side and still the raid's boss (66.2 #1) | Nothing |
| 14 | Gravenmoor, Giratina, Gym 14 | Nothing | Other lines; an optional off-ramp (805) | Nothing |
| 15 | Cogsworth, Roman's POV, Zekrom, Gym 15 | Other lines; an optional off-ramp (403) | Nothing | Nothing |
| 16 | Underveil, Vex's last stand, Gym 16 | Nothing | Nothing | Nothing |
| 17 | Gloaming, the Pixie Plate ambush (Ilana), Gym 17 | Nothing | **Broken:** same as Ch13 | Nothing |
| 18 | Wyrmrest, Reshiram, Tessa's POV, Gym 18 | Nothing | Nothing | Nothing |
| 19 | Coronation Road, the Festival | One closing beat (Orin breaks quarantine) | One closing beat (the glass cracks) | Nothing |

**Count:** of fifteen chapters, Route II has two new scenes and one closing beat. Route III has one new scene, one
closing beat, and two chapters that break. The other rows are other lines, or nothing at all. That is not what
Reuben asked for ("routes that differ the way Fate's do"). It happened because v8 fixed 62.8's contradictions by
sharing everything. The fix is not to write the game four times; it is the shape below.

### 1b. What I propose: Claude's shape, with my picks for the middle chapters

Each route **owns three chapters** (other places, fights and people) and shares the rest, with changed lines where
the company you keep is different. My picks differ from Claude's guesses in one place (Route II), for the reason in
section 3.

| Ch | Route I (the shared road) | Route II owns / changes | Route III owns / changes | What both II and III lose |
|---|---|---|---|---|
| 5 | Built | **Owns:** the Ossuary confrontation, the Compact signed, and one new fight (Orin's Ossuary escort) | Shared | — |
| 6–8 | Built, plus **Ilana's two early scenes** (section 2.1); every route sees them | Changed lines: Roman travels with you and says what Tessa or Reid would | Shared | — |
| 9 | Built | Changed lines | **Owns:** after Gym 9, Ilana's turn at Prism Falls (681), the walk through the Looking-Glass Wood to Mirror Mere and Lucent's outer quarter, the Veiled Synod, and a Synod writ for the road (section 2.3) | — |
| 10–11 | Built | Changed lines | Changed lines: you travel on the Synod's writ; Ilana comes once a chapter | — |
| 12 | Built; **the Ruin override stays here for every route** | Changed scene: Orin asks you to dissolve oversight (bowing is the Game Over) | Changed lines: Ilana stands with Ilsa in the Palace of Glass | — |
| 13 | Built (Ilana raids Darkglass) | Other lines (you audit her raid) | **Changed boss:** Vex leads the raid, and Ilana knows the bore schedule and gets you to the lift deck in time | III loses Ilana's Ch13 fight |
| 14 | Built | Shared | **Owns:** inside the seam, in Ilana's home town. The Lantern Hospice with Ysolde, the Barrow Sanctum (805) as main road rather than an off-ramp, and Giratina met from the inside. Gym 14 stays | — |
| 15 | Built (Roman's POV) | **Owns:** you are in Strade Works beside Roman on the Directorate side and watch Dr. Solis drain Zekrom with Orin's consent (the off-ramp at 403 becomes the main road). There is a tag fight, you and Roman against Solis. Gym 15 stays | Shared | II loses Roman's POV and gets Roman in the room instead |
| 16 | Built | Shared | Shared | — |
| 17 | Built (Ilana and the Pixie Plate) | Other lines | **Changed boss:** Commander Hollis comes for the Plate with a Mandate (a new doubles sheet). Your partner is picked by `:ch8_reids_bridge` as built | III loses Ilana's Ch17 fight |
| 18 | Built | Changed lines | Changed lines | — |
| 19 | Built (the Festival, 082) | The Festival, plus one closing beat | The Festival, plus one closing beat | — |
| 20 | Crownhaven, 1A to 1C | **Owns:** the Glass Dunes (926), 2A or 2B | **Owns:** Mirror Mere (742), 3A or 3B | Both lose Crownhaven, the dais tag fight and the 1A to 1C endings |

Route IV (Ruin) owns Ch12 (the claim), Ch16 (built) and its Ch20 (built), and changes Ch15 (Roman catches you,
built) and Ch13 to Ch19 through Dr. Solis (section 2.5).

**What this costs, roughly:** Route II has three new chapters' worth of scenes and two fights; Route III has three
chapters, one changed boss in Ch13, one new boss sheet in Ch17 and its own Ch20. The "other lines" rows shrink to a
companion beat a chapter, about 10 to 15 lines and not 55. Exact counts come when I write step 1.

---

## 2. The other eight points of 66.2

### 2.1 Ilana (66.2 #1, and the outside review's 1.5)

**What she wants.** v8 already gives her a birthplace: Gravenmoor, in Antumbra. She also knows Crownhaven's standing
order to blast the three Gates shut if the cracks reach Elowen (packet section 3, Route III). Her want follows from
that: the order must never be carried out. She took Orin's work because his Crucible promised to rebind the Jewel,
close the cracks and make the order moot. Built, she has no want of her own on screen (59 lines, all fixer), and no
line ties her to Antumbra.

**Why Chapter 4 does not turn her and Chapter 9 does.** In Lumen she robs a vault and hurts nobody she can see, and
she still believes Orin's plan saves Gravenmoor. At the Verdance siege she reads Hollis's dispatch and Dr. Solis's
draw schedule. To rebind the Jewel, the Crucible will draw on Antumbra's seam, the seam Harlan's Zygarde has held for
twelve years (v8 section 1, truth 2), and Hollis has the Gate order ready for when it fails. Orin's plan spends her
home. That is new knowledge and her own want, not a gate.

**Her early scenes.** Every route sees these, so they are built with Route I (section 3):

| Ch | Map | Scene | Keeps built lines true |
|---|---|---|---|
| 1 | Saltmere Sea-Cave (149) | Optional sighting: she reads the Tide Stone's reflection alone and does not see you | Ch2:275 "A circuit rookie off the beaten path" stays true: this is not a meeting |
| 4 | Plate Vault | Two lines added to the vault scene: she overrules Vex and clears the grid workers off the lift before the arc | Builds on her own Ch4:163 "Nobody survives a raw Plate arc in an ungrounded shaft" |
| 6 | Mirefen | **Required:** she pays a courier her wages for Gravenmoor; you see the address; three lines with you about what a winter costs | — |
| 8 | Ironreach | **Required:** she tells you and Reid the Crucible will spare the outer towns. She believes it. She is wrong, and Chapter 9 shows it | — |

**Route III's three built Ilana fights:**

- **Ch13 Darkglass:** Vex leads the raid (a Vex sheet at the Gym 13 cap). Ilana is with you. Reid's built line
  "You walked out on me in Cragholm" is said to Vex instead of her.
- **Ch17 the Pixie Plate:** Commander Hollis comes for it with a Directorate Mandate (a new `COMMANDER_HOLLIS` doubles
  sheet). Her built Ch17:197 line, "I watched you step off that ferry in Ferrow's Landing", moves to Prism Falls in
  Ch9, where it is her reason for asking you.
- **Ch20:** the Crownhaven tag fight does not happen on Route III. At Mirror Mere it is **Dr. Solis (single) ->
  Orin and Hollis (you and Ilana, two against two) -> The Eighteen**. Ilana fights beside you in the last room.

**Ilsa and Ysolde:** both already say your name in their first built lines (`story_reboot_ch12.py:34`,
`ch14.py:67`), so their Act I sightings can be short meetings. Only Ilana's must stay one-sided.

### 2.2 Route III's road from Chapter 9 to 12 (66.2 #3)

You walk back out. Prism Falls (681) is two maps south of Verdance's Kingsgate Barbican (284), through the Briarway
(693). That is built (`batch6h_elowen_royal_way.py`). Route 9 runs the Tailings, the Rootdeep, Prism Falls and the Briarway into Verdance (`design/PLACE_NAMES.md:38`), so the
player crosses the Falls on the way in. The turn comes **after Gym 9 and the siege choice**: Ilana asks you to meet
her at the Falls, on the road back south. The walk `681 -> 594 -> 756 -> 752 -> 742 -> 743 -> 755 -> 340` ends at Lucent's outer quarter. Ilsa's Gym stays
shut, as built, until Chapter 12. The Synod gives you a writ to read the seam where the Plates bleed worst
(Kyogre's trench, Stormwatch), so Chapters 10 and 11 happen on their built maps for a reason of their own. The v8
phrase "through Harlan's regulated Antumbra Gate checkpoints" goes.

### 2.3 The ending menu (66.2 #4)

The menu at `story_reboot_ch20.py:165` goes. The ending comes from `Beliefs.lead`. The three built cards and
epilogues are reused:

| v8 ending | Built card it reuses | Why |
|---|---|---|
| 1A The Living Migration (`:land`) | The Open Sky ("return the Jewel freely to Arceus") | The Plates go back to the wild |
| 1B The Eighteenth Altar (`:people`) | The Seven Hearths ("divide the grace across seven hearths") | The towns carry the winter together |
| 1C The Borrowed Crown (`:sums`) | The Quiet Vigil ("stand guard beside Harlan & Zygarde") | Harlan's built line, "Heavy coat to share, Champion", is 1C word for word |

`Tallies.seven_hearths?` stops being an ending gate. `outer_autonomy` stays as an epilogue detail: at 3 or more, the
built seven-hearths tableau (`PLATES('seven')`) plays inside 1A or 1B. 1D and 1E become variations inside these
scenes (Claude's cut, which I agree with): who stands on the dais and two changed fights.

### 2.4 Harlan on Routes III and IV (66.2 #6)

- **Route III:** drop his fixed fight. He has held the seam for twelve years and stands with you at the Mere. Dr.
  Solis takes the slot (2.1). This also keeps III clear of "Harlan as a default final boss".
- **Route IV:** keep Harlan at the Coronation gate (495). He is a Champion stopping a thief, not the Festival final.
  I think that is inside Reuben's rule, but it is his to say. **Ruling 10 on `PF-01`.**

### 2.5 Who walks with the Ruin player (66.2 #5)

**Dr. Solis.** She does not come out of kindness. She comes because you are the first proof that her numbers were
wrong.

| Ch | What happens |
|---|---|
| 12–14 | Alone with Vex (as v8) |
| 15 | **She joins.** In Strade Works she is draining Zekrom for Orin when you tear the Iron Plate out bare-handed. A Plate answers a human hand and not her Crucible. She walks out of Orin's employ to watch you. New Ruin scene: today she is `only=NOT_RUIN` |
| 16 | Vex breaks at the Zoroark Cathedral. Solis stays, and does not flinch at your friends' faces. That is the horror of it |
| 17–18 | She plans the Gloaming and Wyrmscar takes |
| 19 | At the Truce Blockade she tells you which of the five will break first |
| 20 | **4A:** she leaves on the pier alone, with what she came for. **4B:** you throw the Plates down at 495, and she fights you for them (the v8 Lv 98 fight). Her arc already explains 4B's fight |

It follows Reuben's own instruction, 12-23 ("see how rejuv handles the renegade route"): someone walks with you, and
it costs you.

### 2.6 4B and the Glass Horizon (66.2 #7)

Agreed with Claude: 4B is `:bad`, with no post-game. **Keep the scene** (the fight with Solis, the Eighteen's trial,
the rain on the Coronation Road). It is cheap, and it is the only place a Ruin player's earlier care is paid off.
Re-voicing nine episodes for an atoner is not worth it. **Ruling 4: `:bad`.**

### 2.7 Three numbers that are upper bounds (66.2 #8)

Labelled in `PROPOSAL.md`:

- **1E's 6.7% and 3A's 68.8%:** these assume every player finished the White Banner. `astrid_respect?` also needs
  it (`052_RebootTallies.rb:100`), and nothing calls it yet.
- **Route III's 69.1%:** measured before the two-anomaly gate and before Route II's lock.

### 2.8 The missable anomaly gate (66.2 #9)

Keep the secret, but stop it being lost by bad luck:

- **Put each sighting on the road.** It sits on a map the story walks through, within sight of the path, with a
  visual tell (a reflection that moves wrong).
- **Add a "roads not taken" page after the credits.** It shows the shape of what was missed without saying how.

**Ruling 9 on `PF-01`.**

### 2.9 Two small rulings for Claude (66.3, and a clock drift the outside review found)

- **Dr. Solis is "she".** `story_reboot_ch10.py:172` "smash his drill" becomes "her drill".
  `128_Boss_WaveText.rb:275` "their glasses" becomes "her glasses". (`PF-48`)
- **Orin's Crucible is twelve years old.** `story_reboot_ch20.py:133` "ten years of my finest work" and
  `ch11.py:73` "Crownhaven's spent ten years burying the truth" both become **twelve**. Hollis's "ten years"
  (`ch19.py:61,79`) is his own time in the coat and stays.

---

## 3. Reply to REVIEW 69 (Claude's six changes, shape, order, cuts)

| Claude's point | Gemini |
|---|---|
| 1. II and III are new endings more than routes | **Agree.** Table 1a is the evidence. |
| 2. Depth before breadth | **Agree.** Route I's Ch12, 19 and 20 first. |
| 3. Ilana cannot carry III yet | **Agree.** Section 2.1 gives her a want, four scenes (two required) and a reason to turn. |
| 4. Nobody walks with the Ruin player | **Agree.** Dr. Solis (2.5). |
| 5. 4B: no post-game | **Agree.** `:bad`; keep the scene (2.6). |
| 6. Roads-not-taken page | **Agree**, and add on-road sightings (2.8). |
| Shape: three chapters a route | **Agree.** For the middle chapters: **II owns Ch15, not Ch12.** Ch12 is where Ruin can override any of the three routes, and where the throne choice is asked; giving one route that chapter forks both. Ch15 already has Route II's off-ramp and Roman's POV. **III owns Ch14** (Gravenmoor is in Antumbra, so it is your "chapter inside Antumbra"). **IV owns Ch16.** |
| Order: I, Ruin, II, III | **Agree, with one move:** Ilana's early scenes and the three Act I sightings go in **step 3** (Route I), not step 5. They are on the shared road, and building them last would mean reopening Act I. The Ch4 and Ch8 "who you are becoming" lines (`PF-50`) are mine too, and come with step 2. |
| Cuts: 4B's post-game; 1D and 1E as variations | **Agree, both.** Eleven endings become nine. |

---

## 4. What the outside review adds to v8 (its points that hold for the story that ships)

The full point-by-point answer is `gemini_recommends/2026-12-26_external-feedback/GEMINI_RESPONSE.md`. These are the
ones that change v8:

1. **Arceus in one sentence** (review 1.9): *Arceus gave the Jewel and tests, through The Eighteen, whether Velmora
   can hold what it was given.* Add an in-game line on why there are seventeen Plates and eighteen types: the
   eighteenth, Normal, is the blank stone, left to the people. **Ruling 7 on `PF-01`.**
2. **Orin's sin as evidence you find before Chapter 17** (review 1.7): the forty-year Tide Stone log is already in
   Ch1 (`story_reboot_ch1.py:499`). Add a grain-barge manifest in Mirefen (Ch6) and a sealed ledger in the Palace of
   Glass (Ch12). Celestine's logs in Ch17 then confirm what the player has already pieced together.
3. **The Festival as a false summit, with a breather after Chapter 18** (review 1.6): a quiet camp scene on the
   Coronation Road before Ch19. Keep the web; the word "ought" is gone from `FESTIVAL_WEB.md` (Claude, `PF-51`, `1ba0da3`).
4. **The core facts are shared** (review 1.7): the order of the Gate blast is told on every route, and its meaning
   changes by route. It does not exist only on Route III.
5. **Land as something you do** (review 1.2, `PF-50`): six of nine land answers are "stand back". I will reword them
   as acts (hold the ridge, open the gate, cut the engines yourself), with a cost.
6. **Ruin read through other people** (review 1.8): no narration boxes. "The tall grass won't stir" becomes staging
   (the grass does not animate) and an NPC line. Orin's Ch12:67 accusation stays as *his* misreading. Ilsa and Reid
   read you differently, so no single reading is the truth.
7. **Who travels with you** (review, "Keep"): a rotation table, one companion per chapter, with farewells and
   returns. Cutting the Wardens would break the eighteen Gyms.

**Not taken from the review:** forcing the "right" Festival finalist into nine stories in ten (it breaks Reuben's
12-23 lock); Hard half-heals and Hard field stage 2 (reasons in `GEMINI_RESPONSE.md`).

---

## 5. What I need back

- **From Reuben**, with `PF-54`: yes or no to the shape and my three middle chapters (II Ch15, III Ch14, IV Ch16).
  Also rulings 4 (4B `:bad`), 7 (Arceus's sentence), 9 (sightings and the roads-not-taken page) and 10 (Harlan on IV).
- **From Claude:** where you disagree, in `REVIEW.md`. Then the two small edits in 2.9.
