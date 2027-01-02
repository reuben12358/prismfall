"""Departures (749): the hole with the ladder in it, on the altar deck, on the roof of Stormwatch Spire.
What it is: the lounge, for the airships.  Windows, benches, somewhere to put your bag, and a board that tells you when.
What's happened since: it's blowing a storm.  Nobody's flying in that.
The big thing: a departure lounge with every bird in Zenith in it, sat in rows, looking at the board.  Everything on the board's late.
Who's here: an Altaria, being good about it.  Two Flamigo, who've each been stood on the same leg since the morning.  An Unfezant, who wants to speak to somebody.  A Farfetch'd with a packed lunch.  A Dodrio, who can't fly and has
come to see somebody off.  A Drifblim tied to its luggage.  A Pelipper on the desk, who hasn't heard anything either.  An Emolga, asleep on three seats.
And an Archen, by the window, with a little case.  It's never flown.  It's come every day for a year.  It's got a good feeling about today.
0 all of it.
Where things are: the candy's been left on a seat; the ether's by the bags; the thunderstone hit the window on Tuesday and came in."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
NAME = "Departures"
W, H = 34, 26; P1 = K.P1
MOVED = {(10, 9): (21, 17), (6, 14): (4, 14), (23, 9): (24, 9)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); box = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
floor = box(4, 9, 26, 18) | box(27, 8, 30, 15) | box(12, 18, 21, 19) | box(16, 20, 18, 22)
h = Sketch(W, H, 57, rock('slate'), "0-25| 0", "0-25| 0 .*34", {}, shade='n', hedge='night', ground=P1('fl_grey'), ease=False); h.ridges = True
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
# ---- the walls: steel, and along the back it's all window, four squares high
wall = {}
for y, x in np.argwhere(floor):
    if not floor[y - 1, x]:
        n, paper = (5, 'wl_glass') if x < 27 else (4, 'wl_steel')
        for k in range(n):
            if y - 1 - k >= 0 and not floor[y - 1 - k, x]: wall[int(x), int(y) - 1 - k] = (paper, 4 if k == 0 else 3)
inn = lambda x, y: 0 <= x < W and 0 <= y < H and (bool(floor[y, x]) or (x, y) in wall)
for y in range(H):
    for x in range(W):
        if floor[y, x]: h.raws.append((0, x, y, P1('fl_grey'))); continue
        if (x, y) in wall: t = (bit(wall[x, y][0], x % 5, wall[x, y][1]), 0, 505)
        else:
            side = tuple(int(inn(*q)) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)))
            at = rooms.EDGE[side] if any(side) else next((p for p, q in zip(((5, 3), (6, 3), (5, 4), (6, 4)), ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))) if inn(*q)), (1, 1)); t = (bit('wl_steel', *at), 0, 505)
        h.raws += [(z, x, y, t[z]) for z in (0, 1, 2)]
h.raws += [(1, 17, y, P1('mn_ladder')) for y in (22, 23)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the ship, outside.  It isn't going anywhere
S = K.STAMPS['lm_airship']['layers']
for j in range(3):
    for i in range(6):
        t = [int(S[z][j][i]) for z in range(3) if S[z][j][i]]
        if t: h.raws += [(1, 6 + i, 5 + j, t[-1]), (2, 6 + i, 5 + j, 505)]
# ---- the board
P(('lm_monitors', 14, 5), ('lm_monitors', 16, 5), ('lm_monitors', 18, 5), ('lm_speaker', 20, 8), ('lm_speaker', 13, 8))
# ---- the carpet, the seats and the bags
for y in range(10, 20):
    for x, k in ((16, 'w'), (17, ''), (18, 'e')): h.raws.append((1, x, y, P1('mn_rugB_' + (('n' if y == 10 else 's' if y == 19 else '') + k or 'c'))))
P(*[('lm_bench', x, y) for y in (12, 15) for x in (6, 9, 12, 20, 23)]); T('mn_trunk', (12, 9), (8, 12), (11, 16), (22, 15), (14, 12)); T('mn_hatboxes', (8, 15), (22, 12)); T('wr_sacks', (5, 16), (4, 16)); T('mn_dt_plate', (20, 16))
# ---- the desk, and the way out to the gantry, that's shut
T('lm_counter_l', (27, 11)); T('lm_counter_m', (28, 11), (29, 11)); T('lm_counter_r', (30, 11)); P(('lm_lift', 28, 5), ('lm_news', 26, 9), ('lm_planter3', 23, 18), ('lm_planter3', 5, 18), ('lm_plant', 30, 14), ('lm_plant', 4, 8), ('lm_arclamp', 15, 16), ('lm_arclamp', 19, 16))
L('PELIPPER', 28, 10, face='down', why="on the desk.  Hasn't heard anything either"); L('UNFEZANT', 28, 13, face='up', why="wants to speak to somebody")
L('ALTARIA', 7, 13, face='up', why="is being very good about it"); L('FLAMIGO', 12, 13, face='up', why="same leg since this morning"); L('FLAMIGO', 13, 14, face='left', why="has just noticed it's the wrong leg")
L('FARFETCHD', 21, 15, 'flies', [(21, 15)], face='down', why="brought a packed lunch.  It's had it.  It's now thinking about the leek"); L('EMOLGA', 24, 15, 'flies', [(24, 15)], face='left', why="asleep across two seats")
L('DODRIO', 10, 17, face='right', why="can't fly.  Came to see somebody off, and it's been the longest goodbye any of them's had"); L('DRIFBLIM', 23, 11, 'flies', [(23, 10)], face='up', why="tied to its bag, by itself, so as not to miss anything by leaving")
L('ARCHEN', 11, 9, face='up', why="has never flown.  Has come every day for a year with a little case.  It's got a good feeling about today")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
