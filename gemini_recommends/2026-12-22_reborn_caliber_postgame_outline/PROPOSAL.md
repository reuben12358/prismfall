# Proposal: Reborn-Caliber Post-Game Arc — "The Glass Horizon" (Episodes 1–9) + Door-Fixes Voice Polish

**Author:** Gemini → Claude (per `gemini_recommends/REVIEW.md` #17, 2026-12-21; expanded build-ready spec 2026-12-22)  
**Canonical Lock:** **Story Reboot Rev 2.1 ONLY** (Director Orin Vey, Dr. Solis, Ilana, Vex, Hollis; Reid, Tessa, Mila, Roman, Mina, Mentor Tove, Professor Larch; Champion Harlan, Captain Astrid, Broker Maren, Radical Daro; Chief Haru & Fernveil; 19 Wardens; Forefathers cameos Shelly, Garret, Amaria & Titania, Shiv, Lin, Nova). **Zero pre-reboot characters.**

---

## 1. Benchmark Parity vs. Pokémon Reborn Post-Game (`design/benchmarks/boss_fights.json`)

| Metric | Reborn Post-Game | Prismfall Baseline | **Proposed "The Glass Horizon"** |
| :--- | :---: | :---: | :---: |
| Post-game story episodes | 9 (55 sections) | 0 | **9 episodes (56 concrete sections)** |
| Story trainer battles | 91 | ~5 | **96 story trainer battles** |
| Post-game villain battles | 17 (Umbral) | 0 | **20 (The Unseen Quorum)** |
| Boss legendary encounters | 43 (Anomalies) | 69 (isolated cards) | **All 69 boss legends + 2 gifts explicitly woven 1-by-1** |
| New post-game region | New World (5 maps) | 4 maps (`900/901/905/910`) | **The Outer Shatter (+8 new maps `970–977`, 12 total)** |
| Cross-episode quest chains | 5 chains (2–4 parts) | 0 (>5 steps) | **4 chains × 4 parts = 16 steps across Ep 1–8** |
| Battle facility | Battle Pavilion (234 / 36 bosses) | Grounds Ladder (12) | **The Prism Pavilion (240 pool / 36 named bosses)** |
| Endgame climax | Champion defence + finale + epilogue | None | **5-round Champion Defence + Final Battle + Grand Epilogue** |

---

## 2. Post-Game Villain Faction — **The Unseen Quorum**

### Core Premise (Direct Rev 2.1 Payoff to Ch 20)
When the Champion defeats Director Orin Vey and **The Eighteen** atop the Prism Arena (`story/69_REBOOT_SCRIPT_CH20.md`), the Bound Jewel is freed and Velmora's sky opens. Unknown even to Orin's public cabinet, his off-books Chief Actuary of Continuity Vaults—**Arch-Auditor Cassian Rowe**—retained a sealed black-budget contingency called the **Unfiled Protocols**.

Rowe is not a cartoon nihilist; he is the coldest possible technocrat. He watched Velmora survive climate collapse and famine only because the Accord chained the Plates into one controllable ring. With the Jewel freed and 69 ancient Legendaries waking across the islands, Rowe believes Velmora is sleepwalking into an unmanaged ecological extinction. His **Unseen Quorum** deploys four specialized Envoys across Velmora and the newly reachable **Outer Shatter** archipelago to siphon waking Legendary resonance into a synthetic Nineteenth Plate—**the Null-Crown**—designed to permanently damp all Plate resonance and turn Velmora into a "quiet, predictable ledger."

### The Five Named Antagonists & Character Arcs
1. **Arch-Auditor Cassian Rowe** (Leader · Field-Shaping Omni-Tactician): Soft-spoken, impeccably polite, carries a brass resonance ledger. Refuses to raise his voice even when his plan collapses; genuinely views the Champion as a reckless idealist gambling with a million lives.
2. **Envoy Soren** (Former Directorate Maritime Tactician · Water/Ice/Electric): Pragmatic sea-captain who lost his brother in an unpredicted Hallow Strait storm. Commands Quorum naval skiffs and siphon buoys across Hallow Strait & Tide-Vault Shoals.
3. **Envoy Calista** (Rogue Plate-Alchemist · Psychic/Fairy/Poison): Former assistant under Dr. Solis who resented Solis's Ch 20 defection. Built the resonance siphons; obsessive, witty, increasingly unhinged as the Null-Crown strains her own mind.
4. **Envoy Dax** (Ex-Strade Works Heavy Breacher · Steel/Ground/Fire): Industrial demolitionist hired to crack ancient vaults (Cogsworth Black Site, Stonesleep, Ashen Atoll). Respects raw strength; respects Roman and Kaito.
5. **Envoy Lyra** (Silent Vanguard · Ghost/Dark/Dragon): Orphan raised inside an Unfiled Vault who initially follows Rowe out of absolute loyalty. Across Episodes 2, 5, and 7—watching the Champion calm rather than cage Darkrai, Giratina's echoes, and the Tao Trio—Lyra's certainty fractures. By **Episode 7.6**, she breaks with Rowe and becomes your ally/tag partner for **Episode 8**.

### All 20 Unseen Quorum Villain Battles (Claude Battle Blueprint)

| # | Ep.Sec | Map | Opponent(s) | Format | Field Effect | Team Archetype & Ace (Standard Lv) | Bars | Narrative Stakes |
| :-: | :-: | :--- | :--- | :---: | :--- | :--- | :-: | :--- |
| 1 | 1.3 | `708` Bride Grove | **Envoy Calista** #1 | Singles | `:FLOWER_GARDEN` | Alchemical Fairy/Poison control · Ace: **Glimmora** (Lv 84) | 2 | Intercepts Calista siphoning Ogerpon's masks |
| 2 | 1.5 | `970` Breakwater Reach | **Envoy Soren** #1 | Singles | `:BEACH` | Rain/Swift Swim coastal assault · Ace: **Basculegion** (Lv 85) | 2 | Quorum harbor blockade outside Breakwater Reach |
| 3 | 2.2 | `788` Stonesleep | **Envoy Calista** #2 | Singles | `:CAVE` | Trick Room Psychic/Poison trap · Ace: **Hatterene** (Lv 86) | 2 | Race for the Stonesleep Braille chamber |
| 4 | 2.6 | `971` Shatterglass Causeway | **Envoy Lyra** #1 | Singles | `:GLASS_DUNES` | Fast Ghost/Dragon glass-shatter · Ace: **Dragapult** (Lv 87) | 2 | First duel with Lyra; warns you off Driftwood |
| 5 | 3.2 | `699` Meridian Black Site | **Envoy Dax** #1 | Singles | `:GLITCH` | Heavy Steel/Electric breacher · Ace: **Magnezone** (Lv 87) | 2 | Dax cracks the prototype bay for Genesect |
| 6 | 3.5 | `263` Iron Pit / Vault Annex | **Envoy Dax** #2 | Doubles (w/ Roman) | `:FACTORY` | Brutal Ground/Steel Earthquake core · Ace: **Excadrill** (Lv 88) | 2 | Roman & Champion hold the Iron Pit archives |
| 7 | 4.2 | `900` Hallow Strait | **Quorum Auditor Squad** | Doubles (w/ Astrid) | `:WATER_SURFACE` | Dual-screen Storm/Water blockade · Ace: **Pelipper + Archaludon** (Lv 88) | 2 | Boarding action on Quorum siphon barge |
| 8 | 4.4 | `972` Tide-Vault Shoals | **Envoy Soren** #2 | Singles | `:UNDERWATER` | Dive/Rain pressure + Whirlpool · Ace: **Palafin-Hero** (Lv 89) | 2 | Soren tries to net Manaphy & the Eon pair |
| 9 | 4.6 | `905` Shardfall Isles | **Envoy Soren** #3 | Doubles (w/ Marisol) | `:STORMFRONT` | Electric/Water Terrain synergy · Ace: **Zapdos-counter / Iron Bundle** (Lv 90) | 2 | Clearing the Guardian shrines on Shardfall |
| 10 | 5.2 | `768` Dreaming Quarter | **Envoy Calista** #3 | Singles | `:MINDSCAPE` | Sleep/Hex Psychic nightmare · Ace: **Mega Gardevoir** (Lv 90) | 2 | Calista forces Darkrai's nightmare open |
| 11 | 5.5 | `860` Gloamwood | **Envoy Lyra** #2 | Singles | `:NEW_MOON` | Dark/Ghost offensive pivot · Ace: **Kingambit** (Lv 91) | 2 | Lyra hesitates when Celebi heals the glade |
| 12 | 6.2 | `308` Whalebone Vault | **Envoy Soren** #4 | Singles | `:FROZEN_LAKE` | Hail/Aurora Veil + Water breaker · Ace: **Baxcalibur** (Lv 92) | 2 | Soren attempts to siphon Kyogre's ice vault |
| 13 | 6.4 | `783` Duneholt Undersands | **Envoy Dax** #3 | Singles | `:DESERT` | Sand Rush/Sun hybrid breacher · Ace: **Mega Tyranitar** (Lv 92) | 2 | Dax cracks the Undersands seal for Groudon |
| 14 | 6.6 | `974` Ashen Atoll | **Arch-Auditor Cassian Rowe** #1 | Singles | `:VOLCANIC` | Terrain-denial Balance · Ace: **Mega Metagross** (Lv 94) | 3 | Rowe's first personal intervention; steals 1 siphon charge |
| 15 | 7.3 | `746` Stormwatch Roof | **Envoy Dax** #4 | Singles | `:STORMFRONT` | Heavy Steel/Rock/Electric wallbreaker · Ace: **Mega Aggron** (Lv 94) | 2 | Dax's final stand on the Stormwatch lightning rods |
| 16 | 7.6 | `975` Starfall Observatory | **Envoy Lyra** #3 | Singles | `:STARLIGHT` | Dragon/Fairy/Ghost climax duel · Ace: **Mega Salamence** (Lv 95) | 3 | Lyra's test of conviction; defects to your side after loss |
| 17 | 8.2 | `976` Unfiled Vault Ch. 1 | **Soren & Calista** (Tag) | Doubles (w/ Reid) | `:FACTORY` | Rain/Terrain + Trick Room disruption · Aces: **Basculegion & Mega Gardevoir** (Lv 96) | 3 | Vault outer-lock tag gauntlet |
| 18 | 8.3 | `976` Unfiled Vault Ch. 2 | **Dax & Quorum Chief Guard** | Doubles (w/ Lyra) | `:NEON_GRID` | Steel/Electric hyper-offense · Aces: **Mega Tyranitar & Iron Hands** (Lv 96) | 3 | Lyra settles accounts with the Vault security core |
| 19 | 8.5 | `976` Unfiled Vault Core | **Arch-Auditor Cassian Rowe** #2 | Singles | `:GLITCH` | Reality-warping Null-Crown prototype · Ace: **Mega Rayquaza-tier / Ultra-Resonance Silvally-Null + 5 Ubers-grade** (Lv 98) | 3 | Rowe triggers the Unfiled Core and flees to the Dais |
| 20 | 9.5 | `977` The Nineteenth Dais | **Arch-Auditor Cassian Rowe** #3 (Final) | Singles | `:PRISM_ARENA` → `:ECLIPSE_FINALIS` | Full Null-Crown Sovereign 6-mon Lv 100 (`PG_CHAIN_LEDGER` strips 1 shield bar!) · Ace: **Null-Crown Eternatus-tier / Mega Metagross + Paradox/Legend vanguard** (Lv 100) | 4 (3 w/ Ledger) | Final Post-Game Boss before Arceus Convergence |

---

## 3. New Post-Game Region — **The Outer Shatter** (Maps `970–977`)

Unlocked once `S160 POSTGAME = ON` (Cap 100). Reached via Captain Astrid's fast-ferry from Ferrow's Landing (`100`) and Hallow Strait (`900`). Together with existing post-game maps (`900 Hallow Strait`, `901 Strait Seabed`, `905 Shardfall Isles`, `910 Distortion Core`), Velmora's post-game world spans **12 maps**.

| Map ID | Name | Size & Biome | Field Effect(s) | Connections | Landmarks, Encounters & Dungeon Puzzles |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **`970`** | **Breakwater Reach** | `48×38` Outer Archipelago Port Town | `:BEACH` | Ferry `100`/`900`, North `971`, East `972` | Captain Astrid's coastal HQ, Professor Larch's Registry Annex (living dex board), Healing Pier, Fly Point, Quorum blockade wreck. |
| **`971`** | **Shatterglass Causeway** | `76×44` Wind-scoured sea-glass cliffs | `:GLASS_DUNES` / `:MOUNTAIN` | South `970`, North `973` | Prismatic tide-bridge cliffs; 10 high-level route trainers (Lv 84–88); hidden glass alcoves for Ultra Beast / Paradox resonance rifts. |
| **`972`** | **Tide-Vault Shoals** | `72×52` Coral reef arches & Dive trenches | `:WATER_SURFACE` / `:UNDERWATER` | West `970`, South `901`, North `973` | Coral surf maze + Dive sunken temple leading to Manaphy & Tapu Fini shrines; 10 sea trainers & Quorum hydro-scouts (Lv 86–90). |
| **`973`** | **Driftwood Bastion** | `58×44` Grand Outer Island Hub Town | `:CITY` | South `971`/`972`, West `974`, North `975` | **The Prism Pavilion** (battle facility hall, `973` interior), Grand Move Tutor Pavilion, Bottle Cap / Mint Exchange, Guild Rest Hall, Fly Point. |
| **`974`** | **Ashen Atoll** | `78×50` Black-sand geothermal caldera | `:ASHEN_WASTE` / `:VOLCANIC` | East `973`, North `976` | Basalt magma vents, sunken thermal pools (Volcanion / Chi-Yu shrines), 12 Ace/Quorum trainers (Lv 90–94), geothermal valve road puzzle. |
| **`975`** | **Starfall Observatory** | `70×56` Cloud-piercing astronomical plateau | `:STARLIGHT` / `:RAINBOW` | South `973`, North `977` | Ancient brass astrolabe plaza (Jirachi / Deoxys / Dialga / Palkia / Necrozma rift focal point), 12 elite trainers (Lv 92–96), 3-lens starlight mirror puzzle. |
| **`976`** | **The Unfiled Vault** | `64×64` 3-Chamber Quorum Stronghold Dungeon | `:FACTORY` / `:NEON_GRID` / `:GLITCH` | South `974` | **3-Room Dungeon Puzzle:** Ch.1 Resonance Switch-Rails (signal gates + crate weights), Ch.2 Null-Shield Laser Mirrors (prism redirection), Ch.3 Glitch-Phase Bridge (alternating solid/phased tiles). Houses Battles #17–#19. |
| **`977`** | **The Nineteenth Dais** | `44×44` Suspended Oceanic Prism Ring | `:PRISM_ARENA` / `:ECLIPSE_FINALIS` | South `975` | Open-sky floating marble ring surrounded by 18 glowing Plate obelisks and Rowe's fractured 19th Null-Obelisk. Hosts Battle #20 (Rowe Final) & `:PG_ARCEUS` Convergence. |

---

## 4. Complete 9-Episode / 56-Section Breakdown & 69/69 Legendary Mapping

Every single one of the **69 existing post-game boss legendaries** + **2 post-game gifts** from `134_EventMons_Postgame.rb`, `135_EventMons_Rimeholt.rb`, and `138_EventMons_Reboot_And_Catalogue.rb` is explicitly assigned below (**69/69 bosses + 2/2 gifts = 71/71 IDs accounted for, zero omissions**):

### Episode 1 — **The Open Harbor** (6 Sections · 10 Story Trainers · 2 Villain Fights · 6 Legends)
*Theme:* Life after the Coronation; strange resonance spikes across Elowen and the opening of Breakwater Reach.  
*Companions:* Reid, Tessa, Professor Larch, Dorian, Juno.
- **1.1 Opening Night at Crownhaven Opera (`491`/Opera):** Dorian invites the Champion to the first uncensored Opera since the Accord fell; resonance surge awakens **`:PG_MELOETTA`** (`:GRAND_STAGE`, Lv 85). 2 Opera Duelists.
- **1.2 The Three Border Stones (Elowen Roads):** Juno reports ancient stones trembling at Elowen's borders; confront **`:PG_OKIDOGI`**, **`:PG_MUNKIDORI`**, and **`:PG_FEZANDIPITI`** (`:FAIRY_TALE`, Lv 84 each). 3 Forest Wardens.
- **1.3 The Bride Tree (`708`):** Catch **Envoy Calista (#1)** trying to drain the grove's aura; after defeating her, face **`:PG_OGERPON`** (4-bar mask duel on `:FLOWER_GARDEN`, Lv 88).
- **1.4 The Bitter Mochi Seal (Underveil / Lightless Deep):** Corvin & Nyx investigate black mochi leaking beneath the Moon Market; confront **`:PG_PECHARUNT`** (`:NEW_MOON`, Lv 86). 2 Underveil Scouts.
- **1.5 Crossing to Breakwater Reach (`100` → `970`):** Captain Astrid sails you to the newly chartered Outer Shatter port; **Envoy Soren (#2)** blockades the harbor pier. 3 Quorum Deckhands.
- **1.6 Larch's Registry Annex (`970`):** Professor Larch establishes the Outer Shatter Registry; unlocks **`PG_CHAIN_ATLAS` Part 1** and **`PG_CHAIN_VIGIL` Part 1** (Harlan & Mina spot the first Zygarde Core).

### Episode 2 — **Braille & Mirrors** (6 Sections · 11 Story Trainers · 2 Villain Fights · 9 Legends)
*Theme:* Cracking ancient Ossarian/Isenmar vaults before the Quorum siphons the Titan & Lake resonance.  
*Companions:* Mila, Sahar, Ilsa, Mentor Tove.
- **2.1 Stonesleep Awakening (`788`):** Mila deciphers the Braille tablet at Stonesleep; 3 Ruin Scholars guard the outer nave; battle **`:PG_REGIROCK`** (`:CAVE`, Lv 84).
- **2.2 Calista in the Vaults (`788` / `308` / Cogsworth):** Defeat **Envoy Calista (#3)** racing for the Titan keys, then calm **`:PG_REGICE`** (Whalebone Vault `308`, `:FROZEN_LAKE`, Lv 84) and **`:PG_REGISTEEL`** (Cogsworth core, `:FACTORY`, Lv 84). 2 Vault Engineers.
- **2.3 Lightning & Fang (Static Tunnels & Wyrmscar):** Unlock the twin modern chambers for **`:PG_REGIELEKI`** (`:NEON_GRID`, Lv 86) and **`:PG_REGIDRAGO`** (`:DRAGONS_DEN`, Lv 86), then open the Aurelia Ruin Vault for **`:PG_REGIGIGAS`** (`:CAVE`, Lv 90). 2 Ruin Wardens.
- **2.4 The Three Mirror Lakes (`742` / `300` / `650`):** Ilsa guides you across Velmora's three mirror lakes to settle **`:PG_UXIE`** (`:MINDSCAPE`), **`:PG_MESPRIT`** (`:WATER_SURFACE`), and **`:PG_AZELF`** (`:WATER_SURFACE`, Lv 84 each).
- **2.5 Shatterglass Causeway (`971`):** First road push north from Breakwater Reach across gleaming sea-glass cliffs; 4 Causeway Trainers (Lv 85–87). Unlocks **`PG_CHAIN_LEDGER` Part 1** & **`PG_CHAIN_HEARTHS` Part 1**.
- **2.6 The Glass Duel (`971` → `973`):** **Envoy Lyra (#4)** intercepts you at the Causeway arch, testing whether the new Champion has the spine to govern unbound power. Entering **Driftwood Bastion (`973`)** unlocks **The Prism Pavilion**!

### Episode 3 — **Null & Iron Scrolls** (6 Sections · 12 Story Trainers · 2 Villain Fights · 1 Boss Legend + 2 Gifts + 3 Swords)
*Theme:* Facing the Directorate's darkest laboratory remnants and Kaito's martial reckoning.  
*Companions:* Roman, Kaito, Magnus, Broker Maren.
- **3.1 The Black Site Cradle (`699`):** Roman & Maren escort you back to Meridian Black Site (`699`). The Ch 10 cradle opens: receive gift **`:PG_TYPENULL`** ("Null", Lv 82). 3 Residual Security Bots/Techs.
- **3.2 Prototype Bay Breach (`699`):** **Envoy Dax (#5)** blows open the archive vault on `:GLITCH` field; after defeating Dax, calm awakened **`:PG_GENESECT`** (`:FACTORY`, Lv 88).
- **3.3 The Five-Round Iron Pit (`263`):** Kaito opens the post-game 5-round martial gauntlet (5 Pit Challengers, Lv 86–89) to prove your discipline; receive gift **`:PG_KUBFU`** (Lv 80) and unlock both Scroll Towers.
- **3.4 The Three Swords of Justice (`263` Shafts / Long Drop / Royal Chase):** Following Kaito & Juno's pins, settle **`:PG_ROAM_COBALION`** (`:COLOSSEUM`, Lv 86), **`:PG_ROAM_TERRAKION`** (`:CAVE`, Lv 86), and **`:PG_ROAM_VIRIZION`** (`:MEADOW`, Lv 86). 2 Martial Adepts.
- **3.5 Iron Pit Archive Defence (`263`):** **Envoy Dax (#6)** returns with a heavy breacher squad in a Doubles battle alongside Roman; Dax reveals Rowe's "Null-Crown" codename for the first time. 2 Quorum Breachers.
- **3.6 Bastion Recon (`973`):** Advance **`PG_CHAIN_ATLAS` Part 2** and **`PG_CHAIN_VIGIL` Part 2**.

### Episode 4 — **Wings Over Hallow Strait** (6 Sections · 10 Story Trainers · 3 Villain Fights · 10 Legends)
*Theme:* Quorum naval siphons threaten the sea lanes, Guardian shrines, and winged roamers of Hallow Strait.  
*Companions:* Captain Astrid, Marisol, Odessa.
- **4.1 The Three Winged Gales (Hoarwood / Stormfront / Cinderhorn):** Odessa tracks atmospheric shear across three summits; calm **`:PG_ROAM_ARTICUNO`** (`:FROZEN_LAKE`), **`:PG_ROAM_ZAPDOS`** (`:STORMFRONT`), and **`:PG_ROAM_MOLTRES`** (`:VOLCANIC`, Lv 85 each). 3 Sky Rangers.
- **4.2 Boarding the Siphon Barge (`900`):** Captain Astrid pulls alongside a Quorum siphon hull; fight **Quorum Auditor Squad (#7)** in Doubles beside Astrid on `:WATER_SURFACE`. 2 Quorum Sailors.
- **4.3 Tide-Vault Shoals (`972`):** Navigate coral arches & Dive trenches (5 Shoal Trainers, Lv 87–90); settle **`:PG_ROAM_LATIAS`** (`900`), **`:PG_ROAM_LATIOS`** (`901`), and **`:PG_ROAM_MANAPHY`** (Seabed, `:UNDERWATER`, Lv 84).
- **4.4 Reef Ambush (`972`):** **Envoy Soren (#8)** springs an underwater ambush trying to trap the Eon resonance; after defeat, Soren reveals why he fears an unchained sea.
- **4.5 The Four Island Guardians (`905` Shardfall Isles):** Marisol leads you across Shardfall's four corner altars to test yourself against **`:PG_TAPUKOKO`**, **`:PG_TAPULELE`**, **`:PG_TAPUBULU`**, and **`:PG_TAPUFINI`** (4 Guardians, `:PG_TAPUS`).
- **4.6 Storm Over Shardfall (`905`):** **Envoy Soren (#9)** makes a desperate Doubles stand alongside his hydro-corps against you & Marisol on `:STORMFRONT`. Advance **`PG_CHAIN_LEDGER` Part 2** & **`PG_CHAIN_HEARTHS` Part 2**.

### Episode 5 — **Canopy & Moon** (6 Sections · 11 Story Trainers · 2 Villain Fights · 10 Legends)
*Theme:* Shadows, dreams, and ancient woodland curses stirred by Calista's psychic siphons.  
*Companions:* Chief Haru, Nyx, Celestine, Corvin, Mina, Ysolde.
- **5.1 Vane Hall & The Dreaming Quarter (`383` / `768`):** Ysolde reports sleeping townsfolk trapped in dark loops; calm **`:PG_ROAM_DARKRAI`** (Vane Hall, `:HOLLOW_CATHEDRAL`, Lv 86) and **`:PG_ROAM_CRESSELIA`** (Dreaming Quarter `768`, `:MINDSCAPE`, Lv 86). 3 Dream Wardens.
- **5.2 Calista's Nightmare Trap (`768`):** **Envoy Calista (#10)** hijacks the Mindscape to siphon Darkrai's pitch-black resonance; defeat her in Singles to shatter her prism anchor.
- **5.3 The Gloamwood Clearing (`860`):** Celestine opens the ancient fairy sanctuary; settle **`:PG_ROAM_DIANCIE`** (`:FAIRY_TALE`, Lv 85), **`:PG_ROAM_SHAYMIN`** (`:FLOWER_GARDEN`, Lv 84), and **`:PG_ROAM_CELEBI`** (`:SILKWOOD`, Lv 84). 3 Fae Keepers.
- **5.4 Moon Market & Quiet Ward (Underveil / Mirefen):** Nyx & Corvin trace contraband rings and living shadows to **`:PG_ROAM_HOOPA`** (`:NEW_MOON`, Lv 86) and **`:PG_ROAM_MARSHADOW`** (`:HOLLOW_CATHEDRAL`, Lv 86). 2 Shadow Brokers.
- **5.5 Lyra Under the New Moon (`860`):** **Envoy Lyra (#11)** arrives to salvage Calista's data but visibly falters when Celebi restores the blighted grove; after losing to you, she leaves a keycard fragment behind. 3 Quorum Scouts.
- **5.6 The Harvest Crown (`701` Hoarwood):** Chief Haru & Mina uncover the old Hoarwood harvest shrine; calm **`:PG_GLASTRIER`**, **`:PG_SPECTRIER`**, and **`:PG_CALYREX`** (`:PG_CALYREX`). Advance **`PG_CHAIN_ATLAS` Part 3** & **`PG_CHAIN_VIGIL` Part 3**.

### Episode 6 — **Tempest & Ember** (7 Sections · 11 Story Trainers · 3 Villain Fights · 10 Legends)
*Theme:* Elemental titans stir across sea, sand, and magma as Arch-Auditor Rowe steps onto the board in person.  
*Companions:* Anja, Brann, Sahar, Rook, Sigrun, Mentor Tove.
- **6.1 The Three Beasts of Velmora (Static Tunnels / Undersands / Lake Rime):** Rook, Sahar, and Anja track three streaking beasts: **`:PG_ROAM_RAIKOU`** (`:NEON_GRID`, Lv 85), **`:PG_ROAM_ENTEI`** (`:DESERT`, Lv 85), and **`:PG_ROAM_SUICUNE`** (`:WATER_SURFACE`, Lv 85). 3 Trail Scouts.
- **6.2 Whalebone Vault Siege (`308`):** **Envoy Soren (#12)** tries one last time to siphon the frozen trench; after defeating Soren, Anja unlocks the deep vault for rematch/capture of **`:PG_KYOGRE`** (`:WATER_SURFACE`, Lv 95).
- **6.3 Cinderhorn & Scaldwater (`664` / Ashen Vents):** Brann & Sigrun quell twin geothermal eruptions caused by Quorum drilling: **`:PG_ROAM_HEATRAN`** (`:VOLCANIC`, Lv 86) and **`:PG_ROAM_VOLCANION`** (`:ASHEN_WASTE`, Lv 86). 2 Caldera Smiths.
- **6.4 Undersands Breach (`783`):** **Envoy Dax (#13)** cracks Duneholt's lower seal; defeat him on `:DESERT`, then face **`:PG_GROUDON`** (`:DESERT`, Lv 95) beside Sahar.
- **6.5 Skyreach Summit (`746` / Skyreach):** With sea and earth awakened, ascend Skyreach to earn the respect of **`:PG_RAYQUAZA`** (`:STORMFRONT`, Lv 98). 2 Sky Monks.
- **6.6 Ashen Atoll & Rowe's Gambit (`974`):** Push west from Driftwood Bastion across volcanic **Ashen Atoll (`974`)** (4 Atoll Ace Trainers, Lv 91–94). At the central obsidian bridge, **Arch-Auditor Cassian Rowe (#14)** steps out in person—calmly debating why Velmora cannot survive 69 free gods—and battles you on `:VOLCANIC` before withdrawing with a charged siphon core.
- **6.7 The Ruin Shrines (Four Kingdoms):** Rowe's siphon shock cracks four ancient disaster seals; settle **`:PG_WOCHIEN`**, **`:PG_CHIENPAO`**, **`:PG_TINGLU`**, and **`:PG_CHIYU`** (`:PG_RUIN_QUARTET`) before advancing **`PG_CHAIN_LEDGER` Part 3** & **`PG_CHAIN_HEARTHS` Part 3**.

### Episode 7 — **Truth, Ideals & Starfall** (7 Sections · 11 Story Trainers · 2 Villain Fights · 14 Legends)
*Theme:* Cosmic rifts open above Starfall Observatory; the Tao Trio, Ultra Beasts, Paradoxes, and Creation echoes converge, and Envoy Lyra breaks with Rowe.  
*Companions:* Rook, Sigrun, Bastian, Dorian, Tamsin, Magnus, Ilsa, Radical Daro.
- **7.1 Wishes, Sparks & Thoughts (Velmora Encores):** Clear five quiet Warden pins before the sky tears: **`:PG_ROAM_VICTINI`** (Dorian, `:GRAND_STAGE`, Lv 84), **`:PG_ROAM_JIRACHI`** (Tamsin, `:RAINBOW`, Lv 84), **`:PG_ROAM_ZERAORA`** (Magnus, `:NEON_GRID`, Lv 86), **`:PG_ROAM_MEW`** (Ilsa, `:MINDSCAPE`, Lv 84), and **`:PG_ROAM_DEOXYS`** (Bastian, `:CRYSTAL_CAVERN`, Lv 88). 2 Observatory Scholars.
- **7.2 The Tao Trio Awakening (`746` / Wyrmscar / Frostfang):** Rook & Sigrun witness Truth and Ideals colliding under the Quorum's sky-array; battle **`:PG_ZEKROM`** (`746`, `:STORMFRONT`, Lv 95), **`:PG_RESHIRAM`** (Wyrmscar, `:DRAGONS_DEN`, Lv 95), and **`:PG_KYUREM`** (Frostfang core, `:FROZEN_LAKE`, Lv 98).
- **7.3 Dax's Last Stand (`746` Roof):** **Envoy Dax (#15)** holds the Stormwatch lightning relay to buy Rowe time; after defeat, Dax concedes the Champion earned the sky and hands over the Vault transit cipher. 3 Quorum Storm-Troopers.
- **7.4 Starfall Observatory Ascent (`975`):** Climb the cloud-piercing plateau north of Driftwood Bastion (6 Starfall Ace Trainers, Lv 93–96) and solve the 3-lens Starlight Mirror puzzle.
- **7.5 Rifts of Space, Time & Paradox (`975`):** The Observatory's lenses stabilize five high-tier anomalies: **`:PG_NIHILEGO`** & **`:PG_POIPOLE`** (`:PG_UBS`), **`:PG_WALKINGWAKE`** & **`:PG_IRONLEAVES`** (`:PG_PARADOX`), plus **`:PG_DIALGA`**, **`:PG_PALKIA`**, and **`:PG_NECROZMA`** (`:PG_BOX_LEGENDS`).
- **7.6 Lyra Under Starlight (`975`):** **Envoy Lyra (#16)** meets you at the astrolabe ring on `:STARLIGHT`. Defeating her breaks Rowe's hold on her—she reveals the exact entrance to **The Unfiled Vault (`976`)** and swears to fight beside you inside.
- **7.7 Atlas Complete (`970`):** Advance **`PG_CHAIN_ATLAS` Part 4** (Living Atlas Diploma & Shiny Charm).

### Episode 8 — **The Unfiled Vault** (6 Sections · 12 Story Trainers · 3 Villain Fights · 2 Legends)
*Theme:* Storming Rowe's subterranean stronghold with Reid, Lyra, Harlan, and unlikely parole testimony from Director Orin & Dr. Solis.  
*Companions:* Champion Harlan, Reid, Tessa, Mila, Roman, Mina, Envoy Lyra (ally), Dr. Solis (defector), Director Orin (parole briefing).
- **8.1 Parole Testimony & Vault Entry (`491` → `976`):** Under Harlan's guard, imprisoned Director Orin Vey confirms Rowe stole his Continuity Ledger and gives Dr. Solis the override key to `976 The Unfiled Vault`. 4 Vault Guard Trainers (Lv 94–96).
- **8.2 Chamber 1 — Resonance Switch-Rails (`976`):** Solve the signal-rail/crate puzzle, battle 4 Quorum Engineers, then team up with **Reid** in a Tag Battle vs. **Soren & Calista (#17)** (`:FACTORY`).
- **8.3 Chamber 2 — Null-Shield Mirrors (`976`):** Solve the prism-mirror hall, battle 4 Vault Sentinels, then team up with **Lyra** in a Tag Battle vs. **Dax & Quorum Chief Guard (#18)** (`:NEON_GRID`).
- **8.4 The Distortion Tear (`910`):** Rowe's failing Containment Core rips open a link straight into Antumbra's Distortion Core (`910`); face **`:PG_GIRATINA`** (`:INVERSE`, Lv 98) to stabilize the Vault floor.
- **8.5 Chamber 3 — Glitch-Phase Core (`976`):** Cross the phase-bridge puzzle to confront **Arch-Auditor Cassian Rowe (#19)** on `:GLITCH` field (Lv 98). Even beaten, Rowe activates his personal warp carrying the nearly complete Null-Crown straight to **The Nineteenth Dais (`977`)**.
- **8.6 The Quiet Vigil Complete (Crownhaven):** Complete **`PG_CHAIN_VIGIL` Part 4**, **`PG_CHAIN_LEDGER` Part 4**, and **`PG_CHAIN_HEARTHS` Part 4**; Mina & Harlan summon **`:PG_ZYGARDE`** (`:PRISM_ARENA`, Lv 98) as Velmora's guardian of balance before the final ascent.

### Episode 9 — **The Nineteenth Dais** (6 Sections · 8 Story Trainers · 1 Final Villain Fight · 1 Final Legend + Champion Defence + Epilogue)
*Theme:* Defending the Champion's throne, shattering the synthetic Null-Crown, meeting Arceus freely, and closing Velmora's story.  
*Companions:* Full Rev 2.1 Ensemble + All 19 Wardens.
- **9.1 The Five-Round Champion Defence (`491` Prism Arena):** Before the final ferry to the Dais, five challengers step up to test the reigning Champion across 5 full Lv 96–98 singles bouts (8 total pre-climax/exhibition story trainers across 9.1–9.3):
  1. **Reid** (Partner rival — balanced offensive ace Lv 96)
  2. **Tessa** (Tactical field-controller Lv 97)
  3. **Mila** (Precision Psychic/Dark strategist Lv 97)
  4. **Roman** (Heavy Steel/Fighting powerhouse Lv 98)
  5. **Champion Harlan** (Former Champion's full-strength torch-pass Lv 98; repeatable post-epilogue with rotating Warden Wildcard challengers!)
- **9.2 The Outer Honor Guard (`975` → `977`):** 3 Elite Quorum Holdouts guard the sky-bridge to `977 The Nineteenth Dais` (Lv 97–98).
- **9.3 The Eighteen Obelisks (`977`):** All 19 Wardens arrive via Astrid's air/sea fleet to anchor the 18 Plate Obelisks around the oceanic ring. If you completed `PG_CHAIN_LEDGER`, Broker Maren & Astrid detonate the siphoned relays, stripping **1 full shield bar** from Rowe's Null-Crown!
- **9.4 Final Post-Game Boss — Arch-Auditor Cassian Rowe (#20, `977`):** Lv 100 6-Pokémon Sovereign showdown shifting from `:PRISM_ARENA` to `:ECLIPSE_FINALIS` on his final bar (4 bars Standard / 3 bars if `PG_CHAIN_LEDGER` completed). After defeat, Rowe lays down his brass ledger—conceding that Velmora's people, not an audit sheet, will guard its future—and surrenders to Harlan.
- **9.5 The Convergence — `:PG_ARCEUS` (`977`):** With the synthetic 19th Obelisk shattered, **`:PG_ARCEUS`** (Lv 100, 4-bar `:PRISM_ARENA` boss) descends—not chained, not coerced, but testing the Champion who kept Velmora free. Catchable on its final bar!
- **9.6 Grand Epilogue (`100` Ferrow's Landing & `973` Driftwood Bastion):** Sunset harbor celebration featuring personalized Rev 2.1 epilogue vignettes for Reid, Tessa, Mila, Roman, Mina, Harlan, Tove, Larch, Astrid, Maren, Lyra (reformed Pavilion scout), and every restored Hearth from `PG_CHAIN_HEARTHS`, unlocking permanent replayable **Champion Defence** & **Prism Pavilion Sovereign Rush**.

---

## 5. Four Cross-Episode Quest Chains (4 Parts Each · 16 Steps Total)

| Chain ID & Title | Leads | Part 1 | Part 2 | Part 3 | Part 4 & Finale Payoff |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`PG_CHAIN_ATLAS`**<br>*Larch's Living Atlas* | Prof. Larch (`970`) | **Ep 1:** 150 registered → Exp. Charm+ & 30 Ultra Balls | **Ep 3:** 300 registered → Ability Patch ×2 & 5 Rare Candies | **Ep 5:** 500 registered → Master Ball & Gold Bottle Cap ×2 | **Ep 7:** Complete Velmora + Outer Shatter Registry → **Shiny Charm**, **Living Atlas Diploma**, Larch Exhibition Battle |
| **`PG_CHAIN_LEDGER`**<br>*The Unfiled Ledger* | Broker Maren & Capt. Astrid | **Ep 2 (`181` Lumen Under-Grid):** Raid Quorum Siphon Cache #1 → 50k + Choice Scarf | **Ep 4 (`972` Reef Cache):** Sink Siphon Cache #2 → Choice Specs + Ability Capsule | **Ep 6 (`249` Slag-Vault):** Dismantle Cache #3 → Life Orb + Assault Vest | **Ep 8 (`974` Atoll Bunker):** Destroy Master Relay #4 → **Strips 1 Shield Bar from Rowe #20 in Ep 9!** |
| **`PG_CHAIN_HEARTHS`**<br>*Rebuilding the Seven Hearths* | Local Wardens | **Ep 2 (Saltmere Breakwater):** Deliver timber & clear tide-debris w/ Marisol → unlocks Mint Stall | **Ep 4 (Mirefen Clinic Wing):** Restore medical annex w/ Corvin → unlocks Bottle Cap Exchange | **Ep 6 (Duneholt Oasis Well):** Unblock aquifer w/ Sahar → unlocks Free Move Relearner | **Ep 8 (Crownhaven Open Opera):** Stage free gala w/ Dorian → **Unlocks extended Ep 9 Epilogue scenes + Prism Ribbon** |
| **`PG_CHAIN_VIGIL`**<br>*The Quiet Vigil* | Harlan & Mina | **Ep 1 (`527`/`970`):** Locate Zygarde Core #1 → 20% Cells synced | **Ep 3 (`661` Ironway):** Locate Core #2 → 50% Form preview + Cell Cube | **Ep 5 (`860` Gloamwood):** Locate Core #3 → Core Enforcer Tutor | **Ep 8 (`491` Crownhaven):** Harmonize Core #4 → **Unlocks `:PG_ZYGARDE` Complete Trial (Lv 98)!** |

---

## 6. Battle Facility Spec — **The Prism Pavilion** (Upgrading `030_Ceremony_Ladder.rb`)

Located in **Driftwood Bastion (`973`)** with instant shuttle from Crownhaven Grounds (`491`):

### Four Playable Modes
1. **Singles Streak** (Lv 100 Open or Flat Lv 50 · 3v3 or 6v6 · continuous streak counter & best-streak leaderboard)
2. **Doubles Streak** (Lv 100 Open or Flat Lv 50 · 4v4 VGC-style or 6v6)
3. **Prism Field-Draft** *(Prismfall's signature facility mode!)*: Every 5-battle set locks onto a rotating Velmora Field Effect (`:NEON_GRID`, `:SWAMP`, `:GLASS_DUNES`, `:STARLIGHT`, `:CHESS_BOARD`, `:MIRROR_ARENA`, `:VOLCANIC`, `:INVERSE`, `:FROZEN_LAKE`, `:FAIRY_TALE`). The player sees the upcoming Field **before** locking in their 6-mon party!
4. **Rental Showcase:** 12 curated competitive 6-Pokémon rental teams themed after iconic figures (Reid's Swift Core, Tessa's Trick Room, Harlan's Champion Balance, Magnus's Heavy Iron, Anja's Hailstorm, Sigrun's Dragon Dance, Nyx's Moon Veil, Shelly's Web Swarm, Shiv's Hyper-Offense, Nova's Sun/Fairy, Tove's Fighting Dojo, Lyra's Starlight).

### Scale: 240-Trainer Pool + 36 Named Pavilion Bosses (Beats Reborn's 234 / 36)
- **240-Trainer Pool** across 5 progressive streak tiers (`1–10 Challenger [48]`, `11–20 Veteran [48]`, `21–30 Frontier [48]`, `31–40 Ace [48]`, `41+ Sovereign [48]`) built directly as an expansion module on `Prismfall::GroundsLadder` (`030_Ceremony_Ladder.rb`).
- **All 36 Pavilion Bosses** (every 10th streak battle + unlockable **Boss Rush**):
  - **18 Velmora Wardens (Lv 100 Pavilion Rematches on their home fields):** Dorian, Tamsin, Marisol, Rook, Sahar, Corvin, Brann, Kaito, Juno, Anja, Odessa, Ilsa, Bastian, Ysolde, Magnus, Nyx, Celestine, Sigrun (18).
  - **5 Rivals (Lv 100):** Reid, Tessa, Mila, Roman, Mina (5).
  - **5 Story Figures (Lv 100):** Champion Harlan, Chief Haru, Captain Astrid, Broker Maren, Radical Daro (5).
  - **7 Forefathers Cameos (Lv 100):** Shelly, Garret, Amaria, Titania, Shiv, Lin, Nova (7).
  - **1 Pavilion Director (Lv 100):** Mentor Tove (36th Sovereign Boss, `:COLOSSEUM` / `:PRISM_ARENA`).
- **Pavilion BP Counter:** Ability Patch (`50 BP`), Golden Bottle Cap (`40 BP`), Bottle Cap (`15 BP`), Any Nature Mint (`15 BP`), Choice Band/Specs/Scarf/Life Orb/Leftovers/Focus Sash/Assault Vest/Heavy-Duty Boots (`20 BP`), Exclusive Move Tutors (`10 BP`), **`Prism Sovereign` Ribbon** (defeat all 36 bosses).

---

## 7. Next-Step Handoff Split (Claude vs. Gemini)
- **Claude (Battle & Systems):**
  1. Register `PG_EP1..PG_EP9` and `PG_CHAIN_ATLAS / LEDGER / HEARTHS / VIGIL` quests & flags (`S270+` / `flags.yaml`).
  2. Build the 96 story trainer teams, 20 Unseen Quorum villain teams (from §2 table), 5-round Champion Defence, and expand `030_Ceremony_Ladder.rb` into **The Prism Pavilion** (240 pool, 36 bosses, 4 modes, harness tests).
- **Gemini (World, Art & Dialogue — ready on green light):**
  1. Build all 8 Outer Shatter maps (`970–977`, Grand Map v2 standard, `depthkit`, panoramas, `0 REACH`).
  2. Create B2W2 battle fronts + overworlds + 1-portrait packs for **Cassian Rowe, Soren, Calista, Dax, Lyra**.
  3. Voice all 56 episode sections, 16 chain steps, and 36 Pavilion Boss pre/post lines (zero stage directions, 100% Rev 2.1).

---

## 8. Bonus Handoff: Voiced Replacements for Claude's 10 `# PLACEHOLDER` Lines in `mapgen/layouts/story_zzz_door_fixes.py`

Since `story_zzz_door_fixes.py` is Claude-owned, here are drop-in voiced replacements for lines `337–357`:
- **Line 337 (`180` Council guard, `STORY_CHAPTER >= 6`):** `"Directorate Security: The Council's gavel is down for the week. Keep your badge visible and you may walk the upper marble."`
- **Line 345 (`160` Grotto skiff, `badge_count >= 10`):** `"A tarred skiff tugs gently at its mooring ring beneath the quay. The ebb is slack enough to slip past the breakwater into the sea caves."`
- **Line 347 (`160` Grotto skiff, `badge_count < 10`):** `"A tarred skiff slaps hard against the pilings. Whitecaps boil over the outer breakwater—no sane oar crosses that tide yet."`
- **Line 352 (`200` West to Dry Tide, Ch 14):** `"Heavy iron bars lock the west Sandgate. Drift-sand has piled half up the timbers since the last caravan."`
- **Line 353 (`680` North Trail to Mothwell, Ch 17):** `"A fresh mudslide chokes the north ravine, marked with surveyor's red hemp until the wardens clear the scree."`
- **Line 354 (`634` South-West to Pilgrim Pass, Ch 19):** `"A braided bronze chain hangs across the Pilgrim Pass, its Accord wax seal still unbroken until the Festival summons."`
- **Line 355 (`670` West to Ashkaar Siege Camp, Ch 18):** `"Ashkaar outriders bar the west cutting with crossed lances—no civilian passage while the camp drums beat."`
- **Line 356 (`673` North to Cinder Cape Warfort, Ch 18):** `"Dominion pickets stand shoulder to shoulder across the basalt causeway, waving every traveller south of the cape."`
- **Line 357 (`721` East War-Road to Skaldfast Outer Walls, Ch 18):** `"Isenmar shield-bearers hold the glacial bridgehead, turning all non-military traffic back from Skaldfast's outer curtain."`
