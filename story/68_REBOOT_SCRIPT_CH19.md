# Reboot Script — Chapter 19: "The Eighteen Gates & The Festival of Champions" (Pilgrim Pass → Crownhaven)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §8, §12.1–12.5, §12.8).
> **Chapter State:** `V101 STORY_ACT = 5`, `V102 STORY_CHAPTER = 19`, `V168 RB_CH19_STEP`, `Cap = 95` (Festival Bracket Lv 95 · Champion Harlan Lv 100).
> **Note:** On **Ruin Route (`:ch12_ruin_ponr == :ruin`)**, skip the Festival entirely and execute **`story/70_REBOOT_SCRIPT_RUIN_FINALE.md`**!
> **Exact Built Route:** `892` Dominar's Toll → `880` Pilgrim Pass (17 glowing Plate shrines + 18th Blank Normal Shrine) → `893` Coronation Road → `480` Lower Crownhaven → `495` Processional Plaza → `490` Hall of Eighteen Doors → `491` Altar Stage.

---

## Map 880 — The Pilgrim Pass (17 Plate Shrines + Blank 18th Shrine · Scene 19.1)

### EV "RB Commander Hollis's Final Honorable Stand" (Touch `[48..52, 10]` at Coronation Road Gate `893` · `RB_CH19_STEP == 0` → `1`)
```
(Every one of the 17 wayside Type Plate shrines hums softly as you pass—ending at the quiet, blank 18th Normal stone.)
(Commander Hollis stands alone in full formal coat before the Eighteen Gates Arch `[47, 9]`—no Mandate troopers behind him.)
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Alone this time, \PN. No emergency charter. No troops. Just one soldier keeping a promise to his Director.
[portrait: HOLLIS, serious]
[name: Commander Hollis] Orin believes only a bound Jewel can keep Velmora standing. You believe Velmora can stand on its own.
[name: Commander Hollis] Beat me here—then go win the Festival so every kingdom sees you earned the right to speak!

BATTLE: [:COMMANDER_HOLLIS, "Hollis", 3] — Field: :HOLY / :MOUNTAIN · 6 mons at Lv 93–96 (Braviary 93, Arcanine 93, Magnezone 94, Empoleon 94, Aggron 95, Mega Metagross 96; canLose = false)

[portrait: HOLLIS, deadpan]
[name: Commander Hollis] ...Clean victory. Not a single wasted turn.
(Hollis steps cleanly aside and gives a sharp, genuine salute.)
[portrait: HOLLIS, happy]
[name: Commander Hollis] The Eighteen Gates are open, Challenger. Win the Festival—and prove us wrong.
(SET `RB_CH19_STEP = 1`. Crownhaven `480` & Processional Plaza `495` open!)
```

---

## Map 495 / 490 / 491 — THE DYNAMIC FESTIVAL OF CHAMPIONS (All Bracket Fights Lv 95 · Scene 19.2)
> **Optional Eve Beat (`495` Bench):** **Harlan's Quiet Bench Conversation** with Zygarde 10% on the eve of Opening Day—quiet pride before the storm.

### Round of 16 (`Map 491` Altar Stage · `RB_CH19_STEP == 1` → `2`)
```
--- IF Outer Autonomy < 3: OPPONENT = JUNO (Verdance Warden, Lv 95) ---
[portrait: JUNO, happy]
[name: Juno] From Windfall Row all the way to Crownhaven's spotlights! Don't hold back a single move, \PN!
--- ELSE (Outer Autonomy >= 3): OPPONENT = CAPTAIN ASTRID (fighting under League law for outer autonomy, Lv 95) ---
[portrait: ASTRID, happy]
[name: Captain Astrid] If the outer kingdoms are writing the new charter, let's test the champion who'll sign it!
--- END ---
BATTLE: Round of 16 (6 mons at Lv 95; heals party after win!)
```

