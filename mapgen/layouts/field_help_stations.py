#!/usr/bin/env python3
"""Early-Chapter Velmora Guild Hire Stations (Gemini, 2026-12-22).

Places idempotent, tagged ('field_help_stations') guild station NPCs on early
Act I-II towns so players can hire coastal Lapras ferries before Surf (Badge 6)
and Gale Post Corviknight flights before Fly (Badge 8), using Claude's
068_FieldHelp.rb hire helpers via 073_FieldHelp_Guilds.rb:

  Coastal Bog-Ferrymen Charter Slips (pf_guild_ferry_station):
    - 100 Ferrow's Landing              @ (40, 46)  -> Saltmere / Ebbmouth / Mirefen
    - 146 Saltmere Harbour & Breakwater @ (82, 40)  -> Ferrow / Ebbmouth / Mirefen
    - 160 Ebbmouth                      @ (27, 42)  -> Ferrow / Saltmere / Mirefen
    - 220 Mirefen                       @ (12, 35)  -> Ebbmouth / Saltmere / Ferrow

  Gale Post Sky-Courier Roosts (pf_guild_roost_station):
    - 120 Briarwick                     @ (45, 26)  -> $250 flight to visited towns
    - 140 Saltmere                      @ (52, 25)  -> $200 flight to visited towns
    - 180 Lumen City - The Concourse    @ (23, 47)  -> $300 flight to visited towns
    - 200 Duneholt - Terrace Bazaar     @ (11, 22)  -> $350 flight to visited towns
    - 260 Ironreach                     @ (10, 14)  -> $400 flight to visited towns

All coordinates were BFS-verified via mapgen/reach.MapView on land tiles with
>= 3 open reachable neighbors and zero overlap with existing events.
All event names carry the 'RB ' prefix so reboot_retire.py --check stays clean.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL  # noqa: E402

TAG = 'field_help_stations'


def _station_event(name, at, sprite, direction, script):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': direction},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': script}],
        }],
    }


STATIONS = [
    # Coastal Ferry Slips (before Surf)
    ('100_ferrows_landing.yaml', 100, _station_event(
        'RB Guild Ferryman (Pier)', (40, 46), 'trainer_SAILOR', 'down',
        'pf_guild_ferry_station(:FERROW)'
    )),
    ('146_saltmere_harbour.yaml', 146, _station_event(
        'RB Guild Ferryman (Harbour)', (82, 40), 'trainer_SAILOR', 'left',
        'pf_guild_ferry_station(:SALTMERE)'
    )),
    ('160_ebbmouth.yaml', 160, _station_event(
        'RB Guild Ferryman (Quay)', (27, 42), 'trainer_SAILOR', 'down',
        'pf_guild_ferry_station(:EBBMOUTH)'
    )),
    ('220_mirefen.yaml', 220, _station_event(
        'RB Guild Ferryman (Mirefen)', (12, 35), 'trainer_SAILOR', 'down',
        'pf_guild_ferry_station(:MIREFEN)'
    )),

    # Gale Post Courier Roosts (before Fly)
    ('120_briarwick.yaml', 120, _station_event(
        'RB Gale Post Courier (Briarwick)', (45, 26), 'trainer_BIRDKEEPER', 'down',
        'pf_guild_roost_station("Briarwick", 250)'
    )),
    ('140_saltmere.yaml', 140, _station_event(
        'RB Gale Post Courier (Saltmere)', (52, 25), 'trainer_BIRDKEEPER', 'down',
        'pf_guild_roost_station("Saltmere", 200)'
    )),
    ('180_lumen_concourse.yaml', 180, _station_event(
        'RB Gale Post Courier (Lumen)', (23, 47), 'trainer_BIRDKEEPER', 'down',
        'pf_guild_roost_station("Lumen City", 300)'
    )),
    ('200_duneholt_terrace_bazaar.yaml', 200, _station_event(
        'RB Gale Post Courier (Duneholt)', (11, 22), 'trainer_BIRDKEEPER', 'down',
        'pf_guild_roost_station("Duneholt", 350)'
    )),
    ('260_ironreach.yaml', 260, _station_event(
        'RB Gale Post Courier (Ironreach)', (10, 14), 'trainer_BIRDKEEPER', 'down',
        'pf_guild_roost_station("Ironreach", 400)'
    )),
]


def main():
    for spec_file, mid, ev in STATIONS:
        SL.patch(spec_file, mid, [ev], tag=TAG)
    print(f'field_help_stations: patched {len(STATIONS)} guild hire stations across 9 towns')


if __name__ == '__main__':
    main()
