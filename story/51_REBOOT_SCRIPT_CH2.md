# Reboot Script — Chapter 2: "Threads Under Tension" (Weavers' Road → Briarwick → Tessa's POV)

> **Canonical Lock:** Story Reboot Rev 2.1 (`gemini_recommends/2026-12-15_story-reboot-act1-to-3/PROPOSAL.md`, `design/REBOOT_ACT1_BUILD.md`).
> **Chapter State:** `V101 STORY_ACT = 1`, `V102 STORY_CHAPTER = 2`, `V151 RB_CH2_STEP`, `Cap = 30` (Tamsin · Gym 2 · Bug Doubles).
> **Playable POV #1:** Tessa (`pf_interlude_start(6)` … `pf_interlude_end` · Loadout 6 Lv 27 · Bag `{ SUPERPOTION: 2, POTION: 2, REVIVE: 1 }`).
> **Conventions:** `[portrait: NAME, expr]`, `[name: Name]`, `[emote: kind]`, `> option`, `BATTLE:`, lines `<= 105` chars, zero spoken narration boxes (`WARNING:` only).

---

## Map 541 — The Grey Saltings (Day · BGM: Salt Marsh)

### EV "Clogged Salt-Pans — Sidequest #9" (Action · Map 541 [28, 60] Pan Sluice-Gate · Scene 2.1)
```
(Verified reachable via reach.py: Map 541 [28, 60], 4 open neighbors, unoccupied.)
(Brine-pools bubble thick and violet along the wooden sluice-way. A salt-pan warden waves you over from the dike.)
[name: Salt-Pan Warden] Hey—trainer! Sluice gates are jammed solid since yesterday's squall!
[name: Salt-Pan Warden] A wild Velmoran Drifloon and a foul-tempered Grimer moved right into the brine-chutes!
[name: Salt-Pan Warden] Too riled up to catch—just drive 'em back out past the flats before the whole harvest sours!
SE: Cries/DRIFLOON

BATTLE:
  Wild Boss: VELMORAN DRIFLOON Lv 25 + GRIMER Lv 27 (Uncatchable :catch => false · Field: BEACH)

(The agitated pair scatter high over the seaward flats. Clear salt water rushes back through the sluice!)
[name: Salt-Pan Warden] Ha! Hear that rush? Sluice is clear!
[name: Salt-Pan Warden] Take this Water Pulse TM—and tell the harbour master the Saltmere–Ebbmouth Coastal Packet can run again!
[name: Salt-Pan Warden] Packet skipper only sails once you've got Ebbmouth's Badge Three, mind, so keep climbing!
(Give TM_WATERPULSE; set pfm_flag(:sq09_salt_pans_done). Unlocks Coastal Packet once Badge 3 is held.)
```

### EV "Wreckers' Cache — Harbour Office Key Payoff" (Action at [4, 83] · Scene 2.2 · Replaces old padlocked text)
```
(A salt-crusted iron strongbox bolted into the breakwater pilings, stamped with the Saltmere Harbour crest.)
(If player does NOT have SALTMERE_HARBOUR_KEY / :ch1_tide_stone != :turned_in:)
  SIGN: A heavy brass padlock stamped "SALTMERE HARBOUR OFFICE." Won't budge without the dockmaster's key.
(If player HAS SALTMERE_HARBOUR_KEY / :ch1_tide_stone == :turned_in:)
  SE: Door enter
  SIGN: The Saltmere Harbour Office Key clicks cleanly in the lock! Inside lie old wreckers' salvage goods.
  SE: item_get
  (Give NUGGET, RARECANDY, and HEARTSCALE; set pfm_flag(:sq_wreckers_cache_opened).)
```

---

## Map 552 — The Dyers' Ford (Day · BGM: Meadow Road)

