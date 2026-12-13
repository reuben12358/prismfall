# Proposal & Handoff — v16 Act I Playtest Overhaul (Ch. 0–5), Pause Menu Redesign, Pinned Main Quest HUD & Speed-Up Guard

**Date:** 2026-12-13  
**Requested by:** Reuben (live Act I playtest feedback from his friend on the web build)  
**Scope:** Act I (Chapters 0–5) ONLY first, per Reuben's explicit directive (*"Focus on completing act 1 first and then after do the rest of the game"*).

---

## 1. Root Causes Found & Fixed

### A. CRITICAL P0 BUG — Walking to Ebbmouth with 0 Pokémon
- **Root Cause:**
  1. `Map 100` (`Ferrow's Landing`) had **no pre-starter gate** blocking the north exit onto `Map 520` (`The Ferrymen's Mile`) or Kaito's Proving Ring (`Map 111`).
  2. `Map 521` (`Windfall Row`) had a **wide-open 8-tile corridor at `y=8, x=0..7`** directly above `Forest-road cordon 1..3` (`[2, 9..11]`), letting any player walk straight around the cordon into `Map 524` (`Gossamer Wood`) → `Map 120` (`Briarwick`) → `Map 566` → `Map 577` → `Map 570` (`Frostwick`) → `Map 578` → `Map 562` → `Map 561` → `Map 160` (`Ebbmouth`) AND `Map 140` (`Saltmere`) with **0 Pokémon** (58 maps reachable at `CH=0`!).
  3. `Map 140` (`Saltmere`) West Exit (`140 -> 560`) and `Map 120` (`Briarwick`) North Exit (`120 -> 566`) had no Chapter 4 (`STORY_CHAPTER >= 4`) gate.
