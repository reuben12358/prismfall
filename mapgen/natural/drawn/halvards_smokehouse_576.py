"""Halvard's Smokehouse (576), Frostwick.
WHOSE          Halvard's, and his girl's when he's at the inn, and his father's boat's.
THIS MORNING   Six dozen eels.
WHAT THEY'D RATHER YOU DIDN'T SEE   It sank twice.
THE SHAPE      A low stone place, black at one end, with the smoke end behind a wall.
THE THING      The boat.  It never would keep the water out.  So they brought it up here and filled it, and it's never lost a drop.  Best brine tub in Frostwick.
WHO ELSE       A Tynamo, in with the eels.  It isn't for sale.  It doesn't know it isn't."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 20, 15
f = plan(W, H)
box(f, 's', 3, 5, 11, 9); box(f, 's', 4, 10, 9, 11); box(f, 'k', 12, 6, 15, 9)
h = Sketch(W, H, 59, rock('chalk'), "0-14| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_grey')); h.wild[:] = False
stone(h, f, dict(s=(['fl_flag'], 3), k=(['L_f0', 'L_f1'], 3)), 'ruin')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def block(x, y, *rows): [T(t, (x + i, y + j)) for j, r in enumerate(rows) for i, t in enumerate(r) if t]
# ================================ THE BOAT
block(8, 6, (12436, 12437, 12438), (12444, 12445, 12446))
# ================================ what goes in it, and what comes out
P(('hb_salt0', 10, 4), ('hb_barrels', 3, 7), ('hb_barrel2', 4, 10)); P(('hb_crates4', 3, 5))
# ================================ the smoke end
block(12, 3, (16736, 16737, 16738), (16744, 16745, 16746), (16752, 16753, 16754)); T(16751, (13, 4)); P(('pf_p_net', 14, 6), ('pf_p_net', 12, 8), ('pf_p_net', 14, 8))
T('mn_sconce', (5, 3), (9, 3)); T('hb_rope', (9, 11)); T('wr_sacks', (8, 5)); P(('hb_fish', 10, 8))
# ================================ who's here
L('TYNAMO', 9, 6, 'flies', [(9, 6)], face='left', why="came in with Tuesday's.  It isn't for sale.  Nobody's told it, and it's a bit worried")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
