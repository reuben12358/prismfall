"""There Is a Switch (837): the mouth by the east stair, on the Slag Mesa.
What it is: they wanted a light in here.
What's happened since: nine years.
The big thing: how you turn it on.  The Durant lets go of the cart.  The cart goes down the line and bumps the Copperajah.  The Copperajah doesn't care for it and sits down.  That knocks over the first slab, and that knocks over the next
eleven, and the last one comes down on a plank, and the other end of the plank tips the bucket, and the bucket goes over the wheel, and the wheel turns the Klink, and the Klink turns the Klang, and the Klang turns the Foundry-Gear, and the
Foundry-Gear winds in the wire, and a lamp comes on.
Who's here: everybody I've just said.  An Excadrill with the plans, who's never once got past the seventh slab.  And a Meowth, who leant on the wall by the door last Tuesday and found out there's a switch.  He's waiting for a good time to say.
0 the floor, 1 where it starts.
Where things are: the candy's on the shelf, for the Durant; the elixir's behind the wheel; the seed's what was growing in the bucket."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "There Is a Switch"
W, H = 38, 26; P1 = K.P1
MOVED = {(9, 9): (4, 7), (30, 11): (34, 10), (7, 16): (28, 7), (10, 14): (29, 17)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 7), (5, 5), (15, 5), (17, 6), (25, 6), (27, 5), (33, 5), (35, 8), (35, 16), (33, 19), (27, 20), (21, 21), (21, 23), (18, 23), (18, 21), (12, 20), (6, 18), (4, 15), (3, 11))
shelf = A((0, 0), (15, 0), (15, 7), (13, 9), (3, 10), (0, 10)) & room
d.g[room] = '.'; floor = d.g == '.'
d.area('~', (30, 11), (35, 11), (35, 13), (30, 13), on='.')
h = Sketch(W, H, 57, rock('night'), "0-25| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='night', shade='n', hedge='ash', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]
h.ht = np.where(floor, shelf * 1, (shelf * 1)[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.flight(5, 9, 3, 1, 'night')
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 18 + i, 22, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the line, over the lip, and the cart at the top of it
T('cv_rail_h', *[(x, 7) for x in range(7, 12)]); T('cv_cart', (7, 7)); T('cv_rail_sw', (12, 7)); h.raws += [(2, 12, 8, P1('cv_rail_v')), (1, 12, 9, P1('cv_rail_v')), (1, 12, 10, P1('cv_rail_v')), (1, 12, 11, P1('cv_rail_v'))]
# ---- twelve slabs
for x in (14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25): h.put('mn_sheet_tall', x, 12)
# ---- the plank, the bucket, the wheel
P(('hb_crane', 27, 8), ('eb_wheel0', 31, 9)); P(('hb_plank', 26, 13),)
# ---- the wire, and what it's all for
T('lm_cable_h', *[(x, 17) for x in range(24, 28)]); P(('lm_arclamp_off', 23, 15)); T('cv_lever_r', (16, 19))
# ---- what they tried before, and what's left over
P(('cv_pump', 6, 13), ('lm_gen', 8, 14), ('wr_tally', 17, 15), ('hb_boxes', 31, 17), ('pf_logbench', 20, 18), ('mn_sheet_sofa', 10, 18), ('hb_barrel', 29, 5), ('hb_barrel2', 30, 5), ('hb_boxes', 22, 7)); T('mn_sheet_chair', (12, 17)); T('lm_junk1', (7, 16)); T('lm_junk2', (10, 15), (33, 16)); T('cv_cart', (4, 13)); T('cv_tools', (14, 17), (26, 12)); T('hb_rope', (14, 6), (30, 19)); T('lm_cables', (28, 17))
P(('L_stal', 18, 6), ('L_stal', 4, 11), ('L_stal', 34, 14)); T('L_rubble0', (20, 8), (9, 12), (26, 18), (13, 15)); T('L_rubble1', (16, 9), (24, 10), (31, 8), (11, 16)); T('L_rock0', (25, 7), (8, 17)); T('L_rock1', (15, 10), (33, 7))
L('DURANT', 6, 7, face='right', why="lets go of the cart.  Nobody can say it's the Durant")
L('COPPERAJAH', 12, 13, face='up', why="sits down when she's bumped.  Is nearly always bumped")
L('EXCADRILL', 20, 14, face='up', why="has the plans.  Has never once got past the seventh slab, and this is the seventh slab")
L('KLINK', 32, 14, 'flies', [(32, 14)], face='down', turns=False, why="goes round when the wheel does"); L('KLANG', 31, 15, 'flies', [(31, 15)], face='down', turns=False, why="goes round when the Klink does")
L('GARBODOR', 21, 17, face='right', why="has got a book, and has been on page one for nine years")
L('MEOWTH_2', 17, 19, face='down', why="leant on this wall last Tuesday and found the switch.  Is waiting for a good time to say")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
