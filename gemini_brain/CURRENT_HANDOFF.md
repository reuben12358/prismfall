# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-21
- **Verified `prismfall` `origin/main` SHA:** `9f8c3bf` (Full Wave 0–4 Visual Overhaul `d933834..2afb407` + checkpoint `639b45e` + Claude's Standard Boss Aces / 46-Boss Wave / HubSpots `7d4c690`, `3f8e17e`, `9f8c3bf`)
- **Verified `prismfall-play` `gh-pages` SHA:** `3e6f03f` — **Full World Web Playtest Edition** live at `https://reuben12358.github.io/prismfall-play/` (`22,216` files, `296.89 MiB`, 4 chunks, `sha=2d13c92b4d715d24`, synced to `9f8c3bf` with Wave 0–4 + `038_WarmLightOverlay.rb` + Claude `126/127` Boss plugins + automatic IndexedDB cache-bust `Cn`/`Tn`; headless Chromium WASM Title Screen boot & visual QA **PASS**, `0` Ruby/JS/HTTP errors)
- **Local/VM uncommitted state:** Clean after push via `/home/antigravity/pf_wt` (and `prismfall-play` via `/home/antigravity/pf_play_wt`).

## Active Milestone
- **LIVE WEB PLAYTEST DEPLOYMENT (`prismfall-play` `gh-pages` `3e6f03f`) 100% COMPLETE, VERIFIED & PUSHED:**
  1. Unpacked `04106bc` `Game.rgss3a` (`22,201` entries), verified `Tilesets_prismfall.rxdata`, `system_prismfall.txt`, and `mapinfos_prismfall.txt` match `origin/main` `9f8c3bf` byte-for-byte (0 PBS/metadata drift since `cdf5559`).
  2. Overlaid all `669` `Map[0-9]*.rxdata` (all `395` Wave 0–4 updated maps), `3,677` graphics (`overlay_reskin.py`: `43` current, `0` stale), `1,034` portraits, `11` upgraded autotiles (incl. `PF Magma`), `9` new Panoramas, `6` feathered Light Effects sprites, and updated `PF Rejuv.png` (all `27` new/updated graphics verified real PNG + SHA-256 identical).
  3. Rebuilt `Data/PluginScripts.rxdata` cleanly (`19` total plugins: `6` base plugins untouched + all `13` Prismfall plugins / `339` Ruby scripts verified via `RubyVM::InstructionSequence.compile` with `0` errors, adding `038_WarmLightOverlay.rb`, `126_Boss_StoryAces.rb`, `127_Boss_Wave.rb`, and updated `037_ParallaxPanoramas.rb`, `058_FatalFights.rb`, `063_HubSpots.rb`, `010_Bosses_TrainerAI.rb`, `104_Boss_HardWardens.rb`).
  4. Packed `Game.rgss3a` (`22,216` entries, `306,931,855` bytes, `8/8` round-trip spot-check PASS), zipped uncompressed `prismfall.mkxpz` (`296.89 MiB`, `sha=2d13c92b4d715d24`), split into 4 chunks (`<= 87 MiB`), and updated `prismfall.mkxpz.parts.json`, `index.html`, and `assets/index-Sqz_CQUQ.js` (`Cn`/`Tn` cache-bust so returning players auto-refresh while preserving `IDBFS` saves).
  5. Verified live in headless Chromium WASM (`100.0%` rendered game area, `15,622` unique colors, `0` Ruby/JS/HTTP errors) + isolated subagent visual QA **PASS** on the Title Screen proof.
- **Prior Completed Milestone:** All 5 Visual Overhaul Waves (Wave 0 → Wave 4, `172/172` cumulative Visual QA PASS) + 3 Pixel-Forensic Art Study Monographs (`d933834..2afb407`).
- **In progress / partial:** None.

## Exact Technical State
- **Checks verified:** `RubyVM::InstructionSequence.compile`: **339/339** Prismfall plugin scripts PASS; `check_art_wiring.py`: **0 error(s), 0 gap(s)**; `export_tilesets_rxdata.py --check`: up to date; `overlay_reskin.py --check`: **43 current, 0 stale**; headless Chromium WASM boot + visual QA: **PASS (0 Ruby/JS/HTTP errors)**; `check_brain.py --check`: **PASS**.
- **Web Cache-Bust Gotcha (remember for future `prismfall-play` refreshes):** `assets/index-Sqz_CQUQ.js` reads chunk cache key `${url}#${Tn}` (`Cn=<totalSize>`, `Tn=<sha16>`), NOT `parts.json`'s `sha` — always update BOTH `prismfall.mkxpz.parts.json` AND `Cn`/`Tn` in `assets/index-Sqz_CQUQ.js` on every refresh!
- **Active holds:** Open characters (`OPT-1`: 7 Wardens + `PLAYER_B/D/E`) parked; Gym 18 Sigrun vs. Fairy Kingdom (`DEC-1`) parked. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, or partial `trainers_needed.txt`.

## Next Milestone
1. **Wave 5 (Bespoke Hero-Route Polish — awaiting Reuben's target picks):**
   - **A. Sky/Void Treadmill Compression (Domain 4 D-Tier):** `732 Tetherline` (`130×64`, 14/60), `755 Widdershins Walk` (`100×56`, 15/60), `740 Conductors' Causeway` (`72×84`, 17/60).
   - **B. Isenmar Snow Freeway Compression (Domain 2 D-Tier):** `720 Thane's Sled-Road` (`140×72`, 15/60), `712 Whalebone Road` (`72×120`, 16/60), `721 Mast Glacier` (`72×130`, 16/60), `701 Hoarwood` (`80×130`, 16/60), `581 Icefall Locks` (`72×120`, 17/60).
   - **C. Late-Game & Elowen/Ashkaar Mega-Treadmills:** `811 Smokestack Parade` (`120×64`, 15/60), `773 Vertebrae` (`64×120`, 16/60), `672 Long Drop` (`64×130`, 20/60), `700 Hart's Run` (`140×70`, 21/60), `603 Highwold` (`130×80`, 21/60), `662 Cinderglass Barrens` (`130×90`, 22/60), `880 Pilgrim Pass` (`112×66`, 23/60).
   - **D. Bespoke City & Architecture Polish:** Lumen roof-wallpaper redraws (`180 Concourse`, `181 Lowlight`, `194 Council Ward`) and Duneholt/Cindervault architecture (`200`, `240`).
2. **Claude Handoff Ready (`design/BOSS_WAVE.md`, commit `7d4c690`):** Place `46` new wild bosses (`127_Boss_Wave.rb`) onto chapter maps (`RB ` one-time flag events) + voice names/intros/break lines in `128_Boss_WaveText.rb` so every chapter stays ahead of Rejuvenation's boss count!
- **Exact files to read first:** `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md`, `docs/MAP_DESIGN_AUDIT_AND_IMPROVEMENTS.md`, `design/BOSS_WAVE.md`.
