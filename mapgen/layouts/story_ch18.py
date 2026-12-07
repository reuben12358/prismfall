#!/usr/bin/env python3
"""layouts/story_ch18.py — Chapter 18 'Once Upon a Time' (story/37_SCRIPT_CH18.md)
Stages V139 (CH18_STEP 0 -> 9), S150..S152, :war_legend, GO_FAIR_BARGAIN,
Gym 17 Celestine, Hymn of Return, Kestrel K7, and Morwen's Ring (:ch18_kestrel_ring)
onto Maps 841, 440, 454, and 443 cleanly using passguard-verified walkable tiles.
"""
import glob
import os
import sys
import yaml
import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import passguard as PG
import render as R

SPEC_DIR = os.path.join(HERE, 'specs')
RAW_DIR = os.path.join(HERE, 'data', 'raw')


def _spec_path(mid):
    matches = sorted(glob.glob(os.path.join(SPEC_DIR, f'{mid}_*.yaml')))
    return matches[0] if matches else None


def _pick_spots(mid, spec, count, used):
    raw_path = os.path.join(RAW_DIR, f'{mid}.npy')
    L = np.load(raw_path)
    H, W = L.shape[1], L.shape[2]
    ts = R.tilesets()[spec['tileset']]
    v = PG._verdict(L, ts)
    cx, cy = W // 2, H // 2
    spots = []
    for strict in (True, False):
        if len(spots) >= count:
            break
        for rad in range(max(W, H)):
            if len(spots) >= count:
                break
            for dy in range(-rad, rad + 1):
                if len(spots) >= count:
                    break
                for dx in range(-rad, rad + 1):
                    if max(abs(dx), abs(dy)) != rad:
                        continue
                    x, y = cx + dx, cy + dy
                    if not (2 <= x < W - 2 and 2 <= y < H - 2):
                        continue
                    if not v[y, x] or (x, y) in used:
                        continue
                    if any(abs(x - sx) + abs(y - sy) <= 1 for sx, sy in spots):
                        continue
                    nbrs = [(x + nx, y + ny) for nx, ny in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                    ok = sum(1 for nx, ny in nbrs if 0 <= nx < W and 0 <= ny < H and v[ny, nx] and (nx, ny) not in used)
                    if (strict and ok == 4) or (not strict and ok >= 2):
                        spots.append((x, y))
                        used.add((x, y))
                        if len(spots) >= count:
                            break
    return spots


def _upsert(mid, events):
    fp = _spec_path(mid)
    if not fp:
        print(f'  [WARN] map {mid} spec missing')
        return
    spec = yaml.safe_load(open(fp, encoding='utf-8'))
    names = {e['name'] for e in events}
    kept = [e for e in spec.get('events', []) if e.get('name') not in names]
    used = {tuple(e['at']) for e in kept if 'at' in e}
    spots = _pick_spots(mid, spec, len(events), used)
    for ev_def, (x, y) in zip(events, spots):
        ev_copy = dict(ev_def)
        ev_copy['type'] = 'event'
        ev_copy['at'] = [x, y]
        kept.append(ev_copy)
    spec['events'] = kept
    with open(fp, 'w', encoding='utf-8') as f:
        yaml.safe_dump(spec, f, sort_keys=False, allow_unicode=True)
    print(f'[story_ch18] map {mid}: upserted {len(events)} events')


def apply():
    # Map 841 — Gloamwood Verge: "By Royal Order" (V139 2 -> 3)
    _upsert(841, [
        {
            'name': 'Ch18: Thornguard Captain (By Royal Order)',
            'pages': [{
                'graphic': {'sprite': 'CELESTINE', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    {'script': 'pf_story_cg(:CH18_VERGE) if defined?(Prismfall::StoryCG)'},
                    '\\pf[CELESTINE,neutral,,Celestine Aubade]Celestine: Lower your lanterns, Thornguard. This traveler walks under my dusk-warrant.',
                    '\\pf[CELESTINE,happy,,Celestine Aubade]Celestine: Follow the lantern-moths into Gloaming. Two envoys are already waiting on the chapel steps.',
                    {'script': '$game_switches[150] = true; $game_variables[139] = 3 if $game_variables[139] < 3; $game_variables[102] = 18 if $game_variables[102] < 18'},
                ],
            }],
        },
    ])

    # Map 440 — Gloaming Duskwood: Comedy "Phrasing", Fair Bargain GO, War Envoys (:war_legend)
    _upsert(440, [
        {
            'name': 'Ch18: Bakery Booth (Phrasing)',
            'pages': [{
                'graphic': {'sprite': 'JUNO', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[JUNO,happy,,Juno Hale]Juno: Try the dusk-honey cakes! The baker swore they were "fairly baked" and Celestine glared at him for five solid minutes.',
                    '\\pf[CELESTINE,neutral,,Celestine Aubade]Celestine: In Elowen, one does not throw around the word "fair" lightly over pastries.',
                    {'script': '$game_variables[139] = 4 if $game_variables[139] < 4'},
                ],
            }],
        },
        {
            'name': 'Ch18: Lantern-Moth Peddler (Fair Bargain)',
            'pages': [{
                'graphic': {'sprite': 'NPC 24', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'Lantern-Moth Peddler: A fair bargain for a weary traveler? Give me just your shadow for one night, and every lantern in Gloaming will light your way.',
                    {'choices': ['Refuse — ask what it costs first.', 'Accept the bargain blindly.'], 'cancel': 1,
                     'branches': [
                         ['Lantern-Moth Peddler: Wise child. Celestine taught you well. Keep your shadow.'],
                         [{'script': 'Prismfall.game_over(:GO_FAIR_BARGAIN)'}],
                     ]},
                ],
            }],
        },
        {
            'name': 'Ch18: War Envoys (Chapel Steps)',
            'pages': [{
                'graphic': {'sprite': 'ASHKAAR_OFFICER', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'Ashkaar Envoy: Reshiram wakes in the east, traveler! Speak for truth — stand with Ashkaar on the Glass Dunes!',
                    'Isenmar Envoy: Zekrom answers the sea-horns! Stand with Isenmar\'s ideals before the Dry Tide breaks!',
                    {'choices': ['Stand with Ashkaar (Reshiram / Truth)', 'Stand with Isenmar (Zekrom / Ideals)', 'Answer neither — walk between both armies'], 'cancel': 3,
                     'branches': [
                         [{'script': 'pf_choose(:war_legend, :reshiram)'}, 'Ashkaar Envoy: Then we meet on the Glass Dunes.'],
                         [{'script': 'pf_choose(:war_legend, :zekrom)'}, 'Isenmar Envoy: Then Isenmar\'s horns will greet you on the Dry Tide.'],
                         [{'script': 'pf_choose(:war_legend, :neither)'}, 'Both envoys fall silent. Celestine smiles faintly from the chapel arch.'],
                     ]},
                    {'script': '$game_variables[139] = 5 if $game_variables[139] < 5'},
                ],
            }],
        },
    ])

    # Map 454 — Gym 17 Celestine Arena (V139 5 -> 6)
    _upsert(454, [
        {
            'name': 'Ch18: Celestine Story Checkpoint',
            'pages': [{
                'graphic': {'sprite': 'CELESTINE', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[CELESTINE,neutral,,Celestine Aubade]Celestine: Seventeen seals weigh heavy in your pocket. Step into the Story and earn the Dusk Seal.',
                    {'if': 'Prismfall.gym_battle(17)',
                     'then': [
                         '\\pf[CELESTINE,happy,,Celestine Aubade]Celestine: Well played — not a single false line. Meet me beneath the Great Tree\'s roots for the Hymn of Return.',
                         {'script': '$game_variables[139] = 6 if $game_variables[139] < 6'},
                     ]},
                ],
            }],
        },
    ])

    # Map 443 — Great Tree Roots: Hymn of Return (S151), Kestrel K7 (S152), Morwen's Ring (:ch18_kestrel_ring)
    _upsert(443, [
        {
            'name': 'Ch18: Celestine (Hymn of Return)',
            'pages': [{
                'graphic': {'sprite': 'CELESTINE', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    {'script': 'pf_story_cg(:CH18_HYMN) if defined?(Prismfall::StoryCG)'},
                    '\\pf[CELESTINE,sad,,Celestine Aubade]Celestine: Hear the Hymn of Return as it was sung before the Chains were forged — not to bind a god, but to thank it.',
                    {'script': '$game_switches[151] = true; $game_variables[139] = 7 if $game_variables[139] < 7'},
                    '\\pf[CELESTINE,neutral,,Celestine Aubade]Celestine: Someone with eighteen seals in his coat is waiting deeper among the roots.',
                ],
            }],
        },
        {
            'name': 'Ch18: Kestrel K7 & Morwens Ring',
            'pages': [{
                'graphic': {'sprite': 'KESTREL', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[KESTREL,angry,,Kestrel Vane]Kestrel: Eighteen seals. I got here first — and I\'m telling you right now, stay out of Crownhaven.',
                    {'if': 'Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 7, field: :FAIRY_TALE)',
                     'then': [
                         {'script': '$game_switches[152] = true; $game_variables[139] = 8 if $game_variables[139] < 8'},
                         '\\pf[KESTREL,sad,,Kestrel Vane]Kestrel: ...Still standing. Even against everything I threw at you.',
                         'Morwen\'s Ring is warm in your pack.',
                         {'choices': ['Give Kestrel Morwen\'s Ring now.', 'Keep Morwen\'s Ring until the Semifinal.'], 'cancel': 2,
                          'branches': [
                              [{'script': 'pf_choose(:ch18_kestrel_ring, :give_now)'},
                               '\\pf[KESTREL,shocked,,Kestrel Vane]Kestrel: ...She left this for me? ...Fine. Then I\'ll meet you in Crownhaven with my own strength.'],
                              [{'script': 'pf_choose(:ch18_kestrel_ring, :keep)'},
                               '\\pf[KESTREL,neutral,,Kestrel Vane]Kestrel: Meet me on the Ring in Crownhaven, then. Bring all eighteen.'],
                          ]},
                         {'script': '$game_variables[139] = 9; $game_variables[102] = 19 if $game_variables[102] < 19'},
                         'Objective updated: Take the Truce Road southwest through the Thornwar Marches to Wyrmrest for Gym 18!',
                     ]},
                ],
            }],
        },
    ])


if __name__ == '__main__':
    apply()
