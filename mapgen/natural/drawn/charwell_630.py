"""Charwell (630).  The idea: the river comes into town in three colours and goes out in none, and that's all anybody here does.
The big thing: the Leach, corner to corner, and the three weirs across it.  Each weir's a bed of burnt bone, and each one takes a colour out: red under the gorge, yellow by the steps, blue below the square.  The ground does what the
river does: bare earth at the top, grass by the second bridge, a meadow at the bottom.
And the catch: what's scraped off the beds has to go somewhere, so there's a ditch, and it goes over the edge of the square to the low end, where all three colours are, and people.
Who's here: everything that works is black.  A Coalossal that carries, Carkol on the rails, Rolycoly under the kiln.  Mandibuzz and Houndour on the bone heap.  Trubbish and Croagunk round the sump, doing very well.  Nothing swims above
the third weir.  Below it there's a whole family of Marill, and Ducklett that won't go a yard further up.
Small places: the bone heap, that you see from the road before you see the town.  The kiln, and the heap of what's been used.  The square, with the well in the middle of it that the town's named after.  The kitchen on the bank, where the
bed-gangs eat.  Mara's, at the wrong end of the cart track.  The old clamp in the meadow, burnt black, from before there was a kiln.  The sump, with somebody's filter bags on the line.
6 the gorge, 4 the kiln street, 2 the square, 0 the low end, and the canyon up to 9.
What it's built of: mud, like the rest of Ossaria, but you only see it by daylight; everything within a shout of the kiln's gone the colour of the kiln.  The herbwife limes hers twice a year and scrubs it in between.  Down at the low end
they built with the same mud, further on.
Nobody else has: the kiln.  One ochre house you could walk past, and behind it two round stone flues as high as the canyon, that you couldn't."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high
U = Canvas(74, 56, '4')
e = lambda k, *p: U.area(k, *p)
e('2', (-2, 19), (6, 19), (10, 21), (11, 22), (22, 22), (22, 23), (28, 23), (30, 21), (41, 21), (43, 21), (49, 21), (52, 24), (62, 24), (65, 21), (69, 20), (76, 20), (76, 58), (-2, 58))                                              # under the street
e('0', (-2, 34), (6, 34), (9, 35), (18, 35), (18, 36), (22, 36), (22, 38), (28, 38), (28, 46), (31, 49), (42, 49), (45, 46), (45, 38), (54, 38), (55, 40), (63, 40), (66, 38), (70, 37), (76, 36), (76, 58), (-2, 58))      # the low end
e('6', (2, -2), (13, -2), (13, 8), (3, 8), (2, 6))
# the canyon, west of the gorge
e('5', (-2, -2), (4, -2), (4, 10), (3, 13), (4, 16), (2, 19), (-2, 20)); e('6', (-2, -2), (4, -2), (4, 8), (2, 12), (3, 15), (1, 17), (-2, 18)); e('7', (-2, -2), (3, -2), (3, 6), (1, 11), (2, 14), (0, 16), (-2, 16)); e('8', (-2, -2), (2, -2), (2, 5), (0, 10), (1, 13), (-2, 14)); e('9', (-2, -2), (1, -2), (1, 4), (-1, 9), (-2, 10))
# the spur between the gorge and the town
e('5', (12, -2), (33, -2), (33, 3), (31, 5), (26, 6), (22, 8), (17, 8), (16, 10), (12, 10)); e('6', (12, -2), (32, -2), (32, 2), (30, 4), (25, 5), (21, 7), (16, 7), (15, 8.6), (12, 8.6)); e('7', (12, -2), (31, -2), (30, 1), (28, 3), (24, 4), (20, 6), (12, 6)); e('8', (13, -2), (29, -2), (27, 2), (22, 3), (19, 5), (13, 5)); e('9', (14, -2), (26, -2), (24, 1), (18, 2), (17, 4), (14, 4))
# north and east of the kiln
e('5', (41, -2), (76, -2), (76, 21), (72, 19), (71, 14), (71, 9), (68, 6), (61, 6), (60, 5), (47, 5), (44, 4), (42, 2)); e('6', (43, -2), (76, -2), (76, 18), (73, 17), (72, 13), (72, 8), (69, 5), (62, 5), (60, 4), (48, 4), (45, 3)); e('7', (45, -2), (76, -2), (76, 14), (74, 12), (73, 7), (70, 4), (62, 4), (58, 3), (49, 3)); e('8', (48, -2), (76, -2), (76, 9), (74, 6), (71, 3), (62, 3), (58, 2), (52, 2)); e('9', (54, -2), (76, -2), (76, 5), (72, 2), (63, 2), (59, 1))
hts = U.g.astype(int)
H_ = Canvas(74, 56, '0')                                                                             # the two heaps: how far each one stands up from the ground it's on
H_.area('1', (41, 6), (46, 6), (48, 8), (48, 12), (46, 14), (42, 14), (40, 12), (40, 8)); H_.area('2', (42, 7), (45, 7), (47, 9), (47, 11), (45, 13), (43, 13), (41, 11), (41, 8)); H_.area('3', (43, 8), (46, 8), (46, 11), (43, 11))      # bones, going in
H_.area('1', (64, 24), (67, 23), (70, 24), (71, 26), (70, 28), (63, 28), (62, 26)); H_.area('2', (65, 25), (67, 24), (69, 25), (70, 26), (69, 27), (64, 27)); H_.area('3', (65.6, 25), (68, 25), (68.6, 27), (65, 27))                      # char, when it's done with
up_ = H_.g.astype(int); hts = hts + up_; BONES = (39, 5, 50, 14); SPENT = (61, 22, 72, 29)
# ---- what lies on it
d = Canvas(74, 56, '.')
d.area('~', (5, -2), (12, -2), (12, 14), (14, 15.4), (19, 16), (21, 17), (21, 25), (25, 26), (31, 25), (39, 25), (44, 27), (49, 29), (52, 32), (52, 42), (54, 47), (55, 58), (48, 58), (47, 50), (45, 45), (45, 34), (42, 32), (35, 32), (24, 32), (20, 31), (16, 29), (14, 26), (14, 18), (10, 17), (6, 14), (5, 11))
d.run('~', 2, (27, 30), (27, 44)); d.area('~', (12, 43), (16, 41), (21, 42), (28, 41), (28, 44), (25, 48), (17, 49), (12, 47))                                           # the ditch, and what it goes to
d.area('~', (15, 11), (18, 11), (18, 14), (15, 14)); d.area('~', (8, 24), (11, 24), (11, 27), (8, 27)); d.area('~', (53, 29), (56, 29), (56, 32), (53, 32))             # a tank to a weir: red, yellow, blue
P = lambda k, *p: d.area(k, *p, on='.')
P('&', (-2, 21), (6, 21), (9, 23), (9, 28), (12, 30), (7, 32), (-2, 32)); P('&', (-2, 40), (4, 40), (6, 45), (10, 50), (17, 51), (17, 58), (-2, 58)); P('#', (17, 51), (28, 51), (33, 54), (33, 58), (17, 58)); P('#', (41, 58), (41, 53), (45, 51), (48, 58))
P('#', (55, 58), (55, 51), (59, 48), (66, 48), (69, 43), (72, 40), (76, 40), (76, 58)); P('#', (70, 22), (76, 22), (76, 35), (71, 35), (71, 28))
Q = lambda k, *p: d.area(k, *p, on='.')
Q('_', (35, -2), (40, -2), (40, 25), (35, 25)); Q('_', (18, 16), (56, 16), (56, 19), (22, 19), (18, 18)); Q('_', (57, 24), (60, 24), (60, 33), (62, 36), (61, 38), (58, 38), (57, 34)); Q('_', (18, 36), (22, 36), (22, 40), (7, 42), (7, 40), (18, 39)); Q('+', (35, 49), (40, 49), (40, 58), (35, 58)); Q('+', (59, 40), (61, 40), (62, 42), (63, 43), (60, 44)); Q('+', (25, 49), (36, 49), (36, 51), (25, 51))
Q('=', (30, 34), (43, 34), (43, 45), (40, 47), (35, 47), (31, 45))                                                                                                      # the square
A = lambda k, *p: d.area(k, *p, on='.')
A('r', (9, 27.6), (13, 27.6), (17, 31), (12, 31)); A('r', (40, 0), (43, 3), (44, 5), (40, 7)); A('r', (31, 5), (34, 2), (34, 7), (31, 7)); A('r', (0, 35), (6, 35), (7, 38), (5, 41), (0, 40))
A('w', (42, 22), (47, 21), (47, 23), (42, 24)); A('w', (22, 24), (28, 24), (27, 25), (24, 25)); A('w', (22, 23), (27, 22), (33, 23), (30, 24), (28, 25), (24, 25)); A('w', (6, 45), (10, 46), (12, 49), (8, 49))
A('"', (51, 25), (57, 25), (57, 28), (52, 28)); A('"', (66, 30), (71, 30), (71, 36), (66, 37), (64, 35), (66, 34)); A('l', (52, 40), (57, 40), (58, 43), (57, 46), (59, 48), (56, 50), (54, 48), (53, 44)); A('l', (63, 41), (66, 39), (70, 38), (71, 40), (69, 42), (68, 45), (66, 45), (65, 43)); A('l', (58, 47), (62, 47), (60, 48), (58, 49)); A('l', (64, 46), (68, 45), (66, 48), (63, 48)); A('l', (41, 49), (46, 48), (47, 51), (42, 52)); A('l', (29, 48), (34, 51), (30, 50), (27, 48))
A('l', (62, 8), (70, 7), (70, 9), (66, 9)); A('v', (68, 9), (70, 9), (70, 14), (68, 14)); A('y', (62, 14), (67, 14), (70, 15), (70, 17), (62, 17))                      # the herbwife's
COVER = d.text()
KEY = dict(l='tg_lime', r='tg_rust', w='tg_straw', v='tg_violet', y='tg_gold')
h = Sketch(74, 56, 60, rock('rust'), '0-55| 0', COVER, KEY, wood=['nt_olive'], wood2={'&': ['x_tree_rust', 'x_pine_rust']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('patch', 'cs_wet_'), ('street', 'slate'), ('auto', 'DirtDark', 'rejuvenation')], steps='rust')
h.ht = hts; h.ht[15, 2] -= 1; h.settle(); h.rocky |= h.ht >= 7; P1 = K.P1
pile = np.zeros((56, 74), bool)
for a, b, c, f in (BONES, SPENT): pile[b:f, a:c] = up_[b:f, a:c] > 0
h.rocky |= pile
h.flight(35, 19, 5, 2, 'rust'); h.flight(35, 47, 5, 2, 'rust'); h.flight(19, 34, 2, 2, 'rust'); h.flight(57, 22, 2, 2, 'rust'); h.flight(59, 38, 2, 2, 'rust')
DECKS = [(35, 24, 39, 32), (25, 33, 28, 34)]
for b in DECKS: h.planks(*b, 'pier')
# ---- the ground.  Bare earth where the river's dirty, and round the sump; grass where it isn't
E_ = Canvas(74, 56, '.'); E_.area('e', (-2, -2), (76, -2), (76, 21), (68, 23), (60, 24), (52, 26), (50, 28), (45, 28), (43, 32), (40, 34), (33, 33), (29, 36), (28, 46), (27, 50), (14, 51), (7, 48), (4, 41), (-2, 38)); earth = E_.g == 'e'; es = shapes(earth)
FALLS = [(5, 6, 12, 8), (14, 20, 21, 22), (45, 36, 52, 38), (26, 36, 28, 38)]; hole = np.zeros((56, 74), bool)
for a, b, c, f in FALLS: hole[b:f + 1, a:c] = True
for a, b, c, f in DECKS: hole[b:f + 1, a:c + 1] = True
DD = RC.vauto('rejuvenation', 'DirtDark', 0); h.raws += [(0, int(x), int(y), DD + int(es[y, x])) for y, x in np.argwhere(earth & (~h.rocky | pile) & ~hole)]
ro = h.roles(); W8 = {'w': (-1, 0), 'e': (1, 0), 'n': (0, -1), 's': (0, 1), 'nw': (-1, -1), 'ne': (1, -1), 'sw': (-1, 1), 'se': (1, 1), 'inw': (-1, -1), 'ine': (1, -1), 'isw': (-1, 1), 'ise': (1, 1)}
for (x, y), k in ro.items():                                                                        # the outermost line of the bare rock has earth behind it, not turf
    a, b = min(max(x + W8[k][0], 0), 73), min(max(y + W8[k][1], 0), 55)
    if h.rocky[y, x] and not pile[y, x] and earth[y, x] and not hole[y, x] and not h.rocky[b, a]: h.raws.append((0, x, y, DD))
for (a, b, c, f), nm in ((BONES, 'bone'), (SPENT, 'basalt')):                                        # the two heaps aren't rock
    F = rock(nm)['rock']; h.raws += [(1, x, y, F[k]) for (x, y), k in ro.items() if a <= x < c and b <= y < f and pile[y, x]] + [(0, x, y, F['c']) for y in range(b, f) for x in range(a, c) if pile[y, x] and not ((x, y) in ro and up_[y, x] == 1)]
# ---- the beds: two rows of burnt bone over every fall
for a, b, c, f in FALLS[:3]:
    m = np.zeros((56, 74), bool); m[b - 2:b, a:c] = True; q = shapes(m, edge=False); h.raws += [v for y in (b - 2, b - 1) for x in range(a, c) for v in ((1, x, y, P1('L_f%d' % (y % 2 * 2 + x % 2))), (2, x, y, 505), (0, x, y, RC.vauto('rejuvenation', 'Still water', 0)))]
# ---- the colours: red out at the first, yellow at the second, blue at the third.  The scrapings go down the ditch
def band(w, *p): m = Canvas(74, 56, '.'); m.run('x', w, *p); return m.g == 'x'
T = lambda *b: h.box(*b)
h.dyes = dict(r=(band(2, (11, -2), (11, 4)) | T(15, 11, 17, 13) | band(3, (14, 46), (19, 43), (22, 44))),
              y=(band(2, (9, -2), (9, 11), (12, 14), (15, 16.6), (18, 18)) & T(0, 0, 21, 17)) | T(8, 24, 10, 26) | band(2, (16, 48), (22, 47), (25, 44)),
              b=(band(2, (7, -2), (7, 11), (9, 14), (13, 16.6), (16, 18), (16, 22), (17, 26), (21, 29), (27, 30), (36, 29), (44, 30), (47, 33)) & T(0, 0, 52, 33)) | band(2, (27, 29), (27, 41)) | T(53, 29, 55, 31) | band(2, (26, 41), (22, 43)))
# ---- the cart track: bones along the street to the kiln, char back along it to the second weir, and down the incline to the third
Hz, V = 'cv_rail_h', 'cv_rail_v'
h.tile(Hz, *[(x, 18) for x in range(23, 58)]); h.tile('cv_rail_sw', (58, 18)); h.tile(V, *[(58, y) for y in (19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33)]); h.raws += [(1, 58, y, P1('st_rust1')) for y in (22, 23)] + [(2, 58, y, P1(V)) for y in (22, 23)]
h.tile('cv_points', (58, 34)); h.tile(Hz, *[(x, 34) for x in (52, 53, 54, 55, 56, 57, 59)])
put = lambda *q: [h.put(n, x, y) for n, x, y in q]
put(('stt_tower_round', 50, 6), ('stt_tower_round', 53, 6), ('fw_smoke_a', 50, 4), ('fw_smoke_a', 54, 4))      # the flues
for n, x, y in (('hg88', 52, 15), ('ap_pcred', 22, 15), ('td3', 29, 13), ('dp99', 64, 12),            # the kiln-house; the Center; whoever's gone; the herbwife
                ('td0', 63, 33), ('td6', 15, 39), ('hg85', 10, 40)): h.house(n, x, y)                  # Mara's; the low end
DOORS = {(29, 13): (29, 13), (50, 15): (52, 15), (63, 33): (63, 33), (15, 39): (15, 39), (10, 40): (10, 40)}
put(('pf_signpost', 33, 4), ('pf_signpost', 33, 51), ('pf_pcsign', 26, 15), ('pf_well', 36, 38), ('wr_tally', 31, 36), ('cv_cart', 60, 34),
    # the bone heap and the kiln
    ('pf_whalebone', 43, 7), ('pf_whalebone', 45, 8), ('pf_whalebone', 42, 9), ('fw_skull', 43, 10), ('cv_cart_salt', 44, 18), ('cv_cart_salt', 45, 18), ('wr_bonecart', 41, 14), ('hb_boxes', 57, 13), ('cv_tools', 56, 15), ('cv_cart', 54, 18), ('cv_cart', 28, 18), ('cv_cart', 29, 18), ('pf_sigpole', 40, 15), ('hb_barrel2', 48, 14),
    # the weirs
    ('cv_pump', 21, 18), ('cv_pump', 52, 32), ('cv_tools', 14, 12), ('cv_sluice', 52, 35), ('hb_barrel', 13, 10),
    # the kitchen
    ('hb_tables', 48, 24), ('wr_firering', 45, 25), ('pf_p_awning', 48, 23), ('hb_keg', 51, 25), ('hb_barrel2', 44, 24), ('nt_log', 45, 26),
    # the square
    ('pf_lantern', 31, 33), ('pf_lantern', 42, 33), ('pf_lantern', 34, 45), ('pf_lantern', 40, 45), ('pf_stonebench', 40, 37), ('pf_stall2', 31, 41), ('hb_boxes', 41, 40), ('hb_barrels', 32, 44),
    # the river trade, below
    ('hb_boat1', 46, 48), ('hb_crates4', 42, 48), ('hb_barrel', 41, 49), ('pf_lantern', 45, 49),
    # the low end
    ('hb_washline', 22, 38), ('wr_sacks', 8, 39), ('wr_sacks', 21, 38), ('hb_barrel', 7, 40), ('nt_log', 9, 47), ('hb_boxes2', 5, 42), ('pf_lantern', 21, 36),
    ('hb_washline', 69, 33), ('wr_sacks', 65, 34), ('wr_sacks', 64, 35), ('hb_barrel2', 60, 32))
h.tile('pf_p_vat_r', (12, 42)); h.tile('pf_p_vat_y', (8, 43)); h.tile('pf_p_vat_b', (9, 42)); h.tile('wr_bones0', (40, 13), (48, 12), (42, 16)); h.tile('wr_bones1', (46, 14), (40, 9))
for t, x, y in (('nt_olive', 54, 44), ('nt_olive', 57, 47), ('nt_olive', 68, 38), ('nt_lime', 31, 50), ('x_dead_char', 11, 22), ('x_dead_char', 5, 44), ('x_dead_char', 11, 48), ('x_dead_char', 26, 45), ('x_tree_rust', 33, 8), ('x_pine_rust', 27, 7), ('x_tree_char', 60, 9), ('x_tree_rust', 25, 22), ('nt_olive', 55, 24)): h.tree(t, x, y)
for y in (33, 45): h.tile('pf_lstring0', *[(x, y) for x in range(32, 42)]) if y == 33 else h.tile('pf_lstring1', *[(x, y) for x in range(35, 40)])           # the lanterns
m = np.zeros((56, 74), bool); m[43:46, 61:64] = True; q = shapes(m, edge=False); h.raws += [(1, x, y, P1('L_floorpatch_%02d' % q[y, x])) for y in range(43, 46) for x in range(61, 64)]      # an old clamp: how they burnt it before the kiln, a log heap under turf
put(('nt_log', 60, 46), ('nt_log', 64, 43), ('wr_ember0', 61, 44), ('wr_ember1', 62, 45))
L = h.life
L('COALOSSAL', 33, 17, 'walks', path=[(43, 17)], face='right', why='carries to the second bed what the carts can\'t'); L('CARKOL', 57, 26, 'walks', path=[(57, 33)], face='down', why='brakes the carts down the incline, backwards'); L('ROLYCOLY', 55, 11, 'grazes', face='down', why='under the kiln wall, where it\'s warm')
L('TORKOAL', 53, 16, 'sleeps', face='left', why='second shift, supposedly'); L('MANDIBUZZ', 46, 5, 'flies', path=[(41, 9), (45, 12), (50, 7)], face='left', why='keeps finding the heap and then remembering there\'s nothing on them'); L('HOUNDOUR', 43, 15, 'stands', face='up', why='choosing one'); L('HOUNDOUR', 45, 15, 'stands', face='left', why='has chosen one')
L('MUDSDALE', 38, 7, 'stands', face='down', why='brought the bones in off the Marrow Road'); L('MACHOKE', 14, 13, 'stands', face='left', why='rakes the red bed')
L('CUTIEFLY', 66, 15, 'flies', path=[(69, 11), (64, 16)], face='right', why='in the herbwife\'s yarrow')
L('TIMBURR', 46, 23, 'sleeps', face='down', why='off the night gang'); L('GURDURR', 50, 26, 'stands', face='up', why='waiting for oatcakes')
L('GROWLITHE', 38, 41, 'sleeps', face='left', why='sleeps on the kiln-side paving, which keeps the heat'); L('PIDOVE', 34, 44, 'bolts', face='right', why='after crumbs off the stall'); L('PIDOVE', 36, 43, 'bolts', face='left', why='after crumbs off the stall'); L('PIDOVE', 38, 44, 'bolts', face='left', why='after crumbs off the stall')
L('TRUBBISH', 11, 45, 'grazes', face='right', why='doing very well down here'); L('TRUBBISH', 9, 44, 'grazes', face='right', why='doing very well down here'); L('CROAGUNK', 22, 49, 'stands', face='up', why='likes the red water best'); L('WOOPER', 21, 40, 'stands', face='down', why='waiting for it to be clean enough')

L('MARILL', 53, 41, 'grazes', face='left', why='as far up as she\'ll let them come'); L('AZURILL', 54, 42, 'grazes', face='left', why='hers'); L('AZURILL', 55, 41, 'grazes', face='left', why='hers too')
L('DUCKLETT', 50, 43, 'swims', path=[(47, 44), (50, 47)], face='up', why='won\'t go a yard further up than this'); L('DUCKLETT', 49, 46, 'swims', path=[(52, 49), (48, 45)], face='up', why='behind the other one'); L('GOLDEEN', 51, 51, 'swims', path=[(52, 54), (50, 48)], face='down', why='the first fish on the river'); L('LOTAD', 46, 41, 'swims', path=[(48, 41)], face='right', why='sits right under the fall, because it comes out like glass')
L('DEERLING', 66, 46, 'stands', face='left', why='at the edge of the wood, deciding about the river'); L('SKWOVET', 67, 34, 'bolts', face='left', why='in Mara\'s kitchen bed')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
