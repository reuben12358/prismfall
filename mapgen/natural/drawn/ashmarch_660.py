"""The Ashmarch (660).

ONE SENTENCE   The wind leans everything here one way, and the legion sweeps one road dead straight across it every night.
THE BIG THING  The drifts: four ridges of ash as long as the map is deep, all lying the way the wind put them, slantwise, over whatever was there before.  The road goes through every one of them in a cut.
               Nothing else on the map is straight; and in the corner, black where the rest is grey, the Cinderhorn that it all comes out of.
WHO            The legion's sweepers and what pulls for them; Falinks, who march because there's a road; Diggersby, who dig.  Off the road, things that live on what's been buried, and things that live
               under it.
SMALL PLACES   1. the west fort, that's losing: only the tops of its towers are out, and one tent   2. the field where Sirfetch'd is still on guard, both sides' banners still up
               3. the house that digs itself out every morning   4. the east fort, that's winning: the queue, the rank, the supplies   5. the caravan that didn't clear the cut in time
               6. the older road's temple, in up to its neck   7. the Cinderhorn's mouth
0 the road and the hollows between the drifts, 1 to 3 the drifts, up to 6 the Cinderhorn.

WHAT IT IS BUILT OF   Two forts, in the same tan stone as the gate at Cindervault, and they're the same fort: round towers and a wall between.  The east one you can walk round.  The west one you can walk over."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(120, 58, '#'); A = d.area
# ---- the hollows, between one drift and the next
A('.', (8, 33), (14, 27), (19, 18), (15, 15), (12, 13), (13, 9), (19, 10), (24, 7), (34, 8), (42, 9), (42, 14), (37, 18), (33, 26), (34, 33), (28, 33))
A('.', (38, 33), (42, 25), (46, 18), (52, 13), (58, 8), (58, -1), (64, -1), (64, 7), (72, 6), (84, 9), (80, 15), (72, 18), (67, 25), (64, 33))
A('.', (72, 33), (77, 26), (84, 20), (90, 12), (95, 7), (101, 6), (101, -1), (111, -1), (110, 8), (104, 17), (101, 25), (98, 33))
A('.', (2, 39), (25, 39), (18, 47), (11, 51), (5, 50), (3, 46)); A('.', (34, 39), (60, 39), (54, 46), (50, 51), (42, 53), (36, 50), (33, 48)); A('.', (69, 39), (120, 39), (120, 42), (86, 42), (85, 50), (102, 50), (101, 54), (94, 56), (86, 55), (76, 57), (70, 55), (69, 50), (72, 45))
A('.', (-1, 33), (121, 33), (121, 40), (-1, 40))
# ---- grey wood that's still standing, out in the hollows
A('#', (17, 26), (21, 20), (23, 21), (21, 27), (17, 30)); A('#', (30, 10), (35, 9), (36, 13), (31, 15)); A('#', (49, 14), (56, 9), (57, 15), (52, 19)); A('#', (63, 20), (66, 19), (68, 22), (65, 27), (63, 26)); A('#', (38, 48), (43, 47), (44, 50), (39, 51))
# ---- the road, and the one to Emberfall that nobody sweeps
d.g[34:39, :] = '_'; d.g[0:34, 59:63] = '_'; d.run('=', 4, (92, 36), (95, 30), (99, 22), (103, 13), (105.5, 8), (105.5, 0), off='_')
d.area('.', (94, 26), (98, 26), (97, 29), (94, 29), on='='); d.area('.', (99, 18), (101, 17), (102, 20), (99, 21), on='='); d.area('.', (105, 10), (108, 9), (107, 13), (104, 13), on='=')
G = lambda k, *p: d.area(k, *p, on='.')
G('a', (13, 27), (17, 23), (18, 31), (11, 33), (9, 33)); G('a', (12, 9), (20, 8), (22, 12), (15, 15)); G('a', (35, 13), (42, 9), (43, 15), (36, 19)); G('a', (22, 24), (25, 19), (29, 20), (26, 27)); G('a', (40, 28), (44, 25), (48, 29), (45, 33), (39, 33)); G('a', (46, 18), (50, 18), (53, 20), (49, 21))
G('a', (64, 6), (73, 5), (72, 9), (64, 10)); G('a', (74, 14), (82, 11), (80, 16), (73, 18)); G('a', (77, 25), (84, 20), (86, 23), (79, 28)); G('a', (92, 12), (97, 6), (101, 6), (99, 13), (94, 17)); G('a', (108, 1), (112, 0), (110, 9), (107, 14)); G('a', (98, 26), (101, 25), (100, 33), (96, 33))
G('a', (2, 40), (8, 40), (9, 46), (5, 50), (2, 47)); G('a', (17, 40), (25, 40), (19, 47), (15, 47)); G('a', (44, 45), (55, 44), (49, 52), (43, 53)); G('a', (33, 40), (38, 40), (37, 47), (33, 48)); G('a', (69, 40), (75, 40), (73, 46), (69, 48)); G('r', (79, 41), (87, 40), (85, 49), (80, 48)); G('r', (82, 53), (92, 53), (95, 57), (78, 57)); G('r', (113, 39.5), (120, 39.5), (120, 43), (112, 42))
d.g[40:43, 71:74] = '.'; d.g[14:17, 76:80] = '.'; d.g[13:16, 64:68] = '.'                                                           # where the sweepers heap it, nothing has had time to grow
COVER = d.text(); KEY = dict(a='tg_ash', r='tg_red')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(120, 58, 61, rock('grey'), "0-57| 0", COVER, KEY, wood=['x_tree_ash', 'x_dead_ash', 'x_pine_ash', 'x_dead_ash'], water=('auto', 'Magma', 'pf'), roads=[('street', 'pale'), ('street', 'iron')], steps='grey', shade='n', hedge='ash', ground=G4)
D = lambda n, *p: mass(h, n, 1, *p)
# ---- the first drift, over the border.  (Each is drawn three times, line by line: the wind's side is long, the lee side is steep.)
D(0, (-2, 33), (8, 33), (14, 26), (19, 17), (11, 14), (4, 18), (-2, 23)); D(1, (-2, 32), (6, 32), (12, 25), (16, 18), (10, 17), (4, 22), (-2, 27)); D(2, (-2, 31), (4, 31), (10, 24), (13, 19), (9, 20), (4, 26), (-2, 30))
D(0, (-2, 40), (4, 40), (0, 46), (-2, 48)); D(1, (-2, 41), (2, 41), (-2, 46))
# ---- the second, with the west fort under it
D(0, (34, 33), (40, 33), (44, 24), (47, 17), (52, 11), (56, 4), (57, -2), (45, -2), (43, 6), (42, 13), (37, 19), (34, 26)); D(1, (35, 32), (39, 32), (43, 23), (46, 16), (51, 10), (55, 3), (56, -2), (48, -2), (46, 6), (43, 14), (38, 20), (35, 27)); D(2, (36, 31), (38, 31), (42, 22), (45, 15), (50, 9), (54, 2), (55, -2), (51, -2), (48, 7), (44, 14), (40, 21), (37, 27))
D(0, (24, 40), (34, 40), (28, 49), (21, 59), (6, 59), (15, 49)); D(1, (26, 41), (33, 41), (27, 48), (19, 59), (10, 59), (18, 49)); D(2, (29, 42), (31, 42), (26, 47), (18, 58), (14, 58), (21, 49))
# ---- the third
D(0, (65, 33), (73, 33), (78, 25), (85, 19), (91, 11), (96, 4), (97, -2), (86, -2), (84, 9), (80, 15), (72, 18), (67, 25)); D(1, (67, 32), (72, 32), (77, 24), (84, 18), (90, 10), (95, 3), (96, -2), (89, -2), (87, 9), (82, 16), (74, 20), (69, 26)); D(2, (69, 31), (71, 31), (76, 23), (83, 17), (89, 9), (94, 2), (95, -2), (92, -2), (89, 8), (83, 16), (76, 21), (71, 27))
D(0, (59, 40), (69, 40), (65, 48), (58, 59), (43, 59), (52, 49)); D(1, (61, 41), (68, 41), (64, 47), (56, 59), (47, 59), (55, 49)); D(2, (64, 42), (66, 42), (62, 47), (54, 59), (51, 59), (58, 49))
# ---- the fourth
D(0, (100, 33), (111, 33), (114, 24), (118, 15), (121, 11), (121, -2), (112, -2), (110, 9), (105, 18), (102, 26)); D(1, (102, 32), (110, 32), (113, 23), (117, 14), (121, 9), (121, -2), (114, -2), (112, 10), (107, 19), (104, 27)); D(2, (104, 31), (108, 31), (112, 22), (116, 13), (121, 6), (121, -2), (117, -2), (114, 11), (109, 20), (106, 27))
# ---- what the wind started last week: small ones, in the hollows, lying the same way
D(0, (20, 20), (23, 20), (30, 12), (29, 9), (25, 12)); D(0, (54, 24), (57, 24), (58, 17), (58, 11), (56, 13)); D(0, (87, 22), (90, 22), (97, 13), (97, 10), (92, 14)); D(0, (35, 47), (38, 47), (42, 42), (42, 40), (38, 42)); D(0, (71, 47), (74, 47), (79, 42), (79, 40), (75, 42)); D(0, (8, 50), (11, 50), (17, 43), (17, 41), (13, 43))
# ---- and what the sweepers have heaped up, by the road and by the doors that somebody still opens
for x0, y0, x1, y1 in ((71, 40, 73, 42), (64, 13, 67, 15), (76, 14, 79, 16)):
    h.ht[y0:y1 + 1, x0:x1 + 1] = np.maximum(h.ht[y0:y1 + 1, x0:x1 + 1], 1)
# ---- the Cinderhorn
mass(h, 0, 4, (86, 44), (89, 41), (99, 41), (103, 45), (103, 50), (86, 50)); mass(h, 0, 6, (99, 42), (104, 41), (112, 42), (117, 41), (121, 41), (121, 59), (100, 59), (103, 55), (102, 49), (97, 45))
h.ridges = True; h.settle(); HORN = h.box(84, 40, 119, 57) & (h.ht > 0); PALE = K.P1('S_floorpatch_00')
drift = (h.ht > 0) & ~HORN; h.wild &= ~drift & ~HORN; h.rocky |= HORN; h.raws += [(0, int(x), int(y), PALE) for y, x in np.argwhere(drift)]      # nothing grows on a drift: it moved last night
fire = Canvas(120, 58, '.'); fire.area('~', (109, 49), (114, 48), (118, 50), (119, 53), (116, 55), (111, 54), (109, 52)); h.wet |= fire.g == '~'
def brush(L, ts, laid=h.brush, a=K.STAMPS['rk_grey']['layers'][1][0][0], b=K.STAMPS['rk_basalt']['layers'][1][0][0]):
    m = h.two(h.wild & ~HORN | ND.binary_dilation(drift, np.ones((3, 3)))) & ~HORN & ~h.wet & ~h.done; s = shapes(m | HORN)      # round the foot of a drift and under the trees it lies as it fell, with a ragged edge to it
    for y, x in np.argwhere(m & ~drift):
        L[0, y, x] = PALE if s[y, x] == 0 else G4[y % 2][x % 2]
        if s[y, x] and not L[1, y, x]: L[1, y, x] = K.P1('S_floorpatch_%02d' % s[y, x]) if 'S_floorpatch_%02d' % s[y, x] in K.STAMPS else 0
    laid(L, ts)
    for z in (0, 1): m = (L[z] >= a) & (L[z] < a + 48) & HORN; L[z][m] += b - a                           # the Cinderhorn is black; what comes out of it is grey
h.brush = brush
h.put('pf_minemouth', 92, 47); h.raws += [(1, 93, 48, 22775), (2, 93, 48, 0), (1, 93, 49, 22778), (2, 93, 49, 0)]
def buried(name, x, y, rows):
    """as much of a thing as is still out of the ash: its top rows, and nothing under them"""
    S = K.STAMPS[name]
    for j in range(rows):
        for i in range(S['w']):
            t = [int(S['layers'][z][j][i]) for z in (1, 2)]; t = [v for v in t if v]
            if t: h.raws.append((2, x + i, y + j, t[-1]))
# ---- what's under the drifts, where it still shows
buried('stt_tower_round', 41, 16, 4); buried('stt_tower_round', 38, 23, 3); buried('wr_ban_ash', 45, 11, 2); buried('nr_col', 48, 8, 1); buried('nr_col', 50, 5, 1)                                                  # the west fort
buried('pf_wagon', 57, 47, 1); buried('pf_wagon', 53, 52, 1); buried('nr_col', 25, 45, 1); buried('nr_col', 22, 50, 1); buried('wr_telegraph', 86, 13, 1); buried('wr_telegraph', 80, 20, 1); buried('wr_telegraph', 92, 4, 1); buried('stt_tower_round', 8, 21, 2)
# ---- the cuts: the legion holds the ash back with stakes, and that is as far as it goes
for x0, x1, y in ((0, 7, 33), (34, 39, 33), (66, 72, 33), (101, 110, 33), (0, 3, 39), (25, 33, 39), (60, 68, 39)):
    for x in range(x0, x1 + 1): h.tile('wr_pal_h', (x, y))
# ---- things, and why
for n, x, y in (('wr_wartent', 22, 27), ('wr_tent_bone', 28, 25), ('wr_supply', 19, 30), ('cv_tools', 30, 27), ('wr_ban_ash', 27, 29),                                   # the west fort, the part of it that's above ground
                ('wr_treb_broken', 49, 27), ('wr_tower_wreck', 45, 31), ('wr_ban_ash_t', 47, 19), ('wr_ban_ise_t', 53, 23), ('wr_rack', 44, 27), ('wr_bones0', 48, 25), ('wr_bones1', 47, 29), ('hb_shed', 51, 20),   # the field
                ('gl_cot', 68, 6), ('cv_tools', 68, 15), ('pf_well', 65, 9), ('hb_washline', 76, 8), ('hb_barrel', 75, 12),                                                   # the house
                ('stt_tower_round', 78, 25), ('stt_tower_round', 88, 23), ('wr_wartent', 81, 25), ('wr_ban_ash', 81, 29), ('wr_ban_ash', 86, 28), ('hb_crates4', 87, 30), ('wr_rack', 91, 28), ('wr_rack', 92, 28), ('wr_supply', 83, 30),   # the east fort
                ('pf_wagon', 45, 41), ('hb_boxes', 43, 42), ('hb_crates4', 48, 43), ('hb_barrel', 50, 40), ('wr_bones0', 47, 45),                                                                   # the caravan
                ('nr_col', 72, 47), ('nr_col', 76, 47), ('nr_col', 80, 46), ('nr_ruin', 77, 53), ('nr_colfall', 71, 52), ('nr_col', 83, 50),                                                          # the temple
                ('pf_signpost', 89, 50), ('cv_lamp_on', 97, 48), ('wr_tent_w', 98, 50), ('wr_firering', 95, 53), ('x_boulder_basalt', 86, 51), ('x_boulder_basalt', 100, 53), ('x_boulder_basalt', 84, 43),   # the Cinderhorn's mouth
                ('fw_smoke_w', 111, 47), ('fw_smoke_w', 114, 46), ('fw_smoke_a', 116, 48), ('fw_smoke_a', 72, 4),
                ('pf_signpost', 64, 32), ('pf_signpost', 102, 10), ('pf_signpost', 110, 39), ('pf_roadstone', 105, 39), ('cv_tools', 74, 40)): h.put(n, x, y)
for n, x, y in (('x_dead_ash', 18, 24), ('x_pine_ash', 20, 27), ('x_dead_ash', 13, 11), ('x_tree_ash', 51, 16), ('x_dead_ash', 64, 23), ('x_dead_ash', 86, 19), ('x_dead_ash', 8, 45), ('x_pine_ash', 6, 48), ('x_dead_ash', 40, 48), ('x_dead_ash', 43, 45), ('x_dead_ash', 57, 40) if 0 else  ('x_dead_ash', 73, 48) if 0 else ('x_dead_ash', 81, 44),
                ('x_dead_char', 90, 54), ('x_dead_char', 83, 54), ('x_dead_char', 114, 39) if 0 else ('x_dead_ash', 99, 9), ('x_dead_ash', 109, 5), ('x_pine_ash', 24, 22), ('x_dead_ash', 79, 13), ('x_dead_ash', 42, 31)): h.tree(n, x, y)
h.wall(90, 94, 26, 't', ends=(False, True))                                                            # they've got as far as this with the wall
# ---- who lives here
L = h.life
L('CAMERUPT', 76, 36, 'walks', [(88, 36), (76, 36)], why='pulls the sweeping-board, there and back, all night'); L('NUMEL', 74, 37, 'walks', [(86, 37), (74, 37)], why='walks behind it, learning')
L('FALINKS', 28, 34, 'walks', [(46, 34), (28, 34)], face='right', why='marches because there is a road'); L('FALINKS', 34, 38, 'walks', [(6, 38), (34, 38)], face='left', why='marches back')
L('HIPPOPOTAS', 32, 31, 'sleeps', why='breathes out a bucket of ash for every bucket the garrison digs'); L('HIPPOPOTAS', 29, 29, 'sleeps', why='the other one')
L('DIGGERSBY', 70, 17, 'stands', face='down', why='digs the house out before breakfast'); L('BUNNELBY', 67, 16, 'grazes', why='helping'); L('BUNNELBY', 73, 16, 'grazes', why='helping in the wrong direction')
L('MURKROW', 49, 26, 'stands', face='left', why='after anything shiny the two sides left'); L('MURKROW', 46, 28, 'bolts', why='has a buckle'); L('SKARMORY', 82, 12, 'flies', [(88, 5), (90, 16), (74, 22)], why='looks for iron from up there')
L('DURANT', 47, 44, 'walks', [(51, 45), (50, 47)], why='carrying the caravan home'); L('DURANT', 46, 44, 'walks', [(51, 44), (51, 48)], why='carrying the caravan home'); L('HEATMOR', 48, 49, 'stands', face='up', why='waiting at the other end for the Durant')
L('NUMEL', 8, 42, 'grazes', why='lives off the road on what the wind leaves'); L('TORKOAL', 21, 41, 'sleeps', why='has not noticed how much of it is ash now')
L('RUNERIGUS', 74, 54, 'stands', face='right', why='was carved for the temple and has not been told it is shut')
L('MAGBY', 88, 53, 'grazes', why='making shapes in the ash'); L('MAGBY', 91, 53, 'grazes', why='treading on them'); L('TURTONATOR', 84, 47, 'sleeps', why='sunning itself on the hot side'); L('MAGCARGO', 104, 40, 'grazes', why='came down off the crater and has set')
L('HOUNDOUR', 81, 32, 'stands', face='right', why="the east fort's"); L('FLETCHINDER', 100, 15, 'flies', [(108, 6), (104, 22), (94, 14)], why='beats up what hides in the grass')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
