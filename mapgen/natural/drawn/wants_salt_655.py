"""Wants Salt (655): the arch in the herbalist's yard, at Lake Sallow.
What it is: the herbalist's spring.  A round one, always just off the boil, and she does her drying down here because it's warm.
What's happened since: a Baltoy came by with a stone.  He said it was a soup stone, and if he could borrow the spring he'd make soup for everybody, out of nothing but that.  He had a taste.  He said it was nearly there.  He said it was a pity
there wasn't an onion.
The big thing: the soup.  It's as big as a room, and it's yellow, and it's got a stone in the middle of it.
Who's here: the Baltoy, stirring.  A Buneary, who had an onion.  Two Sandshrew with a sack of something, who've been told it'd bring it right out.  A Numel with a turnip he was saving.  A Pansear, who's the taster, and who's had eleven goes at
being sure.  A Capsakid, who was told he was needed for the soup, and has come.  And a Grimer, who only wanted to help.  They've had to have a word with the Grimer.
0 all of it.
Where things are: the candy's in with the sacks; the scale's by the Numel, he's put it down to carry the turnip; the spoon's the spoon."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Wants Salt"
W, H = 30, 30; P1 = K.P1
MOVED = {(4, 14): (4, 20), (22, 15): (27, 16), (9, 15): (14, 7)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 12), (4, 8), (8, 6), (11, 5), (18, 5), (20, 4), (25, 4), (28, 7), (29, 12), (28, 19), (26, 23), (20, 25), (17, 25), (17, 27), (14, 27), (14, 25), (9, 25), (4, 23), (2, 18))
bowl = A((7, 9), (21, 9), (24, 11), (25, 14), (24, 20), (21, 22), (9, 22), (6, 20), (5, 15), (6, 11))          # the crust's built a lip round it
pot = A((9, 11), (21, 11), (23, 14), (22, 18), (20, 20), (10, 20), (8, 18), (7, 14)); d.g[room] = '.'; d.g[pot] = '~'
d.area('_', (11, 22), (21, 22), (20, 25), (17, 25), (17, 27), (14, 27), (14, 25), (12, 25), on='.')
h = Sketch(W, H, 57, rock('sand'), "0-29| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'cs_wet_')], steps='sand', shade='e', hedge='dry', ground=[[P1('S_f1'), P1('S_f0')], [P1('S_f3'), P1('S_f1')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~room, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(room, bowl * 1, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~room | bowl & ~pot
h.dyes = {'y': pot}
def late(L, was=h.late):
    for y, x in np.argwhere(~room & (far > 3)): L[0, y, x], L[1, y, x] = P1('E_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
    for y, x in np.argwhere(bowl & ~pot & (L[2] == 0)): L[2, y, x] = 505
h.late = late
h.raws += [(1, 14 + i, 26, P1('st_sand%d' % i)) for i in range(3)] + [(z, x, 27, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the stone, the spoon, and what's gone in so far
P(('x_boulder_grey', 14, 14), ('nt_birch_v', 18, 9)); T('cs_wrockb0', (11, 17), (20, 13)); T('cs_wrockb1', (12, 13), (18, 18)); T('cv_shelf', (10, 15), (17, 13), (20, 17)); T('cs_wrock1', (14, 18))
# ---- the herbalist's own things: what she's drying, and what she's dried
P(('hb_dyeline', 21, 4), ('mn_console', 25, 6), ('lm_planter3', 12, 5), ('hb_barrel2', 27, 8), ('gl_lamp', 24, 5), ('mn_palm', 6, 7), ('pf_planter2', 9, 6)); T('mn_plinth', (27, 7)); T('mn_trough_l', (16, 5)); T('mn_trough_r', (17, 5)); T('hb_keg', (28, 10))
# ---- and what people have brought
T('wr_sacks', (3, 18), (4, 18), (3, 19)); P(('hb_boxes', 25, 21), ('hb_barrel', 4, 9), ('S_stal', 3, 11), ('S_stal', 28, 12)); T('cv_fung0', (8, 24), (3, 14)); T('cv_shelf', (9, 24)); T('S_rubble0', (20, 24), (10, 7)); T('S_rubble1', (12, 24), (26, 11), (5, 22))
L('BALTOY', 17, 8, 'flies', [(16, 8), (17, 8), (18, 8)], face='down', why="stirring.  It's his stone.  Says it's nearly there")
L('BUNEARY', 4, 15, face='right', why="had an onion")
L('SANDSHREW', 5, 21, face='right', why="brought the sack"); L('SANDSHREW', 7, 23, face='up', why="doesn't know what's in the sack")
L('NUMEL', 26, 15, face='left', why="has got a turnip he was saving")
L('PANSEAR', 12, 23, face='up', why="the taster.  Has had eleven goes at being sure")
L('CAPSAKID', 18, 23, face='up', why="was told he was needed for the soup.  Has come in his best")
L('GRIMER', 24, 23, face='right', turns=False, why="only wanted to help.  They've had to have a word with him")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
