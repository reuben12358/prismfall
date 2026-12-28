"""The Drownings (821).  The idea: you can still see the street plan.  It's roofs, only the tops of them, in two dead straight rows with an avenue of open water down the middle, starting at
the bottom of the stair as if you could walk on down it; and the plank ways go round them because boats kept hitting chimneys.  0 the sea and its beaches, 3 the grass, 5 the cliff."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-67| 0 ~*84
// ----- under the Stair
0-13| 22 .*39
4-10| 26 ##
3-10| 54 ####
14-18| 22 s*28
16-19| 20 s*20
13-15| 49 sssss
// ----- Underveil's side
37-52| 0 .*12
36-53| 0 ssss
38-53| 9 s*7
41-47| 14 sssss
44-53| 0 .*10
52-54| 5 s*7
55-61| 9 s*9
57-60| 17 sss
// ----- the middle island
42-54| 25 s*28
44-52| 27 .*25
53-54| 30 s*20
44-45| 25 ##
50-53| 25 ####
42-44| 42 s*10
// ----- the east shore
9-55| 63 .*21
12-20| 60 ssss
20-36| 61 sss
30-36| 60 sss
36-55| 58 s*5
44-46| 53 s*6
44-54| 56 s*6
9-10| 64 s*9
10-54| 74 #*10
22-36| 66 ##
37-47| 67 ##
24-30| 71 ###
53-55| 63 s*11
// ----- the sea on the far side of it
0-8| 61 ~*23
27-41| 82 ~~
54-57| 74 ~*10
// ----- the ways
0-14| 40 _*5
10-52| 63 .
44-46| 27 _*26
45-47| 0 _*13
18-44| 64 ___
44-46| 58 _*9
// ----- what grows
3-5| 34 "*5
3-5| 47 "*5
48-50| 31 "*7
48-50| 44 "*7
39-41| 3 "*6
49-51| 3 "*6
26-28| 68 "*3
48-51| 60 .
48-50| 61 "*5
12-14| 72 .
// ----- odds and ends
2| 34 ffff
7| 46 ffff
20| 68 ffff
43| 6 ffff
'''
KEY = dict(f=[4939, 4941, 5639])
h = Sketch(84, 68, 55, rock('sand'), "0-67| 0", COVER, KEY, wood=['nt_teal_a', 'nt_pine_a'], water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='sand')
for i in range(4): h.raise_(4 - i, h.box(26 - i, 0, 57 + i, 10 + i))
h.settle(); h.wet &= h.ht == 0; h.sand &= h.ht == 0; h.flight(40, 10, 5, 4, 'sand')
P = 'pier'; ARCH = ['lb_gate']
h.planks(20, 19, 24, 47, P); h.planks(5, 19, 24, 21, P); h.planks(5, 19, 9, 38, P); h.planks(17, 44, 26, 47, P); h.planks(29, 18, 33, 28, P); h.planks(53, 44, 59, 47, P); h.planks(9, 51, 11, 56, P)
h.clear(71, 25, 77, 43); h.put('lighthouse', 72, 26); h.house('wh_e', 71, 17) if 0 else h.lay(821, 65, 12, 76, 17, only=ARCH) if ARCH else None
def roof(n, x, y, k):
    """a house the sea's had: the first k rows of it, and the rest under water"""
    S = K.STAMPS[n]
    for j in range(k):
        for i in range(S['w']):
            t = [int(S['layers'][z][j][i]) for z in range(3)]; t = [v for v in t if v]
            if t: h.raws.append((2, x + i, y + j, t[-1]))
W, E_ = ('th_ab', 'th_y', 'th_x', 'th_w', 'th_g'), ('th_x', 'th_ab', 'th_ac', 'th_y', 'th_j')           # the street: west side and east side
for i, y in enumerate((23, 27, 31, 35, 38)): roof(W[i], 41 - K.STAMPS[W[i]]['w'], y, 3 if y != 38 else 2); roof(E_[i], 47, y, 3 if y != 38 else 2)
for i, y in enumerate((57, 61, 65)): roof(W[4 - i], 41 - K.STAMPS[W[4 - i]]['w'], y, 2); roof(E_[4 - i], 47, y, 2)
for n, x, y, k in (('gt_tower', 12, 24, 4), ('th_p', 13, 30, 3), ('th_k', 14, 35, 2), ('gt_tower', 57, 26, 3), ('th_ae', 55, 31, 2), ('gt_tower', 29, 34, 3), ('th_z', 26, 39, 3) if 0 else ('th_h', 28, 39, 2), ('th_t', 1, 24, 2), ('gt_tower', 2, 60, 3), ('gt_tower', 62, 60, 3), ('th_ac', 68, 63, 2), ('th_y', 25, 60, 2), ('gt_tower', 78, 59, 4), ('th_x', 74, 2, 2), ('th_aa', 14, 6, 3), ('gt_tower', 7, 9, 4), ('th_p', 2, 3, 2)): roof(n, x, y, k)
for n, x, y in (('wh_b', 28, 1), ('wh_c', 48, 2), ('pf_signpost', 45, 15), ('lm_statue', 38, 6) if 0 else ('gt_tower', 36, 3), ('gt_tower', 45, 3) if 0 else ('hb_lamp2', 38, 14), ('hb_lamp2', 46, 15) if 0 else ('hb_barrels', 34, 14), ('hb_crane', 14, 41), ('hb_shed', 6, 44) if 0 else ('hb_wheelhouse', 10, 40), ('hb_fish', 14, 48), ('hb_boat1', 49, 15), ('hb_boat2', 30, 51), ('hb_boat3', 27, 22), ('hb_boat4', 43, 34), ('hb_boat1', 10, 57), ('hb_boat2', 47, 50), ('hb_boat3', 43, 59), ('pf_anchor', 33, 50), ('nr_col', 46, 51), ('nr_col', 30, 47), ('nr_colfall', 34, 53) if 0 else ('nr_ruin', 50, 47), ('mn_piano', 38, 47), ('hb_buoy', 44, 28), ('hb_buoy', 44, 22), ('hb_buoy', 44, 38), ('hb_buoy', 44, 56), ('hb_buoy', 44, 63), ('hb_washline', 1, 43), ('hb_boxes', 4, 47), ('hb_crates4', 60, 24), ('hb_boxes', 59, 40), ('hb_post1', 4, 20), ('hb_post1', 25, 24), ('hb_post1', 25, 32), ('hb_post1', 25, 40), ('hb_post1', 19, 28), ('hb_post1', 10, 30), ('hb_post1', 34, 26)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
