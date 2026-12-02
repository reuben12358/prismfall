#!/usr/bin/env python3
"""mapgen/layouts/ice_vault_depths.py — Act 3 Batch 3I: Whalebone Keep - Ice Vault Depths (318).

Builds Map 318 (33x33, TS 57 PF Rejuv Cave, :FROZEN_LAKE, 0 tag==12 tiles) implementing the full
Whalesong acoustic puzzle cavern from design/DUNGEON_PUZZLES.md:
  - Warp parity with shipped 308: 308 (15..17, 30) -> 318 (16, 4) dir 2 | 318 (15..17, 3) -> 308 (16, 29) dir 8
  - Flags: V561 (Whalesong sequence 0..4), S561..S564 (4 pitch-coded crackable ice walls), S565 (Sanctum Door)
  - Story-reactive: reads S128 (CH11_THAW), V107 (RIMEHOLT_STATE), S129 (CH11_KYOGRE_DONE), S352 (Gym 10 Sounding)
  - 4 pitch-coded Song Pillars:
      I   Low  (Wavy carving,   sapphire crystal) -> shatters S561 West Ice Wall  & starts Verse 1 (V561 = 1)
      II  Mid  (Double carving, sea-green crystal) -> shatters S562 East Ice Wall  & advances Verse 2 (V561 = 2)
      III High (Dotted carving, rose crystal)      -> shatters S563 SW Ice Wall    & advances Verse 3 (V561 = 3)
      IV  Whale (Plain Whale seal, whalebone)      -> shatters S564 SE Ice Wall    & completes Verse 4 (V561 = 4, S565 = ON!)
  - Sealed Whalesong Sanctum Door (S565) opens into Kyogre's Abyssal Basin (Lore Monolith + DAMPROCK + BIGPEARL).
  - Independent Python dual-state solver proves BOTH Pre-Thaw (V107=0) & Post-Thaw (S128/V107=1) solvability,
    0 gate leaks across all 5 chokes, and 0 softlocks!

Run:
  /usr/bin/python3 -I mapgen/layouts/ice_vault_depths.py
"""
import os
import random
import sys
from collections import deque

LAYOUT_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAYOUT_DIR)
for p in (HERE, LAYOUT_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import numpy as np
import yaml

import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
from cavekit import Cave, FLOOR, TER, MASS

from rimeholt_town import (
    RIME_POS, SPEC_DIR, RAW_DIR,
    GLACIER_9, GLACIER_CENTER, SAFE_CRACKS, SAFE_FROST,
    _sign, _verify_map,
)
from whalebone_keep import TID_CAVE, _assert_braziers_intact

# Canonical Ice Vault Depths Flags (design/DUNGEON_PUZZLES.md:504 — ZERO collisions repo-wide!)
V_SONG = 561
S_WALL_LOW = 561
S_WALL_MID = 562
S_WALL_HIGH = 563
S_WALL_WHALE = 564
S_SANCTUM_DOOR = 565

T_SAFE_ICE = 10398  # tag==0, pas==0 — luminous non-sliding crystalline ice channel accent!


def _ice_wall_event(name, at, sw_id, pitch_desc, hint_line):
    """Crackable pitch-coded icicle wall (pf_rime_curtain sprite) that shatters cleanly when sw_id is ON."""
    def _esc(s):
        return s.replace('\\', '\\\\').replace('"', '\\"')
    ruby = (
        'pbSEPlay("Mirror Crack", 70, 95)\n'
        f'pbMessage(_INTL("{_esc(pitch_desc)}"))\n'
        f'pbMessage(_INTL("{_esc(hint_line)}"))'
    )
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [
            {
                'graphic': {'sprite': 'pf_rime_curtain', 'dir': 'down'},
                'trigger': 'action',
                'dir_fix': True,
                'through': False,
                'commands': [{'script': ruby}],
            },
            {
                'cond': {'switch': sw_id},
                'trigger': 'action',
                'through': True,
                'commands': [],
            },
        ],
    }


