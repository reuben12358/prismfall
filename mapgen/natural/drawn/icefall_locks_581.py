"""The Icefall Locks (581).  The idea: the river comes down in four levels like a staircase, a frozen fall between each, and so does the road: over the water, down the steps on
the far side, back over the water, down again.  Zenith's cranes, wheelhouses and pylons stand along it.  12 the top, 8 the Lattice, 4 the long pound, 0 the way to Brassfall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-119| 0 #*72
// ----- the top
12-20| 12 .*22
17-22| 9 .*14
21-25| 10 .*8
11-13| 20 .*7
20-24| 28 .*6
13-22| 42 .*20
14-19| 58 .*14
9-14| 57 .. 62 ...
20-29| 53 .*13
22-24| 61 .*7
// ----- the Lattice
33-44| 18 .*11
33| 18 .*11
42-49| 14 .*19
47-56| 10 .*20
52-57| 9 .*18
36-46| 43 .*8
40-54| 41 .*20
33-40| 55 .*11
36-46| 58 .*10
46-52| 58 .*8
55-57| 40 .*8
// ----- the long pound
61-68| 11 .*9
68-78| 12 .*15
70-75| 36 .*22
76-80| 38 .*20
69-72| 44 .*10
78-86| 46 .*14
79-82| 54 .*8
// ----- down to Brassfall
90-97| 47 .*11
95-105| 38 .*22
96-106| 18 .*10
99-105| 0 .*20
105-109| 5 .*10
110| 9 .*5
99| 3 .*18
106-107| 43 .*6
// ----- roads
16-18| 14 _*20
16-18| 42 _*30
18-30| 58 ___
33-37| 58 ___
35-37| 61 _*4
37-47| 62 ___
47-49| 41 _*23
48-50| 17 _*15
33-47| 21 ___
48-57| 15 ___
61-74| 15 ___
73-75| 15 _*12
73-75| 35 _*20
74-86| 52 ___
90-101| 51 ___
101-103| 37 _*17
101-103| 0 _*29
// ----- the river
0-29| 34 ~*8
34-46| 34 ~*8
47-51| 32 ~*9
52-57| 30 ~*8
62-70| 30 ~*8
71-77| 27 ~*9
78-86| 27 ~*8
91| 28 ~*7
92-98| 27 ~*8
99-104| 28 ~*9
105-111| 30 ~*8
112-119| 32 ~*8
// ----- long grass
12-14| 27 "*6
13-15| 49 "*6
37-41| 20 .
50-53| 10 "*4
52-54| 45 "*8
69-71| 19 "*6
77-80| 41 "*5
103-105| 12 "*6
95-97| 41 "*6
41-43| 52 .
// ----- hedges
21| 13 hhh
15| 44 hh
44| 15 hh
54| 22 hhh
70| 38 hhh
76| 13 hhhh
105| 20 hhh
94| 53 hhh
28| 55 .
// ----- by hand
20| 26 P
22| 46 T
51| 57 P
65| 18 P
79| 56 T
98| 22 T
104| 44 P
39| 46 P
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(72, 120, 52, rock('ice'), "0-119| 0", COVER, KEY, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(71, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 13, 86), (14, 22, 88), (23, 42, 87), (43, 60, 86), (61, 71, 89))
scarp(8, 4, (0, 8, 60), (9, 22, 57), (23, 44, 58), (45, 58, 60), (59, 71, 64))
scarp(12, 4, (0, 9, 34), (10, 17, 31), (18, 30, 29), (31, 45, 30), (46, 71, 30))
h.level(13, (0, 9, 9), (18, 30, 6), (46, 55, 5), (66, 71, 8)); h.level(14, (0, 8, 8), (19, 29, 5), (67, 71, 7)); h.settle()
for y in range(120):                                                                                  # no water on the rock itself: the falls are ice
    if h.wet[y].any() and (30 <= y <= 33 or 58 <= y <= 61 or 87 <= y <= 90): h.wet[y] = False
for x, y in ((34, 29), (38, 29), (30, 57), (34, 57), (27, 86), (31, 86)): h.put('fw_fall', x, y)
h.flight(58, 30, 3, 4, 'ice'); h.flight(15, 57, 3, 4, 'ice'); h.flight(52, 86, 3, 4, 'ice')
h.planks(33, 16, 42, 18, 'pier'); h.planks(31, 48, 41, 50, 'pier'); h.planks(26, 73, 36, 75, 'pier'); h.planks(27, 101, 37, 103, 'pier')
h.lay(581, 48, 40, 60, 47, skip={4852, 4853, 4854}); h.lay(581, 9, 11, 17, 19, skip={4852, 4853, 4854})
for n, x, y in (('pf_minemouth', 21, 30), ('pf_signpost', 24, 32), ('gt_tower', 61, 8), ('gt_tower', 61, 18), ('fw_ban_i', 60, 12), ('fw_ban_e', 64, 12), ('pf_signpost', 8, 100), ('hb_crane', 28, 38), ('hb_crane', 38, 70), ('hb_wheelhouse', 28, 19), ('hb_wheelhouse', 44, 35), ('hb_wheelhouse', 41, 53), ('hb_wheelhouse', 37, 92), ('lm_pylon', 26, 43), ('lm_pylon', 43, 22), ('lm_pylon_off', 24, 63), ('lm_pylon', 38, 82), ('lm_pylon_off', 38, 108), ('lm_pylon', 23, 95),
                ('hb_boxes', 32, 24), ('hb_boxes', 26, 70), ('df_sluice', 35, 27), ('df_sluice', 40, 27), ('df_sluice', 31, 55), ('df_sluice', 36, 55), ('df_sluice', 28, 84), ('df_sluice', 33, 84), ('fw_floe0', 37, 10), ('fw_floe1', 36, 40), ('fw_floe0', 31, 66), ('fw_floe1', 30, 80), ('fw_floe0', 33, 96), ('fw_floe1', 35, 110), ('x_boulder_ice', 30, 34), ('x_boulder_ice', 43, 33), ('x_boulder_ice', 26, 62), ('x_boulder_ice', 38, 63), ('x_boulder_ice', 25, 92),
                ('fw_brazier', 45, 45), ('pf_wlamp', 17, 98), ('pf_wlamp', 47, 98), ('pf_wlamp', 13, 45), ('pf_wlamp', 57, 34), ('fw_wood', 54, 77), ('fw_sled', 48, 72)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
