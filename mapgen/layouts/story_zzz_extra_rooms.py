#!/usr/bin/env python3
"""The six optional rooms as built (Gemini's maps 940-945, layouts/extra_puzzles.py) kept to their proofs
(mapgen/puzzles/extra.py, design/PUZZLES_EXTRA.md). Claude, 2026-12-20.

Walking the built rooms (tools/audit/extra_rooms.py) found three that the map's floor made easier than proved:
  * X3 the Shelf Ledger (941): the north gallery joins the five aisles, so one open aisle reaches every lever
    (4 moves, not 6). A second gate at each aisle's north mouth (y 6) closes it from both ends, as the proof has it;
    they are Gemini's own Shelf Gate pages, so the room's sync opens and shuts them with the south ones.
  * X2 the Seven Crystals (942): the cave floor runs round both colour gates and the seal (all seven crystals and
    the chest were in reach at the start). Ten crystal outcrops close the gaps: the alcoves open only through
    their gates, the sanctuary only through the seal.
  * X4 the Cracked Glyph (944): the porch cell west of the threshold makes a second way onto the glyph (7 complete
    walks, not the proof's 1). Rubble closes it.
These are events (the floor is Gemini's): when she redraws a room with the walls in place, its entry here goes.

    python3 -I layouts/story_zzz_extra_rooms.py && python3 -I build.py 941 942 944 --no-preview
"""
import copy
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import page, ev

TAG = 'extra_rooms'
AISLE_X = [4, 7, 10, 13, 16]     # X3's aisles (layouts/extra_puzzles.py build_941), two cells wide


def say(line):
    return {'script': 'pbMessage(_INTL("%s"))' % line}


def solid(name, at, sprite, line):
    return ev(name, at, page([say(line)], sprite, 'down'))


def shelf_gates():
    """north-mouth gates: copies of Gemini's 'Shelf Gate i_dx' pages (the sync matches /^Shelf Gate (\\d)/)"""
    path = os.path.join(SL.HERE, 'specs', '941_x3_shelf_ledger.yaml')
    doc = yaml.safe_load(open(path, encoding='utf-8'))
    src = {e['name']: e for e in doc['events']}
    out = []
    for i, ax in enumerate(AISLE_X, 1):
        for dx in (0, 1):
            g = src['Shelf Gate %d_%d' % (i, dx)]
            pages = [{k: v for k, v in copy.deepcopy(p).items() if k != 'story'} for p in g['pages']]
            out.append({'type': 'event', 'name': 'Shelf Gate %d_n%d' % (i, dx), 'at': [ax + dx, 6], 'pages': pages})
    return out


OUTCROP = "A crystal outcrop, too sharp to squeeze past."
X2_WALLS = [(4, 9), (7, 9),                       # the west alcove: only through Green Gate g2 (5-6, 9)
            (9, 9), (10, 9), (12, 9), (13, 9),    # the sanctuary: only through the Crystal Seal (11, 9)
            (14, 7), (14, 8),                     # the sanctuary and the east alcove apart
            (17, 9), (18, 9)]                     # the east alcove: only through Blue Gate g1 (15-16, 9)


def main():
    SL.patch('941_x3_shelf_ledger.yaml', 941, shelf_gates(), tag=TAG)
    SL.patch('942_x2_seven_crystals.yaml', 942,
             [solid('Crystal outcrop %d_%d' % c, c, 'Object rock', OUTCROP) for c in X2_WALLS], tag=TAG)
    SL.patch('944_x4_cracked_glyph.yaml', 944,
             [solid('Porch rubble', (11, 11), 'Object rock', "Fallen rubble. The only way onto the glyph is straight ahead.")],
             tag=TAG)
    print('story_zzz_extra_rooms: 10 north gates on 941, %d outcrops on 942, the porch rubble on 944' % len(X2_WALLS))


if __name__ == '__main__':
    main()
