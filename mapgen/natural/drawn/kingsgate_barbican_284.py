"""Verdance, the Kingsgate Barbican (284).
1. What it is: a yard built to hold an army until somebody could look at its papers.  It's being taken by a rosebush, and the rosebush came from inside.
2. The one big thing: the wall.  It leaves the city wall on one side of the gate, goes out round the yard like a hand round a cup, and comes back in on the other; the ditch goes round outside it.  The roses have come
   over the top at the city end, and by now the whole east side is theirs.
3. Who lives here: whoever's waiting.  Nobody's been turned away; nobody's been let in either.
4. Small places: the guardroom, with roses up to the lintel, and the guard's tents pitched across the yard from it; the clerk's table and his line of masks; the bakery wagon, whose load has come up; the
   patch the woman with the trowel has cleared, grey as the day it was laid.
What happens (story_ch10, story_ch11): you stand at 19,20, the clerk walks down column 19 to you and back; the way out is through the four squares in the arch.  So the middle's clear."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
class Overgrown(Sketch):
    """something that grew over the walls after they were built: h.grown = [(x, y, the wall's tile, tile, tile)]"""
    grown = ()
    def paint(self):
        super().paint()
        for x, y, w, a, b in self.grown: self.out[:, y, x] = w, a, b
        return self.out
d = Canvas(40, 24, '#')
# ---- the city's side of the wall, with its blossom showing over the top; the yard; the ditch
d.area('&', (20, -1), (41, -1), (41, 4), (20, 4)); d.area('.', (4, 7), (36, 7), (36, 13), (33, 15), (30, 18), (26, 20), (26, 24), (13, 24), (13, 20), (10, 18), (6, 15), (4, 13))
d.area('~', (-1, 13), (5, 13), (5, 16), (10, 16), (10, 19), (14, 19), (14, 25), (6, 25), (4, 21), (-1, 18), off=''); d.area('~', (41, 13), (35, 13), (35, 16), (30, 16), (30, 19), (26, 19), (26, 25), (33, 25), (36, 21), (41, 19), off=''); d.area('.', (10, 14), (14, 14), (14, 18), (10, 18))
# ---- the Kingsway, and the setts either side of it that were laid for wheels
d.area('_', (17, 7), (23, 7), (23, 11), (22, 14), (22, 24), (17, 24), (17, 14), (16, 11), on='.'); d.area('=', (8, 12), (12, 11), (17, 10), (17, 17), (14, 18), (10, 17), (9, 15)); d.area('=', (22, 12), (26, 12), (28, 17), (26, 19), (22, 19), on='.')
# ---- the roses
d.area('B', (26, 7), (37, 7), (37, 11), (34, 14), (30, 14), (28, 11), on='.'); d.area('p', (24, 8), (27, 8), (30, 14), (30, 17), (27, 17), (26, 14), (25, 11), on='.=')
G = lambda k, *p: d.area(k, *p, on='.'); G('"', (4, 8), (7, 8), (7, 11), (5, 13), (4, 12)); G('"', (13, 17), (16, 17), (16, 19), (13, 19))
COVER = d.text()
h = Overgrown(40, 24, 53, rock('chalk'), "0-23| 0", COVER, dict(p='tg_pink'), wood=['tr_oak'], wood2={'&': ['nt_blossom', 'tr_pink', 'nt_blossom']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
# ---- the walls: cut to length from the kingdom's own
def curtain(x0, x1, y, *ivy):
    """columns x0 to x1, the parapet on row y, the foot of it on row y + 4; ivy: columns where it's got a hold"""
    A, B = K.STAMPS['gt_wall_l']['layers'], K.STAMPS['gt_wall_l2']['layers']; n = 'kb_%d_%d' % (x0, y); pick = lambda z, r, x: (B if (x // 4 * 4) in ivy else A)[z][r][x % 4]
    K.STAMPS[n] = dict(K.STAMPS['gt_wall_l'], w=x1 - x0 + 1, layers=[[[pick(z, r, x) for x in range(x0, x1 + 1)] for r in range(5)] for z in range(3)]); h.clear(max(0, x0), y, min(39, x1), y + 4); h.put(n, x0, y)
curtain(0, 13, 3, 4, 12); curtain(26, 39, 3, 28, 32, 36)
curtain(0, 4, 11, 0); curtain(5, 9, 14); curtain(10, 13, 17, 12); curtain(26, 29, 17, 28); curtain(30, 34, 14, 32); curtain(35, 39, 11, 36)
for x, y in ((3, 10), (34, 10), (7, 13), (30, 13), (4, 2), (33, 2)): h.put('gt_tower', x, y)
h.put('gt_gate6', 14, 0); h.put('gt_gate6', 14, 18); h.raws += [(z, x, y, 505) for x in (17, 22) for y in (21, 22, 23) for z in (1,)]
def P(*t):
    for n, x, y in t: h.put(n, x, y)
# ---- the roses, a row at a time: on the ground, then up the wall they came down, then over the outer one and hanging in the ditch
WALL = K.STAMPS['gt_wall_l']['layers']; HANG = {}
def rose(y, x0, x1, star=(), wall=None):
    for x in range(x0, x1 + 1):
        q = 16 if x in star else 0; t = [5608 + q] if x == x0 else [5611 + q] if x == x1 else [5609 + q, 5610]                  # a left end, a right end, thick in between
        if wall is None: [h.tile(v, (x, y)) for v in t]
        else: r_ = y - wall; HANG[x, y] = (int(WALL[1][r_][x % 4] or WALL[2][r_][x % 4]), t[0] if len(t) > 1 else 0, t[-1])
for y, a, b, star in ((8, 26, 35, (28,)), (9, 27, 35, (33,)), (10, 28, 33, ()), (11, 28, 33, (29,)), (12, 29, 33, (32,)), (13, 30, 33, ())): rose(y, a, b, star)
for y, a, b, star in ((3, 28, 31, (29,)), (4, 27, 32, ()), (5, 27, 31, (28,)), (6, 26, 32, ()), (7, 26, 32, (31,)), (5, 36, 38, ()), (6, 36, 39, (37,)), (7, 36, 38, ())): rose(y, a, b, star, 3)
for y, a, b, star in ((17, 27, 29, ()), (18, 27, 29, (28,)), (19, 28, 29, ()), (11, 37, 39, ()), (12, 37, 39, (38,)), (13, 37, 38, ())): rose(y, a, b, star, 17 if y > 16 else 11)
h.grown = [(x, y, *v) for (x, y), v in HANG.items() if not (29 <= x <= 31 and y < 10) and not (33 <= x <= 35 and y < 8) and not (30 <= x <= 32 and y > 12)]               # not over the guardroom, nor the towers
P(('nt_azalea1', 28, 1), ('nt_azalea0', 30, 1)); P(('nt_azalea2', 37, 9))
h.tile('mn_petals', (22, 9), (21, 11), (20, 9), (24, 12), (18, 13), (20, 16), (21, 18), (26, 17), (15, 11))
for x in (17, 20): h.tree('tr_oak', x, 1)
h.tree('nt_blossom', 23, 1)
# ---- the guardroom.  There's a door in there; the guard are across the yard
P(('th_aj', 29, 3), ('wr_tent_w', 7, 8), ('wr_tent_w', 11, 7), ('wr_rack', 14, 8), ('pf_logbench', 8, 12)); h.tile('wr_firering', (10, 10)); h.tile('cv_tools', (6, 9))
# ---- the clerk's: a table, his masks on a line, and the sign that says where you are
P(('pf_signpost', 14, 14), ('mn_console', 15, 16), ('pf_p_laundry', 14, 17), ('fw_brazier', 16, 11), ('fw_brazier', 23, 11))
# ---- the bakery wagon.  It was flour
P(('pf_wagon', 11, 12)); h.put('nt_sapling', 12, 11, 60); h.put('nt_sapling', 11, 11, 60); h.tile('wr_sacks', (10, 14), (11, 14)); h.tile(4940, (10, 13), (12, 14)); h.tile(5638, (11, 15))
# ---- what she's cleared: the setts, last autumn's leaves off them, and a barrel of roses by the end of every day
h.tile('mn_leaves0', (22, 14), (24, 16)); h.tile('mn_leaves1', (24, 13), (22, 16)); h.tile('mn_leaves2', (25, 15), (23, 16)); h.tile('mn_soil', (24, 14), (23, 13)); h.tile('cv_tools', (25, 14)); P(('hb_barrel2', 25, 16)); h.tile(5639, (26, 15))
# ---- who's here
L = h.life
L('TORTERRA', 16, 13, 'stands', face='right', why='first in the queue.  Has been first in the queue long enough to have flowered')
L('MUDSDALE', 14, 12, 'stands', face='right', why='brought the wagon, and is thinking about eating it'); L('DACHSBUN', 12, 15, 'sleeps', why='the baker\'s, on what is left of the flour.  Something green has come up behind its ear')
L('GREEDENT', 9, 13, 'bolts', face='up', why='has worked out that the sacks refill themselves')
L('CHESNAUGHT', 6, 12, 'sleeps', why='on the guard; doesn\'t fit in the tent'); L('STOUTLAND', 22, 19, 'stands', face='left', why='the sergeant\'s.  Is supposed to smell for contraband and can only smell roses')
C_ = 'one of the royal clippers.  This is as far as they\'ve got'
L('PINSIR', 25, 9, 'stands', face='right', why=C_); L('PINSIR', 26, 13, 'stands', face='right', why=C_)
L('DRILBUR', 23, 15, 'stands', face='up', why='digs where she shows it.  Finds last year')
B_ = 'can\'t believe it'
L('BEAUTIFLY', 27, 10, 'flies', [(31, 12), (33, 9), (29, 8)], why=B_); L('BEAUTIFLY', 34, 6, 'flies', [(30, 4), (27, 6), (32, 8)], why=B_)
L('WATCHOG', 13, 17, 'flies', [(11, 17)], why='up and down that bit of wall, eyes front.  It is all happening behind it')
L('QUAGSIRE', 35, 19, 'swims', [(31, 22)], why='waits under the wall for the petals, and is in no hurry about it'); D_ = 'going round the ditch.  It doesn\'t go all the way round, and they have never minded'
L('DUCKLETT', 2, 17, 'swims', [(6, 20), (9, 22)], why=D_); L('DUCKLETT', 1, 18, 'swims', [(6, 21), (8, 23)], why=D_)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
