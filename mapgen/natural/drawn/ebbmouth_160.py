"""Ebbmouth (160).
What you'd tell a friend: the river goes through the town twice.  Once down the middle, under the lock gates; and once round the back as a mill-race, past the clinic, along the wall of the Guild Hall, under the market and out through
    a boat pool, and a boy races his toy boat down it against a Buizel.
The one big thing: that water.  The Ebb down the middle and the race round behind it make the hall, the mill and the pier an island, and every street is only the way from one landing to the next.
Who's here: a fishing port with its Guild on strike, so there's a fire and a bench and a Machoke with its arms folded, and the fish still have to be weighed.
Small places: the pickets' fire outside the clinic; the tow-horse on the path to the Mill Quay; the race and the pool; the creek behind the net loft where the diver and the old boat are; the fish quay, with Seels under the scales;
    the two whale's ribs the old whaler stands between; the mole, and a Slowpoke on the end of it.
Heights: 0 the town, 2 the net-menders' bank, the hill in the corner, and along the bottom the back of the same tor the road runs under in Gullcry."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *

d = Canvas(60, 54, '#'); R = lambda *p: d.area('.', *p)
# ---- the net-menders' bank
R((2, 7), (18, 7), (19, 9), (19, 12), (2, 12)); R((5, 2), (8, 2), (8, 8), (5, 8)); R((8, 5), (13, 5), (13, 8), (8, 8))
# ---- the west town, under it
R((16, 13), (24, 14), (24, 20), (22, 24), (24, 28), (24, 38), (12, 38), (12, 36), (2, 36), (2, 28), (3, 21), (13, 20), (16, 16)); R((3, 36), (23, 36), (23, 50), (24, 54), (19, 54), (17, 52), (8, 52), (4, 50), (3, 46), (2, 40))
# ---- the island between the race and the river
R((28, -1), (33, -1), (33, 40), (24, 40), (24, 26), (32, 26), (32, 18), (23, 18), (23, 15), (28, 14)); R((22, 38), (32, 38), (32, 47), (22, 47))
# ---- the east bank
R((37, 6), (47, 6), (52, 14), (60, 14), (60, 38), (35, 38), (35, 30), (38, 22))
d.area('#', (41, 24), (45, 23), (45, 27), (41, 27)); d.area('#', (2, 21), (5, 22), (5, 25), (2, 26)); d.area('.', (23, 50), (25, 50), (25, 54), (23, 54)); d.area('#', (57, 21), (60, 21), (60, 27), (57, 26)); d.area('#', (58, 28), (60, 28), (60, 33), (58, 33)); d.area('#', (53, 14), (56, 14), (55, 16), (53, 16))
# ---- the Ebb, and the harbour it makes
d.area('~', (32, -1), (38, -1), (38, 9), (39, 13), (39, 19), (38, 22), (38, 27), (37, 31), (36, 34), (36, 40), (30, 40), (30, 31), (33, 29), (33, 19), (32, 15)); d.area('~', (31, 11), (34, 11), (34, 14), (31, 14))
d.area('~', (30, 38), (60, 38), (60, 52), (54, 52), (46, 52), (38, 51), (31, 52), (27, 50), (24, 50), (24, 47), (27, 46), (29, 44), (32, 44), (32, 39))
d.area('%', (38, 42), (47, 41), (48, 47), (52, 50), (60, 50), (60, 39), (58, 39), (58, 51), (44, 50), (36, 48), (35, 44), on='~')
# ---- the race: off the river above the lock, round the back of the hall, under the market, through the boat pool and out by the south bridge
d.run('~', 3, (33, 12.5), (25.5, 12.5), (25.5, 17), (23.5, 19.5)); d.run('~', 2, (23, 18), (23, 32)); d.run('~', 3, (22.5, 31), (20.5, 36), (20.5, 46), (22, 48.5), (27, 48.5))
d.area('~', (22, 43), (22, 48), (18, 49), (14, 48), (13, 46), (15, 44))
# ---- the creek behind the nets, that comes in from the holms
d.area('~', (60, 17), (55, 17), (53, 18), (50, 18), (50, 20), (54, 21), (60, 21))
# ---- the stones: the market, the hall's front, the fish quay
d.area('_', (4, 28), (8, 27), (24, 27), (24, 31), (18, 32), (18, 31), (4, 31)); d.area('_', (25, 27), (32, 27), (32, 31), (30, 32), (25, 32)); d.area('_', (38, 28), (57, 28), (58, 30), (58, 37), (55, 37), (55, 35), (41, 35), (40, 33), (38, 31))
# ---- lanes, trodden in the snow
d.run('=', 3, (29.5, -1), (29.5, 9), (29.5, 16.5), (25, 16.5), (21, 16.5), (16.5, 14.5), (16.5, 14), off='~'); d.run('=', 2, (21, 17), (21, 27)); d.run('=', 2, (5, 10.5), (10, 10), (14, 11), (16.5, 11)); d.run('=', 3, (16.5, 9), (16.5, 12))
d.run('=', 2, (7.5, 21), (7.5, 27)); d.run('=', 2, (14.5, 22), (16, 24), (16, 27)); d.run('=', 2, (24, 32), (24.5, 38)); d.run('=', 2, (17.5, 31), (17.5, 36), (13, 37), (12, 41), (8, 45), (8, 48), (12, 50), (18, 51), (21, 51)); d.run('=', 2, (18, 37), (18, 37)); d.run('=', 3, (22, 46), (22, 54)); d.run('=', 2, (4, 37), (13, 37))
d.run('=', 3, (39, 16.5), (52, 16.5)); d.run('=', 2, (46.5, 14), (46.5, 16)); d.run('=', 2, (39.5, 16), (39.5, 13), (39, 8), (43, 7.5)); d.run('=', 2, (40, 17), (40, 23), (39.5, 28)); d.run('=', 2, (52.5, 27), (52.5, 28)); d.run('=', 2, (50, 16.5), (58, 16)); d.run('=', 2, (57, 36), (60, 36))
# ---- the pool the ice-fisher has
d.area('+', (13, 31), (17, 31), (17, 33), (13, 33))
COVER = d.text()
KEY = {}
h = Sketch(60, 54, 52, rock('basalt'), "0-53| 0", COVER, KEY, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'Still water snow', 'reborn'), roads=[('street', 'slate'), ('auto', 'Packed Snow', 'pf'), ('auto', 'Frozen Pond', 'pf')], steps='basalt', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Sea deep', 'rejuvenation'))
mass(h, 0, 2, (-4, 4), (3, 4), (3, 3), (5, 3), (5, 1), (9, 1), (9, 2), (15, 2), (15, 1), (20, 1), (21, 3), (20, 8), (20, 14), (-4, 14))                       # the bank
mass(h, 0, 5, (49, -4), (64, -4), (64, 14), (57, 14), (55, 11), (53, 9), (53, 5), (50, 2))     # the hill the holms start behind
mass(h, 0, 4, (25, 58), (25, 52), (29, 51), (32, 52), (35, 50), (38, 50), (40, 51.5), (44, 52), (46, 50), (51, 50), (53, 52), (56, 52), (58, 51), (64, 51), (64, 58)); # the back of the tor
mass(h, 0, 4, (-4, 58), (-4, 50), (4, 50), (6, 52), (10, 51), (13, 53), (17, 52), (19, 53), (19, 58))
h.settle(); h.ht = sum(ND.binary_opening(np.pad(h.ht >= n, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2].astype(int) for n in range(1, 8)); h.settle()       # no spur of rock one tile thin
h.ht[0, 4:9] = 1; h.ht[1:3, 4] = 1; h.ht[1, 8] = 1; h.ht[1:4, 5:8] = 2                                 # round the back of the Reyes house, where you can stand, it goes right up to the edge
h.raws += [(1, x, 0, 27464 + (x > 4) + (x > 7)) for x in range(4, 9)] + [(2, x, 0, 505) for x in (4, 5, 8)]          # its rim there, and solid (a pine stands on two squares of it), because across an edge the game doesn't mind which way a rim faces
h.wet &= h.ht == 0; h.rocky |= h.ht > 2; h.rocky[50:] |= h.ht[50:] > 0; h.wild &= ~h.rocky
h.flight(15, 12, 3, 2, 'basalt')
h.planks(31, 16, 39, 17, 'pier'); h.planks(33, 28, 38, 30, 'pier'); h.planks(23, 15, 27, 17, 'pier'); h.planks(28, 11, 30, 13, 'pier'); h.planks(22, 27, 24, 32, 'pier'); h.planks(18, 36, 23, 37, 'pier'); h.planks(21, 46, 23, 50, 'pier')
h.planks(23, 38, 29, 39, 'pier'); h.planks(23, 40, 31, 43, 'pier'); h.planks(36, 35, 54, 38, 'pier'); h.planks(55, 38, 57, 48, 'pier'); h.planks(50, 44, 54, 48, 'pier'); h.planks(56, 16, 58, 18, 'pier')
for n, x, y in (('wb_short', 6, 8), ('wb_hut', 14, 8), ('wb_pc', 7, 20), ('wb_long2', 14, 21), ('wb_long', 28, 25), ('wb_long3', 9, 35), ('wb_smoke', 7, 43), ('wb_hut', 27, 36), ('wb_long', 42, 6), ('wb_inn', 46, 13), ('wb_long3', 52, 26)): h.house(n, x, y)
for y, t in ((34, 'fw_pal_h'), (37, 'fw_pal_h')): h.tile(t, (59, y))                          # nobody walks round the gate
for n, x, y in (
        # signs
        ('pf_signpost', 30, 1), ('pf_signpost', 22, 16), ('pf_signpost', 24, 45), ('pf_signpost', 27, 39), ('pf_signpost', 57, 34), ('pf_pcsign', 9, 21),
        # the two mills, the lock, and what the Directorate has put in the way
        ('eb_wheel1', 35, 3), ('eb_wheel1', 30, 33), ('eb_intake', 26, 37), *(('df_sluice', x, 18) for x in (33, 34, 35, 36, 37, 38)), ('hb_shed', 41, 18), ('hb_banner', 48, 14), ('fw_ban_i', 44, 13), ('fw_brazier', 49, 14),
        # the bank
        ('hb_washline', 9, 6), ('fw_wood', 9, 8), ('pf_p_net', 17, 7), ('fw_sled', 1, 11),
        # the market, the pickets' fire
        ('fw_stall_i', 12, 25), ('hb_fish', 18, 26), ('hb_barrel2', 11, 26), ('fw_brazier', 6, 25), ('fw_ban_i', 10, 24), ('pf_logbench', 4, 27), ('pf_bellpost', 32, 26), ('fw_brazier', 25, 26),
        # the anglers and the smokery
        ('fw_rack', 14, 34), ('fw_rack', 3, 38), ('fw_rack', 11, 42), ('fw_wood', 2, 42), ('fw_wood', 2, 41), ('fw_smoke_w', 9, 37), ('fw_boat_over', 4, 45), ('fw_boat_over', 9, 48), ('hb_barrel', 11, 39), ('pf_p_net', 13, 39), ('pf_p_net', 13, 42), ('hb_post1', 14, 43), ('fw_rack', 13, 50),
        # the west quay
        ('hb_barrel2', 23, 41), ('hb_cask', 24, 42), ('pf_wlamp', 31, 41), ('pf_wlamp', 25, 33), ('pf_wlamp', 38, 25), ('pf_wlamp', 19, 33), ('pf_wlamp', 40, 13), ('fw_boat_over', 25, 44), ('hb_boat2', 14, 45), ('hb_boat3', 17, 47),
        # the fish quay
        ('hb_crane', 38, 31), ('hb_tubs', 41, 31), ('hb_fishstall', 45, 31), ('hb_crates4', 50, 34), ('hb_boxes', 51, 32), ('hb_barrels', 53, 32), ('pf_sigpole', 52, 35), ('wr_tripod', 37, 34), ('pf_whalebone', 55, 31), ('pf_whalebone', 58, 31),
        # the mole and the yard on it
        ('hb_wheelhouse', 52, 43), ('fw_boat', 51, 47), ('x_boulder_basalt', 58, 39), ('x_boulder_basalt', 58, 42), ('x_boulder_basalt', 58, 45), ('pf_beacon', 47, 50), ('x_boulder_basalt', 26, 52), ('x_boulder_basalt', 9, 52),
        # nets
        ('pf_p_net', 56, 22), ('pf_p_net', 56, 25), ('hb_boat3', 51, 18), ('fw_wood', 46, 19),
        # on the water
        ('hb_boat1', 33, 9), ('hb_boat2', 39, 39), ('hb_boat1', 43, 39), ('hb_boat4', 48, 39), ('hb_boat3', 33, 42), ('fw_boat', 35, 46), ('hb_buoy2', 45, 45), ('hb_posts3', 36, 39), ('hb_posts3', 53, 39), ('hb_posts3', 30, 45)): h.put(n, x, y)
for n, x, y in (('x_pine_snow', 11, 22), ('x_pine_snow', 12, 23), ('x_pine_snow', 10, 38), ('x_pine_snow', 36, 32), ('x_pine_snow', 0, 9), ('x_pine_snow', 50, 6), ('x_tree_snow', 1, 49), ('x_pine_snow', 13, 16)): h.tree(n, x, y)
for n, *at in (('fw_reeds0', (25, 50), (27, 50), (53, 20), (58, 20), (13, 48)), ('fw_reeds1', (26, 50), (55, 20), (57, 20), (54, 15), (15, 43))):
    for x, y in at: h.put(n, x, y)
for n, *at in (('fw_hole_t', (13, 32),), ('fw_crack1', (15, 31),), ('hb_bollard0', (28, 4), (28, 9), (31, 7), (39, 38), (44, 38), (54, 41), (55, 43)), ('hb_rope', (41, 38), (25, 43), (28, 7)), ('hb_keg', (54, 34),), ('cs_wrack1', (26, 46), (28, 44)), ('cs_wrack3', (29, 52),), ('cs_wrockb0', (42, 50), (54, 50), (32, 50)), ('cs_wrockb1', (59, 41), (44, 51)), ('cv_nest', (36, 53), (39, 53), (50, 53), (51, 52)), ('fw_floe0', (40, 48), (58, 49)), ('fw_floe1', (36, 44),), ('fw_drift1', (12, 45), (48, 24)), ('fw_drift0', (3, 24),)):
    for q in at: h.tile(n, q)
# ---- who lives here
for who, x, y, does, path, face, why in (
    # the river
    ('MUDSDALE', 29, 10, 'walks', ((29, 6),), 'up', 'the tow-horse: hauling the barge on the river beside it up to the Mill Quay, and losing a step every time the tide turns'),
    ('BIBAREL', 26, 13, 'swims', ((25, 12), (26, 12)), 'left', 'it lives where the race begins and would like to stop it up'),
    ('GOLDUCK', 35, 21, 'swims', ((35, 26), (34, 23)), 'down', 'in the slack under the lock gates, where the fish wait to be let up'),
    ('STOUTLAND', 10, 10, 'sleeps', (), 'right', 'the Reyes dog, on the path, where it can hear the door'),
    # the market
    ('GLAMEOW', 15, 26, 'stands', (), 'left', "round the side of the eel stall, where the eel man can't see it"), ('MACHOKE', 10, 27, 'stands', (), 'left', 'on strike with the rest of them, arms folded'),
    ('CRABRAWLER', 6, 28, 'stands', (), 'right', "it isn't in the Guild. It just likes the shouting"),
    # the anglers, the smokery, the pool
    ('PIPLUP', 15, 33, 'stands', (), 'left', "the ice-fisher's: it is meant to be watching the line"), ('TORKOAL', 11, 41, 'sleeps', (), 'left', "the smokery's other chimney"),
    ('BUIZEL', 20, 39, 'swims', ((20, 45), (19, 45)), 'down', "racing the boy's boat down the mill-race. It lets the boat win"), ('WOOPER', 18, 43, 'stands', (), 'down', 'at the finishing line'),
    # the south bridge
    ('PSYDUCK', 25, 48, 'swims', ((28, 48), (26, 47)), 'right', 'looking for an egg'), ('PSYDUCK', 24, 52, 'stands', (), 'left', 'it has found out who has the egg, and is working up to asking'),
    # the creek
    ('SHELLDER', 58, 17, 'stands', (), 'left', 'it follows the diver home'),
    # the fish quay
    ('BEARTIC', 41, 36, 'walks', ((44, 36), (44, 37)), 'right', 'crane to scales, crane to scales'), ('PELIPPER', 48, 35, 'stands', (), 'up', 'it has its eye on the end tank'),
    ('SEEL', 46, 42, 'swims', ((44, 42), (47, 43)), 'up', 'under the scales with its mouth open'), ('SEEL', 41, 42, 'swims', ((42, 43), (40, 43)), 'up', 'the same trick, less practised'),
    # the harbour
    ('WAILMER', 40, 46, 'swims', ((44, 48), (38, 47)), 'right', "round and round the harbour. It got in on a spring tide and hasn't thought to leave"), ('WINGULL', 34, 49, 'flies', ((40, 43), (48, 46), (41, 50)), 'up', 'after whatever the boats drop'),
    ('SLOWPOKE', 56, 47, 'stands', (), 'right', 'fishing off the end of the mole with its own tail'), ('CRAMORANT', 39, 52, 'stands', (), 'up', 'the first of the cliff birds, on the back of the tor, seeing what came in')):
    h.life(who, x, y, does, path, face, why)
WAIVE = [(7, 43)]          # the smokery's door is locked and says so; you can walk up to it now
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
