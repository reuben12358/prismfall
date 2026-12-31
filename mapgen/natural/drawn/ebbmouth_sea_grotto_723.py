"""Ebbmouth Sea Grotto (723).
What you'd tell a friend: the rooms are round because the tide's been rolling the same few stones about in them since there was a sea.  The stones made the cave.
The one big thing: the pots.  Each room is one, ground out by the stone that's in it; the black ring in the floor is where it goes round.  In the first the stone's nearly worn away; in the second it's as big as a cart; in the third
    it's as big as a house; and over that there's one the sea's only just started on, that you get to by climbing what comes out of it.
Where two pots wore through into each other the Guild has put a weir, and the Directorate's intake lies where it was dragged out.
Who's here: whatever goes round with the stones, and whoever comes down to be left alone.
Small places: the landing, and the skiff; the last few marbles of the first stone; the intake, with somebody living in it; the light in the third pool, and a Shellder with its eye on a tail; the lip of the fourth.
Heights: 0 the two low pots and the run of the tide, 2 the third, 5 the fourth.  You can't get round either weir by swimming: the tide's run has rock down the whole of its far side.
The Lapras on the top is only ever reached by climbing the fall, as it was before."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P = K.P1

d = Canvas(48, 46, 'X')
# ---- the first pot, which is nearly done, and the way in from the harbour
A = d.area('.', (7, 27), (10, 25.8), (18, 25.8), (22, 26), (25, 25), (25, 31), (23.5, 35), (24, 38), (27, 40), (27.5, 46), (21, 46), (20, 41), (20.5, 39), (17, 40), (11, 40), (6, 38), (3.5, 34.5), (4, 29.5))
# ---- the second, with the bank under the stair
B = d.area('.', (22, 20), (33, 20), (39, 21), (43, 23.5), (46, 27), (46, 34), (44, 38), (40, 40), (36, 39.5), (33.5, 37), (33, 31), (30, 30), (30, 27), (32.6, 26), (32.6, 23), (22, 23))
# ---- the third, up on the shelf; and over it the one the sea's only just started on
C = d.area('.', (11, 8), (20, 8), (24, 6.5), (30, 5), (36, 5), (39, 8), (39, 13), (36, 16.5), (31, 18), (31, 20), (20, 20), (20, 16), (11, 16)); D = d.area('.', (3, 4), (6, 1), (14, 0.5), (18, 2), (19, 5), (19, 8), (11, 8), (11, 16), (20, 16), (22, 20), (22, 26), (18, 26), (10, 26), (7, 24), (4, 19), (2.5, 12), (2.5, 7))
# ---- the ring each stone runs in, rubbed black
RING = lambda *p: d.area('_', *p, on='.')
RING((5.5, 32.5), (9, 29), (17, 29), (20, 32.5), (20, 36), (17, 39.4), (9, 39.4), (5.5, 36)); RING((33, 32), (36, 29.4), (42.5, 29.4), (45.5, 32), (45.5, 36), (42, 39.4), (36, 39.4), (33, 36)); RING((28.6, 8), (31, 5), (36, 5), (39.4, 8), (39.4, 13), (37, 15.4), (31, 15.4), (28.6, 13))
# ---- water: the run of the tide, up from the harbour; a pool to every pot; and what comes over the lip of the top one
d.run('~', 5, (30.5, 48), (30.5, 41.5), (27.5, 37.5), (27.5, 27)); d.area('~', (8, 33), (10.5, 31), (15.5, 31), (18, 33), (18, 35.5), (15.5, 37.4), (10.5, 37.4), (8, 35.5)); d.area('~', (35, 33), (37.5, 31.4), (41, 31.4), (43.5, 33), (43.5, 35.5), (41, 37.4), (37.5, 37.4), (35, 35.5))
d.area('~', (12, 8), (20, 8), (20.5, 9.5), (20.5, 11.5), (17, 13.5), (13, 13), (12, 11)); d.area('~', (31, 8), (33, 6.6), (35.5, 6.6), (37.4, 8), (37.4, 11), (35.5, 12.4), (32.5, 12.4), (31, 11.5)); d.area('~', (5, 2), (8, 1), (13, 1), (17, 2), (17, 5), (9, 5), (5, 4)); d.run('~', 3, (14.5, 3), (14.5, 9))
COVER = d.text()
WAIVE = {(16, 18), (16, 19)}                                                                      # the Lapras on the top, which nobody walks to: you swim, and climb the fall
G4 = [[P('S_f1'), P('S_f3')], [P('S_f0'), P('S_f2')]]
h = Sketch(48, 46, 57, rock('basalt'), "0-45| 0", COVER, {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='basalt', shade='n', ground=G4)
# ---- the rock: four lines of it where it stands behind a room, two down the sides, one where it's in front; and the dark
g = d.g != 'X'; lv = np.zeros((46, 48), int); lv[C] = 2; lv[D & ~C] = 5; lv[A | B] = 0
far, near = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard', return_indices=True); far = far[1:-1, 1:-1]; ny, nx = (np.clip(near[k][1:-1, 1:-1] - 1, 0, m) for k, m in ((0, 45), (1, 47)))
Y, X = np.mgrid[0:46, 0:48]; ones = np.ones((3, 3)); lit = far <= np.where(ny - Y > abs(nx - X) * .7, 4, np.where(Y - ny > abs(nx - X), 1, 2)); pad = np.pad(lit, 4, mode='edge')
lit = ND.binary_opening(ND.binary_closing(pad, ones, iterations=2), ones)[4:-4, 4:-4] | (far <= 1)
h.ht = np.where(g, lv, lv[ny, nx] + np.minimum(far, 4)); h.settle(); h.ht = sum(ND.binary_opening(np.pad(h.ht >= k, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2].astype(int) for k in range(1, 12)); h.settle(); h.ridges = True; h.rocky |= ~g & (h.ht > lv[ny, nx])
gloom = ND.distance_transform_cdt(np.pad(~lit, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
for y, x in np.argwhere(~lit): h.raws += [(0, int(x), int(y), P('L_m%d%s' % (min(3, int(gloom[y, x])), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))), (1, int(x), int(y), 0)]
h.flight(22, 18, 4, 2, 'basalt'); h.planks(24, 26, 31, 30, 'pier'); h.raws += [(2, x, y, 3489) for y in (26, 30) for x in range(24, 32)]
T = lambda n, *q: [h.tile(n, p) for p in q]
def put(*q):
    for n, x, y in q: h.put(n, x, y)
# ---- the stones
S3 = K.STAMPS['sk_rock_big']['layers']; big = lambda cols, rows: dict(w=len(cols), h=len(rows), layers=[[[S3[z][j][i] for i in cols] for j in rows] for z in range(3)])
K.STAMPS['eg_stone4'] = big((0, 1, 1, 2), (0, 1, 1, 2))
put(('eg_stone4', 32, 6), ('sk_rock_big', 38, 32), ('sk_boulder', 11, 33)); put(('sk_pebbles', 19, 33), ('sk_pebbles', 10, 29), ('sk_pebbles', 6, 33)); T('nt_rocks_s1', (17, 30), (13, 38), (7, 37), (18, 37)); put(('sk_boulder', 8, 2), ('sk_boulder', 4, 7), ('sk_boulder', 5, 14))
# ---- the landing
put(('hb_boat4', 28, 42), ('hb_post1', 29, 39), ('fw_brazier', 21, 38), ('pf_signpost', 21, 41), ('pf_logbench', 22, 40), ('hb_barrel', 26, 40)); T('hb_rope', (27, 41)); T('hb_bollard0', (27, 44))
# ---- the Guild's: a gauge on each side of a weir, and what they pulled out of the run
put(('eb_intake', 21, 25), ('hb_barrel2', 12, 25), ('cv_pump', 40, 21), ('hb_post1', 24, 31), ('hb_post1', 31, 24), ('pf_p_net', 33, 25), ('hb_barrel', 35, 25), ('pf_p_net', 41, 24)); T('cv_tools', (13, 26)); T('cv_chain', (24, 25)); T('hb_rope', (20, 27))
# ---- what the last tide left
T('cs_wrack0', (6, 28), (22, 33), (33, 22), (20, 36)); T('cs_wrack1', (11, 27), (23, 36), (42, 27), (27, 16)); T('cs_wrack3', (15, 27), (34, 27), (38, 27), (24, 43)); T('cs_wrack2', (8, 31), (30, 21), (44, 31), (22, 45)); T('cs_kelp0', (28, 33), (31, 41), (37, 35), (14, 35), (15, 11)); T('cs_kelp1', (26, 32), (29, 38), (42, 34), (18, 10), (33, 12))
T('cs_shell0', (12, 28), (21, 35), (36, 23), (43, 29), (26, 11), (29, 16)); T('cs_shell1', (6, 30), (26, 21), (39, 24), (23, 14), (7, 11)); T('cs_wrockb0', (26, 36), (32, 41), (10, 34)); T('cs_wrockb1', (28, 37), (36, 34), (13, 10)); T('hb_glint1', (16, 34), (27, 34), (36, 33)); T('hb_glint2', (30, 42), (18, 11), (10, 3))
T('cv_xsea', (12, 14), (4, 10)); put(('cv_xsea2', 3, 12), ('S_stal', 25, 7), ('S_stal', 27, 15), ('S_stal', 6, 25), ('S_stal', 42, 22), ('S_stal', 27, 20), ('S_stal', 44, 26), ('S_stal', 5, 30)); T('S_rock0', (26, 9), (29, 17), (34, 21), (7, 9), (9, 28), (45, 30)); T('S_rock1', (27, 9), (26, 8), (30, 17), (35, 21), (6, 9), (8, 28), (23, 34))
# ---- the light in the third pool
h.raws += [(2, x + i, y + j, K.STAMPS['pf_glow']['layers'][2][j][i]) for x, y in ((16, 10), (18, 9), (14, 11)) for i in (0, 1) for j in (0, 1)]
# ---- who's here
L = h.life
L('SPHEAL', 9, 34, 'swims', [(10, 32), (15, 32), (17, 34), (15, 36), (10, 36)], face='right', why='goes round with the stone, twice a day. At slack water it goes round by itself')
L('GEODUDE', 19, 32, 'stands', face='left', why='came in with the stones, and has been getting rounder ever since. It\'s very pleased with it'); L('ROGGENROLA', 12, 29, 'bolts', face='down', why='marbles, with what\'s left of the first one')
L('WUGTRIO', 8, 38, 'bolts', face='right', why='in the ring, keeping an eye out for the stone')
L('KRABBY', 22, 27, 'stands', face='up', why='has the Directorate\'s intake. It\'s brass, there\'s a dial, and the door shuts'); L('BARBARACLE', 23, 31, 'stands', face='right', why='on the weir\'s post at every tide but this one, and doesn\'t know what to do with itself')
L('CLAWITZER', 27, 34, 'swims', [(27, 32), (28, 35)], face='down', why='in with the tide, out with the tide, and takes what comes off the weir'); L('DEWGONG', 31, 40, 'swims', [(30, 41), (31, 45)], face='up', why='comes in out of the wind')
L('SEALEO', 23, 38, 'sleeps', face='left', why='by the fire. It isn\'t cold'); L('WINGULL', 25, 45, 'stands', face='right', why='minding the skiff')
L('GOLEM', 34, 31, 'sleeps', face='right', why='got into the ring last winter and went round with it for a month, and is waiting for the spring tides to go again')
L('GOLISOPOD', 44, 33, 'bolts', face='left', why='six foot of armour, and it\'s off'); L('ARAQUANID', 29, 21, 'walks', [(35, 22)], face='right', why='takes its own water with it, and doesn\'t trust the tide\'s'); L('CETODDLE', 38, 29, 'stands', face='down', why='would like to go in after the stone, and has been told how that ends')
L('LANTURN', 17, 10, 'swims', [(14, 11), (18, 11)], face='left', why='is the light down past the second chamber. She\'s right, don\'t follow it')
L('SLOWPOKE', 21, 12, 'stands', face='left', why='with its tail in, next to somebody it wants to be like'); L('SHELLDER', 20, 13, 'stands', face='up', why='has seen how the other one did it, and has its eye on that tail')
L('SPHEAL', 35, 15, 'stands', face='up', why='came up to see the big one go round. It has been here for three tides and it doesn\'t like to say')
L('WAILMER', 11, 3, 'swims', [(15, 2)], face='right', why='got up here on the highest tide of the year and is the only thing in the pot that\'s any good at rolling')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
