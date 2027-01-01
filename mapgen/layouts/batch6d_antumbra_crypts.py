#!/usr/bin/env python3
"""mapgen/layouts/batch6d_antumbra_crypts.py — Act III/IV Batch 6D (Part A): Antumbra Crypts & Giratina's Reverse Depths
(5 Maps: 743 Antumbra Threshold, 768 The Dreaming Quarter, 804 Barrow of the Wardens, 805 Barrow Sanctum, 806 Giratina's Reverse Depths).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 743 Antumbra Threshold (76x56, TS 53 PF Rejuv Wild, Outdoor Route, :INVERSE, rubric: true):
      Haunting Elowen/Antumbra borderland gateway where perpetual dusk swallows the woods:
      * 5-row stepped dusk cliffs (`sh5_d6` & dry `rw5_d6`) + 3-4 row deep overlapping blue/violet twilight canopy
      * Centered (`cx=38`) tall lantern-lined monolith arch & ceremonial dusk causeway (`pf_chalkarch`, `nr_col`,
        `gd_spire`, `pf_lantern`, `fw_brazier`)
      * Twin uphill streams (`RJ Still water` + elevated `RJ Waterfall`) spanned by timber bridges with `depthkit.py`
        directional cast shadows & continuous cliff-foot AO (0 passability regressions!)
      * Canon Ch13 Beat: "Don't Look Back" (`V134 == 2 -> 3`, `S134`, `GO_LOOKING_BACK` + Archseer Dask + mirror-writing
        signpost + watching 6-winged shade reflections!)
      * Canon Trial Quest Hook: `AN_UMBRELLA` ("It Keeps the Rain In") + `Followers/HATENNA` in the East Pavilion!
      * All 2 Canonical PBS Trainers (`[PSYCHIC_M, Thaddeus]` & `[CHANNELER, Drusilla]`, `:INVERSE`, Lv 55-58!)
      * Live East Trail -> 752 The Looking-Glass Wood (1, 28); Guarded South -> 742; Guarded North -> 755!
  - 768 The Dreaming Quarter (68x52, TS 60 PF Rejuv Lumen, Outdoor Bleed Zone, :BLEED, rubric: true):
      Surreal moonlit ruined canyon mining plaza & drifting lantern walkways where memory echoes gather:
      * 100% LIVE WARP SYNCED with built 360 Cragholm: arrival at exact `(34, 15)` facing `left` on the elevated
        Cragholm Canyon Rim Terrace overlooking the moonlit ruined plaza & descending 5-row grand stair!
      * Return Rim Switchback Gate `(37, 14..16)` -> live warp back to 360 Cragholm `(1, 36, 'right')`!
      * Multi-tier 5-row obsidian-slate cliffs (`cvZ5_d6` & `lmw5_d6`), drifting lantern timber/stone walkways over
        moonlit reflection pools (`Still water`) with `depthkit.py` cast shadows & cliff-foot AO!
      * Canon Ch14 Content: Translucent memory mirages (Wedding, Cave-In, Old Hound), static `Komala` Lv 60
        (`Followers/KOMALA` in hammock nook), Glassfall Sliver (Ch14 #4 in sleeping miner's open hand), wild Bleed grass!
  - 804 Barrow of the Wardens (49x45, TS 59 PF Rejuv Manor, Interior Ancient Necropolis, :CAVE):
      Monumental ancient sunken stone necropolis & symmetrical tomb galleries (`cx=24`) honoring 18 generations of Wardens:
      * Twin vaulted West & East Tomb Galleries housing all 18 Replica-Plate Memorial Alcoves with canon inscriptions!
      * Pure-model BFS-verified Twin Vigil Brazier exploration loop (`S762` West + `S763` East) resonating the North
        Sanctum Seal leading up the grand crypt stairs into live **805 Barrow Sanctum** `(19, 29, 'up')`!
      * NW Looted Gem-Niche: `Followers/SABLEYE` + exact hidden Mega Stone **`SABLENITE`** (`badges >= 14`, `pf_mega_stone`)!
      * Verified PBS Trainer `[CHANNELER, Umbra]`, translucent Revenant Lord Faraday, Aldous's gravestone, Vigil Medic!
  - 805 Barrow Sanctum (39x33, TS 59 PF Rejuv Manor, Interior Royal Crypt Sanctum, :HOLLOW_CATHEDRAL):
      Mathematically symmetric (`cx=19`) candlelit royal crypt sanctum:
      * Elevated North Royal Altar Dais housing the Altar of the Nameless Warden & visible Mega Stone **`GENGARITE`**
        (`Object ball`, `badges >= 14`, `pf_mega_stone`)!
      * West Chime Alcove: The Bell of AF 211 (`pf_bellpost` + static EventMon **`Bronzong "Six O'Clock"`** Lv 66)!
      * East Memorial Chapel: Ysolde's Vigil Lantern (free full heal before Giratina!) & Nameless Warden Chronicle Stele!
      * Centered Sunken Floor Seal (`18..20, 19`): The Barrow-Door Into the Sky (`V136 9 -> 10`) -> LIVE warp into
        **806 Giratina's Reverse Depths** `(27, 46, 'up')`! Live South Stair -> 804 `(24, 8, 'down')`!
  - 806 Giratina's Reverse Depths (55x51, TS 60 PF Rejuv Lumen, Multi-Island Distortion Boss Sanctuary, :INVERSE, rubric: true):
      Dramatic Distortion/Reverse World multi-island crystal-void boss sanctuary (`cx=27`, 5-row fractured cliffs):
      * Floating obsidian & silver-marble islands suspended over deep starry-indigo mirror-void (`lm_deep0..5`) framed
        by glowing twilight aurora curtains (`lm_veil0..2`) and floating fractured stone walkways (`depthkit.py` shadows)!
      * Exhaustively BFS-proven Reversal Bell & Twin Mirror-Stone Distortion Seal puzzle (`S566..S569`) unlocking the
        NE Postgame Distortion Rift to built **910 Antumbra - Distortion Core** + rare cache!
      * East Reversal Island: Optional Inverse Mirror Duel (`[REFLECTION, ???]`, Lv 66)!
      * Centered Tier-3 Giratina Origin Trial Arena (`lm_sun` + `lm_core` + 4 `lm_pylon` spires, exact center `(27, 11)`):
        **Giratina** (`Followers/GIRATINA_1` -> `Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)`, sets `S143`, `V136=11`)!
      * NW Far Edge `(19, 7)`: Canon Ruin Route Black Glass Pane (`:ch15_look_back`, visible/active when `ruin_unlocked`)!
      * Live South Portal -> 805 Barrow Sanctum `(19, 21, 'down')`; Live NE Rift -> **808 The Hush** `(34, 51, 'up')`!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6d_antumbra_crypts.py
"""
import os
import random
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
from cavekit import Cave, FLOOR, TER
from manor import Manor
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import batch6c_looking_glass as P6C
import act4_drowned_descent as P6B
from gravenmoor_town import GothicManor

TID_WILD = 53    # PF Rejuv Wild: 743 Antumbra Threshold
TID_MANOR = 59   # PF Rejuv Manor: 804 Barrow of the Wardens, 805 Barrow Sanctum
TID_LUMEN = 60   # PF Rejuv Lumen: 768 The Dreaming Quarter, 806 Giratina's Reverse Depths

# Canonical Story Flag IDs (design/FLAGS.md)
V_CH13_STEP = 134
S_CH13_ANTUMBRA = 134
V_CH15_STEP = 136
S_CH15_GIRATINA = 143
S_POSTGAME = 160

# Canonical Dungeon Puzzle Flags for 806 Reverse Depths (design/DUNGEON_PUZZLES.md L528)
S_REV_FLIP = 566
S_REV_PLATE_W = 567
S_REV_PLATE_E = 568
S_REV_SEAL = 569

# Local Batch 6D Switches (reserved 760..779 — 100% free repo-wide!)
S_KOMALA_768 = 760        # 768 Static Komala Lv 60 battled/caught
S_SLIVER_768 = 761        # 768 Glassfall Sliver (Ch14 #4) claimed
S_VIGIL_BRAZIER_W = 762   # 804 West Barrow Vigil Brazier lit
S_VIGIL_BRAZIER_E = 763   # 804 East Barrow Vigil Brazier lit
S_BARROW_SEAL_OPEN = 764  # 804 Sanctum Vigil Seal opened
S_BRONZONG_805 = 765      # 805 Static Bronzong "Six O'Clock" Lv 66 battled/caught
S_UMBRELLA_743 = 773      # 743 AN_UMBRELLA fallback completed
S_LOOK_BACK_DONE = 774    # 806 Ruin Route black glass pane resolved

# Register Prismfall v2 5-Row Tall Cliffs for Antumbra & Distortion
DK.extend_cliff_rows('sh', total_rows=5, register_as='sh5_d6')
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_d6')
_rw5['vines'] = None
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_d6')
DK.extend_cliff_rows('cvZ', total_rows=5, register_as='cvZ5_d6')


# =================================================================================================
# Pure-Model Exhaustive BFS Puzzle Proofs (804 Barrow Loop & 806 Reverse Depths Distortion Seal)
# =================================================================================================
def verify_barrow_loop_bfs():
    """Exhaustively prove solvability, move budget, zero bypasses & zero soft-locks from every
    reachable state for 804 Barrow of the Wardens Twin Vigil Brazier exploration loop."""
    adj = {
        'nave': ['west_gallery', 'east_gallery', 'sanctum_gate'],
        'west_gallery': ['nave', 'west_brazier'],
        'west_brazier': ['west_gallery'],
        'east_gallery': ['nave', 'east_brazier'],
        'east_brazier': ['east_gallery'],
        'sanctum_gate': ['nave', 'sanctum_stair'],
        'sanctum_stair': ['sanctum_gate'],
    }
    init = ('nave', False, False)
    q = deque([(init, 0)])
    dist = {init: 0}
    early = False
    min_d = None
    while q:
        (n, bw, be), d = q.popleft()
        if n == 'sanctum_stair':
            if not (bw and be):
                early = True
            elif min_d is None:
                min_d = d
        if n == 'west_brazier' and not bw:
            ns = (n, True, be)
            if ns not in dist:
                dist[ns] = d + 1; q.append((ns, d + 1))
        if n == 'east_brazier' and not be:
            ns = (n, bw, True)
            if ns not in dist:
                dist[ns] = d + 1; q.append((ns, d + 1))
        for nb in adj[n]:
            if nb == 'sanctum_stair' and not (bw and be):
                continue
            ns = (nb, bw, be)
            if ns not in dist:
                dist[ns] = d + 1; q.append((ns, d + 1))
    assert not early, '804 Barrow puzzle BROKEN: Sanctum Stair reachable before both Vigil Braziers!'
    assert min_d is not None, '804 Barrow puzzle UNSOLVABLE!'
    for st in dist:
        q2, seen2, ok = deque([st]), {st}, False
        while q2:
            n, bw, be = q2.popleft()
            if n == 'sanctum_stair':
                ok = True; break
            nxts = []
            if n == 'west_brazier' and not bw:
                nxts.append((n, True, be))
            if n == 'east_brazier' and not be:
                nxts.append((n, bw, True))
            for nb in adj[n]:
                if nb == 'sanctum_stair' and not (bw and be):
                    continue
                nxts.append((nb, bw, be))
            for ns in nxts:
                if ns not in seen2:
                    seen2.add(ns); q2.append(ns)
        assert ok, f'804 Barrow puzzle SOFT-LOCK from {st}!'
    print(f'  [804 BFS Proof] PASS | states={len(dist)} | min_actions={min_d} | 0 bypasses | 0 soft-locks!')


def verify_reverse_depths_bfs():
    """Exhaustively prove solvability, exact move budget, zero bypasses & zero soft-locks for
    806 Giratina's Reverse Depths Reversal Bell & Twin Mirror-Stone Distortion Seal puzzle."""
    # Rules (`design/DUNGEON_PUZZLES.md` L515-528):
    #   - West Mirror-Stone (pw) can only be seated when gravity is NORMAL (flipped == False).
    #   - East Mirror-Stone (pe) can only be seated when gravity is INVERTED (flipped == True).
    #   - Reversal Bell on Central Nexus flips gravity cleanly between False <-> True at any time.
    #   - Distortion Seal unlocks once BOTH pw and pe are seated simultaneously!
    adj = {
        'nexus': ['west_isle', 'east_isle', 'boss_arena', 'dist_seal'],
        'west_isle': ['nexus'],
        'east_isle': ['nexus'],
        'boss_arena': ['nexus'],
        'dist_seal': ['nexus'],
    }
    init = ('nexus', False, False, False)  # (node, flipped, pw, pe)
    q = deque([(init, 0)])
    dist = {init: 0}
    early = False
    min_d = None
    while q:
        (n, fl, pw, pe), d = q.popleft()
        if n == 'dist_seal':
            if not (pw and pe):
                early = True
            elif min_d is None:
                min_d = d
        nxts = []
        if n == 'nexus':
            nxts.append((n, not fl, pw, pe))
        if n == 'west_isle' and not fl and not pw:
            nxts.append((n, fl, True, pe))
        if n == 'east_isle' and fl and not pe:
            nxts.append((n, fl, pw, True))
        for nb in adj[n]:
            if nb == 'dist_seal' and not (pw and pe):
                continue
            nxts.append((nb, fl, pw, pe))
        for ns in nxts:
            if ns not in dist:
                dist[ns] = d + 1; q.append((ns, d + 1))
    assert not early, '806 Reverse Depths puzzle BROKEN: Distortion Seal opened early!'
    assert min_d is not None, '806 Reverse Depths puzzle UNSOLVABLE!'
    for st in dist:
        q2, seen2, ok = deque([st]), {st}, False
        while q2:
            n, fl, pw, pe = q2.popleft()
            if n == 'dist_seal':
                ok = True; break
            nxts = []
            if n == 'nexus':
                nxts.append((n, not fl, pw, pe))
            if n == 'west_isle' and not fl and not pw:
                nxts.append((n, fl, True, pe))
            if n == 'east_isle' and fl and not pe:
                nxts.append((n, fl, pw, True))
            for nb in adj[n]:
                if nb == 'dist_seal' and not (pw and pe):
                    continue
                nxts.append((nb, fl, pw, pe))
            for ns in nxts:
                if ns not in seen2:
                    seen2.add(ns); q2.append(ns)
        assert ok, f'806 Reverse Depths puzzle SOFT-LOCK from {st}!'
    print(f'  [806 BFS Proof] PASS | states={len(dist)} | min_actions={min_d} | 0 bypasses | 0 soft-locks!')


