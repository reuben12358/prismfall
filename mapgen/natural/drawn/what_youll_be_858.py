"""What You'll Be (858): the hole in the dark corner of the Gloamwood Verge, past the grave, behind the two pink trees.
What it is: a pool, as round as a plate, and nobody's found the bottom.  You look in it and what looks back is what you'll be when you've grown up.
What made it: water, coming up from underneath, very slowly, for so long that it's worn itself a basin.  There isn't a ripple on it.
What's happened since: they bring their young.  It's got so there's a path.
The big thing: the pool, and who's in it.  Every one of the small ones on the bank has somebody in the water in front of it, and you can see through them.
Who's here: the Gardevoir, at the head of the pool, who looked in it when she was a Ralts and has minded it ever since.  A Ralts, seeing her.  A Cottonee and an Igglybuff who like what they see.  A Snubbull who doesn't.
A Dedenne, who's exactly the same, and is delighted.  A Togepi, who's seen wings.  And a Mimikyu up on the ledge that won't look.
0 the floor, 1 the ledge.
Where things are: the candy's in the cranny behind the Gardevoir; the revive's on the ledge by the one that won't look; the seed's down by the bank, where somebody put it to have both hands free."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "What You'll Be"
W, H = 34, 34; P1 = K.P1
MOVED = {(22, 7): (26, 8), (13, 17): (5, 13), (14, 11): (25, 20), (15, 14): (17, 11)}
WAIVE = {(15, 13)}                                                                               # where she used to step back to; the square above her new place is open
A = lambda *p: Canvas(W, H, '.').area('#', *p)
ledge = A((4, 11), (9, 11), (9, 14), (7, 16), (3, 16), (3, 13))
low = A((9, 10), (13, 9), (14, 8), (21, 8), (23, 9), (24, 7), (29, 7), (29, 11), (27, 13), (29, 15), (29, 20), (26, 23), (22, 24), (19, 26), (19, 31), (16, 31), (16, 25), (12, 24), (8, 22), (3, 21), (3, 16), (7, 16), (9, 14))
d = Canvas(W, H, '#'); d.g[ledge | low] = '.'; floor = d.g == '.'
d.area('_', (9, 12), (14, 10), (22, 10), (27, 14), (27, 20), (22, 23), (19, 24), (19, 28), (16, 28), (16, 24), (12, 23), (8, 19), on='.')          # trodden
d.area('~', (14, 12), (21, 12), (24, 14.4), (24, 18), (21, 20), (14, 20), (11, 18), (11, 14.4))
h = Sketch(W, H, 57, rock('slate'), "0-33| 0", d.text(), {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='slate', shade='n', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; base = np.where(ledge, 1, 0)
n = np.full((H, W), 3); n[22:] = 2
h.ht = np.where(floor, base, np.minimum(base[iy, ix] + far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.flight(5, 15, 2, 1, 'slate')
h.raws += [(1, 16 + i, 30, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the wood's let itself in: its long grass down the east side, and ferns where the damp is
T('tg_violet', (26, 15), (27, 15), (28, 15), (26, 16), (27, 16), (28, 16), (27, 17), (28, 17), (27, 18), (28, 18), (28, 19), (27, 19), (26, 21), (25, 22)); T('tg_pink', (3, 17), (4, 17), (3, 18), (4, 18), (5, 18), (3, 19), (4, 19), (5, 19), (4, 20), (5, 20), (6, 20))
T('nt_fern1', (10, 11), (23, 11), (7, 21), (28, 9), (20, 24), (8, 13), (15, 25)); T('cv_fung0', (9, 20), (24, 22), (4, 12)); T('cv_fung1', (10, 21), (28, 12)); T('cv_shelf', (11, 22))
P(('L_stal', 21, 8), ('L_stal', 13, 9), ('cr_purple_e', 24, 7), ('cr_purple_e', 9, 9)); T('cr_purple_c', (25, 9), (12, 11), (28, 14), (22, 10)); T('L_rock0', (27, 10)); T('L_rock1', (16, 28), (8, 11)); T('L_rubble0', (18, 26), (13, 23), (7, 17)); T('L_rubble1', (26, 12), (21, 22), (18, 29))
# ---- who's come to look, and who's looking back
L('RALTS', 17, 21, face='up', why="brought by its mother, who's at the other end.  It can see her twice")
L('GARDEVOIR', 17, 18, 'held', face='down', why="what the Ralts sees")
L('COTTONEE', 14, 21, face='up', why="likes the ears"); L('WHIMSICOTT', 14, 18, 'held', face='down', why="what the Cottonee sees")
L('SNUBBULL', 20, 21, face='up', why="doesn't like the teeth at all.  Keeps going away and coming back to check"); L('GRANBULL', 20, 18, 'held', face='down', why="what the Snubbull sees.  It looks sorry")
L('IGGLYBUFF', 10, 15, face='right', why="can't get over how big it's going to be"); L('WIGGLYTUFF', 12, 15, 'held', face='left', why="what the Igglybuff sees")
L('TOGEPI', 25, 17, face='left', why="has seen wings, and is practising"); L('TOGEKISS', 22, 17, 'held', face='right', why="what the Togepi sees")
L('DEDENNE', 25, 14, face='left', why="has looked three times from three sides.  It's exactly the same, and it's delighted"); L('DEDENNE', 22, 14, 'held', face='right', why="what the Dedenne sees")
L('MIMIKYU', 7, 12, face='left', why="won't look.  Everybody's been very kind about it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
