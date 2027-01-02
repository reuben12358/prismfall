"""The Clay Company (638): the hole in the foot of the red cliff, by the road, in the Leach Canyons.
What it is: a potter's pit.  Somebody important ordered a guard for his tomb, forty of them, life size, and there's a seam of good grey clay here, so they made them where they dug it and stood them where they made them.
What's happened since: he died early.  Nobody came for them.
The big thing: the ranks.  At the back they're lumps.  In the next they've got shoulders.  In the next they've got faces.  And the front rank's finished, and standing to attention.
Who's here: the front rank.  The fourth along woke up, a good while ago, and hasn't liked to mention it.  A Baltoy, who was the foreman, and goes up and down counting.  An Ekans asleep in the kiln.  A Mudbray in the clay, for no reason at all.
0 the floor, 2 the clay.
Where things are: one where the front rank's first man ought to be; one in the kiln; one up on the clay with the spades."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Clay Company"
W, H = 38, 34; P1 = K.P1
MOVED = {(5, 10): (11, 22), (9, 12): (4, 21), (13, 10): (29, 7)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
pit = A((8, 10), (26, 10), (26, 11), (32, 11), (32, 21), (29, 24), (21, 24), (21, 31), (18, 31), (18, 25), (9, 25), (8, 23)); kiln = A((3, 17), (8, 17), (8, 23), (4, 23), (3, 22)); face = A((12, 4), (20, 4), (22, 5), (33, 5), (33, 11), (26, 11), (26, 10), (12, 10))
d.g[pit | kiln | face] = '.'; floor = d.g == '.'
d.area('_', (9, 12), (29, 12), (29, 24), (9, 24), on='.'); d.area('_', (14, 5), (20, 5), (26, 6), (26, 9), (18, 9), (14, 8), on='.')
h = Dyed(W, H, 57, rock('rust'), "0-33| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='rust', shade='e', hedge='rust', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
low = pit | kiln; gap = lambda m: ND.distance_transform_cdt(~np.pad(m, 1), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, np.where(face & ~low, 2, 0), np.minimum.reduce([gap(face & ~low) + 2, gap(low), np.full((H, W), 4)])); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 30, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 31, (P1('E_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
h.flight(28, 9, 2, 2, 'rust')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life; G = rock('grey')
# ---- the back rank: lumps
for a, b in ((10, 12), (13, 12), (16, 12), (22, 12), (25, 12)):
    for i, t in enumerate(G['big']): T(t, (a + i % 2, b + i // 2))
T(G['heap'][0], (19, 13)); T(G['heap'][1], (20, 13))                                                   # one that didn't take
# ---- the next: shoulders
P(*[('mn_sheet_tall', a, 15) for a in (11, 14, 17, 20, 23, 26)])
# ---- the next: faces
P(*[('mn_bust', a, 18) for a in (11, 14, 17, 23, 26)]); T('S_rock0', (20, 19)); T('S_rubble0', (21, 19))
# ---- and the front rank
for a, w in ((14, "second man"), (17, "third man"), (20, "fourth man.  Is awake.  Has been for a good while.  Hasn't liked to mention it"), (23, "fifth man"), (26, "sixth man")): L('GOLETT', a, 22, face='left' if a == 20 else 'down', turns=a == 20, why=w)
L('BALTOY', 9, 14, 'walks', path=[(9, 20), (28, 20), (28, 14)], face='down', why="the foreman.  Goes up and down the ranks and counts them.  It always gets the same number, and it's always one short")
# ---- the kiln, and the clay, and what they dug it with
P(('dv3', 3, 16), ('hb_boxes', 29, 20), ('fw_wood', 6, 21), ('hb_tables', 29, 13), ('hb_barrel2', 31, 15)); T('cs_shell0', (30, 17), (31, 18)); T('hb_keg', (31, 19))
d_ = rock('grey'); T(d_['heap'][0], (15, 6), (23, 8)); T(d_['heap'][1], (21, 6), (17, 8)); P(('cv_cart', 24, 6), ('wr_rack', 13, 6)); T('cv_tools', (19, 7)); T('hb_rope', (27, 7))
T('E_rubble0', (9, 10), (30, 21), (20, 27)); T('E_rubble1', (30, 7), (12, 24), (19, 25)); T('E_rock1', (31, 22), (10, 24)); P(('E_stal', 31, 5),)
L('MUDBRAY', 18, 6, 'sleeps', face='right', why="up to the knees in the clay.  There's no reason.  It's clay")
L('EKANS', 7, 20, 'sleeps', face='left', why="by the kiln, which went out in the year he died.  It remembers it, or says it does")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
