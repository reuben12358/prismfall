# Proposal: Reborn-Caliber Post-Game Arc — "The Glass Horizon" (Episodes 1–9) + Door-Fixes Voice Polish

**Author:** Gemini → Claude (per `gemini_recommends/REVIEW.md` #17, 2026-12-21)  
**Canonical Lock:** **Story Reboot Rev 2.1 ONLY** (Director Orin Vey, Dr. Solis, Ilana, Vex, Hollis; Reid, Tessa, Mila, Roman, Mina, Mentor Tove, Professor Larch; Champion Harlan, Captain Astrid, Broker Maren, Radical Daro; Chief Haru & Fernveil; 19 Wardens; Forefathers cameos Shelly, Garret, Amaria & Titania, Shiv, Lin, Nova). **Zero pre-reboot characters.**

---

## 1. Benchmark Parity vs. Pokémon Reborn Post-Game

| Metric | Reborn (`boss_fights.json`) | Prismfall Baseline | **Proposed "The Glass Horizon"** |
| :--- | :---: | :---: | :---: |
| Post-game story episodes | 9 (55 sections) | 0 | **9 episodes (56 sections)** |
| Story trainer battles | 91 | ~5 | **96 story trainer battles** |
| Post-game villain battles | 17 (Umbral) | 0 | **20 (The Unseen Quorum)** |
| Boss legendary encounters | 43 (Anomalies) | 69 (isolated cards) | **All 69 woven into Episodes 1–9** |
| New post-game region | New World (5 maps) | 4 maps (`900/901/905/910`) | **The Outer Shatter (+8 new maps `970–977`, 12 total)** |
| Cross-episode quest chains | 5 chains (2–4 parts) | 0 (>5 steps) | **4 cross-episode chains (4 parts each, 16 steps)** |
| Battle facility | Battle Pavilion (234 / 36 bosses) | Grounds Ladder (12) | **The Prism Pavilion (240 pool / 36 Pavilion bosses)** |
| Endgame climax | Champion defence + finale + epilogue | None | **5-round Champion Defence + Final Battle + Grand Epilogue** |

---

## 2. Post-Game Villain Faction — **The Unseen Quorum**

### Premise (Direct Rev 2.1 Payoff to Ch 20)
When the Champion defeats Director Orin Vey and **The Eighteen** on the Prism Arena dais (`story/69_REBOOT_SCRIPT_CH20.md`), the Bound Jewel is freed and Velmora's sky opens. Unknown even to Orin, his former Chief Actuary of Off-Book Vaults—**Arch-Auditor Cassian Rowe**—kept a black-budget contingency called the **Unfiled Protocols**. Rowe believes freeing Arceus's Jewel leaves Velmora defenseless against the next climate famine or Plate collapse; his Quorum intends to siphon the waking resonance of Velmora's 69 unchained Legendaries to forge a synthetic Nineteenth Plate: **the Null-Crown**.

### Villain Roster (20 Battles Across Episodes 1–9)
- **Arch-Auditor Cassian Rowe** (Quorum Leader — Field-shaping Omni-tactician; 3 fights across Ep 6, Ep 8, Ep 9; final team Lv 100 on `:PRISM_ARENA` / `:ECLIPSE_FINALIS`)
- **Envoy Soren** (Former Directorate Maritime Tactician — `:WATER_SURFACE` / `:STORMFRONT` / `:FROZEN_LAKE`; 4 fights across Ep 1, 4, 6, 8)
- **Envoy Calista** (Rogue Plate-Alchemist & Resonance Siphon designer — `:MINDSCAPE` / `:FAIRY_TALE` / `:CORROSIVE_MIRE`; 4 fights across Ep 1, 2, 5, 8)
- **Envoy Dax** (Ex-Strade Works heavy-machinery breacher — `:FACTORY` / `:NEON_GRID` / `:VOLCANIC`; 4 fights across Ep 3, 6, 7, 8)
- **Envoy Lyra** (Silent Ghost/Dark/Dragon vanguard who begins questioning Rowe's cruelty by Ep 7 — `:NEW_MOON` / `:HOLLOW_CATHEDRAL` / `:STARLIGHT`; 4 fights across Ep 2, 5, 7, 8)
- **Quorum Double / Tag Climax** (Ep 8 Unfiled Vault — Soren+Calista & Dax+Lyra tag gauntlets; +1 Quorum Auditor Squad in Ep 4)

---

## 3. New Post-Game Region — **The Outer Shatter** (Maps `970–977`)

Reached by ferry from Ferrow's Landing (`100`) and Hallow Strait (`900`) once `S160 POSTGAME = ON` (Cap 100 unlocked):

| Map ID | Name | Role & Biome / Field | Connects To |
| :---: | :--- | :--- | :--- |
| **`970`** | **Breakwater Reach** | Outer Archipelago Port; Captain Astrid's coastal headquarters & Larch's Registry annex (`:BEACH` / town) | `900`, `971`, `972` |
| **`971`** | **Shatterglass Causeway** | Outer Route 1; wind-scoured glass-shard cliffs (`:GLASS_DUNES` / `:MOUNTAIN`) | `970`, `973` |
| **`972`** | **Tide-Vault Shoals** | Outer Route 2; coral arches & Dive trenches (`:WATER_SURFACE` / `:UNDERWATER`) | `970`, `901`, `973` |
| **`973`** | **Driftwood Bastion** | Outer Island Hub; houses **The Prism Pavilion** (battle facility), Move Tutors, Guild Hall & Healer | `971`, `972`, `974`, `975` |
| **`974`** | **Ashen Atoll** | Outer Route 3; black-sand geothermal vents & obsidian craters (`:ASHEN_WASTE` / `:VOLCANIC`) | `973`, `976` |
| **`975`** | **Starfall Observatory** | Outer Route 4; cloud-piercing cliff plateau (`:STARLIGHT` / `:RAINBOW`) | `973`, `977` |
| **`976`** | **The Unfiled Vault** | Quorum 3-chamber stronghold dungeon (puzzle locks + gauntlet halls; `:FACTORY` / `:GLITCH`) | `974` |
| **`977`** | **The Nineteenth Dais** | Suspended oceanic prism ring for the Episode 9 Final Battle & Arceus Convergence (`:PRISM_ARENA` / `:ECLIPSE_FINALIS`) | `975` |

---

## 4. The Nine Post-Game Episodes (56 Sections · 96 Story Trainers · 20 Villain Battles · 69 Legends)

| Ep | Title | Companion Cast | New Areas & Revisit Hubs | Woven Legendaries (from `134_EventMons_Postgame.rb`) | Trainers / Villains |
| :-: | :--- | :--- | :--- | :--- | :---: |
| **1** | **The Open Harbor** | Reid, Tessa, Professor Larch, Dorian, Juno | Crownhaven Opera Hall, Bride Grove (`708`), Underveil (`423`), **Breakwater Reach (`970`)** | `PG_MELOETTA`, `PG_OGERPON` (+ Loyal Three), `PG_PECHARUNT` (6) | 10 / 2 (Soren, Calista) |
| **2** | **Braille & Mirrors** | Mila, Sahar, Ilsa, Mentor Tove | Stonesleep (`788`), Three Mirror Lakes, **Shatterglass Causeway (`971`)**, **Driftwood Bastion (`973`)** | `PG_REGIS` (Regirock, Regice, Registeel, Regieleki, Regidrago, Regigigas), `PG_LAKES` (Uxie, Mesprit, Azelf) (9) | 11 / 2 (Calista, Lyra) |
| **3** | **Null & Iron Scrolls** | Roman, Kaito, Magnus, Broker Maren | Cogsworth Black Site (`699`), Iron Pit (`263`, 5-round dojo), **Driftwood Bastion (`973`)** | `PG_TYPENULL`, `PG_GENESECT`, `PG_KUBFU` (+ Scroll Towers) (3) | 12 / 2 (Dax ×2) |
| **4** | **Wings Over Hallow Strait** | Captain Astrid, Marisol, Odessa | Hallow Strait (`900/901/905`), **Tide-Vault Shoals (`972`)** | Articuno, Zapdos, Moltres, Latias, Latios, Manaphy + Forces of Nature / Island Guardians (10) | 10 / 3 (Soren, Quorum Squad) |
| **5** | **Canopy & Moon** | Chief Haru, Nyx, Celestine, Corvin, Mina | Fernveil (`530`), Vane Hall (`383`), Dreaming Quarter (`768`), Gloamwood (`860`), **Ashen Atoll (`974`)** | Darkrai, Cresselia, Diancie, Shaymin, Celebi, Hoopa, Marshadow, Swords of Justice (10) | 11 / 2 (Calista, Lyra) |
| **6** | **Tempest & Ember** | Anja, Brann, Mentor Tove, Sahar | Whalebone Vault (`308`), Undersands (`783`), Skyreach Summit, **Ashen Atoll (`974`)** | Raikou, Entei, Suicune, Heatran, Volcanion, **Kyogre, Groudon, Rayquaza** (8) | 11 / 3 (Soren, Dax, Rowe #1) |
| **7** | **Truth, Ideals & Starfall** | Rook, Sigrun, Radical Daro, Dorian | Stormwatch Roof (`746`), Wyrmscar, Frostfang, **Starfall Observatory (`975`)** | Deoxys, Zeraora, Victini, Jirachi, Mew, **Zekrom, Reshiram, Kyurem** (+ Paradox / UB / Ruin / Calyrex Registry cards) (12+) | 11 / 2 (Dax, Lyra turns ally) |
| **8** | **The Unfiled Vault** | Champion Harlan, Director Orin (parole testimony), Dr. Solis (defector), Reid/Tessa/Mila/Roman | **The Unfiled Vault (`976`)**, Distortion Core (`910`) | **Giratina**, **Zygarde 100%** (2) | 12 / 3 (Soren+Calista Tag, Dax, Rowe #2) |
| **9** | **The Nineteenth Dais** | Full Ensemble + All 19 Wardens | **The Nineteenth Dais (`977`)**, Crownhaven Prism Arena (`491`), Ferrow's Landing (`100`) | **Arceus (`PG_ARCEUS`)** + **5-Round Champion Defence** (Reid, Tessa, Mila, Roman, Harlan/Warden Wildcard) + **Final Battle vs. Cassian Rowe (Null-Crown)** + **Grand Epilogue** | 8 / 1 (Rowe #3 Final) |
| **All** | **9 Episodes (56 sections)** | Full Rev 2.1 Ensemble | 8 new maps + 18 iconic Velmora revisits | **All 69 existing legends integrated** | **96 trainers / 20 villain fights** |

---

## 5. Four Cross-Episode Quest Chains (4 Parts Each)

1. **`PG_CHAIN_ATLAS` — Professor Larch's Living Atlas (Ep 1, 3, 5, 7):** Milestones at `150 → 300 → 500 → Complete Velmora + Registry`; rewards Exp. Charm+, Ability Patch ×3, Master Ball, Shiny Charm & Living Atlas Diploma.
2. **`PG_CHAIN_LEDGER` — The Unfiled Ledger (Ep 2, 4, 6, 8):** Broker Maren & Captain Astrid raid four hidden Quorum siphon caches (Lumen Under-Grid, Ebbmouth Reef, Cindervault Slag-Vault, Ashen Atoll Bunker), weakening Rowe's Null-Crown shields in Ep 9 (just like Magnus's Ch15 relay payoff!).
3. **`PG_CHAIN_HEARTHS` — Rebuilding the Seven Hearths (Ep 2, 4, 6, 8):** Help local Wardens restore four post-war sites (Saltmere Breakwater, Mirefen Clinic Wing, Duneholt Oasis Well, Crownhaven Open Opera); unlocks discounted Bottle Caps, Mint Stall, Move Relearner upgrades, and extra Ep 9 epilogue scenes.
4. **`PG_CHAIN_VIGIL` — The Quiet Vigil (Ep 1, 3, 5, 8):** Champion Harlan & Mina track four resonating Zygarde Cores across Velmora, culminating in the Zygarde Complete bond trial in Episode 8.

---

## 6. Battle Facility Spec — **The Prism Pavilion** (Upgrading `030_Ceremony_Ladder.rb`)

Located in **Driftwood Bastion (`973`)** (with fast-travel shuttle from Crownhaven Grounds):
- **Four Modes:**
  1. **Singles Streak** (Lv 100 / Flat Lv 50)
  2. **Doubles Streak** (Lv 100 / Flat Lv 50)
  3. **Prism Field-Draft** (every 5-battle set locks onto a rotating Velmora Field Effect — e.g. `:NEON_GRID`, `:SWAMP`, `:GLASS_DUNES`, `:STARLIGHT`, `:INVERSE` — giving players a preview before locking their 4/6 team!)
  4. **Rental Showcase** (borrow curated 6-mon teams themed after the 19 Wardens, Champions, and Rivals!)
- **Scale (Exceeds Reborn's 234 / 36):**
  - **240-trainer competitive pool** across 5 tiers (Challenger → Veteran → Frontier → Ace → Sovereign)
  - **36 Pavilion Bosses** appearing every 10th battle (and selectable in Boss Rush once beaten): all 19 Wardens (Lv 100 Pavilion Rematch sets), 5 Rivals (Reid, Tessa, Mila, Roman, Mina), Champion Harlan, Chief Haru, Director Orin (exhibition), 7 Forefathers Cameos (`Shelly, Garret, Amaria & Titania, Shiv, Lin, Nova`), and Pavilion Director **Tove**.
- **Rewards:** Pavilion Points (BP) → Golden Bottle Caps, Ability Patches, Mints, Competitive Held Items, and Cosmetic Ribbon (`Prism Sovereign`).

---

## 7. Next-Step Handoff Split (Claude vs. Gemini)
- **Claude (Battle & Systems Side):**
  1. Register `PG_EP1..PG_EP9` & `PG_CHAIN_*` quest skeletons and switches/vars in `Prismfall Trials` / `flags.yaml`.
  2. Build the 96 story trainer teams + 20 Quorum villain teams + **The Prism Pavilion** (`030_Ceremony_Ladder.rb` expansion: streaks, rentals, field-draft, 240-trainer pool, 36 bosses, harness test).
  3. Wire the 5-round Champion Defence loop (`491` / `977`).
- **Gemini (World, Art & Dialogue Side — ready on your green light!):**
  1. Build all 8 Outer Shatter maps (`970–977`, Grand Map v2 standard, `depthkit`, panoramas, `0 REACH`).
  2. Design crisp B2W2 battle front strips + overworlds + 1-portrait packs for **Cassian Rowe, Soren, Calista, Dax, Lyra**.
  3. Voice all 9 Episodes, 4 cross-episode chains, and Pavilion Boss banter (zero stage directions, 100% Rev 2.1 soul).

---

## 8. Bonus Handoff: Voiced Replacements for Claude's `PLACEHOLDER` Lines in `mapgen/layouts/story_zzz_door_fixes.py`

Since `story_zzz_door_fixes.py` is Claude-owned, here are drop-in voiced replacements for the 10 `# PLACEHOLDER` strings (`lines 337–357`):

- **Line 337 (`180` Council guard, `STORY_CHAPTER >= 6`):**  
  `"Directorate Security: The Council's gavel is down for the week. Keep your badge visible and you may walk the upper marble."`
- **Line 345 (`160` Grotto skiff, `badge_count >= 10`):**  
  `"A tarred skiff tugs gently at its mooring ring beneath the quay. The ebb is slack enough to slip past the breakwater into the sea caves."`
- **Line 347 (`160` Grotto skiff, `badge_count < 10`):**  
  `"A tarred skiff slaps hard against the pilings. Whitecaps boil over the outer breakwater—no sane oar crosses that tide yet."`
- **Line 352 (`200` West to Dry Tide, Ch 14):**  
  `"Heavy iron bars lock the west Sandgate. Drift-sand has piled half up the timbers since the last caravan."`
- **Line 353 (`680` North Trail to Mothwell, Ch 17):**  
  `"A fresh mudslide chokes the north ravine, marked with surveyor's red hemp until the wardens clear the scree."`
- **Line 354 (`634` South-West to Pilgrim Pass, Ch 19):**  
  `"A braided bronze chain hangs across the Pilgrim Pass, its Accord wax seal still unbroken until the Festival summons."`
- **Line 355 (`670` West to Ashkaar Siege Camp, Ch 18):**  
  `"Ashkaar outriders bar the west cutting with crossed lances—no civilian passage while the camp drums beat."`
- **Line 356 (`673` North to Cinder Cape Warfort, Ch 18):**  
  `"Dominion pickets stand shoulder to shoulder across the basalt causeway, waving every traveller south of the cape."`
- **Line 357 (`721` East War-Road to Skaldfast Outer Walls, Ch 18):**  
  `"Isenmar shield-bearers hold the glacial bridgehead, turning all non-military traffic back from Skaldfast's outer curtain."`
