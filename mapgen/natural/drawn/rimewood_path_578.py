"""Rimewood Path (578).
What it is: a white wood with no landmarks in it at all, so somebody planted some.  It's a sea, and the path is the channel through it, and the red trees are the buoys: keep them on your left going up
and on your right coming home, and you'll get home.  There is one blue one.
The big thing: the wood itself, one kind of tree, all white, right up to both sides of you, and the channel winding through it from bend to bend.  The one straight line in the whole country is the Long
Ice, where the brook comes over the crag and froze dead level under it.
Who uses it: people who work in it.  Everything off the channel is somebody's trade: the felled ground, the charcoal burners at the far end of the ice, the trapper's fire, the hives.  Morelull
stand along the dark side like lamps.  What isn't anybody's trade is the herd, and you only find them if you go wrong at the blue tree.
The small places: the felled ground with the sledge half loaded; the kiln and the Torkoal that found it; the birch where they hang a light for whoever's late; the hollow where a hundred years of silk
caught on the rock and froze; three old stumps full of cross Combee and one Teddiursa thinking about it.  0 below the crag, 4 on top of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(80, 88, '#')
R = lambda *p: d.area('.', *p)
# ---- the channel, from Frostwick's gate to the crag
R((38, 90), (38, 86), (34, 84), (34, 79), (36, 75), (41, 73), (43, 70), (40, 67), (35, 65), (33, 62), (33, 58), (38, 56), (45, 53), (46, 50), (41, 48), (40, 45), (47, 45), (53, 47), (55, 51), (51, 57), (44, 59), (48, 61), (50, 66), (50, 71), (47, 76), (44, 80), (47, 84), (46, 90))
# ---- and on from the top of the stair
R((36, 41), (35, 37), (33, 36), (31, 31), (32, 26), (37, 23), (41, 20), (39, 14), (36, 11), (34, 6), (35, -2), (42, -2), (43, 5), (46, 9), (46, 13), (49, 14), (49, 18), (47, 22), (42, 26), (39, 28), (40, 32), (47, 33), (50, 34), (52, 36), (47, 38), (47, 41))
# ---- the felled ground
R((36, 76), (36, 84), (28, 85), (22, 83), (20, 79), (23, 76), (29, 74))
# ---- the burners', at the far end of the ice, and the long way round to it
R((0, 47), (9, 47), (15, 48), (23, 48), (24, 52), (20, 56), (24, 59), (33, 58), (35, 62), (27, 63), (23, 65), (22, 69), (18, 69), (18, 64), (13, 60), (5, 57), (1, 53))
R((35, 47), (38, 45), (43, 45), (43, 50), (35, 50))
# ---- the trapper's, the other way
R((45, 80), (52, 78), (56, 73), (60, 70), (69, 70), (71, 74), (66, 78), (62, 82), (54, 83), (46, 83))
# ---- the hollow with the fallen birch, that nobody's been in
R((32, 28), (27, 29), (20, 28), (18, 26), (21, 24), (28, 25), (33, 25))
# ---- the silk-fall
R((61, 34), (62, 31), (66, 30), (71, 31), (72, 35), (68, 38), (63, 37)); d.area('.', (49, 34), (60, 34), (60, 36), (49, 36))
# ---- the Long Ice: straight as a rule, from the foot of the fall to the foot of the stair
d.area('~', (9, 45), (39, 45), (39, 48), (16, 48), (13, 49), (7, 49), (6, 51), (3, 51), (1, 49), (2, 47), (9, 47)); d.run('~', 4, (11, -2), (10, 7), (14, 15), (13, 23), (7, 31), (4, 38), (4, 41), off='')
# ---- the Unblazed, square for square: whoever leaves the lanes is sent back by the tree he walks up to
d.g[0:21, 50:80] = '#'
for y, x0, x1 in ((2, 62, 70), (3, 60, 66), (3, 68, 71), (4, 52, 65), (4, 67, 71), (5, 47, 63), (5, 66, 70), (6, 61, 64), (6, 66, 68), (8, 58, 58), (9, 57, 59), (10, 57, 59), (11, 57, 59), (11, 69, 71), (12, 57, 59), (12, 68, 72), (13, 55, 72), (14, 48, 72), (15, 48, 66), (15, 70, 72), (16, 48, 61), (16, 69, 71), (17, 48, 50), (17, 55, 61), (17, 70, 72), (18, 57, 61), (18, 71, 72), (19, 59, 62), (19, 71, 73), (20, 61, 61), (20, 72, 72), (4, 42, 48), (5, 42, 50), (34, 58, 63)): d.g[y, x0:x1 + 1] = '.'
# ---- the path
d.run('_', 4, (42, 90), (42, 85), off='~'); d.run('_', 3, (42, 85), (39, 80), (41, 76), (46, 72), (46, 68), (41, 64), (37, 61), (42, 57), (49, 54), (50, 50), (45, 48), (43, 45), off='~')
d.run('_', 3, (43, 40), (43, 38), (37, 34), (35, 29), (39, 25), (44, 21), (43, 15), (39, 10), (38, 5), (37, -2), off='~')
# ---- long grass, in the slack water behind each bend
G = lambda *p: d.area('"', *p, on='.')
G((45, 78), (47, 81), (47, 84), (46, 88), (44, 88), (43, 81)); G((40, 67), (44, 69), (44, 73), (38, 74), (41, 71)); G((44, 59), (48, 61), (50, 66), (50, 70), (48, 71), (47, 65), (42, 61)); G((45, 50), (47, 51), (45, 54), (39, 56), (38, 55), (44, 53)); G((51, 47), (55, 49), (55, 52), (52, 57), (47, 58), (52, 52))
G((4, 54), (11, 57), (17, 58), (23, 62), (23, 66), (18, 65), (12, 60), (4, 57)); G((32, 27), (34, 27), (34, 33), (37, 37), (33, 36), (31, 31)); G((38, 29), (41, 32), (48, 33), (52, 36), (47, 39), (43, 36), (38, 32)); G((18, 25), (27, 24), (27, 26), (24, 29), (19, 28))
G((34, 0), (36, -2), (37, 7), (40, 13), (40, 15), (36, 11), (34, 6)); G((41, -2), (42, 0), (43, 5), (46, 9), (46, 13), (44, 12), (40, 6)); G((61, 70), (69, 70), (71, 74), (69, 76), (67, 72), (61, 72)); G((54, 80), (62, 78), (62, 82), (55, 83), (48, 83)); G((62, 36), (70, 36), (68, 38), (63, 38)); G((20, 78), (23, 76), (24, 77), (23, 82), (21, 82)); G((28, 82), (35, 82), (35, 84), (28, 85))
COVER = d.text()
h = Sketch(80, 88, 52, rock('ice'), "0-87| 0", COVER, {}, wood=['x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
h.ridges = True
# ---- the crag the brook comes over: dead straight as far as the stair, and then it goes its own way
edge(h, 4, (0, 43), (7, 41), (51, 40), (56, 39), (74, 37)); edge(h, 3, (0, 44), (8, 42), (52, 41), (57, 40), (75, 38)); edge(h, 2, (0, 45), (9, 43), (50, 45), (59, 44), (66, 43), (76, 41)); edge(h, 1, (0, 46), (10, 44), (49, 46), (60, 45), (67, 44), (77, 42))
def ring(n, *pts): h.raise_(n, Canvas(80, 88, '.').area('#', *pts))
# ---- the higher rock the silk caught on
ring(5, (82, 22), (72, 22), (64, 23), (57, 26), (57, 31), (61, 32), (62, 30), (66, 29), (71, 30), (73, 34), (76, 36), (82, 36)); ring(6, (82, 23), (72, 23), (65, 24), (58, 27), (58, 30), (61, 30), (66, 28), (72, 29), (74, 33), (82, 35)); ring(7, (82, 24), (72, 24), (66, 25), (60, 28), (66, 27), (73, 28), (75, 32), (82, 34)); ring(8, (82, 25), (73, 25), (68, 26), (74, 27), (76, 31), (82, 33))
h.settle(); h.wet &= (h.ht == 4) | (h.ht == 0)
bare = h.ht >= 5; h.rocky |= bare; h.wild &= ~bare
h.flight(42, 41, 3, 4, 'ice'); h.put('fw_fall', 2, 43)
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the red ones.  Always on the left as you go up
T('x_tree_rust', (37, 86), (36, 76), (42, 69), (34, 57), (39, 48), (31, 32), (33, 24), (40, 18), (36, 10), (34, 2))
# ---- and the blue one, on the right
T('nt_pine_blue', (45, 14))
# ---- trees of the wood that stand a little way out of it
T('x_tree_snow', (47, 68), (52, 53), (39, 63), (47, 35), (43, 7), (6, 58), (63, 77), (44, 27))
# ---- the felled ground: stumps in the rows they were cut in, the logs stacked, and the sledge half loaded
h.tile(5147, (24, 81), (26, 81), (28, 81), (30, 81), (23, 78), (27, 78), (29, 76), (31, 76), (25, 83), (27, 83))
P(('fw_wood', 31, 78), ('fw_wood', 33, 78), ('fw_wood', 32, 77), ('fw_sled', 32, 80), ('nt_log', 26, 76), ('fw_drift1', 22, 81))
h.tile('fw_tracks1', (30, 79), (31, 82), (33, 81))
# ---- the burners': the kiln under its earth, smoking, and the wood to feed it
P(('nt_rock_big', 6, 50), ('fw_smoke_w', 7, 48), ('fw_wood', 3, 54), ('fw_wood', 5, 54), ('fw_wood', 4, 53), ('fw_wood', 12, 52), ('hb_barrels', 13, 53), ('fw_brazier', 14, 55))
h.tile('fw_peg', (13, 50), (16, 49), (19, 50), (22, 49))
P(('x_boulder_ice', 0, 47), ('pf_signpost', 37, 47), ('fw_crack0', 20, 46), ('fw_crack1', 29, 45), ('fw_crack0', 34, 46))
# ---- the Lantern Birch
P(('kf_tree', 39, 35), ('pf_wlamp', 38, 38))
# ---- the silk-fall
P(('gw_drape0', 63, 28), ('gw_drape1', 65, 27), ('gw_drape0', 67, 27), ('gw_drape1', 69, 28), ('gw_drape1', 71, 29), ('pf_p_strand_w', 64, 30), ('pf_p_strand_w', 66, 30), ('pf_p_strand_w', 68, 30), ('gw_cocoons', 70, 31), ('gw_cocoons', 62, 31), ('x_boulder_ice', 71, 33))
# ---- the trapper's: a lean-to with its back to the trees, a fire, and skins up
P(('hb_shed', 60, 70), ('fw_rack', 65, 74), ('fw_brazier', 63, 71), ('fw_wood', 57, 73), ('fw_skull', 58, 75), ('fw_sled', 67, 75))
# ---- the hives
P(('hb_cask', 58, 79), ('hb_cask', 60, 78), ('hb_cask', 56, 78))
# ---- the hollow
P(('nt_birch_h', 22, 26), ('fw_drift1', 21, 27))
P(('pf_signpost', 44, 83), ('x_boulder_ice', 49, 58), ('x_boulder_ice', 32, 36), ('x_boulder_ice', 46, 24), ('nt_log', 48, 74))
h.tile('fw_tracks1', (57, 17), (69, 16))
# ---- who lives here
L = h.life
L('BIBAREL', 28, 79, 'stands', face='down', why='has opinions about how they fell trees here'); L('BIDOOF', 25, 80, 'grazes', face='right', why='starting on a stump')
L('TORKOAL', 9, 53, 'sleeps', face='left', why='against the warm side of the kiln; the burners step over it')
L('CUBCHOO', 32, 46, 'walks', [(32, 46), (14, 46)], face='left', why='riding the Long Ice on its bottom, and back, and again')
L('BUNEARY', 21, 64, 'bolts', face='down', why='near its burrow'); L('BUNEARY', 20, 63, 'stands', face='right', why='near its burrow, on watch')
L('MORELULL', 48, 64, 'stands', face='left', why='on the dark side of the bend'); L('MORELULL', 47, 63, 'stands', face='left', why='on the dark side of the bend'); L('MORELULL', 49, 67, 'stands', face='left', why='on the dark side of the bend')
L('SKWOVET', 53, 49, 'stands', face='left', why='under the berry tree, waiting for one to drop'); L('SKWOVET', 53, 51, 'grazes', face='up', why='under the berry tree, not waiting')
L('COMBEE', 59, 81, 'flies', [(59, 81), (57, 79), (60, 78)], face='left', why='too cold to go far, and cross about it'); L('COMBEE', 61, 79, 'flies', [(61, 79), (59, 78), (61, 81)], face='down', why='cannot remember which stump is hers')
L('TEDDIURSA', 56, 81, 'stands', face='right', why='looking at the hives and thinking about it'); L('URSARING', 64, 79, 'sleeps', face='left', why="its mother; won't be up before March")
L('GROWLITHE', 62, 74, 'sleeps', face='right', why="the trapper's, by the fire")
L('FROSMOTH', 66, 33, 'flies', [(66, 33), (69, 32), (70, 35), (65, 36), (63, 33)], why='round and round the silk'); L('SNOM', 64, 33, 'sleeps', why='on the snow under the silk'); L('SNOM', 69, 34, 'grazes', why='eating what falls')
L('NOCTOWL', 47, 19, 'stands', face='right', why='watches who takes the wrong turn'); L('PHANTUMP', 45, 12, 'bolts', face='left', why='took the wrong turn once')
L('DUNSPARCE', 25, 27, 'sleeps', face='left', why='against the fallen birch; has been there longer than the birch')
L('STANTLER', 61, 5, 'sleeps', face='right', why='the herd, asleep on its feet'); L('STANTLER', 59, 4, 'sleeps', face='left', why='the herd, asleep on its feet'); L('STANTLER', 62, 3, 'sleeps', face='down', why='the herd, asleep on its feet')
# ---- the feet of one of the Rimewood's giants come over the line
P(('pf_g_tree4_ice', 28, -6),)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
