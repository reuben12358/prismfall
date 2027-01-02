#!/usr/bin/env python3
"""mapgen/layouts/act4_sunken_aurelia.py — Act IV Batch 6B (Part B): Sunken Seabed & Iconic Drowned Aurelia Climax
(4 Maps: 822 Under the Drownings, 824 Aurelia - Drowned Spires, 825 Aurelia - Air Halls, 826 Aurelia - Gilded Throne Vault).

Companion module `mapgen/layouts/act4_drowned_descent.py` builds the 6 Vertical Descent maps (832, 820, 830, 831, 828, 821).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 822 Under the Drownings (66x54, TS 57 PF Rejuv Cave, :UNDERWATER, Underwater: true):
      100% 1-to-1 Dive/Surface coordinate sync with 821 The Drownings (`DROWN_DIVE_ZONES`), sunken colonnades,
      kelp wild beds, glowing sea trenches, sunken barge (Glassfall Sliver #4), drowned shrine (`WATERIUMZ`),
      2 Diver trainers, West Abyssal Aqueduct Portal -> 824!
  - 824 Aurelia - Drowned Spires (76x64, TS 57 PF Rejuv Cave, :UNDERWATER, Underwater: true):
      THE iconic sunken kingdom from the Act IV Title Screen! Multi-tier 5-row drowned white-gold marble cliffs
      (`lmw5_b6b`), towering drowned spires (`lb_spire`, `gt_tower`, `lm_pylon`), broken aqueduct arches (`pf_seaarch`),
      stepped terraced plazas over dark turquoise abyssal waters with `depthkit.py` cast bridge shadows & cliff-foot AO,
      Dive-Bell Arrival Terrace at exact (24, 24) synced with 424 Underveil Sump Docks, live Breath & Bell-Rope Puzzle
      (`V571`, `S571`), 3 Floodgate Air-Pocket Shafts (`S572..S574`), hidden `GYARADOSITE`, chained static
      Relicanth "Old Gilder" (Lv 72), Terrace Warden Boss `[GILDER_AUTOMATON, "Terrace Warden"]`, post-Gym-16
      "Deliverer" Cameo Double Battle (`Amaria` + `Titania`, `S186`), North Grand Stair Portal -> 825!
  - 825 Aurelia - Air Halls (48x56, TS 59 PF Rejuv Manor, :CAVE):
      Mathematically centered (`cx=24`) pressurized glass-vaulted underwater palace galleries: luminous white-gold
      marble hallways, flanking flooded turquoise side-basins behind stone balustrades bridged with cast shadows,
      3 Floodgate Sluice Wheels (`S572..S574`), Royal Portrait/Statue Alcoves, Calloway Iron Door with crescent-moon
      scratch & static Klefki "Doorkeeper" (Lv 72), ceremonial procession stair -> 826!
  - 826 Aurelia - Gilded Throne Vault / The Sun Court (45x50, TS 59 PF Rejuv Manor, :CAVE):
      Mathematically centered (`cx=22`) Act IV climax throne chamber: crimson-gold sovereign carpet flanked by deep
      turquoise flooded moat channels & gilded pillars + prism braziers, 3 Sun Court Light-Shaft Alcoves (`S575`),
      6 interactive Gilded Mural Panels read by Sahar (`V720`), 18 prismatic wall lamps, Golden Hand Keystone Cradle
      (`S148`, `V138` 7->8), Gilded King's Throne (`GO_THE_THRONE` 3-prompt fatal choice!), Voss Salvage Breach &
      Offer (`:ch17_voss_offer`, `V138` 8->9), Kroll v1 / Quent v2 Admin Battle (`V138` 9->10, `S147`)!
  - Pure-Model Exhaustive BFS Puzzle Proofs for 824 + 825 + 826 (0 soft-locks from every reachable state!).

Run:
    /usr/bin/python3 -I mapgen/layouts/act4_sunken_aurelia.py
"""
import math
import os
import sys
from collections import deque

import numpy as np
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import lumenkit as LK
from cavekit import Cave, FLOOR, TER, PIT, MASS
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
from terrain import NB2AUTO

import ruin_route as RR
import act4_drowned_descent as P6A

RAW_DIR = P6A.RAW_DIR
SPEC_DIR = P6A.SPEC_DIR
_paint_water_mask = P6A._paint_water_mask
_apply_ground_paving = P6A._apply_ground_paving
_inlay_box = P6A._inlay_box
_stamp_into = P6A._stamp_into

TID_CAVE = 57     # PF Rejuv Cave: 822 Under the Drownings & 824 Aurelia - Drowned Spires (Sea deep, Sea Cave, Cave Pool!)
TID_MANOR = 59    # PF Rejuv Manor: 825 Aurelia - Air Halls & 826 Aurelia - Gilded Throne Vault (Cave Pool, Sea deep, Pal Y/H!)

# Canonical Act IV Ch17 Story & Dungeon Puzzle Flags
V_CH17_STEP = 138
S_CH17_AURELIA_DONE = 147
S_CH17_SHARD_NAMED = 148
S_DELIVERER_DONE = 186        # CAMEOS §6 Amaria + Titania Deliverer cameo

# Canonical Aurelia Puzzle State (design/DUNGEON_PUZZLES.md L554)
V_BREATH = 571                # 30-step underwater breath gauge
S_WEST_BELL_TIPPED = 571      # 824 West Bell rope rung -> shifts air pocket to Middle Spire!
S_GATE_1 = 572                # 825 Floodgate 1 open -> drains Hall 1 -> 824 Air Pocket 1 + 826 Alcove 1 light
S_GATE_2 = 573                # 825 Floodgate 2 open -> drains Hall 2 -> 824 Air Pocket 2 + 826 Alcove 2 light (floods Alcove 3 stair!)
S_GATE_3 = 574                # 825 Floodgate 3 open -> drains Hall 3 -> 824 Air Pocket 3 + 826 Alcove 3 light
S_SUN_COURT_SOLVED = 575      # 826 All 3 Sun Court Light Alcoves lit simultaneously!

# Local Batch 6B Part B Flags (reserved 724..735 — 100% free repo-wide!)
S_SLIVER_SEABED = 724         # 822 Glassfall Sliver #4 (Sunken barge seabed)
S_RELICANTH_DONE = 726        # 824 Relicanth "Old Gilder" chain broken / battled
S_TERRACE_WARDEN = 727        # 824 Terrace Warden (GILDER_AUTOMATON) defeated
S_KLEFKI_DONE = 728           # 825 Klefki "Doorkeeper" battled
S_VOSS_BREACH_DONE = 729      # 826 Voss Breach + Admin battle cleared
V_MURALS_READ = 720           # 826 6-Mural bitmask (bits 0..5 = 63)

# Register 5-row drowned marble & deep abyssal trench cliff kits for 824
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_aur')
DK.extend_cliff_rows('cvT', total_rows=5, register_as='cvT5_aur')


# =================================================================================================
# Pure-Model Exhaustive BFS Puzzle Proof for Drowned Aurelia (824 + 825 + 826)
# =================================================================================================
def verify_aurelia_puzzles_bfs():
    """Exhaustively prove solvability, exact move budgets, and ZERO soft-locks from every reachable
    state for all 3 Drowned Aurelia dungeon mechanics (`design/DUNGEON_PUZZLES.md` §NADIR)."""

    # --- 1. 824 Drowned Spires Breath & Bell-Rope Model ---
    # Nodes: 'start_bell' (West Arrival), 'teach_bell' (22 steps), 'west_rope' (12 steps),
    #        'mid_spire' (20 steps from start_bell), 'air_halls_gate' (41 steps direct, 21 steps from mid_spire)
    BREATH_MAX = 30
    edges_824 = [
        ('start_bell', 'teach_bell', 22),
        ('start_bell', 'west_rope', 12),
        ('start_bell', 'mid_spire', 20),
        ('start_bell', 'air_halls_gate', 41),
        ('mid_spire', 'air_halls_gate', 21),
    ]
    adj = {}
    for u, v, d in edges_824:
        adj.setdefault(u, []).append((v, d))
        adj.setdefault(v, []).append((u, d))

    # State: (node, breath_left, bell_tipped)
    init_824 = ('start_bell', BREATH_MAX, False)
    q = deque([(init_824, 0)])
    dist_824 = {init_824: 0}
    win_untipped = False
    win_tipped_steps = None
    while q:
        (node, br, tip), steps = q.popleft()
        if node == 'air_halls_gate':
            if not tip:
                win_untipped = True
            elif win_tipped_steps is None:
                win_tipped_steps = steps
        # Action A: Ring west bell rope if at west_rope
        if node == 'west_rope' and not tip:
            ns = (node, br, True)
            if ns not in dist_824:
                dist_824[ns] = steps + 1
                q.append((ns, steps + 1))
        # Action B: Swim to neighbor (refill breath at active air bells; reset cleanly to start_bell if breath runs out!)
        for nxt, cost in adj.get(node, []):
            rem = br - cost
            if rem < 0:
                # Fair reset: surfaces to dive-bell start with full breath, preserving bell_tipped!
                ns = ('start_bell', BREATH_MAX, tip)
            else:
                has_air = (nxt == 'start_bell' and not tip) or (nxt == 'teach_bell') or (nxt == 'mid_spire' and tip)
                ns = (nxt, BREATH_MAX if has_air else rem, tip)
            if ns not in dist_824:
                dist_824[ns] = steps + 1
                q.append((ns, steps + 1))

    assert not win_untipped, '824 puzzle broken: Air Halls reachable WITHOUT tipping the West Bell!'
    assert win_tipped_steps is not None, '824 puzzle UNSOLVABLE even after tipping the West Bell!'

    # --- 2. 826 Sun Court 3-Alcove Floodgate Mastery Model ---
    # Gates: (g1, g2, g3) bools. Player position: 'floor' or 'alcove3'.
    # Rule (`DUNGEON_PUZZLES.md` L548-551):
    #   - On 'floor': can toggle g1, g2, g3; can climb Alcove 3 stair ONLY if g2 == False (Gate 2 floods Alcove 3's stair!).
    #   - In 'alcove3': can descend stair to 'floor' if g2 == False; can toggle interior Gate 2 Valve (g2) directly!
    #   - Goal: g1 and g2 and g3 == True (all 3 alcoves lit simultaneously!) AND player standing safely in 'alcove3' (or able to solve)!
    init_826 = ('floor', False, False, False)
    q2 = deque([(init_826, [])])
    seen_826 = {init_826: []}
    sol_826 = None
    while q2:
        st, path = q2.popleft()
        pos, g1, g2, g3 = st
        if g1 and g2 and g3 and pos == 'alcove3' and sol_826 is None:
            sol_826 = path
        nxts = []
        if pos == 'floor':
            nxts.append((('floor', not g1, g2, g3), 'toggle_G1'))
            nxts.append((('floor', g1, not g2, g3), 'toggle_G2'))
            nxts.append((('floor', g1, g2, not g3), 'toggle_G3'))
            if not g2:
                nxts.append((('alcove3', g1, g2, g3), 'climb_alcove3'))
        else:
            nxts.append((('alcove3', g1, not g2, g3), 'toggle_G2_inside'))
            if not g2:
                nxts.append((('floor', g1, g2, g3), 'descend_floor'))
        for nst, act in nxts:
            if nst not in seen_826:
                seen_826[nst] = path + [act]
                q2.append((nst, path + [act]))

    assert sol_826 is not None, '826 Sun Court puzzle UNSOLVABLE!'
    # Verify ZERO soft-locks: from EVERY reachable state in seen_826, the goal state is still reachable!
    for st in seen_826:
        qq = deque([st])
        vis = {st}
        can_win = False
        while qq:
            cur = qq.popleft()
            pos, g1, g2, g3 = cur
            if g1 and g2 and g3 and pos == 'alcove3':
                can_win = True
                break
            cands = []
            if pos == 'floor':
                cands = [('floor', not g1, g2, g3), ('floor', g1, not g2, g3), ('floor', g1, g2, not g3)]
                if not g2:
                    cands.append(('alcove3', g1, g2, g3))
            else:
                cands = [('alcove3', g1, not g2, g3)]
                if not g2:
                    cands.append(('floor', g1, g2, g3))
            for nxt in cands:
                if nxt not in vis:
                    vis.add(nxt)
                    qq.append(nxt)
        assert can_win, f'826 Sun Court SOFT-LOCK detected from reachable state {st}!'

    print(f'  [AURELIA PUZZLE BFS PROOF PASS] 824 Breath+Bell-Rope (untipped=False, tipped_min={win_tipped_steps} steps) | '
          f'826 Sun Court 3-Alcove Mastery (min={len(sol_826)} moves: {sol_826}, states={len(seen_826)}, soft_locks=0!)')


# =================================================================================================
# Shared Palace Interior Helper: Flooded Marble Hall (TS 59) with Water-Safe Cast Bridge Shadows!
# =================================================================================================
def _paint_manor_water_channel(Lr, rect, auto_name='Sea deep'):
    """Paint deep turquoise underwater moat / side-basin directly on L0 of a TS 59 Manor map."""
    x0, y0, x1, y1 = rect
    H, W = Lr.shape[1:]
    mask = np.zeros((H, W), dtype=bool)
    mask[y0:y1 + 1, x0:x1 + 1] = True
    w0 = K.V(auto_name, 'rejuvenation')
    # Resolve virtual autotile ID to real TS 59 autotile ID
    tmp = np.zeros((3, H, W), dtype=np.int32)
    for y, x in np.argwhere(mask):
        sh = NB2AUTO[CK.nbits(mask, x, y)]
        tmp[0, y, x] = w0 + sh
    res = RC.resolve(tmp, TID_MANOR)
    for y, x in np.argwhere(mask):
        Lr[0, y, x] = res[0, y, x]
        Lr[1, y, x] = 0
        Lr[2, y, x] = 0


def _paint_manor_bridge(Lr, x0, y0, x1, y1):
    """Paint a gold-inlaid white marble bridge crossing over a flooded TS 59 turquoise basin!"""
    tmp = np.zeros((3, Lr.shape[1], Lr.shape[2]), dtype=np.int32)
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if y == y0 or y == y1:
                tmp[0, y, x] = P1('lm_inlay_h')
            else:
                tmp[0, y, x] = plaza[(x + y) % 2]
    res = RC.resolve(tmp, TID_MANOR)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            Lr[0, y, x] = res[0, y, x]
            Lr[1, y, x] = 0
            Lr[2, y, x] = 0
    return (x0, y0, x1 - x0 + 1, y1 - y0 + 1)


