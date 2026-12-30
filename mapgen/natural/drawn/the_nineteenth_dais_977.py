"""The Nineteenth Dais (977).
ONE SENTENCE   Eighteen pieces of the country have flown up here and sat down in a ring, each with its own ground and somebody who lives on it, and in the middle is a pillar that nobody asked for.
THE BIG THING  The ring, which isn't a round one: every piece came as it was, big or small, and hangs down in the sky in its own colour of rock.  You go round it and it's a walk through all of Velmora in
               three minutes.  The altar stands in the hole in the middle, up two steps, and the grass has died round Falk's pillar behind it.
WHO            One for each Plate.  Nobody caught them and nobody brought them.
SMALL PLACES   Eighteen of them, each a few steps across; and the plain one, last, with nothing on it but an Eevee.
1 the ring and the bridge, 3 the dais.  The sea's a long way down."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 52, 52
lv = np.zeros((H, W), int); own = np.zeros((H, W), int); m_ = lambda p: Canvas(W, H, '.').area('#', *p)
def piece(k, top, *under):
    """one piece of the country: its ground, and what hangs under it, a line at a time"""
    for n, p in enumerate(under): m = m_(p) & (lv == 0); lv[m] = -1 - n; own[m] = k
    m = m_(top) & (own == 0) | m_(top) & (lv < 0); lv[m] = 1; own[m] = k
piece(1, [(20, 34), (23, 37), (23, 42), (19, 44), (14, 43.5), (12, 40.5), (15, 37.5)], [(13, 42), (22.5, 41), (22, 44.5), (18, 45.5), (14, 44.5)], [(15, 44), (21, 43.5), (18, 47)])                                   # flame
piece(2, [(17.5, 31), (20, 34), (15, 37.5), (12, 40.5), (7, 40), (5.5, 36.5), (10, 33.5)], [(6, 38), (13, 38.5), (12, 41.5), (8, 41.5)], [(7.5, 40), (11, 40), (9.5, 44)])                                             # splash
piece(3, [(16.5, 28), (17.5, 31), (10, 33.5), (6.5, 35), (3, 33), (3.5, 29.8), (9, 28.5)], [(3, 32), (7, 33), (6, 36.5), (3.5, 35)])                                                                                 # zap
piece(4, [(16, 24.5), (16.5, 28), (9, 28.5), (3.5, 29.8), (0.8, 27), (2, 23.6)], [(1, 26), (4, 28), (3, 31.5), (1.5, 29.5)])                                                                                         # meadow
piece(5, [(16.3, 21), (16, 24.5), (2, 23.6), (4, 20), (8, 18.5)])                                                                                                                                                     # icicle
piece(6, [(18, 17.5), (16.3, 21), (8, 18.5), (5, 16), (7, 12), (12, 14)]); piece(7, [(19.6, 14.6), (18, 17.5), (12, 14), (7, 12), (8.5, 7.5), (13.5, 9.5)]); piece(8, [(22.5, 12.6), (19.6, 14.6), (13.5, 9.5), (12.5, 5), (17, 3.8), (20.5, 8)])   # fist, toxic, earth
piece(9, [(26, 12.4), (22.5, 12.6), (20.5, 8), (19.5, 3), (23, 0.8), (26, 4)]); piece(10, [(29.5, 12.6), (26, 12.4), (26, 4), (29, 2.5), (32.5, 4), (31.5, 8)]); piece(11, [(32, 15), (29.5, 12.6), (31.5, 8), (32.5, 4), (38, 4.2), (38.5, 8)])     # sky, mind, insect
piece(12, [(34.5, 17.5), (32, 15), (38.5, 8), (43, 8), (43.5, 12), (39, 14.5)]); piece(13, [(35.8, 21), (34.5, 17.5), (39, 14.5), (43.5, 12), (47.5, 14), (46, 18), (41, 20)])                                         # stone, spooky
piece(14, [(36, 24.5), (35.8, 21), (41, 20), (46, 18), (50.5, 20), (49, 24)], [(47, 22), (50.5, 21), (50, 25.5), (47, 26)])                                                                                          # draco
piece(15, [(35.5, 28), (36, 24.5), (49, 24), (50.2, 27), (47, 29.8), (41, 28.8)], [(46, 28), (50, 26.5), (49.5, 30), (47, 31)])                                                                                      # dread
piece(16, [(34.5, 31), (35.5, 28), (41, 28.8), (47, 29.8), (48.5, 33), (44, 36), (40, 33.5)], [(43, 34), (48.5, 32), (47.5, 35.5), (44, 37)], [(45, 35.5), (47.5, 34.5), (46.5, 39)])                                   # iron
piece(17, [(32, 34), (34.5, 31), (40, 33.5), (44, 36), (45, 39.5), (40.5, 40.5), (36.5, 37.5)], [(39, 39), (45, 38), (44.5, 41), (41, 42)], [(41, 41), (44, 40.5), (43, 43.5)])                                        # pixie
piece(18, [(29, 37), (32, 34), (36.5, 37.5), (40.5, 40.5), (38, 43.5), (32, 43), (29, 42)], [(30, 41.5), (39, 41.5), (37, 44.5), (32, 44.5)], [(33, 43.5), (37, 43.5), (35, 47)])                                       # blank
piece(20, [(22, 37), (30, 36.5), (30, 43), (29.5, 47), (31, 49.5), (31, 53), (21.5, 53), (21.5, 50), (22.5, 47), (22, 43)]); piece(20, [(23, 30), (30, 30), (30, 38), (23, 38)])                                                            # the way in
hall = m_([(19.5, 20), (22, 15.6), (24, 14.2), (28.5, 14.3), (32.5, 19), (33.2, 24), (31.5, 28.5), (28.5, 30.5), (23, 30.3), (20, 28), (18.6, 24)]); low = m_([(19.5, 24), (33, 24), (32, 29.5), (28.5, 31.7), (23, 31.5), (19.5, 29)])
lv[low] = np.where(own[low] == 0, 2, 2); own[low] = 19; lv[hall] = 3; own[hall] = 19
clouds = Canvas(W, H, '.'); C = lambda *p: clouds.area('w', *p)
C((-1, 44), (4, 42.5), (9, 45), (13, 48), (20, 49.5), (19, 53), (-1, 53)); C((33, 49), (39, 46.5), (45, 44.5), (53, 42), (53, 53), (32, 53)); C((-1, 9), (3, 8), (5, 10.5), (2, 13), (-1, 13)); C((44, 2), (50, 1), (52, 4), (47, 6)); C((3, 0), (9, -1), (10, 3), (5, 3.5)); C((-1, 17), (2, 17), (2, 20.5), (-1, 21)); C((17.5, 30.5), (20, 30.5), (21.5, 33), (20, 35), (18.5, 33.5)); C((33, 14.5), (34.5, 18), (34, 20.5), (32.8, 17)) ; C((8, 42), (12, 42.5), (15, 46), (10, 47)); C((42, 38.5), (47, 37.5), (50, 40), (45, 42.5)); C((0, 31), (3, 33.5), (6, 37), (3, 39), (-1, 37)); C((48, 26), (53, 25), (53, 30), (50, 30.5)); C((51, 9), (47, 9), (48, 11), (53, 12.5))
puff = Canvas(W, H, '.'); U = lambda *p: puff.area('w', *p)                                                                                                       # where one stands on another
U((-1, 46.5), (3, 44.5), (7, 46), (9, 49), (5, 51), (-1, 50.5)); U((8, 50), (13, 49.5), (17, 51.5), (16, 53), (7, 53)); U((40, 48), (45, 46.5), (49, 47.5), (47, 50.5), (41, 51)); U((49, 44), (53, 43.5), (53, 47), (50, 46.5)); U((34, 51), (38, 50.5), (40, 53), (33, 53)); U((-1, 33), (2, 34), (2, 37), (-1, 37.5)); U((5, -1), (8, -1), (8, 1.5), (5, 1.5)); U((46, 2.5), (49, 2), (50, 4), (47, 4.5))
d = Canvas(W, H, '.'); COVER = d.text(); KEY = {}
PAVE = [K.P1('lm_pave%d' % i) for i in range(4)]
h = Sketch(W, H, 60, rock('chalk'), "0-51| 0", COVER, KEY, water=('auto', 'Sea deep', 'rejuvenation'), steps='chalk', shade='n', ground=[[PAVE[0], PAVE[1]], [PAVE[2], PAVE[3]]])
h.ridges = True; land = own > 0; ww = (clouds.g == 'w') & ~land; T = np.where(lv > 0, lv, 0)
depth = np.where(lv > 0, lv + 10, np.where(lv < 0, 10 + lv, 0)); h.ht = depth.copy(); rl = h.roles(); h.ht = np.where(puff.g == 'w', 2, 1) * ww; cr_ = h.roles(); h.ht[:] = 0
RK = {1: 'basalt', 2: 'moss', 3: 'grey', 4: 'moss', 5: 'ice', 6: 'sand', 7: 'night', 8: 'brown', 9: 'chalk', 10: 'bone', 11: 'moss', 12: 'grey', 13: 'night', 14: 'rust', 15: 'basalt', 16: 'slate', 17: 'bone', 18: 'chalk', 19: 'chalk', 20: 'chalk'}; ROCK = {k: rock(v)['rock'] for k, v in RK.items()}
SEA = RC.vauto('rejuvenation', 'Sea deep', 0); CLOUD = rock('chalk')['rock']
FL = {1: 'L_floorpatch_', 2: 'gp', 3: 'iron', 4: 'gp', 5: 'wf_s', 6: 'cs_wet_', 7: 'wf_n', 8: 'E_floorpatch_', 9: 'top', 10: 'dusk', 11: 'wf_g', 12: 'S_floorpatch_', 13: 'wf_e', 14: 'top', 15: 'wf_n', 16: 'slate', 17: 'gp'}
STEPS_ = {(x, y) for y in (29, 30, 31) for x in range(24, 29)}
sh = {k: shapes(own == k) for k in FL}
def ink():
    for y in range(H):
        for x in range(W):
            k = int(own[y, x])
            if (x, y) in STEPS_: h.raws += [(0, x, y, PAVE[0]), (1, x, y, K.P1('st_chalk%d' % (0 if x == 24 else 2 if x == 28 else 1))), (2, x, y, 0)]; continue
            if ww[y, x]: r = cr_.get((x, y)); h.raws += [(1, x, y, SEA)] if r and puff.g[y, x] != 'w' else [(0, x, y, CLOUD['c'])]; r and h.raws.append((2, x, y, CLOUD[r])); continue
            if not k: h.raws.append((1, x, y, SEA)); continue
            r = rl.get((x, y)); near = own[max(0, y - 1):y + 2, max(0, x - 1):x + 2]
            if r: h.raws += [(0, x, y, SEA if (near == 0).any() else ROCK[k]['c'] if lv[y, x] < 0 else PAVE[(y % 2) * 2 + x % 2]), (1, x, y, ROCK[k][r])]; continue
            if lv[y, x] < 0: h.raws.append((0, x, y, ROCK[k]['c'])); continue
            f = FL.get(k); s = int(sh[k][y, x]) if f else 0
            if f == 'top': h.raws.append((0, x, y, ROCK[k]['c']))
            elif f == 'gp': h.raws.append((1, x, y, K.GRASS_PATCH[y % 2][x % 2][s])) if s else h.raws.append((0, x, y, int(K.SH_GRASS[y % 2][x % 2])))
            elif f in ('iron', 'dusk', 'slate'): h.raws.append((1, x, y, themes.TINT['street_' + f][0] + s))
            elif f: h.raws.append((1, x, y, K.P1('%s%02d' % (f, s))))
ink()
def lay(k, *p):
    """what grows on a piece: never on its rim"""
    m = Canvas(W, H, '.').area('#', *p); h.singles += [(k if isinstance(k, int) else K.P1(k), int(x), int(y)) for y, x in np.argwhere(m & (lv > 0)) if (x, y) not in rl]
def water(k, *p):
    m = h.two(Canvas(W, H, '.').area('#', *p) & (own == k) & (lv > 0) & np.array([[(x, y) not in rl for x in range(W)] for y in range(H)])); q = shapes(m)
    h.raws += [t for y, x in np.argwhere(m) for t in ((0, int(x), int(y), int(K.SH_GRASS[y % 2][x % 2])), (1, int(x), int(y), RC.vauto('rejuvenation', 'Still water', 0) + int(q[y, x])))]
G_ = K.STAMPS['gl_graves']; K.STAMPS['tombs'] = dict(G_, w=3, h=2, layers=[[r[3:6] for r in l[4:6]] for l in G_['layers']])
for l in K.STAMPS['tombs']['layers']: l[0][1] = 0                                                                                                                        # (the foot of a tree got cut off with them)
SUN = K.STAMPS['lm_sun']['layers'][0]; h.raws += [(z, 24 + i, 23 + j, int(SUN[j][i]) if z == 0 else 0) for j in range(5) for i in range(5) for z in (0, 1)]
stain = Canvas(W, H, '.').area('#', (20, 19), (23, 17), (30, 17), (31.5, 20), (29, 22), (26, 21), (23, 22.5), (21, 22)); q_ = shapes(stain); h.raws += [(1, int(x), int(y), K.P1('S_floorpatch_%02d' % q_[y, x])) for y, x in np.argwhere(stain & (own == 19)) if (x, y) not in rl]
# ---- the eighteen obelisks, all alike, and the nineteenth, which isn't
OB = ((17, 38), (14, 35), (12, 31), (11, 26), (11, 22), (13, 17), (16, 14), (19, 11), (24, 10), (28, 10), (33, 11), (36, 14), (39, 17), (41, 22), (41, 26), (40, 31), (38, 35), (35, 38))
for x, y in OB: h.put('pf_roadstone', x, y - 1)
h.put('lm_pylon', 25, 15)
# ---- what grows on each
lay('tg_red', (19, 39), (22, 38), (23, 42), (17, 43), (16, 41)); water(2, (7, 36), (12, 35), (13.5, 37), (10, 39), (7, 39)); lay('tg_gold', (4, 30), (9, 29), (9, 31), (5, 32.5)); lay('tg_gold', (14, 28.5), (17, 28), (17, 31), (14, 30.5))
lay(4838, (2, 24), (8, 24), (6, 27.5), (2, 28)); lay('tg_violet', (13, 8), (16, 11), (19, 15), (17, 16.5), (14, 13)); lay('tg_lime', (32, 5), (37, 5), (37, 7), (33, 8)); lay('tg_lime', (31, 11), (33, 13), (32, 14.5), (30, 13))
lay('tg_ash', (43, 14), (47, 15), (45, 18), (43, 17)); lay('tg_rust', (45, 19), (50, 21), (48, 23), (45, 22)); lay('tg_violet', (44, 25), (49, 25), (49, 27.5), (46, 28.5)); lay('tg_pink', (39, 36), (44, 37), (44, 39.5), (40, 39.5)); lay('tg_pink', (33, 33.5), (35, 32), (37, 34), (35, 35.5))
lay('tg_ash', (21, 19), (24, 18), (24, 20), (22, 21)); lay('tg_ash', (28, 17.5), (31, 19), (30, 21), (28, 20))
for n, x, y in (('fw_brazier', 24, 44), ('lm_arclamp', 23, 47), ('lm_arclamp', 28, 41), ('lm_bannerlamp', 24, 33), ('lm_bannerlamp', 28, 33), ('mn_trunk', 23, 41), ('mn_hatboxes', 23, 42),
                ('gd_crack0', 16, 40), ('gd_crack1', 19, 38), ('gd_crack0', 21, 37), ('gd_crack1', 15, 42), ('cr_red_c', 18, 37), ('cr_red_e', 16, 37),
                ('nt_reed1', 8, 34), ('nt_reed1', 9, 34), ('nt_reed1', 13, 37), ('cr_blue_c', 15, 34), ('nt_shrub1', 16, 33),
                ('lm_gen', 5, 30), ('lm_gen', 8, 30), ('cr_yellow_c', 13, 30), ('lm_cable_h', 7, 31),
                ('nt_azalea0', 8, 26), ('nt_shrub1', 13, 24), ('nt_azalea1', 13, 27), ('cr_green_c', 12, 25),
                ('x_boulder_ice', 13, 20), ('cr_clear_t', 12, 21), ('cr_clear_c', 10, 22), ('cr_clear_e', 7, 22), ('fw_floe0', 14, 23),
                ('wr_rack', 9, 13), ('wr_sandbags', 15, 19), ('wr_sandbags', 16, 19), ('mn_dummy', 10, 15), ('cr_orange_c', 14, 16),
                ('gd_pool2', 10, 9), ('gd_pool2', 13, 11), ('cr_purple_c', 17, 13), ('cv_fung1', 12, 9),
                ('x_boulder_earth', 15, 5), ('cv_hole', 18, 7), ('S_rubble1', 19, 7), ('x_boulder_earth', 17, 12), ('cr_orange_e', 20, 10),
                ('cv_nest', 22, 4), ('cv_nest', 23, 5), ('bl_gust0', 24, 6), ('bl_gust1', 22, 9), ('bl_gust2', 24, 11), ('cr_teal_c', 25, 9),
                ('mn_mirror', 27, 4), ('mn_mirror', 30, 4), ('mn_plinth', 27, 7), ('mn_plinth', 30, 7), ('cr_pink_c', 29, 9),
                ('gw_cocoons', 34, 7), ('gw_cocoons', 35, 6), ('gw_spool', 35, 8), ('pf_p_web', 33, 5), ('cr_green_e', 34, 10),
                ('x_boulder_grey', 40, 9), ('x_boulder_grey', 38, 13), ('cr_grey_t', 41, 11), ('cr_grey_c', 37, 13), ('x_boulder_grey', 34, 15),
                ('tombs', 42, 13), ('tombs', 41, 17), ('mn_candelabra', 38, 18), ('cr_purple_e', 40, 16),
                ('mn_trunk_open', 46, 21), ('mn_trunk', 47, 22), ('cr_yellow_c', 45, 22), ('wr_bones0', 43, 20), ('cr_red_c', 42, 21),
                ('cr_purple_t', 42, 25), ('mn_statue', 38, 25), ('cr_grey_e', 40, 25),
                ('cv_tools', 45, 31), ('hb_keg', 46, 32), ('lm_vent', 38, 30), ('lm_vent', 38, 32), ('hb_boxes', 43, 33), ('cr_grey_c', 41, 30),
                ('nt_azalea0', 41, 36), ('cr_pink_e', 39, 34), ('cv_fung1', 36, 35), ('cv_fung1', 37, 37),
                # where the pillar's been put in
                ('S_rubble1', 24, 17), ('S_rubble0', 28, 18), ('gd_crack1', 27, 19), ('gd_crack0', 24, 20), ('gd_crack1', 28, 21), ('mn_shards', 22, 18), ('mn_shards', 30, 18), ('lm_rack', 27, 16), ('lm_monitors', 22, 16)): h.put(n, x, y)
for n, x, y in (('x_dead_char', 13, 40), ('nt_lime', 3, 23), ('x_pine_snow', 6, 19), ('x_pine_snow', 9, 18), ('x_tree_night', 45, 25), ('x_pine_night', 43, 27), ('nt_tree_pink', 41, 38), ('nt_pine_pink', 34, 32)): h.tree(n, x, y)
# ---- nobody walks on the rim, or off it
edge_ = {(x, y) for (x, y) in rl if own[y, x] and (own[max(0, y - 1):y + 2, max(0, x - 1):x + 2] == 0).any()}
h.raws += [(2, x, y, 505) for x, y in edge_ if (x, y) not in STEPS_]
for it in h.items:
    for x, y in h.cells(it):
        if (x, y) in edge_ and lv[y, x] > 0: h.raws += [(0, x, y, ROCK[int(own[y, x])]['c']), (1, x, y, 505), (2, x, y, 0)]
L = h.life
L('NINETALES', 20, 40, face='left', why='Flame.  Has found the one warm stone on it')
L('MAGIKARP', 10, 37, 'swims', [(9, 37)], why='Splash.  Nobody of its kind has ever been this high up, and it has no idea')
L('PSYDUCK', 16, 35, face='down', why='Splash as well.  Its head is no better up here')
L('AMPHAROS', 11, 29, face='down', why='Zap.  Leaves the light on, so that people can find the place')
L('SAWSBUCK', 10, 28, face='left', why='Meadow')
L('WOOLOO', 6, 26, 'grazes', why="was on the meadow when it took off, and hasn't been told")
L('FROSLASS', 9, 21, face='right', why='Icicle.  Has it just the way she likes it')
L('LUCARIO', 12, 18, face='up', why='Fist.  Does the same form every morning until the obelisk nods')
L('TOXICROAK', 15, 12, face='left', why='Toxic.  Guards the pool, in case anybody should want to clean it')
L('HIPPOWDON', 17, 9, 'sleeps', why='Earth.  Is most of it')
L('TOGEKISS', 23, 7, face='down', why='Sky.  Has no idea why everybody else needs a piece of ground')
L('ALAKAZAM', 29, 7, face='down', why='Mind.  Knew you were coming')
L('VIVILLON', 35, 9, 'flies', [(33, 6), (31, 12), (37, 10)], why='Insect.  Hatched up here')
L('GIGALITH', 38, 11, face='down', why='Stone.  Has not moved since it landed, and did not move much before')
L('GENGAR', 44, 16, face='left', why='Spooky.  Has read all the stones, and thinks some of them are very funny')
L('HAXORUS', 48, 21, face='left', why='Draco.  Sleeps on the trunk')
L('ZOROARK', 40, 27, face='right', why='Dread.  Was an Umbreon this morning')
L('SCIZOR', 43, 31, face='down', why='Iron.  Keeps every bit of it polished')
L('SYLVEON', 36, 36, face='down', why='Pixie.  Meets everybody at the edge of the grass')
L('EEVEE', 33, 40, face='right', why="Blank.  Hasn't decided")
L('CORVIKNIGHT', 25, 46, face='down', why="carried the Champion up here, and would like to know when he's going down again")
L('SKIPLOOM', 20, 32, 'flies', [(20, 22), (24, 14), (33, 20), (31, 34)], why='goes round with the wind, and gets a bit of every country on its feet')
