"""The Sandcastle (759): the barrow by itself out on the glass, at the west end of the Obsidian Barrows.
What it is: somebody's tomb, and the dune came in at the back.  The Palossand in the yard lives here, and this is what it does all day.
The big thing: the castle.  A gate, a wall, towers, a keep with four storeys, and a moat all the way round it.  It's as good as a real one.  It's made of sand.
What's happened since: nothing.  That's the trouble.  It's waiting for the tide.  There's never been a tide here.
Who's here: the Palossand's out in the yard.  In here there are two Sandygast, who've each got one of their own on the go, and they don't stand up; a Houndstone, whose tomb it was, who's been given the castle yard; an Inkay, who's been
to the sea, and goes round the moat to show them; a Misdreavus, who does the waves; and a Xatu, who knows when the tide's coming.
0 all of it.
Where things are: one in the keep's yard, if you go in at the gate; one in the moat; one under what fell down."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Sandcastle"
W, H = 38, 26; P1 = K.P1
MOVED = {(5, 12): (20, 10), (9, 14): (4, 9), (27, 7): (31, 9)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#'); box = lambda ch, x0, y0, x1, y1, **k: d.area(ch, (x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1), **k)
d.g[A((4, 4), (27, 4), (30, 5), (34, 6), (35, 9), (35, 17), (31, 19), (30, 20), (21, 20), (21, 23), (18, 23), (18, 20), (6, 20), (2, 18), (2, 6))] = '.'; floor = d.g == '.'
d.area('_', (4, 4), (29, 4), (33, 7), (33, 13), (35, 15), (31, 19), (24, 20), (8, 20), (2, 18), (2, 6), on='.')      # the sand, as far as it's come in
box('=', 3, 15, 27, 16, on='._'); box('=', 3, 6, 4, 16, on='._'); box('=', 26, 6, 27, 16, on='._')           # the moat
h = Dyed(W, H, 57, rock('basalt'), "0-25| 0", d.text(), {}, roads=[('patch', 'E_floorpatch_'), ('patch', 'S_floorpatch_')], steps='basalt', shade='n', hedge='dry', ground=[[P1('L_f0'), P1('L_f1')], [P1('L_f3'), P1('L_f2')]], ease=False)
sand = h.roads[0][1] | ND.binary_dilation(h.roads[1][1], np.ones((3, 3))) & floor; full = sand & (shapes(sand) == 0); h.roads[0] = (h.roads[0][0], sand); full &= ~h.roads[1][1]; full[15:17, 14:17] = False
h.raws += [q for y, x in np.argwhere(full) for q in ((0, int(x), int(y), P1('E_floorpatch_00')), (1, int(x), int(y), 0))]                 # the sand goes on under everything
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 22, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.raws.append((0, 3, 6, P1('E_floorpatch_00')))
# ---- the castle: the towers at the back, the walls down the sides, the keep, the towers at the front, and the gate
P(('stt_tower_round', 5, 2), ('stt_tower_round', 23, 2)); h.wall_away(5, 8, 10, 't'); h.wall_away(24, 8, 10, 't')
h.wall(8, 22, 4, 't')
P(('stt_tower_step', 13, 1), ('stt_tower_round', 5, 9), ('stt_tower_round', 23, 9), ('stt_gate_open', 14, 12)); h.wall(8, 13, 12, 't'); h.wall(17, 22, 12, 't')
h.planks(14, 15, 16, 16)
# ---- shells, because you have to have shells, and the bucket and spade
T('cs_shell1', (13, 15), (17, 15)); T('cs_shell0', (11, 17), (19, 17)); T('hb_keg', (22, 18)); T('cv_tools', (23, 18)); T('cs_wrack0', (4, 12)); T('cs_wrack2', (26, 13), (9, 16))
# ---- the other two's
G = rock('sand')
for a, b in ((31, 6), (29, 14), (33, 11)):
    for i, t in enumerate(G['big']): T(t, (a + i % 2, b + i // 2))
T(G['heap'][0], (30, 8), (32, 14), (31, 16)); T(G['heap'][1], (33, 8), (30, 17), (32, 10)); P(('stt_post_round', 29, 9),); T('cs_shell1', (30, 12), (28, 18)); T('cs_shell0', (32, 17))
# ---- and whose it was before that
P(('fw_stone', 34, 15), ('L_stal', 34, 8), ('fw_brazier', 21, 18), ('fw_brazier', 17, 18)); T('L_rubble0', (34, 10), (20, 21), (33, 17)); T('L_rubble1', (18, 20), (6, 19), (32, 5))
L('SANDYGAST', 31, 11, face='down', why="its fourth.  The first three are over there"); L('SANDYGAST', 29, 17, face='left', why="has stopped, to look at the big one.  It's quite quiet")
L('HOUNDSTONE', 10, 10, 'sleeps', face='right', why="it was his tomb.  They asked him first, and gave him the yard")
L('INKAY', 4, 8, 'flies', [(4, 15), (26, 15), (26, 8), (26, 15), (4, 15)], face='down', why="has been to the sea.  Goes round the moat to show them what it ought to look like")
L('MISDREAVUS', 20, 6, 'flies', [(22, 7), (18, 5)], face='down', why="does the noise of the waves, to be kind")
L('XATU', 24, 17, face='left', turns=False, why="knows when the tide's coming.  Hasn't told them")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
