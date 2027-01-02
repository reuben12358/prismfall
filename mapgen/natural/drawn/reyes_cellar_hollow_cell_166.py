"""The Reyes Cellar (166), under the Reyes House.  A Hollow cell.
WHOSE          It was their dad's workshop.  His son's given it to the cell.
THIS MORNING   Packing.
WHAT THEY'D RATHER YOU DIDN'T SEE   The toys.  They were down here when he was working, the two of them, and that's still their corner, and Teo's been sleeping in it.
THE SHAPE      The vault that holds the mill-race up, with his forge in the big arch of it, and a step to the stair.
THE THING      His tools.  There's a resistance in here, with maps and wire and two cans of paint, and it's been packed in round a dead man's workbench, and nobody's moved a thing on it.
WHO ELSE       Nobody.  They're hiding."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 17, 13
WAIVE = ((0, 0),)                                                                           # where the story keeps the order things happen in.  It's off in the dark
f = plan(W, H)
box(f, 'v', 2, 3, 12, 9); box(f, 'v', 2, 10, 6, 11); box(f, 'v', 13, 4, 15, 8)
h = Inside(W, H); h.room(f, dict(v=(MAUVEBRICK, 511)), MAUVEBRICK)
# ---- the forge, cold, and the three of them on the hood of it
h.rows(2, 0, (1344, 1345, 1346, 1347, 1348), (1352, 1353, 1354, 1355, 1356), (1360, 1361, 1362, 1363, 1364))
h.rows(4, 3, (3824, 3825, 3826)); h.at(3462, (6, 3))
# ---- what was his
h.rows(2, 2, (4869, 4870), (4877, 4878)); h.lay(4464, 3, 2, 2, 5); h.at(3016, (2, 5)); h.at(4867, (3, 5)); h.at(3175, (4, 5))
# ---- what's theirs
h.lay(3276, 3, 2, 7, 1); h.lay(4730, 2, 2, 10, 1)
h.lay(4074, 3, 3, 8, 5); h.at(3664, (8, 6)); h.at(4790, (9, 6)); h.at(3664, (10, 6))
h.rows(6, 4, (4838,), (4846,)); h.rows(7, 8, (4838,), (4846,))
h.lay(4128, 4, 4, 12, 5); h.at(5580, (10, 9))
# ---- the corner that was the children's, and who's been sleeping in it
h.lay(4408, 2, 2, 2, 10); h.rows(4, 10, (4427,), (4435,)); h.lay(2586, 2, 3, 5, 9); h.rows(2, 7, (2268,), (2276,))
# ---- the stair.  The square at the foot of it's the way up, so you can stand on it
h.lay(2284, 3, 3, 13, 1); h.at(1434, (13, 3)); h.open[3, 13] = True
if __name__ == '__main__': done(h)
