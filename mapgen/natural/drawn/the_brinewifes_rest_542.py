"""The Brinewife's Rest (542), the Grey Saltings.
WHOSE          The Brinewife's, and whoever the marsh has had this week.
THIS MORNING   Put the chest up on another crate.
WHAT SHE'D RATHER YOU DIDN'T SEE   It isn't only other people it gets.
THE SHAPE      One long room, and one end of it's gone down.
THE THING      The sea's in the kitchen.  It comes in twice a month and the low end doesn't drain any more, so nothing she owns is on the floor: the bed's on crates, the stove's on crates, the stools are on the table.  There's a plank.
WHO ELSE       A Wooper, who has the low end.  It pays in company."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 20, 16
f = plan(W, H)
box(f, 'd', 3, 6, 15, 10); box(f, 'd', 5, 11, 15, 12)
h = Inside(W, H); h.room(f, dict(d=(DRIFT, lambda x, y: 942 + x % 2 + 8 * (y % 2), 3)), DRIFT)
# ---- the low end: where the water stops, a row at a time
WET = [(x, y) for y, a in ((6, 13), (7, 12), (8, 12), (9, 13), (10, 12), (11, 13), (12, 14)) for x in range(a, 16)]
NINE = {(0, 0): 936, (1, 0): 937, (0, 1): 944, (1, 1): 945}
def sea(x, y):
    """which bit of the pool goes here: it runs on under the walls, so only the dry side has an edge"""
    wet = lambda a, b: (a, b) in WET or a > 15 or b < 6 or b > 12
    u, v, l = wet(x, y - 1), wet(x, y + 1), wet(x - 1, y)
    if not l: return 936 if not u else 952 if not v else 944
    return 948 if not wet(x - 1, y - 1) else 940 if not wet(x - 1, y + 1) else 945
for x, y in WET: h.at(sea(x, y), (x, y))
for x in (14, 15): h.base[1:, 13, x] = 945, h.base[1, 13, x]; h.open[13, x] = True                 # and on under the near wall, where nobody can get to, so it needs no stop
h.shut(*[q for q in WET if q != (15, 6)])
# ---- what she owns, and what it's standing on
CRATE = lambda *at: [h.rows(x, y - 1, (2268,), (2276,)) for x, y in at]
CRATE((3, 8), (4, 8)); h.rows(3, 5, (4140, 4141), (4148, 4149), (4156, 4157))
CRATE((6, 6)); h.rows(6, 4, (2470,), (2478,)); CRATE((7, 6), (8, 6)); h.rows(7, 3, (4072, 4073), (4080, 4081), (4088, 4089))
CRATE((10, 7), (11, 7)); h.rows(10, 4, (4142, 4143), (4150, 4151), (4158, 4159))
h.rows(5, 9, (3544, 3545), (3552, 3553)); h.at(4077, (5, 9), (6, 9)); h.rows(3, 9, (2267,), (2275,))
# ---- the plank, and what's afloat
h.rows(13, 8, (4109,), (4117,), (4125,)); h.at(3683, (15, 10)); h.rows(15, 6, (3667,), (3675,)); h.lay(4118, 2, 2, 13, 3)
# ---- the way in
h.lay(408, 3, 1, 7, 12)
h.life('WOOPER', 14, 7, 'flies', [(14, 7)], face='left', why="has the low end.  It pays in company")
if __name__ == '__main__': done(h)
