"""The Saltmere Harbour Office (143).
WHOSE          The harbourmaster's, and when there's a ship due, everybody's.
THIS MORNING   Polished the glass.
WHAT HE'D RATHER YOU DIDN'T SEE   That he waits till they're sitting down.
THE SHAPE      A long room with the middle of it pushed out over the water, in glass.
THE THING      The seats.  They're out of the old playhouse.  This is a theatre town: nobody in it can watch a ship come in standing up.  "Legion barge expected.  Do not stare."
WHO ELSE       A Chatot, which does the announcements."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 23, 17
WAIVE = ((14, 8),)                                                                          # the grant machine.  It's all here, three squares of it; the story's own square goes over the first
f = plan(W, H)
box(f, 'o', 3, 5, 19, 11); box(f, 'o', 7, 4, 14, 4); box(f, 'o', 9, 12, 19, 13)
h = Inside(W, H); h.room(f, dict(o=(BLUEPANEL, 481)), BLUEPANEL)
# ---- the glass
h.lay(2086, 2, 2, 7, 2); h.lay(2086, 2, 2, 9, 2); h.lay(2086, 2, 2, 11, 2); h.lay(2086, 2, 2, 13, 2)
h.rows(8, 4, (6070,), (6078,)); h.rows(13, 4, (6071,), (6079,))
# ---- his counter, and the board
h.lay(7120, 3, 2, 10, 6); h.rows(10, 8, (4887,), (4895,))
# ---- the clerk.  Manifests to the left.  Complaints to the right
h.lay(4779, 3, 2, 14, 7); h.lay(3958, 2, 2, 17, 5); h.lay(3958, 2, 2, 18, 6); h.lay(3958, 2, 2, 17, 8); h.at(4790, (13, 8))
# ---- seized
h.lay(4128, 4, 4, 3, 5)
# ---- the house
h.lay(4428, 3, 2, 6, 9); h.lay(4428, 3, 2, 6, 10); h.lay(4428, 3, 2, 12, 9); h.lay(4428, 3, 2, 15, 9); h.lay(4428, 3, 2, 12, 10); h.lay(4428, 3, 2, 15, 10)
h.lay(4730, 2, 2, 3, 3); h.lay(1990, 2, 2, 17, 3); h.rows(19, 12, (2287,), (2295,)); h.at(5580, (18, 13))
h.lay(408, 3, 1, 10, 13)
h.life('CHATOT', 12, 7, 'flies', [(12, 7)], face='down', turns=False, why="does the announcements.  It used to be at the playhouse too, and it still does the interval bell")
if __name__ == '__main__': done(h)
