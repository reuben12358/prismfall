"""Gossamer Wood (524), drawn by Aster.

WHAT IT IS.  The silk forest.  The trees touch and the threads run from one to the next, so the lanes are the only sky there is; and in the middle of it you cross a ravine on a road
made of silk.  That's what you'd tell a friend: there's a bridge in there that somebody SPUN, as wide as a road, and it hums when you walk on it.
THE BIG THING.  The ravine.  The stream comes down from the Briarwick side, goes over the bank in one long fall, and from there it has cut its way down through the wood, east side to
west side, until it comes out in the harvest hollow and goes off to the Lea.  It's the one other place the light gets in, so the leaves are gold along both rims of it and nowhere else.
Three ways over, each by a different maker: stepping stones (nobody), the Weft Bridge (every guild in Briarwick), and a giant that fell across (the wood).
WHO LIVES HERE.  Things that spin.  Ariados keeps the bridge in repair.  Joltik ride whatever moves.  Leavanny dresses the young ones below the steps.  Venonat have the fallen giant.
The weavers take one cocoon in three, down in the hollow, and the Swadloon don't mind.  The road is Briarwick's cloth going out and the Lea's hay coming in.
SMALL PLACES.  The carter who camped a night at the eaves, and the wagon that's part of the wood this morning.  The moss-stone glade, the only full sun in the forest.  Woodward's bench,
that looks down the ravine at his neighbours' bridge.  The still pool off the shut road, where the Kricketot practise and one Kricketune despairs of them.
4 the upper wood, 2 the wood, 0 the ravine and the harvest hollow."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(90, 110, '#'); R = lambda *p: d.area('.', *p)
# ---- the upper wood: the Briarwick lane, the shrine in the north-west, the moss-stone glade over the stream
R((43, -1), (47, -1), (48, 3), (51, 5.5), (57, 6), (63, 9), (63, 13), (58, 11), (52, 10), (45, 11), (44, 14), (41, 18), (37, 20), (35, 24), (35, 29), (28, 29), (28, 23), (29, 19), (33, 13), (38, 9), (42, 6))
R((11, 5), (15, 5), (16, 8), (20, 7), (23, 10), (21, 13), (25, 16), (31, 17), (30, 21), (23, 20), (18, 18), (14, 14), (11, 12))
R((66, 9), (71, 8), (78, 9), (82, 12), (80, 16), (75, 17), (70, 16), (66, 13))
# ---- the nest below the steps, the crossroads, the road in from the Lea
R((28, 28), (35, 28), (37, 31), (36, 34), (34, 36), (34, 39), (36, 42), (43, 43), (55, 43), (55, 49), (47, 49), (40, 48), (34, 46), (30, 48), (27, 53), (24, 55), (20, 55), (12, 55), (5, 54), (-1, 54), (-1, 50), (4, 49), (9, 50), (14, 47), (21, 47), (24, 43), (27, 40), (28, 39), (28, 35), (26, 33), (27, 30))
R((6, 53), (14, 53), (15, 57), (12, 59), (7, 59), (5, 56))
# ---- over the bridge: Woodward's yard, and the way round it to the Deepwood
R((61, 43), (67, 43), (68, 47), (69, 51), (73, 51), (73, 47), (77, 46.5), (91, 46.5), (91, 50), (81, 50), (78, 53), (79, 58), (74, 60), (69, 58), (62, 58), (61, 52))
R((72, 58), (79, 58), (78, 61), (76, 65), (77, 70), (78, 75), (76, 81), (72, 81), (72, 75), (70, 70), (71, 63))
R((72, 80), (78, 80), (84, 82), (85, 86), (82, 89), (76, 90), (71, 87), (70, 83))
# ---- south: the lane, the old weaver's corner, the way down to the fallen giant
R((20, 54), (27, 54), (26, 59), (27, 63), (30, 68), (34, 71), (39, 73), (42, 74), (42, 77), (36, 77), (29, 76), (25, 71), (22, 66), (17, 68), (11, 68), (11, 65), (17, 62), (20, 60))
R((36, 84), (43, 84), (46, 88), (46, 94), (44, 100), (43, 103), (43, 106), (45, 110), (38, 110), (40, 106), (40, 103), (37, 98), (36, 93), (35, 88))
R((45, 88), (53, 85), (62, 87), (65, 93), (60, 99), (51, 98), (45, 93))
# ---- the harvest hollow
R((9, 67), (16, 67), (16, 73), (20, 76), (19, 80), (20, 85), (22, 83), (29, 83), (30, 86), (27, 89), (21, 89), (16, 91), (10, 90), (6, 87), (4, 82), (6, 76), (9, 73))
# ---- the water
d.run('~', 4, (70, -3), (67, 3), (64, 9), (64, 15), (65, 19), (64, 22), (64, 29))
d.area('~', (61, 29), (67, 29), (69, 31), (67, 35), (62, 39), (61, 42), (61, 49), (59, 52), (57, 56), (54, 60), (51, 64), (50, 69), (48, 75), (45, 80), (41, 83), (34, 83), (28, 83), (23, 80), (20, 75), (14, 74), (6, 73), (-2, 74), (-2, 70), (7, 69), (15, 70), (22, 71), (25, 77), (30, 79), (41, 79), (45, 75), (46, 70), (47, 64), (50, 60), (52, 56), (55, 52), (57, 48), (57, 42), (60, 38), (60, 32))
d.area('%', (52, 88), (59, 87), (62, 91), (60, 95), (55, 96), (51, 92))
# ---- the roads
d.run('_', 3, (45.5, -3), (45, 5), (40, 9), (36, 13), (32.5, 18), (31.5, 24), (31.5, 36), (29, 42), (25, 47), (18, 51.5), (8, 51.5), (-3, 51.5), off='~'); d.run('_', 3, (30, 42), (38, 45), (56, 45.5), off='~')
d.run('_', 2, (46, 6), (54, 8), (60, 10.5), (62, 11), off='~'); d.run('_', 2, (31, 18), (26, 16), (21, 15), (18, 13), (17, 10), (13, 8), (13, 6), off='~')
d.run('_', 3, (62, 45.5), (65, 47), (67, 52), (73, 53), (78, 49), (92, 48.5), off='~')
d.run('_', 3, (24, 49), (22.5, 53), (22.5, 56), (24, 59), (24, 62), (27, 69), (32, 73), (39, 75), (39.5, 78), off='~'); d.run('_', 2, (22, 63), (17, 65), (13, 66.5), (13, 75), (15, 78), (15, 82), (13, 85.5), (8, 85.5), off='~'); d.run('_', 3, (39.5, 83), (39.5, 87), (41, 91), (40.5, 95), (39.5, 98), (41.5, 103), (41.5, 112), off='~%')
d.run('_', 2, (75, 53), (75, 59), (73, 63), (73, 70), (75, 76), (75, 80), off='~')
# ---- how high it is: 2 the wood, 4 the upper wood, 1 the shelves of the ravine, 0 the bottom of it
hi = Canvas(90, 110, '2'); V = lambda n, *p: hi.area(n, *p)
V('3', (-2, -2), (92, -2), (92, 24), (84, 28), (76, 27), (70, 27), (58, 27), (52, 25), (46, 25), (41, 28), (36, 30), (26, 30), (18, 30), (12, 33), (5, 36), (-2, 36))
V('4', (-2, -2), (92, -2), (92, 20), (86, 22), (80, 25), (74, 23), (70, 26), (58, 26), (53, 23), (47, 22), (41, 25), (36, 29), (26, 29), (18, 27), (12, 28), (6, 31), (-2, 31))
V('1', (59, 28), (69, 28), (72, 32), (70, 36), (65, 39), (62, 42), (62, 49), (61, 52), (61, 54), (62, 57), (62, 60), (60, 63), (60, 67), (57, 71), (56, 76), (50, 81), (45, 84), (35, 84), (34, 90), (31, 96), (33, 103), (31, 112), (-2, 112), (-2, 65), (4, 65), (4, 66), (8, 66), (8, 67), (17, 67), (22, 69), (27, 75), (31, 78), (40, 78), (42, 76), (44, 70), (44, 63), (47, 58), (50, 54), (53, 51), (56, 48), (56, 41), (58, 37), (57, 31))
V('0', (60, 29), (68, 29), (70, 32), (68, 35), (63, 39), (61, 42), (61, 49), (60, 52), (58, 55), (57, 58), (54, 62), (52, 66), (51, 70), (49, 76), (46, 82), (42, 83), (33, 83), (32, 90), (29, 96), (31, 103), (28, 112), (-2, 112), (-2, 68), (7, 67), (8, 68), (16, 68), (23, 71), (26, 77), (30, 79), (41, 79), (44, 76), (46, 69), (46, 64), (49, 59), (52, 55), (55, 51), (57, 48), (57, 42), (60, 38), (59, 32))
# ---- long grass, in the corners the lanes leave over
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (36, 16), (40, 12), (44, 12), (45, 14), (41, 19), (38, 21), (35, 24), (33, 24), (34, 19)); G('"', (28, 22), (30, 21), (30, 27), (28, 28)); G('"', (17, 6), (20, 7), (23, 10), (21, 13), (20, 9)); G('"', (20, 17), (27, 19), (29, 21), (22, 20))
G('"', (75, 13), (82, 11), (82, 16), (76, 17), (72, 17)); G('"', (49, 3), (51, 5), (57, 6), (62, 9), (57, 8), (50, 6)); G('"', (50, 9), (55, 10), (52, 11), (48, 11))
G('"', (25, 32), (28, 31), (29, 34), (28, 37), (25, 36)); G('"', (33, 46), (39, 47), (53, 47.5), (48, 50), (40, 49), (34, 48)); G('"', (14, 53), (21, 53), (22, 57), (20, 58), (15, 56)); G('"', (25, 50), (29, 48), (28, 54), (26, 60), (25, 57)); G('p', (-1, 49), (5, 49), (6, 50.6), (3, 51), (-1, 51)); G('p', (7, 53), (10, 52.6), (11, 54.4), (8, 55)); G('"', (1, 48), (12, 48), (15, 47), (15, 49), (1, 50))
G('"', (27, 63), (31, 67), (37, 72), (42, 73), (42, 74), (34, 73), (29, 69)); G('"', (25, 71), (29, 73), (36, 76), (37, 78), (28, 77)); G('"', (18, 59), (22, 57), (22, 61), (16, 63), (11, 64), (11, 62))
G('"', (62, 53), (65, 53), (66, 58), (62, 58)); G('"', (77, 52), (80, 51), (80, 57), (77, 59), (77, 55)); G('"', (70, 61), (73, 60), (71, 65), (72, 71), (74, 75), (72, 78), (70, 72)); G('"', (76, 65), (78, 70), (78, 76), (76, 74), (74, 68))
G('"', (70, 83), (74, 82), (76, 85), (75, 90), (71, 88)); G('"', (74, 82), (79, 83), (77, 84)); G('"', (81, 81), (86, 84), (84, 89), (80, 90), (82, 86))
G('"', (35, 85), (38, 86), (39, 95), (39, 100), (36, 96)); G('"', (42, 90), (45, 90), (50, 93), (51, 97), (58, 98), (64, 93), (62, 91), (66, 91), (62, 100), (50, 100), (43, 100)); G('"', (45, 84), (52, 84), (62, 86), (60, 88), (53, 87), (46, 88))
G('"', (21, 84), (29, 83), (30, 87), (25, 90), (22, 88)); G('"', (3, 80), (6, 80), (6, 88), (11, 91), (20, 90), (21, 87), (17, 86), (14, 89), (8, 89), (4, 87)); G('"', (17, 74), (20, 76), (19, 80), (18, 79)); G('"', (14, 67), (17, 68), (17, 70), (14, 70)); G('"', (8, 68), (12, 68), (12, 70), (8, 70))
COVER = d.text()
KEY = dict(p='tg_pink')
h = Sketch(90, 110, 53, rock('moss'), "0-109| 2", COVER, KEY, wood=['sp:silk1'], roads=[('auto', 'DirtDark', 'rejuvenation')], steps='moss', pond=('auto', 'Still water', 'rejuvenation'))
h.ht = hi.g.astype(int); h.settle()
h.flight(30, 28, 3, 2, 'moss'); h.flight(12, 66, 2, 2, 'moss')
# ---- the Weft Bridge: silk, bank to bank
for x in range(54, 64):
    for y, k in ((44, 'n'), (45, 'm'), (46, 's')): h.raws += [(0, x, y, K.P1('gw_bridge_' + k)), (1, x, y, 0), (2, x, y, 0)]
h.clear(54, 44, 63, 46)
# ---- the fallen giant
for y in range(76, 86):
    k = 'n' if y == 76 else 's' if y == 85 else 'm'
    for i in (0, 1): h.raws += [(1, 39 + i, y, K.STAMPS['fw_log_' + k]['layers'][1][0][i]), (2, 39 + i, y, 0)]
h.clear(39, 76, 40, 85)
# ---- giants: one at each end of the bridge to tie it to, one over the moss-stone, one the scroll is in, one that weeps
for n, x, y in (('pf_g_tree4p', 49, 37), ('pf_g_tree4p', 63, 37), ('pf_g_tree6', 70, 2), ('pf_g_tree2', 44, 7), ('pf_g_tree2', 79, 80), ('pf_g_tree4p', 15, 38), ('nt_stump_big', 42, 84)): h.put(n, x, y)
h.house('gl_shed', 70, 51)
# ---- the carter's wagon, the morning after
for x, y in ((4, 55), (11, 55)): h.tree('sp:silk0', x, y)
for n, x, y in (('pf_wagon', 7, 55), ('pf_p_web', 7, 54), ('pf_p_web1', 9, 56), ('gw_cocoons', 10, 54), ('wr_firering', 15, 54), ('hb_barrel2', 14, 55), ('pf_logbench', 16, 55),
# ---- the shrine corner: the curtain, the stone with the masked one on it, the three, the ring
                ('gw_drape1', 12, 3), ('pf_roadstone', 12, 7), ('pf_shrine', 19, 7), ('x_boulder_moss', 22, 11),
# ---- stones in the ford
                ('x_boulder_moss', 63, 6), ('x_boulder_moss', 65, 7), ('nt_reed1', 66, 12), ('nt_reed1', 61, 13), ('gw_drape1', 69, 6), ('gw_drape0', 77, 6), ('pf_glow', 68, 13), ('pf_glow', 73, 10), ('pf_glow', 76, 12),
# ---- the curtain over the way into the nest, and what hangs round it
                ('gw_drape0', 28, 36), ('gw_drape1', 30, 36), ('gw_drape0', 32, 36), ('pf_p_web1', 27, 35), ('pf_p_web1', 29, 35), ('pf_p_web1', 32, 35), ('pf_p_web', 28, 30), ('gw_cocoons', 27, 33), ('gw_cocoons', 35, 34), ('pf_wlamp', 34, 39),
# ---- the bridge
                ('pf_signpost', 54, 46), ('pf_p_web', 54, 42), ('pf_p_web1', 61, 42), ('pf_p_lantern', 52, 42) if 0 else ('pf_wlamp', 64, 45) if 0 else ('gw_spool', 48, 42),
# ---- Woodward's, and the spinner who works in his yard
                ('pf_logbench', 63, 50), ('hb_barrel2', 73, 50), ('nt_log', 67, 50), ('gw_spool', 64, 56), ('gw_rack', 68, 55), ('hb_washline', 73, 46),
# ---- the seam
                ('gw_drape1', 72, 78), ('gw_drape0', 74, 78), ('gw_drape1', 76, 78), ('x_boulder_moss', 74, 61),
# ---- the harvest: rows of trees with the cocoons slung between, racks in the shade of them
                ('gw_cocoons', 9, 76), ('gw_cocoons', 13, 76), ('gw_cocoons', 9, 79), ('gw_cocoons', 13, 79), ('gw_cocoons', 13, 83), ('gw_rack', 5, 84), ('gw_rack', 8, 86), ('gw_rack', 12, 87), ('gw_spool', 14, 85), ('hb_keg', 17, 81), ('pf_p_silk', 16, 85),
# ---- the shut road
                ('pf_signpost', 43, 102), ('nt_log', 60, 87), ('nt_reed1', 50, 91), ('nt_reed1', 62, 90), ('nt_reed1', 54, 96)): h.put(n, x, y)
for x, y in ((6, 76), (10, 76), (6, 79), (10, 79), (10, 83), (19, 83), (18, 88), (45, 91), (43, 93)): h.tree('sp:silk0', x, y)
for x in range(62, 66): h.tile('pf_stepstone%d' % (x % 2), (x, 11))
h.tile('pf_stepstone0', (62, 10)); h.tile('pf_stepstone1', (64, 10))
for x, y in ((13, 10), (14, 10), (15, 10), (13, 11), (15, 11), (13, 12), (14, 12), (15, 12)): h.tile('cv_fung0', (x, y))
for t, *at in ((4941, (76, 57), (78, 57)), (5651, (68, 10), (67, 10), (68, 9)), (5639, (74, 14), (75, 14), (75, 15)), (4941, (17, 47), (18, 47), (28, 45), (29, 45)), (4940, (38, 42), (39, 42), (40, 42)), (4941, (21, 55), (21, 56)), (4939, (68, 54), (69, 54), (70, 54)), ('nt_fern0', (77, 57), (77, 59), (78, 58), (25, 19), (22, 17), (23, 18), (37, 33), (26, 31), (56, 86), (45, 86), (71, 62), (76, 63))): h.tile(t, *at)
h.planks(12, 69, 13, 74, 'pier')
# ---- who lives here
for who, x, y, does, path, face, why in (
    ('ARIADOS', 54, 43, 'stands', (), 'right', 'keeps the Weft Bridge in repair; it was her mother who showed the guilds how'),
    ('SPINARAK', 63, 43, 'stands', (), 'left', 'learning the other end of the bridge'),
    ('JOLTIK', 57, 46, 'walks', ((61, 46),), 'right', 'three of them crossing in a line, holding on when it bounces'), ('JOLTIK', 56, 46, 'walks', ((60, 46),), 'right', 'the second'), ('JOLTIK', 55, 46, 'walks', ((59, 46),), 'right', 'the last, who is not sure about this'),
    ('GOGOAT', 6, 57, 'stands', (), 'down', "pulls the carter's wagon; it isn't going anywhere this morning and doesn't mind"), ('SPINARAK', 9, 57, 'stands', (), 'up', 'did the wagon last night. Very pleased with it'),
    ('FIDOUGH', 25, 19, 'grazes', (), 'right', 'plays at the mouth of Fernhole, where its mother is'),
   
    ('FIDOUGH', 22, 18, 'grazes', (), 'left', 'the other one'), ('COMBEE', 15, 8, 'flies', ((18, 9), (16, 7)), 'left', 'after the honey bun on the shrine stone'), ('MORELULL', 14, 13, 'sleeps', (), 'up', 'the same'),
    ('MASQUERAIN', 61, 31, 'flies', ((66, 34), (63, 37)), 'right', 'hunts over the plunge pool'), ('BUTTERFREE', 60, 49, 'flies', ((56, 56), (51, 64), (55, 58)), 'down', 'goes with the other one'),
    ('SKWOVET', 72, 61, 'walks', ((72, 65),), 'down', "carries too, and eats a little of it on the way"), ('CATERPIE', 76, 88, 'stands', (), 'up', 'come to watch the fight over the sap, from closer than is wise'),
    ('PHANTUMP', 62, 89, 'bolts', (), 'left', 'listens from behind the log and hopes nobody has seen it'), ('SURSKIT', 55, 90, 'swims', ((58, 90), (58, 93)), 'right', 'skates on the still pool'),
    ('SWADLOON', 14, 81, 'sleeps', (), 'down', 'hangs with the cocoons as well'), ('KRICKETOT', 50, 88, 'stands', (), 'left', 'choir'),
    ('HOOTHOOT', 35, 22, 'sleeps', (), 'left', 'up all night, and the lane to Briarwick is the quietest place it knows'), ('SEEDOT', 43, 13, 'stands', (), 'down', 'pretends to be something that fell off the tree'), ('SEEDOT', 42, 14, 'stands', (), 'right', 'pretends too, but keeps looking at the other one'),
    ('WURMPLE', 39, 93, 'walks', ((42, 93),), 'right', "crossing the road. It started this morning"), ('SEWADDLE', 26, 44, 'grazes', (), 'left', 'has wandered off from the nest and is having the time of its life'),
    ('SPIDOPS', 31, 75, 'stands', (), 'right', 'has a line across the grass here and would like you to try it'), ('VENOMOTH', 42, 79, 'flies', ((38, 80), (36, 75), (44, 74)), 'left', 'the oldest guest in the fallen giant'),
    ('MORELULL', 16, 12, 'sleeps', (), 'left', 'dances round the ring at night, so it sleeps by day'), ('MORELULL', 16, 10, 'sleeps', (), 'left', 'the same'),
    ('LEAFEON', 74, 12, 'sleeps', (), 'left', 'came to the moss-stone as something else and stayed in the sun'),
   
    ('BUTTERFREE', 58, 50, 'flies', ((54, 57), (49, 65), (52, 60)), 'down', 'goes up and down the ravine, where the light is'),
    ('SCYTHER', 67, 45, 'stands', (), 'up', 'cuts the high strands for the silk-picker, who tells it which'),
    ('SKWOVET', 72, 59, 'walks', ((72, 64),), 'down', "carries what it finds down to the Grotto and comes back for more"),
    ('LEDYBA', 75, 85, 'stands', (), 'right', 'come to watch the big ones fight over the sap'), ('LEDYBA', 75, 87, 'stands', (), 'right', 'the same'),
    ('VENONAT', 38, 74, 'stands', (), 'right', 'on the doorstep of the fallen giant'), ('VENONAT', 38, 86, 'sleeps', (), 'right', "the giant's full, so it sleeps outside"),
    ('LEAVANNY', 17, 79, 'stands', (), 'down', 'dresses the small ones while the weaver picks; between them nobody goes cold'), ('SWADLOON', 9, 82, 'sleeps', (), 'down', 'hangs with the cocoons until somebody notices'),
    ('KRICKETUNE', 47, 88, 'stands', (), 'right', 'takes choir practice by the still pool'), ('KRICKETOT', 50, 87, 'stands', (), 'left', 'choir'), ('KRICKETOT', 50, 89, 'stands', (), 'left', 'choir'), ('KRICKETOT', 49, 91, 'sleeps', (), 'left', 'choir, in theory'),
   ): h.life(who, x, y, does, path, face, why)
# ---- one wood, shoulder to shoulder; which leaf each tree has goes by where it stands
SORTS = {'#': ['sp:silk1', 'sp:silk1', 'sp:silk0', 'sp:silk1', 'sp:sh1'], 'l': ['sp:silk0', 'sp:silk0', 'sp:silk1', 'sp:silk0', 'sp:sh0'], 'e': ['sp:sh0', 'sp:sh1', 'sp:sh0', 'sp:silk0', 'sp:sh0'], '&': ['sp:lime', 'sp:olive', 'sp:lime', 'sp:lime', 'sp:olive']}
# ---- the wood: dark where nobody goes, lighter along the lanes, hardly any silk yet at the Lea's end and at Windfall Row's
leaf = Canvas(90, 110, '#'); B = lambda *p: leaf.area('l', *p)
B((22, -2), (60, -2), (61, 16), (50, 20), (42, 30), (22, 31), (6, 20), (5, 4), (13, -2)); B((68, -2), (80, 2), (92, 8), (92, 18), (80, 24), (66, 22), (66, 6))
B((-2, 44), (8, 43), (20, 38), (21, 29), (42, 28), (47, 38), (49, 52), (39, 56), (34, 66), (27, 60), (10, 64), (-2, 62)); B((60, 56), (66, 40), (80, 36), (92, 42), (92, 54), (84, 60), (83, 74), (92, 80), (92, 94), (76, 97), (64, 88), (67, 76), (66, 64))
B((34, 84), (50, 82), (68, 84), (71, 96), (61, 104), (49, 102), (47, 112), (35, 112), (32, 96)); B((-2, 76), (6, 72), (22, 72), (32, 84), (32, 94), (16, 98), (-2, 92))
leaf.area('e', (-2, 42), (5, 43), (9, 50), (10, 62), (6, 68), (-2, 67)); leaf.area('e', (30, 102), (52, 100), (54, 112), (28, 112))
# ---- where the light gets in: gold leaves along the rims of the ravine
leaf.area('&', (49, 27), (57, 24), (74, 24), (80, 29), (77, 37), (70, 43), (70, 60), (65, 67), (61, 77), (57, 85), (46, 87), (47, 78), (39, 74), (40, 63), (43, 54), (49, 48), (49, 40), (52, 33))
h.deepwood(*h.woods); h.woods = None
for i, t in enumerate(h.items):
    if t[1] in h.lattice: k = SORTS[leaf.g[min(max(t[5] + 1, 0), 109), min(max(t[4] + 1, 0), 89)]]; h.items[i] = (*t[:3], k[(t[4] // 3 * 2 + t[5] // 2) % 5], *t[4:])
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
