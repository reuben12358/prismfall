"""Lumen West Gate (582).
WHOSE          Nobody's.  It's a gate.  They all go home at six, and the lamp doesn't.
THIS MORNING   Polished the plate.
WHAT THEY'D RATHER YOU DIDN'T SEE   How many people come in just to have a look at the lamp, and go out again.
THE SHAPE      The road goes right through the building: in at the west, round the corner, out at the south.  The building was put up round the road.
THE THING      Lamp number one's indoors.  It was here first.  There's a hundred of them, all the way out to the orchards, and when they wanted a gatehouse on this corner nobody would be the one to turn it off.  So it's got a roof on, and a rope
               round it, and a bench.
WHO ELSE       A Magnemite, going round it.  It's been going round it since it was lit."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 17, 13
f = plan(W, H)
box(f, 'p', 3, 5, 10, 8); box(f, 'g', 11, 5, 15, 10); box(f, 'r', 1, 9, 9, 11); box(f, 'r', 7, 12, 9, 12); box(f, 'p', 10, 9, 10, 10)
def pave(x, y): return 'lm_kerbS' if y == 8 and x < 10 else 'lm_kerbW' if x == 10 and y > 8 else 'lm_pave0'
h = Sketch(W, H, 60, rock('chalk'), "0-12| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('lm_pave0')); h.wild[:] = False
papered(h, f, dict(p=('parchment', ['lm_pave0'], 4), g=('parchment', ['fl_grey'], 4), r=('parchment', ['lm_road0', 'lm_road1'], 3)), 'wl_parchment')
for y in range(H):
    for x in range(W):
        if f[y, x] == 'p' and pave(x, y) != 'lm_pave0': h.raws.append((0, x, y, P1(pave(x, y))))
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ================================ LAMP NUMBER ONE
P(('lm_arclamp_num', 7, 4)); T('lm_bars_l', (6, 7)); T('lm_bars_r', (8, 7)); T('lm_bars_m', (7, 7)); P(('pf_glow', 5, 5), ('pf_glow', 8, 5), ('pf_glow', 6, 8)); P(('lm_bench', 4, 7), ('lm_bench', 9, 6))
# ================================ the board, the plate, and the tube
P(('lm_news', 3, 4)); T('lm_gearbox', (9, 9)); P(('lm_gen', 12, 4)); P(('pf_barricade', 4, 9))
# ================================ where they sit
P(('lm_monitors', 14, 4)); P(('lm_desk', 14, 7)); T('mn_dch_up', (14, 8)); P(('lm_plant', 15, 9)); [T('lm_counter_' + k, (11 + i, 8)) for i, k in enumerate('lr')]
T('lm_poster0', (5, 3)); T('lm_poster2', (10, 3))
L('MAGNEMITE', 7, 3, 'flies', [(6, 4), (7, 5), (8, 4), (7, 3)], face='down', why="is going round it.  It's been going round it since it was lit")
L('ELECTRIKE', 9, 6, 'flies', [(9, 6)], face='left', why="comes in to get warm.  It's got a whole bench")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
