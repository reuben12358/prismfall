"""The Big One (687): the hole by the block, on the west ledge of Grudgestone Quarry.
What it is: everybody in Ironreach who falls out with somebody cuts a stone.  Most of them you could carry.  One of them was angrier than anybody's ever been, and cut his to match.
What's happened since: he got it on the rollers, and he got it half way to the door.  The passage was cut for people.
The big thing: it.  It's still there, at the bend, as tight as a cork, with the ropes on.  It's got two words on it, and the second one's spelt wrong.
Who's here: a Hariyama pushing from this side.  A Graveler pushing from the other.  Neither of them knows about the other one.  A Skuntank who said he'd help when they'd got it round the corner.  And a Pawmo who's read it, and is still laughing.
0 all of it.
Where things are: one where he cut it from, at the back; one by the rollers that were left over; and one down the side of it, where you have to breathe in."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Big One"
W, H = 30, 34; P1 = K.P1
MOVED = {(10, 7): (5, 11), (22, 8): (25, 22), (18, 10): (16, 18)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); box = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1)); d = Canvas(W, H, '#')
back = A((3, 7), (5, 6), (15, 6), (18, 8), (18, 13), (3, 13)) | box(6, 3, 8, 6)                           # where it was, and the hole it left in the wall
way = box(10, 13, 16, 22); near = A((9, 21), (17, 21), (24, 20), (27, 21), (27, 26), (18, 27), (17, 31), (14, 31), (14, 27), (9, 26))
d.g[back | way | near] = '.'; floor = d.g == '.'
d.area('_', (6, 7), (10, 7), (12, 12), (16, 14), (16, 21), (11, 21), (11, 14), (6, 10), on='.')        # where it's been dragged
h = Dyed(W, H, 57, rock('basalt'), "0-33| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='basalt', shade='n', hedge='ash', ground=[[P1('L_f0'), P1('L_f1')], [P1('L_f3'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 30, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life; G = rock('basalt')
# ---- it, on what's left of the rollers, with the ropes on
P(('nt_birch_h', 12, 20), ('monument', 11, 14), ('nt_log', 24, 23)); T('hb_rope', (11, 21), (15, 21), (10, 14)); P(('nt_birch_h2', 20, 24), ('nt_birch_h', 21, 25), ('hb_crane', 20, 17))
# ---- where he cut it from: the ones he spoiled, the steps he stood on, and his lunch
P(('pf_roadstone', 11, 6), ('pf_roadstone', 13, 6), ('cv_ladder', 5, 6), ('wr_rack', 15, 7), ('hb_boxes', 16, 9), ('cv_lamp_on', 10, 6), ('cv_lamp_on', 18, 22)); T('cv_tools', (9, 8), (4, 9)); T('hb_keg', (16, 11))
T(G['heap'][0], (4, 7), (12, 10), (26, 25)); T(G['heap'][1], (3, 9), (14, 9), (11, 25)); T('L_rubble0', (7, 4), (9, 10), (22, 22), (12, 23)); T('L_rubble1', (6, 5), (13, 12), (16, 25), (19, 21)); T('L_rock1', (3, 12), (24, 21), (12, 26)); T('L_rock0', (17, 12), (10, 25)); P(('L_stal', 26, 20),)
L('HARIYAMA', 13, 21, face='up', turns=False, why="pushing.  It went an inch on Monday")
L('GRAVELER', 13, 13, face='down', turns=False, why="pushing.  From the other side.  It went an inch the wrong way on Monday, and he's been making up for it since")
L('SKUNTANK', 20, 26, 'sleeps', face='left', why="said he'd help when they'd got it round the corner")
L('PAWMO', 17, 24, face='up', turns=False, why="has read it.  Is still laughing.  The second word's spelt wrong")
L('BOLDORE', 7, 11, 'grazes', face='down', why="goes over the chips.  There's years in them")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
