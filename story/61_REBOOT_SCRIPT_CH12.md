# Reboot Script — Chapter 12 (Act III Climax): "The Palace of Glass" (Lucent → Mirror Sanctum → RUIN ROUTE PONR)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §6, §12.1–12.2, §12.6).
> **Chapter State:** `V101 STORY_ACT = 3`, `V102 STORY_CHAPTER = 12`, `V161 RB_CH12_STEP`, `Cap = 70` (Ilsa · Gym 12 · Psychic).
> **Choice Key:** `:ch12_ruin_ponr` (**THE SINGULAR RUIN ROUTE POINT OF NO RETURN:** `:canon` / `:ruin` — mandatory `WARNING:` confirmation box first! Kneeling 3rd option triggers Choice Game Over `:GO_RB_ORIN_COMPACT` with zero warning box.)
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch12_glass_palace")` at Scene 12.2!
> **Exact Built Route:** `752` Looking-Glass Wood → `755` Widdershins Walk → `340` Lucent → `354` Lucent Gym → `347` Gate of Veils → `348` Hall of Mirrors → `349` Veiled Throne.

---

## Map 354 — Lucent Gym (Gym 12 · Psychic · Cap 70 · Warden Ilsa)
```
(Live Gym 12 battle stands on :MIRROR_ARENA: Bronzong 68, Indeedee 68, Slowbro 69, Gothitelle 70, Reuniclus 70, Hatterene 72; TM29 Psychic + Badge 12.)
[portrait: ILSA, neutral]
[name: Ilsa] Twelve reflections, and not one blinked out of turn. Badge Twelve is yours, \PN.
[portrait: ILSA, serious]
[name: Ilsa] Now hurry to the Palace of Glass (`347 → 348 → 349`). Champion Harlan arrived ten minutes ago...
[name: Ilsa] ...and Director Orin Vey walked right behind him without an escort.
(SET `RB_CH12_STEP = 1`. Palace of Glass `347–349` unlocks.)
```

---

## Map 340 — Lucent - Athenaeum Quarter (Post-Gym Cue `[34, 18]`)

### EV "RB Ilsa (Palace Cue)" (`RB_CH12_STEP == 1`)
```
[portrait: ILSA, serious]
[name: Ilsa] Do not linger in the courtyard, \PN. The glass bells of Lucent have been humming out of key for an hour.
[portrait: ILSA, neutral]
[name: Ilsa] Champion Harlan crossed the Gate of Veils ten minutes ago—with Zygarde's emerald light trailing his heels.
[portrait: ILSA, serious]
[name: Ilsa] And Director Orin Vey walked right behind him... without a single escort, clerk, or guard.
[name: Ilsa] When two old colleagues who held the same sky for twelve years meet alone, someone is about to break the glass. Go!
```

---

## Map 349 — Palace of Glass - Veiled Throne (Entry `[12..14, 26]` · ACT III CLIMAX & PONR)

### EV "RB Orin Unmasked vs. Champion Harlan & Zygarde" (Touch `[12..14, 18]` · `RB_CH12_STEP == 1` → `2` · Scene 12.2)
```
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch12_glass_palace", 2.6)`.)
(On the shattered mirrored dais, Champion HARLAN stands beside a towering coiled ZYGARDE 50% Forme facing DIRECTOR ORIN VEY—ivory Directorate coat gleaming coldly under fractured moonlight.)
[portrait: HARLAN, angry]
[name: Champion Harlan] That's enough, Orin! Twelve years we held the balance together without stripping a single town bare!
[portrait: ORIN, neutral]
[name: Director Orin] You kept the roof from caving in, Harlan. Nobody else in Velmora could have—that's why I came alone.
[portrait: ORIN, serious]
[name: Director Orin] Twelve years of watching the Plates bleed quieter every winter. You call that balance—I call it hospice care.
[portrait: HARLAN, serious]
[name: Champion Harlan] So your cure is draining outer towns, waking sea gods under Lake Rime, and locking us in a cage?!
[portrait: ORIN, neutral]
[name: Director Orin] A cage keeps people breathing until spring. Pride won't warm a drowned harbour, old friend.
[portrait: ORIN, serious]
[name: Director Orin] I didn't walk up these glass stairs to win an argument. I came for the Mind Plate.
(SE: Anim/HyperBeam, Cries/ZYGARDE — Orin activates a gold-and-obsidian Resonance Dampener; emerald hex cells violently fracture along Zygarde's coils as Harlan drops to one knee!)
[portrait: HARLAN, shocked]
[name: Champion Harlan] Zygarde—! No, that dampener's tearing its cells apart—hold together!!
[portrait: ORIN, neutral]
[name: Director Orin] Even the Guardian of Order answers to the full Jewel. Step aside, Harlan—don't make me break you too.
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)

