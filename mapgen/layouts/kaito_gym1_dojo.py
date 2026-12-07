#!/usr/bin/env python3
"""layouts/kaito_gym1_dojo.py — Map 111: Accord Proving Ring (Kaito Ren's New Gym 1 Sunlit Dojo, Grand Map v2).
Built for the 2026-12-07 Story Reboot:
  - Neutral matchup Gym 1 (Fighting, Cap 20, simple & welcoming).
  - Features Kaito Ren at the elevated north ring dais beside his 5-Ball Veteran-Swap Rack
    (`pf_kaito_ball_rack`) and open mat positions for his 5-Ball Veteran-Swap Advanced Animation
    (keeping veteran Ace Sawk [Sturdy] unaffected!).
  - 21x17, TS 59 PF Rejuv Manor, parent: 100 (Ferrow's Landing), depthkit wall AO & shadows.
"""
import os
import sys
import numpy as np
import yaml

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
LAY_DIR = os.path.join(HERE, 'layouts')
if LAY_DIR not in sys.path:
    sys.path.insert(0, LAY_DIR)

import rcompose as RC
import rkit as K
import depthkit as DK
from cavekit import FLOOR, TER
import batch6c_war_fortresses as B6C

SPEC_DIR = os.path.join(HERE, 'specs')
RAW_DIR = os.path.join(HERE, 'data', 'raw')
TID_MANOR = 59
P1 = B6C.P1


