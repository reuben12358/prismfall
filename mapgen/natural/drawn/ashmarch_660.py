"""The Ashmarch (660).  The idea: one swept road.  Ash comes down on everything here every day, and every night the legion sweeps the road and nothing else, so it runs white and dead
straight across a black country.  0 the road, up to 4 the ground on either side, with whatever burnt standing on it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-57| 0 #*120
// ----- the road and its verges
32-40| 0 .*120
// ----- the west fort and the old plateau
26-31| 14 .*24
7-14| 12 .*36
15-26| 23 .*5
23-26| 28 .*9
41| 18 .*22
// ----- the way north, to the glass
0-10| 57 .*9
8-14| 45 .*37
15-22| 57 .*9
23-31| 44 .*24
41-44| 45 .*17
45-49| 46 .*6
// ----- the middle fort
26-31| 77 .*19
// ----- the way to Emberfall
1-6| 100 .*10
7-14| 95 .*14
15-23| 97 .*7
23-31| 93 .*22
// ----- the Cinderhorn's foot
41-42| 82 .*38
43-50| 76 .*11
43-47| 87 .*12
51-56| 70 .*29
50| 87 .*13
// ----- the road itself
34-38| 0 _*120
0-33| 59 ____
1-33| 105 ===
// ----- lava, a long way off the road
16-21| 34 ~*8
18-23| 72 ~*9
44-48| 64 ~*8
45-50| 20 ~*11
47-48| 18 ~*15
10-14| 112 ~~~~~
// ----- what the ash has left
9-11| 26 a*8
29-31| 16 a*7
10-13| 66 a*8
24-26| 46 a*7
28-30| 98 a*5
41-42| 104 r*8
52-54| 82 a*7
45-47| 77 a*7
42-43| 50 r*6
9-11| 98 r*5
// ----- burnt trees that are still up
29-31| 34 ###
12-13| 50 #*6
27-29| 63 ###
41| 26 #*6
27-28| 110 ###
41| 112 #*6
54-55| 74 ###
'''
KEY = dict(r='tg_red', a='tg_ash')
G = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(120, 58, 61, rock('basalt'), "0-57| 0", COVER, KEY, wood=['x_dead_char', 'x_tree_char', 'x_pine_char', 'x_tree_ash', 'x_dead_char'], water=('auto', 'Magma', 'pf'), roads=[('street', 'pale'), ('street', 'iron')], steps='basalt', shade='n', hedge='char', ground=G)
g = (h.c != '#') & ~h.wet; near = ND.binary_dilation(g, np.ones((3, 3)), iterations=6)
g2 = g.copy(); lava = h.wet.copy(); lab, n = ND.label(~near & ~lava)                                      # rock wraps what you can walk on; the lava lies in its own hollows
in_ = (h.c == '#') & ND.binary_dilation(g, np.ones((3, 3)), iterations=1) & (ND.uniform_filter(g.astype(float), 9) > .72); valley(h, 4, g | in_ | ND.binary_erosion(lava, np.ones((1, 1)))); h.ridges = True
h.raise_(4, h.box(86, 43, 99, 47)); h.raise_(3, h.box(85, 42, 100, 48)); h.raise_(5, h.box(88, 43, 97, 46)); h.settle()
h.wild = (h.c == '#') & ((h.ht >= 4) | (h.ht == 0)); h.wet &= h.ht == 0
h.put('pf_minemouth', 92, 47); h.raws += [(1, 93, 48, 22775), (2, 93, 48, 0), (1, 93, 49, 22778), (2, 93, 49, 0)]
for x in range(6, 118, 9):
    if x not in (60, 87, 105): h.put('pf_wlamp', x, 31); h.put('pf_wlamp', x + 4, 38) if x + 4 not in (91,) else None
for n, x, y in (('gt_tower', 24, 26), ('gt_tower', 35, 26), ('wr_wartent', 28, 27), ('gt_tower', 77, 26), ('gt_tower', 92, 25), ('wr_wartent', 82, 26), ('wr_supply', 88, 30), ('wr_tent_bone', 96, 24), ('gt_tower', 55, 4), ('gt_tower', 64, 4), ('gt_tower', 111, 26), ('wr_ban_ash', 58, 5), ('wr_ban_ash', 64, 11), ('pf_signpost', 64, 32), ('pf_signpost', 102, 10), ('pf_signpost', 110, 39), ('pf_signpost', 89, 50), ('pf_roadstone', 105, 39), ('sh_campfire', 80, 43), ('wr_tent_w', 73, 52),
                ('x_boulder_basalt', 18, 12), ('x_boulder_basalt', 44, 10), ('x_boulder_basalt', 70, 9), ('x_boulder_basalt', 53, 44), ('x_boulder_basalt', 25, 40), ('x_boulder_basalt', 90, 53), ('x_boulder_basalt', 104, 12), ('wr_firering', 50, 27), ('wr_sacks', 86, 31), ('wr_ban_ash', 26, 30), ('wr_ban_ash', 34, 30), ('wr_ban_ash', 80, 30), ('wr_ban_ash', 91, 29)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
