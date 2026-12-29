"""The Slag Mesa (801).  The idea: they tipped it off the edge for two hundred years, and one day the pile melted through.  The middle of the mesa's a pit of fire, wider than any bridge, so the
two halves of the middle step look at each other across it and you go round: over the top by the crane, or under by the camp.  The edges aren't cut rock, they're slag that ran and set:
round tongues, one over another.  0 the foot, 4 the step, 8 the tip."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(84, 56, '#'); R = lambda *p: d.area('.', *p)
# ---- the tip
R((8, 10), (13, 7), (24, 7), (33, 9), (46, 8), (52, 5), (56, -1), (62, -1), (66, 6), (73, 4), (79, 5), (81, 11), (80, 18), (72, 19), (62, 18), (52, 15), (42, 15), (34, 16), (26, 18), (12, 18), (8, 15))
# ---- the step, west of the fire and east of it
R((-1, 21), (12, 20), (18, 21), (28, 21), (33, 25), (35, 31), (32, 36), (20, 37), (6, 36), (-1, 34)); R((52, 24), (58, 20), (68, 21), (76, 21), (84, 21), (84, 34), (74, 36), (62, 37), (50, 36), (49, 31))
# ---- the foot
R((9, 44), (17, 41), (26, 40), (40, 41), (56, 40), (66, 41), (74, 42), (75, 49), (68, 53), (58, 54), (48, 53), (38, 53), (38, 57), (31, 57), (30, 53), (24, 54), (14, 54), (9, 50))
# ---- the fire
d.area('~', (37, 22), (45, 20), (51, 23), (52, 28), (48, 32), (46, 36), (39, 36), (35, 34), (36, 30), (34, 26))
d.area('%', (55, 1), (61, 1), (64, 5), (62, 9), (57, 11), (53, 9), (52, 5)); d.area('%', (12, 47), (18, 45), (23, 47), (22, 51), (16, 53), (11, 51))
# ---- the roads
d.run('_', 4, (-3, 28), (8, 28), (17, 27), (22, 23), (22, 14), (32, 13), (42, 12), (52, 13), (59, 14), (64, 14), (64, 22), (69, 26), (88, 26), off='~%'); d.run('_', 4, (20, 27), (26, 31), (26, 41), (30, 45), (34, 50), (34, 58), off='~%'); d.run('_', 4, (66, 26), (62, 30), (58, 34), (58, 41), (51, 44), (42, 45), (32, 46), off='~%')
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (9, 11), (13, 8), (22, 8), (20, 12), (18, 16), (11, 17), (8, 15)); G('b', (66, 7), (73, 5), (79, 6), (80, 11), (76, 12), (69, 11)); G('r', (67, 15), (74, 13), (80, 13), (79, 18), (70, 18)); G('b', (35, 9), (46, 9), (50, 8), (50, 10), (40, 10)); G('r', (0, 22), (12, 21), (17, 22), (17, 24), (8, 25), (0, 25)); G('b', (0, 31), (14, 32), (16, 35), (6, 35), (0, 34)); G('r', (25, 22), (28, 22), (32, 26), (33, 30), (30, 30), (24, 26))
G('b', (54, 23), (60, 21), (61, 26), (56, 29), (51, 32), (50, 29)); G('r', (64, 32), (72, 29), (83, 30), (83, 33), (72, 35), (62, 35)); G('b', (69, 22), (83, 22), (83, 23), (70, 23)); G('r', (36, 48), (46, 47), (54, 47), (54, 52), (46, 52), (37, 52)); G('b', (56, 46), (64, 43), (72, 43), (74, 48), (66, 52), (58, 52)); G('b', (19, 42), (24, 41), (26, 45), (20, 45)); G('r', (24, 48), (30, 49), (30, 52), (24, 53))
COVER = d.text()
KEY = dict(r='tg_rust', b='tg_ash')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(84, 56, 61, rock('night'), "0-55| 0", COVER, KEY, wood=['x_dead_char', 'x_pine_ash'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron')], steps='night', shade='e', hedge='ash', ground=G4, pond=('auto', 'Cave Pool', 'pf'))
E1 = ((0, 16), (3, 19), (10, 17), (20, 17), (25, 17), (27, 19), (30, 18), (33, 16), (38, 17), (45, 16), (50, 15), (53, 17), (56, 16), (61, 17), (67, 17), (69, 19), (75, 18), (77, 20), (82, 19))
E2 = ((0, 35), (4, 37), (13, 38), (18, 36), (29, 36), (31, 38), (35, 37), (37, 38), (46, 37), (50, 36), (61, 36), (64, 38), (72, 37), (74, 35), (78, 36))
for i in range(4): edge(h, 8 - i, *[(x, y + i) for x, y in E1]); edge(h, 4 - i, *[(x, y + i) for x, y in E2])
h.wild &= h.ht % 4 == 0; h.ridges = True; h.settle(); h.wet &= np.isin(h.c, ('~', '%')) & (h.ht % 4 == 0)
h.flight(20, 17, 4, 4, 'night'); h.flight(62, 17, 4, 4, 'night'); h.flight(24, 36, 4, 4, 'night'); h.flight(56, 36, 4, 4, 'night')
for n, x, y in (('pf_signpost', 6, 25), ('pf_signpost', 58, 25), ('pf_signpost', 79, 24), ('pf_signpost', 30, 53), ('lm_mast', 65, 9), ('lm_mast', 28, 8), ('lm_pylon', 74, 21), ('hb_crane', 36, 8), ('cv_cart', 45, 12), ('cv_cart', 27, 12), ('cv_cart', 57, 12), ('cv_cart', 33, 15), ('hb_crates4', 39, 9), ('lm_gen', 53, 30), ('hb_barrel2', 27, 51), ('hb_barrel2', 47, 11), ('hb_crates4', 40, 15) if 0 else ('hb_boxes', 41, 10), ('wr_tent_r', 24, 48),
                ('fw_brazier', 30, 49), ('fw_brazier', 19, 15), ('fw_brazier', 24, 15), ('fw_brazier', 61, 15), ('fw_brazier', 66, 15), ('fw_brazier', 23, 34), ('fw_brazier', 28, 34), ('fw_brazier', 55, 34), ('fw_brazier', 60, 34), ('fw_brazier', 37, 41), ('fw_brazier', 48, 41), 
                ('x_boulder_basalt', 50, 9), ('x_boulder_basalt', 10, 45), ('x_boulder_basalt', 60, 33), ('x_boulder_basalt', 51, 34), ('x_boulder_basalt', 34, 32), ('x_boulder_basalt', 1, 20), ('x_boulder_basalt', 52, 20)): h.put(n, x, y)
for x, y in ((15, 7), (3, 31), (71, 30), (43, 48), (72, 8), (61, 48), (12, 11), (70, 15), (57, 22), (27, 26), (10, 21), (67, 45), (50, 50), (79, 30), (33, 8), (20, 43)): h.tree('x_dead_char', x, y)
for x in range(22, 61): h.raws.append((2, x, 12, K.P1('cv_rail_h')))                                    # the tramway along the tip: loaded at the crane, tipped off the edge
# ---- who lives here
T_ = 'rides the hot air off the pit, round and round'
h.life('TALONFLAME', 38, 24, 'flies', [(48, 22), (50, 30), (42, 35), (35, 30)], why=T_); h.life('FLETCHINDER', 44, 34, 'flies', [(35, 31), (37, 23), (47, 21), (51, 28)], why=T_)
h.life('MAGCARGO', 52, 32, 'sleeps', why='as near the fire as the rock holds'); h.life('SLUGMA', 33, 30, 'grazes', why='it hatched here'); h.life('SLUGMA', 32, 32, 'grazes', why='it hatched here')
h.life('MACHOKE', 30, 11, 'walks', [(44, 11)], why='pushes the empties back along the tramway'); h.life('MEOWTH_2', 34, 14, 'stands', face='left', why='picks the good iron out of the tipped cart'); h.life('PERRSERKER', 36, 14, 'stands', face='left', why='takes it off the small one')
A_ = 'a line of them from the den to the burrow and back, carrying filings'
h.life('DURANT', 58, 47, 'walks', [(65, 47)], why=A_); h.life('DURANT', 60, 47, 'walks', [(65, 47), (57, 47)], why=A_); h.life('DURANT', 62, 47, 'walks', [(57, 47), (65, 47)], why=A_)
h.life('HIPPOWDON', 70, 9, 'sleeps', why='likes ash better than sand, it holds the heat'); h.life('MUDSDALE', 23, 52, 'stands', face='left', why='at the water with the pickers\' tent behind it'); h.life('WOOPER_1', 19, 45, 'bolts', why='sits on the bank until it sees you'); h.life('WOOPER_1', 10, 48, 'grazes', why='the pond is warm all year')
h.life('MAGNETON', 73, 25, 'flies', [(77, 21), (75, 26)], why='hangs about the pylon for what leaks out of it'); h.life('GARBODOR', 7, 23, 'sleeps', why='in the red grass under the tip, where it all used to land'); h.life('KROOKODILE', 80, 33, 'stands', face='left', why='watches the road from the long grass')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
