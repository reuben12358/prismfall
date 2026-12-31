"""Frostfang Pass (704).
What it is: the gap between a mountain and a glacier.  The left-hand wall's rock, and it stays where it is.  The right-hand wall's ice, and every year it's a bit nearer.
The big thing: the glacier, all down the east side with its nose across the middle, and the wardens' stakes on its back.  They put a straight line of them across it once in every warden's time.  This one's is
nearly straight.  The last one's sags.  The one before's has gone round like a bow.  Nobody's had to put up a sign.
Which way things go: the wind comes down from the top and out of the south mouth, with the snow in it.  The water drips off the ice, crosses the upper hall, falls down the split in the nose and goes away
under the west wall.
Who's here: rock lives on the rock side and ice on the ice side.  A Mamoswine came out of the glacier last spring, a good while after it went in.  Sealeo have the lake, and a Beartic's teaching its cub to fish it.
Small places: the wardens' fire at the south mouth; the fangs, on the shelf under the west wall; the needle and the sledge by the ice, for next year's stakes; and somebody's hut, that went in at the top of the
glacier and has just come out of the bottom.
1 the lower hall, 5 the upper one, 7 the stair."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 64, 64
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
# ---- the south mouth, the lower hall, and the bay under the west wall
R((29, 66), (36, 66), (36, 61), (39, 58), (39, 53), (48, 53), (54, 50), (56, 46), (53, 41), (48, 41), (47, 46), (41, 47), (38, 42), (38, 38), (36, 36), (32, 36), (31, 37), (20, 36), (20, 35), (16, 35), (12, 35), (9, 37), (8, 41), (8, 47), (12, 50), (19, 50), (24, 53), (25, 58), (28, 61))
# ---- the way up through the ice, on the other side
R((44, 35), (48, 35), (51, 38), (52, 43), (48, 43), (47, 39), (44, 38))
# ---- the upper hall
R((14, 27), (15, 23), (20, 20), (25, 19), (27, 16), (38, 16), (40, 20), (45, 21), (50, 25), (50, 29), (48, 31), (44, 31), (43, 28), (40, 26), (37, 27), (35, 31), (28, 31), (20, 31), (15, 30))
# ---- the neck, and the stair at the end of it
R((28, 18), (27, 13), (25, 11), (26, 9), (29, 8), (36, 8), (38, 11), (37, 14), (37, 18))
floor = d.g == '.'
# ---- the water: off the ice, over the hall, down the split, across the bottom and in under the wall
d.area('~', (41, 21), (46, 22), (47, 25), (42, 26), (40, 24)); d.run('~', 3, (42, 24), (37, 24), (31, 25), (27, 27), (25, 28), (25, 38)); d.area('~', (18, 38), (22, 36), (30, 36), (32, 38), (30, 41), (26, 42), (25, 45), (21, 47), (15, 47), (13, 45), (15, 42)); d.run('~', 3, (17, 45), (12, 46), (5, 47))
floor |= d.g == '~'
# ---- snow, where the wind drops it; wet, where the ice drips; and where people walk
Q = lambda k, *p: d.area(k, *p, on='.')
Q('=', (26, 8), (34, 8), (35, 11), (31, 12), (29, 14), (27, 13), (25, 11)); Q('=', (27, 17), (30, 17), (28, 20), (24, 22), (19, 23), (16, 25), (15, 23), (21, 20)); Q('=', (27, 61), (33, 60), (36, 55), (39, 53), (39, 58), (36, 61), (36, 66), (28, 66)); Q('=', (8, 37), (12, 35), (15, 36), (11, 40), (8, 42))
Q('+', (46, 21), (51, 24), (51, 28), (47, 31), (43, 30), (47, 27)); Q('+', (31, 36), (36, 36), (39, 38), (39, 44), (36, 42), (33, 41), (31, 41)); Q('+', (47, 40), (53, 40), (56, 47), (52, 49), (47, 48), (40, 49), (40, 46), (47, 46))
Q('_', (30, 60), (33, 60), (35, 55), (36, 50), (33, 47), (27, 47), (20, 50), (14, 50), (14, 47), (22, 47), (26, 50), (29, 55)); d.run('_', 3, (12, 44), (13, 40), (17, 37), (18, 34), on='.'); d.run('_', 3, (18, 32), (18, 27), (22, 23), (28, 20), (32, 18), (32, 13), on='.')
COVER = d.text()
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Dyed(W, H, 57, rock('grey'), "0-63| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'S_floorpatch_'), ('patch', 'wf_s'), ('patch', 'L_floorpatch_')], steps='slate', ground=G4, ease=False)
low = np.ones((H, W), int); low[:35] = 5; low[:16] = 7
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
# ---- how high it all goes.  The mountain in three lifts, none of them level with another; the glacier a step at a time, and every step bowed the way the stakes are
top = np.full((H, W), 5)
def lift(v, *p):
    c = Canvas(W, H, '.'); c.area('#', *p); top[c.g == '#'] = v
lift(9, (-2, -2), (66, -2), (66, 34), (-2, 34), (-2, 26)); lift(6, (-2, 26), (5, 25), (13, 30), (12, 36), (4, 40), (-2, 41)); lift(11, (20, -2), (19, 4), (21, 9), (21, 14), (26, 19), (39, 19), (42, 13), (42, -2));
for v, y in ((11, -9), (10, 6), (9, 15), (8, 27), (7, 40), (6, 53)): lift(v, (41, y), (45, y + 1), (49, y + 3), (54, y + 4), (59, y + 3), (62, y + 1), (66, y), (66, 66), (41, 66))
lift(4, (37, 33), (44, 36), (47, 40), (48, 48), (38, 48))
ICE = Canvas(W, H, '.'); ICE.area('#', (34, -2), (36, 1), (39, 3), (39, 6), (41, 13), (42, 18), (47, 22), (50, 28), (41, 25), (35, 25), (30, 30), (20, 31), (20, 36), (37, 36), (38, 49), (47, 49), (46, 53), (41, 53), (39, 58), (42, 66), (66, 66), (66, -2)); ICE = ICE.g == '#'
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, np.maximum(top, low[iy, ix] + 1))); h.ht[4:8, 30:35] = np.array([[10], [10], [9], [8]]); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor; h.dyed = [(ICE, 'ice')]
bad = floor & (h.ht != low); print('floor sunk', [(int(x), int(y), int(h.ht[y, x])) for y, x in np.argwhere(bad) if y != 15][:40])
h.flight(16, 31, 4, 4, 'slate'); h.flight(44, 31, 4, 4, 'ice'); h.flight(30, 14, 5, 2, 'slate'); h.flight(30, 5, 5, 3, 'slate'); h.planks(34, 22, 36, 26, 'pier'); h.planks(10, 44, 12, 48, 'pier')
# ---- further into the mountain than anybody's been, it's dark.  It never gets dark in the ice
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & ~ICE & (far > 6)):
        if (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('L_m%d%s' % (min(3, (int(far[y, x]) - 7) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.raws += [(z, x, 4, K.P1('L_m3a') if z == 0 else 505 if z == 1 else 0) for x in range(30, 35) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- the stakes.  This warden's, the last one's, the one's before, and what's left of a line nobody remembers
one('fw_peg', (44, 3), (46, 3), (48, 3), (50, 4), (52, 4), (54, 4), (56, 4), (58, 4), (60, 3), (62, 3)); one('fw_peg', (46, 10), (47, 11), (48, 12), (49, 13), (51, 14), (53, 14), (55, 15), (57, 14), (59, 13), (60, 12), (62, 11), (63, 10)); one('fw_peg', (51, 19), (51, 21), (52, 23), (53, 25), (55, 26), (57, 26), (59, 25), (60, 23), (61, 21), (62, 19)); one('fw_peg', (55, 34), (56, 37), (59, 39), (62, 35))
P(('wr_tripod', 49, 23), ('fw_sled', 47, 22), ('x_boulder_ice', 43, 29))
# ---- the wardens' fire at the south mouth
P(('fw_brazier', 28, 55), ('pf_signpost', 28, 58), ('pf_logbench', 25, 55), ('fw_wood', 26, 53), ('pf_sledge', 37, 57), ('pf_signpost', 27, 10), ('cv_lamp_on', 20, 29), ('cv_lamp_on', 29, 17), ('cv_lamp_on', 13, 48), ('cv_lamp_on', 43, 29))
# ---- the fangs, on the shelf under the west wall
P(('cr_blue_t', 10, 41), ('cr_clear_t', 8, 40), ('cr_clear_e', 9, 43), ('cr_blue_e', 12, 36), ('cr_clear_t', 13, 35), ('cr_blue_e', 8, 43)); one('cr_clear_c', (11, 37), (14, 36))
# ---- what the glacier's finished with: somebody's hut, that went in at the top of it
P(('nr_ruin', 52, 43), ('dl_post', 50, 48), ('cv_drift', 53, 47), ('x_boulder_ice', 41, 47), ('x_boulder_ice', 38, 44), ('x_boulder_ice', 50, 39)); one('fw_peg', (54, 48), (52, 49), (43, 47)); one('fw_tracks1', (31, 61), (32, 59), (30, 10), (31, 12), (32, 10)); one('cr_clear_c', (39, 47), (47, 41), (52, 41), (46, 48), (33, 36), (37, 39))
P(('x_boulder_grey', 21, 50), ('x_boulder_grey', 15, 22), ('x_boulder_grey', 34, 17), ('x_boulder_grey', 26, 12), ('x_boulder_grey', 38, 53), ('x_boulder_grey', 9, 48))
one('S_rubble0', (17, 24), (24, 21), (36, 19), (31, 52), (23, 51), (35, 12), (15, 38)); one('S_rubble1', (21, 21), (35, 55), (27, 51), (29, 9), (36, 59))
L = h.life
L('NOSEPASS', 21, 25, 'stands', face='up', turns=False, why='points north.  The wardens set their needles by it'); L('BOLDORE', 14, 39, 'stands', face='right', why='rock lives on the rock side'); L('ROGGENROLA', 13, 41, 'grazes', why='with the Boldore'); L('ROGGENROLA', 24, 23, 'stands', face='left', why='come to see what the Nosepass is looking at')
L('AVALUGG', 35, 39, 'stands', face='left', turns=False, why='ice lives on the ice side'); L('BERGMITE', 37, 41, 'stands', face='right', why='eating the glacier'); L('BERGMITE', 37, 43, 'stands', face='right', why='eating the glacier'); L('BERGMITE', 48, 44, 'stands', face='left', why='eating the glacier: it was here first, there are bits of this one left over')
L('EISCUE', 32, 40, 'stands', face='up', why="under the drip, till its head's back on"); L('SEALEO', 21, 41, 'swims', [(19, 43), (24, 38), (28, 38), (23, 42)], why='round and round where the fall comes in'); L('SEALEO', 18, 45, 'swims', [(16, 45), (22, 44)], why='the other one, waiting for something to come down the fall')
L('BEARTIC', 26, 46, 'stands', face='left', why='fishing'); L('CUBCHOO', 25, 48, 'stands', face='left', why='being taught to fish')
L('MAMOSWINE', 49, 46, 'sleeps', face='left', why="came out of the ice last spring, a good while after it went in, and hasn't gone far"); L('SWINUB', 49, 48, 'grazes', why='adopted it'); L('SWINUB', 53, 46, 'grazes', why='so did this one')
L('DELIBIRD', 26, 57, 'stands', face='right', why='on its way down, thawing out'); L('VANILLISH', 28, 9, 'stands', face='right', why='blown in with the snow'); L('VANILLISH', 36, 11, 'stands', face='left', why='blown in with the snow')
L('CRYOGONAL', 30, 32, 'flies', [(30, 33), (40, 30), (44, 40), (38, 34)], why='goes along the front of the ice, all day, looking at it'); L('MRMIME_1', 20, 22, 'grazes', why='has found the slippery bit')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
