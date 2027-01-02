"""The Lumen Fossil Lab (188).
WHOSE          One scientist's, and three months of boxes.
THIS MORNING   It's still last night.  She'd nearly finished.
WHAT SHE'D RATHER YOU DIDN'T SEE   There's a bit left over.  It's on the table.
THE SHAPE      A lab.  And next door's front room, since she needed the length.
THE THING      It didn't fit.  So she's had the wall out, and the back half of it's in the lab, and the front half's in next door's front room, looking over the sofa.
WHO ELSE       Next door's Rockruff, who's been told no.  A Cubone, who followed the boxes in and won't come any nearer."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 19, 12
f = plan(W, H)
box(f, 'l', 2, 4, 9, 9)                                                                     # the lab
box(f, 'n', 11, 4, 16, 9)                                                                   # next door
box(f, 'r', 10, 5, 10, 7)                                                                   # where the wall was
h = Inside(W, H); h.room(f, dict(l=(TEAL, 497), n=(AMBER, 513), r=(TEAL, 497)), MINT)
# ================================ THE ANIMAL.  Seven yards, and the room's eight
h.lay(3200, 7, 4, 7, 3, skip=((6, 2), (6, 3)))
h.at(8345, (10, 7)); h.at(8338, (11, 7)); h.at(8337, (9, 7)); h.at(8347, (11, 6))                       # what's left of the wall
# ================================ THE LAB
h.lay(4784, 3, 3, 2, 3); h.lay(3260, 3, 2, 5, 2)
h.rows(2, 7, (2689, 2690), (2697, 2698)); h.lay(3134, 2, 2, 2, 7); h.at(4541, (4, 8))
for q in ((8, 8), (9, 8), (9, 9), (8, 9)): h.floor(8136, q)
h.at(2277, (9, 8)); h.at(2276, (9, 9))
h.lay(408, 3, 1, 5, 9)
# ================================ NEXT DOOR
h.lay(3587, 4, 2, 12, 7)
h.rows(16, 3, (2287,), (2295,)); h.lay(3377 - 8, 2, 2, 14, 2); h.at(2028, (11, 2)); h.at(4537, (16, 7))
h.life('ROCKRUFF', 14, 6, face='up', why="lives next door.  Has been told no")
h.life('CUBONE', 7, 8, face='up', turns=False, why="followed the boxes in from the Bone Sands.  It won't go any nearer")
if __name__ == '__main__': done(h)
