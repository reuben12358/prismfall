#!/usr/bin/env python3
"""layouts/story_ruin.py — P3 Two-Phase Ruin Route ("The Hollow Mask" -> "Seven Crowns, Zero Light")
Stages:
  - End of Ch13 (Map 743): Game-Over Ledger + 8-Seed Tier 1 gate -> Altered Act IV (S194 RUIN_ACT4_ACTIVE)
  - Altered Act IV (S194):
      * Map 360 (Cragholm):      Gauntlet 1 (:RG1_CRAGHOLM — Miners -> Foremen -> Ruin Bastian -> Groudon)
      * Map 380 (Gravenmoor):    Gauntlet 2 (:RG2_GRAVENMOOR — Cantors -> Embalmers -> Ruin Ysolde Inverse)
      * Map 400 (Cogsworth):     Gauntlet 3 (:RG3_CROSSFIRE — Directorate -> Sump Double -> Magnus -> Nyx Inverse)
      * Map 826 (Drowned Aurelia): Ch17 HARD POINT OF NO RETURN -> Aurelius Mirrorwalk + Drop the Mask (S193)
  - Full Act V Ruin Route (S193 RUIN_ROUTE_ACTIVE):
      * Map 443 (Gloaming):      Gauntlet 4 (:RG4_GLOAMWOOD — Thornguard -> Tamsin -> Juno & Ogerpon -> Celestine Inverse)
      * Map 926 (Glass Dunes):   Gauntlet 5 (:RG5_GLASS_DUNES — Ashkaar -> Isenmar -> Sigrun & Marisol Double -> Primal Kyogre)
      * Map 482 (18 Gates):      Gauntlet 6 (:RG6_EIGHTEEN_GATES — Wardguard -> Dorian Encore -> Kaito Mega Lucario -> Kestrel Hero Stand)
      * Map 483 (Basilica):      Night of Masques Aurelius Mirror Interrupt
      * Map 491 (Temple-Arena):  Gauntlet 7 (:RG7_FINAL_CROWN — Broken Valen -> Aurelius Inverse -> Judgment Arceus -> Endings)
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
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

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
                    if abs(dx) != rad and abs(dy) != rad:
                        continue
                    x, y = cx + dx, cy + dy
                    if not (2 <= x < W - 2 and 2 <= y < H - 2):
                        continue
                    if (x, y) in used:
                        continue
                    if v[y, x] != 1:
                        continue
                    if strict and not (v[y + 1, x] == 1 or v[y - 1, x] == 1):
                        continue
                    spots.append((x, y))
                    used.add((x, y))
                    if len(spots) >= count:
                        break
    return spots


def _upsert(mid, events, remove_prefixes=()):
    fp = _spec_path(mid)
    if not fp:
        print(f'  [WARN] map {mid} spec missing')
        return
    spec = yaml.safe_load(open(fp, encoding='utf-8'))
    existing = spec.get('events', [])
    existing_by_name = {e.get('name'): e for e in existing}
    names = {e['name'] for e in events}
    kept = [
        e for e in existing
        if e.get('name') not in names and not any(e.get('name', '').startswith(p) for p in remove_prefixes)
    ]
    used = {tuple(e['at']) for e in kept if 'at' in e}
    resolved = []
    auto_events = []
    for ev_def in events:
        ev_copy = dict(ev_def)
        ev_copy['type'] = 'event'
        if 'at' not in ev_copy:
            prev = existing_by_name.get(ev_copy['name'])
            if prev and 'at' in prev:
                ev_copy['at'] = list(prev['at'])
                used.add(tuple(prev['at']))
                resolved.append(ev_copy)
            else:
                auto_events.append(ev_copy)
        else:
            used.add(tuple(ev_copy['at']))
            resolved.append(ev_copy)
    spots = _pick_spots(mid, spec, len(auto_events), used) if auto_events else []
    for ev_copy, (x, y) in zip(auto_events, spots):
        ev_copy['at'] = [x, y]
        resolved.append(ev_copy)
    # [Claude 2026-12-13] in place (storylayer.upsert_in_place): delete-and-append moved these events to the end on
    # every re-run (renumbering the events after them) and re-dumped the whole spec.
    if SL.upsert_in_place(fp, mid, resolved,
                          drop=lambda n: n in names or any(n.startswith(p) for p in remove_prefixes)):
        print(f'[story_ruin] map {mid}: upserted {len(events)} events')


def apply():
    act4_cond = {'switch': 194}                # S194 RUIN_ACT4_ACTIVE ("The Hollow Mask")
    ruin_cond = {'switch': 'RUIN_ROUTE_ACTIVE'}  # S193 RUIN_ROUTE_ACTIVE ("Seven Crowns, Zero Light")

    # 0. In-World Game Over Ledger Hint NPCs ("Archive Whisperers / Grave-Readers" — Acts I & II)
    _upsert(120, [
        {
            'name': 'Ruin Ledger: Archive Whisperer (Act I Graves)',
            'pages': [{
                'graphic': {'sprite': 'NPC 18', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': 'pf_grave_reader(:act1_3)'}],
            }],
        },
    ])

    _upsert(200, [
        {
            'name': 'Ruin Ledger: Bazaar Grave-Reader (Act II Graves)',
            'pages': [{
                'graphic': {'sprite': 'NPC 19', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': 'pf_grave_reader(:act1_3)'}],
            }],
        },
    ])

    # 1. End of Ch13 (Map 743 — Antumbra Threshold / Glass Fault): Tier 1 Game-Over & Seed Gate -> Altered Act IV
    # Uses pf_reflection_shade (the 19th colorless Fault splinter reflection) so Archseer Dask is never doubled on Map 743!
    _upsert(743, [
        {
            'name': 'Ruin Ch13: The Fault Splinter (Altered Act IV Gate)',
            'pages': [{
                'graphic': {'sprite': 'pf_reflection_shade', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    {'script': (
                        'if Prismfall.ruin_act4?\n'
                        '  pbMessage(_INTL("\\\\pf[DASK,neutral,,Archseer Dask]Dask: The Splinter is already inside your coat. Walk north to Cragholm, hollow one."))\n'
                        'elsif Prismfall::Ledger.act4_ruin_unlocked? && (Prismfall::Ledger.ruin_unlocked? || Prismfall.ruin_seed_count >= Prismfall::Ledger::ACT4_RUIN_SEED_MIN)\n'
                        '  pbMessage(_INTL("\\\\pf[DASK,shocked,,Archseer Dask]Dask: Wait... I can hear the dead timelines rattling inside your scar! You remember every grave Velmora offered you."))\n'
                        '  pbMessage(_INTL("\\\\pf[DASK,neutral,,Archseer Dask]Dask: The 19th colorless splinter of the Fault is humming to your hand. Seal it — or keep it and hollow Act IV from within?"))\n'
                        '  if pbConfirmMessage(_INTL("Keep the Fault\'s Splinter and enter Altered Act IV (The Hollow Mask)?"))\n'
                        '    pf_choose(:ruin_act4_choice, :widen)\n'
                        '    Prismfall.start_ruin_act4\n'
                        '    pfm_cutscene(:RUIN_CH13_SPLINTER)\n'
                        '  else\n'
                        '    pf_choose(:ruin_act4_choice, :seal)\n'
                        '    pbMessage(_INTL("\\\\pf[DASK,neutral,,Archseer Dask]Dask: Wise. Let the dead timelines stay behind the Glass."))\n'
                        '  end\n'
                        'else\n'
                        '  found, total = Prismfall::Ledger.ruin_progress\n'
                        '  pbMessage(_INTL("\\\\pf[DASK,neutral,,Archseer Dask]Dask: The Fault hums quietly. Only one who has walked enough dead ends ({1}/{2} Ledger graves, Looking Back, and 5+ fractured seeds) hears its 19th face.", found, total))\n'
                        'end'
                    )},
                ],
            }],
        },
        {
            'name': 'Ruin Ledger: Fault Archivist (Tier 1 Ledger Check)',
            'pages': [{
                'graphic': {'sprite': 'NPC 20', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': 'pf_grave_reader(:act1_3)'}],
            }],
        },
    ])

    # 2. Altered Act IV — Gauntlet 1 + Contract 1 + Fence 1 (Map 360 — Cragholm: Deep-Seam Collapse)
    _upsert(360, [
        {
            'name': 'Ruin Act IV: Cragholm Deep-Seam Collapse (Gauntlet 1)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': act4_cond,
                    'graphic': {'sprite': 'BASTIAN', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        {'script': (
                            'if Prismfall.ruin_gauntlet_done?(:RG1_CRAGHOLM)\n'
                            '  pbMessage(_INTL("Cragholm\'s seams lie collapsed. Far south in Duneholt, Primordial Groudon walks unchecked."))\n'
                            'else\n'
                            '  pf_ruin_gauntlet(:RG1_CRAGHOLM)\n'
                            'end'
                        )},
                    ],
                },
            ],
        },
        {
            'name': 'Ruin Contract: Resonant Wedges',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': act4_cond,
                    'graphic': {'sprite': 'NPC 05', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [{'script': 'pf_trial_talk(:TRIAL_RUIN_CT_SEAM_CHARGES)'}],
                },
            ],
        },
        {
            'name': 'Ruin Black-Market Fence (Cragholm)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': act4_cond,
                    'graphic': {'sprite': 'NPC 10', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [{'script': 'pf_ruin_fence(:CRAGHOLM)'}],
                },
            ],
        },
    ])

    # 3. Altered Act IV — Gauntlet 2 + Contract 2 (Map 380 — Gravenmoor: Requiem Choir)
    _upsert(380, [
        {
            'name': 'Ruin Act IV: Gravenmoor Requiem Choir (Gauntlet 2)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': act4_cond,
                    'graphic': {'sprite': 'YSOLDE', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        {'script': (
                            'if Prismfall.ruin_gauntlet_done?(:RG2_GRAVENMOOR)\n'
                            '  pbMessage(_INTL("Gravenmoor\'s Requiem Bells hang cracked in silence. Through the torn Veil, Distortion seeps outward."))\n'
                            'else\n'
                            '  pf_ruin_gauntlet(:RG2_GRAVENMOOR)\n'
                            'end'
                        )},
                    ],
                },
            ],
        },
        {
            'name': 'Ruin Contract: Silence the Outer Chapels',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': act4_cond,
                    'graphic': {'sprite': 'NPC 06', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [{'script': 'pf_trial_talk(:TRIAL_RUIN_CT_DEAD_BELLS)'}],
                },
            ],
        },
        {
            'name': 'Ruin Ledger: Synod Ossuary Keeper (Act IV Graves)',
            'pages': [{
                'graphic': {'sprite': 'NPC 21', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': 'pf_grave_reader(:act4)'}],
            }],
        },
    ])

    # 4. Altered Act IV — Gauntlet 3 + Contract 3 + Fence 2 (Map 400 — Cogsworth: Zenith-Nadir Crossfire)
    _upsert(400, [
        {
            'name': 'Ruin Act IV: Zenith-Nadir Crossfire (Gauntlet 3)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': act4_cond,
                    'graphic': {'sprite': 'MAGNUS', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        {'script': (
                            'if Prismfall.ruin_gauntlet_done?(:RG3_CROSSFIRE)\n'
                            '  pbMessage(_INTL("Meridian drones and Sump Barons burn through Cogsworth and Underveil alike. Ahead lies Drowned Aurelia."))\n'
                            'else\n'
                            '  pf_ruin_gauntlet(:RG3_CROSSFIRE)\n'
                            'end'
                        )},
                    ],
                },
            ],
        },
        {
            'name': 'Ruin Contract: Cross-Wire the Lattice',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': act4_cond,
                    'graphic': {'sprite': 'NPC 07', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [{'script': 'pf_trial_talk(:TRIAL_RUIN_CT_GRID_LEAK)'}],
                },
            ],
        },
        {
            'name': 'Ruin Black-Market Fence (Underveil)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': act4_cond,
                    'graphic': {'sprite': 'NPC 11', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [{'script': 'pf_ruin_fence(:UNDERVEIL)'}],
                },
            ],
        },
    ])

    # Clean up legacy standalone R3/R4 pages on 432/454 (folded into Gauntlet 3 & Gauntlet 4!)
    _upsert(432, [], remove_prefixes=('Ruin R3:',))
    _upsert(454, [], remove_prefixes=('Ruin R4:',))

    # 5. End of Ch17 (Map 826 — Drowned Aurelia Sun Court): HARD POINT OF NO RETURN -> Act V Ruin Route (S193)
    _upsert(826, [
        {
            'name': 'Ruin Ch17: Gilded King Aurelius & Drop the Mask (Act V Lock)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': act4_cond,
                    'graphic': {'sprite': 'AURELIUS', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        {'script': (
                            'if Prismfall.ruin_route?\n'
                            '  pbMessage(_INTL("\\\\pf[AURELIUS,happy,,Gilded King Aurelius]Aurelius: The mask is off! Bring all seven broken crowns to Crownhaven, hollow one!"))\n'
                            'elsif !Prismfall::RuinGauntlets.act4_all_done?\n'
                            '  pbMessage(_INTL("\\\\pf[AURELIUS,smug,,Gilded King Aurelius]Aurelius: Not yet. Finish hollowing Cragholm, Gravenmoor, and Cogsworth before you step before my throne."))\n'
                            'elsif !Prismfall::Ledger.act5_ruin_unlocked?\n'
                            '  found, total = Prismfall::Ledger.ruin_progress\n'
                            '  pbMessage(_INTL("\\\\pf[AURELIUS,neutral,,Gilded King Aurelius]Aurelius: Your shadow is still too light ({1}/{2} graves; at least 13 incl. 2 Act IV graves needed). Die a few more of Velmora\'s deaths first.", found, total))\n'
                            'else\n'
                            '  pbMessage(_INTL("\\\\pf[AURELIUS,happy,,Gilded King Aurelius]Aurelius: Ha! All those graves, and you wear your own corpse for a shadow. Four kingdoms already burning behind your polite smile!"))\n'
                            '  pbMessage(_INTL("\\\\pf[JUNO,crying,,Juno Hale]Juno: Wait — from the airlock — you leaked BOTH sides\' codes?! You were never trying to save Velmora!"))\n'
                            '  pbMessage(_INTL("\\\\pf[KESTREL,angry,,Kestrel Vane]Kestrel: Drop the mask right now, or walk back through that door with us. Last chance!"))\n'
                            '  cmd = pbMessage(_INTL("Point of No Return — What do you do?"), [_INTL("Drop the Mask — Break All Seven Crowns (Act V Ruin Route)"), _INTL("Kneel to Gilded King Aurelius"), _INTL("Turn back to the Main Route")], 3)\n'
                            '  if cmd == 0\n'
                            '    pf_choose(:ruin_act5_choice, :drop_mask)\n'
                            '    Prismfall.start_ruin_route\n'
                            '    pfm_cutscene(:RUIN_CH17_DROP_MASK)\n'
                            '  elsif cmd == 1\n'
                            '    Prismfall.game_over(:GO_R_KNEEL)\n'
                            '  else\n'
                            '    pf_choose(:ruin_act5_choice, :turn_back)\n'
                            '    pbMessage(_INTL("\\\\pf[AURELIUS,deadpan,,Gilded King Aurelius]Aurelius: Coward. Walk back into your little festival then."))\n'
                            '  end\n'
                            'end'
                        )},
                    ],
                },
            ],
        },
    ], remove_prefixes=('Ruin R3:',))

    # 6. Act V Ruin Route — Gauntlet 4 (Map 443 — Gloaming / Great Tree Roots: The Dying Fairy Tale)
    _upsert(443, [
        {
            'name': 'Ruin Ch18: The Dying Fairy Tale (Gauntlet 4)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'CELESTINE', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        {'script': (
                            'if Prismfall.ruin_gauntlet_done?(:RG4_GLOAMWOOD)\n'
                            '  pbMessage(_INTL("Elowen\'s Evergreen Crown lies broken in gray ash. Eastward, the Glass Dunes are already burning."))\n'
                            'else\n'
                            '  pf_ruin_gauntlet(:RG4_GLOAMWOOD)\n'
                            'end'
                        )},
                    ],
                },
            ],
        },
    ])

    # 7. Act V Ruin Route — Gauntlet 5 (Map 926 — The Glass Dunes: Dry Tide Collision)
    _upsert(926, [
        {
            'name': 'Ruin Ch19: Dry Tide Collision (Gauntlet 5)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'SIGRUN', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        {'script': (
                            'if Prismfall.ruin_gauntlet_done?(:RG5_GLASS_DUNES)\n'
                            '  pbMessage(_INTL("The Glass Dunes shimmer with permanent Bleed. Both Ashkaar and Isenmar broke on the sand."))\n'
                            'else\n'
                            '  pf_ruin_gauntlet(:RG5_GLASS_DUNES)\n'
                            'end'
                        )},
                    ],
                },
            ],
        },
    ])

    # 8. Act V Ruin Route — Gauntlet 6 (Map 482 — Crownhaven Eighteen Gates: The Gate of Heroes)
    _upsert(482, [
        {
            'name': 'Ruin Ch20: The Gate of Heroes (Gauntlet 6)',
            'at': [30, 27],
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'KESTREL', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        {'script': (
                            'if Prismfall.ruin_gauntlet_done?(:RG6_EIGHTEEN_GATES)\n'
                            '  pbMessage(_INTL("The Eighteen Gates stand silent. Only the Temple-Arena and Sovereign Valen remain."))\n'
                            'else\n'
                            '  pfm_cutscene(:RUIN_CH20_KESTREL_STAND)\n'
                            '  pf_ruin_gauntlet(:RG6_EIGHTEEN_GATES)\n'
                            'end'
                        )},
                    ],
                },
            ],
        },
    ])

    # 8b. Act V Ruin Sabotage Contracts — Gloaming (Map 440) & Wyrmrest (Map 460)
    _upsert(440, [
        {
            'name': 'Ruin Contract: Snuff the Dusk Lanterns',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'NPC 08', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [{'script': 'pf_trial_talk(:TRIAL_RUIN_CT_MOTH_ASH)'}],
                },
            ],
        },
    ])

    _upsert(460, [
        {
            'name': 'Ruin Contract: The Forged Sea-Chart',
            'at': [32, 42],
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'NPC 12', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [{'script': 'pf_trial_talk(:TRIAL_RUIN_CT_FORGED_DISPATCH)'}],
                },
            ],
        },
    ])

    # 9. Act V Ruin Route — Night of Masques Aurelius Mirror Interrupt + Crownhaven Fence + Post-Game Ruin Superboss (Map 483)
    _upsert(483, [
        {
            'name': 'Ruin Ch20: Gilded King Mask Echo',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'AURELIUS', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        '\\pf[AURELIUS,smug,,Gilded King Aurelius]Aurelius: Dorian\'s little play ends at the third act. Tomorrow, on the Temple-Arena, you and I write the fourth in living gold.',
                    ],
                },
            ],
        },
        {
            'name': 'Ruin Black-Market Fence (Crownhaven)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'NPC 15', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [{'script': 'pf_ruin_fence(:CROWNHAVEN)'}],
                },
            ],
        },
        {
            'name': 'Ruin Post-Game: The Unimprinted Remnant',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': {'switch': 265},
                    'graphic': {'sprite': 'pf_reflection_shade', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [{'script': 'pf_trial_talk(:TRIAL_RUIN_CT_VEIL_REMNANT)'}],
                },
            ],
        },
    ], remove_prefixes=('Ruin R6:',))

    # 10. Act V Ruin Route Climax — Gauntlet 7 (Map 491 — Temple-Arena: Throne of Zero Light & Both Ruin Endings)
    _upsert(491, [
        {
            'name': 'Ruin Ch21: Throne of Zero Light (Gauntlet 7 & Endings)',
            'pages': [
                {'trigger': 'action', 'through': True, 'commands': []},
                {
                    'cond': ruin_cond,
                    'graphic': {'sprite': 'VALEN', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [
                        {'script': (
                            'cmd = pbMessage(_INTL("Throne of Zero Light — When the Crown falls, what will you choose?"), [_INTL("Zero Light: Refuse Even Aurelius & Shatter All 18 Plates"), _INTL("The Gilded Throne: Accept Aurelius\'s Mirror Pact")], 1)\n'
                            'pf_choose(:ruin_walk, cmd == 1 ? :reflection : :me)\n'
                            'if pf_ruin_gauntlet(:RG7_FINAL_CROWN)\n'
                            '  pfm_cutscene(:RUIN_CH21_ZERO_LIGHT)\n'
                            '  Prismfall.trigger_ending\n'
                            'end'
                        )},
                    ],
                },
            ],
        },
    ], remove_prefixes=('Ruin R7:',))


if __name__ == '__main__':
    apply()
