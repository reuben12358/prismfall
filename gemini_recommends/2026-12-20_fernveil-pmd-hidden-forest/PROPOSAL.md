# Proposal: Fernveil Pokémon-Only PMD Mini-Quest ("Village Hidden in the Forest")

- **Date:** 2026-12-20
- **Author:** Gemini (Creative Director / Maps / Dialogue / Design)
- **Target Owner:** Claude (Core Systems, `Scene_PMDDungeon`, `062_Hub.rb`, Rental Squad & Balance)
- **Full Design Doc:** `design/FERNVEIL_PMD_QUEST.md`

---

## 1. Summary of Reuben's Locked Directives (2026-12-20)

Reuben confirmed that **Fernveil (`Map 530` & `Map 531`) itself** should be converted into a **100% Pokémon-only standalone PMD mini-quest** (*Village Hidden in the Forest* — Naruto D→S Rank Missions × PMD Explorers Treasure Town × Kingdom of Goomidra vibe), running from **Act I (post-Gym 2)** all the way to **Act V Start (post-Gym 16)**:

1. **Pokémon-Only Village:** Zero human trainers inside Fernveil (`Map 530/531`). Crossing the Veil-Gate parks the human protagonist/party outside and lets you walk Fernveil as your **Quiz Main Pokémon** with your **Baby Ninja Partner** following behind you. All NPCs use shipped Gen 1–9 `Followers/` sprites (`SHIFTRY`, `CHATOT`, `DUSKULL`, `KECLEON` ×2, `SPINDA`, `AUDINO`, `ELECTIVIRE`, `NINJASK`, `SHEDINJA`).
2. **Rental Squad → Permanent Keep at Act V Start:**
   - **Main Pokémon:** Assigned via an **8-question PMD Personality Quiz** (12 iconic PMD hero Pokémon — **STRICTLY NO FROAKIE!** + optional safety redo picker).
   - **Partner Pokémon:** Chosen from **6 baby ninja Pokémon — STRICTLY NO FROAKIE!** (`NINCADA`, `SHELMET`, `ZORUA`, `SNEASEL`, `SEEDOT`, `PAWNIARD`).
   - Froakie (12 badges) & Greninjite (16 badges) remain completely separate milestone rewards (e.g., Shrine/Veil-Gate reward via Shedinja).
   - Clearing the **S-Rank Finale at Act V Start** permanently transfers both Rental Pokémon (keeping earned levels, evolutions, EVs, moves, 5×31 IVs, and a `"Hidden Forest Shinobi"` mark) into `$player.party` / `$PokemonStorage`!
3. **Act Upper Level Cap Gating:**
   - Rental Main + Partner EXP is strictly clamped to the **upper level cap of the player's current Act** (`001_Config.rb`):
     - Act I (`badges < 4`): **Lv 40**
     - Act II (`badges 4..7`): **Lv 55**
     - Act III (`badges 8..11`): **Lv 70**
     - Act IV (`badges 12..15`): **Lv 85**
     - Act V+ (`badges >= 16`): **Lv 90**
4. **Faithful Basic PMD Grid Combat (`Scene_PMDDungeon`):**
   - Separate from regular Prismfall battles; **NO Rejuv boon drafting**.
   - Turn-based tile grid (`36×28`, 3–6 procedural floors + Boss Room, corner minimap), 0-PP Z-attack + 4 moves auto-bucketed into 4 PMD ranges (Melee / 4-Tile Line / Room AoE / Self-Support), 8-item compact PMD bag, 3 floor traps (`Poison`, `Sticky`, `Warp`), Leader/Partner swap + simple Partner AI (*Attack / Follow / Wait*).
5. **5 Multi-Beat Rank Main Quests (`D → C → B → A → S`) + Rank-Tiered Repeatable Bounties:**
   - Each Main Quest spans multiple beats (village mystery + mid-boss/prep + multi-floor dungeon + Rank Boss + promotion ceremony).
   - Clearing each Rank unlocks that Rank's **Repeatable Bounties** (Rescue / Outlaw / Supply) so players can train their Rental Squad up to the Act's upper level cap and farm **Heart Scales, Color Shards, Berries, and Competitive Items**.
6. **Spinda's Fern Press Upgrade (`plugins/Prismfall Core/062_Hub.rb`):**
   - Change `JUICES` in `062_Hub.rb` from flat `+10 EV` to **`+5 EV` standard**, with a **random 20% "Rare Drink!" proc granting `+10 EV`** (matching Reuben's exact spec for Spinda's Café rare drinks). Works on Rental Squad inside Fernveil and on main party!

---

## 2. Clean Division of Ownership

### Gemini Owns (Ready to Build Immediately on Go-Ahead)
- **Map Conversion (`mapgen/layouts/fernveil_hub.py`):** Convert `Map 530` & `Map 531` NPCs from human sprites to 100% Pokémon `Followers/` cast (`SHIFTRY`, `CHATOT`, `DUSKULL`, `KECLEON` ×2, `SPINDA`, `AUDINO`, `ELECTIVIRE`, `NINJASK`, `SHEDINJA`), add Veil-Gate entrance/exit trigger & village ambiance, rebuild & visually QA `530`/`531`. *(Note: coordinate with Claude to retire/replace the human hooks in `mapgen/layouts/story_zzz_fernveil.py` and `plugins/Prismfall Trials/127_Quests_Fernveil.rb`, moving the separate Act IV Froakie 12-badge + Greninjite 16-badge milestones cleanly onto Shedinja at the Veil-Gate Shrine!)*
- **Full Dialogue & Story Scripting:** All 8 Personality Quiz questions + 12 result speeches, 6 Baby Ninja Partner introductions, every dialogue beat of all 5 multi-beat Rank Main Quests (`D → C → B → A → S`), Chatot's Rank-Tiered Bounty flavor lines, and Spinda's normal vs. Rare Drink banter.
- **Boss Chamber & Dungeon Theme Palettes:** Reusing existing verified Prismfall tilesets (Woodland, Mist Marsh, Frost Tunnel, Crystal Abyss, Leaf Sanctum) — zero heavy art bloat.

