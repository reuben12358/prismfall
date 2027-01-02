"""The Arc-Lamp Mile (593).
What it is: a hundred electric lamps march out of the city in a dead straight line, and in the middle of somebody's orchard they just stop.
The big thing: a brook in one long S.  It comes down between the two hills, goes round the foot of the depot's, gets to the Mile, is put in a pipe, and comes out of the other side as crooked as it went in.
The ruler lies across the S.  Nothing else here is straight: the orchards follow the banks, the depot's path wanders, and the road out of the far end goes off into the dark with a wobble.
Who lives here: electric ones that come for the lamps; Skwovet that come for the apples; owls that sit where the light ends and look in.
The small places: where the paving stops; the pipe's mouth, where Quagsire takes what comes through; the meadow the dead lamps are thrown in; the one oil lamp the old lamplighter still lights by hand,
over the plank.
Built of: three sorts of money.  The orchard's is a red-tiled farmhouse with flowers in the windows.  The depot's is the company's own works, flat grey roof and a chimney, set down on a hill of chalk with a
yard of spare lamps, and the keeper's cottage next to it because somebody has to sleep here.  And then, with no warning at all, the city: it has no wall, it just starts, and the first house in it is a
tower of glass sixteen floors high with its back to an apple tree.
Its own: that.  The whole east edge of the map is Lumen, seen from behind: roofs, and roofs, and glass.
0 the orchards and the Mile, 3 the depot's hill, 2 the pylon's."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(110, 64, '#')
d.area('&', (-1, 22), (6, 22), (9, 26), (9, 33), (8, 40), (7, 50), (8, 56), (-1, 60))                                             # the wood round the lane is the dark one
# ---- the ground north of the Mile, all one piece from the lane's end to the city wall
d.area('.', (-1, 17), (6, 17), (9, 14), (12, 9), (17, 7), (28, 7), (32, 10), (36, 8), (41, 6), (61, 6), (63, 10), (66, 14), (70, 14), (73, 7), (78, 5), (84, 5), (88, 8), (92, 9), (92, 36), (20, 36), (20, 44), (10, 44), (8, 40), (9, 33), (9, 26), (6, 23), (-1, 23))
d.area('&', (15, 20), (19, 21), (20, 26), (19, 32), (17, 34), (14, 33), (16, 29), (15, 25))
# ---- and south of it, as far as the brook's last bend
d.area('.', (7, 42), (95, 43), (95, 47), (86, 46), (80, 49), (77, 50), (74, 54), (70, 58), (64, 60), (57, 59), (52, 55), (50, 51), (49, 58), (44, 61), (39, 60), (39, 54), (34, 58), (28, 59), (20, 60), (14, 58), (8, 56), (6, 50))
# ---- the brook, first half: between the hills, round the foot of the depot's, and to the pipe
d.run('~', 3, (69, -3), (69, 4), (68, 9), (69, 14), (68, 19), (63, 24), (55, 24), (50, 27), (44, 27), (39, 25), (35, 26), (33, 29), (35, 32), (35, 35))
# ---- second half: out of the pipe, three loops, the pool under the city wall, and away
d.run('~', 3, (29, 43), (29, 46), (24, 50), (23, 55), (28, 58), (34, 57), (38, 53), (40, 48), (45, 47), (50, 49), (52, 54), (57, 58), (66, 58), (70, 57), (73, 52), (76, 48), (81, 48), (85, 51))
d.area('~', (82, 49), (87, 47), (93, 49), (94, 53), (92, 57), (88, 58), (83, 56), (81, 52)); d.run('~', 4, (88, 56), (89, 60), (91, 67))
# ---- long grass: under the rows, in the bends, along the wood
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (22, 27), (27, 26), (32, 28), (33, 34), (22, 34)); G('"', (47, 32), (51, 32), (57, 34), (57, 35), (46, 35)); G('"', (55, 27), (63, 27), (69, 22), (76, 22), (77, 28), (70, 31), (62, 32), (58, 30)); G('"', (86, 19), (92, 18), (92, 33), (87, 34), (88, 26))
G('"', (10, 10), (15, 8), (16, 15), (9, 16)); G('"', (73, 8), (76, 6), (76, 13), (74, 13)); G('"', (86, 9), (92, 9), (92, 14), (88, 13)); G('"', (8, 46), (13, 45), (14, 48), (8, 48)); G('"', (15, 53), (22, 51), (23, 58), (15, 58)); G('"', (27, 51), (33, 49), (37, 51), (34, 55), (28, 56)); G('"', (54, 47), (60, 48), (62, 52), (58, 56), (53, 52)); G('"', (69, 45), (76, 45), (72, 50), (69, 52)); G('"', (37, 28), (42, 29), (42, 35), (37, 35)); G('"', (47, 51), (50, 54), (50, 59), (45, 60), (45, 56))
# ---- the old road, and the bit of paving where the Mile gives up
d.run('=', 4, (-3, 20), (10, 20), (14, 23), (14, 29), (11, 34), (13, 38), (19, 40), off='~')
d.area('_', (17, 37), (21, 36), (21, 44), (18, 44), (18, 42), (16, 41), (16, 38))
# ---- the depot's path, over the brook and down to the Mile in two arms; the pylon's; the farm's; the shed's; the lamplighter's
d.run('=', 3, (46, 22), (46, 26), (44, 30), (44, 35), off='~'); d.run('=', 3, (45, 29), (51, 30), (57, 31), (59, 35), off='~')
d.run('=', 3, (79, 19), (83, 23), (83, 26), (79, 29), (79, 33), off='~'); d.run('=', 2, (20, 14), (19, 17), (13, 20), (10, 21), off='~#&'); d.run('=', 2, (16, 43), (13, 46), (15, 50), (13, 52), (9, 52), off='~#&')
d.run('=', 2, (44, 49), (45, 52), (47, 54), off='~#&'); d.run('=', 3, (79, 16), (79, 12), (82, 13), (86, 14), off='#')
# ---- the city.  It doesn't thin out, it stops
d.g[0:36, 92:110] = '+'; d.g[36:45, 92:110] = '_'; d.g[45:64, 95:110] = '+'; d.g[45:47, 92:95] = '.'
d.g[15:17, 41:60] = '+'; d.g[15:18, 45:48] = '+'; d.g[16:18, 53:57] = '+'                                                   # the depot's yard, in the city's own paving: the first piece of Lumen you walk on
COVER = d.text()
h = Sketch(110, 64, 60, rock('chalk'), "0-63| 0", COVER, {}, wood=['tr_oak2', 'tr_oak', 'tr_oak2'], wood2={'&': ['tr_oak2']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation'), ('street', 'pale')], steps='chalk')
# ---- the depot's hill: three lines, close together at the steps, apart on the west where there's a shelf
edge(h, 3, (0, -1), (35, 3), (37, 8), (39, 18), (49, 19), (57, 18), (62, 11), (63, 5), (64, -1))
edge(h, 2, (0, -1), (33, 3), (35, 8), (37, 19), (49, 20), (58, 19), (63, 12), (64, 5), (65, -1))
edge(h, 1, (0, -1), (30, 4), (32, 10), (33, 16), (35, 22), (42, 20), (50, 21), (59, 20), (64, 13), (65, 5), (66, -1))
# ---- the pylon's
edge(h, 2, (0, -1), (73, 8), (74, 13), (76, 16), (85, 17), (89, 15))
edge(h, 1, (0, -1), (71, 5), (72, 9), (73, 15), (75, 17), (84, 18), (90, 16))
h.ht[:, 92:] = 0                                                                                     # they levelled it to build on
h.settle(); h.keep(593, (20, 35, 91, 43), (71, 32, 82, 35))
h.flight(45, 18, 3, 3, 'chalk'); h.flight(78, 16, 3, 2, 'chalk')
h.planks(45, 24, 47, 28, 'pier'); h.planks(43, 45, 45, 49, 'pier')
# ---- the orchards: apples along the brook's west bank, limes on its south bank, cherries under the pylon's hill, plums in the last bend.  Every row bends with its bank
for x, y in ((21, 23), (22, 27), (23, 31), (25, 25), (26, 29), (29, 24), (29, 28), (30, 32), (32, 18), (28, 14)): h.tree('nt_tree_red', x, y)
for x, y in ((51, 28), (55, 28), (59, 26), (62, 28), (65, 25), (68, 21), (62, 32), (66, 30), (69, 26), (48, 32), (52, 33), (39, 30)): h.tree('nt_lime', x, y)
for x, y in ((72, 18), (76, 20), (79, 23), (75, 25), (72, 22), (71, 30), (75, 29)): h.tree('nt_blossom', x, y)
for x, y in ((54, 45), (54, 49), (56, 53), (58, 47), (69, 49), (71, 45), (68, 53)): h.tree('nt_tree_purp', x, y)
for x, y in ((87, 21), (88, 26), (87, 31)): h.tree('nt_olive', x, y)
def put(*t):
    for n, x, y in t: h.put(n, x, y)
F = (4939, 4941, 5639)
def bloom(k, *at): h.tile(F[k], *at)
# ---- the orchard worker's: the house has its back to the wood, the cart is loaded for the city, the picker ticks along its rail with a tin hopper at the end of it
h.house('mo18', 20, 13); put(('pf_well', 14, 10), ('pf_wagon', 23, 16), ('hb_crates4', 23, 18), ('hb_washline', 25, 11), ('nt_log', 15, 14)); bloom(1, (18, 14), (22, 14)); bloom(0, (17, 14), (23, 14))
put(('lm_junction_on', 27, 21), ('lm_railing_w', 25, 21), ('lm_railing_m', 26, 21), ('lm_railing_e', 28, 21), ('hb_barrel', 29, 20))
# ---- the lamp depot: the works, the keeper's cottage, and the lamps that haven't been put up yet, stood in rows like a crop
h.house('ga20', 49, 14); h.house('dp65', 56, 14)
put(('lm_gen', 42, 11), ('lm_rack', 44, 11), ('hb_boxes', 41, 15), ('hb_crates4', 52, 16), ('lm_clock', 53, 12), ('hb_barrel2', 60, 15), ('hb_barrel2', 61, 14), ('hb_washline', 58, 7), ('lm_planter', 57, 16), ('lm_arclamp_off', 41, 6), ('lm_arclamp_off', 43, 6), ('lm_arclamp_off', 45, 6), ('lm_arclamp_off', 42, 8), ('lm_arclamp_off', 44, 8), ('pf_wlamp', 54, 15))
# ---- the city, from the back: the far roofs first, then the near ones, then the ones the road goes between
for n, x, y in (('glass_tower', 92, -11), ('dp67', 97, -4), ('glass_tower', 104, -7), ('ap_club', 92, 3), ('ga20', 94, 6), ('ap_stallhouse', 101, 6), ('dp57', 104, 8), ('glass_tower', 93, 10), ('sh_hospital', 98, 13), ('hg97', 104, 14), ('ap_school', 97, 19),
                ('glass_tower', 92, 19), ('ap_club', 97, 28), ('glass_tower', 101, 19), ('ap_stallhouse', 106, 29), ('ap_stallhouse', 109, 29)): h.put(n, x, y)
for n, x, y in (('glass_tower', 95, 47), ('hg97', 100, 47), ('dp67', 105, 47), ('ap_club', 100, 56), ('ga20', 104, 57)): h.put(n, x, y)
# the place in front of the gate: the sun let into the paving, the last lamps, and banners for the Year of Light
S = K.STAMPS['lm_sun']['layers'][0]; h.raws += [q for j in range(5) for i in range(5) for q in ((0, 95 + i, 38 + j, int(S[j][i])), (1, 95 + i, 38 + j, 0))]
put(('lm_arclamp', 92, 35), ('lm_arclamp', 98, 35), ('lm_arclamp_num', 104, 35), ('lm_arclamp', 93, 41), ('lm_arclamp', 98, 41), ('lm_arclamp', 104, 41), ('lm_bannerlamp_w', 94, 34), ('lm_bannerlamp_w', 106, 35), ('lm_bannerlamp_w', 94, 42), ('lm_bannerlamp_w', 106, 41),
    ('lm_planter3', 100, 36), ('lm_planter3', 100, 44), ('topiary', 97, 34), ('topiary', 103, 34), ('topiary', 97, 43), ('topiary', 103, 43),
    ('umbrella2', 107, 23), ('lm_tree', 106, 26), ('lm_bench', 108, 28))                            # somebody's yard, with somebody's lunch in it
h.tile('lm_bollard', (92, 38), (92, 42), (108, 38), (109, 38), (108, 42), (109, 42))
_brush = h.brush
def brush(L, ts):
    _brush(L, ts); lawn = {t for q in K.SH_GRASS for t in q}                                         # where two houses stand on one kerb the slab stays under them, not the lawn
    for y, x in np.argwhere(h.c == '+'):
        if L[0, y, x] in lawn and not any(themes.TINT['street_pale'][0] <= L[z, y, x] < themes.TINT['street_pale'][0] + 51 for z in (1, 2)): L[0, y, x] = themes.TINT['street_pale'][0]
h.brush = brush
# ---- where the paving stops: the next hundred yards of it is still in crates, and the wires hang out of the end
put(('pf_barricade', 15, 37), ('pf_barricade', 16, 43), ('hb_crates4', 16, 35), ('lm_cables', 19, 42), ('lm_cables', 18, 43), ('wr_sandbags', 18, 36), ('lm_monitors', 28, 34), ('lm_monitors', 64, 34))
# ---- the country's own light, a candle in a box, and there isn't another till Wallshadow
put(('pf_wlamp', 7, 16), ('pf_signpost', 10, 22))
# ---- the pipe: a grating at each end of it
for x in (34, 35, 36): h.tile('lm_grate', (x, 34))
for x in (28, 29, 30): h.tile('lm_grate', (x, 44))
put(('hb_buoy', 33, 46), ('hb_keg', 34, 45), ('lm_junk0', 34, 46), ('hb_boxes', 32, 47))                        # what Quagsire has fished out so far
# ---- the shed
h.house('gl_shed', 11, 50); put(('hb_barrel2', 14, 49), ('hb_cask', 9, 49), ('hb_crates4', 17, 48), ('pf_hayrick', 19, 51))
# ---- where the dead lamps go.  Tram number three came out here on a cart six years ago to be mended, and it's been the Voltorbs' ever since: that's why its windows are lit
put(('lm_arclamp_off', 60, 49), ('lm_arclamp_off', 62, 48), ('lm_arclamp_off', 63, 49), ('lm_pylon_off', 66, 49), ('lm_tram', 60, 52), ('lm_gen', 66, 53), ('lm_junk2', 66, 55), ('lm_gearbox', 59, 53), ('lm_junk3', 59, 54), ('lm_junk0', 60, 55), ('lm_cables', 63, 55), ('lm_cables', 61, 54))
# ---- the last oil lamp
put(('pf_lantern', 47, 51), ('pf_logbench', 43, 54), ('hb_keg', 46, 53)); bloom(1, (48, 53), (49, 53)); bloom(0, (46, 54))
for x, y in ((41, 57), (47, 58)): h.tree('tr_oak', x, y)
# ---- the pylon
put(('lm_pylon', 77, 7), ('lm_gen', 81, 10), ('lm_rack', 83, 10), ('lm_monitors', 84, 44), ('lm_bollard', 83, 45), ('lm_bollard', 86, 45))
# ---- stone at the foot of the hills, and in the water where it bends
put(('x_boulder_grey', 40, 22), ('x_boulder_grey', 71, 15), ('x_boulder_grey', 58, 22), ('x_boulder_grey', 66, 11), ('x_boulder_grey', 24, 52), ('x_boulder_grey', 71, 54), ('x_boulder_grey', 37, 28))
for x, y in ((26, 47), (27, 46), (23, 57), (36, 50), (37, 49), (52, 51), (53, 52), (82, 47), (83, 46), (33, 34), (38, 27), (39, 27)): h.put('nt_reed1', x, y)
# ---- who lives here
L = h.life
L('SKWOVET', 30, 20, 'stands', face='left', why='sits by the tin hopper and takes the ripe ones out; the picker never notices')
L('SKWOVET', 26, 23, 'grazes', why='does the windfalls under the same tree')
L('GREEDENT', 27, 18, 'stands', face='left', why='sat down by the crates bound for the city and has started on the first')
L('APPLIN', 27, 32, 'stands', why='holds very still in the windfalls while the Skwovet are about')
L('SHINX', 19, 38, 'sleeps', why='sleeps on the last warm slab, under the last lamp')
L('PAWMI', 20, 41, 'stands', face='left', why='sits at the end of the wires and rubs its cheeks on them')
L('HOOTHOOT', 9, 37, 'stands', face='right', why='sits just outside the light and looks in at it')
L('HOOTHOOT', 9, 39, 'stands', face='right', why='the other one: neither has ever gone nearer')
L('YAMPER', 24, 40, 'walks', path=((47, 40),), face='right', why='runs lamp to lamp along the wire, all night')
L('SPINARAK', 48, 36, 'stands', face='right', why='has moved in at Lamp 47, the only dark one: nothing burns the web')
L('VOLBEAT', 60, 41, 'flies', path=((61, 39), (63, 39), (64, 41), (63, 42)), why='goes round and round the lamp')
L('ILLUMISE', 64, 39, 'flies', path=((63, 41), (61, 42), (60, 40), (62, 38)), why='goes round it the other way')
L('SKWOVET', 77, 36, 'stands', face='down', why='there is a man waiting, so it waits: second in the queue for the tram')
L('YAMPER', 78, 37, 'stands', face='down', why='third in the queue')
L('QUAGSIRE', 31, 46, 'stands', face='left', why='sits where the pipe comes out and has whatever comes through it')
L('WOOPER', 28, 47, 'swims', path=((25, 50),), face='up', why='waits in the water in case Quagsire misses one')
L('VOLTORB', 62, 54, 'stands', why='lives in the tram, and keeps its lights on')
L('VOLTORB', 64, 55, 'sleeps', why='lives in the tram too; full, and sleeping it off')
L('ELECTRODE', 57, 51, 'stands', face='up', why='sits where the way in is; nobody has been to fetch the tram back')
L('MURKROW', 67, 55, 'bolts', face='left', why='comes for the brass screws')
L('MAGNEMITE', 65, 49, 'flies', path=((66, 48), (68, 50), (67, 52)), why='tries the dead pylon every night in case')
L('LAMPENT', 47, 55, 'stands', face='up', why='what the lamplighters lit the lamps with, before; it still comes when this one is lit')
L('LAMPENT', 45, 56, 'stands', face='up', why='the other one; there used to be a hundred')
L('MAGNEMITE', 75, 9, 'flies', path=((76, 7), (79, 7), (80, 9), (78, 11)), why='goes round the live pylon')
L('MAGNEMITE', 80, 8, 'flies', path=((78, 6), (75, 7), (76, 10)), why='and round it the other way')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
