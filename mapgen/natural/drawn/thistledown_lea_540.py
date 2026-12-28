"""Thistledown Lea (540).  The idea: a park.  One big house on a rise in the middle looks down its drive over the whole meadow to a slow wide river, and everything here was the
house's: the paddocks, the walk to the ha-ha, the bamboo somebody brought home, the mill that fell in.  0 the lea, 1 and 2 the manor's rise, 1 and 2 the mine hill in the west."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 #*130
// ----- west: the mine, the herbalist's walk, the paddocks
4-7| 24 .*7
8-11| 19 .*10
12-14| 21 .*9
15-25| 22 .*24
26-30| 4 .*12 20 .*30
30-34| 1 .*50
35-37| 9 .*48
38-41| 14 .*40
42-44| 14 .*20
45-48| 15 .*16
// ----- the middle
13-19| 53 .*18
21-26| 57 .*26
27-37| 50 .*50
38-41| 66 .*24
42-47| 70 .*18
47-48| 60 .*30
// ----- east
2-7| 78 .*12
4-20| 87 .*6
19-27| 101 .*21
21-27| 84 .*12
28-34| 96 .*34
35-38| 94 .*30
39-42| 94 .*20
43-48| 93 .*9
// ----- the far bank
58-61| 17 .*14
62-63| 20 .*5
// ----- roads
46-63| 21 ___
41-46| 22 ___
38-42| 22 _*6
36-39| 24 _*14
35-37| 34 _*16
33-35| 46 _*52
32-34| 94 _*16
31-33| 106 _*24
21-34| 64 ___
13-18| 64 ___
26-29| 9 ___
28-31| 10 _*5
30-34| 13 _*5
33-37| 16 _*6
36-39| 20 _*5
24-37| 28 __
22-25| 28 _*5
4-33| 89 __
4-5| 84 _*7
35-45| 98 __
// ----- the river: slow, and never the same width twice
49| 0 ~*21 24 ~*58 90 ~*40
48| 6 ~*15 38 ~*24 92 ~*26
50-55| 0 ~*21 24 ~*106
56| 0 ~*21 24 ~*106
57| 0 ~*21 24 ~*20 60 ~*70
58| 2 ~*16 72 ~*18 104 ~*26
47| 42 ~*14 100 ~*12
51-54| 68 .*7
52-53| 66 .*10
53-55| 100 .*6
54| 99 .*8
39-42| 51 ...
49| 73 ...
// ----- paddocks, hay, long grass, thistles
14-15| 34 .*10
38-41| 38 "*12
40| 52 "
36-37| 54 "*8
22-24| 72 "*9
25| 74 "*7
36-39| 80 "*9
38-39| 70 "*5
40-42| 71 "*5
44-45| 80 "*5
23-26| 114 .
36-38| 103 .
35-37| 112 "*8
38| 114 "*7
39-41| 104 .
28-30| 110 "*6
26-27| 103 "*9
40-43| 16 "*4
27-29| 34 .
31-33| 38 "*7
29-31| 52 "*5
10-12| 24 "*4
6| 25 ff
27-28| 13 ff
33| 5 hhh
31| 2 T
38| 16 T
45| 29 T
40| 32 T
41| 46 T
30| 55 T
24| 59 T
30| 72 T
29| 84 T
37| 68 T
44| 88 T
42| 78 T
25| 100 T
21| 104 T
36| 122 T
40| 101 T
15| 54 T
15| 71 T
13| 23 T
31| 62 ff
32| 62 ff
31| 67 ff
32| 67 ff
22| 62 ff
22| 67 ff
17| 62 ff 67 ff
14| 55 hhh 70 .
36| 92 ffff
30| 92 ff
31| 92 ff
34| 124 .
30| 124 .
35| 88 .
47| 26 .
44| 20 hh
46| 91 .
28| 98 hhh
19| 58 hhhh 67 hhhh
20-21| 86 ##
10-16| 92 .
35| 60 hhh
26| 54 hhh
38| 58 .
59| 28 "*3
60| 27 "*4
59| 18 T
'''
KEY = dict(T='tr_oak', f=[5658, 5651, 5639], v='nt_reed1')
h = Sketch(130, 64, 53, EARTH, "0-63| 0", COVER, KEY, wood=['tr_oak'], roads=[('auto', 'DirtDark', 'rejuvenation')], steps='red')
h.coast(2, (46, 51, 19), (52, 60, 18), (61, 69, 20), (70, 75, 18)); h.coast(2, (0, 5, 21), (6, 13, 24), (14, 16, 18)); h.coast(2, (100, 116, 14), (117, 129, 20))
h.level(3, (0, 9, 16), (10, 14, 12), (44, 50, 10), (102, 129, 9)); h.level(4, (0, 8, 10), (44, 49, 5), (106, 129, 5)); h.level(1, (17, 43, 1), (80, 99, 0)); h.settle()
h.flight(64, 20, 3, 2, 'red'); h.porch(60, 10, 3, 3); h.porch(65, 10, 3, 3)
h.rail(31, 16, 45, 28, gaps=((31, 23), (31, 24)))
h.fence(33, 45, 31)
for n, x, y in (('sh_big', 58, 1), ('pf_minemouth', 8, 23), ('nr_col', 63, 17), ('nr_col', 67, 17), ('pf_signpost', 61, 23), ('pf_roadstone', 122, 28), ('pf_signpost', 25, 43), ('pf_hayrick', 43, 18), ('pf_hayrick', 38, 17), ('hb_barrel2', 33, 18),
                ('pf_hayrick', 75, 36), ('pf_hayrick', 84, 41), ('sh_campfire', 76, 43), ('gl_tables', 90, 42), ('eb_wheel0', 93, 47), ('nr_col', 95, 43), ('nr_col', 97, 44), ('ck_boulder', 92, 45), ('nt_boulder', 72, 53), ('nt_boulder', 103, 53),
                ('pf_bamboo', 105, 19), ('pf_bamboo', 107, 19), ('pf_bamboo', 109, 18), ('pf_bamboo', 113, 19), ('pf_bamboo', 115, 18), ('pf_bamboo', 117, 20), ('pf_bamboo', 104, 23), ('pf_bamboo', 115, 23), ('pf_bamboo', 117, 24), ('hb_boat2', 33, 50), ('pf_hayrick', 86, 11), ('nt_log', 82, 7), ('pf_stonebench', 91, 9)): h.put(n, x, y)
h.planks(21, 48, 23, 58, 'pier')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
