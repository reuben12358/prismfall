"""The Icefall Locks (581).

ONE SENTENCE   There are two staircases side by side in a gorge, one the river made and one people made, and this winter they've both stopped.
THE BIG THING  The flight: four locks in a dead straight line down the middle, stone sides and timber leaves, with the river falling about beside it any way it likes.  Round both, the gorge: every
               drop goes straight across where the men and the water come down, and then runs away down the side of the valley, so that by the bottom there are twelve lines of rock over your head.
WHO            Lock-keepers with nothing to do.  Barge people who are staying where they stopped until April.  Zenith's linesmen, at Lattice No. 4, and every small electric thing for miles,
               asleep up against it because it's the only warm place.  What skates, skates.
SMALL PLACES   1. the houseboat, washing and all, in the second lock  2. the rink on the long pound, under the island where the pound-keeper lives; the puck is a Spheal  3. the gate with a
               Camerupt leaned on it, so that one of them at least can be opened  4. the jam at the bottom: everything that was going to Ebbmouth by water, being put on sledges, which is why
               there's a Haul  5. the top, where the ice stops and there's grass.  You can see the line.  6. the melted ring in the river beside the Lattice, which nobody can account for
WHAT'S BUILT HERE  The company built the locks, and each keeper built his own house, so there are three and they've nothing to say to each other: a log one on a stone foot, with its back in the hill; a round-shouldered one
               on the island that lets the wind over it, because there's nothing else out there to stop it; and a cottage at the bottom with the toll window.  The building nobody else has is the one that floats: a
               slate-roofed shed on a barge, with a stove in it and a dog.  The locks are timber on dressed stone, and the beams are whole trees.
12 the top, 9 the Lattice, 6 the long pound, 3 the short one, 0 the road to Brassfall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 120, '#'); R = lambda *p: d.area('.', *p); W = lambda *p: d.area('#', *p); I = lambda *p: d.area('~', *p); O = lambda *p: d.area('%', *p, on='~'); G = lambda *p: d.area('"', *p, on='.')
# ---- the top: the head of the flight, the lift's top station in the corner, the border at the other end
R((9, 11), (16, 9), (22, 7), (36, 7), (38, 20), (37, 30), (20, 30), (17, 27), (10, 27), (8, 22)); W((18, 8), (22, 6), (23, 12), (21, 14), (18, 13)); W((18, 25), (22, 26), (21, 31), (16, 29))
R((46, 12), (53, 13), (58, 8), (67, 9), (68, 13), (73, 14), (73, 21), (66, 22), (63, 28), (62, 34), (52, 33), (48, 26), (46, 22)); W((47, 26), (50, 25), (53, 29), (52, 33), (48, 31))
d.area('&', (64, -1), (73, -1), (73, 14), (68, 13), (67, 9), (63, 8), (62, 3)); d.area('&', (73, 21), (66, 22), (64, 26), (66, 30), (68, 33), (69, 38), (69, 46), (70, 53), (73, 53)); d.area('`', (65, 9), (73, 10), (73, 24), (69, 24), (66, 22), (67, 17), (64, 13), on='.')
# ---- the second step: the Lattice on its side of the river, the keeper on his
R((17, 32), (37, 32), (37, 58), (20, 60), (14, 59), (12, 52), (13, 47), (13, 40), (15, 36)); R((43, 32), (52, 35), (62, 38), (66, 42), (65, 50), (60, 55), (52, 58), (43, 57)); W((48, 32), (54, 36), (55, 39), (52, 40), (47, 37)); W((56, 52), (62, 51), (62, 57), (52, 59), (52, 56))
# ---- the third: the long pound, and its island
R((13, 61), (24, 58), (37, 58), (37, 82), (20, 84), (15, 80), (14, 70)); R((44, 59), (52, 60), (60, 65), (63, 74), (63, 84), (55, 87), (42, 84)); W((13, 66), (17, 67), (18, 72), (15, 75), (13, 74))
# ---- the fourth
R((18, 86), (24, 84), (37, 84), (37, 95), (17, 95)); R((40, 85), (56, 87), (60, 91), (58, 97), (46, 97))
# ---- the bottom, and the way to Brassfall
R((-1, 98), (6, 97), (26, 97), (46, 98), (50, 104), (46, 110), (30, 113), (22, 108), (15, 111), (8, 111), (4, 107), (-1, 106))
# ---- the river: it does as it likes, and where it comes off a step it stays open
I((38, -1), (49, -1), (48, 6), (47, 14), (48, 22), (47, 30), (39, 30), (38, 22), (39, 14), (37, 6))
I((39, 32), (47, 32), (47, 36), (43, 41), (43, 52), (45, 56), (37, 56), (36, 48), (37, 40))
I((37, 58), (45, 58), (50, 62), (57, 65), (58, 73), (54, 78), (53, 82), (41, 82), (37, 79), (36, 68)); I((41, 41), (45, 43), (45, 47), (41, 47)); R((43, 63), (49, 63), (52, 67), (50, 73), (45, 74), (42, 70))
I((41, 84), (53, 84), (51, 87), (46, 89), (45, 92), (44, 95), (36, 95), (37, 89))
I((36, 97), (44, 97), (45, 104), (42, 110), (43, 121), (32, 121), (31, 112), (27, 109), (27, 103), (35, 102))
# ---- the flight: it does as it's told
d.g[8:13, 23:33] = '~'; d.g[9:12, 33:41] = '~'; d.g[13:29, 28:33] = '~'; d.g[32:55, 28:33] = '~'; d.g[58:81, 28:33] = '~'; d.g[84:94, 28:33] = '~'; d.g[97:106, 28:33] = '~'
# ---- the road: down one side, over, down the other
d.run('_', 3, (74, 17), (62, 17), (47, 17), off='~'); d.run('_', 3, (27, 17), (20, 18), (14, 18), off='~'); d.run('_', 3, (58, 18), (58, 23), (56, 28), (56, 33), off='~')
d.run('_', 3, (56, 36), (61, 38), (63, 42), (62, 48), (56, 50), (43, 49), off='~'); d.run('_', 2, (35, 48), (35, 55), off='~'); d.run('_', 3, (26, 54), (21, 55), (16, 57), off='~'); d.run('_', 2, (24, 53), (24, 50), (21, 47), (22, 41), (24, 35), off='~'); d.run('_', 2, (22, 47), (17, 46), off='~')
d.run('_', 3, (16, 61), (18, 65), (22, 69), (27, 70), off='~'); d.run('_', 3, (43, 70), (50, 70), off='~'); d.run('_', 3, (56, 70), (58, 76), (57, 80), (57, 84), off='~')
d.run('_', 3, (57, 87), (53, 90), (45, 90), off='~'); d.run('_', 2, (35, 89), (35, 94), off='~'); d.run('_', 3, (26, 93), (23, 93), off='~'); d.run('_', 3, (23, 97), (22, 102), (14, 103), (-3, 103), off='~')
# ---- grass, in the corners the wind leaves alone
G((16, 21), (22, 20), (27, 22), (27, 29), (24, 29), (21, 25)); G((34, 20), (38, 21), (38, 28), (34, 28)); G((48, 20), (54, 21), (55, 25), (52, 27), (47, 24)); G((60, 19), (63.6, 19), (63, 23), (61, 27))
G((13, 48), (19, 48), (20, 52), (14, 55), (12, 53)); G((33, 34), (38, 33), (37, 42), (34, 44)); G((44, 51), (53, 52), (51, 57), (45, 57)); G((26, 38), (28, 36), (28, 47), (24, 44), (25, 41)); G((56, 38), (60, 40), (61, 46), (61, 40))
G((20, 73), (25, 74), (27, 78), (27, 81), (19, 82), (16, 78)); G((46, 59), (54, 61), (59, 65), (61, 72), (58, 69), (52, 63)); G((58, 74), (63, 74), (63, 84), (58, 84)); G((34, 60), (37, 60), (37, 66), (34, 66)); G((34, 74), (38, 78), (38, 81), (34, 81))
G((18, 87), (24, 85), (27, 85), (27, 90), (18, 92)); G((49, 92), (58, 89), (58, 95), (50, 96)); G((1, 105), (8, 105), (17, 106), (20, 109), (13, 110), (7, 110), (2, 107)); G((45, 98), (49, 101), (49, 105), (46, 109), (44, 106))
COVER = d.text(); KEY = {}
h = Sketch(72, 120, 52, rock('ice'), "0-119| 0", COVER, KEY, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], wood2={'&': ['tr_oak2']}, water=('auto', 'Frozen Pond', 'pf'), pond=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
h.ridges = True
# ---- the gorge.  Four drops, three lines each: straight across where the men and the river come down, and away down the sides of the valley after that, till there are twelve lines of it over the
#      road to Brassfall on the one hand, and on the other they run off the map still going
def over(n, *pts): h.raise_(n, Canvas(72, 120, '.').area('#', *pts))
over(12, (-1, -1), (73, -1), (73, 88), (72, 80), (72, 70), (70, 62), (68, 52), (67, 42), (63, 37), (60, 36), (54, 36), (51, 34), (48, 32), (20, 32), (14, 31), (11, 34), (9, 41), (10, 50), (8, 58), (9, 68), (6, 76), (7, 84), (-1, 85))
over(9, (-1, -1), (73, -1), (73, 121), (71, 121), (70, 108), (67, 98), (65, 90), (65, 80), (64, 72), (65, 66), (62, 61), (54, 61), (50, 59), (46, 58), (26, 58), (22, 59), (19, 61), (13, 61), (12, 66), (13, 72), (10, 78), (11, 85), (8, 89), (-1, 89))
over(6, (-1, -1), (73, -1), (73, 121), (62, 121), (62, 111), (60, 98), (61, 91), (59, 87), (54, 87), (53, 84), (24, 84), (19, 86), (16, 89), (14, 92), (-1, 93))
over(3, (-1, -1), (73, -1), (73, 121), (57, 121), (58, 113), (55, 105), (51, 100), (46, 97), (14, 97), (8, 97), (5, 98), (3, 99), (-1, 99))
h.settle()
for a, b in ((29, 31), (55, 57), (81, 83), (94, 96)): h.wet[a:b + 1] = False                                   # no water on the faces: what hangs there is ice
h.flight(55, 33, 3, 3, 'ice'); h.flight(15, 58, 3, 3, 'ice'); h.flight(56, 84, 3, 3, 'ice'); h.flight(22, 94, 3, 3, 'ice')
# ---- ice on the drops
FALL = lambda *t: [h.put('fw_fall', x, y) for x, y in t]
FALL((39, 28), (43, 28), (37, 54), (41, 54), (41, 80), (45, 80), (49, 80), (36, 93), (40, 93))
# ---- open water: under the falls, where it never gets the chance to freeze; round the relay, where it has no business being; and in front of the Camerupt
LEAD, DEEP = RC.vauto('rejuvenation', 'KristilineWatersFrozen', 0), RC.vauto('reborn', 'Still water snow', 0)
def thaw(*pts):
    m = Canvas(72, 120, '.').area('#', *pts); s = shapes(m)
    for y, x in np.argwhere(m): h.raws.extend([(0, x, y, h.water if s[y, x] else DEEP), (1, x, y, LEAD + s[y, x] if s[y, x] else 0), (2, x, y, 0)])
thaw((39, 32), (47, 32), (47, 35), (44, 38), (40, 37), (39, 35)); thaw((37, 58), (45, 58), (47, 61), (43, 63), (38, 61)); thaw((41, 84), (53, 84), (51, 87), (45, 88), (42, 87)); thaw((36, 97), (44, 97), (44, 102), (42, 106), (41, 109), (42, 113), (40, 116), (41, 121), (35, 121), (36, 117), (34, 113), (35, 109), (37, 105))
thaw((38, 42), (42, 41), (45, 43), (45, 47), (40, 47), (37, 46)); thaw((28, 58), (33, 58), (33, 60), (28, 60))
# ---- the locks.  Dressed stone each side, two leaves of timber between, a board along the top to cross by, and the paddles
SEAL = 505
def put(z, x, y, t): h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
def lock(top):
    """the lip of a lock's fall is row `top`; the leaves hang in the two rows under it"""
    for x in range(26, 35):
        put(0, x, top, 10395); put(1, x, top, 'qy_lipm%d' % (x % 2)); put(2, x, top, 0); h.clear(x, top, x, top + 2)
        for y in (top + 1, top + 2): put(0, x, y, 10395); put(1, x, y, 'qy_f%dm%d' % (y - top, (x + y) % 2)); put(2, x, y, 0)
    for x in range(28, 33):
        put(1, x, top, 4272 + (0 if x == 28 else 2 if x == 32 else 1)); put(2, x, top, 'bw_h'); put(1, x, top + 1, 4281); put(1, x, top + 2, 4289)
        for y in (top + 1, top + 2): put(2, x, y, SEAL)
        put(1, x, top - 1, 'bw_h'); put(2, x, top - 1, 0)
    h.put('df_sluice', 27, top - 2); h.put('df_sluice', 33, top - 2)
