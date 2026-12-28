"""The Dry Tide (810).  The idea: the tide's out and it isn't coming back.  North's the old shore, with its cliff and its boats; south's the bottom of the sea, and the sandbars still lie on
it the way the last tide left them, one behind another, so you can't walk straight across.  0 the seabed, 1 the bars, 4 the shore."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-59| 0 #*96
// ----- the shore
0-6| 25 .*27
5-9| 19 .*34
9-17| 14 .*47
12-18| 34 .*42
14-20| 36 .*26
12-19| 74 .*22
5-12| 77 .*12
// ----- the bottom of the sea
23-50| 0 .*62
21-24| 11 .*12
24-47| 62 .*32
51-52| 14 .*40
// ----- what's left of it
31| 47 ~*7
32-34| 42 ~*14
35-38| 40 ~*16
39| 43 ~*13
40| 52 ~*5
42-43| 14 ~*10
44-47| 11 ~*14
48| 15 ~*10
// ----- the roads
0-14| 34 _*5
13-17| 74 _*22
14-16| 18 _*60
14-20| 16 ____
18-28| 16 ____
14-28| 36 ____
17-28| 70 ____
28-31| 0 _*40
26-30| 36 _*36
// ----- what's drying
16-17| 40 .
33-35| 8 a*6
41-43| 28 a*6
47-49| 32 a*7
36-38| 58 a*7
33-36| 74 a*7
43-45| 80 a*6
24-26| 24 a*6
11-13| 26 a*7
18-19| 50 a*6
7-9| 84 a*4
47-49| 3 a*6
3-5| 42 a*5
'''
KEY = dict(a='tg_straw')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(96, 60, 60, rock('bone'), "0-59| 0", COVER, KEY, wood=['x_dead_bone'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='bone', shade='e', hedge='char', ground=G4)
Y, X = np.mgrid[0:60, 0:96]; g = h.c != '#'; h.wild[:] = False
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(95, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 30, 19), (31, 61, 21), (62, 95, 20)); d = ND.distance_transform_cdt(~np.pad(g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = h.ht + np.minimum(d, 3); h.ridges = True; h.settle()
road = np.array([[c == '_' for c in r] for r in h.c])
def bar(cx, cy, w, t):
    """a sandbar: long, low, bent like the edge of a wave"""
    m = np.zeros((60, 96), bool)
    for x in range(int(cx - w), int(cx + w) + 1):
        if 0 <= x < 96: y = cy - int(round(((x - cx) / w) ** 2 * 2.4)); m[y - t:y + 1, x] = True
    m &= (h.ht == 0) & ~(h.c == '~') & ~road & g; h.raise_(1, ND.binary_opening(m, np.ones((3, 3))))
for b in ((9, 40, 7, 3), (30, 46, 7, 2), (48, 45, 7, 3), (64, 34, 5, 3), (68, 41, 6, 3), (84, 31, 7, 3), (86, 41, 6, 3), (24, 34, 0, 0), (52, 50, 0, 0), (8, 26, 6, 2), (30, 26, 4, 2), (51, 25, 7, 2) if 0 else (50, 25, 0, 0), (84, 27, 7, 2), (6, 46, 0, 0)):
    if b[2]: bar(*b)
h.wet &= h.ht == 0; h.wild = ~g & (h.ht % 4 == 3)
h.flight(16, 19, 4, 4, 'bone'); h.flight(36, 21, 4, 4, 'bone'); h.flight(70, 20, 4, 4, 'bone'); h.planks(38, 35, 57, 37, 'pier')
for x in (20, 23, 29, 32, 35): h.put('pf_whalebone', x, 34); h.put('pf_whalebone', x, 39)              # the ship: her ribs, port and starboard
h.put('wr_tower_wreck', 17, 37) if 0 else None
for n, x, y in (('pf_signpost', 89, 13), ('pf_signpost', 43, 17), ('pf_signpost', 5, 32), ('wr_tent_bone', 40, 15) if 0 else ('wr_tent_bone', 41, 11), ('hb_crates4', 45, 13), ('fw_brazier', 37, 17), ('pf_well', 60, 13) if 'pf_well' in K.STAMPS else ('hb_barrel2', 60, 14), ('hb_boat1', 24, 41), ('hb_boat2', 9, 34), ('hb_boat2', 47, 38), ('hb_boat2', 21, 8), ('hb_boat1', 48, 33), ('pf_anchor', 37, 36), ('pf_anchor', 30, 18) if 0 else ('hb_boxes', 13, 26), ('wr_tent_bone', 5, 25), ('wr_bonecart', 11, 28), ('wr_ban_bone', 34, 14) if 'wr_ban_bone' in K.STAMPS else ('fw_ban_i', 33, 13), ('wr_tent_bone', 76, 40), ('wr_bonecart', 68, 43), ('sh_crates', 72, 44), ('pf_minemouth', 81, 7), ('fw_brazier', 80, 9), ('fw_brazier', 84, 9),
                ('x_dead_bone', 28, 8), ('x_dead_bone', 50, 8), ('x_dead_bone', 78, 9), ('x_dead_bone', 88, 26) if 0 else ('x_dead_bone', 90, 33), ('x_dead_bone', 44, 24), ('x_dead_bone', 2, 36) if 0 else ('x_dead_bone', 58, 46), ('x_dead_bone', 25, 1) if 0 else ('x_dead_bone', 47, 2), ('x_boulder_salt', 30, 6), ('x_boulder_salt', 18, 10), ('x_boulder_salt', 55, 13), ('x_boulder_salt', 65, 13), ('x_boulder_salt', 88, 18), ('x_boulder_salt', 13, 37), ('x_boulder_salt', 40, 47), ('x_boulder_salt', 58, 30), ('x_boulder_salt', 76, 29), ('x_boulder_salt', 90, 45), ('x_boulder_salt', 27, 49), ('x_boulder_salt', 5, 42), ('wr_bones1', 33, 32), ('wr_bones0', 47, 48), ('wr_bones1', 79, 36), ('wr_bones0', 12, 24)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
