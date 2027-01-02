"""The Wyrmtongue (673).
ONE SENTENCE   It's a tongue of black lava, forked, lying out in the sea, and it's still bleeding: a crack runs up the middle of it with the fire in the bottom, and comes out boiling where the fork is.
THE BIG THING  The crack.  It comes in from the land at the bottom left, goes up under the road and opens into the sea between the two prongs, in steam.  Whichever tip you want, it's on one side of you or
               the other, and there's one iron walk over it.
WHO            Whoever likes the fire, whoever likes the wind that comes up off it, and whoever eats what it cooks.
SMALL PLACES   1. the causeway medic's pitch, at the root      2. the fishermen by the boiling cleft, and the Pelipper that wait for the fish to come up done
               3. the lookout: the cave on the short tip, and the Rufflet learning to go off the edge      4. the beacon, on the highest piece of it
               5. what's on the rocks to the south-east, from the one night the beacon blinked      6. the far bank, that only the fire Pokemon use
0 the sea and the fire, 1 the shore, 2 the tongue, 4 the beacon's knoll, 5 the lookout's crag.

WHAT IT IS BUILT OF   Only what the Warfort built: the wall across the top of the tongue with a gap in it for the road, and the light.  The legion's tan stone, brought out by cart; you can see it a long way off against the black.
NOBODY ELSE HAS   The Beacon: one round tower, twice as tall as it needs to be, with the fire on the very top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 76, 56
d = Canvas(W, H, '~'); R = lambda *p: d.area('.', *p)
# ---- the land it ran out of, and the tongue
R((-1, 33), (4, 32), (9, 34), (13, 36), (18, 35), (21, 36), (25, 35), (30, 35), (40, 36), (46, 42), (52, 42), (56, 45), (54, 49), (47, 51), (44, 55), (39, 58), (-1, 58))
R((28, 41), (24, 37), (23, 32), (26, 28), (27, 23), (28, 17), (26, 13), (27, 9), (25, 5), (23, -2), (43, -2), (43, 4), (42, 8), (41, 12), (43, 17), (44, 21), (40, 26), (41, 33), (43, 41))
R((31, 14), (25, 15), (20, 10), (13, 9), (9, 12), (4, 13), (0, 17), (4, 20), (5, 25), (9, 28), (13, 26), (18, 28), (23, 25), (31, 25))
R((38, 29), (46, 30), (50, 28), (53, 24), (52, 19), (50, 14), (52, 9), (56, 5), (60, 2.5), (65, 1.5), (67, 6), (70, 11), (71, 17), (68, 23), (70, 27), (75, 31), (73, 36), (69, 38), (66, 43), (59, 44), (54, 47), (46, 46), (40, 41))
# ---- what broke off it, standing in the sea
R((44, 9), (47, 8), (49, 11), (48, 15), (45, 14), (43, 12)); R((62, 48), (67, 47), (71, 50), (69, 54), (64, 55), (60, 52)); R((13, 6), (15, 3), (18, 1), (21, 0.5), (22, 2.5), (20, 5), (17, 7), (14, 7.5)); R((73, 44), (77, 43), (77, 49), (73, 49))
# ---- the crack
d.run('%', 4, (13, 59), (18, 53), (25, 50), (32, 48), (38, 45), (42, 41), (44, 37), (44.5, 32), (46, 26))
d.area('%', (42, 31), (41.5, 28), (43, 25), (45, 22.5), (47, 22), (49, 23.5), (50, 26), (50, 28), (47, 31)); d.g[29, 42] = '%'
# ---- the road out, the turning to the beacon, and what goes to the lookout
RD_ = lambda w, *p: d.run('_', w, *p, on='.')
RD_(5, (-2, 46.5), (4, 46.5)); RD_(4, (3, 46), (11, 46), (17, 44), (24, 43), (30, 41), (34, 37), (34, 31), (33, 24), (34, 17), (33, 11), (33, 4)); RD_(6, (33, 5), (33, -3))
RD_(3, (35, 34.5), (43, 34.5)); RD_(3, (46, 34.5), (52, 34.5), (53, 30), (55, 27.5), (58.5, 26), (58.5, 18))
# ---- wood on the old land, and what will grow
d.area('#', (-1, 34), (5, 34), (11, 37), (13, 40), (6, 42), (-1, 42), on='.'); d.area('#', (-1, 51), (5, 51), (8, 53), (12, 58), (-1, 58), on='.')
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (4, 49), (9, 50), (13, 50), (15, 53), (10, 54), (6, 52)); G('a', (13, 39), (19, 39), (23, 41), (15, 43), (7, 44), (8, 42)); G('a', (27, 32), (31, 28), (32, 35), (28, 39)); G('r', (36, 37), (40, 37), (40, 40), (36, 43)); G('a', (29, 6), (30, 10), (31, 14), (28, 13), (27, 5)); G('a', (37, 10), (40, 14), (41, 20), (37, 24), (36, 18))
G('r', (30, 51), (38, 48), (43, 44), (46, 47), (40, 51), (34, 57), (24, 57), (26, 53)); G('a', (47, 38), (52, 39), (56, 43), (50, 46), (46, 44)); G('a', (62, 24), (67, 25), (72, 30), (70, 34), (65, 34), (65, 29), (61, 27)); G('r', (54, 38), (62, 37), (68, 36), (65, 41), (58, 42)); G('a', (20, 13), (26, 16), (29, 18), (22, 19), (19, 18)); G('a', (4, 17), (8, 21), (10, 26), (6, 24)); G('a', (18, 22), (24, 20), (29, 20), (29, 23), (18, 24)); G('a', (62, 6), (66, 9), (68, 15), (65, 14), (60, 10), (56, 10))
COVER = d.text()
KEY = dict(r='tg_red', a='tg_ash')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(W, H, 61, rock('basalt'), "0-55| 0", COVER, KEY, wood=['x_dead_char', 'x_tree_char', 'x_pine_char'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('street', 'iron'), ('patch', 'S_floorpatch_')], steps='basalt', shade='n', hedge='char', ground=G4, pond=('auto', 'Magma', 'pf'))
low = np.isin(h.c, ['~', '%']); far = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
top = Canvas(W, H, '2'); T = lambda k, *p: top.area(k, *p)
T('4', (46, -1), (76, -1), (76, 20), (70, 24), (46, 24)); T('5', (-1, 5), (21, 5), (22, 14), (17, 18.5), (15, 21), (9, 21), (6, 17), (-1, 15)); T('2', (12, 0), (23, 0), (23, 9), (12, 9)); T('3', (17, 0), (23, 0), (23, 5), (18, 5)); T('3', (42, 7), (50, 7), (50, 16), (42, 16)); T('3', (72, 42), (78, 42), (78, 50), (72, 50))
h.ht = np.minimum(far(~low), top.g.astype(int)); h.ridges = True; h.settle()
stack = h.box(12, 0, 23, 8) | h.box(42, 7, 50, 16) | h.box(72, 42, 75, 50); h.rocky |= stack & (h.ht > 0)
h.flight(57, 22, 3, 2, 'basalt')
h.wet = low & (h.ht == 0); h.wild &= h.ht == 2
# ---- the tongue is black; the land it came out of is ash.  The edge of it is the edge of the flow.  And the sea and the fire come right up to the rock
flow = Canvas(W, H, '.'); flow.area('L', (12, 28), (16, 38), (12, 43), (16, 47), (13, 51), (8, 54), (9, 59), (76, 57), (76, -1), (-1, -1), (-1, 28))
lava = flow.g == 'L'; s = shapes(lava); r = h.roles(); L4 = [K.P1('L_f%d' % i) for i in range(4)]; SEA, FIRE = RC.vauto('rejuvenation', 'Sea deep', 0), RC.vauto('pf', 'Magma', 0)
for y in range(H):
    for x in range(W):
        if h.wet[y, x]: h.raws.append((1, x, y, FIRE if h.c[y, x] == '%' else SEA)); continue
        near = h.c[max(0, y - 1):y + 2, max(0, x - 1):x + 2]
        if h.ht[y, x] == 1 and (x, y) in r: h.raws.append((0, x, y, (FIRE if (near == '%').any() else SEA) if r[(x, y)] in ('nw', 'ne', 'sw', 'se') or h.rocky[y, x] else L4[(y % 2) * 2 + x % 2] if lava[y, x] else G4[y % 2][x % 2]))
        elif not lava[y, x] or h.rocky[y, x]: continue
        elif s[y, x] and (x, y) not in r and h.c[y, x] not in '_=#': h.raws.append((1, x, y, K.P1('L_floorpatch_%02d' % s[y, x])))
        else: h.raws.append((0, x, y, L4[(y % 2) * 2 + x % 2]))
# ---- the iron walk
def iron(x0, y0, x1, y1): h.clear(x0, y0, x1, y1); h.raws.extend((z, x, y, K.P1('lm_grate') if z == 0 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2))
iron(40, 33, 49, 35)
h.mouth(13, 20)
sq = lambda n, c, r: max(l[r][c] for l in K.STAMPS[n]['layers'])                                       # one square of a piece
def stone(cells, z=2): h.raws += [(z, x, y, sq(*p)) for (x, y), p in cells.items() if sq(*p)]
stone({(x, y): ('stt_wall_m', 0, r) for x in (26, 27, 38, 39, 40) for r, y in enumerate((3, 4, 5))})      # the wall across the top of the tongue
stone({(58 + c, 9 + j): ('stt_tower_round', c, r) for j, r in enumerate((0, 1, 2, 3, 3, 3, 4, 4, 5)) for c in (0, 1, 2)}, 1)      # the Beacon
for n, x, y in (('pf_signpost', 8, 48), ('pf_signpost', 36, 26), ('pf_signpost', 52, 37),
                # the medic's pitch
                ('wr_tent_w', 26, 36), ('hb_washline', 20, 38), ('wr_supply', 17, 40), ('hb_barrel2', 25, 38), ('hb_boxes2', 15, 40),
                # the gate of the cape
                ('stt_tower_round', 28, 0), ('stt_tower_round', 36, 0), ('wr_ban_ash', 29, 6), ('wr_ban_ash', 36, 6), ('wr_sandbags', 37, 7), ('wr_sandbags', 38, 7), ('wr_firering', 38, 10), ('pf_logbench', 37, 12),
                ('pf_wagon', 36, 21), ('hb_boxes', 38, 19), ('hb_keg', 36, 23),                                                                                   # turned back, and waiting
                # the fishermen, and what the cleft does for them
                ('hb_fish', 50, 36), ('hb_keg', 54, 36), ('hb_barrel2', 49, 37), ('pf_logbench', 54, 33), ('wr_firering', 57, 34), ('hb_boat1', 47, 17), ('wr_picket', 39, 31), ('wr_picket', 50, 31),
                ('fw_smoke_a', 42, 21), ('fw_smoke_a', 44, 19), ('fw_smoke_a', 46, 19), ('fw_smoke_a', 47, 21), ('fw_smoke_a', 50, 22), ('fw_smoke_a', 41, 25), ('fw_smoke_w', 45, 17), ('fw_smoke_w', 43, 18), ('fw_smoke_w', 49, 20),
                ('cs_wrockb0', 43, 23), ('cs_wrockb1', 47, 22), ('cs_wrockb0', 41, 27), ('cs_wrockb1', 45, 20), ('cs_wrockb0', 49, 23),
                # the lookout
                ('cv_nest', 13, 14), ('x_boulder_basalt', 17, 20), ('S_rock0', 11, 21), ('S_rubble1', 15, 21),
                # the beacon
                ('pf_beacon', 58, 7), ('pf_beacon', 55, 15), ('pf_beacon', 61, 14), ('wr_ban_ash', 56, 19), ('wr_ban_ash', 60, 19), ('hb_crates4', 62, 20), ('nt_log', 63, 19), ('nt_log', 64, 18), ('wr_tent_r', 61, 10),
                # the night it blinked
                ('wr_tower_wreck', 63, 50), ('cv_drift', 68, 53), ('cv_drift', 58, 51), ('cv_drift', 60, 46), ('hb_buoy', 57, 54), ('hb_buoy', 72, 47), ('hb_boxes', 66, 51), ('hb_barrel2', 62, 51), ('cv_drift', 71, 55),
                # stones, in the sea and under the faces
                ('x_boulder_basalt', 7, 31), ('x_boulder_basalt', 22, 33), ('x_boulder_basalt', 52, 3), ('x_boulder_basalt', 73, 9), ('cs_wrockb0', 21, 31), ('cs_wrockb1', 9, 32), ('cs_wrockb0', 23, 8), ('cs_wrockb0', 71, 40), ('cs_wrockb1', 52, 51), ('cs_wrockb0', 50, 6), ('cs_wrockb1', 74, 21), ('cs_wrockb1', 2, 12), ('x_boulder_basalt', 38, 17), ('x_boulder_basalt', 68, 33),
                # where it's thin, and shows
                ('gd_crack1', 32, 43), ('gd_crack0', 26, 46), ('gd_crack1', 38, 39), ('gd_crack0', 48, 39), ('gd_crack1', 45, 43), ('gd_crack0', 47, 47), ('gd_crack1', 41, 49), ('gd_crack0', 38, 53), ('gd_crack1', 43, 52), ('gd_crack1', 51, 32), ('gd_crack0', 56, 40), ('gd_crack0', 33, 54)): h.put(n, x, y)
L = h.life
L('PELIPPER', 50, 40, face='left', why='waits by the crates for the ones that come up done')
L('PELIPPER', 49, 39, face='right', why='has got there first')
L('WINGULL', 47, 14, 'flies', [(41, 18), (45, 24), (51, 20), (53, 13)], why='goes round and round in the steam, and picks out what the fire has cooked')
L('OCTILLERY', 45, 16, 'swims', [(43, 17), (45, 18)], why='likes the sea hot, and has found where it is')
L('RUFFLET', 7, 22, face='left', why="stands at the edge where the hot wind comes up, and hasn't gone yet")
L('RUFFLET', 9, 24, face='left', why='will go if the other one goes')
L('BRAVIARY', 4, 14, 'flies', [(2, 26), (12, 32), (22, 30), (16, 22), (12, 14)], why='rides the hot air off the tip, over and over, to show them how')
L('MASCHIFF', 30, 6, face='down', why="the pickets' dog, awake")
L('MASCHIFF', 37, 10, 'sleeps', why="the pickets' other dog")
L('MUDBRAY', 38, 23, face='left', why="has been in front of that wagon since the cape was shut")
L('MAGMAR', 38, 50, face='left', why='shows the little ones how to put a hand in the fire')
L('MAGBY', 36, 51, face='up', why='has put its hand in, and is very pleased')
L('MAGBY', 40, 50, face='left', why="hasn't dared yet")
L('TURTONATOR', 46, 48, 'sleeps', why='sleeps on the thin place, shell down, because it is warm underneath')
L('NUMEL', 20, 42, face='down', why="carries the medic's water, and is waiting to be unloaded")
L('SKARMORY', 63, 14, face='left', why="sharpens its wings on the beacon's rock, and nobody has ever told it not to")
L('DHELMISE', 59, 49, 'swims', [(61, 45), (68, 45), (72, 50), (70, 54), (59, 54)], face='right', why="goes round the wreck.  It was her anchor")
L('WINGULL', 64, 49, face='left', why="has the best seat on the wreck")
L('WINGULL', 52, 21, 'flies', [(45, 15), (42, 22), (48, 26)], why='round the steam the other way, and gets there second')
L('SLUGMA', 31, 53, 'walks', [(35, 52), (30, 54)], why='up and down the bank; if it stops it sets')
L('SALANDIT', 44, 48, 'bolts', face='right', why="was after the big one's warm place")
L('KRABBY', 65, 38, face='down', why='goes through what the sea has brought up from the wreck')
L('KRABBY', 66, 36, face='left', why='has found a spoon, and is not sharing it')
L('MANTYKE', 12, 31, 'swims', [(18, 31), (20, 29), (14, 30)], why='practises jumping in the bay, where nobody big can see')
L('MANTYKE', 17, 33, 'swims', [(12, 32), (15, 30)], why='keeps score')
L('WAILMER', 6, 5, 'swims', [(11, 8), (9, 4), (4, 8)], why='comes in as far as the water is warm, and no further')
