"""The Reyes House (164).
WHOSE          Mrs Reyes's, and her daughter's, and her son's when he's in.  And his, still.
THIS MORNING   She laid for four.
WHAT SHE'D RATHER YOU DIDN'T SEE   She laid for four.
THE SHAPE      One kitchen with everything in it, a ladder up to where they sleep, and the lid of the cellar in the corner.
THE THING      The table.  There's four plates on it, and there's two of them to eat.  The chair by the stove's their dad's.  Nobody sits there, and nobody's ever said not to.
WHO ELSE       His Herdier.  It lies by the cellar, because that was his workshop, and that's where it last saw him come out of."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 10, 9
f = plan(W, H)
box(f, 'k', 1, 3, 8, 7); box(f, 'k', 4, 8, 8, 8)
h = Inside(W, H); h.room(f, dict(k=(MAUVEBRICK, 488)), MAUVEBRICK)
# ---- the stove, his chair, his coat
h.rows(1, 2, (2449, 2451), (2457, 2459)); h.rows(1, 3, (3508,), (3516,))
# ---- the table, against the window, laid
h.rows(3, 3, (4464, 4465, 4465, 4466), (4472, 4473, 4473, 4474)); h.at(4545, (3, 3), (4, 3), (6, 3)); h.at(4537, (5, 3))
h.lay(2043, 3, 2, 3, 1)
h.rows(7, 1, (406,), (414,), (414,))                                                        # up to bed
h.rows(8, 1, (2024,), (2032,)); h.rows(8, 3, (4492,), (4500,)); h.at(4549, (8, 3))          # him, and some flowers
h.rows(4, 7, (2271,), (2279,))                                                              # his oilskin's still on it
# ---- the cellar
h.at(3670, (1, 6))
h.lay(408, 3, 1, 5, 8)
h.life('HERDIER', 1, 7, 'sleeps', face='right', why="his dog.  It was his workshop down there, and that's the last place it saw him come up out of")
if __name__ == '__main__': done(h)
