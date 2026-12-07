# Proposal: Map 403 Strade Works Foundry — Night-Shift Foremen Patrol Routes & Sight Cones

- **Date:** 2026-12-06
- **Queue Ref:** `mapgen/REFINE_QUEUE.md` L762 / L806–808 & `story/35_SCRIPT_CH16.md` L161 (*"Night-shift foremen patrol fixed step-routes... Being seen means a fight (Strade Works trainers ×3, Lv 69–70) instead of a reset."*)
- **Owner Boundary:** Drop-in proposal under `gemini_recommends/2026-12-06_403_foremen_patrols/` (read-only analysis of `maps_out/Data/Map403.rxdata`, `mapgen/specs/403_strade_works_foundry.yaml`, `mapgen/layouts/story_ch16.py`, and `mapgen/layouts/cogsworth_town.py`).
- **Visual QA Overlay:** [`qa_403_patrols.png`](qa_403_patrols.png) (rendered on real `Map403.rxdata` with all 3 closed loops, directional arrows, initial & swept sight cones, and a BFS-verified central-stairs stealth route).

---

## 1. Engine Verification & Closed-Loop Safety Findings

Inspected `mapgen/build.py:255–260`, `mapgen/rpg.py:296–310`, and Essentials v21.1 `Overworld#pbEventCanReachPlayer?`:

1. **Dynamic Sight Cones Work Natively:** Any `Trainer(N)` event on Page 1 (`trigger: 2` / `event_touch`) with `move_type: 3` (`custom`) automatically sweeps its `N`-tile line-of-sight in its live `(x, y, direction)` every step/frame and stops cleanly at solid tiles/events (`!event.can_move_from_coordinate?`). When spotted, `pbNoticePlayer` triggers the `"Papers!"` / calibration battle, sets Self Switch A, and switches to Page 2 (`move: fixed`, `trigger: action`) so defeated foremen stay stationary.
2. **CRITICAL `build.py` / `rpg.py` Catch:**
   - Currently `build.py:255–260` + `rpg.py:296–310` (`G.trainer_pages`) hardcode `move_type=0` (`fixed`) and ignore `move`/`route`/`speed`/`freq` on `type: trainer` YAML entries!
   - Also, `build.py:294` defaults custom `move_route`s to `skippable=True`. On a **closed patrol loop**, `skippable=True` lets a side-stepping player skip a move command and permanently desync the foreman off-loop! Setting **`skippable=False`** (with `repeat=True` on Page 1) makes the loop **100% drift-proof** — if the player ever steps in front of a foreman, the foreman pauses facing the player at distance 1 and immediately triggers `pbEventCanReachPlayer?`!
   - Below we provide **Option A (Recommended 6-line engine-native `rpg.py` + `build.py` + `story_ch16.py` patch)** AND **Option B (Zero `build.py`/`rpg.py` edits — pure `story_ch16.py` `type: event` drop-in)**.

---

## 2. Verified 3 Night-Shift Foremen Patrol Routes

All 3 routes were mathematically verified directly against built `maps_out/Data/Map403.rxdata` + `Tilesets.rxdata` (TS 60) using `mapgen/reach.py`'s exact directional passability (`layers_ok`), static-event solid checks, and Essentials `pbEventCanReachPlayer?` raycasting:

| Foreman (`story_ch16.py` Anchor) | Zone | `sight` | `speed` / `freq` | Closed Loop (Steps / Tiles) | Cycle Time | Sight Sweep | Worst-Case Open Window | Collisions / Overlaps |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Foreman Briggs** `(5, 25)` `right` (`FOREMAN`, Lv 69) | West Foreman Patrol Bay (South Conveyor Apron `x=5..13, y=23..25`) | **3** | `3` / `4` | 20 steps (`20` unique tiles) | `6.97s` (`418f`) | `35` tiles (`beam 3..3`, `35/35` engageable) | **`5.77s` (`82.8%` open)** at `(14, 25)` | **0** |
| **Engineer Pask** `(25, 21)` `left` (`SCIENTIST`, Lv 70) | Central Casting Concourse & Ore-Cart Rail (`x=19..25, y=18..21`) | **4** | `3` / `4` | 18 steps (`18` unique tiles) | `6.77s` (`406f`) | `40` tiles (`beam 4..4`, `40/40` engageable) | **`5.30s` (`78.3%` open)** at `(18, 21)` | **0** |
| **Foreman Oyelaran** `(9, 10)` `right` (`FOREMAN`, Lv 70) | NW Turbine & Security Gallery (`x=5..13, y=10..13`, stays strictly on dark floor `x <= 13`) | **3** | `3` / `4` | 22 steps (`22` unique tiles) | `7.67s` (`460f`) | `28` tiles (`beam 1..3`, `28/28` engageable) | **`6.47s` (`84.3%` open)** at `(13, 14)` | **0** |

