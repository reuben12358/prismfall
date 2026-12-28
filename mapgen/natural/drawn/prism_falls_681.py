"""Prism Falls (681).  The idea: the river falls twice, and you cross it between.  Three falls above the road and three below, with the whole blossom wood standing back from the
spray, and the rainbow is planted: every bank between the falls grows its own colour, red to violet, west to east.  0 the lower lake, 4 the road, 8 the upper lake."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-79| 0 #*132
// ----- the rainbow stair to the Briarway
0-1| 30 .*13
1-7| 32 .*11
8-20| 27 .*14
17-19| 25 .*4
// ----- the high meadow in the east
14-27| 93 .*19
16| 89 ....
// ----- the west bank and the road
28-34| 25 .*17
31-37| 13 .*12
35-45| 0 .*40
46-49| 23 .*4
46-49| 33 .*8
// ----- between the falls
28-49| 50 .*8
28-46| 65 .*10
30-49| 84 .*7
// ----- the east bank and the road
32-37| 90 .*14
36-45| 82 .*50
46-48| 91 .*8
46-49| 114 .*8
// ----- the lower shore, west
54-65| 13 .*14
62-70| 16 .*12
70-77| 22 .*46
67-70| 33 .*8
60-67| 25 .*5
// ----- the lower shore, east
54-60| 116 .*7
60-65| 84 .*40
61-66| 82 .*10
// ----- the grotto's rock
58-63| 57 .*9
// ----- the upper lake
0-7| 56 #*14
7-9| 54 ~*14
10-12| 51 ~*24
13-15| 46 ~*32
16-20| 42 ~*41
21-23| 43 ~*7
// ----- three falls, and three rivers
21-50| 44 ~*6
21-50| 58 ~*7
21-50| 75 ~*7
30-34| 74 ~*9
// ----- the lower lake
51-54| 44 ~*6 58 ~*7 75 ~*7
55-57| 38 ~*48
58-63| 30 ~*27 66 ~*17
64-67| 30 ~*54
68-69| 34 ~*48
70-71| 40 ~*40
// ----- the road
39-41| 0 _*132
0-39| 36 ___
41-60| 20 ____
59-61| 13 _*10
24-39| 98 ____
41-62| 110 ____
17-24| 98 ___
17-18| 98 _*8
// ----- the rainbow, planted: red, gold, green, blue, violet
32-37| 51 r*6
42-45| 51 r*6
32-37| 66 g*8
43-45| 66 g*8
31-37| 84 l*5
43-46| 84 l*5
32-37| 5 "*6
30-34| 28 v*6
43-45| 4 v*7
20-23| 102 v*7
33-36| 92 p*5
43-45| 100 p*7
63-65| 114 p*8
72-73| 46 "*8
13-15| 28 p*5
54-57| 15 p*4
// ----- odds and ends
38| 24 ffff
42| 26 ffffff
38| 104 fff
42| 118 fffff
30| 24 .
38| 5 .
52| 14 hhh
61| 100 ffff
12| 39 w
30| 57 w
45| 72 w
58| 29 w
66| 28 w
62| 83 w
'''
KEY = dict(f=[4939, 4941, 5639], w='nt_reed1', r='tg_red', g='tg_gold', l='tg_lime', v='tg_violet', p='tg_pink')
h = Sketch(132, 80, 53, rock('chalk'), "0-79| 0", COVER, KEY, wood=['nt_blossom', 'nt_blossom', 'nt_tree_pink'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk')
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(131, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 14, 51), (15, 100, 50), (101, 131, 49)); scarp(8, 4, (0, 24, 23), (25, 90, 23), (91, 114, 27), (115, 131, 25)); h.settle()
h.level(9, (0, 24, 12), (112, 131, 14)); h.level(10, (0, 23, 11), (113, 131, 13)); h.settle()
h.flight(35, 23, 5, 4, 'chalk'); h.flight(98, 27, 4, 4, 'chalk'); h.flight(20, 50, 4, 4, 'chalk'); h.flight(110, 49, 4, 4, 'chalk')
h.planks(42, 39, 51, 41, 'pier'); h.planks(56, 39, 66, 41, 'pier'); h.planks(73, 39, 83, 41, 'pier'); h.planks(80, 62, 87, 64, 'pier')
h.put('pf_lacearch', 34, 6); h.put('pf_fountain', 26, 30) if 0 else None; h.house('gl_cot', 18, 34); h.house('gl_shed', 88, 34)
h.put('pf_minemouth', 61, 58)
for n, x, y in (('pf_signpost', 30, 28), ('pf_signpost', 8, 37), ('pf_signpost', 124, 37), ('pf_stonebench', 26, 34), ('pf_stonebench', 95, 36), ('pf_stonebench', 45, 74), ('pf_wlamp', 33, 36), ('pf_wlamp', 41, 36), ('pf_wlamp', 96, 36), ('pf_wlamp', 34, 21), ('pf_wlamp', 41, 21), ('nr_col', 34, 26), ('nr_col', 41, 26), ('nr_col', 97, 30), ('nr_col', 102, 30), ('hb_boat1', 40, 61), ('hb_boat2', 86, 58), ('x_boulder_grey', 53, 47), ('x_boulder_grey', 73, 47), ('x_boulder_grey', 86, 30), ('x_boulder_grey', 29, 18), ('x_boulder_grey', 17, 63), ('x_boulder_grey', 104, 25), ('pf_shrine', 50, 72), ('nt_log', 60, 75), ('hb_washline', 23, 31), ('wr_tripod', 54, 36)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
