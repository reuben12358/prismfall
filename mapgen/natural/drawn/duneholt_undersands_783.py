"""Duneholt Undersands (783).
What it is: there's a river under the well, with bends and beaches and an old boat, and what's in it is on fire.
The big thing: the river, in one S from the red hall to the bottom corner.  Water made this.  It cut the banks steep on the outside of every bend and laid a beach on the inside of every one; then it boiled off in a night, and
the fire came up and went where the water used to go.
What made it: the river made nearly all of it, so nearly all of it's round.  The one square thing down here is the hole Meridian put through the floor with Drill Nine.  And in the hall it's all been pushed outward, by somebody
sitting up.
Who's here: everyone who lived in the river, in the one bend of it the fire didn't find: a loop that got cut off years ago, so there's still water in it, a bit.  A Whiscash that's too big for what's left.  And on the river the
new people, who think it's lovely.
The small places: the bottom of the well, with six hundred years of what's been dropped down it; the drill hole; the old bend; the sandcastle on the beach; the dry channel and the one that's waiting beside it; the old bank up
by the tunnel, from when it was a bigger river; the hall, and nobody in the hall.
0 the river and its beaches, 1 its old bank, 4 the hall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 56, 54; P1 = K.P1; C = lambda: Canvas(W, H, '.')
d = C()
# ---- the river: in from under the wall, down, round, along under the hall, wide in the deep bend, narrow where they put the bridge, and out by the corner
d.area('~', (4, 8), (9.4, 8), (10, 13), (11, 17), (13, 20), (17, 21.4), (23.6, 22), (24, 25.8), (29, 26.2), (32.6, 27), (33.6, 30), (34.4, 33), (35, 37), (34.6, 40), (35.4, 43), (38.4, 45.4), (44, 46), (50, 45.2), (56, 45.6), (56, 50.6), (50, 51), (43, 50), (37, 51),
       (33, 49), (30.4, 46), (29.6, 42), (29.6, 37), (29, 34), (27.4, 32), (24.6, 30.4), (21, 28.4), (16.6, 26), (11, 25.4), (7.6, 24), (5.4, 21), (4.2, 16))
# ---- the bend it left behind
d.area('%', (5, 42.6), (7.4, 42), (8.6, 45.6), (11, 47.4), (13.6, 46.6), (14.4, 44), (17, 44.4), (16.6, 47.6), (14, 50), (9.6, 50.4), (6.4, 48.4), (5, 46))
# ---- the beaches, on the inside of the bends, where it was slow; and round the last of the water, where it's still damp
d.area('=', (18, 27), (22, 28), (25, 30), (28, 33), (28.6, 37), (26, 37), (22, 37.6), (19, 35), (17.6, 31.6), (15, 29), (16, 28), off='~%'); d.area('=', (35, 42), (39, 41.6), (42, 43), (47, 42), (50, 43), (52, 46), (44, 47), (38, 46), off='~%'); d.area('=', (6, 41), (9, 41), (10.4, 44), (13, 44), (14, 42.6), (17, 43), (17, 50), (10, 51), (5, 49), off='~%')
# ---- where it's burnt: round the one who's asleep, and out along the cracks
d.area('_', (23, 9), (25, 9), (25, 10), (31, 10), (31, 9), (33, 9.4), (33, 11), (36, 12), (36, 13), (32, 13), (32, 14.6), (29.6, 14.6), (29, 17), (27, 17), (27, 15), (24, 14.6), (23.6, 16), (22, 16), (22, 13.4), (19, 13), (18.4, 12), (21, 11), (21, 10))
# ---- the channel they dug to it, straight
d.area('+', (35, 39), (47, 39), (47, 41), (35, 41), off='~')
h = Dyed(W, H, 61, rock('brown'), "0-53| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), pond=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_'), ('patch', 'cs_wet_'), ('patch', 'E_floorpatch_')], steps='bone', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]])
def hole(n, *polys):
    """everything's n high or more but for these holes"""
    m = np.zeros((H, W), bool)
    for p in polys: m |= C().area('#', *p)
    h.raise_(n, ~m)
