"""Briar Hall, the Throne Room (287).
WHO BUILT IT   The tree.
WHAT IT'S FOR  Hiding in, first.  Then somebody was found in here, and said he was king.
WHAT'S HAPPENED SINCE   It's been hers for sixty-one years.  Every one of them's had the walls back a bit, to make room, and the tree's let them.
THE BIG THING  You're inside the tree.  The floor's its rings, dark at the bark and pale at the heart, and the throne's on the heart of it, and grew there.  It's got thorns on.
THE PLAN       Round, and not quite, the way a tree is; the heart's nowhere near the middle.  One way in.
SMALL PLACES   The ribbons along the back: one for every promise anybody's made in here.  They go back a long way, and somebody checks them.  The green chair, which is the Prince's.  He's brought something for her to sign.
The same house as 286, which is the other side of the door."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 27, 27; P1 = K.P1
f = np.full((H, W), ' ')
# ---- the rings, outermost first, a row at a time: where each one starts and stops.  They're closer together on the north, where it never got the sun
RINGS = (('d', ((6, 9, 17), (7, 7, 19), (8, 5, 21), (9, 4, 22), (10, 3, 23), (11, 3, 23), (12, 2, 24), (13, 2, 24), (14, 2, 24), (15, 2, 24), (16, 2, 24), (17, 3, 23), (18, 3, 23), (19, 4, 22), (20, 5, 21), (21, 7, 19), (22, 9, 17), (23, 11, 15), (24, 11, 15), (25, 11, 15), (26, 12, 14))),
         ('p', ((7, 9, 17), (8, 7, 19), (9, 6, 21), (10, 5, 22), (11, 4, 22), (12, 4, 23), (13, 3, 23), (14, 3, 23), (15, 3, 23), (16, 4, 22), (17, 4, 22), (18, 5, 21), (19, 6, 20), (20, 8, 18), (21, 10, 16))),
         ('d', ((7, 10, 16), (8, 8, 18), (9, 7, 19), (10, 7, 20), (11, 6, 20), (12, 6, 21), (13, 5, 21), (14, 5, 21), (15, 6, 20), (16, 6, 20), (17, 7, 19), (18, 8, 17), (19, 11, 15))),
         ('p', ((7, 10, 16), (8, 9, 17), (9, 8, 18), (10, 8, 19), (11, 7, 19), (12, 7, 20), (13, 7, 20), (14, 7, 19), (15, 7, 19), (16, 8, 18), (17, 9, 16), (18, 11, 14))),
         ('d', ((7, 11, 15), (8, 10, 16), (9, 10, 17), (10, 9, 17), (11, 9, 18), (12, 9, 17), (13, 9, 17), (14, 10, 16), (15, 11, 15))),
         ('p', ((7, 11, 15), (8, 11, 15), (9, 11, 16), (10, 10, 16), (11, 10, 16), (12, 10, 16), (13, 11, 15), (14, 12, 14))),
         ('h', ((7, 12, 14), (8, 12, 14), (9, 12, 14), (10, 12, 15), (11, 12, 14))))
for k, rows in RINGS:
    for y, a, b in rows: f[y, a:b + 1] = k
ROOM = dict(d=('bark', ['fl_mauve'], 4), p=('bark', ['fl_oak'], 4), h=('bark', ['fl_clay'], 4)); TRIM = 'wl_mahogany'
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
h = Sketch(W, H, 59, rock('chalk'), "0-26| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_oak')); h.wild[:] = False
def bark(x, j, n, left, right):
    """the inside of it: the grain goes straight up"""
    return (4952 if not left else 4954 if not right else 4953) if j == 0 else (4936 if not left else 4938 if not right else 4937) if j == n - 1 else (4944 if not left else 4946 if not right else 4945)
def build():
    """floors, the walls that stand over them, and the dark with an edge to it, all in real pieces.  Walls go on the bottom sheet, so that things can hang on them"""
    fl = f != ' '; wall = {}; inside = lambda x, y: 0 <= x < W and 0 <= y < H and bool(fl[y, x] or (x, y) in wall)
    for y, x in np.argwhere(fl):
        for j in range(ROOM[f[y, x]][2]):
            if y - 1 - j < 0 or fl[y - 1 - j, x]: break
            wall.setdefault((int(x), int(y) - 1 - j), (ROOM[f[y, x]][0], j, ROOM[f[y, x]][2]))
    for y in range(H):
        for x in range(W):
            if fl[y, x]: F = ROOM[f[y, x]][1]; h.raws.append((0, x, y, P1(F[(x * 7 + y * 3) % len(F)]))); continue
            if (x, y) in wall: k, j, n = wall[x, y]; same = lambda q: wall.get((q, y), (0, 9))[:2] == (k, j); h.raws += [(0, x, y, WALL[k](x, j, n, same(x - 1), same(x + 1))), (2, x, y, 505)]; continue
            side = tuple(int(inside(*q)) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)))
            at = rooms.EDGE[side] if any(side) else next((p for p, q in zip(((5, 3), (6, 3), (5, 4), (6, 4)), ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))) if inside(*q)), (1, 1)); h.raws += [(0, x, y, bit(TRIM, *at)), (2, x, y, 505)]
WALL = dict(bark=bark); build()
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.raws += [(2, x, 26, 505) for x in (12, 13, 14)]
# ================================ THE THRONE.  It grew
P(('nt_deadtree', 12, 5),); T('mn_chairR_down', (13, 8))
def rose(y, a, b):
    """a run of it: a left end, a right end, thick in between, the same as what's come down the hill outside"""
    for x in range(a, b + 1): T(5608 if x == a else 5611 if x == b else 5609 + (x + y) % 2, (x, y))
