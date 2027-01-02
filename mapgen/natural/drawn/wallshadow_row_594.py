"""Wallshadow Row (594).
What it is: the farms in the shadow of the Crownwall, where everybody's strip starts at the one gate in it, so the whole country is spread out from there like a hand of cards.
The big thing: the wall, white, seven steps high, right across the top; and the fan of fields that opens from the gap in it.  The Crown Road goes across the fan, and that's as far as the shadow
comes: on the wall's side the strips are lavender and flax and clover, that can do without; on the far side it's all barley, for the sun.
Who lives here: whatever pulls, follows a plough, robs a barn or sleeps in one.  Skiddo have the ledges of the wall, where nobody can tithe them.
The small places: the inn at the Four Ways; the tithe barn, with its queue; ten ricks in a line and the tenth on a wagon; the strip nobody works any more, gone to poppies, with a stone in it; the way in
that somebody bricked up.
What it's built of: the Crown's two buildings are stone, the white of the wall itself: the gate, with a flat arch over the road, and the stones it's bricked the old way up with.  Everything else is timber and
tile and belongs to whoever owes the Crown for it: a tithe barn bigger than the chapel, a tall granary with a long shed by it, the inn, and a barley farmer under a roof the colour of his barley.
Its own building: the tithe barn.  It's the biggest thing on the Row, and it's for other people's corn.
0 the farms, 1 to 7 the Crownwall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(150, 80, '#')
# ---- the farms: all the ground there is from the wall's foot to the wood
d.area('.', (-1, 13), (10, 15), (25, 17), (38, 16), (40, -1), (48, -1), (49, 15), (56, 17), (66, 15), (79, 17), (87, 20), (94, 23), (104, 21), (109, 17), (114, 15), (127, 16), (134, 13), (151, 11),
       (151, 61), (143, 64), (134, 62), (130, 66), (116, 66), (108, 62), (103, 67), (94, 70), (84, 66), (80, 73), (70, 74), (57, 70), (50, 67), (43, 69), (34, 66), (28, 70), (18, 69), (15, 60), (8, 55), (4, 47), (-1, 46))
# ---- the brook: out of the farm's pond and off south
d.area('~', (61, 55), (67, 54), (71, 56), (71, 59), (66, 61), (61, 59)); d.run('~', 3, (66, 58), (68, 63), (65, 68), (66, 73), (62, 83))
F = lambda k, *p: d.area(k, *p, on='.')
# ---- in the shadow.  West to east, each leaning a bit further over than the last
F('"', (0, 14), (9, 16), (18, 17), (22, 19), (18, 21), (0, 21)); F('l', (0, 27), (13, 27), (20, 28), (21, 29), (10, 29), (9, 37), (0, 36))
F('v', (26, 19), (34, 18), (31, 36), (28, 36), (27, 26)); F('p', (36, 18), (41, 17), (41, 36), (33, 36))
F('v', (57, 19), (64, 17), (72, 38), (65, 37), (62, 34), (62, 28), (58, 26)); F('p', (66, 17), (72, 17), (74, 22), (79, 33), (81, 39), (74, 39))
F('l', (78, 18), (85, 21), (90, 24), (82, 25), (82, 33), (80, 28)); F('v', (98, 25), (105, 24), (119, 42), (110, 41)); F('l', (107, 24), (111, 21), (116, 22), (127, 38), (121, 41)); F('p', (118, 23), (124, 22), (134, 31), (133, 35), (129, 39))
F('"', (110, 18), (127, 18), (132, 20), (134, 25), (130, 25), (125, 21), (111, 21)); F('l', (134, 16), (141, 13), (150, 12), (150, 20), (138, 20))
F('v', (139, 26), (145, 26), (150, 32), (150, 37), (146, 37)); F('p', (147, 26), (150, 26), (150, 30)); F('"', (136, 29), (138, 28), (144, 37), (132, 37))
# ---- in the sun
F('g', (2, 48), (12, 47), (19, 60), (15, 60), (8, 54)); F('s', (14, 47), (25, 47), (20, 61)); F('s', (27, 47), (31, 47), (24, 61), (18, 61))
F('g', (37, 44), (43, 43), (43, 67), (29, 64)); F('s', (45, 44), (50, 44), (54, 67), (45, 67)); F('g', (53, 45), (62, 45), (60, 53), (59, 60), (63, 64), (62, 70), (56, 68))
F('g', (78, 48), (86, 47), (98, 67), (85, 65)); F('s', (87, 47), (89, 47), (103, 65), (99, 68)); F('r', (92, 47), (97, 47), (101, 53), (102, 58), (103, 62), (102, 63), (97, 55))
F('g', (120, 48), (127, 46), (141, 61), (130, 64)); F('s', (129, 46), (135, 45), (150, 59), (150, 61), (143, 62)); F('g', (137, 44), (150, 44), (150, 57))
# ---- the ploughland, half done
d.area('=', (32, 47), (36, 46), (28, 63), (22, 63), off='~#')
# ---- the Crown Road, and the four that come off it
d.run('_', 5, (-3, 41), (10, 42), (24, 41), (36, 39), (52, 39), (66, 40), (80, 41), (94, 42), (104, 43), (114, 45), (126, 42), (138, 40), (153, 40), off='~')
d.run('_', 4, (44, -3), (44, 40)); d.run('_', 4, (-3, 23), (14, 23), (22, 26), (25, 32), (25, 40)); d.run('_', 4, (153, 23), (142, 23), (136, 27), (132, 34), (128, 41)); d.run('_', 4, (114, 45), (115, 54), (119, 60), (122, 67), (122, 71)); d.area('_', (103, 56), (116, 56), (117, 59), (103, 59))
# ---- the barns' yards, the farm's, and the three ways nobody paved
d.area('=', (50, 33), (62, 33), (63, 38), (50, 38), off='_'); d.area('=', (82, 34), (97, 34), (99, 40), (82, 40), off='_'); d.area('=', (68, 50), (77, 50), (78, 54), (67, 53), off='~')
d.run('=', 2, (75, 17), (76, 23), (80, 32), (82, 40), off='_#'); d.run('=', 2, (76, 52), (80, 60), (79, 67), (77, 71), off='~#'); d.run('=', 2, (17, 45), (26, 48), (21, 62), (22, 66), off='_#')
# ---- rough grass: the brook meadow, the glade, the back of the barns, and wherever a plough can't turn
F('"', (70, 60), (78, 57), (78, 66), (74, 72), (69, 72), (69, 64)); F('"', (24, 64), (30, 63), (33, 67), (28, 70), (24, 69)); F('"', (48, 17), (56, 19), (58, 27), (50, 23), (48, 24)); F('"', (93, 25), (98, 27), (101, 33), (97, 33)); F('"', (83, 26), (90, 24), (83, 24)); F('"', (45, 68), (53, 68), (52, 66), (46, 66)); F('"', (107, 61), (115, 61), (117, 66), (108, 64)); F('"', (142, 63), (150, 61), (150, 58)); F('"', (0, 44), (13, 46), (4, 47))
# ---- hedges, along the road, with a gap wherever somebody has to get a cart in
for y, x0, x1 in ((36, 29, 32), (36, 36, 41), (39, 101, 108), (37, 133, 139), (37, 144, 149), (43, 33, 39), (43, 44, 49), (46, 76, 79), (46, 91, 97), (45, 120, 126), (43, 137, 149), (47, 100, 104), (47, 107, 111), (24, 3, 9), (26, 3, 10), (25, 138, 144)):
    for x in range(x0, x1 + 1):
        if d.g[y, x] in '.vplgsr"': d.g[y, x] = 'h'
for x, y in ((23, 58), (23, 59), (23, 60), (24, 58), (24, 59)):
    if d.g[y, x] == 's': d.g[y, x] = '.'                                                                 # odd ends of a strip
COVER = d.text()
KEY = dict(v='tg_violet', p='tg_pink', l='tg_lime', g='tg_gold', r='tg_red', s='tg_straw')
h = Sketch(150, 80, 60, rock('chalk'), "0-79| 0", COVER, {}, wood=['tr_oak', 'nt_lime', 'tr_oak'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
for k, t in KEY.items():
    for y, x in np.argwhere(h.c == k): h.tile(t, (int(x), int(y)))
h.key.update(KEY); h.sand[:] = False
# ---- the wall.  Seven lines, tight together; they part in two places, and that's where the Skiddo live
edge(h, 1, (0, 13), (9, 15), (24, 17), (34, 16), (38, 15), (40, -1), (48, 15), (55, 17), (64, 15), (70, 16), (80, 17), (86, 20), (91, 23), (106, 21), (110, 17), (114, 15), (127, 16), (134, 13), (142, 11))
edge(h, 2, (0, 12), (10, 14), (25, 16), (33, 15), (37, 14), (39, -1), (49, 14), (56, 16), (63, 14), (71, 15), (81, 16), (87, 19), (92, 22), (105, 20), (109, 16), (113, 14), (126, 15), (133, 12), (141, 10))
edge(h, 3, (0, 11), (11, 13), (26, 15), (32, 14), (36, 13), (38, -1), (50, 13), (57, 15), (62, 13), (72, 14), (82, 15), (88, 18), (93, 21), (104, 19), (108, 15), (112, 10), (124, 13), (132, 11), (140, 9))
edge(h, 4, (0, 10), (9, 8), (27, 14), (31, 13), (35, 12), (37, -1), (51, 12), (58, 14), (61, 12), (73, 13), (83, 14), (89, 17), (94, 20), (103, 18), (107, 14), (111, 9), (125, 12), (131, 10), (139, 8))
edge(h, 5, (0, 9), (8, 7), (28, 13), (30, 12), (34, 11), (36, -1), (52, 11), (60, 11), (74, 12), (84, 13), (90, 16), (95, 19), (102, 17), (106, 13), (110, 8), (126, 11), (130, 9), (138, 7))
edge(h, 6, (0, 8), (7, 6), (29, 11), (33, 10), (35, -1), (53, 10), (75, 11), (85, 12), (91, 15), (96, 18), (101, 16), (105, 12), (109, 7), (127, 9), (137, 6))
edge(h, 7, (0, 7), (6, 5), (30, 10), (32, 9), (34, -1), (54, 9), (76, 10), (86, 11), (92, 14), (97, 17), (100, 15), (104, 11), (108, 6), (128, 8), (136, 5))
h.settle(); h.wild |= (h.ht > 0) & (h.c == '.')
for x0, y0, x1, y1 in ((17, 10, 22, 12), (114, 11, 118, 13)): h.wild[y0:y1 + 1, x0:x1 + 1] = False; h.cleared[y0:y1 + 1, x0:x1 + 1] = True                         # the bitten turf on the two ledges
h.keep(594, (116, 67, 129, 71), (110, 72, 136, 79))
# ---- and how far its shadow comes
h.shade(((-2, 5), (152, 5), (152, 16), (142, 16), (135, 20), (128, 22), (115, 21), (110, 24), (106, 28), (91, 30), (85, 26), (79, 23), (70, 22), (64, 21), (56, 24), (48, 22), (47, 18), (39, 18), (38, 22), (24, 23), (9, 21), (-2, 19)))
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def bloom(k, *at): h.tile((4939, 4941, 5639)[k], *at)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
# ---- the gate in the wall
put(('stw_tower_round', 38, 12), ('stw_tower_round', 48, 12), ('pf_barricade', 40, 8), ('pf_barricade', 46, 8))
A_ = [max(l[r][c] for l in K.STAMPS['stw_arch_flat']['layers']) for r in (0, 1) for c in (0, 1, 2, 2, 2, 2, 3, 4)]                # the arch over the road, tower to tower, as wide as the road and its two verges
h.raws += [(2, 40 + i % 8, 12 + i // 8, t) for i, t in enumerate(A_)]
# ---- the Four Ways: the inn, its stable yard, the well at the crossing, the signpost with one arm too many
h.house('sh_inn', 13, 38); put(('pf_signpost', 26, 44), ('pf_well', 28, 33), ('wr_supply', 6, 37), ('hb_barrels', 22, 36), ('hb_barrel2', 9, 37), ('pf_wlamp', 22, 38), ('pf_hayrick', 6, 34)); bloom(0, (18, 39), (20, 39)); bloom(2, (21, 39))
# ---- the tithe barn, and the queue at it
h.house('mm18', 53, 32); put(('pf_wagon', 58, 33), ('wr_supply', 60, 36), ('wr_sacks', 50, 33), ('wr_sacks', 51, 33), ('wr_sacks', 50, 34), ('wr_tally', 58, 30), ('hb_crates4', 46, 31)); tree('tr_oak', (49, 26), (57, 21))
# ---- the other one, which is full, and the field across the road where ten ricks stood: nine do, and the tenth's on its way over
h.house('mm20', 86, 33); h.house('dp80', 94, 32); put(('sh_crates', 98, 32), ('wr_sacks', 84, 34), ('wr_sacks', 83, 34), ('hb_barrel2', 90, 33), ('pf_wagon', 83, 45))
put(*(('pf_hayrick', x, y) for x, y in ((87, 49), (88, 51), (90, 53), (91, 55), (92, 57), (94, 59), (95, 61), (97, 63), (98, 65))))
# ---- the barley farmer's
h.house('dp45', 72, 49); put(('pf_well', 66, 48), ('hb_washline', 64, 51), ('hb_barrel', 76, 49), ('nt_log', 77, 52), ('hb_cask', 68, 50)); bloom(1, (70, 50), (74, 50)); bloom(2, (69, 50), (75, 50))
tree('tr_oak', (79, 55), (72, 68), (71, 61)); put(('nt_reed1', 61, 57), ('nt_reed1', 70, 58), ('nt_reed1', 69, 59), ('x_boulder_grey', 67, 69))
# ---- the strip nobody works, and the stone in it
put(('pf_roadstone', 99, 53)); bloom(1, (98, 54), (100, 54)); bloom(0, (98, 55), (99, 55), (100, 55))
# ---- the chapel at Southgate: two yews, a bell in a frame, and the churchyard with four in it, on the side the sun gets to
h.house('dp64', 108, 55); SIGNS = {'Southgate Chapel Window': (109, 55)}                  # the window's next to the door now
put(('vb_bell', 104, 60), ('pf_shrine', 113, 53), ('pf_stonebench', 109, 60)); tree('tr_pine2', (102, 54), (112, 51))
for x, y, k in ((104, 50, 0), (106, 50, 1), (104, 53, 1), (106, 53, 0)): h.tile((673, 672)[k], (x, y)); h.tile((681, 680)[k], (x, y + 1))
bloom(0, (105, 51), (103, 54)); bloom(2, (105, 54))
# ---- the way in, bricked up
put(('pf_minemouth', 73, 14)); h.last = [(74, 15 + r, max(l[1 + r][0] for l in K.STAMPS['stw_wall_m']['layers'])) for r in (0, 1)]; h.tile('nt_rocks_s1', (72, 17)); h.tile('nt_rocks_s2', (77, 17))
# ---- back in a month: the heap of stone has been there since spring, and so has what lives in it
put(('pf_barricade', 145, 21), ('pf_barricade', 144, 24), ('wr_supply', 146, 25), ('nt_rocks_s0', 141, 21), ('nt_rocks_s2', 142, 21), ('nt_rocks_s1', 140, 21), ('wr_sandbags', 143, 21)); bloom(0, (145, 23), (141, 24)); bloom(1, (147, 22))
# ---- the road's own things
put(('pf_signpost', 142, 36), ('pf_roadstone', 45, 41), ('pf_roadstone', 108, 40), ('pf_wlamp', 47, 34), ('pf_wlamp', 118, 44), ('pf_wlamp', 125, 36))
tree('tr_oak', (24, 57), (134, 23), (119, 51), (31, 64), (52, 65), (4, 25)); tree('nt_lime', (99, 33), (20, 20)); put(('nt_log', 25, 67), ('x_boulder_grey', 107, 17), ('x_boulder_grey', 78, 17), ('x_boulder_grey', 27, 17), ('x_boulder_grey', 88, 23), ('x_boulder_grey', 135, 13))
# ---- the plough's furrows, as far as it's got
h.tile('wr_rut0', (32, 48), (33, 48), (34, 48), (31, 50), (32, 50), (33, 50), (30, 52), (31, 52), (32, 52)); h.tile('wr_rut1', (32, 49), (33, 49), (34, 49), (30, 51), (31, 51), (32, 51))
# ---- who lives here
L = h.life
L('STOUTLAND', 19, 40, 'sleeps', face='left', why='the inn dog, asleep by the mounting block, where the whole of Velmora has to step round it')
L('CHATOT', 27, 45, 'stands', face='left', why='sits by the signpost and tells everybody what the last traveller said')
L('MUDSDALE', 56, 35, 'stands', face='left', why='first in the queue at the tithe barn')
L('MUDBRAY', 59, 37, 'stands', face='left', why='second, and new to it')
L('MAUSHOLD', 91, 34, 'stands', face='up', why='lives in the full barn: sixteen of them keep nine')
L('TANDEMAUS', 89, 35, 'bolts', face='right', why='out with a mouthful of tithe')
L('HERDIER', 86, 36, 'stands', face='right', why="one of Hob's, keeping the road clear for the wagons")
L('LILLIPUP', 90, 38, 'grazes', why='the other one, learning')
L('MUDSDALE', 82, 46, 'stands', face='up', why='has the tenth rick behind it and is waiting for a gap in the road')
L('TAUROS', 29, 53, 'walks', path=((29, 59),), face='down', why='ploughs down the strip and back')
L('TAUROS', 28, 53, 'walks', path=((28, 59),), face='down', why='its yoke-mate')
L('ROOKIDEE', 31, 51, 'stands', face='left', why='follows the plough for the worms')
L('ROOKIDEE', 33, 49, 'grazes', why='follows it too, further back, where it is safer')
L('PIDOVE', 32, 53, 'bolts', face='left', why='the same')
L('STOUTLAND', 97, 54, 'sleeps', face='right', why="the old farmer's: whoever worked this strip is under the stone, and nobody has the heart to tell it")
for x, y in ((54, 43), (56, 43), (58, 43), (60, 43)): L('SUNFLORA', x, y, 'stands', face='down', why='stand on the first ground the shadow never gets to')
L('SKIDDO', 18, 11, 'grazes', why='has a ledge of the wall, and nobody can tithe it there'); L('SKIDDO', 21, 12, 'grazes', why='the same'); L('GOGOAT', 116, 12, 'stands', face='down', why='watches the whole Row from its ledge')
L('CHIMECHO', 77, 18, 'flies', path=((75, 17), (73, 19), (76, 20)), why='hangs about the bricked-up door; something in there rings back')
L('COMBEE', 58, 24, 'flies', path=((62, 22), (64, 28), (68, 26)), why='works the lavender and carries it over to the clover'); L('COMBEE', 104, 28, 'flies', path=((108, 31), (112, 28), (109, 25)), why='works the far strips'); L('CUTIEFLY', 31, 24, 'flies', path=((29, 28), (37, 26), (38, 21)), why='takes what the Combee leave')
L('GEODUDE', 141, 22, 'sleeps', why='moved into the heap of road stone in spring; the road-mender works round it'); L('GEODUDE', 139, 22, 'stands', face='left', why='the same heap')
L('CACTURNE', 131, 53, 'stands', why='somebody put it in the barley to keep the birds off'); L('ROOKIDEE', 133, 54, 'stands', face='left', why='is not kept off')
L('MILTANK', 74, 64, 'grazes', why='down in the brook meadow till milking'); L('MILTANK', 72, 71, 'grazes', why='the same')
L('LECHONK', 76, 53, 'grazes', why='has the run of the yard'); L('LECHONK', 68, 52, 'sleeps', why='has had it')
L('TYMPOLE', 63, 56, 'swims', path=((68, 57),), face='right', why='in the farm pond'); L('TYMPOLE', 67, 58, 'swims', path=((62, 58),), face='left', why='in the farm pond')
L('DEERLING', 35, 60, 'bolts', face='left', why='in the barley at the wood end, where nobody looks'); L('DEERLING', 37, 62, 'bolts', face='left', why='its twin')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
