"""The Accord Palace, the Court of Wardens (486).
What it is: the palace stands round three sides of a chessboard.  Eight squares by eight, each of them big enough for a Rhyperior, and the eighteen Wardens sit down the two sides of it in stone-cold armchairs with no roof over them.
The big thing: the board, and that there's a game on.  Black's king is a Kingambit.  White's is a Slowking, and it's Slowking's move, and has been since Tuesday.
What it's built of: the Crown's blue slates and banners in the middle (townhall; the Chancery down the hill is the same office, and has the same roof on it so that you know), and everything else white.  The two wings are one
drawing used twice, a tall block with a low one either side (mz2, mz5): the left one's got a throne in it and the right one's got the Plates, and from outside nobody will tell you which is which.
Its one thing nobody else has: the two stepped towers (stw_tower_step).  You can see them from the sea.
The seats: nine a side, in the Wardens' own order, down the left and then down the right, and each on a strip of its own colour, the same eighteen in the same order as the Basilica's window.
Who's here: the pieces; the ones that have been taken; whoever's feet hurt.
The ones that have been taken stand along the wall at the bottom.
The small places: the Sovereign's garden, on the left, which is a long pool and one bench; the kitchens, on the right, where there's a banquet coming in through the back; the gallery with the glass roof.
Heights: 0 the court, 4 the palace's terrace."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P1 = K.P1; PALE, SLATE = themes.TINT['street_pale'][0], themes.TINT['street_slate'][0]
class Court(Sketch):
    """the paving goes on under whatever stands on it, instead of turf"""
    def late(self, L):
        for ch, a in (('_', PALE), ('=', SLATE)):
            for y, x in np.argwhere((self.c == ch) & ~self.wet):
                if L[1, y, x] == a or a + 48 <= L[1, y, x] < a + 51: L[1, y, x], L[0, y, x] = 0, L[1, y, x]
                elif L[0, y, x] < 28400: L[0, y, x] = a
        super().late(L)
d = Canvas(54, 44, '#'); A = lambda *p: d.area('.', *p)
# ---- the terrace; the garden, the court and the yard; the way out
A((2, 11), (52, 11), (52, 20), (2, 20)); A((2, 24), (52, 24), (52, 41), (2, 41)); A((24, 40), (30, 40), (30, 45), (24, 45))
# ---- paving: along the front of the palace, the court, the yard behind the kitchens, a path round the pool
d.area('_', (15, 11), (37, 11), (37, 18), (50, 18), (50, 20), (4, 20), (4, 18), (15, 18)); d.area('_', (13, 24), (41, 24), (41, 41), (13, 41)); d.area('_', (24, 40), (30, 40), (30, 46), (24, 46)); d.area('_', (41, 24), (51, 24), (51, 26), (41, 26)); d.area('_', (41, 33), (51, 33), (51, 40), (41, 40))
d.area('_', (3, 25), (13, 25), (13, 28), (11, 28), (11, 36), (3, 36)); d.area('~', (5, 27), (9, 27), (9, 34), (5, 34))
COVER = d.text()
h = Court(54, 44, 53, rock('chalk'), "0-43| 0", COVER, {}, wood=['nt_blossom'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'slate')], steps='chalk')
for i in range(4): edge(h, 4 - i, (0, 20 + i))
h.settle(); h.wet &= h.c == '~'; h.wild &= h.ht % 4 == 0
for x, w in ((10, 3), (24, 7), (42, 3)): h.flight(x, 20, w, 4, 'chalk')
def course(x0, x1, y, *rows):
    """real wall, row by row: 0 its coping, 1 its face, 2 its foot"""
    for x in range(x0, x1 + 1):
        for j, r in enumerate(rows): h.raws += [(0, x, y + j, PALE), (1, x, y + j, max(K.STAMPS['stw_wall_m']['layers'][z][r][0] for z in range(3))), (2, x, y + j, 0)]
    h.clear(x0, y, x1, y + len(rows) - 1)
# ---- the terrace's wall, the wall at the back, the wall at the front with the tops of the gate towers showing over it
for a, b in ((0, 9), (13, 23), (31, 41), (45, 53)): course(a, b, 20, 0, 1, 1, 2)
course(0, 17, 7, 0, 1, 1, 2); course(37, 53, 7, 0, 1, 1, 2); course(0, 23, 41, 0, 1, 1); course(30, 53, 41, 0, 1, 1)
for x in (22, 30): h.put('stw_tower_round', x, 41)
# ---- the palace: the hall between its two towers; the Throne Room's wing, and the Gallery's; the kitchens
for x in (17, 33): h.clear(x, 1, x + 4, 10); h.put('stw_tower_step', x, 1)
for n, x, y in (('townhall', 27, 10), ('mz5', 6, 17), ('mz5', 16, 17), ('mz2', 11, 17), ('mz5', 38, 17), ('mz5', 48, 17), ('mz2', 43, 17), ('mz8', 46, 32)): h.house(n, x, y)
# ---- cloth on the terrace's wall, one for every kingdom that's come
def hang(name, x, y): S = K.STAMPS[name]['layers']; h.raws += [(2, x, y + j, int(max(S[z][j][0] for z in range(3)))) for j in (0, 1)]
for n, x in (('lm_banner', 4), ('lm_banner_w', 15), ('cv_banner', 18), ('lm_banner', 21), ('lm_banner_w', 33), ('cv_banner', 36), ('lm_banner', 39), ('lm_banner_w', 49)): hang(n, x, 21)
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
RED_, BLUE_, WHITE_, PINK_, GOLD_, MAUVE_ = 4933, 4939, 4941, 5639, 5638, 5646
def bed(x0, y0, x1, y1, *t):
    """box, clipped, and something inside it"""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile((4852 if x == x0 else 4854 if x == x1 else 4853) if y in (y0, y1) or x in (x0, x1) else t[(x - x0) % len(t)], (x, y))
# ---- the board
for y in range(24, 40):
    for x in range(19, 35):
        if ((x - 19) // 2 + (y - 24) // 2) % 2: h.raws += [(0, x, y, SLATE), (1, x, y, 0)]
put(('mn_table_s', 27, 26))      # and the scorer's table, on a square they've had to give up for it
# ---- the eighteen seats, each on its own colour
DYE = dict(R=('red',), O=('red', 'yellow'), Y=('yellow',), G=('green',) if 'dye_green0' in K.STAMPS else ('blue', 'yellow'), B=('blue',), P=('red', 'blue'))
for k, c in enumerate('ROYGBPROYGBPROYGBP'):
    y = 24 + k % 9 * 2; left = k < 9; put(('mn_chairR_right', 16, y) if left else ('mn_chairR_left', 37, y))
    for x in ((15, 16, 17) if left else (36, 37, 38)): h.raws += [(z, x, y, v) for z, v in enumerate([PALE] + [P1('dye_%s0' % n) for n in DYE[c]])]
put(*(('stw_post_round', x, y) for x in (14, 39) for y in (24, 28, 32, 36)))
# ---- the terrace: a carpet down from the door, and gardens for looking at
for y in range(11, 20):
    for x in (26, 27, 28): h.tile('lm_carpet_' + ('n' if y == 11 else 's' if y == 19 else '') + ('w' if x == 26 else 'e' if x == 28 else '' if y in (11, 19) else 'c'), (x, y))
for a, b in ((4, 9), (13, 23), (31, 41), (45, 49)):
    for x in range(a, b + 1): h.tile('lm_railing_' + ('w' if x == a else 'e' if x == b else 'm'), (x, 19))
bed(18, 13, 23, 15, WHITE_, BLUE_); bed(31, 13, 36, 15, BLUE_, WHITE_); put(('lm_statue', 23, 16), ('lm_statue', 30, 16), ('lm_bannerlamp', 18, 16), ('lm_bannerlamp_w', 35, 16))
tree('nt_blossom', (2, 14), (50, 14)); put(('pf_logbench', 20, 17), ('pf_logbench', 33, 17))
# ---- the Sovereign's garden.  There's one bench
put(('pf_logbench', 6, 35), ('nt_lily', 5, 28), ('nt_lily', 8, 31), ('topiary', 3, 24), ('topiary', 11, 24)); bed(3, 38, 9, 40, MAUVE_, WHITE_); put(('lm_statue', 2, 35), ('topiary', 12, 27), ('topiary', 12, 31), ('topiary', 12, 38))
# ---- the kitchens' yard
bed(41, 28, 43, 32, WHITE_, MAUVE_); put(('hb_crates4', 42, 34), ('hb_barrels', 41, 26), ('hb_cask', 51, 33), ('hb_barrel2', 50, 30), ('pf_wagon', 47, 36), ('gl_tables', 42, 36), ('wr_sacks', 50, 36), ('wr_sacks', 50, 37), ('hb_boxes', 41, 33), ('lm_planter3', 46, 40))
# ---- signs
put(('pf_signpost', 22, 39), ('topiary', 18, 38), ('topiary', 35, 38))
# ---- who's here: the game
L = h.life
L('KINGAMBIT', 32, 25, 'stands', face='down', why='is the black king'); L('SALAZZLE', 34, 33, 'stands', face='down', why='is the black queen, and has just come all the way down the edge'); L('COPPERAJAH', 20, 25, 'stands', face='down', why='is a black rook, and has not been needed yet')
L('MUDSDALE', 24, 29, 'stands', face='down', why='is the black knight'); L('BISHARP', 22, 27, 'stands', face='right', why='is the black bishop, naturally'); L('PAWNIARD', 30, 27, 'stands', face='down', why='is a pawn'); L('PAWNIARD', 22, 31, 'stands', face='down', why='is a pawn, and has got further than anybody expected')
L('SLOWKING', 32, 39, 'stands', face='up', why='is the white king, and it is its move'); L('NIDOQUEEN', 24, 37, 'stands', face='up', why='is the white queen, and is tired of waiting'); L('STONJOURNER', 30, 39, 'stands', face='up', why='is a white rook'); L('RAPIDASH', 30, 35, 'stands', face='up', why='is a white knight'); L('DELPHOX', 20, 35, 'stands', face='up', why='is a white bishop'); L('FALINKS', 32, 37, 'stands', face='up', why='is all the pawns')
L('PAWNIARD', 20, 40, 'stands', face='up', why='was taken on Tuesday and is still going over it'); L('GALLADE', 33, 40, 'stands', face='up', why='was the other white knight, and has taken it better')
# ---- and everybody else
L('HITMONLEE', 24, 14, 'stands', face='left', why='has a foot that wants looking at'); L('MILOTIC', 7, 30, 'swims', path=((7, 33), (6, 27)), why='has the pool to itself'); L('SNORLAX', 48, 34, 'sleeps', why='heard there was a banquet'); L('DACHSBUN', 46, 35, 'stands', face='down', why='is in charge of the bread'); L('GREEDENT', 44, 38, 'stands', face='up', why='is in charge of whatever falls off the table')
if __name__ == '__main__': h.paint(); print(len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
