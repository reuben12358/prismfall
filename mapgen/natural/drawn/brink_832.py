"""The Brink (832).  The idea: a seafront with no sea.  One long terrace of grand hotels all looking the same way, a promenade under them as wide as a square, a brass rail the whole
length of it, and past the rail there isn't anything.  0 is the drop, 3 the promenade, 4 the hotels' terrace."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 '*88
// ----- the terrace of hotels
5-15| 12 .*62
0-5| 56 .*17
// ----- the promenade
16-31| 0 .*88
32-33| 6 .*20
32-33| 58 .*22
34-37| 60 .*16
// ----- the bay with the two telescopes
32-38| 34 .*20
39-40| 37 .*14
// ----- the lift-head's balcony, hung underneath
42-48| 54 .*24
// ----- pavings
0-14| 63 _*5
12-14| 14 _*58
14-21| 20 ____
14-21| 39 ____
14-21| 63 _*5
21-28| 0 _*88
28-39| 42 ____
28-37| 68 ____
43-46| 56 _*20
// ----- gardens
17-19| 4 p*7
17-19| 28 b*8
17-19| 48 v*8
17-19| 74 p*8
30-32| 10 v*8
30-32| 24 b*7
30-32| 60 p*6
30-31| 76 v*7
35-37| 35 v*4
35-37| 48 b*4
2-4| 57 p*4
44-46| 72 .
'''
KEY = dict(v='tg_violet', b='tg_ash', p='tg_pink')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(88, 56, 60, rock('chalk'), "0-55| 0", COVER, KEY, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'dusk')], steps='chalk', shade='n', ground=G4)
isles(h, higher=((12, 0, 73, 15),)); grate(h, 68, 71, 38, 42, False)
for x, w in ((20, 4), (39, 4), (63, 5)): h.flight(x, 15, w, 1, 'chalk')
g = h.c != "'"; R = K.P1('lm_railing_m')                                                               # the rail: wherever the ground stops on the side with the view
for y in range(16, 55):
    for x in range(88):
        if g[y, x] and not g[y + 1, x] and not 67 < x < 72 and y != 48: h.raws.append((2, x, y, R))
x = 19                                                                                                 # the hotels, shoulder to shoulder
for n in ('th_p', 'th_ac', 'th_aa', 'th_x', 'th_ac', 'th_p', 'th_aa', 'th_ac', 'th_i'):
    S = K.STAMPS[n]
    if x < 63 <= x + S['w']: x = 69
    if x + S['w'] > 74: break
    h.put(n, x, 12 - S['h']); x += S['w'] + (0 if x != 13 else 0)
for x in range(4, 86, 8): h.put('lm_arclamp', x, 18) if not any(a - 2 < x < b + 2 for a, b in ((20, 23), (39, 42), (63, 67))) else None
for x in range(8, 86, 10): h.put('lm_bench', x, 29) if not 40 < x < 47 and not 66 < x < 73 else None
for n, x, y in (('lm_viewer', 43, 38), ('lm_viewer', 47, 38), ('lm_viewer', 12, 31), ('lm_viewer', 30, 29) if 0 else ('lm_viewer', 22, 31), ('lm_viewer', 82, 29) if 0 else ('lm_viewer', 62, 31), ('lm_sun', 41, 29) if 0 else ('lm_statue', 36, 33), ('lm_statue', 50, 33), ('pf_signpost', 62, 12), ('pf_signpost', 8, 21), ('lm_kiosk', 33, 18), ('lm_kiosk', 57, 18), ('lm_shelter', 45, 17) if 0 else ('lm_news', 45, 17), ('lm_holo', 25, 17), ('hb_crane', 73, 42) if 0 else ('lm_lift', 58, 41), ('fw_brazier', 56, 42) if 0 else ('hb_boxes', 75, 44), ('lm_topiary', 19, 13), ('lm_topiary', 24, 13), ('lm_topiary', 38, 13), ('lm_topiary', 43, 13), ('lm_topiary', 62, 14) if 0 else ('lm_topiary', 68, 13), ('fw_stone', 66, 35) if 0 else ('fw_stone', 64, 33), ('lm_statue', 14, 8), ('lm_tree', 16, 6)): h.put(n, x, y)
for x, y in ((6, 44), (24, 48), (36, 6) if 0 else (2, 5), (80, 5), (80, 38), (44, 50)): adrift(h, 'lm_airship', x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