lock(29); lock(55); lock(81); lock(94)
for y in [*range(13, 29), *range(32, 54), *range(58, 80), *range(84, 93), *range(97, 102)]: put(1, 27, y, 'qy_E0'); put(1, 33, y, 'qy_W0')
def deck(t, cells):
    h.singles = [s for s in h.singles if (s[1], s[2]) not in set(cells)]
    for x, y in cells: h.raws += [(1, x, y, K.P1(t)), (2, x, y, 0)] + ([(0, x, y, h.water)] if d.g[y, x] == '~' else []); h.clear(x, y, x, y)
def bridge(x0, x1, y):
    for x in range(x0, x1 + 1): deck('fw_bridge_n%d' % (x % 2), [(x, y)]); deck('fw_bridge_m%d' % (x % 3 == 0), [(x, y + 1)]); deck('fw_bridge_s%d' % (x % 2), [(x, y + 2)])
bridge(38, 48, 16); bridge(36, 43, 48); bridge(37, 45, 89)
deck('lm_grate', [(x, y) for x in range(27, 34) for y in (16, 17, 18, 69, 70, 71)]); h.raws += [(0, x, y, K.P1('lm_grate')) for x in range(27, 34) for y in (16, 17, 18, 69, 70, 71)]
deck('bw_h', [(x, y) for x in [*range(36, 43), *range(51, 58)] for y in (69, 70, 71)])
# ---- what was here before the drawing was: the lift's top station, and Lattice No. 4
h.lay(581, 48, 40, 60, 47, skip={4852, 4853, 4854}); h.lay(581, 9, 11, 17, 19, only=['lm_pylon', 'lm_lift', 'pf_signpost'])
# ---- things, and why
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
def barge(x, y, n):
    """planks, three wide, n long, stopped where it was"""
    deck('fw_bridge_n0', [(x, y), (x + 1, y), (x + 2, y)]); deck('fw_bridge_m0', [(x + i, y + j) for i in range(3) for j in range(1, n - 1)]); deck('fw_bridge_s0', [(x, y + n - 1), (x + 1, y + n - 1), (x + 2, y + n - 1)])
