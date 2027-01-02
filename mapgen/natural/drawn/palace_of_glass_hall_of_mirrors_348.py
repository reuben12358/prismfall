"""The Palace of Glass, the Hall of Mirrors (348).
WHO BUILT IT   The first Synod, to keep you waiting before you saw the throne.
WHAT IT'S FOR  Waiting.  There are seats.  Nobody's been asked to a party here for thirty years, but nobody's put the sofas away either.
THE BIG THING  Four mirrors in silver frames, and each one's running later than the one before.  You stand in front of them and look at the same hall.
                 1. half a breath behind: everything's just as it is out here
                 2. still at the last party: bunting, a table laid, and the flowers are alive.  One lamp's out, in the corner, and that's where people say they've seen something fold its wings
                 3. the week the hall was built: no glass in yet, a ladder, and the furniture's in boxes
                 4. hasn't got as far as the hall.  It's the shore of the Mere, where the sand came from, and there are two stones where the chairs are going to be
               What's in a mirror's in the same place out here, the other way round.  Row 5 out here is row 4 in there, and 6 is 3.
THE PLAN       A long gallery, the mirrors down one side of it and three bays down the other, and the bays are all different sizes, since nobody looks that way.
WHO            The Glass-Keeper, in the middle bay, with one mirror done, one to do, and a stand with nothing in it.  Whoever's trying to catch a mirror out.
The reflections are moved about in columns 7-10, 14-17, 23-26 and 30-33 of row 4 by the script, so row 4 in there is bare.  The same house as 349, through the east door."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 41, 17; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('m', (3, 5, 37, 12), (6, 13, 12, 13), (15, 13, 25, 14), (30, 13, 36, 13), (1, 7, 2, 9), (38, 7, 39, 9))                    # the gallery and its bays, and the two doors
box('1', (6, 3, 11, 4)); box('2', (13, 3, 18, 4)); box('3', (22, 3, 27, 4)); box('4', (29, 1, 34, 4))                      # what's in the mirrors
ROOM = {'m': ('glass', 3, 'fl_diamond'), '1': ('glass', 2, 'fl_diamond'), '2': ('velvet', 2, 'fl_diamond'), '3': ('slate', 2, 'fl_plank'), '4': ('glass', 0, lambda x, y: K.SH_GRASS[y % 2][x % 2] if y < 3 else 'fl_yellow')}
d = Canvas(W, H, '.'); d.g[2:4, 29:35] = '~'
h = Sketch(W, H, 60, rock('chalk'), "0-16| 0", d.text(), {}, water=('auto', 'Still water', 'rejuvenation'), steps='chalk', ground=P1('fl_diamond')); h.wild[:] = False
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
NIGHT = bit('wl_cream', 1, 1)
def build(TRIM, skip=()):
    """Floors, the walls that stand over them, and the dark with an edge to it, all in real pieces, the way natural/rooms.py lays them.  ROOM: letter -> (wall, how many high, floor).  A wall is a paper (wl_) or a stone (ruin, water, tan, white);
    a floor is a piece, a number, or something that says which by the square."""
    fl = f != ' '; wall = {}; S = rooms.STONE.get(TRIM); ins = lambda x, y: 0 <= x < W and 0 <= y < H and bool(fl[y, x] or (x, y) in wall)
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
            solid = TRIM in ('tan', 'white'); in2 = lambda a, b: ins(a, b) and not (solid and (a, b) in wall and b > y); C4 = ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))
            side = tuple(int(in2(*q)) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)))
            if S:
                name = ''.join(k for k, q in zip('nswe', side) if q) or next((k for k, q in zip(('SE', 'SW', 'NE', 'NW'), C4) if in2(*q)), None)
                near = next((q for q in ((x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)) if 0 <= q[0] < W and 0 <= q[1] < H and fl[q[1], q[0]]), None)
                h.raws += [(0, x, y, ground(*near) if near and name and not solid else NIGHT), (1, x, y, bit(*S[name]) if name else 0), (2, x, y, 505)]
            else:
                at = rooms.EDGE[side] if any(side) else next((p for p, q in zip(((5, 3), (6, 3), (5, 4), (6, 4)), C4) if in2(*q)), (1, 1)); h.raws += [(0, x, y, bit('wl_' + TRIM, *at)), (2, x, y, 505)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def block(x, y, *rows): [T(t, (x + i, y + j)) for j, r in enumerate(rows) for i, t in enumerate(r) if t]                     # a piece that has no name, by its numbers
def bare(*at): h.raws.extend((2, x, y, 0) for x, y in at)                                                                     # where something hangs on a stone wall
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)                                                                  # some of the nameless pieces are only pictures to the game: these squares are shut
build('glass')
def post(x, y): [h.bit('stw_post_round', 0, j, (x, y + j)) for j in (0, 1, 2)]
# ================================ THE MIRRORS, and what's in front of each
for x in (5, 12, 19, 21, 28, 35): bare((x, 2), (x, 3), (x, 4)); post(x, 2)
def frame(x0, x1, y0, y1):
    """a silver frame round a mirror: a thin line, and you see what's in it"""
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            c = (y > y0) + (y == y1), (x > x0) + (x == x1)
            if c != (1, 1): T(17155 + c[0] * 8 + c[1], (x, y))
