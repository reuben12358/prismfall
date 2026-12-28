"""The Whalebone Road (712).  The idea: eight arches and one that isn't.  Whale ribs stand over the road all the way down from Rimeholt, an arch to a thane, and the ninth stands by
itself beside it with nothing carved on it and no road through it.  0 the south shore, 4 the ice shore, 8 Rimeholt's bank."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-119| 0 #*72
// ----- under the Icewall
0-10| 28 .*14
9-20| 17 .*33
11| 44 .*5
20-23| 26 .*17
23-35| 29 .*13
// ----- the ice shore
40-46| 31 .*12
44-53| 29 .*17
53-59| 14 .*35
60-66| 12 .*28
66-73| 11 .*46
70-75| 7 .*50
// ----- the south bank
82-86| 29 .*13
85-95| 24 .*29
92-95| 24 .*24
// ----- the last shore
94-105| 31 .*12
103-119| 24 .*21
106-112| 21 .*22
// ----- the sea
44-46| 0 ~*8
47-49| 0 ~*11
50-52| 0 ~*14
53-58| 0 ~*17
59-64| 0 ~*13
65-72| 0 ~*14
73-75| 0 ~*10
76-81| 0 ~*6
86-90| 0 ~*13
91-95| 0 ~*21
96-101| 0 ~*56
102-104| 0 ~*27
105-109| 0 ~*21
110-113| 0 ~*19
114-116| 0 ~*13
117-119| 0 ~*10
// ----- the road
0-119| 34 _*5
56-57| 20 _*14
71-72| 24 _*10
70-71| 39 _*9
88-89| 39 _*10
14-15| 24 _*10
// ----- what grows
5-8| 29 "*4
22-24| 39 .
16-18| 43 "*4
46-51| 40 "*5
62-65| 25 "*5
67-69| 42 "*9
74-75| 44 "*8
90-93| 27 "*6
92-94| 42 "*5
109-112| 24 "*8
115-117| 40 "*4
// ----- hedges
20| 21 hhh
58| 41 hhhh
76| 18 .
75| 25 hhhh
113| 26 hhh
30| 30 h
33| 40 h
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(72, 120, 52, rock('ice'), "0-119| 0", COVER, KEY, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(71, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 48, 78), (49, 71, 80)); scarp(8, 4, (0, 14, 32), (15, 30, 35), (31, 45, 36), (46, 71, 34));
h.level(9, (0, 11, 24), (52, 71, 26)); h.level(10, (0, 10, 23), (53, 71, 25)); h.settle()
low = h.c == '~'; low[:82] = False; lab = h.ht.copy(); d = ND.distance_transform_cdt(~((h.c == '~') & (np.arange(120)[:, None] < 82)), 'chessboard'); h.ht = np.where(np.arange(120)[:, None] < 82, np.minimum(h.ht, d), h.ht); h.settle()        # the ice shore steps down to the sea
h.wet &= h.ht == 0
h.flight(34, 36, 5, 4, 'ice'); h.flight(34, 78, 5, 4, 'ice'); h.planks(33, 95, 39, 102, 'pier')
for y in (6, 24, 42, 50, 61, 73, 86, 106): h.put('wb_gate', 34, y)                                    # eight thanes
h.put('wb_gate', 41, 13)                                                                              # and the ninth
for y in (3, 12, 21, 30, 33, 47, 56, 59, 68, 83, 92, 103, 112, 116): h.put('pf_whalebone', 32, y) if y != 12 else None; h.put('pf_whalebone', 40, y) if y not in (12,) else None
h.house('wb_smoke', 24, 32) if 0 else h.put('wb_smoke', 18, 19) if 0 else None
h.house('wb_short', 48, 57); h.house('wb_smoke', 20, 13)
for n, x, y in (('pf_signpost', 32, 8), ('pf_signpost', 32, 110), ('wr_sledfort', 30, 20), ('wr_sledfort', 40, 20), ('wr_bonecart', 47, 13), ('fw_sled', 26, 87), ('fw_rack', 46, 60), ('fw_rack', 18, 58), ('fw_brazier', 45, 55), ('fw_brazier', 27, 11), ('wr_tent_bone', 27, 54), ('fw_boat', 12, 56), ('fw_boat', 24, 97), ('fw_boat_over', 17, 71), ('fw_wood', 44, 57), ('fw_stone', 47, 10), ('x_boulder_ice', 19, 63), ('x_boulder_ice', 44, 87), ('x_boulder_ice', 29, 114), ('x_boulder_ice', 43, 43), ('x_boulder_ice', 25, 18), ('fw_skull', 30, 89), ('fw_skull', 23, 74), ('fw_floe0', 5, 52), ('fw_floe1', 9, 66), ('fw_floe0', 8, 92), ('fw_floe1', 18, 100), ('fw_floe0', 45, 98), ('fw_floe1', 5, 108), ('bs_stack', 3, 58), ('bs_stack2', 10, 95), ('bs_stack', 46, 97) if 0 else ('bs_arch', 3, 102)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
