"""Kingsmead (756).  The idea: hay.  It's the biggest field in the country and nobody's cut it but where people walk, so you go about in lanes mown through grass as high as your chest,
between the brook and the foot of the Crownwall; the horses have the short bit up by the forge.  0 the meadow, 2 the stud's shelf, the Crownwall 7 and up."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(74, 90, '#')
# ---- the meadow, all one piece, lying across the map from the west road to the east
d.area('.', (0, 36), (6, 32), (16, 30), (26, 27), (40, 25), (54, 24), (62, 21), (74, 22), (74, 36), (68, 41), (62, 46), (60, 56), (50, 58), (44, 63), (36, 66), (26, 70), (16, 69), (12, 60), (6, 54), (0, 52))
# ---- the stud, on its shelf
d.area('.', (11, 14), (20, 12), (34, 14), (47, 13), (51, 17), (50, 24), (40, 26), (24, 27), (13, 24))
# ---- the gap in the wall
d.area('.', (51, 54), (60, 54), (61, 64), (60, 72), (67, 73), (67, 79), (61, 82), (60, 90), (50, 90), (49, 80), (52, 72), (51, 63))
# ---- the brook: down from the Crownwood, round the back of the fair, and away west
d.run('~', 3, (57, -2), (55, 9), (53, 16), (52, 24), (48, 31), (47, 38), (43, 44), (35, 50), (27, 55), (17, 60), (9, 67), (3, 74), (-3, 78))
d.area('~', (29, 50), (36, 48), (40, 50), (38, 55), (31, 58), (26, 57))                                       # where the horses drink
# ---- the hay
d.area('g', (0, 48), (8, 48), (20, 47), (30, 46), (38, 43), (38, 48), (28, 51), (18, 57), (9, 56), (4, 53), (0, 52), on='.')
d.area('g', (2, 35), (10, 32), (22, 30), (24, 36), (13, 38), (11, 41), (0, 42), (0, 37), on='.')
d.area('g', (40, 26), (50, 25), (47, 31), (45, 36), (41, 34), (38, 28), on='.')
d.area('g', (51, 26), (62, 22), (70, 22), (68, 26), (58, 28), (52, 32), on='.')
d.area('g', (50, 36), (57, 33), (57, 44), (54, 52), (47, 56), (40, 57), (45, 48), (49, 42), on='.')
d.area('g', (62, 33), (74, 32), (74, 36), (67, 42), (62, 46), on='.')
d.area('g', (26, 28), (35, 27), (34, 33), (28, 35), on='.')
d.area('"', (20, 63), (28, 60), (29, 66), (24, 70), (17, 69), on='.'); d.area('"', (40, 60), (48, 58), (44, 63), (36, 66), (35, 63), on='.')
d.area('"', (61, 73), (67, 74), (66, 79), (61, 81), on='.'); d.area('"', (50, 76), (53, 74), (52, 84), (49, 82), on='.'); d.area('p', (13, 21), (21, 22), (22, 27), (13, 24), on='.')
# ---- the lanes
d.run('_', 3, (-3, 45), (9, 45), (14, 42), (21, 40), (31, 40), (39, 37), (46, 34), (54, 34), (59, 30), (66, 28), (78, 28), off='~')
d.run('_', 3, (59, 30), (59, 41), (57, 50), (55, 58), (56, 68), (55, 78), (55, 93), off='~')
d.run('_', 2, (31, 40), (32, 33), (31, 28), (31, 18), off='~'); d.run('_', 2, (31, 21), (24, 19), (18, 19), off='~'); d.run('_', 2, (56, 57), (47, 59), (39, 62), (31, 64), off='~')
COVER = d.text()
KEY = dict(p='tg_pink', g='tg_gold')
h = Sketch(74, 90, 53, rock('chalk'), "0-89| 0", COVER, KEY, wood=['tr_oak'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
edge(h, 2, (0, 24), (6, 26), (13, 27), (25, 26), (39, 24), (47, 21), (58, 18), (66, 15)); edge(h, 1, (0, 26), (5, 27), (12, 28), (26, 27), (40, 25), (46, 22), (60, 19), (68, 16)); h.settle()
# ---- the Crownwall: a big body of it either side of the gap, and a higher one behind
WEST = mass(h, 0, 4, (0, 94), (0, 82), (10, 75), (20, 73), (29, 69), (38, 66), (46, 63), (50, 63), (50, 72), (48, 80), (48, 94)); EAST = mass(h, 0, 4, (61, 94), (62, 83), (69, 80), (69, 71), (63, 71), (62, 57), (63, 48), (69, 43), (78, 38), (78, 94))
TOP = mass(h, 4, 4, (0, 96), (0, 90), (11, 83), (24, 80), (33, 74), (42, 71), (45, 73), (43, 82), (42, 96)) | mass(h, 4, 4, (66, 96), (68, 87), (72, 82), (72, 66), (68, 62), (68, 55), (73, 49), (80, 45), (80, 96))
for m in (WEST, EAST): h.wild &= ~m; h.cleared |= m
h.wild |= (WEST | EAST) & (h.ht == 4) | TOP & (h.ht == 8); h.ridges = True; h.settle()
h.flight(30, 26, 2, 2, 'chalk'); h.planks(45, 33, 51, 35, 'pier')
def pad(x0, y0, x1, y1, *gaps):
    for x in range(x0, x1 + 1):
        for y, k in ((y0, 'n'), (y1, 's')): (x, y) in gaps or h.tile(RAIL[k], (x, y))
    for y in range(y0 + 1, y1):
        for x, k in ((x0, 'w'), (x1, 'e')): (x, y) in gaps or h.tile(RAIL[k], (x, y))
pad(35, 15, 47, 21, (35, 18), (35, 17), (35, 19)); pad(22, 15, 29, 22, (29, 18), (29, 19), (22, 19), (22, 20), (22, 18))
h.house('sh_cot', 17, 16)
def tree(x, y): h.tree('tr_oak', x, y)
for x, y in ((6, 37), (18, 33), (12, 50), (31, 46), (65, 34), (53, 42), (41, 28), (64, 24), (42, 16), (24, 24)): tree(x, y)          # one oak to a field
# the fair: on the flat between the road and the brook, everything facing the road
for n, x, y in (('wr_tent_r', 27, 42), ('wr_tent_w', 31, 42), ('wr_tent_b', 35, 41), ('pf_wagon', 21, 42), ('pf_wagon', 17, 43), ('hb_barrel2', 30, 44), ('hb_barrel2', 38, 41), ('lm_stall_a', 34, 37), ('lm_stall_b', 26, 37), ('pf_logbench', 38, 43), ('hb_boxes', 24, 37),
                ('pf_signpost', 39, 39), ('pf_signpost', 6, 42), ('pf_signpost', 66, 25), ('pf_signpost', 51, 83), ('fw_stone', 31, 61), ('pf_hayrick', 9, 40), ('pf_hayrick', 56, 47), ('pf_hayrick', 62, 38), ('pf_hayrick', 38, 17), ('pf_hayrick', 34, 34),
                ('hb_barrel2', 21, 17), ('fw_wood', 13, 17), ('nt_log', 24, 65), ('hb_boat1', 32, 52),
                ('cr_clear_e', 27, 71), ('cr_blue_c', 33, 69), ('cr_clear_e', 37, 68), ('cr_clear_e', 34, 65), ('cr_blue_c', 27, 64), ('cr_clear_e', 46, 65), ('cr_blue_c', 41, 71) if 0 else ('cr_clear_e', 29, 67),
                ('pf_wlamp', 58, 26), ('pf_wlamp', 16, 38), ('pf_wlamp', 44, 31), ('pf_wlamp', 52, 32), ('pf_wlamp', 61, 41), ('pf_wlamp', 54, 54), ('pf_wlamp', 58, 66), ('pf_wlamp', 53, 80), ('pf_wlamp', 29, 24), ('pf_wlamp', 34, 28),
                ('x_boulder_grey', 30, 65), ('x_boulder_grey', 40, 63) if 0 else ('x_boulder_grey', 58, 85), ('x_boulder_grey', 50, 70), ('x_boulder_grey', 64, 72), ('x_boulder_grey', 53, 20), ('x_boulder_grey', 21, 60), ('x_boulder_grey', 6, 71), ('nt_reed1', 38, 53), ('nt_reed1', 30, 54), ('nt_reed1', 27, 55), ('nt_reed1', 46, 40), ('nt_reed1', 13, 62)): h.put(n, x, y)
F = [4939, 4941, 5639]
for x0, y0, w, n in ((29, 63, 2, 1), (32, 63, 2, 1), (14, 18, 2, 1), (19, 18, 2, 1), (60, 35, 1, 3), (34, 29, 1, 3)):
    for y in range(y0, y0 + n):
        for x in range(x0, x0 + w): h.tile(F[(x * 2 + y) % 3], (x, y))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
