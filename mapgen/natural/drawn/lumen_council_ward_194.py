"""Lumen City: the Council Ward (194).

ONE SENTENCE   The six founding houses live round a lake on the top of a hill, and not one of them has ever asked what keeps it there.
THE BIG THING  The lake.  It fills the middle of the ward, the Orrery stands out in it on a round of its own, and every house has the front windows on it.  It's the top of the city's water: out at the
               south-east corner, over the wall, and down through the Concourse.
WHO            The Houses, who don't call on each other; their gardeners, who do.  Everything here is somebody's, and has been brushed.
SMALL PLACES   1. the Orrery, and the bronze hour it gives   2. a tea laid on the lawn for people who are still in session   3. two families' Furfrou, out at the same time and not looking at each other
               4. behind the last hedge: the pumps
BUILT OF       What the rest of Lumen's built of (Lantern's Concourse): glass and steel, blocks, flat roofs, and the pillared front that means the Council.  Each House has built what its motto says.  (Ford, 2027-01-02)
8 the Hall, 5 the lake, 3 the gate, and the city below it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
STEPS['marble'] = tuple(K.P1('lm_stair_' + e) for e in 'lmr')
d = Canvas(48, 40, '.'); A = lambda k, *p: d.area(k, *p); W = lambda *p: d.area('#', *p, on='.')
def B(k, x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = k
# ---- the lake: it was a pond first, so it isn't the same both sides
A('~', (15, 19), (20, 19), (21, 31), (17, 30), (14, 27), (13, 23)); A('~', (26, 19), (32, 19), (35, 21), (35, 28), (32, 30), (27, 30), (25, 26))
B('~', 34, 26, 36, 37); B('~', 36, 36, 40, 37); B('~', 38, 38, 40, 39)
# ---- the way through it, and the round the Orrery stands on
A('+', (20, 13), (29, 13), (29, 19), (27, 21), (29, 24), (29, 28), (27, 31), (27, 34), (21, 34), (21, 31), (19, 28), (19, 24), (19, 19)); B('+', 18, 9, 29, 13); B('+', 21, 34, 27, 39)
# ---- the walk round it
B('_', 4, 9, 47, 9); B('_', 4, 17, 33, 18); B('_', 33, 17, 42, 18); B('_', 41, 17, 42, 33); B('_', 35, 24, 47, 25); B('_', 6, 24, 12, 25); A('_', (12, 24), (13, 27), (16, 31), (21, 32), (21, 34), (14, 34), (10, 30), (10, 25)); B('_', 27, 31, 47, 33); B('_', 4, 23, 6, 27)
W((4, -1), (49, -1), (49, 3), (45, 2), (36, 3), (29, 2), (18, 3), (14, 2), (6, 2), (4, 4))                    # a wood at the back, so that the Hall has nothing behind it but trees
COVER = d.text(); KEY = {}
h = Sketch(48, 40, 60, rock('chalk'), "0-39| 0", COVER, KEY, wood=['tr_oak2', 'tr_oak', 'tr_oak2'], water=('auto', 'Still water', 'rejuvenation'), steps='marble')
h.ridges = True; on = lambda k: np.isin(h.c, list(k)); h.road(('street', 'pale'), on('_')); h.road(('street', 'warm'), on('+'))
edge(h, 8, (0, 14)); edge(h, 7, (0, 15)); edge(h, 6, (0, 16)); edge(h, 5, (0, 34), (41, 36)); edge(h, 4, (0, 35), (41, 37)); edge(h, 3, (0, 38)); edge(h, 2, (0, 39))
a = h.ht[:, 4].copy()
for i in (1, 2, 3): h.ht[:, 4 - i] = np.minimum(h.ht[:, 4 - i], a - i)
h.ht[:, 0] = h.ht[:, 1]; h.settle()
for y in (14, 15, 16, 34, 35, 38, 39): h.wet[y] &= np.isin(np.arange(48), (34, 35, 36, 38, 39, 40))
h.flight(22, 14, 5, 3, 'marble'); h.flight(22, 34, 5, 2, 'marble'); h.flight(22, 38, 5, 2, 'marble')
SLABS = {k: themes.TINT['street_' + k][0] for k in ('pale', 'warm')}; _late = h.late
def late(L):
    """where the paving is whole it goes on the bottom, so that two things can stand on one slab"""
    for y, x in np.argwhere(on('_+')):
        v = int(L[1, y, x])
        if any(v == s or s + 48 <= v < s + 51 for s in SLABS.values()): L[0, y, x], L[1, y, x] = v, 0
    _late(L)
h.late = late
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
for y in range(40): ink(0, 'lm_deep%d' % ((y * 5) % 6), (0, y)); ink(1, 505, (0, y)); ink(2, 0, (0, y))
# ---- the Hall: a lit front with a lodge on each hand, the pair of the two at the foot of the stair, and the offices going up behind it in glass
h.clear(21, 0, 27, 4); S_ = K.STAMPS['glass_tower']['layers']; h.raws += [(1, 22 + i, j, max(S_[z][q][i] for z in range(3))) for j, q in enumerate((0, 1, 5, 6, 7)) for i in range(5)]
h.raws += [(0, 22 + i, 4, K.SH_GRASS[0][i % 2]) for i in range(5)]
for n, x, y in (('ap_club', 18, 8), ('ap_bluehall', 24, 8), ('ap_club', 29, 8),
                ('dp67', 35, 8), ('hg97', 41, 8),                                                      # Halcyon, with breakfast on the roof, to have the first light; Calder's offices
                ('ap_capsule', 9, 23), ('ap_club', 38, 23), ('ap_club', 45, 32)): h.house(n, x, y)     # Calder again, the low white one by the water; Vance; Sallow
part(h, 'glass_tower', 8, 1, [0, 1, 5, 6, 7, 13, 14, 15]); part(h, 'glass_tower', 43, 15, [0, 1, 5, 6, 7, 8, 13, 14, 15])      # Strade, in steel; and the one with its curtains drawn
h.put('ap_stallhouse', 38, 27)                                                                         # one room wide, where a House wouldn't go
SIGNS = {'House plaque 2_0': (35, 8)}; h.knock = [(35, 8), (41, 8), (9, 23), (38, 23), (45, 32)]          # the plates are on the doors, and the doors are locked
# ---- the outflow goes under the walk
def deck(t, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.raws += [(0, x, y, h.water if d.g[y, x] == '~' else K.SH_GRASS[y % 2][x % 2]), (1, x, y, K.P1(t)), (2, x, y, 0)]; h.clear(x, y, x, y)
deck('sb_m', 33, 31, 36, 33); ink(2, 'lm_railing_m', (34, 30), (35, 30), (36, 30), (38, 37), (39, 37), (40, 37))
# ---- the Orrery: a brass wheel five yards across, let into the ground, and the Founder in the middle of it telling it when
S = K.STAMPS['lm_sun']['layers'][0]
for j in range(5):
    for i in range(5): ink(0, int(S[j][i]), (22 + i, 24 + j)); ink(1, 0, (22 + i, 24 + j))
P(('lm_statue', 23, 25)); h.tile('lm_bollard', (21, 23), (27, 23), (21, 29), (27, 29))
for y in range(9, 14):
    for x, k in ((23, 'w'), (24, 'c'), (25, 'e')): ink(1, 'lm_carpet_' + ({'w': 'nw', 'c': 'n', 'e': 'ne'}[k] if y == 9 and x != 24 else {'w': 'sw', 'c': 's', 'e': 'se'}[k] if y == 13 else k), (x, y))
# ---- trees: a big one where a House wants not to see another
for n, x, y in (('tr_oak2', 4, 6), ('tr_oak', 4, 3), ('tr_oak2', 15, 6), ('tr_oak', 14, 3), ('tr_oak2', 45, 6), ('tr_oak', 45, 3), ('tr_oak2', 45, 11), ('tr_oak', 6, 29), ('tr_oak2', 4, 31), ('tr_oak', 8, 32), ('tr_oak2', 5, 35), ('tr_oak', 9, 35), ('tr_oak2', 13, 35), ('tr_oak', 17, 35), ('tr_oak2', 29, 35), ('tr_oak', 32, 35), ('tr_pink', 30, 21), ('tr_pink', 16, 32)):
    if (n, x, y) not in (('tr_oak2', 4, 6), ('tr_pink', 30, 21), ('tr_pink', 16, 32)): h.tree(n, x, y)
# ---- hedges: where one House stops
def hedge(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile(h.hedge[1 if x0 < x < x1 else 0 if x == x0 else 2], (x, y))
hedge(16, 9, 17, 10); hedge(16, 12, 17, 13); hedge(5, 13, 15, 13); hedge(30, 9, 31, 10); hedge(30, 12, 31, 13); hedge(32, 13, 46, 13); hedge(36, 10, 37, 12); hedge(7, 27, 8, 28); hedge(42, 34, 42, 34); hedge(44, 34, 44, 34); hedge(6, 37, 12, 37); hedge(16, 37, 19, 37); hedge(29, 37, 33, 37)
F = {'r': (5630, 5642), 'm': (5638, 5650, 5646), 'p': (5639, 5651), 'b': (4939,), 'w': (4941,), 'v': (5658, 5646)}
def bed(k, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile(F[k][(x + y) % len(F[k])], (x, y))
# every House has its own colour, and has written to the others about it
bed('b', 5, 10, 8, 10); bed('b', 5, 12, 7, 12); bed('p', 32, 10, 35, 10); bed('p', 32, 12, 33, 12); bed('r', 38, 10, 39, 10); bed('r', 42, 10, 46, 10); bed('r', 42, 12, 43, 12); bed('w', 4, 19, 5, 22); bed('v', 36, 27, 36, 30); bed('m', 7, 30, 8, 31); bed('b', 13, 19, 13, 20); bed('m', 14, 37, 15, 37)
P(('lm_bannerlamp', 20, 11), ('lm_bannerlamp', 28, 11), ('lm_news', 28, 35), ('lm_viewer', 5, 24), ('lm_arclamp', 21, 15), ('lm_arclamp', 27, 15), ('lm_arclamp', 11, 16), ('lm_arclamp', 41, 22), ('lm_arclamp', 20, 31), ('lm_arclamp', 28, 31), ('lm_arclamp', 12, 26), ('lm_arclamp', 40, 15), ('lm_topiary', 20, 18), ('lm_topiary', 28, 18), ('lm_topiary', 20, 36), ('lm_topiary', 27, 36),
  ('lm_bench', 23, 20), ('lm_bench', 25, 20), ('lm_bench', 29, 32), ('lm_bench', 18, 32), ('lm_bench', 36, 25), ('hb_boat2', 30, 24), ('hb_post1', 33, 28))
# ---- tea, for the Council, at four; the Council is still sitting
P(('lm_table', 10, 12), ('lm_table', 11, 12)); h.tile('mn_tea', (10, 12), (11, 12)); h.tile('mn_dch_right', (9, 12)); h.tile('mn_dch_left', (12, 12)); h.tile('mn_dch_down', (10, 11), (11, 11))
# ---- the pumps
P(('lm_gen', 45, 34)); h.tile('lm_gearbox', (47, 35)); h.tile('lm_cable_h', (44, 35))
# ---- who lives here
L = h.life
L('AEGISLASH', 19, 11, 'stands', face='down', why="the Hall's. There were two, and the other one was asked its opinion"); L('BRONZONG', 28, 26, 'stands', face='left', why='gives the hour when the Orrery points at it, and looks at the Founder in between')
L('SINISTEA', 13, 12, 'stands', face='left', why='tea is served'); L('POLTEAGEIST', 9, 10, 'stands', face='right', why='has been serving it for four hundred years'); L('ALCREMIE', 12, 10, 'stands', face='down', why='the cake')
L('ROSERADE', 35, 11, 'stands', face='left', why="does the pink House's beds, and thinks nothing of the red one's"); L('FLORGES', 40, 11, 'grazes', face='right', why="does the red House's beds, and thinks nothing of the pink one's"); L('LEAVANNY', 14, 12, 'stands', face='right', why='trims the hedge. Every leaf that comes off it is wearing something by the evening')
L('FURFROU', 30, 18, 'stands', face='left', why='out for its walk'); L('FURFROU', 33, 18, 'stands', face='right', why='also out for its walk. Neither has seen the other'); L('DELCATTY', 21, 21, 'sleeps', face='right', why='on the warm paving by the water, waiting for one of the orange ones to make a mistake')
L('SWANNA', 29, 21, 'swims', [(33, 23), (33, 27), (31, 27)], face='right', why='was here first; it is her pond'); L('GOLDEEN', 17, 21, 'swims', [(18, 25), (18, 29), (15, 25)], face='down', why='kept for the colour'); L('SEAKING', 30, 23, 'swims', [(30, 21), (33, 22), (32, 26)], face='right', why='kept for the colour, and has grown'); L('FEEBAS', 34, 28, 'swims', [(31, 28)], face='left', why='nobody can think how it got in, and it has been spoken to')
L('GARDEVOIR', 35, 31, 'stands', face='left', why='the nurse'); L('RALTS', 44, 25, 'stands', face='down', why='hers, and was told to stay where she could see it')
L('SKIDDO', 10, 31, 'grazes', face='down', why='mows the bank')
L('KLINKLANG', 46, 33, 'stands', face='down', why='the lake. If it stopped there would be a lawn here by Thursday'); L('SWABLU', 30, 6, 'flies', [(20, 3), (10, 5), (24, 14), (40, 6)], face='left', why='sits on roofs until it is taken for a cloud')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
