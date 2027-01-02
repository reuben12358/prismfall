"""Wipe Your Feet (646): the mouth by the black lake, in the bottom of the Miasma Caverns.
What it is: a front room.  It belongs to a Garbodor, and it's the cleanest floor in the country, because she knows what people say.
What's happened since: she went out for five minutes.
The big thing: the floor.  White, and polished, and there's muck across it from the mat to the far wall: round the couch, twice round the table, over the rug, and in behind the big chair, where it stops.
Who's here: her, just inside the door, looking at it.  Two Trubbish on the couch, sat very straight, who didn't see anything.  An Ariados up in the corner, who did.  A Gloom in a pot, who's only a plant.  And behind
the big chair, holding its breath, a Grimer.
0 all of it.
Where things are: the candy's in the good cabinet, for visitors; the scale's behind the big chair, with the Grimer, and that's what it came in for; the seed's in the window box."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Wipe Your Feet"
W, H = 30, 26; P1 = K.P1
MOVED = {(5, 11): (11, 8), (22, 9): (25, 8), (10, 10): (4, 15)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); R = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1)); d = Canvas(W, H, '#')
room = R(5, 7, 25, 17) | R(3, 10, 4, 15) | R(26, 9, 27, 14) | R(14, 16, 16, 22)
d.g[room] = '.'; floor = d.g == '.'; tiles = R(5, 7, 25, 17) | R(3, 10, 4, 15) | R(26, 9, 27, 14)
# ---- the muck: in at the door, round the couch, round the table, round the table again, and behind the chair
W2 = lambda *p: d.run('_', 2, *p, on='.'); W2((15, 20), (15, 18), (13, 17), (9, 17), (7, 15), (7, 13), (9, 11), (13, 11), (15, 12)); W2((15, 12), (17, 10), (21, 10), (23, 12), (23, 14), (21, 16), (18, 17), (16, 15), (15, 12)); W2((22, 11), (24, 9), (24, 8))
class Papered(Sketch):
    """a room with its own floor, and paper on the one wall she could get it to stick to"""
    def late(self, L):
        for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
        for y, x in np.argwhere(tiles): L[0, y, x] = P1('fl_seatile') if L[0, y, x] in SLATE else L[0, y, x]
        W_ = K.STAMPS['wl_mint']['layers']
        for x in range(5, 26):
            for j in (0, 1): L[0, 5 + j, x], L[1, 5 + j, x] = L[1, 5 + j, x] or L[0, 5 + j, x], max(int(W_[z][3 + j][1 + x % 3]) for z in range(3)); L[2, 5 + j, x] = L[2, 5 + j, x] or 505
        super().late(L)
SLATE = {P1('L_f%d' % i) for i in range(4)}
h = Papered(W, H, 57, rock('basalt'), "0-25| 0", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='basalt', shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 22, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the couch, the good table, the big chair
P(('lm_couch', 10, 13), ('lm_couch', 23, 9), ('mn_mat', 14, 20))
for n, x, y in (('nw', 18, 12), ('n', 19, 12), ('ne', 20, 12), ('sw', 18, 13), ('s', 19, 13), ('se', 20, 13)): h.raws.append((1, x, y, P1('mn_dt_' + n)))
h.raws += [(2, 18, 12, P1('mn_dt_plate')), (2, 20, 12, P1('mn_dt_plate')), (2, 19, 12, P1('mn_orchid'))]; T('mn_dch_right', (17, 12)); T('mn_dch_left', (21, 12)); T('mn_tea', (10, 15))
# ---- everything in its place
P(('mn_china', 8, 6), ('mn_china', 10, 6), ('mn_books2', 6, 6), ('mn_piano', 24, 15), ('mn_palm_big', 3, 10), ('mn_palm', 26, 9), ('lm_topiary', 13, 6), ('lm_topiary', 20, 6), ('hb_barrel2', 27, 11), ('mn_bust', 5, 7)); T('mn_trough_l', (3, 13)); T('mn_trough_r', (4, 13)); T('mn_plinth', (26, 13))
h.raws += [(2, x, y, t) for x in (15, 18) for y, t in zip((5, 6), [int(max(r[0] for r in [K.STAMPS['lm_window']['layers'][z][j] for z in range(3)])) for j in range(2)])]
L('GARBODOR', 17, 18 - 1, face='left', turns=False, why="went out for five minutes")
L('TRUBBISH', 10, 13, 'flies', [(10, 13)], face='down', turns=False, why="didn't see anything"); L('TRUBBISH', 11, 13, 'flies', [(11, 13)], face='down', turns=False, why="didn't see anything either, and wasn't asked")
L('ARIADOS', 24, 5, 'flies', [(24, 5)], face='down', turns=False, why="saw all of it.  Is waiting to be asked")
L('GLOOM', 4, 12, 'flies', [(4, 12)], face='down', turns=False, why="is only a plant")
L('GRIMER', 24, 8, face='up', turns=False, why="is behind the big chair and there's nobody here")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
