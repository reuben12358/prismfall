"""Two Minds (855): the hole in the back wall of the Lightless Deep, round the corner from the block.
What it is: a Zweilous dug it.  A Zweilous has two heads, and they've never agreed about anything, and the first thing they didn't agree about was which way.
What made it: both of them.  The left head's tunnel goes along, turns, goes up, turns, and goes along.  The right head's goes wherever it smelt something.  They had one pair of feet between them, so they did a day each.
The big thing: it's a fork, and it doesn't matter.  They come out in the same room.
What's happened since: they've each got a bed in it, as far apart as the neck allows.  And it's nearly big enough to change, and when it does there'll be three of them: there's a third hole started in the back wall.
Who's here: it, in the middle of the room, not speaking to itself.  A Deino at the fork, which can't see, and has walked into the bit in between.  A Sableye who lives off the left one's tidy row and a Morpeko who lives off
what the right one drops.  A Crobat who goes round and round.
0 all of it.
Where things are: the candy's at the end of the left head's row, where it goes by size; the revive's down one of the right head's wrong turnings; the fang's in the third hole, and it's a new one."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Two Minds"
W, H = 38, 34; P1 = K.P1
MOVED = {(26, 8): (6, 14), (7, 13): (35, 22), (12, 10): (20, 4)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); B = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1)); d = Canvas(W, H, '#')
stem = B(18, 25, 20, 30) | A((16, 22), (24, 22), (22, 26), (17, 26))
neat = B(4, 22, 18, 24) | B(4, 8, 6, 24) | B(4, 8, 14, 10)
mess = S(4, (22, 24), (26, 24.6)) | S(3, (26, 24), (30, 22), (29, 19)) | S(4, (29, 19), (26, 18)) | S(3, (26, 18), (28, 15.5), (33, 15.5)) | S(3, (30, 22), (35, 22)) | S(4, (33, 15.5), (34.6, 11)) | S(3, (34.6, 11), (33, 6.5), (28, 5.6)) | S(3, (28, 5.6), (24, 8))
den = A((14, 6), (19, 6), (19, 4), (22, 4), (22, 6), (25, 7), (25, 11), (23, 13), (18, 13), (14, 12))
floor = stem | neat | mess | den; d.g[floor] = '.'
d.area('_', (16, 9), (22, 8), (24, 10), (22, 12), (17, 12), on='.')
h = Dyed(W, H, 57, rock('basalt'), "0-33| 0", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='basalt', shade='n', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.ht[22:] = np.minimum(h.ht[22:], 2); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 30, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the left head's: everything against the one wall, smallest first
T('S_rubble0', (15, 22)); T('S_rubble1', (13, 22)); T('L_rock0', (11, 22)); T('nt_rocks_s0', (9, 22)); T('nt_rocks_s2', (7, 22)); P(('cr_clear_e', 4, 19), ('cr_clear_t', 4, 16), ('cr_grey_t', 4, 12))
T('wr_bones0', (8, 8), (10, 8), (12, 8)); T('cr_clear_c', (4, 22))
# ---- the right head's: wherever it dropped it
T('wr_bones0', (26, 23), (28, 17), (34, 12)); T('wr_bones1', (29, 22), (28, 16), (33, 8)); P(('nt_boulder', 31, 21), ('x_boulder_slate', 25, 16), ('L_stal', 27, 24)); T('L_rock0', (30, 13), (27, 19), (28, 5)); T('L_rock1', (28, 21), (35, 9), (31, 7)); T('L_rubble0', (29, 18), (32, 15), (25, 24)); T('L_rubble1', (33, 23), (30, 6), (30, 16)); T('hb_rope', (24, 23)); T('mn_trunk_open', (34, 16)); T('cs_shell1', (30, 20))
# ---- the room: a bed each, and the third hole with its spoil still in front of it
T('tg_straw', (15, 7), (16, 7), (15, 8), (16, 8)); T('tg_straw', (23, 8), (24, 9), (23, 10), (24, 11), (22, 12), (26, 7)); P(('cr_pink_t', 18, 4), ('cr_pink_e', 24, 6)); T('S_rubble1', (20, 6), (21, 7)); T('nt_rocks_s1', (22, 7), (19, 7)); T('L_rubble1', (17, 12)); T('cr_pink_c', (15, 11), (21, 12))
T('pf_stepstone0', (17, 26)); T('L_rubble1', (19, 27), (16, 24))
L('ZWEILOUS', 20, 10, face='down', why="one of it's looking left and one of it's looking right, and that's how it's been since the spring")
L('DEINO', 19, 22, face='up', why="can't see.  Has walked into the bit in the middle, and is thinking about that")
L('SABLEYE', 9, 23, face='up', why="lives off the left one.  It takes one from the big end every night and moves the rest up")
L('MORPEKO', 26, 25, face='right', why="lives off the right one.  You only have to follow along behind")
L('CROBAT', 12, 23, 'flies', [(5, 23), (5, 9), (19, 8), (28, 6), (35, 10), (30, 16), (28, 19), (30, 22), (25, 24), (19, 25)], why="round and round.  In by the one and out by the other.  It's the best thing in Nadir")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
