"""The Dyers' Ford (552).  The idea: what they rinse goes in the river, and it stays in its own lane all the way to the sea.
The big thing: the river, coming in clean from the east and leaving by the south-west in three colours.  Three gutters run out of the vat yard, over the edge of the terrace and down, red, blue and yellow, and each one pushes
the last one further out.  You wade through all of it on the stones.  It turns the mill, goes over the weir below the madder bed and on down to the Saltings.  The fourth stream is the white one.  It comes up out of the ground in the bleachfield, and nobody dyes it.
Who lives here: Ducklett, in a line, on the clean water, with a Swanna on the islet.  Bidoof at the culvert.  Mareep and Wooloo in the fold; one has been in the woad.  Skiddo carry the cloth.  Machoke works at the mill,
which isn't working.  The road is Briarwick's: cloth comes down it, wool and salt go up.
The houses: one family of dyers in three, red, blue and yellow, built by the same carpenter, each over its own gutter and roofed in its own colour, so nobody ever tips a vat in the wrong one (houses and yard by Marl).
Small places: the three drying lines over the road at the top of the steps, that you walk under.  The silk merchant's wagon, webbed to the spot.  The ribbon cross on the white water, with white flowers round it.  The fold,
its wash pool and the fleece rack.  Smeargle's pots by the boundary stone.  Madder, woad and weld, each by its own sign.
0 the last fields, 2 the river's floor, 5 the works."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high.  A valley: the works on a terrace to the north, 5; the river's floor, 2; the last fields, 0; and a side to it at either end
U = Canvas(80, 72, '2')
U.area('1', (-2, 61), (10, 61), (10, 60), (14, 60), (14, 59), (23, 59), (24, 56), (33, 57), (34, 58), (46, 58), (48, 56), (59, 57), (61, 59), (67, 59), (82, 61), (82, 74), (-2, 74))
U.area('0', (-2, 62), (10, 62), (12, 61), (14, 60), (30, 60), (34, 59), (47, 59), (60, 60), (68, 60), (82, 63), (82, 74), (-2, 74))
up = lambda k, *p: U.area(k, (-2, -2), *p)
up('3', (-2, 26), (6, 28), (13, 29), (20, 28), (27, 25), (40, 25), (43, 26), (49, 26), (50, 25), (54, 25), (55, 26), (61, 26), (62, 25), (73, 25), (77, 23), (82, 22), (82, -2))
up('4', (-2, 19), (6, 21), (13, 23), (20, 23), (25, 24), (36, 24), (38, 22), (42, 22), (43, 25), (49, 25), (50, 24), (54, 24), (55, 25), (61, 25), (62, 23), (66, 24), (73, 24), (76, 20), (82, 18), (82, -2))
up('5', (-2, 14), (6, 16), (13, 18), (17, 21), (23, 21), (27, 23), (35, 23), (36, 20), (41, 20), (43, 24), (49, 24), (50, 23), (54, 23), (55, 24), (61, 24), (62, 22), (65, 23), (71, 23), (74, 17), (82, 14), (82, -2))
up('6', (-2, 10), (6, 10), (13, 7), (18, 5), (20, -2)); up('7', (-2, 6), (6, 7), (11, 4), (14, -2)); U.area('6', (75, 1), (73, 3), (73, 5), (76, 9), (82, 10), (82, 1)); U.area('7', (77, 3), (77, 5), (82, 6), (82, 3))
U.area('3', (74, 42), (76, 38), (82, 37), (82, 66), (72, 65), (68, 62), (68, 57), (71, 51), (73, 47)); U.area('4', (76, 45), (78, 40), (82, 39), (82, 65), (73, 63), (70, 60), (71, 56), (75, 50)); U.area('5', (78, 48), (80, 43), (82, 42), (82, 64), (75, 62), (73, 58), (77, 53))
U.area('3', (10, 52), (15, 50), (22, 50), (24, 52), (23, 55), (13, 55), (10, 54)); U.area('1', (11, 65), (14, 64), (20, 64), (22, 66), (20, 68), (11, 68))                         # the madder bed on its terrace; a knoll with a burrow under it
hts = U.g.astype(int)
# ---- what lies on it: all wood, and the valley cut out of it
d = Canvas(80, 72, '#')
G = lambda *p: d.area('.', *p)
G((38, -2), (46, -2), (45, 3), (47, 10), (59, 10), (64, 10), (65, 20), (62, 23), (28, 23), (28, 13), (32, 8), (36, 5), (38, 1.6)); G((56, 3), (60, 2), (65, 2), (66, 6), (64, 10), (63, 13), (59, 12), (60, 7), (56, 6)); G((17, 12), (22, 10), (30, 11), (30, 23), (22, 21), (17, 19))
G((29, 25), (74, 25), (75, 29), (70, 31), (45, 34), (37, 36), (33, 33), (30, 29)); G((8, 47), (16, 42), (24, 42), (38, 45), (52, 43), (62, 40), (71, 37), (73, 42), (72, 47), (68, 55), (67, 60), (44, 60), (33, 58), (24, 58), (21, 60), (9, 60))
G((14, 62), (20, 60), (67, 60), (69, 64), (62, 67), (52, 68), (45, 70), (44, 74), (36, 74), (34, 70), (22, 71), (14, 71))
d.area('~', (82, 27), (74, 27), (70, 30), (62, 31), (54, 32), (46, 33), (40, 35), (33, 36), (26, 34), (18, 33), (10, 35), (5, 39), (2, 45), (2, 65), (4, 69), (6, 74), (12, 74), (11, 69), (9, 65), (9, 52), (11, 48), (15, 44), (24, 43), (32, 44), (40, 45), (48, 44), (56, 42), (64, 39), (72, 37), (82, 36))
d.area('.', (60, 35), (62, 34), (66, 34), (67, 35), (66, 37), (61, 37))                                                                                                          # the nest islet, above where the colours start
d.run('~', 3, (68.5, 4), (69.5, 9), (69.5, 11), (67.5, 14), (67.5, 16), (68.5, 19), (68.5, 32)); d.area('~', (65, 3), (67, 2), (70, 2), (71, 4), (70, 7), (67, 7), (65, 5))      # the white water rises here, in the bleachfield
d.run('~', 2, (46, 21), (46, 35)); d.run('~', 2, (52, 21), (52, 34)); d.run('~', 2, (58, 21), (58, 33)); d.run('~', 2, (68, 8), (66, 8)); d.area('~', (62, 47), (66, 46), (67, 49), (64, 51), (61, 50))
bar = Canvas(80, 72, '.'); bar.run('+', 2, (42, 32), (42, 36), (41, 38), (42, 41), (41, 43), (41, 46)); d.g[(bar.g == '+') & (d.g == '~')] = '.'
R = lambda w, *p: d.run('_', w, *p, on='.#')
R(3, (41.5, -3), (41.5, 5), (38, 9), (34, 12), (32.5, 16), (32.5, 27), (35, 31), (42, 32)); R(2, (34, 30), (40, 28), (46, 28), (72, 28)); R(3, (41, 45), (40, 48), (38.5, 51), (38.5, 54)); d.run('=', 3, (39.5, 61), (39.5, 65), (40.5, 68), (40.5, 74), on='.#'); R(2, (39, 48), (30, 49), (20, 49)); R(2, (41, 49), (50, 52)); R(2, (21, 49), (21, 47)); R(2, (51, 52), (51, 48)); R(2, (49, 13), (49, 9)); R(2, (54, 13), (54, 11)); R(2, (59, 13), (59, 12)); R(2, (34, 13), (47, 14))
d.area('_', (47, 12), (60, 12), (60, 17), (57, 20), (48, 20), (47, 17), on='.'); R(2, (61, 14), (62, 10), (62, 5))
# ---- the crops, each by its own sign: madder on the bed over the mill, woad and weld below the pond.  Then the ordinary grass
A = lambda k, *p: d.area(k, *p, on='.')
A('r', (12, 52), (21, 51), (22, 54), (12, 54)); A('r', (10, 55), (15, 55), (14, 58), (13, 57), (10, 58)); A('b', (47, 62), (58, 61), (62, 63), (56, 67), (50, 67), (46, 65)); A('y', (24, 66), (32, 64), (36, 67), (35, 70), (24, 70))
A('w', (56, 4), (58, 4), (59, 6), (58, 6)); A('w', (59, 1), (65, 1), (65, 5), (63, 5), (60, 3)); A('w', (63, 26), (66, 26), (66, 24), (63, 24))
A('"', (17, 11), (24, 10), (29, 11), (29, 13), (22, 13), (18, 15)); A('"', (23, 18), (29, 17), (30, 22), (24, 22)); A('"', (35, 16), (43, 16), (44, 19), (41, 20), (36, 20)); A('"', (36, 1), (40, 0), (39, 5), (35, 8), (33, 9)); A('"', (60, 16), (65, 15), (65, 21), (60, 21))
A('"', (43, 30), (45, 29), (45, 32), (43, 33)); A('"', (59, 29), (66, 29), (65, 31), (59, 31)); A('"', (24, 44), (32, 44), (37, 46), (35, 48), (24, 48)); A('"', (24, 53), (33, 51), (34, 56), (25, 57)); A('"', (44, 54), (56, 53), (60, 55), (58, 57), (48, 57), (44, 58))
A('"', (62, 41), (70, 38), (72, 42), (70, 44), (63, 44)); A('"', (24, 60), (34, 60), (34, 63), (27, 63)); A('"', (60, 66), (68, 62), (68, 65), (60, 68)); A('"', (42, 66), (46, 67), (45, 71), (42, 71))
COVER = d.text()
GRAVEL = RC.vauto('rejuvenation', 'Gravel(G)', 0)
KEY = dict(T='tr_oak', r='tg_red', y='tg_gold', b=4939, w=4941)
h = Sketch(80, 72, 53, EARTH, '0-71| 0', COVER, KEY, wood=['tr_oak'], roads=[('auto', 'DirtDark', 'rejuvenation'), ('auto', 'Gravel(G)', 'rejuvenation')], steps='red')
h.ht = hts; h.settle()
ford = [(int(x), int(y)) for y, x in np.argwhere(~h.two(h.wet)) if 40 <= x <= 43 and 35 <= y <= 44 or (y == 34 and x in (41, 42)) or (y == 33 and 0)]; h.raws += [(z, x, y, GRAVEL if z == 0 else 0) for x, y in ford for z in (0, 1)]
for x, y in ((42, 34), (41, 35), (42, 36), (41, 37), (40, 38), (41, 39), (42, 40), (41, 41), (40, 42), (41, 43), (40, 44)): h.raws.append((1, x, y, K.P1('pf_stepstone%d' % (y % 2))))
h.flight(31, 22, 3, 3, 'red'); h.flight(19, 54, 2, 1, 'red')
h.noplant[63:72, 0:7] = True; h.noplant[33:36, 33:40] = True
h.keep(552, (34, 53, 42, 60))
for b in ((45, 27, 46, 28), (51, 27, 52, 28), (57, 27, 58, 28), (67, 27, 69, 28), (71, 25, 73, 30)): h.planks(*b, 'pier')
# ---- three rinses come down off the works and lie side by side in the river, each one pushed out by the next: red under the bank, then blue, then yellow
def band(w, *p): m = Canvas(80, 72, '.'); m.run('x', w, *p); return m.g == 'x'
r = band(2, (46, 20), (46, 34)) | band(4, (45, 35), (42, 36), (34, 37.5), (26, 36), (18, 35), (11, 37), (6, 41.5), (3, 47), (2.5, 64)) | band(6, (2, 60), (2, 64), (4, 69), (6, 74))
b = band(2, (52, 20), (52, 34)) | band(3, (51.5, 34), (48, 37), (42, 39), (33, 40.5), (25, 39.5), (17, 39), (12, 41), (8, 45), (5.5, 51), (5.5, 64), (8, 69), (9, 74))
y = band(2, (58, 20), (58, 33)) | band(3, (57.5, 33), (55, 37), (50, 40.5), (42, 42.5), (33, 43), (24, 42), (16, 42.5), (11, 46.5), (8.5, 52), (8.5, 64), (11, 69), (12, 74))
h.dyes = dict(r=r & ~b, b=b, y=y & ~b)
# ---- the works
def line(x0, y, cloth):                                                                               # a drying line, high enough to walk under
    h.tile('dl_post', (x0, y), (x0 + len(cloth) + 1, y))
    for i, c in enumerate(cloth): c in 'rby' and h.tile('dl_cloth_%s%d' % (c, i % 2), (x0 + 1 + i, y))
line(34, 7, 'rrr.bb.y'); line(28, 17, 'rr.rrr.r'); line(29, 19, 'bbb.bbb'); line(28, 21, 'y.yyyy.y'); line(18, 14, 'yy.yyy'); line(18, 16, 'bbb.bb'); line(36, 47, 'r.bbb.yy')
for n, x, y in (('dp44', 48, 7), ('dp35', 53, 9), ('dp45', 58, 10)): h.house(n, x, y)
for n, x, y in (('pf_p_vat_r', 45, 19), ('pf_p_vat_r', 46, 19), ('pf_p_vat_r', 50, 10), ('pf_p_vat_b', 51, 20) if 0 else ('pf_p_vat_b', 52, 19), ('pf_p_vat_b', 56, 12), ('pf_p_vat_y', 57, 19), ('pf_p_vat_y', 58, 19), ('pf_p_vat_y', 61, 12),
                ('hb_rugline', 43, 8), ('hb_barrels', 51, 8), ('hb_crates4', 54, 14), ('pf_p_loom', 45, 10), ('hb_keg', 55, 11), ('pf_well', 35, 10), ('hb_salt0', 57, 15), ('pf_sigpole', 41, 8), ('pf_sigpole', 42, 2), ('pf_sigpole', 41, 26),
                ('pf_shrine', 60, 24), ('pf_fleececross', 64, 24), ('pf_wagon', 42, 29), ('pf_p_web1', 42, 30), ('hb_crates4', 35, 28) if 0 else ('hb_boxes', 36, 28), ('hb_dyeline', 48, 30), ('hb_washline', 54, 30), ('hb_boat1', 75, 29), ('hb_boxes', 71, 29), ('hb_barrel', 73, 23) if 0 else ('hb_barrel2', 70, 25),
                # the mill, the ferryhand's, the fold
                ('gl_flat1', 17, 41), ('eb_wheel0', 14, 41), ('hb_barrels', 23, 45), ('hb_rugline2', 27, 50), ('nt_log', 24, 47), ('pf_hayrick', 22, 56),
                ('gl_flat2', 46, 43), ('hb_boat3', 53, 41), ('pf_p_net', 54, 45), ('hb_barrels', 53, 47), ('pf_logbench', 47, 50), ('pf_hayrick', 58, 45), ('pf_hayrick', 60, 44), ('gw_rack', 66, 53), ('wr_sacks', 66, 56), ('wr_sacks', 67, 56),
                ('pf_signpost', 36, 65), ('pf_roadstone', 22, 60), ('pf_p_vat_r', 20, 62), ('pf_p_vat_y', 21, 63), ('pf_p_vat_b', 22, 64), ('wr_tripod', 51, 63), ('pf_logbench', 43, 62)): h.put(n, x, y)
h.rail(56, 44, 68, 52, gaps=((59, 52), (60, 52)))
for x, y in ((14, 65), (17, 65), (29, 57), (62, 35), (29, 13), (39, 16), (30, 31), (50, 56), (57, 57), (71, 40), (55, 65), (25, 57), (64, 18), (46, 67), (33, 45), (25, 14)): h.tree('tr_oak', x, y)
for x, y in ((66, 34), (60, 36), (70, 32), (74, 37), (66, 40), (59, 42), (55, 43), (38, 45), (30, 44), (26, 43), (13, 45), (10, 50), (48, 34), (54, 33), (61, 46), (67, 50), (61, 51), (64, 32), (66, 6), (64, 1), (66, 11)): h.put('nt_reed1', x, y - 1)
for x, y in ((61, 33), (68, 34), (72, 35), (57, 38), (28, 37), (7, 53)): h.tile('cs_wrock0', (x, y))
L = h.life
L('DUCKLETT', 62, 38, 'swims', path=[(59, 39), (62, 38), (66, 37), (70, 36)], face='left', why='in line, crossing above the colours: first'); L('DUCKLETT', 64, 37, 'swims', path=[(61, 38), (64, 37), (68, 37), (71, 35)], face='left', why='in line: second')
L('DUCKLETT', 67, 37, 'swims', path=[(63, 37), (67, 37), (70, 35), (73, 35)], face='left', why='in line: third'); L('DUCKLETT', 71, 36, 'swims', path=[(68, 36), (71, 36), (73, 34), (76, 33)], face='left', why='in line: last, and always behind')
L('SWANNA', 65, 36, 'sleeps', face='left', why='sitting on the islet, one eye on the line'); L('PSYDUCK', 52, 41, 'swims', path=[(47, 43), (55, 40)], face='left', why='has been in the yellow so long nobody can tell')
L('BIDOOF', 63, 10, 'stands', face='up', why='wants to know who put a grate on its stream'); L('BIDOOF', 63, 7, 'stands', face='right', why='thinking about a dam')
L('SKIDDO', 36, 13, 'walks', path=[(45, 14), (36, 13), (33, 17)], face='right', why='carries wet cloth from the vats to the lines and back all day'); L('SKIDDO', 38, 32, 'stands', face='right', why='was pulling the merchant\'s wagon until the silk came down')
L('MACHOKE', 21, 48, 'stands', face='up', why='beats cloth at the mill; the wheel is stuck, so it is waiting'); L('TIMBURR', 24, 49, 'sleeps', face='left', why='waiting too')
L('WOOLOO', 58, 49, 'grazes', why='in the fold, not shorn yet'); L('WOOLOO', 66, 51, 'grazes', face='left', why='in the fold, not shorn yet'); L('WOOLOO', 60, 47, 'sleeps', why='shorn this morning, worn out by it'); L('MAREEP', 54, 61, 'grazes', face='down', why='has got into the woad, and was told not to')
L('SENTRET', 27, 62, 'stands', face='right', why='up on its tail over the grass, on watch'); L('SENTRET', 29, 63, 'bolts', why='what it is watching over')
L('SMOLIV', 33, 65, 'bolts', why='sitting in the weld'); L('SPINARAK', 22, 13, 'stands', face='down', why='has hung its own line up next to theirs'); L('BUTTERFREE', 60, 5, 'flies', path=[(63, 3), (58, 5), (62, 6)], why='after the white flowers, that no other butterfly wants')

if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
