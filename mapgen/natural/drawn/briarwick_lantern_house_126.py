"""The Briarwick Lantern House (126).
WHOSE          Mother Aldreth's.  She's blind, and it's the brightest room in Briarwick.
THIS MORNING   Two hundred knots.
WHAT SHE'D RATHER YOU DIDN'T SEE   She can't tell when one of the lamps has gone out.  She asks people who come in, as if she were making conversation.
THE SHAPE      The middle of a tree, papered: lantern paper, stretched on a frame, all the way round.
THE THING      There's a cord at the height of her hand, post to post: door to loom, loom to kettle, kettle to bed.  It's how she gets about.  The lanterns on it are for you.
WHO ELSE       A Zubat.  They get on."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 20, 16
f = plan(W, H)
for y, a, b in ((6, 3, 12), (7, 2, 14), (8, 2, 14), (9, 2, 14), (10, 2, 14), (11, 3, 12), (12, 5, 10)): f[y, a:b + 1] = 'p'
h = Sketch(W, H, 59, rock('chalk'), "0-15| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_mauve')); h.wild[:] = False
papered(h, f, dict(p=('parchment', ['fl_mauve'], 3)), 'wl_moss')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ================================ THE CORD, and the slips on it.  Each knot's a name
def cord(y, x0, x1): T(17869, (x0, y)); T(17871, (x1, y)); [T(17870, (x, y)) for x in range(x0 + 1, x1)]
cord(8, 2, 5); cord(8, 9, 12); cord(10, 8, 10)
# ================================ THE LANTERNS, which are for you
T(5511, (5, 4), (7, 4), (9, 4), (12, 5), (6, 3), (8, 3), (11, 3), (4, 3), (13, 5), (2, 6)); P(('pf_glow', 6, 7), ('pf_glow', 10, 8), ('pf_glow', 2, 9), ('pf_glow', 9, 10))
# ================================ the loom that isn't for cloth, and what goes on it
P(('pf_p_loom', 5, 5)); P(('hb_banner', 10, 4))
# ================================ the kettle, and the bed
for j, r in enumerate(((16739, 16740, 16741), (16747, 16748, 16749))): [T(t, (2 + i, 4 + j)) for i, t in enumerate(r)]
T(16751, (3, 5))
for j, r in enumerate(((2878, 2879), (2886, 2887), (2894, 2895), (2902, 2903))): [T(t, (13 + i, 7 + j)) for i, t in enumerate(r)]
# ================================ for whoever's come to be told something
T(5147, (3, 10), (5, 10), (4, 11)); T('mn_sideboard', (12, 6)); T('mn_orchid', (12, 6)); P(('hb_boxes2', 11, 10))
L('ZUBAT', 8, 5, 'flies', [(8, 5)], face='down', why="can't see either.  They get on.  It tells her who's at the door")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
