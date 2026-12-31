"""Lumen City: the Concourse (180).

ONE SENTENCE   The whole city is one staircase facing south: every street looks over the roofs of the street below it, the water comes down the same steps as everybody else, and at the bottom there's nothing.
THE BIG THING  The drop.  Seven streets, each a wall lower than the last, from the Council's stair to the lip; and one stream of garden water that falls over every wall of them and then off the edge of the
               plateau.  The trams are the only thing on the level.
WHO            From the top: people who have somebody to open the door; the broadcast quarter and its queue; everybody, in the plaza; shoppers; people who live over shops; and people going down to the
               Lowlight, by a stair with a wall on both sides of it that nobody mentions.
SMALL PLACES   1. the queue for the Exhibition, that's been outside the Gym since last night and has tents   2. the tram that stopped for a parade that hasn't come   3. the kitchen end of the gala, round
               the side of the Spire where the carpet doesn't show   4. the bins behind the Arcade, and who dines there   5. the lawn of the plaza at lunchtime   6. where the stream goes over
MARKET DAY     The stalls stand down both sides of Market Street, which is why it's that wide.  The plaza is for the Year of Light: bandstand, stalls round the egg, and the fountain on.
12 the top street, 11 and 10 the hill, 9 the plaza and the trams, 7 the market, 5 South Walk and the landing, 0 the air."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
STEPS['marble'] = tuple(K.P1('lm_stair_' + e) for e in 'lmr')
d = Canvas(96, 72, '.'); A = lambda k, *p: d.area(k, *p); V = lambda *p: d.area('_', *p); Q = lambda *p: d.area('+', *p); I = lambda *p: d.area('~', *p); T = lambda *p: d.area('#', *p, on='.')
def B(k, x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = k                                                # a street is ruled with a ruler; so are these
# ---- the top street, and the hill the west quarter stands on: three short streets and the stepped lane that joins them
B('_', 0, 0, 34, 8); B('_', 35, 5, 60, 8); B('_', 64, 0, 72, 8); B('_', 43, 0, 51, 8); B('_', 72, 0, 92, 16); B('_', 0, 13, 29, 16); B('_', 7, 10, 26, 16); B('_', 0, 20, 29, 24); B('_', 7, 17, 26, 24); B('_', 7, 26, 19, 31); B('_', 0, 29, 27, 31); B('_', 28, 0, 30, 31)
# ---- the boulevard, straight because the trams are; and the street at the Spire's foot
B('_', 0, 32, 83, 38); B('=', 0, 33, 82, 36); B('_', 65, 17, 92, 31); B('_', 84, 32, 92, 46)
# ---- the plaza: an egg, with the fountain at the big end and the Founders at the small one, and what's left over is garden
Q((41, 12), (53, 12), (57, 15), (59, 20), (58, 24), (55, 28), (55, 33), (39, 33), (39, 28), (36, 24), (35, 19), (37, 15)); B('+', 44, 9, 50, 12); V((31, 23), (36, 22), (37, 26), (32, 26)); V((58, 26), (62, 27), (62, 32), (56, 32)); B('_', 30, 28, 34, 31)
# ---- Market Street, a step down; South Walk, another; the lanes between
B('_', 0, 39, 83, 48); B('_', 0, 49, 83, 58)
# ---- the lip
A('.', (0, 59), (84, 59), (84, 62), (0, 62)); B('_', 7, 59, 11, 61); B('.', 30, 59, 83, 61); A('_', (70, 58), (80, 58), (80, 60), (77, 62), (72, 62), (70, 60)); A('_', (36, 58), (47, 58), (45, 61), (38, 61))
# ---- the landing, that belongs to the people down the steps
B('-', 84, 47, 95, 62); A(';', (88, 51), (91, 51), (92, 52), (96, 52), (96, 59), (92, 59), (89, 58), (88, 61), (86, 61), (86, 57), (88, 56))
# ---- the water: over the first wall, into the garden, under the trams, over the second, under the market, over the third, and off the edge
B('~', 61, 0, 63, 12); B('_', 61, 7, 63, 8); I((60, 13), (65, 13), (65, 20), (64, 25), (64, 32), (61, 32), (61, 27), (60, 22), (59, 17)); B('~', 61, 24, 63, 31); B('~', 61, 39, 63, 45); B('~', 61, 49, 63, 56); I((58, 59), (67, 59), (66, 61), (64, 62), (61, 62), (59, 61)); B('~', 61, 59, 63, 61)
B('v', 0, 62, 95, 71); B('~', 61, 59, 63, 66); B('_', 7, 59, 11, 62)
# ---- gardens let into the paving: the Spire's two, the walk along the east edge, a yard or two
A('.', (74, 24), (79, 25), (82, 26), (82, 31), (74, 31)); B('~', 76, 27, 79, 29); A('.', (88, 20), (93, 20), (93, 32), (88, 32)); A('.', (91, 32), (93, 32), (93, 47), (91, 47)); A('.', (84, 38), (88, 38), (88, 45), (84, 45)); B('.', 6, 10, 8, 14); B('.', 25, 10, 27, 14); B('.', 19, 41, 19, 45); B('.', 19, 51, 21, 56); B('.', 49, 51, 51, 55); B('.', 0, 26, 0, 26)
COVER = d.text(); KEY = {}
h = Sketch(96, 72, 60, rock('chalk'), "0-71| 0", COVER, KEY, wood=['tr_oak2', 'tr_oak', 'tr_oak2'], water=('auto', 'Still water', 'rejuvenation'), steps='marble')
h.ridges = True; on = lambda k: np.isin(h.c, list(k))
h.road(('street', 'pale'), on('_=')); h.road(('street', 'warm'), on('+')); h.road(('street', 'slate'), on('='))
# ---- the stair the city is.  12 the top street, 11 and 10 the hill, 9 the plaza and the trams, 7 the market, 5 South Walk, 3 the landing, 0 the air
edge(h, 12, (0, 9), (72, 17)); edge(h, 11, (0, 17), (31, 10), (72, 18)); edge(h, 10, (0, 25), (31, 11), (72, 19))
edge(h, 9, (0, 39), (84, 47)); edge(h, 8, (0, 40), (84, 48)); edge(h, 7, (0, 49)); edge(h, 6, (0, 50))
edge(h, 5, (0, 62), (4, 63), (15, 62), (33, 61), (37, 62), (46, 61), (56, 62), (69, 63), (80, 62)); edge(h, 4, (0, 63), (4, 64), (16, 63), (32, 62), (38, 63), (47, 62), (55, 63), (69, 64), (81, 63)); edge(h, 3, (0, 65), (17, 64), (30, 63), (39, 64), (48, 63), (54, 64), (70, 65), (82, 64))
edge(h, 2, (0, 66), (19, 65), (28, 64), (40, 65), (50, 64), (53, 65), (71, 66), (83, 65), (88, 71)); edge(h, 1, (0, 67), (21, 66), (27, 65), (41, 66), (51, 66), (72, 67), (84, 66), (88, 71))
for i in range(4): h.raise_(16 - i, h.box(43 - i, 0, 51 + i, 2 + i))                                   # the Council's stair
for i in range(3): h.raise_(15 - i, h.box(72 - i, 0, 80 + i, 1 + i))                                   # the Skyport's
a = h.ht[:, 92].copy()
for i in (1, 2, 3): h.ht[i:51, 92 + i] = np.minimum(h.ht[i:51, 92 + i], np.maximum(a[:51 - i] - i, 5)); h.ht[:i, 92 + i] = a[0] - i     # the east side of the plateau
h.settle()
h.flight(44, 2, 7, 4, 'marble'); h.flight(73, 1, 4, 3, 'marble'); h.flight(44, 9, 7, 3, 'marble'); h.flight(84, 17, 3, 3, 'marble'); h.flight(75, 17, 3, 3, 'marble')
h.flight(28, 9, 3, 1, 'marble'); h.flight(28, 17, 3, 1, 'marble'); h.flight(28, 25, 3, 1, 'marble'); h.flight(15, 9, 2, 1, 'marble'); h.flight(12, 25, 5, 1, 'marble'); h.flight(7, 17, 2, 1, 'marble')
h.flight(16, 39, 3, 2, 'marble'); h.flight(64, 39, 2, 2, 'marble'); h.flight(16, 49, 3, 2, 'marble'); h.flight(64, 49, 2, 2, 'marble'); h.flight(88, 47, 3, 4, 'marble')
for y, x in np.argwhere(on('v') & (h.ht == 0)): h.raws += [(0, int(x), int(y), K.P1('lm_nadir%d' % ((x * 5 + y) % 3) if y in (68, 69) else 'lm_deep%d' % ((x * 7 + y * 3) % 6))), (1, int(x), int(y), 0), (2, int(x), int(y), 0)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
SLABS = {k: themes.TINT['street_' + k][0] for k in ('pale', 'warm', 'slate')}; _late = h.late; CHALK, SLATE = (int(K.STAMPS['rk_' + k]['layers'][1][0][0]) for k in ('chalk', 'slate'))
def late(L):
    """where the paving is whole it goes on the bottom, so that two things can stand on one slab"""
    for y, x in np.argwhere(h.box(86, 59, 95, 71)):                                             # past the pier the rock is the Lowlight's
        if CHALK <= L[1, y, x] < CHALK + 48: L[1, y, x] += SLATE - CHALK
    for y, x in np.argwhere(on('_=+')):
        v = int(L[1, y, x])
        if any(v == s or s + 48 <= v < s + 51 for s in SLABS.values()): L[0, y, x], L[1, y, x] = v, 0
    _late(L)
h.late = late
# ---- the houses.  Shoulder to shoulder in the middle of the city, with a yard or an alley between them toward the ends
for n, x, y in (('lb_t10a', 5, 6), ('lb_t8b', 15, 6), ('lb_t6a', 23, 6), ('lb_t4b', 28, 6), ('lb_t5a', 32, 6), ('lb_t7a', 39, 6), ('lb_t7a', 57, 6), ('lb_t7a', 67, 6), ('lb_spire', 85, 12),     # the top street
                ('lb_t6b', 3, 15), ('lb_t5a', 11, 15), ('lb_t8b', 21, 15), ('lb_t6b', 68, 18),
                ('lb_t6a', 3, 22), ('lb_gym', 14, 22), ('lb_t4a', 21, 22), ('lb_t5b', 25, 22), ('lb_t7a', 3, 31), ('lb_t6a', 23, 31), ('lb_t8b', 69, 31),                                     # the hill
                ('lb_t4b', 2, 45), ('lb_t8b', 9, 45), ('lb_pc', 25, 45), ('lb_t4b', 32, 45), ('lb_arcade', 40, 45), ('lb_t4a', 48, 45), ('lb_cycle', 53, 45), ('lb_t4b', 59, 45), ('lb_t8b', 70, 45), ('lb_t7a', 79, 45),   # Market Street
                ('lb_gate', 5, 56), ('lb_t5a', 12, 56), ('lb_lab', 25, 56), ('lb_t6a', 32, 56), ('lb_t8b', 40, 56), ('lb_t4b', 47, 56), ('lb_t7a', 55, 56), ('lb_t5a', 68, 56), ('lb_t8b', 75, 56), ('lb_t4a', 82, 56)): h.house(n, x, y)   # South Walk
h.put('lm_fountain', 43, 13); h.put('lm_statue', 45, 26)
S = K.STAMPS['lm_sun']['layers'][0]; h.raws += [q for j in range(5) for i in range(5) for q in ((0, 44 + i, 20 + j, int(S[j][i])), (1, 44 + i, 20 + j, 0))]
for x in range(0, 82): h.raws += [(0, x, 34, 0), (1, x, 34, K.P1('lm_track_h'))]
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
# the stream leaves
for y in range(67, 72): h.raws += [(0, x, y, RC.vauto('rejuvenation', 'Waterfall', 0)) for x in (61, 62, 63)]
for y in range(0, 50): h.raws += [(0, 95, y, K.P1('lm_deep%d' % ((y * 5) % 6))), (1, 95, y, 505), (2, 95, y, 0)]
for y in (47, 48, 49, 50): h.raws += [(0, x, y, K.SH_GRASS[y % 2][x % 2]) for x in (94,)]
# ---- trees by hand: the plaza's, which were here before the plaza; the lip's
for n, x, y in (('tr_oak2', 32, 14), ('tr_oak', 35, 13), ('tr_oak2', 31, 18), ('tr_oak', 33, 20), ('tr_oak2', 55, 12), ('tr_oak', 56, 15), ('tr_oak2', 66, 9), ('tr_oak', 35, 28), ('tr_oak', 14, 59), ('tr_oak2', 20, 59), ('tr_oak', 23, 59), ('tr_oak2', 29, 59), ('tr_oak', 32, 59), ('tr_oak2', 49, 59), ('tr_oak', 52, 59), ('tr_oak2', 55, 59),
                ('tr_oak', 67, 59), ('tr_oak2', 80, 60), ('tr_oak2', 90, 21), ('tr_oak', 88, 24), ('tr_oak2', 90, 27), ('tr_oak', 91, 34), ('tr_oak2', 90, 40), ('tr_oak', 84, 41), ('tr_pink', 6, 11), ('tr_pink', 25, 11), ('tr_oak2', 73, 27), ('tr_pink', 49, 52), ('tr_pink', 19, 52), ('tr_oak2', 1, 59)): h.tree(n, x, y)
# ---- beds: under the plaza's trees, round the Spire's pool, along the lip
F = {'r': (5630, 5642), 'm': (5638, 5650, 5646), 'p': (5639, 5651), 'b': (4939,), 'w': (4941,), 'v': (5658, 5646)}
def bed(k, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile(F[k][(x + y) % len(F[k])], (x, y))
bed('v', 33, 17, 35, 18); bed('w', 37, 13, 38, 13); bed('b', 57, 24, 59, 25); bed('m', 32, 27, 34, 27); bed('r', 88, 30, 91, 31); bed('r', 74, 31, 81, 31); bed('p', 16, 60, 18, 61); bed('w', 25, 61, 27, 61); bed('m', 68, 61, 69, 62); bed('b', 57, 61, 58, 61); bed('v', 85, 38, 86, 39); bed('m', 7, 14, 8, 14); bed('w', 25, 14, 26, 14); bed('r', 12, 60, 13, 61); bed('b', 3, 61, 5, 61)
# ---- the arc lamps.  Two rows of them down the boulevard, because that's what the city is for; anywhere else, one to a stair
for x in (4, 12, 21, 37, 57, 66, 74, 81): h.put('lm_arclamp', x, 30)
for x in (8, 20, 28, 36, 44, 54, 60, 66, 79): h.put('lm_arclamp', x, 36)
P(*[('lm_arclamp', x, y) for x, y in ((43, 6), (51, 6), (42, 13), (54, 13), (27, 6), (27, 14), (27, 22), (11, 22), (17, 22), (15, 45), (15, 55), (66, 46), (66, 55), (72, 14), (78, 14), (72, 3), (39, 20), (55, 21), (41, 29), (53, 29), (91, 44), (86, 35), (57, 57), (35, 57), (20, 56), (70, 57), (79, 56))])
P(('lm_topiary', 10, 4), ('lm_topiary', 19, 4), ('lm_topiary', 35, 4), ('lm_topiary', 10, 1), ('lm_topiary', 19, 1), ('lm_bannerlamp', 37, 21), ('lm_bannerlamp_w', 82, 14), ('lm_bannerlamp_w', 88, 14), ('lm_bannerlamp_w', 82, 20), ('lm_bannerlamp_w', 82, 28), ('lm_bannerlamp_w', 88, 28))
# ---- who can go up, and who can't
ink(2, 'lm_railing_w', (44, 6)); ink(2, 'lm_railing_m', *[(x, 6) for x in range(45, 50)]); ink(2, 'lm_railing_e', (50, 6)); P(('lm_news', 49, 6), ('lm_news', 76, 4), ('lm_news', 87, 45), ('lm_topiary', 42, 6), ('lm_topiary', 52, 6))
ink(2, 'lm_railing_m', (83, 57), (83, 58), (83, 59)); h.tile('lm_bollard', (83, 60), (83, 61))
for x0, x1, y in ((7, 11, 63), (37, 46, 61), (71, 76, 62)): ink(2, 'lm_railing_m', *[(x, y) for x in range(x0, x1 + 1) if h.ht[y, x] == 5])
ink(2, 'lm_railing_m', (61, 61), (62, 61), (63, 61), (60, 61), (64, 61))                                     # nobody swims off the end of the city
h.tile('lm_bollard', *[(95, y) for y in (51, 59, 60, 61)]); ink(2, 505, *[(95, y) for y in range(62, 72)])                                      # the way down to the Lowlight is rows 52 to 58 and no wider, as it always was
# ---- the carpet
for y in [*range(13, 17), *range(20, 32)]:
    for x, k in ((84, 'w'), (85, 'c'), (86, 'e')): ink(1, 'lm_carpet_' + ({'w': 'nw', 'c': 'n', 'e': 'ne'}[k] if y == 20 else {'w': 'sw', 'c': 's', 'e': 'se'}[k] if y in (16, 31) else k), (x, y))
h.tile('lm_bollard', (83, 22), (87, 22), (83, 25), (87, 25), (83, 28), (87, 28), (83, 31), (87, 31))
# ---- the kitchen end of the gala
P(('pf_wagon', 66, 20), ('hb_crates4', 66, 23), ('hb_boxes', 70, 20), ('hb_tables', 69, 22), ('hb_barrel2', 72, 20), ('hb_barrel2', 73, 21), ('lm_steam0', 71, 18), ('hb_keg', 72, 23))
# the relay the lineman is at
P(('lm_pylon', 78, 20)); h.tile('lm_cables', (80, 23), (81, 24)); h.tile('cv_tools', (79, 24))
# ---- the Skyport's luggage
P(('hb_boxes2', 72, 9), ('hb_boxes', 74, 11), ('lm_junk0', 73, 11), ('lm_junk0', 76, 12), ('lm_bench', 77, 15), ('lm_bench', 74, 15))
# ---- the Gym's square: the queue
P(('wr_tent_b', 7, 27), ('wr_tent_r', 17, 27), ('lm_stall_b', 26, 28), ('lm_holo', 11, 27), ('hb_keg', 10, 30), ('lm_bench', 17, 30), ('lm_gen', 6, 20), ('hb_boxes', 7, 22), ('hb_boxes2', 6, 23)); h.tile('lm_cables', (8, 21), (8, 24)); h.tile('lm_bollard', (16, 26), (16, 28), (16, 30))
# ---- the hill's yards
P(('lm_washline', 6, 15), ('lm_bench', 25, 15), ('hb_barrel2', 14, 14), ('hb_barrel2', 14, 12), ('lm_planter', 18, 24), ('lm_planter', 21, 24), ('lm_planter', 0, 24))
# ---- the plaza: the stalls stand round the edge, and there's a bench wherever you can see the water from
P(('lm_stall_a', 36, 18), ('lm_stall_c', 37, 24), ('lm_stall_b', 55, 18), ('lm_stall_a', 54, 25), ('lm_bench', 40, 13), ('lm_bench', 50, 12), ('lm_bench', 41, 25), ('lm_bench', 51, 22), ('lm_topiary', 42, 26), ('lm_topiary', 49, 26), ('lm_topiary', 40, 31), ('lm_topiary', 54, 31), ('lm_news', 60, 27), ('lm_kiosk', 57, 27), ('lm_bench', 58, 30))
# ---- the boulevard: three trams, nose to tail, for a parade
P(('lm_tram', 26, 33), ('lm_tram', 19, 33), ('lm_tram', 71, 33), ('lm_shelter', 31, 30), ('lm_clock', 83, 32), ('lm_tree', 10, 36), ('lm_tree', 32, 36), ('lm_tree', 40, 36), ('lm_tree', 57, 36), ('lm_tree', 69, 36), ('lm_bench', 13, 38), ('lm_bench', 30, 38), ('lm_bench', 46, 38), ('lm_news', 34, 37), ('pf_barricade', 1, 38), ('pf_barricade', 5, 38), ('pf_barricade', 51, 38), ('pf_barricade', 62, 38), ('pf_barricade', 71, 32), ('pf_barricade', 60, 32))
h.tile('lm_bollard', (81, 33), (81, 35), (81, 36)); h.tile('lm_grate', (74, 38), (75, 38)); ink(0, 'lm_grate', (74, 38), (75, 38)); ink(1, 0, (74, 38), (75, 38))
# ---- Market Street, and the bins behind it
P(('lm_stall_a', 4, 47), ('lm_stall_c', 9, 47), ('lm_stall_b', 37, 47), ('lm_stall_a', 42, 47), ('lm_stall_c', 48, 47), ('lm_noodles', 56, 47), ('lm_stall_b', 68, 47), ('lm_stall_a', 73, 47), ('lm_stall_c', 78, 47), ('hb_boxes', 13, 42), ('hb_barrel2', 14, 44), ('hb_barrel2', 74, 41), ('hb_boxes2', 74, 43), ('hb_keg', 75, 42), ('hb_barrel2', 56, 42), ('hb_barrel2', 56, 43), ('hb_keg', 41, 48), ('hb_boxes', 46, 47), ('hb_boxes2', 71, 47), ('sh_crates', 82, 46))
# ---- South Walk and the lip
P(('hb_barrel2', 9, 54), ('lm_planter', 29, 57), ('lm_planter3', 37, 57), ('lm_viewer', 8, 60), ('lm_viewer', 11, 60), ('lm_viewer', 41, 60), ('lm_viewer', 75, 60), ('lm_bench', 38, 60), ('lm_bench', 44, 60), ('lm_bench', 72, 60), ('lm_bench', 78, 60), ('lm_planter', 51, 57), ('hb_barrel2', 79, 52), ('hb_boxes', 59, 54), ('lm_bench', 26, 60))
# ---- the walk along the east edge
P(('lm_bench', 88, 34), ('lm_viewer', 92, 38), ('lm_bench', 90, 43), ('lm_topiary', 87, 40))
# ---- the landing.  Same stone, no lamps that work
h.house('lb_l4a', 86, 56); P(('lm_lift', 84, 58)); P(('lm_noodles', 89, 58), ('lm_arclamp_off', 92, 53), ('lm_arclamp_off', 87, 58), ('hb_barrel2', 88, 54), ('hb_barrel2', 88, 53), ('lm_steam0', 91, 51), ('lm_junk0', 92, 57), ('lm_junk3', 92, 58), ('lm_vent', 91, 53)); h.tile('lm_wear3', (89, 56), (90, 60), (87, 61))
h.tile('lm_bulbs0', (38, 46), (44, 46), (68, 46), (5, 46), (77, 46)); h.tile('lm_bulbs1', (40, 46), (46, 46), (70, 46), (7, 46), (79, 46)); h.tile('lm_bulbs2', (42, 46), (72, 46), (75, 46), (9, 46), (11, 46))
# ---- where one city turns into the other.  Over the landing the plateau is faced in the brick the Lowlight sees all day; at the south end the chalk stops against a pier of it, and after that it's their rock
for y, x in np.argwhere((on('-;') | h.box(86, 62, 95, 71)) & (h.ht > 0) & (np.arange(72)[:, None] > 50)): ink(0, 'lm_road%d' % ((x * 3 + y) % 2) if h.c[y, x] == ';' else 'lm_low%d' % ((x * 5 + y * 3) % 3), (int(x), int(y)))
def brick(xs, top, foot, rail):
    for x in xs:
        for y in range(top, foot + 1): ink(0, 'lm_low0', (x, y)); ink(1, 'qy_lipm%d' % (x % 2) if y == top else 'qy_f%dm%d' % (2 if y == foot else 1, (x + y) % 2), (x, y)); ink(2, (K.P1('qy_rail_m') if rail else 505) if y == top else 0, (x, y))
brick((84, 85, 86, 87, 91, 92, 93, 94, 95), 47, 50, True); brick((84, 85), 62, 66, False); ink(2, 'cv_walllamp', (87, 49), (91, 49), (94, 49))
h.house('lb_l4a', 93, 71)
# ---- who lives here, from the top down
L = h.life
# the top street
L('FURFROU', 14, 8, 'walks', [(37, 8)], face='right', why='walks itself. The butler was let go, and it saw no reason to change the hour'); L('PERSIAN', 8, 7, 'sleeps', face='left', why='on the warmest step in the city, which is hers'); L('INDEEDEE', 33, 7, 'stands', face='down', why="keeps the apartment house's door, and has never had to touch it")
L('MACHAMP', 75, 13, 'stands', face='left', why="the Skyport's porter: four trunks, four hands, and nobody has come to say where they go"); L('METANG', 81, 16, 'stands', face='down', why='one side of the carpet'); L('METANG', 89, 16, 'stands', face='down', why='the other side of the carpet')
# the hill: the queue, and the people it annoys
L('YAMPER', 13, 27, 'sleeps', face='up', why='first in the queue since last night'); L('PACHIRISU', 14, 27, 'stands', face='up', why='second, and wide awake'); L('EMOLGA', 14, 29, 'stands', face='left', why='third. Has let nobody in'); L('SHINX', 13, 29, 'stands', face='right', why='says it was here before the Emolga')
L('TOXTRICITY', 18, 31, 'stands', face='down', why='playing to the queue, for money'); L('ELECTIVIRE', 9, 24, 'walks', [(10, 24), (10, 23), (9, 23)], face='left', why="the Gym's roadie: generator to stage door and back")
L('LITLEO', 26, 13, 'sleeps', face='down', why='in the yard under the cherry; belongs to a third floor')
# the plaza
L('SMEARGLE', 40, 21, 'stands', face='left', why='does your likeness in four minutes. The tail is not washed between customers'); L('MINCCINO', 52, 24, 'stands', face='up', why='has done this bench. Will do it again when somebody has sat on it'); L('CINCCINO', 38, 27, 'grazes', face='right', why='does the paving, a slab at a time, and has got this far since spring')
L('SNORLAX', 34, 16, 'sleeps', face='down', why='came for the lunch hour. Nobody has said which day'); L('SKWOVET', 36, 16, 'stands', face='left', why='going through what the Snorlax has not finished'); L('SKWOVET', 34, 19, 'bolts', face='up', why='the same, but it knows it is wrong')
L('BUTTERFREE', 36, 29, 'flies', [(33, 26), (37, 13), (33, 18)], face='left', why='does the beds in order'); L('CHATOT', 44, 11, 'flies', [(50, 11), (47, 14)], face='down', why='shouts the time of the next tram, which is a joke now')
L('SWANNA', 62, 16, 'swims', [(61, 21), (63, 24), (63, 17)], face='down', why="the garden's; she was here before the garden"); L('DUCKLETT', 61, 15, 'swims', [(61, 19), (63, 22), (63, 15)], face='down', why='hers'); L('DUCKLETT', 63, 14, 'swims', [(62, 18), (62, 21), (64, 16)], face='left', why='hers, and looking at the edge')
# the parade
L('LUDICOLO', 70, 36, 'walks', [(55, 36)], face='left', why='the front of the parade. It is rehearsing until somebody says go'); L('LOUDRED', 72, 36, 'walks', [(57, 36)], face='left', why='the band'); L('KRICKETUNE', 74, 36, 'walks', [(59, 36)], face='left', why='the other half of the band, and not speaking to the first half')
L('MANECTRIC', 25, 35, 'stands', face='right', why='pulls the breakdown trolley, and is looking at the tram as if it could')
# round the side of the Spire
L('GREEDENT', 68, 22, 'bolts', face='right', why='in among the canapes'); L('APPLETUN', 69, 19, 'sleeps', face='left', why='is the dessert trolley')
# Market Street
L('HERDIER', 42, 46, 'sleeps', face='up', why='tied to nothing outside the Arcade, and staying'); L('FIDOUGH', 51, 48, 'stands', face='left', why='rising'); L('DACHSBUN', 52, 47, 'stands', face='left', why="the baker's: sits by the stall and is better than a sign")
L('GARBODOR', 75, 45, 'stands', face='down', why='the bins. It does not empty them, it is where they go'); L('MEOWTH', 14, 42, 'bolts', face='right', why='knows the day the fish boxes come out')
L('MAGIKARP', 62, 43, 'swims', [(62, 41), (62, 45)], face='up', why='has been told what happens to a Magikarp that gets up a waterfall, and there are only three of them')
# South Walk, and off the end of it
L('GROWLITHE', 11, 57, 'stands', face='left', why='at the West Gate, to see who has come'); L('SENTRET', 42, 59, 'stands', face='down', why='on its tail at the rail, looking at Nadir'); L('HOPPIP', 52, 63, 'flies', [(30, 66), (14, 69), (36, 70), (62, 66)], face='left', why='went over the edge on purpose'); L('SKIPLOOM', 58, 64, 'flies', [(40, 68), (24, 70), (50, 69)], face='left', why='went after it')
L('NOIBAT', 20, 69, 'flies', [(34, 70), (52, 69), (70, 70), (44, 68)], face='right', why='lives under the city and only knows its feet')
# the landing
L('MORPEKO', 90, 60, 'stands', face='up', why='at the noodle cart, before it opens, every day'); L('TRUBBISH', 89, 54, 'stands', face='left', why='what comes down the steps from the market'); L('ZIGZAGOON_1', 90, 55, 'grazes', face='left', why='doing the crates before the Trubbish thinks of it')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
