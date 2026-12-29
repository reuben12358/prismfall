"""Ebbmouth, Mill Quay (167).
What you'd tell a friend: there's a dock with no water in it.  The river stopped, the tide went out of it and didn't come back, and a Wailmer calf is lying in the mud with the whole strike standing at the edge.
The one big thing: that dock, black and empty, and the black yard over it full of people with nothing to do.
Who's here: the Guild, out on strike, facing the halls; the grain that isn't going anywhere, and the Rattata who think it's the best week of their lives.
Small places: the stage and the two banners; the wall of sacks under the bank; the dock, with boats sitting on its floor; the vote outside the first hall; the dam, and the way round to it behind the mill; the far bank, where one
    barge is still loading.
Not one chimney is smoking.  Heights: 0 the yard, the dock and the quay, 2 the halls."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *

d = Canvas(40, 30, '#'); R = lambda *p: d.area('.', *p)
# ---- the bank the halls stand on, and the way round behind the mill to the dam
R((1, 5), (3, 2), (12, 2), (13, 3), (20, 3), (21, 11), (1, 11)); R((22, 8), (26, 6), (31, 6), (31, 11), (24, 16), (20, 16), (21, 12))
# ---- the yard, the far bank
R((0, 13), (24, 13), (31, 12), (32, 30), (25, 30), (22, 28), (9, 28), (8, 24), (3, 23), (0, 20)); R((35, 8), (39, 8), (38, 13), (39, 18), (40, 22), (39, 29), (35, 29))
# ---- the pond above the dam, and what gets through it
d.area('~', (25, -1), (40, -1), (40, 6), (38, 8), (38, 10), (29, 10), (29, 7), (27, 5), (24, 3)); d.area('~', (31, 9), (36, 9), (36, 29), (38, 29), (38, 31), (32, 31), (32, 28), (31, 27))
d.area('%', (30, -1), (40, -1), (40, 4), (35, 6), (31, 4), (28, 1), (28, -1), on='~')
# ---- black: the soot on the bank, the yard's stones, the floor of the dock
d.area('=', (3, 8), (12, 7), (20, 8), (20, 11), (4, 11)); d.area('=', (22, 9), (27, 7), (30, 7), (30, 9), (24, 10), (24, 15), (21, 14))
d.area('_', (4, 15), (9, 14), (9, 13), (19, 13), (21, 14), (24, 16), (31, 16), (31, 21), (4, 21))
d.area('=', (11, 21), (28, 21), (28, 29), (22, 29), (20, 28), (13, 28), (10, 26), (9, 23)); d.area('~', (18, 24), (20, 24), (20, 23), (23, 23), (23, 25), (21, 25), (21, 26), (18, 26))
d.run('+', 3, (29.5, 26), (29.5, 31)); d.run('+', 2, (37, 9), (37, 28)); d.run('+', 3, (6.5, 13), (6.5, 15))
COVER = d.text()
KEY = {}
h = Sketch(40, 30, 52, rock('basalt'), "0-29| 0", COVER, KEY, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'Still water snow', 'reborn'), roads=[('street', 'iron'), ('patch', 'L_floorpatch_'), ('auto', 'Packed Snow', 'pf')], steps='basalt', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Sea deep', 'rejuvenation'))
mass(h, 0, 2, (-4, -4), (23, -4), (23, 3), (22, 5), (22, 13), (-4, 13))
h.settle(); h.wet &= h.ht == 0
h.flight(5, 11, 3, 2, 'basalt')
h.planks(24, 21, 27, 28, 'pier'); h.planks(28, 17, 30, 27, 'pier'); h.planks(28, 8, 37, 9, 'pier'); h.planks(15, 16, 17, 17, 'pier'); h.planks(35, 17, 35, 18, 'pier')
for n, x, y in (('wb_long3', 8, 7), ('wb_long2', 14, 8), ('wb_smoke', 27, 15)): h.house(n, x, y)
# ---- the dam: black stone under the walk, and the river coming over the middle of it
F = RC.vauto('rejuvenation', 'Waterfall (1)', 0); fall = np.zeros((30, 40), bool); fall[10:12, 32:35] = True; sh = shapes(fall, edge=False)
for x in (31, 35): h.raws += [(1, x, 10, K.P1('qy_f1m0')), (1, x, 11, K.P1('qy_f2m0'))]
h.raws += [(1, int(x), int(y), F + int(sh[y, x])) for y, x in np.argwhere(fall)]
for x, y in ((29, 22), (30, 22), (29, 23), (30, 23)): h.raws += [(0, x, y, K.P1('st_basalt%d' % (0 if x == 29 else 2)))]        # the worn steps, let into the edge of the quay
for n, x, y in (
        # the vote
        ('wr_tally', 10, 8), ('hb_boxes', 3, 8), ('fw_wood', 18, 9),
        # the strike
        ('wr_ban_ise', 14, 15), ('wr_ban_ise', 18, 15), ('fw_brazier', 9, 17), ('fw_brazier', 22, 16), ('sh_campfire', 8, 14), ('fw_ban_i', 23, 18), ('fw_ban_i', 8, 19), ('pf_barricade', 28, 26), ('hb_cask', 24, 26),
        # the cart that hasn't moved
        ('wr_supply', 2, 15), ('hb_barrels', 1, 14),
        # signs and lamps
        ('pf_signpost', 27, 16), ('pf_signpost', 30, 25), ('pf_wlamp', 24, 14), ('pf_wlamp', 28, 23), ('pf_wlamp', 38, 9),
        # wheels
        ('eb_wheel1', 31, 13), ('eb_wheel1', 31, 19),
        # the floor of the dock
        ('fw_boat', 11, 24), ('hb_boat2', 14, 26), ('hb_posts2', 10, 21), ('hb_post1', 14, 21), ('hb_post1', 19, 21), ('hb_post1', 23, 21), ('hb_post1', 23, 25),
        # the far bank
        ('hb_boat1', 32, 17), ('fw_wood', 37, 15), ('hb_boxes2', 38, 19), ('hb_post1', 36, 23), ('hb_posts3', 34, 26),
        ('hb_boat3', 27, 4), ('x_boulder_basalt', 33, 23)): h.put(n, x, y)
for n, *at in (('wr_sacks', (17, 13), (18, 13), (19, 13), (20, 13), (19, 14), (20, 14), (21, 14), (12, 13), (13, 13), (21, 15), (25, 16)), ('L_rock0', (15, 13), (16, 13)), ('L_rubble0', (3, 14), (23, 12), (2, 21), (9, 22)), ('L_rubble1', (22, 11), (7, 22), (24, 19)),
               ('cs_wrack0', (12, 22), (20, 22)), ('cs_wrack1', (13, 23), (22, 26)), ('cs_wrack2', (18, 23), (11, 26)), ('cs_wrack3', (16, 25), (21, 22)), ('cs_shell0', (15, 22),), ('cs_shell1', (22, 22),), ('hb_bollard0', (30, 18), (30, 24), (28, 20)), ('hb_rope', (29, 19), (38, 17)), ('fw_floe0', (33, 3),), ('fw_floe1', (36, 5),), ('fw_drift1', (4, 22), (35, 13))):
    for q in at: h.tile(n, q)
for n, x, y in (('x_pine_snow', 23, 5), ('x_pine_snow', 38, 11), ('x_tree_snow', 5, 24), ('x_pine_snow', 1, 21), ('x_pine_snow', 38, 25)): h.tree(n, x, y)
# ---- who lives here
for who, x, y, does, path, face, why in (
    ('WOOLOO', 5, 9, 'stands', (), 'right', "one of the shearers' two, waiting outside the hall to be told whether it has a vote"), ('WOOLOO', 6, 10, 'stands', (), 'right', 'the other. It thinks they do'),
    ('RATICATE', 20, 15, 'stands', (), 'up', 'no grain moves till the tolls drop, so it has all week'), ('RATTATA', 13, 14, 'stands', (), 'up', 'hers, at the short end of the sacks'), ('RATTATA', 17, 14, 'stands', (), 'right', 'hers, keeping a lookout and not very well'),
    ('GURDURR', 17, 19, 'stands', (), 'up', 'on strike, in line with everybody else, with its girder on its shoulder'), ('TIMBURR', 18, 20, 'stands', (), 'up', 'copying it'),
    ('MUDBRAY', 4, 16, 'stands', (), 'left', "in the shafts of the carter's cart. Nobody has told it"), ('HOUNDOUR', 13, 16, 'sleeps', (), 'left', 'by the fire, since there is one'),
    ('TRUBBISH', 22, 12, 'stands', (), 'down', 'behind the mill, where the sweepings go'),
    # the floor of the dock
    ('STUNFISK', 12, 23, 'sleeps', (), 'down', 'perfectly happy. This is what it likes'), ('SHELLOS', 15, 24, 'grazes', (), 'right', 'over the mud, looking for the sea it came in with'), ('TYMPOLE', 20, 25, 'swims', ((19, 25), (21, 24)), 'left', 'in the last of the water, and it is the last of the water'),
    # the pond
    ('SWANNA', 34, 1, 'swims', ((36, 1), (36, 4), (31, 4), (31, 1)), 'right', 'round the pond with three behind her'), ('DUCKLETT', 33, 1, 'swims', ((36, 1), (36, 4), (31, 4), (31, 1)), 'right', 'the first of them'),
    ('DUCKLETT', 32, 1, 'swims', ((36, 1), (36, 4), (31, 4), (31, 1)), 'right', 'the second'), ('DUCKLETT', 31, 2, 'swims', ((31, 1), (36, 1), (36, 4), (31, 4)), 'up', 'the one that is always a bit behind'),
    # the race and the far bank
    ('CHEWTLE', 34, 13, 'swims', ((34, 15), (35, 14)), 'up', 'under the dam, snapping at what comes over it'), ('WINGULL', 34, 11, 'flies', ((35, 16), (33, 24), (30, 17)), 'down', 'down the race past the wheels and back up'),
    ('KRABBY', 37, 22, 'grazes', (), 'left', "after the crabber's customers"), ('LUVDISC', 35, 25, 'swims', ((35, 22), (35, 21)), 'up', 'hanging about by the posts, like him')):
    h.life(who, x, y, does, path, face, why)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