# ---- what the river cut, line by line
hole(1, ((4, 9), (9, 9), (10, 12), (10, 17), (12, 20.5), (16, 21.5), (24, 22), (39, 22), (41, 21.4), (47, 21.4), (50, 22), (51.6, 23), (53, 23), (53, 30), (51, 30), (50.5, 33), (50, 37), (49, 40), (50, 43), (52, 45), (56, 45), (56, 51), (50, 51), (43, 50), (38, 51.4), (34, 50), (32, 51), (28, 51.6), (23, 51.4),
         (20.6, 49.6), (19.6, 46.6), (20, 43.6), (19, 41), (17.6, 40), (16.6, 42), (17.4, 45), (16.6, 48.4), (13, 50.8), (9, 50.6), (5.6, 48.6), (4.6, 45), (5.4, 41), (4.4, 38), (5, 34), (4, 31), (5, 27.6), (6.6, 25.4), (5, 22), (4, 17)))
hole(2, ((3, 8), (10, 8), (11, 12), (11, 16.6), (13, 20), (17, 20.4), (24, 21), (39, 21), (41, 20.4), (47, 20.2), (51, 21), (53, 22), (54, 22), (54, 31), (52, 31), (51.6, 34), (51, 38), (50.4, 40), (51, 42), (53, 44), (56, 44), (56, 52), (49, 52), (43, 51), (38, 52.2), (34, 51.2), (28, 52.4), (22, 52), (19.4, 50), (18.6, 47.6),
         (17.8, 47), (17.4, 48.6), (14, 51.6), (8, 51.6), (4.6, 49.4), (3.6, 45), (4.4, 41), (3.4, 38), (4, 34), (3, 31), (4, 27), (5.6, 25), (4, 22), (3, 17)))
hole(3, ((2, 7), (11, 7), (12, 11), (12, 16), (14, 19), (18, 19.4), (24, 20), (39, 20), (41, 19.4), (48, 19), (52, 20), (55, 21), (55, 32), (53, 32), (52.6, 35), (52, 38), (51.4, 40), (52, 41), (54, 43), (56, 43), (56, 53), (49, 53), (42, 52), (38, 53.2), (28, 53.6), (20, 53), (16, 52.6), (8, 52.6), (3.6, 50.4), (2.6, 45), (3.4, 41),
         (2.4, 38), (3, 34), (2, 31), (3, 26.6), (4.4, 24.4), (3, 22), (2, 17)))
