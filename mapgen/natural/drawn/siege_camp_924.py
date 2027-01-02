"""The Ashkaar Siege Camp (924).
What it is: ten thousand people living in the lap of one dune, and the dragons have the top of it, because that's where the sand's warm.
The big thing: the dune.  It comes round the camp on three sides like an arm, with the tents along the foot of it, and across the open side they've built a wall of sand and glass and baked it black.  You can walk the whole
way round: up past the dragons, along the crest, down on to the rampart, and out at the gate.
Who lives here: the legion's own.  Two Torkoal that have been firing the same wall since midsummer.  Charcadet learning to stand in a line.  Rapidash waiting for shoes.  A Bagon that has found out how high the dune is, and a
Shelgon that found out last year.  And at the mess fire, a Fuecoco, joining in.
The small places: the drill yard; the forge, that they built out of the same black glass as the wall; the water, which is bought by the barrel and guarded like money; the sled-fort stuck in the glass out in front, which is as
far as anybody's got.  0 the camp, 2 the rampart and the dragons' shelf, 4 the crest."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
C = lambda: Canvas(56, 40, '.')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(56, 40, 56, rock('sand'), "0-39| 0", C().text(), {}, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='sand', shade='e', hedge='dry', ground=DIRT)
BLACK = np.zeros((40, 56), bool)
def up(n, *p, black=False):
    m = C().area('#', *p); h.raise_(n, m); BLACK[m] = black
# ---- the dune, line by line, from the crest down.  It leans over the camp behind the tents, and it's slumped in one place
up(1, (8, -2), (58, -2), (58, 18), (51, 18), (43, 18), (41, 16), (40, 9), (34, 9), (33, 12), (24, 12), (23, 10), (19, 9), (17, 8), (8, 6)); up(2, (8, -2), (58, -2), (58, 17), (44, 17), (42, 15), (41, 8), (34, 8), (32, 11), (25, 11), (23, 8), (20, 8), (18, 7), (8, 6))
up(3, (8, -2), (58, -2), (58, 9), (42, 9), (41, 7), (34, 7), (32, 9), (26, 9), (22, 6), (18, 6), (16, 5), (8, 5)); up(4, (9, -2), (58, -2), (58, 8), (43, 8), (42, 6), (34, 6), (32, 8), (27, 8), (21, 5), (17, 5), (16, 4), (9, 4))
up(5, (24, -2), (58, -2), (58, 4), (50, 3), (43, 2), (36, 2), (30, 2), (25, 1)); up(6, (33, -2), (58, -2), (58, 2), (52, 2), (44, 1), (36, 1))
up(5, (54, -2), (58, -2), (58, 9), (55, 9)); up(3, (54, 8), (58, 8), (58, 17), (55, 17)); up(4, (55, 9), (58, 9), (58, 16), (55, 16))
# ---- the other arm of it, south and east.  Nobody's walked on that in weeks; there's a palisade along it
up(1, (17, 34), (24, 32), (33, 33), (41, 35), (48, 37), (54, 38), (54, 23), (58, 23), (58, 42), (14, 42)); up(2, (19, 35), (25, 33), (33, 34), (40, 36), (47, 38), (55, 39), (55, 24), (58, 24), (58, 42), (16, 42)); up(3, (22, 36), (26, 34.6), (32, 35), (38, 37), (44, 42), (20, 42))
# ---- the rampart: sand and black glass, baked till it rings
up(1, (9, 5), (17, 5), (17, 9), (16, 13), (17, 18), (9, 18), (9, 14), (10, 10), (9, 8), black=True); up(2, (10, 5), (16, 5), (16, 8), (15, 13), (16, 17), (10, 17), (10, 14), (11, 10), (10, 8), black=True)
up(1, (8, 23), (14, 23), (14, 28), (17, 32), (18, 42), (12, 42), (11, 35), (9, 31), (8, 27), black=True); up(2, (9, 24), (13, 24), (13, 29), (16, 33), (17, 42), (13, 42), (12, 35), (10, 31), (9, 27), black=True); BLACK[33:, 12:18] = True
h.settle(); h.ridges = True; h.rocky |= BLACK & (h.ht > 0)
# ---- the ground.  In front of the wall it's glass; inside it's boots
of = lambda *ps: np.logical_or.reduce([C().area('#', *p) for p in ps]); way = lambda w, *p: C().run('#', w, *p)
burnt = of(((33, 14), (40, 14), (40, 16), (38, 18), (33, 18), (32, 16)), ((41, 23), (48, 23), (49, 27), (46, 29), (42, 28)), ((25, 23), (31, 23), (32, 27), (28, 28.4), (25, 27)), ((17, 11), (25, 11), (25, 15), (22, 16), (17, 15)), ((-2, 15.6), (2, 16), (4, 17.2), (2, 18), (-2, 18)), ((-2, 22), (3, 22), (5, 23), (2, 24.4), (-2, 24)))
road = way(4, (-3, 20), (6, 20), (14, 20), (24, 20.4), (36, 20), (46, 20), (59, 20)) | way(3, (36.5, 14), (36.5, 20)) | way(3, (4, 20), (3.6, 26), (5, 32), (8.6, 36), (8.6, 42)) | way(3, (28, 21), (28, 25)) | way(3, (45, 21), (45, 27), (46, 32)) | way(3, (47.5, 20), (47.5, 17))
glass = of(((0, 7), (4, 6), (7, 9), (7, 14), (4, 16), (0, 15)), ((0, 26), (2, 26), (2, 33), (0, 34)), ((5, 24), (8, 24), (8, 30), (6, 29)), ((1, 1), (6, 0), (7, 3), (3, 4)))
flat = h.ht == 0; GROUND = [('L_floorpatch_', burnt & flat), ('E_floorpatch_', road & flat), ('gd_floor_', glass & flat)]
h.flight(12, 16, 3, 2, 'basalt'); h.flight(12, 3, 3, 2, 'sand')
h.flight(46, 16, 3, 2, 'sand'); h.flight(44, 7, 3, 2, 'sand')
if not hasattr(h, 'plain'):
    h.plain, h.late0 = h.paint, h.late; _sa, _ba = rock('sand')['rock']['nw'], rock('basalt')['rock']['nw']
    def late(L):
        h.late0(L); st = {}
        for fam, m in GROUND:
            m = h.two(m); sh = shapes(m)
            for y, x in np.argwhere(m): t = K.P1('%s%02d' % (fam, sh[y, x])); st[y, x] = [t] if sh[y, x] == 0 else st.get((y, x), [int(L[0, y, x])]) + [t]
        for (y, x), t in st.items():
            if not h.cl[y, x]: L[:, y, x] = (t + [0, 0])[:3] if len(t) < 4 else [t[0], t[-2], t[-1]]
    def paint():
        o = h.plain()
        for z in range(3): m = BLACK & (o[z] >= _sa) & (o[z] < _sa + 48); o[z][m] += _ba - _sa
        return o
    h.late, h.paint = late, paint
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; S, A = rock('sand'), rock('basalt'); P1 = K.P1
cone = lambda f, *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(f['big'])]; rubble = lambda f, *at: [h.tile(f['heap'][k], (x, y)) for x, y, k in at]
# ---- the Dominar's tent, with the dune at its back and an avenue to its door
P(('wr_wartent', 34, 9), ('wr_ban_ash', 33, 10), ('wr_ban_ash', 39, 10), ('fw_brazier', 34, 15), ('fw_brazier', 38, 15), ('fw_brazier', 34, 17), ('fw_brazier', 38, 17), ('wr_rack', 32, 13), ('wr_rack', 40, 13))
# ---- the drill yard
P(('wr_tent_r', 19, 10), ('wr_tent_bone', 22, 11), ('wr_rack', 17, 14), ('wr_ban_ash', 18, 13), ('wr_ban_ash', 26, 13)); h.tile('wr_stakes', (26, 17), (27, 17))
# ---- the tents in the lee of the slump, and along the foot of the south arm: each one where there's a bit of shelter
P(('wr_tent_r', 28, 13), ('wr_tent_bone', 19, 29), ('wr_tent_r', 22, 30), ('wr_tent_r', 26, 29), ('wr_tent_bone', 30, 30), ('wr_tent_r', 34, 30), ('wr_tent_r', 38, 32), ('wr_tent_bone', 36, 26), ('wr_tent_r', 34, 23), ('wr_tent_r', 18, 23), ('hb_washline', 22, 27), ('hb_rugline2', 33, 27), ('pf_logbench', 36, 29), ('hb_barrel2', 25, 30))
# ---- the mess
P(('sh_campfire', 26, 25), ('hb_tables', 31, 26), ('hb_barrel2', 24, 23), ('hb_barrel2', 25, 22), ('hb_boxes2', 23, 24)); h.tile('wr_sacks', (32, 23), (22, 25))
# ---- the forge: a kiln of the same stuff as the wall
for i, t in enumerate((0, 1, 2, 8, 9, 10, 16, 5, 18)): h.tile(A['rock']['nw'] + t, (43 + i % 3, 22 + i // 3))
P(('fw_smoke_w', 44, 20), ('fw_brazier', 42, 25), ('wr_rack', 47, 23), ('wr_rack', 48, 23), ('cv_tools', 46, 25), ('fw_wood', 41, 28), ('hb_keg', 42, 24)); rubble(A, (41, 24, 0)  , (41, 26, 1))
# ---- the quartermaster, and the water
P(('hb_boxes', 49, 29), ('hb_boxes2', 51, 29), ('hb_crates4', 49, 32), ('hb_boxes', 44, 31), ('hb_barrels', 50, 34), ('hb_barrel2', 49, 34), ('hb_barrel2', 51, 34), ('hb_barrel2', 48, 34), ('wr_tent_r', 50, 24), ('wr_supply', 45, 29)); h.tile('wr_sacks', (47, 34)); h.tile('fw_pal_h', (47, 36), (48, 36), (49, 36))
# ---- the road out.  The barricade stands in the middle of it and the carts go round
P(('pf_barricade', 53, 20), ('pf_barricade', 53, 22), ('wr_ban_ash', 54, 15)); h.tile('wr_rut0', (55, 19), (53, 21)); h.tile('wr_rut1', (54, 19)); h.tile('wr_stakes', (52, 23))
# ---- the gate, and the wall over it
P(('wr_ban_ash', 8, 15), ('wr_ban_ash', 8, 21), ('fw_brazier', 17, 17), ('fw_brazier', 17, 22), ('wr_trebuchet', 11, 10), ('fw_brazier', 11, 14), ('wr_trebuchet', 10, 26), ('wr_ban_ash', 12, 23), ('fw_brazier', 13, 31)); rubble(A, (14, 9, 0), (11, 6, 1), (12, 29, 0))
# ---- the crest
P(('fw_brazier', 21, 2), ('wr_picket', 32, 3), ('wr_picket', 43, 10), ('wr_picket', 49, 11), ('wr_picket', 53, 13), ('wr_ban_ash', 41, 2), ('hb_barrel2', 44, 14), ('wr_tripod', 17, 2)); cone(S, (47, 5)); rubble(S, (50, 5, 0), (33, 5, 1))
# ---- the palisade on the other arm
h.tile('wr_pal_h', *[(x, 37) for x in (23, 24, 25, 26, 30, 31, 32, 33)], (34, 38), (35, 38), (36, 38)); h.tile('wr_pal_hb', (22, 38), (29, 37), (37, 39)); P(('wr_picket', 21, 38), ('wr_ban_ash', 33, 34))
# ---- out in front.  That's as far as anybody's got
P(('pf_signpost', 4, 16), ('wr_glasssled', 3, 10), ('wr_ban_ise_t', 6, 9), ('gd_spire', 0, 8), ('gd_shard0', 1, 12), ('gd_shard1', 5, 13), ('gd_shard0', 6, 26), ('gd_shard1', 0, 29), ('gd_shard0', 3, 0), ('wr_tower_wreck', 0, 23)); h.tile('gd_shard2', (2, 14), (7, 28), (1, 31), (5, 2)); h.tile('gd_sheen0', (2, 9), (5, 11)); h.tile('gd_crack0', (3, 13), (7, 25)); h.tile('gd_sheen1', (6, 28))
h.tile('wr_stakes', (7, 4), (7, 17), (8, 9), (6, 23), (5, 34), (10, 36), (11, 37), (2, 18)); h.tile('wr_ember0', (4, 5), (7, 31), (31, 18), (24, 18), (39, 29)); h.tile('wr_ember1', (2, 25), (20, 17), (43, 34), (30, 22)); h.tile('wr_bones0', (6, 32), (3, 7)); cone(S, (1, 36), (0, 34)); rubble(S, (5, 37, 0), (53, 33, 1), (54, 28, 0), (40, 35, 0))
h.tree('x_dead_char', 27, 37)
# ---------------- who lives here
L = h.life
L('TORKOAL', 8, 13, 'stands', face='right', why="firing the wall.  It's done this stretch four times and it can still hear a dull bit")
L('TORKOAL', 6, 25, 'stands', face='right', why='firing the other end of it.  They mean to meet at the gate')
L('HOUNDOOM', 15, 19, 'stands', face='left', why='gate guard.  Doing it properly')
L('HOUNDOUR', 15, 22, 'stands', face='right', why='gate guard.  Facing the wrong way, because the mess is that way')
L('CHARCADET', 20, 14, 'stands', face='right', why='stands in line')
L('CHARCADET', 20, 16, 'stands', face='right', why='stands in line')
L('CHARCADET', 21, 15, 'stands', face='down', why='has seen a beetle')
L('ARMAROUGE', 24, 15, 'stands', face='left', why='sergeant.  Has seen it see the beetle')
L('FUECOCO', 30, 24, 'stands', face='left', why='joins in with the marching song.  It only knows one word of it but it is the main word')
L('LITTEN', 25, 26, 'sleeps', why='as near the fire as you can get and still be a cat')
L('RAPIDASH', 48, 26, 'stands', face='left', why='next for shoes')
L('PONYTA', 49, 27, 'stands', face='left', why='next but one, and dreading it')
L('MAGMORTAR', 46, 27, 'stands', face='left', why='is the forge, really.  The kiln is just what it stands next to')
L('CAMERUPT', 45, 34, 'stands', face='right', why='carries the water.  Nobody in the legion has remarked on it')
L('SALAMENCE', 38, 3, 'sleeps', face='left', why='first one up gets the warm spot, and it is always first')
L('BAGON', 29, 6, 'stands', face='down', why='has worked out how high this is, and is going')
L('SHELGON', 24, 3, 'stands', face='right', why='went, last summer.  Has come to watch')
L('DRUDDIGON', 44, 12, 'sleeps', face='right', why='not chained.  There was a chain')
L('TALONFLAME', 30, 9, 'flies', path=[(14, 12), (12, 28), (30, 24), (48, 30), (46, 8)], face='left', why='carries the orders round.  Tent, gate, wall, stores, dragons, and back to the tent')
L('SALANDIT', 6, 30, 'bolts', face='left', why='just back from counting braziers.  There are nine')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
