"""Verdance, the Market Terraces (280).
What it is: a garden that turned into a city, and now it's turning back.  The roses have got out of the Queen's garden and come down the hill: over the High Street, over the high wall, across the
footbridge, and as far as the stall of the one florist left, who can't give them away.
The big thing: that slide of roses, from the top right-hand corner down to the market square, across a hill built in steps.  The river cuts the hill in two and the city's never got over it: north of it, steps, stone
and the Queen; south of it, the market; and south-west, where the paving stops, the ones who keep it all watered.
WHAT IT'S BUILT OF (Briar, 2027-01-02).  The wood it stands in.  You can tell how long ago each part was built by what they did with the tree:
  the Close and the Bridleway, the first of it, in whole dark logs under slate, the way you'd build if you were still clearing the ground: the church is a log lodge with round windows like cut trunks, and the stone
  tower beside it gets a ring every hundred years.  Under it the coaching inn, two hundred years of lean-tos in black timber, with its back to the bank;
  the market and Glasshouse Street, when there were sawmills: sawn boards, wood tiles, green plaster, a big round door; and at the far end the first green barrel roof, which is where the Glasshouse Ward starts;
  the High Street, four tall houses in slate that don't show a stick of wood and would rather you didn't bring it up;
  the Rootward end, where they never got timber: thatch, mud and whatever holds it up.
  The city's wall is tan stone off the river; the Queen's is white, cut out of her own hill.
ITS OWN BUILDING: the Growers' Hall (mm17), the biggest roof in the city, on your left as soon as you're in at the Kingsgate.  Everything anybody grows here is carried in at that door and weighed before it's sold.
Who lives here: bees that can't keep up; a Scyther that cuts the same path every morning; things that live on what rots, in a city where nothing does.
The small places: the churchyard, where nobody's bunch of flowers has died in three hundred years and they've run out of room; the heap of leaves that won't turn, and the ones waiting for it; the florist; the
kitchen beds at the Rootward end, dug every year and never come up; the lantern lane under the terrace wall; the inn's yard with the horses in it.
Heights: 0 the river and the gate, 2 both banks, 4 and 7 the church's hill, 5 and 8 the Queen's."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(104, 88, '#'); A = lambda *p: d.area('.', *p)
# ---- the Queen's side is all blossom behind its walls
d.area('&', (46, -1), (105, -1), (105, 52), (96, 49), (80, 48), (62, 44), (47, 38))
# ---- the Close
A((5, 17), (9, 15), (25, 15), (33, 16), (34, 24), (31, 32), (4, 32), (4, 24))
# ---- the street below it, the lane up from the Bridleway, the Bridleway
A((3, 35), (22, 35), (22, 42), (3, 42)); A((20, 36), (37, 36), (40, 42), (20, 43)); A((1, 36), (6, 36), (6, 48), (-1, 48), (-1, 44), (1, 44)); A((-1, 41), (38, 41), (48, 39), (55, 39), (56, 42), (66, 43), (66, 47), (56, 48), (48, 49), (-1, 49))
# ---- the High Street and the garden above it
A((50, 26), (98, 28), (98, 38), (88, 40), (66, 41), (48, 37)); A((53, 10), (96, 10), (98, 22), (93, 27), (60, 25), (53, 24))
# ---- the low town, from the river to the wall
A((4, 57), (14, 57), (30, 56), (48, 56), (58, 53), (70, 52), (82, 54), (94, 57), (100, 60), (104, 64), (104, 70), (100, 73), (101, 79), (92, 80), (84, 82), (60, 81), (44, 82), (30, 82), (18, 81), (6, 82), (5, 77), (-1, 77), (-1, 73), (4, 72))
# ---- the Briarwater
d.run('~', 6, (112, 55), (102, 55), (94, 53), (84, 50), (72, 49), (62, 50), (54, 52), (46, 53), (34, 53), (24, 53), (14, 54), (-6, 53))
# ---- the Queen's Way: the gate, the steps, round the brick house and over the bridge, the bridgehead, the steps, the High Street, the steps, the carriage ring, the hall
W = dict(off='~')
d.g[87, 33:40] = '.'
d.run('_', 4, (37, 90), (37, 79)); d.area('_', (34, 74), (41, 74), (42, 76), (42, 79), (40, 81), (35, 81), (33, 79), (33, 76)); d.area('.', (36, 76), (39, 76), (39, 79), (36, 79)); d.run('_', 5, (37, 75), (37, 69), (40, 67), (45, 63), (45, 55), **W); d.area('_', (36, 47), (42, 47), (42, 43), (56, 42), (64, 42), (64, 45), (57, 48), (50, 49), (36, 49), **W); d.run('_', 5, (59, 43), (59, 35)); d.run('_', 3, (51, 35), (94, 35)); d.run('_', 5, (76, 34), (76, 22))
d.area('_', (68, 6), (74, 6), (74, 10), (68, 10)); d.area('_', (69, 10), (74, 10), (74, 12), (79, 15), (79, 21), (76, 24), (67, 24), (64, 21), (64, 15), (69, 12)); d.area('.', (69, 14), (74, 14), (76, 16), (76, 20), (74, 21), (69, 21), (67, 20), (67, 16))
# ---- the streets: the Bridleway, the Close's, the market, Glasshouse Street, the lane under the wall
d.run('=', 3, (-3, 46.5), (36, 46.5), **W); d.run('=', 2, (3, 38.5), (19, 38.5)); d.run('=', 3, (17.5, 46), (17.5, 27)); d.run('=', 3, (3.5, 46), (3.5, 38)); d.area('=', (9, 26), (25, 26), (25, 28), (9, 28))
d.area('=', (54, 66), (75, 66), (76, 71), (55, 72), **W); d.run('=', 3, (44, 68), (60, 68), **W); d.run('=', 3, (74, 65.5), (92, 65.5), (98, 66.5), (108, 66.5)); d.run('=', 3, (98.5, 66), (98.5, 76)); d.run('=', 3, (98, 75.5), (42, 75.5))
# ---- the lanes to Rootward, that nobody ever paved; and the path the Scyther cuts
d.run('+', 3, (33, 75.5), (28, 75.5), (16, 74.5), (4, 75), (-4, 75)); d.run('+', 3, (35, 66.5), (30, 64.5), (20, 65.5), (6, 65.5), **W); d.run('+', 3, (63.5, 54), (63.5, 57), (61.5, 60), (61.5, 66), **W)
# ---- a path to every door
d.area('=', (6, 26), (10, 26), (10, 28), (6, 28)); d.area('=', (49, 65), (52, 65), (52, 68), (49, 68)); d.area('=', (69, 61), (72, 61), (72, 67), (69, 67)); d.area('_', (38, 63), (41, 63), (41, 66), (38, 66))
d.area('+', (7, 62), (10, 62), (10, 65), (7, 65)); d.area('+', (15, 72), (18, 72), (18, 75), (15, 75))
# ---- the roses: B you can't get through, r and p up to your knees
B = lambda *p: d.area('B', *p, on='.&p')
d.area('p', (53, 10), (67, 10), (65, 15), (65, 21), (72, 26), (74, 33), (64, 33), (64, 28), (54, 25), on='.&'); d.area('p', (62, 37), (75, 37), (76, 40), (72, 46), (63, 46), (63, 41), on='.&'); d.area('p', (56, 55), (69, 53), (69, 61), (68, 66), (56, 67), (55, 62), on='.')
B((54, 11), (62, 10), (64, 12), (62, 16), (63, 21), (67, 25), (72, 28), (72, 33), (66, 33), (64, 27), (57, 25), (53, 20)); B((64, 37), (73, 37), (74, 41), (71, 43), (64, 42)); B((65, 45), (71, 45), (72, 48), (65, 48)); B((58, 55), (68, 53), (68, 58), (66, 64), (60, 65), (57, 62), (58, 58))
# ---- box hedge: along the churchyard, round the shut end of the High Street, under the wall
for y, x0, x1 in ((30, 25, 31), (31, 25, 30), (37, 79, 84), (37, 88, 95), (67, 78, 92), (64, 35, 38), (63, 69, 69), (48, 7, 13), (48, 28, 34), (63, 97, 101), (62, 96, 101)):
    for x in range(x0, x1 + 1):
        if d.g[y, x] == '.': d.g[y, x] = 'h'
# ---- what's left of the moat, inside the wall, and nobody's had the heart to tell the Ducklett
d.area('~', (75, 79), (80, 78), (89, 78), (94, 80), (91, 82), (82, 82), (77, 81), on='.#')
COVER = d.text()
KEY = dict(p='tg_pink', r='tg_red', v='tg_violet')
h = Sketch(104, 88, 53, rock('chalk'), "0-87| 0", COVER, KEY, wood=['tr_oak'], wood2={'&': ['nt_blossom', 'tr_pink', 'nt_blossom']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
# ---- the lie of it
mass(h, 0, 2, (-9, -9), (112, -9), (112, 53), (100, 52), (92, 50), (82, 47), (70, 47), (66, 48), (62, 49), (55, 50), (48, 51), (24, 51), (12, 52), (0, 51), (-9, 51))
mass(h, 0, 2, (-9, 55), (0, 55), (14, 56), (30, 55), (48, 55), (56, 53), (66, 52), (74, 52), (84, 54), (94, 57), (103, 59), (112, 59), (112, 70), (75, 70), (75, 74), (42, 74), (42, 72), (33, 72), (33, 70), (-9, 70))
mass(h, 2, 2, (-9, -9), (41, -9), (42, 6), (40, 14), (41, 22), (39, 30), (38, 37), (23, 37), (22, 42), (-9, 42)); mass(h, 4, 3, (-9, -9), (37, -9), (38, 6), (36, 14), (37, 22), (35, 30), (34, 35), (-9, 35))
mass(h, 2, 3, (112, -9), (45, -9), (46, 12), (45, 22), (47, 30), (47, 40), (56, 40), (56, 42), (63, 42), (69, 43), (72, 44), (84, 45), (96, 45), (100, 48), (112, 48)); mass(h, 5, 3, (112, -9), (48, -9), (50, 12), (49, 20), (51, 26), (62, 26), (68, 27), (84, 27), (92, 28), (100, 30), (112, 30))
h.ridges = True; h.settle(); h.wet &= h.ht == 0
for x, y, w, n in ((2, 40, 3, 2), (16, 40, 3, 2), (16, 32, 3, 3), (57, 39, 5, 3), (74, 24, 5, 3), (35, 70, 5, 2), (97, 68, 3, 2)): h.flight(x, y, w, n, 'chalk')
# ---- the two bridges: the Queen's in stone, wide enough for a carriage; the footbridge in planks
PALE = themes.TINT['street_pale'][0]
def deck(x0, x1, y0, y1):
    m = np.zeros((h.H, h.W), bool); m[y0 - 1:y1 + 2, x0:x1 + 1] = True; s = shapes(m)
    h.clear(x0, y0, x1, y1); h.raws += [(z, x, y, int(PALE + s[y, x]) if z == 0 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
deck(43, 47, 49, 57); h.raws += [(z, x, 48, int(PALE) if z == 1 else 0) for x in range(43, 48) for z in (1, 2)]; h.planks(62, 45, 64, 53, 'pier')
RAIL = [max(K.STAMPS['stw_wall_v2']['layers'][z][r][0] for z in range(3)) for r in range(3)]
for x in (43, 48): h.raws += [(2, x, y, RAIL[0 if y < 56 else y - 55]) for y in range(49, 58)]                   # and a parapet either side of hers, so four can walk abreast and nobody can step round whoever's holding it
# ---- the city's wall, tan, four courses; and the Queen's, white, three.  Nobody gets round either
def curtain(x0, x1, y, tone, rows):
    for x in range(x0, x1 + 1):
        for j, r in enumerate(rows): h.bit('st%s_wall_m' % tone, 0, r, (x, y + j))
    h.clear(x0, y, x1, y + len(rows) - 1)
curtain(0, 33, 82, 't', (0, 1, 1, 2)); curtain(40, 103, 82, 't', (0, 1, 1, 2)); curtain(52, 66, 7, 'w', (0, 1, 2)); curtain(75, 103, 7, 'w', (0, 1, 2))
# the Kingsgate: two round towers, and a flat arch over the road, as wide as the road
for x, c in zip(range(34, 40), (0, 1, 2, 2, 3, 4)):
    h.bit('stt_bridge_land', 0, 0, (x, 82))
    for r in (0, 1, 2): h.bit('stt_arch_wide', c, r, (x, 83 + r))
h.clear(34, 82, 39, 85); h.put('stt_tower_round', 31, 80); h.put('stt_tower_round', 40, 80)
for x in (10, 52, 84): h.put('stt_bastion', x, 82)
for x in (22, 69, 98): h.put('stt_tower_round', x, 80)
# the Queen's gate: the same in white, six wide, a course higher than the wall either side
for x, c in zip(range(67, 75), (0, 1, 2, 2, 2, 2, 3, 4)):
    h.bit('stw_wall_m', 0, 0, (x, 6))
    for r in (0, 1, 2): h.bit('stw_arch_wide', c, r, (x, 7 + r))
h.clear(67, 6, 74, 9); h.put('stw_tower_round', 64, 4); h.put('stw_tower_round', 75, 4); h.put('stw_tower_round', 52, 4); h.put('stw_tower_round', 86, 4); h.put('stw_tower_round', 99, 4)
# ---- the houses
h.put('stt_tower_step', 14, 12)                                                   # the church's steeple, up behind the gable: a ring to a century
for n, x, y in (('tl3', 16, 25), ('tl0', 8, 25),                                                                                       # the Close
                ('tl4', 5, 36), ('tl1', 13, 37), ('tl0', 10, 44), ('sh_inn', 24, 44), ('tl2', 35, 44),                 # the lane, and the Bridleway: the map-seller, the inn, its stable
                ('dp82', 53, 33), ('dp63', 60, 33), ('dp82', 82, 33), ('dp63', 87, 33), ('dp82', 92, 33),                                # the High Street
                ('mm17', 28, 73),                                                                                      # the Growers' Hall
                ('hg59', 8, 62), ('hg60', 15, 64), ('hg61', 23, 63), ('hg63', 8, 73), ('hg56', 16, 72),                # the Rootward end: the one with two pipes is the potter's
                ('mm20', 39, 63), ('ap_pcred', 50, 65), ('gl_martblue', 70, 60), ('mm18', 77, 63), ('mm20', 84, 62), ('mm231', 93, 63),       # the Queen's Way, the market, Glasshouse Street
                ('gl_flat1', 77, 73), ('ap_diner', 85, 73), ('gl_cottage', 91, 73)): h.house(n, x, y)                 # the lane under it: the baker, the tavern, the herbalist
DOORS = {(7, 37): (5, 36), (22, 37): (13, 37), (14, 44): (10, 44), (29, 44): (24, 44), (26, 44): (35, 44), (52, 33): (53, 33), (83, 33): (60, 33), (91, 33): (82, 33), (13, 37): (87, 33), (34, 44): (92, 33), (8, 73): (28, 73),
         (76, 73): (8, 62), (24, 72): (15, 64), (23, 64): (23, 63), (18, 73): (8, 73), (78, 63): (16, 72), (93, 63): (39, 63), (13, 73): (77, 63), (83, 63): (84, 62), (40, 63): (93, 63), (20, 44): (77, 73), (95, 73): (85, 73), (79, 73): (91, 73)}
WAIVE = ((22, 38), (26, 38), (14, 64), (24, 73), (30, 74))                                 # the doorsteps of four houses that are gone: the inn, a thatched house and the Growers' Hall stand on them now
# ---- the roses, square by square: a left end, a right end, thick in between; over a wall they hang
STARS = {(56, 13), (60, 12), (58, 17), (55, 20), (61, 22), (59, 15), (64, 25), (67, 29), (70, 30), (68, 32), (69, 28), (67, 39), (70, 41), (68, 45), (71, 38), (66, 46), (59, 57), (66, 54), (67, 57), (59, 60), (65, 61), (64, 63), (59, 63), (57, 22), (69, 47)}
rose = (h.c == 'B') & ~h.wet; lips = h.roles()
for y, x in np.argwhere(rose):
    x, y = int(x), int(y); l, r = not rose[y, x - 1], not rose[y, x + 1]; s = 16 if (x, y) in STARS else 0; ts = [5608 + s] if l else [5611 + s] if r else [5609 + s, 5610]
    if (x, y) in lips: h.raws.append((2, x, y, ts[0]))
    else: h.tile(ts[0], (x, y)); len(ts) > 1 and h.tile(ts[1], (x, y))
    if not rose[y + 1, x] and (x, y + 1) in lips: h.raws.append((2, x, y + 1, 5617 + x % 2))
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
RED_, BLUE_, GREEN_, WHITE_, PINK_, GOLD_, MAUVE_ = 4933, 4939, 4940, 4941, 5639, 5638, 5646
# ---- the Queen's garden.  This side of the ring they can still keep up with it: four beds, one colour to a bed, box all round, and the nearest one's started to go
def bed(x0, y0, x1, y1, t, *gaps):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if (x, y) in gaps: continue
            h.tile((4852 if x == x0 else 4854 if x == x1 else 4853) if y in (y0, y1) or x in (x0, x1) else t, (x, y))
walks = np.zeros((88, 104), bool); walks[15:18, 79:97] = True; walks[10:24, 87:90] = True; h.road(('auto', 'Gravel(G)', 'rejuvenation'), walks)
bed(80, 11, 86, 14, WHITE_); bed(90, 11, 95, 14, BLUE_); bed(80, 18, 86, 22, RED_, (80, 19), (80, 20), (80, 21), (80, 22), (81, 22), (82, 22)); bed(90, 18, 95, 22, GOLD_)
put(('lm_statue', 87, 9), ('lm_fountain', 69, 15), ('pf_signpost', 68, 10), ('pf_stonebench', 87, 23), ('lm_planter', 95, 16), ('pf_lantern', 66, 11), ('pf_lantern', 78, 11)); h.tile(PINK_, (80, 20), (80, 21), (81, 22), (80, 22), (79, 21), (81, 23)); h.tile(RED_, (68, 17), (68, 18), (75, 17), (75, 18))
# ---- the High Street
put(('pf_lantern', 57, 31), ('pf_lantern', 64, 31), ('pf_lantern', 95, 31), ('pf_stonebench', 86, 38), ('pf_stonebench', 55, 37), ('topiary', 50, 31), ('topiary', 63, 31), ('topiary', 79, 31)); h.tile(PINK_, (66, 34), (69, 35), (67, 36), (71, 34), (72, 36), (70, 36)); tree('nt_blossom', (97, 32), (51, 24))
# ---- the Close: the churchyard.  Whatever you put on a grave here is still there when they put you next to it
for x, y, k in ((26, 19, 0), (28, 18, 1), (31, 19, 0), (25, 22, 1), (28, 22, 0), (30, 22, 0), (32, 23, 1), (27, 25, 1), (30, 26, 0), (26, 28, 0), (28, 29, 1), (31, 28, 1)): h.tile((672, 673)[k], (x, y - 1)); h.tile((680, 681)[k], (x, y))
h.tile(WHITE_, (26, 20), (27, 20), (28, 19), (29, 19), (31, 20), (32, 20), (28, 23), (28, 24), (30, 23), (27, 26), (28, 26), (31, 29)); h.tile(PINK_, (25, 20), (25, 23), (26, 23), (31, 23), (32, 24), (30, 27), (30, 20), (29, 26)); h.tile(BLUE_, (27, 19), (31, 24), (29, 23), (27, 23), (31, 27), (29, 27), (26, 26), (27, 28)); h.tile(GOLD_, (30, 24), (29, 24), (29, 28), (26, 24)); h.tile(RED_, (30, 19), (32, 21), (27, 27))
put(('pf_signpost', 19, 26), ('topiary', 12, 23), ('topiary', 20, 23), ('pf_well', 22, 22), ('pf_stonebench', 9, 29), ('hb_shed', 5, 16), ('hb_barrel2', 7, 17), ('nt_log', 8, 18)); tree('tr_pine2', (4, 23), (12, 18), (21, 18), (23, 15), (24, 25), (12, 30), (21, 30), (24, 31), (19, 31))
# ---- the street over the roofs, and the Bridleway under it
put(('pf_lantern', 19, 34), ('pf_signpost', 5, 43), ('pf_lantern', 15, 42), ('pf_hayrick', 38, 45), ('hb_barrel2', 14, 43), ('pf_wagon', 12, 47)); h.tile(MAUVE_, (6, 42), (6, 43)); tree('tr_oak', (35, 38), (41, 41), (0, 42))
h.fence(18, 25, 48)
# ---- the bridgehead: two stalls under the wall with somebody in the gap between, a fire, the bricks
put(('pf_stall0', 48, 40), ('pf_stall3', 52, 40), ('fw_brazier', 55, 43), ('pf_lantern', 42, 42)); h.tile('wr_sandbags', (50, 42), (49, 42))
# ---- the market
put(('pf_fountain', 65, 67), ('pf_stall2', 60, 69), ('pf_stall4', 71, 69), ('pf_stall1', 54, 65), ('pf_planter0', 63, 70), ('pf_planter1', 60, 71), ('pf_planter2', 62, 71), ('pf_lantern', 53, 69), ('pf_lantern', 72, 61), ('pf_logbench', 48, 71), ('pf_logbench', 51, 71), ('hb_boxes', 45, 70)); h.tile(PINK_, (58, 67), (60, 66), (57, 68)); h.tile(RED_, (60, 68), (61, 68)); h.tile(WHITE_, (62, 68), (63, 69))
# ---- behind the Center
put(('hb_washline', 49, 57), ('hb_barrel2', 54, 62)); tree('tr_oak', (54, 58), (35, 61), (36, 57), (39, 55)); put(('hb_crates4', 33, 64))
# ---- Glasshouse Street
put(('sh_crates', 87, 61), ('pf_planter3', 80, 63), ('pf_lantern', 97, 61), ('pf_lantern', 102, 61), ('pf_lantern', 88, 71), ('hb_barrels', 80, 71), ('hb_barrel2', 96, 72), ('pf_planter0', 94, 73)); tree('tr_oak', (97, 59), (101, 58), (100, 70)); h.tile(MAUVE_, (81, 60), (81, 61)); h.tile(GOLD_, (80, 61), (80, 62))
T_ = K.STAMPS['gl_tables']                                                           # the tavern's tables, out on the street in all weathers
for x, y in ((81, 74), (86, 74)):
    for i in (0, 1):
        for j in (0, 1): h.bit('gl_tables', i, j, (x + i, y + j))
# ---- the lantern lane, and the ground under the wall: pears, and the city's hives
put(('pf_stonebench', 63, 78)); tree('nt_lime2', (47, 79), (51, 80), (54, 78), (58, 80), (61, 78)); put(('hb_cask', 66, 79), ('hb_cask', 68, 78), ('hb_cask', 70, 79), ('hb_cask', 67, 80)); tree('tr_oak', (73, 80), (96, 78), (99, 80), (43, 80)); put(('nt_reed1', 76, 78), ('nt_reed1', 91, 78), ('nt_reed1', 82, 80), ('pf_logbench', 84, 77)); h.tile(MAUVE_, (65, 80), (69, 80), (71, 80)); h.tile(GOLD_, (69, 79), (65, 79))
h.tile(RED_, (36, 77), (38, 77)); h.tile(WHITE_, (36, 78), (38, 78), (36, 76), (38, 76)); put(('pf_signpost', 37, 77), ('pf_lantern', 34, 68), ('pf_lantern', 40, 68))
# ---- the Rootward end.  What runs down off all of it ends up here, and this is what it's done to the ground.  They dig three beds every spring and two shoots have come up
GREY = Canvas(104, 88, '.'); GREY.area('g', (24, 58), (30, 57), (36, 59), (35, 63), (30, 65), (26, 64), (24, 62)); GREY.area('g', (4, 59), (4, 68), (0, 72), (-2, 60)); GREY.area('g', (3, 77), (14, 77), (24, 78), (30, 77), (30, 81), (20, 82), (8, 81), (3, 80)); GREY.area('g', (16, 58), (20, 57), (21, 63), (17, 64)); GREY.area('g', (19, 70), (21, 68), (21, 74), (19, 74))
h.road(('patch', 'S_floorpatch_'), (GREY.g == 'g') & (h.c == '.') & (h.ht % 2 == 0)); BEDS = np.zeros((88, 104), bool)
for x0, y0, x1, y1 in ((26, 58, 28, 62), (31, 58, 33, 62), (7, 78, 12, 79)): BEDS[y0:y1 + 1, x0:x1 + 1] = True
h.road(('auto', 'DirtDark', 'rejuvenation'), BEDS); h.tile(5612, (27, 60)); h.tile(5613, (32, 59))
put(('pf_well', 18, 58), ('hb_washline', 12, 58), ('hb_barrel2', 12, 63), ('hb_barrel2', 20, 72), ('nt_log', 12, 72), ('hb_boxes', 22, 73), ('hb_keg', 24, 74), ('hb_keg', 25, 74), ('hb_crates4', 29, 74), ('hb_washline', 20, 78), ('hb_washline', 24, 79), ('pf_wagon', 14, 77)); tree('tr_oak', (3, 70), (33, 73), (29, 80), (3, 66))
# ---- the heap: three years of what the Scyther's cut, and it's as fresh as the day it came
for x, y in ((15, 80), (16, 80), (17, 80), (15, 81), (16, 81), (17, 81), (18, 81)): h.tile(5610, (x, y)); h.tile((5625, 5609, 5609)[(x + y) % 3], (x, y))
# ---- the roses go over the Queen's wall
for x, y in ((54, 9), (55, 9), (56, 9), (55, 8), (56, 8), (57, 9), (56, 7), (60, 9), (61, 9), (61, 8), (62, 9)): h.raws.append((2, x, y, 5610))
for x, y in ((3, 53), (5, 54), (18, 54), (19, 53), (80, 50), (82, 50), (81, 51), (100, 56)): h.tile((4836, 4837, 4844)[x % 3], (x, y)) if h.wet[y, x] else None
# ---- who lives here
L = h.life
L('SCYTHER', 63, 57, 'walks', path=((63, 60), (62, 64)), face='down', why='cuts the path from the footbridge every morning, and every evening the roses have shut it again')
L('SKIDDO', 57, 66, 'grazes', why='eats the roses from the bottom end; it has made no difference'); L('GOGOAT', 70, 63, 'stands', face='left', why='eats them from the other side')
L('COMBEE', 60, 56, 'flies', path=((66, 55), (66, 62), (58, 61)), why='too much to carry'); L('COMBEE', 68, 30, 'flies', path=((66, 27), (70, 32), (72, 29)), why='too much to carry'); L('COMBEE', 57, 16, 'flies', path=((61, 13), (62, 19), (56, 21)), why='too much to carry')
L('VESPIQUEN', 71, 78, 'stands', face='left', why='has told them all to stop, and nobody is listening'); L('COMBEE', 66, 78, 'sleeps', why='so full it fell off'); L('RIBOMBEE', 56, 63, 'sleeps', why='so full it fell off too')
L('ROSERADE', 79, 20, 'stands', face='up', why='the Queen\'s own: ties back the red bed, and has run out of string')
L('FLORGES', 92, 16, 'stands', face='left', why='does the other three, and does not see the difficulty'); L('CHESNAUGHT', 69, 12, 'stands', face='down', why='stands at the Queen\'s gate opposite the serjeant, and has roses growing on it')
for x, y, f in ((67, 14, 'right'), (73, 14, 'left'), (75, 20, 'up')): L('PIDOVE', x, y, 'bolts', face=f, why='drinks at the fountain, when there is nobody by')
L('COMFEY', 29, 21, 'flies', path=((27, 21), (31, 21), (31, 25), (27, 24)), why='brings flowers to every one of them, and has never been able to take any away'); L('COMFEY', 29, 27, 'flies', path=((26, 27), (31, 26)), why='does the bottom row')
L('SPRITZEE', 24, 28, 'stands', face='right', why='comes for the smell'); L('CHIMECHO', 17, 27, 'flies', path=((22, 27), (12, 27)), why='rings when the door opens')
L('FURFROU', 85, 35, 'stands', face='down', why='is being taken for a walk, as soon as somebody comes out'); L('FURFROU', 89, 36, 'stands', face='left', why='has been clipped to match the hedge and is ashamed'); L('DELCATTY', 80, 39, 'sleeps', why='has the sun here till four and does not intend to share it')
L('MUDSDALE', 20, 47, 'stands', face='down', why='tied to the rail across from the inn while somebody has a drink'); L('RAPIDASH', 23, 47, 'stands', face='down', why='tied to the rail, as far from the other one as it goes'); L('YAMPER', 31, 47, 'walks', path=((36, 46), (27, 46)), face='right', why='sees everybody off the Bridleway and comes back')
L('SWANNA', 71, 51, 'swims', path=((84, 53), (68, 51)), face='left', why='takes them up as far as the bend and back, every day'); L('DUCKLETT', 74, 51, 'swims', path=((87, 53), (70, 50)), face='left', why='first'); L('DUCKLETT', 77, 52, 'swims', path=((90, 54), (73, 51)), face='left', why='second')
L('DUCKLETT', 81, 80, 'swims', path=((88, 80),), face='right', why='was here when it was a moat'); L('DUCKLETT', 87, 81, 'swims', path=((80, 80),), face='left', why='the same'); L('LOTAD', 12, 53, 'swims', path=((20, 54), (6, 54)), face='right', why='carries one of the lilies about')
L('FOONGUS', 13, 80, 'stands', face='right', why='has been waiting for the heap to turn for three years'); L('SHROOMISH', 18, 78, 'stands', face='left', why='has been waiting two'); L('TRUBBISH', 9, 80, 'sleeps', why='gave up')
L('ODDISH', 27, 62, 'stands', why='stands on the bed; it tried getting into it'); L('ODDISH', 32, 61, 'stands', why='the same'); L('MUDBRAY', 13, 77, 'stands', face='left', why='brings the cuttings down from the footbridge in the cart')
L('TANGELA', 23, 77, 'stands', face='down', why='has got in with the washing'); L('CHANSEY', 52, 58, 'stands', face='left', why="hangs out the Center's sheets")
L('FIDOUGH', 78, 74, 'sleeps', why='is proving on the baker\'s step'); L('SINISTEA', 81, 64, 'stands', why='has been on the end of the planter outside the tea-merchant\'s since spring, with a price on it'); L('GREEDENT', 84, 75, 'stands', face='right', why='does the tavern\'s tables when people leave')
L('ESPURR', 93, 74, 'stands', why='sits outside the herbalist\'s and looks at whoever goes past'); L('SILCOON', 57, 77, 'stands', why='has hung itself at the end of the row and hopes to be lit'); L('DUSTOX', 47, 74, 'flies', path=((51, 77), (55, 74)), why='goes round the lanterns')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
