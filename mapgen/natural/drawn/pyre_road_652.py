"""The Pyre Road (652).  The idea: you walk between fires.  The legion keeps a pyre burning every five paces on both sides of the road, up two flights of black steps, under the
oath-gate and on to the Caldera; the only thing off the road is lava.  0 the border road, 4 the oath-gate's terrace, 8 the Caldera's."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 #*80
// ----- the border road
41-49| 0 .*63
39-45| 17 .*7
38-45| 53 .*7
49-54| 1 .*20
49-50| 21 ...
51-53| 24 ~*6
49-54| 52 .*17
// ----- the oath-gate's terrace
20-34| 15 .*52
24-31| 66 .*10
20-33| 12 .*8
// ----- the Caldera's terrace
0-14| 56 .*18
1-14| 10 .*18
// ----- the road
44-48| 0 _*62
37-43| 19 ____
37-43| 54 _*5
29-31| 19 _*48
32-34| 19 ____
32-34| 54 _*5
0-28| 63 _*5
19-28| 16 ____
10-14| 16 ____
// ----- lava
6-11| 32 ~*10
7-10| 31 ~*12
23-31| 4 ~*7
25-29| 3 ~*9
40-43| 34 ~*9
44-49| 33 ~*11
50-51| 35 ~*8
51-53| 24 ~*6
20-25| 72 ~~~~~
4-9| 3 ~~~~
// ----- what grows after a fire
21-24| 21 a*7
22-24| 54 a*6
50-52| 12 r*7
41-42| 25 a*7
50-51| 66 .
2-3| 21 r*5
12-13| 57 r*4
// ----- burnt wood left standing
26-27| 52 ###
32-33| 40 #*6
11-13| 70 ####
53-54| 14 ###
20-21| 40 ###
41-43| 48 ####
41-42| 4 #*6
'''
KEY = dict(r='tg_red', a='tg_ash')
G = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(80, 56, 61, rock('basalt'), "0-55| 0", COVER, KEY, wood=['x_dead_char', 'x_tree_char', 'x_pine_char', 'x_dead_char'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron')], steps='basalt', shade='n', hedge='char', ground=G)
WAIVE = {(77, 37), (78, 37), (79, 37)}                                                                # the third stair is gone with the ledge it stood on; there are two ways up and both are watched
for i in range(4): h.level(4 - i, (0, 79, 35 + i)); h.level(8 - i, (0, 79, 15 + i))
h.level(9, (0, 9, 10), (28, 55, 4), (74, 79, 10)); h.level(10, (0, 8, 9), (29, 54, 3), (75, 79, 9)); h.settle(); h.wet &= ~((h.ht > 8))
h.flight(18, 35, 5, 4, 'basalt'); h.flight(54, 35, 5, 4, 'basalt'); h.flight(16, 15, 4, 4, 'basalt'); h.flight(63, 15, 5, 4, 'basalt'); h.planks(32, 44, 44, 48, 'pier')
h.put('gt_gate6', 34, 20); h.put('gt_tower', 57, 4); h.put('gt_tower', 69, 4); h.put('wr_wartent', 24, 21)
for x in range(4, 62, 5):
    if not 30 < x < 46: h.put('fw_brazier', x, 42)
    if not 30 < x < 46: h.put('fw_brazier', x, 48)
for y in range(1, 27, 5): h.put('fw_brazier', 61, y); h.put('fw_brazier', 69, y) if not 3 < y < 11 else None
for x in range(24, 60, 5):
    if x not in (39, 49): h.put('fw_brazier', x, 31)
for n, x, y in (('pf_shrine', 13, 7), ('pf_signpost', 61, 10), ('pf_signpost', 7, 47), ('pf_roadstone', 11, 49), ('wr_ban_ash', 33, 25), ('wr_ban_ash', 46, 25), ('wr_ban_ash', 55, 7), ('wr_ban_ash', 73, 7), ('wr_tent_bone', 62, 41), ('wr_supply', 66, 42), ('sh_campfire', 26, 26), ('x_boulder_basalt', 16, 22), ('x_boulder_basalt', 49, 28), ('x_boulder_basalt', 71, 30), ('x_boulder_basalt', 20, 50), ('x_boulder_basalt', 58, 53), ('x_boulder_basalt', 24, 8)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
