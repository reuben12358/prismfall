"""Rimeholt, the Sinking Quarter (309).
1. What you'd tell a friend: it was level with the market last spring.  It's three steps down now, the steps are new, and everybody keeps a boat on the doorstep.
2. The big thing: the break.  The ice the quarter stands on has come away from the city's and gone down, further in the west than in the east, so there's a cliff of ice across the top that wasn't there;
   and the street that ran straight from the market to the lower houses stops at black water and goes on at the other side.
What the scenes need, so that nobody draws over it: row 19 is where you run, from 21 to 31, the night the ice goes, and the eye opens at (21, 21); three people wait on slabs at (15, 21), (22, 23) and (27, 20).
After it, events lay water, two boats and a sunken roof exactly where they say; that ground has to be there first.
3. Who lives here: the ones who are helping (a Machoke carrying people's things up the steps, a Timburr adding a board to the bridge, a Floatzel on duty by the bell), the ones who've come in with the water (a
   Wailmer, a Frillish that comes up the crack after dark), and a Snorlax, asleep where the ice is thinnest.
4. The small places: the bell; somebody's clock and armchair out on the ice; the house between the two breaks that nobody can get to; the first house that went, with its roof still showing; a boat at every door.
Heights: 0 the quarter, 3 the city's ice in the north-west, 2 and 1 the shelves it has torn into towards the east.
WHAT IT'S BUILT OF.  The same logs and black stone as the harbour, and the same snow on top, but no two of these houses stand at one height any more: that's what you see.  Up on the city's ice they're level and dry; the
   next one's on a shelf by itself with no way down; the two at the bottom have water at the gable; and off the south shore there's a ridge, a chimney and no house.  That last one is the one building nobody else has."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
z = Canvas(40, 32, '0'); Z = z.area
Z('1', (-1, -1), (41, -1), (41, 9), (37, 9), (35, 11), (29, 11), (27, 12), (13, 12), (12, 11), (3, 11), (1, 9), (-1, 8)); Z('2', (-1, -1), (37, -1), (37, 6), (36, 9), (28, 9), (27, 11), (24, 11), (-1, 11)); Z('3', (-1, -1), (26, -1), (26, 3), (28, 5), (25, 9), (24, 12), (13, 12), (12, 11), (3, 11), (1, 8), (-1, 7))
d = Canvas(40, 32, 'i'); A = d.area; R = d.run
d.g[z.g != '0'] = '.'
# ---- the black water: a crack under the west bridge, a street's width at the bell, and out into the lake
A('~', (12, 20), (23, 20), (23, 21), (26, 21), (26, 22), (28, 22), (28, 20), (34, 20), (41, 19), (41, 23), (29, 23), (29, 28), (27, 28), (27, 24), (23, 24), (23, 23), (21, 23), (21, 24), (20, 24), (20, 23), (12, 23))
A('~', (11, 15), (15, 15), (15, 17), (11, 17)); A('~', (27, 15), (31, 15), (31, 17), (27, 17))                       # and round the towers' feet, where it began
A('~', (-1, 17), (2, 17), (3, 20), (2, 23), (3, 26), (5, 28), (16, 28), (17, 29), (21, 29), (22, 28), (27, 27), (35, 27), (37, 25), (37, 21), (41, 20), (41, 33), (-1, 33))
# ---- the street.  It was one street: down from the market, past the bell, and straight on to the lower houses
R('_', 4, (20, -3), (20, 9), off='~'); R('_', 3, (20.5, 9), (20.5, 21), off='~'); R('_', 3, (21.5, 24), (20.5, 27), (19.5, 30), off='~')
R('_', 3, (41, 15.5), (34, 16), (31, 18), (23, 18), (17, 18), (10, 18), (4, 18), off='~'); R('_', 2, (13, 22), (13, 25), (21, 26), off='~'); R('_', 2, (13, 25), (6, 26.5), off='~'); R('_', 2, (30, 18), (30, 20), off='~'); R('_', 2, (30, 23), (30.5, 24.5), (34, 24.5), off='~'); R('_', 2, (19, 4), (12, 7.5), (3, 7.5), off='~')
S = lambda *p: A('.', *p, on='i')
S((-1, 8), (4, 11), (14, 12), (28, 12), (30, 11), (38, 9), (41, 9), (41, 12), (34, 12), (30, 13), (24, 12.5), (12, 13), (10, 12), (3, 12), (3, 17), (-1, 17)); S((3, 26), (9, 26), (12, 29), (5, 29)); S((14, 21), (19, 21), (22, 24), (27, 24), (26, 28), (11, 28), (11, 26), (13, 25), (13, 23)); S((28, 22), (38, 22), (37, 28), (28, 28)); S((32, 17), (41, 17), (41, 20), (32, 20))
COVER = d.text()
G4 = [[K.P1('sn_g0'), K.P1('sn_g1')], [K.P1('sn_g2'), K.P1('sn_g3')]]
h = Sketch(40, 32, 52, rock('ice'), "0-31| 0", COVER, {}, water=('auto', 'Still water snow', 'reborn'), pond=('auto', 'Frozen Pond', 'pf'), steps='ice', shade='s', hedge='snow', ground=G4, roads=[('auto', 'Packed Snow', 'pf')])
for k in '123': h.ht[z.g == k] = int(k)
h.ht[0:2, 0:15] = 5; h.ht[0:1, 15:16] = 4                                                                            # what's been ploughed off the market, along the top; the people of the night scene wait behind it
h.settle(); h.ridges = True
def under(L):                                                                                                        # the bare ice is the floor itself
    Sketch.under(h, L); m = h.two((h.c == 'i') & (h.ht == 0)); e = shapes(m)
    for y, x in np.argwhere(m): L[0, y, x] = K.P1('wf_s%02d' % e[y, x])
h.under = under
h.flight(19, 9, 3, 3, 'ice')
h.planks(12, 19, 14, 22, 'pier'); h.planks(29, 19, 30, 23, 'pier'); h.planks(16, 22, 17, 24, 'pier')
P = h.put
h.house('ca1', 6, 16); h.house('kf_flat', 33, 23); h.house('dp86', 6, 25); h.house('dp86', 3, 6)
DOORS = {(6, 16): (6, 16), (33, 23): (33, 23), (6, 25): (6, 25)}
P('lm_pylon', 12, 12); P('lm_pylon', 28, 12); P('vb_bell', 22, 12)
P('pf_signpost', 36, 12); P('pf_signpost', 17, 13); P('pf_signpost', 17, 4)
h.house('ca0', 31, 7)                                                           # the one between the two breaks.  Its steps went, and nobody has built it new ones
# ---- where the lake let go of the city: the line goes on from the bridge to the west shore, and from the tower's feet to the water
h.tile('fw_crack0', (11, 19), (8, 20), (4, 19), (27, 18), (30, 18)); h.tile('fw_crack1', (10, 20), (7, 19), (28, 17), (26, 19), (16, 19), (23, 18), (25, 16)); h.tile('fw_crack2', (9, 19), (5, 20), (29, 18), (22, 19), (24, 19), (10, 16))
P('fw_floe1', 15, 21); h.tile('fw_crack0', (27, 20), (22, 24)); h.tile('fw_crack1', (26, 20), (21, 24))              # the three slabs: one adrift by the bridge, and two corners of the bank that are about to be
P('fw_floe0', 19, 21); P('fw_floe0', 27, 26); P('fw_floe1', 12, 30); P('fw_floe0', 38, 22); P('fw_floe1', 1, 24); P('fw_floe0', 33, 29)
# ---- a boat on every doorstep
P('fw_boat', 3, 18); P('fw_boat_over', 8, 27); P('fw_boat', 34, 24); P('hb_rope', 6, 18)
# ---- the new steps, and what's waiting at the foot of them to be carried up
P('fw_brazier', 17, 7); P('fw_brazier', 22, 7); P('mn_clock', 26, 12); P('mn_trunk', 26, 14); P('mn_chairR_down', 27, 13); P('fw_sled', 15, 12)
# ---- up on the good ice
P('fw_wood', 7, 6); P('fw_rack', 8, 2); P('pf_wlamp', 23, 1); P('hb_crates4', 8, 4); P('hb_barrel2', 27, 6)
# ---- the lower houses
P('hb_barrel2', 9, 22); P('pf_p_net', 14, 24); P('fw_rack', 24, 26); P('hb_fish', 22, 26); P('hb_post1', 17, 27); P('fw_boat', 21, 29); P('hb_keg', 31, 25); P('pf_wlamp', 31, 15)
part(h, 'ca0', 24, 28, [0, 1, 2]); P('fw_floe1', 23, 31); P('fw_floe0', 31, 30); P('fw_floe1', 27, 31)                                                                                          # the first one that went, in the spring
# ---- the water steams
for x, y in ((11, 14), (14, 14), (30, 14), (18, 20), (20, 21), (24, 22), (31, 20)): P('lm_steam0', x, y)
# ------------------------------------------------ who lives here
L = h.life
L('SNORLAX', 24, 18, 'sleeps', why="is asleep where the ice is thinnest.  Nobody can shift him, and everybody goes round on tiptoe")
L('FLOATZEL', 18, 15, 'stands', face='down', why="is on duty by the bell, and has never had to go yet")
L('VANILLITE', 15, 14, 'stands', face='left', why='stands by the tower because it is warm.  It was taller in the spring')
L('MACHOKE', 20, 13, 'walks', [(20, 9), (20, 4)], face='up', why="carries people's things up to the market side, for nothing"); L('MACHOP', 25, 15, 'stands', face='up', why='is guarding the clock till he comes back')
L('TIMBURR', 15, 18, 'stands', face='left', why="is adding a board to the bridge.  It was one board shorter yesterday")
L('SLOWPOKE', 19, 23, 'stands', face='down', why="has its tail in the warm crack.  Nothing has bitten since the spring, and it's in no hurry")
L('KRABBY', 11, 27, 'bolts', why='lives under the bridge')
L('CRAMORANT', 19, 28, 'stands', face='right', why="has something in its bill.  It isn't a fish")
L('WAILMER', 7, 30, 'swims', [(5, 30), (8, 29)], why='has never been able to get this far in before')
L('FRILLISH', 28, 26, 'swims', [(28, 24), (27, 22)], face='up', why='comes up the crack after dark, and it has been getting dark earlier')
L('LAPRAS', 38, 26, 'swims', [(38, 29), (36, 30)], face='left', why='goes up and down outside the nets, calling for somebody')
L('CORVISQUIRE', 31, 8, 'flies', [(33, 13), (31, 5)], face='up', why="takes bread to the house nobody can get to, so there must be somebody in it")
L('ESPURR', 10, 5, 'stands', face='down', why='belongs to one of the lower houses, and has moved in with the neighbours')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
