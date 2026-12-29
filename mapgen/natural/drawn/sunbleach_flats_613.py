"""Sunbleach Flats (613).
What it is: everything goes white here.  The linen goes up red at one end of the flats and comes down white at the other, and so does the ground, and the grass, and in the end the people.
The big thing: a dry lake, white from shore to shore, with one brown rock standing in it and the linen going right round the south of the rock from one side of the map to the other: red on the lines in the west, let
down and pegged out flat on the salt till it's pink, moved along till it's nearly nothing, and hung again in the east to finish.  The rock is the only thing for miles that throws a shadow, and everybody who isn't working is lying in it.
Who lives here: whoever's got hands.  Two Aipom that peg out a line from both ends and meet in the middle.  A Kangaskhan with a wet sheet where the little one ought to be, and the little one on foot, complaining.
Minccino that keep the dust off.  And in the shade, a truce: a Zangoose and a Seviper, back to back.
The small places: the first tub, where the red comes out; the makers' tent, with the only coloured washing on the flats; the brass sun on the temple's doorstep; the shade; the well, that's only there at noon, and the two that
dance round it whether it's there or not; the folding, and the wagon it goes away on.  0 the lake, 1 the shore, 3 the ledge, 7 the top of the rock."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(110, 64, '.')
# ---- the shade.  It goes round the rock once a day and this is where it's got to
d.area('=', (65, 18), (67, 18), (73, 21), (78, 25), (80, 29), (77, 31), (70, 31), (65, 32), (61, 32), (64, 28), (66, 24))
# ---- the road is paved as far as the shore.  After that it's the brown everybody's feet have brought in
Q = lambda *p: d.area('+', *p)
Q((-2, 31), (17, 31), (18, 32), (30, 32), (31, 33), (34, 33), (34, 37), (30, 37), (30, 36), (29, 35), (16, 35), (15, 34), (-2, 34)); Q((53, -2), (58, -2), (58, 11), (53, 11))
R = lambda w, *p: d.run('_', w, *p, off='=+')
R(4, (55.5, 11), (52, 12.6), (45, 13.6), (40, 17), (38, 23), (38, 30), (41, 36), (48, 39), (55, 40)); R(4, (32, 37), (32.6, 40), (36, 42.4), (42, 42), (48, 39.6), (52, 39)); R(4, (55, 39), (55, 46), (53.6, 53), (55, 60), (55, 66)); R(3, (55, 40), (64, 39), (72, 37), (80, 38), (87, 43), (91, 48))
# ---- what grows, and it goes the same way as everything else: gold in the west, straw in the middle, and in the east not much of anything
G = lambda k, *p: d.area(k, *p, on='.')
G('g', (5, 20), (7, 17), (10, 20), (7, 21), (7, 26), (10, 29), (6, 30), (4, 27)); G('g', (12, 11), (19, 9), (19, 12), (15, 14), (10, 14)); G('g', (22, 27), (24, 28), (24, 31), (18, 31), (12, 29), (14, 28)); G('g', (28, 26), (35, 24), (34, 31), (29, 31)); G('g', (7, 35), (14, 35), (15, 36), (28, 36), (28, 37), (7, 37))
G('a', (34, 6), (41, 5), (47, 4), (50, 5), (48, 9), (44, 11), (40, 11), (37, 9)); G('a', (60, 4), (64, 6), (70, 9), (73, 12), (68, 11), (62, 9)); G('a', (38, 13), (41, 12), (39, 16), (36, 21), (35, 25), (34, 21), (35, 16))
G('b', (62, 11), (67, 12), (72, 14), (73, 17), (68, 15), (63, 13)); G('b', (45, 32), (50, 32), (50, 36), (45, 36), (43, 34)); G('b', (95, 22), (98, 26), (100, 32), (100, 37), (98, 36), (97, 29)); G('a', (79, 10), (86, 9), (85, 12), (82, 17), (79, 17)); G('b', (90, 11), (94, 14), (95, 18), (90, 18))
G('b', (74, 48), (78, 45), (77, 50), (79, 54), (75, 54)); G('b', (87, 55), (92, 54), (94, 57), (90, 58.6), (84, 58)); G('b', (99, 40), (102, 42), (104, 50), (102, 53), (99, 48)); G('b', (10, 41), (13, 40), (14, 45), (11, 45)); G('a', (19, 55), (26, 55), (34, 57), (34, 58), (24, 58), (17, 56)); G('b', (58, 57), (66, 58), (72, 57), (72, 59), (62, 60), (58, 60))
# ---- the water at the well.  At noon, anyway
d.area('~', (79, 49), (82, 46), (86, 45.4), (87, 48), (85, 51), (81, 52), (79, 51))
COVER = d.text()
KEY = dict(a='tg_straw', g='tg_gold', b='tg_straw')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(110, 64, 56, rock('chalk'), "0-63| 0", COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('patch', 'cs_wet_'), ('patch', 'S_floorpatch_'), ('street', 'warm')], steps='chalk', shade='e', hedge='dry', ground=DIRT)
cut = lambda n, *p: h.raise_(n, ~(Canvas(110, 64, '.').area('#', *p)))
# ---- the shore of the lake, and the low ground round it
cut(1, (48, 11), (62, 11), (68, 12), (73, 14), (76, 18), (78, 21), (95, 21), (98, 25), (100, 31), (101, 38), (104, 46), (106, 53), (105, 59), (98, 61), (88, 60), (76, 58), (66, 60), (58, 61), (57, 62), (57, 66), (53, 66), (53, 62), (48, 60), (38, 59), (27, 58), (17, 56), (12, 52), (10, 46), (8, 40), (10, 37), (34, 37), (35, 30), (35, 24), (37, 18), (40, 14), (44, 12))
cut(2, (53, -2), (53, 2), (47, 3), (41, 4), (35, 6), (28, 8), (20, 8), (13, 10), (8, 14), (5, 20), (5, 27), (3, 31), (-2, 31), (-2, 34), (3, 34), (6, 38), (7, 41), (9, 47), (11, 53), (16, 57), (26, 59.6), (38, 60.6), (47, 62), (52, 63), (52, 66), (58, 66), (58, 62), (66, 61), (76, 59.6), (88, 62), (99, 62), (106, 60), (107, 53), (105, 46), (103, 38), (102, 30), (100, 24), (96, 20), (78, 20), (77, 17), (74, 12), (70, 8), (64, 5), (58, 3), (58, -2))
cut(3, (52, -2), (52, 1), (46, 1.6), (40, 3), (34, 5), (27, 6.6), (19, 6), (11, 9), (6, 13), (3.4, 20), (3, 27), (1, 30), (-2, 30), (-2, 35), (2, 35), (4, 39), (5, 43), (7, 49), (9, 55), (15, 59), (25, 61), (37, 62), (46, 64), (46, 66), (60, 66), (60, 63), (67, 62.6), (76, 61), (87, 63.4), (100, 63.4), (107, 61), (108.4, 53), (106.6, 46), (105, 38), (104, 29), (102, 23), (98, 19), (79, 19), (78, 16), (76, 11), (72, 6), (65, 3), (59, 1.6), (59, -2))
cut(4, (51, -2), (51, 0), (45, 0), (38, 1), (33, 3), (26, 5), (18, 4), (9, 7), (4, 12), (2, 19), (1, 26), (0, 29), (-2, 29), (-2, 36), (1, 36), (2, 41), (3, 47), (5, 54), (10, 60), (18, 62), (28, 64), (28, 66), (72, 66), (77, 63), (84, 66), (110, 66), (109, 60), (110, 53), (108, 46), (107, 38), (106, 28), (104, 21), (100, 16), (94, 12), (93, 8), (86, 6), (80, 7), (78, 5), (74, 3), (66, 1), (60, 0), (60, -2))
cut(5, (36, -2), (30, 2), (24, 3), (16, 2), (7, 5), (2, 10), (-2, 17), (-2, 28), (-2, 66), (4, 66), (3, 58), (0, 50), (-2, 42), (-2, 66), (112, 66), (112, 30), (107, 20), (103, 13), (97, 8), (94, 5), (86, 3), (79, 3), (72, -2))
# ---- the rock.  It isn't the same stone as anything else here and nobody can tell you where it came from
RED = np.zeros((64, 110), bool)
def rock_(n, *p): m = Canvas(110, 64, '.').area('#', *p); RED[:] |= m; h.raise_(n, m)
rock_(1, (42, 20), (45, 16.4), (50, 15), (58, 14.4), (64, 17), (67, 21), (66, 27), (61, 31), (47, 31), (42, 28)); rock_(2, (43, 20), (46, 17.4), (51, 16), (58, 15.4), (63, 18), (66, 21), (65, 26), (60, 30), (48, 30), (43, 27))
rock_(3, (44.4, 21), (47, 19), (52, 17), (58, 16.4), (62, 19), (65, 22), (64, 25), (59, 29), (50, 29), (46, 26)); rock_(4, (49, 21), (53, 18.4), (58, 17.4), (61, 20), (64, 22), (62, 25), (58, 28), (52, 28), (49, 25))
rock_(5, (51, 22), (54, 19.6), (58, 18.6), (60, 21), (62.6, 22.6), (61, 24.6), (57, 27), (53, 27), (51, 25)); rock_(6, (53, 22), (55, 20.6), (58, 20), (59.4, 22), (61, 23), (59, 24.6), (56, 26), (53.4, 25)); rock_(7, (54.6, 22.6), (57.6, 21.4), (59, 23), (57, 24.8), (54.6, 24.6))
h.settle(); h.ridges = True; h.rocky |= (h.ht == 0) | RED
for spec, m in h.roads: m &= (h.ht == 1) if spec[0] == 'street' else (h.ht == 0)
h.flight(30, 36, 4, 1, 'chalk'); h.flight(53, 10, 5, 1, 'chalk'); h.flight(86, 18, 3, 3, 'chalk')
# ---- the wind's marks, on the high ground outside where nothing else has ever been
for y, x0, x1 in ((2, 2, 9), (3, 1, 6), (1, 18, 27), (7, 0, 3), (24, 0, 1), (45, 0, 2), (46, 0, 1), (55, 1, 4), (56, 0, 4), (61, 6, 13), (62, 4, 10), (63, 22, 26), (1, 40, 44), (2, 86, 95), (3, 90, 97), (5, 98, 105), (1, 103, 109), (8, 101, 107), (9, 104, 109), (14, 106, 109), (4, 80, 85), (16, 103, 106), (62, 80, 83), (63, 88, 97)):
    for x in range(x0, x1): h.tile('wr_ripple%d' % ((x + y) % 3), (x, y))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; F, B = rock('chalk'), rock('sand')
def line(y, *posts, cloth):
    """one washing line: a post at every x I give, and between the posts whatever's hanging, a cloth to a tile"""
    for x in posts: h.tile('dl_post', (x, y))
    for a, b in zip(posts, posts[1:]):
        for i, x in enumerate(range(a + 1, b)): h.tile(cloth[i % len(cloth)], (x, y))
