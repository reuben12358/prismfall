#!/usr/bin/env python3
"""mapgen/layouts/sovereigns_ascent.py — Act V Batch 5D (Part B): Sovereign's Ascent (Victory Road),
The Glassfall Scar & The Coronation Road (5 Maps: 884, 885, 886, 888, 893).

Companion module `mapgen/layouts/pilgrim_approach.py` builds the 4 Pilgrim Approach maps
(892, 880, 890, 891).

Native Prismfall v2 Grand Architecture Standard (ZERO automated outdoor depthkit.py cast-shadow strips!):
  - 884 Sovereign's Ascent 1F (46x42, TS 57 PF Rejuv Cave `cvS`, :CAVE, biome: interior)
      * Multi-tier Victory Road mountain cavern with subterranean `Cave Pool` river & cascading waterfalls
        (`fw_fall`), twin weathered timber bridges, high one-way jump ledges (`Sl_*`), optional secret NW
        crystal item alcove, Ace Trainer & Veteran gauntlet (`WARDGUARD Aldous`, `COOLTRAINER_F Isolde`,
        `WYRM_RIDER Tova`, `FOREMAN Dunmore`), Wayfarer Healing Brazier, clean interior wall-base AO!
      * South Exit <-> 890 Pilgrim's Rest; North Staircase <-> 885 Sovereign's Ascent 2F.
  - 885 Sovereign's Ascent 2F (44x38, TS 57 PF Rejuv Cave `cvL`, :CAVE, biome: interior)
      * Luminous upper prism-veined cavern with glowing crystal seams (`cr_blue/purple/teal/pink/yellow_t`,
        `cv_xblue2/xrose2/xsea2`), abyssal `PIT` chasms spanned by switchback timber & iron-grate bridges,
        interactive **Prism Resonance Switch Shortcut Gates** (YAML condition key `'self'`, NOT `'self_switch'`!
        Proved via dual-state BFS!), side **Bleed Veil Shimmer Archway** <-> 888 The Glassfall Scar,
        Summit Staircase <-> 886 Sovereign's Ascent Summit, Down-Stairs <-> 884!
  - 886 Sovereign's Ascent Summit (36x34, TS 55 PF Rejuv City, :MOUNTAIN, biome: city, rubric: true)
      * Sweeping caldera-rim mountain summit overlooking Crownhaven's curtain walls: 5-row cliffs
        (`lmw5_sa` & `shs5_sa`, ZERO outdoor shadow strips!), flush-embedded South Cave Mouth <-> 885,
        alpine wild-encounter grass (`SH_TALL` tag=2 triggering [886]!), final Victory Road challengers
        (`LAMP_RUNNER Tansy` Lv 88-89 & `COOLCOUPLE Hjal & Ama` Lv 82-83), **CRITICAL unobstructed walkable
        marble boulevard at `(15, 2)`** matching `480_lower_crownhaven.yaml`'s South Sovereign Gate warp
        target, North Rim Archway <-> 893 The Coronation Road!
  - 888 The Glassfall Scar (40x38, TS 55 PF Rejuv City, :BLEED, biome: city, rubric: true)
      * AF 290 Glassfall Cataclysm Bleed Zone: 5-row fractured obsidian cliffs (`cvZ5_sa` & `rw5_sa`, ZERO
        outdoor shadow strips!), shattered crater & crystal wave/spire anomalies (`gd_spire`, `gd_shard0..2`,
        `lm_bleed0..2`, `lm_veil0..2`, vitrified `pf_g_tree2_ice`), eerie Bleed wild meadow (`SH_TALL` tag=2
        triggering [888]!), Canon Ch19 AF 290 Fixed glass statues (`lm_fixed0..7`) & the **Child-Sized
        Empty Space** stand-in beat (`S643`), legendary relic spire (`SACREDASH`, `EXPERTBELT`, `DUSKSTONE`,
        hidden `ABILITYPATCH`), shimmering East Bleed return gate <-> 885!
  - 893 The Coronation Road (104x54, TS 55 PF Rejuv City, :GRAND_STAGE, biome: city, rubric: true)
      * Monumental 3-tier elevated white-marble Imperial Processional Highway (`lmw5_sa` & `rw5_sa`, ZERO
        outdoor shadow strips!): twin walk-under `gt_gate6` triumphal arches, 12 **Statues of Every Past
        Sovereign** (`lm_statue` / `mn_statue`) with unique AF 0–AF 290 inscriptions, flanking East & West
        Festival Grounds terraces with formal reflecting pools, cherry blossoms, Kingdom Pavilions, lanterns,
        bazaar stalls, cheering crowds, Festival Hopeful (`STREAMER Kiri` Lv 87-88), and the **EMPTY FINAL
        PLINTH (`mn_plinth`) at the crest with YOUR NAME already cut on the back** (`S644`)!
      * South Entry <-> 886 Sovereign's Ascent Summit; North Eighteen-Gates Approach -> 480 Lower Crownhaven
        `(45, 72)` facing north (`8`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/sovereigns_ascent.py
"""
import os
import random
import sys
from collections import deque

import numpy as np

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import lumenkit as LK  # registers lmw / cvZ / cvY / cvQ kits
from cavekit import Cave, FLOOR, TER, PIT, MASS
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK

# Read-only reuse of verified helpers (NEVER edit crownhaven_capital.py, ruin_route.py, or 480!)
import crownhaven_capital as CC
import ruin_route as RR
import pilgrim_approach as PA

TID_CITY = 55
TID_CAVE = 57

# Town map coordinates (design/maps.json)
POS_884 = [0, 16, 10]
POS_885 = [0, 16, 10]
POS_886 = [0, 16, 10]
POS_888 = [0, 13, 8]
POS_893 = [0, 15, 10]

# Free Batch 5D Local Switches (641..649 — 100% collision-free repo-wide!)
S_885_GATE_W = 641        # 885 West Prism Switch opens West Shortcut Barrier
S_885_GATE_E = 642        # 885 East Prism Switch opens East Shortcut Barrier
S_888_CHILD_SPACE = 643   # 888 Glassfall Scar child-sized empty space stand-in beat & relic
S_893_PLINTH_BACK = 644   # 893 Coronation Road empty plinth back-inscription discovered!

# Register 5-row Alpine, Imperial Marble & Fractured Obsidian Cliff Kits (GEOMETRY ONLY — ZERO outdoor shadows!)
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_sa')
_rw5['vines'] = None
_shs5 = DK.extend_cliff_rows('shs', total_rows=5, register_as='shs5_sa')
_shs5['vines'] = None
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_sa')
DK.extend_cliff_rows('cvZ', total_rows=5, register_as='cvZ5_sa')

