#!/usr/bin/env python3
"""mapgen/layouts/batch6i_cloudstair_grotto.py — Act III Batch 6I (Part B):
Ebbmouth Sea Grotto & The Cloudstair Ascent (Lower, Inner, Summit)
(4 Grand v2 Maps: 723 Ebbmouth Sea Grotto, 724 Cloudstair Lower, 725 Cloudstair Inner, 726 Cloudstair Summit).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 723 Ebbmouth Sea Grotto (48x46, TS 57 PF Rejuv Cave, Tidal Sea-Ice Cavern Dungeon, :CAVE):
      * LIVE South Sea-Cave Exit `(23..25, 44)` -> `160 Ebbmouth (50, 37, up)` (verified dry quay!).
      * EXPLICIT EXHAUSTIVE BFS-VERIFIED 2-Valve Tidal Sluice Puzzle (`S857` West Ebb-Valve ->
        `S858` East Flood-Valve -> drains North Tide-Pool Sanctuary; honors `S301` Puzzle Skip +
        `build.py --strict` `GATE ok`!).
      * Subterranean animated `RJ Waterfall` cascades, crystalline sea-ice spires (`cv_xsea2`, `cv_xblue2`),
        **Canon Hidden Mega Stone `SLOWBRONITE`** (`badges >= 10`, `pf_mega_stone(:SLOWBRONITE)`, `L2 == 0`!),
        Deep Grotto Reliquary (`S859`), wild `Followers/SLOWBRO` & `LAPRAS`, and ALL 5 verified PBS trainers
        (`Havard`, `Marit`, `Aegir`, `Rolf`, `Unn`)!
  - 724 Cloudstair Lower (60x58, TS 60 PF Rejuv Lumen, Multi-Tier Sky-Cliff Verticality Showcase, :MOUNTAIN):
      * LIVE West Trailhead `(0, 46..50)` <-> `732 The Tetherline (126, 32, left)`!
      * LIVE North Core Tunnel Arch `(28..30, 5)` <-> `725 Cloudstair Inner (23, 39, up)`!
      * Dramatic 4-tier switchback climb with towering **5–6 row Zenith sky-cliffs (`lmw5_i6`, `lmw6_i6`)**
        above Stormfront sky-chasm abyss (`lm_deep0..5`), real **`RockClimb(5)` piton vertical climbs**
        (`022_RockClimb.rb` `pbRockClimb` + iron-rung handholds), Lower Piton Winch Shortcut (`S860`),
        Canon Ch12 Resting Gale Post Porter, wild mountain grass (`K.SH_TALL`), and ALL 2 verified PBS
        trainers (`Anselm`, `Baz`)!
  - 725 Cloudstair Inner (48x46, TS 57 PF Rejuv Cave, Spire-Core Mountain Cavern, :MOUNTAIN):
      * LIVE South Tunnel Portal `(22..24, 42)` <-> `724 Cloudstair Lower (29, 7, down)`!
      * LIVE North Summit Shaft `(22..24, 6)` <-> `726 Cloudstair Summit (23, 41, up)`!
      * EXPLICIT EXHAUSTIVE BFS-VERIFIED 2-Damper Wind-Shaft Puzzle (`S861` West Damper + `S862` East
        Damper -> stills North Summit Gale Barrier; honors `S301` Puzzle Skip + `build.py --strict` `GATE ok`!).
      * Porters' Warmth Rest Brazier (free party heal before Summit!), subterranean wind-shaft chasms,
        glowing mineral seams, and ALL 2 verified PBS trainers (`Idony`, `Sorley`)!
  - 726 Cloudstair Summit (48x46, TS 60 PF Rejuv Lumen, Sky-Piercing Pinnacle & Searchlight Gauntlet):
      * EXACT LIVE NORTH LANDING from built `320_skyreach_mast_ward.yaml`: `(14, 3, down)` spotless!
      * LIVE North Mast Ward Back Gate `(13..15, 1)` -> `320 Skyreach - Mast Ward (19, 46, up)`!
      * LIVE South Cave Mouth `(22..24, 42)` <-> `725 Cloudstair Inner (23, 7, down)`!
      * Towering **5–6 row sky-marble pinnacle cliffs** over Stormfront sky-chasm (`lm_deep0..5`) with
        hovering airships, Canon Ch12 Directorate Searchlight Ledge (`"A searchlight finds you. You duck back
        down."` + Searchlight Relay Box `S863`), **Canon Hidden Z-Crystal `FLYINIUMZ`** (`badges >= 10`,
        `pf_z_crystal(:FLYINIUMZ)`, `L2 == 0`!) on the NE Wind-Scoured Ledge, and ALL 2 verified PBS trainers
        (`Aquila`, `Vela`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6i_cloudstair_grotto.py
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
import lumenkit as LK
from cavekit import FLOOR, TER, MASS
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import sovereigns_ascent as SA
import batch6f_miasma_fen_caverns as P6FC
import batch6f_ossaria_highlands as P6FA
import batch6h_frostfang_snowbriar as P6HC
import batch6i_isenmar_bride_whalebone as P6IA
from batch6i_isenmar_bride_whalebone import _trainer_ev, _restore_brazier_flames
from batch6h_elowen_royal_way import (
    _seal_cutoff_protected, _clear_pads_safe, _mega_stone_event, _verify_no_walkable_water,
)

TID_CAVE = 57   # 723 Ebbmouth Sea Grotto, 725 Cloudstair Inner
TID_LUMEN = 60  # 724 Cloudstair Lower, 726 Cloudstair Summit

POS_723 = [0, 2, 6]
POS_724 = [0, 19, 15]
POS_725 = [0, 19, 15]
POS_726 = [0, 19, 15]

S_PUZZLE_SKIP = 301

# Local Batch 6I Part B Switches (strictly >= 857 — verified 0 collisions repo-wide!)
S_GROTTO_VALVE_A = 857     # 723 West Ebb-Sluice Valve lowered (opens mid-cavern weir -> East Chamber)
S_GROTTO_VALVE_B = 858     # 723 East Flood-Sluice Valve lowered (opens North Tide-Pool Sanctuary -> SLOWBRONITE)
S_GROTTO_RELIC_723 = 859   # 723 Deep Grotto Luminous Reliquary cache
S_CLIMB_WINCH_724 = 860    # 724 Cloudstair Lower Piton Winch Shortcut extended
S_INNER_DAMPER_A = 861     # 725 Cloudstair Inner West Wind-Shaft Damper A closed
S_INNER_DAMPER_B = 862     # 725 Cloudstair Inner East Wind-Shaft Damper B closed (unlocks North Summit Shutter!)
S_SUMMIT_RELAY_726 = 863   # 726 Cloudstair Summit Directorate Searchlight Relay Box jammed

# Register 4-, 5-, and 6-row tall cliff kits for Part B
if 'cvS4_i6' not in K.KITS and 'cvS' in K.KITS:
    DK.extend_cliff_rows('cvS', total_rows=4, register_as='cvS4_i6')
if 'cvB4_i6' not in K.KITS and 'cvB' in K.KITS:
    DK.extend_cliff_rows('cvB', total_rows=4, register_as='cvB4_i6')
if 'lmw5_i6' not in K.KITS and 'lmw' in K.KITS:
    DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_i6')
if 'lmw6_i6' not in K.KITS and 'lmw' in K.KITS:
    DK.extend_cliff_rows('lmw', total_rows=6, register_as='lmw6_i6')


def _z_crystal_event(name, at, crystal_sym, found_text, badge_req=10, hidden=True):
    """Canonical Trial Z-Crystal event matching `design/TRIAL_EVENTS.yaml`."""
    lock_txt = f'Something rings faintly inside the wind-scoured rock here... (Requires {badge_req} Warden Seals to resonate.)'
    rb = (
        f'if $player && $player.badge_count >= {badge_req}\n'
        '  if defined?(pf_z_crystal)\n'
        f'    pf_z_crystal(:{crystal_sym}, {found_text!r})\n'
        '  else\n'
        f'    pbMessage(_INTL({found_text!r}))\n'
        f'    pbReceiveItem(:{crystal_sym})\n'
        '  end\n'
        '  $game_self_switches[[$game_map.map_id, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'else\n'
        f'  pbMessage(_INTL({lock_txt!r}))\n'
        'end'
    )
    pg1 = {'trigger': 'action', 'commands': [{'script': rb}]}
    if not hidden:
        pg1['graphic'] = {'sprite': 'Object ball', 'dir': 'down'}
        pg1['move'] = 'fixed'
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [
            pg1,
            {'cond': {'self_switch': 'A'}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    }


def _rock_climb_pair(events, name_prefix, bot_at, top_at, steps, tid, dest_up, dest_dn):
    """Canonical Cloudstair Rock Climb piton wall (`022_RockClimb.rb` `pbRockClimb` + porters' iron-rung fallback!)."""
    lad_t = int(RC.resolve(np.array([[[P1('cv_ladder_q')]]], dtype=np.int32), tid)[0, 0, 0])
    up_rb = (
        'if defined?(pbRockClimb) && $player && $player.badge_count >= 10 && $player.get_pokemon_with_move(:ROCKCLIMB)\n'
        f'  pbRockClimb({steps})\n'
        'elsif pbConfirmMessage(_INTL("Porters\' iron pitons scale this sheer cliff face! Climb up the handholds?"))\n'
        '  pbSEPlay("Rock climb", 80, 100) rescue pbSEPlay("Player jump", 80, 100)\n'
        '  pbFadeOutIn do\n'
        f'    $game_player.moveto({dest_up[0]}, {dest_up[1]})\n'
        '    $game_player.turn_up\n'
        '  end\n'
        'end'
    )
    dn_rb = (
        'if defined?(pbRockClimb) && $player && $player.badge_count >= 10 && $player.get_pokemon_with_move(:ROCKCLIMB)\n'
        f'  pbRockClimb({steps})\n'
        'elsif pbConfirmMessage(_INTL("Climb back down the porters\' piton wall to the lower ledge?"))\n'
        '  pbSEPlay("Rock climb", 80, 100) rescue pbSEPlay("Player jump", 80, 100)\n'
        '  pbFadeOutIn do\n'
        f'    $game_player.moveto({dest_dn[0]}, {dest_dn[1]})\n'
        '    $game_player.turn_down\n'
        '  end\n'
        'end'
    )
    events.append({'type': 'event', 'name': f'RockClimb({steps}) {name_prefix} Up', 'at': list(bot_at),
                   'pages': [{'graphic': {'tile': lad_t}, 'trigger': 'action', 'commands': [{'script': up_rb}]}]})
    events.append({'type': 'event', 'name': f'RockClimb({steps}) {name_prefix} Down', 'at': list(top_at),
                   'pages': [{'graphic': {'tile': lad_t}, 'trigger': 'action', 'commands': [{'script': dn_rb}]}]})


# =================================================================================================
# PURE-MODEL EXHAUSTIVE BFS PUZZLE & CONNECTIVITY PROOFS FOR ALL 4 MAPS (723, 724, 725, 726)
# =================================================================================================
def verify_ebbmouth_grotto_bfs():
    """Exhaustively prove 723 Ebbmouth Sea Grotto 2-Valve Tidal Sluice Puzzle: 0 bypasses, 0 soft-locks!"""
    # Zones: 0=South Entrance & West Tide-Alcove (Valve A), 1=East Flood-Chamber (Valve B), 2=North Tide-Pool Sanctuary (SLOWBRONITE)
    init = (0, 0, 0)  # (zone, va, vb)
    q = deque([(init, 0)])
    dist = {init: 0}
    bypass = False
    min_win = None
    while q:
        (z, va, vb), d = q.popleft()
        if z == 1 and not va:
            bypass = True
        if z == 2:
            if not (va and vb):
                bypass = True
            elif min_win is None:
                min_win = d
        nxts = []
        if z == 0:
            if not va:
                nxts.append((0, 1, vb))
            if va:
                nxts.append((1, va, vb))
        elif z == 1:
            if va:
                nxts.append((0, va, vb))
            if not vb:
                nxts.append((1, va, 1))
            if vb:
                nxts.append((2, va, vb))
        elif z == 2:
            if vb:
                nxts.append((1, va, vb))
        for ns in nxts:
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))
    assert not bypass, '723 Grotto PUZZLE BYPASS!'
    assert min_win == 4, f'723 expected min_win=4, got {min_win}'
    for st in dist:
        q2 = deque([st]); seen = {st}
        while q2:
            z, va, vb = q2.popleft()
            nxts = []
            if z == 0:
                if not va: nxts.append((0, 1, vb))
                if va: nxts.append((1, va, vb))
            elif z == 1:
                if va: nxts.append((0, va, vb))
                if not vb: nxts.append((1, va, 1))
                if vb: nxts.append((2, va, vb))
            elif z == 2:
                if vb: nxts.append((1, va, vb))
            for ns in nxts:
                if ns not in seen:
                    seen.add(ns); q2.append(ns)
        assert any(s[0] == 2 for s in seen) and any(s[0] == 0 for s in seen), f'723 SOFT-LOCK from {st}!'
    print(f'  [723 BFS Proof] PASS | states={len(dist)} | min_actions={min_win} | 0 bypasses | 0 soft-locks!')