rose(7, 9, 11); rose(8, 7, 9); rose(9, 5, 7); rose(10, 4, 5); rose(7, 15, 17); rose(8, 11, 12); rose(8, 14, 15)
T(5868, (9, 5), (16, 4)); T(5869, (10, 6), (7, 6), (17, 5)); T(5870, (11, 6), (8, 7), (15, 6)); T('mn_ivy0', (5, 7), (4, 8)); T('mn_ivy1', (6, 6), (3, 9))
# ---- hers: tea, a stool, and the stick
T('mn_tea', (11, 9)); T('mn_umbrella', (10, 9)); P(('mn_candelabra', 9, 10))
# ---- his: the green chair, and the thing he'd like signed
T('mn_chair_down', (17, 9)); T('mn_table_s', (18, 9)); T(2861, (18, 9))
# ================================ THE RIBBONS
P(('pf_p_laundry', 9, 3), ('pf_p_laundry', 15, 3), ('pf_p_laundry', 15, 5), ('pf_p_laundry', 20, 7))
# ================================ for whoever's waiting to be seen: logs, more or less round the rings
P(('pf_logbench', 5, 15), ('pf_logbench', 7, 18), ('pf_logbench', 20, 14), ('pf_logbench', 17, 19), ('pf_logbench', 20, 17)); T(5147, (4, 13), (22, 12), (9, 20))
T('cv_shelf', (2, 13), (23, 17)); T('cv_fung0', (3, 18), (24, 13)); T('cv_fung1', (22, 19), (2, 15)); T('nt_fern1', (4, 19), (23, 10)); T('gr_tuft1', (11, 22), (15, 24)); T('gr_clover0', (12, 24), (14, 21))
# ================================ who's here
L('COTTONEE', 12, 9, face='down', why="is what she puts her feet on.  It was asked")
L('SUDOWOODO', 3, 11, 'flies', [(3, 11)], face='right', why="thinks it's passing for part of the wall.  Everybody's too polite")
L('TREVENANT', 22, 10, face='left', why="holds the roof up on this side, or says it does")
L('SHIINOTIC', 11, 21, face='right', why="lights the door.  The other one's gone to get something"); L('MORELULL', 17, 21, face='left', why="is the other one.  It's shorter")
L('SPRITZEE', 15, 12, 'flies', [(15, 12)], face='left', why="goes along the ribbons, and can tell you whose each one was, and whether they kept it")
L('BUDEW', 8, 15, face='up', why="has come about a promise, and is next")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
