"""Hindmoor (781).  The idea: it's bald.  Everywhere else in Antumbra there's a tree or a wall to stand behind; here there's a mile of ash-coloured grass, black pools lying about in it like
dropped plates, and by every pool one upright stone, so that from any of them you can see two more behind you.  0 the staithe, 3 the moor, 6 the cottage's shelf."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 #*70
// ----- the cottage's shelf
0-12| 1 .*22
3-12| 20 .*6
// ----- the moor
16-33| 0 .*44
4-21| 28 .*18
4-34| 44 .*26
// ----- the staithe's side
33-63| 27 .*22
42-50| 1 .*46
51-60| 14 .*36
36-41| 41 .*8
// ----- the pools
5-6| 52 ~*5
7-9| 49 ~*9
10-15| 47 ~*12
16-17| 52 ~*6
15-16| 44 ~~~
36-43| 23 ~*19
44-46| 24 ~*18
51-52| 2 ~*9
53-55| 1 ~*13
56-59| 1 ~*22
60-61| 9 ~*10
27-29| 19 ~*8
30| 21 ~*5
7-9| 41 ~~~~
24-26| 12 .
// ----- the roads
28-32| 0 _*16
20-29| 14 ____
18-21| 14 _*34
18-28| 46 ____
26-30| 46 _*24
20-34| 33 ____
44-46| 24 _*20
44-63| 38 _*5
53-55| 22 _*18
// ----- ash grass, great sheets of it
17-19| 2 b*10
22-24| 3 b*9
22-25| 22 b*9
12-15| 30 b*9
5-8| 30 b*4
31-33| 6 b*8
22-24| 54 b*10
32-33| 46 b*9
31-32| 60 b*8
47-49| 3 b*9
56-59| 44 b*5
2-4| 12 b*7
51-52| 28 b*6
38-40| 44 b*5
'''
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(70, 64, 60, rock('night'), "0-63| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4)
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(69, b + i), y + i) for a, b, y in runs])
scarp(3, 3, (0, 26, 34), (27, 44, 33), (45, 69, 34)); scarp(6, 3, (0, 25, 13), (26, 69, 0) if 0 else (26, 26, 11)); h.settle(); h.wet &= h.ht % 3 == 0
h.flight(14, 13, 4, 3, 'night'); h.flight(33, 33, 4, 3, 'night'); h.planks(33, 36, 38, 45, 'pier'); h.planks(18, 53, 25, 55, 'pier')
h.house('sh_cot', 11, 8); h.house('gl_shed', 28, 52)
for x, y in ((46, 10), (60, 9), (28, 28), (17, 27), (22, 40), (44, 41), (12, 50), (24, 58), (45, 7), (56, 19), (28, 16), (8, 20), (40, 24), (61, 24), (31, 9), (4, 46), (40, 56)): h.put('pf_roadstone', x, y)
for n, x, y in (('pf_signpost', 62, 25), ('pf_signpost', 6, 27), ('pf_signpost', 24, 51), ('fw_stone', 53, 24), ('fw_stone', 53, 32), ('fw_brazier', 55, 23), ('fw_brazier', 55, 32), ('pf_shrine', 43, 14), ('hb_boat1', 12, 56), ('hb_boat2', 30, 37), ('hb_crates4', 19, 51), ('hb_barrel2', 32, 51), ('mn_mirror', 50, 16), ('mn_mirror', 35, 6), ('nr_colfall', 5, 32), ('x_dead_bone', 20, 6) if 0 else ('nt_log', 19, 17), ('L_stal', 39, 20), ('L_stal', 60, 32), ('L_stal', 8, 25), ('x_boulder_slate', 2, 9), ('x_boulder_slate', 42, 19), ('x_boulder_slate', 63, 13), ('x_boulder_slate', 21, 24), ('x_boulder_slate', 45, 51), ('x_boulder_slate', 2, 44), ('fw_brazier', 27, 54), ('fw_brazier', 31, 46), ('fw_brazier', 40, 44)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
