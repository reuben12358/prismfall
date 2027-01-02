"""The Pyre Road (652).

ONE SENTENCE   There's a gatehouse with fire running out from under both its towers, and between the two streams of it you stand in front of a pyre the size of a house and say your oath.
THE BIG THING  The fire: the map starts as lava and everything else stands in it.  It comes down off the Caldera, under the gate, over the edge on either side of the oath-pyre and into a lake, and the road
               has to get across that lake on whatever has cooled.  Only the last of it, up to the Caldera, is straight, because that's the part the legion wanted seen.
WHO            The legion, and what serves with it: Pawniard drilling under a Bisharp, Magmar who feed the great pyres and never let one out, a Mudsdale that brings the charcoal.  And a Charcadet.
SMALL PLACES   1. the border: the first great pyre, and the last cool ground across the road from it   2. the oath-pyre, between two falls of fire   3. the drill yard   4. the smith who works off the
               lake   5. the charcoal landing, and the pyre it feeds   6. the old pyre that is cold, and who stands in front of it
0 the shore and the crust, 4 the oath-gate's terrace, 8 the Caldera's.

WHAT IT IS BUILT OF   Nothing out here is built but the gate, and the gate is stone: a wall you could put a house behind, a bronze door in it, and a great round drum at either end.
NOBODY ELSE HAS   The drums with the fire coming out at the bottom.  They're full to the brim, and each has one low arch in its foot to let it go by."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(80, 56, '~'); A = d.area
# ---- the shore you come in by, and the crust the road goes over
A('.', (-1, 34), (3, 34), (8, 35), (12, 37), (16, 41), (18, 43), (18, 49), (14, 51), (13, 57), (-1, 57))
A('.', (15, 42), (17, 38), (24, 38), (25, 42), (29, 45), (34, 48), (39, 47), (43, 42), (48, 40), (53, 40), (53, 38), (60, 38), (62, 40), (68, 40), (72, 43), (73, 49), (71, 53), (66, 56), (58, 55), (54, 51), (52, 47), (47, 49), (43, 53), (35, 54), (28, 52), (24, 54), (18, 52), (15, 48))
# ---- the rock
A('#', (2, -1), (79, -1), (78, 17), (76, 29), (72, 35), (68, 37), (62, 39), (50, 40), (46, 42), (29, 42), (24, 40), (14, 39), (10, 37), (7, 31), (4, 21), (2, 9))
A('.', (14, 23), (15, 19), (22, 19), (30, 21), (48, 22), (60, 19), (68, 19), (73, 25), (72, 30), (68, 32), (62, 35), (50, 36), (46, 38), (30, 39), (26, 37), (17, 35), (13, 31), (12, 27))
A('.', (12, 2), (24, 1), (27, 7), (25, 12), (21, 15), (13, 14), (10, 8)); A('.', (57, -1), (70, -1), (70, 11), (68, 15), (59, 15), (57, 8))
# ---- the fire on it, coming down
A('~', (29, -1), (57, -1), (58, 6), (56, 12), (50, 14), (45, 11), (38, 14), (32, 9)); A('.', (38, 3), (42, 2), (44, 4), (43, 7), (39, 6)); d.g[11:20, 51:55] = '~'; A('~', (49, 19), (56, 19), (58, 22), (55, 25), (51, 26), (47, 29), (42, 29), (43, 24)); d.g[27:42, 43:46] = '~'
A('~', (31, 26), (36, 26), (36, 29), (34, 29), (34, 31), (31, 31)); d.g[27:42, 31:34] = '~'; d.g[21:25, 31:36] = '~'; d.g[21:25, 45:50] = '~'                              # the drums are full of it
d.g[40:45, 40:46] = '~'; d.g[45, 40:44] = '~'                                                          # and out into the lake at the bottom
# ---- burnt wood, and what grows after
A('#', (-1, 50), (3, 50), (5, 54), (5, 57), (-1, 57)); A('#', (10, 19), (14, 19), (15, 23), (13, 28), (11, 27)); A('#', (69, 19), (74, 20), (74, 25), (71, 24)); A('#', (24, 1), (28, 1), (30, 9), (26, 13))
G = lambda k, *p: d.area(k, *p, on='.')
G('a', (2, 50), (8, 49), (9, 53), (5, 57), (2, 57)); G('a', (15, 19), (16, 22), (14, 28), (17, 33), (13, 32), (11, 28)); G('r', (21, 8), (27, 7), (26, 14), (21, 14)); G('a', (19, 1), (26, 1), (26, 5), (21, 5)); G('a', (67, 24), (74, 23), (73, 30), (67, 31))
G('r', (59, 32), (66, 30), (66, 33), (60, 35)); G('a', (62, 53), (71, 51), (69, 56), (60, 56)); G('r', (60, 38), (63, 40), (61, 43), (59, 43)); G('a', (56, 8), (60, 8), (61, 15), (57, 15)); G('r', (23, 33), (29, 33), (30, 37), (25, 37)); G('a', (57, 19), (62, 19), (62, 21), (58, 22)); G('r', (47, 26), (55, 25), (54, 29), (47, 29))
G('a', (47, 34), (52, 33), (52, 36), (47, 37)); G('r', (33, 50), (43, 49), (40, 54), (33, 54)); G('a', (24, 41), (30, 46), (26, 47), (23, 44)); G('a', (18, 50), (22, 50), (21, 53), (18, 53)); G('r', (47, 40), (52, 40), (50, 42), (47, 43))
# ---- the road: it goes where the crust goes, until it can see the Caldera
R = lambda w, *p: d.run('_', w, *p, off='~'); R(4, (-2, 46), (6, 46), (12, 45), (20, 46), (26, 48), (33, 51)); R(4, (31, 50), (38, 50), (42, 48), (46, 45), (51, 44), (56, 42)); R(5, (20.5, 45), (20.5, 37)); R(5, (56.5, 43), (56.5, 37))
R(5, (20.5, 35), (20.5, 33)); R(4, (21, 33), (24, 31), (30, 31)); R(4, (47, 31), (51, 31), (56, 33)); R(5, (56.5, 35), (56.5, 33)); R(4, (55, 32), (60, 30), (65, 28)); R(5, (65.5, 28), (65.5, -2)); R(4, (18, 31), (15.5, 28), (16, 23), (18, 20), (18, 13)); R(3, (18, 14), (16, 12.5), (13, 12.5)); R(3, (55, 44), (59, 47))
d.area('_', (34, 28), (43, 28), (43, 32), (34, 32), on='.')
COVER = d.text(); KEY = dict(a='tg_ash', r='tg_red')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(80, 56, 61, rock('basalt'), "0-55| 0", COVER, KEY, wood=['x_dead_char', 'x_tree_char', 'x_pine_char', 'x_dead_char'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron')], steps='basalt', shade='n', hedge='char', ground=G4)
WAIVE = {(77, 37), (78, 37), (79, 37)}                                                                # the third stair is gone with the ledge it stood on; there are two ways up and both are watched
edge(h, 1, (0, -1), (2, 8), (4, 20), (7, 29), (10, 34), (13, 37), (14, 38), (23, 39), (25, 40), (27, 41), (50, 40), (52, 39), (53, 38), (62, 37), (67, 35), (71, 32), (75, 27), (77, 16), (78, -1))
edge(h, 2, (0, -1), (3, 7), (5, 19), (8, 28), (11, 33), (14, 36), (15, 37), (24, 38), (26, 39), (28, 40), (49, 39), (51, 38), (52, 37), (61, 36), (66, 34), (70, 31), (74, 26), (76, 15), (77, -1))
edge(h, 3, (0, -1), (4, 6), (6, 18), (9, 27), (12, 32), (15, 35), (16, 36), (25, 37), (27, 38), (29, 39), (48, 38), (50, 37), (51, 36), (60, 35), (65, 33), (69, 30), (73, 25), (75, 14), (76, -1))
edge(h, 4, (0, -1), (5, 5), (7, 17), (10, 26), (13, 31), (16, 34), (17, 35), (26, 36), (28, 37), (30, 38), (47, 37), (49, 36), (50, 35), (59, 34), (64, 32), (68, 30), (72, 24), (74, 13), (75, -1))
edge(h, 5, (0, -1), (6, 4), (8, 18), (21, 19), (25, 20), (29, 21), (49, 19), (51, 18), (72, 14), (74, -1)); edge(h, 6, (0, -1), (7, 3), (9, 17), (22, 18), (26, 19), (30, 20), (48, 18), (50, 17), (71, 13), (73, -1))
edge(h, 7, (0, -1), (8, 2), (10, 16), (23, 17), (27, 18), (31, 19), (47, 17), (49, 16), (70, 12), (72, -1)); edge(h, 8, (0, -1), (9, 1), (11, 15), (24, 16), (28, 17), (32, 18), (46, 16), (48, 15), (69, 11), (71, -1))
h.settle()
# ---- the great pyres: two steps of black stone and a bowl on top of them, and the bowl is full.  All but one.
PYRES = [(34, 32, 42, 37, 4), (1, 36, 9, 42, 0), (61, 42, 70, 49, 0)]
for x0, y0, x1, y1, on in PYRES:
    b = h.box(x0, y0, x1, y1); h.ht[b] = on + 1; h.ht[h.box(x0 + 1, y0 + 1, x1 - 1, y1 - 1)] = on + 2; bowl = h.box(x0 + 2, y0 + 2, x1 - 2, y1 - 2); h.wild &= ~b; h.c[b] = ':'; h.rocky |= b; h.wet &= ~b; h.wet |= bowl
b = h.box(12, 6, 19, 9); h.ht[b] = 9; h.c[b] = ':'; h.rocky |= b; h.wild &= ~b
lip = ND.minimum_filter(np.pad(h.ht, 1, mode='edge'), 3)[1:-1, 1:-1] < h.ht; down = h.box(51, 11, 54, 19) | h.box(43, 27, 45, 41) | h.box(31, 27, 33, 41)       # the fire keeps off the faces but for the three places it comes down them
dry = h.wet & lip & ~down; h.wet &= ~dry; h.wild |= dry; h.c[dry] = '#'; sea = (h.c == '#') & (h.ht == 0) & h.box(2, 0, 79, 45) & ~h.box(0, 32, 5, 42); h.wet |= sea; h.wild &= ~sea; h.c[sea] = '~'
pool = sea & h.box(8, 33, 13, 38); h.wet &= ~pool; h.c[pool] = '.'
h.flight(18, 35, 5, 4, 'basalt'); h.flight(54, 35, 5, 4, 'basalt'); h.flight(16, 15, 4, 4, 'basalt'); h.flight(63, 15, 5, 4, 'basalt')
MAGMA = RC.vauto('pf', 'Magma', 0)
def pours(x, y, w, n):
    """the fire goes over a face the way it goes everywhere: slowly, and all of it"""
    m = h.two(h.wet) | h.box(x, y, x + w - 1, y + n); s = shapes(m)
    h.raws += [(z, a, b, t) for b in range(y, y + n + 1) for a in range(x, x + w) for z, t in ((0, G4[0][0]), (1, MAGMA + int(s[b, a])), (2, 0))]
pours(51, 15, 4, 4); pours(43, 38, 3, 4); pours(31, 38, 3, 4)
h.bridge(30, 29, 34, 32, 'stone') if 0 else h.bridge(31, 29, 33, 32, 'stone'); h.bridge(43, 29, 46, 32, 'stone')
# ---- the oath-gate: the wall, the bronze door, and a drum at each end with the fire let out of its foot
sq = lambda n, c, r: max(l[r][c] for l in K.STAMPS[n]['layers'])                                       # one square of a piece
def stone(cells, z=2): h.raws += [(z, x, y, sq(*p)) for (x, y), p in cells.items() if sq(*p)]
M = 'stt_wall_m'; W_ = 'stt_wall_windows'
stone({(x, y): (W_, c, y - 23) if c is not None and y in (23, 24) else (M, 0, r) for x, c in zip(range(36, 45), (3, 4, 5, 0, 1, 2, 3, 4, 5)) for y, r in ((21, 0), (22, 1), (23, 1), (24, 1), (25, 1), (26, 1), (27, 2))
       if not (x in (39, 40, 41) and y > 24)}, 1)
stone({(39 + c, 25 + r): ('stt_gate_door', c, r) for c in (0, 1, 2) for r in (0, 1, 2)}, 1)
for x in (31, 45):
    low = {(x + 1 + c, 26 + r): ('stt_gate_low', c, r) for c in (0, 1, 2) for r in (0, 1)}; drum = {(x + c, 23 + r): ('stt_bastion', c, r) for c in range(6) for r in range(5) if (x + c, 23 + r) != (36, 23 + r)}
    drum.update({(x + c, 21 + r): ('stt_bastion_back', c, r) for c in range(5) for r in (0, 1)}); drum[x + 2, 21] = ('stt_bridge_land', 0, 0)
    stone({k: p for k, p in drum.items() if k not in low}); stone({k: p for k, p in drum.items() if k in low and k[0] != x + 2}, 1); stone({k: p for k, p in low.items() if k[0] != x + 2})
    h.raws += [(z, x + 2, y, t) for y in (26, 27) for z, t in ((0, MAGMA), (1, sq(*low[x + 2, y])), (2, 505))]
# ---- what burns in them, and what's left in the one that doesn't
for x, y in ((36, 33), (39, 33), (3, 37), (6, 37), (63, 43), (65, 44), (67, 43)): h.put('pf_beacon', x, y)
for x, y in ((37, 31), (40, 31), (4, 35), (6, 35), (64, 41), (66, 42), (68, 41)): h.put('fw_smoke_a', x, y)
h.raws += [(0, x, y, K.P1('L_floorpatch_00')) for y in (7, 8) for x in range(13, 19)] + [(1, x, y, K.P1('L_floorpatch_00')) for y in (7, 8) for x in range(14, 18)]
# ---- things, and why
for n, x, y in (('fw_brazier', 17, 38), ('fw_brazier', 23, 38), ('fw_brazier', 53, 38), ('fw_brazier', 59, 38), ('wr_ban_ash', 62, 17), ('wr_ban_ash', 68, 17),                # small fires only where there's a stair to miss
                ('pf_signpost', 7, 47), ('pf_roadstone', 11, 49), ('wr_tent_w', 5, 50), ('wr_firering', 12, 53), ('wr_sacks', 9, 52),                                         # the last cool ground
                ('x_boulder_basalt', 30, 45), ('x_boulder_basalt', 47, 51), ('x_boulder_basalt', 26, 51), ('x_boulder_basalt', 75, 45), ('x_boulder_basalt', 4, 24), ('x_boulder_basalt', 34, 7), ('x_boulder_basalt', 51, 4),
                ('wr_trebuchet', 19, 50), ('hb_boxes', 23, 50),                                                                                                              # the first bastion
                ('wr_wartent', 22, 22), ('wr_rack', 28, 23), ('wr_rack', 29, 23), ('wr_ban_ash', 21, 23), ('wr_ban_ash', 37, 26), ('wr_ban_ash', 43, 26),                                              # the drill yard
                ('cv_tools', 60, 23), ('hb_barrel2', 58, 23), ('wr_rack', 57, 23), ('hb_boxes', 58, 25),                                                                       # the smith
                ('stt_tower_round', 58, 1), ('wr_ban_ash', 61, 5), ('pf_signpost', 61, 10), ('nr_ruin', 40, 2), ('nr_col', 38, 3), ('nr_col', 43, 4), ('cv_nest', 41, 5),             # what the lake left of the first gate
                ('wr_supply', 60, 38), ('hb_crates4', 57, 50), ('hb_boxes', 67, 50), ('hb_barrel', 56, 49)): h.put(n, x, y)                                                   # the charcoal landing
for n, x, y in (('x_dead_char', 3, 55), ('x_dead_char', 24, 3), ('x_pine_char', 24, 10), ('x_dead_char', 69, 29), ('x_pine_char', 72, 27), ('x_dead_char', 50, 27), ('x_dead_char', 62, 54), ('x_dead_char', 57, 13), ('x_dead_char', 24, 33), ('x_pine_char', 37, 52), ('x_dead_char', 25, 43), ('x_dead_char', 48, 34)): h.tree(n, x, y)
# ---- who lives here
L = h.life
L('CHARCADET', 13, 10, 'stands', face='up', why='this one was lit for somebody it knew; it is waiting for them to come back and see to it') if 0 else L('CHARCADET', 14, 10, 'stands', face='up', why='this one was lit for somebody it knew; it is waiting for them to come back and see to it')
L('BISHARP', 26, 24, 'stands', face='down', why='taking the drill') if 0 else L('BISHARP', 25, 26, 'stands', face='down', why='taking the drill')
for x in (22, 24, 26): L('PAWNIARD', x, 28, 'stands', face='up', why='in the rank')
L('PAWNIARD', 28, 27, 'stands', face='left', why='late, and hoping nobody saw')
L('MAGMAR', 10, 40, 'stands', face='left', why='feeds the border pyre; has the look of somebody who has not slept'); L('MAGMAR', 60, 44, 'walks', [(60, 41), (60, 47)], why='carts charcoal from the wagon to the pyre, a lump in each hand'); L('MAGMAR', 60, 22, 'stands', face='left', why="the smith's bellows")
L('MUDSDALE', 57, 44, 'stands', face='right', why='brings the charcoal; is not afraid of any of it')
L('NUMEL', 8, 54, 'sleeps', why="lying on the traveller's bedroll, because it is the coolest place it has ever been"); L('SLUGMA', 12, 41, 'walks', [(12, 43), (6, 44)], why='up out of the lake to cool off'); L('SLUGMA', 36, 49, 'grazes', why='has gone a bit stiff and will need to go back')
L('TALONFLAME', 34, 4, 'flies', [(46, 9), (54, 3), (42, 1)], why='goes round on the warm air over the lake'); L('RUFFLET', 42, 6, 'stands', face='left', why='waiting to be fed'); L('BRAVIARY', 40, 5, 'stands', face='down', why='nests on what is left of the first gate, where nothing with legs will come')
L('SALANDIT', 28, 31, 'bolts', why='after the medic for a biscuit'); L('HOUNDOUR', 58, 30, 'walks', [(65, 28), (65, 20)], why='the watch, on its round'); L('HEATMOR', 22, 6, 'stands', face='left', why='follows the ants under the burnt wood')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
