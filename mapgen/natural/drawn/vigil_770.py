"""Vigil (770).
What it is: a town with more dead than living, where somebody always sits up with them.  The graves are in the middle, where another town would have its market; there's a candle on every one, lit every night;
and some of the candles are Litwick, and nobody in Vigil will tell you how many.
The big thing: the climb.  One straight street from the south gate, between the graves and up two flights of steps, to the Grave Glass: a mirror as tall as a house in a frame of bone, with the road going on
inside it under a sky that isn't ours.
Who lives here: the watch.  A Lampent doing the rounds.  A Houndstone asleep on the one grave it's interested in.  A Noctowl on the chapel.  A Sableye that has got in among the mirrors and met itself.
Pelipper, waiting on the post.
The small places: the grave that's open, and the spade; the sand garden, where the Ossarians bury theirs, under bones and not under slate; the mirror-polisher's pitch outside the Archives; the Gale Post
pier, off the edge of the cliff; the bench where whoever's turn it is sits.  0 the water, 2 the south end, 4 the graves, 6 the Glass.
WHAT IT IS BUILT OF (Flint, 2027-01-02).  Two countries, and they started from opposite ends.  Antumbra came out through the Glass and built the top of the town the way they build at home: dark brick, steep slate, violet tile.  Ossaria
walked up from the canyon and built the bottom: flat roofs and ochre walls, with a good thick shade to them, where it has never once been hot.  They met in the middle, over the graves, and by then there were too many of those to
build on.  You can tell who's married whom by the one violet roof in the ochre row.
NOBODY ELSE HAS the House of Echoes, a great rose-coloured hall with the lights out and a portico like an open mouth.  It was built as the embassy.  The Elector who built it has his tomb at the head of the graves and isn't in it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 76, 58
def shape(*pts): return Canvas(W, H, '.').area('#', *pts)
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
# ---- the top: the Center's yard, the Glass's court, the House of Echoes
R((8, 9), (17, 5), (28, 6), (32, 2), (44, 2), (48, 6), (62, 6), (67, 11), (67, 20), (50, 22), (28, 22), (10, 20))
# ---- the middle, from gate to gate
R((-2, 30), (6, 30), (8, 23), (20, 21), (58, 21), (66, 24), (72, 19), (76, 24), (78, 30), (78, 39), (64, 40), (50, 41), (20, 41), (8, 40), (-2, 38))
# ---- the south end, and the ground out to the cliff
R((8, 41), (16, 38), (34, 40), (46, 38), (60, 40), (59, 50), (52, 53), (46, 54), (46, 60), (31, 60), (31, 52), (20, 52), (10, 52), (6, 47))
# ---- the water, a long way down
d.area('~', (60, 43), (68, 41), (78, 42), (78, 60), (48, 60), (50, 55), (57, 53), (61, 51), (63, 48))
# ---- streets.  One of them's straight, and that's the one you're carried up
S = lambda w, *p: d.run('_', w, *p, on='.')
S(5, (38, 60), (38, 12)); d.area('_', (32, 12), (44, 12), (46, 14), (45, 18), (43, 19), (33, 19), (31, 18), (30, 14), on='.')
S(4, (-3, 34), (8, 34), (16, 33), (24, 34), (38, 34), (50, 35), (60, 33), (69, 34), (78, 34)); S(3, (22, 15), (22, 21), (20, 25), (18, 29), (19, 34)); S(2, (12, 16), (18, 17), (26, 18), (32, 17)); S(2, (44, 17), (50, 16), (60, 16)); S(3, (56, 15), (56, 21), (54, 25), (54, 34))
S(3, (17, 46), (20, 47), (30, 47), (38, 48), (46, 47), (54, 46), (59, 46)); S(2, (12, 32), (12, 34)); S(3, (20, 34), (20, 42), (21, 47)); S(2, (61, 31), (61, 34)); S(3, (55, 34), (54, 40), (53, 46)); S(2, (69, 29), (68, 34))
g = lambda k, *p: d.area(k, *p, on='.')
# ---- the sand garden, and the gold grass that comes up wherever nobody's dug lately
g('=', (6, 42), (12, 40), (14, 42), (13, 45), (15, 49), (13, 52), (8, 50), (5, 46))
g('a', (8, 9), (11, 8), (11, 13), (9, 19)); g('a', (16, 6), (24, 5), (29, 7), (27, 9), (20, 8)); g('a', (61, 8), (67, 11), (67, 19), (63, 18), (62, 12)); g('a', (4, 30), (9, 24), (14, 22), (15, 25), (9, 28), (7, 32)); g('a', (0, 37), (6, 36), (14, 38), (8, 40), (0, 39)); g('a', (66, 24), (72, 19), (76, 24), (77, 31), (73, 31), (72, 27)); g('a', (63, 37), (76, 36), (76, 39), (64, 40))
g('a', (42, 50), (50, 50), (52, 52), (46, 54), (42, 58)); g('a', (32, 51), (35, 50), (35, 58), (31, 58)); g('a', (22, 50), (30, 49), (31, 52), (24, 52)); g('a', (30, 4), (33, 3), (33, 9), (30, 11)); g('a', (43, 3), (46, 5), (46, 10), (43, 9)); g('a', (24, 36), (34, 36), (34, 37), (26, 37)); g('a', (42, 36), (50, 37), (50, 38), (42, 37))
d.g[31:40, 74:] = np.where(d.g[31:40, 74:] == '#', '.', d.g[31:40, 74:])
COVER = d.text(); KEY = dict(a='tg_gold')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(W, H, 60, rock('brown'), "0-57| 0", COVER, KEY, wood=['x_tree_rust'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'warm'), ('patch', 'E_floorpatch_')], steps='brown', shade='n', hedge='rust', ground=G4)
h.ridges = True
edge(h, 6, (0, 17), (7, 20), (14, 19), (30, 20), (48, 19), (61, 20), (68, 18)); edge(h, 5, (0, 18), (6, 21), (14, 20), (29, 21), (48, 20), (62, 21), (69, 19))
edge(h, 4, (0, 40), (9, 39), (30, 38), (47, 38), (57, 40), (66, 39)); edge(h, 3, (0, 41), (8, 40), (29, 39), (48, 39), (57, 41), (67, 40))
land = h.c != '~'; far = ND.distance_transform_cdt(np.pad(land, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(land, np.minimum(np.maximum(h.ht, 2), far), 0); h.settle(); h.wet &= h.ht == 0
for x, y, w, n in ((21, 19, 3, 2), (36, 20, 5, 2), (55, 19, 3, 2), (19, 39, 3, 2), (36, 38, 5, 2), (53, 38, 3, 2)): h.flight(x, y, w, n, 'brown')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the Grave Glass: a frame of bone, and in it the road going on, under somebody else's night
bone = rock('bone')['rock']; dusk = themes.TINT['street_dusk'][0]
for y in range(3, 12):
    for x in range(36, 40): h.raws += [(0, x, y, K.P1('wf_n00')), (1, x, y, dusk if y > 9 or y > 6 and 37 <= x <= 38 else 0), (2, x, y, 0)]
for x, y, n in ((36, 4, 2), (38, 3, 3), (39, 5, 2), (37, 5, 3)): h.raws.append((1, x, y, K.P1('gd_sheen%d' % n)))
for y in range(3, 12): h.raws += [(2, 35, y, bone['w']), (2, 40, y, bone['e'])]
for x in range(36, 40): h.raws.append((2, x, 2, bone['n']))
h.raws += [(2, 35, 2, bone['nw']), (2, 40, 2, bone['ne'])]
P(('pf_whalebone', 34, 10), ('pf_whalebone', 41, 10), ('pf_whalebone', 32, 11), ('pf_whalebone', 43, 11), ('fw_brazier', 33, 13), ('fw_brazier', 43, 13), ('nr_col', 31, 14), ('nr_col', 45, 14), ('pf_stonebench', 33, 18), ('pf_stonebench', 42, 18))
# ---- the houses
for n, x, y in (('ap_pcred', 22, 15), ('tg13', 12, 15), ('hg68', 62, 14),                                     # the top, Antumbra's: the House of Echoes; whoever's sitting up tonight
                ('hg68', 12, 31), ('tg15', 61, 30), ('dv3', 71, 27),                                    # the middle: the sexton; the Abbey's archives; the lamp hut, off the same drawing as Cragholm's
                ('hg85', 16, 44), ('hg88', 24, 45), ('hg68', 30, 45), ('hg85', 48, 45)): h.house(n, x, y)     # the bottom, Ossaria's: the sand-garden keeper, the inn, the one who married in, the Gale Post
h.put('ap_nightrose', 52, 6)                                                                          # by its corner: the way in is the arch on its bottom row
h.put('monument', 44, 20)
for x in (33, 42): h.put('stt_tower_round', x, 50)                                                     # Ossaria's gate.  The one at the top's nobody's
DOORS = {(55, 14): (55, 14), (12, 15): (12, 15), (61, 30): (61, 30), (12, 31): (12, 31), (16, 44): (16, 44), (29, 45): (30, 45)}
h.knock = list(DOORS.values()) + [(24, 45), (71, 27), (48, 45), (62, 14)]
# ---- the graves.  A stone, and a light in front of it
red, grey, lamp = 681, 680, 'mn_dt_cand'
for x, y, t in ((26, 24, grey), (28, 24, grey), (31, 24, red), (33, 24, grey), (27, 27, red), (29, 27, grey), (31, 27, grey), (34, 27, grey), (26, 30, grey), (28, 30, grey), (32, 30, red), (34, 30, grey),
                (42, 24, grey), (49, 24, grey), (51, 24, grey), (43, 27, grey), (45, 27, grey), (48, 27, red), (50, 27, grey), (42, 30, red), (44, 30, grey), (50, 30, grey)): h.tile(t, (x, y))
h.tile(lamp, *((26, 25), (31, 25), (33, 25), (27, 28), (31, 28), (34, 28), (26, 31), (28, 31), (34, 31), (42, 25), (46, 26), (49, 25), (43, 28), (48, 28), (42, 31), (50, 31)))
P(('cv_pit1', 47, 30), ('cv_tools', 48, 31), ('cv_mud1', 46, 30)); h.tile(4941, (30, 25), (45, 28), (33, 31)); h.tile(5658, (43, 26), (29, 31))
# ---- the sand garden: bones over sand
P(('pf_whalebone', 7, 42), ('pf_whalebone', 10, 41), ('pf_whalebone', 12, 43), ('pf_whalebone', 8, 46), ('pf_whalebone', 11, 47), ('sk_pebbles', 9, 43), ('sk_pebbles', 13, 48)); h.tile(lamp, (8, 44), (11, 44), (9, 48), (12, 50)); h.tile('wr_ripple0', (9, 46), (12, 46)); h.tile('wr_ripple2', (7, 45), (10, 50))
# ---- the watch's lamps, up the street
P(*[('pf_wlamp', x, y) for x, y in ((35, 22), (41, 22), (35, 29), (41, 29), (35, 40), (41, 40), (35, 52), (41, 52), (17, 21), (52, 28), (23, 36), (58, 34), (8, 30), (72, 34), (26, 14), (46, 15))])
P(('pf_signpost', 34, 42), ('pf_signpost', 17, 15), ('pf_stonebench', 30, 33), ('pf_stonebench', 45, 33))
# ---- the mirror-polisher; the bier; the inn's yard
P(('mn_mirror', 63, 31), ('mn_mirror', 64, 32), ('mn_mirror', 65, 31), ('hb_barrel2', 57, 31), ('pf_wagon', 31, 48), ('hb_barrels', 27, 46), ('hb_boxes', 20, 44), ('pf_stonebench', 42, 44), ('pf_stall4', 42, 46), ('pf_well', 67, 28), ('pf_stonebench', 65, 29), ('nr_col', 51, 13), ('nr_col', 59, 13), ('hb_washline', 50, 42) if 0 else ('hb_keg', 53, 44), ('pf_planter1', 26, 40), ('hb_crates4', 44, 40) if 0 else ('hb_cask', 21, 42))
# ---- the Gale Post
h.planks(56, 45, 66, 47, 'pier'); P(('hb_posts2', 65, 48), ('hb_post1', 57, 48), ('hb_boxes', 55, 43), ('hb_barrel2', 51, 45), ('pf_wlamp', 63, 43)); adrift(h, 'lm_airship', 67, 43)
P(('x_boulder_earth', 69, 38), ('x_boulder_earth', 8, 21), ('x_boulder_earth', 58, 50), ('x_boulder_earth', 48, 53))
T('x_tree_rust', (28, 11), (47, 10), (26, 22), (14, 23), (69, 22), (31, 53), (46, 51), (27, 50), (3, 37), (23, 27), (66, 15), (49, 9), (66, 26), (40, 43) if 0 else (45, 42), (9, 17), (18, 11), (52, 32))
L = h.life
for x, y in ((28, 25), (29, 28), (32, 31), (44, 31), (51, 25), (50, 28)): L('LITWICK', x, y, 'stands', face='down', why='one of the candles')
L('LAMPENT', 30, 23, 'flies', [(30, 23), (30, 29), (30, 32), (46, 32), (46, 23)], why='doing the rounds: up one row and down the next')
L('HOUNDSTONE', 33, 28, 'sleeps', face='left', why="on its own person's grave, every night since"); L('MURKROW', 46, 29, 'stands', face='right', why='looking into the open one'); L('MURKROW', 46, 32, 'stands', face='up', why='looking into the open one')
L('NOCTOWL', 30, 18, 'stands', face='right', why='has the middle watch'); L('SABLEYE', 64, 34, 'stands', face='up', why='has met somebody with very good eyes'); L('SANDYGAST', 9, 50, 'stands', face='down', why='the newest mound in the sand garden, and nobody buried it')
L('MUDBRAY', 34, 48, 'stands', face='right', why='in the shafts of the bier, waiting to go up the street'); L('PELIPPER', 58, 45, 'sleeps', face='right', why='the post goes at dawn'); L('PELIPPER', 64, 46, 'stands', face='left', why='with the bag already on')
L('DRIFLOON', 69, 48, 'flies', [(69, 48), (73, 44), (71, 40)], why='following the airship about; thinks it is somebody'); L('PERSIAN', 26, 48, 'sleeps', face='left', why="the innkeeper's, in the light from the door")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
