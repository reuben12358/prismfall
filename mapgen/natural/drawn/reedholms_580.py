"""The Reedholms (580).  The idea: it is all water.  The land is eight low islands of reed and wood, and the road is planks from one to the next, laid again every spring where
the river has left room for them.  Eel fences stand out in the channels.  Over the north end hangs the dam.  0 the islands, 4 the top of the dam."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-89| 0 ~*110
// ----- the shores: north bank, west bank, east bank
0-7| 34 #*76
8-9| 38 #*18 62 #*48
10-11| 40 #*12 72 #*8 86 #*24
12-13| 104 #*6
0-9| 0 #*34
0-7| 22 ~*6
10-13| 0 #*12
14-26| 0 #*8
27-33| 0 #*10
34-42| 0 #*9
50-56| 0 #*10
57-63| 0 #*7
64-78| 0 #*12
79-89| 0 #*9
84-89| 9 #*13
14-33| 102 #*8
34-41| 104 #*6
50-60| 96 #*14
61-70| 100 #*10
71-89| 104 #*6
84-89| 40 #*20 82 #*22
86-89| 60 #*8
// ----- 1, under the dam
14-15| 11 .*12
16-21| 10 .*14
22-24| 11 .*12
25-26| 12 .*8
20-24| 19 #*4
22-24| 8 #*4
// ----- 2, the island with the wet stone
12| 47 #*7
13-14| 44 #*13
15-19| 42 .*15
16-20| 40 .*4
20-22| 39 .*17
23-24| 40 .*12
17-20| 51 #*6
15| 48 .*5
15| 42 ## 53 #*4
// ----- 3, the west bank
38-41| 9 .*13
34-37| 10 .*12
42-46| 0 .*23
47-49| 4 .*19
50-52| 8 .*13
53-55| 9 .*9
34-37| 18 #*4
50-53| 7 ##
38-40| 5 .*6
// ----- 4, the smoke hut
33-34| 34 .*15
35-37| 30 .*21
38-41| 28 .*23
42-46| 27 .*25
47-49| 28 .*22
50-52| 31 .*18
53-55| 35 .*13
56| 38 .*8
47-52| 32 #*8
53-54| 36 ####
35-37| 47 ####
33-35| 34 #*4
// ----- 5, the heron's
35| 66 .*5
36-37| 63 .*12
38-41| 61 .*17
42-47| 60 .*20
48-50| 61 .*16
51-54| 63 .*13
55-58| 65 .*9
59-60| 66 .*7
51-56| 71 #*5
36-38| 72 #*4
46-49| 73 #*4
// ----- 6, the east bank
33-35| 92 .*10
36-41| 84 .*20
42-47| 82 .*28
48-49| 84 .*20
50-53| 98 .*10
54-55| 99 .*5
56| 99 ...
36-37| 98 #*6
48-50| 85 #*9
// ----- 7, up the inlet
17| 92 .*6
18-21| 90 .*11
22-26| 91 .*11
18-22| 98 #*4
// ----- 8, the veil's bank
64-66| 6 .*14
67-69| 4 .*18
70-73| 3 .*18
74-76| 6 .*14
77| 8 .*9
74-77| 16 #*5
66-67| 4 ##
// ----- 9, the south island
64-65| 62 .*12
66-69| 60 .*17
70-74| 59 .*20
75-77| 61 .*17
78| 64 .*11
66-70| 72 #*6
70-72| 58 ###
// ----- the road
43-45| 0 _*22
43-45| 30 _*21
43-45| 61 _*18
43-45| 85 _*25
34-43| 13 ___
46-54| 13 ___
15-24| 16 ___
35-43| 46 ___
46-58| 67 ___
35-42| 95 ___
65-67| 13 ___
67-71| 11 ___
42| 40 __
// ----- long grass
20-22| 12 "*4
47-49| 16 "*6
47-50| 42 "*6
19-21| 44 "*6
39-41| 62 "*6
19-22| 92 "*5
51-53| 100 "*3
67-69| 62 "*8
74-76| 6 "*5
// ----- hedges
47| 6 hhh
38| 32 hhh
42| 87 .
46| 95 hhhh
70| 14 hh
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(110, 90, 52, rock('grey'), "0-89| 0", COVER, KEY, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('auto', 'Packed Snow', 'pf')], steps='grey', tall=8331, shade='s', hedge='snow', ground=10395)
for i in range(4): h.raise_(4 - i, h.box(0, 0, 33 + i, 10 + i))                                         # the dam, and the water behind it
h.settle(); fall = [(x, y) for x in (24, 25, 26) for y in range(10, 14)]
h.wet &= (h.ht == 0) | (h.ht == 4) & (np.arange(90)[:, None] < 9)
W1 = RC.vauto('rejuvenation', 'Waterfall (1)', 0)
h.raws += [(0, x, y, W1 + 0) for x, y in fall] + [(z, x, y, 0) for x, y in fall for z in (1, 2)]
for x0, y0, x1, y1 in ((16, 25, 18, 35), (21, 43, 29, 45), (45, 23, 47, 34), (51, 43, 60, 45), (79, 43, 84, 45), (95, 26, 97, 34), (13, 55, 15, 65), (67, 59, 69, 65), (62, 48, 63, 51), (28, 40, 28, 41), (52, 72, 59, 73), (40, 56, 41, 60)): h.planks(x0, y0, x1, y1, 'pier')
h.put('pf_minemouth', 17, 11); h.raws += [(1, 18, 13, 22778), (2, 18, 13, 0)]; h.house('wb_smoke', 40, 41); h.house('wb_hut', 91, 41)
def weir(*pts):
    for x, y in pts: h.raws.append((1, x, y, K.P1('fw_pal_h')))
weir(*[(x, 38) for x in range(23, 27)], *[(x, 40) for x in range(22, 25)], *[(x, 48) for x in range(53, 58)], *[(x, 50) for x in range(54, 59)], *[(x, 37) for x in range(53, 59)], *[(x, 52) for x in range(80, 85)], *[(x, 30) for x in range(60, 66)], *[(x, 32) for x in range(62, 69)])
R = ['fw_reeds0', 'fw_reeds1']
for i, (x, y) in enumerate(((9, 20), (24, 17), (24, 18), (23, 22), (12, 26), (20, 26), (38, 20), (38, 21), (57, 16), (57, 17), (56, 21), (43, 24), (53, 23), (21, 36), (23, 41), (23, 46), (22, 48), (21, 50), (18, 54), (8, 53), (29, 36), (27, 39), (26, 46), (27, 48), (30, 51), (34, 54), (48, 53), (49, 51), (51, 47), (52, 41), (51, 36), (60, 39), (62, 36), (59, 46), (60, 50), (62, 53), (64, 57), (74, 57), (76, 53), (77, 49), (80, 46), (79, 41), (76, 37), (83, 39), (81, 44), (83, 48), (91, 34), (89, 19), (89, 21), (90, 25), (102, 27), (98, 52), (97, 50), (20, 65), (22, 68), (21, 72), (20, 74), (61, 65), (59, 68), (58, 74), (60, 77), (75, 78), (78, 76), (79, 72), (77, 67), (32, 34), (49, 34))):
    land = [(abs(a - x) + abs(b - y), a, b) for a in range(x - 3, x + 4) for b in range(y - 3, y + 4) if 0 <= a < 110 and 1 <= b < 90 and h.c[b, a] == '.' and not h.wet[b, a]]        # their feet are on the bank
    if land: _, a, b = min(land); h.put(R[i % 2], a, b - 1)
for n, x, y in (('lm_pylon_off', 13, 11), ('lm_pylon', 21, 11), ('pf_signpost', 15, 18), ('pf_wlamp', 20, 15), ('pf_wlamp', 37, 40), ('pf_signpost', 44, 41), ('fw_rack', 34, 40), ('fw_rack', 48, 39), ('hb_barrel2', 44, 38), ('hb_fish', 34, 47), ('fw_brazier', 36, 39), ('fw_smoke_w', 41, 34), ('pf_signpost', 8, 42), ('pf_wlamp', 94, 40), ('fw_wood', 95, 40), ('fw_brazier', 88, 40), ('fw_rack', 99, 40),
                ('fw_boat', 24, 41), ('hb_boat1', 55, 46), ('hb_boat2', 80, 47), ('fw_boat', 60, 52), ('hb_boat3', 50, 74), ('hb_boat1', 30, 60), ('fw_boat', 33, 27), ('hb_boat2', 72, 27), ('fw_boat_over', 6, 45), ('pf_wlamp', 13, 69), ('x_boulder_grey', 45, 13), ('x_boulder_grey', 97, 24), ('x_boulder_grey', 74, 40), ('fw_floe0', 30, 18), ('fw_floe1', 68, 20), ('fw_floe0', 45, 66), ('fw_floe1', 88, 62), ('fw_floe0', 28, 76), ('pf_sigpole', 60, 41), ('fw_stone', 22, 42), ('fw_stone', 52, 42)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
