"""The Storm Waystation (569), Frostwick.
WHOSE          Gran's and Mila's, and anybody's who can find the door.
THIS MORNING   Counted the boxes.
WHAT THEY'D RATHER YOU DIDN'T SEE   Three of them are empty.
THE SHAPE      A longhouse: bunks up one end, the stove where everybody can get at it, the pack up the warm end, and a porch to leave your weather in.
THE THING      Eight places, in straw, along the wall that gets the heat.  One each.  Gran counts them last thing at night and first thing in the morning.
WHO ELSE       Five of the eight."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 22, 16
WAIVE = ((2, 0),)                                                                          # the night itself: a thing with no picture that runs the scene.  It was on bare dark, and now it's on shut dark
f = plan(W, H)
box(f, 'r', 2, 5, 18, 11); box(f, 'p', 8, 12, 13, 14)
h = Inside(W, H); h.room(f, dict(r=(BOARDS, 488, 3), p=(BOARDS, 480, 3)), BOARDS)
# ---- the bunks.  One's free
h.rows(2, 5, (4140, 4141), (4148, 4149), (4156, 4157)); h.rows(5, 4, (4142, 4143), (4150, 4151), (4158, 4159)); h.rows(2, 9, (4140, 4141), (4148, 4149), (4156, 4157)); h.at(2246, (4, 5))
h.rows(4, 2, (2086, 2087), (2094, 2095))
# ---- the stove, and what they dry by it
h.rows(10, 5, (2470, 2464), (2478, 2472)); h.rows(12, 5, (3667,), (3675,)); h.rows(8, 4, (4058, 4059), (4066, 4067)); h.at(3520, (7, 8)); h.at(3521, (8, 8)); h.shut((7, 8), (8, 8))
# ---- where they've got as far as
h.at(3429, (12, 4)); h.at(3430, (13, 4)); h.at(3431, (14, 4))
# ---- THE PLACES.  The names are on the wall
for x, y in ((14, 6), (16, 6), (14, 8), (16, 8)): h.rows(x, y - 1, (3684, 3685), (3692, 3693))
h.at(3333, (16, 3)); h.at(3332, (17, 3))
# ---- somewhere to put a mug down
h.rows(14, 10, (3544, 3545), (3552, 3553)); h.at(4396, (14, 10)); h.at(4406, (15, 11)); h.at(4077, (13, 11), (16, 11))
# ---- the porch
h.at(408, (9, 14)); h.at(409, (10, 14), (11, 14)); h.at(410, (12, 14)); h.rows(8, 11, (4870,), (4878,)); h.rows(13, 12, (4101,)); h.at(3664, (8, 13))
for x, y, i in ((14, 6, 0), (15, 6, 0), (17, 6, 0), (14, 8, 0), (16, 8, 0)):
    h.life('SNOM', x, y, 'flies', [(x, y)], face='down' if (x + y) % 3 else 'left', why={(14, 6): "is in", (15, 6): "is in.  Snores", (17, 6): "is in.  Always has this one", (14, 8): "is in, and isn't asleep", (16, 8): "is in.  It's moved over a bit, in case"}[x, y])
if __name__ == '__main__': done(h)
