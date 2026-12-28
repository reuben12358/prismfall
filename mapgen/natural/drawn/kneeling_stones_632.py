"""The Kneeling Stones (632).  The idea: the wind has cut the whole plateau into people.  They stand in rows with their heads down, facing the same way, and the paths of Ossaria
cross between them.  0 the crossroads, 2 the sanctuary's floor, up to 5 the walls; every stone is a piece of the same red rock, left standing."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-53| 0 #*72
// ----- the sanctuary
9-14| 32 .*24
14-34| 24 .*32
14-20| 12 .*42
22-30| 54 .*14
// ----- down from it
31-42| 34 .*7
// ----- the crossroads
36-48| 0 .*25
40-49| 12 .*36
38-49| 43 .*8
49-53| 32 .*9
// ----- what grows
15-16| 13 r*6
18-19| 40 r*7
26-28| 26 r*5
31-32| 48 r*5
44-46| 4 r*7
46-48| 40 r*5
24-25| 59 .
'''
KEY = dict(r='tg_rust')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(72, 54, 56, rock('rust'), "0-53| 0", COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='rust', shade='e', hedge='dry', ground=DIRT)
g = h.c != '#'; h.wild[:] = False; valley(h, 5, g); h.ridges = True
Y, X = np.mgrid[0:54, 0:72]
def stone(x, y, s=1):
    """a pilgrim: a body two or three tiles across with its head bent over to the east"""
    if s == 1: h.raise_(1, h.box(x, y, x + 1, y + 1))
    else: h.raise_(1, h.box(x, y, x + 2, y + 2)); h.raise_(1, h.box(x + 2, y - 1, x + 3, y)); h.raise_(2, h.box(x + 1, y + 1, x + 1, y + 1)) if s > 2 else None
for x, y, s in ((27, 16, 2), (34, 16, 0), (41, 16, 0), (48, 16, 2), (26, 22, 2), (32, 23, 0), (41, 23, 2), (48, 22, 2), (31, 30, 1), (42, 29, 2), (28, 29, 0), (51, 27, 0), (17, 17, 1), (22, 16, 1), (58, 26, 1), (60, 23, 0), (12, 40, 2), (5, 40, 1), (27, 42, 2), (38, 44, 2), (18, 46, 2), (29, 47, 0), (10, 46, 1), (46, 44, 1)):
    if s: stone(x, y, s)
h.settle()
rip = (h.ht >= 5) & ((X + 2 * Y) % 7 < 3) & (Y % 2 == 0)
for y, x in np.argwhere(rip): h.tile('wr_ripple%d' % ((x + y) % 3), (x, y))
for n, x, y in (('pf_signpost', 65, 23), ('pf_signpost', 8, 36), ('pf_signpost', 32, 42), ('pf_roadstone', 35, 20), ('nr_ruin', 36, 9), ('nr_col', 34, 11), ('nr_col', 40, 11), ('nr_col', 34, 27), ('nr_col', 38, 27), ('pf_barricade', 66, 27), ('pf_barricade', 66, 25), ('wr_tent_bone', 60, 28), ('wr_tent_w', 13, 43), ('wr_well', 16, 48), ('x_dead_bone', 2, 45), ('x_dead_bone', 52, 18), ('x_dead_bone', 48, 46), ('x_boulder_rust', 24, 38), ('x_boulder_rust', 46, 45), ('x_boulder_rust', 20, 15), ('fw_brazier', 33, 36), ('fw_brazier', 41, 36)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
