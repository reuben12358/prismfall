"""Copperdune (610).  The idea: the railway stopped here for water, and the town's been eating it ever since.
The big thing: the turntable.  It was dug to turn engines round, and nothing's come to be turned in thirty years, so the town turned itself round it instead.  Every way out of the middle is a line: five of them, and each one's been
eaten a bit further than the last.  The west one's whole, because the depot still uses it.  The siding ends in a dune with a carriage sticking out.  The Duneholt line has every other length gone.  The one to the salt flats is three
lengths and a stack of sleepers.  The south one goes straight into the smelter, and today it's that one's turn.
Where the water is: the pool the engines drank from, with the pump that filled the company's tower.
Who's here: Copperajah, who used to turn the table and still turns up; her calf.  Tinkatink after the brass on Car Nine.  Two Klink that fell out of something and live in the pit.  Machoke, who's the one lifting the rails, a Magby at the
kiln, caravan animals at the inn, and a Skarmory that thinks it's all for her nest.
Small places: Car Nine, half under the sand, with the foreman watching it.  The dining car, that the florist lives in.  The smelter, with the south line stacked outside.  The caravans' own corner, by the pool, that was here first.
0 the pit, 1 the town, 2 to 6 the sand.
What it's built of: two towns.  One's the railway's: a station with a tiled roof, all brick and slate, that came in pieces on the first train, and a round stone tower for the water.  The other's Ossaria's, mud and lime with a cloth out,
and it was here before and it'll be here after.
Nobody else has: the station.  The clock over the door stopped the same year the trains did, and the clerk still tells you you're early."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high.  The sand lies the way it lies all over the Brass Dunes, from the south-west to the north-east
U = Canvas(40, 36, '1')
e = lambda k, *p: U.area(k, *p)
e('2', (-2, -2), (17, -2), (15, 1), (12, 2), (3, 2), (2, 5), (2, 9), (4, 11), (7, 11.6), (8, 13), (8, 14), (6, 15), (3, 17), (-2, 17)); e('3', (-2, -2), (15, -2), (13, 1), (2, 1), (1, 4), (1, 9), (3, 12), (6, 12.6), (6, 13), (4, 14), (1, 16), (-2, 16)); e('4', (-2, -2), (11, -2), (9, 0), (1, 0), (0, 3), (-1, 15), (-2, 15))
e('2', (22, -2), (42, -2), (42, 17), (40, 16), (39, 13), (39, 10), (37, 9), (35, 6), (32, 5), (28, 5), (25, 3), (23, 1)); e('3', (24, -2), (42, -2), (42, 13), (40, 11), (40, 9), (38, 8), (36, 5), (33, 4), (29, 4), (26, 2)); e('4', (27, -2), (42, -2), (42, 9), (39, 7), (37, 4), (34, 3), (30, 3), (28, 1)); e('5', (31, -2), (42, -2), (42, 5), (40, 5), (38, 3), (35, 2), (32, 2))
e('2', (-2, 23), (1, 23), (2, 27), (3, 30), (6, 32), (11, 33.4), (17, 33.4), (22, 33.4), (25, 34), (32, 34), (36, 32.6), (38, 30), (38, 26), (40, 23), (42, 22), (42, 38), (-2, 38)); e('3', (-2, 26), (0, 26), (1, 29), (3, 32), (7, 33.4), (12, 34.4), (18, 34.4), (22, 34.4), (25, 35), (33, 35), (37, 33.6), (39, 31), (39, 27), (42, 24), (42, 38), (-2, 38)); e('4', (-2, 31), (1, 33), (5, 35), (10, 38), (-2, 38)); e('4', (20, 38), (26, 36), (34, 36), (38, 34.6), (40, 32), (40, 28), (42, 27), (42, 38)); e('5', (33, 38), (36, 36.6), (40, 34.6), (42, 32), (42, 38))
e('0', (18, 15), (22, 15), (24, 17), (24, 21), (22, 23), (18, 23), (16, 21), (16, 17))                                                                                   # the pit
hts = U.g.astype(int)
# ---- what lies on it
d = Canvas(40, 36, '.')
Q = lambda *p: d.area('_', *p)
Q((18, -2), (22, -2), (22, 12), (24, 12), (27, 14), (27, 18), (42, 18), (42, 21), (27, 21), (27, 24), (24, 26), (19, 26), (18, 24), (13, 22), (13, 21), (-2, 21), (-2, 18), (13, 18), (13, 15), (16, 12), (6, 12), (6, 10), (18, 10)); Q((28, 12), (31, 12), (31, 15), (30, 18), (26, 18))
d.area('.', (17, 14), (23, 14), (25, 16), (25, 22), (23, 24), (17, 24), (15, 22), (15, 16))
d.area('=', (20, 26), (23, 26), (23, 31), (36, 31), (36, 32), (33, 33), (22, 33), (20, 30)); d.area('=', (28, 24), (29, 24), (29, 31), (27, 31), (27, 25))                                # cinders
d.area('~', (13, 23), (15, 23), (18, 24), (19, 25), (18, 27), (15, 28), (12, 28), (11, 26), (12, 24))
A = lambda k, *p: d.area(k, *p, on='.')
A('l', (12, 28), (17, 27), (17, 28), (14, 29), (13, 31), (10, 31), (9, 28)); A('l', (10, 24), (12, 24), (11, 26), (11, 28), (9, 28)); A('w', (22, 1), (24, 3), (24, 6), (22, 6)); A('g', (33, 15), (36, 15), (36, 18), (33, 18)); A('p', (37, 15), (39, 15), (39, 18), (37, 18)); A('w', (1, 22), (5, 22), (5, 24), (3, 25))
COVER = d.text(); DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
KEY = dict(l='tg_lime', w='tg_straw', g='tg_gold', p='tg_pink')
h = Sketch(40, 36, 56, rock('sand'), '0-35| 0', COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('street', 'warm'), ('patch', 'E_floorpatch_')], steps='sand', shade='e', hedge='dry', ground=DIRT)
h.ht = hts; h.settle(); ro = h.roles(); P1 = K.P1
STONE = rock('grey')                                                                                 # the pit's lined, and floored with what came off fifty years of engines
h.raws += [(1, x, y, STONE['grass'][k]) for (x, y), k in ro.items() if 14 <= x <= 25 and 13 <= y <= 24 and not 17 <= y <= 20 and not (y == 23 and x in (19, 20))] + [(0, int(x), int(y), P1('E_floorpatch_00')) for y, x in np.argwhere(h.ht == 0) if not 17 <= y <= 20]
h.flight(19, 23, 2, 1, 'grey'); h.planks(15, 17, 24, 20, 'pier'); h.raws += [(1, x, 19, P1('cv_rail_h')) for x in range(15, 25)]
# ---- the five lines
Hz, V, NE, SW = 'cv_rail_h', 'cv_rail_v', 'cv_rail_ne', 'cv_rail_sw'
h.tile(Hz, *[(x, 19) for x in (2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 14)]); h.tile(Hz, (12, 13), (13, 13)); h.tile(SW, (14, 13)); h.tile(NE, (14, 14))                      # to the coast; the siding
h.tile(V, (20, 13), (20, 12), (20, 9), (20, 8), (20, 4), (20, 1)); h.tile(Hz, (25, 19), (26, 19), (27, 19)); h.tile(V, (21, 24), (21, 25), (21, 26))                      # to Duneholt; to the salt flats; into the smelter
T = K.STAMPS['lm_tram']; cut = lambda a, b: dict(T, w=b - a, layers=[[r[a:b] for r in l] for l in T['layers']]); K.STAMPS['cd_nine'] = cut(1, 5)
put = lambda *q: [h.put(n, x, y) for n, x, y in q]
h.house('dp38', 9, 9); h.house('ap_pcred', 29, 11)                                                    # the railway's: the station, and its tower
h.house('td5', 32, 30); h.house('dp99', 23, 30); h.house('hg85', 6, 25); DOORS = {(7, 25): (6, 25)}    # Ossaria's: the Bone-Exchange in its yard, the smelter's workshop, and somebody in the caravans' corner who's out
h.put('stt_tower_round', 14, 3); h.put('pillar_clay', 26, 26); h.put('fw_smoke_a', 26, 24)             # the smelter's flue
h.knock = [(30, 31), (34, 31), (35, 31), (36, 31)]                                                     # a yard wall is a wall all the way along
put(('cd_nine', 8, 12), ('pf_signpost', 13, 9), ('pf_signpost', 17, 17), ('pf_signpost', 27, 14), ('wr_tally', 24, 14), ('fw_stone', 15, 28), ('pf_pcsign', 26, 10),
    ('hb_crates4', 14, 10), ('hb_barrels', 17, 7), ('hb_wheelhouse', 10, 15), ('pf_sigpole', 5, 15), ('pf_sigpole', 23, 11), ('cv_lamp_on', 16, 15), ('cv_lamp_on', 24, 22),
    ('lm_tram', 34, 12), ('lm_planter', 34, 14), ('lm_planter', 37, 14), ('hb_boxes', 31, 16),
    ('hb_plank', 28, 17), ('hb_plank', 28, 21), ('cv_tools', 20, 28), ('hb_barrel', 28, 28), ('wr_bonecart', 28, 25), ('lm_junk0', 26, 24),
    ('pf_p_awning', 10, 21), ('cv_pump', 12, 28), ('wr_tent_r', 3, 26), ('wr_tent_bone', 5, 29), ('wr_firering', 7, 28), ('hb_rugline2', 11, 30), ('mn_tea', 9, 27),
    ('hb_boxes2', 35, 24), ('hb_barrel2', 37, 28), ('hb_keg', 29, 31))
for j, row in enumerate(('nw n ne', 'sw s se')): [h.tile('mn_rugR_' + k, (10 + i, 22 + j)) for i, k in enumerate(row.split())]                                            # the bone-trader's carpet, and his stock
h.tile('wr_bones0', (11, 23)); h.tile('wr_bones1', (10, 22), (12, 22))
for n, *at in (('wr_ripple0', (0, 18), (4, 19), (38, 19), (20, 6)), ('wr_ripple1', (1, 20), (5, 20), (33, 18), (19, 2)), ('wr_ripple2', (4, 18), (36, 20), (21, 11), (13, 12))): h.tile(n, *at)
for x, y in ((12, 25), (12, 27), (17, 25), (16, 27)): h.put('nt_reed1', x, y - 1)
for n, x, y in (('nt_lime', 9, 30), ('nt_olive', 17, 31), ('x_tree_dry', 15, 1), ('x_dead_bone', 37, 23), ('x_tree_dry', 1, 24)): h.tree(n, x, y)
L = h.life
L('COPPERAJAH', 26, 17, 'stands', face='left', why='used to push the table round.  Comes in every morning in case there is an engine'); L('CUFANT', 26, 21, 'grazes', face='left', why='her calf, who has never seen one')
L('KLINK', 21, 16, 'grazes', face='left', why='fell out of something in the pit and stayed'); L('KLINK', 19, 22, 'grazes', face='right', why='so did this one, out of something else')
L('TINKATINK', 13, 12, 'stands', face='left', why='has had the lamp off Car Nine already and is looking at the bumper'); L('ROLYCOLY', 16, 11, 'grazes', face='right', why='out of the depot coal, both of them'); L('ROLYCOLY', 17, 12, 'grazes', face='up', why='follows the other one')
L('MACHOKE', 20, 27, 'stands', face='right', why='lifting the south line, a length a day'); L('MAGBY', 25, 32, 'stands', face='up', why='keeps the kiln in')
L('MUDSDALE', 29, 33, 'stands', face='left', why='just in off the Rib Road, waiting for the ostler'); L('NUMEL', 34, 33, 'sleeps', face='left', why='in off the salt, and not going back today'); L('NUMEL', 36, 33, 'grazes', face='left', why='in off the salt')
L('CUTIEFLY', 34, 16, 'flies', path=[(38, 15), (36, 17), (33, 13)], face='right', why='raiding the marigolds, as usual')
L('CROAGUNK', 11, 27, 'sleeps', face='down', why='in the only wet grass for a day in any direction'); L('GOLDEEN', 15, 26, 'swims', path=[(14, 24), (16, 25)], face='left', why='nobody knows how she got here either')
L('RATTATA', 32, 21, 'bolts', face='left', why='in among the sleepers'); L('SKARMORY', 17, 6, 'flies', path=[(23, 2), (30, 8), (22, 14), (12, 6)], face='right', why='carrying it off a spike at a time.  There is a nest up the Rib Road made of nothing else')
L('SANDSHREW', 6, 17, 'stands', face='down', why='digs the west line out, every morning')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
