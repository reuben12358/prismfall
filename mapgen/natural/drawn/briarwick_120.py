"""Briarwick (120), the weavers' village, drawn by Aster.

WHAT IT IS.  The town that was built round the trees instead of out of them.  The guild, the gym, the lantern house and the cutter's house are inside living ones, and there isn't a straight
street in the place, because the trees were there first: the streets go round them the way a thread goes round a warp.
THE BIG THING.  The trees.  A dozen giants, no two in a row, with the oldest up on the bank at the head of the town; and silk strung from one to the next with lanterns on it, so that
walking through Briarwick is walking under something somebody made.
WHO LIVES HERE.  The ones who do the work.  Leavanny at the looms, Galvantula minding the spools, Smeargle up to its elbows in the vats, Ledian lighting the lamps, and a Leavanny taking a
class of small ones across the square.
SMALL PLACES.  The pink tree on its island in the dyers' pond, and the boat somebody rows over to sit under it.  The well where everybody waits for everybody.  The buns, and who's after them.
And over in the east, by the pylon, the only stump in Briarwick.  Somebody has put flowers on it.
0 the town, 2 the bank with the old tree, 3 to 5 the chalk either side of the north gate, where the lane down from Spinners' Rise comes in."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 64, '#'); R = lambda *p: d.area('.', *p)
# ---- up on the bank: the shrine corner, the lantern house, the old tree, the north gate
R((18, 6), (24, 5), (30, 6), (31, 12), (42, 12), (43, 9), (47, 9), (50, 5), (50, -1), (59, -1), (59, 5), (57, 10), (51, 12), (44, 14), (43, 16), (27, 16), (20, 14), (18, 10))
# ---- the town
R((20, 15), (27, 17), (42, 17), (43, 19), (51, 19), (53, 24), (57, 24), (58, 17), (60, 14), (69, 15), (69, 27), (71, 29), (71, 36), (67, 38), (67, 56), (62, 59), (45, 59), (40, 62), (39, 65), (33, 65), (33, 60), (24, 59), (17, 57), (14, 53), (12, 42), (13, 28), (13, 22), (16, 18))
R((2, 28), (9, 28), (9, 34), (7, 40), (6, 50), (8, 58), (4, 58), (2, 48), (3, 38))
# ---- the water: over the bank, past the guild and the vats, round the island and out
d.run('~', 4, (11, -3), (11, 17), (10, 20), (9, 25), (9, 33), (10, 38), (11, 43)); d.area('~', (8, 42), (13, 41), (17, 42), (19, 45), (22, 46), (23, 49), (21, 52), (17, 53), (14, 55), (12, 57), (9, 57), (7, 52), (7, 46)); d.run('~', 4, (11, 55), (10, 59), (11, 66))
d.area('.', (13, 47), (17, 47), (18, 49), (16, 51), (13, 50), on='~')
d.area('#', (25, -2), (45, -2), (45, 1), (25, 1))                                                                                  # the last row of the Rise's wood
# ---- the streets.  They go round
d.area('=', (38, 27), (46, 27), (49, 29), (51, 31), (51, 33), (48, 35), (45, 36), (36, 36), (33, 34), (33, 31), (35, 29), off='~')
d.run('_', 3, (36, 66), (36, 60), (34, 56), (34, 52), (36.5, 48), (37, 45), (35, 41), (34, 38), (35, 35), off='~='); d.run('_', 3, (36, 30), (32.5, 26), (32, 21), (34, 18.5), (36.5, 18), (36.5, 13.5), off='~='); d.run('_', 3, (39.5, 29), (39.5, 21), (37, 18), off='~=')
d.run('_', 3, (33, 32), (28, 32.5), (22, 32), (17, 30.5), (9, 31), (4, 31), off='~='); d.run('_', 3, (17.5, 27), (17.5, 31), off='~='); d.run('_', 2, (18, 32), (18, 37), (20, 41), (23, 45), (30, 45.5), (35, 46), off='~=')
d.run('_', 3, (51, 31), (57, 32), (64, 31.5), (69, 31.5), off='~='); d.run('_', 3, (60.5, 24), (60.5, 31), off='~='); d.run('_', 2, (67, 27), (67, 31), off='~=')
d.run('_', 3, (48, 37), (48, 42), (53, 46), (59, 46.5), (65, 47), (66, 52), (64, 57.5), (53, 57.5), (43, 58), (37, 58), off='~='); d.run('_', 2, (43, 51), (43, 57), off='~='); d.run('_', 2, (28, 57), (34, 58), off='~=')
d.run('_', 2, (36, 14.5), (30, 14.5), (26, 12), (26, 9), off='~='); d.run('_', 2, (27, 12), (22, 12.5), (22, 16), (25, 19), (31, 20), off='~='); d.run('_', 3, (38, 14.5), (43, 13.5), (48, 11), (51, 7), (54, 3), (54, -3), off='~=')
# ---- the two gates, square for square as they were: a barricade shuts the north one and the first scene waits at the south one, and there must be no way round either
for y, a, b in ((0, 52, 55), (1, 51, 56), (2, 52, 57), (60, 33, 38), (61, 33, 38), (62, 34, 38), (63, 35, 37)):
    for x in range(72):
        if d.g[y, x] in '._=' and not a <= x <= b: d.g[y, x] = '#'
# ---- how high
hi = Canvas(72, 64, '0'); V = lambda n, *p: hi.area(n, *p)
V('1', (-2, 18), (4, 18), (7, 15), (14, 15), (14, 17), (20, 17), (20, 15), (25, 15), (27, 17), (43, 17), (46, 16), (52, 15), (58, 13), (65, 12), (74, 13), (74, -2), (-2, -2))
V('2', (-2, 16), (4, 16), (7, 14), (25, 14), (28, 16), (42, 16), (46, 14), (52, 13), (58, 11), (65, 10), (74, 11), (74, -2), (-2, -2))
V('3', (-2, 5), (5, 5), (7, 4), (15, 4), (20, 2), (25, 0), (42, 0), (45, 4), (49, 4), (50, 2), (50, -2), (-2, -2)); V('3', (59, -2), (59, 4), (61, 7), (66, 8), (74, 8), (74, -2)); V('4', (61, -2), (61, 3), (64, 5), (74, 5.5), (74, -2)); V('5', (63, -2), (63, 1.5), (67, 3), (74, 3), (74, -2))
COVER = d.text()
KEY = {}
h = Sketch(72, 64, 53, rock('chalk'), "0-63| 0", COVER, KEY, wood=['sp:silk0'], roads=[('auto', 'DirtDark', 'rejuvenation'), ('street', 'warm')], steps='chalk')
h.ht = hi.g.astype(int); h.settle()
h.flight(21, 13, 2, 2, 'chalk'); h.flight(35, 15, 3, 2, 'chalk')
h.planks(5, 29, 11, 32, 'pier')
h.put('pf_g_elder', 30, 1); h.house('pf_g_tree6', 17, 26); h.house('pf_g_tree4', 26, 8); h.house('pf_g_tree4', 60, 23); h.house('pf_g_tree4', 42, 50); h.house('red_care', 47, 25); h.house('blue_mart', 29, 43); h.put('sh_big', 55, 34)
h.house('gl_shed', 66, 26); h.house('gl_shed', 51, 40); h.house('turn_cot', 27, 55)
h.keep(120, (22, 22, 28, 28), (51, 51, 63, 55)); h.lay(120, 36, 36, 42, 38, skip={4852, 4853, 4854, 4838}); h.lay(120, 63, 29, 70, 33, skip={4852, 4853, 4854, 4838})
# ---- the giants nobody lives in, that the streets go round
for n, x, y in (('pf_g_tree4p', 33, 17), ('pf_g_tree2', 40, 21), ('pf_g_tree2', 22, 35), ('pf_g_tree4p', 46, 45), ('pf_g_tree4p', 28, 56), ('pf_g_tree4p', 40, 56), ('pf_g_tree4p', 64, 13), ('pf_g_tree4p', 43, 3), ('pf_g_tree2', 5, 21)): h.put(n, x, y)
for n, x, y in (
# ---- the gate, and its lanterns
                ('pf_signpost', 38, 57), ('pf_planter1', 31, 54), ('pf_lantern', 32, 48), ('pf_lantern', 39, 42),
# ---- the old tree: silk off its lowest branches, a terrace to wait on
                ('pf_signpost', 40, 11), ('gw_drape0', 30, 9), ('gw_drape1', 40, 8), ('pf_planter0', 33, 14), ('pf_planter2', 39, 14), ('pf_stonebench', 29, 13), ('pf_signpost', 51, 3), ('pf_logbench', 49, 5),
# ---- silk, from giant to giant, wherever two of them are near enough
                ('pf_p_web1', 28, 3), ('pf_p_web1', 20, 21), ('pf_p_web1', 44, 48), ('gw_cocoons', 45, 47), ('pf_p_web1', 62, 18), ('gw_drape0', 20, 23), ('pf_p_web1', 4, 36), ('gw_cocoons', 5, 38), ('pf_p_web1', 4, 43), ('gw_cocoons', 5, 48),
# ---- the shrine they keep swept, the lantern house with a lamp out for every night of the week
                ('pf_shrine', 20, 6), ('pf_lantern', 23, 5), ('pf_lantern', 29, 8), ('pf_wlamp', 24, 8), ('nt_shrub1', 18, 7),
# ---- the guild: spools in, bales out
                ('gw_spool', 13, 26), ('gw_spool', 20, 28), ('sh_crates', 15, 27) if 0 else ('hb_boxes2', 20, 26) if 0 else ('hb_keg', 14, 29),
# ---- the vats, and what has just come out of them
                ('pf_p_vat_r', 13, 34), ('pf_p_vat_b', 13, 36), ('pf_p_vat_y', 12, 38), ('pf_p_laundry', 14, 33), ('pf_p_laundry', 14, 40), ('gw_rack', 20, 34), ('hb_barrel2', 13, 39), ('gw_rack', 20, 37),
# ---- the pond: the washing stage, the boat, the pink tree
                ('hb_boat1', 18, 50), ('hb_post1', 16, 44), ('nt_reed1', 7, 50), ('nt_reed1', 21, 47), ('nt_reed1', 14, 53), ('nt_reed1', 12, 41), ('nt_lily', 10, 47), ('nt_lily', 19, 47), ('nt_lily', 9, 53),
# ---- the square: the well, four stalls, benches that look at it
                ('pf_well', 41, 30), ('pf_logbench', 38, 31), ('pf_logbench', 44, 33) if 0 else ('pf_logbench', 41, 34) if 0 else ('pf_planter3', 47, 29), ('pf_morris', 38, 29), ('pf_stall0', 29, 27), ('pf_stall4', 46, 32), ('pf_stall1', 36, 33), ('pf_stall3', 41, 39), ('pf_wlamp', 34, 28), ('pf_wlamp', 52, 27), ('pf_wlamp', 32, 36), ('pf_wlamp', 45, 38),
# ---- by the Center, by the houses
                ('sh_crates', 51, 24), ('pf_planter0', 43, 27), ('pf_planter1', 50, 26), ('hb_washline', 53, 20) if 0 else ('nt_shrub1', 52, 20), ('hb_barrel2', 33, 43), ('pf_planter2', 26, 45), ('hb_washline', 21, 55) if 0 else ('hb_washline', 31, 52), ('hb_washline', 65, 20), ('hb_barrel2', 23, 51), ('pf_stonebench', 58, 24) if 0 else ('pf_wlamp', 62, 26), ('fw_wood', 63, 27), ('hb_barrel2', 64, 25), ('pf_logbench', 62, 16), ('pf_lantern', 63, 14),
# ---- the cutter's: what fell down by itself, and a sapling put in for every one
                ('nt_log', 38, 50), ('nt_log', 39, 51), ('fw_wood', 38, 49), ('gl_tables', 47, 52),
# ---- the chapel's few graves, and by the pylon the stump
                ('nt_stump_big', 67, 34), ('lm_pylon_off', 69, 27), ('hb_boxes', 70, 31), ('hb_crates4', 55, 56) if 0 else ('pf_wlamp', 52, 45), ('pf_wlamp', 66, 47), ('pf_logbench', 60, 49),
# ---- the mulberries
                ('hb_boxes', 6, 34)): h.put(n, x, y)
for n, x, y in (('nt_blossom', 14, 48), ('nt_lime', 3, 34), ('nt_lime', 6, 37), ('nt_lime', 3, 39), ('nt_lime', 6, 42), ('nt_lime', 3, 44), ('nt_lime', 2, 26), ('tr_oak2', 21, 16), ('tr_oak2', 28, 17), ('tr_oak2', 54, 27), ('tr_oak2', 53, 21), ('sp:silk0', 55, 19), ('tr_oak2', 16, 14), ('tr_oak2', 57, 7), ('sp:silk0', 25, 41), ('sp:silk0', 30, 35), ('tr_oak2', 45, 41), ('sp:silk0', 50, 48), ('sp:silk1', 55, 49), ('tr_oak2', 68, 48), ('tr_pine', 39, 53), ('tr_pine', 41, 54), ('tr_pine', 38, 55), ('nt_lime', 6, 47), ('nt_lime', 3, 49), ('tr_oak2', 13, 55), ('sp:silk0', 15, 57)): h.tree(n, x, y)
# lanterns on the silk, from one thing that can hold it to the next
for y, x0, x1 in ((57, 34, 39), (42, 33, 38), (35, 26, 29), (28, 35, 51), (16, 24, 27), (45, 53, 54)):
    for x in range(x0, x1 + 1): h.tile('pf_lstring%d' % (x % 3), (x, y))
for t, *at in ((672, (67, 39), (67, 42)), (680, (67, 40), (67, 43)), (4939, (66, 41), (68, 41), (56, 48), (57, 48), (58, 48), (56, 49), (57, 49), (58, 49)), ('wr_frost0', (67, 29), (71, 29), (68, 33)), ('wr_frost1', (68, 28), (66, 29)), ('wr_frost2', (71, 28), (69, 33)), (4941, (25, 46), (28, 46), (22, 57), (23, 57), (24, 57), (22, 58), (23, 58), (18, 11), (19, 11), (18, 12)), (4939, (57, 21), (57, 22), (57, 23), (64, 21), (64, 22), (64, 23)), (4940, (30, 48), (31, 48), (30, 49), (31, 49), (21, 53), (22, 53), (23, 53), (21, 55), (22, 55), (23, 55)), (5658, (52, 47), (53, 48), (31, 10), (32, 10)), (5651, (52, 22), (52, 23)), (5639, (68, 33), (19, 9), (20, 9))): h.tile(t, *at)
for x, y in ((41, 4), (38, 19), (44, 45)):                                                                                                   # the big web, without the loose curl that comes with it
    for t, i, j in ((17746, 0, 0), (17747, 1, 0), (17749, 0, 1), (17750, 1, 1), (17751, 2, 1)): h.tile(t, (x + i, y + j))
h.planks(17, 44, 19, 45, 'pier'); h.noplant[38:46, 65:69] = True                                       # no wood over the graves
# ---- who lives here
for who, x, y, does, path, face, why in (
    ('LEAVANNY', 24, 29, 'stands', (), 'up', 'works the second loom. The town has never been able to say which of them taught the other'),
    ('LEAVANNY', 36, 43, 'walks', ((37, 45), (36, 49)), 'down', 'takes the little ones across the road'), ('SEWADDLE', 36, 42, 'walks', ((37, 44), (36, 48)), 'down', 'holding on'), ('SEWADDLE', 35, 41, 'walks', ((36, 43), (36, 47)), 'down', 'holding on'), ('SEWADDLE', 35, 40, 'walks', ((35, 42), (36, 46)), 'down', 'has seen a bun'),
    ('GALVANTULA', 19, 28, 'stands', (), 'right', "minds the guild's spools. Nobody has ever stolen one"), ('SMEARGLE', 15, 36, 'stands', (), 'left', 'stirs the blue with its tail, and is blue to the ears'),
    ('LEDIAN', 28, 10, 'flies', ((33, 13), (34, 20), (36, 27), (33, 39)), 'down', 'the lamplighter. Goes round every one of them, twice a day'), ('DUSTOX', 25, 7, 'flies', ((24, 6), (23, 8)), 'left', 'has found the lantern house and is very happy'),
    ('RIBOMBEE', 16, 50, 'grazes', (), 'left', 'the pink tree is hers this week'), ('SURSKIT', 10, 47, 'swims', ((10, 53), (15, 53), (10, 54), (10, 44)), 'right', 'goes round and round the island'),
    ('FIDOUGH', 39, 41, 'stands', (), 'right', "waits by the bun-seller, who says he hasn't got any left for it. He has"), ('SKWOVET', 44, 41, 'bolts', (), 'left', "didn't wait"),
    ('PHANTUMP', 66, 36, 'stands', (), 'right', 'stands by the stump. It came the night after the tree went'),
    ('WOOLOO', 20, 30, 'stands', (), 'up', 'came down from the Rise to be weighed'), ('CATERPIE', 5, 41, 'grazes', (), 'left', 'eats mulberry all day, for the good of the town'), ('CATERPIE', 6, 45, 'sleeps', (), 'left', 'has eaten enough, for the good of the town'),
    ('PIDOVE', 7, 30, 'stands', (), 'right', "the fancier's best one. It always comes back"), ('KRICKETUNE', 36, 39, 'stands', (), 'right', 'plays for the singer, a little behind')): h.life(who, x, y, does, path, face, why)
for who, x, y, does, path, face, why in (
    ('WOOLOO', 21, 30, 'stands', (), 'left', 'the second in the queue'), ('WOOLOO', 22, 30, 'stands', (), 'left', "the third, who is beginning to think there's something wrong at the front"),
    ('PIDOVE', 6, 31, 'sleeps', (), 'right', 'always comes back too, but later'), ('GOGOAT', 60, 57, 'walks', ((46, 57),), 'left', 'takes the bales from the spinning shed to the street and comes back empty'),
    ('MARILL', 18, 44, 'stands', (), 'left', "beats the dye out of the cloth on the washing stage"), ('YANMA', 9, 45, 'flies', ((15, 43), (20, 49), (11, 54)), 'right', 'has the pond to itself from about four'),
    ('SKITTY', 25, 57, 'sleeps', (), 'left', 'the bread oven is on the other side of this wall'), ('FROSMOTH', 42, 11, 'flies', ((38, 13), (32, 12), (28, 9), (41, 7)), 'left', 'spins the winter thread, and rests in the old tree'),
    ('SPINARAK', 38, 45, 'stands', (), 'up', 'restrings the lanterns when one drops'), ('COMBEE', 57, 20, 'flies', ((64, 21), (60, 25)), 'right', 'from the blue bed to the other blue bed'),
    ('NICKIT', 49, 42, 'stands', (), 'up', "thinks the woman with the basket hasn't noticed")): h.life(who, x, y, does, path, face, why)
# ---- the wood round the town: silk to the south, where you came from, and the plain oaks of the Rise to the north
leaf = Canvas(72, 64, '#'); leaf.area('n', (-2, -2), (74, -2), (74, 12), (56, 16), (44, 20), (30, 8), (16, 8), (-2, 12)); leaf.area('d', (-2, 22), (4, 24), (3, 60), (30, 62), (30, 66), (-2, 66)); leaf.area('d', (74, 26), (70, 40), (70, 58), (44, 62), (46, 66), (74, 66))
SORTS = {'#': ['sp:silk0', 'sp:silk0', 'sp:sh0', 'sp:silk0', 'sp:silk1'], 'n': ['tr_oak2', 'tr_oak2', 'tr_oak', 'tr_oak2', 'sp:sh1'], 'd': ['sp:silk1', 'sp:silk0', 'sp:silk1', 'sp:sh1', 'sp:silk0']}
north = np.arange(64)[:, None] * np.ones((1, 72), int) < 3; h.deepwood(*h.woods[:4], where=h.wild & ~north); old = len(h.items); h.deepwood(['tr_oak2'], (3, 2), (0, 1), (2, 0), where=h.wild & north); new = set(range(old, len(h.items))); h.woods = None         # along the edge it's the Rise's wood, tree for tree
for i, t in enumerate(h.items):
    if t[1] in h.lattice and i not in new: k = SORTS[leaf.g[min(max(t[5] + 1, 0), 63), min(max(t[4] + 1, 0), 71)]]; h.items[i] = (*t[:3], k[(t[4] // 3 * 2 + t[5] // 2) % 5], *t[4:])
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
