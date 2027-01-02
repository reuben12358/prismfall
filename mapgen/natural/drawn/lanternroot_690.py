"""Lanternroot (690).
1. What you'd tell a friend: it's a town in the roots of one tree.  The sun hasn't touched the ground there in four hundred years, so the light is something people grow, and carry, and hang up.
2. The big thing: the Elder Tree and its roots, as high as a house, running out through the whole town and going under wherever there's a street.  Everybody lives in the crook of one.
3. Who lives here: whatever makes light or lives without it.  Morelull carry theirs in from the beds, two fireflies have the pool, an Ampharos sees people in off the Falls road; a Noibat went to sleep when it got
   dark, four hundred years ago; an Excadrill has come up off the shift and hasn't opened his eyes yet.
4. The small places: the beds, tier by tier, gold and violet; the string of lights over the tree's own door; the pool with a light on it for anybody still down there; the washing in the crook of the east root;
   the lift, with its rails to the scales and a Carbink that sat down on them; the cut root in the low field.
Heights: 0 the floor of the wood, up to 2 the roots; 1 the beds.
BUILT OF (Briar, 2027-01-02): whatever the tree dropped: black timber at the ale-house, whole logs with the lamps lit behind them at the quiet one.  The apothecaries' guild sent down a Verdance house in pieces, sawn boards, green
plaster and all, and it's the only thing here that looks as if it's expecting the sun.  ITS OWN BUILDING is the tree, which has a front door."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(76, 58, '#'); A = d.area; R = d.run
# ---- the town, cut out of the wood
A('.', (-1, 14), (6, 13), (8, 9), (17, 8), (27, 9), (32, 13), (44, 13), (50, 15), (54, 10), (64, 9), (69, 13), (70, 19), (76, 24), (76, 33), (71, 34), (74, 38), (73, 47), (69, 52), (60, 53), (56, 51), (50, 52), (44, 55), (33, 55), (31, 50), (28, 47), (25, 53), (15, 54), (7, 50), (4, 43), (5, 36), (2, 30), (-1, 29))
# ---- the water that collects under the roots
A('~', (29, 28), (35, 27), (41, 29), (42, 32), (38, 34), (31, 33), (27, 31)); A('~', (62, 33), (67, 33), (68, 36), (65, 38), (62, 37))
# ---- streets
W = lambda w, *p: R('_', w, *p, off='~')
W(4, (-2, 17), (8, 17), (22, 17.5), (28, 18)); W(3, (22.5, 17), (22.5, 24), (20, 26)); W(4, (-2, 26), (8, 26), (20, 26.5), (30, 25), (38, 24), (46, 27), (56, 28), (66, 28), (78, 29)); W(3, (38.5, 15), (38.5, 24)); W(3, (58.5, 17), (57.5, 22), (56, 28))
W(3, (45, 28), (45, 36), (41, 41), (37.5, 44), (37.5, 52)); W(2, (12, 27), (11, 32), (11, 37), (15, 40), (16, 50)); W(2, (16, 37), (24, 38), (34, 37), (44, 37)); W(2, (45, 37), (54, 38), (59, 41), (64, 45)); W(2, (38, 47), (48, 47), (55, 44), (58, 41))
COVER = d.text()
# ---- the roots.  Each one leaves the trunk by itself, gets thinner, forks, and dives where there's a street
q = Canvas(76, 58, '.'); T = lambda w, *p: q.run('r', w, *p)
T(4, (35, 12), (32.5, 14), (32, 18)); T(3, (32, 17), (30, 21), (26, 22)); T(2, (30, 14), (29, 12))                                       # west ...
T(4, (19, 21), (13, 21.5)); T(3, (14, 21), (7, 20.5), (3, 22)); T(2, (4, 22), (-2, 21)); T(2, (12, 22), (9, 23.5))                          # ... under the street from the Center, and out along the ridge
T(3, (36, 14), (35, 18), (34, 22)); T(2, (34, 21), (31, 23))
T(4, (27, 30), (23, 33.5)); T(3, (24, 33), (20.5, 35)); T(3, (24, 40), (27, 45)); T(2, (27, 44), (26, 49), (22, 53))          # south-west, between the pool and the farm
T(3, (41, 14), (42.5, 18), (44, 23)); T(2, (42.5, 19), (46, 20.5))
T(4, (49.5, 31), (51, 35)); T(2, (51, 32), (54, 31.5)); T(3, (50, 40), (47, 42.5)); T(2, (48, 42), (43, 44.5))                              # south, round the lift
T(4, (42, 12), (47, 14), (50, 17)); T(3, (50, 17), (54, 20), (55, 23)); T(2, (48, 13), (51, 12))
T(4, (62, 20), (66, 21.5)); T(3, (66, 21), (71, 22.5)); T(2, (71, 22), (77, 21)); T(2, (65, 22), (67, 24))                                  # east, over the falls road
T(3, (59, 31), (60, 34)); T(2, (60, 33), (62, 31.5))
h = Sketch(76, 58, 53, rock('brown'), "0-57| 0", COVER, dict(l='tg_gold', v='tg_violet', p='tg_pink', w='tg_lime'), wood=['tr_teal', 'nt_teal_a', 'tr_teal'], water=('auto', 'Still water', 'rejuvenation'), shade='g', roads=[('auto', 'DirtDark', 'rejuvenation')], steps='brown')
r = q.g == 'r'; h.ht = np.minimum(ND.distance_transform_cdt(np.pad(r, 1, mode='edge'), 'chessboard')[1:-1, 1:-1], 2); h.rocky |= r; h.ridges = True; h.wild &= ~r; h.wet &= ~r
P = h.put
# ---- the houses: the tree itself, the Center, the ale-house, the apothecaries' guild, and the quiet one with the painted vines.  The neighbours' trees are back in the wood
h.house('pf_g_elder', 38, 14); h.house('ap_pcred', 22, 15); h.house('sh_cot', 12, 15); h.house('mm18', 59, 16); h.house('gl_cot', 10, 35)
P('pf_g_tree6', 47, 2); P('pf_g_tree4', 26, 1); P('pf_g_tree4p', 66, 3); P('pf_g_tree2', 2, 5)
# ---- the beds: lamp-moss (gold), violet ink-caps, and balm-mushrooms (pink).  Boxes, because somebody built them
BEDS = [(18, 40, 22, 43, 'l'), (5, 37, 9, 40, 'v'), (6, 43, 12, 46, 'l'), (18, 45, 23, 48, 'v'), (8, 48, 13, 51, 'l'), (57, 47, 63, 50, 'p'), (65, 46, 70, 49, 'l'), (62, 40, 67, 42, 'v')]
for x0, y0, x1, y1, k in BEDS:
    b = h.box(x0, y0, x1, y1); h.ht[b] = np.maximum(h.ht[b], 1); h.clear(x0, y0, x1, y1); h.tile(dict(l='tg_gold', v='tg_violet', p='tg_pink')[k], *[(x, y) for x in range(x0 + 1, x1) for y in range(y0 + 1, y1)])
# ---- the light.  Everything's in the shade of the tree but what's round a lamp; every lamp's here, with how far it reaches
lit = Canvas(76, 58, '.'); LAMPS = [(26, 19, 4, 2.5, 'pf_lantern'), (4, 14, 3.5, 2.5, 'pf_lantern'), (17, 18, 4, 3, 'gl_lamp'), (36, 24, 5, 3, 'pf_lantern'), (42, 24, 4, 3, 'pf_lantern'), (24, 25, 3.5, 2.5, 'pf_lantern'), (6, 28, 4, 2.5, 'pf_lantern'),
    (56, 18, 4, 3, 'gl_lamp'), (54, 26, 4, 2.5, 'pf_lantern'), (70, 26, 4, 3, 'pf_lantern'), (29, 35, 4, 2.5, 'pf_wlamp'), (37, 35, 4, 2.5, 'pf_wlamp'), (47, 36, 3.5, 3, 'pf_lantern'), (30, 45, 4, 3, 'pf_lantern'), (42, 46, 4, 3, 'pf_lantern'),
    (57, 42, 4, 2.5, 'gl_lamp'), (14, 36, 4, 2.5, 'pf_lantern'), (14, 43, 5, 4, 'pf_lantern'), (14, 50, 3, 2.5, 'pf_lantern'), (61, 45, 5, 3, 'pf_lantern'), (63, 12, 5, 4, 'gl_lamp'), (49, 21, 3.5, 3, 'pf_lantern'), (45, 52, 4, 2.5, 'pf_lantern'), (69, 41, 4, 3, 'pf_lantern')]
for x, y, a, b, n in LAMPS:
    lit.area('o', *[(x + .5 + a * np.cos(t), y + .5 + b * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 13)]); P(n, x, y - K.STAMPS[n]['h'] + 1); P('pf_glow', x, y)
GRASS = {t for g_ in K.SH_GRASS for t in g_} | {K.P1('wf_g%02d' % i) for i in range(47)}
def under(L):
    Sketch.under(h, L); m = h.two(lit.g != 'o'); e = shapes(m)
    for y, x in np.argwhere(np.ones_like(m)):
        if int(L[0, y, x]) in GRASS: L[0, y, x] = K.P1('wf_g%02d' % e[y, x]) if m[y, x] else K.SH_GRASS[y % 2][x % 2]
h.under = under
P('wr_tally', 27, 16); P('pf_signpost', 32, 44); P('pf_signpost', 7, 22); P('pf_signpost', 68, 25)
# ---- the ale-house: what's in the barrels, and what they're full of
P('hb_barrels', 17, 12); P('hb_barrel2', 18, 14); P('hb_cask', 7, 14); P('hb_cask', 8, 14); P('nt_log', 6, 11); P('cv_fung1', 7, 11); P('pf_logbench', 26, 14)
# ---- under the tree: a string of lights over the door, and the two who sell the light
h.tile('pf_lstring0', (37, 21)); h.tile('pf_lstring1', (38, 21)); h.tile('pf_lstring2', (39, 21)); P('pf_stall2', 29, 23); P('pf_stall4', 45, 24); P('hb_boxes', 48, 24); P('pf_logbench', 40, 22)
# ---- in the crook of the east root somebody's got a line of washing out
P('hb_washline', 46, 18); P('nt_stump', 50, 21); P('cv_ladder', 52, 19)
# ---- the pool: people put a light on it for anybody who's down there
for x, y in ((31, 29), (36, 28), (38, 31), (33, 31), (65, 35)): P('pf_glow', x, y)
P('hb_boat2', 34, 30); P('nt_lily', 29, 29); P('nt_lily', 40, 30); P('nt_lily', 63, 34); P('nt_lily', 66, 33); P('nt_reed1', 28, 32); P('nt_reed1', 42, 31); P('nt_reed1', 61, 35)
# ---- the apothecaries' garden
for n, x, y in (('nt_azalea0', 63, 15), ('nt_azalea2', 65, 14), ('nt_shrub1', 67, 15), ('nt_azalea1', 55, 12), ('nt_shrub1', 53, 14), ('pf_stonebench', 64, 17), ('nt_azalea0', 12, 33), ('nt_shrub1', 6, 34), ('nt_shrub0', 13, 31)): P(n, x, y)
# ---- the freight-lift: a stage over the hole, the crane that works it, and the rails to the scales
h.planks(34, 47, 40, 51, 'pier'); h.raws += [(z_, x, y, K.P1('cv_pit0') if z_ == 0 else 0) for x in range(34, 41) for y in (52, 53) for z_ in (0, 1, 2)]; h.clear(34, 47, 40, 53); h.clear(41, 47, 44, 52)
P('hb_crane', 31, 47); P('hb_crates4', 42, 53); P('hb_barrels', 42, 51); P('hb_cask', 43, 51)
rail = lambda k, *p: h.tile('cv_rail_' + k, *p)
rail('h', *[(x, 49) for x in range(41, 53)]); rail('nw', (53, 49)); rail('v', *[(53, y) for y in range(41, 49)]); rail('se', (53, 40)); rail('h', (54, 40), (55, 40), (56, 40)); P('cv_cart', 44, 49); P('cv_cart', 45, 49); P('cv_cart', 56, 40)
P('hb_wheelhouse', 57, 36); P('hb_boxes', 55, 35); P('hb_barrel2', 60, 37)
# ---- the miners' fire
P('sh_campfire', 28, 40); P('nt_log', 27, 39); P('hb_keg', 33, 40)
# ---- the root that bleeds.  The grass has come up red where it was cut, and somebody has left their tools
h.tile('tg_red', (20, 51), (21, 51), (19, 52), (20, 52), (21, 52), (20, 53)); P('cv_tools', 19, 50)
# ---- trees that stand by themselves, and the purple ones the guild planted
for n, x, y in (('nt_tree_purp', 69, 36), ('nt_tree_purp', 72, 38), ('nt_tree_purp', 70, 43), ('tr_teal', 26, 34), ('tr_teal', 47, 51), ('nt_teal_a', 52, 33), ('tr_teal', 57, 32), ('nt_teal_a', 72, 32), ('tr_teal', 19, 30), ('nt_teal_a', 16, 29), ('tr_teal', 44, 40), ('nt_teal_a', 34, 42), ('tr_teal', 4, 33), ('tr_teal', 65, 30)): h.tree(n, x, y)
for x, y in ((21, 31), (22, 30), (43, 33), (35, 40), (36, 40), (49, 50), (62, 29), (73, 34), (6, 31), (17, 33)): h.tile('nt_fern0', (x, y))
h.tile('cv_fung0', (13, 23), (33, 17), (48, 19), (25, 35), (28, 34), (52, 36), (25, 48), (50, 45), (62, 24), (45, 22), (30, 19)); h.tile('cv_shelf', (20, 23), (47, 45), (51, 24), (26, 38), (64, 24), (10, 24))
# ------------------------------------------------ who lives here
L = h.life
L('MORELULL', 13, 41, 'walks', [(13, 38), (15, 36), (15, 32), (14, 28)], face='up', why='carries its light in from the beds when the lamps want changing'); L('MORELULL', 13, 42, 'walks', [(13, 39), (15, 37), (15, 33), (14, 29)], face='up', why='follows the first'); L('MORELULL', 14, 38, 'grazes', why='has gone out, and is a bit embarrassed')
L('PARASECT', 14, 46, 'stands', face='left', why="works the beds.  The grower says he only holds the watering-can"); L('PARAS', 16, 48, 'grazes', why='is learning the beds')
L('TOEDSCOOL', 24, 45, 'bolts', why="isn't a mushroom and is tired of being picked"); L('SHROOMISH', 15, 52, 'stands', face='up', why='waits to be watered with the rest')
L('ODDISH', 59, 48, 'sleeps', why='got planted out with the balm-mushrooms and nobody has had the heart'); L('ODDISH', 61, 49, 'sleeps', why='got planted out as well')
L('SKWOVET', 65, 51, 'bolts', why='is one of the strays the Breloom is there for'); L('GREEDENT', 6, 15, 'sleeps', why='lies under the tap of the ale-barrel with his mouth open')
L('VOLBEAT', 30, 27, 'flies', [(37, 33), (43, 28), (35, 26)], why='dances with her over the pool'); L('ILLUMISE', 41, 33, 'flies', [(33, 27), (28, 31), (38, 34)], why='dances with him, and leads')
L('AMPHAROS', 71, 31, 'stands', face='down', why='stands where the Falls road comes in when the mist is down'); L('MAREEP', 69, 31, 'grazes', why='is its first year on the road')
L('NOIBAT', 47, 21, 'sleeps', why='sleeps in the day.  In Lanternroot that has been four hundred years'); L('PHANTUMP', 48, 22, 'stands', face='right', why='lives in the stump, and would like it back')
L('SUDOWOODO', 25, 37, 'stands', face='down', why='is standing very still at the end of a root')
L('SPINARAK', 40, 20, 'stands', face='left', why='puts the string of lights back up whenever the wind has had it down'); L('NOCTOWL', 40, 18, 'stands', face='left', why='sits by the door and counts people in.  She has never counted anybody out')
L('ROSELIA', 66, 12, 'stands', face='down', why="is the guild's best customer and its best supplier"); L('RIBOMBEE', 66, 17, 'flies', [(60, 18), (54, 13), (64, 11)], why="does the guild's rounds")
L('INDEEDEE', 25, 17, 'stands', face='left', why='brings the lamp-moss tea out to people who look as if they need it')
L('RHYDON', 30, 49, 'stands', face='right', why='turns the winch.  He can stop it with one finger and likes to be asked')
L('GOLBAT', 37, 52, 'flies', [(41, 45), (33, 41), (45, 50)], why='comes up the shaft every evening and is surprised every evening')
L('CARBINK', 57, 40, 'stands', face='left', why='sat down on the scales for a rest.  It has been weighed, sold and brought back twice')
L('EXCADRILL', 30, 42, 'stands', face='up', why="has come up off the shift and hasn't opened his eyes yet"); L('DIGLETT', 32, 42, 'grazes', why='came up with him')
L('TANGELA', 50, 48, 'sleeps', why='is a heap of root somebody was going to clear')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
