"""Candle Down (602).
What it is: a crowd of round white hills with a fire burning on every one of them, and not a tree or a drop of water anywhere; you go about in the dry valleys at the bottom and never once go over.
The big thing: the hills.  Eighteen or so, no two the same, shoulder to shoulder and off every side of the map; what you walk on is only what's left between them.
Who lives here: Greavard, that carry their own light; Wooloo, that roll down and can't get back up; Graveler on the ledges; and at the cairns, things that pass for candles.
The small places: the notch in the Crownwall, stopped up with fallen chalk, with something shining behind it, and the one hill opposite whose fire is out; the coach the gentleman's waiting for, held up by its
Mudsdale's lunch; the great candle cut in the turf, too big to make out from the road; the inn, and two very polite dogs outside it.
0 the valleys, up to 6 the hills, up to 7 the Crownwall.
What it's built of: what there is, which is straw.  There are two roofs on the whole of Candle Down and they're both thatch, over white walls: the chalk they burn for the lime comes out of the hill behind.
Nobody else has: the long house.  It's as long as a coach and four, and that's how they measured it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(110, 64, '.')
F = lambda k, *p: d.area(k, *p, on='.')
# ---- clover and gone-over barley in the valley bottoms, long grass where the hills keep the wind off
F('p', (21, 34), (25, 37), (27, 42), (24, 40), (18, 38), (10, 38), (11, 35), (20, 36)); F('p', (55, 21), (61, 21), (62, 24), (57, 26), (55, 32), (54, 26)); F('g', (32, 46), (37, 46), (42, 45), (39, 53), (32, 53)); F('g', (43, 50), (46, 51), (52, 54), (52, 55), (43, 54))
F('"', (22, 18), (34, 16), (40, 14), (48, 14), (55, 11), (59, 17), (47, 17), (30, 21), (24, 23), (20, 20)); F('"', (47, 33), (52, 33), (49, 39), (46, 41)); F('"', (54, 32), (60, 34), (75, 34), (77, 30), (78, 37), (68, 36), (56, 37), (52, 40))
F('"', (9, 15), (13, 15), (13, 21), (9, 21)); F('"', (24, 23), (30, 21), (27, 26), (25, 31), (23, 27)); F('"', (9, 24), (15, 24), (12, 28), (10, 31)); F('"', (74, 47), (76, 44), (77, 53), (73, 53), (68, 53), (73, 50)); F('"', (12, 52), (22, 52), (22, 53), (11, 53), (4, 50), (4, 47))
F('g', (83, 28), (96, 28), (101, 32), (98, 36), (90, 36), (83, 38)); F('"', (97, 37), (101, 41), (103, 52), (96, 52), (99, 46)); F('p', (75, 15), (79, 11), (82, 11), (82, 19), (76, 19)); F('"', (64, 16), (74, 15), (75, 20), (64, 20)); F('"', (84, 11), (98, 10), (98, 13), (84, 13)); F('"', (97, 10), (101, 11), (103, 19), (107, 21), (99, 21)); F('"', (11, 8), (17, 3), (20, 11), (18, 13), (16, 11))
F('g', (0, 58), (6, 58), (5, 62), (0, 62)); F('"', (24, 58), (33, 60), (33, 63), (27, 63)); F('p', (47, 60), (57, 61), (56, 63), (48, 63)); F('"', (81, 58), (92, 58), (89, 63), (84, 63)); F('g', (104, 58), (110, 58), (110, 62)); F('"', (103, 31), (110, 31), (110, 33), (103, 34)); F('"', (82, 51), (96, 51), (96, 52), (83, 52))
# ---- the Crown Road along the bottom, the Highwold's coming down from the north, the inn's, the link; and the pilgrims' tracks, worn through to the chalk
d.run('_', 5, (-3, 55), (12, 55), (28, 55), (40, 57), (52, 58), (64, 57), (74, 55), (100, 55), (113, 55)); d.run('_', 4, (54, -3), (55, 3), (58, 9), (60, 14), (62, 19), (66, 22), (74, 23), (80, 25), (94, 25), (113, 24)); d.run('_', 4, (81, 25), (81, 30), (79, 36), (77, 44), (77, 54))
d.run('_', 3, (96, 26), (100, 30), (113, 30))
d.run('+', 2, (30, 53), (31, 48), (29, 40), (24, 32), (21, 25), (18, 21)); d.run('+', 2, (19, 23), (19, 18), (17, 14), (14, 14)); d.run('+', 2, (21, 23), (28, 20), (40, 18), (52, 19), (62, 18), off='_'); d.run('+', 2, (53, 20), (53, 29), (50, 37), (43, 46), (41, 55), off='_')
# ---- gorse, along the bottom of a bank where nothing's been able to graze it
for y, x0, x1 in ((16, 26, 31), (15, 34, 36), (34, 9, 10), (52, 14, 18), (52, 104, 109), (11, 79, 80), (22, 11, 13), (23, 10, 12), (58, 20, 23), (59, 64, 68), (59, 96, 101), (35, 100, 102), (44, 35, 37), (33, 78, 78), (21, 103, 105), (3, 57, 58), (4, 57, 58)):
    for x in range(x0, x1 + 1):
        if d.g[y, x] == '.': d.g[y, x] = 'h'
for x, y in ((12, 16), (11, 18), (12, 20), (17, 24), (9, 21), (35, 45), (40, 44), (56, 53), (59, 54), (47, 49), (81, 13), (80, 18), (79, 52), (33, 59), (45, 60), (61, 59), (75, 59), (79, 60), (94, 59), (103, 59), (8, 59), (18, 59), (101, 32), (56, 8), (59, 24)):
    if d.g[y, x] == '.': d.g[y, x] = ','
d.g[21:23, 87:89] = '+'; d.g[20:23, 95:97] = '+'                                                     # worn to the chalk at both doors
COVER = d.text()
KEY = dict(p='tg_pink', g='tg_gold')
h = Sketch(110, 64, 53, rock('chalk'), "0-63| 0", COVER, KEY, wood=['nt_olive'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation'), ('patch', 'S_floorpatch_')], steps='chalk')
# ---- the Crownwall down the west side, and the notch in it
W1 = mass(h, 0, 7, (-9, -9), (14, -9), (13, 1), (11, 6), (9, 11), (6, 14), (-9, 14)); W2 = mass(h, 0, 7, (-9, 21), (2, 21), (6, 23), (9, 29), (9, 35), (5, 41), (4, 47), (-9, 48))
# ---- the hills, each from its foot up; where there's a second line of numbers the top of it leans off to one side and leaves a ledge
A = mass(h, 0, 2, (23, 2), (27, -1), (33, -1), (36, 2), (38, 6), (37, 11), (33, 15), (28, 15), (23, 13), (20, 9), (20, 5)); A2 = mass(h, 2, 2, (26, 2), (32, 1), (35, 5), (34, 10), (30, 12), (25, 10), (24, 5))
B = mass(h, 0, 5, (39, -9), (51, -9), (52, 1), (54, 6), (54, 10), (50, 13), (45, 13), (41, 10), (39, 4))
C = mass(h, 0, 3, (27, 27), (31, 22), (36, 21), (43, 21), (48, 24), (50, 28), (49, 33), (45, 38), (41, 42), (38, 43), (34, 43), (31, 39), (27, 34)); C2 = mass(h, 3, 3, (33, 24), (41, 24), (45, 27), (45, 31), (42, 35), (37, 37), (34, 35), (31, 30))
D = mass(h, 0, 3, (53, 38), (57, 35), (66, 35), (71, 37), (74, 42), (74, 46), (69, 50), (62, 52), (54, 54), (48, 52), (46, 49), (47, 44))
E = mass(h, 0, 3, (57, 28), (60, 25), (69, 25), (75, 26), (77, 29), (75, 33), (69, 34), (61, 33), (57, 31))
G = mass(h, 0, 6, (59, -9), (79, -9), (79, 3), (78, 9), (74, 13), (71, 15), (67, 15), (64, 11), (61, 5), (59, 0))
I = mass(h, 0, 4, (83, -9), (102, -9), (102, 3), (99, 7), (95, 10), (87, 10), (83, 7), (81, 2)); J = mass(h, 0, 4, (103, 7), (107, 4), (119, 4), (119, 20), (107, 20), (103, 17), (101, 13))
M = mass(h, 0, 2, (83, 39), (87, 36), (94, 36), (98, 40), (99, 45), (96, 50), (90, 52), (84, 51), (80, 48), (80, 43)); M2 = mass(h, 2, 2, (85, 40), (91, 38), (95, 41), (95, 45), (90, 48), (85, 47)); N = mass(h, 0, 5, (103, 36), (107, 33), (119, 33), (119, 51), (107, 51), (103, 48), (101, 43))
O = mass(h, 0, 4, (5, 44), (11, 40), (19, 38), (24, 40), (27, 44), (27, 48), (22, 51), (12, 51), (6, 49)); P = mass(h, 0, 2, (12, 29), (15, 26), (18, 26), (21, 30), (21, 33), (18, 36), (14, 36), (11, 33))
Q = mass(h, 0, 3, (4, 75), (6, 64), (10, 60), (20, 59), (26, 62), (29, 68), (29, 75)); R = mass(h, 0, 2, (31, 75), (33, 65), (37, 62), (43, 62), (48, 66), (50, 75)); S = mass(h, 0, 5, (56, 75), (58, 65), (63, 61), (74, 60), (80, 63), (84, 69), (84, 75)); T = mass(h, 0, 3, (87, 75), (90, 64), (95, 60), (104, 60), (111, 63), (113, 75))
# ---- the saddles, where one hill's foot runs into the next one's: this is what shuts the map
for a in (((12, -9), (25, -9), (25, 0), (21, 2), (16, 1), (12, 2)), ((34, -9), (41, -9), (41, 1), (37, 2), (34, 1)), ((77, -9), (85, -9), (85, 3), (81, 4), (77, 2)), ((100, -9), (119, -9), (119, 7), (105, 5), (100, 2)),
          ((-9, 61), (3, 61), (9, 63), (9, 75), (-9, 75)), ((26, 63), (30, 62), (35, 63), (35, 75), (26, 75)), ((46, 62), (51, 63), (59, 62), (59, 75), (46, 75)), ((82, 63), (91, 62), (91, 75), (82, 75)), ((108, 62), (119, 61), (119, 75), (108, 75))): mass(h, 0, 2, *a)
h.ridges = True; h.settle()
# ---- the great candle, cut in the top of D: a flame, a body, a dish.  You can't make it out from the road, only that there's something white up there
CANDLE = np.zeros((64, 110), bool)
for y, x0, x1 in ((38, 59, 60), (39, 58, 61), (40, 58, 61), (42, 58, 61), (43, 58, 61), (44, 58, 61), (45, 58, 61), (46, 54, 64), (47, 54, 64), (48, 56, 60)): CANDLE[y, x0:x1 + 1] = True
h.ht[CANDLE] = 4; h.rocky |= CANDLE
# ---- and these have worn down to the chalk
h.rocky |= (W1 | W2) & (h.ht >= 6) | (C | C2) & (h.ht >= 5) | G & (h.ht >= 5) | N & (h.ht >= 4) | P & (h.ht >= 2)
h.raws += [(0, x, y, h.F['rock']['c']) for (x, y), k in h.roles().items() if h.rocky[y, x] and k[0] == 'i']                                                # chalk behind the inside corners of a bald top, not turf
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def bloom(k, *at): h.tile((4939, 4941, 5639)[k], *at)
# ---- a fire on every one of them
put(*(('pf_beacon', x, y) for x, y in ((29, 5), (45, 4), (38, 28), (66, 27), (68, 5), (91, 2), (89, 41), (107, 41), (15, 42), (106, 10), (15, 61), (69, 61), (98, 61), (40, 61))))
# ---- except this one, that looks straight into the notch.  Somebody used to
put(('nr_col', 16, 28)); h.tile('nt_rocks_s0', (15, 30)); h.tile('nt_rocks_s2', (18, 31))
# ---- the notch: it came down ten years back, and the Accord has put two hurdles across what's left
put(('x_boulder_grey', 3, 15), ('x_boulder_grey', 6, 16), ('x_boulder_grey', 4, 17), ('x_boulder_grey', 5, 19), ('x_boulder_grey', 2, 18), ('x_boulder_grey', 3, 20), ('cr_clear_e', 0, 15), ('cr_clear_t', 1, 17), ('cr_clear_e', 0, 18), ('cr_clear_e', 1, 19), ('cr_clear_c', 3, 18), ('cr_clear_c', 7, 20), ('cr_clear_c', 2, 15), ('pf_barricade', 8, 16), ('pf_barricade', 8, 18))
# ---- the pilgrims' corner: the cairn everybody comes to, a seat, and round the back of the hill the one that never goes out, with its grating
put(('pf_beacon', 14, 17), ('pf_stonebench', 16, 20), ('pf_shrine', 14, 11), ('x_boulder_grey', 11, 14), ('x_boulder_grey', 19, 12)); h.tile('lm_grate', (13, 13)); bloom(0, (16, 13), (12, 13)); bloom(1, (13, 19), (13, 18))
# ---- the two on the road
put(('pf_beacon', 24, 50), ('pf_beacon', 66, 50)); bloom(1, (23, 52), (68, 52)); bloom(0, (65, 52), (26, 51))
put(('pf_signpost', 9, 51), ('pf_signpost', 100, 51), ('pf_signpost', 57, 13), ('pf_signpost', 80, 21))
# ---- the inn, with the hill at its back
h.house('dp80', 87, 20); h.house('dp45', 95, 19); put(('wr_well', 81, 16), ('hb_barrel2', 91, 19), ('hb_barrel2', 92, 18), ('pf_hayrick', 99, 18), ('hb_washline', 91, 11), ('pf_wlamp', 83, 20), ('pf_wlamp', 78, 27), ('pf_logbench', 93, 20)); bloom(0, (89, 21), (90, 21)); bloom(1, (85, 21), (88, 21))
h.fence(101, 109, 27)
# ---- the coach the gentleman is waiting for, forty minutes up the road from him, round the hill where he can't see it
put(('pf_wagon', 82, 30))
h.tile('nt_rocks_s0', (39, 44)); h.tile('nt_rocks_s1', (40, 44));
# ---- chalk that's come off the hills
put(('x_boulder_grey', 25, 32), ('x_boulder_grey', 50, 31), ('x_boulder_grey', 55, 33), ('x_boulder_grey', 99, 34), ('x_boulder_grey', 45, 48), ('x_boulder_grey', 101, 20), ('x_boulder_grey', 27, 60), ('x_boulder_grey', 82, 60), ('x_boulder_grey', 54, 10))
# ---- who lives here
L = h.life
L('GREAVARD', 30, 50, 'walks', path=((30, 46),), face='up', why='goes round the cairns every evening with its own light, to see which are out')
L('GREAVARD', 30, 44, 'walks', path=((29, 41),), face='up', why='goes in front of the first one'); L('GREAVARD', 31, 52, 'walks', path=((31, 48),), face='up', why='is the smallest, and always behind')
L('HOUNDSTONE', 17, 30, 'stands', face='left', why='sits by the fire nobody lights, and looks into the notch')
L('LITWICK', 26, 52, 'stands', face='down', why='stands at the end of the row and passes for the thirteenth candle')
L('XATU', 36, 29, 'stands', face='left', why='has looked at the notch from up there for ten years')
L('BRAVIARY', 72, 6, 'flies', path=((70, 3), (66, 3), (64, 6), (67, 9), (71, 8)), face='left', why='rides the warm air off the highest fire'); L('RUFFLET', 69, 2, 'stands', face='up', why='watches how it is done')
L('GRAVELER', 36, 38, 'sleeps', why='came to rest on the ledge on its way down, and has not decided to go on'); L('GRAVELER', 99, 38, 'stands', face='left', why='got to the bottom, and is waiting to be admired')
L('WOOLOO', 56, 54, 'stands', face='up', why='rolled down off the hill this morning and cannot get back up'); L('WOOLOO', 59, 53, 'stands', face='up', why='rolled down after it'); L('WOOLOO', 45, 51, 'sleeps', why='rolled down yesterday, the other side')
L('DUBWOOL', 55, 45, 'stands', face='down', why='is still up there, and is not going to come and get them')
L('MUDSDALE', 86, 30, 'grazes', why='pulls the coach, and has stopped for lunch'); L('MUDBRAY', 86, 32, 'grazes', why='pulls it too')
L('RAPIDASH', 97, 20, 'stands', face='down', why='the change of horses, ready since noon')
L('HOUNDOUR', 93, 23, 'stands', face='left', why="the envoy's; sits very straight and has not made a sound"); L('HOUNDOUR', 94, 24, 'stands', face='left', why='the same')
L('HOPPIP', 61, 34, 'flies', path=((66, 33), (75, 34)), face='right', why='goes down the valley with the wind'); L('HOPPIP', 64, 34, 'flies', path=((69, 34), (76, 33)), face='right', why='the same'); L('SKIPLOOM', 58, 33, 'flies', path=((63, 34), (72, 33)), face='right', why='has done it before and lets them go first')
L('DIGGERSBY', 38, 45, 'stands', face='up', why='is digging into the bottom of the big hill'); L('BUNNELBY', 41, 46, 'grazes', why='is meant to be moving the spoil'); L('BUNNELBY', 34, 48, 'bolts', face='left', why='has gone off into the barley instead')
L('NATU', 12, 24, 'grazes', why='comes to look at whoever has come to look')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
