"""The Command Pavilion (928).
It's on the camp's own tileset (56, not 59: the same sheet), because it's pitched on the camp's own sand.
What it is: a tent pretending to be a throne room.  There's red canvas for a wall and somebody's best carpets for a floor, and the sand's still coming in underneath.
The big thing: the canvas, that sweeps down from one pole to the ground on both sides, and in front of it, laid across the middle so that you have to talk over it, the war itself: a lacquer table with the western dunes on it
in real sand, a white stone, a red one, and a line of salt.
Who's here: the ones he can't do without.  A Chandelure, because it was easier to bring than a chandelier.  A Haxorus with its chin on the ground, that's had the same place by his chair since he was nine.  A Klefki that's
been given the key to the cage and couldn't be happier.  Two Charcadet on the door who've been told not to breathe.
The small places: the cage, too big for a hawk; the brazier, with nothing near it, because nobody likes to stand there; the corner he sleeps in, that's a cot and a book; the desk where he signs things, and he's signed eleven;
what came off a sledge.  The carpets don't match.  They're from all over, and that's the point of them."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 24, 18; P1 = K.P1; DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
C = lambda: Canvas(W, H, '.')
h = Sketch(W, H, 56, rock('sand'), "0-17| 0", C().text(), {}, water=('auto', 'Sea(Grass)', 'rejuvenation'), ground=DIRT)
# ---- the floor of it: a long tent, bellied out on the left where the cage had to go, with a porch
floor = C().area('#', (2, 5), (4, 3), (21, 3), (23, 5), (23, 11), (21, 13), (18, 14), (15, 15), (14, 17), (10, 17), (10, 15), (6, 15), (3, 13), (2, 11)); floor[13:17, 10:14] = True
raw = lambda z, x, y, t: h.raws.append((z, x, y, t))
far = ND.distance_transform_cdt(~floor, 'chessboard')
for y, x in np.argwhere(~floor):                                            # outside it's night, and deeper the further you look
    raw(0, x, y, P1('F_m%da' % min(3, far[y, x] // 2))); s = lambda i, j: 0 <= y + j < H and 0 <= x + i < W and floor[y + j, x + i]
    raw(1, x, y, P1('H_E') if s(1, 0) else P1('H_W') if s(-1, 0) else P1('H_Nm') if s(0, -1) else 0); raw(2, x, y, themes.SEAL)
# ---- the canvas: every pleat runs in to the pole.  It's cut from the same cloth as the tent outside
def canvas(x, foot, c):
    """one breadth of it, down to row `foot`: c is 0 the hem on the left, 1 left of the pole, 2 the pole, 3 right of it, 4 the hem on the right"""
    for j, t in enumerate((22969, 22974, 22979)):
        y = foot - 2 + j; raw(0, x, y, P1('F_m0a')); raw(1, x, y, t + c if not (c == 2 and j == 2) else 22980); raw(2, x, y, themes.SEAL)
canvas(2, 4, 0); canvas(3, 4, 1)
for x in (4, 5, 6, 7, 8, 9, 10, 11): canvas(x, 2, 1)
canvas(12, 2, 2)
for x in (13, 14, 15, 16, 17, 18, 19, 20): canvas(x, 2, 3)
canvas(21, 4, 3); canvas(22, 4, 4)
# ---- the carpets, one over another
def carpet(f, x0, y0, x1, y1, z=1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): raw(z, x, y, P1('%s_%s' % (f, ('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '') or 'c')))
carpet('lm_carpet', 10, 11, 13, 16); carpet('mn_rugR', 8, 7, 14, 10); carpet('lm_carpet', 10, 3, 14, 6); carpet('mn_rugG', 16, 3, 20, 6); carpet('mn_rugB', 15, 9, 19, 12)
# ---- the map table: lacquer round the edge, the western dunes in the middle
for i, x in enumerate(range(9, 14)):
    raw(0, x, 8, DIRT if 0 < i < 4 else P1('lm_carpet_' + ('w' if i == 0 else 'e'))); raw(1, x, 8, P1('wr_ripple%d' % (i % 3)) if 0 < i < 4 else 0); raw(2, x, 8, themes.SEAL)
    raw(0, x, 9, P1('mn_rugR_c')); raw(1, x, 9, P1('H_base' + ('w' if i == 0 else 'e' if i == 4 else 'm'))); raw(2, x, 9, themes.SEAL)
raw(2, 10, 8, rock('ice')['heap'][0]); raw(1, 11, 8, P1('fw_crack0')); raw(2, 12, 8, P1('cr_red_c'))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- behind the table: the stand with nothing on it, his chair, the two poles, and what's hung on them
P(('lm_cradle_cold', 12, 4), ('cv_post', 9, 5), ('cv_post', 15, 4), ('wr_ban_ash', 10, 1), ('wr_ban_ash', 14, 1), ('mn_armour', 13, 3)); h.tile('mn_chairR_down', (11, 5))
# ---- the cage.  The door's open; there's nobody in it, most nights
for x in range(4, 9): h.tile('qy_rail_' + ('w' if x == 4 else 'e' if x == 8 else 'm'), (x, 4))
h.tile('cv_chain', (4, 3)); h.tile('wr_sacks', (5, 3))
# ---- the brazier
P(('pf_glow', 5, 6), ('fw_brazier', 6, 6));
# ---- where he sleeps
h.put('mn_sofa', 18, 4); P(('mn_books', 20, 2), ('mn_candelabra', 17, 2), ('mn_coat', 16, 3)); h.tile('mn_trunk', (20, 5)); h.tile('mn_trunk_open', (21, 6))
# ---- where he signs things
P(('mn_console', 16, 10), ('mn_candelabra', 18, 9)); h.tile('mn_chairR_up', (17, 11))
# ---- what came off a sledge
P(('hb_boxes', 20, 10), ('wr_ban_ise_t', 21, 8), ('wr_rack', 22, 8)); h.tile('mn_trunk', (19, 12))
# ---- the way in
P(('wr_rack', 4, 9), ('wr_rack', 5, 9), ('hb_barrel2', 3, 9), ('fw_brazier', 9, 11), ('fw_brazier', 14, 11), ('pf_logbench', 6, 12))
P(('pf_glow', 8, 11), ('pf_glow', 14, 11))
# ---- and the sand, that comes in under the edge whatever they do
h.tile('wr_ripple0', (2, 8), (3, 12), (22, 10)); h.tile('wr_ripple1', (2, 9), (4, 12), (21, 12)); h.tile('wr_ripple2', (2, 7), (5, 13), (22, 11), (18, 13))
# ---------------- who's here
L = h.life
L('CHANDELURE', 11, 7, 'flies', path=[(10, 7)], face='down', why='is the chandelier.  They tried bringing one and this was easier')
L('HAXORUS', 14, 6, 'sleeps', face='left', why='has slept by his chair since he was nine and it was the size of a cat')
L('KLEFKI', 5, 5, 'stands', face='left', why='has been given the key of the cage to look after, and has never been so happy')
L('CHARCADET', 9, 13, 'stands', face='right', why='on the door.  Has been told not to breathe')
L('CHARCADET', 14, 13, 'stands', face='left', why='on the door.  Is breathing')
L('TALONFLAME', 16, 7, 'stands', face='left', why='waits for the next order to come across the table')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
