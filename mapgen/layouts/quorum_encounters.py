#!/usr/bin/env python3
"""Place the twenty Unseen Quorum post-game boss fights (Gemini, 2026-12-22; #7 and the sections by Claude).

Places idempotent, tagged ('quorum_encounters') RB-prefixed post-game events
for fights #1-#20 (teams: quorum_teams.py; bosses: Bosses 131 and 132).

Each event:
  - Stands there only while its section of the Glass Horizon is the one to do (Condition: glass_fight(num))
  - Calls pf_quorum_fight(num) (132_Boss_QuorumVoice.rb), which plays the section (Trials 147): its opening, the
    fight with its partner and field, the lines after it, the legend it was over, and the quest log's next step
  - Uses BFS-verified open land tiles (>= 4 open neighbors, >= 3 tiles from any
    warp/door) checked via mapgen/reach.MapView.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL  # noqa: E402

TAG = 'quorum_encounters'


# glass_fight(n) (Trials 147): the fight's section is the one to do and the fight isn't won yet. A villain from Episode 6
# isn't on the map in Episode 1, and one who has lost has gone (Claude, 2026-12-22, REVIEW 26).


def _quorum_event(num, label, at, sprite, direction='down'):
    return {
        'type': 'event',
        'name': f'RB Quorum #{num} {label}',
        'at': list(at),
        'pages': [
            # Page 0: nobody there, before the section and after it
            {'trigger': 'action', 'through': True, 'commands': []},
            # Page 1: the section's own time
            {
                'cond': {'switch': 160},
                'graphic': {'sprite': sprite, 'dir': direction},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'comment': f'Condition: glass_fight({num})'}, {'script': f'pf_quorum_fight({num})'}],
            },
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
    ('900_hallow_strait.yaml',           900,  7, 'Auditor Halstead',    (16, 46), 'trainer_DIRECTORATE_RECON', 'right'),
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
