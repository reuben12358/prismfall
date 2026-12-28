"""The Jawbone Ridge (780).  The idea: you walk through the mouth.  The road goes along the gum with teeth hanging over it and teeth coming up to meet them, and one that fell out lies right
across it, so you climb out over the ridge and in again at the back.  A stream comes down off the ridge, under the road, into the hollow where the tongue was.  0 the hollow, 4 the gum, 8 the ridge."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(96, 58, '#')
# ---- the ridge
d.area('.', (12, 6), (17, 1), (26, 1), (36, 4), (48, 3), (62, 4), (72, 3), (76, 6), (76, 12), (86, 11), (86, 17), (66, 19), (20, 19), (12, 16))
# ---- the gum, one long bend of it
d.area('.', (0, 20), (10, 19), (24, 19), (48, 21), (68, 19), (84, 19), (92, 18), (96, 21), (96, 34), (86, 35), (76, 37), (62, 36), (48, 37), (34, 36), (20, 36), (8, 35), (0, 34))
# ---- the hollow
d.area('.', (18, 39), (30, 38), (48, 40), (64, 38), (76, 38), (82, 42), (87, 47), (86, 53), (82, 58), (70, 58), (66, 53), (58, 55), (44, 56), (32, 55), (24, 51), (18, 45))
# ---- the stream, the tarn it starts in and the lake it ends in
d.area('~', (14, 7), (20, 6), (24, 8), (24, 11), (19, 14), (14, 13), (12, 9)); d.run('~', 4, (17, 12), (14, 17), (14, 24), (17, 30), (18, 36), (21, 43), (28, 46))
d.area('~', (24, 44), (33, 47), (38, 42), (47, 41), (58, 41), (64, 44), (62, 50), (54, 53), (44, 54), (36, 52), (27, 49))
d.area('.', (31, 49), (35, 50), (34, 55), (30, 54)); d.area('.', (31, 38), (39, 38), (39, 46), (32, 46))
# ---- the road
d.run('_', 4, (-4, 28), (8, 28), (20, 27), (34, 29), (44, 29), off='~'); d.run('_', 4, (53, 29), (62, 28), (74, 28), (86, 27), (100, 28), off='~')
d.run('_', 3, (25, 28), (25, 16), (34, 15), (48, 16), (62, 15), (66, 17), (66, 28), off='~'); d.run('_', 3, (70, 28), (70, 38), (72, 43), (77, 48), (78, 61), off='~'); d.run('_', 3, (71, 43), (62, 44), (50, 44), (36, 44), off='~')
# ---- what lives between teeth
d.area('a', (26, 2), (36, 5), (44, 5), (40, 9), (30, 11), (26, 7), on='.'); d.area('a', (66, 5), (75, 5), (76, 11), (70, 12), (66, 9), on='.'); d.area('a', (2, 21), (11, 20), (11, 25), (2, 26), on='.'); d.area('a', (0, 31), (14, 30), (15, 35), (6, 35), (0, 34), on='.')
d.area('a', (20, 30), (32, 32), (34, 36), (21, 36), on='.'); d.area('a', (70, 20), (82, 20), (80, 25), (70, 25), on='.'); d.area('a', (74, 31), (94, 30), (96, 33), (86, 35), (76, 36), on='.'); d.area('a', (85, 19), (92, 18), (95, 22), (88, 24), on='.')
d.area('a', (64, 49), (72, 46), (73, 51), (68, 57), (65, 53), on='.'); d.area('a', (81, 44), (87, 47), (86, 53), (82, 57), (81, 50), on='.'); d.area('a', (19, 39), (24, 39), (22, 42), (19, 42), on='.'); d.area('a', (22, 48), (30, 51), (30, 55), (25, 52), on='.'); d.area('a', (48, 53), (60, 52), (64, 54), (50, 56), on='.')
COVER = d.text()
KEY = dict(a='tg_straw')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(96, 58, 60, rock('bone'), "0-57| 0", COVER, KEY, wood=['x_dead_bone'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='bone', shade='e', hedge='char', ground=G4)
Y, X = np.mgrid[0:58, 0:96]
edge(h, 8, (0, 14), (9, 16), (22, 17), (69, 17), (80, 16), (87, 15)); edge(h, 7, (0, 15), (8, 17), (22, 18), (69, 18), (81, 17), (88, 16)); edge(h, 6, (0, 17), (7, 18), (22, 19), (69, 19), (82, 18), (89, 17)); edge(h, 5, (0, 19), (6, 19), (22, 20), (69, 20), (83, 19), (90, 18))
edge(h, 4, (0, 33), (9, 34), (24, 34), (62, 34), (79, 33), (88, 32)); edge(h, 3, (0, 34), (8, 35), (25, 36), (61, 35), (80, 34), (89, 34)); edge(h, 2, (0, 36), (7, 36), (26, 37), (45, 38), (60, 36), (81, 36), (90, 35)); edge(h, 1, (0, 37), (6, 37), (27, 38), (44, 39), (59, 37), (82, 38), (91, 36))
land = ND.binary_closing(np.pad(h.c != '#', 4, mode='edge'), np.ones((3, 3)))[4:-4, 4:-4]; far = ND.distance_transform_cdt(~np.pad(land, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = h.ht + np.where(land, 0, np.minimum(far, 4)); h.ridges = True; h.settle(); h.wild = far >= 4
def tooth(cx, cy, rx, ry, base, n=4):
    for i in range(n): h.raise_(base + 1 + i, ND.binary_opening(np.pad(((X - cx) / max(1.6, rx - i * 1.05)) ** 2 + ((Y - cy + i * .55) / max(1.5, ry - i * .8)) ** 2 <= 1, 6, mode='edge'), np.ones((3, 3)))[6:-6, 6:-6])
for cx, cy, r in ((31, 1, 3.6), (39, 1.5, 4.2), (47, 1, 4), (55, 1.5, 4.4), (63, 1, 3.8), (70, 1, 3.2)): tooth(cx, cy, r, r, 8, 3)                                                                                          # the back teeth
tooth(79, 9.5, 6.2, 4.4, 8, 4)                                                                         # the biggest, with a hole in it
for cx, cy, r in ((39, 22.5, 3.4), (44.5, 23, 3.2), (55, 22.5, 3.4), (60.5, 22, 3)): tooth(cx, cy, r, r + .6, 4, 3)                                                                                                            # hanging from the ridge
for cx, cy, r in ((37, 34, 3.2), (43, 35, 3.4), (56, 34.6, 3.4), (62, 33.6, 2.8)): tooth(cx, cy, r, r, 4, 3)                                                                                                                    # and the ones that meet them
tooth(49, 28.5, 4.6, 9.5, 4, 4)                                                                        # the one that fell out
h.settle(); h.wet &= h.ht % 4 == 0; h.wet |= (h.c == '~') & (far == 0)
h.flight(24, 17, 3, 4, 'bone'); h.flight(65, 17, 3, 4, 'bone'); h.flight(69, 34, 3, 4, 'bone'); h.planks(11, 26, 20, 29, 'pier'); h.planks(38, 42, 65, 44, 'pier')
h.put('pf_minemouth', 78, 10); h.raws += [(1, 79, 12, 22778), (2, 79, 12, 0)]; m = mass(h, 8, 3, (44, 12), (53, 12), (53, 14), (44, 14)); h.wild &= ~m; h.settle(); h.put('pf_minemouth', 47, 11); h.raws += [(1, 48, 13, 22778), (2, 48, 13, 0)]
for n, x, y in (('pf_signpost', 6, 25), ('pf_signpost', 90, 25), ('pf_signpost', 44, 15), ('pf_signpost', 74, 52), ('fw_stone', 28, 12), ('hb_crane', 55, 14) if 0 else ('hb_crane', 54, 10), ('cv_cart', 42, 13), ('hb_boxes', 40, 11), ('wr_tent_bone', 81, 22), ('fw_brazier', 79, 24), ('hb_barrel2', 86, 24), ('fw_brazier', 46, 12), ('fw_brazier', 50, 12), ('fw_brazier', 77, 12), ('fw_brazier', 81, 12), ('fw_brazier', 22, 24), ('fw_brazier', 28, 23), ('fw_brazier', 63, 24), ('fw_brazier', 69, 24), ('fw_brazier', 68, 32), ('fw_brazier', 73, 32),
                ('x_dead_bone', 7, 21), ('x_dead_bone', 30, 6), ('x_dead_bone', 68, 7), ('x_dead_bone', 31, 32), ('x_dead_bone', 73, 21), ('x_dead_bone', 84, 31), ('x_dead_bone', 67, 48), ('x_dead_bone', 83, 50), ('x_dead_bone', 10, 31), ('x_dead_bone', 23, 48), ('x_dead_bone', 28, 38), ('x_boulder_salt', 24, 12), ('x_boulder_salt', 33, 11), ('x_boulder_salt', 72, 13), ('x_boulder_salt', 22, 33), ('x_boulder_salt', 32, 24), ('x_boulder_salt', 67, 23) if 0 else ('x_boulder_salt', 86, 32), ('x_boulder_salt', 75, 41), ('x_boulder_salt', 63, 49), ('x_boulder_salt', 27, 41), ('x_boulder_salt', 2, 23),
                ('x_boulder_salt', 13, 13), ('x_boulder_salt', 15, 13), ('wr_bones1', 34, 8), ('wr_bones0', 74, 24), ('wr_bones1', 72, 48), ('wr_bones0', 28, 21), ('hb_boat1', 44, 48), ('nr_colfall', 60, 13)): h.put(n, x, y)
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
