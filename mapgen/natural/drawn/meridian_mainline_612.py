"""The Mainline (612).  The idea: they cut a shelf along the side of a hill and laid a railway on it.  Red rock goes up on the north of the line and down on the south of it, and
the rails, the road and the checkpoint all have to share what's left in between.  0 the spoil land below, 4 the shelf, 8 the hill, 9 and up behind it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 #*130
// ----- the shelf, end to end
23-39| 4 .*125
34-37| 0 .*130
19-22| 9 .*17
20-22| 26 .*8
22| 40 .*18
19-22| 62 .*32
21-22| 96 .*10
19-22| 110 .*14
39-43| 42 .*9
40-43| 100 .*10
// ----- the ledge with the magnet
9-14| 18 .*15
// ----- the signal siding
8-14| 68 .*30
11-14| 64 .*8
// ----- the spoil land, west
44-58| 5 .*30
47-52| 34 .*6
// ----- the spoil land, east
44-57| 64 .*42
// ----- the old way in from Lumen, shut
60-63| 53 .*9
39| 51 #*15
// ----- wood and heaps
23| 26 .
29-33| 24 .*4
46-49| 12 #*6
54-57| 28 #*7
50-53| 70 #*7
45-47| 90 #*9
53-56| 94 #*12
44-46| 5 #*4
9-10| 90 #*8
19-20| 104 .
29-31| 116 #*6
38-39| 110 #*12
38-39| 6 #*10
30-32| 40 #*6
// ----- the road, and the ways off it
35-37| 0 _*52
35-36| 66 _*64
// ----- what grows here
28-31| 9 r*8
31-33| 45 .
38-39| 70 r*9
28-31| 96 r*9
50-53| 6 g*6
47-51| 78 g*5
56-57| 40 .
12-14| 78 g*7
19-21| 70 .
20-22| 27 g*6
53-56| 80 r*9
10-11| 28 g*4
31-33| 122 g*5
// ----- odds and ends
33| 18 hhh
38| 90 hhh
47| 8 .
55| 20 hhh
21| 12 hh
31| 86 hhh
57| 70 hhhh
'''
KEY = dict(T='x_tree_dry', P='x_pine_dry', D='x_dead_bone', r='tg_rust', g='tg_gold')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(130, 64, 56, rock('rust'), "0-63| 0", COVER, KEY, wood=['x_tree_dry', 'x_pine_dry', 'x_tree_dry'], water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('street', 'slate'), ('auto', 'DirtDark', 'rejuvenation')], steps='rust', shade='e', hedge='dry', ground=DIRT)
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(129, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 16, 40), (17, 38, 40), (39, 53, 44), (54, 66, 45), (67, 96, 40), (97, 112, 44), (113, 129, 40))
scarp(8, 4, (0, 6, 19), (7, 34, 15), (35, 41, 18), (42, 60, 18), (61, 97, 15), (98, 106, 17), (107, 125, 15), (126, 129, 19))
for i in range(4): h.level(12 - i, (0, 13, 9 + i) if i < 3 else (0, 13, 11), (36, 60, 10 + i), (100, 129, 8 + i)); h.level(10 - i if i < 2 else 0, (14, 35, 4 + i), (61, 99, 4 + i))
for i in range(3): h.raise_(1 + i, h.box(41 + i, 47 + i, 62 - i, 63) & ~h.box(52 + i * 0, 59, 63, 63))
h.settle()
h.flight(20, 15, 3, 4, 'rust'); h.flight(66, 15, 3, 4, 'rust'); h.flight(85, 15, 3, 4, 'rust'); h.flight(20, 40, 3, 4, 'rust'); h.flight(85, 40, 3, 4, 'rust')
h.keep(612, (52, 23, 65, 38), (4, 24, 51, 24), (4, 26, 51, 26), (66, 24, 124, 24), (66, 26, 124, 26))
h.lay(612, 68, 18, 78, 24, only=['lm_tram']); h.lay(612, 66, 2, 100, 14, only=['cv_rail_h', 'lm_shelter', 'lm_gen', 'pf_signpost', 'pf_sigpole'])
h.put('pf_minemouth', 117, 16); h.raws += [(1, 118, 18, 22778), (2, 118, 18, 0)]
for n, x, y in (('lm_pylon', 23, 20), ('lm_pylon', 42, 19), ('lm_pylon', 91, 19), ('lm_pylon', 104, 19), ('lm_pylon', 114, 20), ('lm_pylon', 72, 9), ('pf_signpost', 8, 32), ('pf_signpost', 113, 22), ('pf_signpost', 73, 11), ('wr_tent_b', 48, 28), ('wr_supply', 46, 32), ('wr_tent_b', 26, 52), ('wr_supply', 32, 50), ('wr_tent_bone', 72, 45), ('wr_bonecart', 88, 50), ('wr_bonecart', 100, 48), ('wr_treb_broken', 10, 55), ('cv_cart', 84, 27), ('hb_boxes', 98, 22),
                ('x_boulder_rust', 30, 46), ('x_boulder_rust', 14, 57), ('x_boulder_rust', 66, 47), ('x_boulder_rust', 96, 50), ('x_boulder_rust', 84, 55), ('x_boulder_rust', 34, 28), ('x_boulder_rust', 74, 29), ('x_boulder_rust', 108, 32), ('x_boulder_rust', 24, 12), ('x_boulder_rust', 82, 9), ('x_dead_bone', 28, 30), ('x_dead_bone', 10, 47), ('x_dead_bone', 78, 54), ('x_dead_bone', 102, 38), ('pf_sigpole', 80, 21), ('pf_sigpole', 38, 21), ('x_boulder_rust', 103, 41)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
