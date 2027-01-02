"""The Accord Proving Ring (111), on the cliff at Ferrow's Landing.
WHOSE          Kaito's, by the sign.  His pupils', by who sweeps it.
THIS MORNING   Swept it.  Fell on it.  Swept it.
WHAT THEY'D RATHER YOU DIDN'T SEE   The hole.  There was talk of putting a scroll over it.
THE SHAPE      A wide low hall, mats down in the front half, where the fighting is, and a tea porch on the end for afterwards.
THE THING      Somebody went clean through the back wall.  You can see the strait.  He came back in by the door, bowed, and asked to go again, so nobody's been allowed to mend it,
               and everybody who's ever got up again has pinned their name by it.
WHO ELSE       The Makuhita that did it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 21, 17
f = plan(W, H)
box(f, 'h', 5, 4, 15, 7); box(f, 'h', 2, 8, 16, 14); box(f, 'h', 7, 15, 13, 15)             # the hall, and the step you leave your boots on
box(f, 't', 17, 9, 19, 12)                                                                  # the tea porch
wood = lambda x, y: 1054 + x % 2 + y % 2 * 8
h = Inside(W, H); h.room(f, dict(h=(TIMBER, wood), t=(TIMBER, 495)), TIMBER)
# ---- the mats.  Long ones, laid the way you lay them, so no four corners meet
long_ = lambda *at: [h.rows(x, y, (8545, 8546)) for x, y in at]
up = lambda *at: [h.rows(x, y, (8544,), (8552,)) for x, y in at]
up((5, 9), (15, 9), (10, 9), (15, 11), (5, 12), (14, 13), (15, 13))
long_((6, 9), (8, 9), (11, 9), (13, 9), (6, 10), (8, 10), (11, 10), (13, 10), (5, 11), (7, 11), (9, 11), (11, 11), (13, 11), (6, 12), (8, 12), (10, 12), (12, 12), (6, 13), (8, 13), (10, 13), (12, 13), (5, 14), (7, 14), (9, 14), (11, 14))
h.at(8553, (14, 12), (13, 14))
# ---- the hole
h.floor(TIMBER + 36, (12, 2)); h.floor(TIMBER + 44, (12, 3)); h.floor(48, (13, 2), (14, 2), (13, 3), (14, 3))
h.at(3322, (11, 2)); h.at(3323, (15, 2)); h.at(3332, (15, 3))                              # the names
# ---- the back of the hall: his banners, the shelf for cups nobody's counted, the water
h.rows(9, 2, (5196,), (5204,)); h.rows(7, 2, (5196,), (5204,))
h.lay(4096, 2, 2, 5, 3); h.at(5199, (5, 3)); h.at(5207, (6, 3)); h.rows(15, 5, (3667,), (3675,))
# ---- boards, for breaking, and a place to sit while somebody else breaks them
h.rows(2, 7, (4840, 4841), (4848, 4849), (4856, 4857)); h.at(5726, (4, 9)); h.at(5735, (3, 10))
h.at(2685, (3, 11)); h.at(2686, (3, 12)); h.at(2693, (3, 13)); h.at(2694, (16, 13)); h.at(2687, (16, 14))
h.lay(395, 3, 1, 9, 15)
# ---- the porch, for afterwards
h.lay(8509, 2, 2, 17, 7); h.lay(8571, 2, 2, 18, 8); h.rows(18, 11, (4493, 4494), (4501, 4502)); h.at(4541, (18, 11)); h.at(2686, (17, 11)); h.at(2693, (17, 12))
h.life('MAKUHITA', 14, 4, face='down', turns=False, why="went through it.  Backwards.  Stands next to it, so that people will ask")
if __name__ == '__main__': done(h)
