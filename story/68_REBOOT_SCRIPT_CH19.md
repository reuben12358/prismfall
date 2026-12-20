# Reboot Script — Chapter 19: "The Eighteen Gates & The Festival of Champions" (Pilgrim Pass → Crownhaven)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §8, §12.1–12.5, §12.8).
> **Chapter State:** `V101 STORY_ACT = 5`, `V102 STORY_CHAPTER = 19`, `V168 RB_CH19_STEP`, `Cap = 95` (Festival Bracket Lv 95 · Champion Harlan Lv 100).
> **Note:** On **Ruin Route (`Prismfall::Tallies.ruin?`)**, skip the Festival entirely and execute **`story/70_REBOOT_SCRIPT_RUIN_FINALE.md`**!
> **Exact Built Route:** `892` Dominar's Toll → `880` Pilgrim Pass (17 glowing Plate shrines + 18th Blank Normal Shrine) → `893` Coronation Road → `480` Lower Crownhaven → `495` Processional Plaza → `490` Hall of Eighteen Doors → `491` Altar Stage.

---

## Map 893 — The Coronation Road (Eighteen Gates Arch `[51, 14]` · Scene 19.1)

### EV "RB Commander Hollis's Final Honorable Stand" (Touch `[49..54, 16]` · `RB_CH19_STEP == 0` → `1`)
```
--- IF CANON (`!Prismfall::Tallies.ruin?`) ---
(Commander Hollis stands alone in full dress coat before the Eighteen Gates Arch—no Mandate troopers behind him.)
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Alone this time, \PN. No emergency charter. No sirens. Just one soldier keeping an old promise to his Director.
[portrait: HOLLIS, serious]
[name: Commander Hollis] Ten years I stood between seven kingdoms and winter dark. I signed every ugly order so the lamps stayed lit.
[name: Commander Hollis] Orin believes only a bound Jewel can keep Velmora standing. You believe Velmora can stand on its own.
[portrait: HOLLIS, neutral]
[name: Commander Hollis] I won't hide behind paperwork today. If the Open Sky has steel behind its hope—show it to me here.
[portrait: HOLLIS, serious]
[name: Commander Hollis] Beat me at these gates—then win the Festival so every kingdom sees you earned the right to speak!

BATTLE: [:COMMANDER_HOLLIS, "Hollis", 3] — Field: :MOUNTAIN · 6 mons at Lv 93–96 (canLose = false)

[portrait: HOLLIS, deadpan]
[name: Commander Hollis] ...Clean victory. Not a single wasted turn, and not one move thrown out of anger.
(Hollis exhales once, steps cleanly off the center flagstone, and renders a sharp, genuine salute.)
[portrait: HOLLIS, happy]
[name: Commander Hollis] The Eighteen Gates are open, Challenger. Go win the Festival—and prove an old soldier wrong.
(SET `RB_CH19_STEP = 1`. Crownhaven `480` & Processional Plaza `495` open!)
```

---

## Map 495 / 491 — THE DYNAMIC FESTIVAL OF CHAMPIONS (All Bracket Fights Lv 95 · Scene 19.2)

### Optional Eve Beat (`Map 495` Processional Plaza `[25, 15]` · Canon)
```
(Champion Harlan sits on the lantern-lit bench, Zygarde's small emerald form curled quietly at his boots.)
[portrait: HARLAN, happy]
[name: Champion Harlan] Opening Day tomorrow. Twelve years wearing this coat, and I still can't sleep the night before.
[portrait: HARLAN, neutral]
[name: Champion Harlan] Remember backstage in Lumen, \PN? Four badges on your clip, ground humming under the city.
[portrait: HARLAN, happy]
[name: Champion Harlan] I hoped you'd make it to this plaza. Didn't expect you to bring half the continent's hope with you.
[portrait: HARLAN, serious]
[name: Champion Harlan] Whatever happens when that bell rings tomorrow—you already walked the road the right way.
```

