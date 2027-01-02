"""And Then It Breathed (843): the arch by the jetty, on the Noonless Road.
What it is: a camp.  It's dry, and it's out of the way, and ghosts have been bringing their little ones here since there was a road.
What's happened since: they put the tents up, they have their supper, and then they have a story.
The big thing: the ring, with the fire in the middle, five white tents round it, and everybody on a log with hold of whoever's next to them.  You've come in at the good bit.
Who's here: the Wraith-Wing, who tells them best, because she doesn't put anything in, she just says what she saw.  It's the one about the living.  It had warm hands.  It had a heart, and you could hear it.  It came up the road behind them, and
it opened the door, and then it breathed.  Three Litwick, who are the fire.  A Banette and a Drifblim, who can't look.  A Trevenant, who's sitting a long way back from the fire.  A Honchkrow, who says it's the draught.  And three who were all right
until they turned round.
0 all of it.
Where things are: the candy's in the tuck box; the elixir's in the end tent; the stone's what one of them was holding, and it isn't now."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "And Then It Breathed"
W, H = 34, 26; P1 = K.P1
MOVED = {(6, 7): (28, 14), (10, 9): (6, 11), (5, 14): (23, 18), (9, 14): (17, 8)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 11), (4, 8), (7, 5), (12, 4), (23, 4), (28, 5), (31, 8), (32, 13), (30, 17), (26, 19), (21, 20), (19, 21), (19, 23), (16, 23), (16, 21), (11, 20), (5, 18), (2, 15))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (12, 9), (22, 9), (25, 12), (25, 16), (21, 19), (19, 21), (19, 23), (16, 23), (16, 21), (13, 19), (9, 16), (9, 12), on='.')
h = Sketch(W, H, 57, rock('night'), "0-25| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='night', shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 16 + i, 22, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the tents, and the old tree they pitched round
P(('wr_tent_w', 4, 8), ('wr_tent_w', 9, 4), ('wr_tent_w', 22, 4), ('wr_tent_w', 27, 7), ('wr_tent_w', 28, 11), ('x_dead_bone', 16, 4))
# ---- the fire, and what you sit on
P(('sh_campfire', 15, 12), ('nt_log', 11, 14), ('nt_log', 21, 14), ('nt_log', 12, 17), ('nt_log', 20, 17), ('nt_log', 9, 11), ('nt_log', 23, 11))
# ---- supper, and the washing up
P(('hb_washline', 13, 4), ('hb_barrel2', 20, 5), ('hb_boxes', 7, 15), ('fw_wood', 26, 17), ('pf_wlamp', 15, 19), ('pf_wlamp', 20, 18)); T('hb_keg', (6, 15), (27, 15)); T('mn_trunk', (29, 14), (8, 9)); T('hb_rope', (12, 7)); T('tg_violet', (3, 13), (3, 14), (4, 15), (30, 15), (31, 12), (21, 4)); T('L_rubble0', (10, 18), (25, 9), (18, 6)); T('L_rubble1', (14, 8), (24, 17), (5, 17))
for a, b, f in ((16, 12, 'down'), (17, 12, 'left'), (17, 13, 'down')): L('LITWICK', a, b, 'flies', [(a, b)], face=f, turns=False, why="is a third of the fire")
L('BANETTE', 12, 14, 'flies', [(12, 14)], face='right', turns=False, why="can't look"); L('DRIFBLIM', 11, 14, 'flies', [(11, 14)], face='right', turns=False, why="can't either.  Has got hold of the Banette")
L('HONCHKROW', 22, 14, 'flies', [(22, 14)], face='left', turns=False, why="says it's only the draught"); L('TREVENANT', 24, 14, face='left', why="is sitting a long way back from the fire, thank you")
L('MIMIKYU', 13, 16, 'bolts', face='up', why="was all right until it turned round"); L('MISDREAVUS', 20, 16, 'bolts', face='up', why="likes being frightened.  Not by this"); L('PHANTUMP', 17, 17, 'bolts', face='up', why="was on the end, by the door")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
