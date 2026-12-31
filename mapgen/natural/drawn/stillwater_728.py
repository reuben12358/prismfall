"""Stillwater (728).
1. What it is: one spring morning, thirty years ago, that hasn't finished.  All round it it's winter; you step over a line in the snow and there's mud, and new grass, and a tree in flower with the petals half way down.
2. The one big thing: the fall, off the top of the map and down eleven rows of rock into the basin, and not a drop of it has landed.  In front of it the islet, with the shrine and the tree.
3. Who lives here: nobody, inside.  Everything that's alive has come up to the line and stopped at it, each for its own reason.  (One's inside.  It's a Slowpoke, and it hasn't noticed.)
4. Small places: the weaver's yard, with the morning's net on the frame; the fisher's skiff, that he's about to get into; the parcels at the line, one a year; the stream, which is the same stream on both sides and only runs on
   one of them; Runa's camp up on the shelf, with everything that measures time pointed at it.
Heights: 0 the basin, 3 Runa's shelf, 8 the top of the wall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 48, 46; P1 = K.P1
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); M = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- the morning
R((6, 12), (13, 13), (34, 13), (34, 24), (33, 28), (35, 31), (33, 35), (31, 38), (27, 41), (15, 41), (9, 41), (6, 38), (5, 32), (7, 26), (5, 20))
# ---- the winter round it: the way in, along the line, the meadow by the stream, the lake shore, and Runa's shelf
R((22, 40), (27, 40), (27, 47), (22, 47)); R((9, 41), (22, 41), (22, 45), (13, 45), (9, 43)); R((27, 41), (31, 37), (35, 30), (34, 27), (47, 27), (46, 34), (40, 35), (40, 40), (48, 40), (47, 45), (40, 44), (31, 44), (27, 44)); R((38, 13), (45, 13), (46, 20), (45, 22), (43, 24), (39, 24), (37, 20))
# ---- the water: the basin, the bay the skiff's in, the stream over the line, the lake
d.area('~', (12, 17), (15, 14), (31, 14), (33, 17), (32, 25), (30, 29), (21, 31), (19, 32), (19, 35), (16, 35), (16, 27), (14, 24), (13, 21)); d.run('~', 3, (31, 27), (35, 28), (38, 29), (38, 34), (41, 38)); d.area('~', (39, 38), (43, 35), (48, 34), (48, 40), (43, 40), (42, 41), (40, 41), (39, 40))
d.area('.', (20, 22), (24, 20), (29, 21), (30, 24), (28, 27), (26, 28), (26, 32), (24, 32), (24, 28), (21, 27))
r = lambda w, *p: d.run('_', w, *p, on='.')
r(4, (24, 47), (24, 42)); r(3, (25, 43), (30, 42), (34, 38), (35, 33), (36, 31)); r(3, (40, 31), (41, 30), (41, 26))
for g in ([(42, 29), (46, 28), (46, 33), (43, 34)], [(31, 40), (35, 37), (38, 38), (38, 42), (32, 43)], [(43, 20), (46, 18), (45, 22), (42, 22)]): d.area('"', *g, on='.')
COVER = d.text()
h = Sketch(W, H, 52, rock('slate'), "0-45| 0", COVER, {}, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf')], steps='slate', tall=8331, shade='s', hedge='snow', ground=10395, ease=False)
h.ridges = True
# ---- the wall: it comes down in two flights on the west, and closes up behind the fall
edge(h, 8, (0, -1), (8, 0), (12, 2), (19, 4), (30, 3), (34, 1), (38, -1)); edge(h, 7, (0, 0), (7, 1), (11, 3), (18, 5), (31, 4), (35, 2), (39, 0)); edge(h, 6, (0, 1), (6, 2), (10, 4), (17, 6), (32, 5), (36, 3), (40, 1)); edge(h, 5, (0, 2), (5, 3), (9, 5), (16, 7), (33, 6), (37, 4), (41, 2))
edge(h, 4, (0, 6), (8, 7), (15, 8), (34, 7), (38, 5), (42, 4)); edge(h, 3, (0, 7), (7, 8), (14, 9), (36, 21), (39, 24), (43, 23)); edge(h, 2, (0, 8), (6, 9), (13, 10), (35, 22), (38, 25), (44, 24)); edge(h, 1, (0, 9), (5, 10), (12, 11), (34, 23), (37, 26), (45, 25))
h.settle(); h.wet &= h.ht == 0
h.flight(40, 24, 3, 3, 'slate')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- mud where the snow's gone, and grass in the mud
Z = M((5, 11), (13, 12), (34, 12), (34, 24), (33, 28), (35, 31), (33, 35), (31, 38), (27, 40), (22, 41), (16, 40), (10, 41), (6, 39), (4, 32), (6, 26), (4, 19)); h.noplant |= Z; h.clear(5, 30, 7, 40)
G = (M((7, 15), (9, 14), (11, 15), (11, 18), (10, 20), (11, 24), (9, 26), (7, 26), (6, 22), (5, 18)) | M((8, 36), (11, 37), (14, 36), (19, 37), (20, 39), (17, 39), (14, 40), (9, 39))
     | M((29, 30), (32, 29), (34, 31), (32, 35), (30, 37), (27, 38), (25, 39), (24, 36), (27, 34), (28, 32)) | M((22, 23), (25, 21), (28, 22), (29, 24), (27, 26), (23, 26)) | M((10, 13), (13, 13), (12, 15), (10, 15))); h.road(('patch', 'wf_g'), G & Z)
below = h.under
def under(L):
    """the mud goes on under the water, so there's no snow round the edge of it"""
    below(L); m = Z | h.wet & (np.arange(W) < 34); e = shapes(m)
    for y, x in np.argwhere(m & ~h.cl): L[0, y, x], L[1, y, x] = (P1('E_floorpatch_00'), 0) if e[y, x] == 0 else (L[0, y, x], P1('E_floorpatch_%02d' % e[y, x]))
