"""Skyport Customs (959), Lumen.
WHOSE          The Sallow Line's, and whoever's running late.
THIS MORNING   Stamped one stub.
WHAT THEY'D RATHER YOU DIDN'T SEE   The scale.
THE SHAPE      One bright little hall: a counter at the back, a door at the front, and not enough room in between.
THE THING      There's one scale.  Everything over forty pounds has to go on it.  There's a Snorlax on it, asleep, with a boarding tag.  It's been there since Tuesday.  It's the envoy's.  It's down as hand luggage.
WHO ELSE       A Magnemite, loose, by the compass desk."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 17, 11
f = plan(W, H)
box(f, 'c', 1, 3, 15, 8); box(f, 'c', 7, 9, 15, 10)
h = Inside(W, H); h.room(f, dict(c=(BLUEPANEL, 497)), BLUEPANEL)
# ---- the counter
h.rows(6, 3, (5952, 0, 0, 0, 5955), (5960, 5962, 5961, 5962, 5963))
# ---- the board and the map
h.lay(5795, 3, 2, 2, 1); h.at(3429, (12, 2)); h.at(3430, (13, 2)); h.at(3431, (14, 2)); h.at(2028, (8, 1))
# ---- THE SCALE, and who's on it
h.lay(960, 3, 3, 3, 6); h.shut((3, 7), (5, 7), (4, 8), (4, 6), (3, 6), (5, 6), (3, 8), (5, 8))
# ---- what's waiting for it
h.rows(1, 7, (7486, 7487), (7494, 7495)); h.at(5580, (1, 6), (1, 5), (6, 8))
# ---- the seats, which are taken
h.lay(5581, 3, 2, 13, 5); h.at(5580, (13, 6), (14, 6), (15, 6)); h.at(5580, (14, 10), (15, 10), (13, 10), (15, 9), (14, 9))
# ---- the compass desk
h.rows(14, 3, (3356, 3357), (3364, 3365)); h.at(3436, (14, 3)); h.at(3455, (10, 1))
h.lay(408, 3, 1, 7, 10)
h.life('SNORLAX', 4, 7, 'sleeps', face='down', why="is the envoy's.  It's down as hand luggage.  It's been there since Tuesday, and nothing's been weighed since")
h.life('MAGNEMITE', 15, 3, 'flies', [(15, 3), (12, 4), (11, 6)], face='left', why="is loose")
if __name__ == '__main__': done(h)
