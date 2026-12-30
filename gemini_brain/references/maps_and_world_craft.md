# Maps, Tilesets, Puzzles & World Craft Standards
**Status:** `ACTIVE-REV2.1` | **Playbook:** `playbooks/map_bugs_and_arrivals.md`

> **Always load skill `prismfall-map-v2` alongside this file** for exact footprint budgets (`25×18` / `21×16` PCs), the 5 Depth Laws (`depthkit.py` cast shadows & AO, 1:2:3 tall skylines, 4–6 row cliffs, value-separated tiers, Panoramas), and 16×12 viewport framing.

This file captures the **operational & structural lessons** learned across 16 Mapcraft Waves, 6 World Batches (`477/477` maps built), and Claude's integration audits.

---

## 1. Visual Craft Anti-Patterns (Never Repeat)
1. **Giant Grey "School Gym" Interiors:** Never fill a `25×19` interior with one flat noisy grate/checkerboard floor and perimeter props (old `952`, `951`, `193`). **Sculpt the black void (`MASS`/`PIT`)** into vestibules, catwalks over abysses, octagonal sanctums, and recessed alcoves.
2. **Ruler-Straight Shorelines & Swimming Pools:** Never cut 90° rectangular water boxes (`B(11,9,35,22,'w')`) or float lonely 1-tile crystal stickers in flat water. Carve jagged headlands, stepping-stone islets, terraced ledges, and waterfall grottos.
3. **Monochrome Slabs & Picket-Fence Trees:** Never paint huge expanses of one flat grass/snow tile with evenly spaced 1-row trees. Use overlapping staggered canopy lattices (`m.forest()`, `RMap.TREES_SNOW`), 3–7 piece clustered prop vignettes, and layered ground-texture transitions.
4. **Zoomed-Out Overview Bias:** Always inspect live `16×12` (`512×384`) arrival & landmark camera crops — a map that looks "neat" at 0.5× overview can look completely empty or dead inside the player's actual viewport.
5. **No standalone `nt_stump_big`** (visual/collision artifact flagged across audits).

---

## 2. Tileset Safety Rules (Invisible Walls & Reskin Parity)
- **Never shift tile IDs** when upgrading tilesets — existing `.npy` maps index tiles by absolute ID.
- **Invisible-Wall Hazard (Caught on 43 maps in Waves 3–13!):** If you erase or redraw a building/prop in a tileset leaving a slot **fully transparent** while its passage remains **`0x0f` (blocked)**, every map still placing that tile ID gets an **invisible wall**. Conversely, painting opaque art onto a passable priority-0 slot (e.g., tile `19422` on maps `249/520/521/900`) makes players walk straight over solid props!
  - **Rule:** After ANY tileset edit, run an automated alpha-vs-passage audit checking `(fully_transparent && passage == 0x0f)` AND `(opaque_art && passage == 0x00 && priority == 0)`.
- **Tileset Export Gate:** `tools/package.sh` and captures gate on `mapgen/export_tilesets_rxdata.py --check`. Re-run `mapgen/gen5_reskin.py` and `export_tilesets_rxdata.py` after any tileset change.

---

## 3. Story-Layer Coexistence Protocol (CRITICAL)
Claude stages canon story beats on top of Gemini's maps via **story layers** (`mapgen/layouts/story_ch4.py` … `story_ch15.py`, `story_interlude1.py`, `story_interlude3.py`, `story_act1_walk.py`, `story_zzz_fernveil.py`).
- **Rule 1 — Never put paraphrased story blobs or spoilers in map layouts:** Claude had to strip/replace paraphrased dialogue, bracketed narration boxes, early spoilers (e.g. Zekrom visible before its chapter, late-act letters readable early, gym doors open before the trigger step), and wrong trainer rosters from batch layouts. Keep Gemini map layouts focused on **world geometry, atmosphere, generic NPCs/signs, trainers from `routes.py`, and puzzle mechanics** — or quote `story/*.md` verbatim if placing a beat.
- **Rule 2 — Re-run story layers after rebuilding maps:** Running a batch layout (e.g. `cindervault_town.py`, `skyreach_town.py`, `lucent_town.py`, `cragholm_town.py`, `batch6*.py`) **overwrites** the spec events added by Claude's story layer! Always check which `story_*.py` touches that map ID and re-run it before `build.py`.
- **Rule 3 — Keep event names & arrival/actor tiles intact:** Story layers address Gemini events by exact **name** (not numeric ID) and place actors on exact coordinates. Never rename story-referenced events or block their coordinates without notifying Claude in `PROPOSAL.md`.
- **Rule 4 — Don't regenerate stale legacy layouts blindly:** Some older layouts (e.g., `underveil_town.py` on `422`) no longer reproduce the committed `.npy` tiles cleanly. Check `git diff` / `verify.py` and restore `.npy` from committed `.rxdata` if a layout drifts.
- **Rule 5 — Claude `PF-76` Hand-Drawn Map Lock (`mapgen/natural/`):** NEVER re-run old layout scripts on any map listed in `mapgen/natural/done.txt` or `mapgen/natural/standard.txt` (`mapgen/natural/` is Claude-owned).