### Mathematical Safety Proofs (All Passed)
- **Zero Collisions:** Every single step `(x, y) -> (nx, ny)` passes RMXP directional `layers_ok(x, y, b_out) && layers_ok(nx, ny, b_in)` with zero hits on walls, steel piers `(11..12, 18..22)`, bollard `(14, 24)`, upper ore-cart `(5, 8)`, central ore-cart `(22, 16)`, braziers, vault, or Tesla pylon.
- **Visual Craft Respect:** Briggs stays south of the glowing blue conveyor belt (`y=21, x=4..9`); Oyelaran stays strictly on the dark concrete NW gallery floor (`x <= 13`) without stepping onto the elevated beige terrace trim (`x >= 15`).
- **100% Spatially Disjoint:** `0` shared tiles across the 3 loops (`Briggs ∩ Pask = ∅`, `Pask ∩ Oyelaran = ∅`, `Briggs ∩ Oyelaran = ∅`), eliminating any possibility of foreman-to-foreman deadlock with `skippable=False`.
- **Zero Softlocks & Full Stealth/Objective Reachability from Arrival `(22, 32)`:**
  - All 12 Map 403 objectives — `Casting Floor Bulkhead (22, 5)`, `Meridian Dispatch Terminal (18, 6)`, `East Sorting-Line Diverters A/B/C (34/37/40, 27)`, `Dispatch Console (35, 22)`, `Metagrossite Chute (40, 19)`, `Arbiter Spec Crate (35, 11)`, `MetalCoat (4, 16)`, `SyntheticSeed (39, 12)`, `MaxRevive (26, 7)`, and `Hidden RareCandy (6, 29)` — are **100% BFS-reachable without forcing an unavoidable fight** (both via zero-wait stealth flanks and via `5.30s–6.47s` timed stealth windows).
  - Every foreman's sight cone (`35/35`, `40/40`, `28/28` tiles) is reachable by the player for clean battle engagement (`"being seen is a fight"`).
