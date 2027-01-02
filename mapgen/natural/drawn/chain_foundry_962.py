"""Aurelia, the Gilded Chain Foundry (962).  Inside the Glass; only somebody on the Ruin Route ever sees it.
1. What it is: everything in the foundry's alight and none of it's warm.  There's snow on the woodpile by the furnace.
2. The one big thing: the gold.  It comes out of the wall behind the furnace, runs down the whole east side past the King's chair, turns across the floor under the grate and ends in the pit on the west,
   where there's a man on his knees.  Both its banks are white.
3. Who lives here: the foundry's own hands, stopped where they stood on the day; and what's come in since for the cold.
4. Small places: the King's chair, set where the gold goes past his feet; the woodpile, and what's found it; the charcoal cart, one push from the furnace; the rack of three small bells, which were the patterns
   for the three in the town, and two that came out of the same sand; the brazier by the door, with rime round its foot.
Which way it fell: it hasn't.  This is the only room in Aurelia that's level, because in here it's still the day before.
Same rock as the city: slate for the cliff, the gold sandstone for what they built.
Art to ask for, and what stands in for each: the Chain, eighteen links round the crucible (eighteen gold slabs set in the floor); the crucible (the prism core); the King's rehearsal throne, its hands shut (a red chair);
the furnace mouth (the gold just comes out from under the wall).
Heights: 0 the floor and the gold, 2 the casting floor round the crucible, and the rock three lines over whatever it stands on; over the hoist the first line stands back for a ledge, and by the sand the top one runs out."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 36, 36; P1 = K.P1
d = Canvas(W, H, '#')
# ================ the hall, cut out of the cliff
d.area('.', (11, 4), (29, 4), (31, 6), (32, 8), (32, 24), (30, 26), (27, 27), (26, 30), (24, 32), (20, 33), (20, 35), (16, 35), (16, 33), (13, 32), (11, 30), (10, 28), (8, 27), (5, 26), (4, 24), (4, 15), (6, 13), (8, 12), (8, 7), (10, 5))
# ================ the casting floor, which they built
DAIS = Canvas(W, H, '.').area('#', (11, 4), (25, 4), (25, 15), (24, 16), (12, 16), (11, 15))
# ================ the gold
d.g[4:17, 25:27] = '~'; d.g[17:19, 13:27] = '~'; d.area('~', (9, 17), (14, 17), (14, 19), (13, 21), (12, 23), (10, 24), (8, 23), (8, 19), on='.')
# ================ paving on the casting floor; and the moulding sand, where the bells were made
d.g[4:14, 13:23] = '_'; d.area('=', (19, 20), (25, 20), (27, 23), (26, 28), (23, 30), (20, 30), (18, 27), (19, 23), on='.')
COVER = d.text()
G4 = [[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]]
h = Dyed(W, H, 61, rock('slate'), "0-35| 0", COVER, {}, water=('auto', 'Magma', 'pf'), roads=[('street', 'warm'), ('patch', 'S_floorpatch_')], steps='sand', shade='n', hedge='night', ground=G4, ease=False)
far = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
rock_ = d.g == '#'; stone = far(rock_); ix = ND.distance_transform_edt(rock_, return_distances=False, return_indices=True); base = np.where(DAIS, 2, 0)[ix[0], ix[1]]; lines = np.minimum(stone, 3)
SHELF = Canvas(W, H, '.').area('#', (0, 0), (13, 0), (12, 3), (9, 6), (7, 8), (7, 12), (0, 13)); lines[SHELF] = np.where(stone[SHELF] <= 2, 1, np.minimum(stone[SHELF] - 1, 3))          # over the hoist the first line stands back, and there's a ledge
LOW = Canvas(W, H, '.').area('#', (24, 27), (37, 21), (37, 37), (21, 37)); lines[LOW] = np.minimum(stone[LOW], 2)                                                        # and by the sand the top line runs out
h.ht[:] = 0; h.ht[DAIS] = 2; h.ht[rock_] = (base + lines)[rock_]; h.settle(); h.wild[:] = False; h.ridges = True; h.dyed = [(DAIS, 'sand')]
h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, max(0, (stone[y, x] - 2) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere(stone > 0)]            # the rock goes off into the dark
h.flight(16, 14, 4, 2, 'sand')
h.raws += [(1, x, y, P1('lm_grate')) for x in range(16, 20) for y in (17, 18)]
put = h.put
# ================ the crucible, and the Chain round it: eighteen
put('lm_core', 16, 6)
LINKS = [(15, 5), (16, 5), (17, 5), (18, 5), (19, 5), (19, 6), (19, 7), (19, 8), (19, 9), (19, 10), (18, 10), (17, 10), (16, 10), (15, 10), (15, 9), (15, 8), (15, 7), (15, 6)]; assert len(set(LINKS)) == 18
for x, y in LINKS: put('df_slab_y', x, y)
# ================ the two cradles.  By the first, the two they made before: one for the sea and one for the earth
put('lm_cradle_plate', 14, 11); put('lm_cradle_plate', 21, 11); put('df_slab_b', 13, 12); put('df_slab_r', 15, 12)
# ================ the King's chair, and the fire by the door
put('mn_chairR_down', 28, 17); put('fw_brazier', 14, 28)
# ================ the furnace end: the wood, and the track the charcoal comes up
put('fw_wood', 28, 5); put('fw_wood', 29, 6); put('fw_drift1', 30, 6); put('wr_sacks', 30, 23); put('wr_sacks', 31, 22); put('wr_sacks', 29, 23)
for y in range(8, 22): put('cv_rail_v', 31, y)
h.raws.append((2, 31, 12, P1('cv_cart')))
# ================ the west side: the hoist, and the stock
put('hb_crane', 8, 7); put('nt_boulder', 4, 16); put('sh_crates', 5, 14)
# ================ the bells
put('vb_rack', 21, 24); put('cv_tools', 20, 25)
# ================ by the pit: the water they quenched in, and the rods
put('hb_barrel2', 15, 22); put('hb_barrel2', 16, 23); put('wr_rack', 12, 25)
# ================ the white on the banks, a square at a time
for i, (x, y) in enumerate(((27, 5), (27, 9), (27, 12), (27, 14), (27, 15), (27, 18), (26, 19), (24, 19), (21, 19), (20, 19), (15, 19), (14, 20), (14, 21), (13, 22), (12, 24), (9, 24), (7, 22), (7, 18), (8, 16), (10, 16), (11, 16), (13, 16), (15, 16),
                           (20, 16), (22, 16), (13, 28), (15, 29), (14, 30), (28, 6), (30, 7))): put('wr_frost%d' % (i % 3), x, y)
# ================ sparks, which haven't come down
for n, x, y in (('wr_ember1', 28, 9), ('wr_ember0', 11, 16), ('wr_ember2', 15, 21)): put(n, x, y)
for x, y in ((25, 4), (25, 10), (25, 15), (20, 17), (13, 17), (10, 20)): put('pf_glow', x, y)
L = h.life
# ---- the foundry's own, stopped
L('MAGMAR', 27, 7, face='up', why='has its hands out to the furnace mouth, like anybody on a cold morning', turns=False)
L('CARKOL', 31, 13, face='up', why='pushing the charcoal up to the furnace; one push from moving it', turns=False); L('CARKOL', 30, 12, face='right', why='steadying the cart', turns=False)
L('MACHOKE', 9, 12, face='up', why="on the hoist's rope, and it hasn't let go", turns=False); L('MACHOKE', 10, 13, face='up', why='on the rope behind it', turns=False)
L('BRONZOR', 22, 27, face='up', why='came out of the same sand as the bells; waiting to be hung up with them', turns=False); L('BRONZOR', 24, 27, face='up', why='the same; nobody said it was something else', turns=False)
# ---- come since
L('FROSMOTH', 29, 7, face='up', why="the woodpile's the coldest thing in the foundry, and it's found it"); L('SNOM', 21, 20, 'grazes', why='eats the white off the bank of the gold'); L('SNOM', 23, 20, 'grazes', why='eats the white off the bank'); L('SNOM', 24, 21, 'grazes', why='behind the other two')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
