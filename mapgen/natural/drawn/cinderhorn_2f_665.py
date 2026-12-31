"""The Cinderhorn, 2F (665).
1. What it is: halfway up the inside of a volcano, and in one corner of it it's raining.
2. The one big thing: the two throats, side by side, with the way up between them.  The east one's full of lava.  The west one's the one that lost its horn: there's no top on it any more, so the daylight comes down,
   and the rain, and everything that's ever fallen in; and there's grass.  A piece of the horn came down this way and stuck.
3. Who lives here: on the one side what came down the hole and couldn't get out, or came down it on purpose; on the other what you'd expect; and a few who stand on the line between and look.
4. Small places: the vent-watcher's landing, and his chart; the sluice, a sill the smiths built across the low end of the lake, with the drain under it; the bleeder's rock; the two stumps in the middle, where there used to be a wall between the throats; the Directorate's tap; the shore where the lake's gone
   cold; the garden.
1 the floor, the lava and the rain, 2 the garden's one step up, 4 the landing under the last stairs."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 55, 51
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); lv = Canvas(W, H, '1'); T = lambda n, *p: lv.area(n, *p); F = lambda *p: d.area('~', *p)
# ---- where you come up
R((22, 38), (31, 38), (34, 39), (35, 43), (33, 46), (31, 48), (24, 48), (21, 46), (20, 42))
# ---- the bleeder's rock, over the water that isn't
R((40, 39), (43, 36), (46, 34), (48, 37), (50, 40), (50, 44), (47, 47), (43, 46), (40, 43))
# ---- the floor between the throats, with the first of the vents out west and the last out east
R((15, 16), (21, 15), (24, 14), (31, 14), (35, 15), (37, 13), (40, 15), (46, 15), (48, 18), (47, 24), (45, 27), (38, 28), (34, 31), (20, 32), (16, 29), (15, 25), (10, 26), (6, 24), (5, 20), (7, 17))
# ---- the west throat
R((4, 9), (6, 5), (11, 3), (16, 4), (19, 8), (18, 12), (15, 14), (15, 18), (8, 18), (7, 14), (5, 12))
# ---- the shore where the lake's gone cold
R((5, 23), (12, 24), (14, 29), (9, 33), (10, 41), (6, 42), (4, 36), (4, 29))
# ---- the landing at the foot of the last stairs
R((22, 8), (25, 6), (30, 6), (33, 8), (32, 14), (22, 14)); T('4', (20, 5), (35, 5), (35, 13.9), (20, 13.9)); T('2', (2, 1), (20, 1), (20, 12), (17, 17), (6, 17), (2, 13))
# ---- what's left of the wall that was between them
X = lambda *p: d.area('#', *p)
X((17, 19), (20, 19), (23, 21), (23, 24), (20, 26), (18, 24), (16, 22)); X((31, 23), (34, 22), (36, 24), (36, 26), (33, 28), (31, 26))
# ---- and the piece of the horn
X((14, 5), (17, 6), (18, 9), (16, 11), (14, 9))
# ---- fire
F((37, 6), (43, 3), (50, 5), (52, 9), (50, 13), (44, 13), (39, 12), (36, 9)); d.run('~', 3, (50, 10), (51, 16), (50, 21), (51, 27))
F((46, 28), (49, 25), (53, 26), (53, 31), (47, 33), (42, 36), (40, 38), (40, 40), (35, 40), (35, 39), (31, 38), (27, 38), (21, 37), (19, 42), (13, 43), (10, 39), (10, 34), (14, 30), (20, 32), (27, 31), (34, 31), (38, 29))
d.g[31, 21:27] = '.'; d.g[37, 24:27] = '.'; d.g[31:38, 27:29] = '~'; d.g[32:37, 26] = '~'; d.g[38, 21:31] = '.'; d.g[30, 21:33] = '.'; d.g[38:41, 35:40] = '~'; d.g[41:43, 35:40] = '#'; d.g[40:43, 34] = '.'; d.g[39:44, 40] = '.'
for x, y in ((36, 29), (43, 35), (42, 36), (41, 37), (40, 38), (32, 38), (34, 39), (18, 31), (21, 37), (22, 37), (23, 37), (20, 39), (20, 40)): d.g[y, x] = '.'                                 # crumbs along the shore
# ---- how high the lake's been: black where it's set
L_ = lambda *p: d.area('_', *p, on='.')
L_((4, 27), (9, 29), (14, 27), (14, 30), (9, 34), (11, 42), (6, 43), (4, 38)); L_((17, 32), (17, 29), (21, 27), (24, 27), (24, 22), (26, 18), (30, 18), (30, 24), (31, 28), (36, 28), (34, 32)); L_((21, 38), (31, 38), (33, 41), (28, 41), (25, 43), (22, 41)); L_((40, 39), (43, 36), (45, 37), (43, 40), (43, 43), (40, 43))
L_((38, 14), (46, 15), (48, 18), (48, 25), (45, 23), (45, 18), (40, 16))
# ---- rain
d.g[7, 9:12] = '%'; d.g[8, 8:13] = '%'; d.g[9, 8:14] = '%'; d.g[10, 9:14] = '%'; d.g[11, 10:13] = '%'
COVER = d.text()
G4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f3'), K.P1('E_f2')]]
class Chimney(Dyed):
    """daylight down one side and fire down the other"""
    def rock(self, L, wet): self.dyed = [(self.lit, 'grey'), (self.hot, 'rust'), (self.warm, 'brown')]; return super().rock(L, wet)
    def under(self, L):
        super().under(L); flat = ~self.wet & ~self.cl; green = self.two(self.grass & flat); ring = self.dust & flat & ~green; s = shapes(ring | self.wet); by = ND.binary_dilation(green, np.ones((3, 3)))
        for y, x in np.argwhere(green): L[0, y, x] = K.SH_GRASS[y % 2][x % 2]; L[1, y, x] = 0
        for y, x in np.argwhere(ring):
            L[1, y, x] = L[1, y, x] or K.P1('S_floorpatch_%02d' % s[y, x])
            if by[y, x]: L[0, y, x] = K.SH_GRASS[y % 2][x % 2]
h = Chimney(W, H, 61, rock('basalt'), "0-50| 1", COVER, {}, water=('auto', 'Magma', 'pf'), pond=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='basalt', shade='n', hedge='char', ground=G4, ease=False)
ground = h.c != '#'; low = lv.g.astype(int); low[h.c == '~'] = 1
n = np.full((H, W), 3); iy, ix = ND.distance_transform_edt(~ground, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ground, low, low[iy, ix] + np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.wet &= (h.c == '~') | (h.c == '%')
fire = h.c == '~'; h.hot = ND.binary_dilation(fire, np.ones((3, 3)), iterations=2); h.warm = ND.binary_dilation(h.hot, np.ones((3, 3))) & ~h.hot
h.lit = Canvas(W, H, '.').area('#', (2, 2), (9, -1), (18, 0), (23, 5), (21, 13), (16, 16), (12, 18), (7, 16), (2, 13)); h.warm &= ~h.lit
h.dust = Canvas(W, H, '.').area('#', (4, 6), (9, 3), (16, 4), (19, 7), (17, 12), (15, 15), (13, 19), (9, 19), (7, 15), (4, 12)) & (h.c != '#'); h.grass = Canvas(W, H, '.').area('#', (6, 8), (9, 5), (13, 5), (14, 9), (17, 11), (14, 14), (9, 14), (6, 12)) & (h.c != '#')
def late(L, was=h.late):
    for y, x in np.argwhere(~ground):
        k = int(far[y, x])
        if k > 3 and (x, y) not in h.pieces: L[0, y, x] = K.P1('E_m%d%s' % (min(3, k - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])); L[2, y, x] = L[2, y, x] or 505
    was(L)
h.late = late
h.flight(26, 11, 3, 3, 'basalt'); h.flight(10, 16, 3, 1, 'basalt')
P = lambda *t: [h.put(*q) for q in t]
STONE, CHIP = 28380, 28381
def cr(colour, *at): [h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c')) for k, x, y in at]                  # t tall, e short, c a cluster; y is the row it stands on
# ---- the two places that drain: square for square as they were
h.keep(665, (26, 31, 28, 37), (35, 40, 39, 42))
# ---- up to the top, and down to the floor below
h.flight(26, 3, 3, 3, 'basalt'); h.raws += [(1, x, y, 505) for x in (26, 27, 28) for y in (2, 3, 4, 5, 48)] + [(0, x, y, 23906) for x in (26, 27, 28) for y in (2, 48)]; h.flight(26, 46, 3, 2, 'basalt')
P(('cv_lamp_on', 24, 6), ('cv_lamp_on', 30, 6), ('E_stal', 32, 9)); h.tile('E_rock0', (23, 9)); h.tile('E_rubble0', (29, 10), (24, 11))
# ---- the vent-watcher's landing: a fire, a bench, and a chart with every hour of the gauge on it
P(('fw_brazier', 22, 42), ('pf_logbench', 23, 45), ('wr_tally', 29, 38), ('cv_lamp_on', 33, 43), ('hb_barrel2', 21, 40), ('E_stal', 33, 40)); h.tile('wr_dial', (31, 41)); h.tile('lm_gearbox', (32, 41)); h.tile('wr_sacks', (22, 45), (22, 46)); h.tile('E_rock1', (31, 45), (24, 39)); h.tile('E_rubble0', (30, 44), (25, 46)); h.tile('cv_chalkx', (32, 44))
# ---- the bleeder's rock
P(('cv_pump', 44, 39), ('E_stal', 49, 40), ('E_stal', 41, 43), ('cv_lamp_on', 46, 36)); h.tile('lm_gearbox', (46, 40)); h.tile('lm_cable_v', (44, 38), (44, 37)); h.tile('hb_rope', (43, 41)); h.tile('E_rock0', (45, 45), (48, 38)); h.tile('E_rubble0', (44, 43), (47, 41)); cr('orange', ('t', 46, 35), ('c', 47, 36), ('e', 42, 38)); cr('red', ('c', 49, 43))
# ---- the first vent, in the last of the daylight
P(('pf_roadstone', 6, 18)); h.tile('cv_lever_l', (9, 19)); h.tile('lm_gearbox', (8, 19)); cr('grey', ('t', 5, 21), ('c', 6, 21), ('e', 14, 24), ('c', 13, 24)); h.tile(STONE, (13, 18), (7, 23)); h.tile(CHIP, (12, 17), (14, 19), (8, 24))
# ---- the second, behind the big stump
h.tile('cv_lever_l', (21, 17)); h.tile('lm_gearbox', (20, 17)); P(('cv_lamp_on', 19, 16)); h.tile('hb_rope', (22, 16)); h.tile('E_rock0', (24, 15), (16, 18)); h.tile('E_rock1', (22, 25), (24, 24))
# ---- the third, on the hot side
h.tile('cv_lever_l', (45, 19)); h.tile('lm_gearbox', (46, 19)); cr('orange', ('t', 47, 18), ('e', 46, 16), ('c', 47, 20), ('c', 44, 16)); cr('red', ('t', 46, 24), ('c', 45, 25), ('e', 47, 22)); cr('yellow', ('c', 42, 16)); P(('E_stal', 40, 25)); h.tile('E_rock0', (41, 24))
# ---- the Directorate's tap, its wire in the lake
P(('lm_gen', 30, 19), ('lm_monitors', 32, 19), ('lm_rack', 29, 19), ('hb_boxes', 34, 20)); h.tile('wr_dial', (33, 17)); h.tile('lm_junction_on', (34, 17)); h.tile('lm_cable_v', *[(30, y) for y in range(21, 31)])
# ---- the shore where it's gone cold
P(('L_stal', 5, 34), ('L_stal', 6, 39), ('x_boulder_basalt', 5, 28)); cr('grey', ('t', 4, 32), ('c', 5, 32), ('e', 5, 38), ('c', 9, 39)); h.tile('L_rock0', (10, 30), (5, 37), (12, 28)); h.tile('L_rock1', (11, 29), (6, 41), (9, 37)); h.tile('L_rubble0', (8, 38), (6, 33)); h.tile('L_rubble1', (11, 28), (7, 40))
h.tile('L_rock0', (33, 30), (20, 29)); h.tile('L_rock1', (22, 30), (32, 29), (26, 21)); h.tile('L_rubble0', (24, 28), (28, 26)); h.tile('L_rubble1', (29, 22), (21, 28)); cr('red', ('c', 34, 29), ('e', 18, 30))
# ---- the garden
P(('nt_sapling', 7, 11), ('x_boulder_basalt', 17, 10)); h.tile('nt_fern0', (12, 6), (7, 8), (14, 12)); h.tile('nt_fern1', (13, 6), (12, 13)); h.tile('gr_tuft0', (8, 6), (11, 13), (15, 12)); h.tile('gr_tuft1', (10, 5), (9, 13), (7, 9)); h.tile('gr_clover0', (11, 5), (13, 12)); h.tile('gr_clover1', (8, 12), (6, 10)); h.tile(STONE, (16, 12), (17, 8)); h.tile(CHIP, (15, 13), (18, 9), (5, 9), (12, 14))
for x, y in ((9, 5), (11, 9), (7, 9), (14, 11)): h.put('cv_shaft', x, y, 99)
# ---- who lives here
h.life('LOTAD', 10, 9, 'swims', [(10, 9), (12, 9), (11, 10), (10, 10)], face='right', why="in the only pond in the mountain.  It rained for a week and he came with it")
h.life('SUNKERN', 9, 6, face='up', why="blew in as a seed.  Looks up all day at the place it came from")
h.life('SUNKERN', 14, 13, face='up', why="the same, off the same flower")
h.life('COTTONEE', 13, 8, 'flies', [(13, 8), (15, 7), (16, 9), (13, 10), (11, 7)], face='down', why="on its way down the shaft.  The warm air from the floor keeps taking it back up again")
h.life('SHROOMISH', 8, 12, 'sleeps', face='right', why="in the shade of the one tree, where it's never dry")
h.life('CRUSTLE', 13, 21, face='left', why="has a piece of the horn on for a house.  It's the only one here that thinks the horn coming down was good news")
h.life('CARKOL', 11, 20, face='up', why="stands just where the rain stops, and hisses")
h.life('MAGMAR', 9, 14, face='right', why="has been trying to set light to the grass.  It's wet.  It can't make it out")
h.life('GRAVELER', 6, 30, face='right', why="one end of a game: they roll the small one across to each other")
h.life('GEODUDE', 8, 30, 'walks', [(8, 30), (8, 33), (7, 34), (8, 33)], face='down', why="the small one")
h.life('GRAVELER', 7, 35, face='up', why="the other end of it")
h.life('MAGNEMITE', 31, 18, face='down', why="stuck to the Directorate's rig by its own choosing")
h.life('MAGNEMITE', 36, 18, 'flies', [(36, 18), (34, 18), (32, 17), (34, 16)], face='left', why="wants its turn")
h.life('DRIFLOON', 43, 7, 'flies', [(43, 7), (48, 6), (49, 10), (44, 11), (40, 9)], face='right', why="goes up on the hot air over the east throat and never gets to the top before it cools")
h.life('FLETCHLING', 43, 25, face='right', why="fell out of a nest a long way up.  It's warm, it's fed, and it's stopped shouting")
h.life('MAGMORTAR', 40, 38, 'sleeps', face='left', why="asleep with both its arms in the lake, cooling them")
h.life('TORRACAT', 24, 43, 'sleeps', face='left', why="the vent-watcher's.  It has the warm side of the brazier, and he has the other")
h.life('MACHOKE', 30, 46, face='left', why="brings the coal up.  He's done the stairs eleven times today and he's having a minute")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