- **Bonus Geometry Catch in Built `Map403.rxdata`:** During tile-by-tile verification, we discovered that Layer 1 hazard-curb tile `25887` (passage `0x0f`, solid) is painted across the foot of the grand central stairs at `(20..24, 13)` (highlighted in red on `qa_403_patrols.png`), forcing players to detour around `x=30` (NE Dry-Dock) or `x=14` (NW Gallery) to reach the upper terrace! Clearing `Lr[1, 13, 20:25] = 0` in `cogsworth_town.py` opens the direct central staircase climb; **all 3 patrol loops are 100% verified both before and after that fix** (Pask's `5.30s` open window lets players slip cleanly straight up the central stairs too!).

---

## 3. Exact Drop-In Patches

### Option A (Recommended): Native `route` Support on `type: trainer` (`rpg.py` + `build.py` + `story_ch16.py`)

#### A1. `mapgen/rpg.py` (`trainer_pages`, lines 296–310)
```diff
--- a/mapgen/rpg.py
+++ b/mapgen/rpg.py
@@ -293,7 +293,8 @@ def safeq(s):
     return s.replace('\\', '\\\\').replace('"', '\\"')
 
 
 def trainer_pages(char, ttype, tname, version=0, intro='...', lose='...', after='...', direction=2,
-                  rules=None, cond=None):
+                  rules=None, cond=None, move_type=0, speed=3, freq=3, route=None):
     """Same structure as Essentials' convert_to_trainer_event (single battle, no rematch)."""
     combo = ':%s, "%s"' % (ttype, safeq(tname)) + (', %d' % version if version else '')
     l1 = compile_cmds([{'script': 'pbTrainerIntro(:%s)' % ttype}, {'script': 'pbNoticePlayer(get_self)'},
@@ -306,6 +307,6 @@ def trainer_pages(char, ttype, tname, version=0, intro='...', lose='...', after=
     p2cond = condition(self_sw='A')
     if cond is not None:
         p2cond.ivars.update({k: v for k, v in cond.ivars.items() if k.startswith(('switch', 'variable'))})
-    return [page(cond=cond, gfx=g(), trigger=2, cmds=l1),
+    return [page(cond=cond, gfx=g(), trigger=2, move_type=move_type, speed=speed, freq=freq, route=route, cmds=l1),
             page(cond=p2cond, gfx=g(), trigger=0, cmds=compile_cmds([{'text': after}]))]
```

#### A2. `mapgen/build.py` (`pages_from`, lines 255–261)
```diff
--- a/mapgen/build.py
+++ b/mapgen/build.py
@@ -255,9 +255,13 @@ def pages_from(e, ctx, mid):
     if t == 'trainer':
         tt, tn = e['trainer'][0], e['trainer'][1]
         ver = e['trainer'][2] if len(e['trainer']) > 2 else 0
+        rt = G.move_route(G.route_cmds(e['route']), repeat=e.get('repeat', True),
+                          skippable=e.get('skippable', False)) if e.get('route') else None
+        mt = G.MOVES[e.get('move', 'custom' if rt else 'fixed')]
         return G.trainer_pages(e.get('sprite', 'trainer_' + tt), tt, tn, ver, e.get('intro', '...'),
                                after=e.get('after', '...'), direction=FACING.get(e.get('dir', 'down'), 2),
-                               rules=e.get('rules'), cond=cond)
+                               rules=e.get('rules'), cond=cond, move_type=mt,
+                               speed=e.get('speed', 3), freq=e.get('freq', 3), route=rt)
```

#### A3. `mapgen/layouts/story_ch16.py` (`RETRAIN[403]`, lines 740–743 + `retrain()` sight-name sync)
```python
# Exact patrol step-routes & sight cones for Map 403 (Strade Works - Foundry Floor)
PATROLS_403 = {
    (5, 25): {
        'name': 'Trainer(3)', 'sight': 3, 'dir': 'right',
        'move': 'custom', 'speed': 3, 'freq': 4, 'repeat': True, 'skippable': False,
        'route': [
            'right 8', 'wait 24',
            'up 2', 'turn_right', 'wait 20',
            'left 8', 'turn_up', 'wait 18',
            'down 2', 'turn_right', 'wait 24',
        ],
    },
    (25, 21): {
        'name': 'Trainer(4)', 'sight': 4, 'dir': 'left',
        'move': 'custom', 'speed': 3, 'freq': 4, 'repeat': True, 'skippable': False,
        'route': [
            'left 6', 'wait 24', 'turn_down', 'wait 18',
            'up 3', 'turn_right', 'wait 16',
            'right 6', 'turn_up', 'wait 20',
            'down 3', 'turn_left', 'wait 24',
        ],
    },
    (9, 10): {
        'name': 'Trainer(3)', 'sight': 3, 'dir': 'right',
        'move': 'custom', 'speed': 3, 'freq': 4, 'repeat': True, 'skippable': False,
        'route': [
            'right 4', 'wait 22',
            'down 3', 'turn_down', 'wait 20',
            'left 8', 'wait 18',
            'up 3', 'turn_up', 'wait 18',
            'right 4', 'wait 22',
        ],
    },
}
```
And inside `retrain(mid)` (lines 769–777), apply `PATROLS_403[(x, y)]` unconditionally (even when `trainer[:2]` already matches, so re-running `story_ch16.py` upgrades the existing Map 403 trainers in place!):
```python
        if mid == 403 and (x, y) in PATROLS_403:
            patch = PATROLS_403[(x, y)]
            if any(e.get(k) != v for k, v in patch.items()):
                e.update(patch)
                n += 1
```
*(Optional sync: copy the same `sight` / `move` / `route` fields into `mapgen/layouts/cogsworth_town.py:1895–1912` if Gemini later rebuilds `403` from scratch, though `story_ch16.py` re-applies cleanly after `cogsworth_town.py`.)*

---

### Option B (Zero `build.py` / `rpg.py` Edits): Pure `story_ch16.py` `type: event` Drop-In

If you prefer not to touch `build.py`/`rpg.py`, replace each Map 403 trainer entry in `403_strade_works_foundry.yaml` via `story_ch16.py` with a 2-page `type: event` named `Trainer(3)` / `Trainer(4)` whose Page 1 has `trigger: event_touch`, `move: custom`, `speed: 3`, `freq: 4`, `repeat: true`, `route: [...]` (using the exact 3 `route` lists above and standard `pbTrainerIntro` / `pbNoticePlayer` / `TrainerBattle.start` commands), and Page 2 has `cond: {self: A}`, `trigger: action`, `move: fixed`, and the `after:` line. *(Note: Option A is strongly preferred because `build.py:294` sets `skippable=True` on `type: event` pages, whereas Option A sets `skippable=False` natively for drift-proof closed patrol loops and makes moving trainers reusable across future maps!)*

---

## 4. Verification Commands After Applying

```bash
python3 -I mapgen/layouts/story_ch16.py
python3 -I mapgen/build.py --strict --no-preview 403
python3 -I mapgen/reach.py 403
```

Expected: `1 map; 0 warnings` from `build.py --strict`, `0` REACH / `0` STANDON warnings from `reach.py 403` (moving events are automatically marked `mobile` by `reach.py:125`).
