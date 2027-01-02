"""The Cinderglass Barrens (662).
ONE SENTENCE   It was a sea of sand, the fire came over it in one afternoon, and it set: black glass waves standing where they stood, all leaning the way the old wind blew.
THE BIG THING  The great wave.  It fills the north-west, and it curls over the legion's drill camp.  Behind it and in front of it the others come on in rows, long backs to the wind and steep sides to the
               south-east.  You walk in the troughs.  The war road was here first and it's dead straight; the wave in the middle came down on top of it, so the road goes in one side and comes out the other,
               with the tops of its two gate towers sticking out of the glass, and you have to walk round.
WHO            Anything that likes it warm, or eats what does.  Everybody who lives here lives in the lee of something.
SMALL PLACES   1. the camp under the great wave, with the Growlithe on parade      2. the last warm place: the one pool that never set, and the queue to lie in it
               3. the two ends of the buried road, and the Golett still on guard at each      4. the cutters' floor in the south-west, where the glass comes up in slabs
               5. the Durant's front door, and who's sitting outside it      6. the glass trees at the east end, where the Petrified Ashwood starts
0 the troughs, up to 5 the crests."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 130, 90
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); X = lambda *p: d.area('#', *p)
# ---- the troughs, cut out of the glass
R((58, -1), (72, -1), (73, 5), (71, 12), (73, 20), (74, 27), (70, 31.5), (62, 32.5), (54, 36), (50, 42), (47, 47), (40, 46), (34, 49), (31, 55), (30, 62), (25, 62), (22, 55), (23, 47), (27, 38), (33, 30), (41, 24), (52, 18), (59, 14), (62, 10), (60, 5))
R((70, 32), (74, 26), (80, 24), (86, 18), (92, 13), (98, 10), (98, 14), (94, 20), (91, 27), (90, 38), (86, 42), (81, 36), (86, 32), (82, 29))
R((57, 48), (60, 45.5), (64, 44.5), (69, 43), (72, 39), (76, 37), (81, 35), (86, 32), (91, 36), (96, 39), (110, 39.5), (131, 40), (131, 48.5), (122, 49), (112, 51), (102, 51), (92, 53), (84, 55), (78, 59), (75, 65), (75, 73), (78, 78), (76, 84), (75, 91), (53, 91), (56, 84), (59, 77), (55, 71.5), (46, 70.5), (36, 72), (27, 77), (22, 85), (19, 86), (16, 78), (15, 71), (19, 65), (26, 61), (37, 62), (45, 60), (52, 53))
R((89, 39), (91, 31), (95, 24.5), (101, 23), (110, 22), (118, 20), (131, 15), (131, 20), (125, 22), (118, 25), (113, 30), (110, 40))
R((112, 41), (119, 37), (124, 34), (131, 32), (131, 41))
R((74, 74), (83, 73), (87, 66), (93, 61), (101, 59), (112, 58), (121, 56), (124, 58), (120, 62), (111, 67), (102, 71), (91, 76), (82, 82), (75, 84))
# ---- the little ones, on their own in the troughs
X((101, 48), (103, 44), (108, 41), (114, 41), (119, 44), (120, 47), (115, 45.5), (110, 46), (105, 47), (102, 49.5)); d.g[45:47, 108:111] = '.'                                   # the door is in the steep side of this one
X((60, 62), (54, 59.5), (47, 62), (43, 66), (47, 66), (52, 63.5), (57, 63.5)); X((77, 47), (80, 43), (87, 41.5), (91, 43), (86, 44), (82, 46), (79, 49))
# ---- glass that ran along the ground and lay flat: '+'
F = lambda *p: d.area('+', *p, on='.')
F((43, 26), (51, 22), (59, 23), (61, 26), (60, 30), (54, 31), (47, 30)); F((23, 72), (29, 67), (40, 66.5), (43, 69), (38, 71), (29, 75), (23, 80), (20, 78)); F((90, 66), (95, 61), (101, 62), (109, 60), (106, 64), (101, 68), (93, 72), (87, 71))
F((103, 21), (108, 21), (107, 26), (110, 30), (109, 34), (104, 36), (98, 35), (99, 31), (103, 28)); F((78, 62), (83, 57), (88, 56), (84, 60), (80, 66), (76, 69)); F((61, 17), (74, 14), (74, 18), (66, 19), (60, 22)); F((60, 62), (68, 59), (76, 60), (76, 63), (68, 62), (61, 65))
d.area('.', (27, 70), (37, 70), (37, 73), (34, 73), (34, 78), (27, 78), on='+')                                                                                             # the cut: the only square corners on the Barrens
for x, y in ((28, 71), (32, 70), (28, 75), (32, 74)): d.g[y:y + 2, x:x + 2] = '+'                                                                                            # and the slabs lifted out of it
# ---- the pool that never set
d.area('~', (49, 26), (53, 24), (58, 25), (59, 27), (57, 29), (54, 30), (49, 29), (47, 28))
# ---- the war road, dead straight, and what people walk now that it's shut
d.run('_', 6, (66, -3), (66, 93), on='.')
T = lambda w, *p: d.run('=', w, *p, on='.+')
T(3, (69, 48), (73, 47), (75, 43), (79, 40), (84, 37), (88, 35), (88, 31), (82, 28), (74, 29.5), (69, 29)); T(3, (74, 47), (75, 51), (84, 50), (97, 48.5), (108, 49), (119, 48.5), (124, 45), (132, 44)); T(3, (63, 31.5), (56, 34), (50, 36), (44, 37), (39, 40)); T(2, (62, 68), (50, 68), (42, 65), (33, 64), (26, 67))
# ---- what grows on it: red where it's sheltered, ash where it isn't
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (45, 21), (52, 18), (59, 14), (62, 11), (62, 17), (54, 21), (49, 22), (42, 26), (36, 31), (34, 30)); G('a', (71, -1), (74, -1), (73, 14), (70, 13), (69, 6)); G('a', (70, 20), (75, 19), (76, 25), (71, 27)); G('r', (89, 15), (99, 9), (99, 15), (93, 22), (91, 29), (86, 26), (85, 21)); G('a', (52, 37), (59, 34), (55, 39), (50, 45), (46, 47), (47, 41))
G('r', (52, 54), (59, 47), (61, 48), (59, 52), (62, 56), (57, 58), (50, 59), (47, 60)); G('a', (83, 52), (100, 50), (101, 52), (90, 55), (82, 57)); G('a', (92, 38), (100, 40), (103, 42), (99, 45), (94, 45), (91, 41))
G('r', (89, 63), (95, 59), (108, 58), (106, 60), (98, 61), (88, 67)); G('a', (92, 74), (104, 69), (113, 64), (123, 58), (122, 63), (110, 69), (94, 77), (84, 82)); G('r', (113, 57), (122, 55), (119, 60), (113, 60))
G('a', (15, 73), (19, 74), (19, 80), (23, 82), (20, 87), (16, 81)); G('r', (28, 77), (37, 71), (46, 70), (56, 71), (56, 73), (42, 73)); G('r', (18, 65), (25, 61), (30, 60), (29, 64), (22, 68), (16, 71)); G('a', (59, 77), (62, 80), (62, 86), (60, 91), (52, 91)); G('r', (72, 71), (77, 70), (83, 74), (80, 78), (73, 76)); G('a', (72, 82), (80, 81), (76, 91), (70, 91))
G('a', (92, 28), (100, 23), (102, 23), (100, 29), (95, 32), (92, 37), (89, 36)); G('r', (113, 22), (123, 18), (131, 15), (128, 19), (116, 25), (112, 28)); G('a', (21, 48), (25, 42), (25, 50), (28, 57), (29, 63), (24, 62)); G('r', (29, 50), (33, 45), (40, 43), (47, 45), (44, 48), (34, 50), (31, 56), (28, 53))
G('a', (117, 38), (124, 34), (131, 32), (131, 36), (122, 39), (118, 41)); G('a', (71, 54), (78, 53), (76, 60), (71, 58)); G('a', (102, 36), (109, 35), (112, 38), (110, 41), (102, 40))
d.g[30, 71] = '.'; d.g[73, 32:35] = '.'
COVER = d.text()
KEY = dict(r='tg_red', a='tg_ash')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(W, H, 61, rock('night'), "0-89| 0", COVER, KEY, water=('auto', 'Magma', 'pf'), roads=[('street', 'iron'), ('patch', 'E_floorpatch_'), ('patch', 'gd_floor_')], steps='night', shade='n', ground=G4)
g = h.c != '#'; h.wild[:] = False; h.ht[~g] = 1
def wave(foot, *backs):
    """one wave: the line its steep side comes down on, then the lines up its back, each its own.  Both by hand"""
    for n, b in enumerate(backs, 2):
        m = Canvas(W, H, '.').area('#', *b, *foot[::-1]); h.ht[m & ~g] = np.maximum(h.ht[m & ~g], n)
wave([(34, -3), (28, 6), (20, 14), (12, 22), (4, 30), (-3, 36)], [(18, -3), (13, 4), (4, 12), (-3, 17)], [(24, -3), (18, 5), (8, 14), (-3, 24)], [(29, -3), (23, 6), (13, 16), (3, 25), (-3, 30)])            # behind the great one
wave([(61, 5), (62, 10), (59, 14), (52, 19), (41, 25), (33, 31), (27, 38), (24, 47), (24, 56), (31, 63)],                                                                                    # the great one
     [(63, 2), (50, 2), (38, 6), (26, 14), (15, 25), (8, 37), (5, 47), (7, 56), (16, 62)], [(61, 5), (50, 6), (40, 10), (29, 18), (19, 28), (12, 39), (9, 48), (12, 57), (20, 62)],
     [(59, 8), (50, 10), (41, 14), (31, 21), (22, 31), (16, 41), (14, 49), (16, 56), (23, 61)], [(56, 11), (49, 13), (41, 17), (33, 23), (25, 32), (20, 42), (18, 50), (20, 56), (25, 60)], [(52, 15), (42, 20), (34, 26), (27, 34), (23, 43), (21, 50)])
wave([(31, 62), (46, 62), (52, 54), (57, 48), (60, 45), (64, 45), (69, 43), (72, 39), (76, 37), (81, 35), (87, 32)], [(35, 62), (35, 56), (38, 51), (46, 48.5), (50, 43), (57, 36), (65, 34), (73, 33), (80, 31)],       # the one that came down on the road
     [(39, 62), (39, 57), (43, 53), (50, 49), (53, 44), (58, 38), (65, 36), (73, 34)], [(44, 60), (45, 56), (51, 51), (55, 45), (62, 38.5), (70, 36.5)], [(50, 55), (57, 45), (61, 41), (67, 39.5)])
wave([(75, 27), (80, 24), (86, 18), (92, 13), (100, 9), (112, 4), (122, -3)], [(75, 10), (79, 3), (86, -3)], [(77, 15), (82, 8), (91, 2), (100, -3)], [(78, 19), (84, 12), (93, 6), (104, 0)], [(82, 18), (88, 12), (97, 7)])
wave([(90, 38), (92, 31), (95, 24), (101, 22), (110, 21), (118, 19), (131, 14)], [(92, 24), (97, 17), (106, 12), (118, 8), (131, 3)], [(92, 29), (96, 21), (104, 16), (116, 12), (131, 7)], [(96, 22), (104, 18), (116, 15), (131, 10)])
wave([(112, 41), (119, 37), (124, 34), (131, 32)], [(114, 33), (119, 28), (125, 25), (131, 23)], [(116, 34), (121, 30.5), (126, 27.5), (131, 26)], [(119, 34), (125, 30), (131, 28.5)])
wave([(83, 73), (87, 65), (93, 60), (101, 58), (112, 57), (120, 55), (125, 57), (133, 52)], [(78, 72), (78, 63), (83, 58), (92, 55), (103, 53), (112, 53), (122, 51), (133, 51)], [(81, 71), (82, 64), (87, 59), (94, 57), (103, 55), (112, 55), (118, 53.5)], [(84, 66), (89, 61), (95, 58)])
wave([(108, 93), (117, 86), (124, 80), (133, 73)], [(82, 93), (86, 86), (94, 79), (105, 73), (115, 68), (124, 61), (133, 57)], [(89, 93), (92, 87), (100, 81), (109, 77), (119, 70), (133, 61)], [(97, 93), (100, 88), (107, 83), (115, 77), (124, 71), (133, 65)], [(104, 92), (112, 85), (121, 77), (133, 69)])
wave([(-3, 93), (21, 93), (17, 84), (14, 77), (15, 70), (20, 64)], [(-3, 63), (5, 65), (12, 66)], [(-3, 68), (5, 69), (11, 70)], [(-3, 74), (4, 74), (9, 76)], [(-3, 80), (3, 79), (8, 81), (11, 88)])
wave([(52, 93), (56, 84), (59, 77), (55, 72)], [(30, 93), (30, 86), (34, 79), (42, 75), (52, 74)], [(36, 93), (36, 86), (41, 80), (51, 77)], [(43, 93), (43, 87), (48, 81), (54, 79)], [(47, 92), (51, 84), (55, 80)])
wave([(102, 49), (105, 47), (110, 46), (115, 46), (120, 47)], [(104, 46), (108, 43), (114, 43), (117, 45)]); wave([(43, 66), (47, 66), (52, 63.5), (57, 63.5), (60, 62)], [(46, 64.5), (54, 61), (59, 62)]); wave([(79, 49), (82, 46), (86, 44), (91, 43)], [(79, 47), (82, 44), (87, 42.5)])
h.ridges = True
def shelf(n, *p): m = Canvas(W, H, '.').area('#', *p); h.ht[m] = np.minimum(h.ht[m], n)
h.settle(); shelf(2, (36, 22), (44, 19), (46, 22), (38, 27)); shelf(2, (21, 40), (25, 39), (24, 46), (21, 47)); h.settle()
def glaze():
    """black glass wherever the ground isn't sand; the outermost line keeps the sand showing outside it"""
    up = h.ht > 0; s = shapes(up); r = h.roles(); G = [K.P1('gd_g%d' % i) for i in (0, 2, 3, 0, 1, 3, 2)]
    for y, x in np.argwhere(up):
        x, y = int(x), int(y)
        if h.ht[y, x] == 1 and (x, y) in r: h.raws += [(0, x, y, G4[y % 2][x % 2]), (1, x, y, 0 if r[(x, y)] in ('nw', 'ne') else K.P1('gd_floor_%02d' % s[y, x])), (2, x, y, h.F['grass'][r[(x, y)]])]
        else: h.raws.append((0, x, y, G[(x * 3 + y * 5) % 7]))
