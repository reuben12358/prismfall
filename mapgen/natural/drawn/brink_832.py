"""The Brink (832).  The idea: a seafront with no sea.  It was built round a bay, so everything bends the way a bay does: a crescent of grand hotels stepping round it, a promenade under them, a
brass rail the whole length of it, and past the rail there isn't anything.  A piece of the same promenade hangs out there with its lamp still standing.  0 is the drop, 3 the promenade, 4 the
hotels' terrace; the park's behind them, where you don't have to look at it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(88, 56, "'"); A = lambda k, *p: d.area(k, *p, on="'.#"); R = lambda *p: A('.', *p)
A('#', (-1, -1), (88, -1), (88, 20), (-1, 20))
R((-1, 18), (8, 17), (13, 14), (13, 7), (18, 8), (19, 12), (56, 13), (59, 8), (59, -1), (72, -1), (72, 6), (76, 12), (82, 16), (88, 17), (88, 30), (82, 31), (78, 33), (74, 37), (62, 37), (57, 33), (54, 38), (50, 41), (40, 41), (36, 37), (27, 33), (18, 33), (8, 36), (-1, 35))
R((57, 45), (62, 44), (74, 45), (79, 46), (81, 49), (75, 51), (68, 49), (61, 52), (56, 49)); R((8, 47), (12, 44), (17, 45), (21, 42), (26, 44), (25, 48), (19, 50), (12, 49)); 
# ---- the promenade, round the bay; the hotels' own street; and the ways between
d.run('_', 5, (-3, 25), (8, 24), (20, 26), (32, 29), (46, 29), (58, 26), (70, 23), (80, 24), (91, 24)); d.run('_', 3, (17, 14), (28, 15), (38, 17), (54, 17), (62, 15), (74, 14)); d.run('_', 5, (65, -3), (65, 12), (65, 24))
d.run('_', 4, (22, 14), (22, 26)); d.run('_', 4, (41, 16), (41, 28)); d.run('_', 4, (46, 29), (46, 40)); d.run('_', 4, (70, 23), (70, 41)); d.run('_', 3, (60, 47), (76, 47)); d.run('_', 4, (70, 44), (70, 47)); d.run('_', 3, (11, 48), (17, 47), (23, 46))
G = lambda k, *p: d.area(k, *p, on='.')
G('p', (0, 18), (10, 17), (18, 19), (18, 22), (8, 21), (0, 22)); G('b', (26, 19), (37, 20), (37, 25), (30, 24), (26, 23)); G('v', (45, 20), (56, 20), (60, 18), (61, 22), (52, 25), (45, 25)); G('p', (72, 17), (82, 18), (87, 19), (87, 21), (76, 20), (72, 20)); G('b', (75, 9), (80, 15), (74, 15))
G('v', (0, 29), (10, 28), (18, 30), (16, 32), (8, 34), (0, 33)); G('p', (24, 31), (32, 33), (36, 36), (42, 34), (42, 40), (40, 40), (36, 35)); G('b', (49, 33), (55, 30), (56, 33), (53, 37), (50, 39)); G('v', (59, 30), (67, 28), (67, 34), (61, 34)); G('p', (74, 28), (87, 27), (86, 29), (78, 31), (74, 35)); G('p', (59, 49), (76, 49), (70, 51), (60, 51)); G('b', (11, 48), (22, 48), (20, 49), (13, 49)); G('v', (61, 1), (62, 5), (60, 9)) 
COVER = d.text()
KEY = dict(v='tg_violet', b='tg_ash', p='tg_pink')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(88, 56, 60, rock('chalk'), "0-55| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night', 'x_tree_night'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'dusk')], steps='chalk', shade='n', hedge='night', ground=G4)
isles(h); T = np.zeros((56, 88), bool)
for x in range(88): T[:int(round(np.interp(x, (12, 18, 27, 32, 36, 56, 60, 68, 78), (15, 16, 16, 18, 19, 19, 17, 17, 14)))) + 1, x] = True
T[:, :12] = T[:, 80:] = False; h.raise_(4, T & (h.ht == 3)); h.settle(); grate(h, 68, 71, 37, 44, False)
for x, y, w in ((20, 16, 4), (39, 19, 4), (63, 17, 5)): h.flight(x, y, w, 1, 'chalk')
g = h.c != "'"; RAILM = K.P1('lm_railing_m')                                                           # the rail: wherever the ground stops on the side with the view
h.raws += [(2, x, y, RAILM) for y in range(20, 55) for x in range(88) if g[y, x] and not g[y + 1, x] and not (67 < x < 72 and y < 40) and (x, y) != (66, 36)]
x = 17                                                                                                 # the hotels, shoulder to shoulder, each a step down from the last until the middle and up again after it
for n in ('th_p', 'th_ac', 'th_aa', 'th_x', 'th_i', 'th_ac', 'th_p', 'th_aa'):
    S = K.STAMPS[n]
    if x + S['w'] > 62: break
    y = min(int(np.argmax(h.c[8:, q] == '_')) + 8 for q in range(x, x + S['w'])); h.put(n, x, y - S['h']); x += S['w']
for x, y in ((4, 19), (12, 19), (28, 21), (36, 23), (46, 23), (54, 21), (74, 18), (82, 18), (8, 28), (18, 29), (28, 32), (52, 30), (60, 28), (76, 26), (84, 26), (62, 9), (68, 9), (66, 46) if 0 else (74, 46), (17, 44)): h.put('lm_arclamp', x, y)
for x, y in ((3, 28), (12, 28), (22, 30), (33, 33), (55, 29), (64, 27), (79, 27), (42, 38), (50, 38), (63, 49), (13, 47) if 0 else (20, 47), (30, 19), (50, 24)): h.put('lm_bench', x, y)
for n, x, y in (('lm_viewer', 43, 38), ('lm_viewer', 47, 38), ('lm_viewer', 12, 33), ('lm_viewer', 22, 31), ('lm_viewer', 61, 35), ('lm_viewer', 80, 29), ('lm_statue', 38, 34), ('lm_statue', 51, 34), ('pf_signpost', 62, 12), ('pf_signpost', 8, 21), ('lm_kiosk', 34, 21), ('lm_kiosk', 57, 20), ('lm_news', 45, 21), ('lm_holo', 25, 19), ('lm_lift', 61, 44), ('hb_boxes', 77, 46), ('fw_stone', 64, 33), ('lm_statue', 14, 8), ('lm_tree', 15, 10), ('lm_statue', 14, 44), ('lm_topiary', 19, 14), ('lm_topiary', 24, 14), ('lm_topiary', 38, 17), ('lm_topiary', 43, 17), ('lm_topiary', 62, 15), ('lm_topiary', 68, 15), ('lm_topiary', 73, 25), ('lm_topiary', 66, 25) if 0 else ('lm_topiary', 67, 34), ('lm_topiary', 72, 34), ('lm_tree', 78, 15)): h.put(n, x, y)
for x, y in ((71, 3), (59, 5), (73, 10), (70, 12)): h.tree('x_tree_night', x, y)
for x, y in ((38, 47), (2, 41), (80, 38), (46, 51), (30, 41)): adrift(h, 'lm_airship', x, y)
# ---- who's here
D_ = 'nobody has ever seen one come back up from below, but they always do'
h.life('DRIFLOON', 32, 38, 'flies', [(27, 43), (34, 50), (40, 46)], why=D_); h.life('DRIFLOON', 30, 40, 'flies', [(25, 45), (32, 52), (38, 48)], why=D_); h.life('DRIFBLIM', 48, 52, 'flies', [(36, 53), (28, 41)], why='the old one, slower')
h.life('GOTHITA', 45, 39, 'stands', face='down', why='stands at the end of the pier and looks at something. Every day'); h.life('ESPURR', 36, 34, 'sleeps', why='on the grass behind the bench, in the sun that comes up from below')
h.life('FURFROU', 30, 28, 'walks', [(54, 28)], why='somebody at the hotel still has it walked at the same hour'); h.life('PERSIAN', 21, 13, 'sleeps', why='the grand hotel cat, on the steps'); h.life('DELIBIRD', 54, 15, 'walks', [(28, 14)], why='takes the post along the crescent, door to door')
F_ = 'crumbs from the kiosk'
h.life('PIDOVE', 58, 23, 'bolts', face='left', why=F_); h.life('PIDOVE', 57, 24, 'bolts', face='up', why=F_); h.life('PIDOVE', 55, 24, 'bolts', face='right', why=F_); h.life('MINCCINO', 41, 21, 'walks', [(41, 25)], why='sweeps the steps down from the crescent; nobody pays it')
h.life('MUDBRAY', 64, 22, 'stands', face='down', why='carried a family up the Hanging Stair and will not take another step'); h.life('LILLIPUP', 18, 26, 'stands', face='left', why='with the refugee, guarding a bag'); h.life('SWABLU', 82, 33, 'flies', [(86, 40), (79, 44), (84, 48)], why='nests under the rim'); h.life('SWABLU', 84, 34, 'flies', [(87, 42), (80, 46), (85, 50)], why='nests under the rim')
h.life('NOIBAT', 63, 48, 'bolts', why='hangs in the lift shaft in the day') ; h.life('HERDIER', 78, 23, 'stands', face='right', why='with the cordon engineer, on duty')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
