"""The Cathedral of the Evergreen (295).
WHO BUILT IT   People with one idea and a lot of logs.
WHAT IT'S FOR  Eighteen lights.  You find out which one you sit best in.
THE BIG THING  Every window throws its colour on the floor.  The boards under each of them were changed for something that would take it, so the light had somewhere to land, and there's nearly always somebody in it.  The eighteenth's
               just daylight, on the boards that were there to begin with.  There's a chair.  Nobody sits in it.
THE PLAN       It's a fir tree from above, which nobody's ever been.  Three tiers, and each of them steps out three times a side, and every step's as wide as a window: that's how you get eighteen windows into a log church.  You come in
               at the trunk.
AT THE TOP     The Evergreen.  It was here first.  It's why it's here.
Outside it's the log church on the Close (Verdance, 280), and these are the same logs and the same round windows."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 31, 29; P1 = K.P1
f = np.full((H, W), ' ')
def row(y, x0, x1): f[y, x0:x1 + 1] = 'h'
# ---- the tree, from the tip
for y, a, b in ((5, 13, 17), (6, 13, 17), (7, 11, 19), (8, 9, 21), (9, 7, 23), (10, 7, 23), (11, 7, 23), (12, 12, 18), (13, 12, 18),
                (14, 10, 20), (15, 8, 22), (16, 6, 24), (17, 6, 24), (18, 6, 24), (19, 11, 19), (20, 11, 19),
                (21, 9, 21), (22, 7, 23), (23, 5, 25), (24, 5, 25), (25, 5, 25), (26, 13, 17), (27, 13, 17), (28, 13, 17)): row(y, a, b)
ROOM = dict(h=('logs', ['fl_plank'], 2)); TRIM = 'wl_moss'
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
h = Sketch(W, H, 59, rock('chalk'), "0-28| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_plank')); h.wild[:] = False
def logs(x, j, n, left, right):
    """the church's own wall, a window to every two squares; behind the tree it's upright boards"""
    if 13 <= x <= 17: return 32305
    i = 0 if not left else 1; return ((32219, 32220), (32212, 32213))[j][i]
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
WALL = dict(logs=logs); build()
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ================================ THE EIGHTEEN.  (left end of the window, the row of floor under it, what's under it)
LIGHTS = ((11, 7, 'fl_sunset'), (9, 8, 'fl_navy'), (7, 9, 'fl_sage'), (18, 7, 'fl_yellow'), (20, 8, 'fl_seatile'), (22, 9, 'fl_brick'),
          (10, 14, 'fl_amethyst'), (8, 15, 'fl_clay'), (6, 16, 'fl_diamond'), (19, 14, 'fl_pink'), (21, 15, 'fl_umber'), (23, 16, 'fl_tancheck'),
          (9, 21, 'fl_crypt'), (7, 22, 'fl_carpet'), (5, 23, 'fl_dark'), (20, 21, 'fl_lattice'), (22, 22, 'fl_rose'), (24, 23, None))
for x, y, t in LIGHTS:
    if t: P(('mn_oculus', x, y - 2)); h.raws += [(0, x + i, y + j, P1(t)) for i in (0, 1) for j in (0, 1, 2)]
# ================================ THE EVERGREEN.  They built up to it, and stopped
soil = np.zeros((H, W), bool); soil[5:7, 13:18] = True; soil[7, 14:17] = True; sh = shapes(soil); h.raws += [(1, int(x), int(y), P1('S_floorpatch_%02d' % sh[y, x])) for y, x in np.argwhere(soil)]
h.tree('nt_teal_a', 14, 5); T('gr_tuft0', (13, 6)); T('gr_tuft1', (17, 5)); T('gr_clover0', (13, 5)); T(4941, (17, 6)); T(2233, (14, 8), (16, 8), (13, 7)); T('mn_orchid', (17, 7))
# ================================ for when it's full, which is twice a year
P(('pf_logbench', 12, 13), ('pf_logbench', 17, 13), ('pf_logbench', 12, 17), ('pf_logbench', 17, 17), ('pf_logbench', 12, 20), ('pf_logbench', 16, 23), ('pf_logbench', 11, 24)); T(5147, (18, 20), (19, 24))
T('mn_umbrella', (13, 26)); P(('mn_coat', 17, 25), ('mn_mat', 14, 27))
# ================================ the clear one
T('mn_dch_up', (24, 24)); T(4941, (25, 23))
# ---- what people leave where they sit
T('mn_hatboxes', (20, 8)); T(5147, (9, 10), (22, 11), (6, 18), (21, 21)); T('mn_tea', (23, 18)); T('mn_orchid', (7, 24)); T(2234, (9, 21), (10, 21))
# ================================ who's here, this morning
L('GROWLITHE', 12, 8, 'sleeps', face='down', why="sits best in the orange one, and always has"); L('LOTAD', 10, 9, face='down', why="comes for the blue one.  It says it's damper")
L('YAMPER', 19, 9, face='left', why="can't keep still in the yellow one, and is trying to"); L('MACHOP', 23, 10, face='down', why="does the brown one, for an hour, without moving")
L('RALTS', 19, 15, face='down', why="sits in the pink one.  So does everybody's grandmother"); L('KRICKETOT', 22, 16, face='left', why="is the choir")
L('POOCHYENA', 5, 24, face='right', why="likes the dark one.  Wouldn't say so"); L('TOGEPI', 22, 23, face='down', why="was put down in the rose one while somebody lit a candle, and is perfectly happy")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
