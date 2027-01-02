"""Duneholt, the Aquifer Quarter (204).  The idea: the city is a bowl, and everybody's door looks down at the water.
The big thing: the Great Well.  It was dug square, six hundred years ago, and the whole quarter steps down to it: the upper town on the rock, the street of doors under that, then the pavement, then the stair.  Two rungs of that
stair are out of the water that never used to be.  On the shelf above it to the east the company has put a drill.
Where the water goes: a wheel lifts it out of the well over the rim into the canal, the canal goes under the lower bridge, a second wheel hands it on to the tea-house's mint.  What's left over does the garden in the corner, and there
isn't enough left over: the bed by the water is green, the next has gone to straw, and the last is bare earth.
Who's here: drovers' animals in the shade of the caravanserai, Skiddo at the mint, Pidove on the pavement, something in a teacup outside the tea-house, a Wooper that moved into a leak, Magnemite round the company's engine.
Small places: the table in the bay of the wall with a carpet under it.  Drill Nine, its fence, its flag.  The garden.  The alley of washing, between the archive and the tea-house.
0 the lower street, 2 the pavement, 3 the rim and the drill's shelf, 4 the street of doors, 5 to 7 the rock.
What it's built of: this is the end of the city that had water, so it's the end that had lime, and the walls are pale.  The archive is ochre because the Well-Keeper's pigment was paid for by the year.  The tea-house is mud, and hides it
behind the widest awning in Duneholt.
Nobody else has: the caravanserai.  Fourteen rooms, all of them on the cool side."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high.  Everything steps down to the Great Well.  2 the pavement round it; 3 the rim on the south where the canal runs, and the shelf the company's drilling on; 4 the street of doors; 5 to 7 the rock behind, and houses on that; 0 the way out below
U = Canvas(44, 36, '2')
e = lambda k, *p: U.area(k, *p)
e('3', (-2, 22), (5, 22), (5, 23), (10, 23), (10, 24), (23, 24), (23, 25), (28, 25), (28, 24), (31, 24), (31, 14), (46, 14), (46, 38), (-2, 38))                                            # the rim, and the shelf
e('3', (-2, -2), (46, -2), (46, 15), (28, 15), (28, 14), (23, 14), (23, 15), (11, 15), (11, 16), (-2, 16)); e('4', (-2, -2), (46, -2), (46, 14), (29, 14), (29, 13), (22, 13), (22, 14), (11, 14), (11, 15), (-2, 15))      # the street of doors, stepping back into a bay by the tea-house
e('5', (-2, -2), (46, -2), (46, 33), (41, 33), (41, 26), (42, 25), (42, 19), (41, 17), (41, 11), (40, 7), (39, 6), (28, 6), (26, 3), (22, 3), (21, 5), (15, 5), (14, 3), (8, 3), (7, 2), (3, 2), (2, 3), (-2, 3)); e('6', (-2, -2), (46, -2), (46, 32), (42, 32), (43, 22), (42, 17), (42, 10), (41, 6), (39, 5), (29, 5), (27, 2), (22, 2), (21, 4), (15, 4), (14, 2), (8, 2), (7, 1), (-2, 1))
e('7', (-2, -2), (46, -2), (46, 31), (43, 31), (44, 22), (43, 17), (43, 9), (42, 5), (39, 4), (30, 4), (28, 1), (22, 1), (21, 3), (15, 3), (14, 1), (8, 1), (7, 0), (-2, 0))
e('2', (-2, 33), (15, 33), (15, 31), (24, 31), (24, 30), (30, 30), (30, 26), (41, 26), (41, 34), (46, 34), (46, 38), (-2, 38)); e('1', (-2, 34), (15, 34), (15, 32), (24, 32), (24, 31), (31, 31), (31, 27), (41, 27), (41, 38), (-2, 38)); e('0', (-2, 35), (15, 35), (15, 33), (24, 33), (24, 32), (32, 32), (32, 28), (40, 28), (40, 38), (-2, 38))      # three lines down to the lower street
hts = U.g.astype(int)
# ---- what lies on it
d = Canvas(44, 36, '.')
Q = lambda *p: d.area('_', *p)
Q((-2, 4), (3, 4), (3, 3), (14, 3), (15, 5), (15, 13), (11, 13), (11, 7), (-2, 7)); Q((3, 12), (12, 12), (12, 14), (3, 14)); Q((14, 11), (40, 11), (40, 13), (29, 13), (29, 12), (21, 12), (21, 13), (14, 13)); Q((21, 8), (26, 8), (26, 12), (21, 12))                                     # the street of doors goes behind the caravanserai and out again by the archive
Q((-2, 16), (12, 16), (12, 15), (15, 15), (15, 16), (25, 16), (25, 14), (28, 14), (28, 16), (31, 16), (31, 19), (26, 19), (26, 25), (23, 25), (23, 24), (13, 24), (13, 20), (-2, 20))                                         # round the well
Q((16, 25), (27, 25), (27, 27), (22, 27), (22, 38), (18, 38), (18, 27), (16, 27)); Q((18, 33), (33, 33), (33, 28), (37, 28), (37, 33), (40, 33), (40, 38), (18, 38))
d.area('~', (17, 19), (23, 19), (23, 24), (17, 24))                                                                                                                      # the Great Well: dug square, six hundred years ago
d.area('~', (13, 25), (16, 25), (16, 27), (25, 27), (25, 26), (29, 26), (29, 29), (13, 29))                                                                              # the canal: over the rim by the wheel, under the lower bridge, into the garden
A = lambda k, *p: d.area(k, *p, on='.')
A('l', (10, 25), (12, 25), (12, 30), (9, 30), (9, 28), (10, 27)); A('w', (4, 25), (8, 25), (8, 28), (6, 29), (4, 29))                                         # mint, in beds, along the water
COVER = d.text(); DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
KEY = dict(l='tg_lime', w='tg_straw')
h = Sketch(44, 36, 56, rock('sand'), '0-35| 0', COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('street', 'warm')], steps='sand', shade='e', hedge='dry', ground=DIRT)
h.ht = hts; h.settle(); h.rocky |= h.ht >= 5
h.flight(12, 13, 3, 2, 'sand'); h.flight(26, 12, 2, 2, 'sand'); h.flight(36, 13, 3, 1, 'sand'); h.flight(24, 25, 2, 1, 'sand'); h.flight(7, 23, 2, 1, 'sand'); h.flight(18, 30, 4, 3, 'sand'); h.flight(34, 25, 3, 3, 'sand')
h.roads[0][1][11, 24:31] = True                                                                     # the street goes past the tea-house's front, under the awning
WAIVE = [(1, 0)]                                                                                    # The Deep-works' own clock: it has no place on the ground
st = [K.P1('st_chalk%d' % k) for k in range(3)]                                                     # two rungs of the old stair are out of the water already.  Nobody walks on them
h.raws += [q for y in (19, 20) for x in range(17, 23) for q in ((0, x, y, DIRT), (1, x, y, st[0 if x == 17 else 2 if x == 22 else 1]), (2, x, y, 505))]
sb = lambda x: K.P1('sb_w' if x == 18 else 'sb_e' if x == 21 else 'sb_m')
h.raws += [q for y in (27, 28) for x in range(18, 22) for q in ((1, x, y, sb(x)), (2, x, y, 0))]                                                                        # the lower stone bridge
put = lambda *q: [h.put(n, x, y) for n, x, y in q]
h.house('dp100', 7, 11); h.house('hg88', 18, 10); h.house('td4', 28, 10); h.knock = [(7, 11), (18, 10), (28, 10)]; h.put('dp99', 32, -3); h.put('dp100', 37, -4)                                          # the caravanserai, the archive, the tea-house; and the upper town, up on the rock
put(('eb_wheel0', 13, 23), ('eb_wheel1', 26, 24), ('pf_signpost', 5, 16), ('pf_signpost', 32, 27), ('fw_brazier', 16, 22), ('fw_brazier', 23, 22), ('pf_lantern', 15, 13), ('pf_lantern', 22, 31), ('mn_palm_big', 1, 10),
    ('mn_palm_big', 32, 8), ('mn_tea', 25, 14),                                           # tea in the shade of the wall
    ('hb_rugline', 21, 4), ('hb_washline', 24, 3), ('hb_boxes', 14, 11), ('hb_barrels', 2, 11),
    ('cv_frame', 37, 17), ('cv_frame', 37, 19), ('lm_gen', 40, 18), ('cv_pump', 39, 23), ('wr_supply', 34, 16), ('hb_barrel2', 36, 23), ('pf_barricade', 32, 16), ('pf_barricade', 32, 19), ('pf_barricade', 32, 24), ('lm_bannerlamp_w', 33, 22),       # Drill Nine
    ('cs_pool_b', 35, 7), ('wr_bonecart', 37, 9), ('wr_sacks', 34, 8), ('wr_sacks', 37, 7), ('hb_barrel2', 5, 21), ('hb_keg', 24, 26), ('pf_wagon', 4, 5), ('hb_keg', 7, 6), ('mn_palm_big', 22, 27), ('mn_palm_big', 27, 21), ('mn_palm_big', 16, 27), ('hb_crates4', 36, 31))
h.tile('cv_hole', (38, 21)); h.tile('cv_chain', (38, 18), (38, 19), (38, 20))
for n, x, y in (('nt_olive', 10, 30), ('x_tree_dry', 6, 25), ('x_dead_bone', 1, 26), ('x_dead_bone', 2, 30), ('x_tree_dry', 38, 30)): h.tree(n, x, y)
bed = np.zeros((36, 44), bool); bed[28:32, 4:8] = True; bs = shapes(bed, edge=False)                 # the last bed: turned over in the spring, and nothing came
h.raws += [(1, x, y, K.P1('E_floorpatch_%02d' % bs[y, x])) for y in range(29, 32) for x in range(4, 8) if h.c[y, x] == '.']
for j, row in enumerate(('nw n ne', 'sw s se')): [h.tile('mn_rugB_' + k, (23 + i, 14 + j)) for i, k in enumerate(row.split())]                                            # a carpet, a table, two cups
L = h.life
L('MUDSDALE', 4, 13, 'stands', face='right', why='unloaded, and standing in the only shade there is'); L('MUDBRAY', 6, 13, 'grazes', face='left', why='with her'); L('NUMEL', 1, 8, 'sleeps', face='right', why='asleep round the back, by the water jars')
L('SKIDDO', 9, 26, 'stands', face='right', why='at the mint, and nobody has noticed yet'); L('SKIDDO', 8, 29, 'stands', face='up', why='keeping a lookout for the one at the mint')
L('PIDOVE', 13, 17, 'bolts', face='right', why='pecking about on the pavement'); L('PIDOVE', 14, 18, 'bolts', face='left', why='pecking about on the pavement'); L('PIDOVE', 11, 18, 'bolts', face='down', why='pecking about on the pavement')
L('SINISTEA', 33, 11, 'stands', face='down', why='the tea-house keeps finding it on the tray'); L('WOOPER', 34, 7, 'stands', face='right', why='moved into the leak the day it appeared'); L('BALTOY', 16, 12, 'grazes', face='right', why='older than the ledgers, and turns up at the archive every morning')
L('SKITTY', 22, 9, 'sleeps', face='left', why='on the warm flags under the sail')
L('MAGNEMITE', 39, 16, 'flies', path=[(41, 18), (39, 22), (36, 18)], why='drawn to the engine like a moth'); L('MAGNEMITE', 40, 21, 'flies', path=[(36, 21), (37, 16), (41, 17)], face='left', why='the other one')
L('MACHOKE', 25, 23, 'walks', path=[(25, 17), (15, 17), (13, 17), (13, 12)], face='up', why='carries water up to the street of doors, two jars at a time')
L('BARBOACH', 24, 28, 'swims', path=[(27, 28), (23, 27)], face='right', why='came down out of the well when it was still full'); L('BARBOACH', 14, 27, 'swims', path=[(17, 28), (14, 26)], face='left', why='on the other side of the bridge from the other one')
L('SANDILE', 20, 34, 'stands', face='left', why='lying in the sun at the foot of the steps, where everyone has to walk round it'); L('TOEDSCOOL', 29, 35, 'walks', path=[(38, 34)], face='right', why='late for something')
L('RUFFLET', 30, 2, 'flies', path=[(24, 3), (18, 1), (34, 4)], face='left', why='up over the roofs of the upper town')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
