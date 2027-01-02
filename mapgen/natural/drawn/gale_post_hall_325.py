"""Gale Post Hall (325), Skyreach.
WHOSE          The Post's.  The Post's the birds'.
THIS MORNING   A hundred and six sacks.
WHAT THEY'D RATHER YOU DIDN'T SEE   They've stopped mending the windows.  Something's always coming through them.
THE SHAPE      A round-ended shed with the sorting at one end, the public at the other, and a strip kept clear from wall to wall.
THE THING      The runway.  It comes in off the balcony, lit both sides, and goes straight past the counter and into a heap of sacks, for the ones who can't stop.  You cross it to buy a stamp.  You look both ways.
SMALL PLACES   Larch's corner, where nobody'd look at her.  The drawers, and one you don't touch.  The tubes, for anything too small to be worth a bird.
Scenes: the player comes up column 12, along row 12 to column 6, and up it; the raid's all in the east half, along the strip."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 25, 17
f = plan(W, H)
for y, a, b in ((5, 2, 21), (6, 1, 22), (7, 1, 22), (8, 1, 22), (9, 1, 23), (10, 1, 23), (11, 1, 23), (12, 1, 22), (13, 2, 21), (14, 4, 19), (15, 11, 13), (16, 11, 13)): f[y, a:b + 1] = 'h'
box(f, 's', 8, 9, 23, 11)                                                                   # the strip
h = Sketch(W, H, 60, rock('chalk'), "0-16| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_oak')); h.wild[:] = False
papered(h, f, dict(h=('parlour', ['fl_oak'], 4), s=('parlour', ['fl_tread'], 3)), 'wl_laurel')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ================================ THE STRIP: lights, and something to run into
T('fw_peg', (15, 8), (20, 8), (23, 9), (23, 11), (14, 12), (17, 12), (19, 12)); T('wr_sacks', (7, 9), (7, 10), (7, 11), (6, 9))
# ================================ THE COUNTER
T('lm_counter_l', (10, 8)); T('lm_counter_m', (11, 8), (12, 8), (13, 8)); T('lm_counter_r', (14, 8)); T('wr_dial', (12, 4)); P(('mn_books2', 10, 4), ('mn_books2', 13, 4))
# ================================ THE SORTING
P(('mn_console', 3, 7)); P(('hb_banner', 7, 3)); T('mn_sideboard', (1, 8), (1, 9), (1, 12)); [T(t, (x, 3 + j)) for x in (2, 3, 4, 5) for j, t in enumerate((540, 548, 556))]; T('wr_sacks', (2, 10), (2, 12), (3, 12), (1, 7), (1, 6))
# ================================ THE TUBES, the board, the globe
P(('lm_news', 17, 4), ('lm_gen', 19, 5), ('mn_console', 18, 8)); T('mn_globe', (15, 13)); P(('lm_bench', 4, 14), ('lm_bench', 16, 14)); T('wr_sacks', (18, 14), (19, 14), (21, 6)) 
P(('mn_window_bare', 9, 2), ('mn_window_bare', 15, 2), ('mn_window_bare', 18, 2), ('mn_window_bare', 6, 2)); T('mn_sconce', (8, 3), (16, 3)); T(2869, (9, 12), (20, 13), (5, 11))
# ================================ who's here
L('PIDGEOTTO', 21, 10, 'flies', [(21, 10), (9, 10)], face='left', why="the eleven o'clock from Elowen")
L('ROOKIDEE', 7, 10, 'flies', [(7, 10)], face='right', why="is the eleven o'clock from Isenmar.  It can't stop yet")
L('HOOTHOOT', 4, 4, 'flies', [(4, 4)], face='down', why="is nights")
L('DELIBIRD', 9, 13, face='up', why="has brought something back.  It was supposed to deliver it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
