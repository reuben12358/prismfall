"""Lower Crownhaven, the Market Ring (496).
What it is: the hole in the middle of the market is the old ring.  They fought the first Festival in it, three hundred years ago, and somebody sold pies on the steps, and the pies are still here.
The big thing: the ring, a round white pit two steps deep with a fountain where the champion stood, and eighteen awnings round it, no two next each other the same.  Everything else in the ward has its back
to the city and its face to the hole.
Who lives here: things that carry, things that sell, things that steal, and one inspector.
The small places: the Hall of Petitions looking straight down the steps into the ring, as whoever built it meant it to; the thief and the chase; the lapidary's window; the dead end where the carts wait.
There isn't a tree: there are only forty in the lower city, and they're all somewhere else.
What it's built of: the lower town's own shops, timber and paint and awnings (dp, hg), each at whatever angle to the pit it could get; only along the top, where the Accord has a say, is there pale stone (mz), and the Hall.
Its one building: the Hall of Petitions, long and orange with a white porch (ap_school) between two white towers, on the same line as the steps and the fountain.  It was the fighters' school before it was anything else, and the towers are where you went up to be looked at.
Heights: 0 the ring, 2 the market, 4 the shops along the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
class Town(Sketch):
    """the paving goes on under whatever stands on it, instead of turf"""
    def late(self, L):
        for ch, t in (('_', 'street_pale'), ('=', 'street_warm')):
            a = themes.TINT[t][0]
            for y, x in np.argwhere((self.c == ch) & ~self.wet):
                if L[1, y, x] == a or L[1, y, x] >= a + 48 and L[1, y, x] < a + 51: L[1, y, x], L[0, y, x] = 0, L[1, y, x]
                elif L[0, y, x] < 28400: L[0, y, x] = a
        for y, x in np.argwhere((self.c == '+') & (self.ht == 0)): L[0, y, x], L[1, y, x] = RC.vauto('pf', 'Saltmere Flags', 0), 0
        super().late(L)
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
# ---- the houses, each by its door
def street(*who):
    for n, x, y in who: h.house(n, x, y)
street(('dp82', 3, 10), ('mz8', 9, 10), ('ap_school', 25, 9), ('hg43', 36, 10), ('gl_martblue', 42, 9), ('mz3', 47, 10))         # along the top: the inn, the scriptorium, the Hall, the outfitter, the Emporium
street(('mz3', 3, 18), ('dp59', 4, 25), ('hg44', 5, 32), ('dp88', 11, 32))                                                                          # round the west side: the bakery, the tea house, the mask shop on the corner
street(('dp68', 35, 33), ('mz8', 42, 32), ('dp57', 46, 26))                                                                                         # and the east: the chandlery, the lapidary's window, and somebody who will frame you anything
SIGNS = {'Caldera Crest Inn': (3, 10), 'Crownhaven TM Scriptorium': (9, 10), 'Hall of Petitions': (25, 9), 'Gilded Loom Outfitters': (36, 10), 'Crownhaven Imperial Emporium': (42, 9), 'Sunburst Bakery': (4, 25), 'Accord Roastery': (5, 32), 'Masque & Incense Atelier': (11, 32),
         'Imperial Apothecary & Vitamins': (35, 33), 'Crownhaven Stone Lapidary': (42, 32)}
h.knock = [*SIGNS.values()]                                                                # a door with only its plate to read is a shut door
# ---- the city goes on: the feet of the street above, the roofs of the street below
street(('mz0', 5, 0), ('mz3', 13, 0), ('mz0', 21, 0), ('mz8', 30, 0), ('mz5', 38, 0), ('mz0', 46, 0))
for n, x, y in (('mz0', -3, 35), ('mz5', 3, 35), ('dp63', 15, 34), ('mz0', 20, 34), ('dp82', 27, 34), ('dp88', 39, 35), ('mz0', 44, 35)): h.put(n, x, y)
for x in (18, 30): h.put('stw_tower_round', x, 5)                                                    # the two towers
h.wall(21, 21, 7); h.wall(29, 29, 7)
def put(*t):
    for n, x, y in t: h.put(n, x, y)
put(('pf_fountain', 22, 21))
# ---- eighteen awnings.  Eight in the ring with their backs to the wall, four on the rim, the clerks' two, the rest wherever there was room
AWNINGS = [('lm_stall_a', 19, 19), ('pf_stall3', 26, 19), ('pf_stall2', 17, 21), ('lm_stall_b', 17, 24), ('pf_stall4', 28, 21), ('lm_stall_c', 28, 24), ('pf_stall3', 20, 26), ('lm_stall_a', 26, 26),
           ('pf_stall4', 13, 19), ('lm_stall_c', 13, 23), ('pf_stall1', 32, 19), ('pf_stall0', 33, 23), ('pf_stall2', 18, 30), ('pf_stall1', 27, 30), ('lm_stall_b', 9, 24), ('lm_kiosk', 39, 20), ('pf_stall3', 39, 23), ('lm_stall_c', 41, 15)]
assert len(AWNINGS) == 18; put(*AWNINGS)
# ---- signs, and the Hall: a board, two clipped trees in tubs
put(('pf_signpost', 23, 10), ('pf_signpost', 43, 19), ('topiary', 21, 10), ('topiary', 29, 10), ('lm_banner_w', 19, 7), ('lm_banner', 31, 7), ('lamp_r', 20, 14), ('lamp_l', 27, 14))
# ---- what comes in and what goes out
put(('hb_crates4', 0, 20), ('hb_barrel2', 7, 17), ('hb_barrels', 8, 20), ('hb_cask', 8, 24), ('hb_boxes2', 48, 14), ('hb_barrel2', 40, 15), ('hb_barrel2', 30, 30), ('gl_lamp', 47, 20), ('hb_boxes', 0, 24), ('pf_logbench', 15, 10), ('hb_washline', 14, 6), ('hb_barrel2', 40, 9), ('gl_lamp', 7, 11), ('gl_lamp', 34, 11), ('gl_lamp', 45, 11), ('hb_boxes', 33, 9), ('hb_boxes2', 15, 7),
    ('hb_rugline2', 40, 25), ('hb_rugline', 41, 26), ('gl_lamp', 39, 28), ('hb_crates4', 41, 22), ('hb_cask', 34, 26), ('hb_boxes2', 33, 27), ('hb_barrel2', 16, 33), ('hb_boxes', 37, 28), ('hb_tables', 45, 14))
# ---- the tea house's patio, which is quiet, because it's behind the tea house
put(('umbrella2', 0, 27), ('hb_keg', 2, 33))
# ---- the dead end where the carts wait
put(('pf_wagon', 47, 30), ('wr_supply', 48, 32), ('hb_barrels', 47, 33))
# ---- who's here
L = h.life
L('KECLEON', 21, 25, 'stands', face='down', why="has a stall of its own and won't say what it paid for any of it"); L('KECLEON', 26, 25, 'stands', face='down', why="is its brother, and will tell you the other one's a swindle")
L('MACHOKE', 38, 17, 'walks', path=((16, 16),), face='left', why='carries for whoever pays'); L('MUDSDALE', 45, 18, 'stands', face='right', why='has brought the flour, and is going back up to the square with the next lot')
L('AIPOM', 35, 17, 'bolts', face='left', why='has had an apple off the green stall and is not stopping'); L('GROWLITHE', 38, 20, 'stands', face='up', why='saw it, and is counting to three')
L('GUMSHOOS', 20, 21, 'walks', path=((20, 24),), face='down', why="is the inspector: looks at everybody's scales, twice"); L('SNORLAX', 9, 22, 'sleeps', why="sat down behind the bakery in the spring; people go round")
L('SABLEYE', 44, 33, 'stands', face='up', why="has its nose on the lapidary's window, and is not allowed in"); L('FARFETCHD', 14, 25, 'stands', face='down', why='sells leeks, and has its eye on you'); L('MILTANK', 34, 25, 'stands', face='down', why='is the dairy')
L('PERSIAN', 27, 11, 'sleeps', face='left', why="is the Clerk-Superior's, and lies on whatever has just been filed")
L('PIDOVE', 24, 25, 'bolts', face='left', why='has what falls off the pie stall'); L('PIDOVE', 22, 19, 'bolts', face='right', why='has what falls off the other one')
L('MAUSHOLD', 8, 31, 'stands', face='up', why='is waiting for a table for four'); L('SINISTEA', 7, 33, 'stands', why='is one of the cups that did not get washed up')
L('MIMIKYU', 13, 34, 'stands', face='up', why='came to see if they did a better one'); L('SMEARGLE', 21, 32, 'stands', face='left', why='letters the price cards, and spells it how it sounds')
L('ORANGURU', 26, 32, 'stands', face='left', why="has read every one of the archivist's discs and thinks they were better in the original"); L('CHANSEY', 9, 26, 'stands', face='right', why='is helping the apothecary, and gives half of it away')
L('GREEDENT', 6, 26, 'stands', face='up', why="is at the baker's window with something behind its back"); L('TAUROS', 47, 28, 'sleeps', why='has the afternoon off')
if __name__ == '__main__': h.paint(); print(len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