h.under = under
# ---- the fall.  Three strands of it: the big one, and two that found their own way down
F = np.array([list(range(19290 + 4 * j, 19294 + 4 * j)) for j in range(5)])
def strand(x, y0, y1, cols, cap=True):
    for i, c in enumerate(cols):
        for y in range(y0, y1 + 1): j = 0 if cap and y == y0 else 4 if y == y1 else 1 + (y - y0) % 3; h.raws += [(1, x + i, y, int(F[j][c])), (2, x + i, y, 0)] if j < 4 else [(0, x + i, y, 336), (1, x + i, y, int(F[j][c])), (2, x + i, y, 0)]
strand(20, 0, 14, [0, 1, 2, 1, 2, 1, 2, 3], cap=False); strand(15, 5, 14, [0, 1, 3]); strand(30, 6, 14, [0, 3]); h.clear(17, 0, 30, 3)
# ---- the weaver's and the fisher's
h.bridge(37, 30, 41, 32, 'h')
# the house is Isenmar timber with its roof bare: it's spring where it stands, and nothing over the line has snow on it
C = K.STAMPS['sh_cot']; K.STAMPS['ok_weaver'] = dict(w=8, h=7, layers=[[[0 if i == 0 and j < 3 else C['layers'][z][j][i] for i in range(8)] for j in range(7)] for z in range(3)])
P(('ok_weaver', 7, 27), ('hb_boat2', 16, 33), ('gw_rack', 6, 34), ('gw_spool', 12, 35), ('hb_fish', 9, 37), ('hb_barrel', 19, 35), ('pf_signpost', 21, 38), ('pf_shrine', 23, 21))
h.tile('hb_rope', (15, 36))
T('nt_blossom', (26, 22)); T('nt_lime', (5, 15), (8, 13), (4, 21), (6, 25), (28, 32), (9, 25)); T('tr_oak', (3, 27), (3, 34))
P(('nt_shrub1', 7, 17), ('nt_shrub0', 9, 15), ('nt_shrub1', 31, 34), ('nt_azalea0', 26, 36), ('nt_shrub1', 16, 37), ('nt_lily', 12, 17), ('nt_lily', 12, 23), ('nt_lily', 28, 29), ('nt_bush1', 7, 19))
for n, *at in (('gr_clover0', (8, 21), (10, 17), (30, 36), (24, 25), (12, 38), (27, 23)), ('gr_clover1', (9, 19), (28, 35), (31, 31), (17, 38), (25, 22)), ('gr_tuft1', (8, 24), (29, 34), (13, 37))): h.tile(n, *at)
# ---- the weaver's garden, in since Tuesday; the net she's mending; the washing
h.tile('gr_tuft0', (5, 31), (6, 31)); h.tile('gr_tuft2', (5, 32)); h.tile('gr_tuft1', (6, 32));
P(('pf_p_net', 13, 36), ('hb_washline', 5, 28))
# ---- what's half way down: the petals, and the spray
for n, *at in (('lm_bleed0', (25, 24), (29, 25), (24, 27)), ('lm_bleed1', (28, 26), (25, 21)), ('lm_bleed2', (27, 25), (26, 27))): h.tile(n, *at)
# ---- at the line.  Somebody brings a parcel every year and leaves it where the road stops
P(('fw_brazier', 21, 42), ('fw_brazier', 27, 42), ('hb_boxes2', 17, 41), ('wr_sacks', 15, 41), ('hb_boxes', 18, 41), ('fw_sled', 28, 43), ('wr_picket', 9, 42), ('wr_picket', 33, 36), ('wr_picket', 35, 28))
# ---- Runa's camp.  Everything she's got that measures time is pointed at the fall
P(('wr_tent_w', 43, 13), ('wr_tripod', 39, 19), ('wr_dial', 40, 20), ('pf_logbench', 40, 13), ('fw_brazier', 43, 16), ('fw_wood', 44, 17), ('hb_barrel', 46, 15))
# ---- the winter
T('x_pine_snow', (45, 29), (43, 44)); T('x_tree_snow', (44, 31))
P(('x_boulder_slate', 46, 41), ('fw_brazier', 42, 28), ('fw_wood', 43, 33))
for n, *at in (('fw_floe0', (41, 36), (46, 38), (39, 34)), ('fw_floe1', (44, 36), (40, 39)), ('fw_drift1', (13, 41), (33, 38), (36, 29)), ('fw_drift0', (29, 41),), ('fw_tracks1', (24, 43), (25, 44), (33, 41))): h.tile(n, *at)
def L(*a, **k): h.life(*a, **k)
L('SLOWPOKE', 21, 31, face='down', why="lives here.  Put its tail in after breakfast.  Hasn't noticed")
L('DELIBIRD', 16, 43, face='up', why="has a parcel for the weaver.  Comes every year and gets this far")
L('SNEASEL', 18, 43, 'bolts', face='up', why="reading the labels")
L('STOUTLAND', 13, 42, 'sleeps', face='up', why="the fisher's.  Or the fisher's dog's grandson, by now; they've always waited here")
L('BANETTE', 11, 42, face='up', turns=False, why="was left on the grass by somebody who only went in for a minute")
L('MRMIME_1', 23, 41, face='up', why="there's a wall there.  For once he isn't pretending")
L('SAWSBUCK_3', 31, 39, face='left', why="can smell grass"); L('DEERLING_3', 30, 40, face='left', why="has never seen any"); L('DEERLING_3', 32, 41, face='left', why="thinks it's been made up")
L('BEARTIC', 36, 34, face='right', why="fishes where the stream's running")
L('CUBCHOO', 35, 30, face='left', why="fishes the other side of the line.  There's one right there, and it won't come any nearer")
L('HOOTHOOT', 41, 21, face='left', why="always knows what time it is.  Is having a bad time of it here"); L('CHIMECHO', 45, 18, face='left', turns=False, why="Runa's.  It'll ring if anything down there moves")
L('FROSMOTH', 36, 38, 'flies', [(30, 42), (36, 38), (35, 29)], face='left', why="goes to the flowers, the way the others go to a lamp")
for i in (0, 1, 2): L('DUCKLETT', 42 + i, 37, 'swims', [(42 + i, 39), (43 + i, 39), (43 + i, 37)], face='left', why="came down on the one that's wet.  The other's like a floor")
L('SWINUB', 34, 43, 'walks', [(28, 42)], face='left', why="can smell mud"); L('SWINUB', 36, 43, 'walks', [(30, 42)], face='left', why="behind the first"); L('SWINUB', 37, 42, 'walks', [(32, 42)], face='left', why="behind the second")
L('BERGMITE', 41, 43, face='up', why="watches the Barbaracle"); L('BERGMITE', 43, 42, face='right', why="closer than its mother would like")
if __name__ == '__main__': h.paint()
