"""Lower Crownhaven (480), the capital, the lower half of it.
What it is: a city packed wall to wall on a hill, with one long crooked strip of pink trees down through the middle of it that nobody will build on.  There are forty trees.  Nobody tells you why.
The big thing: that strip.  It's where the glass came down, ten years ago: out of the upper wall with the water, down over every step of the city, under the great square and out by the river gate.  They cleared it, and planted
one tree for each of them, and they're the only trees in the lower city.  The square's been relaid where it went through.
The way up crosses it.  A Sovereign walks in at the south gate and has to go round three corners to get to the stair: you're never shown the top from the bottom.
Districts, top to bottom: the ministries, in one pale stone, backed up against the palace's cliff; the civil servants' terrace behind them; Choir, Center and Arcade; the great square; the people who dress and feed a Festival; the
strangers' street, inns and envoys; the carters by the gate; and in the corner, under the wall where the water goes out, the ones who do everybody's washing.
Heights: 0 the gate and the strangers' street, 2 the lane, 4 the square, 7 the ministries, 11 the foot of the upper wall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
class Town(Sketch):
    """h.knock: doors you knock at, drawn and shut (Fern's line).  And the paving goes on under whatever stands on it, instead of turf"""
    def late(self, L):
        for ch, t in (('_', 'street_pale'), ('=', 'street_warm')):
            a = themes.TINT[t][0]
            for y, x in np.argwhere((self.c == ch) & ~self.wet):
                if L[1, y, x] == a or L[1, y, x] >= a + 48 and L[1, y, x] < a + 51: L[1, y, x], L[0, y, x] = 0, L[1, y, x]
                elif L[0, y, x] < 28400: L[0, y, x] = a
        super().late(L)
    def brush(self, L, ts):
        super().brush(L, ts)
        for x, y in getattr(self, 'knock', ()): L[1, y, x] = L[2, y, x] or L[1, y, x]; L[2, y, x] = 505
d = Canvas(92, 76, '=')
# ---- the strip
d.area('.', (54, 7), (67, 7), (68, 14), (66, 19), (64, 21), (64, 30), (62, 34), (53, 34), (53, 23), (55, 20), (54, 15)); d.area('.', (58, 33), (61, 33), (60, 37), (58, 36)); d.area('.', (31, 46), (46, 46), (46, 48), (31, 48))
d.area('.', (28, 50), (37, 50), (39, 53), (38, 57), (34, 61), (32, 65), (32, 69), (20, 70), (18, 66), (19, 61), (27, 58), (27, 53))
W = dict(off='~')
# ---- the water in it
d.run('~', 3, (60.5, 3), (60.5, 23)); d.area('~', (58, 9), (63, 9), (64, 11), (62, 13), (58, 13), (57, 11)); d.run('~', 3, (60.5, 22), (58.5, 23.5), (57.5, 25), (57.5, 33)); d.area('.', (59, 24), (64, 24), (64, 28), (59, 28)); d.run('~', 3, (34.5, 49), (34.5, 54), (31.5, 57), (30, 60), (27.5, 63)); d.area('~', (23, 62), (28, 61), (30, 63), (29, 66), (25, 67), (22, 66), (21, 64)); d.area('.', (24, 63), (27, 63), (27, 65), (24, 65))
# ---- the Sovereign's way: the gate, the corner, the steps, the square, up behind the Arcade, the steps, the stair
d.area('_', (40, 62), (52, 62), (54, 65), (54, 69), (48, 71), (48, 76), (43, 76), (43, 71), (38, 69), (38, 65)); d.run('_', 5, (46, 63), (47, 59), (52, 55), (52, 45)); d.area('_', (32, 35), (43, 34), (59, 34), (59, 44), (31, 44), (31, 38)); d.run('_', 5, (36, 35), (36, 15)); d.area('_', (41, 8), (50, 8), (50, 14), (41, 14)); d.area('_', (43, -1), (49, -1), (49, 8), (43, 8))
# ---- the three ways across, none of them level
d.run('_', 3, (22, 15), (30, 15), (38, 16.5), (64, 16.5), (78, 17), (95, 16.5), **W); d.run('_', 4, (-3, 38), (10, 37), (24, 37), (34, 37)); d.run('_', 4, (57, 38), (66, 37), (82, 37), (90, 38), (95, 38))
d.run('_', 3, (-3, 59.5), (12, 59), (22, 60), (34, 59.5), (47, 59.5)); d.run('_', 3, (50, 59.5), (58, 58.5), (70, 58.5), (80, 60), (91, 60)); d.run('_', 3, (18.5, 12), (18.5, 16))
# ---- the corner under the wall, that nobody paved
d.area('+', (-1, 69), (20, 69), (24, 70), (38, 70), (38, 72), (-1, 72))
# ---- box, clipped square, in front of the ministries: two beds and a hedge, and what's behind the hedge
for y, x0, x1 in ((14, 0, 3), (15, 0, 2), (15, 4, 7), (17, 4, 7), (15, 9, 12), (17, 9, 12), (16, 4, 4), (16, 7, 7), (16, 9, 9), (16, 12, 12), (18, 13, 18), (13, 25, 26), (13, 31, 32), (14, 77, 78), (18, 80, 85), (18, 39, 42)):
    for x in range(x0, x1 + 1):
        if d.g[y, x] in '=.': d.g[y, x] = 'h'
COVER = d.text()
h = Town(92, 76, 53, rock('chalk'), "0-75| 0", COVER, {}, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
# ---- the hill, in steps: every terrace wall goes in and out with the houses that lean on it
for i in range(4): edge(h, 11 - i, (0, 4 + i))
for i in range(3): edge(h, 7 - i, (0, 18 + i), (11 - i, 19 + i), (22 - i, 20 + i), (33 + i, 19 + i), (39 + i, 18 + i), (55 - i, 19 + i), (64 - i, 20 + i), (80 + i, 19 + i))
for i in range(2): edge(h, 4 - i, (0, 40 + i), (20 - i, 41 + i), (31 - i, 44 + i), (59 + i, 40 + i), (68 - i, 41 + i), (75 + i, 40 + i)); edge(h, 2 - i, (0, 49 + i), (21 - i, 50 + i), (28 + i, 49 + i), (55 + i, 48 + i), (64 - i, 49 + i), (72 - i, 50 + i), (83 + i, 49 + i))
h.ridges = True; h.settle(); h.wet &= h.c == '~'
for x, y, w, n in ((43, 4, 6, 4), (34, 19, 5, 3), (77, 20, 2, 3), (62, 19, 2, 3), (50, 44, 5, 2), (50, 49, 5, 2), (18, 40, 2, 2), (66, 40, 2, 2), (82, 50, 2, 2)): h.flight(x, y, w, n, 'chalk')
P1, PALE, WARM = K.P1, themes.TINT['street_pale'][0], themes.TINT['street_warm'][0]
def deck(t, x0, x1, y0, y1):
    m = np.zeros((h.H, h.W), bool); m[y0:y1 + 1, x0 - 1:x1 + 2] = True; s = shapes(m)
    h.clear(x0, y0, x1, y1); h.raws += [(z, x, y, int(t + s[y, x]) if z == 0 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
deck(PALE, 59, 61, 15, 17); deck(PALE, 28, 32, 58, 60); h.planks(56, 25, 58, 26, 'pier')
h.raws += [(0, x, y, PALE) for (x, y), k in h.roles().items() if h.c[y, x] != '.' and not h.wet[y, x]]                                                            # paving, not turf, behind the terrace walls
# ---- the two walls, a course at a time, the way they look from the road outside
def course(x0, x1, y, *rows):
    for j, n in enumerate(rows):
        for x in range(x0, x1 + 1): t = n + ('m' if '_N' in n or x0 < x < x1 else 'w' if x == x0 else 'e'); h.raws += [(0, x, y + j, PALE), (1, x, y + j, P1(t)), (2, x, y + j, 0)]
course(0, 37, 0, 'lmw_lip', 'lmw_face', 'lmw_face', 'lmw_base'); course(54, 91, 0, 'lmw_lip', 'lmw_face', 'lmw_face', 'lmw_base')
for x in (38, 49): course(x, x + 4, 0, 'lmw_face', 'lmw_face', 'lmw_face', 'lmw_base'); h.raws += [(1, x + 2, 1, P1('lmw_facem1'))]
course(0, 37, 72, 'lmw_lip', 'lmw_face', 'lmw_face', 'lmw_face'); course(54, 91, 72, 'lmw_lip', 'lmw_face', 'lmw_face', 'lmw_face')
for x in (38, 49): course(x, x + 4, 70, 'lmw_N', 'lmw_lip', 'lmw_face', 'lmw_face', 'lmw_face', 'lmw_face'); h.raws += [(1, x + 2, 73, P1('lmw_facem1'))]
def hang(y, *xs):
    for k, x in enumerate(xs): S = K.STAMPS['lm_banner' if k % 2 else 'lm_banner_w']['layers']; h.raws += [(2, x, y + j, int(max(S[z][j][0] for z in range(3)))) for j in (0, 1)]
hang(1, 3, 9, 15, 21, 27, 33, 57, 63, 69, 75, 81, 87); hang(73, 3, 9, 15, 24, 30, 36, 55, 61, 67, 73, 79, 85)
# ---- the houses, a street at a time: (which, its left side, the row its door's on)
DOORS = []
def street(*who):
    for n, x, y in who: a, b = K.STAMPS[n]['door']; h.put(n, x, y - b); DOORS.append((x + a, y))
def known(*who):
    for n, x, y in who: h.house(n, x, y); DOORS.append((x, y))
known(('lb_council', 18, 11), ('lb_t8a', 29, 12), ('lb_t9a', 72, 15), ('lb_lab', 12, 33), ('lb_t8b', 14, 45), ('lb_arcade', 46, 31), ('lb_t10a', 69, 33), ('lb_gate', 79, 33), ('th_ad', 77, 45), ('sp_inn', 12, 56), ('th_af', 18, 56), ('lb_t5a', 74, 56), ('th_ao', 80, 57)); h.house('lb_pc', 23, 33)
street(('th_g', -1, 13), ('th_ac', 5, 13), ('lb_t7a', 34, 14), ('lb_t4b', 50, 13), ('th_al', 80, 14), ('th_p', 86, 14))
street(('lb_t5b', 0, 23), ('lb_t6a', 5, 23), ('lb_t4a', 11, 24), ('lb_t7b', 15, 24), ('th_d', 22, 25), ('th_s', 26, 25), ('th_u', 29, 25), ('lb_t6c', 39, 23), ('th_q', 45, 23), ('sp_pots', 49, 23), ('lb_cycle', 64, 24), ('lb_t6b', 70, 25), ('lb_t5b', 80, 24), ('sp_salt', 85, 24), ('lb_t4a', 89, 24))
street(('th_aj', 0, 34), ('th_r', 3, 33), ('th_k', 30, 33))
street(('th_m', 0, 45), ('th_v', 5, 45), ('th_ae', 20, 46), ('sp_masks', 25, 46), ('sp_cafe', 61, 45), ('sp_berry', 68, 46), ('th_c', 80, 45), ('th_ap', 85, 46), ('th_d', 90, 46))
street(('sp_bake', 0, 56), ('th_j', 4, 56), ('sp_chand', 21, 57), ('sp_tav', 39, 56), ('sp_cost', 55, 55), ('sp_cloth', 59, 55), ('sp_fish', 64, 56), ('th_f', 68, 56), ('th_x', 85, 57))
street(('lb_l3a', 0, 67), ('lb_l4a', 3, 68), ('th_a', 7, 68), ('wh_c', 11, 68), ('th_w', 33, 68), ('wh_b', 55, 68), ('th_y', 62, 67), ('lb_t8a', 69, 68), ('wh_i', 77, 69), ('th_k', 83, 68), ('th_j', 87, 69))
h.knock = [q for q in DOORS if 0 <= q[0] < 92]
# ---- the square.  Two suns were laid in it.  A line of newer stone goes in at one corner and out at the other, over one of them
SUN = K.STAMPS['lm_sun']['layers']; band = Canvas(92, 76, '.').area('#', (55, 34), (59, 34), (59, 36), (55, 39), (48, 43), (45, 44), (38, 44), (42, 42), (49, 38), (54, 35)) & (h.c == '_') & (h.ht == 4)
h.road(('street', 'slate'), band)
h.raws += [(0, X + i, 38 + j, int(max(SUN[z][j][i] for z in range(3)))) for X in (36, 51) for j in range(5) for i in range(5) if not band[38 + j, X + i]] + [(1, X + i, 38 + j, 0) for X in (36, 51) for j in range(5) for i in range(5) if not band[38 + j, X + i]]
def put(*t):
    for n, x, y in t: h.put(n, x, y)
put(('lm_fountain', 43, 34)); h.tile('lm_grate', (56, 33), (57, 33), (58, 33))
# ---- forty.  Six by the pool, eight down to the square, four in the square itself, five under its wall, six where it falls again, eight round the basin and one in it; one by the gate and one by the Choir's step
TREES = [(54, 9), (55, 12), (54, 15), (64, 9), (65, 12), (63, 14),   (53, 22), (53, 25), (53, 28), (53, 31), (61, 24), (61, 27), (61, 30), (60, 32),   (58, 35), (53, 34), (50, 36), (45, 41),   (31, 46), (34, 46), (37, 46), (40, 46), (43, 46),
         (28, 51), (31, 52), (36, 51), (37, 54), (27, 54), (34, 56),   (19, 62), (18, 65), (20, 68), (24, 68), (28, 67), (30, 64), (23, 60), (30, 61), (24, 63),   (50, 65),   (9, 34)]
assert len(TREES) == 40
for x, y in TREES: h.tree('nt_tree_pink', x, y)
h.tile(5639, (56, 14), (55, 24), (55, 30), (62, 28), (33, 53), (30, 54), (36, 57), (29, 66), (21, 67), (26, 68)); h.tile(4941, (57, 14), (62, 25), (55, 27), (62, 31), (29, 53), (38, 53), (31, 66), (22, 68)); h.tile('cr_clear_c', (58, 11), (62, 10), (32, 56), (22, 64))
RED_, BLUE_, WHITE_, GOLD_ = 4933, 4939, 4941, 5638
# ---- signs
put(('pf_pcsign', 29, 31), ('pf_signpost', 41, 63), ('pf_signpost', 39, 36), ('pf_signpost', 41, 14), ('pf_signpost', 82, 35), ('pf_signpost', 8, 35))
# ---- the foot of the stair
h.raws += [(0, 43 + i, 9 + j, int(max(SUN[z][j][i] for z in range(3)))) for j in range(5) for i in range(5)] + [(1, 43 + i, 9 + j, 0) for j in range(5) for i in range(5)]
h.raws += [(0, 43 + i, 57 + j, int(max(SUN[z][j][i] for z in range(3)))) for j in range(5) for i in range(5)] + [(1, 43 + i, 57 + j, 0) for j in range(5) for i in range(5)]        # and one where the two roads cross, that everybody coming in stops on
put(('lm_statue', 41, 9), ('lm_statue', 48, 9), ('lm_bannerlamp', 42, 4), ('lm_bannerlamp_w', 49, 4))
# ---- the ministries.  Everybody who comes to the Chancery is asked to wait, so there are seats, a clock, and something to look at
h.tile(WHITE_, (5, 16), (6, 16)); h.tile(BLUE_, (10, 16), (11, 16)); put(('lm_clock', 23, 11), ('lm_news', 21, 12), ('lm_bench', 12, 13), ('lm_bench', 14, 14), ('lm_topiary', 11, 11), ('lm_topiary', 24, 13), ('lm_topiary', 33, 12))
# ---- the Spire, a good way behind the Annex and higher every week; the stone for it; the crane
SP = K.STAMPS['lb_spire']['layers']; K.STAMPS['ch_tower'] = dict(w=6, h=9, layers=[[r[5:11] for r in L[:9]] for L in SP]); h.put('ch_tower', 69, 0, base=1)
put(('hb_crane', 77, 9), ('hb_crates4', 64, 18), ('lm_bannerlamp', 67, 13), ('lm_bannerlamp_w', 85, 12), ('lm_bannerlamp', 91, 12))
# ---- the terrace behind: back doors, ash cans, somebody's bicycle bell; nothing a minister would look at
put(('hb_barrels', 10, 23), ('hb_barrel2', 21, 24), ('hb_boxes', 32, 25), ('hb_washline', 1, 26), ('hb_cask', 17, 28), ('hb_barrel2', 16, 27), ('gl_lamp', 8, 26), ('gl_lamp', 28, 27), ('hb_boxes2', 77, 25), ('hb_washline', 86, 25), ('gl_lamp', 75, 25), ('gl_lamp', 40, 25)); h.tile('hb_keg', (44, 23))
# ---- the Choir's step, the Center, the Arcade
put(('lm_planter', 13, 34), ('lm_bench', 19, 34), ('lm_bench', 26, 34), ('gl_lamp', 17, 33), ('gl_lamp', 28, 33), ('lm_planter3', 41, 32), ('lm_planter3', 48, 32), ('lm_topiary', 44, 31), ('lm_topiary', 47, 31)); h.tile('pf_lstring0', (41, 31), (50, 31)); h.tile('pf_lstring2', (42, 31), (49, 31))
# ---- the square
put(('pf_stall0', 33, 41), ('pf_stall3', 56, 41), ('lm_bannerlamp', 33, 35), ('lm_bannerlamp_w', 42, 34), ('lm_bannerlamp', 49, 33), ('lm_bannerlamp_w', 58, 38), ('lm_bench', 48, 43), ('lm_bench', 41, 38), ('lm_news', 34, 38)); h.tile('hb_keg', (59, 42))
# ---- the law: the Hall with the proclamation outside it, the barracks, the yard they drill in
put(('lm_news', 72, 33), ('lm_topiary', 66, 33), ('wr_rack', 76, 33), ('wr_rack', 81, 33), ('lm_planter', 64, 34), ('pf_hayrick', 88, 29), ('pf_hayrick', 88, 32), ('wr_picket', 85, 28)); h.rail(83, 27, 91, 34, gaps=((83, 31), (83, 32)))
put(('gl_lamp', 62, 36), ('gl_lamp', 74, 35), ('gl_lamp', 87, 35), ('gl_lamp', 5, 35), ('gl_lamp', 26, 35), ('lm_planter3', 67, 38), ('lm_planter3', 82, 38))
# ---- the lane where the Festival's being made: banners off the line, masks, boots, dancing
put(('pf_wagon', 0, 46), ('hb_crates4', 0, 48), ('hb_rugline2', 10, 47), ('hb_dyeline', 22, 48), ('hb_rugline', 26, 48), ('hb_barrel2', 9, 44), ('hb_cask', 18, 47), ('lm_bench', 46, 46), ('gl_lamp', 49, 46), ('gl_lamp', 19, 44), ('gl_lamp', 57, 45))
put(('hb_tables', 59, 46), ('hb_boxes', 66, 46), ('sh_crates', 74, 43), ('hb_boxes2', 75, 46), ('lm_monitors', 78, 47), ('wr_supply', 90, 47), ('hb_barrel2', 89, 47), ('gl_lamp', 84, 44), ('hb_barrels', 67, 44))
# ---- the strangers' street
put(('hb_barrel2', 16, 55), ('gl_lamp', 20, 53), ('lm_bench', 5, 57), ('hb_tables', 44, 54), ('hb_barrel2', 44, 52), ('gl_lamp', 38, 57), ('gl_lamp', 54, 56), ('hb_crates4', 63, 57), ('lm_news', 72, 56), ('pf_lantern', 82, 55), ('pf_wagon', 89, 59), ('hb_barrel2', 91, 57), ('hb_crates4', 88, 61), ('gl_lamp', 77, 56)); h.tile('hb_keg', (54, 54))
# ---- the gate: where you're looked at, where the horse is watered, where the cart's gone through
put(('mn_fountain', 39, 66), ('pf_stall2', 38, 61), ('pf_wagon', 56, 69), ('lm_bannerlamp', 43, 66), ('lm_bannerlamp_w', 48, 66), ('hb_barrel2', 54, 61))
put(('pf_hayrick', 76, 70), ('pf_hayrick', 82, 70), ('wr_supply', 63, 70), ('hb_barrels', 72, 69), ('gl_lamp', 68, 67), ('hb_barrel2', 90, 70), ('pf_wagon', 87, 70), ('sh_crates', 91, 69))
# ---- under the wall, where the water goes out
put(('hb_washline', 1, 70), ('hb_washline', 7, 70), ('hb_washline', 14, 70), ('hb_barrel2', 17, 67), ('hb_barrel2', 21, 62), ('hb_cask', 5, 69), ('fw_wood', 10, 69), ('hb_barrel2', 0, 68), ('cv_tools', 32, 70), ('pf_logbench', 27, 70))
h.put('pf_p_laundry', 0, 64, base=90); h.put('pf_p_laundry', 4, 66, base=90)
# ---- who's here
L = h.life
L('SLOWPOKE', 17, 13, 'stands', face='up', why='is first in the queue at the Chancery; it was sent to keep somebody\'s place, in the spring'); L('TORKOAL', 17, 14, 'stands', face='up', why='is second'); L('SHUCKLE', 17, 15, 'stands', face='up', why='is third, and brought something to drink')
L('ESCAVALIER', 43, 8, 'stands', face='down', why='one side of the foot of the stair'); L('ESCAVALIER', 48, 8, 'stands', face='down', why='the other side')
L('GURDURR', 65, 16, 'walks', path=((76, 16),), face='right', why='carries stone along to the crane, one block at a time'); L('CONKELDURR', 78, 15, 'stands', face='left', why='minds the crane and shouts')
L('SALAMENCE', 84, 5, 'flies', path=((64, 3), (40, 4), (12, 3), (30, 6), (60, 5)), face='left', why='one of Ashkaar\'s, going round and round the rim till somebody blows a horn')
L('GOLDEEN', 59, 11, 'swims', path=((62, 11), (60, 13)), face='right', why='was put in the pool afterwards, so there would be something alive in it')
L('HERDIER', 57, 16, 'stands', face='left', why='sits by the same tree every day'); L('AUDINO', 60, 28, 'stands', face='right', why='sits by the same tree every day, with its ear against it'); L('LINOONE', 36, 48, 'sleeps', why='sleeps under the same tree every day')
L('GROWLITHE', 51, 67, 'stands', face='up', why='sits by the one at the gate, that is on its own; whoever that was had nearly got out'); L('CHIMECHO', 12, 32, 'flies', path=((9, 32), (8, 36), (13, 36)), face='left', why='hangs in the tree at the Choir\'s step, and rings when they come in on time')
L('CHATOT', 13, 36, 'stands', face='down', why='sings the top line'); L('JIGGLYPUFF', 15, 36, 'stands', face='down', why='sings the middle, and nobody is to listen too long'); L('LOUDRED', 17, 36, 'stands', face='down', why='has been asked to mouth the words'); L('KRICKETUNE', 15, 38, 'stands', face='up', why='conducts')
L('MEOWTH', 11, 26, 'stands', face='up', why='goes through the bins behind the ministries; they throw away good paper'); L('BLISSEY', 21, 35, 'stands', face='down', why='stands outside the Center and looks people over as they go by')
L('MUDSDALE', 30, 38, 'walks', path=((21, 38),), face='left', why='brings flour from the Market Ring up to the tart stall, and goes back for more')
for x, y, f in ((35, 36, 'right'), (37, 35, 'down'), (36, 37, 'left'), (38, 37, 'up')): L('PIDOVE', x, y, 'bolts', face=f, why='has the crumbs from the tart stall, till you walk through')
L('LEAVANNY', 36, 42, 'stands', face='left', why='cuts the ribbon for the weaver, eighteen colours, and never wastes any'); L('SWIRLIX', 55, 41, 'stands', face='right', why='is minding the tarts, and there are fewer than there were')
L('SMEARGLE', 53, 43, 'stands', face='up', why='chalks in the missing half of the sun every morning; it is always gone by night')
L('FALINKS', 85, 31, 'walks', path=((90, 31),), face='right', why='drills'); L('PAWNIARD', 87, 30, 'stands', face='right', why='is winning, against hay'); L('ARCANINE', 80, 35, 'sleeps', face='left', why='lies across the barracks\' front step; it is older than the captain')
L('CHARMELEON', 4, 46, 'stands', face='up', why='blows for the smith'); L('SPINDA', 22, 47, 'stands', face='left', why='is learning the dance for the opening, and it is not going well'); L('LUDICOLO', 20, 47, 'stands', face='right', why='is teaching it'); L('MIMEJR', 27, 47, 'stands', face='up', why='makes faces at the masks in the window, and waits for one to do it back')
L('PORYGON', 80, 47, 'stands', face='left', why='checks the professor\'s charts, and has found a mistake'); L('GREEDENT', 71, 47, 'stands', face='up', why='is choosing')
L('GLAMEOW', 67, 57, 'stands', face='right', why='has one end of a fish head'); L('PURRLOIN', 68, 57, 'stands', face='left', why='has the other end'); L('PELIPPER', 67, 59, 'stands', face='up', why='will have it in a minute')
L('ABOMASNOW', 65, 60, 'stands', face='right', why='came with the Isenmar pilgrims; it is the Peace of Plates, so it is only looking'); L('DRUDDIGON', 69, 60, 'stands', face='left', why='came with the Outrider; it is only looking back')
L('RAPIDASH', 41, 67, 'stands', face='left', why='has a drink before the hill'); L('TAUROS', 59, 70, 'stands', face='left', why='brought the wagon in, and has turned round to see what it was pulling'); L('LUCARIO', 43, 70, 'stands', face='right', why='stands in the gate with its eyes shut and knows everybody who comes in')
L('POLIWHIRL', 18, 69, 'stands', face='up', why='does the city\'s sheets in what comes down from the palace'); L('POLIWAG', 29, 62, 'swims', path=((27, 62), (28, 63)), why='gets in the way'); L('KANGASKHAN', 11, 70, 'stands', face='right', why='takes the baskets round, with somebody riding in the front')
if __name__ == '__main__': h.paint(); print(len(TREES), len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
