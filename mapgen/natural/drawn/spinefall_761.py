"""Spinefall Gorge (761).  The idea: the river comes down a backbone, and a backbone's got a curve in it.  The joints break the water every few paces all the way round the bend, the ribs
stand up either side, and where it goes over a step it drops.  The nest's on the dry stone between the two arms of the first fall.  0 the bottom, 4 the middle, 8 the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 90, '#')
# ---- the top: the ledge the road comes in on, and the far bank
d.area('.', (31, 0), (42, 0), (43, 5), (38, 10), (34, 17), (24, 17), (18, 20), (10, 20), (11, 14), (18, 9), (21, 2), (28, 1))
d.area('.', (41, 17), (45, 12), (53, 7), (59, 9), (60, 21), (50, 21))
# ---- the middle, west shelf and east, and the way between
d.area('.', (9, 20), (20, 20), (26, 23), (27, 30), (24, 37), (23, 49), (14, 50), (8, 49), (4, 47), (4, 40), (8, 36), (5, 32), (7, 24))
d.area('.', (28, 21), (44, 21), (45, 30), (42, 35), (36, 38), (27, 29)); d.area('.', (42, 21), (60, 20), (61, 29), (66, 35), (68, 46), (66, 53), (56, 51), (48, 50), (38, 49), (30, 49), (28, 44), (36, 38), (43, 33), (44, 27))
# ---- the bottom
d.area('.', (20, 49), (30, 49), (33, 55), (34, 62), (38, 68), (38, 74), (42, 80), (45, 90), (20, 90), (16, 83), (8, 80), (0, 80), (0, 72), (11, 72), (19, 69), (21, 60))
d.area('.', (46, 62), (52, 62), (54, 68), (56, 74), (52, 78), (48, 73))
# ---- the river
d.run('~', 5, (64, -3), (56, 4), (47, 9), (40, 15), (36, 18), off='')
d.area('~', (26, 16), (43, 16), (43, 25), (40, 29), (36, 31), (30, 30), (26, 27)); d.area('.', (31, 21), (37, 21), (39, 24), (38, 27), (35, 28), (32, 28), (30, 26), (30, 23))      # it parts round the nest
d.run('~', 6, (34, 30), (32, 35), (27, 40), (26, 45), (31, 50), (37, 54), (41, 60), (42, 66), (44, 72), (50, 80), (56, 86), (58, 95))
d.area('~', (38, 57), (46, 58), (47, 66), (43, 72), (38, 66))
# ---- the road
d.run('_', 3, (36, -3), (36, 4), (31, 8), (24, 11), (18, 14), (15, 17), (15, 25), (17, 33), (17, 41), (20, 45), (22, 46), (36, 46), (46, 46), (52, 44), (59, 44), (59, 42), off='~')
d.run('_', 3, (22, 46), (22, 52), (24, 55), (25, 60), (24, 68), (18, 74), (8, 76), (-3, 76), off='~'); d.run('_', 2, (38, 6), (42, 9), (53, 9), (56, 12), (56, 28), (52, 36), (49, 44), off='~'); d.run('_', 2, (26, 68), (34, 70), (50, 70), off='~')
# ---- what lives on a cliff
d.area('a', (5, 26), (10, 22), (13, 24), (13, 30), (10, 36), (6, 33), on='.'); d.area('a', (19, 24), (26, 24), (26, 32), (23, 36), (20, 34), on='.'); d.area('a', (8, 38), (14, 36), (15, 43), (10, 47), (6, 44), on='.')
d.area('a', (45, 24), (54, 23), (53, 31), (47, 37), (40, 42), (36, 42), (44, 33), on='.'); d.area('a', (58, 30), (64, 34), (67, 42), (64, 45), (61, 39), on='.'); d.area('a', (54, 47), (66, 47), (65, 53), (57, 50), on='.')
d.area('a', (19, 10), (24, 3), (28, 3), (29, 6), (22, 9), on='.'); d.area('a', (24, 14), (32, 11), (33, 16), (25, 16), on='.'); d.area('a', (28, 55), (32, 56), (34, 63), (37, 68), (31, 67), (28, 61), on='.')
d.area('a', (26, 74), (36, 73), (41, 80), (43, 88), (33, 88), (28, 80), on='.'); d.area('a', (4, 79), (14, 79), (22, 77), (24, 85), (20, 88), (15, 83), on='.')
COVER = d.text()
KEY = dict(a='tg_straw')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(72, 90, 60, rock('bone'), "0-89| 0", COVER, KEY, wood=['x_dead_bone'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='bone', shade='e', hedge='char', ground=G4)
land = ND.binary_closing(np.pad(h.c != '#', 4, mode='edge'), np.ones((3, 3)))[4:-4, 4:-4]
for k, (a, b, c, e, f) in enumerate(((16, 17, 17, 16, 13), (17, 18, 18, 17, 14), (20, 19, 19, 18, 17), (21, 20, 20, 19, 18))): edge(h, 8 - k, (0, a), (9 - k, b - 0), (26, c), (45 + k, e), (59 + k, f))
for k, (a, b, c, e, f) in enumerate(((46, 48, 48, 51, 53), (48, 49, 49, 52, 54), (51, 50, 50, 54, 57), (52, 51, 51, 55, 58))): edge(h, 4 - k, (0, a), (11 - k, b), (43 + k, e), (57 + k, f))
h.settle(); far = ND.distance_transform_cdt(~np.pad(land, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = h.ht + np.minimum(far, 5); h.ridges = True; h.settle(); h.wild = (far >= 5)
h.flight(14, 17, 3, 4, 'bone'); h.flight(55, 16, 2, 4, 'bone'); h.flight(21, 48, 3, 4, 'bone')
h.planks(43, 8, 52, 9, 'pier'); h.planks(22, 45, 33, 47, 'pier'); h.planks(37, 69, 48, 71, 'pier'); h.planks(24, 25, 30, 26, 'pier')
for b, n, pts in ((4, 2, ((46, 38), (50, 37), (51, 41), (48, 43), (44, 42))), (0, 2, ((14, 78), (18, 77), (21, 79), (19, 81), (15, 81))), (8, 2, ((32, 1), (34, 1), (34, 4), (32, 5), (30, 3))) if 0 else (4, 2, ((9, 33), (12, 31), (15, 33), (14, 36), (10, 36))), (0, 2, ((27, 71), (32, 72), (33, 75), (28, 76), (26, 74)))):
    q = mass(h, b, n, *pts); h.cleared |= q
m = mass(h, 4, 3, (55, 34), (64, 34), (64, 40), (55, 40)); h.wild &= ~m; h.settle()
h.put('pf_minemouth', 58, 37); h.raws += [(1, 59, 39, 22778), (2, 59, 39, 0)]
BACK = [(51, 5), (47, 11), (41, 13), (35, 31), (32, 35), (28, 39), (26, 42), (35, 53), (39, 56), (41, 60), (42, 64), (41, 67), (44, 73), (47, 77), (51, 81), (54, 85)]                    # the backbone, joint by joint
for x, y in BACK: h.put('x_boulder_salt', x, y)
for x, y in ((48, 5), (52, 8), (42, 11), (32, 30), (38, 32), (28, 35), (34, 37), (24, 38), (30, 41), (36, 58), (44, 58), (38, 63), (46, 62), (41, 74), (47, 72), (44, 79), (51, 77), (48, 84), (55, 81)): h.put('pf_whalebone', x, y)                 # and the ribs either side of it
for n, x, y in (('pf_signpost', 32, 5), ('pf_signpost', 56, 44), ('pf_signpost', 6, 73), ('wr_tent_bone', 51, 64), ('hb_crates4', 49, 73), ('fw_brazier', 48, 66), ('fw_brazier', 31, 23), ('fw_brazier', 37, 23), ('fw_brazier', 56, 38), ('fw_brazier', 62, 38), ('fw_brazier', 12, 16), ('fw_brazier', 18, 16), ('fw_brazier', 54, 14), ('fw_brazier', 58, 14), ('fw_brazier', 20, 46) if 0 else ('fw_brazier', 25, 53), ('fw_brazier', 19, 53),
                ('x_dead_bone', 9, 21), ('x_dead_bone', 22, 20), ('x_dead_bone', 44, 19), ('x_dead_bone', 13, 43), ('x_dead_bone', 60, 30), ('x_dead_bone', 41, 42), ('x_dead_bone', 29, 53), ('x_dead_bone', 36, 80), ('x_dead_bone', 21, 81), ('x_dead_bone', 28, 0), ('x_dead_bone', 13, 13), ('x_dead_bone', 30, 63), ('x_dead_bone', 63, 48),
                ('wr_bones1', 26, 5), ('wr_bones0', 7, 30), ('wr_bones1', 62, 50), ('wr_bones0', 30, 78), ('x_boulder_salt', 22, 8), ('x_boulder_salt', 4, 42), ('x_boulder_salt', 24, 31), ('x_boulder_salt', 45, 33), ('x_boulder_salt', 65, 44), ('x_boulder_salt', 36, 73), ('x_boulder_salt', 18, 85), ('x_boulder_salt', 58, 24), ('nr_colfall', 51, 26), ('nr_colfall', 21, 60)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
