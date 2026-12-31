"""Stonesleep (788).
What you'd tell a friend: the sea's been gone for a hundred million years and nobody's told the fish.  They come down the street at the height of the bedroom windows, in and out of a village that's turned to stone.
The one big thing: the shell.  The whole basin is the print of one, wound out from the stone in the middle: its wall is as thin as a plank where it started and five across where it left off.
Who's here: whatever was in the rock.  The ones that swim think there's water.  The village is in the last chamber, where the animal lived.
Small places: the stone in the middle, where the shell began; the wall's one gap, and the Stonjourner standing in it passing for a piece; the supper that's still laid; the wash-house, and somebody at it; the only tree that isn't
    stone; the dig camp; the sealed door in the shell's outside wall.
Heights: 0 the floor, the shell's wall up to 3, then the basin's sides, and at the top of them a wood that went the same way as the village.
Tileset 57 for the Sea Cave's water."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P = K.P1

d = Canvas(60, 50, 'X')
# ---- the whole print of it, from the hole the wind comes up on the left to the lip in the south-east corner
d.area('.', (27, -1), (34, -1), (34, 2), (40, 3), (44, 0), (57, 0), (59, 5), (60, 18), (59, 32), (57, 40), (52, 45), (46, 46.5), (42, 45), (38, 43), (30, 42), (20, 42), (9, 38), (5, 32), (3, 28.5), (-1, 28.5), (-1, 21.5), (4, 20), (4, 15), (7, 11), (11, 8), (16, 8), (20, 3), (27, 2))
# ---- the wall of the shell, wound outward from the middle.  It's broken once, on the west
C = lambda w, *p: d.run('X', w, *p)
C(2, (40, 29), (39, 32), (36, 35), (32, 36.5)); C(3, (33, 36.5), (25.5, 36.5), (21.5, 33.5), (19.5, 30), (16.5, 29)); C(3, (16.5, 21.5), (18.5, 17.5), (23.5, 14), (30, 12.5), (37, 13), (42, 15.5), (45.5, 19), (46.5, 23), (46.5, 28)); C(4, (46.5, 28), (45, 33), (42, 38), (37, 42.5)); C(5, (38, 43.5), (30, 45), (22, 44.5), (13, 41))
# ---- what the tide left
W = lambda w, *p: d.run('~', w, *p, on='.')
W(3, (22, 22), (24.5, 18.5), (29, 17.5), (33, 17.5)); W(2, (33, 17), (36, 16.5)); W(2, (22, 28), (23, 31), (24, 34), (29, 34))
# ---- the way people walk, and the round floor in the middle
M = lambda w, *p: d.run('+', w, *p, on='._')
M(3, (-2, 25.5), (17, 25.5), (26, 25)); M(2, (7, 25), (9, 19), (13, 12.5), (20, 9), (30, 8), (40, 7.5), (46, 11), (51, 17), (52, 27), (51, 33), (46, 41)); M(3, (30.5, -1), (30.5, 8)); M(3, (43, 29), (41, 34), (37, 39), (33, 40.5)); M(2, (34, 25), (42, 26), (43, 29)); M(2, (34, 40.5), (30, 40.5), (20, 40), (13, 35), (9, 30), (8, 26)); d.area('+', (25, 22), (28, 20), (33, 20), (36, 23), (36, 28), (33, 30), (28, 30), (25, 28), on='._')
d.area('+', (34, 38), (38, 36), (39, 38), (35, 41), (33, 41), on='.')
# ---- the floors of the houses
for q in ((43, 5, 49, 8), (53, 10, 58, 15), (54, 28, 58, 32), (47, 35, 51, 38), (20, 5, 23, 6)): d.area('=', (q[0], q[1]), (q[2] + 1, q[1]), (q[2] + 1, q[3] + 1), (q[0], q[3] + 1), on='._+')
# ---- grass that's gone the same way as the houses
G = lambda *p: d.area('a', *p, on='._')
G((17, 7.5), (20, 8), (18, 13), (15, 16), (14, 13.5)); G((4, 15), (8, 14), (7, 19), (5, 20)); G((32, 3), (41, 4), (43, 9), (38, 9), (33, 6)); G((24, 10), (36, 10), (36, 12), (25, 12)); G((46, 14), (50, 13), (50, 18), (47, 18)); G((54, 18), (59, 17), (59, 25), (55, 24)); G((47, 22), (50, 21), (51, 27), (49, 32), (47, 32)); G((52, 33), (58, 33), (56, 41), (52, 40)); G((44, 40), (47, 40), (50, 45), (45, 47), (42, 44))
G((51, 5), (59, 4), (59, 9), (55, 9), (51, 7)); G((38, 16), (43, 17), (45, 22), (44, 24), (40, 21)); G((33, 31), (38, 29), (37, 33), (32, 36), (29, 35)); G((22, 38), (30, 38), (29, 42), (21, 41)); G((10, 28), (15, 30), (17, 35), (12, 34))
COVER = d.text()
KEY = dict(a='tg_ash')
G4 = [[P('L_f1'), P('L_f3')], [P('L_f0'), P('L_f2')]]
h = Sketch(60, 50, 57, rock('sand'), "0-49| 0", COVER, KEY, water=('auto', 'Sea Cave', 'pf'), wood=['x_dead_ash', 'x_pine_ash', 'x_dead_ash', 'x_tree_ash'], roads=[('patch', 'wf_n'), ('street', 'warm'), ('patch', 'S_floorpatch_')], steps='sand', shade='n', hedge='ash', ground=G4)
g = h.c != 'X'; far = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ridges = True
h.ht = np.minimum(far, 4); h.settle(); h.wet &= h.ht == 0
wood = far > 5; h.wild = wood; h.rocky |= (h.ht > 0) & ~wood
h.mouth(13, 7)
T = lambda n, *q: [h.tile(n, p) for p in q]
def put(*q):
    for n, x, y in q: h.put(n, x, y)
# ---- the stones with writing on them: one in the middle, four round it, and the sixth against the shell's own wall
put(('pf_roadstone', 30, 22), ('fw_stone', 24, 22), ('fw_stone', 36, 22), ('fw_stone', 24, 28), ('fw_stone', 36, 28), ('fw_stone', 30, 38), ('pf_signpost', 26, 4), ('pf_signpost', 6, 22))
# ---- the village.  Walls to the knee, and what was in the rooms
def walls(top, sides, front):
    """top: (x0, x1, y); sides: columns with their rows; front: pieces of the south wall, with the gap where the door was"""
    for a, b, y in (top, *front):
        for x in range(a, b + 1): h.tile('nr_wall_' + ('w' if x == a else 'e' if x == b else 'm'), (x, y))
    for x, a, b in sides: T('nr_wall_v', *((x, y) for y in range(a, b + 1)))
walls((43, 49, 5), ((43, 6, 7), (49, 6, 7)), ((43, 44, 8), (46, 49, 8)))                       # supper
T('mn_dt_w', (46, 6)); T('mn_dt_plate', (47, 6)); T('mn_dt_e', (48, 6)); T('mn_sheet_chair', (45, 6), (47, 7))
walls((53, 58, 10), ((58, 11, 14), (53, 11, 12)), ((53, 55, 15), (57, 58, 15))); put(('mn_sheet_sofa', 54, 11), ('mn_sheet_tall', 57, 10), ('mn_sheet_chair', 56, 13))      # somebody's front room
walls((54, 58, 28), ((58, 29, 31), (54, 31, 31)), ((54, 55, 32), (57, 58, 32))); put(('mn_fountain', 56, 29), ('mn_statue', 55, 28))                                          # the wash-house
walls((47, 49, 35), ((47, 36, 37), (51, 35, 37)), ((47, 48, 38), (50, 51, 38))); put(('mn_sheet_table', 48, 36))                                      # the one that fell
put(('nr_colfall', 48, 40), ('nr_col', 52, 34), ('nr_col', 46, 34), ('nr_ruin', 20, 4), ('mn_statue', 53, 21), ('mn_statue', 50, 24)); T('nr_wall_m', (22, 6), (23, 6)); T('nr_wall_v', (20, 6)); T('mn_plinth', (53, 25))
for q in (('x_dead_ash', 50, 10), ('x_dead_ash', 41, 6), ('x_dead_ash', 55, 21), ('x_dead_ash', 53, 42), ('x_dead_ash', 10, 13), ('x_dead_ash', 24, 7), ('x_dead_ash', 12, 28), ('x_dead_ash', 35, 5)): h.tree(*q)
# ---- where the roof came in, on the left
put(('x_boulder_sandstone', 3, 19), ('x_boulder_sandstone', 5, 28), ('x_boulder_sandstone', 15, 26), ('x_boulder_sandstone', 37, 30), ('x_boulder_sandstone', 33, 1)); T('E_rubble0', (4, 22), (9, 23), (16, 23), (17, 27)); T('E_rubble1', (2, 27), (12, 23), (14, 27))
# ---- the dig: a tent, what they've boxed up, and a square of it pegged out
put(('wr_tent_w', 39, 18), ('hb_boxes', 42, 20), ('hb_crates4', 38, 22), ('wr_tripod', 43, 22), ('pf_logbench', 34, 27)); T('wr_firering', (35, 26)); T('fw_peg', (38, 24), (41, 24), (38, 26), (41, 27)); T('wr_bones0', (39, 25)); T('mn_soil', (40, 25), (39, 24))
T('cs_shell0', (20, 26), (28, 32), (12, 20), (44, 30), (49, 19), (37, 5)); T('cs_shell1', (33, 38), (22, 11), (55, 26), (8, 32)); T('cs_kelp0', (23, 19), (31, 18), (23, 30)); T('cs_kelp1', (27, 18), (25, 34)); T('hb_glint1', (30, 17), (22, 30))
# ---- who's here
L = h.life
S_ = 'down the street with the rest of the shoal, round the wall and out over the village, at the height of the bedroom windows'
L('FINNEON', 40, 30, 'flies', [(38, 38), (24, 40), (10, 32), (7, 20), (18, 9), (38, 6), (52, 17), (53, 33), (48, 42)], face='left', why=S_); L('FINNEON', 41, 32, 'flies', [(37, 39), (22, 39), (9, 30), (8, 18), (20, 8), (40, 7), (52, 19), (52, 34), (46, 42)], face='left', why=S_)
L('LUMINEON', 39, 34, 'flies', [(35, 40), (20, 40), (8, 28), (10, 15), (22, 7), (42, 8), (53, 20), (51, 35), (45, 41)], face='left', why=S_)
L('MANTINE', 50, 20, 'flies', [(57, 24), (55, 37), (48, 33), (46, 12)], face='right', why='over the roofs. There aren\'t any roofs')
L('TIRTOUGA', 56, 18, 'flies', [(56, 14), (54, 12), (50, 14), (52, 19)], face='up', why='in at the door, round the sofa, and out through the wall')
L('OMANYTE', 32, 21, 'stands', face='left', why='at the stone in the middle. It has got one just like this at home'); L('OMASTAR', 38, 12, 'sleeps', face='left', why='up against the outside of the wall, measuring')
L('KABUTO', 26, 40, 'walks', [(33, 40)], face='right', why='along the bottom, in case there\'s anything down there'); L('KABUTO', 22, 40, 'grazes', why='the same, more slowly')
L('ANORITH', 25, 10, 'walks', [(35, 10)], face='right', why='after a fish that has only just gone past'); L('ARMALDO', 45, 14, 'stands', face='up', why='waiting for the shoal to come round again. It nearly had one')
L('LILEEP', 25, 20, 'stands', face='right', why='by the pool, and letting on it\'s a flower'); L('CRADILY', 33, 33, 'stands', face='up', why='letting on it\'s the grass')
L('CORSOLA_1', 47, 43, 'sleeps', why='there was a reef here'); L('CURSOLA', 49, 43, 'stands', face='left', why='sits up with it')
L('GOLETT', 55, 33, 'stands', face='up', why='does the doorstep. It was told to do it every morning and nobody ever said stop')
L('SUDOWOODO', 52, 30, 'stands', face='left', why='the only tree in the village that isn\'t stone, and it\'s hoping nobody looks closely')
L('DWEBBLE', 49, 34, 'stands', face='down', why='viewing. It likes the light, but it had wanted something smaller'); L('DRILBUR', 40, 26, 'stands', face='left', why='the dig\'s. It has been told to use the brush')
L('ARCHEN', 42, 12, 'bolts', face='left', why='has got up on the end of the wall and is about to find out'); L('TYRUNT', 18, 11, 'sleeps', face='right', why='five more minutes')
L('AMAURA', 41, 10, 'stands', face='left', why='looking at the lights on its mother\'s neck')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
