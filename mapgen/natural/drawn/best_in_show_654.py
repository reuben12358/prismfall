"""Best in Show (654): the mouth in the brown heap, in the bottom of the Miasma Caverns.
What it is: a show ring.  They have it every year, in here, because nobody else would let them a hall.  It's for the worst smell.
What's happened since: it's been a very good year.
The big thing: the ring.  A blue carpet, a rail round it, four red mats and a champion on each; and facing them, the judges' table, with five chairs at it and one judge.
Who's here: a Skuntank, who won last year and knows it.  A Garbodor, who doesn't see what all the fuss is, she's just come as she is.  A Gloom, first time, very nervous, which helps.  A Muk, who's come from under something.  One judge, a Pawmo,
going a funny colour.  The other four are laid out in a row by the door, where there's a draught, next to somebody who was helping to carry them.  And by the bench, two Trubbish, come to cheer for their mums.
0 all of it.
Where things are: the candy's first prize; the scale's second; the stone's under the judges' table, where somebody was holding on to it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Best in Show"
W, H = 38, 30; P1 = K.P1
MOVED = {(7, 9): (32, 13), (29, 9): (31, 13), (10, 12): (25, 8)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 11), (4, 8), (10, 7), (13, 4), (26, 4), (28, 6), (33, 7), (35, 10), (35, 18), (32, 21), (27, 22), (22, 23), (21, 25), (21, 27), (18, 27), (18, 24), (14, 23), (6, 22), (3, 19))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (2, 7), (9, 7), (9, 14), (7, 17), (2, 17), on='.')                                          # the heap's come in on that side
X0, X1, Y0, Y1 = 11, 29, 9, 16                                                                          # the carpet
MATS = (14, 18, 22, 26)                                                                                 # and the four mats
edge_ = lambda x, y, a, b, c, e: ('n' if y == c else 's' if y == e else '') + ('w' if x == a else 'e' if x == b else '') or 'c'
class Ring(Sketch):
    """a floor with a carpet laid on it, and mats on the carpet"""
    def late(self, L):
        for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
        for y in range(Y0, Y1 + 1):
            for x in range(X0, X1 + 1): L[0, y, x] = P1('mn_rugB_' + edge_(x, y, X0, X1, Y0, Y1))
        for m in MATS:
            for y in (11, 12, 13):
                for x in (m - 1, m, m + 1): L[0, y, x] = P1('mn_rugR_' + edge_(x, y, m - 1, m + 1, 11, 13))
        for y in (19, 20, 21):
            for x in range(8, 16): L[0, y, x] = P1('mn_rugG_' + edge_(x, y, 8, 15, 19, 21))
        super().late(L)
h = Ring(W, H, 57, rock('basalt'), "0-29| 0", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='basalt', shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 26, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the rail: along the front, with the way in left open, and down the sides
T('rw_rail_w', (11, 17), (24, 17)); T('rw_rail_m', *[(x, 17) for x in range(12, 16)], *[(x, 17) for x in range(25, 29)]); T('rw_rail_e', (16, 17), (29, 17))
# ---- the judges' table.  Five chairs
for x in range(13, 27): h.raws += [(1, x, 6, P1('mn_dt_' + ('nw' if x == 13 else 'ne' if x == 26 else 'n'))), (1, x, 7, P1('mn_dt_' + ('sw' if x == 13 else 'se' if x == 26 else 's')))]
T('mn_dch_down', (14, 5), (17, 5), (20, 5), (23, 5)); T('mn_dch_left', (26, 4)); h.raws += [(2, x, 6, P1('mn_dt_plate')) for x in (14, 17, 23, 25)] + [(2, 20, 6, P1('mn_orchid'))]
# ---- the stand: first, second, third
for x, y0 in ((32, 9), (31, 10), (33, 11)): h.raws += [(1, x, y0, P1('qy_lipm0')), (2, x, y0, 505)] + [(1, x, y, P1('qy_f1m0')) for y in range(y0 + 1, 13)]
P(('lm_banner', 14, 2), ('lm_banner_w', 25, 2), ('wr_tally', 29, 19), ('pf_logbench', 23, 20), ('pf_logbench', 25, 20), ('hb_barrel2', 27, 7)); T('mn_plinth', (30, 13)); T('mn_trunk', (30, 11)); T('mn_hatboxes', (30, 7))
# ---- the heap, where it's come through
P(('nt_stump_big', 3, 7), ('nt_log', 6, 13)); B = rock('brown')
for a, b in ((7, 8), (3, 12), (5, 16)):
    for i, t in enumerate(B['big']): T(t, (a + i % 2, b + i // 2))
T(B['heap'][0], (6, 11), (8, 11), (4, 15)); T(B['heap'][1], (9, 8), (7, 15), (3, 16)); T('lm_junk1', (8, 13)); T('lm_junk2', (5, 14)); T('hb_keg', (9, 15)); T('cv_shelf', (6, 9), (8, 16)); T('cv_fung0', (4, 18), (9, 12)); P(('L_stal', 34, 15), ('L_stal', 11, 5)); T('L_rubble0', (20, 19), (30, 16), (17, 23)); T('L_rubble1', (33, 17), (22, 22), (28, 6)); T('L_rock0', (33, 19)); P(('cr_purple_e', 34, 10), ('cr_teal_e', 28, 20)); T('cr_purple_c', (34, 13)); T('cr_teal_c', (6, 21))
L('SKUNTANK', 14, 12, face='right', turns=False, why="won it last year, and the year before, and has got the walk")
L('GARBODOR', 18, 12, face='down', turns=False, why="doesn't see what the fuss is.  Has just come as she is")
L('GLOOM', 22, 12, face='down', turns=False, why="first time.  Very nervous, and it helps")
L('MUK', 26, 12, face='left', turns=False, why="came from under something, and would like to get back")
L('PAWMO', 20, 5, 'flies', [(20, 5)], face='down', turns=False, why="the judge.  Is down to one nostril")
L('EKANS', 9, 20, 'sleeps', face='right', why="judge.  Got as far as the second mat"); L('TOXEL', 10, 20, 'sleeps', face='down', why="judge.  Said he'd be fine"); L('SALANDIT', 11, 20, 'sleeps', face='up', why="judge.  Put his hand up, and went over")
L('ARIADOS', 13, 20, 'sleeps', face='down', why="judge.  Took four of them to carry"); L('PAWMI', 14, 20, 'sleeps', face='down', why="wasn't a judge.  Was helping to carry the judges")
L('TRUBBISH', 23, 19, face='up', why="has come to cheer for his mum"); L('TRUBBISH', 25, 19, face='up', why="has come to cheer for his mum too.  Different mum")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
