"""The Wired Wood (741).  The idea: two things cross here and neither looks at the other.  The wires go dead straight, north to south and west to east, a pylon every nine paces down a lane cut
one tree wide; the stream and the road go the way water and feet do.  Up on its bank there's an orchard planted in rows, for bees made of brass.  0 the stream's side, 4 the orchard."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(80, 84, '#'); R = lambda *p: d.area('.', *p)
# ---- in from Verdigris, and the first meeting of road and wire
R((-2, 13), (6, 11), (16, 11), (24, 14), (32, 17), (40, 18), (47, 20), (47, 27), (38, 28), (30, 27), (22, 24), (12, 23), (6, 26), (-2, 26)); R((22, 26), (31, 27), (34, 34), (42, 34), (44, 40), (40, 44), (26, 43), (22, 36))
# ---- the orchard's bank
R((50, 10), (60, 7), (71, 9), (74, 15), (74, 25), (64, 28), (62, 38), (55, 38), (54, 28), (49, 26))
# ---- the hollow in the west, and the wood's middle
R((9, 45), (18, 42), (28, 43), (40, 42), (52, 40), (62, 40), (72, 38), (77, 43), (75, 50), (64, 51), (52, 50), (44, 52), (44, 58), (38, 64), (32, 60), (32, 52), (24, 52), (24, 60), (20, 65), (10, 62), (8, 54)); R((38, 58), (48, 60), (60, 60), (62, 65), (52, 68), (40, 66))
# ---- south
R((22, 66), (34, 66), (42, 70), (45, 76), (43, 86), (32, 86), (31, 78), (24, 74))
# ---- the lanes: cut, not grown
d.g[0:76, 33:35] = np.where(d.g[0:76, 33:35] == '#', '.', d.g[0:76, 33:35]); d.g[44:47, 0:80] = np.where(d.g[44:47, 0:80] == '#', '.', d.g[44:47, 0:80])
# ---- the stream, with a pool in it where it turns
d.run('~', 3, (83, 28), (74, 31), (66, 33), (58, 36), (50, 36), (49, 40), (50, 47), (54, 53), (54, 57), (46, 61), (36, 65), (26, 67), (16, 66), (8, 69), (-3, 70), off=''); d.area('~', (44, 34), (52, 32), (58, 35), (57, 41), (50, 43), (45, 41))
# ---- the road
d.run('_', 4, (-3, 18), (8, 18), (18, 18), (26, 21), (28, 28), (27, 36), (24, 42), (21, 48), (21, 55), (25, 61), (30, 68), (36, 74), (38, 80), (38, 87), off='~'); d.run('_', 2, (27, 36), (38, 38), (46, 45), (56, 44), (70, 46), off='~'); d.run('_', 2, (58, 44), (59, 36), (60, 30), (60, 22), off='~'); d.run('_', 2, (31, 69), (40, 62), (48, 62), (58, 63), off='~') if False else d.run('_', 2, (37, 73), (42, 68), (48, 65), (58, 65), off='~')
# ---- what grows
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (0, 12), (8, 11), (16, 12), (14, 15), (0, 15)); G('"', (0, 22), (8, 22), (6, 26), (0, 26)); G('l', (10, 21), (20, 22), (24, 26), (14, 23)); G('v', (32, 17), (42, 18), (44, 21), (32, 21)); G('l', (31, 25), (46, 24), (46, 27), (36, 28)); G('v', (22, 27), (25, 28), (25, 38), (22, 36)); G('l', (33, 29), (38, 34), (42, 35), (42, 37), (32, 35)); G('v', (29, 39), (40, 41), (40, 44), (28, 43))
G('g', (64, 22), (74, 20), (73, 25), (65, 27)); G('g', (50, 20), (56, 21), (58, 27), (50, 26)); G('"', (10, 45), (18, 43), (18, 49), (10, 52)); G('v', (9, 53), (17, 52), (18, 58), (11, 61)); G('l', (24, 49), (32, 48), (32, 54), (24, 56)); G('v', (36, 47), (44, 47), (44, 57), (39, 60), (36, 55)); G('v', (62, 47), (76, 48), (74, 50), (64, 51)); G('l', (60, 40), (72, 39), (75, 43), (62, 43)); G('"', (50, 47), (60, 47), (60, 50), (54, 50))
G('l', (40, 59), (47, 60), (60, 60), (61, 62), (48, 62), (42, 61)); G('v', (23, 68), (28, 70), (32, 76), (27, 75)); G('"', (39, 71), (44, 74), (44, 82), (41, 82)); G('"', (32, 78), (35, 80), (35, 84), (32, 84))
COVER = d.text()
KEY = dict(v='tg_violet', g='tg_gold', l='tg_lime')
h = Sketch(80, 84, 53, rock('slate'), "0-83| 0", COVER, KEY, wood=['nt_teal_a', 'nt_teal_b', 'nt_teal_a'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate')
mass(h, 0, 4, (45, -4), (84, -4), (84, 25), (76, 29), (66, 31), (52, 31), (46, 28), (43, 20), (43, 6)); mass(h, 0, 3, (-4, -4), (18, -4), (16, 5), (8, 8), (-4, 9)); mass(h, 0, 3, (56, 88), (58, 76), (68, 70), (84, 66), (84, 88))
h.ridges = True; h.settle(); h.wet &= h.ht == 0
h.flight(59, 27, 2, 4, 'slate'); h.planks(23, 63, 30, 69, 'pier'); h.planks(46, 43, 53, 45, 'pier'); h.planks(58, 32, 61, 38, 'pier')
h.lay(741, 54, 8, 72, 20, only=['cv_lantern']); h.wild &= ~h.box(54, 8, 72, 21); h.cleared |= h.box(56, 9, 69, 20)
for x, y in ((52, 13), (52, 17), (52, 21), (71, 12), (71, 16), (71, 20)): h.tree('nt_blossom', x, y)      # the orchard, in rows
for y in (1, 10, 19, 28, 37, 46, 55): h.put('lm_pylon', 33, y)                                        # north to south
for x in (12, 24, 42, 54, 66, 74): h.put('lm_pylon', x, 44 if x > 20 else 46)                          # west to east
def tree(x, y): h.tree('nt_teal_a', x, y)
for x, y in ((3, 14), (13, 13), (39, 19), (39, 26), (24, 34), (34, 32), (15, 49), (13, 58), (28, 52), (41, 53), (66, 49), (66, 41), (55, 48), (54, 61), (26, 72), (42, 76)): tree(x, y)
for n, x, y in (('pf_signpost', 6, 15), ('pf_signpost', 34, 78), ('pf_signpost', 52, 23), ('hb_barrel2', 55, 21), ('lm_gen', 66, 19), ('pf_stonebench', 63, 24), ('hb_boxes', 41, 38), ('fw_wood', 71, 41), ('nt_log', 17, 56), ('nt_log', 68, 48), ('nt_stump_big', 11, 53), ('hb_boat1', 52, 36), ('hb_boat2', 44, 62), ('nt_reed1', 46, 37), ('nt_reed1', 56, 40), ('nt_reed1', 55, 55), ('nt_reed1', 35, 65), ('nt_reed1', 12, 67), ('nt_reed1', 70, 32),
                ('x_boulder_slate', 24, 30), ('x_boulder_slate', 41, 47), ('x_boulder_slate', 24, 57), ('x_boulder_slate', 21, 65), ('x_boulder_slate', 64, 33), ('x_boulder_slate', 8, 24), ('x_boulder_slate', 47, 40), ('x_boulder_slate', 60, 54), ('x_boulder_slate', 39, 67), ('x_boulder_slate', 49, 30),
                ('pf_wlamp', 21, 14), ('pf_wlamp', 25, 24), ('pf_wlamp', 31, 32) if 0 else ('pf_wlamp', 31, 35), ('pf_wlamp', 19, 44), ('pf_wlamp', 25, 47), ('pf_wlamp', 22, 60), ('pf_wlamp', 31, 60), ('pf_wlamp', 28, 71), ('pf_wlamp', 36, 78), ('pf_wlamp', 58, 24) if 0 else ('pf_wlamp', 61, 39), ('pf_wlamp', 11, 15), ('pf_wlamp', 45, 40)): h.put(n, x, y)
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
