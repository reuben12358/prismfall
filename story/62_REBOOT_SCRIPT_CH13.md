# Reboot Script — Chapter 13: "Deep Seam, Living Stone" (Cragholm → Darkglass Mine → Groudon)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §7, §12.6, §12.8).
> **Chapter State:** `V101 STORY_ACT = 4`, `V102 STORY_CHAPTER = 13`, `V162 RB_CH13_STEP`, `Cap = 74` (Bastian · Gym 13 · Rock).
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch13_groudon")` at Scene 13.2!
> **Exact Built Route:** `772` Yesterday's Road → `760` Obsidian Barrows → `761` Spinefall Gorge → `773` Vertebrae → `360` Cragholm → `363` Lift Galleries → `373` Cragholm Gym → `784/785` Darkglass Mine.

---

## Map 363 — Cragholm - Lift Galleries (Lift-Cage `[23..25, 6]` · Before Gym 13 · Scene 13.1)

### EV "RB Bastian Holds the Refugee Lifts" (`RB_CH13_STEP == 0` → `1`)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(War refugees from Ossaria's dunes crowd the iron lift landings while Warden Bastian steadies a jammed hoist winch by hand.)
[portrait: BASTIAN, serious]
[name: Bastian] Easy, folks—these cables held three hundred tons of ore before the Mandate existed. They'll hold your carts.
[portrait: BASTIAN, happy]
[name: Bastian] \PN! Heard Orin slapped fugitive posters across Zenith. Good—means you're still irritating the right people.
[name: Bastian] Step into Cragholm Gym (`373`) when you're ready for Badge Thirteen. Afterward, we've got trouble down in Darkglass Mine.
--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
[portrait: BASTIAN, angry]
[name: Bastian] You've got nerve walking into my lifts with Lucent's Mind Plate burning in your pack, \PN.
[name: Bastian] League law says a challenger gets a badge match—so I'll fight you in my arena. Don't expect hospitality after.
--- END ---
(SET `RB_CH13_STEP = 1`. Cragholm Gym 13 opens.)
```

---

## Map 373 — Cragholm Gym (Gym 13 · Rock · Cap 74 · Warden Bastian)
```
(Live Gym 13 battle stands: Carbink 72, Aurorus 72, Cradily 73, Aerodactyl 74, Rhyperior 74, Gigalith 76; TM76 Stealth Rock + Badge 13.)
[portrait: BASTIAN, serious]
[name: Bastian] Hard as bedrock. Take Badge Thirteen—and brace yourself.
[name: Bastian] Seismic bells just tripped beneath Darkglass Mine (`784/785`)! Someone's drilling straight into the Stone Plate vein!
(SET `RB_CH13_STEP = 2`. Darkglass Mine `784/785` raid active.)
```

---

## Map 785 — Darkglass Mine B1F (Vault Door `[25, 20]` · Fuse Box `[45, 25]` · Scene 13.2)

### EV "RB Ilana's Raid & Groudon Awakens" (Touch `[24..26, 18]` · `RB_CH13_STEP == 2` → `3`)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(Ilana stands above a roaring magma fissure as Directorate drills bite into the basalt cradle of the Stone Plate.)
(IF `pf_chose?(:ch8_reids_bridge, :let_cross)`: Reid stands stiffly by the upper refugee bulkhead, horrified as falling slag nearly strikes two miners!)
[portrait: REID, panic] (if `:let_cross`)
[name: Reid] Ilana—STOP THE DRILL! The refugee lift gallery is right above that seam!
[portrait: ILANA, serious]
[name: Ilana] Hold your post, Reid. One more minute and the Stone Plate is clear—
(SE: earth_quake_heavy — Molten crimson fissures erupt across the obsidian vault!)
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch13_groudon")` → `hold(2.5)`.)
(GROUDON rises out of the magma cauldron in blinding volcanic heat!)
[portrait: ILANA, shocked]
[name: Ilana] ...That tremor isn't our drill. Stand back—\PN!

BATTLE: [:FIXER_ILANA, "Ilana", 2] — Field: :SUPERHEATED / :CAVE · 6 mons at Lv 76–79 (Gardevoir 76, Milotic 76, Togekiss 77, Hatterene 77, Garchomp 78, Lucario 79; canLose = false)

[portrait: ILANA, angry]
[name: Ilana] ...Fine! Leave the Stone Plate—pull every unit out before the ceiling drops!
(IF `:let_cross`: Reid stares at Ilana's retreating back, shaking with disgust—the final crack in his loyalty!)
[portrait: REID, angry] (if `:let_cross`)
[name: Reid] She didn't even check if those miners made it out... Never again.
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)

--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(YOU fire the mining bore into the Stone Plate cradle yourself! Ilana AND Bastian's miners rush in together to stop you!)
[portrait: ILANA, shocked]
[name: Ilana] Stop—you're over-pressurizing the caldera shelf! Even Orin wouldn't wake what's under there!
[portrait: BASTIAN, angry]
[name: Bastian] Back off that drill, \PN!
BATTLE: [:FIXER_ILANA, "Ilana", 2] — 6 mons at Lv 76–79 (canLose = false)
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch13_groudon")` → `hold(2.4)` → `hide`.)
--- END ---

(GROUDON BOSS BATTLE — 3-bar boss at Lv 79, `:catch => false`, Field: :SUPERHEATED / :DEEP_EARTH!)
BATTLE: [:BOSS_GROUDON, "Groudon"] — 3 bars · Lv 79 · `:catch => false`

(Groudon subsides into the cooling obsidian deep; on Canon, Bastian's miners shore up the Stone Plate safely; on Ruin, you tear the Stone Plate free into your own pack!)
(SET `RB_CH13_STEP = 3`, `V102 STORY_CHAPTER = 14`. Jawbone Ridge `780` → Hindmoor `781` → Dry Tide `810` / Downflame Road `790` → Gravenmoor `380` open!)
```

---

## Chapter 13 Optional Side Road — The Dry Tide (`810`) & Bone-Carters' Camp (`930`)
- **Bone-Carters' White Banner (`:sq_bone_carters_banner_done` · Map `930` Caravan-mother `[3, 0]`):** Escort neutral medical sleds across the shell-cratered no-man's-land between Isenmar and Ashkaar (`Lv 75–78` skirmishes) to earn the **White Banner**—**required alongside Captain Astrid's respect (`:ch10_standoff != :hollis`) to unlock the live Act V Ch 18 Glass Dunes Ceasefire!**
- **Darkglass Mine B1F Vault (`785`):** Built **Fairium Z** puzzle remains active (usable once Brann forges your Mega/Z Ring at Ch 16!).
