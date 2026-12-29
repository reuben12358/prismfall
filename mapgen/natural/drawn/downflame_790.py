"""The Downflame Road (790).  The idea: it's a road at night, so what there is is what's lit.  Candle-posts all the way from Gravenmoor's gate to the moor, on the outside of every bend; it goes
down off the hill, out over a black mere on planks so every flame burns twice, and up again.  The hospice is on the island hill in the middle.  0 the mere, 3 the road's ends, 6 the hill.

Who lives here: whatever comes to a light.
The small places: the chandlers' yard behind the hospice, where the candles for the whole road hang on racks to dry and a row of Litwick have lined up under them to be hung too; the planks, with
Lanturn going along underneath, so that not every light in the water is a reflection; the lane nobody lights any more, where two Inkay have taken the posts' places; and the shrine at the end of the
dark, with one candle in it and a Haunter that has been trying for years to blow it out."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(84, 56, '#'); R = lambda *p: d.area('.', *p)
# ---- in from Gravenmoor
R((11, -2), (20, -2), (25, 2), (26, 8), (24, 14), (27, 19), (22, 23), (10, 22), (4, 19), (4, 11), (10, 7))
# ---- the hospice's hill
R((34, 5), (37, 3), (52, 4), (58, 8), (56, 13), (50, 18), (38, 18), (33, 13)); R((37, 18), (48, 18), (49, 28), (36, 28))
# ---- the low road, round the mere
R((6, 28), (12, 25), (24, 26), (34, 29), (48, 28), (60, 28), (72, 34), (74, 40), (66, 43), (54, 42), (50, 50), (40, 52), (30, 51), (30, 44), (24, 41), (12, 40), (5, 36))
# ---- the moor gate
R((60, 12), (68, 9), (76, 11), (80, 18), (84, 22), (84, 32), (74, 33), (62, 32), (59, 24))
# ---- the mere: one water, and the road goes over the narrow of it
d.area('~', (19, 34), (24, 33), (28, 31), (34, 31), (38, 34), (38, 39), (34, 42), (25, 42), (20, 39)); d.area('~', (47, 34), (50, 33), (55, 31), (62, 33), (65, 37), (61, 41), (58, 42), (51, 42), (47, 40)); R((38, 26), (47, 26), (47, 44), (38, 44))
R((70, 27), (85, 27), (85, 33), (70, 33))
# ---- the road, the floor the six test lights stand on, and the lane that isn't used
d.run('_', 4, (14, -3), (14, 6), (17, 13), (15, 19), (13, 26), (13, 33), (18, 36), (30, 36), off='~'); d.run('_', 4, (40, 32), (42, 34), (46, 36), (60, 37), (67, 35), (69, 30), (72, 28), (86, 28), off='~'); d.run('_', 3, (42, 13), (41, 22), (42, 33), off='~'); d.run('_', 3, (42, 38), (43, 44), (42, 48), off='~'); d.run('_', 2, (16, 14), (10, 16), (9, 18), off='~'); d.run('_', 2, (72, 27), (71, 20), (72, 15), off='~')
d.area('_', (9, 31), (22, 31), (24, 32), (22, 34), (9, 34), on='.')
# ---- what grows by candlelight
G = lambda k, *p: d.area(k, *p, on='.')
G('b', (19, 0), (25, 2), (25, 8), (21, 12), (19, 6)); G('v', (4, 11), (10, 8), (11, 12), (7, 15), (4, 14)); G('b', (20, 14), (24, 15), (27, 19), (22, 22), (19, 20)); G('v', (4, 16), (7, 17), (10, 21), (5, 20))
G('v', (34, 5), (37, 4), (37, 8), (35, 12), (33, 11)); G('b', (54, 5), (58, 8), (55, 14), (51, 17), (52, 11)); G('v', (36, 20), (39, 20), (39, 27), (36, 27)); G('b', (45, 20), (48, 19), (48, 27), (44, 27))
G('b', (6, 28), (10, 27), (10, 31), (8, 37), (6, 35)); G('v', (18, 26), (28, 28), (34, 30), (27, 30), (20, 31)); G('b', (10, 37), (16, 38), (24, 40), (30, 43), (30, 45), (24, 41), (12, 40)); G('v', (31, 43), (38, 41), (40, 47), (36, 50), (31, 49)); G('b', (46, 41), (53, 42), (50, 49), (45, 50)); G('b', (50, 28), (62, 29), (65, 33), (56, 31), (48, 32)); G('v', (63, 39), (72, 36), (73, 40), (66, 42), (56, 42))
G('v', (60, 14), (68, 10), (69, 16), (66, 20), (61, 20)); G('b', (74, 12), (79, 17), (83, 22), (78, 24), (74, 20)); G('b', (59, 23), (68, 21), (68, 26), (63, 29)); G('v', (75, 31), (84, 30), (84, 32), (75, 32))
COVER = d.text()
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(84, 56, 60, rock('night'), "0-55| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night', 'x_tree_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4)
for i, (a, b, c, e) in enumerate(((24, 22, 26, 32), (26, 23, 28, 33), (27, 24, 30, 34))): edge(h, 3 - i, (0, a), (9 - i, b), (20 - i, b + 1), (30 + i, 25 + i), (56 + i, e), (77 + i, e - 1))
mass(h, 3, 3, (29, -4), (62, -4), (62, 12), (58, 15), (55, 18), (49, 20), (36, 20), (33, 18), (30, 15), (28, 9))
mass(h, 3, 3, (-4, -4), (6, -4), (6, 3), (2, 6), (-4, 7)); mass(h, 3, 3, (70, -4), (88, -4), (88, 7), (78, 6))
h.ridges = True; h.settle(); h.wet &= h.ht == 0
h.flight(12, 22, 4, 3, 'night'); h.flight(40, 17, 3, 3, 'night'); h.flight(40, 25, 3, 3, 'night'); h.flight(67, 32, 4, 3, 'night'); h.planks(18, 35, 39, 37, 'pier'); h.planks(46, 35, 65, 37, 'pier')
# ---- the candles.  Every flame hangs under its wick, so the light lies on the ground
WAS_WET = h.wet.copy()
for a, b, c, e, _ in h.boards: WAS_WET[b:e + 1, a:c + 1] = False
def pool(x, y):
    h.raws += [(2, x + i, y + j, t) for i, j, t in ((-1, 0, 17874), (1, 0, 17875), (-1, 1, 17881), (0, 1, 17882), (1, 1, 17883)) if not WAS_WET[y + j, x + i] and h.ht[y + j, x + i] % 3 == 0 and not any(a <= x + i < a + w and b <= y + j < b + n for a, b, w, n, _ in h.flights)]
def candle(x, y):
    h.put('gl_lamp', x, y - 1); pool(x, y)
    if WAS_WET[y, x] and y > 36:                                                                                  # one that stands in the mere has another under it in the water
        t = K.STAMPS['pf_glow']['layers'][2]; b = y + 1; h.raws += [(2, x + i, b + j, t[j][i]) for j in (0, 1) for i in (0, 1) if WAS_WET[b + j, x + i] and (x + i, b + j) not in ((x, y), (x, y - 1))]
for x, y in ((11, 3), (18, 9), (11, 21), (17, 21), (11, 26), (16, 26), (17, 38), (24, 34), (24, 38), (30, 34), (30, 38), (36, 34), (36, 38), (48, 34), (48, 38), (53, 34), (54, 38), (60, 38), (66, 38), (66, 31), (71, 31), (71, 25), (80, 25), (80, 31), (39, 15), (43, 15), (39, 21), (43, 21), (46, 10)): candle(x, y)
for x, y in ((12, 11), (17, 19), (38, 31), (45, 31), (38, 43), (45, 43), (66, 27), (74, 31)): pool(x, y)      # and the eight you can read
# ---- the hospice, with its back to the wood; what the pilgrims have washed; somewhere to sit and look down at the lights
for n, x, y in (('gl_cot', 39, 2), ('pf_signpost', 37, 13), ('hb_washline', 34, 9), ('pf_stonebench', 34, 13), ('pf_stonebench', 46, 15), ('hb_barrel2', 37, 8), ('pf_signpost', 18, 3), ('pf_signpost', 76, 25), ('hb_boat1', 27, 33), ('lm_ladder', 19, 8)): h.put(n, x, y)
h.last = [(45, 2, 0)]                                                                                  # a loose end of the cottage's picture
# ---- the chandlers' yard: racks of tapers hung up to dry, the vats, the shed, and a load boxed up for the road
for n, x, y in (('gw_rack', 47, 5), ('gw_rack', 50, 5), ('gw_rack', 49, 10), ('hb_shed', 53, 3), ('hb_crates4', 46, 12), ('hb_boxes', 50, 13), ('hb_barrel2', 55, 5)): h.put(n, x, y)
h.tile('pf_p_vat_y', (52, 8), (54, 8)); h.tile('wr_firering', (53, 9)); h.tile('mn_wax', (51, 9), (52, 10), (49, 8), (47, 9), (53, 11), (47, 14))
# ---- the lane: the posts are out, and there are two lights on it all the same
for x, y in ((69, 22), (73, 18), (70, 14)): h.put('cv_lamp_off', x, y - 1)
pool(69, 19); pool(74, 14)
# ---- the shrine, and what's been left at it
h.put('pf_shrine', 42, 47); h.tile('mn_dt_cand', (41, 50), (44, 50)); h.tile('mn_wax', (40, 49), (43, 51), (46, 49)); pool(42, 49)
for x, y in ((22, 1), (23, 16), (4, 18), (55, 11), (35, 6), (62, 12), (65, 17), (76, 14), (78, 19), (7, 28), (33, 46), (35, 48), (50, 45), (47, 47), (70, 38), (62, 23), (26, 27), (45, 23), (51, 29), (12, 39), (6, 11)): h.tree('x_tree_night', x, y)
for x, y in ((28, 29), (20, 40), (57, 30), (8, 24)): h.put('x_boulder_violet', x, y)             # at the foot of the cliff and round the mere
# ---- who's here
L_ = 'lined up under the tapers to be hung with the rest'
for x in (47, 48, 49, 50): h.life('LITWICK', x, 7, 'stands', face='up', why=L_)
h.life('BRONZONG', 38, 12, 'stands', face='down', why='the hospice never had to buy a bell')
h.life('BRAIXEN', 16, 6, 'walks', [(16, 13)], why='the lamplighter: goes post to post with the stick out of its own tail')
M_ = 'a moth, and there is a light'
h.life('DUSTOX', 15, 25, 'flies', [(17, 24), (18, 27), (16, 28)], why=M_); h.life('DUSTOX', 38, 19, 'flies', [(40, 21), (38, 23), (37, 20)], why=M_); h.life('VENONAT', 18, 28, 'stands', face='left', why='has been looking straight at that candle since it was lit')
U_ = 'goes along under the planks; count the lights in the water and there is always one too many'
h.life('LANTURN', 26, 39, 'swims', [(33, 39)], why=U_); h.life('LANTURN', 33, 32, 'swims', [(28, 32)], why=U_); h.life('CHINCHOU', 53, 40, 'swims', [(59, 40)], why=U_)
K_ = 'where the post used to be, being the light'
h.life('INKAY', 69, 19, 'stands', face='right', why=K_); h.life('INKAY', 74, 14, 'stands', face='left', why=K_); h.life('MALAMAR', 64, 25, 'stands', face='right', why='put them there. It is the only thing on this road that sees the flames the right way up')
h.life('HAUNTER', 45, 48, 'stands', face='left', why='has been trying to blow it out for years. It has no breath')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
