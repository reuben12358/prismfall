"""The Steamline (925).
What it is: on this side there's a sea that stopped in mid-air, on that side the sand's still glowing, and the road goes down the crack between them.
The big thing: the seam.  It comes down the map on a crooked line, sunk between two banks: the west one is the frozen sea itself, standing up where it stopped, and you can climb on it; the east one is a dune that's been
fired black, and you can climb on that as well.  The floor between them is glass.
Who lives here: two of everything, and the ones that can't make up their minds.  A white Sandshrew on one side of the planks and a brown one on the other, who are cousins and haven't met.  Bergmite, dripping.  A Magcargo
that leaves glass behind it.  Glimmet, that like it best where it's worst.  A Drifblim that goes up and down the steam all day for the ride.
The small places: the whaleboat with its oars still out; the cairn where the convoys wait; the steam wall; the field kitchen on the black side that's just a pot stood on the ground; what's in the glass.
0 the crack and the roads, 2 the banks, 3 the back of the sea."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
C = lambda: Canvas(64, 32, '.')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(64, 32, 56, rock('sand'), "0-31| 0", C().text(), {}, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='ice', shade='e', hedge='dry', ground=DIRT)
KIND = np.zeros((32, 64), int)          # 0 sand, 1 ice, 2 baked black
def up(n, k, *p):
    m = C().area('#', *p); h.raise_(n, m); KIND[m] = k
# ---- the west bank: the sea, standing where it stopped.  Its front edge hangs over the seam
up(1, 1, (14, -2), (36, -2), (34, 2), (31, 5), (29, 9), (26, 12), (19, 12), (18, 11), (15, 11), (14, 6)); up(2, 1, (15, -2), (35, -2), (33, 2), (30, 5), (28, 9), (25, 11), (20, 11), (18, 10), (16, 10), (15, 6)); up(3, 1, (16, -2), (32, -2), (30, 1), (27, 3), (22, 2), (17, 4))
up(1, 1, (22, 19), (26, 19), (28, 22), (27, 26), (29, 30), (30, 34), (-2, 34), (-2, 29), (5, 29), (12, 30), (18, 30), (22, 27), (21, 23)); up(2, 1, (23, 20), (25, 20), (27, 22), (26, 26), (28, 30), (29, 34), (20, 34), (21, 30), (23, 27), (22, 23))
# ---- the lookout's knoll
up(1, 0, (4, 7), (11, 7), (13, 10), (13, 16), (3, 16), (3, 10)); up(2, 0, (5, 8), (10, 8), (12, 10), (12, 15), (4, 15), (4, 10))
# ---- the edge we share with the Rimed Sands
up(1, 0, (-2, -2), (5, -2), (4, 2), (3, 5), (2, 9), (1, 13), (-2, 13)); up(2, 0, (-2, -2), (4, -2), (3, 2), (1.6, 3.6), (-2, 4)); up(3, 0, (-2, -2), (2.6, -2), (2, 1.6), (0.6, 2.6), (-2, 3)); up(1, 1, (-2, 17), (2, 17), (2, 18), (4, 18), (6, 19), (6, 22), (2, 22), (2, 24), (1, 26), (4, 27), (5, 29), (-2, 30)); up(2, 0, (-2, 28.6), (2, 28.6), (2, 34), (-2, 34)); KIND[27:29, 0:4] = 0; KIND[29:32, 0:2] = 0
# ---- the east bank: a dune, fired till it's black
up(1, 2, (47, -2), (66, -2), (66, 13), (62, 13), (60, 11), (55, 10), (52, 11), (43, 11), (38, 12), (36, 10), (39, 6), (43, 2)); up(2, 2, (48, -2), (63, -2), (62.4, 3), (63, 7), (62.4, 10.4), (61, 10), (55, 9), (51, 10), (44, 10), (39, 11), (37, 10), (40, 6), (44, 2)); up(3, 2, (54, -2), (62, -2), (61.4, 2), (61.6, 4.4), (60, 6), (56, 4), (52, 4), (51, 1))
up(1, 2, (40, 19), (46, 20), (54, 19), (58, 21), (57, 25), (52, 27), (43, 27), (39, 25), (39, 21)); up(2, 2, (41, 20), (46, 21), (54, 20), (57, 22), (56, 24), (51, 26), (44, 26), (40, 24), (40, 21))
up(1, 2, (35, 34), (35, 29), (38, 28), (42, 30), (48, 31), (55, 30), (62, 31), (62, 17), (66, 17), (66, 34)); up(2, 2, (36, 34), (36, 30), (38, 29), (41, 31), (44, 34))
h.settle(); h.ridges = True; h.rocky |= (KIND > 0) & (h.ht > 0)
# ---- the ground: frost on one side, scorch on the other, glass in the crack, and the road that has to cross it
of = lambda *ps: np.logical_or.reduce([C().area('#', *p) for p in ps]); way = lambda w, *p: C().run('#', w, *p)
frost = of(((5, -2), (30, -2), (30, 6), (24, 13), (24, 20), (22, 28), (16, 32), (-2, 32), (-2, 17.4), (2, 17.6), (4, 16.4), (3, 14.6), (5, 13), (2.6, 12), (2, 9), (3, 5), (4, 2))); burnt = of(((44, -2), (66, -2), (66, 34), (42, 34), (41, 28), (39, 24), (41, 18), (44, 16), (41, 12)))
seam = of(((37, -2), (46, -2), (42, 2), (38, 6), (35, 10), (36, 13), (36, 17), (38, 21), (37, 27), (34, 30), (34, 34), (30, 34), (30, 30), (28, 26), (29, 22), (26, 17), (26, 13), (30, 9), (32, 5), (35, 2)))
road = way(4, (-3, 15), (2, 15), (6, 17.6), (13, 17.8), (18, 15.4), (26, 15.4)) | way(4, (36, 15.6), (44, 16), (54, 15), (67, 15))
flat = h.ht == 0; deck = h.box(25, 14, 36, 16); GROUND = [('S_floorpatch_', frost & ~burnt), ('L_floorpatch_', burnt & flat), ('gd_floor_', seam & flat), ('E_floorpatch_', road & flat & ~deck)]
h.planks(25, 14, 36, 16, 'pier')
h.flight(6, 14, 2, 2, 'sand'); h.flight(20, 10, 3, 2, 'ice'); h.flight(47, 9, 3, 2, 'basalt'); h.flight(46, 25, 3, 2, 'basalt')
# ---- the spit: tile for tile, because it's a puzzle
h.lay(925, 4, 20, 22, 28, only=['gd_ice_%02d' % i for i in range(48)] + ['gd_shard2'])
if not hasattr(h, 'plain'):
    h.plain, h.late0 = h.paint, h.late; _sa = rock('sand')['rock']['nw']; _to = {1: rock('ice')['rock']['nw'], 2: rock('basalt')['rock']['nw']}
    def late(L):
        """the ground, one sort on another"""
        h.late0(L); st = {}
        for fam, m in GROUND:
            m = h.two(m); sh = shapes(m)
            for y, x in np.argwhere(m): t = K.P1('%s%02d' % (fam, sh[y, x])); st[y, x] = [t] if sh[y, x] == 0 else st.get((y, x), [int(L[0, y, x])]) + [t]
        for (y, x), t in st.items():
            if deck[y, x]: continue
            if h.cl[y, x]:
                if L[0, y, x] == DIRT: L[0, y, x] = t[0]
            elif not (h.rocky[y, x] and h.ht[y, x]): L[:, y, x] = (t + [0, 0])[:3] if len(t) < 4 else [t[0], t[-2], t[-1]]
    def paint():
        o = h.plain()
        for k, b in _to.items():
            for z in range(3): m = (KIND == k) & (o[z] >= _sa) & (o[z] < _sa + 48); o[z][m] += b - _sa
        return o
    h.late, h.paint = late, paint
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; I, B, S = rock('ice'), rock('basalt'), rock('sand')
cone = lambda f, *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(f['big'])]; rubble = lambda f, *at: [h.tile(f['heap'][k], (x, y)) for x, y, k in at]
# ---- signs, and the lookout's things
P(('pf_signpost', 10, 12), ('pf_signpost', 54, 11), ('wr_ban_ise', 11, 9), ('wr_tripod', 7, 9), ('fw_brazier', 9, 9)); h.tile('fw_drift1', (6, 10), (9, 13))
# ---- on the back of the sea: the whaleboat, in it to the gunwales, with its oars out
P(('fw_boat', 20, 7), ('fw_reeds0', 26, 7), ('wr_ban_ise_t', 24, 5), ('x_boulder_ice', 17, 7)); h.tile('fw_crack0', (22, 9), (25, 9), (18, 9)); h.tile('fw_crack1', (24, 9), (28, 5)); h.tile('fw_floe0', (19, 5), (27, 5)); rubble(I, (23, 13, 0), (28, 11, 1), (16, 12, 1))
# ---- where the convoys wait: the cairn, and the runners off the ones that didn't get through
P(('fw_sled', 18, 18), ('fw_wood', 15, 18), ('fw_sled', 21, 18), ('hb_barrel2', 17, 19), ('wr_ban_bone', 24, 16)); rubble(I, (20, 17, 0), (19, 17, 1)); h.tile('wr_firering', (16, 20)); h.tile('fw_tracks0', (14, 17), (11, 19), (22, 17))
# ---- the frozen flood
P(('x_boulder_ice', 21, 19), ('cr_clear_t', 3, 22), ('cr_clear_t', 2, 27), ('cr_clear_e', 21, 26)); h.tile('cr_clear_c', (2, 23), (2, 26), (3, 26), (4, 28)); h.tile('fw_drift1', (6, 19), (19, 20), (9, 29))
# ---- the seam
P(('gd_spire', 33, 5), ('gd_spire', 41, -1), ('gd_spire', 36, 18), ('gd_spire', 29, 24), ('gd_spire', 28, 17), ('gd_pool3', 36, 7), ('gd_pool2', 34, 0), ('gd_pool2', 36, 25), ('gd_shard0', 32, 9), ('gd_shard1', 36, 3), ('gd_shard0', 38, 21), ('gd_shard1', 30, 19), ('gd_shard0', 30, 28), ('gd_shard1', 40, 3))
P(('lm_steam0', 30, 7), ('lm_steam1', 31, 6), ('lm_steam0', 32, 7), ('lm_steam1', 34, 9), ('lm_steam0', 38, 2), ('lm_steam1', 29, 11), ('lm_steam0', 35, 12), ('lm_steam1', 31, 21), ('lm_steam0', 34, 19), ('lm_steam1', 35, 27), ('lm_steam0', 28, 10), ('fw_smoke_w', 37, 5), ('fw_smoke_w', 37, 23))
h.tile('gd_shard2', (35, 4), (31, 10), (33, 18), (35, 29), (39, 1), (30, 26)); h.tile('gd_crack0', (36, 5), (35, 23), (37, 19), (39, 4)); h.tile('gd_crack1', (36, 11), (36, 22), (34, 28)); h.tile('gd_sheen0', (34, 6), (31, 23), (33, 25), (38, 0)); h.tile('gd_sheen1', (30, 13), (34, 21), (32, 11)); h.tile('fw_floe0', (30, 21), (29, 18)); h.tile('wr_bones0', (34, 22), (33, 12))
# ---- the black side: the kitchen, which is a pot stood on the ground
P(('wr_tent_r', 57, 16), ('wr_ban_ash', 43, 12), ('fw_brazier', 56, 12), ('fw_brazier', 46, 11), ('fw_brazier', 50, 11), ('hb_boxes', 60, 17), ('hb_barrel2', 60, 19), ('fw_wood', 53, 17), ('wr_rack', 43, 17), ('pf_wagon', 48, 17), ('hb_barrel2', 52, 18), ('x_boulder_basalt', 38, 13), ('x_boulder_basalt', 60, 24)); h.tile('wr_sacks', (51, 18)); h.tile('wr_firering', (55, 18))
# ---- on top of it, and what's left of the last people who tried to stay there
P(('wr_treb_broken', 45, 5), ('wr_ban_ash_t', 49, 5), ('gd_shard0', 42, 7), ('wr_glasssled', 52, 6), ('wr_tower_wreck', 47, 22), ('wr_picket', 58, 7), ('gd_shard1', 54, 21)); cone(B, (57, 8), (43, 22)); rubble(B, (50, 8, 0), (47, 4, 1), (52, 24, 0), (42, 23, 1)); h.tile('gd_crack0', (44, 9), (48, 8), (54, 8), (45, 24), (53, 22)); h.tile('gd_crack1', (41, 9), (51, 9), (46, 3), (50, 23), (55, 23)); h.tile('wr_ember0', (47, 12), (59, 14), (45, 28), (53, 28)); h.tile('wr_ember1', (41, 14), (58, 26), (49, 29))
# ---- the way round behind it
P(('gd_pool2', 49, 28), ('x_boulder_basalt', 57, 28), ('gd_shard0', 44, 28)); h.tile('gd_crack1', (52, 29), (56, 27)); rubble(B, (54, 28, 0), (60, 20, 1), (59, 30, 0))
# ---------------- who lives here
L = h.life
L('SANDSHREW_1', 24, 15, 'stands', face='right', why='there is one just like it over there, but the wrong colour')
L('SANDSHREW', 38, 17, 'stands', face='left', why='there is one just like it over there, but the wrong colour')
L('BERGMITE', 26, 5, 'stands', face='right', why='sits on the edge to look at the steam, and drips')
L('BERGMITE', 22, 6, 'stands', face='right', why='was told not to sit on the edge')
L('CRYOGONAL', 31, 12, 'stands', face='right', why='goes into the steam, and is gone, and comes out again a minute later quite unhurt')
L('FROSLASS', 37, 1, 'stands', face='down', why='waits at the steam wall for the ones who come out')
L('LAPRAS', 17, 13, 'sleeps', face='right', why='used to pull that whaleboat')
L('WYRDEER', 12, 20, 'stands', face='right', why='in harness since the last convoy, waiting for somebody who can walk it through')
L('GLIMMET', 32, 6, 'stands', face='left', why='likes it best where it is worst')
L('GLIMMET', 35, 19, 'stands', face='down', why='the same')
L('GLIMMORA', 38, 4, 'stands', face='down', why='open.  It only opens when both sides are at it')
L('DRIFBLIM', 34, 28, 'flies', path=[(33, 20), (31, 12), (33, 6), (39, 1), (34, 8), (33, 17)], face='up', why='goes up the seam and down again on the hot air, all day, for the ride')
L('CHIMECHO', 49, 13, 'flies', path=[(51, 13), (47, 13)], face='down', why='the bells rang once and it answered, and it has been waiting since for its turn')
L('MAGCARGO', 41, 13, 'walks', path=[(41, 17)], face='down', why='walks along, and the sand behind it is glass')
L('SLUGMA', 42, 13, 'stands', face='left', why='follows, on the warm bit')
L('TURTONATOR', 43, 8, 'sleeps', face='left', why='asleep on the hottest part of the bank, shell up')
L('CHARMELEON', 46, 18, 'stands', face='left', why="keeps the sentry company, and keeps its tail out of the draught from over there")
L('VULPIX_1', 24, 13, 'stands', face='right', why='has walked right up to where the snow stops')
L('VULPIX', 40, 14, 'stands', face='left', why='has walked right up to where the ash stops')
L('LAMPENT', 33, 24, 'flies', path=[(34, 26), (31, 25)], face='down', why='lights the way through for people, if they do not mind where to')
_S = rock('sand')['rock']                                                                              # its last line is on the last column, and solid: stepping over an edge the game doesn't ask which way a rim faces
h.raws += [(1, 63, y, _S['e']) for y in (*range(0, 12), *range(18, 32))] + [(1, 63, 12, _S['se']), (1, 63, 17, _S['ne'])] + [(2, 63, y, 505) for y in (*range(0, 13), *range(17, 32))]
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
