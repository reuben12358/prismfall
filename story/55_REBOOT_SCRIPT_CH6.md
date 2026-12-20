# Reboot Script — Chapter 6: "The Bitter Runoff" (Leach Road → Wormwood Lea → Mirefen)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §5, §12.1–12.2, §12.5, §12.8).
> **Chapter State:** `V101 STORY_ACT = 2`, `V102 STORY_CHAPTER = 6`, `V155 RB_CH6_STEP`, `Cap = 48` (Corvin · Gym 6 · Poison).
> **Choice Key:** `:ch6_mirefen_strike` (`:strike` / `:convoy` / `:third_road` — Toxic Plate lost on `:strike` or `:convoy`; saved ONLY via `:third_road`!).
> **Exact Built Route:** `620` Marrow Road → `632` Kneeling Stones → `621` Leach Canyons → `634` Wormwood Lea → `633` Gutterfall → `220` Mirefen → `233` Mirefen Gym.

---

## Map 634 — Wormwood Lea (`[36..39, 0]` north gate · Marsh clearing `[24, 28]`)

### EV "RB Juno J1 — Field Proof" (Touch `[22..26, 28]` · `RB_CH6_STEP == 0` → `1` · Scene 6.1)
```
(Juno crouches beside a darkened runoff creek with mud on her knees and labelled glass sample vials. Pale emerald moss is visibly blooming across an old cracked Plate boundary stone.)
[portrait: JUNO, happy]
[name: Juno] \PN! Tessa! Don't step on the creek bank—you HAVE to see these silt cores!
[name: Juno] Lumen's blackout surge dumped brass-sludge straight down the Gutterfall into this basin...
[portrait: JUNO, neutral]
[name: Juno] ...and right beside the dead Plate vein, wild emerald moss and Surskit are ALREADY rebuilding the peat!
[portrait: TESSA, shocked]
[name: Tessa] Wait—without a Plate humming underneath it? Living soil is knitting itself back together?
[portrait: JUNO, happy]
[name: Juno] Slowly, messily, and stubbornly—YES! That tears Dr. Solis's neat little chart in half!
[name: Juno] Velmora doesn't wither and die if the Plates rest. The land remembers how to heal itself!
(SE: Player bump — Two loud, self-important Directorate surveyors swagger onto the marsh edge waving brass clipboards.)
[name: Directorate Surveyor] Step off the bank, kids! Directorate Ecological Assessment—official marsh condemnation in progress!
[name: Junior Surveyor] Yeah, pack up the jam jars, sweetheart. Leave hydrology to folks with Crownhaven lapels.
[name: Directorate Surveyor] Our resonance meter reads flat zero. This whole mire is clinically dead—prime Zenith reclamation!
(Tessa and Juno turn in unison and share one completely unbothered, deadpan look—neither breaks composure.)
[portrait: TESSA, deadpan]
[name: Tessa] ...Juno. Do you want the clipboard, or should I handle the boots?
[portrait: JUNO, deadpan]
[name: Juno] You take the boots, Tessa. I'd hate to rush the hydrology lecture.
[portrait: JUNO, neutral]
[name: Juno] First, your resonance probe reads zero because you left the brass dust-cap screwed onto the tip.
[portrait: TESSA, deadpan]
[name: Tessa] Second, that 'clinically dead silt' you're posing in is a live Grimer nesting bed. You're ankle-deep.
SE: Switch
[name: Junior Surveyor] W-wait—that's not marsh peat?! My pressed trousers—it's bubbling!!
[portrait: JUNO, happy]
[name: Juno] Third, this 'jam jar' holds spore-moss neutralizing Lumen's copper runoff as we speak. Do keep up.
[portrait: TESSA, smug]
[name: Tessa] Also, your lapel pin is upside down. Try the boardwalk next time—less squelching.
[name: Directorate Surveyor] Tch—w-we're logging an obstruction memo! Move it, Vance, before it eats through your heels!
(SE: Door exit — Both surveyors scramble back up the boardwalk in a flustered panic.)
[portrait: JUNO, happy]
[name: Juno] ...Okay, that felt way too good. Remind me never to get on your bad side, Tessa.
[portrait: TESSA, happy]
[name: Tessa] Please. You delivered the dust-cap line without blinking. I barely had to lift a finger.
[portrait: JUNO, neutral]
[name: Juno] Now—before you drop down to Mirefen, let's see how sharp your team got since Windfall Row!
[name: Juno] Marsh grass rewards patience, \PN. Show me what five badges taught you!

BATTLE: [:RIVAL_JUNO, "Juno", 6] — Field: :SWAMP · 5 mons at Lv 43–45 (canLose = true)

--- IF WIN ---
[portrait: JUNO, happy]
[name: Juno] Whoa—you didn't even blink when the mire slowed your switches!
[name: Juno] Corvin's going to have a field day with you—just don't let him talk you into tasting his tea.
--- IF LOSS ---
[portrait: JUNO, neutral]
[name: Juno] Swamp footing trips everybody up at first! Hold still—let me patch your partners up.
(SE: Heal — Heals party.)
[portrait: JUNO, happy]
[name: Juno] There! Fresh moss salve and clean wraps. You're ready for Mirefen's boardwalks.
--- END ---
[portrait: JUNO, serious]
[name: Juno] Watch your step at Mirefen's lift-docks—Maren's Nadir crew is on strike and Vex was spotted in the fog.
[name: Juno] Corvin's holding his clinic porch together with willpower and carbolic soap. Go lend him a hand!
(SET `RB_CH6_STEP = 1`.)
```