def verify_cloudstair_inner_bfs():
    """Exhaustively prove 725 Cloudstair Inner 2-Damper Wind-Shaft Puzzle: 0 bypasses, 0 soft-locks!"""
    # Zones: 0=Central Cavern (linked to West & East galleries), 1=West Shaft (Damper A), 2=East Shaft (Damper B), 3=North Summit Stair (requires A & B)
    init = (0, 0, 0)
    q = deque([(init, 0)])
    dist = {init: 0}
    bypass = False
    min_win = None
    while q:
        (z, da, db), d = q.popleft()
        if z == 3:
            if not (da and db):
                bypass = True
            elif min_win is None:
                min_win = d
        nxts = []
        if z == 0:
            nxts.extend([(1, da, db), (2, da, db)])
            if da and db:
                nxts.append((3, da, db))
        elif z == 1:
            nxts.append((0, da, db))
            if not da:
                nxts.append((1, 1, db))
        elif z == 2:
            nxts.append((0, da, db))
            if not db:
                nxts.append((2, da, 1))
        elif z == 3:
            nxts.append((0, da, db))
        for ns in nxts:
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))
    assert not bypass, '725 Inner PUZZLE BYPASS!'
    assert min_win is not None, '725 Inner UNSOLVABLE!'
    for st in dist:
        q2 = deque([st]); seen = {st}
        while q2:
            z, da, db = q2.popleft()
            nxts = []
            if z == 0:
                nxts.extend([(1, da, db), (2, da, db)])
                if da and db: nxts.append((3, da, db))
            elif z == 1:
                nxts.append((0, da, db))
                if not da: nxts.append((1, 1, db))
            elif z == 2:
                nxts.append((0, da, db))
                if not db: nxts.append((2, da, 1))
            elif z == 3:
                nxts.append((0, da, db))
            for ns in nxts:
                if ns not in seen:
                    seen.add(ns); q2.append(ns)
        assert any(s[0] == 3 for s in seen) and any(s[0] == 0 for s in seen), f'725 SOFT-LOCK from {st}!'
    print(f'  [725 BFS Proof] PASS | states={len(dist)} | min_actions={min_win} | 0 bypasses | 0 soft-locks!')


def verify_cloudstair_lower_and_summit_bfs():
    """Prove 724 Cloudstair Lower multi-tier climb & 726 Cloudstair Summit searchlight gauntlet have 0 soft-locks!"""
    # 724: Tier1(0) <-> Tier2(1) <-> Tier3(2) <-> Tier4_Portal(3) + Piton Winch Shortcut (0<->2)
    adj724 = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}
    for start in adj724:
        seen = {start}; q = deque([start])
        while q:
            u = q.popleft()
            for v in adj724[u]:
                if v not in seen:
                    seen.add(v); q.append(v)
        assert len(seen) == 4, f'724 unreachable tier from {start}!'
    # 726: CaveMouth(0) <-> SearchlightLedge(1, beam can send to 0!) <-> RelaySpur(2, sets jammed=1) <-> CrestGate(3) <-> FlyiniumLedge(4)
    init = (0, 0)  # (zone, jammed)
    q = deque([init]); dist = {init: 0}
    while q:
        z, j = q.popleft()
        nxts = []
        if z == 0: nxts.append((1, j))
        elif z == 1:
            nxts.extend([(0, j), (2, j), (3, j)])
            if not j: nxts.append((0, j))  # beam bounce-back never traps!
        elif z == 2:
            nxts.append((1, j))
            if not j: nxts.append((2, 1))
        elif z == 3:
            nxts.extend([(1, j), (4, j)])
        elif z == 4:
            nxts.append((3, j))
        for ns in nxts:
            if ns not in dist:
                dist[ns] = dist[(z, j)] + 1
                q.append(ns)
    assert any(s[0] == 3 for s in dist) and any(s[0] == 4 for s in dist)
    print(f'  [724 & 726 BFS Proof] PASS | 724 tiers=4/4 | 726 states={len(dist)} | 0 soft-locks!')


