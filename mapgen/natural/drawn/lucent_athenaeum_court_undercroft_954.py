"""The Lucent Athenaeum, the Court Undercroft (954).
WHO BUILT IT   Whoever put the church up again.  They needed somewhere for the pumps.
WHAT IT'S FOR  Keeping the lake out of the library.
WHAT'S HAPPENED SINCE   The Fault.  The pumps have stopped and the court's come down through the ceiling.
THE BIG THING  It's the same court.  You were stood in it two minutes ago, and it's all here, in the water, just about where it was: the altar, his chair, the pews, the harp, and the round of pale floor that the light came down on, in
               three pieces, and you're lying on the biggest.
               (It's 953, three across and five down.  The prisoner's square is the one you wake up on.)
THE PLAN       Two long tanks with a wall you can walk along between them, and a walk round the outside.  The top right-hand corner's gone, and there's a good deal of ceiling in it.
WHERE THEY STAND  You at 16,15; Rowan on his chain at 8,17; Marchetti under the big lamp at 24,17, with the Directorate coming at 23,16 and 23,18; Wick and his people at the top, 15 to 17,8 and 16,9.
The stair at the top (16,3) has got water coming down it.  The one at the bottom goes out to the ward."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 30, 29; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('s', (4, 8, 21, 23), (22, 11, 26, 23), (3, 13, 3, 20), (14, 4, 18, 7), (14, 24, 18, 28), (19, 24, 24, 25))
PALE = {(x, y) for x0, y0, x1, y1 in ((15, 13, 17, 16), (11, 13, 12, 14), (20, 12, 21, 13)) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}                 # the round of daylight, what's left of it
ROOM = dict(s=('water', 3, lambda x, y: 'fl_cream' if (x, y) in PALE else 'fl_crypt'))
d = Canvas(W, H, '.'); g = d.g
g[11:17, 6:24] = '~'; g[19:23, 6:24] = '~'; g[21:23, 14:19] = '.'; g[19:21, 6:8] = '.'                                                                        # the two tanks
for x, y in PALE: g[y, x] = '.'
h = Sketch(W, H, 58, rock('chalk'), "0-28| 0", d.text(), {}, water=('auto', 'Lock Water', 'pf'), steps='chalk', ground=P1('fl_crypt')); h.wild[:] = False
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
NIGHT = bit('wl_cream', 1, 1)
def build(TRIM, skip=()):
    """Floors, the walls that stand over them, and the dark with an edge to it, all in real pieces, the way natural/rooms.py lays them.  ROOM: letter -> (wall, how many high, floor).  A wall is a paper (wl_) or a stone (ruin, water, tan, white);
    a floor is a piece, a number, or something that says which by the square."""
    trim = TRIM if callable(TRIM) else lambda x, y: TRIM; fl = f != ' '; wall = {}; ins = lambda x, y: 0 <= x < W and 0 <= y < H and bool(fl[y, x] or (x, y) in wall)
    def ground(x, y): q = ROOM[f[y, x]][2]; q = q(x, y) if callable(q) else q; return P1(q) if isinstance(q, str) else int(q)
    for y, x in np.argwhere(fl):
        for j in range(ROOM[f[y, x]][1]):
            if y - 1 - j < 0 or fl[y - 1 - j, x]: break
            wall.setdefault((int(x), int(y) - 1 - j), (ROOM[f[y, x]][0], j, ROOM[f[y, x]][1], int(x), int(y)))
    for y in range(H):
        for x in range(W):
            if (x, y) in skip: continue
            if fl[y, x]: h.raws.append((0, x, y, ground(x, y))); continue
            if (x, y) in wall:
                k, j, n, a, b = wall[x, y]; same = lambda q: wall.get((q, y), (0, 9))[:2] == (k, j)
                if k in rooms.STONE:
                    R = rooms.STONE[k]; t = bit(*R['foot']) if j == 0 else bit(*R['top'][0 if not same(x - 1) and not fl[y, x - 1] else 2 if not same(x + 1) and not fl[y, x + 1] else 1]) if j == n - 1 else bit(*R['face'])
                    h.raws += [(0, x, y, ground(a, b) if j == 0 else t if j < n - 1 else NIGHT), (1, x, y, 0 if 0 < j < n - 1 else t), (2, x, y, 505)]
                else: h.raws += [(0, x, y, k(x, j, n, same(x - 1), same(x + 1)) if callable(k) else bit('wl_' + k, x % 5, 4 if j == 0 else 3)), (2, x, y, 505)]
                continue
            edge_ = trim(x, y); S = rooms.STONE.get(edge_); solid = edge_ in ('tan', 'white'); in2 = lambda a, b: ins(a, b) and not (solid and (a, b) in wall and b > y); C4 = ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))
            side = tuple(int(in2(*q)) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)))
            if S:
                name = ''.join(k for k, q in zip('nswe', side) if q) or next((k for k, q in zip(('SE', 'SW', 'NE', 'NW'), C4) if in2(*q)), None)
                near = next((q for q in ((x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)) if 0 <= q[0] < W and 0 <= q[1] < H and fl[q[1], q[0]]), None)
                h.raws += [(0, x, y, ground(*near) if near and name and not solid else NIGHT), (1, x, y, bit(*S[name]) if name else 0), (2, x, y, 505)]
            else:
                at = rooms.EDGE[side] if any(side) else next((p for p, q in zip(((5, 3), (6, 3), (5, 4), (6, 4)), C4) if in2(*q)), (1, 1)); h.raws += [(0, x, y, bit('wl_' + edge_, *at)), (2, x, y, 505)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def block(x, y, *rows): [T(t, (x + i, y + j)) for j, r in enumerate(rows) for i, t in enumerate(r) if t]                     # a piece that has no name, by its numbers
def bare(*at): h.raws.extend((2, x, y, 0) for x, y in at)                                                                     # where something hangs on a stone wall
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)                                                                  # some of the nameless pieces are only pictures to the game: these squares are shut
build('water')
PEW = 'mn_sofa_up'
def window(x, y): block(x, y, (10305,), (10313,), (10321,))
# ================================ THE COURT, more or less where it was
T('mn_dt_sw', (13, 12)); T('mn_dt_s', (14, 12)); T('mn_dt_se', (15, 12))                                                       # the altar
T('mn_chairR_down', (18, 11)); T('mn_chair_down', (19, 14)); P(('mn_console', 8, 13), ('mn_harp', 21, 15), ('mn_bench', 18, 20), ('mn_candelabra', 14, 9), ('mn_statue', 9, 10), ('mn_bust', 22, 13))
P((PEW, 9, 20), (PEW, 12, 21), (PEW, 21, 21), (PEW, 7, 15)); P(('mn_sofa', 12, 19),); T('mn_chairR_right', (10, 12), (7, 12), (13, 16)); T('mn_chairR_left', (22, 15), (20, 19), (23, 20))
T(2869, (11, 15), (9, 16), (18, 16), (20, 22), (13, 15))                                                              # the record of the court
# ================================ THE CEILING
P(('nr_colfall', 7, 21), ('x_boulder_slate', 23, 11), ('cr_ruin_p', 24, 20), ('cr_ruin_p', 5, 19)); T('nt_rocks_s1', (22, 11)); T('nt_rocks_s0', (25, 13)); P(('stw_rubble', 20, 8),)
# ================================ THE LAMP, and who's under it; and the other one's chain
P(('mn_chandelier', 24, 15),); T('cv_chain', (7, 17), (6, 17)); P(('cv_post', 5, 16),)
# ================================ THE PUMPS, and the stair with the water coming down
bare((5, 7), (6, 7), (10, 7))
STEP = bit('stw_stair_long', 1, 1); h.raws += [(0, x, y, STEP) for x in (15, 16, 17) for y in (4, 5)] + [(0, x, y, STEP) for x in (15, 16, 17) for y in (27, 28)]
P(('cv_pump', 5, 7), ('hb_barrels', 10, 7)); T('cv_sluice', (7, 8))
# ================================ who's here.  The fittings
L('BRONZONG', 22, 20, 'flies', [(22, 20)], face='left', why="came down with the roof.  It rang on the way")
L('HONEDGE', 15, 11, 'flies', [(15, 11)], face='down', why="was over the bench, and is now in it")
L('LITWICK', 21, 12, face='left', why="is still lit.  It's seen off four judges")
L('WOOPER', 12, 13, face='down', why="lives in the lake, and has come to see who's moved in")
L('MIMIKYU', 10, 20, 'flies', [(10, 20)], face='up', why="hasn't moved.  It's being a coat as hard as it can")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
