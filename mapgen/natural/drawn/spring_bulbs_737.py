"""Spring Bulbs (737): the rock arch beside the wire, in the violet grass of the Wired Wood.
What it is: the Florges's garden.  She had it first.  Then the company brought its line through, and there's a cable comes down the back wall and across.
What's happened since: a lineman left a box behind.  It said BULBS on it.  So she planted them.
The big thing: they've come up.  They're in rows, the way she does everything.  There's a row just showing, and a row about as high as your knee, and at the back there are street lamps in full flower.
Who's here: the Florges, who won Best in Show with the middle one.  Two Floette with the watering, which makes them fizz.  A Jigglypuff who's picked one, and it's gone out.  A Luxray lying where it's warmest.  A Klang who does the
pruning.  A Dachsbun, asleep on the seed bed, and there'll be words.
0 the garden, 1 her end of it.
Where things are: the candy's in the potting corner; the ether's behind the big ones, where the cable comes in; the herb's the only thing in the garden that isn't electric."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Spring Bulbs"
W, H = 34, 26; P1 = K.P1
MOVED = {(22, 6): (4, 13), (27, 12): (29, 7), (6, 15): (12, 20), (21, 10): (17, 7)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 13), (4, 10), (6, 8), (10, 7), (12, 4), (23, 4), (26, 5), (30, 5), (31, 8), (31, 12), (29, 14), (30, 18), (26, 20), (19, 20), (19, 23), (16, 23), (16, 20), (11, 21), (7, 20), (4, 18), (3, 16))
d.g[room] = '`'; floor = d.g == '`'
d.area('_', (16, 23), (16, 11), (19, 11), (19, 23), on='`'); d.area('_', (14, 18), (21, 18), (21, 20), (14, 20), on='`')
h = Sketch(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='slate', shade='g', hedge='night', ease=False)
low = np.zeros((H, W), int); low[A((11, 0), (34, 0), (34, 9), (11, 9))] = 1
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, low[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.flight(16, 8, 3, 1, 'slate')
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 16 + i, 22, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the beds, dug by somebody with a line and two pegs
dug = np.zeros((H, W), bool)
for y, x0, x1 in ((18, 6, 13), (16, 5, 14), (13, 5, 14), (11, 6, 14), (18, 21, 27), (16, 20, 28), (13, 20, 28), (11, 20, 28)): dug[y, x0:x1 + 1] = True
sh = shapes(dug); h.raws += [(1, int(x), int(y), P1('wf_e%02d' % sh[y, x])) for y, x in np.argwhere(dug)]
# ---- what's come up.  The front row's only just showing
T('ft_lm_bollard', (7, 18), (9, 18), (11, 18), (13, 18), (22, 18), (24, 18))
T('mn_sconce', (6, 16), (8, 16), (10, 16), (12, 16), (14, 16), (20, 16), (22, 16), (24, 16), (26, 16), (28, 16))
P(*[('hb_lamp2', x, 12) for x in (6, 8, 10, 12, 14)], *[('gl_lamp', x, 12) for x in (20, 22, 24, 26, 28)])
P(*[('lm_arclamp', x, 9) for x in (7, 10, 13, 21, 24, 27)])
# ---- and the big ones, up at her end, that she won the cup with
P(('lamp_l', 13, 3), ('lamp_r', 20, 3), ('arch_rose', 16, 3))
# ---- the company's cable, in at the east wall; and what the current does to grass
T('lm_cable_h', (30, 6), (29, 6), (28, 6), (27, 6), (26, 6), (25, 6)); T('lm_gearbox', (24, 6)); T('tg_violet', (25, 5), (26, 5), (27, 5), (28, 5), (29, 5), (26, 7), (27, 7), (28, 7), (24, 7), (25, 7), (23, 7))
# ---- the potting corner, and the box it all came out of
P(('hb_boxes', 4, 11), ('hb_barrel2', 6, 9)); T('hb_keg', (5, 13), (30, 12)); T('cv_tools', (3, 14)); T('mn_trough_l', (8, 8)); T('mn_trough_r', (9, 8)); T('mn_soil', (7, 9))
T('gr_clover0', (15, 15), (22, 14), (7, 14), (25, 19)); T('gr_clover1', (11, 14), (29, 10), (20, 9), (8, 19)); T('gr_tuft0', (5, 17), (14, 9), (15, 10), (14, 6)); T('gr_tuft1', (29, 15), (19, 10), (26, 14), (21, 5)); T('nt_fern1', (4, 9), (30, 11), (13, 7), (29, 17), (6, 19)); T(5630, (15, 7), (19, 7)); T('L_rock1', (30, 9), (10, 20))
L('FLOETTE', 7, 14, 'flies', [(13, 14), (13, 10), (7, 10)], face='right', why="does the watering, on the left.  They fizz"); L('FLOETTE', 27, 14, 'flies', [(20, 14), (20, 10), (27, 10)], face='left', why="does the watering, on the right, and has been told about it")
L('JIGGLYPUFF', 20, 19, face='down', why="picked one.  It went out.  It's hiding it behind its back"); L('LUXRAY', 24, 14, 'sleeps', face='left', why="has the warm spot between the rows")
L('DACHSBUN', 27, 18, 'sleeps', face='right', why="asleep on the seed bed, on three of them.  There'll be words"); L('KLANG', 12, 14, 'flies', [(9, 14)], face='down', why="does the pruning.  They come out very round")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
