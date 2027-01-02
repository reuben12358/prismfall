"""Duneholt, the Sandgate (203).  The idea: every night the desert comes in at the gate, and every morning they carry it out again.
The big thing: the cleft.  The city's cut into the rock and this is the one crack in it, four lines of cliff either side and a street down the middle.  The dune has come up against it from the south-east, over the outer arch and
over the road, and has got as far as the wall.
Where the water is: it isn't.  The basin in the yard is the last place the city's water gets to.  It was brim-full last year; now there's a puddle in the middle of the mud, a rope round it, a guardhouse counting cups, and a queue.
Who's here: caravans.  Mudsdale and Mudbray waiting to drink, a Camerupt that has lain down and won't get up, Sandshrew hired to dig the road out, a Hippopotas that likes the sand where it is, and a Mandibuzz going round and round
over the queue, because you never know.
Small places: the two notices, one each side of the gate, each under its own flag: the Elector's, and the company's.  The basin.  The dig at the outer arch, with the sledge half loaded.  The waystation's oven side, where a Meowth is
waiting for a date to fall off the tray.
0 the yard, 1 to 4 the rock on one side and the dune on the other.
What it's built of: the gate is stone, and it's the only stone the desert hasn't had yet.  The rest is mud: a fort for the guard, with walls as thick as a cart is long, and a waystation with a blue cloth out over the yard, so the
animals get the shade before the people do.
Nobody else has: the fort.  It's for counting cups."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high.  First the rock the city is cut into, line by line
U = Canvas(40, 24, '0')
W = lambda k, *p: U.area(k, *p)
W('1', (-2, -2), (18, -2), (18, 3), (17, 5), (17, 11), (12, 11), (12, 8), (11, 5), (4, 5), (3, 7), (3, 10), (1, 13), (-2, 13)); W('1', (22, -2), (22, 4), (23, 6), (23, 11), (27, 11), (27, 7), (28, 5), (34, 5), (36, 6), (42, 6), (42, -2))
W('2', (-2, -2), (17, -2), (17, 3), (16, 5), (16, 10), (13, 10), (13, 7), (12, 4), (3, 4), (2, 6), (2, 9), (0, 11), (-2, 11)); W('2', (23, -2), (23, 4), (24, 6), (24, 10), (26, 10), (26, 6), (27, 4), (35, 4), (37, 5), (42, 5), (42, -2))
W('3', (-2, -2), (16, -2), (16, 3), (15, 5), (15, 9), (14, 9), (14, 6), (13, 3), (2, 3), (1, 5), (-1, 8), (-2, 8)); W('3', (24, -2), (24, 5), (26, 6), (26, 3), (42, 3), (42, -2))
W('4', (-2, -2), (15, -2), (15, 2), (1, 2), (-2, 4)); W('4', (26, -2), (26, 2), (42, 2), (42, -2))
# ---- then the sand: what came over the arch in the last storm, and the old drift in the corner
D = Canvas(40, 24, '0')
D.area('1', (37, 6), (37, 11), (35, 14), (33, 18), (30, 19), (28, 21), (25, 21), (23, 23), (23, 26), (42, 26), (42, 6)); D.area('2', (38, 7), (38, 11), (36, 15), (34, 20), (31, 21), (28, 23), (26, 24), (25, 26), (42, 26), (42, 7)); D.area('3', (39, 9), (39, 13), (38, 17), (36, 21), (33, 22), (30, 26), (42, 26), (42, 9))
D.area('1', (-2, 14), (1, 15), (1, 19), (3, 21), (8, 21), (12, 22), (16, 23), (16, 26), (-2, 26)); D.area('2', (-2, 18), (0, 19), (1, 22), (7, 22), (10, 24), (12, 26), (-2, 26))
wall, sand = U.g.astype(int), D.g.astype(int)
# ---- what lies on it
d = Canvas(40, 24, '.')
R = lambda *p, on=None: d.area('_', *p, on=on)
R((18, -2), (22, -2), (22, 17), (21, 18), (19, 18), (18, 17)); R((18, 22), (22, 22), (22, 26), (18, 26))                                                               # the street, and the end of it coming up again on the far side of the drift
R((5, 11), (9, 11), (9, 14), (15, 14), (15, 11), (24, 11), (25, 13), (25, 15), (23, 17), (13, 17), (10, 16), (6, 16), (5, 14)); R((24, 11), (32, 11), (32, 13), (30, 14), (24, 14))
d.area('~', (10, 12), (13, 12), (13, 14), (10, 14))                                                                  # the basin: how full it was, how full it is
A = lambda k, *p: d.area(k, *p, on='.')
A('w', (35, 8), (39, 8), (39, 13), (37, 14), (36, 11)); A('w', (28, 21), (32, 20), (33, 22), (29, 23)); A('w', (-1, 15), (1, 15), (1, 19), (-1, 20)); A('w', (4, 21), (9, 22), (9, 23), (4, 23)); A('w', (37, 17), (40, 16), (40, 20), (37, 20))
COVER = d.text()
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
KEY = dict(w='tg_straw')
h = Sketch(40, 24, 56, rock('sand'), '0-23| 0', COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('street', 'warm')], steps='sand', shade='e', hedge='dry', ground=DIRT)
h.ht = np.maximum(wall, sand); h.ht[3, 25] -= 1; h.settle(); h.wet &= h.ht == 0; h.rocky |= (wall > 0) & (wall > sand) | (wall > 1)
mud = np.zeros((24, 40), bool); mud[11:15, 9:15] = True; sm = shapes(mud, edge=False)                                                                    # the floor of the basin, bare to the coping
h.raws += [(0, x, y, K.P1('E_floorpatch_%02d' % sm[y, x])) if h.c[y, x] == '~' else (1, x, y, K.P1('E_floorpatch_%02d' % sm[y, x])) for x in range(9, 15) for y in range(11, 15)]
put = lambda *q: [h.put(n, x, y) for n, x, y in q]
h.house('td10', 7, 10); h.house('td1', 30, 10); h.knock = [(7, 10), (30, 10)]                            # the guard; the waystation
for i, c in enumerate((0, 1, 2, 2, 3, 4)):                                                             # the Sandgate, across the mouth of the cleft
    for y, p in ((6, ('stt_bridge_land', 0, 0)), (7, ('stt_arch_wide', c, 0)), (8, ('stt_arch_wide', c, 1)), (9, ('stt_arch_wide', c, 2))): h.raws.append((2, 17 + i, y, max(l[p[2]][p[1]] for l in K.STAMPS[p[0]]['layers'])))
put(('pf_signpost', 16, 10), ('wr_ban_bone', 14, 8), ('pf_signpost', 23, 10), ('lm_bannerlamp_w', 25, 9), ('fw_brazier', 17, 10), ('fw_brazier', 22, 10),                 # two notices, two flags
    ('pf_barricade', 9, 15), ('pf_barricade', 13, 14), ('hb_barrels', 12, 10), ('hb_barrel', 4, 11), ('pf_p_awning', 17, 1), ('pf_p_awning', 20, 1), ('lm_washline', 17, 3), ('lm_washline', 20, 3),                                                                     # the rope round the puddle; the guard's own barrels
    ('nr_col', 16, 20), ('nr_col', 23, 20), ('nr_colfall', 24, 18), ('pf_sledge', 25, 17), ('wr_sandbags', 27, 17), ('wr_sandbags', 28, 17),        # the outer arch, and the dig
    ('pf_wagon', 28, 14), ('wr_supply', 31, 14), ('hb_rugline', 9, 17), ('wr_tent_bone', 5, 17), ('wr_firering', 9, 20), ('hb_keg', 27, 11), ('wr_sacks', 32, 11),
    ('x_boulder_sandstone', 26, 9), ('hb_barrel2', 32, 12), ('x_boulder_sandstone', 34, 13), ('wr_stakes', 2, 17), ('mn_tea', 13, 20))
h.tree('x_dead_bone', 34, 14); h.tree('x_dead_bone', 0, 16)
for j, row in enumerate(('nw n ne', 'w c e', 'sw s se')): [h.tile('mn_rugR_' + k, (12 + i, 19 + j)) for i, k in enumerate(row.split())]                       # the caravan-mother's own carpet, put down on the sand with the tea on it
for n, *at in (('wr_ripple0', (18, 18), (21, 20), (8, 20), (33, 21)), ('wr_ripple1', (20, 19), (18, 21), (36, 17), (7, 21)), ('wr_ripple2', (19, 20), (21, 18), (15, 22), (26, 21)), ('wr_rut0', (19, 21), (20, 21)), ('wr_rut1', (23, 18), (22, 18))): h.tile(n, *at)
L = h.life
L('MUDSDALE', 13, 15, 'stands', face='up', why='next in the queue for the basin, and knows it'); L('MUDBRAY', 14, 16, 'stands', face='left', why='behind its mother in the queue'); L('PHANPY', 12, 16, 'stands', face='right', why='has pushed in')
L('CAMERUPT', 28, 18, 'sleeps', face='left', why='lay down behind the sandbags at noon and is not getting up for anybody'); L('NUMEL', 30, 17, 'grazes', face='left', why='its calf, bored')
L('SANDSHREW', 25, 20, 'stands', face='left', why='hired by the day to dig out the arch'); L('SANDSHREW', 24, 19, 'stands', face='down', why='hired by the day to dig out the arch'); L('MACHOP', 23, 18, 'walks', path=[(27, 15)], face='right', why='carries the sand off, a sledge at a time')
L('HIPPOPOTAS', 17, 20, 'sleeps', face='right', why='likes the sand where it is')
L('MEOWTH', 28, 11, 'stands', face='up', why='waiting for a date to fall off the oven tray'); L('GROWLITHE', 25, 14, 'stands', face='left', why='the gate guard brings her to work')
L('MANDIBUZZ', 12, 9, 'flies', path=[(16, 13), (11, 17), (7, 12)], face='right', why='going round and round over the queue, because you never know')
L('HELIOPTILE', 7, 13, 'stands', face='down', why='charging up on the hot stone in front of the guardhouse')
h.raws += [(1, x, 0, 27489) for x in (*range(0, 14), *range(27, 40))] + [(1, 14, 0, 27490), (1, 26, 0, 27488)] + [(2, x, 0, 505) for x in (*range(1, 15), *range(26, 40))]         # the back of it: there's lower ground behind, but it's on the other map
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
