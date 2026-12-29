"""The Petrified Ashwood (663).
What it is: one breath of fire came down on an oak wood three hundred years ago and turned it to stone where it stood; and then the wood fell over, every tree away from the same place.  So you can't get
lost in here.  Whichever way a trunk is lying, walk to its roots, and then on to the next one.
The big thing: the fallen giants, laid out like the spokes of a wheel, longer than houses and higher than your head, and at the hub the one that's still standing.  Round the outside, where the breath was
thinner, the trees are up and still in leaf, and the leaves are stone too.
Who lives here: things that pass for scenery.  A family of Bonsly learning it from the Sudowoodo.  A Coalossal nobody's noticed.  Durant with a road along the top of a trunk and a Heatmor who knows where it
ends.  Two deer, at the only grass there is.
The small places: the camp, where a botanist's got one oak up in a pot; the trunk that's been sawn through, and the slices of it lying about; the hermit's shed and the sentry; the cellar cut into the stone;
the mouth of the lava tube; the heart.  0 the ash, 1 and 2 the trunks."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 78, 56
d = Canvas(W, H, '#'); A = lambda *p: d.area('.', *p)
# ---- the blast: everything inside this came down
A((-1, 24), (7, 23), (9, 17), (9, 14), (14, 14), (18, 9), (25, 8), (32, 10), (32, 15), (28, 19), (34, 21), (40, 15), (46, 11), (52, 9), (60, 8), (68, 12), (71, 20), (70, 27), (65, 33), (60, 37), (52, 39), (46, 38), (42, 42), (36, 46), (26, 46), (22, 42), (14, 38), (9, 33), (-1, 32))
# ---- the giants, each where it fell: roots toward the heart, crown away from it.  The thick ones first
thick = Canvas(W, H, '.'); thin = Canvas(W, H, '.'); G5 = lambda *p: thick.run('o', 5, *p); G3 = lambda *p: thin.run('o', 3, *p)
G5((50, 25), (42, 26), (31, 25)); G5((66, 32), (71, 38), (80, 47)); G5((33, 37), (25, 39), (10, 45)); G5((47, 12), (42, 7), (34, -2))
G3((48, 20), (41, 19), (33, 17)); G3((50, 34), (47, 40), (43, 49)); G3((57, 9), (56, 4), (54, -3)); G3((67, 13), (71, 7), (78, 1)); G3((70, 23), (80, 23)); G3((58, 36), (59, 43), (61, 57)); G3((20, 19), (13, 17)); G3((31, 19), (26, 18))
thin.area('o', (45, 25), (50, 25), (50, 28), (45, 28))          # a boss on the trunk, where the cellar's cut
THICK = thick.g == 'o'; THIN = thin.g == 'o'; d.g[THICK | THIN] = '.'
# ---- where people walk
d.run('_', 3, (-2, 28), (9, 28), (18, 27), (27, 29), (36, 31), (46, 30), (54, 28), (58, 25), on='.'); d.run('_', 3, (23, 27), (23, 17), (22, 9), on='.'); d.run('_', 2, (37, 31), (39, 36), (36, 41), (30, 43), on='.')
# ---- the only ground here that's alive
d.area('"', (53, 18), (62, 18), (65, 20), (66, 23), (64, 27), (61, 29), (57, 28), (53, 27), (51, 25), (52, 21), on='._r'); d.area('=', (53, 19), (62, 19), (64, 22), (63, 25), (60, 26), (56, 26), (53, 25), (52, 22), off='')
R = lambda *p: d.area('r', *p, on='.')
R((31, 21), (48, 22), (49, 24), (31, 24)); R((11, 31), (18, 33), (26, 34), (22, 38), (15, 38), (10, 34)); R((10, 19), (19, 20), (19, 22), (15, 23), (10, 23)); R((41, 38), (46, 39), (42, 43), (36, 46), (33, 45), (38, 42)); R((51, 35), (57, 33), (58, 36), (52, 39)); R((60, 9), (66, 13), (68, 18), (64, 18), (60, 13)); R((49, 11), (55, 10), (54, 15), (50, 18), (46, 17)); R((66, 24), (71, 25), (68, 30), (64, 30)); R((26, 10), (32, 11), (31, 15), (26, 16))
R((11, 11), (18, 11), (19, 15), (14, 15), (11, 13)); R((39, 33), (47, 33), (46, 36), (44, 38), (41, 37)); R((26, 31), (31, 31), (31, 34), (27, 34))
# ---- what's left of the breath
d.area('~', (30, 9), (36, 8), (39, 11), (38, 15), (34, 17), (31, 14))
COVER = d.text(); KEY = dict(r='tg_rust')
h = Sketch(W, H, 61, rock('brown'), "0-55| 0", COVER, KEY, wood=['x_tree_ash'], water=('auto', 'Magma', 'pf'), roads=[('patch', 'E_floorpatch_'), ('patch', 'wf_g')], steps='brown', shade='e', hedge='ash', ground=[[K.P1('S_f0'), K.P1('S_f1')], [K.P1('S_f2'), K.P1('S_f0')]])
h.ridges = True; h.raise_(1, THICK | THIN); core = Canvas(W, H, '.'); C3 = lambda *p: core.run('o', 3, *p)
C3((49, 25), (42, 26), (32, 25)); C3((67, 33), (71, 38), (80, 47)); C3((32, 37), (25, 39), (11, 45)); C3((46, 11), (42, 7), (34, -2)); h.raise_(2, core.g == 'o')
# ---- the bank the lava tube comes out of
def ring(n, *pts): h.raise_(n, Canvas(W, H, '.').area('#', *pts))
ring(1, (9, -2), (36, -2), (34, 4), (31, 7), (28, 9), (16, 9), (13, 7), (9, 5)); ring(2, (10, -2), (35, -2), (33, 3), (30, 6), (28, 8), (17, 8), (14, 6), (10, 4)); ring(3, (11, -2), (34, -2), (31, 3), (28, 5), (28, 7), (18, 7), (14, 4), (11, 3)); ring(4, (13, -2), (32, -2), (29, 3), (24, 5), (17, 4))
h.settle(); inked = h.rock
def two_rocks(L, wet, a=h.F, b=rock('basalt'), bank=h.box(8, 0, 36, 9) & ~THICK & ~THIN):
    """the bank by the lava tube is black glass; it only ever changes the colour of what's already drawn"""
    out = inked(L, wet); same = {v: b[k][q] for k in ('rock', 'grass') for q, v in a[k].items() if v}; same.update({a[k]: b[k] for k in ('ise', 'isw', 'ine', 'inw') if k in a})
    for z in (0, 1):
        for y, x in np.argwhere(bank): L[z, y, x] = same.get(int(L[z, y, x]), L[z, y, x])
    return out
