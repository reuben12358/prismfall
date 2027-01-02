"""The Saltwife's House (144), Saltmere.
WHOSE          Hers.  Forty years raking the pans, and on her own for a good few of them.
THIS MORNING   Salted the step, out of habit.
WHAT SHE'D RATHER YOU DIDN'T SEE   She's had to start on the bed.
THE SHAPE      One low whitewashed room with a place let into the back of it for a bed.
THE THING      Forty crocks, a year to a crock, in order, from the door and all the way round the wall.  The oldest says AF 260, and it's still full.  She's run out of wall.
WHO ELSE       A Nacli, which was the doorstop until it moved."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 20, 16
f = plan(W, H)
box(f, 'r', 3, 6, 11, 11); box(f, 'r', 10, 4, 11, 5); box(f, 'r', 12, 9, 15, 11); box(f, 'r', 8, 12, 15, 12)   # the room, the bed place, the kitchen end
h = Inside(W, H); h.room(f, dict(r=(MINT, 498)), MINT)
# ---- hers: a bed, a stove, a table, a chair.  One of each
h.lay(4134, 2, 3, 10, 3)
h.rows(13, 8, (3504, 3505, 3506), (3512, 3513, 3514)); h.rows(12, 8, (3669,), (3677,))     # and the rake, on the nail by the stove
h.rows(14, 11, (3466, 3467), (3474, 3475)); h.rows(13, 11, (3508,), (3516,))
h.rows(7, 4, (1659,), (1667,)); h.rows(5, 4, (1660, 1661), (1668, 1669)); h.lay(408, 3, 1, 8, 12)
# ---- and the crocks, in order.  She got what there was: cans, mostly, and a tall one when there'd been a good year
CAN, TALL, FAT = (3672, 3680), (7557, 7565), (7558, 7566); COUNT = []
def crocks(kind, *at):
    for x, y in at: h.rows(x, y - 1, (kind[0],), (kind[1],)); COUNT.append((x, y))
crocks(CAN, (3, 6), (4, 6), (5, 6), (6, 6), (8, 6), (9, 6)); crocks(FAT, (7, 6))                                    # along the back, and this is where you'd start if you were her
crocks(CAN, (3, 7), (4, 7), (5, 7), (7, 7)); crocks(TALL, (6, 7))
crocks(CAN, (3, 8), (4, 8)); crocks(TALL, (3, 9)); crocks(CAN, (4, 9), (5, 9), (6, 9), (7, 9))
crocks(CAN, (3, 10), (4, 10), (5, 10), (6, 10), (7, 10)); crocks(CAN, (3, 11), (4, 11), (6, 11), (7, 11)); crocks(TALL, (5, 11))
crocks(CAN, (13, 10), (12, 11), (11, 11), (12, 12), (11, 12)); crocks(TALL, (15, 10))                 # round by the stove, when she'd run out of that side
crocks(CAN, (14, 11))                                                                       # on the table
crocks(CAN, (11, 5), (10, 6), (11, 7))                 # and the bed
crocks(CAN, (8, 7))                                                                         # this year's, which isn't full yet
assert len(COUNT) == 40, len(COUNT)
h.life('NACLI', 8, 10, face='down', turns=False, why="was the doorstop, until it moved.  She's let it stay on, as the doorstop")
if __name__ == '__main__': done(h)
