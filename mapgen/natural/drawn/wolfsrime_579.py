"""The Wolfsrime (579).  The idea: a road nobody keeps.  It was a drove road, wide enough for a herd, and the wood has been taking it back: the trees are the dark kind, the
paving shows in pieces with snow lying over the rest, and things people left are standing where they left them.  You only ever go down it.
6 the top, 4 the bell, 2 the camp and the river, 0 the way out."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-87| 0 #*80
// ----- in from the Rimewood
0-11| 34 .*9
0| 34 .. 40 ...
10-26| 33 .*13
// the hidden hollow in the west
22-25| 24 .*10
21-23| 27 .*7
26-27| 25 ....
// ----- the den, round the back of the clawed birch
24-29| 44 .*6
19-22| 46 .*12
14-22| 56 .*11
17-20| 65 ...
13| 60 .*4
// ----- the bell
27-36| 38 .*12
34-44| 39 .*15
// ----- the drovers' camp
43-50| 15 .*14
42| 18 .*8
45-49| 29 .*13
44-51| 38 .*16
51-56| 33 .*18
// ----- the river, and both its banks
55-63| 28 .*38
56-57| 60 .*12
61-69| 26 .*14
61-72| 42 .*13
62-66| 53 .*9
70-77| 36 .*24
70-76| 56 .*13
// ----- the way out
77-87| 35 .*13
84-87| 34 .*15
87| 34 .*6 44 .*5
// ----- what is left of the road
0-4| 36 ____
5-6| 37 ____
9-12| 36 ____
13-14| 38 __
17-19| 38 _*5
20| 40 __
23-28| 40 ____
31-33| 42 ____
34| 43 ..
37-40| 44 ____
41-42| 46 __
45-47| 42 _*7
46-47| 34 _*6
47-54| 42 ____
50| 42 __
64-67| 44 ____
68| 45 ..
70-72| 42 _*5
73-79| 41 ____
76| 43 __
82-87| 40 ____
73-74| 50 _*7
// ----- the river under ice
57-60| 0 ~*24
58-61| 14 ~*20
58-60| 34 ~*9
58-61| 48 ~*14
57-60| 58 ~*12
58-61| 68 ~*12
58-60| 43 ~*6
59| 46 .
60| 46 .
// ----- long grass
14-17| 41 "*4
19-21| 58 "*6
28-31| 45 "*4
39-42| 49 "*4
52-55| 34 "*7
64-67| 28 "*6
64-66| 50 "*7
79-82| 44 "*3
// ----- hedges
8| 34 hh
11| 41 hh
26| 34 hhh
35| 47 hh
49| 17 hhhh
44| 29 hh
56| 45 hhh
69| 30 hhh
70| 60 hh
83| 36 hhh
// ----- trees that have come up in the road
15| 38 N
21| 41 N
35| 43 n
43| 44 N
69| 43 n
12| 43 T
24| 36 D
30| 39 n
37| 41 N
46| 31 n
53| 47 D
62| 38 N
66| 40 n
71| 37 D
17| 48 n
// .....
44| 38 .
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow', N='x_tree_night', n='x_pine_night', D='x_dead_ash')
h = Sketch(80, 88, 52, rock('slate'), "0-87| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night', 'x_tree_night', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='slate', tall=8331, shade='s', hedge='snow', ground=10395)
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(79, b + i), y + i) for a, b, y in runs])
scarp(2, 2, (0, 12, 74), (13, 24, 72), (25, 34, 75), (35, 48, 77), (49, 58, 79), (59, 69, 78), (70, 79, 74))
scarp(4, 2, (0, 16, 40), (17, 30, 39), (31, 38, 41), (39, 56, 45), (57, 67, 42), (68, 79, 38)); scarp(6, 2, (0, 10, 29), (11, 24, 31), (25, 37, 28), (38, 50, 27), (51, 57, 25), (58, 69, 23), (70, 79, 26))
scarp(9, 3, (0, 14, 14), (15, 28, 9)); scarp(9, 3, (52, 63, 8), (64, 72, 11), (73, 79, 15)); h.settle()
h.flight(40, 27, 4, 2, 'slate'); h.flight(43, 45, 4, 2, 'slate'); h.flight(41, 77, 4, 2, 'slate')
h.house('wb_hut', 60, 72)
for n, x, y in (('pf_signpost', 40, 5), ('x_boulder_slate', 38, 7), ('nt_hollow', 61, 14), ('fw_skull', 58, 17), ('nt_birch_v', 45, 25), ('kf_tree', 46, 22), ('pf_bellpost', 42, 31), ('fw_rack', 24, 42), ('ck_boulder', 20, 42), ('fw_smoke_w', 20, 41), ('fw_wood', 16, 46), ('fw_sled', 27, 45), ('pf_lantern', 21, 47), ('nt_pebbles', 55, 56), ('nt_deadtree', 32, 61), ('fw_skull', 33, 68),
                ('sh_crates', 56, 71), ('fw_brazier', 63, 72), ('fw_wood', 64, 74), ('pf_wagon', 47, 72), ('nt_log', 40, 63), ('x_boulder_slate', 52, 40), ('x_boulder_slate', 36, 57), ('nt_birch_h', 41, 81), ('fw_stone', 34, 5), ('fw_stone', 48, 36)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
