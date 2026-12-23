#!/usr/bin/env python3
"""The people in the seats at the Festival (Claude, 2026-12-23; plugins/Prismfall Core/087_FestivalStands.rb).

The Altar Stage (491) was an empty hall. One event a person along the arena's south side, both sides of the carpet, where the
camera can see them from the ring; each is there while the plugin says so (`Condition: in_stands(:MINA)`), from the first round
until the floor goes. What they shout, and when they jump and run, is the plugin's.

    python3 -I layouts/story_zzz_festival_stands.py && python3 -I build.py 491 --no-preview
    Order: after story_reboot_ch19.py; it touches nothing but its own events. Test: tools/harness/run_festival_web.rb
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import page, ev
from story_reboot_ch19 import AT
from story_zzz_early_faces import spec_of

TAG = 'festival_stands'
# who, seat, sprite. The front row is people everybody has met; behind them, the ones you'd have had to go out of your way for
SEATS = [
    ('SKIPPER', (4, 16), 'NPC 12'), ('HASK', (5, 16), 'trainer_SAILOR'), ('EDDA', (6, 16), 'NPC 14'), ('TIBB', (7, 16), 'NPC 05'),
    ('GRAN', (8, 16), 'NPC 23'), ('MINA', (9, 16), 'MINA'), ('NURSE', (10, 16), 'NPC 16'),
    ('LUMEN', (14, 16), 'NPC 02'), ('PERRIN', (15, 16), 'NPC 09'), ('MINER', (16, 16), 'trainer_HIKER'), ('UNCLE', (17, 16), 'NPC 18'),
    ('GIRL', (18, 16), 'trainer_TWINS'), ('GIRL', (19, 16), 'Followers/SKIDDO'), ('CLERK', (20, 16), 'trainer_MERIDIAN_AGENT_F'),
    ('SOLDIERS', (4, 15), 'trainer_ASHKAAR_OFFICER'), ('SOLDIERS', (5, 15), 'trainer_ISENMAR_OFFICER'), ('ORCHARD', (6, 15), 'NPC 06'), ('BAKER', (7, 15), 'NPC 11'),
    ('OCTAVE', (17, 15), 'trainer_OCTAVE_SINGER'), ('HERDER', (18, 15), 'NPC 20'), ('WOOPER', (19, 15), 'Followers/WOOPER'), ('WOOPER', (20, 15), 'Followers/WOOPER'),
]


def stands():
    out, seen = [], {}
    for who, at, sprite in SEATS:
        seen[who] = seen.get(who, 0) + 1
        name = 'RB Stands: ' + who + (' %d' % seen[who] if seen[who] > 1 else '')
        out.append(ev(name, at, page([]), page([{'comment': 'Condition: in_stands(:%s)' % who}], sprite, 'up', cond=AT(1), through=True, step=sprite.startswith('Followers/')),
                      page([], cond=AT(5))))
    return out


def main():
    SL.patch(spec_of(491), 491, stands(), tag=TAG)
    print('story_zzz_festival_stands: 491 (%d seats)' % len(SEATS))


if __name__ == '__main__':
    main()
