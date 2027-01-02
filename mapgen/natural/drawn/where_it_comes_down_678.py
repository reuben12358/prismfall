"""Where It Comes Down (678): the hole in the white face over the violets, at the far end of Prism Falls.
What it is: everybody who's ever stood on that road has wondered what's at the end of it.  It goes into the bank up there, and this is where it comes out: all of it, across the floor in a bow, red on the outside.
What made it: the brook that carries it.  It comes in through the wall on the right, goes round the way a river does, and stops in a pool by the door; and it's the blue.
The big thing: you walk in at the end of a rainbow, and it goes away from you round the corner.
Who's here: there is a pot.  There's a Milcery in it, and that's all there is in it.  A Farfetch'd who'd been told gold, and has dug three holes.  A Klefki who came for the same reason.  A Ribombee with too much choice.
A Girafarig whose front end likes the green and whose back end likes the yellow.  An Audino who's lain down in the violet and isn't getting up.
0 all of it.
Where things are: the candy's out at the far end of the red; the scale's in the water's edge by the pot; the stone's in the spoil by the Farfetch'd's biggest hole."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Where It Comes Down"
W, H = 34, 34; P1 = K.P1
MOVED = {(24, 8): (27, 7), (9, 13): (22, 25), (20, 10): (7, 24)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
# ---- the room's the shape of the bow: it comes in at the right and bends down to the door
room = A((4, 19), (8, 18), (8, 14), (10, 11), (13, 10), (13, 7), (20, 6), (21, 5), (30, 5), (30, 14), (34, 14), (34, 17), (30, 17), (30, 23), (27, 26), (21, 27), (19, 28), (19, 31), (16, 31), (16, 28), (12, 27), (5, 27), (3, 25), (3, 20))
d.g[room] = '.'
# ---- the colours, each inside the last, corner by corner
OUT = [('red', [(9, 22.5), (10, 16), (13.6, 10.4), (19, 7), (26, 6), (30, 6), (30, 22.5)]), ('rust', [(11, 22.5), (12, 16.6), (15.2, 12), (20, 9), (26, 8), (30, 8), (30, 22.5)]), ('gold', [(13, 22.5), (14, 17.4), (16.8, 13.4), (21, 10.8), (26, 10), (30, 10), (30, 22.5)]),
       ('lime', [(15, 22.5), (15.8, 18), (18.3, 14.6), (22, 12.6), (26, 12), (30, 12), (30, 22.5)]), ('blue', [(17, 22.5), (17.7, 18.8), (20, 16), (23, 14.4), (26, 14), (34, 14), (34, 22.5)]), ('violet', [(20, 22.5), (20.6, 20), (22, 18.2), (24, 17.2), (26, 17), (30, 17), (30, 22.5)]),
       ('pink', [(22, 22.5), (22.5, 21), (23.5, 20), (25, 19.2), (30, 19), (30, 22.5)]), ('', [(24, 22.5), (24.6, 21.6), (26, 21), (30, 21), (30, 22.5)])]
band = {}
for i, (k, p) in enumerate(OUT[:-1]): band[k] = A(*p) & ~A(*OUT[i + 1][1]) & room
water = band.pop('blue') | A((16, 22), (21, 22), (22, 24), (21, 26), (16, 26), (15, 24)); d.g[water] = '~'
floor = room
h = Sketch(W, H, 57, rock('chalk'), "0-33| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='chalk', shade='g', ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[24:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 16 + i, 30, P1('st_chalk%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
for k, m in band.items(): T('tg_' + k, *[(int(x), int(y)) for y, x in np.argwhere(m & ~water)])
# ---- where it's run on a bit past the end
T('tg_red', (9, 23), (10, 23), (9, 24)); T('tg_rust', (11, 23), (12, 23), (12, 24)); T('tg_gold', (13, 23)); T('tg_violet', (22, 23), (23, 23)); T('tg_pink', (24, 23), (25, 23), (25, 22), (24, 24))
# ---- the pot, by the water, at the very end of it
T('mn_plinth', (14, 25)); T('cs_shell0', (21, 26)); P(('nt_lily', 23, 24), ('nt_reed1', 15, 21), ('nt_reed1', 20, 25), ('nt_lily', 31 - 3, 12))
# ---- what comes of being told there's gold
T('cv_hole', (6, 22), (5, 25), (9, 26)); T('S_rubble0', (7, 22), (10, 26)); T('S_rubble1', (6, 25), (5, 21)); T('nt_rocks_s0', (5, 22), (8, 26)); T('nt_rocks_s2', (6, 21)); T('cv_tools', (4, 23)); P(('x_boulder_grey', 4, 19), ('ck_boulder', 27, 23), ('ck_pebbles', 26, 24))
T('gr_clover0', (12, 25), (17, 28), (22, 6), (27, 21)); T('gr_clover1', (20, 27), (9, 15), (29, 5)); T('gr_tuft0', (14, 9), (24, 26), (8, 20)); T('gr_tuft1', (11, 26), (18, 7), (29, 22)); T(4941, (15, 27), (22, 5), (26, 5)); T(5638, (19, 27), (9, 17), (25, 25)); T(5639, (13, 11), (28, 21))
L('MILCERY', 14, 24, 'flies', [(14, 24)], face='down', why="there is a pot.  It's in it.  It isn't gold, and it does wish people wouldn't look like that")
L('FARFETCHD', 7, 23, face='left', why="was told there'd be gold.  Three holes so far, and it's thinking where the fourth goes")
L('KLEFKI', 11, 25, face='right', why="came for the same gold, by another road.  It's been looking at the pot for an hour")
L('RIBOMBEE', 10, 20, 'flies', [(12, 15), (18, 9), (26, 7), (26, 9), (19, 11), (14, 17), (23, 19)], why="does one colour, sees the next one, does that")
L('GIRAFARIG', 15, 18, face='right', why="the front end's eating the green and the back end's eating the yellow.  Neither will move up")
L('AUDINO', 25, 18, 'sleeps', face='left', why="lay down in the violet for a minute, on Tuesday")
L('DOLLIV', 24, 13, face='down', why="it's standing in the green with its feet in the blue, seeing if it'll take")
L('JUMPLUFF', 22, 8, 'flies', [(28, 6), (18, 8), (12, 13)], why="blew in with it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
