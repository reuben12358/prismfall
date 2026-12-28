"""The Mast Glacier (721).  The idea: a harbour for ships that don't float.  The glacier's top is moored airships in rows, each with its own mast and anchor, and from below the masts
look like a wood in winter; the real wood stops where the ice begins.  0 the shore, 4 the crossroads, 8 the moorings."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-129| 0 #*72
// ----- the moorings
0-11| 28 .*17
12-22| 22 .*28
15-20| 48 .*6
23-46| 25 .*22
30-35| 45 .*8
36-41| 28 .*22
42-46| 30 .*18
// ----- the crevasse
27-33| 11 .*10
31-43| 8 .*20
44-52| 13 .*9
// ----- the crossroads
51-62| 18 .*30
53-55| 14 .*32
59-71| 30 .*42
72-80| 32 .*24
80-84| 30 .*23
// ----- the shore
88-99| 26 .*14
92-104| 0 .*20
93-99| 0 .*40
88-92| 10 .*9
99-103| 37 .*6
104-116| 13 .*9
110-119| 18 .*36
108-111| 45 .*13
120-123| 22 .*13
// ----- what's melted
13-19| 55 ~*12
14-18| 53 ~*15
54-60| 7 ~*11
55-58| 6 ~*13
92-94| 53 ~~~~
95-98| 47 ~*13
99-106| 43 ~*19
107| 46 ~*13
// ----- the road
0-84| 34 _*5
85-95| 34 _*5
96-99| 0 _*39
63-67| 34 _*38
53-55| 16 _*18
35-53| 16 ___
// ----- what grows
102-103| 4 "*9
90-91| 11 "*7
112-115| 34 "*9
116-118| 24 "*8
68-71| 44 "*9
77-79| 45 "*8
60-62| 40 "*8
40-42| 10 "*5
// ----- hedges
23| 26 hhh
46| 30 hhh
62| 56 hhhh
85| 30 .
111| 20 hhh
'''
h = Sketch(72, 130, 52, rock('ice'), "0-129| 0", COVER, {}, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(71, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 22, 82), (23, 48, 85), (49, 71, 83)); scarp(8, 4, (23, 52, 47), (53, 71, 45)); h.level(9, (0, 9, 18), (58, 71, 30)); h.level(10, (0, 8, 17), (59, 71, 29))
for i in range(6): h.raise_(5 + i, h.box(0, 0, 21 - i, 24 - i)) if 5 + i <= 8 else None
h.settle(); h.wild |= h.ht % 4 != 0; h.wet &= ~(h.ht % 4 != 0)
h.flight(34, 47, 5, 4, 'ice'); h.flight(34, 85, 5, 4, 'ice')
for x, y in ((28, 16), (41, 16), (28, 27), (41, 27), (28, 38), (41, 38), (12, 32)): h.put('lm_mast', x, y); h.put('pf_anchor', x + (-4 if x < 30 else 3), y + 1) if x != 12 else None
for x, y in ((26, 11), (42, 11), (24, 24), (42, 24), (24, 35), (43, 35), (10, 29)): h.put('lm_airship', x, y)
h.house('wb_smoke', 51, 58); h.house('wb_hut', 24, 95) if 0 else None
for n, x, y in (('pf_signpost', 32, 10), ('pf_signpost', 41, 67), ('pf_signpost', 8, 99), ('hb_crane', 43, 5), ('hb_crates4', 40, 21), ('wr_sledfort', 30, 40) if 0 else ('fw_ban_i', 31, 3), ('fw_ban_i', 41, 3), ('fw_brazier', 32, 22), ('fw_brazier', 40, 34) if 0 else ('fw_brazier', 32, 33), ('fw_brazier', 32, 56), ('fw_brazier', 3, 100), ('fw_rack', 45, 59), ('fw_boat', 40, 55), ('fw_boat_over', 38, 100) if 0 else ('fw_boat_over', 20, 109), ('wr_tower_wreck', 18, 37), ('pf_anchor', 30, 68), ('fw_stone', 32, 72), ('fw_stone', 40, 72), ('fw_stone', 32, 82), ('fw_stone', 40, 82), ('fw_stone', 14, 94), ('fw_stone', 26, 94), ('fw_stone', 50, 62), ('fw_stone', 62, 62), ('fw_wood', 47, 57),
                ('fw_hole', 58, 16), ('fw_hole', 50, 101), ('fw_crack0', 56, 104), ('fw_crack1', 11, 57), ('x_boulder_ice', 46, 18), ('x_boulder_ice', 21, 41), ('x_boulder_ice', 46, 33), ('x_boulder_ice', 23, 60), ('x_boulder_ice', 50, 82), ('x_boulder_ice', 20, 101) if 0 else ('x_boulder_ice', 16, 107), ('x_boulder_ice', 48, 113), ('x_boulder_ice', 30, 121), ('x_boulder_ice', 66, 69)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
