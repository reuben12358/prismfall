# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-21
- **Verified `prismfall` `origin/main` SHA:** Latest commit (Wave 5 Complete `c4b3a25..0baa884` + Rejuv-style HD Trailer & handoff)
  - `c4b3a25`: 46-Boss Wave placement (`mapgen/tools/place_boss_wave.py`) + `128_Boss_WaveText.rb` (46 `WAVE_C*` + 15 `STORY_ACE_*`) + 14 missing `Followers/*.png` (QA PASS)
  - `75209db`: Wave 5 Pack A Skyways (`732, 740, 755`, 3/3 QA PASS, `0` REACH)
  - `308a4fc`: Wave 5 Pack C Mega-Routes (`811, 773, 672, 700` w/ Uffington Chalk Hart geoglyph, `603, 662, 880`, 7/7 QA PASS, `0` REACH)
  - `71c936b`: Wave 5 Pack B Isenmar Snow Freeways (`720, 712, 721, 701, 581`, 5/5 QA PASS, `0` REACH)
  - `0baa884`: Wave 5 Pack D Bespoke City Architecture (`180, 181, 194, 200 Duneholt, 240 Cindervault`, 5/5 QA PASS, `0` REACH, `0` door mismatches via `755` arrival fix)
  - `d130fc5`: Rejuvenation-style HD Trailer v2 (`tools/trailer/build_rejuv_trailer.py` + `media/prismfall_trailer_rejuv_style.mp4`)
  - Latest: **Act I Show-Don't-Tell Story Teaser Trailer (`1920×1080 30fps`, `76.0s`, `43.80 MiB`)** (`tools/trailer/build_act1_trailer.py` → `media/prismfall_act1_trailer.mp4`, **30/30 Visual QA PASS**) + 248-frame Rejuvenation `v13`/`v13.5`/`v14` forensic study in `research_log.md`
- **Verified `prismfall-play` `gh-pages` SHA:** `dea0476` — **Full World Web Playtest Edition** live at `https://reuben12358.github.io/prismfall-play/` (`22,230` entries, `297.01 MiB`, 4 chunks `<= 85 MiB`, `sha=ed16c6fffd1d6dd1`, synced with ALL Boss Wave + Wave 5 Pack A–D changes + in-place ordered `PluginScripts.rxdata` + `Cn`/`Tn` IndexedDB cache-bust; headless Chromium WASM Title Screen boot `100.0%` rendered / `48,364` colors + isolated Visual QA **PASS**, `0` Ruby/JS/HTTP errors)
- **Local/VM uncommitted state:** Clean on `origin/main` via `/home/antigravity/pf_wt`.

## Active Milestone
- **ACT I SHOW-DON'T-TELL STORY TEASER TRAILER (REV 2.1 CANON) COMPLETE, 30/30 VISUAL QA PASS & PUSHED:**
  1. **248-Frame Forensic Study (`research_log.md`):** Analyzed all 3 Janichroma Rejuvenation teasers (`v13 Vague Clarity` 102s, `v13.5 Karma Files` 50s, `v14 Farewell Concert` 85s) at 1 fps and codified 10 Show-Don't-Tell Editorial Laws (zero marketing bullets/stat cards/bio slides, diegetic framing + rupture, Kuleshov palette whiplash, bottom-anchored silhouettes, fearless silence, 92%+ negative space micro-titles + 1s stinger).
  2. **Act I Story Teaser (`tools/trailer/build_act1_trailer.py` → `media/prismfall_act1_trailer.mp4`):** Native **`1920×1080 30fps` `76.0s` (`43.80 MiB`)**, 100% Rev 2.1 Act I canon (`Ch 1–4`, zero retired cast/assets). Threads 4 pure visual motifs: Golden 8-Point Directorate Sunburst match-cut chain (`Festival Slip → 186 Exhibition Hall → Gossamer Wood Manifest → Rupture Split → Relief Airship over Lumen → Orin Vey payoff`), animated 8-frame `pf_stage_ch01_tide_stone_anim → pf_stage_ch04_zap_vault_anim` monolith match cut, Reid's silent 6-Poké-Ball extinguishing collapse (`REID_panic → REID_sad`), and restrained micro-title + clean Zygarde emerald hex-eyes stinger.
  3. **Measured Audio Telemetry (needs Reuben's ear check):** `-13.8 LUFS`, `LRA 7.2 LU`, `Peak -1.6 dBFS`, `0` clipped samples, exact `0`-sample digital-zero silence vacuum (`63.5–66.1s`).
  4. **Previous Wave 5 + Boss Wave + Live Web Deploy (`dea0476`):** All 20 Wave 5 maps + 46 Boss Wave + `prismfall-play` remain 100% verified & live.
- **In progress / partial:** None.

## Exact Technical State
- **Critical `PluginScripts.rxdata` Load-Order Gotcha (remember on EVERY future `prismfall-play` repack!):** NEVER append updated Prismfall plugins to the end of `PluginScripts.rxdata` — always update each plugin's script array **IN-PLACE** at its exact original slot (`[0] Prismfall Base Fixes`, `[5] Prismfall Core`, ..., `[9] Prismfall Bosses`).
- **Trailer Art/Compositing Gotchas:** NEVER use `P:ROOK_angry` (off-model) or `P:HARLAN_neutral` (file is `HARLAN.png`; `VS:HARLAN` is sharp). Anchor all half-body `EBDX/VS` busts flush to `y = H`. Never crop `maps_out/previews/*.png` (event debug boxes) — render from `mapgen/data/raw/<mid>.npy`.
- **Web Cache-Bust Gotcha:** Always update BOTH `prismfall.mkxpz.parts.json` AND hardcoded `Cn`/`Tn` in `assets/index-Sqz_CQUQ.js`.
- **Active holds:** Open characters (`OPT-1`: 7 Wardens + `PLAYER_B/D/E`) parked; Gym 18 Sigrun vs. Fairy Kingdom (`DEC-1`) parked. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, or partial `trainers_needed.txt`.

## Next Milestone
1. **Reuben's Ear & Watch Review on Act I Trailer (`media/prismfall_act1_trailer.mp4`):** Watch & ear-check v2 (`1920×1080`, `-13.8 LUFS`, `-1.6 dBFS`, `0` clips) for any pacing, music-cut, or scene tweaks for a v3 cut if desired.
2. **Next Gameplay / Polish Front (Reuben's pick):** Playtest feedback from live `dea0476`, remaining custom animations/cutscenes, or resolving `OPT-1` / `DEC-1` when ready.
- **Exact files to read first:** `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md`, `tools/trailer/build_act1_trailer.py`.