### EV "The Snagged Wagon — Sidequest #13" (Action · Map 552 [41, 30] Ford Bridge Approach · Scene 2.3)
```
(Verified reachable via reach.py: Map 552 [41, 30], 4 open neighbors, unoccupied.)
(A dye-merchant's cloth wagon sits pinned halfway across the timber ford under glistening silver silk cables.)
[name: Dye Merchant] Whole axle's wrapped tight in fresh silk! Something big dropped straight out of the willows!
(A gleaming Ariados lowers from the canopy overhead, mandibles clicking sharp!)
SE: Cries/ARIADOS

BATTLE:
  Wild Boss: ARIADOS Lv 27 (1 bar · :catch => false · Field: MEADOW)

(Ariados cuts its dragline and skitters swiftly back into the deep boughs. The merchant saws the last strands free.)
[name: Dye Merchant] Whew! Thought my indigo bolts were going straight into the river!
[name: Dye Merchant] Take this Shed Shell and a U-turn TM—never know when a clean exit saves a whole match!
(Give SHEDSHELL + TM_UTURN; set pfm_flag(:sq13_snagged_wagon_done).)
```

---

## Map 524 — Gossamer Wood (Afternoon · BGM: Silkwood Canopy)

### EV "Tamsin's Fleeing Nests & Juno Cameo — Sidequest #12" (Touch · Map 524 [30, 33] Clearing · Scene 2.4 · Replaces old Briarwick beats & Thistle pylon)
```
(Verified reachable via reach.py: Tamsin & Juno clearing at Map 524 [30, 33], 4 open neighbors, unoccupied; 3 stray silk-moth brood clusters at [16, 77], [23, 85], [36, 43], all 4 open neighbors.)
(Pale golden silk drifts thick between the trunks. Dozens of startled Velmoran Ledyba and Sewaddle flutter north along the moss path.)
(At the clearing's center, Warden Tamsin gently guides two trembling Sewaddle onto a woven branch-tray while Juno Hale crouches beside a mossy root, tapping a wooden tuning-peg.)
[portrait: TAMSIN, sad] Easy now, little ones... north through the high boughs. Nobody's cutting your canopy.
[portrait: JUNO, neutral] Tamsin, listen to this root-bark—it's humming!
[name: Juno] Same faint tremor my aunt's notes logged off Saltmere's tide-charts last month.
MOVE: Tamsin looks up as you step into the clearing.
[portrait: TAMSIN, neutral] Oh—a circuit challenger. Mind your footing; my silk-moth colonies are bolting out of the south grove.
[portrait: JUNO, happy] \PN! Fancy running into you under half a tonne of spider-silk!
[name: Juno] Tamsin shut the Loomhouse till these nests settle. Something south spooked the whole brood.
[portrait: TAMSIN, serious] Wild Bug-types don't abandon healthy cocoon-trees for no reason.
[name: Tamsin] Lend me two steady hands, \PN? Help guide these three stray broods north along the lanterns.
(Player helps calm/guide 3 stray Velmoran Ledyba / Sewaddle clusters at [16, 77], [23, 85], [36, 43] — quick in-engine move-route beats.)
SE: Cries/SEWADDLE
(The glowing silk-moths settle peacefully high into the northern canopy.)
[portrait: TAMSIN, happy] There. Hear the branches go quiet again? Thank you—both of you.
[name: Tamsin] Take this Silver Powder and a Sun Stone—freshly shed from the upper boughs.
(Give SILVERPOWDER + SUNSTONE; set pfm_flag(:sq12_moth_nests_done).)
[portrait: JUNO, neutral] Still bothers me, though. Moss doesn't hum on its own—something deeper under Briarwick is vibrating.
[name: Juno] I'm taking root-cuttings south toward Wormwood Lea next. If you find out what shook these woods, tell me!
[portrait: TAMSIN, neutral] The Loomhouse is open again, \PN—and I've unlatched the Windfall shortcut gate.
[name: Tamsin] Come find me on the Canopy floor when you're ready for Badge Two.
MOVE: Tamsin bows lightly and walks east toward Briarwick; Juno waves and heads down the Windfall lane.
(Set V151 RB_CH2_STEP = 1. Loomhouse Gym 2 opens; Gossamer -> Windfall shortcut unlocks.)
```

