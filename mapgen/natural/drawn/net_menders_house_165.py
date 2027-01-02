"""The Net-mender's House (165).
WHOSE          Hers, and forty years of string.
THIS MORNING   Got out of it, more or less.
WHAT SHE'D RATHER YOU DIDN'T SEE   She's not certain where the table is.
THE SHAPE      One room in a tin shed.
THE THING      The net.  It's one net.  It's bigger than the house, so it's been folded: along the back wall, across in front of the bed, and along by the door, and you walk up the folds to get to her.
WHO ELSE       A Krabby, behind it, that came in with Tuesday's.  It's been told she'll get to it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 10, 9
f = plan(W, H)
box(f, 'n', 1, 3, 8, 7); box(f, 'n', 4, 8, 8, 8)
h = Inside(W, H); h.room(f, dict(n=(BLUESTEEL, 513)), BLUESTEEL)
def net(y, x0, x1): h.rows(x0, y, (3000,) + (3001,) * (x1 - x0 - 1) + (3002,)); h.shut(*[(x, y) for x in range(x0, x1 + 1)])
# ---- what's hers.  You can see it through the holes
h.lay(4134, 2, 2, 1, 3); h.floor(4150, (1, 5)); h.floor(4151, (2, 5)); h.rows(4, 3, (4464, 4466), (4472, 4474)); h.at(3664, (5, 3)); h.at(4541, (4, 3)); h.rows(8, 2, (2358,), (2366,))
# ---- the net: along the back, across the front of the bed, along by the door
net(1, 1, 7); net(2, 1, 7); net(5, 1, 5); net(7, 1, 3)
h.at(3664, (8, 7)); h.rows(8, 5, (3667,), (3675,))
h.lay(408, 3, 1, 5, 8)
h.life('KRABBY', 3, 4, 'flies', [(3, 4)], face='down', turns=False, why="came in with Tuesday's.  It's been told she'll get to it")
if __name__ == '__main__': done(h)
