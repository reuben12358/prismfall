"""Open Wide (776): the hole at the foot of the biggest tooth on the Jawbone Ridge, by the brazier.
What it is: the inside of a tooth.  You come up one root of it.  The other root doesn't go anywhere.  The big room at the top's where the nerve was.
What made it: nobody'd had it seen to.  Then somebody did.
The big thing: you work out what shape you're standing in, and then you see it's a dentist's.
What's happened since: it's been a great success.  Everything up here's got teeth and nobody's ever looked at them.  The red stuff in the cracks is the nerve, and it's a good deal quieter than it was.
Who's here: a Rhyperior, who's got the drill, and two hands like a pair of anvils, and is surprisingly gentle.  A Drapion, who hands him things, four at a time.  A Hippowdon in the chair, with everything open.  Three waiting: a
Krookodile, who says it's stopped hurting now; a Lycanroc; and a Sandslash who's only here to hold somebody's hand.  A Gligar who cleans the small ones.  And somebody who's had it done, in the other root, feeling sorry for itself.
0 all of it.
Where things are: the candy's for being brave; the ether's for after; the barb's in the tray with the other sharp things."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Open Wide"
W, H = 30, 30; P1 = K.P1
MOVED = {(9, 7): (13, 5), (23, 10): (23, 22), (18, 9): (21, 7), (13, 10): (17, 10)}
WAIVE = {(13, 9)}                                                                                # where he used to hop back to; the square above his new place is open
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
# ---- a molar, standing on its roots: the crown, with its two cusps; the root you came up; the one that goes nowhere
crown = A((9, 6), (11, 4), (15, 4), (17, 6), (19, 6), (21, 4), (25, 4), (27, 6), (28, 9), (28, 13), (26, 16), (10, 16), (8, 13), (8, 9))
root = A((9.6, 15), (17.6, 15), (17, 20), (17, 27), (14, 27), (13.4, 23), (11, 19)); dead = A((20, 15), (27, 15), (26, 20), (25, 25), (22.4, 25), (21.4, 20))
floor = crown | root | dead; d.g[floor] = '.'
h = Sketch(W, H, 57, rock('bone'), "0-29| 0", d.text(), {}, steps='bone', shade='e', hedge='char', ground=[[P1('E_floorpatch_47')] * 2] * 2, ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 4); n[16:] = 3; n[22:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 26, P1('st_bone%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the surgery: the light, the chair, the tray, somewhere to spit
P(('gl_lamp', 20, 8), ('mn_fountain', 21, 11), ('lm_rack', 23, 5), ('lm_rack', 24, 5), ('lm_case', 24, 8)); T('mn_table_s', (16, 8))
h.raws += [(1, x, y, P1('mn_rugB_' + k)) for x, y, k in ((18, 10, 'nw'), (19, 10, 'n'), (20, 10, 'ne'), (18, 11, 'w'), (19, 11, 'c'), (20, 11, 'e'), (18, 12, 'sw'), (19, 12, 's'), (20, 12, 'se'))]
# ---- the waiting room, such as it is: a bench, a plant, something to read, and the jar
P(('pf_logbench', 10, 9), ('pf_logbench', 10, 12), ('lm_plant', 9, 6), ('lm_news', 13, 13)); T('mn_orchid', (12, 5))
# ---- the nerve
T('gd_crack0', (23, 17), (24, 19), (23, 21), (17, 14), (25, 14)); T('gd_crack1', (24, 17), (23, 19), (24, 21), (18, 14), (26, 14)); P(('cr_red_t', 17, 5), ('cr_red_e', 26, 5), ('cr_red_e', 22, 23), ('cr_red_t', 27, 11)); T('cr_red_c', (18, 7), (9, 14), (24, 24), (26, 12), (22, 18))
T('S_rubble0', (15, 7), (16, 18), (25, 16)); T('S_rubble1', (13, 16), (21, 14), (15, 24)); T('nt_rocks_s1', (12, 18), (25, 20)); T('wr_bones1', (15, 11)); T('wr_bones0', (22, 6))
L('HIPPOWDON', 19, 11, face='right', turns=False, why="in the chair, with everything open.  There's a lot of it")
L('DRAPION', 22, 9, face='left', why="hands him things.  It can hand him four things at once, and they're usually the right four")
L('KROOKODILE', 11, 9, 'flies', [(11, 9)], face='right', why="next.  Says it's stopped hurting, now he comes to think of it, and he might just go")
L('LYCANROC', 10, 12, 'flies', [(10, 12)], face='right', why="has one loose, and can't leave it alone")
L('SANDSLASH', 12, 10, face='up', why="there's nothing wrong with it.  It came to hold the Krookodile's hand")
L('GLIGAR', 24, 11, 'flies', [(18, 8), (12, 7), (16, 13)], why="does the small ones, and the gaps")
L('RHYDON', 24, 21, 'sleeps', face='left', why="had his out this morning.  It was the big one on the front.  He isn't talking to anybody")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
