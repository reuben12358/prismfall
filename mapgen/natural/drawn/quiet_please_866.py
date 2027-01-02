"""Quiet Please (866): the hole in the grass just off the road, at the day end of the Gloamwood Verge.
What it is: a library.  Somebody left their books in here for a week, to keep them out of the rain.  That was eighty years ago, and there have been additions.
What made the hole: a family of Diglett, and then a pony cart backing in.  It's wide and low, and it goes back a good way to the left, where the shelves go on.
The big thing: the shelves.  A whole wall of them, and then three deep in the dark, and the desk in the middle under the coloured window.
What's happened since: a Hatterene moved in, who can't bear a noise, and it turned out that was all it had ever needed.
Who's here: her, at the desk.  Her Hatenna, putting things back.  Two Shiinotic who do for lamps, because nobody's allowed a flame.  A Jigglypuff with her mouth shut tight.  A Hoothoot who reads standing up.  An Azurill who's
been told not to bounce.  A Clefairy on tiptoe.  And somebody asleep in the big chair, whose snoring is being dealt with.
0 all of it.
Where things are: the candy's at the far end of the last shelf, where nobody's been since spring; the revive's on the reading table; the ice is keeping a page."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Quiet Please"
W, H = 34, 26; P1 = K.P1
MOVED = {(7, 6): (4, 17), (15, 8): (26, 14), (26, 8): (9, 13), (24, 9): (17, 10)}
WAIVE = {(24, 8)}                                                                                # where she used to step back to; the square above her new place is open
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((4, 9), (8, 9), (8, 7), (27, 7), (28, 9), (31, 11), (31, 16), (28, 19), (20, 20), (19, 21), (19, 23), (16, 23), (16, 20), (12, 20), (11, 18), (3, 18), (3, 12))
d.g[room] = '.'; floor = room
d.area('_', (14, 9), (21, 9), (21, 12), (20, 13), (19, 20), (16, 20), (15, 13), (14, 12), on='.')
h = Sketch(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, roads=[('street', 'dusk')], steps='slate', shade='n', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[19:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 16 + i, 22, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the wall of them, either side of the desk
for x in (8, 10, 12, 21, 23, 25): h.put('mn_books2', x, 6)
P(('mn_books', 14, 6), ('mn_books', 20, 6))
# ---- and the stacks, going back into the dark
for x, y in ((4, 10), (6, 10), (8, 10), (10, 10), (5, 14), (7, 14), (10, 14)): h.put('mn_books2', x, y)
P(('mn_books', 9, 14))
# ---- the window over the desk.  There's nothing behind it but the hill, and it's lit all the same
for j in range(2):
    for i in range(2): h.raws.append((2, 17 + i, 4 + j, int(max(K.STAMPS['mn_oculus']['layers'][z][j][i] for z in range(3)))))
# ---- the desk, and what's been handed in
P(('mn_console', 18, 11), ('mn_console', 15, 11)); T('mn_hatboxes', (20, 9), (15, 8)); T('lm_junk0', (16, 8)); T('mn_trunk', (19, 8))
# ---- the reading end: a rug, chairs, and one good table
for y, a in zip(range(11, 16), 'nccc' + 's'):
    for x, b in zip(range(23, 29), 'wccccee'[:5] + 'e'): h.raws.append((1, x, y, P1('mn_rugG_' + {('n', 'w'): 'nw', ('n', 'c'): 'n', ('n', 'e'): 'ne', ('c', 'w'): 'w', ('c', 'c'): 'c', ('c', 'e'): 'e', ('s', 'w'): 'sw', ('s', 'c'): 's', ('s', 'e'): 'se'}[a, b])))
h.raws += [(2, 25, 12, P1('mn_tea')), (2, 27, 14, P1('mn_table_s')), (2, 24, 12, P1('mn_chairR_right')), (2, 26, 12, P1('mn_chairR_left'))]
P(('mn_sofaG', 24, 17), ('mn_palm_big', 28, 8), ('lm_plant', 29, 15), ('mn_books', 30, 11), ('mn_bust', 22, 8)); T('mn_orchid', (21, 17)); T('mn_hatboxes', (29, 11))
# ---- the hole it still is
P(('E_stal', 13, 17), ('E_stal', 3, 11)); T('E_rock0', (12, 19), (27, 18)); T('E_rubble0', (8, 17), (22, 19)); T('E_rubble1', (13, 13), (30, 14)); T('nt_fern1', (20, 20), (15, 20), (3, 14)); T('cv_fung0', (6, 12), (3, 16)); T('cv_fung1', (12, 16))
L('SHIINOTIC', 22, 12, face='right', why="the reading lamp.  Nobody's allowed a flame, so they do it"); L('SHIINOTIC', 7, 13, face='down', why="the other one.  It does the stacks, and stands wherever you're looking")
L('HATENNA', 12, 12, 'walks', [(12, 9), (4, 9), (12, 9)], face='up', why="putting things back where they go.  It can feel it if one's upside down")
L('JIGGLYPUFF', 24, 12, 'flies', [(24, 12)], face='right', why="with her mouth shut tight.  She's got to the good bit, and it's a song")
L('HOOTHOOT', 26, 12, 'flies', [(26, 12)], face='left', why="reads standing up, on the one leg, and turns the page with the other")
L('GRANBULL', 24, 17, 'flies', [(24, 17)], face='down', why="asleep on the couch.  He snores.  It's being dealt with")
L('CLEFAIRY', 14, 18, face='up', why="has come in on tiptoe with something eighty years overdue"); L('AZURILL', 22, 15, face='right', why="has been told not to bounce, and is thinking about nothing else")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
