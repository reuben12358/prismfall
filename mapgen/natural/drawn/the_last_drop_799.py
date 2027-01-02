"""The Last Drop (799): the mouth in the rock at the head of the old city, in the Undersands at Duneholt.
What it is: where the city kept its boats.  The river used to come in here and go round and go out again the way you've just come in.
What's happened since: the river boiled off in a night.  In the morning there was this much left.
The big thing: a harbour with nothing in it.  Two shores, one under the other, where the water stood and then where it stood for a bit longer; a jetty that goes out over a dry floor and stops; boats lying about on the bottom; and right down in the
middle, with a rope round it, a puddle.
Who's here: two Golurk, on guard.  They've been told not to take their eyes off it and not to blink, and they haven't got any eyelids, so that's all right.  A Hippowdon, who's only looking.  A Flygon at the end of the jetty who remembers when
you could dive off it, and has the sense not to.  A Claydol who comes every day to measure it.  And a Krookodile, behind the boat, with a straw.
0 the bottom, 1 where it stood last week, 2 where it stood before that.
Where things are: the candy's up where the tide used to get to; the ether's behind the boat, with the Krookodile's things; the stone's been on the bottom all this time, and nobody knew."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Last Drop"
W, H = 30, 26; P1 = K.P1
MOVED = {(23, 6): (25, 8), (21, 10): (23, 17), (9, 11): (8, 17)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 10), (4, 7), (9, 6), (13, 4), (23, 4), (26, 6), (28, 10), (28, 17), (25, 20), (20, 21), (17, 21), (17, 23), (14, 23), (14, 21), (9, 21), (4, 19), (2, 15))
low = A((6, 12), (9, 11), (12, 10), (20, 10), (23, 12), (25, 14), (25, 20), (20, 21), (17, 21), (17, 23), (14, 23), (14, 21), (8, 21), (3, 21), (3, 18), (6, 17))           # the bottom
high = A((14, 0), (30, 0), (30, 12), (27, 12), (25, 10), (22, 7), (15, 7)) & room                                                                    # the shore as it was
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (11, 12), (20, 12), (21, 14), (20, 18), (17, 19), (12, 18), (10, 16), on='.'); d.area('~', (14, 14), (17, 14), (17, 16), (14, 16))
h = Sketch(W, H, 57, rock('brown'), "0-25| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'cs_wet_')], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]
land = np.where(low, 0, np.where(high, 2, 1)); h.ht = np.where(floor, land, land[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.flight(11, 9, 3, 1, 'brown'); h.flight(18, 6, 3, 1, 'brown')
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('E_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 14 + i, 22, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 23, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the rope round it
T('lm_bars_l', (12, 13), (12, 17)); T('lm_bars_m', (13, 13), (14, 13), (16, 13), (17, 13), (13, 17), (17, 17)); T('lm_bars_r', (18, 13), (18, 17))
# ---- what was floating on it, and the jetty it was tied to
h.pier(6, 10, 13)
P(('hb_boat2', 20, 16), ('hb_boat1', 7, 18), ('hb_boat4', 21, 12), ('hb_posts2', 3, 11), ('hb_barrel2', 24, 7), ('hb_boxes', 26, 9)); T('hb_buoy', (11, 20)); T('hb_rope', (4, 10), (23, 18)); T('cs_shell0', (8, 11), (18, 19)); T('cs_shell1', (12, 20), (22, 19)); T('cs_wrack0', (7, 16), (16, 11), (23, 14)); T('cs_wrack2', (13, 11), (10, 17), (20, 19)); P(('fw_skull', 18, 11),)
T('E_rubble0', (6, 9), (15, 8), (26, 15), (10, 6)); T('E_rubble1', (20, 5), (4, 8), (22, 9), (27, 17)); P(('E_stal', 15, 3), ('E_stal', 3, 14)); T('E_rock1', (10, 7), (27, 12))
L('GOLURK', 12, 15, face='right', turns=False, why="on guard.  Has been told not to blink"); L('GOLURK', 18, 15, face='left', turns=False, why="the other one.  Watches the water, and him")
L('HIPPOWDON', 15, 19, face='up', why="is only looking")
L('KROOKODILE', 22, 15, face='left', why="behind the boat, with a straw")
L('FLYGON', 10, 13, face='right', why="used to dive off the end of this.  Has the sense not to")
L('CLAYDOL', 19, 8, 'flies', [(16, 8)], face='down', why="comes every day and measures it.  Hasn't told anybody what he gets")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
