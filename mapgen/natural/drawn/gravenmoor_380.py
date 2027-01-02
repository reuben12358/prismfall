"""Gravenmoor (380).
What you'd tell a friend: the dead never moved out.  The best-kept street in town is Barrow Row, front doors let into the hill, with a mat and a lamp and a pot plant each; and there's one of them who has only a floor and one wall
    left, and stands at the wall every day where his door ought to be.
The one big thing: the hill.  One hill, high in the east and low in the west: the west end of the town lies along a mere, the upper street and the cathedral are above it, and the lines of rock part round the square and come
    together again in one tall face over Barrow Row.
What they live on: candles and bells.  The vestry boils the tallow and keeps bees in the heather for the good wax; the founder's yard has the last batch hung up to cool.
What's behind the houses: the family.  Where anybody else would have a kitchen garden there's a row of stones, and beans between them.
Where everyone passes: the square under the cathedral steps, where there's always one sweeping and two playing.
Where the town gives up: the old parish row, which goes down into the mere.  You can see two of the roofs.  The lamps go on along the bottom of it, and they're lit.
Small places: Vane Hall, where the removers stopped with the piano on the grass; the bell yard, and three in the row that nobody cast; the hospice, with its sheets out; tea on the graves; the skiff, and what wants to go with it.
Heights: 0 the wood, 3 the gate and Barrow Row, 6 the low side and the square, 9 the upper street and the hospice, 10 Vane Hall, 13 the cathedral.
Row 26 from x 28 to 45, and x 42 from the gate to row 53, are kept clear: two scenes walk there.  Nobody gets past 40-43,61 (the gate), 64-66,40 and 69,38-39 (the hospice), 42-45,23 (the cathedral) without the scene.
WHAT IT IS BUILT OF (Flint, 2027-01-02).  By people who bury well, so the dead have the stone houses.  Columns, a pediment, a step, a door that will still hang true in a thousand years: that's Barrow Row, and that's the two at the
    gate, who were the first two sextons and asked to be kept useful.  The church builds in dark brick, under slate, steep, because of the wet.  The living build for the living: violet tile on a timber frame with plaster in it, good
    for a hundred years or so, which is all anybody's asked of it.  You can tell who lives in a house here by how long it's meant to last.
NOBODY ELSE HAS the Hollow Cathedral: a black tower, eight-sided, with a hole in the dome you could drop a bell through, and somebody did.  They've never mended it.  It's how the voices get in."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *

d = Canvas(84, 68, '#'); R = lambda *p: d.area('.', *p)
# ---- the hill's two heads: Vane Hall by itself, and the cathedral
R((6, 6), (22, 5), (25, 9), (25, 20), (7, 20), (5, 13)); R((32, 6), (54, 5), (57, 10), (57, 20), (32, 20))
# ---- the low side: under Vane Hall and down along the mere
R((9, 23), (27, 22), (27, 32), (48, 32), (48, 36), (60, 38), (60, 42), (45, 42), (45, 52), (27, 52), (25, 56), (9, 55), (3, 53), (1, 48), (1, 34), (5, 31), (8, 28))
# ---- the high side: the upper street, the chandlers, the hospice
R((26, 23), (60, 22), (62, 14), (78, 13), (80, 20), (84, 21), (84, 28), (80, 31), (80, 38), (77, 42), (56, 42), (49, 37), (48, 31), (26, 31))
# ---- the bottom of it: the gate, and Barrow Row
R((28, 53), (46, 51), (46, 43), (57, 43), (58, 46), (77, 46), (80, 50), (78, 55), (73, 59), (28, 59)); R((38, 58), (46, 58), (45, 68), (39, 68))
# ---- the mere, and the lane that goes into it
d.area('~', (-1, 30), (3, 31), (5, 34), (7, 37), (7, 43), (5, 47), (2, 50), (-1, 50))
# ---- streets
S = lambda w, *p: d.run('_', w, *p, off='~')
S(4, (42, 69), (42, 45), (43, 33), (43, 27)); S(3, (43.5, 24), (43.5, 16)); d.area('_', (35, 16), (52, 16), (54, 18), (51, 19), (37, 19))
S(3, (30, 26), (36, 25), (50, 25), (58, 27), (68, 25), (76, 24.5), (86, 24.5)); S(2, (69.5, 21), (69.5, 25)); S(2, (64, 24), (64, 26)); S(3, (60, 27), (58, 32), (60, 38), (72, 39)); S(2, (53, 35), (58, 33))
S(3, (15.5, 23), (15.5, 25)); S(2, (15, 25), (12, 27), (12, 38)); S(3, (-2, 38.5), (10, 38), (24, 38), (36, 39)); d.area('_', (36, 34), (47, 33), (48, 36), (48, 41), (45, 43), (38, 43), (35, 39)); S(2, (46, 40), (56, 40))
S(3, (41, 48), (32, 49), (20, 48), (11, 49)); S(2, (11, 38), (10, 43), (11, 49))
S(3, (43, 55), (50, 54), (55, 50), (59, 47.5), (66, 47.5), (71, 49.5), (78, 49.5)); S(2, (52, 48), (56, 48), (60, 48)); S(3, (67, 49), (68, 58)); S(2, (31, 57), (41, 56))
# ---- what grows: ash-grass in the corners, heather where the bees want it
G = lambda k, *p: d.area(k, *p, on='.')
G('b', (6, 6), (10, 6), (9, 12), (7, 15), (5, 14)); G('v', (19, 6), (24, 8), (25, 15), (21, 14)); G('b', (18, 17), (21, 16), (25, 18), (25, 20), (18, 20)); G('b', (50, 6), (56, 7), (57, 11), (52, 10)); G('b', (32, 6), (36, 6), (35, 12), (32, 13)); G('v', (52, 13), (57, 12), (57, 19), (53, 18)); G('b', (36, 2), (40, 2), (40, 8), (38, 8), (35, 6)); G('b', (47, 4), (50, 6), (50, 9), (47, 9))
G('b', (8, 25), (12, 24), (10, 29), (8, 29)); G('b', (18, 23), (25, 23), (25, 26), (18, 26)); G('v', (74, 13), (79, 13), (80, 21), (76, 21), (77, 17)); G('v', (72, 28), (84, 28), (80, 32), (80, 38), (75, 37), (72, 32)); G('b', (47, 28), (55, 29), (54, 33), (50, 34)); G('b', (55, 22), (62, 21), (62, 24), (56, 24)); G('b', (30, 23), (38, 23), (33, 25), (29, 25))
G('b', (3, 47), (8, 45), (9, 49), (4, 50)); G('b', (12, 51), (26, 51), (25, 55), (12, 55)); G('v', (28, 53), (37, 53), (39, 55), (34, 56)); G('b', (45, 47), (48, 49), (50, 53), (45, 54)); G('b', (47, 56), (60, 57), (58, 59), (47, 59)); G('v', (70, 51), (79, 51), (77, 56), (71, 57)); G('b', (55, 53.5), (65, 53.5), (66, 56), (55, 56)); G('b', (51, 47), (55, 47), (53, 50), (50, 50)); G('v', (61, 27), (72, 27), (71, 32), (61, 31)); G('b', (29, 42), (32, 41), (33, 45), (30, 45))
d.area('_', (14, 27), (27, 27), (27, 30), (14, 30)); d.area('=', (46, 46), (51, 46), (51, 49), (46, 49), on='.b')
COVER = d.text()
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
class Grave(Sketch):
    """the same, and h.step: squares of a building's own door that are solid in the kit (gl_tower's), with the thinnest open square there is, a corner of Vane Hall's eaves, laid over them so that you can walk in.  Goes when the kit's put right"""
    step = ()
    def brush(self, L, ts):
        super().brush(L, ts)
        for x, y in self.step: L[1, y, x] = L[2, y, x] or L[1, y, x]; L[2, y, x] = max(l[7][0] for l in K.STAMPS['ap_castle']['layers'])
h = Grave(84, 68, 60, rock('night'), "0-67| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night', 'x_pine_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk'), ('street', 'slate')], steps='night', shade='n', hedge='night', ground=G4)
# ---- one hill.  0 the wood under it, 3 the gate and Barrow Row, 6 the low side with the mere, 9 the high side, 10 Vane Hall, 13 the cathedral.  The lines part round the square and come together over Barrow Row
for i in range(3):
    edge(h, 3 - i, (0, 59 + i), (20, 60 + i), (33, 58 + i), (48, 59 + i), (59, 58 + i), (73, 57 + i), (79 + i, 54 + i))
    edge(h, 6 - i, (0, 53 + i), (11, 55 + i), (22 + i, 54 + i), (27 + i, 50 + i), (45 + i, 41 + i), (58 - i, 43 + i), (70 - i, 45 + i), (78 + i, 43 + i))
    edge(h, 9 - i, (0, 20 + i), (28 - i, 30 + i), (50 - i, 36 + i), (57 - i, 40 + i))
edge(h, 10, (0, 18), (6, 19), (25, -1))
mass(h, 9, 4, (28, -4), (61, -4), (61, 16), (59, 20), (55, 23), (33, 23), (30, 21), (28, 16))
h.settle(); h.wet &= h.ht == 6; h.wild &= np.isin(h.ht, (0, 3, 6, 9, 10, 13))
h.flight(14, 19, 3, 4, 'night'); h.flight(42, 19, 4, 4, 'night'); h.flight(41, 30, 4, 3, 'night'); h.flight(52, 36, 3, 3, 'night'); h.flight(40, 50, 4, 3, 'night'); h.flight(40, 58, 4, 3, 'night'); h.flight(64, 40, 3, 6, 'night')
h.planks(66, 55, 70, 59, 'pier')
# ---- houses
for n, x, y in (('ap_castle', 15, 15), ('gl_tower', 43, 15), ('tg15', 36, 15), ('tg13', 48, 15),       # Vane Hall; the cathedral, with its chapter house and its sacristy either side
                ('ap_pcred', 16, 36), ('gl_martblue', 14, 46), ('hg71', 65, 36),                        # the hospice: the biggest of the living's houses, and the only one with its lights on all night
                ('ap_brickv', 9, 35), ('hg68', 35, 35), ('tg13', 24, 46), ('tg15', 34, 47), ('dp88', 31, 56), ('tg13', 61, 23), ('hg68', 69, 20),        # the last house on Parish Row, bricked up; the founder; the candle house; the archives; the gatehouse; Mara's, with the slates off; the vestry
                ('tg8', 38, 55), ('tg8', 45, 55),                                                       # the two sextons at the gate
                ('tg8', 53, 46), ('tg8', 56, 46), ('tg8', 69, 46), ('tg8', 73, 47), ('tg8', 76, 47)): h.house(n, x, y)      # Barrow Row
h.put('monument', 59, 41)                                                                              # and the one who built it, in the middle, where he can see everybody's front door
h.step = [(43, 15)]
WAIVE = ((63, 37), (48, 44))                                                                           # plain ground: the hospice's wall stands on one, and the whole width of Aldous's wall on the other
DOORS = {(64, 23): (61, 23), (24, 46): (24, 46), (34, 47): (34, 47), (31, 56): (31, 56), (35, 35): (35, 35)}
h.knock = [(61, 23), (24, 46), (34, 47), (31, 56), (35, 35), (9, 35), (69, 20)]
P = K.P1; T = lambda n, *q: [h.tile(n, p) for p in q]
def over(name, x, y):
    """laid over whatever is there: on a rock face, or in the mere"""
    S_ = K.STAMPS[name]; h.raws += [(2, x + i, y + j, t) for j in range(S_['h']) for i in range(S_['w']) for t in [max(int(S_['layers'][z][j][i]) for z in range(3))] if t]
def grave(x, y, heart=False, lit=False):
    """a stone; its foot is at y.  lit: somebody has been today"""
    h.tile(673 if heart else 672, (x, y - 1)); h.tile(681 if heart else 680, (x, y))
    if lit: h.tile('mn_dt_cand', (x, y + 1))
FACE = set(h.roles()) | {(a + i, b + j) for a, b, w, n, _ in h.flights for i in range(w) for j in range(n)}
def pool(x, y): h.raws += [(2, x + i, y + j, t) for i, j, t in ((-1, 0, 17874), (1, 0, 17875), (-1, 1, 17881), (0, 1, 17882), (1, 1, 17883)) if (x + i, y + j) not in FACE]          # not on the rock, not on the steps
def lamp(x, y): h.put('gl_lamp', x, y - 1); pool(x, y)
# ---- Barrow Row: front doors in the hill, and every one of them kept
for x, y in ((53, 47), (56, 47), (69, 47), (73, 48), (76, 48)): h.raws.append((1, x, y, K.STAMPS['mn_mat']['layers'][1][0][0] or K.STAMPS['mn_mat']['layers'][2][0][0]))
T('mn_umbrella', (57, 47)); T('mn_fern', (54, 47), (68, 48), (71, 47), (77, 49)); T('mn_tea', (71, 51)); T('mn_dch_right', (70, 51)); T('mn_dch_left', (72, 51)); T('mn_orchid', (64, 47))
# ---- and the one that hasn't got one
h.raws += [(z, 46 + i, 44 + j, t) for j in (0, 1) for i, c in enumerate((0, 1, 2, 3, 4)) for z, t in ((1, 0), (2, max(l[j][c] for l in K.STAMPS['stt_wall_ruin']['layers'])))]; T('mn_dch_right', (50, 47))
# ---- the stones in front of it, in rows that follow the lane; M.V. has a place to herself
for q in ((55, 53, 0, 1), (57, 53), (59, 53, 1), (61, 53, 0, 1), (63, 53), (56, 57, 1), (58, 56), (60, 56, 0, 1), (62, 56), (64, 56, 1), (74, 53, 0, 1), (76, 53, 1), (78, 53), (73, 56), (75, 56, 1, 1), (77, 56)): grave(*q)
grave(65, 49); T(4940, (64, 49), (65, 50))
for n, x, y in (('x_pine_night', 53, 57), ('nt_pine_purp', 79, 51), ('nt_pine_purp', 71, 54), ('nt_pine_purp', 53, 51), ('x_pine_night', 62, 27), ('x_pine_night', 64, 28), ('x_tree_night', 66, 27), ('x_pine_night', 69, 28), ('x_pine_night', 60, 30), ('x_pine_night', 70, 30), ('x_pine_night', 21, 30), ('x_tree_night', 21, 33), ('x_pine_night', 24, 31), ('x_pine_night', 37, 28), ('x_pine_night', 29, 28), ('x_pine_night', 48, 27), ('x_pine_night', 16, 52), ('x_tree_night', 20, 52), ('x_pine_night', 24, 51)): h.tree(n, x, y)
# ---- behind the houses, where anybody else would have a kitchen garden, and between the rows there are beans
for q in ((18, 42, 0, 1), (20, 42), (18, 44, 1), (21, 44), (28, 42), (30, 42, 1, 1), (29, 45, 0, 1), (21, 25, 0), (23, 25, 1), (25, 25)): grave(*q)
T('mn_trough_l', (19, 45)); T('mn_trough_r', (20, 45)); T(674, (22, 45), (17, 45), (28, 46)); T(4939, (19, 42), (30, 44)); T(4941, (21, 42), (29, 42), (30, 46))
# ---- the gravedigger's end
for q in ((3, 51), (8, 53, 0, 1)): grave(*q)
T('cv_mud1', (5, 52), (5, 53), (7, 52), (7, 53)); T('mn_leaves0', (6, 53))
# ---- the lane that goes into the mere, the row that stood along it, and the lamps
for n, x, y, rows in (('tg13', 0, 33, 3), ('tg13', 1, 44, 2)):
    S_ = K.STAMPS[n]; h.raws += [(2, x + i, y + j, t) for j in range(rows) for i in range(S_['w']) for t in [max(int(S_['layers'][z][j][i]) for z in range(3))] if t]
for x, y in ((8, 37), (8, 41)): h.put('gl_lamp', x, y - 1); pool(x, y)
for x, y in ((5, 37), (5, 41), (1, 37), (1, 41)): h.put('gl_lamp', x, y - 1); h.raws += [(2, x + i, y + 1 + j, K.STAMPS['pf_glow']['layers'][2][j][i]) for i in (0, 1) for j in (0, 1)]
# ---- the bell-founder's yard
for n, x, y in (('vb_rack', 25, 33), ('hb_boxes', 30, 35), ('hb_barrel2', 29, 33), ('fw_wood', 23, 36), ('pf_signpost', 32, 34)): h.put(n, x, y)
# ---- the chandlers: wax from the bees, tapers on the rack
for n, x, y in (('gw_rack', 72, 15), ('gw_rack', 75, 15), ('gw_rack', 73, 18), ('pf_hayrick', 77, 19), ('pf_hayrick', 79, 27), ('pf_hayrick', 76, 28), ('hb_crates4', 72, 22), ('hb_barrel', 72, 17)): h.put(n, x, y)
T('pf_p_vat_y', (76, 18), (76, 20)); T('mn_wax', (74, 20), (75, 17), (73, 21), (71, 22))
# ---- Vane Hall: the removers came for the furniture, and stopped halfway
for n, x, y in (('mn_sheet_piano', 20, 13), ('mn_sheet_sofa', 21, 16), ('mn_clock', 23, 12), ('mn_sheet_tall', 20, 10), ('x_dead_char', 7, 11), ('x_dead_char', 22, 7), ('cv_lamp_off', 13, 16), ('cv_lamp_off', 17, 16), ('cv_lamp_off', 13, 23), ('cv_lamp_off', 17, 23)): h.put(n, x, y)
T('mn_trunk', (22, 14), (9, 17)); T('mn_rocking', (8, 14)); T('mn_leaves0', (12, 17), (18, 18)); T('mn_leaves1', (15, 18), (11, 16), (19, 24))
# ---- the cathedral
for q in ((31, 10), (31, 12, 1), (32, 14, 0, 1), (53, 15), (55, 16, 1, 1)): grave(*q)
T(4941, (32, 12)); T(4939, (54, 15))
for n, x, y in (('mn_candelabra', 40, 16), ('mn_candelabra', 45, 16), ('pf_signpost', 40, 24), ('pf_signpost', 17, 24), ('pf_signpost', 60, 36), ('pf_signpost', 40, 61), ('pf_signpost', 77, 21), ('pf_roadstone', 38, 40), ('vb_bell', 54, 28), ('pf_stonebench', 31, 28), ('pf_stonebench', 34, 28), ('pf_well', 36, 36), ('mn_statue', 37, 17), ('mn_statue', 50, 17), ('pf_stonebench', 38, 18), ('pf_stonebench', 48, 18)): h.put(n, x, y)
for n, x, y in (('nt_pine_purp', 51, 5), ('nt_pine_purp', 54, 7), ('nt_pine_purp', 33, 6), ('nt_pine_purp', 55, 11)): h.tree(n, x, y)
# ---- the hospice: sheets out
for n, x, y in (('cv_post', 70, 33), ('lm_washline', 71, 33), ('cv_post', 74, 33), ('cv_post', 72, 36), ('lm_washline', 73, 36), ('cv_post', 76, 36), ('mn_bench', 69, 37), ('hb_barrel2', 61, 34)): h.put(n, x, y)
T('mn_fern', (62, 37), (68, 37)); h.put('mn_deadplant', 9, 35, base=37); h.put('mn_fern', 69, 20, base=22)          # on the two doorsteps that are only for reading
# ---- the gate, and the skiff
for n, x, y in (('lm_mast', 71, 53), ('hb_boxes', 66, 57), ('hb_barrel', 66, 54)): h.put(n, x, y)
over('lm_airship', 72, 60)
for x, y in ((40, 29), (45, 29), (40, 33), (46, 33), (26, 39), (39, 47), (16, 50), (39, 61), (44, 61), (51, 27), (74, 27), (80, 22), (51, 35), (55, 35)): lamp(x, y)
# ---- who's here.  The ones who belong to somebody mostly belong to somebody dead
L = h.life
L('HOUNDSTONE', 18, 17, 'sleeps', why='the Vanes\' dog. Nobody told it either')
L('PHANTUMP', 21, 9, 'bolts', face='down', why='hide and seek, and it has been hiding since AF 290')
L('COFAGRIGUS', 8, 8, 'stands', why='the undertaker\'s best one. He has stopped trying to sell it')
L('TREVENANT', 53, 9, 'stands', face='right', why='has stood with the yews so long that it is on the sexton\'s plan')
L('HATENNA', 55, 13, 'stands', face='right', why='won\'t come nearer the cathedral than this: it is very loud in there, if you\'re a Hatenna')
L('CHIMECHO', 50, 7, 'flies', [(43, 5), (36, 7), (43, 10)], face='left', why='round the roof, answering the bell')
L('CHINGLING', 56, 31, 'stands', face='up', why='under the big one, waiting to be the right size')
L('MAGCARGO', 77, 18, 'stands', face='left', why='sits by the vats and keeps the tallow soft')
B_ = 'wax for the vestry, from the heather and back'
L('COMBEE', 79, 23, 'flies', [(77, 27), (74, 31), (79, 32), (80, 26)], why=B_); L('COMBEE', 79, 29, 'flies', [(75, 33), (78, 24), (77, 17)], face='left', why=B_); L('COMBEE', 74, 29, 'flies', [(78, 30), (79, 21)], face='right', why=B_)
L('VESPIQUEN', 78, 31, 'stands', face='left', why='whose heather it is')
L('MIMIKYU', 70, 38, 'stands', face='up', why='looking in at the hospice window. There is a rag doll on the end bed')
L('CHANSEY', 74, 38, 'walks', [(71, 36)], face='up', why='on the wards at night; does the sheets by day')
E_ = 'the only two in the square who look straight at them'
L('ESPURR', 42, 37, 'stands', face='right', why=E_); L('ESPURR', 42, 38, 'stands', face='right', why=E_)
Z_ = 'put out to cool with the rest of the batch. Nobody cast it'
L('BRONZOR', 26, 36, 'stands', why=Z_); L('BRONZOR', 27, 36, 'stands', why=Z_); L('BRONZOR', 28, 36, 'stands', why=Z_)
L('PURRLOIN', 28, 47, 'sleeps', face='left', why='under the big window, where the tapers keep the stones warm')
L('PUMPKABOO', 22, 46, 'stands', why='one more than they planted'); L('ROSELIA', 28, 41, 'stands', face='down', why='does the flowers for the whole row; nobody has ever caught it at it')
L('KLEFKI', 36, 48, 'stands', face='left', why='has the sexton\'s key. The sexton thinks he lost it')
L('GOLETT', 9, 52, 'stands', face='right', why='dug the first one here, and nobody has told it to stop')
L('LAMPENT', 5, 35, 'flies', [(1, 35), (1, 39), (5, 39)], face='left', why='lights them every night. It was the lamplighter\'s, and so was the end house')
L('FRILLISH', 4, 39, 'swims', [(1, 39)], face='right', why='comes up the lane as far as it goes, and goes home again')
L('YAMASK', 52, 48, 'stands', face='up', why='outside its own front door, trying to think whether it knocked')
L('GREAVARD', 49, 48, 'sleeps', face='left', why='Aldous\'s. It has shown him where the door was several times')
L('SINISTEA', 71, 50, 'stands', why='is the tea')
L('CUBONE', 76, 54, 'stands', face='up', why='comes to see its mother'); L('MAROWAK', 76, 55, 'stands', face='up', why='that\'s her. It has never turned round')
D_ = 'wants to go too'
L('DRIFLOON', 70, 53, 'flies', [(73, 57), (70, 61)], why=D_); L('DRIFLOON', 67, 61, 'flies', [(72, 58), (75, 55)], face='right', why=D_)
L('DUSKNOIR', 45, 63, 'stands', face='left', why='counts them in at the gate. It has never been asked to count anybody out')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
