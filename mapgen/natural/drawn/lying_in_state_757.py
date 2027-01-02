"""Lying in State (757): the hole in the yellow grass beside the road, in Spinefall Gorge.
What it is: a tomb, cut for somebody who mattered.  A hall, four pillars, steps, a slab at the top with a lamp each side.  The masons got as far as the back wall and were told to stop.  He'd been buried somewhere nicer.
What's happened since: an Ursaring came in out of the cold, looked the place over, and lay down on the slab.
The big thing: him.  Flat on his back, paws folded, till spring, with the lamps lit.
Who's here: him.  Two Sandslash who've taken to standing either side of the steps.  A Gogoat, who bows.  Everybody else in the gorge, who've got the idea from somewhere that you bring something.  A Lycanroc who thinks they've all gone mad,
and has brought something just in case.
0 the hall, 2 where the slab is.
Where things are: on the steps, in front of him, where you'd put them."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Lying in State"
W, H = 30, 26; P1 = K.P1
MOVED = {(21, 7): (14, 11), (8, 9): (16, 11), (23, 11): (15, 10)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#'); box = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
dais = box(10, 4, 19, 9); hall = box(7, 10, 22, 18); way = box(14, 19, 16, 22); rough = A((19, 4), (23, 3), (26, 5), (26, 9), (24, 10), (20, 10)) | A((4, 12), (7, 11), (7, 16), (5, 16))
d.g[dais | hall | way | rough] = '.'; floor = d.g == '.'
d.area('_', (10, 4), (20, 4), (20, 10), (10, 10)); d.area('_', (7, 10), (23, 10), (23, 19), (17, 19), (17, 23), (14, 23), (14, 19), (7, 19))
h = Dyed(W, H, 57, rock('sand'), "0-25| 0", d.text(), {}, roads=[('street', 'warm')], steps='sand', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
up = dais | A((19, 4), (23, 3), (26, 5), (26, 9), (24, 10), (20, 10)); low = floor & ~up; gap = lambda m: ND.distance_transform_cdt(~np.pad(m, 1), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, np.where(up, 2, 0), np.minimum.reduce([gap(up) + 2, gap(low), np.full((H, W), 4)])); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(z, x, 23, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
paved = h.roads[0][1].copy(); h.flight(12, 8, 6, 2, 'sand'); h.roads[0] = (h.roads[0][0], paved)
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the slab, and what they cut to go round it
P(('mn_sheet_table', 14, 5), ('fw_brazier', 12, 5), ('fw_brazier', 17, 5), ('mn_statue', 10, 4), ('mn_statue', 19, 4))
P(('pillar_clay', 8, 10), ('pillar_clay', 20, 10), ('pillar_clay', 8, 15), ('pillar_clay', 20, 15))
# ---- what's been brought: flowers, mostly, and a pot of something
T(5639, (13, 7), (16, 7), (12, 10), (17, 10)); T(4941, (14, 7), (13, 10), (18, 10)); T(5638, (15, 7), (11, 11)); T('mn_orchid', (13, 6)); T('hb_keg', (16, 6)); T('cs_shell0', (11, 6)); T('wr_sacks', (18, 6))
# ---- where the masons stopped, half way through a wall, and put their things down
G = rock('sand')
for a, b in ((23, 4),):
    for i, t in enumerate(G['big']): T(t, (a + i % 2, b + i // 2))
T(G['heap'][0], (25, 6), (5, 13)); T(G['heap'][1], (22, 7), (6, 15)); T('cv_tools', (21, 5)); T('hb_rope', (24, 7)); P(('mn_sheet_tall', 22, 4), ('mn_sheet_tall', 5, 11), ('mn_bust', 20, 5))
T('E_rubble0', (21, 7), (23, 8), (5, 15)); T('E_rubble1', (24, 5), (6, 12)); T('S_rubble0', (19, 17), (10, 12)); T('S_rubble1', (14, 20), (16, 16))
L('URSARING', 14, 6, 'flies', [(14, 6)], face='down', turns=False, why="asleep till spring.  Picked the slab because it was flat")
L('SANDSLASH', 11, 10, face='down', turns=False, why="on the left of the steps.  Nobody asked it to"); L('SANDSLASH', 18, 11, face='down', turns=False, why="on the right of the steps.  Saw the other one doing it")
L('GOGOAT', 14, 13, face='up', why="bowing.  It's about to do the other knee")
L('MUDSDALE', 12, 15, face='up', why="next, and it's brought something, and it can't remember which pocket")
L('LYCANROC', 18, 15, face='left', why="knows that's only the bear from up the gorge.  Has brought something all the same, to be on the safe side")
L('HIPPOWDON', 12, 17, 'sleeps', face='right', why="thought it was that kind of a room")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
