"""The Shardfall Isles (905).

One sentence: something came down in the middle of an island and broke it like a plate, and light still goes in at the middle white and comes out to sea down the cracks in five colours.
The big thing: the cracks.  It was one island, and it's drawn as one and then broken, so both sides of every crack fit.  Orange, yellow, green, blue, violet, in order, round from the ferry.
Every piece has gone its own way since.  North: bare, and struck by lightning so often it has grown antennae.  West: flowers.  East: a wood nobody has ever cut.  South-east: that one's sinking.  South-west: people.
Heights: 0 the crater floor, the shelves you cross by, and the piece that sank; 2 the pieces that didn't; 3 the northern crest."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 50, 50
d = Canvas(W, H, '~'); A = d.area; P = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- the plate, whole
A('.', (16, 2), (35, 2), (39, 5), (45, 7), (48, 13), (47, 20), (49, 27), (46, 33), (47, 40), (43, 46), (33, 47), (25, 45), (17, 46), (13, 44), (5, 43), (3, 38), (5, 34), (1, 30), (2, 22), (1, 15), (5, 10), (11, 7))
# ---- the crater, and the floor that's left in the middle of it
A('%', (16, 14), (23, 13), (31, 14), (35, 17), (34, 26), (30, 30), (22, 31), (16, 28), (14, 23), (14, 17)); A(':', (20, 17), (23, 16), (28, 16), (31, 18), (31, 25), (28, 28), (21, 27), (18, 24), (18, 18))
# ---- the cracks, and the one place where it held
CRACK = dict(orange=((17, 27), (13, 30), (11, 33), (6, 34), (4, 36), (-2, 37)), yellow=((17, 15), (13, 13), (14, 8), (10, 6), (11, 2), (8, -2)), green=((32, 15), (36, 12), (35, 7), (40, 5), (40, 1), (43, -2)),
             blue=((32, 26), (37, 30), (41, 30), (44, 33), (52, 34)), violet=((25, 29), (24, 34), (27, 37), (24, 42), (25, 52)))
for k, p in CRACK.items(): d.run('%', 4 if k in ('orange', 'violet') else 3, *p, on='.')
d.run('.', 2, (8, 31), (8, 38), on='%')
# ---- what has sunk: the sea comes up through the south-eastern piece
A('~', (31, 34), (35, 33), (36, 36), (33, 38), (30, 37)); A('~', (41, 41), (45, 40), (45, 44), (42, 44)); A('~', (29, 41), (32, 40), (33, 43), (30, 44))
# ---- beaches
A('s', (4, 40), (10, 41), (13, 43), (17, 44), (17, 47), (4, 46), (2, 42), on='.~'); A('s', (24, 42), (28, 44), (34, 45), (34, 49), (24, 47), on='.'); A('s', (45, 27), (50, 25), (50, 32), (45, 33), on='.')
A('p', (5, 18), (9, 14), (13, 15), (12, 22), (8, 21), (4, 22), on='.'); A('g', (15, 6), (19, 7), (22, 9), (20, 11), (16, 11), on='.'); A('g', (30, 6), (34, 5), (33, 10), (28, 11), (29, 8), on='.'); A('b', (28, 33), (31, 32), (31, 35), (29, 38), (27, 36), on='.'); A('b', (37, 34), (42, 36), (44, 39), (41, 40), (37, 37), on='.')
for x, y, k in ((34, 16, '%'), (18, 29, '%'), (14, 4, '~'), (14, 5, '~'), (14, 3, '~')): d.g[y, x] = k                                       # single squares no water or rock can turn in
COVER = d.text() + '''
// flowers
25-26| 3 ff 11 ff
29| 5 fff
38| 6 ff
'''
h = Sketch(W, H, 65, rock('night'), "0-49| 0", COVER, dict(f=[5638, 5650, 5646], p=[6886, 6886, 6878], g='tg_gold', b='tg_ash'),  water=('auto', 'Ocean', 'rejuvenation'), pond=('auto', 'Salt Lake', 'pf'), steps='night', sand='Sand shore_2')
land = np.isin(h.c, list('.#&pgbfs')); one = np.zeros((H, W), bool); two_ = one.copy()
# ---- the lines, each by itself.  They hug the broken edges and run out on the sides that have slumped
one |= land & P((12, -1), (40, -1), (40, 5), (35, 5), (35, 12), (15, 12)); two_ |= land & P((16, 3), (33, 3), (33, 11), (17, 11), (17, 5))                                                        # north
one |= land & P((-1, 7), (15, 6), (15, 24), (13, 25), (-1, 25)); two_ |= land & P((3, 13), (8, 10), (13, 10), (13, 24), (5, 24), (3, 20))                                                                            # west
one |= land & P((36, 8), (39, 5), (50, 5), (50, 20), (47, 25), (33, 25)); two_ |= land & P((39, 9), (40, 8), (45, 8), (47, 13), (46, 20), (44, 24), (35, 24))                                                      # east
one |= land & P((15, 30), (23, 30), (23, 37), (12, 37), (12, 34)); two_ |= land & P((16, 32), (22, 32), (22, 36), (14, 36))                                                                                # and the block above the ferry
sq = np.ones((3, 3)); one = ND.binary_opening(one, sq); two_ = ND.binary_opening(two_ & one, sq)                                                                                 # no spur of rock one tile thick
h.ht[one] = 1; h.ht[two_] = 2; h.ht[two_ & P((18, 3), (31, 3), (31, 6), (18, 6))] = 3
h.settle(); at = h.roles(); line = np.zeros((H, W), bool)
for x, y in at: line[y, x] = True
h.wet = np.isin(h.c, list('~%')) & ~line; h.green &= h.wet; h.rocky |= (h.ht >= 3) | h.box(12, 28, 24, 37) & (h.ht > 0); h.wild &= h.ht != 1
h.sand = (h.sand | land & (h.ht == 0) & ND.binary_dilation(h.c == '~', np.ones((3, 3)), iterations=2)) & ~h.wet & ~line & (h.ht == 0); h.singles = [t for t in h.singles if not h.sand[t[2], t[1]]]                        # wherever the sea touches low ground there's a beach
sea = RC.vauto('rejuvenation', 'Ocean', 0); lake = RC.vauto('pf', 'Salt Lake', 0); OUT = dict(n=(0, -1), s=(0, 1), w=(-1, 0), e=(1, 0), nw=(-1, -1), ne=(1, -1), sw=(-1, 1), se=(1, 1), inw=(-1, -1), ine=(1, -1), isw=(-1, 1), ise=(1, 1))
for (x, y), k in at.items():
    a, b = min(max(x + OUT[k][0], 0), W - 1), min(max(y + OUT[k][1], 0), H - 1)
    if h.wet[b, a] and k not in ('n', 'ine', 'inw'): h.raws.append((0, x, y, lake if (h.c[max(0, y - 2):y + 3, max(0, x - 2):x + 3] == '%').any() and not (h.c[max(0, y - 1):y + 2, max(0, x - 1):x + 2] == '~').any() else sea))                                  # where the rock stands in the water, the water comes up to it
# ---- the light
def beam(w, *p): m = Canvas(W, H, '.'); m.run('x', w, *p); return ND.binary_dilation(m.g == 'x', np.ones((3, 3)))
glow = {k: beam(4 if k in ('orange', 'violet') else 3, *p) for k, p in CRACK.items()}
glow['orange'] |= P((3, 35), (-1, 33), (-1, 42), (3, 38)); glow['yellow'] |= P((10, 3), (12, 1), (13, -1), (4, -1)); glow['blue'] |= P((46, 32), (51, 30), (51, 39), (46, 36)); glow['violet'] |= P((23, 46), (27, 46), (30, 51), (20, 51))
h.dyes = {'y': glow['orange'] | glow['yellow'], 'r': glow['orange'] | glow['violet'], 'b': glow['blue'] | glow['violet']}
h.flight(23, 10, 3, 2, 'night'); h.flight(8, 23, 3, 2, 'night'); h.flight(37, 23, 3, 2, 'night'); h.flight(18, 35, 2, 2, 'night')
# ---- how you get about: over the crater water on what's left standing in it
for i, (x, y) in enumerate(((28, 14), (28, 15), (14, 25), (15, 25), (16, 25), (17, 25), (18, 25), (30, 24), (31, 24), (32, 24), (32, 25), (33, 25), (34, 25), (27, 28), (27, 29))): h.tile('pf_stepstone%d' % (i % 2), (x, y))
h.planks(9, 45, 11, 49, 'pier')
# ---- the prism, and at the edge of the floor a crystal of each colour where its crack begins
for n, x, y in (('cr_pink_t', 24, 16), ('cr_pink_e', 25, 16), ('cr_clear_t', 23, 16), ('cr_clear_e', 26, 16), ('cr_clear_c', 23, 18), ('cr_clear_c', 27, 17),
                ('cr_orange_e', 19, 25), ('cr_orange_c', 20, 26), ('cr_yellow_e', 19, 17), ('cr_yellow_c', 18, 19), ('cr_green_e', 30, 17), ('cr_green_c', 30, 19), ('cr_blue_e', 30, 22), ('cr_blue_c', 29, 24), ('cr_purple_e', 24, 26), ('cr_purple_c', 25, 27),
                ('wr_tent_r', 21, 21), ('wr_tripod', 27, 22), ('hb_boxes', 23, 24),                                              # Larch, who has moved in
                # north
                ('pf_shrine', 24, 4), ('cr_yellow_t', 22, 6), ('cr_yellow_t', 27, 6), ('cr_yellow_c', 23, 8), ('cr_yellow_t', 17, 6), ('cr_yellow_e', 31, 9), ('cr_yellow_t', 32, 7), ('ck_boulder', 19, 6),
                # west
                ('pf_shrine', 5, 18), ('cr_pink_t', 4, 20), ('cr_pink_e', 8, 19), ('nt_azalea1', 10, 20), ('nt_azalea2', 4, 27), ('nt_azalea0', 5, 26), ('pf_stonebench', 9, 28),
                # east
                ('pf_g_tree4', 39, 12), ('cr_green_t', 40, 19), ('cr_green_t', 44, 19), ('cr_green_c', 41, 22), ('nt_log', 41, 26), ('ak_fern', 45, 25),
                # south-east
                ('pf_shrine', 38, 36), ('cr_teal_t', 37, 38), ('cr_teal_t', 41, 38), ('nr_col', 33, 34), ('nr_col', 35, 36), ('nr_colfall', 28, 41), ('nr_ruin', 38, 42), ('pf_seaarch', 44, 44), ('nt_reed1', 32, 37), ('nt_reed1', 30, 42), ('nt_reed1', 42, 40),
                # the ferry
                ('pf_beacon', 13, 40), ('wr_tent_w', 5, 38), ('sh_campfire', 12, 38), ('hb_crates4', 4, 42), ('hb_barrel2', 8, 43), ('hb_boat2', 5, 47), ('hb_boat1', 12, 47), ('hb_bollard0', 12, 45), ('pf_signpost', 13, 44), ('cr_orange_t', 16, 31), ('cr_red_e', 19, 32), ('cr_orange_e', 21, 31), ('pf_logbench', 17, 33),
                ('pf_seastack2', 0, 1), ('ck_boulder', 46, 3), ('nt_boulder', 1, 44)): h.put(n, x, y)
h.trees('x_dead_char', (18, 8), (30, 6)); h.trees('nt_tree_blue', (33, 40), (29, 38), (43, 37)); h.trees('nt_tree_pink', (2, 28), (8, 10), (4, 15), (9, 13)); h.trees('tr_pink', (6, 12), (10, 17)); h.trees('tr_teal', (46, 28), (37, 26), (41, 8), (44, 11), (44, 15), (35, 18)); h.trees('tr_oak2', (38, 10), (35, 21), (20, 40), (17, 42), (21, 43))
for x, y in ((31, 35), (34, 34), (43, 41), (30, 41), (36, 40)): h.put('lm_steam0', x, y)
# ---- who lives here.  A fish of its own colour in every crack
L = h.life
L('MAGIKARP', 6, 35, 'swims', [(2, 37)], why='the orange one'); L('LANTURN', 14, 10, 'swims', [(11, 5)], why='the yellow one'); L('LOMBRE', 36, 9, 'swims', [(38, 6)], why='the green one'); L('HORSEA', 39, 31, 'swims', [(44, 34)], why='the blue one'); L('SKRELP', 25, 35, 'swims', [(25, 44)], why='the violet one')
L('CARBINK', 22, 18, 'grazes', why='grew here, the year after'); L('GLIMMET', 21, 24, 'grazes', why='so did this')
L('TOGEDEMARU', 26, 8, 'grazes', why='lives off what the crystals catch in a storm'); L('TOGEDEMARU', 28, 7, 'grazes', why='and so does this')
L('COMFEY', 11, 15, 'flies', [(7, 22)], why='brings flowers to the stone every morning'); L('CUTIEFLY', 10, 19, 'flies', [(12, 26), (6, 17)], why='round the flowers'); L('CUTIEFLY', 5, 23, 'flies', [(4, 29), (9, 18)], why='round the other way')
L('KOMALA', 38, 22, 'sleeps', why='fell out of the tree some time ago and has not noticed'); L('PASSIMIAN', 39, 20, face='right', why='has a berry and nobody to throw it to'); L('MORELULL', 38, 14, face='down', why='under the leaves, where it is always evening')
L('PYUKUMUKU', 31, 44, face='left', why='has not moved'); L('PYUKUMUKU', 37, 41, face='down', why='has not moved either'); L('DEWPIDER', 33, 36, 'swims', [(32, 35)], why='in the biggest pool, tidying'); L('CLAUNCHER', 36, 41, 'grazes', why='the tide comes to it now')
L('SMEARGLE', 19, 34, face='left', why='sits up here every evening trying to mix that orange'); L('WINGULL', 11, 47, face='down', why='on the end of the pier'); L('CRABRAWLER', 15, 43, face='right', why='wants a go at anyone off the ferry')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
