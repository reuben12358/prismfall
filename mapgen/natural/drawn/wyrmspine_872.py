"""The Wyrmspine (872).  The idea: Ashkaar's right.  There's a row of humps along the middle of the mountain, evenly spaced, biggest in the middle and tapering to a tail, and the only way
up is between two of them.  Everything north of it is its back and everything south's its belly, which is why the springs are warm.  0 the belly, 4 the back, 8 the roost."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-59| 0 #*108
// ----- the roost, and the last gate
0-8| 71 .*9
8-18| 63 .*30
10-14| 89 .*7
// ----- the nest shelf
10-14| 19 .*7
12-19| 12 .*32
// ----- the back
23-35| 34 .*44
23-34| 68 .*32
26-31| 90 .*8
24-32| 56 .*14
// ----- the belly
44-52| 0 .*46
42-55| 32 .*34
43-56| 58 .*28
48-55| 78 .*28
42-50| 86 .*14
// ----- the hot springs
43-44| 45 ~*8
45-46| 43 ~*13
47-50| 43 ~*15
51-52| 42 ~*17
53| 46 ~*12
45-46| 47 .....
54| 53 ~*5
// ----- the road
0-18| 73 _*5
24-37| 73 _*5
33-35| 64 _*14
35-45| 64 _*5
45-49| 0 _*40
47-50| 38 _*8
47-50| 57 _*12
30-32| 40 _*36
24-30| 36 ____
14-18| 36 ____
14-15| 18 _*20
// ----- what's melted through
16-18| 78 "*9
11-13| 64 "*6
16-18| 18 "*7
27-29| 80 "*8
25-27| 44 "*7
33-34| 42 "*7
50-51| 6 "*9
44-45| 24 "*7
53-54| 80 "*9
44-46| 90 .
53-54| 34 "*7
// ----- drift
20| 14 hhhh
9| 80 hhhh
35| 50 hhh
43| 12 hhhh
56| 60 hhh
'''
h = Sketch(108, 60, 52, rock('basalt'), "0-59| 0", COVER, {}, wood=['x_tree_snow', 'x_pine_snow', 'x_pine_snow'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf')], steps='basalt', tall=8331, shade='s', hedge='snow', ground=10395)
Y, X = np.mgrid[0:60, 0:108]
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(107, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 9, 40), (10, 34, 39), (35, 50, 38), (51, 82, 37), (83, 95, 36), (96, 107, 34)); scarp(8, 4, (0, 25, 21), (26, 90, 19), (91, 107, 17)); h.settle()
EDGE = lambda x: 40 if x < 10 else 39 if x < 35 else 38 if x < 51 else 37 if x < 83 else 36 if x < 96 else 34
def hump(cx, rx, n):
    """one of its back-bones: steep to the south, long to the north"""
    e = EDGE(cx)
    for i in range(n):
        r = rx - i * 1.5; m = ((X - cx) / r) ** 2 + ((Y - (e - .6 - i * .3)) / np.where(Y < e - 1, r * .62, r * .34 + .8)) ** 2 <= 1
        h.raise_(5 + i, ND.binary_opening(np.pad(m, 6, mode='edge'), np.ones((3, 3)))[6:-6, 6:-6])
for cx, rx, n in ((4, 4.5, 2), (15, 5.5, 3), (28, 7, 4), (43, 7.6, 4), (57.5, 6, 3), (76.5, 6.6, 4), (90, 5.6, 3), (102, 4.6, 2)): hump(cx, rx, n)
h.ridges = True; h.settle(); h.wild &= np.isin(h.ht, (0, 4, 8)); h.wet &= h.ht == 0
h.flight(36, 19, 4, 4, 'basalt'); h.flight(73, 19, 5, 4, 'basalt'); h.flight(64, 37, 5, 4, 'basalt'); h.planks(43, 47, 58, 50, 'pier')
for n, x, y in (('gt_tower', 69, 1), ('gt_tower', 79, 1), ('pf_signpost', 71, 6), ('pf_signpost', 9, 46), ('pf_signpost', 41, 45), ('pf_shrine', 49, 42) if 0 else ('fw_stone', 49, 43), ('sh_campfire', 53, 30), ('wr_tent_bone', 49, 29) if 0 else ('fw_wood', 57, 30), ('fw_rack', 46, 28) if 0 else ('fw_rack', 59, 27), ('pf_minemouth', 88, 41), ('fw_skull', 21, 11), ('fw_skull', 92, 11), ('fw_skull', 84, 49), ('pf_logbench', 56, 33) if 0 else ('fw_log_m', 92, 30),
                ('x_boulder_basalt', 14, 18), ('x_boulder_basalt', 41, 12), ('x_boulder_basalt', 66, 17), ('x_boulder_basalt', 90, 13), ('x_boulder_basalt', 37, 33), ('x_boulder_basalt', 87, 24), ('x_boulder_basalt', 80, 32), ('x_boulder_basalt', 58, 44), ('x_boulder_basalt', 60, 52), ('x_boulder_basalt', 34, 44), ('x_boulder_basalt', 97, 51), ('x_boulder_basalt', 14, 45), ('x_boulder_basalt', 78, 47), ('fw_drift0', 27, 13), ('fw_drift1', 60, 26), ('fw_drift2', 100, 53), ('fw_drift0', 22, 50), ('fw_drift1', 74, 51)): h.put(n, x, y)
for x, y in ((70, 9), (80, 9), (70, 14), (80, 14), (33, 14), (42, 15), (22, 12), (40, 26), (52, 26), (70, 26), (80, 26), (92, 28), (61, 42), (71, 42), (32, 43), (20, 43), (6, 43), (82, 52), (93, 48)): h.put('fw_brazier', x, y)      # the roost-poles, lit
h.raws += [(1, 89, 43, 22778), (2, 89, 43, 0)]
for x, y in ((46, 43), (51, 44), (45, 46), (55, 46), (43, 51), (48, 52), (54, 52), (58, 51)): h.raws += [(2, x + i, y + j, int(K.STAMPS['fw_smoke_w']['layers'][z][j][i])) for z in range(3) for j in range(K.STAMPS['fw_smoke_w']['h']) for i in range(K.STAMPS['fw_smoke_w']['w']) if K.STAMPS['fw_smoke_w']['layers'][z][j][i]]
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