# Resolved TS 57 tile IDs for dynamic Prism Switch & Shortcut Gate events on Map 885
T57_LEVER_L = int(RC.resolve(np.array([[[P1('cv_lever_l')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])
T57_LEVER_R = int(RC.resolve(np.array([[[P1('cv_lever_r')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])
T57_GATE_SHUT = int(RC.resolve(np.array([[[P1('cv_gate_shut')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])
T57_GATE_OPEN = int(RC.resolve(np.array([[[P1('cv_gate_open')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])


# =================================================================================================
# Shared Cave & Verification Helpers (Directional BFS with One-Way Ledges + Prism Gate Proofs)
# =================================================================================================
def _cave_stamp_over(m, name, x, y, top_rows=1, allow_pit=False):
    """Queue a stamp onto Cave.over (layer 1/2 split so tops overhang cleanly without overwriting L0)."""
    st = STAMPS[name]
    ly = st['layers']
    h, w = len(ly[0]), len(ly[0][0])
    for dy in range(h):
        for dx in range(w):
            xx, yy = x + dx, y + dy
            if not (0 <= xx < m.W and 0 <= yy < m.H):
                continue
            if not allow_pit and m.ht[yy, xx] == PIT:
                continue
            for sz in (1, 2):
                t = int(ly[sz][dy][dx])
                if t:
                    tz = 2 if (dy < top_rows or sz == 2) else 1
                    m.over.append((tz, xx, yy, t))
            if ly[1][dy][dx] or ly[2][dy][dx]:
                m.taken[yy, xx] = True


def _cave_bridge_v(m, x0, x1, y0, y1, style='timber'):
    """Paint a walkable vertical bridge spanning water/chasm across y0..y1 in a Cave."""
    t0 = P1('lm_grate') if style == 'grate' else P1('fw_bridge_m0')
    t1 = P1('lm_grate') if style == 'grate' else P1('fw_bridge_m1')
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            m.L[0, y, x] = t0 if (x + y) % 2 == 0 else t1
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = '.'
            m.ht[y, x] = max(FLOOR, int(m.ht[y, x]))


def _cave_bridge_h(m, x0, x1, y0, y1, style='timber'):
    """Paint a walkable horizontal bridge spanning water/chasm across x0..x1 in a Cave."""
    if style == 'grate':
        tn = tm = ts_ = P1('lm_grate')
    else:
        tn, tm, ts_ = P1('fw_bridge_n0'), P1('fw_bridge_m0'), P1('fw_bridge_s0')
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            t = tn if y == y0 else (ts_ if y == y1 else tm)
            m.L[0, y, x] = t
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = '.'
            m.ht[y, x] = max(FLOOR, int(m.ht[y, x]))


def _heal_brazier_ev(name, at, desc):
    sc = (
        f'if pbConfirmMessage(_INTL("{desc}\\nRest your Pokémon by its warm light?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Warmth surges through your team. Your Pokémon are completely restored!"))\n'
        'end'
    )
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{'trigger': 'action', 'commands': [{'script': sc}]}],
    }


def _cave_dir_bfs(Lr, tid, events, start, extra_blocked=()):
    """Directional 4-bit BFS honoring one-way south jump ledges (terrain_tag==1 or passage bits)."""
    import build as B
    ts = R.tilesets()[tid]
    H, W = Lr.shape[1:]
    solid_ev = set(extra_blocked)
    for e in events:
        et = e.get('type')
        if et in ('npc', 'trainer', 'mart', 'rock_smash'):
            solid_ev.add(tuple(e['at']))
        elif et == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            g0 = pg0.get('graphic') or {}
            if not pg0.get('through') and (
                g0.get('sprite')
                or (g0.get('tile') and (ts['passages'][g0['tile']] & 0x0f) == 0x0f)
            ):
                solid_ev.add(tuple(e['at']))

    def cell_ok(x, y):
        return 0 <= x < W and 0 <= y < H and (x, y) not in solid_ev and B.cell_passable(Lr, ts, x, y)

    def edge_ok(x, y, d):
        bit = 1 << (d // 2 - 1)
        for z in (2, 1, 0):
            t = int(Lr[z, y, x])
            if t == 0:
                continue
            tag = ts['terrain_tags'][t] if t < len(ts['terrain_tags']) else 0
            if tag in (13, 15):
                continue
            if ts['passages'][t] & bit:
                return False
            if ts['priorities'][t] == 0:
                return True
        return True

    def is_south_ledge(x, y):
        for z in (2, 1, 0):
            t = int(Lr[z, y, x])
            if t > 0 and ts['terrain_tags'][t] == 1:
                return True
        return False

    assert cell_ok(start[0], start[1]), f'Cave BFS start {start} is blocked!'
    vis = {start}
    q = deque([start])
    while q:
        cx, cy = q.popleft()
        for dx, dy, d in ((0, 1, 2), (0, -1, 8), (1, 0, 6), (-1, 0, 4)):
            nx, ny = cx + dx, cy + dy
            if not (0 <= nx < W and 0 <= ny < H):
                continue
            # One-way south jump over a south ledge (tag==1) lands at (cx, cy+2)
            if d == 2 and is_south_ledge(nx, ny):
                jx, jy = cx, cy + 2
                if cell_ok(jx, jy) and (jx, jy) not in vis:
                    vis.add((jx, jy))
                    q.append((jx, jy))
                continue
            if (nx, ny) not in vis and cell_ok(nx, ny) and edge_ok(cx, cy, d) and edge_ok(nx, ny, 10 - d):
                vis.add((nx, ny))
                q.append((nx, ny))
    return vis


def _prism_switch_event(name, at, sw_id, gate_desc):
    """Interactive Prism Resonance Switch using YAML condition key `'self'` (NOT `'self_switch'`!)."""
    sc_off = (
        'pbSEPlay("Switch", 85, 110)\n'
        'pbSEPlay("Ring Glass Harmonic", 80, 115)\n'
        f'$game_switches[{sw_id}] = true\n'
        '$game_self_switches[[@map_id, @event_id, "A"]] = true\n'
        '$game_map.need_refresh = true\n'
        f'pbMessage(_INTL("The prism lever clicks home! Across the upper cavern, {gate_desc} slides open!"))'
    )
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [
            {
                'graphic': {'tile': T57_LEVER_L},
                'trigger': 'action',
                'through': False,
                'commands': [{'script': sc_off}],
            },
            {
                'cond': {'self': 'A'},
                'graphic': {'tile': T57_LEVER_R},
                'trigger': 'action',
                'through': False,
                'commands': [f'PRISM RESONANCE LEVER — Already active ({gate_desc} is open).'],
            },
        ],
    }


def _prism_barrier_event(name, at, sw_id, hint_text):
    """Retractable Prism Shortcut Barrier controlled by sw_id (`cv_gate_shut` -> `cv_gate_open`)."""
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [
            {
                'graphic': {'tile': T57_GATE_SHUT},
                'trigger': 'action',
                'through': False,
                'commands': [hint_text],
            },
            {
                'cond': {'switch': sw_id},
                'graphic': {'tile': T57_GATE_OPEN},
                'trigger': 'action',
                'through': True,
                'commands': [],
            },
        ],
    }


# =================================================================================================
# 5. MAP 884 — SOVEREIGN'S ASCENT 1F (46x42, TS 57 PF Rejuv Cave cvS, :CAVE, biome: interior)
# =================================================================================================
def build_884():
    W, H = 46, 42
    m = Cave(W, H, 'S', seed=88411, pool='Cave Pool', tid=TID_CAVE)
    m.STAIRS = (P1('S_stairl'), P1('S_stairm'), P1('S_stairr'))
    m.kit = {MASS: 'cvS', TER: 'cvS', FLOOR: 'cvS', 'default': 'cvS'}

    # ---- 1. Sculpt Dramatic Multi-Tier Mountain Cavern (FLOOR=1, TER=2, MASS=6) ----
    # South Entry Foyer from 890 Pilgrim's Rest (FLOOR): x=17..29, y=31..40 -> walkable y=34..40!
    m.box(17, 31, 29, 40, FLOOR, '.')
    # Lower Riverbank Galleries (FLOOR): x=6..40, y=26..34
    m.box(6, 26, 40, 34, FLOOR, '.')

    # Subterranean Mountain River cutting East-West (y=22..26, x=4..42, water 'w'!) + twin cliffside plunge bays!
    m.box(4, 22, 42, 26, FLOOR, 'w')
    m.box(16, 20, 19, 22, FLOOR, 'w')
    m.box(26, 20, 29, 22, FLOOR, 'w')

    # Mid North-Bank Landing Galleries across the River (FLOOR): x=6..40, y=15..21 (carved around plunge bays!)
    m.box(6, 15, 15, 21, FLOOR, '.')
    m.box(20, 15, 25, 21, FLOOR, '.')
    m.box(30, 15, 40, 21, FLOOR, '.')
    m.box(16, 15, 19, 19, FLOOR, '.')
    m.box(26, 15, 29, 19, FLOOR, '.')

    # West Elevated Cave Terrace (TER): x=5..19, y=5..15 (stairs up on west x=7..9, jump ledge down at x=12..15!)
    m.box(5, 5, 19, 15, TER, '.')
    # Secret NW Crystal Alcove carved off the West Terrace (TER): x=3..7, y=4..9
    m.box(3, 4, 7, 9, TER, '.')

    # East Elevated Cave Terrace (TER): x=27..41, y=5..15 (stairs up on east x=37..39, jump ledge down at x=31..34!)
    m.box(27, 5, 41, 15, TER, '.')

    # Central North Ascent Staircase Chamber (TER): x=18..28, y=3..13 -> stairs down to mid gallery + exit to 885!
    m.box(18, 3, 28, 13, TER, '.')

    # Natural organic rock pillar islands inside the cavern for Victory Road sightline drama
    m.mass_at([(x, y) for y in range(28, 31) for x in range(15, 18)])
    m.mass_at([(x, y) for y in range(28, 31) for x in range(29, 32)])

    # Wide Carved Stone Staircases linking FLOOR <-> TER
    m.stairs(7, 15, w=3, n=3, c='.')    # West Terrace Ascent Stair (x=7..9, y=15..17)
    m.stairs(37, 15, w=3, n=3, c='.')   # East Terrace Ascent Stair (x=37..39, y=15..17)
    m.stairs(22, 13, w=3, n=3, c='.')   # Central Crown Stair descending from Ascent Chamber (x=22..24, y=13..15)

    # Classic Victory Road One-Way South Jump Ledges on the Upper Terraces!
    m.ledge(12, 15, 19)    # West bank jump shortcut over terraced shelf
    m.ledge(31, 34, 19)    # East bank jump shortcut over terraced shelf

    m.tidy(passes=2)
    m.paint()

    # ---- 2. Twin Subterranean Timber Bridges, Cascading Waterfalls & Glowing Crystal Seams ----
    _cave_bridge_v(m, 10, 12, 22, 26, style='timber')   # West Main Crossing Bridge
    _cave_bridge_v(m, 34, 36, 22, 26, style='timber')   # East Shortcut Crossing Bridge

    # Paint crisp flagstone stairhead & entry runner (clear L1 floorpatch for razor-crisp edges!)
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(5, 10):
        for x in range(21, 26):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2]
                m.L[1, y, x] = 0
    for y in range(36, 40):
        for x in range(21, 26):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2]
                m.L[1, y, x] = 0

    # Twin Cascading Cavern Waterfalls pouring straight out of the TER cliff face into the recessed plunge pools!
    _cave_stamp_over(m, 'fw_fall', 16, 16, top_rows=1)
    _cave_stamp_over(m, 'fw_fall', 26, 16, top_rows=1)

    # Glowing Braziers, Crystal Seams & Ancient Accord Pillars lining Sovereign's Ascent!
    for bx, by in (
        (20, 36), (26, 36),         # Entry Foyer Braziers (West brazier is interactive Healing Brazier!)
        (9, 27), (13, 27), (33, 27), (37, 27),  # Bridgehead Braziers
        (20, 6), (26, 6),           # Ascent Staircase Braziers
        (6, 9), (40, 9),            # West & East Terrace Beacons
    ):
        _cave_stamp_over(m, 'fw_brazier', bx, by, top_rows=1)

    for nm, cx, cy in (
        ('cv_xblue2', 4, 6), ('cv_xblue2', 14, 8), ('cv_xsea2', 18, 28), ('cv_xsea2', 28, 28),
        ('cv_xblue2', 32, 8), ('cv_xrose2', 39, 10), ('cv_xsea2', 7, 32), ('cv_xblue2', 39, 32),
        ('nr_col', 19, 8), ('nr_col', 27, 8), ('nr_colfall', 16, 32), ('nr_colfall', 30, 32),
    ):
        _cave_stamp_over(m, nm, cx, cy, top_rows=1)

    # Apply queued overlays
    for z, x, y, t in m.over:
        if 0 <= x < W and 0 <= y < H:
            m.L[z, y, x] = t

    m.dress(n=7, seed=884)
    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    RR._apply_interior_wall_ao(
        Lr, TID_CAVE,
        skip_pts=[(22, 39), (23, 39), (24, 39), (23, 37), (22, 5), (23, 5), (24, 5), (23, 7)],
    )

    # ---- 3. Events: Warps, Ace Trainer & Veteran Gauntlet, Healing Brazier & Items ----
    E = []
    # South Exit -> 890 Pilgrim's Rest (24, 6) facing down
    for idx, ex in enumerate((22, 23, 24)):
        E.append({
            'type': 'warp', 'name': f'To Pilgrims Rest {idx + 1}', 'at': [ex, 39],
            'to': {'map': 890, 'x': 24, 'y': 6, 'dir': 'down'}, 'se': 'Door exit',
        })

    # North Upper Staircase -> 885 Sovereign's Ascent 2F (22, 33) facing up!
    for idx, ex in enumerate((22, 23, 24)):
        E.append({
            'type': 'warp', 'name': f'To Sovereigns Ascent 2F {idx + 1}', 'at': [ex, 5],
            'to': {'map': 885, 'x': 22, 'y': 33, 'dir': 'up'}, 'se': 'Door enter',
        })

    # Wayfarer Healing Brazier at Entry Foyer (`(20, 37)` solid base of brazier at (20, 36..37)!)
    E.append(_heal_brazier_ev(
        'Ascent 1F Wayfarer Brazier', (20, 37),
        "A bronze Wardguard brazier burns steadily beside the cavern mouth.",
    ))

    # Wardguard Escort Sergeant (Canon Ch19 forty-third step remark!)
    E.append(CC._make_npc('Wardguard Escort', (25, 35), 'trainer_WARDGUARD', 'left', [
        "Wardguard Escort: Welcome to Sovereign's Ascent, eighteen-badge Challenger!",
        "Wardguard Escort: Cross either bridge over the subterranean stream and take the stone stairs to the upper gallery. Watch your step on the loose forty-third tread!",
    ]))

    # Ace Trainer & Veteran Gauntlet (4 PBS-verified Lv 80-90 Trainers!)
    E.append(PA._trainer_event(
        (11, 29), 'COOLTRAINER_F', 'Isolde', 'right',
        "Ace Trainer Isolde: Only the finest teams survive the lower river crossings of Sovereign's Ascent! Show me your form!",
        "Ace Trainer Isolde: Razor-sharp! Cross the west bridge with pride.",
        sight=3, field='CAVE', sprite='trainer_COOLTRAINER_F',
    ))
    E.append(PA._trainer_event(
        (35, 29), 'WYRM_RIDER', 'Tova', 'left',
        "Veteran Tova: Ashkaar's riders train their dragons in these echoing caves — let's test your footing on cavern stone!",
        "Veteran Tova: Steady as bedrock! Take the east bridge north.",
        sight=3, field='CAVE', sprite='trainer_WYRM_RIDER',
    ))
    E.append(PA._trainer_event(
        (14, 11), 'FOREMAN', 'Dunmore', 'down',
        "Veteran Dunmore: These galleries were carved straight through the Crownwall's root! Think your Steel defenses can match mine?",
        "Veteran Dunmore: Crushed clean through! The upper stairs are ahead.",
        sight=3, field='CAVE', sprite='trainer_BLACKBELT',
    ))
    E.append(PA._trainer_event(
        (23, 10), 'WARDGUARD', 'Aldous', 'down',
        "Wardguard Veteran Aldous: Before you climb to the upper prism veins, prove your eighteen Seals against Crownhaven's own Wardguard!",
        "Wardguard Veteran Aldous: Magnificent! Climb on to the upper gallery!",
        sight=3, field='CAVE', sprite='trainer_WARDGUARD',
    ))

    # Items (including Secret NW Crystal Alcove!)
    E.append(CC._visible_item((5, 8), 'CHOICEBAND', 'Item Choice Band'))          # Secret NW Crystal Alcove!
    E.append(CC._visible_item((39, 12), 'MAXREVIVE', 'Item Max Revive'))          # East Upper Terrace!
    E.append(CC._visible_item((7, 30), 'FULLRESTORE', 'Item Full Restore'))       # SW Riverbank nook!
    E.append(CC._hidden_item((38, 30), 'BIGNUGGET', 'Hidden Big Nugget'))
    E.append(CC._hidden_item((12, 9), 'PPUP', 'Hidden PP Up'))

    CC._seal_cells(Lr, TID_CAVE, [(20, 37)])
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E], "Map 884 Sovereign's Ascent 1F")

    vis = _cave_dir_bfs(Lr, TID_CAVE, E, start=(23, 37))
    for pt in [(23, 37), (23, 39), (23, 5), (23, 7), (11, 24), (35, 24), (5, 8), (39, 12), (20, 38)]:
        assert pt in vis, f'884 required point {pt} UNREACHABLE in directional BFS!'
    CC._check_ruby_syntax(E, "884 Sovereign's Ascent 1F")
    print(f"  [STRICT OK] 884 Sovereign's Ascent 1F (46x42, TS 57 :CAVE): vis={len(vis)}, 0 passguard, 0 ruby errors")

    spec = {
        'id': 884,
        'name': "Sovereign's Ascent 1F",
        'bgm': 'Cave',
        'field': 'CAVE',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': ''},
        'tone': [-14, -10, -2, 6],
        'fog': {'name': 'prismfall_cave', 'opacity': 40, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'Name': "Sovereign's Ascent 1F",
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': POS_884,
            'BattleBack': 'cave1',
        },
        'biome': 'interior',
        'tileset': TID_CAVE,
        'events': E,
    }
    CC._write_spec(884, Lr, spec, '884_sovereigns_ascent_1f.yaml',
                   "# GENERATED by mapgen/layouts/sovereigns_ascent.py (Act V Batch 5D): 884 Sovereign's Ascent 1F (46x42, TS 57, :CAVE).\n")
    return Lr


# =================================================================================================
# 6. MAP 885 — SOVEREIGN'S ASCENT 2F (44x38, TS 57 PF Rejuv Cave cvL, :CAVE, biome: interior)
#    Glowing Crystal Seams + Switchback Chasm Bridges + Prism Switch Shortcut Gates ('self': 'A'!)
#    + Side Bleed Veil Shimmer Archway -> 888 + Summit Staircase -> 886 + Down-Stairs -> 884!
# =================================================================================================
def build_885():
    W, H = 44, 38
    m = Cave(W, H, 'L', seed=88519, pool='Cave Pool', tid=TID_CAVE)
    m.STAIRS = (P1('L_stairl'), P1('L_stairm'), P1('L_stairr'))
    m.kit = {MASS: 'cvL', TER: 'cvL', FLOOR: 'cvL', 'default': 'cvL'}

    # ---- 1. Sculpt Luminous Upper Prism-Vein Cavern with Twin Abyssal Chasms & Switchbacks ----
    # South Arrival Gallery from 884 (FLOOR): x=16..28, y=28..36 -> walkable y=31..36!
    m.box(16, 28, 28, 36, FLOOR, '.')

    # Twin Flanking Abyssal Chasm Trenches (PIT) creating dramatic Victory Road bridge crossings!
    m.box(13, 12, 17, 29, PIT, 'p')   # West Prism Chasm
    m.box(27, 12, 31, 29, PIT, 'p')   # East Prism Chasm

    # West Switchback Crystal Gallery & Bleed Veil Rift Alcove (FLOOR): x=3..12, y=12..30
    m.box(3, 12, 12, 30, FLOOR, '.')
    # East Switchback Crystal Gallery (FLOOR): x=32..40, y=12..30
    m.box(32, 12, 40, 30, FLOOR, '.')

    # Central Express Causeway Island (FLOOR, gated by Prism Shortcut Barriers S641 & S642!): x=18..26, y=14..28
    m.box(18, 14, 26, 28, FLOOR, '.')

    # Upper North Prism Sanctum & Summit Staircase Terrace (TER): x=9..35, y=3..13 -> walkable y=6..12!
    m.box(9, 3, 35, 13, TER, '.')

    # Wide Limestone Staircases linking West & East Galleries + Central Causeway to Upper North Terrace (TER)
    m.stairs(9, 13, w=3, n=3, c='.')    # West Switchback Ascent Stair (x=9..11, y=13..15)
    m.stairs(33, 13, w=3, n=3, c='.')   # East Switchback Ascent Stair (x=33..35, y=13..15)
    m.stairs(21, 13, w=3, n=3, c='.')   # Central Express Shortcut Stair (x=21..23, y=13..15)

    m.tidy(passes=2)
    m.paint()

    # ---- 2. Switchback Bridges Crossing the Prism Chasms ----
    # South Chasm Crossings (from South Entry -> West & East Galleries, always open!)
    _cave_bridge_h(m, 12, 18, 28, 30, style='timber')   # SW Main Bridge -> West Gallery
    _cave_bridge_h(m, 26, 32, 28, 30, style='timber')   # SE Main Bridge -> East Gallery
    # Mid-Cavern Prism Iron-Grate Shortcut Bridges (leading onto the Central Express Island!)
    _cave_bridge_h(m, 12, 18, 20, 22, style='grate')    # West-to-Center Prism Grate Bridge (guarded by S641 gate!)
    _cave_bridge_h(m, 26, 32, 20, 22, style='grate')    # East-to-Center Prism Grate Bridge (guarded by S642 gate!)

    # Seal the direct South->Center throat (y=27, x=18..26) with rock pillars except 1-tile center grate?
    # Better: keep Central Island connected via West (x=18, y=21) & East (x=26, y=21) grates, and drop a narrow chasm strip
    # at y=27 across x=18..26 so the player climbs the West/East switchbacks first and unlocks the central shortcut!
    # Wait: even cleaner — let the south-central gap stay open up to (21..23, 27) and put the two Prism Shortcut Gates right on
    # the twin iron-grate bridges at (15, 21) & (29, 21) (with bridge rails flanking y=20 & y=22 so it's a crisp 1-tile shortcut choke!),
    # OR let's keep all 3 bridge lanes wide open and put the Prism Shortcut Gate at the north stairhead (21..23, 16) while
    # the West (9..11) & East (33..35) switchbacks ALWAYS reach the Upper North Terrace!
    # YES!! Putting the retractable Prism Shortcut Gates across the Central Express Causeway at y=24 (x=21..23)
    # with stone pillars framing x=18..20 and x=24..26 makes the West & East switchbacks 100% open to the Summit AND
    # lets flipping EITHER West or East Prism Switch open the Central Express Highway!

    # Frame the Central Express Choke at y=24 with glowing crystal clusters on x=18..20 & x=24..26
    for cx in (18, 19, 20, 24, 25, 26):
        _cave_stamp_over(m, 'cr_blue_c' if cx < 22 else 'cr_purple_c', cx, 24, top_rows=0)

    # Crisp Marble Stairheads (South Down-Stairs & North Summit Stairs — clear L1 floorpatch!)
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in (5, 6, 7, 33, 34, 35):
        for x in (20, 21, 22, 23, 24):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2]
                m.L[1, y, x] = 0

    # Glowing Spectrum Crystal Seams lighting the entire 2F cavern!
    crystals = [
        ('cr_blue_t', 7, 25), ('cr_teal_t', 7, 17), ('cr_purple_t', 11, 8), ('cr_pink_t', 16, 7),
        ('cr_yellow_t', 28, 7), ('cr_blue_t', 33, 8), ('cr_teal_t', 37, 17), ('cr_purple_t', 37, 25),
        ('cv_xblue2', 19, 17), ('cv_xrose2', 25, 17), ('cv_xsea2', 19, 26), ('cv_xblue2', 25, 26),
        ('cr_pink_t', 13, 15), ('cr_blue_t', 16, 25), ('cr_teal_t', 28, 15), ('cr_yellow_t', 30, 25),
    ]
    for nm, cx, cy in crystals:
        _cave_stamp_over(m, nm, cx, cy, top_rows=1, allow_pit=True)

    # Side Bleed Veil Shimmer Archway on the West Wall (`x=4, y=18..20`) -> 888 The Glassfall Scar!
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    bleed_t = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2')]
    for idx, vy in enumerate((18, 19, 20)):
        m.over.append((2, 4, vy, veil_t[idx]))
        m.over.append((1, 5, vy, bleed_t[idx]))
    _cave_stamp_over(m, 'gd_shard0', 4, 16, top_rows=1)
    _cave_stamp_over(m, 'gd_shard1', 4, 21, top_rows=1)

    # Eternal Braziers framing Summit Stairs, Down-Stairs & Central Prism Rest Island!
    for bx, by in ((19, 6), (25, 6), (19, 33), (25, 33), (22, 18)):
        _cave_stamp_over(m, 'fw_brazier', bx, by, top_rows=1)

    for z, x, y, t in m.over:
        if 0 <= x < W and 0 <= y < H:
            m.L[z, y, x] = t

    m.dress(n=6, seed=885)
    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    bridge_skip_885 = [
        (x, y)
        for y in (20, 21, 22, 28, 29, 30)
        for x in list(range(12, 19)) + list(range(26, 33))
    ]
    RR._apply_interior_wall_ao(
        Lr, TID_CAVE,
        skip_pts=[(21, 35), (22, 35), (23, 35), (22, 33), (21, 5), (22, 5), (23, 5), (22, 7),
                  (4, 18), (4, 19), (4, 20), (6, 19)] + bridge_skip_885,
    )

    # ---- 3. Events: Bidirectional Warps, Prism Switch Shortcut Gates ('self': 'A'!), Trainers & Items ----
    E = []
    # Down-Stairs -> 884 Sovereign's Ascent 1F (23, 7) facing down
    for idx, ex in enumerate((21, 22, 23)):
        E.append({
            'type': 'warp', 'name': f'Down to Ascent 1F {idx + 1}', 'at': [ex, 35],
            'to': {'map': 884, 'x': 23, 'y': 7, 'dir': 'down'}, 'se': 'Door exit',
        })

    # Summit Staircase -> 886 Sovereign's Ascent Summit (18, 28) facing down!
    for idx, ex in enumerate((21, 22, 23)):
        E.append({
            'type': 'warp', 'name': f'Up to Ascent Summit {idx + 1}', 'at': [ex, 5],
            'to': {'map': 886, 'x': 18, 'y': 28, 'dir': 'down'}, 'se': 'Door enter',
        })

    # Side Bleed Veil Shimmer Archway -> 888 The Glassfall Scar (35, 19) facing left!
    for idx, vy in enumerate((18, 19, 20)):
        E.append({
            'type': 'warp', 'name': f'To Glassfall Scar {idx + 1}', 'at': [4, vy],
            'to': {'map': 888, 'x': 35, 'y': 19, 'dir': 'left'}, 'se': 'Door enter',
        })

    # Interactive Prism Resonance Switches (YAML condition key MUST be `'self'`, NOT `'self_switch'`!)
    E.append(_prism_switch_event(
        'West Prism Shortcut Lever', (10, 23), S_885_GATE_W,
        "the West Central Shortcut Barrier",
    ))
    E.append(_prism_switch_event(
        'East Prism Shortcut Lever', (34, 17), S_885_GATE_E,
        "the East Central Shortcut Barrier",
    ))

    # Retractable Prism Shortcut Barriers across the Central Express Causeway (y=24, x=21..23)
    E.append(_prism_barrier_event(
        'Prism Shortcut Gate W', (21, 24), S_885_GATE_W,
        "PRISM RESONANCE GATE — Flip the West Prism Lever across the SW switchback bridge to retract this central shortcut!",
    ))
    E.append(_prism_barrier_event(
        'Prism Shortcut Gate C', (22, 24), S_885_GATE_W,
        "PRISM RESONANCE GATE — Flip the West Prism Lever across the SW switchback bridge to retract this central shortcut!",
    ))
    E.append(_prism_barrier_event(
        'Prism Shortcut Gate E', (23, 24), S_885_GATE_E,
        "PRISM RESONANCE GATE — Flip the East Prism Lever in the East Prism Gallery to retract this shortcut!",
    ))

    # Central Wayfarer Healing Brazier (`(22, 19)` solid base of brazier at (22, 18..19))
    E.append(_heal_brazier_ev(
        'Ascent 2F Prism Brazier', (22, 19),
        "A pale prism-flame brazier hums warmly at the heart of the upper cavern.",
    ))

    # 3 PBS-Verified High-Level Victory Road Trainers (Lv 88-90!)
    E.append(PA._trainer_event(
        (9, 26), 'CANTOR', 'Anselm', 'down',
        "Choir Cantor Anselm: Hear how every crystal seam in this vault hums a quarter-tone off true? Sing back with your Pokémon!",
        "Choir Cantor Anselm: A clear, ringing chord! Walk on past the violet veil — or step inside if you dare.",
        sight=3, field='CAVE', sprite='trainer_PSYCHIC_M',
    ))
    E.append(PA._trainer_event(
        (35, 25), 'MOON_BROKER', 'Silas', 'up',
        "Veteran Silas: I've crossed seven kingdoms to climb Sovereign's Ascent — nobody takes the upper prism stairs without answering my challenge!",
        "Veteran Silas: Golden finish! The summit light is just above you.",
        sight=3, field='CAVE', sprite='trainer_GENTLEMAN',
    ))
    E.append(PA._trainer_event(
        (8, 17), 'EMBALMER', 'Thessaly', 'right',
        "Seer Thessaly: That shimmering tear on the west wall opens straight into the AF 290 Glassfall Scar. Prove your mind won't splinter before you look inside!",
        "Seer Thessaly: Unshaken... Then step gently through the Bleed Veil if you seek what survived AF 290.",
        sight=2, field='CAVE', sprite='trainer_PSYCHIC_F',
    ))

    # Items
    E.append(CC._visible_item((38, 28), 'CHOICESPECS', 'Item Choice Specs'))
    E.append(CC._visible_item((14, 10), 'ASSAULTVEST', 'Item Assault Vest'))
    E.append(CC._visible_item((30, 10), 'MAXELIXIR', 'Item Max Elixir'))
    E.append(CC._hidden_item((6, 28), 'RARECANDY', 'Hidden Rare Candy'))
    E.append(CC._hidden_item((38, 14), 'STARPIECE', 'Hidden Star Piece'))

    CC._seal_cells(Lr, TID_CAVE, [(22, 19)])
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E], "Map 885 Sovereign's Ascent 2F")

    # Independent Dual-State BFS Proof (Pre-Switches AND Post-Switches — 0 softlocks, 100% reachability!)
    vis_pre = _cave_dir_bfs(Lr, TID_CAVE, E, start=(22, 33))
    for pt in [(22, 33), (22, 35), (22, 5), (22, 7), (4, 19), (6, 19), (10, 24), (34, 18), (22, 20), (38, 28), (14, 10), (30, 10)]:
        assert pt in vis_pre, f'885 PRE-switch point {pt} UNREACHABLE!'
    # Post-switches: clear the 3 shortcut barriers from solid check and prove direct central lane (22, 24) opens!
    events_open = [e for e in E if not e['name'].startswith('Prism Shortcut Gate')]
    vis_post = _cave_dir_bfs(Lr, TID_CAVE, events_open, start=(22, 33))
    assert (21, 24) in vis_post and (22, 24) in vis_post and (23, 24) in vis_post, '885 POST-switch central shortcut blocked!'
    CC._check_ruby_syntax(E, "885 Sovereign's Ascent 2F")
    print(f"  [STRICT OK] 885 Sovereign's Ascent 2F (44x38, TS 57 :CAVE): pre={len(vis_pre)}, post={len(vis_post)}, dual-state prism proof PASS, 0 ruby errors")

    spec = {
        'id': 885,
        'name': "Sovereign's Ascent 2F",
        'bgm': 'Cave',
        'field': 'CAVE',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': ''},
        'tone': [-10, -8, 12, 8],   # Luminous cool sapphire-prism cavern light!
        'fog': {'name': 'prismfall_cave', 'opacity': 36, 'blend': 0, 'zoom': 200, 'sx': -1, 'sy': 0},
        'metadata': {
            'Name': "Sovereign's Ascent 2F",
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': POS_885,
            'BattleBack': 'cave1',
        },
        'biome': 'interior',
        'tileset': TID_CAVE,
        'events': E,
    }
    CC._write_spec(885, Lr, spec, '885_sovereigns_ascent_2f.yaml',
                   "# GENERATED by mapgen/layouts/sovereigns_ascent.py (Act V Batch 5D): 885 Sovereign's Ascent 2F (44x38, TS 57, :CAVE).\n")
    return Lr


# =================================================================================================
# 7. MAP 886 — SOVEREIGN'S ASCENT SUMMIT (36x34, TS 55 PF Rejuv City, :MOUNTAIN, ZERO outdoor shadows!)
#    CRITICAL: Tile (15, 2) MUST be unobstructed walkable road/plaza (480 South Sovereign Gate target)!
# =================================================================================================
def build_886():
    W, H = 36, 34
    r, m = PA._new_mountain_map(886, W, H, kit_map={
        1: 'shs5_sa', 2: 'lmw5_sa', 3: 'lmw5_sa', 4: 'rw5_sa', 'default': 'lmw5_sa'
    })

    # ---- 1. Sculpt 3-Tier Crown Caldera Rim Outlook ----
    m.ht[:, :] = 4  # Outer caldera crag shoulders

    # Tier 3 — North Caldera Rim Boulevard & Crownhaven Curtain-Wall Overlook (ht=3)
    # CRITICAL: x=12..20, y=0..12 has NO north cliff so (15, 2) & North Archway (13..18, 0) are 100% open marble!
    m.ht[0:13, 10:26] = 3
    m.ht[4:13, 5:31] = 3    # Sweeping East-West caldera rim overlook wings (cliff y=3..7, walkable y=8..12!)

    # Tier 2 — Central Summit Challenger Plateau & Alpine Meadow (ht=2, x=4..32, y=13..22)
    # 3->2 cliff face runs y=12..16, walkable plateau runs y=17..22!
    m.ht[13:23, 4:32] = 2

    # Tier 1 — South Cave Mouth Landing Terrace (ht=1, x=4..32, y=23..31)
    # 2->1 cliff face runs y=22..26 (pf_minemouth sits FLUSH inside y=23..25 at (17, 23)!), walkable y=27..31!
    m.ht[23:32, 4:32] = 1

    # Grand 5-Row Stone Staircases Linking All 3 Summit Tiers!
    m.stairs(15, 12, w=6, n=5, c='u')   # Central Caldera Rim Grand Staircase (Tier 2 <-> Tier 3, y=12..16)
    m.stairs(6, 22, w=4, n=5, c='u')    # West Cave Ascent Stair (Tier 1 <-> Tier 2, y=22..26)
    m.stairs(26, 22, w=4, n=5, c='u')   # East Cave Ascent Stair (Tier 1 <-> Tier 2, y=22..26)

    m.plan_cliffs(rows=5)

    E = []
    sign_bases = []

    # ---- 2. North Crownhaven Coronation Approach (100% Open at (15, 2)!) & South Cave Mouth ----
    # Twin Summit Gate Watchtowers (`gt_tower` 3x6) flanking the wide-open marble boulevard (x=13..18, y=0..11)!
    CC._place_prop(r, 'gt_tower', 10, 1, solid=True)
    CC._place_prop(r, 'gt_tower', 20, 1, solid=True)
    CC._place_prop(r, 'lm_pylon', 10, 7, solid=True)
    CC._place_prop(r, 'lm_pylon', 21, 7, solid=True)
    for bx, by in ((13, 7), (19, 7), (14, 17), (21, 17), (15, 27), (21, 27)):
        CC._place_prop(r, 'fw_brazier', bx, by, solid=True)
    CC._place_prop(r, 'lm_bannerlamp_w', 13, 10, solid=True)
    CC._place_prop(r, 'lm_bannerlamp', 19, 10, solid=True)
    CC._place_rail_row(r, 6, 14, 12)
    CC._place_rail_row(r, 21, 29, 12)

    # Flush-Embedded South Cave Mouth (`pf_minemouth` 3x3 at (17, 24) inside cliff face y=22..26 -> arch (18, 25..26) -> walks onto y=27!)
    PA._embed_minemouth(r, 17, 24)

    # Wind-sculpted Alpine Blossoms & Summit Pines
    for nm, px, py in (
        ('nt_blossom', 6, 8), ('nt_blossom', 26, 8),
        ('nt_pine_a', 4, 27), ('nt_pine_b', 29, 27),
        ('nt_boulder', 12, 28), ('nt_boulder', 23, 28),
    ):
        CC._place_prop(r, nm, px, py, solid=True)

    # Solid Summit Signposts
    CC._place_signpost(
        r, E, sign_bases, 'Summit Rim Plaque', 13, 5,
        "SOVEREIGN'S ASCENT — SUMMIT OVERLOOK.\n"
        "North Arch: The Coronation Road (893) & Crownhaven  |  South Cave Mouth: Sovereign's Ascent 2F (885).",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Cave Mouth Marker', 15, 29,
        "SOVEREIGN'S ASCENT 2F (885) — Descent back toward Pilgrim's Rest and the Glassfall Scar fracture.",
    )

    open_886 = [(x, 0) for x in range(13, 19)] + [(15, 2)]
    PA._seal_perimeter_rock(r, open_886)

    # ---- 3. Paint Value-Separated Caldera Stone, Prism Sunburst & Alpine Grass ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2'), P1('T_f3')], seed=61)
    CC._paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=62)
    CC._paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=63)
    CC._paint_tier_ground(r, 1, [P1('S_f0'), P1('S_f1'), P1('S_f2'), P1('S_f3')], seed=64)

    # Ceremonial Gold Inlay Boulevard leading straight past (15, 2) to the Coronation Road!
    CC._place_inlay_line_v(r, 13, 0, 11)
    CC._place_inlay_line_v(r, 18, 0, 11)
    CC._place_sun_mosaic(r, 15, 17)    # Summit Dueling Ring Sunburst Mosaic!
    PA._finalize_minemouth(r, 17, 24, floor_tile=P1('lm_pave0'))

    # 3 Wind-Swept Alpine Wild-Encounter Grass Patches (`SH_TALL` tag=2 triggering [886] Lv 84-88 flyers!)
    for gi, box in enumerate([
        (5, 17, 11, 21),    # West Summit Meadow
        (24, 17, 30, 21),   # East Summit Meadow
        (7, 28, 11, 30),    # SW Cave Overlook Grass
    ]):
        PA._paint_grass_patch(r, *box, seed=886 + gi)

    # ---- 4. Events: Bidirectional Warps, Final Victory Road Challengers & Items ----
    # North Rim Archway -> 893 The Coronation Road (52, 50) facing up!
    for idx, ex in enumerate(range(13, 19)):
        E.append({
            'type': 'warp', 'name': f'To Coronation Road {idx + 1}', 'at': [ex, 0],
            'to': {'map': 893, 'x': 52, 'y': 50, 'dir': 'up'}, 'se': 'Door exit',
        })

    # South Cave Mouth -> 885 Sovereign's Ascent 2F (22, 7) facing down!
    E.append({
        'type': 'warp', 'name': 'To Sovereigns Ascent 2F', 'at': [18, 25],
        'to': {'map': 885, 'x': 22, 'y': 7, 'dir': 'down'}, 'se': 'Door enter',
    })

    # Wardguard Summit Herald beside the North Archway (clear of (15, 2)!)
    E.append(CC._make_npc('Wardguard Summit Herald', (19, 3), 'trainer_WARDGUARD', 'left', [
        "Wardguard Herald: Behold Crownhaven's curtain walls across the caldera clouds! You've conquered Sovereign's Ascent!",
        "Wardguard Herald: Step north through the rim arch onto The Coronation Road (893) — every Sovereign in history walked it on foot to the Eighteen Gates.",
    ]))

    # Final Victory Road Challengers (PBS-verified Lv 82-89!)
    E.append(PA._trainer_event(
        (17, 19), 'LAMP_RUNNER', 'Tansy', 'down',
        "Final Challenger Tansy: One last test beneath the open sky! Nobody sets foot on the Coronation Road until they best the Summit Champion!",
        "Final Challenger Tansy: Breathtaking! Walk north — Crownhaven is waiting for you!",
        sight=3, field='MOUNTAIN', sprite='trainer_COOLTRAINER_F',
    ))
    E.append(PA._trainer_event(
        (25, 10), 'COOLCOUPLE', 'Hjal & Ama', 'left',
        "Riders Hjal & Ama: We flew ahead from Wyrmrest just to greet the eighteen-seal challenger at the summit! Care for a sky-high exhibition?",
        "Riders Hjal & Ama: Lady Sigrun was right about you! See you at the Festival stands!",
        sight=2, field='MOUNTAIN', sprite='trainer_COOLTRAINER_M',
    ))

    # Summit Collectibles
    E.append(CC._visible_item((9, 10), 'LEFTOVERS', 'Item Leftovers'))
    E.append(CC._visible_item((28, 29), 'FOCUSSASH', 'Item Focus Sash'))
    E.append(CC._hidden_item((29, 10), 'SACREDASH', 'Hidden Sacred Ash'))

    # ---- 5. Rubric Dressing (ZERO outdoor shadows!) & Strict Verification ----
    keep_886 = [tuple(e['at']) for e in E] + [
        (15, 2), (15, 1), (15, 3), (16, 2), (18, 25), (18, 26), (18, 27), (18, 28),
    ]
    PA._dress_mountain_rubric(r, seed=886, hidden_pts=[(29, 10)], exclude_pts=keep_886, max_ht=5)

    # Guarantee CRITICAL (15, 2) & cave threshold (18, 27..28) are 100% spotless marble!
    for cx, cy in ((15, 2), (15, 1), (16, 2), (18, 27), (18, 28)):
        m.L[0, cy, cx] = P1('lm_plaza0')
        m.L[1, cy, cx] = 0
        m.L[2, cy, cx] = 0

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    CC._seal_cells(Lr, TID_CITY, sign_bases + r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E] + [(15, 2), (18, 28)], "Map 886 Sovereign's Ascent Summit")

    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(15, 2), label="886 Sovereign's Ascent Summit (36x34 Caldera Rim)",
        check_rubric=True, outdoor=True,
        must_be_clear=[(15, 2), (15, 0), (18, 25), (18, 26), (18, 27), (18, 28), (17, 15)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 886,
        'name': "Sovereign's Ascent Summit",
        'bgm': 'Ingido Plateau',
        'field': 'MOUNTAIN',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [8, 6, 4, 0],   # Crisp high-altitude sunlit cloud-rim glow!
        'metadata': {
            'Name': "Sovereign's Ascent Summit",
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': POS_886,
            'BattleBack': 'mountain',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    CC._write_spec(886, Lr, spec, '886_sovereigns_ascent_summit.yaml',
                   "# GENERATED by mapgen/layouts/sovereigns_ascent.py (Act V Batch 5D): 886 Sovereign's Ascent Summit (36x34, TS 55, :MOUNTAIN).\n")
    return Lr


# =================================================================================================
# 8. MAP 888 — THE GLASSFALL SCAR (40x38, TS 55 PF Rejuv City, :BLEED, ZERO outdoor shadows!)
#    AF 290 Glassfall Cataclysm Crater: Fractured Obsidian Cliffs, Crystal Spire Anomalies,
#    Bleed Wild Meadow (`SH_TALL` tag=2), AF 290 Fixed Glass Statues (`lm_fixed0..7`) &
#    The Child-Sized Empty Space (`S643`) + Legendary Relic Alcove!
# =================================================================================================
def build_888():
    W, H = 40, 38
    r, m = PA._new_mountain_map(888, W, H, kit_map={
        1: 'shs5_sa', 2: 'rw5_sa', 3: 'rw5_sa', 4: 'rw5_sa', 'default': 'rw5_sa'
    })

    # ---- 1. Sculpt Shattered AF 290 Glassfall Crater Basin ----
    m.ht[:, :] = 4  # Jagged outer obsidian-glass crater rim

    # Tier 2 — Outer Shattered Old-Street Ring & West Relic Spire Terrace (ht=2, x=4..36, y=5..34)
    # 4->2 cliff face runs y=4..8, walkable upper ring starts at y=9!
    m.ht[5:35, 4:36] = 2
    # East Bleed Veil Return Corridor (ht=2, x=35..40, y=14..24 -> cliff y=13..17, walkable y=18..23!)
    m.ht[14:25, 34:40] = 2

    # Tier 1 — Central Shattered Glass Crater Floor ("Where the Light Caught Them", ht=1, x=11..29, y=14..27)
    # 2->1 cliff face runs y=13..17, walkable crater floor runs y=18..27!
    m.ht[14:28, 11:30] = 1

    # North Crater Descent Stair descending from the Old-Street Ring into the Crater Heart!
    m.stairs(18, 13, w=4, n=5, c='u')   # North Crater Descent Stair (x=18..21, y=13..17)

    # Tier 1 South Ring connects seamlessly with the Crater Heart, with SW & SE 5-row stairs climbing back to Tier 2!
    m.ht[28:35, 5:35] = 1
    m.stairs(7, 27, w=4, n=5, c='u')    # SW Shattered Street Stair (Tier 1 <-> Tier 2, x=7..10, y=27..31)
    m.stairs(29, 27, w=4, n=5, c='u')   # SE Shattered Street Stair (Tier 1 <-> Tier 2, x=29..32, y=27..31)

    m.plan_cliffs(rows=5)

    E = []
    sign_bases = []
    fixed_bases = []

    # ---- 2. Shattered Glass Spires, Vitrified Trees, Ruined Columns & AF 290 Fixed Statues ----
    # West Shattered Relic Spire (Tier 2 NW Terrace): `lm_core` + `lm_cradle_cracked` + twin `gd_spire`!
    CC._place_prop(r, 'lm_core', 6, 9, solid=True)
    CC._place_prop(r, 'lm_cradle_cracked', 5, 14, solid=True)
    CC._place_prop(r, 'gd_spire', 9, 10, solid=True)
    CC._place_prop(r, 'gd_spire', 30, 9, solid=True)
    CC._place_prop(r, 'gd_spire', 32, 22, solid=True)
    CC._place_prop(r, 'gd_spire', 6, 22, solid=True)

    # Petrified Vitrified Glass Trees (`pf_g_tree2_ice` 4x6) & Broken Old-Arena Columns (`nr_ruin`, `nr_colfall`)
    for nm, px, py in (
        ('pf_g_tree2_ice', 13, 7), ('pf_g_tree2_ice', 24, 7),
        ('nr_ruin', 14, 29), ('nr_ruin', 24, 29),
        ('nr_colfall', 9, 19), ('nr_colfall', 29, 14),
        ('cr_purple_t', 13, 19), ('cr_pink_t', 26, 19), ('cr_blue_t', 15, 25), ('cr_teal_t', 24, 25),
        ('gd_shard0', 36, 16), ('gd_shard1', 36, 21), ('gd_shard0', 16, 18), ('gd_shard1', 22, 18),
    ):
        CC._place_prop(r, nm, px, py, solid=True)

    # ALL EIGHT CANON AF 290 GLASSFALL FIXED STATUES (`lm_fixed0..7`, standing where the light caught them!)
    # Arranged solemnly around the crater floor with the CHILD-SIZED EMPTY SPACE at (19, 21)!
    fixed_placements = [
        ('lm_fixed0', 17, 20, "A man turned to pale glass, hand frozen half-lifting his hat from his brow."),
        ('lm_fixed1', 21, 20, "A woman in glass holding out an open hand — reaching for a child who isn't there."),
        ('lm_fixed2', 15, 22, "A Choir cantor frozen mid-note at the edge of a shattered stand. She isn't Ines. Ines got out."),
        ('lm_fixed3', 23, 22, "A Festival usher frozen clutching a sheaf of AF 290 programmes."),
        ('lm_fixed4', 18, 24, "A courier mid-stride, coat blown back by a wind that stopped ten years ago."),
        ('lm_fixed5', 21, 24, "Two onlookers turned toward the sky, eyes reflecting light that is already gone."),
        ('lm_fixed6', 13, 23, "A baker from the Market Ring, basket of warm rolls crystallized in clear violet glass."),
        ('lm_fixed7', 26, 23, "An Accord herald lowering a trumpet whose last note still vibrates faintly in the Bleed."),
    ]
    for nm, fx, fy, line in fixed_placements:
        CC._place_prop(r, nm, fx, fy, solid=True)
        fixed_bases.append((fx, fy + 1))
        E.append(CC._sign(f'Glassfall Fixed ({fx},{fy + 1})', (fx, fy + 1), f'AF 290 FIXED — {line}'))

    # Solid Crater Lore Marker
    CC._place_signpost(
        r, E, sign_bases, 'Glassfall Scar Plaque', 33, 18,
        "THE GLASSFALL SCAR (AF 290) — Roped off for ten years beneath the arena's shadow.\n"
        "Here all eighteen Imprints bleed together in quiet glass. East Veil: Return to Sovereign's Ascent 2F (885).",
    )

    # ---- 3. Paint Dark Basalt & Smooth Obsidian Crater Ground, Bleed Fissures & Wild Bleed Meadow ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('S_m2a'), P1('S_m3a'), P1('lm_void0'), P1('lm_void1')], seed=81)
    CC._paint_tier_ground(r, 2, [P1('S_f0'), P1('S_f1'), P1('S_f2'), P1('S_f3')], seed=82)
    CC._paint_tier_ground(r, 1, [P1('T_f0'), P1('T_f1'), P1('T_f2'), P1('T_f3')], seed=83)

    # Clean pale Crownstone tile right at THE CHILD-SIZED EMPTY SPACE (19, 21)!
    m.L[0, 21, 19] = P1('lm_plaza0')
    m.L[1, 21, 19] = 0
    m.L[2, 21, 19] = P1('lm_veil1')   # Soft luminous shimmer marking the child-sized space!

    # Shattered Bleed Fissures (`lm_bleed0..2`, `gd_crack0..1`) & East Shimmering Return Gate (`lm_veil0..2`)
    bleed_t = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2')]
    crack_t = [P1('gd_crack0'), P1('gd_crack1')]
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for idx, (bx, by) in enumerate([
        (14, 19), (25, 19), (16, 25), (23, 25), (12, 23), (27, 23),
        (19, 10), (20, 10), (8, 16), (31, 16), (17, 32), (22, 32),
    ]):
        if not m.cliff[by, bx] and not m.taken[by, bx]:
            m.L[1, by, bx] = bleed_t[idx % 3] if idx % 2 == 0 else crack_t[idx % 2]
    for idx, vy in enumerate((18, 19, 20)):
        m.L[2, vy, 38] = veil_t[idx]
        m.L[1, vy, 37] = bleed_t[idx]

    # 4 Eerie Bleed Wild-Encounter Meadow Patches (`SH_TALL` tag=2 triggering [888] Lv 84-88 anomalies!)
    for gi, box in enumerate([
        (5, 17, 9, 21),     # West obsidian bleed meadow
        (30, 11, 34, 15),   # NE crystal bleed brush
        (11, 30, 16, 33),   # SW ruined-street bleed grass
        (23, 30, 28, 33),   # SE ruined-street bleed grass
    ]):
        PA._paint_grass_patch(r, *box, seed=888 + gi)

    # ---- 4. Events: East Bleed Return Gate, Child-Sized Space Stand-In Beat, Smuggler Scout & Relics ----
    # East Shimmering Bleed Return Gate -> 885 Sovereign's Ascent 2F (6, 19) facing right!
    for idx, vy in enumerate((18, 19, 20)):
        E.append({
            'type': 'warp', 'name': f'Return to Ascent 2F {idx + 1}', 'at': [38, vy],
            'to': {'map': 885, 'x': 6, 'y': 19, 'dir': 'right'}, 'se': 'Door exit',
        })

    # CANON CH19 HEARTBEAT: THE CHILD-SIZED EMPTY SPACE AT (19, 21)!
    child_space_rb = (
        f'if $game_switches[{S_888_CHILD_SPACE}]\n'
        '  pbSEPlay("Anim/Saint7", 65, 100) rescue nil\n'
        '  $game_screen.start_flash(Color.new(235, 230, 255, 110), 14) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("You stand once more in the clean, child-sized patch of stone between the glass figures. All eighteen Imprints hum softly around you, and none of them claim you."))\n'
        'else\n'
        '  pbSEPlay("Anim/Saint7", 80, 95) rescue nil\n'
        '  $game_screen.start_flash(Color.new(240, 235, 255, 155), 16) rescue nil\n'
        '  pbWait(0.4)\n'
        '  pbMessage(_INTL("Between two glass figures lies a little space where nobody is standing. A child-sized space."))\n'
        '  pbMessage(_INTL("The stone here is clean — the exact place where a five-year-old stood in AF 290, glowed with all eighteen colours at once, and didn\'t fall down."))\n'
        '  pbMessage(_INTL("You step into it. You fit. You don\'t anymore; you\'re much bigger. You stand in it anyway."))\n'
        '  pbSEPlay("Anim/Shiny sparkle", 80, 115) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 255, 255, 140), 12) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("Beneath the dust at the edge of the clean stone glints a prism-clear capsule left behind by the cataclysm."))\n'
        '  pbReceiveItem(:ABILITYCAPSULE)\n'
        '  pbReceiveItem(:MAGICALSEED)\n'
        f'  $game_switches[{S_888_CHILD_SPACE}] = true\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Child-Sized Empty Space (AF 290)',
        'at': [19, 21],
        'pages': [
            {
                'trigger': 'touch',
                'through': True,
                'commands': [{'script': child_space_rb}],
            },
            {
                'cond': {'switch': S_888_CHILD_SPACE},
                'trigger': 'touch',
                'through': True,
                'commands': [],
            },
        ],
    })

    # Edda's Smuggler Scout keeping quiet watch near the East Bleed Veil
    E.append(CC._make_npc('Edda Smuggler Scout', (34, 21), 'NPC 17', 'left', [
        "Smuggler Scout: Keep your voice low in the Scar. Captain Edda uses this rift to slip goods under the arena when the Wardguard locks the Ascent.",
        "Smuggler Scout: Wild Pokémon here echo every Imprint at once — Porygon-Z, Togekiss, Kingdra, Gallade. And don't disturb the glass folk in the crater.",
    ]))

    # Legendary Relic Spire & Hidden Treasures
    E.append(CC._visible_item((7, 14), 'SACREDASH', 'Item Sacred Ash'))       # West Shattered Spire Relic!
    E.append(CC._visible_item((5, 11), 'EXPERTBELT', 'Item Expert Belt'))     # Beside lm_core!
    E.append(CC._visible_item((32, 26), 'DUSKSTONE', 'Item Dusk Stone'))      # SE Spire shard!
    E.append(CC._hidden_item((19, 32), 'ABILITYPATCH', 'Hidden Ability Patch'))
    E.append(CC._hidden_item((10, 14), 'COMETSHARD', 'Hidden Comet Shard'))

    # ---- 5. Rubric Dressing (ZERO outdoor shadows!) & Strict Verification ----
    keep_888 = [tuple(e['at']) for e in E] + [(35, 19), (38, 19), (19, 21), (19, 17), (8, 28), (30, 28)]
    PA._dress_mountain_rubric(r, seed=888, hidden_pts=[(19, 32), (10, 14)], exclude_pts=keep_888, max_ht=4)
    # Dress solid ht=4 obsidian rim on L1/L2 with SOLID smooth obsidian rock (`S_m2a/3a` & `lm_void0..3`) + subtle prism veil motes!
    rng888 = random.Random(88877)
    deep_solid = [P1('S_m2a'), P1('S_m3a'), P1('lm_void0'), P1('lm_void1'), P1('lm_void2'), P1('lm_void3')]
    veil_l2 = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 4 and not m.cliff[y, x] and not m.taken[y, x]:
                if int(m.L[1, y, x]) == 0 and rng888.random() < 0.72:
                    m.L[1, y, x] = rng888.choice(deep_solid)
                if int(m.L[2, y, x]) == 0 and rng888.random() < 0.25:
                    m.L[2, y, x] = rng888.choice(veil_l2)

    # Keep the Child-Sized Empty Space (19, 21) clean pale Crownstone!
    m.L[0, 21, 19] = P1('lm_plaza0')
    m.L[1, 21, 19] = 0
    m.L[2, 21, 19] = P1('lm_veil1')

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    CC._seal_cells(Lr, TID_CITY, sign_bases + fixed_bases + r.seal_doors + [(x, 4) for x in range(4, 36)])
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E] + [(35, 19), (19, 21)], 'Map 888 The Glassfall Scar')

    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(35, 19), label='888 The Glassfall Scar (40x38 AF 290 Bleed Crater)',
        check_rubric=True, outdoor=True,
        must_be_clear=[(35, 19), (38, 19), (19, 21), (19, 18), (7, 15), (6, 13)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 888,
        'name': 'The Glassfall Scar',
        'bgm': 'Radio - Lullaby',
        'field': 'BLEED',
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': ''},
        'tone': [8, -16, 18, 26],   # Surreal eerie violet-glass AF 290 Bleed twilight!
        'fog': {'name': 'prismfall_glass', 'opacity': 48, 'blend': 1, 'zoom': 200, 'sx': 1, 'sy': -1},
        'metadata': {
            'Name': 'The Glassfall Scar',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': False,
            'MapPosition': POS_888,
            'BattleBack': 'distorted',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    CC._write_spec(888, Lr, spec, '888_the_glassfall_scar.yaml',
                   '# GENERATED by mapgen/layouts/sovereigns_ascent.py (Act V Batch 5D): 888 The Glassfall Scar (40x38, TS 55, :BLEED).\n')
    return Lr


# =================================================================================================
# 9. MAP 893 — THE CORONATION ROAD (104x54, TS 55 PF Rejuv City, :GRAND_STAGE, ZERO outdoor shadows!)
#    Monumental Elevated Marble Processional Highway into 480 Lower Crownhaven (45, 72) dir up (8):
#    Statues of Every Past Sovereign + Festival Crowds, Pavilions, Lanterns, Cherry Blossoms +
#    THE EMPTY FINAL PLINTH AT THE CREST WITH YOUR NAME ALREADY CUT ON THE BACK!
# =================================================================================================
PAST_SOVEREIGNS = [
    ("I. Sovereign Aurelia the Peace-Bearer (AF 0)",
     "First to walk this marble ridge on foot after the sundering. Her statue holds an empty open scale."),
    ("II. Sovereign Corin the Builder (AF 28)",
     "Raised the Eighteen Gates and decreed that no carriage or dragon may bear a king up this avenue."),
    ("III. Sovereign Maren the Bridge-Maker (AF 61)",
     "Spanned the Sulfur Reach and signed the Charter of Pilgrim's Rest so every kingdom sleeps under one roof."),
    ("IV. Sovereign Aldric of the Bells (AF 98)",
     "Hung the eighteen bronze chimes in the Basilica spire; his pedestal still hums faintly in high wind."),
    ("V. Sovereign Seraphina the Glass-Weaver (AF 134)",
     "Set the sunburst prism mosaics along the processional way so sunlight splits into all eighteen colours."),
    ("VI. Sovereign Torvald the Unbent (AF 169)",
     "Born in Isenmar's fjords; he refused an Ashkaar tribute and instead opened the winter sea-lanes."),
    ("VII. Sovereign Nadira of the Dunes (AF 203)",
     "Brought Ossaria's scholar-masons to Crownhaven and founded the Concordance Archive."),
    ("VIII. Sovereign Cassian the Quiet (AF 231)",
     "Spoke only twelve words at his coronation: 'Listen to the people who built the road beneath your feet.'"),
    ("IX. Sovereign Elara of the Blossoms (AF 256)",
     "Planted the weeping cherry avenues flanking the Coronation Road so every spring remembers peace."),
    ("X. Sovereign Rowan-the-Elder (AF 272)",
     "Served a single Festival decade and retired to Elowen's orchards without taking a royal pension."),
    ("XI. Sovereign Althea Greaves (AF 284 — Refused)",
     "A weathered statue whose face was never finished; beneath the veil, someone laid a fresh white ribbon."),
    ("XII. Sovereign Valen Corrigan (AF 290)",
     "The last Sovereign crowned before the Glassfall. Carved with one hand resting on the railing, looking south."),
]


def build_893():
    W, H = 104, 54
    r, m = CC._new_imperial_map(893, W, H, tid=TID_CITY, kit_rows=5)
    m.kit = {1: 'rw5_sa', 2: 'lmw5_sa', 3: 'lmw5_sa', 4: 'rw5_sa', 'default': 'lmw5_sa'}

    # ---- 1. Sculpt Monumental 3-Tier Imperial Marble Processional Highway (104x54) ----
    m.ht[:, :] = 4  # Caldera marble curtain rims

    # Tier 3 — North Sovereign Crest & Eighteen-Gates Approach (ht=3, x=30..74, y=0..16)
    # Open north straight through x=49..54, y=0 -> 480 Lower Crownhaven (45, 72)!
    m.ht[0:17, 30:74] = 3

    # Tier 2 — Central Elevated Marble Causeway ("Avenue of Every Past Sovereign", ht=2, x=32..72, y=17..40)
    # Plus flanking West & East Upper Pavilion Terraces (`x=6..32` & `x=72..98`, `y=17..35`)!
    # 3->2 cliff face runs y=16..20, walkable Tier 2 runs y=21..40!
    m.ht[17:41, 6:98] = 2

    # Tier 1 — South Processional Welcome Plaza & Flanking Festival Blossom Gardens (ht=1, x=6..98, y=41..51)
    # 2->1 cliff face runs y=40..44, walkable Tier 1 runs y=45..51!
    m.ht[41:52, 6:98] = 1
    # South Processional Entry Boulevard open all the way to y=53 (`x=46..58`)!
    m.ht[50:54, 46:58] = 1

    # Grand 5-Row Imperial Marble Staircases Connecting All 3 Processional Tiers!
    m.stairs(48, 16, w=8, n=5, c='u')   # Central Sovereign Crest Grand Staircase (Tier 2 <-> Tier 3, y=16..20!)
    m.stairs(34, 16, w=4, n=5, c='u')   # West Crest Gallery Stair (y=16..20)
    m.stairs(66, 16, w=4, n=5, c='u')   # East Crest Gallery Stair (y=16..20)
    m.stairs(48, 40, w=8, n=5, c='u')   # South Triumphal Approach Grand Staircase (Tier 1 <-> Tier 2, y=40..44!)
    m.stairs(20, 40, w=4, n=5, c='u')   # West Festival Garden Stair (y=40..44)
    m.stairs(80, 40, w=4, n=5, c='u')   # East Festival Garden Stair (y=40..44)

    m.plan_cliffs(rows=5)

    # Twin Formal Ceremonial Reflecting Pools flanking the Marble Highway on Tier 2!
    pool_mask = np.zeros((H, W), dtype=bool)
    pool_mask[24:31, 24:33] = True   # West Royal Reflecting Basin
    pool_mask[24:31, 71:80] = True   # East Royal Reflecting Basin

    E = []
    sign_bases = []
    statue_bases = []

    # ---- 2. Twin Walk-Under Triumphal Arches (`gt_gate6`), Spires & THE EMPTY FINAL PLINTH! ----
    # North Eighteen-Gates Triumphal Arch (`gt_gate6` 12x8 at (46, 0), open corridor x=49..54, y=0..7!)
    CC._place_bldg(r, 'gt_gate6', 46, 0, arch_clear=[(x, y) for x in range(49, 55) for y in range(0, 8)])
    CC._place_prop(r, 'gt_tower', 43, 1, solid=True)
    CC._place_prop(r, 'gt_tower', 58, 1, solid=True)
    CC._place_prop(r, 'lm_pylon', 38, 4, solid=True)
    CC._place_prop(r, 'lm_pylon', 64, 4, solid=True)

    # South Ascent Welcome Arch (`gt_gate6` 12x8 at (46, 44)? No — keep stairs y=40..44 clear, place twin towers & banners at South Entry!)
    CC._place_prop(r, 'gt_tower', 44, 45, solid=True)
    CC._place_prop(r, 'gt_tower', 57, 45, solid=True)
    for bx, by in ((47, 49), (56, 49), (47, 13), (56, 13), (47, 21), (56, 21), (47, 38), (56, 38)):
        CC._place_prop(r, 'fw_brazier', bx, by, solid=True)

    # === THE EMPTY FINAL PLINTH AT THE SOVEREIGN CREST (`mn_plinth` 1x1 solid at (52, 11))! ===
    # Walkable gleaming marble on ALL FOUR SIDES: North (52, 10), South (52, 12), West (51, 11), East (53, 11)!
    CC._place_prop(r, 'mn_plinth', 52, 11, solid=True)
    statue_bases.append((52, 11))
    plinth_rb = (
        'if $game_player.y < 11\n'
        '  pbSEPlay("Anim/Saint7", 80, 100) rescue nil\n'
        '  $game_screen.start_flash(Color.new(245, 240, 255, 130), 14) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pname = ($player && $player.name && !$player.name.empty?) ? $player.name : "THE UNBOUND"\n'
        '  pbMessage(_INTL("Behind the empty plinth, out of sight of the Festival crowds, a name is already chiseled and dusted clean into the unpolished white marble:"))\n'
        '  pbMessage(_INTL("\\"XIII. {1} — AF 300. THE ONE THE PLATES COULD NOT COUNT.\\"", pname))\n'
        f'  if !$game_switches[{S_893_PLINTH_BACK}]\n'
        f'    $game_switches[{S_893_PLINTH_BACK}] = true\n'
        '    pbSEPlay("Anim/Shiny sparkle", 80, 115) rescue nil\n'
        '    pbWait(0.3)\n'
        '    pbMessage(_INTL("Tucked inside the marble chisel-seam at the base of the plinth lies a gleaming bottle."))\n'
        '    pbReceiveItem(:PPMAX)\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("THE FINAL PLINTH — Polished white Crownstone, waiting empty at the crest of the Coronation Road for the next Sovereign\'s statue."))\n'
        '  pbMessage(_INTL("The front face is completely blank... Wait — faint fresh chisel-marks catch the light around the BACK of the plinth."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'The Empty Final Plinth',
        'at': [52, 11],
        'pages': [{'trigger': 'action', 'commands': [{'script': plinth_rb}]}],
    })

    # ---- 3. TWELVE STATUES OF EVERY PAST SOVEREIGN LINING THE ELEVATED MARBLE AVENUE! ----
    # 6 on the West Colonnade (x=43) & 6 on the East Colonnade (x=59), plus 2 hero Sovereign Statues on Tier 3 Crest!
    statue_spots = [
        # West Avenue (South -> North)
        (43, 35), (43, 31), (43, 27), (43, 23), (36, 10), (41, 10),
        # East Avenue (South -> North)
        (59, 35), (59, 31), (59, 27), (59, 23), (61, 10), (66, 10),
    ]
    for (title, lore), (sx, sy) in zip(PAST_SOVEREIGNS, statue_spots):
        CC._place_prop(r, 'lm_statue', sx, sy, solid=True)
        # lm_statue is 2x3 with solid bottom row (sx..sx+1, sy+2) -> wire interactive plaque at (sx, sy+2)!
        statue_bases.append((sx, sy + 2))
        E.append(CC._sign(f'Statue {title[:18]}', (sx, sy + 2), f'{title.upper()}\n{lore}'))

    # ---- 4. Flanking Festival Pavilions, Bazaars, Cherry Blossoms, Lanterns & Parapets ----
    # Kingdom Viewing Pavilions (`wr_tent_w`, `wr_tent_b`, `wr_tent_r`) on West & East Terraces
    for nm, tx, ty in (
        ('wr_tent_w', 9, 22), ('wr_tent_b', 15, 22), ('wr_tent_r', 9, 31),
        ('wr_tent_w', 91, 22), ('wr_tent_b', 85, 22), ('wr_tent_r', 91, 31),
        ('wr_tent_w', 12, 46), ('wr_tent_b', 88, 46),
    ):
        CC._place_prop(r, nm, tx, ty, solid=True)

    # Festival Ribbon, Sweets & Souvenir Stalls (`pf_stall0..4`, `lm_stall_a/b/c`)
    for nm, sx, sy in (
        ('pf_stall0', 14, 34), ('pf_stall1', 19, 34), ('lm_stall_a', 26, 34),
        ('pf_stall2', 82, 34), ('pf_stall3', 87, 34), ('lm_stall_b', 75, 34),
        ('pf_stall4', 28, 46), ('lm_stall_c', 72, 46),
    ):
        CC._place_prop(r, nm, sx, sy, solid=True)

    # Ceremonial Banner Lamps (`lm_bannerlamp*`), Lanterns (`pf_lantern`) & Cherry Blossoms (`nt_blossom`, `nt_tree_pink`)
    for bx, by in (
        (46, 23), (46, 29), (46, 35), (46, 10),
        (57, 23), (57, 29), (57, 35), (57, 10),
    ):
        CC._place_prop(r, 'lm_bannerlamp_w' if bx < 52 else 'lm_bannerlamp', bx, by, solid=True)

    for lx, ly in (
        (22, 23), (22, 30), (34, 23), (34, 30),
        (69, 23), (69, 30), (81, 23), (81, 30),
        (33, 6), (70, 6), (38, 46), (64, 46),
    ):
        CC._place_prop(r, 'pf_lantern', lx, ly, solid=True)

    for nm, px, py in (
        ('nt_blossom', 19, 24), ('nt_tree_pink', 35, 24), ('nt_blossom', 35, 33),
        ('nt_blossom', 81, 24), ('nt_tree_pink', 66, 24), ('nt_blossom', 66, 33),
        ('nt_blossom', 31, 11), ('nt_blossom', 70, 11),
        ('nt_tree_pink', 7, 45), ('nt_blossom', 34, 46), ('nt_blossom', 67, 46), ('nt_tree_pink', 94, 45),
    ):
        CC._place_prop(r, nm, px, py, solid=True)

    for bx, by in ((26, 22), (29, 22), (73, 22), (76, 22), (38, 14), (63, 14), (39, 49), (62, 49)):
        CC._place_prop(r, 'lm_bench', bx, by, solid=True)

    # Parapet Railings along Tier 3 & Tier 2 Cliff Brows
    CC._place_rail_row(r, 38, 47, 16)
    CC._place_rail_row(r, 56, 65, 16)
    CC._place_rail_row(r, 24, 47, 40)
    CC._place_rail_row(r, 56, 79, 40)

    # Solid Processional Wayfinding Plaques
    CC._place_signpost(
        r, E, sign_bases, 'Coronation Road South Plaque', 48, 48,
        "THE CORONATION ROAD — Imperial Processional Highway.\n"
        "Walked once by every Sovereign, on foot, from Sovereign's Ascent (886) to Crownhaven's Eighteen Gates (480).",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Eighteen Gates Approach Sign', 47, 8,
        "NORTH ARCH: LOWER CROWNHAVEN — THE EIGHTEEN GATES (480).\n"
        "The Peace of Plates is in effect throughout the Festival of Champions!",
    )

    open_893 = [(x, 0) for x in range(49, 55)] + [(x, H - 1) for x in range(48, 56)]
    PA._seal_perimeter_rock(r, open_893)

    # ---- 5. Paint Value-Separated Imperial Marble, Gold Inlays, Carpet Runner & Reflecting Pools ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2'), P1('T_f3')], seed=91)
    CC._paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=92)
    CC._paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=93)
    CC._paint_tier_ground(r, 1, [P1('lm_low0'), P1('lm_low1'), P1('lm_low2'), P1('lm_low3')], seed=94)

    # Gleaming White-Marble Central Imperial Highway Spine (x=45..58, y=0..53!)
    CC._paint_tile_rect(r, 45, 0, 58, 53, [P1('lm_plaza0'), P1('lm_plaza1')], seed=95, under_props=True)
    CC._place_inlay_line_v(r, 48, 0, 53)
    CC._place_inlay_line_v(r, 55, 0, 53)
    CC._place_inlay_rect(r, 49, 9, 55, 13)    # Gold Inlay Frame around the Empty Final Plinth!

    # Twin Prism-Sunburst Plaza Mosaics + Royal Crimson-and-Gold Velvet Processional Runner!
    CC._place_sun_mosaic(r, 50, 27)   # Mid-Avenue Grand Prism-Sunburst!
    CC._place_sun_mosaic(r, 50, 9)    # Crest Sunburst right beneath the Empty Final Plinth (52, 11)!
    CC._place_carpet_runner(r, 50, 14, 53, 25, kind='R')
    CC._place_carpet_runner(r, 50, 33, 53, 47, kind='R')

    # Paint Formal Azure Reflecting Pools with Crisp Marble Coping & Water Glints
    CC._paint_water_mask(r, pool_mask, auto_name='Ocean', cls_char='w')
    CC._frame_water_coping(r, pool_mask)
    CC._dress_water_glints(r, seed=893)

    # ---- 6. Events: Warps (886 S <-> 480 N!), Festival Crowds, Medic, Vendor, Challenger & Items ----
    # South Exit -> 886 Sovereign's Ascent Summit (15, 2) facing down!
    for idx, ex in enumerate(range(49, 55)):
        E.append({
            'type': 'warp', 'name': f'To Ascent Summit {idx + 1}', 'at': [ex, H - 1],
            'to': {'map': 886, 'x': 15, 'y': 2, 'dir': 'down'}, 'se': 'Door exit',
        })

    # North Eighteen-Gates Approach -> 480 Lower Crownhaven (45, 72) facing north (`up` = 8)!
    for idx, ex in enumerate(range(49, 55)):
        E.append({
            'type': 'warp', 'name': f'To Lower Crownhaven {idx + 1}', 'at': [ex, 0],
            'to': {'map': 480, 'x': 45, 'y': 72, 'dir': 'up'}, 'se': 'Door enter',
        })

    # Festival Hopeful Challenger (PBS-verified Lv 87-88, canon Ch19 Coronation Road hopeful!)
    E.append(PA._trainer_event(
        (51, 34), 'STREAMER', 'Kiri', 'down',
        "Festival Hopeful Kiri: Eighteen badges?! Hold everything — battle me right here on the Coronation Road before you walk through the Eighteen Gates!",
        "Festival Hopeful Kiri: WHOA!! Chat— uh, crowds — did you see that?! You're winning the whole Festival!!",
        sight=3, field='GRAND_STAGE', sprite='trainer_COOLTRAINER_F',
    ))

    # Festival Medic Pavilion (West Pavilion — full party heal before Crownhaven!)
    E.append(PA._healer_npc(
        'Festival Processional Medic', (11, 25), 'NPC 11', 'down',
        "Festival Medic: Walked all the way up Sovereign's Ascent? Let our Crownhaven healers refresh your Pokémon before the Eighteen Gates!",
        "Festival Medic: Shining and ready for the Grand Stage! Enjoy the Festival of Champions!",
    ))

    # Festival Ribbon & Souvenir Peddler (East Bazaar)
    E.append(PA._vendor_event(
        'Coronation Souvenir Merchant', (83, 36), 'NPC 18', 'down',
        "Festival Merchant: Eighteen-colour ribbons, Grand Stage seeds, and championship provisions right on the Coronation Road!",
        ['ULTRABALL', 'PREMIERBALL', 'FULLRESTORE', 'MAXREVIVE', 'HYPERPOTION', 'FULLHEAL', 'MAGICALSEED', 'ELEMENTALSEED', 'FOCUSSASH', 'EXPERTBELT'],
    ))

    # Cheering Festival Crowds from All Seven Kingdoms Lining the Marble Causeway!
    crowds = [
        ('Elowen Spectator', (47, 36), 'NPC 04', 'right',
         ["Elowen Spectator: Look at their badge case — all eighteen Seals shining together! Walk tall up the Coronation Road!"]),
        ('Isenmar Spectator', (56, 36), 'NPC 07', 'left',
         ["Isenmar Spectator: From Rimeholt's snows to Crownhaven's blossoms — best Festival in thirty years!"]),
        ('Zenith Spectator', (47, 30), 'NPC 13', 'right',
         ["Zenith Spectator: Count the twelve statues of every past Sovereign! Not one of them rode a carriage up this hill — every single one walked."]),
        ('Ossaria Spectator', (56, 30), 'NPC 16', 'left',
         ["Ossaria Spectator: Have you seen the empty thirteenth plinth up at the crest? Word is the royal masons polished it yesterday morning!"]),
        ('Ashkaar Delegate', (47, 24), 'trainer_ASHKAAR_SOLDIER_F', 'right',
         ["Ashkaar Delegate: Even Dominar Hrothgar's banner hangs beside Isenmar's inside the Eighteen Gates today. Strange, good times."]),
        ('Antumbra Choir Pilgrim', (56, 24), 'NPC 15', 'left',
         ["Choir Pilgrim: Look closely at Statue XI — Sovereign Althea Greaves. Somebody still brings a fresh white ribbon before every Festival."]),
        ('Crest Mason', (45, 11), 'NPC 19', 'right',
         ["Royal Mason: Strange thing about that empty plinth in the center... Nobody in my guild remembers carving the back of it, yet the stone's warm to the touch."]),
        ('Eighteen-Gates Herald', (56, 8), 'trainer_WARDGUARD', 'left',
         ["Eighteen-Gates Herald: Step north through the grand arch into Lower Crownhaven (480)! The Festival of Champions awaits!"]),
        ('West Garden Pilgrim', (20, 36), 'NPC 06', 'down',
         ["Pilgrim: Nothing beats watching cherry petals drift across the reflecting pools before the opening ceremony."]),
        ('East Garden Musician', (77, 36), 'NPC 12', 'down',
         ["Festival Musician: Tuning eighteen brass bells for the parade! Can you hear the Basilica spire answering from above the clouds?"]),
    ]
    for nm, pt, sp, dr, lines in crowds:
        E.append(CC._make_npc(nm, pt, sp, dr, lines))

    # Processional Festival Collectibles
    E.append(CC._visible_item((13, 32), 'RARECANDY', 'Item Rare Candy'))
    E.append(CC._visible_item((92, 26), 'MAGICALSEED', 'Item Magical Seed'))
    E.append(CC._hidden_item((30, 48), 'COMETSHARD', 'Hidden Comet Shard'))
    E.append(CC._hidden_item((74, 48), 'BIGNUGGET', 'Hidden Big Nugget'))

    # ---- 7. Rubric Dressing (ZERO outdoor shadows!) & Strict Verification ----
    keep_893 = [tuple(e['at']) for e in E] + [
        (52, 50), (52, 53), (52, 0), (52, 1), (52, 10), (52, 12), (51, 11), (53, 11),
        (51, 20), (52, 44), (21, 44), (81, 44), (35, 20), (67, 20),
    ]
    CC._dress_imperial_rubric(r, seed=893, hidden_pts=[(30, 48), (74, 48)], exclude_pts=keep_893, max_ht=5, garden=True)

    # Keep the 4 tiles surrounding the Empty Final Plinth (52, 11) crisp gleaming marble!
    for cx, cy in ((52, 10), (52, 12), (51, 11), (53, 11), (52, 50)):
        m.L[0, cy, cx] = P1('lm_plaza0')
        m.L[1, cy, cx] = 0
        m.L[2, cy, cx] = 0

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    CC._strip_gravel_and_water_city(
        Lr, m, {4: P1('T_f0'), 3: P1('lm_plaza0'), 2: P1('lm_pave0'), 1: P1('lm_low0')}, clean_water=True
    )
    CC._seal_cells(Lr, TID_CITY, sign_bases + statue_bases + r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E] + [(52, 50), (52, 10)], 'Map 893 The Coronation Road')

    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(52, 50), label='893 The Coronation Road (104x54 Imperial Highway)',
        check_rubric=True, outdoor=True,
        must_be_clear=[(52, 50), (52, 53), (52, 0), (52, 4), (52, 10), (52, 12), (51, 11), (53, 11)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 893,
        'name': 'The Coronation Road',
        'bgm': 'Route 3',
        'field': 'GRAND_STAGE',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': ''},
        'tone': [8, 4, -2, 0],   # Radiant golden-blossom Imperial Festival daylight!
        'metadata': {
            'Name': 'The Coronation Road',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': POS_893,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    CC._write_spec(893, Lr, spec, '893_the_coronation_road.yaml',
                   '# GENERATED by mapgen/layouts/sovereigns_ascent.py (Act V Batch 5D): 893 The Coronation Road (104x54, TS 55, :GRAND_STAGE).\n')
    return Lr


def main():
    build_884()
    build_885()
    build_886()
    build_888()
    build_893()


if __name__ == '__main__':
    main()
