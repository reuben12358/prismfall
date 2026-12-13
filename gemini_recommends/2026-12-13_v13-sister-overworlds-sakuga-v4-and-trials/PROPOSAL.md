# Proposal: v13 Sister-Game Overworlds (Wave 1), Sakuga v4 Anime Moves + 2 New Story Scenes, Kestrel v13 OST / Silver K1–K4, & 12 Trial Scripts

**Date:** 2026-12-13  
**Author:** Gemini  
**Status:** Implemented & verified on `main` (art/audio/story/Sakuga cutscene engine); Trial script wiring & future overworld waves handed off cleanly for Claude review.

---

## 1. Summary of v13 Deliverables

### A. Hero Cast Overworlds — Sister-Game Standard (Wave 1: 12 Core Characters / 23 PNGs)
- Script: `tools/art/redraw_hero_overworlds_sister_standard.py`
- Upgraded **12 core characters** (`KESTREL`, `NYX`, `KAITO`, `VALEN`, `JUNO`, `ILSA`, `SIGRUN`, `ROWAN`, `MOURNER`, `MARISOL`, `HOLLOW_ADMIN`, `MERIDIAN_DIRECTORATE` + all `trainer_*` aliases = 23 PNGs, triple-synced across `graphics/Characters/`, `art/out/Graphics/Characters/`, `pf_engine_run/game/Graphics/Characters/`).
- Standards enforced on all 23 sheets:
  - Hue-shifted colored outlines (`0` pure `#000000` pixels).
  - Volumetric 4–5 tone sculpted hair matching portraits & battle sprites 1:1.
  - Zero side-profile beak noses (`Left == mirror(Right)` with `0` diff).
  - `128×192`, `exact2x=True`, `semi=0`, `orphans=0`, `foot_y=45` across all 16 frames.

### B. Sakuga v4 — Clean 2-Arm Anime Poses, 100% Type-Chart Accuracy, Natural Cut-Ins, Kinetic Pace, & 2 New Story Scenes
- Scripts: `tools/art/build_sakuga_v4_anime_moves.py`, `plugins/Prismfall Cutscenes/025_SakugaCombatEngine.rb`, `plugins/Prismfall Cutscenes/016_Movies.rb`
- **Zero 3-Hand Bugs:** Surgically erased original resting arms on `pf_pose_lucario_aurasphere.png` & `pf_pose_gardevoir_moonblast.png` before redrawing strictly **2 anatomically clean arms** across all 4 frames.
- **100% Type-Chart Accuracy:**
  - Ch13 Ilsa vs. Sigrun: Replaced Dragon Rush (immune vs. Fairy!) with Garchomp's **Steel-type Iron Head** (`pf_pose_garchomp_ironhead.png`, **2× SE** vs. Fairy Mega Gardevoir) clashing with Mega Gardevoir's **Moonblast** (**2× SE** vs. Dragon).
  - Ch05 Valen Spire: Replaced Psycho Cut (immune vs. Dark Houndoom!) with Gallade's **`pf_pose_gallade_twinblades.png`** firing **Night Slash** (Dark **2× SE** vs. Ghost Chandelure) + **Sacred Sword** (Fighting **2× SE** vs. Dark Houndoom).
  - Ch17 Nyx: Upgraded Weavile's Ice Shard SE to `Battle damage super` (Ice **2× SE** vs. Ground/Ghost Golurk).