glaze()
h.put('pf_minemouth', 104, 20); h.raws += [(1, 105, 22, 22778), (2, 105, 22, 0)]
# ---- the gate towers of the war road.  The wave came down on them and set: two square towers in Ashkaar's tan stone, open at the top the way the legion builds them, and the one has glass in it to the brim.  The west one
# is under to the coping; the east one stood nearer the front of it and still has a bit of wall (Marl: real ones, for the two with blue caps a script painted)
def sunk(x, y, rows):
    for j, q in enumerate(rows):
        for i in range(3):
            t = max(l[q][i] for l in K.STAMPS['stt_tower_sq']['layers'])
            if t: h.raws += [(0, x + i, y + j, K.P1('gd_g%d' % (0, 2, 3, 1)[(i + j * 3) % 4])), (1, x + i, y + j, t), (2, x + i, y + j, 0)]
            elif i < 3: h.raws += [(0, x + i, y + j, K.P1('gd_g%d' % (0, 2, 3, 1)[(i + j * 3) % 4])), (1, x + i, y + j, 0), (2, x + i, y + j, 505)]
sunk(59, 38, (0, 1, 2)); sunk(70, 34, (0, 1, 2, 3)); h.put('stt_rubble', 73, 38)
for n, x, y in (('wr_ban_ash_t', 69, 29), ('wr_ban_ash_t', 62, 45), ('pf_barricade', 63, 45), ('pf_barricade', 67, 45), ('pf_barricade', 64, 32),      # the road, shut at both ends
                ('pf_signpost', 61, 45), ('wr_picket', 70, 44), ('wr_picket', 89, 30), ('wr_picket', 73, 51),
                # the camp: its back to the great wave
                ('wr_wartent', 37, 30), ('wr_tent_r', 43, 28), ('wr_tent_w', 41, 38), ('wr_rack', 35, 31), ('wr_rack', 36, 32), ('wr_supply', 47, 30), ('hb_boxes2', 45, 31), ('wr_ban_ash', 49, 32), ('wr_ban_ash', 49, 37),
                ('wr_firering', 34, 41), ('pf_logbench', 32, 43), ('hb_barrel2', 31, 40), ('wr_sacks', 40, 40), ('wr_sacks', 40, 39),
                ('S_rock0', 25, 47), ('cv_cart', 28, 48), ('cv_tools', 27, 47), ('S_rubble1', 27, 49),                               # the prospector's pitch
                # the last warm place
                ('fw_smoke_a', 50, 23), ('fw_smoke_a', 55, 21), ('fw_smoke_a', 58, 22), ('gd_crack0', 46, 27), ('gd_crack1', 47, 26), ('gd_crack1', 60, 27), ('gd_crack0', 51, 24), ('gd_crack0', 57, 23), ('gd_crack1', 45, 28), ('gd_shard2', 45, 25), ('x_boulder_violet', 44, 24),
                # the tube
                ('cr_clear_c', 102, 26), ('cr_clear_e', 101, 24), ('cr_orange_c', 103, 25), ('gd_shard0', 100, 25), ('x_boulder_violet', 109, 22), ('gd_crack1', 105, 25), ('gd_crack0', 105, 28), ('gd_crack1', 106, 30), ('gd_crack0', 104, 32), ('gd_crack1', 103, 34),
                # the cutters' floor
                ('wr_glasssled', 38, 64), ('wr_glasssled', 30, 65), ('cv_cart', 30, 72), ('hb_crates4', 41, 68), ('cv_tools', 31, 74), ('gd_shard2', 36, 72), ('wr_tent_bone', 20, 72), ('wr_firering', 24, 73), ('hb_barrel2', 19, 73), ('mn_shards', 34, 71), ('mn_shards', 30, 76),
                ('cr_teal_c', 20, 85), ('cr_clear_c', 22, 84), ('gd_shard2', 21, 85), ('cr_grey_c', 19, 84),
                ('hb_boxes', 58, 71), ('cv_tools', 58, 73), ('pf_signpost', 61, 82),
                # the Durant's door
                ('cv_hole', 113, 63), ('S_rubble1', 112, 62), ('S_rubble0', 114, 64), ('S_rubble1', 111, 63), ('wr_bones0', 118, 60), ('wr_bones1', 119, 59), ('gd_shard2', 100, 60), ('gd_shard0', 92, 68), ('mn_shards', 97, 66), ('mn_shards', 100, 64),
                # the glass trees, where the Ashwood starts
                ('gd_shard2', 125, 40), ('wr_glasssled', 80, 38), ('wr_treb_broken', 55, 4),
                # stones that came off the faces
                ('x_boulder_violet', 88, 21), ('x_boulder_violet', 90, 65), ('x_boulder_violet', 26, 43), ('x_boulder_violet', 53, 64), ('x_boulder_violet', 71, 41), ('S_rock0', 73, 42), ('x_boulder_violet', 117, 38), ('S_rock1', 119, 39), ('x_boulder_violet', 18, 70),
                # what the points of the waves broke into
                ('gd_shard0', 77, 37), ('gd_shard2', 74, 38), ('gd_shard1', 76, 36), ('gd_shard0', 85, 31), ('gd_spire', 62, 8), ('gd_shard1', 61, 11), ('gd_shard0', 112, 39), ('gd_spire', 84, 71), ('gd_shard1', 83, 73), ('gd_shard0', 31, 62), ('gd_spire', 75, 25), ('gd_shard1', 90, 36), ('gd_shard0', 60, 76)): h.put(n, x, y)
