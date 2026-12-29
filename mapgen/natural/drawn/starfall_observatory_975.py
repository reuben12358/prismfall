"""Starfall Observatory (975).
ONE SENTENCE   They built it on top of a mountain to look at the stars, and one of them came down on it: it ploughed in from the north-east, took the corner off the summit, and it's lying at the end of its furrow
               in the middle of the lawn, still warm.
THE BIG THING  The furrow.  It comes out of the sky at the top right, goes between the main terrace and the east wing, and ends in a hole with the star in it.  Everything that used to be in a straight line now goes
               round.
WHO            Whoever came with it, whoever came down to see it, and whoever was here before for the quiet.
SMALL PLACES   1. the star, and who's dancing round it      2. the great house with the dome, and the astrolabe in front of it that the furrow just missed      3. the west lens, in its wood
               4. the east lens, cut off from the house since, with the furniture they carried out      5. the summit and the bridge      6. the forecourt, and the telescope anybody can use
               7. the clouds, which are somebody
2 the forecourt and the wings, 4 the terrace, 6 the summit, 1 the furrow."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 72, 56
lv = np.zeros((H, W), int); m_ = lambda p: Canvas(W, H, '.').area('#', *p)
def ground(n, *polys):
    for p in polys: m = m_(p); lv[m] = np.maximum(lv[m], n)
# ---- the mountain: what's under it first, hanging down into the cloud
ground(1, [(20, 18), (34, 8), (50, 9), (56, 10), (61, 8), (60, 14), (57, 20), (56, 30), (50, 42), (24, 44)]); ground(1, [(4, 22), (20, 30), (25, 42), (22, 46), (12, 41), (5, 37)], [(20, 44), (52, 44), (53, 52), (49, 56), (39, 57), (33, 57), (24, 56.5), (20, 52)], [(44, 40), (68, 24), (68, 32), (63, 38), (56, 41), (50, 45)])
ground(2, [(5, 20.5), (9, 18), (15, 18.5), (19, 21), (24, 28), (27, 31), (26, 37), (25, 42), (18, 41), (12, 38), (6, 34.5), (6.5, 28), (3.5, 24.5)])                                                       # the west wing
ground(2, [(53.5, 19.5), (57, 17), (62, 17.5), (66, 21), (67.5, 27), (65, 33), (60, 36.5), (54, 39.5), (49, 42.5), (45, 43), (45, 39), (49.5, 34), (51.5, 28), (51, 23)])                                    # the east wing
ground(2, [(21, 41), (26, 40), (30, 43), (41, 43), (46, 40), (50, 42), (51.5, 47), (50.5, 53), (44, 54.5), (28, 54.5), (22, 53), (20.5, 47)])                                                                 # the forecourt
ground(3, [(19, 18), (47, 17), (46, 25), (44, 30), (41, 32), (38, 33.5), (33, 33.5), (31, 32), (22, 32), (19, 30.5), (18, 24)])
ground(4, [(20, 17), (48, 16), (47, 20), (45.5, 25), (43.5, 29), (40, 31), (38, 32.5), (33, 32.5), (31, 31), (23, 31), (20.5, 29), (18.8, 24)])                                                                                    # the terrace
ground(5, [(21, 12), (26, 9), (31, 7), (47, 7), (50, 10), (50, 15), (47, 17), (43, 18.5), (39.5, 18), (39, 20), (33, 20), (32.5, 18), (24, 18.5), (19, 17), (18.5, 14.5)])
ground(6, [(22, 11.5), (26, 9), (31, 7), (47, 7), (50, 10), (50, 13), (47, 15), (43, 16), (39.5, 17), (39, 19), (33, 19), (32.5, 17), (27, 16), (24, 17), (21.5, 14)])                                                     # the summit
ground(2, [(41, 40), (44, 38), (50, 37), (49, 44), (40, 44)])
# ---- the furrow, cut into all of it
scar = m_([(73, -2), (73, 5), (64, 12), (55.5, 18), (51.5, 23), (50.5, 29), (47.5, 33), (44, 36.3), (41.5, 38.7), (38, 41), (33, 41.3), (28.5, 39), (28, 36), (31, 33.5), (37, 33), (42.5, 31.5), (45, 27), (47, 21), (51.5, 14), (57, 7), (63, -2)])
lv[scar] = np.where(lv[scar] > 0, 1, 0); land = lv > 0
# ---- the clouds
clouds = Canvas(W, H, '.'); C = lambda *p: clouds.area('w', *p)
C((-1, 38), (3, 37), (7, 39.5), (12, 42), (17, 44), (19, 48), (17, 52), (20, 57), (-1, 57)); C((52, 46), (57, 43), (64, 40), (69, 37), (73, 36), (73, 57), (48, 57), (51, 54)); C((-1, 8), (4, 6), (9, 8), (12, 11), (8, 14), (2, 13), (-1, 14)); C((10, 1), (16, 0), (20, 2.5), (17, 5), (11, 4.5)); C((52, 2), (57, 1), (58, 4), (54, 5.5))
C((66, 12), (73, 9), (73, 18), (69, 17)); C((-1, 26), (2, 25), (4, 29), (3, 33), (-1, 34)); C((23, 4), (28, 3), (29, 5.5), (25, 6.5)); C((43, 3), (47, 2.5), (47, 5), (44, 5.5))
# ---- floors: the forecourt and the terrace are paved, the summit is paved round the lens, and the paths to the wings are only trodden.  The furrow is burnt
puff = Canvas(W, H, '.'); U = lambda *p: puff.area('w', *p)                                                                                                       # where one stands on another
U((1, 42), (5, 40.5), (9, 43), (12, 47), (8, 49), (3, 47)); U((-1, 50), (4, 51), (8, 53.5), (15, 51), (17, 54), (14, 58), (-1, 58)); U((57, 48), (61, 45.5), (66, 46), (69, 49), (64, 52), (59, 51.5)); U((63, 41.5), (68, 39.5), (74, 39), (74, 44), (68, 45)); U((54, 53), (59, 53.5), (66, 55), (74, 52), (74, 58), (53, 58)); U((-1, 8.5), (3, 7.5), (6, 9), (4, 11.5), (-1, 11)); U((69, 11.5), (74, 10.5), (74, 15.5), (70, 15)); U((12, 1), (16, 0.5), (17, 2.5), (13, 3.5))
d = Canvas(W, H, '.'); F = lambda k, *p: d.area(k, *p)
F('_', (24, 42.5), (31, 44.5), (41, 44.5), (47, 42.5), (48.5, 47), (47, 52), (39, 52.5), (39, 57), (33, 57), (33, 52.5), (25, 51), (23, 47))
F('_', (23, 24), (33, 24), (33, 20), (39, 20), (41, 23), (41, 27), (38, 30), (28, 30), (28, 32), (24, 32), (22, 27)); F('_', (33, 9), (39, 9), (41, 11), (41, 15), (39, 16), (39, 20), (33, 20), (33, 16), (31, 14), (31, 11))
d.run('=', 4, (26, 32), (26, 35)); d.run('=', 3, (26, 35), (24, 35), (19, 34), (15, 30), (14, 28)); d.run('=', 3, (24, 34), (24, 38), (25, 43)); d.run('=', 3, (47, 45), (49, 40), (53, 37), (57, 33), (58, 28), (57, 23)); d.run('=', 2, (15, 28), (11, 24), (9, 23))
d.g[scar] = '+'
G = lambda k, *p: d.area(k, *p, on='.')
G('v', (6, 22), (10, 19), (12, 21), (9, 25), (6, 27)); G('v', (16, 20), (19, 22), (22, 28), (24, 32), (20, 32), (17, 27)); G('v', (6, 29), (11, 29), (14, 33), (18, 37), (23, 40), (18, 41), (11, 37), (7, 34)); G('y', (22, 41), (26, 44), (23, 47), (24, 52), (21, 50), (20, 45)); G('y', (48, 43), (51, 44), (51, 52), (46, 53), (49, 48))
G('v', (52, 27), (55, 26), (56, 30), (52, 33), (50.5, 34)); G('v', (59, 18), (63, 19), (66, 22), (66, 26), (62, 23), (59, 22)); G('v', (60, 30), (65, 29), (64, 33), (58, 37), (53, 39), (55, 35)); G('v', (22, 12), (26, 10), (30, 8), (31, 10), (27, 13), (26, 16), (22, 15)); G('v', (42, 8), (47, 8), (49, 11), (49, 13), (45, 15), (42, 14), (44, 11)); G('v', (41, 19), (47, 17), (46, 23), (44, 28), (41, 30), (42, 24)); G('v', (19, 24), (21, 24), (22, 29), (19, 28))
d.g[~land & (d.g != '.')] = '.'; COVER = d.text(); KEY = dict(v='tg_violet', y='tg_straw')
L4 = [K.P1('L_f%d' % i) for i in range(4)]
h = Sketch(W, H, 60, rock('slate'), "0-55| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'pale'), ('patch', 'S_floorpatch_'), ('patch', 'E_floorpatch_')], steps='slate', shade='n', ground=[[L4[0], L4[1]], [L4[2], L4[3]]])
h.ridges = True; h.ht = lv.copy(); rl = h.roles(); ww = clouds.g == 'w'; ww &= ~land; h.ht = np.where(puff.g == 'w', 2, 1) * ww; cr_ = h.roles(); h.ht[:] = 0
ROCK, CLOUD = rock('slate')['rock'], rock('chalk')['rock']; SKY = [K.P1('lm_deep0'), K.P1('lm_deep3')]
BRIDGE = {(x, y) for y in range(0, 9) for x in range(33, 40 if y < 3 else 39)}
STEPS_ = {(x, y): 'slate' for x0, x1, y0, y1 in ((33, 38, 18, 19), (24, 27, 30, 31), (34, 37, 31, 32), (33, 38, 53, 55)) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
bm = np.zeros((H, W), bool); [bm.__setitem__((y, x), True) for x, y in BRIDGE]; bm[9:11, 33:39] = True; bs = shapes(bm)
def ink():
    for y in range(H):
        for x in range(W):
            sky = SKY[(x * 7 + y * 3) % 2]
            if (x, y) in STEPS_: h.raws += [(0, x, y, ROCK['c']), (1, x, y, K.P1('st_slate%d' % (0 if (x - 1, y) not in STEPS_ else 2 if (x + 1, y) not in STEPS_ else 1))), (2, x, y, 0)]; continue
            if (x, y) in BRIDGE: h.raws += [(0, x, y, sky), (1, x, y, themes.TINT['street_pale'][0] + int(bs[y, x]))]; continue
            if ww[y, x]: r = cr_.get((x, y)); h.raws += [(0, x, y, sky if r and puff.g[y, x] != 'w' else CLOUD['c']), (1, x, y, CLOUD[r] if r else 0)]; continue
            if not land[y, x]: h.raws += [(0, x, y, sky), (1, x, y, 0)]; continue
            r = rl.get((x, y)); near = lv[max(0, y - 1):y + 2, max(0, x - 1):x + 2]
            if r: h.raws += [(0, x, y, sky if (near == 0).any() else L4[(y % 2) * 2 + x % 2]), (1, x, y, ROCK[r])]
ink()
for n, x, y in (# the house, with its back to the summit, and what it was built for
                ('lb_council', 21, 18), ('mn_oculus', 36, 11), ('mn_oculus', 14, 23), ('mn_oculus', 58, 23), ('lm_viewer', 41, 29), ('lm_viewer', 46, 51), ('lm_bench', 44, 52), ('lm_viewer', 23, 14),
                ('lm_mast', 28, 9), ('lm_monitors', 42, 11), ('lm_rack', 44, 11), ('lm_arclamp', 32, 13), ('lm_arclamp', 40, 12), ('lm_arclamp', 23, 27), ('lm_arclamp', 28, 27), ('lm_arclamp', 32, 50), ('lm_arclamp', 39, 50),
                ('pf_signpost', 31, 49), ('fw_brazier', 42, 44), ('lm_statue', 27, 45), ('lm_bench', 24, 48), ('lm_topiary', 34, 27), ('lm_topiary', 40, 27),
                # the star
                ('ak_boulder', 38, 34), ('cr_yellow_c', 37, 38), ('cr_yellow_e', 42, 36), ('cr_clear_c', 41, 39), ('pf_glow', 38, 39), ('pf_glow', 41, 34), ('fw_smoke_w', 39, 32), ('fw_smoke_w', 41, 33), ('fw_smoke_a', 40, 31),
                *[('gd_crack%d' % k, x, y) for k, x, y in ((0, 44, 33), (1, 46, 30), (0, 47, 26), (1, 49, 24), (0, 50, 21), (1, 52, 18), (0, 54, 15), (1, 57, 12), (0, 36, 40), (1, 33, 38), (0, 48, 28), (1, 31, 36), (0, 51, 17), (1, 56, 10))],
                # what they carried out of the house when it hit
                ('wr_tent_w', 61, 27), ('mn_books2', 60, 32), ('mn_books2', 63, 24), ('mn_globe', 60, 26), ('mn_trunk_open', 59, 30), ('mn_trunk', 65, 27), ('hb_boxes', 57, 35), ('mn_clock', 65, 24), ('lm_case', 55, 32),
                # stone it threw
                ('nr_ruin', 47, 17), ('nr_col', 48, 20), ('nr_colfall', 52, 26), ('x_boulder_slate', 53, 22), ('x_boulder_slate', 29, 36), ('S_rubble1', 31, 39), ('x_boulder_slate', 46, 34), ('S_rubble0', 47, 32), ('S_rubble1', 53, 28)): h.put(n, x, y)
SUN = K.STAMPS['lm_sun']['layers'][0]; h.raws += [(z, 34 + i, 21 + j, int(SUN[j][i]) if z == 0 else 0) for j in range(5) for i in range(5) for z in (0, 1)]
B, N, P, D = 'nt_pine_blue', 'x_tree_night', 'nt_pine_purp', 'nt_tree_blue'
for n, x, y in ((B, 11, 19), (D, 13, 19), (B, 16, 19), (B, 18, 21), (N, 5, 24), (B, 7, 27), (D, 5, 29), (B, 9, 32), (N, 19, 25), (B, 18, 28), (B, 21, 30), (B, 7, 32), (P, 12, 36), (P, 15, 36), (P, 14, 38), (P, 17, 39),
                (B, 61, 17), (D, 62, 20), (B, 65, 21), (B, 56, 18), (N, 62, 33), (B, 59, 35), (B, 55, 37), (B, 65, 30), (B, 22, 12), (N, 24, 9), (B, 30, 7), (B, 45, 8), (B, 43, 7),
                (B, 45, 18), (N, 43, 20), (B, 44, 24), (B, 42, 26), (B, 19, 26), (D, 20, 42), (B, 21, 46), (B, 22, 49), (B, 49, 43), (D, 48, 46), (B, 48, 49)): h.tree(n, x, y)
# ---- where it came from
for n, x, y in (('gd_sheen0', 61, 7), ('gd_sheen2', 62, 5), ('gd_sheen0', 63, 6), ('gd_sheen1', 64, 5), ('gd_sheen0', 65, 4), ('gd_sheen2', 66, 4), ('gd_sheen1', 67, 3), ('gd_sheen0', 68, 2), ('gd_sheen2', 69, 2), ('gd_sheen0', 70, 1), ('gd_sheen1', 71, 0), ('cr_yellow_c', 59, 11), ('cr_clear_c', 55, 13)): adrift(h, n, x, y)
L = h.life
L('CLEFABLE', 40, 40, face='up', why='leads the dance')
L('CLEFAIRY', 37, 40, face='up', why='in the ring round the star')
L('CLEFAIRY', 36, 37, face='right', why='in the ring')
L('CLEFAIRY', 37, 34, face='down', why='in the ring')
L('CLEFAIRY', 42, 38, face='left', why='in the ring')
L('CLEFAIRY', 33, 36, face='right', why="isn't in the ring yet.  She's counting herself in")
L('MINIOR_7', 45, 30, face='down', why='came with the star, and fell off on the way in')
L('MINIOR_10', 49, 22, face='left', why='the same')
L('MINIOR_12', 53, 16, 'flies', [(57, 11), (52, 19)], why='the same, and has worked out how to get off the ground again')
L('METANG', 47, 23, face='down', why="felt it land from the other side of the country")
L('BELDUM', 48, 27, 'flies', [(44, 32), (49, 24)], why='goes up and down the furrow, picking up the iron')
L('BELDUM', 42, 34, face='left', why='is stuck to the star')
L('BEHEEYEM', 43, 14, face='up', why='waits on the summit with its bag packed.  It says somebody is coming for it')
L('ELGYEM', 42, 14, face='up', why='waits with it')
L('ELGYEM', 41, 9, face='up', why='waits with it, a bit nearer')
L('GOTHITELLE', 30, 12, face='up', why="reads what is going to happen, and writes down only the good parts")
L('NOCTOWL', 12, 27, face='right', why='keeps the west lens, and does not like being looked back at')
L('HOOTHOOT', 11, 30, face='up', why='learning to stay awake')
L('HOOTHOOT', 17, 29, 'sleeps', why='not learning to stay awake')
L('UMBREON', 20, 36, face='down', why='sits in the purple trees, where the moon gets through')
L('ORBEETLE', 61, 31, face='up', why='has read everything they carried out, and is waiting for them to carry out some more')
L('BLIPBUG', 62, 32, 'walks', [(62, 30)], why='brings the next one')
L('BLIPBUG', 59, 32, face='right', why='is on page two')
L('ALTARIA', 60, 45, 'sleeps', why='that one is not a cloud')
L('SWABLU', 57, 47, 'sleeps', why='nor is that')
L('SWABLU', 65, 44, 'sleeps', why='nor that')
L('SWABLU', 10, 47, 'flies', [(6, 43), (12, 50)], why="was a cloud until a minute ago")
L('DRAGONITE', 20, 6, 'flies', [(10, 16), (2, 24), (12, 34), (30, 5)], why='brings the post up.  Nobody else will')
