# Pokémon Prismfall — Current Handoff Checkpoint
**Last Updated:** 2026-12-22 | **Active Canon:** Story Reboot Rev 2.1 (`ACTIVE-REV2.1`)

## Verified Repo State
- **Base Commit:** `cd31fc2` (`origin/main` synced cleanly via `/home/antigravity/pf_wt`).
- **Brain & Rules:** Reconciled `GEMINI.md` + `prismfall-brain` (`Uncompromising Craft, Authentic Research & Honest Pushback` + Top 20 laws) synced across repo, `pf_wt`, global `~/.gemini/GEMINI.md`, and `~/.gemini/skills/prismfall-brain`.

## Active Milestone
- **Act I Hybrid Story Trailer (`media/prismfall_act1_trailer.mp4` — 66.0s, 1920×1080 @ 30fps, 26.97 MiB):**
  - Rebuilt from scratch after rejecting the v1 PIL and v2 static AI-anime slideshow cuts (zero AI-anime stills, zero SVG clipart, zero flat battle-music wall).
  - **v13.5 Graphic Spine (`tools/trailer/act1_v135_hybrid.html`):** Warm matte stone `#A4A5A0` Ecological Directorate terminal → Bakelite `ACCESS`/`ABORT` slabs w/ 10px focus reticle → uniform phosphor whiteout → true 3D projected `#FFFFFF` vector node void → 3-plane `#939089` redacted dossiers using real crisp Desolation pixel portraits (`REID`, `TESSA`, `MILA`, `ORIN`) → binary `#000000`/`#FFFFFF` polarity rupture + 3D wireframe prism → oxidized amber `#D19956` `SEAL MATCH` payoff locking both Tessa & Orin slabs → 2.3s digital-zero silence → 95%-void `#FFFFFF` prestige title + `#000000` CTA.
  - **100% Real Live `mkxp-z` Footage (`tools/trailer/capture_act1_clips.rb`):** Native Linux `mkxp-z` 2.4.2 built & unpacked into `/home/antigravity/pf_engine_run/game/`. Captured 8 Reboot Act I overworld clips (`S195=ON`, HUD suppressed) + 4 live animated EBDX battles (Dorian `:GRAND_STAGE`, Tamsin VS, Rook `:NEON_GRID`, Plate Vault 952 2v2 Tag Battle vs. Ilana & Vex), rendered at exact `3×` integer nearest-neighbor (`1536×1080`, clipped 2-line left-flank telemetry).
  - **Dynamic 6-Movement Audio (`tools/trailer/build_act1_v135_hybrid.py`):** Measured `-13.2 LUFS`, `LRA 15.5 LU`, `Peak -2.0 dBFS`, `0` clips, `0` PCM across `57.3–59.4s` silence vacuum (quiet terminal → rising journey → breaker snaps → heartbeat rupture → 12s EBDX combat climax → instant cut to canon rain + recall chimes → ominous morning reveal → solo piano title).
  - **Multi-Round Visual QA:** Overworld v1→v4 passability verification + 6/6 director QA polish fixes + final 8-frame Tag Breach textbox trim all verified PASS.

## Exact Technical State
- Live engine runner: `/home/antigravity/pf_engine_run/game/mkxp-z.x86_64` (`Data/PluginScripts.rxdata.orig` backed up).
- Cached live 30fps `mkxp-z` PNGs: `/tmp/pf_live_clips/clip*/*.png`
- Cached 1080p frames (`1,980` JPEGs) & 30-beat QA sheets: `/tmp/pf_act1_hybrid/frames/`, `/tmp/pf_act1_hybrid/hybrid_qa_sheet_{1,2}.jpg`.
- **Bonus Live-Capture Engine Findings (Non-Blocking):**
  - `Map 186`: `RB Zygarde 10%` references missing `Followers/ZYGARDE_1` sprite (invisible in-engine).
  - `Map 180`: Baked Layer-2 tile `25785` at `(25, 46)` overlaps the Pokémon Center door step; dark square tile glitch at `(53, 28)`.
  - `Map 570`: Clipped east cliff/ladder tile seam around `x >= 57` behind the stone arch.

## Next Milestone
- Await Reuben's watch + ear check on `media/prismfall_act1_trailer.mp4` and apply any requested pacing/audio/clip tweaks.
- Optionally fix the 3 spotted live-engine map/follower defects (`Followers/ZYGARDE_1`, Map 180, Map 570).
