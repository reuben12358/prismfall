# Script: Chapter 16 — "The Machine & The Sump Raid" (Slag Mesa, Cogsworth, Gym 15 Magnus Strade, Strade Works, Freeing Zekrom, Interlude IV: Wenlow's Protect Stand & Corvin's Dawn Polaroid)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 16 (**Act IV — The Drowned Crown**, 2026-12-07 Story Reboot + 2026-12-10 Story Buff-Up Blueprint).
> **Scope:** **Slag Mesa** (`801`), **Smokestack Parade** (`811`), **Cogsworth** (`400–402`, Canteen, **Clock-Tower** `408`, Sallow's Airship Dock), **Gym 15 — Magnus Strade** (`410–414`, `:FACTORY`), **Strade Works Infiltration** (`403` Foundry Floor, `404` Casting Floor, `405` Drafting Vault, `406` Engine Core Chamber — freeing `Zekrom`), **Interlude IV: The Sump Raid** (`220` Mirefen Stilt-Walks & `223` Corvin's Infirmary / Quiet Ward), **Corvin's Dawn Silent Scene (Rotom's Ch8 Polaroid)**, and **Cogsworth Supply-Lift** (Authored PC Grief Speech).
> **Player Level Cap:** **`83`** (beating Gym 15 Magnus Strade awards the **Gear Seal** and unlocks **Cap `86`**!).
> **Past-Cap Law (Act IV — Standard Story Mode ONLY):** Every major trainer fields **6 Pokémon**. Key story battles exceed your player cap (`83`): **Casting Floor Tag PC + Rook vs. Marchetti + Quent (`Lv 84–85`)**, and **Multi-Bar Boss `Zekrom` (`Lv 85–86`, 3 Bars)**!
> **100% Pokémon-World Soul (CRITICAL):** Strictly Pokémon, Moves, Synchro-Collars, and Plate/Lattice tech throughout! During **Interlude IV (`SUMP-1`)**, Wenlow dies shielding nine-year-old Ama's Quiet Ward stretcher behind his bruised **Chansey's `Protect` barrier** against a **collar-overclocked `Magnezone`'s overloaded `Hyper Beam / Zap Cannon`** — leaving his dented bandage tin (`pf_wenlow_tin` from Ch4 Ebbmouth, hiding Rotom's Ch8 Polaroid!) rolling across the wet timber planks!
> **Traveling Crew:** **PC + Rook Calder** (reuniting off-camera in Cogsworth's workers' canteen!).
> **Sources:** `07_ACT_IV.md`, `03_CAST.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch16_rook`, `:ch16_zekrom`, `:ch16_magnus` / `:magnus_choice`, `GO_OVERTIME`), `13_CUTSCENES.md` (`ZEK-1`, `SUMP-1`), `15_COMEDY.md` (Ch16 `"Chat Has Opinions"` + Strict No-Jokes Zone from Operation Clear Air through chapter close!), `16_SIDEQUESTS_AND_BONDS.md` (`EL_DOLL_WHO_WAITED`, `ZE_RETURN_TO_SENDER`, `ZE_LAUREATE`, `NA_LIFT_STRIKE`, `CB_MAGNUS_CLOCKTOWER`, `CB_ROOK_TAMSIN_3`).

