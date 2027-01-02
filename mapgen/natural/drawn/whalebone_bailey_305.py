"""Whalebone Keep, the bailey (305).
1. What you'd tell a friend: there are stairs down every side of that rock, because every winter for three hundred years you could walk up to it from anywhere.  Two of them go down into the water now.
2. The big thing: the rock.  It's black, it's an island for the first time anybody can remember, and the king's hall stands at the top of it under a whale.
3. Who lives here: an Empoleon who receives people; the smith's Magmar, and a Pawniard waiting its turn to be sharpened; a Greavard with the thanes; a Crabominable that sits on whichever step is the bottom one; and
   a Wailord that comes up, looks at the ribs, and goes down again.
4. The small places: the thanes' stones at the foot of the west bastion; the boatyard, on a rock where nobody had built a boat for a hundred years; the drowned stair that makes a good quay, with the sleds still parked at
   the top of it.
Heights: 0 the lake, 2 the lower ward, 5 the court, and the rock goes on up behind the hall.
WHAT IT'S BUILT OF.  A keep here isn't a tower, it's a wall with people living behind it.  The wall came first: two fat round bastions, because ice pushes and a round thing lets it go by, and one flat arch as wide as a
   sled-team.  Then the king's hall was put up in the shelter of it, and that's all you ever see of it from the court: a long blue roof with snow on the ridge, looking over the wall.  It's the one building nobody else has.
   Outside the wall it's logs on black stone like the rest of the city: the hird's house on the east, a cottage on the west."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ------------------------------------------------ the rock, a line at a time
z = [Canvas(36, 32, '.') for _ in range(9)]; W = lambda n, *p: z[n].area('#', *p)
W(8, (25, -1), (37, -1), (37, 4), (33, 5), (27, 5), (25, 3)); W(7, (24, -1), (37, -1), (37, 6), (34, 6), (26, 6), (24, 4)); W(6, (23, -1), (37, -1), (37, 7), (25, 7), (23, 5))                                                          # the crag, with the watch on it
W(5, (5, -1), (37, -1), (37, 16), (31, 17), (28, 18), (9, 18), (4.5, 18), (3, 16), (3, 9), (5, 6))
W(4, (4, -1), (37, -1), (37, 17), (31, 18), (28, 19), (4.5, 19), (2, 19), (2, 9), (4, 5))
W(3, (3, -1), (37, -1), (37, 18), (32, 19), (28, 20), (5, 20), (2, 20), (1, 18), (1, 8), (3, 4))
W(2, (2, -1), (37, -1), (37, 19), (33, 20), (31, 21), (31, 26), (28, 28), (19, 28), (18, 27), (13, 27), (12, 29), (6, 29), (4, 27), (4, 22.5), (1, 21), (0, 18), (0, 8), (2, 4))
W(1, (1, -1), (37, -1), (37, 20), (34, 21), (32, 22), (32, 27), (29, 29), (18, 29), (18, 28), (13, 28), (13, 30), (5, 30), (3, 28), (3, 24), (0, 22), (-1, 18), (-1, 7), (1, 3))
# ------------------------------------------------ what lies on it
d = Canvas(36, 32, '~'); A = d.area; R = d.run
d.g[z[1].g == '#'] = '.'
A('_', (13, 4), (19, 4), (19, 12), (18, 17), (14, 17), (13, 12)); A('_', (11, 20), (21, 20), (22, 24), (18, 26), (14, 26), (11, 24)); R('_', 4, (22, 22.5), (31, 23))
R('=', 2, (13, 16), (8, 15.5), (6, 15.5), off='_'); R('=', 2, (18, 16), (24, 15), (31, 14.5), off='_'); R('=', 2, (27, 15), (27, 17), off='_'); R('=', 2, (27, 20), (27, 22), off='_'); R('=', 2, (12, 24), (8, 26), (7.5, 28), off='_')
COVER = d.text()
G4 = [[K.P1('sn_g0'), K.P1('sn_g1')], [K.P1('sn_g2'), K.P1('sn_g3')]]
h = Sketch(36, 32, 52, rock('basalt'), "0-31| 0", COVER, {}, water=('auto', 'Still water snow', 'reborn'), pond=('auto', 'Frozen Pond', 'pf'), steps='basalt', shade='s', hedge='snow', ground=G4, roads=[('street', 'slate'), ('auto', 'Packed Snow', 'pf')])
for n in range(1, 9): h.ht[z[n].g == '#'] = n
h.settle(); h.ridges = True; h.rocky |= h.ht > 5
def under(L):                                                                                                        # the bare ice is the floor itself
    Sketch.under(h, L); m = h.two((h.c == 'i') & (h.ht == 0)); e = shapes(m)
    for y, x in np.argwhere(m): L[0, y, x] = K.P1('wf_s%02d' % e[y, x])
h.under = under
h.flight(14, 17, 4, 3, 'basalt'); h.flight(26, 17, 2, 3, 'basalt'); h.flight(14, 26, 4, 2, 'basalt')
h.flight(6, 28, 3, 2, 'basalt'); h.flight(21, 27, 3, 2, 'basalt')                                                    # the two that go down into the lake
h.raws += [(2, x, y, K.P1('st_basalt%d' % k)) for y, xs in ((30, (6, 7, 8)), (29, (21, 22, 23))) for k, x in enumerate(xs)]      # and one more step than there used to be to see
h.planks(14, 28, 17, 31, 'pier'); h.planks(30, 21, 35, 24, 'pier')
P = h.put
# ---- the Keep.  First the hall, as much of it as shows; then the wall in front of it: bastion, arch, bastion, and on the west a last bit of wall that runs into the rock
part(h, 'kf_long', 12, 0, [0, 1, 2, 3, 4]); P('fw_ban_i', 19, 3)
stone = lambda n, r, x, y, *cs: h.raws.extend((2, x + i, y, max(K.STAMPS[n]['layers'][z][r][c] for z in range(3))) for i, c in enumerate(cs))      # a run of one piece's squares, by hand
for x in (7, 20):
    P('stw_bastion', x, 3)
    for q in (0, 1): stone('stw_bastion_back', q, x, 1 + q, 0, 1); stone('stw_bastion_back', q, x + 3, 1 + q, 3, 4)
    stone('stw_tower_sq', 0, x + 2, 1, 1); h.raws += [(1, x + i, y, 7973) for i in (0, 1, 2, 3, 4) for y in (1, 2, 3, 4) if not (i in (0, 4) and y == 1)]                 # the back of it, and a floor to stand a watch on
for q in (0, 1): stone('stw_arch_flat', q, 12, 6 + q, 0, 1, 2, 2, 2, 2, 3, 4)
stone('stw_bridge_land', 0, 12, 5, *[0] * 8)
for q in (0, 1, 2): stone('stw_wall_m', q, 4, 5 + q, 0, 0, 0)
P('stw_tower_sq', 31, 0); h.raws += [(1, x, y, 7973) for x in (31, 32, 33) for y in (0, 1, 2)]; P('fw_brazier', 28, 2)                                                       # the watch on the crag: the same square tower the Icewall has
h.house('dp86', 6, 14); h.house('ca0', 28, 13); DOORS = {(6, 14): (6, 14), (25, 13): (28, 13)}                     # OUT ON THE ICE-FLOE at the cottage; peat smoke at the hird's
# ---- the court, between the ribs
for x, y in ((12, 11), (19, 11), (13, 20), (18, 20)): P('pf_whalebone', x, y)
P('fw_stone', 11, 13); P('fw_brazier', 21, 8); P('fw_brazier', 10, 8)
# ---- the thanes: a stone for each at the foot of the wall they built, and room for one more
P('fw_stone', 5, 8); P('fw_stone', 7, 8); P('fw_stone', 9, 10); P('fw_stone', 10, 11); h.tile('wr_bones0', (8, 9))
# ---- the smith, and the stores for the war
P('fw_brazier', 22, 15); P('cv_tools', 24, 16); P('wr_rack', 24, 12); P('hb_barrel2', 25, 15); P('wr_supply', 33, 9); P('hb_crates4', 32, 11); h.tile('wr_sacks', (34, 13), (34, 14)); P('hb_barrels', 20, 12); P('hb_shed', 22, 11); P('fw_wood', 24, 10)
# ---- the boatyard.  Nobody on this rock had built a boat for a hundred years
P('fw_boat_over', 5, 21); P('fw_boat_over', 8, 23); P('nt_log', 5, 25); P('pf_barricade', 8, 21); P('cv_tools', 7, 22); P('fw_brazier', 11, 20); P('hb_barrel', 10, 25)
# ---- the stair that makes a good quay, and the sleds parked at the top of it for a road that isn't there
P('fw_boat', 24, 29); P('fw_sled', 18, 25); P('fw_sled', 27, 25); P('pf_signpost', 25, 25); P('hb_rope', 24, 26)
P('fw_ban_i', 29, 19)
for n, x, y in (('fw_floe0', 1, 23), ('fw_floe1', 2, 26), ('fw_floe0', 11, 31), ('fw_floe1', 28, 30), ('fw_floe0', 33, 28), ('fw_floe1', 34, 26), ('fw_floe0', 0, 29), ('fw_floe1', 19, 30)): P(n, x, y)
# ------------------------------------------------ who lives here
L = h.life
L('EMPOLEON', 17, 11, 'stands', face='down', why="receives people.  The hirdmen have stopped correcting him")
L('CORVIKNIGHT', 26, 1, 'sleeps', why="is the Thane's.  It does the harbour in the morning, and has done it")
L('GREAVARD', 9, 9, 'sleeps', why='lies with the thanes.  It has the one place nobody has a stone for')
L('MAGMAR', 21, 16, 'stands', face='right', why="blows the smith's fire"); L('PAWNIARD', 24, 15, 'stands', face='down', why='comes to be sharpened, and waits its turn behind a sword')
L('CHIMECHO', 22, 21, 'stands', face='left', why='thinks it is the sixth bell')
L('MAMOSWINE', 28, 21, 'stands', face='right', why='has the third sled.  The other two are at the market gate already, and it knows')
L('SLOWBRO', 10, 23, 'stands', face='left', why="stands by the second boat, waiting for the lake.  It believes in that boat")
L('CRABOMINABLE', 7, 29, 'stands', face='down', why='sits on the bottom step.  Last week it was the bottom step but two')
L('GYARADOS', 1, 25, 'swims', [(1, 30), (0, 25)], face='down', why='goes round the rock all day.  It used to do it under the ice, and nobody knew')
L('WAILORD', 32, 30, 'swims', [(28, 31), (34, 29)], face='left', why='comes up, looks at the ribs, and goes down again')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
