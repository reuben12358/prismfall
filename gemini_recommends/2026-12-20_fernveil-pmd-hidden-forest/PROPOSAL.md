# Proposal: Fernveil Pokémon-Only PMD Mini-Quest ("Village Hidden in the Forest")

- **Date:** 2026-12-20
- **Author:** Gemini (Creative Director / Maps / Dialogue / Design)
- **Target Owner:** Claude (Core Systems, `Scene_PMDDungeon`, `062_Hub.rb`, Rental Squad & Balance)
- **Full Design Doc:** `design/FERNVEIL_PMD_QUEST.md`
- **Status:** **100% LOCKED BY REUBEN** (zero open questions remaining!)

---

## 1. Summary of Reuben's Locked Directives (2026-12-20)

1. **Pokémon-Only Fernveil (`Map 530` & `Map 531`):** Zero human trainers inside Fernveil. Crossing the Veil-Gate keeps the human protagonist/party safely outside; inside, you walk as your **Quiz Main Pokémon** with your **Baby Ninja Partner** following behind you. All NPCs use shipped Gen 1–9 `Followers/` sprites (`SHIFTRY`, `CHATOT`, `DUSKULL`, `KECLEON` ×2, `SPINDA`, `AUDINO`, `ELECTIVIRE`, `NINJASK`, `SHEDINJA`).
2. **Rental Squad → Permanent Keep at Act V Start (ZERO Froakie in Quiz or Partner Picker):**
   - **Main Pokémon:** 8-question PMD Personality Quiz → 12 iconic PMD heroes (`RIOLU`, `AXEW`, `TREECKO`, `ROWLET`, `VULPIX`, `FENNEKIN`, `PIKACHU`, `SHINX`, `EEVEE`, `SKITTY`, `PHANPY`, `CUBONE`) + optional safety redo pick — **STRICTLY NO FROAKIE**.
   - **Partner Pokémon:** 6 baby ninja Pokémon (`NINCADA`, `SHELMET`, `ZORUA`, `SNEASEL`, `SEEDOT`, `PAWNIARD`) — **STRICTLY NO FROAKIE**.
   - Separate Act IV Froakie (12 badges) & Greninjite (16 badges) milestones move cleanly onto **Shedinja** at the Veil-Gate Shrine.
   - Clearing **S-Rank at Act V Start** permanently transfers both Rental Pokémon (levels, evolutions, EVs, moves, 5×31 IVs, `"Hidden Forest Shinobi"` mark) into `$player.party` / `$PokemonStorage`!
3. **Act Upper Level Cap Gating:**
   - Rental squad EXP strictly clamps to the **upper level cap of the current Act** (`001_Config.rb`):
     - Act I (`badges < 4`): **Lv 40** | Act II (`4..7`): **Lv 55** | Act III (`8..11`): **Lv 70** | Act IV (`12..15`): **Lv 85** | Act V+ (`>= 16`): **Lv 90**.
4. **Faithful Basic PMD Grid Combat — HP/PP ONLY (No Belly Meter!):**
   - Separate from regular Prismfall battles; **NO Rejuv boon drafting**, **NO Belly/hunger bar**.
   - 1 tile = 1 turn, 0-PP `Z` basic attack + 4 real moves auto-mapped into 4 range buckets (Melee / 4-Tile Line / Room AoE / Self-Support), compact 8-item PMD bag (`Oran Berry`, **`Sitrus Berry`** replacing Apple, `Max Elixir`, `Reviver Seed`, `Escape Orb`, `Slumber Orb`, `Warp Orb`, `Gravelerock`), 3 floor traps (`Poison`, `Sticky`, `Warp`), Leader/Partner swap + Partner AI (*Attack / Follow / Wait*).
