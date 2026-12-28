"""Brassfall (590).  The idea: a company town at the foot of a frozen fall.  The Union Hall and the Ice Elevator stand up on the bank on either side of the ice, the houses and the
store below, and everything between them is brass: pipes, valves, boilers.  0 the town, 4 the bank."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-35| 0 #*40
// ----- up on the bank
5-11| 5 .*17
6-11| 28 .*9
// ----- the town
15-23| 0 .*24
24-31| 4 .*20
15-20| 25 .*15
20-24| 24 .*14
25-31| 25 .*12
// ----- the ice
0-10| 23 ~*4
16| 22 ~*5
17-22| 23 ~*4
23-28| 22 ~*4
29-32| 20 ~*5
33-35| 21 ~*5
// ----- streets
18-20| 0 _*40
10| 8 _*12
10-19| 13 ___
11| 9 _*5
10| 29 _*8
10-19| 32 ___
22-23| 10 ___
18-29| 16 ___
23| 6 _*10
27-28| 16 _*20
// ----- odds and ends
9| 5 hh
15| 2 hhhh
16| 36 hhh
22| 27 hhhh
25| 5 hhhh
30| 26 hhh
31| 11 hhhh
24| 21 .
30| 5 P
23| 34 T
26| 21 P
16| 20 .
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(40, 36, 52, rock('ice'), "0-35| 0", COVER, KEY, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
for i in range(3): h.level(3 - i, (0, 39, 12 + i))
h.level(4, (0, 4, 4), (12, 20, 3), (28, 39, 3)); h.settle(); h.wet[11:16] = False
h.put('fw_fall', 23, 11)
h.flight(13, 12, 3, 3, 'ice'); h.flight(32, 12, 3, 3, 'ice')
h.planks(21, 18, 27, 20, 'pier'); h.planks(20, 27, 26, 28, 'pier')
h.house('wb_long', 10, 10); h.house('wb_pc', 11, 21); h.house('wb_short', 32, 27); h.house('wb_hut', 9, 30) if 0 else None
h.lay(590, 26, 3, 38, 11, only=['lm_pylon', 'lm_lift', 'pf_signpost']); h.lay(590, 14, 7, 21, 11, only=['lm_gen', 'pf_signpost'])
for n, x, y in (('pf_signpost', 4, 21), ('pf_signpost', 28, 27), ('fw_brazier', 7, 24), ('pf_wlamp', 20, 15), ('pf_wlamp', 28, 13), ('pf_wlamp', 15, 24), ('pf_wlamp', 26, 24), ('fw_ban_i', 35, 15), ('hb_barrel2', 35, 25), ('sh_crates', 36, 23), ('fw_wood', 6, 29), ('fw_sled', 11, 30), ('fw_rack', 2, 24), ('x_boulder_ice', 21, 30), ('x_boulder_ice', 27, 31), ('lm_pylon', 29, 20) if 0 else ('fw_hole', 24, 23), ('hb_boxes', 18, 24), ('pf_pcsign', 14, 21)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
