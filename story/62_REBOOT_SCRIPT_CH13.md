# Reboot Script — Chapter 13: "Deep Seam, Living Stone" (Cragholm → Darkglass Mine → Groudon)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §7, §12.6, §12.8).
> **Chapter State:** `V101 STORY_ACT = 4`, `V102 STORY_CHAPTER = 13`, `V162 RB_CH13_STEP`, `Cap = 74` (Bastian · Gym 13 · Rock).
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch13_groudon")` at Scene 13.2!
> **Exact Built Route:** `772` Yesterday's Road → `760` Obsidian Barrows → `761` Spinefall Gorge → `773` Vertebrae → `360` Cragholm → `363` Lift Galleries → `373` Cragholm Gym → `784/785` Darkglass Mine.

---

## Map 363 — Cragholm - Lift Galleries (Lift-Cage `[23..25, 9]` · Before Gym 13 · Scene 13.1)

### EV "RB Bastian Holds the Refugee Lifts" (`RB_CH13_STEP == 0` → `1`)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(Refugees from Ossaria's war-front pack the iron lift landings while rusted hoist chains groan overhead.)
(Warden Bastian braces a jammed cable-winch with one broad forearm, shouting calmly over the din.)
[portrait: BASTIAN, serious]
[name: Bastian] Easy now, folks! These cables hauled three hundred tons of iron before the Mandate had a name.
[name: Bastian] They'll hold your carts, your goats, and your uncle's tea kettle—just stop leaning on the brake!
[name: Refugee] Warden, the east cage is creaking—and someone's coming down the Spinefall stairs!
[portrait: BASTIAN, neutral]
[name: Bastian] Eh? Speak to my right side, lad! Left ear stayed down in Seam Four back in '08!
[portrait: BASTIAN, happy]
[name: Bastian] Hah! \PN! Heard Orin plastered fugitive notices across Zenith with your face on 'em.
[name: Bastian] Good! They spelled my name wrong on the last safety citation, too. Might frame yours beside it.
[portrait: BASTIAN, serious]
[name: Bastian] Jokes aside... word reached us from Lucent. Harlan's hurt, the glass throne's down, and Orin's running hot.
[name: Bastian] Half the Dune road is pouring into Cragholm looking for roof-stone thick enough to wait out a war.
[portrait: BASTIAN, neutral]
[name: Bastian] Rock's patient, \PN. Empires shout themselves hoarse; granite just waits for 'em to run out of breath.
[name: Bastian] Orin thinks if he hammers Velmora hard enough, it'll sit still. Every miner knows what a hammered fault does.
[portrait: BASTIAN, happy]
[name: Bastian] Step into Cragholm Gym (`373`) when you're ready for Badge Thirteen. Show me if your footing holds on real shale.
[portrait: BASTIAN, serious]
[name: Bastian] Then we talk business—the lower seam under Darkglass Mine's been humming wrong since dawn.
--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(The lift landing falls dead quiet as you step onto the iron grating. Bastian does not let go of the winch.)
[portrait: BASTIAN, angry]
[name: Bastian] My left ear's half-gone, kid, and even I can hear Lucent's stolen Mind Plate screaming in your pack.
[name: Bastian] You've got nerve bringing that rattle onto my decks while Ossaria's refugees are catching their breath.
[portrait: BASTIAN, serious]
[name: Bastian] League law says a challenger gets a badge match. Fine—I'll meet you on the Cragholm shale.
[portrait: BASTIAN, angry]
[name: Bastian] Don't ask for soup, blankets, or a hand on the stairs after. Rock's patient, \PN—and it remembers who cracked it.
--- END ---
(SET `RB_CH13_STEP = 1`. Cragholm Gym 13 opens.)
```

---

## Map 373 — Cragholm Gym (Gym 13 · Rock · Cap 74 · Warden Bastian)
```
(Live Gym 13 battle stands: Carbink 72, Aurorus 72, Cradily 73, Aerodactyl 74, Rhyperior 74, Gigalith 76; TM76 Stealth Rock + Badge 13.)
--- IF CANON (Back on Map 363, `RB_CH13_STEP == 2`) ---
[portrait: BASTIAN, happy]
[name: Bastian] Hard as bedrock, kid—and not a minute too soon! Wait—hear that brass clanging?!
[portrait: BASTIAN, serious]
[name: Bastian] If *I* can hear the seismic bells from Seam Six, half of Darkglass is already shaking loose!
[name: Bastian] Someone's running heavy bore-drills straight into the Stone Plate vein beneath the refugee galleries!
[portrait: BASTIAN, angry]
[name: Bastian] Take the seam passage down to B1F—hurry! I'll hold these lift cables till my arms snap!
--- IF RUIN (Back on Map 363, `RB_CH13_STEP == 2`) ---
[portrait: BASTIAN, angry]
[name: Bastian] Seismic bells just blew out under Darkglass Mine. If that's your doing, I swear on the bedrock—
[name: Bastian] ...Go. My miners are already hauling out. Pray the roof's kinder to you than Lucent was.
(SET `RB_CH13_STEP = 2`. Darkglass Mine `784/785` raid active.)
```

---

## Map 785 — Darkglass Mine B1F (Vault Door `[25, 20]` · Fuse Box `[45, 25]` · Scene 13.2)

### EV "RB Ilana's Raid & Groudon Awakens" (Touch `[25..28, 18]` · `RB_CH13_STEP == 2` → `3`)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(Air thick with sulfur and hot copper pours through Darkglass B1F as Directorate diamond-bores scream into the rock.)
(Ilana stands coolly above a glowing magma fissure, timing the drills biting around the Stone Plate's basalt cradle.)
[portrait: ILANA, neutral]
[name: Ilana] Right on schedule, \PN. Lucent's glass barely cooled and you're already climbing into the next shaft.
[name: Ilana] Tell me honestly—do you think you're saving Velmora, or only dragging out the winter?
(IF `pf_chose?(:ch8_reids_bridge, :let_cross)`: Up by the refugee bulkhead, Reid goes pale as a slab of hot slag shears loose—missing two miners by inches!)
[portrait: REID, panic] (if `:let_cross`)
[name: Reid] Ilana—CUT THE BORE! Those aren't empty galleries—there are kids on the lift deck right above us!
[portrait: ILANA, serious]
[name: Ilana] Structural tolerance holds for ninety more seconds, Reid. Hold your post and stop shouting.
[portrait: REID, angry] (if `:let_cross`)
[name: Reid] Ninety seconds?! Look at the ceiling struts—they're bending!
(SE: Earth4 — A sound deeper than any drill rolls up from beneath the mountain—like an entire continent turning in its sleep.)
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch13_groudon", 2.5)`.)
(Molten crimson fissures split the vault floor! GROUDON rises out of the magma cauldron in blinding volcanic heat!)
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)
[portrait: ILANA, shocked]
[name: Ilana] ...Impossible. Dr. Solis's readings swore this caldera had been dormant for three centuries!
[portrait: ILANA, serious]
[name: Ilana] That tremor isn't our drill. Stand back, \PN—we're settling this before the vault drops!

