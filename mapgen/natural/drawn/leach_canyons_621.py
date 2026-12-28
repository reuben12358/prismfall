"""The Leach Canyons (621).  The idea: a red gorge with a wood living along the bottom of it.  The trees keep to the water; everything the river doesn't reach is rock.
0 the floor of the gorge, up to 4 its walls, and more of the same wood on top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 #*80
// ----- in from the Stones
0-3| 37 .*7
4-10| 25 .*38
5-10| 60 .*6
// ----- the clean spring
4-10| 64 .*10
4-7| 66 ~*7
8-9| 67 ~*5
// ----- down the east side
11-19| 61 .*5
18-30| 44 .*24
21-29| 66 .*9
31-36| 38 .*23
37-43| 51 .*7
// ----- the west side
19-31| 7 .*18
25-34| 22 .*18
26-30| 38 .*8
18-20| 30 .*10
// ----- the bottom of the gorge
42-52| 0 .*32
42-52| 44 .*22
44-55| 30 .*20
53-55| 52 .*11
// ----- the river
14-17| 33 ~~~
18-20| 33 ~~~
21-23| 32 ~*5
24-25| 31 ~*7
26-30| 29 ~*9
31-34| 28 ~*11
35-36| 29 ~*12
37-39| 31 ~*13
40-43| 32 ~*14
44-46| 33 ~*13
47-52| 34 ~*13
53-55| 36 ~*10
// ----- the wood along it
31-34| 22 &*6
35-37| 41 &*5
31-33| 39 &*4
22-25| 27 &*4
21-24| 38 &*5
42-46| 26 &*6
43-45| 46 &*4
8-10| 40 &*7
4-6| 36 .
26-29| 8 &*4
42-44| 0 &*6
33-35| 52 &*8
50-52| 9 .
51-52| 30 &&&
// ----- what grows
21-24| 49 r*8
45-47| 13 r*8
44-46| 54 r*6
31-33| 44 r*6
20-22| 14 r*5
5-7| 48 r*6
'''
KEY = dict(r='tg_rust')
G4 = [[23799, 23800], [23801, 23802]]
h = Sketch(80, 56, 60, rock('rust'), "0-55| 0", COVER, KEY, wood=['x_tree_rust', 'x_pine_rust', 'x_tree_rust'], wood2={'&': ['x_tree_rust', 'x_pine_rust']}, water=('auto', 'Still water', 'rejuvenation'), steps='rust', shade='e', hedge='rust', ground=G4)
g = h.c != '#'; g[12:18, 33:36] = False; valley(h, 4, g); h.ridges = True; h.settle(); h.wild = (h.c == '#') & (h.ht >= 4)
h.wet[14:18] &= (np.arange(80)[None] > 32) & (np.arange(80)[None] < 36)
h.planks(28, 27, 39, 29, 'pier'); h.planks(33, 48, 47, 51, 'pier')
h.put('pf_minemouth', 9, 16); h.put('pf_minemouth', 47, 15); h.put('gt_tower', 67, 16); h.house('cv_little', 70, 27) if 'door' in K.STAMPS['cv_little'] else h.put('cv_little', 68, 21)
h.lay(621, 46, 20, 68, 28, only=['cv_rail_h', 'cv_pump'])
for n, x, y in (('pf_signpost', 44, 6), ('pf_signpost', 7, 47), ('pf_signpost', 54, 51), ('pf_shrine', 62, 5), ('hb_crates4', 11, 25), ('wr_bonecart', 62, 50), ('hb_barrels', 64, 50), ('fw_wood', 56, 30), ('fw_wood', 58, 31), ('hb_barrel2', 74, 26), ('pf_wlamp', 65, 26), ('x_boulder_rust', 57, 9), ('x_boulder_rust', 30, 6), ('x_boulder_rust', 20, 28), ('x_boulder_rust', 45, 27), ('x_boulder_rust', 18, 43), ('x_boulder_rust', 50, 47), ('nt_log', 29, 47), ('hb_boat1', 38, 44), ('eb_wheel0', 38, 25), ('cv_cart', 60, 25), ('pf_signpost', 61, 44) if 0 else ('hb_cask', 73, 27)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