hole(4, ((1, 6), (12, 6), (13, 10), (13, 15.4), (14.6, 18), (24, 19), (39, 19), (41, 18), (48, 17.6), (53, 19), (56, 20), (56, 33), (54, 33), (53.6, 36), (53, 38), (52.6, 40), (53.4, 41), (55, 42), (56, 42), (56, 54), (3, 54), (2.6, 51), (1.6, 45), (2.4, 41), (1.4, 38), (2, 34), (1, 31), (2, 26), (3.4, 23.6), (2, 22), (1, 17)))
# ---- the hall: round, once.  The wall's gone on the left, into the river, and it comes in at the back where somebody's leaning on it
hole(5, ((0, 5), (13, 5), (14, 9), (15, 7), (18, 5.6), (18.6, 3), (22, 3), (22.4, 5.4), (24.6, 6.4), (25.4, 8.8), (30.6, 8.8), (31.6, 6.6), (34, 5.6), (38, 6.8), (41, 9), (42.4, 11.6), (42, 14.4), (41, 18), (42, 16.6), (49, 16), (54, 18), (56, 19), (56, 54), (0, 54)))
hole(6, ((0, 4), (13, 4), (14.4, 6), (17.4, 4.6), (17.8, 2), (22.8, 2), (23.2, 4.4), (25.6, 5.4), (26.2, 7.8), (29.8, 7.8), (30.8, 5.6), (34, 4.6), (38.6, 5.8), (42, 8.4), (43.4, 11.6), (43, 15), (50, 14.6), (56, 17.6), (56, 54), (0, 54)))
hole(7, ((0, 3), (13, 3), (15, 4.4), (16.6, 3.6), (17, 1), (23.6, 1), (24, 3.4), (26.2, 4.4), (27, 6.8), (29, 6.8), (30, 4.6), (34, 3.6), (39.2, 4.8), (43, 7.6), (44.6, 11.6), (45, 14), (51, 13), (56, 16), (56, 54), (0, 54)))
# ---- the old bank, from when it was a bigger river
h.raise_(1, C().area('#', (41, 20), (41, 26), (43, 28), (48, 28.4), (49.4, 30), (53, 30.6), (55, 26), (54, 20)))
# ---- the bank on the outside of each bend, where it cut in, and runs out where the bend does.  Two of the rooms are in it
h.raise_(1, C().area('#', (6, 25), (9, 25.6), (14, 26.4), (17, 27), (20, 29), (18, 29), (15, 28), (6, 28)));
h.raise_(1, C().area('#', (28, 25), (34, 25), (38, 25.6), (38, 28), (34, 28), (32, 26.4), (28, 26.2)));
# ---- and where some of the hall's come down the front of itself
h.raise_(1, C().area('#', (37, 21), (41, 21), (41, 23), (39, 24), (37, 23))); h.raise_(2, C().area('#', (36, 20), (40, 20), (40, 22), (38, 22), (36, 21))); h.raise_(3, C().area('#', (32, 19), (35, 19), (35, 20), (32, 20)))
# ---- two lumps it went round when it was higher
h.raise_(1, C().area('#', (23, 33), (25, 32), (27, 33), (27, 36), (23, 36))); h.raise_(1, C().area('#', (27, 37), (30, 37), (30, 39), (27, 39)))
isle = C().area('#', (26, 28), (29, 27.4), (30.4, 28.6), (30, 30), (27.4, 30)); h.raise_(1, isle)
h.settle(); h.ridges = True
HALL = C().area('#', (13.4, 9), (15, 6.6), (18, 5), (18, 2.6), (22, 2.6), (23, 5), (25, 8), (31, 8), (34, 5), (38, 6), (42, 9), (43, 12), (42, 15), (40, 17), (37, 18), (25, 18), (14, 17)) & (h.ht == 4)
OLD = C().area('#', (41, 20), (41, 26), (43, 28), (48, 28.4), (49.4, 30), (53, 30.6), (55, 26), (54, 20)) & (h.ht == 1)
h.rocky |= (h.ht > 0) & ~HALL & ~OLD
h.wet &= h.ht == 0
for _, m in h.roads: m &= (h.ht == 0) | HALL
h.flight(25, 18, 5, 4, 'bone'); h.flight(45, 27, 2, 1, 'bone')
# ---- what colour it is: red round the hall, black along the bottom where the fire's been lapping at it, blue where it's cold, and the hill's the hill
fire = h.wet & ~h.green; near = ND.distance_transform_cdt(~fire, 'chessboard')
RED = C().area('#', (0, 0), (53, 0), (53, 13), (50, 16), (49, 19), (46, 22), (9, 23), (9, 9), (4, 9), (4, 20), (2, 19), (1, 21), (0, 18)) | C().area('#', (36, 21), (41, 21), (41, 25), (36, 25))
BLACK = h.rocky & (near <= 3) & (h.ht <= 1) | h.rocky & (isle | C().area('#', (22, 31), (31, 31), (31, 40), (22, 37)) | C().area('#', (5, 24), (20, 24), (21, 30), (5, 28.4))) | h.rocky & C().area('#', (27, 24.6), (39, 24.6), (39, 29), (30, 29))
COLD = h.rocky & C().area('#', (0, 41), (2, 40), (3, 38), (4, 41), (8, 40), (16, 39), (18, 40), (18.6, 46), (20, 49), (22, 54), (0, 54))
hill = h.ht >= 7; far = ND.distance_transform_cdt(hill, 'chessboard'); under = (h.ht >= 2) & C().area('#', (-1, 52), (10, 52.6), (18, 51.6), (24, 53), (34, 52), (44, 52.6), (56, 51.4), (56, 54), (-1, 54)) | (h.ht >= 3) & C().area('#', (-1, 9), (1, 14), (2, 22), (1, 30), (1.6, 38), (1, 46), (2, 54), (-1, 54)) | (h.ht >= 5) & (C().area('#', (0, 0), (14, 0), (14, 2.6), (11, 4), (6, 3), (3, 5), (2, 9), (0, 10)) | C().area('#', (45, 8), (56, 8), (56, 18.6), (52, 16.6), (49, 15.4), (46, 14)))
for y, x in np.argwhere((far > 1) | under): h.raws += [(0, int(x), int(y), P1('E_m%d%s' % (min(3, max(0, far[y, x] - 1) // 2), 'ab'[int((x * 5 + y * 3) % 7 < 2)]))), (1, int(x), int(y), 0), (2, int(x), int(y), themes.SEAL)]
h.keep(783, (28, 34, 36, 36))
h.dyed = [(RED & ~BLACK & ~COLD, 'rust'), (COLD & ~BLACK, 'slate'), (BLACK, 'basalt')]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at); R, B, S, G, E_ = rock('rust'), rock('basalt'), rock('sand'), rock('slate'), rock('brown')
cone = lambda f, *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(f['big'])]; rubble = lambda f, *at: [h.tile(f['heap'][k], (x, y)) for x, y, k in at]
# ---- the hall.  Two of the columns are up.  The others all went the same way, which is away
P(('nr_col', 17, 7), ('nr_col', 38, 7), ('nr_colfall', 34, 10), ('nr_colfall', 36, 14), ('pf_roadstone', 15, 11), ('pf_roadstone', 39, 11)); rubble(R, (18, 9, 0), (16, 14, 1), (19, 15, 0), (23, 7, 1), (32, 8, 0), (33, 15, 1), (40, 14, 0), (36, 8, 1))
T('gd_crack0', (25, 12), (30, 11), (32, 13), (22, 13)); T('gd_crack1', (29, 13), (24, 14), (31, 12), (21, 11)); T('wr_ember0', (26, 13), (31, 10)); T('wr_ember1', (28, 12), (23, 11)); P(('cv_shaft', 19, 4))
# ---- the bottom of the well: what's been dropped down it
P(('cv_shaft', 26, 46), ('pf_signpost', 24, 48)); T('hb_glint0', (25, 47), (29, 48)); T('hb_glint1', (27, 46), (23, 50), (28, 50)); T('hb_glint3', (26, 50), (30, 49)); T('hb_keg', (29, 47)); T('hb_rope', (29, 50)); T('mn_plinth', (23, 51)); h.planks(31, 47, 33, 48)
# ---- Drill Nine, and the hole
P(('hb_crane', 20, 40), ('lm_gen', 20, 46)); T('cv_pit0', (22, 44), (24, 44), (23, 45), (22, 46), (24, 46)); T('cv_pit1', (23, 44), (22, 45), (24, 45), (23, 46)); T('cv_tools', (29, 43)); rubble(E_, (21, 45, 1))
# ---- the crew's camp
P(('hb_boxes', 28, 41)); T('wr_sacks', (25, 41)); T('wr_firering', (27, 45)); T('hb_cask', (24, 41))
# ---- the beach
P(('x_boulder_basalt', 16, 29), ('cv_frame', 26, 38)); cone(S, (24, 31)); cone(E_, (15, 36), (6, 31)); rubble(E_, (17, 38, 0), (8, 32, 1)); rubble(S, (20, 30, 0), (22, 36, 1)); T('cs_shell0', (19, 29), (24, 32), (21, 34)); T('cs_shell1', (23, 30), (17, 34)); T('wr_ripple0', (20, 33), (23, 37), (38, 44)); T('wr_ripple1', (26, 32), (42, 45), (47, 45)); T('wr_ripple2', (18, 36), (49, 44))
# ---- the oldest stones of the well, where they came to rest
P(('nr_ruin', 6, 35), ('nr_col', 9, 30), ('nr_col', 13, 30)); T('nr_wall_w', (6, 38)); T('nr_wall_e', (7, 38)); T('nr_wall_v', (9, 35)); rubble(G, (8, 39, 1), (5, 39, 0), (12, 36, 1))
# ---- the old bend, and the boat somebody brought round
P(('hb_boat1', 9, 48), ('x_boulder_slate', 15, 41)); T('cv_kelp0', (8, 44), (14, 45)); T('cv_kelp1', (5, 42), (12, 45)); T('cs_shell0', (10, 45), (12, 43)); T('hb_rope', (11, 46)); rubble(G, (7, 41, 0), (13, 41, 1))
# ---- the channel: a wall each side, a gate at the river end, and the wheel for the gate
P(('df_sluice', 35, 39)); T('cv_sluice', (36, 38)); T('nr_wall_w', (37, 38), (42, 38), (36, 41), (44, 41)); T('nr_wall_m', (38, 38), (43, 38), (37, 41), (45, 41)); T('nr_wall_e', (39, 38), (44, 38), (38, 41), (46, 41)); rubble(G, (40, 38, 1), (43, 41, 0)); P(('nr_col', 48, 38), ('nr_col', 48, 41))
# ---- up on the old bank, and the tunnel
P(('pf_signpost', 47, 25), ('x_boulder_rust', 50, 22), ('x_boulder_earth', 50, 29), ('x_boulder_earth', 37, 30)); T('cs_shell0', (43, 23), (48, 23), (46, 25)); T('cs_shell1', (45, 22), (42, 26)); rubble(R, (49, 23, 1), (49, 29, 0), (42, 22, 0)); rubble(E_, (48, 32, 1), (49, 36, 0), (40, 28, 1), (38, 26, 0))
# ---------------- who's here
L = h.life
L('WHISCASH', 13, 48, 'swims', path=[(8, 47)], face='left', why="the whole town says it's this one that does the shaking.  Not this time, and nobody's going to believe it")
L('BARBOACH', 6, 46, 'swims', path=[(6, 43)], face='up', why='goes up to the end and back.  It used to take all day')
L('CORPHISH', 11, 44, 'stands', face='down', why="has brought its whole house up on to the bank, in case")
L('QUAGSIRE', 9, 42, 'stands', face='down', why='counting them.  It counts them every hour')
L('WOOPER', 15, 45, 'swims', path=[(15, 47)], face='down', why='has been told that everybody has to share, and is sharing')
L('STUNFISK', 42, 40, 'sleeps', face='down', why="lying in the bottom of the channel, for when it's a channel")
L('GOLETT', 42, 42, 'stands', face='up', why="doesn't know what the big one's waiting for.  Is waiting too")
L('MAGCARGO', 15, 23, 'flies', path=[(20, 24), (24, 27), (18, 23)], face='right', why='swimming.  Has always wanted to')
L('TORKOAL', 28, 28, 'sleeps', face='down', why="it's got an island")
L('SLUGMA', 32, 42, 'flies', path=[(32, 38), (33, 44)], face='up', why='up and down under the bridge, looking at the bottoms of people')
L('SALANDIT', 37, 32, 'stands', face='left', why='toasting its front')
L('PALOSSAND', 21, 31, 'stands', face='right', why="it's a beach.  Somebody was always going to")
L('HIPPOPOTAS', 44, 44, 'sleeps', face='left', why='in the sand up to the nose')
L('ORTHWORM', 39, 36, 'stands', face='left', why='has eaten the handrails')
L('EXCADRILL', 22, 48, 'stands', face='up', why="sits with the drill, the way you'd sit with somebody who's ill")
L('DUGTRIO', 24, 43, 'stands', face='down', why='have come to look at the hole.  Square, they notice')
L('GIMMIGHOUL', 28, 47, 'stands', face='left', why='six hundred years of wishes.  Has counted them twice')
L('NUMEL', 26, 43, 'stands', face='down', why="carries for the crew.  Can't see what everybody's fanning themselves for")
L('SANDACONDA', 46, 23, 'sleeps', face='down', why='coiled up on the old bank, on top of the shells')
L('NOIBAT', 42, 26, 'flies', path=[(36, 24), (46, 26)], face='left', why="there's a draught from the tunnel, and that means there's an outside")
L('SIGILYPH', 9, 32, 'flies', path=[(12, 34), (14, 31), (11, 29)], face='right', why="goes round the old stone.  There was a city round it once, and it's keeping the turnings")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
