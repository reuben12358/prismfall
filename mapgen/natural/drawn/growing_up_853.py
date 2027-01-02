"""Growing Up (853): the hole in the bank at the back of Mothwell dock, past the mushrooms, on the Blindwater.
What it is: somebody's whole life, as a tunnel.  A Zigzagoon started it, and a Zigzagoon can't go straight.  Then it was a Linoone, and a Linoone can't do anything else.  Then it grew up, and stopped.
What made it: him.  He's at the end of it, with his arms folded.
The big thing: the shape.  It's all corners by the door.  Then it turns once and runs dead straight the whole length of the hill, and then it ends, square, in a room, on the day he stood up on two legs and thought: that'll do.
What's happened since: some of the small ones have moved into the crooked end, and he says he hasn't noticed.  He's kept everything he ever found.  It's in the room, in the order he found it.
Who's here: him.  Three Zigzagoon in the crooked bit, one of them showing the others a short cut that isn't.  A Linoone in the straight bit, going from one end to the other as fast as it can, and then back.  A Golbat who's
learned to keep to the one side.
0 all of it.
Where things are: the candy's in his room, last in the row; the revive's down the false start, where he first got stuck; the seed's at the corner, where he changed."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Growing Up"
W, H = 38, 26; P1 = K.P1
MOVED = {(27, 6): (4, 9), (22, 7): (6, 18), (8, 10): (35, 6), (12, 10): (10, 6)}
WAIVE = {(12, 9)}                                                                                # where he used to hop back to; the square above his new place is open
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); d = Canvas(W, H, '#')
crooked = A((18, 19), (21, 19), (21, 24), (18, 24)) | S(3, (19.5, 21), (24, 12.5), (28.6, 20.5), (33, 12.5), (34.5, 7)) | S(3, (19.5, 21), (15, 13.5), (10.4, 20.5), (6.5, 18))
straight = A((10, 5), (36, 5), (36, 8), (10, 8))
end = A((3, 3), (11, 3), (11, 11), (3, 11))
floor = crooked | straight | end; floor = ~ND.binary_opening(np.pad(~floor, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2]; d.g[floor] = '.'          # no tooth of rock thinner than the rock can be drawn
d.area('_', (4, 4), (11, 4), (11, 9), (4, 9), on='.')
h = Dyed(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='slate', shade='n', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[19:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 22, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- everything he ever found, in the order he found it: round his room from the door
T('nt_rocks_s0', (10, 3)); T('cs_shell0', (9, 3)); T('hb_keg', (8, 3)); T('fw_peg', (7, 3)); T('wr_sacks', (6, 3)); T('mn_hatboxes', (5, 3)); T('hb_bollard1', (4, 3)); T('mn_orchid', (3, 4)); P(('cr_teal_e', 3, 5),); T('mn_trunk', (3, 7)); T('hb_rope', (3, 8)); T('cr_yellow_c', (3, 9))
T('tg_lime', (8, 9), (9, 9), (7, 10), (8, 10), (9, 10), (10, 10), (6, 10)); T('nt_fern1', (7, 9), (10, 9), (5, 10))
# ---- the straight: nothing in it.  He'd have hit it
T('L_rubble0', (30, 7)); T('L_rubble1', (16, 5), (24, 7))
# ---- the corner, and the crooked end
P(('cr_green_e', 35, 7),); T('cv_shelf', (25, 12), (15, 13), (29, 21)); T('cv_fung0', (21, 19), (27, 17), (11, 20), (33, 11)); T('cv_fung1', (23, 14), (32, 15), (13, 16)); T('nt_fern1', (20, 20), (28, 21), (34, 9), (17, 17), (9, 21)); T('L_rubble0', (22, 17), (16, 15), (30, 18)); T('L_rubble1', (26, 15), (12, 18), (34, 12)); T('L_rock0', (24, 11), (8, 19)); T('L_rock1', (18, 18), (33, 13))
L('LINOONE_1', 32, 6, 'walks', [(13, 6)], face='left', why="one end to the other as fast as it can go, and then back.  It can't stop, and it can't turn; it can only arrive")
L('ZIGZAGOON_1', 25, 14, 'walks', [(28, 20), (31, 16)], face='right', why="in front.  Knows a short cut.  It's longer"); L('ZIGZAGOON_1', 22, 16, face='up', why="behind, and has started to wonder")
L('ZIGZAGOON_1', 14, 14, 'grazes', face='left', why="has found the false start, and thinks it's the first one ever to go down it")
L('GOLBAT', 28, 5, 'flies', [(13, 5), (34, 5)], why="has learned to keep to the one side")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
