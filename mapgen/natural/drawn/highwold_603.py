"""The Highwold (603).  The idea: a table of grass with white edges.  The road goes round the foot of it and you climb up to it, and on top there's nothing taller than the stones:
sheep, a pond that never dries, and the grass in whole fields of its own colours, clover and flax and gone-over barley.  0 the road, 4 the wold, 5 to 7 the wood behind."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-79| 0 #*130
// ----- up on the wold
15-19| 40 .*46
16-19| 22 .*18
19-46| 21 .*68
46-50| 36 .*52
14-44| 72 .*6
16-24| 86 .*9
24-46| 80 .*16
// ----- the far corner
15-23| 109 .*14
22-30| 104 .*8
// ----- the west road
34-46| 0 .*15
46-62| 7 .*9
53-62| 9 .*12
// ----- the south road
61-73| 11 .*66
56-62| 66 .*46
54-62| 38 .*14
70-79| 18 .*13
72-79| 58 .*14
// ----- the east road
34-46| 98 .*32
46-61| 100 .*24
60-68| 78 .*24
// ----- wood standing on the wold and round it
16-18| 48 #*9
33-37| 23 #*9
38-41| 21 #*6
30-34| 78 #*6
19-23| 78 #*6
45-48| 52 #*9
17-20| 88 ##
34-37| 118 #*9
50-53| 100 #*6
62-65| 30 #*9
70-73| 47 #*9
55-57| 72 .
// ----- the Crown Road
38-42| 0 _*13
42-64| 9 ____
61-64| 9 _*18
61-79| 22 _*5
66-69| 22 _*46
66-79| 63 _*5
62-68| 66 ____
60-63| 68 _*20
57-60| 84 _*26
38-59| 106 ____
38-42| 106 _*24
// ----- tracks up to the wold
53-66| 44 ____
53-60| 80 ____
46-50| 44 ____
47-50| 80 ____
// ----- the dew-pond
19| 24 ~*4
20-21| 23 ~*6
22-24| 23 ~*11
25-26| 24 ~*12
27-28| 26 ~*11
29-30| 28 ~*8
31| 30 ~*4
// ----- the mill pools
64| 90 ~*7
65-67| 88 ~*11
68| 90 ~*8
// ----- the grass, in its fields
20-26| 40 c*11
39-43| 27 l*13
40-43| 56 g*7
40-44| 66 c*7
26-29| 78 g*8
36-41| 80 l*8
25-29| 89 g*5
18-20| 111 g*6
16-21| 118 c*3
44-47| 116 r*7
54-58| 114 g*7
56-59| 9 .
63-65| 52 l*10
70-72| 30 c*10
55-58| 40 .
48-50| 60 g*12
// ----- odds and ends
35| 3 ffff
46| 1 hhhh
60| 14 fff
65| 28 .
73| 54 ffff
70| 70 hhhh
45| 100 fff
36| 101 hhhh
32| 36 v
21| 30 v
28| 25 v
66| 99 v
'''
KEY = dict(f=[4939, 4941, 5639], v='nt_reed1', c='tg_pink', g='tg_gold', l='tg_lime', r='tg_rust')
h = Sketch(130, 80, 53, rock('chalk'), "0-79| 0", COVER, KEY, wood=['tr_oak2', 'tr_oak', 'nt_lime', 'tr_oak2'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(129, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 17, 29), (18, 33, 46), (34, 60, 50), (61, 74, 49), (75, 96, 50), (97, 129, 30))
scarp(7, 3, (0, 16, 20), (17, 38, 11), (39, 86, 10), (87, 107, 11), (108, 129, 10)); h.settle()
h.flight(44, 50, 4, 4, 'chalk'); h.flight(80, 50, 4, 4, 'chalk'); h.flight(105, 30, 3, 4, 'chalk')
h.keep(603, (54, 18, 74, 37), (52, 32, 54, 35), (62, 37, 66, 38))
h.house('gl_shed', 43, 19); h.house('gl_cot', 96, 63) if 0 else None
for n, x, y in (('pf_shrine', 29, 18), ('pf_signpost', 6, 36), ('pf_signpost', 122, 36), ('pf_signpost', 28, 72), ('pf_signpost', 61, 73), ('pf_beacon', 87, 42), ('wr_tent_bone', 114, 44), ('wr_tent_bone', 119, 45), ('fw_brazier', 113, 48), ('fw_brazier', 123, 47), ('wr_bonecart', 116, 49), ('pf_wagon', 102, 48), ('pf_hayrick', 47, 18), ('pf_hayrick', 36, 63), ('pf_hayrick', 38, 40), ('pf_wagon', 66, 57), ('hb_boat1', 92, 66),
                ('nr_col', 90, 33), ('nr_col', 93, 36), ('nr_colfall', 86, 32), ('x_boulder_grey', 38, 31), ('x_boulder_grey', 48, 47), ('x_boulder_grey', 95, 44), ('x_boulder_grey', 104, 60), ('x_boulder_grey', 20, 57), ('nt_log', 78, 64), ('pf_stonebench', 48, 30), ('pf_stonebench', 104, 36), ('pf_roadstone', 21, 65), ('pf_roadstone', 105, 43)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
