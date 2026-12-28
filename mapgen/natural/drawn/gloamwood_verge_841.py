"""The Gloamwood Verge (841).  The idea: it gets later as you walk.  Come up out of the cave at the west end and it's still green; go east and the trees go blue, then violet, and there's a
lantern-flower open for every one that was shut behind you.  The Thornguard hold the one step down in the middle of it.  0 below the step, 4 above."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-83| 0 #*72
// ----- out of the cave
20-34| 0 .*12
22-27| 0 .*60
// ----- the border stone's glade
8-21| 16 .*9
// ----- the knight's barrow
1-7| 46 .*16
8-20| 51 .*9
// ----- the long glade
20-34| 24 .*34
30-35| 10 .*20
35-42| 22 .*18
28-33| 46 .*13
// ----- below the step
47-60| 31 .*18
48-52| 44 .*19
58-68| 26 .*24
61-72| 12 .*28
// ----- the way east
58-66| 58 .*14
64-75| 45 .*26
76| 57 .*5
// ----- the river, where it rises
28-29| 10 ~*15
30-33| 9 ~*17
36-37| 14 ~*10
38-39| 15 ~*7
34-35| 16 ~*9
// ----- the still pond
51-52| 50 ~*9
53-57| 48 ~*13
58-59| 51 ~*8
// ----- the road
22-26| 0 _*28
22-31| 28 _*7
31-43| 32 ______
22-26| 35 _*18
47-58| 33 _____
56-60| 33 _*10
58-70| 40 ____
67-70| 40 _*24
63-70| 62 ____
63-67| 62 _*10
8-24| 53 ___
// ----- lantern-flowers, more of them the later it gets
25| 3 .
12-14| 17 .
31-33| 27 v*4
37-39| 24 v*6
17-19| 56 .
28-30| 46 v*7
13-16| 57 .
3-5| 47 "*6
31-33| 1 "*7
17-20| 17 "*4
64-66| 14 "*7
69-70| 20 v*7
49-51| 37 v*5
62-64| 30 v*6
72-74| 47 v*8
72-74| 60 p*7
60-61| 59 p*6
49-50| 57 v*5
2-4| 57 p*4
// ----- beds
21| 13 ffff
27| 40 ffff
47| 40 fff
66| 50 ffff
71| 66 ffff
34| 20 w
31| 27 w
55| 47 w
'''
KEY = dict(f=[4939, 4941, 5639], w='nt_reed1', v='tg_violet', p='tg_pink')
h = Sketch(72, 84, 53, rock('slate'), "0-83| 0", COVER, KEY, wood=['nt_teal_a', 'nt_teal_b', 'nt_tree_blue'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate')
Y, X = np.mgrid[0:84, 0:72]; late = X + (Y - 40) * .35                                                  # how late it is, by where you're standing
for lo, hi, names in ((18, 34, ['nt_tree_blue', 'nt_tree_blue', 'nt_teal_a']), (34, 50, ['nt_tree_blue', 'nt_tree_blue', 'nt_tree_purp']), (50, 62, ['nt_tree_purp', 'nt_tree_blue', 'nt_tree_purp']), (62, 199, ['nt_tree_purp', 'nt_tree_purp', 'nt_blossom'])):
    m = h.wild & (late >= lo) & (late < hi); h.wild &= ~m; h.others.append((m, names))
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(71, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 16, 46), (17, 42, 43), (43, 71, 40)); h.settle(); h.wet &= h.ht % 4 == 0
h.flight(32, 43, 6, 4, 'slate'); h.planks(8, 30, 27, 32, 'pier')
for n, x, y in (('pf_signpost', 7, 22), ('pf_signpost', 30, 38), ('pf_signpost', 65, 62), ('pf_roadstone', 18, 9), ('pf_shrine', 54, 8), ('lm_statue', 52, 5) if 0 else ('nr_col', 51, 9), ('nr_col', 58, 9), ('fw_stone', 48, 25), ('mn_sundial', 16, 66) if 0 else ('pf_roadstone', 18, 66), ('nt_log', 26, 66), ('nt_log', 44, 30), ('nt_stump_big', 13, 68) if 0 else ('nt_stump_big', 20, 63), ('nt_stump_big', 2, 27) if 0 else ('fw_brazier', 11, 25), ('fw_brazier', 30, 41), ('fw_brazier', 39, 41), ('wr_ban_ash', 31, 38) if 0 else ('pf_stonebench', 40, 38), ('gl_shed', 26, 34) if 0 else ('hb_crates4', 26, 40), ('hb_barrel2', 29, 40), ('hb_boat1', 53, 54),
                ('pf_wlamp', 30, 27), ('pf_wlamp', 38, 28), ('pf_wlamp', 30, 33), ('pf_wlamp', 40, 20), ('pf_wlamp', 50, 20), ('pf_wlamp', 58, 24) if 0 else ('pf_wlamp', 57, 20), ('pf_wlamp', 32, 48), ('pf_wlamp', 38, 48), ('pf_wlamp', 32, 55), ('pf_wlamp', 44, 60), ('pf_wlamp', 44, 64), ('pf_wlamp', 52, 64), ('pf_wlamp', 58, 64), ('pf_wlamp', 67, 60), ('pf_wlamp', 67, 68), ('pf_wlamp', 52, 13), ('pf_wlamp', 57, 13),
                ('x_boulder_slate', 10, 20), ('x_boulder_slate', 22, 12), ('x_boulder_slate', 24, 28), ('x_boulder_slate', 52, 31), ('x_boulder_violet', 58, 27), ('x_boulder_violet', 46, 53), ('x_boulder_violet', 66, 74), ('x_boulder_violet', 30, 70), ('x_boulder_slate', 13, 71), ('x_boulder_violet', 60, 5)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
