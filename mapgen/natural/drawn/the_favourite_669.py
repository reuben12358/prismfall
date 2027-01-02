"""The Favourite (669): the hole behind the Directorate's boiler, in the Cinderhorn Caldera.
What it is: a pocket where the gas came up and sat.  Nobody can breathe in there for long, and nobody knows that better than a Salazzle.
What's happened since: she's had it done up.  She's got a ledge over the fire with a couch on it, and a rug, and a looking glass.  They got her those.  They've got scars.
The big thing: her up there, looking in the glass, and five of them underneath in a half circle, each with something he's brought.
Who's here: her.  Them.  And a Drampa, who was passing, saw presents, and thought it was somebody's birthday.
Small places: the heap in the corner, which is everything she's been given and didn't care for.
0 the floor, 2 the ledge.
Where things are: they're the presents.  The leaf came furthest: there isn't a green one on this mountain."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Favourite"
W, H = 38, 26; P1 = K.P1
MOVED = {(5, 13): (10, 13), (8, 16): (15, 13), (27, 11): (12, 14)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
ledge = A((6, 4), (18, 4), (18, 6), (20, 7), (20, 11), (8, 11), (8, 10), (5, 10), (5, 6))
low = A((3, 10), (8, 10), (8, 11), (20, 11), (20, 9), (31, 9), (34, 11), (34, 18), (29, 19), (29, 20), (21, 20), (21, 23), (18, 23), (18, 20), (8, 20), (8, 18), (3, 17))
d.g[ledge | low] = '.'; floor = d.g == '.'
d.area('~', (20, 6), (32, 6), (34, 8), (34, 11), (30, 12), (25, 11), (22, 12), (20, 11)); lava = d.g == '~'
d.area('_', (4, 12), (9, 11), (18, 12), (19, 15), (16, 17), (8, 17), (4, 15), on='.')                  # where they wait.  It's worn
h = Dyed(W, H, 61, rock('basalt'), "0-25| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), roads=[('patch', 'E_floorpatch_')], steps='basalt', shade='n', hedge='char', ground=[[P1('L_f0'), P1('L_f1')], [P1('L_f3'), P1('L_f2')]], ease=False)
gap = lambda m: ND.distance_transform_cdt(~np.pad(m, 1), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ledge & ~lava, 2, np.where(low | lava, 0, np.minimum.reduce([gap(ledge) + 2, gap(low | lava), np.full((H, W), 4)]))); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~(floor | lava)
h.raws += [(1, 18 + i, 22, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
h.flight(6, 8, 2, 2, 'basalt')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- hers: the rug, the couch, the glass, and a plant that's having a hard time of it
for y, r in ((6, 'n'), (7, ''), (8, 's')):
    for x in range(10, 16): h.raws.append((1, x, y, P1('mn_rugR_' + (r + ('w' if x == 10 else 'e' if x == 15 else '') or 'c'))))
P(('lm_couch', 11, 6), ('mn_mirror', 15, 5), ('mn_palm_big', 17, 5), ('mn_candelabra', 9, 5), ('cr_red_t', 7, 4)); T('mn_hatboxes', (13, 5)); T('mn_orchid', (14, 5)); T('cr_red_c', (6, 6), (16, 5))
# ---- everything she hasn't cared for
P(('mn_harp', 30, 14), ('hb_boxes', 31, 16), ('mn_dummy', 33, 13), ('mn_gramophone', 29, 16)); T('hb_buoy', (32, 15)); T('mn_rocking', (28, 18)); T('mn_globe', (33, 17)); T('lm_junk2', (29, 18), (27, 17)); T('hb_keg', (30, 18)); T('mn_trunk', (28, 15)); T('cs_shell0', (31, 18))
T('gd_crack0', (22, 14), (26, 13), (17, 18)); T('gd_crack1', (23, 14), (27, 13), (24, 17)); T('L_rubble0', (11, 19), (5, 17), (25, 16)); T('L_rubble1', (20, 18), (23, 19), (4, 13)); T('L_rock0', (9, 19), (24, 13)); T('L_rock1', (22, 18), (24, 19)); P(('L_stal', 3, 14), ('cr_red_e', 21, 12)); T('cr_red_c', (22, 13), (4, 16), (33, 12))
L('SALAZZLE', 14, 7, face='up', turns=False, why="looking in the glass.  Knows exactly how many of them there are, and what each of them's holding")
L('SALANDIT', 8, 13, face='up', turns=False, why="brought himself.  It was all he had"); L('SALANDIT', 10, 15, face='up', turns=False, why="has brought sweets")
L('SALANDIT', 12, 16, face='up', turns=False, why="has brought a leaf.  He went down to Gutterfall for it, and it took him nine days"); L('SALANDIT', 15, 15, face='up', turns=False, why="has brought medicine.  She isn't ill.  He panicked")
L('SALANDIT', 17, 13, face='left', turns=False, why="is looking at what the others have brought, and is going to go home")
L('DRAMPA', 20, 16, face='left', why="was passing.  Saw everybody with presents and thought it was a birthday.  Is waiting for the cake")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
