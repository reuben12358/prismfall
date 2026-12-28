"""The Looking-Glass Wood (752).  The idea: the west half and the east half are the same wood, drawn once and turned over: the same pools, the same stream, the same trees at the same steps, with
the seam down the middle where the veil hangs.  What's wrong with it is the colour, and that the road north on the far side doesn't go anywhere.  All on one level: a mirror's flat."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(42, 64, '#'); R = lambda *p: d.area('.', *p)
# ---- the west half
R((23, -2), (29, -2), (29, 7), (31, 14), (29, 21), (22, 22), (21, 14), (23, 6)); R((9, 13), (14, 10), (20, 12), (23, 16), (20, 21), (13, 21), (9, 18))
R((14, 18), (20, 18), (20, 23), (14, 23)); R((-1, 24), (10, 25), (18, 21), (26, 21), (28, 26), (42, 27), (42, 32), (27, 32), (24, 38), (16, 38), (12, 33), (6, 32), (-1, 32)); R((34, 17), (38, 15), (42, 15), (42, 22), (37, 22), (34, 20)); R((38, 9), (42, 4), (42, 16), (39, 14)); R((22, 34), (30, 38), (42, 36), (42, 44), (34, 42), (26, 42), (22, 39)); R((24, 41), (30, 41), (32, 46), (30, 51), (26, 50))
# ---- the two pools, one over the road and one under it, that show you each other's sky
d.area('~', (27, 24), (31, 23), (37, 24), (39, 25), (38, 28), (30, 28), (27, 27)); d.area('~', (28, 31), (36, 31), (39, 33), (38, 36), (33, 38), (28, 36), (26, 33))
# ---- the stream that runs uphill, with a tarn at each end of it
d.area('~', (5, 5), (12, 3), (17, 6), (16, 10), (9, 13), (4, 10)); d.run('~', 3, (6, 9), (4, 16), (6, 22), (5, 30), (8, 37), (13, 42), (16, 48)); d.area('~', (14, 45), (22, 46), (24, 52), (20, 57), (13, 56), (11, 50)); d.run('~', 3, (15, 54), (13, 68))
# ---- the road
d.run('_', 3, (26, -3), (26, 6), (27, 14), (25, 20), (24, 26), (22, 29), off='~'); d.run('_', 3, (-3, 28), (10, 28), (20, 29), (32, 29), (46, 29), off='~'); d.run('_', 2, (23, 29), (24, 36), (28, 40), (38, 39), (46, 39), off='~'); d.run('_', 2, (24, 22), (18, 18), (13, 16), off='~')
# ---- what grows: whatever it is, it's the wrong colour on the other side
G = lambda *p: d.area('v', *p, on='.')
G((9, 13), (14, 10), (19, 12), (18, 15), (10, 15)); G((14, 19), (22, 20), (20, 22), (14, 21)); G((10, 25), (18, 21), (22, 22), (22, 27), (12, 27)); G((0, 24), (3, 24), (3, 26), (0, 26)); G((9, 30), (21, 31), (22, 35), (17, 38), (12, 33)); G((28, 7), (31, 13), (30, 19), (28, 17)); G((28, 41), (31, 43), (31, 48), (28, 49)); G((30, 41), (42, 41), (42, 44), (34, 43)); G((34, 17), (37, 16), (38, 21), (35, 21)); G((25, 38), (34, 41), (27, 42)) if 0 else None
g = np.concatenate([d.g, d.g[:, ::-1]], 1); e = g[:, 42:]; e[e == 'v'] = 'z'                              # turned over
g[0:6, 54:62] = '#'; g[23:26, 39:46] = '#'; g[23:26, 41:44] = '.'; g[22, 38:46] = np.where(g[22, 38:46] == '~', '#', g[22, 38:46])                                                       # a road that stops, and the veil
g[33:35, 77:84] = '.'; g[30:35, 80:84] = '_'; g[28:33, 76:81] = np.where(g[28:33, 76:81] == '.', '_', g[28:33, 76:81])
g[21:28, 41:44] = np.where(g[21:28, 41:44] == '#', '.', g[21:28, 41:44]); g[22:26, 40] = '#'; g[22:26, 44] = '#'
full = Canvas(84, 64); full.g = g; COVER = full.text()
KEY = dict(v='tg_violet', z='tg_gold')
h = Sketch(84, 64, 53, rock('slate'), "0-63| 0", COVER, KEY, wood=['nt_tree_purp'] * 6 + ['nt_tree_blue'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate')
Y, X = np.mgrid[0:64, 0:84]; east = h.wild & (X >= 42); h.wild &= ~east; h.others = [(east, ['nt_tree_blue'] * 6 + ['nt_tree_purp'])]
h.planks(2, 27, 9, 29, 'pier'); h.planks(74, 30, 81, 33, 'pier') if False else h.planks(75, 27, 80, 33, 'pier')
TWIN = lambda n, x, y: (h.put(n, x, y), h.put(n, 84 - x - K.STAMPS[n]['w'], y))                         # everything twice
F = [4939, 4941, 5639]
for x0, y0, w, n in ((29, 26, 1, 1) if 0 else (18, 27, 3, 1), (30, 22, 1, 1) if 0 else (39, 17, 2, 1), (26, 45, 1, 3), (22, 24, 1, 2)):
    for y in range(y0, y0 + n):
        for x in range(x0, x0 + w): h.tile(F[(x * 2 + y) % 3], (x, y)); h.tile(F[(x * 2 + y) % 3], (83 - x, y))
for n, x, y in (('pf_wlamp', 28, 13), ('pf_wlamp', 22, 11), ('pf_wlamp', 22, 23), ('pf_wlamp', 26, 24) if 0 else ('pf_wlamp', 26, 17), ('pf_wlamp', 10, 25), ('pf_wlamp', 21, 31), ('pf_wlamp', 27, 37), ('pf_wlamp', 36, 40), ('nr_col', 38, 21), ('nr_col', 38, 16), ('pf_stonebench', 37, 13), ('nt_stump_big', 10, 17), ('nt_log', 17, 20), ('nt_log', 27, 47), ('hb_boat1', 31, 24), ('hb_boat2', 17, 50), ('hb_boat3', 9, 6), ('nt_reed1', 38, 25), ('nt_reed1', 28, 33), ('nt_reed1', 37, 35), ('nt_reed1', 5, 20), ('nt_reed1', 7, 34), ('nt_reed1', 13, 47), ('nt_reed1', 15, 8),
                ('x_boulder_slate', 29, 37), ('x_boulder_slate', 11, 31), ('x_boulder_slate', 19, 23), ('x_boulder_slate', 7, 23), ('x_boulder_slate', 22, 45), ('x_boulder_slate', 6, 12), ('x_boulder_violet', 12, 11), ('x_boulder_violet', 35, 38)): TWIN(n, x, y)
def twin(x, y): h.tree('nt_tree_purp', x, y); h.tree('nt_tree_blue', 81 - x, y)
for x, y in ((12, 13), (17, 25), (15, 33), (29, 10), (35, 18), (29, 44), (22, 8), (24, 43)): twin(x, y)
for n, x, y in (('pf_signpost', 28, 37), ('pf_roadstone', 45, 37), ('hb_barrel2', 53, 46), ('sh_campfire', 51, 49) if 0 else ('hb_boxes', 56, 49)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
