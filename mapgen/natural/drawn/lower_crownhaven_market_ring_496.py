"""Lower Crownhaven, the Market Ring (496).
What it is: the hole in the middle of the market is the old ring.  They fought the first Festival in it, three hundred years ago, and somebody sold pies on the steps, and the pies are still here.
The big thing: the ring, a round white pit two steps deep with a fountain where the champion stood, and eighteen awnings round it, no two next each other the same.  Everything else in the ward has its back
to the city and its face to the hole.
Who lives here: things that carry, things that sell, things that steal, and one inspector.
The small places: the Hall of Petitions looking straight down the steps into the ring, as whoever built it meant it to; the thief and the chase; the lapidary's window; the dead end where the carts wait.
There isn't a tree: there are only forty in the lower city, and they're all somewhere else.
Heights: 0 the ring, 2 the market, 4 the shops along the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
class Town(Sketch):
    """h.knock: doors you knock at, drawn and shut (Fern's line).  And the paving goes on under whatever stands on it, instead of turf"""
    def late(self, L):
        for ch, t in (('_', 'street_pale'), ('=', 'street_warm')):
            a = themes.TINT[t][0]
            for y, x in np.argwhere((self.c == ch) & ~self.wet):
                if L[1, y, x] == a or L[1, y, x] >= a + 48 and L[1, y, x] < a + 51: L[1, y, x], L[0, y, x] = 0, L[1, y, x]
                elif L[0, y, x] < 28400: L[0, y, x] = a
        for y, x in np.argwhere((self.c == '+') & (self.ht == 0)): L[0, y, x], L[1, y, x] = RC.vauto('pf', 'Saltmere Flags', 0), 0
        super().late(L)
    def brush(self, L, ts):
        super().brush(L, ts)
        for x, y in getattr(self, 'knock', ()): L[1, y, x] = L[2, y, x] or L[1, y, x]; L[2, y, x] = 505
d = Canvas(50, 36, '=')
# ---- the ring's floor; the road in from the square; the way from the Hall down to it
d.area('+', (20, 18), (28, 18), (31, 21), (31, 26), (28, 29), (20, 29), (17, 26), (17, 21))
d.run('_', 3, (53, 18.5), (42, 18.5), (36, 17), (34, 15.5), (12, 15.5), (10, 18), (10, 24), (12, 29), (17, 31), (31, 31), (36, 28), (38, 24), (37, 19)); d.run('_', 3, (0, 11.5), (50, 11.5)); d.area('_', (22, 11), (27, 11), (27, 17), (22, 17))
COVER = d.text()
h = Town(50, 36, 55, rock('chalk'), "0-35| 0", COVER, {}, water=('auto', 'Ocean', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'warm'), ('auto', 'Saltmere Flags', 'pf')], steps='chalk')
# ---- two steps down to the ring all the way round, two up to the shops, and the drop to the next street at the bottom
ring = Canvas(50, 36, '.'); I = ring.area('#', (20, 19), (28, 19), (31, 22), (31, 25), (28, 28), (20, 28), (17, 25), (17, 22)); far = ND.distance_transform_cdt(~I, 'chessboard'); h.ht = np.minimum(2, far)
edge(h, 4, (0, 13), (33, 12), (41, 13)); edge(h, 3, (0, 14), (34, 13), (40, 14)); edge(h, 6, (0, 2), (12, 1), (31, 2)); edge(h, 5, (0, 3), (13, 2), (30, 3))
h.ridges = True; h.settle()
for x, y, w, n in ((23, 13, 3, 2), (23, 17, 3, 2), (23, 28, 3, 2), (37, 12, 2, 2), (11, 13, 2, 2)): h.flight(x, y, w, n, 'chalk')
PALE = themes.TINT['street_pale'][0]; h.raws += [(0, x, y, PALE) for (x, y), k in h.roles().items()]
DOORS = []
def street(*who):
    for n, x, y in who: a, b = K.STAMPS[n]['door']; h.put(n, x, y - b); DOORS.append((x + a, y))
def known(*who):
    for n, x, y in who: h.house(n, x, y); DOORS.append((x, y))
known(('th_p', 7, 10), ('sp_books', 14, 10), ('lb_council', 25, 10), ('sp_cloth', 36, 10), ('cv_mart', 39, 10), ('sp_bake', 5, 25), ('sp_cafe', 6, 32), ('sp_masks', 15, 32), ('sp_chand', 32, 32), ('th_m', 39, 32))
street(('th_ab', 0, 10), ('th_am', 15, 10), ('th_z', 44, 10), ('th_ag', 47, 10), ('th_f', 0, 19), ('th_a', 0, 27), ('sp_fish', 0, 33), ('sp_tav', 42, 29), ('th_aj', 47, 29))
h.knock = [q for q in DOORS if 0 <= q[0] < 50]
# ---- the city goes on: the feet of the street above, the roofs of the street below
for n, x, y in (('lb_t8a', 1, -5), ('lb_t6a', 10, -5), ('lb_t10a', 17, -5), ('lb_t5b', 28, -4), ('lb_t9a', 34, -5), ('lb_t6c', 44, -4), ('th_x', 0, 35), ('lb_t8b', 8, 35), ('th_y', 17, 35), ('th_v', 25, 35), ('lb_t7a', 31, 35), ('wh_b', 39, 35), ('th_u', 46, 35)): h.put(n, x, y)
def put(*t):
    for n, x, y in t: h.put(n, x, y)
