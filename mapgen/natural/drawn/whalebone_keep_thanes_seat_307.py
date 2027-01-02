"""Whalebone Keep, the Thane's Seat (307).
WHO BUILT IT   The same Thane, in the head.
WHAT IT'S FOR  One man, sitting where the whale used to see out.
WHAT'S HAPPENED SINCE   He's sent the keep's coal down to the city, so this is the only room in it with a fire, and the fire's in a barrel.  He's moved in.
THE BIG THING  You're standing in its skull.  The floor's the bone: two eyes, two holes to breathe through, a few teeth, and the seat right up at the end of its nose.
THE PLAN       A skull from above.  Round at the back, where the court stands, with the neck coming in at the bottom; then it closes in on him.
THE TWO EYES   The left one's his: a couch to sleep on, his coat, the barrel.  The right one he's had to lend to the Directorate, and they've made it very warm.
Scenes: the court stands in the eyes and round the back; Anja walks up column 11 to the seat, so nothing's in it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 25, 23; P1 = K.P1
f = np.full((H, W), ' ')
def row(k, y, x0, x1): f[y, x0:x1 + 1] = k
# ---- the skull, from the nose to the neck
for y, a, b in ((6, 11, 13), (7, 10, 14), (8, 10, 14), (9, 9, 15), (10, 9, 15), (11, 9, 15), (12, 7, 17), (13, 4, 20), (14, 3, 21), (15, 3, 21), (16, 3, 21), (17, 3, 21), (18, 5, 19), (19, 6, 18), (20, 8, 16), (21, 10, 14), (22, 11, 13)): row('b', y, a, b)
# ---- the eyes
for y, a, b in ((13, 5, 7), (14, 4, 8), (15, 4, 8), (16, 4, 8), (17, 5, 7), (13, 17, 19), (14, 16, 20), (15, 16, 20), (16, 16, 20), (17, 17, 19)): row('e', y, a, b)
row('e', 9, 10, 10); row('e', 9, 14, 14); row('e', 10, 10, 10); row('e', 10, 14, 14)                                                 # what it breathed through
ROOM = dict(b=('pine', ['fl_cream'], 3), e=('pine', ['L_f0', 'L_f1'], 3)); TRIM = 'wl_saddle'
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
h = Sketch(W, H, 59, rock('chalk'), "0-22| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_cream')); h.wild[:] = False
def build():
    """floors, the walls that stand over them, and the dark with an edge to it, all in real pieces.  Walls go on the bottom sheet, so that things can hang on them"""
    fl = f != ' '; wall = {}; inside = lambda x, y: 0 <= x < W and 0 <= y < H and bool(fl[y, x] or (x, y) in wall)
    for y, x in np.argwhere(fl):
        for j in range(ROOM[f[y, x]][2]):
            if y - 1 - j < 0 or fl[y - 1 - j, x]: break
            wall.setdefault((int(x), int(y) - 1 - j), (ROOM[f[y, x]][0], j, ROOM[f[y, x]][2]))
    for y in range(H):
        for x in range(W):
            if fl[y, x]: F = ROOM[f[y, x]][1]; t = F[(x + y * 3) % len(F)]; h.raws.append((0, x, y, t if isinstance(t, int) else P1(t))); continue
            if (x, y) in wall: k, j, n = wall[x, y]; same = lambda q: wall.get((q, y), (0, 9))[:2] == (k, j); h.raws += [(0, x, y, WALL[k](x, j, n, same(x - 1), same(x + 1))), (2, x, y, 505)]; continue
            side = tuple(int(inside(*q)) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)))
            at = rooms.EDGE[side] if any(side) else next((p for p, q in zip(((5, 3), (6, 3), (5, 4), (6, 4)), ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))) if inside(*q)), (1, 1)); h.raws += [(0, x, y, bit(TRIM, *at)), (2, x, y, 505)]
def pine(x, j, n, left, right):
    """real boards: a beam along the top, a sill along the bottom, a log wherever the wall stops"""
    if j == 0: return 3192 if not left else 3194 if not right else 3237
    return 3229 if j == n - 1 else 3184 if not left else 3186 if not right else 3185
WALL = dict(pine=pine); build()
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.raws += [(2, x, 22, 505) for x in (11, 12, 13)]
# ================================ THE SEAT, and the desk he's been at since midnight
def rug(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.raws.append((1, x, y, P1('mn_rugB_' + (('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '') or 'c'))))
rug(11, 6, 13, 8)
P(('mn_chairR_down', 12, 6), ('pf_whalebone', 11, 5), ('pf_whalebone', 13, 5)); [T(bit('mn_console', i, 0), (13 + i, 7)) for i in (0, 1)]; T(2861, (13, 7)); T('mn_dt_cand', (14, 7)); T('mn_hatboxes', (10, 8))
# ================================ HIS EYE
P(('wr_ban_ise', 6, 12), ('mn_sofa', 4, 17), ('mn_coat', 3, 15)); T('lm_junk1', (8, 15)); T('mn_trunk', (3, 17)); T('mn_tea', (3, 14));
# ================================ THEIRS
P(('hb_banner', 18, 12), ('lm_gen', 20, 13), ('lm_monitors', 19, 16), ('lm_arclamp', 21, 14)); T('lm_cables', (18, 16))
# ================================ the court
P(('wr_ban_ise', 16, 10), ('pf_logbench', 8, 19), ('pf_logbench', 18, 18)); T('fw_drift0', (10, 21)); T('fw_drift1', (14, 20)); T('mn_sconce', (9, 7), (15, 7))
# ================================ who's here
L('CUBONE', 9, 9, face='right', why="sits in here whenever they'll let it.  It's the only place it's ever felt at home")
L('WALREIN', 14, 10, 'sleeps', face='down', why="lies over the hole the whale breathed through.  There's a draught")
L('SNOM', 6, 13, 'flies', [(6, 13)], face='left', why="has had the corner off the First Thane, and is starting on the middle")
L('PILOSWINE', 5, 18, 'sleeps', face='right', why="is the blanket")
L('MAGNETON', 19, 15, 'flies', [(19, 15)], face='left', why="came with the envoy.  Whatever you say in here, it's heard it")
L('BERGMITE', 15, 20, face='up', why="has been told about wet boots.  It hasn't got boots.  It's all wet")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
