"""The Dockmaster's House (107), Ferrow's Landing.
WHOSE          A Dockmaster with no dock to speak of.  Thirty ferries a month, and then one, and then none.
THIS MORNING   Dusted it.  All of it.  It takes till ten.
WHAT HE'D RATHER YOU DIDN'T SEE   He's started trying things on.
THE SHAPE      His end, which is a bed, a stove and a desk; and the freight's end, which is the rest.  There's a path through it, one person wide.
THE THING      What nobody came back for.  There was no more room in the shed, so it came home with him.  One of them's a dinosaur.
WHO ELSE       A Lillipup that came in a crate.  The label had run.  It's still on it.  You can see the door from there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 20, 16
f = plan(W, H)
box(f, 'h', 3, 5, 9, 7); box(f, 's', 3, 8, 13, 12)                                          # his end; the freight's
h = Inside(W, H); h.room(f, dict(h=(TEAL, 506), s=(TEAL, 506)), TEAL)
# ---- what's his
h.lay(4134, 2, 3, 3, 4); h.rows(9, 4, (2358,), (2366,)); h.lay(1970, 2, 1, 6, 3)            # the board with a peg for every berth.  Nothing on it
h.lay(2624, 3, 2, 6, 4); h.at(4544, (7, 4)); h.at(4541, (8, 4)); h.at(3455, (5, 3))
# ---- and what isn't
h.rows(10, 6, (3113, 0, 0, 0), (3121, 0, 0, 0), (3129, 3130, 3131, 3132), (3137, 3138, 3139, 3140))
h.lay(3632, 2, 3, 3, 7); h.lay(7486, 2, 2, 5, 8); h.rows(7, 8, (2267,), (2275,)); h.lay(4128, 4, 4, 3, 9)
h.rows(9, 8, (3376,), (3384,)); h.at(5580, (11, 10), (13, 10)); h.rows(10, 11, (2268,), (2276,)); h.lay(5584, 3, 2, 11, 11)
# ---- the door
h.lay(408, 3, 1, 7, 12)
h.life('LILLIPUP', 10, 11, 'flies', [(10, 11)], face='left', turns=False, why="came in a crate, on the Tuesday boat, and the label had run.  It's been told nobody's coming.  It likes to keep an eye on the door all the same")
if __name__ == '__main__': done(h)
