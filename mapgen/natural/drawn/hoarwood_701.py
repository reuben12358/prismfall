"""The Hoarwood (701).  The idea: a royal forest.  Somebody drew it with a ruler three hundred years ago: straight rides cut through solid trees, all of them running to one round
clearing, and then nobody clipped anything again and it froze.  0 the south rides, 4 the clearing, 8 the gorge."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-129| 0 #*80
// ----- the gorge, and the ride down from it
0-3| 32 .*12
2-10| 25 .*17
9-20| 19 .*16
15-35| 25 .*13
20-24| 20 .*8
29-33| 25 .*28
// ----- the great tree's clearing
9-20| 48 .*16
17-28| 46 .*14
20-25| 46 .*18
17-22| 62 .*7
29-34| 50 .*6
// ----- the frozen brook, under the first bank
40-48| 31 .*12
45-49| 16 .*26
49-55| 34 .*12
// ----- the round clearing
56-76| 28 .*24
58-74| 25 .*30
61-71| 22 .*36
56-66| 26 .*28
// ----- the ride west
59-65| 0 .*30
// ----- the hollow
64-71| 5 .*18
// ----- the ride east, to the lodge
44-66| 55 .*11
50-56| 53 .*15
// ----- the ride south-east
74-83| 44 .*18
74-76| 26 .*13
80-104| 51 .*9
88-95| 40 .*22
104-112| 38 .*24
108-117| 58 .*22
// ----- the west hollow
88-95| 6 .*34
94-108| 19 .*9
107-117| 18 .*14
117-129| 19 .*13
125-129| 19 .*14
// ----- the rides themselves
0-10| 35 _*5
10-13| 30 _*8
13-31| 27 _*5
31-34| 27 _*13
34-60| 36 _*5
61-63| 0 _*66
46-60| 58 ___
24-34| 51 ___
63-78| 36 _*5
76-79| 36 _*20
80-107| 52 _*5
107-110| 52 _*13
110-116| 62 _*5
113-115| 62 _*18
90-92| 24 _*28
92-129| 22 _*5
// ----- ice
49-50| 18 ~*10
51-54| 16 ~*30
52-54| 40 ~*9
96-98| 33 ~*32
99-103| 37 ~*30
94-95| 28 ~~~~
96-97| 26 ~*7
// ----- what grows under snow
12-15| 20 "*5
22-25| 54 "*6
66-70| 8 "*9
69-73| 42 "*8
46-47| 26 "*8
89-90| 8 "*8
93-94| 13 "*8
109-113| 24 "*7
77-79| 46 .
106-108| 60 "*6
121-124| 28 "*3
57-59| 60 "*4
// ----- hedges along the rides: bride-briar, gone hard
16-26| 25 hh
17-28| 33 hh
59-60| 2 hhhh
59-60| 10 hhhhhh
65| 24 .
82-92| 58 .
118-124| 20 h
117-123| 28 h
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(80, 130, 52, rock('slate'), "0-129| 0", COVER, KEY, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='slate', tall=8331, shade='s', hedge='snow', ground=10395)
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(79, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 23, 81), (24, 48, 83), (49, 62, 84), (63, 79, 79)); scarp(8, 4, (0, 20, 38), (21, 46, 36), (47, 62, 35), (63, 79, 33))
h.level(9, (0, 14, 27), (70, 79, 22)); h.level(10, (0, 13, 26), (71, 79, 21)); h.settle(); h.wet &= h.ht % 4 == 0
h.flight(36, 36, 5, 4, 'slate'); h.flight(51, 35, 3, 4, 'slate'); h.flight(52, 84, 5, 4, 'slate'); h.flight(27, 83, 3, 4, 'slate')
h.planks(35, 50, 41, 55, 'pier'); h.planks(51, 95, 57, 104, 'pier')
h.put('pf_g_elder_ice', 48, 6); h.house('ch_chalet_c', 59, 52) if 0 else h.put('kf_aframe2', 55, 46); h.house('wb_long', 42, 109)
for n, x, y in (('pf_signpost', 35, 8), ('pf_signpost', 8, 60), ('pf_signpost', 71, 112), ('pf_signpost', 21, 123), ('pf_shrine', 38, 61) if 0 else ('fw_stone', 34, 63), ('fw_stone', 43, 63), ('fw_stone', 34, 69), ('fw_stone', 43, 69), ('fw_stone', 38, 58) if 0 else ('fw_stone', 31, 66), ('fw_stone', 46, 66), ('fw_brazier', 34, 59), ('fw_brazier', 42, 59), ('pf_g_tree2_ice', 24, 70), ('pf_g_tree2_ice', 48, 57), ('pf_wlamp', 56, 53), ('pf_wlamp', 63, 53), ('fw_wood', 64, 50), ('fw_sled', 48, 111), ('fw_rack', 38, 111), ('fw_brazier', 46, 109),
                ('gt_tower', 30, 0) if 0 else ('fw_ban_e', 41, 3), ('fw_ban_i', 33, 3), ('x_boulder_slate', 21, 19), ('x_boulder_slate', 44, 31), ('x_boulder_slate', 62, 24), ('x_boulder_slate', 12, 91), ('x_boulder_slate', 45, 78), ('x_boulder_slate', 28, 126), ('x_boulder_slate', 66, 58), ('fw_log_m', 9, 70), ('fw_drift0', 47, 20), ('fw_drift1', 58, 30), ('fw_drift2', 40, 106), ('fw_hole', 26, 52), ('fw_hole', 46, 99), ('fw_crack0', 22, 53), ('fw_crack1', 41, 101), ('fw_ban_e', 74, 110), ('nt_birch_h', 33, 75)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
