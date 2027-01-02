"""The Elector's Palace, the Shelf Archive (941).
WHO BUILT IT   A clerk.  There was too much owing for the room, and his brother had a salt mine.
WHAT IT'S FOR  Knowing who owes what to whom.  Everything every Elector's ever sold is in here, and who to, and who to after that.
THE BIG THING  The shelves are on rails.  There are two lines of track straight across the aisles, and whatever's stood in your way is a truck of ledgers: you pull a lever, and it rolls.
               At the far end there's a strongroom door, out of a bank, with one book on a table in front of it.
THE PLAN       The puzzle's as it was: five aisles, the gates across rows 6 and 11, and every square of it's where it was.  The track runs on out of each end of the top row into a siding, where the next lot's waiting.
The same papers and the same boards as the passage behind the three dinners (206).  The way out goes up to the Mural Gallery."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 23, 19; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('a', (4, 3, 17, 11), (3, 12, 19, 16), (10, 17, 12, 17)); box('s', (1, 6, 3, 6), (18, 6, 21, 6))                     # the archive; the two sidings
ROOM = dict(a=('moss', 3, lambda x, y: 'fl_tancheck' if 3 <= y <= 5 else 'fl_plank'), s=('moss', 2, 'fl_plank'))
h = Sketch(W, H, 59, rock('chalk'), "0-18| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_plank')); h.wild[:] = False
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
build('harvest')
# ================================ THE TRACK, two lines of it, and the trucks at the ends
AISLES = (4, 5, 7, 8, 10, 11, 13, 14, 16, 17)
T('cv_rail_h', *[(x, y) for x in AISLES for y in (6, 11)], (2, 6), (3, 6), (18, 6), (19, 6), (20, 6))
T('cv_cart', (3, 6)); T('cv_cart_salt', (18, 6)); T('cv_cart', (20, 6))
# ================================ THE SHELVES that stay put
P(*[('mn_books', x, y) for x in (6, 9, 12, 15) for y in (6, 8, 10)])
# ================================ the clerk's end.  Only the corners: nobody's to trip over anything when the trucks are moving
P(('mn_books2', 18, 11), ('mn_books', 3, 11), ('mn_sideboard2', 18, 16), ('lm_arclamp', 19, 12)); T('wr_sacks', (3, 16)); T('mn_trunk', (4, 16)); T('mn_dt_cand', (18, 16))
# ================================ THE STRONGROOM DOOR
P(('lm_vault', 10, 0),); T('mn_sconce', (8, 1), (14, 1))
# ================================ the levers, and the brass plate
T('cv_points', (5, 14), (8, 14), (7, 8), (10, 8), (8, 7)); T(5540, (14, 15))
# ================================ who's here
L('NUMEL', 1, 6, face='right', why="did this in the mine.  It was told there'd be less pulling")
L('TIMBURR', 21, 6, face='left', why="pushes from this side.  They haven't noticed each other")
L('KLINK', 12, 8, 'flies', [(12, 8)], face='down', why="is part of the works.  It goes round when you pull something, whether that helps or not")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
