#!/usr/bin/env python3
"""layouts/story_ch19.py — Chapter 19 'The Last Gate' (story/38_SCRIPT_CH19.md)
Stages V140 (CH19_STEP 0 -> 13), S153..S154, :ch19_oath + GO_LIARS_PYRE,
Gym 18 Sigrun (Cap 90 -> 95), :war_climax, Glass Dunes WAR-1, :ch19_dominar,
:war_terms, and the Pilgrim Road to Crownhaven Gate (V102 = 20).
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
    print(f'[story_ch19] map {mid}: upserted {len(events)} events')


def apply():
    # Map 460 — Wyrmrest Citadel: "Weighed" + Word from the Front
    _upsert(460, [
        {
            'name': 'Ch19: Sigrun on the Wall (Weighed)',
            'pages': [{
                'graphic': {'sprite': 'SIGRUN', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[SIGRUN,neutral,,Sigrun Ashfall]Sigrun: My Salamence weighs every newcomer on the pass by how fast they flinch. You didn\'t blink.',
                    '\\pf[SIGRUN,happy,,Sigrun Ashfall]Sigrun: Meet me by the Draco Brazier in the Wyrmscar Rift. Speak your oath plainly — fire knows a lie.',
                    {'script': '$game_variables[140] = 2 if $game_variables[140] < 2; $game_variables[102] = 19 if $game_variables[102] < 19'},
                ],
            }],
        },
        {
            'name': 'Ch19: Front Courier (Night Flight to Dry Tide)',
            'pages': [{
                'graphic': {'sprite': 'NPC 25', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'Ashkaar Courier: Warden Sigrun! The Dry Tide broke an hour ago — both armies are marching onto the Glass Dunes at dawn!',
                    '\\pf[SIGRUN,angry,,Sigrun Ashfall]Sigrun: Then we fly tonight. Meet me at the Bone-Carters\' Camp on the Dry Tide before the first horn blows!',
                    {'script': '$game_variables[140] = 5 if $game_variables[140] < 5'},
                ],
            }],
        },
    ])

    # Map 864 — Wyrmscar Rift: Draco Brazier Oath (:ch19_oath & GO_LIARS_PYRE, S153)
    _upsert(864, [
        {
            'name': 'Ch19: Draco Brazier Oath',
            'pages': [{
                'graphic': {'sprite': 'SIGRUN', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    {'script': 'pf_story_cg(:CH19_BRAZIER) if defined?(Prismfall::StoryCG)'},
                    '\\pf[SIGRUN,neutral,,Sigrun Ashfall]Sigrun: Speak over the Draco flame. When you stand before the eighteen locks in Crownhaven, what will you do with the Plates?',
                    {'choices': [
                        'Return the Plates to Arceus and end the binding.',
                        'Keep the Accord\'s balance until Velmora can stand alone.',
                        'Leave the choice open to the Wardens themselves.',
                        'Lie to the flame and promise whatever Sigrun wants to hear.',
                     ], 'cancel': 3,
                     'branches': [
                         [{'script': 'pf_choose(:ch19_oath, :return)'}, '\\pf[SIGRUN,happy,,Sigrun Ashfall]Sigrun: Clean fire. Come to the Weighing Hall and take the eighteenth seal.'],
                         [{'script': 'pf_choose(:ch19_oath, :keep)'}, '\\pf[SIGRUN,neutral,,Sigrun Ashfall]Sigrun: Heavy answer, honestly spoken. Come to the Weighing Hall.'],
                         [{'script': 'pf_choose(:ch19_oath, :open)'}, '\\pf[SIGRUN,neutral,,Sigrun Ashfall]Sigrun: Every Warden carries their own weight. Come to the Weighing Hall.'],
                         [{'script': 'Prismfall.game_over(:GO_LIARS_PYRE)'}],
                     ]},
                    {'script': '$game_switches[153] = true; $game_variables[140] = 3 if $game_variables[140] < 3'},
                ],
            }],
        },
    ])

    # Map 474 — Gym 18 Sigrun Arena (Fought at Cap 90 -> Unlocks Cap 95!)
    _upsert(474, [
        {
            'name': 'Ch19: Sigrun Story Checkpoint',
            'pages': [{
                'graphic': {'sprite': 'SIGRUN', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[SIGRUN,neutral,,Sigrun Ashfall]Sigrun: The eighteenth seal. Eighteen weights on one scale — step forward.',
                    {'if': 'Prismfall.gym_battle(18)',
                     'then': [
                         '\\pf[SIGRUN,happy,,Sigrun Ashfall]Sigrun: The Drake Seal is yours. All eighteen chords ring together now — your Level Cap rises to 95 for the Festival of Champions!',
                         {'script': '$game_variables[140] = 4 if $game_variables[140] < 4'},
                     ]},
                ],
            }],
        },
    ])

    # Map 930 — Bone-Carters' Camp on the Dry Tide (:war_climax)
    _upsert(930, [
        {
            'name': 'Ch19: Dry Tide War Council',
            'pages': [{
                'graphic': {'sprite': 'ANJA', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[ANJA,angry,,Anja Lindqvist]Anja: Both hosts are drawn up across the glass! Where do you stand when the horns blow?',
                    {'choices': ['Stand between both lines to stop the firing.', 'Back Ashkaar\'s vanguard.', 'Back Isenmar\'s shield-wall.'], 'cancel': 1,
                     'branches': [
                         [{'script': 'pf_choose(:war_climax, :stand_between)'}, '\\pf[SIGRUN,neutral,,Sigrun Ashfall]Sigrun: Mad courage. We\'ll hold your wings.'],
                         [{'script': 'pf_choose(:war_climax, :back_ashkaar)'}, '\\pf[SIGRUN,angry,,Sigrun Ashfall]Sigrun: Then march with the flame, and answer for it.'],
                         [{'script': 'pf_choose(:war_climax, :back_isenmar)'}, '\\pf[ANJA,neutral,,Anja Lindqvist]Anja: Hold the frost line — don\'t let them reach the civilians.'],
                     ]},
                    {'script': '$game_variables[140] = 6 if $game_variables[140] < 6'},
                ],
            }],
        },
    ])

    # Map 926 — Battle of the Glass Dunes (WAR-1 Beam Clash, S154)
    _upsert(926, [
        {
            'name': 'Ch19: Glass Dunes WAR-1 Climax',
            'pages': [{
                'graphic': {'sprite': 'SIGRUN', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[SIGRUN,angry,,Sigrun Ashfall]Sigrun: Up on the ridge — the beams are locking! Hold your ground!',
                    {'script': 'pfm_cutscene(:WAR_CLIMAX) if defined?(pfm_cutscene)'},
                    {'script': '$game_switches[154] = true; $game_variables[140] = 9 if $game_variables[140] < 9'},
                    '\\pf[SIGRUN,sad,,Sigrun Ashfall]Sigrun: Both lines lowered their banners. The truce holds — meet the Dominar at Dominar\'s Toll before Meridian spins the story.',
                ],
            }],
        },
    ])

    # Map 929 — Observers' Mesa (Quent Telemetry + 18-Badge Chord)
    _upsert(929, [
        {
            'name': 'Ch19: Observers Mesa Telemetry',
            'pages': [{
                'graphic': {'sprite': 'QUENT', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[QUENT,happy,,Dr. Quent]Quent: Astonishing resonance readings! Eighteen badges harmonizing right under a dual-legend beam clash — Director Voss will be thrilled!',
                    'Quent folds his brass telemetry tripods and hurries toward the Crownhaven skiff.',
                ],
            }],
        },
    ])

    # Map 892 — Dominar's Toll (:ch19_dominar & :war_terms)
    _upsert(892, [
        {
            'name': 'Ch19: Dominar Petition & Armistice',
            'pages': [{
                'graphic': {'sprite': 'NPC 01', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'Dominar: Eighteen seals on a single coat, and you stepped between two kingdoms\' legends. Name your terms for the armistice.',
                    {'choices': ['Mercy: mutual disarmament and free passage.', 'Reparations: rebuild what the war burned.', 'Occupation: hold the border forts under guard.'], 'cancel': 1,
                     'branches': [
                         [{'script': 'pf_choose(:ch19_dominar, :swayed); pf_choose(:war_terms, :mercy)'},
                          'Dominar: Fair terms. Ashkaar and Isenmar sign. The Pilgrim Road to Crownhaven is open.'],
                         [{'script': 'pf_choose(:ch19_dominar, :swayed); pf_choose(:war_terms, :reparations)'},
                          'Dominar: Steep — yet honest. Both crowns sign the ledger. The Pilgrim Road is yours.'],
                         [{'script': 'pf_choose(:ch19_dominar, :swayed); pf_choose(:war_terms, :occupation)'},
                          'Dominar: Iron terms. Neither side smiles, yet neither draws steel. The Pilgrim Road opens.'],
                     ]},
                    {'script': '$game_variables[140] = 12 if $game_variables[140] < 12'},
                ],
            }],
        },
    ])

    # Map 893 — Coronation Road -> Crownhaven Gate (V140 = 13, V102 = 20)
    _upsert(893, [
        {
            'name': 'Ch19: Crownhaven Approach Herald',
            'pages': [{
                'graphic': {'sprite': 'NPC 17', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'Crownhaven Herald: Eighteen seals verified! The Eighteen Gates stand open for the Festival of Champions!',
                    {'script': '$game_variables[140] = 13; $game_variables[102] = 20 if $game_variables[102] < 20'},
                    'Welcome to Chapter 20: The Festival of Champions! Step north through the Eighteen Gates into Crownhaven.',
                ],
            }],
        },
    ])


if __name__ == '__main__':
    apply()
