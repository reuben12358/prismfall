"""The Noonless Road (800).  The idea: everything's got the same shadow.  It's always late here, so every column, tree, stone and beast on the road lies six paces long across the ground, all
pointing the same way and all the same length; the water's the only thing that doesn't cast one.  There's one sundial that works.  0 the low road, 4 the down with the barrow in it.

Who lives here: whoever likes it to be nearly night and never quite.
The small places: the inn, where it has been supper time since it opened, with its tables out in its own shadow and a pumpkin patch in which not everything is a pumpkin; the way up to the barrow,
barred across with shadows like a ladder; the diallists' court, where they set four boxes out and gave up; and the sundial in the south-east that does work, for a minute: its shadow is one pace long
and points straight north, and a Xatu has come to stand and wait for it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(88, 56, '#'); R = lambda *p: d.area('.', *p)
# ---- the down
R((-1, 6), (8, 4), (18, 3), (28, 5), (31, 2), (43, 2), (45, 5), (52, 4), (62, 2), (72, 1), (80, 4), (82, 12), (78, 18), (84, 21), (88, 21), (88, 34), (74, 36), (64, 35), (62, 26), (60, 21), (48, 21), (36, 20), (24, 21), (18, 18), (8, 18), (-1, 17))
R((28, 18), (43, 18), (43, 21), (30, 22))
# ---- the low road
R((26, 23), (38, 24), (50, 23), (59, 24), (62, 32), (64, 38), (76, 38), (82, 42), (82, 49), (70, 50), (56, 50), (50, 46), (42, 44), (40, 49), (30, 50), (26, 44), (16, 41), (9, 39), (9, 32), (20, 30), (26, 28))
R((62, 23), (67, 23), (67, 36), (62, 36)); R((66, 36), (84, 36), (84, 42), (66, 42))
# ---- the water: a tarn up on the down, one fall, and away
d.area('~', (52, 8), (57, 6), (63, 8), (63, 13), (59, 16), (54, 15), (51, 12)); d.run('~', 3, (58, 14), (59, 20), (58, 27), (54, 32), (52, 38), (45, 41), (36, 40), (26, 41), (18, 45), (8, 48), (-3, 50), off='')
d.area('~', (30, 38), (38, 37), (45, 39), (44, 43), (34, 43), (29, 42))
# ---- the road, the barrow's own path, the diallists' court, the round floor of the sundial, and two pieces left of a way that used to go to the den
d.run('_', 4, (-3, 13), (10, 13), (20, 12), (32, 12), (42, 13), (48, 16), (53, 18), (54, 24), (48, 30), (42, 34), (30, 34), (20, 35), (13, 35), off='~'); d.run('_', 3, (36, 0), (36, 12), off='~')
d.run('_', 4, (46, 31), (54, 33), (62, 37), (73, 39), (73, 31), (77, 28), (91, 28), off='~'); d.run('_', 3, (73, 39), (72, 44), off='~'); d.run('_', 2, (66, 40), (58, 43), (54, 46), off='~')
d.area('_', (26, 25), (38, 25), (38, 29), (26, 29)); d.area('_', (68, 42), (73, 42), (75, 44), (75, 47), (73, 49), (68, 49), (66, 47), (66, 44)); d.area('_', (70, 4), (74, 4), (74, 7), (71, 7)); d.area('_', (69, 10), (73, 9), (72, 13), (69, 13))
# ---- what grows at that hour
G = lambda k, *p: d.area(k, *p, on='.')
G('v', (0, 6), (8, 4), (8, 9), (4, 10), (0, 10)); G('b', (24, 5), (30, 4), (31, 8), (27, 9), (24, 8)); G('b', (0, 15), (9, 15), (17, 15), (21, 18), (18, 18), (8, 18), (0, 17)); G('v', (25, 15), (33, 15), (39, 17), (40, 20), (24, 20)); G('v', (39, 6), (44, 4), (50, 5), (51, 8), (46, 10), (40, 9))
G('b', (60, 4), (68, 2), (68, 6), (65, 9), (61, 7)); G('b', (75, 2), (80, 4), (81, 11), (76, 12), (75, 7)); G('v', (63, 15), (68, 13), (76, 14), (80, 13), (78, 18), (80, 22), (68, 24), (64, 19)); G('b', (76, 31), (88, 31), (88, 34), (75, 36)); G('v', (81, 22), (88, 22), (88, 25), (80, 25))
G('b', (39, 24), (48, 24), (44, 28), (38, 31), (30, 31), (26, 29), (39, 29)); G('v', (10, 32), (20, 31), (26, 31), (18, 33), (10, 34)); G('b', (9, 37), (24, 37), (28, 39), (26, 43), (16, 41), (9, 39)); G('v', (31, 45), (39, 44), (40, 49), (31, 50)); G('v', (57, 39), (65, 40), (60, 42), (55, 43)); G('b', (56, 46), (64, 44), (65, 49), (57, 50)); G('v', (76, 38), (82, 41), (82, 46), (78, 44)); G('b', (61, 24), (66, 24), (67, 32), (63, 34), (61, 30)); G('b', (43, 42), (52, 42), (52, 46), (44, 45))
COVER = d.text()
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
WAIVE = {(36, 1)}                                                                                     # inside the barrow's mouth
h = Sketch(88, 56, 60, rock('night'), "0-55| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night', 'x_tree_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4)
for i in range(4): edge(h, 4 - i, *[(max(0, x + (0 if x == 24 else i if x > 40 else -i)), y + i) for x, y in ((0, 22), (10, 21), (24, 20), (30, 21), (42, 20), (66, 33))])
mass(h, 4, 3, (74, -4), (92, -4), (92, 17), (86, 16), (84, 8), (82, 2)); mass(h, 0, 3, (84, 60), (85, 48), (84, 42), (92, 40), (92, 60)); mass(h, 4, 3, (29, -6), (45, -6), (44, 1), (42, 2), (31, 2), (30, 1))
h.ridges = True; h.settle(); h.wet &= h.c == '~'
h.flight(52, 20, 4, 4, 'night'); h.flight(71, 33, 4, 4, 'night'); h.planks(50, 31, 57, 34, 'pier'); h.planks(49, 10, 53, 11, 'pier')
M = K.STAMPS['pf_minemouth']; h.raws += [(1, 35 + i, j - 1, max(int(M['layers'][z][j][i]) for z in range(3))) for j in (1, 2) for i in range(3)]; h.raws += [(1, 36, 1, 22778)]
# ---- the law of the place: whatever stands still lies six paces long, eastward
LONG = np.zeros((56, 88), bool)
def shade(x, y, long=6):
    """a shadow from (x, y) on"""
    for X_ in range(x, min(88, x + long)):
        if h.c[y, X_] in '._vb' and h.ht[y, X_] == h.ht[y, x - 1] and h.ht[y, X_] % 4 == 0: LONG[y, X_] = True
        else: break
STONES = []
def mark(x, y): h.tile('pf_stepstone0', (x, y)); STONES.append((x, y))
def cast(n, x, y, stone=False):
    """stand it up and lay its shadow down.  stone: somebody has put one where the shadow ends, to see if it moves"""
    h.put(n, x, y); S = K.STAMPS[n]; shade(x + S['w'], y + S['h'] - 1)
    if stone: mark(x + S['w'] + 6, y + S['h'] - 1)
def tree(x, y): h.tree('x_tree_night', x, y); shade(x + 3, y + 1)
def life(who, x, y, does='stands', path=(), face='down', why='', shadow=True):
    h.life(who, x, y, does, path, face, why); shadow and shade(x + 1, y)
# ---- the inn, its tables and its pumpkins
h.put('gl_flat1', 15, 4); [shade(21, y) for y in (6, 7, 8, 9)]
h.put('gl_tables', 22, 4); [shade(24, y) for y in (5, 8)]; cast('hb_barrel2', 14, 7); cast('hb_barrel2', 13, 7); cast('pf_lantern', 21, 7)
h.rail(5, 5, 12, 10, sides='nw')
for x, y in ((7, 7), (9, 7), (11, 7), (8, 9), (6, 9)): h.tile(674, (x, y)); shade(x + 1, y, 1)
# ---- the way up to the barrow: posts all down one side of it, and their shadows across it
for x, y in ((32, 2), (32, 4), (32, 8)): cast('nr_col', x, y)
cast('pf_signpost', 32, 6); cast('fw_brazier', 34, 2); cast('fw_brazier', 38, 2)
# ---- the watch-keeper's hut, at the top of the stair
for n, x, y in (('hb_shed', 43, 17), ('pf_lantern', 45, 17), ('pf_logbench', 46, 19), ('fw_brazier', 51, 18), ('fw_brazier', 51, 24)): cast(n, x, y)
h.put('hb_boat1', 54, 11); cast('pf_stonebench', 48, 13)                                               # his boat, on the tarn, and a seat to look at it from
# ---- the diallists' court: a wall and three posts still up, one down
for x, y in ((25, 23), (25, 27)): cast('nr_col', x, y)
cast('nr_ruin', 39, 25); h.put('nr_colfall', 33, 29); h.put('nr_colfall', 27, 30)
# ---- posts at the bends, and a stone where somebody marked the end of the shadow, to see if it would move
cast('nr_col', 2, 8); cast('pf_signpost', 6, 10); cast('nr_col', 20, 13, True); cast('nr_col', 40, 9, True); cast('nr_col', 21, 31, True); cast('nr_col', 11, 31); cast('pf_roadstone', 41, 33, True); cast('nr_col', 58, 33, True); cast('nr_col', 74, 25, True); cast('pf_signpost', 80, 25)
# ---- what's left of the way to the den
cast('nr_col', 68, 3); cast('nr_col', 67, 10); h.put('nr_colfall', 73, 8); h.put('nr_colfall', 66, 7); cast('mn_mirror', 74, 4)
# ---- the one that works: a brass plate set in the floor, and a shadow a pace long that points north
h.tile('wr_dial', (70, 45)); LONG[44, 70] = True
for x, y in ((67, 45), (68, 43), (70, 42), (72, 43), (73, 45), (72, 47), (70, 48), (68, 47)): mark(x, y)
for n, x, y in (('fw_brazier', 70, 31), ('fw_brazier', 75, 31), ('x_boulder_violet', 59, 24), ('x_boulder_violet', 48, 24), ('x_boulder_violet', 27, 43), ('x_boulder_violet', 48, 38), ('x_boulder_violet', 65, 13)): cast(n, x, y)          # stones at the foot of the fall and in the banks
for x, y in ((25, 2), (28, 3), (46, 4), (41, 5), (62, 3), (76, 5), (78, 8), (72, 17), (73, 22), (77, 18), (9, 16), (37, 17), (27, 17), (43, 26), (8, 31), (14, 38), (20, 39), (34, 47), (59, 47), (64, 47), (79, 42), (84, 32), (62, 27)): tree(x, y)
# ---- who's here.  Whatever sits still has the shadow too
P_ = 'in the inn\'s pumpkin patch, being a pumpkin'
life('PUMPKABOO', 10, 9, 'sleeps', why=P_); life('PUMPKABOO', 9, 11, 'sleeps', why='rolled out of the patch onto the road and saw no reason to go back'); life('GOURGEIST', 12, 9, 'stands', face='left', why='its mother, counting: two too many again')
I_ = 'the guests have only just sat down.  They had only just sat down last year'
life('SINISTEA', 24, 5, 'stands', face='left', why=I_); life('SINISTEA', 24, 8, 'stands', face='left', why=I_)
h.life('LAMPENT', 18, 10, 'flies', [(22, 9), (26, 6), (22, 3)], why='the inn\'s lamp, and nobody ever has to light it')
h.life('MAROWAK_1', 37, 4, 'walks', [(37, 9), (35, 9), (35, 4)], why='up and down the path to the barrow with its own fire, seeing that the other two are lit')
h.life('DRIFBLIM', 60, 9, 'flies', [(55, 13), (58, 15), (61, 12)], why='over the tarn, where there is no shadow to give it away')
h.life('ZORUA', 34, 36, 'bolts', face='up', why='runs when it sees you, and its shadow stays'); shade(35, 36)
life('SLOWPOKE', 37, 44, 'stands', face='up', why='has had its tail in since the evening began'); 
T_ = 'a lost child, one of the Trevenant\'s'
life('PHANTUMP', 51, 44, 'stands', face='right', why=T_); life('PHANTUMP', 56, 47, 'stands', face='left', why=T_); h.life('PHANTUMP', 55, 43, 'bolts', face='down', why=T_); shade(56, 43)
life('XATU', 68, 46, 'stands', face='right', why='waiting for the minute'); life('NATU', 71, 47, 'stands', face='up', why='waiting because the big one is'); life('NATU', 72, 44, 'stands', face='left', why='waiting because the big one is')
life('GREAVARD', 80, 31, 'sleeps', why='dug in at the side of the road with only its candle out'); life('GREAVARD', 78, 24, 'grazes', why='digging holes for the old one to fall in')
for x, y in STONES: LONG[y, x] = False
S1 = LONG & (h.c == '.'); S1 &= np.roll(S1, 1, 1) | np.roll(S1, -1, 1); S2 = shapes(S1); h.raws += [(0, int(x), int(y), K.P1('wf_n%02d' % S2[y, x])) if S1[y, x] else (2, int(x), int(y), K.P1('L_shadow')) for y, x in np.argwhere(LONG)]
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
