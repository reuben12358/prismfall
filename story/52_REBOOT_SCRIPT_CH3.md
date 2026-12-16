# Reboot Script — Chapter 3: "Whiteout & Saltwater" (Hoar Road → Frostwick → Ebbmouth)

> **Canonical Lock:** Story Reboot Rev 2.1 (`gemini_recommends/2026-12-15_story-reboot-act1-to-3/PROPOSAL.md`, `design/REBOOT_ACT1_BUILD.md`).
> **Chapter State:** `V101 STORY_ACT = 1`, `V102 STORY_CHAPTER = 3`, `V152 RB_CH3_STEP`, `Cap = 35` (Marisol · Gym 3 · Water).
> **Conventions:** `[portrait: NAME, expr]`, `[name: Name]`, `[emote: kind]`, `> option`, `BATTLE:`, lines `<= 105` chars, zero spoken narration boxes (`WARNING:` only).

---

## Map 570 → 569 — Frostwick & Frostwick Storm Waystation (Evening · BGM: Winter Hearth)

### EV "The Spring Hailstorm — Enter Mila" (Autorun on entering Map 570 when V152 == 0 · Scene 3.1a · Replaces story_ch4 Frostwick events)
```
(Driving white hail sweeps sideways across Frostwick's timber roofs. Visibility drops to ten paces.)
SE: Weather/Hail
(Ahead near the waystation door at [40, 34], a bright brass storm-lantern swings through the sleet. A parka-clad girl waves furiously!)
[portrait: MILA, angry] Hey! Idiot on the pass! Get inside before your ears snap off!
MOVE: Mila jogs out through the drift, grabs your sleeve, and pulls you straight through the Storm Waystation door at [40, 34]!
(Transfer to Map 569 Frostwick Storm Waystation [10, 13], facing north.)
```

### EV "Inside the Storm Waystation — Mila & Grandmother" (Autorun on Map 569 arrival · Scene 3.1b)
```
(Warm peat fire crackles in the iron stove. Travellers thaw their boots by the bunks; a quiet, silver-haired woman — MILA'S GRANDMOTHER — pours steaming ginger broth at the hearth table [11, 7].)
[portrait: MILA, happy] Ha! Caught another live one, Gran! Circuit badge clip and everything—still walking upright!
[name: Mila's Grandmother] Sit down by the stove before you melt onto my floor, child. Here—drink while it's hot.
[portrait: MILA, neutral] I'm Mila. Gran and I keep the Hoar Road waystation open whenever the sky loses its mind.
[name: Mila] Which shouldn't happen in spring! Ice like this belongs on Whalebone Road, not Spinners' Rise.
[name: Mila's Grandmother] Third freak squall since the thaw started. And Crownhaven cut our salt-cart budget last autumn anyway.
[portrait: MILA, angry] "Low traffic volume," their letter said! Easy to say from a heated glass tower!
[portrait: MILA, neutral] Sorry—didn't mean to shout your boots dry. What's your name, traveller?
(Player gives name.)
[portrait: MILA, happy] ...\PN? Good name! Sounds like someone who doesn't freeze up in a blow. Look, Rimewood Path's socked in solid till sunrise—bunk's free tonight.
[name: Mila] Rest your team by the fire. Soon as the wind drops at dawn, I've gotta check the ridge trail above town.
[name: Mila] Heard a wild herd calling on the ledges before the hail—can't leave 'em boxed in by snowdrifts.
> I'll come with you at dawn.
  [portrait: MILA, happy] Yeah?! Now you're talking! Two trainers clear a ridge drift twice as fast as one!
> Are you heading for Ebbmouth too?
  [portrait: MILA, neutral] Maybe further than Ebbmouth, honestly. Been thinking about it all winter.
(Screen fades gently to black as the stove embers settle; dawn light breaks across the windows. Party healed!)
SE: Heal
(Set V152 RB_CH3_STEP = 1. Exits open; dawn ridge event awaits on Map 578 Rimewood Path.)
```

---

## Map 578 — Rimewood Path (Dawn · BGM: Frost Ridge)

