"""The Glass Dunes (926).
What it is: the morning after.  There's a wave standing on dry sand, taller than a house, and the only road across the water is made of glass.
The big thing: the crest, a whole dune that went to glass in a second and ran like candle wax.  You come out of the Steamline on the top of it.  Jump straight down, or walk round by the places where it slumped: off the west end
of the top, along to the east, down on to the shoulder where the white banner is.  The last drop's a jump, off the tongue in the middle, and there's no way back up that.  The sea's got one side of it and the fire had the
other, and everything on the ground is where it was dropped.
Who lives here: whoever came to help, and whoever got left.  A Chansey going up and down the rows.  An Audino listening for anybody still under it.  A Wailmer the wave put down, and an Azumarill that's been carrying it
water since noon.  A Charcadet and a Spheal, sharing a warm pool, who haven't been told whose side the other one's on.  Two Pawniard still holding the line, because nobody's told them either.
The small places: the wave, and the sled-fort it dropped; the glass road over the flood; the splash where the two of them met; the trench that was dug to keep the fire out, with the sea in it; the two rows by the goat-path;
the carters' camp.  0 the field, 1 to 3 the crest, 4 its horns."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
C = lambda: Canvas(60, 48, '.')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(60, 48, 56, rock('sand'), "0-47| 0", C().text(), {}, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='sand', shade='e', hedge='dry', ground=DIRT)
KIND = np.zeros((48, 60), int)          # 0 sand, 1 ice, 2 baked black, 3 gone to glass
def up(n, k, *p):
    m = C().area('#', *p); h.raise_(n, m); KIND[m] = k
# ---- the north edge: the foot of the two banks on the Steamline, and no way up either of them
up(1, 1, (-2, -2), (14, -2), (14, 2), (12, 2), (12, 1), (-2, 1)); up(1, 2, (49, -2), (62, -2), (62, 1), (49, 1))
# ---- the crest.  The top; the second step, wide in the west and shut in the east; the third, shut in the west and wide in the east, with a tongue where it ran
up(1, 3, (16, -2), (47, -2), (48, 5), (47, 10), (45, 13), (39, 13), (38, 15), (29, 15), (27, 13), (23, 12), (18, 10), (17, 5))
up(2, 3, (18, -2), (46, -2), (46, 5), (42, 7), (37, 8), (37, 10), (30, 10), (28, 11), (24, 11), (19, 9), (18, 5)); up(3, 3, (19, -2), (45, -2), (45, 4), (41, 6), (36, 7), (35, 6), (26, 6), (25, 5), (19, 5))
up(4, 1, (20, -2), (27, -2), (27, 1), (24, 1), (23, 3), (20, 3)); up(4, 2, (33, -2), (44, -2), (44, 2), (38, 2), (36, 1), (33, 1)); KIND[0:2, 16:20] = 1; KIND[0:2, 44:47] = 2
# ---- the ice the wave's standing on
up(1, 1, (-2, 3), (1, 3), (2, 6), (3, 12), (1, 16), (1, 20), (-2, 20)); up(2, 1, (-2, 5), (0, 5), (1, 8), (1, 12), (-2, 13))
# ---- the burnt dune, all down the east side.  The palisade was along the front of it
up(1, 2, (55, -2), (62, -2), (62, 30), (59, 30), (58, 25), (49, 24), (46, 21), (47, 17), (52, 15), (55, 12), (54, 6)); up(2, 2, (56.4, 1), (62, 1), (62, 14), (59, 14.6), (59, 23.6), (50, 23), (47, 20), (48, 18), (53, 16), (56, 13), (55, 6)); up(3, 2, (58.4, 2), (62, 2), (62, 13), (59, 13), (58, 10), (57.4, 7), (58, 4))
# ---- the mesa's own rock, coming up either side of the goat-path
up(1, 4, (16, 50), (18, 46), (21, 42), (25, 41), (29, 43), (29, 50)); up(2, 4, (18, 50), (20, 46), (23, 43), (28, 44), (28, 50)); up(3, 4, (22, 50), (24, 46), (27, 45), (27, 50))
up(1, 4, (32, 50), (32, 44), (35, 41), (42, 43), (45, 46), (53, 46), (54, 47), (59, 47), (59, 43), (62, 43), (62, 50)); up(2, 4, (33, 50), (33, 44), (36, 43), (41, 44), (44, 50)); up(3, 4, (34, 50), (34, 46), (38, 45), (40, 50))
# ---- a low dune in the south-east with its skin gone hard, and the bank round the back of the drowned camp
up(1, 0, (62, 33), (59, 34), (56, 35), (50, 37), (46, 40), (50, 42), (57, 42), (62, 43)); up(1, 1, (-2, 33), (1, 34), (1, 45), (4, 47), (14, 47), (14, 50), (-2, 50))
KIND[15:30, 58:60] = 0
h.settle(); h.ridges = True; h.rocky |= (KIND == 1) & (h.ht > 0) | (KIND == 4) & (h.ht > 0) | (KIND == 2) & (h.ht > 3)
# ---- the ground
of = lambda *ps: np.logical_or.reduce([C().area('#', *p) for p in ps]); way = lambda w, *p: C().run('#', w, *p)
frost = of(((-2, 1), (6, 1), (8, 6), (12, 11), (13, 14), (13, 19), (-2, 21)), ((-2, 29), (5, 30), (12, 34), (19, 37), (20, 43), (17, 50), (-2, 50)))
burnt = of(((49, -2), (62, -2), (62, 13), (58.4, 15), (57.4, 19), (58.4, 22), (57, 25), (58.4, 28), (57, 30), (54, 30), (46, 27), (43, 21), (45, 15), (50, 9)))
flood = of(((-2, 20), (4, 20), (8, 21), (12, 20), (16, 17), (19, 13), (24, 12), (26, 14), (24, 17), (21, 19), (20, 22), (16, 24), (11, 25), (7, 27), (3, 31), (-2, 32))) | way(3, (0, 30), (2, 35), (6, 37), (11, 38), (15, 41), (15.4, 50))
road = way(3, (7.5, 1), (8.6, 5), (11, 8), (15, 11), (16, 14), (15, 17), (13.5, 19), (13.5, 26), (17, 29), (23, 31), (31, 31.6), (39, 30), (50, 31.4), (63, 32)) | way(4, (55, 32), (63, 32)) | way(3, (51.5, 1), (51.5, 8), (48, 13), (44, 17), (42.6, 23), (42, 30)) | way(3, (30.5, 31), (30.5, 51))
# where the two of them met: a splash, and what it threw out
splash = of(((26, 20), (30, 18), (36, 19), (38, 23), (35, 27), (29, 27), (25, 25))) | way(2, (27, 22), (22, 22)) | way(2, (36, 22), (42, 19), (45, 18)) | way(2, (34, 26), (39, 28)) | way(4, (33, 14), (32, 19)) | way(2, (28, 26), (24, 28))
cause = of(((11, 18), (16, 18), (16, 20), (17, 23), (17, 27), (12, 27), (12, 24), (10, 21))); flat = h.ht == 0; top = (KIND == 3) & (h.ht > 0); boards = h.box(8, 36, 10, 40)
GROUND = [('S_floorpatch_', frost), ('L_floorpatch_', burnt), ('E_floorpatch_', road & flat & ~flood), ('gd_flood_', flood & flat), ('gd_floor_', (splash | cause) & flat | top)]
h.planks(8, 36, 10, 40, 'pier'); h.flight(50, 22, 3, 2, 'basalt'); h.flight(20, 4, 3, 1, 'moss'); h.flight(32, 9, 3, 1, 'moss'); h.flight(52, 41, 3, 1, 'sand')
# ---- where you can jump: (from, to, row)
JUMP = [(27, 32, 5), (30, 35, 14)]; STEP = {(x + i, y + j) for x, y, w, n, _k in h.flights for i in range(w) for j in range(n)}
if not hasattr(h, 'plain'):
    h.plain, h.late0 = h.paint, h.late; _sa = rock('sand')['rock']['nw']; _to = {1: rock('ice')['rock']['nw'], 2: rock('basalt')['rock']['nw'], 3: rock('moss')['rock']['nw']}
    def late(L):
        """the ground, one sort on another; and on the crest, right up to the edge of every step"""
        h.late0(L); st = {}
        for fam, m in GROUND:
            m = h.two(m); sh = shapes(m)
            for y, x in np.argwhere(m):
                t = K.P1('%s%02d' % (fam, sh[y, x])); st[y, x] = [t] if sh[y, x] == 0 else st.get((y, x), [int(L[0, y, x])]) + [t]
                if fam == 'gd_floor_' and cause[y, x] and sh[y, x] and flood[y, x]: st[y, x] = [K.P1('gd_flood_00'), t, themes.SEAL]          # the edge of the glass road: you can see the water through it, and you can't stand on it
        for (y, x), t in st.items():
            if boards[y, x] or (x, y) in STEP: continue
            if h.cl[y, x]:
                if L[0, y, x] == DIRT: L[0, y, x] = t[0]
            elif not (h.rocky[y, x] and h.ht[y, x]): L[:, y, x] = (t + [0, 0])[:3] if len(t) < 4 else [t[0], t[-2], t[-1]]
        for x, y in STEP: L[0, y, x] = K.P1('gd_floor_00') if y < 12 else L[0, y, x]
        for a, b, y in JUMP:
            for x in range(a, b + 1): L[0, y, x], L[1, y, x], L[2, y, x] = K.P1('gd_floor_00'), K.P1('gdl_' + ('w' if x == a else 'e' if x == b else 'm')), 0
        for x, k in ((7, 'ice'), (51, 'basalt')): L[1, 0, x], L[2, 0, x] = K.P1('st_%s1' % k), themes.SEAL          # the two ways up to the armies: a step, and you're gone before you're on it
    def paint():
        o = h.plain()
        for k, b in _to.items():
            for z in range(3): m = (KIND == k) & (o[z] >= _sa) & (o[z] < _sa + 48); o[z][m] += b - _sa
        return o
    h.late, h.paint = late, paint
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; I, B, S = rock('ice'), rock('basalt'), rock('sand')
cone = lambda f, *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(f['big'])]; rubble = lambda f, *at: [h.tile(f['heap'][k], (x, y)) for x, y, k in at]
P(('x_boulder_ice', 14, 0), ('x_boulder_basalt', 47, -1), ('pf_signpost', 27, 0))
# ---- the wave, and what it was carrying
P(('gd_wave', 2, 4), ('gd_wave', 8, 11), ('wr_sledfort', 9, 16), ('wr_ban_ise_t', 5, 14), ('x_boulder_ice', 2, 16), ('fw_boat', 25, 16)); rubble(I, (4, 11, 0), (7, 17, 1), (13, 9, 0), (6, 12, 1), (3, 18, 0)); h.tile('fw_floe0', (5, 10), (3, 14), (12, 17), (28, 17)); h.tile('fw_drift1', (12, 4), (1, 18), (9, 9)); h.tile('fw_crack0', (6, 11), (4, 16))
# ---- the crest
P(('wr_ban_bone', 40, 6), ('gd_spire', 22, 7), ('gd_spire', 43, 9), ('gd_shard0', 25, 7), ('gd_shard1', 38, 11), ('gd_shard0', 44, 3), ('gd_shard1', 28, 11), ('gd_shard0', 20, 6)); h.tile('gd_shard2', (24, 9), (42, 11), (34, 2)); h.tile('gd_sheen0', (29, 3), (37, 4), (27, 8), (36, 12), (42, 8)); h.tile('gd_sheen1', (24, 3), (31, 7), (40, 11)); h.tile('gd_sky0', (30, 2), (24, 8), (43, 5)); h.tile('gd_sky1', (40, 3), (33, 12)); h.tile('gd_crack0', (35, 5), (29, 12))
# ---- where it ran: the splash, and the pool that hasn't cooled
P(('gd_pool3', 23, 19), ('gd_spire', 40, 20), ('gd_spire', 27, 24), ('cr_pink_t', 36, 24), ('cr_pink_t', 37, 25), ('cr_pink_c', 38, 25), ('gd_shard0', 36, 20), ('gd_shard1', 25, 22), ('gd_shard0', 44, 16), ('gd_shard1', 34, 16), ('gd_shard0', 30, 16), ('wr_treb_broken', 37, 15), ('lm_steam0', 24, 18), ('lm_steam1', 25, 19), ('fw_smoke_w', 33, 21)); h.tile('gd_shard2', (28, 20), (38, 26), (34, 25), (43, 19)); h.tile('gd_sheen0', (31, 21), (35, 22), (29, 25), (32, 16)); h.tile('gd_sheen1', (27, 21), (33, 26), (13, 21)); h.tile('gd_sky0', (32, 24), (13, 24)); h.tile('gd_sky1', (28, 22)); h.tile('gd_crack0', (37, 23), (41, 19)); h.tile('gd_crack1', (34, 20), (35, 27)); h.tile('gd_rope0', (31, 16), (39, 18)); h.tile('gd_rope1', (33, 17), (37, 18))
# ---- the second well
P(('wr_well', 18, 24), ('hb_barrel2', 20, 24)); h.tile('gd_spill0', (16, 26), (21, 26))
# ---- the palisade, that burnt from the inside
h.tile('wr_pal_hb', (47, 21), (48, 21), (49, 21), (54, 22), (55, 22), (57, 22)); P(('wr_tower_wreck', 54, 19), ('wr_ban_ash_t', 53, 20), ('x_boulder_basalt', 57, 16), ('wr_rack', 57, 26), ('wr_tent_r', 50, 25), ('wr_picket', 48, 18)); cone(B, (51, 18)); rubble(B, (56, 20, 0), (48, 27, 1), (55, 25, 0), (49, 3, 1), (53, 9, 0)); h.tile('wr_sacks', (55, 27)); h.tile('wr_firering', (53, 28))
h.tile('wr_ember0', (54, 11), (48, 14), (46, 24), (52, 27), (57, 19)); h.tile('wr_ember1', (49, 6), (46, 18), (58, 23), (47, 25)); h.tile('wr_ember2', (53, 4), (45, 21), (55, 16))
# ---- the trench, and the camp behind it
h.tile('wr_trench0', (5, 34), (12, 36), (17, 39)); h.tile('wr_trench1', (6, 34), (13, 36), (17, 41)); P(('wr_tent_b', 2, 37), ('wr_tent_w', 11, 43), ('fw_boat_over', 4, 44), ('fw_wood', 8, 44), ('fw_sled', 2, 41), ('wr_ban_ise', 7, 39), ('hb_barrel2', 12, 41)); h.tile('wr_firering', (8, 42)); h.tile('wr_sandbags', (7, 35), (11, 35), (11, 41)); h.tile('wr_stakes', (15, 37), (18, 40), (4, 33)); h.tile('wr_frost0', (6, 46), (10, 41), (15, 9)); h.tile('fw_drift1', (4, 43), (16, 37), (9, 32))
# ---- two rows, beside the way up to the mesa.  One's Isenmar's and one's Ashkaar's and they're the same length
rubble(S, (18, 36, 0), (20, 36, 1), (22, 37, 0), (24, 37, 0), (26, 37, 1), (19, 39, 1), (21, 39, 0), (23, 40, 0), (25, 39, 1), (27, 40, 0)); P(('wr_ban_ise_t', 16, 34), ('wr_ban_ash_t', 28, 37), ('wr_bonecart', 27, 34)); h.tile('fw_peg', (21, 35), (26, 41))
# ---- the caravan well, that both armies keep; and the carters' camp
P(('wr_well', 36, 31), ('wr_ban_bone', 38, 30), ('pf_logbench', 33, 32), ('wr_tent_bone', 41, 35), ('pf_wagon', 45, 35), ('wr_bonecart', 50, 34), ('sh_campfire', 40, 39), ('hb_boxes', 38, 36), ('hb_barrel2', 44, 36), ('hb_washline', 36, 38)); h.tile('wr_sacks', (47, 37), (39, 38)); h.tile('wr_rut0', (54, 33), (26, 31), (21, 30)); h.tile('wr_rut1', (56, 34), (47, 30), (18, 29))
P(('gd_shard0', 53, 36), ('gd_shard1', 57, 39), ('gd_shard0', 49, 44), ('x_boulder_sandstone', 55, 44), ('gd_pool2', 50, 39)); h.tile('gd_shard2', (55, 38), (52, 44)); h.tile('gd_spill0', (54, 40), (57, 37), (48, 40)); h.tile('gd_spill1', (52, 41)); rubble(S, (33, 40, 0), (46, 44, 1), (57, 45, 0)); h.tree('x_dead_ash', 14, 30); h.tree('x_dead_char', 45, 11)
# ---------------- who's here
L = h.life
L('CHANSEY', 20, 38, 'walks', path=[(26, 38), (29, 36)], face='right', why='goes along the rows and then back to the carts, in case one of them was only asleep')
L('AUDINO', 38, 21, 'stands', face='down', why="has its ears on the glass, listening for anybody who's still under it")
L('STOUTLAND', 23, 29, 'stands', face='down', why='found one here an hour ago.  Has come back to the same place to be sure')
L('COMFEY', 21, 41, 'flies', path=[(24, 38), (27, 39), (19, 37)], face='right', why='has done one row and is starting on the other.  It uses the same flowers for both')
L('MUDSDALE', 48, 34, 'stands', face='right', why='pulls the bone cart, with the ribbon in its mane.  Third trip today')
L('WAILMER', 27, 19, 'stands', face='left', why='the wave put it down here and went away without it')
L('AZUMARILL', 22, 21, 'walks', path=[(26, 19)], face='right', why='carries water to the Wailmer in its ears.  Most of it gets there')
L('KRABBY', 23, 23, 'stands', face='right', why="came in with the sea, and thinks this is a beach.  It's a very good beach")
L('KRABBY', 25, 26, 'grazes', face='left', why='has been walking inland for an hour looking for where the beach stops')
L('WINGULL', 10, 22, 'flies', path=[(18, 15), (26, 20), (16, 28), (4, 25)], face='right', why='followed the sea here, and is waiting for it to go home')
L('WINGULL', 6, 24, 'flies', path=[(2, 33), (12, 38), (8, 28)], face='left', why='the same')
L('PELIPPER', 17, 32, 'stands', face='right', why='has bread in it.  Opens its beak for anybody who walks up')
L('SPHEAL', 27, 22, 'stands', face='right', why="warm pool, warm glass, warm friend.  Hasn't been told whose side the friend's on")
L('CHARCADET', 28, 21, 'stands', face='left', why="hasn't been told either, and it was meant to be on parade")
L('RAPIDASH', 34, 34, 'stands', face='up', why="there's a saddle on it and nobody in the saddle.  It drinks, and looks up the road, and drinks")
L('MAMOSWINE', 9, 30, 'sleeps', face='right', why='lay down in front of the fire with three people behind it.  They got up.  It says it will in a minute')
L('PAWNIARD', 45, 27, 'stands', face='left', why="holding the line.  Nobody's told it")
L('PAWNIARD', 45, 28, 'stands', face='left', why='holding the line beside it')
L('SANDILE', 23, 5, 'stands', face='down', why='has met another Sandile, in the glass, and is waiting politely for it to go first')
L('MANDIBUZZ', 38, 9, 'stands', face='right', why="sits under the white banner with its wings shut.  It's not that sort of day")
L('WALREIN', 5, 41, 'stands', face='right', why='came through the wave on purpose, the other way, to get them out')
L('SABLEYE', 55, 46, 'bolts', face='left', why='picking up the best bits of the glass while nobody is looking')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
