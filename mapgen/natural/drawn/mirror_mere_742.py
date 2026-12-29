"""Mirror Mere (742).
What it is: a looking-glass laid down in a wood, with a crack right across it.  The two halves don't meet any more: the far one stands a step higher, and they don't show the same thing.  In the near half it's
midsummer and frozen hard.  In the far half there's a city hanging, upside down, white by daylight, that isn't on any shore; and one street of it you can stand on.
The big thing: the crack, from one side of the wood to the other, a sill of black basalt as wide as a road.  You come over it to get to the other country.
Who lives here: Lento, in the middle of the ice, not singing, and whoever used to sing with her, waiting: a Lapras that comes in every night as far as the edge.  A Ducklett on the bank, and what looks back up
at it out of the water is a Swanna.  A painter, and his Smeargle, who is painting him.  Nothing at all lives in the far half.
The small places: the two lamps where the street begins; the painter's camp and what the lake did to his pictures; the divers' cove; the one real piece of that city anybody's found, a pillar on the west bank;
and the south walk, where somebody's stood a looking-glass of their own, to see which of them was right.  0 the near half and its shores, 2 the sill and the far half."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 62, 56
def shape(*pts): return Canvas(W, H, '.').area('#', *pts)
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
# ---- the shores
R((43, 10), (48, 11), (53, 13), (54, 17), (52, 21), (56, 20), (63, 18), (63, 35), (57, 34), (54, 37), (51, 41), (58, 42), (59, 47), (54, 49), (49, 47), (45, 40), (46, 20), (43, 18))
R((7, 25), (13, 24), (14, 34), (18, 40), (26, 43), (34, 43), (36, 46), (32, 48), (32, 50), (34, 52), (32, 54), (26, 54), (24, 52), (26, 50), (26, 48), (14, 49), (10, 43), (7, 36))
# ---- the glass, and the crack across it
upper = shape((8, -2), (50, -2), (50, 5), (46, 10), (43, 12), (30, 12), (22, 15), (13, 17), (6, 20), (5, 10), (6, 3))
sill = shape((42, 10), (45, 14), (46, 18), (31, 18), (23, 20), (13, 22), (6, 24), (6, 19), (13, 16), (22, 14), (30, 11), (43, 11))
lower = shape((7, 23), (14, 22), (24, 19), (31, 18), (44, 18), (47, 22), (47, 33), (44, 38), (38, 42), (30, 44), (22, 42), (16, 38), (13, 33), (13, 26))
d.g[sill] = '.'; d.g[lower & ~sill] = '~'; d.g[upper & ~sill] = '~'; d.g[24:34, 8:13] = '.'; d.g[35, 45:47] = '.'
# ---- the road from the two woods, as far as the ice and up to the sill
d.run('_', 3, (64, 22), (57, 22), (52, 26), (46, 28), on='.'); d.run('_', 3, (64, 30), (57, 29), (52, 27), on='.'); d.run('_', 3, (51, 26), (50, 21), (50, 15), (47, 14), on='.')
# ---- midsummer, on the side where it's midsummer
G = lambda *p: d.area('"', *p, on='.')
G((54, 24), (63, 25), (63, 28), (57, 27)); G((52, 30), (63, 32), (63, 34), (57, 33), (54, 37), (52, 34)); G((55, 19), (63, 18), (63, 21), (56, 21)); G((8, 34), (14, 35), (18, 41), (15, 44), (10, 42), (8, 38)); G((12, 44), (19, 46), (22, 49), (14, 49)); G((46, 38), (51, 38), (51, 42), (48, 44)); G((8, 25), (11, 24), (10, 28), (8, 28)); G((26, 45), (28, 46), (28, 51), (26, 54), (24, 52), (26, 50)); G((44, 10), (48, 11), (53, 13), (52, 14), (46, 12))
COVER = d.text(); KEY = {}
h = Sketch(W, H, 60, rock('basalt'), "0-55| 0", COVER, KEY, wood=['nt_pine_blue'], pitch=(2, 2), water=('auto', 'Cave Pool', 'pf'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='basalt', shade='n', hedge='night')
h.ridges = True
edge(h, 2, (0, 22), (7, 21), (13, 20), (18, 19), (23, 18), (30, 17), (45, 17), (48, 18), (53, 16), (56, 14), (59, 12)); edge(h, 1, (0, 23), (6, 22), (12, 21), (17, 20), (22, 19), (29, 18), (45, 18), (47, 19), (54, 17), (57, 15), (60, 13))
h.settle(); h.wet &= h.ht % 2 == 0; h.rocky |= sill & (h.ht == 2)
h.flight(49, 18, 3, 2, 'basalt')
# ---- what's in the far half
city = np.zeros((H, W), bool)
for p in (((6, -1), (11, -1), (11, 5), (10, 5), (10, 8), (8, 8), (8, 5), (6, 5)), ((12, -1), (15, -1), (15, 3), (12, 3)), ((16, -1), (22, -1), (22, 8), (21, 8), (21, 10), (20, 10), (20, 13), (18, 13), (18, 10), (17, 10), (17, 8), (16, 8)), ((23, -1), (30, -1), (30, 3), (29, 5), (28, 6), (28, 9), (26, 9), (26, 6), (24, 5), (23, 3)),
          ((38, -1), (43, -1), (43, 6), (42, 6), (42, 9), (40, 9), (40, 6), (38, 6)), ((44, -1), (47, -1), (47, 3), (44, 3))): city |= shape(*p)
h.dyes = {'b': city & (d.g == '~')}
for x, y in ((8, 1), (9, 3), (13, 1), (17, 1), (20, 1), (18, 3), (20, 4), (17, 6), (19, 7), (25, 1), (28, 1), (27, 3), (39, 1), (41, 2), (40, 4), (45, 1)): h.raws.append((2, x, y, K.P1('cv_walllamp')))      # somebody's in
# ---- the ice, the pieces that have come off it, and the one street you can stand on
def pane(m):
    s = shapes(m); h.raws.extend((z, int(x), int(y), K.P1('wf_s%02d' % int(s[y, x])) if z == 0 else 0) for y, x in np.argwhere(m) for z in (0, 1, 2))
near = lambda *p: shape(*p) & (d.g == '~')
pane(near((16, 25), (24, 21), (31, 20), (37, 20), (41, 24), (48, 25), (48, 31), (41, 32), (38, 36), (32, 38), (32, 45), (27, 45), (26, 38), (20, 36), (16, 31)))
pane(near((32, -2), (37, -2), (37, 12), (32, 12)))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the cracks in it.  They all start from where she's sitting
for n, *at in ((0, (26, 26), (24, 24), (23, 30), (31, 26), (33, 24), (30, 31), (31, 33), (27, 33), (35, 28)), (1, (27, 25), (22, 23), (21, 31), (32, 25), (32, 34), (26, 34), (40, 28), (25, 27))): h.tile('fw_crack%d' % n, *at)
# ---- where the street begins
P(('pf_lantern', 31, 10), ('pf_lantern', 37, 9), ('pf_signpost', 37, 11), ('nr_col', 30, 0), ('nr_col', 38, 0), ('nr_col', 30, 4), ('nr_col', 38, 4), ('nr_colfall', 27, 9))
P(('pf_signpost', 54, 24), ('pf_wlamp', 48, 24), ('pf_wlamp', 48, 13), ('nt_shrub0', 45, 12), ('x_boulder_basalt', 43, 19))
# ---- the painter
P(('wr_tent_w', 55, 41), ('mn_mirror', 51, 45), ('pf_logbench', 54, 47), ('wr_firering', 57, 46))
h.tile('mn_portX', (53, 43)); h.tile('mn_portK', (52, 42)); h.tile('mn_portF', (54, 43))
# ---- the angler; the divers' cove
P(('hb_boat1', 43, 36), ('hb_barrel2', 47, 36), ('fw_rack', 49, 33), ('hb_boat3', 18, 37), ('hb_buoy', 24, 41), ('hb_buoy', 17, 36), ('hb_washline', 17, 43), ('hb_posts2', 26, 42))
# ---- the pillar
P(('nr_colfall', 8, 32), ('nr_ruin', 9, 26))
# ---- the south walk
P(('fw_floe0', 43, 21), ('fw_floe1', 45, 23), ('fw_floe0', 21, 39), ('fw_floe1', 23, 40), ('fw_floe1', 37, 38), ('fw_floe1', 14, 36), ('fw_floe0', 17, 23), ('mn_mirror', 29, 52), ('pf_stonebench', 30, 47), ('pf_wlamp', 27, 44), ('pf_wlamp', 32, 44))
T('nt_pine_blue', (55, 35), (53, 20), (8, 41), (21, 47), (33, 46), (46, 10), (53, 39), (12, 37), (14, 46))
L = h.life
L('LAPRAS', 15, 28, 'swims', [(15, 28), (15, 32)], why='sang with her every summer; comes in as far as the ice and waits for her to start')
L('DUCKLETT', 47, 34, 'stands', face='left', why='looking at itself in the water'); L('SWANNA', 45, 34, 'swims', [(45, 34), (45, 33)], face='right', why='what looks back at the Ducklett')
L('DEWGONG', 32, 36, 'sleeps', face='left', why='on the ice in midsummer, not asking questions')
L('SMEARGLE', 52, 46, 'stands', face='right', why='painting the painter')
L('GOLDUCK', 21, 43, 'stands', face='up', why='dives with Ondine; is the one that comes up where they went in')
L('MASQUERAIN', 38, 34, 'flies', [(38, 34), (43, 33), (41, 38)], why='over the open water by the ice'); L('MASQUERAIN', 40, 36, 'flies', [(40, 36), (44, 34), (39, 40)], why='over the open water by the ice')
L('FLOETTE', 59, 26, 'stands', face='left', why='in the long grass, where it is properly summer'); L('RIBOMBEE', 61, 27, 'flies', [(61, 27), (57, 25), (59, 24)], why='from flower to flower to the edge of the ice, and back')
L('SAWSBUCK', 10, 38, 'bolts', face='right', why='down to drink, and gone if you come any nearer')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
