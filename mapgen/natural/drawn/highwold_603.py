"""The Highwold (603).
What it is: you come up white steps out of a dark wood and there's nothing on top but grass and sky.  The wind has combed all the grass one way, and it goes round the stones, not over them.
The big thing: the wold itself, one great white-edged table of turf standing up out of the trees, and the wind-lines on it, that part for the ring of stones the way a stream does for a rock.
Who lives here: a flock that won't set foot in the ring; Bouffalant, that take all day to cross; birds; and the only tree on the wold, which is a Torterra, asleep.
The small places: the dew-pond and the hollow stone beside it; the shepherd's hut on its wheels; a picnic the wind has got; the piece of the wold that came away, with a nest on it; the caravan yard, where the
turf goes red and it's Ossaria.
0 the woods and the road, 4 the wold, 3 the piece that came away."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(130, 80, '#')
A = lambda *p: d.area('.', *p)
# ---- the table
A((16, 30), (16, 23), (20, 19), (27, 16), (31, 11), (38, 7), (49, 7), (56, 9), (67, 5), (80, 5), (87, 8), (95, 9), (101, 14), (102, 18), (99, 24), (99, 29), (101, 34), (99, 39), (92, 42), (91, 48), (88, 53), (78, 53), (72, 52), (65, 50), (58, 53), (53, 52), (49, 50), (33, 50), (25, 47), (22, 42), (17, 37))
# ---- the ways through the wood
A((-1, 34), (6, 33), (12, 36), (14, 44), (16, 52), (20, 59), (27, 63), (38, 62), (40, 50), (49, 50), (50, 62), (62, 64), (72, 62), (77, 58), (78, 51), (88, 51), (90, 56), (98, 53), (107, 50), (109, 42), (109, 28), (119, 28), (121, 34), (131, 33), (131, 46), (127, 55), (116, 59), (104, 63), (90, 66), (76, 70), (70, 74),
  (70, 81), (59, 81), (57, 73), (44, 73), (31, 74), (30, 81), (19, 81), (18, 70), (12, 61), (9, 52), (5, 46), (-1, 45))
A((109, 14), (113, 9), (120, 9), (125, 15), (125, 22), (120, 29), (111, 29), (108, 22))
# ---- where it goes red
d.area('&', (124, 24), (131, 20), (131, 33), (122, 33), (120, 28)); d.area('&', (127, 55), (131, 46), (131, 66), (112, 66), (116, 59))
# ---- the dew-pond
d.area('~', (27, 21), (32, 21), (35, 23), (36, 26), (34, 29), (30, 30), (26, 29), (24, 26), (25, 23))
# ---- the grass, the way the wind has left it
def lie(k, w, *p): d.run(k, w, *p, on='.')
lie('s', 3, (31, 15), (38, 11), (48, 11), (55, 13)); lie('s', 2, (61, 13), (67, 9), (76, 9), (84, 12), (91, 13)); lie('l', 2, (40, 15), (49, 14), (56, 16), (63, 15)); lie('"', 3, (67, 13), (75, 13), (82, 16), (88, 20), (95, 23))
lie('l', 3, (77, 17), (82, 20), (87, 25), (94, 29)); lie('s', 2, (77, 21), (81, 25), (86, 29), (93, 32)); lie('l', 2, (37, 20), (44, 18), (50, 17)); lie('s', 3, (39, 24), (45, 23), (49, 21), (52, 18)); lie('"', 2, (41, 28), (47, 27), (51, 25))
lie('"', 3, (20, 28), (22, 32), (28, 34), (35, 33), (41, 34)); lie('s', 2, (21, 36), (28, 38), (35, 37)); lie('l', 3, (26, 42), (33, 42), (39, 40))
lie('s', 3, (60, 42), (64, 42), (70, 41), (77, 37), (83, 34), (90, 35)); lie('l', 2, (53, 45), (62, 46), (68, 45)); lie('l', 2, (79, 41), (85, 38), (91, 38), (97, 36)); lie('s', 2, (79, 47), (84, 45), (88, 41))
d.area('p', (24, 30), (28, 31), (34, 30), (34, 32), (26, 33), (23, 32), on='.'); d.area('p', (52, 47), (61, 47), (61, 49), (58, 51), (53, 50), on='.')
# ---- three clouds are going over.  Under them everything's a shade darker
CLOUDS = (((36, 25), (41, 21), (48, 20), (52, 23), (51, 28), (45, 31), (38, 30)), ((79, 12), (86, 9), (94, 12), (97, 17), (92, 22), (84, 21), (78, 17)), ((59, 41), (63, 39), (69, 40), (70, 45), (63, 48), (57, 46)))
for c in CLOUDS: d.area('"', *c, on='sl')
# ---- the Crown Road below, and the two lanes up to the steps
d.run('_', 4, (-3, 40), (8, 40), (12, 46), (14, 54), (19, 62), (24, 69), (24, 83)); d.run('_', 4, (24, 68), (34, 67), (46, 66), (56, 68), (65, 71), (65, 83)); d.run('_', 4, (60, 69), (72, 66), (82, 61), (94, 60), (104, 57), (110, 50), (116, 43), (120, 40), (123, 40))
d.run('_', 4, (44, 51), (44, 66)); d.run('_', 4, (82, 54), (82, 61))
d.area('+', (114, 44), (127, 44), (127, 54), (117, 56), (113, 52), on='.'); d.run('+', 4, (124, 40), (133, 40)); d.area('+', (121, 41), (125, 41), (125, 45), (121, 45), on='.'); d.area('r', (126, 43), (130, 43), (130, 50), (127, 50), on='.'); d.area('r', (113, 53), (117, 56), (125, 54), (126, 56), (116, 59), (110, 58), on='.'); d.area('r', (124, 32), (130, 32), (130, 37), (125, 37), on='.')
# ---- rough grass along the bottom of the wood, both sides of the road, and at the feet of the steps; and on the piece that came away
W = lambda *p: d.area('"', *p, on='.')
W((-1, 34), (6, 33), (5, 36), (-1, 37)); W((-1, 43), (7, 43), (8, 47), (-1, 45)); W((9, 50), (12, 50), (16, 60), (12, 60)); W((26, 62), (37, 61), (38, 64), (27, 65)); W((28, 70), (40, 70), (38, 74), (30, 76), (28, 74)); W((48, 70), (57, 71), (59, 78), (55, 74), (47, 74)); W((38, 53), (41, 52), (41, 62), (37, 62))
W((47, 52), (50, 52), (51, 62), (60, 65), (47, 64)); W((62, 63), (71, 62), (68, 65), (62, 66)); W((78, 56), (80, 56), (80, 60), (74, 63)); W((85, 54), (90, 55), (88, 58), (85, 58)); W((87, 64), (99, 62), (108, 61), (104, 64), (90, 67), (78, 70)); W((67, 73), (73, 71), (70, 80), (67, 80)); W((19, 72), (21, 72), (21, 80), (18, 80))
W((109, 30), (113, 29), (113, 40), (109, 44)); W((118, 28), (120, 32), (120, 36), (117, 34)); W((99, 53), (106, 50), (103, 55), (99, 57)); d.area('s', (112, 15), (116, 12), (120, 14), (120, 16), (115, 16), (114, 20), (112, 21), on='.')
for x, y in ((38, 22), (50, 21), (79, 11)): d.g[y, x] = '.'                                                              # odd ends
COVER = d.text()
KEY = dict(l='tg_lime', r='tg_rust', p='tg_pink')
h = Sketch(130, 80, 53, rock('chalk'), "0-79| 0", COVER.replace('s*', 'z*'), dict(KEY, z='tg_straw'), wood=['tr_oak2'], wood2={'&': ['x_tree_dry']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation'), ('patch', 'E_floorpatch_')], steps='chalk')
# ---- the edge of it: two lines and two more.  Close at the steps; apart at the west end, under the two headlands and up the east side, where trees have got in between
mass(h, 0, 2, (13, 30), (13, 23), (17, 17), (24, 15), (28, 10), (36, 6), (48, 6), (56, 8), (66, 4), (80, 4), (88, 7), (96, 7), (103, 12), (105, 18), (101, 24), (101, 29), (104, 34), (102, 41), (95, 45), (94, 50), (89, 54), (78, 54), (72, 54), (66, 54), (60, 57), (52, 56), (49, 51), (38, 51), (35, 54), (27, 54), (20, 49), (18, 42), (13, 37))
mass(h, 2, 2, (17, 29), (17, 24), (20, 20), (27, 17), (31, 12), (38, 8), (49, 8), (56, 10), (67, 6), (80, 6), (87, 9), (95, 10), (100, 14), (101, 18), (98, 24), (98, 29), (100, 34), (98, 38), (91, 41), (90, 47), (87, 52), (79, 52), (73, 52), (65, 49), (58, 52), (53, 51), (49, 49), (38, 49), (33, 49), (26, 46), (23, 41), (18, 36))
mass(h, 0, 3, (110, 14), (113, 10), (120, 10), (124, 15), (124, 22), (120, 28), (112, 28), (109, 22))
h.wild |= (h.ht == 2) & (h.c != '~'); h.wild &= h.ht < 3; h.ridges = True; h.settle()
h.keep(603, (54, 18, 74, 37), (52, 32, 54, 35), (62, 37, 66, 38))
h.last = [(74, 35, 0), (74, 36, 0), (74, 37, 0), (54, 18, 0)]                                                          # half a tree and one bush that were left standing in the corners of the old paving
h.flight(42, 47, 4, 4, 'chalk'); h.flight(80, 50, 4, 4, 'chalk'); h.flight(114, 25, 3, 3, 'chalk')
for c in CLOUDS: h.shade(c)
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def bloom(k, *at): h.tile((4939, 4941, 5639)[k], *at)
put(('pf_signpost', 6, 36), ('pf_signpost', 28, 72), ('pf_signpost', 61, 73), ('pf_signpost', 122, 36), ('pf_barricade', 2, 36), ('pf_barricade', 2, 42))
# ---- the hollow stone at the top of the pond
put(('x_boulder_grey', 29, 19)); bloom(0, (28, 20), (31, 20)); bloom(1, (31, 19))
# ---- the shepherd: his hut on its wheels, out of the wind as far as anything is, and hurdles for the ones that can't be trusted
put(('wr_supply', 56, 39), ('hb_barrel2', 58, 39), ('nt_log', 54, 40)); h.rail(44, 41, 50, 45, gaps=((47, 45), (48, 45)))
# ---- the picnic.  It started here
for n, x, y in (('nw', 71, 43), ('ne', 72, 43), ('sw', 71, 44), ('se', 72, 44)): h.tile('mn_rugR_' + n, (x, y))
h.tile('wr_sacks', (80, 43)); h.tile('mn_tea', (76, 45))
# ---- a seat with nothing in front of it but the edge
put(('pf_stonebench', 56, 47), ('pf_stonebench', 26, 34))
# ---- the piece that came away
h.tile('cv_nest', (117, 17))
# ---- what the edge has dropped
put(('x_boulder_grey', 94, 54), ('x_boulder_grey', 97, 53), ('x_boulder_grey', 98, 56), ('x_boulder_grey', 91, 55), ('x_boulder_grey', 38, 51), ('x_boulder_grey', 112, 30), ('x_boulder_grey', 118, 29))
# ---- the caravan yard
put(('wr_tent_bone', 116, 44), ('wr_tent_bone', 120, 45), ('wr_bonecart', 122, 50), ('pf_wagon', 113, 53), ('sh_campfire', 116, 51), ('pf_well', 109, 42), ('hb_barrel2', 115, 47), ('pf_whalebone', 127, 36), ('pf_whalebone', 127, 42), ('wr_sacks', 124, 51))
# ---- the road below: a stone and a lamp at the fork, and trees that have stepped out of the wood on their own
put(('pf_roadstone', 28, 63), ('pf_wlamp', 47, 61)); [h.tree('tr_oak2', x, y) for x, y in ((39, 55), (48, 57), (13, 47), (76, 68), (92, 65), (52, 71), (19, 74), (111, 34))]
# ---- who lives here
L = h.life
for x, y in ((51, 23), (50, 27), (52, 30), (50, 33)): L('MAREEP', x, y, 'stands', face='right', why='has come right up to the edge of the paving, and that is as far as it goes')
L('AMPHAROS', 47, 34, 'stands', face='right', why='the one they follow home; it lights up when it is time')
L('MAREEP', 37, 24, 'stands', face='left', why="one of Colm's, drinking"); L('MAREEP', 32, 31, 'stands', face='up', why="one of Colm's, drinking"); L('MAREEP', 25, 31, 'grazes', why="one of Colm's; came with the others and has forgotten why")
L('MAREEP', 46, 43, 'sleeps', why='is in the pen because it walks off edges'); L('MAREEP', 49, 43, 'stands', face='down', why='is in the pen for the same reason')
L('BOLTUND', 42, 37, 'walks', path=((42, 31),), face='up', why='keeps the flock from going back to the pond')
for x, y, w in ((78, 31, 'goes first'), (81, 30, 'goes second'), (84, 31, 'goes third')): L('BOUFFALANT', x, y, 'walks', path=((x - 2, y),), face='left', why=w + ': they have been crossing the wold since this morning, and they will be done by dark')
L('BOUFFALANT', 90, 27, 'sleeps', why='has stopped for a while')
L('TORTERRA', 78, 27, 'sleeps', why='came up here before the shepherd was born and went to sleep in the lee of the stones; it is the only tree on the wold')
L('FLETCHLING', 77, 25, 'flies', path=((79, 25), (80, 27), (77, 28)), face='right', why='has a nest in the tree'); L('FLETCHLING', 80, 28, 'stands', face='left', why='has a nest in it too')
L('ALTARIA', 88, 15, 'flies', path=((94, 17), (90, 20), (83, 17)), face='right', why='goes along under a cloud, and it is hard to say which of them is casting the shadow')
L('SWABLU', 46, 22, 'flies', path=((50, 25), (45, 28), (40, 26)), face='right', why='is practising being a cloud'); L('SWABLU', 42, 24, 'flies', path=((47, 23), (49, 27), (43, 28)), face='right', why='the same'); L('SWABLU', 63, 43, 'flies', path=((67, 44), (62, 46)), face='right', why='the same, on its own')
L('STARLY', 33, 40, 'flies', path=((33, 34),), face='up', why='goes straight up out of the grass, singing, and drops back into it'); L('STARLY', 91, 37, 'flies', path=((91, 30),), face='up', why='the same, at the other end')
L('GOSSIFLEUR', 40, 21, 'stands', face='right', why='stands in the line of the grass and leans the way it leans'); L('GOSSIFLEUR', 43, 20, 'stands', face='right', why='the same'); L('ELDEGOSS', 47, 18, 'stands', face='right', why='lets a bit of itself go in every gust')
L('WHIMSICOTT', 60, 11, 'flies', path=((70, 10), (80, 11), (90, 14)), face='right', why='gets on the wind at one end and off it at the other')
L('LINOONE', 81, 44, 'stands', face='left', why='has found the picnic, or most of it')
L('CORVIKNIGHT', 117, 16, 'stands', face='down', why='has a nest on the piece that came away, since nobody goes there')
L('CORVISQUIRE', 119, 19, 'stands', face='left', why='is too big for the nest and has not been told')
L('CRUSTLE', 100, 55, 'sleeps', why='has a piece of the edge on its back'); L('DWEBBLE', 101, 53, 'grazes', why='is trying them for size')
L('MORELULL', 56, 63, 'stands', why='comes out at the foot of the wood, where it is dark enough'); L('MORELULL', 58, 64, 'stands', why='the same'); L('SHIINOTIC', 53, 63, 'stands', why='shows people where the edge of the road is')
L('STANTLER', 30, 71, 'walks', path=((30, 63),), face='up', why='crosses the road here every evening'); L('STANTLER', 33, 72, 'stands', face='up', why='waits to see that the first one got over')
L('CAMERUPT', 125, 47, 'sleeps', why='pulls the bone-sled, and will not go on grass'); L('NUMEL', 125, 49, 'grazes', why='is learning to'); L('TRAPINCH', 118, 54, 'stands', face='up', why='came in on somebody\'s boots')
L('MUDBRAY', 112, 55, 'stands', face='right', why='pulls the ox-cart from the Elowen side, and has seen the Camerupt')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