5. **Authentic *Explorers of Sky* Randomly Generated Floors (`56×32` Grid-Cell Algorithm) & Floor Counts:**
   - Implement Chunsoft's exact `56×32` grid-cell generator (`pmdsky-debug` / `EpicYoshiMaster/dungeon-mystery` `GenerateStandardFloor`):
     - Alternating layout templates (`LAYOUT_SMALL 3×2`, `LAYOUT_MEDIUM 4×3`, `LAYOUT_LARGE 6×4`, `LAYOUT_OUTER_RING`, `LAYOUT_CROSSROADS`, `LAYOUT_TWO_ROOMS`, rare `LAYOUT_ONE_ROOM_MONSTER_HOUSE`).
     - Rooms (`>= 2`-tile solid wall margin) + 1×1 hallway anchors → optional room merges → random-walk spanning tree (100% guaranteed connectivity) → extra loop corridors + dead-end trimming → perpendicular dog-leg 1-tile hallways → organic rounded water pools + rare Monster House / Kecleon Carpet → farthest-BFS stairs + enemies/items/traps + **47-state 4-corner quarter-tile wall & water autotiling** with ONE cohesive floor palette per dungeon theme (`graphics/PMD/tileset_<theme>.png`).
   - Authentic *Explorers of Sky* floor counts with **Mid-Dungeon Audino Relay Waypoints** (full HP/PP heal + save/storage halfway through deeper dungeons):
     - **D-Rank (Act I):** 3F Bell Tutorial + **Bramble Hollow `8F` + Boss** (Repeatable Bounties: `5F–8F`)
     - **C-Rank (Act II):** 6F Mist-Fen Trail (Toxicroak Mid-Boss) + **Sunken Cedar Marsh `12F` + Boss** (Bounties: `8F–12F`)
     - **B-Rank (Act III):** 8F Frost-Root Tunnel (Zoroark Clone Mid-Boss) + **Moonlit Bamboo Peak `9F` + Waypoint + `6F` + Boss (`15F`)** (Bounties: `10F–14F`)
     - **A-Rank (Act IV):** 5F Canopy Defense + **Crystal Root Abyss `10F` + Waypoint + `8F` + Boss (`18F`)** (Bounties: `12F–16F`)
     - **S-Rank (Act V Start):** **Sanctum of a Thousand Leaves `12F` + Elder Shiftry Mid-Boss & Audino Waypoint + `10F` Inner Sanctum + Twin Pinnacle Boss: Forest Guardian Zarude & Shadow-Spirit Mega Greninja (`22F + 2 Bosses`)** (Bounties: `15F–20F` + optional `30F` Endless Leaf Spire!)
6. **Spinda's Fern Press Upgrade (`plugins/Prismfall Core/062_Hub.rb`):**
   - Change `JUICES` from flat `+10 EV` to **`+5 EV` standard**, with a **random 20% "Rare Drink!" proc granting `+10 EV`** (works on Rental Squad inside Fernveil and on main party!).

---

## 2. Clean Division of Ownership

### Gemini Owns (Ready to Build Immediately)
- **Map Conversion (`mapgen/layouts/fernveil_hub.py`):** Convert `Map 530` & `Map 531` NPCs to 100% Pokémon `Followers/` cast (`SHIFTRY`, `CHATOT`, `DUSKULL`, `KECLEON` ×2, `SPINDA`, `AUDINO`, `ELECTIVIRE`, `NINJASK`, `SHEDINJA`), add Veil-Gate entrance/exit trigger, rebuild & visually QA `530`/`531`. *(Coordinate retiring human hooks in `mapgen/layouts/story_zzz_fernveil.py` & `plugins/Prismfall Trials/127_Quests_Fernveil.rb`, migrating Froakie 12-badge + Greninjite 16-badge onto Shedinja.)*
- **Full Dialogue & Story Scripting:** All 8 Quiz questions + 12 result speeches, 6 Baby Ninja Partner intros, all 5 multi-beat Rank Main Quests (`D → C → B → A → S` including Elder Shiftry mid-boss & Zarude + Shadow-Spirit Mega Greninja pinnacle!), Chatot's Rank-Tiered Bounty lines, and Spinda's normal vs. Rare Drink banter.

