"""The Cutter's House (125), Briarwick.
WHOSE          The Cutter's.  He cuts dead ones.  He lives in a live one, and it's the only one he's ever asked.
THIS MORNING   Moved the table again.
WHAT HE'D RATHER YOU DIDN'T SEE   The tree's winning.
THE SHAPE      What the tree left: low, lopsided, a lump of root in it here and there.  The floor's the ground.
THE THING      There's not one nail in the walls.  Everything he owns is leaning on them.  And there's a young one coming up through the floor, more or less where you'd put a table, so he's shoved all the furniture down the other end.
WHO ELSE       A Bidoof, who's been told.  Dead ones only."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 20, 16
f = plan(W, H)
for y, a, b in ((5, 9, 11), (6, 4, 13), (7, 3, 13), (8, 3, 13), (9, 2, 13), (10, 2, 13), (11, 3, 11), (12, 5, 9)): f[y, a:b + 1] = 'd'
h = Inside(W, H); h.room(f, dict(d=(BOARDS, 480)), BOARDS)
# ---- four of them, and no nails
h.rows(4, 4, (4869,), (4877,)); h.rows(5, 4, (4870,), (4878,)); h.rows(6, 4, (3669,), (3677,)); h.rows(7, 4, (4871,), (4879,))
# ---- the one that came up
h.rows(5, 7, (4534, 4535), (4542, 4543), (4550, 4551))
# ---- the other end, which is where he lives now: stove, barrel, bed, table, in that order, and you get into the one over the other
h.rows(9, 4, (2470,), (2478,)); h.rows(10, 4, (3667,), (3675,))
h.lay(4098, 3, 4, 11, 5); h.lay(4074, 3, 3, 10, 8); h.at(4537, (11, 9)); h.at(4077, (9, 10), (13, 10))
# ---- dead ones
h.lay(4826, 2, 2, 2, 9); h.rows(3, 7, (4101,)); h.at(3439, (4, 11))
# ---- the way in
h.lay(408, 3, 1, 6, 12)
h.life('BIDOOF', 4, 9, 'flies', [(4, 9)], face='right', why="has been told.  Dead ones only.  It isn't doing anything.  It's only looking")
if __name__ == '__main__': done(h)
