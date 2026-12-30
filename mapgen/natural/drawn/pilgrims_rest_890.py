"""Pilgrim's Rest (890).
1. What it is: one fire with the whole world sitting round it.  Seven kingdoms that can't share a border share a bank of snow with logs on it, because it's the last warm place before the climb.
2. The one big thing: the bowl.  The hill goes down in long bent steps to the fire, and the steps are what people sit on; and over the top of all of it the Crownwall, white, all the way across, with the one gap in it.
3. What they live on: whoever comes up the road.  Beds, soup, ribbons.  Everything on every line is somebody else's washing.
   Where everybody passes: the stair by the hostel.  Where the town gives up: the foot of the gap.  You go up with what you can carry, so that's where everything else has been left.
4. Small places: the hostel, that's had a roof added every time it filled up; the piano; the three stones the Keepers stand at; the boat a sea-captain wouldn't leave at the bottom; six tents, no two from the same place.
   The line from the Dominar's Toll (892) got here.  They've kept a place.
Heights: 0 the fire, 3 the hostel, 6 the foot of the wall, and then the wall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 48, 40
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); A = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- the foot of the wall
R((8, -1), (41, -1), (40, 11), (37, 12), (33, 13), (12, 13), (8, 11))
# ---- the hostel and the road
R((4, 22), (7, 23), (16, 17), (33, 16), (31, 23), (40, 23), (41, 18), (48, 18), (48, 25), (43, 28), (38, 29), (30, 27), (16, 27), (10, 28), (4, 28))
# ---- the bowl
R((3, 33), (8, 30), (16, 28), (30, 28), (39, 30), (45, 33), (45, 37), (43, 41), (30, 41), (14, 41), (5, 38))
r = lambda w, *p: d.run('_', w, *p, on='.')
r(5, (49, 21), (43, 21)); r(3, (44, 22), (40, 24), (30, 25), (9, 25)); r(4, (25, 25), (29, 21), (31, 18), (31, 11)); r(4, (25, 6), (25, 10)); r(3, (13, 25), (13, 31)); r(4, (34, 25), (34, 32)); r(3, (12, 10), (36, 10))
d.area('=', (17, 30), (28, 30), (32, 33), (31, 36), (27, 38), (18, 38), (14, 36), (14, 33), on='._'); r(3, (14, 32), (8, 34)); r(3, (32, 34), (40, 34))
COVER = d.text()
h = Sketch(W, H, 52, rock('chalk'), "0-39| 0", COVER, {}, wood=['sp:kspA', 'sp:kspB'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf'), ('patch', 'S_floorpatch_')], steps='chalk', tall=8331, shade='s', hedge='snow', ground=10395, ease=False)
h.ridges = True
# ---- the steps people sit on
edge(h, 3, (0, 31), (3, 29), (6, 27), (17, 26), (29, 27), (36, 28), (41, 29), (44, 31)); edge(h, 2, (0, 32), (2, 31), (5, 29), (7, 28), (18, 28), (28, 28), (36, 29), (40, 31), (43, 32)); edge(h, 1, (0, 34), (1, 33), (4, 31), (6, 30), (12, 29), (19, 30), (27, 29), (36, 30), (39, 32), (42, 33))
# ---- the foot of the wall
edge(h, 6, (0, 15), (12, 13), (18, 14), (26, 13), (39, 12), (43, 15)); edge(h, 5, (0, 17), (11, 14), (18, 15), (27, 14), (40, 13), (44, 16)); edge(h, 4, (0, 19), (10, 15), (18, 16), (28, 15), (41, 15), (45, 17))
# ---- the Crownwall
for n, p in ((7, [(-2, 14), (4, 12), (7, 9), (8, 6), (40, 6), (41, 9), (44, 12), (50, 14)]), (8, [(-2, 11), (3, 9), (7, 5), (16, 5), (24, 5), (41, 5), (45, 10), (50, 11)]), (9, [(-2, 7), (6, 4), (17, 4), (40, 4), (44, 7), (50, 8)]), (10, [(-2, 5), (8, 3), (20, 3), (39, 3), (46, 5), (50, 5)]), (11, [(-2, 3), (12, 2), (36, 2), (48, 3), (50, 3)]), (12, [(-2, 2), (14, 1), (34, 1), (50, 2)])): h.raise_(n, A((-2, -2), *p, (50, -2)))
h.settle(); h.rocky |= h.ht >= 8; h.wild &= ~h.rocky
h.flight(12, 27, 3, 3, 'chalk'); h.flight(32, 27, 4, 3, 'chalk'); h.flight(29, 13, 4, 3, 'chalk')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: [h.tree(n, x, y) for x, y in at]; P1 = K.P1
P(('ch_chalet_a', 15, 12), ('ch_chalet_b', 21, 11), ('ch_chalet_pc', 6, 16), ('wb_long', 18, 18), ('ch_chalet_shop', 31, 16))
h.raws += [(2, 22, 23, 505)]                                                                        # the hostel's full
# ---- the gap.  It was never cut; the wall split, once, and there's a wind out of it
DARK, FLOOR, ICE = P1('L_m3a'), P1('L_f1'), rock('chalk')['rock']
gap = [(x, y) for y, x0, x1 in ((0, 21, 26), (1, 22, 26), (2, 22, 25), (3, 23, 26), (4, 23, 25), (5, 24, 24)) for x in range(x0, x1 + 1)]; h.clear(23, 0, 25, 6)
h.raws += [(z, x, y, t) for x, y in gap for z, t in ((0, DARK), (1, 0), (2, 505))]; h.raws += [(0, 24, 5, FLOOR), (2, 24, 5, 0)]
h.raws += [(1, x, y, ICE[k]) for y in range(5) for x, k in ((min(a for a, b in gap if b == y) - 1, 'e'), (max(a for a, b in gap if b == y) + 1, 'w'))]
P(('cr_clear_t', 22, 4), ('cr_clear_e', 26, 4), ('lm_bannerlamp_w', 21, 6), ('lm_bannerlamp', 27, 6))
# ---- everything that got this far and no further
P(('mn_books2', 13, 6), ('mn_harp', 15, 7), ('mn_sheet_piano', 16, 7), ('mn_armour', 19, 6), ('mn_mirror', 12, 7), ('mn_sheet_tall', 20, 6), ('pf_wagon', 9, 7), ('fw_sled', 29, 7), ('fw_sled', 36, 6)); h.tile('mn_globe', (14, 9)); h.tile('mn_rocking', (19, 8)); h.tile('mn_gramophone', (28, 7)); h.tile('mn_hatboxes', (12, 9)); h.tile('mn_trunk', (11, 9), (30, 6)); h.tile('mn_umbrella', (11, 10)); h.tile('mn_trunk_open', (13, 10)); h.tile('fw_drift1', (17, 9), (10, 11), (37, 11)); h.tile('fw_drift0', (31, 11), (15, 11))
# ---- the three stones, and a Keeper to each
P(('pf_roadstone', 31, 7), ('fw_stone', 33, 7), ('pf_roadstone', 35, 7), ('mn_candelabra', 32, 8), ('mn_candelabra', 34, 8))
# ---- signs
P(('pf_signpost', 20, 9), ('pf_signpost', 41, 21), ('pf_signpost', 17, 22), ('fw_brazier', 28, 11), ('fw_brazier', 33, 11), ('fw_brazier', 11, 25), ('fw_brazier', 31, 25), ('fw_brazier', 36, 25))
# ---- the hostel's wood, its smoke, and everybody's washing
P(('fw_wood', 16, 21), ('fw_wood', 16, 20), ('fw_smoke_a', 25, 16), ('fw_smoke_w', 20, 16), ('hb_barrel2', 27, 20), ('fw_smoke_w', 18, 10), ('hb_washline', 3, 24), ('hb_rugline', 41, 25), ('hb_dyeline', 38, 25), ('hb_boxes', 40, 18), ('hb_barrel2', 30, 22), ('fw_wood', 4, 22))
# ---- the steps
P(('pf_logbench', 18, 27), ('pf_logbench', 21, 27), ('pf_logbench', 25, 27), ('pf_logbench', 21, 29), ('pf_logbench', 25, 29))
h.clear(17, 27, 28, 27); h.clear(19, 29, 26, 29)
# ---- the fire
P(('pf_beacon', 22, 31), ('sh_campfire', 20, 34), ('lm_junk1', 22, 34), ('fw_wood', 25, 31), ('fw_wood', 18, 31), ('pf_logbench', 21, 37), ('pf_logbench', 25, 36), ('pf_logbench', 17, 37))
h.tile('wr_ember0', (21, 32), (24, 33)); h.tile('wr_ember2', (24, 32), (20, 33))
# ---- stalls.  The one with the smoke is the one with the queue
P(('pf_stall0', 6, 31), ('pf_stall3', 28, 31), ('pf_stall2', 14, 31), ('pf_stall4', 38, 33), ('fw_smoke_a', 39, 31), ('fw_rack', 41, 33), ('wr_ban_ash', 36, 31), ('hb_boxes', 9, 31))
# ---- six tents, and a boat
P(('wr_tent_b', 8, 34), ('fw_boat_over', 11, 36), ('hb_rope', 14, 37), ('cv_lamp_on', 10, 37), ('wr_tent_bone', 29, 35), ('wr_tent_r', 37, 36), ('wr_tent_w', 33, 36), ('fw_ban_i', 7, 35), ('fw_ban_e', 36, 36), ('wr_ban_bone', 32, 35), ('hb_barrel2', 40, 36))
# ---- who got here.  The line from the Dominar's Toll, in the order it stood in; and whoever was here already
L = h.life
L('MUDSDALE', 19, 34, face='right', why="first in the line at the toll, first at the fire"); L('DUBWOOL', 18, 36, 'sleeps', face='right', why="second"); L('WOOLOO', 19, 36, face='right', why="with the second")
L('CAMERUPT', 26, 34, 'sleeps', face='left', why="from the bone sands.  Still carrying the water"); L('STANTLER', 24, 36, face='up', why="from Isenmar.  Still too warm"); L('DRIFBLIM', 25, 33, face='left', why="somebody's lantern, from behind the glass")
L('TORKOAL', 45, 22, 'walks', [(44, 22), (43, 22), (44, 22)], face='left', why="the back of the line")
L('CUBCHOO', 20, 27, face='down', why="the good seats: Isenmar"); L('SANDILE', 23, 27, face='down', why="next to it, Ossaria"); L('CHARCADET', 24, 27, face='down', why="Ashkaar.  They're not at war up here"); L('ESPURR', 27, 27, face='down', why="Antumbra, on the end, not blinking")
L('SEWADDLE', 23, 29, face='down', why="Elowen"); L('PAWMI', 24, 29, face='down', why="Zenith.  Keeps giving everybody shocks"); L('WOOPER', 20, 29, face='down', why="Nadir.  Hasn't seen a fire that wasn't a factory")
L('HYPNO', 24, 24, face='down', why="eighty bunks and forty snorers, and everybody sleeps"); L('KOMALA', 17, 24, 'sleeps', face='left', why="under the notices.  It's a queue of one")
L('CHATOT', 18, 9, face='up', why="does the last tune anybody played on it"); L('PANCHAM', 40, 35, 'bolts', face='up', why="paid for one skewer"); L('WINGULL', 13, 38, 'sleeps', face='left', why="Edda's.  Four hundred miles from the sea and still sleeps on the boat's lee side")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
