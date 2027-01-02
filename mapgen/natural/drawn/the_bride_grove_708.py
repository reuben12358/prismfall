"""The Bride Grove (708), drawn by Aster.  There are no jokes on this map.

WHAT IT IS.  A garden with nobody holding it, that has grown into the shape of the person who should be there.  You walk all the way round her in the dark before you know what you're walking round:
the only white thing down here is Elin, lying in blossom with her arm up toward the stair.  That's what you'd tell a friend, quietly.
THE BIG THING.  Her.  Head to the north, the skirt of the dress spreading south; the Meadow Plate is where her heart is, and that's where the Ogre stands.  The way in is at the hem, and it's shut.
WHO LIVES HERE.  Things that grow, and things that have come to sit with her.  They all face the same way.
SMALL PLACES.  The hand by the foot of the stair.  The hollow stump where the biscuits went.  The keeper's bench.  What's left of the arbour.  The ring the Ogre has worn round the heart in twelve years.
0 the grove; 3 the garden above it, that's still green."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
WAIVE = {(1, 1)}                                                                                      # where the arrival scene is kept: nobody goes there
d = Canvas(56, 52, '#'); R = lambda *p: d.area('.', *p)
# ---- the way round her
d.run('.', 5, (15, 9), (12, 13), (11, 17), (14, 22), (12, 26), (10, 31), (12, 36), (13, 40), (19, 43), (25, 42), (29, 41), (33, 43), (38, 42), (43, 38), (46, 33), (44, 27), (46, 22), (45, 16)); d.run('.', 4, (45, 15), (40, 12), (34, 10), (27, 10), (17, 10))
d.run('.', 4, (29, 42), (29, 35)); R((8, 41), (14, 41), (14, 46), (8, 45)); R((8, 30), (12, 29), (12, 34), (8, 33)); R((42, 12), (46, 14), (48, 18), (42, 18)); R((41, 21), (48, 20), (49, 26), (42, 25)); R((42, 36), (46, 36), (46, 41), (41, 41)); R((18, 40), (40, 40), (38, 46), (32, 47), (20, 46)); R((46, 27), (49, 28), (49, 32), (46, 33))
# ---- the garden above
d.area('`', (9, -1), (22, -1), (22, 6), (9, 6))
# ---- Elin.  w the white hedge of her, p the petals inside it
body = Canvas(56, 52, ' '); w = lambda *q: body.area('w', *q)
w((27, 11.5), (30, 11.5), (32, 13.3), (32, 16), (30.5, 18), (30.5, 19), (33.5, 20), (35, 21), (35, 23.5), (34, 25), (34, 27), (36, 29.5), (38, 31.5), (39.5, 34), (40, 37), (27, 37), (22, 38), (16, 39), (17, 36), (18.5, 33), (21, 30), (23, 27), (23, 25), (22, 23.5), (22, 21), (23.5, 20), (26.5, 19), (26.5, 18), (25, 16), (25, 13.3))
body.run('w', 2, (23.5, 22), (20.5, 18), (18.5, 15.5), (18.5, 13.5)); body.run('w', 2, (33.5, 22), (37.5, 25), (39.5, 28.5), (39.5, 31))
for x, y in ((16, 14), (16, 13), (17, 12), (18, 12), (19, 12), (20, 13)): body.g[y, x] = 'w'                      # the hand
q = lambda *p: body.area('p', *p)
q((24, 21.3), (33, 21.3), (33.6, 23), (32, 25), (32, 27), (34, 30), (36.5, 32.5), (38, 35), (19, 35), (20.5, 32.5), (23, 30), (25, 27), (25, 25), (23.4, 23)); q((27.5, 13), (29.5, 13), (30.7, 14), (30.7, 16), (29.5, 17), (27.5, 17), (26.3, 16), (26.3, 14)); body.g[35:39, 27:31] = 'p'
d.g[body.g != ' '] = '.'
# ---- the bloom, where it hasn't lain down
G = lambda k, *p: d.area(k, *p, on='.')
G('v', (8, 12), (13, 10.5), (12, 14), (11.5, 20), (8, 20)); G('v', (14, 23), (17, 22), (15, 27), (11, 30), (11, 27)); G('v', (7, 34), (11, 35), (12, 41), (9, 41)); G('v', (17, 39.5), (24, 39.5), (24, 42), (17, 42)); G('v', (20, 44), (30, 43.5), (36, 45), (33, 48), (20, 47))
G('v', (34, 39.5), (40, 39.5), (39, 41), (34, 41.5)); G('v', (43, 36), (47, 33), (47, 37), (44, 41), (41, 42)); G('v', (45, 19), (49, 20), (49, 26), (46, 25)); G('v', (41, 12), (45, 13), (48, 17), (45, 18), (43, 15)); G('v', (19, 8), (32, 7.5), (32, 9.4), (19, 9.4)); G('v', (46, 28), (49, 28), (49, 32), (47, 33))
COVER = d.text()
KEY = dict(v='tg_violet')
h = Sketch(56, 52, 53, rock('chalk'), "0-51| 0", COVER, KEY, wood=['sp:purp'], steps='chalk', shade='n', hedge='night', ground=K.P1('wf_n00'))
edge(h, 3, (0, 9), (5, 8), (9, 6), (20, 6), (24, 4), (30, 2), (35, -1)); edge(h, 2, (0, 11), (6, 9), (9, 7), (20, 7), (25, 5), (31, 4), (37, 2), (42, -1)); edge(h, 1, (0, 12), (7, 10), (9, 8), (21, 8), (26, 7), (33, 6), (39, 4), (45, 2), (50, -1)); h.settle()
h.flight(13, 6, 4, 3, 'chalk')
W = [K.P1(t) if isinstance(t, str) else t for t in themes.TINT['hedge_snow']]; white = body.g == 'w'
for y, x in np.argwhere(white): h.tile(W[1 if white[y, x - 1] and white[y, x + 1] else 2 if white[y, x - 1] else 0], (int(x), int(y)))
h.noplant |= ND.binary_dilation(body.g != ' ', np.ones((3, 5))); h.noplant[8:26, 31:42] = True                                      # nothing grows over her
# ---- the crystal roots of the Bride Tree, come down through the roof at her throat
for n, x, y in (('cr_clear_e', 30, 21), ('cr_clear_c', 31, 22), ('cr_clear_c', 27, 23), ('cr_green_c', 29, 24), ('cr_clear_t', 32, 21),
# ---- the garden above the wall: beds somebody still weeds, and the stair
                ('pf_signpost', 11, 4), ('nt_azalea2', 9, 1), ('nt_azalea0', 19, 0), ('nt_shrub1', 20, 5), ('pf_stonebench', 19, 5) if 0 else ('nr_col', 12, 5), ('nr_col', 17, 5),
# ---- the border stones: somebody stood here for a very long time
                ('fw_stone', 42, 13), ('fw_stone', 46, 28), ('fw_stone', 10, 42),
# ---- the biscuit hollow, swept
                ('nt_stump_big', 9, 29),
# ---- the keeper's bench, that faces her
                ('pf_stonebench', 45, 21), ('hb_keg', 47, 23), ('cv_tools', 47, 21),
# ---- the arbour.  Four pillars still up, and the walk that went through it to the hem
                ('nr_col', 26, 40), ('nr_col', 31, 40), ('nr_col', 26, 44), ('nr_colfall', 31, 45), ('nr_col', 21, 43), ('nr_colfall', 35, 43), ('nr_ruin', 16, 44), ('pf_signpost', 25, 39)): h.put(n, x, y)
h.put('cr_clear_t', 28, 21)                 # her throat.  I wanted glass roots here (4 by 3): there's no such piece, so it's the crystals
top = np.zeros((52, 56), bool); top[:8] = True; top &= h.ht >= 2
floor = h.under
def under(L):
    floor(L)
    m = h.two(h.wild & top & ~h.cl); s2 = shapes(m)
    for y, x in np.argwhere(top): L[0, y, x] = K.P1('wf_g%02d' % s2[y, x]) if m[y, x] else K.SH_GRASS[y % 2][x % 2]
    for y, x in np.argwhere(body.g == 'p'): L[0, y, x] = K.P1('salt%d' % (0 if (x * 7 + y * 11) % 9 else 3))
h.under = under
night = {(K.P1(t) if isinstance(t, str) else t): g for t, g in zip(themes.TINT['hedge_night'], (4852, 4853, 4854))}; bushes = h.brush
def brush(L, ts):
    bushes(L, ts)
    for y, x in np.argwhere(top):
        for z in (1, 2): L[z, y, x] = night.get(int(L[z, y, x]), L[z, y, x])
h.brush = brush
# ---- the wood: black, and violet only where somebody walks; above the wall it's still an ordinary garden
leaf = Canvas(56, 52, 'k'); leaf.area('v', (5, 10), (24, 7), (40, 8), (50, 11), (53, 20), (53, 34), (49, 44), (36, 50), (16, 50), (5, 46), (4, 34), (5, 22))
SORTS = dict(k=['x_tree_night', 'x_tree_night', 'sp:purp', 'x_tree_night', 'x_tree_night'], v=['sp:purp', 'x_tree_night', 'sp:purp', 'sp:purp', 'x_tree_night'], g=['sp:blossom', 'sp:teal', 'sp:pink', 'sp:blossom', 'sp:teal'])
h.deepwood(*h.woods); h.woods = None
for i, t in enumerate(h.items):
    if t[1] in h.lattice:
        x, y = min(max(t[4] + 1, 0), 55), min(max(t[5] + 1, 0), 51); k = SORTS['g' if top[y, x] else leaf.g[y, x]]; h.items[i] = (*t[:3], k[(t[4] // 3 * 2 + t[5] // 2) % 5], *t[4:])
# ---- her hair, and the wreath
for n, x, y in (('sp:blossom', 32, 10), ('sp:blossom', 34, 12), ('sp:blossom', 33, 14), ('sp:blossom', 36, 14), ('sp:blossom', 34, 16), ('sp:blossom', 37, 16), ('sp:blossom', 36, 18), ('sp:blossom', 39, 18), ('sp:blossom', 38, 20), ('sp:blossom', 41, 21)): h.tree(n, x, y)
for t, *at in ((5651, (27, 12), (29, 12), (26, 13), (30, 13), (25, 14), (31, 14)), (4941, (28, 11), (28, 12), (25, 15), (31, 15)),
               ('mn_petals', (16, 10), (18, 10), (19, 11), (15, 12), (14, 11), (13, 14), (12, 16), (14, 18), (11, 21), (13, 25), (10, 28), (12, 31), (10, 35), (13, 38), (16, 40), (20, 41), (23, 42), (27, 40), (29, 39), (30, 41), (28, 43), (33, 42), (37, 40), (41, 39), (44, 35), (45, 31), (43, 28), (44, 25), (42, 21), (46, 18), (40, 13), (36, 10), (31, 9), (25, 10), (22, 11)),
               (4939, (13, 1) if 0 else (10, 3), (10, 4)), (4940, (20, 3), (21, 3)), (5639, (21, 4), (9, 3)), (5651, (9, 4), (21, 2))): h.tile(t, *at)
for i, x in enumerate((13, 14, 15, 16)): h.tile('bl_veil%d' % (i % 2), (x, 5)); h.tile('bl_veil%d' % (1 - i % 2), (x, 6))
# the ring the Ogre has worn, round the heart, in twelve years
for x, y in ((25, 24), (24, 25), (24, 27), (25, 28), (27, 29), (30, 28), (31, 27), (31, 25)): h.tile('mn_feet', (x, y))
h.put('pf_glow', 28, 24)
# ---- who lives here.  Nobody goes inside the hem but the one who's been there all along
for who, x, y, does, path, face, why in (
    ('AUDINO', 14, 13, 'stands', (), 'right', "listens at the hand. It hasn't said what it hears"), ('CUTIEFLY', 16, 11, 'flies', ((18, 12), (20, 14), (18, 15)), 'right', 'goes from finger to finger'),
    ('COMFEY', 25, 10, 'flies', ((28, 9), (33, 10), (34, 15)), 'right', 'puts one flower a day into the wreath, and has never taken one out'), ('SHIINOTIC', 30, 10, 'sleeps', (), 'down', 'the light at her head'),
    ('TREVENANT', 42, 17, 'stands', (), 'left', "keeps the other trees from coming any closer to her"), ('LURANTIS', 43, 26, 'stands', (), 'left', "trims the white hedge, and leaves the rest. The keeper didn't teach it to"),
    ('CACTURNE', 47, 31, 'stands', (), 'left', 'came to look, a long time ago'), ('LOKIX', 45, 36, 'bolts', (), 'left', 'was never here'),
    ('SAWSBUCK', 14, 36, 'sleeps', (), 'right', 'lies facing her'), ('SAWSBUCK', 12, 38, 'sleeps', (), 'right', 'lies beside the first one'),
    ('ELDEGOSS', 11, 25, 'grazes', (), 'right', "its seeds come down like the petals do, and don't take here"), ('DOLLIV', 13, 20, 'stands', (), 'right', 'came to see if anything would grow'),
    ('GOURGEIST', 19, 42, 'stands', (), 'up', 'sings, very low, at the hem'), ('BRAMBLEGHAST', 34, 45, 'walks', ((22, 46) if 0 else (24, 43), (18, 41)), 'left', "goes round her on no wind at all"),
    ('VICTREEBEL', 40, 42, 'sleeps', (), 'up', 'shut for the night, and it has been night for some time'),
    ('FLABEBE', 19, 4, 'stands', (), 'down', "won't go down the stair"), ('FLABEBE', 12, 2, 'grazes', (), 'right', 'stays where the sun is')): h.life(who, x, y, does, path, face, why)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
