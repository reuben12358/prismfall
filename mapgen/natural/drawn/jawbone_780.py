"""The Jawbone Ridge (780).  The idea: you walk along the gum.  A row of teeth stands up along the back of the ridge and another along the front of it, every one a stack of rock that comes
to a point, and there's a gap at each end where the stairs are because those ones fell out.  0 the basin, 4 the shelves, 8 the ridge."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-57| 0 #*96
// ----- the ridge
3-17| 14 .*62
1-5| 15 .*20
11-17| 70 .*13
// ----- the west shelf
20-33| 0 .*37
18-20| 24 ....
// ----- the east shelf
19-34| 58 .*38
17-19| 64 ....
// ----- the mouth between them, and what's stopping it
21-33| 36 .*23
// ----- the basin
40-48| 30 .*56
46-57| 68 .*16
41-54| 28 .*12
34-40| 66 .*8
// ----- the tarn
5-6| 17 ~*7
7-11| 14 ~*10
12-13| 15 ~*8
// ----- the basin's lake
35-37| 45 ~*8
38-40| 43 ~*13
41-46| 40 ~*21
47-51| 40 ~*19
52-54| 38 ~*9
43-50| 25 ~*7
// ----- the roads
26-30| 0 _*43
26-30| 53 _*43
14-30| 24 ____
14-30| 64 ____
14-16| 24 _*40
30-45| 68 ____
42-44| 32 _*36
44-57| 76 _*5
44-46| 68 _*12
// ----- what lives between teeth
9-11| 27 a*6
10-12| 70 .
4-6| 18 .
24-25| 4 a*7
31-32| 20 a*7
24-25| 70 a*8
31-33| 80 a*8
46-48| 80 .
49-52| 70 a*5
47-49| 33 a*5
20-22| 86 a*5
'''
KEY = dict(a='tg_straw')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(96, 58, 60, rock('bone'), "0-57| 0", COVER, KEY, wood=['x_dead_bone'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='bone', shade='e', hedge='char', ground=G4)
Y, X = np.mgrid[0:58, 0:96]; g = h.c != '#'; h.wild[:] = False
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(95, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 57, 34), (58, 95, 35)); scarp(8, 4, (0, 95, 17))
d = ND.distance_transform_cdt(~np.pad(g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = h.ht + np.minimum(d, 3); h.ridges = True; h.settle()
def tooth(cx, cy, rx, ry, base, n=4):
    for i in range(n): h.raise_(base + 1 + i, ND.binary_opening(np.pad(((X - cx) / max(1.6, rx - i * 1.05)) ** 2 + ((Y - cy + i * .55) / max(1.5, ry - i * .8)) ** 2 <= 1, 6, mode='edge'), np.ones((3, 3)))[6:-6, 6:-6])
for cx in (31, 39, 47, 55, 63, 71): tooth(cx, 1.5, 4, 4, 8, 3)                                         # the back row
tooth(79, 9.5, 6.2, 4.4, 8, 4)                                                                         # the biggest one, with a hole in it
for cx in (39, 54, 61): tooth(cx, 20.5, 3.1, 3.6, 4, 3)                                            # the front row, hanging from the ridge
for cx in (36, 42, 53, 59): tooth(cx, 33.5, 3.1, 3.2, 4, 3)                                            # and the ones that meet them
tooth(47.5, 27, 5, 8, 4, 4)                                                                            # the one that fell out: it's across the road
h.settle(); h.wet &= h.ht % 4 == 0; h.wild = ~g & (h.ht % 4 == 3) & (d >= 3)
h.flight(24, 17, 4, 4, 'bone'); h.flight(64, 17, 4, 4, 'bone'); h.flight(68, 35, 4, 4, 'bone'); h.planks(37, 42, 63, 44, 'pier')
h.put('pf_minemouth', 78, 10); h.raws += [(1, 79, 12, 22778), (2, 79, 12, 0)]; h.put('pf_minemouth', 47, 11); h.raws += [(1, 48, 13, 22778), (2, 48, 13, 0)]
for n, x, y in (('pf_signpost', 6, 25), ('pf_signpost', 90, 25), ('pf_signpost', 44, 15), ('pf_signpost', 74, 52), ('fw_stone', 28, 12), ('hb_crane', 51, 10), ('lm_mast', 34, 9) if 0 else ('cv_cart', 45, 13), ('hb_boxes', 43, 12), ('wr_tent_bone', 81, 21), ('sh_campfire', 82, 23) if 0 else ('fw_brazier', 80, 23), ('hb_barrel2', 86, 24), ('fw_brazier', 46, 12), ('fw_brazier', 50, 12), ('fw_brazier', 77, 12), ('fw_brazier', 81, 12),
                ('x_dead_bone', 10, 20), ('x_dead_bone', 28, 21), ('x_dead_bone', 90, 30), ('x_dead_bone', 63, 45), ('x_dead_bone', 31, 44) if 0 else ('x_dead_bone', 81, 52), ('x_dead_bone', 58, 13), ('x_dead_bone', 34, 14) if 0 else ('x_dead_bone', 2, 30), ('x_boulder_salt', 15, 24), ('x_boulder_salt', 30, 31), ('x_boulder_salt', 63, 31), ('x_boulder_salt', 76, 31), ('x_boulder_salt', 70, 21), ('x_boulder_salt', 36, 7), ('x_boulder_salt', 68, 5), ('x_boulder_salt', 20, 2), ('x_boulder_salt', 63, 40), ('x_boulder_salt', 81, 46), ('x_boulder_salt', 30, 42), ('wr_bones1', 34, 8), ('wr_bones0', 74, 24), ('wr_bones1', 72, 47), ('nr_colfall', 12, 31)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
