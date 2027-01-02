"""The Heartgarden (294).
1. What it is: a garden somebody stopped in the middle of weeding.  Elin Hale had done as far as the tree; she stood up, and she is the tree.  To the left of her the bed's in rows.  To the right it's never been
   touched since, by anybody, and nobody's ever had to be told.
2. The one big thing: the water.  It comes out of the terrace wall in two falls and goes round her in the shape the garden's named for, and the two halves meet again at the bottom.  Everything else in Verdance is
   ruled; this isn't.
3. Who lives here: bees, and everybody who's quiet round her.
4. Small places: the bed; the potting shed, with what he was growing still coming up in the frames; the prayer rope, with more ribbon on it than rope; the east wall, where the roses have come in again, as he told her
   they would; the post-box by the gate.
What happens on the terrace (story_ch9, story_ch10): the Queen, the Sovereign, Meridian and a crowd stand along row 8 from the stairhead to the chapel, and Tamsin runs the length of it.  So it's bare.
0 the garden, 3 the terrace.
BUILT OF (Briar, 2027-01-02): two wooden houses and no more.  The chapel's in the same sawn boards and wood tiles as the market, tall and narrow with a round door, so that it looks like a house somebody prays in; the potting
shed's four squares of log.  ITS OWN BUILDING is the tree: nobody's been allowed to build anything here that you'd look at first."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(40, 40, '&'); d.area('#', (-1, 23), (3, 23), (6, 30), (12, 34), (20, 34), (28, 33), (30, 41), (-1, 41)); R = lambda *p: d.area('.', *p)
# ---- the terrace: the shed at one end, the chapel at the other
R((4, 4), (6, 2), (12, 2), (13, 6), (26, 6), (27, 4), (34, 4), (35, 9), (35, 12), (4, 12))
# ---- the garden, and the way in from the Glasshouse Ward
R((3, 12), (36, 11), (37, 16), (37, 30), (33, 32), (28, 33), (26, 36), (24, 37), (12, 37), (10, 33), (5, 31), (3, 28)); R((1, 18), (5, 18), (5, 23), (1, 23))
# ---- the water
W_ = dict(off='')
d.run('~', 3, (14.5, 9), (14.5, 13), (11.5, 15), (10, 18), (10.5, 21), (13.5, 24.5), (17, 27.5), (19.5, 30.5), **W_); d.run('~', 3, (25.5, 9), (25.5, 13), (28, 15), (29.5, 18), (29, 21), (26, 24.5), (22.5, 27.5), (20, 30.5), **W_); d.area('~', (17, 28), (23, 28), (23, 30), (21, 32), (19, 32), (17, 30))
# ---- paving for the people who come to look; grit for the people who work here
r = lambda k, w, *p: d.run(k, w, *p, on='.')
d.area('_', (15, 8), (35, 8), (35, 9), (15, 9), on='.'); r('_', 4, (20, 9), (20, 14)); d.area('_', (14, 15), (22, 15), (22, 16), (15, 16), (15, 22), (13, 22), (13, 16)); r('_', 3, (0, 20.5), (15, 20.5)); r('_', 2, (14, 22), (17, 23), (24, 23), (27, 21)); r('_', 3, (31, 20.5), (33.5, 20.5), (33.5, 15)); r('_', 3, (6, 21), (7, 26), (12, 31), (16, 33.5)); d.area('_', (15, 32), (24, 32), (24, 34), (15, 34), on='.'); d.area('_', (17, 34), (23, 34), (23, 38), (17, 38), on='.#')
r('=', 2, (4, 8), (15, 8)); r('=', 2, (29, 23), (37, 23)); r('=', 2, (33, 22), (33, 28), (27, 32), (24, 33))
# ---- the bed.  What she'd done, and what she hadn't got to
d.area('+', (15, 16), (20, 16), (20, 22), (15, 22), on='._')
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (20, 15), (24, 14), (26, 17), (27, 19), (24, 20), (24, 22), (22, 22), (20, 19)); G('"', (23, 24), (26, 22), (25, 25), (21, 27), (20, 24)); G('p', (34, 12), (37, 12), (37, 22), (35, 22), (35, 17), (34, 15)); G('p', (34, 25), (37, 25), (37, 30), (33, 31), (35, 28)); G('"', (4, 13), (9, 13), (8, 17), (4, 17)); G('"', (4, 24), (6, 25), (8, 29), (9, 32), (5, 30)); G('"', (24, 28), (30, 27), (29, 31), (25, 32), (23, 32)); G('p', (32, 3), (36, 4), (36, 7), (33, 7))
d.g[7:9, 12:28] = np.where(d.g[7:9, 12:28] == '~', '.', d.g[7:9, 12:28])                              # the springs come out of the wall itself; you can walk over them
COVER = d.text()
h = Sketch(40, 40, 53, rock('chalk'), "0-39| 0", COVER, dict(p='tg_pink'), wood=['tr_oak'], wood2={'&': ['nt_blossom', 'tr_pink', 'nt_blossom']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('auto', 'Gravel(G)', 'rejuvenation'), ('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
h.ridges = True
edge(h, 3, (0, 7), (3, 9), (36, 8), (38, 7)); edge(h, 2, (0, 9), (2, 10), (35, 10), (38, 9)); edge(h, 1, (0, 12), (4, 11), (34, 11), (37, 10)); h.settle(); h.wet &= (h.c == '~')
h.flight(18, 9, 4, 3, 'chalk'); h.planks(8, 19, 12, 21, 'pier'); h.planks(27, 19, 31, 21, 'pier')
def P(*t):
    for n, x, y in t: h.put(n, x, y)
F = dict(b=4939, w=4941, k=5639, r=5630, m=5638)
def sow(row, x, y):
    for i, c in enumerate(row):
        if c in F: h.tile(F[c], (x + i, y))
# ---- the bed: rows as far as the tree, one colour to a row, and her tools where she put them down
h.tree('nt_blossom', 18, 19)
for y, row in ((16, 'wwwww'), (18, 'bbb'), (20, 'rrr'), (21, 'k')): sow(row, 15, y)
h.tile('mn_soil', (15, 17), (16, 17), (17, 17), (15, 19), (16, 19), (17, 19)); h.tile('cv_tools', (17, 21)); h.tile('mn_trunk_open', (16, 21))
sow('k w', 22, 18); sow('m k', 21, 16); P(('nt_fern0', 23, 15), ('nt_shrub0', 24, 16), ('nt_azalea1', 25, 18), ('pf_signpost', 17, 22), ('nt_shrub1', 20, 24))
h.tile('mn_petals', (18, 21), (20, 21), (21, 20), (17, 24), (20, 24), (22, 21), (16, 15), (19, 24), (18, 15), (13, 20), (21, 13))
# ---- where the halves meet: stones, one person at a time
h.tile('pf_stepstone0', (19, 27), (20, 28), (19, 29), (20, 30), (19, 31)); h.tile('pf_stepstone1', (20, 27), (19, 28), (20, 29), (19, 30), (20, 31))
# ---- the potting shed: his frames, his pots, his water-butt
P(('gl_shed', 7, 2), ('hb_barrel2', 11, 5), ('pf_planter0', 4, 6), ('pf_planter1', 4, 4), ('hb_boxes', 12, 4)); h.tile('mn_trough_l', (12, 7), (4, 7)); h.tile('mn_trough_r', (13, 7), (5, 7)); h.tile('hb_keg', (10, 6)); h.tile('mn_orchid', (6, 6))
# ---- the chapel, up its steps; and the bench across from it
P(('mm20', 28, -1), ('nt_azalea0', 26, 4), ('nt_azalea2', 32, 5), ('nt_azalea1', 34, 4), ('pf_stonebench', 24, 6), ('lm_statue', 16, 5), ('pf_wlamp', 22, 4), ('pf_wlamp', 28, 4))
h.porch(29, 7, 3, 1, 'chalk')
# ---- the prayer rope: posts, and what's been tied to it since the spring
P(('pf_shrine', 32, 12)); h.tile('dl_post', (30, 12), (35, 12)); h.tile('dl_cloth_y0', (31, 12), (34, 12))
# ---- the roses, by the east wall
P(('nt_azalea0', 36, 13), ('nt_azalea1', 35, 16), ('nt_azalea2', 36, 19), ('nt_azalea0', 36, 26), ('nt_azalea1', 35, 29), ('nt_azalea2', 33, 9)); P(('pf_stonebench', 29, 25))
# ---- the gate, and the post-box he held it over a long time
P(('pf_morris', 3, 17), ('pf_wlamp', 6, 16), ('pf_wlamp', 5, 21), ('nt_shrub0', 1, 16)); 
# ---- the way down: steps cut under the roots, a parapet each side, and dark at the bottom
h.flight(18, 34, 4, 3, 'chalk'); h.raws += [(z, x, 37, K.P1('cv_pit0') if z == 0 else 505 if z == 2 else 0) for x in range(18, 22) for z in range(3)]
h.raws += [(1, x, y, P1) for x, P1 in ((17, K.P1('qy_E0')), (22, K.P1('qy_W0'))) for y in (36, 37)] + [(2, x, y, 505) for x in (17, 22) for y in (36, 37)]
P(('pf_signpost', 16, 33), ('nt_azalea0', 23, 35), ('nt_azalea2', 15, 36), ('pf_wlamp', 23, 31))
# ---- trees out by themselves
for x, y in ((2, 13), (10, 34), (28, 30), (8, 24)): h.tree('tr_oak', x, y)
for x, y in ((15, 4), (24, 3), (36, 24), (4, 1)): h.tree('nt_blossom', x, y)
# ---- who's here.  Quietly
L = h.life
L('SUDOWOODO', 18, 25, 'stands', face='up', why='has seen how she stands, with her arms up, and stands like it too')
L('LUVDISC', 10, 23, 'swims', [(13, 26), (18, 30)], why='goes down the left side of the heart'); L('LUVDISC', 28, 23, 'swims', [(25, 26), (21, 30)], why='goes down the right side of it, and they meet at the bottom')
L('COMBEE', 13, 18, 'flies', [(18, 18), (16, 16), (15, 20)], why='does the rows, and keeps to the rows'); L('COMBEE', 26, 16, 'flies', [(21, 17), (24, 19), (22, 24)], why='does the other side, and hasn\'t been seen since Tuesday')
L('LILLIGANT', 14, 19, 'stands', face='right', why='waters up to the tree every morning, and stops there')
L('DIGLETT', 4, 8, 'stands', face='up', why='turned his frames over for him while he was away.  Is still doing it'); L('CHERUBI', 6, 7, 'stands', face='up', why='sat with the seedlings, to encourage them')
L('PIDGEY', 4, 18, 'stands', face='left', why='sits by the post-box for the Gale Post, and lets on that it can read')
C_ = 'threads ribbon on to the prayer rope for people who can\'t reach'
L('COMFEY', 31, 11, 'flies', [(34, 11)], why=C_)
L('GOGOAT', 34, 20, 'sleeps', why='the only thing in Verdance that can keep up with the roses.  Is having a rest'); L('SKIDDO', 35, 24, 'grazes', why='has just found out about roses')
L('FLABEBE_1', 23, 17, 'flies', [(25, 21), (22, 26)], why='can\'t find a flower it wants more than this one'); L('ROSELIA', 33, 30, 'stands', face='left', why='counts how far they\'ve come since yesterday')
L('FURFROU', 25, 7, 'sleeps', why='the Queen\'s, outside the chapel')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
