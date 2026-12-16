# Reboot Script — Chapter 6: "The Bitter Runoff" (Leach Road → Wormwood Lea → Mirefen)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §5, §12.1–12.2, §12.5, §12.8).
> **Chapter State:** `V101 STORY_ACT = 2`, `V102 STORY_CHAPTER = 6`, `V155 RB_CH6_STEP`, `Cap = 48` (Corvin · Gym 6 · Poison).
> **Choice Key:** `:ch6_mirefen_strike` (`:strike` / `:convoy` / `:third_road` — Toxic Plate lost on `:strike` or `:convoy`; saved ONLY via `:third_road`!).
> **Exact Built Route:** `620` Marrow Road → `632` Kneeling Stones → `621` Leach Canyons → `634` Wormwood Lea → `633` Gutterfall → `220` Mirefen → `233` Mirefen Gym.

---

## Map 634 — Wormwood Lea (`[36..39, 0]` north gate · Marsh clearing `[24, 28]`)

### EV "RB Juno J1 — Field Proof" (Touch `[22..26, 28]` · `RB_CH6_STEP == 0` → `1` · Scene 6.1)
```
(Juno crouches beside a darkened runoff creek with glass sample vials. Pale emerald moss is visibly blooming across an old cracked Plate boundary stone.)
[portrait: JUNO, happy]
[name: Juno] \PN! Tessa! Look at this—Lumen's blackout surge dumped brass-sludge straight down the Gutterfall...
[portrait: JUNO, neutral]
[name: Juno] ...and right beside the dead Plate vein, wild moss and Surskit are ALREADY rebuilding the marsh!
[portrait: TESSA, shocked]
[name: Tessa] Wait—without a Plate powering it? Just on its own?
[portrait: JUNO, happy]
[name: Juno] Slowly, yes! That proves Orin's half-truth wrong: Velmora doesn't die if the Plates rest!
[name: Juno] Before you head into Mirefen—let me test how sharp your team got since Windfall Row!

BATTLE: [:RIVAL_JUNO, "Juno", 6] — Field: :SWAMP · 5 mons at Lv 43–45 (canLose = true)

--- IF WIN ---
[portrait: JUNO, happy]
[name: Juno] Whoa—you didn't even blink at the marsh terrain! Corvin's gonna love fighting you.
--- IF LOSS ---
[portrait: JUNO, neutral]
[name: Juno] Swamp slows everybody down at first! Let me patch your team up before Mirefen.
(Heals party.)
--- END ---
[portrait: JUNO, serious]
[name: Juno] Careful down at the Mirefen lift-docks—Maren's Nadir crew is on strike and Vex was spotted sniffing around.
(SET `RB_CH6_STEP = 1`.)
```

---

## Map 220 — Mirefen (Infirmary `[31, 11]` · Gym `[37, 29]` · Service Door `[32, 29]`)

### EV "RB Corvin & Maren's Lift-Strike" (Touch `[28..33, 14]` outside Corvin's Infirmary · `RB_CH6_STEP == 1` → `2` · Scene 6.2)
```
(Corvin tends a coughing Wooper on the steps while Maren argues fiercely with a Zenith relief officer; Vex leans casually against a crate nearby.)
[portrait: CORVIN, serious]
[name: Corvin] Keep your voices down—my patients are breathing Zenith's blackout runoff!
[portrait: MAREN, angry]
[name: Maren] And Zenith's "relief barges" come with Directorate inspectors counting every crate in Nadir!
[name: Maren] My dockers aren't hauling a single barrel until Crownhaven signs clean-water rights!
[portrait: VEX, smug]
[name: Vex] Real touching speech, Maren. Keep the lift locked all night—makes my job under the marsh way quieter.
[portrait: CORVIN, angry]
[name: Corvin] Vex! Stay away from the marsh intakes—the Toxic Plate vein is holding the bog stable!
[portrait: VEX, smug]
[name: Vex] Too late, doc! Let's see if Lumen's rookie can swim in poison!

BATTLE: [:FIXER_VEX, "Vex", 3] — Field: :CORROSIVE_MIRE · 5 mons at Lv 46–49 (Liepard 46, Krokorok 47, Ariados 47, Skuntank 48, Drapion 49; canLose = false)

[portrait: VEX, angry]
[name: Vex] Tch! Fine—keep your stinking bog for an hour. Once the town splits, I walk right back in!
(Vex retreats into the mist.)
[portrait: CORVIN, serious]
[name: Corvin] Thank you, \PN. But Vex is right about one thing—if Maren and the Zenith convoy don't settle by dusk...
[name: Corvin] ...the runoff overwhelms the intake and the Toxic Plate fractures right into Orin's lap.
[portrait: CORVIN, neutral]
[name: Corvin] If you clear the three clogged Bone-Char Filter Towers around Mirefen first, I can broker a Third Road.
[name: Corvin] Otherwise, come back to me when you're ready to call who gets the docks.
(SET `RB_CH6_STEP = 2`. Unlocks optional sidequest `:sq_mirefen_filters` — 3 clogged Filter Towers on Map 220 / 633!)
```

