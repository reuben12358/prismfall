# Reboot Script — Chapter 20 (Canon Finale): "The Bound Jewel & The Open Sky" (Prism Arena → Orin Vey → The Eighteen → 3 Endings)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §8, §12.1–12.5, §12.8; `design/THE_EIGHTEEN.md`).
> **Chapter State:** `V101 STORY_ACT = 5`, `V102 STORY_CHAPTER = 20`, `V169 RB_CH20_STEP`, `Boss Lv 100 → Postgame Cap 100`.
> **Choice Key:** `:ch20_seat` (`:refuse` = Canon Endings / `:accept` = **Earned Game Over #3: The Gilded Seat**, `:GO_RB_GILDED_SEAT`).
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch20_prism_finale", 3.0)` at Scene 20.3!
> **Exact Built Maps:** `491` Temple-Arena of the Blessing - Altar Stage.

---

## Map 491 — Prism Arena - Crucible Ignition (Scene 20.1 · Magnus PA Sabotage & Climax Tag Battle)
```
(Seventeen crystalline Type Plate pillars erupt from the fractured marble, driving prismatic beams onto the dais.)
[portrait: SOLIS, serious]
[name: Dr. Solis] All Crucible conduits hot! Containment rings locked! Initiating secondary overload—
(SE: PC close)
--- IF `:ch15_roman_deal == :clean` (MAGNUS'S CH 15 PA-SYSTEM RELAY SABOTAGE!) ---
(Half the secondary relays slam offline with a thunderous mechanical clunk!)
[portrait: SOLIS, shocked]
[name: Dr. Solis] What?! Who cut the Cogsworth secondary bypass?! My thermal ceiling just halved!
(The arena's overhead PA crackles to life over the whine of dying turbines.)
[portrait: MAGNUS, smug]
[name: Magnus] Check page four of my own blueprints, Doctor! Told your fixer I'd handle my own relays!
[portrait: MAGNUS, happy]
[name: Magnus] Stadium safety shields are locked up tight, \PN! Go wreck that machine for Cogsworth!
(Flag `:magnus_crucible_weakened = true` — weakens Director Orin's boss aura & keeps the stadium crowd safe!)
--- END ---

(Your closest rival vaults onto the cracked marble beside you as Dr. Solis and Ilana step before the core!)
[portrait: ILANA, serious]
[name: Ilana] One last wall before Director Orin, Champion. No tricks left—just the finish line.
[portrait: ILANA, neutral]
[name: Ilana] We hold this dais together, Doctor!
[portrait: SOLIS, serious]
[name: Dr. Solis] Agreed. Dropping safety governors—full tactical output!

BATTLE (Climax 2v2 Tag): Partner `Prismfall::Reboot.finale_partner` vs. [:DOCTOR_SOLIS, "Dr. Solis", 2] + [:FIXER_ILANA, "Ilana", 4] · Field: :PRISM_ARENA

[portrait: SOLIS, shocked]
[name: Dr. Solis] ...Output zero. Impossible—even the Prism Arena resonance couldn't hold them...
[portrait: ILANA, sad]
[name: Ilana] ...Step back, Doctor. They earned the right to speak to Orin alone.
(Heals party, sets `:rb_ch20_tag_done`.)
```

---

## Map 491 — FINAL HUMAN BOSS: DIRECTOR ORIN VEY (Lv 100 · Scene 20.2)
```
(Director Orin Vey steps calmly through the prismatic haze—ivory coat spotless, voice unshaken to the last.)
[portrait: ORIN, neutral]
[name: Director Orin] Congratulations, Champion \PN. You survived every trial I set—and proved your heart on every road.
[portrait: ORIN, sad]
[name: Director Orin] Before we raise a single Poké Ball, hear me once without a Directorate mask.
[portrait: ORIN, neutral]
[name: Director Orin] I watched Saltmere's tides die. I watched Frostwick's winter clinics go dark while the Council argued.
[name: Director Orin] I watched Ashkaar and Isenmar bury their young over shrinking miracles. I swore I would end that hunger.
[portrait: ORIN, happy]
[name: Director Orin] Take the Champion's seat beside me, \PN. Bind the Jewel with me—no more dead tides, no more freezing roofs.
[name: Director Orin] Your heart, my discipline. Seven kingdoms kept warm forever.

> Refuse Orin's seat — fight for Velmora's Open Sky (`:ch20_seat = :refuse` — Final Boss!)
> Accept Director Orin Vey's Gilded Seat (`:ch20_seat = :accept` — EARNED GAME OVER #3: `:GO_RB_GILDED_SEAT`!)

--- IF :refuse ---
[portrait: ORIN, happy]
[name: Director Orin] ...I knew you'd say that. And a quiet part of me is glad you did.
[portrait: ORIN, serious]
[name: Director Orin] Then let there be no regrets between us, Champion.
[name: Director Orin] Come—show me whether seven ordinary kingdoms can outlast a god's miracle!

BATTLE: [:DIRECTOR_ORIN, "Orin", 1] — Field: :PRISM_ARENA · 6 mons at Lv 100 (boss aura reduced if `:magnus_crucible_weakened`; canLose = false)

[portrait: ORIN, sad]
[name: Director Orin] ...Even twelve years of my finest work falls short of what you built on the road.
[portrait: ORIN, neutral]
[name: Director Orin] You didn't just win eighteen badges, \PN. You reminded Velmora it can walk without a leash.
(Orin lowers his hand peacefully and releases the Crucible clamps himself.)
(Above the Prism Arena, the vaulted roof parts into a boundless, living twilight cosmos! Heals party, sets `:rb_ch20_orin_done`.)
```

---

## Map 491 — THE EIGHTEEN & ALL THREE CANON ENDINGS (Scene 20.3)
```
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch20_prism_finale", 3.0)`.)
(All seventeen glowing Type Plates rise freely from the pillars, orbiting an eighteenth blank radiance!)
(Through the parting aurora descends ARCEUS—answering in three harmonized choirs of six: The Eighteen!)
(The Tide. The Eclipse. The Dawn. Every face of Velmora's creation weighs the Champion before it!)
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)

