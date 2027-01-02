"""The Two Hearths (573), Frostwick.
WHOSE          Brannagh's, from Elowen, as far as the join in the floor; and Halvard's, from Isenmar, from there on.
THIS MORNING   Two breakfasts.
WHAT THEY'D RATHER YOU DIDN'T SEE   They're the same breakfast.
THE SHAPE      Two longhouses, end to end, with the wall between them knocked out.  You can see where it was.
THE THING      One table, from her fire to his.  It's two tables.  They were measured separately.  There's a step in the middle of it, and you can't put a mug down there, and that's the only place either of them will let you sit.
WHO ELSE       A Growlithe at her fire and a Spheal at his.  They've never spoken either."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 27, 18
f = plan(W, H)
box(f, 'e', 2, 5, 13, 12); box(f, 'i', 14, 5, 24, 12); box(f, 'e', 10, 13, 13, 14); box(f, 'i', 14, 13, 17, 14)
h = Inside(W, H); h.room(f, dict(e=(TIMBER, 512, 3), i=(BOARDS, 506, 3)), BOARDS)
FIRE = ((4752, 4753, 4754), (4760, 0, 4762), (4768, 0, 4770))
h.floor(472, (6, 3), (6, 4), (20, 3), (20, 4))
# ---- hers: applewood, curtains, a cloth on it
h.rows(5, 2, *FIRE); h.rows(6, 3, (4426,), (4434,)); h.lay(2043, 3, 2, 2, 2); h.lay(2043, 3, 2, 8, 2)
h.rows(5, 9, (5472,) + (5473,) * 7 + (5474,), (5488,) + (5489,) * 7 + (5490,))
h.at(4537, (6, 9), (9, 9), (11, 9)); h.at(4549, (8, 9)); h.at(4541, (7, 9), (10, 10)); h.at(4545, (12, 9)); h.at(4396, (5, 9))
h.rows(2, 4, (4164, 4165), (4172, 4173), (4180, 4181)); h.at(3561, (6, 11), (8, 11), (10, 11))
# ---- his: whale oil, a rod, and a bare board
h.rows(19, 2, *FIRE); h.rows(20, 3, (4426,), (4434,)); h.rows(23, 4, (4822,), (4830,)); h.rows(24, 4, (4823,), (4831,)); h.rows(24, 5, (4823,), (4831,)); h.at(3664, (24, 8)); h.rows(23, 11, (2267,), (2275,)); h.rows(24, 11, (2268,), (2276,)); h.rows(16, 3, (4060, 4061), (4068, 4069))
h.rows(14, 10, (4440,) + (4441,) * 6 + (4442,), (4456,) + (4457,) * 6 + (4458,))
h.at(4537, (16, 10), (18, 10), (20, 10)); h.at(4396, (17, 10), (21, 10)); h.at(4406, (15, 10)); h.at(3564, (16, 12), (18, 12), (20, 12))
# ---- up to the beds, which are in both
h.rows(11, 3, (2289, 2290), (2297, 2298), (2305, 2306))
h.rows(2, 11, (3672,), (3680,)); h.rows(3, 11, (3672,), (3680,))
# ---- the porch, which is both of theirs, and they've each swept half
h.rows(10, 13, (4101,)); h.at(3561, (10, 14)); h.rows(17, 12, (4870,), (4878,)); h.at(3564, (17, 14))
h.lay(408, 3, 1, 12, 14)
h.life('GROWLITHE', 8, 5, 'flies', [(8, 5)], face='left', why="has the good side of her fire, and its back to the other one")
h.life('SPHEAL', 18, 5, 'flies', [(18, 5)], face='right', why="has the good side of his, and its back to hers")
if __name__ == '__main__': done(h)