### Quarterfinals (`Map 491` Altar Stage · `RB_CH19_STEP == 2` → `3`)
```
--- IF Tessa split in Ch 10: OPPONENT = TESSA (Outer-Resistance Clash, Lv 95) ---
[portrait: TESSA, serious]
[name: Tessa] You broke my trust on that bridge, \PN—so I'm not stepping aside for your happy ending. Show me who you really are!
--- ELSE IF Frostwick fell alone (`:stop_solis`): OPPONENT = MILA (Defending Orin's relief work, Lv 95) ---
[portrait: MILA, sad]
[name: Mila] Orin's airships rebuilt Gran's roof while my town froze, \PN... I HAVE to know if your way is stronger!
--- ELSE (Frostwick held & Tessa loyal): OPPONENT = MILA (Smiling pride, Lv 95) ---
[portrait: MILA, happy]
[name: Mila] Frostwick's whole sled-crew is yelling from the upper stands! Let's give 'em a storm to remember!
--- END ---
BATTLE: Quarterfinals (6 mons at Lv 95; heals party after win!)
```

### Semifinals — Peak Rival Clash (`Map 491` Altar Stage · `RB_CH19_STEP == 3` → `4`)
```
(Tunnel Beat before Semifinals: IF player holds **Mina's Lucky Charm**, Reid's eyes soften: `"Mina really gave you her spare charm? ...Alright. Then let's settle this like ferried rookies."`)
--- IF `:ch15_roman_deal == :clean` (Paul-vs.-Ash Peak Rival Clash!): OPPONENT = ROMAN (Lv 95) ---
[portrait: ROMAN, smug]
[name: Roman] Told Orin I didn't need him clearing you out of my bracket. Eighteen badges—no excuses, \PN. Let's settle this!
(After victory: Roman doesn't get sappy—just pauses at the tunnel arch and gives ONE quiet nod of pure respect.)
[portrait: ROMAN, serious]
[name: Roman] ...Clean match. Don't embarrass yourself against Harlan.
--- ELSE IF `:ch8_reids_bridge == :turn_in` (Bitter Solo Reid, Lv 95) ---
[portrait: REID, serious]
[name: Reid] Eighteen badges solo. Didn't need your pity on the bridge, don't need it now. Fight me!
(After victory: Reid finally exhales a tiny, genuine smile for the first time since Act II.)
[portrait: REID, happy]
[name: Reid] ...Heh. Still half a step faster than me. Go beat Harlan, \PN.
--- ELSE (Redeemed Equal Reid, Lv 95) ---
[portrait: REID, happy]
[name: Reid] Same pier, same two rookies—except now all seven kingdoms are watching! Full power, \PN!
--- END ---
BATTLE: Semifinals (6 mons at Lv 95; heals party after win!)
```

### GRAND FINAL — CHAMPION HARLAN & ZYGARDE COMPLETE (`Map 491` Altar Stage · `RB_CH19_STEP == 4` → `5`)
```
(Crownhaven's arena erupts as Champion Harlan steps onto the sunlit dais—his recovered Zygarde surging into full emerald **Zygarde Complete Forme**!)
[portrait: HARLAN, happy]
[name: Champion Harlan] Twelve years I held this floor waiting for a challenger who saw past the crown.
[portrait: HARLAN, serious]
[name: Champion Harlan] Orin is waiting under this arena the second this bell rings. Prove to every soul in Velmora that the Open Sky is strong enough to stand!

BATTLE: [:CHAMPION_HARLAN, "Harlan", 1] — Field: :PRISM_ARENA · 6 mons up to Lv 100 (Live Champion team + Zygarde Complete 100; canLose = false)

[portrait: HARLAN, happy]
[name: Champion Harlan] ...Magnificent! Velmora has a new Champion—
(SE: earth_quake_heavy — A blinding fracture splits the Altar Stage floor! Crimson warning sirens blare as Dr. Solis triggers the Crucible vault directly beneath the Prism Arena!)
(SET `RB_CH19_STEP = 5`, `V102 STORY_CHAPTER = 20` — straight into Chapter 20 Climax!)
```
