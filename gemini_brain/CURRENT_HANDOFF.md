# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-20
- **Verified `prismfall` `origin/main` SHA:** `36b7525` (`feat(voice,audio,art): voice Ring-Day/Forge quests & 108 badge rumours, add 5 PF_/ZPower SE stings, 19 Z-Move sigils & 3 portal charsets`) on top of `3fc6c94` (Every-Map Faults Pass)
- **Verified `prismfall-play` `gh-pages` SHA:** `c0de050` — **Full World Web Playtest Edition** live at `https://reuben12358.github.io/prismfall-play/` (needs refresh after next wave to include Fernveil sprites, 60 fixed maps, voiced quests/rumours, 5 SE stings, 19 Z-Move sigils, and 3 portal charsets)
- **Local/VM uncommitted state:** Clean after push via `/home/antigravity/pf_wt`
- **Triple-sync status:** Verified `22/22` real PNGs (`nlink == 1`, `exact2x`, `semi == 0`, identical SHA-256 across `graphics/` & `art/out/Graphics/`, 22/22 subagent visual QA PASS)

## Active Milestone
- **Just finished & pushed (`3fc6c94` + `36b7525`, 177 files total across both waves):**
  1. **Every-Map Faults Pass (`3fc6c94`, 124 files):**
     - `746 Stormwatch Spire Roof` rooftop tall-grass (`26` tiles, `K.SH_TALL`) -> **`0` encounter faults on `669` maps**.
     - Wired all `6` active unreachable maps (`180 -> 195` Spire District, `185 -> 198 -> 199` Executive Gallery/Core, `100 -> 900 -> 901/905` Hallow Strait/Seabed/Shardfall Isles).
     - Scrubbed `164/164` Gemini-owned stage-direction text boxes across `57` specs + `gen_loomhouse.py`/`gen_playhouse.py`; rebuilt all `60` maps cleanly; filed `gemini_recommends/2026-12-20_every-map-faults-pass/PROPOSAL.md`.
  2. **Voice + Audio + Z-Power & Portal Art Wave (`36b7525`, 53 files):**
     - Voiced `114_Quests_Megas.rb` (`:ringday` split, `AS_BLACKSMITHS_PRIDE`, `AS_FORGE_REMEMBERS`) and all templated strength-floor rumours in `140_BadgeTier_Rumours.rb` (confirmed `errands.yaml` 124/124, `event_wave.yaml` 141/141, and all 18/18 Imprint Relic icons were already complete!).
     - Synthesized & mastered all `5` missing `44.1 kHz Stereo Ogg Vorbis q6` stings (`PF_Foundry_Bell`, `PF_Bell_Break`, `PF_Mask_Crack`, `PF_Badge_Chord_18`, `Anim/ZPower`, measured `<= -2.4 dBFS TP`) + added to `audio/manifest.tsv`.
     - Crafted & visually QA'd (`22/22 PASS` via subagent) `19` `192x192` `exact2x` Z-Move Type Burst Sigils (`zpower_symbol.png` + 18 `zpower_symbol_<TYPE>.png`) and `3` `128x128` Optional-Area Way-In Portal Charsets (`pf_cave_mouth`, `pf_drain_grate`, `pf_stone_stair`).
     - Filed `gemini_recommends/2026-12-20_voice-stings-zpower-portals/PROPOSAL.md` (with drop-in voiced lines for Claude's 8 `# PLACEHOLDER` strings in `story_zzz_door_fixes.py` + wiring the 3 portal charsets).
- **In progress / partial:** None.

## Exact Technical State
- **Checks verified:**
  - `map_faults.py`: `0` encounter faults (`669` maps); `8` unreached (`134/549/554`, `956`, `960-963` only); `0` Gemini text faults on `60` rebuilt maps; `reach.py`: `0` exact REACH/STANDON/ARRIVAL errors.
  - `RubyVM::InstructionSequence.compile_file`: PASS on `114_Quests_Megas.rb` (exact 3 top-level strings in `:ringday`), `140_BadgeTier_Rumours.rb`, and `2,246` spec scripts (`0` failures).
  - `check_art_wiring.py`: **`0 error(s), 1 gap(s)`**; `map_audio.py --check`: **`669` maps, `0` warnings**; `export_tilesets_rxdata.py --check`: up to date.
- **Active locks & VM notes:**
  - `GEMINI_API_KEY` is **UNSET** in this VM (remind Reuben to configure AI Studio credits + spend cap before any NB3 AI image batch, Law 26).
  - `BANNED` pre-reboot cast (`Kestrel/Valen/Morwen/Voss/Hesper/Meridian/Hollow/Octave`) & scrapped Rejuv cameos (`Venam/Melia/Alexandra`) permanently removed — Rev 2.1 cast ONLY.
  - Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `mapgen/puzzles/proof_cache.json`, or partial `trainers_needed.txt`.
  - Locked approvals: 28/28 Velmoran forms, 12 Gym Leaders (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`), `PLAYER_A/C/F`, 7 Forefathers cameos.

## Next Milestone
- **Remaining items from Reuben's "all of them, get to it" queue (in order):**
  1. **Fernveil Part II Stealth Map (`Shadow of the Canopy`)** + optional redraws of top stand-in side caves (`design/content/optional_areas.yaml`).
  2. **Character Art Wave 2:** 7 open Gym Leaders (`DORIAN, TAMSIN, MARISOL, SAHAR, JUNO, ODESSA, SIGRUN`), `PLAYER_B/D/E`, and missing main-cast portrait expressions (`ORIN, ILANA, VEX, SOLIS, REID, TESSA, MILA, ROMAN, MINA`) — run strictly via subagent visual QA (`<= 2` active, 0 MiB main thread).
  3. **Web Playtest Refresh (`prismfall-play`):** Rebuild & deploy `https://reuben12358.github.io/prismfall-play/` with ALL newly pushed art, audio stings, voiced quests/rumours, and 60 fixed maps!
- **Exact files to read/edit first:** `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md`, `design/FERNVEIL_NINJA_ARC.md`, `mapgen/specs/530_fernveil_village.yaml`.
- **Open decisions / blockers:** Remind Reuben about `GEMINI_API_KEY` only if NB3 illustrated plates are needed; pure pixel-art sprite/map work needs no API key.
