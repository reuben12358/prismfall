"""Forty Seven (597): the burrow in the verge of the Arc-Lamp Mile, a dozen steps along from Lamp 47.
What it is: there are a hundred lamps on the Mile and one of them's dark.  The glass is clean and nobody can find anything wrong with it.  This is where the light goes.
What made it: a Luxray, digging until she hit the footings of the Mile.  Then she found the wire in them.
The big thing: a street lamp, standing in the middle of a burrow, on, with everybody asleep under it.
Who's here: her, and the litter.  She goes up at four every morning and cleans the glass on 47, so that nobody has a reason to look any further.  A Spinarak, who gets the moths.  A Skwovet, who comes in to count what it's got by a
good light.  And a Hoothoot, who sits where the light stops, like the ones up on the Mile.
0 all of it.
Where things are: the ball's in the side hole, with what the little ones play with; the candy's by the bed; the powder's under the Spinarak's end of things, and it's moths."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Forty Seven"
W, H = 38, 30; P1 = K.P1
MOVED = {(6, 8): (7, 20), (8, 16): (23, 18), (14, 11): (27, 13)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
den = A((11, 9), (29, 9), (29, 12), (32, 13), (32, 17), (29, 18), (27, 21), (21, 22), (21, 27), (18, 27), (18, 22), (13, 21), (11, 18)) | A((5, 17), (8, 15), (12, 15), (12, 19), (10, 23), (6, 22), (4, 20))
d.g[den] = '.'; floor = den
d.area('_', (16, 12), (23, 12), (25, 13), (26, 15), (26, 18), (24, 20), (22, 21), (17, 21), (14, 19), (13, 17), (13, 15), (14, 13), on='.')        # as far as it reaches
h = Dyed(W, H, 57, rock('moss'), "0-29| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='moss', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 2 + (np.arange(H)[:, None] < 20))); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 26, P1('st_moss%d' % i)) for i in range(3)] + [(z, x, 27, (P1('E_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the footings of the Mile, where she had to stop
h.wall(11, 28, 9, 'w')
# ---- the wire, out of the wall and along to the lamp
T('lm_cable_v', (15, 12), (15, 13), (15, 14), (15, 15)); T('lm_cables', (15, 16)); T('lm_cable_h', (16, 16), (17, 16), (18, 16))
P(('lm_arclamp', 19, 14),)
# ---- what it's furnished with: whatever's come down off the street
P(('mn_mat', 21, 17), ('mn_mat', 21, 18), ('lm_bench', 24, 12), ('lm_news', 12, 12), ('pf_p_web', 26, 11), ('hb_boxes', 30, 14), ('nt_boulder', 30, 16), ('nt_log', 9, 16)); T('lm_junk2', (6, 18), (9, 21), (5, 19)); T('lm_bollard', (8, 19)); T('lm_junk0', (11, 13)); T('hb_rope', (13, 12))
T('nt_fern1', (5, 18), (30, 18), (22, 24 - 1)); T('E_rock1', (12, 20), (28, 19)); T('E_rock0', (10, 22)); T('E_rubble0', (12, 16), (19, 24), (29, 16)); T('E_rubble1', (28, 20), (8, 17), (17, 12)); P(('E_stal', 31, 12),)
L('LUXRAY', 23, 16, face='left', why="hers.  She goes up at four every morning and cleans the glass on 47, so that nobody has a reason to look any further")
L('SHINX', 21, 19, 'sleeps', face='right', why="asleep"); L('SHINX', 20, 18, 'sleeps', face='right', why="asleep on the first one"); L('SHINX', 18, 18, 'sleeps', face='left', why="asleep, and dreaming about running")
L('SHINX', 16, 19, face='up', why="isn't asleep.  Is looking at the lamp, and has been told not to")
L('SHINX', 9, 20, 'walks', path=[(7, 19), (9, 18)], face='left', why="isn't even in bed")
L('SPINARAK', 27, 12, face='down', why="does very well out of the moths")
L('SKWOVET', 16, 14, face='down', why="brings what it's found down here to count, because it can see it.  It always comes to one more than it ought to")
L('HOOTHOOT', 27, 18, face='left', why="sits where the light stops, exactly, and looks in")

if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