h.rock = two_rocks; h.rocky |= h.ht > 0; h.wild &= h.ht == 0; h.wet &= h.ht == 0
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
P(('pf_minemouth', 21, 7))
# ---- the heart: boughs first, then the trunk in front of them
P(('x_dead_ash', 52, 18), ('x_dead_ash', 55, 18), ('x_dead_ash', 58, 18), ('x_dead_ash', 61, 18), ('x_dead_ash', 53, 16), ('x_dead_ash', 57, 16), ('x_dead_ash', 60, 16), ('x_dead_ash', 55, 14), ('x_dead_ash', 58, 14))
S = K.STAMPS['pf_g_elder']
for j in range(7, 12):
    for i in range(12):
        for z in (1, 2):
            t = int(S['layers'][z][j][i])
            if t and (j > 7 or 4 <= i <= 7): h.raws += [(0, 52 + i, 12 + j, K.P1('wf_g00')), (z, 52 + i, 12 + j, t)]
# ---- the stumps the giants came off
P(('nt_stump_big', 51, 22), ('nt_stump_big', 49, 11), ('nt_stump_big', 63, 29), ('nt_stump_big', 52, 30), ('nt_stump_big', 65, 14), ('nt_stump_big', 35, 34))
# ---- crowns, what's left of them, at the far ends
T('x_dead_ash', (28, 23), (29, 26), (30, 16), (12, 36), (17, 41), (24, 17), (11, 20), (38, 9), (41, 45))
# ---- the trunk somebody sawed through to get to the tube, and the slices
h.tile(5147, (21, 19), (21, 20), (25, 20), (19, 24), (20, 25)); P(('hb_boxes', 25, 17), ('nt_log', 26, 21))
# ---- the camp, and the oak
P(('wr_tent_w', 11, 24), ('wr_firering', 17, 30), ('pf_logbench', 14, 31), ('nt_sapling', 13, 28), ('hb_barrel2', 14, 25), ('hb_crates4', 15, 26))
# ---- the hermit's shed
P(('hb_shed', 32, 30), ('hb_barrel2', 34, 31))
P(('cr_orange_c', 58, 23), ('pf_signpost', 8, 25), ('x_boulder_basalt', 40, 14), ('x_boulder_basalt', 44, 17), ('x_boulder_grey', 62, 34), ('x_boulder_grey', 16, 11), ('x_boulder_grey', 26, 43), ('x_boulder_grey', 70, 29), ('x_boulder_grey', 9, 21), ('sk_pebbles', 53, 34))
T('x_dead_ash', (59, 25), (64, 26), (66, 21), (33, 22), (42, 22), (28, 39), (71, 38), (47, 41), (34, 18))
T('x_dead_char', (40, 34), (13, 13))
L = h.life
L('BONSLY', 61, 27, 'stands', face='down', why="the Sudowoodo's eldest, being a sapling"); L('BONSLY', 63, 28, 'stands', face='down', why='being a sapling, but it moved'); L('BONSLY', 64, 24, 'grazes', face='left', why='has forgotten it was meant to be a sapling')
L('SAWSBUCK', 55, 26, 'stands', face='right', why='the only green antlers in the ash, at the only green grass'); L('DEERLING', 56, 28, 'sleeps', face='left', why='asleep in the only grass it has ever seen')
L('DURANT', 34, 24, 'walks', [(34, 24), (48, 24)], face='right', why='along the top of the trunk: it is the main road from the nest'); L('DURANT', 36, 25, 'walks', [(36, 25), (48, 25)], face='right', why='along the top of the trunk with something in its jaws'); L('HEATMOR', 32, 28, 'stands', face='up', why='knows where the road along the trunk comes down')
L('COALOSSAL', 42, 17, 'sleeps', face='left', why='people take it for a boulder'); L('CARKOL', 43, 16, 'sleeps', face='right', why='learning to be taken for a boulder')
L('NUMEL', 29, 11, 'sleeps', face='right', why='its hump against the warm edge of the pool')
L('GOLETT', 33, 35, 'stands', face='down', why='the sentry at the shed: five days without blinking')
L('SIZZLIPEDE', 20, 14, 'grazes', face='right', why='comes and goes by the lava tube'); L('SIZZLIPEDE', 19, 12, 'grazes', face='down', why='comes and goes by the lava tube')
L('DRUDDIGON', 26, 38, 'sleeps', face='left', why='in the sun on top of the trunk'); L('SKARMORY', 45, 9, 'stands', face='down', why="nests in the broken end; there's nothing soft in it")
L('CARBINK', 51, 37, 'stands', face='left', why='grew here')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
