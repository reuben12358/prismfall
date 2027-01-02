"""Wyrmrest (460).
1. What it is: a town cut into one crag, for dragons.  Everybody who could fight went west three weeks ago, so what's at home is the too old, the too young, and one who's afraid of heights.  Count the lit doors.
2. The one big thing: the crag.  It comes up out of the wood on three sides, a peak at the back with the Weighing Hall against it, and under the Hall the Face: six lines of black rock with roosts cut through it,
   the way another town has a high street.  The lines close up under the Hall and part either side of it into shelves, and people live on what the dragons didn't want.
3. What they live on: heat.  It's in the rock.  The snow doesn't lie in front of a roost that's in use, and the tarn never froze.  People bring mutton and get left alone.
   What hangs out to dry: harness, and nobody's taken it in.
   Off the south edge there's nothing: that's Wyrmrest's sky (Core 037), with the first wyrm's spine lying across it.
4. Where everybody passes: the fire in front of the mead-hall.  Where the town gives up: the south edge, where it just drops away, and the row of perches out on the end with nobody on them.
Heights: 0 the air, 3 the gate yard and the tarn, 6 the street, 9 the shelves, 12 the wall, 15 the Hall, the peak above that.
WHAT IT'S BUILT OF.  Two towns, one on top of the other.  The old one is the riders': tile and lacquer, blue and violet, hauled up here when there were kings who'd pay for it, so there are only three of those: the Weighing Hall,
   the mead-hall with its red lanterns, and the riders' long hall on the wall.  The other one is everybody else's, and it's the mountain: black clay, flat on top with a blind over it, thick as it's wide, because the heat comes up
   through the floor and the trick is to keep it.  No roof has snow on it.  And black pillars with drakes sitting on them, at every way in, older than either.
The one building nobody else has: the Weighing Hall, violet to the sky with a gold spire, against the peak.  It's the last door in the game, and you see it from the Last Gate, over everything."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 84, 68
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); A = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- along the wall, west and east of the Hall, and round the front of it
R((13, -1), (18, -1), (18, 4), (24, 4), (29, 7), (32, 12), (32, 20), (24, 21), (10, 20), (6, 18), (5, 12), (8, 8), (12, 4)); R((28, 18), (32, 15), (56, 15), (57, 21), (55, 25), (28, 25)); R((50, 9), (62, 9), (65, 7), (64, 4), (67, 3), (71, 3), (73, 7), (77, 9), (79, 12), (84, 13), (84, 18), (76, 18), (70, 20), (50, 21))
# ---- the two shelves
R((13, 23), (26, 23), (26, 27), (17, 27), (13, 25)); R((57, 23), (68, 23), (68, 26), (66, 27), (57, 27))
# ---- the street
R((20, 30), (24, 30), (24, 34), (45, 30), (57, 30), (57, 34), (62, 34), (62, 30), (66, 30), (66, 34), (76, 34), (79, 37), (79, 42), (76, 45), (66, 46), (50, 45), (34, 45), (18, 46), (9, 44), (7, 40), (8, 35), (20, 34)); R((44, 30), (56, 30), (56, 36), (44, 36))
# ---- the gate yard, the tarn, and the end of the town
R((4, 54), (6, 50), (14, 49), (24, 50), (31, 48), (36, 48), (52, 49), (62, 50), (72, 49), (76, 53), (75, 57), (77, 60), (77, 65), (70, 65), (60, 62), (56, 65), (47, 65), (46, 69), (37, 69), (36, 65), (29, 63), (12, 65), (6, 65), (4, 60))
d.area('~', (13, 60), (15, 57), (19, 56), (21, 54), (26, 54), (30, 56), (32, 58), (30, 61), (26, 62), (16, 62))
d.area('#', (49, 55), (54, 56), (55, 59), (52, 61), (49, 60), on='.'); d.area('#', (66, 52), (72, 50), (75, 52), (74, 56), (69, 56), on='.'); d.area('#', (27, 49), (31, 49), (31, 51), (27, 51), on='.')
r = lambda w, *p: d.run('_', w, *p, on='.')
r(6, (42, 69), (42, 54)); r(4, (42, 56), (38, 53), (35, 51), (34, 49), (34, 45)); r(4, (42, 55), (50, 53), (56, 50), (64, 50), (64, 45)); r(3, (36, 53), (24, 52), (14, 54), (11, 57)); r(4, (34, 44), (30, 42), (25, 38), (22, 35), (21, 30)); r(5, (32, 42), (40, 40), (50, 41), (58, 40), (66, 42), (72, 41), (72, 44)); r(3, (27, 39), (27, 35)); r(3, (15, 35), (15, 38), (25, 39)); r(3, (40, 34), (40, 38)); r(4, (64, 30), (63, 36), (60, 40)); r(3, (59, 35), (60, 39)); r(3, (73, 36), (72, 40))
r(3, (21, 26), (23, 24), (23, 20)); r(3, (23, 20), (20, 18), (15, 15), (15, -2)); r(3, (23, 14), (22, 18)); r(3, (10, 14), (13, 16)); r(3, (24, 19), (30, 21), (44, 22), (52, 22), (56, 19), (60, 19)); r(4, (45, 16), (45, 22)); r(3, (60, 23), (62, 25), (64, 27)); r(4, (60, 20), (62, 17), (74, 16), (84, 15)); r(2, (68, 14), (69, 6))
# ---- where it's warm the snow won't lie
S = lambda *p: d.area('=', *p, on='._')
S((9, 16), (13, 15), (17, 16), (19, 18), (14, 20), (9, 19)); S((26, 14), (30, 14), (31, 17), (28, 18), (25, 17)); S((46, 30), (53, 30), (54, 32), (52, 35), (47, 35), (45, 33)); S((14, 23), (20, 23), (20, 25), (15, 26)); S((61, 10), (66, 9), (71, 10), (73, 13), (71, 17), (65, 18), (60, 16), (59, 13)); S((38, 37), (45, 37), (46, 40), (43, 42), (38, 41)); S((12, 56), (17, 54), (22, 52), (28, 53), (33, 56), (34, 60), (30, 64), (13, 64), (11, 60)); S((65, 4), (71, 4), (71, 7), (65, 7)); S((23, 48), (28, 48), (28, 50), (23, 50)); S((41, 48), (46, 48), (46, 50), (41, 50))
COVER = d.text()
h = Sketch(W, H, 52, rock('basalt'), "0-67| 0", COVER, {}, wood=['x_pine_snow', 'x_tree_snow', 'x_pine_snow'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf'), ('patch', 'S_floorpatch_')], steps='basalt', tall=8331, shade='s', hedge='snow', ground=10395, ease=False)
h.ridges = True
# ---- the drop
edge(h, 3, (0, 55), (3, 58), (5, 64), (13, 62), (19, 64), (26, 62), (32, 65), (36, 70), (48, 65), (57, 62), (60, 60), (69, 64), (78, 58), (80, 55)); edge(h, 2, (0, 56), (2, 59), (4, 65), (14, 63), (18, 65), (27, 63), (31, 66), (35, 70), (49, 66), (58, 63), (61, 61), (68, 65), (79, 59), (81, 56)); edge(h, 1, (0, 57), (1, 60), (3, 66), (15, 64), (17, 66), (28, 64), (30, 67), (34, 70), (50, 67), (59, 64), (62, 62), (67, 66), (80, 60), (82, 57))
# ---- up from the yard to the street
edge(h, 6, (0, 45), (10, 46), (25, 45), (40, 46), (52, 46), (57, 47), (70, 46), (80, 43)); edge(h, 5, (0, 47), (11, 47), (26, 46), (39, 47), (51, 47), (56, 48), (71, 47), (81, 45)); edge(h, 4, (0, 49), (9, 48), (27, 47), (38, 48), (55, 49), (72, 48), (82, 47))
# ---- the Face, and what it does either side
edge(h, 9, (0, 28), (6, 27), (70, 26), (77, 24)); edge(h, 8, (0, 31), (5, 29), (12, 28), (71, 27), (78, 26)); edge(h, 7, (0, 33), (4, 31), (10, 29), (76, 30), (82, 29))
edge(h, 12, (0, 19), (8, 20), (28, 24), (55, 20), (66, 20), (76, 19)); edge(h, 11, (0, 21), (9, 21), (27, 25), (56, 21), (67, 21), (77, 20)); edge(h, 10, (0, 23), (10, 22), (26, 26), (57, 22), (68, 22), (78, 21))
# ---- the Hall's own rock, and the peak it has its back to
for n, p in ((13, [(31, -2), (32, 8), (32, 21), (53, 21), (53, 12), (55, 7), (59, 4), (62, -2)]), (14, [(32, -2), (33, 9), (33, 20), (52, 20), (52, 10), (54, 5), (58, 2), (60, -2)]), (15, [(33, -2), (34, 9), (34, 19), (51, 19), (51, 8), (54, 4), (57, 1), (58, -2)]), (16, [(34, -2), (36, 5), (39, 7), (49, 7), (53, 4), (56, -2)]), (17, [(35, -2), (38, 4), (42, 6), (47, 6), (50, 3), (54, -2)]), (18, [(37, -2), (40, 3), (44, 5), (47, 4), (51, -2)]), (19, [(39, -2), (42, 2), (45, 3), (48, -2)])): h.raise_(n, A(*p))
h.settle(); h.rocky |= h.ht >= 16; h.wild &= ~h.rocky; h.wet &= (h.c == '~') & (h.ht == 3)
h.flight(32, 45, 4, 3, 'basalt'); h.flight(62, 47, 4, 3, 'basalt'); h.flight(20, 27, 3, 3, 'basalt'); h.flight(22, 20, 3, 3, 'basalt'); h.flight(62, 27, 4, 3, 'basalt'); h.flight(58, 20, 4, 3, 'basalt'); h.flight(43, 18, 4, 3, 'basalt')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: [h.tree(n, x, y) for x, y in at]; P1 = K.P1
# ---- where the town drops away there's nothing drawn: the game puts Wyrmrest's own sky behind the map, dusk and the old one's backbone, and this is the only place you see it
gone = (h.ht == 0) & h.box(0, 56, 83, 67); h.wild &= ~(h.box(0, 56, 83, 67) & (h.ht < 3))
def drop():
    h.raws += [(z, int(x), int(y), 505 if z == 1 else 0) for y, x in np.argwhere(gone) for z in (0, 1, 2)]; near = ~gone & ND.binary_dilation(gone, np.ones((3, 3))); F = rock('basalt')['rock']
    for y, x in np.argwhere(near): h.raws.append((0, int(x), int(y), 0))
drop()
# ---- the roosts.  The lit ones are the ones with somebody home
DARK, FLOOR, GLOW = P1('L_m3a'), P1('L_f1'), P1('pf_glow'); FIRE = [int(max(K.STAMPS['fw_brazier']['layers'][z][j][0] for z in range(3))) for j in (0, 1)]
def roost(x, y, w, n, fire=None, floor=1):
    """a hole in the rock: the bottom `floor` rows of it are ground somebody can lie on, and the rest is dark.  fire: which column the brazier's in, if there's anybody home"""
    h.clear(x, y, x + w - 1, y + n - 1)
    for j in range(n):
        for i in range(w):
            f = j >= n - floor; near = fire is not None and abs(i - fire) < 2 and j >= n - 2; h.raws += [(0, x + i, y + j, FLOOR if f else DARK), (1, x + i, y + j, GLOW if near and (i + j) % 2 == (fire + n - 1) % 2 else 0), (2, x + i, y + j, 0 if f else 505)]
    if fire is not None: h.raws += [(1, x + fire, y + n - 2, FIRE[0]), (1, x + fire, y + n - 1, 0), (2, x + fire, y + n - 1, FIRE[1])]
roost(30, 25, 3, 3, 0); roost(34, 25, 3, 3); roost(44, 25, 2, 3, 0); roost(47, 26, 5, 4, None, 2); roost(54, 26, 2, 2)
roost(14, 20, 4, 3, 3, 1); roost(19, 21, 2, 2); roost(64, 21, 3, 2)
roost(24, 46, 3, 2, 0); roost(42, 47, 3, 2); roost(14, 47, 2, 2); roost(72, 47, 3, 2)
# ---- the wall
STT = lambda n, q, c: max(K.STAMPS['stt_' + n]['layers'][z][q][c] for z in range(3))
def stone(n, q, x, y, *cs, z=2): h.raws.extend((z, x + i, y, STT(n, q, c)) for i, c in enumerate(cs) if c is not None)     # squares of one real piece, row q of it, set down one after another from (x, y)
def wall(x0, x1, y): stone('wall_m', 0, x0, y - 1, *[0] * (x1 - x0 + 1)); stone('wall_m', 2, x0, y, *[0] * (x1 - x0 + 1))                # a parapet: two courses, to lean on
wall(6, 13, 19); wall(25, 27, 19); wall(29, 42, 23); wall(47, 53, 23); wall(66, 74, 19)
# ---- what the riders built: the Weighing Hall, the long hall on the wall, the mead-hall
h.house('hg75', 44, 15); h.house('hg72', 10, 13); h.house('hg73', 40, 33)
# ---- and what everybody else did
h.house('tn0', 23, 13); h.house('ap_pcred', 15, 34); h.house('gl_martblue', 27, 34); h.house('tn2', 56, 34); h.house('tn3', 73, 35); h.house('tn1', 72, 43); h.house('ap_tiled', 9, 55); P(('fw_fall', 21, 64))
DOORS = {(10, 13): (10, 13), (23, 13): (23, 13), (40, 33): (40, 33), (59, 34): (56, 34), (73, 35): (73, 35), (72, 43): (72, 43), (9, 55): (9, 55)}
WAIVE = ((59, 35), (43, 16), (45, 16))                                                                               # (a doorstep that was there: that house has moved three paces west, off the stair; and the two ends of the Hall's own plinth, either side of its steps)
# ---- the pillars, each with its drake: two at the Last Gate, one at the Rift.  Over the road to the Scar there's only an arch
P(('pillar_black', 36, 56), ('pillar_black', 46, 56), ('pillar_black', 79, 7), ('pillar_black', 38, 10), ('pillar_black', 49, 10))
def drake(x, y):
    """a drake sitting on the pillar whose top is at (x, y)"""
    top = lambda n, q, c: max(K.STAMPS[n]['layers'][z][q][c] for z in range(3))
    h.raws += [(2, x + i, y - 3 + q, top('dragon_sit', q, i)) for q in range(5) for i in (0, 1)] + [(1, x + i, y + q, top('pillar_black', q, i)) for q in (0, 1) for i in (0, 1)]
drake(36, 56); drake(46, 56); drake(79, 7); h.clear(78, 4, 81, 7)
# the arch to the Scar: as wide as the road and no wider
stone('bridge_land', 0, 13, 3, *[0] * 5)
for q in (0, 1): stone('arch_flat', q, 13, 4 + q, 0, 1, 2, 3, 4)
for x, n in ((11, 2), (18, 3)):
    for q in (0, 1, 2): stone('wall_m', q, x, 3 + q, *[0] * n)
# the Last Gate itself: a flat arch over the whole road, and a low wall from the pillars to the rock on the one side and the tarn on the other
stone('bridge_land', 0, 38, 59, *[0] * 8)
for q in (0, 1): stone('arch_flat', q, 38, 60 + q, 0, 1, 2, 2, 2, 2, 3, 4)
for x, n in ((31, 5), (48, 3)):
    for q in (0, 1, 2): stone('wall_m', q, x, 59 + q, *[0] * n)
# ---- a bell for the ones who don't come back, on the way out; and the stone wyrm on the last rock, folded up in its wings with its back to the town
P(('ap_bell', 50, 45), ('dragon_rust', 71, 56), ('dragon_clay', 19, 40))
P(('pf_signpost', 29, 33), ('pf_signpost', 56, 14), ('pf_signpost', 20, 34), ('pf_signpost', 36, 15), ('pf_signpost', 59, 17), ('pf_roadstone', 35, 61))
# ---- the old one's skull, by the gate, with its mouth to the south
BONE = rock('bone')['rock']; g = [[None, 'nw', 'n', 'n', 'n', 'n', 'n', 'ne', None], ['nw', 'c', 'c', 'c', 'c', 'c', 'c', 'c', 'ne'], ['w', 0, 0, 'c', 'c', 'c', 0, 0, 'e'], ['sw', 'isw', 0, 'c', 'c', 'c', 0, 'ise', 'se'], [None, 'w', 'c', 'c', 'c', 'c', 'c', 'e', None], [None, 'sw', 'isw', 0, 'c', 0, 'ise', 'se', None], [None, None, 'sw', 's', 's', 's', 'se', None, None]]
K.STAMPS['ok_skull'] = dict(w=9, h=7, layers=[[[DARK if v == 0 else 0 for v in r] for r in g], [[BONE[v] if v else 0 for v in r] for r in g], [[505 if v == 0 else 0 for v in r] for r in g]])
P(('ok_skull', 56, 51), ('pf_whalebone', 55, 50), ('pf_whalebone', 65, 50), ('pf_whalebone', 54, 51), ('pf_whalebone', 66, 51), ('pf_whalebone', 57, 57), ('pf_whalebone', 63, 57), ('wr_ban_ash', 53, 54), ('wr_ban_ash', 67, 54))
# ---- the gate, in a gap between two crags
P(('fw_brazier', 38, 64), ('fw_brazier', 45, 64), ('wr_ban_ash', 34, 62), ('wr_ban_ash', 48, 62), ('x_boulder_basalt', 32, 63), ('x_boulder_basalt', 49, 62))
# ---- the bathhouse: towels, wood that's never needed, and the steam
P(('hb_washline', 5, 57), ('hb_barrel2', 12, 53), ('fw_wood', 4, 55), ('pf_logbench', 15, 55), ('x_boulder_basalt', 19, 58), ('x_boulder_basalt', 28, 56), ('x_boulder_basalt', 30, 60), ('lm_steam0', 17, 57), ('lm_steam1', 22, 55), ('lm_steam0', 26, 58), ('lm_steam1', 21, 59), ('lm_steam0', 29, 57), ('lm_steam1', 14, 59))
# ---- the street: the fire, the well, the two honest stalls, mutton on the hooks, and what the mutton comes off
P(('sh_campfire', 39, 38), ('lm_junk1', 41, 38), ('pf_well', 30, 37), ('fw_stall_e', 47, 36), ('fw_stall_i', 51, 36), ('wr_rack', 46, 37), ('mn_trunk_open', 50, 38), ('hb_barrel2', 54, 37), ('fw_rack', 32, 30), ('fw_rack', 30, 33), ('hb_barrel2', 46, 32),
  ('hb_boxes', 30, 35), ('hb_barrel2', 23, 33), ('pf_wagon', 66, 43), ('hb_rugline', 66, 36), ('fw_wood', 35, 33))
h.rail(9, 39, 17, 44, gaps=((13, 39), (14, 39))); P(('pf_hayrick', 10, 40), ('pf_sledge', 18, 45))
# ---- harness, that nobody's taken in.  One set for every rider on the roll
P(('wr_rack', 50, 30), ('mn_dummy', 46, 30), ('mn_dummy', 53, 30), ('hb_rugline', 25, 5), ('fw_rack', 28, 12), ('mn_dummy', 18, 12), ('wr_rack', 5, 14), ('fw_wood', 15, 12), ('hb_boxes', 28, 9))
# ---- the wall's own: a tower by the Rift gate (it stood on the wall's end, across the only way to the gate), a light at the head of each stair, and the Hall's banners
P(('fw_brazier', 21, 18), ('fw_brazier', 57, 18), ('fw_brazier', 42, 21), ('fw_brazier', 47, 21), ('fw_brazier', 13, 6), ('fw_brazier', 17, 6), ('fw_brazier', 82, 12), ('fw_brazier', 31, 43), ('fw_brazier', 61, 45))
# ---- the Proving Ground: a ring of standing rock, and benches for the legions to watch from
P(('stt_post_round', 60, 8), ('stt_post_round', 64, 7), ('stt_post_round', 69, 7), ('stt_post_round', 73, 9), ('stt_rubble', 73, 15), ('stt_post_round', 71, 15), ('stt_post_round', 65, 15), ('stt_post_round', 60, 15), ('pf_logbench', 57, 10), ('pf_logbench', 71, 7), ('wr_ban_ash', 62, 6), ('wr_ban_ash', 74, 7), ('cr_grey_c', 62, 15), ('cr_grey_c', 70, 11))
# ---- the only garden: a bed over a crack where it's warm, and nothing up yet
h.tile('gr_tuft1', (68, 6)); h.tile('mn_soil', (66, 4), (67, 4), (69, 4), (70, 4), (66, 6), (67, 6), (69, 6), (70, 6)); P(('hb_barrel2', 71, 3), ('lm_steam0', 64, 5))
# ---- the hatchery, on the warm shelf behind the Center's chimney
h.tile('cv_nest', (14, 24), (16, 24), (18, 24), (17, 25)); P(('hb_boxes', 24, 23))
# ---- out on the end: somewhere for forty wings to sit
P(('cv_frame', 67, 56), ('cv_frame', 74, 62), ('cv_frame', 70, 61), ('wr_picket', 66, 57), ('mn_candelabra', 49, 48), ('mn_candelabra', 53, 48)); h.tile('mn_petals', (50, 50), (52, 50)); h.tile('fw_drift1', (71, 60), (75, 59), (72, 63), (67, 58)); h.tile('fw_drift0', (35, 27), (39, 27), (65, 22), (43, 48), (73, 48))
T('x_pine_snow', (31, 34), (8, 42), (28, 44), (55, 44), (48, 44), (34, 53), (52, 63), (31, 7), (30, 9), (77, 11))
# ---- who's home
L = h.life
L('DRUDDIGON', 32, 27, 'sleeps', face='left', why="lit.  Forty years old and says it'll go when they ask it properly")
L('TURTONATOR', 45, 27, 'sleeps', face='left', why="lit.  They did ask that one.  It didn't wake up")
L('GIBLE', 48, 28, 'sleeps', face='right', why="the Dominar's own place, the biggest in the Face, and it's been empty three weeks"); L('GIBLE', 49, 28, 'sleeps', face='left', why="so they've moved in"); L('GIBLE', 51, 29, face='down', why="this one's on guard")
L('HYDREIGON', 26, 47, 'sleeps', face='left', why="lit.  Two heads asleep and one not, by turns")
L('KANGASKHAN', 19, 24, face='left', why="nobody asked her to mind everyone's eggs.  She was going past"); L('TORKOAL', 14, 22, 'sleeps', face='right', why="lit.  Sits between the nests, being warm.  It's the best job it's ever had")
L('NOIBAT', 35, 26, 'flies', [(39, 26), (55, 27), (65, 22), (39, 26)], face='right', why="goes round the dark ones, one after another, and looks in")
L('MABOSTIFF', 52, 50, face='up', why="the candles are for his rider.  Word came on Tuesday")
L('GROWLITHE', 42, 65, face='down', why="hers said he'd be back by the thaw")
L('DRAMPA', 29, 21, face='left', why="looks west over the wall.  It's seen a good many wings go that way")
L('DRAGONITE', 37, 35, face='down', why="too old for the front and not too old for the post.  Somebody has to bring them")
L('CHARMELEON', 41, 40, face='up', why="keeps the fire in, while the one who does it's away"); L('FUECOCO', 54, 39, face='left', why="smelled today's"); L('TINKATINK', 46, 39, face='up', why="has looked at every sword twice.  Agrees they're adequate")
L('WOOLOO', 12, 42, 'grazes', face='left', why="mutton, but nobody's told it"); L('WOOLOO', 14, 41, 'grazes', face='right', why="mutton, but nobody's told it"); L('DUBWOOL', 15, 42, face='right', why="has an idea"); L('DEINO', 18, 42, face='left', why="can't see them.  Can hear them.  Has the fence in its teeth")
L('CHANSEY', 17, 36, face='right', why="changing the dressing"); L('VIBRAVA', 18, 36, 'sleeps', face='left', why="the only one who's come back so far")
L('SNEASEL', 33, 32, 'bolts', face='up', why="counting what's on the hooks"); L('NUMEL', 22, 32, 'walks', [(22, 36), (26, 38), (22, 36)], face='down', why="brings the wood down from the wall and forgets, halfway, which way it was going")
L('FRIGIBAX', 57, 43, 'walks', [(60, 43), (60, 44), (57, 44)], face='right', why="it's a slide, if you've polished it long enough"); L('FRIGIBAX', 59, 44, 'walks', [(57, 44), (57, 43), (60, 43)], face='left', why="its turn next")
L('SWABLU', 63, 29, 'flies', [(68, 30), (60, 29), (57, 30)], face='left', why="nests in a chimney at the longhouse, now that nobody lights it")
L('JANGMOO', 69, 12, face='right', why="does whatever the big one does"); L('JANGMOO', 69, 14, face='right', why="does whatever the big one does, a bit late"); L('HAKAMOO', 66, 15, face='right', why="is too old to be seen copying, and stands where it can see"); L('FRAXURE', 61, 11, face='up', why="puts an edge on its tusks, on the same stone its mother used")
L('ARMAROUGE', 79, 17, face='right', why="on the Rift gate.  It's the armour that takes the watch; nobody's sure about the rest"); L('SLUGMA', 65, 6, 'sleeps', face='right', why="sleeps under the bed.  That's why the ground's warm, but the gardener thinks it's her compost")
L('DRAGONAIR', 24, 58, 'swims', [(28, 58), (24, 61), (18, 60), (20, 57)], face='left', why="teaching two of them to turn"); L('DRATINI', 26, 57, 'swims', [(28, 59), (23, 61), (17, 60), (21, 58)], face='left', why="learning to turn"); L('DRATINI', 27, 60, 'swims', [(24, 61), (18, 61), (17, 59), (23, 58)], face='left', why="went the other way")
L('GOODRA', 12, 60, face='right', why="only came to put its tail in"); L('CHARIZARD', 26, 52, face='down', why="isn't going in.  Has been standing there not going in since lunch")
L('LARVITAR', 59, 58, face='up', why="looking up the nose of it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