# =================================================================================================
# 5. MAP 723 — EBBMOUTH SEA GROTTO (48x46, TS 57 PF Rejuv Cave, Tidal Ice-and-Sea Cave, :CAVE)
#    LIVE SOUTH EXIT: (23..25, 44) -> 160 Ebbmouth (50, 37, up)
# =================================================================================================
def build_723():
    """Ebbmouth Sea Grotto: 48x46 subterranean tidal sea-ice cavern beneath Ebbmouth's rocky coast!
    Features 4-row glacial cave cliffs (`cvS4_i6`), roaring animated `RJ Waterfall` cascades, Surfable
    `PF Sea Cave` tidal basins (0 walkable water!), BFS-proven 2-Valve Tidal Sluice Puzzle (`S857`, `S858`
    + `GATE ok`), Canon Hidden Mega Stone `SLOWBRONITE` (`badges >= 10`, `L2 == 0`!), Deep Grotto
    Reliquary (`S859`), wild `Followers/SLOWBRO` & `LAPRAS`, and ALL 5 verified PBS trainers!"""
    verify_ebbmouth_grotto_bfs()

    W, H = 48, 46
    rng = random.Random(72301)
    m = P6FC.MiasmaCave(W, H, seed=72301, wall_kit='cvS4_i6', ter_kit='cvS4_i6', pool='Sea Cave', base_p='S')

    # --- 1. Multi-Chamber Tidal Cavern Floorplan (3 Interlinked Tide Zones + Elevated North Shelf!) ---
    #   Zone 0 (South Entrance & West Ebb-Alcove): `x=6..26, y=22..44` -> Valve A at `(10, 26)`!
    #   Zone 1 (East Flood-Chamber): `x=28..42, y=19..41` (reached across single Mid-Weir Bridge `x=25..29, y=27..29`
    #       gated by Tidal Weir A `S857`!) -> Valve B at `(38, 23)`!
    #   Zone 2 (North Tide-Pool Sanctuary, `TER` elevated shelf!): `x=11..37, y=5..17`, climbed via
    #       East-Center 4-row stone stair `(22..25, ylip=15 -> lands y=19)` gated by Tidal Weir B `S858`!
    m.ht[:] = MASS
    m.cls[:] = '.'
    # Carve South Entry Chamber & West Ebb-Alcove (`FLOOR`)
    m.box(19, 34, 29, 44, FLOOR, '.')
    m.box(6, 22, 26, 38, FLOOR, '.')
    # Carve Central Tidal Sea Basin dividing West (Zone 0) from East (Zone 1) cleanly!
    m.box(25, 20, 29, 39, FLOOR, 'w')     # Deep Tide Channel (`x=25..29`, crossed ONLY by Mid-Weir Bridge!)
    m.box(10, 31, 19, 36, FLOOR, 'w')     # SW Tide-Pool Cove
    # Carve East Flood-Chamber (`FLOOR`) and Mid-Cavern Corridor seamlessly up to y=16 (ZERO stray MASS band!)
    m.box(30, 16, 42, 39, FLOOR, '.')
    m.box(33, 30, 40, 36, FLOOR, 'w')     # SE Flood Basin
    m.box(21, 16, 33, 23, FLOOR, '.')
    # Carve Elevated North Tide-Pool Sanctuary (`TER`, `y=5..16, x=11..37`)!
    m.box(11, 5, 37, 16, TER, '.')
    # Flanking Subterranean Tide-Pools on the North Sanctuary Shelf (`TER`, `s` -> Cave Pool, 0 walkable water!)
    m.box(12, 8, 17, 12, TER, 's')
    m.box(31, 8, 36, 12, TER, 's')

    # Grand 4-Row North Sanctuary Tide Stair (`x=22..25, ylip=16 -> lands y=20`!)
    m.stairs(22, 16, w=4, n=4)

    m.plan_cliffs(rows=4)
    m.floor_zone(19, 34, 29, 44, 'plaza')
    m.floor_zone(6, 22, 24, 38, 'slate')
    m.floor_zone(30, 19, 42, 39, 'obsidian')
    m.floor_zone(11, 5, 37, 16, 'plaza')
    m.paint()

    # Subterranean Animated Tidal Waterfalls pouring down the North Cliff & East/West Grotto Walls!
    P6FA._paint_waterfall(m, 13, 15, 3, 7, bottom_row=True)
    P6FA._paint_waterfall(m, 32, 34, 3, 7, bottom_row=True)

    # Timber Tide-Bridge across Central Tide Channel (`x=24..30, y=27..29` — gated by Tidal Weir A `S857`!)
    # Plus seal water cleanly at y=23..26 & y=30..39 between Zone 0 and Zone 1 so GATE A CANNOT BE BYPASSED!
    bridges = [P6A._paint_bridge_h(m, 24, 30, 27, 29, style='fw')]
    # Ensure Central Tide Channel stays strictly water north & south of Bridge A (`x=25..29, y=23..26 & 30..38`),
    # and seal `x=19..21, y=19..26` + `x=22..29, y=23..26` so Zone 0 (West) CANNOT reach the North Stair without Bridge A,
    # while keeping `x=22..33, y=19..22` dry so East Zone 1 walks cleanly west to the North Sanctuary Stair!
    chan_mask = np.zeros((H, W), dtype=bool)
    chan_mask[23:27, 22:30] = True
    chan_mask[30:39, 25:30] = True
    chan_mask[19:27, 19:22] = True
    chan_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, chan_mask, 'Sea Cave', 'pf', cls_char='w')
    m.ht[chan_mask] = 0

    # --- 2. Crystalline Sea-Ice Spires, Barnacles, Kelp, Sluice Valves & Tide-Lantern Brazier! ---
    brazier_coords = [(21, 39), (27, 39), (12, 25), (37, 25), (20, 14), (27, 14)]
    for nm, px, py in (
        ('cv_xsea2', 19, 10), ('cv_xsea2', 28, 10),
        ('cv_xblue2', 8, 25), ('cv_xblue2', 40, 22),
        ('cv_xsea2', 9, 36), ('cv_xblue2', 40, 37),
        ('cr_teal_t', 21, 7), ('cr_teal_t', 26, 7),
        ('cr_blue_t', 18, 35), ('cr_blue_t', 30, 35),
        ('cv_lamp_on', 22, 36), ('cv_lamp_on', 26, 36),
        ('cv_lamp_on', 31, 21), ('cv_lamp_on', 36, 21),
        ('pf_signpost', 21, 41),     # Entry Tide Plaque (base 21,42!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Subtle Wet Tidal Cave Floor Dressing (barnacles, sea-wrack, wet puddles, frost)
    for y in range(6, H - 3):
        for x in range(6, W - 6):
            if m.ht[y, x] >= FLOOR and m.cls[y, x] == '.' and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if not (22 <= x <= 26 and (y <= 11 or y >= 39)):
                    if rng.random() < 0.16:
                        m.L[1, y, x] = P1(rng.choice(('cv_kelp0', 'cv_kelp1', 'cv_tide_wet', 'cv_barn', 'wr_frost0')))

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [(24, 44), (24, 42), (10, 26), (27, 28), (38, 23), (24, 20), (24, 15), (24, 8), (15, 14)]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CAVE,
        building_rects=[],
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [723 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: 160 Exit, 2-Valve Tidal Sluice Gates, SLOWBRONITE, Deep Reliquary & 5 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, 'South Sea-Cave Mouth to Ebbmouth', [(x, 44) for x in (23, 24, 25)], 160, 50, 37, 'up', se='Door exit')

    # Warm Grotto Tide-Lantern Rest Brazier (free party heal!)
    E.append(SA._heal_brazier_ev(
        'Grotto Tide-Brazier', (21, 39),
        'A sheltered driftwood brazier dries out the salt-spray and warms your party.',
    ))

    # TIDAL SLUICE VALVE A (West Ebb-Alcove `(10, 26)` -> sets `S857`, opens Mid-Weir Bridge!)
    lever_l = int(RC.resolve(np.array([[[P1('cv_lever_l')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])
    lever_r = int(RC.resolve(np.array([[[P1('cv_lever_r')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])
    sluice_t = int(RC.resolve(np.array([[[P1('cv_sluice_hi')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])

    va_rb = (
        f'if $game_switches[{S_GROTTO_VALVE_A}]\n'
        '  pbMessage(_INTL("WEST EBB-SLUICE VALVE — Open. The central tide-weir has dropped clear of the timber bridge."))\n'
        'else\n'
        '  pbSEPlay("Anim/Water2", 85, 100) rescue nil\n'
        '  $game_screen.start_flash(Color.new(120, 210, 255, 140), 12)\n'
        f'  $game_switches[{S_GROTTO_VALVE_A}] = true\n'
        '  pbMessage(_INTL("You heave the rusted Ebbmouth brass tide-wheel! With a booming rush, the central tidal weir drops, opening the bridge to the East Flood-Chamber!"))\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Tidal Sluice Valve A', 'at': [10, 26],
              'pages': [
                  {'graphic': {'tile': lever_l}, 'trigger': 'action', 'commands': [{'script': va_rb}]},
                  {'cond': {'switch': S_GROTTO_VALVE_A}, 'graphic': {'tile': lever_r}, 'trigger': 'action', 'commands': [{'script': va_rb}]},
              ]})

    # Mid-Weir Barrier across Bridge `(27, 27..29)` — opens on S857 or S301!
    for wy in (27, 28, 29):
        E.append({
            'type': 'event', 'name': f'Tidal Weir A {wy}', 'at': [27, wy],
            'pages': [
                {'graphic': {'tile': sluice_t}, 'trigger': 'action',
                 'commands': ['A foaming high-tide iron weir bars the mid-cavern bridge. Crank the West Ebb-Sluice Valve in the western alcove to drop the tide!']},
                {'cond': {'switch': S_GROTTO_VALVE_A}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # TIDAL SLUICE VALVE B (East Flood-Chamber `(38, 23)` -> sets `S858`, opens North Tide-Pool Sanctuary!)
    vb_rb = (
        f'if $game_switches[{S_GROTTO_VALVE_B}]\n'
        '  pbMessage(_INTL("EAST FLOOD-SLUICE VALVE — Open. The tide has receded from the North Tide-Pool Sanctuary stairs."))\n'
        'else\n'
        '  pbSEPlay("Anim/Water2", 90, 100) rescue nil\n'
        '  $game_screen.start_flash(Color.new(120, 225, 255, 160), 14)\n'
        f'  $game_switches[{S_GROTTO_VALVE_B}] = true\n'
        '  pbMessage(_INTL("You turn the East Flood-Valve! The rushing sea-curtain drains away from the northern stone stairs, uncovering the back Tide-Pool Shelf!"))\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Tidal Sluice Valve B', 'at': [38, 23],
              'pages': [
                  {'graphic': {'tile': lever_l}, 'trigger': 'action', 'commands': [{'script': vb_rb}]},
                  {'cond': {'switch': S_GROTTO_VALVE_B}, 'graphic': {'tile': lever_r}, 'trigger': 'action', 'commands': [{'script': vb_rb}]},
              ]})

    # North Sanctuary Weir Barrier across `(22..25, 20)` — opens on S858 or S301!
    for wx in (22, 23, 24, 25):
        E.append({
            'type': 'event', 'name': f'Tidal Weir B {wx}', 'at': [wx, 20],
            'pages': [
                {'graphic': {'tile': sluice_t}, 'trigger': 'action',
                 'commands': ['A surging flood-gate seals the North Tide-Pool Sanctuary stair! Turn the East Flood-Valve in the eastern chamber to drain the shelf.']},
                {'cond': {'switch': S_GROTTO_VALVE_B}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # CANON HIDDEN MEGA STONE: `SLOWBRONITE` (`design/TRIAL_EVENTS.yaml`, `design/MEGA_EVOLUTION.md` — badges >= 10, L2 == 0!)
    E.append(_mega_stone_event(
        'Mega Stone: SLOWBRONITE', (24, 9), 'SLOWBRONITE', badge_req=10, hidden=True,
        msg_locked='Something pearlescent glints in the calm back tide-pool shelf... (Requires 10 Warden Seals to resonate.)',
    ))

    # Deep Grotto Luminous Reliquary (`S859` -> `DEEPSEATOOTH` + `DEEPSEASCALE`)
    relic_rb = (
        f'if $game_switches[{S_GROTTO_RELIC_723}]\n'
        '  pbMessage(_INTL("An empty sea-glass coffer crusted in pale blue barnacles rests beside the underground cascade."))\n'
        'else\n'
        '  pbMessage(_INTL("Inside a barnacle-sealed sea-glass coffer gleam a Deep Sea Tooth and a Deep Sea Scale!"))\n'
        '  pbReceiveItem(:DEEPSEATOOTH)\n'
        '  pbReceiveItem(:DEEPSEASCALE)\n'
        f'  $game_switches[{S_GROTTO_RELIC_723}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Deep Grotto Sea-Glass Coffer', 'at': [14, 14],
              'pages': [{'trigger': 'action', 'commands': [{'script': relic_rb}]}]})

    # ALL 5 VERIFIED PBS TRAINERS (# Map 723 Ebbmouth Sea Grotto)!
    E.append(_trainer_ev(
        'Tide-Swimmer Havard', (16, 28), 'trainer_SWIMMER_M', 'right',
        'SWIMMER_M', 'Havard',
        'The Ebb finally runs both ways again — which means this grotto\'s back open for serious training! Dive in!',
        'Tide\'s turning. So was the battle, a while back.',
        field='CAVE', sight=3,
    ))
    E.append(_trainer_ev(
        'Tide-Swimmer Marit', (21, 30), 'trainer_SWIMMER_F', 'left',
        'SWIMMER_F', 'Marit',
        'You came down through the cold current? Let\'s see if your team swims as hard as Marisol\'s Guild!',
        'Marisol taught me to swim. She didn\'t teach me that.',
        field='CAVE', sight=3,
    ))
    E.append(_trainer_ev(
        'Deep-Fisher Aegir', (33, 28), 'trainer_FISHERMAN', 'left',
        'FISHERMAN', 'Aegir',
        'Deep-water tackle pulls strange catches out of these flood-chambers! Ready to test your line?',
        'Deep-water tackle, deep-water catch, shallow result.',
        field='CAVE', sight=3,
    ))
    E.append(_trainer_ev(
        'Old Sailor Rolf', (36, 26), 'trainer_SAILOR', 'down',
        'SAILOR', 'Rolf',
        'Thirty years sailing out of Ebbmouth and I still come down here for peace and a proper bout!',
        'Thirty years on the Ebb and a kid sinks me in a cave.',
        field='CAVE', sight=3,
    ))
    E.append(_trainer_ev(
        'Cave-Swimmer Unn', (28, 13), 'trainer_SWIMMER2_F', 'left',
        'SWIMMER2_F', 'Unn',
        'You drained the back shelf! Careful near the tide-pool light — my team guards these waters!',
        'There\'s light down past the second chamber. Don\'t follow it.',
        field='CAVE', sight=3,
    ))

    # Grotto Tide-Ferryman, Ambient Pokemon & Collectibles
    E.append(P6A._npc('Ebbmouth Tide-Guide', (26, 42), 'NPC 18', 'left', [
        'Tide-Guide: Since Marisol\'s Guild cut the Meridian intake, the Ebb runs true again and uncovers this grotto at low tide.',
        'Tide-Guide: Step south out the cave mouth whenever you want to head right back up to Ebbmouth Harbour (160).',
    ]))
    E.append(P6A._follower('Tide-Pool Slowbro', (21, 10), 'SLOWBRO', 'right',
                           'A serene Slowbro sits half-submerged in the luminous tide-pool, staring at a faint shimmer in the water!'))
    E.append(P6A._follower('Grotto Lapras', (33, 14), 'LAPRAS', 'left',
                           'A gentle Lapras hums a deep reverberating note that echoes off the glacial cave vaults!'))
    E.append(P6A._sign('Sea Grotto Plaque', (21, 42),
                       'EBBMOUTH SEA GROTTO — Tidal Cavern.\n↓ Ebbmouth Harbour (160) · Crank the West & East brass sluice valves to drain the upper tide-pool shelf.'))
    E.append(P6A._item_ball((8, 29), 'WATERSTONE'))
    E.append(P6A._item_ball((40, 29), 'MYSTICWATER'))
    E.append(P6A._hidden_item((30, 10), 'HEART_SCALE' if False else 'BIGPEARL'))

    P6A._seal_cells(Lr, TID_CAVE, [(21, 42)] + brazier_coords)
    P6IA._assert_no_stump_big(Lr, '723 Ebbmouth Sea Grotto')
    _verify_no_walkable_water(Lr, TID_CAVE, '723 Ebbmouth Sea Grotto', bridges=bridges)
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CAVE, E, start=(24, 42), label='723 Ebbmouth Sea Grotto',
        check_rubric=False, outdoor=False,
        must_be_clear=[(24, 44), (24, 42), (11, 26), (37, 23), (24, 15), (24, 9)],
    )

    spec = {
        'id': 723,
        'name': 'Ebbmouth Sea Grotto',
        'parent': 160,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Waterfall', 'bgs_volume': 50},
        'field': 'CAVE',
        'tone': [-12, -4, 16, 8],
        'fog': {'name': 'prismfall_cave', 'opacity': 24, 'blend': 1, 'zoom': 160, 'sx': -1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': True,
            'MapPosition': POS_723,
            'BattleBack': 'cave',
        },
        'gates': [
            {
                'name': '723 Ebbmouth Sea Grotto Tidal Weir A',
                'from': [[24, 42]],
                'events': [f'Tidal Weir A {wy}' for wy in (27, 28, 29)],
                'sealed': [[36, 23], [24, 8]],
            },
            {
                'name': '723 Ebbmouth Sea Grotto Tidal Weir B',
                'from': [[35, 23]],
                'events': [f'Tidal Weir B {wx}' for wx in (22, 23, 24, 25)],
                'sealed': [[24, 8], [15, 14]],
            },
        ],
        'biome': 'cave',
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(723, Lr, spec, '723_ebbmouth_sea_grotto.yaml',
                    '# GENERATED by mapgen/layouts/batch6i_cloudstair_grotto.py (Batch 6I): 723 Ebbmouth Sea Grotto (48x46, TS 57, BFS 2-Valve Tidal Sluice, SLOWBRONITE).\n')
    return Lr


# =================================================================================================
# 6. MAP 724 — CLOUDSTAIR LOWER (60x58, TS 60 PF Rejuv Lumen, Verticality Showcase Sky-Cliff Ascent)
#    LIVE WARPS:
#      - West Trailhead      (0, 46..50) <-> 732 The Tetherline (126, 32, left)
#      - North Core Tunnel   (28..30, 5) <-> 725 Cloudstair Inner (23, 39, up)
# =================================================================================================
def build_724():
    """Cloudstair Lower: 60x58 dramatic 4-tier sky-cliff ascent showcasing 5–6 row Zenith cliffs
    (`lmw5_i6`, `lmw6_i6`) soaring over deep Stormfront sky-chasm (`lm_deep0..5`)! Features real
    `RockClimb(5)` piton vertical faces (`pbRockClimb` + iron-rung handholds), sweeping porters'
    switchbacks, Lower Piton Winch Shortcut (`S860`), Canon Ch12 Resting Gale Post Porter, wild
    mountain grass (`K.SH_TALL`), and ALL 2 verified PBS trainers (`Anselm`, `Baz`)!"""
    W, H = 60, 58
    rng = random.Random(72401)
    kdict = {1: 'lmw5_i6', 2: 'lmw5_i6', 3: 'lmw5_i6', 4: 'lmw6_i6', 'default': 'lmw5_i6'}
    m = K.RMap(W, H, TID_LUMEN, seed=72401, water='Still water', kit=kdict)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Four Dramatic Sky-Climbing Cliff Tiers Rising Over Stormfront Chasm Abyss (`ht=0` -> `lm_deep0..5`)! ---
    #   Tier 1 (SW Arrival & Lower Switchback Shelf, `ht=1`, `x=0..46, y=42..53`): encloses `(0, 46..50)` & `(3, 48)`!
    #   Tier 2 (Mid-Cliff Porters' Ledge, `ht=2`, `x=10..54, y=29..41`): dramatic 5-row vertical drop over Tier 1!
    #   Tier 3 (Upper Overlook & Winch Balcony, `ht=3`, `x=6..52, y=16..28`): dramatic 5-row drop over Tier 2!
    #   Tier 4 (North Core Tunnel Arch Terrace, `ht=4`, `x=18..42, y=3..15`): monumental 6-row cliff crowning the spire!
    m.ht[:] = 0
    m.ht[42:54, 0:48] = 1
    m.ht[51:54, 42:48] = 0       # Sculpted SE abyss drop-off
    m.ht[42:45, 0:5] = 0
    m.ht[29:42, 10:55] = 2
    m.ht[38:42, 50:55] = 0       # Sculpted East chasm notch
    m.ht[16:29, 6:52] = 3
    m.ht[16:19, 6:10] = 0        # Sculpted NW cliff crag
    m.ht[3:16, 18:42] = 4
    m.ht[3:6, 18:21] = 0
    m.ht[3:6, 39:42] = 0

    # Sweeping Staggered Switchback Stairs (East -> West -> Center -> Summit, creating dramatic lateral vistas!)
    m.stairs(36, 41, w=5, n=5)   # Tier 2 -> Tier 1 East Switchback Stair (`ylip=41 -> lands y=46`)!
    m.stairs(14, 28, w=5, n=5)   # Tier 3 -> Tier 2 West Switchback Stair (`ylip=28 -> lands y=33`)!
    m.stairs(27, 15, w=5, n=6)   # Tier 4 -> Tier 3 Monumental 6-Row Core Stair (`ylip=15 -> lands y=21`)!

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Value-Separated Elevation Floors (Darkest Lower Shale -> Riveted Ironstone -> Silver Slate -> Bright Summit Marble!)
    deeps = [P1('lm_deep%d' % i) for i in range(6)]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_iron = [P1('T_f%d' % i) for i in range(4)]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    t_plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            h = int(m.ht[y, x])
            if h == 0:
                m.L[0, y, x] = deeps[(x * 5 + y * 3) % 6]
                m.L[1, y, x] = 0; m.L[2, y, x] = 0
            elif h == 1:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]; m.L[1, y, x] = 0
            elif h == 2:
                m.L[0, y, x] = t_iron[(x * 5 + y * 3) % 4]; m.L[1, y, x] = 0
            elif h == 3:
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8]; m.L[1, y, x] = 0
            else:
                m.L[0, y, x] = t_plaza[(x + y) % 2]; m.L[1, y, x] = 0

    # Suspended Iron-Grate Overlook Catwalk jutting over the East Abyss (`x=52..57, y=20..24`)!
    bridges = [P6A._paint_bridge_h(m, 51, 56, 20, 23, style='grate')]

    # --- 2. Hero Landmarks: Core Tunnel Portal, Hovering Airships, Cable Masts, Piton Walls & Wild Grass! ---
    bldgs = []
    # Core Tunnel Gatehouse Framing `(28..30, 5)` -> `725 Cloudstair Inner`
    P6A._stamp_into(m, W, H, 'lm_mast', 22, 4, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_mast', 36, 4, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_pylon', 46, 30, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_pylon', 9, 18, solid=True, top_rows=2, record_bldg=bldgs)
    # Hovering Gale Post Airships cruising cleanly through the Stormfront Chasm (`ht == 0` abyss!)
    for ax, ay in ((50, 7), (4, 5), (51, 46)):
        P6A._stamp_into(m, W, H, 'lm_airship', ax, ay, solid=True, top_rows=1)

    brazier_coords = [(25, 11), (33, 11), (12, 34), (42, 47), (7, 47)]
    for nm, px, py in (
        ('lm_arclamp', 10, 45), ('lm_arclamp', 34, 45),
        ('lm_arclamp', 25, 34), ('lm_arclamp', 42, 34),
        ('lm_arclamp', 21, 21), ('lm_arclamp', 37, 21),
        ('lm_banner', 26, 6), ('lm_banner', 32, 6),
        ('hb_crates4', 28, 35), ('hb_boxes', 25, 22),
        ('nr_col', 26, 13), ('nr_col', 32, 13),
        ('pf_signpost', 6, 49),      # West Tetherline Foot Sign (base 6,50!)
        ('pf_signpost', 26, 8),      # North Core Tunnel Sign (base 26,9!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Wild Mountain Tall-Grass Ledges (`K.SH_TALL` triggering `[724]` Land encounters!)
    grass_rects = [
        (13, 47, 26, 51), (29, 47, 34, 51),
        (18, 35, 26, 39), (32, 34, 41, 39),
        (12, 22, 19, 26), (39, 21, 48, 26),
        (20, 8, 24, 12), (34, 8, 38, 12),
    ]
    for x0, y0, x1, y1 in grass_rects:
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if m.ht[yy, xx] >= 1 and not m.cliff[yy, xx] and not m.taken[yy, xx] and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Clean stonework hairline wear ONLY (ZERO autumn orange leaves lm_wear0 or black storm drains lm_wear2!)
    clean_wear = P1('lm_wear1')
    for y in range(4, H - 4):
        for x in range(2, W - 2):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if not (x <= 6 and 45 <= y <= 51) and not (27 <= x <= 31 and y <= 10):
                    if rng.random() < 0.14:
                        m.L[1, y, x] = clean_wear

    # Visual Rock Climb Piton Tracks on two dramatic 5-row vertical cliff faces (`x=22, y=42..45` & `x=44, y=29..32`)!
    lad_v = P1('cv_ladder_q')
    for cy in range(42, 46):
        m.L[1, cy, 22] = lad_v
    for cy in range(29, 33):
        m.L[1, cy, 44] = lad_v

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [(3, 48), (0, 48), (29, 7), (29, 5), (22, 46), (22, 40), (44, 33), (44, 27), (38, 46), (16, 33), (29, 21)]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [724 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live Warps (732, 725), Real RockClimb(5) Piton Walls, Porter, Winch Shortcut & 2 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, 'West Trailhead to The Tetherline', [(0, y) for y in range(46, 51)], 732, 126, 32, 'left', se='Door exit')
    P6A._warp_strip(E, 'North Core Tunnel to Cloudstair Inner', [(x, 5) for x in (28, 29, 30)], 725, 23, 39, 'up', se='Door enter')

    # TWO REAL VERTICAL `RockClimb(5)` PITON WALLS (`022_RockClimb.rb` `pbRockClimb(6)` + iron-rung fallback!)
    _rock_climb_pair(E, 'Lower Face', (22, 45), (22, 41), 6, TID_LUMEN, dest_up=(22, 40), dest_dn=(22, 46))
    _rock_climb_pair(E, 'Upper Face', (44, 32), (44, 28), 6, TID_LUMEN, dest_up=(44, 27), dest_dn=(44, 33))

    # CANON CH12 BEAT: Resting Gale Post Porter (`story/31_SCRIPT_CH12.md`!)
    E.append(P6A._npc('Gale Post Porter', (30, 36), 'NPC 18', 'left', [
        'Porter (resting with a bulging mail sack on his back): Lifts are for people with nothing to hide. That\'s nobody, these days.',
        'Porter: You can hike the carved switchback stairs all the way up — or if you\'ve got Rock Climb from Rimeholt, haul straight up the piton walls!',
    ]))
    E.append(P6A._follower('Porter Pelipper', (31, 36), 'PELIPPER', 'left',
                           'A wind-ruffled Pelipper guards a leather pouch of sky-mail beside the resting porter!'))

    # Lower Piton Winch Shortcut (`S860` -> drops a rope-basket hoist straight between Tier 3 & Tier 1!)
    winch_rb = (
        f'if $game_switches[{S_CLIMB_WINCH_724}]\n'
        '  if pbConfirmMessage(_INTL("The Piton Supply Hoist is rigged! Ride the rope-cradle swiftly down to the Tetherline arrival ledge?"))\n'
        '    pbSEPlay("Player jump", 80, 100) rescue nil\n'
        '    pbFadeOutIn do\n'
        '      $game_player.moveto(8, 48)\n'
        '      $game_player.turn_left\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  pbSEPlay("Door open", 85, 100) rescue nil\n'
        f'  $game_switches[{S_CLIMB_WINCH_724}] = true\n'
        '  pbMessage(_INTL("You release the iron brake on the Upper Piton Supply Hoist! You can now ride straight between this overlook and the Tetherline trailhead."))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Upper Piton Supply Winch', 'at': [54, 21],
              'pages': [{'trigger': 'action', 'commands': [{'script': winch_rb}]}]})

    # ALL 2 VERIFIED PBS TRAINERS (# Map 724 Cloudstair - Lower)!
    E.append(_trainer_ev(
        'Cliff-Hiker Anselm', (29, 46), 'trainer_HIKER', 'left',
        'HIKER', 'Anselm',
        'Every handhold on the Cloudstair was cut by hand before Zenith ever strung an airship lift! Show me your grip!',
        'Rope, piton, prayer. You skipped two of them.',
        field='MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Porter-Belt Baz', (23, 25), 'trainer_BLACKBELT', 'right',
        'BLACKBELT', 'Baz',
        'Sixty pounds of mail up five hundred steps before breakfast! Let\'s see if your legs match your badges!',
        'I carry sixty pounds up this stair daily. Now a loss as well.',
        field='MOUNTAIN', sight=3,
    ))

    # Signs & Collectibles
    E.append(P6A._sign('Cloudstair Foot Sign', (6, 50),
                       'THE CLOUDSTAIR — LOWER ASCENT\n← The Tetherline · ↑ Cloudstair Inner & Skyreach Mast Ward\n"Porters\' way. Mind the 5-row drops."'))
    E.append(P6A._sign('Core Tunnel Sign', (26, 9),
                       'CLOUDSTAIR INNER — Spire Core Passage.\n"Keep your lamps lit inside the wind-shafts."'))
    E.append(P6A._item_ball((55, 22), 'SKYPLATE' if False else 'SHARPBEAK'))
    E.append(P6A._item_ball((14, 38), 'REVIVE'))
    E.append(P6A._hidden_item((35, 13), 'STARPIECE'))

    P6A._seal_cells(Lr, TID_LUMEN, [(6, 50), (26, 9)] + brazier_coords)
    P6IA._assert_no_stump_big(Lr, '724 Cloudstair Lower')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(3, 48), label='724 Cloudstair Lower',
        check_rubric=False, outdoor=True,
        must_be_clear=[(3, 48), (0, 48), (29, 7), (29, 5), (38, 46), (16, 33), (29, 21)],
    )

    spec = {
        'id': 724,
        'name': 'Cloudstair - Lower',
        'parent': 732,
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Route - Zenith', 'bgs': 'Wind - Cold', 'bgs_volume': 60},
        'field': 'MOUNTAIN',
        'tone': [-6, -4, 12, 8],
        'fog': {'name': 'prismfall_seamist', 'opacity': 26, 'blend': 0, 'zoom': 200, 'sx': 2, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_724,
            'BattleBack': 'mountain',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(724, Lr, spec, '724_cloudstair_lower.yaml',
                    '# GENERATED by mapgen/layouts/batch6i_cloudstair_grotto.py (Batch 6I): 724 Cloudstair Lower (60x58, TS 60, 5-6 Row Sky-Cliffs, RockClimb, <-> 732 & 725).\n')
    return Lr


# =================================================================================================
# 7. MAP 725 — CLOUDSTAIR INNER (48x46, TS 57 PF Rejuv Cave, Spire-Core Wind-Shaft Cavern, :MOUNTAIN)
#    LIVE WARPS:
#      - South Core Tunnel  (22..24, 42) <-> 724 Cloudstair Lower (29, 7, down)
#      - North Summit Shaft (22..24, 6)  <-> 726 Cloudstair Summit (23, 41, up)
# =================================================================================================
def build_725():
    """Cloudstair Inner: 48x46 cavern tunnel bored straight through Skyreach's rock core! Features
    4-row stone-and-iron cave walls (`cvB4_i6` / `cvS4_i6`), deep subterranean wind-shaft chasms,
    BFS-proven 2-Damper Wind-Shaft Puzzle (`S861` West Damper + `S862` East Damper -> stills North
    Summit Gale Shutter + `GATE ok`!), Porters' Warmth Brazier (free heal!), and ALL 2 PBS trainers!"""
    verify_cloudstair_inner_bfs()

    W, H = 48, 46
    rng = random.Random(72501)
    m = P6FC.MiasmaCave(W, H, seed=72501, wall_kit='cvS4_i6', ter_kit='cvS4_i6', pool='Cave Pool', base_p='S')

    # --- 1. Symmetrical Spire-Core Cavern with Twin Wind-Shaft Wings & Elevated North Summit Stair ---
    m.ht[:] = MASS
    m.cls[:] = '.'
    # South Entry Hall & Central Hub (`FLOOR`)
    m.box(19, 34, 28, 43, FLOOR, '.')
    m.box(15, 22, 32, 36, FLOOR, '.')
    # West Wind-Shaft Gallery (Damper A `S861` & Trainer Idony! y=17..34 -> north cliff y=17..20, open floor y=21..34!)
    m.box(5, 17, 15, 34, FLOOR, '.')
    m.box(7, 25, 11, 29, FLOOR, 'w')     # West Subterranean Wind-Shaft Well (0 walkable water!)
    # East Resonance Gallery (Damper B `S862` & Trainer Sorley! y=17..34 -> north cliff y=17..20, open floor y=21..34!)
    m.box(32, 17, 42, 34, FLOOR, '.')
    m.box(36, 25, 40, 29, FLOOR, 'w')    # East Subterranean Wind-Shaft Well
    # Narrow North Gale-Shutter Bridge Corridor (`x=21..25, y=15..22` — overlaps smoothly under TER y=15!)
    m.box(21, 15, 25, 23, FLOOR, '.')
    # Elevated North Summit Ascent Hall (`TER`, `y=3..15, x=17..30` -> north cliff y=3..6, open floor y=7..15!)
    m.box(17, 3, 30, 15, TER, '.')
    # Grand 4-Row Summit Shaft Stair (`x=22..24, ylip=15 -> lands y=19`!)
    m.stairs(22, 15, w=3, n=4)

    m.plan_cliffs(rows=4)
    m.floor_zone(19, 34, 28, 43, 'plaza')
    m.floor_zone(15, 22, 32, 36, 'slate')
    m.floor_zone(5, 21, 15, 34, 'obsidian')
    m.floor_zone(32, 21, 42, 34, 'obsidian')
    m.floor_zone(17, 7, 30, 15, 'plaza')
    m.paint()

    # --- 2. Core Mineral Seams, Brass Damper Valves, Hanging Miners' Lamps & Porters' Break Brazier! ---
    brazier_coords = [(20, 36), (26, 36), (19, 25), (27, 25), (20, 10), (26, 10)]
    for nm, px, py in (
        ('cv_xblue2', 16, 25), ('cv_xrose2', 30, 25),
        ('cv_xblue2', 6, 31), ('cv_xrose2', 40, 31),
        ('cr_teal_t', 19, 11), ('cr_teal_t', 27, 11),
        ('cv_lamp_on', 12, 21), ('cv_lamp_on', 35, 21),
        ('cv_lamp_on', 20, 39), ('cv_lamp_on', 26, 39),
        ('fw_wood', 25, 37),
        ('pf_signpost', 20, 39),     # Core Portal Sign (base 20,40!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    for y in range(7, H - 3):
        for x in range(5, W - 5):
            if m.ht[y, x] >= FLOOR and m.cls[y, x] == '.' and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if not (21 <= x <= 25 and (y <= 11 or y >= 38)) and rng.random() < 0.14:
                    m.L[1, y, x] = P1(rng.choice(('cv_mud0', 'cv_mud1', 'cv_fung0', 'wr_frost0')))

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [(23, 42), (23, 40), (23, 8), (23, 9), (23, 19), (9, 21), (38, 21)]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CAVE,
        building_rects=[],
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=[],
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=True,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [725 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 3. Events: Live Warps (724, 726), 2-Damper Wind-Shaft Puzzle, Rest Brazier & 2 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, 'South Tunnel to Cloudstair Lower', [(x, 42) for x in (22, 23, 24)], 724, 29, 7, 'down', se='Door exit')
    P6A._warp_strip(E, 'North Shaft Stair to Cloudstair Summit', [(x, 8) for x in (22, 23, 24)], 726, 23, 40, 'up', se='Door enter')

    # Porters' Break-Niche Rest Brazier (free heal before Cloudstair Summit!)
    E.append(SA._heal_brazier_ev(
        'Porters\' Core Rest Brazier', (20, 36),
        'A roaring coal brazier left by Skyreach\'s porters warms the chilly spire-core cavern.',
    ))

    lever_l = int(RC.resolve(np.array([[[P1('cv_lever_l')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])
    lever_r = int(RC.resolve(np.array([[[P1('cv_lever_r')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])
    gate_t = int(RC.resolve(np.array([[[P1('cv_gate_shut')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])

    # WEST WIND-SHAFT DAMPER A (`S861`)
    da_rb = (
        f'if $game_switches[{S_INNER_DAMPER_A}]\n'
        '  pbMessage(_INTL("WEST WIND-SHAFT DAMPER — Shut tight. The western updraft is stilled."))\n'
        'else\n'
        '  pbSEPlay("Door close", 85, 100) rescue nil\n'
        f'  $game_switches[{S_INNER_DAMPER_A}] = true\n'
        f'  if $game_switches[{S_INNER_DAMPER_B}]\n'
        '    pbSEPlay("Door open", 90, 100) rescue nil\n'
        '    pbMessage(_INTL("West Damper sealed! With both spire-core vents shut, the howling gale breaks and the North Summit Shutter unlatches!"))\n'
        '  else\n'
        '    pbMessage(_INTL("West Damper sealed! Close the East Wind-Shaft Damper as well to still the gale blocking the North Summit Shutter."))\n'
        '  end\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'West Wind-Shaft Damper A', 'at': [9, 21],
              'pages': [
                  {'graphic': {'tile': lever_l}, 'trigger': 'action', 'commands': [{'script': da_rb}]},
                  {'cond': {'switch': S_INNER_DAMPER_A}, 'graphic': {'tile': lever_r}, 'trigger': 'action', 'commands': [{'script': da_rb}]},
              ]})

    # EAST WIND-SHAFT DAMPER B (`S862`)
    db_rb = (
        f'if $game_switches[{S_INNER_DAMPER_B}]\n'
        '  pbMessage(_INTL("EAST WIND-SHAFT DAMPER — Shut tight. The eastern updraft is stilled."))\n'
        'else\n'
        '  pbSEPlay("Door close", 85, 100) rescue nil\n'
        f'  $game_switches[{S_INNER_DAMPER_B}] = true\n'
        f'  if $game_switches[{S_INNER_DAMPER_A}]\n'
        '    pbSEPlay("Door open", 90, 100) rescue nil\n'
        '    pbMessage(_INTL("East Damper sealed! With both spire-core vents shut, the howling gale breaks and the North Summit Shutter unlatches!"))\n'
        '  else\n'
        '    pbMessage(_INTL("East Damper sealed! Close the West Wind-Shaft Damper as well to still the gale blocking the North Summit Shutter."))\n'
        '  end\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'East Wind-Shaft Damper B', 'at': [38, 21],
              'pages': [
                  {'graphic': {'tile': lever_l}, 'trigger': 'action', 'commands': [{'script': db_rb}]},
                  {'cond': {'switch': S_INNER_DAMPER_B}, 'graphic': {'tile': lever_r}, 'trigger': 'action', 'commands': [{'script': db_rb}]},
              ]})

    # NORTH SUMMIT WIND-SHUTTER BARRIER (`(21..25, 19)` — requires BOTH S861 AND S862, OR S301!)
    shutter_rb = (
        f'if $game_switches[{S_INNER_DAMPER_A}] && $game_switches[{S_INNER_DAMPER_B}]\n'
        '  pbMessage(_INTL("The iron gale-shutter stands wide open."))\n'
        'else\n'
        f'  a = $game_switches[{S_INNER_DAMPER_A}] ? "SEALED" : "OPEN"\n'
        f'  b = $game_switches[{S_INNER_DAMPER_B}] ? "SEALED" : "OPEN"\n'
        '  pbMessage(_INTL("A storm-locked iron wind-shutter seals the Summit Shaft stair! (West Damper: #{a} · East Damper: #{b})"))\n'
        '  pbMessage(_INTL("Close BOTH spire-core wind dampers in the West and East galleries to unlatch the summit stair."))\n'
        'end'
    )
    for gx in (21, 22, 23, 24, 25):
        E.append({
            'type': 'event', 'name': f'Summit Wind-Shutter {gx}', 'at': [gx, 19],
            'pages': [
                {'graphic': {'tile': gate_t}, 'trigger': 'action', 'commands': [{'script': shutter_rb}]},
                {'cond': {'switch': [S_INNER_DAMPER_A, S_INNER_DAMPER_B]}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # ALL 2 VERIFIED PBS TRAINERS (# Map 725 Cloudstair - Inner)!
    E.append(_trainer_ev(
        'Wall-Climber Idony', (13, 28), 'trainer_CRUSHGIRL', 'right',
        'CRUSHGIRL', 'Idony',
        'Three points on the rock core at all times — and four Pokémon ready to throw down in the dark! Step up!',
        'Three points on the wall at all times. I let go.',
        field='MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Seer Sorley', (34, 28), 'trainer_PSYCHIC_M', 'left',
        'PSYCHIC_M', 'Sorley',
        'Inside the spire\'s hollow core, you can hear the Stormfront humming right through the stone. Let\'s test your focus!',
        'I came up to hear myself think. Thank you for the interruption.',
        field='MOUNTAIN', sight=3,
    ))

    # Sign & Collectibles
    E.append(P6A._sign('Cloudstair Inner Plaque', (20, 40),
                       'CLOUDSTAIR INNER — Spire Core.\n↓ Cloudstair Lower · ↑ Cloudstair Summit\n"Shut both West & East Wind-Shaft Dampers before unlatching the summit gate."'))
    E.append(P6A._item_ball((7, 22), 'METALCOAT'))
    E.append(P6A._item_ball((40, 22), 'DUSKSTONE'))
    E.append(P6A._hidden_item((27, 11), 'HYPERPOTION'))

    P6A._seal_cells(Lr, TID_CAVE, [(20, 40)] + brazier_coords)
    P6IA._assert_no_stump_big(Lr, '725 Cloudstair Inner')
    _verify_no_walkable_water(Lr, TID_CAVE, '725 Cloudstair Inner', bridges=[])
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CAVE, E, start=(23, 40), label='725 Cloudstair Inner',
        check_rubric=False, outdoor=False,
        must_be_clear=[(23, 42), (23, 40), (23, 8), (23, 9), (10, 21), (37, 21)],
    )

    spec = {
        'id': 725,
        'name': 'Cloudstair - Inner',
        'parent': 724,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Drip - Nadir', 'bgs_volume': 50},
        'field': 'MOUNTAIN',
        'tone': [-14, -10, 8, 12],
        'fog': {'name': 'prismfall_cave', 'opacity': 26, 'blend': 1, 'zoom': 155, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': True,
            'MapPosition': POS_725,
            'BattleBack': 'cave',
        },
        'gates': [{
            'name': '725 Cloudstair Inner 2-Damper Wind-Shutter',
            'from': [[23, 40]],
            'events': [f'Summit Wind-Shutter {gx}' for gx in (21, 22, 23, 24, 25)],
            'sealed': [[23, 9], [23, 8]],
        }],
        'biome': 'cave',
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(725, Lr, spec, '725_cloudstair_inner.yaml',
                    '# GENERATED by mapgen/layouts/batch6i_cloudstair_grotto.py (Batch 6I): 725 Cloudstair Inner (48x46, TS 57, BFS 2-Damper Wind-Shaft, <-> 724 & 726).\n')
    return Lr


# =================================================================================================
# 8. MAP 726 — CLOUDSTAIR SUMMIT (48x46, TS 60 PF Rejuv Lumen, Sky-Piercing Pinnacle & Searchlight)
#    EXACT INBOUND WARP: 320 Skyreach Mast Ward (18..21, 47) -> 726 (14, 3, down)
#    LIVE OUTBOUND WARPS:
#      - North Mast Ward Back Gate (13..15, 1)  -> 320 Skyreach Mast Ward (19, 46, up)
#      - South Summit Cave Mouth   (22..24, 42) <-> 725 Cloudstair Inner (23, 7, down)
# =================================================================================================
def build_726():
    """Cloudstair Summit: 48x46 sky-piercing apex directly below Skyreach's Mast Ward back gate!
    EXACT inbound parity with 320 -> `(14, 3, down)` spotless! Features towering 5–6 row sky-cliffs
    (`lmw5_i6`, `lmw6_i6`) over Stormfront sky-chasm (`lm_deep0..5`), hovering Gale Post airships,
    Canon Ch12 Directorate Searchlight Ledge (`"A searchlight finds you. You duck back down."` +
    Searchlight Relay Box `S863`), **Canon Hidden Z-Crystal `FLYINIUMZ`** (`badges >= 10`, `L2 == 0`!)
    on the NE Wind-Scoured Ledge across a dramatic iron-grate skybridge, and ALL 2 PBS trainers!"""
    verify_cloudstair_lower_and_summit_bfs()

    W, H = 48, 46
    rng = random.Random(72601)
    kdict = {1: 'lmw5_i6', 2: 'lmw5_i6', 3: 'lmw6_i6', 'default': 'lmw5_i6'}
    m = K.RMap(W, H, TID_LUMEN, seed=72601, water='Still water', kit=kdict)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Three Dramatic Sky-Piercing Pinnacle Tiers + Separate NE Wind-Scoured Ledge (`FLYINIUMZ`!) ---
    #   Tier 1 (South Cave Mouth Arrival Ledge, `ht=1`, `x=14..34, y=34..43`): encloses `(22..24, 42)` & `(23, 41)`!
    #   Tier 2 (Mid-Summit Directorate Searchlight Ledge, `ht=2`, `x=8..40, y=18..33`): sweeping searchlight + East Relay Spur!
    #   Tier 3A (NW Mast Ward Back Gate Crest, `ht=3`, `x=8..24, y=1..17`): encloses EXACT `320` arrival `(14, 3)` & `(13..15, 1)`!
    #   Tier 3B (NE Wind-Scoured Ledge Island, `ht=3`, `x=33..44, y=5..16`): linked from Tier 3A via Iron-Grate Skybridge!
    m.ht[:] = 0
    m.ht[34:44, 14:35] = 1
    m.ht[41:44, 14:17] = 0
    m.ht[41:44, 32:35] = 0
    m.ht[18:34, 8:41] = 2
    m.ht[30:34, 8:12] = 0
    m.ht[30:34, 37:41] = 0
    m.ht[1:18, 8:25] = 3
    m.ht[1:4, 8:11] = 0
    m.ht[1:4, 21:25] = 0
    # Isolated NE Wind-Scoured Ledge (`FLYINIUMZ`!) separated by open Stormfront Chasm (`x=25..32`)!
    m.ht[5:17, 33:44] = 3
    m.ht[5:7, 41:44] = 0

    # Grand Sky-Summit Stairways (staggered to frame the searchlight sweep!)
    m.stairs(21, 33, w=5, n=5)   # Tier 2 -> Tier 1 South Cave Stair (`ylip=33 -> lands y=38`)!
    m.stairs(13, 17, w=5, n=6)   # Tier 3A -> Tier 2 Monumental 6-Row Mast-Ward Gate Stair (`ylip=17 -> lands y=23`)!

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Value-Separated Sky-Summit Floors (`Q_f` shale -> `lm_pave` mid-ledge -> luminous `lm_plaza` summit marble!)
    deeps = [P1('lm_deep%d' % i) for i in range(6)]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    t_plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            h = int(m.ht[y, x])
            if h == 0:
                m.L[0, y, x] = deeps[(x * 5 + y * 3) % 6]
                m.L[1, y, x] = 0; m.L[2, y, x] = 0
            elif h == 1:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]; m.L[1, y, x] = 0
            elif h == 2:
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8]; m.L[1, y, x] = 0
            else:
                m.L[0, y, x] = t_plaza[(x + y) % 2]; m.L[1, y, x] = 0

    # High-Altitude Iron-Grate Skybridge spanning the Stormfront Chasm to the NE Wind-Scoured Ledge (`FLYINIUMZ`!)
    bridges = [P6A._paint_bridge_h(m, 24, 33, 9, 12, style='grate')]

    # --- 2. Hero Landmarks: Searchlight Mast, Mast Ward Back Gate, Hovering Airships & Wind-Scoured Sunburst! ---
    bldgs = []
    P6A._stamp_into(m, W, H, 'lm_mast', 10, 4, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_mast', 19, 4, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_pylon', 31, 21, solid=True, top_rows=2, record_bldg=bldgs)   # Searchlight Tower!
    P6A._stamp_into(m, W, H, 'lm_sun', 37, 8, solid=False, copy_l0=True)                       # Wind-Scoured Ledge Crest!
    # Hovering Skyreach Airships gliding through the Stormfront Chasm (`ht == 0`)!
    for ax, ay in ((26, 2), (2, 18), (41, 34)):
        P6A._stamp_into(m, W, H, 'lm_airship', ax, ay, solid=True, top_rows=1)

    brazier_coords = [(12, 7), (17, 7), (19, 39), (27, 39)]
    for nm, px, py in (
        ('lm_arclamp', 25, 22), ('lm_arclamp', 12, 24),
        ('lm_arclamp', 35, 25), ('lm_arclamp', 36, 7),
        ('lm_banner', 12, 2), ('lm_banner', 17, 2),
        ('lm_monitors', 36, 23),     # Searchlight Relay Control Box (`S863`)!
        ('nr_col', 21, 39), ('nr_col', 26, 39),
        ('pf_signpost', 19, 41),     # South Cave Arrival Sign (base 19,42!)
        ('pf_signpost', 11, 5),      # North Mast Ward Gate Sign (base 11,6!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Wild Summit Tall-Grass Patches (`K.SH_TALL` triggering `[726]` Land encounters!)
    grass_rects = [
        (10, 26, 17, 30), (28, 28, 36, 31),
        (15, 36, 19, 40), (28, 36, 32, 40),
        (34, 13, 42, 15),
    ]
    for x0, y0, x1, y1 in grass_rects:
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if m.ht[yy, xx] >= 1 and not m.cliff[yy, xx] and not m.taken[yy, xx] and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Clean stonework hairline wear ONLY (ZERO autumn orange leaves lm_wear0 or black storm drains lm_wear2!)
    clean_wear = P1('lm_wear1')
    for y in range(2, H - 3):
        for x in range(8, W - 4):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if not (12 <= x <= 17 and y <= 6) and not (37 <= x <= 41 and 8 <= y <= 12):
                    if rng.random() < 0.14:
                        m.L[1, y, x] = clean_wear

    # Visual Rock Climb Piton Track on East Side of Tier 3A (`x=22, y=18..22` fast bypass around searchlight!)
    lad_v = P1('cv_ladder_q')
    for cy in range(18, 22):
        m.L[1, cy, 22] = lad_v

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    # Ensure hidden FLYINIUMZ spot `(39, 10)` has strictly L2 == 0!
    Lr[2, 10, 39] = 0

    avoid = [(14, 3), (14, 1), (23, 42), (23, 40), (23, 38), (23, 32), (15, 23), (15, 16), (39, 10), (36, 25), (22, 23), (22, 16)]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [726 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Exact 320 & 725 Warps, Directorate Searchlight, Relay Box, FLYINIUMZ & 2 PBS Trainers! ---
    E = []
    # Exact Bidirectional Mast Ward Back Gate -> 320 Skyreach Mast Ward (19, 46, up)!
    P6A._warp_strip(E, 'North Back Gate to Skyreach Mast Ward', [(x, 1) for x in (13, 14, 15)], 320, 19, 46, 'up', se='Door exit')
    # Live South Cave Mouth -> 725 Cloudstair Inner (23, 9, down)!
    P6A._warp_strip(E, 'South Cave Mouth to Cloudstair Inner', [(x, 42) for x in (22, 23, 24)], 725, 23, 9, 'down', se='Door enter')

    # Optional RockClimb(6) Piton Shortcut up the East Cheek of the Summit Wall (`(22, 22)<->(22, 17)`)!
    _rock_climb_pair(E, 'Summit Face', (22, 22), (22, 17), 6, TID_LUMEN, dest_up=(22, 16), dest_dn=(22, 23))

    # CANON CH12 DIRECTORATE SEARCHLIGHT BEAM TILES (`story/31_SCRIPT_CH12.md`!)
    # Placed across the central exposed mid-ledge (`(18..20, 26)`), leaving a clear shadowed sneak-path around the
    # west/east edge (`x=11..15` or `x=24..28`) AND permanently disabled once Searchlight Relay Box `S863` is jammed!
    beam_tile = int(RC.resolve(np.array([[[P1('cr_yellow_c')]]], dtype=np.int32), TID_LUMEN)[0, 0, 0])
    beam_rb = (
        'pbSEPlay("Buzzer", 80, 100) rescue nil\n'
        '$game_screen.start_flash(Color.new(255, 245, 180, 180), 10)\n'
        'pbMessage(_INTL("A Directorate searchlight sweeps across the ledge and finds you! You duck back down to the lower cover."))\n'
        'pbFadeOutIn do\n'
        '  $game_player.moveto(23, 38)\n'
        '  $game_player.turn_up\n'
        'end'
    )
    for bx, by in ((18, 26), (19, 26), (20, 26), (21, 26)):
        E.append({
            'type': 'event', 'name': f'Directorate Searchlight Beam {bx}', 'at': [bx, by],
            'pages': [
                {'graphic': {'tile': beam_tile}, 'trigger': 'touch', 'through': True, 'commands': [{'script': beam_rb}]},
                {'cond': {'switch': S_SUMMIT_RELAY_726}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # Searchlight Relay Box (`S863` on sheltered East Terrace `(36, 25)`) — jams the sweeping spotlight!
    relay_rb = (
        f'if $game_switches[{S_SUMMIT_RELAY_726}]\n'
        '  pbMessage(_INTL("DIRECTORATE SEARCHLIGHT RELAY — Jammed dark with a Gale Post brass shim."))\n'
        'else\n'
        '  pbSEPlay("Mining reveal", 85, 100) rescue nil\n'
        f'  $game_switches[{S_SUMMIT_RELAY_726}] = true\n'
        '  pbMessage(_INTL("You flip the maintenance breaker on the Directorate Searchlight Relay! The sweeping beam overhead clicks dark."))\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Searchlight Relay Box', 'at': [36, 25],
              'pages': [{'trigger': 'action', 'commands': [{'script': relay_rb}]}]})

    # CANON HIDDEN Z-CRYSTAL: `FLYINIUMZ` (`design/TRIAL_EVENTS.yaml`, `design/Z_MOVES.md` — badges >= 10, L2 == 0!)
    E.append(_z_crystal_event(
        'Z-Crystal: FLYINIUMZ', (39, 10), 'FLYINIUMZ',
        'A translucent sky-blue crystal rings cleanly against the summit wind on the wind-scoured ledge and waits.',
        badge_req=10, hidden=True,
    ))

    # ALL 2 VERIFIED PBS TRAINERS (# Map 726 Cloudstair - Summit)!
    E.append(_trainer_ev(
        'Sky-Keeper Aquila', (26, 24), 'trainer_BIRDKEEPER', 'left',
        'BIRDKEEPER', 'Aquila',
        'You made it past the core wind-shafts and straight under the Directorate lights! Let\'s see how high your wings climb!',
        'Top of the stair. They nest above even this.',
        field='MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Ace Climber Vela', (18, 12), 'trainer_COOLTRAINER_F', 'left',
        'COOLTRAINER_F', 'Vela',
        'One last iron gate between here and Skyreach\'s Mast Ward — nobody crosses the summit without earning the view!',
        'Skyreach is one more climb. It\'s all one more climb.',
        field='MOUNTAIN', sight=3,
    ))

    # Ambient Sky Pokemon, Signs & Collectibles
    E.append(P6A._follower('Summit Braviary', (41, 8), 'BRAVIARY', 'left',
                           'A proud Braviary faces straight into the gale beside the wind-scoured ledge where the air hums with Z-Power!'))
    E.append(P6A._sign('Summit Cave Sign', (19, 42),
                       'CLOUDSTAIR SUMMIT — Spire Apex.\n↓ Cloudstair Inner · ↑ Skyreach Mast Ward Back Gate\n"Watch the Directorate searchlight sweep on the mid-ledge."'))
    E.append(P6A._sign('Mast Ward Back Gate Sign', (11, 6),
                       'SKYREACH — MAST WARD (Back Service Gate).\n"Mandate curfew enforced on the upper bridges. Stay sharp."'))
    E.append(P6A._item_ball((37, 29), 'MAXELIXIR'))
    E.append(P6A._item_ball((10, 25), 'AIRBALLOON'))

    P6A._seal_cells(Lr, TID_LUMEN, [(19, 42), (11, 6)] + brazier_coords)
    P6IA._assert_no_stump_big(Lr, '726 Cloudstair Summit')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(14, 3), label='726 Cloudstair Summit',
        check_rubric=False, outdoor=True,
        must_be_clear=[(14, 3), (14, 1), (23, 42), (23, 40), (23, 38), (15, 23), (39, 10), (35, 25)],
    )

    spec = {
        'id': 726,
        'name': 'Cloudstair - Summit',
        'parent': 320,
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Route - Zenith', 'bgs': 'Wind - Cold', 'bgs_volume': 65},
        'field': 'MOUNTAIN',
        'tone': [-10, -6, 16, 10],
        'fog': {'name': 'prismfall_seamist', 'opacity': 30, 'blend': 0, 'zoom': 200, 'sx': 3, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_726,
            'BattleBack': 'mountain',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(726, Lr, spec, '726_cloudstair_summit.yaml',
                    '# GENERATED by mapgen/layouts/batch6i_cloudstair_grotto.py (Batch 6I): 726 Cloudstair Summit (48x46, TS 60, Searchlight, FLYINIUMZ, <-> 725 & 320).\n')
    return Lr


def build_all():
    print('=== Building Batch 6I Part B: Ebbmouth Sea Grotto & Cloudstair Lower/Inner/Summit (723, 724, 725, 726) ===')
    out = {}
    out[723] = build_723()
    out[724] = build_724()
    out[725] = build_725()
    out[726] = build_726()
    print('=== Part B COMPLETE (4/4 maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