def build_111():
    W, H = 21, 17
    h = B6C.NordicKeep(W, H, seed=11101, tid=TID_MANOR)
    Rb = h.room_box

    # Sculpted two-tier sunlit Dojo hall
    Rb(4, 2, 16, 7, TER, 'T', 'T')        # Elevated North Proving Dais (floor y=4..6, stair y=7..9)
    Rb(2, 8, 18, 14, FLOOR, 'T', 'T')     # Main Sparring Ring Floor (floor y=10..14)
    h.box(8, 13, 12, 15, FLOOR)           # Centered South Entry Alcove (exits 9..11, 15)

    # Corner chamfers for architectural silhouette
    h.mass_at([(2, 8), (18, 8), (2, 14), (18, 14), (4, 2), (16, 2)])

    # Wide 3-tile Dojo stair ascending to Kaito's Dais
    h.stairs(9, 7, w=3, n=3, c='.')
    h.plan_cliffs(rows=3)

    # Warm honey timber & deep walnut Dojo mat contrast
    h.hall_floor(4, 4, 16, 7, 'planks')
    h.hall_floor(3, 10, 17, 14, 'walnut')
    h.hall_floor(8, 13, 12, 15, 'slate')
    h.rug('R', 7, 10, 13, 14, medallion=True)   # Center Sparring Mat
    h.rug('B', 7, 4, 13, 6, medallion=False)    # Kaito's Proving Dais Mat

    # Architectural Dojo framing: tall sunlit north windows, Accord banners, warm sconces, timber pillars
    for wx in (7, 10, 13):
        h.on('mn_window', wx, 2)
    for bx in (5, 15):
        h.on('fw_ban_i', bx, 2)
    for py in (10, 13):
        h.on('nr_col', 3, py)
        h.on('nr_col', 17, py)
    for sx, sy in ((5, 4), (15, 4), (4, 9), (16, 9)):
        h.late.append((2, sx, sy, P1('mn_sconce')))
    h.on('mn_chandelier', 9, 10, z=2)

    h.paint()
    Lr = RC.resolve(h.L, TID_MANOR)
    import ruin_route as RR
    RR._apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(9, 15), (10, 15), (11, 15), (9, 14), (10, 14), (11, 14)])
    pillar_boxes = [(3, py, 1, 2) for py in (10, 13)] + [(17, py, 1, 2) for py in (10, 13)]
    Lr, sh111 = DK.apply_cast_shadows(
        Lr, TID_MANOR,
        building_rects=pillar_boxes,
        avoid_pts=[(9, 15), (10, 15), (11, 15), (10, 4), (12, 4)],
        auto_detect=False,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=False,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [111 Grand v2 depthkit] shadows={sh111["total"]}')

    E = []
    # South exit warps paired cleanly with Ferrow's Landing (100) Accord Proving Ring door via FL_DOJO
    for i, x in enumerate((9, 10, 11)):
        E.append({
            'type': 'exit',
            'name': f'Dojo Exit {i + 1}',
            'at': [x, 15],
            'link': 'FL_DOJO',
            'arrive': [10, 14, 'up'],
            'se': 'Door exit',
        })

    # Gym Guide at entry
    E.append({
        'type': 'event',
        'name': 'Dojo Guide',
        'at': [7, 13],
        'pages': [{'graphic': {'sprite': 'NPC 01', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [
                       'Dojo Guide: Welcome to the Accord Proving Ring, challenger!',
                       'Dojo Guide: Warden Kaito fights Fighting-types — fair and neutral into Grass, Fire, and Water alike.',
                       'Dojo Guide: If you have zero seals, watch his Poké Ball rack closely. He never breaks a rookie under a master\'s hammer!',
                   ]}],
    })

    # Two simple, welcoming Dojo pupils flanking the ring
    E.append({
        'type': 'event',
        'name': 'Dojo Pupil Kenji',
        'at': [5, 11],
        'pages': [{'graphic': {'sprite': 'NPC 05', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [
                       'Kenji: Kaito taught us one rule first: stand up, breathe, and read your partner\'s stance.',
                   ]}],
    })
    E.append({
        'type': 'event',
        'name': 'Dojo Pupil Maren',
        'at': [15, 11],
        'pages': [{'graphic': {'sprite': 'NPC 06', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [
                       'Maren: Kaito\'s veteran Sawk ties its black belt before every match. Even his young Riolu copies the knot!',
                   ]}],
    })

    # Kaito's veteran Ace Sawk standing guard on the Proving Dais!
    E.append({
        'type': 'event',
        'name': 'Kaito Sawk',
        'at': [8, 4],
        'pages': [{'graphic': {'sprite': 'Followers/SAWK', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [
                       'Sawk tightens its black belt with a sharp snap and bows crisply toward you.',
                   ]}],
    })

    # Kaito's young trainee Riolu copying Sawk's stance beside Maren!
    E.append({
        'type': 'event',
        'name': 'Dojo Riolu',
        'at': [14, 11],
        'pages': [{'graphic': {'sprite': 'Followers/RIOLU', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [
                       'Riolu tilts its head, its aura sensors twitching softly as it sniffs the air around you.',
                   ]}],
    })

    # Kaito's 5-Ball Veteran-Swap Rack prop (pf_kaito_ball_rack) right beside Kaito!
    E.append({
        'type': 'event',
        'name': 'Kaito Ball Rack',
        'at': [12, 4],
        'pages': [{'graphic': {'sprite': 'pf_kaito_ball_rack', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [
                       'A polished timber rack holding five veteran Poké Balls alongside five blue-trimmed rookie training balls.',
                   ]}],
    })

    # Warden Kaito Ren (Gym 1 — Fighting, Cap 20, 5-Ball Veteran-Swap Animation + Gym 1 Battle!)
    kaito_rb = (
        'if $player && !Prismfall.has_badge?(1)\n'
        '  pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: Zero seals. You don\'t temper new iron under a master\'s hammer."))\n'
        '  pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: Five veterans step back. Five young trainees step in — except Sawk. He wants to see if you stand back up."))\n'
        '  PrismfallCutscenes.kaito_veteran_swap(@event_id) if defined?(PrismfallCutscenes) && PrismfallCutscenes.respond_to?(:kaito_veteran_swap)\n'
        '  if Prismfall.gym_battle(1, lose_text: "Good stance! You stood right back up — that\'s what counts.")\n'
        '    pbMessage(_INTL("\\\\pf[KAITO,happy]Kaito: Well fought, challenger! Even Riolu couldn\'t take its eyes off your Aura."))\n'
        '    Prismfall.award_badge(1)\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: Good stance, challenger. Keep standing up — you\'re going to need it on the road north."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Warden Kaito Ren',
        'at': [10, 4],
        'pages': [{'graphic': {'sprite': 'trainer_LEADER_KAITO', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': kaito_rb}]}],
    })

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '111.npy'), Lr.astype(np.int16))
    spec = {
        'id': 111,
        'name': 'Accord Proving Ring',
        'parent': 100,
        'tileset': TID_MANOR,
        'width': W,
        'height': H,
        'outdoor': False,
        'show_area': True,
        'map_position': [0, 7, 14],
        'field': 'COLOSSEUM',
        'tone': [8, 4, -4, 0],
        'bgm': 'Gym - Warden Hall',
        'bgs': '',
        'raw': 'data/raw/111.npy',
        'events': E,
    }
    out = os.path.join(SPEC_DIR, '111_accord_proving_ring.yaml')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('# Map 111 — Accord Proving Ring (Gym 1: Kaito Ren, Cap 20, Grand Map v2)\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/111_accord_proving_ring.yaml and data/raw/111.npy', Lr.shape)


if __name__ == '__main__':
    build_111()
