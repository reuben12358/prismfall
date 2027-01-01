"""Marram Down (528), the last of the coast road.  The idea: it's one hill, and it's sand.  Every line on the map is the same dune, going up.
The big thing: the dune.  A long back to the west, where the wind comes from, and you climb that; a wall to the east and south, where the wind drops what it carried.  One straight groove goes down the front of it from
the beacon to the sea, because somebody's children have been sledging there for sixty years.  Bare at the top, straw lower down, turf at the foot, and in the east it runs up against Lacecliff's chalk and stops.
Who lives here: Bunnelby and Sandshrew, in the bank.  Tympole in the pool behind the dune, where the water stands half salt.  Mareep on the shore dunes.  Sandygast wherever somebody has left a sandcastle.
The road carries salt carts east and players west, and the pageant camp has the only flat ground.
Small places: the beacon, with the keeper's hut and a kettle.  The run.  The old theatre barge, with a Mareep at the barrel that rolled off it.  The bird hide and its netting.  Two salt carts waiting for the gate, and
the salt that came off one.  0 the beach, 4 the road, 5 to 10 the dune, 11 and 12 the beacon's mound."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high.  The dune, line by line, each with its own corners: a long back to the west where the wind comes from, and a wall to the east where it lets go of the sand
U = Canvas(110, 80, '0')
up = lambda k, *p: U.area(k, (-2, -2), *p)
up('1', (-2, 53), (3, 53), (5, 55), (8, 57.6), (12, 57), (19, 55), (28, 54), (33, 55), (39, 55), (46, 55), (54, 56), (62, 58), (70, 57), (78, 54), (86, 53), (94, 52), (100, 49), (106, 46), (112, 46), (112, -2))
up('2', (-2, 52), (3, 52), (6, 53.6), (11, 54), (18, 51), (26, 51), (32, 52), (39, 52), (46, 54), (54, 55), (62, 56), (70, 55), (78, 53), (86, 51), (94, 50), (100, 47), (105, 45), (112, 45), (112, -2))
up('3', (-2, 50), (4, 50), (10, 47), (17, 46), (24, 47), (30, 50), (39, 50), (45, 52), (54, 54), (60, 54), (68, 53), (76, 52), (84, 50), (94, 48), (99, 45), (103, 42), (108, 41), (112, 41), (112, -2))
up('4', (-2, 47), (5, 47), (10, 45), (17, 43), (25, 45), (31, 44), (39, 44), (43, 47), (48, 49), (56, 49), (62, 51), (74, 51), (83, 49), (94, 47), (98, 44), (102, 41), (107, 40), (112, 40), (112, -2))
up('5', (-2, 33), (6, 34), (13, 32), (21, 31), (24, 34), (32, 34), (38, 32), (46, 30), (52, 29), (55, 29), (57, 31), (63, 31), (66, 29), (72, 27), (76, 22), (77, 14), (79, 6), (77, -2))
up('6', (-2, 21), (6, 23), (12, 27), (22, 29), (36, 29), (46, 28), (60, 28), (66, 27), (71, 25), (74, 21), (75, 14), (77, 6), (75, -2))
up('7', (8, -2), (11, 9), (16, 15), (18, 19), (24, 22), (27, 25), (35, 25), (39, 27), (60, 27), (66, 25), (70, 23), (73, 19), (74, 13), (76, 6), (74, -2))
up('8', (18, -2), (19, 6), (25, 11), (28, 16), (32, 20), (42, 20), (45, 22), (58, 22), (65, 23), (69, 21), (72, 17), (73, 11), (74, 4), (72, -2))
up('9', (27, -2), (28, 5), (32, 9), (33, 14), (40, 14), (43, 18), (49, 21), (58, 21), (64, 21), (68, 18), (70, 14), (72, 8), (71, -2))
up('A', (37, -2), (39, 5), (41, 10), (47, 10), (49, 16), (51, 20), (58, 20), (63, 18), (67, 14), (70, 8), (70, -2))
U.area('5', (81, -2), (87, 5), (98, 8), (103, 12), (103, 21), (101, 24), (103, 28), (107, 29), (112, 29), (112, -2)); U.area('6', (86, -2), (91, 3), (100, 6), (105, 10), (106, 20), (103, 23), (105, 26), (109, 28), (112, 28), (112, -2))                                  # the chalk, coming in from Lacecliff
U.area('B', (49, -2), (57, -2), (58, 5), (55, 8), (51, 8), (49, 4)); U.area('C', (50, -2), (56, -2), (57, 4), (55, 7), (52, 7), (50, 3)); U.area('5', (54, 40), (58, 38), (63, 40), (63, 45), (56, 45), (54, 43))                                     # the beacon's own mound; a hump by the players' camp
U.area('1', (3, 68), (7, 67.6), (11, 69), (10, 73), (5, 75), (2, 72)); U.area('2', (4, 69), (7, 69), (9, 70.6), (6, 73), (4, 72)); U.area('1', (25, 67), (31, 65), (37, 66), (39, 68), (34, 71), (27, 71)); U.area('1', (39, 58), (43, 57), (48, 58), (46, 60), (40, 61)); U.area('1', (57, 63), (62, 60), (69, 60), (67, 63), (60, 65))      # young dunes on the shore
hts = np.vectorize(lambda c: int(c, 16))(U.g)
# ---- what lies on it
d = Canvas(110, 80, '.')
d.area('s', (-2, 48), (112, 42), (112, 82), (-2, 82)); d.g[(d.g == 's') & (hts > 0)] = '.'
d.area('~', (-2, 77), (8, 76), (15, 73), (26, 74), (34, 72), (43, 70), (56, 68), (64, 66), (73, 61), (82, 57), (92, 53), (95, 40), (112, 40), (112, 82), (-2, 82), on='s')
P = lambda *p: d.area('#', *p, on='.')
P((-2, -2), (14, -2), (12, 5), (14, 11), (10, 16), (9, 22), (4, 27), (-2, 30)); P((37, -2), (50, -2), (50, 2), (44, 3)); P((57, -2), (70, -2), (67, 2), (60, 2)); P((79, -2), (112, -2), (112, 28), (103, 28), (104, 21), (104, 13), (99, 7), (88, 5), (81, 2)); P((102, 28), (112, 28), (112, 30), (102, 30)); P((86, 39), (89, 35), (95, 35), (96, 41), (104, 41), (106, 46), (94, 52), (86, 50), (85, 44)); P((56, 40), (62, 40), (62, 43), (57, 43))
d.area('%', (81, 14), (84, 10), (89, 9), (94, 10), (97, 13), (95, 16), (89, 17), (87, 19), (84, 21), (81, 20))
R = lambda w, *p: d.run('_', w, *p, on='.#')
R(3, (98, 30), (98, 28), (92, 28), (84, 31), (76, 34), (66, 36), (54, 36), (44, 35), (34, 37), (24, 38), (14, 40), (-2, 40)); R(3, (112, 32), (104, 32), (104, 38), (98, 38), (98, 36))
R(2, (28, 38), (28, 33)); R(2, (28, 32), (28, 30), (29, 28)); R(2, (29, 27), (29, 22), (39, 22), (39, 20)); R(2, (35, 37), (36, 40), (36, 44))
A = lambda k, *p: d.area(k, *p, on='.')
# marram: straw on the bare sand, green lower down
A('w', (20, -1), (27, -1), (27, 5), (30, 9), (31, 13), (27, 12), (24, 8), (20, 5)); A('w', (27, 14), (33, 14), (37, 16), (37, 19), (32, 19)); A('w', (31, 1), (36, -1), (38, 5), (39, 9), (35, 9), (32, 6)); A('w', (42, 13), (46, 12), (48, 17), (45, 18)); A('w', (62, 6), (68, 4), (68, 9), (65, 13), (62, 13)); A('w', (43, 3), (48, 3), (47, 7), (42, 7)); A('w', (57, 15), (62, 15), (61, 18), (57, 19))
A('"', (12, 10), (15, 13), (17, 19), (23, 22), (25, 26), (18, 26), (10, 23), (10, 17)); A('"', (12, 28), (22, 30), (24, 32), (20, 31), (12, 31)); A('"', (36, 25), (40, 23), (50, 23), (50, 26), (40, 26)); A('"', (56, 23), (64, 24), (62, 26), (56, 26)); A('"', (34, 33), (46, 31), (50, 31), (49, 34), (40, 34), (35, 35))
A('"', (64, 32), (69, 30), (75, 27), (78, 27), (75, 31), (68, 34)); A('"', (4, 42), (22, 40), (32, 40), (32, 43), (20, 43), (10, 45), (3, 45)); A('w', (39, 39), (45, 37), (51, 39), (49, 42), (51, 45), (48, 47), (43, 44), (40, 42)); A('"', (80, 22), (84, 22), (88, 19), (91, 21), (86, 25), (79, 27)); A('"', (89, 20), (97, 20), (100, 24), (97, 27), (92, 27), (91, 23)); A('"', (81, 25), (86, 24), (90, 26), (85, 29), (80, 30)); A('"', (92, 9), (98, 9), (101, 14), (99, 17), (97, 12)); A('w', (76, 36), (84, 33), (92, 31), (94, 34), (88, 35), (83, 38), (76, 38))
A('w', (24, 46), (31, 44), (34, 44), (34, 48), (30, 48), (26, 47)); A('w', (1, 52), (7, 50), (13, 48), (20, 47), (25, 49), (18, 50), (10, 53), (2, 55)); A('w', (37, 44), (39, 44), (43, 49), (40, 49), (37, 47)); A('w', (42, 50), (50, 51), (50, 53), (44, 52)); A('w', (56, 51), (62, 52), (72, 52), (66, 54), (56, 53)); A('w', (-1, 69), (3, 69), (5, 71), (3, 72), (-1, 72)); A('w', (27, 67), (32, 66), (36, 67), (33, 70), (28, 70)); A('w', (41, 58), (46, 58), (45, 60), (41, 60)); A('"', (15, -1), (18, -1), (19, 7), (23, 12), (21, 14), (16, 9)); A('w', (60, 61), (66, 61), (62, 64), (59, 64))
A('"', (103, 30), (109, 30), (109, 31), (103, 31)); A('"', (106, 34), (110, 34), (110, 39), (106, 39)); A('"', (12, 34), (20, 32), (22, 34), (22, 36), (12, 37))
COVER = d.text()
KEY = dict(w='tg_straw')
SAND = RC.vauto('rejuvenation', 'Sand shore', 0)
h = Sketch(110, 80, 56, rock('sand'), '0-79| 0', COVER, KEY, wood=['nt_pine_a'], pitch=(2, 2), water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'Dirt', 'rejuvenation')], steps='sand', sand='Sand shore', pond=('auto', 'Sea(Grass)', 'rejuvenation'))
h.ht = hts; h.settle(); h.wet &= (h.ht == 0) | h.green; h.sand = (h.ht == 0) & ~h.two(h.wet)
h.wild &= h.ht >= 4
bare = (h.ht >= 8) | (h.ht < 4) & (h.ht > 0) | (h.ht >= 5) & h.box(64, 0, 79, 30); h.raws += [(0, int(x), int(y), SAND) for y, x in np.argwhere(bare)]
for b in ((38, 14, 39, 18), (38, 10, 39, 12), (40, 10, 42, 11), (43, 10, 44, 11), (43, 6, 44, 8), (45, 7, 48, 8), (35, 44, 36, 48), (35, 50, 36, 50), (35, 52, 36, 53)): h.planks(*b, 'pier'); h.raws = [t for t in h.raws if not (b[0] <= t[1] <= b[2] and b[1] <= t[2] <= b[3])]
h.flight(27, 33, 2, 1, 'sand'); h.flight(28, 28, 2, 1, 'sand'); h.flight(28, 24, 2, 1, 'sand'); h.flight(38, 19, 2, 1, 'sand'); h.flight(38, 13, 2, 1, 'sand'); h.flight(43, 9, 2, 1, 'sand')
h.flight(35, 43, 2, 1, 'sand'); h.flight(35, 49, 2, 1, 'sand'); h.flight(35, 51, 2, 1, 'sand'); h.flight(35, 54, 2, 1, 'sand')
h.keep(528, (95, 29, 101, 35), (63, 39, 82, 48), (0, 36, 7, 41)); h.lay(528, 12, 57, 34, 63)
CH = rock('chalk'); ro = h.roles()
h.raws += [(0, int(x), int(y), CH['rock']['c']) for y, x in np.argwhere((h.ht > 0) & (h.ht < 4)) if x >= {3: 90, 2: 92, 1: 94}[h.ht[y, x]]]
h.raws += [(1, x, y, CH['rock' if h.ht[y, x] < 4 else 'grass'][k]) for (x, y), k in ro.items() if y > 38 and x >= {4: 87, 3: 90, 2: 92, 1: 94}.get(h.ht[y, x], 200) or x >= 80 and y < 30]                                # east of here the lines are Lacecliff's chalk
DIRT = RC.vauto('rejuvenation', 'Dirt', 0); strip = shapes(np.pad(np.ones((3, 2), bool), ((0, 0), (1, 1))), edge=False)[1]
for x in (52, 53):                                                                                  # the run.  It has worn a trough straight down through every line of the hill: smooth to look at, and too steep to walk
    for y in range(15, 64):
        turf = 21 < y < 49; k = K.P1('mr_chute%d' % (y % 2))
        if (x, y) in ro: h.raws += [(0, x, y, DIRT + int(strip[x - 51]) if turf else SAND), (1, x, y, k), (2, x, y, 505)]
        elif h.c[y, x] == '_': h.raws += [(0, x, y, DIRT), (1, x, y, k)]
        else: h.raws += [(0, x, y, DIRT + int(strip[x - 51]))] * turf + [(1, x, y, k)]
for n, x, y in (('pf_beacon', 53, 4), ('gl_shed', 59, 3), ('pf_signpost', 54, 13), ('pf_sledge', 50, 15), ('pf_signpost', 105, 28), ('pf_sledge', 54, 66), ('pf_sledge', 50, 66), ('hb_shed', 95, 16),
                ('pf_wagon', 56, 46), ('pf_wagon', 83, 36), ('hb_rugline', 83, 42), ('wr_bonecart', 104, 35), ('wr_supply', 107, 35), ('hb_boat1', 71, 60), ('hb_boxes', 35, 60), ('hb_barrel', 10, 60), ('hb_keg', 46, 64)): h.put(n, x, y)
for n, x, y in (('pf_logbench', 56, 12), ('wr_firering', 57, 11), ('hb_barrel', 63, 8), ('pf_p_net', 91, 18), ('hb_salt1', 106, 37), ('ck_boulder', 86, 53), ('ck_boulder', 100, 27), ('x_boulder_sandstone', 73, 57), ('x_boulder_sandstone', 90, 51), ('nt_log', 78, 57), ('cs_pool_a', 83, 54), ('cs_pool_b', 80, 56)): h.put(n, x, y)
for n, *at in (('nt_reed1', (80, 13), (80, 16), (81, 19), (84, 20), (87, 17), (96, 14), (97, 11), (82, 9), (92, 8), (93, 8)),  ('wr_sacks', (106, 34), (103, 36)),
               ('wr_ripple0', (47, 10), (52, 11), (59, 13), (34, 11), (29, 2), (67, 16), (71, 8), (22, 60), (38, 63), (49, 58), (58, 59), (4, 62), (15, 65), (20, 68), (45, 67), (66, 57), (39, 46)), ('wr_ripple1', (48, 11), (51, 12), (60, 14), (35, 11), (55, 17), (69, 12), (72, 3), (39, 64), (50, 59), (56, 60), (5, 61), (16, 66), (19, 70), (44, 68), (68, 56), (47, 63)),
               ('wr_ripple2', (49, 10), (54, 12), (61, 11), (33, 12), (56, 18), (40, 8), (74, 9), (37, 62), (50, 61), (57, 57), (6, 63), (13, 67), (21, 71), (40, 66), (65, 58), (26, 48)), ('cs_wrack0', (22, 72), (47, 68), (72, 60)), ('cs_wrack1', (12, 73), (38, 70), (60, 66)), ('cs_wrack2', (30, 72), (54, 67), (79, 58)), ('cs_shell0', (17, 71), (45, 69), (75, 59)), ('cs_shell1', (10, 70), (41, 69), (64, 65)),
               ('fw_gust0', (24, 10), (44, 12)), ('fw_gust1', (33, 8), (60, 5)), ('fw_gust2', (46, 14), (66, 10))): 
    for q in at: h.put(n, *q) if K.STAMPS[n]['h'] > 1 else h.tile(n, q)
for x, y in ((87, 6), (99, 24), (12, 22), (32, 40), (9, 30), (20, 17), (68, 32)): h.tree('nt_pine_a', x, y)
L = h.life
L('HERDIER', 36, 53, 'walks', path=[(36, 38), (28, 38), (28, 30)], face='up', why='hauls the sledges back up the boards all day, two coppers a drag')
L('SANDYGAST', 47, 61, 'stands', face='left', why='sat down next to the sand trophy and hopes nobody compares them'); L('SANDYGAST', 41, 64, 'sleeps', why='last week\'s sandcastle')
L('SILICOBRA', 60, 17, 'bolts', why='asleep on the warm side of the crest'); L('SANDSHREW', 33, 17, 'stands', face='right', why='digging where the marram holds the sand up'); L('SANDSHREW', 30, 15, 'bolts', why='the other end of the same hole')
L('BUNNELBY', 39, 34, 'bolts', why='the warren under the bank'); L('BUNNELBY', 43, 32, 'bolts', why='the warren under the bank'); L('BUNNELBY', 47, 33, 'stands', face='down', why='the one on watch')
L('TYMPOLE', 86, 13, 'swims', path=[(90, 12), (88, 15), (84, 16)], why='spring in the slack'); L('TYMPOLE', 89, 11, 'swims', path=[(93, 12), (88, 13)], face='left', why='spring in the slack'); L('SURSKIT', 92, 13, 'swims', path=[(94, 11), (88, 10), (85, 14)], why='skating between them')
L('WINGULL', 90, 18, 'stands', face='up', why='come to wash the salt off'); L('WINGULL', 88, 18, 'stands', face='right', why='waiting its turn at the pool')
L('ROOKIDEE', 88, 21, 'flies', path=[(84, 24), (90, 27), (94, 22)], why='thinks the kite is another bird and wants it gone')
L('MAREEP', 28, 68, 'grazes', why='the marram shepherd\'s, fat on salt grass'); L('MAREEP', 34, 68, 'grazes', face='left', why='the marram shepherd\'s'); L('MAREEP', 10, 62, 'grazes', face='right', why='has found the barrel off the barge')
L('GOSSIFLEUR', 60, 34, 'flies', path=[(50, 32), (40, 30), (30, 26), (45, 33)], face='left', why='bowling along on the wind'); L('GOSSIFLEUR', 63, 33, 'flies', path=[(53, 31), (43, 29), (33, 25), (48, 32)], face='left', why='after its sister')
L('MEOWTH', 84, 41, 'stands', face='left', why='looking into the players\' hampers'); L('MIMEJR', 74, 46, 'stands', face='up', why='knows every line of the play')
L('MUDSDALE', 102, 37, 'stands', face='left', why='in the shafts, waiting for the gate like everybody else'); L('NACLI', 105, 38, 'grazes', why='follows the salt carts'); L('NACLI', 108, 38, 'stands', face='left', why='follows the salt carts')
# ---- the town's salt has got out on to the sand: the last pan is half here, and it has bleached the sand round it
for y in range(62, 68):
    for x in (0, 1): h.tile('brine_' + ({62: 'n', 67: 's'}.get(y, '') + 'e' * x or 'c'), (x, y))
wet = Canvas(110, 80, '.'); wet.area('w', (-2, 53), (3, 53.6), (5, 57), (4, 60), (5.6, 63), (4, 66), (5, 69), (2, 71), (-2, 71)); wet = (wet.g == 'w') & (h.ht == 0); ws = shapes(wet); h.raws += [(1, int(x), int(y), K.P1('cs_wet_%02d' % ws[y, x])) for y, x in np.argwhere(wet) if (int(x), int(y)) not in h.roles()]
for n, x, y in (('hb_salt0', 2, 61), ('cs_wrack1', 4, 58), ('cs_shell0', 1, 57)): h.put(n, x, y)
h.noplant[25:28, 108:110] = True                                                                 # a pine here would have half of itself in Lacecliff's rock
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
