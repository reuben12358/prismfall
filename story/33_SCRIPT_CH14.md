# Script: Chapter 14 — "Under the Mountain" (Grave Road, Vigil, Cragholm, Gym 13 Bastian Ore, Ring-Day, Badge Case, Darkglass Raid, Duneholt & Groudon)

> **Final playable script** for Chapter 14, opening **Act IV — The Drowned Crown** (2026-12-07 Story Reboot).
> **Scope:** **The Grave Road** (`772` Yesterday's Road, `770/771` Vigil & Grave Glass, `760` Obsidian Barrows, `761` Spinefall Gorge, `773` The Vertebrae), **Cragholm** (`360–363` Lift Galleries & Deep Seams), **Gym 13 — Bastian Ore** (`370–374`, `:CRYSTAL_CAVERN`), optional **Geode Hollow** (`764/765`) & **Dreaming Quarter** (`768`), **Darkglass Mine** (`784/785`, Commander Marchetti's raid), and transit south via **The Dry Tide** (`810`), **Bone-Carters' Camp** (`930`), **Duneholt** (`200–209, 214`), **Duneholt Undersands** (`783`, Primordial `Groudon`), **Stonesleep** (`788`), and **Hindmoor** (`781`).
> **Player Level Cap:** **`76`** (beating Gym 13 Bastian Ore awards the **Seam Seal** and unlocks **Cap `80`**!).
> **Past-Cap Law (Act IV — Standard Story Mode ONLY):** Every major trainer fields **6 Pokémon**. Key bosses and story duels exceed your player cap (`76`): **Lift-Shaft Tag (`Lv 76–77`)**, **Commander Marchetti (`Lv 78–79`, Mega Houndoom)**, **Primordial `Groudon` (`Lv 79–80`, 3 Bars)**, and optional mentor rematches **Larch M5 (`Lv 76–78`)** & **Sahar M7 (`Lv 77–79`)**!
> **100% Pokémon-World Soul:** Strictly Pokémon, Moves, Synchro-Collars, and Plate/Lattice tech throughout! In Darkglass Mine, **Marchetti's Mega Houndoom** snuffs the cavern lamps one by one with **`Dark Pulse`** (`:CRYSTAL_CAVERN → :DARK_CRYSTAL`), triggering the game's first dual-Mega showdown!
> **Traveling / Camp Crew:** **PC + Professor Larch + Bastian Ore + Pip + Corvin Mott (or Wenlow) + Anja + Lantern Hollow (Rowan / Teo / Thistle & Wick)**.
> **Sources:** `07_ACT_IV.md`, `03_CAST.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch14_telemetry`, `:ch14_marchetti`, `GO_WILLING`), `13_CUTSCENES.md` (`RD-1`), `14_WAR_AND_BLESSING.md`, `15_COMEDY.md` (Ch14 `"Selectively"` + Strict No-Jokes Zone during Darkglass Raid), `16_SIDEQUESTS_AND_BONDS.md` (`EL_OLD_PINCER`, `OS_RING_DAY`, `OS_AMBER_AGAIN`, `OS_UNQUIET_ELECTOR`, `OS_UNDERSANDS`, `OS_BONEWRIGHT`, `CB_VOSS_LARCH_NOTEBOOK`, `PD_GARGANACL_SALT`).

## Conventions
- **Portrait Cast (Multi-Expression `CAST`):** Bastian, Larch, Sahar, Thistle, Wick, Rowan (if `ROWAN_ALIVE`), Teo (if `!ROWAN_ALIVE && TEO_SAVED`), Corvin (if `CORVIN_FREED`), Wenlow, Anja, Juno (if visiting), Marchetti, Quent, plus 1-portrait side cast: Pip (`PIP`), Kassan (`KASSAN`), Zainab Darzi (`ZAINAB`, `[name: Zainab]` until portrait lands), and PC (`\pf[PLAYER,...]` at the badge case).
- **Plain `[name: X]`:** Directorate Officers, Meridian Paymaster, Isenmar & Ashkaar Quartermasters, Embalmers, Miners, Refugees, Pell, Elder Ossa, route/gym trainers.
- **Gym 13 Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_BASTIAN), double: false)`.
- **Marchetti Call:** `TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene", 1)` on `:DARK_CRYSTAL` (Past-Cap `Lv 78–79`, Full 6-Mon, Mega Houndoom).
- **Groudon Call:** `Prismfall::Bosses.wild_battle(:GROUDON_UNDERSANDS)` (Past-Cap `Lv 79–80`, 3 Bars, `:DESERT → :VOLCANIC`).
- **Counter `V135` (`CH14_STEP`):** `0` Yesterday's Road · `1` Grave Glass (Vigil) · `2` Cragholm "Sit Down" · `3` Deep Seams & Larch's Warning · `4` Day Two: Anja's Column & Communal Meal · `5` Bastian's AF 290 Confession · `6` `"Selectively"` (Gym 13 opens) · `7` Gym 13 Won (`Seam Seal`, Cap `80`) · `8` Ring-Day (`RD-1`, Mega Ring!) · `9` Badge Case (`S138`, `:ch14_telemetry`) · `10` Darkglass Raid Done (`S139`, `:ch14_marchetti`) · `11` Duneholt: Kassan's Lease · `12` Groudon Calmed (`S140`, `V109 = 2`) · `13` Hindmoor Sponsor Ship (`V102 = 15`).
- **State Set Here:** `S138 CH14_TELEMETRY_SCENE`, `S139 CH14_RAID_DONE`, `S140 CH14_GROUDON_DONE`, `V109 DUNEHOLT_WELL` (`1` dry → `2` refilling), `V115 LARCH_STATUS = 2`. Keys: `:ch14_telemetry`, `:ch14_marchetti`. Game Over: `GO_WILLING`. Key Items: `MEGA RING` (+ `AGGRONITE`), `COLLAR MANIFESTS` *(evidence for Envoy Okoro)*.
- **Strict No-Jokes Zone:** From the Raid alarm (`V135 9 → 10`) through Thistle's last line and Marchetti's Darkglass retreat. Zero side content opens in Cragholm between the badge case and the raid's end.

