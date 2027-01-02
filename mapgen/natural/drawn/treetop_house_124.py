"""Treetop House, and the chapel (124), Briarwick.  Two doors in the town, and two rooms that haven't met.

THE TREETOP.   An old man who wove Old Mother Loom's shroud, and then stopped.
THIS MORNING   Sat down at ten past six.
WHAT HE'D RATHER YOU DIDN'T SEE   He can't manage the ladder any more.
THE SHAPE      A nest of a room, as round as boards will go, with a bay out over the yard.
THE THING      Everything he owns is where he can reach it from one chair.  Except the loom.  The loom's over on the other side, by itself, in the best of the light.

THE CHAPEL.    The chaplain's, and he's gone out the back, because there's a child in it with a question.
THE SHAPE      Half a timber hall: tall, and plain, with the one round window.
THE THING      The painting isn't paint.  It's glass, let into the plaster: everything falling out of a white sky, and one clear one that hasn't fallen.  Somebody small has dragged the front pew out of the way and piled up every kneeler in
               the place under it, to have a closer look at the clear one."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 40, 18
f = plan(W, H)
for y, a, b in ((5, 6, 10), (6, 4, 11), (7, 2, 12), (8, 2, 12), (9, 2, 12), (10, 3, 11), (11, 4, 10), (12, 5, 9)): f[y, a:b + 1] = 't'                          # the nest
box(f, 'c', 26, 5, 32, 13); box(f, 'c', 33, 6, 36, 9); box(f, 'c', 27, 14, 31, 14)                                                                             # the chapel, and the bay with the window in
h = Sketch(W, H, 59, rock('chalk'), "0-17| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_parquet')); h.wild[:] = False
def glass(x, j, n, left, right):
    """the plaster behind the glass is white; the rest of the hall's timber"""
    return bit('wl_drape', x % 5, 4 if j == 0 else 3) if 28 <= x <= 32 and j < 3 else timber(x, j, n, left, right)
papered(h, f, dict(t=('pine', ['fl_parquet'], 3), c=(glass, ['fl_flag'], 4)), 'wl_saddle')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ================================ THE TREETOP.  The loom, and nothing near it
P(('pf_p_loom', 2, 7)); P(('mn_window', 4, 4), ('mn_window', 7, 2)); T('mn_ivy0', (2, 5)); T('mn_ivy1', (5, 3))
# ---- and everything else
for y in (7, 8, 9):
    for x in (8, 9, 10): h.raws.append((1, x, y, P1('mn_rugR_' + (('n' if y == 7 else 's' if y == 9 else '') + ('w' if x == 8 else 'e' if x == 10 else '') or 'c'))))
P(('mn_books', 9, 4), ('mn_sofaG', 10, 7)); T('mn_sideboard', (10, 5)); T('mn_tea', (11, 9)); T('mn_dt_cand', (10, 5)); T('lm_junk1', (11, 6)); T(5147, (9, 10)); T('mn_hatboxes', (10, 10)); T('mn_chair_right', (7, 7)); T('wr_sacks', (11, 10)); T('mn_sconce', (10, 3)); P(('mn_palm', 12, 8))
# ================================ THE CHAPEL.  The sky, and what came out of it
T('cr_clear_c', (30, 2)); T('cr_purple_c', (28, 2)); T('cr_blue_c', (32, 2)); T('cr_red_c', (29, 3)); T('cr_yellow_c', (31, 3)); T('cr_green_c', (28, 4)); T('cr_orange_c', (32, 4)); T('cr_pink_c', (30, 4))
T(24257, (29, 5)); T(24258, (30, 5)); T(24259, (31, 5)); P(('mn_oculus', 33, 2)); P(('mn_candelabra', 32, 5))
for j, r in enumerate(((5876, 5877, 5878), (5884, 5885, 5886))): [T(t, (34 + i, 4 + j)) for i, t in enumerate(r)]                       # the way he went
P(('mn_palm', 36, 7)); T('mn_sideboard', (33, 9)); T('mn_orchid', (33, 9))
T('pf_p_silk1', (28, 5), (28, 6), (27, 5))
T('mn_dch_up', (26, 9), (27, 9), (31, 9), (32, 9), (26, 11), (27, 11), (31, 11), (32, 11), (31, 7), (32, 7)); T('mn_dch_right', (26, 7))
L('NATU', 8, 10, face='up', why="fetches.  It's been trained to bring him one thing at a time, and it brings him what it thinks he ought to have")
L('COTTONEE', 28, 5, 'flies', [(28, 5)], face='down', why="is the last cushion.  It thought it was helping")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
