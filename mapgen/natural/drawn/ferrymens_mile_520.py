"""The Ferrymen's Mile (520), the first road of the game.

The first stretch, as a new player walks it: the cove on the left before you've gone ten steps, up two flights of chalk to the Bell, and there it all is.
One sentence: the road runs along the top of the chalk between the sea and the sheep, with one small beck beside it all the way, from where it jumps off the cliff to where it comes out of the hill.
The big thing: the edge.  The sea comes in under the road three times, at the cove, below the ferryman's hedges and in the bight the road has to bend round; on the other hand the down goes up in one long slope.
Who lives here: sheep, gulls, the wrong ducks, a family of Bidoof with a building permit; ferrymen, a shepherd, Hale's people, children with one Pokemon each.
Small places: the cove with a boat in its cave, a rock pool and a gulls' ledge you can walk out on; the medic's tent and its queue; the toll booth with a Meowth where the toll man sat; the hay field with the cart being eaten by its
own horse; the duck pond that got three Psyduck; the hedges a ferryman planted; the Bidoof dam; the fold, with a Herdier asleep at the hole the sheep went out by.
Heights: 0 the sea and the cove.  The road goes up 1, 2, 3 from the harbour to the Bell and stays there.  4 the down, where the sheep are, and Hale's bottom terrace; 5 and 6 the two above it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(64, 110, '#'); R = lambda *p: d.area('.', *p)
# ---- the ground you walk on, from the harbour end upwards
R((14, 111), (14, 108.6), (12, 106), (13, 103), (13, 100), (15, 100), (15, 97), (12, 95), (12, 86), (10, 83), (6, 81), (6, 68), (9, 66), (15, 63), (22, 62), (25, 57), (26, 50), (25, 44), (28, 41), (34, 38), (43, 33), (44, 35), (41, 42), (39, 46), (37, 52), (36, 58), (39, 61),
  (46, 62), (49, 65), (55, 67), (56, 73), (53, 79), (45, 80), (42, 76), (41, 72), (37, 71), (33, 74), (32, 81), (29, 84), (27, 86), (28, 91), (28, 95), (25, 96), (24, 102), (23.4, 107), (22, 109), (19, 109), (19, 111))
R((9, 85), (12, 85), (12, 95), (9, 95)); R((22, 98), (33, 98), (33, 96), (51, 96), (54, 98), (53, 104), (50, 107), (43, 107), (38, 104), (30, 105), (22, 104)); d.area('#', (26, 99), (30, 98), (36, 98), (39, 99), (36, 101), (27, 101))       # the gulls' ledge; the medic's glade
R((-1, 72), (8, 72), (8, 76), (-1, 76))                                                                                                                                  # the way west
R((29, -1), (35, -1), (35, 9), (38, 10), (37, 30), (36, 33), (34, 37), (27, 39), (22, 42), (17, 42), (17, 39), (19, 38), (19, 32), (23, 32), (26, 30), (28, 28), (28, 19), (25, 18), (21, 16), (18, 14), (19, 11), (24, 10), (27, 5))        # along the edge, round the bight
R((37, 3), (49, 4), (53, 8), (56, 13), (56, 21), (54, 26), (50, 28), (46, 30), (37, 31))                                                                                  # the sheep, on the down
R((49, 33), (55, 32), (60, 36), (59, 46), (49, 45)); R((43, 45), (47, 43), (56, 47), (55, 54), (43, 53)); R((37, 50), (42, 52), (51, 55), (52, 60), (46, 62), (37, 60))       # Hale's three terraces
R((5, 48), (7, 45), (12, 43), (17, 43), (20, 48), (20, 53), (5, 54)); R((4, 53), (20, 53), (20, 44), (25, 44), (25, 58), (20, 61), (15, 64), (5, 65))                                       # the far bank: the knoll, the well, the maze
d.area('#', (34, 46), (38, 44), (39, 49), (37, 52), (36, 57), (33, 56), (32, 52), (33, 49))                                                                              # a tongue of the wood at the foot of the down
R((-1, 67), (2, 67), (2, 72), (-1, 72))                                                                                                  # two squares of heath, shut off by the bushes on the bank: the barrier has to stay the only way
# ---- the beck
d.run('%', 3, (43.5, -2), (43.5, 16.5), (42.5, 19), (42.5, 33), (39, 36.5), (33, 39.5), (26, 39.5), (23.5, 43), (23.5, 47), (24.5, 51), (24.5, 55), (21, 60), (17, 61.5), (13, 64.5), (8, 66), (5, 69), (4.5, 72), (4.5, 84), off='')
d.area('%', (40, 5), (46, 5), (48, 7), (47, 9), (44, 12), (41, 10), (39, 8)); d.area('%', (45, 70), (49, 67), (53, 68), (54, 71), (52, 74), (48, 76), (45, 75), (44, 72))      # Tam's pool; the duck pond
d.run('%', 2, (52, 58), (52, 69), off='')
d.area('s', (5, 91), (9, 87), (9, 95), (13, 95), (15, 97), (15, 100), (13, 100), (13, 103), (10, 103), (6, 99), (5, 95))
# ---- the road
d.run('_', 3, (32.5, -2), (32.5, 4), (30.5, 8), (28.5, 12), (28.5, 15), (32.5, 19), (33.5, 23), (31.5, 28), (28.5, 33), (28.5, 42), (27, 46), (28.5, 52), (28.5, 56), (26, 62), (24.5, 67), (23.5, 72), (22.5, 79), (22.5, 86), (21.5, 90), (19.5, 92), (19.5, 95), (17.5, 98), (16.5, 102), off='%')
d.run('_', 4, (16, 102), (16, 113)); d.run('_', 3, (-2, 73.5), (13, 73.5), (18, 72), (24, 72), off='%'); d.run('_', 2, (26, 62), (41, 62), off='%'); d.run('_', 2, (17, 95), (14, 95)); d.run('_', 2, (17, 102), (30, 103), (38, 102), (45, 103))
d.run('_', 2, (30, 11), (37, 11)); d.run('_', 2, (37, 10), (37, 8), (40, 13), (40, 19), (48, 19), off='%'); d.run('_', 2, (29, 33), (39, 32), (39, 28), (39, 19), off='%')
d.run('_', 2, (41, 60), (41, 58), (44, 55), (44, 53)); d.run('_', 2, (44, 52), (44, 49), (50, 47), (50, 45)); d.run('_', 2, (50, 44), (50, 41), (53, 39))
for b in (((38, 55), (41, 55), (41, 57), (38, 57)), ((45, 49), (49, 49), (49, 52), (45, 52)), ((51, 42), (55, 42), (55, 44), (51, 44)), ((55, 38), (58, 38), (58, 41), (55, 41))): d.area('=', *b)          # dug ground, a bed to each berry
d.area('=', (-1, 72), (4, 72), (4, 75), (-1, 75))
# ---- long grass: each stand lies against something
G = lambda *p: d.area('"', *p, on='.')
G((44, 20), (47, 21), (46, 29), (44, 30)); G((50, 20), (56, 19), (54, 27), (50, 28)); G((38, 65), (45, 65), (47, 68), (44, 71), (43, 75), (40, 72), (36, 71)); G((11, 66), (15, 64), (15, 70), (11, 71)); G((24, 87), (27, 86), (28, 94), (24, 94)); G((27, 78), (32, 76), (32, 82), (27, 84))
G((19, 104), (24, 104), (23, 111), (20, 111)); G((7, 49), (12, 49), (13, 51), (11, 53), (6, 53)); G((43, 104), (50, 103), (49, 107), (43, 107)); G((33, 41), (40, 39), (41, 43), (37, 46), (33, 48), (31, 45)); G((22, 34), (24, 33), (24, 38), (21, 41), (17, 42), (18, 39)); G((24, 4), (29, 3), (28, 8), (24, 11), (20, 12))
Y = lambda *p: d.area('y', *p, on='.')                                                                                                                                  # gorse, along the edge and nowhere else
Y((9, 77), (13, 76), (17, 78), (19, 81), (18, 83), (13, 83), (12, 80), (9, 80)); Y((14, 90), (16, 86), (19, 86), (20, 88), (17, 92), (14, 92)); Y((7, 47), (12, 46), (13, 44), (16, 45), (16, 48), (13, 49), (10, 47), (8, 49)); Y((-1, 67), (2, 67), (2, 70), (-1, 71)); Y((18, 13), (25, 13), (26, 17), (22, 17)); Y((19, 32), (22, 31), (21, 36), (19, 38)); Y((29, 20), (31, 21), (31, 26), (28, 28))
COVER = d.text() + '''
// the ferryman's hedges: in by the footbridge, three turns, and the middle
56| 7 h*9
57| 7 h.......h
58| 7 h.hhhhh.h
59| 7 h.h...h..
60| 7 h.hhh.h.h
61| 7 h.......h
62| 7 h*9
// flowers: where somebody looks after something
59| 10 ff
69-70| 14 ff 17 ff
9| 32 fff
39-40| 52 ff
87| 14 f
55-56| 30 ff
51| 22 f
103-104| 40 ff
109| 19 hhh
'''
KEY = dict(y='tg_gold', f=[5638, 5650, 5646])
h = Sketch(64, 110, 64, rock('chalk'), "0-109| 0", COVER, KEY, wood=['tr_oak'], water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation'), ('auto', 'Dirt', 'rejuvenation')], steps='chalk', sand='Sand shore', pond=('auto', 'Sea(Grass)', 'rejuvenation'))
# ---- the heights, every line of the chalk by itself.  First what is lower than each line: the bight in the north, the cove in the south
low = lambda *p: Canvas(64, 110, '.').area('#', *p)
h.raise_(1, ~(low((-1, -1), (13, -1), (13, 3), (11, 3), (11, 9), (12, 9), (12, 14), (15, 14), (15, 16), (19, 16), (19, 18), (23, 18), (23, 20), (26, 20), (26, 26), (24, 26), (24, 28), (20, 28), (20, 30), (17, 30), (17, 37), (15, 37), (15, 41), (9, 41), (9, 43), (4, 43), (4, 45), (2, 45), (2, 47), (-1, 47))
            | low((-1, 83), (7, 83), (7, 84), (8, 84), (8, 90), (9, 90), (9, 95), (13, 95), (13, 97), (15, 97), (15, 100), (13, 100), (13, 103), (12, 103), (12, 106), (4, 106), (4, 107), (-1, 107))))
h.raise_(2, ~(low((-1, -1), (14, -1), (14, 4), (12, 4), (12, 8), (13, 8), (13, 13), (16, 13), (16, 15), (20, 15), (20, 17), (24, 17), (24, 19), (27, 19), (27, 27), (25, 27), (25, 29), (21, 29), (21, 31), (18, 31), (18, 38), (16, 38), (16, 42), (10, 42), (10, 44), (5, 44), (5, 46), (3, 46), (3, 48), (-1, 48))
            | low((-1, 82), (7, 82), (7, 83), (9, 83), (9, 85), (12, 85), (12, 92), (15, 92), (15, 94), (25, 94), (25, 98), (33, 98), (33, 97), (40, 97), (40, 96), (51, 96), (51, 98), (53, 98), (53, 106), (52, 106), (52, 111), (-1, 111))))
h.raise_(3, ~(low((-1, -1), (16, -1), (16, 6), (14, 6), (14, 12), (18, 12), (18, 14), (21, 14), (21, 16), (25, 16), (25, 18), (28, 18), (28, 28), (26, 28), (26, 30), (22, 30), (22, 32), (19, 32), (19, 39), (17, 39), (17, 43), (11, 43), (11, 45), (6, 45), (6, 47), (4, 47), (4, 49), (-1, 49))
            | low((-1, 81), (8, 81), (8, 82), (10, 82), (10, 83), (18, 83), (18, 85), (26, 85), (26, 87), (27, 87), (27, 91), (28, 91), (28, 97), (32, 97), (32, 96), (39, 96), (39, 95), (52, 95), (52, 97), (54, 97), (54, 107), (53, 107), (53, 111), (-1, 111))))
# the down: three lines close together round the north and west of the spur, and they part on the sunny side, where the berries are
mass(h, 3, 1, (36, -1), (36, 6), (35, 6), (35, 10), (38, 10), (38, 15), (37, 15), (37, 25), (36, 25), (36, 31), (44, 31), (44, 35), (43, 35), (43, 39), (41, 39), (41, 43), (39, 43), (39, 48), (37, 48), (37, 53), (36, 53), (36, 58), (39, 58), (39, 61), (45, 61), (45, 62), (49, 62), (49, 64), (55, 64), (55, 66), (65, 66), (65, -1))
mass(h, 4, 1, (46, 30), (46, 35), (45, 35), (45, 40), (43, 40), (43, 44), (42, 44), (42, 53), (48, 53), (48, 54), (54, 54), (54, 56), (65, 56), (65, 26), (57, 26), (57, 28), (50, 28), (50, 30))
mass(h, 5, 1, (48, 32), (48, 37), (47, 37), (47, 41), (48, 41), (48, 45), (53, 45), (53, 46), (58, 46), (58, 48), (65, 48), (65, 29), (58, 29), (58, 31), (52, 31), (52, 32))
mass(h, 4, 1, (38, -1), (38, 4), (49, 4), (49, 5), (56, 5), (56, 7), (65, 7), (65, -1)); mass(h, 5, 1, (40, -1), (40, 3), (51, 3), (51, 4), (58, 4), (58, 5), (65, 5), (65, -1))       # where the beck comes out
mass(h, 3, 1, (12, 44), (16, 44), (16, 46), (19, 46), (19, 49), (20, 49), (20, 53), (11, 53), (11, 54), (5, 54), (5, 48), (7, 48), (7, 46), (12, 46))                                 # the head past the well, where the sea cliff is at its highest
mass(h, 3, 1, (-1, 80), (2, 80), (2, 78), (-1, 78))
h.settle(); h.wild &= h.ht > 0; h.wet |= (h.ht == 0) & ~h.sand; h.sand &= h.ht == 0
for x, y, w in ((13, 96, 2), (18, 93, 3), (21, 84, 3), (36, 9, 2), (38, 30, 2), (40, 60, 2), (43, 52, 2), (49, 44, 2), (12, 52, 2)): h.flight(x, y, w, 1, 'chalk')
h.planks(2, 72, 6, 75, 'pier'); h.planks(27, 37, 29, 41, 'pier'); h.planks(41, 18, 45, 19, 'pier'); h.planks(21, 48, 25, 49, 'pier'); h.planks(16, 59, 17, 63, 'pier')
# ---- things.  What the signs and the people talk about first
for n, x, y in (('pf_roadstone', 33, 7), ('pf_well', 20, 50), ('pf_signpost', 16, 63), ('pf_bellpost', 16, 68), ('pf_signpost', 10, 75), ('pf_signpost', 11, 79), ('pf_signpost', 13, 98), ('pf_signpost', 18, 103), ('pf_roadstone', 19, 106), ('pf_signpost', 37, 58), ('pf_fleececross', 43, 56),
                ('hb_shed', 12, 84), ('hb_barrel2', 14, 85),                                                      # the toll booth, its back to the bank
                ('hb_boat1', 7, 94), ('ck_boulder', 13, 100), ('cs_pool_a', 7, 91), ('cv_drift', 7, 99),          # the cove: the boat in its cave, a rock pool, what the tide left
                ('pf_logbench', 8, 79), ('pf_sigpole', 15, 80),                                                   # the lookout: a seat over the fall, and the pole the ferry looks for
                ('wr_tent_b', 8, 68), ('hb_boxes', 11, 69),                                                       # the Accord's post at the bridge
                ('pf_wagon', 29, 67), ('pf_hayrick', 30, 69), ('pf_hayrick', 32, 68), ('pf_hayrick', 35, 66), ('pf_hayrick', 34, 70),          # half the hay is cut: the cart that came for it, and the ricks
                ('wr_tent_w', 46, 99), ('sh_campfire', 41, 100), ('hb_boxes2', 49, 100),                           # the medic
                ('pf_hayrick', 53, 14), ('hb_shed', 53, 7), ('hb_barrel2', 52, 8),                                # the fold
                ('gl_shed', 50, 33), ('pf_stall3', 55, 34), ('hb_barrel2', 54, 37),                               # tarts
                ('nt_birch_h', 36, 37), ('nt_birch_h2', 36, 38), ('nt_birch_h', 35, 39), ('nt_log', 39, 42),          # a dam, in progress
                ('pf_logbench', 44, 77), ('hb_keg', 37, 7), ('pf_logbench', 23, 13), ('pf_logbench', 15, 49),
                ('pf_seastack', 14, 19), ('pf_lacearch', 4, 21), ('hb_boat2', 21, 22), ('pf_seastack2', 7, 36), ('pf_seastack', 1, 92), ('hb_boat3', 12, 31),          # out in the bight
                ('cv_nest', 9, 88), ('cv_nest', 11, 86), ('cv_nest', 9, 92), ('pf_lantern', 22, 68), ('pf_lantern', 30, 41), ('pf_lantern', 26, 34), ('hb_buoy2', 18, 24), ('hb_buoy2', 16, 25), ('hb_buoy2', 20, 26)): h.put(n, x, y)
h.mouth(10, 94); h.put('ck_rock_big', 42, -1); h.clear(51, 54, 53, 57); h.put('ck_rock_big', 51, 55)          # the pond's own spring
h.rail(49, 13, 55, 18, gaps=((49, 15), (49, 16)))
h.trees('tr_oak', (34, 13), (51, 22), (20, 64), (21, 55), (33, 34), (14, 78), (25, 80), (21, 107), (26, 1), (44, 36), (33, 25))
for n, x, y in (('nt_shrub1', 41, 56), ('nt_shrub0', 47, 58), ('nt_shrub1', 47, 56), ('nt_shrub0', 49, 58), ('nt_shrub1', 50, 48), ('nt_shrub0', 52, 48), ('nt_shrub1', 50, 50), ('nt_shrub1', 52, 50), ('nt_shrub0', 56, 42), ('nt_shrub1', 58, 42), ('nt_shrub1', 57, 36),
                ('nt_reed1', 48, 6), ('nt_reed1', 39, 5), ('nt_reed1', 54, 69), ('nt_reed1', 53, 72), ('nt_reed1', 45, 69), ('ck_boulder', 35, 27), ('ck_boulder', 26, 82), ('ck_boulder', 25, 96)): h.put(n, x, y)
# ---- who lives here
L = h.life
L('PIDGEY', 20, 99, 'bolts', why='three of them at crumbs by the first bend; they go up when you come'); L('PIDGEY', 21, 100, 'bolts', face='left', why='the second'); L('PIDGEY', 20, 101, 'bolts', face='up', why='the third, always last')
L('CHANSEY', 48, 103, face='left', why='the medic keeps her: she looks at the queue'); L('BIDOOF', 45, 104, face='right', why='first in the queue at the tent'); L('WINGULL', 44, 104, face='right', why='second, a bad wing'); L('LECHONK', 42, 104, face='right', why='third, nothing wrong with it, there was food')
L('KRABBY', 8, 97, 'walks', [(8, 101), (11, 101)], why='up and down the tide line'); L('SLOWPOKE', 6, 97, face='left', why='fishing with its tail in the sea.  It has been a while'); L('WIGLETT', 9, 102, 'bolts', face='left', why='down its hole'); L('WIGLETT', 11, 102, 'bolts', face='left', why='down its hole too')
L('WINGULL', 10, 88, face='down', why='on the nest, on a ledge you can get to if you look'); L('WINGULL', 10, 91, face='up', why='bringing it something'); L('WAILMER', 5, 86, 'swims', [(4, 90), (4, 100)], why='comes in under the fall to scratch'); L('WINGULL', 2, 96, 'flies', [(8, 90), (12, 84), (6, 100)], why='round and round the stack')
L('MEOWTH', 14, 88, face='down', why='sits where the toll man sat and looks at your pockets'); L('GROWLITHE', 11, 71, 'sleeps', why='the guards brought it to watch the bridge')
L('MUDBRAY', 28, 70, face='right', why='the hay cart horse, eating the hay it was meant to deliver'); L('SKWOVET', 33, 72, 'bolts', face='left', why='helping it')
L('DUCKLETT', 49, 71, 'swims', [(47, 73), (51, 70)], why='alone on the duck pond, waiting for ducks'); L('PSYDUCK', 47, 78, face='up', why='three of these came instead'); L('PSYDUCK', 49, 77, face='up', why='the second'); L('PSYDUCK', 51, 76, face='up', why='the third, further round')
L('OINKOLOGNE', 32, 57, 'walks', [(26, 57)], face='left', why='takes them over the road to drink'); L('LECHONK', 33, 57, 'walks', [(27, 57)], face='left', why='behind her'); L('LECHONK', 34, 57, 'walks', [(28, 57)], face='left', why='behind that one')
L('SKWOVET', 21, 54, face='up', why='the ferry tickets in the well are its nest'); L('HOOTHOOT', 14, 54, 'sleeps', why='sat down to wait for the dark, well short of the hedges'); L('PIKIPEK', 42, 55, face='right', why='not afraid of the scarecrow'); L('PIKIPEK', 45, 56, face='left', why='not either'); L('FIDOUGH', 54, 39, 'sleeps', why='by the shed door, for the warm and the tarts')
L('BIDOOF', 31, 35, face='right', why='foreman of the dam'); L('BIDOOF', 41, 38, 'walks', [(40, 39)], face='left', why='fetching the next log'); L('BIDOOF', 38, 40, face='up', why='saying it won\'t hold')
L('FLETCHLING', 23, 34, face='right', why='one of the birdies'); L('PIDGEY', 23, 36, face='right', why='another'); L('PIKIPEK', 24, 37, face='up', why='the one that is not hers')
L('WOOLOO', 51, 15, 'grazes', why='still in the fold'); L('WOOLOO', 53, 17, 'sleeps', why='too lazy to get out'); L('MAREEP', 52, 16, 'grazes', why='thinks it is a Wooloo'); L('HERDIER', 47, 16, 'sleeps', why='was watching the gate')
L('CHEWTLE', 39, 11, face='up', why='waits for what Tam catches, and has it'); L('WINGULL', 18, 20, 'flies', [(24, 22), (16, 28), (10, 24)], why='over the boat'); L('MANTYKE', 17, 23, 'swims', [(12, 27), (18, 28)], why='in the bight'); L('WINGULL', 26, 15, face='down', why='on the edge, watching the boat come in')
# ---- along the edge the trees are the next map's: its kinds, in its rows, so that it's one wood
def edge_wood(*strips):
    """(squares, trees, pitch, lean, at) for each edge; everything else keeps this map's own wood"""
    names, pitch, lean, at = h.woods; free = ~np.any([m for m, *_ in strips], axis=0); h.deepwood(names, pitch, lean, at, where=h.wild & free)
    for m, v in h.others: h.deepwood(v, pitch, lean, at, m & ~h.cleared & free); h.wild |= m & ~h.cleared
    for m, *w in strips: h.deepwood(*w, where=h.wild & m)
    h.woods = None
Y, X = np.mgrid[0:110, 0:64]; edge_wood(((X < 5) & (Y < 82), ['nt_teal_a'], (3, 2), (1, 0), (1, 0)))
h.raws += [(1, 12, y, RC.vauto('rejuvenation', 'Sea(Grass)', 24)) for y in (0, 1, 2)]                       # the brown lip of Windfall Row's bay runs down as far as the step in the chalk
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
