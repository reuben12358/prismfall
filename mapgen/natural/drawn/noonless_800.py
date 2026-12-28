"""The Noonless Road (800).  The idea: everything's got the same shadow.  It's always late here, so every column, stone and post on the road lies six paces long across the ground, all
pointing the same way, all the same length; and there's one sundial that throws no shadow at all.  0 the pools, 4 the barrow's down."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 #*88
// ----- the down, with the barrow in it
4-13| 0 .*36
2-9| 14 .*30
3-19| 18 .*18
1-14| 40 .*32
10-19| 41 .*12
1-20| 62 .*20
// ----- the east road
20-34| 64 .*24
// ----- the pools' road
24-41| 26 .*18
31-37| 10 .*30
41-48| 28 .*12
// ----- the medic's end, and the hermit's dial
24-36| 46 .*17
34-46| 52 .*8
40-48| 52 .*30
// ----- water
7-10| 53 ~*8
8-9| 52 ~*10
29-33| 26 ~*9
36-41| 21 ~*14
31-33| 47 ~*9
36-38| 46 ~*9
// ----- the roads
11-13| 0 _*52
11-13| 62 _*6
12-13| 52 _*10
4-13| 35 ___
26-30| 66 _*22
11-30| 68 ____
34-36| 14 _*56
13-34| 54 ____
30-46| 70 ____
43-45| 53 _*18
// ----- what grows at that hour
6-8| 4 v*8
5-7| 22 b*8
15-17| 27 b*7
4-6| 48 v*8
15-17| 42 .
15-17| 72 v*7
23-25| 74 b*8
32-33| 12 .
32-33| 12 b*7
40-42| 60 v*8
45-47| 30 b*7
45-47| 56 b*5
31-32| 77 v*7
26-28| 51 v*3
'''
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
WAIVE = {(36, 1)}                                                                                     # inside the barrow's mouth
h = Sketch(88, 56, 60, rock('night'), "0-55| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night', 'x_tree_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4)
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(87, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 9, 22), (10, 38, 20), (39, 62, 20), (63, 66, 30), (67, 87, 35)); h.settle(); h.wild |= (h.ht == 4) & (h.c == '#'); h.wet &= h.ht % 4 == 0
h.flight(54, 20, 4, 4, 'night'); h.flight(70, 35, 4, 4, 'night'); h.planks(19, 34, 36, 36, 'pier'); h.planks(45, 34, 57, 36, 'pier')
h.house('gl_shed', 50, 18)
M = K.STAMPS['pf_minemouth']; h.raws += [(1, 35 + i, j - 1, max(int(M['layers'][z][j][i]) for z in range(3))) for j in (1, 2) for i in range(3)]; h.raws += [(1, 36, 1, 22778)]
def cast(n, x, y, long=6):
    """stand it up and lay its shadow down: six paces, always the same way"""
    h.put(n, x, y); S = K.STAMPS[n]
    for k in range(long):
        X, Y = x + S['w'] + k, y + S['h'] - 1
        if X < 88 and h.ht[Y, X] % 4 == 0 and h.c[Y, X] in '._vb' and h.ht[Y, X] == h.ht[Y, x]: h.raws.append((1, X, Y, SHADE))
SHADE = K.P1('L_shadow')
for x in (3, 11, 19, 27, 45, 63): cast('nr_col', x, 9)
for x in (7, 15, 23, 41, 57 if 0 else 59): cast('nr_col', x, 14 if x < 20 or x > 40 else 14) if x not in (15,) else None
for x in (68, 76, 84): cast('nr_col', x, 24); cast('nr_col', x, 31) if x != 68 else None
for x, y in ((14, 32), (38, 32), (58, 32), (14, 37), (38, 38), (45, 41) if 0 else (58, 41), (64, 46), (76, 42)): cast('nr_col', x, y)
for n, x, y in (('pf_signpost', 6, 10), ('pf_signpost', 32, 6), ('pf_signpost', 80, 25), ('pf_roadstone', 41, 33), ('pf_shrine', 77, 41) if 0 else ('fw_brazier', 34, 3), ('fw_brazier', 38, 3)): cast(n, x, y, 0 if n == 'fw_brazier' else 6)
h.put('mn_table_s', 70, 45) if 0 else None
for n, x, y in (('pf_stonebench', 43, 19), ('mn_mirror', 74, 5), ('lm_statue', 24, 11) if 0 else ('mn_mirror', 50, 6), ('x_boulder_violet', 30, 18) if 0 else ('x_boulder_violet', 66, 4), ('x_boulder_violet', 15, 3), ('x_boulder_violet', 45, 13), ('x_boulder_violet', 78, 13), ('x_boulder_violet', 28, 38) if 0 else ('x_boulder_violet', 30, 42), ('x_boulder_violet', 52, 42), ('x_boulder_violet', 80, 47), ('nr_colfall', 25, 19), ('nr_colfall', 33, 45), ('nr_colfall', 72, 11), ('x_tree_night', 24, 3), ('x_tree_night', 63, 15), ('x_tree_night', 82, 21), ('x_pine_night', 55, 4), ('x_pine_night', 11, 5) if 0 else ('x_pine_night', 27, 27) if 0 else ('x_pine_night', 63, 40), ('hb_boat1', 28, 38), ('fw_brazier', 48, 26), ('wr_bones1', 36, 28)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
