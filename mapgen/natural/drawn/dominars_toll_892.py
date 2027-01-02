"""Dominar's Toll (892).
1. What it is: a wall right across a valley, three hundred years old, with one gate in it.  You see the wall for the whole length of the road before you get to the gate, and there's a queue.
2. The one big thing: the wall.  It comes up out of the west cliff, crosses the valley on the edge of a bank and climbs the east side a bay at a time, a tower at every step.  Under it the
   ground is Ashkaar's and red.  Behind it the ground is Elowen's and green.  The brook is the only thing that goes through without stopping.
   What it's built of: the Dominar's stone, which is the brown of the country it looks out on (stt_), and not one pale block in it: you've been able to tell for a mile whose wall it is.  Square towers, because round ones are for show.
3. Who lives here: everybody's beasts, standing in line; the Legion's own, asleep, because nothing's ever got past; and two who have never paid.
4. Small places: the queue, and the one at the back of it; the pilgrims' fire, and one bedroll a long way off from it; the ledger table with the chest; the gap in the wall that somebody sat down in; the
   landing ground up on the spur, and the edge the little ones jump off.
Heights: 0 the canyon, 3 the bank with the fort on it, 6 the ridge, the mountain above that."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 96, 62
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
# ---- the canyon, the ward behind the wall, the ridge
R((10, 45), (26, 43), (39, 45), (58, 40), (69, 36), (84, 33), (85, 45), (97, 45), (97, 54), (88, 55), (80, 52), (72, 51), (67, 54), (65, 58), (58, 59), (56, 53), (50, 52), (45, 54), (43, 59), (36, 61), (27, 60), (22, 62), (14, 58), (10, 53))
R((9, 28), (13, 25), (32, 25), (46, 23), (58, 24), (80, 25), (88, 25), (88, 31), (81, 32), (68, 34), (57, 38), (56, 43), (40, 43), (38, 41), (24, 41), (22, 43), (9, 43))
R((-1, 12), (9, 10), (26, 11), (38, 13), (54, 14), (64, 13), (72, 12), (82, 14), (86, 20), (85, 23), (71, 23), (58, 22), (47, 21), (33, 22), (8, 23), (5, 20), (-1, 19))
d.area('&', (-1, 43), (9, 43), (13, 52), (20, 63), (-1, 63), on='#'); d.area('&', (20, 58), (50, 50), (97, 50), (97, 63), (18, 63), on='#'); d.area('&', (84, 34), (97, 33), (97, 46), (84, 46), on='#')
d.area('&', (23, 41), (40, 42), (40, 47), (23, 47), on='#'); d.area('.', (83, 32), (87, 32), (87, 46), (84, 46), on='#')
# ---- the brook: off the mountain, over the ridge, down into the ward, under the wall, and down again
d.run('~', 4, (19, -3), (19, 12), (21, 14), (21, 17), (19, 20), (19, 25), (18, 27), (18, 32), (19, 35), (19, 45)); d.area('~', (16, 46), (23, 45), (27, 47), (26, 52), (23, 55), (18, 55), (15, 51)); d.run('~', 4, (21, 53), (22, 58), (25, 65))
# ---- the road
d.run('_', 5, (97, 50), (87, 50)); d.run('_', 4, (88, 50), (83, 50), (77, 48), (70, 48), (64, 51), (57, 50), (52, 48), (46, 48)); d.run('_', 6, (48, 49), (48, 44)); d.run('_', 3, (47, 50), (39, 49), (31, 51), (24, 51), (10, 51), off='~')
d.run('_', 4, (48, 29), (42, 28), (33, 26), (27, 27), (27, 24)); d.run('_', 4, (27, 21), (27, 17), (22, 15), (12, 15), (5, 14), (-3, 15), off='~'); d.run('_', 3, (27, 19), (36, 18), (46, 17), (58, 19), (68, 18), (76, 17)); d.run('_', 3, (28, 27), (21, 29), (11, 29), off='~')
d.area('=', (41, 37), (56, 36), (56, 42), (41, 42)); d.area('=', (43, 27), (47, 26), (53, 28), (54, 37), (42, 37))
# ---- red on their side, green on ours
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (87, 45), (97, 45), (97, 47), (86, 47)); G('r', (69, 38), (79, 36), (84, 36), (85, 44), (80, 46), (74, 43), (68, 42)); G('r', (80, 52), (88, 53), (97, 53), (97, 55), (84, 55)); G('r', (55, 44), (62, 41), (67, 42), (72, 45), (64, 48), (57, 47))
G('r', (59, 54), (65, 54), (66, 58), (60, 58)); G('r', (28, 44), (38, 45), (43, 46), (38, 48), (30, 48)); G('r', (68, 51), (74, 51), (69, 54), (66, 55)); G('r', (12, 53), (15, 53), (19, 57), (17, 60), (12, 57)); G('r', (26, 53), (31, 53), (32, 57), (30, 60), (25, 58))
G('"', (10, 24), (16, 25), (14, 28), (10, 28)); G('"', (33, 29), (41, 31), (39, 35), (34, 36), (30, 34)); G('"', (22, 34), (28, 33), (27, 36), (22, 36)); G('"', (59, 24), (68, 24), (72, 26), (66, 28), (58, 27)); G('"', (10, 32), (14, 32), (15, 37), (9, 38))
G('"', (0, 18), (10, 18), (16, 20), (14, 22), (7, 22), (4, 20)); G('"', (28, 11), (38, 13), (40, 16), (30, 16)); G('"', (45, 14), (56, 14), (60, 16), (52, 17), (46, 16)); G('"', (32, 20), (46, 19), (52, 20), (47, 21), (33, 22)); G('"', (70, 12), (80, 13), (80, 15), (71, 16))
d.area('+', (61, 14), (66, 14), (69, 16), (67, 18), (61, 18), (59, 16)); COVER = d.text()
KEY = dict(r='tg_rust', c='wf_e00')
h = Sketch(W, H, 53, rock('grey'), "0-61| 0", COVER, KEY, wood=['nt_dark_sh', 'nt_dpine_sh'], wood2={'&': ['x_tree_rust', 'x_pine_rust']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation'), ('street', 'slate'), ('patch', 'wf_e')], steps='grey', ease=False)
A = lambda *p: Canvas(W, H, '.').area('#', *p)
edge(h, 1, (0, 23), (26, 42), (39, 44), (58, 39), (69, 35), (83, 32), (85, 44)); edge(h, 2, (0, 23), (25, 41), (40, 43), (57, 38), (68, 34), (82, 31), (86, 43)); edge(h, 3, (0, 23), (24, 40), (41, 42), (56, 37), (67, 33), (81, 30), (87, 42))
h.level(1, (0, 25, 44)); h.level(2, (0, 24, 43)); h.level(3, (0, 23, 42))
edge(h, 4, (0, 24), (35, 23), (48, 22), (57, 23), (70, 24), (86, 24), (88, 41)); edge(h, 5, (0, 23), (34, 22), (47, 21), (58, 22), (71, 23), (85, 23), (89, 40)); edge(h, 6, (0, 22), (33, 21), (46, 20), (59, 21), (72, 22), (84, 22), (90, 39))
for n, p in ((1, [(11, 42), (11, 46), (12, 49), (11, 53), (13, 57), (18, 63)]), (2, [(10, 42), (10, 46), (11, 49), (10, 54), (12, 58), (16, 63)]), (3, [(9, 42), (9, 46), (9, 49), (7, 54), (10, 59), (13, 63)]),           # the west side of the valley
             (4, [(8, 22), (10, 26), (10, 31), (8, 35), (8, 41), (5, 46), (5, 55), (8, 60), (10, 63)]), (5, [(7, 22), (9, 26), (9, 31), (7, 35), (6, 41), (3, 46), (3, 55), (6, 60), (7, 63)]), (6, [(6, 22), (8, 26), (8, 31), (6, 35), (4, 41), (1, 46), (1, 55), (4, 60), (4, 63)])): h.raise_(n, A((-1, p[0][1]), *p, (-1, 63)))
edge(h, 7, (0, 11), (9, 9), (26, 10), (38, 12), (54, 13), (64, 12), (72, 11), (83, 13), (87, 19), (92, 36)); edge(h, 8, (0, 10), (9, 8), (27, 9), (39, 11), (55, 11), (64, 10), (73, 9), (85, 11), (89, 17), (93, 34)); edge(h, 9, (0, 8), (10, 6), (28, 7), (40, 8), (56, 8), (66, 7), (75, 6), (87, 9), (91, 15), (94, 32))
edge(h, 10, (0, 4), (12, 3), (30, 4), (44, 5), (58, 4), (70, 3), (88, 5), (93, 12)); edge(h, 11, (0, 1), (33, 2), (46, 2), (60, 1), (90, 2))
h.settle(); h.rocky |= h.ht >= 9; h.wild &= h.ht < 9; h.wet &= h.c == '~'
h.flight(45, 42, 6, 3, 'grey'); h.flight(25, 22, 4, 3, 'grey')
h.planks(17, 13, 24, 16, 'pier'); h.planks(16, 28, 20, 30, 'pier'); h.planks(14, 50, 28, 52, 'pier')
# ---- the wall, a bay at a time, four courses high, a square tower wherever it takes a step
def stone(n, c, r, x, y):
    t = max(K.STAMPS[n]['layers'][z][r][c] for z in range(3)); t and h.raws.extend([(1, x, y, t), (2, x, y, 0)])
for x0, x1, base in ((9, 21, 41), (25, 38, 39), (57, 65, 36), (69, 73, 32), (76, 77, 32), (81, 87, 29)):
    h.clear(x0, base - 3, x1, base)
    for x in range(x0, x1 + 1):
        for j, r in enumerate((0, 1, 1, 2)): stone('stt_wall_w' if x == 76 else 'stt_wall_e' if x == 73 else 'stt_wall_m', 0, r, x, base - 3 + j)          # it has an end either side of the gap
def tower(x, y, rows):
    """a square tower as many courses high as it's told"""
    h.clear(x, y, x + 2, y + len(rows) - 1)
    h.raws += [(z, x + c, y + j, themes.TINT['street_slate'][0] if z == 0 else 0) for c in range(3) for j in range(len(rows)) for z in (0, 1)]
    for j, r in enumerate(rows):
        for c in range(3): stone('stt_tower_sq', c, r, x + c, y + j)