def spread(what, x0, y0, x1, y1):
    """a length of linen pegged out flat"""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile(what[(x + y) % len(what)], (x, y))
RED_, PINK, PALE, WHITE = ('dl_cloth_r0', 'dl_cloth_r1'), ('salt0', 'salt1', 'salt2'), ('pf_p_silk1',), ('sn_g0',)
# ---- red: the lines in the west, up on the shore where the wind is
line(12, 21, 26, 30, 34, cloth=RED_); line(15, 11, 15, 20, 24, 28, cloth=RED_); line(18, 8, 13, 18, cloth=RED_); line(18, 23, 28, 33, cloth=RED_[::-1]); line(22, 9, 13, 17, 20, cloth=RED_[::-1]); line(22, 25, 29, 33, cloth=RED_); line(26, 9, 14, 19, cloth=RED_)
# ---- the first tub.  This is where the red comes out
P(('pf_wagon', 6, 28), ('wr_supply', 10, 28)); h.tile('pf_p_vat_r', (15, 24), (16, 24), (17, 24)); P(('hb_barrel2', 18, 23), ('hb_barrel2', 19, 23))
# ---- pink: let down, and pegged out flat on the salt
spread(PINK, 20, 40, 29, 41); spread(PINK, 20, 44, 32, 45); spread(PINK, 22, 48, 31, 49); spread(PINK, 19, 52, 30, 53); spread(PINK, 36, 46, 46, 47)
# ---- moved along, till there's nearly nothing left of it
spread(PALE, 35, 50, 47, 50); spread(PALE, 34, 53, 44, 53); spread(PALE, 37, 55, 49, 55); spread(PALE, 60, 43, 70, 43); spread(PALE, 58, 47, 66, 47); spread(PALE, 60, 51, 71, 51); spread(PALE, 59, 55, 69, 55)
# ---- white: hung again in the east to finish
h.tile('dl_post', (83, 24), (90, 24), (94, 24)); P(('pf_p_awning', 84, 24), ('pf_p_awning', 87, 24), ('pf_p_awning', 91, 24))
h.tile('dl_post', (84, 27), (91, 27), (96, 27)); P(('gw_drape0', 85, 27), ('gw_drape1', 87, 27), ('gw_drape0', 89, 27), ('gw_drape1', 92, 27), ('gw_drape0', 94, 27))
h.tile('dl_post', (82, 32), (86, 32), (90, 32), (94, 32)); P(('pf_p_awning', 83, 32), ('pf_p_awning', 87, 32), ('pf_p_awning', 91, 32))
h.tile('dl_post', (84, 35), (89, 35)); P(('gw_drape0', 85, 35), ('gw_drape1', 87, 35)); P(('gw_rack', 77, 22), ('gw_rack', 80, 22))
# ---- and folded, and gone
P(('mn_sheet_table', 92, 36), ('mn_sheet_sofa', 94, 37), ('mn_sheet_table', 92, 39), ('mn_sheet_sofa', 95, 39), ('mn_sheet_chair', 91, 41), ('wr_tent_w', 96, 40), ('pf_wagon', 86, 39))
# ---- the makers' tent, and their own washing, which is every colour there is
P(('wr_wartent', 12, 47), ('lm_washline', 15, 53), ('hb_barrel2', 18, 50), ('hb_boxes', 11, 51)); h.tile('dl_post', (14, 53), (18, 53)); h.tile('wr_firering', (15, 51))
# ---- the temple: the door in the rock, and a brass sun on the step
P(('pf_minemouth', 54, 28), ('lm_sun', 53, 32), ('pf_signpost', 52, 35), ('pf_beacon', 49, 30), ('pf_beacon', 60, 30), ('nr_col', 52, 30), ('nr_col', 58, 30), ('nr_col', 48, 32), ('nr_col', 62, 32), ('wr_ban_bone', 51, 29), ('wr_ban_bone', 59, 29)); h.raws += [(1, 55, 30, 22778), (2, 55, 30, 0)]
# ---- the shade, and what people have left in it
P(('pf_logbench', 68, 21), ('hb_barrel2', 70, 20), ('x_boulder_sandstone', 65, 29), ('x_boulder_sandstone', 67, 19))
# ---- the gate end
P(('pf_signpost', 50, 5), ('wr_ban_bone', 52, 2), ('wr_ban_bone', 58, 2), ('fw_brazier', 52, 9), ('fw_brazier', 58, 9), ('pf_signpost', 50, 58))
# ---- the well
P(('wr_well', 88, 48), ('nt_reed1', 80, 49), ('nt_reed0', 84, 46))
# ---- a wagon that stopped, once, and went white with everything else.  Whatever was pulling it didn't get far
P(('pf_wagon', 72, 46)); h.tile('wr_bones0', (70, 47), (69, 45)); h.tile('wr_bones1', (67, 45), (70, 49))
# ---- the ledge
P(('nr_ruin', 89, 9), ('nr_col', 86, 9), ('nr_col', 93, 12), ('nr_colfall', 83, 14))
# ---- trees: brown in the west, white in the east, and the same tree
for n, x, y in (('x_tree_dry', 6, 23), ('x_tree_dry', 13, 11), ('x_tree_dry', 32, 28), ('x_pine_dry', 37, 8), ('x_pine_dry', 45, 7), ('x_dead_bone', 64, 9), ('x_dead_bone', 74, 17), ('x_dead_bone', 81, 13), ('x_dead_bone', 98, 33), ('x_dead_bone', 100, 45), ('x_dead_bone', 99, 53), ('x_dead_bone', 102, 56), ('x_dead_bone', 90, 56), ('x_dead_bone', 76, 52), ('x_dead_bone', 63, 58), ('x_dead_bone', 11, 44)): h.tree(n, x, y - 1)
for x, y, k in ((40, 19, 0), (44, 12, 1), (64, 13, 0), (96, 47, 1), (77, 57, 0), (48, 57, 1), (33, 55, 0), (18, 38, 1), (101, 37, 0), (78, 42, 1)): h.tile(F['heap'][k], (x, y))
# ---------------- who lives here
L = h.life
L('AIPOM', 12, 19, 'walks', path=[(9, 19)], why='pegs out from this end')
L('AIPOM', 14, 19, 'walks', path=[(17, 19)], face='right', why='pegs out from that end.  They race')
L('KANGASKHAN', 21, 28, 'walks', path=[(21, 30), (28, 30)], face='left', why='carries the wet ones, two at a time, one in each hand and one in the pocket')
L('CASTFORM', 27, 20, 'flies', path=[(30, 20), (30, 24), (24, 24)], why="kept for the weather.  It hasn't changed in nine years and neither has the weather")
L('MINCCINO', 21, 43, 'walks', path=[(31, 43)], face='right', why='sweeps the dust off the top edge')
L('MINCCINO', 32, 47, 'walks', path=[(22, 47)], face='left', why='and off the bottom one')
L('CINCCINO', 34, 43, 'stands', face='left', why='finds the bits they missed')
L('ZANGOOSE', 69, 25, 'sleeps', face='left', why='back to back with a Seviper.  There is one shadow, and nobody fights in it')
L('SEVIPER', 71, 25, 'sleeps', face='right', why='back to back with a Zangoose.  It starts again the minute the sun goes down')
L('GUMSHOOS', 74, 28, 'stands', face='up', why='moves over a yard every quarter of an hour, with the shade, and has got it exactly')
L('SANDSLASH', 67, 28, 'sleeps', face='down', why="curled up against the rock, where it's been cool the longest")
L('SKITTY', 73, 23, 'sleeps', why="somebody's.  It came for the linen and stayed for the dark")
L('MARACTUS', 86, 53, 'stands', face='up', why='dances at noon, for rain')
L('MARACTUS', 90, 51, 'stands', face='left', why='dances back')
L('MASQUERAIN', 82, 48, 'flies', path=[(85, 47), (84, 50), (81, 51)], why='keeps low over the water.  It can see it all day')
L('MASQUERAIN', 85, 49, 'flies', path=[(82, 50), (81, 48), (84, 47)], face='left', why='sees it as well')
L('PHANTUMP', 97, 52, 'grazes', why='lives in the dead tree, and has got hold of a pillowcase')
L('PHANTUMP', 100, 57, 'grazes', face='left', why='wants a pillowcase')
L('LEAVANNY', 90, 37, 'stands', face='right', why='folds.  Won\'t let anybody help')
L('SOLROCK', 50, 24, 'flies', path=[(55, 20), (61, 21), (60, 26), (54, 27)], face='right', why='goes round the top of the rock, and never on the side the shadow is')
L('LARVESTA', 48, 35, 'sleeps', why='sleeps by the beacon, because it was told that somebody would come for it here')
L('SWABLU', 85, 23, 'flies', path=[(86, 23)], why='sits on the line with the washing.  Taken in twice this week and folded once')
L('SWABLU', 88, 23, 'flies', path=[(89, 23)], face='left', why='the same')
L('SWABLU', 92, 31, 'flies', path=[(93, 31)], why='the one that was folded')
L('MIMIKYU', 89, 30, 'stands', face='up', why='trying on something longer')
L('PURUGLY', 96, 37, 'sleeps', face='left', why='clean linen, just folded, still warm.  Where else')
L('COTTONEE', 96, 26, 'stands', face='left', why='came in on a wind, and thinks the sheets might be family')
L('COTTONEE', 98, 28, 'stands', face='left', why='hopes so')
L('MAREEP', 61, 7, 'grazes', face='left', why="the drover's.  It was yellow when it left the Sandgate")
L('MAREEP', 63, 9, 'grazes', why="the drover's.  Half way")
L('MAREEP', 68, 8, 'grazes', face='left', why="the drover's.  Been here a week")
L('PSYDUCK', 83, 53, 'stands', face='up', why="can see the water.  Has been told that there isn't any.  Its head hurts")
if not hasattr(h, 'plain'):
    h.plain = h.paint; _ch, _sa = rock('chalk')['rock']['nw'], rock('sand')['rock']['nw']
    def paint():
        """the rock is off the other sheet: the same pieces, brown"""
        o = h.plain()
        for (x, y), r in h.pieces.items():
            if r in ('n', 'ine', 'inw') and h.ht[y, x] == 1 and not h.rocky[y, x]: o[0, y, x] = o[0, 0, 0]          # the shore is brown right up to its edge
        for z in range(3): m = RED & (o[z] >= _ch) & (o[z] < _ch + 48); o[z][m] += _sa - _ch
        return o
    h.paint = paint
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
