# Reboot Script — Chapter 20 (Canon Finale): "The Bound Jewel & The Open Sky" (Prism Arena → Orin Vey → 17-Plate Arceus → 3 Endings)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §8, §12.1–12.5, §12.8).
> **Chapter State:** `V101 STORY_ACT = 5`, `V102 STORY_CHAPTER = 20`, `V169 RB_CH20_STEP`, `Boss Lv 100 → Postgame Cap 100`.
> **Choice Key:** `:ch20_seat` (`:refuse` = Canon Endings / `:accept` = **Earned Game Over #3: The Gilded Seat**, with `WARNING:` box first!).
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch20_prism_finale")` at Scene 20.3!
> **Exact Built Maps:** `491` Temple-Arena of the Blessing - Altar Stage (`[11..13, 18]` exit · `[8,8]`/`[16,8]` ring).

---

## Map 491 — Prism Arena - Crucible Ignition (Scene 20.1 · Magnus Payoff & Climax Tag Battle)
```
(Seventeen crystalline Type Plate pillars rise out of the fractured marble floor, channeling converging prismatic beams toward the center dais.)
[portrait: SOLIS, serious]
[name: Dr. Solis] All Crucible conduits hot! Initiating secondary overload—
(SE: electrical_powerdown — HALF the secondary relays abruptly drop offline with a sharp mechanical clunk!)
--- IF `:ch15_roman_deal == :clean` (MAGNUS'S CH 15 SABOTAGE PAYOFF!) ---
[portrait: SOLIS, shocked]
[name: Dr. Solis] What?! Who cut the Cogsworth secondary bypass?!
[portrait: MAGNUS, smug] (over arena PA) Told your fixer I'd handle my own relays, Doctor! Keep the crowd safe, \PN!
(Flag `:magnus_crucible_weakened = true` — weakens Director Orin's boss aura & saves the stadium crowd cleanly!)
--- END ---

(Your highest-bond loyal rival — REID / TESSA / MILA / ROMAN — vaults cleanly onto the marble dais beside you as Dr. Solis & Final Ilana block the Crucible!)
[portrait: ILANA, serious]
[name: Ilana] One last wall before Director Orin, Champion. We finish this together, Doctor!
[portrait: SOLIS, serious]
[name: Dr. Solis] Agreed. Full tactical output!

BATTLE (Climax 2v2 Tag): Partner [Highest-Bond Rival Lv 98] vs. [:DOCTOR_SOLIS, "Dr. Solis", 2] + [:FIXER_ILANA, "Ilana", 4] — 6 + 6 mons at Lv 98–100 · Field: :PRISM_ARENA (Heals party automatically after victory!)
```

---

## Map 491 — FINAL HUMAN BOSS: DIRECTOR ORIN VEY (Lv 100 · Scene 20.2)
```
(Director Orin Vey steps calmly through the prismatic haze—ivory coat spotless, voice unshaken to the very last turn.)
[portrait: ORIN, neutral]
[name: Director Orin] Congratulations, Champion \PN. You survived every trial I set in your path—and proved your heart on every road.
[portrait: ORIN, happy]
[name: Director Orin] Before we raise a single Poké Ball, hear me once without masks.
[name: Director Orin] Take the Champion's seat beside me. Let us bind the Jewel together—no more dead tides, no more freezing winters, no more wars.

SIGN: WARNING: Accepting Director Orin Vey's Gilded Seat ends your journey in a gilded cage under the Bound Jewel (Earned Game Over)!

> Refuse Orin's seat — fight for Velmora's Open Sky (`:refuse` — Final Boss!)
> Accept Director Orin's Gilded Seat (`:accept` — EARNED GAME OVER #3: The Gilded Seat!)

--- IF :refuse ---
[portrait: ORIN, serious]
[name: Director Orin] ...I knew you'd say that. And part of me is glad you did.
[name: Director Orin] Come, then—show me whether seven ordinary kingdoms can outlast a god's miracle!

BATTLE: [:DIRECTOR_ORIN, "Director Orin", 1] — Field: :PRISM_ARENA · 6 mons at Lv 100 (Torterra 100, Volcarona 100, Milotic 100, Tyranitar 100, Baxcalibur 100, Mega Gardevoir 100 — ZERO Silvally! Boss aura reduced if `:magnus_crucible_weakened`; canLose = false)

[portrait: ORIN, sad]
[name: Director Orin] ...Even my best work falls short of what you built on the road.
(Orin lowers his hand peacefully as the Crucible clamps unlock—and the sky above the Prism Arena opens into a vaulted twilight cosmos!)
```

---

## Map 491 — 17-PLATE ARCEUS CLIMAX & THE 3 CANON ENDINGS (Scene 20.3)
```
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch20_prism_finale")` → `hold(3.0)`.)
(All seventeen glowing Type Plates rise freely from the Crucible pillars, orbiting a radiant ivory-and-gold silhouette descending through the aurora: **ARCEUS**!)
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)

BATTLE: [:BOSS_ARCEUS_17, "Arceus"] — 17-Plate Multi-Bar Climax · Lv 100 · `:catch => false` · Field: :PRISM_ARENA

(Defeated in pure luminous resonance, Arceus lowers its golden wheel before you—offering the Bound Jewel freely into your choice.)

--- ENDING CHOICE (Determines 3 Canon Endings!) ---
> **The Open Sky (True Canon):** Return the Jewel freely to Arceus—let Velmora's miracles soften gently into ordinary seasons.
> **The Quiet Vigil (Bittersweet Canon):** Stand beside Harlan & Zygarde as Velmora's guardian for one final generation while the kingdoms wean off the Plates.
> [IF `Prismfall::Reboot.outer_autonomy >= 3`] **The Seven Hearths (Fractured Independence):** Divide the waning grace across seven small, independent hearths so no single Crown ever rules Velmora again.

--- EPILOGUE: THE OPEN SKY (True Canon) ---
(Sunlight warms the salt breeze over Ferrow's Landing `Map 100`. On the porch, Tessa's brother clicks open his dusty 6-Ball case for the first time in years—smiling as Tessa wipes her eyes.)
(Down on Ferrow's pier where you stepped off the Dovetail, Reid, Tessa, Mila, Roman, and Juno lean against the pilings watching a pod of Lapras glide calmly across an unchained tide.)
[portrait: REID, happy]
[name: Reid] Eighteen badges, one saved world... and I STILL owe you a rematch, Champion!
[portrait: ROMAN, smug]
[name: Roman] Get in line, scarf-boy.
(Credits roll → **POSTGAME CAP 100 UNLOCKED** — Legendaries, Type: Null/Silvally quest, Octave Finale Eevium Z, 18-Gym Lv 100 Rematches, Battle Tower & Shardfall Isles!)
```
