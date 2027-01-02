"""Rimeholt, Net Row (314).
1. What you'd tell a friend: everybody used to laugh at Net Row for building on stilts over ice.
2. The big thing: the Row.  One street, all of it boards, on legs over black water, that goes crookedly out from the rock to the point; and past the point there's a roof.
3. Who lives here: a Spidops that mends better than the net-mender, a Delcatty at the warm end of the smokehouse, an Octillery that untangles lines; and under the boards the Spheal, who don't go far from the
   legs any more, and a Dhelmise that somebody caught in the spring and put back.
4. The small places: the legs past the point, with no Row on them; the child's jetty; the smokehouse; a camp out on the ice with nobody left in it but whoever's keeping the fire in.
What the scene needs, at dawn after the thaw: you on (8, 14), Juno on (7, 15) or (5, 17), and Anja out on the sunken roof at (2, 13).
Heights: 0 the lake, 3 the rock the old town's on, 5 its ridge.
WHAT IT'S BUILT OF.  Round logs, driven through the ice when there was ice, sawn level, and boards across them; and on the boards nothing heavier than a boat would carry.  So the houses are narrow, one window wide, stood on end with
   a glass room at the top to watch the nets from, and there's no black stone anywhere but on the shore.  The building nobody else has is the smokehouse, with a fire in it, on a wooden street.  There were two of them once."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ------------------------------------------------ the shore
z = [Canvas(40, 28, '.') for _ in range(6)]; W = lambda n, *p: z[n].area('#', *p)
W(1, (31, -1), (41, -1), (41, 25), (36, 25), (34, 23), (31, 22), (30, 18), (30, 9), (29, 5), (30, 2)); W(2, (32, -1), (41, -1), (41, 24), (37, 24), (35, 22), (32, 21), (31, 18), (31, 9), (30, 6), (31, 2)); W(3, (33, -1), (41, -1), (41, 23), (38, 23), (36, 21), (33, 20), (32, 18), (32, 9), (31.5, 7), (32, 3))
W(4, (34, -1), (41, -1), (41, 7), (37, 7), (35, 6), (34, 3)); W(5, (35, -1), (41, -1), (41, 6), (38, 6), (36, 4))
d = Canvas(40, 28, '~'); A = d.area; R = d.run
d.g[z[1].g == '#'] = '.'
# ---- what's left of the ice to the north, and the leads they cut in it when it was worth cutting
A('i', (-1, -1), (28, -1), (28, 3), (25, 5), (16, 4), (12, 5), (5, 5), (3, 8), (-1, 9)); A('~', (6, -1), (8, -1), (8, 6), (6, 6)); A('~', (17, 0), (17, -1), (19, -1), (19, 5), (17, 5)); A('~', (7, 1), (18, 1), (18, 3), (7, 3))
R('_', 3, (41, 14.5), (33, 14.5)); R('_', 2, (37, 15), (37, 18), off='~')
COVER = d.text()
G4 = [[K.P1('sn_g0'), K.P1('sn_g1')], [K.P1('sn_g2'), K.P1('sn_g3')]]
h = Sketch(40, 28, 52, rock('basalt'), "0-27| 0", COVER, {}, water=('auto', 'Still water snow', 'reborn'), pond=('auto', 'Frozen Pond', 'pf'), steps='basalt', shade='s', hedge='snow', ground=G4, roads=[('auto', 'Packed Snow', 'pf')])
for n in range(1, 6): h.ht[z[n].g == '#'] = n
h.settle(); h.ridges = True
def under(L):                                                                                                        # the bare ice is the floor itself
    Sketch.under(h, L); m = h.two((h.c == 'i') & (h.ht == 0)); e = shapes(m)
    for y, x in np.argwhere(m): L[0, y, x] = K.P1('wf_s%02d' % e[y, x])
h.under = under
# ------------------------------------------------ the Row, board by board, from the rock out to the point
DECKS = [(24, 13, 33, 15), (20, 12, 25, 14), (12, 11, 20, 14), (6, 13, 13, 15), (3, 14, 6, 19),                       # the street
         (19, 8, 20, 11), (14, 15, 16, 21), (25, 16, 30, 18), (26, 19, 28, 21), (9, 16, 10, 18)]                     # what goes off it
for b in DECKS: h.planks(*b, 'pier')
deck = np.zeros((28, 40), bool)
for x0, y0, x1, y1 in DECKS: deck[y0:y1 + 1, x0:x1 + 1] = True
on = lambda x, y: 0 <= x < 40 and 0 <= y < 28 and deck[y, x]; side = lambda x, y: 0 if not on(x - 1, y) else 2 if not on(x + 1, y) else 1
h.raws += [(0, int(x), int(y), 4280 + side(x, y)) for y, x in np.argwhere(deck)]                                    # brown boards, with the dark showing between them
WET = lambda x, y: 0 <= x < 40 and 0 <= y < 28 and not deck[y, x] and h.c[y, x] == '~' and h.ht[y, x] == 0
for y, x in np.argwhere(deck):                                                                                       # and what they're laid on: a beam along the back, log ends along the front, and the legs going down
    x, y = int(x), int(y)
    if WET(x, y - 1) and (x, y - 1) not in {(a, b) for a in range(8, 28) for b in range(6, 13)}: h.raws += [(0, x, y - 1, h.water), (1, x, y - 1, 4272 + side(x, y)), (2, x, y - 1, 505)]
    if WET(x, y + 1):
        h.raws += [(0, x, y + 1, h.water), (1, x, y + 1, 4296 + side(x, y)), (2, x, y + 1, 505)]
        if WET(x, y + 2): h.raws += [(0, x, y + 2, h.water), (1, x, y + 2, 4304 + side(x, y)), (2, x, y + 2, 505)]
P = h.put
h.house('kf_flat', 10, 12); h.house('gl_fish', 16, 10); h.house('port_house', 23, 11); h.house('port_house', 26, 12); h.house('dp86', 36, 8)
DOORS = {(10, 12): (10, 12), (23, 11): (23, 11)}
part(h, 'gl_fish', 0, 12, [0, 1])                                                                                          # the end house.  It went in the autumn
h.raws += [(1, x, y, t) for x, y, t in ((0, 16, 4305), (1, 16, 4306), (0, 19, 4306), (3, 22, 4304), (4, 22, 4306), (7, 22, 4304), (8, 22, 4305), (4, 25, 4305), (8, 25, 4306))]; h.raws += [(z, x, y, t) for z, t in ((0, h.water), (2, 505)) for x, y in ((0, 16), (1, 16), (0, 19), (3, 22), (4, 22), (7, 22), (8, 22), (4, 25), (8, 25))]                             # the Row used to go on: the legs are still there
P('hb_barrel', 1, 21); P('fw_floe1', 6, 25)
# ---- the smokehouse
for x, y in ((17, 5),): P('fw_smoke_w', x, y)
P('hb_fish', 15, 11); P('pf_p_net', 9, 17)
# ---- nets, all along the weather side
P('pf_p_net', 19, 13); P('fw_rack', 22, 13); P('fw_rack', 29, 13); P('pf_p_net', 25, 17); P('hb_rope', 28, 16); P('hb_barrel2', 30, 17); P('hb_keg', 26, 21)
P('fw_brazier', 3, 15); P('hb_boxes', 3, 18); P('hb_buoy', 6, 19); P('cv_lamp_on', 28, 12); P('cv_lamp_on', 12, 14); P('cv_lamp_on', 16, 20); P('cv_lamp_on', 28, 20)
# ---- boats, tied up under the boards out of the weather
P('fw_boat', 17, 18); P('fw_boat', 21, 16); P('fw_boat', 11, 21); P('fw_boat', 23, 20); P('fw_floe0', 22, 25); P('fw_floe1', 33, 26); P('fw_floe0', 18, 23)
# ---- on the rock
P('pf_signpost', 35, 11); P('hb_crane', 33, 16); P('fw_boat_over', 33, 9); P('fw_wood', 38, 9); P('hb_barrels', 38, 11)
# ---- out on the ice: somebody's camp.  The lead opened behind them; they were fetched off it, and there wasn't room in the boat for the tent
P('wr_tent_w', 21, 0); P('fw_sled', 24, 3); P('fw_brazier', 25, 0); P('fw_hole', 20, 3); h.tile('cr_clear_c', (0, 1), (1, 1), (2, 1), (3, 1), (3, 0), (4, 0)); h.tile('fw_peg', (1, 4), (20, 4), (26, 2));       # (a ridge of piled ice: the people of the dawn scene wait behind it) P('cr_clear_t', 9, 3); P('cr_clear_t', 11, 3); P('cr_clear_c', 13, 4); h.tile('fw_crack0', (2, 5), (22, 4)); h.tile('fw_crack1', (3, 4), (27, 1))
# ------------------------------------------------ who lives here
L = h.life
L('SPIDOPS', 18, 14, 'stands', face='left', why="mends with the net-mender.  Its knots are better, and they've both noticed")
L('DELCATTY', 13, 12, 'sleeps', why='has the warm end of the smokehouse wall')
L('PELIPPER', 26, 20, 'stands', face='down', why='has the end of the long jetty, and minds who comes past')
L('PYUKUMUKU', 14, 21, 'stands', face='down', why='is put back in the water every evening by the child, and has climbed out again by morning')
L('OCTILLERY', 20, 19, 'swims', [(22, 18), (20, 21)], why='untangles lines, eight at a time, for a fish each')
L('SPHEAL', 12, 18, 'swims', [(12, 20), (11, 18)], why='stays in by the legs.  They all do now'); L('SPHEAL', 8, 19, 'swims', [(7, 18), (8, 20)], why='stays in by the legs')
L('DHELMISE', 2, 22, 'swims', [(2, 26), (5, 26)], why="came up in a net in the spring, and they put it back")
L('FINIZEN', 22, 23, 'swims', [(32, 24), (24, 22)], face='right', why='meets the boats, and is wrong about which ones have fish')
L('TENTACOOL', 18, 2, 'swims', [(18, 0), (18, 4)], why='has come up the lead from the open sea'); L('TENTACOOL', 9, 2, 'swims', [(15, 2), (7, 2)], why='has come up the lead from the open sea')
L('FRIGIBAX', 23, 3, 'stands', face='down', why='has moved into the camp and is keeping the fire in')
L('RATTATA', 27, 16, 'bolts', why="lives in the nets")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
