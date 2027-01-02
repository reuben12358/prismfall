"""The Ossuary of Dunes, the Script Vault (625).
WHO BUILT IT   Clerks.  They'd a great deal to write down and no paper, in a country with nothing in it but bones.
WHAT IT'S FOR  It's a library.  The books are bones.
THE BIG THING  The long one.  They got a whole animal in and wrote on all of it, a word to a joint, and it wouldn't go on a shelf, so it's on the floor.  You sit in between two ribs to read it, and there's a stool in every gap, and a light.
WHERE THINGS ARE KEPT  The tall ones stand up in a row along the wall.  The short ones are laid out on the tables.  Heads are by themselves, because they talk.  Returns are in the cart.
THE PLAN       A long reading room down the left, with the door in the bottom of it; the sand's got into the stacks on the right; and a stair up to where the letters are.  Nobody wrote those.  They were here, and they come and go.
THE SIX BOARDS  Three over each of the two stones on the left: H, O, L, and L, O, W.
WHERE THE SCENE HAPPENS  On the stair: the row at 15 to 18,12 goes from wall to wall.  Solis is at 16,10 with the Unown each side of her.
The way out goes down into the animal (624)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 34, 30; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('u', (10, 6, 23, 10), (12, 5, 21, 5)); box('s', (15, 11, 18, 13))                                          # where the letters are, and the stair
box('r', (4, 15, 20, 26), (11, 14, 21, 14), (14, 27, 19, 28), (3, 17, 3, 24)); box('e', (21, 15, 29, 21), (22, 22, 26, 22), (30, 16, 30, 20))        # the reading room; the stacks on the right
STAIR = max(K.STAMPS['stt_stair_long']['layers'][z][1][1] for z in range(3))
ROOM = dict(u=('tan', 3, 'fl_cream'), s=('tan', 3, STAIR), r=('tan', 3, 'fl_flag'), e=('tan', 3, 'fl_flag'))
d = Canvas(W, H, '.'); d.area('_', (25, 15), (31, 15), (31, 22), (23, 23), (22, 21), (26, 20)); d.area('_', (11, 5), (14, 5), (14, 7), (10, 8))             # where the sand's got in
h = Sketch(W, H, 57, rock('sand'), "0-29| 0", d.text(), {}, roads=[('patch', 'E_floorpatch_')], steps='sand', ground=P1('fl_flag')); h.wild[:] = False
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
build('tan')
STOOL, PAGE, RUNES, BONE, RIBS, HEAD = 5147, 2869, 'hb_banner', 'pf_whalebone', 'wr_bones0', 'wr_bones1'
def wallhang(*at): bare(*[(x, y + j) for x, y in at for j in (0, 1, 2)]); P(*[(RUNES, x, y) for x, y in at])
def table(x, y0, y1, *what):
    for i in (0, 1): T(3358 + i, (x + i, y0)); T(3374 + i, (x + i, y1)); y1 - y0 > 1 and T(3366 + i, *[(x + i, y) for y in range(y0 + 1, y1)])
    for t, i, j in what: T(t, (x + i, y0 + j))
# ================================ THE LONG ONE
T(22148, *[(x, 26) for x in range(4, 12)]); solid(*[(x, 26) for x in range(4, 12)]); P(('fw_skull', 12, 26),)
for x in (4, 7, 10): T(22140, (x, 24)); T(22141, (x + 1, 24)); T(22144, (x, 25)); solid((x, 25))
T(STOOL, (5, 25), (8, 25), (11, 25)); T(2233, (6, 25), (9, 25))
# ================================ THE TALL ONES, and the six boards over them
wallhang((4, 12), (5, 12), (6, 12), (8, 12), (9, 12), (10, 12))
P(('fw_stone', 5, 17), ('fw_stone', 9, 17))
P(*[(BONE, 3, y) for y in (17, 19, 21)], (BONE, 7, 14))
# ================================ THE SHORT ONES, on the tables
table(6, 20, 22, (RIBS, 0, 0), (RIBS, 1, 1), (HEAD, 0, 2)); table(11, 17, 20, (RIBS, 0, 1), (RIBS, 1, 2), (RIBS, 0, 3)); T('mn_dt_cand', (12, 17), (7, 20)); T(STOOL, (10, 18), (13, 19), (8, 21))
P(('wr_bonecart', 15, 20),); T('mn_sideboard', (19, 24)); T('mn_dt_cand', (19, 24))
# ================================ THE RIGHT-HAND STACKS: heads, the scroll rack, and the stone in the corner
P(('mn_books', 21, 16), ('fw_stone', 24, 17), ('wr_well', 28, 16)); T(2234, (27, 16), (30, 18), (27, 18)); table(25, 15, 16, (HEAD, 0, 0), (HEAD, 1, 0), (HEAD, 0, 1)); P(('nr_colfall', 23, 20),); T('nt_rocks_s1', (29, 20))
# ================================ WHERE THE LETTERS ARE
wallhang((13, 2), (15, 2), (18, 2), (20, 2)); P(('lm_cradle_plate', 16, 6), ('fw_brazier', 12, 8), ('fw_brazier', 21, 8), ('x_boulder_sandstone', 10, 5))
# ================================ who's here
L('UNOWN', 14, 6, 'flies', [(14, 6), (18, 6)], face='down', why="is an S.  It's the one that's missing from the gallery, and it's been here the whole time")
L('UNOWN', 19, 8, 'flies', [(19, 8), (19, 5)], face='down', why="goes up to the wall, and has another look at where it used to be")
L('UNOWN', 13, 9, 'flies', [(13, 9)], face='down', why="can't spell")
L('GOLETT', 14, 21, face='right', why="takes round the returns.  It's got one left to put back, and it's that one")
L('CUBONE', 13, 25, face='left', why="has had one out for years.  It isn't going to give it back, and nobody's going to ask it to")
L('SANDILE', 24, 22, face='right', why="came in with the sand, and is keeping its voice down")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