# the top.  A barge of ice blocks that got as far as the first lock; the queue behind it in the head basin; and the border
barge(29, 20, 6); P(('cr_clear_t', 29, 21), ('cr_clear_t', 30, 21), ('cr_clear_t', 29, 22), ('cr_clear_t', 31, 23), ('fw_boat', 24, 9), ('hb_boat1', 28, 9), ('fw_boat_over', 35, 10))
P(('hb_bollard1', 26, 14), ('hb_bollard1', 26, 21), ('hb_bollard0', 34, 14), ('x_boulder_ice', 11, 22), ('x_boulder_ice', 14, 22), ('hb_crates4', 18, 15), ('hb_boxes', 19, 12))
P(('pf_barricade', 65, 15), ('pf_barricade', 65, 20), ('fw_ban_i', 63, 13), ('fw_ban_e', 68, 13), ('wr_tent_b', 62, 20), ('pf_logbench', 57, 13), ('fw_wood', 61, 13), ('x_boulder_ice', 60, 25))
# the Lattice, and what the linesmen left lying about; the ring
P(('hb_boxes', 47, 42), ('fw_sled', 46, 41), ('pf_glow', 44, 45)); h.tile('cv_xsea', (45, 46))
# the keeper's house at the second lock, back to the rock
h.house('ca1', 17, 45); P(('fw_smoke_w', 19, 38), ('fw_wood', 21, 44), ('hb_barrel2', 13, 44), ('hb_washline', 13, 46), ('pf_minemouth', 21, 29), ('pf_signpost', 24, 32), ('cv_lamp_on', 20, 31))
# the houseboat
barge(29, 36, 9); P(('hb_shed', 29, 37), ('fw_smoke_w', 30, 35), ('hb_washline', 29, 41), ('hb_barrel2', 31, 38), ('hb_keg', 31, 40), ('fw_hole', 30, 47), ('pf_logbench', 30, 48))
# the island, and the rink
h.house('ms23', 46, 67); P(('fw_smoke_w', 47, 61), ('fw_wood', 50, 68), ('fw_boat_over', 46, 72), ('pf_p_net', 52, 74), ('fw_crack0', 48, 76), ('fw_crack1', 51, 78), ('fw_crack2', 45, 78), ('fw_crack0', 41, 74), ('fw_hole', 39, 77))
# the third lock: two boats waiting for a gate that's been warmed, and won't get one below it
P(('fw_boat', 29, 63), ('hb_boat3', 29, 66), ('fw_boat_over', 29, 77))
# the bottom.  The jam, and the crane, and the sledges
barge(29, 98, 6); P(('cr_clear_t', 29, 99), ('cr_clear_t', 31, 99), ('cr_clear_t', 30, 101), ('fw_boat', 29, 106), ('hb_boat4', 32, 109), ('hb_crane', 24, 102), ('fw_sled', 21, 106), ('fw_sled', 18, 105))
P(*[('cr_clear_t', x, y) for x, y in ((22, 107), (23, 107), (24, 107), (22, 108), (23, 108))])
h.house('dp86', 13, 101); P(('pf_signpost', 8, 100), ('fw_wood', 17, 99), ('fw_brazier', 10, 100))
# the line, that goes where the Lattice's power goes
P(('lm_pylon', 34, 40), ('lm_pylon', 21, 60), ('lm_pylon', 19, 88), ('lm_pylon', 3, 105))
# a lamp to every stair
P(('pf_wlamp', 58, 30), ('pf_wlamp', 14, 55), ('pf_wlamp', 54, 86), ('pf_wlamp', 21, 91))
# the balance beams, on the two locks nobody has to walk over
P(('hb_plank', 23, 28), ('hb_plank', 34, 28), ('hb_plank', 23, 80), ('hb_plank', 34, 80))
# snow blown a yard or so into Elowen
h.tile('fw_drift1', (65, 9), (64, 11), (64, 12), (64, 13), (65, 14), (67, 19), (66, 21), (66, 20))
h.tile('hb_rope', (34, 51))
# ---- who lives here
L = h.life
# the rink
L('SPHEAL', 47, 77, 'walks', [(51, 76), (46, 75), (42, 77), (47, 78)], face='right', why='the puck. It was its idea'); L('PLUSLE', 44, 76, 'walks', [(48, 76), (45, 78)], face='right', why='centre forward'); L('MINUN', 50, 78, 'walks', [(46, 78), (49, 76)], face='left', why='other side, and very annoyed about the last one'); L('EISCUE', 52, 76, 'stands', face='left', why='in goal. Has let in one, with its face'); L('PACHIRISU', 45, 73, 'stands', face='down', why='watching from the bank, with a nut for whoever wins')
# the gate that's being thawed
L('CAMERUPT', 30, 60, 'stands', face='up', why="hired by the keeper to thaw the gate; it's going well, and so is the ice it's standing on")
# the houseboat
L('SLOWPOKE', 30, 46, 'stands', face='up', why='has its tail down the hole. The people on the boat have had fish twice since November'); L('HERDIER', 30, 43, 'sleeps', face='left', why="the boat's dog"); L('MUDSDALE', 35, 50, 'stands', face='down', why='the tow-horse, with the rope off. Has walked this path both ways every day of its life and is standing on it now')
# the lattice, that hums and is warm
L('DEDENNE', 52, 45, 'sleeps', face='right', why='got in under the fence, for the warm'); L('TOGEDEMARU', 56, 45, 'sleeps', face='left', why='the same, and on its back')
L('YAMPER', 47, 45, 'grazes', face='right', why='runs up and down beside the hum and is not tired'); L('TADBULB', 40, 45, 'swims', [(42, 44), (42, 45), (40, 44)], face='right', why='in the ring, where the water has gone as warm as a bath')
# the short pound
L('AVALUGG', 30, 88, 'sleeps', face='down', why="came down the flight in the autumn, lay down in the last lock for a minute, and is now what the lock is full of"); L('BERGMITE', 25, 91, 'grazes', face='right', why='his'); L('BERGMITE', 31, 86, 'sleeps', face='left', why='his, and asleep up against him')
# the paddles
L('KLINK', 34, 79, 'stands', face='down', why='has been trying itself against the winding gear, and is only a tooth out')
# the bottom
L('BOUFFALANT', 17, 105, 'stands', face='left', why='in front of the sledge, waiting for the load'); L('HARIYAMA', 25, 108, 'stands', face='left', why='does the work of the crane when the crane is frozen, which is now'); L('DEWGONG', 38, 113, 'swims', [(38, 107), (40, 101), (37, 116)], face='up', why='up to the foot of the fall and back; it would go further if there were any further')
# the top: this side of the line and the other
L('SNOM', 62, 11, 'stands', face='right', why='as near to the grass as it cares to go'); L('SKWOVET', 65, 12, 'stands', face='left', why='as near to the snow as it cares to go; they have been looking at each other for some time'); L('SANDSHREW_1', 43, 10, 'walks', [(43, 14), (43, 6)], face='down', why='runs, sits down, and slides')
L('WATTREL', 46, 34, 'flies', [(38, 40), (30, 52), (42, 60), (52, 40)], face='left', why='rides the draught that comes down the gorge')
# ---- the border.  East of the barrier the ground's green: grass right in under the trees, the snow going ragged where it stops, and the company's gravel across the road
Y, X = np.mgrid[0:120, 0:72]; GRASS = lambda x, y: int(K.SH_GRASS[y % 2][x % 2])
floor = h.under
def under(L):
    """what's under the oaks is leaves, not snow"""
    floor(L); blue = {K.P1('wf_s%02d' % k): K.P1('wf_g%02d' % k) for k in range(48) if 'wf_s%02d' % k in K.STAMPS}
    for y, x in np.argwhere((d.g == '&') & (X > 59)): L[0, y, x] = blue.get(int(L[0, y, x]), int(L[0, y, x]))
