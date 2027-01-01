"""Gullcry Cliffs (561).
What you'd tell a friend: the road falls into the sea halfway along, and a piece of it is still standing out there on a pillar, with a Pelipper asleep in the middle of it.
The one big thing: the edge.  Black rock, five lines of it, the whole length of the map, bitten into from the sea side: a bight with a rookery in it, a headland, the shelf the Kilowattrel want, the gut where the slide went,
    a hole in the clifftop that the sea comes up through, and at the bottom a black beach.  The road runs between that and the hill, and the hill is black too.  Trees only where the Rimewood stops, at the south end.
Who's here: birds, everywhere, on every ledge you can't get to; and what lives off them and off the herring.  People use the road for the post, for the caves (it's shut) and for the fishers' stair.
Small places: the broken road and its two barriers facing each other over the water; the rescue camp by the south cave, and the Machoke still clearing stones; the Gannet Stair down to the Cramorant; the signal fire nobody
    has lit, which the Murkrow are taking to bits; the stone on the south cliff with a dog that watches for a boat; the fishers' beach, houses with their backs to the cliff and their doors on the water.
Heights: 0 the sea and the shingle, 1 and 2 the birds' ledges, 3 the nesting shelf, 5 the road, 6 to 10 the hill."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *

d = Canvas(64, 130, '~')
d.area('%', (66,-2),(60,-2),(61,8),(63,12),(63,20),(60,24),(57,28),(60,32),(63,36),(63,42),(60,47),(62,54),(62,58),(56,65),(40,65),(38,67),(46,69),(56,74),(60,81),(63,87),(62,96),(57,103),(55,111),(53,117),(44,120),(43,132),(66,132))
d.area('~', (55, 110), (62, 109), (64, 117), (58, 121), (54, 118)); d.area('~', (43, 118), (52, 118), (56, 124), (52, 129), (42, 129))
# ---- the white ground on top, cut out of rock and sea
d.area('.', (-2, -2), (52, -2), (56, 8), (57, 20), (40, 20), (40, 34), (57, 34), (57, 46), (40, 48), (34, 56), (12, 56), (12, 70), (36, 70), (52, 80), (54, 98), (51, 100), (52, 108), (50, 114), (48, 118), (30, 118), (35, 131), (-2, 131))
d.area('.', (38, 20), (50, 20), (50, 33), (38, 33))
# ---- the road, and where it went
d.run('_', 3, (12, -3), (12, 7), (15, 12), (18, 18), (17, 24), (14, 28), (15, 33), (20, 39), (19, 46), (18, 53)); d.run('_', 3, (18, 47), (13, 51), (6, 52))
d.run('_', 2, (14, 11), (22, 11), (32, 9), (42, 11), (47, 13), (51, 14), (51, 18)); d.run('_', 2, (20, 39), (27, 37), (37, 37), (43, 39), (45, 42), (45, 43))
d.run('_', 3, (18.5, 72), (18.5, 76), (13, 81), (13, 86), (15, 94), (18, 100), (17, 108), (14, 116), (12, 122), (12, 132)); d.run('_', 3, (13, 81), (10, 78), (5, 78))
d.run('_', 2, (17, 97), (24, 95), (32, 95), (39, 96), (39, 98)); d.area('_', (17, 61), (20, 61), (20, 65), (17, 65)); d.run('_', 2, (37, 95), (37, 90), (36, 85), (38, 80), (37, 76))
# ---- wood: what comes up out of the Rimewood, and stops
d.area('#', (-2, 105), (5, 106), (9, 110), (9, 116), (7, 119), (8, 124), (10, 127), (10, 132), (-2, 132)); d.area('#', (21, 110), (26, 110), (28, 114), (33, 122), (52, 124), (52, 132), (17, 132), (17, 124), (20, 117), (26, 110))
d.area('.', (4, 118), (10, 117), (10, 123), (6, 123), (4, 122))
# ---- long grass: blue in the lee, straw where the wind has it
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (6, 12), (12, 11), (16, 18), (14, 25), (11, 25), (9, 17)); G('"', (19, 13), (28, 13), (27, 18), (24, 25), (20, 28), (18, 26), (20, 19)); G('b', (36, 3), (41, 0), (46, 2), (44, 5), (40, 9), (36, 8)); G('b', (36, 12), (41, 13), (46, 17), (44, 18), (36, 18))
G('b', (24, 42), (29, 39), (35, 40), (36, 45), (32, 48), (26, 52), (23, 48)); G('b', (35, 40), (41, 40), (43, 42), (41, 45), (35, 45)); G('"', (12, 34), (15, 36), (17, 41), (16, 47), (13, 47))
G('b', (35, 75), (40, 76), (47, 84), (50, 90), (49, 96), (43, 94), (42, 89), (35, 84)); G('b', (39, 90), (44, 90), (46, 98), (40, 98)); G('b', (27, 96), (35, 96), (37, 98), (27, 98)); G('"', (10, 96), (14, 98), (16, 104), (11, 105), (9, 102)); G('b', (27, 52), (31, 53), (30, 57), (27, 57)); G('b', (46, 45), (53, 45), (53, 47), (47, 47)); G('b', (39, 21), (42, 21), (41, 27), (39, 27)); G('b', (45, 31), (50, 30), (50, 33), (43, 33)); G('"', (19, 99), (27, 97), (26, 104), (22, 104)); G('"', (8, 107), (14, 105), (14, 111), (11, 120), (9, 117)); G('"', (19, 111), (22, 109), (20, 119), (17, 124), (15, 122))
# ---- bare rock where the wind keeps the snow off
B = lambda *p: d.area('+', *p, off='_')
B((44, 6), (50, 6), (50, 12), (48, 12), (44, 10)); B((33, 23), (36, 23), (36, 35), (33, 35)); B((49, 38), (54, 37), (52, 43), (47, 43), (47, 41)); B((20, 73), (33, 73), (33, 76), (20, 76)); B((44, 85), (48, 85), (49, 90), (45, 90))
# ---- the shingle
d.area('=', (31, 109), (35, 107), (42, 108), (48, 104), (54, 103), (53, 111), (49, 119), (34, 119), (34, 114), (31, 113), on='.')
COVER = d.text()
KEY = dict(b='tg_straw')
h = Sketch(64, 130, 52, rock('basalt'), "0-129| 0", COVER, KEY, wood=['x_pine_snow'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf'), ('patch', 'L_floorpatch_'), ('patch', 'S_floorpatch_')], steps='basalt', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Sea deep', 'rejuvenation'))

# ---- the rock.  0 the sea and the fishers' shingle, 2 the rookery ledge, 3 the nesting shelf, 5 the road, 6 and up the hill the road runs under
mass(h, 0, 5, (-6, -6), (54, -6), (54, 2), (55, 5), (55, 9), (59, 12), (60, 15), (60, 20), (57, 23), (41, 23), (41, 31), (55, 31), (59, 34), (60, 38), (59, 42), (55, 48), (46, 48), (44, 50), (37, 50), (36, 54), (30, 55), (30, 58), (13, 58), (13, 68), (30, 68), (36, 69), (44, 72), (50, 76), (55, 82), (57, 90), (55, 98), (52, 103), (31, 103), (31, 114), (33, 118), (35.5, 121.6), (41, 122.6), (46, 122), (50, 124), (51.5, 127), (52, 136), (-6, 136))
mass(h, 0, 2, (48, 0), (57, 0), (58, 4), (58, 9), (54, 12), (48, 11))
mass(h, 0, 2, (36, 16), (55, 16), (54, 24), (51, 27), (53, 31), (56, 37), (36, 37))
mass(h, 0, 3, (24, 40), (56, 40), (59, 46), (58, 51), (60, 55), (59, 59), (52, 61), (44, 59), (36, 61), (27, 60), (24, 56))
mass(h, 0, 1, (30, 56), (45, 57), (48, 62), (42, 64), (31, 63))
mass(h, 0, 2, (48, 82), (59, 83), (61, 89), (59, 97), (54, 99), (48, 98))
mass(h, 0, 2, (15, 60), (22, 60), (22, 66), (15, 66))                                         # what is left of the road
mass(h, 0, 1, (48, 122), (52, 121), (56, 124), (55, 128), (54, 134), (48, 134)); mass(h, 0, 1, (55, 114), (57, 112), (61, 111), (63, 113), (62, 116), (59, 118), (56, 117))
# ---- the hill
mass(h, 5, 6, (-6, -6), (10, -6), (10, 2), (7, 6), (6, 12), (9, 17), (11, 23), (9, 28), (10, 34), (13, 39), (12, 46), (9, 50), (-6, 50))
mass(h, 5, 4, (14, -6), (35, -6), (34, 1), (30, 6), (23, 8), (18, 6), (16, 3), (15, 1), (14, 1)); mass(h, 5, 4, (32, -6), (56, -6), (52, 1), (49, 1.6), (45, 3.2), (39, 2.6), (36, 4), (32, 4))
mass(h, 5, 4, (29, 14), (33, 14), (33, 30), (31, 34), (24, 35), (23, 29), (26, 22), (27, 17))
mass(h, 5, 5, (-6, 53), (9, 53), (8, 60), (10, 68), (10, 76), (-6, 76))
mass(h, 5, 5, (-6, 83), (4, 83), (9, 88), (11, 94), (9, 102), (4, 108), (-6, 111))
gloup = Canvas(64, 130, '.').area('~', (24, 81), (28, 81), (29, 86), (26, 88), (23, 86)); h.ht[gloup] = 0; h.wet |= gloup
h.settle(); h.ht = sum(ND.binary_opening(np.pad(h.ht >= n, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2].astype(int) for n in range(1, 12)); h.settle()       # no spur of rock one tile thin
h.wet &= h.ht == 0; h.wild &= h.ht == 5; h.rocky |= (h.ht < 5) & (h.ht > 0) | (h.ht > 5) | h.wet; h.rocky[53:72, :13] = True
R = h.roles(); h.cl0 = np.zeros((130, 64), bool)
for x, y in R: h.cl0[y, x] = True
h.raws += [(0, x, y, 10395) for (x, y), r in R.items() if r in ('n', 'ine', 'inw') and h.ht[y, x] == 5]     # the snow comes right up to the brink
h.mouth(6, 49); h.mouth(6, 75)
h.flight(50, 18, 2, 3, 'wood'); h.flight(44, 43, 2, 2, 'basalt'); h.flight(38, 98, 2, 5, 'basalt')


# ---- trees: the last of the Rimewood, and what the wind has left of the rest
for n, x, y in (('x_pine_snow', 22, 34), ('x_pine_snow', 28, 34), ('x_pine_snow', 31, 33), ('x_pine_snow', 9, 27), ('x_pine_snow', 10, 30), ('x_pine_snow', 26, 7), ('x_pine_snow', 31, 5), ('x_pine_snow', 23, 104), ('x_pine_snow', 10, 102), ('x_pine_snow', 6, 103), ('x_pine_snow', 24, 107), ('x_dead_char', 47, 91), ('x_dead_char', 39, 2)): h.tree(n, x, y)
# ---- what people have put here
h.planks(32, 107, 37, 107, 'pier'); h.planks(42, 108, 56, 109, 'pier'); h.planks(38, 118, 46, 119, 'pier')
h.house('wb_hut', 34, 106); h.house('wb_short', 44, 107); h.house('wb_smoke', 41, 117)
for n, x, y in (('fw_stone', 14, 3), ('pf_stonebench', 45, 9), ('fw_peg', 52, 16), ('pf_whalebone', 21, 39), ('pf_whalebone', 15, 111), ('pf_signpost', 16, 73), ('pf_signpost', 14, 123),
                ('fw_wood', 49, 39), ('fw_wood', 51, 39), ('fw_wood', 50, 38), ('hb_shed', 46, 35), ('fw_sled', 48, 37),
                ('fw_skull', 22, 52), ('fw_skull', 24, 52), ('fw_skull', 22, 50), ('fw_skull', 24, 50), 
                ('hb_crane', 53, 45), ('hb_barrel2', 52, 48), ('hb_fish', 50, 47),
                ('pf_barricade', 17, 52), ('fw_peg', 19, 52), ('cs_pool_c', 45, 53), ('pf_barricade', 17, 73), ('fw_peg', 19, 73), ('wr_tent_w', 5, 80), ('fw_brazier', 9, 81), ('fw_wood', 7, 83), ('fw_sled', 2, 80), ('wr_sacks', 4, 81),
                ('fw_stone', 47, 86), ('fw_rack', 32, 109), ('fw_rack', 32, 112), ('fw_rack', 45, 113), ('pf_p_net', 34, 111), ('hb_fish', 37, 110), ('hb_barrel2', 45, 116), ('fw_boat_over', 47, 111), ('fw_wood', 31, 105), ('hb_barrel', 48, 106), ('fw_smoke_w', 43, 111),
                ('fw_boat', 53, 110), ('fw_boat', 47, 118), ('hb_post1', 57, 108), ('hb_post1', 37, 119),
                ('pf_whalebone', 9, 6), ('pf_whalebone', 13, 20), ('pf_whalebone', 23, 36), ('pf_whalebone', 15, 45), ('pf_whalebone', 11, 85), ('pf_whalebone', 20, 97), ('pf_whalebone', 19, 60),
                ('x_boulder_basalt', 13, 73), ('x_boulder_basalt', 24, 73), ('x_boulder_basalt', 26, 74), ('x_boulder_basalt', 30, 73), ('x_boulder_basalt', 36, 50), ('x_boulder_basalt', 31, 51), ('x_boulder_basalt', 33, 23), ('x_boulder_basalt', 34, 32), ('x_boulder_basalt', 21, 27), ('x_boulder_basalt', 10, 98), ('x_boulder_basalt', 8, 9), ('x_boulder_basalt', 47, 31),
                # out there
                ('bs_stack', 58, 0), ('bs_stack2', 61, 3), ('bs_stack', 57, 25), ('bs_stack2', 60, 28), ('bs_stack', 61, 23), ('bs_arch', 53, 64), ('bs_stack2', 48, 66), ('bs_stack', 60, 70), ('bs_stack2', 57, 122), ('bs_stack', 60, 124), ('bs_stack', 41, 119)): h.put(n, x, y)
# the tide's own things, and the birds'
for n, *at in (('cv_nest', (43, 21), (46, 21), (48, 21), (43, 25), (45, 28), (42, 30), (47, 30), (53, 4), (53, 6), (53, 8), (55, 86), (56, 89), (54, 91), (56, 93), (45, 15), (32, 56), (35, 56), (38, 56), (17, 63), (34, 26), (34, 30), (54, 4), (55, 5), (54, 9), (55, 3), (54, 87), (57, 87), (58, 89), (55, 89), (57, 91), (54, 93), (57, 94), (55, 94), (58, 86), (44, 60), (33, 61)), ('cv_guano', (53, 3), (55, 7), (56, 87), (55, 90), (57, 92), (32, 61), (43, 61)), ('cs_wrack1', (36, 114), (43, 110), (50, 106)), ('cs_wrack3', (34, 117), (49, 114)), ('cs_kelp0', (37, 60), (48, 123)),
               ('fw_icy0', (33, 50), (35, 50)), ('fw_icy1', (34, 50)), ('fw_drift1', (8, 77), (12, 75), (4, 51)), ('fw_drift0', (30, 93), (22, 47)), ('fw_drift2', (15, 74), (24, 75))):
    for q in at: h.tile(n, q)
h.put('fw_smoke_w', 25, 81); h.put('fw_smoke_w', 27, 83)                                                                  # the sea breathing out of the hole
deck = {(x, y) for x0, y0, x1, y1, _ in h.boards for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}
for ch, t in (('=', 'L_floorpatch_00'), ('+', 'S_floorpatch_00')):                           # the shingle goes down under the water's edge, and under whatever stands on it
    m = h.c == ch; far = m & ~ND.binary_dilation(~m & ~h.wet, np.ones((3, 3))); h.raws += [(0, int(x), int(y), K.P1(t)) for y, x in np.argwhere(far & (h.ht % 5 == 0)) if (x, y) not in deck and not h.cl0[y, x]]

# ---- who lives here.  Ten thousand birds, and the ones that live off them
for who, x, y, does, path, face, why in (
    # the piece of road that is still standing
    ('PELIPPER', 18, 62, 'sleeps', (), 'down', 'it has nested in the middle of the road, on the piece the slide left standing: nobody will ever come along it'),
    ('WINGULL', 22, 58, 'flies', ((26, 57), (31, 60), (27, 65), (21, 66), (14, 64), (15, 59)), 'right', 'round and round the piece of road, wanting the nest'),
    ('WINGULL', 34, 66, 'flies', ((40, 63), (47, 65), (43, 69), (35, 68)), 'right', 'up the gut on the wind and down again'),
    ('WINGULL', 50, 63, 'flies', ((45, 61), (38, 65), (46, 68), (54, 67)), 'left', 'up the gut on the wind and down again, the other way'),
    ('SEALEO', 39, 61, 'sleeps', (), 'left', 'hauled out on the tide ledge under the nesting shelf, with the pups round her'),
    ('SPHEAL', 36, 61, 'stands', (), 'right', 'a pup, looking back at its mother'), ('SPHEAL', 41, 60, 'stands', (), 'down', 'a pup, thinking about the water'), ('SPHEAL', 34, 60, 'walks', ((38, 60),), 'right', 'a pup that has found out it can roll'),
    # the rookery under the Gannet Stair
    ('CRAMORANT', 43, 22, 'sleeps', (), 'down', 'on its nest'), ('CRAMORANT', 46, 22, 'stands', (), 'right', 'on its nest, shouting at the one next door'), ('CRAMORANT', 48, 22, 'stands', (), 'left', 'on its nest, shouting back'),
    ('CRAMORANT', 48, 27, 'walks', ((48, 24),), 'up', 'up and down the brink of the ledge, making its mind up to dive'), ('CRAMORANT', 43, 30, 'sleeps', (), 'left', 'on the last nest in the row, where it is out of the wind'),
    ('CRAMORANT', 55, 27, 'swims', ((58, 30), (56, 29)), 'left', 'fishing the bight below the rookery'), 
    # the shelves nobody can walk to
    ('EISCUE', 54, 2, 'stands', (), 'right', 'a row of them on the ledge, all facing the sea'), ('EISCUE', 55, 4, 'stands', (), 'right', 'in the row'), ('WINGULL', 53, 5, 'sleeps', (), 'left', 'on a nest at the back of the shelf'), ('EISCUE', 54, 7, 'stands', (), 'left', 'in the row, facing the wrong way'),
    ('EISCUE', 56, 86, 'stands', (), 'right', 'the south colony, at the edge'), ('EISCUE', 55, 88, 'walks', ((55, 92),), 'down', 'up and down the ledge behind the others, looking for its place'), ('EISCUE', 57, 90, 'stands', (), 'right', 'the south colony, at the edge'), ('EISCUE', 57, 93, 'stands', (), 'down', 'the south colony, last in the row'), ('WINGULL', 54, 89, 'sleeps', (), 'right', 'on a nest at the back of the shelf'), ('WINGULL', 56, 85, 'stands', (), 'left', 'about to take somebody else\'s place'), 
    ('WINGULL', 60, 12, 'flies', ((61, 18), (58, 23), (60, 8), (57, 4)), 'down', 'along the face past the ledges'), ('WINGULL', 47, 29, 'flies', ((52, 32), (58, 33), (62, 28), (55, 22), (48, 20)), 'right', 'over the rookery and out round the stacks, all day'), ('WINGULL', 57, 80, 'flies', ((62, 86), (61, 96), (57, 100), (60, 90)), 'right', 'along the face past the ledges'),
    ('WATTREL', 34, 55, 'bolts', (), 'down', 'a chick, much too near the edge'), ('WATTREL', 37, 55, 'stands', (), 'left', 'a chick calling it back'), 
    # the road
    ('MURKROW', 47, 40, 'stands', (), 'down', 'taking the signal fire to pieces, a stick at a time, for its own nest'), ('MURKROW', 50, 41, 'stands', (), 'left', 'holding a stick for it'),
    ('BERGMITE', 11, 33, 'grazes', (), 'right', 'licking the ice off the foot of the hill, out of the wind'), ('BERGMITE', 10, 26, 'sleeps', (), 'down', 'mistaken for ice twice a day'),
    ('PILOSWINE', 11, 81, 'stands', (), 'left', 'the sled beast from the rescue camp, waiting to be loaded'), ('MACHOKE', 22, 74, 'walks', ((20, 74),), 'left', 'clearing the slide by hand, one stone at a time'),
    ('CHATOT', 14, 76, 'stands', (), 'right', 'it has learnt what the sign says and tells everybody'), ('HERDIER', 46, 88, 'stands', (), 'right', 'it sits by the stone and watches for a boat'),
    ('WATTREL', 27, 79, 'flies', ((30, 83), (27, 88), (22, 85), (23, 80)), 'left', 'in and out of the hole the sea comes up through; the nests are under the lip'), ('WATTREL', 22, 87, 'flies', ((21, 81), (26, 77), (31, 80), (29, 88)), 'up', 'the same, the other way round'),
    ('DELIBIRD', 17, 104, 'walks', ((17, 100), (14, 94), (13, 88)), 'up', 'the post for Ebbmouth, looking for a way round the slide'), 
    # the fishers' beach
    ('PERRSERKER', 34, 114, 'stands', (), 'up', 'under the racks, waiting for one to fall'), 
    ('MACHOP', 40, 109, 'walks', ((47, 110),), 'right', 'hauling the net up from the pier'), ('KRABBY', 47, 115, 'grazes', (), 'left', 'after the bait barrel'), 
    ('WINGULL', 54, 108, 'stands', (), 'down', 'on the end of the pier, on principle'), ('WINGULL', 39, 111, 'flies', ((44, 114), (48, 109), (41, 107), (34, 110)), 'right', 'round the smoke, screaming'),
    ('DEWGONG', 59, 114, 'sleeps', (), 'left', 'a skerry to itself'),
    ('WALREIN', 48, 123, 'stands', (), 'right', 'this is his rock'), ('SPHEAL', 51, 122, 'stands', (), 'left', 'keeping very still')):
    h.life(who, x, y, does, path, face, why)
# ---- the crown of the Rimewood's great tree stands up over the edge
h.put('pf_g_elder_ice', 25, 127)
# ---- along the edge the trees are the next map's: its kinds, in its rows, so that it's one wood
def edge_wood(*strips):
    """(squares, trees, pitch, lean, at) for each edge; everything else keeps this map's own wood"""
    names, pitch, lean, at = h.woods; free = ~np.any([m for m, *_ in strips], axis=0); h.deepwood(names, pitch, lean, at, where=h.wild & free)
    for m, v in h.others: h.deepwood(v, pitch, lean, at, m & ~h.cleared & free); h.wild |= m & ~h.cleared
    for m, *w in strips: h.deepwood(*w, where=h.wild & m)
    h.woods = None
Y = np.arange(130)[:, None] * np.ones((1, 64), int); edge_wood((Y >= 127, ['x_pine_snow'], (3, 2), (0, 1), (0, 0)))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
