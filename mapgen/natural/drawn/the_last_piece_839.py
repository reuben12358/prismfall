"""The Last Piece (839): the hole in the back wall by the altar, in the Barrow Sanctum.
What it is: there was a picture in this floor, as round as a plate, and three hundred years ago somebody broke it.  They've been putting it back together ever since.
What made it: the same people who built the altar.  You were meant to see this first, and then go through.
What's happened since: it's done.  They did the edge first, and then the blue, and the sun last, because it's all the same colour.  It's all in, every piece of it, except one, and it's the one in the middle.
The big thing: the picture, with a hole in it.  And then you see the piece.  It's over by the wall, and a Haunter's sitting next to it, looking at the ceiling.
Who's here: a Runerigus, who's the only one who remembers what it was a picture of, and keeps being asked.  Two Yamask who do the fetching.  A Cofagrigus, looking under itself.  A Golurk who isn't allowed on it.  A Dusclops
with its eye to the floor.  A Banette going through the ones left over.  There are eleven left over.  Nobody wants to talk about that.
0 all of it.
Where things are: the candy's on the step at the top, where you'd stand to see the whole thing; the elixir's with the ones left over; the fang's by the Golurk, who found it and thought it was the piece."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Last Piece"
W, H = 30, 34; P1 = K.P1
MOVED = {(13, 7): (15, 4), (22, 8): (4, 19), (17, 9): (25, 11)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 11), (7, 9), (7, 7), (11, 6), (12, 3), (19, 3), (20, 6), (24, 6), (27, 9), (26, 13), (28, 16), (27, 21), (23, 23), (19, 24), (17, 26), (17, 31), (14, 31), (14, 26), (10, 24), (7, 23), (2, 22), (2, 14))
d.g[room] = '.'; floor = room
h = Sketch(W, H, 57, rock('basalt'), "0-33| 0", d.text(), {}, steps='basalt', shade='n', ground=[[P1('T_f0'), P1('T_f1')], [P1('T_f2'), P1('T_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[21:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 30, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the picture: night round the outside, a ring of gold, two of blue glass, and the sun.  o is the piece that isn't in it
PICTURE = ("....NNNNN....",
           "..NNYYYYYNN..",
           ".NYYDDDDDYYN.",
           ".NYDDAAADDYN.",
           "NYDA*****ADYN",
           "NYDA*****ADYN",
           "NYDA**o**ADYN",
           "NYDA*****ADYN",
           "NYDA*****ADYN",
           ".NYDDAAADDYN.",
           ".NYYDDDDDYYN.",
           "..NNYYYYYNN..",
           "....NNNNN....")
GLASS = dict(N='fl_navy', Y='fl_yellow', D='fl_diamond', A='fl_amethyst'); SUN = K.STAMPS['lm_sun']['layers']; sun = lambda c, r: int(max(SUN[z][r][c] for z in range(3))); X0, Y0 = 9, 9
for j, row in enumerate(PICTURE):
    for i, k in enumerate(row):
        if k in GLASS: h.raws.append((0, X0 + i, Y0 + j, P1(GLASS[k])))
        elif k == '*': h.raws.append((0, X0 + i, Y0 + j, sun(i - 4, j - 4)))
h.raws.append((0, X0 + 6, Y0 + 6, P1('S_f1')))                                                     # bare earth, where the middle of it goes
# ---- and here's the middle of it
h.raws.append((0, 26, 20, sun(2, 2)))
# ---- the ones left over, laid out by colour
h.raws += [(0, x, y, P1(n)) for x, y, n in ((3, 15, 'fl_navy'), (5, 15, 'fl_navy'), (3, 17, 'fl_yellow'), (5, 17, 'fl_yellow'), (7, 17, 'fl_yellow'), (3, 19, 'fl_diamond'), (5, 19, 'fl_diamond'), (7, 19, 'fl_amethyst'), (3, 21, 'fl_rose'), (5, 21, 'fl_rose'), (7, 21, 'fl_rose'))]
# ---- the step, the candles to work by, and the place
P(('fw_brazier', 12, 4), ('fw_brazier', 18, 4), ('cr_grey_t', 24, 6), ('cr_purple_e', 26, 9), ('cr_grey_e', 3, 11), ('mn_bust', 9, 6), ('mn_bust', 21, 6)); T('mn_dt_cand', (8, 11), (22, 11), (8, 20), (22, 19)); T('cr_grey_c', (25, 7), (6, 22)); T('cr_purple_c', (26, 10), (22, 22)); T('S_rubble0', (15, 24), (24, 17), (4, 13)); T('S_rubble1', (16, 6), (12, 23), (27, 17)); T('hb_rope', (23, 8)); T('mn_trunk', (4, 12)); T('wr_sacks', (5, 12)); T('nt_rocks_s0', (25, 21), (7, 8))
L('HAUNTER', 25, 20, face='up', turns=False, why="sitting next to it.  Looking at the ceiling.  It's had it since the spring, and it's gone on too long now to say")
L('RUNERIGUS', 15, 7, face='down', why="the only one who remembers what it's a picture of.  They keep asking.  It says: a sun")
L('YAMASK_1', 12, 13, face='right', why="fetches.  Has brought the same one four times"); L('YAMASK_1', 20, 18, 'grazes', face='left', why="fetches.  Is looking where it's already looked")
L('COFAGRIGUS', 21, 14, face='down', why="looking under itself, again"); L('DUSCLOPS', 15, 17, face='up', why="has its eye right down to the hole.  It fits the eye") 
L('GOLURK', 25, 14, face='left', why="isn't allowed on it.  He did stand on it, once.  That was three hundred years ago")
L('BANETTE', 6, 18, face='left', why="going through the ones left over.  There are eleven, and it's nearly finished, and nobody wants to talk about it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