---

## Map 120 — Briarwick (South Gate · Afternoon · BGM: Briarwick)

### EV "Reid at Briarwick's Gate" (Touch · Map 120 [30, 34] Town Approach when V151 == 1 · Scene 2.5)
```
(Verified reachable via reach.py: Map 120 [30, 34], 4 open neighbors, unoccupied; Loomhouse Gym door is north at [36, 12].)
(Right inside Briarwick's timber gate, Reid stands surrounded by two impressed town kids, grinning ear to ear as Floatzel shakes river spray off its shoulders.)
[name: Briarwick Kid] Four straight matches without even calling a switch?! Where'd you learn to battle like that?
[portrait: REID, happy] Ha—just keeping pace with my partners! Here, grab a Berry for your Caterpie, buddy.
(The kids run off cheering. Reid spots you walking through the archway and lights up.)
[emote: exclaim, Reid]
[portrait: REID, happy] \PN! Perfect timing! Just finished sweeping a road-warm-up gauntlet in the square!
[name: Reid] Got my whole squad rolling now—picked up Shinx, Buizel, and a stubborn Mudbray on the way up.
[portrait: REID, neutral] Look, before we both step into Tamsin's Loomhouse—let's run it back for real. Four-on-four!
[name: Reid] No holding back this time. Show me what Dorian's badge taught you!

BATTLE:
  Trainer: RIVAL_REID, Reid, 2 (Standard: Luxio Lv 25, Mudbray Lv 25, Floatzel Lv 26, Herdier Lv 27 · Singles · Cap 30)
  Field: DEFAULT

[portrait: REID, shocked] ...Huh. You've been training.
[portrait: REID, happy] Good! Means I have to work harder—would've been boring if I ran away with the whole circuit!
[name: Reid] Still, I'm feeling sharp. Come on—let's go sign in at the Loomhouse before Tamsin locks up for tea!
(He claps your shoulder, genuinely upbeat and confident, and jogs toward the Loomhouse doors.)
(Note: Tessa watches from the shadow of the west archway, arms folded, then quietly slips back toward Gossamer Wood.)
(Set V151 RB_CH2_STEP = 2.)
```

---

## Map 130 — Loomhouse Gym - Lobby (First Entry · Scene 2.6 · Tessa POV #1 Trigger)

### EV "Loomhouse Entry — Cut to Tessa POV" (Autorun on first entry when V151 == 2)
```
(The heavy woven doors of the Loomhouse swing shut behind you and Reid.)
[portrait: REID, happy] Whoa, look at the silk rigs in here! I'm grabbing first warm-up mat—see you at the top, \PN!
(Fade to black.)
WAIT 30
TEXT (center, white on black): MEANWHILE — GOSSAMER WOOD
TEXT: TESSA
WAIT 40
(Call pf_interlude_start(6) — swaps player to Tessa, Loadout 6 Lv 27: Flaaffy, Swadloon, Velmoran Goldeen, Herdier; own Bag { SUPERPOTION: 2, POTION: 2, REVIVE: 1 }; wilds ON 25-28, catching OFF.)
(Transfer to Map 524 Gossamer Wood near the north shrine path [12, 8], facing north.)
(Set V151 RB_CH2_STEP = 3.)
```

---

## Map 524 → 529 — Gossamer Wood & Tessa's Woodland Shrine (Tessa POV #1 · Scene 2.7)

### EV "Tessa Tracks the Hum" (Autorun on Map 524 arrival during Loadout 6)
```
(Tessa stands alone at the northern moss-path leading into the old woodland shrine, scarf pulled up against the damp mist.)
[portrait: TESSA, neutral] Reid can brag in the lobby all afternoon.
[name: Tessa] Silk-moths don't bolt out of ancient trees because of bad weather.
(A low metallic thrum pulses through the fern-bed to the north—faint, rhythmic, completely unnatural.)
SE: Anim/Thunder Wave
[portrait: TESSA, angry] There it is. Right behind the old stone shrine.
[name: Tessa] Come on, Flaaffy. Let's see who's rattling Briarwick's roots.
(Control given to Tessa. Walk north through [12, 6] into Map 529 Tessa's Woodland Shrine.)
```

