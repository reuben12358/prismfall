#!/usr/bin/env python3
"""layouts/story_ruin.py — Dedicated Ruin Route (S193 RUIN_ROUTE_ACTIVE / S265)
Stages Ruin-branch overworld encounters and divergences across Acts IV-V:
  - Map 432 (Underveil Gym 16 Ruin): Nyx v1 (:NEW_MOON + Inverse overlay)
  - Map 454 (Gloaming Gym 17 Ruin): Celestine v1 (:FAIRY_TALE -> :INVERSE)
  - Map 826 (Drowned Aurelia Mirrorwalk R3): Gilded King Aurelius first audience + GO_R_KNEEL
  - Map 483 (Basilica Square R6): Ruin Night of Masques King's line
  - Map 491 (Temple-Arena R7): Gilded King Aurelius v0 (:PRISM_ARENA + Inverse) + Judgment Arceus (Partner Giratina)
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
    print(f'[story_ruin] map {mid}: upserted {len(events)} events')


def apply():
    ruin_cond = {'switch': 'RUIN_ROUTE_ACTIVE'}

    # Map 432 — Ruin Gym 16 Nyx v1 (:NEW_MOON + Inverse overlay)
    _upsert(432, [
        {
            'name': 'Ruin R3: Nyx (Inverse New Moon)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'NYX', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        '\\pf[NYX,angry,,Nyx Veyra]Nyx: You walked into my dark with seven kingdoms already cracking behind you. Let\'s see how you fight when every law turns inside out!',
                        {'script': 'setBattleRule("field", :NEW_MOON); setBattleRule("double"); TrainerBattle.start(:LEADER_NYX, "Nyx", 1)'},
                    ],
                },
            ],
        },
    ])

    # Map 454 — Ruin Gym 17 Celestine v1 (:FAIRY_TALE -> :INVERSE)
    _upsert(454, [
        {
            'name': 'Ruin R4: Celestine (Inverted Fairy Tale)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'CELESTINE', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        '\\pf[CELESTINE,sad,,Celestine Aubade]Celestine: I cannot lie, so hear it plainly: you have turned this story inside out. Step forward.',
                        {'script': 'setBattleRule("field", :FAIRY_TALE); TrainerBattle.start(:LEADER_CELESTINE, "Celestine", 1)'},
                    ],
                },
            ],
        },
    ])

    # Map 826 — Drowned Aurelia Mirrorwalk R3 (Gilded King Aurelius)
    _upsert(826, [
        {
            'name': 'Ruin R3: Gilded King Aurelius (Mirrorwalk)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'AURELIUS', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        '\\pf[AURELIUS,smug,,Gilded King Aurelius]Aurelius: At last — an heir who didn\'t flinch at the price of a crown. Kneel to the original throne, or walk on and challenge me at the Ring.',
                        {'choices': ['Refuse to kneel — meet Aurelius on the Prism Arena.', 'Kneel to the Gilded King.'], 'cancel': 1,
                         'branches': [
                             ['\\pf[AURELIUS,happy,,Gilded King Aurelius]Aurelius: Hahaha! Magnificent! Then bring all eighteen broken seals to Crownhaven!'],
                             [{'script': 'Prismfall.game_over(:GO_R_KNEEL)'}],
                         ]},
                    ],
                },
            ],
        },
    ])

    # Map 483 — Ruin Night of Masques R6
    _upsert(483, [
        {
            'name': 'Ruin R6: Gilded King Mask Echo',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'AURELIUS', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        '\\pf[AURELIUS,smug,,Gilded King Aurelius]Aurelius: Dorian\'s little play ends at the third act. Tomorrow, you and I write the fourth in living gold.',
                    ],
                },
            ],
        },
    ])

    # Map 491 — Ruin Hijack R7: Gilded King Aurelius v0 (:PRISM_ARENA + Inverse) + Judgment Arceus (Partner Giratina)
    _upsert(491, [
        {
            'name': 'Ruin R7: Gilded King & Judgment Arceus',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'AURELIUS', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        '\\pf[AURELIUS,happy,,Gilded King Aurelius]Aurelius: Eighteen pylons flaring Aureate gold! Face the original monarch — and then look heaven itself in the eye!',
                        {'if': 'setBattleRule("field", :PRISM_ARENA); TrainerBattle.start(:GILDED_AURELIUS, "Aurelius", 0)',
                         'then': [
                             'The Distortion tears open beside you — Giratina Origin rises at your shoulder!',
                             {'script': '$game_switches[265] = true; Prismfall::Bosses.arceus_variant_override = :ARCEUS_JUDGMENT; Prismfall::Bosses.wild_battle(:ARCEUS_FINALE); Prismfall::Bosses.arceus_variant_override = nil'},
                             {'script': 'Prismfall.trigger_ending(:END_RUIN) if defined?(Prismfall.trigger_ending)'},
                         ]},
                    ],
                },
            ],
        },
    ])


if __name__ == '__main__':
    apply()
