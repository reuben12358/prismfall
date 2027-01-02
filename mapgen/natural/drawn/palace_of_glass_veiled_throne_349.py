"""The Palace of Glass, the Veiled Throne (349).
WHO BUILT IT   The same Synod, round one pane of glass.
WHAT IT'S FOR  Six people arguing with one.  Three sit facing east and three facing west, so nothing's ever agreed without somebody having looked at the back of it.
THE BIG THING  There's no wall at the top of the room, there's a mirror, as wide as the room is.  The throne's in front of it with its back to you, and it's empty.  You walk round it and look in the glass, and where you ought to be,
               it's him.  He stopped coming round to this side some time ago.  He can't see what the fuss is about.
               And look at the floor.  It's blue on the left and violet on the right, and in the glass it's violet on the left.
THE PLAN       A long hall cut off by the glass, with a bow window on each side and three old people in it.  It was built dead even, on purpose, a blue half and a violet half, and then they moved in: books and a cold cup, a
               telescope, a globe; and over the other side a lamp, a desk, and a gramophone that says things twice.
THE SEVENTH CHAIR  In the corner, by the door, by itself.  It's the Provost's.  She comes when the moons are right, and doesn't say anything.
THE SETTING    What the Mind Plate comes out of, when the arch falls (18,10).  There's nothing in it to look at; there never was.
WHAT HAS TO BE CLEAR  Columns 8 to 18, from row 10 down to 24: the arch comes down in there, the Plate jumps out, and the Director walks away down column 18.
In the glass it's the same hall the other way up: row 7 out here is 6 in there, 8 is 5, 9 is 4.  The same house as 348, by the door at the bottom."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 27, 27; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('g', (6, 3, 20, 6)); box('m', (6, 7, 20, 24), (12, 25, 14, 26))                                                         # in the glass, and the hall
box('b', (4, 12, 5, 21), (3, 13, 3, 20), (2, 14, 2, 19), (21, 12, 22, 21), (23, 13, 23, 20), (24, 14, 24, 19))                # the two bow windows
BLUE, VIOLET = 'fl_diamond', 'fl_amethyst'
ROOM = dict(g=('glass', 2, lambda x, y: VIOLET if x < 13 else BLUE if x > 13 else 'fl_lattice'), m=('glass', 3, lambda x, y: BLUE if x < 13 else VIOLET if x > 13 else 'fl_lattice'), b=('glass', 2, 'fl_lattice'))
h = Sketch(W, H, 59, rock('chalk'), "0-26| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_diamond')); h.wild[:] = False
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
build('glass')
# ================================ THE GLASS
for x in range(6, 21): T(17171 + (x > 6) + (x == 20), (x, 6)); T(17155 + (x > 6) + (x == 20), (x, 1))
for y in range(2, 6): T(17163, (6, y)); T(17165, (20, y))
T('mn_chairR_up', (13, 8)); T('mn_chairR_down', (13, 5))                                                        # the throne, and the throne
P(('mn_candelabra', 9, 7), ('mn_candelabra', 17, 7), ('mn_candelabra', 9, 4), ('mn_candelabra', 17, 4))
P(('gw_drape0', 7, 5), ('gw_drape1', 18, 5), ('gw_drape1', 7, 2), ('gw_drape0', 18, 2))                                   # the veils, pulled back
def post(x, y): [h.bit('stw_post_round', 0, j, (x, y + j)) for j in (0, 1, 2)]
post(6, 5); post(20, 5)                                                                                  # what holds it up
WAIVE = ((13, 8),)                                                                                     # the throne's on it
# ================================ THE SIX, and what each of them keeps by the chair
T('mn_chairR_right', (6, 13), (5, 16), (6, 19)); T('mn_chairR_left', (20, 13), (21, 16), (20, 19))
P(('lm_viewer', 3, 15), ('mn_books', 4, 12), ('mn_globe', 4, 20)); T('mn_tea', (5, 14)); T('mn_dt_cand', (5, 18))
T('mn_gramophone', (22, 20)); P(('mn_console', 22, 14), ('lm_arclamp', 24, 12)); T('mn_dt_cand', (22, 14)); T('mn_table_s', (22, 17))
T('mn_chair_left', (20, 23))                                                                            # the Provost's
P(('lm_cradle_cold', 18, 10), ('lm_cradle_cold', 10, 22), ('mn_coat', 7, 23), ('mn_bench', 8, 24))
# ================================ who's here
L('XATU', 3, 18, face='right', why="sees today with one eye and tomorrow with the other, and votes with whichever's nearer")
L('LUNATONE', 23, 13, 'flies', [(23, 13)], face='left', why="is one of the moons.  They're waiting for the other one")
L('SLOWKING', 22, 18, face='left', why="seconded something in the spring, and is about to")
L('CHINGLING', 21, 20, 'flies', [(21, 20)], face='left', why="says everything after Halda, twice")
L('MEOWSTIC', 20, 22, face='left', why="keeps its ears shut, like the Provost, and keeps her chair")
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
shut([(x, y) for x in range(6, 21) for y in (3, 4, 5, 6) if (x, y) != (13, 6)])                 # all but the square he's stood on
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