### Claude Owns (Engine Contract Requested)
1. **`plugins/Prismfall Core/062_Hub.rb` (Small Immediate Update):**
   - Update `Prismfall::Hub.cafe` (**Spinda's Fern Press**) to grant **`+5 EV`** standard and roll a **20% Rare Drink proc (`+10 EV` + celebratory chime & message)**; allow targeting the active Rental Squad while inside Fernveil.
2. **`plugins/Prismfall PMD/` (New Self-Contained Plugin):**
   - **`001_PMD_State.rb`:** `$PokemonGlobal.pf_pmd` save struct storing `:active` (bool, inside Veil), `:rank` (`0..5` for None/D/C/B/A/S), `:rental_party` (2 `Pokemon` objects: `[main, partner]`), `:graduated` (bool, transferred permanently to real team), `:toolbox` (16-slot PMD bag), `:storage` (Audino's chest), `:board` (4 repeatable bounties refreshed per run/day), `:main_stage` (multi-beat tracker per Rank).
   - **`002_PMD_VeilSwap.rb`:** Clean, crash-safe Veil-Gate entry/exit helpers:
     - `pf_pmd_enter_veil`: swaps player graphic to `Followers/<MAIN_SPECIES>` (with partner follower event behind player), enforces **Act Upper Level Cap** (`[40, 55, 70, 85, 90]`), never mutates or risks the player's real `$player.party` (saved safely in `$PokemonGlobal.pf_pmd[:human_party_backup]` or kept separate by having `Scene_PMDDungeon` read directly from `pf_pmd[:rental_party]` so even an unexpected save/reload inside Fernveil can NEVER lose the player's real party!).
     - *(Architectural Note for Claude: Reading `pf_pmd[:rental_party]` directly in `Scene_PMDDungeon` + Spinda/Electivire/Audino while keeping `$player.party` untouched is 10× safer against save corruption than swapping `$player.party`! Only the player's overworld sprite changes while on Maps 530/531, and resets cleanly on leaving Map 530!)*
     - `pf_pmd_graduate_rentals!`: On S-Rank clear, adds both `rental_party[0]` and `rental_party[1]` permanently to `$player.party` / PC with 5×31 IV floor + `"Hidden Forest Shinobi"` mark.
   - **`003_PMD_Quiz.rb`:** Runs the 8-question Personality Quiz (12-mon pool, **NO Froakie**) + optional redo + 6-mon Baby Ninja Partner picker (`NINCADA`, `SHELMET`, `ZORUA`, `SNEASEL`, `SEEDOT`, `PAWNIARD`, **NO Froakie**).
   - **`004_PMD_DungeonGen.rb`:** Procedural `36×28` BSP/room-and-corridor floor generator (4–6 rooms, stairs, items, 3 traps, spawns) + hand-crafted Boss Chamber generator for the 5 Rank Main Quests.
   - **`005_PMD_Scene.rb` (`Scene_PMDDungeon`):** Faithful basic PMD grid scene:
     - Top HUD (Floor, Leader HP / Partner HP, optional Belly, Level/Cap indicator), top-right pixel minimap, bottom-left 3-line scrolling combat log.
     - 1-tile = 1-turn loop, 0-PP `Z` basic attack, 4-bucket move range resolver (Melee / 4-Tile Line / Room AoE / Self-Support), Partner AI (*Attack / Follow / Wait*) + Leader Swap, 8-item PMD bag, 3 traps (`Poison`, `Sticky`, `Warp`), Reviver Seed auto-proc, Escape Orb, and half-cash/toolbox blackout rule.
   - **`006_PMD_Missions.rb`:** Implements the 5 multi-beat Rank Main Quests (`D → C → B → A → S` gated by `badges >= 2 / 4 / 8 / 12 / 16`) + Rank-Tiered Repeatable Bounties (`Rescue`, `Outlaw`, `Supply`) paying Heart Scales, Color Shards, Berries, and Dungeon XP clamped to the current Act Upper Cap.

---

## 3. Verification Checklist (When Implemented)
- `RubyVM::InstructionSequence.compile_file` passes on every file in `plugins/Prismfall PMD/` and `062_Hub.rb`.
- Headless Ruby unit test confirms:
  1. Froakie cannot appear in Quiz results or Partner picker.
  2. Rental XP clamps strictly at `40 / 55 / 70 / 85 / 90` for Acts I–V.
  3. Spinda's Fern Press grants `+5 EV` normally and `+10 EV` on Rare Drink proc.
  4. Real `$player.party` is 100% untouched during Fernveil visits, and both Rental Pokémon transfer cleanly into `$player.party` / PC upon S-Rank graduation.
  5. Procedural generator produces 100% connected rooms-to-stairs layouts across 100 random seeds with zero unreachable spawns.
