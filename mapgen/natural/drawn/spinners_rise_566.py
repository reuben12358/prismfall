"""Spinners' Rise (566).  The idea: the drove road climbs out of the wood.  Four banks, and above each one there are fewer trees than below it, until at the top there is
grass, stone, sky and the first snow.  Water comes down the same hill on the other side: a spring under the ridge, the fall at the sheep-wash, the mill brook past the cottages.
0 the wood, 2 the cottages, 4 the sheep-wash, 6 the ridge with the Fleece Cross, 8 the fell, 9 the old hill fort."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
22-119| 0 #*80
0-21| 0 &*80
22-34| 0 &*11 60 &*20
// ----- the wood at the foot
117-119| 37 .*7
112-116| 35 .*12
107-111| 30 .*15
103-106| 24 .*18
100-102| 22 .*10
105-111| 14 .*13
// ----- the cottages
93-97| 18 .*15
84-92| 16 .*48
81-83| 44 .*20
91-98| 42 .*14
92-95| 56 .*13
84-91| 64 .*11
78-80| 44 .*20
// over the field wall
72-77| 44 .*18
72-75| 33 .*11
// ----- the sheep-wash
61-69| 50 .*14
47-60| 41 .*22
46| 45 .*9
56-59| 20 .*21
50-54| 27 .*14
61-65| 33 .*17
58-62| 9 .*7
61-65| 10 .*6
// ----- the ridge
24-33| 41 .*20
27-33| 27 .*14
34-43| 21 .*34
34-41| 55 .*8
33-42| 12 .*9
44| 45 .*8
26-29| 60 .*5
// ----- the fell
0-2| 41 .*7
3-14| 27 .*23
9-15| 44 .*16
14-21| 36 .*24
15-20| 58 .*15
21-23| 62 .*6
// ----- roads
112-119| 39 ___
109-112| 36 _*6
106-109| 31 _*8
104-106| 27 _*7
87-105| 25 ___
85-88| 27 _*14
84-85| 38 ___
86-88| 41 _*8
87-89| 48 _*14
88-90| 60 _*12
74-75| 38 _*8
74-76| 45 _*13
70-76| 56 ___
65-70| 56 ___
62-65| 53 _*5
59-62| 50 _*5
47-60| 48 ___
57-58| 20 _*29
33-46| 47 ___
28-34| 45 _*10
27-30| 53 ____
22-28| 55 ___
18-21| 54 ____
15-18| 50 _*6
11-15| 47 ____
5-11| 45 ___
0-5| 43 ___
37-38| 25 _*23
17-18| 56 _*14
// ----- water
36-40| 13 %*4
37-39| 12 %*6
41-53| 13 ~~~
54-55| 13 ~~~
56-57| 12 ~*8
58-63| 16 ~~~~
64-69| 15 ~~~~
70-75| 14 ~~~~
76-81| 13 ~~~~
82-87| 11 ~~~~
88-92| 9 ~~~~
93-99| 7 ~~~~
100-119| 5 ~~~~
// ----- long grass
106-110| 15 "*8
81-83| 46 "*11
62-64| 35 "*11
48-52| 54 "*6
34-36| 28 "*11
39-41| 34 "*9
35-38| 56 "*5
15-19| 40 "*7
11-14| 52 "*6
9-12| 27 .
// ----- hedges, beds, heather
94-95| 20 hhhh
90-91| 30 ffff
92| 30 hhhh
84| 58 hhh
92| 62 ff
92| 70 fff
91| 66 hh
66| 60 hh
67| 60 ff
95| 60 hh
74| 34 hh
45| 50 .
40| 22 ff
42| 24 hhhh
31| 30 z
29| 33 z
31| 36 z
29| 39 z
25| 48 z
26| 43 z
32| 59 z
19| 62 z
6| 48 z
10| 55 z
20| 47 .
51| 43 ff
49| 43 ff
68| 51 hh
61| 11 v
65| 12 v
86| 15 v
90| 16 v
40| 19 v
// trees by hand, fewer on every bank
113| 45 T
109| 27 T
95| 29 T
90| 19 T
63| 62 T
48| 61 T
42| 38 T
28| 29 P
40| 59 P
19| 59 P
5| 50 P
20| 38 P
'''
KEY = dict(T='tr_oak2', P='x_pine_snow', f=[4939, 4941], z=['nt_azalea0', 'nt_azalea1', 'nt_azalea2'], v='nt_reed1')
h = Sketch(80, 120, 53, EARTH, "0-119| 0", COVER, KEY, wood=['tr_oak2'], wood2={'&': ['x_tree_snow', 'x_pine_snow', 'x_tree_snow']}, roads=[('auto', 'DirtDark', 'rejuvenation')], steps='red', pond=('auto', 'Still water', 'rejuvenation'))
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(79, b + i), y + i) for a, b, y in runs])
scarp(2, 2, (0, 9, 106), (10, 19, 102), (20, 34, 98), (35, 46, 101), (47, 58, 104), (59, 68, 108), (69, 79, 112))
scarp(4, 2, (0, 9, 73), (10, 22, 70), (23, 34, 67), (35, 48, 66), (49, 64, 70), (65, 72, 73), (73, 79, 76))
scarp(6, 2, (0, 9, 57), (10, 19, 54), (20, 26, 49), (27, 41, 46), (42, 54, 44), (55, 62, 46), (63, 71, 50), (72, 79, 54))
scarp(8, 2, (0, 11, 30), (12, 24, 27), (25, 38, 24), (39, 61, 22), (62, 70, 25), (71, 79, 29))
h.level(9, (0, 14, 12), (15, 22, 8), (61, 79, 12), (55, 60, 8)); h.level(10, (0, 9, 6), (66, 79, 7)); h.raise_(9, h.box(29, 3, 41, 12))
h.settle()
h.flight(25, 98, 3, 2, 'red'); h.flight(56, 70, 3, 2, 'red'); h.flight(47, 44, 3, 2, 'red'); h.flight(55, 22, 3, 2, 'red'); h.flight(34, 12, 3, 1, 'red')
h.keep(566, (35, 76, 43, 83), (44, 80, 63, 80))
def wall(x0, x1, y, gaps=()):
    for x in range(x0, x1 + 1):
        if x not in gaps: h.tile('nr_wall_w' if x == x0 or x - 1 in gaps else 'nr_wall_e' if x == x1 or x + 1 in gaps else 'nr_wall_m', (x, y))
wall(22, 43, 55, (33, 34)); wall(22, 40, 60, (35, 36))
for x in range(16, 20): h.tile('pf_stepstone%d' % (x % 2), (x, 58)); h.tile('pf_stepstone%d' % ((x + 1) % 2), (x, 59))
h.house('turn_cot', 71, 90); h.house('cu_flat', 60, 87); h.house('new_flat', 51, 86)
h.rail(43, 91, 54, 97, gaps=((48, 91), (49, 91)))
for n, x, y in (('pf_fleececross', 48, 29), ('pf_shrine', 52, 28), ('hb_rugline', 44, 25), ('hb_rugline2', 50, 24), ('pf_stall2', 42, 29), ('pf_hayrick', 29, 51), ('pf_hayrick', 37, 51), ('pf_hayrick', 44, 93), ('pf_wagon', 50, 93), ('hb_barrel2', 55, 85), ('pf_well', 65, 84), ('pf_signpost', 42, 111), ('pf_roadstone', 42, 115),
                ('nr_col', 31, 4), ('nr_col', 34, 3), ('nr_col', 38, 3), ('nr_col', 40, 7), ('nr_col', 31, 8), ('nr_col', 39, 10), ('nr_colfall', 31, 11), ('x_boulder_grey', 58, 12), ('x_boulder_grey', 41, 27), ('x_boulder_grey', 26, 35), ('x_boulder_grey', 59, 36), ('x_boulder_grey', 45, 48), ('x_boulder_grey', 24, 34), ('nt_log', 33, 107), ('nt_stump_big', 20, 90),
                ('pf_logbench', 52, 32), ('sh_crates', 58, 91), ('x_boulder_grey', 66, 21), ('x_boulder_grey', 47, 19)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
