"""Frostwick (570).  The idea: a frozen brook is the border, and the village is on both sides of it.  It comes over the bank in the north as one sheet of ice and runs down the
middle to the sea; the west bank lives in its trees like Elowen, the east bank under whale ribs like Isenmar, and two bridges have made it one place.
0 the village, 2 the loft's bank, 4 the road north."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-47| 0 #*60
// ----- the road north, the loft
0-10| 26 .*3
0-2| 27 ....
9-12| 2 .*24
12-15| 8 .*5
// ----- the west bank
15-22| 4 .*10
21-29| 3 .*26
10-22| 25 .*4
29-34| 1 .*28
34-44| 1 .*28
35| 4 ...
45-47| 4 ...
// ----- the east bank
11-14| 34 .*17
14-18| 34 .*22
18-22| 34 .*24
22-29| 34 .*24
22-26| 58 ..
29-44| 34 .*24
// ----- the brook
0-5| 29 ~*4
10| 29 ~*4
11-13| 29 ~*5
14-19| 30 ~~~~
20-28| 29 ~*5
29-33| 30 ~~~~
34-40| 29 ~~~~
41-45| 29 ~*5
// ----- the sea
46| 0 %*4 7 %*53
47| 0 %*4 7 %*53
45| 0 %%% 9 %*20 34 %*26
44| 0 %% 42 %*18
43| 0 % 52 %*8
41-42| 54 %*5
// ----- streets
0-23| 26 ___
10-11| 4 _*9
10-24| 9 ___
23-25| 9 _*20
23-25| 34 _*25
22-26| 56 _*4
24-37| 12 ___
35-36| 4 _*11
35-47| 4 ___
36-37| 14 _*15
36-37| 34 _*22
25-37| 44 __
35| 54 ___
22| 18 ___ 39 ___ 47 ___
// ----- the square
26-28| 17 _*10
// ----- wood left standing inside the village
14-16| 14 #*8
11-13| 53 #*6
31-33| 19 #*6
39-42| 18 #*9
41-43| 47 #*4
12-13| 41 #*4
12-14| 36 #*4
41-43| 10 #*6
// ----- hedges, gardens
22| 14 hhh
38| 8 hhh
30| 3 hhhh
19-20| 53 "" 
27| 35 hhhh
28| 47 hhhh
38| 36 hhhh
29| 18 .
40-41| 36 "*6
17-19| 54 .
// ----- trees by hand
19| 5 T
28| 4 P
18| 35 P
33| 26 P
33| 15 .
27| 53 .
41| 5 P
31| 9 P
40| 32 .
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(60, 48, 52, rock('ice'), "0-47| 0", COVER.replace('19-20| 53 "" \n', ''), KEY, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Sea deep', 'rejuvenation'))
for i in range(2): h.level(2 - i, (0, 25 + i, 12 + i))
for i in range(4): h.level(4 - i, (9 - i, 24 + i, 4 + i), (25 - i, 59, 6 + i))
h.level(5, (34, 59, 3)); h.level(6, (36, 59, 2)); h.settle()
h.flight(26, 6, 3, 4, 'ice'); h.flight(9, 12, 3, 2, 'ice'); h.put('fw_fall', 29, 5)
h.planks(28, 23, 34, 25, 'pier'); h.planks(28, 36, 33, 37, 'pier')
h.house('pf_g_tree6_ice', 5, 9); h.house('wb_inn', 19, 21); h.house('wb_long', 40, 21); h.house('wb_smoke', 48, 21); h.house('wb_pc', 6, 34); h.house('wb_hut', 16, 34); h.house('wb_smoke', 40, 34); h.house('wb_hut', 48, 35); h.house('wb_short', 55, 34); h.put('wb_gate', 54, 21)
for y in [*range(10, 21), *range(28, 41)]: h.tile('fw_pal_v', (58, y))
for n, x, y in (('pf_g_tree4_ice', 14, 3), ('pf_g_tree4_ice', 1, 14), ('pf_g_tree2_ice', 23, 28), ('fw_stall_e', 18, 26), ('fw_stall_i', 37, 25), ('fw_stone', 23, 24), ('fw_brazier', 21, 24), ('fw_brazier', 25, 24), ('fw_brazier', 30, 31), ('fw_brazier', 52, 21), ('fw_brazier', 55, 27),
                ('fw_ban_e', 13, 22), ('fw_ban_e', 27, 21), ('fw_ban_i', 35, 21), ('fw_ban_i', 45, 21), ('pf_wlamp', 25, 19), ('pf_wlamp', 7, 20), ('pf_wlamp', 35, 32), ('pf_wlamp', 15, 37), ('pf_wlamp', 51, 24), ('pf_wlamp', 8, 11), ('pf_signpost', 22, 21), ('pf_signpost', 43, 21), ('pf_signpost', 53, 25), ('pf_signpost', 8, 43), ('pf_pcsign', 10, 35), ('gw_rack', 11, 9), ('gw_spool', 15, 9), ('gw_cocoons', 18, 9),
                ('fw_rack', 53, 37), ('fw_rack', 56, 37), ('hb_fish', 50, 37), ('fw_wood', 35, 35), ('fw_wood', 21, 34), ('fw_sled', 47, 26), ('fw_sled', 22, 38), ('fw_boat_over', 12, 39), ('fw_boat', 55, 42), ('fw_boat', 20, 45), ('fw_hole', 31, 16), ('fw_hole', 32, 18), ('fw_smoke_w', 56, 26), ('fw_smoke_w', 41, 27), ('sh_crates', 42, 24), ('hb_barrel2', 52, 32), ('hb_barrels', 46, 20), ('fw_wood', 25, 22), ('x_boulder_ice', 25, 12), ('x_boulder_ice', 34, 11), ('fw_floe0', 14, 47), ('fw_floe1', 38, 46)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
