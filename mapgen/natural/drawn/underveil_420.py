"""Underveil, the Lantern Tiers (420).
1. What it is: a city at the bottom of a crack.  The roof split once, all the way across, and what comes down through it is the light Lumen isn't using.  Where that falls there's grass, and washing, and the only
   tree they've got; everywhere else they've lanterns.
2. The one big thing: the stripe of light, from the top right corner to the bottom left.  It goes over the cliffs, the streets and the water as if they weren't there, and it doesn't move.
3. Who lives here: in the light, everything that eats it, and what fell down the crack and stayed; in the dark, everything that is a lamp or doesn't need one; at the stair, whoever can carry a sandbag.
4. Small places: the allotments on the ledge, one bed to a family; the tree in the market; the lane of washing by the lake; the forty-one lamps on the water, one for each name, going out by the Throat;
   the barricade, made of whatever was in the street; Aurelia's old towers, up to their windows in the harbour.
There isn't one lantern in the light, and nothing green outside it.
5. What it's built of, and by whom: three cities, one on top of another.  At the top, Aurelia: white stone, the last storeys of a drowned town that still stand out of the rock, the stepped spires of the Citadel,
   the cathedral with no roof and the water in the nave.  Nobody alive could build it and nobody's tried.  In the middle, whatever could be carried down the stair: the company's black boxes, tin lean-tos, a
   row of them along the top of Aurelia's own viaduct with the Moon Market going in underneath.  At the bottom, whatever floats or keeps the rain off a boat.
6. Its own building: the Drowned Cathedral.  You look down into it.  There are lilies where the pews were.
Heights: 9 the two gates, 8 the first tier, 6 the allotments, 4 the second tier, 0 the third."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 84, 68
class Lit(Sketch):
    """the same city, and wherever self.lit says so it's in the light: the rock's bone, the paving's warm, and the bare ground is dust at the edge of it and grass in the middle"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); a, b = self.F['rock']['nw'], rock('bone')['rock']['nw']
        for y, x in np.argwhere(self.lit):
            for z in (0, 1):
                if a <= L[z, y, x] < a + 48: L[z, y, x] += b - a
        return R, fl
    def under(self, L):
        super().under(L); flat = self.two(self.lit & ~self.cl & ~self.wet & ~self.rocky); near = ND.binary_dilation(~self.lit, np.ones((3, 3)))
        green = self.two(flat & ~near); pale = flat & ~green; s = shapes(pale | self.cl | self.wet | self.rocky); by = ND.binary_dilation(green, np.ones((3, 3)))
        for y, x in np.argwhere(flat):
            if by[y, x]: L[0, y, x] = K.SH_GRASS[y % 2][x % 2]
            if pale[y, x]: L[1, y, x] = L[1, y, x] or K.P1('S_floorpatch_%02d' % s[y, x])
        self.isgreen = green
    def brush(self, L, ts):
        super().brush(L, ts)
        a, b = themes.TINT['street_dusk'][0], themes.TINT['street_warm'][0]
        for z, y, x in np.argwhere((L >= a) & (L < a + 51)):
            if self.lit[y, x]: L[z, y, x] = b + min(int(L[z, y, x]) - a, 48)
        for z, y, x in np.argwhere(L == self.water):                                                     # out in the middle, where there's no bank to match, the light goes down into the water
            if self.lit[y, x]: L[z, y, x] = RC.vauto('rejuvenation', 'Still water', 0)
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); X = lambda *p: d.area('#', *p)
# ---- the first tier, and the two ways in
R((9, -1), (15, -1), (15, 3), (34, 3), (36, 6), (35, 10), (32, 12), (33, 14), (52, 14), (52, 10), (55, 6), (70, 5), (73, -1), (78, -1), (81, 5), (79, 13), (80, 20), (72, 26), (4, 26), (5, 20), (4, 17), (8, 15), (14, 15), (14, 9), (9, 7), (10, 3))
# ---- the second
R((4, 22), (72, 22), (80, 25), (81, 33), (78, 40), (80, 45), (74, 50), (6, 50), (5, 45), (7, 38), (5, 31)); X((63, 26), (82, 26), (82, 33), (63, 33))
# ---- the third, and the harbour going off into the dark
R((6, 46), (66, 46), (69, 50), (73, 53), (85, 51), (85, 69), (8, 69), (9, 65), (6, 61), (5, 54))
# ---- water.  The cathedral's goes over the edge, and under the market, and comes out again below the gardener's
d.area('~', (55, 10), (59, 8), (69, 8), (73, 10), (73, 16), (71, 18), (54, 18)); d.run('~', 3, (55.5, 16), (55.5, 24)); d.area('~', (54, 23), (59, 23), (59, 26), (55, 26))
d.run('~', 4, (36, 43), (36, 52)); d.area('~', (33, 50), (39, 50), (40, 55), (40, 60), (37, 64), (31, 64), (28, 59), (29, 53)); d.run('~', 4, (32, 62), (26, 65), (20, 67), (19, 71))
d.area('~', (45, 65), (52, 64), (59, 63), (63, 58), (69, 56), (75, 55), (85, 51), (85, 69), (43, 69))
# ---- streets, and the bed round the tree
r = lambda w, *p: d.run('_', w, *p, on='.')
r(4, (12, -3), (12, 4), (15, 7), (28, 8), (29, 10), (29, 18)); r(4, (75, -3), (75, 3), (77, 7), (76, 13), (72, 18)); r(3, (74, 19), (59, 19.5), (30, 19.5)); d.area('_', (14, 17), (31, 17), (31, 21), (8, 21), (8, 19), (14, 18), on='.'); d.area('_', (39, 17), (50, 17), (50, 21), (42, 21), (39, 20), on='.')
r(3, (52.5, 19), (52.5, 25), (47, 25)); r(4, (49, 24), (49, 35)); r(4, (30, 21), (30, 33), (27, 39), (27, 53)); r(3, (30, 35), (18, 35), (9, 36)); r(3, (28, 45.5), (18, 45.5), (8, 45.5))
d.area('_', (34, 36), (54, 36), (57, 39), (54, 42), (44, 43), (36, 41), (31, 38), on='.'); r(4, (54, 38), (61, 40), (70, 38)); r(3, (69, 37), (78, 37)); r(4, (61, 40), (61, 54))
r(4, (27, 52), (23, 56), (16, 59), (12, 63), (12, 70)); r(3, (24, 56), (28, 61), (41, 61)); r(3, (40, 61), (52, 61), (59, 58), (61, 54), (61, 50)); r(2, (30, 44.5), (30, 46), (28, 46))
d.area('.', (44, 40), (50, 40), (51, 41.5), (50, 43), (44, 43), (43, 41.5))
G = lambda k, *p: d.area(k, *p, on='.')
G('v', (75, 14), (80, 12), (81, 20), (75, 21)); G('a', (31, 12), (35, 14), (35, 17), (31, 17)); G('v', (4, 47), (12, 51), (11, 56), (8, 60), (5, 58)); G('a', (63, 42), (72, 41), (80, 40), (80, 45), (72, 46), (64, 45)); G('v', (63, 51), (69, 50), (74, 53), (69, 56), (63, 56)); G('a', (13, 61), (17, 63), (14, 69), (14, 64)); G('v', (4, 38), (7, 38), (7, 45), (5, 45))
COVER = d.text()
KEY = dict(v='tg_violet', a='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Lit(W, H, 60, rock('night'), "0-67| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4)
lit = Canvas(W, H, '.'); lit.area('L', (56, -1), (71, -1), (69, 9), (66, 17), (62, 24), (58, 32), (58, 41), (50, 47), (45, 54), (39, 61), (32, 69), (15, 69), (19, 61), (24, 54), (27, 46), (29, 38), (35, 34), (41, 29), (45, 22), (50, 13), (53, 6)); h.lit = lit.g == 'L'
g = h.c != '#'
for i in range(2): edge(h, 8 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 22, 0), (36, 21, 0), (70, 22, 1), (76, 20, 1))])
for i in range(2): edge(h, 6 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 24, 0), (36, 23, 0), (39, 24, 0), (43, 26, -1), (63, 31, 1), (81, 24, 0))])
for i in range(4): edge(h, 4 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 47, 0), (32, 46, 0), (47, 45, -1), (50, 46, -1), (54, 47, 0), (66, 45, 1), (74, 43, 1))])
s = Canvas(W, H, '3'); S = lambda k, *p: s.area(k, *p)
S('5', (-1, -1), (9, -1), (8, 6), (-1, 9)); S('5', (35, -1), (54, -1), (53, 8), (47, 6), (38, 8)); S('2', (31, 10), (36, 9), (37, 14), (32, 14)); S('5', (78, 24), (85, 20), (85, 36), (80, 34)); S('5', (-1, 50), (5, 52), (7, 62), (-1, 66))
far = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht += np.minimum(far, s.g.astype(int)); h.rocky |= ~g; h.settle(); h.ridges = True; h.wild[:] = False
h.raws += [(0, int(x), int(y), K.P1('L_m%d%s' % (min(3, max(0, (far[y, x] - 1) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere((far > 0) & ~h.lit)]          # the rock goes off into the dark
h.flight(28, 22, 4, 4, 'night'); h.flight(51, 21, 3, 2, 'bone'); h.flight(47, 26, 4, 2, 'bone'); h.flight(25, 47, 4, 4, 'night'); h.flight(59, 47, 4, 4, 'night'); h.flight(60, 21, 2, 2, 'bone')
h.planks(53, 18, 57, 20, 'pier'); h.planks(63, 15, 65, 18, 'pier'); h.planks(28, 60, 40, 62, 'pier'); h.planks(62, 57, 70, 61, 'pier'); h.planks(48, 62, 50, 66, 'pier')
def part(name, x, y, rows, cols=None, sea=False):
    """some rows of a tall thing, one under another: a tower with more floors, or one that's lost the bottom of itself in the water.  It lies under whatever is put down there after it"""
    S = K.STAMPS[name]
    for j, q in enumerate(rows):
        for i in cols or range(S['w']):
            t = [int(S['layers'][z][q][i]) for z in range(3)]; t = [v for v in t if v]
            if t: h.raws += [(2, x + i, y + j, t[-1])] if sea else [(1, x + i, y + j, t[-1]), (2, x + i, y + j, 0)]
def stone(x0, x1, y):
    """the white wall across, where the rock comes down behind it (h.wall leaves those squares out)"""
    for x in range(x0, x1 + 1): h.put('stw_wall_m', x, y)
PIT = K.P1('cv_pit0'); SILL = max(l[2][1] for l in K.STAMPS['stw_gate_open']['layers']); hole = lambda *at: h.raws.extend((0, x, y, PIT) for x, y in at)                                        # the dark inside a doorway
# ================ Aurelia, as much of it as there is.  The Citadel: two stepped spires and the wall between them, with the great arch the Warden used to speak from
h.put('stw_tower_step', 37, 7); h.put('stw_tower_step', 47, 7)
h.put('stw_arch_great', 42, 9); h.put('stw_gate_open', 43, 14); stone(42, 42, 14); stone(46, 46, 14); hole((44, 15), (44, 16))
# the Drowned Cathedral of Aurel: four walls and four round towers, and nothing over them
h.wall(59, 69, 8); h.put('stw_wall_windows', 60, 9)
h.wall_away(59, 10, 15); h.wall_away(69, 10, 15, side='e')
h.wall(60, 62, 14); h.wall(66, 68, 14); h.put('stw_gate_open', 63, 14)
for x, y in ((58, 6), (69, 6), (58, 11), (69, 11)): h.put('stw_tower_round', x, y)
# the Bell Tower of Aurel, and the bell, in a frame somebody carpentered when the top came off
part('stw_tower_sq', 51, 25, [0, 1, 2, 3, 3, 3, 3, 3, 3, 3, 4]); h.put('stw_gate_open', 51, 33); h.raws += [(1, 52, 34, 0), (1, 52, 35, SILL)]; hole((52, 34), (52, 35)); h.put('vb_bell', 51, 23)
# the viaduct, and who lives on it
h.put('stw_tower_round', 36, 29); h.put('dp39', 38, 27); h.put('hg113', 42, 26); h.put('stw_bridge_land', 38, 32); h.put('stw_post_square', 47, 33)
hole((41, 34), (42, 34), (43, 34), (41, 35), (42, 35), (43, 35)); h.raws += [(1, 42, 35, SILL)]
# the Barons' gate: they've kept it up, they're the only ones who have
stone(66, 70, 30); stone(66, 66, 33); stone(70, 70, 33); h.put('stw_gate_open', 67, 33); hole((68, 34), (68, 35)); h.put('stw_tower_round', 64, 30); h.put('stw_tower_round', 71, 30)
# the harbour gate: an arch with a shed on its back
h.put('dp72', 41, 52); h.put('stw_arch_wide', 41, 57); hole((42, 58), (43, 58), (44, 58), (43, 59))
# and what else of Aurelia is still up
part('stw_tower_step', 74, 54, range(6), sea=True); part('stw_tower_round', 80, 62, [0, 1, 2, 3], (0, 1), sea=True); part('stw_tower_round', 57, 64, [0, 1, 2], (0, 1), sea=True)
# ================ what came down the stair: every one a different shape because every one was a different lorry
part('gl_purple', 18, 11, range(6)); part('gl_purple', 18, 17, [6], (2, 3, 4)); h.put('ap_nightclub', 14, 9)      # Nyx's Hall: the steps come forward and the wings don't, so there's room to stand either side of them
# the back row, up against the tier wall, with the front row's roofs in its windows
for n, x, y in (('hg112', 5, 24), ('ap_brickv', 11, 24), ('hg113', 15, 23), ('dp39', 22, 24), ('ap_brickb', 17, 38), ('ap_brickv', 17, 50), ('hg110', 58, 28), ('ap_stallhouse', 32, 26)): h.put(n, x, y)
for n, x, y in (('hg111', 9, 34), ('ap_pcred', 17, 33), ('hg110', 23, 33), ('dp39', 9, 44), ('gl_martblue', 14, 43), ('dp72', 23, 44), ('dp35', 31, 43), ('ap_brickb', 76, 35), ('hg112', 14, 57)): h.house(n, x, y)
h.knock = ((9, 34), (23, 33), (9, 44), (23, 44), (31, 43), (76, 35), (14, 57))
h.put('pf_g_tree2', 45, 37)
P1 = K.P1
# ================ in the light: one bed to a family, and each family grows the one thing
soil = np.zeros((H, W), bool); beds = (((44, 23), (46, 24), 4853), ((48, 23), (50, 23), 4941), ((39, 42), (41, 43), 4939), ((57, 28), (59, 29), 4853), ((55, 29), (55, 31), 'nt_fern1'), ((55, 33), (57, 34), 5639), ((63, 24), (66, 24), 'cv_fung0'),  ((52, 12), (53, 15), 'nt_fern1'), ((21, 60), (23, 61), 'gr_tuft0'))
for (x0, y0), (x1, y1), what in beds: soil[y0:y1 + 1, x0:x1 + 1] = True
q = shapes(soil); h.raws += [(1, int(x), int(y), P1('E_floorpatch_%02d' % q[y, x])) for y, x in np.argwhere(soil)]
for (x0, y0), (x1, y1), what in beds: h.raws += [(2, x, y, what if isinstance(what, int) else P1(what)) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
h.fence(38, 41, 44); h.fence(43, 49, 44)
for n, x, y in (('hb_keg', 47, 23), ('pf_stonebench', 43, 39), ('pf_stonebench', 50, 39), ('nt_reed1', 53, 9), ('nt_lily', 54, 13), ('nt_reed1', 60, 6), ('nt_lily', 63, 5), ('nt_lily', 61, 12), ('nt_lily', 66, 11), ('pf_signpost', 50, 18), ('pf_signpost', 35, 36), ('wr_tally', 38, 39),
                ('hb_washline', 39, 49), ('hb_washline', 43, 48), ('hb_washline', 19, 62), ('hb_rugline', 27, 66), ('hb_barrel2', 27, 55),
                ('lm_news', 53, 41), ('lm_junk0', 52, 42), ('lm_junk3', 54, 42), ('mn_umbrella', 51, 42)): h.put(n, x, y)
h.raws += [(2, x, y, v) for x, y, v in ((37, 41, 4941), (38, 41, 4941), (40, 41, 4941))]
for y in (51, 54): [h.raws.append((2, 25 + i, y, int(K.STAMPS['lm_washline']['layers'][2][0][i] or K.STAMPS['lm_washline']['layers'][1][0][i]))) for i in range(3)]
# ================ the forty-one lamps, one for each name, from the jetty where they're lit to where the river goes in
LAMPS = ((31, 57), (33, 56), (32, 58), (34, 58), (36, 57), (35, 55), (33, 54), (37, 55), (36, 59), (38, 58), (31, 55), (34, 52), (37, 53), (30, 58), (35, 57), (38, 56), (32, 53), (33, 63), (31, 63), (35, 63), (29, 64), (30, 65), (27, 64), (28, 65), (26, 66), (25, 65), (24, 66), (26, 64), (22, 66), (23, 67),
         (21, 67), (20, 66), (24, 64), (19, 67), (22, 67), (28, 63), (25, 67), (32, 64), (30, 54), (20, 67), (36, 63))
assert len(set(LAMPS)) == 41 and all(h.c[y, x] == "~" for x, y in LAMPS); h.raws += [(2, x, y, P1('mn_dt_cand')) for x, y in LAMPS if h.wet[y, x]]
# ================ in the dark: lanterns, at the doors, the stairs and the corners, and strung over where people walk
for x, y in ((13, 32), (20, 31), (7, 42), (20, 43), (33, 26), (10, 3), (16, 2), (9, 62), (14, 63), (18, 55), (11, 55), (63, 50), (58, 51), (80, 9), (72, 3), (79, 33), (56, 58), (47, 57), (36, 15)): h.put('pf_lantern', x, y)
for x0, x1, y in ((28, 31, 27), (28, 31, 31), (11, 13, 31), (25, 28, 42), (31, 36, 17), (59, 62, 51), (59, 62, 42), (11, 14, 60), (47, 51, 59), (74, 77, 12), (10, 13, 2)):
    for x in range(x0, x1 + 1): h.raws.append((2, x, y, P1('pf_lstring%d' % ((x * 2 + y) % 3))))
h.raws += [(2, x, y, P1('cv_walllamp')) for x, y in ((26, 24), (33, 24), (23, 49), (57, 49), (64, 49), (66, 22), (8, 24), (17, 24), (12, 49), (70, 47))]
# ================ the stair: whatever was in the street
for n, x, y in (('mn_piano', 56, 44), ('pf_barricade', 59, 45), ('mn_sofa', 63, 45), ('hb_boxes', 65, 43), ('wr_sandbags', 67, 44), ('wr_sandbags', 55, 45), ('hb_barrel2', 68, 42), ('wr_sandbags', 67, 35), ('pf_barricade', 69, 35), ('fw_brazier', 65, 36), ('fw_brazier', 73, 36), ('wr_firering', 70, 40), ('pf_logbench', 71, 39), ('wr_sacks', 72, 41), ('wr_supply', 76, 41), ('wr_tripod', 69, 39)): h.put(n, x, y)
# ================ the mushroom beds, in what's left of somebody's hall
for n, x, y in (('nr_wall_w', 49, 51), ('nr_wall_m', 50, 51), ('nr_wall_m', 51, 51), ('nr_wall_e', 52, 51), ('nr_wall_v', 49, 52), ('nr_wall_v', 49, 53), ('nr_wall_v', 57, 52), ('nr_wall_v', 57, 53), ('nr_wall_v', 57, 54), ('nr_wall_w', 55, 51), ('nr_wall_m', 56, 51), ('nr_wall_e', 57, 51), ('nr_wall_w', 49, 56), ('nr_wall_e', 50, 56), ('nr_col', 53, 55), ('nr_colfall', 51, 57), ('hb_boxes2', 47, 54), ('cv_tools', 48, 53)): h.put(n, x, y)
h.raws += [(1, x, y, P1(n)) for n, xs, y in (('cv_fung0', range(51, 57), 52), ('cv_fung1', range(51, 56), 54), ('cv_fung0', range(51, 53), 55)) for x in xs]
# ================ the harbour
for x in range(63, 71): h.raws.append((2, x, 61, P1('qy_rail_' + ('w' if x == 63 else 'e' if x == 70 else 'm'))))
for n, x, y in (('pf_signpost', 64, 58), ('hb_crane', 51, 60), ('hb_boat1', 45, 65), ('hb_boat3', 51, 65), ('hb_boat4', 71, 59), ('hb_crates4', 48, 58), ('hb_barrel2', 47, 60), ('hb_bollard0', 48, 63), ('pf_p_net', 57, 61), ('hb_rope', 49, 63), ('hb_boat2', 41, 64), ('pf_p_net', 45, 62),
                ('lm_noodles', 33, 15), ('hb_boxes', 31, 15), ('cr_purple_t', 5, 18), ('cr_purple_c', 6, 19), ('cr_purple_e', 7, 16), ('cr_purple_t', 78, 18), ('cr_purple_c', 77, 20), ('hb_crates4', 59, 33), ('cr_purple_c', 65, 53), ('cr_purple_e', 67, 52), ('cr_purple_c', 6, 54), ('cr_purple_t', 7, 56), ('hb_barrel2', 12, 34), ('wr_sacks', 19, 44), ('hb_boxes', 21, 42), ('nr_ruin', 8, 52), ('x_boulder_violet', 74, 52), ('hb_barrel2', 18, 57), ('hb_tables', 15, 37), ('hb_barrel2', 20, 37)): h.put(n, x, y)
L = h.life
# ---- what the light brings
L('SUNFLORA', 48, 25, face='up', why="turns to face the sun; it doesn't move, so neither has she"); L('SUNKERN', 49, 25, face='up', why='the same as its mother')
L('HOPPIP', 60, 3, 'flies', [(57, 14), (52, 26), (49, 38), (36, 48), (22, 62), (36, 48), (49, 38), (57, 14)], why='down the crack with the draught, over everything, and back up it'); L('SKIPLOOM', 57, 12, 'flies', [(50, 30), (40, 44), (26, 60), (40, 44), (52, 24), (62, 2)], why='the same draught, a bit behind')
L('PIDOVE', 38, 37, 'grazes', why='came down after a crumb once and has never found the way up'); L('PIDOVE', 45, 37, 'grazes', why='was hatched here and thinks the sky is a stripe')
L('LOTAD', 62, 13, 'swims', [(67, 13), (67, 11), (63, 11)], why='goes up and down the nave, where the light comes in, and has never heard of a door')
L('HELIOPTILE', 50, 32, 'sleeps', why='flat out on the warm stones with its frill open'); L('HELIOLISK', 48, 29, 'sleeps', why='flat out next to it'); L('LILLIGANT', 56, 32, face='up', why="has the best bed of the lot and knows it")
L('COMBEE', 42, 42, 'flies', [(55, 32), (49, 23), (55, 32), (31, 41)], why='every flower in the city in one round'); L('MINCCINO', 33, 45, face='left', why="sweeps the gardener's step; the dust shows, in the light"); L('LEAVANNY', 43, 50, face='right', why="takes in the washing for people who can't get down before the light goes")
L('ESPEON', 52, 39, 'sleeps', why="the light's the only bit of the city it'll sit in"); L('UMBREON', 27, 30, face='right', why="the Octave singer's, keeping time with its rings")
# ---- what doesn't need it
L('MORELULL', 52, 53, 'grazes', why='walks up and down the mushroom rows so whoever picks them can see'); L('SHIINOTIC', 55, 53, face='down', why='grows on the same wall it lights'); L('PARAS', 50, 54, face='right', why="counts as a mushroom if it keeps still, and that's the plan")
L('VOLBEAT', 65, 52, 'flies', [(68, 49), (70, 53), (66, 56)], why='writing something in the dark over the crystals'); L('ILLUMISE', 69, 52, 'flies', [(65, 55), (64, 51), (68, 50)], why='telling him what to write')
L('SABLEYE', 9, 18, face='left', why="has found a crystal and is deciding whether it's food"); L('LAMPENT', 33, 20, 'flies', [(33, 14), (30, 10), (22, 6), (30, 10)], why='goes round the street lamps at closing time and gets blamed when one is out')
L('MUNCHLAX', 32, 18, face='up', why='waits by the noodle cart for the bottom of the pot'); L('CHANSEY', 17, 35, 'walks', [(25, 35), (29, 36), (33, 38), (39, 37)], why='carries bandages from the Center to the market, all day'); L('PURRLOIN', 12, 46, 'sleeps', why="on the smith's warm step"); L('PURRLOIN', 8, 46, 'sleeps', why='has an opinion about the smith')
L('MASCHIFF', 77, 36, face='left', why="the watchman's, learning to look like that")
# ---- the stair
L('MACHOKE', 74, 40, 'walks', [(71, 42), (68, 41), (65, 42)], why='brings the sandbags down from the wagon'); L('MACHOP', 72, 43, face='up', why='fills them'); L('SCRAGGY', 58, 43, face='down', why='has a place on the barricade and is not giving it up'); L('SCRAGGY', 64, 44, face='down', why='has the place next to it'); L('SCRAFTY', 57, 41, face='right', why='says when')
# ---- the water
L('DUSKULL', 30, 60, 'flies', [(33, 56), (36, 53), (32, 58), (27, 64), (21, 67), (27, 64)], why='goes with the lamps as far as the mouth, and comes back for the next')
L('CHINCHOU', 60, 65, 'swims', [(65, 64), (71, 65), (66, 66)], why='a lamp that goes round the old towers'); L('CHINCHOU', 70, 63, 'swims', [(74, 62), (72, 66), (68, 64)], why='another'); L('LANTURN', 82, 58, 'swims', [(80, 56), (79, 59), (82, 60)], why="lives in what was somebody's top floor")
L('WIMPOD', 53, 61, 'bolts', why="off the crane's rope and under the quay"); L('WIMPOD', 52, 61, 'bolts', why='with the first'); L('POLIWRATH', 49, 65, face='left', why="holds the boat still; he's stronger than the bollard")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