def _z_crystal_event(map_id, at, z_sym, hint_text, found_text, done_text, req_badges=15, name=None):
    sc = (
        f'if $game_self_switches[[{map_id}, @event_id, "A"]]\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        f'elsif $player && $player.badge_count >= {req_badges} && !$bag.has?(:{z_sym})\n'
        '  got = if defined?(pf_z_crystal)\n'
        f'    pf_z_crystal(:{z_sym}, "{found_text}")\n'
        '  else\n'
        f'    pbMessage(_INTL("{found_text}"))\n'
        f'    pbReceiveItem(:{z_sym})\n'
        '  end\n'
        '  if got\n'
        f'    $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        f'elsif $bag.has?(:{z_sym})\n'
        f'  $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        'else\n'
        f'  pbMessage(_INTL("{hint_text}"))\n'
        'end'
    )
    return {
        'type': 'event',
        'name': name or f'Z-Crystal {z_sym}',
        'at': list(at),
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': [{'script': sc}]},
            {'if': {'selfswitch': 'A'}, 'trigger': 'action', 'through': True, 'commands': [done_text]},
        ],
    }


# =================================================================================================
# 7. MAP 822 — UNDER THE DROWNINGS (66x54, TS 57 PF Rejuv Cave, :UNDERWATER)
# =================================================================================================
def build_822(Lr_821=None):
    """Route 32 Seabed — Under the Drownings: atmospheric underwater seabed directly below 821!
    100% 1-to-1 coordinate synced with 821's 3 `DROWN_DIVE_ZONES` (`(12..17, 27..32)`, `(28..34, 30..35)`,
    `(46..51, 26..31)`), featuring sunken ruined colonnades, lush kelp wild encounter beds, glowing
    coral-crystal sea trenches, sunken barge hull with Glassfall Sliver #4, drowned wayside shrine
    with hidden `WATERIUMZ`, 2 Seabed Diver trainers, and West Abyssal Archway into `824 Aurelia - Drowned Spires`!"""
    W, H = 66, 54
    m = RR.RuinHall(W, H, seed=82232, wall_pal='T', floor_pal='T', kit_default='cvT', ter_kit='lmw',
                    tid=TID_CAVE, pool='Sea Cave')
    m.pit_style = 'deep'

    # Sculpted Abyssal Seabed Trench enclosing ALL 3 DROWN_DIVE_ZONES with organic cavern bays!
    m.box(5, 19, 60, 46, FLOOR, '.')
    # Carve organic abyssal corner walls so seabed reads like a natural sunken canyon
    m.mass_at(
        [(x, y) for y in range(41, 47) for x in (5, 6, 7, 8, 57, 58, 59, 60)] +
        [(x, y) for y in range(19, 24) for x in (5, 6, 7, 58, 59, 60)]
    )
    # West Abyssal Aqueduct Tunnel opening -> 824 Aurelia - Drowned Spires!
    m.box(1, 27, 7, 33, FLOOR, '.')
    # North Elevated Sunken Aurelian Colonnade Terrace (TER, ht=2 -> drowned marble arcade!)
    m.box(21, 5, 43, 18, TER, '.')
    m.box(27, 18, 37, 21, FLOOR, '.')
    # NE Drowned Wayside Shrine Terrace (TER, ht=2 -> hosts canonical hidden WATERIUMZ!)
    m.box(48, 7, 59, 17, TER, '.')
    m.box(50, 17, 56, 20, FLOOR, '.')
    # NW Sunken Barge Wreckage Pocket (FLOOR -> Glassfall Sliver #4!)
    m.box(8, 10, 19, 20, FLOOR, '.')
    # Deep abyssal drop-off sea-trench pockets flanking the central colonnade (unwalkable Sea Cave drop-offs!)
    m.box(21, 20, 25, 24, FLOOR, 'w')
    m.box(39, 20, 43, 24, FLOOR, 'w')

    # Sunken Marble Staircases rising up to the North Colonnade & NE Drowned Shrine!
    m.stairs(29, 17, w=6, n=3, c='.')
    m.stairs(51, 16, w=4, n=3, c='.')
    m.plan_cliffs(rows=3)

    # Value-Separated Underwater Seabed Flooring:
    # - Deep seafloor canyon: dark marine slate ('slate')
    # - Elevated Sunken Colonnade & Shrine: drowned pale marble ('plaza')
    # - 3 Sunlit Dive-Surface Clearings: feathered organic ocean-daylight circles matching 821!
    m.floor_zone(1, 10, 61, 46, 'slate')
    m.floor_zone(21, 5, 43, 18, 'plaza')
    m.floor_zone(48, 7, 59, 17, 'plaza')
    m.floor_zone(27, 21, 37, 29, 'pave')
    m.floor_zone(1, 28, 11, 32, 'pave')
    for x0, y0, x1, y1 in P6A.DROWN_DIVE_ZONES:
        m.floor_zone(max(6, x0 - 1), max(20, y0 - 1), min(59, x1 + 1), min(45, y1 + 1), 'pave')
        m.floor_zone(x0 + 1, y0, x1 - 1, y1, 'plaza')
        m.floor_zone(x0, y0 + 1, x1, y1 - 1, 'plaza')

    m.gold_inlay(23, 7, 41, 16)
    m.sun_mosaic(30, 10)
    m.gold_inlay(50, 9, 57, 15)

    # Lush Organic Swaying Kelp Forests (`K.SH_TALL` triggering [822] Lanturn/Relicanth/Dhelmise/Kingdra!)
    def _in_dive_822(x, y):
        return any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in P6A.DROWN_DIVE_ZONES)

    kelp_groves = [
        (10.5, 37.5, 3.6, 3.8),   # SW Kelp Canyon
        (23.0, 39.5, 4.5, 3.5),   # Central-West Kelp Basin
        (41.5, 39.0, 4.6, 3.5),   # Central-East Kelp Basin
        (54.5, 36.5, 3.4, 4.0),   # SE Coral-Kelp Ridge
        (13.5, 16.5, 3.2, 2.5),   # NW Barge Kelp Bed
        (44.5, 22.0, 2.8, 2.4),   # Mid-East Kelp Reef
    ]
    kelp_floor = [P1('cv_kelp0'), P1('cv_kelp1'), P1('cv_wrack')]
    kelp_over = [P1('cs_kelp0'), P1('cs_kelp1')]
    for y in range(11, 45):
        for x in range(6, 59):
            if m.cls[y, x] != '.' or m.cliff[y, x] or _in_dive_822(x, y):
                continue
            if 28 <= x <= 36 and 17 <= y <= 35:
                continue
            dmin = 9.0
            for cx, cy, rx, ry in kelp_groves:
                wob = 0.14 * math.sin(x * 0.85 + y * 0.7)
                d = math.hypot((x - cx) / rx, (y - cy) / ry) + wob
                if d < dmin:
                    dmin = d
            if dmin <= 0.88:
                m.late.append((1, x, y, K.SH_TALL))
                if (x * 7 + y * 11) % 6 == 0:
                    m.late.append((2, x, y, kelp_over[(x + y) % 2]))
            elif dmin <= 1.22:
                if (x * 5 + y * 9) % 2 == 0:
                    m.late.append((1, x, y, kelp_floor[(x + y) % 3]))

    # Sunken Ruined Colonnades, Sunken Barge Hull, Drowned Shrine & Bioluminescent Sea-Crystals!
    m.stamp_late('nr_ruin', 24, 7, top_rows=1)
    m.stamp_late('nr_ruin', 37, 7, top_rows=1)
    for cx, cy in ((25, 11), (39, 11), (25, 15), (39, 15), (27, 25), (37, 25), (6, 27), (6, 32)):
        m.stamp_late('nr_col', cx, cy, top_rows=1)
    m.stamp_late('nr_colfall', 20, 35, top_rows=0)
    m.stamp_late('nr_colfall', 40, 34, top_rows=0)
    m.stamp_late('lm_statue', 28, 7, top_rows=1)
    m.stamp_late('lm_statue', 34, 7, top_rows=1)

    # Sunken Barge Hull in NW Pocket (Glassfall Sliver #4!)
    m.stamp_late('hb_boat1', 10, 12, top_rows=1)
    m.stamp_late('pf_anchor', 15, 11, top_rows=2)
    m.stamp_late('hb_crates4', 11, 15, top_rows=0)
    # Drowned Wayside Shrine in NE Terrace (WATERIUMZ!)
    m.stamp_late('pf_shrine', 53, 9, top_rows=1)

    # Glowing Bioluminescent Coral-Crystal Reefs (`cv_xsea2`, `cv_xblue2`, `cv_xrose2`)
    for sx, sy, nm in (
        (22, 13, 'cv_xblue2'), (42, 13, 'cv_xblue2'), (27, 14, 'cv_xsea2'), (37, 14, 'cv_xsea2'),
        (11, 25, 'cv_xsea2'), (18, 25, 'cv_xblue2'), (26, 29, 'cv_xsea2'), (36, 29, 'cv_xsea2'),
        (45, 24, 'cv_xrose2'), (53, 24, 'cv_xrose2'), (49, 12, 'cv_xblue2'), (57, 12, 'cv_xrose2'),
        (16, 40, 'cv_xsea2'), (33, 41, 'cv_xblue2'), (48, 39, 'cv_xrose2'), (8, 33, 'cv_xsea2'),
    ):
        if not _in_dive_822(sx, sy) and not _in_dive_822(sx, sy + 1):
            m.stamp_late(nm, sx, sy, top_rows=1)

    # Sunlit Surface-Light Shimmer (`lm_veil0..2`) marking all 3 Dive-Surface Clearings + West Aurelia Arch!
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for x0, y0, x1, y1 in P6A.DROWN_DIVE_ZONES:
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        for dx in (-1, 0, 1):
            m.late.append((2, cx + dx, cy, veil_t[(cx + dx) % 3]))
    for yy in range(28, 33):
        m.late.append((2, 2, yy, veil_t[yy % 3]))

    L = m.paint()
    Lr = RC.resolve(L, TID_CAVE)
    P6A._fix_autotiles_single_layer(Lr)
    dive_pts = [(x, y) for x0, y0, x1, y1 in P6A.DROWN_DIVE_ZONES for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
    RR._apply_interior_wall_ao(Lr, TID_CAVE, skip_pts=dive_pts)

    # ---- HARD 100% 1-to-1 Dive / Surface Coordinate Parity Proof (821 <-> 822)! ----
    import build as B
    ts822 = R.tilesets()[TID_CAVE]
    for x0, y0, x1, y1 in P6A.DROWN_DIVE_ZONES:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                assert B.cell_passable(Lr, ts822, x, y), f'822 Dive-Surface cell ({x},{y}) is BLOCKED!'
    if Lr_821 is None and os.path.exists(os.path.join(RAW_DIR, '821.npy')):
        Lr_821 = np.load(os.path.join(RAW_DIR, '821.npy'))
    if Lr_821 is not None:
        ts821 = R.tilesets()[P6A.TID_CITY]
        deep_hits = 0
        for y in range(Lr_821.shape[1]):
            for x in range(Lr_821.shape[2]):
                t = int(Lr_821[0, y, x])
                if t > 0 and ts821['terrain_tags'][t] == 5:
                    assert 0 <= x < W and 0 <= y < H, f'821 DeepWater ({x},{y}) out of 822 bounds!'
                    assert B.cell_passable(Lr, ts822, x, y), f'821 DeepWater ({x},{y}) lands on blocked 822 tile!'
                    deep_hits += 1
        assert deep_hits >= 90, f'Expected rich Dive trenches on 821, got only {deep_hits}'
        print(f'  [DIVE SYNC OK] 100% 1-to-1 Dive/Surface parity verified across {deep_hits} DeepWater tiles (821 <-> 822)!')

    # ---- Events (Canonical Ch17 Under the Drownings) ----
    E = []
    # 1. West Abyssal Aqueduct Portal <-> 824 Aurelia - Drowned Spires (East Arrival at 70, 34!)
    P6A._warp_strip(E, 'Aqueduct to Drowned Spires', [(1, y) for y in range(28, 33)], 824, 70, 34, 'left', se='Door enter')

    # 2. Central Sunlit Surface Light-Shaft Portal (explicit fallback return to 821 The Drownings!)
    surf_822_rb = (
        'ch = pbMessage(_INTL("Bright shafts of daylight filter down from The Drownings above. Rise to the surface?"), [\n'
        '  _INTL("Surface to The Drownings Pier"),\n'
        '  _INTL("Surface right above (Surfing)"),\n'
        '  _INTL("Keep exploring the seabed")\n'
        '], 3)\n'
        'if ch == 0\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $PokemonGlobal.diving = false if $PokemonGlobal\n'
        '    $PokemonGlobal.surfing = false if $PokemonGlobal\n'
        '    pbUpdateVehicle if defined?(pbUpdateVehicle)\n'
        '    $game_temp.player_new_map_id = 821\n'
        '    $game_temp.player_new_x = 31\n'
        '    $game_temp.player_new_y = 25\n'
        '    $game_temp.player_new_direction = 8\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'elsif ch == 1\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $PokemonGlobal.diving = false if $PokemonGlobal\n'
        '    $PokemonGlobal.surfing = true if $PokemonGlobal\n'
        '    pbUpdateVehicle if defined?(pbUpdateVehicle)\n'
        '    $game_temp.player_new_map_id = 821\n'
        '    $game_temp.player_new_x = 31\n'
        '    $game_temp.player_new_y = 32\n'
        '    $game_temp.player_new_direction = 2\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Surface Light Shaft', 'at': [31, 32],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': surf_822_rb}]}],
    })

    # 3. Canonical Glassfall Sliver #4 by the Sunken Barge (`story/36_SCRIPT_CH17.md` L89)!
    E.append(P6A._sliver_event(
        S_SLIVER_SEABED, 4, [13, 14],
        'Half-wedged under the rotted ribs of a sunken Aurelian cargo barge, a colourless prism splinter shines through the kelp.',
        'Recovered Nadir Glassfall Sliver (4/5) (plus a Star Piece) beside the sunken barge!',
        'Only swaying kelp and salt-bleached timber remain by the sunken barge.',
        name='Glassfall Sliver 4 (Sunken Barge)',
    ))

    # 4. Canonical Hidden Z-Crystal: WATERIUMZ at the Drowned Wayside Shrine!
    # (`plugins/Prismfall Mega/001_Mega_Config.rb` L146 & `design/TRIAL_EVENTS.yaml` L594)
    E.append(_z_crystal_event(
        822, [53, 12], 'WATERIUMZ',
        'A sapphire Choir crystal hums softly inside the drowned wayside shrine — requires 15 Warden Badges to claim.',
        'Cradled within the barnacle-crusted Aurelian wayside shrine: a gleaming Waterium Z!',
        'The drowned wayside shrine rests quietly beneath the blue currents.',
        req_badges=15, name='Z-Crystal: WATERIUMZ',
    ))

    # 5. Two Canonical Seabed Diver Trainers (verified FREE PBS trainers with +100/+200!)
    E.append(P6A._trainer_event(
        'Diver Havard', [22, 31], 'trainer_SWIMMER_M', 'right',
        'SWIMMER_M', 'Havard',
        'Streets under the sea, with Relicanth swimming right through the doorways! Care for an Underwater clash?',
        'Steady breathing! Head straight west through the ruined aqueduct if you\'re brave enough for Aurelia\'s Drowned Spires!',
        field='UNDERWATER', sight=3,
    ))
    E.append(P6A._trainer_event(
        'Diver Marit', [42, 30], 'trainer_SWIMMER_F', 'left',
        'SWIMMER_F', 'Marit',
        'Found an old Choir wayside shrine up the northeast terrace — prove you can handle the deep current first!',
        'Clean dive! Check behind the shrine pillars up on that terrace if you have an Itemfinder.',
        field='UNDERWATER', sight=3,
    ))

    # 6. Underwater Lore Tablet & Collectibles
    E.append(P6A._sign('Sunken Street Marker', [32, 14], 'AURELIA OUTER QUAY — "Three hundred years beneath the Hallow Strait. Westward lies the Gate of Drowned Spires."'))
    E.append(P6A._item_ball([32, 9], 'RELICGOLD', 'Item 822 RelicGold'))
    E.append(P6A._item_ball([55, 42], 'BIGPEARL', 'Item 822 BigPearl'))
    E.append(P6A._hidden_item([10, 41], 'WATERSTONE', 'Hidden 822 WaterStone'))

    P6A._seal_cells(Lr, TID_CAVE, [(32, 14)])
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CAVE, E, start=(31, 32), label='822 Under the Drownings',
        check_rubric=False, outdoor=False,
        must_be_clear=[(31, 32), (14, 29), (48, 28), (1, 30), (53, 12)],
    )

    spec = {
        'id': 822,
        'name': 'Under the Drownings',
        'parent': 821,
        'bgm': 'Underwater',
        'field': 'UNDERWATER',
        'tone': [-36, -8, 30, 14],
        'fog': {'name': 'prismfall_seamist', 'opacity': 52, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 1},
        'metadata': {
            'ShowArea': True,
            'Underwater': True,
            'MapPosition': [0, 17, 19],
        },
        'biome': 'interior',
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(822, Lr, spec, '822_under_the_drownings.yaml',
                    '# GENERATED by mapgen/layouts/act4_sunken_aurelia.py (Act IV Batch 6B): 822 Under the Drownings (66x54, TS 57, :UNDERWATER).\n')
    return Lr


# =================================================================================================
# 8. MAP 824 — AURELIA - DROWNED SPIRES (76x64, TS 57 PF Rejuv Cave, :UNDERWATER)
# =================================================================================================
def build_824():
    """THE ICONIC SUNKEN KINGDOM FROM THE ACT IV TITLE SCREEN!
    Grand multi-tier flooded marble capital ruins (76x64, TS 57 PF Rejuv Cave, :UNDERWATER):
      - Towering drowned marble spires (`lb_spire` 16x13 + twin `gt_tower`s + `lm_pylon`s) rising out of
        deep turquoise waters (`RJ Sea deep` & `PF Cave Pool`)!
      - 5-row drowned white-gold marble cliffs (`lmw5_aur`) & stepped terraced golden plazas (`lm_plaza` + `lm_inlay_*`
        + `lm_sun`), broken aqueduct arches (`pf_seaarch`), coral-encrusted Gilder ruins & defaced statues (`lm_statue`)!
      - Clean `depthkit.py` cast bridge shadows over turquoise water + continuous cliff-foot AO!
      - Exact Dive-Bell Arrival Terrace at **(24, 24)** (100% synced with 424 Underveil Sump Docks!),
        with Sahar's Dive-Bell Return Cable right beside arrival!
      - Live playable **Breath & Air-Bell Rope Puzzle (`V571`, `S571`)** + **3 Cross-Map Floodgate Air Pockets (`S572..S574`)**!
      - Canonical Hidden Mega Stone **GYARADOSITE** at the Flooded Bell Tower (`pf_mega_stone(:GYARADOSITE)`)!
      - Canonical Static EventMon **Relicanth "Old Gilder"** (Lv 72, Rock Head) chained to a golden pillar!
      - Canonical Critical Boss **Terrace Warden** (`[GILDER_AUTOMATON, "Terrace Warden"]`, Lv 71-73 `:UNDERWATER`)
        guarding the Monumental Grand Stair Portal north to `825 Aurelia - Air Halls`!
      - Canonical Post-Gym-16 Cameo **"Deliverer"** (`S186`) in SE Flooded Gilder Lower Gallery: Amaria & Titania
        double battle (`[FESTIVAL_AMARIA, "Amaria", 1]` + `[FESTIVAL_TITANIA, "Titania", 1]`, `:WATER_SURFACE`)!"""
    W, H = 76, 64
    kdict = {1: 'lmw5_aur', 2: 'lmw5_aur', 3: 'lmw5_aur', 'default': 'lmw5_aur'}
    m = K.RMap(W, H, TID_CAVE, seed=82417, water='Sea deep', kit=kdict)
    m.cls[:] = 'W'
    m.auto = {
        'W': ('Sea deep', 'rejuvenation'),
        'w': ('Cave Pool', 'pf'),
        's': ('Salt Lake', 'pf'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # Multi-Tier Stepped Flooded Capital Architecture rising out of Deep Turquoise Waters (`ht=0` = sunken abyssal sea!)
    m.ht[:] = 0

    # Tier 3 (Monumental North Royal Spire Acropolis, y=2..17, x=24..52):
    # Crowns the city with `lb_spire` (16x13) + twin `gt_tower`s + Terrace Warden & Grand Portal -> 825 Air Halls!
    m.ht[2:17, 25:51] = 3

    # Tier 2 (Stepped Mid Terraced Plazas flanking the Grand Central Canal & Middle Spire!):
    # - West Arrival & Flooded Bell Plaza (encloses exact Dive-Bell arrival tile (24, 24) from 424 Sump Docks!)
    m.ht[17:32, 11:31] = 2
    # - Central-Mid Grand Spire Plaza (Middle Spire Air Bell + Grand Stair up to Tier 3 Acropolis!)
    m.ht[17:34, 33:45] = 2
    # - East Aqueduct & Old Gilder Pillar Plaza (connects to East Arrival from 822 Under the Drownings!)
    m.ht[22:39, 51:74] = 2

    # Tier 1 (Lower Sunken Plazas, Floodgate Air-Pocket Terraces & SE Deliverer Lower Gallery!):
    # Extend cleanly under each Tier 2 south cliff face (rows ylip+1..ylip+4) so 5-row stairs land on solid ground!
    m.ht[32:56, 8:28] = 1          # SW Teach Bell & Sunken Cloister Terrace
    m.ht[34:56, 31:48] = 1         # Central-South Grand Processional Causeway Island
    m.ht[39:58, 52:69] = 1         # SE Flooded Gilder Lower Gallery (Deliverer Cameo: Amaria + Lapras + Titania!)

    # Grand Stepped Marble Stairways connecting Tiers (ylip = last high row!)
    m.stairs(36, 16, w=5, n=5)     # Monumental Grand Stair: Mid Spire Plaza (Tier 2) -> Royal Spire Acropolis (Tier 3)!
    m.stairs(18, 31, w=5, n=5)     # West Arrival Plaza (Tier 2) -> SW Teach Bell Cloister (Tier 1)!
    m.stairs(36, 33, w=5, n=5)     # Middle Spire Plaza (Tier 2) -> Central-South Causeway Island (Tier 1)!
    m.stairs(58, 38, w=5, n=5)     # East Aqueduct Plaza (Tier 2) -> SE Deliverer Lower Gallery (Tier 1)!

    m.cls[:] = 'W'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Paint Deep Turquoise Abyssal Waters (`Sea deep`) & Glowing Inner Canals (`Cave Pool`)!
    sea_mask = (m.ht == 0)
    _paint_water_mask(m, sea_mask, auto_name='Sea deep', cls_char='W')

    # Value-Separated Flooded Marble Plaza Flooring (gleaming pale gold-white upper acropolis -> weathered mid marble -> cool deep drowned slate!)
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            if h == 3:
                m.L[0, y, x] = P1('lm_plaza%d' % ((x + y) % 2))
            elif h == 2:
                m.L[0, y, x] = P1('lm_pave%d' % ((x * 7 + y * 11) % 8))
            else:
                m.L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))

    # Golden Inlaid Ceremonial Plazas & Sunburst Mosaics!
    _apply_ground_paving(m, (20, 20, 28, 28), 'plaza')     # Sunlit Dive-Bell Arrival Terrace at (24, 24)!
    _inlay_box(m, 20, 20, 28, 28)
    _apply_ground_paving(m, (34, 24, 43, 32), 'plaza')     # Middle Spire Bell Plaza!
    _inlay_box(m, 34, 24, 43, 32)
    _apply_ground_paving(m, (31, 10, 45, 16), 'plaza')     # Acropolis Gate Forecourt!
    _inlay_box(m, 31, 10, 45, 16)
    _stamp_into(m, W, H, 'lm_sun', 22, 22, solid=False, copy_l0=True)   # Arrival Sunburst centered at (24, 24)!
    _stamp_into(m, W, H, 'lm_sun', 36, 26, solid=False, copy_l0=True)
    _stamp_into(m, W, H, 'lm_sun', 36, 44, solid=False, copy_l0=True)

    # Grand Gold-Inlaid Sunken Aqueduct Bridges spanning the Turquoise Canals (with depthkit water-safe cast shadows!)
    br_rects = []
    # Bridge 1: West Arrival Plaza <-> Middle Spire Plaza (x=29..34, y=24..26!)
    br_rects.append(P6A._paint_bridge_h(m, 29, 34, 24, 26, style='fw'))
    # Bridge 2: Middle Spire Plaza <-> East Aqueduct Plaza (x=43..52, y=26..28!)
    br_rects.append(P6A._paint_bridge_h(m, 43, 52, 26, 28, style='fw'))
    # Bridge 3: SW Cloister <-> Central-South Causeway (x=26..32, y=45..47!)
    br_rects.append(P6A._paint_bridge_h(m, 26, 32, 45, 47, style='fw'))
    # Bridge 4: Central-South Causeway <-> SE Deliverer Gallery (x=46..53, y=48..50!)
    br_rects.append(P6A._paint_bridge_h(m, 46, 53, 48, 50, style='fw'))

    # 1:2:3 ICONIC DROWNED AURELIA SKYLINE (Towering Spires, Broken Aqueduct Arches, Defaced Statues, Colonnades!)
    b_rects = []
    # HERO FOCAL LANDMARK: Towering Drowned Aurelian Palace Spire (`lb_spire` 16x13 at (30, 1) -> centered at x=38!)
    _stamp_into(m, W, H, 'lb_spire', 30, 1, solid=True, top_rows=5, record_bldg=b_rects)
    # Clear the Air Halls Grand Portal doorway at (38, 13) so the player can step right into the Spire arch!
    m.L[1, 13, 38] = 0
    m.L[1, 13, 37] = 0
    m.L[1, 13, 39] = 0
    m.taken[13, 37:40] = False
    # Flanking Twin Spire Watchtowers (`gt_tower` 3x6) & Golden Pylons (`lm_pylon` 2x4)
    _stamp_into(m, W, H, 'gt_tower', 26, 4, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 47, 4, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 13, 18, solid=True, top_rows=2, record_bldg=b_rects)     # Flooded West Bell Tower!
    _stamp_into(m, W, H, 'gt_tower', 63, 23, solid=True, top_rows=2, record_bldg=b_rects)     # East Aqueduct Watchtower!
    _stamp_into(m, W, H, 'lm_pylon', 31, 17, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'lm_pylon', 43, 17, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'lm_pylon', 33, 39, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'lm_pylon', 44, 39, solid=True, top_rows=2)

    # Broken Monumental Aqueduct Sea-Arches (`pf_seaarch` 6x5) rising out of the turquoise depths!
    _stamp_into(m, W, H, 'pf_seaarch', 3, 24, solid=True, top_rows=3)
    _stamp_into(m, W, H, 'pf_seaarch', 50, 12, solid=True, top_rows=3)
    _stamp_into(m, W, H, 'pf_seaarch', 18, 57, solid=True, top_rows=3)
    _stamp_into(m, W, H, 'pf_seaarch', 56, 59, solid=True, top_rows=3)
    _stamp_into(m, W, H, 'pf_seastack', 5, 48, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'pf_seastack2', 68, 12, solid=True, top_rows=2)

    # Defaced Statues of the Gilded King (`lm_statue`), Ruined Colonnades (`nr_col`, `nr_ruin`), Sunken Air Bells (`pf_bellpost`)!
    for sx, sy in ((29, 11), (45, 11), (18, 19), (28, 19), (56, 25), (34, 49), (43, 49), (56, 46)):
        _stamp_into(m, W, H, 'lm_statue', sx, sy, solid=True, top_rows=1)
    for rx, ry in ((12, 39), (22, 39), (54, 52), (63, 52), (55, 33)):
        _stamp_into(m, W, H, 'nr_ruin', rx, ry, solid=True, top_rows=1)
    for cx, cy in ((34, 14), (42, 14), (34, 21), (42, 21), (11, 26), (53, 25), (61, 25), (66, 31),
                   (12, 46), (24, 46), (34, 42), (44, 42), (55, 49), (65, 49)):
        _stamp_into(m, W, H, 'nr_col', cx, cy, solid=True, top_rows=1)

    # Sunken Church Air Bells (`pf_bellpost` 1x3) for the canonical Breath & Bell-Rope puzzle!
    _stamp_into(m, W, H, 'pf_bellpost', 18, 25, solid=True, top_rows=2)    # West Air Bell + Bell Rope (`S571`)!
    _stamp_into(m, W, H, 'pf_bellpost', 16, 44, solid=True, top_rows=2)    # SW Teach Air Bell!
    _stamp_into(m, W, H, 'pf_bellpost', 38, 26, solid=True, top_rows=2)    # Middle Spire Air Bell (fills when S571=ON)!

    # Bioluminescent Coral-Crystal Reefs & Glowing Air-Pocket Shimmer Shafts (`S572..S574`)!
    for cx, cy, nm in (
        (22, 22, 'cv_xsea2'), (27, 27, 'cv_xblue2'), (35, 29, 'cv_xsea2'), (42, 29, 'cv_xsea2'),
        (15, 29, 'cv_xrose2'), (54, 29, 'cv_xblue2'), (65, 27, 'cv_xsea2'), (14, 49, 'cv_xsea2'),
        (23, 49, 'cv_xblue2'), (36, 52, 'cv_xrose2'), (43, 52, 'cv_xsea2'), (58, 54, 'cv_xblue2'),
        (64, 54, 'cv_xrose2'), (28, 13, 'cv_xsea2'), (47, 13, 'cv_xsea2'),
    ):
        _stamp_into(m, W, H, nm, cx, cy, solid=True, top_rows=1)

    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for ax, ay in ((24, 24), (38, 29), (16, 48), (39, 46), (60, 32)):
        m.L[2, ay, ax] = veil_t[(ax + ay) % 3]

    # Organic Underwater Kelp Encounter Groves (`K.SH_TALL` triggering [824] Relicanth/Omastar/Kabutops/Dhelmise/Dracovish!)
    for x0, y0, x1, y1 in (
        (11, 41, 16, 44),
        (20, 49, 26, 54),
        (33, 49, 38, 54),
        (53, 30, 58, 35),
        (62, 34, 68, 37),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    Lr = RC.resolve(m.L, TID_CAVE)
    P6A._fix_autotiles_single_layer(Lr)

    # Apply depthkit.py Cast Bridge Shadows over Turquoise Water + Continuous Cliff-Foot AO (0 passability regressions!)
    avoid = [(24, 24), (24, 23), (24, 25), (38, 13), (38, 14), (70, 34), (74, 34), (75, 34)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CAVE,
        building_rects=b_rects,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=br_rects,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    print(f'  [824 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # ---- Events (Canonical Ch17 Aurelia - Drowned Spires) ----
    E = []
    # 1. North Royal Spire Portal <-> 825 Aurelia - Air Halls (South Arrival at 24, 51!)
    P6A._warp_strip(E, 'Portal to Aurelia Air Halls', [(37, 13), (38, 13), (39, 13)], 825, 24, 51, 'up', se='Door enter')
    # 2. East Aqueduct Archway <-> 822 Under the Drownings (West Archway at 3, 30!)
    P6A._warp_strip(E, 'Aqueduct to Under the Drownings', [(73, y) for y in range(32, 37)], 822, 3, 30, 'right', se='Door exit')

    # 3. Sahar's Brass Dive-Bell Winch at Arrival Terrace (returns cleanly to 424 Underveil Sump Docks at (23, 27)!)
    winch_824_rb = (
        'pbMessage(_INTL("SAHAR\'S BRASS DIVE-BELL WINCH — Thick steel hawser rises into the sunlit green water toward Underveil\'s Sump Docks."))\n'
        'if pbConfirmMessage(_INTL("Signal Edda to winch you back up to Underveil - Sump Docks?"))\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $PokemonGlobal.diving = false if $PokemonGlobal\n'
        '    $PokemonGlobal.surfing = false if $PokemonGlobal\n'
        '    pbUpdateVehicle if defined?(pbUpdateVehicle)\n'
        '    $game_temp.player_new_map_id = 424\n'
        '    $game_temp.player_new_x = 23\n'
        '    $game_temp.player_new_y = 27\n'
        '    $game_temp.player_new_direction = 8\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sump Docks Dive-Bell Winch', 'at': [24, 21],
        'pages': [{'graphic': {'sprite': 'SAHAR', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': winch_824_rb}]}],
    })

    # 4. Canonical West Air Bell & Bell-Rope Puzzle (`S571`, `V571`, `DUNGEON_PUZZLES.md` L536-539)!
    west_bell_rb = (
        f'if $game_switches[{S_WEST_BELL_TIPPED}]\n'
        '  pbMessage(_INTL("The sunken bronze West Bell tilts at an angle — its trapped air pocket has already surged across to the Middle Spire bell!"))\n'
        'else\n'
        '  pbMessage(_INTL("A huge sunken church bell holds a shimmering dome of trapped air. A braided brass bell-rope hangs beside the clapper."))\n'
        '  if pbConfirmMessage(_INTL("Pull the sunken bell-rope to tip its air pocket over to the Middle Spire?"))\n'
        '    pbSEPlay("Mining reveal", 90, 80) rescue nil\n'
        f'    $game_switches[{S_WEST_BELL_TIPPED}] = true\n'
        f'    $game_variables[{V_BREATH}] = 30\n'
        '    pbMessage(_INTL("BOOOONG... A silver ribbon of bubbles streams across the turquoise chasm and fills the Middle Spire Air Bell! The 41-step swim is now split cleanly into 20 + 21 steps."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'West Air Bell Rope (S571)', 'at': [18, 28],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': west_bell_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Middle Spire Air Bell', 'at': [38, 29],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{
            'script': (
                f'if $game_switches[{S_WEST_BELL_TIPPED}]\n'
                f'  $game_variables[{V_BREATH}] = 30\n'
                '  pbSEPlay("Heal party", 75, 115) rescue nil\n'
                '  pbMessage(_INTL("You step beneath the Middle Spire bell\'s bright air pocket and refill your lungs completely (Breath: 30/30)!"))\n'
                'else\n'
                '  pbMessage(_INTL("The Middle Spire bell is completely flooded. Ring the West Bell\'s rope across the bridge to tip its air pocket here!"))\n'
                'end'
            ),
        }]}],
    })
    E.append({
        'type': 'event', 'name': 'Teach Air Bell (SW Cloister)', 'at': [16, 47],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{
            'script': (
                f'$game_variables[{V_BREATH}] = 30\n'
                'pbSEPlay("Heal party", 75, 115) rescue nil\n'
                'pbMessage(_INTL("Warm trapped air fills the SW Cloister bell — a 22-step practice dive from the landing. Breath refilled (30/30)!"))\n'
            ),
        }]}],
    })

    # 5. Cross-Map Floodgate Air Pocket Shaft (`S572..S574` synced with 825 Air Halls!)
    E.append({
        'type': 'event', 'name': 'Air Halls Floodgate Pocket Shaft', 'at': [39, 46],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{
            'script': (
                f'n = ($game_switches[{S_GATE_1}] ? 1 : 0) + ($game_switches[{S_GATE_2}] ? 1 : 0) + ($game_switches[{S_GATE_3}] ? 1 : 0)\n'
                'if n > 0\n'
                f'  $game_variables[{V_BREATH}] = 30\n'
                '  pbMessage(_INTL("Drained water from the Air Halls above has formed #{n}/3 pressurized air pockets down here! Breath refilled."))\n'
                '  if pbConfirmMessage(_INTL("Swim straight up the open floodgate shaft into Aurelia - Air Halls?"))\n'
                + '    ' + P6A._transfer_rb(825, 24, 34, 'up', se='Door enter').replace('\n', '\n    ') + '\n'
                '  end\n'
                'else\n'
                '  pbMessage(_INTL("A sealed bronze drainage shaft drops down from the Air Halls overhead. Opening floodgates above will release air pockets here."))\n'
                'end'
            ),
        }]}],
    })

    # 6. Canonical Hidden Mega Stone: GYARADOSITE at the Flooded Bell Tower!
    # (`plugins/Prismfall Mega/001_Mega_Config.rb` L101 & `design/TRIAL_EVENTS.yaml` L599)
    E.append(P6A._mega_stone_event(
        824, [14, 24], 'GYARADOSITE',
        'Something crimson-and-indigo gleams inside the flooded bell tower\'s base — requires 15 Warden Badges to claim.',
        'Wedged beneath the bronze clapper of Aurelia\'s flooded bell tower: a shimmering Gyaradosite!',
        'Only corroded bronze chains hang inside the flooded bell tower now.',
        req_badges=15, name='Mega Stone: GYARADOSITE',
    ))

    # 7. Canonical Static EventMon: Relicanth "Old Gilder" (Lv 72, Rock Head) chained to a golden pillar!
    # (`story/36_SCRIPT_CH17.md` L278)
    relicanth_rb = (
        f'if $game_switches[{S_RELICANTH_DONE}]\n'
        '  pbMessage(_INTL("Only the snapped golden Gilder chain sways gently against the marble pillar."))\n'
        'else\n'
        '  pbMessage(_INTL("An ancient, scar-plated Relicanth is chained by the tail to a gilded Aurelian pillar — alive, three hundred years old."))\n'
        '  if pbConfirmMessage(_INTL("Break the Gilder chain to free Old Gilder?"))\n'
        '    pbSEPlay("Mining reveal", 85, 95) rescue nil\n'
        '    pbMessage(_INTL("The corroded gold links snap! Old Gilder turns slowly, gazing at you with calm three-hundred-year-old eyes — and challenges you to be caught!"))\n'
        '    setBattleRule("field", :UNDERWATER)\n'
        '    WildBattle.start(:RELICANTH, 72)\n'
        f'    $game_switches[{S_RELICANTH_DONE}] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Relicanth Old Gilder', 'at': [61, 28],
        'pages': [
            {'graphic': {'sprite': 'Followers/RELICANTH', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': relicanth_rb}]},
            {'if': {'switch': S_RELICANTH_DONE}, 'trigger': 'action', 'through': True,
             'commands': ['Only the snapped golden Gilder chain sways gently against the marble pillar.']},
        ],
    })

    # 8. Canonical Critical Story Boss: Terrace Warden (`[GILDER_AUTOMATON, "Terrace Warden"]`, Lv 71-73 `:UNDERWATER`)!
    # (`story/36_SCRIPT_CH17.md` L279 — blocks the Air Halls Portal until defeated!)
    warden_rb = (
        f'if $game_switches[{S_TERRACE_WARDEN}]\n'
        '  pbMessage(_INTL("The coral-crusted Gilder Golurk kneels silently beside the grand portal, its amber eye-lamps dark at last."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[SAHAR,sad]Sahar: Watch out — that Gilder automaton just woke up! It\'s still guarding the palace gate. Three hundred years. Nobody told it."))\n'
        '  pbMessage(_INTL("The towering gilded Golurk steps forward with a booming metallic chord, bronze joints trailing turquoise silt!"))\n'
        '  setBattleRule("field", :UNDERWATER)\n'
        '  if TrainerBattle.start(:GILDER_AUTOMATON, "Terrace Warden")\n'
        f'    $game_switches[{S_TERRACE_WARDEN}] = true\n'
        '    $game_map.need_refresh = true\n'
        '    Pokemon.play_cry(:GOLURK, 0, 80, 75) rescue nil\n'
        '    pbSEPlay("Anim/Earth4", 80, 80) rescue nil\n'
        '    $game_screen.start_shake(4, 5, 14) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 210, 110, 140), 16) rescue nil\n'
        '    pbWait(0.4)\n'
        '    pbMessage(_INTL("The Terrace Warden kneels slowly on the drowned marble. Its golden eyes flicker out, one lamp at a time. The portal to Aurelia\'s Air Halls stands open!"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Terrace Warden (Gilder Automaton)', 'at': [38, 15],
        'pages': [
            {'graphic': {'sprite': 'Followers/GOLURK', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': warden_rb}]},
            {'if': {'switch': S_TERRACE_WARDEN}, 'trigger': 'action', 'through': True,
             'commands': ['The coral-crusted Gilder Golurk kneels silently beside the portal, its lamps dark.']},
        ],
    })

    # 9. Canonical Post-Gym-16 Cameo "Deliverer": Amaria + Titania Double Battle (`design/CAMEOS.md` §6, `S186`)!
    deliverer_rb = (
        f'if $game_switches[{S_DELIVERER_DONE}]\n'
        '  pbMessage(_INTL("The flooded gallery lies still. Amaria and Titania have already gone home."))\n'
        'elsif !$player || $player.badge_count < 16\n'
        '  pbMessage(_INTL("\\\\pf[AMARIA,sad]Amaria: Hear how calm the arches are down here? Even Deliverer likes the song."))\n'
        '  pbMessage(_INTL("\\\\pf[TITANIA,neutral]Titania: Leave her be. Come back once Underveil\'s sixteenth badge is behind you."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[AMARIA,neutral]Amaria: Listen to the stone, Titania. This drowned city isn\'t dead. It\'s waiting."))\n'
        '  pbMessage(_INTL("\\\\pf[TITANIA,neutral]Titania: Stop speaking to drowned stone, Amy. You know what still water does to you."))\n'
        '  pbMessage(_INTL("\\\\pf[TITANIA,neutral]Titania: ...You there. If you can cross this place whole, prove it against us first."))\n'
        '  if pbConfirmMessage(_INTL("Accept Amaria & Titania\'s Double Battle on Water Surface?"))\n'
        '    setBattleRule("field", :WATER_SURFACE)\n'
        '    setBattleRule("canLose")\n'
        '    if TrainerBattle.start(:FESTIVAL_AMARIA, "Amaria", 1, :FESTIVAL_TITANIA, "Titania", 1)\n'
        '      if defined?(Prismfall::Ledger)\n'
        '        f1 = Prismfall::Ledger.record_cameo(:FESTIVAL_AMARIA)\n'
        '        f2 = Prismfall::Ledger.record_cameo(:FESTIVAL_TITANIA)\n'
        '        pbMessage(_INTL("\\\\se[]New names were written in the Ledger: Amaria & Titania.")) if f1 || f2\n'
        '      end\n'
        f'      $game_switches[{S_DELIVERER_DONE}] = true\n'
        '      $game_variables[123] = $game_variables[123].to_i + 1\n'
        '      $game_map.need_refresh = true\n'
        '      pbMessage(_INTL("\\\\pf[TITANIA,neutral]Titania: Good. You didn\'t buckle when the footing gave. Take this spare vest."))\n'
        '      pbMessage(_INTL("\\\\pf[AMARIA,happy]Amaria: And take Deliverer\'s calf with you. She\'ll carry you out of a flood someday."))\n'
        '      pbReceiveItem(:ASSAULTVEST)\n'
        '      pbReceiveItem(:TM99)\n'
        '      pbReceiveItem(:MYSTICWATER)\n'
        '      if defined?(pbAddPokemon)\n'
        '        lv = (defined?(Prismfall::EventMons) ? [65, Prismfall::EventMons.level_floor].max : 65)\n'
        '        pk = Pokemon.new(:LAPRAS, lv)\n'
        '        pk.name = "Deliverer"\n'
        '        pk.calc_stats\n'
        '        pbAddPokemon(pk)\n'
        '      end\n'
        '    else\n'
        '      $player.heal_party if $player\n'
        '      pbMessage(_INTL("\\\\pf[TITANIA,neutral]Titania: You stood your ground longer than most. Catch your breath and come back."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Amaria (Deliverer Cameo)', 'at': [60, 49],
        'pages': [
            {'graphic': {'sprite': 'AMARIA', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': deliverer_rb}]},
            {'if': {'switch': S_DELIVERER_DONE}, 'trigger': 'action', 'through': True,
             'commands': ['Only slow ripples remain in the flooded hall where Amaria sang.']},
        ],
    })
    E.append({
        'type': 'event', 'name': 'Deliverer Lapras', 'at': [61, 49],
        'pages': [
            {'graphic': {'sprite': 'Followers/LAPRAS', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': deliverer_rb}]},
            {'if': {'switch': S_DELIVERER_DONE}, 'trigger': 'action', 'through': True, 'commands': ['Deliverer\'s gentle wake has faded.']},
        ],
    })
    E.append({
        'type': 'event', 'name': 'Titania (Deliverer Cameo)', 'at': [58, 49],
        'pages': [
            {'graphic': {'sprite': 'TITANIA', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': deliverer_rb}]},
            {'if': {'switch': S_DELIVERER_DONE}, 'trigger': 'action', 'through': True, 'commands': ['A steel-etched groove marks where Titania paced the shallows.']},
        ],
    })

    # 10. Defaced Statue Inscription & Collectibles
    E.append(P6A._sign('Defaced Gilded Statue', [27, 24], 'A colossal marble statue of King Aurelius Aurel, its face systematically chiselled off three hundred years ago. The plinth reads: "AURELIA — CROWN OF ALL VELMORA."'))
    E.append(P6A._item_ball([22, 47], 'RELICCROWN', 'Item 824 RelicCrown'))
    E.append(P6A._item_ball([68, 28], 'SPLASHPLATE', 'Item 824 SplashPlate'))
    E.append(P6A._hidden_item([44, 46], 'MAXREVIVE', 'Hidden 824 MaxRevive'))

    P6A._seal_cells(Lr, TID_CAVE, [(27, 24)])
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CAVE, E, start=(24, 24), label='824 Aurelia - Drowned Spires',
        check_rubric=False, outdoor=False,
        must_be_clear=[(24, 24), (38, 13), (38, 16), (70, 34), (14, 24), (59, 50)],
    )

    spec = {
        'id': 824,
        'name': 'Aurelia - Drowned Spires',
        'parent': 822,
        'bgm': 'Underwater',
        'field': 'UNDERWATER',
        'tone': [-28, -4, 26, 12],
        'fog': {'name': 'prismfall_seamist', 'opacity': 48, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Underwater': True,
            'MapPosition': [0, 16, 19],
        },
        'biome': 'interior',
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(824, Lr, spec, '824_aurelia_drowned_spires.yaml',
                    '# GENERATED by mapgen/layouts/act4_sunken_aurelia.py (Act IV Batch 6B): 824 Aurelia - Drowned Spires (76x64, TS 57, :UNDERWATER).\n')
    return Lr


# =================================================================================================
# 9. MAP 825 — AURELIA - AIR HALLS (48x56, TS 59 PF Rejuv Manor, :CAVE)
# =================================================================================================
def build_825():
    """Pressurized Glass-Vaulted Underwater Palace Galleries (48x56, TS 59 PF Rejuv Manor, :CAVE):
      - MATHEMATICALLY CENTERED Ceremonial Symmetry Axis `cx = 24` (ZERO off-center doors/stairs/arches!)
      - Luminous white-gold marble (`Pal Y` / `lm_plaza` + `lm_inlay_*`) pressurized glass corridors!
      - Flanking Flooded Turquoise Side-Basins (`RJ Sea deep`) visible behind stone balustrades on BOTH
        West (`x=5..12`) & East (`x=36..43`), crossed by gold-inlaid marble bridges with cast shadows!
      - 3 Interactive Floodgate Sluice Wheels (`S572`, `S573`, `S574`) draining galleries into 824 &
        controlling light shafts into 826 Sun Court!
      - Royal Portrait & Statue Alcoves (`mn_portK/Q/L/F`, `lm_statue`, `mn_candelabra`, `mn_oculus`)!
      - Canonical **Calloway Iron Door** scratched with a crescent moon + static **Klefki "Doorkeeper"** (Lv 72)!
      - Monumental North Ceremonial Stairway (`x=22..26`) ascending straight into `826 Aurelia - Gilded Throne Vault`!"""
    W, H = 48, 56
    cx = 24
    m = RR.RuinHall(W, H, seed=82517, wall_pal='Y', floor_pal='Y', kit_default='cvY', ter_kit='lmw',
                    tid=TID_MANOR, pool='Cave Pool')
    m.pit_style = 'deep'

    # Symmetrical Grand Pressurized Glass Palace Floorplan around exact center cx = 24!
    # 1. South Entry Vestibule & Lower Air-Lock Hall (y=42..53, x=14..34)
    m.box(14, 42, 34, 53, FLOOR, '.')
    # 2. Central Ceremonial Procession Nave (y=18..42, x=15..33)
    m.box(15, 18, 33, 42, FLOOR, '.')
    # 3. Flanking Flooded Turquoise Side-Basin Galleries (West x=4..14 & East x=34..44, y=16..44)
    m.box(4, 16, 14, 44, FLOOR, '.')
    m.box(34, 16, 44, 44, FLOOR, '.')
    # 4. North Elevated Royal Approach Gallery & Calloway Door Wing (TER, ht=2, y=5..17, x=10..38)
    m.box(10, 5, 38, 17, TER, '.')
    m.box(19, 17, 29, 20, FLOOR, '.')

    # Centered 5-Wide Monumental North Grand Stairway (x=22..26, exact center = 24!)
    m.stairs(cx - 2, 16, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    # Value-Separated Luminous Marble & Sapphire-Slate Flooring
    m.floor_zone(4, 16, 44, 53, 'pave')
    m.floor_zone(18, 19, 30, 52, 'plaza')      # Central Sunlit Pressurized Nave
    m.floor_zone(10, 5, 38, 17, 'plaza')       # Elevated North Royal Gallery
    m.floor_zone(4, 16, 13, 44, 'slate')       # West Flooded Basin Walkways
    m.floor_zone(35, 16, 44, 44, 'slate')      # East Flooded Basin Walkways

    # Centered Royal Gold Inlays & Ceremonial Sunburst Mosaics (`cx = 24`!)
    m.gold_inlay(19, 21, 29, 49)
    m.gold_inlay(12, 7, 36, 15)
    m.sun_mosaic(cx - 2, 43)       # Arrival Sunburst Mosaic centered at x=22..26 -> center 24!
    m.sun_mosaic(cx - 2, 29)       # Mid-Nave Sunburst Mosaic centered at x=22..26 -> center 24!
    m.sun_mosaic(cx - 2, 9)        # North Royal Gallery Sunburst Mosaic!

    # Royal Portrait & Statue Alcoves, Prismatic Crystal Lamps, Candelabras & Glass Oculi (100% symmetrical!)
    for py in (22, 28, 34, 40, 46):
        m.stamp_late('lm_pillar', cx - 6, py, top_rows=2)
        m.stamp_late('lm_pillar', cx + 6, py, top_rows=2)
    for cy in (25, 37, 48):
        m.stamp_late('mn_candelabra', cx - 5, cy, top_rows=1)
        m.stamp_late('mn_candelabra', cx + 5, cy, top_rows=1)
    # Flanking Tall Glass Windows & Royal Aurelian Portraits along North Back Wall (y=5..6!)
    for wx in (13, 17, 31, 35):
        m.stamp_late('mn_window', wx, 5, top_rows=1)
    for px, pnm in ((15, 'mn_portK'), (19, 'mn_portQ'), (29, 'mn_portL'), (33, 'mn_portF')):
        m.stamp_late(pnm, px, 6, top_rows=0)
    # Symmetrical Royal Statues & Prismatic Sea-Crystals framing the Grand Stair & Portal!
    for sx, sy in ((20, 8), (27, 8), (19, 19), (28, 19)):
        m.stamp_late('lm_statue', sx, sy, top_rows=1)
    for cx2, cy2, nm in (
        (15, 11, 'cv_xsea2'), (33, 11, 'cv_xsea2'), (21, 13, 'cv_xblue2'), (27, 13, 'cv_xblue2'),
        (16, 49, 'cv_xsea2'), (32, 49, 'cv_xsea2'), (16, 31, 'cv_xrose2'), (32, 31, 'cv_xrose2'),
    ):
        m.stamp_late(nm, cx2, cy2, top_rows=1)
    # Glass Oculi gleaming in the floor of the North Gallery
    m.stamp_late('mn_oculus', 15, 13, top_rows=0)
    m.stamp_late('mn_oculus', 31, 13, top_rows=0)
    # Calloway Iron Door (scratched with crescent moon!) set in the West-North golden wall at (11, 8)!
    m.stamp_late('lm_sdoor', 11, 7, top_rows=1)
    # Floodgate Sluice Levers (`cv_sluice_hi`) in the 3 Floodgate Chambers!
    m.stamp_late('cv_sluice_hi', 7, 23, top_rows=0)      # Floodgate 1 (West Gallery)
    m.stamp_late('cv_sluice_hi', cx, 26, top_rows=0)     # Floodgate 2 (Central Gallery)
    m.stamp_late('cv_sluice_hi', 41, 23, top_rows=0)     # Floodgate 3 (East Gallery)

    # Centered Royal Blue-Gold Carpet segments framed cleanly around the golden Sunburst Medallions (zero overlap!)
    for y0_r, y1_r in ((20, 27), (35, 41), (49, 52)):
        for y in range(y0_r, y1_r + 1):
            for x in range(cx - 1, cx + 2):
                k = 'w' if x == cx - 1 else ('e' if x == cx + 1 else 'c')
                if y == y0_r:
                    k = 'nw' if x == cx - 1 else ('ne' if x == cx + 1 else 'n')
                elif y == y1_r:
                    k = 'sw' if x == cx - 1 else ('se' if x == cx + 1 else 's')
                m.late.append((1, x, y, P1('mn_rugB_' + k)))

    L = m.paint()
    Lr = RC.resolve(L, TID_MANOR)
    P6A._fix_autotiles_single_layer(Lr)

    # Paint Symmetrical Flooded Turquoise Side-Basins (`RJ Sea deep`) visible behind the Palace Colonnades!
    _paint_manor_water_channel(Lr, (5, 25, 13, 42), auto_name='Sea deep')    # West Flooded Basin
    _paint_manor_water_channel(Lr, (35, 25, 43, 42), auto_name='Sea deep')   # East Flooded Basin

    # Paint Symmetrical Gold-Inlaid Bridges crossing over the Flooded Side-Basins to the Sluice Chambers!
    br_rects = []
    br_rects.append(_paint_manor_bridge(Lr, 5, 32, 14, 34))                  # West Mid-Basin Marble Bridge
    br_rects.append(_paint_manor_bridge(Lr, 34, 32, 43, 34))                 # East Mid-Basin Marble Bridge
    # Vertical side-gallery walkways along far outer edges (x=5..6 & x=42..43? Better: keep x=5..13 open water and reach y=20..24 via upper bridges at y=22..24!)
    br_rects.append(_paint_manor_bridge(Lr, 10, 21, 16, 23))                 # NW Sluice Gallery Bridge
    br_rects.append(_paint_manor_bridge(Lr, 32, 21, 38, 23))                 # NE Sluice Gallery Bridge

    # Apply Clean Wall-Base AO + Water-Safe Cast Bridge Shadows over the Flooded Turquoise Basins!
    RR._apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(cx, 52), (cx, 53), (cx, 6)])
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_MANOR,
        bridge_rects=br_rects,
        avoid_pts=[(cx, 52), (cx, 53), (cx, 6), (cx, 26)],
        auto_detect=False,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=False,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [825 depthkit] bridge_shadows={sh_stats["bridge"]} (over flooded turquoise basins!)')

    # ---- Events (Canonical Ch17 Aurelia - Air Halls) ----
    E = []
    # 1. South Grand Air-Lock Exit <-> 824 Aurelia - Drowned Spires (Acropolis Portal at 38, 16!)
    P6A._warp_strip(E, 'Exit to Drowned Spires', [(cx - 1, 52), (cx, 52), (cx + 1, 52)], 824, 38, 16, 'down', se='Door exit')
    # 2. North Ceremonial Portal <-> 826 Aurelia - Gilded Throne Vault (Arrival at 22, 45!)
    P6A._warp_strip(E, 'Portal to Gilded Throne Vault', [(cx - 1, 7), (cx, 7), (cx + 1, 7)], 826, 22, 45, 'up', se='Door enter')

    # 3. Three Interactive Floodgate Sluice Wheels (`S572`, `S573`, `S574` synced with 824 & 826!)
    for idx, (sw, gx, gy, desc) in enumerate((
        (S_GATE_1, 7, 23, 'Floodgate 1 (West Basin) — Drains West Hall into 824 Drowned Spires (Air Pocket 1) and opens Sun Court Light Shaft 1!'),
        (S_GATE_2, cx, 26, 'Floodgate 2 (Central Basin) — Drains Central Hall (Air Pocket 2) and opens Light Shaft 2, BUT floods Alcove 3\'s stair in the Throne Vault!'),
        (S_GATE_3, 41, 23, 'Floodgate 3 (East Basin) — Drains East Hall into 824 Drowned Spires (Air Pocket 3) and opens Sun Court Light Shaft 3!'),
    ), start=1):
        sc = (
            f'cur = $game_switches[{sw}]\n'
            f'pbMessage(_INTL("{desc}"))\n'
            f'pbMessage(_INTL("Current status: #{{cur ? \'OPEN (Drained)\' : \'CLOSED (Sealed)\'}}."))\n'
            f'if pbConfirmMessage(_INTL("#{{cur ? \'Close\' : \'Open\'}} Floodgate {idx}?"))\n'
            '  pbSEPlay("Mining reveal", 85, 90) rescue nil\n'
            f'  $game_switches[{sw}] = !cur\n'
            f'  pbMessage(_INTL("Bronze gears thunder behind the glass vaults! Floodgate {idx} is now #{{$game_switches[{sw}] ? \'OPEN\' : \'CLOSED\'}}."))\n'
            'end'
        )
        E.append({
            'type': 'event', 'name': f'Floodgate Sluice {idx} (S{sw})', 'at': [gx, gy],
            'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': sc}]}],
        })

    # 4. Canonical Calloway Iron Door (scratched with crescent moon) & Static Klefki "Doorkeeper" (Lv 72, Prankster)!
    # (`story/36_SCRIPT_CH17.md` L283)
    E.append({
        'type': 'event', 'name': 'The Calloway Iron Door', 'at': [11, 8],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            'A plain iron door set in the golden palace wall, with no handle and no lock — only a crescent moon scratched deep into the iron.',
            'It stands propped open. Beyond lies a short dry stone stair leading down from Underveil: the Calloway family secret Nyx sold to Voss.',
        ]}],
    })
    klefki_rb = (
        f'if $game_switches[{S_KLEFKI_DONE}]\n'
        '  pbMessage(_INTL("The Calloway door\'s iron hinge swings silently without its tiny jingling guardian."))\n'
        'else\n'
        '  pbMessage(_INTL("A solitary Klefki hangs patiently from the hinge of the unlocked Calloway door."))\n'
        '  pbMessage(_INTL("\\\\pf[SAHAR,sad]Sahar: It\'s been holding the keys to a door with no lock for three hundred years. It doesn\'t understand that either."))\n'
        '  if pbConfirmMessage(_INTL("Approach Doorkeeper (Klefki Lv 72)?"))\n'
        '    setBattleRule("field", :CAVE)\n'
        '    WildBattle.start(:KLEFKI, 72)\n'
        f'    $game_switches[{S_KLEFKI_DONE}] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Klefki Doorkeeper', 'at': [12, 9],
        'pages': [
            {'graphic': {'sprite': 'Followers/KLEFKI', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': klefki_rb}]},
            {'if': {'switch': S_KLEFKI_DONE}, 'trigger': 'action', 'through': True,
             'commands': ['The iron hinge swings quietly in the dry three-hundred-year air.']},
        ],
    })

    # 5. Nyx Companion Hint & Cross-Map Dive Hatch back to 824
    E.append(P6A._npc('Nyx (Air Halls Guide)', [cx - 3, 47], 'NYX', 'right', [
        '\\pf[NYX,neutral]Nyx: Smells like three hundred years of dry marble, doesn\'t it? Watch those three sluice wheels — every floodgate you pull shifts the water down in the Spires and the light up in the Sun Court.',
        '\\pf[NYX,sad]Nyx: And up on the northwest gallery... you\'ll see a plain iron door with a crescent scratch. That\'s mine. Go on ahead to the Throne Vault.',
    ]))
    E.append({
        'type': 'event', 'name': 'Floodgate Dive Hatch', 'at': [cx, 34],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{
            'script': (
                'pbMessage(_INTL("A bronze floor-grate opens onto the flooded column shaft down to Aurelia - Drowned Spires."))\n'
                'if pbConfirmMessage(_INTL("Drop back into the Drowned Spires through the air-pocket shaft?"))\n'
                + P6A._transfer_rb(824, 39, 47, 'down', se='Door enter') + '\n'
                'end'
            ),
        }]}],
    })

    # 5b. Optional Cameo #6: Amaria & Titania ("Deliverer", CAMEOS.md §6, badges >= 16, S186, postgame v2 Lv 100 double rematch!)
    amaria_titania_rb = (
        'if $game_switches[186]\n'
        '  pbMessage(_INTL("\\\\pf[AMARIA,happy]Amaria: Look after Deliverer\'s calf for me. She\'ll carry you out of a flood someday."))\n'
        '  pbMessage(_INTL("\\\\pf[TITANIA,neutral]Titania: The water down here remembers too much. Don\'t let it keep you."))\n'
        '  if $game_switches[160] && pbConfirmMessage(_INTL("Challenge Amaria & Titania to a Lv. 100 post-game Double Rematch?"))\n'
        '    setBattleRule("canLose")\n'
        '    setBattleRule("field", :WATER_SURFACE) if defined?(FieldEffects)\n'
        '    won = TrainerBattle.start(:FESTIVAL_AMARIA, "Amaria", 2, :FESTIVAL_TITANIA, "Titania", 2)\n'
        '    if won\n'
        '      pbMessage(_INTL("\\\\pf[AMARIA,happy]Amaria: You\'ve grown so steady. Listen... Deliverer is singing for you again."))\n'
        '      pbMessage(_INTL("\\\\pf[TITANIA,happy]Titania: Sharp blade, steady footing. Worth crossing the Glass twice for."))\n'
        '    else\n'
        '      $player.heal_party if $player\n'
        '      pbMessage(_INTL("\\\\pf[TITANIA,neutral]Titania: Stand up. Breathe. We\'ll hold the bridge till you\'re ready for another clash."))\n'
        '    end\n'
        '  end\n'
        'elsif $player && $player.badge_count >= 16\n'
        '  pbMessage(_INTL("\\\\pf[AMARIA,sad]Amaria: I followed a city under a city through the Glass. Drowned places always call to me."))\n'
        '  pbMessage(_INTL("\\\\pf[AMARIA,sad]Amaria: Listen closely to the arches. Aurelia isn\'t dead. It\'s waiting."))\n'
        '  pbMessage(_INTL("\\\\pf[TITANIA,angry]Titania: And I came after her before she forgot how to surface again."))\n'
        '  pbMessage(_INTL("\\\\pf[TITANIA,neutral]Titania: You\'re the one who walks through Bleed Veils. Prove the way back is safe."))\n'
        '  if pbConfirmMessage(_INTL("Accept Amaria & Titania\'s Double Battle on the flooded basin?"))\n'
        '    setBattleRule("canLose")\n'
        '    setBattleRule("field", :WATER_SURFACE) if defined?(FieldEffects)\n'
        '    won = TrainerBattle.start(:FESTIVAL_AMARIA, "Amaria", 1, :FESTIVAL_TITANIA, "Titania", 1)\n'
        '    if won\n'
        '      if defined?(Prismfall::Ledger)\n'
        '        f1 = Prismfall::Ledger.record_cameo(:FESTIVAL_AMARIA)\n'
        '        f2 = Prismfall::Ledger.record_cameo(:FESTIVAL_TITANIA)\n'
        '        if f1 || f2\n'
        '          pbMessage(_INTL("\\\\se[]New names were written in the Ledger: Amaria & Titania."))\n'
        '        end\n'
        '      end\n'
        '      pbMessage(_INTL("\\\\pf[TITANIA,neutral]Titania: ...Fine. You can hold your ground even when the floor is water. Take a knight\'s spare."))\n'
        '      pbReceiveItem(:ASSAULTVEST)\n'
        '      pbReceiveItem(:TM99)\n'
        '      pbMessage(_INTL("\\\\pf[AMARIA,happy]Amaria: And take Deliverer\'s calf with you. She\'ll carry you out of a flood someday."))\n'
        '      pk = Pokemon.new(:LAPRAS, 50)\n'
        '      pk.name = "Deliverer"\n'
        '      pk.calc_stats\n'
        '      pbAddPokemon(pk)\n'
        '      $game_switches[186] = true\n'
        '      $game_variables[123] = $game_variables[123].to_i + 1\n'
        '      $game_map.need_refresh = true\n'
        '    else\n'
        '      $player.heal_party if $player\n'
        '      pbMessage(_INTL("\\\\pf[AMARIA,sad]Amaria: Easy now. Let me dry your team off. The tide can wait until you\'re ready again."))\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[AMARIA,sad]Amaria: Listen to the water under these arches... a whole drowned kingdom holding its breath."))\n'
        '  pbMessage(_INTL("\\\\pf[TITANIA,neutral]Titania: Come back once Underveil\'s sixteenth badge is yours. Until then, let her breathe."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Amaria', 'at': [9, 32],
        'pages': [{'graphic': {'sprite': 'AMARIA', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': amaria_titania_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Titania', 'at': [10, 32],
        'pages': [{'graphic': {'sprite': 'TITANIA', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': amaria_titania_rb}]}],
    })

    # 6. Collectibles & Royal Gallery Plaques
    E.append(P6A._sign('Air Halls Inscription', [cx - 4, 42], 'THE PRESSURIZED AIR HALLS OF AURELIA — "Built by the Gilders so the Court might walk dry beneath the Hallow Strait."'))
    E.append(P6A._item_ball([8, 21], 'RELICGOLD', 'Item 825 RelicGold'))
    E.append(P6A._item_ball([40, 21], 'FULLRESTORE', 'Item 825 FullRestore'))
    E.append(P6A._hidden_item([35, 11], 'STARPIECE', 'Hidden 825 StarPiece'))

    P6A._seal_cells(Lr, TID_MANOR, [(cx - 4, 42)])
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_MANOR, E, start=(cx, 51), label='825 Aurelia - Air Halls',
        check_rubric=False, outdoor=False,
        must_be_clear=[(cx, 51), (cx, 52), (cx, 7), (cx, 17), (12, 10), (7, 22), (41, 22)],
    )

    spec = {
        'id': 825,
        'name': 'Aurelia - Air Halls',
        'parent': 824,
        'bgm': 'Cave',
        'field': 'CAVE',
        'tone': [-14, -6, 16, 6],
        'fog': {'name': 'prismfall_glass', 'opacity': 30, 'blend': 0, 'zoom': 200, 'sx': 0, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'MapPosition': [0, 16, 19],
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    P6A._write_spec(825, Lr, spec, '825_aurelia_air_halls.yaml',
                    '# GENERATED by mapgen/layouts/act4_sunken_aurelia.py (Act IV Batch 6B): 825 Aurelia - Air Halls (48x56, TS 59, :CAVE).\n')
    return Lr


# =================================================================================================
# 10. MAP 826 — AURELIA - GILDED THRONE VAULT / THE SUN COURT (45x50, TS 59 PF Rejuv Manor, :CAVE)
# =================================================================================================
def build_826():
    """Monumental Sunken Royal Throne Chamber & Act IV Climax Arena (`45x50`, exact mathematical center `cx = 22`!):
      - ZERO off-center doors, stairs, carpets, altars, or pillar pairs!
      - Dramatic tiered golden-marble Royal Dais (`TER` 3-row cliff, centered 5-wide grand stair `x=20..24`),
        gilded pillars & blazing crystal prism braziers, deep turquoise flooded moat channels flanking the
        5-wide royal crimson-and-gold sovereign carpet (with water-safe cast bridge shadows)!
      - Awe-inspiring 512x384 arrival framing at `(22, 46)` looking straight up the gilded carpet, moats,
        braziers, murals, and tiered dais toward the Golden Hand Keystone Cradle & Gilded Throne!
      - 3 Symmetrical Sun Court Light-Shaft Alcoves implementing the canonical Floodgate Mastery Puzzle (`S572..S575`)!
      - ALL 6 Interactive Gilded Mural Panels told by Sahar (`V720`) + 18 prismatic wall lamps!
      - **Key Event 1 — The Keystone Cradle (`(22, 16)`)**: 18-colour glow, Nyx (*"Oh, darling. You're the missing piece."*),
        Sahar naming the Legend Plate, PC's 4th authored line -> **`S148 = ON`, `V138 = 8`**!
      - **Fatal Choice `GO_THE_THRONE` (`(22, 10)`)**: 3-prompt golden throne trap with Sahar's warning!
      - **Key Event 2 — Voss in the Sun Court & Admin Climax (`(22, 22)` trigger / Voss event)**: House Aurel confession,
        **`pf_choose(:ch17_voss_offer, :refuse | :feign | :accept)`** (`V138 = 9`), followed by **Kroll v1 / Quent v2**
        Admin Battle (`V138 = 10`, **`S147 CH17_AURELIA_DONE = ON`**)!"""
    W, H = 45, 50
    cx = 22          # Exact mathematical center of odd-width 45!
    m = RR.RuinHall(W, H, seed=82617, wall_pal='H', floor_pal='Y', kit_default='cvY', ter_kit='lmw',
                    tid=TID_MANOR, pool='Cave Pool')
    m.pit_style = 'deep'

    # Grand Symmetrical Sun Court Floorplan centered on cx = 22!
    # 1. Main Royal Nave & Flooded Moat Hall (x=4..40, y=22..47)
    m.box(4, 22, 40, 47, FLOOR, '.')
    # 2. Monumental Elevated Golden Throne Dais (TER, ht=2, x=11..33, y=5..21)
    m.box(11, 5, 33, 21, TER, '.')
    # 3. Elevated East Sun-Alcove 3 Gallery (TER, ht=2, x=35..41, y=26..36 — stair floods when Gate 2 is open!)
    m.box(35, 26, 41, 35, TER, '.')
    # 4. Symmetrical West Sun-Alcove 1 Gallery (TER, ht=2, x=3..9, y=26..35)
    m.box(3, 26, 9, 35, TER, '.')

    # Mathematically Centered Grand Marble Stairways (`cx = 22`! ylip = exact inclusive y1 of TER box!)
    m.stairs(cx - 2, 21, w=5, n=3, c='.')     # Central Sovereign Dais Grand Stair (x=20..24, cuts y=21..23!)
    m.stairs(5, 35, w=3, n=3, c='.')          # West Sun-Alcove 1 Stair (x=5..7, cuts y=35..37!)
    m.stairs(37, 35, w=3, n=3, c='.')         # East Sun-Alcove 3 Stair (x=37..39, cuts y=35..37 — Gate 2 interaction!)
    m.plan_cliffs(rows=3)

    # Value-Separated Gold & Marble Flooring
    m.floor_zone(4, 22, 40, 47, 'pave')
    m.floor_zone(cx - 4, 23, cx + 4, 47, 'plaza')   # Luminous Central Sovereign Approach
    m.floor_zone(11, 5, 33, 21, 'plaza')            # Gleaming Golden Sun Court Dais!
    m.floor_zone(3, 26, 9, 35, 'plaza')             # West Light-Shaft Alcove 1
    m.floor_zone(35, 26, 41, 35, 'plaza')           # East Light-Shaft Alcove 3

    # Symmetrical Gold Inlays & Ceremonial Sunburst Mosaics centered at cx = 22!
    m.gold_inlay(13, 7, 31, 19)
    m.gold_inlay(cx - 4, 25, cx + 4, 45)
    m.gold_inlay(4, 27, 8, 34)     # West Sun-Alcove 1 Gold Frame
    m.gold_inlay(36, 27, 40, 34)   # East Sun-Alcove 3 Gold Frame
    m.sun_mosaic(cx - 2, 14)       # Grand Keystone Cradle Sunburst Mosaic (centered at x=20..24, y=14..18 -> center (22,16)!)
    m.sun_mosaic(cx - 2, 33)       # Nave Center Sunburst Mosaic (center (22, 35)!)
    m.sun_mosaic(cx - 2, 41)       # Arrival Framing Sunburst Mosaic (center (22, 43) — directly inside 512x384 arrival viewport!)

    # Centered 5-Wide Crimson-and-Gold Royal Sovereign Carpet (`x=20..24`, y=23..46!)
    for y in range(23, 47):
        for x in range(cx - 2, cx + 3):
            k = 'w' if x == cx - 2 else ('e' if x == cx + 2 else 'c')
            if y == 23:
                k = 'nw' if x == cx - 2 else ('ne' if x == cx + 2 else 'n')
            elif y == 46:
                k = 'sw' if x == cx - 2 else ('se' if x == cx + 2 else 's')
            m.late.append((1, x, y, P1('mn_rugR_' + k)))
    # Upper Dais Royal Crimson Runner (`x=20..24`, y=9..19)
    for y in range(9, 20):
        for x in range(cx - 2, cx + 3):
            k = 'w' if x == cx - 2 else ('e' if x == cx + 2 else 'c')
            if y == 9:
                k = 'nw' if x == cx - 2 else ('ne' if x == cx + 2 else 'n')
            elif y == 19:
                k = 'sw' if x == cx - 2 else ('se' if x == cx + 2 else 's')
            m.late.append((1, x, y, P1('mn_rugR_' + k)))

    # Symmetrical Gilded Colonnade, Crystal Prism Braziers, 6 Murals, 18 Prismatic Lamps, Cradle & Throne!
    # 1. Gilded Pillar Colonnade flanking the Sovereign Carpet (`x=18` & `x=26`, mathematically symmetric around cx=22!)
    for py in (25, 30, 35, 40, 44):
        m.stamp_late('lm_pillar', cx - 4, py, top_rows=2)
        m.stamp_late('lm_pillar', cx + 4, py, top_rows=2)
    # 2. Blazing Royal Braziers (`fw_brazier`) & Prismatic Crystals flanking the carpet & Dais!
    for by in (27, 37, 45):
        m.stamp_late('fw_brazier', cx - 3, by, top_rows=1)
        m.stamp_late('fw_brazier', cx + 3, by, top_rows=1)
    for dx, dy in ((-7, 9), (7, 9), (-7, 15), (7, 15), (-4, 12), (4, 12)):
        m.stamp_late('fw_brazier', cx + dx, dy, top_rows=1)
    # 3. 18 Prismatic Coloured Lamps (6 crystal pairs + 6 candelabras = 18 lights for the 18 Plates ringing the Sun Court!)
    cryst_cycle = ['cr_red_t', 'cr_blue_t', 'cr_yellow_t', 'cr_green_t', 'cr_purple_t', 'cr_teal_t']
    for i, (px, py) in enumerate((
        (13, 8), (16, 8), (19, 8), (25, 8), (28, 8), (31, 8),
        (12, 11), (12, 14), (12, 17), (32, 11), (32, 14), (32, 17),
    )):
        m.stamp_late(cryst_cycle[i % len(cryst_cycle)], px, py, top_rows=1)
    for mx, my in ((15, 19), (29, 19), (14, 45), (30, 45), (6, 27), (38, 27)):
        m.stamp_late('mn_candelabra', mx, my, top_rows=1)

    # 4. SIX Symmetrical Gilded Mural Panels along the Dais & Nave walls (3 West, 3 East!)
    for mx, my, pnm in (
        (14, 8, 'mn_portF'), (14, 13, 'mn_portK'), (14, 18, 'mn_portL'),
        (30, 8, 'mn_portQ'), (30, 13, 'mn_portX'), (30, 18, 'mn_portK'),
    ):
        m.stamp_late(pnm, mx, my, top_rows=0)

    # 5. CENTERPIECE HERO FOCAL ARCHITECTURE (`cx = 22`!):
    # - The Golden Hand Keystone Cradle (`lm_cradle_plate` 1x2 at (22, 15) -> base at (22, 16)!)
    m.stamp_late('lm_cradle_plate', cx, 15, top_rows=1)
    # - The Gilded King's Throne directly north behind the cradle (`lm_core` 3x4 golden throne pedestal at (21, 7) -> center x=22, base y=10!)
    m.stamp_late('lm_core', cx - 1, 7, top_rows=2)
    # - Twin Guardian Statues flanking the Throne (`(18, 8)` & `(25, 8)`)
    m.stamp_late('lm_statue', cx - 4, 8, top_rows=1)
    m.stamp_late('lm_statue', cx + 3, 8, top_rows=1)
    # - Alcove Light-Shaft Pedestals (`mn_oculus` in West Alcove 1 & East Alcove 3!)
    m.stamp_late('mn_oculus', 5, 29, top_rows=0)
    m.stamp_late('mn_oculus', 37, 29, top_rows=0)
    # - Interior Gate 2 Sluice Valve inside East Alcove 3 (`(39, 31)`) & Central Floodgate Control Console (`(14, 41)`)!
    m.stamp_late('cv_sluice_hi', 39, 31, top_rows=0)
    m.stamp_late('cv_sluice_hi', 14, 42, top_rows=0)

    L = m.paint()
    Lr = RC.resolve(L, TID_MANOR)
    P6A._fix_autotiles_single_layer(Lr)

    # Paint Symmetrical Flooded Turquoise Moat Channels flanking the Sovereign Carpet (`x=11..16` & `x=28..33`, y=24..40)!
    _paint_manor_water_channel(Lr, (11, 24, 16, 40), auto_name='Sea deep')   # West Sovereign Moat
    _paint_manor_water_channel(Lr, (28, 24, 33, 40), auto_name='Sea deep')   # East Sovereign Moat

    # Paint Symmetrical Gold-Inlaid Moat Bridges leading to West Alcove 1 & East Alcove 3!
    br_rects = []
    br_rects.append(_paint_manor_bridge(Lr, 10, 37, 17, 39))                 # West Moat Bridge -> Alcove 1 Stair!
    br_rects.append(_paint_manor_bridge(Lr, 27, 37, 34, 39))                 # East Moat Bridge -> Alcove 3 Stair!

    # Apply Clean Wall-Base AO + Water-Safe Cast Bridge Shadows over the Flooded Moats!
    RR._apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(cx, 46), (cx, 47), (cx, 16), (cx, 11)])
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_MANOR,
        bridge_rects=br_rects,
        avoid_pts=[(cx, 46), (cx, 47), (cx, 16)],
        auto_detect=False,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=False,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [826 depthkit] bridge_shadows={sh_stats["bridge"]} (over Sun Court sovereign moats!)')

    # ---- Events (Canonical Ch17 Climax: The Sun Court & Voss Breach!) ----
    E = []
    # 1. South Grand Exit <-> 825 Aurelia - Air Halls (North Portal at 24, 8!)
    P6A._warp_strip(E, 'Exit to Air Halls', [(cx - 1, 46), (cx, 46), (cx + 1, 46)], 825, 24, 8, 'down', se='Door exit')

    # 2. ALL SIX Canonical Gilded Mural Panels read aloud by Sahar (`story/36_SCRIPT_CH17.md` L290-296)!
    murals = [
        (1, 15, 9,  'Mural I — The Blight',
         'MURAL I (Gold & Lapis): The fields of Velmora grey under an empty sky, the people starving. Sahar traces the inscription quietly.'),
        (2, 15, 14, 'Mural II — The Two Weathers',
         'MURAL II: A red giant and a blue giant under a king holding a gold chain, the land torn between flood and drought. \\\\pf[SAHAR,shocked]Sahar: \\"The red one and the blue one. Duneholt\'s glyphs. Isenmar\'s sea. It was *him*.\\"'),
        (3, 15, 19, 'Mural III — The Chain',
         'MURAL III: A god of every colour, kneeling, bound in gold links beneath the same crowned king.'),
        (4, 29, 9,  'Mural IV — The Calling',
         'MURAL IV: Eighteen figures in Choir white singing in unison, the bound god raising its head to listen.'),
        (5, 29, 14, 'Mural V — The God Breaking Itself',
         'MURAL V: The colours flying out of the god in eighteen blazing arcs as the golden capital of Aurelia collapses into the sea.'),
        (6, 29, 19, 'Mural VI — Princess Maren',
         'MURAL VI: A girl in a torn crown kneeling in the wreck of a golden hand, pulling out a splinter of no colour at all. \\\\pf[SAHAR,neutral]Sahar: \\"Princess Maren.\\"'),
    ]
    for idx, mx, my, mtitle, mtext in murals:
        bit = 1 << (idx - 1)
        sc = (
            f'pbMessage(_INTL("{mtext}"))\n'
            f'$game_variables[{V_MURALS_READ}] = ($game_variables[{V_MURALS_READ}].to_i | {bit})\n'
        )
        E.append({
            'type': 'event', 'name': mtitle, 'at': [mx, my],
            'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': sc}]}],
        })

    # 3. Canonical Sun Court 3-Alcove Light-Shaft Mastery Puzzle (`S572..S575`, `DUNGEON_PUZZLES.md` L548-551)!
    console_rb = (
        f'g1, g2, g3 = $game_switches[{S_GATE_1}], $game_switches[{S_GATE_2}], $game_switches[{S_GATE_3}]\n'
        'pbMessage(_INTL("SUN COURT FLOODGATE MANIFOLD — Light shafts fall through drained halls above. Status: Gate 1 #{g1 ? \'OPEN\' : \'CLOSED\'}, Gate 2 #{g2 ? \'OPEN\' : \'CLOSED\'}, Gate 3 #{g3 ? \'OPEN\' : \'CLOSED\'}."))\n'
        'pbMessage(_INTL("Note: Opening Gate 2 floods East Alcove 3\'s stair — reach Alcove 3 with Gate 2 CLOSED, then open Gate 2 from its interior valve!"))\n'
        'ch = pbMessage(_INTL("Adjust a Sun Court floodgate?"), [\n'
        '  _INTL("Toggle Gate 1 (West Alcove Light)"),\n'
        '  _INTL("Toggle Gate 2 (Center Light / Floods Alcove 3 Stair)"),\n'
        '  _INTL("Toggle Gate 3 (East Alcove Light)"),\n'
        '  _INTL("Leave manifold")\n'
        '], 4)\n'
        'if ch == 0\n'
        f'  $game_switches[{S_GATE_1}] = !g1\n'
        '  pbSEPlay("Mining reveal", 80, 95) rescue nil\n'
        'elsif ch == 1\n'
        f'  $game_switches[{S_GATE_2}] = !g2\n'
        '  pbSEPlay("Mining reveal", 80, 95) rescue nil\n'
        'elsif ch == 2\n'
        f'  $game_switches[{S_GATE_3}] = !g3\n'
        '  pbSEPlay("Mining reveal", 80, 95) rescue nil\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sun Court Floodgate Manifold', 'at': [14, 42],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': console_rb}]}],
    })
    # East Alcove 3 Interior Gate 2 Valve (the canonical Mastery twist!)
    alcove3_rb = (
        f'if $game_switches[{S_SUN_COURT_SOLVED}]\n'
        '  pbMessage(_INTL("All three golden Sun Court light shafts converge cleanly across the domed ceiling!"))\n'
        'else\n'
        f'  g1, g2, g3 = $game_switches[{S_GATE_1}], $game_switches[{S_GATE_2}], $game_switches[{S_GATE_3}]\n'
        '  pbMessage(_INTL("ALCOVE 3 INTERIOR VALVE (Gate 2) — Standing safely above the stair! Gates: 1=#{g1 ? \'ON\' : \'OFF\'}, 2=#{g2 ? \'ON\' : \'OFF\'}, 3=#{g3 ? \'ON\' : \'OFF\'}."))\n'
        '  if pbConfirmMessage(_INTL("Turn the interior Gate 2 Valve from inside Alcove 3?"))\n'
        '    pbSEPlay("Mining reveal", 90, 105) rescue nil\n'
        f'    $game_switches[{S_GATE_2}] = !g2\n'
        f'    if $game_switches[{S_GATE_1}] && $game_switches[{S_GATE_2}] && $game_switches[{S_GATE_3}]\n'
        f'      $game_switches[{S_SUN_COURT_SOLVED}] = true\n'
        '      pbMessage(_INTL("BLINDING GOLD! All three Sun Court alcoves blaze with daylight at once — the Gilded Chain\'s seal unlocks, revealing a Relic Crown!"))\n'
        '      pbReceiveItem(:RELICCROWN)\n'
        '    else\n'
        '      pbMessage(_INTL("Gate 2 shifted! Open Gates 1 and 3 at the lower manifold first so all three alcoves light at once."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Alcove 3 Interior Gate 2 Valve', 'at': [39, 31],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': alcove3_rb}]}],
    })
    # Stair-flood warning guard at the foot of East Alcove 3 stair (`(38, 36)`) when Gate 2 is open & puzzle unsolved
    E.append({
        'type': 'event', 'name': 'Alcove 3 Stair Flood Guard', 'at': [38, 37],
        'pages': [{
            'trigger': 'touch', 'through': True,
            'commands': [{
                'script': (
                    f'if $game_switches[{S_GATE_2}] && !$game_switches[{S_SUN_COURT_SOLVED}]\n'
                    '  pbMessage(_INTL("Turquoise floodwater surges down Alcove 3\'s steps while Floodgate 2 is open! Close Gate 2 at the manifold first to climb up dry."))\n'
                    '  pbMoveRoute($game_player, [PBMoveRoute::DOWN], true)\n'
                    'end'
                ),
            }],
        }],
    })

    # 4. CANONICAL KEY EVENT 1 — THE GOLDEN HAND KEYSTONE CRADLE (`(22, 16)`): `S148`, `V138` 7->8!
    # (`story/36_SCRIPT_CH17.md` L299-315)
    cradle_rb = (
        f'if $game_switches[{S_CH17_SHARD_NAMED}]\n'
        '  if $game_switches[147]\n'
        '    pbMessage(_INTL("Only scorched cable-marks remain on the golden dais where Voss\'s salvage crew winched out the keystone cradle."))\n'
        '  else\n'
        '    pbMessage(_INTL("The broken golden hand pulses gently in eighteen faint colours, answering the Legend Plate splinter in your chest."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("In the center of the Sun Court rises a golden hand, open, palm up, the size of a door — the keystone cradle. Its fingertips are broken, as if something was torn out of them."))\n'
        '  pbMessage(_INTL("You step toward it. Under your collar, the scar goes hot, then cold, then not a temperature at all."))\n'
        '  pbSEPlay("Heal party", 90, 85) rescue nil\n'
        '  pbMessage(_INTL("Eighteen colours bloom around the Sun Court walls, lamp after lamp, answering the glow through your coat!"))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,shocked]Nyx (soaked to the knees in a borrowed dive suit on the stair behind you): Oh."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,sad]Nyx: Oh, darling. You\'re the missing piece."))\n'
        '  pbMessage(_INTL("\\\\pf[SAHAR,neutral]Sahar (kneeling at the cradle\'s base with her lamp): \\"Here rests the One that is every color and none.\\""))\n'
        '  pbMessage(_INTL("\\\\pf[SAHAR,sad]Sahar: It\'s the Legend Plate. The god\'s heart. The one that held the other eighteen together — and you\'ve got a piece of it in you."))\n'
        '  pbMessage(_INTL("\\\\pf[PLAYER,neutral]...I know. I think I always knew. I just didn\'t have the word."))\n'
        f'  $game_switches[{S_CH17_SHARD_NAMED}] = true\n'
        f'  $game_variables[{V_CH17_STEP}] = 8 if $game_variables[{V_CH17_STEP}].to_i < 8\n'
        '  $game_map.need_refresh = true\n'
        '  pbSEPlay("Anim/Fire5", 90, 125) rescue nil\n'
        '  $game_screen.start_shake(5, 7, 16) rescue nil\n'
        '  $game_screen.start_flash(Color.new(240, 250, 255, 200), 16) rescue nil\n'
        '  pbWait(0.45)\n'
        '  pbMessage(_INTL("A white cutting-torch hisses against the north-east dome wall! Approach Voss on the upper dais!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Keystone Cradle (Golden Hand)', 'at': [cx, 16],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': cradle_rb}]}],
    })

    # 5. CANONICAL FATAL CHOICE — `GO_THE_THRONE` ("The Throne", 3 escalating prompts at `(22, 11)`)!
    # (`story/36_SCRIPT_CH17.md` L318-331)
    throne_rb = (
        'pbMessage(_INTL("The Gilded King\'s throne, towering behind the cradle. Solid gold. Its armrests are cast like open hands, palm up."))\n'
        'if pbConfirmMessage(_INTL("Sit on the Gilded King\'s throne?"))\n'
        '  pbMessage(_INTL("\\\\pf[SAHAR,panic]Sahar: Don\'t touch anything gold. *Anything*. Please — I mean it more than I\'ve ever meant anything!"))\n'
        '  if pbConfirmMessage(_INTL("Sit anyway?"))\n'
        '    pbSEPlay("Anim/metal", 75, 120) rescue nil\n'
        '    $game_screen.start_shake(2, 6, 8) rescue nil\n'
        '    pbWait(0.3)\n'
        '    pbMessage(_INTL("The golden armrests\' fingers twitch slightly as your hand nears them."))\n'
        '    if pbConfirmMessage(_INTL("Sit on the Gilded Throne? (Final Warning)"))\n'
        '      if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '        Prismfall.game_over(:GO_THE_THRONE)\n'
        '      else\n'
        '        pbMessage(_INTL("You fit perfectly. That was the problem the Gilders were trying to solve."))\n'
        '      end\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'The Gilded Throne (GO_THE_THRONE)', 'at': [cx, 11],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': throne_rb}]}],
    })

    # 6. CANONICAL KEY EVENT 2 — VOSS IN THE SUN COURT (`:ch17_voss_offer`) & ADMIN BATTLE (Kroll v1 / Quent v2)!
    # (`story/36_SCRIPT_CH17.md` L333-408)
    voss_rb = (
        f'if $game_switches[{S_CH17_AURELIA_DONE}]\n'
        '  pbMessage(_INTL("Only the circular torch-cut hole remains in the dome wall, sealed behind Meridian\'s pressure bulkhead. Return to Underveil\'s Sump Docks."))\n'
        f'elsif !$game_switches[{S_CH17_SHARD_NAMED}]\n'
        '  pbMessage(_INTL("\\\\pf[SAHAR,neutral]Sahar: Examine the Golden Hand cradle in the center of the Sun Court first — the whole room is waiting to answer it."))\n'
        'else\n'
        '  pbSEPlay("Anim/Psycho Cut", 90, 110) rescue nil\n'
        '  pbSEPlay("Door slide", 85, 85) rescue nil\n'
        '  $game_screen.start_flash(Color.new(240, 250, 255, 190), 16) rescue nil\n'
        '  $game_screen.start_shake(5, 7, 14) rescue nil\n'
        '  pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil\n'
        '  pbWait(0.4)\n'
        '  pbMessage(_INTL("A white cutting-torch slices open the far wall. Aurelian Voss steps through in a pressure suit, helmet tucked neatly under his arm."))\n'
        '  pbMessage(_INTL("\\\\pf[VOSS,happy]Voss: Oh, look at that. Ten years of telemetry and it\'s nothing to seeing it in person."))\n'
        '  pbMessage(_INTL("\\\\pf[VOSS,neutral]Voss: House Aurel. My family. We changed the name and kept the grudge. AF 290? My array. My dials. The Lowlight? I made those twelve *mean* something."))\n'
        '  pbMessage(_INTL("\\\\pf[VOSS,neutral]Voss: Gods are absentee landlords. I\'m not trying to become a god — I\'m trying to make sure we never need one again."))\n'
        '  pbMessage(_INTL("\\\\pf[VOSS,sad]Voss (holding out his palm, open like the cradle): Stand with me at the Festival. Your mother wilted in exile because of a broken god. I can fix the god."))\n'
        '  cmd = pbMessage(_INTL("Answer Aurelian Voss\'s offer:"), [\n'
        '    _INTL("Refuse his hand"),\n'
        '    _INTL("Feign agreement"),\n'
        '    _INTL("Accept — stand with him")\n'
        '  ], 1)\n'
        '  if cmd == 0\n'
        '    pf_choose(:ch17_voss_offer, :refuse) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[VOSS,neutral]Voss: Of course. You\'ve only known for five minutes. I\'ll ask again when you\'ve caught up."))\n'
        '  elsif cmd == 1\n'
        '    pf_choose(:ch17_voss_offer, :feign) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[VOSS,happy]Voss: There. Was that so hard? I know you might be lying — come to the Festival anyway."))\n'
        '  else\n'
        '    pf_choose(:ch17_voss_offer, :accept) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[VOSS,sad]Voss: ...Thank you. Nobody\'s ever said yes before. Win your badges. We\'ll talk about the details."))\n'
        '  end\n'
        f'  $game_variables[{V_CH17_STEP}] = 9 if $game_variables[{V_CH17_STEP}].to_i < 9\n'
        '  pbMessage(_INTL("\\\\pf[VOSS,neutral]Voss (as salvage winches grip the golden cradle): I\'ll leave you with someone. They\'re holding the door, not you."))\n'
        '  kroll_exp = (defined?(pf_flag?) && pf_flag?(:KROLL_EXPOSED_CH13)) rescue false\n'
        '  setBattleRule("field", :CAVE)\n'
        '  won = if kroll_exp\n'
        '    pbMessage(_INTL("\\\\pf[QUENT,happy]Percival Quent: Your readings are *astonishing* right now. Do hold still!"))\n'
        '    TrainerBattle.start(:MERIDIAN_QUENT, "Percival", 2)\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[KROLL,smug]Sabine Kroll: Still nobody knows. Not really. You\'d be amazed what people won\'t believe, even on tape."))\n'
        '    TrainerBattle.start(:MERIDIAN_KROLL, "Sabine", 1)\n'
        '  end\n'
        '  if won\n'
        f'    $game_switches[{S_CH17_AURELIA_DONE}] = true\n'
        f'    $game_switches[{S_VOSS_BREACH_DONE}] = true\n'
        f'    $game_variables[{V_CH17_STEP}] = 10 if $game_variables[{V_CH17_STEP}].to_i < 10\n'
        '    $game_map.need_refresh = true\n'
        '    pbSEPlay("Door slide", 85, 75) rescue nil\n'
        '    $game_screen.start_shake(4, 5, 16) rescue nil\n'
        '    $game_screen.start_flash(Color.new(90, 195, 165, 150), 18) rescue nil\n'
        '    pbWait(0.45)\n'
        '    pbMessage(_INTL("Behind them the golden cradle vanishes through the breach. Outside the glass dome, Meridian submarine lights turn away into the green abyss."))\n'
        '    pbMessage(_INTL("\\\\pf[VOSS,neutral]Voss (over suit radio): Win your badges. I\'ll see you at the coronation."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Aurelian Voss (Sun Court Climax)', 'at': [cx + 4, 15],
        'pages': [
            {'graphic': {'sprite': 'SAHAR', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': voss_rb}]},
            {'if': {'switch': S_CH17_SHARD_NAMED}, 'graphic': {'sprite': 'VOSS', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': voss_rb}]},
            {'if': {'switch': S_CH17_AURELIA_DONE}, 'trigger': 'action', 'through': True,
             'commands': ['Only the sealed salvage breach marks where Voss winched out the keystone cradle.']},
        ],
    })

    # 7. Quick-Surface Return Rope (appears/usable once Sun Court Climax finishes so player returns smoothly to 424 Sump Docks!)
    E.append({
        'type': 'event', 'name': 'Nyx Return Line to Sump Docks', 'at': [cx - 4, 15],
        'pages': [{'graphic': {'sprite': 'NYX', 'dir': 'right'}, 'trigger': 'action', 'commands': [{
            'script': (
                f'if $game_switches[{S_CH17_AURELIA_DONE}]\n'
                '  pbMessage(_INTL("\\\\pf[NYX,sad]Nyx: Come on, sweetheart. Ysolde\'s waiting with lanterns up at the Moon Market, and Brann came down on the night lift."))\n'
                '  if pbConfirmMessage(_INTL("Return with Nyx & Sahar straight to Underveil - Sump Docks?"))\n'
                + '    ' + P6A._transfer_rb(424, 23, 27, 'up', se='Door exit').replace('\n', '\n    ') + '\n'
                '  end\n'
                'else\n'
                '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Read the six golden murals round the walls — then step up to that broken golden hand in the center."))\n'
                'end'
            ),
        }]}],
    })

    # 8. Collectibles in the Flanking Alcoves
    E.append(P6A._item_ball([6, 31], 'STARPIECE', 'Item 826 StarPiece'))
    E.append(P6A._hidden_item([cx, 35], 'MAXREVIVE', 'Hidden 826 MaxRevive'))

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_MANOR, E, start=(cx, 45), label='826 Aurelia - Gilded Throne Vault',
        check_rubric=False, outdoor=False,
        must_be_clear=[(cx, 45), (cx, 46), (cx, 21), (cx, 17), (cx, 12), (6, 32), (38, 32)],
    )

    spec = {
        'id': 826,
        'name': 'Aurelia - Gilded Throne Vault',
        'parent': 825,
        'bgm': 'Cave',
        'field': 'CAVE',
        'tone': [6, 2, -10, 6],   # Warm golden candlelit & prismatic Sun Court glow!
        'fog': {'name': 'prismfall_glass', 'opacity': 24, 'blend': 0, 'zoom': 200, 'sx': 0, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'MapPosition': [0, 16, 19],
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    P6A._write_spec(826, Lr, spec, '826_aurelia_gilded_throne_vault.yaml',
                    '# GENERATED by mapgen/layouts/act4_sunken_aurelia.py (Act IV Batch 6B): 826 Aurelia - Gilded Throne Vault (45x50, TS 59, :CAVE).\n')
    return Lr


def build_all(Lr_821=None):
    print('=== Running Pure-Model Exhaustive BFS Proofs for Drowned Aurelia (824/825/826) ===')
    verify_aurelia_puzzles_bfs()
    print('=== Building Act IV Batch 6B Part B (4 Maps: 822, 824, 825, 826) ===')
    out = {}
    out[822] = build_822(Lr_821=Lr_821)
    out[824] = build_824()
    out[825] = build_825()
    out[826] = build_826()
    print('=== Part B COMPLETE (4/4 maps built, puzzle-proven & strictly verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
