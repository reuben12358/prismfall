"""Spinners' Rise (566), drawn by Aster; the hamlet's houses by Marl.

WHAT IT IS.  The drove road out of the wood, and it loses its sides as you climb.  At the bottom five hundred years of sheep have worn it into the chalk, and you walk in a white trench deeper
than a house with the wood leaning over you.  Then it's a lane between two field walls.  Then it's a pale line in the grass, and then there's nothing either side of you but sky.
THE BIG THING.  The hill: one long chalk down, with the road cut into its foot and its top falling away on both sides to the wood you came out of.  Every bank there are fewer trees than below
it; by the cross there's one, and above that none.
WHO LIVES HERE.  Whoever has wool.  The sheep have right of way and know it.  Drilbur dig the tailors' chalk.  Swablu nest where there's nothing to nest in.  Snom at the first snow, eating it.
WHAT THE HAMLET'S BUILT OF.  What the hill gives: straw off the stubble fields above it, and a plank barn for the shearing.  The long house is where they spin; the third one has a chimney at each
end because whoever the fell catches out sleeps there.
SMALL PLACES.  The road stone, that stands in the middle of the lane because the lane was always there.  The tailors' chalk pit.  The sheep-wash, and the mother outside it who can't find her lamb.
The last tree.  The ring on the top, with an old Gogoat asleep in the middle of it who is the only one that remembers what it was for.
3 the wood and the hamlet (the lane is cut down to 0 in it), 5 the wash, 7 the ridge and the cross, 10 the fell, 11 the ring."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(80, 120, '#'); R = lambda *p: d.area('.', *p)
# ---- the lane, down in the chalk
R((36, 121), (36, 114), (38, 111), (38, 108), (43, 104), (47, 101), (47, 96), (41, 95), (37, 94), (37, 90), (44, 90), (50, 94), (53, 98), (53, 104), (50, 107), (45, 109), (44, 113), (45, 117), (45, 121))
R((50, 109), (54, 109), (56, 113), (54, 117), (50, 117))
# ---- the hamlet, and the pit west of it
R((36, 82), (45, 81), (64, 81), (66, 84), (76, 83), (78, 89), (75, 95), (66, 97), (59, 95), (55, 91), (50, 92), (45, 90), (36, 91))
R((12, 86), (20, 83), (30, 84), (37, 85), (37, 91), (30, 93), (27, 97), (19, 97), (13, 94)); d.area(':', (14, 88), (18, 87), (29, 87), (30, 90), (27, 92), (26, 95), (19, 96), (15, 93), on='.')
# ---- behind the wall
R((35, 72), (64, 72), (64, 80), (44, 80), (44, 76), (35, 76))
# ---- the wash and its fields
R((11, 55), (24, 55), (30, 51), (40, 48), (52, 48), (60, 51), (65, 56), (66, 64), (63, 71), (44, 72), (37, 70), (30, 66), (22, 67), (16, 64), (11, 63))
# ---- the ridge
R((13, 48), (13, 41), (16, 34), (20, 30), (24, 28), (31, 27), (43, 25), (60, 24), (69, 27), (70, 33), (67, 41), (63, 47), (50, 47), (40, 47), (33, 49), (27, 50), (23, 53), (13, 53))
# ---- the fell
R((40, -1), (52, -1), (52, 1), (55, 2.5), (57, 4), (58, 8), (64, 12), (73, 15), (73, 22), (62, 23), (44, 23), (34, 23), (28, 21), (25, 16), (26, 3), (30, 1), (40, 1))
# ---- the spring, the wash, and where it goes
d.run('~', 4, (18, 44), (18, 56)); d.area('~', (15, 43), (17, 41), (21, 42), (22, 45), (20, 48), (16, 48)); d.area('~', (15, 55), (20, 55), (20, 61), (16, 61), (15, 60)); d.run('~', 3, (17.5, 60), (17, 65), (13, 69), (6, 71), (-3, 72))
# ---- the road
d.run('_', 3, (40.5, 121), (40.5, 108), (43, 106), (48, 103), (49.5, 100), (49.5, 97), (46, 94), (40.5, 92), (40.5, 90), (39.5, 87), (39.5, 84), off='~'); d.area('_', (38, 118), (38, 114), (40, 112), (42, 112), (43, 114), (43, 118))
d.run('_', 2, (40, 88), (47, 89), (53, 89), (60, 90), (71, 91.5), off='~'); d.run('_', 2, (60, 88), (60, 90), off='~'); d.run('_', 2, (39, 89), (34, 87.5), (32, 85), (25, 85), off='~:')
d.run('_', 3, (39.5, 75), (46, 76), (56, 76), (59.5, 74), (59.5, 69), (57, 65), (52, 61), (48, 56), (45.5, 52), (45.5, 44), (48, 39), (51, 35), (54, 30), (57, 26), (58.5, 24), (58.5, 19), (56, 15), (51, 10), (47, 6), (44.5, 2), (44.5, -3), off='~')
d.run('_', 2, (47, 57), (38, 58), (30, 57), (21, 58), off='~')
d.run('_', 2, (48, 35), (41, 36.5), (33, 37), (27, 39), (23, 43), off='~')                                          # the flocks' own way from the cross to the water
# ---- how high.  Letters past 9: a is ten, b the ring
hi = Canvas(80, 120, '3'); V = lambda n, *p: hi.area(n, *p)
V('2', (-2, 121), (-2, 112.4), (8, 113.6), (17, 113), (25, 110.6), (31, 111), (33, 110), (35, 108), (35, 105), (41, 102), (44, 100), (45, 97), (41, 95), (37, 94), (37, 92), (43, 92), (49, 94), (53, 97), (54, 101), (55, 104), (52, 108), (47, 111), (48, 116), (49, 121))
V('1', (-2, 121), (-2, 116), (6, 116.4), (14, 115), (21, 115.4), (27, 113.6), (33, 114), (34.6, 112), (37, 109), (37, 106), (42, 104), (46, 101), (53, 101), (53, 104), (50, 107), (45, 109), (45, 110), (46, 113), (47, 117), (47, 121))
V('0', (36, 121), (36, 114), (38, 111), (38, 110), (43, 110), (44, 113), (45, 117), (45, 121))
V('2', (14, 88), (18, 87), (29, 87), (30, 90), (27, 92), (26, 95), (19, 96), (15, 93))
V('4', (-2, 93), (6, 92), (11, 90), (13, 85), (20, 82), (28, 82), (33, 84), (35, 84), (35, 74), (41, 73), (63, 73), (64, 76), (64, 83), (70, 82), (82, 85), (82, -2), (-2, -2))
V('5', (-2, 87), (5, 87), (10, 85), (12, 82), (20, 80), (28, 79), (33, 81), (34, 81), (34, 73), (41, 72), (63, 72), (65, 74), (67, 78), (72, 79), (82, 79), (82, -2), (-2, -2))
V('6', (-2, 68), (8, 68), (11, 64), (12, 55), (24, 55), (28, 52), (36, 50), (41, 48), (50, 48), (56, 50), (62, 51), (67, 48), (71, 42), (74, 35), (78, 29), (82, 26), (82, 18), (77, 14), (71, 11.5), (68, 9.5), (69, 7.6), (75, 6.8), (82, 7.6), (82, -2), (-2, -2), (-2, 14), (5, 12.5), (11, 14.5), (14, 19), (14, 24), (11, 33), (9, 41), (4, 46), (-2, 49))
V('7', (-2, 66), (7, 66), (10, 63), (11, 54), (23, 54), (28, 50), (34, 49), (41, 47), (50, 47), (55, 48), (61, 48), (65, 46), (69, 40), (72, 33), (75, 28), (78, 24), (78, 17), (75, 13), (69, 11), (65, 9), (66, 6.5), (73, 5.4), (82, 6), (82, -2), (-2, -2), (-2, 11.5), (3, 10.4), (10, 10), (15, 13), (16.5, 17), (16, 25), (13, 34), (11, 43), (6, 48), (-2, 51))
V('8', (-2, -2), (-2, 7.6), (6, 8.4), (14, 7.4), (18.5, 9.5), (20.5, 13.5), (20, 20), (24, 26), (34, 27), (42, 25), (50, 24), (63, 24), (70, 26), (74, 24), (76, 18), (73, 14), (67, 11), (62.5, 8.5), (63, 5.6), (71, 4.2), (82, 4.7), (82, -2)); V('9', (-2, -2), (-2, 6), (5, 6.5), (13, 5.6), (20, 6.6), (22.5, 11), (23, 19), (27, 24), (35, 25), (43, 23), (62, 23), (70, 24.5), (74, 22), (74, 16), (71, 13), (66, 12), (60.5, 8), (61, 4.6), (69, 3), (82, 3.4), (82, -2))
V('a', (-2, -2), (-2, 4.6), (6, 5), (12, 4), (20, 4.6), (24, 7.5), (25, 12), (25, 18), (29, 22), (36, 23), (44, 22), (62, 22), (69, 23), (72, 21.5), (72, 16), (64, 13), (58.6, 8), (59, 3.6), (67, 1.8), (82, 2.2), (82, -2))
V('b', (30, 1), (38, 1), (43, 4), (44, 8), (42, 12), (36, 14), (30, 13), (27, 10), (27, 5)); V('a', (31, 3), (37, 3), (41, 5), (41, 9), (38, 11.5), (32, 11.5), (30, 9), (30, 5)); V('a', (34, 10), (37, 10), (37, 15), (34, 15))
# ---- what grows on it: green at the foot, bleached by the wind further up, and at the top with the frost on it
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (55, 90), (60, 92), (59, 95), (55, 92)); G('"', (64, 94), (70, 93), (76, 88), (78, 90), (74, 95), (66, 97)); G('"', (29, 88), (37, 86), (37, 88), (31, 89)); G('"', (28, 92), (36, 90), (30, 93), (27, 97)); G('"', (49, 81), (56, 81), (53, 83), (48, 84))
G('"', (35, 72), (41, 73), (39, 75), (35, 76)); G('"', (47, 77), (54, 78), (53, 80), (44, 80), (44, 78)); G('"', (61, 73), (64, 73), (64, 80), (60, 80), (62, 77))
G('"', (44, 66), (49, 67), (54, 70), (54, 72), (38, 72), (36, 69)); G('"', (22, 63), (27, 64), (32, 67), (28, 69), (22, 67)); G('m', (24, 61), (43, 60), (48, 65), (38, 69), (32, 67), (27, 64)); G('l', (54, 49), (60, 51), (66, 57), (66, 64), (62, 63), (60, 59), (55, 56)); G('l', (24, 55), (30, 51), (40, 49), (42, 49), (41, 54), (32, 55), (25, 56))
G('t', (24, 29), (34, 26), (42, 26), (40, 29), (37, 33), (29, 35), (24, 37), (19, 38), (20, 34)); G('t', (28, 41), (34, 39), (40, 40), (43, 45), (36, 48), (28, 49), (25, 46)); G('t', (58, 29), (64, 26), (69, 28), (69, 34), (66, 41), (62, 46), (54, 46), (58, 40), (62, 35)); G('g', (13, 46), (14, 36), (17, 34), (17, 38), (15, 42)); G('g', (47, 44), (53, 42), (55, 45), (50, 47)); G('g', (45, 25), (54, 24), (51, 27), (46, 28))
G('t', (50, 17), (53, 17), (56, 20), (55, 22), (42, 22), (45, 19)); G('f', (61, 14), (66, 14), (72, 17), (68, 19), (61, 19)); G('f', (26, 14), (32, 15), (43, 19), (43, 22), (32, 22), (26, 18)); G('f', (53, 3), (56.5, 4), (57, 8), (61, 13), (56, 11), (53, 6)); G('f', (31, 3), (38, 3), (41, 5), (37, 6), (32, 8), (30, 8))
# ---- the dew pond, that the shepherds dug because chalk won't hold water, frozen over
d.area('=', (45, 12), (48, 12), (50, 14), (50, 16), (48, 18), (45, 18), (43, 16), (43, 14), on='.t')
G('m', (42, 28), (49, 28), (52, 31), (49, 34), (44, 35), (41, 32))
d.area('#', (42, 119), (45, 119), (45, 122), (42, 122))                      # one of the town's trees stands on the edge here, and this is the top of it
COVER = d.text()
KEY = dict(m=['gr_worn00', 'gr_worn01', 'gr_worn10', 'gr_worn11'], l='tg_lime', t='tg_straw', g='tg_gold', f='tg_ash')
h = Sketch(80, 120, 53, rock('chalk'), "0-119| 3", COVER, KEY, wood=['tr_oak2'], roads=[('auto', 'Dirt', 'rejuvenation'), ('patch', 'wf_s')], steps='chalk')
h.ht = np.vectorize(lambda c: int(c, 16))(hi.g); h.settle(); h.ridges = True
h.flight(39, 109, 3, 1, 'chalk'); h.flight(48, 100, 3, 1, 'chalk'); h.flight(39, 91, 3, 1, 'chalk'); h.flight(24, 86, 2, 1, 'chalk'); h.flight(58, 71, 3, 2, 'chalk'); h.flight(44, 46, 3, 2, 'chalk'); h.flight(57, 21, 3, 3, 'chalk')
for y, x0, x1 in ((79, 67, 80), (80, 67, 80), (81, 72, 80), (82, 72, 80), (83, 72, 80), (80, 14, 34), (81, 14, 34), (82, 14, 34), (83, 14, 34), (48, 56, 66), (49, 56, 66), (50, 56, 66)): h.noplant[y, x0:x1] = True      # nothing planted right under these banks: you should see them
h.keep(566, (35, 76, 43, 83), (44, 80, 63, 80))
# ---- the lane's own walls, from the bank's edge to the next bank, with a gate each side.  Corner to corner, as I read it off the picture
WALLS = [((56, 70), (56, 69), (54, 69), (54, 67), (52, 67), (52, 65), (50, 65), (50, 63), (48, 63), (48, 61), (46, 61), (46, 60)), ((40, 55), (43, 55), (43, 49)),
         ((62, 70), (62, 64), (60, 64), (60, 62), (58, 62), (58, 60), (55, 60)), ((53, 56), (53, 54), (51, 54), (51, 49)), ((21, 61), (24, 61)), ((21, 55), (27, 55))]
for w in WALLS:
    for (x0, y0), (x1, y1) in zip(w, w[1:]):
        if y0 == y1:
            for x in range(min(x0, x1), max(x0, x1) + 1): h.tile('nr_wall_w' if x == min(x0, x1) else 'nr_wall_e' if x == max(x0, x1) else 'nr_wall_m', (x, y0))
        else:
            for y in range(min(y0, y1), max(y0, y1) + 1):
                if not any(b == (x0, y) for b in w[1:-1]): h.tile('nr_wall_v', (x0, y))
# ---- the hamlet
h.house('hg61', 71, 90); h.house('hg63', 60, 86); h.house('gl_flat1', 50, 87)
for x in range(15, 20): h.tile('pf_stepstone%d' % (x % 2), (x, 59))
# ---- the lane: the stone it goes round, the last of the wood's silk over it
for n, x, y in (('pf_roadstone', 40, 115), ('pf_signpost', 42, 111), ('pf_p_web', 34, 116), ('pf_p_web1', 46, 114), ('gw_cocoons', 47, 116), ('ak_fern', 36, 116), ('ck_boulder', 50, 103), ('nt_log', 47, 107),
# ---- the tailors' chalk pit
                ('ck_rock_big', 15, 88), ('ck_boulder', 19, 87), ('ck_boulder', 27, 88), ('ck_boulder', 18, 93), ('ck_boulder', 12, 91), ('cv_cart_salt', 22, 88), ('cv_cart', 21, 91), ('cv_tools', 18, 90), ('hb_boxes2', 28, 82), ('wr_supply', 34, 84), ('hb_keg', 27, 83),
# ---- the hamlet: a well, a fold, a row of beans, what's been spun hanging out to dry
                ('pf_well', 64, 87), ('fw_wood', 66, 88), ('hb_barrel2', 63, 86), ('hb_rugline', 53, 82), ('hb_washline', 65, 83), ('pf_hayrick', 73, 83), ('nt_shrub1', 67, 89), ('nt_shrub1', 74, 89), ('pf_logbench', 67, 91), ('hb_barrel2', 47, 85), ('pf_p_loom', 55, 85), ('fw_rack', 46, 86) if 0 else ('hb_keg', 53, 88),
# ---- the wash
                ('fw_brazier', 27, 59) if 0 else ('hb_rugline2', 28, 53), ('hb_rugline', 32, 53), ('pf_hayrick', 34, 61), ('pf_hayrick', 38, 62), ('pf_hayrick', 41, 64), ('pf_wagon', 36, 65), ('hb_barrel2', 22, 55), ('x_boulder_grey', 21, 53), ('ck_boulder', 11, 61),
# ---- the fair ground and the cross
                ('pf_fleececross', 50, 32), ('hb_dyeline', 44, 28), ('pf_logbench', 47, 30), ('pf_stonebench', 63, 38), ('ck_boulder', 34, 27), ('ck_boulder', 60, 27), ('ck_boulder', 52, 50), ('ck_boulder', 25, 28),
# ---- the fell: the spinner's hut on wheels, stones, and nothing else
                ('wr_supply', 55, 10), ('hb_rugline', 57, 11) if 0 else ('fw_wood', 57, 11), ('sh_campfire', 53, 14) if 0 else ('wr_firering', 57, 13), ('fw_stone', 34, 13), ('fw_stone', 37, 13), ('fw_stone', 32, 4), ('fw_stone', 39, 4), ('fw_stone', 30, 8), ('ck_boulder', 69, 17), ('ck_boulder', 27, 20)): h.put(n, x, y)
# ---- the trees that stand on their own, fewer every bank, and then the last one
for n, x, y in (('tr_oak2', 76, 91), ('tr_oak2', 61, 77), ('tr_oak', 36, 73), ('tr_oak2', 24, 62), ('tr_oak2', 26, 64), ('tr_oak2', 63, 57), ('tr_oak2', 61, 59), ('tr_oak2', 58, 50), ('tr_oak2', 68, 79), ('tr_oak2', 75, 80), ('tr_oak2', 78, 80), ('tr_oak2', 16, 81), ('tr_oak2', 23, 80), ('nt_olive', 30, 80), ('nt_olive', 12, 55), ('nt_olive', 45, 70), ('nt_olive', 28, 49), ('nt_olive', 13, 41), ('nt_olive', 66, 40), ('x_tree_dry', 57, 35)): h.tree(n, x, y)
h.rail(55, 91, 63, 94, gaps=((59, 91), (60, 91)), sides='nwe')
for t, *at in ((4939, (62, 94), (66, 93), (67, 93)), (4941, (69, 92), (73, 92), (74, 92)), (4940, (57, 90), (56, 90)), ('nt_fern0', (38, 113), (43, 110), (47, 104), (51, 101), (46, 97), (50, 95)), ('fw_drift1', (57, 6), (56, 9), (40, 9), (39, 10), (62, 20), (66, 21), (28, 20)), ('fw_drift0', (28, 1), (42, 2), (50, 0), (65, 21), (38, 10)), ('fw_drift2', (27, 5), (52, 3), (57, 8), (62, 21)),
          ('wr_frost0', (31, 17), (35, 18), (45, 8), (53, 6), (62, 16), (52, 19)), ('wr_frost1', (29, 17), (40, 17), (54, 7), (66, 18), (46, 9)), ('wr_frost2', (41, 5), (36, 16), (64, 15), (55, 6)), ('fw_gust0', (60, 16), (47, 21), (66, 30)), ('fw_gust1', (68, 20), (52, 4), (31, 35)), ('fw_gust2', (39, 16), (63, 33), (28, 43))): h.tile(t, *at)
# ---- who lives here
for who, x, y, does, path, face, why in (
    ('WOOLOO', 40, 107, 'walks', ((40, 113),), 'down', 'coming down to be sold; the front one'), ('WOOLOO', 41, 106, 'walks', ((41, 113),), 'down', 'the one that follows the front one'), ('WOOLOO', 44, 105, 'walks', ((41, 107), (41, 111)), 'down', 'the one that stops to eat'), ('HERDIER', 47, 104, 'walks', ((43, 106), (40, 108), (40, 112)), 'left', 'sees that they get there'),
    ('SKIDDO', 51, 112, 'stands', (), 'left', "looks down at you from the top of the bank, the way the boy's does"), ('SKIDDO', 52, 114, 'grazes', (), 'left', "doesn't look"),
    ('SPINARAK', 37, 118, 'stands', (), 'right', 'the last web in the wood is hers'),
    ('DRILBUR', 17, 92, 'stands', (), 'up', "digs the tailors' chalk, and keeps the flints"), ('DRILBUR', 25, 92, 'sleeps', (), 'left', "has dug enough of it"),
    ('LILLIPUP', 72, 91, 'sleeps', (), 'left', 'is in charge'),
    ('MAREEP', 57, 93, 'grazes', (), 'left', 'waiting for the shears'), ('MAREEP', 61, 93, 'stands', (), 'down', "has worked out what the shears are"),
    ('DUBWOOL', 21, 59, 'stands', (), 'left', "can hear her lamb and can't see it. It's behind the fall"), ('WOOLOO', 24, 57, 'stands', (), 'left', 'next to be washed'), ('WOOLOO', 26, 58, 'stands', (), 'left', 'next but one'),
    ('TAUROS', 58, 54, 'grazes', (), 'left', "has a field to himself, and there's a reason"),
    ('WOOLOO', 48, 34, 'sleeps', (), 'right', 'everybody stops at the cross'), ('NOCTOWL', 57, 37, 'sleeps', (), 'down', 'there is only one tree up here, and this is whose it is'),
    ('SWABLU', 45, 30, 'stands', (), 'down', "nests in anything soft, and somebody's hung it out for her"), ('ALTARIA', 65, 44, 'flies', ((69, 34), (76, 24), (68, 13), (62, 4)), 'up', 'rides the wind up the edge of the hill'),
    ('FLAAFFY', 53, 11, 'stands', (), 'right', "keeps the spinner's hands warm"), ('GOGOAT', 34, 7, 'sleeps', (), 'down', 'the only one left who remembers what the ring was for'),
    ('DEERLING', 28, 37, 'bolts', (), 'right', 'comes out of the trees for the long grass, and is gone if you so much as look'), ('DEERLING', 26, 38, 'bolts', (), 'right', 'goes when the other one goes'),
    ('SWABLU', 66, 43, 'flies', ((70, 34), (76, 26), (68, 15), (62, 6)), 'up', 'learning the wind, one wingbeat behind its mother'), ('SWABLU', 64, 45, 'flies', ((69, 36), (75, 28), (67, 16), (61, 7)), 'up', 'learning it, two wingbeats behind'),
    ('WOOLOO', 32, 64, 'sleeps', (), 'right', 'asleep in the cut hay, which was the plan all along'), ('WOOLOO', 40, 61, 'grazes', (), 'left', 'eats the stubble round the ricks'), ('WOOLOO', 43, 65, 'grazes', (), 'right', 'would sooner have the rick'),
    ('SWINUB', 44, 19, 'grazes', (), 'up', 'smells something under the ice'), ('SWINUB', 46, 20, 'stands', (), 'up', 'smells it too'),
    ('SNOM', 49, 3, 'stands', (), 'left', 'eating the first snow'), ('SNOM', 47, 1, 'sleeps', (), 'right', 'has eaten the first snow')): h.life(who, x, y, does, path, face, why)
# ---- the woods either side: dark at the foot, paler where it's high, frost on the ones furthest north
leaf = Canvas(80, 120, '#')
leaf.area('m', (-2, 26), (30, 22), (82, 16), (82, 50), (66, 52), (60, 46), (20, 50), (-2, 56)); leaf.area('n', (-2, 10), (24, 8), (24, 24), (12, 32), (-2, 34)); leaf.area('n', (62, 6), (82, 8), (82, 26), (76, 22), (66, 13)); leaf.area('s', (-2, -2), (26, -2), (24, 12), (12, 18), (-2, 20)); leaf.area('s', (60, -2), (82, -2), (82, 14), (74, 12), (62, 8))
SORTS = {'#': ['tr_oak2'] * 5, 'm': ['tr_oak2', 'tr_oak2', 'tr_oak', 'tr_oak2', 'nt_olive'], 'n': ['tr_oak2', 'x_tree_snow', 'tr_oak2', 'nt_pine_a', 'x_tree_snow'], 's': ['x_tree_snow', 'x_pine_snow', 'x_tree_snow', 'x_tree_snow', 'x_pine_snow']}
# ---- the top of it is already the Pass: the same pines, tree for tree, and the same snow under them.  Chalk ends before you get there
north = Canvas(80, 120, '.'); north.area('n', (-2, -2), (82, -2), (82, 2), (60, 3), (58, 5), (52, 5), (40, 1), (26, 5), (20, 5.6), (-2, 5.6)); north = north.g == 'n'
h.deepwood(*h.woods[:4], where=h.wild & ~north); old = len(h.items); h.deepwood(['x_pine_snow'], (2, 2), (0, 1), (0, 0), where=h.wild & north); new = set(range(old, len(h.items))); h.woods = None
for i, t in enumerate(h.items):
    if t[1] in h.lattice and i not in new: k = SORTS[leaf.g[min(max(t[5] + 1, 0), 119), min(max(t[4] + 1, 0), 79)]]; h.items[i] = (*t[:3], k[(t[4] // 3 * 2 + t[5] // 2) % 5], *t[4:])
# ---- the snow line.  Whole at the top, in tongues down the hollows and behind the banks, and then in patches, and then not at all
SN = 10395; white = Canvas(80, 120, '.'); S = lambda *p: white.area('s', *p)
S((-2, -2), (82, -2), (82, 9), (76, 8), (70, 10), (66, 8.5), (62, 6), (59, 7), (56, 5), (53, 3.6), (49, 4), (48, 6), (45, 6), (43, 7), (40, 8), (30, 8), (28, 9), (26, 14), (22, 12), (18, 14), (15, 11.5), (11, 13), (7, 11.6), (3, 14.5), (-2, 14))
S((2, 17), (7, 16), (9, 18.4), (5, 20)); S((17, 16.4), (21, 15.6), (22, 18), (18, 19)); S((73, 11), (78, 11), (79, 13.4), (75, 13))
white.area('.', (30, 4), (39, 4), (41, 6), (41, 10), (36, 13), (30, 11), (29, 8)); white.area('.', (54, 9.6), (59, 9.6), (59, 14), (54, 14))                                      # the ring keeps itself clear, and so does the hut on wheels
white = h.two(white.g == 's'); sh = shapes(white); roles_ = h.roles(); pond = h.c == '='; lane = h.c == '_'; wet = lane & (np.arange(120)[:, None] < 6); ws = shapes(wet)
for y, x in np.argwhere(white & ~pond):
    x, y = int(x), int(y); dark = h.wild[y, x]
    if lane[y, x] and y > 5: continue
    if wet[y, x]: h.raws += [(0, x, y, SN), (1, x, y, K.P1('cs_wet_%02d' % ws[y, x]))]
    elif (x, y) in roles_: h.raws.append((0, x, y, SN))
    elif sh[y, x] and dark: h.raws += [(0, x, y, K.P1('wf_g00')), (1, x, y, K.P1('wf_s%02d' % sh[y, x]))]
    elif dark: h.raws += [(0, x, y, K.P1('wf_s00')), (1, x, y, 0)]
    else: h.raws.append((0, x, y, SN))
# ---- the town's brown earth comes up as far as the first steps
low = (h.c == '_') & (np.arange(120)[:, None] > 109); ls = shapes(low); h.raws += [(1, int(x), int(y), RC.vauto('rejuvenation', 'DirtDark', 0) + int(ls[y, x])) for y, x in np.argwhere(low)]
frost = [K.P1(t) if isinstance(t, str) else t for t in themes.TINT['hedge_snow']]; leaf_brush = h.brush
def brush(L, ts):
    """the bushes between the trees have snow on them wherever the ground has"""
    leaf_brush(L, ts)
    for z in (1, 2):
        for i, t in enumerate(h.hedge): L[z][white & (L[z] == t)] = frost[i]
h.brush = brush
for n, x, y in (('fw_drift1', 46, 8), ('fw_drift0', 43, 9), ('fw_drift1', 52, 7), ('fw_drift2', 47, 11), ('fw_drift1', 26, 15), ('fw_drift1', 41, 13), ('fw_drift0', 51, 16), ('fw_drift1', 30, 18), ('fw_drift1', 60, 13), ('fw_drift2', 27, 19)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
