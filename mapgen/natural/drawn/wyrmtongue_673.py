"""The Wyrmtongue (673).  The idea: it's a tongue.  Black lava ran out into the sea and forked, so you walk out along it with water on both sides and have to choose a tip; the beacon's
on one and the cape's off the other.  0 the lava flats at the sea's edge, 2 the back of the tongue."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 ~*76
// ----- the root, where it left the land
38-41| 0 #*18
42-51| 0 .*46
52-55| 0 #*36
50-51| 16 #*30
42| 1 .*6
// ----- the neck
32-42| 27 .*18
36-42| 38 .*9
// ----- the left fork, out to the cape
20-33| 26 .*13
9-20| 27 .*14
0-9| 25 .*16
4-8| 24 ..
// ----- the lookout, off its side
15-22| 12 .*18
19-26| 8 .*12
16-18| 10 ....
// ----- the right fork, to the beacon
29-38| 44 .*23
33-36| 40 .*6
38-41| 50 .*13
20-30| 54 .*11
12-21| 52 .*17
10-12| 54 .*9
// ----- the road out
44-46| 0 _*30
30-45| 30 ___
0-30| 32 ___
33-35| 33 _*22
20-33| 57 ___
// ----- where it's still hot
8-9| 27 %*4 36 %%%
31-32| 38 %*6
46-48| 14 %*8
26-28| 45 %*4
// ----- what grows
3-6| 27 r*4
21-23| 36 a*3
34-36| 34 .
36-37| 46 r*6
14-15| 53 a*4
43| 34 a*7
47-49| 30 a*7
18-19| 14 a*6
47-48| 3 r*6
// ----- burnt trees
48-49| 9 ###
50-51| 1 ####
15| 25 ###
'''
KEY = dict(r='tg_red', a='tg_ash')
G = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(76, 56, 61, rock('basalt'), "0-55| 0", COVER, KEY, wood=['x_dead_char', 'x_tree_char', 'x_pine_char'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('street', 'iron')], steps='basalt', shade='n', hedge='char', ground=G, pond=('auto', 'Magma', 'pf'))
land = ND.binary_dilation((h.c != '~'), np.ones((5, 5))); d = ND.distance_transform_cdt(np.pad(land, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ridges = True; h.ht = np.minimum(d, 2) * land; h.raise_(3, h.box(0, 34, 18, 39)); h.raise_(4, h.box(0, 34, 17, 38)); h.settle()                                             # the back of it stands two lines out of the water
h.wet = (h.c == '%') | (h.c == '~') & (h.ht == 0)
h.planks(31, 8, 35, 9, 'pier')
h.put('pf_minemouth', 12, 18); h.put('gt_tower', 57, 13); h.put('gt_tower', 26, 2); h.put('gt_tower', 37, 2)
for n, x, y in (('pf_signpost', 36, 26), ('pf_signpost', 52, 37), ('pf_signpost', 8, 48), ('fw_brazier', 55, 17), ('fw_brazier', 63, 17), ('fw_brazier', 30, 1), ('fw_brazier', 36, 1), ('wr_tent_bone', 5, 42), ('wr_tent_r', 26, 38), ('sh_campfire', 28, 43) if 0 else ('wr_supply', 23, 43), ('wr_ban_ash', 30, 10), ('wr_ban_ash', 36, 10), ('wr_ban_ash', 61, 14), ('x_boulder_basalt', 28, 18), ('x_boulder_basalt', 36, 24), ('x_boulder_basalt', 47, 30), ('x_boulder_basalt', 64, 33), ('x_boulder_basalt', 54, 26), ('x_boulder_basalt', 65, 13), ('x_boulder_basalt', 17, 24), ('x_boulder_basalt', 38, 49), ('x_boulder_basalt', 42, 38),
                ('x_boulder_basalt', 18, 6), ('x_boulder_basalt', 46, 7), ('x_boulder_basalt', 70, 26), ('x_boulder_basalt', 20, 31), ('x_boulder_basalt', 48, 16), ('x_boulder_basalt', 4, 13), ('x_boulder_basalt', 56, 48), ('hb_boat1', 43, 24), ('hb_boat2', 52, 45)) if 1 else (): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