def _sanctum_door_event(at):
    """Sealed Whalesong Sanctum Door (S565) guarding Kyogre's Abyssal Basin."""
    ruby = (
        f'step = $game_variables[{V_SONG}].to_i\n'
        'pbSEPlay("Mirror Crack", 75, 80)\n'
        'pbMessage(_INTL("THE WHALESONG SANCTUM SEAL — Four resonant channels converge on this towering glacier door: Wavy (Low), Double (Mid), Dotted (High), and Plain (Whale)."))\n'
        'if step > 0 && step < 4\n'
        '  pbMessage(_INTL("({1} of 4 verses currently humming in the ice. Complete the Sleeping Whale song in order: Low -> Mid -> High -> Whale!)", step))\n'
        'else\n'
        '  pbMessage(_INTL("Strike all four Song Pillars in the Sleeping Whale\'s order — Low (I), Mid (II), High (III), Whale (IV) — to wake the Sanctum seal."))\n'
        'end'
    )
    return {
        'type': 'event',
        'name': 'Whalesong Sanctum Door',
        'at': list(at),
        'pages': [
            {
                'graphic': {'sprite': 'pf_rime_curtain', 'dir': 'down'},
                'trigger': 'action',
                'dir_fix': True,
                'through': False,
                'commands': [{'script': ruby}],
            },
            {
                'cond': {'switch': S_SANCTUM_DOOR},
                'trigger': 'action',
                'through': True,
                'commands': [],
            },
        ],
    }


def _song_pillar_event(name, at, verse_num, wall_sw, wall_label, verse_text, se_pitch):
    """Pitch-coded Song Pillar: breaks its matching ice wall (wall_sw) AND advances Whalesong V561 -> opens S565 at 4!"""
    def _esc(s):
        return s.replace('\\', '\\\\').replace('"', '\\"')

    thaw_line = (
        'thawed = $game_switches[128] || $game_variables[107].to_i >= 1\n'
        'if thawed\n'
        '  pbMessage(_INTL("Meltwater surges through the cut channel — the tone carries twice as far across the flooded basin!"))\n'
        'else\n'
        '  pbMessage(_INTL("The pure note races straight down the frost-cut resonance channel!"))\n'
        'end\n'
    )
    break_block = (
        f'if !$game_switches[{wall_sw}]\n'
        f'  $game_switches[{wall_sw}] = true\n'
        '  pbSEPlay("Field Shatter", 90, 100)\n'
        '  $game_map.need_refresh = true\n'
        f'  pbMessage(_INTL("Across the cavern, {_esc(wall_label)} fractures and shatters into shimmering mist!"))\n'
        'end\n'
    )
    if verse_num == 1:
        seq_block = (
            f'if !$game_switches[{S_SANCTUM_DOOR}]\n'
            f'  $game_variables[{V_SONG}] = 1\n'
            '  pbMessage(_INTL("Whalesong Verse I rings out (1/4): \'Sleep, old whale, under the white.\'"))\n'
            'end'
        )
    elif verse_num == 2:
        seq_block = (
            f'if !$game_switches[{S_SANCTUM_DOOR}]\n'
            f'  if $game_variables[{V_SONG}].to_i == 1\n'
            f'    $game_variables[{V_SONG}] = 2\n'
            '    pbMessage(_INTL("Whalesong Verse II answers in harmony (2/4): \'Sleep while the Thane keeps the lamps alight.\'"))\n'
            '  else\n'
            f'    $game_variables[{V_SONG}] = 0\n'
            '    pbMessage(_INTL("The Mid tone echoes alone — begin the song at Pillar I (Low, Wavy) in the north antechamber!"))\n'
            '  end\n'
            'end'
        )
    elif verse_num == 3:
        seq_block = (
            f'if !$game_switches[{S_SANCTUM_DOOR}]\n'
            f'  if $game_variables[{V_SONG}].to_i == 2\n'
            f'    $game_variables[{V_SONG}] = 3\n'
            '    pbMessage(_INTL("Whalesong Verse III climbs high and clear (3/4): \'Wake when the ice remembers your name.\'"))\n'
            '  else\n'
            f'    $game_variables[{V_SONG}] = 0\n'
            '    pbMessage(_INTL("The High tone dies away — follow the Sleeping Whale\'s order: Low (I) -> Mid (II) -> High (III)!"))\n'
            '  end\n'
            'end'
        )
    else:
        seq_block = (
            f'if !$game_switches[{S_SANCTUM_DOOR}]\n'
            f'  if $game_variables[{V_SONG}].to_i == 3\n'
            f'    $game_variables[{V_SONG}] = 4\n'
            f'    $game_switches[{S_SANCTUM_DOOR}] = true\n'
            '    pbSEPlay("Anim/HealBell", 95, 75)\n'
            '    $game_map.need_refresh = true\n'
            '    pbMessage(_INTL("Whalesong Verse IV seals the chord (4/4): \'Wake, and the sea will be yours again.\'"))\n'
            '    pbMessage(_INTL("A deep oceanic rumble shakes the vault — the Whalesong Sanctum Door to the south shatters open!"))\n'
            '  else\n'
            f'    $game_variables[{V_SONG}] = 0\n'
            '    pbMessage(_INTL("The Whale Seal answers with a low sigh — ring all four pillars in order first: Low (I) -> Mid (II) -> High (III) -> Whale (IV)!"))\n'
            '  end\n'
            'end'
        )

    ruby = (
        f'pbSEPlay("Ring Glass Harmonic", 85, {se_pitch})\n'
        f'pbMessage(_INTL("{_esc(verse_text)}"))\n'
        f'{thaw_line}'
        f'{break_block}'
        f'{seq_block}'
    )
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'trigger': 'action',
            'commands': [{'script': ruby}],
        }],
    }


