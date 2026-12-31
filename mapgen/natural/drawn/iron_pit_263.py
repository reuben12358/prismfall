"""The Iron Pit (263).

ONE SENTENCE   When the iron ran out they were left with a very big hole, very good acoustics and a great many people who were used to hitting things.
THE BIG THING  The pit, sunk in the middle of the floor with a rail round it, and the hall that was dug to look down into it: the high gallery on the west, the two low ones on the east, and tonight a table along
               the north, where the owners' box would be, with eighteen flags behind it.
WHO            The regulars.  They were here before the Conclave and they'll be here after, and they've kept their seats.
SMALL PLACES   1. the ring, and the chalk on it   2. the high gallery, where the same people have sat for forty years   3. the shelf at the top on the east, that somebody keeps swept   4. the corner by the door:
               the slate, the announcer and his amplifier, and first aid   5. the table
0 the pit, 1 the floor, 2 the dais and the low gallery, 3 the shelf, 4 the high gallery."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 41, 33
F4 = lambda p: [[K.P1(p + '_f0'), K.P1(p + '_f1')], [K.P1(p + '_f2'), K.P1(p + '_f3')]]
h = Sketch(W, H, 57, rock('rust'), "0-32| 0", "0-32| 0 .*41", {}, roads=[('patch', 'E_floorpatch_')], steps='slate', shade='n', hedge='rust', ground=F4('L'))
B = lambda n, *b: h.ht.__setitem__(h.box(*b), n)
h.ht[:] = 1
B(2, 0, 0, 40, 8); B(3, 0, 0, 40, 1); B(4, 0, 0, 40, 0)                                                   # the dais, and the wall behind it
B(2, 0, 9, 8, 26); B(3, 0, 8, 7, 25); B(4, 0, 9, 6, 24); B(5, 0, 10, 1, 24); B(3, 0, 0, 1, 8); B(2, 0, 27, 1, 32)     # the high gallery
B(2, 32, 9, 40, 26); B(3, 33, 8, 40, 18); B(3, 39, 0, 40, 8); B(4, 39, 9, 40, 17); B(3, 39, 18, 40, 26); B(2, 39, 27, 40, 32)                         # the low ones
for n, a, b in ((2, 18, 22), (3, 17, 23), (4, 16, 24)): B(n, 0, 28 + n, a, 32); B(n, b, 28 + n, 40, 32)    # the way in
B(2, 0, 28, 3, 32); B(2, 37, 28, 40, 32)
B(0, 13, 13, 26, 24)
for x, y in ((13, 13), (26, 13), (13, 24), (26, 24)): h.ht[y, x] = 1
h.settle()
for x, y, w, n in ((19, 8, 3, 1), (9, 8, 2, 1), (30, 8, 2, 1), (3, 24, 3, 3), (35, 18, 2, 1), (34, 26, 3, 1), (18, 12, 5, 1), (18, 25, 5, 1)): h.flight(x, y, w, n, 'slate')
# ---- sand, and the chalk as they left it
E4 = F4('E'); h.raws += [(0, int(x), int(y), E4[y % 2][x % 2]) for y, x in np.argwhere((h.ht == 0) | h.box(13, 13, 26, 24))]
h.keep(263); C = h.old[:, 16:22, 16:25]; h.raws += [(z, 16 + i, 16 + j, int(C[z, j, i])) for z in (0, 1, 2) for j in range(6) for i in range(9)]
for y in (12, 25): h.raws += [(2, x, y, K.P1('qy_rail_' + ('w' if x in (13, 23) else 'e' if x in (17, 26) else 'm'))) for x in (*range(13, 18), *range(23, 27))]
# ---- the table, and eighteen flags
for n, x, y in (('lm_bar', 14, 5), ('lm_bar', 15, 5), ('lm_bar', 23, 5), ('lm_bar', 24, 5), ('mn_plinth', 11, 5), ('mn_plinth', 29, 5), ('fw_brazier', 13, 4), ('fw_brazier', 27, 4)): h.put(n, x, y)
for n, *xs in (('wr_ban_ash', 10, 24), ('wr_ban_ise', 12, 26), ('wr_ban_bone', 14, 28), ('hb_banner', 16, 30)):
    for x in xs: h.put(n, x, 2)
for n, *xs in (('lm_banner', 18, 33), ('lm_banner_w', 6, 22), ('cv_banner', 4, 35), ('fw_ban_e', 8, 32), ('fw_ban_i', 20, 37)):
    for x in xs: h.put(n, x, 0)
RUG = lambda x0, y0, x1, y1: [(1, x, y, K.P1('mn_rugR_' + ({y0: 'n', y1: 's'}.get(y, '') + {x0: 'w', x1: 'e'}.get(x, '') or 'c'))) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
h.raws += RUG(19, 4, 21, 7) + RUG(19, 27, 21, 32)
# ---- things, and why
for n, x, y in (('pf_logbench', 2, 13), ('pf_logbench', 2, 16), ('pf_logbench', 2, 19), ('pf_logbench', 2, 22), ('hb_keg', 5, 10), ('cv_lamp_on', 2, 9),                                     # the high gallery
                ('mn_plinth', 35, 11), ('mn_mat', 34, 12), ('pf_logbench', 37, 16), ('cv_lamp_on', 34, 9),                                                                                   # the shelf
                ('pf_logbench', 36, 20), ('pf_logbench', 37, 23), ('hb_boxes', 33, 24), ('hb_keg', 38, 25),                                                                                  # the low gallery
                ('fw_brazier', 11, 11), ('fw_brazier', 29, 11), ('fw_brazier', 11, 25), ('fw_brazier', 29, 25), ('cv_post', 9, 13), ('cv_post', 31, 13), ('cv_post', 9, 22), ('cv_post', 31, 22),    # what holds the roof up
                ('pf_signpost', 15, 26), ('hb_boxes', 12, 27), ('wr_rack', 10, 27), ('wr_rack', 9, 27), ('fw_brazier', 17, 28), ('fw_brazier', 23, 28), ('mn_gramophone', 26, 28),              # the corner by the door
                ('hb_barrel2', 30, 28), ('hb_washline', 31, 27), ('cv_cart', 34, 29), ('cv_tools', 6, 28), ('cv_cart', 5, 29)): h.put(n, x, y)
# ---- the regulars
L = h.life
L('LOUDRED', 27, 28, 'stands', face='down', why="the Announcer's; he doesn't need it, but it was a good deal"); L('AUDINO', 32, 29, 'stands', face='left', why='first aid; has seen worse; has seen worse tonight')
L('SLAKING', 2, 18, 'sleeps', why='has paid for this seat every year since the Pit opened and has yet to see a bout'); L('PRIMEAPE', 3, 14, 'stands', face='right', why='disagrees with the referee; there is no referee'); L('MANKEY', 3, 15, 'stands', face='right', why='disagrees with whatever Primeape disagrees with')
L('PANGORO', 2, 20, 'stands', face='right', why='chewing; has money on it'); L('SNUBBULL', 2, 14, 'stands', face='right', why='likes the front row')
L('MEDITITE', 36, 13, 'sleeps', why='is not asleep; is on the shelf, sweeping it in its mind'); L('HARIYAMA', 14, 15, 'walks', [(14, 21)], why='rakes the sand between bouts'); L('MAKUHITA', 25, 21, 'walks', [(25, 15)], face='up', why='does the other side, with a smaller rake')
L('TYROGUE', 24, 14, 'stands', face='left', why='watching their feet'); L('SCRAFTY', 10, 20, 'stands', face='right', why='leaning on the rail like it owns the rail'); L('SCRAGGY', 10, 21, 'stands', face='right', why='leaning, and has to stand on something to do it')
L('MACHOP', 30, 17, 'stands', face='left', why='next year'); L('ZUBAT', 12, 24, 'flies', [(30, 6), (34, 26), (7, 12)], why='lives in the roof, and wants everybody to go home'); L('NOSEPASS', 34, 20, 'stands', face='up', why='faces north, away from the bout; cannot help it', turns=False)
L('DIGLETT', 12, 29, 'bolts', why='was here before any of them')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
