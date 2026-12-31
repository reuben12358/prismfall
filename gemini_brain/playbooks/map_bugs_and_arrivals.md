# Playbook: Map Bugs, Arrivals, Invisible Walls & Story Layers
**Status:** `ACTIVE-REV2.1` | **Symptom Triggers:** `ARRIVAL` fail, `REACH` fail, `STANDON` bug, invisible wall, walkable prop, broken story event, missing `.npy`, unnamed switch.

## Fast Checklist
0. **Check Claude's `PF-76` Hand-Drawn Map Lock FIRST:** NEVER re-run old layout scripts on any map listed in `mapgen/natural/done.txt` or `mapgen/natural/standard.txt` (`mapgen/natural/` is Claude-owned).
1. **Use the right Python interpreter:** Always run map tools with `/usr/bin/python3 -I` (has `PyYAML`, `PIL`, `numpy`).
2. **Strict build + reachability + event audit:**
   ```bash
   PRISMFALL_GFX=/home/antigravity/pf_engine_run/game/Graphics \
     /usr/bin/python3 -I mapgen/build.py --strict --no-preview <map_ids> && \
   /usr/bin/python3 -I mapgen/reach.py <map_ids>
   ```
   - Target: **0 `ARRIVAL` failures, 0 `REACH` misses, 0 `STANDON` issues**.
3. **Fix `STANDON` (`over_trigger?`) bugs:**
   - Visible interactive events using a `Through` charset or a walkable tile (`passage == 0x00`) ONLY fire when standing ON them, not when facing them.
   - Fix: give the event a solid tile (`0x0f`) or non-Through charset (or make floor traps/ladders explicit `Player Touch`).
   - **Rock Climb (Core 022):** event MUST have **NO graphic**; draw the climbable cliff on map tiles and put graphic-less events at top/bottom.
4. **Fix Invisible Walls & Walkable Props after any tileset edit:**
   - Never shift tile IDs in existing tilesets.
   - Audit every edited tile for `(fully_transparent && passage == 0x0f)` (invisible wall) AND `(opaque_art && passage == 0x00 && priority == 0)` (walkable prop).
   - Never place standalone `nt_stump_big`.
   - Re-run `/usr/bin/python3 -I mapgen/export_tilesets_rxdata.py --check`.
5. **Preserve Claude's Story Layers (`mapgen/layouts/story_*.py`):**
   - Before building a rebuilt map, check which `story_*.py` touches that map ID and re-run it after your layout.
   - Never rename story-referenced events, block actor/arrival tiles, or embed paraphrased story dialogue or `(bracketed stage directions)`.
6. **Flag & Switch Safety:**
   - Never reuse Gym blocks (`300 + 5n`) for town events.
   - Every numeric switch/variable MUST be named in `mapgen/flags.yaml` (unnamed switches silently evaluate `FALSE` in Essentials v21.1!).
7. **Commit Hygiene for Maps:**
   - ALWAYS commit `mapgen/data/raw/<NNN>.npy` + updated `mapgen/specs/<NNN>_*.yaml` + `maps_out/Data/Map<NNN>.rxdata` (glob `Map[0-9]*.rxdata`, NEVER `Map*.rxdata`).
   - NEVER hard-code `/home/antigravity/pf_engine_run` in layouts (`os.environ.get('PRISMFALL_GFX', ...)`).
   - NEVER stage `maps_out/Data/MapInfos.rxdata` or partial-build `maps_out/trainers_needed.txt` shrinkage (`git checkout -- maps_out/trainers_needed.txt`).