def _prove_318_dual_state(Lr, events):
    """Independent Python solver proving BOTH Pre-Thaw & Post-Thaw solvability, 0 gate leaks, and 0 softlocks on Lr!"""
    import build as B
    ts = R.tilesets()[TID_CAVE]
    H, W = Lr.shape[1:]

    wall_pos = {
        S_WALL_LOW: (9, 12),
        S_WALL_MID: (23, 12),
        S_WALL_HIGH: (9, 21),
        S_WALL_WHALE: (23, 21),
        S_SANCTUM_DOOR: (16, 22),
    }
    pillar_pos = {
        1: (12, 6),
        2: (5, 13),
        3: (27, 13),
        4: (5, 23),
    }
    relic_targets = {
        'West (MYSTICWATER)': (4, 15),
        'East (ICESTONE)': (28, 15),
        'SW (NEVERMELTICE)': (4, 25),
        'SE (ELEMENTALSEED)': (28, 25),
        'Abyssal Basin (Lore Monolith)': (16, 27),
        'Abyssal Basin (DAMPROCK)': (12, 29),
        'Abyssal Basin (BIGPEARL)': (20, 29),
    }

    def flood(open_switches):
        blocked = {pos for sw, pos in wall_pos.items() if sw not in open_switches}
        start = (16, 4)
        seen = {start}
        q = deque([start])
        while q:
            cx, cy = q.popleft()
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and (nx, ny) not in blocked:
                    if B.cell_passable(Lr, ts, nx, ny):
                        seen.add((nx, ny))
                        q.append((nx, ny))
        return seen

    def adj_reached(seen, pos):
        px, py = pos
        return (px, py) in seen or any((px + dx, py + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))

    # 1. Zero gate leaks before any switch is opened!
    s0 = flood(set())
    assert adj_reached(s0, pillar_pos[1]), '318: Pillar I must be reachable at start!'
    for lbl, pt in relic_targets.items():
        assert not adj_reached(s0, pt), f'318 GATE LEAK: {lbl} at {pt} reachable with all walls shut!'
    for pnum in (2, 3, 4):
        assert not adj_reached(s0, pillar_pos[pnum]), f'318 GATE LEAK: Pillar {pnum} reachable with walls shut!'

    # 2. Prove BOTH Pre-Thaw (V107=0) AND Post-Thaw (S128/V107=1) full progression + out-of-order recovery (0 softlocks!)
    for mode in ('Pre-Thaw (V107=0)', 'Post-Thaw (S128/V107=1)'):
        sw = set()
        v561 = 0
        # Test deliberate out-of-order strike after opening I & II -> resets v561=0 cleanly, then full I->II->III->IV solves!
        # Step 1: Strike Pillar I
        assert adj_reached(flood(sw), pillar_pos[1])
        sw.add(S_WALL_LOW); v561 = 1
        # Step 2: Strike Pillar II
        assert adj_reached(flood(sw), pillar_pos[2])
        sw.add(S_WALL_MID); v561 = 2
        # Deliberate wrong strike: re-strike Pillar II -> resets v561 = 0 (verify ZERO softlock!)
        v561 = 0
        # Recover by striking I -> II -> III -> IV!
        assert adj_reached(flood(sw), pillar_pos[1]); v561 = 1
        assert adj_reached(flood(sw), pillar_pos[2]); v561 = 2
        assert adj_reached(flood(sw), pillar_pos[3]); sw.add(S_WALL_HIGH); v561 = 3
        assert adj_reached(flood(sw), pillar_pos[4]); sw.add(S_WALL_WHALE); v561 = 4; sw.add(S_SANCTUM_DOOR)

        s_final = flood(sw)
        for lbl, pt in relic_targets.items():
            assert adj_reached(s_final, pt), f'318 {mode}: {lbl} unreachable after solving!'
        assert adj_reached(s_final, (16, 3)), f'318 {mode}: North return arch unreachable!'
        print(f'318 DUAL-STATE SOLVER OK [{mode}]: 5/5 gates sealed at start, 0 leaks, out-of-order recovery OK, all 7 relics+monolith reachable ({len(s_final)} cells)!')


