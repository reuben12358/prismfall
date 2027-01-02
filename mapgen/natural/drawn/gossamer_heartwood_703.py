"""Gossamer Heartwood (703), drawn by Aster.

WHAT IT IS.  The Great Sap Tree has been bleeding for a thousand years, and what ran out of it has set.  You come into the Heartwood on a river of amber, as wide as a road and hard as one, and you
walk up it to the tree it came out of.  That's what you'd tell a friend: it's a river, and it's the only thing in the wood that isn't moving.
THE BIG THING.  The amber.  A lake of it round the roots, over the edge of the bank in steps, round the shrine, down between the giants and out at the south.  There's no water on this map at all.
WHO LIVES HERE.  Everything that likes sugar.  Beedrill and Combee in the Old Hive Tree, and a Vespiquen who isn't sure about the Beedrill.  Vivillon in the light under the crown.  Old Pincer, on the
bark, not sharing.  Sawsbuck come down to lick the edge of it.  Galvantula, who plays the looms.
SMALL PLACES.  The lake, with last year's leaves in it and some from before there were people.  The three looms the first weavers left between the trunks.  The glade where everything opened at once.
The hive bluff.  The rest-fire by the amber, where Woodward's man will see to your team.
3 the bank with the Sap Tree on it, 3 the two loom bluffs, 1 the wood."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(76, 68, '#'); R = lambda *p: d.area('.', *p)
# ---- the bank with the Sap Tree on it, and the way north past it
R((35, -1), (42, -1), (42, 3), (38, 6), (32, 8), (30, 12), (30, 18), (32, 20), (44, 20), (48, 18), (53, 21), (53, 26), (45, 29), (42, 31), (35, 31), (32, 29), (26, 27), (26, 20), (26, 11), (29, 5), (35, 3))
# ---- the glade where everything opened at once, and the lanes to it
R((12, 13), (15, 10), (20, 10), (22, 13), (21, 18), (18, 21), (13, 20), (11, 17)); R((15, 19), (19, 19), (19, 28), (16, 28)); d.run('.', 4, (19, 12), (24, 6), (32, 3), (37, 2))
# ---- the way in from the Sanctuary's root-arch
R((-1, 27.5), (5, 27.5), (11, 29), (17, 27), (24, 28), (32, 33), (31, 37), (25, 35), (21, 34), (20, 36), (17, 36), (16, 33), (10, 34), (4, 33), (-1, 33))
# ---- where the threads hang, north-east, and along the bank to the hive
R((50, 22), (55, 23), (55, 18), (57, 15), (61, 15), (63, 18), (61, 23), (60, 28), (66, 31), (68, 37), (68, 43), (63, 46), (57, 46), (55, 41), (57, 35), (56, 29), (51, 27))
# ---- down the river
R((33, 32), (45, 32), (48, 36), (46, 41), (47, 47), (46, 52), (45, 57), (43, 62), (42, 69), (34, 69), (33, 61), (27, 59), (27, 53), (30, 51), (19, 51), (19, 47), (29, 45), (30, 40), (31, 35))
# ---- the west loom, and the way up to it
R((9, 46), (12, 44), (18, 44), (19, 49), (15, 52), (10, 52)); R((12, 52), (17, 52), (20, 54), (28, 54), (28, 58), (20, 58), (12, 56))
# ---- under the hive
R((49, 38), (53, 39), (53, 44), (53, 47), (56, 50), (62, 50), (61, 55), (59, 58), (58, 63), (54, 63), (52, 58), (49, 58), (44, 57), (45, 48), (49, 43))
# ---- the amber
A = lambda *p: d.area('=', *p)
A((29, 23), (32, 20), (44, 20), (47, 21), (51, 22), (50, 25), (45, 27), (43, 32), (35, 32), (33, 28), (29, 26)); A((35, 30), (43, 30), (46, 34), (45, 38), (41, 42), (43, 45), (44, 49), (41, 51), (35, 51), (32, 48), (32, 43), (34, 40), (33, 37), (33, 33))
d.run('=', 5, (38, 49), (41, 53), (41, 57), (37.5, 61), (38.5, 70)); d.run('=', 3, (30, 24), (26, 25)); d.run('=', 3, (50, 24), (55, 26), (58, 30)); d.run('=', 2, (34, 45), (28, 47.5), (23, 50))
d.area('.', (37, 34), (40, 34), (41, 36), (39, 38), (37, 37), on='=')
# ---- how high.  One bank, from the north edge round the lake and the hive and off the east side; and one coming in from the west with the old loom on the end of it
hi = Canvas(76, 68, '1'); V = lambda n, *p: hi.area(n, *p)
V('2', (21, -2), (22, 8), (21, 17), (23, 24), (24, 28), (28, 31), (33, 32), (45, 32), (50, 30), (52, 34), (53, 38), (53, 45), (56, 49), (63, 49), (69, 48), (72, 51), (78, 52), (78, -2)); V('3', (23, -2), (24, 7), (24, 17), (24, 24), (26, 28), (32, 31), (44, 31), (49, 29), (54, 31), (54, 36), (54, 40), (54, 44), (57, 48), (63, 48), (69, 46), (73, 48), (78, 48), (78, -2))
V('2', (-2, 38), (6, 39), (13, 38), (19, 41), (21, 44), (20, 51), (17, 54), (9, 54), (4, 57), (-2, 57)); V('3', (-2, 40), (6, 42), (12, 41), (18, 42), (19, 45), (19, 50), (16, 53), (8, 53), (4, 54), (-2, 54))
# ---- roads, where there's no amber to walk on
d.run('_', 3, (38.5, -2), (38, 2), (31, 5), (28, 10), (28, 19), (30, 23), off='='); d.run('_', 3, (-2, 30.5), (8, 30.5), (16, 30), (24, 31.5), (31, 35), (34, 36), off='='); d.run('_', 2, (17, 30), (18, 24), (16, 19), off='='); d.run('_', 2, (14, 54), (20, 56), (30, 56), (38, 56), off='='); d.run('_', 2, (42, 52), (47, 51), (55, 53), (59, 52), off='='); d.run('_', 3, (59.5, 53), (59.5, 49), off='=')
# ---- long grass
G = lambda k, *p: d.area(k, *p, on='.')
G('g', (45, 32), (48, 36), (46, 41), (44, 40), (46, 36)); G('g', (29, 40), (32, 40), (32, 46), (29, 46)); G('g', (43, 57), (46, 53), (50, 55), (52, 58), (45, 58)); G('g', (24, 11), (28, 7), (28, 13), (26, 19)); G('g', (48, 18), (53, 21), (53, 23), (49, 21)); G('g', (33, 58), (36, 60), (36, 68), (34, 68)); G('g', (62, 40), (68, 38), (68, 43), (63, 46))
G('"', (0, 32), (9, 32), (18, 32), (24, 34), (26, 36), (10, 34), (0, 34)); G('"', (12, 13), (15, 10), (16, 13), (14, 17), (11, 18)); G('"', (56, 27), (60, 26), (62, 30), (58, 34), (56, 32)); G('"', (19, 57), (28, 57), (28, 59), (20, 59)); G('"', (55, 55), (60, 54), (60, 58), (55, 57)); G('"', (49, 39), (52, 39), (53, 45), (50, 46)); G('"', (4, 27), (12, 28), (15, 28), (10, 30), (4, 29)); G('p', (17, 10), (21, 10), (22, 14), (19, 16), (18, 13)); G('p', (12, 18), (15, 17), (15, 21), (13, 21))
COVER = d.text()
KEY = dict(g='tg_gold', p='tg_pink')
h = Sketch(76, 68, 53, rock('brown'), "0-67| 1", COVER, KEY, wood=['x_tree_dry'], roads=[('auto', 'DirtDark', 'rejuvenation'), ('auto', 'Dirt', 'rejuvenation')], steps='brown', shade='e', hedge='dry')
h.ht = hi.g.astype(int); h.settle()
h.flight(36, 30, 6, 2, 'brown'); h.flight(13, 52, 3, 2, 'brown'); h.flight(58, 47, 3, 2, 'brown')
h.put('pf_g_elder', 32, 9); h.wild[9:17, 32:44] = True; h.cleared[9:17, 32:44] = False; h.noplant[9:21, 32:44] = True
h.put('pf_g_tree6', 57, 33)
# ---- amber is sand with a thousand years of sap on it; the light only gets into it away from the edge.  And there are things in it
sap = ND.binary_erosion(np.pad(h.c == '=', 1, mode='edge'), np.ones((3, 3)))[1:-1, 1:-1]; line = h.roles()
sap &= np.array([[(x, y) not in line for x in range(76)] for y in range(68)])
h.raws += [(2, int(x), int(y), K.P1('dye_yellow0')) for y, x in np.argwhere(sap)]
sand = RC.vauto('rejuvenation', 'Dirt', 0)
for n, x, y in (('mn_leaves0', 34, 23), ('mn_leaves1', 35, 24), ('mn_leaves2', 41, 25), ('mn_leaves1', 46, 23), ('mn_leaves0', 40, 22), ('wr_bones0', 32, 24), ('cs_shell0', 38, 25), ('mn_leaves1', 35, 38), ('cv_fung1', 43, 36), ('mn_leaves2', 38, 41), ('wr_bones1', 36, 49), ('mn_leaves0', 40, 53), ('mn_leaves2', 41, 56), ('cs_shell1', 37, 61), ('mn_leaves1', 37, 64), ('cv_fung1', 39, 65)):
    if sap[y, x]: h.raws += [(0, x, y, sand), (1, x, y, K.P1(n))]
    else: print('not in the amber:', n, x, y)
for n, x, y in (
# ---- the lake: what is still coming out of the tree, and where it has run over the edge
                ('cr_orange_t', 33, 18), ('cr_orange_t', 43, 18), ('cr_yellow_t', 31, 19), ('cr_orange_e', 45, 19), ('cr_yellow_e', 30, 25), ('cr_orange_c', 46, 27), ('cr_orange_e', 34, 27), ('cr_yellow_e', 43, 27), ('cr_yellow_c', 58, 30), ('cr_orange_c', 26, 23),
# ---- the shrine
                ('pf_shrine', 38, 32), ('gw_cocoons', 37, 33), ('gw_cocoons', 40, 33), ('pf_p_web1', 39, 35), ('cr_yellow_c', 46, 33),
# ---- the west loom, between two trunks
                ('pf_g_tree2', 10, 42), ('pf_g_tree2', 16, 42), ('pf_p_loom', 14, 46), ('gw_drape1', 13, 43), ('gw_drape0', 15, 43), ('gw_spool', 10, 48), ('nt_log', 16, 50),
# ---- the middle one, that the river has got to: its trunks stand in it
                ('pf_g_tree2', 33, 42), ('pf_g_tree2', 40, 42), ('pf_p_loom', 38, 46), ('gw_drape0', 36, 43), ('gw_drape1', 38, 43), ('cr_orange_c', 33, 48), ('cr_yellow_e', 43, 47),
# ---- the one under the hive, and the hive
                ('pf_g_tree2', 56, 40), ('pf_p_loom', 60, 43), ('gw_drape1', 59, 41), ('gw_cocoons', 62, 43), ('cr_yellow_e', 57, 39), ('cr_yellow_c', 63, 40), ('cr_orange_c', 65, 42), ('cr_yellow_c', 66, 39), ('hb_keg', 59, 40) if 0 else ('cr_yellow_c', 62, 42),
# ---- where the threads hang
                ('gw_drape0', 55, 15), ('gw_drape1', 60, 14), ('pf_p_web', 56, 14), ('gw_cocoons', 57, 18), ('gw_cocoons', 61, 18), ('pf_p_web1', 59, 20), ('nt_log', 60, 22),
# ---- the glade where everything opened at once
                ('nt_azalea1', 14, 11), ('nt_azalea2', 20, 15), ('nt_azalea0', 13, 14), ('nt_azalea1', 20, 18), ('nt_shrub1', 17, 9), ('nt_shrub1', 12, 16),
# ---- Woodward's man: the tent, the fire he can't get to light, and why
                ('wr_tent_w', 28, 50), ('sh_campfire', 29, 53), ('fw_wood', 32, 52), ('hb_barrel2', 27, 52), ('pf_logbench', 31, 58),
# ---- under the hive, and the way down to the Rootway
                ('nt_log', 48, 48), ('nt_log', 46, 43), ('nt_stump_big', 59, 55), ('ak_fern', 50, 57),
# ---- the root-arch: two old trees that have grown into each other over the road
                ('pf_g_tree4p', 0, 21), ('pf_g_tree4p', 1, 32), ('gw_drape0', 3, 27), ('pf_signpost', 8, 27), ('pf_signpost', 34, 62), ('nt_log', 12, 32), ('ak_fern', 24, 33), ('pf_g_tree2', 29, 12) if 0 else ('ak_fern', 25, 17), ('pf_stonebench', 31, 21) if 0 else ('ak_fern', 41, 5)): h.put(n, x, y)
for x, y in ((35, 21), (41, 22), (38, 24), (45, 24), (33, 25), (39, 36), (36, 55), (16, 13), (61, 39)): h.put('pf_glow', x, y)
for n, x, y in (('x_tree_rust', 47, 36), ('x_tree_dry', 21, 53), ('sp:olive', 51, 54), ('x_tree_rust', 53, 24) if 0 else ('x_tree_dry', 62, 25), ('sp:blossom', 13, 9), ('sp:pink', 22, 15), ('x_tree_rust', 52, 29) if 0 else ('x_tree_dry', 67, 35), ('x_tree_rust', 40, 5)): h.tree(n, x, y)
for t, *at in ((4941, (16, 12), (17, 12), (16, 14), (17, 14), (14, 16), (15, 16)), (4939, (18, 17), (19, 17), (18, 18)), (4940, (14, 14), (15, 14), (19, 14)), (5651, (17, 20), (18, 20), (21, 12)), (5638, (12, 47), (13, 49)), ('nt_fern0', (22, 47), (24, 46), (27, 46), (31, 44), (20, 50), (47, 40), (51, 43), (56, 54), (57, 24), (55, 21), (60, 28), (58, 32), (64, 33), (44, 54), (46, 50), (10, 29), (22, 29), (27, 32), (32, 9), (28, 3)), ('nt_fern1', (23, 46), (48, 41), (56, 55), (56, 21), (65, 34), (45, 51), (23, 29), (21, 57))): h.tile(t, *at)
# ---- who lives here
for who, x, y, does, path, face, why in (
    ('SAWSBUCK', 32, 27, 'stands', (), 'right', "licks the edge of the amber, the way its mother did in the same place"), ('DEERLING', 31, 26, 'stands', (), 'right', "is being shown how"), ('DEERLING', 28, 24, 'grazes', (), 'right', "isn't watching"),
    ('HERACROSS', 47, 22, 'stands', (), 'left', "has a piece to itself and one eye on Old Pincer"), ('PINSIR', 35, 26, 'stands', (), 'up', "a young one, practising standing like that"),
    ('BUTTERFREE', 34, 19, 'flies', ((40, 24), (46, 21), (43, 26), (36, 25)), 'right', 'in and out of the light under the crown'), ('BUTTERFREE', 36, 18, 'flies', ((42, 23), (47, 20), (44, 26), (37, 26)), 'right', 'with it'), ('BEAUTIFLY', 45, 25, 'flies', ((38, 22), (31, 22), (35, 27)), 'left', 'the other way about'),
    ('BEEDRILL', 57, 32, 'flies', ((64, 34), (66, 41), (58, 42)), 'right', 'goes round the Old Hive Tree, on guard'), ('BEEDRILL', 66, 38, 'flies', ((62, 44), (56, 38), (60, 32)), 'left', 'goes round the other way, on guard against the first one'),
    ('COMBEE', 59, 39, 'flies', ((55, 28), (50, 24), (45, 22)), 'up', 'from the hive to the lake and home'), ('COMBEE', 60, 38, 'flies', ((56, 27), (51, 23), (46, 21)), 'up', 'the second in the line'), ('COMBEE', 61, 37, 'flies', ((57, 26), (52, 22), (47, 20)), 'up', 'the third'),
    ('VESPIQUEN', 64, 43, 'stands', (), 'left', "whose tree it is. She'd like somebody to tell the Beedrill"), ('TEDDIURSA', 58, 38, 'stands', (), 'right', 'under the hive, thinking about it. It has been told no'), ('URSARING', 65, 38, 'sleeps', (), 'right', "told it no, and then had some"),
    ('CHARJABUG', 14, 49, 'stands', (), 'up', "keeps the strings charged for Galvantula, and doesn't care for the tune"), ('CHARJABUG', 12, 50, 'stands', (), 'right', 'the other one likes it'),
    ('LEAVANNY', 37, 48, 'stands', (), 'right', 'has the middle loom, and works with her feet in the amber'), ('ORBEETLE', 42, 38, 'stands', (), 'left', "has been reading the shrine for a year. It's got to the second line"),
    ('CENTISKORCH', 27, 55, 'sleeps', (), 'right', "asleep on the firewood side of the fire. That's why there isn't one"), ('SHUCKLE', 45, 36, 'stands', (), 'left', 'is making something out of sap and berries. Ready in about forty years'),
    ('AUDINO', 19, 13, 'sleeps', (), 'left', 'overcome by the perfume'), ('RIBOMBEE', 14, 12, 'flies', ((18, 11), (21, 14), (17, 18), (13, 16)), 'right', "can't decide"), ('RIBOMBEE', 20, 16, 'flies', ((16, 18), (13, 15), (16, 11)), 'left', "can't either"), ('DOLLIV', 17, 18, 'stands', (), 'down', 'opened at once with everything else and is a bit embarrassed about it'),
    ('DUSTOX', 59, 22, 'flies', ((55, 24), (58, 28), (61, 24)), 'left', 'keeps getting its wings in the threads'), ('SPINARAK', 57, 21, 'stands', (), 'up', 'waits for that'),
    ('PARASECT', 58, 53, 'grazes', (), 'left', 'came up out of the Rootway for the leaves'), ('PARASECT', 54, 58, 'grazes', (), 'right', 'the same'), ('SHIINOTIC', 54, 61, 'sleeps', (), 'left', 'the lamp at the bottom of the steps'),
    ('GREEDENT', 24, 47, 'walks', ((31, 47), (31, 44)), 'right', 'is burying lumps of amber. It thinks they are nuts, and in a thousand years it will be right about the leaves'), ('LOKIX', 7, 32, 'bolts', (), 'right', 'keeps to the shade of the root-arch'), ('CATERPIE', 10, 31, 'walks', ((10, 29),), 'up', 'crossing the road before the summer')): h.life(who, x, y, does, path, face, why)
# ---- the wood goes gold as it gets near the amber, and red round the lake
leaf = Canvas(76, 68, 'o')
leaf.area('g', (8, 24), (20, 22), (22, 6), (34, -2), (48, -2), (56, 10), (66, 14), (72, 30), (72, 46), (64, 54), (62, 66), (50, 70), (28, 70), (24, 62), (8, 60), (6, 42), (16, 36)); leaf.area('r', (24, 6), (31, 6), (34, 4), (45, 6), (52, 12), (56, 17), (54, 31), (48, 41), (44, 32), (30, 32), (24, 27)); leaf.area('b', (8, 10), (14, 6), (22, 6), (25, 12), (23, 20), (20, 24), (12, 24), (8, 18))
SORTS = dict(o=['tr_oak2', 'sp:olive', 'tr_oak', 'tr_oak2', 'sp:olive'], g=['x_tree_dry', 'x_tree_dry', 'sp:olive', 'x_tree_dry', 'sp:olive'], r=['x_tree_rust', 'x_tree_dry', 'x_tree_rust', 'x_tree_dry', 'x_tree_dry'], b=['sp:blossom', 'sp:pink', 'sp:blossom', 'sp:blossom', 'sp:olive'])
h.deepwood(*h.woods); h.woods = None
for i, t in enumerate(h.items):
    if t[1] in h.lattice: k = SORTS[leaf.g[min(max(t[5] + 1, 0), 67), min(max(t[4] + 1, 0), 75)]]; h.items[i] = (*t[:3], k[(t[4] // 3 * 2 + t[5] // 2) % 5], *t[4:])
bushes = h.brush; dry = {(K.P1(t) if isinstance(t, str) else t): g for t, g in zip(themes.TINT['hedge_dry'], (4852, 4853, 4854))}; floor = h.under
def brush(L, ts):
    bushes(L, ts)
    for y, x in np.argwhere((leaf.g == 'o') | (leaf.g == 'b')):
        for z in (1, 2): L[z, y, x] = dry.get(int(L[z, y, x]), L[z, y, x])
def under(L):
    floor(L); m = h.two(h.wild & ~h.cl) & ~h.wet; s2 = shapes(m)
    for y, x in np.argwhere(m & ((leaf.g == 'o') | (leaf.g == 'b'))): L[0, y, x] = K.P1('wf_g%02d' % s2[y, x])
h.brush = brush; h.under = under
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
