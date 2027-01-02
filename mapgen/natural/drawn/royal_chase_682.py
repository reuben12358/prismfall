"""The Royal Chase (682).  The idea: the bank was built to keep them in.  It's a king's deer park: a great ring of turfed bank with a fence on it, all the way round, and it fell in at six places before
anybody living was born, and nothing's ever left.
THE BIG THING  The pale: the ring itself, from the bridleway round to the water and back, with the wood on both sides of it, and the stew pond in the middle.
Small places: the lodge, half of it down, so that the hearth's out of doors; the keeper's own house, squared logs and a slate roof like everything
the crown built in this wood, and six hutches beside it with all their doors open (the house is Marl's); the pond and the island in it; and the warm stones on the knoll.
0 the park, 1 the bank, 2 the lodge's terrace and the knoll."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
RING = ((28, 14), (33, 10), (42, 8), (51, 9), (57, 13), (60, 19), (68, 19.5), (76, 20), (79, 26), (79, 40), (77, 49), (70, 55), (58, 57), (44, 59), (30, 60), (16, 61), (8, 54), (6, 42), (8, 32), (13, 26))
d = Canvas(84, 64, '#')
# ---- the ring, a strip of turf through the wood
d.run('.', 5, *RING)
# ---- outside it: the way in from the north, the hay meadow by the gardeners' fence, the gate, and the corner nobody goes to
d.area('.', (39, -1), (46, -1), (46, 7), (45, 9), (40, 9), (38, 6)); d.area('.', (62, 12), (68, 10), (76, 11), (85, 11), (85, 22), (81, 22), (76, 18), (68, 18), (60, 18), (59, 14)); d.area('.', (78, 29), (85, 29), (85, 36), (78, 36)); d.area('.', (72, 54), (78, 54), (80, 57), (77, 60), (73, 59))
# ---- the lodge's garden
d.area('.', (12, 14), (17, 11), (27, 11), (28, 24), (24, 26), (20, 26), (12, 24))
# ---- inside: the north glade, the crossing, the long ride to the lodge, the pond, the keeper's, and the two glades in the south
d.area('.', (39, 10), (47, 10), (52, 15), (56, 17), (56, 21), (50, 23), (43, 22), (40, 18), (38, 14)); d.area('.', (48, 20), (56, 20), (60, 27), (64, 30), (62, 35), (55, 31), (48, 28))
d.area('.', (17, 28), (26, 28), (38, 26), (48, 24), (52, 30), (40, 32), (28, 35), (19, 34)); d.area('.', (27, 33), (36, 30), (56, 30), (61, 35), (60, 44), (54, 48), (40, 49), (30, 47), (27, 41), (24, 37))
d.area('.', (65, 23), (77, 23), (78, 36), (70, 37), (62, 36), (63, 29)); d.area('.', (58, 43), (62, 46), (70, 46), (76, 46), (76, 51), (70, 54), (57, 53), (55, 48))
d.area('.', (25, 46), (34, 46), (52, 47), (52, 51), (42, 52), (30, 54), (25, 54)); d.area('.', (9, 43), (20, 40), (27, 42), (27, 54), (24, 59), (14, 59), (8, 51))
# ---- the brook, and the pond
d.run('~', 3, (-3, 36), (6, 37), (14, 36), (22, 36), (32, 39)); d.run('~', 3, (50, 44), (54, 47), (53, 52), (50, 58), (49, 68))
d.area('~', (31, 38), (36, 35), (41, 32), (51, 31), (56, 34), (56, 39), (53, 44), (47, 46), (37, 46), (31, 43)); d.area('.', (40, 38), (43, 35), (48, 35), (49, 39), (46, 41), (43, 42), (40, 42))
# ---- the rides
d.run('_', 3, (42.5, -3), (42.5, 9), (45, 14), (50, 20), (54, 26), (62, 31), (72, 32), (87, 32), off='~'); d.run('_', 3, (51, 21), (57, 17), (66, 16), (87, 16), off='~'); d.run('_', 3, (53, 25), (44, 28), (32, 30), (23, 31), off='~'); d.run('_', 5, (22.5, 25), (22.5, 31))
d.run('_', 2, (28, 31), (26, 36), (25, 44), (25, 53), (22, 56), (18, 56), off='~'); d.run('_', 2, (66, 32), (60, 38), (58, 46), (58, 52), (68, 52), (73, 56), off='~'); d.run('_', 2, (58, 49), (44, 49), (32, 50), (25, 50), off='~'); d.run('_', 2, (73, 30), (73, 32))
# ---- what grows where the ride doesn't go
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (39, 10), (42, 12), (44, 18), (41, 20), (38, 14)); G('"', (47, 11), (52, 15), (56, 16), (52, 18), (48, 15)); G('l', (17, 29), (20, 29), (20, 33), (25, 33), (24, 35), (18, 34)); G('"', (30, 27), (40, 26), (40, 27), (32, 29)); G('"', (30, 32), (40, 31), (36, 33), (33, 35), (29, 34)); G('"', (55, 21), (58, 24), (60, 27), (57, 27), (55, 24))
G('l', (28, 41), (30, 43), (33, 46), (37, 47), (34, 49), (28, 48)); G('"', (57, 35), (59, 35), (58, 42), (55, 46), (54, 44)); G('"', (60, 41), (62, 46), (70, 46), (76, 46), (76, 48), (66, 50), (60, 50)); G('"', (27, 51), (42, 50), (42, 52), (30, 54), (26, 54)); G('"', (62, 34), (66, 34), (72, 34), (74, 36), (64, 37))
G('g', (61, 12), (68, 10), (69, 13), (64, 14)); G('g', (72, 11), (84, 11), (84, 14), (74, 14)); G('g', (76, 18), (82, 18), (82, 21), (77, 20)); G('l', (9, 43), (13, 42), (10, 48), (10, 54), (8, 50)); G('v', (72, 54), (75, 54), (75, 58), (73, 59)); G('v', (77, 54), (80, 57), (77, 60), (76, 58))
COVER = d.text()
KEY = dict(v='tg_violet', l='tg_lime', g='tg_gold')
h = Sketch(84, 64, 53, rock('moss'), "0-63| 0", COVER, KEY, wood=['nt_dark_sh', 'nt_round_sh', 'nt_dark_sh'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'Dirt', 'rejuvenation')], steps='moss')
R = Canvas(84, 64, '.'); R.run('#', 3, *RING); near = ND.binary_dilation(np.isin(h.c, ['_', '~']), np.ones((3, 3))); h.ht = np.where((R.g == '#') & ~near, 1, h.ht)
TERRACE = mass(h, 0, 2, (10, 9), (30, 9), (30, 28), (10, 28)); KNOLL = mass(h, 0, 2, (10, 45), (15, 43), (20, 43), (24, 46), (24, 52), (22, 55), (11, 55), (9, 50))
h.wild &= ~KNOLL; h.cleared |= KNOLL; h.ridges = True; h.settle(); h.wet &= h.c == '~'
h.flight(20, 26, 5, 2, 'moss'); h.flight(17, 53, 2, 2, 'moss')
h.planks(24, 34, 27, 39, 'pier'); h.planks(44, 30, 46, 35, 'pier'); h.planks(51, 48, 56, 49, 'pier')
# ---- the fence on the bank: what's standing, and nothing where it isn't
for a, b, y in ((33, 36, 9), (48, 50, 8), (17, 22, 60), (26, 29, 60), (31, 35, 59), (39, 42, 59), (55, 57, 57)): h.fence(a, b, y)
for x, ys in ((6, (41, 42, 43, 45)), (7, (50, 51)), (78, (24, 36, 37, 38, 40))): h.tile(RAIL['w'], *[(x, y) for y in ys])
for n, x, y in (('nt_log', 56, 14), ('nt_log', 46, 57), ('nt_log', 7, 38), ('x_boulder_moss', 4, 33), ('x_boulder_moss', 76, 52)): h.put(n, x, y)
# ---- the lodge.  This end of it's still standing
S0 = K.STAMPS['sh_cot']; K.STAMPS['sh_cot1'] = dict(S0, layers=[[[0 if c == 0 and r < 3 else t for c, t in enumerate(Q)] for r, Q in enumerate(L)] for L in S0['layers']])      # the same house without the loose beam
h.house('sh_cot1', 22, 18)
h.tile('nr_wall_w', (13, 16)); h.tile('nr_wall_m', (14, 16), (15, 16), (16, 16), (17, 16)); h.tile('nr_wall_e', (18, 16)); h.tile('nr_wall_v', (13, 17), (13, 18), (13, 20), (18, 17)); h.put('mn_fire', 15, 17);
for x, y in ((14, 19), (15, 19), (16, 19), (17, 19), (14, 20), (15, 20), (16, 20), (17, 20), (18, 20), (15, 21), (16, 21), (18, 21)): h.raws.append((1, x, y, K.P1('bw_h')))
h.tile('nt_rocks_s0', (14, 22)); h.tile('nt_rocks_s2', (18, 22)); h.put('pf_stonebench', 20, 21)
F = [4939, 4941, 5639]
h.tile(F[0], (25, 20), (26, 20), (25, 21), (26, 21)); h.tile(F[1], (25, 22), (26, 22)); h.tile(F[0], (14, 25), (15, 25)); h.tile(F[1], (16, 25))
# ---- the keeper's: the cottage, its back to the bank, and six hutches with the doors open
h.house('tl4', 72, 28)
for x, y in ((65, 25), (66, 25), (67, 25), (65, 27), (66, 27), (67, 27)): h.tile('lm_junk0', (x, y))
h.fence(65, 67, 24); h.fence(65, 67, 26)
for n, x, y in (('hb_barrel2', 65, 28), ('hb_barrel', 76, 28), ('hb_barrel', 68, 28), ('pf_hounds', 45, 20)): h.put(n, x, y)
# ---- the hay by the back fence
for n, x, y in (('pf_hayrick', 69, 13), ('pf_hayrick', 77, 12)): h.put(n, x, y)
h.tile(RAIL['w'], (80, 11), (80, 12), (80, 13), (80, 19), (80, 20), (80, 21))
# ---- the island, and a boat to it for whoever doesn't like the bridge
for n, x, y in (('hb_boat1', 51, 36), ('pf_stonebench', 42, 37), ('nt_stump', 47, 38), ('nt_reed1', 38, 34), ('nt_reed1', 37, 35), ('nt_reed1', 33, 44), ('nt_reed1', 34, 45), ('nt_reed1', 55, 41), ('nt_reed1', 54, 42), ('nt_reed1', 41, 42), ('nt_reed1', 8, 35), ('nt_reed1', 52, 53)): h.put(n, x, y)
# ---- the knoll, and the stones on it that hold the sun
for n, x, y in (('dk_rock_big', 12, 47), ('x_boulder_sandstone', 18, 46), ('x_boulder_sandstone', 13, 51), ('x_boulder_sandstone', 20, 48)): h.put(n, x, y)
# ---- what each of the small creatures was told to look for: one yellow bush among the blue, and a patch of clover
h.tile(5638, (58, 29), (58, 30), (56, 30)); h.tile(F[0], (60, 28), (55, 31), (54, 30), (61, 29)); h.tile('gr_clover0', (30, 49), (32, 48), (31, 50)); h.tile('gr_clover1', (30, 48), (32, 50), (33, 49)); h.put('nt_azalea2', 29, 46)
for n, x, y in (('pf_signpost', 39, 8), ('pf_signpost', 76, 34), ('nt_log', 47, 12), ('pf_p_web', 29, 54)): h.put(n, x, y)
for n, x, y in (('nt_olive', 51, 28), ('nt_dark_sh', 34, 12), ('nt_round_sh', 56, 6), ('nt_dark_sh', 48, 5), ('nt_dark_sh', 60, 10), ('nt_dark_sh', 10, 41), ('nt_round_sh', 13, 40), ('nt_dark_sh', 28, 56), ('nt_round_sh', 34, 55), ('nt_dark_sh', 41, 56), ('nt_round_sh', 13, 62), ('nt_dark_sh', 31, 62), ('nt_dark_sh', 39, 20), ('nt_olive', 33, 26), ('nt_olive', 28, 44),
                ('nt_dark_sh', 70, 47), ('nt_olive', 63, 48), ('nt_round_sh', 60, 53), ('nt_dark_sh', 38, 51), ('nt_olive', 45, 51), ('nt_dark_sh', 3, 46), ('nt_round_sh', 80, 42), ('nt_dark_sh', 80, 25), ('nt_olive', 39, 13), ('nt_dark_sh', 12, 11), ('nt_round_sh', 15, 12), ('nt_dark_sh', 47, 57), ('nt_olive', 65, 34)): h.tree(n, x, y)
# ---- nothing's ever left
h.life('THIEVUL', 38, 8, 'stands', face='right', why='on top of the bank, watching who comes in.  Its family were what the bank was for')
h.life('NICKIT', 62, 50, 'bolts', face='left', why='has not got the nerve for it yet')
h.life('VIVILLON', 14, 14, 'flies', path=[(27, 14), (27, 22), (14, 22)], why='was one of the small creatures, last year; it still comes back to the porch')
h.life('SMOLIV', 15, 21, 'sleeps', why='in front of the hearth, out of habit; there has been no fire in it for two reigns')
h.life('OINKOLOGNE', 19, 31, 'grazes', face='left', why='knows where the acorns are')
h.life('LECHONK', 18, 29, 'grazes', face='right', why='knows where the big one is')
h.life('LECHONK', 19, 33, 'bolts', face='left', why='found one, and is not going to share it')
h.life('PINSIR', 49, 13, 'stands', face='left', why='this is its log')
h.life('JIGGLYPUFF', 45, 37, 'stands', face='down', why='on the island, singing to a full house')
h.life('FURRET', 43, 39, 'sleeps', face='right', why='got as far as the second verse')
h.life('MARILL', 45, 40, 'sleeps', face='left', why='did not get that far')
h.life('YANMA', 33, 41, 'flies', path=[(54, 41), (54, 33)], face='right', why='up and down the pond all day; every gnat on it knows the timetable')
h.life('SURSKIT', 38, 44, 'swims', path=[(49, 44)], face='right', why='skates along the south bank')
h.life('SPIDOPS', 31, 53, 'stands', face='down', why='no nets in the Chase, the ranger says.  Nobody has explained that to this one')
h.life('HOPPIP', 80, 13, 'flies', path=[(64, 13)], face='left', why='goes across the hay with the wind and walks back')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
