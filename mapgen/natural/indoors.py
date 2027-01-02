"""Standing a room up, so that whoever draws it can think about the room (Claude 2027-01-02, out of Hawthorn's keeps).
You draw the floor plan; these put the floor down, stand the walls over the north side of every bit of it, and run the top of the wall round the outside, in real pieces.  They decide nothing about where anything goes.

    from natural.sketch import *
    from natural.indoors import *
    f = plan(17, 13); box(f, 'k', 3, 5, 8, 9); box(f, 'b', 9, 5, 12, 7)        # a letter for every kind of floor; ' ' is the dark
    h = Sketch(17, 13, 59, rock('chalk'), "0-12| 0", Canvas(17, 13, '.').text(), {}, steps='chalk', ground=P1('fl_oak')); h.wild[:] = False
    papered(h, f, dict(k=('cream', ['fl_oak'], 3), b=('rose', ['fl_rose'], 2)), 'wl_mahogany')     # letter: (which wall, which floors, how high the wall stands)
    stone(h, f, dict(k=(['fl_flag'], 4)), 'tan')                                                    # or stone; the stones are the names in natural/rooms.py's STONE

A wall goes on the bottom sheet, so things can hang on it.  `behind(h, (x, y), ...)` is for something that stands up against the foot of a stone wall.  Walls are wl_NAME (docs/real_kit/indoors.png), or 'pine' (real boards), or 'timber'
(dark frame, lattice), or a function (x, j, n, left, right) -> tile: j is how far up the wall, n how high it is, left and right whether it goes on that way."""
import numpy as np
from natural.sketch import K
from natural import rooms
P1 = K.P1
def bit(n, c, r): return max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
def plan(W, H): return np.full((H, W), ' ')
def box(f, k, x0, y0, x1, y1): f[y0:y1 + 1, x0:x1 + 1] = k
def behind(h, *at): h.raws.extend((2, x, y, 0) for x, y in at)
def paper(name): return lambda x, j, n, left, right: bit('wl_' + name, x % 5, 4 if j == 0 else 3)
def pine(x, j, n, left, right):
    """real boards: a beam along the top, a sill along the bottom, a log wherever the wall stops"""
    if j == 0: return 3192 if not left else 3194 if not right else 3237
    return 3229 if j == n - 1 else 3184 if not left else 3186 if not right else 3185
LATTICE = ((5907, 5908, 5909), (5915, 5916, 5917), (5923, 5924, 5925))
def timber(x, j, n, left, right): return LATTICE[max(0, 2 - j)][0 if not left else 2 if not right else 1]
WALL = dict(pine=pine, timber=timber)
def _stand(f, high):
    H, W = f.shape; wall = {}
    for y, x in np.argwhere(f != ' '):
        for j in range(high[f[y, x]]):
            if y - 1 - j < 0 or f[y - 1 - j, x] != ' ': break
            wall.setdefault((int(x), int(y) - 1 - j), (j, high[f[y, x]], int(x), int(y)))
    return wall
def papered(h, f, ROOM, trim):
    """a papered or boarded room.  `trim` is the wall whose edge runs round the whole plan"""
    H, W = f.shape; wall = _stand(f, {k: r[2] for k, r in ROOM.items()}); inside = lambda x, y: 0 <= x < W and 0 <= y < H and bool(f[y, x] != ' ' or (x, y) in wall)
    who = lambda q: f[q[3], q[2]] and ROOM[f[q[3], q[2]]][0]
    for y in range(H):
        for x in range(W):
            if f[y, x] != ' ': F = ROOM[f[y, x]][1]; t = F[(x * 7 + y * 3) % len(F)]; h.raws.append((0, x, y, t if isinstance(t, int) else P1(t))); continue
            if (x, y) in wall:
                q = wall[x, y]; k, j, n = who(q), q[0], q[1]; same = lambda c: (c, y) in wall and (who(wall[c, y]), wall[c, y][0]) == (k, j)
                h.raws += [(0, x, y, (k if callable(k) else WALL.get(k) or paper(k))(x, j, n, same(x - 1), same(x + 1))), (2, x, y, 505)]; continue
            side = tuple(int(inside(*q)) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)))
            at = rooms.EDGE[side] if any(side) else next((p for p, q in zip(((5, 3), (6, 3), (5, 4), (6, 4)), ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))) if inside(*q)), (1, 1)); h.raws += [(0, x, y, bit(trim, *at)), (2, x, y, 505)]
def stone(h, f, ROOM, trim):
    """a stone room: letter -> (floors, how high)"""
    H, W = f.shape; wall = _stand(f, {k: r[1] for k, r in ROOM.items()}); S = rooms.STONE[trim]; night = bit('wl_cream', 1, 1); ins = lambda x, y: 0 <= x < W and 0 <= y < H and bool(f[y, x] != ' ' or (x, y) in wall); solid = trim in ('tan', 'white')
    def ground(x, y): F = ROOM[f[y, x]][0]; t = F[(x + y * 3) % len(F)]; return t if isinstance(t, int) else P1(t)
    for y in range(H):
        for x in range(W):
            if f[y, x] != ' ': h.raws.append((0, x, y, ground(x, y))); continue
            if (x, y) in wall:
                j, n, a, b = wall[x, y]; stops = lambda c: (c, y) not in wall and not (0 <= c < W and f[y, c] != ' ')
                t = bit(*S['foot']) if j == 0 else bit(*S['top'][0 if stops(x - 1) else 2 if stops(x + 1) else 1]) if j == n - 1 else bit(*S['face'])
                h.raws += [(0, x, y, ground(a, b) if j == 0 else t if 0 < j < n - 1 else night), (1, x, y, 0 if 0 < j < n - 1 else t), (2, x, y, 505)]; continue
            ins2 = lambda a, b: ins(a, b) and not (solid and (a, b) in wall and b > y)                            # a town wall has its own top: nothing over it
            side = [ins2(*q) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y))]; name = ''.join(k for k, q in zip('nswe', side) if q) or next((k for k, q in zip(('SE', 'SW', 'NE', 'NW'), ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))) if ins2(*q)), None)
            near = next((q for q in ((x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)) if 0 <= q[0] < W and 0 <= q[1] < H and f[q[1], q[0]] != ' '), None)
            h.raws += [(0, x, y, ground(*near) if near and name and not solid else night), (1, x, y, bit(*S[name]) if name else 0), (2, x, y, 505)]