### EV "The Dawn Ridge — Trapped Herd" (Autorun on entering Map 578 when V152 == 1 · Scene 3.2)
```
(Pale rose dawn cuts across snow-bent pines. A narrow icy shelf blocks a panicked cluster of wild Pokémon trapped against a fallen drift.)
(Mila stands braced on the ridge ahead, her Snom perched on her shoulder and Mudsdale planting heavy hooves in the snow.)
[portrait: MILA, neutral] There they are! Poor things got hemmed in when the drift slid last night!
[name: Mila] Careful—two big bruisers on the outer rim are panicking and charging anything that moves!
[portrait: MILA, happy] Stand beside me, \PN! We clear the ridge together and open a lane down into the valley!
SE: Cries/SNOVER

BATTLE:
  Partner: RIVAL_MILA, Mila, 1 (Standard: Snom Lv 30, Deerling Lv 31, Mudsdale Lv 32 · Partner Multi-Battle)
  Wild Double: SNOVER Lv 30 + BEARTIC Lv 32 (Uncatchable wild double · Field: SILKWOOD)

(The agitated pair calm as the snow-ledge clears; the trapped wild herd trots safely down the open pine track toward the warm hollow.)
SE: Cries/DEERLING
[portrait: MILA, happy] We did it! Every last one off the ridge!
[name: Mila] Look at that—didn't even lose a single boot in the slush. You fight clean, \PN!
(Mila looks south down the sparkling mountain road, then turns back with quiet resolve.)
[portrait: MILA, neutral] Gran's told me for two years that writing polite letters to Crownhaven changes nothing.
[name: Mila] Nobody in the capital even looks at a map north of Briarwick unless someone forces them to.
[portrait: MILA, happy] So I'm coming with you. Not tagging along—registering for the Festival circuit myself!
[name: Mila] Put Frostwick's storm waystation on Crownhaven's stage, and they'll remember outer towns exist!
[portrait: MILA, neutral] Let me pack my sled-bag and kiss Gran goodbye—I'll catch up to you down in Ebbmouth!
MOVE: Mila grins, waves both mittens high, and jogs south back toward Frostwick.
(Set V152 RB_CH3_STEP = 2.)
```

---

## Map 569 / 570 — Frostwick Storm Waystation & Town (Sidequest #14 · Scene 3.3)

### EV "Separated Sled-Pack — Sidequest #14" (Action at Sled-Pack Bench 569 [8, 8] · After V152 >= 1)
```
(Verified reachable via reach.py: bench at Map 569 [8, 8]; 3 shivering wild Snom on Map 570 Frostwick at [19, 35], [34, 25], and [46, 29] — all 4 open neighbors, unoccupied.)
(Mila's grandmother folds a spare harness beside the sled-pack bench.)
[name: Mila's Grandmother] Three of our little Snom wandered off chasing warm pine-ash during last night's blow.
[name: Mila's Grandmother] They'll be curled under the eaves out in Frostwick—check the woodpiles if you've got a minute.
(On Map 570 Frostwick, player finds 3 shivering wild Snom at [19, 35], [34, 25], and [46, 29]; optional early Snom encounter on the third, then returns to 569 [8, 8]:)
[name: Mila's Grandmother] Every last icy lump back by the stove! Bless you, \PN.
[name: Mila's Grandmother] Take this Never-Melt Ice—and tell our sled-riders down the line you're a friend of Frostwick.
[name: Mila's Grandmother] Folks up here don't forget who digs them out of a drift.
(Give NEVERMELTICE; set pfm_flag(:sq14_sled_pack_done). Unlocks Frostwick sled-riders helping defend Mila's valley in Act III!)
```

---

## Map 561 / 564 — Gullcry Cliffs & Gullcry Caves 1F (Sidequests #15 & #17 · Scene 3.4)

### EV "Gullcry Cliffside Nest — Sidequest #15" (Action · Map 561 [38, 48] Cliff Ledge)
```
(Verified reachable via reach.py: Map 561 [38, 48], 4 open neighbors, unoccupied.)
(A fierce Kilowattrel dives repeatedly over a sheltered sea-cliff ledge, pinning down a small flock of young Wattrel.)
[name: Cliff Watcher] That rogue Kilowattrel's been bullying our cliff nests all morning!
[name: Cliff Watcher] Knock some sense into it before those young chicks tumble off the ledge!
SE: Cries/KILOWATTREL

BATTLE:
  Wild Boss: KILOWATTREL Lv 32 (1 bar · :catch => false · Field: DEFAULT)

(The big bird banks sharply out over open water. A brave little Wattrel hops straight up to your boot, chirping!)
SE: Cries/WATTREL
[name: Cliff Watcher] Well look at that—one of the young ones took a shine to you!
[name: Cliff Watcher] Take these Heavy-Duty Boots for climbing loose shale—and welcome that Wattrel aboard if you've got room!
(Give HEAVYDUTYBOOTS; optional gift/encounter WATTREL Lv 26; set pfm_flag(:sq15_cliff_nest_done).)
```

