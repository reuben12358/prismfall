"""Duneholt, the Elector's Palace: the Courtyard of the Sun (205).  The idea: he has the only lawn in Ossaria, and he's never home to walk on it.
The big thing: the garden.  Everything else in the city is sand, stone and shade; you come up one step from the palace road and it's green.  It was laid out with a ruler round a mosaic of the sun, two of everything, and the cliff
stands round it on three sides so that nobody has to see it who wasn't asked.
Where the water is: here, all of it.  The palace has a spring of its own.  It comes out of the terrace wall by two little doors into two long pools, and there are two fountains upstairs that have never been turned off.
Who's here: ornaments.  Magikarp in one pool, a Milotic by herself in the other, three Sunflora keeping an eye on the sun, a Ninetales under the blossom that came with the house, a Roselia counting what's left of the roses.  And the
Elector's Furfrou at the door, clipped last spring, waiting.  Outside the gate there's a Mudbray with two empty barrels.
Small places: the pair of wells in the wall.  The rose bed, half of it stumps.  The colonnade, with one column down and nobody sent to put it up.  The sledge at the bottom of the steps.
Two of everything is the point here, so what isn't in twos is what to look at.  0 the palace road, 1 the garden, 4 the terrace, 5 and up the cliff."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high.  0 the palace road, level with the top of the Bazaar; 1 the garden; 4 the terrace in front of the doors; 5 and up the cliff the palace is cut out of
U = Canvas(40, 34, '0')
e = lambda k, *p: U.area(k, *p)
e('1', (-2, -2), (42, -2), (42, 36), (23, 36), (23, 32), (-2, 32))
e('2', (-2, -2), (42, -2), (42, 36), (24, 36), (24, 31), (37, 31), (37, 20), (36, 18), (29, 18), (29, 17), (11, 17), (11, 18), (4, 18), (3, 20), (3, 31), (-2, 31))
e('3', (-2, -2), (42, -2), (42, 30), (38, 30), (38, 20), (37, 18), (36, 17), (29, 17), (29, 16), (11, 16), (11, 17), (4, 17), (2, 19), (2, 30), (-2, 30))
e('4', (-2, -2), (42, -2), (42, 29), (39, 29), (39, 19), (36, 16), (29, 16), (29, 15), (11, 15), (11, 16), (4, 16), (1, 19), (1, 29), (-2, 29))
e('5', (-2, -2), (42, -2), (42, 20), (38, 18), (36, 15), (36, 11), (34, 10), (31, 9), (8, 9), (5, 10), (3, 11), (3, 15), (1, 18), (-2, 20)); e('6', (-2, -2), (42, -2), (42, 16), (38, 14), (37, 11), (35, 9), (31, 8), (8, 8), (4, 9), (2, 11), (2, 14), (0, 16), (-2, 17))
e('7', (-2, -2), (42, -2), (42, 13), (39, 12), (38, 10), (36, 8), (30, 7), (9, 7), (3, 8), (1, 10), (1, 12), (-2, 14)); e('8', (-2, -2), (42, -2), (42, 10), (39, 9), (36, 7), (30, 6), (10, 6), (3, 7), (0, 9), (-2, 11)); e('9', (-2, -2), (42, -2), (42, 5), (37, 5), (31, 4), (28, 2), (12, 2), (9, 4), (4, 5), (-2, 7))
hts = U.g.astype(int)
# ---- what lies on it: ` is lawn
d = Canvas(40, 34, '.')
d.area('`', (3, 18), (10, 18), (10, 17), (30, 17), (30, 18), (36, 18), (37, 20), (37, 31), (24, 31), (23, 32), (3, 32))
Q = lambda *p: d.area('_', *p)
Q((5, 9), (35, 9), (35, 15), (29, 15), (29, 14), (11, 14), (11, 15), (5, 15)); Q((12, 17), (28, 17), (28, 19), (26, 19), (26, 27), (14, 27), (14, 19), (12, 19)); Q((4, 27), (34, 27), (34, 29), (22, 29), (22, 32), (18, 32), (18, 29), (4, 29)); Q((-2, 32), (23, 32), (23, 36), (-2, 36))
d.area('.', (18, 21), (23, 21), (23, 26), (18, 26))                                                                                                                      # the sun
d.area('~', (9, 18), (11, 18), (11, 20), (14, 20), (14, 26), (9, 26)); d.area('~', (29, 18), (31, 18), (31, 26), (26, 26), (26, 20), (29, 20))                               # two springs out of the terrace wall, two pools
d.area('#', (28, 31), (28, 30), (33, 30), (33, 28.6), (35, 28), (35, 25), (42, 24), (42, 31))
COVER = d.text(); DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
KEY = dict(w=4941)
h = Sketch(40, 34, 56, rock('sand'), '0-33| 0', COVER, KEY, wood=['nt_olive'], water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('street', 'warm')], steps='chalk', shade='g', ground=DIRT)
h.ht = hts; h.settle(); h.rocky |= (h.ht >= 5) | h.box(24, 31, 39, 33)
h.flight(17, 14, 6, 3, 'chalk'); h.flight(18, 31, 4, 1, 'chalk')
h.house('lb_council', 20, 8)                                                                       # stands in for the palace till Gemini's is here; columns 14 to 25, rows 1 to 8, are left for it
for x in (9, 10, 29, 30): h.mouth(x, 17)                                                             # where the spring comes out
put = lambda *q: [h.put(n, x, y) for n, x, y in q]
put(('pf_fountain', 5, 9), ('pf_fountain', 30, 9), ('lm_sun', 18, 21), ('pf_beacon', 15, 11), ('pf_beacon', 23, 11), ('wr_ban_bone', 13, 9), ('wr_ban_bone', 26, 9),
    ('lm_pillar', 10, 7), ('lm_pillar', 12, 7), ('lm_pillar', 27, 7), ('nr_col', 29, 8), ('nr_colfall', 27, 12),
    ('lm_tree', 15, 18), ('lm_tree', 23, 18), ('lm_tree', 15, 24), ('lm_tree', 23, 24), ('pf_stonebench', 6, 25), ('pf_stonebench', 32, 25), ('pf_signpost', 14, 28),
    ('nt_azalea0', 32, 19), ('nt_azalea1', 34, 19), ('nt_azalea2', 32, 22), ('nt_azalea0', 25, 29), ('nt_lily', 9, 22), ('nt_lily', 12, 24), ('nt_lily', 27, 21),
    ('pf_sledge', 8, 32), ('hb_barrel', 6, 31), ('hb_barrel', 7, 31), ('fw_brazier', 17, 29), ('fw_brazier', 22, 29), ('mn_palm_big', 12, 11), ('mn_palm_big', 3, 11))
h.tile('mn_deadplant', (34, 22), (34, 23), (32, 24), (33, 24)); h.tile('hb_glint0', (12, 21), (28, 24)); h.tile('hb_glint2', (10, 25), (30, 22))
for x0, x1, y in ((3, 13, 30), (15, 16, 30), (23, 27, 30)):                                          # the hedge along the wall
    for x in range(x0, x1 + 1): h.tile(h.hedge[0 if x == x0 else 2 if x == x1 else 1], (x, y))
for n, x, y in (('nt_blossom', 3, 19), ('nt_blossom', 6, 21), ('nt_blossom', 3, 24), ('nt_lime', 33, 27)): h.tree(n, x, y)
L = h.life
L('FURFROU', 18, 10, 'stands', face='up', why='the Elector\'s.  Clipped last spring, and sits facing the door'); L('ARCANINE', 24, 10, 'sleeps', face='left', why='came with the second guard, who isn\'t allowed to sit down')
L('MAGIKARP', 11, 22, 'swims', path=[(13, 25), (10, 24), (9, 20)], face='left', why='kept for the colour'); L('MAGIKARP', 12, 24, 'swims', path=[(10, 21), (12, 20)], face='right', why='kept for the colour'); L('MAGIKARP', 10, 19, 'swims', path=[(10, 25), (13, 22)], face='down', why='kept for the colour')
L('MILOTIC', 28, 23, 'swims', path=[(27, 25), (29, 20), (30, 19), (30, 24)], face='left', why='a present from somebody who wanted a drilling licence')
L('SUNFLORA', 23, 21, 'stands', face='left', why='keeping an eye on the sun, second shift'); L('SUNFLORA', 23, 22, 'stands', face='left', why='keeping an eye on the sun'); L('SUNFLORA', 23, 23, 'stands', face='left', why='keeping an eye on the sun, the one that nods off')
L('NINETALES', 6, 24, 'sleeps', face='right', why='under the blossom.  Came with the house, and nobody knows how long ago'); L('ROSELIA', 35, 23, 'stands', face='left', why='counting what\'s left')
L('CUTIEFLY', 33, 18, 'flies', path=[(35, 22), (25, 29), (31, 24)], face='down', why='there are fewer roses than there were'); L('TROPIUS', 29, 29, 'grazes', face='right', why='shades the grove, and eats it')
L('MUDBRAY', 10, 32, 'stands', face='right', why='two empty barrels, every morning, and every morning the answer\'s no')
h.put('hg85', 32, 30); h.put('dp100', 37, 30); h.tree('nt_olive', 30, 28)                        # the roofs of the two houses up on the rock: the Terrace Bazaar (200) has the rest of them, from its top row down, at (36, -4) and (41, -4).  Move one and you move the other (Marl)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
