"""Frostflat Causeway (560).
What you'd tell a friend: the herring fleet froze in on its way home, bows to the stair, and a Walrein is getting them out one boat a day.
The one big thing: a wall.  Dressed stone, end to end, standing in the sea: open water and floes on one side of it, and under it on the other side ice as far as the border and wet salt sand after it.  It steps out in the
    middle, where two kingdoms put their stones, and that is the only place it isn't straight.
Who's here: people cross it with salt, going west, and with furs, going east.  Seals on the ice, Wiglett in the sand, a Tauros that has found out what it was pulling.
Small places: the fleet and the channel they are sawing to it; the shack and the fishing hole; the border stones with the brass bolted between them; the wagon that has spilt its salt; the last two pans; the fur-trader's
    sled, which ran the whole causeway by itself and stopped in a salt heap with the Spheal still on it (he is at the other end, waiting).
Heights: 0 the ice, the sand and the sea, 2 the road.  The chain is at x 34, and the fence, the wall and the creek below keep it the only way across."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *

d = Canvas(64, 30, '~'); R = lambda *p: d.area('.', *p)
R((0, -2), (8, -2), (8, 2), (10, 3), (15, 2.4), (18, 3.4), (21, 4), (25, 6), (25, 8), (66, 8), (66, 18), (39, 18), (39, 19), (33, 20), (33, 31), (-2, 31), (-2, 2), (0, 1.6)); R((26, 5), (37, 5), (37, 9), (26, 9))
# ---- the salt side: a tidal flat, and the creek that keeps it from the ice
R((39, 17), (66, 17), (66, 24), (59, 25), (55, 27), (47, 28), (42, 26), (39, 24))
d.area('+', (42, 19), (45, 18), (50, 18), (54, 18), (56, 20), (61, 22), (66, 21), (66, 24), (59, 24), (55, 26), (47, 27), (43, 26), (41, 24), (39, 21), (40, 18), on='.')
d.area('%', (33, 20), (37, 20), (37, 18), (39, 18), (39, 22), (41, 25), (47, 28), (55, 27), (59, 25), (66, 24), (66, 31), (33, 31)); d.run('%', 2, (50, 29), (49, 26), (51, 23), (54, 22), (54, 20))
# ---- floes, thick at the frozen end and none at the other
R((26, 1), (32, 1), (32, 3), (26, 3)); R((35, 1), (40, 1), (41, 2), (41, 5), (38, 5), (38, 3), (35, 3)); R((44, 1), (48, 1), (48, 3), (47, 3), (47, 5), (43, 5), (43, 2), (44, 2)); R((51, 3), (52, 2), (54, 2), (54, 4), (53, 5), (51, 5))
# ---- the ice, and the water they have sawn in it
d.area('=', (-2, 24), (5, 23), (9, 23), (14, 22), (14, 19), (17, 18), (26, 18), (27, 20), (28, 20), (28, 31), (-2, 31)); d.run('~', 4, (15, 32), (15, 27), (16, 24))
d.area('#', (-2, 3), (1, 3), (1, 6), (0, 16), (-2, 18), on='.')
d.run('_', 3, (3.5, -2), (3.5, 7), (6, 11), (10, 12.5), (34, 12.5)); d.run('+', 3, (35, 12.5), (52, 12.5), (57, 13.5), (66, 13.5)); d.run('_', 3, (30.5, 13), (30.5, 31)); d.run('_', 3, (12.5, 13), (12.5, 20))
G = lambda k, *p: d.area(k, *p, on='.+')
G('"', (4, 8), (9, 8), (16, 8), (19, 10), (10, 11), (7, 10)); G('"', (0, 9), (3, 11), (6, 14), (4, 16), (0, 17)); G('b', (57, 18), (66, 18), (66, 23), (63, 23), (62, 20), (60, 18)); G('b', (51, 25), (56, 23), (59, 24), (55, 26), (51, 27))
COVER = d.text()
KEY = dict(b='tg_straw')
h = Sketch(64, 30, 52, rock('grey'), "0-29| 0", COVER, KEY, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'KristilineWatersFrozen', 'rejuvenation'), roads=[('auto', 'Packed Snow', 'pf'), ('auto', 'Frozen Pond', 'pf'), ('patch', 'cs_wet_')], steps='grey', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Still water snow', 'reborn'))
mass(h, 0, 2, (-4, 2), (0, 1.6), (0, -4), (8, -4), (8, 2), (10, 3), (15, 2.4), (18, 3.4), (21, 4), (25, 6), (25, 8), (26, 8), (26, 5), (37, 5), (37, 8), (68, 8), (68, 18), (37, 18), (37, 20), (27, 20), (27, 18), (16, 18), (14, 17), (9, 17), (6, 19), (2, 21), (-4, 21))
h.settle(); h.wet &= h.ht == 0
h.flight(11, 15, 3, 2, 'grey'); h.flight(29, 18, 3, 2, 'grey'); h.flight(40, 16, 3, 2, 'grey')
# ---- the wall: dressed stone from the end of the hill to the edge of the map, standing out where the border is
stair = {(x, y) for a, b in ((29, 18), (40, 16)) for x in range(a, a + 3) for y in range(b - 1, b + 2)}
for x0, x1, y in ((18, 26, 15), (27, 36, 17), (37, 63, 15)):
    for x in range(x0, x1 + 1):
        for j, k in enumerate(('lip', 'f1', 'f2')):
            if (x, y + j) not in stair: h.raws.append((1, x, y + j, K.P1('qy_%s%s' % (k, 'w0' if x == x0 and x0 != 37 else 'e0' if x == x1 and x1 == 36 else 'm%d' % (x % 3 == 0)))))
for y in (15, 16): h.raws += [(1, 27, y, K.P1('qy_W0')), (1, 36, y, K.P1('qy_E0'))]
h.planks(55, 4, 57, 9, 'pier')
for y in (*range(5, 11), 15, 16, 17): h.raws.append((1, 34, y, K.P1('fw_pal_v')))
h.raws += [(1, 28, 16, 0), (1, 35, 16, 0)]
for x0, y0, x1, y1, k in ((44, 19, 47, 21, 'brine'), (49, 19, 52, 21, 'brp')):                  # two of the old pans still have brine in them: fresh, and nearly done
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile('%s_%s' % (k, (('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')) or 'c'), (x, y))
for n, x, y in (
        # the border
        ('fw_stone', 28, 9), ('fw_stone', 30, 9), ('wr_dial', 29, 10), ('pf_beacon', 30, 5), ('fw_ban_i', 33, 7), ('fw_ban_e', 35, 7), ('pf_wlamp', 28, 13), ('pf_wlamp', 32, 13), ('wr_tripod', 21, 5), ('fw_peg', 18, 6), ('fw_peg', 23, 8), ('fw_peg', 26, 10),
        # the wagon that has spilt its salt
        ('pf_wagon', 42, 9), ('hb_salt2', 45, 9), ('wr_sacks', 41, 10), ('pf_signpost', 60, 10), ('pf_signpost', 32, 24),
        ('x_boulder_grey', 39, 8), ('x_boulder_grey', 49, 7), ('x_boulder_grey', 51, 8), ('x_boulder_grey', 60, 7), ('x_boulder_grey', 24, 7), ('hb_post1', 54, 5), ('hb_post1', 58, 7), ('hb_boat1', 58, 4),
        # the fleet, with its bows to the stair
        ('fw_boat', 19, 20), ('fw_boat', 23, 19), ('fw_boat', 19, 23), ('fw_boat', 23, 24), ('fw_boat', 19, 26), ('fw_boat', 14, 26), ('x_boulder_ice', 11, 24), ('x_boulder_ice', 10, 26), ('x_boulder_ice', 12, 27), ('fw_sled', 8, 25), ('hb_shed', 3, 24), ('fw_rack', 6, 23), ('sh_campfire', 3, 20), ('hb_boxes', 1, 20),
        # the old road
        ('pf_wlamp', 28, 19), ('hb_post1', 28, 24), ('hb_post1', 32, 27), ('hb_posts3', 34, 23), ('hb_posts3', 36, 27),
        # the salt
        ('hb_salt1', 60, 17), ('hb_salt0', 62, 18), ('hb_salt1', 60, 19), ('fw_sled', 58, 20)): h.put(n, x, y)
for n, *at in (('fw_hole', (22, 22), (26, 27), (6, 28)), ('fw_hole_t', (5, 27),), ('fw_crack0', (18, 22), (9, 28), (26, 23)), ('fw_crack1', (22, 20), (24, 27), (2, 28)), ('fw_crack2', (27, 25), (12, 29), (20, 29)), ('cs_wrack1', (42, 23), (50, 25)), ('cs_wrack3', (47, 24), (61, 23)), ('cs_shell0', (48, 22), (62, 22)), ('fw_drift1', (7, 12), (15, 14), (25, 14)), ('fw_drift2', (36, 14),)):
    for q in at: h.tile(n, q)
for who, x, y, does, path, face, why in (
    ('WALREIN', 16, 20, 'stands', (), 'right', 'breaking the ice out from round the next boat with his tusks: a boat a day'),
    ('MACHOKE', 12, 23, 'walks', ((8, 23),), 'left', 'dragging the sawn blocks clear of the channel'),
    ('CUBCHOO', 6, 26, 'stands', (), 'left', 'fishing. It has not caught anything'), ('SEEL', 22, 23, 'stands', (), 'down', 'come up through its hole to see what the noise is'), ('SPHEAL', 23, 22, 'sleeps', (), 'left', 'asleep against the hull, out of the wind'),
    ('SPINDA', 10, 28, 'walks', ((12, 26), (9, 26), (8, 29)), 'right', 'it cannot walk straight on a road, never mind on ice'),
    ('AVALUGG', 38, 2, 'sleeps', (), 'right', 'one of the floes, nearly'), ('WINGULL', 39, 1, 'sleeps', (), 'left', 'riding on it'), ('SEALEO', 28, 1, 'sleeps', (), 'right', 'hauled out on the pack'), ('SPHEAL', 30, 1, 'stands', (), 'left', 'hers'), ('SEEL', 45, 1, 'stands', (), 'down', 'on a floe that is going the wrong way'),
    ('TAUROS', 46, 11, 'stands', (), 'up', 'it pulled the wagon this far and has found out what is in it: licking the salt'), ('SKITTY', 8, 22, 'stands', (), 'up', 'after the picnic'),
    ('SPHEAL', 59, 21, 'stands', (), 'left', 'the fur-trader\'s. It came down the whole causeway on the sled and stopped when the salt did'),
    ('WIGLETT', 43, 24, 'bolts', (), 'left', 'in the wet sand, down it goes'), ('WIGLETT', 45, 25, 'bolts', (), 'up', 'the same'), ('WIGLETT', 46, 23, 'bolts', (), 'down', 'the same'), ('WIGLETT', 61, 22, 'bolts', (), 'right', 'over the creek, by itself'),
    ('DEWGONG', 36, 24, 'swims', ((36, 21), (38, 21), (37, 26), (43, 28)), 'up', 'up the creek with the tide and down again'),
    ('WINGULL', 53, 1, 'flies', ((60, 3), (62, 9), (56, 6), (48, 4)), 'right', 'round the end of the jetty'), ('WINGULL', 22, 26, 'flies', ((26, 22), (21, 18), (14, 22), (16, 28)), 'up', 'over the fleet, in case anybody has left a fish')):
    h.life(who, x, y, does, path, face, why)
for x, y in ((8, 4), (13, 4)): h.tree('x_tree_snow', x, y)
for x, y in ((11, 4), (17, 4)): h.tree('x_pine_snow', x, y)
h.raws += [(1, 0, y, rock('grey')['grass']['w']) for y in (0, 1)]
# ---- the snow gives out under the town wall, where the sun gets at it
bare = Canvas(64, 30, '.'); bare.area('g', (59, 10), (62, 9.6), (66, 10), (66, 12), (57, 12), (57, 11)); bare = h.two(bare.g == 'g') & (h.c != '+') & ~h.wet; near = ND.binary_dilation(bare, np.ones((3, 3))) & ~bare & ~h.wet; edge_ = shapes(~bare); R_ = h.roles()
for y, x in np.argwhere(bare | near):
    x, y = int(x), int(y)
    if bare[y, x]: h.raws.append((0, x, y, int(K.SH_GRASS[y % 2][x % 2])))
    elif (x, y) not in R_ and h.c[y, x] in '.b"' and edge_[y, x]: h.raws += [(0, x, y, int(K.SH_GRASS[y % 2][x % 2])), (1, x, y, K.P1('wf_s%02d' % edge_[y, x]))]
for n, x, y in (('nt_shrub1', 62, 10), ('gr_tuft0', 59, 11), ('fw_drift1', 58, 9)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
