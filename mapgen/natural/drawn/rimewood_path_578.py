"""Rimewood Path (578).  The idea: the whole map is one frozen wood and the path through it is marked with red trees, one every twenty paces, the way its sign says.  Whoever
follows the red ones gets through.  One tree is blue.  The clearings are where people work: the felled ground with its stumps, the charcoal kiln, the lantern birch.
0 the felled ground, 2 the long ice, 4 the lantern birch, 6 the last of the path and the Unblazed."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-87| 0 #*80
// ----- the felled ground
84-87| 38 .*8
78-84| 22 .*24
73-80| 34 .*12
77-83| 14 .*12
76-80| 44 .*16
75-82| 54 .*15
71-75| 56 .*13
// ----- the long ice and the kiln
66-69| 22 .*8
62-67| 19 .*10
67-68| 19 ...
72-77| 24 .*6
62-67| 33 .*15
57-61| 10 .*44
50-56| 3 .*19
53-58| 12 .*14
48-49| 1 .*20
47-56| 40 .*13
48-54| 50 .*13
45-50| 34 .*8
47-49| 22 .*14
// ----- the lantern birch
35-44| 33 .*19
38-44| 38 .*12
30-36| 31 .*15
22-30| 30 .*18
26-28| 19 .*12
34-35| 51 .*10
35| 59 ##
31-36| 61 .*10
32-34| 70 ..
// ----- the last of the path
0-3| 35 .*6
2-10| 34 .*13
9-20| 37 .*11
// ----- the Unblazed, square for square: whoever leaves the lanes is sent back by the tree he walks up to
2| 62 .*9
3| 60 .*7 68 ....
4| 52 .*14 67 .*5
5| 47 .*17 66 .*5
6| 61 .... 66 ...
8| 58 .
9-10| 57 ...
11| 57 ... 69 ...
12| 57 ... 68 .*5
13| 55 .*18
14| 48 .*25
15| 48 .*19 70 ...
16| 48 .*14 69 ...
17| 48 ... 55 .*7 70 ...
18| 57 .*5 71 ..
19| 59 .... 71 ...
20| 61 . 72 .
// ----- the path
85-87| 40 ____
81-85| 41 ____
78-82| 36 _*8
70-79| 36 ___
60-70| 36 ___
57-60| 37 _*8
52-58| 42 ____
45-53| 43 ___
41-45| 43 ___
38-41| 41 _*5
35-38| 38 _*5
27-36| 35 ____
25-28| 37 _*6
20-26| 41 ___
14-20| 41 ___
9-14| 39 ____
4-9| 37 ____
0-4| 36 ____
79-80| 24 _*13
78-79| 43 _*20
59-60| 12 _*26
14| 44 _*11
// ----- ice
45-46| 7 ~*8
44-45| 13 ~*9
45-46| 20 ~*10
46-47| 28 ~*8
// ----- long grass
74-76| 38 .
74-77| 40 "*5
81-82| 58 "*8
63-65| 41 "*6
54-56| 14 "*7
50-53| 55 "*5
35-38| 47 "*5
23-26| 31 "*5
2-5| 41 "*5
17-19| 44 "*3
// ----- hedges
82| 22 hhh
71| 56 .
75| 47 hh
61| 20 hhh
57| 52 hh
52| 10 .
44| 35 hh
33| 45 .
30| 45 hh
12| 47 .
7| 34 hh
20| 38 .
35| 66 .
// ----- the red trees, and the blue one
84| 46 R
76| 34 R
66| 33 R
55| 47 R
49| 41 R
36| 34 R
28| 43 R
16| 38 R
7| 42 R
13| 47 B
// ----- stumps, in the rows they were felled in
81| 28 S 32 S
83| 25 S 30 S
82| 47 S 51 S
80| 48 S 52 S 56 S
77| 47 S 51 S
75| 59 S
// ----- trees left standing
80| 38 .
58| 24 P
55| 23 T
51| 47 T
40| 49 P
32| 41 T
24| 46 P
6| 36 .
11| 45 P
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow', R='x_pine_rust', B='nt_pine_blue', S='nt_stump')
h = Sketch(80, 88, 52, rock('ice'), "0-87| 0", COVER, KEY, wood=['x_pine_snow', 'x_tree_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(79, b + i), y + i) for a, b, y in runs])
scarp(2, 2, (0, 9, 75), (10, 20, 72), (21, 31, 70), (32, 47, 68), (48, 56, 66), (57, 68, 63), (69, 79, 59))
scarp(4, 2, (0, 14, 42), (15, 24, 40), (25, 37, 42), (38, 49, 45), (50, 60, 41), (61, 71, 38), (72, 79, 35))
scarp(6, 2, (0, 12, 26), (13, 28, 22), (29, 40, 20), (41, 50, 20), (51, 66, 24), (67, 79, 27))
h.level(7, (0, 18, 14), (19, 27, 9)); h.level(8, (0, 11, 8)); h.level(5, (0, 9, 32)); h.settle()
h.flight(36, 68, 3, 2, 'ice'); h.flight(25, 70, 3, 2, 'ice'); h.flight(43, 45, 3, 2, 'ice'); h.flight(41, 20, 3, 2, 'ice')
h.house('wb_hut', 17, 80); h.put('fw_fall', 2, 43)
for n, x, y in (('fw_brazier', 21, 79), ('fw_rack', 13, 81), ('fw_wood', 28, 77), ('fw_wood', 30, 77), ('fw_wood', 29, 78), ('fw_sled', 40, 81), ('fw_rack', 57, 71), ('fw_rack', 65, 71), ('fw_brazier', 60, 71), ('fw_skull', 63, 71), ('fw_wood', 61, 72), ('hb_barrels', 57, 79), ('hb_barrels', 59, 79), ('pf_signpost', 44, 83), ('ck_boulder', 7, 50), ('fw_smoke_w', 7, 49), ('fw_wood', 4, 54), ('fw_wood', 13, 52), ('fw_brazier', 9, 53),
                ('kf_tree', 36, 35), ('pf_wlamp', 40, 38), ('fw_stone', 40, 28), ('fw_wood', 57, 51), ('pf_wlamp', 64, 32), ('pf_p_strand_w', 66, 30), ('pf_p_strand_w', 68, 30), ('x_boulder_ice', 36, 57), ('x_boulder_ice', 34, 24), ('x_boulder_ice', 57, 48), ('nt_birch_h', 28, 60), ('fw_log_m', 22, 66)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
