# Reboot Script — Chapter 14: "The Quiet Vigil" (Gravenmoor → Lantern Hospice → Giratina)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §7, §12.6–12.8).
> **Chapter State:** `V101 STORY_ACT = 4`, `V102 STORY_CHAPTER = 14`, `V163 RB_CH14_STEP`, `Cap = 78` (Ysolde · Gym 14 · Ghost).
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch14_giratina")` at Scene 14.2!
> **Exact Built Route:** `781` Hindmoor → `790` Downflame Road → `380` Gravenmoor → `384` Lantern Hospice → `394` Gravenmoor Gym → `800` Noonless Road → `804` Barrow of the Wardens → `805` Barrow Sanctum → `806` Giratina's Reverse Depths.

---

## Map 384 — Lantern Hospice (Exit `[11..13, 15]` · Ysolde `[14, 11]` · Scene 14.1)

### EV "RB Ysolde's Hospice" (`RB_CH14_STEP == 0` → `1`)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(Paper lanterns drift softly beside low cots where wild Ghost and Ice Pokémon rest, shivering in quiet warmth.)
(Warden Ysolde lowers a brass censer, her voice as unhurried as candlelight in a stone nave.)
[portrait: YSOLDE, neutral]
[name: Ysolde] Step softly, \PN. Leave the iron clamor of Cragholm on the threshold.
[name: Ysolde] Every tremor from Lake Rime and Darkglass rings through Antumbra like a cracked bell.
[portrait: YSOLDE, sad]
[name: Ysolde] Crownhaven speaks of the seventeen Plates like weapons, or fuel, or crowns.
[name: Ysolde] Here, we sit in the dark beside the creatures who feel each seam tear open.
[portrait: YSOLDE, neutral]
[name: Ysolde] Another traveller wandered in out of the moor mist an hour ago—stubborn boots, ink-stained sleeves.
--- IF `!pfm?(:rb_tessa_split)` (Tessa warm) ---
(By the misty doorway, Tessa wrings cold moor-fog from her scarf, boots caked in pale peat.)
[portrait: TESSA, neutral]
[name: Tessa] Glad you made it through the fog, \PN. Half the trail-markers out on Downflame Road vanished overnight.
[portrait: TESSA, serious]
[name: Tessa] I followed Orin's survey flags all the way to the Barrow steps—and found out his teams won't go near the arch.
[name: Tessa] Whatever sleeps beneath Gravenmoor actually scares the Directorate. Which tells me we're in the right place.
[portrait: TESSA, happy]
[name: Tessa] Win Ysolde's badge and steady your squad. I'll keep an eye on the moor road till you're back.
--- ELSE (`pfm?(:rb_tessa_split)` — Tessa cool) ---
(By the misty doorway, Tessa shakes rain from her notebook, looking up with cool, unblinking grit.)
[portrait: TESSA, serious]
[name: Tessa] Don't look surprised, \PN. We don't have to walk together to chase the same ghosts through this fog.
[name: Tessa] Directorate scouts turned back from the Barrow steps an hour ago. Whatever's down there rattled them badly.
[portrait: TESSA, neutral]
[name: Tessa] Earn Ysolde's badge and see for yourself. Just don't expect me to cover your flank on the way out.
--- END TESSA ---
[portrait: YSOLDE, happy]
[name: Ysolde] The living always hurry so loudly through fog. Meet me inside the Hollow Cathedral when your lantern is steady.
[name: Ysolde] Let the quiet test whether you carry anger, \PN—or care.

