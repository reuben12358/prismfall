"""The Downflame Road (790).  The idea: it's a road at night, so what there is is what's lit.  Candle-posts both sides, every six paces, the whole way from Gravenmoor's gate to the moor, a
black pond each side in the middle so the flames burn twice, and the hospice up on its hill where you can see it from both ends.  0 the ponds, 3 the road's ends, 6 the hill."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 #*84
// ----- in from Gravenmoor
0-20| 11 .*15
9-21| 4 .*24
// ----- the hill
3-15| 34 .*22
5-12| 50 .*7
// ----- the low road
26-39| 6 .*74
28-31| 8 .*22
38-50| 32 .*18
40-42| 58 .*13
// ----- the moor gate
10-31| 60 .*20
23-31| 60 .*24
// ----- the hill's foot
20-28| 36 .*12
// ----- two ponds, one road
31-39| 24 ~*13
33-37| 22 ~*16
34-41| 50 ~*12
35-39| 49 ~*14
// ----- the roads
0-26| 13 _*5
26-31| 13 _*5
35-37| 13 _*57
30-37| 13 _*5
26-30| 66 _*18
26-37| 66 ____
14-37| 40 ____
38-46| 40 ____
// ----- what grows by candlelight
3-6| 20 b*5
11-14| 5 v*6
16-19| 20 b*6
28-30| 24 v*7
29-31| 50 b*8
32-34| 60 .
12-15| 72 v*6
17-20| 62 .
45-47| 34 b*5
47-49| 44 v*5
9-11| 50 b*6
38-39| 12 v*7
// ----- hedges, where someone still clips them
33| 8 hhhh
42| 34 hhhh
'''
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(84, 56, 60, rock('night'), "0-55| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night', 'x_tree_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4)
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(83, b + i), y + i) for a, b, y in runs])
scarp(3, 3, (0, 9, 24), (10, 31, 22), (32, 56, 25), (57, 83, 32)); scarp(6, 3, (30, 58, 16))
for i in range(3): h.raise_(6 - i, h.box(30 - i, 0, 58 + i, 18 + i - 2 + 0))
h.settle(); h.wet &= h.ht % 3 == 0
h.flight(13, 22, 5, 3, 'night'); h.flight(40, 16, 4, 3, 'night'); h.flight(40, 25, 4, 3, 'night'); h.flight(66, 32, 4, 3, 'night'); h.planks(22, 35, 39, 37, 'pier'); h.planks(47, 35, 63, 37, 'pier')
h.house('gl_cot', 45, 9) if 0 else h.house('gl_emblem', 40, 9)
C = 'gl_lamp'
for y in (3, 8, 13, 18, 27): h.put(C, 12, y); h.put(C, 18, y)
for x in (17, 45, 71): h.put(C, x, 38)
for x in (20, 45): h.put(C, x, 33)
for y in (20, 29): h.put(C, 39, y); h.put(C, 44, y)
for x in (72, 78): h.put(C, x, 24); h.put(C, x, 31)
for y in (13,): h.put(C, 38, y); h.put(C, 45, y)
h.put(C, 39, 41); h.put(C, 44, 41); h.put(C, 65, 28); h.put(C, 70, 34)
for n, x, y in (('pf_signpost', 18, 5) if 0 else ('pf_signpost', 19, 3), ('pf_signpost', 76, 25) if 0 else ('pf_signpost', 76, 25), ('pf_signpost', 37, 13), ('pf_shrine', 42, 47), ('pf_stonebench', 47, 12), ('pf_stonebench', 34, 12), ('mn_mirror', 53, 6), ('x_boulder_violet', 7, 9), ('x_boulder_violet', 23, 13), ('x_boulder_violet', 62, 13), ('x_boulder_violet', 77, 17), ('x_boulder_violet', 28, 31), ('x_boulder_violet', 60, 28), ('x_boulder_violet', 34, 48), ('x_boulder_violet', 8, 36), ('L_stal', 24, 10), ('L_stal', 66, 15), ('L_stal', 46, 30), ('hb_boat1', 30, 33), ('nt_log', 48, 41), ('fw_brazier', 41, 45), ('fw_brazier', 45, 45)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
