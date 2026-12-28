"""The Long Drop (672).  The idea: a hole in the ground that you walk down.  Each landing is smaller and darker than the one above, the walls close in from both sides, and it takes
five flights to reach the bottom.  20 the rim, 0 the cage's foot; what trees there are belong to the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-129| 0 #*64
// ----- the rim, and the checkpoint
0-3| 27 .*11
2-17| 28 .*18
4-15| 8 .*20
14-19| 24 .*26
11-18| 44 .*6
// ----- the first flight, the first landing
20-28| 28 .*9
28-34| 30 .*9
34-43| 18 .*34
35-41| 44 .*8
// ----- two ways down past the falls
44-54| 16 .*6
44-54| 43 .*6
53-62| 9 .*40
// ----- two more, round the second pair
62-75| 17 .*7
62-75| 43 .*8
75-78| 16 .*36
// ----- the bridge
78-89| 29 .*8
// ----- the third landing
87-93| 18 .*20
94-98| 13 .*25
98-101| 29 .*9
93-99| 43 .*10
101-106| 29 .*20
99-101| 42 .*7
// ----- the bottom
107-124| 29 .*13
120-129| 26 .*13
// ----- the road down
0-19| 30 _*5
20-37| 31 ____
37-40| 18 _*28
41-56| 17 ____
41-56| 44 ____
56-58| 17 _*31
58-76| 18 ____
58-76| 44 ____
76-77| 18 _*30
76-92| 31 ____
91-95| 31 ____
95-129| 31 ____
// ----- water in the shaft
44-52| 23 ~*18
66-73| 27 ~~~
66-73| 35 ~~~
74| 27 ~*4 34 ~*4
79-85| 10 ~*18
79-85| 38 ~*14
80-84| 28 ~
112-118| 9 ~*15
112-118| 43 ~*15
// ----- what the light still reaches
6-9| 12 r*6
12-14| 40 .
36-37| 34 r*6
59-60| 28 a*7
96-97| 20 a*6
103-104| 40 a*6
'''
KEY = dict(r='tg_rust', a='tg_ash')
G4 = [[23799, 23800], [23801, 23802]]
h = Sketch(64, 130, 58, rock('slate'), "0-129| 0", COVER, KEY, wood=['x_tree_rust', 'x_dead_char', 'x_pine_rust'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'iron')], steps='slate', shade='e', hedge='char', ground=G4)
WAIVE = {(2, 2)}                                                                                      # the cage: nobody walks to it
def flightline(top, n, *runs):
    for i in range(n): h.level(top - i, *[(a, b, y + i) for a, b, y in runs])
flightline(4, 4, (0, 63, 87)) if 0 else None
g = h.c != '#'; valley(h, 5, g); base = np.zeros((130, 64), int); Y = np.arange(130)[:, None]
for y, up in ((93, 3), (70, 3), (48, 3), (24, 3)): base += np.clip(y + up - Y, 0, up) * np.ones((1, 64), int)                      # four flights of three
h.ht = h.ht + base; h.ridges = True; h.settle()
for x, y in ((31, 24), (17, 48), (44, 48), (18, 70), (44, 70), (31, 93)): h.flight(x, y, 4, 3, 'slate')
h.wild = (h.c == '#') & (h.ht - base >= 5) & (Y < 60); h.wet &= ~((Y >= 24) & (Y < 27) | (Y >= 93) & (Y < 96))
h.planks(28, 78, 37, 87, 'pier')
for n, x, y in (('gt_tower', 24, 2), ('gt_tower', 37, 2), ('hb_crane', 17, 8), ('lm_lift', 24, 13), ('lm_lift', 39, 13), ('hb_wheelhouse', 43, 11), ('pf_signpost', 35, 7), ('pf_barricade', 28, 19), ('pf_barricade', 35, 19), ('wr_tent_bone', 38, 38), ('cv_ladder', 24, 60) if 0 else ('pf_minemouth', 9, 55), ('wr_tent_bone', 28, 92), ('hb_crates4', 44, 95), ('gt_tower', 24, 118) if 0 else ('gt_tower', 26, 119), ('gt_tower', 36, 119), ('pf_wlamp', 29, 14), ('pf_wlamp', 36, 14), ('pf_wlamp', 29, 30), ('pf_wlamp', 36, 31), ('pf_wlamp', 16, 42), ('pf_wlamp', 49, 41), ('pf_wlamp', 30, 53), ('pf_wlamp', 25, 59), ('pf_wlamp', 16, 72), ('pf_wlamp', 49, 72), ('pf_wlamp', 27, 73) if 0 else ('pf_wlamp', 38, 74),
                ('pf_wlamp', 29, 88), ('pf_wlamp', 36, 89), ('pf_wlamp', 30, 100), ('pf_wlamp', 36, 106), ('pf_wlamp', 30, 112), ('pf_wlamp', 36, 122), ('cv_pump', 26, 56), ('cv_pump', 36, 56), ('cv_cart', 24, 55), ('hb_boxes', 20, 36), ('hb_boxes', 40, 60), ('x_boulder_slate', 14, 14), ('x_boulder_slate', 47, 35), ('x_boulder_slate', 12, 55), ('x_boulder_slate', 19, 90), ('x_boulder_slate', 35, 110), ('x_boulder_slate', 44, 103)): h.put(n, x, y)
h.raws.append((2, 10, 57, K.P1('nr_wall_m')))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
