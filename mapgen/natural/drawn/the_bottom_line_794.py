"""The Bottom Line (794): the mouth in the old quay, in the Undersands at Duneholt.
What it is: the optician's.
What made it: masons.  They cut the back wall flat and whitened it, to practise their letters on.  That was a long time ago and the letters have got up since, but they've kept the board, and they still come in and stand in rows.
The big thing: the board.  One letter at the top, then two, then three, and then the bottom line, that nobody's ever read.  If you can read it you'll know what most people say.
Who's here: a Claydol, who does the testing.  He's got eight, and he's never needed anything for any of them.  A Dugtrio on the mat, who's given three different answers.  A Hippowdon, waiting, who thinks this is the baker's.  A Marowak who's
found he sees much better with the skull the right way round.  Flygon and Krookodile have had theirs, and very smart too.
0 all of it.
Where things are: the candy's what you get for sitting still; the ether's in the frames; the sand's under the bench.  Somebody trod on something."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Bottom Line"
W, H = 38, 26; P1 = K.P1
MOVED = {(7, 6): (25, 10), (24, 11): (31, 15), (20, 8): (7, 17)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((12, 8), (26, 8), (28, 10), (32, 11), (34, 13), (34, 16), (31, 18), (24, 18), (21, 20), (21, 23), (18, 23), (18, 20), (14, 19), (6, 19), (4, 17), (4, 13), (7, 11), (11, 11))
d.g[room] = '.'; floor = d.g == '.'
h = Sketch(W, H, 57, rock('brown'), "0-25| 0", d.text(), {}, steps='bone', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
# ---- the board: as high as the wall, and whitened
BX, BY, BE, BS = 14, 2, 24, 7
board = [(x, y, P1('mn_dt_' + (('n' if y == BY else '') + ('w' if x == BX else 'e' if x == BE else '') or 'c'))) for y in range(BY, BS + 1) for x in range(BX, BE + 1)]
crag = A((12, 1), (27, 1), (27, 5), (29, 5), (29, 7), (9, 7), (9, 5), (12, 5))                            # the rock it's cut in
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3) & ~crag): L[0, y, x], L[1, y, x] = P1('E_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    for x, y, t in board: L[:, y, x] = P1('E_f0'), t, 505
    was(L)
h.late = late
h.raws += [(1, 18 + i, 22, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 23, (P1('E_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- how far back you have to sit
for y in range(10, 18):
    for x, c in ((18, 'w'), (19, ''), (20, 'e')): h.raws.append((1, x, y, P1('mn_rugB_' + (('n' if y == 10 else 's' if y == 17 else '') + c or 'c'))))
# ---- the frames, and a glass to see yourself in
P(('lm_case', 28, 11), ('lm_case', 30, 11), ('mn_mirror', 33, 12), ('mn_console', 27, 16), ('gl_lamp', 13, 9), ('gl_lamp', 25, 7)); T('mn_dt_cand', (26, 16))
# ---- and where you wait
P(('pf_stonebench', 6, 12), ('pf_stonebench', 8, 12), ('pf_stonebench', 10, 12), ('lm_news', 12, 12), ('mn_palm', 5, 12)); T('E_rubble0', (9, 17), (24, 16), (15, 13)); T('E_rubble1', (16, 18), (30, 17), (23, 10)); T('E_rock1', (5, 16))
# ---- the letters, standing where they stand
for who, x, y, w in (('UNOWN_8', 19, 3, "the top one.  Everybody gets this one"),
                     ('UNOWN', 18, 4, "second row, on the left"), ('UNOWN_12', 20, 4, "second row, on the right.  Gets taken for its neighbour upside down"),
                     ('UNOWN_13', 17, 5, "third row"), ('UNOWN_14', 19, 5, "third row.  People say nought"), ('UNOWN_19', 21, 5, "third row, and the last one most people get"),
                     ('UNOWN_18', 16, 6, "the bottom line"), ('UNOWN_20', 18, 6, "the bottom line"), ('UNOWN_17', 20, 6, "the bottom line"), ('UNOWN_4', 22, 6, "the bottom line.  It's never once been read out, and it stands up very straight in case")):
    L(who, x, y, 'flies', [(x, y)], face='down', turns=False, why=w)
L('CLAYDOL', 15, 9, 'flies', [(15, 9)], face='right', why="does the testing.  Better with this one?  Or this one?  Or this one?  He's got eight, so it takes a while")
L('DUGTRIO', 19, 15, face='up', turns=False, why="on the mat.  Has given three different answers, and they're all sure")
L('HIPPOWDON', 8, 14, face='right', why="thinks this is the baker's")
L('MAROWAK', 32, 14, face='up', why="turned his round to try something on, and has found out he's had it on back to front since he was small")
L('KROOKODILE', 29, 14, face='left', why="has had his.  Won't be taking them off"); L('FLYGON', 24, 13, face='left', why="so has she.  She can see her own feet")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