### Round of 16 (`Map 491` Altar Stage · `RB_CH19_STEP == 1` → `2`)
```
(ROUND OF SIXTEEN! Sunlight floods the Prism Arena as seven kingdoms' banners roar in the rafters.)
--- IF `Prismfall::Tallies.outer_autonomy < 3`: OPPONENT = JUNO (Verdance Warden, Lv 95) ---
[name: Stadium Announcer] Entering the south ring—Verdance's own Warden, JUNO HALE!
[portrait: JUNO, happy]
[name: Juno] From Windfall Row's mossy paths all the way to Crownhaven's spotlights! Look at us, \PN!
[portrait: JUNO, serious]
[name: Juno] Whole orchard's watching on the crystal screens—so don't hold back a single move!
BATTLE: [:RIVAL_JUNO, "Juno", 95] on `:PRISM_ARENA`
[portrait: JUNO, happy]
[name: Juno] Ha! What a rush! Keep climbing, \PN—I'll be screaming from the front row!

--- ELSE (Outer Autonomy >= 3): OPPONENT = CAPTAIN ASTRID (Northern Charter, Lv 95) ---
[name: Stadium Announcer] Entering the south ring under the Northern Charter—CAPTAIN ASTRID of Isenmar!
[portrait: ASTRID, happy]
[name: Captain Astrid] If the outer kingdoms are writing the new charter, let's test the champion who'll sign it!
[portrait: ASTRID, serious]
[name: Captain Astrid] No truce flags on this floor, \PN! Show Crownhaven what survived the Glass Dunes!
BATTLE: [:CAPTAIN_ASTRID, "Astrid", 1] on `:PRISM_ARENA`
[portrait: ASTRID, happy]
[name: Captain Astrid] Ha! Good steel! Carry our banner all the way to Harlan's dais!
--- END ---
(Heals party, sets `RB_CH19_STEP = 2`.)
```

### Quarterfinals (`Map 491` Altar Stage · `RB_CH19_STEP == 2` → `3`)
```
(QUARTERFINALS! The stadium floor thrums as the prism spotlights snap onto the center ring.)
--- IF `Prismfall::Tallies.tessa_splits?`: OPPONENT = TESSA (Outer-Resistance Clash, Lv 95) ---
[name: Stadium Announcer] From Ferrow's Landing and the Outer Resistance—challenger TESSA!
[portrait: TESSA, serious]
[name: Tessa] You broke my trust on that bridge, \PN—so I'm not stepping aside for your tidy happy ending.
[portrait: TESSA, angry]
[name: Tessa] We started on the same salt road. Now prove your conviction can beat mine face-to-face!
BATTLE: [:RIVAL_TESSA, "Tessa", 95] on `:PRISM_ARENA`
[portrait: TESSA, neutral]
[name: Tessa] ...Alright. You didn't flinch once.
[portrait: TESSA, serious]
[name: Tessa] We're still not even—but don't you dare waste that win before you reach Harlan.

--- ELSE IF Frostwick fell alone (`:ch10_mila_split == :stop_solis`): OPPONENT = MILA (Conflicted, Lv 95) ---
[name: Stadium Announcer] From Frostwick's snow-tracks—challenger MILA!
[portrait: MILA, sad]
[name: Mila] Orin's airships rebuilt Gran's roof while my town froze, \PN... I can't just forget that.
[portrait: MILA, serious]
[name: Mila] I HAVE to know—right here in front of everyone—if your Open Sky is strong enough to hold!
BATTLE: [:RIVAL_MILA, "Mila", 95] on `:PRISM_ARENA`
[portrait: MILA, sad]
[name: Mila] ...Okay. Okay, I felt it in every turn you played.
[portrait: MILA, happy]
[name: Mila] Go show Crownhaven what we're made of, \PN. Frostwick's behind you!

--- ELSE (Frostwick held & Tessa loyal): OPPONENT = MILA (Smiling pride, Lv 95) ---
[name: Stadium Announcer] From Frostwick's snow-tracks—challenger MILA!
[portrait: MILA, happy]
[name: Mila] Hear that racket in the upper stands?! Frostwick's whole sled-crew brought cowbells!
[portrait: MILA, serious]
[name: Mila] We survived a blizzard, a flood, and an airship raid—now let's give 'em a storm to remember!
BATTLE: [:RIVAL_MILA, "Mila", 95] on `:PRISM_ARENA`
[portrait: MILA, happy]
[name: Mila] WHOA—what a match! Go take the whole trophy, \PN—drinks are on Frostwick!
--- END ---
(Heals party, sets `RB_CH19_STEP = 3`.)
```

