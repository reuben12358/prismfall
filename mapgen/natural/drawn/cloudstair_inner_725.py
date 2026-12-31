"""Cloudstair, Inner (725).
1. What it is: the mountain's hollow.  The wind goes in at both sides and can't find the way out, and everything that's ever blown off the stair is in here with it.
2. The one big thing: the hall, white, with the daylight coming down a hole at each end of it, and in the middle the bells.  The porters hung them in the wind so you'd know which way you were facing when your lamp went.
3. Who lives here: what blew in, what came in out of the wind, and something that's got in among the bells and is hoping.
4. Small places: the porters' fire; the corner where the letters end up, and who's sorting them; the two shafts, with rain standing under them; the lamps, that are lit where it's sheltered and out where it isn't.
Heights: 1 the floor, 3 the east shaft, 5 the way out.  The walls are high at the back and run down to nothing at the front."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 48, 46; P1 = K.P1
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); M = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- the way in, and the fire
R((20, 34), (27, 34), (28, 38), (30, 40), (29, 43), (26, 44), (20, 44), (17, 42), (17, 37))
R((22, 42), (25, 42), (25, 47), (22, 47))
# ---- the hall
R((13, 26), (17, 25), (20, 23), (27, 23), (30, 25), (33, 25), (33, 31), (29, 33), (28, 36), (19, 36), (17, 33), (13, 31))
# ---- the west shaft: tall, and close
R((5, 22), (7, 20), (12, 20), (13, 23), (15, 25), (15, 32), (11, 33), (6, 32), (4, 28))
# ---- the east one: wide
R((31, 25), (43, 25), (45, 29), (41, 33), (35, 33), (31, 31)); high = d.area('.', (34, 19), (37, 18), (42, 19), (44, 22), (43, 24), (34, 24))
# ---- the neck, and the room at the top of it
R((22, 14), (25, 14), (25, 20), (22, 20)); R((21, 19), (26, 19), (26, 24), (21, 24)); top = d.area('.', (18, 9), (20, 7), (26, 6), (30, 8), (31, 11), (29, 14), (26, 15), (20, 15), (18, 13))
d.area('~', (6, 25), (9, 24), (12, 26), (12, 29), (10, 31), (7, 30)); d.area('~', (36, 27), (41, 26), (42, 29), (40, 31), (36, 31), (35, 29))
COVER = d.text()
G4 = [[P1('S_f1'), P1('S_f0')], [P1('S_f3'), P1('S_f1')]]
h = Sketch(W, H, 57, rock('chalk'), "0-45| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), steps='chalk', ground=G4, hedge='night')
ground = h.c != '#'; low = np.ones((H, W), int); low[high] = 3; low[top] = 5; low[:16, 14:34] = 5; low[15, 20:27] = 5; low[16, 20:27] = 4; low[17, 20:27] = 3; low[18, 20:27] = 2; low[:24, 32:] = 3; low[24, 33:] = 2
iy, ix = ND.distance_transform_edt(~ground, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
# ---- how many lines the wall has: five at the back of the hall, three and four at the shafts, two down the sides, one along the front
tall = np.full((H, W), 2); tall[M((10, 14), (21, 14), (21, 25), (12, 25))] = 5; tall[M((25, 15), (34, 15), (34, 25), (25, 25))] = 6; tall[M((2, 14), (14, 14), (13, 21), (3, 22))] = 4; tall[M((32, 12), (46, 12), (46, 21), (33, 20))] = 3; tall[M((14, 0), (34, 0), (34, 9), (16, 9))] = 4; tall[M((12, 32), (19, 34), (17, 46), (8, 46))] = 1; tall[M((29, 33), (46, 31), (46, 40), (30, 40))] = 1
h.ht = np.where(ground, low, low[iy, ix] + np.minimum(far, tall)); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~ground; h.wet &= h.c == '~'
h.flight(22, 15, 3, 4, 'chalk'); h.flight(36, 23, 3, 2, 'chalk')
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    was(L)
    for y, x in np.argwhere(~ground):
        n = int(far[y, x] - tall[y, x])
        if n >= 1: L[:, y, x] = P1('S_m%d%s' % (min(3, n - 1), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0, 0
h.late = late
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
h.keep(725, (21, 19, 25, 22))                                                                      # the shutter, as it was
# ---- the louvres the dampers shut: iron, let into the rock, with the weather behind them
for x0, y0 in ((8, 17), (37, 16)):
    for x in (0, 1, 2):
        for y in (0, 1): h.raws += [(0, x0 + x, y0 + y, P1('L_m3a')), (1, x0 + x, y0 + y, P1('lm_grate')), (2, x0 + x, y0 + y, 505)]
# ---- daylight, coming down the shafts
P(('cv_shaft', 10, 22), ('cv_shaft', 6, 24), ('cv_shaft', 38, 25), ('cv_shaft', 41, 25))
# ---- the bells
P(('vb_rack', 16, 25), ('vb_bell', 27, 25))
# ---- the way out at the top
P(('pf_minemouth', 22, 4), ('cv_lamp_on', 20, 6), ('cv_lamp_on', 26, 6), ('hb_boxes', 19, 11), ('x_boulder_grey', 28, 8))
# ---- the porters' fire
P(('fw_brazier', 20, 35), ('pf_logbench', 17, 37), ('pf_logbench', 22, 34), ('wr_sacks', 18, 34), ('wr_sacks', 18, 39), ('hb_barrel', 17, 40), ('pf_signpost', 20, 39), ('cv_tools', 19, 34))
# ---- the lamps.  In the wind they're out
P(('cv_lamp_on', 27, 41), ('cv_lamp_on', 27, 33), ('cv_lamp_on', 20, 30), ('cv_lamp_off', 26, 22), ('cv_lamp_off', 13, 22), ('cv_lamp_off', 33, 31), ('cv_lamp_off', 34, 25), ('cv_lamp_on', 41, 19))
# ---- where the letters come down
h.tile('pf_bill0', (28, 39), (18, 32)); h.tile('pf_bill1', (26, 37)); h.tile('pf_bill3', (27, 40), (28, 41), (25, 36), (24, 30), (15, 31), (31, 32), (39, 33)); h.tile('pf_bill2', (27, 38), (30, 29))
P(('hb_boxes', 28, 36))
# ---- what the mountain's dropped
P(('x_boulder_grey', 14, 24), ('x_boulder_grey', 32, 24), ('x_boulder_grey', 42, 31), ('cr_grey_t', 5, 23), ('cr_grey_e', 6, 21), ('cr_grey_t', 13, 32), ('cr_grey_t', 44, 27), ('cr_grey_e', 33, 32), ('cr_grey_t', 34, 20), ('cr_grey_e', 42, 21), ('cr_grey_t', 30, 11), ('cr_grey_e', 18, 9))
h.tile('S_rubble0', (15, 29), (30, 30), (24, 25), (22, 38), (27, 12), (36, 25), (8, 32)); h.tile('S_rubble1', (19, 28), (26, 30), (21, 13), (40, 33), (11, 21), (24, 36)); h.tile('cr_grey_c', (12, 31), (35, 21), (20, 23), (43, 30))
def L(*a, **k): h.life(*a, **k)
L('BRONZONG', 31, 27, face='down', turns=False, why="in with the bells.  Somebody'll ring it one of these days")
L('DELIBIRD', 26, 39, face='right', why="sorting them.  It'll get to yours"); L('PIDOVE', 28, 40, 'bolts', face='left', why="for a nest.  Only takes the bills")
L('MACHOKE', 18, 36, 'sleeps', face='down', why="four trips today")
L('WOOBAT', 8, 28, 'flies', [(8, 20), (8, 28)], face='up', why="up the shaft on the wind"); L('WOOBAT', 10, 29, 'flies', [(10, 21), (10, 29)], face='up', why="behind her"); L('SWOOBAT', 11, 27, 'flies', [(9, 19), (6, 26), (11, 27)], face='up', why="shows them how, again")
L('ALTARIA', 40, 21, 'sleeps', face='left', why="looked in out of the weather in October and the wind won't have her back"); L('KLANG', 36, 21, face='down', turns=False, why="thinks it's part of the damper"); L('KLINK', 39, 19, face='down', turns=False, why="thinks it's part of the other bit")
L('ORTHWORM', 27, 29, face='up', why="can smell the shutter.  It's a lot of iron"); L('LAIRON', 31, 30, 'sleeps', face='left', why="has had a bit of the shutter, and is lying down")
L('CARBINK', 10, 32, face='up', why="chalk to look at, till you've gone by"); L('PAWMO', 19, 31, face='left', why="stands where the draught is till all its fur's up, and then goes and finds somebody to touch")
L('NOIBAT', 21, 12, face='down', why="sings back at the hall"); L('NOIBAT', 27, 13, face='down', why="a third above"); L('BOLDORE', 29, 11, 'sleeps', face='left', why="has the boulder on its other side for company")
if __name__ == '__main__': h.paint()
