"""Ebbmouth, Mill Quay (167).  The idea: the working side of the river.  Three mill sheds on a black bank, the yard under them where the strike stands, and the quay with its two
wheels along the water.  0 the yard and the quay, 2 the sheds."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-29| 0 #*40
// ----- the sheds
8-10| 4 .*18
// ----- the yard
13-21| 2 .*24
14-20| 1 .*6
22-27| 7 .*20
25-29| 22 .*8
22-28| 26 ..
13-19| 24 .*7
7-12| 26 .*4
// ----- across the river
9-28| 36 ...
// ----- the river
0-2| 32 ~*7
3-8| 28 ~*10
9-10| 29 ~*8
11-29| 31 ~*5
23-26| 30 ~*6
// ----- ways
10| 6 _*12
8-10| 17 ___
10-17| 14 ___
16-17| 14 _*14
17-25| 14 ___
18-19| 3 _*12
// ----- odds and ends
14| 3 hhh
21| 3 hhhh
9| 5 hh
13| 21 .
26| 9 hhh
22| 9 .
12| 36 .
20| 38 .
16| 3 P
24| 8 T
22| 22 .
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(40, 30, 52, rock('basalt'), "0-29| 0", COVER, KEY, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('auto', 'Packed Snow', 'pf')], steps='basalt', tall=8331, shade='s', hedge='snow', ground=10395)
for i in range(2): h.level(2 - i, (0, 21 + i, 11 + i))
for i in range(2): h.level(4 - i, (0, 24 + i, 0 + i))
h.settle(); h.flight(14, 11, 3, 2, 'basalt')
h.planks(28, 11, 37, 12, 'pier'); h.planks(28, 13, 30, 29, 'pier'); h.planks(25, 18, 27, 20, 'pier')
h.house('wb_long3', 11, 8); h.house('wb_long2', 17, 8); h.house('wb_smoke', 25, 15); h.house('wb_short', 5, 25)
for n, x, y in (('eb_wheel1', 31, 15), ('eb_wheel1', 31, 22), ('hb_boat2', 28, 5), ('fw_brazier', 13, 16), ('fw_brazier', 22, 16), ('fw_brazier', 22, 19), ('pf_wlamp', 14, 15), ('pf_wlamp', 25, 16), ('pf_wlamp', 28, 24), ('pf_signpost', 27, 16), ('pf_signpost', 30, 25), ('hb_bollard0', 29, 18), ('hb_bollard0', 29, 20), ('hb_bollard0', 27, 27), ('fw_sled', 8, 20), ('fw_rack', 14, 22), ('sh_crates', 18, 20), ('hb_crates4', 20, 22), ('hb_salt0', 8, 13), ('fw_wood', 10, 14), ('fw_smoke_w', 24, 9), ('fw_boat', 32, 27), ('x_boulder_basalt', 37, 14), ('hb_barrels', 24, 18)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
