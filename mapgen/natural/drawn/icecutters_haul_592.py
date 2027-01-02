"""The Icecutters' Haul (592).

ONE SENTENCE   The land goes up and down like a sea and the road takes no notice: sixty years of dragging ice along it wore it dead flat, and where a hill was in the way they went through the hill.
THE BIG THING  The Haul, edge to edge, the only straight line in the country: two lanes, one for each way, with a ridge of snow between them that nobody's sledge has ever crossed.  The folds of the hill
               lie across it, so it is in a trench, then on a bank, then in a trench, then forty foot up on logs over a gorge, then in the deepest trench of all; and it never climbs a step.
WHO            The union.  Which is on strike.  The lane that goes to Lumen is full of sledges that stopped where they stood, and the horses have lain down in the shafts.
SMALL PLACES   1. the picket: hut, two fires, a barrier across one lane and not the other  2. the pond, cut in rows like a loaf, with the ramp the blocks come up  3. the trestle, and the fall
               it goes past  4. Sawyer's Cross, where the deer had a road before anybody else did, and still use it  5. the deep cut, and the stair somebody made up the side of it to look down
0 the pond and the gorge, 3 the road, 6 the hills it goes through, 9 the big one.
WHAT'S BUILT HERE  Three things, by three lots of people.  The union's hut, flat, because it came on a sledge.  The Thane's gate across the pass: white stone, square towers, the same as the one he's got at home, with two
               doors in it (one each way, like the road) and both of them barred.  And the Queen's, over against it: an iron arch somebody once walked a bride through, and she hasn't shut it, she's just told the gardeners to go home.
               That's the building nobody else has: a gate that's grown over."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(110, 70, '#'); R = lambda *p: d.area('.', *p); W = lambda *p: d.area('#', *p); I = lambda *p: d.area('~', *p); G = lambda *p: d.area('"', *p, on='.')
# ---- the trench, the bank and the trench again: what the road needs and not a yard more
R((-1, 33), (111, 33), (111, 42), (-1, 42)); R((79, 32), (111, 32), (111, 34), (79, 34))
# ---- north of it.  The turn-out and the ledge the ice block went off; the picket's corner; the cross; the look-out over the deep cut
R((24, 34), (25, 28), (26, 23), (31, 23), (33, 28), (35, 31), (36, 34)); R((17, 16), (20, 12), (27, 11), (30, 14), (30, 20), (26, 20), (22, 19), (18, 19)); R((36, 34), (38, 28), (45, 28), (46, 31), (47, 34))
R((60, 34), (62, 29), (63, 24), (63, 16), (72, 16), (73, 21), (72, 25), (76, 29), (79, 34)); R((87, 26), (87, 21), (89, 15), (94, 14), (96, 17), (93, 21), (91, 26))
# ---- south of it.  The pond; the yard across the gorge, and the road to Snowbriar; the hollow under the big hill
R((14, 43), (35, 43), (34, 49), (31, 54), (25, 57), (18, 56), (14, 51)); R((49, 43), (78, 43), (80, 48), (88, 48), (88, 53), (80, 55), (74, 57), (62, 57), (57, 55), (51, 56), (48, 50))
# ---- ice: the pond; the tarn, that nobody cuts because nobody can get a sledge to it; and the beck out of it, down past the road and off south
I((17, 47), (21, 45), (29, 45), (32, 47), (31, 51), (26, 54), (20, 54), (16, 51)); I((46, 3), (52, 1), (59, 2), (62, 5), (60, 8), (57, 10), (57, 14), (52, 14), (51, 9), (47, 7)); I((52, 19), (57, 19), (57, 23), (56, 28), (56, 44), (51, 44), (51, 28), (52, 24)); d.run('~', 5, (53, 42), (50, 44), (47, 47), (46, 51), (45, 56), (42, 62), (38, 72))
# ---- the road
d.run('_', 2, (-3, 36), (113, 36)); d.run('_', 2, (7, 40), (103, 40)); d.run('_', 2, (2, 36), (3, 38), (7, 40)); d.run('_', 2, (103, 40), (106, 38), (108, 36)); d.run('_', 4, (-3, 36), (1, 36)); d.run('_', 4, (109, 36), (113, 36))
d.run('_', 3, (28, 34), (28, 24), off='~'); d.run('_', 3, (28, 19), (27, 16), (23, 17), off='~'); d.run('_', 4, (67, 17), (67, 40), off='~'); d.run('_', 4, (67, 44), (67, 54), off='~'); d.run('_', 3, (64, 49), (57, 49), off='~'); d.run('_', 3, (89, 33), (89, 20), (91, 17), off='~'); d.run('_', 4, (27, 44), (27, 46), off='~')
# ---- grass, in under the hills
G((25, 28), (27, 25), (27, 34), (24, 34)); G((30, 27), (34, 30), (36, 34), (31, 34)); G((17, 14), (20, 12), (26, 12), (24, 15), (19, 18)); G((60, 34), (62, 30), (64, 27), (64, 34)); G((72, 27), (76, 30), (78, 34), (72, 34))
G((14, 44), (19, 44), (16, 48), (15, 52), (14, 51)); G((26, 54), (32, 50), (34, 47), (33, 53), (28, 57), (23, 56)); G((57, 51), (64, 51), (64, 55), (61, 57), (57, 55)); G((72, 45), (78, 45), (80, 49), (76, 51), (72, 49)); G((76, 52), (87, 49), (88, 53), (79, 55), (74, 56)); G((57, 44), (64, 44), (64, 47), (60, 46)); G((91, 15), (94, 14), (95, 17), (93, 21), (92, 19))
d.area('r', (-1, 38.6), (3, 38.6), (3, 40), (6, 40), (5, 42), (-1, 42), on='.')
COVER = d.text(); KEY = dict(r='tg_gold')
h = Sketch(110, 70, 52, rock('ice'), "0-69| 3", COVER, KEY, wood=['x_pine_snow', 'x_tree_snow', 'x_pine_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
h.ridges = True
def up(n, *p): h.raise_(n, Canvas(110, 70, '.').area('#', *p))
def low(*p): h.ht[Canvas(110, 70, '.').area('#', *p)] = 0
# ---- the folds.  They all lie the same way, from the north-east to the south-west, and the road goes across them.  The one you come in through:
up(6, (4, -1), (53, -1), (51, 9), (48, 16), (46, 22), (47, 28), (36, 28), (34, 25), (32, 23), (25, 23), (23, 28), (20, 32), (12, 32), (11, 33), (7, 33), (5, 30.4), (5.6, 25), (4, 18), (4.8, 10), (3.4, 4)); up(6, (3.4, 43.6), (5, 42), (12, 42), (11, 48), (8.6, 55), (5.4, 55.6), (4, 50)); up(9, (9, -1), (24, -1), (15, 5), (12, 11.4), (9.4, 14), (8.6, 8), (9.6, 3))
# the one the picket is camped under, that comes out again on the other side of the road between the pond and the gorge
up(6, (36, 42), (46, 42), (45, 46), (41, 54), (36, 62), (32, 71), (24, 71), (31, 60), (35, 52)); up(7, (38, 45), (43, 45), (40, 53), (34, 63), (30, 71), (27, 71), (32, 61), (36, 52))
# the one with the Cross in the saddle of it
up(6, (50, -1), (111, -1), (111, 31), (104, 31), (102, 32), (80, 32), (78, 29), (74, 24), (62, 24), (61, 27), (60, 20), (59, 16), (49, 16))
# and the big one: another three on top, drawing back from the edge as it goes east
up(11, (101, -1), (111, -1), (111, 22), (104, 22), (102.4, 17), (103, 9)); up(7, (104, -1), (111, -1), (111, 27), (106, 27), (104, 25)); up(9, (82, -1), (111, -1), (111, 24), (97, 24), (95, 29), (81, 29), (79, 24), (77, 18), (79, 9)); up(6, (90, 42), (103.6, 42), (106, 45), (105.4, 52), (106.6, 59), (105.6, 65), (106.4, 71), (84, 71), (87, 62), (90, 54)); up(9, (97, 49), (100.6, 48), (101.4, 55), (100.6, 62), (101.6, 71), (91, 71), (94, 60)); up(5, (78, 42), (91, 42), (91, 48), (80, 48))
# ---- and what's lower than the road
low((13, 44), (35, 44), (34, 50), (30, 58), (24, 71), (7, 71), (10.6, 60), (12.6, 50)); low((48, 44), (77, 44), (79, 49), (89, 49), (89, 55), (86, 63), (83, 71), (34, 71), (38, 62), (43, 54), (45, 48)); low((52, 19), (57, 19), (57, 23), (56, 28), (56, 46), (51, 46), (51, 28), (51, 23))
h.settle()
for x, y in h.roles(): h.wet[y, x] = False                                                             # no ice lying on a face
h.flight(25, 41, 4, 3, 'ice'); h.flight(65, 41, 4, 3, 'ice'); h.flight(27, 20, 3, 3, 'ice'); h.flight(65, 21, 4, 3, 'ice'); h.flight(88, 26, 3, 6, 'ice')
def put(z, x, y, t): h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- the fall at the head of the gorge: six lines of rock, and it goes past the end of the sleepers
for y, r in ((14, -1), (15, 0), (16, 1), (17, 2), (18, 0), (19, 3)):
    for x, c in ((52, 0), (53, 1), (54, 2), (55, 1), (56, 3)):
        if r < 0: put(2, x, y - 1, 19290 + c)
        put(0, x, y, h.water if y == 19 else 10395); put(1, x, y, 19294 + 4 * max(r, 0) + c); put(2, x, y, 0)
# ---- the trestle: the whole road, both lanes, on birch logs
for x in range(48, 59):
    for y in range(34, 41): put(0, x, y, h.water); put(1, x, y, (4280 if y in (34, 37) else 4288) + (0 if x == 48 else 2 if x == 58 else 1)); put(2, x, y, 0)
h.clear(48, 34, 58, 40)
for x in range(48, 59): put(2, x, 33, 4272 if x == 48 else 4274 if x == 58 else 4273); put(2, x, 41, 4296 if x == 48 else 4298 if x == 58 else 4297)                 # the long beams, north and south, that the sleepers are pinned to
for x in range(51, 56): put(0, x, 41, h.water); put(1, x, 41, 4297); put(2, x, 41, 505)
for x in (48, 49, 50, 56, 57, 58): put(1, x, 41, 4296 if x == 48 else 4298 if x == 58 else 4297); put(2, x, 41, 505)
P(('nt_birch_v', 51, 42), ('nt_birch_v', 53, 42), ('nt_birch_v', 55, 42))
# ---- the pond, cut in rows
LEAD, DEEP = RC.vauto('rejuvenation', 'KristilineWatersFrozen', 0), RC.vauto('reborn', 'Still water snow', 0)
def slot(x0, y0, x1, y1):
    m = h.box(x0, y0, x1, y1); s = shapes(m)
    for y, x in np.argwhere(m): put(0, x, y, h.water if s[y, x] else DEEP); put(1, x, y, LEAD + int(s[y, x]) if s[y, x] else 0); put(2, x, y, 0)
slot(20, 46, 29, 48); slot(19, 50, 25, 51)
P(*[('cr_clear_t', x, y) for x, y in ((26, 49), (27, 49), (28, 49), (22, 43), (23, 43), (22, 44), (30, 43))]); P(('hb_crane', 32, 42), ('fw_sled', 20, 44), ('fw_crack0', 22, 52), ('fw_crack1', 26, 52))
# ---- the picket: one lane shut
h.house('kf_flat', 41, 30); P(('fw_wood', 44, 30), ('fw_wood', 44, 31), ('fw_brazier', 37, 32), ('fw_brazier', 45, 32), ('fw_ban_i', 38, 29), ('pf_barricade', 45, 35), ('pf_barricade', 45, 36), ('pf_logbench', 35, 33))
# and what's behind it, as far back as the trees: block, sledge, horse
P(('cr_clear_t', 36, 35), ('fw_sled', 37, 36), ('cr_clear_t', 29, 35), ('fw_sled', 30, 36), ('cr_clear_t', 21, 34), ('fw_sled', 22, 35))
# ---- where one went over the edge, last winter or the one before
P(('cr_clear_t', 21, 14), ('fw_sled', 18, 17), ('fw_drift0', 20, 18), ('fw_drift1', 23, 15))
# ---- Sawyer's Cross
# the north gate is the Thane's.  A wall from wood to wood, a square tower at each end, two doors and no way round
def stone(n, r, x, y, *cs):
    for i, c in enumerate(cs): h.raws.append((2, x + i, y, max(K.STAMPS['stw_' + n]['layers'][q][r][c] for q in range(3))))
h.put('stw_tower_sq', 60, 12); h.put('stw_tower_sq', 71, 12); h.raws += [(1, x + i, y, 7973) for x in (60, 71) for i in (0, 1, 2) for y in (12, 13, 14)]
stone('wall_m', 0, 63, 13, *[0] * 8)
for y, q in ((14, 1), (15, 1), (16, 2)): stone('wall_m', q, 63, y, 0); stone('wall_m', q, 70, y, 0)
for x in (64, 67):
    for q in (0, 1, 2): stone('gate_door', q, x, 14 + q, 0, 1, 2)
h.raws += [(1, x, 16, max(K.STAMPS['stw_gate_door']['layers'][q][2][1] for q in range(3))) for x in (65, 68)] + [(2, x, 16, 505) for x in (65, 68)]                          # barred
h.clear(60, 12, 73, 16); P(('fw_ban_i', 63, 17), ('fw_ban_i', 70, 17), ('fw_wood', 73, 17))
# the south gate is the Queen's.  The bride's arch, and a hedge either side of it three bushes deep; it met in the middle two summers ago
P(('arch_rose', 65, 53))
BUSH = [[[max(int(K.STAMPS['nt_azalea%d' % n]['layers'][k][j][i]) for k in range(3)) for i in (0, 1)] for j in (0, 1)] for n in range(3)]
def briar(z, *q):
    """one bush at each place, by hand: which of the three, and where"""
    h.raws.extend((z, x + i, y + j, BUSH[n][j][i]) for n, x, y in q for i in (0, 1) for j in (0, 1))
h.clear(59, 55, 76, 58); h.raws += [(0, x, y, K.P1('wf_g00')) for x in range(60, 75) for y in (56, 57)]
briar(1, (0, 59, 55), (1, 61, 55), (2, 63, 55), (1, 65, 55), (0, 67, 55), (2, 69, 55), (1, 71, 55), (0, 73, 55), (1, 59, 57), (0, 61, 57), (0, 63, 57), (2, 65, 57), (1, 67, 57), (0, 69, 57), (2, 71, 57), (1, 73, 57), (2, 75, 56))
briar(2, (0, 60, 56), (2, 62, 56), (1, 68, 56), (0, 70, 56), (2, 72, 56), (1, 74, 56), (1, 60, 54), (0, 70, 54), (1, 72, 54))
h.put('kf_tree', 73, 25)
P(('pf_signpost', 68, 16), ('pf_signpost', 68, 53), ('pf_signpost', 74, 33), ('pf_signpost', 8, 33), ('pf_signpost', 83, 31), ('fw_stone', 64, 33), ('fw_stone', 69, 33), ('fw_stone', 64, 37), ('fw_stone', 69, 37))
# ---- the yard: hay, a shed, and the sledges that aren't going anywhere either
P(('hb_shed', 63, 51), ('pf_hayrick', 61, 52), ('pf_hayrick', 59, 45), ('fw_sled', 57, 47), ('fw_sled', 54, 51))
# ---- the deep cut: what comes off the wall in a thaw; and the seat at the top
P(('x_boulder_ice', 97, 32), ('x_boulder_ice', 104, 32), ('x_boulder_ice', 99, 33), ('pf_logbench', 91, 22))
for x in (62, 64, 66, 68, 70): h.tree('x_pine_snow', x, 8)                                               # the wood comes up to the back of the gate
# ---- who lives here
L = h.life
# the strike
L('MUDSDALE', 40, 36, 'sleeps', face='right', why='the front of the queue: lay down in the shafts when the barrier came across, and has decided it likes it'); L('MUDSDALE', 33, 36, 'sleeps', face='right', why='second in the queue'); L('MUDBRAY', 25, 35, 'stands', face='right', why='third, its first winter in harness, and cannot see what the matter is')
L('PAWMO', 38, 34, 'stands', face='left', why='has come out in sympathy, and for the fire')
# the pond
L('SEEL', 22, 47, 'swims', [(27, 47)], face='right', why='up and down the long cut; it is the only stretch of open water between here and the sea'); L('BERGMITE', 29, 50, 'stands', face='down', why='standing in the row with the blocks, hoping to be left alone'); L('BERGMITE', 24, 44, 'sleeps', face='left', why='was loaded once by mistake, got as far as Ebbmouth, and has come back')
# the ridge between the lanes
L('LINOONE_1', 101, 37, 'walks', [(76, 37)], face='left', why="can't turn at a run. This is the only road in the country that was made for it")
# the Cross: the deer had it first
L('SAWSBUCK_3', 67, 31, 'walks', [(67, 46)], face='down', why='down to the hollow in the evening and back up in the morning, by the way her grandmother went, and the sledges stop for her'); L('DEERLING_3', 66, 29, 'walks', [(66, 44)], face='down', why='behind her'); L('DEERLING_3', 71, 34, 'bolts', face='left', why='hers, and has not made up its mind about the road')
# the trestle
L('GURDURR', 57, 44, 'stands', face='left', why='looks at the legs of the trestle every day. So far, so good'); L('WATTREL', 53, 30, 'flies', [(54, 22), (52, 44), (47, 54), (52, 40)], face='down', why='up the gorge, under the road, down the other side'); L('WATTREL', 48, 52, 'flies', [(53, 42), (54, 24), (53, 33)], face='up', why='after the first one')
# the ledge
L('CRABOMINABLE', 22, 17, 'stands', face='up', why="there's something in that block, and it means to have it out")
# the deep cut
L('EXCADRILL', 95, 33, 'stands', face='right', why='would like it known that he could have done the whole cutting in a fortnight'); L('DRILBUR', 102, 34, 'grazes', face='left', why='his, clearing up what comes down')
L('ABOMASNOW', 92, 17, 'sleeps', face='down', why='at the top of the stair, with its back to the view'); L('SNOVER', 90, 15, 'stands', face='right', why='pretending to be a small tree'); L('SNOVER', 93, 19, 'stands', face='left', why='pretending to be a different small tree')
# ---- along the edge the trees are the next map's: its kinds, in its rows, so that it's one wood
def edge_wood(*strips):
    """(squares, trees, pitch, lean, at) for each edge; everything else keeps this map's own wood"""
    names, pitch, lean, at = h.woods; free = ~np.any([m for m, *_ in strips], axis=0); h.deepwood(names, pitch, lean, at, where=h.wild & free)
    for m, v in h.others: h.deepwood(v, pitch, lean, at, m & ~h.cleared & free); h.wild |= m & ~h.cleared
    for m, *w in strips: h.deepwood(*w, where=h.wild & m)
    h.woods = None
X = np.ones((70, 1), int) * np.arange(110); edge_wood((X < 4, ['x_tree_snow', 'x_tree_snow', 'x_pine_snow'], (3, 2), (1, 0), (1, 0)))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
