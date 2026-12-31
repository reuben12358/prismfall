"""The Glassfall Memorial Garden (489).
What it is: forty people were up on the wall for the bell when the window came down, and they're still there.  This is the garden that looks down on them.
The big thing: over the south rail, on stone nobody sweeps: thirty-two of them.  The other eight are through on the far side, in the Scar, and that's all forty.
The other thing: a round pool, kept very clean, with a wreath laid all the way round it.  Forty white flowers, and one place left open, about as wide as a child.
It's the only garden in the city that isn't pink.  Yew, box, and white.  One blossom tree has got in, and they've let it.
Who's here: the ones whose people are over the rail.  They come every day; a Stoutland doesn't go home.
The small places: the terrace at the west end, where you can see the water from, and where there's somewhere for everybody to sit; the three stones along the top; the keeper's corner.
Heights: 0 the Scar, 2 the garden, 6 the stones."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P1 = K.P1; PALE, SLATE = themes.TINT['street_pale'][0], themes.TINT['street_slate'][0]
class Garden(Sketch):
    """the paving goes on under whatever stands on it, instead of turf"""
    def late(self, L):
        for ch, a in (('_', PALE), ('=', SLATE)):
            for y, x in np.argwhere((self.c == ch) & ~self.wet):
                if L[1, y, x] == a or a + 48 <= L[1, y, x] < a + 51: L[1, y, x], L[0, y, x] = 0, L[1, y, x]
                elif L[0, y, x] < 28400: L[0, y, x] = a
        super().late(L)
d = Canvas(52, 44, '#'); A = lambda *p: d.area('.', *p)
# ---- the stones' lawn along the top, the garden, and the Scar, which goes on out of sight
A((9, 5), (44, 5), (46, 10), (43, 15), (12, 15), (8, 11)); A((4, 19), (9, 18), (42, 19), (45, 23), (44, 30), (45, 36), (41, 39), (22, 39), (19, 33), (5, 33), (3, 27)); A((0, 20), (5, 20), (5, 25), (0, 25)); A((0, 35), (20, 35), (22, 41), (52, 41), (52, 45), (0, 45))
# ---- paving
d.run('_', 3, (12, 10.5), (41, 10.5)); d.area('_', (16, 10), (20, 10), (20, 15), (16, 15)); d.area('_', (34, 10), (38, 10), (38, 15), (34, 15)); d.area('_', (11, 8), (16, 8), (16, 11), (11, 11)); d.area('_', (37, 8), (42, 8), (42, 11), (37, 11)); d.area('_', (23, 8), (31, 8), (31, 11), (23, 11))
d.area('_', (10, 19), (20, 19), (20, 26), (20, 29), (12, 29), (10, 27)); d.run('_', 3, (-1, 22.5), (12, 22.5)); d.run('_', 2, (36, 19), (36, 24), (38, 27), (37, 32), (34, 35), (27, 35), (21, 32), (15.5, 30.5), (15.5, 28))
d.area('=', (0, 35), (20, 35), (22, 41), (52, 41), (52, 45), (0, 45))
# ---- the spring, the fall, and the round pool
d.area('~', (24, 13), (30, 13), (30, 15), (29, 15), (29, 20), (25, 20), (25, 15), (24, 15)); d.area('~', (24, 19), (31, 19), (33, 21), (34, 24), (33, 28), (31, 30), (24, 30), (22, 28), (21, 25), (22, 21))
COVER = d.text()
h = Garden(52, 44, 60, rock('chalk'), "0-43| 0", COVER, {}, wood=['nt_conifer'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'slate')], steps='chalk')
for i in range(4): edge(h, 6 - i, (0, 13 + i), (6, 14 + i), (11, 15 + i), (41, 15 + i), (44, 16 + i), (48, 17 + i))
for i in range(2): edge(h, 2 - i, (0, 33 + i), (19 - i, 35 + i), (22 - i, 39 + i), (44, 39 + i))
h.settle(); h.wet &= h.c == '~'; h.wild &= (h.ht == 0) | (h.ht == 2) | (h.ht == 6)
for x in (16, 34): h.flight(x, 15, 4, 4, 'chalk')
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
WHITE_ = 4941
def bed(x0, y0, x1, y1, *t):
    """box, clipped, and something inside it"""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile((4852 if x == x0 else 4854 if x == x1 else 4853) if y in (y0, y1) or x in (x0, x1) else t[(x - x0) % len(t)], (x, y))
def course(x0, x1, y, *rows):
    for j, n in enumerate(rows):
        for x in range(x0, x1 + 1): t = n + ('m' if x0 < x < x1 or x in (0, 51) else 'w' if x == x0 else 'e'); h.raws += [(0, x, y + j, PALE), (1, x, y + j, P1(t)), (2, x, y + j, 0)]
    h.clear(x0, y, x1, y + len(rows) - 1)
# ---- the wreath: forty.  The two squares at the bottom, (27, 30) and (28, 30), have nothing on them, and that's on purpose
for x, y in ((22, 19), (23, 19), (32, 19), (33, 19), (21, 20), (22, 20), (33, 20), (34, 20), (21, 21), (33, 21), (34, 21), (20, 22), (21, 22), (34, 22), (20, 23), (34, 23), (20, 24), (34, 24), (20, 25), (34, 25), (20, 26), (34, 26), (20, 27), (21, 27), (33, 27), (34, 27), (21, 28), (33, 28),
             (21, 29), (22, 29), (32, 29), (33, 29), (22, 30), (23, 30), (24, 30), (25, 30), (26, 30), (29, 30), (30, 30), (31, 30)): h.tile(WHITE_, (x, y))
# ---- the three stones.  The names are on the middle one; the other two are for flowers
course(11, 15, 5, 'lmw_face', 'lmw_face', 'lmw_base'); course(37, 41, 5, 'lmw_face', 'lmw_face', 'lmw_base'); course(22, 31, 4, 'lmw_lip', 'lmw_face', 'lmw_face', 'lmw_base')
put(('lm_statue', 26, 6), ('pf_signpost', 21, 11), ('gl_lamp', 22, 8), ('gl_lamp', 31, 8), ('lm_bench', 24, 8), ('lm_bench', 29, 8)); [h.tile(P1('mn_petals'), (x, 8)) for x in (12, 13, 15, 37, 39, 40)]
bed(17, 5, 20, 7, WHITE_); bed(33, 5, 35, 7, WHITE_); tree('nt_conifer', (9, 12), (43, 7)); put(('lm_bench', 13, 13), ('lm_bench', 40, 13)); bed(20, 13, 22, 13); bed(31, 13, 33, 13)
# ---- the terrace: somewhere for everybody to sit
put(('gl_lamp', 10, 19), ('gl_lamp', 10, 26), ('gl_lamp', 14, 19), ('lm_bench', 12, 20), ('lm_bench', 11, 26), ('lm_bench', 14, 26), ('lm_planter', 12, 28), ('lm_planter3', 15, 28)); bed(5, 20, 8, 20); bed(5, 25, 8, 28, WHITE_); tree('nt_conifer', (6, 18))
# ---- the keeper's corner, and the beds down that side
put(('hb_barrel', 43, 21), ('wr_sacks', 42, 22), ('lm_bench', 40, 20)); bed(40, 24, 43, 26, WHITE_); bed(40, 28, 43, 30, WHITE_); bed(40, 32, 43, 34, WHITE_); put(('gl_lamp', 39, 22), ('gl_lamp', 34, 32), ('gl_lamp', 24, 31), ('lm_bench', 29, 33), ('lm_bench', 26, 33))
tree('nt_blossom', (31, 32)); [h.tile(P1('mn_petals'), p) for p in ((33, 33), (30, 34), (32, 35), (31, 36))]; tree('nt_conifer', (38, 35), (42, 36))
# ---- the south rail
for a, b, y in ((3, 18, 32), (20, 21, 34), (23, 43, 38)):
    for x in range(a, b + 1): h.tile(P1('qy_rail_' + ('w' if x == a else 'e' if x == b else 'm')), (x, y))
put(('pf_signpost', 24, 36))
# ---- the Scar.  What's left of the wall they were leaning on
for a, b in ((0, 9), (12, 20), (23, 33), (36, 38), (41, 51)): course(a, b, 43, 'lmw_lip')
put(('x_tree_glass', 2, 34), ('gd_shard0', 10, 41), ('gd_shard1', 21, 41), ('gd_shard2', 11, 43), ('gd_shard0', 35, 41), ('gd_shard2', 40, 42), ('gd_shard1', 18, 37), ('gd_shard2', 14, 36), ('gl_lamp', 13, 38)); [h.tile(P1('mn_shards'), p) for p in ((9, 40), (12, 41), (17, 39), (22, 42), (34, 42), (39, 41), (6, 36))]
[h.tile(P1('gr_tuft%d' % (k % 3)), p) for k, p in enumerate(((1, 39), (7, 38), (10, 36), (15, 40), (19, 39), (24, 42), (32, 41), (43, 41), (50, 42)))]
# along the wall, twenty-three, where they'd gone to hear the bell
put(('lm_fixed3', 1, 41), ('lm_fixed1', 2, 41), ('lm_fixed0', 4, 41), ('lm_fixed4', 7, 41), ('lm_fixed1', 8, 41), ('lm_fixed7', 9, 41), ('lm_fixed3', 13, 41), ('lm_fixed0', 15, 41), ('lm_fixed1', 16, 41), ('lm_fixed4', 19, 41),
    ('lm_fixed2', 23, 41), ('lm_fixed3', 25, 41), ('lm_fixed1', 26, 41), ('lm_fixed4', 28, 41), ('lm_fixed7', 30, 41), ('lm_fixed3', 31, 41), ('lm_fixed0', 33, 41), ('lm_fixed1', 36, 41), ('lm_fixed4', 37, 41), ('lm_fixed2', 42, 41), ('lm_fixed3', 45, 41), ('lm_fixed0', 46, 41), ('lm_fixed7', 49, 41))
# and nine who hadn't got there yet: the lamplighter; two talking; one waving to somebody at the front; one dancing by himself; three late, and one a good way behind them, not hurrying
put(('lm_fixed6', 14, 38), ('lm_fixed3', 5, 38), ('lm_fixed4', 6, 38), ('lm_fixed2', 17, 38), ('lm_fixed5', 11, 38), ('lm_fixed1', 8, 35), ('lm_fixed0', 9, 35), ('lm_fixed4', 11, 35), ('lm_fixed3', 16, 35))
# ---- who's here
L = h.life
L('STOUTLAND', 8, 31, 'sleeps', why="has been at this rail for ten years, and sleeps here"); L('FURFROU', 11, 31, 'stands', face='down', why='will not let anybody else cut its coat'); L('MACHOKE', 28, 37, 'stands', face='down', why="is still holding somebody's bag"); L('UNFEZANT', 33, 37, 'stands', face='down', why='comes in the evenings')
L('COMFEY', 25, 32, 'flies', path=((31, 31), (22, 31)), face='up', why='makes the wreath, every morning, and does not fill the gap'); L('FLORGES', 32, 9, 'stands', face='left', why='sees to the white ones'); L('CHIMECHO', 13, 31, 'flies', path=((12, 30), (13, 29)), face='right', why='gives Carol the note')
L('SWANNA', 30, 23, 'swims', path=((31, 26), (27, 27)), why='has the pool'); L('MINCCINO', 37, 28, 'stands', face='down', why='does the sweeping, and there is only the one tree'); L('HOOTHOOT', 42, 9, 'stands', face='left', why='has got up early')
if __name__ == '__main__': h.paint(); print(len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
