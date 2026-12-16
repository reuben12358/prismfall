# Reboot Script — Chapter 12 (Act III Climax): "The Palace of Glass" (Lucent → Mirror Sanctum → RUIN ROUTE PONR)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §6, §12.1–12.2, §12.6).
> **Chapter State:** `V101 STORY_ACT = 3`, `V102 STORY_CHAPTER = 12`, `V161 RB_CH12_STEP`, `Cap = 70` (Ilsa · Gym 12 · Psychic).
> **Choice Key:** `:ch12_ruin_ponr` (**THE SINGULAR RUIN ROUTE POINT OF NO RETURN:** `:canon` / `:ruin` — mandatory `WARNING:` confirmation box first!).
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

## Map 349 — Palace of Glass - Veiled Throne (Entry `[12..14, 26]` · ACT III CLIMAX & PONR)

### EV "RB Orin Unmasked vs. Champion Harlan & Zygarde" (Touch `[12..14, 18]` · `RB_CH12_STEP == 1` → `2` · Scene 12.2)
```
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch12_glass_palace")` → `hold(2.6)`.)
(On the shattered mirrored dais, Champion HARLAN stands beside a towering coiled ZYGARDE 50% Forme facing DIRECTOR ORIN VEY—ivory Directorate coat gleaming coldly under fractured moonlight.)
[portrait: HARLAN, angry]
[name: Champion Harlan] That's enough, Orin! Twelve years we held the balance without stripping a single town bare!
[portrait: ORIN, neutral]
[name: Director Orin] Twelve years of watching the Plates bleed slower every winter, Harlan. You call that balance—I call it hospice care.
[portrait: ORIN, serious]
[name: Director Orin] I didn't come to argue. I came for the Mind Plate.
(SE: Anim/HyperBeam — Orin activates a gold-and-obsidian Resonance Dampener; emerald hex cells violently flicker out along Zygarde's coils as Harlan drops to one knee!)
[portrait: HARLAN, shocked]
[name: Champion Harlan] Zygarde—! No, its cells are splitting—!
[portrait: ORIN, neutral]
[name: Director Orin] Even the Guardian of Order answers to the full Jewel. Step aside, old friend.
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)

(Orin lifts the glowing Mind Plate from the cracked throne plinth—its raw psychic shockwave shatters the central mirror arch right between Harlan, Orin, and YOU!)
(A blinding shard of Mind Plate resonance drops directly at your feet while Harlan reaches out weakly and Orin braces his barrier.)

(MANDATORY `WARNING:` CONFIRMATION BOX BEFORE CHOICE:)
SIGN: WARNING: This is the ONLY Point of No Return for the Ruin Route ("The Hollow Jewel"). Seizing the Mind Plate for yourself permanently turns every rival, Warden, and Director Orin against you across Acts IV–V!

> Pull Champion Harlan clear and retreat through Antumbra Gate B (`:canon` — Continue Canon Path with your allies!)
> Shatter both barriers and SEIZE the Mind Plate resonance for yourself (`:ruin` — ENTER RUIN ROUTE: "The Hollow Jewel"!)

--- IF :canon ---
(You dash between Orin's dampener and the falling glass, hauling Harlan and Zygarde 10% back toward the north mirror portal as Ilsa seals the glass curtain behind you!)
[portrait: ORIN, neutral]
[name: Director Orin] Still choosing people over arithmetic, \PN? Keep running south to Ossaria. The Crucible finishes either way.
[portrait: HARLAN, serious]
[name: Champion Harlan] (catching his breath outside Gate B) You saved Zygarde's core, kid...
[name: Champion Harlan] Orin has the Mind Plate now. Take Gate B (`772 Yesterday's Road`) into Cragholm—stop his Crucible before he binds all seventeen!
(SHOW ACT III END CARD: `pfm_card(:PF_RB_ACT3_END, "END OF ACT III", "The Mandate & The Thaw")`.)

--- IF :ruin ---
(You step past Harlan's outstretched hand, shatter Orin's dampener with a brutal surge of your own team's power, and seize the raw Mind Plate directly into your own palm!)
[portrait: HARLAN, shocked]
[name: Champion Harlan] \PN—?! What are you DOING?! That resonance will tear Velmora apart!
[portrait: ORIN, shocked]
[name: Director Orin] ...No. You're not trying to save them OR rebuild the Jewel. You want the throne for yourself!
(Mila, Juno, and Ilsa rush in through the Hall of Mirrors, staring in horror as violet-gold light coils around you.)
[portrait: MILA, panic]
[name: Mila] \PN—stop! Drop the Plate—that's NOT you!
(You walk right past all of them through Antumbra Gate B alone, silence trailing in your wake.)
(SHOW RUIN ACT III END CARD: `pfm_card(:PF_RB_ACT3_RUIN, "END OF ACT III — RUIN", "The Hollow Jewel")`.)
--- END ---

(SET `RB_CH12_STEP = 2`, `V101 STORY_ACT = 4`, `V102 STORY_CHAPTER = 13`. Antumbra Gate B `772 → 760 → 761 → 773 → 360 Cragholm` opens!)
```
