"""The Deep End (836): the ladder on the white floor by the throne, in the Reverse Depths.
What it is: the swimming bath.  Whoever built upstairs wanted one, and they did it properly, with a tiled edge and steps and a board.
What's happened since: they went to fill it, and found they'd dug too far.
The big thing: the bath, as long as the room, with lanes, and it's full of stars.  It's all deep end.
Who's here: a Dusclops in the high chair, who's the attendant, and has never had to go in after anybody, because there's nowhere to bring them back from.  A Reuniclus doing lengths.  A Sigilyph doing them faster.  A Banette with a ring.  A Gengar who
says it's lovely once you're in.  A Malamar on the board, looking over.  A Houndstone who won't go out of his depth.  And a Beheeyem who's finding out how deep it is, with a rope, and has sent out for more rope.
There was a Bronzong.  He jumped in on Tuesday.
0 all of it.
Where things are: the candy's on a towel; the elixir's with the lost property; the powder's in the shallow end, or that's what they call it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Deep End"
W, H = 34, 26; P1 = K.P1
MOVED = {(7, 11): (28, 17), (11, 9): (30, 12), (28, 14): (5, 9)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); R = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1)); d = Canvas(W, H, '#')
room = R(4, 4, 29, 18) | R(3, 12, 3, 17) | R(30, 6, 31, 13) | A((15, 18), (20, 18), (20, 24), (15, 24)) | R(8, 19, 12, 19)
bath = R(7, 7, 26, 14); d.g[room] = '.'; floor = d.g == '.'
class Bath(Sketch):
    """a tiled floor with a bath let into it, and the bath's full of sky"""
    def late(self, L):
        for y, x in np.argwhere(~floor & (far > 2)): L[0, y, x], L[1, y, x], L[2, y, x] = P1('lm_deep%d' % STARS.get((int(x), int(y)), 0)), 0, 505
        for y, x in np.argwhere(floor | np.isin(L[0], [P1('L_f%d' % i) for i in range(4)])): L[0, y, x] = P1('lm_plaza%d' % ((x + y) % 2))
        WC = K.STAMPS['cr_water_c']['layers']; bit = lambda c, r: max(int(WC[z][r][c]) for z in range(3))
        for y, x in np.argwhere(bath):
            c = 0 if x == 7 else 2 if x == 26 else 1; r = 0 if y == 7 else 4 if y == 14 else 2; rim = c != 1 or r != 2
            L[0, y, x], L[1, y, x], L[2, y, x] = P1('lm_plaza%d' % ((x + y) % 2)) if rim else P1('lm_deep%d' % STARS.get((int(x), int(y)), 0)), bit(c, r) if rim else 0, 505
        super().late(L)
STARS = {(1, 2): 2, (2, 9): 1, (1, 14): 4, (32, 2): 5, (33, 9): 2, (30, 1): 1, (1, 20): 5, (5, 23): 2, (9, 22): 1, (11, 25): 4, (25, 23): 2, (29, 21): 5, (32, 17): 2, (31, 24): 4, (22, 25): 1, (17, 0): 2, (9, 0): 5, (24, 0): 4,
         (10, 9): 2, (13, 8): 1, (15, 10): 4, (17, 12): 5, (19, 9): 2, (21, 11): 1, (23, 8): 4, (24, 12): 2, (11, 12): 5, (14, 13): 2, (20, 13): 4, (9, 11): 1, (22, 10): 5, (16, 8): 2, (12, 10): 4}
h = Bath(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, steps='slate', shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 2)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 17, 22, P1('cv_ladder_q')), (1, 17, 23, P1('cv_ladder_q'))] + [(2, x, 23, 505) for x in range(15, 20)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
on = lambda n, *q: h.raws.extend((2, x + i, y + j, max(int(K.STAMPS[n]['layers'][z][j][i]) for z in range(3))) for x, y in q for j in range(K.STAMPS[n]['h']) for i in range(K.STAMPS[n]['w']))
# ---- the lanes, the steps, the board
on('hb_buoy', (9, 9), (12, 9), (15, 9), (18, 9), (21, 9), (24, 9), (9, 12), (12, 12), (15, 12), (18, 12), (21, 12), (24, 12)); on('lm_ladder', (10, 7), (23, 13)); on('hb_plank', (23, 10))
# ---- the high chair
h.raws += [(1, 16, 5, P1('qy_lipm0')), (2, 16, 5, P1('mn_dch_down')), (1, 16, 6, P1('qy_f1m0')), (2, 16, 6, P1('cv_ladder_q'))]
# ---- the huts, the towels, the notice, the lost property
P(('hb_shed', 5, 3), ('hb_shed', 8, 3), ('hb_shed', 11, 3), ('pf_stonebench', 30, 7), ('pf_stonebench', 30, 9), ('lm_news', 21, 16), ('mn_palm_big', 27, 4), ('lm_topiary', 20, 4), ('lm_topiary', 24, 4), ('mn_bench', 24, 17), ('mn_mat', 10, 16), ('mn_mat', 5, 17), ('mn_mat', 28, 16)); T('hb_buoy', (31, 12), (30, 13)); T('mn_trunk', (31, 11)); T('mn_hatboxes', (31, 13)); T('hb_rope', (6, 12), (5, 12), (5, 13)); T('mn_trough_l', (8, 19)); T('mn_trough_r', (12, 19)); T('mn_fern', (3, 12), (3, 17))
L('DUSCLOPS', 16, 5, 'flies', [(16, 5)], face='down', turns=False, why="the attendant.  Has never had to go in after anybody.  Wouldn't know where to start")
L('REUNICLUS', 11, 10, 'flies', [(21, 10), (11, 10)], face='right', turns=False, why="forty a day"); L('SIGILYPH', 22, 13, 'flies', [(9, 13), (22, 13)], face='left', turns=False, why="sixty, and mentions it")
L('BANETTE', 18, 9, 'flies', [(18, 9)], face='down', turns=False, why="is keeping hold of the ring"); L('GENGAR', 12, 8, 'flies', [(12, 8)], face='down', turns=False, why="says it's lovely once you're in")
L('MALAMAR', 24, 10, 'flies', [(24, 10)], face='left', turns=False, why="on the end of the board, looking over.  Has been since lunch")
L('BEHEEYEM', 6, 11, face='right', turns=False, why="is finding out how deep it is.  Has sent out for more rope"); L('HOUNDSTONE', 14, 16, face='up', turns=False, why="won't go out of his depth")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
