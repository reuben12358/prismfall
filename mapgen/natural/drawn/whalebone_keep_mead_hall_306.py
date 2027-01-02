"""Whalebone Keep, the Mead Hall (306).
WHO BUILT IT   The first Thane, who had a dead whale and no timber.  He put the boards on afterwards, when somebody brought some.
WHAT IT'S FOR  Feeding anybody who comes in.  It still does.  It's also where the heating bills get read, so nobody's eating.
THE BIG THING  You have your dinner inside a whale.  The floor was laid round the bones: the back's the aisle, and the ribs go off it both ways, under the tables and out through the walls.
THE PLAN       It's the shape of the whale.  Narrow at the tail, where you come in; fat in the middle; narrow at the neck, and through the neck's the throne.  What's between the ribs got walled off for rooms: the vault
               stair on the left, and on the right the room where old Halla keeps count.
TWO TABLES     His and hers.  Eirik stands at the head of the one with the dinner on it.  Anja's at the head of the one with the paper.
TWO FIRES      The old one's a ring of stones and it smokes.  The other's hired, and it's warmer, and they're still paying for it.
The same house as 307 (the head) and 308 (what it's lying on)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 31, 21; P1 = K.P1
f = np.full((H, W), ' ')
def row(k, y, x0, x1): f[y, x0:x1 + 1] = k
# ---- the whale, from the neck to the tail, a row at a time
for y, a, b in ((5, 13, 17), (6, 13, 17), (7, 13, 17), (8, 12, 18), (9, 12, 18), (10, 11, 19), (11, 8, 22), (12, 8, 22), (13, 8, 22), (14, 7, 23), (15, 7, 23), (16, 7, 23), (17, 8, 22), (18, 9, 21), (19, 12, 18), (20, 14, 16)): row('h', y, a, b)
for y, a, b in ((10, 3, 6), (11, 3, 7), (12, 3, 6), (13, 3, 5)): row('s', y, a, b)                                                        # the vault stair
for y, a, b in ((11, 24, 28), (12, 24, 28), (13, 25, 28), (14, 25, 28), (15, 25, 27)): row('t', y, a, b)                             # where Halla keeps count
f[11, 23] = 't'
ROOM = dict(h=('pine', ['fl_plank'], 3), s=('pine', ['fl_flag'], 3), t=('pine', ['fl_oak'], 3)); TRIM = 'wl_saddle'
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
h = Sketch(W, H, 59, rock('chalk'), "0-20| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_plank')); h.wild[:] = False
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
def pine(x, j, n, left, right):
    """real boards: a beam along the top, a sill along the bottom, a log wherever the wall stops"""
    if j == 0: return 3192 if not left else 3194 if not right else 3237
    return 3229 if j == n - 1 else 3184 if not left else 3186 if not right else 3185
WALL = dict(pine=pine); build()
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.raws += [(0, x, 20, P1('fl_cream')) for x in (14, 15, 16)] + [(2, x, 20, 505) for x in (14, 15, 16)]                                 # daylight, on the step

# ================================ THE WHALE
# the back: a bone to a square, all the way up from the door
h.raws += [(0, 15, y, P1('fl_cream')) for y in range(5, 20)]
# the ribs.  Each one starts at the back, goes out a bit lower than it started, and comes up through the boards at the wall
RIBS = (((14, 6), (16, 6), (17, 6)), ((14, 8), (13, 8), (12, 9), (16, 8), (17, 9), (18, 9)), ((14, 11), (13, 11), (12, 12), (11, 12), (10, 12), (16, 11), (17, 11), (18, 12), (19, 12), (20, 12)),
        ((14, 14), (13, 14), (12, 14), (11, 15), (10, 15), (9, 15), (16, 14), (17, 14), (18, 14), (19, 15), (20, 15), (21, 15)), ((14, 17), (13, 17), (12, 18), (16, 17), (17, 17), (18, 18)))
h.raws += [(0, x, y, P1('fl_cream')) for r in RIBS for x, y in r]
def rib(x, y, side):
    """where it comes up: a bend, and then it follows the wall"""
    for (i, j), t in zip(((0, 0), (1, 0), (0, 1), (1, 1)), (22140, 22141, 22144, 22145) if side == 'w' else (22142, 22143, 22146, 22147)): T(t, (x + i, y + j))
rib(8, 12, 'w'); rib(21, 12, 'e'); rib(7, 15, 'w'); rib(22, 15, 'e'); rib(10, 18, 'w'); rib(19, 18, 'e')
# the neck: an arch of it, and dark on the other side
h.raws += [(0, x, y, bit('wl_cream', 1, 1)) for x in (14, 15, 16) for y in (3, 4)]; P(('stw_arch_wide', 13, 2))

# ================================ HIS TABLE.  Everybody's dinner, and nobody at it
def table(x, y0, y1):
    for i in (0, 1): T(3358 + i, (x + i, y0)); T(3374 + i, (x + i, y1)); T(3366 + i, *[(x + i, y) for y in range(y0 + 1, y1)])
STOOL = 5147
table(12, 11, 15); T('mn_dt_plate', (12, 11), (13, 12), (12, 13), (13, 14), (12, 15)); T('mn_dt_cand', (13, 13)); T(STOOL, (11, 11), (11, 13), (14, 12), (11, 16), (14, 15))
P(('mn_fire_lit', 7, 9), ('hb_cask', 8, 13), ('hb_barrel2', 10, 16))                                                            # the old fire; the cider; the next cider
# ================================ HER TABLE.  Ten winters of bills
table(17, 11, 14); T('mn_dt_cand', (17, 12)); T('mn_hatboxes', (18, 11)); T(2861, (17, 11), (18, 12), (18, 13), (17, 13)); T(STOOL, (19, 11), (19, 13), (16, 13))
P(('lm_gen', 19, 15), ('hb_boxes2', 20, 17), ('hb_barrels', 22, 13))                                                          # the hired fire, and what it came in; the fish the captain's counting
# ================================ the tallies: two in the hall, and the rest where Halla is
P(('hb_banner', 10, 8), ('hb_banner', 20, 8), ('hb_banner', 26, 9), ('hb_banner', 24, 8), ('hb_banner', 28, 8)); P(('mn_books', 28, 11)); [T(bit('mn_console', i, 0), (25 + i, 13)) for i in (0, 1)]; T('mn_dt_cand', (25, 13)); T(2861, (26, 13)); T(STOOL, (25, 14))
# ================================ the top of the vault stair.  The cold comes up it
P(('pf_signpost', 4, 9)); h.raws += [(0, 3, y, bit('stw_stair_long', 1, 1)) for y in (11, 12)]
T('fw_icy0', (3, 9)); T('fw_icy1', (5, 9)); T('fw_drift0', (3, 10)); T('fw_drift1', (4, 13)); T('wr_sacks', (5, 13)); T('hb_keg', (6, 10))
# ================================ his flags, and the door
P(('wr_ban_ise', 13, 5), ('wr_ban_ise', 19, 8), ('mn_coat', 18, 18)); T('fw_drift2', (13, 19)); T('fw_drift0', (17, 19)); T('mn_sconce', (12, 6), (18, 6), (22, 9), (5, 8))

# ================================ who's here
L('SPHEAL', 9, 13, 'sleeps', face='up', why="rolled up to the fire as far as the rib, and that's as far as it's going this winter")
L('SWINUB', 14, 16, face='up', why="eats what falls off his table.  Nobody's eating, so nothing falls, so it's started on the table"); L('SWINUB', 13, 16, face='up', why="the same, from the other end")
L('CUBCHOO', 10, 14, face='right', why="has had three dinners, and is standing where a fourth would come from")
L('EISCUE', 18, 16, face='right', why="has never been this warm in its life, and is beginning to wonder about its head")
L('MAGNEMITE', 21, 16, 'flies', [(21, 16)], face='left', why="came with the heater.  Reads the meter, and writes it down")
L('SNEASEL', 27, 11, face='left', why="cuts the notches for Halla, whose hands aren't what they were")
L('DELIBIRD', 12, 19, face='right', why="takes a dinner out to whoever won't come in")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
