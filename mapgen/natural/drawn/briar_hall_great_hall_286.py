"""Briar Hall, the Great Hall (286).
WHO BUILT IT   The first Thorne.  Whole timber, up against a tree, to save himself a wall.
WHAT IT'S FOR  Dinners.
WHAT'S HAPPENED SINCE   Nobody's ever cut anything back.  He put up four posts to hold the roof, green, in a hurry, and they took.  The west wing came down two years ago, and the roses out of the garden have come in at the door it used
               to be on the other side of.  They lay the table round them.
THE BIG THING  The back wall of this hall's a tree, and the way to the Queen's the door in it.
THE PLAN       A barn: one big oblong, a door at one end, four posts.  Three of the posts have got leaves on.  The fourth's a stump.  The king who had it cut didn't see the year out, and nobody's brought it up since.
TWO ENDS       West, roses.  East, dinner.
The same house as 287 (inside the tree), 288 (what they say about themselves) and 289 (what's under it)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 33, 25; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, x0, y0, x1, y1): f[y0:y1 + 1, x0:x1 + 1] = k
box('h', 4, 7, 26, 21); box('h', 12, 5, 19, 6); box('h', 14, 22, 18, 24); box('h', 27, 13, 28, 13); box('h', 1, 13, 3, 17)
ROOM = dict(h=('frame', ['fl_parquet'], 3)); TRIM = 'wl_mahogany'
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
h = Sketch(W, H, 59, rock('chalk'), "0-24| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_parquet')); h.wild[:] = False
# ---- the walls: timber and plaster, a panel at a time.  P plain, L lattice, I lattice with the ivy through it, D a lit window, A an arched one
PANEL = dict(P=((5904, 5905, 5906), (5912, 5913, 5914), (5920, 5921, 5922)), L=((5907, 5908, 5909), (5915, 5916, 5917), (5923, 5924, 5925)), I=((5893, 5894, 5895), (5901, 5902, 5903), (5923, 5924, 5925)))
SET = {}
def panels(x, kinds):
    for k in kinds:
        for i in range(3): SET[x + i] = (k, i)
        x += 3
panels(1, 'I'); panels(4, 'IIL'); panels(20, 'PLP'); SET[13 - 1] = ('L', 0); SET[19] = ('L', 2)
def frame(x, j, n, left, right): k, i = SET.get(x, ('P', 1)); return PANEL[k][n - 1 - j][0 if not left else 2 if not right else i]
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
WALL = dict(frame=frame); build()
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ================================ THE TREE
h.put('pf_g_elder', 10, -5, base=1)
WAIVE = ((15, 6), (17, 6))                                                                                 # its roots, either side of the door
h.raws += [(2, x, 24, 505) for x in range(14, 19)]
# ---- what it's done to the floor: earth, round the foot of it and along the west side
soil = np.zeros((H, W), bool)
for y, a, b in ((5, 12, 19), (6, 12, 19), (7, 12, 15), (7, 17, 19), (8, 13, 14), (13, 1, 5), (14, 1, 7), (15, 1, 9), (16, 1, 11), (17, 1, 12), (18, 4, 12), (19, 4, 11), (20, 4, 10), (21, 4, 8)): soil[y, a:b + 1] = True
sh = shapes(soil); h.raws += [(1, int(x), int(y), P1('S_floorpatch_%02d' % sh[y, x])) for y, x in np.argwhere(soil)]
# ================================ THE POSTS.  Three of them took
P(('pf_g_tree2', 5, 7), ('pf_g_tree2', 21, 7), ('pf_g_tree2', 5, 14)); P(('nt_stump_big', 23, 16),)
# ================================ THE ROSES, which came in at the door to the west wing, there being no west wing
for y, a, b in ((13, 1, 3), (14, 1, 4), (15, 1, 7), (16, 1, 9), (17, 1, 10), (18, 4, 10), (19, 4, 9), (20, 4, 8), (21, 4, 6)):
    for x in range(a, b + 1):
        if (x, y) not in ((6, 17), (7, 17), (6, 18), (7, 18), (6, 19), (7, 19)): T(5608 if x == a and a > 1 else 5611 if x == b else 5609 + (x + y) % 2, (x, y))
T('gr_tuft0', (8, 15), (11, 18), (5, 13)); T('gr_tuft1', (11, 17), (9, 20), (13, 8)); T('gr_clover0', (12, 7), (10, 19)); T('nt_fern1', (19, 7), (7, 21)) 
# ================================ DINNER.  They laid both tables, because they always have
def table(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): T('mn_dt_' + (('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '') or 'c'), (x, y))
table(11, 13, 13, 17); T('mn_dt_plate', (11, 13), (13, 14), (13, 16)); T('mn_dt_cand', (12, 14)); T(5611, (11, 16)); T('mn_orchid', (12, 16))
T('mn_chairR_left', (14, 14), (14, 16)); T('mn_chairR_right', (10, 13))
table(19, 14, 21, 18); T('mn_dt_plate', (19, 14), (21, 14), (19, 16), (21, 16), (19, 17), (21, 17)); T('mn_dt_cand', (20, 15), (20, 17)); T('mn_orchid', (20, 14))
T('mn_chairR_right', (18, 14), (18, 17)); T('mn_chairR_left', (22, 14), (22, 16), (22, 17))
# ================================ the east end, where there's a fire, as far from the tree as they could get it
P(('mn_fire_lit', 24, 5), ('mn_china', 20, 5), ('mn_clock', 23, 5))
# ================================ the door
P(('topiary', 13, 19), ('topiary', 19, 19), ('mn_mat', 15, 21), ('mn_coat', 20, 20), ('fw_ban_e', 12, 20)); T('mn_umbrella', (21, 21))
# ================================ who's here
L('ROSELIA', 9, 14, face='right', why="came in with the roses, and has been showing people to their seats")
L('CHERUBI', 23, 8, 'flies', [(23, 8)], face='down', why="lives in the third post.  Drops on people")
L('SKWOVET', 12, 15, 'flies', [(12, 15)], face='down', why="has started"); L('SKWOVET', 20, 16, 'flies', [(20, 16)], face='left', why="has started on the other table"); L('GREEDENT', 20, 13, face='down', why="is their mother, and is going to have a word with them, after")
L('PHANTUMP', 24, 17, 'flies', [(24, 17)], face='down', why="is the fourth post.  It doesn't mind company")
L('LEAVANNY', 13, 10, face='up', why="does the sewing.  It's the only one who's let near the tree with anything sharp")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
