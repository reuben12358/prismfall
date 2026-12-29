"""The Glassed Orchard (522), Pruett's.

One sentence: a wave came through here in one night and stopped, and the last breaker is still standing over the roof of the house.
The big thing: the wave.  Three breakers in a line, one behind the other, top middle, and everything they ran through: the ranks of trees dead straight, every tree of them glass, paler the nearer you get;
two long swells in the ground; and one ragged lane broken through the ranks from the house to the gate, where the people and the foal ran for it.
Who lives here: next to nobody, and that's the point after the road you came by.  A Natu that has been looking at the wave since it stopped.  Something with bright eyes behind the house.
Small places: the gate, where a row of red apple trees goes on as glass and a Lillipup won't put a foot over the line; the cart that didn't get out; the pond, hard as a plate; the yard with the breaker over it.
Heights: 0 the gate and the avenue, 2 the middle rows, 4 the house."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
WAIVE = {(0, 0)}                                                                                      # the one that sets the weather: nobody goes there
d = Canvas(44, 40, '.')
d.area('#', (34, 0), (44, 0), (44, 5), (40, 5), (36, 4), (34, 2))                                     # boughs fused shut, and a child's satchel behind them
# ---- under the ranks the frost lies blue; the lane from the house to the gate is white, because everything that stood in it went to powder
F = lambda *p: d.area('=', *p, on='.')
F((-1, -1), (13, -1), (13, 11), (18, 11), (17, 17), (12, 17), (-1, 17)); F((4, 27), (13, 27), (15, 29), (9, 34), (4, 34)); F((12, 18), (17, 19), (16, 25), (12, 25)); F((22, 22), (30, 19), (45, 16), (45, 30), (22, 30), (20, 26))
F((21, 32), (45, 32), (45, 41), (7, 41), (8, 37), (16, 35)); F((33, 11), (45, 7), (45, 12), (33, 14))
d.area('`', (-1, 27), (4, 27), (4, 41), (-1, 41))                                                    # the last of the green, up to the line and not a blade past it
d.area('+', (14, -1), (28, -1), (28, 9), (26, 12), (22, 12), (17, 9), (14, 9))                       # what the wave stood up out of
d.area('~', (3, 18), (8, 18), (11, 20), (10, 23), (5, 23), (2, 21))
COVER = d.text() + '''
1-4| 38 .
'''
KEY = {}
h = Sketch(44, 40, 52, rock('ice'), "0-39| 0", COVER, KEY, wood=['x_tree_glass'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf'), ('patch', 'wf_s'), ('patch', 'gd_ice_')], steps='ice', tall=8331, shade='s', hedge='glass', ground=10395)
# ---- two swells in the ground, two lines each
mass(h, 0, 1, (-1, -1), (45, -1), (45, 31), (36, 31), (36, 32), (21, 32), (21, 28), (12, 28), (12, 26), (4, 26), (4, 25), (-1, 25)); mass(h, 1, 1, (-1, -1), (45, -1), (45, 30), (35, 30), (35, 31), (22, 31), (22, 27), (13, 27), (13, 25), (5, 25), (5, 24), (-1, 24))
mass(h, 2, 1, (14, -1), (14, 10), (19, 10), (19, 14), (25, 14), (25, 17), (34, 17), (34, 16), (39, 16), (39, 14), (45, 14), (45, -1)); mass(h, 3, 1, (15, -1), (15, 9), (20, 9), (20, 13), (26, 13), (26, 16), (33, 16), (33, 15), (38, 15), (38, 13), (45, 13), (45, -1))
h.settle()
sheet = h.two(h.c == '+'); whole = shapes(sheet); line = h.roles()                                    # the sheet lies under the breakers, not over their feet
h.raws += [(z, int(x), int(y), K.P1('gd_ice_00') if z == 0 else 0) for y, x in np.argwhere(sheet & (whole == 0)) if (x, y) not in line for z in (0, 1)]
h.tile(4852, (3, 27)); h.tile(4853, *[(3, y) for y in range(28, 33)]); h.tile(5638, (0, 31), (1, 31))
h.flight(17, 26, 3, 2, 'ice'); h.flight(28, 15, 3, 2, 'ice')
# ---- the ranks: every three steps a tree, every five steps a row, off the map on every side
h.trees('nt_tree_red', (0, 28), (0, 33))
h.trees('x_tree_glass', (4, 28), (7, 28), (10, 28), (5, 33), (13, 33), (22, 33), (25, 33), (28, 33), (31, 33), (34, 33), (37, 33), (40, 33), (43, 33), (7, 38), (10, 38), (13, 38), (16, 38), (19, 38), (22, 38), (25, 38), (28, 38), (31, 38), (34, 38), (37, 38), (40, 38), (43, 38),
        (22, 28), (25, 28), (28, 28), (31, 28), (34, 28), (37, 28), (40, 28), (43, 28), (13, 23), (22, 23), (25, 23), (28, 23), (31, 23), (34, 23), (40, 23), (43, 23), (13, 18), (31, 18), (34, 18), (37, 18), (40, 18), (43, 18), (1, 14), (4, 14), (7, 14))
h.trees('x_tree_snow', (1, 9), (4, 9), (7, 9), (10, 9), (1, 4), (4, 4), (7, 4), (10, 4), (1, -1), (4, -1), (7, -1), (10, -1), (20, 15), (40, 10), (43, 10))
for n, x, y in (('kf_aframe', 28, 2), ('gd_wave', 14, 0), ('gd_wave', 18, 1), ('gd_wave', 22, 2),
                ('nr_col', 4, 33), ('nr_col', 4, 39), ('pf_wagon', 13, 30), ('cr_blue_e', 12, 31), ('cr_clear_c', 16, 31), ('cr_clear_e', 16, 29),                                             # the gate; the cart that didn't get out
                ('cr_teal_c', 11, 34), ('cr_teal_e', 16, 33), ('cr_teal_c', 20, 30), ('cr_teal_e', 17, 22), ('cr_teal_c', 20, 24), ('cr_clear_c', 16, 19), ('cr_clear_e', 21, 18), ('cr_clear_c', 26, 20), ('cr_clear_t', 28, 18),          # what is left of the trees in the lane
                ('gd_spire', 24, 8), ('cr_blue_t', 21, 6), ('cr_blue_e', 17, 6), ('cr_blue_c', 27, 7), ('cr_blue_e', 33, 1), ('cr_clear_t', 33, 5), ('cr_blue_c', 36, 6), ('cr_blue_e', 41, 6), ('gd_spire', 41, 4),
                ('hb_barrel2', 33, 7), ('pf_stonebench', 34, 8), ('pf_wlamp', 36, 11), ('cr_clear_c', 22, 10),
                ('nt_birch_h', 5, 16), ('cr_blue_e', 1, 19), ('cr_clear_c', 11, 23), ('cr_blue_c', 8, 17)): h.put(n, x, y)
for t, at in (('fw_crack0', ((9, 36), (14, 34), (18, 30), (18, 23), (24, 20), (29, 18))), ('fw_crack1', ((11, 35), (17, 32), (19, 21), (29, 13))), ('gd_sheen2', ((16, 1), (21, 8), (24, 1), (19, 0), (27, 3), (6, 20), (8, 21)))): h.tile(t, *at)
# ---- who lives here
L = h.life
L('LILLIPUP', 1, 35, face='right', why='will not put a foot over the line (not a Skwovet: the only one here is Biscuit)'); L('NATU', 32, 11, face='left', why='has been looking at the wave since it stopped'); L('SABLEYE', 35, 6, 'bolts', face='left', why='eats what it finds; there is a lot of it here')
L('SNOM', 8, 12, 'grazes', why='thinks it is snow'); L('SNOM', 36, 21, 'grazes', why='thinks so too')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
