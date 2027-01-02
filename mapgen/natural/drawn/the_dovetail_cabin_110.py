"""The Dovetail, below (110).
WHOSE          The cook's, as far as the cook's concerned.  Everybody else is cargo.
THIS MORNING   One pot of chowder.  It's the last one, so he's made it properly.
WHAT HE'D RATHER YOU DIDN'T SEE   Who's in the end bunk.
THE SHAPE      The inside of a boat.  It narrows.
THE THING      The bunks.  She used to sleep thirty.  They're all made, every one of them, with the corners turned in, and you could have any of them.  You didn't sleep in yours.
WHO ELSE       A Purrloin, that isn't on the Captain's books."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 20, 15
WAIVE = ((1, 13),)                                                                          # where the waking-up scene is kept.  It's outside the boat and nobody goes there
f = plan(W, H)
for y, a, b in ((6, 3, 13), (7, 2, 15), (8, 2, 16), (9, 2, 15), (10, 3, 13), (11, 6, 8)): box(f, 'c', a, y, b, y)
h = Inside(W, H); h.room(f, dict(c=(BOARDS, 512)), BOARDS)
bunk = lambda *at: [h.rows(x, y, (5724,), (5732,)) for x, y in at]
# ---- yours, and the letter
bunk((3, 6)); h.at(3561, (4, 7)); h.at(4790, (4, 7))
# ---- everybody else's
bunk((3, 9), (4, 9), (5, 9), (12, 9), (13, 9), (14, 7), (15, 7))
# ---- the galley
h.rows(8, 4, (2440, 2441, 2442), (2448, 2449, 2450), (2456, 2457, 2458)); h.at(2483, (9, 5))
h.rows(7, 4, (3295,), (3303,)); h.rows(11, 4, (3446,), (3454,)); h.rows(13, 4, (3446,), (3454,)); h.rows(5, 4, (3446,), (3454,))
h.rows(12, 5, (3667,), (3675,)); h.rows(13, 5, (3667,), (3675,)); h.rows(2, 7, (2268,), (2276,)); h.rows(6, 5, (4492,), (4500,)); h.at(4537, (6, 5))
# ---- the trunk
h.lay(5584, 3, 2, 8, 8)
h.lay(408, 3, 1, 6, 11)
h.life('PURRLOIN', 15, 8, 'flies', [(15, 8)], face='left', why="has the end bunk.  It isn't on the Captain's books, and the cook's hoping it won't come up")
if __name__ == '__main__': done(h)
