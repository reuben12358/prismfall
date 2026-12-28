"""The Slag Mesa (801).  The idea: candle wax.  Cogsworth tipped its slag off the top for sixty years and it ran down over the edge and set, so the mesa's got drips: every step of it hangs
down in round-ended tongues, with a pool still hot at the top of the ones they use.  0 the bottom, 4 the middle, 8 the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 #*84
// ----- the top
8-17| 9 .*46
7-17| 49 .*30
6-9| 74 .*9
// ----- the middle, west and east
21-34| 0 .*35
22-34| 50 .*34
// ----- the bottom
41-55| 25 .*33
40-46| 9 .*50
41-53| 54 .*18
47-52| 10 .*18
// ----- hot
4-7| 34 ~*13
8-10| 36 ~*11
30| 39 ~*6
31-34| 37 ~*9
// ----- the glass pool
2-3| 56 %%%%
4-6| 53 %*7
7-10| 52 %*10
11-12| 53 %*7
// ----- the sump
46| 15 %*6
47-52| 12 %*10
// ----- the roads
26-30| 0 _*34
14-16| 20 _*46
14-28| 20 ____
14-28| 62 ____
24-28| 51 _*33
28-44| 24 ____
28-44| 56 ____
42-44| 24 _*36
42-55| 32 _*5
// ----- what'll grow on it
10-12| 14 r*6
22-24| 2 r*8
32-33| 6 r*8
31-33| 66 r*7
14-16| 72 r*6
42-44| 61 r*6
48-50| 40 .
50-52| 48 r*6
51-53| 27 .
// ----- the odd stand of ash
41| 9 ###
52-53| 60 ####
'''
KEY = dict(r='tg_rust')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(84, 56, 61, rock('night'), "0-55| 0", COVER, KEY, wood=['x_dead_char', 'x_pine_ash'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron')], steps='night', shade='e', hedge='ash', ground=G4, pond=('auto', 'Cave Pool', 'pf'))
g = h.c != '#'
def drips(top, n, y, *tongues):
    """an edge that ran: straight where nothing was tipped, and a round-ended tongue wherever something was (x, half its width, how far it got)"""
    e = np.full(84, float(y))
    for x0, w, far in tongues:
        for x in range(84):
            if abs(x - x0) <= w: e[x] = max(e[x], y + far * np.sqrt(max(0, 1 - ((x - x0) / (w + .3)) ** 2)))
    e = np.round(e).astype(int); Y = np.arange(56)[:, None]
    for i in range(n): r = ND.grey_dilation(e, size=2 * i + 1) + i; h.raise_(top - i, Y <= r[None, :])
drips(4, 4, 35, (8, 5, 4), (15, 4, 3), (34, 3, 2), (41, 7, 3), (49, 3, 3), (68, 5, 4), (78, 4, 3)); drips(8, 4, 17, (5, 4, 4), (32, 5, 5), (41, 6, 7), (53, 5, 5), (72, 3, 3), (79, 4, 3))
h.ridges = True; h.settle(); h.wild = ~g & (h.ht % 4 == 0) & ND.binary_erosion(h.ht % 4 == 0, np.ones((3, 3)), border_value=1); h.wet &= ND.binary_erosion(np.isin(h.ht, (0, 4, 8)) & (h.ht == ND.maximum_filter(h.ht, 3)), np.ones((1, 1))) & (h.ht == ND.minimum_filter(h.ht, 3))
h.flight(20, 17, 4, 4, 'night'); h.flight(62, 17, 4, 4, 'night'); h.flight(24, 35, 4, 4, 'night'); h.flight(56, 35, 4, 4, 'night')
for n, x, y in (('pf_signpost', 6, 25), ('pf_signpost', 58, 25), ('pf_signpost', 79, 24), ('pf_signpost', 30, 53), ('lm_mast', 65, 9), ('lm_mast', 27, 8), ('lm_pylon', 5, 22), ('lm_pylon', 74, 21), ('hb_crane', 47, 13) if 0 else ('hb_crane', 23, 8), ('cv_cart', 52, 15), ('cv_cart', 26, 13), ('hb_crates4', 14, 9), ('lm_gen', 53, 30), ('gl_shed', 27, 47) if 0 else ('hb_barrel2', 27, 50), ('wr_tent_r', 26, 47), ('fw_brazier', 30, 49), ('nr_colfall', 17, 34) if 0 else ('nr_colfall', 64, 49), ('nr_col', 71, 44), ('nr_col', 55, 47), ('fw_brazier', 35, 41), ('fw_brazier', 47, 41),
                ('x_boulder_basalt', 47, 9), ('x_boulder_basalt', 72, 13), ('x_boulder_basalt', 11, 15), ('x_boulder_basalt', 31, 28), ('x_boulder_basalt', 28, 22), ('x_boulder_basalt', 53, 24) if 0 else ('x_boulder_basalt', 81, 32), ('x_boulder_basalt', 11, 44), ('x_boulder_basalt', 45, 46), ('x_boulder_basalt', 39, 51), ('x_boulder_basalt', 63, 52), ('x_boulder_basalt', 23, 44), ('x_boulder_basalt', 60, 31), ('x_dead_char', 15, 8), ('x_dead_char', 3, 31), ('x_dead_char', 70, 29), ('x_dead_char', 43, 47), ('x_dead_char', 77, 9), ('x_dead_char', 60, 47)): h.put(n, x, y)
for x in [*range(4, 20), *range(66, 82)]: h.raws.append((2, x, 27 if x < 40 else 25, K.P1('cv_rail_h')))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
