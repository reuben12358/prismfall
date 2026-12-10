#!/usr/bin/env python3
"""layouts/story_ch20.py — Chapter 20 'Festival of Champions' (story/39_SCRIPT_CH20.md)
Stages V141 (CH20_STEP 0 -> 16), S156..S158, :ch20_colors, :ch20_envoy, :ch20_calla,
:ch20_audience + GO_EARLY_CROWN, :sq_little_owl, Day 1 Ceremony, Day 2 R16, Day 3
Exhibitions + Wenlow's Empty Seat, Day 4 QF Kaito Lv 95, Day 5 Night of Masques +
Valen Audience, Day 6 SF Kestrel K8, and Day 7 Grand Final Tunnel (V102 = 21).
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
    auto_events = [e for e in events if 'at' not in e]
    spots = _pick_spots(mid, spec, len(auto_events), used)
    spot_idx = 0
    for ev_def in events:
        ev_copy = dict(ev_def)
        ev_copy['type'] = 'event'
        if 'at' not in ev_copy:
            x, y = spots[spot_idx]
            spot_idx += 1
            ev_copy['at'] = [x, y]
        kept.append(ev_copy)
    spec['events'] = kept
    with open(fp, 'w', encoding='utf-8') as f:
        yaml.safe_dump(spec, f, sort_keys=False, allow_unicode=True)
    print(f'[story_ch20] map {mid}: upserted {len(events)} events')


def apply():
    # Map 482 — Eighteen Gates: Day 0 Arrival & Veil Gate stays shut (S155 OFF)
    _upsert(482, [
        {
            'name': 'Ch20: Archseer Dask (Veil Gate Stays Shut)',
            'at': [32, 27],
            'pages': [{
                'graphic': {'sprite': 'DASK', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'Chancellor Hollis: Just one night, Archseer! Open the Veil Gate for the Festival guests!',
                    '\\pf[DASK,angry,,Archseer Dask]Dask: The Glass is leaking already. I won\'t open a door in a cracking wall.',
                    {'script': '$game_switches[155] = false; $game_variables[102] = 20 if $game_variables[102] < 20'},
                ],
            }],
        },
    ])

    # Map 483 — Upper Crownhaven Basilica Close: Day 0 Draw (:ch20_colors), Day 5 Night of Masques (S157), Calla Wren (:ch20_calla)
    _upsert(483, [
        {
            'name': 'Ch20: Festival Draw Steward (Day 0)',
            'pages': [{
                'graphic': {'sprite': 'NPC 17', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'Festival Steward: Every contender flies a kingdom\'s colors on Opening Day. Which banner will you walk under?',
                    {'choices': ['Unsworn (Ferrow\'s Landing Blue-Gold)', 'Elowen (Silver & Dusk)', 'Zenith (Cobalt & Gold)', 'Nadir (Lantern-Amber)'], 'cancel': 1,
                     'branches': [
                         [{'script': 'pf_choose(:ch20_colors, :unsworn)'}],
                         [{'script': 'pf_choose(:ch20_colors, :elowen)'}],
                         [{'script': 'pf_choose(:ch20_colors, :zenith)'}],
                         [{'script': 'pf_choose(:ch20_colors, :nadir)'}],
                     ]},
                    {'script': '$game_variables[141] = 1 if $game_variables[141] < 1'},
                    'Festival Steward: Your colors are logged! Report to the Festival Grounds tomorrow for Day 1\'s Opening Ceremony.',
                ],
            }],
        },
        {
            'name': 'Ch20: Kestrel (Pre-Festival Secret Spar)',
            'pages': [
                {
                    'graphic': {'sprite': 'KESTREL', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        {'script': (
                            'kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil\n'
                            'if $game_switches[482]\n'
                            '  pbMessage(_INTL("\\\\pf[KESTREL,happy,,Kestrel Vane]Kestrel: Put that Life Orb to work in the bracket. Don\'t make me regret handing it over."))\n'
                            'elsif kmg && kmg.festival_started?\n'
                            '  pbMessage(_INTL("\\\\pf[KESTREL,neutral,,Kestrel Vane]Kestrel: The Festival\'s already underway and the bracket\'s sealed. That spar had to happen before opening bell—see you on the Ring."))\n'
                            'elsif kmg && kmg.eligible_for_secret_fight?(route: :normal)\n'
                            '  pbMessage(_INTL("\\\\pf[KESTREL,neutral,,Kestrel Vane]Kestrel: Opening bell\'s tomorrow, and Voss already sealed the draw. Before the crowds fill the Ring... fight me for real."))\n'
                            '  pbMessage(_INTL("\\\\pf[KESTREL,angry,,Kestrel Vane]Kestrel: No refs. All six at Level 100. Once the Festival opens, this chance is gone—beat me now, and my mother\'s Life Orb is yours for the bracket."))\n'
                            '  if pbConfirmMessage(_INTL("Challenge Kestrel\'s Lv. 100 Dual-Timeline Gauntlet now? (Locks once Festival Day 1 starts!)"))\n'
                            '    kmg.run(route: :normal)\n'
                            '  else\n'
                            '    pbMessage(_INTL("\\\\pf[KESTREL,neutral,,Kestrel Vane]Kestrel: Catch me here before you talk to the Opening Ceremony Herald. After opening bell, we\'re bound by the draw."))\n'
                            '  end\n'
                            'else\n'
                            '  pbMessage(_INTL("\\\\pf[KESTREL,neutral,,Kestrel Vane]Kestrel: Opening bell\'s tomorrow. Don\'t drop out before we meet in the semifinals."))\n'
                            'end'
                        )},
                    ],
                },
                {
                    'cond': {'switch': 156},
                    'graphic': {'sprite': 'KESTREL', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        '\\pf[KESTREL,neutral,,Kestrel Vane]Kestrel: The Festival\'s already underway and the bracket\'s sealed. That spar had to happen before opening bell—see you on the Ring.',
                    ],
                },
                {
                    'cond': {'switch': 482},
                    'graphic': {'sprite': 'KESTREL', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        '\\pf[KESTREL,happy,,Kestrel Vane]Kestrel: Put that Life Orb to work in the bracket. Don\'t make me regret handing it over.',
                    ],
                },
            ],
        },
        {
            'name': 'Ch20: Dorian (Night of Masques - The Gilded King)',
            'pages': [{
                'graphic': {'sprite': 'DORIAN', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[DORIAN,happy,,Dorian Pell]Dorian: A banned play, a silver mask, and forty thousand listeners. Tonight we stage *The Gilded King* as it really ended.',
                    'The curtain rises in Basilica Square — gilded masks turn toward the Spire as Dorian speaks the forbidden closing stanza.',
                    {'script': '$game_switches[157] = true; $game_variables[141] = 8 if $game_variables[141] < 8'},
                ],
            }],
        },
        {
            'name': 'Ch20: Calla Wren (Crowd Edge)',
            'pages': [{
                'graphic': {'sprite': 'NPC 14', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'Calla Wren: I scanned you on the Ferrow dock months ago. Voss is moving the Cradle beneath the Arena tonight — I have the override keys!',
                    {'choices': ['Shelter Calla with the Wardens tonight.', 'Send Calla back inside to sabotage the telemetry.'], 'cancel': 1,
                     'branches': [
                         [{'script': 'pf_choose(:ch20_calla, :shelter)'}, 'Calla Wren: Thank you. I\'ll hand the blueprints straight to Corvin and Rook.'],
                         [{'script': 'pf_choose(:ch20_calla, :send_back)'}, 'Calla Wren: Understood. If the lamps flicker tomorrow, you\'ll know I reached the relay.'],
                     ]},
                    {'script': '$game_variables[141] = 9 if $game_variables[141] < 9'},
                ],
            }],
        },
    ])

    # Map 499 — Festival Grounds Court of Eight Pavilions:
    # Day 1 Ceremony (S156), Day 2 R16 Dynamic Match (J4), Day 3 Envoy Okoro (:ch20_envoy) & Wenlow Seat,
    # Day 5 Corvin Warning, Day 6 Semifinal K8
    _upsert(499, [
        {
            'name': 'Ch20: Day 1 Opening Ceremony Herald',
            'pages': [{
                'graphic': {'sprite': 'NPC 17', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'Ceremony Herald: Eighteen Wardens, eighteen Plates, and sixteen contenders under one sky! The Festival of Champions is open!',
                    {'script': '$game_switches[156] = true; $game_variables[141] = 2 if $game_variables[141] < 2'},
                ],
            }],
        },
        {
            'name': 'Ch20: Day 2 Round of 16 (Juno J4 / Dynamic Draw)',
            'pages': [{
                'graphic': {'sprite': 'JUNO', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[JUNO,happy,,Juno Hale]Juno: Round of Sixteen! Level 95 — no holding back, just like we promised on the dock!',
                    {'if': 'Prismfall.rival_battle(:RIVAL_JUNO, "Juno", 4, field: :PRISM_ARENA)',
                     'then': [
                         '\\pf[JUNO,happy,,Juno Hale]Juno: You\'re through to the Quarterfinals! Meet me in the Memorial Garden Court when you catch your breath.',
                         {'script': '$game_variables[141] = 3 if $game_variables[141] < 3'},
                     ]},
                ],
            }],
        },
        {
            'name': 'Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat',
            'pages': [{
                'graphic': {'sprite': 'CORVIN', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[CORVIN,sad,,Corvin Mott]Corvin: I left the chair beside me empty, with Wenlow\'s tin on the sill. He\'d have loved the pavilions.',
                    'Envoy Delphine Okoro: Foreign delegations are watching Velmora\'s Festival closely. Tell me honestly — is the Accord united or fracturing?',
                    {'choices': ['Show Envoy Okoro the proof so foreign eyes watch Voss.', 'Make a personal plea to watch the Finals closely.'], 'cancel': 1,
                     'branches': [
                         [{'script': 'pf_choose(:ch20_envoy, :proof)'}, 'Envoy Okoro: Then my dispatches go out tonight. Voss won\'t act in the dark.'],
                         [{'script': 'pf_choose(:ch20_envoy, :plea)'}, 'Envoy Okoro: Diplomatic — I\'ll watch the Finals closely myself.'],
                     ]},
                    {'script': '$game_variables[141] = 5 if $game_variables[141] < 5'},
                ],
            }],
        },
        {
            'name': 'Ch20: Day 5 Corvin Warning (The Good Tea)',
            'pages': [{
                'graphic': {'sprite': 'CORVIN', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[CORVIN,sad,,Corvin Mott]Corvin: Listen carefully. I just examined Sovereign Valen — the crystal has already passed his collarbone.',
                    '\\pf[CORVIN,angry,,Corvin Mott]Corvin: Whatever happens in the Final, he is burning himself to hold the Plates steady. Go to the Night of Masques, then answer his summons.',
                    {'script': '$game_variables[141] = 7 if $game_variables[141] < 7'},
                ],
            }],
        },
        {
            'name': 'Ch20: Day 6 Semifinal (Kestrel K8)',
            'pages': [{
                'graphic': {'sprite': 'KESTREL', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[KESTREL,neutral,,Kestrel Vane]Kestrel: Day Six. Semifinal. Everything from Ferrow\'s Landing to the Archive led right here — show me everything!',
                    {'if': 'Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 8, field: :PRISM_ARENA)',
                     'then': [
                         '\\pf[KESTREL,happy,,Kestrel Vane]Kestrel: ...You beat me fair. Take Morwen\'s letter — and win tomorrow for both of us.',
                         {'script': '$game_variables[141] = 14 if $game_variables[141] < 14'},
                     ]},
                ],
            }],
        },
    ])

    # Map 489 — Memorial Garden Court (V141 3 -> 4)
    _upsert(489, [
        {
            'name': 'Ch20: Garden Court Gathering',
            'pages': [{
                'graphic': {'sprite': 'JUNO', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[JUNO,neutral,,Juno Hale]Juno: Look around — everyone we helped across all seven kingdoms showed up for the exhibitions.',
                    {'script': '$game_variables[141] = 4 if $game_variables[141] < 4'},
                ],
            }],
        },
    ])

    # Map 487 — Accord Palace Throne Room / Sanctum: Valen's Audience (:ch20_audience + GO_EARLY_CROWN, S158) & Little Owl (:sq_little_owl)
    _upsert(487, [
        {
            'name': 'Ch20: Sovereign Valen Audience',
            'pages': [{
                'graphic': {'sprite': 'VALEN', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    {'script': 'pf_story_cg(:CH20_VALEN) if defined?(Prismfall::StoryCG)'},
                    '\\pf[VALEN,neutral,,Sovereign Valen]Valen: Tomorrow you fight me at full strength — Level 100, no holding back. Before dawn, tell me: if I hand you the Crown tonight without a battle, would you take it?',
                    {'choices': ['Earn it tomorrow — and return the Crown to Velmora.', 'Earn it tomorrow — and keep the Crown steady.', 'Refuse the Crown altogether.', 'Take the Crown tonight without a fight.'], 'cancel': 1,
                     'branches': [
                         [{'script': 'pf_choose(:ch20_audience, :return)'},
                          '\\pf[VALEN,happy,,Sovereign Valen]Valen: Good. Velmora doesn\'t need another handed-down throne.'],
                         [{'script': 'pf_choose(:ch20_audience, :keep)'},
                          '\\pf[VALEN,neutral,,Sovereign Valen]Valen: Then prove at dawn you can carry its weight.'],
                         [{'script': 'pf_choose(:ch20_audience, :refuse)'},
                          '\\pf[VALEN,sad,,Sovereign Valen]Valen: A hard answer. Meet me on the Ring anyway.'],
                         [{'script': 'Prismfall.game_over(:GO_EARLY_CROWN)'}],
                     ]},
                    {'script': '$game_switches[158] = true; $game_variables[141] = 10 if $game_variables[141] < 10'},
                ],
            }],
        },
        {
            'name': 'Ch20: Ilsa (Little Owl)',
            'pages': [{
                'graphic': {'sprite': 'ILSA', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[ILSA,sad,,Ilsa Corrigan]Ilsa: He still calls me Little Owl when he thinks nobody is listening. Promise me you\'ll save him if the Ring cracks.',
                    {'choices': ['Promise Ilsa you will fight to free both Arceus and Valen.', 'Refuse — you cannot promise what the Plates will do.'], 'cancel': 1,
                     'branches': [
                         [{'script': 'pf_choose(:sq_little_owl, :reconciled)'}, '\\pf[ILSA,happy,,Ilsa Corrigan]Ilsa: Thank you. I\'ll hold my Mind Plate steady for you tomorrow.'],
                         [{'script': 'pf_choose(:sq_little_owl, :refused)'}, '\\pf[ILSA,neutral,,Ilsa Corrigan]Ilsa: Honest to the last. That\'s why my father trusts you.'],
                     ]},
                    {'script': '$game_variables[141] = 12 if $game_variables[141] < 12'},
                ],
            }],
        },
    ])

    # Map 490 — Hall of Eighteen Doors: Day 7 Dawn Tunnel -> Grand Final (V141 = 16, V102 = 21)
    _upsert(490, [
        {
            'name': 'Ch20: Day 7 Dawn Tunnel Herald',
            'pages': [{
                'graphic': {'sprite': 'KAITO', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    '\\pf[KAITO,happy,,Kaito Ren]Kaito: Look at you — from my little dojo in Ferrow\'s Landing all the way to the Dawn Tunnel. Valen\'s waiting at Lv 100. Walk out there and finish it.',
                    {'script': '$game_variables[141] = 16; $game_variables[102] = 21 if $game_variables[102] < 21'},
                ],
            }],
        },
    ])


if __name__ == '__main__':
    apply()