### EV "Shrine Surveillance — Ilana & Vex" (Autorun on Map 529 entry at [17..18, 28])
```
(Camera pans north up the mossy clearing to [18, 7]: a carved stone shrine ringed by two humming steel resonance cages [14, 8] & [21, 8] trapping agitated wild Bug-types.)
(Beside the shrine stand two figures: a tall, composed woman in a tailored slate coat — ILANA — checking a brass gauge, and a sharp-jawed street fixer — VEX — kicking a crate marked with an embossed seal at [30, 17].)
[portrait: ILANA, neutral] Reading holds steady at thirty-eight percent. Clean harmonic across the Insect Plate spur.
[portrait: VEX, angry] Great. Can we pack the noisy toys before some Gym brat wanders off the trail?
[portrait: ILANA, happy] Patience, Vex. We're only testing the harmonic before the Lumen Exhibition pull.
[name: Ilana] Once Lumen's Zap Plate drops, nobody in Elowen will care about a dozen spooked moths.
[portrait: VEX, smug] Whatever pays. Tell the patrols to sweep the lower bend—I smell wet boots.
(Camera pans back down to Tessa crouched behind the south ferns at [17, 28]. Two "ecologists" patrol the West [8, 19] & East [27, 17] loops past hiding alcoves [5, 19] & [30, 17].)
[portrait: TESSA, shocked] ...Lumen Exhibition? Zap Plate? What are they—
[portrait: TESSA, neutral] Two patrols on the bend. And a shipping crate sitting wide open by the east stone.
[name: Tessa] I can sneak past the sightlines and lift that ledger—or walk straight up and smash those cages myself.
(Control returns to Tessa on Map 529!)
(Path A — Sneak past both patrols using alcoves [5, 19] / [30, 17] and inspect Dropped Ledger Crate at [30, 17] -> :tessa_ch2 = :ledger.)
(Path B — Get caught by either patrol's sightline OR walk directly up to the shrine / cages -> forced into :tessa_ch2 = :ambush.)
```

### EV "Patrol Sightline Caught" (Sight on West Patrol [8, 19] or East Patrol [27, 17])
```
[emote: exclaim]
[name: Patrol Scout] Hey! We've got a snoop in the ferns! Boss!
(Triggers "Shrine Ambush — Vex Alone" below!)
```

### EV "Dropped Ledger Crate — Stealth Branch" (Action at [30, 17] while unseen · `:tessa_ch2 = :ledger`)
```
(Tessa slips silently behind the moss boulder and lifts a waxed shipping manifest out of the open crate.)
(Her eyes narrow at the gold wax crest stamped across the top corner.)
[portrait: TESSA, shocked] ...Wait. I know that crest.
[name: Tessa] That's the Ecological Directorate seal. Director Orin Vey's own foundation.
[name: Tessa] Signed for three resonance rigs—shipped straight to Lumen City.
(Tessa folds the ledger tight into her inner coat pocket and backs quietly into the tree-line.)
pf_choose(:tessa_ch2, :ledger)
[portrait: TESSA, serious] Forget shouting at thugs in the dark. Paper doesn't lie.
[name: Tessa] Let's get back to Briarwick before they realize this page is gone.
(Triggers Scene 2.8 transition back to Loomhouse Lobby!)
```

