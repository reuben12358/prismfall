"""The Palace of Glass, the Undercroft of Echoes (355).
WHO BUILT IT   Whoever was here before the palace.  They cut a bath in every bay of the cellar and didn't say what for.
WHAT IT'S FOR  Looking in the water.  It shows you somebody.  It's usually somebody you'd give a lot to see again.
WHAT'S HAPPENED SINCE   Scholars.  They came down to look, and you can't lean over in a coat, so they took it off and hung it up.
THE BIG THING  The coats.  There's a pool in every bay, and a coat on a stand beside every pool, and whatever they had with them; and nobody in the place.
               An umbrella, and it wasn't raining.  Two hat boxes.  A trunk, so he'd thought about it.  One's only got a candle.  Two of them came together.
THE PLAN       A cellar on fat piers, a bay and a bath at a time.  You come down the stair to the cloakroom, where somebody decided that if it was going to go on they'd better give out tickets.  At the top end there's one long bath by
               itself.  That's the first Archseer's.  He hadn't got a coat.
WHO            A Dusclops on the desk.  A Greavard, by one of the coats.
The trainer at 8,18 looks along to 10,18.  The stair goes up to the Gate of Veils (347)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 33, 31; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('s', (4, 6, 24, 22), (3, 12, 3, 20), (25, 11, 29, 22))                                                  # one low room, the size of the house upstairs, less the corner they bricked up
box('s', (13, 23, 18, 24), (11, 25, 24, 28), (15, 29, 17, 29))                                             # the way down, and the cloakroom at the bottom of it
ROOM = dict(s=('ruin', 3, 'fl_crypt'))
h = Sketch(W, H, 58, rock('chalk'), "0-30| 0", Canvas(W, H, '.').text(), {}, water=('auto', 'Lock Water', 'pf'), steps='chalk', ground=P1('fl_crypt')); h.wild[:] = False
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
build('ruin')
BLACK = RC.vauto('pf', 'Lock Water', 0)
def bath(x0, y0, x1, n=3):
    """a stone bath, n rows of it and its foot, full of black water"""
    for x in range(x0, x1 + 1):
        c = 0 if x == x0 else 2 if x == x1 else 1
        for j in range(n + 1): h.raws += ([(0, x, y0 + j, BLACK)] if j < n else []) + [(1, x, y0 + j, bit('stw_tower_sq', c, 4 if j == n else 2 if j == n - 1 else 0 if j == 0 else 1))]
COAT = 'mn_coat'
# ================================ THE BATHS, and whose
bath(14, 7, 18)                                                                                        # the first Archseer's.  No coat
bath(6, 8, 8); P((COAT, 9, 9)); T('mn_umbrella', (5, 11))                                                    # it wasn't raining
bath(21, 8, 23); P((COAT, 20, 9)); T('mn_hatboxes', (20, 11), (21, 12))                                         # two hats
bath(6, 14, 8); P((COAT, 9, 15))                                                                       # he heard his sister
bath(11, 13, 13); P((COAT, 10, 12)); T('mn_trunk', (11, 17))                                               # he'd thought about it
bath(19, 13, 21); P((COAT, 18, 13)); T('mn_globe', (19, 17))
bath(26, 11, 28); P((COAT, 29, 13)); T('wr_sacks', (26, 15))                                                 # his candle's still lit.  It isn't a candle
bath(10, 19, 12); P((COAT, 9, 20)); T('wr_sacks', (13, 22))
bath(19, 19, 21); P((COAT, 22, 20), (COAT, 18, 20))                                                          # they came together
bath(25, 19, 28); P((COAT, 24, 20)); T('mn_gramophone', (24, 22))
# ================================ THE CLOAKROOM
P(*[(COAT, x, 24) for x in (19, 20, 22, 23)]); T('mn_trunk', (24, 26)); T('mn_hatboxes', (18, 25)); P(('mn_console', 19, 27), ('mn_console', 21, 27)); T('mn_dt_cand', (22, 27))
P(('pf_roadstone', 14, 25), ('cv_lamp_on', 12, 25))
# ================================ the piers.  There's a palace on top of this
P(('cr_ruin_p', 12, 8), ('cr_ruin_p', 16, 13), ('cr_ruin_p', 23, 14), ('cr_ruin_p', 16, 19), ('cr_ruin_p', 4, 7))
# ================================ who's here
L('DUSCLOPS', 21, 26, 'flies', [(21, 26)], face='down', why="gives you a ticket for your coat.  It's very particular that you keep the ticket")
L('GREAVARD', 9, 11, face='up', why="is waiting for him.  It's been a good dog since 281")
L('YAMASK', 19, 9, 'flies', [(19, 9)], face='left', why="carries a face about, and has come to see if it's anybody's")
L('MISDREAVUS', 20, 14, 'flies', [(20, 14)], face='left', why="does the voices.  It doesn't know who they are, it only says what the water says")
L('LITWICK', 28, 15, face='up', why="was lit by somebody who said he'd be five minutes, and it hasn't burned down, and it hasn't gone to look")
L('DUSKULL', 23, 21, 'flies', [(23, 21)], face='left', why="tries them on when there's nobody here")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