def _hidden_mega_stone_event(map_id, at, stone_sym, hint_text, found_text, done_text, req_badges=14, name=None):
    """Hidden Mega Stone placed on a solid/sealed niche tile (0 over_trigger?, bag-full-safe!)."""
    sc = (
        f'if $game_self_switches[[{map_id}, @event_id, "A"]]\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        f'elsif $player && $player.badge_count >= {req_badges} && !$bag.has?(:{stone_sym})\n'
        '  got = if defined?(pf_mega_stone)\n'
        f'    pf_mega_stone(:{stone_sym}, "{found_text}")\n'
        '  else\n'
        f'    pbMessage(_INTL("{found_text}"))\n'
        f'    pbReceiveItem(:{stone_sym})\n'
        '  end\n'
        '  if got\n'
        f'    $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        f'elsif $bag.has?(:{stone_sym})\n'
        f'  $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        'else\n'
        f'  pbMessage(_INTL("{hint_text}"))\n'
        'end'
    )
    return {
        'type': 'event',
        'name': name or f'Mega Stone: {stone_sym}',
        'at': list(at),
        'pages': [
            {'trigger': 'action', 'commands': [{'script': sc}]},
            {'cond': {'self': 'A'}, 'trigger': 'action', 'commands': [done_text]},
        ],
    }


