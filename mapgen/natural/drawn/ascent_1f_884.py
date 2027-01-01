"""Sovereign's Ascent, 1F (884).
1. What it is: the hole Crownhaven came out of.  Every white stone in the city was cut here, so the walls are straight and the corners are square; and then one morning they cut through into a river, and put down their
   tools, and nobody's cut anything since.
2. The one big thing: that morning.  The breach is in the back wall, the only ragged edge in the place; from there it's a trench they dug in an afternoon to save the floor, and off the end of the trench it goes over the great
   face, and that's the pit, drowned.
3. Two ways up, and they're not the same way.  West is how the stone went out: benches, planks, a sledge.  East is how the kings go up: a paved way, a broad bridge, and one stair with a landing in it.
   (Kit only, by the rule of 2026-12-31: the slate round the breach is the Dyed brush, the bridges are the bridge and planks brushes, the way up is flight and mouth.)
4. Who lives here: the ones who never heard it was over, and the one who's trying to put the mountain right.
Small places: the breach; the bay with the king in it, that they'd got as far as the shoulders of; six columns that were going on Tuesday; the ledge off the landing; the loose tread.
Heights: 1 the floor and the pit, 5 the west bench and the landing, 9 the gallery."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 46, 42; P1 = K.P1
d = Canvas(W, H, '#'); M = lambda *p: Canvas(W, H, '.').area('#', *p); box = lambda x0, y0, x1, y1: ((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
R = lambda *b: d.area('.', *box(*b)); X = lambda *b: d.area('#', *box(*b))
# ---- the gallery, and what they'd taken out of the back of it: a bay, a bay, and the one where it went wrong
R(8, 7, 35, 15); R(3, 6, 7, 12); R(10, 4, 14, 7); R(21, 4, 26, 7); R(29, 5, 33, 8)
d.area('.', (15, 9), (16, 7), (15, 5), (17, 3), (20, 3), (21, 4), (20, 6), (22, 9))
# ---- the face, the benches and the landing
R(3, 10, 36, 24); R(37, 9, 42, 20); R(35, 18, 40, 26)
# ---- the floor, south of the pit
R(4, 23, 13, 27); R(14, 23, 27, 30); R(28, 23, 38, 28); R(5, 27, 13, 33); R(9, 31, 37, 33); R(27, 28, 41, 32); R(12, 33, 15, 35)
# ---- the way in
R(17, 33, 29, 38); R(20, 38, 27, 40); R(22, 39, 24, 42)
# ---- water: out of the breach, down the trench, and the pit
d.area('~', *box(17, 4, 19, 15)); d.area('~', *box(17, 15, 19, 24)); d.area('~', *box(14, 23, 25, 29)); d.area('~', *box(4, 25, 14, 26)); d.area('~', *box(25, 25, 38, 27)); d.area('~', *box(16, 29, 22, 30))
r = lambda w, *p: d.run('_', w, *p, on='.')
r(3, (23, 42), (23, 33)); r(3, (23, 32), (32, 32)); r(5, (31, 33), (31, 28)); r(5, (31, 24), (31, 22)); r(5, (31, 19), (31, 13)); r(3, (28, 7), (34, 7)); r(3, (31, 7), (22, 7)); r(3, (23, 8), (23, 3))
COVER = d.text()
h = Dyed(W, H, 57, rock('chalk'), "0-41| 1", COVER, {}, water=('auto', 'Sea Cave', 'pf'), roads=[('street', 'pale')], steps='chalk', ground=int(rock('chalk')['rock']['c']), hedge='night', ease=False)
opened = h.c != '#'
for n, *e in ((9, (0, 10), (13, 15), (25, 9), (35, 4)), (8, (0, 11), (12, 16), (26, 10), (36, 5)), (7, (0, 12), (11, 17), (27, 11), (37, 6)), (6, (0, 13), (10, 18), (28, 12), (38, 7)), (5, (0, 19)), (4, (0, 20)), (3, (0, 21)), (2, (0, 22))): edge(h, n, *e)
# ---- stone, cut and never fetched: slabs of the same paving as the kings' road, because that's where the road came from.  They lie flat and you can walk on them.  Two went in the pit
BLOCKS = ((33, 34, 34, 34), (38, 28, 39, 29), (39, 31, 41, 32), (18, 34, 19, 34), (27, 35, 28, 36), (3, 14, 4, 15), (36, 17, 38, 17), (22, 26, 24, 27), (15, 27, 16, 28), (24, 24, 25, 24), (7, 23, 8, 23), (5, 9, 6, 9))
for x0, y0, x1, y1 in BLOCKS: h.wet[y0:y1 + 1, x0:x1 + 1] = False; h.roads.append((('street', 'pale'), h.box(x0, y0, x1, y1)))
iy, ix = ND.distance_transform_edt(~opened, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~opened, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
tall = np.full((H, W), 2); tall[:9] = 4; tall[28:] = 1
h.ht = np.where(opened, h.ht, h.ht[iy, ix] + np.minimum(far, tall)); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~opened
h.flight(7, 10, 3, 4, 'chalk'); h.flight(3, 19, 3, 4, 'chalk'); h.flight(29, 9, 5, 4, 'chalk'); h.flight(29, 19, 5, 4, 'chalk')
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    was(L)
    for y, x in np.argwhere(~opened):
        n = int(far[y, x] - tall[y, x])
        if n >= 1: L[:, y, x] = P1('L_m%d%s' % (min(3, n - 1), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0, 0
near = M((15, 0), (21, 0), (21, 1), (23, 1), (23, 2), (22, 2), (22, 4), (21, 4), (21, 5), (15, 5), (15, 3), (14, 3), (14, 2), (13, 2), (13, 1), (15, 1)) & ~opened
h.late = late; h.dyed = [(near, 'slate')]                                                             # round the breach it isn't the wall's stone any more, it's what the wall stands on
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- the breach.  Everything else in here is square
DARK = P1('L_m3a')
for x, y in ((17, 2), (18, 2), (19, 2), (16, 3), (17, 3), (18, 3), (19, 3), (20, 3)): h.raws += [(0, x, y, DARK), (1, x, y, 0), (2, x, y, 505)]
P(('x_boulder_grey', 15, 4), ('x_boulder_slate', 11, 7), ('x_boulder_grey', 15, 11)); h.tile('S_rubble0', (15, 7), (21, 8), (14, 6), (16, 10)); h.tile('S_rubble1', (16, 7), (20, 8), (21, 4), (16, 13))
# ---- the way up: steps, and the rock's own doors at the head of them
h.flight(22, 4, 3, 2, 'chalk'); [h.mouth(x, 3) for x in (22, 23, 24)]
# ---- ways over: a deck over the trench and one for the sledges, and the broad bridge the kings use
h.planks(16, 8, 20, 9); h.planks(11, 25, 13, 26)
h.bridge(29, 25, 33, 27, 'v')
P(('nr_col', 28, 23), ('nr_col', 34, 23), ('nr_col', 28, 27), ('nr_col', 34, 27))
# ---- the king they'd got as far as the shoulders of, and six columns
P(('mn_statue', 12, 4), ('cv_tools', 11, 6), ('nr_colfall', 9, 32), ('nr_colfall', 9, 33), ('nr_colfall', 12, 32), ('nr_colfall', 12, 33), ('nr_colfall', 12, 34), ('nr_colfall', 5, 33)); h.tile('S_rubble0', (10, 6), (13, 6), (12, 6))
# ---- the west side: the crane, a sledge with its block still on, tools where they were put down
P(('hb_crane', 20, 10), ('pf_sledge', 10, 23), ('fw_sled', 7, 17), ('cv_tools', 6, 14), ('pf_sledge', 9, 28), ('cv_lamp_off', 9, 6), ('cv_lamp_off', 3, 16), ('cv_lamp_off', 13, 23), ('cv_lamp_off', 5, 27))
# ---- the east side: banners and lights
P(('lm_banner', 27, 23), ('lm_banner', 35, 23), ('lm_banner', 28, 15), ('lm_banner', 34, 15), ('lm_banner', 29, 4), ('lm_banner', 33, 4), ('fw_brazier', 20, 36), ('fw_brazier', 26, 36), ('fw_brazier', 21, 5), ('fw_brazier', 25, 5), ('cv_lamp_on', 27, 29), ('cv_lamp_on', 41, 28))
h.raws += [(2, 32, 20, P1('st_grey1'))]                                                               # the one that's loose
# ---- the ledge off the landing
h.tile('cv_nest', (41, 11)); h.tile('cv_guano', (40, 10), (42, 13), (39, 16)); P(('cr_grey_e', 41, 17), ('cr_grey_t', 39, 9))
def L(*a, **k): h.life(*a, **k)
L('AGGRON', 14, 7, face='up', why="this is its mountain and it's going to put it back.  Its grandfather started")
L('ARON', 15, 8, 'walks', [(13, 8)], face='left', why="fetches a stone"); L('ARON', 15, 9, 'walks', [(13, 9)], face='left', why="fetches a smaller one")
L('CONKELDURR', 8, 31, face='right', why="counts the columns every morning.  Six"); L('TIMBURR', 15, 32, face='left', why="has hold of the other end, and is waiting for somebody to say lift"); L('TIMBURR', 15, 30, face='left', why="is waiting for him")
L('GURDURR', 7, 15, 'walks', [(5, 16)], face='left', why="carries the same beam down to the bench"); L('EXCADRILL', 4, 17, 'sleeps', face='down', why="on its break")
L('STONJOURNER', 16, 33, face='down', turns=False, why="has stood itself at the end of the row and hopes nobody counts")
L('CRUSTLE', 37, 30, face='down', why="the fourth block along"); L('DWEBBLE', 36, 30, face='right', why="has found one it likes and can't get it on")
L('MACHAMP', 33, 20, face='left', why="stands by the loose one and gives people a hand, one each, and has two over")
L('CLAYDOL', 13, 5, face='left', turns=False, why="was asked to hold the light for the carvers")
L('QUAGSIRE', 20, 26, 'swims', [(20, 28), (17, 28), (17, 26)], face='down', why="there are stairs down there, and it's been to the bottom of them"); L('WOOPER', 21, 25, 'swims', [(25, 25), (25, 23), (21, 23)], face='right', why="isn't allowed past the block")
L('NOIBAT', 41, 13, 'sleeps', face='left', why="hers"); L('NOIBAT', 38, 15, face='down', why="hers, and wants to show you")
L('CROBAT', 18, 5, 'flies', [(18, 19), (28, 25), (18, 27), (10, 22)], face='down', why="came in with the river, and goes down the fall and round and back up it all day")
if __name__ == '__main__': h.paint()
