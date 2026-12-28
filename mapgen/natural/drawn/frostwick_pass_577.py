"""Frostwick Pass (577).  The idea: there is one way through.  From the south the ground narrows between two crags until the road is three tiles wide with rock higher than
the houses on both sides, and the wind comes down it; on the far side it opens on a white upland with a frozen tarn, and the road runs out west under the arch.
0 the lower down with the bothy and the toll hut, 2 the shelf, the gap and the snowmen's field, 4 the upland, 6 and up the crags."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-95| 0 #*72
// ----- the lower down
92-95| 28 .*8
87-91| 27 .*13
84-88| 18 .*22
80-83| 13 .*27
78-80| 13 .*9
73-83| 32 .*12
76-86| 42 .*12
84-87| 38 .*8
// ----- the shelf
64-72| 22 .*8
67-71| 28 .*24
70-73| 39 .*13
67-71| 48 .*15
55-66| 54 .*9
59-62| 53 .
57| 62 .*9
56-58| 68 ...
// ----- the gap
51-66| 40 ...
52-53| 27 .*16
// ----- the snowmen's field
48-52| 18 .*20
50-58| 5 .*20
56-59| 5 .*13
53-55| 23 .*4
// ----- the upland
46-49| 37 .*9
36-44| 12 .*50
41-46| 45 .*22
36-43| 0 .*14
41-43| 0 #
34-36| 5 .*8
26-36| 43 .*21
22-36| 30 .*10
17-26| 51 .*13
12-21| 23 .*18
16-22| 30 .*11
3-11| 14 .*9
8-13| 16 .*14
// ----- roads
93-95| 30 ____
83-93| 32 ___
80-83| 34 _*5
78-81| 38 ____
74-79| 39 ___
67-74| 39 ____
46-67| 40 ___
44-47| 38 _*5
40-45| 34 _*5
37-39| 0 _*36
83-84| 16 _*17
69-70| 42 _*17
64-70| 57 __
4-8| 16 ___
8-11| 17 _*5
11-14| 20 _*8
13-16| 27 _*8
16-20| 33 ____
20-38| 34 ___
40-41| 38 _*11
36-41| 46 ___
52-53| 26 _*15
// ----- ice
27| 51 ~*6
28-29| 49 ~*10
30-33| 47 ~*14
34| 48 ~*12
35| 49 ~*11
36| 51 ~*7
17-18| 54 ~~~~
19-22| 55 ~~~
23-27| 54 ~~~
35| 52 .
// ----- long grass
82-85| 45 "*7
70-72| 23 "*6
62-65| 54 "*3
56-58| 8 "*10
47| 40 .
42-44| 14 "*9
44-45| 52 "*9
26-32| 38 .
30-34| 30 "*4
27-32| 61 "*3
12-14| 33 "*6
// ----- hedges
94| 28 .
87| 19 hhh
79| 13 hh
78| 44 hh
67| 28 hh
51| 6 hhh
41| 6 hhhh
36| 12 hhhh
26| 44 hhh
22| 60 hhh
9| 14 .
18| 25 hhh
45| 46 .
// trees by hand
88| 37 T
61| 35 P
58| 47 P
83| 11 .
80| 50 P
69| 54 .
55| 24 .
52| 14 P
58| 22 T
40| 20 .
43| 28 P
38| 41 T
47| 44 .
30| 32 .
28| 44 P
33| 44 T
20| 52 P
12| 25 P
18| 27 T
43| 57 T
42| 47 .
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(72, 96, 52, rock('slate'), "0-95| 0", COVER, KEY, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='slate', tall=8331, shade='s', hedge='snow', ground=10395)
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(71, b + i), y + i) for a, b, y in runs])
scarp(2, 2, (0, 12, 74), (13, 30, 73), (31, 38, 70), (39, 50, 74), (51, 62, 72), (63, 71, 69))
scarp(4, 2, (0, 4, 48), (5, 16, 46), (17, 36, 45), (37, 45, 50), (46, 62, 50), (63, 71, 51))
def crag(*rings):
    for n, boxes in enumerate(rings, 3):
        for b in boxes: h.raise_(n, h.box(*b))
crag([(0, 60, 20, 66), (0, 60, 32, 63)], [(0, 61, 19, 65), (0, 61, 31, 62)])
crag([(29, 55, 39, 66)], [(30, 57, 38, 65), (33, 56, 38, 65)], [(32, 59, 37, 64), (34, 57, 37, 64)], [(33, 60, 36, 62), (35, 58, 36, 62)])            # the western crag
crag([(43, 51, 53, 66)], [(44, 53, 51, 65), (44, 53, 49, 65)], [(45, 54, 48, 63), (45, 54, 50, 60)], [(46, 55, 47, 61), (46, 55, 49, 58)])            # the eastern
for i in range(4): h.level(5 + i, (0, 13 - i, 32 - i), (26 + i, 71, 8 - i), (42 + i, 71, 16 - i)); h.raise_(5 + i, h.box(65 + i, 0, 71, 48 - i)); h.level(5 + i, (0, 71, 2 - i)) if i < 3 else None
h.settle()
h.flight(39, 74, 3, 2, 'slate'); h.flight(40, 50, 3, 2, 'slate')
h.house('wb_short', 14, 80); h.house('wb_hut', 36, 77)
for x in range(54, 60): h.tile('fw_pal_h', (x, 61))
for n, x, y in (('wb_gate', 6, 32), ('fw_ban_e', 4, 40), ('fw_ban_i', 12, 34), ('fw_fall', 54, 12), ('fw_rack', 60, 64), ('fw_rack', 54, 57), ('fw_rack', 57, 57), ('fw_sled', 28, 81), ('fw_brazier', 19, 81), ('fw_brazier', 33, 77), ('fw_wood', 18, 79), ('fw_wood', 39, 81), ('pf_signpost', 34, 89), ('fw_stone', 28, 91), ('pf_signpost', 38, 67), ('pf_signpost', 46, 43), ('fw_hole', 51, 34), ('fw_hole', 54, 33), ('fw_stone', 38, 52),
                ('fw_stone', 43, 48), ('x_boulder_slate', 22, 55), ('x_boulder_slate', 33, 42), ('x_boulder_slate', 60, 41), ('x_boulder_slate', 47, 72), ('x_boulder_slate', 25, 85), ('x_boulder_slate', 57, 22), ('fw_drift0', 22, 49), ('fw_drift1', 25, 49), ('fw_drift2', 29, 49), ('fw_drift1', 16, 2), ('fw_drift0', 18, 2), ('pf_g_tree2_ice', 61, 31), ('pf_g_tree4_ice', 24, 26)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