### Semifinals — Peak Rival Clash (`Map 491` Altar Stage · `RB_CH19_STEP == 3` → `4`)
```
(SEMIFINALS! The crowd hushes to a razor edge as your oldest rival steps out of the tunnel.)
--- IF `:ch15_roman_deal == :clean` (Peak Rival Clash!): OPPONENT = ROMAN (Lv 95) ---
[name: Stadium Announcer] Undefeated across eighteen Gyms—challenger ROMAN!
[portrait: ROMAN, smug]
[name: Roman] Told Orin I didn't need him clearing you out of my bracket. Rigged crowns are for amateurs.
[portrait: ROMAN, serious]
[name: Roman] Remember Lumen's morning after? I told you not to bring speeches—bring six real Pokémon.
[portrait: ROMAN, smug]
[name: Roman] Eighteen badges. Zero excuses, \PN. Let's settle this!
BATTLE: [:RIVAL_ROMAN, "Roman", 95] on `:PRISM_ARENA`
(Roman recalls his ace without a word, pauses at the tunnel arch, and gives a single quiet nod of pure, unvarnished respect.)
[portrait: ROMAN, serious]
[name: Roman] ...Clean match. Six real Pokémon. Don't embarrass yourself against Harlan.

--- ELSE: OPPONENT = REID (Lv 95) ---
[name: Stadium Announcer] From Ferrow's Landing—challenger REID!
(IF `pfm?(:sq_mina_lucky_charm)`: Reid spots Mina's spare charm clipped to your bag, shoulders softening:
 [portrait: REID, happy] "Mina really gave you her spare charm? ...Alright. Then let's settle this like ferried rookies.")
--- IF `:ch8_reids_bridge == :turn_in` (Bitter Solo Reid) ---
[portrait: REID, serious]
[name: Reid] Eighteen badges solo. Every bruise since the Ore-Bridge, carried on my own back.
[portrait: REID, angry]
[name: Reid] Didn't need your pity on that bridge, and I don't need it under these lights. Fight me!
BATTLE: [:RIVAL_REID, "Reid", 95] on `:PRISM_ARENA`
(Reid stares at the sunlit marble for a long second—then exhales his first real smile since Act II.)
[portrait: REID, happy]
[name: Reid] ...Heh. Still half a step faster than me.
[portrait: REID, serious]
[name: Reid] Don't waste it, \PN. Go beat Harlan—for both of us.

--- ELSE (Redeemed Equal Reid) ---
[portrait: REID, happy]
[name: Reid] Same two rookies from Ferrow's pier—except now all seven kingdoms are on their feet!
[name: Reid] Mina's up in row three holding a sign she painted at two in the morning. Full power, \PN!
BATTLE: [:RIVAL_REID, "Reid", 95] on `:PRISM_ARENA`
[portrait: REID, happy]
[name: Reid] Best battle of my life! Go take that crown—and save me the first rematch!
--- END ---
(Heals party, sets `RB_CH19_STEP = 4`.)
```

### GRAND FINAL — CHAMPION HARLAN & ZYGARDE COMPLETE (`Map 491` Altar Stage · `RB_CH19_STEP == 4` → `5`)
```
(GRAND FINAL! The entire Prism Arena rises in a thunderous wave as Champion Harlan steps onto the dais.)
(SE: Cries/ZYGARDE — Beside him, Zygarde surges in blazing emerald light into its full Complete Forme!)
[portrait: HARLAN, happy]
[name: Champion Harlan] Twelve years I held this floor waiting for a challenger who looked past the crown.
[portrait: HARLAN, neutral]
[name: Champion Harlan] Every road you walked—Saltmere, Frostwick, Underveil, the Glass Dunes—brought the whole region into these stands.
[portrait: HARLAN, serious]
[name: Champion Harlan] Orin is waiting directly beneath this floor the second the final bell rings.
[name: Champion Harlan] Prove to every soul in Velmora that the Open Sky is strong enough to stand!

BATTLE: [:CHAMPION_HARLAN, "Harlan", 1] — Field: :PRISM_ARENA · 6 mons up to Lv 100 (Zygarde Complete 100; canLose = false)

[portrait: HARLAN, happy]
[name: Champion Harlan] ...Magnificent! Every single turn earned cleanly!
[name: Champion Harlan] Crownhaven, rise to your feet! Velmora has a new Champion—
(SE: Earth4 — A blinding fracture splits the Altar Stage floor right beneath your boots!)
(Crimson sirens wail across the prism dome as Dr. Solis triggers the Crucible vault below!)
(Heals party, SET `RB_CH19_STEP = 5`, `V102 STORY_CHAPTER = 20` — straight into Chapter 20 Climax!)
```