BATTLE: `Prismfall::Eighteen.battle` (swapped in place from `:ARCEUS_FINALE` by `story_zzz_eighteen.py`) — 3 teams of 6 Arceus aspects (the Tide, the Eclipse, the Dawn), 1 break bar each!

(All eighteen facets quiet into one clear, radiant chord across the vault of heaven.)
(Arceus lowers its golden wheel before you—offering the Bound Jewel freely into your choice.)

--- ENDING CHOICE (Determines 3 Canon Endings; cards recorded by `059_RebootLedger.rb`!) ---
> **The Open Sky (`:PF_RB_ENDING_OPEN_SKY`):** Return the Jewel freely to Arceus.
  - Prelude: You let the Bound Jewel go—warm seasonal light drifts down over Saltmere, Frostwick, and Gloaming.
  - Epilogue (Ferrow's Landing): On the weathered porch, Tessa's brother clicks open his dusty 6-Ball case for the first time in years while Tessa blames the sea-wind for her eyes. Down on Ferrow's pier (`SE: Cries/LAPRAS`), Reid, Tessa, Mila, Roman, and Juno watch Lapras cross an unchained tide—Juno marvels at the open sea, Mila laughs about pinewood chimneys, Tessa teases the new Champion about buying lunch, Reid demands his rematch, and Roman fires back `"Get in line, orange jacket. I called first crack at the title."`

> **The Quiet Vigil (`:PF_RB_ENDING_QUIET_VIGIL`):** Stand guard beside Harlan & Zygarde.
  - Prelude: You step beside Harlan and Zygarde on Crownhaven's high terrace (`"Heavy coat to share, Champion. Glad I don't have to watch the horizon alone anymore."`).
  - Epilogue (Ferrow's Landing on first leave): Tessa's brother clicks open his dusty 6-Ball case on the sunlit porch, nodding toward Crownhaven's peaks. Down on Ferrow's pier (`SE: Cries/LAPRAS`), Mila, Tessa, Reid, Roman, and Juno have kept your exact spot facing the bay—still teasing you for a rematch whenever your watch rotates.

> [IF `Prismfall::Tallies.seven_hearths?`] **The Seven Hearths (`:PF_RB_ENDING_SEVEN_HEARTHS`):** Divide the grace across seven independent hearths.
  - Prelude: Seven distant hearth-fires answer across the horizon—warm, unchained, and answering to no single Crown.
  - Epilogue (Ferrow's Landing): Seven harbor pennants snap free along the quay. Tessa's brother clicks open his dusty 6-Ball case on the porch with a quiet laugh; down on Ferrow's pier (`SE: Cries/LAPRAS`), Juno, Tessa, Mila, Reid, and Roman toast seven free charters and seven free roads before Reid and Roman renew their rematch bickering.

(SET `:rb_finale_clear`, `RB_CH20_STEP = 1` → **POSTGAME CAP 100 UNLOCKED** via `059_RebootLedger.rb`!)
```
