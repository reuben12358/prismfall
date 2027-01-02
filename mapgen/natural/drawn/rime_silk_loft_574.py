"""The Rime-silk Loft (574), Frostwick.
WHOSE          A weaver of something that won't thaw.  Nor would her mother's.
THIS MORNING   Tried the kettle again.
WHAT SHE'D RATHER YOU DIDN'T SEE   Her great-grandmother put that in the kettle.
THE SHAPE      A narrow loft in a frozen tree, and the window doesn't shut, and it doesn't matter.
THE THING      It comes off the loom frozen and it stays frozen, and you can't fold it, so she stands it about the floor.  You go round it, like furniture.
WHO ELSE       A Froslass, who tries things on."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 20, 17
f = plan(W, H)
for y, a, b in ((5, 6, 11), (6, 4, 12), (7, 3, 13), (8, 3, 14), (9, 3, 14), (10, 4, 14), (11, 5, 12), (12, 5, 11), (13, 6, 10)): f[y, a:b + 1] = 'l'
h = Sketch(W, H, 59, rock('chalk'), "0-16| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_plank')); h.wild[:] = False
papered(h, f, dict(l=('frost', ['fl_plank'], 3)), 'wl_steel')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def sheet(y, *xs):
    """one of them: as long as it came off the loom, and up to your chin, and you can't push it over"""
    for k, x in enumerate(xs): T(17890 if k == 0 else 17892 if k == len(xs) - 1 else 17891, (x, y - 1), (x, y)); h.raws.append((2, x, y, 505))
# ================================ the loom, and what comes off it
P(('pf_p_loom', 4, 5)); sheet(9, 3, 4, 5); sheet(8, 9, 10, 11); sheet(10, 13, 14); sheet(11, 5, 6)
# ================================ the kettle
for j, r in enumerate(((13584, 13585, 13586), (13592, 13593, 13594), (13600, 13601, 13602), (13608, 13609, 13610))): [T(t, (9 + i, 3 + j)) for i, t in enumerate(r)]
h.raws.extend([(2, x, y, 505) for x in (9, 10, 11) for y in (4, 5, 6)]); h.raws.append((2, 10, 6, 16751))
T('hb_keg', (12, 6)); P(('fw_wood', 7, 5))
# ================================ what hasn't been spun yet, and somewhere to sit and look at it
P(('mn_window', 7, 2)); P(('pf_p_strand_w', 12, 3), ('pf_p_strand_w', 6, 3)); T('pf_p_silk1', (12, 11), (11, 11))
T('fw_icy0', (8, 2), (3, 4)); T('fw_icy1', (11, 2), (13, 4)); T('fw_icy2', (6, 2), (5, 3)); T('mn_sideboard', (14, 8)); T('mn_dt_cand', (14, 8))
# ================================ who's here
L('FROSLASS', 13, 7, 'flies', [(13, 7)], face='left', why="tries things on.  They all suit her.  She's never bought anything")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
