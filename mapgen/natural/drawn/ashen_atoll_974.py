"""The Ashen Atoll (974).
ONE SENTENCE   It was a coral island, and then a volcano came up through the lagoon: the beach is still white, the middle is on fire, and the reef is cooking from the inside out.
THE BIG THING  The lagoon.  It's fire where it was water, with a bridge of black glass over it that nobody built, and the sea is getting back in at the north-east through a wall of new rock.  Round it what's left
               of the reef, in two pieces and some crumbs, pink on the sea side and white on the other.
WHO            Whoever lived on the reef and won't leave, whoever came for the fire, and Falk's people, who came for the door.
SMALL PLACES   1. the lighthouse, on its own stump, with the sea boiling round its foot      2. Calder's works: the pumps, and a pipe that goes over the edge
               3. the line across the reef where the coral stops being pink      4. the warm black beach, and what's buried in it      5. the shrine on the west rim
               6. the blast-door, up in the crater's lip
0 the sea and the fire, 2 the reef and the bridge, 4 the volcano's floor, up to 8 its lip."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 78, 52
d = Canvas(W, H, '~'); A = d.area
lv = np.zeros((H, W), int); kind = np.full((H, W), 'c', object); m_ = lambda p: Canvas(W, H, '.').area('#', *p)
def land(k, n, *polys):
    """ground of one kind, n lines out of the water, by its corners"""
    for p in polys: m = m_(p); kind[m & (lv < n)] = k; lv[m] = np.maximum(lv[m], n)
# ---- the reef: the low shelf of it first, then the top.  It was a ring; the fire has had the north of it, and the sea keeps taking bites
land('r', 1, [(79, 19.5), (74, 20), (71, 18), (66, 17.5), (62, 15.5), (57, 17), (54, 20), (53, 25), (54, 30), (52, 34), (55, 38), (61, 42), (63, 39), (67, 38), (70, 41), (73, 42), (79, 40)],
     [(52, 34), (57, 38), (62, 40.5), (62, 44), (56, 46), (50, 45.5), (46, 48), (40, 48.5), (37, 46), (29, 46.5), (24, 48), (18, 46), (11, 43), (10, 37), (24, 36), (34, 35.5), (46, 35)],
     [(9, 11.5), (15, 10), (21, 12.5), (25, 13), (26, 17), (24, 20), (26, 25), (25.5, 30), (27, 34), (26, 38), (12, 40), (7, 38), (3, 33), (6, 30), (8, 27.5), (4, 25), (3, 20), (6, 15)])
land('r', 2, [(79, 22), (73, 22), (69, 20), (65, 19), (62, 17), (57.5, 18.5), (55, 21), (54.5, 26), (55.5, 30), (53, 34), (56, 37), (61, 39.5), (64, 36.5), (68, 36), (72, 38), (79, 37.5)],
     [(53, 35), (57, 39.5), (61, 41.5), (56, 44), (50, 43.5), (45, 46), (40, 45.5), (37, 44), (29, 44.5), (24, 45.5), (18, 44), (13, 42), (12, 38), (25, 37.5), (35, 37), (46, 36.5)],
     [(10, 13.5), (15, 12), (20, 14.5), (24, 15), (24, 19), (22, 21), (24.5, 25), (23.5, 30), (25, 34), (24.5, 39), (13, 40), (9, 37), (6, 33.5), (8.5, 31.5), (10.5, 27), (7, 24), (5.5, 20), (8, 16)])
land('r', 2, [(54, 32), (61, 34), (62, 40), (57, 43), (51, 39.5), (51, 37)]); land('r', 1, [(51, 32), (63, 33), (63, 42), (50, 42), (49, 36)])
land('r', 1, [(2, 42), (6, 41), (8, 44), (5, 47), (2, 46)], [(66, 46), (70, 44.5), (75, 46.5), (73, 49.5), (68, 49)], [(12, 48), (16, 47.5), (18, 50), (13, 51)], [(68, 8), (73, 6.5), (75, 9), (71, 12), (68, 11)], [(3, 4), (8, 2), (12, 4), (10, 7.5), (5, 7)], [(0, 34), (2, 34), (2, 38), (0, 39)])
# ---- the lighthouse's stump
land('r', 1, [(53.5, 14), (57, 12.5), (61, 13.5), (61.5, 16), (57, 17), (53.5, 16)])
# ---- the volcano, the bridge, and a bar of new rock where the sea is coming in
land('v', 1, [(26, -1), (56, -1), (54, 2), (51.5, 5), (53, 8), (51, 12), (52, 16), (49, 20), (44, 22), (35, 22.5), (31, 20), (30, 16), (26.8, 14.2), (25, 5), (29, 4), (28.5, 2)], [(50, 22), (53, 24), (53, 28), (50, 31), (47.5, 28), (49, 25)], [(24, 5), (27, 4), (28, 7), (25, 9)])
land('g', 1, [(35.5, 19), (44, 19), (45, 24), (43.5, 28), (44, 32), (45.5, 37), (34, 37), (36, 32), (35, 27), (36, 23)]); land('g', 2, [(36, 19), (43, 19), (44, 24), (42.5, 28), (43, 32), (44, 38), (35.5, 38), (37, 32), (36.5, 27), (37, 23)])
land('v', 2, [(28, -1), (53, -1), (52, 1.5), (50, 4), (51.5, 8.5), (50, 12), (50.5, 15), (47, 18.5), (43.5, 21), (36, 21), (32, 18), (31, 15), (27.4, 13.4), (26, 5.8), (31, 5), (30, 3)]); land('v', 3, [(29, -1), (51.5, -1), (49, 4.5), (50.5, 9), (49, 12.5), (48, 15), (45, 18), (43, 19.5), (36, 19.5), (33.5, 17), (32, 14), (28, 12.6), (27, 6.5), (32.5, 6), (31, 4)])
land('v', 4, [(30.5, -1), (50, -1), (48.5, 5), (49.5, 9), (47.5, 12), (47, 14.5), (43.5, 17), (42, 18.5), (36.5, 18.5), (34, 15.5), (33, 12.7), (28.5, 11.8), (28, 7.5), (33, 6.5), (32, 3)])
LIP_W = [[(31.5, -1), (36, -1), (36, 5), (34, 6.5), (32.5, 6.5), (32, 3)], [(32, -1), (35.5, -1), (35, 4), (33, 5)], [(32.5, -1), (35, -1), (34, 2.5)]]; LIP_E = [[(42, -1), (49, -1), (48.5, 6), (47, 8.5), (45, 7), (42, 4.5)], [(43, -1), (48.5, -1), (48, 5), (46, 6), (43, 3)], [(44.5, -1), (48, -1), (47.5, 4), (45, 2.5)], [(45.5, -1), (47.5, -1), (47, 2)]]
for i in range(3): land('v', 5 + i, LIP_W[i])
for i in range(4): land('v', 5 + i, LIP_E[i])
# ---- the fire.  It goes out to the sea at the top left, and the sea comes in to it at the top right
A('%', (24, 11), (26, 8), (31, 7), (31, 18), (37, 22), (44, 22), (49, 24), (51, 28), (55, 31), (55, 36), (44, 39), (24, 39), (21, 22), (23, 17))
fire = d.g == '%'; d.g[:] = '~'; A('%', (33.5, 11), (36, 10), (37, 12), (37, 14), (38, 16.5), (36, 18), (34, 15.5))
hot = d.g == '%'; d.g[:] = '~'; d.g[fire] = '%'; d.g[lv > 0] = '.'; d.g[hot & ND.binary_erosion(lv >= 4, np.ones((3, 3)))] = '%'
# ---- what's on the ground: cinders by the fire, ash behind them, and the white reef where the wind comes from
ash = Canvas(W, H, '.'); C = lambda k, *p: ash.area(k, *p)
C('S', (21, 11), (28, 11), (28, 40), (34, 41.5), (45, 41), (52, 42), (58, 40), (57, 34), (62, 32), (60, 27), (62, 22), (58, 15), (52, 15), (52, 30), (30, 34), (24, 30), (20, 33), (18, 28), (21, 24), (19, 19), (21, 15))
C('W', (69, 24), (73, 22.5), (79, 22), (79, 38), (72, 37), (70, 33), (72, 29)); C('W', (12, 24), (16, 22), (18, 25), (13, 28)); C('W', (13, 41), (18, 39), (21, 42), (17, 44))
# ---- the pools that are left of the lagoon
pools = Canvas(W, H, '.'); Q = lambda *p: pools.area('~', *p)
Q((16, 28), (18.5, 26.5), (20.5, 29), (20, 32.5), (17.5, 34.5), (15, 32), (14.5, 29.5)); Q((14, 14.5), (17, 14), (20, 16.5), (19, 18.5), (16, 17.5)); Q((65, 26.5), (68, 27), (71, 30), (70.5, 33.5), (67, 34.5), (66, 31)); Q((28, 41), (30, 40), (32.5, 40), (35, 41), (37, 43), (31, 43), (30, 42))
# ---- the reef: pink where the sea still gets to it, white and brittle where it doesn't
G = lambda k, *p: d.area(k, *p, on='.')
G('p', (6, 18), (9, 15), (11, 14), (11, 17), (9, 21), (10, 24), (12, 28), (9, 28), (7, 24), (5, 21)); G('p', (6, 32), (10, 32), (13, 36), (14, 41), (10, 38)); G('p', (18, 43), (24, 42.5), (28, 43.5), (27, 46), (20, 45)); G('p', (38, 44), (45, 43), (50, 43), (46, 46), (40, 46)); G('p', (56, 41), (61, 40), (62, 42), (57, 44))
G('p', (63, 17.5), (66, 19), (70, 20.5), (74, 22), (74, 24), (67, 22), (62, 20)); G('p', (62, 36), (68, 35), (73, 37), (73, 39), (68, 37.5), (63, 39)); G('p', (19, 12), (24, 14), (24, 16), (19, 14.5)); G('a', (21, 27), (25, 27), (25, 33), (21, 36)); G('a', (22, 16), (25, 15), (24, 20), (21, 22)); G('a', (54, 34), (60, 32), (62, 35), (58, 38)); G('a', (46, 38), (53, 37), (54, 40), (47, 41)); G('a', (55, 19), (58, 18), (58, 21), (55, 23))
COVER = d.text(); KEY = dict(p='tg_pink', a='tg_ash', r='tg_red')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(W, H, 61, rock('bone'), "0-51| 0", COVER, KEY, water=('auto', 'Sea deep', 'rejuvenation'), pond=('auto', 'Magma', 'pf'), steps='basalt', shade='n', ground=G4)
h.ht = lv.copy(); h.ridges = True; h.settle(); lv = h.ht; h.rocky |= lv > 0; POOL = (pools.g == '~') & ND.binary_erosion((lv == 2) & (kind == 'r'), np.ones((3, 3))) & h.two(pools.g == '~'); h.wet = np.isin(h.c, ['~', '%']) & (lv == 0) | (h.c == '%') | POOL
h.flight(37, 18, 6, 2, 'basalt')
FAM = dict(r=rock('bone'), v=rock('basalt'), g=rock('basalt')); rl = h.roles(); SEA, FIRE = RC.vauto('rejuvenation', 'Sea deep', 0), RC.vauto('pf', 'Magma', 0)
glass = (kind == 'g') & (lv >= 2); GL = [K.P1('gd_g%d' % i) for i in (0, 2, 3, 0, 1, 3, 2)]
pa = {k: shapes((ash.g == k) | (k == 'S') & (ash.g == 'L')) for k in 'SL'}; pa['W'] = shapes(ash.g == 'W'); pw = shapes(POOL); CAVE = RC.vauto('pf', 'Cave Pool', 0)
def ink():
    st = {(x + i, y + j) for x, y, w, n, _ in h.flights for i in range(w) for j in range(n)}; w = shapes(h.c == '%')
    for y in range(H):
        for x in range(W):
            if h.c[y, x] == '%' and lv[y, x]: h.raws += [(0, x, y, FAM['v']['rock']['c']), (1, x, y, FIRE + int(w[y, x]))]; continue
            if lv[y, x] == 0: h.raws.append((1, x, y, FIRE if h.c[y, x] == '%' else SEA)); continue
            if POOL[y, x]: h.raws += [(0, x, y, FAM['r']['rock']['c']), (1, x, y, CAVE + int(pw[y, x]))]; continue
            if (x, y) in st: continue
            r = rl.get((x, y)); near = h.c[max(0, y - 1):y + 2, max(0, x - 1):x + 2]; f = FAM[kind[y, x]]['rock']; k = ash.g[y, x]
            if r: h.raws += [(0, x, y, (FIRE if (near == '%').any() else SEA if (near == '~').any() else f['c']) if lv[y, x] == 1 else f['c']), (1, x, y, f[r])]
            elif glass[y, x]: h.raws.append((0, x, y, GL[(x * 3 + y * 5) % 7]))
            elif kind[y, x] == 'r' and k != '.':
                h.raws.append((0, x, y, f['c'] if k in 'SW' else K.P1('S_floorpatch_00')))
                if h.c[y, x] == '.': h.raws.append((1, x, y, K.P1(('cs_wet_%02d' if k == 'W' else k + '_floorpatch_%02d') % pa[k][y, x])))
                else: h.raws.append((0, x, y, f['c'] if k == 'W' else K.P1('%s_floorpatch_00' % k)))
            else: h.raws.append((0, x, y, f['c']))
ink()
# ---- the iron the Quorum laid up to its door
h.raws += [(0, x, y, K.P1('lm_grate')) for y in range(0, 8) for x in range(36, 42)]
for n, x, y in (('lighthouse', 55, 0), ('pf_signpost', 70, 24), ('pf_roadstone', 12, 17), ('fw_brazier', 59, 23),
                # Calder's works
                ('hb_crane', 53, 29), ('lm_gen', 59, 29), ('cv_pump', 62, 29), ('wr_tent_w', 61, 21), ('wr_supply', 65, 23), ('hb_barrel2', 64, 22), ('cv_tools', 57, 27),
                # the landing
                ('hb_boat2', 73, 36), ('hb_crates4', 62, 25), ('cs_wrack0', 74, 28), ('cs_wrack1', 75, 32), ('cs_shell0', 72, 34), ('cs_shell1', 76, 24), ('hb_boat1', 66, 42), ('hb_buoy', 70, 41),
                # the shrine
                ('pf_shrine', 11, 13), ('fw_brazier', 13, 15), ('cr_orange_c', 10, 16), ('cr_orange_e', 10, 17), ('cr_red_c', 13, 17),
                # the cache
                ('hb_boxes2', 11, 31), ('wr_sacks', 9, 32), ('cv_drift', 12, 33),
                # the door, and who watches it
                ('lm_monitors', 43, 8), ('lm_rack', 45, 8), ('lm_cam', 42, 9), ('lm_arclamp', 42, 5), ('lm_arclamp', 35, 6), ('hb_boxes', 47, 10), ('lm_gen', 44, 13),
                # coral, dead where the fire has cooked it
                *[('x_dead_bone', x, y) for x, y in ((47, 37), (57, 34), (21, 21), (62, 16), (22, 35), (52, 37))],
                ('cr_pink_t', 7, 19), ('cr_pink_c', 8, 21), ('cr_pink_e', 9, 25), ('cr_pink_c', 8, 33), ('cr_pink_t', 10, 35), ('cr_pink_c', 22, 44), ('cr_pink_e', 24, 43), ('cr_pink_c', 43, 45), ('cr_pink_e', 58, 41), ('cr_pink_t', 66, 19), ('cr_pink_c', 68, 21), ('cr_pink_e', 65, 36), ('cr_pink_c', 5, 43), ('cr_pink_t', 71, 45), ('cr_pink_e', 71, 8), ('cr_pink_c', 7, 5),
                ('cs_pool_a', 18, 36), ('cs_pool_b', 4, 4), ('cs_pool_b', 69, 47), ('cs_kelp0', 14, 49),
                # where the sea and the fire meet
                *[('fw_smoke_a', x, y) for x, y in ((24, 7), (27, 7), (29, 6), (45, 20), (48, 21), (51, 20), (53, 28), (50, 32))], *[('fw_smoke_w', x, y) for x, y in ((25, 4), (28, 4), (47, 19), (52, 22), (54, 12))],
                *[('cs_wrockb%d' % (x % 2), x, y) for x, y in ((24, 9), (26, 8), (28, 7), (45, 22), (47, 22), (49, 23), (52, 29), (54, 30))],
                ('cs_wrock0', 2, 14), ('cs_wrock1', 1, 29), ('cs_wrock2', 9, 44), ('cs_wrock0', 34, 49), ('cs_wrock1', 58, 48), ('cs_wrock2', 65, 13), ('cs_wrock0', 76, 15), ('cs_wrock1', 13, 8),
                *[('gd_crack%d' % k, x, y) for k, x, y in ((0, 33, 38), (1, 36, 40), (0, 45, 38), (1, 48, 39), (0, 41, 12), (1, 44, 11), (0, 39, 17), (1, 34, 8), (0, 24, 24), (1, 23, 28), (0, 24, 35), (1, 56, 30), (0, 38, 24), (1, 41, 30), (0, 39, 34))],
                ('x_boulder_basalt', 47, 14), ('x_boulder_basalt', 33, 7), ('x_boulder_basalt', 42, 16), ('cv_nest', 43, 39), ('cv_nest', 44, 41)): h.put(n, x, y)
L = h.life
L('CORSOLA', 10, 23, face='right', why='on the pink side')
L('CORSOLA', 21, 43, face='up', why='on the pink side, looking at the white side')
L('CORSOLA', 60, 41, face='left', why='on the pink side.  It moves a step towards the sea every week or so')
L('CORSOLA_1', 23, 38, face='down', why='on the white side.  It was here first, and it remembers')
L('CORSOLA_1', 51, 42, face='down', why='on the white side')
L('CURSOLA', 24, 23, face='left', why="has been on the white side longest, and isn't really on either now")
L('MAREANIE', 25, 45, face='left', why='follows the pink ones about.  It has its reasons')
L('SALAZZLE', 13, 21, face='up', why='has taken over the shrine, and receives visitors')
L('SALANDIT', 10, 20, face='right', why='brings her something')
L('SALANDIT', 11, 26, 'walks', [(11, 23), (12, 22)], why='brings her something better')
L('CERULEDGE', 19, 13, face='right', why='stands at the end of the reef where it broke, looking across at the fire')
L('LANTURN', 18, 29, 'swims', [(18, 32), (16, 30)], why='got left in here when the rest of the lagoon went, and does very well')
L('CHINCHOU', 68, 30, 'swims', [(69, 32), (67, 29)], why='the same, on the other side.  They used to be neighbours')
L('MAGMORTAR', 52, 25, face='down', why='sits on the newest rock there is, and warms it up when it starts to set')
L('TURTONATOR', 50, 28, 'sleeps', why='hot underneath and spray on top: it has never been so comfortable')
L('TALONFLAME', 54, 3, 'flies', [(62, 2), (63, 10), (52, 11)], why='nests in the lamp of the lighthouse, which is why ships think it has been mended')
L('MACHAMP', 63, 31, face='up', why="turns Calder's pump, and has two hands left over")
L('CARKOL', 58, 32, face='up', why='keeps the generator fed')
L('MAGNETON', 42, 11, face='down', why="watches the door for Falk's people, and takes a note of who comes")
L('PORYGON2', 44, 10, face='up', why="reads the screens so that nobody has to stand there")
L('HEATMOR', 39, 16, face='left', why='came for a drink at the hot pool')
L('PALOSSAND', 74, 30, face='left', why="nobody has ever seen who built it.  Don't put a hand in the door")
L('SANDYGAST', 72, 32, face='right', why='wants to be as big as that one day')
L('SANDYGAST', 76, 33, face='left', why='has found a spade')
L('WIMPOD', 72, 29, 'bolts', face='left', why='one of three, going through what the tide has left')
L('WIMPOD', 73, 34, 'bolts', face='up', why='the second')
L('TORKOAL', 45, 39, 'sleeps', why='has laid in the warm cinders by the bridge, as her mother did')
L('PELIPPER', 72, 47, face='left', why='sits on the only bit of reef that has nobody on it')