put(('pf_fountain', 22, 21))
# ---- eighteen awnings.  Eight in the ring with their backs to the wall, four on the rim, the clerks' two, the rest wherever there was room
AWNINGS = [('lm_stall_a', 19, 19), ('pf_stall3', 26, 19), ('pf_stall2', 17, 21), ('lm_stall_b', 17, 24), ('pf_stall4', 28, 21), ('lm_stall_c', 28, 24), ('pf_stall3', 20, 26), ('lm_stall_a', 26, 26),
           ('pf_stall4', 13, 19), ('lm_stall_c', 13, 23), ('pf_stall1', 32, 19), ('pf_stall0', 33, 23), ('pf_stall2', 18, 30), ('pf_stall1', 27, 30), ('lm_stall_b', 9, 24), ('lm_kiosk', 39, 20), ('pf_stall3', 39, 23), ('lm_stall_c', 41, 15)]
assert len(AWNINGS) == 18; put(*AWNINGS)
# ---- signs, and the Hall: a board, two clipped trees in boxes
put(('pf_signpost', 23, 10), ('pf_signpost', 43, 19), ('lm_topiary', 19, 11), ('lm_topiary', 31, 11), ('lm_bannerlamp', 22, 11), ('lm_bannerlamp_w', 27, 11))
# ---- what comes in and what goes out
put(('hb_crates4', 0, 21), ('hb_barrel2', 4, 17), ('hb_barrels', 9, 20), ('hb_cask', 11, 28), ('hb_boxes2', 44, 16), ('hb_barrel2', 40, 16), ('hb_boxes', 16, 27), ('hb_barrel2', 30, 29), ('gl_lamp', 21, 15), ('gl_lamp', 28, 15), ('gl_lamp', 46, 20))
# ---- the dead end where the carts wait
put(('pf_wagon', 43, 31), ('wr_supply', 47, 31), ('pf_wagon', 46, 33), ('hb_barrels', 41, 31))
# ---- who's here
L = h.life
L('KECLEON', 21, 25, 'stands', face='down', why="has a stall of its own and won't say what it paid for any of it"); L('KECLEON', 26, 25, 'stands', face='down', why="is its brother, and will tell you the other one's a swindle")
L('MACHOKE', 38, 17, 'walks', path=((16, 16),), face='left', why='carries for whoever pays'); L('MUDSDALE', 45, 18, 'stands', face='right', why='has brought the flour, and is going back up to the square with the next lot')
L('AIPOM', 35, 17, 'bolts', face='left', why='has had an apple off the green stall and is not stopping'); L('GROWLITHE', 38, 20, 'stands', face='up', why='saw it, and is counting to three')
L('GUMSHOOS', 20, 21, 'walks', path=((20, 24),), face='down', why="is the inspector: looks at everybody's scales, twice"); L('SNORLAX', 9, 22, 'sleeps', why="sat down behind the bakery in the spring; people go round")
L('SABLEYE', 41, 33, 'stands', face='up', why="has its nose on the lapidary's window, and is not allowed in"); L('FARFETCHD', 14, 25, 'stands', face='down', why='sells leeks, and has its eye on you'); L('MILTANK', 34, 25, 'stands', face='down', why='is the dairy')
L('PERSIAN', 29, 11, 'sleeps', face='left', why="is the Clerk-Superior's, and lies on whatever has just been filed")
L('PIDOVE', 24, 25, 'bolts', face='left', why='has what falls off the pie stall'); L('PIDOVE', 22, 19, 'bolts', face='right', why='has what falls off the other one')
L('MAUSHOLD', 11, 31, 'stands', face='left', why='is waiting for a table for four'); L('SINISTEA', 9, 34, 'stands', why='is one of the cups that did not get washed up')
L('MIMIKYU', 13, 34, 'stands', face='up', why='came to see if they did a better one'); L('SMEARGLE', 21, 32, 'stands', face='left', why='letters the price cards, and spells it how it sounds')
L('ORANGURU', 26, 32, 'stands', face='left', why="has read every one of the archivist's discs and thinks they were better in the original"); L('CHANSEY', 9, 26, 'stands', face='right', why='is helping the apothecary, and gives half of it away')
L('GREEDENT', 5, 26, 'stands', face='up', why="is at the baker's window with something behind its back"); L('TAUROS', 44, 33, 'sleeps', why='has the afternoon off')
if __name__ == '__main__': h.paint(); print(len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
