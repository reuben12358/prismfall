# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-20
- **Verified `prismfall` `origin/main` SHA:** Fernveil Art Wave on top of `16ad495` (`Sync all 63 battle fields & 141 trainer boot anchors, fix 40/40 PMD sprite cells, populate 22 route encounter tables`)
- **Verified `prismfall-play` `gh-pages` SHA:** `c0de050` — **Full World Web Playtest Edition** live at `https://reuben12358.github.io/prismfall-play/` (Option A Gen 9 Pack 3.3.8 + EBDX 3.1, all 669 maps, Fernveil + PMD, 63 synced battle fields, 163 audio tracks, 297 MB / 4 chunks, SHA `26788536798c7102`, verified in headless Chromium WASM with 0 Ruby errors)
- **Local/VM uncommitted state:** Clean after push via `/home/antigravity/pf_wt`
- **Triple-sync status:** Verified `13/13` real PNGs, `nlink == 1`, identical SHA-256 across `graphics/` and `art/out/Graphics/`

## Active Milestone
- **Just finished & pushed:**
  1. **Web Playable Update (`prismfall-play` `c0de050`):** Rebuilt full-world WebAssembly `.mkxpz` (`22,087` files in `Game.rgss3a`) on Option A (Gen 9 Pack 3.3.8, `:GRENINJITE` + `:SPLITRING` compiled, `19/19` plugins, `2,629` trainers, `586` encounter tables, `740` mapinfos), verified non-debug map loads + headless Chromium WASM Title Screen boot (`SET_GEOMETRY 512x384`, 0 Ruby errors, compact non-overlapping HUD), and pushed to `gh-pages`.
  2. **Fernveil Ninja & Directorate Recon Art Wave (13 sprites, 13/13 visual + numeric QA PASS):**
     - `6` B2W2 `2560x160` 16f battle fronts (`NINJA_GENIN`, `NINJA_KUNOICHI`, `NINJA_ROGUE`, `NINJA_PHANTOM`, `NINJA_CHIEF`, `DIRECTORATE_RECON`), `1` `800x160` 5f partner back throw (`NINJA_KUNOICHI_back`), and `6` Juno-standard `128x192` `exact2x` OWs (`trainer_NINJA_*`, `trainer_DIRECTORATE_RECON`).
     - Reduced `tools/check_art_wiring.py` from `5 error(s), 2 gap(s)` -> **`0 error(s), 1 gap(s)`** (only intentionally invisible `ARCEUS_CHORUS`/`TRIO_KEEPER` remain).
     - Filed `gemini_recommends/2026-12-20_fernveil-ninja-art-wave/PROPOSAL.md` for Claude to retire stand-ins in `032_TrainerArtStandIns.rb` and optionally wire `trainer_NINJA_*` OWs in `story_zzz_fernveil.py`.
- **In progress / partial:** None.

## Exact Technical State
- **Checks verified:**
  - `/usr/bin/python3 -I tools/check_art_wiring.py`: **`0 error(s), 1 gap(s)`** (`ARCEUS_CHORUS`, `TRIO_KEEPER` only).
  - `127_Quests_Fernveil.rb` (Parts I-V) confirmed already Gemini-voiced across all scenes and idle lines.
  - `pf_box_{dial,lever,pedestal,plaque,statue}.png` and `SPLITRING.png` already exist in `graphics/` & `art/out/Graphics/`; `story_zzz_extra_rooms.py` already retired (`941/942/944` native walls live).
  - Note: Web build `c0de050` was built from `16ad495` just before the 13 Fernveil sprites landed — next web refresh will automatically include the new Fernveil sprites too.
- **Active locks & VM notes:**
  - `GEMINI_API_KEY` is currently **UNSET** in this VM (remind Reuben to set AI Studio credits + spend cap before any NB3 AI image batch, Law 26).
  - `BANNED` pre-reboot cast (`Kestrel/Valen/Morwen/Voss/Hesper/Meridian/Hollow/Octave`) & scrapped Rejuv cameos (`Venam/Melia/Alexandra`) permanently removed — Rev 2.1 cast ONLY.
  - Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, or partial `trainers_needed.txt`.
  - Locked approvals: 28/28 Velmoran forms, 12 Gym Leaders (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`), `PLAYER_A/C/F`, 7 Forefathers cameos.

## Next Milestone
- **Next target (highest-impact open `(Gemini)` waves):**
  1. **Every-Map Faults Pass (`docs/MAP_FAULTS.md`):** Wire routes into the 23 unreachable maps (`184` Lumen Arcade 2F first, `285->286` Briar Hall, `955->956` Mindscape, `565` Gullcry Caves B1F, `723` Ebbmouth Sea Grotto), fix the 7 dead wild tables (`580/581/746/860/861/880/886`), scrub the 203 bracketed stage-direction text boxes & `821` "branch pending" line.
  2. **Fernveil Part II Stealth Map + Web Build Refresh:** Build the optional stealth map for Part II (`Shadow of the Canopy`), and refresh `prismfall-play` once Claude retires `032_TrainerArtStandIns.rb` + wires `trainer_NINJA_*` OWs.
  3. **Character Art Rethink Wave 2:** 7 remaining Gym Leaders (`DORIAN, TAMSIN, MARISOL, SAHAR, JUNO, ODESSA, SIGRUN`) or `PLAYER_B/D/E`, or voicing `128_Quests_Errands.rb` / `140_BadgeTier_Rumours.rb` / Ring-Day & Forge quests.
- **Exact files to read/edit first:** `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md`, `docs/MAP_FAULTS.md` (if picking #1).
- **Open decisions / blockers:** None (awaiting Reuben's playtest feedback on `prismfall-play` or next wave pick).
