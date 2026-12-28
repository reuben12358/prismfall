"""Sunbleach Flats (613).  The idea: the one flat place in the desert, and what they do with it is hang washing.  The linen goes up red at one end of a row and comes down white at the
other.  In the middle stands the only rock, with the temple in it, and everything goes round.  0 the flats, 3 the ledge, up to 6 the rock."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 #*110
// ----- in from the Sandgate
0-5| 52 .*7
6-14| 36 .*42
14-20| 60 .*17
// ----- the west field
15-34| 7 .*30
14-17| 30 .*10
31-34| 0 .*10
// ----- round the south of the rock
31-40| 34 .*36
31-36| 0 .*60
// ----- the east field
20-36| 60 .*42
20-24| 84 .*8
// ----- south to the ribs
40-63| 50 .*9
40-58| 44 .*17
// ----- the red tent's hollow
43-51| 15 .*13
51-59| 17 .*34
// ----- the well
39-48| 66 .*20
44-53| 77 .*32
48-59| 92 .*16
// ----- the ledge
10-17| 81 .*10
42-50| 47 _*6
// ----- the well itself
45| 82 ~~~~
46| 80 ~*7
47-48| 79 ~*8
49-50| 80 ~*6
// ----- what grows
8-10| 68 a*7
30-32| 14 a*8
38-40| 36 a*6
44-47| 23 a*3
50-52| 97 a*6
33-34| 88 a*8
55-57| 27 a*9
47-50| 56 a*4
'''
KEY = dict(a='tg_straw')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(110, 64, 56, rock('chalk'), "0-63| 0", COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='chalk', shade='e', hedge='dry', ground=DIRT)
g = h.c != '#'; up = g & h.box(79, 8, 92, 17); h.wild[:] = False; valley(h, 6, g & ~up); h.ht[up] = 3; h.ridges = True
h.settle(); h.flight(85, 17, 3, 3, 'chalk')
Y, X = np.mgrid[0:64, 0:110]; rip = (h.ht >= 6) & ((X + 2 * Y) % 7 < 3) & (Y % 2 == 0)
for y, x in np.argwhere(rip): h.tile('wr_ripple%d' % ((x + y) % 3), (x, y))
h.put('pf_minemouth', 54, 28); h.raws += [(1, 55, 30, 22778), (2, 55, 30, 0)]
CLOTH = ['hb_rugline', 'hb_rugline', 'hb_rugline2', 'hb_dyeline', 'hb_washline', 'hb_washline']
def line(y, xs, order=1):
    """one row of frames, from the vat to the sun"""
    for x, n in zip(xs, CLOTH[::order]): h.put(n, x, y)
line(17, (10, 14, 18, 23, 27, 31)); line(21, (10, 14, 18, 23, 27, 31)); line(26, (10, 14, 18))
line(23, (63, 67, 71, 75, 79, 83), -1); line(28, (63, 67, 71, 77, 81, 85), -1)
h.lay(613, 14, 40, 34, 54, only=['wr_wartent']); h.lay(613, 74, 38, 104, 60, only=['wr_tent_bone', 'wr_well']); h.lay(613, 44, 0, 66, 12, only=['wr_ban_bone', 'fw_brazier', 'pf_lantern'])
for n, x, y in (('pf_beacon', 47, 31), ('pf_beacon', 62, 31), ('pf_signpost', 52, 35), ('pf_signpost', 50, 5), ('pf_signpost', 50, 58), ('wr_tent_bone', 30, 28), ('wr_tent_w', 95, 25), ('wr_tent_w', 74, 38), ('wr_bonecart', 32, 24), ('wr_supply', 97, 30), ('hb_tubs', 8, 22) if 0 else ('hb_cask', 9, 24), ('hb_cask', 10, 24), ('x_dead_bone', 12, 11) if 0 else ('x_dead_bone', 40, 35), ('x_dead_bone', 72, 11), ('x_dead_bone', 100, 45), ('x_dead_bone', 58, 47),
                ('x_boulder_salt', 44, 8), ('x_boulder_salt', 70, 40), ('x_boulder_salt', 33, 32), ('x_boulder_salt', 98, 34), ('x_boulder_salt', 20, 56), ('nr_ruin', 83, 10), ('nr_col', 53, 33), ('nr_col', 57, 33), ('hb_salt0', 38, 9), ('hb_salt1', 92, 48), ('hb_salt2', 26, 54)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