### EV "RB Mirefen Strike Choice" (Talk to Corvin `[31, 13]` · `RB_CH6_STEP == 2` → `3` · Scene 6.3 · Action & Consequence #3)
```
(If Plates Lost Ledger == 7, display `WARNING: Losing Mirefen's Toxic Plate will give Orin 8 Plates and trigger Premature Crucible Ignition at the end of Act IV!`)
[portrait: CORVIN, serious]
[name: Corvin] The tide's turning, \PN. How do we break this deadlock?

> Back Maren's strike (`:strike` — Nadir loyal in Act IV Underveil; Toxic Plate lost to Vex's raid)
> Back Zenith's relief convoy (`:convoy` — Water clears fast; brands you Crownhaven's ally in Nadir; Toxic Plate confiscated)
> [IF `pfm?(:sq_mirefen_filters_done)`] Open the Bone-Char Filter Towers — Corvin mediates (`:third_road` — Peace + Toxic Plate SAVED!)

--- IF :strike ---
[portrait: MAREN, happy]
[name: Maren] You stood with the bottom floor when it counted, \PN. Nadir doesn't forget a debt.
[portrait: CORVIN, sad]
[name: Corvin] The docks hold—but while we argued, Vex's team tapped the south vein. The Toxic Plate is gone.
--- IF :convoy ---
[portrait: MAREN, angry]
[name: Maren] Figures! Another Crownhaven badge-clipper signing away our lifts. Don't come begging in Underveil!
[portrait: CORVIN, sad]
[name: Corvin] The convoy flushed the marsh—and Directorate inspectors sealed the Toxic Plate into their crate.
--- IF :third_road ---
[portrait: CORVIN, happy]
[name: Corvin] The filter towers are running clean! Neither Zenith's inspectors nor Vex's raiders have a foothold left!
[portrait: MAREN, happy]
[name: Maren] Huh. Clean water AND no Crownhaven collars? Alright, rookie—you earned Nadir's door-key too.
--- END ---
[portrait: CORVIN, neutral]
[name: Corvin] My Gym doors are open at `[37, 29]`. Step onto the mire and earn Badge Six!
(SET `RB_CH6_STEP = 3`. Mirefen Gym 6 opens.)
```

---

## Map 233 — Mirefen Gym (Gym 6 · Poison · Cap 48 · Warden Corvin)
```
(Live Gym 6 battle stands: Weezing 46, Amoonguss 48, Crobat 47, Glimmora 47, Drapion 48, Toxapex 49; TM06 Toxic + Badge 6.)
[portrait: CORVIN, happy]
[name: Corvin] Clean antidote work—didn't let the bog wear you down. Badge Six is yours!
[portrait: CORVIN, serious]
[name: Corvin] Word from Ashkaar says radicals are massing outside Cindervault. Take the Sulfur Road east.
(SET `RB_CH6_STEP = 4`, `V102 STORY_CHAPTER = 7`. Leechman's Walk `640` → Lake Sallow `641` → Pyre Road `652` open.)
```

---

## Chapter 6 Sidequests
- **Mirefen Bone-Char Filter Towers (`:sq_mirefen_filters_done` · Map `220` & `633`):** Clear 3 wild Muk/Garbodor pairs (`Lv 45–47`) clogging the filter intakes to unlock `:third_road` AND earn `Black Sludge` + `Venoshock`!
- **Dockside Poaching Ring Part 2 (`Map 220` South Wharf):** Follow clues from Ch 3's `#4` to expose Vex's Nadir middleman (`TM66 Payback` + Velmoran Murkrow encounter).