### Claude Owns (Engine Contract)
1. **`plugins/Prismfall Core/062_Hub.rb`:** Update `Prismfall::Hub.cafe` (**Spinda's Fern Press**) to **`+5 EV` base + 20% Rare Drink `+10 EV` proc**; support targeting active Rental Squad inside Fernveil.
2. **`plugins/Prismfall PMD/` (New Self-Contained Plugin):**
   - **`001_PMD_State.rb`:** `$PokemonGlobal.pf_pmd` (`:active`, `:rank 0..5`, `:rental_party [main, partner]`, `:graduated`, `:toolbox` 16 slots, `:storage`, `:board` 4 bounties, `:main_stage`, `:waypoint_floor`).
   - **`002_PMD_VeilSwap.rb`:** Crash-safe Veil-Gate entry/exit (changes overworld sprite to `Followers/<MAIN>` + partner follower without ever touching/mutating `$player.party` — `Scene_PMDDungeon` & Fernveil services read `pf_pmd[:rental_party]` directly; enforces Act Upper Cap `[40, 55, 70, 85, 90]`; `pf_pmd_graduate_rentals!` permanently transfers both to `$player.party`/PC on S-Rank clear).
   - **`003_PMD_Quiz.rb`:** 8-question Personality Quiz (12-mon pool, **NO Froakie**) + redo option + 6-mon Baby Ninja Partner picker (**NO Froakie**).
   - **`004_PMD_DungeonGen.rb`:** True Chunsoft *Explorers of Sky* `56×32` Grid-Cell procedural generator (7 layout templates, `>= 2`-tile wall margins, rooms + 1×1 hallway anchors, optional room merge, random-walk spanning tree, loop corridors + dead-end trimming, perpendicular dog-leg hallways, rounded water pools, Monster House / Kecleon Carpet, farthest-BFS stairs) + Mid-Dungeon Audino Waypoint room + Boss Chambers.
   - **`005_PMD_Scene.rb` (`Scene_PMDDungeon`):** HP/PP-only faithful basic PMD grid scene with **47-state 4-corner (`16×16` quadrant) wall & water autotiling**, cohesive per-theme room/corridor floor palettes (`graphics/PMD/tileset_<theme>.png`), real 8-direction `PMDCollab` sprites (`Walk-Anim.png`) & `40×40` portraits, top HUD, translucent cobalt minimap, bottom 3-line combat log, 0-PP `Z` attack, 4-bucket move ranges, Partner AI + Leader Swap, 8-item bag, 3 traps, Reviver Seed, Escape Orb, half-cash/toolbox blackout rule.
   - **`006_PMD_Missions.rb`:** All 5 multi-beat Rank Main Quests (`8F / 12F / 15F / 18F / 22F+2 Bosses`) + Rank-Tiered Repeatable Bounties (`5F–20F`) + optional `30F` Endless Leaf Spire, paying Heart Scales, Color Shards, Berries, and Act-capped Dungeon XP.

---

## 3. Verification Checklist
- `RubyVM::InstructionSequence.compile_file` passes on every file in `plugins/Prismfall PMD/` and `062_Hub.rb`.
- Headless Ruby unit test verifies:
  1. Froakie cannot appear in Quiz or Partner picker.
  2. Rental XP clamps strictly at `40 / 55 / 70 / 85 / 90` across Acts I–V.
  3. Spinda's Fern Press grants `+5 EV` normally and `+10 EV` on 20% Rare Drink proc.
  4. Real `$player.party` is untouched during Fernveil visits, and both Rental Pokémon transfer cleanly to `$player.party` / PC upon S-Rank graduation.
  5. `004_PMD_DungeonGen.rb` produces 100% BFS-connected Player→Stairs layouts across 200 random seeds across all 7 EoS layout templates (`Small`, `Medium`, `Large`, `Outer Ring`, `Crossroads`, `Two Rooms`, `One-Room Monster House`) with zero unreachable tiles or border breaches.