for x, y in ((22, 36), (39, 34), (54, 32), (66, 31), (78, 27)): tower(x, y, (0, 1, 2, 3, 3, 4))
# the brook goes under in a low arch, and there's a grille in it down to the bed: nobody swims under the toll
for x, c in zip(range(16, 22), (0, 1, 2, 2, 3, 4)):
    for r in (0, 1): h.raws += [(2 if 0 < x - 16 < 5 else 1, x, 40 + r, max(K.STAMPS['stt_arch_flat']['layers'][z][r][c] for z in range(3)))]
h.raws += [(z, x, y, t) for x in range(17, 21) for y in (40, 41) for z, t in ((0, h.water), (1, K.P1('lm_grate') if y == 41 else 0))] + [(2, x, 41, 505) for x in range(17, 21)]
# the gate: two towers eight courses high and a flat arch between them, six wide, the way the road comes
for x in (42, 51): tower(x, 29, (0, 1, 2, 3, 3, 3, 3, 4))
for x, c in zip(range(45, 51), (1, 2, 2, 2, 2, 3)):
    h.bit('stt_bridge_land', 0, 0, (x, 32))
    for r in (0, 1): h.bit('stt_arch_flat', c, r, (x, 33 + r))
for x, y in ((73, 34), (75, 34), (72, 33)): h.put('stt_rubble', x, y)                               # what fell out of the gap
for n, x, y in (('pf_signpost', 8, 15), ('pf_signpost', 43, 46), ('hb_tables', 21, 30), ('mn_trunk_open', 21, 32), ('mn_trunk', 22, 32), ('wr_wartent', 25, 27), ('pf_signpost', 28, 30), ('hb_barrel2', 15, 28), ('wr_ban_ash', 31, 28),       # where it's counted
                ('fw_brazier', 44, 40), ('fw_brazier', 51, 40), ('wr_ban_ash', 42, 38), ('wr_ban_ash', 55, 38), ('hb_posts3', 51, 44), ('hb_posts3', 53, 45), ('hb_posts3', 57, 46),                              # the gate, and the rope you wait behind
                ('wr_tent_r', 58, 24), ('wr_tent_r', 62, 23), ('wr_rack', 65, 25), ('wr_rack', 66, 25), ('wr_firering', 63, 27), ('mn_dummy', 70, 25), ('mn_dummy', 72, 26), ('wr_supply', 68, 23), ('hb_barrel2', 57, 26),      # the garrison
                ('x_boulder_grey', 74, 29), ('nt_rocks_s0', 73, 33), ('nt_rocks_s2', 76, 33), ('x_boulder_grey', 71, 36), ('x_boulder_grey', 76, 35), ('nt_rocks_s1', 75, 37),
                ('sh_campfire', 34, 52), ('lm_junk1', 36, 52), ('wr_tent_b', 40, 52), ('wr_tent_w', 30, 55), ('pf_wagon', 40, 57), ('hb_washline', 35, 57), ('hb_barrel2', 43, 53), ('hb_boxes', 38, 58), ('hb_barrel2', 29, 57),
                ('wr_tent_bone', 13, 54), ('cv_lamp_on', 16, 56), ('wr_firering', 15, 58),                                                                                              # somebody who comes every year, and keeps to himself
                ('x_boulder_grey', 81, 18), ('x_boulder_grey', 76, 20), ('nt_rocks_s0', 78, 19), ('nt_rocks_s2', 80, 21), ('mn_soil', 81, 40), ('cv_hole', 82, 40), ('mn_soil', 83, 39), ('cv_hole', 75, 27), ('mn_soil', 76, 27),
                ('wr_ban_ash', 91, 45), ('fw_brazier', 38, 28), ('pf_roadstone', 3, 11), ('pf_roadstone', 3, 17)): h.put(n, x, y)
