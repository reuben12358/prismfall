"""Briar Hall, the Royal Gallery (288).
WHO BUILT IT   Four of them, a bay each, and no two agreed.  Aldric's is timber.  Isolde papered hers.  The one after ran out of money, and it's low.  The Queen's goes up higher than anybody's, and she had it painted white.
WHAT IT'S FOR  Saying what happened.
WHAT'S HAPPENED SINCE   What happened keeps changing.  It's a workshop now.
THE BIG THING  Every picture's being done again.  Each has got a loom across from it, with the next one on.
THE PLAN       One long room, and you can see where each of them started: the floor changes, the wall changes, and it gets a bit deeper every time.
ALONG IT       1. Aldric, and a spider who's doing him with the hedge facing outwards   2. Isolde, and everything they need for it, which is mostly red   3. the Eighteen Crowns, which takes two looms and isn't finished, and somebody standing
               in the plain gold bit   4. the Queen.  Hers is strung, and that's all.  Nobody's been told what to put."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 41, 15; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, x0, y0, x1, y1): f[y0:y1 + 1, x0:x1 + 1] = k
box('a', 2, 5, 11, 10); box('b', 12, 5, 20, 11); box('c', 21, 5, 28, 12); box('d', 29, 5, 38, 11); box('d', 35, 12, 36, 12); box('a', 1, 8, 1, 9)
ROOM = dict(a=('frame', ['fl_oak'], 3), b=('ivy', ['fl_rose'], 3), c=('laurel', ['fl_parquet'], 2), d=('cream', ['fl_tancheck'], 4)); TRIM = 'wl_mahogany'
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
h = Sketch(W, H, 59, rock('chalk'), "0-14| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_parquet')); h.wild[:] = False
PANEL = dict(P=((5904, 5905, 5906), (5912, 5913, 5914), (5920, 5921, 5922)), L=((5907, 5908, 5909), (5915, 5916, 5917), (5923, 5924, 5925)), I=((5893, 5894, 5895), (5901, 5902, 5903), (5923, 5924, 5925)))
def frame(x, j, n, left, right): return PANEL['IPL'[min(2, max(0, (x - 2) // 3))] if x < 11 else 'L'][n - 1 - j][(x - 2) % 3 if 2 <= x < 11 else 2]
paper = lambda name: lambda x, j, n, left, right: bit('wl_' + name, x % 5, 4 if j == 0 else 3)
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
WALL = dict(frame=frame, ivy=paper('ivy'), laurel=paper('laurel'), cream=paper('cream')); build()
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
STEP = bit('stw_stair_long', 1, 1); h.raws += [(0, x, y, STEP) for x in (35, 36) for y in (11, 12)]
# ---- where one of them stopped and the next one started
P(('stw_post_round', 12, 3), ('stw_post_round', 21, 3), ('stw_post_round', 29, 3))
# ================================ 1. ALDRIC
T('mn_portK', (7, 4)); T('mn_sconce', (5, 3)); P(('pf_p_loom', 6, 8), ('hb_boxes', 9, 9), ('topiary', 3, 4), ('hb_rugline', 9, 5)); T('pf_p_vat_y', (8, 10)); T(5147, (6, 10)); T('mn_ivy0', (3, 3)) 
# ================================ 2. ISOLDE
T('mn_portQ', (16, 4)); T('mn_sconce', (14, 3), (18, 3)); P(('pf_p_loom', 15, 9), ('hb_dyeline', 17, 9), ('mn_console', 13, 11)); T('pf_p_vat_r', (13, 8), (14, 9), (13, 10), (20, 11)); T('pf_p_vat_b', (12, 9)); T(5147, (15, 11)); T('mn_orchid', (19, 5))
# ================================ 3. THE EIGHTEEN CROWNS
P(('mn_company', 24, 3), ('pf_p_loom', 23, 10), ('pf_p_loom', 25, 10), ('hb_rugline2', 26, 7)); T('mn_sconce', (22, 4), (27, 4)); T('pf_p_vat_y', (22, 12), (22, 11)); T('pf_p_vat_b', (27, 12)); T('wr_sacks', (28, 11), (28, 12)); T(5147, (23, 12), (26, 12))
# ================================ 4. THE QUEEN
T('mn_portF', (34, 4)); P(('mn_oculus', 31, 2), ('mn_oculus', 36, 2), ('pf_p_net', 31, 9), ('mn_palm_big', 37, 4), ('pf_roadstone', 34, 10), ('mn_bench', 30, 11), ('mn_candelabra', 37, 9)); T('mn_sconce', (33, 3), (35, 3))
# ================================ who's here
L('ARIADOS', 5, 9, face='right', why="is doing Aldric again, with the hedge facing outwards.  It was told to")
L('SMEARGLE', 15, 5, face='right', why="touches up the collars.  Has gone off red altogether")
L('WOOLOO', 27, 11, 'flies', [(27, 11)], face='left', why="is the wool.  About half of it's gone into Ossaria")
L('KECLEON', 26, 4, 'flies', [(26, 4)], face='down', why="is standing in front of the plain gold panel, being a plain gold panel")
L('PURRLOIN', 19, 8, face='down', why="has got the end of something, and nobody's noticed yet, and it goes all the way back to Isolde")
L('BEAUTIFLY', 33, 9, 'flies', [(32, 8), (36, 7)], face='right', why="comes in to look at the big window, and can't see why there's no garden in it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
