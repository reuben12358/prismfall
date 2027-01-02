"""Rimeholt, the Thane's Harbour (300).
1. What you'd tell a friend: the town square is the lake, and it's got holes in it.
2. The big thing: the ice.  The old town keeps to the black rock above; everybody else lives out on the lake, and Meridian's three heat-towers are melting it from under them.  Every tower stands in its own hole.
   The streets were snow last winter.  Now they're planks.
3. Who lives here: the ones the thaw suits (a Walrein who has the fish loft to himself, gulls in from the sea, Remoraid that come up to look at people), and the ones it doesn't (an Eiscue whose head hasn't
   frozen over again, two Snorunt who've found somewhere warm, a Lapras who doesn't understand why it's summer).
4. The small places: the fish loft with half its gangway left; the ice-store, its cut hole and the last good blocks; the stone and the fire on the boards; the children's slide; three stones for three boats.
Heights: 0 the ice, 3 the rock the old town is on, 5 the ridge behind it.
WHAT IT'S BUILT OF.  The rock has no trees and the lake has no stone, so a house here is a ship laid on its side: logs as thick as a keel on a foot of black rock, one room deep, low in the wall, with a roof
   steep enough to drop its own snow.  On the rock they've had three hundred years and got big (the long house, two floors under one roof).  Out on the ice nobody builds what they can't drag: flat huts with the ice left on for a roof, and
   on the east side a wheelhouse off somebody's boat with the boat gone from under it.
The one building nobody else has: the Lake Hall, with its two wings and a roof of lake ice that comes down to the ground.  What's shut has a board across it: the ice-store is brick, and it's the only brick in the city,
   because it's the only house that has to keep the warm OUT."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
z = Canvas(46, 40, '0'); Z = z.area
Z('3', (-1, -1), (47, -1), (47, 9), (44, 12), (41, 15), (39, 17), (34, 17), (33, 18), (29, 18), (27, 20), (13, 20), (11, 20), (7, 20), (4, 18), (-1, 18))
Z('5', (-1, -1), (20, -1), (19, 2), (15, 3), (4, 3), (2, 5), (-1, 6)); Z('5', (27, -1), (47, -1), (47, 3), (42, 4), (33, 3), (28, 2))
d = Canvas(46, 40, '.'); A = d.area; R = d.run
# ---- the lake: all of it was ice
A('i', (-1, 18), (4, 18), (7, 20), (27, 20), (29, 18), (33, 18), (39, 17), (47, 10), (47, 41), (-1, 41))
# ---- and what isn't any more
A('~', (-1, 27), (3, 26), (7, 26), (8, 28), (12, 29), (14, 31), (13, 33), (16, 36), (20, 37), (20, 41), (-1, 41)); A('~', (26, 37), (30, 36), (33, 37), (42, 36), (44, 34), (47, 32), (47, 41), (26, 41))
A('~', (36, 29), (38, 28), (41, 28), (42, 30), (43, 33), (41, 33), (36, 33), (34, 32), (32, 31), (32, 29)); A('~', (31, 24), (33, 23), (36, 24), (37, 26), (34, 26), (31, 26)); A('~', (40, 24), (44, 24), (44, 26), (40, 26))
# ---- drifts, where the wind drops the snow: under the rock, and on whatever's lying about
S = lambda *p: A('.', *p, on='i')
S((-1, 17), (4, 18), (6, 20), (9, 20), (6, 21), (-1, 21)); S((28, 17), (35, 17), (35, 18), (32, 19), (28, 19)); S((40, 26), (47, 24), (47, 33), (43, 33), (42, 29)); S((15, 34), (19, 33), (20, 36), (17, 36)); S((38, 17), (47, 17), (47, 20), (40, 20))
A('%', (28, 31), (33, 31), (33, 34), (28, 34))                                                                    # where the children skate
# ---- trodden snow: the old town's streets, and the ones on the ice that haven't had to be boarded over yet
R('_', 5, (23.4, -2), (23.4, 3), off='~%'); R('_', 4, (24, 2), (24, 17), off='~%'); R('_', 2, (24, 9), (16, 9), (7, 9), (6, 12), (3, 13.5), (-1, 13.5), off='~%'); R('_', 2, (24, 16), (10, 16), (6, 14), off='~%'); R('_', 2, (3, 11), (3, 14), off='~%'); R('_', 2, (25, 15), (33, 14.5), (34, 12.5), (38, 12), off='~%'); R('_', 4, (38, 11), (38, 14), off='~%')
R('_', 3, (-2, 23.5), (6, 23.5), (13, 22.5), off='~%'); R('_', 3, (33, 20.5), (40, 21.5), (48, 22.5), off='~%'); R('_', 4, (38, 17), (38, 21), off='~%')
COVER = d.text()
G4 = [[K.P1('sn_g0'), K.P1('sn_g1')], [K.P1('sn_g2'), K.P1('sn_g3')]]
h = Sketch(46, 40, 52, rock('basalt'), "0-39| 0", COVER, {}, water=('auto', 'Still water snow', 'reborn'), pond=('auto', 'Frozen Pond', 'pf'), steps='basalt', shade='s', hedge='snow', ground=G4, roads=[('auto', 'Packed Snow', 'pf')])
for k in '35': h.ht[z.g == k] = int(k)
h.settle(); h.ridges = True
low = h.ht == 0; h.roads.insert(0, (('patch', 'wf_s'), h.two(low & np.isin(h.c, list('i')))))
h.flight(22, 17, 4, 3, 'basalt'); h.flight(36, 14, 4, 3, 'basalt')
# ---- the boards: laid where the ice was going, and wider every month
h.planks(21, 26, 25, 40, 'pier'); h.planks(20, 20, 27, 25, 'pier'); h.planks(12, 20, 19, 22, 'pier'); h.planks(28, 19, 33, 21, 'pier'); h.planks(26, 34, 36, 35, 'pier'); h.planks(37, 33, 41, 35, 'pier'); h.planks(33, 26, 35, 31, 'pier'); h.planks(8, 28, 9, 33, 'pier'); h.planks(0, 12, 1, 14, 'pier')
P = h.put
# ---- the old town, on the rock.  The long house has the ridge at its back; the net-maker's hut is in its lee; the harbour's own two stand where a sled can't miss them
h.house('ca0', 8, 7); h.house('kf_flat', 2, 10); h.house('ap_pcred', 10, 14); h.house('gl_martblue', 20, 14); h.house('dp86', 29, 13); P('kf_aframe2', 33, 4)
DOORS = {(8, 7): (8, 7), (34, 10): (2, 10), (29, 13): (29, 13)}                                                    # peat smoke at the long house; OUT ON THE ICE-FLOE at the hut; hearthlight round the shutters at the cottage
for x, y in ((20, 0), (26, 0), (21, 4), (26, 4), (21, 7), (26, 7)): P('pf_whalebone', x, y)                       # the ribs, in pairs, over the way up to the Keep
P('fw_stone', 18, 4); P('fw_stone', 19, 2); P('fw_stone', 17, 2)                                                   # three stones, for three boats
P('pf_signpost', 15, 13); P('pf_signpost', 23, 13); P('pf_signpost', 39, 12); P('fw_brazier', 26, 15); P('fw_ban_i', 35, 12)
P('hb_shed', 13, 5); P('fw_wood', 15, 7); P('fw_wood', 13, 12); P('fw_wood', 13, 13); P('fw_sled', 15, 11); P('hb_barrels', 17, 12); P('hb_barrel2', 7, 13)
P('fw_rack', 31, 5); P('pf_p_net', 28, 6); P('fw_rack', 29, 1); P('hb_barrel2', 32, 12); P('pf_p_net', 4, 11)
P('x_boulder_basalt', 42, 6)
# ---- the quay: the stone the tally's cut on, and the fire everybody ends up at
P('fw_stone', 26, 20); P('fw_brazier', 26, 24); P('pf_signpost', 20, 34); P('pf_logbench', 21, 24); P('hb_keg', 24, 24)
P('fw_stall_i', 30, 16); P('hb_barrel2', 33, 17); P('hb_crates4', 28, 19)
# ---- the towers, each in its hole
P('lm_pylon', 16, 26); P('lm_pylon', 29, 22); P('lm_pylon', 39, 29); P('hb_boxes', 18, 25)
h.tile('fw_crack1', (15, 30), (17, 32), (13, 28), (14, 32)); h.tile('fw_crack0', (18, 30), (15, 28), (37, 27), (31, 22)); h.tile('fw_crack2', (28, 25), (18, 28), (31, 30), (19, 29), (36, 24))
# ---- who lives on the lake: a flat hut up against the second tower, because it's warm, and that's the trouble with it; the watch's rack; the wheelhouse
h.house('kf_flat', 13, 26); P('fw_rack', 9, 24); P('fw_rack', 1, 19); P('hb_rope', 3, 20); P('fw_sled', 7, 21)
P('hb_wheelhouse', 42, 26); P('hb_rope', 41, 29); P('hb_barrel', 45, 28)
# ---- the fish loft: it was on the quay in the spring.  Two sheds and a landing on their own legs, and the gangway ends in the air
h.planks(0, 31, 6, 34, 'pier'); h.house('gl_fish', 2, 31); P('hb_shed', 5, 29); h.planks(3, 25, 4, 26, 'pier'); P('hb_crates4', 0, 33)
# ---- the ice-store, the hole it's cut from, and the last of the good blocks
h.house('ap_brickb', 42, 18); P('x_boulder_ice', 42, 19); P('cr_clear_t', 44, 18); P('cr_clear_t', 40, 18); h.tile('fw_peg', (39, 23)); P('cr_clear_t', 38, 24); P('cr_clear_t', 37, 24); P('cr_clear_c', 36, 26)
# ---- holes, boats, and what the fishermen sit on
P('fw_hole', 11, 28); P('fw_hole', 31, 28); P('fw_boat_over', 16, 34); P('fw_boat', 28, 37)
for n, x, y in (('fw_floe0', 14, 38), ('fw_floe1', 10, 37), ('fw_floe0', 44, 36), ('fw_floe1', 12, 31), ('fw_floe1', 35, 38), ('fw_floe0', 8, 36), ('fw_floe1', 18, 38)): P(n, x, y)
# ------------------------------------------------ who lives here
L = h.life
L('BERGMITE', 8, 27, 'grazes', why="came off Torstein's Avalugg and hasn't gone far"); L('BERGMITE', 10, 26, 'sleeps', why="came off Torstein's Avalugg and hasn't gone far")
L('WALREIN', 5, 33, 'sleeps', why='moved into the fish loft the night it was cut off.  Nobody has been out to argue'); 
L('SEALEO', 11, 33, 'swims', [(12, 35), (9, 36), (10, 35)], why='goes between the loft and the shore and will not say what is left')
L('SPHEAL', 30, 32, 'grazes', why="is what the children play with on the slide.  It doesn't mind which way it's pushed")
L('EISCUE', 18, 28, 'stands', face='left', why="put its head in the pool by the second tower.  It hasn't frozen over again yet, and it's been a week")
L('SNORUNT', 15, 31, 'stands', face='up', why="stands as near the tower as it can.  It's the warmest it has ever been, and it was taller last month"); L('SNORUNT', 17, 31, 'stands', face='up', why='does what the other one does')
L('PIPLUP', 15, 22, 'walks', [(19, 22), (23, 24), (24, 26), (24, 29)], face='right', why='leads the way over the boards to the swimming place'); L('PIPLUP', 13, 22, 'walks', [(18, 22), (22, 23), (23, 25), (23, 28)], face='right', why='is second'); L('PRINPLUP', 10, 22, 'stands', face='left', why="says he isn't with them")
L('PILOSWINE', 40, 21, 'walks', [(35, 20), (30, 20), (35, 20)], face='left', why='brings the sleds in from the market and takes them back')
L('SNEASEL', 30, 5, 'stands', face='right', why='has been watching the same rack since breakfast')
L('DELIBIRD', 13, 15, 'stands', face='left', why="brings the Gale Post to the Center, and doesn't leave till it's been given something")
L('LITTEN', 30, 14, 'sleeps', why='sleeps where the light from the shutters falls')
L('CORVIKNIGHT', 24, 9, 'flies', [(34, 3), (10, 2), (6, 12)], why="belongs to the Keep, and looks the harbour over for the Thane")
L('BEARTIC', 42, 23, 'stands', face='down', why='waits at the cut hole for whatever comes up to breathe'); L('CUBCHOO', 40, 22, 'grazes', why='is meant to be learning')
L('REMORAID', 37, 32, 'swims', [(42, 32), (38, 29)], why='comes up to look at the fisherman')
L('LAPRAS', 31, 38, 'swims', [(40, 38), (30, 39)], face='right', why="took people over the lake every summer.  She doesn't understand why it's summer")
L('WINGULL', 9, 38, 'flies', [(20, 38), (28, 36), (16, 30)], why='has come in from the sea.  There was never anything here for it before')
L('SNOM', 37, 23, 'sleeps', why='has eaten one corner off the best block')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
