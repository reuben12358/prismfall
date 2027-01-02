"""Wyrmscar Rift (864).
1. What it is: a bite.  Something closed its jaw on this mountain once and dragged three teeth through it, side by side, and where they touched the rock it ran like glass and is red yet.  People walk in the grooves.
   (The riders call the deep end the fang chamber, and Draven says so on this map: teeth, not claws.)
2. The one big thing: the three of them, lying across the whole map.  Each starts as a scratch in the west and gets wider and deeper going east, to a blunt heel that's still molten: that's where the tooth went in.
   Each is deeper than the one before.  You come in by the scratch end of the middle one; it's three paces wide there, because that's all it is.  The ridges between are thin, and each has fallen in once: that's the way through.
3. What's under it: at the heel of the last one the tooth went right through the floor into something else, and there's light coming up the hole.
4. Who lives here: the ones who think it was a relation.
Small places: the cold roost on the warm seam, ribs and all, where Sigrun stops, with the red glass round it; the hoard up in the first groove; the bells; three small scratches somebody's very pleased with; the hole.
Heights: 3 the first groove, 2 the middle one, 1 the last, 0 the hole.
Kit only, no art made here.  Dyed for the black rock behind the red; flight, the patch brush for the glass; the dark past the walls is plain ground.  Rocks are the other games' own (nt_)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 44, 40; P1 = K.P1
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
# ---- the first: the shallowest, and the hoard's in it
A = R((9, 10), (12, 8.5), (16, 7), (22, 6), (30, 5.5), (36, 5), (39, 6), (39, 11), (36, 12.5), (20, 12.5), (14, 12), (11, 11.5), (9, 11))
# ---- the middle one.  The door is the very end of the scratch
B = R((0, 17), (3, 17), (4, 16), (9, 16), (12, 15), (24, 15), (32, 14.5), (36, 14), (38, 15.5), (38, 22), (35, 23.5), (30, 24), (14, 24), (10, 22.5), (8, 21), (3, 20), (0, 20)); d.g[20, 1] = '.'
# ---- the last, the deepest
C = R((4, 28.5), (7, 27), (8, 26), (14, 26), (24, 25.5), (34, 25), (40, 24), (43, 25), (43, 31), (41, 32.5), (26, 32.5), (16, 32), (10, 31.5), (6, 30.5), (4, 29.5))
hole = R((37, 32), (42, 32), (42, 35), (41, 37), (38, 37), (37, 35))
# ---- the two dens: a cleft in the wall each
d.g[25, 9] = '.'; R((19, 32), (24, 32), (24, 34), (19, 34))
# ---- where the ridges fell in
gapA = R((21, 12), (24, 12), (24, 15), (21, 15)); gapB = R((29, 24), (32, 24), (32, 26), (29, 26))
# ---- the heels are still molten
d.area('~', (35, 6), (39, 6), (39, 11), (36, 11.5), (34, 9)); d.area('~', (34, 15.5), (38, 15.5), (38, 22), (35, 22.5), (33, 19)); d.area('~', (40, 25), (43, 25), (43, 30), (41, 30), (39, 27))
# ---- glass: nothing at the scratch end, a tongue of it widening to the heel
g = lambda *p: d.area('_', *p, on='.')
g((16, 9.5), (22, 8.5), (28, 7.5), (35, 6.5), (35, 11.5), (28, 11), (22, 10.5)); g((10, 18), (16, 17), (24, 16.5), (34, 15.5), (34, 22), (26, 20.5), (16, 19.5)); g((9, 28.5), (16, 27.5), (26, 27), (36, 26), (40, 26), (40, 31.5), (28, 31), (16, 30))
COVER = d.text()
G4 = [[P1('E_f1'), P1('E_f0')], [P1('E_f3'), P1('E_f2')]]
h = Dyed(W, H, 61, rock('rust'), "0-39| 2", COVER, {}, water=('auto', 'Magma', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='basalt', ground=G4, hedge='night', ease=False)
opened = h.c != '#'; low = np.full((H, W), 2); low[A] = 3; low[:14, 21:24] = 3; low[(np.arange(H)[:, None] >= 25) & opened] = 1; low[hole] = 0; low[31, 38:41] = 1
iy, ix = ND.distance_transform_edt(~opened, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~opened, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
tall = np.full((H, W), 2); tall[:6] = 3; tall[33:] = 1
h.ht = np.where(opened, low, low[iy, ix] + np.minimum(far, tall)); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~opened; h.wet &= h.c == '~'
h.flight(21, 13, 3, 1, 'basalt'); h.flight(29, 24, 3, 1, 'basalt'); h.flight(38, 31, 3, 1, 'basalt'); h.flight(38, 35, 3, 2, 'basalt')
h.dyed = [(~opened & (far >= 2) & (iy >= np.arange(H)[:, None]), 'basalt')]                                                            # the red's a skin on it: behind that the mountain's black
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    was(L)
    for y, x in np.argwhere(~opened):
        n = int(far[y, x] - tall[y, x])
        if n >= 1: L[:, y, x] = P1('L_m%d%s' % (min(3, n - 1), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0, 0
h.late = late
h.keep(864, (18, 21, 24, 21))                                                                         # the bells and their plaque, as they were
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- the way in, and the roost on the warm seam.  Nobody's had it since before Wyrmrest had a wall
P(('fw_brazier', 6, 16), ('pf_whalebone', 14, 15), ('pf_whalebone', 16, 15), ('pf_whalebone', 18, 15), ('pf_whalebone', 14, 18), ('pf_whalebone', 16, 18), ('pf_whalebone', 18, 18), ('wr_ban_bone', 18, 19), ('wr_ban_bone', 26, 19))
h.tile('cv_nest', (15, 17), (17, 18)); h.tile('wr_bones0', (16, 18)); h.tile('wr_bones1', (17, 17))
# ---- the hoard
P(('fw_skull', 21, 8)); h.tile('nt_stone_gl', (20, 8), (24, 9)); h.tile('nt_stone_gl2', (23, 8), (22, 7)); h.tile('hb_glint0', (22, 7), (20, 9)); h.tile('hb_glint2', (21, 7), (23, 9)); h.tile('wr_bones0', (19, 7))
# ---- what the claw pushed along, at the scratch ends; and what came down when the ridges went
P(('nt_boulder', 10, 10), ('nt_boulder', 5, 28), ('nt_boulder', 25, 22), ('nt_boulder', 24, 15), ('nt_boulder', 33, 23))
h.tile('nt_rocks_s0', (20, 15), (28, 23), (24, 12)); h.tile('nt_rocks_s1', (20, 12), (32, 25), (7, 27), (26, 16)); h.tile('nt_rocks_s2', (28, 26), (8, 30))
# ---- the seam down the middle of each, brighter the nearer the heel; and red glass where it splashed
h.tile('gd_crack0', (20, 9), (25, 9), (29, 9), (32, 9), (34, 8), (13, 18), (23, 18), (27, 18), (30, 18), (32, 19), (13, 29), (19, 29), (24, 29), (29, 29), (33, 28), (36, 28), (38, 27))
h.tile('gd_crack1', (27, 9), (31, 9), (33, 9), (25, 18), (29, 18), (31, 18), (33, 18), (16, 29), (27, 29), (31, 28), (35, 28), (37, 28))
h.tile('wr_ember0', (33, 8), (32, 17), (38, 29), (33, 10)); h.tile('wr_ember1', (34, 10), (32, 20), (37, 26)); h.tile('wr_ember2', (31, 8), (31, 21), (39, 30))
P(('cr_red_t', 33, 5), ('cr_red_e', 31, 5), ('cr_red_e', 38, 11), ('cr_red_t', 32, 14), ('cr_red_e', 30, 14), ('cr_red_e', 36, 22), ('cr_red_t', 37, 24), ('cr_red_e', 35, 24), ('cr_red_e', 42, 30))
h.tile('cr_red_c', (29, 6), (34, 12), (29, 15), (31, 23), (33, 25), (36, 31))
h.tile('cr_red_c', (13, 16), (19, 16), (22, 19), (12, 19), (24, 17)); P(('cr_red_e', 21, 15), ('cr_red_e', 13, 19))
# ---- the hole
P(('fw_smoke_w', 38, 34), ('fw_smoke_w', 40, 35), ('pf_glow', 38, 35), ('pf_glow', 40, 35)); h.tile('hb_glint3', (39, 36), (41, 33))
# ---- ash at the dens
h.tile('S_rubble0', (10, 26), (21, 32)); h.tile('S_rubble1', (8, 27), (19, 33), (22, 33))
# ---- three more, by the door.  Somebody's own
h.tile('gd_crack1', (10, 19), (10, 20), (10, 21))
def L(*a, **k): h.life(*a, **k)
L('AXEW', 11, 20, face='left', why="three scratches, side by side, all its own work.  It's waiting for somebody to notice"); L('FRAXURE', 12, 18, face='down', why="has noticed.  Is working out what to say")
L('SLIGGOO', 5, 20, face='right', why="as far from the hot end as there is without going out in the wind")
L('GIBLE', 28, 16, 'walks', [(28, 22)], face='down', why="pacing the middle one out.  It comes to seven Gibles, every time, and every time it checks")
L('GIBLE', 18, 26, 'walks', [(18, 31)], face='down', why="pacing the last one.  Six.  It hasn't told the other one yet")
L('TURTONATOR', 33, 21, 'sleeps', face='right', why="sits on the hot end like on an egg")
L('GABITE', 19, 9, face='right', why="brings the hoard a bright thing and takes one away, to see if anybody minds.  Nobody has, in its lifetime")
L('DRAKLOAK', 13, 9, 'flies', [(32, 7), (13, 9)], face='right', why="goes down the first groove at the height it was cut from"); L('DREEPY', 12, 10, 'flies', [(31, 8), (12, 10)], face='right', why="rides, and where it's thrown off, flies the rest")
L('CAMERUPT', 32, 11, 'sleeps', face='right', why="as near the heel as it can lie.  The only one here who finds it a bit chilly")
L('HAKAMOO', 15, 26, face='up', why="has done one line on the wall.  Is working on getting three at once")
L('DEINO', 12, 27, 'grazes', face='left', why="follows its nose along the wall to the warm cleft, and goes past it")
L('DRUDDIGON', 33, 30, 'sleeps', face='left', why="hasn't moved since it worked out what did this")
L('ZWEILOUS', 36, 30, face='right', why="one head wants to go down and look.  The other's seen the light and would like to go home")
if __name__ == '__main__': h.paint()
