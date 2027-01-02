"""The Tide-Vault Shoals (972).

One sentence: two seas meet here and won't mix, and each of them drops whatever it was carrying along the line, and that's the road.
The big thing: the line.  It comes in at the west, swings through the middle and goes out at the north, sand all the way, with the warm sea always on your left hand and the cold one always on your right.
The warm one brings coconuts, palm trunks and shells, and some of the coconuts have come up.  The cold one brings ice, kelp and whoever was asleep on the ice.
Heights: 0 nearly all of it, a hand's breadth out of the water; 2 the rock the shrine's on, that was here before either of them."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.themes import patch
W, H = 72, 52
d = Canvas(W, H, '~'); A = d.area; P = lambda *p: Canvas(W, H, '.').area('#', *p)
A('%', (-2, 27), (17, 27), (24, 27), (30, 27), (34, 24), (40, 27), (45, 20), (44, 12), (44, -2), (74, -2), (74, 54), (-2, 54))                                   # the cold one
# ---- the bar
A('s', (-1, 22), (5, 23), (11, 21), (15, 23), (17, 26), (16, 29), (11, 30), (6, 29), (-1, 31))                                   # what's left of its west end
A('s', (23, 25), (27, 21), (30, 17), (36, 15), (39, 20), (43, 21), (47, 22), (46, 26), (49, 29), (55, 29), (61, 28), (62, 26), (60, 24), (56, 26), (55, 23), (60, 20), (66, 22), (69, 27), (67, 32), (60, 34), (53, 33), (48, 33), (44, 36), (36, 38), (29, 36), (25, 31))                                   # the middle, and the hook the cold sea has bent it into
A('s', (42, 23), (40, 16), (42, 12), (40, 8), (37, 5), (34, 2), (34, -1), (52, -1), (52, 4), (49, 7), (47, 11), (47, 16), (49, 23))                                   # north, to the landing
A('s', (11, 11), (17, 9), (21, 11), (18, 14), (12, 14)); A('s', (3, 6), (9, 3), (14, 3), (12, 6), (7, 9), (3, 9))                                   # two that never joined up
# ---- the warm side has had time to go green; the cold side's shingle
A('.', (1, 23), (6, 23), (8, 25), (4, 26), (0, 25), on='s'); A('.', (23, 25), (28, 20), (29, 25), (28, 28), (25, 29), on='s'); A('.', (34, -1), (39, -1), (41, 4), (43, 7), (42, 11), (40, 9), (36, 5), on='s'); A('.', (40, 15), (42, 13), (44, 16), (43, 20), (41, 21), (40, 18), on='s'); A('.', (13, 11), (18, 10), (18, 12), (14, 13), on='s')
A('_', (-1, 28), (5, 27), (12, 28), (17, 27), (17, 31), (-1, 32), on='s'); A('_', (22, 31), (27, 31), (31, 35), (36, 36), (43, 34), (48, 31), (56, 31), (63, 31), (65, 28), (65, 25), (62, 23), (62, 19), (71, 20), (71, 34), (60, 36), (50, 35), (44, 39), (34, 40), (22, 36), on='s'); A('_', (53, -1), (50, 2), (46, 9), (45, 13), (46, 18), (45, 22), (44, 27), (48, 30), (52, 30), (48, 20), (49, 8), (54, 4), on='s')
# ---- the vault, where the cold comes up through the middle of it
A('%', (30, 28), (32, 26), (36, 26), (38, 28), (38, 30), (36, 32), (32, 32), (30, 30), on='s_.')
# ---- the rock that was here first, and another one further out
ROCK = {1: (((27, 18), (30, 15), (36, 15), (38, 18), (38, 22), (36, 25), (29, 25), (27, 22)), ((28, 44), (33, 41), (39, 41), (44, 44), (42, 48), (34, 49), (29, 48))), 2: (((28, 18), (31, 16), (35, 16), (37, 19), (37, 22), (35, 24), (30, 24), (28, 22)), ((30, 44), (34, 42), (38, 42), (40, 44), (38, 46), (32, 46)))}
for p in ROCK[1]: A('.', *p)
for x, y, k in ((28, 44, '%'), (28, 45, '%'), (29, 43, '%'), (46, 25, '_'), (59, 24, 's'), (61, 26, 's'), (30, 48, '%')): d.g[y, x] = k
COVER = d.text()
h = Sketch(W, H, 66, rock('slate'), "0-51| 0", COVER, dict(), water=('auto', 'Stream', 'pf'), pond=('auto', 'Sea Cave', 'pf'), steps='slate', sand='Sand shore_2', roads=(patch('cs_wet_'),))
sq = np.ones((3, 3)); below = np.ones((H, W), bool)
for n in (1, 2):
    m = np.zeros((H, W), bool)
    for p in ROCK[n]: m |= P(*p)
    below = m = ND.binary_opening(m & below, sq); h.ht[m] = n
h.settle(); at = h.roles(); line = np.zeros((H, W), bool)
for x, y in at: line[y, x] = True
land = h.ht > 0; h.rocky |= land; h.wet = np.isin(h.c, list('~%')) & ~line & ~land; h.green &= h.wet; h.sand = (h.sand | (h.c == '_') | (h.c == '.') & P((44, 14), (73, 14), (73, 40), (44, 40))) & ~land
warm = RC.vauto('pf', 'Stream', 0); cold = RC.vauto('pf', 'Sea Cave', 0); dry = RC.vauto('rejuvenation', 'Sand shore_2', 0); OUT = dict(n=(0, -1), s=(0, 1), w=(-1, 0), e=(1, 0), nw=(-1, -1), ne=(1, -1), sw=(-1, 1), se=(1, 1), inw=(-1, -1), ine=(1, -1), isw=(-1, 1), ise=(1, 1))
for (x, y), k in at.items():
    if h.ht[y, x] != 1: continue
    a, b = min(max(x + OUT[k][0], 0), W - 1), min(max(y + OUT[k][1], 0), H - 1)
    if k in ('n', 'ine', 'inw'): h.raws.append((0, x, y, h.F['rock']['c']))
    elif (h.wet | h.sand)[b, a]: h.raws.append((0, x, y, (cold if h.c[b, a] == '%' else warm) if h.wet[b, a] else dry))
h.flight(32, 23, 2, 2, 'slate'); h.planks(16, 25, 24, 27, 'pier')
# ---- the Envoy's cutter, at anchor in the cold
G9 = {}
for x, y, z, t in K.SHIP: G9.setdefault((x - 36, y - 48), {})[1 if z == 0 else 2] = t
from natural.show import tiles
for i, c in enumerate([0, 1, 2, 3, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]):
    for r in range(11):
        q = G9.get((c, r), {}); lo, up = q.get(1, 0), q.get(2, 0)
        if lo or up: h.raws += [(0, 54 + i, 5 + r, cold), (1, 54 + i, 5 + r, lo), (2, 54 + i, 5 + r, up)]
# ---- the sanctuary
for n, x, y in (('lm_statue', 31, 19), ('nr_col', 30, 17), ('nr_col', 34, 17), ('nr_col', 29, 20), ('nr_col', 35, 20), ('nr_col', 29, 25), ('nr_col', 38, 25), ('nr_col', 28, 29), ('nr_col', 39, 29), ('nr_colfall', 30, 33), ('nr_ruin', 34, 33),
                ('pf_beacon', 10, 22), ('pf_lacearch', 20, 3), ('bs_stack', 66, 14), ('bs_stack2', 52, 39), ('bs_stack', 9, 40), ('cv_drift', 40, 35), ('nt_log', 44, 34), ('nt_log', 63, 31), ('cv_drift', 57, 32), ('x_boulder_slate', 48, 32), ('hb_crates4', 48, 2), ('hb_barrels', 50, 1), ('pf_barricade', 41, 10), ('pf_barricade', 45, 10), ('eb_intake', 51, 28), ('hb_boat4', 64, 24), ('x_boulder_ice', 65, 28), ('x_boulder_ice', 47, 11), ('x_boulder_ice', 53, 31), ('x_boulder_ice', 4, 28), ('x_boulder_ice', 28, 34)): h.put(n, x, y)
h.trees('nt_lime', (3, 22), (26, 22), (36, 2), (41, 16)); h.trees('nt_lime2', (25, 25), (38, 5), (15, 10)); h.trees('tr_teal', (6, 21),)
for n, x, y in (('nt_azalea0', 0, 23), ('nt_azalea1', 28, 26), ('nt_azalea2', 41, 11), ('nt_azalea0', 12, 12)): h.put(n, x, y)
# ---- what each of them left
for n, x, y in (('cs_shell0', 2, 24), ('cs_shell1', 8, 23), ('cs_shell0', 12, 23), ('cs_shell1', 14, 25), ('cs_shell0', 25, 29), ('cs_shell1', 38, 24), ('cs_shell0', 40, 20), ('cs_shell1', 42, 13), ('cs_shell0', 41, 6), ('cs_shell1', 8, 5), ('cs_shell0', 15, 13),
                ('cs_kelp0', 3, 30), ('cs_kelp1', 8, 29), ('cs_wrack0', 13, 29), ('cs_kelp0', 26, 33), ('cs_wrack1', 31, 37), ('cs_kelp1', 38, 36), ('cs_wrack2', 41, 35), ('cs_kelp0', 53, 32), ('cs_wrack3', 60, 33), ('cs_kelp1', 67, 28), ('cs_wrack0', 66, 24), ('cs_wrack1', 47, 13), ('cs_kelp0', 46, 20), ('cs_wrack2', 48, 9),
                ('fw_floe0', 5, 31), ('fw_floe1', 14, 31), ('fw_floe1', 25, 36), ('fw_floe0', 27, 38), ('fw_floe0', 43, 38), ('fw_floe1', 45, 37), ('fw_floe1', 55, 35), ('fw_floe0', 68, 32), ('fw_floe0', 49, 17), ('fw_floe1', 50, 15), ('fw_floe0', 51, 9), ('fw_floe1', 20, 33), ('fw_floe0', 19, 36), ('fw_floe1', 46, 43), ('fw_floe0', 25, 46), ('fw_floe0', 48, 47),
                ('hb_buoy', 23, 38), ('hb_buoy', 33, 39), ('hb_buoy', 47, 37), ('hb_buoy', 53, 25), ('cv_nest', 32, 17), ('cv_nest', 36, 21), ('cv_nest', 33, 22)): h.tile(n, (x, y))
# ---- who came with which
L = h.life
L('EXEGGUTOR', 5, 24, face='down', why='came ashore as a coconut, three summers ago'); L('EXEGGUTOR', 43, 14, face='left', why='so did this'); L('EXEGGCUTE', 9, 5, face='down', why='has just landed'); L('EXEGGCUTE', 27, 28, face='right', why='looking for somewhere to come up')
L('TROPIUS', 40, 7, 'grazes', why='what is left of the leaves is its'); L('MANTINE', 6, 16, 'swims', [(6, 16), (22, 16), (24, 10), (22, 16)], why='goes round and round where it is warm'); L('REMORAID', 5, 17, 'swims', [(5, 17), (21, 17), (23, 11), (21, 17)], why='wherever the Mantine goes'); L('DONDOZO', 24, 17, 'swims', [(18, 19)], why='too big to come any closer in'); L('TATSUGIRI', 22, 18, 'swims', [(17, 21)], why='does the talking for the Dondozo'); L('TATSUGIRI', 33, 35, face='down', why='has nobody to talk for')
L('WALREIN', 36, 44, 'sleeps', why='the rock is his'); L('SEALEO', 34, 46, face='right', why='would like it to be hers'); L('SPHEAL', 40, 46, 'grazes', why='rolls about on it'); L('SPHEAL', 31, 46, 'grazes', why='rolls about on it too')
L('EISCUE', 63, 27, face='down', why='got off the ice here and is regretting it'); L('CETODDLE', 60, 21, 'grazes', why='came down on the ice'); L('ARROKUDA', 12, 34, 'swims', [(30, 41)], why='along the cold side of the line and never over it'); L('ARROKUDA', 14, 36, 'swims', [(32, 40)], why='with the first')
L('CHINCHOU', 33, 29, 'swims', [(35, 29)], why='came up the vault'); L('JELLICENT', 34, 30, 'swims', [(32, 30)], why='comes up after it'); L('CASTFORM', 42, 25, face='down', why='stands on the line and cannot decide'); L('QUAGSIRE', 26, 30, face='left', why='has not noticed which side it is on')
L('TAILLOW', 22, 14, 'flies', [(36, 22), (52, 32)], why='crosses here twice a year'); L('TAILLOW', 20, 15, 'flies', [(34, 23), (50, 33)], why='and so did its mother'); L('TAILLOW', 18, 17, 'flies', [(32, 25), (48, 35)], why='its first time over'); L('SWELLOW', 25, 13, 'flies', [(39, 21), (55, 31)], why='knows the way')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
