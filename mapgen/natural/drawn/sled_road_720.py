"""The Thane's Sled-Road (720).  The idea: the coast is on your right hand and there isn't one on your left.  The road runs along the edge of the frozen sea: woods to the south, then
the packed road, then blue ice as far as the ridge where it breaks, then black water.  One lane goes out across it to a ship that didn't get home.  0 the ice and the road, 4 the land."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-71| 0 #*140
// ----- the frozen sea
0-9| 53 %*66
10-12| 55 %*62
13-14| 53 .*66
15-25| 53 ~*64
11-12| 58 .*7 80 .*8 108 .*6
13| 66 %*7 114 %*4
14| 58 ~*8 74 ~*10 104 ~*6
26-28| 53 ~~~ 84 ~~~
26-27| 86 ~*30
// ----- the wreck, and the lane out to it
4-13| 88 .*16
2-4| 94 .*8
14-27| 93 .*7
// ----- up to Stillwater
0-20| 28 .*11
13-20| 31 .*13
// ----- the road's own ground
26-42| 0 .*140
22-26| 56 .*28
23-27| 86 .*22
43-45| 6 .*8
// ----- the way to the east shelf
12-19| 121 .*9
24-29| 121 .*9
// ----- pockets in the coast
43-51| 34 .*13
43-46| 53 .*10
43-51| 68 .*13
43-50| 95 .*10
43| 126 .*8
// ----- the river, and its ice
23-32| 107 ~*9
33-39| 108 ~*7
40-55| 106 ~*8
// ----- the road
34-38| 0 _*140
0-34| 32 _*5
14-33| 95 ___
17-34| 125 ___
39-48| 101 ___
39-48| 41 ___
// ----- what grows
30-32| 8 "*9
28-31| 45 "*8
40-42| 52 "*10
40-41| 84 "*9
27-30| 88 "*5
29-31| 118 "*6
46-48| 36 "*5
46-48| 73 "*6
16-18| 38 "*5
// ----- hedges
29| 20 hhhh
43| 53 hhhh
42| 20 hhhh
24| 57 hhh
32| 100 .
'''
KEY = dict()
h = Sketch(140, 72, 52, rock('ice'), "0-71| 0", COVER, KEY, wood=['x_pine_snow', 'x_tree_snow', 'x_pine_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Sea deep', 'rejuvenation'))
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(139, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 25, 24), (26, 47, 21), (48, 49, 21)); scarp(4, 4, (121, 139, 20)); h.level(5, (0, 24, 14)); h.level(6, (0, 23, 13)); h.level(5, (133, 139, 14))
def south(top, n, *boxes):
    for i in range(n):
        for a, b, y in boxes: h.raise_(top - i, h.box(max(0, a - i), y - i, min(139, b + i), 71))
south(2, 2, (0, 4, 46), (0, 31, 48), (83, 93, 48), (83, 104, 54), (116, 139, 46)); h.settle(); h.wet &= h.ht == 0
h.flight(32, 21, 5, 4, 'ice'); h.flight(125, 20, 3, 4, 'ice'); h.planks(106, 33, 116, 39, 'pier')
h.house('wb_long', 63, 27); h.house('wb_hut', 75, 27); h.house('wb_hut', 88, 29) if 0 else None
for n, x, y in (('fw_boat_over', 99, 7), ('pf_anchor', 97, 4), ('lm_mast', 91, 3), ('wr_tower_wreck', 93, 9), ('sh_crates', 101, 10), ('fw_wood', 90, 12), ('fw_skull', 99, 13), ('pf_signpost', 30, 29), ('pf_signpost', 9, 39), ('pf_signpost', 131, 39), ('fw_brazier', 78, 29), ('fw_brazier', 94, 29), ('fw_brazier', 10, 40), ('fw_brazier', 132, 40), ('fw_brazier', 126, 13), ('fw_rack', 80, 25), ('fw_rack', 70, 25), ('fw_wood', 57, 27), ('fw_sled', 81, 28), ('fw_sled', 46, 39), ('fw_sled', 116, 40), ('wr_bonecart', 26, 34) if 0 else ('wr_bonecart', 87, 40), ('wr_sledfort', 44, 32), ('wr_sledfort', 65, 38) if 0 else ('wr_sledfort', 92, 40), ('wr_sledfort', 127, 32),
                ('fw_hole', 60, 21), ('fw_hole', 71, 20), ('fw_hole', 80, 22), ('fw_crack0', 66, 17), ('fw_crack1', 84, 18), ('fw_crack0', 104, 19), ('fw_crack1', 57, 18), ('fw_hole', 104, 24), ('x_boulder_ice', 55, 12), ('x_boulder_ice', 60, 11), ('x_boulder_ice', 73, 11), ('x_boulder_ice', 76, 13), ('x_boulder_ice', 84, 11), ('x_boulder_ice', 106, 12), ('x_boulder_ice', 113, 13), ('x_boulder_ice', 88, 17), ('x_boulder_ice', 73, 18), ('x_boulder_ice', 110, 17), ('bs_stack', 62, 3), ('bs_arch', 72, 4), ('bs_stack2', 110, 4), ('fw_floe0', 58, 7), ('fw_floe1', 80, 3), ('fw_floe0', 84, 9), ('fw_floe1', 106, 9), ('fw_floe0', 67, 10),
                ('fw_stone', 2, 33), ('fw_stone', 18, 33), ('fw_stone', 50, 33), ('fw_stone', 70, 33), ('fw_stone', 90, 33), ('fw_stone', 118, 33), ('fw_stone', 136, 33), ('fw_ban_i', 121, 38) if 0 else ('fw_ban_i', 40, 3), ('fw_ban_i', 29, 3)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
