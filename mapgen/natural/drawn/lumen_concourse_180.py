"""Lumen City: the Concourse (180).

ONE SENTENCE   The whole city is one staircase facing south, and whoever could pay built higher than the street behind them: you look up a street and see the tops of the next one down.
THE BIG THING  The drop, and the Long Stair that goes down to it: from the Council's steps through the plaza, over the trams, through Market Street and out to the rail, dead straight, with the Arcade on one
               side of it.  The garden stream goes down the same steps, and off the edge.
BUILT OF       Glass, steel and pale stone, in blocks, with a street on every side of them.  Nobody here has a garden but the Council, the Spire and the top street.  Towers of glass where the money is; flat
               roofs with a tank and a chimney on them where it's made; lit signs where it's spent.  Nothing has a pitched roof but the Lab, that was here first.
ITS OWN        The Meridian Spire: the broadcasting station with its two dishes, and a glass tower on its back that goes up out of sight.
WHO            From the top: people who have somebody to open the door; the broadcast quarter and its queue; everybody, in the plaza; shoppers; people who live over shops; and people going down to the
               Lowlight, by a stair with a wall on both sides of it that nobody mentions.
SMALL PLACES   1. the queue for the Exhibition, that's been outside the Gym since last night and has tents, in front of a hotel that none of them are staying at   2. the tram that stopped for a parade that
               hasn't come   3. the kitchen end of the gala, round the side of the Spire where the carpet doesn't show   4. the bins at the blind end of Market Street, and who dines there   5. the lawn of the
               plaza at lunchtime   6. where the stream goes over   7. the residents' garden on the top street: hedges, a lock, and nobody in it
MARKET DAY     The stalls stand down both sides of Market Street, which is why it's that wide.  The plaza is for the Year of Light: bandstand, stalls round the egg, and the fountain on.
12 the top street, 9 the plaza, the Gym's street and the trams, 7 the market, 5 South Walk and the landing, 0 the air."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
STEPS['marble'] = tuple(K.P1('lm_stair_' + e) for e in 'lmr')
d = Canvas(96, 72, '.'); A = lambda k, *p: d.area(k, *p); V = lambda *p: d.area('_', *p); Q = lambda *p: d.area('+', *p); I = lambda *p: d.area('~', *p)
def B(k, x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = k                                                # a street is ruled with a ruler; so are these
# ---- the top street, and the residents' garden on it
B('_', 0, 0, 60, 8); B('.', 11, 1, 24, 5); B('_', 64, 0, 72, 8); B('_', 72, 0, 92, 16)
# ---- the Gym's street and its square, the Avenue down the side of it, and the service lane behind the Spire
B('_', 0, 11, 29, 31); B('_', 26, 0, 29, 31); B('_', 30, 23, 31, 26); B('_', 30, 28, 34, 31); B('_', 65, 12, 92, 31)
# ---- the boulevard: pavement, carriageway, pavement; the Avenue that turns up out of it to the foot of the steps, and the Gym's street that turns out of that; and at the end of it the place where the cars would put you down for the carpet
B('_', 0, 32, 92, 38); B('=', 0, 33, 88, 36); B('=', 0, 24, 28, 25); B('=', 27, 12, 28, 33); B('=', 83, 32, 88, 37); B('_', 84, 38, 92, 46)
# ---- the plaza: an egg, with the fountain at the big end and the Founders at the small one, and what's left over is garden
Q((41, 12), (53, 12), (57, 15), (59, 20), (58, 24), (55, 28), (55, 33), (39, 33), (39, 28), (36, 24), (35, 19), (37, 15)); B('+', 44, 9, 50, 12); V((31, 23), (36, 22), (37, 26), (32, 26)); V((58, 26), (62, 27), (62, 32), (56, 32))
# ---- Market Street, a step down; South Walk, another
B('_', 0, 39, 83, 48); B('_', 0, 49, 83, 58)
# ---- the lip, and the end of the Long Stair in the middle of it
A('.', (0, 59), (84, 59), (84, 62), (0, 62)); B('_', 7, 59, 11, 61); B('.', 30, 59, 83, 61); A('_', (70, 58), (80, 58), (80, 60), (77, 62), (72, 62), (70, 60)); A('_', (41, 58), (54, 58), (54, 60), (52, 62), (43, 62), (41, 60))
# ---- the landing, that belongs to the people down the steps
B('-', 84, 47, 95, 62); A(';', (88, 51), (91, 51), (92, 52), (96, 52), (96, 59), (92, 59), (89, 58), (88, 61), (86, 61), (86, 57), (88, 56))
# ---- the water: over the first wall, into the garden, under the trams, over the second, under the market, over the third, and off the edge
B('~', 61, 0, 63, 12); B('_', 61, 7, 63, 8); I((60, 13), (65, 13), (65, 20), (64, 25), (64, 32), (61, 32), (61, 27), (60, 22), (59, 17)); B('~', 61, 24, 63, 31); B('~', 61, 39, 63, 45); B('~', 61, 49, 63, 56); I((58, 59), (67, 59), (66, 61), (64, 62), (61, 62), (59, 61)); B('~', 61, 59, 63, 61)
B('v', 0, 62, 95, 71); B('~', 61, 59, 63, 66); B('_', 7, 59, 11, 62)
# ---- gardens let into the paving: the residents' pond, the Spire's pool, the walk along the east edge
B('~', 16, 2, 19, 3); A('.', (74, 24), (79, 25), (82, 26), (82, 31), (74, 31)); B('~', 76, 27, 79, 29); A('.', (88, 20), (93, 20), (93, 32), (88, 32)); A('.', (91, 32), (93, 32), (93, 47), (91, 47)); A('.', (84, 38), (88, 38), (88, 45), (84, 45)); B('.', 19, 51, 21, 56)
COVER = d.text() + """
// the residents' hedge, clipped, with no way in that you can see
1| 11 h*14
5| 11 h*14
2-4| 11 h
2-4| 24 h
// and the plaza's, along the Avenue
13-21| 30 h
"""
KEY = {}
h = Sketch(96, 72, 60, rock('chalk'), "0-71| 0", COVER, KEY, wood=['tr_oak2', 'tr_oak', 'tr_oak2'], water=('auto', 'Still water', 'rejuvenation'), steps='marble')
h.ridges = True; on = lambda k: np.isin(h.c, list(k))
h.road(('street', 'pale'), on('_=')); h.road(('street', 'warm'), on('+')); h.road(('street', 'slate'), on('='))
# ---- the stair the city is.  12 the top street, 9 the plaza, the Gym's street and the trams, 7 the market, 5 South Walk, 3 the landing, 0 the air
edge(h, 12, (0, 9), (72, 17)); edge(h, 11, (0, 10), (72, 18)); edge(h, 10, (0, 11), (72, 19))
edge(h, 9, (0, 39), (84, 47)); edge(h, 8, (0, 40), (84, 48)); edge(h, 7, (0, 49)); edge(h, 6, (0, 50))
edge(h, 5, (0, 62), (4, 63), (15, 62), (33, 61), (41, 62), (54, 61), (57, 62), (69, 63), (80, 62)); edge(h, 4, (0, 63), (4, 64), (16, 63), (32, 62), (40, 63), (69, 64), (81, 63)); edge(h, 3, (0, 65), (17, 64), (30, 63), (39, 64), (70, 65), (82, 64))
edge(h, 2, (0, 66), (19, 65), (28, 64), (40, 65), (71, 66), (83, 65), (88, 71)); edge(h, 1, (0, 67), (21, 66), (27, 65), (41, 66), (72, 67), (84, 66), (88, 71))
for i in range(4): h.raise_(16 - i, h.box(43 - i, 0, 51 + i, 2 + i))                                   # the Council's stair
for i in range(3): h.raise_(15 - i, h.box(72 - i, 0, 77 + i, 1 + i))                                   # the Skyport's
a = h.ht[:, 92].copy()
for i in (1, 2, 3): h.ht[i:51, 92 + i] = np.minimum(h.ht[i:51, 92 + i], np.maximum(a[:51 - i] - i, 5)); h.ht[:i, 92 + i] = a[0] - i     # the east side of the plateau
h.settle()
# the Long Stair is the widest in the city and it's the same width all the way down
for x, y, w, n in ((44, 2, 7, 4), (44, 9, 7, 3), (44, 39, 7, 2), (44, 49, 7, 2), (73, 1, 4, 3), (84, 17, 3, 3), (75, 17, 3, 3), (26, 9, 4, 3), (16, 39, 3, 2), (64, 39, 2, 2), (16, 49, 3, 2), (64, 49, 2, 2), (88, 47, 3, 4)): h.flight(x, y, w, n, 'marble')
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
h.late = late; _brush = h.brush
def brush(L, ts):
    _brush(L, ts)                                                                                      # where a house and a thing stand on the kerb together the slab goes underneath, not the lawn
    fam_ = [(s, s + 51) for s in SLABS.values()]; lawn = {t for r in K.SH_GRASS for t in r}
    for k, n in (('_', 'pale'), ('=', 'slate'), ('+', 'warm')):
        for y, x in np.argwhere(on(k)):
            if L[0, y, x] in lawn and not any(a <= L[z, y, x] < b for z in (1, 2) for a, b in fam_): L[0, y, x] = SLABS[n]
h.brush = brush
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
# ---- the Spire.  The station stands in front with its dishes; the glass goes up behind it, and the two shoulders stop where the middle doesn't
def glass(x, y, rows):
    """some floors of the glass tower, one under another, laid under whatever stands in front of it"""
    S = K.STAMPS['glass_tower']['layers']
    for j, q in enumerate(rows):
        for i in range(5):
            if y + j >= 0: h.raws += [(1, x + i, y + j, max(S[z][q][i] for z in range(3))), (2, x + i, y + j, 0)]
glass(78, 1, [0, 1, 5, 6, 7, 8, 9, 13, 14, 15]); glass(88, 1, [0, 1, 5, 6, 7, 8, 9, 13, 14, 15]); glass(83, 0, [9, 10, 11, 12, 7, 8, 9, 10, 11])
part(h, 'neo_lab', 82, 5, range(8)); S_ = K.STAMPS['neo_lab']['layers']
h.raws = [q for q in h.raws if not (q[0] == 2 and q[3] == 0 and 82 <= q[1] <= 88 and 5 <= q[2] <= 12)]
# ---- the glass that isn't the Spire, each with its own number of floors
h.put('glass_tower', 0, -9); h.put('glass_tower', 5, -10)                                              # the top street's pair: you can't see where they stop either, but they do
part(h, 'glass_tower', 18, 12, [0, 1, 5, 6, 7, 8, 9, 10, 13, 14, 15]); part(h, 'glass_tower', 67, 23, [0, 1, 5, 6, 7, 8, 13, 14, 15]); part(h, 'glass_tower', 79, 40, [0, 1, 2, 5, 6, 7, 8, 9, 10, 13, 14, 15]); h.put('glass_tower', 74, 41)
# ---- the rest of it
for n, x, y in (('dp67', 32, 6), ('ap_club', 38, 6), ('ap_club', 55, 6), ('ap_bluehall', 67, 6),                                        # the top street: the Apartment House, the Council's two lodges, the Skyport's booking hall
                ('neo_hotel', 5, 22), ('ap_arcade', 14, 22), ('dp57', 22, 30), ('ga20', 68, 18),                                   # the hotel, the Gym, the corner shop; the Spire's kitchens
                ('ga20', 3, 45), ('hg44', 9, 45), ('ap_club', 20, 45), ('ap_pcred', 25, 45), ('ap_bluehall', 32, 45), ('neo_mart', 40, 45), ('hg97', 53, 45), ('ap_club', 58, 45), ('dp73', 69, 45),      # Market Street
                ('ap_capsule', 5, 56), ('sh_hospital', 12, 56), ('ap_school', 25, 56), ('dp57', 32, 56), ('ap_club', 38, 56), ('ga20', 55, 56), ('dp67', 69, 56), ('hg44', 81, 56)): h.house(n, x, y)   # South Walk
for x, y in ((58, 1), (23, 17), (13, 40)): h.put('ap_stallhouse', x, y)                                # one room wide, where a house wouldn't go
# the lines on the doors.  Nobody lives behind any of these; the plates are on whichever door they fit, and an office has more than one
SIGNS = {'Door plate %d' % n: at for n, at in {
    4: (2, 6), 5: (7, 6), 16: (6, 6), 0: (38, 6), 1: (39, 6), 6: (55, 6), 2: (59, 6), 7: (67, 6),
    11: (5, 22), 13: (20, 22), 14: (19, 22), 10: (24, 22), 9: (22, 30), 15: (68, 18), 12: (69, 31), 21: (70, 31),
    18: (3, 45), 19: (9, 45), 20: (14, 45), 17: (20, 45), 23: (32, 45), 22: (58, 45), 25: (59, 45), 27: (69, 45),
    26: (32, 56), 24: (38, 56), 8: (55, 56), 28: (69, 56), 29: (76, 56), 30: (75, 56), 31: (81, 56), 3: (39, 56)}.items()}
h.knock = list(SIGNS.values())
h.put('lm_fountain', 43, 13); h.put('lm_statue', 45, 26)
S = K.STAMPS['lm_sun']['layers'][0]; h.raws += [q for j in range(5) for i in range(5) for q in ((0, 44 + i, 20 + j, int(S[j][i])), (1, 44 + i, 20 + j, 0))]
for x in range(0, 82): h.raws += [(0, x, 33, 0), (1, x, 33, K.P1('lm_track_h'))]
# the stream leaves
for y in range(67, 72): h.raws += [(0, x, y, RC.vauto('rejuvenation', 'Waterfall', 0)) for x in (61, 62, 63)]
for y in range(0, 50): h.raws += [(0, 95, y, K.P1('lm_deep%d' % ((y * 5) % 6))), (1, 95, y, 505), (2, 95, y, 0)]
for y in (47, 48, 49, 50): h.raws += [(0, x, y, K.SH_GRASS[y % 2][x % 2]) for x in (94,)]
# ---- trees by hand: the residents', who've never sat under them; the plaza's, which were here before the plaza; the lip's
for n, x, y in (('tr_pink', 12, 2), ('tr_pink', 20, 2), ('tr_oak2', 32, 14), ('tr_oak', 35, 13), ('tr_oak2', 31, 18), ('tr_oak', 33, 20), ('tr_oak2', 55, 12), ('tr_oak', 56, 15), ('tr_oak', 35, 28), ('tr_oak', 14, 59), ('tr_oak2', 20, 59), ('tr_oak', 23, 59), ('tr_oak2', 29, 59), ('tr_oak', 32, 59), ('tr_oak2', 36, 59), ('tr_oak2', 55, 59),
                ('tr_oak', 67, 59), ('tr_oak2', 80, 60), ('tr_oak2', 90, 21), ('tr_oak', 88, 24), ('tr_oak2', 90, 27), ('tr_oak', 91, 34), ('tr_oak2', 90, 40), ('tr_oak', 84, 41), ('tr_pink', 19, 52), ('tr_oak2', 1, 59)): h.tree(n, x, y)
# ---- beds: under the plaza's trees, round the Spire's pool, along the lip
F = {'r': (5630, 5642), 'm': (5638, 5650, 5646), 'p': (5639, 5651), 'b': (4939,), 'w': (4941,), 'v': (5658, 5646)}
def bed(k, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile(F[k][(x + y) % len(F[k])], (x, y))
bed('v', 33, 17, 35, 18); bed('w', 37, 13, 38, 13); bed('b', 57, 24, 59, 25); bed('m', 32, 27, 34, 27); bed('r', 88, 30, 91, 31); bed('r', 74, 31, 81, 31); bed('p', 16, 60, 18, 61); bed('w', 25, 61, 27, 61); bed('m', 68, 61, 69, 62); bed('b', 57, 61, 58, 61); bed('v', 85, 38, 86, 39); bed('r', 12, 60, 13, 61); bed('b', 3, 61, 5, 61); bed('w', 15, 4, 20, 4); bed('m', 19, 55, 21, 55)
# ---- the arc lamps.  Two rows of them down the boulevard, because that's what the city is for; anywhere else, one to a stair
for x in (4, 12, 37, 57, 66, 74, 81): h.put('lm_arclamp', x, 30)
for x in (8, 20, 28, 36, 51, 60, 66, 79): h.put('lm_arclamp', x, 36)
P(*[('lm_arclamp', x, y) for x, y in ((43, 6), (51, 6), (42, 13), (54, 13), (25, 6), (30, 6), (25, 21), (26, 29), (43, 36), (43, 46), (51, 46), (43, 41), (51, 41), (15, 46), (66, 46), (51, 55), (43, 55), (72, 14), (78, 14), (72, 3), (39, 20), (55, 21), (41, 29), (53, 29), (91, 44), (57, 57), (70, 57))])
P(('topiary', 10, 4), ('topiary', 25, 3), ('topiary', 42, 5), ('topiary', 52, 5), ('lm_bannerlamp', 37, 21), ('lm_bannerlamp_w', 82, 14), ('lm_bannerlamp_w', 88, 14), ('lm_bannerlamp_w', 82, 20), ('lm_bannerlamp_w', 82, 28), ('lm_bannerlamp_w', 88, 28))
# ---- who can go up, and who can't
ink(2, 'lm_railing_w', (44, 6)); ink(2, 'lm_railing_m', *[(x, 6) for x in range(45, 50)]); ink(2, 'lm_railing_e', (50, 6)); P(('lm_news', 49, 6), ('lm_news', 76, 4), ('lm_news', 87, 45))
ink(2, 'lm_railing_m', (83, 57), (83, 58), (83, 59)); h.tile('lm_bollard', (83, 60), (83, 61))
for x0, x1, y in ((7, 11, 63), (41, 53, 62), (71, 76, 62)): ink(2, 'lm_railing_m', *[(x, y) for x in range(x0, x1 + 1) if h.ht[y, x] == 5])
ink(2, 'lm_railing_m', (61, 61), (62, 61), (63, 61), (60, 61), (64, 61))                                     # nobody swims off the end of the city
h.tile('lm_bollard', *[(95, y) for y in (51, 59, 60, 61)]); ink(2, 505, *[(95, y) for y in range(62, 72)])                                      # the way down to the Lowlight is rows 52 to 58 and no wider, as it always was
# ---- the carpet
for y in [*range(13, 17), *range(20, 32)]:
    for x, k in ((84, 'w'), (85, 'c'), (86, 'e')): ink(1, 'lm_carpet_' + ({'w': 'nw', 'c': 'n', 'e': 'ne'}[k] if y == 20 else {'w': 'sw', 'c': 's', 'e': 'se'}[k] if y in (16, 31) else k), (x, y))
h.tile('lm_bollard', (83, 22), (87, 22), (83, 25), (87, 25), (83, 28), (87, 28), (83, 31), (87, 31))
# ---- the kitchen end of the gala
P(('pf_wagon', 65, 20), ('hb_crates4', 66, 23), ('hb_boxes', 70, 20), ('hb_barrel2', 72, 20), ('hb_barrel2', 73, 21), ('lm_steam0', 71, 18), ('hb_keg', 72, 23))
# the relay the lineman is at
P(('lm_pylon', 78, 20)); h.tile('lm_cable_h', (80, 23), (81, 23)); h.tile('cv_tools', (79, 24))
# ---- the Skyport's luggage
P(('hb_boxes2', 72, 9), ('hb_boxes', 74, 11), ('lm_junk0', 73, 11), ('lm_junk0', 76, 12), ('lm_bench', 77, 15), ('lm_bench', 74, 15))
# ---- the yard behind the Gym, where the noise comes from
P(('lm_gen', 11, 15), ('lm_gen', 13, 15), ('lm_pylon', 15, 13), ('hb_boxes', 11, 12)); h.tile('lm_cable_h', *[(x, 17) for x in range(12, 17)])
# ---- the Gym's square: the queue, and the hotel's terrace that looks at it
P(('umbrella', 0, 26), ('wr_tent_b', 7, 27), ('wr_tent_r', 16, 27), ('lm_holo', 11, 27), ('hb_keg', 10, 30), ('lm_bench', 17, 30), ('lm_planter', 4, 31), ('topiary', 10, 21)); h.tile('lm_bollard', (16, 26), (16, 28), (16, 30))
# ---- the plaza: the stalls stand round the edge, and there's a bench wherever you can see the water from
P(('lm_stall_a', 36, 18), ('lm_stall_c', 37, 24), ('lm_stall_b', 55, 18), ('lm_stall_a', 54, 25), ('lm_bench', 40, 13), ('lm_bench', 50, 12), ('lm_bench', 41, 25), ('lm_bench', 51, 22), ('lm_topiary', 42, 26), ('lm_topiary', 49, 26), ('lm_topiary', 40, 31), ('lm_topiary', 54, 31), ('lm_news', 60, 27), ('lm_kiosk', 57, 27), ('lm_bench', 58, 30))
# ---- the boulevard: three trams, nose to tail, for a parade
P(('lm_tram', 26, 32), ('lm_tram', 19, 32), ('lm_tram', 70, 32), ('lm_shelter', 31, 30), ('lm_clock', 83, 31), ('lm_tree', 10, 36), ('lm_tree', 31, 36), ('lm_tree', 55, 36), ('lm_tree', 69, 36), ('lm_bench', 13, 38), ('lm_bench', 33, 38), ('lm_bench', 57, 38), ('lm_news', 35, 37), ('pf_barricade', 1, 38), ('pf_barricade', 5, 38), ('pf_barricade', 52, 38), ('pf_barricade', 62, 38))
h.tile('lm_bollard', (82, 33)); h.tile('lm_grate', (74, 38), (75, 38)); ink(0, 'lm_grate', (74, 38), (75, 38)); ink(1, 0, (74, 38), (75, 38))
# ---- Market Street, and the bins at the blind end of it
P(('lm_stall_a', 4, 47), ('lm_stall_c', 9, 47), ('lm_stall_b', 37, 47), ('lm_stall_c', 53, 47), ('lm_noodles', 58, 47), ('hb_boxes', 36, 44), ('hb_barrel2', 28, 44), ('hb_barrel2', 73, 44), ('hb_keg', 73, 43),
  ('lm_tree', 44, 42), ('lm_tree', 49, 42), ('lm_bench', 44, 46), ('lm_bench', 49, 46), ('lm_planter', 46, 48), ('lm_planter', 48, 48))              # the foot of the Long Stair: two trees, two benches, and you sit and watch who comes out of the Arcade
# ---- South Walk and the lip
P(('lm_viewer', 8, 60), ('lm_viewer', 11, 60), ('lm_viewer', 47, 60), ('lm_viewer', 75, 60), ('lm_bench', 43, 60), ('lm_bench', 50, 60), ('lm_bench', 72, 60), ('lm_bench', 78, 60), ('lm_bench', 26, 60), ('hb_boxes', 59, 56), ('lm_bench', 19, 54), ('lm_tree', 42, 52), ('lm_tree', 42, 55), ('lm_tree', 50, 52), ('lm_tree', 50, 55))                    # the last of the Long Stair has trees down both sides
# ---- the walk along the east edge
P(('lm_bench', 88, 34), ('lm_viewer', 92, 38), ('lm_bench', 90, 43), ('lm_topiary', 87, 40))
# ---- the landing.  Same stone, no lamps that work
h.house('hg110', 86, 56); P(('lm_lift', 84, 58)); P(('lm_noodles', 89, 58), ('lm_arclamp_off', 92, 53), ('lm_arclamp_off', 87, 58), ('hb_barrel2', 91, 54), ('lm_steam0', 91, 51), ('lm_junk0', 92, 57), ('lm_junk3', 92, 58), ('lm_vent', 91, 53)); h.tile('lm_wear3', (89, 56), (90, 60), (87, 61))
# ---- where one city turns into the other.  Over the landing the plateau is faced in the brick the Lowlight sees all day; at the south end the chalk stops against a pier of it, and after that it's their rock
for y, x in np.argwhere((on('-;') | h.box(86, 62, 95, 71)) & (h.ht > 0) & (np.arange(72)[:, None] > 50)): ink(0, 'lm_road%d' % ((x * 3 + y) % 2) if h.c[y, x] == ';' else 'lm_low%d' % ((x * 5 + y * 3) % 3), (int(x), int(y)))
def brick(xs, top, foot, rail):
    for x in xs:
        for y in range(top, foot + 1): ink(0, 'lm_low0', (x, y)); ink(1, 'qy_lipm%d' % (x % 2) if y == top else 'qy_f%dm%d' % (2 if y == foot else 1, (x + y) % 2), (x, y)); ink(2, (K.P1('qy_rail_m') if rail else 505) if y == top else 0, (x, y))
brick((84, 85, 86, 87, 91, 92, 93, 94, 95), 47, 50, True); brick((84, 85), 62, 66, False); ink(2, 'cv_walllamp', (87, 49), (91, 49), (94, 49))
h.house('hg110', 93, 71)
# ---- who lives here, from the top down
L = h.life
# the top street
L('FURFROU', 14, 8, 'walks', [(37, 8)], face='right', why='walks itself. The butler was let go, and it saw no reason to change the hour'); L('PERSIAN', 8, 7, 'sleeps', face='left', why='on the warmest step in the city, which is hers'); L('INDEEDEE', 33, 7, 'stands', face='down', why="keeps the apartment house's door, and has never had to touch it")
L('MACHAMP', 75, 13, 'stands', face='left', why="the Skyport's porter: four trunks, four hands, and nobody has come to say where they go"); L('METANG', 81, 16, 'stands', face='down', why='one side of the carpet'); L('METANG', 89, 16, 'stands', face='down', why='the other side of the carpet')
# the hill: the queue, and the people it annoys
L('YAMPER', 13, 27, 'sleeps', face='up', why='first in the queue since last night'); L('PACHIRISU', 14, 27, 'stands', face='up', why='second, and wide awake'); L('EMOLGA', 14, 29, 'stands', face='left', why='third. Has let nobody in'); L('SHINX', 13, 29, 'stands', face='right', why='says it was here before the Emolga')
L('TOXTRICITY', 18, 31, 'stands', face='down', why='playing to the queue, for money'); L('ELECTIVIRE', 12, 24, 'walks', [(18, 24)], face='right', why="the Gym's roadie: tent to stage door and back")
L('LITLEO', 24, 26, 'sleeps', face='down', why='on the wall by the corner shop; belongs to a third floor')
# the plaza
L('SMEARGLE', 40, 21, 'stands', face='left', why='does your likeness in four minutes. The tail is not washed between customers'); L('MINCCINO', 52, 24, 'stands', face='up', why='has done this bench. Will do it again when somebody has sat on it'); L('CINCCINO', 38, 27, 'grazes', face='right', why='does the paving, a slab at a time, and has got this far since spring')
L('SNORLAX', 34, 16, 'sleeps', face='down', why='came for the lunch hour. Nobody has said which day'); L('SKWOVET', 36, 16, 'stands', face='left', why='going through what the Snorlax has not finished'); L('SKWOVET', 34, 19, 'bolts', face='up', why='the same, but it knows it is wrong')
L('BUTTERFREE', 36, 29, 'flies', [(33, 26), (37, 13), (33, 18)], face='left', why='does the beds in order'); L('CHATOT', 44, 11, 'flies', [(50, 11), (47, 14)], face='down', why='shouts the time of the next tram, which is a joke now')
L('SWANNA', 62, 16, 'swims', [(61, 21), (63, 24), (63, 17)], face='down', why="the garden's; she was here before the garden"); L('DUCKLETT', 61, 15, 'swims', [(61, 19), (63, 22), (63, 15)], face='down', why='hers'); L('DUCKLETT', 63, 14, 'swims', [(62, 18), (62, 21), (64, 16)], face='left', why='hers, and looking at the edge')
# the parade
L('LUDICOLO', 70, 36, 'walks', [(55, 36)], face='left', why='the front of the parade. It is rehearsing until somebody says go'); L('LOUDRED', 72, 36, 'walks', [(57, 36)], face='left', why='the band'); L('KRICKETUNE', 74, 36, 'walks', [(59, 36)], face='left', why='the other half of the band, and not speaking to the first half')
L('MANECTRIC', 25, 34, 'stands', face='right', why='pulls the breakdown trolley, and is looking at the tram as if it could')
# round the side of the Spire
L('GREEDENT', 69, 22, 'bolts', face='right', why='in among the canapes'); L('APPLETUN', 69, 19, 'sleeps', face='left', why='is the dessert trolley')
# Market Street
L('HERDIER', 42, 46, 'sleeps', face='up', why='tied to nothing outside the Arcade, and staying'); L('FIDOUGH', 47, 42, 'stands', face='down', why='rising'); L('DACHSBUN', 47, 44, 'stands', face='down', why="the baker's, on its morning off: sits at the foot of the Long Stair and is better than a sign")
L('GARBODOR', 73, 46, 'stands', face='down', why='the bins. It does not empty them, it is where they go'); L('MEOWTH', 36, 46, 'bolts', face='up', why='knows the day the fish boxes come out')
L('MAGIKARP', 62, 43, 'swims', [(62, 41), (62, 45)], face='up', why='has been told what happens to a Magikarp that gets up a waterfall, and there are only three of them')
# South Walk, and off the end of it
L('GROWLITHE', 8, 57, 'stands', face='left', why='at the West Gate, to see who has come'); L('SENTRET', 42, 59, 'stands', face='down', why='on its tail at the rail, looking at Nadir'); L('HOPPIP', 52, 63, 'flies', [(30, 66), (14, 69), (36, 70), (62, 66)], face='left', why='went over the edge on purpose'); L('SKIPLOOM', 58, 64, 'flies', [(40, 68), (24, 70), (50, 69)], face='left', why='went after it')
L('NOIBAT', 20, 69, 'flies', [(34, 70), (52, 69), (70, 70), (44, 68)], face='right', why='lives under the city and only knows its feet')
# the landing
L('MORPEKO', 90, 60, 'stands', face='up', why='at the noodle cart, before it opens, every day'); L('TRUBBISH', 89, 54, 'stands', face='left', why='what comes down the steps from the market'); L('ZIGZAGOON_1', 90, 55, 'grazes', face='left', why='doing the crates before the Trubbish thinks of it')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