def _mega_stone_event(map_id, at, stone_sym, hint_text, found_text, done_text, req_badges=14, name=None):
    """Visible Object ball Mega Stone using exact build.py cond: {self: A} schema!"""
    sc = (
        f'if $game_self_switches[[{map_id}, @event_id, "A"]]\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        f'elsif $player && $player.badge_count >= {req_badges} && !$bag.has?(:{stone_sym})\n'
        '  got = if defined?(pf_mega_stone)\n'
        f'    pf_mega_stone(:{stone_sym}, "{found_text}")\n'
        '  else\n'
        f'    pbMessage(_INTL("{found_text}"))\n'
        f'    pbReceiveItem(:{stone_sym})\n'
        '  end\n'
        '  if got\n'
        f'    $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        f'elsif $bag.has?(:{stone_sym})\n'
        f'  $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        'else\n'
        f'  pbMessage(_INTL("{hint_text}"))\n'
        'end'
    )
    return {
        'type': 'event', 'name': name or f'Mega Stone: {stone_sym}', 'at': list(at),
        'pages': [
            {'graphic': {'sprite': 'Object ball', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': sc}]},
            {'cond': {'self': 'A'}, 'trigger': 'action', 'through': True, 'commands': [done_text]},
        ],
    }


def _sliver_event(switch_id, sliver_num, at, intro_text, claim_text, done_text, name=None):
    """Glassfall Sliver event using exact build.py cond: {switch: switch_id} schema!"""
    sc = (
        f'if $game_switches[{switch_id}]\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        'else\n'
        f'  pbMessage(_INTL("{intro_text}"))\n'
        '  pfm_item(:GLASSFALL_SLIVER, 1, "Glassfall Sliver") if defined?(pfm_item)\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{switch_id}] = true\n'
        f'  pbMessage(_INTL("{claim_text}"))\n'
        'end'
    )
    return {
        'type': 'event', 'name': name or f'Glassfall Sliver {sliver_num}', 'at': list(at),
        'pages': [
            {'graphic': {'sprite': 'Object ball', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': sc}]},
            {'cond': {'switch': switch_id}, 'trigger': 'action', 'through': True, 'commands': [done_text]},
        ],
    }


def _static_wild_event(ev_name, at, species, level, sw_id, intro_lines, win_msg, done_msg, field_sym,
                       direction='down', ability=None, nickname=None):
    ab_line = f'    pk.ability = :{ability}\n' if ability else ''
    nk_line = f'    pk.name = "{nickname}"\n' if nickname else ''
    intro_rb = '\n'.join(f'  pbMessage(_INTL("{l}"))' for l in intro_lines)
    sc = (
        f'if $game_switches[{sw_id}]\n'
        f'  pbMessage(_INTL("{done_msg}"))\n'
        'else\n'
        f'  Pokemon.play_cry(:{species})\n'
        f'{intro_rb}\n'
        f'  if pbConfirmMessage(_INTL("Battle wild {nickname or species.title()} (Lv. {level})?"))\n'
        f'    setBattleRule("field", :{field_sym})\n'
        '    setBattleRule("canLose")\n'
        f'    pk = Pokemon.new(:{species}, {level})\n'
        f'{ab_line}{nk_line}'
        '    pk.calc_stats\n'
        '    WildBattle.start(pk)\n'
        '    if [1, 4].include?($game_variables[1])\n'
        f'      $game_switches[{sw_id}] = true\n'
        f'      pbMessage(_INTL("{win_msg}"))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    return {
        'type': 'event', 'name': ev_name, 'at': list(at),
        'pages': [
            {'graphic': {'sprite': f'Followers/{species}', 'dir': direction}, 'trigger': 'action', 'commands': [{'script': sc}]},
            {'cond': {'switch': sw_id}, 'trigger': 'action', 'through': True, 'commands': [done_msg]},
        ],
    }


# =================================================================================================
# 1. MAP 743 — ANTUMBRA THRESHOLD (76x56, TS 53 PF Rejuv Wild, Outdoor, :INVERSE)
# =================================================================================================
def build_743():
    """Antumbra Threshold (Borderland H, Elowen/Antumbra): Haunting dusk gateway where perpetual
    twilight swallows the Elowen woods!
    Features:
      - 5-row stepped dusk cliffs (`sh5_d6` & dry `rw5_d6`) + 3-4 row deep overlapping blue/violet twilight woods
      - Centered (`cx=38`) tall lantern-lined monolith arch (`pf_chalkarch` + flanking `nr_col`/`gd_spire`/`pf_lantern`)
      - Twin uphill streams (`Still water` + elevated `Waterfall`) spanned by timber bridges with `depthkit.py` shadows
      - Canon Ch13 Beat: "Don't Look Back" (`V134 == 2 -> 3`, `S134`, `GO_LOOKING_BACK` + Archseer Dask + mirror-writing
        signpost + watching six-winged shadow reflections!)
      - Canon Trial Quest Hook: `AN_UMBRELLA` ("It Keeps the Rain In") + `Followers/HATENNA` in the East Shelter Pavilion
      - All 2 Canonical PBS Trainers (`[PSYCHIC_M, Thaddeus]` & `[CHANNELER, Drusilla]`, `:INVERSE`)
      - Live East Trail -> 752 The Looking-Glass Wood (1, 28); Guarded South -> 742; Guarded North -> 755!"""
    W, H = 76, 56
    cx = 38
    rng = random.Random(74301)
    kdict = {1: 'sh5_d6', 2: 'rw5_d6', 'default': 'sh5_d6'}
    m = K.RMap(W, H, TID_WILD, seed=74301, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Gravel(G)', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'k': ('Dirt', 'rejuvenation'),
        'f': ('Waterfall', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Dusk Threshold Topography (5-row cliffs!) ---
    # ht=0: Twin Uphill Mirror Streams flanking the central Lantern Causeway (x=18..31 & x=45..58, y=22..38)
    #       plus upper northern Mirror Basin receiving the uphill waterfalls (y=12..16)!
    # ht=1: South Elowen Twilight Woods Approach, Central Lantern Threshold Causeway & Side Glades
    # ht=2: North Monolith Gateway Bluff (x=18..58, y=0..16), West Uphill-Cascade Crag (x=4..17, y=6..23),
    #       and East Inverted-Umbrella Pavilion Bluff (x=59..72, y=7..23)!
    m.ht[:] = 1
    m.ht[0:17, 17:59] = 2        # North Monolith Gateway Terrace (5-row stepped dusk stone cliff!)
    m.ht[14:17, 17:22] = 1       # Sculpted stepped SW shoulder
    m.ht[14:17, 54:59] = 1       # Sculpted stepped SE shoulder
    m.ht[6:22, 4:16] = 2         # West Uphill-Cascade Bluff (5-row mossy cliff!)
    m.ht[7:22, 60:72] = 2        # East Umbrella-Pavilion Bluff (5-row mossy cliff!)

    # Twin Uphill Mirror Streams carved into the central valley (ht=0) + waterfall plunge basins at y=21..24!
    m.ht[25:38, 17:32] = 0       # West Uphill Stream Pool
    m.ht[25:38, 44:59] = 0       # East Uphill Stream Pool
    m.ht[21:26, 30:35] = 0       # West Waterfall Plunge Basin connecting straight into West Stream!
    m.ht[21:26, 42:47] = 0       # East Waterfall Plunge Basin connecting straight into East Stream!
    # Natural organic curved pond corners
    m.ht[25:28, 17:20] = 1; m.ht[35:38, 17:20] = 1
    m.ht[25:28, 56:59] = 1; m.ht[35:38, 56:59] = 1

    # Grand 5-Row Threshold Staircases (`ylip` = last high row!)
    m.stairs(cx - 2, 16, w=5, n=5, c='d')   # Central Ceremonial Threshold Staircase (x=36..40, y=16..20!)
    m.stairs(9, 21, w=3, n=5, c='d')        # West Cascade Bluff Stair
    m.stairs(64, 21, w=3, n=5, c='d')       # East Umbrella-Pavilion Bluff Stair

    m.cls[:] = '.'
    m.cls[m.ht == 0] = 'w'
    m.cliffs()
    m.paint()

    # Paint glassy twilight streams + upper feeding water lips + dramatic Uphill Waterfalls!
    water_mask = (m.ht == 0)
    # Upper headwater mirror basins on the North Bluff feeding both waterfalls cleanly (y=14..16)!
    upper_feed = np.zeros((H, W), dtype=bool)
    upper_feed[14:17, 31:34] = True
    upper_feed[14:17, 43:46] = True
    P6A._paint_auto_mask(m, water_mask | upper_feed, 'Still water', 'rejuvenation', cls_char='w')
    # Uphill waterfall cascades along the north retaining wall flanking the central monolith stair!
    wf_base = K.V('Waterfall', 'rejuvenation')
    wf_bot = K.V('Waterfall bottom', 'rejuvenation')
    for fx0 in (31, 43):
        for dy in range(4):
            for dx in range(3):
                m.L[1, 17 + dy, fx0 + dx] = wf_base + NB2AUTO[255]
                m.L[2, 17 + dy, fx0 + dx] = 0
                m.cliff[17 + dy, fx0 + dx] = True
                m.taken[17 + dy, fx0 + dx] = True
        for dx in range(3):
            m.L[1, 21, fx0 + dx] = wf_bot + NB2AUTO[255]
            m.taken[21, fx0 + dx] = True

    # Value-separated dusk gravel pathways, darker central causeway slate & soft forest floor
    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    drt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    grass_t = int(m.L[0, 44, 15])
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or upper_feed[y, x]:
                continue
            m.L[1, y, x] = 0
            is_causeway = (
                (cx - 2 <= x <= cx + 2 and (0 <= y <= 15 or 21 <= y <= 55)) or   # Central Lantern Causeway!
                (14 <= x <= 62 and 39 <= y <= 43) or                             # Southern Lantern Cross-Walk
                (15 <= x <= 29 and 21 <= y <= 24) or                             # Upper West Approach (clear of plunge pool!)
                (48 <= x <= 61 and 21 <= y <= 24) or                             # Upper East Approach (clear of plunge pool!)
                (58 <= x <= 75 and 30 <= y <= 34) or                             # East Forest Trail -> 752!
                (8 <= x <= 17 and 26 <= y <= 41) or                              # West Glade Trail
                (59 <= x <= 67 and 26 <= y <= 41) or                             # East Glade Trail
                (cx - 8 <= x <= cx + 8 and 4 <= y <= 13)                         # North Monolith Plaza
            )
            if is_causeway:
                m.L[0, y, x] = grv_t if (cx - 2 <= x <= cx + 2 or y <= 15) else drt_t
                m.cls[y, x] = 'd'
            else:
                m.L[0, y, x] = grass_t

    # Timber Mirror-Stream Footbridges linking Central Causeway <-> West & East Glades!
    br_rects = [
        P6A._paint_bridge_h(m, 16, 33, 30, 32, style='fw'),
        P6A._paint_bridge_h(m, 43, 60, 30, 32, style='fw'),
    ]

    # --- 2. Tall Lantern-Lined Monolith Arch, Pavilion & Dusk Landmarks ---
    b_rects = []
    P6A._stamp_into(m, W, H, 'gt_tower', 31, 6, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 43, 6, solid=True, top_rows=3, record_bldg=b_rects)
    for col_x, col_y in ((34, 11), (42, 11), (34, 26), (42, 26), (34, 35), (42, 35), (34, 46), (42, 46)):
        P6A._stamp_into(m, W, H, 'nr_col', col_x, col_y, solid=True, top_rows=1)
    for sp_x, sp_y in ((29, 12), (46, 12), (25, 8), (50, 8), (11, 10), (9, 15)):
        P6A._stamp_into(m, W, H, 'gd_spire', sp_x, sp_y, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'gl_shed', 64, 9, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'pf_shrine', 8, 9, solid=True, top_rows=1)

    # Lantern-Lined Processional Avenue & Downward-Shadow Dusk Braziers!
    for lx, ly in (
        (35, 13), (41, 13), (35, 21), (41, 21), (35, 28), (41, 28),
        (35, 38), (41, 38), (35, 49), (41, 49), (22, 39), (54, 39),
        (62, 16), (69, 16), (13, 17),
    ):
        P6A._stamp_into(m, W, H, 'pf_lantern', lx, ly, solid=True, top_rows=2)
    for bx, by in ((33, 14), (43, 14), (33, 44), (43, 44)):
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)

    # Dense 3-4 Row Overlapping Blue/Violet Dusk Woods (ZERO 1-row picket fences!)
    canopy = np.zeros((H, W), dtype=bool)
    canopy[0:56, 0:6] = True
    canopy[0:29, 71:76] = True
    canopy[36:56, 71:76] = True
    canopy[0:6, 6:31] = True
    canopy[0:6, 45:71] = True
    canopy[49:56, 6:33] = True
    canopy[49:56, 43:71] = True
    canopy[43:49, 6:15] = True
    canopy[43:49, 61:71] = True
    P6C._fill_twilight_canopy(m, W, H, canopy, rng)

    # Wild Dusk Tall Grass Glades (`K.SH_TALL` tag=2 -> triggers [743] Misdreavus/Duskull/Flittle/Hattrem/Inkay/Banette!)
    grass_boxes = [
        (8, 43, 17, 48), (20, 44, 31, 48), (45, 44, 56, 48), (59, 43, 68, 48),
        (7, 25, 13, 29), (62, 24, 69, 28), (20, 8, 28, 13), (48, 8, 56, 13),
    ]
    for x0, y0, x1, y1 in grass_boxes:
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.cls[yy, xx] == '.':
                    if m.L[1, yy, xx] == 0 and m.L[2, yy, xx] == 0:
                        m.L[1, yy, xx] = K.SH_TALL

    # Subtle twilight ferns, pebbles & water glints
    flora = [P1('gr_clover0'), P1('gr_clover1'), P1('nt_fern0'), P1('nt_fern1'), P1('nt_rocks_s0')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if m.ht[y, x] == 0 and (x * 7 + y * 13) % 19 == 0:
                m.L[1, y, x] = P1('hb_glint%d' % ((x + y) % 4))
            elif m.ht[y, x] >= 1 and m.cls[y, x] == '.' and rng.random() < 0.24:
                m.L[1, y, x] = flora[(x * 5 + y * 11) % len(flora)]

    # Mirror-Writing Signpost & Crossroads Sign
    P6A._stamp_into(m, W, H, 'pf_signpost', 35, 41, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_signpost', 41, 23, solid=True, top_rows=1)

    Lr = RC.resolve(m.L, TID_WILD)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows, 5-Row Cliff-Foot AO & Bridge Under-Shadows! ---
    avoid = (
        [(x, 55) for x in range(36, 41)] + [(x, 0) for x in range(36, 41)]
        + [(x, 21) for x in range(29, 36)] + [(x, 21) for x in range(41, 48)]
        + [(x, 25) for x in range(29, 36)] + [(x, 25) for x in range(41, 48)]
        + [(75, y) for y in range(30, 35)] + [(38, y) for y in range(15, 22)]
    )
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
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
    print(f'  [743 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Canonical Ch13 Events ("Don't Look Back", AN_UMBRELLA, 2 PBS Trainers, Warps!) ---
    E = []
    # Live East Trail -> 752 The Looking-Glass Wood (1, 28, 'right')
    P6A._warp_strip(E, 'East Trail to Looking-Glass Wood', [(75, y) for y in range(30, 35)], 752, 1, 28, 'right', se='Door exit')
    # Guarded South Gate -> 742 Mirror Mere
    P6A._warp_strip(
        E, 'South Gate to Mirror Mere', [(x, 55) for x in range(36, 41)],
        742, 34, 4, 'down', se='Door enter',
        blocked='Lantern-Watch Seer: The Mirror Mere south of here is still locked in mid-summer glass. Walk the Looking-Glass Wood east if you came from Elowen!'
    )
    # Guarded North Gate -> 755 Widdershins Walk (leading to Lucent!)
    P6A._warp_strip(
        E, 'North Gate to Widdershins Walk', [(x, 0) for x in range(36, 41)],
        755, 34, 52, 'up', se='Door enter',
        blocked='Synod Gate-Scholar: Widdershins Walk ahead is still turning its left lane into its right. Wait until the Provost opens the colonnade to Lucent!'
    )

    # CANONICAL CH13 BEAT: "Don't Look Back" (`V134 == 2 -> 3`, `S134`, `GO_LOOKING_BACK`)
    dont_look_rb = (
        f'if $game_variables[{V_CH13_STEP}].to_i == 2 && !$game_switches[{S_CH13_ANTUMBRA}]\n'
        '  pbMessage(_INTL("(Behind you, very far, from the shore you left, a voice calls out.)"))\n'
        '  pbMessage(_INTL("Juno (far off): \\\\PN! \\\\PN, wait! It\'s me! I came the long way — wait for me! Please!"))\n'
        '  pbMessage(_INTL("(It is her voice exactly. The catch in it. The way she says your name like a question.)"))\n'
        '  pbMessage(_INTL("\\\\pf[DASK,neutral]Archseer Dask (ahead, not turning): Behind, welcome."))\n'
        '  ch = pbMessage(_INTL("The voice calls again from the Elowen shore."), [_INTL("Keep walking."), _INTL("Look back.")], 1)\n'
        '  if ch == 1\n'
        '    if pbConfirmMessage(_INTL("Look back?"))\n'
        '      pbMessage(_INTL("(You turn. On the far shore there is no one. In the water at your feet, there is you, already walking back toward Elowen without looking round.)"))\n'
        '      pbMessage(_INTL("(When you try to move, your feet move the wrong way.)"))\n'
        '      if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '        Prismfall.game_over(:GO_LOOKING_BACK)\n'
        '      end\n'
        '    else\n'
        '      pbMessage(_INTL("(You keep your eyes forward. The voice calls twice more, then stops in the middle of your name.)"))\n'
        f'      $game_switches[{S_CH13_ANTUMBRA}] = true\n'
        f'      $game_variables[{V_CH13_STEP}] = 3\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("(You keep walking. The voice calls twice more, then stops in the middle of your name. Ahead, the twilight monoliths open onto Antumbra.)"))\n'
        f'    $game_switches[{S_CH13_ANTUMBRA}] = true\n'
        f'    $game_variables[{V_CH13_STEP}] = 3\n'
        '  end\n'
        'end'
    )
    for tx in range(36, 41):
        E.append({
            'type': 'event', 'name': f'Dont Look Back Trigger {tx}', 'at': [tx, 22],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': dont_look_rb}]}],
        })

    # Archseer Dask standing on the North Monolith Terrace (ahead, facing north away from Elowen!)
    E.append(P6A._npc('Archseer Dask', [38, 12], 'DASK', 'up', [
        '\\pf[DASK,neutral]Archseer Dask: Once you\'re behind, you\'re behind. I said it twice. Remember that I said it twice.',
        '\\pf[DASK,neutral]Archseer Dask: Everything flips across this threshold — water climbs uphill, shadows lean toward lamps, and type matchups turn inside out on :INVERSE.',
    ]))

    # Six-Winged Shadow Reflections (Giratina foreshadowing at water reflections — `pf_reflection_shade`!)
    E.append(P6A._npc('Watching Shade Reflection W', [32, 31], 'pf_reflection_shade', 'right', [
        'In the glossy surface of the uphill stream, six black wings fold once at the edge of your reflection — and vanish the instant you look straight at the water.',
    ], opacity=130))
    E.append(P6A._npc('Watching Shade Reflection E', [44, 31], 'pf_reflection_shade', 'left', [
        'Across the brass lantern reflection, a silhouette crowned with six shadowy ribs watches from the far side of the Glass.',
    ], opacity=130))

    # CANON TRIAL QUEST HOOK: `AN_UMBRELLA` ("It Keeps the Rain In" -> `AN_HATENNA`) on East Bluff Pavilion!
    umbrella_rb = (
        'if defined?(pf_trial_talk) && (Prismfall::Trials::Talk.exists?(:AN_UMBRELLA) rescue false)\n'
        '  pf_trial_talk(:AN_UMBRELLA)\n'
        f'elsif $game_switches[{S_UMBRELLA_743}]\n'
        '  pbMessage(_INTL("Man with Umbrella: Dry as a bone now that I keep it closed in the rain and open indoors! Antumbra makes complete sense once you stop trying."))\n'
        'else\n'
        '  pbMessage(_INTL("Man with Umbrella: My umbrella keeps the rain IN. I tried holding it upside-down and that just kept the rain UP!"))\n'
        '  ch = pbMessage(_INTL("How do you fix an umbrella on the Antumbra Threshold?"), [_INTL("Open it indoors (which is outdoors here)"), _INTL("Turn it inside out")], 1)\n'
        '  if ch == 0\n'
        '    pbSEPlay("Mining ping", 75, 140) rescue nil\n'
        '    pfm_flash(210, 235, 255, 8, 120)\n'
        '    Pokemon.play_cry(:HATENNA)\n'
        '    pbMessage(_INTL("Opening it under the pavilion eaves makes the miniature raincloud blink — a shy Hatenna hops out of the umbrella spokes, happy for the quiet!"))\n'
        '    pbMessage(_INTL("Man with Umbrella: Well I\'ll be! That little Hatenna was hiding from the Threshold\'s echoes inside my ribs! Here, take this Spell Tag for your trouble."))\n'
        '    pbReceiveItem(:SPELLTAG)\n'
        f'    $game_switches[{S_UMBRELLA_743}] = true\n'
        '  else\n'
        '    pbMessage(_INTL("Man with Umbrella: Now it\'s raining sideways! Try thinking backwards — on :INVERSE, indoors is outdoors!"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Man with Inverted Umbrella', 'at': [65, 16],
        'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': umbrella_rb}]}],
    })
    E.append(P6A._follower('Umbrella Hatenna', [67, 16], 'HATENNA', 'left',
                           'Hatenna tucks its brim down to shut out the humming echoes of the Antumbra Threshold.'))

    # ALL 2 CANONICAL PBS TRAINERS FOR MAP 743 (`pbs/trainers.txt` L23833 & L23895!)
    E.append(P6B._trainer_event(
        'Psychic Thaddeus', [22, 41], 'trainer_PSYCHIC_M', 'right',
        'PSYCHIC_M', 'Thaddeus',
        'Psychic Thaddeus: Careful where you step on the Threshold — here on :INVERSE, every weakness flips on its head!',
        'Psychic Thaddeus: The roots are overhead. You get used to it. I haven\'t.',
        field='INVERSE', sight=3,
    ))
    E.append(P6B._trainer_event(
        'Channeler Drusilla', [53, 41], 'trainer_CHANNELER', 'left',
        'CHANNELER', 'Drusilla',
        'Channeler Drusilla: Shadows fall toward the lanterns here. Let us see whether your team stands steady when strengths invert!',
        'Channeler Drusilla: Behind the glass, everyone\'s expected. Even you.',
        field='INVERSE', sight=3,
    ))

    # Field Rest Medic + Mirror-Writing Signs + Collectibles
    E.append(P6A._medic_npc(
        'Threshold Lantern-Keeper', [34, 48], 'NPC 07', 'right',
        'Lantern-Keeper: The dusk at the Threshold drains teams fast, especially with :INVERSE flipping every type chart. Warm your hands by my brazier?',
        'Lantern-Keeper: All restored! Remember Dask\'s rule as you walk north: never look back across the Glass.'
    ))
    E.append(P6A._sign('Threshold Crossroads Sign', [35, 42],
                       'ANTUMBRA THRESHOLD (Borderland H, :INVERSE). ↑ Monolith Gateway & Widdershins Walk (755) · → Looking-Glass Wood (752) · ↓ Mirror Mere (742).'))
    E.append(P6A._sign('Mirror-Writing Signpost', [41, 24],
                       'MIRROR-WRITTEN SIGNPOST — Carved backwards: "KCAB KOOL TON OD." Read in the puddle at its foot: "DO NOT LOOK BACK."'))
    E.append(P6A._item_ball([10, 14], 'DUSKSTONE', 'Item 743 DuskStone'))
    E.append(P6A._item_ball([52, 11], 'TWISTEDSPOON', 'Item 743 TwistedSpoon'))
    E.append(P6A._hidden_item([24, 11], 'STARPIECE', 'Hidden 743 StarPiece'))

    P6A._seal_cells(Lr, TID_WILD, [(35, 42), (41, 24)])
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(38, 52), label='743 Antumbra Threshold',
        check_rubric=True, outdoor=True,
        must_be_clear=[(38, 55), (38, 52), (38, 22), (38, 18), (38, 14), (38, 0), (75, 32), (65, 17)],
    )

    spec = {
        'id': 743,
        'name': 'Antumbra Threshold',
        'parent': 752,
        'bgm': 'Radio - Lullaby',
        'field': 'INVERSE',
        'tone': [-18, -16, 18, 16],
        'fog': {'name': 'prismfall_seamist', 'opacity': 34, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'MapPosition': [0, 25, 16],
            'BattleBack': 'forest',
        },
        'biome': 'forest',
        'rubric': True,
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(743, Lr, spec, '743_antumbra_threshold.yaml',
                    '# GENERATED by mapgen/layouts/batch6d_antumbra_crypts.py (Batch 6D): 743 Antumbra Threshold (76x56, TS 53, :INVERSE).\n')
    return Lr


# =================================================================================================
# 2. MAP 768 — THE DREAMING QUARTER (68x52, TS 60 PF Rejuv Lumen, Outdoor Bleed Zone, :BLEED)
# =================================================================================================
def build_768():
    """The Dreaming Quarter (Antumbra/Cragholm Bleed Zone): Surreal moonlit ruined mining plaza &
    drifting lantern walkways where memory echoes gather!
    LIVE WARP SYNCED WITH BUILT 360 CRAGHOLM:
      - 360 Cragholm (0, 35..37) warps directly to 768 at EXACT `(34, 15)` facing `left`!
      - `(34, 15)` sits on the elevated East Cragholm Rim Arrival Terrace looking straight WEST
        down a 5-row grand staircase onto the moonlit ruined plaza & glowing drifting lantern walkways!
      - Immediately east at `(37, 14..16)` (and east trail `(67, 25..28)`): LIVE return to 360 Cragholm `(1, 36, 'right')`!
    Features:
      - 5-row obsidian-slate & white-marble cliffs (`cvZ5_d6` & `lmw5_d6`) + `depthkit.py` cast shadows & cliff-foot AO!
      - Drifting lantern timber walkways spanning moonlit mirror pools (`Still water` + `hb_glint`)
      - Canon Ch14 Content (`story/33_SCRIPT_CH14.md` L402): Fixed sleepers' dream mirages (Wedding, Cave-In, Old Hound),
        static `Komala` Lv 60 (`Followers/KOMALA` in hammock nook), Glassfall Sliver (Ch14 #4 in open hand mirage),
        and luminous Bleed wild grass (`K.SH_TALL` triggering [768] Musharna/Hypno/Hatterene/Grimmsnarl/Indeedee)!"""
    W, H = 68, 52
    rng = random.Random(76802)
    kdict = {1: 'cvZ5_d6', 2: 'lmw5_d6', 'default': 'cvZ5_d6'}
    m = K.RMap(W, H, TID_LUMEN, seed=76802, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Multi-Tier Moonlit Ruined Plaza & Drifting Lantern Walkways ---
    # ht=0: Moonlit Mirror-Mist Lagoon encircling the ruined plaza & drifting lantern walkways
    # ht=1: Central Moonlit Ruined Plaza (x=14..48, y=22..40), West Komala Hammock Terrace (x=3..13, y=20..36),
    #       East Old-Quarry Rim Promenade (x=50..67, y=22..38), South Ruined Mining Row (x=12..56, y=41..49)
    # ht=2: Upper North-East Cragholm Rim Arrival Terrace (x=28..58, y=8..19 -> EXACT `(34, 15)` arrival!)
    #       and Upper North-West Memory Shrine Terrace (x=6..24, y=6..18)!
    m.ht[:] = 1
    # Carve dramatic moonlit mirror pools between central ruined plaza and outer promenades
    m.ht[22:39, 13:22] = 0       # West Moonlit Mirror Channel
    m.ht[22:39, 46:55] = 0       # East Moonlit Mirror Channel
    m.ht[38:44, 21:47] = 0       # South Moonlit Reflection Basin
    m.ht[22:25, 13:16] = 1; m.ht[36:39, 13:16] = 1
    m.ht[22:25, 52:55] = 1; m.ht[36:39, 52:55] = 1

    # Upper Tier-2 Terraces (5-row marble/obsidian canyon cliffs!)
    m.ht[8:19, 28:58] = 2        # NE Cragholm Rim Arrival Terrace — houses EXACT `(34, 15)` arrival facing left!
    m.ht[6:18, 6:24] = 2         # NW Memory-Hand Shrine Terrace (Glassfall Sliver #4!)

    # Grand 5-Row Canyon Staircases (`ylip` = last high row!)
    m.stairs(31, 18, w=5, n=5, c='d')   # Hero Arrival Stair descending straight from `(34, 15)` into Moonlit Plaza!
    m.stairs(50, 18, w=4, n=5, c='d')   # East Rim Switchback Stair
    m.stairs(13, 17, w=4, n=5, c='d')   # NW Memory-Shrine Stair

    m.cls[:] = '.'
    m.cls[m.ht == 0] = 'w'
    m.cliffs()
    m.paint()

    # Paint glassy moonlit mirror pools (`Still water` + `Sea deep` serene core)
    pool_mask = (m.ht == 0)
    P6A._paint_auto_mask(m, pool_mask, 'Still water', 'rejuvenation', cls_char='w')
    deep_pool = np.zeros((H, W), dtype=bool)
    deep_pool[25:36, 15:20] = True
    deep_pool[25:36, 48:53] = True
    deep_pool[40:43, 25:43] = True
    deep_pool &= pool_mask
    P6A._paint_auto_mask(m, deep_pool, 'Sea deep', 'rejuvenation', cls_char='W')

    # Value-separated moonlit ruined stonework (Tier 2 brighter pale plaza, Tier 1 darker twilight slate/obsidian!)
    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave_t = [P1('lm_pave%d' % i) for i in range(8)]
    low_t = [P1('lm_low%d' % i) for i in range(4)]
    obs_t = [P1('Z_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            if h == 2:
                m.L[0, y, x] = plaza_t[(x + y) % 2] if 29 <= x <= 42 else pave_t[(x * 3 + y * 5) % 8]
            elif 22 <= x <= 45 and 23 <= y <= 37:
                # Central Moonlit Ruined Plaza: weathered silver-slate tiles
                m.L[0, y, x] = pave_t[(x * 5 + y * 7) % 8]
            elif 44 <= y <= 49 or x <= 12 or x >= 55:
                m.L[0, y, x] = low_t[(x * 3 + y * 7) % 4]
            else:
                m.L[0, y, x] = obs_t[(x * 5 + y * 3) % 4]

    # Golden Moonlit Plaza Inlay Ring centered on `(33, 30)`!
    for y in range(26, 35):
        for x in range(26, 41):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            on_t, on_b = (y == 26), (y == 34)
            on_l, on_r = (x == 26), (x == 40)
            if on_t or on_b or on_l or on_r:
                k = ('se' if on_t and on_l else 'sw' if on_t and on_r else
                     'ne' if on_b and on_l else 'nw' if on_b and on_r else
                     'h' if (on_t or on_b) else 'v')
                m.L[0, y, x] = P1('lm_inlay_' + k)

    # Drifting Lantern Walkways bridging the moonlit mirror channels!
    br_rects = [
        P6A._paint_bridge_h(m, 12, 23, 29, 31, style='fw'),   # West Drifting Lantern Bridge -> Komala Hammock Terrace
        P6A._paint_bridge_h(m, 45, 56, 29, 31, style='fw'),   # East Drifting Lantern Bridge -> Quarry Rim Trail
        P6A._paint_bridge_v(m, 32, 35, 37, 45, style='fw'),   # South Moonlit Reflection Pier -> Ruined Mining Row
    ]

    # --- 2. Ruined Mining-Street Architecture, Cragholm Rim Arch & Drifting Lanterns ---
    b_rects = []
    # Cragholm Rim Arrival Arch / Mine-Headframe directly east of `(34, 15)` at `(39, 10)` -> visible in arrival viewport!
    P6A._stamp_into(m, W, H, 'lb_gate', 39, 10, solid=True, top_rows=2, record_bldg=b_rects)
    # Ruined Moonlit Pavilion & Shattered Mining-Street Facades
    P6A._stamp_into(m, W, H, 'lm_sun', 31, 28, solid=False, copy_l0=True)   # Luminous central dream-plaza medallion!
    P6A._stamp_into(m, W, H, 'pf_minemouth', 13, 8, solid=True, top_rows=1) # NW Dreaming Miner Alcove!
    P6A._stamp_into(m, W, H, 'gl_shed', 57, 22, solid=True, top_rows=2, record_bldg=b_rects)
    for rx, ry in ((24, 24), (41, 24), (24, 34), (41, 34), (17, 45), (47, 45), (50, 11)):
        P6A._stamp_into(m, W, H, 'nr_ruin', rx, ry, solid=True, top_rows=1)
    for cx0, cy0 in ((28, 25), (38, 25), (28, 35), (38, 35), (30, 14), (37, 14), (8, 12), (20, 12)):
        P6A._stamp_into(m, W, H, 'nr_col', cx0, cy0, solid=True, top_rows=1)
    for cf_x, cf_y in ((6, 25), (58, 35), (27, 46), (40, 46)):
        P6A._stamp_into(m, W, H, 'nr_colfall', cf_x, cf_y, solid=True, top_rows=1)

    # Drifting Lanterns & Surreal Twilight Braziers framing every walkway and arrival sightline!
    for lx, ly in (
        (30, 16), (36, 16), (29, 22), (37, 22), (22, 27), (22, 32),
        (45, 27), (45, 32), (31, 36), (36, 36), (31, 44), (36, 44),
        (10, 28), (57, 28), (11, 14), (18, 14), (26, 16),
    ):
        P6A._stamp_into(m, W, H, 'pf_lantern', lx, ly, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'nt_tree_purp', 24, 11, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'nr_col', 26, 12, solid=True, top_rows=1)
    for bx, by in ((31, 12), (37, 12), (26, 29), (40, 29)):
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    # Hammock pit-props on West Terrace (`(7, 30)` & `(10, 30)`) framing static Komala!
    P6A._stamp_into(m, W, H, 'pf_bellpost', 6, 29, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'pf_bellpost', 10, 29, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'pf_signpost', 30, 23, solid=True, top_rows=1)

    # Dense Dark Twilight Pines framing the outer canyon rim!
    canopy = np.zeros((H, W), dtype=bool)
    canopy[0:7, 0:68] = True
    canopy[7:52, 0:5] = True
    canopy[7:24, 62:68] = True
    canopy[32:52, 62:68] = True
    canopy[49:52, 5:62] = True
    P6C._fill_twilight_canopy(m, W, H, canopy, rng)

    # Wild Bleed Tall Grass Glades (`K.SH_TALL` tag=2 -> triggers [768] Musharna/Hypno/Hatterene/Grimmsnarl/Indeedee!)
    for x0, y0, x1, y1 in ((6, 34, 11, 42), (56, 38, 61, 46), (16, 45, 25, 48), (42, 45, 52, 48), (8, 14, 11, 16)):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Subtle Bleed fissures, shards & moonlit water glints
    bleed_t = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if m.ht[y, x] == 0 and (x * 11 + y * 7) % 17 == 0:
                m.L[1, y, x] = P1('hb_glint%d' % ((x + y) % 4))
            elif m.ht[y, x] >= 1 and not (31 <= x <= 37 and 13 <= y <= 17) and (x * 13 + y * 17) % 23 == 0:
                m.L[1, y, x] = bleed_t[(x + y) % 3]

    Lr = RC.resolve(m.L, TID_LUMEN)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows, 5-Row Cliff-Foot AO & Walkway Under-Shadows! ---
    avoid = [(34, 15), (33, 15), (35, 15), (43, 15)] + [(67, y) for y in range(25, 30)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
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
    print(f'  [768 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Canonical Ch14 Events (Live Return -> 360 Cragholm, Dream Mirages, Komala, Sliver #4!) ---
    E = []
    # Live Return Gate right beside `(34, 15)` arrival terrace -> 360 Cragholm `(1, 36, 'right')`!
    P6A._warp_strip(E, 'Cragholm Rim Lift Return', [(43, 15)], 360, 1, 36, 'right', se='Door exit')
    P6A._warp_strip(E, 'East Rim Trail to Cragholm', [(67, y) for y in range(25, 30)], 360, 1, 36, 'right', se='Door exit')

    # Canon Dream Mirages of the Fixed Sleepers (`story/33_SCRIPT_CH14.md` L402 — translucent opacity=145!)
    E.append(P6A._npc('Wedding Mirage Bride', [32, 30], 'NPC 08', 'right', [
        'A translucent mirage floats silently in the moonlit plaza: a miner\'s wedding from ten summers ago, ribbons drifting without wind.',
        'Nobody in the Dreaming Quarter knows how to wake the Fixed sleepers yet — their dreams simply play on in the Bleed.',
    ], opacity=145))
    E.append(P6A._npc('Wedding Mirage Groom', [34, 30], 'NPC 14', 'left', [
        'The translucent groom raises a paper lantern that casts no light, bowing silently toward a bride made of silver mist.',
    ], opacity=145))
    E.append(P6A._npc('Cave-In Memory Echo', [42, 32], 'NPC 20', 'up', [
        'A pale mirage of a foreman braces a fallen timber that isn\'t there, mouthing a warning with no sound.',
    ], opacity=145))
    E.append(P6A._npc('Old Hound Mirage', [24, 30], 'Followers/HOUNDSTONE', 'right', [
        'A faint spectral hound sits faithfully on a ruined doorstep, tail wagging slowly for a master who slept through the Glassfall.',
    ], opacity=150))

    # CANON EVENTMON: Static `Komala` (Lv 60, Comatose) in Hammock Nook on West Terrace (`story/33_SCRIPT_CH14.md` L402!)
    E.append(_static_wild_event(
        'Dreaming Komala', [8, 31], 'KOMALA', 60, S_KOMALA_768,
        [
            'Swinging lazily in a woven hammock strung between two pit-props: a peacefully snoring Komala.',
            'It is the only thing on the entire Dreaming Quarter that is asleep on purpose!',
        ],
        'Komala hugs its log tightly and drifts off into a contented nap.',
        'The empty rope hammock sways gently in the quiet canyon mist.',
        'BLEED', direction='down', ability='COMATOSE', nickname='Komala',
    ))

    # CANON COLLECTIBLE: Glassfall Sliver (Ch14 #4) in a Sleeping Miner's Open Hand Mirage on NW Terrace!
    E.append(_sliver_event(
        S_SLIVER_768, 4, [14, 13],
        'Before the old mine mouth, a translucent mirage of a sleeping miner holds out an open palm — and the Glassfall Sliver resting in it is warm and solid!',
        'You gently lift the Glassfall Sliver from the dreaming miner\'s hand; the mirage closes its fingers and smiles.',
        'The faint outline of the sleeping miner rests peacefully beside the quiet mine mouth.',
        name='Dreaming Miner Hand Sliver',
    ))

    # Field Rest Medic + Signage + Collectibles
    E.append(P6A._medic_npc(
        'Lantern-Watcher Sister', [36, 16], 'NPC 07', 'left',
        'Lantern-Watcher: Welcome down from Cragholm. The Bleed dreams down in the Quarter can unsettle any team. Let me tend your Pokémon by this rim lantern?',
        'Lantern-Watcher: All steadied! Step west down the grand stair to walk the Dreaming Quarter.'
    ))
    E.append(P6A._sign('Dreaming Quarter Plaque', [30, 24],
                       'THE DREAMING QUARTER (:BLEED) — Former lower canyon street of Cragholm. Walk gently among the sleepers\' mirages. ↑ Cragholm Rim Return (360).'))
    E.append(P6A._item_ball([58, 30], 'SPELLTAG', 'Item 768 SpellTag'))
    E.append(P6A._item_ball([33, 47], 'MOONSTONE', 'Item 768 MoonStone'))
    E.append(P6A._hidden_item([19, 13], 'MAXELIXIR', 'Hidden 768 MaxElixir'))

    P6A._seal_cells(Lr, TID_LUMEN, [(30, 24)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(34, 15), label='768 The Dreaming Quarter',
        check_rubric=True, outdoor=True,
        must_be_clear=[(34, 15), (33, 15), (43, 15), (33, 24), (33, 29), (8, 32), (14, 14), (67, 27)],
    )

    spec = {
        'id': 768,
        'name': 'The Dreaming Quarter',
        'parent': 360,
        'bgm': 'Radio - Lullaby',
        'field': 'BLEED',
        'tone': [-14, -12, 20, 14],
        'fog': {'name': 'prismfall_glass', 'opacity': 38, 'blend': 1, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'MapPosition': [0, 29, 16],
            'BattleBack': 'city',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(768, Lr, spec, '768_the_dreaming_quarter.yaml',
                    '# GENERATED by mapgen/layouts/batch6d_antumbra_crypts.py (Batch 6D): 768 The Dreaming Quarter (68x52, TS 60, :BLEED, live from 360 at 34,15).\n')
    return Lr


# =================================================================================================
# 3. MAP 804 — BARROW OF THE WARDENS (49x45, TS 59 PF Rejuv Manor, Interior Necropolis, :CAVE)
# =================================================================================================
def build_804():
    """Barrow of the Wardens (Antumbra): Monumental ancient sunken stone necropolis & symmetrical
    tomb corridors (`cx=24`) honoring 18 generations of past Wardens!
    Features:
      - Exact mathematical symmetry on `cx = 24` (W=49, H=45)!
      - Central Sunken Processional Nave + Twin West & East Tomb Galleries housing all **18 Replica-Plate
        Memorial Alcoves** with canon inscriptions (including Ebbmouth's posthumous recount Warden!)
      - Exhaustively BFS-proven Twin Vigil Brazier exploration loop (`S762` West + `S763` East -> opens
        the North Sanctum Seal at `(24, 11)` ascending directly into live **805 Barrow Sanctum** `(19, 29, 'up')`!)
      - NW Looted Gem-Niche: `Followers/SABLEYE` + exact canon hidden Mega Stone **`SABLENITE`** (`badges >= 14`)!
      - Verified PBS Trainer `[CHANNELER, Umbra]` (`:CAVE`), translucent Revenant Lord Faraday, Aldous's
        gravestone (`"ALDOUS — who said hello."`), and Vigil Lantern Medic!"""
    verify_barrow_loop_bfs()

    W, H = 49, 45
    cx = 24
    m = GothicManor(W, H, seed=80401, tid=TID_MANOR)
    R_ = m.room_box

    # --- 1. Monumental Cruciform Sunken Necropolis & Twin Warden Tomb Galleries ---
    # North Elevated Sanctum Antechamber Dais (TER): x=17..31, y=4..12 -> exact cx=24!
    R_(17, 4, 31, 12, TER, 'T', 'F')
    # Central Sunken Processional Nave (FLOOR): x=18..30, y=13..37
    R_(18, 13, 30, 37, FLOOR, 'F', 'F')
    # West Warden Tomb Gallery (9 Plate Alcoves + NW Looted Sableye Gem-Niche + SW Vigil Brazier Alcove): x=4..17, y=10..36
    R_(4, 10, 17, 36, FLOOR, 'F', 'F')
    # East Warden Tomb Gallery (9 Plate Alcoves + NE Noble Sarcophagi + SE Vigil Brazier Alcove): x=31..44, y=10..36
    R_(31, 10, 44, 36, FLOOR, 'F', 'F')
    # South Barrow Entrance Vestibule (FLOOR): x=19..29, y=37..42 -> exit stairs (23..25, 42)
    R_(19, 37, 29, 42, FLOOR, 'F', 'F')

    # Architectural crypt pier dividers separating Nave <-> Side Galleries with wide arched N/S passages!
    # Leaves generous 4-row arched passages at y=16..19 (North) and y=31..34 (South) forming a true exploration loop!
    pier_cells = []
    for y in range(20, 31):
        pier_cells.append((17, y))
        pier_cells.append((31, y))
    # Outer buttress chamfers for gothic silhouette
    pier_cells.extend([
        (17, 4), (31, 4), (4, 10), (44, 10),
        (4, 35), (4, 36), (5, 36), (43, 36), (44, 36), (44, 35),
        (19, 42), (20, 42), (21, 42), (27, 42), (28, 42), (29, 42),
    ])
    m.mass_at(pier_cells)

    # Grand 5-Wide Ascending Sanctum Crypt Staircase (x=22..26, y=12..14, exact center 24!)
    m.stairs(22, 12, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    # --- 2. Value-Separated Ancient Crypt Stonework & Crimson-Gold Warden Runners ---
    m.floor_zone(17, 6, 31, 11, 'pave')      # Elevated Sanctum Antechamber (pale stone)
    m.marble_inlay(19, 6, 29, 10)
    m.floor_zone(18, 15, 30, 37, 'slate')    # Central Sunken Nave (cooler slate)
    m.floor_zone(4, 12, 16, 35, 'low')       # West Tomb Gallery (deep shadowed crypt stone)
    m.floor_zone(32, 12, 44, 35, 'low')      # East Tomb Gallery (deep shadowed crypt stone)
    m.floor_zone(21, 37, 27, 42, 'slate')    # Entrance Vestibule

    # Royal Crimson Crypt Runners along exact cx=24!
    m.rug('R', 23, 15, 25, 41, medallion=True)
    m.rug('R', 21, 6, 27, 10, medallion=True)
    # Gallery Loop Runners
    m.rug('B', 9, 16, 11, 33, medallion=False)
    m.rug('B', 37, 16, 39, 33, medallion=False)

    # North Ascending Stairs into 805 Barrow Sanctum (23..25, 6) + South Exit Stairs (23..25, 42)
    for sx, part in ((23, 'l'), (24, 'm'), (25, 'r')):
        m.late.append((1, sx, 6, P1('mn_stair_' + part)))
        m.late.append((1, sx, 42, P1('mn_stair_' + part)))

    # --- 3. 18 Warden Plate Memorial Alcoves, Sableye Gem-Niche, Columns, Braziers & Chandeliers ---
    # North Sanctum Portal Frame
    m.on('mn_oculus', 23, 4)
    for bx, by in ((20, 4), (28, 4), (19, 7), (29, 7)):
        m.on('fw_ban_i' if by == 4 else 'fw_brazier', bx, by)
    m.on('mn_candelabra', 21, 7)
    m.on('mn_candelabra', 27, 7)

    # Central Nave Colonnade & Candlelight
    for x in (19, 29):
        for y in (16, 21, 26, 31, 36):
            m.on('nr_col', x, y)
    for bx, by in ((21, 15), (27, 15), (21, 36), (27, 36)):
        m.on('mn_candelabra', bx, by)
    for bx, by in ((21, 40), (27, 40)):
        m.on('fw_brazier', bx, by)

    # 18 Warden Plate Memorial Alcoves (9 along West Wall x=5, 9 along East Wall x=43; alternating stone shrines/cases!)
    west_alcoves_y = [15, 17, 19, 21, 23, 25, 27, 29, 31]
    east_alcoves_y = [15, 17, 19, 21, 23, 25, 27, 29, 31]
    for wy in west_alcoves_y:
        m.late.append((1, 5, wy, P1('mn_case_m')))
    for ey in east_alcoves_y:
        m.late.append((1, 43, ey, P1('mn_case_m')))

    # NW Looted Sableye Gem-Niche (x=6..10, y=12..13): sparkling crystal cluster where Sableye mine!
    m.on('cv_xrose2', 6, 12)
    m.on('cv_xblue2', 9, 12)
    m.late.append((1, 8, 12, P1('mn_shards')))
    # NE Noble Sarcophagus & Aldous's Gravestone!
    m.on('pf_shrine', 40, 11)   # Aldous's Gravestone stele (base at (40..41, 13))
    m.on('nr_ruin', 35, 12)

    # Twin Vigil Braziers in SW & SE Alcoves (exact targets of our BFS-proven exploration loop!)
    m.on('fw_brazier', 10, 34)  # West Vigil Brazier (`S_VIGIL_BRAZIER_W`)
    m.on('fw_brazier', 38, 34)  # East Vigil Brazier (`S_VIGIL_BRAZIER_E`)
    for cx0, cy0 in ((13, 22), (13, 28), (35, 22), (35, 28)):
        m.on('nr_col', cx0, cy0)
    m.on('mn_candelabra', 7, 34)
    m.on('mn_candelabra', 41, 34)
    # Suspended Chandeliers along exact cx=24!
    for cy0 in (18, 26, 34):
        m.stamps.append(('mn_chandelier', 23, cy0))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 4. Events (Live -> 805, 18 Warden Inscriptions, Hidden SABLENITE, Twin Vigil Braziers, Umbra!) ---
    E = []
    # Guarded South Exit -> 800 The Noonless Road
    P6A._warp_strip(
        E, 'South Exit to Noonless Road', [(x, 42) for x in (23, 24, 25)],
        800, 36, 4, 'down', se='Door exit',
        blocked='Barrow Watch-Stone: The Noonless Road outside stands forever at a quarter to noon. Continue deep into the Barrow Sanctum north!'
    )

    # LIVE NORTH SANCTUM STAIR -> 805 BARROW SANCTUM `(19, 29, 'up')` (gated by Twin Vigil Braziers!)
    sanctum_stair_rb = (
        f'if $game_switches[{S_VIGIL_BRAZIER_W}] && $game_switches[{S_VIGIL_BRAZIER_E}]\n'
        f'  if !$game_switches[{S_BARROW_SEAL_OPEN}]\n'
        f'    $game_switches[{S_BARROW_SEAL_OPEN}] = true\n'
        '    pbSEPlay("Mining reveal", 85, 100) rescue nil\n'
        '    pfm_shake(3, 8, 12)\n'
        '    pfm_flash(190, 220, 255, 12, 160)\n'
        '    pbMessage(_INTL("Both Vigil Braziers resonate across the nave! The ancient Warden seal yields, opening the descent into the Barrow Sanctum!"))\n'
        '  end\n'
        + '  ' + P6A._transfer_rb(805, 19, 29, 'up', se='Door enter').replace('\n', '\n  ') + '\n'
        'else\n'
        '  pbMessage(_INTL("An ancient Warden seal bars the Sanctum stairs. Two unlit Vigil Braziers wait at the southern ends of the West and East Tomb Galleries."))\n'
        '  pbMoveRoute($game_player, [PBMoveRoute::DOWN], true)\n'
        'end'
    )
    for sx in (23, 24, 25):
        E.append({
            'type': 'event', 'name': f'North Stair to Barrow Sanctum {sx}', 'at': [sx, 6],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': sanctum_stair_rb}]}],
        })

    # Twin Vigil Brazier Puzzle Switches (SW (10, 35) & SE (38, 35) — base of fw_brazier!)
    def _brazier_ev(ev_name, at, sw_self, sw_other, side_lbl):
        rb = (
            f'if $game_switches[{sw_self}]\n'
            f'  pbMessage(_INTL("The {side_lbl} Vigil Brazier burns with pale indigo flame in honor of the buried Wardens."))\n'
            'else\n'
            f'  $game_switches[{sw_self}] = true\n'
            '  pbSEPlay("Anim/Fire2", 80, 110) rescue nil\n'
            '  pfm_flash(160, 200, 255, 10, 130)\n'
            f'  pbMessage(_INTL("You kindle the {side_lbl} Vigil Brazier! Cold blue fire leaps up and echoes through the stone vaults."))\n'
            f'  if $game_switches[{sw_other}]\n'
            '    pbSEPlay("Door slide", 85, 65) rescue nil\n'
            '    pfm_shake(3, 8, 14)\n'
            '    pfm_flash(190, 225, 255, 12, 160)\n'
            '    pbMessage(_INTL("Far to the north, a heavy stone latch slides open — the Barrow Sanctum stairs are now unsealed!"))\n'
            '  else\n'
            '    pbSEPlay("Mining ping", 70, 95) rescue nil\n'
            '    pbMessage(_INTL("One half of the northern Sanctum seal softens; the opposite gallery\'s Vigil Brazier still waits dark."))\n'
            '  end\n'
            'end'
        )
        return {'type': 'event', 'name': ev_name, 'at': list(at), 'pages': [{'trigger': 'action', 'commands': [{'script': rb}]}]}

    E.append(_brazier_ev('West Vigil Brazier', [10, 35], S_VIGIL_BRAZIER_W, S_VIGIL_BRAZIER_E, 'West'))
    E.append(_brazier_ev('East Vigil Brazier', [38, 35], S_VIGIL_BRAZIER_E, S_VIGIL_BRAZIER_W, 'East'))

    # ALL 18 REPLICA-PLATE WARDEN MEMORIAL ALCOVES (`story/34_SCRIPT_CH15.md` L410-411!)
    west_inscriptions = [
        'MEADOW PLATE REPLICA (AF 48) — "Warden Elspeth of Verdance. She planted twelve orchards and refused to sign a single tax roll."',
        'SPLASH PLATE REPLICA (AF 112) — "Warden of Ebbmouth, elected. She was voted out the year she died, and won the recount posthumously."',
        'ZAP PLATE REPLICA (AF 134) — "Warden Calloway of Lumen. First to hang copper wire across the gorge; died with his boots still sparking."',
        'FLAME PLATE REPLICA (AF 159) — "Warden Torsten of Cindervault. Forged three bell-clappers before breakfast and never raised his voice."',
        'ICICLE PLATE REPLICA (AF 176) — "Warden Signe of Rimeholt. Kept the sea-ice lantern lit through forty-seven unbroken winters."',
        'STONE PLATE REPLICA (AF 194) — "Warden Maren Ore of Cragholm. Taught her grandson Bastian that rock remembers longer than kings."',
        'EARTH PLATE REPLICA (AF 208) — "Warden Tariq of Duneholt. Found seven sweet wells in dry sand and left the eighth unmarked for travellers."',
        'TOXIC PLATE REPLICA (AF 221) — "Warden Corva of Mirefen. Distilled fen-moss into tonic so the sump-cutters could sleep through fever."',
        'INSECT PLATE REPLICA (AF 239) — "Warden Hett of Briarwick. Wove a shroud of gossamer silk light enough to drift up into the rafters."',
    ]
    east_inscriptions = [
        'SKY PLATE REPLICA (AF 64) — "Warden Gavain of Skyreach. Carried Gale Post letters through a hurricane with two broken ribs."',
        'MIND PLATE REPLICA (AF 103) — "Provost Soren of Lucent. Built the Sealed Stacks so no student could finish the last chapter by accident."',
        'FIST PLATE REPLICA (AF 145) — "Warden Brogan of Ironreach. Held the lower pit gate alone with a bent crowbar until the miners cleared."',
        'IRON PLATE REPLICA (AF 168) — "Warden Greta of Cogsworth. Refused to stamp Meridian brass on an Accord boiler; buried with her hammer."',
        'DREAD PLATE REPLICA (AF 199) — "Warden Vespera of Underveil. Kept a candle in the Sump Docks window for every smuggler who never docked."',
        'PIXIE PLATE REPLICA (AF 218) — "Warden Aurelie of Gloaming. Sang the complete Hymn of Return without missing a dusk-note."',
        'DRACO PLATE REPLICA (AF 244) — "Warden Halvar of Wyrmrest. Swore his oath over white fire and kept it even when the Dominar wept."',
        'BLANK PLATE REPLICA (AF 261) — "Warden Pell of Saltmere. Played his own funeral march on a salt-warped fiddle in three-quarter time."',
        'SPOOKY PLATE REPLICA (AF 289) — "Beside the empty eighteenth niche, fresh wax drips: Warden Althea Greaves\'s stone lies under the Hospice instead."',
    ]
    for wy, txt in zip(west_alcoves_y, west_inscriptions):
        E.append(P6A._sign(f'Warden Alcove W{wy}', [5, wy], txt))
    for ey, txt in zip(east_alcoves_y, east_inscriptions):
        E.append(P6A._sign(f'Warden Alcove E{ey}', [43, ey], txt))

    # NW LOOTED GEM-NICHE: Curious Sableye + EXACT CANON HIDDEN MEGA STONE `SABLENITE` (`TRIAL_EVENTS.yaml` L569!)
    E.append(P6A._follower('Gem-Mining Sableye', [7, 14], 'SABLEYE', 'up',
                           'Sableye twitches its jewel-bright eyes toward the looted grave-niche just above — it refuses to bite one glittering stone tucked among the shards!'))
    E.append(_hidden_mega_stone_event(
        804, [8, 12], 'SABLENITE',
        'Among the gnawed gems in the looted grave-niche, a dark crystalline Mega Stone hums softly — requires 14 Warden Badges to claim.',
        'Among the gnawed gems, one stone nobody has dared to bite.',
        'Only gnawed quartz splinters remain in the Sableye\'s grave-niche.',
        req_badges=14, name='Mega Stone: SABLENITE',
    ))

    # CANON ALDOUS GRAVESTONE (`story/34_SCRIPT_CH15.md` L412!) + Revenant Lord Faraday + Verified PBS Trainer Umbra!
    E.append(P6A._sign('Aldous Gravestone', [40, 13],
                       'WEATHERED BARROW STONE — "ALDOUS (AF 211) — who said hello. Every evening at six."'))
    E.append(P6A._npc('Revenant Lord Faraday', [37, 18], 'NPC 14', 'left', [
        'A translucent nobleman in a frost-dusted coat bows deeply beside the eastern Warden alcoves.',
        'Revenant Lord Faraday: Three centuries of Wardens rest beneath these grey-glass Plate replicas. Kindle both southern Vigil Braziers, living traveller, and the Sanctum north will receive you.',
    ], opacity=150))
    E.append(P6B._trainer_event(
        'Channeler Umbra', [24, 24], 'trainer_CHANNELER', 'down',
        'CHANNELER', 'Umbra',
        'Channeler Umbra: None walk the Barrow of the Wardens unweighed! Show the sleeping eighteen how you fight on :CAVE!',
        'Channeler Umbra: Steady footsteps. Even the ancient lamps lean toward you — pass on to the Vigil Braziers and the Sanctum above.',
        field='CAVE', sight=3,
    ))

    # South Entrance Vigil Lantern Medic & Epitaph Tablet + Collectibles
    E.append(P6A._medic_npc(
        'Barrow Lantern-Priest', [21, 38], 'NPC 07', 'right',
        'Lantern-Priest: The Barrow air chills the living quickly. Rest beside the entrance braziers before walking the eighteen alcoves?',
        'Lantern-Priest: May the Wardens\' replicas light your way north into the Sanctum.'
    ))
    E.append(P6A._item_ball([12, 13], 'DUSKSTONE', 'Item 804 DuskStone'))
    E.append(P6A._item_ball([36, 26], 'REAPERCLOTH', 'Item 804 ReaperCloth'))
    E.append(P6A._hidden_item([14, 26], 'CLEANSETAG', 'Hidden 804 CleanseTag'))

    seal_pts = (
        [(5, wy) for wy in west_alcoves_y] + [(43, ey) for ey in east_alcoves_y]
        + [(8, 12), (40, 13), (10, 35), (38, 35)]
    )
    P6A._seal_cells(Lr, TID_MANOR, seal_pts)
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_MANOR, E, start=(24, 41), label='804 Barrow of the Wardens',
        check_rubric=False, outdoor=False,
        must_be_clear=[(24, 41), (24, 42), (24, 28), (24, 15), (24, 13), (24, 8), (24, 6), (8, 13), (10, 34), (38, 34)],
    )

    spec = {
        'id': 804,
        'name': 'Barrow of the Wardens',
        'parent': 380,
        'bgm': 'Cave',
        'field': 'CAVE',
        'tone': [-18, -16, 12, 16],
        'fog': {'name': 'prismfall_cave', 'opacity': 30, 'blend': 0, 'zoom': 200, 'sx': 0, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'SnapEdges': True,
            'MapPosition': [0, 29, 17],
            'BattleBack': 'cave1',
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    P6A._write_spec(804, Lr, spec, '804_barrow_of_the_wardens.yaml',
                    '# GENERATED by mapgen/layouts/batch6d_antumbra_crypts.py (Batch 6D): 804 Barrow of the Wardens (49x45, TS 59, :CAVE, 18 alcoves + SABLENITE).\n')
    return Lr


# =================================================================================================
# 4. MAP 805 — BARROW SANCTUM (39x33, TS 59 PF Rejuv Manor, Royal Crypt Sanctum, :HOLLOW_CATHEDRAL)
# =================================================================================================
def build_805():
    """Barrow Sanctum (Antumbra): Mathematically symmetric (`cx=19`) candlelit royal crypt sanctum
    housing the Altar of the Nameless Warden (`GENGARITE`), the Bell of AF 211 (static `Bronzong`),
    and the centered Barrow-Door Into the Sky descending into live **806 Giratina's Reverse Depths**!"""
    W, H = 39, 33
    cx = 19
    m = GothicManor(W, H, seed=80501, tid=TID_MANOR)
    R_ = m.room_box

    # --- 1. Mathematically Symmetric Royal Crypt Sanctum (`cx = 19`!) ---
    # North Elevated Altar Dais (TER): x=11..27, y=4..12
    R_(11, 4, 27, 12, TER, 'Y', 'F')
    # Central Candlelit Sanctum Nave (FLOOR): x=11..27, y=13..26
    R_(11, 13, 27, 26, FLOOR, 'F', 'F')
    # West Bell of AF 211 Chime Alcove (FLOOR): x=4..10, y=15..23
    R_(4, 15, 10, 23, FLOOR, 'F', 'F')
    # East Nameless Warden Memorial Chapel (FLOOR): x=28..34, y=15..23
    R_(28, 15, 34, 23, FLOOR, 'F', 'F')
    # South Processional Entry Stair Vestibule (FLOOR): x=15..23, y=26..30 -> exit stairs (18..20, 30)
    R_(15, 26, 23, 30, FLOOR, 'F', 'F')

    m.mass_at([
        (11, 4), (27, 4), (4, 15), (34, 15),
        (4, 23), (34, 23),
        (15, 30), (16, 30), (17, 30), (21, 30), (22, 30), (23, 30),
    ])

    # Grand 5-Wide Sanctum Altar Staircase (x=17..21, y=12..14, exact center cx=19!)
    m.stairs(17, 12, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    # --- 2. Royal Crypt Marble, Deep Slate, Crimson-Gold Runners & Sunken Sky-Door Pit ---
    m.floor_zone(11, 6, 27, 11, 'plaza')     # Luminous Ivory Altar Dais
    m.marble_inlay(13, 6, 25, 10)
    m.floor_zone(11, 15, 27, 26, 'slate')    # Central Sanctum Nave
    m.floor_zone(4, 17, 10, 23, 'low')       # West Bell Alcove
    m.floor_zone(28, 17, 34, 23, 'low')      # East Memorial Chapel
    m.floor_zone(17, 26, 21, 30, 'pave')     # South Vestibule

    # Symmetrical Crimson Sanctum Carpet (`cx = 19`!)
    m.rug('R', 18, 22, 20, 29, medallion=True)
    m.rug('R', 16, 6, 22, 10, medallion=True)

    # South Return Stairs (18..20, 30)
    for sx, part in ((18, 'l'), (19, 'm'), (20, 'r')):
        m.late.append((1, sx, 30, P1('mn_stair_' + part)))

    # --- 3. Centered Altar of the Nameless Warden, Bell of AF 211, Candelabras & Braziers ---
    # North Altar Dais: Oculus at x=18 (spans 18..20 -> exact center 19!), banners, altar table (18..20, 8)!
    m.on('mn_oculus', 18, 4)
    for bx in (14, 16, 22, 24):
        m.on('fw_ban_i', bx, 4)
    # Centered Altar of the Nameless Warden (3-wide glass/stone dais at 18..20, 8 -> GENGARITE right on (19, 8)!)
    m.late.append((1, 18, 8, P1('mn_case_l')))
    m.late.append((1, 19, 8, P1('mn_case_m')))
    m.late.append((1, 20, 8, P1('mn_case_r')))
    m.on('fw_brazier', 14, 7)
    m.on('fw_brazier', 24, 7)
    m.on('mn_candelabra', 12, 9)
    m.on('mn_candelabra', 26, 9)

    # Central Nave Symmetry: 8 Marble Pillars + Candlelight Framing the Barrow-Door Into the Sky!
    for x in (13, 25):
        for y in (16, 19, 22, 25):
            m.on('nr_col', x, y)
    for bx, by in ((15, 16), (23, 16), (15, 22), (23, 22)):
        m.on('fw_brazier', bx, by)
    for cx0, cy0 in ((16, 27), (22, 27), (12, 16), (26, 16)):
        m.on('mn_candelabra', cx0, cy0)

    # West Alcove: The Bell of AF 211 (`pf_bellpost` at (7, 17) -> base (7, 19) + flanking candles!)
    m.on('pf_bellpost', 7, 17)
    m.on('mn_candelabra', 5, 18)
    m.on('mn_candelabra', 9, 18)
    m.on('mn_clock', 5, 17)

    # East Memorial Chapel: Nameless Warden Chronicle Stele + Ysolde's Vigil Lantern!
    m.on('pf_shrine', 30, 17)
    m.on('mn_candelabra', 29, 20)
    m.on('mn_candelabra', 33, 20)
    m.on('fw_brazier', 32, 18)

    m.stamps.append(('mn_chandelier', 18, 7))
    m.stamps.append(('mn_chandelier', 18, 24))

    m.paint()
    # Stamp centered radiant `lm_sun` medallion directly onto L0 surrounding the Barrow-Door Into the Sky `(19, 19)`!
    P6A._stamp_into(m, W, H, 'lm_sun', 17, 17, solid=False, copy_l0=True)
    Lr = RC.resolve(m.L, TID_MANOR)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 4. Canonical Ch15 Events (GENGARITE, Bronzong "Six O'Clock", Barrow-Door -> 806, Return -> 804!) ---
    E = []
    # Live South Return Stair -> 804 Barrow of the Wardens `(24, 8, 'down')`
    P6A._warp_strip(E, 'Return to Barrow of the Wardens', [(x, 30) for x in (18, 19, 20)], 804, 24, 8, 'down', se='Door exit')

    # CENTERED VISIBLE MEGA STONE: `GENGARITE` on the Altar of the Nameless Warden `(19, 8)` (`TRIAL_EVENTS.yaml` L574!)
    E.append(_mega_stone_event(
        805, [19, 8], 'GENGARITE',
        'On the Altar of the Nameless Warden, a violet-black Mega Stone gleams behind a quiet seal — requires 14 Warden Badges.',
        'On the altar, a stone with a grin in it.',
        'Only pale candle-wax rests upon the Altar of the Nameless Warden.',
        req_badges=14, name='Mega Stone: GENGARITE',
    ))

    # WEST ALCOVE: THE BELL OF AF 211 — Static `Bronzong "Six O'Clock"` (Lv 66, Heavy Metal, `story/34_SCRIPT_CH15.md` L412!)
    bronzong_rb = (
        f'if $game_switches[{S_BRONZONG_805}]\n'
        '  pbMessage(_INTL("The bronze Bell of AF 211 hangs still in the west alcove, etched with the hour six."))\n'
        'else\n'
        '  pbMessage(_INTL("THE BELL OF AF 211 — Every evening at six o\'clock, it rings itself once without a hand on the rope."))\n'
        '  if pbConfirmMessage(_INTL("Wait for the six-o\'clock chime and strike the ancient bronze bell?"))\n'
        '    pbSEPlay("Bell", 85, 90) rescue pbSEPlay("Switch", 85, 100)\n'
        '    Pokemon.play_cry(:BRONZONG)\n'
        '    pbMessage(_INTL("(BONG... Two crimson eyes snap open inside the bronze casting! Bronzong \\"Six O\'Clock\\" descends from the belfry!)"))\n'
        '    setBattleRule("field", :HOLLOW_CATHEDRAL)\n'
        '    setBattleRule("canLose")\n'
        '    pk = Pokemon.new(:BRONZONG, 66)\n'
        '    pk.ability = :HEAVYMETAL\n'
        '    pk.name = "Six O\'Clock"\n'
        '    pk.calc_stats\n'
        '    WildBattle.start(pk)\n'
        '    if [1, 4].include?($game_variables[1])\n'
        f'      $game_switches[{S_BRONZONG_805}] = true\n'
        '      pbMessage(_INTL("The sixth chime fades softly into the stone vaults — Aldous\'s evening hour rests at last."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Bell of AF 211 (Bronzong)', 'at': [7, 20],
        'pages': [
            {'graphic': {'sprite': 'Followers/BRONZONG', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': bronzong_rb}]},
            {'cond': {'switch': S_BRONZONG_805}, 'trigger': 'action', 'through': True,
             'commands': ['The bronze Bell of AF 211 hangs still and quiet in the west alcove.']},
        ],
    })

    # CENTERED BARROW-DOOR INTO THE SKY `(18..20, 19)` -> LIVE WARP INTO **806 GIRATINA'S REVERSE DEPTHS** `(27, 46, 'up')`!
    barrow_door_rb = (
        'pbMessage(_INTL("(In the center of the Sanctum floor lies a heavy stone trapdoor carved with six folded wings. It opens downward.)"))\n'
        'pbMessage(_INTL("(Below your feet stretches an upside-down grey sky going down forever — and somewhere in that sky, something enormous is moving.)"))\n'
        'if pbConfirmMessage(_INTL("Descend through the Barrow-Door into Giratina\'s Reverse Depths?"))\n'
        f'  $game_variables[{V_CH15_STEP}] = 10 if $game_variables[{V_CH15_STEP}].to_i < 10\n'
        + '  ' + P6A._transfer_rb(806, 27, 46, 'up', se='Door enter').replace('\n', '\n  ') + '\n'
        'end'
    )
    for dx in (18, 19, 20):
        E.append({
            'type': 'event', 'name': f'Barrow-Door Into the Sky {dx}', 'at': [dx, 19],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': barrow_door_rb}]}],
        })

    # East Chapel: Ysolde's Vigil Brazier (Free Full Heal right before descending into Giratina!) & Nameless Stele
    E.append({
        'type': 'event', 'name': 'Ysolde Vigil Brazier', 'at': [32, 19],
        'pages': [{'trigger': 'action', 'commands': [{'script': (
            'pbMessage(_INTL("Warden Ysolde\'s silver vigil lantern burns warm beside the east chapel."))\n'
            'if pbConfirmMessage(_INTL("Rest by the Sanctum flame and restore your party\'s HP and PP?"))\n'
            '  pbSEPlay("Heal party", 80, 100)\n'
            '  pbFadeOutIn do\n'
            '    $player.heal_party if $player\n'
            '  end\n'
            '  pbMessage(_INTL("Your Pokémon feel steady and unafraid — ready for whatever waits beneath the Barrow-Door."))\n'
            'end'
        )}]}],
    })
    E.append(P6A._sign('Nameless Warden Chronicle', [30, 19],
                       'THE NAMELESS WARDEN — "When the world tore behind Elowen, one Warden stepped into the Reverse without a Plate so the seam would know a mortal name."'))
    E.append(P6A._item_ball([12, 24], 'SPELLTAG', 'Item 805 SpellTag'))
    E.append(P6A._hidden_item([26, 24], 'MAXREVIVE', 'Hidden 805 MaxRevive'))

    P6A._seal_cells(Lr, TID_MANOR, [(30, 19), (32, 19), (18, 8), (20, 8)])
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_MANOR, E, start=(19, 29), label='805 Barrow Sanctum',
        check_rubric=False, outdoor=False,
        must_be_clear=[(19, 29), (19, 30), (19, 24), (19, 21), (19, 19), (19, 14), (19, 9), (7, 21), (30, 20)],
    )

    spec = {
        'id': 805,
        'name': 'Barrow Sanctum',
        'parent': 804,
        'bgm': 'Cave',
        'field': 'HOLLOW_CATHEDRAL',
        'tone': [-16, -16, 16, 18],
        'fog': {'name': 'prismfall_glass', 'opacity': 28, 'blend': 1, 'zoom': 200, 'sx': 0, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'SnapEdges': True,
            'MapPosition': [0, 29, 17],
            'BattleBack': 'cave1',
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    P6A._write_spec(805, Lr, spec, '805_barrow_sanctum.yaml',
                    '# GENERATED by mapgen/layouts/batch6d_antumbra_crypts.py (Batch 6D): 805 Barrow Sanctum (39x33, TS 59, :HOLLOW_CATHEDRAL, GENGARITE + Bronzong + Sky-Door).\n')
    return Lr


# =================================================================================================
# 5. MAP 806 — GIRATINA'S REVERSE DEPTHS (55x51, TS 60 PF Rejuv Lumen, Distortion Boss Sanctuary, :INVERSE)
# =================================================================================================
def build_806():
    """Giratina's Reverse Depths (Antumbra): Dramatic Distortion/Reverse World multi-island
    crystal-void boss sanctuary with floating fractured stone walkways, glowing prism rifts,
    BFS-verified Reversal Bell & Mirror-Stone puzzle, and centered (`cx=27`) Giratina Origin Trial Arena!"""
    verify_reverse_depths_bfs()

    W, H = 55, 51
    cx = 27
    rng = random.Random(80601)
    kdict = {1: 'cvZ5_d6', 2: 'cvZ5_d6', 3: 'lmw5_d6', 'default': 'cvZ5_d6'}
    m = K.RMap(W, H, TID_LUMEN, seed=80601, water='Still water', kit=kdict)
    m.cls[:] = 'u'
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'u': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Dramatic 3-Tier Multi-Island Crystal-Void Sanctuary (5-Row Fractured Cliffs!) ---
    m.ht[:] = 0
    # Tier 1: South Arrival Island (landing from 805 Barrow-Door at `(27, 46)`)
    m.ht[41:50, 20:35] = 1
    m.ht[43:48, 18:37] = np.maximum(m.ht[43:48, 18:37], 1)
    m.ht[34:42, 21:34] = np.maximum(m.ht[34:42, 21:34], 1)

    # Tier 2: Central Obsidian Nexus + West & East Floating Reversal Islands + Floating Fractured Stone Walkways!
    m.ht[24:35, 21:34] = 2      # Central Reversal-Bell Nexus
    m.ht[23:35, 5:17] = 2       # West Mirror-Stone Reversal Island
    m.ht[23:35, 38:50] = 2      # East Mirror-Stone & Reflection Island
    m.ht[27:32, 16:22] = 2      # West Floating Fractured Stone Walkway
    m.ht[27:32, 33:39] = 2      # East Floating Fractured Stone Walkway
    m.ht[18:25, 21:34] = np.maximum(m.ht[18:25, 21:34], 2)  # Wide obsidian landing terrace catching Tier-3 cliff AO!

    # Tier 3: Centered Giratina Origin Trial Arena (`x=17..37, y=3..18`, exact `cx=27`!)
    m.ht[3:19, 17:38] = 3
    m.ht[6:16, 15:40] = np.maximum(m.ht[6:16, 15:40], 3)

    # Grand 5-Row Inverted Stone Staircases on EXACT centerline `cx=27` (`x=25..29`!)
    m.stairs(25, 34, w=5, n=5, c='u')   # Tier 1 Arrival -> Tier 2 Central Nexus (25..29, cx=27!)
    m.stairs(25, 18, w=5, n=5, c='u')   # Tier 2 Central Nexus -> Tier 3 Giratina Trial Arena (25..29, cx=27!)

    m.cliffs()
    m.paint()

    # Value-separated Inverted Stonework (>18% contrast: Tier 1 deep obsidian, Tier 2 slate-obsidian, Tier 3 pale marble!)
    deep_t = [P1('lm_deep%d' % i) for i in range(6)]
    obs_t = [P1('Z_f%d' % i) for i in range(4)]
    low_t = [P1('lm_low%d' % i) for i in range(4)]
    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]

    def _is_stair(x, y):
        return 25 <= x <= 29 and (18 <= y <= 22 or 34 <= y <= 38)

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or _is_stair(x, y):
                continue
            h = int(m.ht[y, x])
            if h == 0:
                m.L[0, y, x] = deep_t[(x * 3 + y * 11) % 6]
                m.L[1, y, x] = deep_t[(x * 7 + y * 5 + 1) % 6]
                m.L[2, y, x] = 0
            elif h == 1:
                m.L[0, y, x] = obs_t[(x * 3 + y * 5) % 4]
                m.L[1, y, x] = 0; m.L[2, y, x] = 0
            elif h == 2:
                m.L[0, y, x] = low_t[(x * 5 + y * 7) % 4]
                m.L[1, y, x] = 0; m.L[2, y, x] = 0
            elif h == 3:
                m.L[0, y, x] = plaza_t[(x + y) % 2]
                m.L[1, y, x] = 0; m.L[2, y, x] = 0

    # Golden Distortion Geometry Inlays outlining Boss Arena Octagon & Floating Walkways!
    for y in range(6, 17):
        for x in range(19, 36):
            if m.cliff[y, x]:
                continue
            on_t, on_b = (y == 6), (y == 16)
            on_l, on_r = (x == 19), (x == 35)
            if on_t or on_b or on_l or on_r:
                k = ('se' if on_t and on_l else 'sw' if on_t and on_r else
                     'ne' if on_b and on_l else 'nw' if on_b and on_r else
                     'h' if (on_t or on_b) else 'v')
                m.L[0, y, x] = P1('lm_inlay_' + k)
    for x in range(15, 40):
        if not m.cliff[28, x] and m.ht[28, x] == 2:
            m.L[0, 28, x] = P1('lm_inlay_h')
        if not m.cliff[30, x] and m.ht[30, x] == 2:
            m.L[0, 30, x] = P1('lm_inlay_h')

    # --- 2. Centered Giratina Origin Trial Arena, Glowing Prism Rifts & Floating Void Ruins ---
    # CENTERED HERO FOCAL LANDMARK (`cx = 27`!):
    # Radiant 5x5 `lm_sun` prism ring at (25..29, 9..13 -> exact center `(27, 11)`!)
    P6A._stamp_into(m, W, H, 'lm_sun', 25, 9, solid=False, copy_l0=True)
    # Towering glowing `lm_core` Prism Rift directly behind Giratina at (26..28, 5..7 -> exact center 27!)
    P6A._stamp_into(m, W, H, 'lm_core', 26, 5, solid=True, top_rows=2)
    # 4 Symmetric Towering `lm_pylon` Crystal Spires + 2 `gd_spire` Shards flanking the Trial Arena!
    for px, py in ((20, 6), (33, 6), (20, 13), (33, 13)):
        P6A._stamp_into(m, W, H, 'lm_pylon', px, py, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'gd_spire', 22, 13, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'gd_spire', 31, 13, solid=True, top_rows=2)
    # NW Far-Edge Black Glass Pane (`:ch15_look_back` Ruin Route Door at `(18, 7)`!)
    P6A._stamp_into(m, W, H, 'mn_mirror', 18, 6, solid=True, top_rows=1)
    # NE Exit Prism Rift Arch -> 808 The Hush (`(37, 11)`) + Distortion Seal Pillar (`(36, 7)`)!
    P6A._stamp_into(m, W, H, 'mn_mirror', 36, 6, solid=True, top_rows=1)

    # Central Nexus Reversal Bell (`pf_bellpost` centered at `x=27, y=25 -> base (27, 27)`!)
    P6A._stamp_into(m, W, H, 'pf_bellpost', 27, 25, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'fw_brazier', 23, 25, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'fw_brazier', 31, 25, solid=True, top_rows=1)

    # West & East Reversal Islands: Mirror-Stone Pedestals, Glowing Crystals & Broken Columns!
    P6A._stamp_into(m, W, H, 'lm_cradle_cracked', 10, 26, solid=True, top_rows=1)   # West Mirror-Stone Plate!
    P6A._stamp_into(m, W, H, 'lm_cradle_cracked', 43, 26, solid=True, top_rows=1)   # East Mirror-Stone Plate!
    for nm, sx, sy in (
        ('mn_mirror', 7, 24), ('cv_xrose2', 6, 30), ('cv_xblue2', 14, 24), ('nr_col', 14, 31),
        ('mn_mirror', 46, 24), ('cv_xblue2', 47, 30), ('cv_xrose2', 39, 24), ('nr_col', 39, 31),
        ('fw_brazier', 23, 44), ('fw_brazier', 31, 44),     # South Arrival Braziers
        ('nr_col', 21, 46), ('nr_col', 33, 46),
        ('mn_mirror', 25, 47), ('mn_mirror', 29, 47),
    ):
        P6A._stamp_into(m, W, H, nm, sx, sy, solid=True, top_rows=1)

    # Floating Surreal Crystal-Void Spires & Suspended Ruins in the Outer Abyss (`ht == 0`)!
    for nm, sx, sy in (
        ('lm_pylon', 4, 5), ('lm_pylon', 49, 5), ('lm_pylon', 2, 16), ('lm_pylon', 51, 16),
        ('lm_pylon', 6, 40), ('lm_pylon', 47, 40), ('gd_spire', 10, 9), ('gd_spire', 43, 9),
        ('gd_spire', 11, 39), ('gd_spire', 42, 39), ('nr_ruin', 8, 15), ('nr_ruin', 44, 15),
        ('nr_colfall', 2, 29), ('nr_colfall', 50, 29),
    ):
        P6A._stamp_into(m, W, H, nm, sx, sy, solid=True, top_rows=2 if nm in ('lm_pylon', 'gd_spire') else 1)

    # Wild Inverse Encounter Tall Grass Pockets on West & East Reversal Islands (`K.SH_TALL` -> [806] encounters!)
    for x0, y0, x1, y1 in ((7, 31, 13, 33), (40, 31, 46, 33), (21, 42, 24, 43), (30, 42, 33, 43)):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Subtle Bleed Fissures, Glass Cracks & Twilight Aurora Curtains ONLY framing cliff rims & outer abyss!
    bleed_t = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2')]
    crack_t = [P1('gd_crack0'), P1('gd_crack1')]
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or _is_stair(x, y):
                continue
            h = int(m.ht[y, x])
            if h >= 1 and not (24 <= x <= 30 and 8 <= y <= 14) and m.L[1, y, x] == 0:
                hv = (x * 11 + y * 19 + h * 5) % 21
                if hv in (0, 7):
                    m.L[1, y, x] = bleed_t[(x + y) % 3]
                elif hv == 13:
                    m.L[1, y, x] = crack_t[(x + y) % 2]
            elif h == 0 and m.L[2, y, x] == 0:
                near = any(0 <= y + dy < H and 0 <= x + dx < W and m.ht[y + dy, x + dx] > 0
                           for dy in (-1, 0, 1) for dx in (-1, 0, 1))
                if (near or x <= 3 or x >= W - 4 or y <= 2 or y >= H - 3) and (x * 5 + y * 7) % 3 != 0:
                    m.L[2, y, x] = veil_t[(x + y) % 3]
    # Luminous aurora shimmer on the NE Exit Rift to 808 The Hush!
    for ry in (10, 11, 12):
        m.L[2, ry, 37] = veil_t[ry % 3]

    Lr = RC.resolve(m.L, TID_LUMEN)
    P6A._fix_autotiles_single_layer(Lr)

    # Apply cliff-foot AO cleanly on walkable floors (0 passability regressions!)
    avoid = [(27, 46), (27, 48), (27, 11), (27, 12), (37, 11)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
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
    print(f'  [806 depthkit] cliff_ao={sh_stats["cliff_ao"]} (total={sh_stats["total"]})')

    # --- 3. Canonical Ch15 Events (Giratina Boss, Ruin Pane, Reversal Bell Puzzle, Reflection Duel, Warps!) ---
    E = []
    # Live South Return Portal -> 805 Barrow Sanctum `(19, 21, 'down')`
    P6A._warp_strip(E, 'Return Up to Barrow Sanctum', [(x, 48) for x in (26, 27, 28)], 805, 19, 21, 'down', se='Door exit')
    # Live NE Prism Rift -> 808 The Hush `(34, 51, 'up')`!
    P6A._warp_strip(E, 'Rift to The Hush', [(37, y) for y in (10, 11, 12)], 808, 34, 51, 'up', se='Door enter')

    # CENTERED HERO BOSS EVENT: GIRATINA (`Followers/GIRATINA_1` at exact `(27, 11)` -> `:GIRATINA_DEPTHS`!)
    giratina_806_rb = (
        f'if $game_switches[{S_CH15_GIRATINA}]\n'
        '  pbMessage(_INTL("(Where the jagged crack bled grey light across the Reverse Depths, only calm twilight glass remains. Far away in the dark, Giratina watches the mended seam.)"))\n'
        'else\n'
        '  Pokemon.play_cry(:GIRATINA)\n'
        '  pbMessage(_INTL("(The tear in the air stands wide open. Through it you can see the Hollow Cathedral nave, the candles, an altar step. Something pulls it wider from the other side.)"))\n'
        '  pbMessage(_INTL("(A shape like a shadow with a crown of ribs drags itself halfway through the tear and turns its red eyes on you. Along its side gleams a long grey wound like glass.)"))\n'
        '  if pbConfirmMessage(_INTL("Confront Giratina inside the torn Glass (:INVERSE, 3-bar Boss)?"))\n'
        '    res = nil\n'
        '    if defined?(Prismfall::Bosses) && Prismfall::Bosses.respond_to?(:wild_battle)\n'
        '      res = Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)\n'
        '    else\n'
        '      setBattleRule("field", :INVERSE)\n'
        '      setBattleRule("canLose")\n'
        '      WildBattle.start(:GIRATINA, 70)\n'
        '      res = [1, 4].include?($game_variables[1]) ? :yielded : :lost\n'
        '    end\n'
        '    if res && res != :lost && res != 2\n'
        '      pbMessage(_INTL("(Giratina does not flee. It looks at you — the way the sea-beast in Isenmar looked at you, and the red one under the sand. It knows what you carry.)"))\n'
        '      pbMessage(_INTL("(It turns its back on you, takes the edges of the tear in its claws, and pulls them shut, slowly, like a sailor mending a net. The grey light goes out.)"))\n'
        '      pbMessage(_INTL("(The wound along its side does not close. It glides back into the dark with it still open. To the east, a silent rift opens toward The Hush.)"))\n'
        f'      $game_switches[{S_CH15_GIRATINA}] = true\n'
        f'      $game_variables[{V_CH15_STEP}] = 11 if $game_variables[{V_CH15_STEP}].to_i < 11\n'
        '    else\n'
        '      pbMessage(_INTL("(Giratina coils back inside the flaring rift. Rest by the southern mirror flame and climb back onto the arena when ready.)"))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Giratina Reverse Depths Boss', 'at': [27, 11],
        'pages': [
            {'graphic': {'sprite': 'Followers/GIRATINA_1', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': giratina_806_rb}]},
            {'cond': {'switch': S_CH15_GIRATINA}, 'trigger': 'action', 'through': True,
             'commands': ['(Only quiet, mended twilight glass hovers above the luminous octagon where Giratina closed the tear.)']},
        ],
    })

    # NW FAR EDGE `(18, 7)`: CANON BLACK GLASS PANE (`:ch15_look_back` — Ruin Route Door when `ruin_unlocked`!)
    ruin_pane_rb = (
        'ruin_ok = (defined?(Prismfall::Ledger) && Prismfall::Ledger.respond_to?(:ruin_unlocked?) && Prismfall::Ledger.ruin_unlocked?) rescue false\n'
        'if !ruin_ok\n'
        '  pbMessage(_INTL("A freestanding pane of black glass reflects only the upside-down twilight sky. Its surface remains cold and closed."))\n'
        f'elsif $game_switches[{S_LOOK_BACK_DONE}]\n'
        '  pbMessage(_INTL("The black glass pane stands silent now. Whatever called from behind it has stopped forever."))\n'
        'else\n'
        '  pbMessage(_INTL("(At the far edge of the Depths, a pane of black glass stands on its own, like a door with no wall.)"))\n'
        '  pbMessage(_INTL("(In it: Juno, waving and laughing from the Lucent stairs, calling your name. You know this picture. You have died in it.)"))\n'
        '  ch = pbMessage(_INTL("Look back?"), [_INTL("Don\'t."), _INTL("Look back.")], 1)\n'
        '  if ch == 1\n'
        '    pf_choose(:ch15_look_back, :yes) if defined?(pf_choose)\n'
        f'    $game_switches[{S_LOOK_BACK_DONE}] = true\n'
        '    pbMessage(_INTL("(You look. Nothing happens to you. The reflection lowers her hand and steps aside. It isn\'t Juno.)"))\n'
        '    Prismfall::Ledger.start_ruin_route if defined?(Prismfall::Ledger) && Prismfall::Ledger.respond_to?(:start_ruin_route)\n'
        '  else\n'
        '    pf_choose(:ch15_look_back, :no) if defined?(pf_choose)\n'
        f'    $game_switches[{S_LOOK_BACK_DONE}] = true\n'
        '    pbMessage(_INTL("(You walk past. Behind you the glass goes on calling — until it stops, and never starts again on this save.)"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Black Glass Pane (Ruin Door)', 'at': [18, 7],
        'pages': [{'trigger': 'action', 'commands': [{'script': ruin_pane_rb}]}],
    })

    # BFS-PROVEN REVERSAL BELL & TWIN MIRROR-STONE PUZZLE (`S566..S569` -> Postgame Rift to 910!)
    bell_806_rb = (
        f'$game_switches[{S_REV_FLIP}] = !$game_switches[{S_REV_FLIP}]\n'
        'pbSEPlay("Anim/HealBell", 85, 70) rescue pbSEPlay("Switch", 85, 80)\n'
        'pfm_shake(4, 10, 12)\n'
        'pfm_flash(180, 140, 255, 12, 160)\n'
        f'if $game_switches[{S_REV_FLIP}]\n'
        '  pbMessage(_INTL("The Reversal Bell tolls, turning the Depths\' gravity upside down! Now the Eastern Mirror-Stone gleams bright enough to lock in place."))\n'
        'else\n'
        '  pbMessage(_INTL("The Reversal Bell tolls, restoring normal gravity! Now the Western Mirror-Stone gleams bright enough to lock in place."))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Reversal Bell', 'at': [27, 27], 'pages': [{'trigger': 'action', 'commands': [{'script': bell_806_rb}]}]})

    west_stone_rb = (
        f'if $game_switches[{S_REV_PLATE_W}]\n'
        '  pbMessage(_INTL("The Western Mirror-Stone is already locked cleanly onto its normal-gravity pedestal."))\n'
        f'elsif $game_switches[{S_REV_FLIP}]\n'
        '  pbMessage(_INTL("Gravity is inverted right now — the Western Mirror-Stone floats stubbornly off its socket! Ring the Central Reversal Bell first."))\n'
        'else\n'
        f'  $game_switches[{S_REV_PLATE_W}] = true\n'
        '  pbSEPlay("Mining reveal", 85, 100)\n'
        '  pbMessage(_INTL("You slide the Western Mirror-Stone onto its socket! Its inverted twin clicks above the ceiling."))\n'
        f'  if $game_switches[{S_REV_PLATE_E}]\n'
        f'    $game_switches[{S_REV_SEAL}] = true\n'
        '    pfm_shake(3, 8, 12)\n'
        '    pfm_flash(200, 170, 255, 14, 180)\n'
        '    pbMessage(_INTL("Both Mirror-Stones lock in unison! The NE Distortion Seal on the upper arena shimmers open!"))\n'
        '  end\n'
        'end'
    )
    east_stone_rb = (
        f'if $game_switches[{S_REV_PLATE_E}]\n'
        '  pbMessage(_INTL("The Eastern Mirror-Stone is already locked cleanly onto its inverted-gravity pedestal."))\n'
        f'elsif !$game_switches[{S_REV_FLIP}]\n'
        '  pbMessage(_INTL("The Eastern Mirror-Stone hangs inverted above its socket! Ring the Central Reversal Bell to flip gravity first."))\n'
        'else\n'
        f'  $game_switches[{S_REV_PLATE_E}] = true\n'
        '  pbSEPlay("Mining reveal", 85, 100)\n'
        '  pbMessage(_INTL("Under inverted gravity, the Eastern Mirror-Stone settles flush into its mirror socket!"))\n'
        f'  if $game_switches[{S_REV_PLATE_W}]\n'
        f'    $game_switches[{S_REV_SEAL}] = true\n'
        '    pfm_shake(3, 8, 12)\n'
        '    pfm_flash(200, 170, 255, 14, 180)\n'
        '    pbMessage(_INTL("Both Mirror-Stones lock in unison! The NE Distortion Seal on the upper arena shimmers open!"))\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'West Mirror-Stone Plate', 'at': [10, 27], 'pages': [{'trigger': 'action', 'commands': [{'script': west_stone_rb}]}]})
    E.append({'type': 'event', 'name': 'East Mirror-Stone Plate', 'at': [43, 27], 'pages': [{'trigger': 'action', 'commands': [{'script': east_stone_rb}]}]})

    dist_seal_rb = (
        f'if !$game_switches[{S_REV_SEAL}]\n'
        '  pbMessage(_INTL("THE DISTORTION SEAL — Locked by two Mirror-Stones across opposite gravities. Seat the West Stone under normal gravity, ring the Central Reversal Bell, then seat the East Stone."))\n'
        'else\n'
        '  if !$bag.has?(:GRISEOUSORB) && GameData::Item.exists?(:GRISEOUSORB)\n'
        '    pbSEPlay("Mining reveal", 85, 110) rescue nil\n'
        '    pfm_flash(190, 150, 255, 14, 180)\n'
        '    pbMessage(_INTL("The unsealed Distortion Mirror yields a pulsing crystalline orb of inverted twilight!"))\n'
        '    pbReceiveItem(:GRISEOUSORB)\n'
        '  end\n'
        f'  if $game_switches[{S_POSTGAME}] && pbRgssExists?("Data/Map910.rxdata")\n'
        '    if pbConfirmMessage(_INTL("The post-game Distortion Core (910) answers through the mended seal. Step into the Core?"))\n'
        + '      ' + P6A._transfer_rb(910, 21, 38, 'up', se='Door enter').replace('\n', '\n      ') + '\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("Through the open Distortion Seal you glimpse an even deeper Core waiting beyond the Festival."))\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Distortion Seal Mirror', 'at': [36, 7], 'pages': [{'trigger': 'action', 'commands': [{'script': dist_seal_rb}]}]})

    # East Reversal Island: Optional Verified Inverse Mirror Duel (`[REFLECTION, "???"]`, Lv 66!)
    refl_806_rb = (
        'pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: Look closely at your shadow here — in Giratina\'s Depths, your own strengths turn inside out."))\n'
        'if pbConfirmMessage(_INTL("Challenge your Reflection on :INVERSE (Lv. 66)?"))\n'
        '  setBattleRule("field", :INVERSE)\n'
        '  setBattleRule("canLose")\n'
        '  TrainerBattle.start(:REFLECTION, "???")\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Reverse Depths Reflection', 'at': [43, 29],
        'pages': [{'graphic': {'sprite': 'pf_reflection_pc', 'dir': 'left', 'opacity': 180}, 'trigger': 'action', 'commands': [{'script': refl_806_rb}]}],
    })

    # South Arrival Mirror Flame (Free Full Heal!) + Collectibles
    E.append({
        'type': 'event', 'name': 'Reverse Mirror Brazier', 'at': [31, 45],
        'pages': [{'trigger': 'action', 'commands': [{'script': (
            'pbMessage(_INTL("An inverted flame burns downward beside the Barrow-Door landing, warm despite the void."))\n'
            'if pbConfirmMessage(_INTL("Rest by the inverted flame and restore your party\'s HP and PP?"))\n'
            '  pbSEPlay("Heal party", 80, 100)\n'
            '  pbFadeOutIn do\n'
            '    $player.heal_party if $player\n'
            '  end\n'
            '  pbMessage(_INTL("Your Pokémon feel grounded and ready for the :INVERSE field ahead!"))\n'
            'end'
        )}]}],
    })
    E.append(P6A._item_ball([8, 28], 'DUSKSTONE', 'Item 806 DuskStone'))
    E.append(P6A._item_ball([23, 10], 'MAXELIXIR', 'Item 806 MaxElixir'))
    E.append(P6A._hidden_item([31, 10], 'PPMAX', 'Hidden 806 PPMax'))

    P6A._seal_cells(Lr, TID_LUMEN, [(18, 7), (36, 7), (27, 27), (10, 27), (43, 27), (31, 45)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(27, 46), label="806 Giratina's Reverse Depths",
        check_rubric=True, outdoor=True,
        must_be_clear=[(27, 46), (27, 48), (27, 36), (27, 29), (11, 29), (42, 29), (27, 20), (27, 13), (37, 11)],
    )

    spec = {
        'id': 806,
        'name': "Giratina's Reverse Depths",
        'parent': 805,
        'bgm': 'Radio - Lullaby',
        'field': 'INVERSE',
        'tone': [-22, -24, 24, 30],
        'fog': {'name': 'prismfall_glass', 'opacity': 52, 'blend': 1, 'zoom': 200, 'sx': 2, 'sy': -1},
        'metadata': {
            'ShowArea': True,
            'MapPosition': [0, 29, 19],
            'BattleBack': 'cave1',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(806, Lr, spec, '806_giratinas_reverse_depths.yaml',
                    "# GENERATED by mapgen/layouts/batch6d_antumbra_crypts.py (Batch 6D): 806 Giratina's Reverse Depths (55x51, TS 60, :INVERSE).\n")
    return Lr


def build_all():
    print('=== Building Batch 6D Part A: Antumbra Crypts & Giratina Reverse Depths (743, 768, 804, 805, 806) ===')
    out = {}
    out[743] = build_743()
    out[768] = build_768()
    out[804] = build_804()
    out[805] = build_805()
    out[806] = build_806()
    print('=== Part A COMPLETE (5/5 Antumbra Crypt & Giratina maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
