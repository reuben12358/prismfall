"""The Ossuary of Dunes (624).
What it is: you go in at the mouth, and it isn't until you're standing in the big hall that you notice the walls have ribs.
The big thing: the inside of the animal.  Throat, chest, hips; the ribs come through the rock on both sides and go on into the dark, and there's water where the heart was.
What made it: the animal made the hole.  Masons laid a floor in it, dead straight, and gave the bays between the ribs to their dead.  Then a joint of the back came down and let the light in, and the wall went on the right, and
the sand's been coming in by it ever since.  So the left's in order and the right's a beach.
Who's here: the ones who look after the dead: Yamask, one to a slab, and one with no slab.  A Honedge that was laid on somebody's chest and has been very patient about it.  Bronzor on the walls, that the masons hung for
mirrors, still turning to the light; a Claydol that's most of a sundial.  And on the right, whatever came in with the sand.
The small places: the three bays; the urns on the shelf nobody can get up to; the dial, under the hole the light comes in by, with the water up to the edge of it; the pool, and what people have left beside it; the camp by the stele, where somebody once spent a
week burying all this again; the tombs in the hips.
0 the floor, 3 the hips, 5 the hill."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 44, 40; P1 = K.P1; C = lambda: Canvas(W, H, '.')
d = C()
# ---- the heart
d.area('~', (20, 23), (25, 23), (25, 25), (23, 26), (20, 26))
# ---- what the masons laid: one aisle from the mouth to the stair, one across it, and the floors of the bays.  It's straight because they were
d.area('_', (20, 16), (24, 16), (24, 38), (20, 38), off='~'); d.area('_', (6, 19), (27, 19), (27, 21), (6, 21), off='~'); d.area('_', (6, 23), (11, 23), (11, 25), (6, 25)); d.area('_', (7, 28), (13, 28), (13, 30), (7, 30)); d.area('_', (16, 7), (28, 7), (28, 11), (16, 11))
# ---- how far the sand's got
d.area('=', (30, 17), (33, 18), (38, 19), (38, 24), (37, 28), (36, 31), (31, 31), (28, 29.6), (27, 27.4), (25, 26.6), (25, 24), (27, 23), (28, 20.6), (31, 20), off='~_')
h = Dyed(W, H, 57, rock('brown'), "0-39| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'warm'), ('patch', 'cs_wet_')], steps='bone', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]])
def hole(n, *polys):
    """everything's n high or more but for these holes"""
    m = np.zeros((H, W), bool)
    for p in polys: m |= C().area('#', *p)
    h.raise_(n, ~m)
