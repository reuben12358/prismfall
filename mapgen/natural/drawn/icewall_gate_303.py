"""Rimeholt, the Icewall Gate (303).
1. What you'd tell a friend: that wall's ice, it's stood five hundred years, and nobody ever had to mend it.  Now look at the foot of it: it's standing in a puddle.
2. The big thing: the Wall.  It comes round the yard on three sides and it's five lines high by the old gatehouse; on the east it has begun to slump, line by line, and what comes off it runs across the yard
   to where the tower stands.
What the scene needs: you come in from the south and stop on (17, 19), something chimes, and the picture goes twelve to the right and three up: the tower, the wet grey ice round its feet, and an open fishing
hole that steams and that nobody's fishing.
3. Who lives here: whoever used to do what the machine does now (a Granbull who was never wrong about people, a Glalie on the Wall), whoever the machine has got wrong (a Froslass it says nothing about, a
   Magnemite it counts as a guest), and a Bergmite that's eating the foot of the Wall.
4. The small places: the hole, with the log and the empty rack beside it; the sled that got turned back, half unpacked; the dig, where you can see things in the ice; the climbers' lantern at the top of the slump.
Heights: 0 the yard, 1 to 5 the Wall.
WHAT IT'S BUILT OF.  Nobody built the Wall.  They cut a road through it, five lines deep and dead straight, and jammed a stone arch between two square towers in the mouth of the cut so the ice couldn't close.  Then, because
   the thickest wall in the north was standing there, they moved into it: the building nobody else has is the Watch's own, seven windows and two doors let into the face of the ice, with the Wall for its other three sides.
   Everything stone is square and squat.  A tall tower on ice is a tower lying down."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ------------------------------------------------ the Wall, a line at a time.  In the west they stand together; in the east they've come apart
z = [Canvas(40, 24, '.') for _ in range(6)]; W = lambda n, *p: z[n].area('#', *p)
W(1, (-1, -1), (41, -1), (41, 25), (20, 25), (21, 21), (25, 20), (31, 20), (36, 18), (37, 13), (37, 8), (31, 8), (31, 11), (26, 12), (25, 9), (23, 8), (12, 8), (5, 8), (4, 12), (4, 16), (5, 19), (12, 20), (15, 21), (15, 25), (-1, 25))
W(2, (-1, -1), (41, -1), (41, 25), (23, 25), (24, 22), (32, 22), (38, 19), (39, 13), (38, 7), (30, 7), (30, 9), (27, 10), (26, 8), (24, 7), (11, 7), (4, 7), (3, 12), (3, 17), (4, 20), (11, 21), (13, 22), (13, 25), (-1, 25))
W(3, (-1, -1), (41, -1), (41, 25), (34, 25), (39, 21), (40, 13), (39, 6), (28, 6), (24, 6), (10, 6), (3, 6), (2, 12), (2, 18), (3, 21), (10, 22), (11, 25), (-1, 25))
W(4, (-1, -1), (41, -1), (41, 5), (33, 4), (24, 5), (10, 5), (2, 5), (1, 11), (1, 19), (2, 22), (8, 23), (8, 25), (-1, 25))
W(5, (-1, -1), (41, -1), (41, 2), (30, 2), (24, 4), (10, 4), (1, 4), (0, 10), (-1, 10))
# ------------------------------------------------ what lies on it
d = Canvas(40, 24, '.'); A = d.area; R = d.run
A('i', (24, 9), (27, 12), (36, 11), (37, 17), (31, 20), (24, 20), (22, 17), (23, 13))                                 # grey and wet, like old glass
R('_', 6, (18, -3), (18, 10)); R('_', 3, (17.4, 9), (17.4, 25)); R('_', 2, (18, 14), (13, 15), (11, 17), (7, 17)); R('_', 2, (19, 13), (28, 13), (34, 10), off='~')
R('~', 2, (24, 10), (24, 13), (26, 14.5), (31, 16)); A('~', (30, 15), (34, 15), (35, 16), (34, 19), (31, 19), (31, 17), (30, 17))       # it runs from the slump to the tower
A('~', (24, 18), (27, 18), (27, 20), (24, 20))                                                                       # and that's the hole
COVER = d.text()
G4 = [[K.P1('sn_g0'), K.P1('sn_g1')], [K.P1('sn_g2'), K.P1('sn_g3')]]
h = Sketch(40, 24, 52, rock('ice'), "0-23| 0", COVER, {}, water=('auto', 'Still water snow', 'reborn'), pond=('auto', 'Frozen Pond', 'pf'), steps='ice', shade='s', hedge='snow', ground=G4, roads=[('auto', 'Packed Snow', 'pf')])
for n in range(1, 6): h.ht[z[n].g == '#'] = n
h.ht[0:8, 15:21] = 0; h.settle(); h.ridges = True; h.rocky |= h.ht > 0
def under(L):                                                                                                        # the bare ice is the floor itself
    Sketch.under(h, L); m = h.two((h.c == 'i') & (h.ht == 0)); e = shapes(m)
    for y, x in np.argwhere(m): L[0, y, x] = K.P1('wf_s%02d' % e[y, x])
h.under = under
P = h.put
# the gate: two square towers, a flat arch over the road between them, and a walk along the top of it
P('stw_tower_sq', 11, 3); P('stw_tower_sq', 22, 3)
stone = lambda n, r, x, y, *cs: h.raws.extend((2, x + i, y, max(K.STAMPS[n]['layers'][z][r][c] for z in range(3))) for i, c in enumerate(cs))      # a run of one piece's squares, by hand, onto the face of the ice
for q in (0, 1): stone('stw_arch_flat', q, 14, 6 + q, 0, 1, 2, 2, 2, 2, 3, 4)
stone('stw_bridge_land', 0, 14, 5, *[0] * 8)
# the Watch's own, let into the Wall: coping, a floor of windows, a floor of doors
stone('stw_wall_w', 0, 4, 3, 0); stone('stw_wall_m', 0, 5, 3, *[0] * 6)
for q in (0, 1): stone('stw_wall_windows', q, 4, 4 + q, 3, 4, 5, 0, 1, 2, 6); stone('stw_wall_doors', q, 4, 6 + q, 0, 1, 2, 3, 4, 5, 6)
h.knock = [(8, 7)]                                                                                                   # the arch on the right's where the sleds go in, and it's iced shut
h.house('ca1', 7, 16); DOORS = {(8, 13): (7, 16)}; WAIVE = ((8, 14),)                                            # (the long house stands on the old doorstep now)
h.raws += [(1, x + i, y, 7973) for x in (11, 22) for i in range(3) for y in (3, 4, 5)]                                                                       # a floor in the top of each tower, or you'd look down through it
P('lm_pylon', 31, 13); h.planks(22, 12, 26, 13, 'pier')
P('pf_signpost', 12, 14); P('fw_brazier', 13, 8); P('fw_brazier', 22, 8); P('fw_ban_i', 10, 8); P('fw_wood', 11, 11); P('fw_wood', 11, 12); P('hb_barrel2', 4, 8); P('fw_sled', 8, 8)
# ---- up on the Wall: what the watch has for a parapet, and somewhere to get out of the wind
P('wr_sledfort', 1, 1); P('wr_sledfort', 4, 1); P('wr_sledfort', 7, 1); P('wr_tent_w', 26, 0); P('fw_brazier', 25, 1)
# ---- the scanner: Meridian's posts and Meridian's brass, under the city's whale ribs
P('pf_whalebone', 15, 14); P('pf_whalebone', 20, 14); P('lm_holo', 15, 16); P('lm_holo', 20, 16); P('lm_news', 22, 14); P('lm_gen', 21, 18); P('pf_whalebone', 15, 20); P('pf_whalebone', 20, 20)
# ---- the lane for everybody else: a sled that's been unpacked, and a tent for the ones who've been told to wait
P('fw_sled', 9, 19); P('wr_tent_bone', 4, 17); P('mn_trunk_open', 8, 19)
# ---- the hole nobody fishes
P('nt_log', 27, 19); P('fw_rack', 28, 17); P('hb_keg', 27, 18); h.tile('fw_crack0', (25, 17), (33, 14)); h.tile('fw_crack1', (27, 17), (35, 14)); h.tile('fw_crack2', (23, 17), (34, 13))
for x, y in ((24, 17), (26, 18), (25, 18), (32, 16), (33, 15), (24, 10)): P('lm_steam0', x, y)
# ---- the slump: what's come off it, and a lantern at the top of the climb, with the rope at the foot of it
P('x_boulder_ice', 35, 15); P('cr_clear_c', 25, 10); P('cr_clear_t', 31, 10); P('x_boulder_ice', 34, 3); h.raws += [(2, x, y, K.P1('fw_peg')) for x, y in ((27, 7),)]; P('hb_rope', 29, 12)
# ---- the dig: you can see things in the ice there
P('cr_blue_t', 36, 8); P('cr_blue_e', 36, 12); P('cv_tools', 36, 10); P('hb_boxes', 32, 8)
# ------------------------------------------------ who lives here
L = h.life
L('GRANBULL', 14, 11, 'stands', face='right', why='used to be the one who looked at people as they came in, and was never wrong')
L('MAGNEMITE', 14, 17, 'stands', face='right', why="has been stuck to the scanner since they put it up.  It gets counted as a guest every time it moves")
L('GLALIE', 12, 4, 'stands', face='down', why='is the watch on the Wall, and has not blinked since the autumn'); L('SNORUNT', 3, 0, 'stands', face='down', why="is learning to be the watch, and can't see over")
L('PERRSERKER', 6, 8, 'sleeps', why="is on the watch's books as a guard")
L('CETITAN', 12, 19, 'stands', face='right', why='is harnessed to the sled that got turned back, and would like to know which way is forward'); L('CETODDLE', 13, 16, 'grazes', why='goes with the big one')
L('EEVEE', 9, 18, 'stands', face='left', why='has got into the trunk twice.  They are leaving it till last')
L('SNEASEL', 30, 11, 'bolts', why="blows the lantern out every time it's lit")
L('BERGMITE', 36, 14, 'stands', face='right', why="is eating the foot of the Wall.  It has got about a yard in")
L('JOLTIK', 30, 14, 'stands', face='right', why='lives off the tower and hums the same note it does'); L('BARBOACH', 25, 19, 'swims', [(25, 18), (24, 18)], why="keeps coming up to see if anybody's fishing yet")
L('FLETCHINDER', 24, 8, 'flies', [(18, 4), (12, 9), (20, 12)], why='nests in the arch, over the lamps')
L('FROSLASS', 24, 15, 'flies', [(18, 18), (21, 13)], face='left', why='goes through the scanner every evening, and it has never once said anything')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
