"""The Brink (832).  The idea: a seafront with no sea.  It was built round a bay, so everything bends the way a bay does: a crescent of grand hotels stepping round it, a promenade under them, a
brass rail the whole length of it, and past the rail there isn't anything.  A piece of the same promenade hangs out there with the bandstand still standing on it.  0 is the drop, 3 the promenade, 4 the
hotels' terrace; the park's behind them, where you don't have to look at it.
What it's built of, and why: boarding-houses, in every colour a seaside town would have.  The company that laid it out had never seen the sea, but it had seen a postcard.  So there's a pink one, a green one, a yellow one and a
blue one, each in its own garden and each a step further round the bay, and in the middle, where the view's longest, the Grand, with a mansard and a flight of steps.  They're all shut: nobody comes here for the view since
the strait went out.  The one front that's open is the fish shop.
Only here: a bandstand on its own piece of the promenade, where nobody can get to it.  (The drawing, gazebo, is in Saltmere's old town and on Hart's Run as well.)"""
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
T[:, :12] = T[:, 80:] = False; h.raise_(4, T & (h.ht == 3)); h.settle()
for y in range(37, 45):                                                                                # the way out to the landing: riveted plate, with nothing under it
    for x in range(68, 72): h.raws += [(0, x, y, 0), (1, x, y, (424 if y == 37 else 440 if y == 44 else 432) + (0 if x == 68 else 2 if x == 71 else 1)), (2, x, y, 0)]
for x, y, w in ((20, 16, 4), (39, 19, 4), (63, 17, 5)): h.flight(x, y, w, 1, 'chalk')
g = h.c != "'"; on = lambda x, y: 0 <= x < 88 and 20 <= y < 55 and g[y, x] and not g[y + 1, x] and not (67 < x < 72 and y < 40) and (x, y) != (66, 36)
for y in range(20, 55):                                                                                # the rail: wherever the ground stops on the side with the view
    for x in range(88):
        if on(x, y): k = 1 if on(x - 1, y) and on(x + 1, y) else 0 if on(x + 1, y) else 2; h.raws += [(2, x, y, 8011 + k), (2, x, y + 1, 8035 + k)]
# ---- the crescent, each house a step down from the last until the middle and up again after it
for n, x, y in (('hg50', 22, 12), ('dp29', 29, 13), ('ap_school', 38, 15), ('dp80', 47, 15), ('dp34', 55, 14)): h.house(n, x, y)
h.house('gl_fish', 77, 20)                                                                             # FISH, it says.  There's always been one on every seafront, and nobody asked
def lamp(*at):
    """a Zenith street lamp, copper, its foot on (x, y): it leans out over whatever there is to look at"""
    for x, y in at:
        for j, t in enumerate((14835, 14843, 14851)): h.tile(t, (x, y - 2 + j))
lamp((4, 21), (12, 21), (28, 23), (36, 25), (46, 25), (54, 23), (74, 20), (84, 21), (18, 31), (28, 34), (52, 32), (60, 30), (74, 30), (84, 28), (62, 11), (68, 11), (74, 48))
for x, y in ((22, 30), (33, 33), (55, 29), (64, 27), (79, 28), (42, 38), (50, 38), (63, 49), (30, 19), (50, 24)): h.put('pf_logbench', x, y)
for x, y in ((19, 11), (26, 11), (36, 14), (41, 14), (62, 14), (68, 14), (73, 24), (66, 24), (67, 33), (72, 33)): h.put('topiary', x, y - 1)
for n, x, y in (('lm_viewer', 43, 38), ('lm_viewer', 47, 38), ('lm_viewer', 12, 33), ('lm_viewer', 22, 31), ('lm_viewer', 61, 35), ('lm_viewer', 80, 29), ('lm_statue', 38, 34), ('lm_statue', 51, 34), ('pf_signpost', 62, 12), ('pf_signpost', 8, 21), ('lm_kiosk', 34, 21), ('lm_kiosk', 57, 20),
                ('lm_lift', 61, 44), ('fw_stone', 64, 33), ('lm_statue', 14, 8), ('lm_tree', 81, 17), ('gazebo', 14, 39)): h.put(n, x, y)
# ---- what you do at a seaside: sit under something striped and look at it.  They still put them out every morning
def parasol(*at):
    for x, y in at: [h.tile(13840 + 8 * j + i, (x + i, y + j)) for j in (0, 1) for i in range(3)]
parasol((62, 31), (64, 29), (40, 37), (50, 32), (76, 30), (8, 18))
def roses(x0, x1, y): [h.tile(13816 if x == x0 else 13819 if x == x1 else 13817 + x % 2, (x, y)) for x in range(x0, x1 + 1)]
roses(13, 15, 12); roses(59, 61, 13); roses(70, 73, 12)               # the gardens' own hedges, at the two ends of the crescent, where there's room for one
# ---- the head of the stair: who came up it, and hasn't been told they can't stay on the grass
for n, x, y in (('wr_tent_w', 9, 28), ('wr_tent_b', 3, 29), ('mn_trunk', 14, 30), ('mn_trunk_open', 13, 29), ('wr_sacks', 7, 31)): h.put(n, x, y)
for x, y in ((71, 3), (59, 5), (74, 10)): h.tree('x_tree_night', x, y)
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
