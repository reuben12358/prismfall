"""The Net Loft (168).
WHOSE          Bersi Gullsong's, skald, a long way from home.  The guild lent it him for the winter.  That was four winters ago.
THIS MORNING   Slept till ten.  Tuned something.
WHAT HE'D RATHER YOU DIDN'T SEE   There's a dent in that bed the shape of him.
THE SHAPE      A loft: four times as long as it's wide, and you come up into the middle of it by the stair.
THE THING      The mast.  It comes up through the floor and goes out through the roof, and it's cut all over with what people owe each other.  They put the roof up round it.
WHO ELSE       A Snom, on the third notch.  He's put it in a song."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 21, 17
f = plan(W, H)
box(f, 'l', 2, 6, 18, 9); box(f, 's', 9, 10, 11, 13)
steps = lambda x, y: {9: 8550, 11: 8551}.get(x, 8500)
old = lambda x, y: 942 + x % 2 + y % 2 * 8
h = Inside(W, H); h.room(f, dict(l=(BOARDS, old), s=(BOARDS, steps)), BOARDS)
# ---- the mast
h.rows(9, 0, (4117,), (4117,), (4117,), (4117,), (4117,), (4125,))
h.at(3323, (9, 2)); h.at(3322, (9, 4))                                                        # the ones too long to cut
# ---- the tally board
h.lay(4592, 3, 3, 12, 4)
# ---- tonight's feast, or last night's
h.rows(3, 7, (4464, 4465, 4465, 4465, 4466), (4472, 4473, 4473, 4473, 4474)); h.at(4537, (4, 7)); h.at(4545, (5, 7), (7, 7)); h.at(3322, (6, 7)); h.at(4077, (4, 9), (6, 9), (8, 7))
h.rows(2, 5, (3667, 3667), (3675, 3675)); h.lay(4058, 2, 2, 5, 5)
# ---- where he sleeps, and the nets, which were here first
h.lay(3600, 3, 4, 15, 5); h.rows(12, 9, (3000, 3001, 3001, 3002)); h.shut((12, 9), (13, 9), (14, 9), (15, 9)); h.at(3664, (18, 9), (18, 8))
h.lay(408, 3, 1, 9, 13)
h.life('SNOM', 9, 3, 'flies', [(9, 3)], face='down', turns=False, why="on the third notch.  It's been there since the first frost, and he's put it in a song")
if __name__ == '__main__': done(h)
