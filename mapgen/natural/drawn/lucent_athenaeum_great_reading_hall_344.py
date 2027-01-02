"""The Lucent Athenaeum, the Great Reading Hall (344).
WHO BUILT IT   Somebody with a wife, a dog and a garden.  It was a brick house of four rooms, and he got left some books.
WHAT IT'S FOR  It was for living in.  It's the best library in the world now, and nobody's ever moved the furniture.
THE BIG THING  A book's kept in the room it belongs in.  Cookery's in the kitchen, and so are poisons.  Dreams are in the bedroom.  The sea's in the bath.  Anything with a wolf in it is in the nursery, and so's most of the history.
               What you'd talk about by the fire, if you were clever, is in the front room, with the Provost.
THE PLAN       The old house, in the middle, with its own front door, its own mat and its own hall, two rooms up each side of it and the front room across the top.  Then they ran out of house, and there's a stone wing on each
               side.  The left one's where the catalogue is, and the stair down to what isn't lent.  The right one's the old garden with a walk round it.
THE PROVOST    Sits where she can hear everybody.  It's the middle of the house, and she wears the muffs.
WHERE SCENES HAPPEN  The hall, 19 to 21 across row 15, with a Flygon in it; and the garden, south of the water, where Juno sits."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 41, 27; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('p', (14, 6, 26, 9)); box('h', (18, 10, 22, 24), (19, 25, 21, 25))                                          # the front room; the hall, and the front door
box('k', (13, 13, 16, 16), (17, 15, 17, 15)); box('n', (13, 20, 17, 22), (13, 23, 16, 23))                         # the kitchen; the nursery
box('b', (24, 13, 27, 16), (23, 15, 23, 15)); box('w', (24, 20, 27, 23), (23, 22, 23, 22))                         # the bedroom; the bath
box('s', (3, 8, 10, 11), (5, 7, 8, 7), (11, 8, 13, 9), (4, 12, 6, 14), (2, 15, 11, 22))                            # the left wing: the stair down, the way through, the catalogue
box('c', (27, 8, 28, 9), (29, 8, 39, 9), (29, 10, 30, 20), (38, 10, 39, 20), (29, 19, 39, 22)); box('g', (31, 10, 37, 18))       # the right wing: a walk, and the garden in the middle of it
ROOM = dict(p=('regency', 3, 'fl_parquet'), h=('regency', 2, 'fl_parquet'), k=('check', 2, 'fl_tancheck'), n=('mint', 2, 'fl_oak'), b=('ivy', 2, 'fl_oak'), w=('stripe', 2, 'fl_seatile'), s=('white', 3, 'fl_grey'), c=('white', 3, 'fl_cream'),
            g=('white', 3, lambda x, y: K.SH_GRASS[y % 2][x % 2]))
d = Canvas(W, H, '.'); d.g[11:14, 31:36] = '~'
h = Sketch(W, H, 60, rock('chalk'), "0-26| 0", d.text(), {}, water=('auto', 'Still water', 'rejuvenation'), steps='chalk', ground=P1('fl_parquet')); h.wild[:] = False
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
build(lambda x, y: 'mahogany' if 11 < x < 29 and not (x < 14 and y < 10) else 'slate')
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)                                                                  # some of the nameless pieces are only pictures to the game: these squares are shut
STOOL, MUG, BOOK, STEP = 5147, 2861, 2892, bit('stw_stair_long', 1, 1)
WATER = RC.vauto('rejuvenation', 'Still water', 0)
def table(x, y0, y1):
    """a long table, two squares wide"""
    for i in (0, 1): T(3358 + i, (x + i, y0)); T(3374 + i, (x + i, y1)); y1 - y0 > 1 and T(3366 + i, *[(x + i, y) for y in range(y0 + 1, y1)])
SHELF, SHELVES = 'mn_books', 'mn_books2'
# ================================ THE FRONT ROOM.  Her desk, his fire
for i in range(3): T('mn_rugB_' + ('nw', 'n', 'ne')[i], (19 + i, 7)); T('mn_rugB_' + ('sw', 's', 'se')[i], (19 + i, 8))
P(('mn_fire_lit', 19, 5), (SHELVES, 14, 5), (SHELVES, 16, 5), ('mn_clock', 18, 5), (SHELVES, 23, 5), (SHELF, 22, 5), ('mn_console', 16, 8), ('mn_sofa', 23, 9)); T('mn_portL', (17, 3)); T('mn_portF', (23, 3)); T('mn_dt_cand', (16, 8)); T(BOOK, (17, 8)); T('mn_globe', (25, 8)); T('mn_chair_right', (15, 8))
# ================================ THE HALL
P(('mn_mat', 20, 24), ('mn_coat', 18, 23), (SHELF, 18, 11), (SHELF, 22, 18), (SHELF, 22, 11), (SHELF, 18, 18), ('mn_clock', 22, 22)); T('mn_umbrella', (22, 24))
# ================================ COOKERY
P(('mn_china', 13, 12), (SHELF, 15, 12), (SHELF, 16, 12)); table(13, 15, 16); T('mn_dt_plate', (13, 15)); T(BOOK, (14, 15)); T(MUG, (14, 16)); T(STOOL, (15, 16))
# ================================ WOLVES, and most of the history
P((SHELF, 13, 19), (SHELVES, 14, 19)); T('mn_rocking', (13, 23)); T(BOOK, (14, 22)); T('mn_trunk', (16, 23))
# ================================ DREAMS
solid(*[(x, y) for x in (26, 27) for y in (13, 14, 15)]); block(26, 12, (2878, 2879), (2886, 2887), (2894, 2895), (2902, 2903)); P((SHELF, 24, 12),); T('mn_sideboard', (25, 13)); T('mn_dt_cand', (25, 13)); T(BOOK, (24, 16))
# ================================ THE SEA
for x in (25, 26, 27):
    c = 0 if x == 25 else 2 if x == 27 else 1; h.raws += [(0, x, 20, WATER), (0, x, 21, WATER)] + [(1, x, 20 + j, bit('stw_tower_sq', c, r)) for j, r in enumerate((0, 2, 4))]
P((SHELF, 24, 19),); T(BOOK, (26, 23)); T('hb_keg', (27, 23))
# ================================ THE LEFT WING: what isn't lent, and where everything is
h.raws += [(0, x, 7, STEP) for x in (5, 6, 7)]; h.raws += [(0, x, 8, P1('fl_lattice')) for x in (5, 6, 7)]
P((SHELVES, 9, 7), ('lm_arclamp', 3, 7), ('mn_console', 9, 11)); T(MUG, (10, 11))
T('mn_sideboard', *[(x, 15) for x in (2, 3, 8, 9, 10, 11)]); P((SHELVES, 2, 20), (SHELVES, 4, 20), ('lm_arclamp', 2, 16))
table(6, 18, 21); T(BOOK, (6, 18), (7, 20)); T('mn_dt_cand', (7, 19)); T(STOOL, (8, 20), (8, 18)); h.raws += [(0, 9, 17, P1('mn_sideboard')), (1, 9, 17, BOOK), (2, 9, 17, 505)]; P((SHELVES, 9, 21),)
# ================================ THE GARDEN
def post(x, y): [h.bit('stw_post_round', 0, j, (x, y + j)) for j in (0, 1, 2)]
for x, y in ((30, 9), (38, 9), (30, 16), (38, 16)): post(x, y)
P(('hb_washline', 31, 17), ('topiary', 37, 9), ('pf_stonebench', 36, 16), ('mn_bench', 33, 21)); T('mn_orchid', (37, 14), (36, 14)); T(BOOK, (31, 15)); P(('mn_palm', 39, 21),)
# ================================ who's here
L('GULPIN', 16, 14, face='down', why="lives in the kitchen.  Three of the cookery books are out on loan, as far as anybody's been told")
L('POOCHYENA', 15, 23, face='up', why="isn't a wolf, but it's in most of the pictures")
L('KOMALA', 26, 14, 'flies', [(26, 14)], face='down', why="is one of the exhibits.  Somebody comes and writes down what it says")
L('PSYDUCK', 26, 21, 'flies', [(26, 21)], face='down', why="has got as far as chapter two, and it's about somebody who can't swim")
L('SLOWBRO', 5, 19, face='right', why="has been reading the same page since Michaelmas.  It's got the glasses on somewhere")
L('HATTERENE', 23, 8, 'flies', [(23, 8)], face='left', why="has the sofa.  Anybody who thinks anything loud finds out who the sofa belongs to")
L('NOCTOWL', 14, 5, 'flies', [(14, 5)], face='down', why="is the clock for the top shelf: if it's awake, go home")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