BATTLE: [:FIXER_ILANA, "Ilana", 2] — Field: :VOLCANIC · 6 mons at Lv 76–79 (Gardevoir 76, Milotic 76, Togekiss 77, Hatterene 77, Garchomp 78, Lucario 79; canLose = false)

[portrait: ILANA, angry]
[name: Ilana] ...Enough! Abort extraction! Leave the Stone Plate—every unit up the north shaft before the ceiling goes!
(IF `:let_cross`: Reid stares at the empty tunnel where Ilana vanished, his fists shaking at his sides—the final crack in his loyalty!)
[portrait: REID, angry] (if `:let_cross`)
[name: Reid] She didn't even look up to see if those miners got clear... Not a single word.
[portrait: REID, sad] (if `:let_cross`)
[name: Reid] I bought her whole speech on the Ironway Bridge. Never again. Tell Tessa I'm done.
(Above the glowing chasm, Groudon roars—turning its blazing gaze straight onto you!)

--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(You shove the mining bore's throttle past the redline yourself, driving steel straight into the Stone Plate cradle!)
(Ilana and Bastian's miners rush into the chamber from opposite tunnels—enemies forced onto the same side to stop you!)
[portrait: ILANA, shocked]
[name: Ilana] Stop—you're over-pressurizing the caldera shelf! Even Orin wouldn't wake what sleeps beneath Darkglass!
[portrait: BASTIAN, angry]
[name: Bastian] Back off that throttle, \PN! You'll drop the whole mountain on those refugees!
[portrait: ILANA, angry]
[name: Ilana] I won't let a fanatic bury this entire seam! Out of my way!
BATTLE: [:FIXER_ILANA, "Ilana", 2] — Field: :VOLCANIC · 6 mons at Lv 76–79 (canLose = false)
[portrait: ILANA, shocked]
[name: Ilana] Tch—get the miners back up the shaft! The shelf is shearing!
(SE: Earth4 · SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch13_groudon", 2.4)`.)
(Obsidian splits wide! GROUDON erupts from the magma floor to defend the deep seam!)
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)
--- END ---

(GROUDON BOSS BATTLE — 3-bar boss at Lv 79, `:catch => false`, `:GROUDON_UNDERSANDS`!)
BATTLE: [:BOSS_GROUDON, "Groudon"] — 3 bars · Lv 79 · `:catch => false`

(With a deep, subterranean groan, Groudon sinks back into the cooling obsidian cauldron.)
(On Canon: Bastian's miners pour down the seam with iron jacks and wet-cloth lanterns, shoring up the Stone Plate safely in Cragholm's keeping.)
(On Ruin: You pry the Stone Plate free from its steaming basalt cradle and drop it into your pack as empty lift cables swing above.)
(SET `RB_CH13_STEP = 3`, `V102 STORY_CHAPTER = 14`. Jawbone Ridge `780` → Hindmoor `781` → Dry Tide `810` / Downflame Road `790` → Gravenmoor `380` open!)
```

---

## Chapter 13 Optional Side Road — The Dry Tide (`810`) & Bone-Carters' Camp (`930`)
- **Bone-Carters' White Banner (`:sq_bone_carters_banner_done` · Map `930` Caravan-mother `[10, 12]`):**
  - Caravan-mother trades dry, gallows-humored banter about running three medical sleds with two whining axles across no-man's-land ("Normally folks respect a red-cross tarp, except Ashkaar sled-raiders shoot first and learn to read after lunch.").
  - Mid-escort ambush (`:ASHKAAR_SOLDIER_M`, "Sled-Raider", Field `:DESERT`): Caravan-mother snaps back ("Try reading the white cross on the tarp, genius—half the boys on sled two are *yours*!").
  - Victory awards the **White Banner**—**required alongside Captain Astrid's respect (`:ch10_standoff != :hollis`) to unlock the live Act V Ch 18 Glass Dunes Ceasefire!**
- **Darkglass Mine B1F Vault (`785`):** Built **Fairium Z** puzzle remains active (usable once Brann forges your Mega/Z Ring at Ch 16!).
