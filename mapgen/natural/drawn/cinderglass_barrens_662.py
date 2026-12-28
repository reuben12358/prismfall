"""The Cinderglass Barrens (662).  The idea: dunes again, but the fire got here first.  They're black glass, they all lean the way the old wind blew, and the war road goes straight
through the middle of them as if they weren't there.  0 the hollows, up to 5 the glass."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-89| 0 #*130
// ----- the war road, north to south
0-22| 61 .*10
22-46| 58 .*18
46-60| 62 .*12
60-70| 63 .*9
69-89| 55 .*19
// ----- the drill camp
30-44| 25 .*28
33-40| 48 .*12
44-57| 24 .*14
57-62| 20 .*46
62-70| 16 .*20
69-71| 21 .*6
// ----- the crossroads, and the trail east
39-49| 70 .*50
41-47| 108 .*22
// ----- to the tube
28-41| 95 .*9
27-33| 93 .*18
19-28| 101 .*16
// ----- the far hollow
34-41| 118 .*9
// ----- south-east
49-62| 95 .*8
61-68| 89 .*19
47-53| 107 .*12
// ----- the war road itself
0-89| 63 _*6
43-45| 69 _*61
// ----- lava
14-20| 74 ~*10
15-21| 48 ~*9
27-35| 12 ~*10
29-33| 10 ~*14
50-55| 80 ~*9
26-31| 118 ~*8
60-66| 40 ~*10
61-65| 38 ~*14
55-60| 114 ~*9
76-81| 38 ~*10
74-80| 82 ~*11
// ----- what grows on glass
36-39| 27 a*7
50-54| 26 a*6
63-66| 17 a*6
40-42| 78 a*8
28-31| 59 r*3
31-34| 71 a*4
45-47| 88 a*7
22-24| 111 a*5
62-64| 91 a*7
73-77| 57 a*5
76-79| 70 a*4
36-38| 119 a*5
'''
KEY = dict(r='tg_red', a='tg_ash')
G = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(130, 90, 61, rock('night'), "0-89| 0", COVER, KEY, water=('auto', 'Magma', 'pf'), roads=[('street', 'iron')], steps='night', shade='n', hedge='char', ground=G)
g = h.c != '#'; h.wild[:] = False; valley(h, 5, g); h.ridges = True
for cx, cy, r, b in ((14, 9, 10, 5), (36, 8, 11, 5), (90, 8, 11, 5), (115, 8, 11, 5), (10, 48, 9, 5), (12, 80, 10, 5), (30, 82, 8, 5), (50, 48, 8, 5), (52, 74, 0, 5), (88, 32, 6, 5), (84, 66, 9, 5), (102, 80, 11, 5), (121, 74, 8, 5), (122, 52, 6, 5), (36, 22, 7, 5),
                     (48, 38, 0, 0), (32, 47, 0, 0), (84, 42, 0, 0), (28, 62, 5, 0), (100, 65, 5, 0), (104, 32, 0, 0), (62, 78, 5, 0)):
    if r: dune(h, cx, cy, r, b, 3 if b else 2)
h.settle(); h.wet &= h.ht == 0
Y, X = np.mgrid[0:90, 0:130]; rip = (h.ht >= 5) & ((X + 2 * Y) % 9 < 3) & (Y % 3 == 0)
for y, x in np.argwhere(rip): h.tile('wr_ember%d' % ((x + y) % 3), (x, y))
h.put('pf_minemouth', 104, 20); h.raws += [(1, 105, 22, 22778), (2, 105, 22, 0)]
for n, x, y in (('gt_tower', 58, 3), ('gt_tower', 71, 3), ('gt_tower', 58, 37), ('gt_tower', 71, 34), ('gt_tower', 58, 78), ('gt_tower', 71, 78), ('wr_wartent', 33, 30), ('wr_wartent', 27, 43), ('wr_tent_r', 28, 31), ('wr_tent_r', 42, 31), ('sh_campfire', 35, 39), ('wr_supply', 45, 34), ('wr_wartent', 101, 45), ('wr_tent_bone', 90, 41), ('wr_tent_w', 98, 62), ('wr_bonecart', 21, 67), ('wr_bonecart', 106, 66), ('pf_signpost', 61, 45), ('pf_signpost', 61, 82), ('wr_ban_ash', 61, 6), ('wr_ban_ash', 70, 6), ('wr_ban_ash', 61, 37), ('wr_ban_ash', 70, 36),
                ('x_tree_glass', 47, 32), ('x_pine_glass', 26, 54), ('x_tree_glass', 17, 67), ('x_pine_glass', 72, 30), ('x_tree_glass', 85, 45), ('x_pine_glass', 111, 28), ('x_tree_glass', 112, 49), ('x_pine_glass', 96, 55), ('x_tree_glass', 56, 84), ('x_pine_glass', 73, 86), ('x_tree_glass', 50, 58), ('x_pine_glass', 124, 38), ('x_tree_glass', 66, 0) if 0 else ('x_boulder_violet', 60, 26), ('x_boulder_violet', 45, 43), ('x_boulder_violet', 30, 70), ('x_boulder_violet', 80, 48), ('x_boulder_violet', 98, 38), ('x_boulder_violet', 73, 71), ('cr_blue_c', 109, 24), ('cr_clear_e', 103, 28), ('x_boulder_violet', 88, 63)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