### EV "Maren's Undercity Scout — Sidequest #17" (Action · Map 564 [21, 15] Gullcry Caves 1F)
```
(Verified reachable via reach.py: Map 564 [21, 15], 4 open neighbors, unoccupied. Note: Map 565 has no arrivals; keep #17 on Map 564.)
(A lean scout in a hooded dark poncho leans beside a tide-marked chalk arrow deep in Gullcry Caves.)
[name: Hooded Scout] Wrong tunnel for sightseers, badge-clip. This line runs under Nadir's books, not Crownhaven's.
[name: Hooded Scout] Maren likes knowing who's poking around our salt routes. Show me if you can handle yourself!
> Let's spar.
  BATTLE:
    Trainer: Optional Scout Battle (Lv 31–33 · Field: CAVE)

  [name: Hooded Scout] Hah! Sharp eyes, sharper leads. Maren's gonna want to meet you when you hit Mirefen.
  [name: Hooded Scout] Take this Black Sludge—and flash this Smuggler's Pass at Nadir's backroom door in Act Two.
  (Give BLACKSLUDGE + SMUGGLERS_PASS; set pfm_flag(:sq17_maren_scout_done).)
> I'll leave you to it.
  [name: Hooded Scout] Smart. Chalk marks aren't for tourists.
```

---

## Map 160 / 167 — Ebbmouth & Mill Quay (Afternoon · BGM: Ebbmouth Port)

### EV "Marisol's Pier Dispute & Astrid's Manifests" (Touch · Map 160 [30, 40] Ebbmouth Pier when V152 == 2 · Scene 3.5 · Replaces story_ch4/ch11 Ebbmouth events)
```
(Verified reachable via reach.py: Map 160 [30, 40] quay pier anchor; open approach tiles at [36, 34] / [25, 45].)
(Thick sea-fog clings to Ebbmouth's timber pilings. Two cargo skippers argue fiercely over a wooden crate stamped with Isenmar's frost-crest while Warden Marisol stands calmly between them, coat wet with spray.)
[name: Ebbmouth Skipper] Three weeks of drifting sea-ice clogging our Lapras lanes, and now Isenmar wants harbour tolls raised?!
[name: Northern Factor] Those manifests came straight off Captain Astrid's desk in Rimeholt!
[name: Northern Factor] Northern shelves are cracking early—Astrid's ships burn double oil just keeping lanes open!
[portrait: MARISOL, angry] Enough shouting over wet ledger paper! You're both screaming at the wrong pier!
[portrait: MARISOL, neutral] Captain Astrid's no pirate. If she's doubling Lake Rime patrols, there's a reason.
[name: Marisol] Deep currents are running hot from the south—same rogue swell Saltmere logged last week!
[name: Marisol] Look at the tide-marks on my pilings!
(She taps a barnacle line two feet lower than the painted high-water mark, then glances over at you.)
[portrait: MARISOL, happy] Ah—a challenger with two shiny badges and dry boots. Don't stay dry long in Ebbmouth.
[name: Marisol] Marisol. Warden of Tidelock Gym—and apparently part-time harbour referee this week.
[portrait: MARISOL, neutral] Tell Astrid's clerk I'll sign the toll waiver myself once the cable-crews clear the quay.
[name: Northern Factor] Fair enough, Warden. I'll send word north to Rimeholt tonight.
(The skippers disperse muttering. Marisol folds her arms and smiles squarely at you.)
[portrait: MARISOL, happy] Come find me inside Tidelock Pool when you've got your sea-legs, \PN.
[name: Marisol] Beat my waves, and Badge Three opens the Coastal Packet—and the Lock Road straight to Lumen!
(Set V152 RB_CH3_STEP = 3. Tidelock Gym 3 opens.)
```

