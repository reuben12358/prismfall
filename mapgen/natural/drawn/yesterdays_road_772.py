"""Yesterday's Road (772).  The idea: fold it at the middle and the two halves lie on top of each other.  Same court, same toll-house, same three stones, north and south, because you've
already been where you're going; the sundial's on the fold.  0 is the dark, 3 the road."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
half = '''
0-10| 26 .*24
11-15| 24 .*16
11-13| 40 .*10
0-9| 40 .*11
0-15| 32 _*5
5-7| 38 .
3-5| 26 v*4
12-14| 25 .
13-14| 26 b*4
3-4| 45 b*5
'''
def fold(t):
    """the same again, upside down"""
    out = []
    for l in t.strip().split('\n'):
        r, rest = l.split('|', 1); a, _, b = r.partition('-'); b = b or a; out.append('%d-%d|%s' % (63 - int(b), 63 - int(a), rest))
    return '\n'.join(out)
COVER = '''
0-63| 0 '*72
// ----- the middle, where the fold is
25-37| 26 .*46
25-37| 32 _*5
28-37| 14 .*14
26-35| 54 .*18
''' + half + fold(half) + '''
// ----- what the south court has that the north doesn't: a little more of everything
50-58| 48 .*9
58-63| 17 .*14
53-57| 21 .*6
30-32| 36 _*36
33-34| 44 b*7
28-29| 44 v*7
35-36| 56 v*6
33-35| 18 v*6
27-28| 62 b*5
55-57| 51 v*5
// ----- the fold's own floor
'''
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(72, 64, 60, rock('night'), "0-63| 0", COVER, KEY, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'dusk')], steps='night', shade='n', ground=G4)
isles(h); grate(h, 32, 36, 16, 25); grate(h, 32, 36, 38, 47)
h.put('lm_sun', 32, 29)
T, P = 'x_tree_night', 'x_pine_night'
for n, x, y in ((T, 27, 6), (P, 47, 5), (T, 41, 12), (P, 28, 1), (P, 38, 1), (T, 27, 47), (P, 47, 54) if 0 else (P, 28, 58), (P, 38, 58), (T, 41, 47), (T, 20, 26), (P, 24, 34), (T, 52, 33), (P, 64, 33), (T, 48, 26), (P, 26, 27)): h.put(n, x, y)
for y in (4, 8, 13): h.put('nr_col', 31, y); h.put('nr_col', 37, y); h.put('nr_col', 31, 62 - y); h.put('nr_col', 37, 62 - y)
h.house('gl_shed', 42, 8); h.house('gl_shed', 42, 56)
for n, x, y in (('pf_roadstone', 30, 7), ('pf_roadstone', 30, 14), ('pf_roadstone', 30, 24), ('pf_roadstone', 30, 30), ('pf_roadstone', 30, 36), ('pf_roadstone', 30, 48), ('pf_roadstone', 30, 55), ('pf_signpost', 38, 10), ('pf_signpost', 38, 58), ('pf_signpost', 58, 27), ('fw_brazier', 39, 26), ('fw_brazier', 39, 36), ('fw_brazier', 29, 27), ('fw_brazier', 29, 34), ('mn_statue', 40, 5), ('mn_statue', 40, 52), ('mn_mirror', 49, 11), ('mn_mirror', 49, 48), ('x_boulder_violet', 46, 12), ('x_boulder_violet', 25, 13), ('x_boulder_violet', 25, 49), ('x_boulder_violet', 60, 34), ('L_stal', 20, 36), ('L_stal', 66, 27), ('L_stal', 53, 51)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
