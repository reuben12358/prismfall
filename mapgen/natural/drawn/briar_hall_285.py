"""Briar Hall, the Upper Court (285).

ONE SENTENCE   It was a Hall with a garden, and now it's a garden with some of a Hall in it.
THE BIG THING  The slide.  The west wing came down and the roses came out of where it was: over the terrace wall, across the lower garden, round both sides of the one man who's still raking, and over the
               south wall into the city, where Juniper's map has them coming down the hill.  What's left of the Hall stands to the right of it as if nothing had happened.
SMALL PLACES   1. the west wing's furniture, carried out on to the lawn the night the roof went and never carried anywhere else   2. the gardener's round, and the blossom he looks after   3. the maze, and who
               went in   4. the petitioners, who were told the Queen would see them, and have dug a vegetable patch   5. the five dials, on the kitchen side, where there's work going on
0 the lower garden, 2 the kitchen side, 5 the Hall.
BUILT OF (Briar, 2027-01-02)   The Hall itself is the first Thorne's, whole timber under a wood-tiled roof, with the tree he built it against still standing over it.  Everybody after him was embarrassed by it and put up white stone:
               two wings with tall windows, a back court, a tower in rings on the east end.  The stone's what came down.  The timber hasn't moved.  Round the side, where visitors don't go, the kitchens are log huts.
ITS OWN BUILDING   the great timber house between its white wings, one and a half of them."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(84, 64, '&'); A = lambda k, *p, **o: d.area(k, *p, **o)
def B(k, x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = k
# ---- the ground.  The Hall's hill; the lower garden; the kitchen side; the south-east corner, for the maze
A('.', (21, 21), (25, 14), (34, 13), (34, 7), (68, 7), (72, 14), (71, 24), (66, 30), (40, 30), (32, 30), (24, 28), (19, 26))
A('.', (4, 36), (7, 31), (16, 30), (24, 33), (34, 34), (52, 34), (55, 40), (55, 46), (60, 47), (78, 47), (80, 52), (79, 61), (32, 61), (32, 59), (6, 59), (3, 52), (4, 46)); A('.', (53, 34), (79, 33), (80, 38), (79, 45), (56, 46), (53, 42))
# ---- the slide
A('B', (24, 14), (36, 13), (37, 22), (36, 27), (38, 32), (36, 38), (32, 43), (29, 48), (25, 53), (20, 58), (8, 59), (8, 52), (13, 48), (18, 42), (22, 38), (23, 31), (20, 25)); A('p', (36, 23), (40, 26), (41, 33), (39, 39), (35, 44), (31, 50), (28, 52), (31, 45), (36, 37), (38, 31), (36, 26), on='.B'); A('p', (20, 30), (24, 32), (22, 39), (17, 44), (12, 49), (8, 53), (6, 56), (7, 50), (13, 45), (18, 38), on='.B&')
# ---- the pool the rest of the garden was laid out to look at
A('~', (7, 39), (14, 38), (18, 40), (17, 43), (13, 46), (8, 47), (5, 44))
# ---- the gardener's round
A('+', (15, 47), (21, 47), (23, 49), (23, 52), (20, 54), (15, 54), (13, 51), (13, 49))
# ---- the road
d.run('_', 6, (25, 64), (25, 56)); d.run('_', 4, (25, 57), (29, 54), (37, 51), (45, 47), (49, 43), (49, 35)); B('_', 42, 22, 53, 30); d.run('_', 3, (49, 47), (57, 49), (58, 49)); B('_', 57, 42, 59, 49); B('_', 57, 39, 78, 42); d.run('+', 2, (27, 52), (22, 51)); B('.', 0, 59, 83, 63); B('_', 22, 58, 27, 63); B('h', 0, 59, 8, 60); B('h', 31, 59, 83, 60)
# ---- the maze, drawn on the back of a menu by the third of the Thornes
MAZE = """h.hhhhhhhhhhhhhhhhhhhhh
h.h.......h.....h.....h
h.h.hhhhh.h.hhh.h.hhh.h
h...h...h...h.....h...h
hhhhh.h.hhhhh.hhhhh.hhh
h.....h.h.....h.......h
h.hhhhh.h.hhhhh.hhhhh.h
h.h.......h.....h...h.h
h...hhhhh...hhhhh.h...h
hhhhhhhhhhhhhhhhhhhhhhh""".split()
for j, r in enumerate(MAZE):
    for i, c in enumerate(r): d.g[49 + j, 57 + i] = c
# ---- box: along the foot of the terrace, down the road, round the beds
for y, x0, x1 in ((23, 54, 59), (29, 54, 59), (23, 61, 66), (29, 61, 66), (37, 38, 44), (45, 41, 43), (36, 60, 60), (44, 62, 70), (44, 73, 79)): B('h', x0, y, x1, y)
for x, y0, y1 in ((54, 23, 29), (59, 23, 25), (59, 27, 29), (61, 23, 25), (61, 27, 29), (66, 23, 29), (38, 38, 40), (44, 38, 40)): B('h', x, y0, x, y1)
COVER = d.text(); KEY = dict(p='tg_pink')
h = Sketch(84, 64, 53, rock('chalk'), "0-63| 0", COVER, KEY, wood=['tr_oak'], wood2={'&': ['nt_blossom', 'tr_pink', 'nt_blossom']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'warm'), ('auto', 'Gravel(G)', 'rejuvenation')], steps='chalk')
h.ridges = True
def up(n, *p): h.raise_(n, Canvas(84, 64, '.').area('#', *p))
up(5, (-2, -2), (86, -2), (86, 29), (78, 30), (70, 32), (62, 33), (54, 32), (40, 32), (34, 30), (28, 30), (22, 27), (14, 24), (6, 26), (-2, 25)); up(4, (-2, -2), (86, -2), (86, 30), (78, 31), (70, 33), (62, 34), (53, 33), (40, 33), (33, 32), (27, 32), (21, 29), (13, 26), (6, 28), (-2, 26)); up(3, (-2, -2), (86, -2), (86, 31), (78, 33), (70, 34), (62, 35), (53, 34), (40, 34), (32, 34), (26, 33), (20, 30), (12, 28), (6, 29), (-2, 28))
up(2, (-2, -2), (86, -2), (86, 47), (74, 47), (66, 46), (56, 46), (54, 40), (54, 35), (40, 35), (31, 35), (25, 34), (19, 31), (12, 29), (6, 30), (-2, 30)); up(1, (-2, -2), (86, -2), (86, 48), (74, 48), (66, 47), (55, 47), (53, 40), (53, 36), (40, 36), (30, 36), (24, 35), (19, 32), (12, 30), (6, 31), (-2, 31))
h.settle(); h.wet &= h.ht == 0
h.flight(46, 31, 6, 5, 'chalk'); h.flight(57, 45, 3, 2, 'chalk')
# ---- the Hall
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
def course(x0, x1, y, rows, tone='w'):
    """a white wall: its rows from the coping down (0 the coping, 1 brick, 2 the foot)"""
    for x in range(x0, x1 + 1):
        for j, q in enumerate(rows): h.bit('stw_wall_m', 0, q, (x, y + j))
    h.clear(x0, y, x1, y + len(rows) - 1)
def light(x, y, c0, c1):
    """a window in it: columns c0 to c1 of the windowed wall"""
    for c in range(c0, c1 + 1):
        for q in (0, 1): h.bit('stw_wall_windows', c, q, (x + c - c0, y + q))
# behind: the back wall of the court, the tree, the one house of the court you can see over the front
course(37, 66, 9, (0, 1, 1, 2)); P(('stw_tower_round', 35, 7), ('stw_tower_round', 65, 7), ('pf_g_elder', 42, 1)); h.house('mm20', 59, 14)
# the east wing, whole: two storeys, the tall windows, the tower on the end
course(53, 65, 16, (0, 1, 1, 1, 1, 2)); light(54, 18, 0, 2); light(58, 18, 3, 5); light(62, 18, 0, 2); P(('stw_tower_step', 65, 12), ('stw_wall_drain', 57, 19), ('stw_wall_drain', 61, 19))
# the west wing: one window of it, then what's left, then the corner tower on its own
course(38, 43, 16, (0, 1, 1, 1, 1, 2)); light(39, 18, 3, 5); P(('stw_wall_drain', 38, 19), ('stw_wall_drain', 42, 19))
STUMP = set()
def broken(x0, c0, c1, y, rows):
    for c in range(c0, c1 + 1):
        x = x0 + c - c0
        for q in (0, 1): h.bit('stw_wall_ruin', c, q, (x, y + q)); STUMP.add((x, y + q))
        for j, q in enumerate(rows): h.bit('stw_wall_m', 0, q, (x, y + 2 + j)); STUMP.add((x, y + 2 + j))
    h.clear(x0, y, x0 + c1 - c0, 21)
broken(31, 0, 6, 18, (1, 2)); broken(23, 1, 4, 19, (2,)); P(('stw_tower_round', 21, 16))
h.house('mm17', 48, 21)
# ---- the south wall, and the way down to the city: what the Market Terraces sees from the other side
course(0, 20, 61, (0, 1, 2)); course(29, 83, 61, (0, 1, 2))
for x, c in zip(range(21, 29), (0, 1, 2, 2, 2, 2, 3, 4)):
    h.bit('stw_bridge_land', 0, 0, (x, 60))
    for q in (0, 1, 2): h.bit('stw_arch_wide', c, q, (x, 61 + q))
h.clear(21, 60, 28, 63); P(('stw_tower_round', 18, 58), ('stw_tower_round', 29, 58), ('stw_tower_round', 4, 58), ('stw_tower_round', 42, 58), ('stw_tower_round', 55, 58), ('stw_tower_round', 81, 58))
WAIVE = ((48, 20),)                                                                     # the square behind the Hall's own front door: there's a house on it now
# ---- the roses: a left end, a right end, thick in between; over a wall they hang, and that's the wall the city's looking at
rose = (h.c == 'B') & ~h.wet; rose[59:61, 9:18] = True; rose[61, 10:17] = True; rose[62, 12:15] = True
OVER = {(31, 20), (31, 21), (32, 21), (26, 20), (26, 21), (37, 20), (37, 21), (36, 21), (23, 21)}                                                                              # where it has got a hold of the wall that's left
for x, y in STUMP - OVER: rose[y, x] = False
for x in (21, 22): rose[16:22, x] = False
lips = h.roles()
for y, x in np.argwhere(rose):
    x, y = int(x), int(y); l, r = not rose[y, x - 1], not rose[y, x + 1]; ts = [5608] if l else [5611] if r else [5609, 5610]
    if len(ts) == 2 and (x, y) not in lips and y < 61 and (x, y) not in STUMP: h.raws.append((1, x, y, ts[0]))
    h.raws.append((2, x, y, ts[-1]))
    if not rose[y + 1, x] and (x, y + 1) in lips: h.raws.append((2, x, y + 1, 5617 + x % 2))
F = {'r': (5630, 5642), 'm': (5638, 5650, 5646), 'p': (5639, 5651), 'b': (4939,), 'w': (4941,), 'v': (5658, 5646)}
def bed(k, *cells):
    for x, y in cells: h.tile(F[k][(x + y) % len(F[k])], (x, y))
# ---- the beds under the Hall: one to a colour, and the deer have had the middle out of two of them
bed('w', (55, 24), (56, 24), (57, 24), (58, 24), (55, 25), (56, 25), (55, 26), (55, 27), (56, 27), (57, 27), (58, 27), (55, 28), (56, 28), (57, 28), (58, 28)); bed('b', (62, 24), (63, 24), (64, 24), (65, 24), (64, 25), (65, 25), (65, 26), (62, 28), (63, 28), (64, 28), (65, 28), (64, 27), (65, 27))
bed('r', (39, 38), (40, 38), (41, 38), (42, 38), (43, 38), (39, 39), (43, 39), (39, 40), (40, 40), (42, 40), (43, 40))
P(('pf_signpost', 44, 27), ('topiary', 42, 21), ('topiary', 54, 20), ('topiary', 45, 28), ('topiary', 52, 28), ('pf_lantern', 44, 35), ('pf_lantern', 52, 36), ('pf_lantern', 29, 55), ('pf_lantern', 56, 45), ('pf_stonebench', 42, 25), ('pf_stonebench', 52, 25), ('mn_fountain', 41, 41))
# ---- the kitchen side: dairy, kitchen, granary, and the one who grows for it
for n, x, y in (('gl_flat1', 60, 38), ('gl_cot', 66, 38), ('gl_flat2', 75, 38), ('gl_shed', 79, 38)): h.house(n, x, y)
P(('hb_boxes', 70, 38), ('hb_washline', 60, 43), ('pf_well', 77, 41), ('pf_hayrick', 74, 42), ('hb_barrel2', 55, 37), ('mn_bench', 70, 43))
# ---- the west wing's things, on the lawn, more or less where they were in the room
for x, y, k in [(x, y, ('n' if y == 34 else 's' if y == 37 else '') + ('w' if x == 9 else 'e' if x == 14 else '') or 'c') for y in range(34, 38) for x in range(9, 15)]: h.raws.append((1, x, y, K.P1('mn_rugR_' + k)))
h.clear(9, 34, 14, 37)
P(('mn_piano', 15, 34), ('mn_sofa', 11, 33), ('mn_clock', 8, 32), ('mn_armour', 6, 34), ('mn_armour', 6, 36), ('mn_books2', 13, 31), ('mn_china', 16, 31), ('mn_sheet_table', 17, 36), ('mn_sheet_tall', 19, 34), ('mn_candelabra', 15, 36), ('mn_mirror', 9, 31), ('mn_trunk', 5, 38), ('mn_rocking', 13, 37), ('mn_coat', 5, 35))
# ---- the gardener's: one tree, on gravel you could eat off
h.tree('tr_pink', 20, 48); P(('mn_bench', 14, 49), ('hb_keg', 14, 52))
# ---- the petitioners
P(('wr_tent_b', 37, 53), ('wr_tent_w', 41, 55), ('wr_tent_r', 46, 53), ('wr_firering', 44, 54), ('pf_logbench', 43, 53), ('hb_washline', 49, 52), ('hb_boxes', 40, 53), ('hb_keg', 45, 57), ('pf_wagon', 52, 55), ('hb_barrel2', 36, 55))
bed('m', (49, 56), (50, 56)); h.tile(5612, (48, 57), (50, 57)); h.tile(5613, (49, 57), (51, 57))
# ---- the water
P(('nt_lily', 8, 41), ('nt_lily', 13, 40), ('nt_lily', 11, 44), ('hb_boat2', 14, 40), ('nt_boulder', 16, 43))
# ---- trees by hand
for n, x, y in (('nt_conifer', 44, 42), ('nt_conifer', 52, 40), ('nt_conifer', 40, 44), ('nt_conifer', 36, 46), ('nt_blossom', 53, 36), ('tr_pink', 34, 35), ('tr_pink', 54, 51), ('nt_blossom', 5, 50), ('tr_pink', 4, 55), ('nt_blossom', 33, 56), ('tr_pink', 78, 46)): h.tree(n, x, y)
h.trees('nt_conifer', (38, 13), (40, 14), (65, 14)); h.tree('nt_blossom', 36, 27)
# ---- who lives here
L = h.life
# the Hall
L('GALLADE', 44, 24, 'stands', face='down', why="one side of the gate: the Queen's own. The other side is still being chosen; it's been two years"); L('SERPERIOR', 50, 29, 'sleeps', face='left', why='along the top of the steps, because it is the one place everybody has to walk round')
L('DEERLING', 57, 26, 'stands', face='left', why='has had the middle out of the white bed'); L('DEERLING', 63, 25, 'stands', face='down', why='is having the middle out of the blue one'); L('SAWSBUCK', 60, 26, 'stands', face='down', why='in the gap between the two, so that nobody comes in')
L('ROOKIDEE', 47, 13, 'flies', [(57, 9), (66, 6), (54, 4), (40, 8)], face='right', why='nests in the tree, along with two hundred others, and takes it in turns to be out')
# the slide
L('TANGROWTH', 36, 25, 'sleeps', face='right', why='lay down at the edge of it one afternoon, and it has got as far as its elbow'); L('LURANTIS', 34, 45, 'stands', face='right', why='is a rose. It has fooled three gardeners and a bee')
L('ROSELIA', 36, 39, 'stands', face='down', why='putting in cuttings, along the front edge of it'); L('BUDEW', 37, 40, 'stands', face='left', why='carrying the next one'); L('BUDEW', 35, 41, 'grazes', face='down', why='has planted itself')
L('VIVILLON', 30, 38, 'flies', [(26, 45), (33, 33), (28, 27)], face='left', why='there are more roses than there are of it'); L('VIVILLON', 16, 56, 'flies', [(11, 57), (13, 60), (19, 55)], face='down', why='the same'); L('RIBOMBEE', 31, 28, 'flies', [(27, 21), (35, 18), (33, 30)], face='up', why='has been told there is a wall in there somewhere, and is looking for it')
# the room on the lawn
L('CHANDELURE', 12, 34, 'flies', [(12, 35), (11, 35), (11, 34)], face='down', why="the west wing's chandelier. It was carried out with the rest, and it's stayed lit over the carpet ever since"); L('MUSHARNA', 10, 36, 'sleeps', face='right', why='asleep on the carpet, dreaming the ceiling')
L('ESCAVALIER', 7, 35, 'stands', face='right', why='stands in line with the suits of armour, and minds if you find out'); L('KLEFKI', 16, 38, 'grazes', face='left', why='still has the keys to all of the rooms')
# the pool
L('POLITOED', 13, 47, 'stands', face='up', why='conducting'); L('POLIWAG', 12, 42, 'swims', [(10, 42), (12, 41)], face='right', why='second voice'); L('POLIWAG', 10, 44, 'swims', [(9, 43), (10, 41)], face='right', why='second voice, a beat behind')
# the gardener's
L('PANSAGE', 16, 52, 'stands', face='up', why='makes a mark in the gravel. He rakes it out. It makes a mark in the gravel')
# the petitioners
L('TAUROS', 50, 54, 'grazes', face='left', why="somebody's case: a question of grazing. It has been grazing here for as long as it's been going on"); L('GREAVARD', 48, 58, 'stands', face='right', why='digs up what they plant'); L('SMOLIV', 47, 56, 'stands', face='down', why='came up in the vegetable patch, and has been given a name')
# the maze
L('TSAREENA', 74, 57, 'stands', face='up', why='went in on Tuesday, and will not be helped'); L('BOUNSWEET', 58, 50, 'walks', [(58, 52), (60, 52), (60, 50), (66, 50)], face='down', why='looking for her, as far as the second corner'); L('DRIFLOON', 70, 53, 'flies', [(62, 56), (76, 51), (66, 51)], face='left', why='can see the whole of it from up there, and thinks it kinder not to say')
# the kitchen side
L('MILTANK', 60, 41, 'stands', face='up', why='outside the dairy, on time'); L('PIGNITE', 69, 41, 'stands', face='left', why='is the oven'); L('LECHONK', 67, 41, 'stands', face='up', why='what the kitchen does with the peelings'); L('LECHONK', 65, 42, 'stands', face='right', why='what the kitchen does with the rest of them')
L('MAUSHOLD', 73, 41, 'grazes', face='up', why='the granary cat has been spoken to'); L('SUNKERN', 71, 42, 'stands', face='up', why='waits by the last dial for it to be noon'); L('SCOVILLAIN', 77, 39, 'stands', face='down', why='one end likes the gardener and the other end does not')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
