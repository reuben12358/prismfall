"""The Lift Galleries, under Cragholm (363).
1. What you'd tell a friend: they never took the pillars out, because the town's standing on them.  So there's a second town down there now, with nobody in it who's meant to exist, and a family living round every pillar.
2. The big thing: the pillars.  Blocks of red rock as big as a house, left in rows when everything between them was carried up in the cages; the hall goes on round them from one end of the map to the other.
   Whatever anybody has down here is tied to one, leant on one or lit by the lamp on one.
3. Who lives here: see the bottom of the file.
4. The small places: the door that was a wall, and the half of the wall they've burnt since; the bench under the one hooded lamp; the pot the two of them share, who'd be shooting at each other upstairs;
   the lamp room, forty lamps and two of them lit; the far end, where the red rock stops and the glass starts.
Heights: 6 where the cages land, 2 the gallery and the hall, 1 the lamp room, 0 the end, where it goes on to the Darkglass."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
z = Canvas(48, 54, '#'); Z = z.area
# ------------------------------------------------ where the cages land: a shelf over the gallery
Z('6', (10, 7), (12, 6), (36, 6), (38, 7), (38, 10), (36, 11), (10, 11))
# ------------------------------------------------ the gallery half-way, and the gap in it that used to be a wall
Z('2', (12, 16), (13, 15), (34, 15), (36, 16), (36, 19), (28, 19), (28, 18), (12, 18)); Z('2', (21, 18), (28, 18), (28, 25), (21, 25))
# ------------------------------------------------ the hall
Z('2', (3, 27), (5, 26), (11, 26), (12, 25), (45, 25), (46, 27), (46, 37), (45, 38), (37, 38), (36, 37), (17, 37), (13, 36), (12, 35), (5, 35), (3, 33))
# ---- and the pillars.  No two were left the same size: they took what they dared
for p in (((13, 26), (18, 26), (18, 29), (17, 29), (17, 30), (13, 30)), ((33, 27), (37, 27), (37, 28), (38, 28), (38, 31), (37, 31), (37, 32), (33, 32)), ((16, 32), (20, 32), (20, 36), (17, 36), (17, 35), (16, 35)), ((29, 33), (32, 33), (32, 36), (29, 36)), ((43, 31), (47, 31), (47, 36), (43, 36))): Z('#', *p)
# ------------------------------------------------ down to Bastian's, and down to the end
Z('2', (14, 37), (17, 37), (17, 39), (14, 39)); Z('1', (14, 40), (17, 40), (17, 44), (14, 44)); Z('1', (8, 44), (19, 44), (20, 45), (20, 50), (19, 51), (15, 51), (14, 50), (8, 50), (7, 49), (7, 45))
Z('2', (30, 37), (34, 37), (34, 39), (30, 39)); Z('0', (30, 41), (34, 41), (34, 44), (30, 44)); Z('0', (29, 43), (42, 43), (42, 45), (35, 45), (35, 50), (34, 51), (29, 51), (28, 50), (28, 44)); Z('0', (38, 45), (41, 45), (41, 54), (38, 54))
if '-z' in sys.argv: print('\n'.join('%02d %s' % (y, ''.join(r)) for y, r in enumerate(z.g))); sys.exit()
land = z.g != '#'; low = np.vectorize(lambda c: int(c) if c != '#' else 0)(z.g)
iy, ix = ND.distance_transform_edt(~land, return_indices=True)[1]; out = ND.distance_transform_cdt(np.pad(~land, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
d = Canvas(48, 54, '.'); A = d.area; R = d.run
R('_', 2, (32, 17.5), (27, 17.5), (26.5, 19.5), (25.5, 23), (23, 26), (21.5, 27))                                   # what slops out of the buckets between the well and the pot.  It goes round the door
A('~', (34, 16), (36, 16), (36, 19), (32, 19), (32, 18), (33, 17))                                                 # it comes through the roof at this end, and that's the well
R('=', 2, (32, 44), (32, 38), (31, 36.5), (28, 36.5))                                                               # and what they tread in from the far end
COVER = d.text()
F = lambda fam: [K.P1('%s_f%d' % (fam, i)) for i in range(4)]
h = Sketch(48, 54, 59, rock('rust'), "0-53| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), steps='rust', shade='e', hedge='dry', floor=F('L'), ground=[F('E')[:2], F('E')[2:]], roads=[('patch', 'cs_wet_'), ('patch', 'L_floorpatch_')])
h.ht = np.where(land, low, low[iy, ix] + np.minimum(out, 3)); h.settle(); h.ridges = True; h.rocky = ~land
flat = ~land & (ND.minimum_filter(np.pad(h.ht, 1, mode='edge'), size=3)[1:-1, 1:-1] >= h.ht)
for y, x in np.argwhere((out > 3) | (flat & (out > 2))): h.raws += [(0, int(x), int(y), K.P1('E_m%d%s' % (min(3, max(0, out[y, x] - 3)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))), (1, int(x), int(y), 0), (2, int(x), int(y), 0)]      # past the wall it's dark
h.flight(14, 11, 4, 4, 'rust'); h.flight(30, 11, 2, 4, 'rust'); h.flight(14, 39, 3, 1, 'rust'); h.flight(30, 39, 4, 2, 'rust')
P = h.put; T = h.tile
LIT = lambda *at: [h.raws.append((2, x, y, K.P1('cv_walllamp'))) for x, y in at]; OUT = lambda *at: [h.raws.append((2, x, y, K.P1('cv_walllamp_off'))) for x, y in at]
# ------------------------------------------------ the landing: the same three doors as at the top, and a deck to step out on
P('pf_minemouth', 23, 3); P('lm_lift', 20, 4); P('lm_lift', 26, 4); h.planks(19, 6, 29, 10)
P('lm_ladder', 11, 4)                                                                                               # the long way comes in here
LIT((13, 5), (16, 5), (18, 5), (29, 5), (32, 5), (35, 5)); P('cv_lamp_on', 18, 9); P('cv_lamp_on', 32, 9)
T('cv_rail_h', *[(x, 6) for x in range(30, 36)]); T('cv_rail_end', (36, 6)); T('cv_cart', (33, 6), (34, 6))            # the ore went up from this end.  Now it's what people couldn't leave behind
P('mn_trunk', 33, 8); P('wr_sacks', 34, 8); P('mn_hatboxes', 34, 9); P('mn_trunk_open', 35, 8); P('hb_barrel', 36, 7); P('mn_trunk', 36, 9)
P('nt_log', 16, 6)
# ------------------------------------------------ the gallery: Pip's board, the well, and the door
P('wr_tally', 19, 13); LIT((13, 14), (23, 14), (26, 14), (29, 14), (33, 14)); P('cv_lamp_on', 13, 14); P('cv_lamp_on', 32, 14)
P('cv_frame', 23, 17); T('wr_pal_h', (21, 18), (22, 18), (27, 18)); P('nt_log', 28, 18); P('cv_tools', 30, 18)         # the door that was a wall.  They've burnt the rest of the wall since, and everybody walks round it
P('hb_barrel', 32, 15); P('hb_keg', 33, 16); P('pf_logbench', 16, 17)
# ------------------------------------------------ the hall
LIT((15, 24), (18, 24), (31, 24), (36, 24), (39, 24), (42, 24), (5, 25), (10, 25), (15, 29), (35, 31), (18, 35), (30, 35))
P('lm_monitors', 29, 24); P('lm_gen', 33, 24); T('lm_cables', (31, 25), (32, 25))
P('wr_firering', 20, 26); P('hb_keg', 21, 25)                                                # the pot
T('mn_dt_w', (21, 30)); T('mn_dt_c', *[(x, 30) for x in range(22, 27)]); T('mn_dt_e', (27, 30))                       # the long table
for x in (22, 24, 26): h.raws.append((2, x, 30, K.P1('mn_dt_plate')))
P('mn_sheet_sofa', 15, 31); P('mn_trunk', 13, 30); P('wr_sacks', 14, 30); P('mn_mat', 13, 32)                         # round the first pillar
P('mn_mat', 17, 36); P('lm_washline', 20, 33); P('cv_post', 23, 32)                            # round the second, and their washing
P('mn_sheet_sofa', 29, 32); P('mn_hatboxes', 31, 32)
P('mn_mat', 34, 32); P('mn_trunk_open', 36, 32); P('lm_washline', 38, 30); P('cv_post', 41, 29)
P('hb_washline', 21, 35)
# ---- Larch's end
P('mn_sideboard2', 5, 27); P('cv_lamp_on', 4, 26); P('mn_trunk_open', 3, 28); P('mn_sheet_sofa', 4, 33); h.raws += [(2, 8, 24, K.P1('cv_chain')), (2, 8, 25, K.P1('cv_chain'))]
# ---- the Hollow's corner, the hospital, and the back seam
P('pf_lantern', 44, 25); P('mn_mat', 42, 26); P('hb_rope', 38, 29)
P('mn_sheet_sofa', 41, 32); P('mn_sheet_sofa', 41, 34); P('mn_table_s', 38, 34)
h.mouth(44, 35); h.knock = [(44, 35)]
# ------------------------------------------------ Bastian's: forty years of lamps, and the two he can't sleep without
P('cv_frame', 14, 42)
OUT(*[(x, y) for y in (41, 42, 43) for x in (8, 9, 10, 11, 12, 17, 18)])
for x, y in ((19, 45), (19, 47), (16, 45), (18, 46), (17, 47), (16, 48), (18, 48), (8, 49), (9, 49), (10, 49), (12, 49), (7, 47), (13, 48), (14, 46), (19, 49), (15, 50), (19, 50)): P('cv_lamp_off', x, y - 1)
P('mn_sheet_sofa', 8, 46); P('cv_lamp_on', 8, 44); P('cv_lamp_on', 9, 44); P('mn_tea', 10, 45); P('mn_trunk', 12, 44)
# ------------------------------------------------ the far end
P('cv_lamp_on', 30, 37); P('cv_lamp_on', 33, 37)
T('cv_rail_v', *[(39, y) for y in range(45, 54)]); T('cv_rail_sw', (39, 44)); T('cv_rail_h', *[(x, 44) for x in range(32, 39)]); T('cv_rail_end', (31, 44)); T('cv_cart', (33, 44))
for y in (45, 48, 51): P('cv_frame', 38, y)
for n, x, y in (('cr_purple_t', 28, 45), ('cr_grey_c', 28, 47), ('cr_purple_e', 28, 49), ('cr_grey_c', 30, 50), ('cr_blue_e', 31, 49), ('cr_purple_c', 34, 50), ('cr_grey_c', 34, 46)): P(n, x, y)
P('cv_tools', 31, 46); P('cv_lamp_off', 36, 43)
# ------------------------------------------------ who lives here
L = h.life
L('KLINK', 28, 6, 'stands', face='left', why="has moved into the east cage's winding gear, and is why it creaks")
L('GURDURR', 17, 7, 'stands', face='right', why='has a prop ready for every cot they ask for, and is waiting to be told where')
L('WOOPER', 34, 17, 'swims', [(35, 17), (34, 18)], why='likes the drip.  It gets filled into a bucket about once a day')
L('SANDSHREW', 18, 29, 'sleeps', why='came down the Dune road'); L('SANDSHREW_1', 19, 29, 'sleeps', why="came down off the ice.  Back to back with the other one, like the two at the pot")
L('SKWOVET', 27, 31, 'stands', face='up', why='knows which end of the table the bread comes out at')
L('WHISMUR', 27, 34, 'stands', face='left', why='has the squeezebox tune by heart, wrong notes and all')
L('SPINARAK', 40, 29, 'stands', face='left', why="holds the other end of Thistle's rope, and doesn't pull")
L('GARGANACL', 40, 34, 'stands', face='right', why="salts the scraped knees.  Nobody's asked it to and nobody's stopped it")
L('ROLYCOLY', 10, 47, 'sleeps', why='is the stove')
L('EXCADRILL', 29, 48, 'sleeps', why='went to sleep against the face the day they stopped cutting, with its claws still in')
L('CARBINK', 32, 48, 'stands', face='up', why='came out of the glass when it got quiet'); L('CARBINK', 33, 47, 'stands', face='left', why='came out after the first one')
L('SABLEYE', 35, 44, 'bolts', why='was at the lamp oil')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
