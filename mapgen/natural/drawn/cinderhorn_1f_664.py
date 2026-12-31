"""The Cinderhorn, 1F (664).
1. What it is: a mountain with two horns has two throats, and one of them's gone out.
2. The one big thing: the lava, and where it used to be.  It comes in at the top and it ought to part in two round the rock in the middle.  The east arm does.  The west arm stopped behind a plug of its own crust, the
   day that horn fell, and it's a dry bed now, black, all the way round the back and out at the bottom, with the smiths' iron bridges still going over it to keep your feet off nothing.
   Rock's red where it's near the lava and black where it isn't.  The crystals are the same: they're orange on the one side, and on the other they've gone out.
3. Who lives here: everybody who lived in the west arm is moving to the east one, and whoever likes it cold and doesn't want company has moved in.
4. Small places: the smiths' porch, with the ash blown in at the door; Ragnar's wall, a boulder at a time; the den, and the coal cart nobody went back for; the pump on its shelf, that nobody's been up to since; the
   rock in the middle with the two arms either side of it; Magda's socks; the long iron walk on the east.
0 the dry bed, 1 the floor and the lava, 4 the shelves and the way up, and the rock three lines over that."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 55, 51
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); lv = Canvas(W, H, '1'); T = lambda n, *p: lv.area(n, *p)
# ---- the porch, open to the Ashmarch
R((23, 40), (27, 39), (32, 40), (34, 42), (33, 46), (31, 48), (32, 52), (23, 52), (24, 49), (21, 47), (20, 43))
# ---- Ragnar's end
R((7, 39), (11, 37), (15, 38), (18, 40), (18, 45), (14, 45), (12, 47), (7, 46), (5, 43))
# ---- the den, and the squeeze between it and Ragnar
R((5, 22), (8, 20), (9, 16), (14, 16), (14, 20), (17, 23), (15, 29), (14, 32), (16, 34), (16, 37), (12, 36), (13, 38), (9, 38), (8, 34), (5, 32), (3, 28))
# ---- the hub
R((18, 32), (34, 32), (36, 34), (34, 37), (30, 38), (31, 41), (24, 41), (24, 38), (18, 37))
# ---- the rock in the middle, with the first valve on it, and the step down its west side
R((19, 18), (26, 18), (32, 17), (34, 21), (32, 26), (34, 29), (32, 33), (18, 33), (17, 28), (18, 22)); T('4', (20, 18), (26, 19), (32, 17), (34, 21), (32, 26), (33, 32), (18, 32), (18, 23)); T('2', (17, 23), (18.4, 24), (18.4, 28), (17, 30))
# ---- the pump's shelf, over the den
R((6, 11), (8, 7), (14, 5), (18, 7), (19, 11), (17, 13), (18, 17), (6, 17)); T('4', (5, 4), (20, 4), (20, 13), (16, 17), (7, 17), (5, 13))
# ---- the hall under the stairs up, the gallery, and the second valve's rock
R((23, 9), (25, 6), (31, 6), (34, 8), (35, 12), (33, 15), (24, 16), (22, 13)); T('4', (21, 5), (36, 5), (36, 14), (31, 16), (23, 16), (21, 13))
R((38, 11), (41, 8), (47, 6), (51, 8), (52, 12), (52, 16), (38, 16)); T('4', (36, 5), (53, 5), (53, 16), (36, 16))
R((37, 18), (43, 17), (48, 19), (47, 24), (49, 28), (47, 33), (36, 33), (37, 28), (36, 22)); T('4', (37, 18), (43, 17), (48, 19), (47, 24), (49, 32), (37, 32), (37, 27), (36, 22)); T('2', (45, 18), (48, 19), (48, 24), (46, 22))
# ---- the landing under it, and Magda's
R((38, 32), (47, 32), (52, 35), (51, 38), (47, 38), (45, 40), (49, 41), (50, 44), (47, 46), (43, 45), (41, 47), (38, 45), (38, 40), (41, 39), (39, 37))
# ---- the arm that runs
d.run('~', 3, (34, -3), (34, 3), (36, 8), (36, 13), (34, 18), (35, 23), (35, 30), (37, 34), (36, 39), (35, 43), (37, 48), (37, 54)); d.area('~', (35, 31), (38, 33), (39, 35), (37, 38), (34, 36)); d.run('~', 2, (35, 17), (42, 18), (50, 17)); d.area('~', (47, 16), (53, 16), (53, 23), (51, 28), (53, 33), (50, 35), (47, 32), (49, 27), (48, 21))
# ---- and the arm that doesn't
B = lambda w, *p: (d.run('_', w, *p, off='~'), lv.run('0', w, *p))
B(2, (30, 17), (25, 18), (20, 17)); B(3, (20, 18), (17, 20), (16, 25), (16, 32), (18, 36), (19, 41), (18, 46), (17, 54)); d.area('_', (15, 31), (18, 32), (20, 33), (20, 34), (16, 34)); lv.area('0', (15, 31), (18, 32), (20, 33), (20, 34), (16, 34))
d.g[15, 37] = '~'
# ---- the ash that's come in at the door
d.area('=', (23, 52), (24, 50), (25, 47), (28, 45), (30, 47), (30, 49), (31, 52), on='.'); d.area('=', (29, 40), (32, 41), (31, 43), (29, 42), on='.')
COVER = d.text()
G4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f3'), K.P1('E_f2')]]
h = Dyed(W, H, 61, rock('basalt'), "0-50| 1", COVER, {}, water=('auto', 'Magma', 'pf'), roads=[('patch', 'L_floorpatch_'), ('patch', 'S_floorpatch_')], steps='basalt', shade='n', hedge='char', ground=G4, ease=False)
ground = h.c != '#'; low = lv.g.astype(int); low[h.c == '~'] = 1
n = np.full((H, W), 3); iy, ix = ND.distance_transform_edt(~ground, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ground, low, low[iy, ix] + np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.wet &= h.c == '~'
hot = ND.binary_dilation(h.wet, np.ones((3, 3)), iterations=2); warm = ND.binary_dilation(hot, np.ones((3, 3))) & ~hot; h.dyed = [(hot, 'rust'), (warm, 'brown')]
def late(L, was=h.late):
    for y, x in np.argwhere(~ground):
        k = int(far[y, x])
        if k > 3 and (x, y) not in h.pieces: L[0, y, x] = K.P1('E_m%d%s' % (min(3, k - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])); L[2, y, x] = L[2, y, x] or 505
    was(L)
h.late = late
h.flight(10, 14, 3, 3, 'basalt'); h.flight(23, 29, 3, 3, 'basalt'); h.flight(41, 29, 4, 3, 'basalt'); h.flight(50, 13, 2, 3, 'basalt')
# ---- the smiths' iron: where it goes, a stretch at a time
GR = K.P1('lm_grate'); RAIL = K.P1('lm_railing_m')
def iron(x0, y0, x1, y1): h.raws += [(z, x, y, t) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z, t in ((0, 0), (1, GR), (2, 0))]
iron(15, 34, 20, 36); iron(16, 41, 21, 43); iron(34, 34, 39, 36); iron(33, 41, 38, 43); iron(31, 9, 40, 11); iron(42, 13, 44, 21); iron(50, 16, 51, 24); iron(48, 24, 50, 26); iron(48, 27, 49, 35)
h.flight(26, 3, 3, 3, 'basalt'); h.raws += [(1, x, y, 505) for x in (26, 27, 28) for y in (2, 3, 4, 5)] + [(0, x, 2, 23906) for x in (26, 27, 28)]
P = lambda *t: [h.put(*q) for q in t]
STONE, CHIP = 28380, 28381
def cr(colour, *at): [h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c')) for k, x, y in at]                  # t tall, e short, c a cluster; y is the row it stands on
# ---- the smiths' porch
P(('fw_brazier', 23, 43), ('pf_logbench', 21, 45), ('wr_rack', 32, 44), ('hb_barrel2', 24, 45), ('cv_lamp_on', 24, 47), ('cv_lamp_on', 31, 46)); h.tile('wr_dial', (29, 43)); h.tile('lm_gearbox', (30, 43)); h.tile('lm_cable_h', (31, 43), (32, 43)); h.tile('wr_sacks', (22, 42), (21, 42), (23, 41)); h.tile('lm_junk2', (23, 47)); h.tile('cv_tools', (32, 40))
# ---- Ragnar's wall: one he hasn't got to, one he's on, one he's done
P(('x_boulder_basalt', 6, 39), ('x_boulder_basalt', 9, 38), ('pf_logbench', 13, 45), ('cv_lamp_on', 15, 38)); h.tile(STONE, (6, 43), (7, 44), (13, 39)); h.tile(CHIP, (7, 43), (8, 44), (6, 42), (14, 40)); h.tile('L_rubble0', (8, 43), (7, 45)); h.tile('L_rubble1', (7, 42), (9, 45), (12, 39))
# ---- the den.  Three smiths came through here with a load of coal, and left without it
P(('E_stal', 6, 23), ('E_stal', 14, 18), ('E_stal', 6, 30), ('x_boulder_basalt', 4, 27), ('cr_grey_t', 5, 25)); h.tile('cv_cart', (12, 24)); h.tile('wr_sacks', (13, 25), (11, 23)); h.tile('L_rock1', (12, 25), (11, 25), (13, 24)); h.tile('cv_tools', (13, 22)); h.tile('wr_bones0', (8, 25), (9, 30)); h.tile('wr_bones1', (7, 26), (12, 28)); h.tile('cv_race0', (9, 26), (11, 28)); h.tile('cv_race1', (10, 29), (8, 27)); cr('grey', ('c', 6, 25), ('e', 12, 19), ('c', 9, 18))
# ---- the squeeze
h.tile('E_rock0', (8, 33)); h.tile('E_rock1', (13, 33), (9, 36)); h.tile('E_rubble0', (10, 34), (11, 31))
# ---- the pump on its shelf, with the lamp out
P(('cv_pump', 12, 10), ('cv_lamp_off', 9, 10), ('pf_logbench', 8, 7), ('hb_barrel', 16, 7), ('E_stal', 17, 9)); h.tile('lm_gearbox', (14, 11)); h.tile('E_rubble0', (10, 9)); h.tile('E_rock1', (16, 10)); cr('grey', ('e', 11, 6), ('c', 12, 6))
# ---- the dry bed.  It makes a good level road, so they'd started to lay a track up it; that's as far as they'd got
RV, RH = 'cv_rail_v', 'cv_rail_h'
h.tile(RV, *[(18, y) for y in (50, 49, 48, 47, 46, 45, 44, 40, 39, 38, 37)]); h.tile(RV, *[(17, y) for y in (33, 32, 31, 30)]); h.tile('cv_cart', (17, 29)); h.tile(RV, (16, 26)); h.tile(RH, (16, 24)); h.tile('cv_tools', (15, 26))
h.tile('L_rock0', (15, 22), (24, 16), (17, 19), (19, 32)); h.tile('L_rock1', (17, 23), (26, 17), (19, 47), (17, 38)); h.tile('L_rubble0', (15, 29), (22, 16), (17, 49)); h.tile('L_rubble1', (16, 20), (18, 17), (19, 45))
cr('grey', ('t', 19, 16), ('e', 20, 16), ('c', 23, 17), ('e', 15, 24), ('c', 16, 32), ('t', 27, 16)); P(('L_stal', 21, 15), ('L_stal', 25, 15))
# ---- the plug, still hot on the one side
cr('orange', ('t', 31, 17), ('e', 30, 16), ('c', 29, 17), ('c', 30, 18)); h.tile(CHIP, (28, 17), (31, 18))
# ---- the rock in the middle: the first valve
P(('fw_brazier', 29, 22), ('cv_lamp_on', 22, 24), ('hb_boxes', 28, 26)); h.tile('cv_lever_l', (25, 24)); h.tile('lm_gearbox', (24, 24)); h.tile('hb_rope', (23, 23)); h.tile('E_rock1', (28, 21))
# ---- the hall under the way up
P(('cv_lamp_on', 25, 7), ('cv_lamp_on', 29, 7), ('E_stal', 23, 9), ('wr_ban_ash', 24, 10)); h.tile('E_rock0', (30, 12), (24, 8)); cr('red', ('c', 31, 12)); h.tile('E_rubble0', (25, 11), (28, 10))
# ---- the gallery
P(('E_stal', 42, 5), ('E_stal', 43, 6), ('E_stal', 51, 9), ('x_boulder_rust', 42, 11)); cr('orange', ('t', 45, 6), ('e', 46, 6), ('c', 44, 7), ('e', 49, 9)); cr('red', ('c', 47, 7), ('e', 41, 10)); h.tile('E_rock0', (50, 11), (44, 12)); h.tile('E_rubble0', (46, 10), (44, 9))
# ---- the second valve
P(('cv_lamp_on', 41, 21), ('hb_barrel2', 40, 24)); h.tile('cv_lever_l', (43, 24)); h.tile('lm_gearbox', (44, 24)); h.tile('hb_rope', (40, 27)); h.tile('E_rock1', (44, 21)); cr('orange', ('c', 44, 27))
# ---- Magda's, and her socks
P(('wr_tent_w', 45, 41), ('hb_washline', 39, 43), ('pf_logbench', 42, 45)); h.tile('wr_firering', (44, 44)); h.tile('wr_sacks', (48, 44), (48, 43)); h.tile('E_rock0', (39, 45), (44, 39)); cr('red', ('e', 48, 42), ('c', 39, 46))
# ---- the landing, and the long walk
P(('cv_lamp_on', 46, 33), ('cv_lamp_on', 38, 32), ('E_stal', 51, 36)); h.tile('E_rock0', (50, 37), (44, 34)); h.tile('E_rock1', (42, 36), (46, 36)); h.tile('E_rubble0', (43, 36), (41, 34)); cr('orange', ('e', 45, 32), ('c', 51, 35))
P(('cv_lamp_on', 21, 32), ('cv_lamp_on', 33, 32), ('E_stal', 20, 36)); h.tile('E_rock0', (32, 36), (21, 37)); h.tile('E_rock1', (29, 33), (25, 37)); h.tile('E_rubble0', (27, 35), (31, 34), (23, 36))
for q in ((24, 5), (10, 5), (48, 5), (27, 31), (42, 40)):
    if h.ht[q[1], q[0]] > h.ht[min(H - 1, q[1] + 1), q[0]]: h.tile('cv_walllamp', q)
# ---- who lives here.  The first six are moving house
h.life('SLUGMA', 23, 33, 'walks', [(23, 33), (26, 33), (28, 34), (31, 34), (28, 34), (26, 33)], face='right', why="moving from the west arm to the east one, now the west one's gone cold.  It keeps going back for the one behind")
h.life('SLUGMA', 24, 35, 'walks', [(24, 35), (27, 35), (30, 35), (27, 35)], face='right', why="the same, with less far to go")
h.life('SLUGMA', 22, 36, face='left', why="the littlest.  It's come over the bridge and stopped, and it's looking back at the bed: it was born there")
h.life('MAGCARGO', 36, 31, 'flies', [(36, 31), (36, 32), (37, 33), (36, 32)], face='left', why="went over first, and is in, and is saying it's lovely")
h.life('MAGCARGO', 35, 24, 'flies', [(35, 24), (35, 21), (35, 19), (35, 22)], face='up', why="was here already.  Isn't pleased")
h.life('LARVESTA', 29, 16, 'sleeps', face='left', why="sits on the plug with its back to the cold side, where the last of the west's heat comes through.  It isn't going anywhere till it's something else")
h.life('DURANT', 17, 32, 'walks', [(17, 32), (17, 33)], face='up', why="eating the track, a sleeper at a time.  Nobody's told the smiths")
h.life('DURANT', 16, 28, face='right', why="on the cart, deciding where to start")
h.life('DURANT', 18, 38, 'walks', [(18, 38), (18, 39)], face='down', why="eating it from the other end")
h.life('GOLBAT', 24, 17, 'sleeps', face='down', why="under the overhang at the back, where it never used to be able to hang for the heat")
h.life('ROLYCOLY', 11, 21, face='right', why="living on what fell out of the cart.  It's too small for the Druddigon to have noticed")
h.life('LAIRON', 9, 42, face='left', why="waits for Ragnar to finish with one, and has the chips")
h.life('LITWICK', 8, 11, face='down', why="the lamp up here went out, so it's stood under it, being the lamp.  Nobody's been up to see")
h.life('COALOSSAL', 22, 47, face='right', why="the smiths' forge.  They haven't got another one: it stands by the door and they hold things against it")
h.life('MAGBY', 24, 43, 'grazes', face='left', why="keeps the hearth in.  It's only small, but it's never been out on its watch")
h.life('LITLEO', 30, 47, 'sleeps', face='left', why="in the ash that's blown in at the door, as near the fire as you can lie and still see out")
h.life('NUMEL', 45, 45, 'sleeps', face='left', why="Magda's.  It carries the tent.  It thinks they live here now")
h.life('CHARCADET', 42, 27, face='down', why="on guard at the head of the steps with a bit of rail.  It salutes everybody, and nobody's ever told it who it's guarding them from")
h.life('HEATMOR', 44, 10, face='up', why="nose in behind the big crystal, where there's something it can hear and can't reach")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
