"""The King's Ices (696): the hole in the bank above the bridge over the frozen brook, in the Hoarwood.
What it is: when the King hunted here in August he wanted an ice, so they cut him an ice house in the bank by the brook, and a proper parlour on the front of it, and there were eleven flavours.
What made it: the King's masons, in a fortnight.  The front room's theirs.  The back's just where they dug for more room for ice.
What's happened since: nobody's hunted here for three hundred years, and it's not been August since either.  The ices got up.
The big thing: the counter.  They're all along it, in order, smiling.  There are tables laid.  There isn't a customer, because who in the Hoarwood wants an ice?
Who's here: six Vanillite on the counter and a Vanilluxe behind it.  One who's come round the front to lay a spoon straight.  An Ursaring, who came in to get out of the wind, sat down, and now doesn't like to leave.
And a Cubchoo with its nose to the glass, who's never had any money.
0 all of it.
Where things are: the candy's in the glass case with the other sweet things, round the side where you can reach in; the ether's on the ice at the back; the herb's what was going to be the twelfth flavour."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The King's Ices"
W, H = 30, 30; P1 = K.P1
MOVED = {(10, 6): (24, 13), (14, 8): (7, 6), (20, 9): (18, 7)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
shop = A((6, 12), (25, 12), (25, 22), (17, 22), (17, 27), (14, 27), (14, 22), (6, 22));
back = A((4, 6), (7, 4), (14, 4), (16, 6), (20, 6), (21, 8), (20, 9), (11, 9), (11, 13), (8, 13), (8, 10), (4, 9))
d.g[shop | back] = '.'; floor = d.g == '.'
d.area('_', (5, 6), (8, 5), (13, 5), (15, 7), (19, 7), (19, 8), (10, 8), (8, 9), (5, 8), on='.')
h = Sketch(W, H, 57, rock('slate'), "0-29| 0", d.text(), {}, roads=[('patch', 'gd_ice_')], steps='slate', shade='s', hedge='snow', ground=10395, ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[21:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 26, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
# ---- the King's floor
h.raws += [(0, int(x), int(y), P1('fl_seatile')) for y, x in np.argwhere(shop) if y < 26]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the counter, end to end, and the case at the end of it
T('lm_counter_l', (11, 15)); T('lm_counter_m', (12, 15), (13, 15), (14, 15), (15, 15), (16, 15), (17, 15), (18, 15), (19, 15)); T('lm_counter_r', (20, 15)); P(('lm_case', 21, 14), ('hb_fish', 23, 11), ('hb_tubs', 4, 5))
# ---- three tables laid, and the rope for the queue
for x, y in ((8, 18), (21, 19), (12, 20)): T('lm_table', (x, y)); T('mn_dch_right', (x - 1, y)); T('mn_dch_left', (x + 1, y))
T('mn_dt_plate', (8, 18), (21, 19), (12, 20)); T('lm_bars_l', (14, 17)); T('lm_bars_r', (17, 17)); T('lm_bars_m', (18, 17)); P(('lm_plant', 6, 13), ('lm_plant', 24, 17), ('lm_news', 18, 20), ('lm_topiary', 12, 11), ('lm_topiary', 19, 11))
# ---- the ice house
P(('cr_clear_t', 9, 4), ('cr_clear_e', 11, 4), ('cr_clear_t', 13, 4), ('cr_blue_e', 17, 5), ('cr_clear_e', 19, 6)); T('cr_clear_c', (15, 6), (4, 8), (10, 8))
L('VANILLITE', 11, 15, 'flies', [(11, 15)], face='down', why="plain.  Nobody's ever asked for plain")
L('VANILLITE', 13, 15, 'flies', [(13, 15)], face='down', why="strawberry"); L('VANILLITE', 14, 15, 'flies', [(14, 15)], face='down', why="strawberry as well.  There was a run on strawberry")
L('VANILLITE', 16, 15, 'flies', [(16, 15)], face='down', why="rose petal, for the Queen"); L('VANILLITE', 18, 15, 'flies', [(18, 15)], face='down', why="brown bread.  It's nicer than it sounds, and it's been waiting three hundred years to say so")
L('VANILLITE', 20, 15, 'flies', [(20, 15)], face='left', why="has gone to sleep smiling")
L('VANILLUXE', 16, 13, face='down', why="in charge.  Two scoops, so it counts as the manager")
L('VANILLISH', 9, 19, face='up', why="has come round the front to put a spoon straight.  Nobody's sat there.  It still wasn't straight")
L('URSARING', 20, 19, 'flies', [(20, 19)], face='right', why="only came in to get out of the wind.  They were so pleased that he sat down, and that was this morning, and now he doesn't like to leave")
L('CUBCHOO', 22, 16, face='up', why="nose on the glass.  It's got no money.  It's never got any money")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
