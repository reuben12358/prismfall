"""The Long Slide (589): the hole between the two boulders in the reeds, at the east end of the Reedholms.
What it is: water used to run through this bank from top to bottom and out into the river, and one night it froze.  Then a Buizel sat down on it.
What's happened since: that.  Every day, for years, by everybody, so it's as slick as glass and it gets a bit longer.
The big thing: one ribbon of ice from the top of the cave to the bottom, down two drops and round a bend and into the pool.
Who's here: the queue, at the top.  The Psyduck at the front of it has been at the front of it since yesterday.  One on the way down.  A Sealeo, who's too big, and is the reason the bend's so wide.  A Surskit going up it, which nobody
else can do, and nobody likes to see.
4 the top, 2 the bend, 0 the pool.
Where things are: one's where the queue stands; one's in the dent where people miss the bend; and the herb's in the reeds by the pool, that came down with somebody."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Long Slide"
W, H = 38, 26; P1 = K.P1
MOVED = {(22, 9): (33, 4), (31, 11): (14, 10), (26, 12): (5, 12)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
top = A((26, 3), (34, 3), (35, 5), (35, 9), (24, 9), (24, 6), (26, 5))
mid = A((13, 9), (24, 9), (35, 9), (35, 14), (24, 14), (24, 15), (14, 15), (12, 13), (12, 10))
low = A((4, 11), (12, 11), (14, 15), (24, 15), (24, 14), (30, 14), (30, 18), (26, 20), (21, 20), (21, 23), (18, 23), (18, 20), (5, 20), (2, 18), (2, 13))
d.g[top | mid | low] = '.'; floor = d.g == '.'
d.area('~', (4, 13), (8, 13), (10, 15), (11, 17), (10, 19), (5, 19), (3, 17), (3, 14))
ice = Canvas(W, H, '.').run('#', 3, (30.5, 6), (30.5, 10), (26, 11), (19, 11), (17, 12.4), (17, 15.4), (14, 17), (10, 16)) | A((14, 10), (20, 9.4), (20, 13), (15, 13))
h = Dyed(W, H, 57, rock('brown'), "0-25| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
base = np.where(top, 4, np.where(mid, 2, 0))
gap = lambda m: ND.distance_transform_cdt(~np.pad(m, 1), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, base, np.minimum(np.minimum.reduce([gap(top) + 4, gap(mid) + 2, gap(low)]), np.where(np.arange(H)[:, None] > 15, 3, 6))); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 22, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 23, (P1('E_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
# ---- the ribbon: it goes over the edge of each drop and doesn't stop
s = shapes(ice)
for y, x in np.argwhere(ice & h.wet): h.raws.append((0, int(x), int(y), h.water))
for y, x in np.argwhere(ice): h.raws.append((1, int(x), int(y), P1('gd_ice_%02d' % s[y, x])))
h.flight(33, 7, 2, 2, 'brown'); h.flight(26, 12, 2, 2, 'brown')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the reeds have found their way down, where there's water and a bit of light
T('tg_gold', (3, 12), (4, 12), (6, 12), (7, 12), (8, 12), (9, 12), (9, 13), (10, 13), (10, 14), (11, 14), (2, 15), (2, 16), (2, 17), (4, 19), (5, 20 - 1), (28, 16), (29, 16), (28, 17), (29, 17), (29, 15), (27, 17), (28, 18), (27, 18))
P(('nt_boulder', 15, 18), ('nt_boulder', 24, 5), ('pf_logbench', 21, 18), ('nt_log', 25, 16), ('fw_reeds0', 3, 10), ('fw_reeds1', 11, 12), ('E_stal', 22, 15), ('E_stal', 34, 12))
T('nt_rocks_s0', (20, 14 + 1), (34, 11), (13, 19)); T('nt_rocks_s1', (25, 4), (12, 12), (22, 19)); T('nt_rocks_s2', (34, 6), (24, 18)); T('E_rubble0', (29, 4), (21, 16), (33, 11)); T('E_rubble1', (23, 17), (18, 20), (28, 4)); T('fw_drift0', (27, 4), (18, 16)); T('fw_drift1', (32, 9), (13, 15)); T('fw_drift2', (24, 9 + 1), (19, 18))
T('fw_tracks1', (21, 17), (24, 15), (27, 14), (27, 11), (34, 9), (33, 6))
L('PSYDUCK', 30, 5, face='down', why="at the front.  It's been at the front since yesterday.  It's thinking")
L('BUIZEL', 31, 5, face='left', why="second.  Has stopped saying anything"); L('CUBCHOO', 32, 5, face='left', why="third, and only wants to watch somebody else do it first")
L('BUIZEL', 30, 7, 'flies', [(30, 10), (26, 11), (18, 11), (17, 14), (13, 16), (8, 16), (9, 19), (20, 18), (26, 15), (27, 11), (33, 9), (34, 6), (31, 6)], face='down', why="on its way down.  It gets out at the bottom, runs round by the steps, and pushes in")
L('SEALEO', 15, 11, 'sleeps', face='right', why="too big.  Goes straight on at the bend every time, which is why there's a dent, and this time it's stayed there")
L('SURSKIT', 21, 11, 'walks', [(28, 11)], face='right', why="going up it.  Nobody else can, and it makes a point of it")
L('BUIZEL', 7, 16, 'swims', [(6, 14), (9, 18)], face='right', why="at the bottom.  Gives marks")
L('WIGLETT', 12, 19, face='up', why="has put its head up in the run-off, and will be sorry")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
