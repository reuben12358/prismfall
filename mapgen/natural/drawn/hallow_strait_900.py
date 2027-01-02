"""Hallow Strait (900).

One sentence: the ships that were turned away at the quarantine dropped anchor to wait, tied up to each other for company, and waited so long that one of them has an oak tree in it.
The big thing: the raft.  Three hulls and the lighters between them, every bow to the tide, from the quarantine mole in the south-west corner round to the shrine rock in the north.  That's the only road there is.
Water: open sea, deep and moving, and three black trenches in it.  They lie exactly over the three rooms of the seabed (901), so wherever the water is black you can dive and there's something under you.
Heights: 0 the sea and the beach, 1 the mole and the foot of the rock, 3 the shrine, 5 the crag behind it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 60, 60
d = Canvas(W, H, '~'); G = lambda *p: d.area('.', *p); S = lambda *p: d.area('s', *p); C = lambda *p: d.area('_', *p)
# ---- the northern rock, with a beach in its lee; the quarantine mole, that people built, and what the sea has laid up against the back of it
S((5, 46), (8, 45), (14, 46), (13, 53), (10, 55), (7, 54), (5, 51))
C((9, 41), (23, 41), (23, 51), (14, 51), (14, 47), (9, 47)); C((9, 36), (12, 36), (12, 42), (9, 42)); C((25, 6), (34, 6), (34, 12), (31, 13), (28, 13), (25, 11))
S((21, 19), (34, 17), (38, 17), (38, 20), (36, 23), (33, 26), (33, 29), (27, 29), (25, 26), (20, 24))
COVER = d.text()
h = Sketch(W, H, 55, rock('grey'), "0-59| 0", COVER, {}, water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'Saltmere Cobbles', 'pf')], steps='grey', sand='Sand shore_2')
mass(h, 0, 1, (18, 9), (21, 4), (21, -2), (39, -2), (39, 12), (37, 18), (33, 19), (31, 19), (31, 20), (22, 20), (18, 17), (16, 13)); mass(h, 1, 2, (22, 9), (23, 3), (23, -2), (38, -2), (40, 6), (38, 13), (35, 16), (25, 16), (23, 14)); mass(h, 3, 2, (24, -2), (38, -2), (38, 3), (36, 6), (24, 6))
mass(h, 0, 1, (8, 40), (24, 40), (24, 52), (13, 52), (13, 48), (8, 48)); mass(h, 0, 1, (8, 34), (13, 34), (13, 41), (8, 41))
h.settle(); at = h.roles(); line = np.zeros((H, W), bool)
for x, y in at: line[y, x] = True
h.sand &= (h.ht == 0) & ~line; h.wet = (h.ht == 0) & ~h.sand & ~line; h.rocky |= (h.ht >= 4) | h.box(17, 0, 40, 5) & (h.ht > 0) | h.box(35, 5, 41, 16) & (h.ht > 0)
quay = ND.binary_dilation(h.c == '_', np.ones((3, 3))); h.raws += [(0, x, y, RC.vauto('pf', 'Saltmere Cobbles', 0)) for x, y in at if quay[y, x] and not (22 <= x <= 26 and 44 <= y <= 48)] + [(1, int(x), int(y), RC.vauto('pf', 'Saltmere Cobbles', 0)) for y, x in np.argwhere((h.c == '_') & (h.ht == 1) & ~line) if not (22 <= x <= 26 and 44 <= y <= 48)]
sea = RC.vauto('rejuvenation', 'Ocean', 0); OUT = dict(n=(0, -1), s=(0, 1), w=(-1, 0), e=(1, 0), nw=(-1, -1), ne=(1, -1), sw=(-1, 1), se=(1, 1), inw=(-1, -1), ine=(1, -1), isw=(-1, 1), ise=(1, 1))
h.raws += [(0, x, y, sea) for (x, y), k in at.items() if (h.rocky[y, x] or k not in ('n', 'ine', 'inw')) and not (22 <= x <= 26 and 44 <= y <= 48) and h.wet[min(max(y + OUT[k][1], 0), H - 1), min(max(x + OUT[k][0], 0), W - 1)]]                                       # where the rock stands in the sea, the sea comes right up to it
# ---- the trenches: only where there's floor under them
FLOOR = '''17| 11
19| 8-12
20| 7-15
21| 7-14
22| 11-15
23| 11-15
24| 8-15
25| 8-15 34-39
26| 8-15 34-39
27| 10-15 34-39
28| 12-15 17-32 34-39
29| 17-39
30| 20-38
31| 20-34
32| 20-34
33| 20-37
34| 20-32
35| 20-32
36| 20-32
37| 20-30
38| 20-28
39| 20-27'''
floor = np.zeros((H, W), bool)
for ln in FLOOR.split('\\n' if '\\n' in FLOOR else '\n'):
    y, runs = ln.split('|')
    for r in runs.split(): a, b = (r.split('-') * 2)[:2]; floor[int(y), int(a):int(b) + 1] = True
deep = Canvas(W, H, '.'); deep.area('x', (8, 20), (12, 19), (16, 21), (15, 25), (13, 28), (10, 27), (8, 24)); deep.area('x', (17, 30), (22, 28), (30, 29), (33, 31), (32, 36), (28, 39), (22, 40), (20, 36), (17, 33)); deep.area('x', (34, 25), (39, 25), (40, 29), (37, 33), (34, 31))
black = h.two((deep.g == 'x') & floor & h.wet) & floor; s3 = shapes(black, edge=False); h.raws += [(1, int(x), int(y), RC.vauto('rejuvenation', 'Sea deep', 0) + int(s3[y, x])) for y, x in np.argwhere(black)]
# ---- the ships: one build, two lengths
from natural.show import tiles
G9 = {}
for x, y, z, t in K.SHIP: G9.setdefault((x - 36, y - 48), {})[1 if z == 0 else 2] = t
FERRY, SLOOP = list(range(23)), [0, 1, 2, 3, *range(12, 23)]
def ship(ox, oy, frames):
    for (c, y), q in G9.items():
        for x in (i for i, f in enumerate(frames) if f == c):
            hull = tiles(55).tile(q[1]) if 1 in q else None; whole = hull is not None and hull.getextrema()[3][0] == 255                       # the deck is the ground; only the edge of the hull lies on the water
            h.raws.extend([(0, ox + x, oy + y, q[1] if whole else sea), (1, ox + x, oy + y, 0 if whole else q.get(1, 0)), (2, ox + x, oy + y, q.get(2, 0))])
ship(27, 41, SLOOP); ship(40, 31, FERRY); ship(38, 16, FERRY)
def lighter(x0, y0, x1, y1):
    """a flat black barge: boards, and its side in the water"""
    h.raws += [(0, x, y, K.P1('N_f%d' % ((x + y) % 4))) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]; h.boards.append((x0, y0, x1, y1, 'pier'))
    h.raws += [(2, x, y1 + 1, K.P1('pr_leg%d' % (0 if x == x0 else 2 if x == x1 else 1))) for x in range(x0, x1 + 1)]
def gang(x0, y0, x1, y1, t): h.raws += [(2, x, y, K.P1(t)) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
h.planks(22, 44, 26, 48, 'pier'); lighter(33, 33, 38, 38); lighter(44, 28, 53, 29); lighter(3, 11, 14, 15)
gang(27, 46, 29, 47, 'bw_h'); gang(33, 39, 34, 44, 'bw_v'); gang(39, 35, 42, 36, 'bw_h'); gang(45, 30, 46, 34, 'bw_v'); gang(48, 23, 49, 27, 'bw_v'); gang(36, 20, 40, 21, 'bw_h')
h.flight(28, 13, 3, 3, 'grey'); h.flight(24, 19, 3, 1, 'grey'); h.flight(10, 47, 2, 1, 'grey')
sun = K.STAMPS['lm_sun']['layers']; h.raws += [(1, 27 + i, 8 + j, sun[z][j][i]) for z in range(3) for j in range(5) for i in range(5) if sun[z][j][i]]
# ---- the shrine: red on one hand, blue on the other
for n, x, y in (('pf_shrine', 28, 7), ('lm_statue', 25, 7), ('lm_statue', 32, 7), ('cr_red_t', 26, 11), ('cr_red_c', 27, 13), ('cr_blue_t', 32, 11), ('cr_blue_c', 31, 13), ('nr_col', 26, 16), ('nr_col', 32, 16), ('nr_colfall', 20, 15), ('nr_col', 22, 13),
                # the mole: the buoys that were the line, in rows; the tents; the watch
                ('stw_tower_round', 9, 34), ('pf_beacon', 17, 40), ('wr_tent_w', 11, 41), ('hb_shed', 20, 40), ('hb_barrels', 22, 41), ('pf_barricade', 15, 50), ('pf_barricade', 17, 50), ('sh_crates', 19, 48), ('hb_bollard0', 23, 49), ('hb_rope', 22, 43), ('pf_logbench', 9, 44),
                # the sloop
                ('hb_boxes', 30, 44), ('hb_barrel2', 36, 44), ('hb_rope', 32, 48),
                # the first lighter: whoever fishes the trench sells it here
                ('pf_stall2', 33, 32), ('hb_fish', 36, 33), ('hb_crates4', 35, 38), ('hb_keg', 35, 37),
                # the garden
                ('tr_oak2', 48, 33), ('hb_keg', 43, 34), ('hb_barrel2', 54, 34), ('nt_sapling', 44, 33), ('lm_planter3', 50, 34), ('pf_planter1', 44, 38), ('pf_planter3', 46, 38), ('mn_trough_l', 49, 38), ('mn_trough_r', 50, 38), ('mn_trough_l', 51, 38), ('pf_planter2', 54, 36),
                # the second lighter; and the ship where everybody eats
                ('hb_washline', 50, 27), ('hb_boxes', 52, 28), ('hb_tables', 42, 21), ('hb_tables', 46, 21), ('lm_noodles', 42, 18), ('pf_stall4', 46, 18), ('hb_cask', 53, 22), ('pf_logbench', 47, 23), ('hb_rugline', 51, 18), ('hb_keg', 41, 20),
                # out in the water
                ('pf_seaarch', 2, 1), ('pf_seastack2', 52, 4), ('pf_seastack', 56, 8), ('ck_boulder', 50, 9), ('ck_boulder', 40, 13), ('ck_boulder', 15, 7), ('hb_boat2', 30, 53), ('hb_boat1', 27, 38), ('hb_boat3', 21, 31), ('hb_boat4', 35, 23),
                # the siphon barge: black, no name on it, and a hose over the side
                ('lm_pylon', 4, 10), ('lm_pylon', 11, 10), ('lm_gen', 7, 11), ('lm_gen', 9, 13), ('cv_pump', 12, 14), ('lm_vent', 6, 14), ('lm_vent', 7, 14), ('df_sluice', 14, 14)): h.put(n, x, y)
for x, y in ((19, 43), (20, 43), (21, 43), (20, 44), (21, 44), (16, 48), (17, 48), (18, 48), (17, 49), (18, 49), (55, 26), (47, 12), (3, 30)): h.put('hb_buoy', x, y)
for x in (3, 5, 7, 9, 11, 13): h.tile('qy_rail_m', (x, 11)) if x not in (4, 5, 11, 12) else None
# ---- who lives here, and off whom
L = h.life
L('LAPRAS', 22, 54, 'swims', [(30, 56), (40, 55)], why='the fog pod: three of them, on the way round to see if Edda is coming out'); L('LAPRAS', 20, 55, 'swims', [(28, 57), (38, 56)], why='behind her'); L('LAPRAS', 26, 41, 'swims', [(26, 42)], face='down', why='has its nose against the pier and is not going to be hurried')
L('WAILORD', 50, 46, 'swims', [(51, 46)], face='right', why='lies at anchor with the ships.  It came to see what they were waiting for')
L('MEOWTH', 53, 20, face='left', why='under the noodle counter; every ship has one and this one has three ships'); L('SKITTY', 49, 20, 'sleeps', why='in the shade of the awning'); L('RATTATA', 46, 29, 'bolts', why='gets about by the gangplanks, like everybody'); L('RATTATA', 47, 28, 'bolts', face='left', why='behind it')
L('SLOWPOKE', 33, 36, face='left', why='fishing the trench off the edge of the lighter'); L('CRAMORANT', 38, 33, face='left', why='watches the tubs')
L('COMBEE', 45, 35, 'flies', [(51, 36), (49, 34)], why='somebody brought a hive aboard for the beans'); L('BOUNSWEET', 45, 36, 'grazes', why='grew here; has never seen land'); L('SKWOVET', 55, 35, 'bolts', why='waits for acorns')
L('WINGULL', 49, 14, 'flies', [(55, 11), (45, 24)], why='from the stacks to the masts'); L('PELIPPER', 54, 13, 'flies', [(50, 26), (57, 30)], why='the same, slower'); L('MACHOP', 23, 45, 'walks', [(18, 46)], face='left', why='brings what the ferry brings')
L('MANTYKE', 36, 27, 'swims', [(37, 31)], why='over the black water'); L('FRILLISH', 24, 34, 'swims', [(27, 32)], why='comes up out of the middle trench to look'); L('LUMINEON', 29, 36, 'swims', [(24, 38)], why='does the same at night, with a light')
L('DHELMISE', 58, 28, 'swims', [(57, 28)], face='left', why='holds the anchor chain: nobody has weighed this anchor in years and now it is hers'); L('TENTACRUEL', 11, 18, 'swims', [(9, 19)], why='sick.  It lives where the barge has put its hose')
L('POPPLIO', 47, 13, 'swims', [(49, 12)], why='with a buoy off the old line'); L('KRABBY', 8, 51, 'walks', [(11, 51)], why='on the only beach the mole has')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
