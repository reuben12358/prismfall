"""Tessa's Woodland Shrine (529), drawn by Aster.

WHAT IT IS.  Somewhere to be quiet.  A spring comes up out of the ground in the middle of the wood and makes a pool you can see to the bottom of, and across it, up two steps, there's a stone so old
that the moss is holding it together.  You see everything from the way in.  To get there you have to go round, and there are only two ways round.  That's what you'd tell a friend who had to sneak.
THE BIG THING.  The pool.  It's exactly in the way.
WHO LIVES HERE.  Whatever wants looking after.  Mothim and Comfey have the garden; Oddish have been planted in it.  Bibarel is damming the brook where it leaves.
SMALL PLACES.  The herb beds by the stone.  The two hiding places, one each side, that everybody who's ever played here knows.  The stepping stones.  The dam.  And the marks of three feet, twice, in
the grass in front of the stone, where somebody has stood something heavy.
0 round the pool; 2 the shrine."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(36, 30, '#'); R = lambda *p: d.area('.', *p)
# ---- the way in, and round
R((16, 21), (20, 21), (20, 30), (16, 30)); R((7, 20), (13, 21), (18, 22), (24, 22), (27, 19), (29, 20), (28, 23), (22, 25), (13, 25), (8, 24))
R((7, 13), (10, 13), (10, 17), (11, 20), (10, 23), (7, 23)); R((3, 18), (8, 18), (8, 20.5), (4, 20.5)); R((25, 13), (29, 12), (29, 23), (27, 25), (24, 25), (25, 20)); R((22, 9), (26, 9), (26, 12), (22, 12)); R((28, 15.5), (32, 16), (33, 18), (33, 20), (29, 20.5), (28, 18.5)); d.g[18:21, 29:33] = '.'; R((9, 13), (13, 13), (13, 17), (9, 17)); R((23, 14), (28, 13), (28, 16), (23, 17))
# ---- the shrine
R((11, 5), (15, 3), (21, 3), (25, 6), (26, 9), (26, 13), (10, 13), (9, 9))
# ---- the pool, and the brook that leaves it
d.area('~', (14, 16), (18, 15), (21, 16), (22.5, 18), (22, 20), (19, 21.5), (15, 21), (13, 19)); d.run('~', 2, (21, 20), (24, 21), (24, 25), (26, 27), (27, 31))
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (10, 15), (13, 15), (13, 21), (11, 21)); G('"', (12, 23), (16, 23), (16, 26), (11, 25)); G('"', (20, 23), (23, 23), (22, 26), (20, 26)); G('"', (22, 14), (26, 14), (25, 18), (23, 18)); G('"', (3, 17), (6, 18), (5, 21), (3, 20)); G('"', (30, 15), (33, 16), (33, 19), (31, 18)); G('"', (9, 8), (12, 9), (13, 12), (10, 13)); G('"', (21, 3), (25, 5), (26, 8), (24, 8), (22, 5)); G('"', (28, 19), (30, 20), (28, 23), (27, 22))
COVER = d.text()
KEY = {}
h = Sketch(36, 30, 53, rock('moss'), "0-29| 0", COVER, KEY, wood=['sp:lime'], steps='moss', water=('auto', 'Still water', 'rejuvenation'))
edge(h, 2, (0, 7), (3, 9), (7, 10), (10, 13), (27, 10), (31, 8), (34, 6)); edge(h, 1, (0, 9), (3, 11), (6, 11), (10, 14), (27, 11), (32, 10), (34, 7)); mass(h, 2, 1, (13, -2), (23, -2), (23, 2), (21, 4), (17, 5), (14, 3)); mass(h, 3, 1, (14, -2), (22, -2), (21, 2), (17, 3), (15, 2)); h.settle()       # and a knob of the hill behind the stone
h.flight(11, 13, 2, 2, 'moss'); h.flight(23, 13, 2, 2, 'moss')
for n, x, y in (
# ---- the stone, and the one behind it that holds up the hill
                ('x_boulder_moss', 17, 5), ('x_boulder_moss', 21, 4), ('x_boulder_moss', 13, 3), ('ak_fern', 12, 5), ('ak_fern', 22, 5),
# ---- the old ring round it, what's left
                ('x_boulder_moss', 24, 8), ('x_boulder_moss', 10, 10),
# ---- the garden: beds, a bench to do it from, the water to do it with
                ('pf_logbench', 10, 8), ('hb_barrel2', 11, 6), ('nt_shrub1', 12, 9),
# ---- the pool and the dam
                ('nt_reed1', 13, 17), ('nt_reed1', 21, 16), ('nt_reed1', 15, 20), ('nt_lily', 15, 17), ('nt_lily', 19, 19), ('x_boulder_moss', 21, 14), ('nt_birch_h', 22, 22), ('nt_birch_h2', 22, 21), ('nt_reed1', 25, 26), ('nt_stump', 26, 23) if 0 else ('nt_log', 26, 24),
# ---- the two places to hide: ferns on one side, whatever's stacked in the thicket on the other
                ('ak_fern', 6, 16), ('ak_fern', 4, 21), ('hb_boxes2', 30, 16), ('ak_fern', 29, 21), ('gw_cocoons', 32, 15), ('gw_cocoons', 3, 17)): h.put(n, x, y)
for x, y in ((23, 24), (24, 24)): h.tile('pf_stepstone%d' % (x % 2), (x, y))
for x, y in ((18, 5), (17, 17), (11, 7), (18, 23)): h.put('pf_glow', x, y)
for t, *at in ((4939, (13, 6), (14, 6), (15, 6)), (4941, (13, 7), (14, 7), (15, 7), (16, 8), (19, 7)), (5658, (13, 8) if 0 else (12, 8), (12, 7)), (4940, (15, 5), (14, 5)), ('nt_fern0', (22, 7), (12, 12), (11, 15), (13, 22), (19, 24), (16, 22), (28, 13), (30, 18), (4, 18), (10, 22), (25, 18), (17, 26), (26, 20)), ('nt_fern1', (23, 12), (9, 16), (16, 25), (5, 20), (28, 21), (32, 18)),
# three feet, twice
               ('gr_worn00', (13, 9), (15, 9), (14, 7) if 0 else (14, 10), (20, 9) if 0 else (22, 9), (21, 10)), ('mn_feet', (16, 10), (18, 10), (19, 11), (20, 11), (22, 11)), (5639, (24, 19), (28, 14))): h.tile(t, *at)
for n, x, y in (('sp:lime', 12, 18), ('nt_lime2', 13, 24)): h.tree(n, x, y)
# ---- who lives here
for who, x, y, does, path, face, why in (
    ('MOTHIM', 16, 5, 'flies', ((21, 6), (23, 9), (14, 11)), 'right', 'tends the stone. There has always been a Mothim that does'), ('COMFEY', 12, 10, 'flies', ((15, 8), (12, 6)), 'up', 'tends the beds'),
    ('ODDISH', 13, 8, 'sleeps', (), 'down', "planted. Nobody weeds them"), ('ODDISH', 16, 9, 'sleeps', (), 'down', 'planted'), ('ODDISH', 13, 11, 'stands', (), 'right', 'has got itself up in the daytime and is regretting it'),
    ('POLIWAG', 17, 18, 'swims', ((20, 19), (16, 20), (15, 19)), 'right', 'goes round and round, clockwise, the way it does on its own front'), ('LOTAD', 18, 16, 'swims', ((19, 17),), 'left', 'holds still and hopes to be stood on'),
    ('MARILL', 14, 22, 'stands', (), 'up', 'listens to the pool'), ('AZURILL', 12, 22, 'stands', (), 'up', "can't hear anything"),
    ('BIDOOF', 26, 22, 'walks', ((28, 23) if 0 else (28, 22), (28, 20)), 'left', 'fetches for the dam'), ('BIDOOF', 26, 23, 'stands', (), 'left', 'is asked its opinion of the dam, from time to time'),
    ('FOONGUS', 31, 19, 'stands', (), 'down', "is a thing somebody dropped by the crate. It's very good at it"), ('NINCADA', 5, 19, 'sleeps', (), 'right', "has the other hiding place, and thought it was alone"),
    ('CATERPIE', 28, 15, 'grazes', (), 'left', 'has found the good leaf'), ('SHROOMISH', 17, 24, 'stands', (), 'right', 'sits by the path in'), ('SHROOMISH', 19, 25, 'stands', (), 'left', 'sits on the other side of it')): h.life(who, x, y, does, path, face, why)
# ---- first light: pale leaves round the water, ordinary ones further off
leaf = Canvas(36, 30, 'o'); leaf.area('l', (4, 4), (12, 1), (24, 1), (32, 6), (34, 16), (32, 24), (22, 27), (12, 27), (4, 24), (1, 14))
SORTS = dict(o=['sp:olive', 'sp:sh0', 'sp:olive', 'sp:lime', 'sp:sh0'], l=['sp:lime', 'sp:lime', 'sp:olive', 'sp:lime', 'sp:lime'])
h.deepwood(*h.woods); h.woods = None
for i, t in enumerate(h.items):
    if t[1] in h.lattice: k = SORTS[leaf.g[min(max(t[5] + 1, 0), 29), min(max(t[4] + 1, 0), 35)]]; h.items[i] = (*t[:3], k[(t[4] // 3 * 2 + t[5] // 2) % 5], *t[4:])
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
