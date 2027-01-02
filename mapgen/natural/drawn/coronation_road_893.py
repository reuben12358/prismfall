"""The Coronation Road (893).
1. What it is: the last quarter mile.  Every sovereign walked it once, on foot, up the back of a white ridge with a pink wood on both sides of it, past all the ones who'd walked it before, to a plinth.
   There are twelve of them and thirteen plinths.
2. The one big thing: the line.  One straight road dead up the middle, two flights of steps, a white wall across the top with the way through it.  Nothing on the line is off it, and nothing off the
   line is straight: the ridge breaks up into shelves, a stream comes down the west side of it, and the wood gets in everywhere.
3. Who lives here: whoever came.  At the feet of each sovereign, somebody who has a reason to be there; at the bottom, on the green, everything that carried somebody this far, because nothing's allowed to carry
   them any further.
4. Small places: the mounts' green, and the carriage nobody came back for; the lantern court; the bridge over the mere; the eighteen bells being tuned; the veiled one with the ribbon; the thirteenth plinth, which is warm.
What's built here, and of what: nothing but the wall, and it's the same wall (stw).  This is the outside of Lower Crownhaven's south gate: two round towers and a flat arch, and over the top of it, in the right order, the roofs of the
carters' street and the washers', and the crowns of the pink trees round the basin.  If you've been in there you can pick them out.
Heights: 0 the court and the gardens, 2 the first terrace, 7 the crest."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 104, 54
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); A = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- the crest, the first terrace, the crossing at the foot of it with a garden at either end
R((32, 7), (72, 7), (73, 12), (69, 16), (58, 17), (46, 17), (35, 16), (31, 12)); R((49, -1), (55, -1), (55, 22), (49, 22))
R((42, 21), (62, 21), (63, 26), (62, 33), (42, 33), (41, 26))
R((38, 33), (66, 33), (69, 32), (70, 28), (73, 24), (81, 21), (88, 23), (95, 22), (96, 28), (94, 35), (89, 39), (78, 40), (66, 39), (37, 39), (30, 38), (22, 39), (14, 38), (9, 35), (8, 29), (9, 22), (15, 22), (36, 22), (37, 28))
# ---- the lantern court, and the green where you get down
R((48, 41), (55, 41), (55, 46), (48, 46)); R((46, 46), (57, 46), (57, 55), (46, 55)); R((26, 46), (34, 45), (45, 45), (47, 47), (47, 52), (42, 51), (34, 51), (28, 50)); R((56, 45), (62, 46), (69, 43), (76, 45), (77, 50), (70, 53), (62, 53), (56, 52)); d.g[38:41, 51] = '.'
# ---- pale cherry along the road, and wherever it's seeded itself; the dark rose is the wood proper
C = lambda *p: d.area('&', *p, on='#')
C((36, 20), (43, 20), (43, 34), (36, 34)); C((61, 20), (68, 20), (68, 34), (61, 34)); C((27, 5), (33, 5), (33, 18), (27, 18)); C((71, 5), (78, 5), (80, 14), (73, 20), (68, 18)); C((34, 39), (48, 39), (48, 46), (34, 46)); C((55, 39), (72, 39), (70, 45), (55, 46))
C((80, 18), (92, 14), (105, 12), (105, 22), (95, 23), (82, 22)); C((-1, 30), (9, 30), (14, 38), (22, 40), (18, 48), (6, 44), (-1, 42)); C((84, 40), (95, 36), (105, 30), (105, 40), (92, 46), (82, 45)); C((22, 48), (34, 51), (46, 53), (46, 55), (22, 55)); C((-1, 6), (12, 6), (16, 9), (8, 14), (-1, 15))
# ---- the reflecting pools.  They come down the chalk from one basin to the next, and nobody's found where the last one goes
d.area('~', (24, 7), (31, 7), (31, 10), (24, 10)); d.area('~', (27, 9), (30, 9), (30, 12), (27, 12)); d.area('~', (19, 11), (31, 11), (31, 13), (19, 13)); d.area('~', (20, 12), (23, 12), (23, 16), (20, 16)); d.area('~', (10, 15), (25, 15), (25, 17), (10, 17)); d.area('~', (12, 16), (15, 16), (15, 20), (12, 20)); d.area('~', (9, 19), (28, 19), (28, 21), (9, 21))
d.area('~', (24, 20), (27, 20), (27, 24), (24, 24)); d.area('~', (21, 23), (28, 23), (31, 25), (35, 26), (36, 28), (33, 30), (29, 32), (23, 32), (18, 30), (16, 28), (18, 25))
# ---- the line, and the ways off it
r = lambda w, *p: d.run('_', w, *p, on='.')
r(8, (52, 55), (52, 47)); r(7, (51, 46), (51, 41)); r(8, (52, 39), (52, -3)); d.area('_', (46, 8), (58, 8), (59, 11), (58, 15), (55, 17), (49, 17), (46, 15), (45, 11), on='.'); d.area('_', (47, 24), (57, 24), (57, 31), (47, 31), on='.')
r(3, (49, 36), (38, 36), (30, 36), (20, 36), (13, 34), (12, 27)); r(3, (55, 36), (68, 36), (78, 37), (86, 38), (92, 33), (92, 27)); r(2, (47, 13), (36, 14)); r(2, (57, 13), (68, 14)); r(3, (48, 50), (38, 49), (33, 49)); r(3, (55, 50), (66, 49))
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (8, 28), (11, 27), (11, 34), (9, 35)); G('"', (9, 22), (14, 22), (14, 25), (9, 24)); G('"', (24, 37), (36, 37), (30, 39), (24, 40)); G('"', (89, 23), (95, 23), (95, 26), (90, 26)); G('"', (86, 28), (91, 28), (90, 33), (86, 34)); G('"', (66, 38), (76, 38), (76, 40), (67, 40)); G('"', (72, 23), (80, 20), (84, 20), (83, 23), (75, 24), (72, 27)); G('p', (75, 28), (80, 27), (83, 29), (77, 30)); G('f', (79, 33), (81, 33), (81, 35), (79, 35))
G('p', (35, 24), (37, 28), (38, 34), (33, 34), (32, 32)); G('p', (66, 33), (72, 33), (71, 35), (66, 35)); G('p', (32, 7), (35, 7), (34, 13), (32, 12)); G('p', (70, 7), (73, 8), (73, 12), (70, 13)); G('p', (27, 47), (31, 46), (31, 51), (28, 50)); G('p', (73, 44), (77, 46), (76, 50), (73, 50))
d.area('f', (46, 21), (48, 21), (48, 31), (46, 31), on='.'); d.area('f', (56, 21), (58, 21), (58, 31), (56, 31), on='.'); d.area('f', (46, 33), (48, 33), (48, 35), (46, 35), on='.'); d.area('f', (56, 33), (58, 33), (58, 35), (56, 35), on='.')
d.g[24:31, 47] = np.where(d.g[24:31, 47] == 'f', '.', d.g[24:31, 47]); d.g[24:31, 56] = np.where(d.g[24:31, 56] == 'f', '.', d.g[24:31, 56])
for x0, x1, y0, y1 in ((41, 42, 22, 24), (41, 42, 26, 28), (61, 62, 22, 24), (61, 62, 26, 28), (45, 47, 41, 45), (55, 57, 41, 45), (34, 35, 8, 9), (43, 44, 8, 9), (59, 60, 8, 9), (68, 69, 8, 9)): d.g[y0:y1 + 1, x0:x1 + 1] = np.where(d.g[y0:y1 + 1, x0:x1 + 1] == '_', '_', 'h')
COVER = d.text()
KEY = dict(p='tg_pink', f=[4939, 4941, 5639])
h = Sketch(W, H, 53, rock('chalk'), "0-53| 0", COVER, KEY, wood=['nt_pine_pink'], pitch=(2, 2), wood2={'&': ['nt_blossom']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk', ease=False)
h.ridges = True
for n, p in ((1, [(-2, 22), (28, 22), (28, 23), (37, 23), (39, 26), (40, 33), (64, 33), (65, 26), (69, 24), (77, 23), (85, 19), (95, 21), (106, 20)]),
             (2, [(-2, 19), (29, 19), (29, 22), (37, 22), (40, 25), (41, 32), (63, 32), (64, 25), (68, 23), (77, 21), (84, 17), (95, 19), (106, 18)]),
             (3, [(-2, 18), (30, 18), (30, 21), (42, 21), (62, 21), (71, 21), (77, 19), (82, 15), (94, 17), (106, 16)]),
             (4, [(-2, 15), (31, 15), (31, 20), (43, 20), (61, 20), (72, 19), (76, 17), (81, 13), (93, 15), (106, 14)]),
             (5, [(-2, 14), (32, 14), (32, 19), (44, 19), (60, 19), (73, 18), (75, 14), (80, 11), (92, 13), (106, 12)]),
             (6, [(-2, 11), (33, 11), (33, 18), (45, 18), (59, 18), (72, 17), (74, 13), (79, 10), (91, 11), (106, 10)]),
             (7, [(-2, 10), (34, 10), (34, 17), (46, 17), (58, 17), (71, 16), (73, 12), (78, 8), (90, 9), (106, 8)])): h.raise_(n, A((-2, -2), *p, (106, -2)))
h.settle(); h.wet &= h.c == '~'
h.flight(48, 16, 8, 5, 'chalk'); h.flight(48, 31, 8, 2, 'chalk')
# ---- the wall, as it is from inside (480): four courses, a tower each side of the road, the arch; and the low one across the lantern court, with one way through it
P1 = K.P1; PALE_, WARM_ = themes.TINT['street_pale'][0], themes.TINT['street_warm'][0]
def stone(n, c, r, x, y): h.raws += [(0, x, y, PALE_), (1, x, y, max(K.STAMPS[n]['layers'][z][r][c] for z in range(3))), (2, x, y, 0)]
def course(x0, x1, y, *rows):
    """real wall, row by row: 0 its coping, 1 its face, 2 its foot"""
    for x in range(x0, x1 + 1):
        for j, r in enumerate(rows): stone('stw_wall_m', 0, r, x, y + j)
course(0, 47, 3, 0, 1, 1, 2); course(56, 103, 3, 0, 1, 1, 2)
course(36, 50, 39, 0, 2); course(52, 67, 39, 0, 2); h.raws += [(0, 51, y, PALE_) for y in (38, 39, 40)]
def over(name, x, y0=0, n=3):
    """as much of it as you can see over the wall: three rows, from row y0 of it down"""
    S = K.STAMPS[name]
    for j in range(n):
        for i in range(S['w']):
            t = [v for v in (int(S['layers'][z][y0 + j][i]) for z in range(3)) if v]
            if t and 0 <= x + i < W: h.raws += [(1, x + i, 3 - n + j, t[-2] if len(t) > 1 else 0), (2, x + i, 3 - n + j, t[-1])]
h.clear(0, 0, 47, 6); h.clear(56, 0, 103, 6); h.clear(48, 0, 55, 6); h.clear(36, 39, 67, 40)
h.raws += [(0, x, y, WARM_) for x in (*range(0, 47), *range(57, 104)) for y in range(3)]; h.raws += [(0, x, y, PALE_) for x in (47, 48, 55, 56) for y in range(7)]
for n, x in (('dp57', 0), ('mz3', 6), ('dp88', 13), ('nt_tree_pink', 20), ('nt_tree_pink', 24), ('nt_tree_pink', 27), ('nt_tree_pink', 31), ('nt_tree_pink', 35), ('dp68', 39), ('dp88', 61), ('mz8', 73), ('mz5', 80), ('dp63', 87), ('mz0', 94)): over(n, x)
for x, c in zip(range(48, 56), (0, 1, 2, 2, 2, 2, 3, 4)):
    h.bit('stw_bridge_land', 0, 0, (x, 2))
    for r in (0, 1): h.bit('stw_arch_flat', c, r, (x, 3 + r))
for x in (48, 55): h.bit('stw_wall_m', 0, 1, (x, 5)); h.bit('stw_wall_m', 0, 2, (x, 6))
for x in (45, 56): h.put('stw_tower_round', x, 0)
for x in (8, 69, 92): h.put('stw_tower_round', x, 1)                                                # and the three you passed inside
for x in (18, 21, 24, 27, 30, 33, 36, 39, 42, 61, 64, 67, 73, 76, 79, 82, 85, 88): S = K.STAMPS['lm_banner' if (x // 3) % 2 else 'lm_banner_w']['layers']; h.raws += [(2, x, 4 + j, int(max(S[z][j][0] for z in range(3)))) for j in (0, 1)]      # eighteen
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
S = K.STAMPS['lm_statue']; K.STAMPS['ok_plinth'] = dict(w=2, h=1, layers=[[S['layers'][z][2]] for z in range(3)])
# ---- everyone who ever ruled, in order: up the left and then up the right.  The same plinth, every one, and the thirteenth's the same as the rest
P(*[('lm_statue', x, y - 2) for x, y in ((43, 37), (43, 33), (43, 29), (43, 25), (36, 12), (41, 12), (59, 37), (59, 33), (59, 29), (59, 25), (61, 12), (66, 12))])
P(('ok_plinth', 52, 11)); SUN = K.STAMPS['lm_sun']['layers']
h.raws += [(0, 50 + i, y + j, int(max(SUN[z][j][i] for z in range(3)))) for y in (9, 25) for j in range(5) for i in range(5)] + [(1, 50 + i, y + j, 0) for y in (9, 25) for j in range(5) for i in range(5) if not (y == 9 and j == 2 and i in (2, 3))] + [(z, 52 + i, 11, [0, S['layers'][1][2][i], 0][z]) for i in (0, 1) for z in (1, 2)]
# I peace; II the builder; III the bridge-maker; IV the bells
P(('pf_planter1', 41, 38), ('pf_planter1', 41, 34), ('cv_tools', 42, 33), ('mn_fountain', 45, 28), ('pf_bellpost', 45, 23))
# V, who put the colours in the road; VI, who came from the ice
h.tile('cr_red_c', (38, 9)); h.tile('cr_orange_c', (34, 11)); h.tile('cr_green_c', (35, 10)); h.tile('cr_blue_c', (38, 11)); h.tile('cr_purple_c', (37, 9)); P(('fw_ban_i', 43, 11), ('x_boulder_ice', 39, 10))
# VII the dunes, with a carpet from home; VIII, who said twelve words, and somewhere to sit and think about them; IX the cherries; X, who went home to his orchard
h.tile('mn_rugR_nw', (61, 35)); h.tile('mn_rugR_n', (62, 35)); h.tile('mn_rugR_ne', (63, 35)); h.tile('mn_rugR_w', (61, 36)); h.tile('mn_rugR_c2', (62, 36)); h.tile('mn_rugR_e', (63, 36)); h.tile('mn_rugR_sw', (61, 37)); h.tile('mn_rugR_s', (62, 37)); h.tile('mn_rugR_se', (63, 37))
P(('pf_stonebench', 58, 34), ('nt_azalea2', 61, 29), ('nt_azalea0', 58, 30), ('hb_boxes', 57, 24))
# XI, who said no, and whose face they never finished; XII, and what he's got his hand on
P(('gw_drape0', 61, 10)); h.tile('mn_petals', (60, 13), (62, 13), (63, 12))
h.tile('lm_railing_w', (60, 15), (36, 15)); h.tile('lm_railing_m', *[(x, 15) for x in (*range(61, 68), *range(37, 43))]); h.tile('lm_railing_e', (68, 15), (43, 15))
# ---- a lamp at the head and the foot of every stair
P(('lm_bannerlamp_w', 47, 13), ('lm_bannerlamp', 56, 13), ('lm_bannerlamp_w', 46, 19), ('lm_bannerlamp', 57, 19), ('lm_bannerlamp_w', 46, 32), ('lm_bannerlamp', 57, 32), ('stw_post_square', 50, 38), ('stw_post_square', 52, 38), ('pf_signpost', 47, 8), ('pf_signpost', 48, 48))
T('nt_blossom', (32, 9), (38, 8), (43, 7), (63, 8), (70, 9), (38, 32), (64, 32))
# ---- the pools
P(('pf_stonebench', 22, 34), ('pf_stonebench', 29, 34), ('wr_tent_w', 13, 22), ('hb_barrel2', 16, 24), ('hb_boxes', 9, 24)); T('nt_blossom', (15, 31), (35, 22), (26, 38), (10, 36)); h.tile('mn_petals', (22, 26), (24, 25), (29, 28), (26, 30), (19, 29), (31, 25), (14, 16), (17, 15), (24, 12), (28, 19), (18, 20))
# ---- the eighteen bells, being tuned; and the only shop on the road
P(('vb_rack', 70, 31), ('vb_rack', 71, 27), ('vb_rack', 76, 24), ('vb_rack', 82, 26), ('vb_rack', 85, 30), ('vb_rack', 78, 30), ('pf_stonebench', 73, 34), ('pf_stonebench', 77, 34), ('pf_stall3', 82, 34), ('hb_boxes', 85, 34), ('mn_trunk_open', 75, 35)); T('nt_blossom', (92, 24), (94, 30))
# ---- the green where you get down.  Nothing's allowed to carry you past here
P(('pf_roadstone', 45, 47), ('pf_roadstone', 58, 47), ('pf_wagon', 33, 45), ('pf_wagon', 37, 45), ('wr_supply', 42, 46), ('pf_wagon', 28, 48), ('hb_barrel2', 36, 45), ('hb_posts3', 62, 45), ('hb_posts3', 71, 44), ('wr_firering', 64, 51), ('nt_log', 66, 52)); T('nt_blossom', (28, 47), (75, 47))
h.tile('mn_petals', (49, 36), (54, 34), (50, 22), (53, 29), (48, 13), (55, 10), (50, 5), (53, 47), (49, 51), (41, 36), (66, 36), (70, 37))
for i, r3 in enumerate(('nw n ne', 'sw s se')): h.tile('mn_rugR_' + r3.split()[0], (84, 22 + i)); h.tile('mn_rugR_' + r3.split()[1], (85, 22 + i)); h.tile('mn_rugR_' + r3.split()[2], (86, 22 + i))      # and somebody's picnic, for the bells
h.tile('mn_tea', (85, 22)); P(('hb_boxes', 88, 21))
L = h.life
L('MUNCHLAX', 87, 23, face='left', why="came for the bells.  Is watching the basket")
L('TOGEKISS', 45, 36, face='left', why="I.  It goes where there isn't a fight.  It's been here since the Festival was called")
L('CHIMECHO', 42, 25, 'flies', [(46, 24), (44, 22)], face='right', why="IV.  hums the note the pedestal hums")
L('KIRLIA', 36, 14, face='up', why="V.  dancing where the colours come through")
L('WALREIN', 40, 14, 'sleeps', face='left', why="VI.  On foot, from Rimeholt.  It took all winter"); L('SPHEAL', 44, 10, face='right', why="VI.  rolled")
L('CLAYDOL', 62, 36, face='left', why="VII.  Made in Ossaria before there was an Ossaria.  Nobody asked it to come")
L('WHISMUR', 60, 34, face='right', why="VIII.  Not making a sound")
L('FLORGES', 58, 28, face='left', why="IX.  Looks after the cherries, as she was asked to"); L('FLABEBE', 61, 28, 'flies', [(61, 27), (63, 30)], face='left', why="IX.  one of the cherries is hers")
L('GREEDENT', 58, 26, face='left', why="X.  They still leave him apples.  He'd want somebody to have them")
L('SYLVEON', 63, 13, face='left', why="XI.  Brings the ribbon.  Has done every Festival, and nobody's seen it come")
L('LUCARIO', 65, 14, face='down', why="XII.  Looks where he's looking")
L('SKITTY', 53, 10, 'sleeps', face='left', why="XIII.  The stone's warm")
L('AEGISLASH', 48, 8, face='down', why="the watch on the gate"); L('AEGISLASH', 55, 7, face='down', why="the watch on the gate")
L('SWANNA', 24, 27, 'swims', [(29, 25), (32, 27), (28, 29), (21, 28)], face='left', why="goes round the last pool"); L('SWANNA', 22, 28, 'swims', [(20, 29), (25, 26), (31, 26), (27, 30)], face='left', why="behind the first, all their lives"); L('SLOWPOKE', 19, 33, face='up', why="has its tail in the water.  Hasn't noticed there's no fish")
L('BLISSEY', 12, 26, face='down', why="the medic's"); L('SAWSBUCK', 34, 34, 'grazes', face='left', why="in flower, like everything else")
L('BRONZONG', 80, 34, face='left', why="the only one that's in tune"); L('CHINGLING', 76, 33, face='right', why="hits the low one when it thinks nobody's looking")
L('RAPIDASH', 36, 48, face='right', why="brought somebody this far, and watches the road"); L('MUDSDALE', 38, 49, 'sleeps', face='left', why="brought eleven of them"); L('MUDBRAY', 40, 50, 'grazes', face='left', why="came too")
L('PONYTA', 35, 50, 'grazes', face='left', why="hers")
L('DRAGONITE', 62, 48, face='left', why="can't come any further, and waits, and waves"); L('FLYGON', 69, 47, 'sleeps', face='left', why="a week from Duneholt"); L('TROPIUS', 73, 48, face='left', why="somebody's had the fruit off it already"); L('PELIPPER', 66, 49, face='up', why="has a letter for whoever it is that wins")
L('ARCANINE', 32, 48, 'sleeps', face='left', why="The tree's grown up through the carriage since.  It still lies down beside it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
