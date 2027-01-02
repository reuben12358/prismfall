"""The Pilgrim Pass (880).
1. What it is: a road with a glacier lying across it.  People built one covered way over the ice and put a shrine to every power they could think of on either side of it, to be let across.
2. The one big thing: the glacier.  It comes down off the north, squeezes past the covered way, and splits: one arm goes on south between two shrines, the other breaks off into the head of the Leach.
3. Who lives here: at every shrine, what it's a shrine to.  Nobody put them there.  Some of them have been there longer than the shrine.
4. Small places: eighteen of them, written down where they're drawn; the bridge seven kingdoms built; and the nineteenth, that somebody started and walked away from.
Heights: 0 the Leach, 3 the pass, 6 the terrace on the west side, 9 the overlook."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 112, 66


class Iced(Sketch):
    """two rocks on one map: grey, and the glacier in blue ice"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); a, b = self.F['rock']['nw'], rock('ice')['rock']['nw']
        for y, x in np.argwhere(self.ice):
            for z in (0, 1):
                if a <= L[z, y, x] < a + 48: L[z, y, x] += b - a
        return R, fl


d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); A = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- the Leach side: in from the toll, past the two pools, to the bridge head; and the strip on the far bank that the bridge is for
R((113, 46), (107, 46), (103, 48), (96, 48), (92, 50), (86, 50), (83, 49), (82, 44), (77, 44), (76, 49), (75, 51), (75, 57), (79, 60), (84, 62), (93, 62), (101, 62), (105, 59), (108, 56), (113, 55)); R((60, 50), (66, 50), (66, 56), (65, 61), (63, 66), (60, 66))
# ---- the pass, east of the ice, and the long way round by the glass pond
R((59, 34), (67, 34), (67, 25), (71, 22), (76, 21), (80, 20), (82, 17), (82, 1), (100, 1), (100, 4), (89, 4), (88, 22), (87, 30), (86, 36), (84, 45), (77, 45), (74, 43), (69, 42), (65, 43), (59, 43)); R((91, 14), (100, 13), (104, 15), (107, 19), (109, 24), (113, 29), (113, 36), (107, 36), (102, 32), (97, 28), (92, 24))
d.area('#', (73, 27), (79, 26), (81, 28), (79, 33), (73, 33), (71, 30))
# ---- west of the ice: from the end of the covered way down to the camp, and round to the stair
R((66, 20), (66, 24), (59, 24), (58, 28), (58, 36), (56, 42), (51, 45), (50, 50), (46, 50), (45, 46), (36, 45), (33, 41), (27, 37), (26, 31), (28, 28), (33, 29), (37, 33), (43, 32), (46, 26), (49, 22), (58, 20))
# ---- the terrace: one road, and a place cut out of the wood for whoever wanted one
R((-1, 13), (6, 13), (7, 11), (13, 11), (16, 15), (18, 14), (18, 10), (27, 10), (27, 13), (32, 8), (36, 8), (36, 11), (33, 15), (33, 17), (41, 16), (41, 22), (35, 24), (34, 28), (27, 28), (25, 23), (20, 20), (-1, 20))
R((2, 19), (10, 19), (11, 23), (8, 26), (3, 25), (1, 22)); R((12, 19), (18, 19), (19, 23), (16, 25), (12, 24)); R((33, 8), (37, 4), (44, 3), (50, 4), (57, 6), (57, 13), (50, 13), (42, 12), (37, 12), (34, 11))
R((11, 2), (18, 1), (30, 1), (31, 5), (27, 9), (19, 9), (13, 8), (10, 6))
# ---- the winter ground
R((20, 57), (24, 52), (28, 50), (36, 50), (44, 49), (51, 49), (55, 52), (55, 61), (46, 61), (36, 60), (28, 62), (21, 61))
# ---- the head of the Leach, and the two pools that run down to it
d.area('~', (64, 49), (72, 49), (74, 52), (74, 57), (78, 61), (81, 67), (62, 67), (64, 61), (65, 56)); d.area('~', (85, 56), (89, 56), (91, 58), (90, 61), (86, 62), (83, 60)); d.area('~', (95, 57), (100, 56), (103, 58), (101, 61), (96, 61)); d.run('~', 3, (86, 60), (82, 61), (77, 63))
# ---- the road, which was there before the ice was and doesn't see why it should move
r = lambda w, *p: d.run('_', w, *p, on='.')
r(4, (114, 49), (106, 50), (101, 53), (94, 53), (87, 52), (80, 50)); r(4, (80, 51), (80, 44)); r(3, (80, 51), (77, 53), (74, 53)); r(3, (66, 53), (62, 55)); r(2, (92, 53), (92, 60))
r(3, (80, 44), (78, 40), (71, 39), (66, 40), (62, 38), (62, 34)); r(3, (78, 40), (82, 35), (85, 28), (85, 8), (86, 2), (99, 2)); r(2, (84, 25), (76, 24), (69, 27)); r(3, (114, 32), (105, 31), (99, 24), (95, 18), (94, 13))
r(3, (62, 23), (57, 22), (56, 27), (51, 29), (51, 34), (48, 39), (43, 40), (36, 40), (31, 35), (30, 30), (30, 24), (26, 21), (23, 18), (12, 17), (4, 16), (-3, 16)); r(3, (48, 39), (48, 51), (45, 56), (36, 57), (24, 59))
r(3, (20, 17), (20, 11)); r(3, (20, 8), (20, 5)); r(2, (28, 20), (30, 13), (36, 9), (46, 8)); r(2, (30, 22), (37, 22)); d.area('_', (4, 20), (9, 20), (10, 23), (7, 25), (3, 24), (3, 21), on='.')
# ---- what grows under the snow
G = lambda *p: d.area('"', *p, on='.')
G((106, 45), (113, 45), (113, 46), (107, 47)); G((104, 55), (113, 53), (113, 56), (105, 59)); G((86, 49), (92, 49), (93, 51), (87, 50)); G((68, 41), (74, 42), (78, 46), (74, 44)); G((71, 27), (72, 32), (73, 34), (68, 34), (68, 29)); G((80, 27), (83, 26), (82, 31), (78, 34), (77, 33))
G((82, 3), (84, 3), (84, 20), (80, 21), (82, 17)); G((87, 8), (89, 8), (89, 23), (87, 29), (87, 20)); G((100, 14), (105, 16), (108, 21), (103, 22)); G((107, 24), (110, 25), (113, 29), (113, 30), (108, 29)); G((92, 21), (96, 23), (101, 29), (100, 31), (95, 27))
G((26, 31), (28, 31), (30, 37), (34, 42), (30, 39), (26, 36)); G((33, 29), (37, 33), (43, 32), (45, 28), (47, 30), (44, 35), (36, 36), (33, 34)); G((50, 45), (51, 43), (55, 42), (52, 45)); G((36, 43), (40, 43), (40, 46), (37, 45))
G((39, 3), (50, 4), (56, 6), (50, 6), (42, 6)); G((51, 5), (57, 6), (57, 8), (53, 7)); G((38, 10), (44, 11), (50, 12), (42, 13), (37, 12)); G((26, 1), (30, 1), (31, 5), (28, 6)); G((21, 19), (25, 22), (26, 26), (22, 22)); G((33, 24), (38, 22), (41, 22), (35, 25), (34, 28)); G((-1, 18), (3, 18), (2, 21), (-1, 21))
G((44, 58), (50, 58), (49, 61), (44, 61)); G((30, 50), (35, 50), (34, 53), (31, 54)); G((40, 49), (46, 49), (45, 52), (41, 53)); G((61, 60), (65, 60), (63, 66), (60, 66))
COVER = d.text()
h = Iced(W, H, 52, rock('grey'), "0-65| 0", COVER, dict(v='tg_violet'), wood=['sp:kspA', 'sp:kspB'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf')], steps='grey', tall=8331, shade='s', hedge='snow', ground=10395, ease=False)
h.ridges = True
edge(h, 3, (0, 47), (14, 46), (32, 47), (43, 46), (52, 47), (62, 46), (74, 45), (84, 46), (93, 45), (103, 43)); edge(h, 2, (0, 49), (15, 47), (31, 48), (42, 47), (53, 48), (63, 47), (75, 46), (85, 47), (94, 46), (104, 44)); edge(h, 1, (0, 50), (16, 48), (30, 49), (41, 48), (54, 49), (64, 48), (76, 47), (86, 48), (95, 47), (105, 45))
edge(h, 6, (0, 41), (12, 38), (20, 32), (25, 27), (34, 25), (41, 23), (47, 18), (54, 16), (62, 14), (66, 18), (78, 17), (81, -1)); edge(h, 5, (0, 42), (13, 39), (21, 34), (26, 28), (35, 27), (42, 24), (48, 19), (55, 17), (61, 15), (65, 19), (79, 18), (82, -1)); edge(h, 4, (0, 44), (14, 41), (22, 36), (27, 29), (36, 29), (43, 26), (50, 20), (56, 18), (60, 16), (64, 20), (80, 19), (83, -1))
edge(h, 9, (0, 4), (5, 8), (28, 6), (32, 4), (36, 0), (54, 1), (58, -1)); edge(h, 8, (0, 6), (4, 9), (29, 7), (33, 5), (37, 1), (53, 2), (59, -1)); edge(h, 7, (0, 8), (3, 10), (30, 8), (34, 6), (38, 2), (52, 3), (60, -1))
# ---- what the ice pushed up in front of it and left, and the mountain
mass(h, 3, 2, (89, 14), (92, 14), (92, 25), (95, 30), (100, 35), (99, 39), (91, 39), (88, 35), (89, 26)); mass(h, 3, 5, (101, -3), (114, -3), (114, 22), (110, 17), (105, 12), (101, 12))
# ---- the glacier
lay = lambda n, *p: np.minimum(ND.distance_transform_cdt(np.pad(A(*p), 1, mode='edge'), 'chessboard')[1:-1, 1:-1], n)
one = lay(3, (60, -3), (82, -3), (81, 8), (78, 14), (76, 19), (72, 22), (67, 24), (66, 20), (61, 20), (60, 14), (59, 9)); two = lay(2, (63, -3), (74, -3), (74, 7), (71, 14), (68, 18), (65, 17), (63, 9)); three = lay(2, (74, -3), (81, -3), (79, 7), (76, 13), (74, 12), (74, 6))
arm = lay(3, (56, 34), (59, 34), (59, 42), (65, 42), (70, 42), (74, 45), (75, 47), (71, 49), (66, 48), (60, 50), (60, 54), (61, 57), (61, 61), (60, 63), (60, 67), (54, 67), (55, 63), (57, 60), (56, 57), (54, 54), (55, 51), (51, 48), (54, 43), (56, 38))
h.settle(); h.ice = (one > 0) | (arm > 0) | h.box(58, 44, 71, 51) & (h.ht > 0); base = np.minimum(h.ht, 3); h.ht = np.where(h.ice, base + one + two + three + arm, h.ht); h.settle()
h.rocky |= h.ice | (h.ht >= 7) & ~h.box(8, 0, 32, 9); h.wild &= ~h.rocky; h.wet &= h.ht == 0
h.keep(880, (58, 24, 66, 34), (89, 4, 99, 13))
h.flight(78, 45, 4, 3, 'grey'); h.flight(47, 46, 3, 3, 'grey'); h.flight(29, 27, 3, 3, 'grey'); h.flight(19, 8, 3, 3, 'grey')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the bridge that seven kingdoms built: a stone deck, a wall either side of it, and its feet in the water.  Two lots of masons, by the look of it: the ends are yellow stone and the middle's white, and they met
LEACH = RC.vauto('reborn', 'Still water snow', 0); SPAN = ((64, 0, 't'), (65, 1, 't'), (66, 2, 't'), (67, 3, 't'), (68, 0, 'w'), (69, 1, 'w'), (70, 2, 'w'), (71, 3, 'w'), (72, 0, 't'), (73, 1, 't'), (74, 2, 't'), (75, 3, 't'))
def st(n, c, r, x, y, under, shut=0): h.raws.extend([(0, x, y, under), (1, x, y, max(K.STAMPS[n]['layers'][z][r][c] for z in range(3))), (2, x, y, shut)])
for x in range(64, 76):
    for y in (52, 53, 54): h.raws += [(0, x, y, themes.TINT['street_warm'][0]), (1, x, y, 0), (2, x, y, 0)]
h.clear(64, 51, 75, 55)
for x, c, t in SPAN:
    st('st%s_wall_m' % t, 0, 0, x, 51, themes.TINT['street_warm'][0] if x in (64, 75) else LEACH); st('st%s_bridge_land' % t, c, 0, x, 55, themes.TINT['street_warm'][0], 505); x in (64, 75) or st('st%s_bridge_land' % t, c, 1, x, 56, LEACH)
    if c in (1, 2): x > 66 and st('st%s_tower_round' % t, c - 1, 4, x, 57, LEACH); st('st%s_tower_round' % t, c - 1, 5, x, 57 if x < 67 else 58, LEACH)          # the near one stands on the bank
# 1, the Flame.  There's been a fire here three hundred years and the snow's never lain on it.  Everybody brings a log
h.road(('patch', 'L_floorpatch_'), A((97, 47), (104, 47), (105, 50), (104, 52), (98, 52), (96, 50)))
P(('pf_beacon', 100, 48), ('fw_wood', 97, 48), ('fw_wood', 98, 47), ('fw_wood', 102, 47)); h.tile('wr_ember0', (99, 50), (103, 50)); h.tile('wr_ember1', (98, 51), (102, 51))
# 2, the Splash.  On the neck of land between two pools, with somebody's anchor
P(('pf_shrine', 91, 53), ('pf_anchor', 87, 51), ('x_boulder_ice', 83, 57), ('x_boulder_ice', 101, 60)); h.tile('pf_stepstone0', (87, 57), (97, 59)); h.tile('pf_stepstone1', (88, 59), (99, 58))
# 3, the Zap.  As far as the wire ever got
P(('pf_shrine', 82, 51), ('wr_telegraph', 84, 50), ('wr_telegraph', 87, 47), ('wr_telegraph', 94, 45), ('lm_arclamp', 81, 51))
# 4, the Meadow.  The one green place on the whole pass, and you can see it from the other side of the water
h.road(('patch', 'wf_g'), A((61, 50), (64, 50), (64, 55), (65, 57), (64, 60), (61, 60), (60, 57), (60, 53)))
P(('pf_shrine', 61, 51)); T('nt_lime2', (61, 57)); h.tile(4939, (60, 54), (63, 57)); h.tile(4941, (63, 51), (62, 58)); h.tile(5639, (60, 52), (63, 55))
# 5, the Icicle.  Under the foot of the ice, and every year a little further under
P(('pf_shrine', 52, 56), ('cr_clear_t', 54, 55), ('cr_clear_t', 51, 54), ('cr_clear_e', 50, 55), ('cr_clear_e', 53, 54), ('cr_clear_e', 54, 60), ('x_boulder_ice', 52, 52))
# 6, the Fist.  Somebody lifted those
P(('pf_shrine', 37, 52), ('x_boulder_grey', 35, 52), ('x_boulder_grey', 39, 52), ('x_boulder_grey', 36, 50), ('x_boulder_grey', 38, 50), ('x_boulder_grey', 37, 49), ('mn_dummy', 33, 55), ('mn_dummy', 32, 53))
# 7, the Toxic.  What turns rot into flowers
h.road(('auto', 'KristilineDirt', 'rejuvenation'), A((70, 34), (77, 34), (79, 36), (77, 38), (71, 38), (69, 36)))
P(('pf_shrine', 74, 34), ('lm_steam0', 71, 34), ('lm_steam1', 77, 34)); h.tile('tg_violet', (70, 35), (70, 36), (71, 37), (77, 37), (78, 36), (78, 35), (72, 34), (73, 34))
# 8, the Earth.  Dug down to where there's no snow, and what they dug up
h.road(('patch', 'E_floorpatch_'), A((60, 36), (68, 36), (69, 38), (67, 41), (61, 41), (59, 38)))
P(('pf_shrine', 64, 36), ('fw_skull', 67, 36), ('cv_tools', 63, 37)); h.tile('mn_soil', (61, 37), (62, 36)); h.tile('cv_hole', (61, 36))
# 9, the Sky.  A pole for every wind; the ribbons are the pedlar's
P(('pf_shrine', 54, 34), ('fw_ban_e', 52, 34), ('fw_ban_i', 56, 34), ('wr_ban_bone', 53, 31), ('wr_ban_ash', 56, 30))
# 10, the Mind.  Whatever's on the one side is on the other
P(('pf_shrine', 40, 36), ('fw_stone', 38, 37), ('fw_stone', 43, 37), ('pf_lantern', 36, 36), ('pf_lantern', 45, 36), ('x_boulder_ice', 38, 34), ('x_boulder_ice', 42, 34)); T('x_pine_glass', (36, 34), (44, 34))
# 11, the Insect.  They keep mending it
T('sp:kspA', (49, 23), (54, 21)); P(('pf_shrine', 52, 23), ('gw_drape0', 51, 21), ('gw_drape1', 53, 20), ('gw_cocoons', 55, 23), ('gw_cocoons', 50, 25))
# 12, the Stone.  One each, on the way past
h.road(('patch', 'S_floorpatch_'), A((67, 24), (72, 24), (73, 26), (71, 28), (67, 28)))
P(('pf_shrine', 68, 23), ('pf_roadstone', 71, 24), ('fw_stone', 73, 26), ('pf_roadstone', 67, 28), ('x_boulder_grey', 74, 22), ('x_boulder_grey', 77, 21)); h.tile('nt_rocks_s0', (70, 25), (72, 29)); h.tile('nt_rocks_s1', (67, 26), (75, 25)); h.tile('nt_rocks_s2', (71, 28), (74, 24))
# 13, the Spooky.  More lights than anybody lit
P(('pf_shrine', 36, 17), ('mn_candelabra', 35, 18), ('mn_candelabra', 38, 18), ('mn_candelabra', 34, 20), ('pf_roadstone', 39, 19), ('pf_roadstone', 40, 20)); T('x_dead_ash', (38, 16), (33, 17))
# 14, the Draco.  Inside what's left of one
P(('pf_shrine', 28, 17), ('pf_whalebone', 26, 18), ('pf_whalebone', 27, 16), ('pf_whalebone', 31, 16), ('pf_whalebone', 32, 18), ('fw_brazier', 32, 20))
# 15, the Dread.  Nobody's ever lit this one.  They say it doesn't mind
P(('pf_shrine', 22, 13)); T('x_pine_night', (22, 10), (24, 10), (25, 12), (24, 13), (26, 10), (18, 12))
# 16, the Iron.  Where soldiers leave them, if they've finished
h.road(('street', 'iron'), A((12, 19), (18, 19), (18, 23), (12, 23)))
P(('pf_shrine', 14, 18), ('wr_rack', 13, 19), ('wr_rack', 16, 19), ('fw_brazier', 12, 21))
# 17, the Pixie.  It has a bell and you have to mean it
P(('pf_bellpost', 10, 12)); T('nt_tree_pink', (7, 11), (13, 11)); h.tile('fw_tracks1', (7, 13), (8, 12), (9, 14), (8, 15), (6, 15)); h.tile('mn_petals', (10, 16), (8, 16), (14, 15), (12, 15))
# 18, the one with nothing on it
P(('pf_roadstone', 6, 19))
# and 19, that somebody started
P(('x_boulder_grey', 24, 5), ('cv_frame', 23, 4), ('cv_tools', 26, 6), ('pf_roadstone', 13, 4), ('x_boulder_grey', 11, 4)); h.tile('nt_rocks_s0', (26, 7), (12, 6)); h.tile('nt_rocks_s2', (23, 7), (14, 6))
# ---- the camp, the pedlar's wagon, the winter house, the sledge that didn't make it, and the signs
P(('sh_campfire', 50, 41), ('lm_junk1', 52, 41), ('wr_tent_r', 41, 42), ('wr_tent_b', 44, 43), ('wr_tent_bone', 37, 42), ('fw_wood', 50, 43), ('pf_wagon', 45, 32), ('hb_dyeline', 45, 30), ('hb_boxes', 48, 33),
  ('kf_aframe', 26, 51), ('fw_wood', 23, 56), ('fw_wood', 24, 55), ('hb_barrel2', 31, 55), ('fw_brazier', 33, 58), ('fw_sled', 25, 60), ('wr_tent_w', 43, 50),
  ('fw_sled', 103, 26), ('wr_supply', 105, 24), ('hb_boxes', 106, 27), ('wr_sacks', 102, 27),
  ('pf_signpost', 104, 51), ('pf_signpost', 76, 54), ('pf_signpost', 5, 13), ('pf_roadstone', 83, 11), ('pf_roadstone', 87, 18), ('pf_roadstone', 107, 28), ('pf_roadstone', 97, 16), ('x_boulder_ice', 57, 43))
P(('x_boulder_ice', 38, 4), ('pf_whalebone', 41, 9), ('pf_whalebone', 51, 10), ('pf_whalebone', 52, 9), ('x_boulder_ice', 57, 12)); h.tile('fw_drift1', (51, 11), (41, 6)); h.tile('fw_crack0', (69, 3), (66, 12), (57, 47), (66, 45)); h.tile('fw_crack1', (72, 6), (64, 9), (69, 46), (57, 60)); h.tile('fw_crack2', (68, 9), (76, 11), (62, 46), (57, 54))
h.tile('fw_tracks1', (41, 9), (43, 7), (50, 8), (52, 10), (53, 9)); h.tile('fw_floe0', (68, 50), (72, 49), (70, 59)); h.tile('fw_floe1', (66, 49), (75, 61))
# ---- who comes
L = h.life
L('NINETALES', 103, 52, 'sleeps', face='left', why="1.  Lies by the fire.  There's one in the oldest drawing of it, and nobody likes to say it's the same one"); L('VULPIX', 98, 53, face='right', why="1.  hers")
L('FEEBAS', 86, 59, 'swims', [(86, 57), (89, 57), (89, 60)], face='up', why="2.  Comes every day"); L('MILOTIC', 88, 58, face='up', does='swims', path=[(87, 60), (88, 58)], why="2.  Used to")
L('AMPHAROS', 78, 51, face='right', why="3.  Stands where the road forks, lit, for whoever's late"); L('MAREEP', 86, 53, 'grazes', face='left', why="3.  its flock")
L('LEAFEON', 64, 56, 'sleeps', face='left', why="4.  The green goes as far as wherever it's asleep")
L('AVALUGG', 50, 58, 'sleeps', face='right', why="5.  It came down with the ice.  It's in no hurry either"); L('BERGMITE', 48, 59, face='right', why="5.  thinks it's a big one")
L('HARIYAMA', 40, 55, face='left', why="6.  Slaps the big stone, a thousand a day, and it's moved a foot"); L('MAKUHITA', 35, 56, face='up', why="6.  has done eleven")
L('MUK', 72, 36, 'sleeps', face='right', why="7.  The flowers are all round the edge of it"); L('GLOOM', 76, 37, face='left', why="7.  finds nothing wrong with the smell")
L('CUBONE', 62, 38, face='right', why="8.  Digs here.  Hasn't found her"); L('MAROWAK', 68, 37, face='left', why="8.  watches it dig")
L('SWELLOW', 52, 37, face='up', why="9.  Too early in the year for it to be here"); L('TAILLOW', 51, 36, face='up', why="9.  came with the other one")
L('SOLROCK', 38, 39, face='right', why="10.  Always on the left"); L('LUNATONE', 43, 39, face='left', why="10.  Always on the right.  Except that the pedlar swears it was the other way round yesterday")
L('LEAVANNY', 51, 26, face='up', why="11.  Mends it"); L('SNOM', 55, 26, face='left', why="11.  eats it")
L('STONJOURNER', 70, 27, face='down', why="12.  One of these is not a stone"); L('ROGGENROLA', 69, 26, face='down', why="12.  Nor is this")
L('LITWICK', 35, 21, face='up', why="13.  One of the candles"); L('LITWICK', 37, 20, face='up', why="13.  one of the candles"); L('LAMPENT', 40, 18, 'flies', [(37, 16), (34, 18), (37, 21)], face='left', why="13.  Goes round the outside, and the shadows go round the inside")
L('DRUDDIGON', 31, 21, face='left', why="14.  Doesn't move.  Looks at you until you've said something true")
L('UMBREON', 20, 15, face='down', why="15.  Sits where the light stops.  After dark it walks people the last bit")
L('HONEDGE', 13, 22, face='down', why="16.  a sword somebody left"); L('PAWNIARD', 16, 22, face='up', why="16.  trying to get one of them to come loose")
L('CLEFAIRY', 7, 14, 'walks', [(8, 13), (9, 14), (8, 15), (6, 14)], face='right', why="17.  The ring in the snow is only their feet"); L('CLEFFA', 8, 14, face='down', why="17.  in the middle of the ring")
L('SNORLAX', 3, 22, 'sleeps', face='right', why="18.  This one's for anybody"); L('EEVEE', 5, 22, face='up', why="18.  so anybody comes"); L('BIDOOF', 7, 22, face='up', why="18.  and sits down"); L('DUNSPARCE', 6, 24, face='up', why="18.  and looks at it"); L('WOOLOO', 8, 24, face='up', why="18.  and then goes home")
L('STOUTLAND', 22, 5, face='down', why="19.  Waiting for the one who put down the tools")
L('PILOSWINE', 48, 7, 'grazes', face='right', why="the old one's herd"); L('SWINUB', 45, 8, 'walks', [(47, 9), (50, 9)], face='right', why="the old one's herd, at the back"); L('SWINUB', 44, 8, 'walks', [(46, 9), (49, 9)], face='right', why="behind that one")
L('INDEEDEE', 51, 40, face='down', why="brings round the tea"); L('URSARING', 23, 60, 'sleeps', face='right', why="has slept in the hospice yard every winter since before there was a hospice"); L('TEDDIURSA', 29, 58, face='up', why="hers, awake, and at the door")
L('SNEASEL', 104, 28, face='up', why="dividing up a sledge"); L('SNEASEL', 101, 28, 'bolts', face='right', why="not happy with its half")
L('CRYOGONAL', 66, 8, 'flies', [(76, 4), (72, 16), (64, 14)], face='down', why="the only thing that's ever crossed the ice up there"); L('BRAVIARY', 87, 14, face='left', why="stands where it can see both sides of the pass")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
