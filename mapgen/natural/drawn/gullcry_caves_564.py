"""Gullcry Caves (564).
1. What it is: a cave the sea comes up into, and you can see on every wall how far.
2. The one big thing: the tide mark.  It's one line and it goes the whole way round.  Under it the rock's green and the floor's black and wet; over it it's dry; and over that, where the gulls are, it's white.  In the
   middle, under the hole in the clifftop, there's a stack with the daylight on it and most of the gulls.
3. Who lives here: everybody knows which side of the line they live on.  Under it, what wants to be covered twice a day; on it, what waits to see what's been left; over it, what can fly.
4. Small places: Asta's cove, with the salt that isn't on anybody's books; the landing between the pools, and the first of the bars; the gallery with the spring; the roost, and the shaft in the floor of it; the boat in
   the back pool, that came in on one big tide and has been waiting for another; what's behind the weed.
1 the cove, the bars and the shelf, 4 the gallery and the roost.  The bars, and what's either side of them, are the old map's own squares."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 46, 40
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); lv = Canvas(W, H, '1'); T = lambda n, *p: lv.area(n, *p); box = lambda ch, x0, y0, x1, y1: d.g.__setitem__((slice(y0, y1 + 1), slice(x0, x1 + 1)), ch)
# ---- the smugglers' cove, and the way in from the camp
R((2, 33), (5, 30), (11, 29), (12, 27), (18, 27), (20, 29), (17, 30), (17, 35), (14, 37), (10, 38), (10, 41), (5, 41), (5, 38), (2, 37))
# ---- the pearl cove, over the first bar
R((24, 31), (28, 31), (30, 33), (28, 36), (24, 36))
# ---- the landing, the shelf, the way down to the back pool, and the crack behind the weed
R((21, 13), (29, 13), (28, 16), (26, 17), (21, 17)); R((34, 13), (40, 13), (40, 23), (38, 26), (39, 30), (39, 34), (36, 37), (32, 37), (31, 33), (33, 28), (36, 26), (34, 24)); R((42, 16), (44, 14), (46, 16), (46, 20), (44, 22), (42, 20)); box('.', 40, 18, 41, 18)
# ---- the gallery and the roost, up in the dry
R((4, 11), (6, 7), (11, 5), (17, 3), (21, 5), (21, 13), (13, 13), (13, 17), (5, 17)); R((20, 5), (24, 1), (31, 1), (31, -1), (35, -1), (36, 3), (38, 6), (38, 13), (20, 13))
T('4', (3, 2), (39, -2), (39, 12.9), (13, 12.9), (13, 18), (3, 18)); lv.g[13:16, 13:40] = '1'
# ---- the sea, a row at a time, so that it lies against the bars the way it did
for y, *runs in ((16, (18, 21), (26, 27)), (17, (18, 22), (28, 32)), (18, (15, 22), (26, 33)), (19, (15, 22), (25, 33)), (20, (15, 22), (24, 33)), (21, (14, 22), (24, 33)), (22, (13, 21), (24, 33)), (23, (12, 19), (24, 33)), (24, (12, 19), (22, 33)), (25, (12, 16), (21, 32)), (26, (12, 16), (20, 30)), (27, (13, 16), (20, 26)), (31, (17, 21)), (32, (17, 21))):
    for x0, x1 in runs: d.g[y, x0:x1 + 1] = '~'
d.area('#', (27.6, 20), (29.5, 18.6), (31.4, 20), (31.4, 22), (30, 23.4), (28, 22.4)); d.area('~', (31, 34), (33, 34), (34, 37), (31, 37)); box('~', 13, 8, 14, 15); box('~', 13, 13, 16, 15)
# ---- and the bars
BARS = [(x, 33) for x in range(17, 24)] + [(17, 27), (17, 26), (17, 25), (18, 25), (19, 25), (20, 25), (20, 24), (20, 23), (21, 23), (22, 23), (23, 23), (23, 22), (23, 21), (23, 20), (23, 19), (24, 19), (24, 18), (24, 17), (24, 16), (25, 17), (26, 17)]
for x, y in BARS + [(27, 17), (16, 32), (16, 33)]: d.g[y, x] = '.'
# ---- how far up it comes: the floor's black to there
w = lambda *p: d.area('_', *p, on='.')
w((13, 27), (20, 27), (20, 30), (17, 30), (17, 37), (14, 36), (13, 33), (11, 31), (11, 29)); w((24, 31), (26, 31), (27, 34), (26, 37), (24, 37)); w((21, 15), (23, 14), (27, 14), (30, 16), (27, 18), (21, 18)); w((34, 15), (36, 16), (37, 20), (36, 24), (37, 27), (35, 29), (34, 26)); w((31, 33), (34, 32), (36, 34), (35, 38), (31, 38)); w((41, 18), (43, 17), (45, 18), (44, 22), (42, 21))
COVER = d.text()
G4 = [[K.P1('S_f0'), K.P1('S_f1')], [K.P1('S_f3'), K.P1('S_f2')]]
h = Dyed(W, H, 57, rock('basalt'), "0-39| 1", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='basalt', shade='n', hedge='ash', ground=G4, ease=False)
ground = h.c != '#'; low = lv.g.astype(int); low[16:, :][h.c[16:, :] == '~'] = 1
iy, ix = ND.distance_transform_edt(~ground, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ground, low, low[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.wet &= h.c == '~'
# ---- green under the mark, white where the gulls are
A = lambda *p: Canvas(W, H, '.').area('#', *p)
sea = h.wet.copy(); sea[:13] = False; stack = A((27, 18), (32, 18), (32, 24), (27, 24)) & ~ground; roost = A((19, -1), (39, -1), (39, 9), (34, 7), (24, 7), (19, 8)) & ~ground
weed = ND.binary_dilation(sea, np.ones((3, 3)), iterations=2) & ~stack; h.dyed = [(weed, 'moss'), (stack | roost, 'bone')]
# ---- what the tide counts on stays as it was, square for square
h.keep(564, (16, 22, 24, 27), (22, 16, 27, 21), (17, 31, 21, 32), (17, 33, 23, 33))
def late(L, was=h.late):
    for y, x in np.argwhere(~ground):
        k = int(far[y, x])
        if k > 3 and (x, y) not in h.pieces: L[0, y, x] = K.P1('S_m%d%s' % (min(3, k - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])); L[2, y, x] = L[2, y, x] or 505
    was(L)
h.late = late
h.flight(25, 10, 3, 3, 'basalt'); h.flight(35, 10, 3, 3, 'basalt')
P = lambda *t: [h.put(*q) for q in t]
STONE, CHIP = 28380, 28381
over = lambda name, *at: [h.raws.append((2, x, y, K.P1(name))) for x, y in at]
# ---- Asta's cove.  The salt's hers
P(('pf_signpost', 10, 33), ('hb_boat1', 12, 35), ('hb_salt0', 3, 33), ('hb_barrels', 6, 30), ('hb_boxes', 3, 35), ('cv_lamp_on', 8, 30), ('cv_lamp_on', 9, 36), ('S_stal', 4, 31), ('hb_barrel2', 5, 36)); h.tile('wr_sacks', (5, 34), (6, 34)); h.tile('hb_rope', (11, 36), (15, 35)); h.tile('hb_bollard0', (15, 34)); h.tile('cv_chalkx', (7, 35))
for t, y in (('cv_raft_t', 32), ('cv_raft_m', 33), ('cv_raft_b', 34)): h.tile(t, (16, y))
h.tile('cv_raft_m', (16, 28))
# ---- the line itself: what the last one left
h.tile('cv_wrack', (11, 32), (12, 33), (13, 35), (26, 34), (24, 14), (37, 18), (37, 25)); h.tile('cv_kelp0', (12, 28), (14, 31), (24, 35), (22, 14), (36, 21), (35, 31), (42, 19)); h.tile('cv_kelp1', (17, 29), (15, 30), (25, 32), (26, 14), (35, 24), (34, 33), (43, 20)); h.tile('hb_glint0', (12, 30), (25, 34), (34, 20), (36, 27)); h.tile('hb_glint2', (15, 36), (27, 15), (35, 17), (36, 34)); P(('cv_drift', 10, 30), ('cv_drift', 36, 23))
h.tile(STONE, (18, 29), (39, 24), (30, 32)); h.tile(CHIP, (19, 29), (27, 35), (38, 28), (34, 27))
# ---- the landing
P(('cv_lamp_on', 28, 13), ('hb_barrel', 22, 12)); h.tile('hb_rope', (24, 13)); h.tile('cv_chalkx', (23, 13))
# ---- the gallery, and the spring
P(('S_stal', 6, 9), ('S_stal', 7, 8), ('S_stal', 5, 14), ('cv_lamp_on', 9, 6), ('cr_blue_t', 19, 4), ('cr_blue_e', 16, 5), ('pf_whalebone', 6, 14)); h.tile('cr_blue_c', (19, 8), (15, 6), (8, 13)); h.tile(STONE, (12, 8), (15, 8), (12, 6)); h.tile(CHIP, (7, 12), (15, 9))
# ---- the roost, and the shaft
h.tile('cv_hole', (29, 5)); h.tile('cv_nest', (24, 3), (25, 3), (27, 2), (28, 2), (36, 6), (36, 7)); h.tile('cv_guano', (25, 4), (26, 2), (22, 5), (27, 3), (35, 6), (36, 8), (29, 2), (23, 6)); P(('cv_lamp_on', 31, 4), ('cv_post', 28, 3), ('pf_whalebone', 22, 6), ('S_stal', 21, 7), ('S_stal', 34, 1)); h.tile('hb_rope', (30, 3)); h.tile(STONE, (30, 1), (33, 8)); h.tile(CHIP, (26, 7), (34, 7), (22, 8))
# ---- the stack
over('cv_nest', (29, 21), (30, 20)); over('cv_guano', (28, 21), (31, 21), (29, 20))
for x, y in ((28, 16), (30, 18), (31, 20), (27, 19)): h.put('cv_shaft', x, y, 99)
# ---- the shelf, the weed, and what's behind it
P(('cv_lamp_on', 39, 13), ('hb_keg', 38, 14), ('S_stal', 39, 20), ('S_stal', 38, 21)); over('cv_kelp1', (40, 18), (41, 18)); h.tile('cv_kelp0', (39, 17), (39, 19)); h.tile('hb_rope', (38, 16))
P(('cv_xsea2', 45, 17), ('cr_teal_t', 43, 14)); h.tile('cv_xsea', (45, 19), (42, 20)); h.tile('cr_teal_c', (44, 15), (45, 20)); h.put('pf_glow', 43, 17, 99)
# ---- the back pool, and the boat
P(('hb_boat2', 31, 34), ('cv_lamp_off', 37, 32), ('S_stal', 38, 28)); h.tile('hb_glint0', (33, 36)); h.tile('hb_keg', (38, 33)); h.tile('hb_rope', (35, 33)); h.tile('cv_guano', (37, 34))
# ---- the pearl cove
P(('cv_lamp_on', 28, 31),); h.tile('mn_shards', (26, 33))
# ---- who lives here
h.life('PELIPPER', 30, 21, 'flies', [(30, 21)], face='down', why="has the top of the stack, and the whole of the daylight")
h.life('WINGULL', 28, 18, 'flies', [(28, 18), (32, 18), (33, 23), (29, 25), (26, 22)], face='right', why="round and round the stack.  When they all go up at once the tide's on the turn")
h.life('WINGULL', 31, 24, 'flies', [(31, 24), (26, 23), (27, 19), (31, 17), (33, 20)], face='left', why="the other way round, which causes trouble")
h.life('WATTREL', 30, 8, face='down', why="stands at the edge of the roost and shouts down at the Wingull on the stack.  They say they were here first.  So does it")
h.life('PELIPPER', 26, 5, 'sleeps', face='down', why="on her eggs.  Her bill's open a bit, in case")
h.life('KRABBY', 13, 32, 'walks', [(13, 32), (13, 33), (13, 34), (13, 33)], face='down', why="keeps to the line.  It walks the edge of the last tide till the next one comes and moves it")
h.life('KRABBY', 14, 33, face='left', why="the same, and they've met, and neither can go round because they only go sideways")
h.life('CLOBBOPUS', 26, 35, face='up', why="has found something shut and is knocking")
h.life('DELIBIRD', 8, 34, face='left', why="on Asta's books.  Carries the salt over the cliff in his tail and has never once asked what it is")
h.life('SEEL', 18, 20, 'swims', [(18, 20), (20, 19), (21, 21), (17, 22), (16, 21)], face='right', why="in the deep pool, waiting till there's enough on the bars to go over them")
h.life('BUIZEL', 26, 25, 'swims', [(26, 25), (24, 26), (23, 25), (25, 24)], face='left', why="up and down the far side, waiting for the same thing, to come back")
h.life('SPHEAL', 37, 21, face='down', why="claps when the water comes in and claps when it goes out")
h.life('SEALEO', 36, 26, 'sleeps', face='left', why="stopped clapping years ago")
h.life('CORSOLA', 43, 19, face='left', why="behind the weed, where the sea gets in and the crabs don't")
h.life('EISCUE', 10, 8, face='right', why="stands by the spring because it's the coldest thing in here, with its head as near as it can get it")
h.life('SNOM', 17, 6, 'sleeps', face='down', why="on the ice that's grown round the hole in the wall, eating it, asleep")
h.life('OCTILLERY', 32, 36, 'swims', [(32, 36), (33, 36)], face='up', why="came in with the boat.  It's the only one of them that likes it here")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
