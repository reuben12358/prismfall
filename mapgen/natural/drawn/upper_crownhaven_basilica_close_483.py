"""Upper Crownhaven, the Basilica's Close (483).
What it is: the Basilica has a window of nineteen panes, eighteen coloured and the one in the middle clear, and it throws the whole of it down on the square in front.  You walk up to the door along the only stripe with nothing on it.
The big thing: that light.  Eighteen colours, opening out from the steps like a fan, right across the paving; and everything up here, the terrace, the walls, the clergy's houses, stands back out of the way of it.
And across one side of it, a band of darker stone where there isn't any light at all.  That's the way the glass went.
Who's here: the Choir; the actors; the kings' own Pokemon, who don't mix; whoever cleans.
The small places: the bee garden, round behind the Vestibule, for the candles; the stage, two nights off ready; the palace wall, with two lions; the plinth that nobody stands by; the end of the garden, where you can see right down over the city.
What it's built of: the same quarry as the ministries below, but with room round it.  The clergy live in two plain stone houses either side of the church, a planned pair (mz2); the petitions go in a tall green-roofed house like the
ones in the civil servants' lane, because that's who works there; the palace shows the square nothing but a white wall and a gatehouse (dv6).
Its one building: the Basilica (cathedral), with its dome and its clock.  And across the square the Kings' Gallery, which isn't a house at all: two great white arches with a balcony in each, for people who have to be seen looking.
Heights: 0 the square, 3 the Basilica's terrace."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P1 = K.P1; PALE, SLATE = themes.TINT['street_pale'][0], themes.TINT['street_slate'][0]
# ---- which pane falls where: a column to a pane at the top of the steps, and wider and wider
PANES = 'ROYGBPROY.GBPROYGBP'; MIX = dict(R=('red',), O=('red', 'yellow'), Y=('yellow',), G=('green',) if 'dye_green0' in K.STAMPS else ('blue', 'yellow'), B=('blue',), P=('red', 'blue'))
def pane(x, y):
    t = (y - 22) / 22; wide = 1.0 + t * 1.62; i = int(np.floor((x + .5 - 36.5) / wide + 9.5)); return PANES[i] if 0 <= i < 19 else '.'
class Close(Sketch):
    """the paving goes on under whatever stands on it; and then the light, over all of it, people too"""
    def late(self, L):
        for ch, a in (('_', PALE), ('=', SLATE)):
            for y, x in np.argwhere((self.c == ch) & ~self.wet):
                if L[1, y, x] == a or a + 48 <= L[1, y, x] < a + 51: L[1, y, x], L[0, y, x] = 0, L[1, y, x]
                elif L[0, y, x] < 28400: L[0, y, x] = a
        for y, x in np.argwhere(LIGHT & (self.c == '_') & (self.ht == 0)):
            if L[1, y, x]: continue
            for z, c in enumerate(MIX.get(pane(x, y), ())): L[1 + z, y, x] = P1('dye_%s0' % c)
        super().late(L)
d = Canvas(72, 56, '#'); A = lambda *p: d.area('.', *p)
# ---- the terrace, and the road off it to the Festival
A((13, 11), (26, 11), (26, 13), (46, 13), (46, 11), (56, 11), (60, 8), (73, 8), (73, 15), (66, 19), (62, 22), (8, 22), (13, 17))
# ---- the bee garden, round behind the Vestibule.  The Basilica gets through a great many candles
A((2, 8), (6, 6), (11, 7), (12, 12), (15, 13), (15, 16), (4, 16), (2, 13)); 
# ---- the palace's forecourt, the square, the gardens, the way in and out
A((2, 25), (18, 25), (20, 22), (54, 22), (58, 24), (73, 24), (73, 31), (67, 33), (67, 42), (64, 48), (62, 53), (10, 53), (6, 47), (4, 41), (2, 33)); A((9, 50), (62, 50), (62, 58), (9, 58)); A((32, 50), (40, 50), (40, 57), (32, 57))
# ---- paving
d.area('_', (15, 13), (58, 13), (58, 18), (54, 20), (48, 20), (48, 22), (27, 22), (27, 20), (18, 20), (15, 17)); d.run('_', 3, (56, 12.5), (75, 12.5)); d.area('_', (22, 23), (51, 23), (58, 29), (62, 36), (62, 41), (56, 45), (46, 46), (27, 46), (17, 45), (11, 41), (11, 35), (15, 29))
d.area('_', (4, 27), (20, 27), (20, 30), (4, 30)); d.run('_', 3, (52, 27.5), (75, 27.5)); d.run('_', 6, (36, 44), (36, 58)); d.run('_', 3, (10, 49.5), (62, 49.5))
LIGHT = np.array(Canvas(72, 56, '.').area('#', (22, 23), (51, 23), (58, 29), (62, 36), (62, 41), (56, 45), (46, 46), (27, 46), (17, 45), (11, 41), (11, 35), (15, 29)), bool); LIGHT[23:36, 52:60] = LIGHT[44:47, 46:50] = False
d.run('_', 2, (17, 15), (8, 15), (8, 9)); d.area('_', (6, 7), (10, 7), (10, 9), (6, 9))
# ---- the way the glass went
d.run('=', 3, (45.5, 15), (45.5, 25), (50, 31), (51, 37), (48, 43), (42, 48), (38, 52), (37, 58), on='_.')
COVER = d.text()
h = Close(72, 56, 53, rock('chalk'), "0-55| 0", COVER, {}, wood=['nt_blossom'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'slate')], steps='chalk')
# ---- the terrace stands out in the middle like the front of a ship
for i in range(3): edge(h, 3 - i, (0, 17 + i), (16 - i, 19 + i), (23 - i, 20 + i), (28 - i, 21 + i), (48 + i, 20 + i), (51 + i, 19 + i), (57 + i, 18 + i), (64 + i, 17 + i))
h.settle(); h.wild &= h.ht % 3 == 0
for x, y, w in ((33, 21, 7), (18, 19, 3), (52, 19, 3)): h.flight(x, y, w, 3, 'chalk')
for n, x, y in (('cathedral', 36, 15), ('dv6', 11, 26), ('mz2', 20, 12), ('mz2', 51, 13), ('dp82', 12, 39)): h.house(n, x, y)
h.knock = [(20, 12), (51, 13), (12, 39)]                                                            # a door with only its plate to read is a shut door
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
RED_, BLUE_, WHITE_, PINK_, GOLD_, MAUVE_ = 4933, 4939, 4941, 5639, 5638, 5646
def bed(x0, y0, x1, y1, *t):
    """box, clipped, and something inside it"""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile((4852 if x == x0 else 4854 if x == x1 else 4853) if y in (y0, y1) or x in (x0, x1) else t[(x - x0) % len(t)], (x, y))
# ---- the palace has a wall of its own, and a tower at either end of it
def course(x0, x1, y, *rows):
    """real wall, row by row: 0 its coping, 1 its face, 2 its foot"""
    for x in range(x0, x1 + 1):
        for j, r in enumerate(rows): h.raws += [(0, x, y + j, PALE), (1, x, y + j, max(K.STAMPS['stw_wall_m']['layers'][z][r][0] for z in range(3))), (2, x, y + j, 0)]
    h.clear(x0, y, x1, y + len(rows) - 1)
course(0, 7, 23, 0, 1, 1, 2); course(15, 18, 23, 0, 1, 1, 2); h.clear(4, 20, 18, 26)
put(('stw_tower_round', 3, 21), ('stw_tower_round', 17, 21), ('topiary', 7, 26), ('topiary', 15, 26), ('lm_banner_w', 1, 24), ('lm_banner', 15, 24), ('gl_lamp', 6, 29), ('gl_lamp', 16, 29))
# ---- the Kings' Gallery: a box each side of the middle, and steps up at the back where nobody sees who goes first
for X in (55, 60):
    h.put('stw_arch_great', X, 34); h.raws += [(0, x, y, PALE) for x in range(X, X + 5) for y in range(32, 39)] + [(1, x, y, 0) for x in range(X, X + 5) for y in range(32, 39)] + [(0, x, y, P1('lm_carpet_c')) for x in range(X + 1, X + 4) for y in (34, 35, 36)]; h.tile('mn_chairR_down', (X + 2, 35))
for x in range(55, 65): h.bit('stw_wall_m', 0, 0, (x, 32)); h.bit('stw_wall_m', 0, 1, (x, 33))
SIGNS = {'Accord Palace Direction Sign': (19, 29)}; put(('pf_signpost', 19, 28), ('topiary', 30, 11), ('topiary', 42, 11), ('nt_azalea0', 29, 9), ('nt_azalea1', 43, 9), ('stw_post_square', 65, 36), ('lm_banner_w', 57, 32), ('lm_banner', 62, 32))
# ---- and where the glass took the front off the terrace, it's been put back in new stone
course(44, 46, 21, 0, 1, 2)
# ---- signs, the bell in its frame, the plinth
S = K.STAMPS['lm_statue']; K.STAMPS['ch_plinth'] = dict(w=2, h=1, layers=[[S['layers'][z][2]] for z in range(3)])
put(('pf_signpost', 31, 49), ('pf_signpost', 30, 35), ('pf_signpost', 63, 25), ('vb_bell', 23, 14), ('ch_plinth', 61, 16), ('pf_logbench', 57, 15)); bed(63, 15, 66, 17, WHITE_)
# ---- the terrace
put(('lm_statue', 30, 16), ('lm_statue', 41, 16), ('lm_bannerlamp', 32, 18), ('lm_bannerlamp_w', 40, 18), ('lm_planter3', 29, 20), ('lm_planter3', 41, 20), ('pf_logbench', 48, 15), ('topiary', 56, 11), ('topiary', 47, 11)); bed(57, 8, 68, 10, WHITE_, BLUE_)
# ---- the stage.  They've got the boards down and the curtains up
h.planks(29, 31, 33, 34); put(('gw_drape0', 28, 29), ('gw_drape0', 33, 29), ('hb_crates4', 26, 35), ('hb_boxes', 27, 32), ('mn_chair_down', 32, 33), ('pf_logbench', 29, 38), ('pf_logbench', 32, 38), ('pf_logbench', 27, 40), ('pf_logbench', 30, 40))
# ---- the lawns: round the square, box and flowers; along the bottom, somewhere to sit and look down over the city
bed(3, 32, 8, 34, BLUE_, WHITE_); bed(65, 32, 67, 34, WHITE_, BLUE_)
for a, b in ((14, 30), (46, 60)):
    for x in range(a, b + 1): h.tile(4852 if x == a else 4854 if x == b else 4853, (x, 46)); h.tile((GOLD_, GOLD_, WHITE_)[(x - a) % 3], (x, 47))
tree('nt_blossom', (9, 31), (20, 24), (55, 22), (60, 29), (7, 43), (12, 45), (63, 42), (61, 45))
put(*(('topiary', x, 50) for x in (11, 21, 50, 59)), ('pf_logbench', 15, 51), ('pf_logbench', 25, 51), ('pf_logbench', 45, 51), ('pf_logbench', 55, 51))
for a, b in ((9, 31), (40, 61)):
    for x in range(a + 3 * (a == 40), b + 1 - 3 * (b == 31)): h.tile('lm_railing_m', (x, 52))
    course(a, b, 53, 0, 1, 1)
put(('stw_tower_round', 29, 50), ('stw_tower_round', 40, 50), ('stw_tower_round', 7, 50), ('stw_tower_round', 60, 50))      # the gate down to the Eighteen, and the two ends of the walk
put(('pf_logbench', 59, 43), ('lm_planter', 57, 40), ('lm_planter', 9, 40), ('lm_planter', 14, 40), ('lm_bannerlamp', 32, 46), ('lm_bannerlamp_w', 39, 45), ('lm_statue', 18, 41), ('lm_statue', 54, 42))
bed(3, 9, 6, 11, PINK_, MAUVE_); bed(9, 9, 11, 11, GOLD_, WHITE_); bed(3, 13, 6, 15, MAUVE_, BLUE_); put(('pf_well', 12, 11))
# ---- who's here
L = h.life
L('PRIMARINA', 19, 15, 'stands', face='up', why='takes the Choir through it once more'); L('POPPLIO', 18, 14, 'stands', face='down', why='is a soprano'); L('POPPLIO', 21, 14, 'stands', face='down', why='is another, and they are not speaking')
L('VESPIQUEN', 8, 8, 'stands', face='down', why='keeps the bees, being one'); L('COMBEE', 4, 12, 'flies', path=((9, 8), (8, 11)), face='right', why='is on the lavender'); L('COMBEE', 10, 14, 'flies', path=((12, 13), (8, 12)), face='left', why='is on its way home')
L('BRONZONG', 28, 17, 'stands', face='left', why='has come to sit by the bell, in case one of them is ill')
L('PYROAR', 10, 28, 'stands', face='down', why='lies on one side of the palace door', turns=False); L('PYROAR', 13, 28, 'stands', face='down', why='lies on the other', turns=False)
L('ESPEON', 36, 41, 'stands', face='up', why='sits in the clear one, and has from the day the window was put in'); L('HELIOLISK', 22, 37, 'stands', face='up', why='has its frill out, in the yellow')
L('VIVILLON', 28, 26, 'flies', path=((20, 36), (30, 43), (24, 30)), face='left', why='goes through all of them, one after another, to see which it is'); L('EKANS', 43, 40, 'sleeps', why='is asleep on one of the purple ones, which it matches')
L('ZORUA', 31, 32, 'stands', face='down', why='is understudy for everybody'); L('BONSLY', 29, 33, 'stands', face='down', why='has been cast as a tree'); L('GRANBULL', 28, 36, 'stands', face='up', why="has the King's guard, and one line")
L('BLASTOISE', 41, 24, 'stands', face='left', why='does the steps, before the crowds'); L('CINCCINO', 53, 40, 'stands', face='up', why='does the statues, with its tail')
L('SERPERIOR', 60, 41, 'stands', face='down', why='is keeping the best seats, for the Queen'); L('EMPOLEON', 64, 39, 'stands', face='left', why='is keeping them for the Thane, and got here first')
L('PELIPPER', 20, 40, 'flies', path=((14, 41), (24, 33)), face='left', why='brings the petitions, a bag at a time'); L('MIENSHAO', 27, 50, 'stands', face='right', why='does its forms along the rail, before anybody is up'); L('MIENFOO', 24, 50, 'stands', face='right', why='does them half a beat behind')
L('GLACEON', 56, 50, 'stands', face='down', why='looks down over the city for somebody', turns=False)
if __name__ == '__main__': h.paint(); print(len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
