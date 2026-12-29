"""The Looking-Glass Wood (752).  The idea: the west half and the east half are the same wood, drawn once and turned over: the same pools, the same stream, the same trees at the same steps, with
the seam down the middle where the veil hangs.  What's wrong with it is the colour, and that the road north on the far side doesn't go anywhere.  All on one level: a mirror's flat.

Who lives here: everybody, twice, and each of them the wrong way round: Shellos pink on this bank and blue on that, a Meowstic going up the road as the other goes up the other, a Zangoose and a
Seviper who've each decided the other's a reflection.  And one that doesn't match.
The small places: the tea table, laid for a dozen on the far side and bare with one chair on this; the road that stops, and the looking-glass somebody stood at the end of it; and the halt in the
trees, two platforms and no line, with a stationmaster at only one of them."""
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
G((8, 13), (14, 10), (18, 12), (16, 15), (10, 15)); G((14, 19), (22, 20), (20, 22), (14, 21)); G((10, 25), (18, 21), (22, 22), (20, 25), (14, 27)); G((0, 24), (3, 24), (3, 26), (0, 26)); G((9, 30), (18, 31), (22, 33), (21, 36), (17, 38), (12, 33)); G((27, 5), (30, 9), (31, 14), (30, 19), (28, 15)); G((28, 41), (32, 43), (32, 46), (29, 45)); G((31, 41), (42, 40), (42, 43), (35, 43)); G((34, 17), (37, 16), (38, 20), (35, 21)); G((38, 9), (40, 6), (42, 5), (42, 8), (40, 11)); G((23, 38), (26, 41), (24, 43), (22, 41))
g = np.concatenate([d.g, d.g[:, ::-1]], 1); e = g[:, 42:]; e[e == 'v'] = 'z'                              # turned over
g[0:6, 54:62] = '#'; g[23:26, 39:46] = '#'; g[23:26, 41:44] = '.'; g[22, 38:46] = np.where(g[22, 38:46] == '~', '#', g[22, 38:46])                                                       # a road that stops, and the veil
g[33:35, 77:84] = '.'; g[30:35, 80:84] = '_'; g[28:33, 76:81] = np.where(g[28:33, 76:81] == '.', '_', g[28:33, 76:81])
g[21:28, 41:44] = np.where(g[21:28, 41:44] == '#', '.', g[21:28, 41:44]); g[22:26, 40] = '#'; g[22:26, 44] = '#'
full = Canvas(84, 64); full.g = g; COVER = full.text()
KEY = dict(v='tg_violet', z='tg_gold')
h = Sketch(84, 64, 53, rock('slate'), "0-63| 0", COVER, KEY, wood=['nt_tree_purp'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate')
Y, X = np.mgrid[0:64, 0:84]; east = h.wild & (X >= 42); h.wild &= ~east; h.others = [(east, ['nt_tree_blue'])]
h.planks(2, 27, 9, 29, 'pier'); h.planks(75, 27, 80, 33, 'pier')
TWIN = lambda n, x, y: (h.put(n, x, y), h.put(n, 84 - x - K.STAMPS[n]['w'], y))                         # everything twice
def TILE(t, *at):
    for x, y in at: h.tile(t, (x, y), (83 - x, y))
# ---- flowers, in the same beds
TILE(4939, (18, 27), (22, 25), (39, 18), (26, 38)); TILE(4941, (19, 27), (22, 24), (40, 17)); TILE(5639, (20, 27), (39, 17))
# ---- in and round the water: reeds, stones, a boat for the angler and a boat for nobody
for n, x, y in (('hb_boat1', 28, 25), ('nt_reed1', 38, 25), ('nt_reed1', 37, 24), ('nt_reed1', 28, 33), ('nt_reed1', 37, 35), ('nt_reed1', 5, 20), ('nt_reed1', 7, 34), ('nt_reed1', 13, 47), ('nt_reed1', 14, 47), ('nt_reed1', 15, 8), ('nt_reed1', 14, 9),
                ('x_boulder_slate', 29, 37), ('x_boulder_slate', 7, 23), ('x_boulder_slate', 22, 45), ('x_boulder_slate', 6, 12), ('x_boulder_slate', 9, 35)): TWIN(n, x, y)
# ---- lamps: at the bridge, where the ways part, and at the turn
for x, y in ((10, 24), (21, 30), (27, 37), (22, 21)): TWIN('pf_wlamp', x, y)
# ---- the glade: four posts round a stone, and two seats a good way apart
for n, x, y in (('nr_col', 38, 21), ('nr_col', 38, 16), ('pf_stonebench', 38, 12), ('nt_stump_big', 10, 17)): TWIN(n, x, y)
# ---- the tea table.  Over there there's no room; over here there's a table and a chair
def table(x0, y0, w):
    for i in range(w): k = 'w' if i == 0 else 'e' if i == w - 1 else ''; h.tile('mn_dt_n' + k, (x0 + i, y0)); h.tile('mn_dt_s' + k, (x0 + i, y0 + 1))
h.clear(18, 12, 24, 15); h.clear(59, 12, 65, 15); table(19, 13, 5); table(60, 13, 5)
h.tile('mn_dch_down', *[(x, 12) for x in (60, 61, 62, 63, 64)]); h.tile('mn_dch_up', (60, 15), (61, 15), (63, 15), (64, 15)); h.tile('mn_dch_right', (59, 13)); h.tile('mn_dch_left', (65, 14))
h.tile('mn_dt_plate', (60, 13), (62, 13), (64, 13), (61, 14), (64, 14)); h.tile('mn_dt_cand', (61, 13), (63, 14)); h.tile('mn_dch_up', (21, 15)); h.tile('mn_leaves0', (20, 13), (22, 14)); h.tile('mn_leaves1', (23, 13))
h.put('mn_clock', 66, 11)                                                                               # it's always six o'clock
# ---- the road that doesn't go to Glassmere, and what stands at the end of it
h.put('mn_mirror', 57, 4)
# ---- the halt: a platform here, a platform there
h.planks(26, 45, 30, 46, 'pier'); h.planks(53, 45, 57, 46, 'pier')
for n, x, y in (('pf_logbench', 27, 44), ('mn_clock', 30, 43)): TWIN(n, x, y)
h.tile('mn_trunk', (56, 45)); h.tile('mn_hatboxes', (57, 45)); h.tile('mn_trunk_open', (27, 45))
def twin(x, y): h.tree('nt_tree_purp', x, y); h.tree('nt_tree_blue', 81 - x, y)
for x, y in ((8, 14), (16, 24), (15, 33), (29, 9), (35, 17), (22, 7), (32, 42), (11, 21), (12, 36), (24, 48)): twin(x, y)
h.tree('nt_tree_blue', 29, 19); h.tree('nt_tree_purp', 52, 19); h.noplant[17:22, 50:55] = True                                            # one tree each that's on the wrong side
for n, x, y in (('pf_signpost', 28, 37), ('pf_roadstone', 45, 37)): h.put(n, x, y)
# ---- who's here, and who's there
def pair(a, b, x, y, does, path=(), face='down', why=''):
    h.life(a, x, y, does, path, face, why); h.life(b, 83 - x, y, does, [(83 - p, q) for p, q in path], {'left': 'right', 'right': 'left'}.get(face, face), why)
S_ = 'pink on the west bank, blue on the east; neither has ever been across'
pair('SHELLOS', 'SHELLOS_1', 9, 26, 'stands', face='right', why=S_); pair('SHELLOS', 'SHELLOS_1', 8, 30, 'grazes', why=S_)
pair('BASCULIN', 'BASCULIN_1', 30, 33, 'swims', [(36, 33), (34, 35)], why='turns when the other one turns')
pair('MEOWSTIC', 'MEOWSTIC_female', 26, 10, 'walks', [(26, 15)], why='up the road and down the road, in step with the one it cannot see')
pair('ZANGOOSE', 'SEVIPER', 40, 14, 'stands', face='right', why='has decided that the thing across the glade is only a reflection, and is keeping an eye on it in case')
pair('ESPEON', 'UMBREON', 13, 32, 'sleeps', why='one of them ought to be awake')
pair('PLUSLE', 'MINUN', 29, 47, 'stands', face='down', why='waiting for the train')
h.life('PSYDUCK', 39, 31, 'stands', face='down', why='has looked across at the other bank and got a headache'); h.life('DITTO', 44, 31, 'stands', face='down', why='is meant to be the Psyduck.  The one that doesn\'t match')
h.life('WOBBUFFET', 57, 6, 'stands', face='up', why='walked up the road to say hello to somebody')
T_ = 'at the table.  Has been told there is no room'
h.life('BUNEARY', 58, 14, 'stands', face='right', why=T_); h.life('KOMALA', 61, 16, 'sleeps', why='fell asleep before the tea came, whenever that was')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
