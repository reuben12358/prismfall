"""The Ironway Ore-Bridge (635).  The idea: the ore comes this far on iron and no further.  A river has cut a gorge between two pinewoods, too deep to climb and too loud to talk across, and the
line goes over it in two jumps with a stone pier to land on in the middle.  On the far side the rails stop and it all goes on by horse.
THE BIG THING  The gorge: top right to bottom left, seven lines of rock down either side, and the river drops again just below the bridge.
Small places: the end of the line, a truck being shovelled out into a wagon; the perch in the pines with a view straight down the deck; the gap in the truss with a board across it; and a boat tied at the
foot of the pier, where nobody has any business to have got to.
7 the banks and the deck, 2 the river, 0 the river below its fall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(48, 30, '#')
# ---- what's open on top: the two bridgeheads, and a pocket off each
d.area('.', (-1, 11), (4, 11), (5, 8), (9, 7), (14, 11), (14, 19), (9, 21), (3, 22), (1, 19), (-1, 19))
d.area('.', (34, 11), (38, 10), (40, 6), (46, 4), (47, 10), (49, 11), (49, 19), (43, 19), (40, 21), (34, 20))
# ---- the river
d.area('~', (25, -1), (35, -1), (34, 5), (32, 10), (31, 13), (31, 18), (28, 21), (28, 27), (26, 31), (16, 31), (17, 27), (17, 13), (20, 9), (23, 4))
# ---- the road
d.area('_', (-1, 13), (11, 13), (11, 18), (-1, 18)); d.area('=', (37, 13), (49, 13), (49, 18), (37, 18)); d.run('=', 2, (44, 9), (44, 14))
COVER = d.text()
h = Sketch(48, 30, 60, rock('slate'), "0-29| 0", COVER, {}, wood=['nt_dpine_sh', 'nt_pine_sh', 'nt_dpine_sh'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('patch', 'S_floorpatch_')], steps='slate')
# ---- the walls, a line at a time.  (y, x): from row y down, that line runs at column x
def west(n, *at):
    ys = [a[0] for a in at] + [30]
    for i, (y, x) in enumerate(at): h.ht[y:ys[i + 1], :x + 1] = np.maximum(h.ht[y:ys[i + 1], :x + 1], n)
def east(n, *at):
    ys = [a[0] for a in at] + [30]
    for i, (y, x) in enumerate(at): h.ht[y:ys[i + 1], x:] = np.maximum(h.ht[y:ys[i + 1], x:], n)
h.ht[:23] = 2; h.ht[23] = 1                                                                            # the bed: one height above the fall, one below
west(7, (0, 11), (5, 10), (8, 11), (12, 11), (18, 10), (20, 8), (23, 6), (27, 4)); east(7, (0, 41), (4, 40), (7, 39), (10, 38), (12, 37), (20, 36), (22, 37), (26, 36))
west(6, (0, 12), (4, 11), (8, 12), (10, 13), (13, 12), (19, 11), (21, 9), (25, 7), (28, 5)); east(6, (0, 40), (5, 39), (8, 37), (12, 36), (20, 35), (22, 36), (25, 35))
west(5, (0, 19), (2, 18), (5, 17), (7, 16), (9, 15), (11, 14), (14, 13), (20, 12), (22, 11), (25, 10), (28, 7)); east(5, (0, 38), (6, 36), (9, 35), (19, 34), (22, 35), (24, 34))
west(4, (0, 20), (4, 19), (7, 17), (10, 15), (13, 14), (21, 13), (23, 12), (26, 11)); east(4, (0, 37), (7, 35), (11, 34), (13, 33), (18, 32), (22, 31), (25, 29))
west(3, (0, 22), (3, 21), (6, 19), (9, 17), (12, 15), (22, 14), (24, 13), (28, 12)); east(3, (0, 36), (4, 35), (8, 33), (13, 32), (19, 31), (21, 30), (24, 28))
west(2, (23, 15), (25, 14), (28, 13)); east(2, (23, 29), (26, 28)); west(1, (24, 16), (26, 15), (29, 14)); east(1, (24, 29), (27, 28))
h.ridges = True; h.settle(); h.wild &= h.ht == 7; h.wet &= h.c == '~'; h.rocky = (h.ht > 2) & (h.ht < 7); h.rocky[:23] |= (h.ht[:23] == 2) & ~h.wet[:23]; h.rocky[23:] |= (h.ht[23:] < 3) & ~h.wet[23:]
SHELF = (h.ht == 5) & h.box(0, 0, 22, 10) | (h.ht == 4) & h.box(29, 21, 40, 29); h.rocky &= ~SHELF           # two shelves with enough on them to hold a tree
# ---- the deck: two spans of iron, and the pier they meet on.  Railed both sides all the way: nobody gets down from here
T = K.P1; PAVE, GRATE, BOARD, TRUSS, TIES = T('sb_m'), T('lm_grate'), 7973, 4876, T('cv_rail_h')
h.clear(10, 11, 38, 21); h.raws += [(0, int(x), int(y), h.F['rock']['c']) for y, x in np.argwhere((h.ht < 7) & ~h.wet & ~SHELF)]                             # bare rock all the way down
for x in range(10, 39):
    for y in range(13, 18): h.raws += [(0, x, y, PAVE if 20 <= x <= 26 else GRATE if y == 14 else BOARD), (1, x, y, 0), (2, x, y, 0)]
    h.raws += [(1, x, 14, TIES)]
    if not 20 <= x <= 26: h.raws += [(2, x, 12, TRUSS)] + ([] if x in (29, 30) else [(2, x, 18, TRUSS)])
for x in range(20, 27):
    h.raws += [(0, x, 12, PAVE), (1, x, 12, 0), (2, x, 12, 0), (0, x, 18, PAVE)]
# the pier itself, in white stone, rounded on the side the river leaves by, and a parapet on the side it comes at
def st(n, c, r, x, y, under=None, z=1): h.raws.extend(([] if under is None else [(0, x, y, under)]) + ([(1, x, y, max(K.STAMPS[n]['layers'][q][r][c] for q in range(3))), (2, x, y, 505)] if z == 1 else [(2, x, y, max(K.STAMPS[n]['layers'][q][r][c] for q in range(3)))]))
RIVER = RC.vauto('rejuvenation', 'Still water', 0)
for x, c in zip(range(20, 27), (0, 1, 2, 2, 2, 3, 4)):
    st('stw_wall_m', 0, 0, x, 11, RIVER)
    for j in (1, 2, 3, 4): st('stw_bastion', c, j, x, 17 + j, PAVE if j == 1 else RIVER)
for j in (2, 3, 4): st('stw_bastion', 5, j, 27, 17 + j, z=2)
# ---- the line: over the deck, across the end of the road and into the buffers.  This is as far as iron goes
for x in range(39, 48): h.raws.append((2, x, 14, TIES))
h.raws += [(2, 9, 14, T('cv_rail_se')), (2, 9, 15, T('cv_rail_v')), (2, 9, 16, T('cv_rail_v')), (2, 9, 17, T('cv_rail_v'))]; h.tile('cv_cart', (9, 18)); h.tile('cv_rail_end', (9, 19))
for n, x, y in (('pf_wagon', 4, 18), ('nt_rocks_s0', 7, 19), ('nt_rocks_s2', 8, 20), ('S_rock1', 7, 20)): h.put(n, x, y)
# ---- the perch
for x, y in ((5, 7), (8, 6), (3, 9), (10, 8), (2, 20), (5, 10)): h.tree('nt_dpine_sh', x, y)
h.put('nt_log', 6, 9)
# ---- the gap in the truss, and the board across it
h.put('pf_barricade', 29, 17)
# ---- the boat at the foot of the pier
h.put('hb_boat4', 24, 8); h.tile('hb_rope', (25, 12)); h.tile('cv_chain', (25, 10))
# ---- the signal hut, its box and its arm; one lamp lit on the east span, and the one on the west that never is
h.house('gl_shed', 44, 8)
for n, x, y in (('eb_intake', 40, 10), ('pf_sigpole', 39, 10), ('pf_sigpole', 9, 10), ('cv_lamp_on', 32, 11), ('cv_lamp_off', 16, 11), ('pf_signpost', 4, 11), ('hb_barrel2', 47, 9)): h.put(n, x, y)
# ---- a stain in the water that comes down from the Leach Canyons and hugs the west bank
Y, X = np.mgrid[0:30, 0:48]; h.dyes = {'y': h.wet & (Y < 11) & (X + Y * .62 < 28.4) & (X < 26)}
# ---- the shelves
for x, y in ((14, 1), (12, 4), (32, 25), (32, 28)): h.tree('nt_dpine_sh', x, y)
h.tile('cv_nest', (16, 4)); h.tile('S_rock1', (15, 5)); h.tile('S_rock0', (17, 3))
# ---- who's here
h.life('MACHOP', 8, 18, 'stands', face='right', why='shovels the ore out of the truck and into the wagon, and has done since it was light')
h.life('TAUROS', 3, 18, 'stands', face='left', why='in front of the wagon; the ore goes the rest of the way with him')
h.life('WATCHOG', 40, 12, 'stands', face='left', why='watches the west lamp.  When it lights, a truck may cross.  It has never lit')
h.life('BOMBIRDIER', 15, 3, 'stands', face='right', why='nests on the shelf, and drops things on the bridge to hear them ring')
h.life('MAGNEMITE', 28, 12, 'flies', path=[(35, 12)], face='right', why='goes along the truss feeling for rust')
h.life('MAGNEMITE', 31, 18, 'flies', path=[(28, 18)], face='left', why='has found some, and keeps coming back to it')
h.life('SKIDDO', 33, 22, 'sleeps', face='down', why='on a shelf nobody can see a way down to')
h.life('GYARADOS', 19, 27, 'swims', path=[(24, 27)], face='right', why='under the fall, where the river drops whatever fell off the bridge')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