### EV "Shrine Ambush — Vex Alone" (Action at Shrine/Cages OR Sightline Caught · `:tessa_ch2 = :ambush`)
```
(Tessa steps straight out into the clearing, crimson scarf snapping in the damp breeze. Flaaffy crackles at her side.)
[portrait: TESSA, angry] Hey! Turn those cages off! You're half-cooking every wild Pokémon in these woods!
(Ilana doesn't flinch. She calmly closes her brass gauge and glances once at Tessa's belt.)
[portrait: ILANA, neutral] A circuit rookie off the beaten path. How tedious.
[name: Ilana] Keep her busy for five minutes, Vex. I have a ferry to catch before Lumen.
(A sleek Milotic glides smoothly out beside Ilana just long enough to throw up a wall of mist as Ilana steps back into the north pines—never battling.)
SE: Cries/MILOTIC
[portrait: VEX, smug] You heard the lady, red scarf. Nobody asked you to play ranger today.
[name: Vex] Let's see how loud you talk once my crew's done with you!
pf_choose(:tessa_ch2, :ambush)

BATTLE:
  Trainer: FIXER_VEX, Vex, 1 (Standard: Liepard Lv 27, Krokorok Lv 28, Ariados Lv 29 · Singles · Cap 30 · Loss allowed)
  Field: SILKWOOD

(During the clash, a stray Discharge from Flaaffy cracks the nearest resonance cage wide open! SE: Anim/Thunderbolt)
(The caged Bug-types burst free in a whirlwind of pale silk, blinding Vex's Liepard!)
(If Tessa wins:)
  [portrait: VEX, angry] Tch—brave. Stupid, but brave. We'll remember your face, red scarf!
(If Tessa loses:)
  [portrait: VEX, smug] Ha! All mouth and no—hey! My rig! The cage blew!
  [portrait: VEX, angry] Forget the kid, grab the broken coils before the Wardens hear!
(Both branches:)
MOVE: Vex curses, snatches the sparking relay box, and bolts north into the dark pines after Ilana.
(Tessa catches her breath, staring after the fading mist where Ilana's Milotic disappeared.)
[portrait: TESSA, serious] ...Tailored coat. Milotic. Lumen Exhibition.
[name: Tessa] Fine. Remember my face all you want. I sure as hell won't forget yours.
(Triggers Scene 2.8 transition back to Loomhouse Lobby!)
```

---

## Map 529 → 130 — Loomhouse Gym - Lobby (End of Tessa POV · Scene 2.8)

### EV "Return to Player in Loomhouse" (Autorun at end of Tessa POV)
```
(Fade to black.)
(Call pf_interlude_end — restores player, party, and bag cleanly inside Map 130 Loomhouse Lobby.)
(Set V151 RB_CH2_STEP = 4.)
(Fade in inside Loomhouse Lobby. Control returns to player to challenge Tamsin.)
```

---

## Map 131 — Loomhouse Gym - The Canopy (Gym 2 · Built · Scene 2.9)

### EV "Gym 2 — Tamsin" (Built · Cap 30 · Bug Doubles · Field: SILKWOOD)
```
(Uses Tamsin's built Gym 2 event and live team: Masquerain 28, Araquanid 28, Crustle 29, Ribombee 29, Lokix 29, Ace: Leavanny 30.)
(Gym floor Bug Catcher is Hamish — renamed from Hollis in Rev 2.1.)
(On victory: awards Badge 2, TM101, raises Cap to 35, sets V151 RB_CH2_STEP = 5.)
```

---

## Map 120 — Briarwick North Gate (Scene 2.10)

### EV "Briarwick North Gate — Hoar Road Opens" (Touch / Action · Opens on Badge 2)
```
(Before Badge 2:)
[name: Road Warden] The climb up Spinners' Rise onto the Hoar Road stays closed until you hold Briarwick's Badge.
[name: Road Warden] Weather turns ugly past Frostwick Pass—Tamsin won't sign off rookies who can't hold a line.
(With Badge 2:)
[name: Road Warden] Badge Two—nice work! Gate to Spinners' Rise is open.
[name: Road Warden] Pack something warm; travellers say a freak spring hailstorm's rolling down off Frostwick!
(Gate opens north onto Map 566 Spinners' Rise. Set V102 STORY_CHAPTER = 3. Chapter 2 complete!)
```