# ---- the hollow, line by line.  Throat and chest at the bottom of it; the hips three steps up; and on the left, over the first bay, the lines part and there's a shelf
hole(1, ((5, 23), (7, 23), (7, 25), (5, 25)), ((6, 19), (8, 18), (12, 18), (13, 16), (29, 16), (30, 18), (33, 18), (37, 19), (38, 21), (38, 28), (36, 31), (31, 31), (28, 30), (27, 32), (27, 36), (25, 39), (19, 39), (17, 37), (16, 34), (16, 31), (12, 31), (9, 32), (7, 31), (6, 29)))
hole(2, ((5, 18), (8, 17), (11, 17), (12, 15), (32, 15), (34, 17), (38, 18), (39, 21), (39, 28), (37, 32), (31, 32), (29, 31), (28, 33), (28, 37), (26, 40), (18, 40), (16, 38), (15, 35), (15, 32), (12, 32), (9, 33), (6, 32), (5, 29)))
hole(3, ((4, 17), (7, 16), (10, 16), (11, 14), (33, 14), (35, 16), (39, 17), (40, 21), (40, 28), (38, 33), (31, 33), (30, 32), (29, 34), (29, 38), (27, 41), (17, 41), (15, 39), (14, 36), (14, 33), (12, 33), (9, 34), (5, 33), (4, 29)))
hole(4, ((3, 16), (5, 14), (10, 14), (12, 13), (14, 13), (14, 7), (16, 5), (20, 5), (20, 4), (24, 4), (24, 5), (28, 6), (30, 8), (30, 13), (34, 13), (36, 15), (40, 16), (41, 21), (41, 28), (39, 34), (32, 34), (30, 35), (30, 39), (28, 42), (16, 42), (14, 40), (13, 37), (13, 34), (9, 35), (4, 34), (3, 29)))
hole(5, ((2, 15), (4, 13), (10, 12), (13, 12), (13, 7), (15, 4), (19, 4), (19, 3), (25, 3), (25, 4), (29, 5), (31, 7), (31, 12), (35, 12), (37, 14), (41, 15), (42, 21), (42, 28), (40, 35), (32, 35), (31, 36), (31, 40), (29, 43), (15, 43), (13, 41), (12, 38), (12, 35), (9, 36), (3, 35), (2, 29)))
# ---- the four limbs.  Every one of them's a puzzle, so they're where they were, square for square
limb = np.zeros((H, W), bool); limb[20, 2:6] = limb[20, 38:42] = True; limb[28, 3:6] = limb[29:31, 2:6] = True; limb[28, 38:41] = limb[29:31, 38:42] = True
h.ht = np.minimum(h.ht, ND.distance_transform_cdt(~limb, 'chessboard')); h.settle(); open5 = h.ht >= 5
# ---- the bones: each rib from its end in the hall, out through the wall and on into the hill
BONE = np.zeros((H, W), bool)
def bone(w, *p): m = C().run('#', w, *p); BONE[:] |= m; return m
ribs = bone(2, (12, 17.6), (12, 15), (10.4, 12), (7, 10), (2, 10.4), (-2, 12)) | bone(2, (11.6, 22.6), (8, 21.8), (5, 21.8), (3, 22.8), (1, 24), (-2, 26)) | bone(2, (0, 24), (2, 26)) | bone(2, (11, 26.4), (8, 25.6), (5, 26), (1, 27)) | bone(2, (12.6, 30.6), (9.6, 32), (7, 34.4), (5, 38), (5, 42))
ribs |= bone(2, (31, 18), (32.4, 14.6), (35, 11.6), (39, 10), (45, 11)) | bone(2, (36, 22.8), (39, 22.6), (42, 24), (46, 26)) | bone(2, (40, 26.2), (43, 27)) | bone(2, (32, 32), (35, 34), (37.6, 37), (38, 42))
h.ht[ribs] += 1
# ---- the hips
plate = C().area('#', (9, 4), (13, 3), (14, 6), (14, 12), (12, 13), (9, 11), (8, 7)) | C().area('#', (30, 6), (32, 3), (35, 4), (36, 7), (35, 11), (32, 12), (30, 12)); BONE |= plate
# ---- two joints of its back, that came down
def joint(*p): m = C().area('#', *p); BONE[:] |= m; h.raise_(1, m)
joint((14, 23), (18, 23), (18, 26), (14, 26)); joint((22, 29), (27, 29), (27, 32), (22, 32))
# ---- the sand: down the wall in the corner, and what's settled at the bottom of the hall
SAND = C().area('#', (37, 11), (41, 10), (43, 14), (44, 20), (36, 20), (35, 16)) & (h.ht > 0) & ~BONE
def drift(n, *p): m = C().area('#', *p) & (h.ht < n); SAND[:] |= m; BONE[:] &= ~m; h.raise_(n, m)
drift(1, (29, 28), (32, 27), (35, 28.6), (37, 30), (37, 32), (30, 32)); drift(2, (31, 29), (34, 29), (36, 31), (36, 33), (31, 33)); drift(1, (35, 17), (38, 17), (38, 20), (36, 20))
h.settle(); h.ridges = True; BONE &= h.ht > 0; h.rocky |= (h.ht > 0) & (h.ht != 3) | BONE | (h.ht == 3) & ~C().area('#', (14, 5), (30, 5), (30, 13), (14, 13))
h.wet &= h.ht == 0
h.roads[1][1][h.ht > 0] = False                                                              # the damp stops where the heap starts
h.flight(20, 13, 4, 3, 'bone')
# ---- past the wall it's just the hill, and dark
under = (C().area('#', (-1, 31), (3, 31.6), (6, 33.4), (11, 33), (13, 34), (14, 41), (-1, 41)) | C().area('#', (30, 36), (33, 34), (37, 32.4), (40, 33.6), (45, 32), (45, 41), (29, 41))) & (h.ht >= 3)
far = ND.distance_transform_cdt(open5, 'chessboard')
for y, x in np.argwhere((far > 1) & ~BONE & ~SAND | under & ~BONE): h.raws += [(0, int(x), int(y), P1('E_m%d%s' % (min(3, max(0, far[y, x] - 1) // 2), 'ab'[int((x * 5 + y * 3) % 7 < 2)]))), (1, int(x), int(y), 0), (2, int(x), int(y), themes.SEAL)]
h.keep(624, (3, 20, 5, 20), (2, 20, 2, 20), (3, 28, 5, 28), (2, 29, 5, 30), (38, 20, 41, 20), (38, 28, 40, 28), (38, 29, 41, 30), (20, 27, 23, 27), (21, 4, 22, 4))
# ---- bone's bone, sand's sand and the hill's the hill
h.dyed = [(BONE, 'bone'), (SAND, 'sand')]
# ---- the masons' floor doesn't go over anything that's rock, and it runs on under the joint that fell on it: the kerb's left out along that side
h.roads[0][1][h.rocky] = False; h.roads[0][1][18:23, 19:24] = False
PAVE = themes.TINT['street_warm'][0]; TOP, RIGHT, TOPRIGHT = PAVE + 20, PAVE + 24, PAVE + 36
h.raws += [(1, 21, 28, TOP), (1, 22, 28, TOP), (1, 23, 28, TOPRIGHT), (1, 21, 29, PAVE), (1, 21, 30, PAVE), (1, 21, 31, PAVE), (1, 21, 32, PAVE), (1, 22, 32, PAVE), (1, 23, 32, RIGHT)]
h.raws += [(0, 22, 29, PAVE), (0, 23, 29, PAVE), (0, 22, 30, PAVE), (0, 22, 31, PAVE), (0, 23, 31, PAVE)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at); B, S, R = rock('bone'), rock('sand'), rock('brown')
cone = lambda f, *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(f['big'])]; rubble = lambda f, *at: [h.tile(f['heap'][k], (x, y)) for x, y, k in at]
# ---- the four murals, each between its own two columns; the last of the columns is under the sand
P(('hb_banner', 9, 16), ('nr_col', 8, 17), ('nr_col', 10, 17), ('hb_banner', 17, 14), ('nr_col', 16, 15), ('nr_col', 18, 15), ('hb_banner', 34, 16), ('nr_col', 33, 17), ('hb_banner', 18, 4), ('nr_col', 17, 5)); rubble(S, (35, 18, 0), (36, 18, 1))
# ---- the dial, and the light on it
P(('lm_sun', 19, 18), ('cv_shaft', 20, 18))
# ---- the dead.  A slab each, and a shelf for the ones that were only an armful
P(('mn_sheet_sofa', 7, 23), ('mn_sheet_sofa', 8, 30), ('mn_sheet_sofa', 11, 30), ('mn_sheet_sofa', 9, 27), ('mn_plinth', 5, 14), ('mn_plinth', 6, 14), ('mn_plinth', 8, 14), ('mn_plinth', 9, 14)); T('wr_bones1', (12, 27))
# ---- the hips: three tombs, and a place that's been kept, with a candle on it; and the seal
P(('mn_sheet_table', 17, 8), ('mn_sheet_table', 26, 8), ('mn_sheet_sofa', 26, 11), ('lm_pillar', 20, 2), ('lm_pillar', 23, 2), ('lm_statue', 27, 4), ('fw_brazier', 19, 5), ('fw_brazier', 24, 5)); T('mn_wax', (25, 7), (17, 11)); T('mn_plinth', (14, 6)); T('wr_bones0', (15, 12)); rubble(R, (28, 12, 1), (29, 9, 0))
# ---- beside the water
T('cs_shell0', (18, 24), (26, 24)); T('cs_shell1', (19, 26)); T('mn_petals', (25, 26)); T('mn_wax', (18, 25), (26, 23)); rubble(B, (13, 25, 1), (18, 22, 0), (27, 28, 1), (21, 31, 0), (27, 32, 1))
# ---- the camp by the stele.  It took somebody a week to bury it, on their own, and they left the barrow
P(('pf_roadstone', 18, 34), ('hb_boxes', 25, 34), ('cv_tools', 26, 36), ('hb_barrel2', 26, 33)); T('wr_sacks', (25, 36)); cone(S, (16, 35)); rubble(S, (18, 36, 0)); T('wr_firering', (24, 34))
# ---- the way in, and the foot of the stair
P(('fw_brazier', 19, 37), ('fw_brazier', 24, 37), ('fw_brazier', 19, 15), ('fw_brazier', 24, 15)); rubble(B, (18, 38, 0), (25, 37, 1))
# ---- the beach
P(('nr_colfall', 28, 22), ('nr_col', 33, 21), ('x_boulder_sandstone', 36, 21)); cone(S, (29, 24)); rubble(S, (30, 18, 1), (28, 27, 0), (36, 27, 1), (33, 26, 0)); rubble(B, (34, 23, 1), (31, 27, 0), (37, 24, 0)); T('wr_ripple0', (31, 22), (35, 26), (29, 20)); T('wr_ripple1', (34, 20), (28, 25), (32, 25)); T('wr_ripple2', (30, 26), (36, 19), (31, 20)); T('wr_bones0', (32, 19), (30, 23)); T('wr_bones1', (36, 23)); T('cs_shell0', (33, 25))
# ---------------- who's here
L = h.life
L('YAMASK', 9, 23, 'stands', face='left', why='at the head of its own slab.  Holds its face up to it every so often, to compare')
L('YAMASK', 10, 29, 'stands', face='down', why='at the foot of its own')
L('YAMASK', 14, 27, 'stands', face='left', why="hasn't got one.  Has been round all of them twice")
L('HONEDGE', 13, 28, 'sleeps', face='left', why="was laid on somebody's chest, and has been very patient about it")
L('SINISTEA', 19, 24, 'stands', face='right', why='was left by the water for somebody, with tea in it.  The tea got tired of waiting')
L('BRONZOR', 15, 17, 'stands', face='right', why='the masons hung it there for a mirror.  It still turns to the light')
L('BRONZOR', 26, 17, 'stands', face='left', why='the other mirror')
L('CLAYDOL', 25, 19, 'stands', face='left', why='stands in the light and turns with it, once a day, and that is what time it is')
L('LUNATONE', 21, 24, 'flies', path=[(23, 24), (22, 25)], face='down', why='comes down at night to look at itself in the water, and has been late going back')
L('ROLYCOLY', 25, 18, 'stands', face='left', why='sits by the big one, because the big one used to be warm')
L('CUBONE', 21, 30, 'stands', face='right', why='standing by a bone the size of a house, working out how you would even wear it')
L('WOOBAT', 13, 21, 'flies', path=[(12, 24), (13, 27), (15, 21)], face='down', why='lives in the hollow of a rib.  Goes out by the hole the light comes in')
L('SANDYGAST', 31, 24, 'stands', face='left', why='came in with the sand.  Was the sand')
L('DIGLETT', 34, 26, 'stands', face='down', why="was digging in a straight line and came out in somebody's chest")
L('TRAPINCH', 28, 24, 'stands', face='up', why='at the bottom of the only slope in here, waiting for whatever else comes down it')
L('SANDILE', 35, 25, 'sleeps', face='left', why="asleep flat on the floor, because it's warm.  It didn't use to be")
L('CARBINK', 25, 8, 'stands', face='left', why="has been in the wall as long as the wall has.  Thinks that everybody else is visiting")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
