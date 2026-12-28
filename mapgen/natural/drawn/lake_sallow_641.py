"""Lake Sallow (641).  The idea: the lake is a hot spring and it's yellow, and it has burnt the wood round it in rings: dead white at the water, then red, then green where the steam
doesn't reach.  0 the shore and the causeways, 4 the shelf with the geyser."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 #*80
// ----- the west shore
21-35| 0 .*21
33-36| 5 .*12
36-46| 9 .*7
44-50| 9 .*25
43| 18 .*9
// ----- the geyser's shelf, and the way up
6-12| 6 .*13
16-21| 13 .*8
// ----- the ferry side
0-14| 52 .*24
// ----- the east shore
22-41| 62 .*15
// ----- the south landing
46-54| 33 .*22
55| 36 .*21
// ----- the lake
10-16| 19 ~~~
17-18| 19 ~~~~
19-22| 21 ~*8
11| 45 ~*6
12-14| 43 ~*15
15-17| 32 ~*28
18-20| 27 ~*37
21-29| 21 ~*42
30-33| 21 ~*42
34| 26 ~*37
35-38| 30 ~*32
39-41| 29 ~*34
42-46| 31 ~*30
47-49| 33 ~*7 50 ~*13
50| 33 ~*5 53 ~*9
// ----- the islet with the shrine
22-23| 36 .*9
24-32| 34 .*13
33-34| 36 .*9
// ----- the burnt island, the rocks
37-39| 51 #*6
19-20| 40 ####
14| 49 ###
// ----- roads
27-28| 0 _*21
18-26| 16 ___
28-43| 11 ___
44-46| 11 _*12
0-12| 59 ____
50-54| 42 ____
// ----- what grows
22-25| 3 r*7
31-34| 14 r*5
8-10| 68 r*7
24-26| 68 r*7
33-37| 72 a*4
47-48| 13 r*8
9-11| 7 a*5
2| 70 .
52-53| 50 r*4
// ----- odds and ends
24| 45 v
34| 43 v
30| 20 .
'''
KEY = dict(v='nt_reed1', r='tg_rust', a='tg_straw')
h = Sketch(80, 56, 60, rock('sand'), "0-55| 0", COVER, KEY, wood=['nt_lime', 'nt_olive', 'nt_lime'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='sand')
for i in range(4): h.level(4 - i, (0, 25 + i, 12 + i))
h.level(5, (0, 21, 4)); h.level(6, (0, 20, 3)); h.settle(); h.flight(14, 12, 4, 4, 'sand')
d = ND.distance_transform_cdt(~h.wet, 'chessboard'); w = h.wild.copy()                                   # three rings of wood round the water
h.others = [(w & (d <= 4), ['x_dead_bone', 'x_dead_ash']), (w & (d > 4) & (d <= 13), ['nt_tree_red', 'nt_pine_red', 'nt_tree_red'])]; h.wild = w & (d > 13)
h.dyes = {'y': h.wet & (h.ht == 0)}
for b in ((20, 26, 35, 29), (45, 26, 63, 29), (60, 13, 63, 26), (41, 33, 45, 50)): h.planks(*b, 'pier')
h.put('pf_minemouth', 21, 40); h.put('fw_brazier', 11, 7); h.house('gl_shed', 64, 4)
h.raise_(1, h.box(17, 36, 28, 42)); h.raise_(2, h.box(18, 37, 27, 41)); h.raise_(3, h.box(19, 38, 26, 40)); h.settle(); h.raws += [(1, 22, 42, 22778), (2, 22, 42, 0)]
for n, x, y in (('pf_signpost', 57, 7), ('pf_signpost', 8, 25), ('pf_signpost', 18, 25), ('pf_signpost', 19, 44), ('pf_signpost', 47, 50), ('pf_shrine', 40, 22), ('hb_crates4', 12, 24), ('hb_boat2', 47, 23), ('hb_boat1', 26, 33), ('hb_boat3', 53, 45), ('cs_pool_a', 68, 2), ('cs_pool_b', 68, 6), ('cs_pool_a', 9, 11), ('cs_pool_c', 65, 31), ('hb_barrels', 56, 11), ('pf_wlamp', 58, 11), ('pf_wlamp', 34, 24), ('pf_wlamp', 46, 30), ('x_boulder_sandstone', 71, 12), ('x_boulder_sandstone', 16, 10), ('x_boulder_sandstone', 74, 29), ('x_boulder_sandstone', 13, 37), ('nt_log', 30, 48), ('nt_log', 67, 39)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
