"""Lacecliff Walk (527).  The idea: the sea is eating this road, and you see it do it in three goes.  First it's a cave under the turf, then it's right through and the way is a span with the tide on both sides, and
the third time the arch has come down and taken the stairs with it.
The big thing: one long ragged gash.  The tide comes in under the middle arch and runs forty squares up into the down, and everything else, the court, the road, the woods, has had to fit round it.
Who lives here: Wingull and Pelipper, on every ledge nobody can climb to.  A Wailmer in the gash.  Wooloo on the high down, left behind by the shepherds.  Wiglett in the sand and Dwebble in the fallen chalk.
The road carries Saltmere's salt one way and Briarwick's lace the other.
Small places: the salt cart that's stuck by the west road, its Mudbray unhitched and a Wooloo at the load.  The fishers' camp in the cove, with the crab that's theirs as well.  The painter's end of the headland, where
the bench looks along the Lace as it walks out to sea.  The rubble on the old steps, and the way up you can see and can't use.  The hermit's shed, his lamp, and on the rocks below it a boat he doesn't know anything about.
0 the sea and what it leaves bare, 4 the heath, 5 a shelf, 6 the downs."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high: 0 the sea and what it leaves bare, 4 the heath the road is on, 5 and 6 the downs
U = Canvas(140, 64, '4')
U.area('5', (-2, -2), (137, -2), (137.6, 4), (136.4, 8), (137, 11), (134.6, 14.6), (129, 19), (119, 19), (113, 18), (110, 16), (103, 16), (100, 12), (94, 9), (86, 11), (80, 15), (72, 18), (66, 14), (60, 13), (56, 16), (50, 14), (41, 14), (39, 20), (33, 20), (29, 18), (25, 15), (19, 14), (11, 14), (5, 16), (-2, 17))
U.area('6', (-2, -2), (134.6, -2), (135.4, 4), (134, 8), (134.6, 11), (131, 12), (127, 15), (120, 15), (116, 13), (112, 15), (103, 15), (100, 11), (94, 8), (84, 9), (78, 12), (70, 14), (66, 12), (60, 11), (55, 14), (50, 13), (40, 13), (34, 16), (30, 15), (26, 13), (11, 13), (5, 15), (-2, 16))
U.area('2', (52, 24), (54, 24), (54, 36), (51, 36), (52, 31)); U.area('1', (52, 32), (54, 32), (54, 36), (50, 36))                                                       # the crack
U.area('2', (-2, 29), (4, 29), (10, 34), (13, 39), (8, 41), (-2, 36)); U.area('2', (52, 46), (66, 46), (64, 62), (52, 62)); U.area('2', (127, 40), (131, 36), (131, 46), (127, 53), (124, 60), (106, 60), (106, 53), (122, 53))      # shelves
U.area('1', (77, 41), (81, 42), (80, 46), (77, 46))
U.area('0', (-2, 34), (4, 34), (8, 38), (11, 42), (19, 42), (20, 40), (24, 40), (27, 37), (29, 35), (36, 35), (40, 37), (42, 41), (43, 45), (47, 45), (48, 39), (50, 35), (53, 35), (51, 39), (51, 43), (53, 47), (53, 52), (56, 54), (55, 59),
       (61, 60), (63, 53), (64, 48), (65, 43), (67, 42), (69, 41), (75, 41), (77, 42), (77, 46), (80, 46), (80, 42), (88, 42), (89, 36), (95, 36), (95, 42), (101, 42), (102, 46), (104, 51), (108, 55), (112, 59), (119, 59), (123, 55), (126, 51),
       (128, 46), (129, 39), (132, 35), (137, 33), (142, 33), (142, 66), (-2, 66))
U.area('1', (125, 61), (128, 58), (134, 57), (142, 57), (142, 61), (136, 60.6), (131, 61), (129, 63))                                                              # what's left of another headland
U.area('0', (69, 29), (68, 26), (70, 23), (68, 19), (69, 15), (73, 13), (77, 14), (79, 11), (84, 9), (86, 6), (91, 4), (96, 4), (98, 7), (96, 10), (92, 11), (90, 14), (87, 15), (86, 19), (82, 20), (80, 24), (76, 25), (75, 29))      # the gash
# ---- what lies on it
d = Canvas(140, 64, '#')
G = lambda *p: d.area('.', *p)
G((-2, 17), (6, 16), (17, 14), (19, 17), (24, 19), (30, 19), (42, 14), (56, 16), (62, 14), (64, 22), (52, 23), (50, 30), (44, 40), (38, 33), (28, 33), (21, 33), (18, 31), (13, 32), (9, 31), (-2, 30))
G((55, 28), (78, 28), (84, 21), (92, 15), (142, 22), (142, 31), (128, 35), (124, 52), (106, 52), (100, 40), (84, 41), (80, 41), (78, 37), (68, 37), (62, 48), (56, 48))
G((3, 7), (9, 4), (16, 5), (25, 2), (34, 4), (42, 6), (52, 5), (55, 9), (50, 14), (40, 14), (37, 15), (30, 15), (25, 14), (12, 14), (4, 11))
G((103, 7), (109, 3), (120, 3), (128, 3), (131, 6), (133, 9), (130, 14), (127, 19), (118, 18), (119, 14), (110, 15), (102, 14)); G((94, 15), (112, 17), (120, 19), (128, 18), (134, 15.4), (137, 15.4), (138, 17), (142, 17), (142, 24), (96, 30))
d.area('#', (113, 19), (118, 20), (117, 23), (113, 22)); d.area('#', (106, 36), (114, 35), (118, 37), (117, 41), (111, 41), (107, 39)); d.area('#', (133, 26), (142, 26), (142, 31), (132, 31))
d.g[U.g == '0'] = '~'
S = lambda *p: d.area('s', *p, on='~')
S((21, 34), (43, 34), (45, 45), (42, 48), (38, 48), (35, 50), (32, 53), (27, 53), (23, 50), (17, 48), (18, 41)); S((65, 43), (76, 43), (81, 46), (78, 48), (72, 50), (66, 50), (63, 47)); S((77, 45), (80, 42), (102, 41), (102, 49), (96, 51), (87, 50), (82, 47), (77, 47))
d.area('~', (88, 34), (96, 34), (95, 42), (93, 45), (90, 44), (89, 40))
d.area('%', (111, 9), (112, 6), (115, 4), (121, 2), (127, 2), (128, 4), (123, 6), (119, 9), (114, 10))
R = lambda w, *p: d.run('_', w, *p, on='.#')
R(3, (142, 23.5), (134, 23.5), (131, 24.4), (126, 27), (119, 28), (110, 29), (98, 28), (90, 29), (84, 29), (79, 33), (74, 35), (67, 35), (62, 32), (60, 31), (60, 28)); R(3, (60, 22), (60, 19), (53, 18), (45, 18), (39, 22), (30, 23), (23, 21), (14, 19), (6, 20), (-2, 20)); R(3, (31, 23), (32, 27), (32, 31)); R(3, (82, 31), (82, 38))
R(2, (16, 20), (16, 13)); R(2, (106, 29), (107, 24), (107, 15)); R(2, (125, 27), (127, 22), (127, 18)); R(2, (113, 29), (119, 33), (119, 37), (119, 43), (117, 47), (113, 47))
A = lambda k, *p: d.area(k, *p, on='.')
A('p', (13, 5), (17, 4), (21, 2), (30, 2), (35, 5), (30, 6), (27, 9), (23, 9), (20, 11), (18, 8), (14, 8))                                                              # the sea-pinks, up against the wood
A('"', (31, 11), (36, 9), (39, 11), (38, 15), (33, 15), (31, 14)); A('"', (3, 8), (9, 8), (12, 10), (12, 13), (4, 13)); A('"', (37, 6), (43, 6), (53, 5), (56, 9), (51, 13), (47, 13), (47, 10), (42, 8), (37, 8))
A('"', (0, 17), (6, 16), (13, 14), (13, 17), (7, 18), (0, 18)); A('g', (3, 23), (8, 23), (13, 25), (12, 29), (6, 28), (4, 27), (2, 26)); A('"', (0, 24), (2, 24), (3, 27), (6, 29), (0, 29)); A('"', (17, 27), (22, 25), (28, 26), (29, 30), (24, 32), (17, 31)); A('"', (36, 27), (44, 23), (48, 24), (47, 30), (43, 33), (37, 31))
A('g', (47, 16), (50, 15), (58, 15), (60, 17), (54, 17), (48, 17)); A('"', (62, 37), (67, 37), (63, 42), (61, 41)); A('g', (56, 32), (59, 33), (60, 37), (57, 39))
A('g', (97, 16), (104, 16), (105, 24), (101, 26), (94, 26), (92, 22)); A('"', (84, 22), (91, 16), (97, 15), (92, 22), (92, 26), (84, 26)); A('"', (110, 20), (115, 23), (121, 23), (121, 26), (112, 26), (109, 24)); A('g', (129, 19), (133, 16), (142, 14), (142, 18), (134, 20), (130, 22)); A('"', (120, 31), (127, 30), (126, 34), (124, 39), (121, 38))
A('g', (98, 31), (109, 31), (112, 34), (106, 37), (102, 36)); A('"', (106, 41), (110, 42), (111, 48), (116, 50), (109, 50), (106, 46)); A('"', (125, 7), (130, 5), (134, 9), (130, 14), (125, 14), (127, 10)); A('"', (103, 3), (108, 3), (108, 6), (104, 7))
COVER = d.text()
KEY = dict(T='nt_teal_a', t=[5639, 5651], g='tg_gold', p='tg_pink')
h = Sketch(140, 64, 56, rock('chalk'), '0-63| 0', COVER, KEY, wood=['nt_teal_a'], water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'Dirt', 'rejuvenation')], steps='chalk', sand='Sand shore', pond=('auto', 'Sea(Grass)', 'rejuvenation'))
h.ht = U.g.astype(int); h.settle();
for x, y in ((63, 11), (63, 13), (66, 22), (44, 35), (44, 36), (44, 40), (59, 58)): h.ht[y, x] -= 1                      # seven places where a rib came to a single tile: taken down one
h.settle(); h.wet &= (h.ht == 0) | h.green; h.sand &= h.ht == 0; h.rocky |= np.isin(h.ht, (1, 2, 3)) | (h.ht == 5) & h.box(97, 0, 104, 15); h.wild &= h.ht >= 4; h.sand |= (h.ht == 0) & ~h.two(h.wet)
h.flight(31, 31, 3, 4, 'chalk'); h.flight(81, 38, 3, 4, 'chalk'); h.flight(15, 12, 2, 2, 'chalk'); h.flight(106, 14, 2, 2, 'chalk'); h.flight(126, 18, 2, 1, 'chalk'); h.flight(121, 14, 2, 1, 'chalk'); h.flight(43, 12, 3, 2, 'chalk')
SEA = RC.vauto('rejuvenation', 'Ocean', 0); SAND = RC.vauto('rejuvenation', 'Sand shore', 0)
near = lambda m: ND.binary_dilation(m, np.ones((3, 3), bool)); foot = h.ht == 1
h.raws += [(0, int(x), int(y), SEA) for y, x in np.argwhere(foot & near(h.wet))] + [(0, int(x), int(y), SAND) for y, x in np.argwhere(foot & near(h.sand) & ~near(h.wet))]      # what shows round the corners of the lowest rock is water or sand, not turf
def span(name, x, y, w, n):                                                                        # an arch: the rock under the turf is out, and the sea shows
    h.raws.extend((z, i, j, SEA if z == 0 else 0) for i in range(x, x + w) for j in range(y + 1, y + n) for z in (0, 1, 2)); h.put(name, x, y)
span('pf_seaarch', 69, 37, 6, 4); span('pf_seaarch', 89, 32, 6, 4)
h.keep(527, (56, 22, 64, 28))
for n, x, y in (('pf_seaarch', 49, 55), ('pf_seaarch', 43, 58), ('pf_seastack', 40, 60), ('pf_seastack', 93, 4), ('pf_seastack', 122, 58),                       # the Lace, going out to sea a leg at a time; the Wingull's stack
                ('pf_sigpole', 104, 6), ('pf_signpost', 136, 20), ('pf_roadstone', 129, 26), ('pf_stonebench', 56, 41), ('wr_tripod', 60, 39), ('hb_barrel', 63, 29), ('hb_keg', 57, 30),
                ('gl_shed', 111, 40), ('pf_wlamp', 118, 46), ('pf_p_net', 109, 46), ('hb_barrels', 115, 44), ('hb_wheelhouse', 130, 56), ('hb_boat3', 130, 58), ('hb_boxes', 135, 57), ('hb_barrel', 127, 59), ('hb_plank', 122, 63),          # the hermit's shed, and what he hasn't seen
                ('sh_campfire', 32, 43), ('hb_shed', 40, 39), ('hb_boat2', 41, 46), ('pf_p_net', 35, 38), ('hb_barrel', 39, 41), ('cs_pool_a', 19, 47), ('cs_pool_b', 23, 47), ('hb_boxes', 65, 47), ('ck_boulder', 74, 47),
                ('hb_boat3', 25, 41), ('hb_boat4', 79, 56), ('pf_wagon', 17, 22), ('hb_salt1', 21, 22), ('ck_boulder', 46, 14), ('ck_boulder', 41, 14), ('ck_boulder', 97, 42), ('ck_boulder', 28, 37), ('nt_log', 84, 44)): h.put(n, x, y)
for n, *at in (('wr_sacks', (20, 23), (20, 22)), ('hb_buoy', (72, 58), (68, 57), (64, 59)), ('cs_wrock0', (48, 60), (42, 62), (71, 17), (106, 57), (125, 57), (124, 63)), ('cs_wrock1', (55, 61), (85, 17), (108, 60), (135, 63), (4, 47)), ('cs_kelp1', (127, 44), (130, 41)), ('gr_tuft1', (90, 26), (112, 27), (122, 28), (131, 27), (46, 22), (22, 24)), ('cs_wrock2', (131, 38), (128, 48), (49, 61), (90, 12), (120, 62), (15, 48), (137, 57)),
               ('cs_wrack0', (24, 51), (36, 48), (90, 48)), ('cs_wrack1', (30, 52), (70, 48), (96, 49)), ('cs_wrack2', (39, 47), (86, 47)), ('cs_shell0', (25, 49), (33, 50), (84, 46)), ('cs_shell1', (28, 48), (99, 47), (68, 45)), ('cs_kelp0', (72, 41), (91, 39), (77, 22)), ('cs_kelp1', (70, 42), (92, 41), (72, 19), (88, 8))): h.tile(n, *at)
h.tile('cv_nest', (59, 49), (61, 51), (58, 53), (60, 55), (2, 31), (5, 32), (0, 30)); h.tile('cv_guano', (60, 50), (59, 52), (3, 30), (1, 32))
for x, y in ((14, 30), (40, 25), (26, 10), (108, 5), (122, 10), (97, 14)): h.tree('nt_teal_a', x, y)
h.fence(70, 77, 33); h.fence(88, 95, 31)
L = h.life
L('WAILMER', 74, 18, 'swims', path=[(78, 17), (74, 23), (71, 21)], why='came in under the arch on a big tide and has decided it likes it')
L('WINGULL', 97, 7, 'flies', path=[(95, 2), (91, 5), (94, 10)], face='left', why='two hundred nest on the stack and there is never room to land')

L('WINGULL', 83, 55, 'flies', path=[(86, 57), (82, 59), (78, 55)], face='left', why='following the boat in, because it smells of fish')
L('PELIPPER', 84, 58, 'flies', path=[(88, 55), (80, 54)], face='left', why='following the boat in, and it can carry more')
L('WINGULL', 116, 10, 'stands', face='right', why='at the dew pond, in the middle of an argument'); L('WINGULL', 118, 10, 'stands', face='left', why='the other side of the argument')
L('PELIPPER', 4, 30, 'sleeps', face='left', why='on the ledge out of the wind, where nobody can reach it'); L('WINGULL', 60, 52, 'stands', face='left', why='sitting on eggs')
L('WOOLOO', 113, 12, 'grazes', why='the shepherds went, the flock stayed'); L('WOOLOO', 109, 11, 'grazes', face='left', why='the shepherds went, the flock stayed'); L('DUBWOOL', 111, 13, 'stands', face='down', why='the old ram, watching who comes up the steps')
L('FLABEBE', 21, 6, 'flies', path=[(24, 4), (27, 6), (23, 8)], why='dancing in the sea-pinks'); L('FLABEBE', 26, 5, 'flies', path=[(22, 7), (19, 5), (23, 3)], why='dancing the other way round')
L('KRABBY', 34, 46, 'stands', face='up', why="the fishers' own crab, by the fire"); L('FIDOUGH', 38, 47, 'stands', face='left', why='begging from the fisher')
L('WIGLETT', 88, 47, 'bolts', why='up out of the sand till somebody walks on it'); L('WIGLETT', 90, 49, 'bolts', why='up out of the sand till somebody walks on it')
L('MUDBRAY', 15, 23, 'stands', face='right', why='unhitched from the salt cart while the carter looks for a wheelwright'); L('WOOLOO', 21, 24, 'stands', face='up', why='licking the salt that fell off')
L('HOPPIP', 96, 27, 'flies', path=[(90, 30), (84, 34), (78, 38), (90, 33)], face='left', why='the wind has got it'); L('HOPPIP', 98, 25, 'flies', path=[(91, 28), (86, 31), (80, 36), (92, 30)], face='left', why='and this one')
L('BUNEARY', 123, 17, 'bolts', why='in the gorse on the shelf'); L('BUNEARY', 120, 16, 'bolts', why='in the gorse on the shelf')
L('DWEBBLE', 47, 17, 'stands', face='down', why='moved into a lump of the arch')
# ---- along the edge the trees are the next map's: its kinds, in its rows, so that it's one wood
def edge_wood(*strips):
    """(squares, trees, pitch, lean, at) for each edge; everything else keeps this map's own wood"""
    names, pitch, lean, at = h.woods; free = ~np.any([m for m, *_ in strips], axis=0); h.deepwood(names, pitch, lean, at, where=h.wild & free)
    for m, v in h.others: h.deepwood(v, pitch, lean, at, m & ~h.cleared & free); h.wild |= m & ~h.cleared
    for m, *w in strips: h.deepwood(*w, where=h.wild & m)
    h.woods = None
# ---- and on that end of it there's turf again, and the first of the Mile's oaks
Y, X = np.mgrid[0:64, 0:140]; turf = (h.ht == 1) & h.box(136, 56, 140, 62) & ~((X == 136) & (Y != 59)); h.rocky &= ~turf; h.wild |= turf
edge_wood((turf, ['tr_oak'], (3, 2), (1, 0), (2, 0)), (((X < 4) | (X < 6) & (Y < 5)) & (Y < 16), ['nt_pine_a'], (2, 2), (0, 1), (0, 0)))              # and at the other end the last of Marram Down's pines
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
