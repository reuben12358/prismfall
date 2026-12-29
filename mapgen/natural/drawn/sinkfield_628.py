"""Sinkfield (628).
What it is: a farm that went to sea.  They drained the ground from under it, the sand learned to run like water, and everything the family had is going down in it a hand's breadth a year.  What doesn't
go down is the thing that was under the field all along: you walk in along its backbone.
The big thing: the skeleton.  Backbone, ribs, both arms thrown up, and the skull at the top with a hole in its face where something's been living.  Everything pale is safe.  Nothing else is.
Who lives here: what's left of the farm (the plough horse, who won't leave; a Golett still minding forty stalks of barley), and what took the sand at its word: Wingull bobbing on it, a Baltoy that can't
get out of the whirlpool.  Bone birds in the eye.  A Cubone who has come a long way to look at a skull that size.
The small places: the farmhouse, in to the eaves; the barn; a rowing boat somebody tried; the barley the ribs caught; the hole in the skull.  0 the sand, 1 the bones."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
b = Canvas(36, 30, '.'); B = lambda *p: b.area('o', *p); HOLE = lambda *p: b.area('.', *p); SOIL = lambda *p: b.area('e', *p, on='.')
# ---- the backbone, off the bottom of the map
B((15, 8), (21, 8), (21, 32), (15, 32))
# ---- the skull: brow, cheeks, jaw; two eyes, and the hole in its face
B((13, -2), (24, -2), (26, 0), (26, 6), (24, 8), (22, 9), (22, 11), (14, 11), (14, 9), (12, 8), (10, 6), (10, 0)); HOLE((12, 2), (15, 2), (15, 4), (14, 5), (12, 5)); HOLE((22, 2), (24, 2), (24, 5), (22, 5), (21, 4), (21, 2)); HOLE((17, 6), (20, 6), (20, 8), (17, 8))
# ---- the arms, thrown up either side of it, and the finger bones come loose from the hands
B((16, 11), (11, 12), (9, 11), (9, 8), (6, 8), (5, 9), (5, 13), (7, 15), (16, 14)); B((20, 10), (26, 10), (27, 8), (30, 8), (31, 10), (31, 13), (29, 15), (25, 15), (24, 13), (20, 13))
B((2, 5), (4, 4), (5, 6), (4, 7), (2, 7)); B((6, 3), (8, 3), (8, 6), (7, 7), (6, 6)); B((27, 4), (29, 4), (29, 7), (27, 7)); B((30, 3), (32, 3), (33, 6), (31, 6)); B((33, 9), (35, 8), (35, 11), (33, 11)) 
# ---- the ribs.  The second one on the west snapped, and the end of it has floated off
B((16, 15), (13, 15), (12, 16), (12, 18), (16, 18)); B((8, 16), (10, 16), (10, 18), (8, 18))
B((20, 17), (26, 17), (27, 18), (27, 20), (20, 20))
B((16, 20), (9, 20), (7, 21), (6, 23), (6, 26), (8, 28), (16, 28), (16, 26), (8, 26), (8, 22), (16, 22)); B((20, 21), (27, 21), (29, 22), (31, 24), (31, 27), (28, 27), (27, 24), (20, 24))
B((16, 25), (13, 25), (12, 26), (12, 28), (16, 28)); B((20, 26), (24, 26), (25, 27), (25, 29), (20, 29))
# ---- the last of the field, in the basket the two west ribs make
SOIL((8, 22), (16, 22), (16, 26), (8, 26)); b.g[22:26, 8:15] = 'e'; b.g[22, 8] = b.g[22, 14] = 'o'; b.g[25, 13:15] = 'o'; b.g[25, 8] = 'o'
BONE = b.g == 'o'; EARTH_ = b.g == 'e'
d = Canvas(36, 30, '.')
# ---- where the sand is moving: a slow whirlpool out by the barn, and the pull along the west
d.area('_', (30, 15), (34, 15), (36, 17), (36, 20), (34, 22), (30, 22), (28, 20), (28, 17))
d.g[EARTH_] = 'b'
COVER = d.text(); KEY = dict(b='tg_gold')
SAND = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(36, 30, 56, rock('bone'), "0-29| 0", COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('patch', 'cs_wet_')], steps='bone', shade='e', hedge='dry', ground=SAND)
h.ridges = True; h.raise_(1, BONE | EARTH_); h.rocky |= BONE
# ---- the whirlpool gets darker toward the middle
eye = Canvas(36, 30, '.').area('_', (30, 17), (34, 17), (35, 18), (35, 20), (33, 21), (30, 20)); s2 = shapes(eye); h.raws += [(2, int(x), int(y), K.P1('cs_wet_%02d' % s2[y, x])) for y, x in np.argwhere(eye)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
def under(name, x, y, rows):
    """as much of a thing as is still above the sand: its top `rows` rows"""
    S = K.STAMPS[name]
    for j in range(rows):
        for i in range(S['w']):
            for z in (1, 2):
                t = int(S['layers'][z][j][i])
                if t and (name, i, j) != ('gl_cot', 6, 0): h.raws.append((z, x + i, y + j, t))
# ---- the farmhouse, in to the eaves; its barn; the hayrick; the orchard, two crowns of it
under('gl_cot', 0, 14, 5); under('gl_flat2', 28, 0, 3); under('pf_hayrick', 6, 19, 1); under('x_tree_dry', 1, 9, 3); under('x_tree_dry', 0, 1, 3); under('pf_wagon', 32, 22, 1)
# ---- the furrows still run out from under the barley to where the field used to stop.  They aren't as straight as they were
for y, xs in ((21, (0, 1, 2)), (22, (3, 4)), (23, (0, 1, 2, 3)), (24, (4, 5)), (25, (0, 1)), (26, (2, 3, 4)), (27, (0, 1, 2)), (28, (3, 4, 5, 6))):
    for x in xs: h.tile('wr_rut%d' % ((x + y) % 2), (x, y))
h.fence(0, 1, 20); h.fence(3, 4, 19)
# ---- and the sand has closed round the foot of everything
for n, x, y in ((0, 1, 19), (1, 5, 19), (0, 30, 3), (1, 32, 3), (0, 2, 12), (1, 1, 4), (0, 33, 23)): h.tile('gd_spill%d' % n, (x, y))
# ---- somebody thought it was the sea.  So did the boat
P(('hb_boat1', 32, 12))
# ---- what the notes are pinned to
P(('pf_whalebone', 15, 24), ('pf_roadstone', 8, 11), ('wr_tripod', 27, 12))
# ---- the way it moves
for n, x, y in ((0, 8, 1), (1, 7, 0), (2, 5, 2), (0, 11, 9), (1, 12, 8), (2, 2, 13), (0, 10, 15), (1, 10, 19), (2, 12, 19), (0, 27, 1), (2, 25, 7), (0, 24, 8), (1, 26, 7), (2, 24, 15), (0, 23, 14), (1, 26, 16), (0, 30, 16), (1, 33, 16), (0, 30, 21), (1, 32, 21), (1, 34, 7), (2, 33, 26), (0, 32, 28), (1, 29, 28), (2, 27, 28), (0, 23, 24), (1, 25, 25), (2, 9, 29), (0, 12, 29)): h.tile('wr_ripple%d' % n, (x, y))
for n, x, y in ((0, 22, 16), (1, 23, 16), (2, 21, 15)): h.tile('hb_glint%d' % n, (x, y))
WAIVE = ((22, 16),)                    # the glint is on the sand, where you can't stand; you talk to it from the end of the rib under it
L = h.life
L('CUBONE', 16, 10, 'stands', face='up', why='has come a long way to look at a skull that size')
L('MANDIBUZZ', 19, 3, 'stands', face='down', why='sits between the eyes and counts who comes back'); L('VULLABY', 13, 3, 'sleeps', face='right', why='nests in the left eye'); L('VULLABY', 14, 2, 'stands', face='right', why='nests in the left eye')
L('MUDSDALE', 7, 24, 'stands', face='up', why="the plough horse: stands where she can see the farmhouse roof")
L('GOLETT', 9, 24, 'walks', [(9, 24), (13, 24)], face='right', why='was told to mind the barley, and there is still some barley')
L('WINGULL', 25, 8, 'stands', face='left', why='bobbing on the sand as if it were a harbour')
L('WINGULL', 33, 14, 'flies', [(33, 14), (35, 13), (34, 16)], why='round the boat, looking for the fish')
L('BALTOY', 31, 17, 'flies', [(31, 17), (33, 18), (32, 20), (30, 19)], why='caught in the whirlpool; goes round')
L('SANDYGAST', 29, 11, 'stands', face='left', why='has built itself on the safe side, like anyone would'); L('DWEBBLE', 25, 18, 'grazes', face='left', why='trying a bit of rib on for size')
L('DIGLETT_1', 11, 22, 'stands', face='down', why='up in the barley for a look round'); L('DIGLETT_1', 12, 25, 'stands', face='left', why='up in the barley for a look round')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