(Orin lifts the glowing Mind Plate from the cracked throne plinth—its raw psychic shockwave shatters the central mirror arch right between Harlan, Orin, and YOU!)

(MANDATORY `WARNING:` CONFIRMATION BOX — RUIN PONR ONLY, NEVER FOR GAME OVERS:)
SIGN: WARNING: This is the ONLY Point of No Return for the Ruin Route ("The Hollow Jewel"). Seizing the Mind Plate permanently turns every rival, Warden, and Director Orin against you across Acts IV–V!

> Pull Champion Harlan clear and retreat (`:canon` — Continue Canon Path with your allies! `cancel=0`)
> Shatter both barriers and SEIZE the Mind Plate (`:ruin` — ENTER RUIN ROUTE: "The Hollow Jewel"!)
> Lower your Poké Balls and kneel to Orin's Mandate (CHOICE GAME OVER: `:GO_RB_ORIN_COMPACT` — "The Early Compact")

--- IF :canon ---
(SE: Cries/ZYGARDE — You dash beneath the collapsing mirror arch, hauling Harlan and Zygarde's scattered core clear!)
[portrait: HARLAN, shocked]
[name: Champion Harlan] Whoa—\PN! You stepped straight under that falling mirror arch—!
[portrait: ORIN, neutral]
[name: Director Orin] Still choosing one battered man over the arithmetic of a whole continent, \PN?
[portrait: ORIN, serious]
[name: Director Orin] I respect the reflex—truly. Keep running south to Ossaria. The Crucible finishes either way.
(Orin withdraws into the fractured light.)
[portrait: HARLAN, sad]
[name: Champion Harlan] ...Hah. You saved Zygarde's core, kid. If that dampener had finished its cycle, it would've stayed split.
[portrait: HARLAN, serious]
[name: Champion Harlan] Orin's got the Mind Plate now—and once he carries it south, his Crucible moves into endgame.
[name: Champion Harlan] Take Antumbra Gate B south into Cragholm and Ossaria. Rally the Wardens before he binds all seventeen!
(SHOW ACT III END CARD: `pfm_card(:PF_RB_ACT3_END, "END OF ACT III", "The Mandate & The Thaw")`.)

--- IF :ruin ---
(SET `:ch12_ruin_ponr = :ruin`, `Prismfall.start_ruin_route(true)`. SE: Anim/Psychic — You step past Harlan's outstretched hand, shatter Orin's dampener, and seize the raw Mind Plate directly into your own palm!)
[portrait: HARLAN, shocked]
[name: Champion Harlan] \PN—?! What are you DOING?! Drop it—that raw resonance will tear Velmora right down the seam!
[portrait: ORIN, shocked]
[name: Director Orin] ...No. That isn't mercy, and it isn't order. You don't want to save them OR rebuild the Jewel.
[portrait: ORIN, angry]
[name: Director Orin] You're shattering both of our hands... because you want the throne for yourself!
[portrait: MILA, panic]
[name: Mila] \PN—STOP! Look at me—drop the Plate! That's NOT the trainer I walked out of Frostwick with!
[portrait: HARLAN, angry]
[name: Champion Harlan] ...Hear me, \PN. Every Warden, every rival, and even Orin himself will stand in your path from tonight on.
(SHOW RUIN ACT III END CARD: `pfm_card(:PF_RB_ACT3_RUIN, "END OF ACT III — RUIN", "The Hollow Jewel")`.)

--- IF Lower your Poké Balls and kneel to Orin's Mandate ---
[portrait: HARLAN, shocked]
[name: Champion Harlan] ...\PN? No—stand up! Twelve badges of storm and snow, and you're laying your belt at his feet?!
[portrait: HARLAN, sad]
[name: Champion Harlan] I thought you were the one who wouldn't trade Velmora's voice for a quiet cage...
[portrait: ORIN, happy]
[name: Director Orin] A remarkably wise surrender, \PN. Few challengers recognize the shape of history before it crushes them.
[portrait: ORIN, neutral]
[name: Director Orin] Rise. Seal Zygarde's cells in brass—the Mandate holds, and Act Four will never need to dawn.
(GAME OVER: `Prismfall.game_over(:GO_RB_ORIN_COMPACT)` — "The Early Compact".)
--- END ---

(SET `RB_CH12_STEP = 2`, `V101 STORY_ACT = 4`, `V102 STORY_CHAPTER = 13`. Antumbra Gate B `772 → 760 → 761 → 773 → 360 Cragholm` opens!)
```
