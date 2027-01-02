"""Kingsmead (756).  The idea: hay.  It's the biggest field in the country and nobody's cut it but where people walk, so you go about in lanes mown through grass as high as your chest,
between the brook and the foot of the Crownwall; the horses have the short bit up by the forge.  0 the meadow, 2 the stud's shelf, the Crownwall 7 and up.
It's fair day and it's haymaking.  Everything here either eats hay, cuts it, or has come to be sold.
Small places: the field that's half cut, with a Scyther going along the edge of what's standing; the ring where they trot what's for sale; the forge, a log house with the shoeing floor in the lean-to, and
somebody waiting for a shoe (the house is Marl's); the scar where the
glass came down, where no hay grows; and a flock on its way to the fair that has stopped to eat in the gap."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(74, 90, '#')
# ---- the meadow, all one piece, lying across the map from the west road to the east
d.area('.', (0, 36), (6, 32), (16, 30), (26, 27), (40, 25), (54, 24), (62, 21), (74, 22), (74, 36), (68, 41), (62, 46), (60, 56), (50, 58), (44, 63), (36, 66), (26, 70), (16, 69), (12, 60), (6, 54), (0, 52))
# ---- the stud, on its shelf
d.area('.', (12, 14), (20, 11), (34, 13), (48, 13), (51, 17), (50, 24), (40, 26), (24, 27), (13, 24))
# ---- the gap in the wall
d.area('.', (51, 54), (60, 54), (61, 64), (60, 72), (67, 73), (67, 79), (61, 82), (60, 90), (50, 90), (49, 80), (52, 72), (51, 63))
# ---- the brook: down from the Crownwood, round the back of the fair, and away west
d.run('~', 3, (57, -2), (55, 9), (53, 16), (52, 24), (48, 31), (47, 38), (43, 44), (35, 50), (27, 55), (17, 60), (9, 67), (3, 74), (-3, 78))
d.area('~', (29, 50), (36, 48), (40, 50), (38, 55), (31, 58), (26, 57))                                       # where the horses drink
# ---- the hay that's standing
d.area('g', (0, 48), (8, 48), (18, 48), (30, 48), (34, 45), (40, 43), (38, 48), (28, 51), (18, 57), (9, 56), (4, 53), (0, 52), on='.')
d.area('g', (3, 35), (9, 32), (13, 31), (13, 37), (11, 41), (0, 42), (0, 37), on='.'); d.area('g', (16, 30), (24, 29), (23, 32), (18, 33), on='.')
d.area('g', (40, 26), (50, 25), (47, 31), (45, 36), (42, 34), (40, 30), on='.')
d.area('g', (51, 26), (62, 22), (70, 22), (68, 26), (58, 28), (52, 32), on='.')
d.area('g', (50, 36), (57, 33), (57, 44), (54, 52), (47, 56), (40, 57), (45, 48), (49, 42), on='.')
d.area('g', (62, 33), (74, 32), (74, 36), (67, 42), (62, 46), on='.')
d.area('g', (26, 28), (30, 28), (30, 33), (28, 35), (26, 32), on='.')
# ---- and what was cut this morning
d.area('w', (13, 33), (18, 33), (25, 31), (26, 35), (23, 38), (14, 39), (12, 40), (12, 36), on='.')
d.area('"', (18, 63), (26, 61), (27, 64), (25, 70), (17, 69), on='.'); d.area('"', (40, 60), (48, 58), (44, 63), (37, 66), (36, 64), on='.')
d.area('"', (62, 73), (67, 74), (66, 79), (61, 81), on='.'); d.area('"', (50, 72), (53, 70), (52, 77), (50, 80), (49, 78), on='.'); d.area('p', (13, 21), (18, 21), (22, 25), (22, 27), (14, 25), on='.')
d.area('g', (58, 55), (61, 54), (61, 63), (59, 61), on='.'); d.area('"', (51, 60), (53, 60), (53, 67), (51, 69), on='.'); d.area('"', (57, 83), (60, 81), (60, 90), (58, 88), on='.')
# ---- the lanes
d.run('_', 3, (-3, 45), (9, 45), (14, 42), (21, 40), (31, 40), (39, 37), (46, 34), (54, 34), (59, 30), (66, 28), (78, 28), off='~')
d.run('_', 3, (59, 30), (59, 41), (57, 50), (55, 58), (57, 66), (54, 73), (55, 80), (55, 93), off='~')
d.run('_', 2, (31, 40), (32, 33), (31, 28), (31, 18), off='~'); d.run('_', 2, (31, 24), (22, 23), (18, 19), (17, 18), off='~'); d.run('_', 2, (56, 57), (47, 59), (39, 62), (31, 64), off='~')
COVER = d.text()
KEY = dict(p='tg_pink', g='tg_gold', w=['gr_worn00', 'gr_worn01', 'gr_worn10', 'gr_worn11'])
h = Sketch(74, 90, 53, rock('chalk'), "0-89| 0", COVER, KEY, wood=['tr_oak'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
edge(h, 2, (0, 24), (6, 26), (13, 27), (25, 26), (39, 24), (49, 21), (58, 18), (66, 15)); edge(h, 1, (0, 26), (5, 27), (12, 28), (26, 27), (41, 25), (49, 22), (60, 19), (68, 16)); h.settle()
# ---- the Crownwall: a big body of it either side of the gap, and a higher one behind
WEST = mass(h, 0, 4, (0, 94), (0, 82), (10, 75), (20, 73), (29, 69), (38, 66), (46, 63), (50, 63), (50, 72), (48, 80), (48, 94)); EAST = mass(h, 0, 4, (61, 94), (62, 83), (69, 80), (69, 71), (63, 71), (62, 57), (63, 48), (69, 43), (78, 38), (78, 94))
TOP = mass(h, 4, 4, (0, 96), (0, 90), (11, 83), (24, 80), (33, 74), (42, 71), (45, 73), (43, 82), (42, 96)) | mass(h, 4, 4, (66, 96), (68, 87), (72, 82), (72, 66), (68, 62), (68, 55), (73, 49), (80, 45), (80, 96))
for m in (WEST, EAST): h.wild &= ~m; h.cleared |= m
h.wild |= (WEST | EAST) & (h.ht == 4) | TOP & (h.ht == 8); h.ridges = True; h.settle()
h.flight(30, 26, 2, 2, 'chalk'); h.planks(45, 33, 51, 35, 'pier')
for x, y in ((6, 37), (19, 34), (12, 50), (31, 46), (65, 34), (53, 42), (41, 28), (64, 24), (42, 16), (25, 24)): h.tree('tr_oak', x, y)          # one oak to a field
F = [4939, 4941, 5639]
# ---- the stud: the Rapidash has a paddock to itself; the young ones share the long one down to the brook
h.rail(22, 13, 28, 21, ((28, 17), (28, 18), (28, 19))); h.rail(35, 14, 48, 21, ((35, 17), (35, 18), (35, 19)))
for n, x, y in (('pf_hayrick', 38, 15), ('hb_barrel2', 36, 14), ('hb_barrel2', 23, 13)): h.put(n, x, y)
# ---- the forge: its back to the wood, the fire outside in summer
h.house('tl2', 17, 16)
for n, x, y in (('fw_brazier', 14, 16), ('hb_barrel2', 21, 16), ('wr_rack', 12, 15), ('nt_log', 12, 18), ('nt_log', 13, 19)): h.put(n, x, y)
for x, y in ((15, 17), (15, 18), (19, 17)): h.tile(F[y % 3], (x, y))
# ---- the half-cut field: ricks where the Scyther has been, and the cart that comes for them
for n, x, y in (('pf_hayrick', 14, 35), ('pf_hayrick', 17, 37), ('pf_hayrick', 22, 33), ('wr_supply', 22, 36), ('nt_log', 16, 33)): h.put(n, x, y)
# ---- the keeper's hut at the foot of the stud's bank
for n, x, y in (('hb_shed', 36, 28), ('hb_barrel2', 38, 28), ('pf_hayrick', 34, 29)): h.put(n, x, y)
# ---- the fair: the ring by the road, benches round it, the tents and stalls beyond with the brook behind them
h.rail(20, 42, 28, 45, ((24, 42), (25, 42), (24, 45), (25, 45)))
for n, x, y in (('pf_logbench', 21, 46), ('pf_logbench', 27, 46), ('wr_tent_r', 30, 42), ('wr_tent_w', 34, 41), ('wr_tent_b', 37, 40), ('pf_wagon', 16, 44), ('hb_boxes', 14, 46), ('hb_barrel2', 33, 43), ('hb_boxes2', 40, 41), ('lm_stall_a', 34, 34), ('lm_stall_b', 26, 37), ('hb_crates4', 26, 36), ('pf_signpost', 39, 39)): h.put(n, x, y)
# ---- the scar: the stone says who was under it when the glass came down.  Nothing's grown there since
for n, x, y in (('pf_roadstone', 31, 61), ('cr_clear_e', 33, 65), ('cr_clear_e', 30, 66), ('cr_blue_c', 32, 67), ('cr_blue_c', 35, 65), ('cr_clear_e', 28, 65), ('cr_blue_c', 31, 65), ('cr_clear_t', 34, 63)): h.put(n, x, y)
h.tile(F[0], (30, 61)); h.tile(F[1], (32, 61))
# ---- signs, a light at the foot of the stud's steps, one where the road crosses and one where it forks; and what the brook has brought down
for n, x, y in (('pf_signpost', 6, 42), ('pf_signpost', 66, 25), ('pf_signpost', 51, 83), ('pf_wlamp', 29, 23), ('pf_wlamp', 44, 30), ('pf_wlamp', 62, 30), ('x_boulder_grey', 54, 20), ('x_boulder_grey', 20, 60), ('x_boulder_grey', 6, 71), ('x_boulder_grey', 50, 69),
                ('nt_reed1', 38, 53), ('nt_reed1', 37, 54), ('nt_reed1', 30, 56), ('nt_reed1', 29, 56), ('nt_reed1', 46, 40), ('nt_reed1', 13, 62), ('nt_reed1', 14, 61), ('nt_reed1', 32, 49)): h.put(n, x, y)
# ---- who's here
h.life('SCYTHER', 13, 34, 'walks', path=[(13, 38)], face='left', why='mows the field: up the edge of the standing hay and back down it')
h.life('MUDSDALE', 24, 37, 'stands', face='right', why='in front of the hay cart, waiting to be told')
h.life('MUDSDALE', 20, 18, 'stands', face='up', why="at the forge door, next in line for a shoe")
h.life('PONYTA', 40, 19, 'grazes', face='left', why='one of the two young ones in the long paddock')
h.life('MUDBRAY', 36, 32, 'grazes', face='right', why="the keeper's own, not for sale, whatever anybody offers")
h.life('DODRIO', 21, 43, 'walks', path=[(27, 43), (27, 44), (21, 44), (21, 43)], face='right', why='being trotted round the ring; all three heads think they are winning')
h.life('MUDBRAY', 17, 46, 'stands', face='left', why='came off the wagon this morning and is to be sold')
h.life('LOMBRE', 33, 53, 'swims', path=[(36, 53), (36, 51)], why='has the pool the horses drink at, and pulls their tails')
h.life('LOTAD', 31, 55, 'swims', path=[(28, 55)], why='looks like a leaf until it moves')
h.life('GOGOAT', 34, 58, 'stands', face='up', why='down at the pool for its evening drink')
h.life('SAWSBUCK', 29, 63, 'stands', face='right', why='stands by the stone most evenings; nobody knows why this one')
h.life('DUBWOOL', 61, 74, 'stands', face='down', why='leads the flock, and has led it off the road')
h.life('WOOLOO', 62, 77, 'grazes', why='eating what it was told not to')
h.life('WOOLOO', 64, 79, 'grazes', why='so is this one')
h.life('WOOLOO', 60, 79, 'sleeps', why='has walked from Wallshadow and is done walking')
h.life('HERDIER', 59, 73, 'walks', path=[(59, 81)], face='down', why='runs up and down behind them, trying to get them back on the road to the fair')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
