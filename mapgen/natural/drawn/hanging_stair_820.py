"""The Hanging Stair (820).  The idea: you're going down a wall.  Four ledges, one under another, each only as deep as a house and its washing, and what Zenith pours away goes down the
wall beside you the whole time: over one ledge, across it in a gutter, and over the next.  0 the foot, 4, 8 and 12 the ledges."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-71| 0 #*72
// ----- the head of it
0-9| 25 .*28
// ----- the first ledge
14-25| 10 .*54
// ----- the second
31-43| 19 .*46
34-40| 65 .*7
// ----- the foot
49-65| 9 .*52
66-71| 28 .*20
// ----- the wall between them
10-13| 20 .*38
26-30| 14 .*50
44-48| 16 .*46
// ----- the outflow, all the way down
3-9| 20 ~*5
10-13| 20 ~*5
14-23| 20 ~*5
24-30| 22 ~*5
31-42| 22 ~*5
43-52| 22 ~*5
53-60| 21 ~*7
56-59| 46 ~*7
// ----- the way down
0-10| 34 _*5
14-17| 34 _*5
16-18| 12 _*48
17-25| 56 ____
31-37| 56 ____
35-38| 34 _*38
36-43| 34 ____
49-62| 34 ____
57-60| 12 _*34
60-71| 34 _*5
69-71| 32 _*13
// ----- what grows on a wall
22-24| 28 b*7
41-42| 28 b*5
40-42| 44 b*8
51-53| 10 b*7
62-64| 50 b*7
4-6| 44 b*6
22-24| 45 v*5
'''
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(72, 72, 60, rock('slate'), "0-71| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='slate', shade='n', hedge='night', ground=G4)
g = h.c != '#'; h.wild[:] = False
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(71, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 71, 44)); scarp(8, 4, (0, 71, 26)); scarp(12, 4, (0, 71, 10)); d = ND.distance_transform_cdt(~np.pad(g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = h.ht + np.minimum(d, 3); h.ridges = True; h.settle()
h.flight(34, 10, 5, 4, 'slate'); h.flight(56, 26, 4, 4, 'slate'); h.flight(34, 44, 4, 4, 'slate')
h.raws += [(z, int(x), int(y), K.P1('L_m3a' if (x + y) % 2 else 'L_m3b') if z == 0 else 0) for y, x in np.argwhere(d >= 4) for z in (0, 1, 2)]                       # and the dark, where the wall goes on
h.planks(18, 16, 26, 18, 'pier'); h.planks(20, 35, 28, 37, 'pier'); h.planks(19, 57, 29, 60, 'pier')
def home(n, dx, dy):
    S = K.STAMPS[n]; h.put(n, dx, dy - S['h'])
for n, x, y in (('wh_a', 26, 7), ('wh_c', 42, 7), ('wh_b', 46, 8) if 0 else ('wh_c', 47, 25), ('wh_a', 42, 34) if 0 else ('gl_shed', 60, 21), ('wh_d', 58, 35) if 0 else ('wh_c', 45, 35), ('wh_a', 12, 57), ('wh_c', 44, 56) if 0 else ('wh_a', 41, 56), ('wh_c', 53, 57)): home(n, x, y) if n in K.STAMPS else print('no', n)
for n, x, y in (('gt_tower', 29, 0) if 0 else ('lm_arclamp', 33, 5), ('lm_arclamp', 39, 5), ('pf_signpost', 39, 8), ('pf_signpost', 15, 24), ('lm_pylon', 12, 14), ('hb_crane', 16, 20), ('lm_lift', 40, 34), ('lm_lift', 30, 14) if 0 else ('lm_lift', 30, 33), ('fw_brazier', 44, 19), ('hb_washline', 28, 20), ('hb_washline', 48, 38), ('hb_washline', 12, 61), ('hb_washline', 30, 51), ('hb_crates4', 53, 24), ('hb_crates4', 29, 39) if 0 else ('hb_boxes', 60, 40), ('hb_boxes', 42, 22), ('hb_barrel2', 54, 15), ('hb_barrel2', 63, 25), ('hb_barrel2', 31, 41), ('lm_noodles', 38, 21), ('lm_noodles', 53, 39), ('sh_campfire', 30, 62), ('lm_arclamp', 32, 19), ('lm_arclamp', 54, 19), ('lm_arclamp', 38, 39), ('lm_arclamp', 61, 32), ('lm_arclamp', 32, 53), ('lm_arclamp', 39, 53), ('lm_arclamp', 32, 63), ('lm_arclamp', 39, 63), ('gt_tower', 29, 61) if 0 else ('gt_tower', 45, 64), ('gt_tower', 28, 64), ('x_boulder_slate', 12, 22), ('x_boulder_slate', 21, 41), ('x_boulder_slate', 52, 41), ('x_boulder_slate', 13, 54), ('x_boulder_slate', 57, 51), ('x_boulder_slate', 33, 23) if 0 else ('hb_junk', 25, 62) if 'hb_junk' in K.STAMPS else ('nr_ruin', 22, 62)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