---

## Map 220 — Mirefen (Infirmary `[31, 11]` · Gym `[37, 29]` · Service Door `[32, 29]`)

### EV "RB Corvin & Maren's Lift-Strike" (Touch `[29..33, 14]` outside Corvin's Infirmary · `RB_CH6_STEP == 1` → `2` · Scene 6.2)
```
(Corvin tends a coughing Wooper on the Infirmary steps while Maren argues fiercely with Zenith's dock factors; Vex leans casually against a crate nearby.)
[portrait: CORVIN, deadpan]
[name: Corvin] If you two keep shouting on my clinic porch, I'm billing both factions for ear-drops.
[portrait: CORVIN, serious]
[name: Corvin] Keep your voices down—my patients are breathing Zenith's blackout runoff!
[portrait: MAREN, angry]
[name: Maren] And Zenith's "relief barges" docked with Directorate inspectors counting every crate in Nadir!
[name: Maren] Funny how Crownhaven only finds the stairs to the bottom floor when there's a padlock in their pocket.
[name: Maren] My dockers aren't hauling a single barrel until Crownhaven signs clean-water rights in ink!
[portrait: CORVIN, neutral]
[name: Corvin] I dislike their brass clipboards as much as you do, Maren. Sadly, coughing Wooper can't breathe principles.
[portrait: MAREN, angry]
[name: Maren] And my crews can't eat polite promises, doc! Lock stays on the lift till they blink!
[portrait: VEX, smug]
[name: Vex] Real touching speech, Maren. Keep the lift chained all night—makes my work under the bog way quieter.
[portrait: CORVIN, angry]
[name: Corvin] Vex! Step away from the marsh intakes—the Toxic Plate vein is the only thing keeping this fen stable!
[portrait: VEX, smug]
[name: Vex] Too late, doc! Let's see if Lumen's shiny rookie can swim in corrosive sludge!

BATTLE: [:FIXER_VEX, "Vex", 3] — Field: :CORROSIVE_MIRE · 5 mons at Lv 46–49 (Liepard 46, Krokorok 47, Ariados 47, Skuntank 48, Drapion 49; canLose = false)

[portrait: VEX, angry]
[name: Vex] Tch! Fine—keep your stinking bog for an hour!
[name: Vex] Soon as Nadir and Zenith finish chewing each other's throats, I walk right back in!
(Vex retreats into the mist.)
[portrait: CORVIN, serious]
[name: Corvin] Much obliged, \PN. Clean dosing under pressure.
[name: Corvin] Annoyingly, Vex's diagnosis is right—if Maren and the Zenith convoy don't settle by dusk...
[name: Corvin] ...the runoff swamps my intakes and the Toxic Plate fractures straight into Orin's lap.
[portrait: CORVIN, neutral]
[name: Corvin] There IS a remedy, if you've got strong boots: three Bone-Char Filter Towers sit clogged around Mirefen.
[name: Corvin] Flush all three grates, and I can broker a Third Road—clean water without Zenith's collars.
[portrait: CORVIN, deadpan]
[name: Corvin] Otherwise, come tell me which stubborn party gets the docks before my last patient turns purple.
(SET `RB_CH6_STEP = 2`. Unlocks optional sidequest `:sq_mirefen_filters` — 3 clogged Filter Towers on Map 220 / 633!)
```

