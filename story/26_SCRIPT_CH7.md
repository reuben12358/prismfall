# Script: Chapter 6, part 2 — "What the Sand Kept" (The Brass Road, Duneholt, Gym 5 Sahar, Ossuary of Dunes & K3)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **In the game:** this is **Chapter 6** (`mapgen/layouts/story_ch6.py`, counter `CH6_STEP`), after the Darkened Lumen. Sahar is **Gym 5** (Cap 44); K3 follows her, at Corvin's cap 48.
> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 7 (**Act II — Imprints**, 2026-12-07 Story Reboot).
> **Scope:** **The Brass Road** (`612` Meridian Mainline, `602` Candle Down, `603` The Highwold, `600` The Brass Dunes, `610` Copperdune, `604/605` Static Tunnels [Flash], `601` The Rib Road, `613` Sunbleach Flats), **Duneholt** (`200–209, 214`, Sahar's Fossil Dig Lab & Aquifer Quarter), **Duneholt Sandstone Arena** (`210–213`, **Gym 5 — Sahar Ostrand**, `:DESERT`), **The Marrow Road** (`620`), **Ossuary of Dunes** (`624/625`, living Unown murals, Strength, `K3`), and **Sinkfield** (`628`, `:BLEED`, `GO_SINKFIELD`).
> **Player Level Cap:** **`48`** (unlocks **`52`** upon earning Badge 6, the **Dune Seal**).
> **Past-Cap Law (Act II+):** Drill-Site Clash (`Lv 49–50`), Optional Unown Glyph Swarm (`Lv 50`), and **Rival Clash `K3` Kestrel Vane (`Lv 47–50` vs. Cap `48`, evolved Doublade!)**.
> **Traveling Crew:** **PC + Juno + Rook** (off-camera in a plain hooded jacket!). **Juno ↔ Kestrel Truce** blossoms at the Ossuary!
> **Sources:** `00_OVERVIEW.md`, `03_CAST.md`, `05_ACT_II.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch7_drillsite`, `:ch7_kestrel_rumor`, `GO_SINKFIELD`), `15_COMEDY.md` (Ch7 `"Lecture, Archaeological"`), `16_SIDEQUESTS_AND_BONDS.md` (`OS_OCTAVE_NOON_BELL`, `OS_KEVIN`, `OS_RIDDLE_CARAVAN`, `OS_TOMB_FREIGHT`, `OS_UNOWN_MURALS`, `CB_JUNO_KESTREL_2`, `PD_RUNERIGUS_SLAB`).

