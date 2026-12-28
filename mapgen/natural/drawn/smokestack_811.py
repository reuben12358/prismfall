"""The Smokestack Parade (811).  The idea: it's a street front with no street behind it.  Nine chimneys in a row on a terrace, a works behind each, all facing you, and a processional
road underneath as straight as a ruler with three clocks to walk past.  The ninth chimney's off at the end by itself and there's no works there.  0 the parade, 4 the terrace."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 #*120
// ----- the terrace
10-20| 8 .*92
3-20| 100 .*16
2-10| 53 .*7
4-10| 8 .*10
// ----- the parade
26-36| 0 .*120
37-42| 42 .*40
// ----- south to Cogsworth
37-63| 53 .*18
49-51| 52 .*24
// ----- the avenue, end to end
30-34| 0 _*118
17-19| 9 _*98
19-30| 18 ____
19-30| 56 ____
19-30| 94 ____
34-63| 58 _*5
10-17| 107 ____
// ----- what the furnaces throw out
37-40| 74 ~*8
49| 41 ~*5
50-53| 38 ~*9
54-56| 36 ~*9
57-58| 37 ~*5
48-49| 79 ~*6
50-54| 76 ~*10
55-57| 78 ~*9
35-36| 30 ~*7
// ----- weeds
28-29| 4 r*6
35-36| 10 r*8
28-29| 40 r*7
35-36| 86 r*9
38-40| 44 r*6
28-29| 78 r*7
45-47| 66 r*4
12-14| 111 r*4
53-55| 54 .
// ----- clipped hedge, because it's a parade
29| 26 hhhhhhhh
29| 66 hhhhhhhh
35| 44 .
35| 66 hhhhhh
'''
KEY = dict(r='tg_rust')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(120, 64, 61, rock('grey'), "0-63| 0", COVER, KEY, wood=['x_pine_ash', 'x_dead_char', 'x_pine_ash'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron')], steps='grey', shade='e', hedge='ash', ground=G4)
for i in range(4): h.level(4 - i, (0, 119, 21 + i))
h.settle(); h.wet &= h.ht == 0
for x in (18, 56, 94): h.flight(x, 21, 4, 4, 'grey')
W = ['th_ac', 'th_k', 'th_p', 'th_k', 'th_ac', 'th_k', 'th_p', 'th_k']
for i, x in enumerate((12, 23, 34, 45, 56, 67, 78, 89, 108)):                                          # nine stacks; eight works
    if i < 8:
        S = K.STAMPS[W[i]]; h.put(W[i], x + 3 if i != 4 else x + 4, 16 - S['h'] + 1 - 1)
    h.put('lm_mast', x - 1 if i != 0 else 10, 11 if i < 8 else 6); y = 8 if i < 8 else 3
    if i < 8: h.raws += [(2, (x - 1 if i else 10) + c, y + r, int(K.STAMPS['fw_smoke_a']['layers'][z][r][c])) for r in range(K.STAMPS['fw_smoke_a']['h']) for c in range(K.STAMPS['fw_smoke_a']['w']) for z in range(3) if K.STAMPS['fw_smoke_a']['layers'][z][r][c]]
for x in (24, 60, 93): h.put('lm_clock', x, 26)
for x in range(6, 118, 8): h.put('lm_bannerlamp', x, 27) if x not in (22, 62, 94, 54) and not 17 < x < 23 else None
for x in (12, 28, 36, 44, 52, 68, 76, 84, 100, 108): h.put('lm_arclamp', x, 34) if x != 52 else None
for n, x, y in (('pf_signpost', 8, 30), ('pf_signpost', 58, 30), ('pf_signpost', 57, 59), ('pf_signpost', 13, 15) if 0 else ('lm_news', 12, 15), ('lm_news', 55, 15), ('gl_tables', 57, 0) if 0 else ('lm_statue', 53, 6), ('wr_tent_r', 52, 48) if 0 else ('lm_shelter', 53, 47), ('lm_bench', 53, 51), ('hb_crane', 30, 36) if 0 else ('hb_crates4', 26, 35), ('hb_crates4', 80, 36), ('lm_gen', 48, 27), ('lm_gen', 72, 27), ('lm_gen', 104, 27), ('hb_barrel2', 34, 28), ('cv_cart', 110, 28), ('x_boulder_grey', 49, 38), ('x_boulder_grey', 113, 35), ('x_boulder_grey', 3, 35), ('x_boulder_grey', 65, 53), ('x_boulder_grey', 101, 4), ('gt_tower', 54, 56), ('gt_tower', 66, 56), ('lm_statue', 64, 38), ('lm_statue', 55, 38), ('lm_bannerlamp_w', 56, 43), ('lm_bannerlamp_w', 64, 43), ('lm_bannerlamp_w', 56, 53), ('lm_bannerlamp_w', 64, 53), ('hb_boxes', 14, 5), ('hb_crates4', 9, 8)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