# 1. now
P(('mn_sofa', 8, 3), ('mn_sofa', 8, 6)); T('mn_fern', (11, 3), (11, 6))
# 2. then
P(('mn_sofa', 14, 3), ('mn_sofa', 14, 6), ('lm_washline', 14, 1)); T('mn_sconce', (17, 2)); T('mn_sconce_off', (13, 2)); T('mn_tea', (16, 3)); T('mn_table_s', (16, 6)); T('mn_orchid', (18, 3)); T('mn_deadplant', (18, 6))
# 3. before the glass was in
P(('hb_boxes', 24, 2), ('cv_ladder', 27, 2), ('mn_sofa', 24, 6)); T('wr_sacks', (22, 3)); T('lm_junk0', (26, 3)); T('mn_chair_left', (26, 6))
# 4. before the hall was
T('nt_bush0', (29, 1), (30, 1), (32, 1), (34, 1)); T('nt_rocks_s1', (31, 3)); T('nt_rocks_s0', (33, 3)); T('mn_chairR_down', (31, 6), (33, 6))
for x0, x1 in ((6, 11), (13, 18), (22, 27), (29, 34)): frame(x0, x1, 1, 4)
# ================================ THE GLASS-KEEPER'S BAY
solid(*[(x, y) for x in (15, 16, 17, 23, 24, 25) for y in (12, 13, 14)], (18, 14), (19, 14), (20, 14))
block(15, 12, (2976, 2977, 2978), (2984, 2985, 2986), (2992, 2993, 2994)); block(23, 12, (2987, 2988, 2989), (2995, 2996, 2997), (3003, 3004, 3005)); block(18, 13, (3000, 0, 3002), (3008, 3009, 3010))
P(('hb_barrel2', 22, 12),); T('hb_keg', (21, 14)); T('cr_clear_c', (22, 14))
# ================================ where you wait.  The chairs face the glass
T('mn_chair_up', (14, 9), (15, 9), (17, 9), (24, 9), (26, 9), (32, 9)); P(('mn_bench', 7, 13), ('mn_bench', 10, 13), ('mn_bench', 31, 13)); P(('mn_candelabra', 4, 10), ('mn_palm', 36, 11)); T('mn_umbrella', (9, 13))
P(('lm_cradle_cold', 4, 5),)
# ================================ who's here
L('WOBBUFFET', 6, 5, face='up', why="saluted it.  It's waiting to be saluted back, and it can wait")
L('ESPURR', 13, 7, face='up', why="saw them too, in the corner, and hasn't blinked since in case it misses them")
L('MIMEJR', 22, 5, face='up', why="is going to turn round very suddenly and catch itself out.  It's been about to since Thursday")
L('BRONZOR', 21, 13, 'flies', [(21, 13)], face='up', why="isn't a mirror, but it's been done twice this week and hasn't said anything")
L('NATU', 15, 6, 'flies', [(15, 6)], face='up', why="remembers the party, and who's going to sit there next")
WAIVE = ((9, 4), (16, 4), (25, 4), (32, 4))                                                  # the reflections.  They're in the glass; you talk to them through it, from row 5
# ================================ glass is glass: you look at what's in it, and you can't go in
def shut(cells):
    import render as RD
    was, way = h.paint, RD.tilesets()[h.tid]['passages']
    def paint():
        L = was()
        for x, y in cells:
            if L[2, y, x] and way[int(L[2, y, x])] & 15 != 15: L[1, y, x] = L[2, y, x]; L[2, y, x] = 0
            if not L[2, y, x]: L[2, y, x] = 505
        return L
    h.paint = paint
shut([(x, y) for a, b in ((6, 11), (13, 18), (22, 27), (29, 34)) for x in range(a, b + 1) for y in (1, 2, 3, 4)])
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
