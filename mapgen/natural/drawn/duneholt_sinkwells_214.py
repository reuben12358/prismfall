"""Duneholt, the Sinkwells (214).  The idea: a street that's in three pieces.  It's up here, and then it's down there, and then it carries on past the hole as if nothing had happened.
The big thing: the tear.  An old tunnel used to bring the water out here from the Great Well, with a shaft down to it every twenty steps.  The company's drill pulled the water down, the tunnel had nothing to stand on, and one night the
roof went, from the east wall to the bottom corner.  The shafts are still in their line along the floor of it, only they're pits now, and there's water in one.
Where the water is: at the bottom of the middle hole, going.
Who's here: people who haven't gone yet, and their Pokemon.  A Mudsdale that still turns up to carry, Machop and Timburr shoring the lip, a Chansey at the shade-post with two who stood in the sun too long, a Mimikyu nobody has asked
about in the house that went down, Trapinch, who think all this was done for them.
Small places: the house at the bottom, with its lamp and its line of washing.  The dwelling two steps from the edge, propped with a mine frame.  The boarded one.  The shade-post.  The road closed on the far side.
4 the streets as they were, 2 the floor of the tear, 0 the bottoms of the shafts, 5 and 6 the rock.
What it's built of: whatever the last people left.  Lime on the one that leans, a yellow cloth nobody's come back for on the one that's boarded up, and a yard of hurdles round the carrier's shed.
Nobody else has: the ochre house, two steps lower than it was built."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high.  settle() lets each drop down a line at a time
U = Canvas(40, 30, '4')
e = lambda k, *p: U.area(k, *p)
e('5', (-2, -2), (17, -2), (17, 2), (5, 2), (4, 4), (2, 6), (2, 15), (3, 18), (3, 20), (2, 21), (2, 32), (-2, 32)); e('6', (-2, 1), (3, 1), (3, 3), (1, 5), (1, 32), (-2, 32))
e('5', (42, 2), (39, 2), (39, 9), (38, 11), (38, 27), (36, 29), (22, 29), (22, 32), (42, 32)); e('6', (42, 8), (39.4, 10), (39, 12), (39, 32), (42, 32)); e('5', (12, 32), (12, 29), (18, 29), (18, 32))
e('2', (36, 14), (34, 15), (30, 15), (28, 14), (24, 14), (24, 15), (14, 15), (12, 17), (10, 17), (10, 20), (9, 22), (5, 22), (4, 24), (4, 28), (12, 28), (14, 27), (17, 26), (22, 26), (24, 25), (30, 25), (32, 23), (36, 22))      # the tear
e('1', (30, 16), (34, 16), (35, 18), (34, 20), (30, 20), (28.6, 18)); e('1', (7, 23), (10, 23), (11, 25), (10, 27), (6, 27), (6, 25)); e('1', (18, 20), (22, 20), (22, 21), (24, 21), (25, 23), (24, 25), (17, 25), (16, 23), (17, 21))
e('0', (18, 21), (22, 21), (22, 22), (24, 22), (24, 24), (17, 24), (17, 22), (18, 22)); e('0', (31, 17), (33, 17), (34, 18), (34, 19), (31, 19), (30, 18)); e('0', (7, 24), (10, 24), (10, 26), (7, 26))            # the shafts, in their old line
hts = U.g.astype(int)
# ---- what lies on it
d = Canvas(40, 30, '.')
Q = lambda *p: d.area('_', *p)
Q((18, -2), (42, -2), (42, 1), (36, 1), (36, 8), (37, 10), (37, 13), (33, 13), (33, 12), (22, 12), (22, 13), (18, 13), (18, 12), (11, 12), (9, 13), (8, 15), (3, 15), (3, 11), (5, 10), (18, 10)); d.area('.', (22, 1), (33, 1), (33, 10), (22, 10))
Q((18, 15), (22, 15), (22, 17), (21, 18), (21, 19), (19, 19), (18, 18)); Q((11, 20), (15, 20), (15, 21), (13, 22), (11, 22)); Q((18, 28), (21, 28), (25, 27), (33, 26), (34, 24), (38, 24), (38, 27), (36, 29), (22, 29), (22, 32), (18, 32))      # the same streets: down there, and on the far side
for y, x in np.argwhere(U.g == '0'):
    if 14 < x < 26: d.g[y, x] = '~'
d.area('w', (3, 16), (5, 16), (5, 19), (3, 20)); d.area('w', (33, 23), (37, 23), (37, 24), (33, 24))
COVER = d.text(); DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
KEY = dict(w='tg_straw')
h = Sketch(40, 30, 56, rock('sand'), '0-29| 0', COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('street', 'warm')], steps='sand', shade='e', hedge='dry', ground=DIRT)
h.ht = hts; h.settle(); h.wet &= h.ht == 0; h.rocky |= h.ht >= 5
h.flight(18, 13, 4, 2, 'red'); h.flight(26, 25, 2, 2, 'red')
for y, x in np.argwhere(h.ht == 0):
    if not 14 < x < 26: h.raws.append((0, int(x), int(y), K.P1('E_floorpatch_00')))                 # the dry ones: mud, and then not even mud
put = lambda *q: [h.put(n, x, y) for n, x, y in q]
h.house('dp99', 7, 9); h.house('td0', 29, 10); h.house('hg85', 10, 18); h.house('td6', 12, 5); h.knock = [(7, 9), (29, 10)]                                                                          # still above it; the carrier's shed; the one that went down; the one they've boarded up
put(('pf_signpost', 16, 5), ('wr_well', 15, 18), ('wr_well', 24, 18), ('wr_well', 5, 17),
    ('cv_frame', 10, 7), ('cv_frame', 23, 12), ('cv_frame', 27, 12), ('nt_log', 24, 9), ('hb_crates4', 23, 5),                              # the mason's timbers
    ('pf_barricade', 13, 6), ('hb_boxes2', 4, 7), ('hb_barrel', 26, 9), ('hb_keg', 33, 9),
    ('hb_washline', 14, 15), ('mn_deadplant', 14, 19),                   # her line, her lamp, her plant
    ('wr_tent_w', 36, 1), ('pf_p_awning', 36, 6), ('hb_barrel2', 38, 6), ('pf_barricade', 33, 12), ('pf_barricade', 35, 12),
    ('pf_barricade', 18, 28), ('pf_barricade', 20, 28), ('pf_barricade', 35, 24), ('pf_lantern', 22, 26), ('pf_lantern', 17, 8), ('x_boulder_sandstone', 28, 20), ('x_boulder_sandstone', 34, 20),
    ('pf_sledge', 22, 18), ('hb_keg', 22, 17), ('hb_barrel', 24, 14), ('pf_lantern', 6, 12))
h.tile('cv_hole', (4, 13))
for n, x, y in (('x_dead_bone', 23, 3), ('x_dead_bone', 11, 23), ('x_dead_bone', 31, 20)): h.tree(n, x, y)
for n, *at in (('wr_bones0', (8, 25)), ('wr_bones1', (32, 18)), ('wr_rut0', (17, 18), (24, 16)), ('wr_rut1', (16, 19), (22, 16))): h.tile(n, *at)
L = h.life
L('MUDSDALE', 24, 16, 'stands', face='left', why='still turns up to carry, every morning; there is less to carry every morning')
L('CHANSEY', 35, 5, 'stands', face='right', why='on duty at the shade-post'); L('PSYDUCK', 36, 7, 'sleeps', face='down', why='stood in the sun too long'); L('SKWOVET', 37, 7, 'sleeps', face='left', why='stood in the sun too long as well')
L('MACHOP', 26, 14, 'stands', face='up', why='holding the frame up while the mason knocks the wedges in'); L('TIMBURR', 24, 11, 'stands', face='right', why='passes him the timber')
L('LILLIPUP', 13, 8, 'stands', face='up', why='its people went last month and it is still at the door')
L('MIMIKYU', 11, 20, 'stands', face='down', why='somebody has moved into the house that went down')
L('TRAPINCH', 8, 25, 'stands', face='right', why='thinks this was all done for it'); L('TRAPINCH', 32, 18, 'sleeps', face='left', why='thinks this was all done for it')
L('WHISCASH', 19, 23, 'swims', path=[(22, 23), (19, 22)], face='right', why='has lived in the tunnel for longer than there has been a street over it')
L('GEODUDE', 29, 23, 'stands', face='left', why='used to be part of the ceiling'); L('EKANS', 4, 17, 'bolts', face='right', why='in the dry grass behind the well')
L('ZUBAT', 9, 23, 'flies', path=[(20, 20), (32, 17), (20, 24)], face='right', why='up and down the tear, looking for the dark')
L('VULLABY', 28, 5, 'flies', path=[(20, 3), (12, 1), (24, 9)], face='left', why='has noticed that people are leaving')
h.raws += [(1, x, 0, 27489) for x in range(0, 16)] + [(1, 16, 0, 27490)] + [(2, x, 0, 505) for x in range(0, 17)]                         # the low ground behind it is the Quarter's; and solid (505), because across an edge the game doesn't mind which way a rim faces
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
