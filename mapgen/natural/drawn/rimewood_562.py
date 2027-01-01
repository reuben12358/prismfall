"""The Rimewood (562).
What it is: the oldest trees in the world froze standing up, and one didn't.  It came down across the river, and it's the only way over.
The big thing: the giants.  Ten of them hold the map up like pillars, and what you'd call a wood anywhere else is only what grows round their feet.  Between them the river goes by in its cut, black, and
too quick to freeze.
Who lives here: things that wait.  An Abomasnow asleep on its feet in the firs with its young round it.  Tarountula at the great tree, working on what the silk started.  The trapper's team in a heap by the
sledge.  Eiscue on the pond, who like it.
The small places: the bridge that was a tree, with its stump still there and its top still where it fell; the Frost Loom; the lodge with lights along the eaves; a camp two nights cold with Zigzagoon
in it; the big tree a lost boy has walked round until the snow's worn through.  3 the wood, 1 the low wood."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(48, 56, '#')
R = lambda *p: d.area('.', *p)
# ---- the north bank, in front of the great tree
R((12, -2), (18, -2), (19, 3), (24, 7), (40, 8), (39, 11), (34, 12), (26, 12), (19, 12), (17, 9), (13, 6))
# ---- the trapper's cache under the roots, and the one way round to it
R((43, 11), (48, 11), (48, 15), (45, 14), (43, 13)); d.g[14:22, 47] = '.'
# ---- the south bank
R((6, 24), (15, 21), (30, 20), (48, 20), (48, 28), (43, 28), (37, 26), (32, 26), (30, 30), (24, 30), (9, 31), (8, 29), (-1, 30), (-1, 27), (6, 27))
# ---- down past the lodge
R((8, 28), (13, 28), (13, 35), (15, 42), (15, 45), (9, 45), (1, 46), (1, 40), (8, 40), (8, 34), (1, 34), (1, 31), (8, 31))
# ---- round the pond
R((12, 30), (24, 29), (33, 30), (35, 33), (35, 40), (28, 40), (26, 38), (20, 38), (17, 36), (17, 32), (13, 31))
# ---- the clearing where he's scouting
R((34, 36), (38, 35), (46, 36), (47, 40), (46, 47), (38, 48), (36, 43), (34, 40))
# ---- the low wood
R((10, 45), (16, 45), (21, 45), (28, 47), (32, 51), (32, 58), (25, 58), (24, 52), (17, 50), (11, 48))
# ---- the river in its cut
d.area('~', (-2, 14), (5, 14), (12, 15), (19, 14), (22, 13), (28, 13), (34, 14), (40, 14), (43, 15), (46, 16), (46, 18), (43, 19), (38, 19), (31, 18), (26, 20), (20, 20), (14, 21), (7, 20), (-2, 21), off='')
# ---- the pond, and what's on the island
d.area('%', (18, 32), (23, 30), (30, 30), (31, 32), (34, 33), (33, 36), (28, 37), (22, 37), (18, 35), off=''); R((26, 32), (28, 32), (28, 34), (26, 34))
# ---- the road from the north to the tree, and from the tree to wherever you're going
d.run('_', 3, (15, -2), (15, 3), (18, 7), (23, 10), (25, 10), off='~%'); d.run('_', 3, (25, 22), (30, 22), (38, 22), (44, 25), (50, 25), off='~%'); d.run('_', 3, (25, 22), (20, 25), (12, 27), (11, 33), (11, 39), (13, 43), off='~%'); d.run('_', 3, (13, 44), (14, 47), (20, 48), (26, 50), (28, 54), (28, 58), off='~%'); d.run('_', 2, (11, 42), (4, 42), off='~%')
# ---- the sapling is the only way to the Glade: nothing open either side of the square behind it
d.g[23, 47] = d.g[25, 47] = '#'
G = lambda *p: d.area('"', *p, on='.')
G((8, 23), (15, 21), (20, 21), (18, 24), (11, 25)); G((38, 25), (43, 27), (48, 27), (48, 28), (42, 28), (36, 26)); G((40, 20), (47, 20), (47, 23), (43, 23)); G((36, 36), (40, 36), (38, 41), (36, 42), (34, 39)); G((44, 42), (47, 42), (46, 47), (42, 47)); G((19, 3), (24, 7), (24, 8), (19, 6)); G((17, 9), (20, 11), (20, 12), (17, 12))
G((26, 38), (31, 39), (31, 40), (26, 40)); G((17, 45), (21, 45), (28, 47), (28, 49), (20, 46)); G((11, 47), (13, 49), (18, 50), (17, 51), (11, 49)); G((1, 27), (6, 27), (6, 30), (1, 30))
# ---- the river that goes down to the Long Ice: it comes in under the trees at the corner
d.run('%', 4, (-4, 46), (-1, 49), (1, 52), (1, 58), off='')
COVER = d.text()
h = Sketch(48, 56, 52, rock('ice'), "0-55| 0", COVER, {}, wood=['sp:kspA', 'sp:kspB'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Frozen Pond', 'pf'))
h.ridges = True
# ---- the ground is three up; the river's cut is one down in it; the low wood is two down
edge(h, 2, (0, 45), (6, 44), (18, 42), (25, 41), (35, 43), (37, 48)); edge(h, 1, (0, 46), (7, 45), (17, 43), (25, 42), (34, 44), (36, 49))
h.ht[h.c != '~'] += 1; h.ht[h.c == '~'] = 2; h.settle()
h.flight(12, 44, 3, 2, 'ice'); h.keep(562, (24, 11, 25, 21), (40, 19, 42, 19))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the giants
P(('pf_g_elder_ice', 27, -3), ('pf_g_tree6_ice', 3, 2), ('pf_g_tree6_ice', 38, 27), ('pf_g_tree4_ice', 0, 20), ('pf_g_tree4_ice', 42, 4), ('pf_g_tree4p_ice', 15, 36), ('pf_g_tree4_ice', 3, 46), ('pf_g_tree4_ice', 18, 50), ('pf_g_tree4p_ice', 31, 45), ('pf_g_tree6_ice', 40, 48), ('pf_g_tree2_ice', 41, 37))
# ---- firs that stand out from the rest
T('sp:kspA', (6, 31), (34, 24), (37, 45), (36, 33), (21, 45), (29, 48), (8, 24), (25, 39))
T('sp:kspB', (21, 2), (39, 25), (45, 42), (16, 33), (33, 38), (25, 47), (17, 23), (38, 38))
# ---- the one that came down: its stump at this end, what's left of its top at the other
P(('nt_stump_big', 20, 20)); T('x_dead_ash', (27, 10), (18, 10)); P(('nt_log', 26, 11), ('nt_log', 20, 11), ('fw_drift0', 23, 11), ('fw_drift2', 28, 11))
# ---- the Frost Loom
P(('gw_drape0', 29, 4), ('gw_drape1', 31, 5), ('gw_drape0', 33, 4), ('gw_drape1', 35, 5), ('pf_p_loom', 32, 9), ('pf_p_strand_w', 30, 9), ('gw_cocoons', 37, 9))
# ---- the lodge
h.house('ch_chalet_b', 4, 40); P(('fw_smoke_w', 6, 34), ('fw_wood', 7, 40), ('fw_wood', 7, 39), ('fw_rack', 1, 42), ('fw_sled', 3, 43), ('fw_brazier', 9, 41), ('pf_logbench', 1, 41))
# ---- the camp nobody came back to
P(('wr_firering', 26, 25), ('fw_drift1', 28, 25), ('fw_drift1', 28, 26), ('fw_drift1', 27, 27), ('nt_log', 24, 26), ('hb_boxes2', 29, 26)); h.tile('fw_tracks1', (26, 24), (25, 24))
# ---- round and round
h.tile('fw_tracks1', (41, 43), (43, 43), (44, 42), (45, 41), (45, 39), (44, 38), (41, 38), (40, 39), (40, 41), (40, 42))
# ---- by the water, on the ice, under the trees
P(('fw_floe0', 8, 17), ('fw_floe1', 16, 18), ('fw_floe0', 30, 15), ('fw_floe1', 37, 17), ('fw_floe0', 20, 16), ('x_boulder_ice', 3, 18), ('x_boulder_ice', 22, 34), ('x_boulder_ice', 29, 34), ('fw_crack0', 20, 33), ('fw_crack1', 25, 36), ('hb_cask', 31, 30), ('pf_wlamp', 44, 21), ('fw_brazier', 15, 26), ('pf_wlamp', 19, 1), ('pf_wlamp', 30, 52), ('fw_stone', 15, 42), ('x_boulder_ice', 40, 11))
L = h.life
L('SPIDOPS', 38, 10, 'stands', face='up', why='at the great tree, looking at the weaving'); L('TAROUNTULA', 36, 10, 'grazes', face='left', why='carrying thread to the loom'); L('TAROUNTULA', 30, 11, 'stands', face='right', why='carrying thread to the loom')
L('ABOMASNOW', 13, 36, 'sleeps', why='asleep on its feet in the firs; people walk past it') ; L('SNOVER', 13, 38, 'sleeps', face='right', why='asleep against it'); L('SNOVER', 13, 37, 'sleeps', face='left', why='asleep against it')
L('HERDIER', 5, 42, 'sleeps', face='left', why="the trapper's team, in harness, in a heap"); L('HERDIER', 6, 43, 'sleeps', face='left', why="the trapper's team, in harness, in a heap"); L('LILLIPUP', 7, 43, 'sleeps', face='left', why='learning to be in the team')
L('ZIGZAGOON_1', 27, 25, 'stands', face='left', why='in the ashes, for whatever they were cooking'); L('ZIGZAGOON_1', 28, 27, 'grazes', face='up', why='in the boxes')
L('EISCUE', 20, 34, 'walks', [(20, 34), (24, 33)], face='right', why='on the ice, for the fun of it'); L('EISCUE', 24, 35, 'stands', face='right', why='on the ice, waiting for a turn'); L('EISCUE', 25, 34, 'stands', face='down', why='on the ice, with its face off to cool')
L('PACHIRISU', 41, 43, 'walks', [(41, 43), (44, 43), (45, 40), (44, 38)], face='right', why='has been following the boy round the tree since this morning')
L('HOOTHOOT', 40, 36, 'sleeps', face='right', why='in the roots of the big tree'); L('HOOTHOOT', 41, 36, 'sleeps', face='down', why='in the roots of the big tree'); L('NOCTOWL', 42, 36, 'sleeps', face='left', why='in the roots of the big tree, with the young ones')
L('CRYOGONAL', 9, 17, 'flies', [(9, 17), (19, 17), (35, 16)], why='down the cut with the cold air')
L('DEERLING_3', 19, 46, 'bolts', face='left', why='scraping for moss in the low wood'); L('DEERLING_3', 21, 47, 'grazes', face='right', why='scraping for moss in the low wood')
# ---- along the edge the trees are the next map's: its kinds, in its rows, so that it's one wood
def edge_wood(*strips):
    """(squares, trees, pitch, lean, at) for each edge; everything else keeps this map's own wood"""
    names, pitch, lean, at = h.woods; free = ~np.any([m for m, *_ in strips], axis=0); h.deepwood(names, pitch, lean, at, where=h.wild & free)
    for m, v in h.others: h.deepwood(v, pitch, lean, at, m & ~h.cleared & free); h.wild |= m & ~h.cleared
    for m, *w in strips: h.deepwood(*w, where=h.wild & m)
    h.woods = None
Y = np.arange(56)[:, None] * np.ones((1, 48), int); edge_wood((Y > 52, ['x_tree_snow'], (3, 2), (0, 1), (2, 0)), (Y < 2, ['x_pine_snow'], (3, 2), (0, 1), (2, 1)))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