- **Fixes (in `mapgen/layouts/act1_playtest_overhaul.py`, idempotent & build-sync safe):**
  - `Map 100`: Added `North Exit Lookout` (`[36, 2]`) + `Pre-Starter North Gate 1..5` (`[31..35, 1]`) + `Pre-Starter Ring Guard` (`[56, 38]`) active whenever `!$game_switches[103] || $player.party.length == 0`, redirecting players cleanly to Professor Larch at Tidewatch Station.
  - `Map 100`: Gated the 3 late-game Trial side-quest clones in the plaza (including the confusing **Larch clone** for *Ines's Travel Trunk*!) behind `STORY_CHAPTER >= 2`, and added unmistakable directional signposts (`Harbor Guide Sign`, `Headland Station Sign`).
  - `Map 520`: Added `Pre-Starter Safety Net 1..4` (`[15..18, 108]`) for older mid-playtest saves.
  - `Map 521`: Sealed `y=8, x=0..7` with solid forest canopy tiles + `Forest Cordon Guard 1..3` (`[1, 9..11]`).
  - `Map 140` & `Map 120`: Added `West Frost Cordon 1..5` (`[1, 31..35]`) and `Hoar Road North Gate 1..6` (`[51..56, 1]`) gated to `STORY_CHAPTER >= 4`.
  - **Mathematical BFS Proof:** Pre-starter (`S103=OFF, CH=0`) reachable maps dropped from **58 → 7** (strictly Ferrow's Landing `100` + safe town interiors `101, 102, 103, 104, 107, 108`; even Kaito's Proving Ring `111` is locked!). Ch 1 (`S103=ON, CH=1`) cannot sequence-break into `524`, `120`, `140`, `560`, `570`, or `160`.

### B. Engine UX Upgrades (`plugins/Prismfall Core/045..047*.rb` + Web `main.ts`)
1. **Auto-Disable Speed-Up During Advanced Animations (`045_SpeedUpGuard.rb` + Web Nostalgist `main.ts`):**
   - Uses `Module#prepend` (`EngineSpeedUpHook`) on `Prismfall::AdvancedAnimations::Engine` (chains cleanly with `025_SakugaCombatEngine.rb` `SakugaExtensions`, zero recursion!) + wraps `Prismfall::StoryCG`.
   - Emits `[PF_ANIM_LOCK:1]` / `[PF_ANIM_LOCK:0]` on stdout for the web Nostalgist wrapper, which automatically toggles RetroArch Fast-Forward OFF if active, shows a toast, and blocks `Space`/`L` fast-forward until the animation ends. Also clamps boosted desktop `Graphics.frame_rate` / `$speed_up` / `$GameSpeed`.
2. **Toggleable "Pin Main Quest" Overworld HUD (`046_QuestPinHUD.rb`):**
   - Sleek midnight-glass + gold top-left HUD (`CARD_MAX_W = 348`, zero ellipsis) displaying `Prismfall::MainQuest.current` (default ON via `$PokemonGlobal.pf_quest_pinned`), auto-hiding during battles, menus, dialogue, cutscenes, transfers, chapter cards, advanced animations, `LocationWindow` signposts (tracked live via `LocationWindow.prepend`), and the `"MAIN QUEST UPDATED"` banner.
   - Toggleable via **Pause Menu** (`Quest Pin: ON/OFF` or `Shift/Special`) and **Quest Log Main Tab** (`[Z] Pin to Screen`).
   - Updated Ch 0/1 Tidewatch Station objective text in `plugins/Prismfall Trials/015_MainQuest_Objectives.rb` (`mainquest/selftest.rb`: `2548/2548` PASS).
3. **Modern Redesigned Prismfall Pause Menu (`047_PrismfallPauseMenu.rb`):**
   - Midnight-glass full-screen overlay over the live map: Top Status Bar (Map Name, Money, Badges `X/18`, `CAP Lv.XX`, Difficulty pill), Left 6-Slot Live Party Strip (real `PokemonIconSprite`, Lv, color-coded Status pills, HP bars; clean *Journey Beginning* card when party is empty), Bottom Main Quest Card with live `PINNED: ON/OFF` toggle, and Right Command Drawer with custom 12×12 pixel icons supporting 100% of registered `MenuHandlers[:pause_menu]`.

### C. Act I Map Polish, 100% Interactive Doors & Unnamed Generic NPCs
- **Fixed all 3 horizontal lying-down `NPC 29` sprite bugs:** `Map 100` (`Rope-skipping Girl 1 & 2` → `trainer_LASS`), `Map 140` (`Caramel Seller` → `NPC 08`).
- **Stray Prop & Tile Glitches Fixed:**
  - `Map 100`: Removed broken 5-square floating bars, floating white stall roof, and cliff-embedded vertical barrel pillar.
  - `Map 520`, `521`, `528`: Removed jarring purple/pink salt-crust glitch tiles (`115` tiles) and feathered road borders across `100↔520↔527↔528↔140`.
  - `Map 527`: Fixed `40` broken shallow-water ocean seam tiles.
  - `Map 528`: Fixed `139` blue shallow-water rectangles poking through the beached wooden ship hull.
  - `Map 560`: Feathered frost-slate east transition meeting Saltmere (`140`).
  - `Map 570` & `Map 160`: Removed opaque white rock cutout on `570`'s giant frozen tree (`4` tiles) + restored missing canopy tiles `18694/18695`, and cleaned `128` stray brown mud doorway autotiles on snow across `570` & `160`.
- **100% Interactive Doors Law:** Added **`+117` reachable interactive locked-door events** (`touch` + soft latch SE + step-back on walkable recesses; `action` on solid doors; `0` `STANDON` / `0` `REACH` warnings!) across `100`, `120`, `140`, `146`, `147`, `160`, `527`, and `570`.
- **Natural Unnamed Generic NPCs:** Stripped clunky generic speaker-name prefixes from `140` ambient NPC dialogue lines across `16` Act I maps while preserving all named characters, portraits (`\pf[...]`), and notices.

---

## 2. Notes for Claude Review
- `plugins/Prismfall Core/045_SpeedUpGuard.rb`, `046_QuestPinHUD.rb`, `047_PrismfallPauseMenu.rb`, and the 2-line objective clarification in `plugins/Prismfall Trials/015_MainQuest_Objectives.rb` were added directly at Reuben's urgent playtest request so the web playtest build could ship immediately. All 3 new files are completely self-contained, use `prepend` / clean API compatibility, and leave all existing Core/Trials/Cutscenes logic untouched.
- `mapgen/layouts/act1_playtest_overhaul.py` is idempotent and tags all added events with `story: act1_overhaul` so it coexists cleanly with `tools/rerun_story_layers.sh`.
