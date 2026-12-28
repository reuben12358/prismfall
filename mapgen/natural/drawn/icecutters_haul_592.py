"""The Icecutters' Haul (592).  The idea: a road made by dragging ice.  It runs dead level through a cutting, wide enough for two teams of Mudsdale, with the rock left standing on
both sides, and it opens only where the work is: the pond they cut, the pickets' hut, and Sawyer's Cross with a barred gate north and another south.
0 the road, 2 to 4 the banks it was cut through."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-69| 0 #*110
// ----- the road, end to end
32-38| 0 .*110
31-39| 8 .*20
38-41| 14 .*70
30-33| 100 .*4
// ----- the ice pond
40-47| 18 .*16
39-48| 30 .*14
42-45| 14 .*5
// ----- the pickets
27-32| 36 .*14
// ----- up the side road
20-31| 27 .*5
14-19| 19 .*13
12-13| 25 .*6
// ----- Sawyer's Cross
17-31| 64 .*9
26-32| 62 .*13
28-32| 82 .*18
38-46| 63 .*10
46-52| 48 .*24
49-53| 62 .*24
54-56| 64 .*10
// ----- the shelf with the old ice
24-30| 86 .*7
15-20| 88 .*6
20-24| 87 .*5
// ----- roads
34-36| 0 _*110
16-34| 28 ___
15-16| 22 _*9
18-34| 67 ____
36-55| 67 ____
18-34| 88 ___
49-50| 54 _*13
31-33| 40 ___
// ----- the pond, and the hole they have cut in it
41-46| 20 ~*11
42-45| 18 ~*15
43-44| 23 %*6
// ----- the tarns nobody cuts
15-19| 48 ~*11
20-22| 50 ~*8
14| 50 ~*7
49-51| 92 ~*8
52-54| 90 ~*8
// ----- long grass
37-38| 50 "*8
37-38| 92 "*8
31-32| 18 "*7
17-18| 20 "*4
50-52| 76 "*7
28-31| 95 "*4
47-51| 63 .
// ----- hedges
39| 36 hhhh
33| 54 hhhh
32| 70 .
33| 76 hhhh
37| 8 hhhh
47| 49 .
51| 49 hhh
26| 37 hhh
22| 70 hh
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(110, 70, 52, rock('ice'), "0-69| 0", COVER, KEY, wood=['x_pine_snow', 'x_tree_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Sea deep', 'rejuvenation'))
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(109, b + i), y + i) for a, b, y in runs])
def south(top, n, *boxes):
    """the bank on the far side of the road: its face looks away from you, so only its rim shows"""
    for i in range(n):
        for a, b, y in boxes: h.raise_(top - i, h.box(max(0, a - i), y - i, min(109, b + i), 69))
scarp(4, 4, (0, 5, 27), (6, 33, 20), (34, 47, 22), (48, 60, 26), (75, 84, 25), (94, 109, 25), (74, 109, 21))
south(4, 4, (0, 12, 44), (0, 30, 53), (31, 42, 53), (43, 58, 57), (78, 88, 60), (0, 109, 62), (89, 109, 60), (106, 109, 46))
h.level(6, (0, 24, 9), (34, 60, 9), (76, 109, 10)); h.settle()
h.flight(28, 20, 3, 4, 'ice'); h.flight(88, 21, 3, 4, 'ice')
h.put('gt_gate6', 61, 9); h.put('gt_gate4', 62, 55); h.house('wb_hut', 41, 30)
for n, x, y in (('pf_signpost', 8, 33), ('pf_signpost', 68, 16), ('pf_signpost', 68, 53), ('pf_signpost', 83, 31), ('pf_signpost', 74, 33), ('pf_wlamp', 75, 32), ('pf_barricade', 37, 32), ('pf_barricade', 44, 32), ('fw_wood', 45, 29), ('fw_brazier', 37, 28), ('fw_brazier', 46, 31), ('fw_ban_i', 38, 29),
                ('pf_sledge', 52, 46), ('pf_sledge', 55, 48), ('pf_sledge', 34, 41), ('pf_sledge', 36, 44), ('x_boulder_ice', 22, 39), ('x_boulder_ice', 25, 39), ('x_boulder_ice', 35, 42), ('x_boulder_ice', 38, 41), ('x_boulder_ice', 38, 44), ('x_boulder_ice', 57, 50), ('x_boulder_ice', 50, 50), ('x_boulder_ice', 21, 14), ('fw_wood', 33, 46), ('fw_hole', 21, 42), ('fw_hole', 30, 45), ('fw_crack0', 22, 45), ('fw_crack1', 29, 42),
                ('hb_crane', 34, 37), ('lm_pylon_off', 80, 38), ('lm_pylon_off', 30, 28), ('pf_g_tree4_ice', 76, 24), ('pf_wlamp', 12, 32), ('pf_wlamp', 48, 32), ('pf_wlamp', 100, 32), ('fw_stone', 66, 36), ('fw_stone', 71, 36)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
