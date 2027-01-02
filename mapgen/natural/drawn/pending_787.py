"""Pending (787): the mouth in the black rock on the beach, in the Undersands at Duneholt.
What it is: an office.  It's right under the wishing well.  Whatever anybody's wished for, for six hundred years, has come down that pipe, been written up, and been put in a box.
What's happened since: they get about forty a day.  There's one person on it.
The big thing: the boxes.  They start at the door to the back and they go up to the roof.  In the middle there's a desk.  On the other side, on a floor somebody keeps swept for it, is everything they've granted.  It's one box.
Who's here: a Cofagrigus, who has four hands and needs them.  A Dugtrio, fetching the next one.  On the bench: a Trapinch who wished for wings, a Marowak who'd rather not say, and a Golett who wished for a sit down, and has just noticed.
And a Flygon, looking at the one box.  It was his.  He asked for it when he was a Trapinch.  It took forty years, and he's nearly sure it would have happened anyway.
0 all of it.
Where things are: the candy's round the back of the boxes, where one fell; the ether's behind the desk; the herb's on the granted side, where somebody's left it to say thank you."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Pending"
W, H = 38, 26; P1 = K.P1
MOVED = {(30, 6): (5, 17), (11, 9): (20, 8), (25, 9): (33, 13)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 9), (5, 7), (14, 7), (16, 6), (23, 6), (25, 5), (33, 5), (35, 7), (35, 15), (33, 18), (28, 19), (23, 19), (21, 20), (21, 23), (18, 23), (18, 20), (13, 19), (6, 19), (3, 17))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (25, 7), (33, 7), (33, 14), (25, 14), on='.')                                              # the granted side.  Swept every night
d.area('=', (15, 9), (23, 9), (23, 14), (21, 17), (21, 23), (18, 23), (18, 17), (15, 14), on='.')          # worn by people coming in to ask
h = Sketch(W, H, 57, rock('brown'), "0-25| 0", d.text(), {}, roads=[('street', 'warm'), ('patch', 'E_floorpatch_')], steps='bone', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('E_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 18 + i, 22, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 23, (P1('E_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- where they come in
P(('pipe_mouth', 8, 4))
# ---- the boxes, a row at a time, as they've been put: oldest at the back.  J and K are two makes of crate; the gold ones were urgent, once
STACK = {6: '    JKJJ KJJKJ', 7: '    KJJKJJKJJJ', 8: '   JJKJGJJKJJKJ', 9: '   KJJJKJJJKJJ', 10: '   JKJJJJGJJKJ', 11: '   JJKJJKJJJJ', 12: '   KJJGJJJKJ', 13: '   JJJKJJJJ', 14: '   JKJJJ J', 15: '   J JJ'}
for y, r in STACK.items():
    for x, c in enumerate(r):
        if c != ' ': T(dict(J='lm_junk0', K='lm_junk3', G='mn_hatboxes')[c], (x, y))
T('lm_junk0', (13, 11), (11, 15)); T('lm_junk3', (9, 17))                                             # and what's come off it
# ---- the desk
P(('mn_console', 18, 10), ('mn_books2', 16, 6), ('mn_books2', 21, 6), ('lm_news', 23, 11)); T('mn_dt_cand', (20, 10)); T('mn_hatboxes', (17, 10))
# ---- everything they've granted
T('lm_junk0', (29, 10))
# ---- and somewhere to wait
P(('pf_stonebench', 24, 16), ('pf_stonebench', 26, 16), ('pf_stonebench', 28, 16), ('gl_lamp', 23, 15))
T('E_rubble0', (15, 17), (31, 17), (24, 6)); T('E_rubble1', (12, 17), (33, 16), (15, 8)); T('E_rock1', (6, 16))
L('COFAGRIGUS', 18, 9, face='down', why="on his own, and has been since the other one retired.  Four hands, and a stamp in each")
L('DUGTRIO', 14, 11, 'walks', [(16, 11), (14, 11)], face='left', why="fetches the next one.  Three at a time, which isn't helping")
L('TRAPINCH', 24, 15, face='left', why="wished for wings")
L('MAROWAK', 26, 15, face='left', why="would rather not say")
L('GOLETT', 28, 15, face='left', why="wished it could have a sit down.  Has just noticed")
L('FLYGON', 29, 12, face='up', why="it was his.  It took forty years, and he's nearly sure it would have happened anyway")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