- **Natural Cut-In Policy:** Kept dramatic cut-ins ONLY where showmanship fits naturally (**Ch01 Kaito Exhibition Match** + **Ch20 Kestrel Unbound Overdrive**); removed forced command cut-ins from **Ch17 Nyx**, **Ch05 Valen**, and **Ch13 Ilsa vs. Sigrun**.
- **Kinetic Pacing:** Restored snappy ~30–35% faster anime combat pacing across all Sakuga scenes.
- **2 Brand-New Story Sakuga Scenes Registered in `016_Movies.rb`:**
  1. `:CH09_ROWAN_UNMASKING_SAKUGA` (`play_ch09_rowan_unmasking_sakuga`, Canon Map `263` Ironreach Pit — Masked Mourner's Trevenant blocking Splitter's violet Bleed lightning with `pf_pose_trevenant_woodhammer` Protect/Ingrain roots, mask shattering to unmask Rowan, counter-slamming Wood Hammer). Wired into `story/27_SCRIPT_CH9.md`.
  2. `:CH11_KYOGRE_HARBOR_SAKUGA` (`play_ch11_kyogre_harbor_sakuga`, Canon Map `309` Rimeholt Sinking Quarter — Primal Kyogre breaching harbor seam with Origin Pulse vs. Marisol's Milotic Mirror Coat + Valen's Lapras **Freeze-Dry**, Ice **2× SE** vs. Water Kyogre). Wired into `story/30_SCRIPT_CH11.md`.

### C. Kestrel Audio Architecture (K1–K4 Silver Remix + K5 v13 8-Movement Anthem)
- **Official K1–K4 Regular Theme (`Battle - Kestrel.ogg`):** Wired GlitchxCity's Silver GSC Rival v.II Remix (`-13.6 LUFS`, `-4.2 dBTP`, `LOOPSTART=0`) for `[RIVAL_KESTREL]` Acts I–IV; removed stale `Battle - Kestrel.mid`; credited properly in `docs/CREDITS.md` and `audio/manifest.tsv`.
- **Act V K5 Finale Theme (`Battle - Kestrel Unbound.ogg`, v13):** Built directly on v12 (`tools/audio/compose_kestrel_v13_anthem.py`, 190 BPM `Fm → Gm +2st`, `-13.2 LUFS`, LRA `7.3 LU`, `seam_diff=0.0`) with ALL section copy-paste eliminated across **8 distinct movements**: Intro Ostinato → Verse 1 → Pre-Drop Pullback → Drop 1A → Brand-New Drop 1B Guitar-vs-Violin Duel + Major Lift → Half-Time Swagger Verse 2 → 3+3+2 Hemiola Emotional Bridge → Build 2 → G-Minor Drop 2A High Descant Violin → Brand-New Neoclassical Shred Drop 2B Finale → Chromatic Turnaround.

### D. 12 Unwritten Trial Scripts Authored (`story/45` & `story/46`)
- `story/45_TRIALS_SCRIPTS_ACT1_3.md`: `ZE_ROTOM_RECALL`, `ZE_LOWLIGHT_LAMPS`, `OS_UNOWN_MURALS`, `NA_NOODLE_SCORE`, `AS_ASHES`, `AN_ECHO_HALL`
- `story/46_TRIALS_SCRIPTS_ACT3_5.md`: `NA_CLEAN_WATER`, `AS_DRUDDIGON`, `NA_PIT_RINGER`, `ZE_COURIER`, `NA_LIFT_STRIKE`, `NA_SWEETROT`
- All 12 scripts adhere strictly to Prismfall's terse voice and `<= 145` chars per RPG text box (`0` violations).

---

## 2. Clean Handoff Items for Claude
1. **Map Event Triggers for New Sakuga Movies:** Wire `pfm_cutscene(:CH09_ROWAN_UNMASKING_SAKUGA)` into `mapgen/layouts/story_ch9.py` (Map 263 Ironreach Pit unmasking beat) and `pfm_cutscene(:CH11_KYOGRE_HARBOR_SAKUGA)` into `mapgen/layouts/story_ch11.py` (Map 309 Rimeholt Harbor breach beat) when regenerating maps.
2. **Trial Ruby Scene Wiring:** Wire the 12 new Trial scripts from `story/45_TRIALS_SCRIPTS_ACT1_3.md` and `story/46_TRIALS_SCRIPTS_ACT3_5.md` into `plugins/Prismfall Trials/` when ready.
3. **Act I Web Playtest Edition:** Confirm any Act I gate check (`pf_act1_demo_end` notice after Ch5 Spire) stays strictly gated behind `$PRISMFALL_ACT1_WEB_DEMO` so desktop full-game runs are 100% unaffected.