## Conventions
- **Portrait Cast (Multi-Expression `CAST`):** Rook, Magnus, Marchetti, Quent, Corvin, **Wenlow** (playable in Interlude IV!), Brann (optional forge), PC (`\pf[PLAYER,...]` for Post-Wenlow Grief Speech!), plus 1-portrait side cast: Councillor Renata Sallow (`SALLOW`).
- **Plain `[name: X]`:** Cogsworth Workers, Canteen Cook, Voss on Plaza Screen (`[name: Voss (screen)]`), Nadir Commuters, Directorate Officers & Lieutenant, Infirmary Patients (Mrs. Pell, Old Fisk, Mirefen Nurse), Radio Voices, route/gym trainers.
- **Gym 15 Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_MAGNUS), double: false)` on `:FACTORY`.
- **Casting Floor Tag:** `pbRegisterPartner(:LEADER_ROOK, "Rook", 16)` + `TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene", 2, :MERIDIAN_QUENT, "Percival", 1)` on `:FACTORY → :SCRAPYARD` (Past-Cap `Lv 84–85`!).
- **Zekrom Call:** `Prismfall::Bosses.wild_battle(:ZEKROM_ENGINE)` (Past-Cap `Lv 85–86`, 3 Bars, `:FACTORY → :SCRAPYARD`).
- **Counter `V137` (`CH16_STEP`):** `0` Slag Mesa · `1` Cogsworth Unity Rally · `2` Canteen Rook Reunion (`:ch16_rook`) · `3` Gym 15 Won (`Gear Seal`, Cap `86`, `Dive`) · `4` Casting Floor Tag Won · `5` Arbiter & Project NULL Blueprints (`S144`) · `6` Zekrom Freed (`ZEK-1`, `S145`) · `7` Magnus Choice (`:ch16_magnus`) · `8` Operation Clear Air (`S146`) · `9` Interlude IV: The Sump Raid (`SUMP-1`) & Corvin's Dawn Polaroid · `10` Dawn Supply-Lift (`V102 = 17`).
- **State Set Here:** `S144 CH16_BLUEPRINTS_GOT`, `S145 CH16_ZEKROM_DONE`, `S146 CH16_PURGE_BEGUN`, `V119 INTERLUDE_ACTIVE` (`4` during Interlude IV → `0` restored). Keys: `:ch16_rook`, `:ch16_zekrom`, `:ch16_magnus` (alias `:magnus_choice`). Game Over: `GO_OVERTIME`. Key Items: `ARBITER BLUEPRINTS`, `pf_wenlow_tin` *(commemorative flag/item callback holding Rotom's Ch8 Polaroid)*.
- **Strict No-Jokes Zone:** From the **Operation Clear Air** plaza broadcast (`V137 7 → 8`) through all of Interlude IV (`SUMP-1`), Corvin's Dawn Silent Scene, and the dawn lift down into burning Nadir!

---

# CHAPTER 16 — "The Machine & The Sump Raid"

**Chapter start:** `V102 = 16`, `V137 = 0`.
`CHAPTER CARD: Chapter 16, "The Machine & The Sump Raid".`
**Quest Log ("Eighteen Roads"):** *Cross the Slag Mesa to Cogsworth Foundry (Gym 15). Find what Strade Works is building.*
*(Note: Returning trainers with 14+ Seals can also clear **`EL_DOLL_WHO_WAITED`**, **`ZE_RETURN_TO_SENDER`**, and **`ZE_LAUREATE`** across Elowen and Zenith!)*

---

## Maps 801 & 811 — Slag Mesa (`:WASTELAND`) & Smokestack Parade (`:FACTORY`)
```
[Map 801 — Slag Mesa. Three hundred years of steaming foundry slag; fused Bleed-glass field (Slagglass) holding Glassfall Sliver #1 and static Heatmor "Torch" (Lv 78, Flash Fire) dining politely beside a Durant mound. 4 trainers (Lv 78–79): Scrap-picker Doyle, Punk Vex, Biker Ratchet, Surveyor Hale.]
[name: Scrap-Picker] Day shift's Zenith. Night shift's Nadir. Third shift's whoever won't collapse before the whistle blows.
[name: Scrap-Picker] Since that big quake in Antumbra, Strade Works doubled the crucibles. Pouring brass casings big as houses all night long.

[Map 811 — Smokestack Parade. Chimney gantries hung with white-and-gold Directorate sunbursts; climbing the highest stack yields Glassfall Sliver #2 and static Galarian Weezing "Clear Air" (Lv 78, Neutralizing Gas). 3 trainers (Lv 79–80): Stoker Maeve, Dr. Ilkley, Officer Penrose.]
[name: Stoker Maeve] See that old Galarian Weezing perched by stack four? Just breathes foundry soot in and blows clean pine air back out.
[name: Stoker Maeve] Best citizen in Cogsworth—and it doesn't even ask for overtime!
[name: Nadir Commuter] Freight lifts back down to Underveil have been crawling with grey coats since dawn. Hope my kids stay off the main stairs tonight.
```

---

## Maps 400–402, 408 — Cogsworth: **The Unity Rally** (`V137 == 0 → 1`)
```
[Three-shift iron foundries roaring day and night; brass clock-towers chiming the quarter together in crisp sync. Under a colossal plaza screen fills a hushed crowd beneath Aurelian Voss's serene, unhurried face.]
[name: Voss (screen)] Order. Light. Unity.
[name: Voss (screen)] For three centuries the Bleed has devoured Velmora's orchards, frozen our harbors, and turned our children to silent glass.
[name: Voss (screen)] The Accord gave you prayers and quarantine chains. Two crowns now burn Ossaria's dunes while innocent families huddle in cellars.
[name: Voss (screen)] Tonight, inside Strade Works, Velmora's finest minds forge the engine that ends the Bleed forever.
[name: Voss (screen)] Every rivet set on third shift is a child who never wakes inside crystal. Stand with Meridian—and finish the work.
[Scattered, desperate applause ripples through exhausted mill-hands clutching tin lunch-pails.]
[name: Worker] Don't know what we're forging inside Bay Four—they pulled the canvas curtains shut last Tuesday.
[name: Worker] Round, massive as an amphitheater floor. Eighteen brass locks machined to a hundredth of a millimeter.
[name: Second Worker] Heard Master Strade hasn't slept in four days checking the tolerances himself. Says it's gonna keep the Plates quiet for good.
V137 = 1.
```
- **Cogsworth Facilities & Sidequests (`400–402, 408`):**
  - Center (`401`), Mart (`402`: Badge-15 stock, Metal Coat, Synthetic Seeds), 2 trainers (`Lv 80`: Ace Trainer Delphine, Gentleman Cardew).
  - **Bathysphere Works (`400` canal):** Unlocks **Dive** suits after Gym 15 (**Glassfall Sliver #4** on canal floor).
  - **Clock-Tower (`408`):** Climb the giant gears for **Glassfall Sliver #3** — becomes **`CB_MAGNUS_CLOCKTOWER`** hangout after `:conscience`!
  - **`NA_LIFT_STRIKE`:** Midstair lift-union strike quest (**closes permanently once `S146` Operation Clear Air starts!**).
  - **`ZE_LETTERS_DOWN`:** Collect five third-shift Nadir commuters' letters for home before `S146` (delivered in Ch17 Underveil, including `"Mum, Underveil, the green door"`!).

---

## Cogsworth Workers' Canteen: **Rook Incognito & Spire Footage** (`V137 == 1 → 2`)
*(Comedy Scene Ch16 `"Chat Has Opinions"` from `15_COMEDY.md` §4 — strictly BEFORE Strade Works & Sump Raid!)*
```
[Steam, clattering soup bowls, off-shift foundry hands wiping grease off their wrists. Hunched in a grey work-coat at the back table without his Rotom drone sits unshaven ROOK CALDER—whispering intently to a slightly wilted potted fern!]
[portrait: ROOK, smug] Chat, be honest—do we look undercover? Rate the grease-stained hoodie one to ten.
[portrait: ROOK, panic] [emote: sweat] Wait—hold on—there's no drone. I am literally soliciting outfit feedback from a potted fern.
> Ten out of ten.
[portrait: ROOK, happy] Thanks, fern! Solid taste, great energy—...Wait, that was YOU! \PN!
[portrait: ROOK, panic] [emote: sweat] Please, I'm begging you on my knees, do NOT tell Tamsin I talked to a fern!
[name: Canteen Cook] [sliding two steaming bowls of leek stew onto the oilcloth] Eat up, boys—third-shift bell's in twenty! And stop flirting with my fern, hood-kid!
[portrait: ROOK, blush] [wincing at his pocket Rotom-relay as it buzzes twice] Speaking of Tamsin... look, quick question before we get serious.
[name: Rook] I've been staring at this draft text for forty minutes: "Does Briarwick moth-silk wash out foundry soot? Asking for a coat. Not filming this."
[portrait: ROOK, panic] Too weird? Too casual? Should I add "hope your looms are thriving"?
> Just hit send, Rook. She'll love it.
  [portrait: ROOK, blush] ...Okay. Sent! Zero take-backs! [Relay pings back three seconds later!]
  [portrait: ROOK, happy] She replied: "Cold water, plain soap, zero bleach, and eat actual soup instead of toast, Calder." ...Man, I missed her.
> Tell her about the fern too.
  [portrait: ROOK, deadpan] You are a terrible wingman, \PN. Actually—no, she'd probably laugh, wouldn't she? Sent!
[Sidequest Hook: CB_ROOK_TAMSIN_3 deepened ahead of Ch20's Ribbon scene!]
[At the next table, a soot-streaked Nadir mechanic slides a humming Poké Ball across the wood: Varoom "Lugnut" (Lv 48, Overcoat).]
[name: Nadir Mechanic] Outgrew my lunch-tin yesterday. You look like you've got room for one more stubborn engine.
```

### Rook's Spire Footage (`CHOICE :ch16_rook`)
```
[Rook pushes his empty soup bowl aside, his rapid ex-streamer grin fading completely into quiet, hard-earned grit.]
[portrait: ROOK, sad] Before I caught the ore-tram up here, I went back to Lowlight Alley every single night.
[name: Rook] Sat on the wet curb in the dark. Brought Bolt warm kibble and watched the frost on Dex's crate. Nobody filming, nobody clapping.
[portrait: ROOK, neutral] Then Calla Wren—Voss's own executive aide—slipped an encrypted drive straight through my Gym's mail slot at three in the morning.
[He slides a thin Lattice slate across the canteen table. Grainy security footage plays beneath the soup steam: a neat woman in a slate coat swiping an active Meridian Executive Keycard at the Zap Plate Vault on Lowlight night—lifting an ash-bark Hollow mask cleanly over her smiling face: SABINE KROLL / SABLE!]
[portrait: ROOK, angry] I sent Lucent the Splitter requisition logs for Rowan's trial—but I kept THIS clip in my pocket.
[name: Rook] That's Voss's own vault access code opening the door for Sable ten minutes before Dex froze!
[portrait: ROOK, neutral] I've been holding my thumb over the broadcast key for three days waiting on you, \PN.
[name: Rook] Tell me straight—do I blow this across every Zenith screen right now while Voss is holding his rally, or hold it for Crownhaven's opening ceremony?
```
```
> Leak the Spire footage right now. (leak_now)
  Script: pf_choose(:ch16_rook, :leak_now)
  [portrait: ROOK, neutral] Okay. No Rotom, no intro—every Zenith feed at once!
  [Across Cogsworth's plaza screens, Sable's vault footage slices straight over Voss's serene Unity Rally! Shouts erupt outside as Rook's slate vibrates forty times nonstop!]
  [portrait: ROOK, shocked] Meridian legal. Legal again. Oh—just got my Gym sponsorship terminated by automated text.
  [portrait: ROOK, happy] Officially blacklisted from Meridian Spire! ...Wait. Is this what breathing clean air feels like?
  [name: Rook] Good news: Voss's clerks panicked and forgot to cancel my Strade Works maintenance card. Grab your badge from Magnus—then tonight we break into Bay Four!
> Hold it for the Festival opening ceremony. (hold)
  Script: pf_choose(:ch16_rook, :hold)   # sets ROOK_CUTS_GRID!
  [portrait: ROOK, happy] Forty thousand people in the Prism Arena and Aurelian Voss standing center-stage. Absolute worst possible second.
  [name: Rook] Say what you want about my old job—I know timing. Plus I keep my Spire clearance AND my Strade contractor pass!
  [portrait: ROOK, neutral] Beat Magnus Strade cleanly first so nobody suspects a thing. After curfew, we see what Bay Four is really building.
V137 = 2.
```

---

## Gym 15 — Strade Works Foundry (`410–414`, `:FACTORY` · Cap `83`)
- `410` Gatehouse (tick-clock teach) · `411` Assembly Line (shared conveyor belts) · `412` Crane Bay (crate press) · `413` Arena · `414` Tolerance Lab (optional Mastery).
- **Gym 15 Trainers (6, Lv 79–82):** Engineer ×2, Worker ×2, Scientist, Meridian Foreman.

### Map 413 — Warden Magnus Strade (`Steel`, Single Battle, Full 6-Mon · Cap `83`)
```
[A spotless white steel arena suspended high above glowing molten crucibles. Fifty-two-year-old Warden MAGNUS STRADE clicks his silver pocket watch shut with his self-engineered steel prosthetic left hand.]
[portrait: MAGNUS, neutral] Four minutes and twelve seconds through the Crane Bay. Acceptable tolerance.
[name: Magnus] Three hundred years of Accord prayers gave Velmora nothing except crystal tombs and border wars.
[name: Magnus] Steel does not weep, steel does not negotiate, and steel holds the load you calculate for it.
[portrait: MAGNUS, neutral] Engineering ends the Bleed cleanly—provided the hands at the levers do not tremble.
[name: Magnus] Begin when ready, challenger. I am always ready—waiting wastes heat.
BATTLE: Prismfall.gym_battle(pfm_gym(:LEADER_MAGNUS), double: false)
# LOCKED Full 6-Mon Precision Team (Cap 83):
# Klinklang (80) · Excadrill (81) · Kingambit (81) · Corviknight (82) · Magnezone (82)
# Ace: Mega Metagross "Engine" (83 — four linked brains out-calculating a supercomputer!) on :FACTORY.
```
- **Mid-battle (Metagross Mega Evolves):** `[bubble: MAGNUS, neutral, sparkle] Foundry plating locked. Margin of error: zero.`
```
[WIN:]
[portrait: MAGNUS, neutral] ...Within tolerance. Yours, not mine. Clean calibration across all six rounds.
RECEIVE: GEAR SEAL (Badge 15 — Unlocks Player Level Cap 86!) & TM91 FLASH CANNON.
SE: Your Meridian Badge Case chimes FIFTEEN resonant notes—vibrating sharply against your hip! Magnus's eyes narrow slightly at the metallic harmonic.
[portrait: MAGNUS, neutral] Unusual alloy in that badge case. Quarter-tone drift? Interesting.
[name: Magnus] Visit the bathysphere works on the south canal for a Dive suit. The waters beneath Zenith run deeper than our public charts admit.
[Map 400 — Bathysphere Works, South Canal:]
[name: Bathysphere Foreman] Warden Strade's Gear Seal! Step up, kid—let's fit you for a brass Dive suit!
[name: Bathysphere Foreman] Funny week to go diving, though. Ever since that quake shook Antumbra, the sea below Zenith's cliffs dropped forty fathoms overnight!
[name: Bathysphere Foreman] My crane boys swore they saw sunlit gold spires sticking straight out of the mud beneath Underveil—like a whole drowned city woke up!
[name: Clockmaker (408 Steps)] Don't judge Master Strade too harshly by Voss's banners, traveler. Before Meridian bought Bay Four, Magnus tuned every civic clock in Cogsworth by hand so night-shift workers never missed a ferry home.
RECEIVE: DIVE SUIT (at Bathysphere Works).
V137 = 3.
```
*(Optional Forge Thread from 15 Seals onward: visiting **Brann Holloway** at Cindervault Hearthguild Hall `244` triggers **`AS_FORGE_REMEMBERS`** and awards **`CAMERUPTITE`**!)*

---

## Maps 403–406 — Strade Works Night Infiltration (`PC + Rook` Tag Team!)
```
[Map 403 — Foundry Floor, past midnight. Rook swipes his maintenance pass across a rusted side-hatch; Rotom softly shorts the corridor buzzer with a tiny blue spark.]
[portrait: ROOK, neutral] Okay, rule one of breaking into a Steel Warden's fortress: when the containment whistle blows, we run. Zero heroics!
[name: Rook] Look at those overhead brass rings cooling in the sand molds—eighteen of 'em, wide as a stadium floor!
[portrait: ROOK, sad] Wait—freeze behind that slag bin. Two night-shift fitters walking past Bay Four.
[name: Night Fitter Briggs] I'm telling you, Pask, I don't care what double overtime pays—something inside Bay Four is BREATHING!
[name: Engineer Pask] Keep your voice down! Doctor Quent logged it as "auxiliary capacitor surge." You want Directorate auditing your flat?
[name: Night Fitter Briggs] Capacitors don't roar when the crane passes overhead! And what's with the sealed cradle stamped "UNIMPRINTED-01" heading for Crownhaven next week?!
[name: Engineer Pask] Not our floor, not our paycheck. Clock your badge and walk!
[The two foremen move off along the upper catwalk. Rook exhales slowly, jaw tight.]
[portrait: ROOK, angry] ...Did you hear that? "Something inside Bay Four is breathing"—and a sealed cradle stamped with YOUR scan readout!
[name: Rook] Stay right on my heels, \PN. Rotom, keep their floodlights blinking off-beat—let's clear these night patrols and hit the Casting Floor!
[Stealth-lite night-shift floor with 3 patrolling foremen (Lv 81–82): Briggs, Oyelaran, Engineer Pask.]
[name: Foreman Oyelaran] Hold it! Maintenance badges don't clear Bay Four after midnight—sound the bell!
[portrait: ROOK, smug] Too slow, boss—Rotom already unplugged your bell!
```

### Map 404 — Casting Floor: **Tag Battle `PC + Rook` vs. `Marchetti + Quent`** *(Past-Cap `Lv 84–85`!)* (`V137 == 3 → 4`)
```
[Cathedral-sized hall of glowing molten iron channels and suspended pouring ladles. Blocking the central steel gantry stand Commander HELENE MARCHETTI and beaming, white-coated Dr. PERCIVAL QUENT!]
[if MARCHETTI_TURNED]
  [portrait: MARCHETTI, neutral] [voice flat, eyes sliding meaningfully toward the unguarded west staircase] I'm standing on this gantry because the doctor insisted. Don't read into it. ...Actually, do.
[else]
  [portrait: MARCHETTI, neutral] Spire logged your contractor lanyard forty minutes ago, Calder. Sloppy work for a celebrity.
[portrait: QUENT, happy] And our favorite Null anomaly! Still skipping your complimentary Fellowship medical, I see!
[name: Quent] Really, you have no idea how rude it is to make a scientist wait this long for tissue readings!
[portrait: ROOK, angry] Hey, Doctor? If I still had a stream, chat would be spamming "deeply creepy" right now—and for once chat would be right!
[name: Rook] Back to back, \PN—let's blow these fuses wide open!
WARNING: PAST-CAP ADMIN TAG! Marchetti & Quent field Lv 84–85 Pokémon (Player Cap: 83)!
Script: pbRegisterPartner(:LEADER_ROOK, "Rook", 16)   # Kilowattrel 82, Toxtricity 82, Rotom-Wash 83
BATTLE: TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene", 2, :MERIDIAN_QUENT, "Percival", 1)
# Marchetti (Bastiodon 84, Corviknight 84, Mega Houndoom 85) + Quent (Bronzong 84, Magnezone 84, Porygon-Z 85)
# Field: :FACTORY (shifts to :SCRAPYARD on Bronzong Explosion or heavy Ground shockwaves!).
[WIN:]
[if MARCHETTI_TURNED]
  [portrait: MARCHETTI, neutral] [barking crisply into her lapel mic while stepping deliberately clear of the west stair] Troopers! Intruders broke for the east slag chute—sweep east in full formation!
  [Her officers thunder east. You and Rook slip cleanly up the unguarded west stair toward the Drafting Vault.]
[else]
  [portrait: MARCHETTI, angry] Pull the doctor back! The ladle gantry's buckling!
[portrait: QUENT, happy] Simply dazzling harmonic spikes! Oh, don't bother running—do drop by Crownhaven soon!
V137 = 4.
```

### Map 405 — Drafting Vault: **Arbiter Engine & Project NULL Blueprints** (`V137 == 4 → 5`, `S144`)
```
[Green drafting lamps glow over a ship-length oak table pinned with colossal blue-ink schematics—and Glassfall Sliver #5 crumpled in the waste-bin beside a whirring thermal copier!]
[SHEET ONE: CROWNHAVEN FESTIVAL ARENA RENOVATION — THE ARBITER ENGINE. Eighteen Plate clamps built directly beneath the Prism Arena floor around a golden hand-shaped keystone cradle: "Keystone — recover from submerged site AURELIA."]
[At the sheet's lower margin, boxed in neat black drafting ink:]
[CALIBRATION SUBJECT: UNIMPRINTED-01. RETENTION: INDEFINITE.]
[SHEET TWO: PROJECT NULL — SYNTHETIC RKS PROTOTYPE. Anatomical blueprint of a chimera Pokémon bolted into a heavy iron control mask engineered to imitate Arceus's Multitype.]
[portrait: ROOK, shocked] Wait—stop everything—read that bottom box again!
[name: Rook] "CALIBRATION SUBJECT: UNIMPRINTED-01. RETENTION: INDEFINITE."
[portrait: ROOK, angry] That's YOU, \PN! Voss isn't inviting you to win a trophy in Crownhaven—he built an eighteen-Plate cage underneath the arena floor to lock YOU inside it forever!
[name: Rook] And what in the stars is Quent building on Sheet Two?! A synthetic god wearing an iron bolt-mask?!
[Rook jams both massive blueprint rolls through the whirring copier and stuffs the warm copies deep into your pack.]
[portrait: ROOK, neutral] Hang on—do you hear that thunder vibrating straight through the floorboards? That's coming from Bay Four right downstairs!
RECEIVE: ARBITER BLUEPRINTS (Key Item). Switch S144 CH16_BLUEPRINTS_GOT = ON. V137 = 5.
```

### Map 406 — Engine Core Chamber: **Freeing `Zekrom` (`ZEK-1`)** *(Past-Cap `Lv 85–86`!)* (`V137 == 5 → 6`, `S145`)
```
[A three-storey iron dynamo humming so hard the rivets sing! Inside a cage of golden Lattice bars sits a cracked house-sized Dark Stone—and chained within a hundred glowing siphon cables strains colossal black ZEKROM, tail-turbine screaming blinding cyan lightning!]
[portrait: ROOK, shocked] ...Stars above. That's what's been lighting Zenith's grid since Lumen blew...
[name: Rook] Voss didn't just steal my Zap Plate—he chained a living dragon inside a coal furnace!
[Zekrom whips its massive head toward the catwalk, blazing crimson eyes locking straight onto the colorless star-scar beneath your coat. It does not roar in hatred—it strains forward against the golden chains, begging you to snap them clean!]
[portrait: ROOK, angry] Break those pylons, \PN! Tear every single chain off him!
WARNING: PAST-CAP LEGENDARY BOSS! Zekrom is Lv 85–86 (3 Bars vs. Player Cap 83)!
BOSS BATTLE (Multi-Bar — 3 Bars): Prismfall::Bosses.wild_battle(:ZEKROM_ENGINE)
# Lv 85–86 · :FACTORY → :SCRAPYARD on Bar 2 as containment pylons shatter!
[CUTSCENE ZEK-1: "Zekrom Breakout" — All four golden Lattice chains snap sequentially like thunderclaps of pure lightning! Zekrom unfolds massive storm-black wings, locks one piercing, grateful electric gaze straight onto you and your foreign Starter, and rockets straight through Strade Works' reinforced glass skylight into Zenith's thunderheads!]
SE: zekrom_skybreak_roar
[portrait: ROOK, shocked] ...Well. There goes Aurelian Voss's backup battery.
[name: Rook] Wait—red alarms! Containment vent's tripping! Grab the copies and MOVE!
Script: pf_choose(:ch16_zekrom, :freed)
Switch S145 CH16_ZEKROM_DONE = ON. V137 = 6.
```
- **Game Over `GO_OVERTIME` ("Overtime"):** Red containment klaxon screams (`VENT IN THREE... TWO... ONE`). Rook warns you twice to abandon the copier's remaining annex pages (`"No heroics! I'm not saying it a third time!"`). Staying past `ONE` triggers `Prismfall.game_over(:GO_OVERTIME)` *(Epitaph: "You stayed past the whistle. Strade Works issued a statement about an industrial accident.")*. Leaving dives cleanly through the sealing bulkhead!

---

## Ruined Drafting Vault (`405`): **Magnus Strade's Reckoning** (`V137 == 6 → 7`)
```
[Cold rain pours straight through the shattered skylight onto soaked blue schematics. Alone amid the quiet ruin stands MAGNUS STRADE, smoothing one wet page gently with his steel left hand. Rook tenses by the doorway—Magnus doesn't even glance toward the alarm bell.]
[portrait: MAGNUS, neutral] Don't run. I did not call Directorate, and I will not.
[name: Magnus] I build load-bearing steel, not cages. When Aurelian Voss brought me these drawings four years ago, he swore the Arbiter Engine was a Plate stabilizer—a flywheel to bleed off excess resonance so cities stopped shattering.
[portrait: MAGNUS, sad] I discovered the real schematic two years ago. That little black box at the bottom margin.
[name: Magnus] "Calibration Subject: Indefinite Retention."
[portrait: MAGNUS, neutral] I kept drafting the gears anyway—because the math was clean, the Bleed was accelerating, and I told myself one anonymous constant was a tolerable price to save seven kingdoms.
[portrait: MAGNUS, sad] I did not know "Unimprinted-01" was a fifteen-year-old child with mud on their boots until you ran my Crane Bay four hours ago.
[Click, click, click—he winds his silver pocket watch with calm, devastating dignity.]
[portrait: MAGNUS, neutral] Your seals are honest, \PN. My math is compromised. What will you do with me?
```
**MAJOR CHOICE `:ch16_magnus`** *(Alias `:magnus_choice`)*
```
> Expose Magnus publicly to Councillor Renata Sallow and the Accord. (expose)
  Script: pf_choose(:ch16_magnus, :expose)   # sets MAGNUS_EXPOSED!
  [Before dawn at Sallow's airship dock, Councillor Sallow reads the rain-spotted schematics by gas-lamp.]
  [portrait: SALLOW, smug] Oh, Aurelian—you brilliant, arrogant fool. Building a dungeon beneath the Prism Arena? He loses his board seat at nine sharp.
  [At sunrise, Directorate officers snap iron cuffs over Magnus's wrists beneath Voss's plaza screen. He does not resist or bow his head.]
  [portrait: MAGNUS, neutral] Correct. Unpleasant. Entirely within tolerance.
  [Unlocks Sallow's Airship Dock hangout!]
> Appeal to his engineering ethics privately — hold up your designation sheet. (conscience)
  Script: pf_choose(:ch16_magnus, :conscience)   # sets MAGNUS_KEPT_FAITH (pulls Engine governor in Ch21!)
  [You say nothing at all—simply step through the falling rain and hold up the drenched blue sheet reading CALIBRATION SUBJECT: UNIMPRINTED-01 right beneath his eyes.]
  [portrait: MAGNUS, sad] ...One single question left on the ledger, then.
  [name: Magnus] Will I allow a machine bearing my name to kill a child.
  [Click, click, click. He pockets his silver watch and begins quietly gathering the soaked governor blueprints into his steel palm.]
  [portrait: MAGNUS, neutral] Leave Cogsworth before sunrise, \PN. A machine is only as faithful as the hand that cut its safety pins.
  [Unlocks sidequest hangout CB_MAGNUS_CLOCKTOWER on Map 408 — winding Cogsworth's clocks by hand!]
V137 = 7.
```

---

## Cogsworth Plaza: **Operation Clear Air** *(STRICT NO-JOKES ZONE BEGINS! `V137 == 7 → 8`, `S146`)*
```
[STRICT NO-JOKES ZONE BEGINS — ZERO JOKES, ZERO COMIC BUBBLES, ZERO EMOTES THROUGH CHAPTER CLOSE!]
[Past midnight. Third-shift foundry whistles die mid-note across Cogsworth. On every giant plaza screen burns a stark white sunburst over black iron: OPERATION CLEAR AIR.]
[name: Voss (screen)] Since the Fault drained the southern Sump, Nadir's lower wards have descended into lawlessness and Sweetrot trafficking.
[name: Voss (screen)] Tonight, Meridian's Security Directorate restores order to Underveil and Mirefen.
[name: Voss (screen)] Citizens of Zenith, sleep safely behind locked doors. By sunrise, the air will be clear.
[On screen, synchronized columns of Synchro-Collared Bastiodon, Houndoom, and Magnezone strike units march straight into Zenith's heavy freight lifts descending into the dark!]
[portrait: ROOK, shocked] Wait—Mirefen?! Corvin's Quiet Ward is down there—WENLOW'S DOWN THERE!
[Rook hammers his pocket Rotom-relay frantically—only dead white static hisses back from below.]
[portrait: ROOK, panic] Nothing—they jammed every Nadir frequency! Come on, the south freight lift—!
[name: Directorate Officer] [slamming a heavy steel Mandate barricade across the Cogsworth lift-head] Lift shaft sealed under Operation Clear Air! Step back behind the yellow line!
[name: Worker] ...My mum lives two walkways off Mirefen's Infirmary. You're locking us topside while those collared hounds go down?!
[name: Nadir Commuter] My little brother works third shift on Underveil's market stair! Open that gate!
[portrait: ROOK, angry] \PN, if we try forcing that shaft head-on we'll never reach Mirefen before they hit the clinic—my union card opens the service hoist at dawn, wait—Wenlow! Pick up the radio, man!
Switch S146 CH16_PURGE_BEGUN = ON. V137 = 8.
[NA_LIFT_STRIKE and ZE_LETTERS_DOWN collection close permanently here.]
```

---

# INTERLUDE IV — "The Sump Raid" *(Playable as Wenlow! `V137 == 8 → 9` — 100% POKÉMON-NATIVE!)*
*(STRICT NO-JOKES ZONE! Fade to black → Title Card: `INTERLUDE IV — The Sump Raid`. `V119 = 4`: playable charset **Wenlow**, wearing Corvin's too-big apron with his dented bandage tin (`pf_wenlow_tin` from Ch4 Ebbmouth, holding Rotom's Ch8 Polaroid tucked safely beneath the gauze!) tucked in the pocket. Party: Wenlow's devoted **`Chansey` (`Lv 80`, Protect / Soft-Boiled — grown from his Ch4 Ebbmouth baby `Happiny`!)** + Corvin's spare ward team **`Amoonguss` (`80`), `Swalot` (`80`), `Gastrodon` (`80`)**.)*

## Map 223 — Mirefen Infirmary & Quiet Ward (Night Rain)
```
[Rain drums steadily on tin eaves. Behind the hanging glass-bead curtain sleep forty dreaming Fixed patients — Gran Halley with her faithful Growlithe warming her crystal ankles, the ore-miner's gentle Sableye clutching shiny marsh pebbles, and nine-year-old Ama with her clear salt-crystal hair.]
[Wenlow carries three steaming broth trays down the dim aisle—setting every single bowl down cleanly without spilling a drop, Chansey padding softly beside his apron.]
[portrait: WENLOW, happy] Evening rounds, everybody! Mrs. Pell, fresh mint water—don't try hiding your bitter tonic under the pillow, I checked!
[name: Mrs. Pell] Oh, hush, Wenlow—you're turning into Doctor Mott faster than you think!
[name: Old Fisk] [coughing gently from the next cot] Still got that dented tin clicking against your knee, boy? Sounds like an Ebbmouth buoy!
[portrait: WENLOW, happy] Hey, Old Fisk, that tin carries luck! Green bottle for your cough—two spoons, no cheating!
[name: Old Fisk] When Doctor Mott gets back from Cragholm, I'm telling him you actually remembered to salt the broth properly.
[portrait: WENLOW, blush] Aw, don't tell him that—he'll add two more items to my invoice!
[Wenlow parts the glass-bead curtain gently into the Quiet Ward. He pauses by Gran Halley's cot to set a dry towel beneath her sleeping Growlithe, then offers two smooth blue river pebbles to the ore-miner's watchful Sableye.]
[portrait: WENLOW, sad] Good boy, Growlithe—keep Gran's feet nice and warm tonight. And here you go, little guy... two shiny ones from Charwell's bank. You're the best guard in Nadir.
[Moving quietly to the window cot, Wenlow pulls the wool blanket gently up past nine-year-old crystallized Ama's chin, smiling softly in the amber lamplight.]
[portrait: WENLOW, sad] Wait till you wake up, Ama. We're gonna build a sunny clinic right by a real beach—big windows, zero dripping ceilings, and I'm making Dr. Mott sit in the sand every Sunday.
[name: Wenlow] You're gonna see real blue sky, not pipes and steam. I promise.
[if CORVIN_FREED]
  [Wenlow clicks the wall radio key lightly, grinning toward Cragholm's channel.]
  [portrait: WENLOW, neutral] Infirmary to Cragholm deep seams! Doctor, made it down the freight shaft with all four salve crates intact!
  [name: Wenlow] Turned every pillow, fed Gran Halley's Growlithe, even checked the glass ones—still dreaming fine. You never laugh at that joke.
  [name: Wenlow] Oh—and I didn't drop a single tea cup all shift! Write that in the clinic record!
[else]
  [portrait: WENLOW, neutral] Back from the seams, Doctor. Somebody had to keep the kettles lit and turn the glass ones till you come home.
  [name: Wenlow] Didn't spill a single tray tonight, either. You'd be proud of me.
[Suddenly the shelf radio spits violent, terrified static—a Mirefen night-ferryman shouting over roaring alarms!]
[name: Radio] Infirmary! Wenlow, get off the walkway—grey coats poured off the east lift!
[name: Radio] Collared Houndoom and Magnezone sweeping every stilt-house! They've got a Sweetrot arrest list—they're hitting the clinic next!
[name: Mirefen Nurse] [rushing in from the back porch, rain dripping off her sleeves] Wenlow! The skiffs are moored under the rear trapdoor, but the east bridge is already crawling with Bastiodon shields!
[For the first time since Ebbmouth's docks, Wenlow doesn't fumble, doesn't drop a single cup, doesn't stammer. His face settles into that exact calm, unshakeable tide-flat steadiness.]
[portrait: WENLOW, neutral] ...Okay. Okay. Nobody panics. I've read Doctor Mott's whole book twice.
[name: Wenlow] Start loading the walking ward into the skiffs—I'll hide the Sweetrot patients in the Quiet Ward and buy you ten minutes on the planks!
[name: Mirefen Nurse] Ten minutes?! Wenlow, you're seventeen—come on the boat with us!
[portrait: WENLOW, neutral] Somebody has to stay with the forty who can't walk, Mara. Get Mrs. Pell and Old Fisk clear!
[name: Wenlow] Come on, Chansey. Let's get everybody safe.
```

### Interlude Play (`223` & `220` Stilt-Walks — Three Tasks in Any Order)
1. **Evacuate the six walking patients** down the back ladder to waiting marsh skiffs:
   ```
   [name: Mrs. Pell] Is it Nadir's street gangs, boy?
   [portrait: WENLOW, neutral] No, Mrs. Pell. It's Meridian Directorate. Grab Old Fisk's hand and stay low under the tarp.
   [name: Old Fisk] Those topside bastards—coming down here with collars in the rain! Climb down with us, kid!
   [name: Mrs. Pell] ...Oh, stars. That's ten times worse. Come with us, Wenlow!
   [portrait: WENLOW, happy] Right behind you—just have to latch the Quiet Ward doors first! Push off into the reeds!
   ```
2. **Hide four shaking Sweetrot patients** under clean white linen sheets among the forty crystallized sleepers in the Quiet Ward:
   ```
   [name: Shaking Patient] They'll haul us topside to Spire Storage—my hands won't stop trembling—!
   [portrait: WENLOW, neutral] Lie completely still under the sheet and close your eyes. Don't breathe loud.
   [name: Wenlow] Nobody topside ever looks closely at the glass ones. I promise I won't let them pull the curtain.
   ```
3. **Hold the east stilt-walks** against two Directorate Officers (`:CORROSIVE_MIRE`, `Lv 80–81` Synchro-Collared units):
   ```
   [name: Officer Grane] Meridian Security Directorate! Clear the infirmary planks, boy—there's a sanitation warrant!
   [portrait: WENLOW, neutral] These planks hold forty sleeping citizens and an apothecary ward. Turn your squad around!
   BATTLE: TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Grane")   # Mightyena 80, Houndoom 80, Magnezone 81
   [name: Officer Tull] Medic, step aside—your name isn't even on the Sweetrot list!
   [portrait: WENLOW, neutral] Good. I'm not important enough for Meridian's lists—so go back topside!
   BATTLE: TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Tull")    # Arcanine 80, Corviknight 80, Bastiodon 81
   ```

## The Quiet Ward Doorway (`223`) — **Wenlow's Protect Stand (`SUMP-1`)** *(UNPREVENTABLE — 100% POKÉMON-NATIVE!)*
```
[BGM cuts dead. Only cold night rain drumming steadily on the tin roof.]
[The Infirmary front doors burst inward off their hinges! Meridian's iron BASTIODON shield-line locks across the threshold, flanked by snarling Synchro-Collared HOUNDOOM and humming MAGNEZONE strike units—red collar lights pulsing erratically out of sync in the rain!]
[name: Directorate Lieutenant] Operation Clear Air! Sweep every ward and seize all unregistered patients!
[Inside the threshold, Wenlow grips the wooden rails of nine-year-old crystallized AMA's rolling stretcher, backing steadily toward the rear skiff lane while Chansey braces right against his knee.]
[Suddenly the lead MAGNEZONE's overloaded Synchro-Collar sparks blinding crimson—malfunctioning wildly! Its single glowing eye snaps off formation and locks a roaring, overcharged HYPER BEAM / ZAP CANNON straight onto Ama's stretcher!]
[name: Directorate Lieutenant] [horrified, slamming his collar switch] Collar runaway—MAGNEZONE, STAND DOWN! STAND DOWN!
[portrait: WENLOW, panic] Wait—STOP! That's a nine-year-old child! This is a HOSPITAL—!
[CUTSCENE SUMP-1: "Wenlow's Protect Stand" — Zero hesitation. Wenlow throws himself and his bruised CHANSEY squarely in front of Ama's stretcher! Chansey plants both feet hard into the wet timber and throws up a shimmering emerald hex-barrier of PROTECT!]
[portrait: WENLOW, neutral] [voice steady, fierce, completely unafraid—just like Ebbmouth's tide-flats] Remember the Wailmer calf on Mill Quay, girl?
[portrait: WENLOW, angry] Same thing—keep your hands steady, don't let go! Hold it, Chansey—JUST HOLD IT ONE SECOND—!
[The collar-overclocked HYPER BEAM / ZAP CANNON slams straight into the green Protect dome! Hairline white fractures spiderweb violently across the emerald barrier—]
[anim: INSTANT FULL-SCREEN SILENT WHITE-OUT — ALL AUDIO CUTS DEAD FOR 2.5 SECONDS!]
[Slow fade-in onto wet timber planks veiled in drifting grey ash. Zero music. Only three quiet sounds:]
[1. The dying electrical crackle of a burnt-out Synchro-Collar snapping open on the floor as the horrified Directorate squad backs blindly out into the rain.]
[2. Wenlow's dented bandage tin — pf_wenlow_tin, from Ebbmouth's docks — rolling gently to a stop right beside Ama's completely unharmed stretcher.]
[3. Behind the dispensary desk, Wenlow's neat, unbroken tea tray resting completely untouched.]
Script: V119 = 0   # Restore PC party & charset during the fade.
```

---

## **NEW — THE DAWN SILENT SCENE: CORVIN & ROTOM'S POLAROID** *(STRICT NO-JOKES ZONE!)*
```
[ZERO MUSIC. Only cold grey dawn rain dripping off Mirefen's tin eaves.]
[if CORVIN_FREED]
  [First: Cragholm Deep Seams field hospital at midnight. Corvin Mott freezes beside the static-choked radio as a Mirefen fisher whispers: "...Doctor... the boy... the boy held the doorway for Ama..." Pip steps toward him; old Bastian lays one quiet hand on her shoulder and stops her.]
  [FADE TO DAWN — Map 223 Mirefen Infirmary. Empty. Rain-washed light spills through the broken doorframe across quiet, intact cots where all forty dreaming patients—and all four hidden Sweetrot survivors—breathe untouched.]
  [Sitting completely alone on a low wooden stool beside Wenlow's neat, unbroken tea tray is DR. CORVIN MOTT—plague-doctor half-mask resting on the table beside him, bare gaunt hands motionless on his oilcloth knees.]
  [Resting between his knees sits pf_wenlow_tin—Wenlow's dented Ebbmouth bandage tin, its corner scorched black by ozone.]
  [WAIT 40]
  [Corvin's gloved fingers catch on the sticky lid—the lid Wenlow always warned everyone stuck—and gently pry it open.]
  [Inside lie three neatly rolled strips of clean white gauze. Corvin lifts the top roll aside.]
  [Tucked safely underneath lies ONE SLIGHTLY DAMP SQUARE OF THERMAL PHOTO PAPER: ROOK'S EXACT CHAPTER 8 MIREFEN BOARDWALK POLAROID.]
  [Four smiling kids mid-laugh over bowls of terrible 4/10 marsh noodles—YOU, JUNO, ROOK, AND WENLOW grinning ear-to-ear, Chansey waving a wooden spoon, your foreign Starter peeking joyfully over the rim.]
  [Turned over, scrawled in Wenlow's crooked pencil along the white margin: "For when the clinic gets too dark. — W."]
  [WAIT 60 — SIXTY LONG FRAMES OF ABSOLUTE SILENCE.]
  [Corvin stares down at the four smiling faces. One silent tear slips off his jaw onto the oilcloth without a sound.]
  [Slowly, with unbearable gentleness, Corvin folds the Polaroid straight into his breast pocket directly over his heart—lifts his plague-doctor half-mask off the desk—and pulls it back over his face with visibly shaking hands.]
[else]
  [A grey Directorate holding cell at dawn. Corvin sits unmasked, bandaged knuckles resting on his knees. A careless guard chews outside the bars.]
  [name: Guard] Cleared Mirefen last night. Your little clinic. Some medic kid wouldn't get out of the doorway.
  [Later, once the careless guard steps down the corridor, a trembling Mirefen nurse presses pf_wenlow_tin silently through the food slot onto the concrete floor.]
  [Corvin kneels, pries open the sticky dented lid, lifts the white gauze, and pulls out ROOK'S EXACT CHAPTER 8 BOARDWALK POLAROID—staring at the four smiling kids in dead, crushing silence for sixty long frames.]
  [Carefully he slides the photograph inside his shirt over his heart, rises slowly, and walks straight up to the iron bars without a single word. Down the hall, the guard stops chewing.]
```
*(Because Wenlow held the doorway, all forty dreaming patients — including Ama — and all four hidden Sweetrot patients survive untouched. `"Nobody ever looks at the glass ones"` holds true.)*

---

## Cogsworth Supply-Lift at Dawn (`400`): **Descending Into Smoke & Authored PC Grief Beat** (`V137 == 9 → 10`)
```
[Grey dawn over silent smokestacks. Rook stands holding open the iron supply-lift gate, work-coat buttoned high, red-eyed and utterly stripped of every joke he ever owned. On the nearby Center Circular flicker two short messages — Tamsin: "Not Wenlow. Tell me it wasn't Wenlow." Juno: "We're coming down."]
[portrait: ROOK, sad] Heard it over the lift-union band ten minutes ago. Mirefen Infirmary.
[name: Rook] Corvin's kid. He jumped straight in front of an overclocked Magnezone beam for a little girl's stretcher.
[portrait: ROOK, crying] We ate noodles with him on that boardwalk, \PN... Rotom took a picture of him talking about a sunny beach clinic...
[name: Rook] He wasn't even a fighter. He just carried gauze in a dented tin and refused to move.
[AUTHORED PC SPEECH — Post-Wenlow Grief Beat:]
> "He saved every person in that ward. We're not letting Voss call that order."
  \pf[PLAYER, angry] He saved every single person in that ward. We're not letting Voss call this order.
  [portrait: ROOK, neutral] [wiping his sleeve hard across his eyes, jaw locking] ...Yeah. Right. No more waiting for the right camera angle. Let's tear the floor out from under him.
> "I'm not going to forget him. Not one inch of the way to Crownhaven."
  \pf[PLAYER, sad] I'm not going to forget him. Not one inch of the way to Crownhaven.
  [portrait: ROOK, sad] ...Neither am I. Come on—Nyx and Mother Gutter are still holding Underveil down there.
[Rook pulls the heavy iron lift lever.]
[The iron cage drops smoothly through the floor of Zenith. Far below, Nadir's tiered lanterns vanish under straight pillars of grey morning smoke rising from Underveil.]
[Heavy in your Bag sit the Arbiter Blueprints: CALIBRATION SUBJECT: UNIMPRINTED-01.]
V137 = 10. Variable V102 STORY_CHAPTER = 17.
QUEST LOG: "Eighteen Roads" — Descend into Underveil. Nadir is burning. Gym 16 awaits.
```

---

## Event, Sidequest & Roster Checklist (Chapter 16)
- **All 6 Sidequests (`16_SIDEQUESTS_AND_BONDS.md`) Hooked:** `EL_DOLL_WHO_WAITED` (14+ Seals), `ZE_RETURN_TO_SENDER` (14+ Seals), `ZE_LAUREATE` (Zenith), `NA_LIFT_STRIKE` (Midstair, closes at `S146`), `CB_MAGNUS_CLOCKTOWER` (`Map 408`, post-`:conscience`), `CB_ROOK_TAMSIN_3` (Canteen) + `ZE_LETTERS_DOWN` & `AS_FORGE_REMEMBERS` (15+ Seals, `Cameruptite`).
- **Regular Trainers (18, Lv 78–82, Standard Mode):** `801` (4), `811` (3), `400` (2), Gym 15 (6), `403` (3).
- **Major / Boss Fights (Standard Story Mode, Full 6-Mon / Past-Cap):** Gym 15 Magnus (`80–83`, Cap `83`, Ace Mega Metagross), Casting Floor Tag PC + Rook vs. Marchetti + Quent (`84–85`), Zekrom (`85–86`, 3 Bars, `:FACTORY → :SCRAPYARD`), Interlude IV Wenlow vs. Officers Grane & Tull (`80–81`).
