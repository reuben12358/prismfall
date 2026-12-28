"""The Vertebrae (773).  The idea: it's a stair, and every step of it is a bone.  Round stone drums as wide as a village, one on top of another, each a bit off the last one's middle: you go
over the rim of one, across it, and over the rim of the next.  The rock's grown up round them.  12 the top drum, 8, 4, and 0 the trailhead."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
Y, X = np.mgrid[0:120, 0:64]
DRUMS = ((36, 10, 26, 19, 12), (25, 45, 33, 20, 8), (38, 78, 30, 19, 4), (28, 110, 24, 20, 0))             # middle, width, depth, how high it stands
round_ = lambda cx, cy, rx, ry: ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 <= 1
d = Canvas(64, 120, '#')
for cx, cy, rx, ry, top in DRUMS: d.g[ND.binary_opening(np.pad(round_(cx, cy, rx, ry), 4, mode='edge'), np.ones((3, 3)))[4:-4, 4:-4]] = '.'
d.area('.', (26, -2), (39, -2), (39, 4), (26, 4)); d.area('.', (-2, 52), (6, 52), (6, 64), (-2, 64)); d.area('.', (26, 114), (39, 114), (39, 122), (26, 122))
# ---- the road: rim to rim
d.run('_', 3, (32, -3), (32, 6), (35, 14), (35, 30)); d.run('_', 3, (35, 32), (34, 40), (30, 48), (25, 55), (25, 66)); d.run('_', 3, (-3, 58), (12, 58), (25, 56)); d.run('_', 3, (25, 69), (25, 71), (28, 77), (35, 84), (38, 90), (38, 97)); d.run('_', 3, (38, 100), (36, 106), (32, 112), (32, 123))
# ---- the hollows in them, where the marrow was: one to a drum, always on the side away from the road
d.area('~', (47, 8), (53, 7), (58, 11), (57, 17), (51, 21), (46, 20), (44, 14)); d.area('~', (3, 38), (9, 33), (17, 33), (21, 37), (20, 43), (13, 47), (6, 46)); d.area('~', (52, 72), (59, 70), (65, 74), (65, 82), (58, 87), (52, 84), (49, 78)); d.area('~', (8, 109), (14, 107), (20, 110), (21, 116), (16, 120), (10, 118))
# ---- what gets a hold on bone: it grows in the angle under a rim, and round the edge
d.area('a', (12, 3), (20, -2), (26, -2), (26, 6), (20, 9), (16, 17), (22, 24), (20, 26), (12, 20), (9, 11), on='.'); d.area('a', (42, -2), (58, -2), (63, 6), (62, 16), (58, 22), (60, 10), (54, 5), (43, 4), on='.'); d.area('a', (40, 20), (45, 22), (52, 22), (47, 28), (40, 28), on='.')
d.area('a', (12, 29), (22, 31), (33, 34), (33, 38), (27, 42), (22, 34), on='.'); d.area('a', (40, 33), (50, 31), (58, 38), (59, 50), (54, 58), (51, 54), (53, 44), (48, 39), (40, 38), on='.'); d.area('a', (0, 47), (7, 48), (15, 49), (24, 47), (22, 53), (10, 55), (-2, 54), on='.'); d.area('a', (2, 61), (12, 62), (21, 60), (22, 64), (14, 64), on='.'); d.area('a', (30, 58), (37, 54), (45, 55), (44, 61), (36, 64), (29, 64), on='.')
d.area('a', (30, 70), (40, 68), (50, 64), (56, 66), (50, 71), (47, 77), (40, 78), (33, 75), on='.'); d.area('a', (8, 72), (16, 70), (23, 71), (26, 79), (19, 83), (10, 86), on='.'); d.area('a', (44, 87), (54, 89), (50, 95), (43, 96), on='.'); d.area('a', (18, 88), (27, 86), (34, 91), (34, 96), (24, 94), on='.')
d.area('a', (4, 97), (12, 97), (22, 100), (30, 102), (32, 106), (26, 108), (18, 102), (8, 102), on='.'); d.area('a', (42, 102), (50, 101), (53, 110), (50, 122), (38, 122), (37, 115), (44, 110), on='.'); d.area('a', (22, 112), (30, 112), (30, 122), (20, 122), on='.')
COVER = d.text()
KEY = dict(a='tg_straw')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(64, 120, 60, rock('bone'), "0-119| 0", COVER, KEY, wood=['x_dead_bone'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'pale')], steps='bone', shade='e', hedge='char', ground=G4)
cheb = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
for cx, cy, rx, ry, top in DRUMS[:3][::-1]: o = cheb(~ND.binary_opening(np.pad(round_(cx, cy, rx, ry), 4, mode='edge'), np.ones((3, 3)))[4:-4, 4:-4]); h.ht = np.where(o <= 4, np.maximum(h.ht, top - o), h.ht)
h.ht[52:65, 0:4] = np.maximum(h.ht[52:65, 0:4], 8)
floor = h.c != '#'; far, (iy, ix) = ND.distance_transform_edt(~floor, return_indices=True); far = cheb(~floor)
h.ht = np.where(floor, h.ht, h.ht[iy, ix] + np.minimum(far, 5)); h.ridges = True; h.settle(); h.wild = far >= 5; h.wet &= h.ht % 4 == 0
for b, n, pts in ((12, 3, ((20, 11), (25, 9), (30, 11), (31, 15), (28, 18), (22, 18), (19, 15))), (8, 3, ((40, 43), (45, 41), (50, 43), (52, 47), (49, 51), (43, 51), (40, 48))), (4, 2, ((29, 80), (33, 81), (35, 85), (33, 88), (29, 88), (27, 84))), (0, 2, ((37, 106), (42, 105), (44, 108), (42, 111), (38, 111)))):
    m = mass(h, b, n, *pts); h.cleared |= m                                                            # knuckles: every bone's got one, and it's never in the middle
h.settle(); h.flight(34, 28, 3, 4, 'bone'); h.flight(24, 64, 3, 4, 'bone'); h.flight(37, 96, 3, 4, 'bone')
for x, y in ((30, 4), (35, 5) if 0 else (36, 3), (31, 13), (39, 13), (33, 21), (39, 20), (38, 36), (31, 36), (33, 43), (26, 44), (22, 54) if 0 else (28, 52), (21, 60), (28, 61), (22, 71), (30, 71), (26, 78), (36, 79), (25, 82), (41, 87), (34, 103), (40, 104), (29, 111), (36, 111), (36, 117)): h.put('pf_whalebone', x, y)          # ribs, a pair to every bend of the road
for n, x, y in (('pf_signpost', 28, 4), ('pf_signpost', 6, 55), ('pf_signpost', 28, 116), ('fw_brazier', 33, 26), ('fw_brazier', 37, 26), ('fw_brazier', 23, 62), ('fw_brazier', 27, 62), ('fw_brazier', 36, 94), ('fw_brazier', 40, 94), ('lm_statue', 27, 18), ('lm_pylon', 44, 81), ('lm_gen', 38, 86), ('wr_tent_bone', 42, 87) if 0 else ('hb_crates4', 40, 83), ('hb_crane', 14, 82), ('hb_boxes', 20, 87), ('nr_colfall', 38, 53), ('nr_colfall', 14, 24),
                ('x_boulder_salt', 43, 8), ('x_boulder_salt', 42, 24), ('x_boulder_salt', 59, 17), ('x_boulder_salt', 22, 38), ('x_boulder_salt', 4, 45) if 0 else ('x_boulder_salt', 1, 43), ('x_boulder_salt', 38, 50), ('x_boulder_salt', 46, 73), ('x_boulder_salt', 48, 82), ('x_boulder_salt', 14, 87), ('x_boulder_salt', 22, 117), ('x_boulder_salt', 7, 107), ('x_boulder_salt', 36, 114),
                ('x_dead_bone', 15, 0), ('x_dead_bone', 57, 2), ('x_dead_bone', 11, 21), ('x_dead_bone', 28, 38), ('x_dead_bone', 55, 41), ('x_dead_bone', 12, 49), ('x_dead_bone', 39, 57), ('x_dead_bone', 12, 74), ('x_dead_bone', 40, 73), ('x_dead_bone', 48, 90), ('x_dead_bone', 45, 104), ('x_dead_bone', 26, 116), ('wr_bones0', 32, 17), ('wr_bones1', 36, 47), ('wr_bones0', 16, 91), ('wr_bones1', 40, 17)): h.put(n, x, y)
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