h.under = under
green = (d.g == '`') | (d.g == '&'); by = ND.binary_dilation(green, np.ones((3, 3), bool)); ts_ = shapes(~green)
for y, x in np.argwhere((d.g == '.') & by & (X > 59)): h.raws += [(0, int(x), int(y), GRASS(int(x), int(y))), (1, int(x), int(y), RC.vauto('pf', 'Packed Snow', 0) + int(ts_[y, x]))]
apron = Canvas(72, 120, '.'); apron.area('g', (66, 16), (74, 16), (74, 19), (64, 19), (64, 17), (66, 17)); apron = (apron.g == 'g') & (h.c == '_'); sg = shapes(apron); PACKED = RC.vauto('pf', 'Packed Snow', 0)
for y, x in np.argwhere(apron): h.raws += [(0, int(x), int(y), PACKED if x < 67 else GRASS(int(x), int(y))), (1, int(x), int(y), K.P1('S_floorpatch_%02d' % sg[y, x]))]
leaf = [4852, 4853, 4854]; snow_brush = h.brush
def brush(L, ts):
    """the bushes under the oaks have no snow on them"""
    snow_brush(L, ts)
    for z in (1, 2):
        for i, t in enumerate(h.hedge): L[z][(d.g == '&') & (X > 59) & (L[z] == t)] = leaf[i]
h.brush = brush
for n, x, y in (('fw_drift0', 67, 14), ('fw_drift2', 69, 19)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