### EV "RB Mirefen Strike Choice" (Talk to Corvin `[31, 13]` · `RB_CH6_STEP == 2` → `3` · Scene 6.3 · Action & Consequence #3)
```
[portrait: CORVIN, serious]
[name: Corvin] The tide's turning and my tonic kettle's nearly dry, \PN. How do we break this deadlock?

> [IF `pfm?(:sq_mirefen_filters_done)`] Open the Bone-Char Filter Towers (`:third_road` — Peace + Toxic Plate SAVED!)
> Back Maren's dock strike (`:strike` — Nadir loyal in Act IV Underveil; Toxic Plate lost to Vex's raid)
> Back Zenith's relief convoy (`:convoy` — Water clears fast; brands you Crownhaven's ally in Nadir; Toxic Plate confiscated)
> Wait—I need a moment.

--- IF :strike ---
[portrait: MAREN, happy]
[name: Maren] You stood with the bottom floor when it counted, \PN. Nadir doesn't forget a debt.
[name: Maren] Flash our chalk-marks when you hit Underveil later—doors open for folks who don't sell us out.
[portrait: CORVIN, sad]
[name: Corvin] The docks stay free—and while we held the steps, Vex's crew tapped the south vein. The Toxic Plate is gone.
[portrait: CORVIN, neutral]
[name: Corvin] Bitter medicine, \PN. My Gym doors are open on the east boardwalk—come earn Badge Six.
--- IF :convoy ---
[portrait: MAREN, angry]
[name: Maren] Figures! Another Crownhaven badge-clipper signing away our lifts for a pat on the head!
[name: Maren] Remember this dock if you ever come begging in Underveil, rookie—you just torched the bridge.
[portrait: CORVIN, sad]
[name: Corvin] The convoy flushed the basin in an hour—and Directorate inspectors crated the Toxic Plate before the foam settled.
[portrait: CORVIN, deadpan]
[name: Corvin] Efficient, tidy, and permanently expensive. My Gym doors are open on the east boardwalk.
--- IF :third_road ---
[portrait: CORVIN, happy]
[name: Corvin] Hear that hum? All three bone-char towers are pulling crystal-clear!
[portrait: CORVIN, deadpan]
[name: Corvin] I just handed Zenith's lead inspector a cup of filtered mire water to sign our receipt. He forgot his umbrella.
[portrait: MAREN, happy]
[name: Maren] Clean water, open lifts, AND zero Crownhaven collars? Hah—you've got sharper hands than half my brokers!
[name: Maren] Alright, rookie—you earned Nadir's door-key too. Neither Zenith nor Vex has a foothold left here!
[portrait: CORVIN, neutral]
[name: Corvin] The Toxic Plate rests undisturbed below. My Gym doors are open on the east boardwalk—earn Badge Six!
--- END ---
(SET `RB_CH6_STEP = 3`. Mirefen Gym 6 opens.)
```

---

## Map 233 — Mirefen Gym (Gym 6 · Poison · Cap 48 · Warden Corvin)
```
(Live Gym 6 battle stands: Weezing 46, Amoonguss 48, Crobat 47, Glimmora 47, Drapion 48, Toxapex 49; TM06 Toxic + Badge 6.)
[portrait: CORVIN, happy]
[name: Corvin] Clean antidote work—didn't let the bog wear you down. Badge Six is yours!
[portrait: CORVIN, deadpan]
[name: Corvin] Most challengers swing harder once the venom sets in. You actually measured the dose.
[portrait: CORVIN, serious]
[name: Corvin] Word from Ashkaar says radicals are massing outside Cindervault's vents. Take the Sulfur Road east—and pack Burn Heals.
(SET `RB_CH6_STEP = 4`, `V102 STORY_CHAPTER = 7`. Leechman's Walk `640` → Lake Sallow `641` → Pyre Road `652` open.)
```

---

## Chapter 6 Sidequests
- **Mirefen Bone-Char Filter Towers (`:sq_mirefen_filters_done` · Map `220` & `633`):** Clear 3 wild Muk/Garbodor pairs (`Lv 45–47`) clogging the filter intakes to unlock `:third_road` AND earn `Black Sludge` + `Venoshock`!
- **Dockside Poaching Ring Part 2 (`Map 220` South Wharf):** Follow clues from Ch 3's `#4` to expose Vex's Nadir middleman (`TM66 Payback` + Velmoran Murkrow encounter).