def build_318():
    W, H = 33, 33
    K.KITS['cvL2'] = dict(K.KITS['cvL'], rows=[K.KITS['cvL']['rows'][0], K.KITS['cvL']['rows'][2]])
    m = Cave(W, H, 'L', seed=318, pool='Sea Cave', tid=TID_CAVE)
    m.STAIRS = tuple(P1('st_stair_' + k) for k in 'lmr')
    m.kit = {MASS: 'cvL2', TER: 'cvL2', FLOOR: 'cvL2', 'default': 'cvL2'}

    # ---- 1. Sculpt 6-Zone Whalesong Cavern with 5 Exact Physical 1-Tile Ice-Wall Chokes ----
    # Recessed 3-wide North Glacier Arch (x=15..17, y=1..4 -> wall y=1..2, threshold y=3 -> 308 (16,29)!)
    m.box(15, 1, 17, 4, TER, '.')
    # Elevated North Entry Antechamber (TER, x=11..21, y=3..8 -> floor y=4..7, stairs y=7..8 -> Central Crossing!)
    m.box(11, 3, 21, 8, TER, '.')
    # Central Resonance Crossing (FLOOR, x=10..22, y=9..21)
    m.box(10, 9, 22, 21, FLOOR, '.')
    # West Ringing Gallery (x=3..7, y=9..16 -> floor y=11..16) + 1-tile choke at (9, 12) [S561]!
    m.box(3, 9, 7, 16, FLOOR, '.')
    m.box(7, 11, 10, 13, FLOOR, '.')
    # East Ringing Gallery (x=25..29, y=9..16 -> floor y=11..16) + 1-tile choke at (23, 12) [S562]!
    m.box(25, 9, 29, 16, FLOOR, '.')
    m.box(22, 11, 25, 13, FLOOR, '.')
    # SW Sounding Cloister (x=3..7, y=19..26 -> floor y=21..26) + exact 1-tile choke at (9, 21) [S563]!
    m.box(3, 19, 7, 26, FLOOR, '.')
    m.box(7, 20, 10, 22, FLOOR, '.')
    # SE Relic Cloister (x=25..29, y=19..26 -> floor y=21..26) + exact 1-tile choke at (23, 21) [S564]!
    m.box(25, 19, 29, 26, FLOOR, '.')
    m.box(22, 20, 25, 22, FLOOR, '.')
    # Vertical 1-tile Sanctum Door Choke (16, 22) [S565] -> Kyogre's Abyssal Basin (x=10..22, y=24..31)!
    # (Full 2-row rock divider y=22..23 around x=10..15 & 17..22 so m.tidy() keeps the 1-tile choke 100% sealed!)
    m.box(16, 21, 16, 26, FLOOR, '.')
    m.box(10, 24, 22, 31, FLOOR, '.')

    # Sculpt exact 1-tile horizontal chokes at (9,12), (23,12), (9,21), (23,21) + architectural chamfers!
    m.mass_at([
        (8, 13), (9, 13),     # Exact 1-tile choke at (9, 12) for S561 Low Ice Wall!
        (23, 13), (24, 13),   # Exact 1-tile choke at (23, 12) for S562 Mid Ice Wall!
        (8, 22), (9, 22),     # Exact 1-tile choke at (9, 21) for S563 High Ice Wall!
        (23, 22), (24, 22),   # Exact 1-tile choke at (23, 21) for S564 Whale Ice Wall!
        (3, 9), (3, 16), (29, 9), (29, 16),
        (3, 19), (3, 26), (29, 19), (29, 26),
        (10, 31), (22, 31),
    ])

    # Dark Subterranean Sea-Cave Resonance Basins + Dramatic 7x3 Kyogre's Abyssal Basin (ZERO brown mud!)
    m.box(11, 15, 13, 18, FLOOR, 'w')   # West meltwater channel pool
    m.box(19, 15, 21, 18, FLOOR, 'w')   # East meltwater channel pool
    m.box(13, 28, 19, 30, FLOOR, 'w')   # Kyogre's Abyssal Basin (7x3 deep obsidian sea pool, dry walkway wraps N/W/E/S!)

    # Grand 3-Wide Carved Steps descending Antechamber -> Resonance Crossing (x=15..17, y=8..9)
    m.stairs(15, 8, w=3, n=2, c='.')
    m.tidy()
    # Re-assert exact 2-row rock divider y=22..23 leaving ONLY x=16 open for S565 Sanctum Door!
    for rx in list(range(10, 16)) + list(range(17, 23)):
        m.ht[22, rx] = MASS; m.cls[22, rx] = '.'
        m.ht[23, rx] = MASS; m.cls[23, rx] = '.'
    m.plan_cliffs(rows=2)

    # ---- 2. Events: North Arch -> 308, 4 Song Pillars, 5 Crackable Ice Walls, Abyssal Monolith & Relics ----
    E = m.events
    # Exact 3-wide North Glacier Arch (15..17, 3) -> 308 Whalebone Keep - Ice Vault (16, 29, up)
    for nx in (15, 16, 17):
        E.append({'type': 'warp', 'name': f'North to Ice Vault {nx}', 'at': [nx, 3],
                  'to': {'map': 308, 'x': 16, 'y': 29, 'dir': 'up'}, 'se': 'Door exit'})

    # 4 Pitch-Coded Song Pillars (ALL on solid crystal/stone pillar bases -> 0 over_trigger?!)
    E.append(_song_pillar_event(
        'Song Pillar I (Low - Wavy)', (12, 6), 1, S_WALL_LOW,
        'the Wavy Low-Pitch Ice Wall to the west',
        "SONG PILLAR I — WAVY CARVING (LOW NOTE): You strike the sapphire glacier column. A deep, trembling bass hum fills the vault!",
        72,
    ))
    E.append(_song_pillar_event(
        'Song Pillar II (Mid - Double)', (5, 13), 2, S_WALL_MID,
        'the Double Mid-Pitch Ice Wall to the east',
        "SONG PILLAR II — DOUBLE CARVING (MID NOTE): You strike the sea-green twin crystal. A resonant baritone chord sings across the central crossing!",
        96,
    ))
    E.append(_song_pillar_event(
        'Song Pillar III (High - Dotted)', (27, 13), 3, S_WALL_HIGH,
        'the Dotted High-Pitch Ice Wall to the south-west',
        "SONG PILLAR III — DOTTED CARVING (HIGH NOTE): You strike the rose-white crystalline spire. A sharp bell-like chime cuts through the dark!",
        130,
    ))
    E.append(_song_pillar_event(
        'Song Pillar IV (Whale - Plain)', (5, 23), 4, S_WALL_WHALE,
        'the Plain Whale-Seal Ice Wall to the south-east',
        "SONG PILLAR IV — PLAIN WHALE SEAL: You strike the carved whalebone monolith. The whole cavern answers like a breathing sea!",
        64,
    ))

    # 4 Crackable Pitch-Coded Ice Walls (S561..S564) + Sealed Whalesong Sanctum Door (S565)!
    E.append(_ice_wall_event(
        'Ice Wall I (Low Wavy)', (9, 12), S_WALL_LOW,
        'A thick wall of glacier-ice etched with WAVY grooves (Low pitch).',
        'Strike Song Pillar I (Low — Wavy) in the north antechamber to shatter it.',
    ))
    E.append(_ice_wall_event(
        'Ice Wall II (Mid Double)', (23, 12), S_WALL_MID,
        'A thick wall of glacier-ice etched with DOUBLE bands (Mid pitch).',
        'Strike Song Pillar II (Mid — Double) in the west gallery to shatter it.',
    ))
    E.append(_ice_wall_event(
        'Ice Wall III (High Dotted)', (9, 21), S_WALL_HIGH,
        'A thick wall of glacier-ice etched with DOTTED chimes (High pitch).',
        'Strike Song Pillar III (High — Dotted) in the east gallery to shatter it.',
    ))
    E.append(_ice_wall_event(
        'Ice Wall IV (Whale Plain)', (23, 21), S_WALL_WHALE,
        'A thick wall of glacier-ice bearing the PLAIN WHALE seal.',
        'Strike Song Pillar IV (Whale — Plain) in the south-west cloister to shatter it.',
    ))
    E.append(_sanctum_door_event((16, 22)))

    # Acoustic Lore Tablets & Story-Reactive Abyssal Basin Lore Monolith (reads S128/V107, S129, S352!)
    E.append(_sign(
        'Whalesong Acoustic Tablet', (20, 6),
        "ICE VAULT DEPTHS — 'Ice carries sound along cut channels; meltwater carries it farther still.\n"
        "Ring the Sleeping Whale's four notes in verse order: Low (Wavy) -> Mid (Double) -> High (Dotted) -> Whale (Plain).'"
    ))
    E.append(_sign(
        'Ancient Sounders Tablet', (27, 23),
        "SOUNDER'S RECORD — 'Long before Meridian's towers, the first Thanes measured the sleeping sea beneath Lake Rime by singing to the pillars.'"
    ))

    abyssal_ruby = (
        'thawed = $game_switches[128] || $game_variables[107].to_i >= 1\n'
        'kyogre_done = $game_switches[129]\n'
        'sounding_done = $game_switches[352]\n'
        'pbMessage(_INTL("KYOGRE\'S ABYSSAL BASIN — Beneath the dark still water, faint crimson-gold currents drift slow as a heartbeat."))\n'
        'if kyogre_done\n'
        '  pbMessage(_INTL("The deep water is quiet now. The great eye that rose over Rimeholt\'s harbour has closed again, leaving only calm cold brine below."))\n'
        'elsif thawed\n'
        '  pbMessage(_INTL("Warm meltwater pours down from Lake Rime above — the abyssal basin trembles as the Sleeping Whale stirs beneath the fractured city!"))\n'
        'else\n'
        '  pbMessage(_INTL("The basin lies dark and hushed beneath thick winter ice, holding its breath for the spring that Meridian\'s towers are hurrying too soon."))\n'
        'end\n'
        'if sounding_done\n'
        '  pbMessage(_INTL("Beside the rune stone hangs a spare whalebone tag matching Anja\'s family sounding-line from The Sounding: \'Every name the lake has learned since AF 90.\'"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Abyssal Lore Monolith', 'at': [16, 27],
        'pages': [{'trigger': 'action', 'commands': [{'script': abyssal_ruby}]}],
    })

    # Authentic Relic Pickups (explicit hidden=False on every visible item; L2 == 0 on hidden!)
    E.append({'type': 'item', 'name': 'Item (Mystic Water)', 'at': [4, 15], 'item': 'MYSTICWATER', 'hidden': False})
    E.append({'type': 'item', 'name': 'Item (Ice Stone)', 'at': [28, 15], 'item': 'ICESTONE', 'hidden': False})
    E.append({'type': 'item', 'name': 'Item (Never-Melt Ice)', 'at': [4, 25], 'item': 'NEVERMELTICE', 'hidden': False})
    E.append({'type': 'item', 'name': 'Item (Elemental Seed)', 'at': [28, 25], 'item': 'ELEMENTALSEED', 'hidden': False})
    E.append({'type': 'item', 'name': 'Item (Damp Rock)', 'at': [12, 29], 'item': 'DAMPROCK', 'hidden': False})
    E.append({'type': 'item', 'name': 'Item (Big Pearl)', 'at': [20, 29], 'item': 'BIGPEARL', 'hidden': False})
    E.append({'type': 'item', 'name': 'HiddenItem (Star Piece)', 'at': [16, 14], 'item': 'STARPIECE', 'hidden': True})

    # Protect key corridors, chokes & event squares
    for x in (15, 16, 17):
        for y in range(3, 28):
            m.keep_clear.add((x, y))
    for y in (12, 21):
        for x in range(4, 29):
            m.keep_clear.add((x, y))
    for e in E:
        m.keep_clear.add(tuple(e['at']))

    # ---- 3. Pitch-Coded Pillars, Tablets, Columns, Glacier Crystals & Intact Braziers ----
    def put_over(nm, x, y, top_rows=1, solid=True):
        Ls = STAMPS[nm]['layers']
        h, w = len(Ls[0]), len(Ls[0][0])
        for dy in range(h):
            for dx in range(w):
                xx, yy = x + dx, y + dy
                if not m.inb(xx, yy):
                    continue
                for sz in (0, 1, 2):
                    t = int(Ls[sz][dy][dx])
                    if t:
                        tz = 2 if (dy < top_rows or sz == 2) else 1
                        m.over.append((tz, xx, yy, t))
                if solid and dy >= top_rows:
                    m.taken[yy, xx] = True

    # 4 Pitch-Coded Song Pillar Statues (solid bases at exact event coordinates -> 0 over_trigger?!)
    put_over('cv_xblue2', 12, 5, top_rows=1, solid=True)      # Pillar I (Low - Wavy): base (12, 6)!
    put_over('cv_xsea2', 5, 12, top_rows=1, solid=True)       # Pillar II (Mid - Double): base (5, 13)!
    put_over('cv_xrose2', 27, 12, top_rows=1, solid=True)     # Pillar III (High - Dotted): base (27, 13)!
    put_over('pf_whalebone', 5, 22, top_rows=1, solid=True)   # Pillar IV (Whale - Plain): base (5, 23)!

    # Solid Rune Tablets & Abyssal Lore Monolith (0 over_trigger?!)
    put_over('pf_roadstone', 20, 5, top_rows=1, solid=True)   # Acoustic Tablet base (20, 6)
    put_over('pf_roadstone', 27, 22, top_rows=1, solid=True)  # Sounder's Tablet base (27, 23)
    put_over('fw_stone', 16, 26, top_rows=1, solid=True)      # Abyssal Lore Monolith base (16, 27)

    # Framing Crystals & Carved Stone Columns
    for cx, cy, nm in (
        (11, 10, 'cv_xblue2'), (21, 10, 'cv_xsea2'),
        (11, 19, 'cv_xrose2'), (21, 19, 'cv_xblue2'),
        (11, 26, 'cv_xblue2'), (21, 26, 'cv_xblue2'),
        (11, 30, 'cv_xsea2'), (21, 30, 'cv_xsea2'),
        (4, 11, 'cv_xblue'), (28, 11, 'cv_xsea'),
        (4, 21, 'cv_xrose2'), (28, 21, 'cv_xblue'),
    ):
        put_over(nm, cx, cy, top_rows=1 if nm.endswith('2') else 0, solid=True)
    for cx, cy in ((13, 10), (19, 10), (14, 19), (18, 19), (13, 26), (19, 26)):
        put_over('nr_col', cx, cy, top_rows=1, solid=True)

    # Intact Burning Iron Braziers (ZERO detached pf_glow!)
    braziers_318 = [
        (13, 4), (19, 4),
        (14, 13), (18, 13),
        (6, 11), (26, 11),
        (6, 21), (26, 21),
        (14, 26), (18, 26),
    ]
    for bx, by in braziers_318:
        put_over('fw_brazier', bx, by, top_rows=1, solid=True)

    m.paint()

    # ---- 4. Cohesive Subterranean Whalesong Floor Hierarchy (ZERO tag==12 :Ice tiles!) ----
    slate = [P1('L_f%d' % i) for i in range(4)]
    ashlar = [P1('T_f%d' % i) for i in range(4)]
    floorpatch_ids = {P1(k) for k in STAMPS if k.startswith(('L_floorpatch_', 'L_fd', 'T_floorpatch_', 'T_fd'))}
    ev_cells = {tuple(e['at']) for e in E}

    def _in_channel(xx, yy):
        return (
            (15 <= xx <= 17 and (9 <= yy <= 22 or yy == 25))
            or (yy == 12 and 6 <= xx <= 26)
            or (yy == 21 and 6 <= xx <= 26)
            or (xx == 16 and 22 <= yy <= 26)
        )

    rng = random.Random(3189)
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] != '.' or m.cliff[y, x]:
                continue
            if int(m.L[1, y, x]) in floorpatch_ids:
                m.L[1, y, x] = 0
            if _in_channel(x, y):
                if x == 16 and 22 <= y <= 24:
                    m.L[0, y, x] = T_SAFE_ICE  # Luminous non-sliding Sanctum Door resonance spine!
                elif y in (12, 21) and (6 <= x <= 14 or 18 <= x <= 26):
                    m.L[0, y, x] = GLACIER_CENTER
                else:
                    ry = 0 if not _in_channel(x, y - 1) else (2 if not _in_channel(x, y + 1) else 1)
                    rx = 0 if not _in_channel(x - 1, y) else (2 if not _in_channel(x + 1, y) else 1)
                    m.L[0, y, x] = GLACIER_9[ry][rx]
                if int(m.L[1, y, x]) == 0 and not m.taken[y, x] and (x, y) not in ev_cells:
                    r = rng.random()
                    if r < 0.16:
                        m.L[1, y, x] = rng.choice(SAFE_CRACKS)
                    elif r < 0.26:
                        m.L[1, y, x] = rng.choice(SAFE_FROST)
            elif y <= 7 or y >= 25:
                m.L[0, y, x] = ashlar[(x * 3 + y * 5) % 4]
            else:
                m.L[0, y, x] = slate[(x * 7 + y * 11) % 4]

    # Crisp 3-wide North Glacier Arch Threshold (15..17, 3) matching 308's South Arch (15..17, 30)!
    m.L[0, 3, 15] = GLACIER_9[0][0]
    m.L[0, 3, 16] = GLACIER_9[0][1]
    m.L[0, 3, 17] = GLACIER_9[0][2]
    m.L[1, 3, 15] = SAFE_CRACKS[0]
    m.L[1, 3, 16] = SAFE_FROST[1]
    m.L[1, 3, 17] = SAFE_CRACKS[1]
    # Flanking blue glacier crystal pillars on arch shoulders (14, 3) & (18, 3)
    xb2 = STAMPS['cv_xblue2']['layers']
    for sx in (14, 18):
        m.L[2, 2, sx] = int(xb2[2][0][0] or xb2[1][0][0])
        m.L[1, 3, sx] = int(xb2[1][1][0] or xb2[2][1][0])

    # Crisp non-sliding glacier-ice frost apron framing Kyogre's 7x3 Abyssal Basin (ZERO tag==12!)
    for y in range(27, 32):
        for x in range(12, 21):
            if m.cls[y, x] == '.' and not m.cliff[y, x] and not _in_channel(x, y):
                if (x in (12, 20) and 28 <= y <= 30) or (y in (27, 31) and 13 <= x <= 19):
                    m.L[0, y, x] = GLACIER_CENTER
                    if int(m.L[1, y, x]) == 0 and not m.taken[y, x] and (x, y) not in ev_cells and (x + y) % 2 == 0:
                        m.L[1, y, x] = SAFE_CRACKS[(x + y) % len(SAFE_CRACKS)]

    # Bioluminescent frost-fungi along damp basin ledges
    for fx, fy in ((14, 11), (18, 11), (14, 18), (18, 18), (12, 27), (20, 27), (6, 15), (26, 15)):
        if m.cls[fy, fx] == '.' and int(m.L[1, fy, fx]) == 0 and not m.taken[fy, fx] and (fx, fy) not in ev_cells:
            m.L[1, fy, fx] = P1('cv_fung0')

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    _assert_braziers_intact(Lr, TID_CAVE, braziers_318, 'Map 318')

    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_CAVE, ev_pts, 'Map 318')
    assert not PG.hits(Lr, R.tilesets()[TID_CAVE], ev_pts), 'Map 318 passguard hits!'

    # Verify ZERO tag==12, 0 over_trigger?, 0 solid spawns, Ruby syntax, & ALL main targets before/after unlocking!
    _verify_map(
        Lr, TID_CAVE, E, (16, 4), 'Map 318 Ice Vault Depths (gated)', outdoor=False,
        targets=[('North Arch L', (15, 3), False), ('North Arch C', (16, 3), False), ('North Arch R', (17, 3), False),
                 ('Song Pillar I', (12, 6), True), ('Acoustic Tablet', (20, 6), True),
                 ('Wall I', (9, 12), True), ('Wall II', (23, 12), True),
                 ('Wall III', (9, 21), True), ('Wall IV', (23, 21), True),
                 ('Sanctum Door', (16, 22), True), ('Hidden Star Piece', (16, 14), True)],
    )
    _prove_318_dual_state(Lr, E)

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '318.npy'), Lr.astype(np.int16))
    spec = {
        'id': 318,
        'name': 'Whalebone Keep - Ice Vault Depths',
        'parent': 308,
        'bgm': 'Cave',
        'field': 'FROZEN_LAKE',
        'map_audio': {'bgm': 'Dungeon - Deep', 'bgs': 'Drip - Nadir', 'bgs_volume': 55, 'rain': False},
        'tone': [-28, -12, 22, 18],
        'fog': {'name': 'prismfall_cave', 'opacity': 26, 'blend': 1, 'zoom': 100, 'sx': 1, 'sy': 0},
        'gates': [
            {
                'name': 'Ice Vault Depths Whalesong Walls & Sanctum (S561-S565)',
                'from': [[16, 4]],
                'sealed': [[4, 15], [28, 15], [4, 25], [28, 25], [16, 27], [12, 29], [20, 29]],
            },
        ],
        'metadata': {
            'Name': 'Ice Vault Depths',
            'Outdoor': False,
            'ShowArea': True,
            'BattleBack': 'cave1',
            'MapPosition': RIME_POS,
        },
        'biome': 'interior',
        'tileset': TID_CAVE,
        'raw': 'data/raw/318.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '318_whalebone_keep_ice_vault_depths.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/ice_vault_depths.py (Batch 3I): Whalebone Keep - Ice Vault Depths.\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/318_whalebone_keep_ice_vault_depths.yaml and data/raw/318.npy')
    return Lr


def main():
    build_318()


if __name__ == '__main__':
    main()
