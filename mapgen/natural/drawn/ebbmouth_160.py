"""Ebbmouth (160).  The idea: everything here faces the water.  The Ebb comes down through the middle of the town past two mills, under two bridges, and opens into a harbour with
a timber quay round three sides of it; the streets are only the ways between one landing and the next.  0 the town, 2 the net-menders' bank, 4 the hill."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-53| 0 #*60
// ----- the net-menders' bank
8-11| 2 .*22
2| 6 .
// ----- the towpath
0-15| 27 .*5
13-19| 18 .*14
// ----- the west town
19-26| 18 .*16
21-25| 3 .*17
25-34| 2 .*28
31-37| 24 .*6
35-41| 2 .*28
36-50| 4 .*25
44-53| 10 .*18
// ----- the east bank
7-9| 38 .*14
10-13| 38 ..
14-20| 38 .*19
14-17| 53 .*6
21-36| 37 .*20
27-36| 36 .
34-37| 54 .*6
37-52| 48 .*10
// ----- the Ebb
0-18| 32 ~*6
19-26| 34 ~~~~
27| 32 ~*5
28-36| 30 ~*6
// ----- the harbour
37-38| 30 ~*17
39-42| 31 ~*22
43-46| 31 ~*17
47-50| 30 ~*17
51-53| 28 ~*18
// ----- streets
16-17| 19 _*13
14-31| 19 ___
28-30| 8 _*22
21-28| 6 ___
22-28| 13 ___
26-28| 27 ___
30-53| 21 ___
36-37| 8 _*13
31-36| 16 __
44-45| 6 _*15
9-10| 5 _*17
11| 19 ___
28-30| 36 _*21
16-30| 39 ___
16-17| 38 _*16
14-16| 45 ___
27-28| 51 ___
30-37| 54 ___
35-36| 54 _*6
7-16| 41 __
// ----- wood inside the town
16-19| 1 #*3
31-34| 14 .
38-39| 11 #*9
40-43| 11 #*4
46-49| 13 #*7
22-24| 41 #*4
19-23| 53 #*7
38-41| 57 ###
43| 11 .
// ----- gardens
26-27| 21 fff
31| 30 .
33| 38 hh
18| 43 hhhh
12| 38 .
18| 21 .
46| 5 hhh
50| 9 hhh
9| 24 .
// ----- trees by hand
33| 19 P
25| 4 P
39| 4 T
32| 24 .
43| 58 P
51| 50 P
21| 38 P
34| 37 P
47| 9 T
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow', f=['fw_drift0', 'fw_drift1'])
h = Sketch(60, 54, 52, rock('basalt'), "0-53| 0", COVER, KEY, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('auto', 'Packed Snow', 'pf')], steps='basalt', tall=8331, shade='s', hedge='snow', ground=10395)
for i in range(2): h.level(2 - i, (0, 24 + i, 12 + i))
for i in range(4): h.raise_(1 + i, h.box(46 + i, 0, 59, 7 - i)); h.raise_(1 + i, h.box(53 + i, 0, 59, 12 - i))
h.settle(); h.flight(19, 12, 3, 2, 'basalt')
h.planks(28, 0, 31, 15, 'pier'); h.planks(31, 16, 38, 17, 'pier'); h.planks(29, 28, 36, 30, 'pier')
h.planks(26, 37, 31, 41, 'pier'); h.planks(28, 42, 30, 49, 'pier'); h.planks(36, 37, 47, 38, 'pier'); h.planks(37, 39, 38, 44, 'pier'); h.planks(43, 39, 44, 43, 'pier'); h.planks(48, 41, 53, 42, 'pier'); h.planks(48, 43, 49, 50, 'pier')
for n, x, y in (('wb_short', 6, 8), ('wb_hut', 14, 8), ('wb_pc', 7, 20), ('wb_long2', 14, 21), ('wb_inn', 28, 25), ('wb_long3', 9, 35), ('wb_smoke', 7, 43), ('wb_hut', 27, 36), ('wb_short', 42, 6), ('wb_inn', 46, 13), ('wb_long3', 52, 26)): h.house(n, x, y)
h.lay(160, 40, 30, 54, 36, skip={4852, 4853, 4854})
for n, x, y in (('eb_wheel1', 34, 2), ('eb_wheel1', 31, 32), ('eb_intake', 26, 37), ('df_sluice', 33, 19), ('df_sluice', 36, 19), ('fw_stall_i', 10, 25), ('fw_stall_e', 14, 24), ('fw_stall_i', 17, 31), ('pf_beacon', 23, 26), ('pf_beacon', 38, 31), ('fw_brazier', 12, 22), ('fw_brazier', 31, 26), ('fw_brazier', 49, 14), ('fw_brazier', 4, 29), ('pf_wlamp', 24, 32), ('pf_wlamp', 25, 41), ('pf_wlamp', 18, 14), ('pf_wlamp', 38, 12), ('pf_wlamp', 38, 25), ('pf_wlamp', 24, 47), ('pf_wlamp', 53, 44),
                ('pf_signpost', 30, 1), ('pf_signpost', 22, 16), ('pf_signpost', 24, 45), ('pf_signpost', 26, 37), ('pf_signpost', 27, 39), ('pf_signpost', 57, 34), ('pf_pcsign', 9, 21), ('hb_banner', 48, 14), ('fw_ban_i', 43, 14), ('sh_crates', 25, 10), ('sh_crates', 18, 6), ('fw_sled', 16, 9), ('fw_rack', 8, 45), ('fw_rack', 10, 45), ('fw_rack', 15, 32), ('fw_rack', 17, 51), ('fw_boat_over', 9, 48), ('fw_boat_over', 25, 47), ('hb_barrel2', 25, 44), ('hb_barrels', 27, 45),
                ('hb_boat2', 39, 41), ('hb_boat1', 34, 41), ('hb_boat3', 45, 41), ('hb_boat2', 40, 45), ('fw_boat', 33, 47), ('fw_boat', 43, 49), ('hb_boat4', 49, 39), ('hb_boat1', 50, 43), ('pf_sigpole', 52, 35), ('hb_tubs', 53, 49), ('fw_smoke_w', 7, 36), ('fw_smoke_w', 54, 18), ('fw_wood', 12, 45), ('fw_wood', 47, 20), ('bs_stack2', 30, 50), ('fw_floe0', 35, 51), ('fw_floe1', 41, 52)):
    if n in K.STAMPS: h.put(n, x, y)
    else: print('no', n)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
