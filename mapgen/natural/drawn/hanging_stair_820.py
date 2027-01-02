"""The Hanging Stair (820).  The idea: you're going down a wall.  Four ledges, one under another, with houses and washing on them, and what Zenith pours away goes down the wall with you: over one
ledge, across the next in a gutter, under your feet, over the edge again, and out the bottom on the far side from where it came in.  0 the foot, 4, 8 and 12 the ledges.
WHAT IT IS BUILT OF.  Blocks.  Zenith put up housing for the lift crews the way it puts up anything it won't have to look at: one grey box, flat on top, poured where it stood.  When a crew had children they poured another and set it on the
roof of the first, and when they ran out of ledge they went up the wall, so every pile's leaning on the rock and everybody's yard is somebody's ceiling.  That's the washing you can see.  Further down nobody was pouring anything: a
sheet of roofing with a slope on it so the rain goes next door.  At the bottom it's tents.  The two white towers at the foot are older than all of it: the harbour wall's, same as the ones out in the water.
NOBODY ELSE HAS the Pile, three boxes high by the top stair.  Over it are the staff flats, with their windows out.  The glass came down the day the cages stopped.  There's a light on in none of them.
(This is the cliff under Zenith, not Cragholm's road: it's built off lowlight.png, and nothing of Cragholm's is on it.)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 72, '#'); R = lambda *p: d.area('.', *p)
R((25, -1), (46, -1), (53, 3), (53, 8), (47, 11), (25, 12), (23, 5))
R((9, 16), (16, 14), (28, 14), (48, 13), (56, 11), (64, 14), (66, 20), (64, 27), (44, 28), (30, 29), (12, 29), (8, 26))
R((14, 32), (28, 32), (44, 31), (62, 30), (66, 32), (72, 33), (72, 41), (67, 43), (67, 48), (60, 51), (50, 50), (42, 46), (28, 45), (18, 43), (13, 38))
R((9, 50), (18, 47), (40, 48), (50, 51), (62, 54), (67, 58), (67, 65), (57, 68), (48, 67), (46, 73), (30, 73), (28, 68), (19, 67), (9, 65), (7, 57))
# ---- the gutter
d.run('~', 4, (28, -3), (28, 15), (26, 18), (22, 23), (21, 26), (21, 34), (23, 39), (30, 42), (42, 42), (50, 43), (53, 45), (53, 55), (57, 59), (64, 62), (76, 64), off='')
# ---- the road
d.run('_', 5, (36, -3), (36, 14), (37, 18), (48, 20), (58, 21), (58, 26), off='~'); d.run('_', 3, (36, 19), (30, 19), (18, 19), (14, 20), off='~'); d.run('_', 4, (58, 28), (57, 33), (49, 36), (40, 37), (36, 40), (36, 48), (35, 55), (38, 64), off='~'); d.run('_', 5, (56, 35), (64, 37), (75, 37), off='~')
d.run('_', 3, (35, 57), (24, 56), (14, 59), off='~'); d.run('_', 2, (26, 55), (11, 55), off='~'); d.run('_', 3, (37, 61), (44, 60), (50, 62), off='~'); d.area('_', (36, 62), (40, 62), (45, 68), (45, 73), (32, 73), (32, 68), on='.')
G = lambda k, *p: d.area(k, *p, on='.')
G('b', (40, 0), (47, 0), (52, 4), (52, 8), (46, 9), (40, 8)); G('v', (9, 21), (18, 21), (18, 26), (12, 28), (9, 26)); G('b', (28, 22), (44, 21), (45, 26), (30, 27), (26, 25)); G('v', (52, 13), (56, 12), (63, 15), (64, 20), (56, 18), (52, 17)); G('b', (47, 23), (54, 24), (54, 26), (47, 26))
G('v', (25, 33), (42, 32), (44, 34), (36, 36), (27, 36)); G('b', (15, 33), (18, 33), (19, 39), (16, 40)); G('v', (55, 41), (66, 42), (66, 48), (59, 50), (56, 46)); G('b', (40, 39), (52, 39), (58, 40), (52, 43), (42, 41)); G('b', (24, 42), (32, 43), (32, 44), (24, 44))
G('v', (9, 51), (18, 48), (30, 49), (30, 52), (16, 55), (9, 56)); G('b', (12, 61), (24, 59), (30, 61), (28, 66), (18, 66), (11, 64)); G('v', (40, 50), (49, 52), (50, 57), (42, 58)); G('b', (46, 64), (56, 62), (66, 65), (57, 67), (48, 66)); G('b', (57, 54), (64, 56), (66, 59), (60, 58))
COVER = d.text()
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(72, 72, 60, rock('slate'), "0-71| 0", COVER, KEY, wood=['x_pine_night', 'x_tree_night', 'x_pine_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='slate', shade='n', hedge='night', ground=G4)
for i in range(4):
    edge(h, 12 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 13, 0), (12, 12, 0), (18, 11, 0), (23, 10, 0), (48, 9, 1), (55, 7, 1))])
    edge(h, 8 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 26, 0), (10, 28, -1), (32, 27, 0), (46, 26, 0), (65, 23, 1))])
    edge(h, 4 - i, *[(max(0, x + s * i), y + i + (2 if i > 1 and x > 45 else 0)) for x, y, s in ((0, 41, 0), (14, 43, 0), (22, 44, 0), (42, 45, -1), (47, 47, -1), (61, 48, -1))])
h.wild &= h.ht % 4 == 0; h.ridges = True; h.settle(); h.wet &= h.c == '~'
h.flight(34, 10, 5, 4, 'slate'); h.flight(56, 26, 5, 4, 'slate'); h.flight(34, 44, 4, 4, 'slate')
h.planks(21, 17, 29, 20, 'pier'); h.planks(34, 38, 37, 43, 'pier')
for n, x, y in (('ap_flatsruin', 53, 0), ('ap_brickb', 42, 1),                                           # top left corners.  Zenith's end: the staff flats, and the lift office with its doors boarded
                ('hg110', 47, 5), ('hg111', 45, 9), ('hg113', 50, 9), ('hg112', 42, 13), ('hg110', 48, 13), ('hg113', 52, 13),       # the Pile: three on the ledge, two on those, and one on those, which comes out at the top, by the road
                ('hg110', 9, 13), ('dp39', 30, 13), ('dp39', 61, 15),                                  # the winch tower, with the winch on its roof; a lean-to by the gutter; whoever watches the second stair
                ('hg111', 30, 22), ('hg110', 27, 26), ('hg112', 31, 26), ('hg113', 25, 30),            # the lift crew's pile: you can get from the noodles to the lift over it, if you're a Meowth
                ('hg111', 47, 26), ('hg110', 51, 25), ('dp72', 45, 30),                                # the blue roof's the winding house, the one thing here anybody painted
                ('hg113', 64, 26), ('dp39', 63, 30), ('hg111', 13, 28), ('hg112', 12, 32),
                ('hg111', 13, 41), ('hg113', 9, 45), ('hg110', 15, 45), ('hg112', 11, 49), ('hg111', 17, 49), ('dp39', 22, 49),      # the last pile
                ('ap_brickv', 41, 49), ('hg111', 46, 50), ('hg110', 62, 50), ('dp39', 59, 54),         # the Hollow's sick-house, boarded at the front because you go in at the back; the sheds by the gutter
                ('stw_tower_round', 29, 64), ('stw_tower_round', 46, 64)): h.put(n, x, y)
h.put('hb_crane', 10, 10); h.put('pf_p_laundry', 42, 12); h.put('pf_p_laundry', 55, 12); h.put('pf_p_laundry', 32, 21); h.put('pf_p_laundry', 51, 24); h.put('pf_p_laundry', 10, 44)        # on the roofs
h.knock = [(x + K.STAMPS[n]['door'][0], y + K.STAMPS[n]['door'][1]) for _, _, _, n, x, y in [i for i in h.items if i[2] == 'stamp'] if K.STAMPS[n].get('door')]
for n, x, y in (('lm_arclamp', 33, 5), ('lm_arclamp', 39, 5), ('pf_signpost', 39, 8), ('pf_signpost', 15, 24), ('hb_crane', 17, 21), ('lm_lift', 40, 34), ('lm_lift', 33, 32), ('fw_brazier', 54, 24), ('fw_brazier', 62, 24), ('fw_brazier', 33, 36) if 0 else ('fw_brazier', 38, 42), ('fw_brazier', 32, 43), ('hb_washline', 37, 22), ('hb_washline', 50, 38), ('hb_washline', 60, 39), ('hb_washline', 14, 61), ('hb_washline', 48, 58), ('hb_crates4', 30, 9), ('hb_boxes', 61, 42), ('hb_boxes', 42, 21) if 0 else ('hb_boxes', 41, 24), ('hb_barrel2', 63, 26), ('hb_barrel2', 28, 38), ('lm_noodles', 40, 16), ('lm_noodles', 56, 39),
                ('sh_campfire', 27, 60), ('lm_arclamp', 39, 15), ('lm_arclamp', 58, 15), ('lm_arclamp', 43, 36), ('lm_arclamp', 53, 30), ('lm_arclamp', 61, 30), ('lm_arclamp', 33, 50), ('lm_arclamp', 38, 50), ('lm_arclamp', 32, 58), ('lm_arclamp', 41, 57), ('x_boulder_slate', 21, 40), ('x_boulder_slate', 51, 57), ('x_boulder_slate', 60, 48), ('x_boulder_slate', 56, 57), ('hb_boat1', 60, 62) if 0 else ('wr_tent_bone', 21, 59), ('wr_tent_w', 24, 63), ('hb_barrel2', 20, 58), ('hb_crates4', 44, 60), ('lm_statue', 38, 63), ('lm_noodles', 33, 66), ('lm_noodles', 43, 66), ('lm_bench', 34, 63), ('lm_bench', 42, 62), ('lm_arclamp', 56, 35), ('hb_crates4', 58, 31) if 0 else ('hb_barrel2', 59, 34), ('lm_bench', 53, 34), ('hb_boxes', 40, 55)): h.put(n, x, y)
for x, y in ((62, 16), (11, 25), (40, 25), (64, 46), (26, 49), (18, 63), (62, 65), (52, 64), (43, 34), (22, 6)): h.tree('x_tree_night', x, y)
# ---- who lives here
h.life('PERRSERKER', 36, 24, 'stands', face='up', why='after the washing: it likes the buttons'); h.life('MEOWTH_2', 39, 22, 'bolts', face='left', why='the lookout')
h.life('MACHOKE', 24, 19, 'walks', [(16, 19)], why='carries for the crane, over the gutter bridge and back, all day'); h.life('MACHOKE', 35, 34, 'stands', face='left', why='winds the lift by hand since Zenith cut the power')
h.life('SKUNTANK', 41, 19, 'stands', face='up', why='begs at the noodle cart; the owner has stopped arguing')
h.life('SKARMORY', 57, 50, 'sleeps', why='nests on the shelf beside the fall where nobody can climb')
h.life('MURKROW', 50, 45, 'flies', [(58, 38), (47, 32), (38, 40)], why='works the ledges for scraps'); h.life('MURKROW', 52, 46, 'flies', [(60, 39), (49, 33), (40, 41)], why='works the ledges for scraps'); h.life('HONCHKROW', 58, 45, 'stands', face='left', why='lets the small ones do it')
h.life('GRIMER', 48, 56, 'grazes', why='lives on what the gutter brings down'); h.life('GRIMER', 58, 63, 'grazes', why='lives on what the gutter brings down'); h.life('MUK', 60, 63, 'sleeps', why='has eaten')
h.life('TRUBBISH', 46, 61, 'stands', face='up', why='going through the crates with its brother'); h.life('TRUBBISH', 48, 61, 'stands', face='left', why='going through the crates with its brother'); h.life('GARBODOR', 50, 63, 'stands', face='up', why='their mother, waiting')
h.life('GROWLITHE', 27, 62, 'sleeps', why='the refugees brought it down with them; it has the best place by the fire'); h.life('SNEASEL', 22, 64, 'bolts', why='was creeping up on somebody\'s supper')
h.life('MAGNEMITE', 33, 48, 'flies', [(39, 48), (39, 53), (33, 53)], why='round and round the lamps by the lower stair'); h.life('DURALUDON', 47, 11, 'stands', face='down', why='holds up the wall') if 0 else None
h.life('SCRAFTY', 62, 22, 'stands', face='down', why='leans by the shed, watching who comes down')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