## Conventions
- **Portrait Cast (Multi-Expression `CAST`):** Juno, Rook, Sahar, Kestrel, Voss, Larch (Gale Post).
- **Plain `[name: X]`:** Caravan-mothers, Dig Lab interns, Sona (Eevee Octave), Nadim, Directorate Sergeant & Officers, Hollow Liberators, Gale Post Courier, all route/town NPCs.
- **Gym Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_SAHAR), double: false)`.
- **Counter:** `V127` (`CH7_STEP`): `0` leaving Lumen · `1` Meridian Mainline Mandate Checkpoint · `2` arrived in Duneholt & Dig Lab · `3` Drill-Site Crisis (`:ch7_drillsite`) · `4` Gym 5 won (`Dune Seal`, Cap `52`, `Strength`) · `5` Ossuary opened & living Unown murals (`S116`, Duneholt Rubbing, Groudon tremor) · `6` `"Lecture, Archaeological"` & `K3` (`S117`, `:ch7_kestrel_rumor`, Juno↔Kestrel truce) · `7` Rowan's letter & Mirefen call (`V102 = 8`).

---

# CHAPTER 6 (part 2) — "What the Sand Kept"

**Chapter start:** `V102 = 7`, `V127 = 0`.
`CHAPTER CARD: Chapter 7, "What the Sand Kept".`
PC, Juno, and hooded Rook walk north out of Lumen Concourse onto the Meridian Mainline service road.

## Map 612 — The Meridian Mainline (`:MOUNTAIN`)
```
ROAD SIGN: THE MERIDIAN MAINLINE — ↓ Lumen City · ↑ Candle Down & Crown Road. Keep off the rails.
(Zenith's brass-and-iron railway climbs the plateau's north lip. Sunburst freight trains clatter overhead. Rook's pocket Rotom-relay buzzes once; he pulls it out and grins.)
[portrait: ROOK, happy] Text from Tamsin: "Did you pack extra socks or just hair gel?"
[portrait: JUNO, smug] Well? Did you?
[portrait: ROOK, panic] [emote: sweat] ...Please don't tell her it's mostly hair gel.
```
**EV "The Mandate Checkpoint"** (signal gantries; touch, `V127 == 0 → 1`)
```
(A white-and-gold Accord Mandate barrier blocks the road. A scanner plate hums on a brass post beside two Directorate officers.)
[name: Directorate Officer] Mandate checkpoint. Papers and tint. Hand on the plate.
[name: Drover] Two weeks ago this was a public road.
[name: Directorate Officer] It's still a road, sir. Just one with a ledger.
(You press your palm to the plate.)
SE: High Porygon static chime — readout flashes NULL.
[name: Directorate Officer] ...Hold on. Let me check the dispatch list.
[if :ch5_lowlight_testimony == :someone_else]
  [name: Directorate Officer] Flagged by Special Accounts. "Do not obstruct. Log heading."
  [name: Directorate Officer] So I'm letting you through — and logging you north.
[else]
  [name: Directorate Officer] Chair's guest list from the Gala. Go on through.
  [name: Directorate Officer] ...And I'm sorry about Lowlight. My cousin worked the third tier.
(The barrier rises. Rook keeps his hood low and Rotom silent until you clear the gantries.)
V127 = 1.
```

## Maps 602–603 — Candle Down & The Highwold (`:MEADOW`)
```
(Map 602 — Candle Down. White-stone cairns line the Crownwall's east face. Every single niche holds twelve burning candles.)
[name: Pilgrim] Every cairn from here to Kingsmead has twelve candles on it now.
[name: Pilgrim] I didn't know any of those folks in Lowlight. Somebody ought to count them anyway.
BIG CAIRN (at the wall gap): Far through the notch in the white wall, something glitters like frost on glass.
[name: Old Pilgrim] That's the Scar. From the Glassfall ten years back. Forty of them inside.
[name: Old Pilgrim] The Accord says lighting candles for those isn't encouraged.

(Map 603 — The Highwold. Eighteen weathered standing stones circle a flat, unmarked center slab.)
[name: Shepherd] My Wooloo won't graze inside the ring. Never have.
[name: Shepherd] Eighteen stones worn smooth by hands. Nobody ever touches the blank one in the middle.
```

## Maps 600, 610, 604/605, 601, 613 — The Brass Dunes to Sunbleach Flats (`:DESERT`)
```
(Map 600 — The Brass Dunes. Meridian's elevated viaduct simply ends mid-air over rolling red dunes. Fossil ribs big as houses arch across caravan camps.)
[portrait: ROOK, panic] [emote: sweat] Oh, great. Five steps in and my sneakers are already full of sand.
[portrait: JUNO, happy] Look! Wild Cacturne! Did you know they stand completely still by day to conserve moisture—
[portrait: ROOK, deadpan] Juno, if you say "photosynthesis" while I'm sweating through a hoodie, I'm fainting.
```
*(Map `610` Copperdune hooks **`OS_RIDDLE_CARAVAN`** [Riddle Trader] and **`OS_TOMB_FREIGHT`** [caravan freight dispute]. Maps `604/605` Static Tunnels require **Flash** from Gym 4. Map `613` Sunbleach Flats branches to the Temple of the Noon Sun for **`OS_OCTAVE_NOON_BELL`**, Eevee Octave 4 of 8 — Sona and her Espeon!)*
```
(Map 601 — The Rib Road. Caravan wagons wait beside dry stone cisterns.)
[name: Caravan-Mother] Three western wells changed hands twice this month.
[name: Caravan-Mother] Ashkaar dragon-riders claim them on Tuesdays; Isenmar sleds freeze them by Friday.
[name: Caravan-Mother] And Prince-Elector Kassan takes gold from both while our Sandile dig for dust.
```
*(War Seed #2 — Ossaria's frontier wells already contested between Ashkaar and Isenmar!)*

## Duneholt (`200–209, 214`) — The Sinking Aquifer & Fossil Dig Lab

### Map 203 — Duneholt Sandgate (arrival autorun, `V127 == 1 → 2`)
```
(Sandstone terraces ring a colossal central well shaft. Deep below, Meridian's iron drilling rig groans; every ten seconds a plume of hot dry steam rises out of the pit.)
NOTICE BOARD: "AQUIFER CONSERVATION — BY ORDER OF PRINCE-ELECTOR IDRIS KASSAN."
  Pasted squarely over it: "DEEP-BORE PERMIT 19 — MERIDIAN CONCORD — MANDATE PRIORITY."
[name: Water-Carrier] Water table dropped another three rungs since Monday.
[name: Water-Carrier] Kassan leased our deep well to Meridian without even telling Warden Sahar!
```

### Map 209 — Sahar's Fossil Dig Lab
*(Fossil Revival opens here! Also hooks **`OS_KEVIN`** [Dig Lab intern's lost fossil] and **`PD_RUNERIGUS_SLAB`** [reassembling a cursed ancient clay slab without waking its vengeful spirit — rewards `Event Galarian Yamask`].)*
```
(Brushes, rock-hammers, illuminated fossil tables, and a Claydol serenely levitating three crates of core samples. A sharp-eyed woman in a sand-colored keffiyeh and wire spectacles studies a scorched ammonite fossil.)
[portrait: SAHAR, neutral] Ah. The Unimprinted traveler, Verdance's walking encyclopedia, and Lumen's missing star.
[portrait: ROOK, shocked] [emote: jolt] Hey! I'm wearing a hood! How'd you—
[portrait: SAHAR, smug] Boy, you're wearing neon-soled sneakers in a sandstone quarry.
[name: Sahar] I'm Sahar Ostrand, Ground Warden. Welcome to Duneholt — mind where you step.
[name: Sahar] Look at this bedrock core from fifty fathoms down. See the glassy ridge beside the salt?
[portrait: JUNO, neutral] Heat scarring... AND ocean salt? In the middle of Ossaria's desert?
[portrait: SAHAR, neutral] Prehistoric. Old Ossarian tablets call it the Year of Two Weathers.
[name: Sahar] Sea and land tore this coast in half long before King Aurelius ever forged a chain.
[name: Sahar] And now Meridian's deep drills are hammering straight into that same fault-line.
(A sudden shudder rattles the clay pots on the lab shelves. Shouts erupt outside near the Aquifer Quarter!)
[name: Dig Intern] Warden! Trouble at the Aquifer rig! The Hollow cut the drill collars!
[portrait: SAHAR, angry] Wonderful. Come on, you three — before the Directorate turns a blowout into a riot.
V127 = 2.
```

## Map 204 — The Aquifer Quarter: **"The Deep-Works"** (`:ch7_drillsite`; `V127 == 2 → 3`)
```
(Around the sinking well, steam vents scream! Three Hollow liberators have shattered the iron Lattice-collars binding an exhausted Excadrill and three Drilbur forced to bore Meridian's aquifer shaft. Without their collars, the panicked Ground-types burrow wildly, triggering a scalding geothermal steam-blowout!)
(A squad of white-and-gold Directorate Officers advances down the ramp, herding two local caravan teenagers who helped pull the Drilbur clear.)
[name: Hollow Liberator] Look at their claws! Meridian ran these Excadrill sixteen hours straight!
[name: Directorate Sergeant] Mandate sabotage! Arrest the liberators AND the locals aiding them!
[name: Caravan-Mother] Those are my boys! They were pulling the Drilbur out of the scalding steam!
[portrait: ROOK, angry] That's not a drill rig — that's a Synchro-Collar trap!
[portrait: SAHAR, neutral] Hold! I am Warden of Duneholt. Nobody arrests caravan children on my sand.
[name: Directorate Sergeant] With respect, Warden, Prince-Elector Kassan signed the Mandate lease!
[name: Directorate Sergeant] Stand aside or be logged as obstructing Meridian infrastructure!
(Sahar glances at you — her eyes calm, sharp, measuring what you choose.)
```
**CHOICE `:ch7_drillsite`** *(Compatibility key `:ch6_drillsite` also synced)*
```
> Help the Hollow shepherd the freed Excadrill and Drilbur into the dunes! (hollow)
  Script: pf_choose(:ch7_drillsite, :hollow)
  [portrait: JUNO, angry] The Pokémon are choking on steam! Clear the ramp!
  [name: Directorate Sergeant] Obstruction confirmed! Engage the Unimprinted!
  WARNING: PAST-CAP ENCOUNTER! Directorate Sergeant fields Lv 49–50 Pokémon (Player Cap: 48)!
  BATTLE: MERIDIAN_DIRECTORATE "Sergeant" (Magnezone 49, Pawniard/Bisharp 49, Electivire 50) on :DESERT.
  (WIN: The freed Excadrill and Drilbur dive safely into cool red dunes while the Hollow slip away. +2 Hollow, -2 Meridian; triggers Directorate canyon ambush in Ch8!)
  [portrait: SAHAR, neutral] Reckless... and honest. The desert remembers who unchained it.
> Help the Directorate stabilize the rig's pressure valves first. (directorate)
  Script: pf_choose(:ch7_drillsite, :directorate)
  [name: Hollow Liberator] You're siding with the drillers?! Fine — step back!
  WARNING: PAST-CAP ENCOUNTER! Hollow Liberator fields Lv 49–50 Pokémon (Player Cap: 48)!
  BATTLE: HOLLOW_GRUNT_M "Liberator" (Krookodile 49, Excadrill 49, Zoroark 50) on :DESERT.
  (WIN: Steam vents close cleanly; the youths are released with warnings. The Sergeant hands you a brass MANDATE PASS. +2 Meridian, -2 Hollow; COSTS Sahar's Act V Consent!)
  [portrait: SAHAR, sad] Efficient. Meridian will send you a lovely pin. Don't expect my well to thank you.
> Have Sahar invoke Warden's Sanctuary over the youths and freed Pokémon! (sanctuary)
  Script: pf_choose(:ch7_drillsite, :sanctuary)
  [portrait: SAHAR, happy] Ha! Somebody read the Concordance charter!
  (Sahar plants her iron survey staff into the sandstone. Claydol's eyes flare ancient gold, ringing the youths and freed Drilbur in a shimmering Accord boundary!)
  [portrait: SAHAR, angry] By Article One of the Accord, I declare Warden's Sanctuary over this well!
  [name: Sahar] You touch one child or one Excadrill inside this ring and you answer to Crownhaven!
  [name: Directorate Sergeant] ...Tch. We're logging this, Ostrand. Squad — fall back!
  (+2 Accord, +1 Sahar! Directorate retreats seething; the freed Drilbur bow once to you and vanish into the dunes.)
```
```
[portrait: SAHAR, neutral] Enough politics for one afternoon. Let the sand settle—it's better at patience than any of us.
[name: Sahar] Come to the Sandstone Arena when you're dusted off. Let's see if your footing holds.
V127 = 3.
QUEST LOG: "What the Sand Kept" — Challenge Warden Sahar Ostrand at Duneholt's Sandstone Arena (210–213) for the Dune Seal.
```

### EV "NEW — Voss's Duneholt Oasis Tea" (Map 204/205, Quiet Sandstone Cistern Terrace · Dusk · ZERO Guards, ZERO Battle!)
```
[Amber dusk settles over Duneholt's upper cistern wall. Juno lingers back by the Dig Lab steps tending a scraped Drilbur while you and hooded Rook cross the quiet date-palm terrace overlooking the deep-works.]
[Sitting alone on a weathered sandstone bench—no Directorate escorts, no iron Bastiodon, not even Calla Wren—is AURELIAN VOSS in dusty travel boots and rolled-up shirtsleeves. Between his knees steams a battered tin kettle beside three plain clay cups and a sprig of desert mint.]
[portrait: ROOK, shocked] [stepping instantly half a pace in front of you, hand flying to Rotom's Ball] Voss?! Where are your guards?!
[portrait: VOSS, happy] Sent them back to the railhead two hours ago, Rook. Sit down. Nobody is arresting anyone over mint tea.
[name: Voss] And take that hood down before you melt in Ossarian heat. You've got desert dust in your hair anyway.
[Voss pours two clay cups with slow, practiced care—steam smelling clean of crushed mint and hot rock—and slides one gently toward you and one toward Rook.]
[portrait: ROOK, angry] I'm not drinking your tea, Chairman. I just watched your collared drill rigs blow scalding steam at kids down there!
[portrait: VOSS, sad] ...I heard. The field foreman exceeded the bore schedule by six hours. He's already been relieved of his commission.
[name: Voss] How is your father's knee, Rook? Still acting up whenever Zenith's fog drops down to fourth tier?
[Rook freezes completely—caught off guard by the sheer quiet warmth of the question.]
[portrait: ROOK, shocked] ...What? How do you even—
[portrait: VOSS, neutral] Calder & Sons Appliances, corner of Fourth and Brass. Your mother kept a dented copper coffee pot behind the counter that whistled flat on B-minor.
[name: Voss] She fixed my linesman's soldering iron for free in AF 291 when I couldn't pay rent. I didn't buy your family's debt because I wanted a billboard, Rook.
[portrait: VOSS, sad] I bought it because your father shouldn't have lost his shop to a rate spike I failed to smooth out in time.
[portrait: ROOK, sad] ...Don't. Don't stand there talking like a neighbor when Dex is standing frozen in glass under your Spire.
[Voss lowers his clay cup gently onto the stone. For one heartbeat, genuine grief—not theater—crosses his eyes.]
[portrait: VOSS, sad] Twelve citizens in Lowlight. I memorized all twelve names before sunrise.
[name: Voss] Now let me show you a different list, \PN—since Imelda always prefers starting in the middle of the story.
[From inside his plain wool coat, Voss draws a worn, salt-stained Accord public health ledger—NOT a Meridian brochure—and opens it flat across the sandstone bench between you and Rook.]
[LEDGER: "ISENMAR REGIONAL MORTALITY REGISTER — RIMEHOLT HARBOUR & NET ROW, AF 286–295."]
[portrait: VOSS, neutral] Read column three. Before Meridian built Rimeholt's geothermal heating Lattice: four hundred and twelve elders and infants lost to February frost in a single bad winter.
[name: Voss] Now turn the page to AF 295—the first winter our coils held forty degrees across Lake Rime. Eleven.
[portrait: ROOK, shocked] ...Four hundred down to eleven...?
[portrait: VOSS, neutral] A forest burns deadwood to feed its saplings, \PN. A river cuts granite to reach the sea.
[name: Voss] Nothing that keeps millions of people alive runs at zero friction. Every turbine wears its bearings; every fire spends its timber.
[portrait: VOSS, sad] Imelda told you what the Lattice costs.
[name: Voss] Did she tell you what turning it off costs?
[Silence wraps the desert terrace. Far below, Duneholt's water-carriers clink empty clay jugs up the dry stairs.]
> "Saving Rimeholt doesn't justify chaining Pokémon or freezing Lowlight."
  pf_bond_add(:VOSS, +1)
  [portrait: VOSS, neutral] Good. Hold onto that anger—it means you aren't numb yet.
  [name: Voss] Just ask yourself how many mothers in Rimeholt would trade their baby's crib for cleaner ethics.
> "Then why hide the Bleed? Why lie to the people paying the price?"
  pf_bond_add(:VOSS, +2)
  [portrait: VOSS, sad] ...Because panic shuts the turbines before the replacement is finished.
  [name: Voss] One more autumn, \PN. Once the engine finishes, nobody freezes AND nobody turns to glass.
> Say nothing—keep staring at the ledger numbers.
  pf_bond_add(:VOSS, +1)
  [portrait: VOSS, neutral] Take your time with those figures. Most people look away after line four.
[Voss closes the salt-stained ledger gently, rises, and sets his chipped enamel mug neatly beside the cooling tin kettle.]
[portrait: VOSS, happy] Keep the tea—mint settles desert dust. And tell your parents hello when you're ready to call home, Rook.
[name: Voss] Good luck against Sahar, \PN. She doesn't forgive sloppy footwork.
MOVE: Aurelian Voss strolls calmly down the sandstone steps toward the railhead—completely unguarded, vanishing into the violet dusk.
[WAIT 40]
[portrait: ROOK, sad] ...I hate him. Tell me I still get to hate him.
[name: Rook] Because... stars, \PN. Those Rimeholt numbers had Accord seals stamped on every single page.
[name: Rook] What if he's half-right?!
```

## Maps 210–213 — Duneholt Sandstone Arena (**Gym 5 — Warden Sahar Ostrand**, Cap `48`, `:DESERT`)
```
(A sunken terraced excavation ringed with sandstone reliefs. Shifting sand-sluices expose buried ancient stepping-stones across three stratified gallery tiers.)
[name: Gym Guide] Sandstorm country, challenger! Sahar fights like an archaeologist — patient, heavy, and ancient!
```
### Map 213 — Excavation Floor: **Warden Sahar Ostrand** (`V127 == 3 → 4`)
```
[portrait: SAHAR, neutral] Sand remembers everything people try to bury, \PN.
[if :ch7_drillsite == :directorate]
  [portrait: SAHAR, sad] Even the bargains you strike to keep a machine running.
[else]
  [portrait: SAHAR, happy] Today it saw you stand your ground. Now let's see if you survive mine!
```
```
BATTLE: LEADER_SAHAR "Warden Sahar" (Single Battle — Cap 48 — LOCKED 6-MON TEAM)
  Hippowdon (45) · Runerigus (46) · Sandaconda (46) · Krookodile (47) · Flygon (47) · Ace: Claydol (48)
Field: :DESERT.
Ace Line (sending out Claydol):
  [portrait: SAHAR, happy] Twenty thousand years of baked clay and patient earth! Show them, Claydol!
LoseText: "Hah. Good bedrock under those boots."
```
```
(WIN:)
[portrait: SAHAR, happy] Cleanly done. You didn't fight the sand — you read it.
[name: Sahar] Take the Dune Seal. You've earned the right to walk deeper.
(Received: DUNE SEAL — Badge 6! Player Level Cap raised to 52!)
SE: The Meridian Badge Case chimes SIX ascending notes — clear, unmistakable, resonating in the dry air.
[portrait: ROOK, neutral] Six notes now. Definitely louder than Lumen.
[portrait: SAHAR, neutral] Take HM Strength from my excavators outside as well.
[name: Sahar] And meet me east on the Marrow Road, beneath the great fossil skull.
[portrait: SAHAR, sad] A dune-shift uncovered a door I sealed ten years ago.
[name: Sahar] It's time somebody besides me saw what's behind it.
(Received: HM STRENGTH + TM83 Bulldoze!)
V127 = 4.
```

## Maps 620, 624/625 — The Marrow Road & **Ossuary of Dunes** (Living `Unown` Murals & Groudon Tremor; `V127 == 4 → 5`)
```
(Map 620 — The Marrow Road. Beneath a colossal sun-bleached fossil skull, stone doors carved with circular Aurel sigils stand half-excavated. Sahar waits with a hooded oil lamp.)
[portrait: SAHAR, sad] I opened this temple in AF 281.
[name: Sahar] Sent one telegram to Crownhaven. Sovereign Valen rode down in person to order it sealed.
[name: Sahar] "Velmora isn't ready for what Aurelius built," he told me.
[name: Sahar] So I buried it. Step inside, \PN.
```
```
(Map 624/625 — Ossuary of Dunes. Cool dark sandstone halls lined with silent, eye-shaped glyphs. Strength boulders guard the inner sanctuary.)
(The instant you cross the threshold, your sternum scar pulses faintly white — and the carved walls BEGIN TO MOVE!)
SE: Dozens of soft, resonant chimes ripple through the dark!
[portrait: JUNO, shocked] [emote: exclaim] The carvings are peeling off the stone! Those are—
[portrait: SAHAR, shocked] Unown! Hundreds of them! They've been dormant for ten years!
[portrait: ROOK, panic] Why are they all staring at \PN's chest?!
(Living swarms of Unown drift across the chamber in glowing ribbons, locking into four towering luminous reliefs across the sanctuary wall!)
```
- **MURAL 1 (inspect):** *A tall king wearing a sunburst crown — King Aurelius Aurel, holding an eighteen-linked golden chain.*
  - `[portrait: JUNO, shocked] Wait... that's Act II of Dorian's banned play! "The Gilded King" word for word!`
- **MURAL 2 (inspect):** *Two colossal titans — crimson earth and sapphire ocean — tearing a prehistoric coast apart beneath boiling clouds.*
  - `[portrait: SAHAR, neutral] The Year of Two Weathers. Groudon of the deep magma... and Kyogre of the frozen sea.`
- **MURAL 3 (inspect):** *The eighteen-locked Gilded Chain snapping shut around a blinding four-legged god of light.*
  - `[portrait: ROOK, sad] He didn't pray to Arceus. He tried to leash it.`
- **MURAL 4 (inspect):** *The radiant god shattering itself into eighteen blazing Plates to escape the chain — as Aurelius's golden capital collapses beneath the cliffs into the sea.*
  - `[portrait: SAHAR, sad] I buried the truth once because I was told to.`
  - `[name: Sahar] The sand dug it up. I won't argue with sand twice.`
  - `(Sahar presses charcoal paper cleanly over the relief and rolls it into your satchel.)`
  - `(Received: Key Item — DUNEHOLT RUBBING! Unlocks special dialogue with Dorian, Larch, and Bastian!)`
  - *(Sidequest **`OS_UNOWN_MURALS`** — Optional Multi-Bar Boss: **Unown Glyph Swarm [Lv 50 vs. Cap 48]** in inner chamber 625 awards **Unown Report**!)*

```
(Suddenly — a deep, bone-rattling VOLCANIC TREMOR rolls up straight through the sandstone floor!)
SE: Deep subterranean roar + 6 px screen shake!
(Wild Trapinch, Sandile, and a panicked Hippowdon bolt past you out of the lower dark shafts, fleeing toward the daylight! For two seconds, a wave of blistering crimson heat rises through the cracks beneath your boots!)
[portrait: ROOK, panic] Whoa—! Was that Meridian's drill rig?!
[portrait: SAHAR, sad] No drill on earth breathes heat like that.
[name: Sahar] Something red and very old just turned over in its sleep beneath Ossaria.
[name: Sahar] Out. Quickly — before the skull-arch shifts!
Switch S116 CH7_MURALS_DONE = ON. V127 = 5.
```

## Map 620 — Ossuary Skull Gate: **"Lecture, Archaeological"** & Rival Clash **`K3`** (`Lv 47–50` vs. Cap `48`!)
*(Comedy Scene Ch7 from `15_COMEDY.md` bridges straight into `K3` and the Juno↔Kestrel Truce!)*
```
(Outside the skull gate in late afternoon gold. Sahar wipes her spectacles and stares at the cracked entrance lintel.)
[portrait: SAHAR, neutral] That temple seal was three hundred years old.
[name: Sahar] It took nine excavators and a Claydol four months to shift it in AF 281.
[portrait: SAHAR, deadpan] You leaned on it.
> It was loose.
  [portrait: SAHAR, deadpan] Things are not "loose" around you. Things GIVE UP.
> The Unown opened it.
  [portrait: SAHAR, deadpan] Because you leaned on it!
[portrait: ROOK, panic] [emote: sweat] *(dumping half a dune out of his sneaker)* Can the desert give up on being inside my socks next?!
(A shadow drops lightly off the giant skull's brow onto the chalk sand — black coat flapping, steel ringing softly at his hip.)
[portrait: KESTREL, smug] Told you. Rivers. Plates. Doors. Me. Twice.
[portrait: SAHAR, shocked] [emote: question] ...Twice?
[portrait: KESTREL, deadpan] Don't.
(Sahar chuckles quietly, nods once to you, and heads back toward Duneholt's well to check the tremor damage.)
```
```
(Kestrel steps forward, eyes locked on you. A pair of crossed steel blades — an evolved DOUBLADE — glides silently out from behind his coat, blue sashes vibrating restlessly.)
[portrait: KESTREL, neutral] You found the Hollow trail too? Good. Saves me hunting you down.
[portrait: JUNO, neutral] Kestrel — wait, your Honedge evolved!
[portrait: KESTREL, angry] Doublade. And I'm done losing by inches while everybody hides things behind polite smiles.
[name: Kestrel] Show me what six badges look like, ferry kid!
```
```
WARNING: PAST-CAP RIVAL CLASH! Kestrel Vane fields Lv 47–50 Pokémon (Player Cap: 48)!
BATTLE: RIVAL_KESTREL "Kestrel" (K3 — Full 6-Mon Team — Past-Cap Lv 47–50!)
  Staraptor (47) · Scyther (48) · Sneasel (48) · Counter-Starter (49) · Zweilous (49) · Ace: Doublade (50)
Field: :DESERT.
Ace Line (Doublade clashes its twin blades; its blue sash still flickers warily around Kestrel's tense grip):
  [portrait: KESTREL, angry] Stop hesitating, Doublade! Cut straight through!
LoseText: "...Still not close enough."
```
```
(WIN: Kestrel recalls Doublade slowly, sits down on a bleached fossil rib with his back to the skull, and stares at his knuckles. Slowly he pulls a folded strip of black lace with a silver ghost-lantern hem from inside his coat.)
[portrait: KESTREL, sad] Gran's trunk. My mother's Warden veil.
[name: Kestrel] Kept it unlocked for six years and never said a word.
[portrait: KESTREL, angry] Everyone keeps telling me to let her go.
[name: Kestrel] They sent an empty pine box from exile. Nobody saw a body.
[portrait: KESTREL, sad] And now every tavern from Ebbmouth to Duneholt is whispering it.
[name: Kestrel] The Mourner talks like her. Moves like her. Knows Accord secrets only a Warden would know.
[name: Kestrel] It's Morwen Vane under that ash-bark mask. It HAS to be.
(Silence falls over the red sand. Rook glances down respectfully. Juno takes one quiet step forward — no sarcasm, no defense.)
[portrait: JUNO, sad] I still water a tree every summer hoping my aunt wakes up.
[name: Juno] Twelve years, and I still check if a leaf moved.
[name: Juno] You're not crazy for hoping, Kestrel.
(Kestrel stares up at Juno — his sharp mask cracking open for the first time since Ferrow's Landing. He has no comeback at all.)
[portrait: KESTREL, shocked] ...You're supposed to argue with me, Hale.
[portrait: JUNO, happy] Too tired today. Sit by the fire with us for five minutes?
(Kestrel looks back at you — raw, guarded, waiting to hear what YOU think.)
```
**CHOICE `:ch7_kestrel_rumor`** *(Compatibility key `:ch6_kestrel_rumor` also synced)*
```
> Then go find out for yourself. (encourage)
  Script: pf_choose(:ch7_kestrel_rumor, :encourage)
  [portrait: KESTREL, shocked] [emote: jolt] ...You think it could be her.
  [portrait: KESTREL, happy] Everybody else says "let go." You said "go." Then I'm going.
  (+2 Kestrel now; sharper heartbreak at Ironreach when Rowan is unmasked!)
> It might not be her, Kestrel. (warn)
  Script: pf_choose(:ch7_kestrel_rumor, :warn)
  [portrait: KESTREL, angry] I know it might not be her! Don't you think I know?!
  [portrait: KESTREL, sad] ...I just need it not to be nobody.
  (-1 Kestrel now; +2 earned respect at Ironreach: "You said it might not be. I hate that you were right.")
> ... (silent)
  Script: pf_choose(:ch7_kestrel_rumor, :silent)
  [portrait: KESTREL, sad] Yeah. Quiet, just like Gran.
(All:)
[portrait: KESTREL, neutral] Hollow runners went south down the Leach Road toward Mirefen.
[name: Kestrel] I'll see you in Nadir. Don't trip on your sneakers, Lumen.
[portrait: ROOK, deadpan] Oh, he's got jokes now. Progress!
Switch S117 CH7_K3_DONE = ON. V127 = 6.
```
*(Optional Companion Bond Scene **`CB_JUNO_KESTREL_2` — "Two Ghosts in the Sand"**: interact with the twilight campfire outside the Ossuary before leaving `620` to hear Juno and Kestrel trade quiet stories of Aunt Elin and Morwen Vane — unlocks `+2 Juno, +2 Kestrel`!)*

## Map 628 — Sinkfield (Optional `:BLEED` — Game Over **`GO_SINKFIELD`**)
```
Script: Prismfall.checkpoint
(Collapsed farmland where the dropping aquifer and Earth Imprint turned sand into patient, shifting liquid. Stepping stones of bleached fossil ribs cross the pit.)
NOTE PINNED TO FIRST RIB (Sahar's handwriting): "Walk the bones. Never the sand. Saying it a third time because I've buried folks who only heard it twice."
(Halfway across, a dropped sandal sinks slowly out of sight into warm sand.)
GLINT (two tiles off the fossil ribs): Something glints brightly out on the open sand.
> Step off the bones to grab it.
  > Really? Sahar warned you three times.
    > Step off.
      (Your boot sinks to the ankle. Then the knee. The sand is warm, and completely patient.)
      Script: Prismfall.game_over(:GO_SINKFIELD)
      # Epitaph: "The desert kept you. Somewhere else."
    > Stay on the bones.
> Stay on the bones.
```

## Map 620 — Ossuary Skull Gate at Dusk: **The Prince-Elector** *(Voice-Polished — story weak-spot fix #3, design/STORY_WEAK_SPOTS.md)*
```
[Dusk on the Skull Gate. Ossarian lancers line the limestone stair with Sandaconda coiled at heel. Between them climbs PRINCE-ELECTOR IDRIS KASSAN, silk sand-veil lowered, a brass aquifer slide rule clipped where a sword belongs.]
[name: Idris] Warden Ostrand. The Unown are awake, the deep-drill is rattling our wells, and half of Duneholt heard you confess on these steps.
[name: Idris] Seal the gate again. Call it dig safety if you like.
[portrait: SAHAR, angry] I sealed it once because a man in white asked nicely. I'm not burying it twice for a veil and a slide rule.
[Idris studies her for a quiet beat, then turns his dark, measuring eyes onto you.]
[name: Idris] Ossaria buys half its water off Meridian contracts, traveler. Every mural you scrape clean raises the price of a cup in Duneholt.
[He glances down into the dark stair where faint chalk-white glyphs pulse like heat lightning, and exhales once through his nose.]
[name: Idris] ...Leave the gate open. Double lancers on the stair, dusk to dawn.
[name: Idris] If the Unown have a warning for this desert, I'd rather read it before Voss sends an invoice.
[Idris turns back down the limestone steps. At the landing he pauses without looking round.]
[name: Idris] Warden. Thank you for not obeying me.
```
- **Kaito, on the Center Circular** *(Voice-Polished — story weak-spot fix #5; Marrowgate foreshadowing)* (pings as you approach Duneholt's Pokémon Center after the gate scene):
  ```
  [Your Center Circular buzzes once — a terse text dispatch from Ferrow's Landing.]
  [portrait: KAITO, neutral] Heard the Ossuary has iron doors. If anyone's still behind them, open them. — K.
  ```

## Chapter 7 Close — Duneholt Pokémon Center (`201`) (`V127 == 6 → 7`)
```
(A windblown Gale Post courier hands Juno a sealed packet smelling faintly of Verdance loam.)
[portrait: JUNO, happy] A letter from Uncle Rowan — AND an order from Dr. Corvin Mott in Mirefen!
(Juno opens Rowan's letter first; her smile slows halfway down the page.)
[portrait: JUNO, neutral] Huh... that's weird.
[name: Juno] Uncle Rowan says he scalded his left palm on the tea kettle the night Lumen went dark.
[name: Juno] He's made tea every morning for forty years without a scratch.
[portrait: JUNO, happy] Oh well! Dr. Mott says his Quiet Ward in Mirefen needs fresh Verdance seed stock right away!
[portrait: ROOK, neutral] Mirefen's down under Zenith's overhang, right? Nadir?
[portrait: JUNO, happy] Yep! South down the Leach Road and down the Gutterfall lift!
[name: Juno] Plus — remember Wenlow from Ebbmouth's docks? He wrote that Dr. Mott took him on as an apprentice!
[portrait: ROOK, happy] Lead the way, team. Anything with less sand in my socks sounds like paradise!
QUEST LOG: "Eighteen Roads" — Travel south down the Leach Road with Juno and Rook into Nadir's Mirefen (Gym 6 — Dr. Corvin Mott, Cap 52).
V127 = 7. V102 STORY_CHAPTER = 8.
```

---

## Sidequests & Map Events Checklist (Chapter 7 — `7` Quests)
1. **`OS_OCTAVE_NOON_BELL`** (`Map 613` → Noon Sun Temple): Eevee Octave 4 of 8 — Sona & `Espeon`.
2. **`OS_KEVIN`** (`Map 209` Dig Lab): Help intern Kevin locate his missing fossil core.
3. **`OS_RIDDLE_CARAVAN`** (`Map 610` Copperdune): Answer the bone-caravan's three Ossarian riddles.
4. **`OS_TOMB_FREIGHT`** (`Map 610` Copperdune): Mediate a caravan freight dispute along the Rib Road.
5. **`OS_UNOWN_MURALS`** (`Map 624/625` Ossuary): Optional multi-bar **Unown Glyph Swarm (Lv 50)** boss; rewards **Unown Report**.
6. **`CB_JUNO_KESTREL_2` (*Two Ghosts in the Sand*)** (`Map 620` Campfire): Post-`K3` campfire bonding scene (`+2 Juno, +2 Kestrel`).
7. **`PD_RUNERIGUS_SLAB`** (`Map 209` / `208` Necropolis): Piece together a cursed clay tablet without waking its wrath; rewards `Event Galarian Yamask`.

## Trainers & Data Required (Chapter 7)
- **Past-Cap Drill-Site Clash (`Lv 49–50` vs. Cap `48`):** `MERIDIAN_DIRECTORATE` "Sergeant" (`Magnezone 49, Bisharp 49, Electivire 50`) OR `HOLLOW_GRUNT_M` "Liberator" (`Krookodile 49, Excadrill 49, Zoroark 50`).
- **Gym 5 `LEADER_SAHAR` (`Cap 48`, `:DESERT`):** `Hippowdon (45), Runerigus (46), Sandaconda (46), Krookodile (47), Flygon (47), Claydol (48)`.
- **Past-Cap Rival `K3` `RIVAL_KESTREL` (`Lv 47–50` vs. Cap `48`):** `Staraptor (47), Scyther (48), Sneasel (48), Counter-Starter (49), Zweilous (49), Doublade (50)`.
- **Rewards:** **Dune Seal** (Badge 6, unlocks Cap `52`), `HM STRENGTH`, `TM83 Bulldoze`, Key Item `DUNEHOLT RUBBING`.