---

# CHAPTER 14 — "Under the Mountain"

**Chapter start:** `V101 = 4`, `V102 = 14`, `V135 = 0`.
`CHAPTER CARD: Chapter 14, "Under the Mountain".`
**Quest Log ("Eighteen Roads"):** *Through the Grave Glass at Vigil, north to Cragholm in Ossaria. Find Bastian Ore.*
*(World State: After the Fault, Bleed-spread encounter tables are active across early Velmora; Saltmere's promenade develops one tiny glass puddle, which Dorian ropes off as "our first miracle, darlings." Sidequest **`EL_OLD_PINCER`** opens in Elowen for returning trainers.)*

---

## Map 772 — Yesterday's Road (`:INVERSE`)
```
(Road sign: "YESTERDAY'S ROAD — VIGIL 9." Every milestone counts DOWN to 0 at the halfway stone, then up again, mirror-written until you look back at its reflection in the wet slate.)
[name: Hiker] Zero. I like zero. Sit on it and you're nowhere for a minute.
[name: Hiker] Don't worry, you can look back on this road. Only the Glass minds.
[name: Synod Novice] We sweep yesterday's footprints so nobody walks in them twice.
[name: Synod Novice] Yes, it's a real job. No, it doesn't pay.
```
*(Trainers, Lv 71–72: Hiker Osgood, Psychic Novice Ilia, Gravedigger Mott.)*

---

## Maps 770–771 — Vigil & The Grave Glass (`V135 == 0 → 1`)
```
(Vigil: a slate town of embalmers and mirror-polishers at Antumbra's edge. At the north gate stands the Grave Glass — a bone-framed mirror tall as a house, showing the road continuing under a darker sky.)
[name: Embalmer] North? Through there? Living folk go through now and then.
[name: Embalmer] Mind you come out the far side the same shape.
[name: Embalmer] [emote: question] ...Huh. You don't show up right in it.
[name: Embalmer] Not wrong. Just thin. Like you've been through before.
(Under your collar, the scar stays cool. For once, the glass itself feels warm.)
V135 = 1.
```
- **Sidequest Hook — `OS_UNQUIET_ELECTOR`:** Embalmer beside Vigil's Center (`771`): *"A dead Elector keeps walking out of his tomb-mirror to vote."*
- **Wardens' Circular (`771`):** Juno: *"IS ANYONE ELSE'S MIRROR DOING THE WINGS THING."* Kaito: *"Yes. Ignore it."* Celestine: *"Do NOT ignore it."*

---

## Maps 760, 761, 773 — Obsidian Barrows, Spinefall Gorge & The Vertebrae
```
(Map 760 — Obsidian Barrows, :INVERSE. Black-glass tomb mounds with mirror headstones. Hanging upside-down in the sky above sits an inverted desert — caravans crawling across the underside of the clouds.)
(One tomb-mirror shows your reflection kneeling while you stand. Wedged behind its frame: Glassfall Sliver #1.)
[name: Caravan Guide] That's Ossaria up there. The Bone Sands.
[name: Caravan Guide] When the Glass is thin you see the caravans going home.
[name: Caravan Guide] Mine's the third camel. I'm not on it.

(Map 761 — Spinefall Gorge. Waterfall exit back into Ossaria's dry sun. Behind the falls: Glassfall Sliver #2.)
[name: Fisher] Water pours out of the Glass into Ossaria. Duneholt drank it six hundred years.
[name: Fisher] Now Duneholt's dry and the water still falls. Ask where it goes. Nobody answers.

(Map 773 — The Vertebrae, :MOUNTAIN. Switchbacks up red rock toward Cragholm's lift-towers. Halfway up stands a white Meridian drill tent humming under a gold sunburst banner.)
[name: Meridian Lineman] Lattice-Drill Nine. Kassan's Lease.
[name: Meridian Lineman] Everything under this mountain is Meridian's for a hundred years.
[name: Meridian Lineman] ...Nobody told the mountain, mind.
```
*(Trainers: `760` Lv 72–73 Hex Maniac Severine, Medium Agathe, Pallbearer Bram; `761` Lv 73 Fisher Teague, Black Belt Kenji; `773` Lv 74 Deep Works Fitter Rhys, Hiker Marga.)*

---

## Map 360 — Cragholm: **"Sit Down"** (`V135 == 1 → 2`)
```
(A canyon wall of lamplit galleries linked by clanking iron lift-cages — a city built inside a lantern. Directorate officers in grey patrol the main lifts under a printed sign: MERIDIAN DEEP WORKS. Painted crookedly below it: MIND YOUR HEADS.)
(At the top cage sits a stooped old miner with enormous hands, a lamp-hat, and a clay pipe. A Directorate officer shouts straight into his ear.)
[name: Directorate Officer] —registered with Deep Works by sundown, Warden!
[name: Directorate Officer] Every miner! Every name!
[portrait: BASTIAN, neutral] Eh?
[name: Directorate Officer] EVERY NAME!
[portrait: BASTIAN, happy] Lovely weather for it.
(The officer stalks away muttering. Bastian tilts his lamp-hat straight onto you.)
[portrait: BASTIAN, neutral] Ilsa sent you? Course she did.
[name: Bastian] Sent word on a mirror. Mirror came crooked, but I got the gist.
[name: Bastian] Sit down. That crate there. I'm telling you about the Crown.
(He pauses, eyeing the grey coats patrolling the landing.)
[portrait: BASTIAN, deadpan] ...Not here. Rock's got ears, and so does that lot. Pip!
(A fourteen-year-old girl drops from the upper cage on a rope and lands square on the crate.)
[portrait: PIP, happy] Here! Is this them? The ferry one?
[name: Pip] Shorter than on the screens. Everybody is.
[name: Pip] I'm Pip. Fastest lamp-runner in Ossaria. There's a board and everything.
[portrait: BASTIAN, neutral] Take 'em down. The long way. Not the lifts.
[portrait: PIP, smug] The long way's my favourite way. Keep up!
V135 = 2.
```
- **Cragholm (`360–362`):** Center (`361`), Mart (`362`: Badge-13 stock + Field Seeds + Hard Stone), Gemcutter Opaline (`Lv 74`).
- **Sidequest Hooks:**
  - **`OS_BONEWRIGHT`:** Curator-Elect Nasrin Vael at the Rolls of Unearthing board (`360`).
  - **`PD_GARGANACL_SALT`:** A bruised miner by the lamp-shop explains how Bastian's **Garganacl** rubs purifying rock-salt crystals onto miners' scraped hands — *"heals deeper than any salve Meridian sells"* — kicking off the Pokédex-lore quest to gather pure brine-salt from Geode Hollow for an injured Garganacl herd!

---

## Map 363 — Cragholm Lift Galleries & The Deep Seams (`V135 == 2 → 3`)
```
(Pip leads you down rusted ladders, a disused lift-shaft, and a low crouch-seam until a timber wall swings wide on a silent counterweight.)
(Beyond lies a vast subterranean refuge lit by a hundred warm miners' lamps: cots, washing lines between pit-props, children, stew simmering, and a gentle Garganacl dusting healing salt onto a child's scraped knee.)
[portrait: PIP, neutral] Everyone the Accord and the sun-badge lot wish didn't exist.
[name: Pip] Grandad collects 'em. Like stamps.

(At a miner's bench under a hooded lamp sits Professor Larch in a borrowed coat, dog-eared engineering notebooks stacked beside her.)
[portrait: LARCH, happy] There you are! Odessa said you'd be "along when you're along."
[name: Larch] She was right, which she'll be insufferable about for months.
[portrait: LARCH, neutral] I've been hiding and watching them chop my papers to bits on screen.
[name: Larch] I sound like a lunatic. A lunatic with excellent posture.
[portrait: LARCH, sad] One thing before anybody else gets to you — and they will try.
[name: Larch] If anyone from Meridian offers a "Fellowship medical," a nice doctor...
[name: Larch] Say no. Never, ever let them examine you.
[name: Larch] Not for any reason. Not even if they use my name.
[portrait: LARCH, neutral] Promise me you heard that. You just have to have heard it.
V135 = 3.
```
- **Sidequest Hook — `CB_VOSS_LARCH_NOTEBOOK` *(Voss ↔ Larch Bond Arc)*:** Inspecting Larch's dog-eared blueprint notebooks at her bench triggers an optional tender conversation. Margins from twenty years ago hold **two handwritings** — Larch's tidy ink and young linesman **Aurelian Voss's** quick pencil jokes, pressed dried kelp, and sketches of bright lamp-lit coastal towns that never had to burn coal or fear the dark.
  ```
  [portrait: LARCH, sad] ...Put that one down. That's from AF 280.
  [name: Larch] Before the Syndicate bought his debt. Before he forgot what lamps were for.
  [name: Larch] We really thought we were going to light up the whole coast together.
  [portrait: LARCH, neutral] Don't pity him. Pity the boy he used to be. They aren't the same man.
  ```
- **The Lantern Hollow Gallery (`363`):**
  - `[if ROWAN_ALIVE]` **Rowan**, gaunt with a chain-gall on his wrist: *"You broke a chain for me. I'm too tired for debt. Sit, if you like."*
  - `[if !ROWAN_ALIVE && TEO_SAVED]` **Teo**, holding Rowan's lantern: *"He'd have known what to say. I just know where the bread is."*
  - `[if !ROWAN_ALIVE && !TEO_SAVED]` **Wick & Thistle** running the Hollow badly by committee.
  - **Thistle** mending a climbing rope (`[if standing(:HOLLOW) >= 3]`: *"Sit by me. Hold this end. Don't pull."*).
- **The Field Hospital (`363`):**
  - `[if CORVIN_FREED]` **Corvin**, mask around his neck: *"You got me off a barge. Keeping folks alive in a hole will have to pay it back."* Beside him, **Wenlow** waves beaming with a dented tin of bandages — and drops a roll of gauze straight into his own boot! (*"Totally meant to cushion my toe, Doctor!"*)
  - `[if !CORVIN_FREED]` **Wenlow**, running the cots alone, too bright and nervous: *"Doctor Corvin's... away. I'm in charge! I've read the book twice!"*
- **The Salvaged Meridian Screen (`363`):**
  - Shows **the Steamline** across Ossaria's dunes: Isenmar's **Mamoswine & Lapras** frost-lines facing Ashkaar's **Salamence & Dragapult** sky-wings — and between them, Meridian wagons painted `LATTICE DEFENCE SUPPLY` delivering identical crates of **Synchro-Collars & Lattice Field-Amplifiers** to *both* camps!
  - A refugee depot clerk hands you **`COLLAR MANIFESTS`** *(alias `LANCE MANIFESTS`, evidence for Envoy Okoro)*: *"Same collars. Same pylons. Two kings paying for the same leash."*
- **The Bread Line:** An Ossarian well-woman snaps at an Isenmar mother over stew. Bastian steps in from nowhere: *"Seam doesn't ask. Seam doesn't care. Pot's big. Next."*

---

### Day Two: **Anja's Column & The Communal Meal** (`V135 == 3 → 4`)
```
(Morning in the deep seams — the miners turn the lamps up. At the timber door arrives a frostbitten column in Rimeholt furs led by a broad woman carrying the bone-carters' plain white banner.)
[name: Zainab] Forty-one living. Six who weren't, carried to the carters' ground.
[name: Zainab] Zainab Darzi, Bone Chronicler. Write that down, because I already did.
(Last in line, limping, pulling a sledge with two sleeping children: Anja Sorrel.)
[if ANJA_EXPOSED]
  [portrait: ANJA, sad] Rimeholt. Forty-one. I counted them twice.
  [name: Anja] It's the only thing I'm still allowed to count.
[else]
  [portrait: ANJA, neutral] You let me tell them myself. I've been telling them all the way here.
  (She pulls off a mitten and shakes your hand. Her fingers are ice.)
[portrait: ANJA, angry] I sat on the readings. I sat on them and the sea came in.
[name: Anja] These are the ones the sea didn't take. That's my count now.
V135 = 4.
```
*(Anja departs west after one night for Skaldfast: "Sigrun will want every reading I didn't sit on." Zainab returns to the bone-carters' camp `930`.)*

### **The Communal Meal** (`363` Long Table, `V135 == 4`)
```
(One cramped table: date-bread, miners' stew, four kingdoms shoulder to shoulder. Bastian stands at the head slicing bread with a heavy iron miner's cleaver.)
[if ROWAN_ALIVE && !JUNO_ESTRANGED]
  (Juno came down overnight on Odessa's courier rope. She sits far from Rowan. Neither speaks.)
  (Halfway through, she passes the salt down the table without being asked. He uses it.)
[if !ROWAN_ALIVE && !JUNO_ESTRANGED]
  (Juno sits beside Thistle, who was in Lucent's undercroft. Neither eats much.)
  (Quietly, without asking, Thistle breaks Juno's date-bread for her like a child's.)
[portrait: BASTIAN, happy] Eat, all of you! Deep Works can register my stew!
[name: Bastian] Eh? What? Can't hear a thing!
```

---

## Bastian's Lamp-Room (`363`): **Bastian's AF 290 Confession** (`V135 == 4 → 5`)
```
(A small stone room holding a cot, a kettle, and forty years of miners' lamps. Bastian shuts the timber door, then shuts a second hidden slate door behind it.)
[portrait: BASTIAN, neutral] Ilsa says you walked into your own head and found a church.
[name: Bastian] Good. Then you'll know I'm not making this up.
[name: Bastian] Three Festivals, two Sovereigns, one Crown cracked. I saw 'em all.
[name: Bastian] AF 290. I carried the Stone Plate up Crownhaven's nave.
[portrait: BASTIAN, sad] Nearest the Choir loft. There was brass behind that curtain.
[name: Bastian] Big brass collectors, with dials. No business in a church.
[name: Bastian] Young men in white coats with little gold suns watching the needles.
(Under your collar, your scar stings — sharp, like a cut when someone names it.)
[portrait: BASTIAN, neutral] When Valen's Crown cracked, those dials jumped.
[portrait: BASTIAN, angry] They weren't surprised. They were *pleased*.
[portrait: BASTIAN, sad] Valen cried "find the child." Morwen threw her Aegislash over a kid.
[name: Bastian] Next week Morwen was ruined. Nobody ever asked what I saw.
[name: Bastian] I stayed quiet. Seventy-four, and I still sleep with a lamp lit.
[portrait: BASTIAN, neutral] I'm telling you anyway.
(He glances toward your Bag, where Ilsa's sealed Secret Articles rest.)
[portrait: BASTIAN, deadpan] Keep Accord papers shut in here or the ceiling drops.
[name: Bastian] That's a mining rule. I just made it up.
V135 = 5.
```
*(Optional "tell it again" cut gives the four crystal colors for Gym 13 Mastery Room `374`: amethyst, red, green, blue.)*

---

## Cragholm Top Lift-Cage (`360`): Comedy Scene Ch14 — **"Selectively"** (`V135 == 5 → 6`)
*(Verbatim from `15_COMEDY.md` §4 — placed strictly BEFORE the raid!)*
```
[name: Directorate Officer] Warden Ore! Are you sheltering fugitives?!
[portrait: BASTIAN, happy] Eh? Ferrets? No ferrets in this seam, son.
[name: Directorate Officer] FUGITIVES!
[portrait: BASTIAN, happy] Had it for years! Doctor blames the granite dust.
(Forty meters away behind solid granite, Pip cracks open a tin lid.)
[bubble: BASTIAN, shocked, shock] Pip! Those are the ginger biscuits! Put two back!
[name: Directorate Officer] ...
[portrait: BASTIAN, happy] Eh?
(The officer marches away in defeat. Bastian's hearing returns instantly.)
[portrait: BASTIAN, neutral] Gym's open. Go break your head on my lamps.
[name: Bastian] Rock's patient. I'm only seventy-four. I'll be along in ten minutes.
V135 = 6.
```

---

## Gym 13 — Cragholm Lamp Galleries (`370–374`, `:CRYSTAL_CAVERN` · Cap `76`)
- `370` Lamp Room (teach) · `371` Prism Gallery (3-turn mirror twist) · `372` Quarry (combine) · `373` Arena · `374` Bastian's Seam (optional Mastery).
- **Pell (`370`):** *"Light goes straight till it's told otherwise. Same as Mister Ore, except he doesn't hear it."*
- **Gym 13 Trainers (5, Lv 72–75):** Hiker ×2, Ruin Maniac, Worker, Gemcutter.

### Map 373 — Warden Bastian Ore (`Rock`, Single Battle, Full 6-Mon · Cap `76`)
```
[portrait: BASTIAN, happy] Nine minutes! Lost a bet with myself.
[portrait: BASTIAN, neutral] Light through crystal's pretty. Darken it, and it's mine.
[portrait: BASTIAN, deadpan] Rock waits a thousand years for a mistake. I'll wait ten minutes.
BATTLE: Prismfall.gym_battle(pfm_gym(:LEADER_BASTIAN), double: false)
# LOCKED Full 6-Mon Team (Cap 76):
# Carbink (73) · Golem (74) · Rhyperior (74) · Garganacl (75) · Gigalith (75)
# Ace: Mega Aerodactyl "Amber" (76) on :CRYSTAL_CAVERN.
```
- **Mid-battle (Amber Mega Evolves):** `[bubble: BASTIAN, happy, sparkle] Rock's patient. So's this!` *(Last Mega you face before earning your own Mega Ring!)*
```
(WIN:)
[portrait: BASTIAN, happy] Flawless cut. Don't tell the cavern I said so — it sulks.
RECEIVE: SEAM SEAL (Badge 13 — Unlocks Player Level Cap 80!) & TM76 STEALTH ROCK.
[portrait: BASTIAN, neutral] Come down to my lamp-room after. Not now. After.
[name: Bastian] Want to wash my hands first. Old man's thing.
V135 = 7.
```

---

## Map 363 — Ring-Day (`OS_RING_DAY` & Cutscene `RD-1`, `V135 == 7 → 8`)
*(Unlocks **Mega Evolution** & **Z-Moves**! Pip perches on a crate; Larch leans by the door with a book she isn't reading.)*
```
(Bastian unlocks a weathered brass strongbox and unwraps an oilcloth holding a gold Warden's Ring set with a colorless crystal chip, plus an Aggronite.)
[portrait: BASTIAN, neutral] Brann cut this odd ring ten years back. Sulked on every hand.
[name: Bastian] Put it on nobody's finger since. Try it, child.
(He drops the Prism Mega/Z-Ring into your palm.)
[CUTSCENE RD-1: "The Ring Sings" — 18-hue pixel prism fan blooms and folds clear; your chest scar pulses once; all forty miners' lamps flare together on one wet-glass note!]
[portrait: PIP, shocked] Grandad — it's SINGING!
(Half-deaf Bastian lays his palm flat on the vibrating table and smiles gently.)
[portrait: BASTIAN, happy] Aye. Felt that right in my elbows. Keep it, child.
RECEIVE: PRISM MEGA RING (Mega Evolution & Z-Moves unlocked!) & AGGRONITE.
(Larch quietly closes her book, staring at the ring the way she stared at your NULL scan.)
[portrait: LARCH, neutral] ...Brann cut that ten years ago.
[portrait: BASTIAN, deadpan] Eh?
[name: Larch] Nothing. An old woman doing sums.
V135 = 8.
```
- **Optional Hangout — Larch's Bench (`M5` Mentor Check, `V135 >= 8`, Past-Cap `Lv 76–78`, Full 6-Mon):**
  - `PROFESSOR_LARCH "Imelda"`: `Rotom-Wash (76), Claydol (76), Bronzong (77), Porygon2 (77), Kilowattrel (77), Magnezone "Coil-0" (78, Electrium Z)` on `:CRYSTAL_CAVERN`.
  - *"A ring nobody's heard sing, on a child nobody can scan. Humour an old engineer."*

---

## Map 363 — Larch's Bench: **The Badge Case** (`V135 == 8 → 9`, `S138`)
```
(Your Meridian Badge Case lies open under Larch's lamp — thirteen Seals gleaming. Larch lifts the velvet lining gently with a brass pry-awl.)
[portrait: LARCH, neutral] I've wanted to check this since Ferrow's Landing.
[name: Larch] The way it chords when you win. Badge cases don't have opinions.
(Beneath the lining sits a sliver of rainbow-dark Lattice-glass wired to a flat brass sunburst transceiver.)
[portrait: LARCH, angry] Lattice-glass. And a live telemetry transmitter.
[portrait: LARCH, neutral] Every badge you won, it logged your shard against that Plate.
[name: Larch] Thirteen Plates. Sent straight back to Meridian Spire.
[portrait: LARCH, angry] Voss isn't watching you. He's *tuning* you.
(She looks up, suddenly frail under the hooded lamp.)
[portrait: LARCH, sad] They gave that case to every Fellowship child. I wrote its charter.
\pf[PLAYER,neutral] What do we do with it?
[portrait: LARCH, neutral] "We." Good. Three ways. Choose — it's your case.
Switch S138 CH14_TELEMETRY_SCENE = ON.
```
**MAJOR CHOICE `:ch14_telemetry`**
```
> Smash it. (destroy)
  Script: pf_choose(:ch14_telemetry, :destroy)
  (You bring a chunk of granite straight down. Brass splits; Lattice-glass turns to sand.)
  [portrait: LARCH, neutral] He'll know by morning. He'll stop guessing and start hurrying.
  [name: Larch] That's not nothing. Not everything, either.
> Rig it with Larch to feed false data. (sabotage)
  Script: pf_choose(:ch14_telemetry, :sabotage)   # sets TELEMETRY_SABOTAGED (2 Engine cracks!)
  (Larch splices two copper threads and a crumb of Cragholm quartz into the lining.)
  [portrait: LARCH, smug] It'll keep singing. Flat. Quarter-tone under every Plate.
  [name: Larch] He'll build his whole machine to a wrong note.
  [portrait: LARCH, sad] Every badge from here on, we'll wonder if he noticed. Win anyway.
> Leave it untouched. (leave)
  Script: pf_choose(:ch14_telemetry, :leave)
  (You press the velvet lining back down. Larch watches quietly.)
  [portrait: LARCH, sad] ...Your case. Your call. I'll find something else to break today.
V135 = 9.
```

---

## **THE DARKGLASS RAID** *(STRICT NO-JOKES ZONE! `V135 == 9 → 10`, `S139`)*
```
(Far above, iron lift-cages slam downward too fast. Upper-gallery lamps blink out one by one in a sweeping wave of darkness!)
[portrait: PIP, panic] Grandad says grey coats are on every lift!
[name: Pip] He says get the doctor, the professor, and the Hollow out the back seam — NOW!
[portrait: BASTIAN, angry] NOBODY RUNS DOWN THE MAIN SHAFT!
[name: Bastian] Pip, the back seam! Child, with me!
Script: Prismfall.checkpoint
```

### The Bench — **Game Over `GO_WILLING` ("Willing")**
```
(Standing calmly beside Larch's empty bench in an immaculate white coat is Dr. Percival Quent, holding a polished black medical case.)
[portrait: QUENT, neutral] Ah. The young trainer with the unusual badge case.
[name: Quent] Doctor Percival Quent. Fellowship medical.
[portrait: QUENT, happy] Someone disturbed your lining. Loose Lattice-glass is hazardous.
[name: Quent] Two minutes. A painless Fellowship medical. Don't you want to know what you are?
> Let him examine you. (accept)
  [portrait: QUENT, happy] Sensible. Sit. This won't hurt at all.
  Script: Prismfall.game_over(:GO_WILLING)
  # Epitaph: "The exam was painless, as promised. You've been asleep since. Meridian sends flowers."
> Step back. (refuse)
  [portrait: QUENT, neutral] Of course. The offer always stands.
  (He strolls calmly past advancing Directorate squads, who part without a word.)
```

### Main Shaft-Head — **Thistle Holds the Line** *(Past-Cap Tag `Lv 76–77`!)*
```
(Refugees scramble down the back seam — Pip counting children through. At the main shaft, Thistle ties her climbing rope off on a pit-prop with steady fingers.)
[portrait: THISTLE, neutral] I know where a thread will fall. This one falls here.
[if standing(:HOLLOW) >= 3]
  [portrait: THISTLE, happy] You've been kind to my people when it cost you. Stand by me.
[else]
  [portrait: THISTLE, neutral] I don't owe you this. Doing it anyway. Don't get in my way.
(The first lift-cage slams home! Two Directorate Officers release Synchro-Collared squads!)
WARNING: PAST-CAP TAG BATTLE! Directorate Squad fields Lv 76–77 Pokémon (Player Cap: 76)!
Script: pbRegisterPartner(:HOLLOW_THISTLE, "Thistle", 14)   # Ariados 75, Tsareena 76, Leavanny 76
BATTLE: TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Pruitt", :MERIDIAN_DIRECTORATE, "Vance")
# Pruitt (Mightyena 76, Arcanine 76, Bastiodon 77) + Vance (Magnezone 76, Corviknight 76, Houndoom 77) on :CAVE.
(WIN: Thistle's Leavanny slices the guide-cable cleanly; the upper cages jam!)
[portrait: THISTLE, neutral] Go! Larch ran for Darkglass Mine with Marchetti's hounds behind her!
[name: Thistle] I'll hold this shaft. I've held worse.
```

### Map 784 — Darkglass Mine: **Commander Marchetti** *(100% Pokémon-Native! Past-Cap `Lv 78–79`!)*
```
(A gallery of obsidian crystal drinking every beam of lamplight. Larch stands backed against the far seam. Blocking the chamber stands Commander Helene Marchetti beside her growling Houndoom.)
[if choice(:ch13_fault) == :rowan]
  (A steel brace runs from hip to ankle beneath her grey coat. She refuses to lean on her cane.)
  [portrait: MARCHETTI, neutral] The undercroft. You looked at me and chose him.
  [name: Marchetti] I've thought about that every day. I don't blame you. Still thought about it.
[if choice(:ch13_fault) == :marchetti]
  (A fresh white scar crosses her jaw from Lucent's brass orrery.)
  [portrait: MARCHETTI, neutral] I owe you a life. I know. Orders don't care what I owe.
[portrait: MARCHETTI, neutral] Professor Larch is a Mandate fugitive. You're obstructing.
[portrait: MARCHETTI, angry] I won't say "protection" again. I stopped believing it.
[name: Marchetti] Fight me, or step aside.
(Marchetti lifts two fingers. Her Mega-Keystone glints! Houndoom inhales dark fire and looses sweeping rings of DARK PULSE down both walls — snuffing every crystal work-lamp one by one into humming pitch black!)
(Field shifts :CRYSTAL_CAVERN → :DARK_CRYSTAL! First dual-Mega battle!)
WARNING: PAST-CAP COMMANDER! Marchetti fields Lv 77–79 Pokémon (Player Cap: 76)!
BATTLE: TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene", 1)
# Full 6-Mon Team on :DARK_CRYSTAL:
# Mightyena (77) · Bastiodon (77) · Manectric (78) · Corviknight (78) · Arcanine (78)
# Ace: Mega Houndoom (79 — flames carry toxins that burn forever).
```
**Post-Battle — CHOICE `:ch14_marchetti`**
```
(WIN: Mega Houndoom collapses in drifting embers; Marchetti recalls it, breathing hard in the dark.)
[portrait: MARCHETTI, neutral] Well. That's that.
[if has SPLITTER_CASING || IRONREACH_EVIDENCE]
  > Show her Meridian's Splitter evidence. (show_evidence)
    Script: pf_choose(:ch14_marchetti, :show_evidence)   # sets MARCHETTI_TURNED!
    (You hold out the Stormwatch Splitter Casing — and [if IRONREACH_EVIDENCE] Sable's brass comm-box stamped MERIDIAN SPECIAL ACCOUNTS.)
    \pf[PLAYER,angry] Your own Special Accounts triggered the Splitter at Skyreach.
    (She turns the casing twice in the faint crystal glow. Her face goes stone still.)
    [portrait: MARCHETTI, neutral] ...I was on those catwalks. I had people on those catwalks.
    [name: Marchetti] I signed up to hold a line — not feed the fire on the other side.
    (She hands the evidence back carefully.)
    [name: Marchetti] Keep that dry. (Louder, to her squad:) Gallery's empty! Pull back!
    (Her officers retreat up the dark seam. Marchetti leaves last without looking back.)
  > Say nothing. (none)
    Script: pf_choose(:ch14_marchetti, :none)
[else]
  Script: pf_choose(:ch14_marchetti, :none)
[if :none]
  [portrait: MARCHETTI, neutral] Good fighter, bad cause. I'm the reverse. Fall back!
Switch S139 CH14_RAID_DONE = ON. V135 = 10.
```

### Refuge Aftermath (`363`)
```
(Back seam: Pip counts every refugee three times — zero taken.)
[portrait: PIP, sad] Every single one. Grey coats got nobody.
[portrait: THISTLE, neutral] I said I know where a thread falls. Didn't say it wouldn't hurt.
[if ROWAN_ALIVE]
  [portrait: ROWAN, neutral] Well done, Thistle. The Lantern Hollow moves west tonight.
  [name: Rowan] Gravenmoor. The dead don't inform on anyone.
[portrait: BASTIAN, sad] Go south, child. Duneholt. Sahar's well went dry.
[name: Bastian] Deep-drills hit something hot below it. She won't ask, so I'm asking for her.
[name: Bastian] Then north to Gravenmoor. The dead have a lot to say this year.
QUEST LOG: "Eighteen Roads" — South to Duneholt. Sahar Ostrand's well is dry.
```

---

## Optional Around Cragholm (`V135 >= 2`, closed during Raid)
- **Pip's Hangout (`363`): `OS_TUNNEL_RELAY`:** 3-heat lamp-run race; rewards **Glimmet "Lampwick"** (`Lv 45`, Toxic Debris) + spar (`SIDE_LAMPRUNNER` Pip, `Lv 74–75`: Glimmora, Boltund, Carbink).
- **Geode Hollow (`764/765`, `:CRYSTAL_CAVERN`):** Trainers (`Lv 74–75`), **Glassfall Sliver #3**, static **Lairon "Wart"** (`Lv 72`, Heavy Metal), and brine-salt crystals for **`PD_GARGANACL_SALT`**.
- **The Dreaming Quarter (`768`, `:BLEED`):** Sleeping Fixed miners projecting dream-mirages; **Glassfall Sliver #4** in a dreaming hand; static **Komala** (`Lv 72`, *"the only one asleep on purpose"*).

---

## Transit South: The Dry Tide (`810`), Bone-Carters' Camp (`930`) & Duneholt (`200–209`)
- **Dry Tide (`810`):** Camel Driver Hamid (`Lv 75`).
- **Bone-Carters' Camp (`930`):** Hangout with **Zainab Darzi** & **Elder Ossa** — starts **`OS_CARTERS_DEAD`** (recover 3 tally-sticks from the Steamline in Ch15; rewards Spell Tag + Zainab spar `Lv 76`).

### Duneholt (`200–209, 214`, `V135 == 10 → 11`)
```
(Half-shuttered Terrace Bazaar; water queue longer than the street; caravan-mothers leading camels east out of town. Variable V109 DUNEHOLT_WELL = 1 [dry].)
(Map 206 — Hall of Audience. Prince-Elector Idris Kassan lounges between a Meridian paymaster and silent Isenmar and Ashkaar quartermasters.)
[portrait: KASSAN, happy] The ferry child! Sit! Have a date!
[portrait: KASSAN, smug] Ossaria is neutral, of course. Even better — look here.
(He unrolls a scroll bearing three wax seals: whale, forge-hammer, and sunburst.)
[portrait: KASSAN, happy] The Elector's Lease! Western dunes rented to all three at once.
[name: Kassan] Fifty years, paid upfront. None of them read the other two copies!
[portrait: KASSAN, smug] Bone Sands bury every army. I merely charge for the plot.
[portrait: KASSAN, neutral] Sahar's well? Meridian assures me it's merely warm rock.
[name: Kassan] Warm rock is marvelous for the economy.
V135 = 11.
```
- **Gale Post (`201`) — Marisol's Letter *(100% Pokémon-Native War Convoy Hook!)*:**
  *"My sledges wait under the green awnings. Food & healing herbs or Never-Melt Ice & Frost-Plate Shards — I haven't picked yet. Walk us through the Steamline into Skaldfast; nobody strikes the Unimprinted. Caravan-mothers lead us at first light. — M."*
- **Sahar's Dig Lab (`209`):** Hooks **`OS_AMBER_AGAIN`** (optional) and launches critical **`OS_UNDERSANDS`** down the dry aquifer well!

---

## Map 783 — Duneholt Undersands (`:DESERT → :VOLCANIC`): **Primordial `Groudon`** (`V135 == 11 → 12`)
*(Escort Sahar's diggers down the dry well; 3 trainers Lv 75–76: Ruin Maniac Tobiah, Hiker Dunstan, Engineer Lisle. Optional **M7 Rematch** with **Sahar** at the stairwell: Past-Cap `Lv 77–79`, Full 6-Mon w/ Mega Steelix "Stratum". In the red-stone Unown glyph chamber: **Glassfall Sliver #5** and a breathing hump of crimson rock!)*
```
(The crimson boulder opens one colossal golden eye, glowing like the heart of a furnace. Sahar runs trembling fingers over blazing Unown glyphs carved into the walls.)
[portrait: SAHAR, neutral] "The Year of Two Weathers." Under our own well this whole time!
(The floor heaves! Blinding drought ignites the chamber as GROUDON rises in roaring heat!)
WARNING: PAST-CAP PRIMORDIAL BOSS! Groudon is Lv 79–80 (3 Bars vs. Player Cap 76)!
BOSS BATTLE (Multi-Bar — 3 Bars): Prismfall::Bosses.wild_battle(:GROUDON_UNDERSANDS)
# Lv 79–80 · Drought · :DESERT → :VOLCANIC on Bar 2!
```
- **Mid-Battle Unown Translations (Sahar reads aloud between bars):**
  - *Bar 1 → 2:* *"In the King's ninth year he woke the red titan and the blue: 'Remake my soil, or be broken.'"*
  - *Bar 2 → 3:* *"The land split and the sea boiled, yet the King stayed on his balcony. When they refused,"*
  - *Bar 3 Broken:* *"...he laughed, turned his eyes to heaven, and summoned his goldsmiths."*
```
(Groudon exhales a vast sigh of cooling steam, locks one long recognizing gaze onto your chest shard, and sinks peacefully back beneath the red floor.)
(Silence — then, far down in the dark, a crisp silver trickle of running water!)
Switch S140 CH14_GROUDON_DONE = ON. Variable V109 DUNEHOLT_WELL = 2 (refilling). V135 = 12.

(Map 204 — The Well-Head an hour later. A child drops a pebble. Far below: plink! The whole crowd cheers!)
[portrait: SAHAR, sad] The King woke the red one and the blue one.
[name: Sahar] Someone's bringing the blue one east again. The sand remembers — and hates it.
[portrait: SAHAR, neutral] Right. Collapse opened Stonesleep's fossil beds east of town.
[name: Sahar] Bring me anything with teeth!
```
*(Optional Map `788` **Stonesleep** `:BLEED`: fossil beds for `OS_BONEWRIGHT` & `OS_AMBER_AGAIN`, wild fossils Lv 74–76.)*

---

## Map 781 — Hindmoor Border: **"Who'd Sponsor a Graveyard?"** (`V135 == 12 → 13`)
```
(Pip escorts you to the grey border stones overlooking Antumbra's fog. Suddenly a massive shadow sweeps across the heather — a white Meridian airship stamped with a gold sunburst droning north.)
(Painted across its hull: FELLOWSHIP CHAMPION SERIES — PROUDLY SPONSORING KESTREL VANE.)
[portrait: PIP, shocked] That's a sponsor airship!
[portrait: PIP, neutral] [emote: question] ...Who'd sponsor a *graveyard*?
(The white hull vanishes into Gravenmoor's fog.)
V135 = 13. Variable V102 STORY_CHAPTER = 15.
QUEST LOG: "Eighteen Roads" — Meet Marisol's sledges in Duneholt at dawn, then north to Gravenmoor.
```

---

## Event, Sidequest & Roster Checklist (Chapter 14)
- **All 8 Sidequests (`16_SIDEQUESTS_AND_BONDS.md`) Hooked:** `EL_OLD_PINCER`, `OS_RING_DAY` (critical `RD-1`), `OS_AMBER_AGAIN` (`209`), `OS_UNQUIET_ELECTOR` (`771`), `OS_UNDERSANDS` (critical `783`), `OS_BONEWRIGHT` (`360/788`), `CB_VOSS_LARCH_NOTEBOOK` (`363`), `PD_GARGANACL_SALT` (`360/765`) + `OS_TUNNEL_RELAY` (`363`) & `OS_CARTERS_DEAD` (`930`).
- **Regular Trainers (18, Lv 71–76, Standard Mode):** `772` (3: Osgood, Ilia, Mott), `760` (3: Severine, Agathe, Bram), `761` (2: Teague, Kenji), `773` (2: Rhys, Marga), `360` (1: Opaline), `764/765` (2: Fenwick, Beryl), `810` (1: Hamid), `783` (3: Tobiah, Dunstan, Lisle), Gym 13 (5).
- **Major / Boss Fights (Standard Story Mode, Full 6-Mon / Past-Cap):** Gym 13 Bastian (`73–76`, Cap `76`), Lift-Shaft Tag PC + Thistle vs. Pruitt & Vance (`76–77`), Commander Marchetti (`77–79`, Mega Houndoom, `:DARK_CRYSTAL`), Primordial Groudon (`79–80`, 3 Bars), optional Larch M5 (`76–78`), optional Sahar M7 (`77–79`).
