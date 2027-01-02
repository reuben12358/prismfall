"""The Granary (622): the hole in the red grass, in the top corner of the Marrow Road.
What it is: when they shut the door in the skull, Sahar told her team all they'd found was a collapsed granary.  Nobody believed her, and two of them still don't speak to her.  This is it.  It was here all along, half a mile up the road.
What made it: people, a thousand years ago: four round bins, cut down into the rock from a floor you can walk round on, with plaster on them.
The big thing: the bins.  One's full, to the brim, and it's still good.  One's half full.  One's empty, and swept.  And one did collapse.
Who's here: a Mudbray in the half one, up to the ears.  Two Sandshrew who carry for the winter, and haven't been told which winter.  A Golett with a shovel's worth of a job, who levels off the full one every night.  A Maractus where the roof
let the light in.
2 the floor, 0 the bottom of the bins.
Where things are: one at the bottom of the empty one; one in the grain; one under what came down."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Granary"
W, H = 34, 34; P1 = K.P1
MOVED = {(24, 10): (22, 9), (6, 10): (9, 10), (8, 14): (22, 22)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#'); Y, X = np.mgrid[0:H, 0:W]
disc = lambda cx, cy, r: (X - cx) ** 2 + (Y - cy) ** 2 <= r * r
d.g[A((5, 5), (12, 4), (21, 4), (28, 5), (30, 8), (30, 24), (27, 26), (19, 26), (19, 31), (16, 31), (16, 26), (7, 26), (4, 23), (4, 8))] = '.'; floor = d.g == '.'
full = disc(10, 10, 4.6); empty = disc(23, 9, 3.6); half = disc(10, 20.5, 3.3); fell = A((21, 18), (25, 18), (27, 20), (27, 23), (24, 24), (20, 23), (20, 20))
d.g[30, 16:19] = '_'
h = Dyed(W, H, 57, rock('brown'), "0-33| 2", d.text(), {}, roads=[('street', 'warm')], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 2, 2 + np.minimum(far, 3)); h.ht[empty | fell] = 0; h.ht[half] = 1; h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
GR = rock('sand')['rock']['c']; ring = disc(10, 10, 5.7) & ~full; h.road(('street', 'pale'), disc(10, 10, 6) & floor)
h.raws += [q for y, x in np.argwhere(full) for q in ((0, int(x), int(y), P1('E_f0')), (1, int(x), int(y), GR))]
h.raws += [(0, int(x), int(y), GR) for y, x in np.argwhere(half & (h.ht == 1))]
h.raws += [(1, 16 + i, 30, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 31, (P1('E_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life; G = rock('sand')
h.flight(22, 13, 2, 2, 'brown'); h.flight(22, 16, 2, 2, 'brown'); h.flight(9, 24, 2, 1, 'brown')
# ---- the full one: a board to level it with, and the line he works to
P(('hb_plank', 8, 12),)
# ---- the half one
for a, b in ((8, 18),):
    for i, t in enumerate(G['big']): T(t, (a + i % 2, b + i // 2))
T(G['heap'][0], (12, 19), (8, 22)); T(G['heap'][1], (11, 18))
# ---- the one that collapsed, and what's come in since
B = rock('brown')
for a, b in ((25, 19), (20, 21)):
    for i, t in enumerate(B['big']): T(t, (a + i % 2, b + i // 2))
T(B['heap'][0], (24, 18), (26, 22), (21, 19)); T(B['heap'][1], (22, 23), (25, 21), (28, 15)); T('tg_lime', (24, 22), (25, 22), (24, 23), (23, 23)); T('nt_fern1', (24, 20), (27, 22)); T('gr_tuft1', (23, 20), (22, 21)); P(('cv_ladder', 14, 15),)
# ---- what they kept by them: scoops, jars, sacks, a lamp
P(('hb_cask', 16, 5), ('hb_boxes', 17, 5), ('cv_lamp_off', 17, 15), ('hb_barrels', 29, 11)); T('cs_shell0', (15, 6), (5, 18), (5, 19)); T('wr_sacks', (18, 8), (17, 20), (5, 21), (14, 23)); T('hb_keg', (19, 20), (5, 22)); T('hb_rope', (28, 7)); T('cv_tools', (14, 24))
T('E_rubble0', (17, 10), (15, 17), (27, 16)); T('E_rubble1', (18, 23), (5, 15), (17, 27)); T('E_rock1', (28, 25), (6, 24), (29, 9))
L('GOLETT', 10, 8, 'walks', path=[(8, 11), (12, 11)], face='down', why="levels it off.  Nobody's taken any out for a thousand years, so there's not a lot in it, but it's got to be level")
L('MUDBRAY', 10, 20, 'sleeps', face='left', why="only came in for a mouthful, and that was in the spring.  Can't get out now.  Doesn't mind")
L('SANDSHREW', 16, 17, 'walks', path=[(16, 24)], face='down', why="carrying for the winter"); L('SANDSHREW', 15, 20, 'walks', path=[(15, 13)], face='up', why="going back for more.  Nobody's told them which winter")
L('MARACTUS', 23, 21, face='up', why="wasn't planted by anybody.  Half the day's sun comes in here, and she's in the middle of it")
L('DWEBBLE', 24, 8, face='down', why="has swept the empty one, and is waiting for somebody to ask how much")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
