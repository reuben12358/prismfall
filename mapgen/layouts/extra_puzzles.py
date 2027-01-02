#!/usr/bin/env python3
"""layouts/extra_puzzles.py — The Six Complex Optional Puzzle Rooms (Maps 940..945).

Implements all six proved rooms from design/PUZZLES_EXTRA.md and mapgen/puzzles/extra.py
(Reborn / Rejuvenation / Unbound mechanics, zero soft-locks, in-room Reset + Reset Puzzle support):

  - Map 940: X6 The Lift Shafts    (Act I,   Lumen Spire Service Shaft,     off 185, Reward: Scope Lens)
  - Map 941: X3 The Shelf Ledger   (Act II,  Elector's Palace Archive,      off 207, Reward: Ability Capsule)
  - Map 942: X2 The Seven Crystals (Act II,  Wormwood Crystal Hollow,       off 634, Reward: 4 Mints)
  - Map 943: X1 The Twin Stones    (Act III, Rootdeep Chained Chamber,      off 680, Reward: Scope Lens)
  - Map 944: X4 The Cracked Glyph  (Act IV,  Darkglass Glyph Gallery,       off 785, Reward: Eviolite)
  - Map 945: X5 The Sliding Mural  (Act V,   Gloamwood Verge Shrine,        off 841, Reward: Life Orb)

Each room keeps the exact walls, pieces, plates, levers, crystals, lifts, panels, and doors from
mapgen/puzzles/extra.py so Claude can register them in Puzzles 002 (Reset Puzzle) and built-map proofs.

Usage:
    /opt/pyenv/shims/python3 -I mapgen/layouts/extra_puzzles.py
    /opt/pyenv/shims/python3 -I mapgen/build.py 940 941 942 943 944 945 --no-preview
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAY_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, LAY_DIR)

from cavekit import Cave, FLOOR, TER
import rcompose as RC
from interiorkit import TF
import act1_upper_interiors as UI
from reboot_new_maps import (
    TID34, TID57, write_spec_and_raw,
)


def _ev(name, at, sprite, d, ruby, through=False, trigger='action'):
    pg = {'trigger': trigger, 'move': 'fixed', 'commands': [{'script': ruby}]}
    if sprite:
        pg['graphic'] = {'sprite': sprite, 'dir': d}
    if through:
        pg['through'] = True
    return {'type': 'event', 'name': name, 'at': list(at), 'pages': [pg]}


def _sign(name, at, text):
    if isinstance(text, (list, tuple)):
        return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'commands': list(text)}
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _interior_room(W, H, floor_mask, wall_style='stone', floor_style='slate', wall_rows=2):
    L = np.zeros((3, H, W), dtype=np.int32)
    UI._seam_ts34(L, floor_mask, wall_style=wall_style, floor_style=floor_style, wall_rows=wall_rows)
    return L


def _cave_grid_room(W, H, floor_mask, seed):
    m = Cave(W, H, 'L', seed=seed, pool='Sea Cave')
    for y in range(H):
        for x in range(W):
            if floor_mask[y, x]:
                m.cls[y, x] = '.'
                m.ht[y, x] = FLOOR
    m.plan_cliffs(rows=2)
    m.paint()
    return RC.resolve(m.L, TID57).astype(np.int32)


# ==============================================================================
# MAP 940: X6 — THE LIFT SHAFTS (Act I, Lumen Spire Service Shaft, Reward: Scope Lens)
# 4 Floors (0..3), 4 Lifts (a:0-1, b:1-2, c:2-3, d:0-3), 4 Bulbs:
#   Floor 0: c,d   Floor 1: b,c   Floor 2: a,d   Floor 3: a,b
# Start: Floor 0; a=up(1), b=down(1), c=up(3), d=up(3).
# Exit on Floor 3 beyond Lift c's top door (opens only while c waits at Floor 3!).
# ==============================================================================
def build_940():
    W, H = 21, 26
    floor = np.zeros((H, W), dtype=bool)
    # Four stacked floor galleries (each y_top..y_bot, x=3..17)
    floor_y = {3: (4, 6), 2: (9, 11), 1: (14, 16), 0: (19, 22)}
    for _f, (y0, y1) in floor_y.items():
        floor[y0:y1 + 1, 3:18] = True
    # Reward alcove on Floor 3 north of Lift c's top door
    floor[3:5, 11:14] = True
    # South exit throat on Floor 0
    floor[22:25, 9:12] = True

    L = _interior_room(W, H, floor, wall_style='steel', floor_style='slate')

    # State stored in ($PokemonGlobal.pf_puzzle ||= {})[:x6] = [true, false, true, true] (a,b,c,d at upper stop?)
    init_rb = 'st = ($PokemonGlobal.pf_puzzle ||= {}); up = (st[:x6] ||= [true, false, true, true])'
    status_rb = (
        init_rb + '\n'
        'lbl = ["A(0-1):" + (up[0] ? "F1" : "F0"), "B(1-2):" + (up[1] ? "F2" : "F1"), '
        '"C(2-3):" + (up[2] ? "F3" : "F2"), "D(0-3):" + (up[3] ? "F3" : "F0")].join("  ")\n'
    )

    # Coordinates of lifts & bulbs on each floor
    # Columns: Lift A x=5, Lift B x=8, Lift C x=12, Lift D x=15, Bulb x=17
    lift_x = {'a': 5, 'b': 8, 'c': 12, 'd': 15}
    lift_stops = {'a': (0, 1), 'b': (1, 2), 'c': (2, 3), 'd': (0, 3)}
    lift_idx = {'a': 0, 'b': 1, 'c': 2, 'd': 3}
    bulbs = {0: ('c', 'd'), 1: ('b', 'c'), 2: ('a', 'd'), 3: ('a', 'b')}
    land_y = {0: 21, 1: 16, 2: 11, 3: 6}
    ev_y = {0: 19, 1: 14, 2: 9, 3: 4}

    events = [
        {'type': 'warp', 'name': 'Exit to Lumen Spire', 'at': [10, 24],
         'to': {'map': 185, 'x': 20, 'y': 9, 'dir': 'down'}, 'se': 'Door exit'},
        _sign('Lift Shafts Plaque', (9, 22),
              [
                  "SERVICE SHAFT X6: Four lifts: A(F0-F1), B(F1-F2), C(F2-F3), D(F0-F3).",
                  "Each floor's Relay Bulb sends two lifts to their opposite stops.",
                  "Reach Floor 3 with Lift C waiting at Floor 3 to unlock the Vault!",
              ]),
        _ev('Shaft Reset Terminal', (4, 22), 'Object boulder', 'down',
            'st = ($PokemonGlobal.pf_puzzle ||= {}); st[:x6] = [true, false, true, true]\n'
            'pbSEPlay("PC close", 80, 100) rescue nil\n'
            'pbMessage(_INTL("All four lifts reset to start: A=F1, B=F1, C=F3, D=F3."))'),
    ]

    for f in (0, 1, 2, 3):
        b1, b2 = bulbs[f]
        i1, i2 = lift_idx[b1], lift_idx[b2]
        bulb_rb = (
            init_rb + '\n'
            f'up[{i1}] = !up[{i1}]; up[{i2}] = !up[{i2}]\n'
            'pbSEPlay("Anim/Switch", 85, 110) rescue nil\n'
            + status_rb +
            f'pbMessage(_INTL("Floor {f} Bulb pulsed: Lifts {b1.upper()} & {b2.upper()} moved!\\n{{1}}", lbl))'
        )
        events.append(_ev(f'Relay Bulb F{f} ({b1.upper()}+{b2.upper()})', (17, ev_y[f] + 1), 'Object ball', 'down', bulb_rb))

        for name, (lo, hi) in lift_stops.items():
            if f not in (lo, hi):
                continue
            idx = lift_idx[name]
            other = hi if f == lo else lo
            want_up = (f == hi)
            ride_rb = (
                init_rb + '\n'
                f'if up[{idx}] == {"true" if want_up else "false"}\n'
                f'  up[{idx}] = !up[{idx}]\n'
                '  pbSEPlay("Door enter", 85, 100) rescue nil\n'
                '  pbFadeOutIn do\n'
                f'    $game_player.moveto({lift_x[name]}, {land_y[other]})\n'
                '    $game_player.turn_down\n'
                '  end\n'
                + status_rb +
                f'  pbMessage(_INTL("Lift {name.upper()} arrives on Floor {other}.\\n{{1}}", lbl))\n'
                'else\n'
                + status_rb +
                f'  pbMessage(_INTL("Lift {name.upper()} waits on Floor {other}. Pulse a Bulb to call it.\\n{{1}}", lbl))\n'
                'end'
            )
            events.append(_ev(f'Lift {name.upper()} (F{f} to F{other})', (lift_x[name], ev_y[f]), 'Object rock', 'down', ride_rb))

    # Floor 3 Reward Chest behind Lift C's top door (requires Lift C at Floor 3 -> up[2] == true)
    reward_rb = (
        init_rb + '\n'
        'if pfm?(:x6_lift_shafts_done)\n'
        '  pbMessage(_INTL("The service lockbox is empty. You already claimed the Scope Lens."))\n'
        'elsif up[2]\n'
        '  pbSEPlay("Mining found all", 90, 105) rescue nil\n'
        '  pbMessage(_INTL("Lift C holds steady at Floor 3! The top safety interlock releases."))\n'
        '  pbReceiveItem(:SCOPELENS)\n'
        '  pfm_set(:x6_lift_shafts_done)\n'
        'else\n'
        '  pbMessage(_INTL("The Floor 3 vault interlock is red! Lift C must be waiting at Floor 3 to open it."))\n'
        'end'
    )
    events.append(_ev('X6 Vault Lockbox (Scope Lens)', (12, 3), 'Object ball', 'down', reward_rb))

    head = {
        '_file': '940_x6_lift_shafts.yaml',
        'id': 940,
        'name': 'Lumen Spire - Service Shafts',
        'parent': 185,
        'bgm': 'Dungeon - Deep',
        'map_audio': {'bgm': 'Dungeon - Deep', 'bgs': ''},
        'metadata': {'Name': 'Service Shafts', 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'indoor1', 'SnapEdges': True},
        'biome': 'interior',
    }
    # Verify each of the 4 stacked lift floors independently (connected by lift moveto!)
    from reboot_new_maps import fix_autotiles_single_layer, verify_4bit_bfs, SPEC_DIR, RAW_DIR
    import passguard as PG, render as R, yaml
    fix_autotiles_single_layer(L)
    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')]
    PG.guard(L, TID34, ev_pts, 'map 940')
    for f, (y0, y1) in floor_y.items():
        y_lo = y0 - 1 if f == 3 else y0
        y_hi = 24 if f == 0 else y1
        f_targets = [(e['name'], tuple(e['at']), True) for e in events if y_lo <= e['at'][1] <= y_hi]
        verify_4bit_bfs(L, TID34, events, (10, land_y[f]), f_targets, f'Map 940 Floor {f}', allow_void_l0=True)
    np.save(os.path.join(RAW_DIR, '940.npy'), L.astype(np.int32))
    spec = {k: v for k, v in head.items() if k != '_file'}
    spec['tileset'] = TID34
    spec['events'] = events
    spec['raw'] = 'data/raw/940.npy'
    with open(os.path.join(SPEC_DIR, head['_file']), 'w', encoding='utf-8') as f:
        f.write('# 940: X6 The Lift Shafts (Optional Puzzle, Act I, Reward: Scope Lens)\n')
        yaml.safe_dump(spec, f, sort_keys=False, allow_unicode=True, width=120)
    print(f'Wrote 940 {head["name"]:<38} {W}x{H} ts={TID34} events={len(events)}')
    return L


# ==============================================================================
# MAP 941: X3 — THE SHELF LEDGER (Act II, Elector's Palace Archive, Reward: Ability Capsule)
# 5 shelves (1..5, start [2,1,2,1,1], open at 3) and 5 reversible levers:
#   a(hall): 1,2,4   b(hall): 2,4   c(aisle 2): 3,5   d(aisle 3): 2   e(aisle 2): 4,5
# ==============================================================================
def build_941():
    W, H = 23, 19
    floor = np.zeros((H, W), dtype=bool)
    # Main archive hall (y=12..16, x=3..19) + exit throat (x=10..12, y=16..18)
    floor[12:17, 3:20] = True
    floor[16:18, 10:13] = True
    # Five vertical book-aisles (1..5 at x=4, 7, 10, 13, 16; y=6..12) + North Ledger Gallery (y=3..5, x=4..18)
    aisle_x = [4, 7, 10, 13, 16]
    for ax in aisle_x:
        floor[5:13, ax:ax + 2] = True
    floor[3:6, 4:18] = True

    L = _interior_room(W, H, floor, wall_style='wood', floor_style='wood')

    init_rb = (
        'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
        's = (st[:x3] ||= { :h => [2, 1, 2, 1, 1], :d => [false, false, false, false, false] })\n'
    )
    sync_rb = (
        '$game_map.events.each do |eid, ev|\n'
        '  if ev.name.to_s =~ /^Shelf Gate (\\d)/\n'
        '    idx = $1.to_i - 1\n'
        '    $game_self_switches[[941, eid, "A"]] = (s[:h][idx] >= 3)\n'
        '  elsif ev.name.to_s == "Ledger Vault Door"\n'
        '    $game_self_switches[[941, eid, "A"]] = s[:h].all? { |x| x >= 3 }\n'
        '  end\n'
        'end\n'
        '$game_map.need_refresh = true\n'
    )

    events = [
        {'type': 'warp', 'name': 'Exit to Mural Gallery', 'at': [11, 17],
         'to': {'map': 207, 'x': 12, 'y': 9, 'dir': 'down'}, 'se': 'Door exit'},
        _sign('Archive Ledger Plaque', (14, 15),
              [
                  "THE SHELF LEDGER (X3): Turn a wheel on (+1) or back (-1) to move its shelves.",
                  "A shelf at height 3 opens its aisle. Open all five aisles to unlock the Ledger Vault!",
              ]),
        _ev('Archive Librarian (Reset)', (18, 15), 'NPC 18', 'left',
            'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
            's = st[:x3] = { :h => [2, 1, 2, 1, 1], :d => [false, false, false, false, false] }\n'
            + sync_rb +
            'pbSEPlay("PC close", 80, 100) rescue nil\n'
            'pbMessage(_INTL("Librarian: Every wheel is back where it was, and shelves reset to [2, 1, 2, 1, 1]."))'),
    ]

    # Shelf Gate blockers at both ends of each aisle (south y=11, north y=6) — Page 1 self A = through when shelf height == 3!
    for i, ax in enumerate(aisle_x, 1):
        for dx in (0, 1):
            for suf, gy in (('', 11), ('n', 6)):
                events.append({
                    'type': 'event',
                    'name': f'Shelf Gate {i}_{suf}{dx}',
                    'at': [ax + dx, gy],
                    'pages': [
                        {'graphic': {'sprite': 'pf_shelf_truck', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': init_rb + f'pbMessage(_INTL("Shelf {i} blocks Aisle {i} (height {{1}}/3, needs 3).", s[:h][{i - 1}]))'}]},
                        {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'commands': []},
                    ],
                })

    # Five reversible levers: (idx, key, pos, shelves_0idx, label)
    lever_defs = [
        (0, 'A', (5, 14),  [0, 1, 3], 'Shelves 1, 2, 4'),
        (1, 'B', (8, 14),  [1, 3],    'Shelves 2, 4'),
        (2, 'C', (7, 8),   [2, 4],    'Shelves 3, 5 (Aisle 2)'),
        (3, 'D', (10, 8),  [1],       'Shelf 2 (Aisle 3)'),
        (4, 'E', (8, 7),   [3, 4],    'Shelves 4, 5 (Aisle 2)'),
    ]
    for idx, key, pos, targets, label in lever_defs:
        t_str = '[' + ','.join(str(x) for x in targets) + ']'
        lev_rb = (
            init_rb +
            f'down = s[:d][{idx}]\n'
            'delta = down ? -1 : 1\n'
            f'ts = {t_str}\n'
            'if ts.any? { |k| s[:h][k] + delta < 0 || s[:h][k] + delta > 3 }\n'
            '  pbSEPlay("Player bump", 80, 80) rescue nil\n'
            f'  pbMessage(_INTL("Wheel {key} jams: a shelf is at its limit! Heights: {{1}}", s[:h].inspect))\n'
            'else\n'
            '  ts.each { |k| s[:h][k] += delta }\n'
            f'  s[:d][{idx}] = !down\n'
            '  pbSEPlay("Anim/Switch", 85, down ? 90 : 115) rescue nil\n'
            + sync_rb +
            f'  pbMessage(_INTL("Wheel {key} {{1}}! Shelves: {{2}}", down ? "turned BACK (-1)" : "turned ON (+1)", s[:h].inspect))\n'
            '  pbMessage(_INTL("All five aisles stand open! The Ledger Vault in the north gallery is unlocked!")) if s[:h].all? { |x| x >= 3 }\n'
            'end'
        )
        events.append(_ev(f'Lever {key}', pos, 'pf_shelf_wheel', 'down', lev_rb))

    # North Ledger Vault Chest (Ability Capsule)
    vault_rb = (
        init_rb +
        'if pfm?(:x3_shelf_ledger_done)\n'
        '  pbMessage(_INTL("The Ledger Vault is empty. You already claimed the Ability Capsule."))\n'
        'elsif s[:h].all? { |x| x >= 3 }\n'
        '  pbSEPlay("Mining found all", 90, 105) rescue nil\n'
        '  pbMessage(_INTL("All five shelves stand clear! The brass Ledger Vault opens."))\n'
        '  pbReceiveItem(:ABILITYCAPSULE)\n'
        '  pfm_set(:x3_shelf_ledger_done)\n'
        'else\n'
        '  pbMessage(_INTL("Vault stays sealed until all five shelves hit height 3. Now: {1}", s[:h].inspect))\n'
        'end'
    )
    events.append(_ev('X3 Ledger Vault (Ability Capsule)', (11, 3), 'Object ball', 'down', vault_rb))

    head = {
        '_file': '941_x3_shelf_ledger.yaml',
        'id': 941,
        'name': "Elector's Palace - Shelf Archive",
        'parent': 207,
        'bgm': 'Dungeon - Ruins',
        'map_audio': {'bgm': 'Dungeon - Ruins', 'bgs': ''},
        'metadata': {'Name': 'Shelf Archive', 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'indoor1', 'SnapEdges': True},
        'biome': 'interior',
    }
    return write_spec_and_raw(
        L, 941, TID34, head, events,
        '# 941: X3 The Shelf Ledger (Optional Puzzle, Act II, Reward: Ability Capsule)\n',
        start=(11, 16), allow_void_l0=True,
        extra_targets=[('Lever A', (5, 14), True), ('Lever B', (8, 14), True), ('Librarian', (18, 15), True)],
        ignore_events=[f'Shelf Gate {i}_{suf}{dx}' for i in range(1, 6) for suf in ('', 'n') for dx in (0, 1)],
    )


# ==============================================================================
# MAP 942: X2 — THE SEVEN CRYSTALS (Act II, Wormwood Crystal Hollow, Reward: 4 Mints)
# Start: (1,0,0,0,2,1,2) [0=Red, 1=Green, 2=Blue]
# Chains: 1:(2,4), 2:(1,3), 3:(2,6), 4:(1,5,7), 5:(4), 6:(3,7), 7:(4,6)
# Gate g1 (Crystals 6,7) opens while C4 == Blue(2); Gate g2 (Crystal 5) opens while C2 == Green(1).
# ==============================================================================
def build_942():
    W, H = 23, 21
    floor = np.zeros((H, W), dtype=bool)
    # Main Crystal Chamber (x=4..18, y=10..17) + Exit throat (x=10..12, y=17..19)
    floor[10:18, 4:19] = True
    floor[17:20, 10:13] = True
    # West alcove behind Gate g2 (Crystal 5): x=4..7, y=5..8 + gate throat ONLY at (5..6, 9)
    floor[5:9, 4:8] = True
    floor[9, 5:7] = True
    # East alcove behind Gate g1 (Crystals 6 & 7): x=15..18, y=5..8 + gate throat ONLY at (15..16, 9)
    floor[5:9, 15:19] = True
    floor[9, 15:17] = True
    # North Reward Sanctuary: x=9..13, y=3..8 + 2-tile walkable cave throat ONLY at (10..11, 9)
    floor[3:9, 9:14] = True
    floor[9, 10:12] = True

    L = _cave_grid_room(W, H, floor, seed=942)

    init_rb = 'st = ($PokemonGlobal.pf_puzzle ||= {}); c = (st[:x2] ||= [1, 0, 0, 0, 2, 1, 2])\n'
    sync_rb = (
        '$game_map.events.each do |eid, ev|\n'
        '  nm = ev.name.to_s\n'
        '  $game_self_switches[[942, eid, "A"]] = (c[3] == 2) if nm.start_with?("Blue Gate g1")\n'
        '  $game_self_switches[[942, eid, "A"]] = (c[1] == 1) if nm.start_with?("Green Gate g2")\n'
        '  $game_self_switches[[942, eid, "A"]] = (c.uniq.length == 1) if nm.start_with?("Crystal Seal")\n'
        'end\n'
        '$game_map.need_refresh = true\n'
    )
    chains = {1: (2, 4), 2: (1, 3), 3: (2, 6), 4: (1, 5, 7), 5: (4,), 6: (3, 7), 7: (4, 6)}
    c_pos = {1: (7, 14), 2: (11, 14), 3: (15, 14), 4: (11, 11), 5: (5, 6), 6: (17, 6), 7: (15, 6)}

    events = [
        {'type': 'warp', 'name': 'Exit to Wormwood Lea', 'at': [11, 19],
         'to': {'map': 634, 'x': 58, 'y': 16, 'dir': 'down'}, 'se': 'Door exit'},
        _sign('Crystal Hollow Plaque', (9, 17),
              [
                  "THE SEVEN CRYSTALS (X2): Touching a crystal shifts it and its neighbors (R->G->B->R).",
                  "Green Gate g2 opens while Crystal 2 is GREEN; Blue Gate g1 while Crystal 4 is BLUE.",
                  "Match all seven crystals to one color to open the north sanctuary!",
              ]),
        _ev('Crystal Reset Plinth', (13, 17), 'Object rock', 'down',
            'st = ($PokemonGlobal.pf_puzzle ||= {}); c = st[:x2] = [1, 0, 0, 0, 2, 1, 2]\n'
            + sync_rb +
            'pbSEPlay("Anim/HealBell", 80, 95) rescue nil\n'
            'pbMessage(_INTL("All seven crystals reset: 1:G 2:R 3:R 4:R 5:B 6:G 7:B."))'),
    ]

    # Color gates g2 (west, needs C2==Green) and g1 (east, needs C4==Blue) and Center Seal (all 7 same)
    for gx in (5, 6):
        events.append({
            'type': 'event', 'name': f'Green Gate g2_{gx}', 'at': [gx, 9],
            'pages': [
                {'graphic': {'sprite': 'Object boulder', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': [{'script': init_rb + 'pbMessage(_INTL("Green Gate g2 glows emerald. It opens only while Crystal 2 is GREEN!"))'}]},
                {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'commands': []},
            ],
        })
    for gx in (15, 16):
        events.append({
            'type': 'event', 'name': f'Blue Gate g1_{gx}', 'at': [gx, 9],
            'pages': [
                {'graphic': {'sprite': 'Object boulder', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': [{'script': init_rb + 'pbMessage(_INTL("Blue Gate g1 glows sapphire. It opens only while Crystal 4 is BLUE!"))'}]},
                {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'commands': []},
            ],
        })
    for sx_seal in (10, 11):
        events.append({
            'type': 'event', 'name': f'Crystal Seal_{sx_seal}', 'at': [sx_seal, 9],
            'pages': [
                {'graphic': {'sprite': 'Object boulder', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': [{'script': init_rb + 'pbMessage(_INTL("The Prismatic Seal holds until all seven crystals shine the exact same color!"))'}]},
                {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'commands': []},
            ],
        })

    for k in range(1, 8):
        ch_list = [k] + list(chains[k])
        ch_str = '[' + ','.join(str(x - 1) for x in ch_list) + ']'
        ch_lbl = ', '.join(str(x) for x in chains[k])
        cr_rb = (
            init_rb +
            f'{ch_str}.each {{ |idx| c[idx] = (c[idx] + 1) % 3 }}\n'
            'pbSEPlay("Anim/HealBell", 85, 100 + c[0] * 10) rescue nil\n'
            + sync_rb +
            'cols = ["Red", "Green", "Blue"]\n'
            'line = (0..6).map { |i| "#{i+1}:#{cols[c[i]][0]}" }.join("  ")\n'
            f'pbMessage(_INTL("Crystal {k} chimed (chained to {ch_lbl})!\\n{{1}}", line))\n'
            'pbMessage(_INTL("All seven crystals resonate in one color! The north Prismatic Seal shatters open!")) if c.uniq.length == 1'
        )
        events.append(_ev(f'Crystal {k}', c_pos[k], 'Object ball', 'down', cr_rb))

    reward_rb = (
        init_rb +
        'if pfm?(:x2_seven_crystals_done)\n'
        '  pbMessage(_INTL("The crystal chest is empty. You already claimed the four Nature Mints."))\n'
        'elsif c.uniq.length == 1\n'
        '  pbSEPlay("Mining found all", 90, 105) rescue nil\n'
        '  pbReceiveItem(:ADAMANTMINT); pbReceiveItem(:MODESTMINT); pbReceiveItem(:JOLLYMINT); pbReceiveItem(:TIMIDMINT)\n'
        '  pfm_set(:x2_seven_crystals_done)\n'
        'else\n'
        '  pbMessage(_INTL("Match all seven crystals to open this chest."))\n'
        'end'
    )
    events.append(_ev('X2 Crystal Chest (4 Mints)', (11, 4), 'Object ball', 'down', reward_rb))

    head = {
        '_file': '942_x2_seven_crystals.yaml',
        'id': 942,
        'name': 'Wormwood - Crystal Hollow',
        'parent': 634,
        'bgm': 'Dungeon - Cave',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': ''},
        'field': 'CRYSTAL_CAVERN',
        'metadata': {'Name': 'Crystal Hollow', 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'cave', 'SnapEdges': True},
        'biome': 'cave',
    }
    return write_spec_and_raw(
        L, 942, TID57, head, events,
        '# 942: X2 The Seven Crystals (Optional Puzzle, Act II, Reward: 4 Mints)\n',
        start=(11, 18),
        extra_targets=[('Crystal 1', (7, 14), True), ('Crystal 2', (11, 14), True), ('Crystal 4', (11, 11), True)],
        ignore_events=['Green Gate g2_5', 'Green Gate g2_6', 'Blue Gate g1_15', 'Blue Gate g1_16', 'Crystal Seal_10', 'Crystal Seal_11'],
    )


# ==============================================================================
# MAP 943: X1 — THE TWIN STONES (Act III, Rootdeep Chained Chamber, Reward: Eviolite)
# EXACT 9x9 proved grid X1_ROWS from mapgen/puzzles/extra.py centered at ox=5, oy=5!
# ==============================================================================
def build_943():
    X1_ROWS = [
        '#####G###',
        '#####D###',
        '###.B.#.#',
        '#.P.#...#',
        '#..#....#',
        '##.P....#',
        '#...#.L.#',
        '#....A..#',
        '###E#####',
    ]
    W, H = 19, 19
    ox, oy = 5, 5
    floor = np.zeros((H, W), dtype=bool)
    pos = {}
    plates = []
    for r, row in enumerate(X1_ROWS):
        for c, ch in enumerate(row):
            if ch != '#':
                floor[oy + r, ox + c] = True
                if ch == 'P':
                    plates.append((ox + c, oy + r))
                elif ch in ('A', 'B', 'L', 'D', 'E', 'G'):
                    pos[ch] = (ox + c, oy + r)
    # South entrance vestibule below E (ox+3, oy+8 -> y=13..16)
    ex, ey = pos['E']
    floor[ey:ey + 4, ex - 1:ex + 2] = True

    L = _interior_room(W, H, floor, wall_style='stone', floor_style='slate', wall_rows=1)

    # Walkable grid cells list for exact TwinModel push validation in Ruby!
    valid_cells = sorted((ox + c, oy + r) for r, row in enumerate(X1_ROWS) for c, ch in enumerate(row) if ch != '#' and ch != 'D' and ch != 'G')
    cells_rb = '[' + ','.join(f'[{x},{y}]' for x, y in valid_cells) + ']'
    plates_rb = '[' + ','.join(f'[{x},{y}]' for x, y in plates) + ']'
    a0, b0, l0 = pos['A'], pos['B'], pos['L']

    push_helper = (
        f'valid = {cells_rb}\n'
        f'plates = {plates_rb}\n'
        'ea = $game_map.events.values.find { |e| e.name == "Chained Stone A" }\n'
        'eb = $game_map.events.values.find { |e| e.name == "Chained Stone B" }\n'
        'el = $game_map.events.values.find { |e| e.name == "Loose Stone L" }\n'
        'dx, dy = {2 => [0,1], 4 => [-1,0], 6 => [1,0], 8 => [0,-1]}[$game_player.direction] || [0,0]\n'
    )

    def _stone_rb(which):
        # which in ('A', 'B', 'L')
        var = {'A': 'ea', 'B': 'eb', 'L': 'el'}[which]
        twin = {'A': 'eb', 'B': 'ea', 'L': None}[which]
        other_list = [v for k, v in (('A', 'ea'), ('B', 'eb'), ('L', 'el')) if k != which]
        rb = (
            push_helper +
            f's = {var}; nx = s.x + dx; ny = s.y + dy\n'
            f'occ = [{", ".join(f"[{o}.x, {o}.y]" for o in other_list)}]\n'
            'if valid.include?([nx, ny]) && !occ.include?([nx, ny])\n'
            '  old_s = [s.x, s.y]; s.moveto(nx, ny)\n'
            '  pbSEPlay("Strength push", 80, 100) rescue nil\n'
        )
        if twin:
            rb += (
                f'  tw = {twin}; tx = tw.x + dx; ty = tw.y + dy\n'
                '  occ2 = [[s.x, s.y], [el.x, el.y], [$game_player.x, $game_player.y], old_s]\n'
                '  tw.moveto(tx, ty) if valid.include?([tx, ty]) && !occ2.include?([tx, ty])\n'
            )
        rb += (
            '  done = plates.include?([ea.x, ea.y]) && plates.include?([eb.x, eb.y])\n'
            '  gd = $game_map.events.values.find { |e| e.name == "Chained Chamber Gate" }\n'
            '  $game_self_switches[[943, gd.id, "A"]] = done if gd\n'
            '  $game_map.need_refresh = true\n'
            '  if done\n'
            '    pbSEPlay("Mining reveal full", 90, 100) rescue nil\n'
            '    pbMessage(_INTL("Both chained stones lock onto the plates! The north gate lowers!"))\n'
            '  end\n'
            'else\n'
            '  pbSEPlay("Player bump", 75, 80) rescue nil\n'
            'end'
        )
        return rb

    reset_rb = (
        f'[["Chained Stone A", {a0[0]}, {a0[1]}], ["Chained Stone B", {b0[0]}, {b0[1]}], ["Loose Stone L", {l0[0]}, {l0[1]}]].each do |nm, hx, hy|\n'
        '  ev = $game_map.events.values.find { |e| e.name == nm }; ev.moveto(hx, hy) if ev\n'
        'end\n'
        'gd = $game_map.events.values.find { |e| e.name == "Chained Chamber Gate" }\n'
        '$game_self_switches[[943, gd.id, "A"]] = false if gd\n'
        '$game_map.need_refresh = true\n'
        'pbSEPlay("Anim/HealBell", 80, 95) rescue nil\n'
        'pbMessage(_INTL("All three stones return to their carved starting marks."))'
    )

    events = [
        {'type': 'warp', 'name': 'Exit to Rootdeep', 'at': [ex, ey + 3],
         'to': {'map': 680, 'x': 51, 'y': 32, 'dir': 'down'}, 'se': 'Door exit'},
        _sign('Twin Stones Inscription', (ex - 1, ey + 2),
              [
                  "THE TWIN STONES (X1): 'What is bound moves as one, until the world holds one back.'",
                  "Push Chained Stones A & B onto the two plates to lower the gate. Stone L moves alone.",
              ]),
        _ev('Twin Stones Reset Rune', (ex + 1, ey + 2), 'Object rock', 'down', reset_rb),
        _ev('Chained Stone A', a0, 'Object boulder', 'down', _stone_rb('A')),
        _ev('Chained Stone B', b0, 'Object boulder', 'down', _stone_rb('B')),
        _ev('Loose Stone L', l0, 'Object rock', 'down', _stone_rb('L')),
        {
            'type': 'event', 'name': 'Chained Chamber Gate', 'at': list(pos['D']),
            'pages': [
                {'graphic': {'sprite': 'Object boulder', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': [{'script': 'pbMessage(_INTL("The stone gate holds until BOTH Chained Stones A and B rest on the two floor plates."))'}]},
                {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'commands': []},
            ],
        },
        _ev('X1 Chamber Chest (Eviolite)', pos['G'], 'Object ball', 'down',
            'if pfm?(:x1_twin_stones_done)\n'
            '  pbMessage(_INTL("The ancient alcove is empty. You already claimed the Eviolite."))\n'
            'else\n'
            '  pbSEPlay("Mining found all", 90, 105) rescue nil\n'
            '  pbReceiveItem(:EVIOLITE)\n'
            '  pfm_set(:x1_twin_stones_done)\n'
            'end'),
    ]
    for i, pp in enumerate(plates, 1):
        events.append(_ev(f'Twin Plate {i}', pp, None, 'down', '', through=True, trigger='touch'))

    head = {
        '_file': '943_x1_twin_stones.yaml',
        'id': 943,
        'name': 'Rootdeep - Chained Chamber',
        'parent': 680,
        'bgm': 'Dungeon - Ruins',
        'map_audio': {'bgm': 'Dungeon - Ruins', 'bgs': ''},
        'field': 'CAVE',
        'metadata': {'Name': 'Chained Chamber', 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'cave', 'SnapEdges': True},
        'biome': 'cave',
    }
    return write_spec_and_raw(
        L, 943, TID34, head, events,
        '# 943: X1 The Twin Stones (Optional Puzzle, Act III, Exact 9x9 Proved Grid, Reward: Eviolite)\n',
        start=(ex, ey + 1), allow_void_l0=True,
        extra_targets=[('Stone A', a0, True), ('Stone L', l0, True)],
        ignore_events=['Chained Stone A', 'Chained Stone B', 'Loose Stone L', 'Chained Chamber Gate'],
    )


# ==============================================================================
# MAP 944: X4 — THE CRACKED GLYPH (Act IV, Darkglass Glyph Gallery, Reward: Leftovers)
# EXACT 9x7 proved grid X4_ROWS from mapgen/puzzles/extra.py centered at ox=5, oy=5!
# 29 cracked tiles (c), 2 stone tiles (o), 1 unique 32-step Hamiltonian walk!
# ==============================================================================
def build_944():
    X4_ROWS = [
        '#########',
        '#occcccc#',
        '##c#cccc#',
        '##ccc#co#',
        '#ccccccc#',
        '#ccccccc#',
        '#S#####E#',
    ]
    W, H = 19, 17
    ox, oy = 5, 5
    floor = np.zeros((H, W), dtype=bool)
    cracked = []
    start_pos = seal_pos = None
    for r, row in enumerate(X4_ROWS):
        for c, ch in enumerate(row):
            if ch != '#':
                floor[oy + r, ox + c] = True
                if ch == 'c':
                    cracked.append((ox + c, oy + r))
                elif ch == 'E':
                    start_pos = (ox + c, oy + r)
                elif ch == 'S':
                    seal_pos = (ox + c, oy + r)
    # South entry porch strictly below E (leaving (ex-1, ey) and (ex+1, ey) as real walls!) and reward pocket below S
    ex, ey = start_pos
    sx, sy = seal_pos
    floor[ey + 1:ey + 3, ex - 1:ex + 2] = True
    floor[sy:sy + 2, sx:sx + 1] = True

    L = _interior_room(W, H, floor, wall_style='stone', floor_style='slate', wall_rows=1)

    reset_cracked_rb = (
        'st = ($PokemonGlobal.pf_puzzle ||= {}); st[:x4] = {}\n'
        '$game_map.events.each do |eid, ev|\n'
        '  $game_self_switches[[944, eid, "A"]] = false if ev.name.to_s.start_with?("Cracked_")\n'
        'end\n'
        '$game_map.need_refresh = true\n'
    )

    events = [
        {'type': 'warp', 'name': 'Exit to Darkglass Mine', 'at': [ex, ey + 2],
         'to': {'map': 785, 'x': 30, 'y': 13, 'dir': 'down'}, 'se': 'Door exit'},
        _sign('Carved Glyph Plaque', (ex - 1, ey + 1),
              [
                  "THE CRACKED GLYPH (X4): Twenty-nine cracked tiles, two solid corners, one unbroken walk.",
                  "Step on every cracked tile once and reach the west Seal without crossing your own trail.",
              ]),
        _ev('Glyph Reset Marker', (ex + 1, ey + 1), 'Object rock', 'down',
            reset_cracked_rb + 'pbMessage(_INTL("The cracked gallery floor knits itself whole again."))'),
    ]

    for cx, cy in cracked:
        key = f'{cx}_{cy}'
        step_rb = (
            'st = ($PokemonGlobal.pf_puzzle ||= {}); m = (st[:x4] ||= {})\n'
            f'if m["{key}"]\n'
            '  pbSEPlay("Anim/Rock2", 85, 80) rescue nil\n'
            '  pbMessage(_INTL("The twice-crossed tile gives way! You drop back to the threshold and the floor resets."))\n'
            + reset_cracked_rb +
            f'  $game_player.moveto({ex}, {ey + 1}); $game_player.turn_up\n'
            'else\n'
            f'  m["{key}"] = true\n'
            '  $game_self_switches[[944, @event_id, "A"]] = true\n'
            '  pbSEPlay("Player bump", 45, 130) rescue nil\n'
            '  if m.length >= 29\n'
            '    pbSEPlay("Mining reveal full", 90, 105) rescue nil\n'
            '    pbMessage(_INTL("All 29 cracked tiles crossed! The west Seal flares open. Step onto it now!"))\n'
            '  end\n'
            'end'
        )
        events.append({
            'type': 'event', 'name': f'Cracked_{key}', 'at': [cx, cy],
            'pages': [
                {'trigger': 'touch', 'through': True, 'commands': [{'script': step_rb}]},
                {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'commands': [{'script': step_rb}]},
            ],
        })

    seal_rb = (
        'st = ($PokemonGlobal.pf_puzzle ||= {}); m = (st[:x4] ||= {})\n'
        'if pfm?(:x4_cracked_glyph_done)\n'
        '  pbMessage(_INTL("The Glyph Seal rests open. You already claimed the Leftovers."))\n'
        'elsif m.length >= 29\n'
        '  pbSEPlay("Mining found all", 95, 105) rescue nil\n'
        '  pbMessage(_INTL("Every cracked tile answered in one unbroken walk! The Seal yields its prize!"))\n'
        '  pbReceiveItem(:LEFTOVERS)\n'
        '  pfm_set(:x4_cracked_glyph_done)\n'
        'else\n'
        '  pbMessage(_INTL("The Seal refuses to yield: {1} of 29 cracked tiles crossed so far.", m.length))\n'
        'end'
    )
    events.append(_ev('X4 Glyph Seal (Leftovers)', (sx, sy + 1), 'Object ball', 'down', seal_rb))

    head = {
        '_file': '944_x4_cracked_glyph.yaml',
        'id': 944,
        'name': 'Darkglass - Glyph Gallery',
        'parent': 785,
        'bgm': 'Dungeon - Deep',
        'map_audio': {'bgm': 'Dungeon - Deep', 'bgs': ''},
        'field': 'CAVE',
        'metadata': {'Name': 'Glyph Gallery', 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'cave', 'SnapEdges': True},
        'biome': 'cave',
    }
    return write_spec_and_raw(
        L, 944, TID34, head, events,
        '# 944: X4 The Cracked Glyph (Optional Puzzle, Act IV, Exact 9x7 Proved Grid, Reward: Leftovers)\n',
        start=(ex, ey + 1), allow_void_l0=True,
        extra_targets=[('Seal', (sx, sy), False)],
    )


# ==============================================================================
# MAP 945: X5 — THE SLIDING MURAL (Act V, Gloamwood Verge Shrine, Reward: Life Orb)
# 3x3 eight-puzzle; exact proved start [4,1,5,3,6,7,2,8,0], goal [1,2,3,4,5,6,7,8,0] (22 slides)!
# ==============================================================================
def build_945():
    W, H = 19, 17
    floor = np.zeros((H, W), dtype=bool)
    floor[4:14, 3:16] = True
    floor[13:16, 8:11] = True

    L = _interior_room(W, H, floor, wall_style='wood', floor_style='slate')

    init_rb = 'st = ($PokemonGlobal.pf_puzzle ||= {}); b = (st[:x5] ||= [4, 1, 5, 3, 6, 7, 2, 8, 0])\n'
    fmt_rb = (
        'def _fmt(arr); [0,3,6].map { |r| arr[r,3].map { |v| v == 0 ? "[_]" : "[#{v}]" }.join(" ") }.join("\\n"); end\n'
    )

    events = [
        {'type': 'warp', 'name': 'Exit to Gloamwood Verge', 'at': [9, 15],
         'to': {'map': 841, 'x': 48, 'y': 28, 'dir': 'down'}, 'se': 'Door exit'},
        _sign('Mural Lintel Preview', (5, 5),
              [
                  "THE SLIDING MURAL (X5): Restore the panels in order: 1-2-3 / 4-5-6 / 7-8-_.",
                  "Touch any panel beside the empty gap to slide it in.",
              ]),
        _ev('Mural Reset Shrine', (13, 5), 'Object rock', 'down',
            'st = ($PokemonGlobal.pf_puzzle ||= {}); st[:x5] = [4, 1, 5, 3, 6, 7, 2, 8, 0]\n'
            'pbSEPlay("Anim/HealBell", 80, 95) rescue nil\n'
            'pbMessage(_INTL("The panels slide back to start:\\n[4] [1] [5]  /  [3] [6] [7]  /  [2] [8] [_]"))'),
    ]

    # 3x3 Mural Panel pedestals spaced cleanly on (7, 9, 11) x (7, 9, 11) so the player can walk around every single slot!
    coords = [(7, 7), (9, 7), (11, 7), (7, 9), (9, 9), (11, 9), (7, 11), (9, 11), (11, 11)]
    for idx, (px, py) in enumerate(coords):
        slot_rb = (
            init_rb +
            f'i = {idx}; g = b.index(0)\n'
            'if b[i] == 0\n'
            '  grid = [0,3,6].map { |r| b[r,3].map { |v| v == 0 ? "[_]" : "[#{v}]" }.join(" ") }.join("\\n")\n'
            '  pbMessage(_INTL("Empty Gap Slot: touch a neighbor to slide it in!\\n{1}", grid))\n'
            'else\n'
            '  ix, iy = i % 3, i / 3; gx, gy = g % 3, g / 3\n'
            '  if (ix - gx).abs + (iy - gy).abs == 1\n'
            '    val = b[i]; b[g] = val; b[i] = 0\n'
            '    pbSEPlay("Strength push", 80, 105) rescue nil\n'
            '    grid = [0,3,6].map { |r| b[r,3].map { |v| v == 0 ? "[_]" : "[#{v}]" }.join(" ") }.join("\\n")\n'
            '    pbMessage(_INTL("Panel [{1}] slides cleanly into the gap!\\n{2}", val, grid))\n'
            '    if b == [1, 2, 3, 4, 5, 6, 7, 8, 0]\n'
            '      pbSEPlay("Mining reveal full", 95, 105) rescue nil\n'
            '      pbMessage(_INTL("The mural locks into one seamless painting! The north alcove opens!"))\n'
            '    end\n'
            '  else\n'
            '    grid = [0,3,6].map { |r| b[r,3].map { |v| v == 0 ? "[_]" : "[#{v}]" }.join(" ") }.join("\\n")\n'
            '    pbMessage(_INTL("Panel [{1}] is not beside the empty gap.\\n{2}", b[i], grid))\n'
            '  end\n'
            'end'
        )
        events.append(_ev(f'Mural Slot {idx + 1}', (px, py), 'Object ball', 'down', slot_rb))

    reward_rb = (
        init_rb +
        'if pfm?(:x5_sliding_mural_done)\n'
        '  pbMessage(_INTL("The shrine alcove is empty. You already claimed the Life Orb."))\n'
        'elsif b == [1, 2, 3, 4, 5, 6, 7, 8, 0]\n'
        '  pbSEPlay("Mining found all", 95, 105) rescue nil\n'
        '  pbMessage(_INTL("The completed mural parts the shrine alcove!"))\n'
        '  pbReceiveItem(:LIFEORB)\n'
        '  pfm_set(:x5_sliding_mural_done)\n'
        'else\n'
        '  pbMessage(_INTL("The shrine alcove stays sealed until all eight mural panels stand in order 1..8."))\n'
        'end'
    )
    events.append(_ev('X5 Shrine Alcove (Life Orb)', (9, 4), 'Object ball', 'down', reward_rb))

    head = {
        '_file': '945_x5_sliding_mural.yaml',
        'id': 945,
        'name': 'Gloamwood Verge - Mural Shrine',
        'parent': 841,
        'bgm': 'Dungeon - Ruins',
        'map_audio': {'bgm': 'Dungeon - Ruins', 'bgs': ''},
        'metadata': {'Name': 'Mural Shrine', 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'indoor1', 'SnapEdges': True},
        'biome': 'interior',
    }
    return write_spec_and_raw(
        L, 945, TID34, head, events,
        '# 945: X5 The Sliding Mural (Optional Puzzle, Act V, Start 4 1 5 / 3 6 7 / 2 8 0, Reward: Life Orb)\n',
        start=(9, 14), allow_void_l0=True,
        extra_targets=[('Alcove', (9, 4), True), ('Lintel', (5, 5), True)],
    )


def main():
    build_940()
    build_941()
    build_942()
    build_943()
    build_944()
    build_945()
    print('extra_puzzles: 940 (X6), 941 (X3), 942 (X2), 943 (X1), 944 (X4), 945 (X5) built & BFS-verified!')


if __name__ == '__main__':
    main()
