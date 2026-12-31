"""Grudgestone Quarry, the bottom (685).
1. What you'd tell a friend: some quarrels a stone isn't enough for.  Those they came down here to finish, and they cut seats.
2. The big thing: the ring.  An old quarry floor thirty paces across, sunk two steps into the rock, with benches all the way round and a seam of amber that lights it.  Nobody's cut stone here for a hundred
   years; everybody still comes.
3. Who lives here: a Throh and a Sawk on their hundred and fourth bout, a Tyrogue who hasn't decided which of them he wants to be, a Chansey with the water and the bandages; and the benches, which are never
   empty: a Primeape who knows how it ought to be done, two Scraggy, an Exploud for the shouting, and an Onix counted as the back row.
4. The small places: the first stone, broken, at the top of the steps; the seam, with the one bit nothing has dared to bite; the gallery up in the rock, with the derrick they left; the fall that comes down
   through the best seats.
Heights: 0 the ring, 2 where you stand to watch, and the rock."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
o = Canvas(55, 51, '#')                                                                                              # the room they made of it
o.area('.', (23, 12), (25, 11), (30, 11), (31, 13), (32, 17), (35, 18), (45, 18), (49, 21), (51, 26), (51, 32), (47, 37), (41, 39), (35, 40), (33, 43), (33, 48), (30, 49), (30, 53), (25, 53), (25, 49), (21, 48), (20, 43), (18, 40),
       (12, 39), (6, 36), (4, 31), (4, 25), (7, 20), (12, 18), (19, 19), (21, 17), (22, 14))
r1, r2 = Canvas(55, 51, '.'), Canvas(55, 51, '.')                                                                    # the ring, and the step round it.  They were cut by different people
r1.area('r', (7, 27), (10, 25.4), (16, 25.4), (19, 24), (41, 24), (41, 25.4), (46, 27), (48, 28.6), (48, 31), (44, 34), (37, 34), (32, 36), (23, 36), (17, 34), (12, 34), (8, 32), (6, 30))
r2.area('r', (5.6, 26), (9, 24), (15, 24), (18, 23), (41, 23), (41, 24.4), (47, 26), (49.4, 28), (49.4, 32), (45, 36), (38, 36), (34, 37), (22, 37), (16, 39), (10, 38), (6, 34), (4.4, 31))
d = Canvas(55, 51, '.'); A = d.area; TOP = o.g == '#'
R = d.run
A('~', (6, 28), (9, 28), (10, 30), (9, 32), (7, 32), (6, 31))                                                        # it seeps in at one end
R('~', 3, (39.5, -3), (39.5, 26)); R('~', 2, (40, 26.4), (46, 27.6)); A('~', (45, 27), (48, 29), (48, 31), (46, 33), (45, 31))    # and at the other it comes straight down from the hole upstairs, through the best seats
COVER = d.text()
F = lambda fam: [K.P1('%s_f%d' % (fam, i)) for i in range(4)]
h = Sketch(55, 51, 57, rock('grey'), "0-50| 0", COVER, {}, water=('auto', 'Sea Cave', 'pf'), pond=('auto', 'Cave Pool', 'pf'), steps='grey', shade='e', hedge='char', floor=F('E'), ground=[F('S')[:2], F('S')[2:]])
up = Canvas(55, 51, '.'); up.area('u', (5, 10), (8, 7), (15, 6), (19, 9), (19, 14), (16, 17), (7, 17), (5, 15))        # the gallery they lowered the stone from, when there was stone
h.ht = np.where(o.g == '#', np.where(up.g == 'u', 5, 7), np.where(r1.g == 'r', 0, np.where(r2.g == 'r', 1, 2))); h.ht[:14, 38:41] = 6; h.settle(); h.ridges = True; h.rocky = h.ht > 2; h.wet = (h.c == '~') & ((h.ht == 0) | h.box(38, 0, 40, 24))
FAM = {n: K.STAMPS['rk_' + n]['layers'][1][0][0] for n in ('grey', 'basalt')}
def rock_(L, wet):                                                                                                   # the rock's black, and what's been walked on and sat on is grey
    r = Sketch.rock(h, L, wet)
    for y, x in np.argwhere(h.ht > 2):
        for k in (0, 1):
            if FAM['grey'] <= L[k, y, x] < FAM['grey'] + 48: L[k, y, x] += FAM['basalt'] - FAM['grey']
    return r
h.rock = rock_

h.flight(26, 22, 3, 2, 'grey'); h.flight(26, 36, 3, 2, 'grey')
P = h.put
h.planks(37, 20, 41, 21, 'pier'); P('hb_crane', 14, 7); P('cv_cart', 9, 11); P('x_boulder_grey', 11, 9); P('nt_log', 7, 10)
for x, y, k in ((20, 16, 'orange_c'), (22, 13, 'yellow_c'), (23, 9, 'orange_c'), (31, 9, 'yellow_c'), (33, 12, 'orange_c'), (34, 17, 'yellow_c'), (18, 16, 'yellow_c')): h.raws.append((2, x, y, K.P1('cr_' + k)))      # it runs on into the rock either side
# ---- the way in, and the board where the bouts go up
P('fw_brazier', 22, 42); P('wr_tally', 29, 41); P('pf_logbench', 23, 40); P('cv_lamp_on', 25, 38); P('cv_lamp_on', 29, 38); P('cv_lamp_on', 25, 20); P('cv_lamp_on', 29, 20)
# ---- the altar: the first stone, and it's broken
P('nr_col', 27, 20)
# ---- the seam, the thing in the middle of it that nothing has dared to bite, and the roots across the way through
for n, x, y in (('cr_orange_t', 24, 13), ('cr_yellow_e', 25, 13), ('cr_orange_c', 25, 15), ('cr_yellow_t', 30, 13), ('cr_orange_e', 30, 15), ('cr_yellow_c', 23, 14), ('cr_orange_e', 23, 16), ('cr_orange_t', 31, 16)): P(n, x, y)
for x, y in ((25, 14), (29, 14), (24, 16), (31, 16), (27, 15)): P('pf_glow', x, y)
P('gw_drape1', 26, 8); P('gw_drape0', 28, 8); P('gw_drape0', 24, 8)
# ---- the benches.  The north side was cut first and cut best; the south side brought its own
for x, y in ((12, 21), (15, 20), (21, 21), (32, 21), (12, 19), (21, 19)): P('pf_stonebench', x, y)
for x, y in ((18, 39), (21, 38), (31, 38), (35, 38), (12, 36)): P('pf_logbench', x, y)
P('hb_keg', 20, 39); P('hb_barrel2', 36, 39)
# ---- what's been thrown.  It's all been thrown at somebody
for x, y in ((9, 26), (44, 32), (33, 25), (12, 32)): P('x_boulder_grey', x, y)
P('nt_boulder', 36, 26); P('nt_boulder', 47, 34)
for x, y in ((24, 26), (17, 32), (36, 32), (31, 33), (14, 27), (39, 32)): h.tile('nt_rocks_s0', (x, y))
P('pf_roadstone', 6, 23); P('pf_roadstone', 8, 21); P('pf_roadstone', 48, 22); P('pf_roadstone', 47, 19)
P('cv_lamp_on', 14, 18); P('cv_lamp_on', 43, 18); P('cv_lamp_on', 8, 35); P('cv_lamp_on', 46, 36)
# ------------------------------------------------ who lives here
L = h.life
L('THROH', 20, 28, 'stands', face='right', why="is on his hundred and fourth bout with the other one"); L('SAWK', 23, 28, 'stands', face='left', why="has won fifty-one and lost fifty-one, and there were two draws")
L('TYROGUE', 21, 31, 'stands', face='up', why="sits at the ringside, and hasn't decided which of them he wants to be")
L('CHANSEY', 25, 31, 'stands', face='left', why='has the water and the bandages, and keeps the count')
L('PRIMEAPE', 18, 21, 'stands', face='down', why='knows how it ought to be done'); L('MANKEY', 19, 19, 'stands', face='down', why='knows as well, because he was told')
L('SCRAGGY', 19, 38, 'stands', face='up', why='has a good seat and stands on it'); L('SCRAGGY', 24, 37, 'stands', face='up', why="can't see for the other one")
L('EXPLOUD', 33, 38, 'stands', face='up', why='does the shouting for everybody at that end')
L('SKUNTANK', 45, 21, 'sleeps', why='has the whole of that side to himself')
L('ONIX', 10, 20, 'sleeps', why='was here when they cut the seats, and is counted as the back row')
L('RHYHORN', 34, 30, 'grazes', why='sweeps the ring after a bout, by walking about in it')
L('SABLEYE', 29, 16, 'stands', face='right', why="eats what the other one's guarding")
L('WHISCASH', 7, 30, 'swims', [(7, 29), (8, 30)], why='always knows who is going to win.  Nobody has ever asked')
L('WOOBAT', 24, 18, 'flies', [(18, 24), (30, 27), (32, 18)], why='goes from lamp to lamp')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
