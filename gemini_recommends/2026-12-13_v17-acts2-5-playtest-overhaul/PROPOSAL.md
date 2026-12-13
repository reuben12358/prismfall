# Proposal & Handoff — v17 Acts II–V & Postgame Playtest Overhaul (Ch. 6–21 + Epilogue)

**Date:** 2026-12-13  
**Requested by:** Reuben (*"continue with the rest of the acts"*)  
**Scope:** Full ground-up playtest polish pass across all Acts II–V & Postgame maps (`133` maps updated, plus final floating-bar cleanup on `Map 120` Briarwick).

---

## 1. Summary of Changes (`mapgen/layouts/acts2_5_playtest_overhaul.py` + `story_zz_acts2_5_overhaul.py`)

1. **Zero Floating 5-Square Palette Bars Game-Wide (`17869, 17870, 17871`):**
   - Erased all `21` remaining broken palette-bar tiles across `Map 120` (Briarwick: `3`), `Map 204` (Duneholt Aquifer: `3`), `Map 214` (Duneholt Sinkwells: `6`), `Map 296` (Verdance Rootward: `6`), and `Map 360` (Cragholm: `3`) → **`0` left across all 457 maps**.
2. **Snow Doorway Mud-Blotch Cleanup (`220` tiles across `9` maps):**
   - Cleaned stray brown dirt autotiles (`96..143`, `226..228`) over snow across `Map 300` (Rimeholt Harbour), `304` (Sled Market), `305` (Whalebone Keep Bailey), `309` (Sinking Quarter), `548` (Cocoonfall Hollow), `563` (Rimewood Glade), `579` (The Wolfsrime), and `581` (The Icefall Locks).
   - On `Map 460` (Wyrmrest), **preserved** both intentional brown dragon-roost / market earth plazas while cleaning only the stray mud mats directly beneath Nordic cabin doorways.
   - Visually verified `9634..9643` on open snow (`Map 300`) are valid snow-dusted boulders/bushes and left them intact.
3. **100% Interactive Doors Law Across ALL Acts II–V Cities & Villages (`+138` Doors across `29` Maps):**
   - Verified via `rkit.STAMPS` + `citykit.STAMPS` exact building door signatures that all Grand v2 cities (`200/203/204/205/214` Duneholt, `240` Cindervault, `260` Ironreach, `360` Cragholm, `400` Cogsworth, `480` Crownhaven) already had door plaques on every decorative building, and wired all **`138`** remaining reachable unlinked building doors across `220, 280, 283, 296, 300, 303, 304, 305, 309, 314, 320, 323, 326, 380, 420, 440, 460, 610, 630, 650, 670, 690, 710, 730, 750, 753, 770, 830, 850` with region-authentic locked-door responses (`touch` + latch SE + step-back on walkable recesses; `action` on solid doors; `0` `STANDON` / `0` new `REACH` warnings!).
4. **Natural Unnamed Generic NPCs (`733` Lines Across `120` Maps):**
   - Stripped clunky generic crowd/role speaker prefixes from plain ambient NPC dialogue lines across Acts II–V while preserving all named characters, `\pf[...]` portraits, `Gym Guide`, `Nurse`, `Gale Post Clerk`, `FIELD NOTES`, and plaques/signs.
5. **Audits Verified Clean:**
   - **0** lying-down `NPC 29` sprites in Acts II–V.
   - **0** missing overworld character sprites across all 457 maps.
   - All major Act boundary exits (`180` Lumen→Act II, `260` Ironreach→Act III, `340` Lucent→Act IV, `420` Underveil→Act V) already carry progression gate logic.
   - Hooked `mapgen/layouts/story_zz_acts2_5_overhaul.py` so `tools/rerun_story_layers.sh` preserves all v17 fixes idempotently.

---

## 2. Verification
- `mapgen/build.py --strict --no-preview`: all 133 updated maps built cleanly (`0` new `REACH` / `STANDON` warnings).
- `tools/check_map_events.py --base /home/antigravity/pf_engine_run/game --essentials /tmp/pf_harness_run`: `146 maps / 126 spec files / 3653 events / 4054 script blocks` → **`ERROR 0, WARN 0`**.
- Visual before/after contact sheets inspected via `view_file` (`after_sheet1_snow.png`, `after_sheet2_bars_and_doors.png`).
- Live `mkxp-z` smoke test verified on `Map 204`, `Map 280`, `Map 300`, `Map 460`.
