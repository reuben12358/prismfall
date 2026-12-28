"""Coppice Ride (595).  The idea: seven panels of hazel, one cut every year, so you walk through seven ages of the same wood: stumps, then shoots with bluebells in them, then
poles, then young trees, up to the seventh that is ready to fell.  The stools stand in rows because somebody planted them in rows.  The Crownwall's white cliff is the whole north side.
0 the ride, 2 the shrine's hill, 6 the top of the wall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-71| 0 #*110
// ----- the ride
33-39| 0 .*110
31-32| 6 .*18
40| 5 .*19
32| 34 .*72
40| 40 .*60
// ----- panel I, cut last winter
41-55| 10 .*12
// ----- panel II, shoots and bluebells
14-30| 9 .*15
23-27| 20 .*7
// ----- panel III, poles, and the woodward's
41-50| 36 .*18
// ----- panel IV, young trees
13-31| 39 .*17
23-27| 34 .*5
// ----- panel V
41-50| 62 .*18
40-51| 57 ...
// ----- the shrine's hill
14-19| 60 .*14
20-21| 64 .*7
23-31| 65 .*5
// ----- panel VII, ready to fell
14-31| 78 .*14
// ----- panel VI
14-31| 94 .*14
// ----- the back way, and the panel nobody has cut
51-57| 40 .*52
40-51| 84 .*8
52-60| 82 .*12
// ----- the ride itself, and the paths off it
35-37| 0 _*110
40-45| 14 ___
23-34| 16 ___
24-26| 16 _*11
24-26| 34 _*4
24-34| 36 ___
34| 36 ___
26-34| 47 ___
23-34| 66 ___
18-20| 66 ___
26-34| 84 ___
38-52| 57 ___
53-55| 50 _*38
40-53| 86 ___
51| 46 ____
31-34| 100 ___
// ----- the river
0-32| 27 ~*7
33-38| 26 ~*7
39-41| 24 ~*8
42-46| 22 ~*8
47-55| 20 ~*9
56-62| 21 ~*9
63-71| 23 ~*9
// ----- long grass
27-30| 79 "*4
27-30| 88 "*4
15-17| 79 "*4
43-46| 11 .
38| 60 "*8
39| 60 "*8
33| 10 .
46-49| 74 "*6
16-19| 95 "*5
56-57| 66 "*8
// ----- verges and flowers
33| 40 ffff
33| 74 ffffff
38| 100 ffffff
38| 34 ffff
33| 2 ffff
39| 4 hhhh
19| 60 hh
14| 72 hh
33| 58 hhh
39| 92 hhhh
60| 82 hh
// ----- reeds
31| 25 .
40| 32 v
44| 30 v
49| 29 v
46| 21 v
53| 19 v
22| 34 v
30| 26 v
'''
KEY = dict(T='tr_oak2', f=[4939, 4941, 5639], v='nt_reed1')
h = Sketch(110, 72, 60, rock('chalk'), "0-71| 0", COVER, KEY, wood=['tr_oak2'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
for i in range(2): h.level(2 - i, (59 - i, 75 + i, 21 + i))
for i in range(6): h.level(6 - i, *[(max(0, a - i), min(109, b + i), y + i) for a, b, y in ((0, 18, 4), (19, 40, 5), (41, 58, 3), (59, 80, 4), (81, 95, 6), (96, 109, 4))])
h.settle(); h.flight(66, 21, 3, 2, 'chalk')
h.planks(26, 24, 34, 26, 'pier'); h.planks(24, 35, 26, 36, 'pier'); h.planks(32, 35, 34, 36, 'pier')
def panel(what, xs, ys, but=()):
    """a year's stools, in their rows"""
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            if (i, j) in but: continue
            n = what[(i + j) % len(what)]; S = K.STAMPS[n]
            if any(w in n for w in ('tree', 'oak', 'lime', 'olive', 'round')): h.tree(n, x, y)
            else: h.put(n, x, y)
panel(['nt_stump'], (10, 13, 16), (46, 49, 53), but=((2, 2),))
panel(['nt_shrub0', 'nt_shrub1'], (10, 13, 20), (15, 18, 21, 28))
for x, y in ((11, 17), (14, 17), (18, 16), (11, 20), (14, 20), (18, 19), (21, 20), (11, 23), (10, 25), (12, 27), (22, 27), (21, 30), (12, 30), (19, 23), (14, 23), (22, 17)): h.tile(4939 if (x + y) % 3 else 4941, (x, y))
panel(['nt_sapling'], (37, 39, 41, 43), (41, 44, 47, 50), but=((3, 2),))
panel(['nt_round_sh', 'nt_round_sh', 'nt_lime2'], (40, 44, 51), (15, 19, 23, 28), but=((1, 1),))
panel(['nt_lime'], (62, 66, 70, 74), (43, 47), but=((3, 1),))
panel(['nt_olive', 'nt_olive', 'nt_lime'], (101, 105), (16, 20, 24, 28)); panel(['nt_olive'], (96,), (23, 28))
panel(['tr_oak2'], (79, 88), (20, 24)); panel(['tr_oak2'], (83, 87), (15,))
h.house('new_shed', 50, 50)
for n, x, y in (('pf_signpost', 7, 34), ('pf_signpost', 14, 42), ('pf_signpost', 54, 34), ('pf_signpost', 83, 33), ('pf_shrine', 67, 15), ('pf_stonebench', 71, 18), ('pf_wagon', 44, 48), ('fw_wood', 0, 0) if 0 else ('nt_log', 12, 52), ('nt_log', 19, 44), ('nt_log', 45, 45), ('hb_barrel2', 54, 48), ('ck_boulder', 62, 52), ('pf_hayrick', 54, 44), ('sh_campfire', 47, 54) if 0 else ('nt_stonering', 45, 52),
                ('hb_boat2', 28, 36), ('nr_col', 24, 33), ('nr_col', 34, 33), ('nt_stump_big', 84, 57), ('nt_stump_big', 88, 57), ('nt_stump_big', 82, 53), ('nt_stump_big', 90, 53), ('nt_log', 86, 59), ('gt_tower', 12, -1), ('gt_tower', 45, -2), ('gt_tower', 84, 0), ('gt_tower', 102, -1), ('nr_colfall', 73, 20), ('nt_hollow', 93, 57)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