### EV "Screeching Harbor Cable — Sidequest #16" (Action · Map 160 [41, 46] Ebbmouth South Quay · Scene 3.6a)
```
(Verified reachable via reach.py: Map 160 [41, 46], 3+ open neighbors, unoccupied.)
(Thick braided power cables hiss and arc blue sparks over the wet wharf stone; a tangled wild Lanturn and Electrode thrash beside the winch!)
[name: Wharf Mechanic] Power line snapped into the slipway! Don't throw Balls—the surge'll fry any lock right off 'em!
[name: Wharf Mechanic] Just knock the static out of 'em so I can throw the breaker!
SE: Cries/LANTURN

BATTLE:
  Wild Boss: LANTURN Lv 33 + ELECTRODE Lv 33 (Fight only · :catch => false · Field: WATER_SURFACE)

(The sparks die down; the Lanturn dives cleanly back beneath the pilings and Electrode rolls clear down the ramp.)
[name: Wharf Mechanic] Breaker's down! Lifesaver, kid—half the port was about to go dark!
[name: Wharf Mechanic] Take this Volt Switch TM!
[name: Wharf Mechanic] My cousin's Specialty Ball & Water Stone stall on the quay is officially open for you too!
(Give TM_VOLTSWITCH; set pfm_flag(:sq16_harbor_cable_done). Unlocks Ebbmouth Specialty Ball & Water Stone Clerk.)
```

### EV "Dockside Poaching Ring Part 1 — Sidequest #4" (Action · Map 167 [25, 25] Mill Quay · Scene 3.6b)
```
(Verified reachable via reach.py: Map 167 [25, 25], 3+ open neighbors, unoccupied.)
(Behind stacked fish-barrels on Mill Quay, two toughs load a covered tank onto a dark skiff. A tiny Velmoran Goldeen thrashes inside.)
[name: Dock Tough 1] Boss Vex wants three coastal variants on the Lumen barge before moonrise—shut that lid!
[name: Dock Tough 2] Hey! Who's nosing behind the barrels?! Shut 'em up!

BATTLE:
  Trainer: Dockside Poachers Double Battle (Lv 31–33 · Field: WATER_SURFACE)

[name: Dock Tough 1] Tch—Vex is gonna skin us! Drop the tank and row!
(The poachers bolt onto their skiff and vanish into the harbour mist. You unlatch the tank lid—the rescued Velmoran Goldeen leaps happily!)
SE: Cries/GOLDEEN
(A damp manifest slip floats out of their dropped crate: "DELIVERY: VEX — NADIR LIFT / MIREFEN.")
[name: Harbour Watch] Busted a smuggling run single-handed? Give that rescued Velmoran Goldeen a real home!
(Adopt rescued VELMORAN GOLDEEN Lv 25; set pfm_flag(:sq04_poaching_pt1_done). Seeds Vex's Nadir supply chain for Act II!)
```

### EV "Regional Open-Mat Dojo Circuit — Sidequest #1" (Action · Map 160 [32, 17] Ebbmouth Open-Mat Courtyard · Scene 3.6c)
```
(Verified reachable via reach.py: Map 160 [32, 17], 4 open neighbors, unoccupied — open courtyard near the Guild & Tidelock Gym.)
(A breezy timber training yard smelling of cedar mats and ocean salt. A calm dojo coach greets challengers at the rail.)
[name: Open-Mat Coach] Welcome to Velmora's Open-Mat Dojo Circuit!
[name: Open-Mat Coach] Every room inside lets you drill clean EVs for free—no fees, no appointments.
[name: Open-Mat Coach] Our Catch-Up Mentor also keeps fresh recruits battle-ready up to each Act's cap!
[name: Open-Mat Coach] Step onto any mat whenever your squad needs sharpening!
(Unlocks free EV-Training Rooms & Act I Cap 40 Catch-Up Mentor; set pfm_flag(:sq01_dojo_circuit_open).)
```

---

## Map 174 — Tidelock Gym - Warden's Pool (Gym 3 · Built · Scene 3.7)

### EV "Gym 3 — Marisol" (Built · Cap 35 · Water · Field: WATER_SURFACE)
```
(Uses Marisol's built Gym 3 event and live team: Pelipper 33, Lanturn 33, Gastrodon 34, Floatzel 34, Crawdaunt 34, Ace: Gyarados 35.)
(On victory: awards Badge 3, raises Cap to 40, enables Saltmere <-> Ebbmouth Coastal Packet if #9 cleared, opens the Lock Road to Lumen City, sets V152 RB_CH3_STEP = 4 & V102 STORY_CHAPTER = 4. Chapter 3 complete!)
```
