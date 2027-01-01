"""Frostwick (570).
What it is: two half-villages that built two bridges and stopped being two.  A frozen brook was the border; the west bank is Elowen's and lives in its trees, the east bank is Isenmar's and lives under
dragon-heads and antlers, and there's one stone in the square with the same words on it twice.
The big thing: the brook.  It comes over the bank in the north as one sheet of ice and bends its way down through the middle to the sea, and everybody lives facing it.
Who lives here: Swinub that'll pull sledges by spring; the smokehouse Sealeo, who doesn't work there; Spheal on the shingle; the weaver's Leavanny; a Seel that comes up the fisherman's hole to see how he's
doing.  Every chimney's lit.
The small places: the weavers' terrace, with the silk out; the square, with a fire either side of the stone; the old woman's brazier by the water; the jetty and the boats turned over for winter; the
Swinub pen; the courier and his birds up behind the hollow tree.  0 the village, 2 the terrace, 4 the road north."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(60, 48, '#')
R = lambda *p: d.area('.', *p); W = lambda *p: d.area('#', *p)
# ---- the road down from the Rimewood
R((27, -2), (34, -2), (33, 2), (32, 12), (26, 12), (25, 7), (27, 3))
# ---- the weavers' terrace
R((2, 9), (10, 8), (21, 8), (24, 10), (24, 12), (13, 12), (3, 12))
# ---- the west bank
R((8, 14), (12, 14), (13, 18), (24, 16), (26, 11), (33, 10), (31, 18), (30, 24), (32, 31), (33, 36), (30, 41), (28, 45), (18, 44), (9, 44), (8, 49), (3, 49), (3, 43), (1, 41), (1, 35), (3, 28), (5, 24), (7, 19))
# ---- the east bank
R((35, 10), (45, 9), (47, 13), (44, 17), (52, 18), (57, 19), (62, 20), (62, 28), (57, 29), (58, 36), (58, 42), (53, 44), (48, 45), (36, 44), (31, 45), (33, 39), (36, 34), (34, 29), (33, 24), (35, 17))
# ---- the brook
d.area('~', (33, 1.4), (35, 1.4), (37, 3), (36, 6), (32, 6), (32, 3)); d.run('~', 4, (34, 4), (34, 11), (32, 18), (31, 24), (33, 30), (34, 35), (31, 40), (29, 44), off='')
# ---- the sea
d.area('%', (-2, 42), (2, 43), (3, 45), (3, 50), (-2, 50)); d.area('%', (8, 45), (13, 45), (19, 43), (26, 43), (33, 44), (39, 45), (47, 46), (52, 44), (53, 41), (57, 40), (62, 41), (62, 50), (8, 50))
# ---- the street, the square, and what comes off them
d.run('_', 4, (62, 25), (52, 25), (44, 24), (32, 25), (24, 25), off='~%'); d.area('_', (17, 22), (27, 22), (28, 25), (27, 28), (19, 28), (16, 25), on='.'); d.run('_', 3, (18, 25), (11, 26), (8, 22), (10, 14), off='~%'); d.run('_', 3, (28, -2), (28, 11), (27, 16), (26, 24), off='~%')
d.run('_', 3, (11, 26), (11, 31), (8, 36), (5, 41), (5, 50), off='~%'); d.run('_', 2, (8, 37), (14, 37), (21, 38), (28, 37), (34, 37), off='~%'); d.run('_', 2, (36, 37), (43, 37), (49, 37), (56, 36), off='~%'); d.run('_', 3, (44, 25), (44, 30), (45, 36), off='~%')
d.run('_', 2, (41, 22), (41, 25), off='~%'); d.run('_', 2, (49, 22), (49, 25), off='~%'); d.run('_', 2, (6, 11), (10, 11), off='~%')
# ---- wood left standing inside the village, at people's backs
W((13, 14), (24, 14), (24, 16), (13, 16)); W((46, 10), (54, 10), (57, 14), (57, 18), (52, 17), (46, 16)); W((51, 27), (57, 27), (57, 29), (51, 29)); W((11, 40), (17, 40), (16, 44), (9, 44)); W((1, 26), (6, 26), (6, 28), (1, 29))
COVER = d.text()
h = Sketch(60, 48, 52, rock('ice'), "0-47| 0", COVER, {}, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'KristilineWatersFrozen', 'rejuvenation'))                                                 # the same sea as the Causeway's
h.ridges = True
edge(h, 4, (0, 4), (8, 5), (20, 6), (38, 4), (46, 3), (54, 4)); edge(h, 3, (0, 5), (9, 6), (20, 7), (39, 6), (46, 5), (54, 6)); edge(h, 2, (0, 12), (25, 8), (40, 7), (52, 8)); edge(h, 1, (0, 13), (26, 9), (41, 8), (51, 9))
h.settle(); h.wet[5:10, 30:38] = False
h.flight(27, 6, 3, 4, 'ice'); h.flight(9, 12, 3, 2, 'ice'); h.put('fw_fall', 32, 5)
h.planks(28, 23, 34, 26, 'pier'); h.planks(31, 36, 36, 37, 'pier'); h.planks(20, 42, 21, 45, 'pier')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the houses, the hollow trees and the two gates
h.house('pf_g_tree6_ice', 5, 9); h.house('wb_inn', 19, 21); h.house('pf_g_tree6_ice', 40, 21); h.house('wb_smoke', 48, 21); h.house('wb_pc', 6, 34); h.house('ch_chalet_c', 16, 34); h.house('wb_smoke', 40, 34); h.house('wb_hut', 48, 35); h.house('wb_short', 55, 34); P(('wb_gate', 54, 21), ('wb_gate', 3, 40))
P(('fw_smoke_w', 50, 14), ('fw_smoke_w', 8, 27), ('fw_smoke_w', 18, 27), ('fw_smoke_w', 42, 27), ('fw_smoke_w', 49, 29), ('fw_smoke_w', 56, 27))
h.tile('fw_pal_v', *[(58, y) for y in (16, 17, 18, 19, 20, 21, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39)])
# ---- the weavers' terrace: the second tree, the walk between them, and the silk out
P(('pf_g_tree4_ice', 14, 2), ('fw_walk_w', 9, 4), ('fw_walk_h', 10, 4), ('fw_walk_h', 11, 4), ('fw_walk_h', 12, 4), ('fw_walk_h', 13, 4), ('fw_walk_e', 14, 4), ('gw_rack', 11, 8), ('gw_spool', 15, 9), ('gw_rack', 18, 8), ('gw_cocoons', 21, 8), ('pf_wlamp', 3, 8))
# ---- the inn and the square
P(('pf_signpost', 22, 21), ('fw_wood', 11, 20), ('fw_wood', 11, 21), ('hb_barrel2', 13, 21), ('fw_stone', 23, 24), ('fw_brazier', 21, 24), ('fw_brazier', 25, 24), ('pf_logbench', 21, 27), ('pf_logbench', 24, 28), ('fw_ban_e', 27, 21), ('fw_sled', 15, 22), ('fw_ban_i', 35, 26))
P(('fw_stall_e', 15, 25), ('hb_keg', 13, 26))
# ---- the hollow tree, the Border House, the courier's birds
P(('pf_signpost', 43, 21), ('pf_wlamp', 36, 20), ('fw_ban_e', 45, 21), ('fw_ban_i', 52, 21), ('hb_shed', 43, 9), ('fw_wood', 45, 11), ('hb_barrels', 52, 19))
# ---- the west side: the Center, the cabin, the old woman's fire
P(('pf_pcsign', 10, 35), ('fw_wood', 1, 34), ('fw_wood', 11, 34), ('pf_planter2', 14, 35), ('fw_brazier', 29, 32), ('pf_logbench', 28, 35), ('pf_g_tree2_ice', 23, 29), ('hb_rugline', 26, 30))
# ---- the east side: lodge, cabin, smokehouse
P(('fw_stall_i', 37, 25), ('fw_wood', 37, 40), ('fw_wood', 37, 41), ('nt_log', 38, 38), ('fw_sled', 36, 35), ('fw_wood', 51, 35), ('fw_rack', 52, 37), ('fw_rack', 55, 38), ('hb_fish', 56, 35), ('hb_barrel2', 51, 32), ('fw_brazier', 46, 26), ('pf_signpost', 53, 25))
h.rail(43, 38, 51, 42, gaps=((46, 38), (47, 38))); P(('pf_hayrick', 44, 39))
# ---- the shore
P(('pf_signpost', 8, 43), ('fw_boat', 22, 44), ('fw_boat_over', 24, 40), ('fw_boat_over', 17, 41), ('pf_p_net', 22, 40), ('fw_floe0', 14, 47), ('fw_floe1', 38, 46), ('fw_floe0', 55, 45), ('fw_floe1', 27, 46), ('fw_floe0', 47, 47), ('fw_boat', 55, 42), ('x_boulder_ice', 48, 45))
P(('fw_hole', 31, 16), ('fw_hole', 33, 19), ('fw_hole', 33, 14), ('fw_crack0', 32, 13), ('fw_crack1', 32, 21), ('fw_crack0', 33, 32), ('fw_crack1', 31, 40), ('x_boulder_ice', 30, 10), ('x_boulder_ice', 36, 10), ('x_boulder_ice', 29, 19))
# ---- trees by hand: at a corner, behind a roof, between two neighbours
T('x_pine_snow', (20, 31), (21, 33), (36, 28), (36, 42), (12, 32), (1, 38), (45, 13), (10, 2), (13, 1), (21, 4), (52, 41), (26, 36), (35, 12))
T('x_tree_snow', (51, 30), (56, 11), (1, 40), (27, 39))
# ---- who lives here
L = h.life
L('LEAVANNY', 13, 10, 'stands', face='up', why="the weaver's partner: cuts and sews, and has views on the weaver's edges"); L('SPINARAK', 19, 10, 'stands', face='left', why='pays out thread')
L('SEEL', 32, 19, 'stands', face='up', why='comes up the hole behind the fisherman to see how he is doing')
L('PIDOVE', 38, 12, 'grazes', face='right', why="the courier's; the sleet's got into its wings"); L('PIDOVE', 42, 13, 'stands', face='left', why="the courier's other one"); L('PIDOVE', 41, 10, 'flies', [(41, 10), (36, 9), (39, 14)], why="the courier's youngest, showing off")
L('TEDDIURSA', 18, 27, 'stands', face='left', why='at the end of the honey stall, being good')
L('CUBCHOO', 8, 26, 'stands', face='right', why='playing Kingdoms with the two in masks; it is the whale')
L('DELIBIRD', 38, 23, 'stands', face='right', why='waiting outside the Exchange with something for somebody')
L('PERSIAN', 28, 33, 'sleeps', face='right', why="the old woman's, as near the brazier as fur allows")
L('SWINUB', 46, 40, 'grazes', face='left', why='sled-Swinub, in the pen'); L('SWINUB', 48, 41, 'sleeps', face='right', why='sled-Swinub, asleep on the other two'); L('SWINUB', 49, 41, 'sleeps', face='left', why='sled-Swinub, asleep on the other two'); L('SWINUB', 47, 37, 'stands', face='right', why='sled-Swinub, out through the gate, looking pleased')
L('SEALEO', 54, 40, 'stands', face='up', why='under the racks, hoping')
L('SPHEAL', 33, 40, 'grazes', face='left', why='rolling about at the mouth of the brook'); L('SPHEAL', 33, 42, 'sleeps', face='right', why='has stopped rolling'); L('SPHEAL', 34, 42, 'sleeps', face='left', why='has stopped rolling, against the other one')
L('MACHOKE', 39, 40, 'stands', face='left', why='splitting wood for the lodge')
L('WINGULL', 40, 45, 'flies', [(40, 45), (30, 44), (18, 46), (33, 47)], why='works the harbour')
# ---- the road out is the top of the Causeway already: its grey stone starts here
GREY = rock('grey')['grass']; SEA = RC.vauto('rejuvenation', 'KristilineWatersFrozen', 0)
for y in (45, 46, 47): h.raws += [(0, 2, y, SEA), (1, 2, y, GREY['w']), (0, 1, y, SEA), (1, 1, y, GREY['w']), (1, 8, y, GREY['e']), (0, 9, y, SEA), (1, 9, y, GREY['e'])]
P(('x_boulder_ice', 35, 0), ('fw_drift1', 32, 1))                                                    # where the brook gets up
# ---- along the edge the trees are the next map's: its kinds, in its rows, so that it's one wood
def edge_wood(*strips):
    """(squares, trees, pitch, lean, at) for each edge; everything else keeps this map's own wood"""
    names, pitch, lean, at = h.woods; free = ~np.any([m for m, *_ in strips], axis=0); h.deepwood(names, pitch, lean, at, where=h.wild & free)
    for m, v in h.others: h.deepwood(v, pitch, lean, at, m & ~h.cleared & free); h.wild |= m & ~h.cleared
    for m, *w in strips: h.deepwood(*w, where=h.wild & m)
    h.woods = None
Y = np.arange(48)[:, None] * np.ones((1, 60), int); edge_wood((Y < 3, ['x_tree_snow'], (3, 2), (0, 1), (2, 0)))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