for x, y in ((43, 15), (57, 15), (31, 19), (12, 26), (38, 23), (30, 33), (10, 36)): h.tree('nt_dark_sh', x, y)
for x, y in ((56, 52), (64, 42), (74, 44), (27, 46), (36, 46), (84, 53), (71, 39)): h.tree('x_tree_rust', x, y)
L = h.life
L('MUDSDALE', 51, 47, face='left', why='first in the line, and has been since this morning')
L('DUBWOOL', 53, 47, face='left', why='second')
L('WOOLOO', 54, 48, face='left', why='with the second')
L('CAMERUPT', 56, 48, face='left', why='from the bone sands, carrying water for a country full of it')
L('STANTLER', 58, 49, face='left', why='from Isenmar.  Too warm here')
L('DRIFBLIM', 60, 49, face='left', why="somebody's lantern, from behind the glass")
L('TORKOAL', 61, 51, 'sleeps', face='left', why='the back of the line.  It has been the back of the line for some time')
L('GIMMIGHOUL', 23, 32, face='down', why="sits with the chests, so nobody will take it for something else")
L('KLEFKI', 24, 33, face='up', why="holds the keys for the tax chest.  Won't say which one")
L('HOUNDOOM', 61, 27, 'sleeps', face='right', why='on watch')
L('HOUNDOUR', 60, 28, 'sleeps', face='right', why='on watch as well')
L('GIGALITH', 74, 32, face='down', why="sat down in the gap when the stone fell out, and the masons went home")
L('SALAMENCE', 64, 16, 'sleeps', face='left', why="Vharn's.  This is where it comes down")
L('BAGON', 53, 19, face='down', why='about to')
L('BAGON', 55, 19, face='down', why='about to, when that one has')
L('BAGON', 54, 25, face='up', why="has")
L('SHELGON', 57, 19, face='left', why="used to")
L('EXCADRILL', 81, 42, face='right', why="its way in.  Never paid once")
L('DRILBUR', 74, 28, 'bolts', face='left', why='and its way out')
L('SKARMORY', 58, 30, 'flies', path=[(70, 27), (86, 23), (70, 27)], face='right', why='goes along the wall and back, all day')
L('AUDINO', 38, 54, face='left', why="the medic's")
L('MUDBRAY', 43, 56, 'grazes', face='left', why="belongs to the wagon")
L('GOLDUCK', 21, 47, 'swims', path=[(21, 48), (18, 48), (21, 48)], face='left', why='the only one here who comes and goes')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
