"""Verdance, the Market Terraces (280).
What it is: a garden that turned into a city, and now it's turning back.  The roses have got out of the Queen's garden and come down the hill: over the High Street, over the high wall, across the
footbridge, and as far as the stall of the one florist left, who can't give them away.
The big thing: that slide of roses, from the top right-hand corner down to the market square, across a hill built in steps.  The river cuts the hill in two and the city's never got over it: north of it, steps, stone
and the Queen; south of it, the market; and south-west, where the paving stops, the ones who keep it all watered.
Districts, each with its own work: the Close on its own hill (stone, graves, yews); the Bridleway under it, for people on the way through (stable, map-seller, clockmaker); the High Street (the four tall
houses that think they own the view); the market; Glasshouse Street, all shops; the lanes to Rootward, mud and timber; the wall and its gate.
Who lives here: bees that can't keep up; a Scyther that cuts the same path every morning; things that live on what rots, in a city where nothing does.
The small places: the churchyard, where nobody's bunch of flowers has died in three hundred years and they've run out of room; the heap of leaves that won't turn, and the ones waiting for it; the florist; the
kitchen beds at the Rootward end, dug every year and never come up; the lantern lane under the terrace wall.
Heights: 0 the river and the gate, 2 both banks, 4 and 7 the Cathedral's hill, 5 and 8 the Queen's."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(104, 88, '#'); A = lambda *p: d.area('.', *p)
# ---- the Queen's side is all blossom behind its walls
d.area('&', (46, -1), (105, -1), (105, 52), (96, 49), (80, 48), (62, 44), (47, 38))
# ---- the Close
A((5, 17), (9, 15), (25, 15), (33, 16), (34, 24), (31, 32), (4, 32), (4, 24))
# ---- the street below it, the lane up from the Bridleway, the Bridleway
A((3, 35), (34, 35), (36, 40), (34, 42), (3, 42)); A((1, 36), (6, 36), (6, 48), (-1, 48), (-1, 44), (1, 44)); A((-1, 41), (38, 41), (48, 39), (55, 39), (56, 42), (66, 43), (66, 47), (56, 48), (48, 49), (-1, 49))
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
d.area('_', (69, 10), (74, 10), (74, 12), (79, 15), (79, 21), (76, 24), (67, 24), (64, 21), (64, 15), (69, 12)); d.area('.', (69, 14), (74, 14), (76, 16), (76, 20), (74, 21), (69, 21), (67, 20), (67, 16))
# ---- the streets: the Bridleway, the Close's, the market, Glasshouse Street, the lane under the wall
d.run('=', 3, (-3, 46.5), (36, 46.5), **W); d.run('=', 2, (3, 38.5), (34, 38.5)); d.run('=', 3, (17.5, 46), (17.5, 27)); d.run('=', 3, (3.5, 46), (3.5, 38)); d.area('=', (9, 26), (25, 26), (25, 28), (9, 28))
d.area('=', (54, 66), (75, 66), (76, 71), (55, 72), **W); d.run('=', 3, (44, 68), (60, 68), **W); d.run('=', 3, (74, 65.5), (92, 65.5), (98, 66.5), (108, 66.5)); d.run('=', 3, (98.5, 66), (98.5, 76)); d.run('=', 3, (98, 75.5), (42, 75.5))
# ---- the lanes to Rootward, that nobody ever paved; and the path the Scyther cuts
d.run('+', 3, (33, 75.5), (28, 75.5), (16, 74.5), (4, 75), (-4, 75)); d.run('+', 3, (36, 68.5), (28, 66.5), (18, 66), (6, 65.5), **W); d.run('+', 3, (63.5, 54), (63.5, 57), (61.5, 60), (61.5, 66), **W)
# ---- the roses: B you can't get through, r and p up to your knees
B = lambda *p: d.area('B', *p, on='.&p')
d.area('p', (53, 10), (67, 10), (65, 15), (65, 21), (72, 26), (74, 33), (64, 33), (64, 28), (54, 25), on='.&'); d.area('p', (62, 37), (75, 37), (76, 40), (72, 46), (63, 46), (63, 41), on='.&'); d.area('p', (56, 55), (69, 53), (69, 61), (68, 66), (56, 67), (55, 62), on='.')
B((54, 11), (62, 10), (64, 12), (62, 16), (63, 21), (67, 25), (72, 28), (72, 33), (66, 33), (64, 27), (57, 25), (53, 20)); B((64, 37), (73, 37), (74, 41), (71, 43), (64, 42)); B((65, 45), (71, 45), (72, 48), (65, 48)); B((58, 55), (68, 53), (68, 58), (66, 64), (60, 65), (57, 62), (58, 58))
# ---- box hedge: along the churchyard, round the shut end of the High Street, under the wall
for y, x0, x1 in ((30, 25, 31), (31, 25, 30), (37, 29, 33), (36, 28, 33), (37, 79, 84), (37, 88, 95), (32, 79, 80), (33, 87, 88), (32, 87, 88), (64, 35, 38), (63, 69, 69), (48, 7, 13), (48, 28, 34), (63, 97, 101), (62, 96, 101)):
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
mass(h, 2, 2, (-9, -9), (41, -9), (42, 6), (40, 14), (41, 22), (38, 30), (37, 36), (37, 42), (-9, 42)); mass(h, 4, 3, (-9, -9), (37, -9), (38, 6), (36, 14), (37, 22), (35, 30), (34, 35), (-9, 35))
mass(h, 2, 3, (112, -9), (45, -9), (46, 12), (45, 22), (47, 30), (47, 40), (56, 40), (56, 42), (63, 42), (69, 43), (72, 44), (84, 45), (96, 45), (100, 48), (112, 48)); mass(h, 5, 3, (112, -9), (48, -9), (50, 12), (49, 20), (51, 26), (62, 26), (68, 27), (84, 27), (92, 28), (100, 30), (112, 30))
h.ridges = True; h.settle(); h.wet &= h.ht == 0
for x, y, w, n in ((2, 40, 3, 2), (16, 40, 3, 2), (16, 32, 3, 3), (57, 39, 5, 3), (74, 24, 5, 3), (35, 70, 5, 2), (97, 68, 3, 2)): h.flight(x, y, w, n, 'chalk')
# ---- the two bridges: the Queen's in stone, wide enough for a carriage; the footbridge in planks
PALE = themes.TINT['street_pale'][0]
def deck(x0, x1, y0, y1):
    m = np.zeros((h.H, h.W), bool); m[y0 - 1:y1 + 2, x0:x1 + 1] = True; s = shapes(m)
    h.clear(x0, y0, x1, y1); h.raws += [(z, x, y, int(PALE + s[y, x]) if z == 0 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
deck(43, 47, 49, 57); h.raws += [(z, x, 48, int(PALE) if z == 1 else 0) for x in range(43, 48) for z in (1, 2)]; h.planks(62, 45, 64, 53, 'pier')
# ---- the city wall, and the Queen's: the same stone as the two gatehouses.  The ivy's where they climb it
G6 = K.STAMPS['gt_gate6']['layers']; K.STAMPS['vt_tower'] = dict(K.STAMPS['gt_gate6'], w=3, layers=[[r[:3] for r in L] for L in G6])
IVY = {12, 16, 28, 44, 60, 72, 76, 88, 100}
def curtain(x0, x1, y):
    for x in range(x0, x1 + 1):
        W5 = K.STAMPS['gt_wall_l2' if x // 4 * 4 + (y == 5) * 8 in IVY else 'gt_wall_l']['layers']
        for j in range(5): t = W5[2 if j < 2 else 1][j][x % 4]; h.raws += [(0, x, y + j, K.SH_GRASS[0][0] if j == 0 else t if j > 1 else W5[1][2][x % 4]), (1, x, y + j, 4853 if j == 0 else t), (2, x, y + j, t if j == 0 else 0)]
    h.clear(x0, y, x1, y + 4)
curtain(0, 31, 82); curtain(42, 103, 82); curtain(52, 64, 5); curtain(77, 103, 5)
h.raws += [(1 if j < 2 else 0, x, y + j, K.STAMPS['gt_wall_l']['layers'][2 if j < 2 else 1][j][x % 4]) for x, y in ((32, 82), (41, 82), (65, 5), (76, 5)) for j in range(5)]                # and on behind the towers of the gates
for x in (9, 22, 51, 68, 83, 97): h.put('vt_tower' if x in (9, 83) else 'gt_post_l', x, 79)                  # two of them have had a tree come up through the roof
for x in (52, 86, 98): h.put('vt_tower' if x == 98 else 'gt_post_l', x, 2)
h.lay(280, 10, 17, 23, 25, only=['cv_lantern'])                                  # the cathedral, where it's always stood
h.house('cv_pc', 50, 65); h.house('cv_mart', 70, 60); h.put('gt_gate6', 65, 2); h.put('gt_gate4', 32, 79)
for n, x, y in (('th_d', 7, 37), ('th_c', 13, 37), ('th_u', 22, 37), ('th_b', 26, 37), ('th_a', 8, 44), ('th_aj', 14, 44), ('th_w', 20, 44), ('th_s', 26, 44), ('th_t', 29, 44), ('th_j', 34, 44), ('th_g', 52, 33), ('th_x', 60, 33), ('th_al', 83, 33), ('th_ac', 91, 33),
                ('th_ap', 7, 64), ('gl_flat1', 14, 63), ('th_q', 23, 64), ('th_k', 40, 63), ('th_ak', 8, 73), ('wh_c', 13, 73), ('th_h', 18, 73), ('new_flat', 24, 72), ('th_m', 30, 73),
                ('sp_pots', 78, 63), ('sp_cafe', 83, 63), ('sp_books', 90, 63), ('th_o', 93, 63), ('th_f', 76, 73), ('sp_bake', 79, 73), ('sp_tav', 84, 73), ('th_af', 90, 73), ('sp_cost', 95, 73)): h.house(n, x, y)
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
tree('nt_blossom', (68, 3), (71, 3), (69, 0), (73, 1))
# ---- the High Street
put(('pf_lantern', 56, 31), ('pf_lantern', 64, 31), ('pf_lantern', 80, 31), ('pf_lantern', 95, 31), ('pf_stonebench', 86, 38), ('pf_stonebench', 55, 37), ('lm_topiary', 81, 34), ('lm_topiary', 86, 33)); h.tile(PINK_, (66, 34), (69, 35), (67, 36), (71, 34), (72, 36), (70, 36)); tree('nt_blossom', (96, 32), (78, 29), (51, 24))
# ---- the Close: the churchyard.  Whatever you put on a grave here is still there when they put you next to it
for x, y, k in ((26, 19, 0), (28, 18, 1), (31, 19, 0), (25, 22, 1), (28, 22, 0), (30, 22, 0), (32, 23, 1), (27, 25, 1), (30, 26, 0), (26, 28, 0), (28, 29, 1), (31, 28, 1)): h.tile((672, 673)[k], (x, y - 1)); h.tile((680, 681)[k], (x, y))
h.tile(WHITE_, (26, 20), (27, 20), (28, 19), (29, 19), (31, 20), (32, 20), (28, 23), (28, 24), (30, 23), (27, 26), (28, 26), (31, 29)); h.tile(PINK_, (25, 20), (25, 23), (26, 23), (31, 23), (32, 24), (30, 27), (30, 20), (29, 26)); h.tile(BLUE_, (27, 19), (31, 24), (29, 23), (27, 23), (31, 27), (29, 27), (26, 26), (27, 28)); h.tile(GOLD_, (30, 24), (29, 24), (29, 28), (26, 24)); h.tile(RED_, (30, 19), (32, 21), (27, 27))
put(('pf_signpost', 19, 26), ('lm_topiary', 13, 25), ('lm_topiary', 20, 25), ('pf_well', 6, 21), ('pf_stonebench', 6, 28), ('hb_shed', 5, 17), ('hb_barrel2', 7, 18)); tree('tr_pine2', (8, 25), (24, 25), (4, 24), (8, 30), (12, 30), (21, 30), (24, 31))
# ---- the street over the roofs, and the Bridleway under it
put(('pf_wlamp', 19, 34), ('pf_wlamp', 10, 35), ('pf_logbench', 29, 38), ('pf_signpost', 5, 43), ('pf_wlamp', 11, 43), ('hb_crates4', 38, 44), ('pf_hayrick', 17, 43), ('hb_barrel2', 12, 43)); h.tile(MAUVE_, (10, 37), (11, 36)); h.tile(RED_, (28, 35)); tree('tr_oak', (32, 35), (39, 42), (0, 42))
h.fence(18, 25, 48)
# ---- the bridgehead: two stalls under the wall with somebody in the gap between, a fire, the bricks
put(('pf_stall0', 48, 40), ('pf_stall3', 52, 40), ('fw_brazier', 55, 43), ('pf_lantern', 42, 42)); h.tile('wr_sandbags', (50, 42), (49, 42))
# ---- the market
put(('pf_fountain', 65, 67), ('pf_stall2', 60, 69), ('pf_stall4', 71, 69), ('pf_stall1', 54, 65), ('pf_planter0', 63, 70), ('pf_planter1', 60, 71), ('pf_planter2', 62, 71), ('pf_lantern', 53, 69), ('pf_lantern', 75, 62), ('pf_logbench', 48, 71), ('pf_logbench', 51, 71), ('pf_wagon', 45, 70)); h.tile(PINK_, (58, 67), (60, 66), (57, 68)); h.tile(RED_, (60, 68), (61, 68)); h.tile(WHITE_, (62, 68), (63, 69))
# ---- behind the Center
put(('hb_washline', 49, 57), ('hb_barrel2', 54, 62)); tree('tr_oak', (54, 58), (35, 61), (36, 57), (39, 55)); put(('hb_crates4', 35, 63))
# ---- Glasshouse Street
put(('hb_barrels', 87, 62), ('sh_crates', 76, 61), ('hb_cask', 91, 62), ('pf_lantern', 96, 62), ('pf_lantern', 102, 62), ('pf_lantern', 88, 71), ('hb_barrel2', 96, 72)); tree('tr_oak', (76, 58), (97, 60), (101, 59), (100, 70)); h.tile(MAUVE_, (81, 57), (87, 57)); h.tile(GOLD_, (77, 57), (95, 63))
# ---- the lantern lane, and the ground under the wall: pears, and the city's hives
put(('pf_stonebench', 63, 78)); tree('nt_lime2', (47, 79), (51, 80), (54, 78), (58, 80), (61, 78)); put(('hb_cask', 66, 79), ('hb_cask', 68, 78), ('hb_cask', 70, 79), ('hb_cask', 67, 80)); tree('tr_oak', (73, 80), (96, 78), (99, 80), (43, 80)); put(('nt_reed1', 76, 78), ('nt_reed1', 91, 78), ('nt_reed1', 82, 80), ('pf_logbench', 84, 77)); h.tile(MAUVE_, (65, 80), (69, 80), (71, 80)); h.tile(GOLD_, (69, 79), (65, 79))
h.tile(RED_, (36, 77), (38, 77)); h.tile(WHITE_, (36, 78), (38, 78), (36, 76), (38, 76)); put(('pf_signpost', 37, 77), ('pf_lantern', 34, 68), ('pf_lantern', 40, 68))
# ---- the Rootward end.  What runs down off all of it ends up here, and this is what it's done to the ground.  They dig three beds every spring and two shoots have come up
GREY = Canvas(104, 88, '.'); GREY.area('g', (24, 58), (30, 57), (36, 59), (35, 63), (30, 65), (26, 64), (24, 62)); GREY.area('g', (4, 59), (4, 68), (0, 72), (-2, 60)); GREY.area('g', (3, 77), (14, 77), (24, 78), (30, 77), (30, 81), (20, 82), (8, 81), (3, 80)); GREY.area('g', (16, 58), (20, 57), (21, 63), (17, 64)); GREY.area('g', (19, 70), (21, 68), (21, 74), (19, 74))
h.road(('patch', 'S_floorpatch_'), (GREY.g == 'g') & (h.c == '.') & (h.ht % 2 == 0)); BEDS = np.zeros((88, 104), bool)
for x0, y0, x1, y1 in ((26, 58, 28, 62), (31, 58, 33, 62), (7, 78, 12, 79)): BEDS[y0:y1 + 1, x0:x1 + 1] = True
h.road(('auto', 'DirtDark', 'rejuvenation'), BEDS); h.tile(5612, (27, 60)); h.tile(5613, (32, 59))
put(('pf_well', 18, 58), ('hb_washline', 17, 62), ('hb_barrel2', 10, 63), ('fw_wood', 26, 72), ('hb_barrel2', 10, 72), ('hb_washline', 20, 78), ('hb_washline', 24, 79), ('pf_wagon', 14, 77)); tree('tr_oak', (3, 70), (33, 73), (29, 80), (3, 66))
# ---- the heap: three years of what the Scyther's cut, and it's as fresh as the day it came
for x, y in ((15, 80), (16, 80), (17, 80), (15, 81), (16, 81), (17, 81), (18, 81)): h.tile(5610, (x, y)); h.tile((5625, 5609, 5609)[(x + y) % 3], (x, y))
# ---- ivy on the wall, where the ground's still good
for x, y in ((45, 85), (46, 85), (46, 84), (47, 85), (47, 84), (47, 83), (48, 85), (61, 85), (62, 85), (62, 84), (75, 85), (76, 85), (77, 85), (76, 84), (77, 84), (77, 83), (78, 85), (89, 85), (90, 85), (90, 84), (54, 9), (55, 9), (56, 9), (55, 8), (56, 8), (57, 9), (56, 7), (60, 9), (61, 9), (61, 8), (62, 9)): h.raws.append((2, x, y, (4853 if y > 80 else 5610)))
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
L('MUDSDALE', 21, 47, 'stands', face='up', why='tied to the rail outside the stable while somebody has a drink'); L('RAPIDASH', 24, 46, 'stands', face='up', why='tied to the rail, a little further from the hay'); L('YAMPER', 31, 47, 'walks', path=((36, 46), (27, 46)), face='right', why='sees everybody off the Bridleway and comes back')
L('SWANNA', 71, 51, 'swims', path=((84, 53), (68, 51)), face='left', why='takes them up as far as the bend and back, every day'); L('DUCKLETT', 74, 51, 'swims', path=((87, 53), (70, 50)), face='left', why='first'); L('DUCKLETT', 77, 52, 'swims', path=((90, 54), (73, 51)), face='left', why='second')
L('DUCKLETT', 81, 80, 'swims', path=((88, 80),), face='right', why='was here when it was a moat'); L('DUCKLETT', 87, 81, 'swims', path=((80, 80),), face='left', why='the same'); L('LOTAD', 12, 53, 'swims', path=((20, 54), (6, 54)), face='right', why='carries one of the lilies about')
L('FOONGUS', 13, 80, 'stands', face='right', why='has been waiting for the heap to turn for three years'); L('SHROOMISH', 18, 78, 'stands', face='left', why='has been waiting two'); L('TRUBBISH', 9, 80, 'sleeps', why='gave up')
L('ODDISH', 27, 62, 'stands', why='stands on the bed; it tried getting into it'); L('ODDISH', 32, 61, 'stands', why='the same'); L('MUDBRAY', 13, 77, 'stands', face='left', why='brings the cuttings down from the footbridge in the cart')
L('TANGELA', 23, 77, 'stands', face='down', why='has got in with the washing'); L('CHANSEY', 52, 58, 'stands', face='left', why="hangs out the Center's sheets")
L('FIDOUGH', 81, 74, 'sleeps', why='is proving on the baker\'s step'); L('SINISTEA', 82, 64, 'stands', why='has been on the end of the potter\'s shelf since spring with a price on it'); L('GREEDENT', 86, 64, 'stands', face='up', why='does the tables when people leave')
L('ESPURR', 91, 74, 'stands', why='sits outside the herbalist\'s and looks at whoever goes past'); L('SILCOON', 57, 77, 'stands', why='has hung itself at the end of the row and hopes to be lit'); L('DUSTOX', 47, 74, 'flies', path=((51, 77), (55, 74)), why='goes round the lanterns')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
