"""The Anglers' Guild (163).
WHOSE          The members'.  The guildmaster's the one who unlocks it.
THIS MORNING   Lit the fire, hung his oilskin up, sat down.
WHAT THEY'D RATHER YOU DIDN'T SEE   The book.  Nobody's written in it since the river started to stutter.
THE SHAPE      One long low room with a fire at the end of it and the door in the corner.
THE THING      The case.  It's glass, it's seven squares long, it's dusted every day, and there's nothing in it.  It's for when somebody lands it.
WHO ELSE       A Magikarp, in the washtub, who's been told he's in with a chance."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 13, 10
f = plan(W, H)
box(f, 'g', 1, 4, 11, 7); box(f, 'g', 1, 8, 5, 9)
h = Inside(W, H); h.room(f, dict(g=(SLATE, 512, 3)), SLATE)
# ---- the fire
h.lay(4752, 3, 3, 1, 1, skip=((1, 1),)); h.floor(472, (2, 2), (2, 3)); h.rows(2, 2, (4426,), (4434,))
# ---- the case, and who's been near it
h.rows(5, 2, (2776, 2777, 2777, 2777, 2777, 2777, 2778), (2784, 2785, 2785, 2785, 2785, 2785, 2786))
h.lay(2195, 2, 1, 7, 1); h.rows(5, 1, (2025,), (2033,)); h.rows(10, 1, (2026,), (2034,))
# ---- where they sit and talk about it
h.lay(4074, 3, 3, 7, 5); h.at(4541, (7, 6)); h.at(4544, (9, 6)); h.at(4077, (10, 5))
h.lay(4428, 3, 2, 1, 5); h.lay(3681, 2, 1, 5, 7)
h.rows(4, 3, (2271,), (2279,)); h.lay(4060, 2, 2, 10, 6)
h.lay(408, 3, 1, 2, 9)
h.life('MAGIKARP', 5, 7, 'flies', [(5, 7)], face='down', why="in the washtub.  He's been told he's in with a chance")
if __name__ == '__main__': done(h)
