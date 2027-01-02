"""The Larch Research Station (103), Ferrow's Landing.
WHOSE          Professor Larch's.  It was a barn.  She's never thrown anything away, and that includes the barn.
THIS MORNING   She boiled the kelp, and forgot about breakfast.
WHAT SHE'D RATHER YOU DIDN'T SEE   She sleeps on the camp bed.
THE SHAPE      A barn.  She had the end wall out, and put a glasshouse on it.
THE THING      The hayloft.  It's still full.  It comes down through the boards on to the scanner, and there's more of it every morning, and nobody's asked why.
WHO ELSE       One each from nine countries, in the glasshouse, in pens and on perches.  They're somebody's, as of about ten minutes from now."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 28, 19
f = plan(W, H)
box(f, 'b', 3, 5, 16, 11); box(f, 'b', 6, 12, 16, 14); box(f, 'b', 11, 15, 16, 15)        # the barn, and the front door
box(f, 'b', 7, 15, 7, 17)                                                                   # the back door, which is how Kestrel's been getting in since Tuesday, and how he goes
box(f, 'g', 17, 5, 26, 13)                                                                  # the glasshouse
def loft(x, y, j, n): return TIMBER + (19 if x == 3 else 21 if x == 16 else 20) + (0 if j % 2 else 8)     # two floors of it
def glass(x, y, j, n): return (3852, 3844, 3836)[j] + (x + 1) % 2
def moss(x, y): return (3040, 3041, 3040, 3056, 3041)[(x * 3 + y * 2) % 5]
h = Inside(W, H); h.room(f, dict(b=(loft, 488, 4), g=(glass, moss, 3)), TIMBER)
# ---- the loft, and the way up it, and what comes down
h.rows(11, 1, (3688, 3689, 3688, 3689, 3690), (3696, 3696, 3689, 3688, 3698)); h.rows(16, 2, (406,), (414,), (406,), (414,))
h.rows(12, 7, (3713, 3714)); h.rows(13, 9, (3713, 3714)); h.at(3714, (10, 14)); h.at(3713, (7, 15)); h.rows(10, 4, (3669,), (3677,))
# ---- along the back: books, her bench, the scanner, the kettle
h.lay(4650, 3, 3, 3, 3); h.lay(2624, 3, 2, 7, 4); h.at(4544, (7, 4)); h.at(3182, (9, 4)); h.lay(4730, 2, 2, 6, 2)
h.rows(12, 3, (2795,), (2803,), (2811,)); h.rows(13, 4, (2469, 2470, 2471), (0, 2478, 0))
# ---- the seed bench
h.lay(4464, 3, 2, 7, 7); h.at(3322, (7, 7)); h.at(3323, (8, 7)); h.at(3175, (9, 7))
# ---- the end stall, where she sleeps
h.lay(2226, 2, 3, 3, 7); h.rows(3, 9, (3699, 3700, 0, 3702, 3703), (3707, 0, 0, 0, 3711), (3715, 3716, 3717, 3718, 3719))
# ---- the kelp, drying, and the boots
h.at(7177, (8, 11)); h.at(7178, (9, 11)); h.lay(3681, 2, 1, 10, 11); h.at(3683, (12, 12)); h.rows(10, 12, (3672,), (3680,))
h.lay(3151, 1, 2, 16, 12); h.lay(408, 3, 1, 13, 15)
# ---- the join: one of the old posts
h.rows(16, 5, (0, 3726, 0), (3733, 3734, 3735), (0, 3742, 0)); h.rows(17, 7, (3667,), (3675,))
# ---- pick one
h.rows(19, 9, (4440, 4442), (4456, 4458))
# ---- the pens, the pond, the perch
h.rows(19, 5, (2153, 2154, 2155), (2161, 0, 2163), (2169, 2170, 2171))
h.rows(23, 5, (2153, 2154, 2154, 2155), (2161, 0, 0, 2163), (2169, 2170, 2170, 2171))
h.lay(936, 3, 3, 23, 9); h.shut(*[(x, y) for x in (23, 24, 25) for y in (9, 10, 11)])
h.lay(4174, 2, 2, 21, 12)
h.lay(5446, 2, 2, 24, 12); h.rows(18, 4, (3293,), (3301,)); h.rows(22, 4, (5415,), (5423,)); h.rows(26, 8, (5431,), (5439,)); h.rows(20, 12, (5415,), (5423,)); h.rows(17, 12, (0,), (3614,))
S = lambda who, x, y, face, why: h.life(who, x, y, 'flies', [(x, y)], face=face, why=why)
S('BULBASAUR', 20, 6, 'down', "from Kanto.  Has a pen to itself, because of what it does to the others' dinners")
S('TURTWIG', 24, 6, 'right', "from Sinnoh.  Is explaining something to the Snivy"); S('SNIVY', 25, 6, 'down', "from Unova.  Isn't listening")
S('MUDKIP', 24, 9, 'down', "from Hoenn.  It's its pond"); S('QUAXLY', 25, 10, 'left', "from Paldea.  Doesn't put its head under.  It's just had it done"); S('FROAKIE', 23, 11, 'right', "from Kalos.  Is going to jump on the Quaxly as soon as it's not looking")
S('ROWLET', 21, 12, 'down', "from Alola.  On the perch, asleep with its eyes open")
h.life('CYNDAQUIL', 15, 5, face='left', turns=False, why="from Johto.  Got out, and has gone to sit by the stove.  Gets put back every night")
h.life('GROOKEY', 16, 10, face='down', why="from Galar.  Has found the hay")
if __name__ == '__main__': done(h)
