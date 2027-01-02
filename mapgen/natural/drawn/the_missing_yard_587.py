"""The Missing Yard (587): the hole between the two blue boulders by Lattice No. 4, at the Icefall Locks.
What it is: the company's cable trench.  It comes off the foot of the tower and it used to go all the way down the Locks.  The frost got it, and there's a yard of it gone, in the middle.
What's happened since: the company's been told.  There's a barrier up, and a bag of tools.  But the lamp at the far end's lit.
The big thing: why it's lit.  There are five of them standing in the gap holding hands.
Who's here: those five, who take it in turns, and it's always five; whoever's off duty, asleep round the lamp, because that's what it's for; and a Skwovet, who wanted to be asked, and was, once.
What made it: a machine, dead straight, as far as the ice; and at the lamp end the ice has drawn back from the warm by itself.
0 all of it.
Where things are: the ball's with the tools; the candy's in the warm, where they'd keep one; and the metal's in the trench past the tower's box, where a fitter dropped it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Missing Yard"
W, H = 34, 30; P1 = K.P1
MOVED = {(12, 8): (22, 17), (15, 11): (5, 9), (18, 8): (30, 11)}
d = Canvas(W, H, '#'); R = lambda ch, *p, **k: d.area(ch, *p, **k); box = lambda ch, x0, y0, x1, y1: d.g.__setitem__((slice(y0, y1 + 1), slice(x0, x1 + 1)), ch)
box('.', 11, 11, 24, 18); box('.', 25, 10, 30, 15); box('.', 16, 19, 18, 26)                           # the trench, the box end of it, and the way in
R('.', (4, 7), (8, 6), (12, 7), (13, 10), (13, 19), (10, 20), (10, 21), (5, 21), (3, 18), (2, 15), (2, 10))      # the lamp end
floor = d.g != '#'
box('_', 11, 14, 30, 15)                                                                              # the bed they laid it in
R('=', (4, 7), (8, 6), (12, 7), (13, 10), (13, 13), (10, 12), (5, 11), (3, 14), (2, 12), on='.'); R('=', (14, 11), (20, 11), (20, 13), (17, 12.6), (17, 13), (14, 13), on='.'); R('=', (11, 16), (13, 16), (14, 19), (11, 19), on='.')
h = Dyed(W, H, 57, rock('ice'), "0-29| 0", d.text(), {}, roads=[('street', 'iron'), ('patch', 'wf_s')], steps='ice', shade='n', hedge='snow', ground=[[P1('L_f0'), P1('L_f1')], [P1('L_f3'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 16 + i, 26, P1('st_ice%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the cable: out of the box, along the bed, and the other half of it on to the lamp
T('lm_cable_h', *[(x, 14) for x in (29, 28, 27, 26, 25, 24, 23, 22, 21, 20)]); T('lm_cable_h', *[(x, 14) for x in (14, 13, 12, 11, 10, 9, 8)])
P(('lm_junction_on', 30, 14), ('lm_gearbox', 30, 10), ('lm_gen', 27, 10), ('lm_alarm_on', 25, 10), ('lm_arclamp', 7, 12), ('pf_glow', 6, 15), ('pf_glow', 8, 15))
L('PACHIRISU', 15, 14, face='down', turns=False, why="end of the line.  Has the wire in its teeth")
L('PLUSLE', 16, 14, face='right', turns=False, why="second.  Is doing this with the Minun, whatever anybody else thinks it's doing")
L('MINUN', 17, 14, face='left', turns=False, why="third.  The same"); L('DEDENNE', 18, 14, face='down', turns=False, why="fourth, and stretched as far as it goes")
L('PAWMI', 19, 14, face='right', turns=False, why="has the other end.  It tickles")
# ---- the company's end of it: a barrier, and the tools, since October
P(('pf_barricade', 21, 16), ('hb_tables', 21, 11), ('pf_wlamp', 24, 16)); T('cv_tools', (23, 17)); T('hb_rope', (21, 17), (28, 12)); T('wr_sacks', (30, 13))
# ---- and theirs
P(('mn_mat', 5, 17), ('hb_boxes', 10, 18), ('cr_clear_e', 8, 6), ('cr_blue_e', 3, 9), ('L_stal', 12, 7)); T('cr_clear_c', (9, 7), (4, 8), (15, 11)); T('hb_keg', (9, 19))
T('L_rock0', (3, 18), (19, 18)); T('L_rock1', (16, 20)); T('L_rubble0', (18, 22), (7, 20), (12, 13)); T('L_rubble1', (11, 10), (20, 18), (25, 12)); T('fw_drift0', (18, 24), (14, 17)); T('fw_drift1', (16, 23), (4, 20))
L('VOLTORB', 6, 15, 'sleeps', face='right', why="was on from midnight till four"); L('YAMPER', 9, 15, 'sleeps', face='left', why="is on next, and has been told to lie down")
L('TADBULB', 5, 16, 'sleeps', face='right', why="tried it.  Lit up, and everybody else went out")
L('SKWOVET', 21, 18, face='left', why="asked if it could have a go.  Had one.  That was Thursday, and its tail's still like that")
L('BERGMITE', 10, 9, face='down', why="has been moving back from that lamp an inch a week, and is keeping count")
L('HOOTHOOT', 7, 12, 'flies', [(7, 12)], face='down', why="on top of the lamp.  It's the only one here who'd rather it was off")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