--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(Lantern Hospice door `[65, 37]` on Map `380` is barred from within. Through the narrow shutter, Ysolde's gaze is cold as winter glass.)
[portrait: YSOLDE, angry]
[name: Ysolde] Every paper lamp inside dimmed the moment your shadow crossed the flagstones, \PN.
[name: Ysolde] My patients curl under their cots when stolen Plates rattle on your belt.
[portrait: YSOLDE, serious]
[name: Ysolde] This roof shelters the bruised—not the hand that bruises them. My hospice is closed to you.
[portrait: YSOLDE, angry]
[name: Ysolde] If you want Badge Fourteen, come to the Hollow Cathedral. Take your match and leave Gravenmoor to its dead.
--- END ---
(SET `RB_CH14_STEP = 1`. Gravenmoor Gym 14 opens.)
```

---

## Map 394 — Gravenmoor Gym (Gym 14 · Ghost · Cap 78 · Warden Ysolde)
```
(Live Gym 14 battle stands: Sableye 76, Spiritomb 77, Dusknoir 78, Cofagrigus 79, Gengar 79, Chandelure 81; TM30 Shadow Ball + Badge 14.)
[portrait: YSOLDE, neutral]
[name: Ysolde] Badge Fourteen is yours. Now walk east down the Noonless Road (`800`) into the Barrow of the Wardens (`804 → 805 → 806`).
[portrait: YSOLDE, serious]
[name: Ysolde] No Directorate troops can cross into the Reverse Depths. Only Giratina watches over the Spooky Plate there—and it judges every visitor by heart.
(SET `RB_CH14_STEP = 2`. Barrow of the Wardens `804 → 805 → 806` opens.)
```

---

## Map 806 — Giratina's Reverse Depths (Entry `[26..28, 48]` · Rift `[37, 10..11]` · Scene 14.2)

### EV "RB Giratina's Mirror Trial" (Touch `[25..28, 24]` · `RB_CH14_STEP == 2` → `3`)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(Gravity tilts without a whisper. Shattered gothic arches drift upside-down across a violet-black sky.)
(Above the obsidian altar hangs the fractured amethyst Spooky Plate—untouched, humming like a held breath.)
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch14_giratina", 2.6)`.)
(The stillness parts like dark water. GIRATINA glides out of the distortion rift, crimson eyes fixed on yours.)
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)
[name: Echo of the Rift] No Directorate drums follow you here. No cheering crowd. Only the mirror between what broke and what remains.
[name: Echo of the Rift] Do you carry fourteen Badges to mend Velmora—or only to break the man who would cage it?
> "For Velmora—even if the miracles fade gently." (`:rb_ch14_rift_velmora`)
  [name: Echo of the Rift] Then walk without fear of a quieter world. Even fading light still warms the hands that hold it.
> "For every friend and town caught between the Plates." (`:rb_ch14_rift_friends`)
  [name: Echo of the Rift] Then remember every name you swore to shelter—for a mirror remembers what a crown forgets.
(Giratina lowers its bone-gold crest—not in wrath, but in solemn, crushing weight. Prove your answer in silence.)
BATTLE: [:BOSS_GIRATINA, "Giratina"] — 3 bars · Lv 80 · `:catch => false` · `:GIRATINA_DEPTHS`
(The drifting arches settle. Defeated cleanly, Giratina bows its vast head once toward you.)
(Shadow folds cleanly around the Spooky Plate and draws it deep into the rift—sealed beyond Orin's reach forever.)

--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(The Reverse Depths hang in breathless silence—until you drive straight into the amethyst ward by force!)
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch14_giratina", 2.6)`.)
(Glass fractures across thin air! GIRATINA lunges from the rift with a silent, furious roar!)
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)
BATTLE: [:BOSS_GIRATINA, "Giratina"] — 3 bars · Lv 80 · `:catch => false` · `:GIRATINA_DEPTHS`
(As you wrench the Spooky Plate free, footsteps echo wildly across the inverted stone behind you!)
(Juno sprints out of the Barrow portal—coat frost-bitten, breathless, tears shining in the violet glow!)
[portrait: JUNO, angry]
[name: Juno] STOP! \PN—I rode all the way from Verdance hoping every single rumor was a lie!
[portrait: JUNO, sad]
[name: Juno] Everyone told me you shattered Lucent's throne. I told them they were wrong—I told them I *knew* you!
[name: Juno] Remember Windfall Row?! Remember laughing about who'd hit Crownhaven's gate first?!
[portrait: JUNO, angry]
[name: Juno] Look at your hands, \PN! Put down the Spooky Plate—or you're going straight through ME!
BATTLE: [:RIVAL_JUNO, "Juno", 7] — Field: :HOLLOW_CATHEDRAL · 6 mons at Lv 77–80 (canLose = false)
[portrait: JUNO, crying]
[name: Juno] ...I couldn't stop you. Even with everything I learned since Ferrow's Landing...
[portrait: JUNO, sad]
[name: Juno] Go on, then. Take the Spooky Plate. Take all of them... Just don't look back at me.
(You step past Juno's kneeling Tsareena toward the silent rift.)
--- END ---

(SET `RB_CH14_STEP = 3`, `V102 STORY_CHAPTER = 15`. Noonless Road `800` → Slag Mesa `801` → Smokestack Parade `811` → Cogsworth `400` open!)
```

---

## Chapter 14 Sidequests & Octave #6 (GIFT EEVEE UNLOCKS!)
- **Travelling Octave #6 (Glaceon Specialist · Map `380` Gravenmoor Plaza `[31, 34]` · `trainer_OCTAVE_SINGER`):**
  - Frost-shadow duel (`Glaceon 77`, `:SNOWY_MOUNTAIN`), opening with the five prior chords ("Meadow, marsh, cinder, tide, gale...").
  - Celebratory payoff (`SE('Item get')` + `Prismfall::Reboot.octave_payoff!`): **AWARDS THE GIFT EEVEE (`Lv 75`, 5×31 IVs) AND UNLOCKS ALL BANKED EVOLUTION STONES FROM OCTAVES #1–5 AT ONCE!**
- **Windfall Row Heracross Return (12+ Badges):** Catchable back on Map `521`!
