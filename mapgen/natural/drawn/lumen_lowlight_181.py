"""Lumen City: the Lowlight (181).

ONE SENTENCE   Everything the city upstairs has finished with comes down here first, the water included, and the Lowlight has hung lights over it and called it a street.
THE BIG THING  The Gutter: what the fountain and the garden stream turn into.  It comes out of a hole in the foot of the Spire's own wall and goes crooked through the whole district, over a drop, through Rook's
               court, under Market Row, over another, along the backs of the houses and off the edge.  Nobody planned the lanes; they're the ground the Gutter left.
WHO            Twelve people the city will be sorry about, and what lives with them: whatever sorts rubbish, whatever sleeps on a warm grating, whatever drinks out of a junction box, and every cat in Lumen.
SMALL PLACES   1. the patch of sun: it gets down here for twenty minutes a day, in one place, and there's a cherry on it and a bench and all the cats   2. the street that runs beside the Gutter with a rail, and
               the hole it comes out of   3. Rook's set, on the only carpet they could get   4. the back of the houses, washing over the water, and a raft somebody is in charge of   5. the lift
BUILT OF       What the city finished with.  Black flat-roofed boxes the company put up for the people who were building it, and never took down; tin lean-tos in the gaps; two brick houses older than either, boarded
               up; a block of flats with half its windows out that everybody says is condemned and everybody lives in.  And four lit signs, because somebody up there wanted somewhere to go that wasn't up there.
ITS OWN        The Golden Lamp: the grand hotel from before there was a Concourse.  It's still got every light on, and it's the first thing you see from the landing.
0 the air, 2 the Edge Walk, 4 Market Row and the court, 6 Shadow Row, 7 the landing."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
STEPS['marble'] = tuple(K.P1('lm_stair_' + e) for e in 'lmr')
d = Canvas(60, 44, '.'); A = lambda k, *p: d.area(k, *p); L_ = lambda w, *p: d.run('_', w, *p, off='~wv'); I = lambda w, *p: d.run('~', w, *p)
def B(k, x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = k
# ---- the wall the city stands on, and the hole in it
B('w', 0, 0, 59, 4); B('w', 23, 5, 24, 9); B('w', 28, 5, 29, 9); B('.', 0, 0, 8, 11); B('w', 0, 0, 1, 2)
# ---- the Gutter
B('~', 25, 5, 27, 13); B('~', 27, 13, 34, 14); B('~', 32, 15, 34, 29); B('~', 24, 29, 34, 30); B('~', 23, 29, 25, 41)
# ---- the lanes: setts where the carts go, brick for the rest
B('_', 0, 4, 6, 10); B('_', 2, 0, 4, 4); L_(3, (4, 9), (5, 13), (9, 13)); L_(2, (8, 12), (56, 12)); B('_', 22, 16, 31, 22); L_(3, (7, 13), (7, 26)); L_(2, (1, 25), (56, 25)); L_(3, (7, 26), (7, 38)); L_(2, (46, 12), (46, 38)); L_(2, (1, 38), (56, 38)); L_(2, (48, 5), (48, 12))
# ---- the one green place: the sun gets down to it for twenty minutes a day
A('`', (51, 17), (54, 16), (56, 17), (56, 21), (54, 22), (51, 21))
B('v', 57, 0, 59, 43); B('v', 0, 42, 59, 43)
COVER = d.text(); KEY = {}
BR = [K.P1('lm_low%d' % i) for i in range(4)]
h = Sketch(60, 44, 60, rock('slate'), "0-43| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), steps='slate', ground=[[BR[0], BR[1]], [BR[2], BR[0]]])
h.ridges = True; on = lambda k: np.isin(h.c, list(k))
edge(h, 7, (0, 14), (3, 11), (9, -1)); edge(h, 6, (0, 15), (10, 14), (25, 15), (36, 14), (43, 15)); edge(h, 5, (0, 16), (11, 15), (25, 16), (37, 15), (42, 16))
edge(h, 4, (0, 27), (12, 28), (21, 27), (36, 28), (43, 27)); edge(h, 3, (0, 28), (11, 29), (22, 28), (35, 29), (44, 28)); edge(h, 2, (0, 40)); edge(h, 1, (0, 41)); h.ht[:5, 9:] = 6; h.settle()
h.flight(3, 11, 3, 1, 'slate'); h.flight(6, 15, 3, 2, 'slate'); h.flight(22, 14, 2, 2, 'slate'); h.flight(45, 15, 2, 2, 'slate'); h.flight(6, 27, 3, 2, 'slate'); h.flight(45, 27, 2, 2, 'slate')
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
for y, x in np.argwhere(on('w')): ink(0, BR[0], (int(x), int(y))); ink(1, 'qy_f%dm%d' % (2 if y == 43 or h.c[y + 1, x] != 'w' else 1, (x + y) % 2), (int(x), int(y))); ink(2, 0, (int(x), int(y)))
for y, x in np.argwhere(on('v')): ink(0, 'lm_nadir%d' % ((x * 5 + y) % 3) if y == 43 else 'lm_deep%d' % ((x * 7 + y * 3) % 6), (int(x), int(y))); ink(1, 505 if x > 56 else 0, (int(x), int(y))); ink(2, 0, (int(x), int(y)))
for y, x in np.argwhere(on('_')): ink(0, 'lm_road%d' % ((x * 3 + y) % 2), (int(x), int(y)))
# ---- where it drops it's brown and it shines
WET = RC.vauto('pf', 'Cave Pool', 0)
for x, ys in ((32, (15, 16)), (33, (15, 16)), (34, (15, 16)), (32, (27, 28)), (33, (27, 28)), (34, (27, 28)), (23, (40, 41, 42, 43)), (24, (40, 41, 42, 43)), (25, (40, 41, 42, 43))):
    for y in ys: ink(0, WET, (x, y)); ink(1, 'cv_race%d' % ((x + y) % 2), (x, y)); ink(2, 505, (x, y))
# ---- the hole
for x in (25, 26, 27): ink(0, 'lm_deep0', (x, 3)); ink(1, 'lm_grate', (x, 3), (x, 4)); ink(0, 'lm_deep0', (x, 4)); ink(2, 505, (x, 3), (x, 4))
def deck(t, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.raws += [(0, x, y, h.water if d.g[y, x] == '~' else BR[0]), (1, x, y, K.P1(t)), (2, x, y, 0)]; h.clear(x, y, x, y)
deck('tb_stair_m', 24, 11, 28, 12); deck('bw_h', 31, 24, 35, 26); deck('tb_stair_m', 22, 37, 26, 38); deck('bw_v', 28, 29, 28, 30)
# ---- the houses.  The tall ones have their backs to the wall, where there was never any light to take; the low ones get what's left
for n, x, y in (('ap_gold', 12, 10), ('hg111', 17, 10), ('ap_brickb', 21, 10), ('dp73', 31, 10), ('hg110', 36, 10), ('ap_brickv', 42, 10), ('dp39', 44, 10), ('dp72', 53, 10),      # Shadow Row: the Golden Lamp, the arcade, the boxes
                ('dp39', 2, 23), ('ap_club', 10, 23), ('hg112', 15, 23), ('ap_casino', 39, 23),                                                                                    # Market Row: the music hall, the Rose
                ('hg111', 3, 36), ('dp39', 12, 36), ('ap_brickb', 19, 36), ('dp72', 31, 36), ('hg113', 42, 36), ('hg110', 49, 36), ('ap_brickv', 55, 36)): h.house(n, x, y)       # the Edge Walk
h.put('ap_stallhouse', 47, 18); h.put('ap_flatsruin', 35, 28)
SIGNS = {'Door plate %d' % n: at for n, at in {0: (12, 10), 1: (17, 10), 2: (21, 10), 3: (36, 10), 4: (31, 10), 5: (42, 10), 6: (44, 10), 7: (53, 10), 8: (11, 23), 9: (14, 23), 10: (39, 23), 11: (48, 23), 19: (2, 23),
                                               20: (3, 36), 12: (12, 36), 13: (19, 36), 14: (31, 36), 15: (37, 36), 16: (42, 36), 17: (49, 36), 18: (55, 36)}.items()}
h.knock = list(SIGNS.values())
h.put('lm_lift', 9, 29); h.put('lm_sdoor', 48, 3)
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- the wall: what's bolted to it
for x in [*range(9, 23), *range(30, 48), *range(49, 57)]: ink(2, 'lm_cable_h', (x, 1))
for x in (14, 22, 30, 41, 47, 55): ink(2, 'lm_cable_v', (x, 2), (x, 3), (x, 4))
ink(2, 'cv_sluice', (14, 1), (22, 1), (30, 1), (41, 1), (55, 1)); ink(2, 'cv_walllamp', (24, 3), (28, 3), (47, 3), (49, 3), (12, 3), (36, 3), (52, 3)); ink(2, 'rw_ivy0', (23, 7), (29, 6)); ink(2, 'rw_ivy1', (23, 8), (24, 5), (28, 7), (29, 7)); ink(2, 'pf_bill1', (29, 9)); ink(2, 'pf_bill3', (23, 9))
# ---- the landing: a soda stand, and the reason for it
P(('lm_stall_b', 4, 5), ('hb_keg', 7, 7), ('hb_boxes', 1, 5), ('cv_lamp_on', 2, 8), ('cv_lamp_on', 7, 8), ('lm_bench', 1, 10), ('hb_keg', 0, 11), ('hb_boxes', 0, 12), ('cv_lamp_on', 5, 1), ('lm_planter', 6, 2))
# ---- Shadow Row, that has a rail on one side and shops on the other
ink(2, 'qy_rail_m', *[(x, 13) for x in range(29, 34)]); ink(2, 'qy_rail_w', (28, 13)); ink(2, 'qy_rail_e', (34, 13))
P(('cv_lamp_on', 10, 12), ('cv_lamp_on', 20, 12), ('cv_lamp_on', 38, 12), ('cv_lamp_on', 52, 12), ('lm_cobbler', 14, 13), ('hb_barrel2', 40, 12), ('hb_barrel2', 41, 12), ('hb_boxes', 14, 9), ('lm_junk0', 49, 13), ('lm_junk3', 50, 13), ('lm_bench', 54, 13), ('hb_keg', 24, 10))
h.tile('lm_bulbs0', (12, 11), (30, 11), (41, 11), (54, 11)); h.tile('pf_lstring1', (13, 11), (31, 11), (42, 11), (55, 11), (22, 11)); h.tile('pf_lstring2', (14, 11), (32, 11), (43, 11), (19, 11)); h.tile('pf_lstring0', (15, 11), (33, 11), (44, 11), (20, 11))
P(('lm_washline', 16, 11), ('lm_washline', 35, 11), ('lm_washline', 50, 11))
# ---- the backs of things.  Nobody down here has a garden, so this is where the garden goes
P(('hb_washline', 15, 16), ('hb_barrel2', 20, 16), ('hb_barrel2', 19, 17), ('hb_boxes', 19, 20), ('lm_junk0', 20, 22), ('hb_keg', 19, 23), ('hb_washline', 38, 16), ('hb_barrel2', 43, 17), ('hb_boxes', 42, 17), ('hb_keg', 43, 22), ('lm_junk3', 44, 20), ('hb_boxes2', 35, 21),
  ('hb_washline', 2, 29), ('hb_keg', 1, 30), ('hb_washline', 12, 30), ('hb_barrel2', 17, 32), ('hb_barrel2', 16, 34), ('lm_junk0', 16, 36), ('hb_boxes', 15, 30), ('hb_washline', 40, 30), ('hb_barrel2', 43, 30), ('hb_shed', 49, 29), ('hb_barrel2', 51, 30), ('hb_washline', 53, 29), ('lm_junk3', 52, 33))
# ---- Rook's set
for x, y, k in ((27, 17, 'nw'), (28, 17, 'n'), (29, 17, 'ne'), (27, 18, 'sw'), (28, 18, 's'), (29, 18, 'se')): ink(1, 'lm_carpet_' + k, (x, y))
P(('lm_arclamp', 26, 16), ('lm_arclamp', 30, 19), ('lm_monitors', 22, 17), ('lm_couch', 24, 22), ('hb_boxes', 21, 21), ('lm_noodles', 29, 22)); h.tile('lm_cable_h', *[(x, 19) for x in range(23, 30)])
# ---- Market Row
P(('lm_stall_c', 18, 25), ('lm_stall_a', 27, 25), ('lm_stall_b', 37, 25), ('lm_stall_c', 49, 25), ('hb_boxes', 21, 25), ('hb_crates4', 41, 26), ('hb_barrel2', 5, 25), ('hb_barrel2', 52, 25), ('cv_lamp_on', 9, 25), ('cv_lamp_on', 24, 25), ('cv_lamp_on', 36, 23), ('cv_lamp_on', 44, 25), ('hb_keg', 30, 26), ('lm_junk1', 1, 26))
h.tile('pf_lstring0', (19, 24), (28, 24), (38, 24), (50, 24), (6, 24)); h.tile('pf_lstring1', (20, 24), (29, 24), (39, 24), (51, 24), (7, 24)); h.tile('pf_lstring2', (18, 24), (27, 24), (37, 24), (49, 24), (8, 24))
# ---- the patch of sun
h.tree('tr_pink', 53, 17); P(('lm_bench', 51, 21), ('lm_planter', 54, 22), ('hb_barrel2', 50, 16)); h.tile(5638, (52, 20)); h.tile(5650, (53, 21)); h.tile(5646, (55, 20)); h.tile(4941, (54, 21)); h.tile(4939, (52, 17))
# ---- the lift, and the queue there is when it's working
P(('cv_lamp_on', 11, 30), ('lm_bench', 9, 33), ('hb_boxes', 10, 35), ('lm_junk0', 11, 33), ('hb_barrel2', 8, 35)); h.tile('lm_bollard', (11, 32)); ink(0, 'lm_grate', (8, 31), (8, 32)); ink(1, 0, (8, 31), (8, 32))
# ---- behind the houses: washing over the water, a sofa with a view of it, the raft
P(('lm_washline', 23, 31), ('lm_washline', 23, 34), ('mn_sofa', 27, 34), ('lm_junk1', 27, 33), ('mn_rocking', 28, 32), ('hb_barrel2', 22, 30), ('hb_keg', 22, 33), ('lm_washline', 29, 30), ('cv_lamp_on', 26, 30))
deck('cv_raft_t', 23, 35, 24, 35); deck('cv_raft_b', 23, 36, 24, 36)
# ---- the Edge Walk
ink(2, 'qy_rail_m', *[(x, 40) for x in [*range(1, 22), *range(27, 56)]]); ink(2, 'qy_rail_e', (22, 40), (56, 40)); ink(2, 'qy_rail_w', (26, 40), (0, 40)); ink(2, 'qy_rail_m', (23, 39), (24, 39), (25, 39))
P(('cv_lamp_on', 5, 38), ('cv_lamp_on', 17, 38), ('cv_lamp_on', 28, 38), ('cv_lamp_on', 39, 38), ('cv_lamp_on', 51, 38), ('lm_bench', 9, 39), ('lm_bench', 31, 39), ('lm_viewer', 35, 38), ('lm_bench', 43, 39), ('hb_crates4', 14, 39), ('hb_boxes', 47, 38), ('hb_keg', 20, 39))
h.tile('pf_lstring1', (13, 37), (36, 37), (49, 37)); h.tile('pf_lstring0', (14, 37), (37, 37), (50, 37)); h.tile('pf_lstring2', (15, 37), (38, 37), (51, 37))
h.tile('lm_vent', (19, 13), (47, 26), (33, 39)); P(('lm_steam0', 19, 11), ('lm_steam1', 47, 24), ('lm_steam0', 33, 37))
# ---- the west side is shut but for the seven rows of the landing
ink(2, 'cv_walllamp', (1, 1)); h.tile('lm_bollard', (0, 3)); ink(1, 'qy_W0', *[(0, y) for y in (*range(24, 27), *range(29, 40))]); ink(2, 505, *[(0, y) for y in range(11, 42)])
# ---- who lives here
L = h.life
L('PURRLOIN', 52, 19, 'sleeps', face='left', why='in the sun. It has eleven minutes left'); L('GLAMEOW', 55, 21, 'sleeps', face='right', why='in the sun'); L('SKITTY', 51, 18, 'sleeps', face='right', why='in the sun'); L('LITTEN', 54, 19, 'stands', face='up', why='watching it go up the wall')
L('GRIMER', 26, 8, 'swims', [(26, 6), (26, 10)], face='down', why='goes up to the hole to see what has come'); L('TRUBBISH', 28, 10, 'stands', face='left', why='fishes out anything with a handle'); L('TYNAMO', 33, 20, 'swims', [(33, 23), (32, 18)], face='down', why='came down with the water from somewhere cleaner'); L('LOMBRE', 25, 32, 'swims', [(24, 30), (26, 29), (24, 33)], face='up', why="the raft's captain, or so it says")
L('LAMPENT', 18, 12, 'walks', [(9, 12), (22, 12)], face='left', why='does the lamps on Shadow Row at the same time every evening, and it is always evening'); L('LITWICK', 7, 13, 'stands', face='right', why='on the corner, for people coming down the steps out of the light')
L('JOLTIK', 42, 13, 'stands', face='up', why='on the box, drinking'); L('JOLTIK', 18, 13, 'stands', face='left', why='on the other box, drinking'); L('CHARJABUG', 34, 25, 'walks', [(43, 24)], face='right', why="Market Row's battery: takes the light to whoever's has gone out")
L('MORPEKO', 28, 23, 'stands', face='right', why='has its elbows on the noodle cart'); L('RATTATA_1', 17, 26, 'bolts', face='right', why="under the greengrocer's stall, with a radish"); L('HOUNDOUR', 27, 35, 'sleeps', face='left', why='the fire in the bucket is his and he lets people sit at it')
L('MACHOKE', 8, 33, 'stands', face='up', why='winds the lift when the power is down to a hum'); L('PANCHAM', 16, 38, 'stands', face='right', why='leader of a gang'); L('ZORUA', 18, 39, 'stands', face='left', why='is a different one of the gang every day')
L('ZUBAT', 38, 3, 'flies', [(24, 2), (12, 4), (30, 6), (50, 3)], face='left', why='lives behind the pipes'); L('NOIBAT', 40, 41, 'flies', [(20, 42), (6, 41), (30, 43), (54, 41)], face='left', why='the same one that you can see from the top of the city, but from here it has a face')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
