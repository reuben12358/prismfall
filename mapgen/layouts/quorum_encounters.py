#!/usr/bin/env python3
"""Place all 19 live Unseen Quorum post-game boss fights (Gemini, 2026-12-22).

Places idempotent, tagged ('quorum_encounters') RB-prefixed post-game events
for fights #1-#6 and #8-#20 (every fight built by Claude in quorum_teams.py
and Bosses 131; #7 Auditor Squad waits on Claude adding Halstead + Verity).

Each event:
  - Appears only after Post-Game unlocks (Switch 160 = true)
  - Calls pf_quorum_fight(num) (132_Boss_QuorumVoice.rb), which plays 071's
    pre-battle dialogue, sets the exact quorum_teams.py field, registers the
    exact v61/v98 partner for doubles (#6 Roman, #9 Marisol, #17 Reid, #18
    Mireya), starts TrainerBattle.start(:QUORUM_X, "Name", v), plays 071's
    post-battle line, sets pfm_set(:pg_quorum_N), and flips self-switch A.
  - Uses BFS-verified open land tiles (>= 4 open neighbors, >= 3 tiles from any
    warp/door) checked via mapgen/reach.MapView.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL  # noqa: E402

TAG = 'quorum_encounters'


def _quorum_event(num, label, at, sprite, direction='down'):
    script = (
        f'if pf_quorum_fight({num})\n'
        '  pbSetSelfSwitch(@event_id, "A", true)\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    return {
        'type': 'event',
        'name': f'RB Quorum #{num} {label}',
        'at': list(at),
        'pages': [
            # Page 0: hidden before post-game (Switch 160)
            {'trigger': 'action', 'through': True, 'commands': []},
            # Page 1: active post-game Quorum encounter
            {
                'cond': {'switch': 160},
                'graphic': {'sprite': sprite, 'dir': direction},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': script}],
            },
            # Page 2: defeated (steps aside)
            {'cond': {'self': 'A'}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    }


# (spec_file, map_id, fight_num, label, (x, y), charset, dir)
PLACEMENTS = [
    ('708_the_bride_grove.yaml',         708,  1, 'Envoy Calista',       (26, 27), 'trainer_QUORUM_CALISTA', 'down'),
    ('970_breakwater_reach.yaml',        970,  2, 'Envoy Kellen',        (32, 25), 'trainer_QUORUM_SOREN',   'down'),
    ('788_stonesleep.yaml',              788,  3, 'Envoy Calista',       (28, 25), 'trainer_QUORUM_CALISTA', 'down'),
    ('971_shatterglass_causeway.yaml',   971,  4, 'Envoy Mireya',        (38, 24), 'trainer_QUORUM_LYRA',    'down'),
    ('699_meridian_black_site.yaml',     699,  5, 'Envoy Dax',           (27, 27), 'trainer_QUORUM_DAX',     'down'),
    ('263_the_iron_pit.yaml',            263,  6, 'Envoy Dax',           (20, 17), 'trainer_QUORUM_DAX',     'down'),
    ('972_tide_vault_shoals.yaml',       972,  8, 'Envoy Kellen',        (40, 26), 'trainer_QUORUM_SOREN',   'down'),
    ('905_shardfall_isles.yaml',         905,  9, 'Envoy Kellen',        (18, 37), 'trainer_QUORUM_SOREN',   'down'),
    ('768_the_dreaming_quarter.yaml',    768, 10, 'Envoy Calista',       (34, 26), 'trainer_QUORUM_CALISTA', 'down'),
    ('860_the_gloamwood.yaml',           860, 11, 'Envoy Mireya',        (52, 32), 'trainer_QUORUM_LYRA',    'down'),
    ('308_whalebone_keep_ice_vault.yaml',308, 12, 'Envoy Kellen',        (16, 13), 'trainer_QUORUM_SOREN',   'down'),
    ('783_duneholt_undersands.yaml',     783, 13, 'Envoy Dax',           (28, 20), 'trainer_QUORUM_DAX',     'down'),
    ('974_ashen_atoll.yaml',             974, 14, 'Arch-Auditor Falk',   (39, 27), 'trainer_QUORUM_ROWE',    'down'),
    ('746_stormwatch_spire_roof.yaml',   746, 15, 'Envoy Dax',           (15, 14), 'trainer_QUORUM_DAX',     'down'),
    ('975_starfall_observatory.yaml',    975, 16, 'Envoy Mireya',        (36, 28), 'trainer_QUORUM_LYRA',    'down'),
    ('976_the_unfiled_vault.yaml',       976, 17, 'Kellen and Calista',  (32, 44), 'trainer_QUORUM_SOREN',   'down'),
    ('976_the_unfiled_vault.yaml',       976, 18, 'Envoy Dax',           (32, 32), 'trainer_QUORUM_DAX',     'down'),
    ('976_the_unfiled_vault.yaml',       976, 19, 'Arch-Auditor Falk',   (32, 20), 'trainer_QUORUM_ROWE',    'down'),
    ('977_the_nineteenth_dais.yaml',     977, 20, 'Arch-Auditor Falk',   (25, 26), 'trainer_QUORUM_ROWE',    'down'),
]


def main():
    by_map = {}
    for spec_file, mid, num, label, at, sprite, direction in PLACEMENTS:
        by_map.setdefault((spec_file, mid), []).append(_quorum_event(num, label, at, sprite, direction))
    for (spec_file, mid), evs in by_map.items():
        SL.patch(spec_file, mid, evs, tag=TAG)
    print(f'quorum_encounters: patched {len(PLACEMENTS)} Quorum fights across {len(by_map)} maps')


if __name__ == '__main__':
    main()
