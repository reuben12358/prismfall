"""Glassmere (753).
What it is: it's always the middle of the night in the lake.  The sun can be out and there's the moon, in the water, and the stars, and none of them the ones you know.  So they built the village twice: every
house on the north side has its twin on the south, in case the lake should forget what it's meant to be reflecting.
The big thing: the lake, the shape of an open eye, with the one long pier straight across it from the north stair to the south shore.
Who lives here: everybody, and whoever is the same on the other side.  The cat on this step and the cat on that one.  Two Psyduck, one at each end of the pier, waiting for the other to come across.  One of the
stars is a Staryu.  Three Clefairy that came down for the moon and can't make out what it's doing in there.  The moon's the only thing in Glassmere there's one of.
WHAT IT'S BUILT OF (Briar, 2027-01-02): dark logs under slate, and round windows, every one of them, because what they look out at is round.  It's a glass village: they blow it, grind it and silver it, and the sand comes off the lake.
ITS OWN BUILDING: the glass hall, a whole front of panes in a frame of tree trunks, where the mirrors are made.  There's another one on the south shore, and if you ask which is the real one they ask you which side you're standing on.
Across from the Center, where its twin ought to be, there's a lodge nobody's seen open.
The small places: the glass hall, with the morning's mirrors out to cool, and the other glass hall; the reading-pool up its own stair; the fisherman's yard; the flower garden between the apothecary and the Center; the
fishing huts on the west shore.  0 the shore, 3 the terrace, 5 the reading-pool."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 68, 56
def shape(*pts): return Canvas(W, H, '.').area('#', *pts)
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
# ---- the terrace; the reading-pool; both shores; the way in from the Mere and from the wood
R((9, 7), (13, 4), (17, 1), (36, 1), (47, 3), (57, 4), (60, 9), (60, 15), (55, 18), (45, 19), (30, 20), (14, 20), (9, 17))
R((4, 17), (12, 18), (30, 20), (50, 19), (52, 24), (58, 28), (64, 28), (66, 34), (64, 47), (58, 50), (54, 54), (44, 54), (37, 58), (31, 58), (30, 54), (12, 54), (8, 50), (10, 43), (7, 38), (4, 34), (-2, 33), (-2, 25), (4, 24))
# ---- wood left standing in it: behind the gardens, and between one yard and the next
B = lambda *p: d.area('#', *p, on='.')
B((9, 5), (17, 0), (22, 0), (20, 4), (15, 7), (9, 9)); B((37, 0), (49, 2), (48, 6), (43, 7), (38, 4))
R((31, 53), (38, 53), (38, 58), (31, 58)); B((58, 3), (62, 6), (62, 15), (59, 13)); B((4, 17), (9, 18), (6, 23), (3, 23)); B((-2, 32), (5, 32), (8, 40), (4, 40)); B((52, 20), (58, 28), (53, 25)); B((47, 45), (58, 44), (64, 46), (58, 51), (53, 55), (48, 52)); B((62, 36), (66, 34), (66, 46), (61, 45)); B((31, 46), (32, 46), (32, 50), (30, 50))
# ---- the eye, and the stone it's set in
eye = shape((12, 31), (18, 27.5), (24, 25), (30, 24), (42, 24), (48, 25), (54, 28), (59, 31), (54, 35), (48, 38), (42, 39.5), (30, 39.5), (24, 38.5), (18, 35.5)); d.g[eye] = '~'
# ---- streets
S = lambda w, *p: d.run('_', w, *p, on='.')
S(3, (-3, 29), (6, 28), (10, 24), (18, 21), (30, 21), (42, 21), (50, 22)); S(2, (48, 21), (48, 16), (52, 16)); S(3, (27, 22), (27, 16)); S(2, (10, 16), (27, 16), (36, 16), (42, 16), (48, 16)); S(2, (32, 16), (33, 9), (31, 7), (24, 7))
S(3, (8, 28), (9, 36), (14, 40), (22, 42), (34, 42), (46, 42), (56, 40), (61, 36), (61, 31), (57, 31)); S(3, (34, 42), (34, 58)); S(2, (11, 52), (24, 52), (34, 52), (47, 52)); S(2, (12, 42), (11, 47), (11, 52)); S(2, (50, 22), (55, 25), (61, 30))
ring = ND.binary_dilation(eye, np.ones((3, 3)), iterations=2); d.g[ring & ~eye] = '='; d._put('=', shape((9, 30), (14, 30), (14, 33), (9, 33)) & ~eye, None, None); d._put('=', shape((56, 30), (62, 30), (62, 33), (56, 33)) & ~eye, None, None)
d.g[22, 21:28][d.g[22, 21:28] == '.'] = '='; d.g[43, 42:47][d.g[43, 42:47] == '.'] = '_'
g = lambda k, *p: d.area(k, *p, on='.')
g('"', (23, 1), (37, 1), (37, 4), (24, 4)); g('"', (38, 5), (45, 7), (45, 10), (38, 7)); g('"', (12, 43), (22, 44), (22, 45), (12, 45)); g('"', (36, 44), (47, 44), (47, 46), (36, 45)); g('"', (52, 38), (58, 38), (52, 41), (47, 40)); g('"', (6, 24), (9, 20), (12, 20), (8, 25)); g('"', (12, 34), (18, 38), (14, 38), (11, 35)); g('"', (54, 26), (60, 27), (60, 29), (55, 27)); g('"', (36, 47), (38, 47), (38, 51), (36, 51))
COVER = d.text()
h = Sketch(W, H, 60, rock('grey'), "0-55| 0", COVER, {}, wood=['tr_teal'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('auto', 'Gravel Spring', 'pf'), ('street', 'pale')], steps='grey', shade='g')
h.ridges = True
edge(h, 3, (0, 13), (6, 15), (11, 17), (31, 17), (37, 18), (45, 17), (51, 18), (56, 16), (61, 13)); edge(h, 2, (0, 14), (6, 17), (12, 18), (17, 19), (24, 18), (31, 18), (38, 19), (45, 18), (52, 19), (57, 17), (62, 15)); edge(h, 1, (0, 16), (5, 18), (11, 19), (17, 20), (24, 19), (31, 19), (39, 20), (45, 19), (53, 20), (58, 19), (63, 17))
h.raise_(4, shape((50, -2), (70, -2), (70, 11), (60, 13), (58, 16), (48, 16), (47, 10), (49, 5)))
h.settle(); h.wet &= h.ht == 0
h.flight(26, 17, 3, 3, 'grey'); h.flight(47, 17, 3, 3, 'grey'); h.flight(51, 15, 3, 1, 'grey')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the houses, and the houses.  Read down either side: they're the same
h.house('ap_pcred', 27, 15)
for n, x, y0, y1 in (('tl0', 13, 14, 50), ('tl4', 19, 14, 50), ('tl6', 42, 14, 50), ('gl_shed', 7, 22, 40)): h.house(n, x, y0); h.house(n, x, y1)
h.house('tl3', 27, 50)
DOORS = {(19, 14): (19, 14), (27, 50): (27, 50)}
# ---- the two gardens, the two barrels
for y in (12, 13): h.tile(4939, (23, y)); h.tile(4941, (24, y))
for y in (48, 49): h.tile(4939, (23, y)); h.tile(4941, (24, y))
P(('pf_pcsign', 22, 14), ('hb_washline', 33, 12), ('hb_barrel2', 11, 14), ('hb_barrel2', 11, 50), ('mn_mirror', 39, 15), ('mn_mirror', 39, 51), ('mn_mirror', 44, 15), ('mn_mirror', 44, 51), ('pf_wlamp', 24, 20), ('pf_wlamp', 24, 42), ('pf_wlamp', 44, 20), ('pf_wlamp', 44, 42))
# ---- the reading-pool
P(('lm_fountain', 50, 7), ('nr_col', 49, 12), ('pf_signpost', 56, 9), ('nr_col', 49, 6), ('nr_col', 57, 6), ('pf_stonebench', 54, 4))
# ---- the fisherman's yard
P(('pf_p_net', 36, 10), ('hb_fish', 37, 7), ('hb_boxes', 37, 12))
# ---- the piers
h.planks(33, 23, 35, 40, 'pier'); h.planks(31, 29, 37, 33, 'pier'); h.planks(12, 30, 25, 32, 'pier'); h.planks(43, 30, 58, 32, 'pier')
P(('pf_wlamp', 31, 27), ('pf_wlamp', 37, 27), ('hb_boat1', 20, 27), ('hb_boat1', 20, 34), ('hb_posts2', 46, 28), ('hb_post1', 28, 33), ('pf_signpost', 31, 44))
# ---- what's in it
moon = np.zeros((H, W), bool)
for y, x0, x1 in ((33, 42, 46), (34, 41, 47), (35, 40, 48), (36, 40, 48), (37, 41, 47), (38, 42, 46)): moon[y, x0:x1 + 1] = True
h.dyes = {'y': moon & (h.c == '~')}
star, small, falling = (K.P1('gd_sheen2'), K.P1('gd_sheen3')), K.P1('hb_glint1'), K.P1('gd_sheen0')
for i, (x, y) in enumerate(((22, 28), (25, 27), (27, 28), (28, 30), (30, 26), (27, 35), (24, 35), (22, 35), (29, 37), (39, 26), (41, 28), (44, 27), (47, 27), (50, 28), (39, 36), (40, 33), (51, 35), (50, 34), (30, 35), (26, 37))): h.raws.append((2, x, y, star[i % 2]))
for x, y in ((24, 28), (38, 28), (42, 26), (31, 36), (25, 33), (49, 37), (48, 28)): h.raws.append((2, x, y, small))
h.raws += [(2, 28, 26, falling), (2, 39, 34, falling)]
# ---- shores
P(('x_boulder_grey', 6, 36), ('x_boulder_grey', 56, 22), ('hb_boat3', 13, 35), ('hb_boat3', 13, 27), ('fw_rack', 5, 26), ('pf_logbench', 24, 40), ('pf_logbench', 24, 22), ('pf_logbench', 41, 41), ('pf_wlamp', 3, 27), ('pf_wlamp', 38, 53), ('pf_wlamp', 30, 53), ('nt_shrub0', 46, 49), ('pf_stonebench', 60, 34))
T('nt_tree_pink', (31, 12), (31, 48), (35, 4), (45, 5), (36, 48)); T('tr_teal', (13, 20), (6, 30), (58, 24), (23, 45), (56, 37), (62, 33))
L = h.life
for y in (15, 51): L('GLAMEOW', 18, y, 'sleeps', face='left', why='on the step in the sun; there is one on the step over the water')
L('PSYDUCK', 35, 24, 'stands', face='down', why='waiting for the other one to come across'); L('PSYDUCK', 35, 39, 'stands', face='up', why='waiting for the other one to come across')
L('HOOTHOOT', 38, 16, 'stands', face='right', why='outside the glass hall, on its left leg'); L('HOOTHOOT', 38, 52, 'stands', face='right', why='outside the other glass hall, on its right leg')
L('ROSELIA', 23, 11, 'stands', face='left', why='in among the flowers'); L('ROSELIA', 31, 50, 'stands', face='left', why='the other one; its flower bed is half under the lodge, and it is waiting outside about that')
L('STARYU', 45, 28, 'swims', [(45, 28), (45, 26)], why='one of the stars')
L('CLEFAIRY', 43, 41, 'stands', face='up', why='came down for the moon'); L('CLEFAIRY', 45, 41, 'stands', face='up', why='came down for the moon, and it is in the lake'); L('CLEFAIRY', 47, 40, 'stands', face='left', why='is asking the other two what they do now')
L('LANTURN', 23, 33, 'swims', [(23, 33), (29, 34), (28, 37)], why='nobody looking down could tell which light is it')
L('NATU', 50, 13, 'stands', face='left', why='stares into the reading-pool; has read it already')
L('GOLDEEN', 40, 29, 'swims', [(40, 29), (40, 27)], why='among the stars')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
