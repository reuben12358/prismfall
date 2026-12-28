"""The Tailings (692).  The idea: hills nobody made on purpose.  Everything that came up out of the mines and wasn't ore was tipped here in cones, and the road goes round them
because they still move.  The one that looks best for sledging has a track worn down it.  0 the ground, up to 5 the cones and the edge of the pit."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-69| 0 #*100
// ----- in from the Rootdeep
17-28| 0 .*8
18-22| 8 .*34
11-17| 16 .*16
22-28| 31 .*9
25-36| 23 .*20
// ----- the middle
28-45| 38 .*40
36-49| 46 .*20
17-30| 53 .*6
28-36| 66 .*10
// ----- the grey pond's side
34-54| 22 .*19
// ----- the quarry's mouth
49-52| 46 .*24
46-61| 57 .*10
57-66| 43 .*16
// ----- out to Ironreach
28-56| 78 .*12
31-39| 74 .*26
13-28| 83 .*7
// ----- the gorge to the Coliseum
54-69| 76 .*12
// ----- water nobody drinks
35-44| 24 ~*12
37-42| 36 ~~
38-42| 63 ~*9
45-55| 62 ~*14
56-57| 65 ~*8
// ----- the road
22-25| 0 _*8
19-22| 6 _*28
22-32| 32 _*4
32-34| 34 _*40
34-37| 72 _*28
36-60| 54 ____
58-62| 49 _*8
37-69| 80 ____
// ----- what grows on waste
15-16| 19 a*8
45-47| 49 a*4
50-52| 24 a*6
38-40| 88 a*5
46-49| 82 .
29-30| 84 a*4
63-64| 50 a*6
26-28| 25 a*4
// ----- dead wood
19-20| 1 .
30-31| 46 ###
53-54| 34 ####
43-44| 42 ###
'''
KEY = dict(a='tg_ash', r='tg_rust')
G4 = [[23799, 23800], [23801, 23802]]
h = Sketch(100, 70, 58, rock('grey'), "0-69| 0", COVER, KEY, wood=['x_dead_char', 'x_tree_ash', 'x_dead_char'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'iron')], steps='grey', shade='e', hedge='char', ground=G4)
g = h.c != '#'; valley(h, 5, g); h.ridges = True; Y, X = np.mgrid[0:70, 0:100]
def cone(cx, cy, r, base=0, n=3):
    """a tip: every tier of it slumped a little further to the south"""
    for i in range(n): h.raise_(base + 1 + i, ND.binary_opening(np.pad(((X - cx) / (r - i * 1.6)) ** 2 + ((Y - cy + i * .5) / ((r - i * 1.6) * .8)) ** 2 <= 1, 4, mode='edge'), np.ones((3, 3)))[4:-4, 4:-4])
for c in ((48, 40, 5.5, 0, 3), (70, 32, 0, 0, 0), (33, 48, 4.6, 0, 2), (86, 50, 4, 0, 2), (24, 24, 0, 0, 0), (60, 28, 0, 0, 0), (41, 26, 5, 0, 2), (90, 30, 0, 0, 0),
          (8, 8, 7, 5, 3), (40, 8, 8, 5, 3), (68, 12, 8, 5, 3), (94, 8, 6, 5, 3), (12, 44, 8, 5, 3), (10, 60, 7, 5, 3), (30, 63, 7, 5, 3), (95, 58, 6, 5, 3), (68, 65, 5, 5, 2), (12, 33, 5, 5, 2), (44, 18, 0, 0, 0)):
    if c[2]: cone(*c)
h.settle(); h.wild = (h.c == '#') & (h.ht == 5) & (Y < 66); h.wet &= h.ht == 0; h.wild &= False
for x, y in ((25, 7), (55, 6), (80, 6), (3, 13), (20, 40), (17, 54), (22, 60), (40, 60), (74, 64), (93, 46), (3, 34), (92, 20), (72, 22), (5, 52)): h.tree(['x_dead_char', 'x_tree_ash', 'x_dead_ash'][(x + y) % 3], x, y) if h.ht[y:y + 2, x:x + 3].min() == h.ht[y:y + 2, x:x + 3].max() else None
h.put('pf_minemouth', 17, 11) if h.ht[13, 18] == 0 and h.ht[10, 18] > 0 else h.put('pf_minemouth', 17, 11)
h.raise_(1, h.box(46, 57, 52, 61)); h.raise_(2, h.box(47, 58, 51, 60)); h.settle(); h.put('pf_minemouth', 48, 59); h.raws += [(1, 49, 61, 22778), (2, 49, 61, 0)]
h.planks(60, 41, 78, 44, 'pier')
h.house('gl_shed', 29, 16)
for x in range(58, 78): h.raws.append((2, x, 35, K.P1('cv_rail_h')))
for n, x, y in (('pf_signpost', 50, 30), ('pf_signpost', 90, 35), ('pf_signpost', 46, 61), ('pf_signpost', 79, 62), ('pf_barricade', 51, 31), ('pf_barricade', 53, 31), ('pf_barricade', 58, 31), ('cv_cart', 60, 34), ('cv_cart', 71, 34), ('hb_crane', 56, 50), ('hb_crates4', 85, 15), ('hb_wheelhouse', 88, 28) if 0 else ('hb_barrel2', 87, 26), ('sh_campfire', 64, 30), ('gt_tower', 75, 57), ('gt_tower', 86, 57), ('pf_sledge', 52, 28), ('pf_sledge', 44, 44), ('pf_wlamp', 38, 30), ('pf_wlamp', 71, 38), ('pf_wlamp', 85, 37), ('pf_wlamp', 53, 57), ('pf_wlamp', 78, 58), ('lm_pylon_off', 55, 23), ('lm_pylon_off', 94, 32) if 0 else ('hb_boxes', 24, 13), ('x_boulder_grey', 28, 30), ('x_boulder_grey', 60, 48) if 0 else ('x_boulder_grey', 59, 51), ('x_boulder_grey', 77, 33), ('x_boulder_grey', 26, 47), ('x_boulder_grey', 46, 65), ('x_boulder_grey', 88, 44), ('wr_bones1', 80, 53)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
