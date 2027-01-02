"""The Saltmere Lantern House (148).
WHOSE          Sister Hollin's.  She came for the quiet, and they gave her the house next to the theatre.
THIS MORNING   Put her earplugs in.
WHAT SHE'D RATHER YOU DIDN'T SEE   The sofa.  It isn't devotional.  It's just the one place in the building where you can't hear the brass.
THE SHAPE      A small square chapel, and a cell on the far corner of it, as far from the theatre as a wall would go.
THE THING      She's padded it.  Every rug and quilt and curtain she could beg, hung along the theatre side and then laid all over the floor, so that she can't hear herself walk.
               On the shelf under them, where the lanterns go, there are three lanterns and five notes from the props department.
WHO ELSE       A Whismur somebody left on the step.  It's asleep.  Nobody's to wake it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 20, 16
f = plan(W, H)
box(f, 'c', 4, 5, 12, 12); box(f, 'b', 13, 9, 16, 12)
h = Inside(W, H); h.room(f, dict(c=(GOTHIC, 503, 3), b=(GOTHIC, 503)), GOTHIC)
def hung(t, x0, x1, y):
    """a rug on the wall: the top of it, and the bottom of it"""
    for x in range(x0, x1 + 1): c = 0 if x == x0 else 2 if x == x1 else 1; h.floor(t + c, (x, y)); h.floor(t + 16 + c, (x, y + 1))
# ---- the theatre side
hung(7172, 4, 6, 2); hung(5411, 10, 12, 2); hung(960, 7, 9, 2)
# ---- and the floor
h.rug(6464, 11, 10, 13, 12); h.rug(7172, 4, 9, 7, 12); h.rug(5411, 9, 6, 12, 9); h.rug(8620, 8, 10, 11, 12); h.rug(7496, 5, 6, 7, 8); h.rug(960, 13, 10, 15, 12)
# ---- the shelf where the lanterns go, and the rope
h.rows(8, 4, (2247,), (2255,))
h.lay(2624, 3, 2, 4, 4); h.at(4541, (4, 4), (5, 4), (6, 4)); h.lay(2624, 3, 2, 10, 4); h.at(3322, (10, 4)); h.at(3323, (11, 4)); h.at(6626, (12, 4))
# ---- the slate
h.rows(7, 6, (4887,), (4895,))
h.lay(7571, 3, 2, 10, 7)
h.lay(4140, 2, 3, 15, 9); h.lay(408, 3, 1, 7, 12)
h.life('WHISMUR', 11, 8, 'flies', [(11, 8)], face='down', turns=False, why="was left on the step, with a note.  It's asleep.  Nobody's to wake it, and nobody's to ask how loud")
if __name__ == '__main__': done(h)
