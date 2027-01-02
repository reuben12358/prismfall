"""The Long Game (859): under the black rock arch by the bells, in the Lightless Deep.
What it is: when the cliff came down three hundred years ago it brought some of the city down with it, and this was the floor of a Baron's gaming house.  It landed flat.  The game was still on it.
What made the hole: that did.  It's the gap the floor's holding open.
What's happened since: they've finished it, with whoever turned up.  The black side's all Pawniard, as it should be.  The white side hadn't got any, so it's making do.
The big thing: a chessboard as big as a room, and somebody standing on every square that matters.  It's white's move.  It's been white's move since the winter.
Who's here: a Malamar playing black, who's known how it ends for a month.  A Grimmsnarl playing white, who hasn't.  Four Pawniard and a Bisharp.  For white: a Dusclops for the king, because he only ever goes one square; a Deino for the
bishop, because it can't go straight; a Pupitar for the castle; two small ones for pawns.  And the ones who've been taken, on the couch, who aren't allowed to say anything.
0 all of it.
Where things are: the candy's what they're playing for; the revive's by the couch, with the ones who've been taken; the glasses are on black's side, so nobody can see what it's thinking."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Long Game"
W, H = 34, 26; P1 = K.P1
MOVED = {(23, 7): (24, 11), (27, 9): (6, 13), (11, 7): (19, 4)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 11), (5, 8), (11, 7), (12, 4), (23, 4), (25, 6), (30, 7), (31, 12), (29, 16), (25, 18), (22, 20), (19, 20), (19, 23), (16, 23), (16, 20), (11, 19), (8, 17), (3, 16))
d.g[room] = '.'; floor = room
h = Sketch(W, H, 57, rock('basalt'), "0-25| 0", d.text(), {}, steps='basalt', shade='n', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[19:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 16 + i, 22, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
# ---- the floor as it landed, row by row: (row, first board, last board).  The corner nearest the door broke off
BOARDS = ((4, 13, 21), (5, 12, 22), (6, 12, 22), (7, 11, 23), (8, 10, 23), (9, 10, 24), (10, 9, 24), (11, 9, 24), (12, 10, 24), (13, 10, 23), (14, 11, 23), (15, 11, 22), (16, 12, 20), (17, 13, 18))
h.raws += [(0, x, y, P1('fl_parquet')) for y, a, b in BOARDS for x in range(a, b + 1)]
# ---- the board: eight by eight
h.raws += [(0, x, y, P1('fl_cream' if (x + y) % 2 == 0 else 'fl_dark')) for y in range(6, 14) for x in range(13, 21)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- what else came down with it
P(('mn_bust', 22, 9), ('lm_couch', 7, 11), ('lm_plant', 12, 4), ('lm_plant', 22, 14), ('mn_chandelier', 26, 13), ('hb_cask', 8, 14)); T('mn_tea', (23, 11)); T('mn_dch_down', (17, 4)); T('mn_dch_up', (16, 15)); T('lm_junk0', (21, 4)); T('lm_junk3', (9, 9))
# ---- and the hole it made
P(('cr_pink_t', 29, 8), ('cr_pink_e', 5, 9), ('cr_grey_e', 27, 7), ('L_stal', 4, 14), ('x_boulder_slate', 20, 17), ('cr_pink_e', 11, 17)); T('cr_pink_c', (30, 11), (6, 16), (25, 16)); T('cr_grey_c', (26, 8), (4, 11)); T('L_rock0', (24, 15), (9, 17)); T('L_rock1', (28, 11), (14, 19)); T('L_rubble0', (21, 16), (25, 9), (8, 8)); T('L_rubble1', (19, 17), (27, 10), (10, 15), (17, 20))
# ---- black
L('MALAMAR', 17, 4, 'flies', [(17, 4)], face='down', turns=False, why="playing black.  It's known how this ends for a month, and it's being nice about it")
L('PAWNIARD', 14, 8, face='down', why="black's.  Stands very straight"); L('PAWNIARD', 16, 9, face='down', why="black's.  Has been told it's important"); L('PAWNIARD', 19, 8, face='down', why="black's"); L('BISHARP', 17, 7, face='down', why="black's queen.  Nobody's said anything to him about it")
# ---- white, such as they are
L('GRIMMSNARL', 16, 15, 'flies', [(16, 15)], face='up', turns=False, why="playing white.  It's his move.  He's got one finger on the Deino, and as long as he doesn't take it off he hasn't gone")
L('DUSCLOPS', 17, 13, face='up', why="white's king.  He only ever goes one square at a time, so they thought of him at once"); L('DEINO', 14, 11, face='up', why="white's bishop.  It can't see, so it was never going to go straight")
L('PUPITAR', 20, 13, face='up', why="white's castle.  Came for the job because there isn't much walking"); L('MORPEKO', 16, 11, face='up', why="white's pawn.  Was told there'd be lunch"); L('SABLEYE', 18, 10, face='up', why="white's pawn.  Has moved itself up one while nobody was looking")
# ---- taken
L('PAWNIARD', 7, 11, 'flies', [(7, 11)], face='right', why="taken, on the fourth move.  It's all right; you can see better from here"); L('WEAVILE', 8, 11, 'flies', [(8, 11)], face='right', why="taken.  Was white's knight.  Knows exactly what white should do, and isn't allowed to say")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