for n, x, y in (('x_tree_glass', 126, 37), ('x_pine_glass', 124, 38), ('x_tree_glass', 122, 40), ('x_pine_glass', 129, 39), ('x_pine_glass', 119, 42), ('x_pine_glass', 128, 47), ('x_pine_glass', 124, 47), ('x_pine_glass', 121, 45), ('x_tree_glass', 108, 39), ('x_pine_glass', 128, 35), ('x_tree_glass', 94, 14), ('x_pine_glass', 128, 17), ('x_tree_glass', 119, 59)): h.tree(n, x, y)
L = h.life
L('GROWLITHE', 31, 38, face='up', why='on parade: first in the row, and doing it properly')
L('GROWLITHE', 33, 38, face='up', why='on parade')
L('GROWLITHE', 35, 38, face='left', why="on parade, watching the lizards on the ledge")
L('GROWLITHE', 37, 38, 'sleeps', why='on parade, asleep')
L('SALANDIT', 22, 41, face='right', why="the lizard the prospector's Klawf glares at: warm on the glass ledge, just out of reach")
L('CAMERUPT', 57, 31, 'sleeps', why='has the good place by the pool, and has had it all day')
L('NUMEL', 60, 24, face='left', why='next for the pool')
L('NUMEL', 61, 26, face='left', why='next after that')
L('GOLETT', 65, 31, face='up', why='on guard at the end of the road.  The relief should have come up it a long time ago')
L('GOLETT', 65, 47, face='down', why='on guard at the other end, for the same relief')
L('MANDIBUZZ', 58, 5, 'flies', [(66, 10), (72, 24), (66, 35), (58, 22)], why='lives in the wrecked trebuchet, and goes round the tower tops to see what has come up the road')
L('COALOSSAL', 97, 26, 'sleeps', why='came down the tube when it was a river of fire and lay down when it stopped')
L('CARKOL', 36, 68, 'walks', [(36, 66), (33, 67), (31, 69), (31, 70)], why='takes the cut slabs from the floor to the sled')
L('CARKOL', 30, 74, face='left', why='works the bottom of the cut: leans on the glass till it cracks')
L('MUDSDALE', 84, 39, face='right', why='pulls the glass up to Glasswake, which buys every shard.  It knows the way round and does not wait to be told')
L('SABLEYE', 21, 83, face='up', why="has been taking the best shards off the cutters' floor and keeping them in the corner")
L('DURANT', 101, 66, 'walks', [(105, 66), (108, 64), (112, 64)], face='right', why='carries glass home, a piece at a time')
L('DURANT', 107, 63, 'walks', [(111, 64), (107, 64), (102, 64)], face='left', why='on its way back for more')
L('HEATMOR', 115, 62, face='left', why="sits by the Durant's front door, licking its lips.  It has all afternoon")
L('VIBRAVA', 96, 13, 'flies', [(108, 17), (118, 30), (104, 34), (92, 22)], why='hunting over the grass, trough after trough')
L('DRUDDIGON', 123, 28, face='down', why='spreads her wings on the black glass to get warm before she flies')
L('TURTONATOR', 91, 17, 'sleeps', why='has the closed end of the trough to itself')
L('SIZZLIPEDE', 106, 50, 'bolts', face='up', why='out of the grotto for the first time')
L('SANDACONDA', 73, 78, 'sleeps', why='coiled up in the sand off the road, where it takes the heat all night')
L('HOUNDOOM', 31, 35, face='right', why="the drill captain's, sitting at his heel")
L('SLUGMA', 47, 25, 'walks', [(45, 27), (46, 30)], why='round the pool and back, because if it stops it sets')
L('MAGCARGO', 51, 31, face='down', why='sits by the shell on the edge of the pool as if it were hers')
L('VIBRAVA', 99, 12, 'flies', [(110, 18), (119, 32), (103, 36), (90, 24)], why='the other one hunting over the grass, half a trough behind')
L('SALANDIT', 21, 43, 'sleeps', why='the other lizard, asleep in the sun')
L('SIZZLIPEDE', 111, 49, 'bolts', face='left', why='out of the grotto too, and lost')
L('DURANT', 97, 69, face='left', why='cutting a piece off the edge of the sheet')
L('TRAPINCH', 76, 81, face='down', why='at the bottom of its pit, waiting')
L('SILICOBRA', 75, 77, 'sleeps', why='coiled up like the big one, as near as it can manage')
L('SILICOBRA', 71, 80, face='left', why="can't get comfortable")
L('CHARCADET', 69, 49, face='down', why='stands the way the Golett stands.  Nobody has asked it to')
L('HOUNDOUR', 58, 50, face='down', why='has the top of the red grass, and is waiting for the other one to move')
L('HOUNDOUR', 53, 57, face='up', why='has the bottom of it')
L('SANDSHREW', 55, 54, 'sleeps', why='rolled up in the middle of the grass until both of them go home')
L('PYROAR_female', 120, 22, 'sleeps', why='lies up in the long red grass, which is exactly her colour')
L('LITLEO', 118, 23, face='right', why='is creeping up on her tail')
L('LITLEO', 123, 20, 'grazes', why='has gone after a Vibrava that is forty feet up')
L('HERACROSS', 123, 42, face='up', why='has been licking the glass tree for an hour, waiting for it to taste of something')

