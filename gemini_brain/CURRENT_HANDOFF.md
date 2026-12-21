# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-21
- **Verified `prismfall` `origin/main` SHA:** `2afb407` (Full Wave 0–4 World Visual Overhaul complete: `d933834`, `0c93468`, `368c9f2`, `c4a6f61`, `46e7801`, `e3d94b8`, `b4d2586`, `843448d`, `2afb407` — cleanly interleaved with Claude's Boss AI commits `4a6115b`, `a270044`)
- **Verified `prismfall-play` `gh-pages` SHA:** `04106bc` *(pre-Wave 0–4 — ready to repack `Game.rgss3a` & refresh live whenever Reuben wants!)*
- **Local/VM uncommitted state:** All Wave 0–4 commits pushed cleanly via `/home/antigravity/pf_wt`; main checkout `/home/antigravity/reuben12358/prismfall` can be fast-forwarded/reset to `origin/main` on next session.

## Active Milestone
- **ALL 5 WAVES (WAVE 0 → WAVE 4) + 3 DEEP PIXEL-FORENSIC ART STUDY MONOGRAPHS 100% COMPLETE, STRICT-VERIFIED & PUSHED:**
  1. **3 Pixel-Forensic Art Study Monographs (`d933834`):** `docs/art_study/01_mainline_pixel_architecture.md`, `02_rmxp_fangame_craft.md`, `03_modern_fangame_visuals.md` (zero shortcuts, exact RGB/luminance/alpha measurements across mainline Gen 3–5 + 10 fangames).
  2. **Wave 0A (`0c93468`):** Broken tiles, corrupted stamps (`750/753`, `730`, `672`, `541`, `525`, `160/167`, `743/752`), coastal seams & `depthkit` shadow guards (17 maps — **16/16 Visual QA PASS**).
  3. **Wave 0B + Wave 0D (`368c9f2`):** Pixel-measured tileset/autotile/cool-indigo-shadow (`#0C1628 @ α=80`) overhaul (`11` upgraded autotiles incl. 4-frame cellular `PF Magma`, synced to `graphics/` & `maps_out/Graphics/`) + **7 seamless `512×384` Panoramas** wired in `037_ParallaxPanoramas.rb` (**17/17 Visual QA PASS**).
  4. **Wave 0C (`c4a6f61`):** Global `depthkit.py` cast-shadow/AO & L1 cleanup across **90 outdoor maps** (`+7,625` shadows, `14,249` L1 tiles cleaned, 0 passability changes — **8/8 Visual QA PASS**).
  5. **Wave 1A (`46e7801`):** Upgraded all **19** broken/void/cloned Pokémon Centers with **7 bespoke regional layouts** in `pckit.py` (`0` exact clone pairs across all 36 PCs; `461` promoted to `25×18` Flagship Dragon Citadel — **19/19 Visual QA PASS**).
  6. **Wave 1B (`e3d94b8`):** Overhauled `531` Fernveil Healing Lodge, all **5** greybox puzzle vaults (`940–945`), and **12** D-Tier legacy story dungeons (`644–840`, cured `G_f0..3` bathroom-tile bug on `680`/`840` — **18/18 Visual QA PASS**).
  7. **Wave 2 (`b4d2586`):** Overhauled **63** Gym & Arena maps (`150–474` + `804` Barrow), unlocked live scrolling abyss panoramas (`330–333`, `410–413`, `430–434`), added 2 seamless Gym panoramas (`pf_pano_clockwork_depths`, `pf_pano_loom_mill`), wired Pell Playhouse lighting into `gen_playhouse.py`, cured `lm_plaza` glare & shattered cross-gym clones (**28/28 Visual QA PASS**, 0 puzzle fails).
  8. **Wave 3 (`843448d`):** Unlocked live parallax skies behind star-void (`26066..26071` + speckles `26072..26074`) across **32** outdoor sky/chasm/climax maps (+13 new `037` bindings), cured bright green grass clashes across **19** Ashkaar/Ossaria/Zenith maps (preserving exact `terrain_tag=2` wild encounters), differentiated **11** Crownhaven districts, broke `790 ↔ 800` clone, and dressed 4 barren cruciform dungeons (`289, 308, 318, 355` — **24/24 Visual QA PASS**).
  9. **Wave 4 (`2afb407`):**
     - **4A Lighting:** Generated & double-synced **6** cosine-falloff feathered radial light-glow sprites (**6/6 QA PASS**) + `plugins/Prismfall Core/038_WarmLightOverlay.rb` (`ruby -wc` OK) auto-attaching 2700K–3400K additive glow pools to streetlamps, sconces, braziers, fungi, crystals & Lighthouse beacon across all 669 maps.
     - **4B Interiors:** Cured `242` Cindervault Mart mustard floor (`1067/1068/1069 -> 972/1153`), added Verdance Botanist shopper to `282`, dressed **12** empty plank houses (`104–107, 110, 123–126, 144, 148, 168` — **8/8 QA PASS**).
     - **4C Optional Side Caves:** Overhauled `gen_optional_areas.py` for **ALL 160 OA caves** (6 asymmetric multi-elevation archetypes with organic pools, live `ts=61` cellular `PF Magma` in Ashkaar caves, wall sconces, regional fog/tone, and organic-pool/asymmetry fixes for all 8 bespoke flagships incl. `667` — **`160 maps; 0 warnings`**, **16/16 QA PASS**).
- **In progress / partial:** None.

## Exact Technical State
- **Checks verified:** Every wave passed `mapgen/build.py --strict` (**0 puzzle proof failures**, **0 REACH errors**, **0 passguard regressions**), `ruby -wc` on `037_ParallaxPanoramas.rb` & `038_WarmLightOverlay.rb` (`Syntax OK`, 0 warnings), and **172/172** cumulative 1:1 Visual QA checks via Pixel Art Visual QA Critic!
- **New Durable Pixel-Forensic Laws (NEVER violate):**
  - **Banned Opaque L2 Decals (`trans=0%`):** NEVER place `cv_mud0..3` or `fw_ice0..3` on Layer 2; use ONLY verified alpha-transparent decals (`fw_drift`, `fw_crack` [ice/crystal only, NEVER volcanic], `cv_fung`, `cv_kelp`, `cv_tide_wet`, `cv_xblue`, `cv_xrose2`, `L/S/E_fd`, `L/S/E_rubble`).
  - **Parallax Abyss Unlock:** Solid star-void (`26066..26071`) + star-speckle `L1` overlays (`26072..26074`) + dark void (`25895..25897`) must be swapped to `L0=0, L1=505` (`PG.blocker`, `pas=0x0f, alpha=0`) so live `037_ParallaxPanoramas.rb` panoramas shine through in-game.
- **Active holds:** Open characters (`OPT-1`: 7 Wardens + `PLAYER_B/D/E`) parked; Gym 18 Sigrun vs. Fairy Kingdom (`DEC-1`) parked. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, or partial `trainers_needed.txt`.

## Next Milestone
1. **Repack `Game.rgss3a` & Refresh Live Web Playtest (`prismfall-play` `gh-pages`)** with the full Wave 0–4 visual overhaul + `038_WarmLightOverlay.rb` + Claude's latest Boss AI (`a270044`) + headless Chromium WASM boot check!
2. **Optional Wave 5 (Bespoke Hero Polish):** Structural compression of oversized treadmill routes (`712, 720, 721, 732, 740, 811, 880`), Lumen roof-wallpaper redraws (`180/181/194`), or bespoke Duneholt/Cindervault architecture (`200/240`) when Reuben picks targets.
- **Exact files to read first:** `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md`, `docs/MAP_DESIGN_AUDIT_AND_IMPROVEMENTS.md`, `docs/art_study/03_modern_fangame_visuals.md`.
