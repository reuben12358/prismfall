"""The Woodward's Hut (526), Gossamer Wood.
WHOSE          The Woodward's.  He cut the east trees for thirty years.  Now they're glass, and it won't burn and it cuts the axe.
THIS MORNING   Burnt a chair.
WHAT HE'D RATHER YOU DIDN'T SEE   He's burnt the other chairs as well.
THE SHAPE      One square room made of logs, and a wood store on the end of it.
THE THING      The wood store's full to the roof, and there isn't a stick in it that'll burn.  So he's burning the furniture.  You can see on the floor where everything was.
WHO ELSE       A Pineco, who was hanging in the last good tree, and has come in."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 20, 16
WAS = ((10, 6), (11, 6), (10, 7), (11, 7), (10, 8), (11, 8), (5, 9), (6, 9), (5, 10), (6, 10), (4, 9), (8, 5), (9, 5))               # the bed, the table and its chair, the dresser
f = plan(W, H); box(f, 'r', 4, 5, 11, 12); box(f, 's', 12, 7, 15, 10)
for x, y in WAS: f[y, x] = 'w'
h = Sketch(W, H, 59, rock('chalk'), "0-15| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_plank')); h.wild[:] = False
papered(h, f, dict(r=('pine', ['fl_plank'], 3), w=('pine', ['fl_oak'], 3), s=('pine', [14414], 3)), 'wl_saddle')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ================================ the fire, and what's going on it next
for j, r in enumerate(((16739, 16740, 16741), (16747, 16748, 16749), (16755, 16756, 16757))): [T(t, (7 + i, 3 + j)) for i, t in enumerate(r)]
T(16751, (8, 4)); P(('fw_wood', 9, 5)); T('mn_dch_left', (10, 6))                              # the last one
# ================================ where he sleeps, now
T(24335, (10, 9)); T(24336, (11, 9)); T('pf_p_silk1', (11, 8))
# ================================ he hasn't burnt the books
P(('mn_books', 5, 4)); T(2869, (6, 6)); T('cv_window', (10, 3)); T('mn_sconce', (4, 3)); T('hb_keg', (4, 12)); T('cv_tools', (4, 6))
# ================================ THE WOOD STORE
P(('cr_clear_t', 12, 6), ('cr_teal_t', 13, 6), ('cr_clear_t', 14, 6), ('cr_clear_t', 15, 6)); P(('cr_teal_t', 13, 7), ('cr_clear_t', 14, 7), ('cr_teal_t', 15, 7)); P(('cr_clear_t', 14, 8), ('cr_clear_t', 15, 8), ('cr_clear_t', 15, 9), ('cr_clear_t', 13, 8)); T('cr_teal_c', (14, 10)); T('cr_clear_c', (5, 7))
# ================================ who's here
L('PINECO', 11, 4, 'flies', [(11, 4)], face='down', why="was hanging in the last good tree, and came in with it.  He burnt the tree.  He didn't burn the Pineco")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
