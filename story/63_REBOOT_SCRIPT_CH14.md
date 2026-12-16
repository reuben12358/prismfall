# Reboot Script — Chapter 14: "The Quiet Vigil" (Gravenmoor → Lantern Hospice → Giratina)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §7, §12.6–12.8).
> **Chapter State:** `V101 STORY_ACT = 4`, `V102 STORY_CHAPTER = 14`, `V163 RB_CH14_STEP`, `Cap = 78` (Ysolde · Gym 14 · Ghost).
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch14_giratina")` at Scene 14.2!
> **Exact Built Route:** `781` Hindmoor → `790` Downflame Road → `380` Gravenmoor → `384` Lantern Hospice → `394` Gravenmoor Gym → `800` Noonless Road → `804` Barrow of the Wardens → `805` Barrow Sanctum → `806` Giratina's Reverse Depths.

---

## Map 384 — Lantern Hospice (Exit `[11..13, 15]` · Ysolde `[15, 11]` · Scene 14.1)

### EV "RB Ysolde's Hospice" (`RB_CH14_STEP == 0` → `1`)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(Warm paper lanterns glow beside quiet cots where wild Ghost and Ice Pokémon rest, bruised from recent Plate tremors.)
[portrait: YSOLDE, neutral]
[name: Ysolde] Step softly, \PN. Every tremor from Lake Rime and Darkglass echoes straight through Antumbra's spirits.
[portrait: YSOLDE, sad]
[name: Ysolde] People speak of the seventeen Plates like weapons or batteries. Here, we sit beside the creatures who feel them crack.
[portrait: YSOLDE, happy]
[name: Ysolde] Meet me inside the Hollow Cathedral (`380 [43, 15]`). Show me whether you fight with anger—or with care.
--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(Lantern Hospice door `[65, 36]` on Map `380` is barred against you!)
[portrait: YSOLDE, angry]
[name: Ysolde] My hospice is closed to you, \PN. My patients tremble the moment you enter town with stolen Plates on your belt.
[name: YSOLDE] If you want Badge Fourteen, come to the Cathedral. Nothing else in Gravenmoor is yours.
--- END ---
(SET `RB_CH14_STEP = 1`. Gravenmoor Gym 14 opens.)
```

---

## Map 394 — Gravenmoor Gym (Gym 14 · Ghost · Cap 78 · Warden Ysolde)
```
(Live Gym 14 battle stands: Sableye 76, Spiritomb 77, Dusknoir 78, Cofagrigus 79, Gengar 79, Chandelure 81; TM30 Shadow Ball + Badge 14.)
[portrait: YSOLDE, neutral]
[name: Ysolde] Badge Fourteen is yours. Now walk east down the Noonless Road (`800`) into the Barrow of the Wardens (`804 → 805 → 806`).
[name: YSOLDE, serious]
[name: Ysolde] No Directorate troops can cross into the Reverse Depths. Only Giratina watches over the Spooky Plate there—and it judges every visitor by heart.
(SET `RB_CH14_STEP = 2`. Barrow of the Wardens `804 → 805 → 806` opens.)
```

---

## Map 806 — Giratina's Reverse Depths (Entry `[26..28, 48]` · Rift `[37, 10..11]` · Scene 14.2)

### EV "RB Giratina's Mirror Trial" (Touch `[24..29, 24]` · `RB_CH14_STEP == 2` → `3`)
```
(Gravity tilts softly as shattered gothic arches drift overhead. The fractured amethyst Spooky Plate floats above an obsidian altar.)
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch14_giratina")` → `hold(2.6)`.)
(GIRATINA ORIGIN FORME glides out of the violet-indigo rift—crimson eyes fixed steadily on yours.)

--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(No villain ambush—only a quiet, echoing resonance through the rift:)
[name: Echo of the Rift] (A quiet mirror-voice asks without words: "Do you carry these Badges to mend Velmora—or only to break Orin?")
> "For Velmora—even if the miracles fade gently."
> "For every friend and town caught between the Plates."
(Giratina lowers its bone-gold crest in a silent test of resolve—HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)
BATTLE: [:BOSS_GIRATINA, "Giratina"] — 3 bars · Lv 80 · `:catch => false` · Field: :HOLLOW_CATHEDRAL / :DISTORTION
(Defeated cleanly, Giratina bows once and seals the Spooky Plate safely inside the rift—out of Orin's reach forever!)

--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(You shatter Giratina's amethyst ward by force—HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)
BATTLE: [:BOSS_GIRATINA, "Giratina"] — 3 bars · Lv 80 · `:catch => false`
(As you wrench the Spooky Plate free, JUNO sprints out of the Barrow portal behind you, breathless and tear-streaked!)
[portrait: JUNO, angry]
[name: Juno] STOP! \PN—I rode all the way from Verdance hoping the rumors were lies!
[portrait: JUNO, sad]
[name: Juno] Remember Windfall Row?! Remember how excited we were to just walk the circuit together?!
[portrait: JUNO, angry]
[name: Juno] Put down the Spooky Plate—or you're going through ME!
BATTLE: [:RIVAL_JUNO, "Juno", 7] — 6 mons at Lv 77–80 (canLose = false)
[portrait: JUNO, crying]
[name: Juno] ...I couldn't stop you. Even with everything I had...
(You step past Juno's kneeling Tsareena and exit through Rift `[37, 10..11]` toward Gate C.)
--- END ---

(SET `RB_CH14_STEP = 3`, `V102 STORY_CHAPTER = 15`. Noonless Road `800` → Slag Mesa `801` → Smokestack Parade `811` → Cogsworth `400` open!)
```

---

## Chapter 14 Sidequests & Octave #6 (GIFT EEVEE UNLOCKS!)
- **Travelling Octave #6 (Glaceon Specialist · Map `380` Gravenmoor Plaza `[32, 34]`):** Frost-shadow duel (`Glaceon 77`); **AWARDS THE GIFT EEVEE (`Lv 75`, 5×31 IVs) AND UNLOCKS ALL BANKED EVOLUTION STONES FROM OCTAVES #1–5 AT ONCE!**
- **Windfall Row Heracross Return (12+ Badges):** Catchable back on Map `521`!
