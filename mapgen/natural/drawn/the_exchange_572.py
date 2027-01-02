"""The Exchange (572), Frostwick.
WHOSE          A woman who's never taken money, and a boy from the Mart who's supposed to.
THIS MORNING   Let them out for a fly round.
WHAT THEY'D RATHER YOU DIDN'T SEE   He's sold one thing.  It was to her.
THE SHAPE      The biggest hollow tree in Frostwick.  It goes straight up, and nobody's been to the top.
THE THING      It's too cold out there for bees.  So the hives come in when the snow does, and stand along the back wall till spring, and they've got to fly somewhere.  She'd brought her market stall in the year before, for the same reason, awning and
               all, and it stayed.
WHO ELSE       The bees.  They were here first, if you ask them, and you can't, because they're busy."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 21, 16
WAIVE = ((4, 5),)                                                                           # the boy from the Mart: you used to have to talk to him across the counter.  You can come round the end of it now
f = plan(W, H)
for y, a, b in ((5, 3, 14), (6, 2, 16), (7, 2, 17), (8, 2, 17), (9, 3, 17), (10, 3, 16), (11, 5, 14), (12, 7, 13)): f[y, a:b + 1] = 't'
def bark(x, j, n, left, right): return (4952 if not left else 4954 if not right else 4953) if j == 0 else (4936 if not left else 4938 if not right else 4937) if j == n - 1 else (4944 if not left else 4946 if not right else 4945)
h = Sketch(W, H, 59, rock('chalk'), "0-15| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_parquet')); h.wild[:] = False
papered(h, f, dict(t=(bark, ['fl_parquet'], 4)), 'wl_slate')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def hive(x, y): [T(t, (x + i, y + j)) for j, r in enumerate(((557, 558), (565, 566))) for i, t in enumerate(r)]
# ================================ THE HIVES
hive(7, 4); hive(9, 4); hive(14, 5); hive(15, 7)
# ================================ HER STALL
P(('fw_stall_i', 11, 4))
# ================================ HIS COUNTER, and nobody at it
T('lm_counter_l', (3, 6)); T('lm_counter_m', (4, 6)); T('lm_counter_r', (5, 6)); P(('sh_crates', 2, 8))
# ================================ what's been brought in: oil one side, silk and furs the other
P(('hb_barrel', 16, 8), ('hb_barrel2', 15, 9), ('hb_cask', 4, 9)); P(('mn_rail', 12, 9)); T('wr_sacks', (6, 11), (5, 11)); T('pf_p_silk1', (13, 11), (14, 11)); P(('cv_ladder', 6, 1), ('cv_ladder', 6, 3)); T('cv_window', (4, 2), (11, 2))
# ================================ who's here
L('COMBEE', 7, 7, 'flies', [(7, 7), (9, 9), (14, 8), (13, 6)], face='right', why="honey, in")
L('COMBEE', 9, 6, 'flies', [(9, 6), (6, 8), (8, 9)], face='down', why="was told left at the Mart")
L('COMBEE', 15, 6, 'flies', [(15, 6), (12, 8), (16, 9)], face='left', why="has found the sugar")
L('VESPIQUEN', 9, 3, 'flies', [(9, 3)], face='down', why="doesn't go out.  Receives")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
