"""Coppice Ride (595).
What it is: one hazel wood in seven pieces, and they cut a piece a year, so between one end of the ride and the other you walk through seven years.
The big thing: the wood itself, dark and shut, with seven clearings let into it, each a different age of the same trees: bare stools, then bluebells and first shoots, then switches, then bushes,
then young trees, then nearly, then the tall ones that are next.  Pale at the west end, dark at the east.  The Ebb bends through the young end with a ferry on it.
Who lives here: Timburr for the hauling; bees; whatever eats new shoots, and the dog that's meant to stop it; and in the piece that's never been cut, the ones who don't want it cut.
The small places: the woodward's yard with the clamp smoking; the ferry; the shrine on its knoll, where the trees stop and you see the Crownwall for the first time; the eighth piece, that isn't on any post.
0 the wood, 2 the shrine's knoll, 3 to 7 the end of the Crownwall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(110, 72, '#')
A = lambda *p: d.area('.', *p)
# ---- the ride's own verges
RIDE_W = ((-3, 37), (7, 38), (16, 37), (23, 36)); RIDE_E = ((35, 36), (42, 37), (50, 37), (57, 38), (64, 42), (71, 43), (77, 41), (83, 37), (92, 37), (100, 37), (105, 36), (113, 36))
d.run('.', 8, *RIDE_W); d.run('.', 7, *RIDE_E)
# ---- the seven, and they're none of them square: a panel is whatever fits between two old banks
A((6, 41), (19, 40), (22, 44), (21, 51), (20, 57), (14, 57), (9, 53), (7, 47))                                          # one
A((10, 34), (8, 28), (11, 20), (17, 15), (24, 14), (28, 17), (28, 22), (26, 30), (25, 35))                                        # two
A((36, 34), (37, 26), (38, 18), (42, 15), (50, 14), (52, 19), (50, 27), (52, 34))                                       # three
A((53, 34), (52, 28), (54, 21), (57, 22), (60, 26), (62, 33), (63, 39), (56, 38))                                       # four
A((62, 46), (72, 47), (78, 43), (82, 46), (80, 54), (75, 59), (67, 59), (61, 54))                                       # five
A((86, 40), (100, 40), (106, 44), (104, 50), (96, 53), (88, 50), (84, 45))                                              # six
A((79, 35), (77, 27), (80, 19), (85, 15), (93, 15), (98, 20), (97, 28), (101, 35))                                      # seven
# ---- and the one that isn't on a post, with a way in from five that you have to look for
A((84, 55), (90, 54), (95, 58), (92, 63), (85, 63), (81, 60)); A((74, 56), (83, 57), (83, 60), (74, 59))
# ---- the shrine's knoll, open to the wall behind it; the way up to it
A((58, 6), (76, 6), (78, 11), (75, 18), (70, 21), (63, 21), (58, 17)); A((64, 21), (71, 21), (71, 32), (74, 42), (64, 42), (65, 31))
# ---- the yard
A((41, 46), (50, 43), (59, 46), (61, 51), (59, 57), (50, 59), (42, 57), (38, 52)); A((49, 38), (54, 38), (54, 46), (49, 46))
# ---- the Ebb
d.run('~', 8, (39, -5), (38, 5), (34, 12), (31, 20), (30, 28), (29, 34), (29, 38), (27, 43), (25, 49), (27, 57), (33, 64), (41, 69), (47, 77))
# ---- an eyot, where it widens
d.area('~', (23, 54), (32, 54), (39, 60), (43, 67), (34, 68), (25, 60)); d.area('.', (29, 58), (33, 58), (36, 61), (36, 64), (33, 64), (30, 61))
# ---- bluebells, and the long grass
G = lambda k, *p: d.area(k, *p, on='.')
G('k', (7, 43), (18, 41), (20, 46), (20, 50), (15, 52), (18, 56), (14, 56), (9, 52)); G('l', (40, 19), (43, 16), (50, 16), (51, 20), (48, 27), (50, 32), (45, 32), (42, 26)); G('v', (9, 27), (12, 20), (18, 16), (22, 17), (20, 24), (14, 30), (10, 31)); G('v', (21, 15), (26, 16), (26, 21), (22, 20)); G('v', (18, 28), (23, 22), (27, 20), (26, 29), (22, 33), (17, 33))
G('"', (78, 27), (81, 19), (86, 16), (86, 24), (83, 30), (79, 33)); G('"', (90, 17), (94, 16), (97, 20), (96, 28), (99, 33), (92, 33), (90, 26)); G('"', (86, 42), (94, 41), (93, 47), (88, 49), (85, 45)); G('"', (98, 44), (105, 45), (103, 50), (97, 52))
G('"', (62, 48), (68, 48), (66, 58), (61, 53)); G('"', (74, 47), (81, 47), (79, 54), (74, 54)); G('"', (54, 24), (57, 24), (60, 30), (60, 36), (54, 33)); G('"', (41, 48), (45, 46), (44, 56), (40, 53)); G('"', (54, 47), (59, 47), (60, 51), (57, 52)); G('"', (83, 58), (86, 56), (86, 62), (83, 61)); G('"', (91, 57), (95, 58), (92, 62), (90, 61)); G('"', (59, 8), (64, 8), (62, 14), (59, 15)); G('"', (72, 9), (77, 9), (74, 17), (71, 17))
# ---- the ride, the yard's track, the knoll's path, the way round by the footbridge
d.run('=', 4, *RIDE_W, off='~'); d.run('=', 4, *RIDE_E, off='~'); d.run('=', 3, (51, 38), (53, 44), (51, 51), off='~'); d.run('=', 2, (52, 51), (46, 52), off='~'); d.run('=', 3, (67, 22), (67, 27), (69, 34), (69, 42), off='~')
d.run('=', 2, (17, 36), (18, 29), (22, 25), (28, 24), off='~'); d.run('=', 2, (34, 24), (39, 25), (39, 32), (40, 36), off='~'); d.run('=', 2, (12, 38), (12, 41), (15, 46), off='~'); d.run('=', 2, (84, 36), (86, 29), (87, 22), off='~#')
d.area('.', (-1, 35), (5, 35), (5, 36), (-1, 36), on='='); d.area('#', (-1, 33), (3, 33), (3, 34), (-1, 34)); d.area('#', (-1, 41), (3, 41), (3, 42), (-1, 42))
COVER = d.text()
KEY = dict(v='tg_violet', k='tg_straw', l='tg_lime')
h = Sketch(110, 72, 60, rock('chalk'), "0-71| 0", COVER, KEY, wood=['tr_oak2'], water=('auto', 'Still water', 'rejuvenation'), sand='Sand shore_2', roads=[('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
# ---- the end of the wall, coming in out of the wood from the north-west, and the knoll in front of it
edge(h, 1, (0, -1), (47, 0), (50, 3), (53, 8), (55, 14), (57, 19), (61, 22), (73, 21), (76, 17), (79, 13), (82, 9), (90, 11), (98, 12), (105, 13))
edge(h, 2, (0, -1), (48, -1), (51, 2), (54, 6), (56, 13), (58, 18), (62, 21), (72, 20), (75, 16), (78, 12), (81, 8), (89, 10), (99, 11), (106, 12))
edge(h, 3, (0, -1), (52, 0), (55, 2), (60, 4), (68, 6), (77, 5), (80, 7), (88, 9), (100, 10), (107, 11))
edge(h, 4, (0, -1), (56, 0), (61, 3), (69, 5), (76, 4), (81, 6), (87, 8), (101, 9))
edge(h, 5, (0, -1), (62, 1), (70, 4), (75, 3), (82, 5), (86, 7), (102, 8))
edge(h, 6, (0, -1), (63, 0), (71, 3), (74, 2), (83, 4), (92, 5), (103, 6))
edge(h, 7, (0, -1), (72, 1), (84, 2), (93, 3), (104, 4))
h.settle(); h.flight(66, 21, 3, 2, 'chalk')
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
def bloom(k, *at): h.tile((4939, 4941, 5639)[k], *at)
STOOL = 5147
# ---- year one: cut to the ground last winter.  Stools in the rows somebody planted them in, the poles tied up and waiting
STOOLS = ((9, 43), (11, 43), (16, 43), (18, 42), (8, 45), (10, 45), (13, 45), (17, 45), (19, 45), (9, 47), (11, 47), (13, 48), (16, 47), (18, 47), (20, 48), (10, 49), (12, 50), (15, 49), (17, 49), (19, 50), (11, 52), (13, 52), (14, 54), (16, 54), (19, 53))
# ---- year two: the same stools with a foot of growth on them, and the light let in, so the bluebells come
SHOOTS = ((23, 17), (25, 19), (13, 20), (16, 18), (19, 17), (12, 23), (15, 22), (18, 20), (21, 19), (11, 26), (14, 25), (17, 24), (20, 22), (10, 29), (13, 28), (16, 27), (19, 29), (21, 31), (24, 28), (22, 28), (24, 31), (12, 31))
# ---- year three: switches, taller than you if you sit down
for x, y in ((41, 18), (44, 16), (47, 15), (50, 15), (40, 21), (43, 20), (46, 20), (49, 19), (42, 23), (45, 23), (48, 23), (43, 26), (46, 26), (44, 29), (47, 29), (50, 28), (43, 31), (48, 32)): h.put('nt_sapling', x, y)
# ---- year four: bushes, shoulder high, and the hives stood in among them
put(('nt_shrub0', 55, 23), ('nt_shrub1', 57, 26), ('nt_shrub0', 54, 27), ('nt_shrub0', 60, 28), ('nt_shrub1', 53, 31), ('nt_shrub0', 57, 30), ('nt_shrub1', 60, 32), ('nt_shrub0', 57, 34), ('nt_shrub0', 61, 36), ('hb_cask', 56, 28), ('hb_cask', 59, 26), ('hb_cask', 59, 34))
# ---- year five: they've got a trunk apiece
tree('nt_lime2', (63, 48), (67, 47), (72, 47), (76, 46), (79, 47), (62, 52), (66, 51), (70, 51), (74, 51), (78, 51), (65, 55), (69, 55), (73, 56), (77, 54))
# ---- year six: nearly
tree('tr_oak', (86, 41), (90, 41), (95, 41), (99, 42), (103, 44), (85, 45), (89, 45), (92, 45), (96, 46), (100, 46), (89, 49), (93, 49), (98, 50))
# ---- year seven: next winter's
tree('nt_olive', (80, 20), (84, 17), (89, 15), (93, 16), (78, 24), (96, 19), (90, 20), (93, 21), (79, 28), (82, 28), (91, 24), (95, 25), (80, 32), (89, 28), (92, 28), (96, 29), (90, 32), (94, 32), (99, 32))
for x, y in STOOLS: h.tile(STOOL, (x, y))
for x, y in SHOOTS: h.tile('nt_bush1', (x, y))
# ---- hurdles along the ride, to keep the deer off the first three years; a gap in each for a cart
h.fence(8, 15, 34); h.fence(19, 22, 33); h.fence(42, 46, 34); h.fence(50, 52, 34); h.fence(7, 10, 41); h.fence(15, 19, 40)
put(('pf_signpost', 7, 34), ('pf_signpost', 14, 42), ('pf_signpost', 54, 34), ('pf_signpost', 83, 33))
# ---- last winter's poles, tied and stacked by the gap
put(('nt_log', 15, 42), ('nt_log', 10, 53), ('wr_supply', 11, 40))
# ---- Kingsferry: a stage on each bank, the punt between them, and a footbridge upstream for anybody in a hurry
h.planks(24, 35, 26, 36, 'pier'); h.planks(32, 35, 34, 36, 'pier'); h.planks(25, 23, 35, 25, 'pier')
put(('hb_boat2', 28, 35), ('pf_lantern', 22, 32), ('pf_lantern', 36, 32), ('hb_barrel2', 37, 34), ('nt_teal_b', 31, 57), ('nt_reed1', 34, 62), ('nt_reed1', 35, 62), ('nt_reed1', 29, 57), ('nt_reed1', 33, 28), ('nt_reed1', 26, 28), ('nt_reed1', 22, 47), ('nt_reed1', 23, 43), ('nt_reed1', 38, 8), ('x_boulder_grey', 35, 19), ('x_boulder_grey', 28, 45))
# ---- the woodward's yard
h.house('gl_flat1', 45, 50); put(('nt_birch_h', 41, 54), ('nt_birch_h', 42, 55), ('nt_birch_h2', 41, 56), ('nt_birch_h', 45, 56), ('nt_birch_h2', 46, 55), ('nt_log', 49, 56), ('nt_log', 51, 56), ('nt_log', 50, 55), ('pf_wagon', 48, 47), ('hb_barrel2', 49, 50), ('cv_tools', 42, 51), ('nt_rock_big', 56, 46), ('fw_smoke_a', 57, 44), ('hb_keg', 55, 49))
h.tile(STOOL, (47, 53), (58, 51), (58, 53))
# ---- the shrine, and a seat to look at the wall from
put(('pf_shrine', 67, 15), ('pf_logbench', 62, 12), ('pf_logbench', 70, 13), ('x_boulder_grey', 60, 6)); bloom(0, (66, 18), (69, 17)); bloom(1, (69, 16), (65, 17)); h.tile('pf_stepstone1', (66, 14), (69, 14), (70, 15)); tree('tr_oak2', (59, 13), (73, 9), (61, 17))
# ---- the eighth piece: nobody has cut it since the Accord, and this is what hazel does if you let it
for n, x, y in (('pf_g_tree4p', 78, 59), ('pf_g_tree4p', 85, 62), ('pf_g_tree4p', 92, 57), ('pf_g_tree2', 91, 50), ('pf_g_tree2', 81, 49)): h.put(n, x, y)
h.tile(STOOL, (84, 57), (85, 59), (87, 60), (89, 59), (90, 57), (85, 55), (89, 55))
# ---- who lives here
L = h.life
L('TIMBURR', 13, 49, 'walks', path=((13, 46), (13, 49)), face='up', why='carries the poles out to the ride one at a time')
L('TIMBURR', 13, 40, 'stands', face='left', why='stacks them in the cart')
L('SQUAWKABILLY', 12, 44, 'stands', face='left', why='sits on a stool and says the woodward\'s words back at the Timburr')
L('DEERLING', 14, 23, 'grazes', why='got through the hurdles and is eating next year')
L('DEERLING', 16, 25, 'grazes', why='the same'); L('DEERLING', 20, 21, 'bolts', face='right', why='keeps watch for the other two')
L('LILLIPUP', 17, 31, 'stands', face='up', why='is supposed to keep three Deerling off the shoots, on its own')
L('CUTIEFLY', 22, 29, 'flies', path=((24, 32), (19, 32), (21, 27)), why='comes for the bluebells')
L('SMOLIV', 45, 19, 'stands', why='stands in the row and hopes to be taken for a switch'); L('SMOLIV', 45, 22, 'stands', why='the same'); L('SEWADDLE', 45, 26, 'grazes', why='eats the leaves nobody will miss')
L('COMBEE', 55, 29, 'flies', path=((58, 27), (60, 30), (57, 32)), why='works out of the first hive'); L('COMBEE', 60, 26, 'flies', path=((58, 24), (55, 26)), why='works out of the second')
L('TEDDIURSA', 58, 36, 'stands', face='up', why='has found the third hive, and is waiting for its nerve')
L('SWADLOON', 71, 54, 'stands', why='the Sewaddle from the third panel, two years on'); L('PIKIPEK', 68, 49, 'stands', face='left', why='drums on the young trunks to see which are hollow')
L('SUDOWOODO', 94, 44, 'stands', why='stands in the row; the woodward knows, and cuts round it')
L('SAWSBUCK', 87, 18, 'stands', face='down', why='what the Deerling in the second panel will be, by the time that panel is this one')
L('LEAVANNY', 88, 31, 'stands', face='left', why='what the Sewaddle will be; it sews for the small ones')
L('HOOTHOOT', 81, 26, 'sleeps', why='sleeps in the darkest piece till the sun is off it')
L('GURDURR', 52, 46, 'walks', path=((52, 51),), face='down', why='brings the cordwood across to the clamp')
L('ROLYCOLY', 54, 48, 'sleeps', why='keeps warm against the clamp, and nobody can tell it from the charcoal'); L('ROLYCOLY', 58, 50, 'stands', face='left', why='the same')
L('FURFROU', 64, 19, 'stands', face='down', why="the pilgrim's, and it's been a long walk since anybody trimmed it")
L('LAPRAS', 26, 39, 'swims', path=((31, 39),), face='right', why='has started taking people over for nothing, a little way down from the ferryman')
L('EISCUE', 33, 14, 'swims', path=((36, 10),), face='down', why='came down the Ebb on a piece of the Locks, and the piece has melted')
L('SENTRET', 22, 38, 'stands', face='right', why='is waiting for the Lapras, not for the ferry')
L('TREVENANT', 93, 57, 'stands', face='left', why='has kept this piece since before there was a woodward')
L('PHANTUMP', 82, 57, 'bolts', face='right', why='looks at you from behind a stool'); L('PHANTUMP', 91, 60, 'stands', face='left', why='has not decided about you'); L('PHANTUMP', 87, 62, 'grazes', why='plays round the ring')
apron = Canvas(110, 72, '.'); apron.area('g', (-2, 36), (3, 36), (3, 37), (5, 37), (5, 39), (-2, 39)); apron = (apron.g == 'g') & (h.c == '='); sg = shapes(apron); BROWN = RC.vauto('rejuvenation', 'DirtDark', 0)
for y, x in np.argwhere(apron): h.raws += [(0, int(x), int(y), BROWN if x > 1 else int(K.SH_GRASS[y % 2][x % 2])), (1, int(x), int(y), K.P1('S_floorpatch_%02d' % sg[y, x]))]
for n, x, y in (('fw_drift1', 1, 34), ('fw_drift0', 4, 40), ('fw_drift2', 7, 34), ('fw_drift0', 0, 40)): h.put(n, x, y)          # the last of the snow, blown over from the other side
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
