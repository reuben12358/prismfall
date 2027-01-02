"""The Elector's Palace, the Hall of Audience (206).
WHO BUILT IT   An Elector who liked being asked for things.
WHAT IT'S FOR  It was for asking.  Kassan's got it, and it's for selling.
THE BIG THING  Three dinners for two.  There are three little rooms off the hall, and they can't see into each other, and there's a guest in each who thinks he's the only one here: Ashkaar's on the left with a fire, Isenmar's on the right
               with a block of ice that cost more than the dinner, and Meridian's by the steps, with a lamp to read by.  Behind the lot of them there's a passage, with a door into the back of each, and it comes out either side of the throne.
               One host, three leases, one pen.
THE PLAN       A hall, and booths stuck on it wherever there was a wall.  The doors to the gallery and the crypt go past two of them.
WHAT'S GONE    The squares that are cleaner than the floor are where things used to stand.  There were six pillars, with bones in them, and two sofas.
WHERE THEY STAND  Kassan 14,7; the paymaster in his doorway, 12,10; the quartermasters in theirs, 6,13 and 22,13.  The doors are 2,14-15 and 26,14-15."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 29, 25; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('t', (12, 4, 17, 8)); box('p', (4, 4, 11, 5), (18, 4, 24, 5), (5, 6, 5, 8), (10, 6, 10, 8), (23, 6, 23, 8))             # the throne; the passage, and its three doors
box('b', (3, 9, 6, 13), (8, 9, 11, 11), (21, 9, 25, 13))                                                  # the three dinners
box('h', (12, 9, 19, 12), (8, 12, 19, 20), (10, 21, 18, 22), (12, 23, 16, 23)); box('h', (2, 14, 7, 16), (20, 14, 26, 16))      # the hall, and the way to the doors
CLEAN = {(10, 15), (18, 18), (10, 21), (12, 15), (13, 15)}                                                      # three pillars, and the other sofa
ROOM = dict(t=('harvest', 2, 'fl_sunset'), p=('moss', 2, 'fl_plank'), b=('harvest', 2, 'fl_sunset'), h=('harvest', 2, lambda x, y: 'fl_yellow' if (x, y) in CLEAN else 'fl_clay'))
h = Sketch(W, H, 59, rock('chalk'), "0-24| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_clay')); h.wild[:] = False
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
PAGE, STOOL = 2869, 5147
def dinner(x, y, *more):
    """a table laid for two, and the paper"""
    for i in (0, 1): T(3358 + i, (x + i, y)); T(3374 + i, (x + i, y + 1))
    T('mn_dt_plate', (x, y), (x + 1, y)); T('mn_dt_cand', (x, y + 1))
def rug(k, x0, y0, x1, y1):
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1): n = 'n' * (y == y0) + 's' * (y == y1) + 'w' * (x == x0) + 'e' * (x == x1); T('mn_rug%s_%s' % (k, n or 'c'), (x, y))
# ================================ THE THRONE.  You go round either side of it
T('mn_chairR_down', (14, 5))
T('mn_orchid', (13, 4), (16, 4))
P(('lm_banner_w', 13, 2), ('lm_banner_w', 15, 2))
# ================================ THE PASSAGE, where dinner comes from
P(('mn_china', 7, 3), ('hb_barrel2', 11, 3), ('mn_sideboard2', 20, 4)); T('hb_keg', (4, 5)); T('mn_dt_plate', (20, 4)); T('mn_umbrella', (24, 4))
# ================================ ASHKAAR'S.  She doesn't feel the cold; he's lit the fire to show he's thought about it
dinner(4, 10); T('mn_chairR_right', (3, 10)); T('mn_chair_left', (6, 10)); P(('fw_brazier', 3, 11), ('wr_ban_ash', 6, 7), ('wr_rack', 3, 7))
# ================================ MERIDIAN'S.  They like to read it before they sign it
dinner(9, 10); T('mn_chair_right', (8, 10)); T('mn_chairR_left', (11, 10)); P(('lm_arclamp', 8, 7), ('lm_banner', 9, 7))
# ================================ ISENMAR'S.  He sent to the glacier for the ice
dinner(22, 10); T('mn_chair_right', (21, 10)); T('mn_chairR_left', (24, 10)); P(('x_boulder_ice', 24, 11), ('wr_ban_ise', 25, 7)); T('mn_chairR_left', (24, 10))
# ================================ THE HALL, and what hasn't gone yet
def post(x, y): [h.bit('stt_post_round', 0, j, (x, y + j)) for j in (0, 1, 2)]
post(18, 13); post(10, 16); post(18, 19)
P(('mn_palm_big', 19, 10), ('mn_sofa', 15, 15), ('hb_rugline', 15, 20), ('hb_boxes', 11, 21), ('mn_palm', 19, 16))
# ================================ who's here
L('PERSIAN', 14, 5, 'flies', [(14, 5)], face='down', why="keeps the throne warm between audiences.  It's never been asked to get down")
L('INDEEDEE', 9, 5, 'walks', [(8, 5), (9, 5), (10, 5), (11, 5), (12, 5), (12, 6)], face='left', why="takes round the three dinners, and has to remember which one's been told what")
L('GIMMIGHOUL', 16, 6, face='down', why="is the treasury.  You can hear there isn't much in it")
L('MURKROW', 10, 11, 'flies', [(10, 11)], face='left', why="has got the pen.  There's only the one, and it goes round after the soup")
L('CACNEA', 18, 18, 'flies', [(18, 18)], face='left', why="is standing in for a pillar.  Nobody's asked it to, and nobody's asked what it'd fetch")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
