"""Ebb Hollow (588): Holmsby, that was.  The idea: the river got up off its bed seven years ago and it's still up there.  The boats are on the bottom, the jetty's over nothing, and the fish are at head height.
The big thing: the bed.  It comes down the west side, goes round the village and off to the east, and there isn't a drop in it; and over it, in the same bend, the river hangs in pieces, some the size of an egg and some the size of a house.
Who's here: fish, still going downstream, in the order they were in.  A Bibarel still mending a dam.  A Slowpoke on the end of the jetty with its tail over the mud, who hasn't noticed.  Nobody else.  They all walked out.
Small places: House 9, with its washing out.  The beans, that went up their poles and off the top and into the water.  The kitchen.  The eel-weir, with the last boundary stone by it.  The cottage with the cradle, that has the best view, and its roof gone green.
What it was built of: boards and not much else, by people who lived by the river and painted their roofs the two colours it has.  House 9's is the blue.  The cradle's is the green, and there's moss on it now and you can't tell where it stops.
What nobody else has: a jetty over nothing.
2 the village, 0 the bed."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high
U = Canvas(34, 30, '2')
U.area('0', (3, -2), (9, -2), (9, 3), (10, 6), (9, 9), (9, 12), (8, 15), (9, 18), (11, 18), (11, 22), (10, 24), (12, 27), (14, 28), (20, 28), (21, 26.4), (21, 25), (23, 24), (23, 21), (28, 21), (31, 20), (36, 20), (36, 27), (32, 27), (28, 29), (24, 29), (22, 32), (8, 32), (6, 28), (4, 26), (3, 23), (3, 18), (4, 15), (4, 9), (3, 6))
hts = U.g.astype(int)
# ---- what lies on it
d = Canvas(34, 30, '.')
P = lambda k, *p: d.area(k, *p, on='.')
P('#', (-2, -2), (1, -2), (1, 8), (0, 14), (1, 20), (2, 27), (5, 32), (-2, 32)); P('#', (11, -2), (36, -2), (36, 3), (33, 4), (33, 8), (36, 12), (30, 12), (31, 8), (29, 3), (26, 5), (23, 4), (21, 5), (18, 3), (13, 4), (12, 2)); P('#', (28, 31), (32, 29), (36, 29), (36, 32), (26, 32))
Q = lambda *p: d.area('_', *p, on='.')
Q((36, 14), (36, 17), (32, 17), (29, 16.4), (26, 16.4), (25, 17), (24, 17), (24, 13), (26, 13), (26, 14.4), (30, 15), (32, 14)); Q((13, 13), (16, 13), (16, 15), (19, 15), (22, 14.4), (22, 16.4), (20, 17), (20, 21), (19, 24), (18, 25), (14, 25), (14, 24), (18, 23), (18, 18), (16, 17), (13, 17), (11, 15), (11, 13)); Q((25, 17), (27, 17), (27, 19), (25, 19))
A = lambda k, *p: d.area(k, *p, on='.')
A('l', (27, 13), (29, 10), (32, 10.6), (36, 10), (36, 13), (30, 13), (29, 14.4), (27, 14.4)); A('h', (30, 13), (36, 13), (36, 14), (30, 14)); d.g[17, 29:34] = 'h'; A('l', (11, 3), (13, 4), (17, 4), (18, 5), (15, 7), (11, 7)); A('l', (17, 6), (19, 6), (19, 10), (17, 10)); A('l', (23, 5), (27, 5), (27, 9), (25, 8), (23, 7)); A('"', (12, 17), (14, 18), (13, 22), (12, 24)); A('"', (20, 17), (24, 17), (23, 19), (21, 21), (19, 23), (20, 20))
def soft(k):                                                                                        # the edge of a stand of grass thins out: a corner that sticks out is a tuft and not a square
    g = d.g == k; q = np.pad(g, 1); n = q[:-2, 1:-1].astype(int) + q[2:, 1:-1] + q[1:-1, :-2] + q[1:-1, 2:]
    for y, x in np.argwhere(g & (n <= 2) & ~((q[:-2, 1:-1] & q[2:, 1:-1]) | (q[1:-1, :-2] & q[1:-1, 2:]))): d.g[y, x] = ','
soft('l'); soft('"')
COVER = d.text()
KEY = dict(l='tg_lime')
h = Sketch(34, 30, 60, rock('slate'), '0-29| 0', COVER, KEY, wood=['nt_tree_blue', 'nt_pine_blue'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate')
h.ht = hts; h.settle(); h.wild &= h.ht == 2; P1 = K.P1
h.flight(25, 19, 2, 2, 'slate')
# ---- the bed: mud, and the deep channel darker down the middle of it
jetty = h.box(6, 13, 11, 14); floor = (h.ht == 0) & ~jetty; DD = RC.vauto('rejuvenation', 'DirtDark', 0); ro = h.roles()
near = ND.binary_dilation(floor, np.ones((3, 3), bool)); h.raws += [(0, int(x), int(y), DD) for y, x in np.argwhere(near & (h.ht < 2) & ~jetty) if not (25 <= x <= 26 and 19 <= y <= 20)]
ch = Canvas(34, 30, '.'); ch.run('x', 3, (6, -2), (6, 5), (6.6, 10), (6, 15), (7, 20), (8, 25), (12, 29), (20, 28), (25, 25), (30, 23), (36, 23)); cm = (ch.g == 'x') & floor; cs = shapes(cm, edge=True); h.raws += [(1, int(x), int(y), P1('E_floorpatch_%02d' % cs[y, x])) for y, x in np.argwhere(cm)]
# ---- the river, where it is now: a piece of it (row by row, from where to where), and its shadow under it
shade = np.zeros((30, 34), bool); sky = np.zeros((30, 34), bool)
def drop(y0, rows, fall):
    m = np.zeros((30, 34), bool)
    for k, (a, b) in enumerate(rows): m[max(0, y0 + k), max(0, a):b + 1] = y0 + k >= 0
    s = shapes(m, edge=True); h.raws.extend((2, int(x), int(y), P1('gd_flood_%02d' % s[y, x])) for y, x in np.argwhere(m)); h.wild[m] = False; h.cleared[m] = True; sky[m] = True
    for k, (a, b) in enumerate(rows[1:-1]): y = y0 + 1 + k + fall; shade[min(29, y), max(0, a + 1):b] |= y < 30
drop(-1, [(3, 9), (3, 9), (3, 8), (4, 7)], 3); drop(20, [(4, 6), (3, 7), (3, 7), (3, 7), (4, 6)], 3); drop(6, [(20, 21), (19, 22), (19, 22), (20, 21)], 2); drop(19, [(32, 33), (31, 33), (31, 33), (31, 33), (31, 33), (32, 33)], 3); drop(3, [(28, 31), (27, 32), (27, 32), (27, 32), (28, 31)], 3); drop(26, [(12, 13), (12, 13)], 1); drop(10, [(6, 7), (6, 7)], 1)
shade &= ~sky & ~np.isin(h.ht, (1,)); q = shade & (h.ht == 0); t = shapes(q, edge=False); h.raws += [(1, int(x), int(y), P1('L_floorpatch_%02d' % t[y, x])) for y, x in np.argwhere(q)]
q = shade & (h.ht == 2); t = shapes(q, edge=False); h.raws += [(0, int(x), int(y), P1('wf_g%02d' % t[y, x])) for y, x in np.argwhere(q)]
def aloft(name, x, y):                                                                              # something that went up with it
    S = K.STAMPS[name]
    for j in range(S['h']):
        for i in range(S['w']):
            t = S['layers'][2][j][i] or S['layers'][1][j][i]
            if t: h.raws += [(1, x + i, y + j, P1('gd_flood_%02d' % shapes(sky)[y + j, x + i])), (2, x + i, y + j, int(t))]
aloft('hb_boat2', 28, 4); aloft('cv_kelp0', 5, 22); aloft('hb_glint0', 20, 7); aloft('hb_glint2', 30, 6); aloft('cv_kelp1', 5, 0); aloft('hb_glint1', 4, 21); aloft('hb_glint3', 32, 22); aloft('cv_kelp0', 21, 8); aloft('hb_buoy', 32, 21)
h.house('dp35', 14, 12); h.house('gl_flat1', 24, 12); h.house('dp30', 15, 23); h.knock = [(14, 12), (24, 12), (15, 23)]
# ---- the jetty, on its legs, over the mud
h.planks(6, 13, 11, 14, 'pier'); h.raws += [(1, x, 15, P1('pr_leg1')) for x in (6, 7, 8)]
put = lambda *q: [h.put(n, x, y) for n, x, y in q]
put(('hb_post1', 5, 12), ('hb_post1', 5, 13), ('hb_post1', 9, 11), ('hb_barrel', 11, 11),
    # what they didn't take
    ('hb_boxes2', 12, 13), ('hb_washline', 16, 14), ('hb_barrel', 27, 12), ('pf_well', 22, 15), ('pf_lantern', 28, 11), ('pf_logbench', 12, 25),
     ('fw_stone', 17, 11), ('fw_stone', 26, 16), ('fw_stone', 10, 17),
    # the beans
    ('lm_planter', 19, 12), ('nt_reed1', 18, 10), ('nt_reed1', 19, 10), ('nt_reed1', 20, 10),
    ('nt_shrub0', 17, 19),
    # on the bottom
    ('hb_boat1', 5, 7), ('hb_boat3', 27, 26), ('hb_post1', 3, 18), ('hb_post1', 8, 17), ('pf_p_net', 8, 20), ('x_boulder_slate', 8, 3), ('x_boulder_slate', 21, 28), ('cv_drift', 9, 25), ('cv_drift', 30, 27),
    ('nt_log', 24, 23), ('nt_log', 23, 24), ('nt_log', 23, 25), ('nt_log', 24, 28))
h.fence(4, 7, 19)
for n, *at in (('cv_kelp0', (5, 5), (9, 23), (18, 29), (28, 23)), ('cv_kelp1', (4, 12), (7, 27), (26, 22)), ('cv_wrack', (8, 6), (5, 17), (12, 29), (25, 26)), ('cs_shell0', (7, 4), (20, 27)), ('cs_shell1', (4, 17), (30, 24))): h.tile(n, *at)
for t, x, y in (('nt_pine_blue', 17, 2), ('nt_tree_blue', 13, 4), ('nt_tree_blue', 31, 8), ('nt_pine_blue', 28, 2), ('nt_tree_blue', 32, 28)): h.tree(t, x, y)
L = h.life
way = [(6, 4), (6, 9), (5, 17), (8, 23), (12, 28), (19, 28), (24, 24), (32, 24)]
L('GOLDEEN', 6, 6, 'flies', path=way[1:] + way[:1], face='down', why='still going downstream'); L('GOLDEEN', 7, 5, 'flies', path=[(x + 1, y - 1) for x, y in way[1:]] + [(7, 3)], face='down', why='still going downstream, second'); L('GOLDEEN', 5, 4, 'flies', path=[(x, y - 2) for x, y in way[1:]] + [(6, 2)], face='down', why='still going downstream, third, as they were')
L('MAGIKARP', 30, 15, 'flies', path=[(23, 15), (14, 15), (9, 11), (20, 5)], face='left', why='comes up the lane at head height, and minds the washing'); L('BASCULIN', 21, 14, 'flies', path=[(19, 14)], face='left', why='asleep, and drifting a bit')
L('LANTURN', 5, 23, 'flies', path=[(6, 22), (4, 21)], face='right', why='keeps a light on over the weir'); L('FINNEON', 29, 5, 'flies', path=[(31, 6), (30, 4), (28, 6)], face='right', why='round and round the boat'); L('FINNEON', 21, 8, 'flies', path=[(20, 7)], face='left', why='in among the beans')
L('SLOWPOKE', 6, 13, 'sleeps', face='left', turns=False, why='tail over the end of the jetty, waiting for a bite.  It\'s been seven years')
L('BIBAREL', 25, 25, 'stands', face='left', why='mending the dam'); L('BIDOOF', 26, 22, 'stands', face='left', why='passing the logs'); L('BARBOACH', 14, 29, 'sleeps', face='left', why='where the last of the wet was')
L('DUCKLETT', 7, 26, 'grazes', face='right', why='paddling'); L('DUCKLETT', 9, 27, 'grazes', face='right', why='paddling too'); L('LOTAD', 28, 24, 'sleeps', face='down', why='sitting where the top of the water would be, if you stood on something')
L('POLIWAG', 7, 25, 'stands', face='up', why='under the drip, where the mud still shines')
L('WINGULL', 13, 9, 'flies', path=[(18, 6), (25, 9), (12, 17)], face='right', why='has never had it so easy')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