---

## 4. Event, Reachability & Flag Hygiene
- **`build.py --strict` & `mapgen/reach.py`:** Must exit `0` with `0` `ARRIVAL` failures and `0` exact `REACH` misses.
  - **`STANDON` (`over_trigger?`):** A visible event using a `Through` charset or a walkable tile (`passage == 0x00`) on a passable tile ONLY triggers when the player stands **ON** it (never when facing it from beside!). Fix by using a non-Through charset or a solid tile (`0x0f`), or intentionally making floor traps/ladders `Player Touch`.
  - **Rock Climb events (Core 022):** Must have **NO graphic** on the event itself; draw the climbable cliff on the map tiles and place graphic-less Rock Climb events on the top/bottom tiles (fixed on map `471`).
  - **One-way drops / returns:** Always provide a return path or warp out of one-way arenas/races (e.g. Gym 2 ledge safety net, Gym 3 Warden's Pool return to quay, `280 ↔ 700`).
- **Flag ID Allocation:**
  - Gym blocks reserve `300 + 5n` (`380–389` = Gyms 16/17). **Never** reuse a gym block ID for town events (caught on Underveil town colliding with Gym 17; moved to `S960–963` / `V960–965`).
  - Every numeric switch/variable MUST be registered in `mapgen/flags.yaml` (otherwise `system_prismfall.txt` lacks its name, and **Essentials v21.1 silently evaluates unnamed switch page conditions as FALSE!**).
  - Multi-switch page conditions: `page_cond` accepts a 2-item list `[S1, S2]` (for `switch1_id` + `switch2_id`); 3+ raises at build time.
- **Glassfall Slivers:** Number them globally without duplicating `#1`–`#5` across batches.
- **Single vs Double Gym Battles:** Always call `Prismfall.gym_battle(pfm_gym(:LEADER_X))` without hardcoding `double: true` (Core's `GYMS` table sets singles vs doubles — only Gyms 2, 6, 11, 16, 17 are doubles!). And never call `pbMEPlay("Badge get")` after `Prismfall.award_badge` (doubles the jingle).

---

## 5. Gym & Dungeon Puzzle Proof Contract
- Every Gym puzzle room MUST have an exhaustive Python BFS/state-space proof (`mapgen/puzzles/*.py`) verifying:
  1. Solvability on the **actually built map** (reading tiles/events from compiled specs, not just a theoretical ASCII diagram!).
  2. Exact minimum move count & reasonable state-space budget.
  3. **Zero soft-locks from EVERY reachable state** (push ALL movable objects, not just a subset — Gym 11 missed a Sack3 return-chute soft-lock because the initial solver only pushed Sack1/2!).
- **Already proved (Gyms 1–13):** `playhouse` (G1), `loomhouse` (G2), `tidelock` (G3), `circuit` (G4), `dig` (G5), `infirmary` (G6), `foundry` (G7), `pit` (G8), `heartgarden` (G9), `lakehall` (G10), `galepost` (G11), `reflection` (G12), `lamps` (G13).
- **Still need formal proofs (Gyms 14–18):** Gravenmoor (`390–394`), Cogsworth (`410–413`), Underveil (`430–433`), Gloaming (`450–454`), Wyrmrest (`470–474`).
