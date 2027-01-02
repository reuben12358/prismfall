"""The Concordance Spire, from outside (498).
What it is: there was a theatre here first.  It's cut into the chalk, two rings of turf seats bent round a floor, and when they built the Spire they put it where the back wall of the stage would be, so that everything in it happens at the Spire's feet.
The big thing: the Spire.  It goes up off the top of the map.  You don't get to see the end of it.
And the crowd: it isn't open, there's nothing on, and the seats are half full.  Word's got round about the Gauntlet.
Who's here: the audience, who have opinions; the masons; an owl for the archive.
What it's built of: one thing that isn't like anything else in the city, and one that's exactly like something else in it: the Archive's yard has the same red-brick house with the two books over the door (library) as the Archive's office
down in the ministries.  They'd sooner you didn't have to ask.
The small places: the masons' corner, with the crane; the Archive's yard, down under the bank, which gets the sun last; the turf seats at the end, where nobody can see and it's the best place for lunch.
Heights: 0 the floor, 2 the seats, 4 the top, where the road comes in and the Spire stands."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P1 = K.P1; PALE, SLATE = themes.TINT['street_pale'][0], themes.TINT['street_slate'][0]
class Theatre(Sketch):
    """the paving goes on under whatever stands on it, instead of turf"""
    def late(self, L):
        for ch, a in (('_', PALE), ('=', SLATE)):
            for y, x in np.argwhere((self.c == ch) & ~self.wet):
                if L[1, y, x] == a or a + 48 <= L[1, y, x] < a + 51: L[1, y, x], L[0, y, x] = 0, L[1, y, x]
                elif L[0, y, x] < 28400: L[0, y, x] = a
        super().late(L)
d = Canvas(36, 36, '#'); A = lambda *p: d.area('.', *p)
A((-1, 14), (6, 14), (9, 11), (27, 11), (27, 8), (32, 8), (33, 14), (34, 22), (34, 31), (31, 34), (4, 34), (2, 31), (2, 24), (-1, 24))
d.area('_', (-1, 17), (9, 17), (10, 15), (28, 15), (28, 17), (14, 17), (12, 20), (6, 20), (6, 21), (-1, 21))
d.area('_', (16, 23), (21, 23), (24, 25), (25, 27), (25, 31), (23, 33), (16, 34), (14, 32), (14, 25)); d.run('_', 2, (8, 32), (16, 32))
COVER = d.text()
h = Theatre(36, 36, 55, rock('chalk'), "0-35| 0", COVER, {}, wood=['nt_lime'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'slate')], steps='chalk')
# ---- the two rings of seats: straight along the bank on the left, and then round
for i in range(2): edge(h, 4 - i, (0, 22 + i), (5 - i, 21 + i), (9 - i, 20 + i), (13 - i, 18 + i), (16 - i, 17 + i), (23 - i, 18 + i), (27 - i, 20 + i), (30 - i, 23 + i), (32 - i, 27 + i), (34 - i, 31 + i))
for i in range(2): edge(h, 2 - i, (0, 24 + i), (6 - i, 23 + i), (10 - i, 22 + i), (14 - i, 21 + i), (22 - i, 22 + i), (24 - i, 24 + i), (26 - i, 28 + i), (28 - i, 31 + i))
h.settle(); h.wild &= h.ht % 2 == 0
for y in (17, 21): h.flight(16, y, 5, 2, 'chalk')
# ---- the Spire, and two rows more of it, going up; the Archive
h.house('lb_spire', 18, 14); part(h, 'lb_spire', 10, 0, [1, 2]); h.house('library', 10, 29); h.knock = [(10, 29)]; SIGNS = {'Spire Archive Annex': (10, 29)}
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
RED_, BLUE_, WHITE_, GOLD_ = 4933, 4939, 4941, 5638
def bed(x0, y0, x1, y1, *t):
    """box, clipped, and something inside it"""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile((4852 if x == x0 else 4854 if x == x1 else 4853) if y in (y0, y1) or x in (x0, x1) else t[(x - x0) % len(t)], (x, y))
tree('nt_lime', (9, 1), (12, 0), (12, 3), (9, 5), (12, 6), (21, 1), (24, 0), (21, 4), (24, 3), (21, 6), (24, 6))
# ---- the floor
put(('lm_sun', 17, 26), ('pf_signpost', 14, 24), ('lm_bannerlamp', 15, 21), ('lm_bannerlamp_w', 21, 21), ('pf_logbench', 17, 33), ('pf_logbench', 20, 33), ('topiary', 24, 30))
# ---- the road in, with the Festival's cloth on it
put(('lm_bannerlamp', 4, 14), ('lm_bannerlamp_w', 8, 13), ('lm_planter3', 0, 15), ('pf_logbench', 5, 15)); bed(0, 21, 4, 21); tree('nt_lime', (0, 13))
# ---- the masons' corner.  The glass for the top floor went up on Tuesday
put(('hb_crane', 28, 11), ('hb_crates4', 28, 10), ('cv_saltblocks', 32, 15), ('cv_saltblocks', 32, 13), ('lm_ladder', 26, 13), ('hb_plank', 28, 9), ('hb_boxes', 32, 11))
# ---- the Archive's yard, under the bank
put(('hb_barrel', 3, 29), ('pf_logbench', 6, 31), ('topiary', 4, 29), ('lm_planter', 12, 31), ('hb_boxes', 2, 25)); bed(3, 33, 6, 33)
# ---- the turf seats
for t, p in zip((WHITE_, GOLD_, BLUE_, WHITE_, RED_, WHITE_, GOLD_), ((12, 20), (15, 20), (22, 20), (26, 23), (28, 25), (29, 28), (30, 30))): h.tile(t, p)
# ---- who's here: the audience
L = h.life
L('POLITOED', 15, 19, 'stands', face='down', why='claps, whatever it is'); L('XATU', 13, 20, 'stands', face='right', why='knows how it ends'); L('SLAKING', 24, 20, 'stands', face='down', why='has not moved since the last one, which was in the spring'); L('LOUDRED', 27, 22, 'stands', face='left', why='has some advice')
L('WOBBUFFET', 30, 25, 'stands', face='left', why='has brought its own'); L('WYNAUT', 30, 26, 'stands', face='left', why='is what it has brought'); L('SKWOVET', 32, 30, 'stands', face='down', why='is here for lunch')
L('PANCHAM', 29, 27, 'stands', face='left', why='boos'); L('HAWLUCHA', 19, 25, 'stands', face='down', why='is practising the bow'); L('MACHAMP', 23, 27, 'stands', face='left', why='is refereeing, and can point four ways at once')
L('TIMBURR', 30, 17, 'stands', face='right', why='carries the one plank'); L('GURDURR', 32, 18, 'stands', face='left', why='does the lifting'); L('NOCTOWL', 2, 27, 'stands', face='right', why="is the Archive's, and is reading the clock")
L('PIDOVE', 5, 18, 'bolts', face='right', why='is in the road'); L('PIDOVE', 11, 16, 'bolts', face='left', why='is in the road as well')
if __name__ == '__main__': h.paint(); print(len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
