"""Lantern Isle (658).
What it is: the lighthouse went dark, and nobody could find the keeper, so everybody who lives here hung up a lantern of their own.  Now there's a string of them over every door and a dozen more adrift in
the lagoon, and boats come in by those.
The big thing: the lagoon.  The island's curled round it like an arm round a bowl, a spit on the far side and one gap for the tide, and the lanterns go round in it all day before they find the way out.
Who lives here: an Ampharos on the edge of the headland, who's got a light and has drawn her own conclusions.  Chinchou under the lanterns, looking up.  Two Exeggutor being palm trees.  A Turtonator on the
warm sand, and a Drampa who's minding somebody's child.
The small places: Bob's shop, which used to be the front half of a boat; the driftwood fire; the hot pool on the east beach; the jetty with the Lapras; the keeper's yard, with his kettle still out.
0 the sand, 1 the green, 5 the headland."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 72, 56
def shape(*pts): return Canvas(W, H, '.').area('#', *pts)
d = Canvas(W, H, '~'); A = d.area
# ---- the island is sand all the way round
A('s', (12, 6), (21, 5), (24, 9), (29, 7), (36, 9), (41, 6), (50, 4), (60, 6), (67, 12), (69, 20), (67, 26), (69, 31), (68, 38), (62, 41), (56, 41), (53, 46), (48, 45), (46, 41), (40, 40), (34, 42), (31, 47), (26, 46), (23, 42), (16, 43), (11, 39), (13, 35), (19, 34), (14, 31), (9, 29), (6, 24), (8, 18), (11, 13))
# ---- the lagoon, and its mouth
A('~', (17, 23), (20, 20), (26, 20), (29, 23), (28, 30), (23, 34), (17, 34), (14, 29), (15, 25)); A('~', (18, 30), (18, 34), (4, 35), (4, 31), (12, 29))
# ---- the hot pool
A('%', (62, 32), (64, 30), (66, 31), (66, 34), (63, 35), (62, 34)); d.g[8, 24] = 's'
# ---- the green: the village on one piece of it, the foot of the headland on the other
village = shape((20, 11), (25, 10), (34, 11), (42, 8), (42, 27), (33, 27), (33, 21), (29, 19), (20, 19)); foot = shape((39, 29), (52, 29), (60, 31), (60, 35), (51, 38), (42, 38), (38, 34))
rock1 = shape((40, 10), (44, 6), (50, 5), (60, 7), (65, 13), (67, 22), (65, 27), (60, 30), (52, 31), (51, 30), (40, 30), (39, 24), (40, 17))
d.g[village | foot | rock1] = '.'
# ---- bamboo
B = lambda *p: d.area('#', *p, on='.')
B((21, 11), (26, 10), (34, 11), (41, 9), (41, 14), (34, 14), (33, 15), (27, 14), (23, 14)); B((38, 30), (43, 30), (43, 37), (41, 37), (38, 34)); B((49, 30), (59, 31), (59, 35), (51, 37), (49, 35)); B((45, 9), (50, 8), (50, 13), (44, 14)); B((56, 10), (60, 13), (61, 19), (57, 19))
# ---- the way
d.run('_', 3, (22, 19), (22, 16), (30, 16), (34, 20), (35, 27), on='.'); d.run('_', 3, (46, 30), (46, 38), on='.'); d.area('=', (46, 21), (49, 21), (49, 23), (58, 23), (58, 25), (52, 26), (44, 26), (44, 23), on='.')
G = lambda *p: d.area('"', *p, on='.')
G((24, 17), (28, 17), (31, 20), (27, 19), (24, 19)); G((25, 13), (32, 14), (32, 15), (26, 15)); G((55, 19), (60, 19), (59, 23), (55, 23))
# ---- marram, on the sand where the wind piles it
M = lambda *p: d.area('m', *p, on='s')
M((8, 18), (11, 13), (14, 12), (13, 17), (12, 21), (7, 23)); M((23, 39), (29, 38), (34, 40), (33, 43), (30, 45), (27, 45), (24, 42)); M((33, 29), (37, 28), (37, 34), (35, 35)); M((62, 36), (68, 34), (68, 38), (62, 41), (59, 40)); M((48, 41), (51, 40), (50, 45), (48, 45)); M((27, 8), (36, 9), (34, 11), (25, 10))
COVER = d.text(); KEY = dict(m='tg_straw')
h = Sketch(W, H, 56, rock('sand'), "0-55| 0", COVER, KEY, wood=['pf_bamboo'], pitch=(2, 2), water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation'), ('street', 'pale')], steps='sand', shade='g', sand='Sand shore', pond=('auto', 'Sea(Grass)', 'rejuvenation'))
h.ridges = True
h.raise_(1, village | foot)
# ---- the headland
h.raise_(2, rock1); h.raise_(3, shape((41, 11), (45, 7), (50, 6), (59, 8), (64, 13), (66, 22), (64, 27), (56, 29), (52, 30), (50, 29), (41, 29), (40, 24), (41, 17)))
h.raise_(4, shape((42, 11), (45, 8), (51, 7), (58, 9), (63, 14), (65, 22), (63, 26), (55, 28), (51, 28), (42, 28), (41, 24), (42, 18))); h.raise_(5, shape((43, 12), (46, 9), (51, 8), (57, 10), (62, 14), (64, 22), (62, 25), (54, 27), (51, 27), (43, 27), (42, 24), (43, 18)))
h.settle(); h.wet &= h.ht == 0
for x, y in h.roles():                                                  # the lip of the green has the beach's sand under it, not grass
    if any(0 <= y + j < H and 0 <= x + i < W and h.ht[y + j, x + i] == 0 for i in (-1, 0, 1) for j in (-1, 0, 1)): h.sand[y, x] = True
h.sand |= h.c == 'm'; h.sand |= rock1 & ~foot & ~village & (h.ht <= 2) & (h.ht > 0)      # and so have the bottom two ledges of the headland
h.flight(21, 18, 3, 1, 'sand'); h.flight(34, 26, 3, 1, 'sand'); h.flight(45, 37, 3, 1, 'sand'); h.flight(44, 26, 4, 4, 'sand')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- the pier from the lake, and the jetty in the cove
h.planks(14, 0, 18, 8, 'pier'); h.planks(19, 41, 21, 45, 'pier'); P(('pf_signpost', 19, 5), ('hb_boat1', 10, 2), ('hb_boat3', 22, 44), ('hb_post1', 18, 44), ('hb_posts2', 12, 3))
# ---- the ones they hung up themselves
def string(x0, x1, y):
    for x in range(x0, x1 + 1): h.tile('pf_lstring%d' % ((x + y) % 3), (x, y))
P(('pf_wlamp', 24, 13), ('pf_wlamp', 29, 13)); string(25, 28, 13); P(('pf_wlamp', 39, 20), ('pf_wlamp', 34, 20)); string(35, 38, 20); P(('pf_wlamp', 34, 27))
P(('pf_wlamp', 13, 6), ('pf_wlamp', 19, 40), ('pf_wlamp', 48, 32), ('pf_wlamp', 43, 32)); string(44, 47, 32)
# ---- and the ones that got away
for x, y in ((22, 22), (25, 23), (20, 25), (26, 27), (22, 28), (17, 29), (19, 32), (13, 32), (9, 33), (5, 31), (2, 34)): h.tile('cv_walllamp', (x, y))
# ---- the light that's out, and the keeper's yard
P(('lighthouse', 50, 7), ('hb_keg', 52, 23), ('sh_small', 45, 16), ('hb_washline', 47, 13), ('cv_lamp_off', 49, 22), ('nt_azalea0', 43, 23))
# ---- the village
P(('gl_flat1', 35, 14), ('hb_shed', 30, 12), ('hb_wheelhouse', 30, 25), ('hb_barrel2', 33, 27), ('pf_p_net', 30, 31), ('wr_firering', 36, 24), ('cv_drift', 37, 25), ('pf_logbench', 38, 23))
P(('sk_pebbles', 28, 40), ('hb_boat2', 15, 19), ('pf_seastack', 64, 46), ('pf_seastack2', 68, 43), ('hb_fish', 34, 30), ('sk_boulder', 59, 41), ('sk_boulder', 40, 38), ('sk_boulder', 20, 9), ('x_boulder_sandstone', 65, 27), ('cv_drift', 16, 41), ('cv_drift', 55, 43), ('lm_steam0', 63, 31), ('lm_steam0', 65, 32), ('hb_barrel2', 61, 30))
for n, x, y in ((0, 17, 25), (1, 14, 26), (2, 28, 32), (3, 20, 35), (0, 14, 37), (1, 38, 40), (2, 45, 40), (3, 57, 39), (0, 30, 44)): h.tile('cs_wrack%d' % n, (x, y))
for n, x, y in ((0, 25, 36), (1, 27, 36), (0, 11, 26), (1, 52, 42), (0, 40, 36)): h.tile('cs_shell%d' % n, (x, y))
P(('pf_bamboo', 12, 8), ('pf_bamboo', 22, 9), ('pf_bamboo', 31, 39), ('pf_bamboo', 25, 39), ('pf_bamboo', 18, 36))
L = h.life
L('AMPHAROS', 49, 25, 'stands', face='down', why='somebody has to; she stands at the edge with her tail lit from dusk')
L('CHINCHOU', 23, 25, 'swims', [(23, 25), (21, 27)], why='under the lanterns, looking up'); L('CHINCHOU', 24, 28, 'swims', [(24, 28), (25, 25)], why='under the lanterns, looking up'); L('LANTURN', 14, 32, 'swims', [(14, 32), (7, 32)], why='sees the lanterns out through the gap')
L('VOLBEAT', 27, 22, 'flies', [(27, 22), (22, 24), (18, 28), (23, 29)], why='signalling to a lantern; it does not signal back'); L('ILLUMISE', 30, 23, 'stands', face='left', why='watching him do it')
L('EXEGGUTOR_1', 9, 20, 'stands', face='down', why='being a palm tree'); L('EXEGGUTOR_1', 11, 17, 'stands', face='down', why='being a palm tree, a bit behind the first one')
L('DRAMPA', 25, 17, 'stands', face='left', why='has decided Kiki is his to look after'); L('ROCKRUFF', 26, 36, 'grazes', face='left', why='digging, for the sake of digging')
L('TRUMBEAK', 27, 33, 'flies', [(27, 33), (32, 32), (33, 37), (27, 37)], why="Keoni's flock, up on the warm air"); L('TRUMBEAK', 31, 36, 'flies', [(31, 36), (27, 36), (26, 32), (32, 32)], why="Keoni's flock, up on the warm air"); L('PIKIPEK', 28, 35, 'stands', face='up', why="Keoni's youngest, not up on anything yet")
L('TURTONATOR', 53, 39, 'sleeps', face='left', why='asleep where the sand is warmest; people walk round him'); L('PYUKUMUKU', 42, 39, 'stands', face='down', why='somebody threw it back; it came out again')
L('WISHIWASHI', 43, 44, 'swims', [(43, 44), (40, 45), (43, 47)], why='the shoal Makoa has been trying for all day'); L('WISHIWASHI', 42, 45, 'swims', [(42, 45), (39, 46), (42, 48)], why='the shoal Makoa has been trying for all day'); L('WISHIWASHI', 44, 45, 'swims', [(44, 45), (41, 46), (44, 48)], why='the shoal Makoa has been trying for all day')
L('MANTINE', 30, 51, 'swims', [(30, 51), (14, 50)], why='along the south of the island and back'); L('MANTYKE', 32, 52, 'swims', [(32, 52), (16, 51)], why='trying to keep up')
L('ORANGURU', 64, 32, 'swims', [(64, 33), (65, 32)], why='in the hot pool, and not getting out for you'); L('COMFEY', 47, 24, 'stands', face='down', why='made itself out of the flowers in the keeper\'s yard')
L('KRABBY', 14, 40, 'walks', [(14, 40), (17, 40)], face='left', why='along the tideline, sideways'); L('WINGULL', 33, 32, 'stands', face='left', why='waiting for Bob to turn round')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
