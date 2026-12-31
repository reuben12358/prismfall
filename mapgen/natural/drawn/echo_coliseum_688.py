"""The Echo Coliseum (688).
ONE SENTENCE   There's nobody there, and it's full.
THE BIG THING  The bowl.  Six rings of stone going down to a floor of sand, and in every seat there's a crystal: they've grown in rows, the small ones in front, with the aisles left clear, and that's what kept the noise.
WHO            Whoever came to fight and found there was already a crowd.  And one that sits in the front row and thinks nobody's noticed.
SMALL PLACES   1. the front row   2. the seam, where the burst came down through the seats   3. the bell   4. the dais, and what's left on it
4 the sand, 5 to 9 the seats, 10 the ground outside, 14 the gorge."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 74, 58
yy, xx = np.mgrid[0:H, 0:W]
# ================================ the gorge, and the road in from the Tailings
z = np.full((H, W), 14); g = Canvas(W, H, '#'); G = g.area
G('.', (33, -1), (42, -1), (42, 6), (48, 8), (58, 9), (66, 13), (69, 20), (68, 33), (70, 42), (66, 50), (57, 54), (44, 55), (30, 56), (17, 54), (8, 49), (5, 40), (7, 29), (4, 20), (9, 13), (20, 9), (29, 8), (33, 6)); z[g.g == '.'] = 10
# ================================ the bowl: six rings, each a bit less round than the one outside it
RINGS = [(24.8, 16.8, 9), (21.4, 13.6, 8), (19.2, 11.8, 7), (16.4, 9.8, 6), (14.6, 7.8, 5), (11.4, 5.8, 4)]
for a, b, v in RINGS: z[((xx - 37) / a) ** 2 + ((yy - 34) / b) ** 2 <= 1] = v
d = Canvas(W, H, '.'); A = d.area; R = d.run
bowl = ((xx - 37) / 26.5) ** 2 + ((yy - 34) / 18.5) ** 2 <= 1; sand = ((xx - 37) / 11.4) ** 2 + ((yy - 34) / 5.8) ** 2 <= 1
d.g[~bowl | sand] = '='
d.g[(z == 14) & (yy < 46)] = '#'; A('_', (35, -1), (40, -1), (40, 17), (35, 17))
A('#', (4, 20), (10, 17), (10, 23), (7, 27), (8, 38), (5, 40)); A('#', (64, 14), (70, 20), (69, 32), (66, 26), (65, 19)); 
A('v', (12, 17), (20, 13), (24, 14), (19, 17), (16, 20), (13, 23), (11, 21)); A('v', (54, 12), (60, 13), (63, 18), (60, 20), (57, 16)); A('v', (10, 40), (12, 42), (14, 47), (19, 51), (13, 49), (9, 44)); A('v', (64, 38), (67, 39), (64, 45), (57, 50), (60, 45), (62, 42)); A('v', (32, 52), (45, 52), (48, 54), (36, 55), (30, 54))
G4 = [[K.P1('S_f1'), K.P1('S_f3')], [K.P1('S_f0'), K.P1('S_f2')]]
h = Sketch(W, H, 60, rock('basalt'), "0-57| 0", d.text(), dict(v='tg_ash'), wood=['x_pine_ash', 'x_dead_ash'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'pale'), ('patch', 'E_floorpatch_')], steps='basalt', shade='e', hedge='ash', ground=G4)
h.ht[:] = z; h.settle()
for y in (17, 20, 22, 24, 26, 28): h.flight(35, y, 5, 1, 'basalt')                                          # the way down
for y in (40, 42, 44): h.flight(35, y, 5, 1, 'basalt')                                                        # and up the other side, as far as the dais
for y in (21, 23, 25, 27, 29): h.flight(28, y, 2, 1, 'basalt'); h.flight(45, y, 2, 1, 'basalt')               # and one either side
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
def row(size, y, *xs, c='clear'):
    """who's sitting where: the squares they've got"""
    for x in xs: h.put('cr_%s_%s' % (c, size), x, y - (K.STAMPS['cr_%s_%s' % (c, size)]['h'] - 1))
# ================================ the house, from the back row down.  The gaps are where somebody got up
row('t', 21, 31, 32, 34, 40, 42, 43); row('t', 22, 27); row('t', 23, 31, 33, 34, 41, 43); row('e', 23, 32, 40); row('t', 24, 23)
row('e', 25, 31, 32, 34, 40, 41, 42); row('e', 26, 20); row('c', 27, 31, 32, 34, 40, 41, 43); row('c', 28, 30, 44); row('e', 27, 26); row('e', 29, 23)
# ---- the west side and the east
row('t', 33, 16); row('t', 35, 16); row('t', 38, 17); row('e', 31, 21); row('e', 33, 21); row('e', 34, 21); row('e', 36, 21); row('c', 32, 23); row('c', 33, 23); row('c', 35, 23); row('c', 36, 24); row('e', 29, 17); row('e', 25, 21); row('e', 38, 22); row('e', 28, 18); row('c', 38, 25)
row('t', 33, 58); row('t', 36, 58); row('t', 38, 57); row('e', 32, 53); row('e', 33, 53); row('e', 35, 53); row('e', 37, 53); row('c', 31, 50); row('c', 32, 51); row('c', 34, 51); row('c', 35, 51); row('c', 37, 50); row('e', 26, 54); row('e', 27, 48); row('e', 29, 51); row('e', 29, 57); row('e', 28, 56); row('e', 25, 53)
# ---- the far side, from behind
row('c', 41, 28, 29, 31, 32, 34); row('e', 43, 28, 30, 31, 33, 34); row('e', 43, 40, 42, 43, 45, 46); row('t', 45, 31, 32, 34); row('t', 45, 40, 42, 43); row('t', 47, 29, 31, 32, 34, 40, 41, 43, 45); row('t', 49, 27, 30, 33, 42, 47)
# ================================ the seam: it came down out of the north-east, through the seats, and stopped at the ring
row('t', 13, 54, c='purple'); row('e', 16, 51, c='purple'); row('t', 19, 47, c='purple'); row('e', 22, 47, c='purple'); row('t', 24, 51, c='purple'); row('c', 23, 49, c='purple'); row('c', 26, 45, c='purple'); row('c', 30, 44, c='purple'); row('c', 31, 42, c='purple'); row('c', 32, 41, c='purple')
# ================================ the ring
for y in range(31, 38):
    for x in range(32, 43):
        c = (0 if x == 32 else 2 if x == 42 else 1) + (0 if y == 31 else 16 if y == 37 else 8)
        if c != 9: h.tile(5280 + c, (x, y))
for j in range(3):
    for i in range(3): h.tile(5283 + i + 8 * j, (36 + i, 33 + j))
P(('vb_bell', 30, 28), ('mn_shards', 39, 32), ('mn_shards', 35, 36), ('mn_shards', 44, 33), ('pf_logbench', 28, 36), ('hb_keg', 27, 33))
# ================================ the dais
P(('mn_case_m', 37, 46), ('nr_col', 35, 45), ('nr_col', 39, 45), ('fw_brazier', 33, 38), ('fw_brazier', 41, 38))
# ================================ the way in, and who used to stand along it
for x, y in ((34, 0), (40, 0), (34, 3), (40, 3), (40, 6), (34, 10), (40, 10), (40, 13), (34, 15), (40, 15)): h.put('nr_col', x, y)
P(('nr_colfall', 31, 12), ('pf_signpost', 34, 7), ('pf_stall3', 43, 11), ('hb_tables', 47, 12), ('hb_barrel', 42, 12), ('hb_boxes', 46, 10), ('nr_ruin', 28, 11), ('nr_wall_w', 25, 13), ('nr_wall_m', 26, 13), ('nr_wall_e', 27, 13))
# ================================ the monk's flame, and his tent
P(('fw_brazier', 24, 19), ('wr_tent_w', 21, 14), ('pf_logbench', 24, 16))
# ================================ outside: what the mines tipped here once they'd stopped coming to watch
P(('x_boulder_basalt', 14, 26), ('x_boulder_basalt', 11, 34), ('x_boulder_basalt', 62, 25), ('x_boulder_basalt', 65, 35), ('x_boulder_basalt', 24, 53), ('x_boulder_basalt', 50, 52), ('cr_clear_t', 11, 30), ('cr_clear_e', 12, 31), ('cr_clear_c', 63, 30), ('cr_clear_t', 64, 28), ('cr_purple_c', 55, 14), ('cv_cart', 20, 11), ('nr_colfall', 15, 24))
h.tree('x_dead_ash', 50, 13); h.tree('x_pine_ash', 26, 10); h.tree('x_tree_ash', 61, 22); h.tree('x_dead_ash', 12, 37); h.tree('x_pine_ash', 63, 33); h.tree('x_tree_ash', 15, 15); h.tree('x_dead_ash', 40, 53); h.tree('x_pine_ash', 16, 52); h.tree('x_tree_ash', 57, 53); h.tree('x_dead_ash', 5, 52); h.tree('x_pine_ash', 69, 53); h.tree('x_tree_ash', 30, 56); h.tree('x_pine_ash', 64, 48); h.tree('x_dead_ash', 11, 45)
L = h.life
# ---- who got a seat
L('CARBINK', 33, 27, face='down', why='in the front row, in a gap, being very still'); L('GASTLY', 41, 21, face='down', why='in the back row; it came with somebody'); L('GASTLY', 33, 25, face='down', why='a good seat, on the aisle side')
L('WHISMUR', 25, 45, face='up', why='heard it from the Tailings, and has not made a sound since it sat down'); L('NOIBAT', 24, 20, 'flies', [(20, 40), (52, 44), (54, 24), (24, 20)], why='round and round the bowl; it can see every one of them')
# ---- who came to fight
L('HITMONTOP', 36, 36, 'grazes', why='practises, and stops, and listens, and practises'); L('MACHOP', 29, 32, face='right', why='sparring'); L('TYROGUE', 30, 32, face='left', why='sparring; thinks the noise is for him')
L('MIENSHAO', 60, 33, face='left', why='watches from the ring outside, on one leg'); L('MEDICHAM', 13, 34, face='right', why='opposite; they are not speaking'); L('CHATOT', 35, 30, face='down', why='by the bell.  Says what the stone says, a bit wrong')
# ---- who won't go in
L('LUCARIO', 33, 16, face='down', why='can feel how many there are'); L('PANGORO', 45, 14, face='up', why='in the queue for the pie stall, which shut thirty years ago')
L('SABLEYE', 50, 16, face='right', why='eating the seam from the top end')
L('DUSCLOPS', 40, 48, face='up', why='shows people to their seats')
L('STUFFUL', 57, 14, 'grazes', why='has found the soft grass'); L('CUBONE', 14, 20, 'grazes', why='bangs its bone on the wall and gets an answer')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
