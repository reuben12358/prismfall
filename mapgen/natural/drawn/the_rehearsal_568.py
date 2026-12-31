"""The Rehearsal (568).  The idea: something saw a wagon go over here once and liked it, and it's been practising ever since.  It can't get it right because it doesn't know how it ended.
The big thing: the takes.  There's the crash at the bend, and then there it is again: the same tree, the same wagon, the same sacks, five squares on and five squares down; and again; and again, each one older than the last, till the
first of them is a bare tree and a bit of canvas a long way out in the sea.
What's pink isn't there.  The wood's blue where nobody's touched it, purple nearer in, and pink round the bend.
Who's here: things in threes.  Three Wingull, the same distance apart, looking the same way, and one of them is a Wingull.
Small places: the bank round the bend, worn bare in the shape of an audience, with logs put out in rows.  Backstage, behind the frozen wind: six barrels, a row of identical saplings, a spare wagon.  The village the sea took, that has nothing
to do with any of it.
0 everywhere, and the hill round the bend up to 4."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high: the hill that curls round the bend, two lines of it and then wood; and the rock behind the salt
U = Canvas(34, 26, '0')
e = lambda k, *p: U.area(k, *p)
e('1', (-2, -2), (14, -2), (14, 3), (12, 4), (9, 4), (7, 5), (6, 5), (6, 7), (5, 8), (5, 11), (6, 13), (4, 15), (4, 16), (1, 17), (-2, 17)); e('2', (-2, -2), (13, -2), (13, 2), (11, 3), (8, 3), (6, 4), (5, 4), (5, 6), (4, 7), (4, 12), (5, 13), (3, 14), (2, 16), (-2, 16))
e('1', (18, -2), (36, -2), (36, 19), (33, 18), (32, 15), (33, 13), (33, 8), (31, 6), (31, 4), (28, 3), (28, 2), (22, 2), (20, 1), (18, 1)); e('2', (20, -2), (36, -2), (36, 7), (33, 6), (32, 3), (29, 2), (28, 1), (21, 1)); e('3', (22, -2), (36, -2), (36, 5), (34, 4), (33, 2), (30, 1), (29, 0), (22, 0))
hts = U.g.astype(int)
# ---- what lies on it
d = Canvas(34, 26, '.')
d.area('s', (-2, 18), (4, 18), (6, 19), (9, 17), (12, 18), (15, 17), (18, 16), (20, 15), (22, 15), (28, 15), (30, 17), (32, 19), (36, 18), (36, 28), (-2, 28))
d.area('~', (-2, 20), (2, 21), (3, 20), (6, 20), (8, 19), (11, 20), (13, 20), (15, 18.6), (18, 19), (20, 17), (22, 16), (28, 16), (29, 18), (31, 20), (36, 21), (36, 28), (-2, 28))
P = lambda k, *p: d.area(k, *p, on='.')
P('#', (-2, -2), (7, -2), (6, 1), (4, 3), (3, 6), (2, 9), (2, 12), (0, 15), (-2, 16)); P('&', (6, -2), (15, -2), (15, 1), (13, 2), (10, 2), (8, 3), (5, 4), (4, 6), (4, 11), (2, 13), (2, 8), (3, 4)); P('#', (18, -2), (22, -2), (21, 1), (18, 1))
Q = lambda *p: d.area('_', *p, on='.')
Q((15, -2), (18, -2), (18, 2), (17, 5), (16, 8), (15, 11), (14, 13), (12, 14), (10, 15.4), (8.4, 15.4), (8, 14), (10, 12.6), (12, 11), (13, 8), (15, 5))   # the road, down to the bend and on to where the village was
Q((3, 17), (6, 16), (7, 17), (6, 18.4), (3, 18.4)); Q((13.6, 16), (17, 16), (19, 14), (20, 14), (19, 17), (16, 18)); Q((17, 8), (18, 8), (18, 11), (17, 11))                                                                # and a bit of the same bend, again
Q((6, 7), (9, 7), (10, 9), (10, 12), (8, 12), (7, 10), (6, 10))                                                                                                         # where they stand to watch
A = lambda k, *p: d.area(k, *p, on='.')
A('p', (9, 3.6), (14, 3), (15, 5), (14, 7), (13, 9), (10, 8), (8.6, 6)); A('p', (5, 11), (7, 12), (8, 14), (7, 16), (5, 16), (6, 14)); A('v', (17, 6), (19, 5), (20, 7), (20, 10), (21, 12), (20, 14), (18, 13), (18, 9)); A('v', (-1, 17), (2, 16), (5, 17), (5, 18), (-1, 18.6)); A('p', (10, 15.6), (12, 14.4), (15, 14.4), (15, 17), (12, 18), (8, 18), (8, 16.6))
def soft(k):                                                                                        # the edge of a stand of grass thins out: a corner that sticks out is a tuft and not a square
    g = d.g == k; q = np.pad(g, 1); n = q[:-2, 1:-1].astype(int) + q[2:, 1:-1] + q[1:-1, :-2] + q[1:-1, 2:]; out = [(int(x), int(y)) for y, x in np.argwhere(g & (n <= 2) & ~((q[:-2, 1:-1] & q[2:, 1:-1]) | (q[1:-1, :-2] & q[1:-1, 2:])))]
    for x, y in out: d.g[y, x] = ','
soft('p'); soft('v')
COVER = d.text()
KEY = dict(p='tg_pink', v='tg_violet', l='tg_lime')
h = Sketch(34, 26, 56, rock('slate'), '0-25| 0', COVER, KEY, wood=['nt_tree_blue', 'nt_pine_blue'], wood2={'&': ['nt_tree_purp']}, water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate', sand='Sand shore')
h.ht = hts; h.settle(); h.wet &= h.ht == 0; h.rocky |= h.box(20, 0, 33, 25) & (h.ht > 0); P1 = K.P1
h.planks(3, 20, 5, 25, 'pier')
# ---- the pan: pink salt, grey where it's crusted at the rim
pan = Canvas(34, 26, '.'); pan.area('x', (20, 2), (28, 2), (31, 4), (31, 7), (33, 8), (33, 14), (32, 16), (20, 16), (20, 14), (21, 12), (19, 11), (18, 9), (20, 7), (19, 5), (21, 4)); pm = (pan.g == 'x') & (h.ht == 0); ps = shapes(pm, edge=False)
core = Canvas(34, 26, '.'); core.area('x', (22, 3), (27, 3), (30, 5), (30, 7), (32, 9), (31, 12), (32, 14), (30, 15), (27, 14), (24, 15), (22, 14), (22, 12), (20, 10), (22, 8), (21, 6)); cm = (core.g == 'x') & pm
h.raws += [(1, int(x), int(y), P1('S_floorpatch_%02d' % ps[y, x])) for y, x in np.argwhere(pm & ~cm)] + [(0, int(x), int(y), P1('salt%d' % ((x * 3 + y * 5) % 4))) for y, x in np.argwhere(cm)]
# ---- the takes: one tree, one wagon, two sacks and a crystal, the same every time
W_ = K.STAMPS['pf_wagon']; K.STAMPS['rh_canvas'] = dict(w=3, h=1, layers=[[r for r in l[0:1]] for l in W_['layers']])
def take(x, y, tree, wagon): h.tree(tree, x, y - 2); h.put(wagon, x, y)
take(10, 8, 'nt_blossom', 'pf_wagon'); take(15, 13, 'nt_blossom', 'pf_wagon'); take(20, 18, 'x_dead_ash', 'pf_wagon'); take(25, 23, 'x_dead_bone', 'rh_canvas')
h.tile('wr_sacks', (10, 10), (12, 10), (15, 15), (17, 15), (20, 20)); h.tile('cr_pink_c', (9, 6), (14, 11), (19, 16), (24, 21))
for n, *at in (('wr_rut0', (13, 11), (12, 13), (18, 16), (16, 6)), ('wr_rut1', (12, 14), (17, 16), (16, 3)), ('bl_veil0', (15, 1), (17, 2)), ('bl_veil1', (16, 1), (15, 2))): h.tile(n, *at)
put = lambda *q: [h.put(n, x, y) for n, x, y in q]
C = K.STAMPS['th_an']; K.STAMPS['rh_cot'] = dict(w=7, h=4, layers=[l[0:4] for l in C['layers']]); C = K.STAMPS['gl_flat2']; K.STAMPS['rh_lit'] = dict(w=7, h=4, layers=[l[0:4] for l in C['layers']])
put(('pf_signpost', 19, 3),
    # the audience's logs, in rows
    ('nt_log', 6, 11), ('nt_log', 6, 6), ('pf_logbench', 8, 12),
    # the village the sea took: up to the sills, and a row of pilings where the street was
    ('rh_cot', 7, 22), ('rh_lit', 16, 22), ('hb_post1', 1, 21), ('hb_post1', 1, 23), ('hb_post1', 7, 20), ('hb_post1', 14, 21), ('hb_buoy2', 30, 22),
    # backstage: six of the same barrel, four of the same sapling, a spare wagon
    ('hb_barrel', 27, 5), ('hb_barrel', 28, 5), ('hb_barrel', 29, 5), ('hb_barrel', 27, 7), ('hb_barrel', 28, 7), ('hb_barrel', 29, 7), ('pf_wagon', 28, 11), ('nt_sapling', 28, 14), ('nt_sapling', 30, 14), ('nt_sapling', 32, 14),
    ('hb_salt1', 21, 7), ('hb_salt0', 20, 12), ('hb_salt2', 24, 4), ('cr_pink_t', 24, 11), ('cr_pink_e', 25, 12))
for t, x, y in (('nt_tree_pink', 5, 14), ('nt_tree_purp', 0, 10), ('nt_tree_pink', 8, -1), ('nt_tree_purp', 18, 1)): h.tree(t, x, y)
L = h.life
for x in (7, 10, 13): L('WINGULL', x, 18, 'stands', face='left', turns=False, why='three of them, the same distance apart, looking the same way.  One of them is a Wingull')
L('KRABBY', 30, 17, 'walks', path=[(32, 17)], face='right', why='going up and down'); L('KRABBY', 30, 18, 'walks', path=[(32, 18)], face='right', why='going up and down, exactly the same')
L('MIMEJR', 6, 8, 'stands', face='right', why='in the audience.  Has learnt when to gasp'); L('PSYDUCK', 9, 14, 'stands', face='right', why='has seen it every night for years and still doesn\'t follow it')
L('NATU', 6, 9, 'stands', face='right', turns=False, why='knows how it ends'); L('NATU', 7, 7, 'stands', face='right', turns=False, why='knows how it began')
L('SLOWPOKE', 1, 19, 'sleeps', face='right', why='pink, and it\'s only a coincidence')
L('DWEBBLE', 14, 16, 'stands', face='up', why='choosing a sack'); L('BUNEARY', 19, 8, 'bolts', face='left', why='real, and doesn\'t like it here')
L('TANDEMAUS', 28, 9, 'stands', face='left', why='backstage, among the six barrels.  Two of the same thing, so it feels at home')
L('FINNEON', 23, 20, 'swims', path=[(23, 22), (28, 22), (28, 20)], face='right', why='lives in the oldest wagon'); L('PELIPPER', 12, 21, 'flies', path=[(18, 21), (15, 19)], face='right', why='has the roofs to itself')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
