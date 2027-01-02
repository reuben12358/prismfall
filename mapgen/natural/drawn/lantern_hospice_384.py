"""The Lantern Hospice (384), Gravenmoor.
WHOSE          Whoever needs it.  Ysolde reads to them.
THIS MORNING   Trimmed the lamps.
WHAT THEY'D RATHER YOU DIDN'T SEE   Nobody's been put in the corner one since.  They say it's the draught.
THE SHAPE      A ward, with the fire in the long wall where everybody gets some of it, and the parish papers through an arch.
THE THING      Eight white cots in line, with a lamp each.  And one with its own quilt on it, pulled out of line and up against the only window with no curtain.  Somebody wanted to see the ferry, if the fog ever broke.  They still light the lamp
               on that sill.  It's so the ferry could see her.
WHO ELSE       A Duskull, who sits up with people."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 25, 17
f = plan(W, H)
box(f, 'w', 2, 5, 15, 13); box(f, 'w', 16, 5, 17, 9); box(f, 'w', 16, 10, 16, 13); box(f, 'w', 8, 14, 15, 14); box(f, 'w', 11, 15, 13, 15)      # the ward, the corner, the door
box(f, 'a', 17, 10, 17, 11); box(f, 'a', 18, 8, 23, 12)                                     # the arch, and the papers
h = Inside(W, H); h.room(f, dict(w=(GOTHIC, 506, 3), a=(GOTHIC, 513, 2)), GOTHIC)
def cot(x, y): h.rows(x, y, (5724,), (5732,))
# ---- the line of them, and a lamp to every two
for x, y in ((3, 6), (5, 6), (3, 9), (5, 9), (3, 12), (5, 12), (12, 6), (14, 6)): cot(x, y)
h.at(2254, (4, 7), (4, 10), (4, 13), (13, 7))
# ---- hers
h.rows(16, 5, (4140, 4141), (4148, 4149), (4156, 4157)); h.rows(16, 2, (2092, 2093), (2100, 2101)); h.at(2246, (15, 5))
# ---- the fire, and the kettle
h.floor(472, (9, 4), (9, 5)); h.rows(8, 3, (4752, 4753, 4754), (4760, 0, 4762), (4768, 0, 4770)); h.rows(9, 4, (4426,), (4434,))
h.lay(2043, 3, 2, 3, 2); h.lay(2043, 3, 2, 12, 2); h.rows(6, 4, (4058, 4059), (4066, 4067))
# ---- where she reads
h.rug(5411, 11, 10, 13, 12); h.rows(16, 10, (3548,), (3556,)); h.rows(16, 12, (2247,), (2255,))
# ---- the papers
h.rows(19, 9, (7384, 7385), (7392, 7393)); h.shut((19, 9), (20, 9), (19, 10), (20, 10))
h.rows(21, 6, (4622, 4623), (4630, 4631), (4638, 4639)); h.at(3429, (18, 7)); h.at(3430, (19, 7)); h.at(3431, (20, 7)); h.rows(23, 7, (3293,), (3301,))
h.rows(18, 11, (2267,), (2275,)); h.at(3561, (22, 9))
# ---- the way in
h.at(408, (11, 15)); h.at(409, (12, 15)); h.at(410, (13, 15))
h.life('DUSKULL', 4, 9, 'flies', [(4, 9)], face='left', why="sits up with people.  It doesn't say anything.  It's very good at it")
if __name__ == '__main__': done(h)
