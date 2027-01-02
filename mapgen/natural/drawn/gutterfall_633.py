"""The Gutterfall (633).
1. What you'd tell a friend: it's one hole in the ground with a river going down it, and there are people living halfway down.  You can drink it at the top.
2. The big thing: the shaft.  The rim never comes down: it stays up on both sides while the floor drops away in the middle, so that at the bottom there are ten lines of rock on your left and ten on your
   right.  The river comes in clean from the Lea; Zenith's canal comes in beside it, ruler-straight, between two rows of paving, and they go over the edge together.
3. Who lives here: one family all the way down.  The Tympole hatch in the clean river, Palpitoad sits in the blue pool, Seismitoad lies in the sump and has never felt better.  Beside them the ones that
   can't: a Swanna who keeps her young above the footbridge, a Goldeen in the stripe that's still clear.
4. The small places: the Bibarel's dam across Zenith's canal; the two houses on the shelf, whose roofs went green first; the scrap somebody sorts under the net; the lanterns behind the falls; the lift.
5. What the town is built of (Marl): the two houses by the stairs are boards, because nobody down there had anything else.  Further in they're stone with a copper roof, paid for by the first good year of
   Zenith's canal, and you can tell how long a house has stood in the spray by its colour: brown, and then, on the ledge and over the pool, green.
Heights: 10 the rim, 6 ladder-town, 3 the sluices, 0 the sump."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *

# ------------------------------------------------ how deep it is: A is the rim (10)
z = Canvas(74, 96, 'A'); Z = z.area
Z('6', (14, 24), (17, 22), (26, 22), (28, 23), (37, 23), (39, 21), (51, 21), (57, 24), (62, 28), (63, 38), (66, 46), (68, 60), (70, 74), (70, 97), (67, 97), (66, 76), (62, 62), (59, 48), (55, 45), (46, 45), (24, 45), (14, 50), (13, 62), (9, 66), (8, 50), (10, 38), (12, 30))
Z('8', (24, 20), (37, 20), (36, 27), (34, 28), (26, 28), (24, 26))                                                                 # a shelf halfway up the wall, with two houses on it
Z('3', (18, 50), (26, 47), (44, 47), (58, 47), (62, 52), (62, 62), (58, 67), (44, 67), (30, 67), (17, 67), (14, 70), (9, 74), (6, 82), (6, 97), (3, 97), (3, 80), (6, 72), (12, 65), (15, 56))
Z('0', (13, 74), (16, 70), (30, 70), (44, 70), (55, 71), (61, 76), (62, 85), (62, 97), (10, 97), (10, 86), (10, 78))
# ------------------------------------------------ what lies on it
d = Canvas(74, 96, '#'); A = d.area; R = d.run
d.g[z.g == '6'] = '&'; d.g[z.g == '3'] = '@'; d.g[z.g == '0'] = '$'
# the rim, under oaks: the road comes through the wood, and across the river there's a glade
A('.', (33, -1), (43, -1), (43, 14), (28, 14), (17, 14), (16, 9), (21, 7), (29, 7), (32, 3)); A('.', (50, 2), (56, 3), (62, 6), (63, 12), (57, 13), (50, 8)); A('.', (17, 13), (25, 13), (25, 18), (17, 18))
# ladder-town, and its shelf
A('.', (24, 20), (37, 20), (36, 28), (24, 28)); A('.', (16, 23), (26, 22), (28, 23), (37, 23), (39, 21), (51, 21), (57, 25), (61, 30), (61, 40), (56, 45), (46, 45), (40, 43), (27, 44), (22, 42), (15, 40), (13, 32))
# the sluices: the pines come out into them wherever nobody has cut them down
A('.', (22, 51), (28, 47), (44, 47), (58, 47), (61, 52), (60, 62), (44, 62), (44, 58), (30, 58), (32, 67), (17, 67), (18, 63), (22, 60)); A('.', (43, 60), (60, 60), (60, 64), (43, 64))
# the sump
A('.', (14, 75), (17, 70), (23, 70), (24, 78), (20, 86), (15, 87), (10, 84), (10, 75)); A('.', (30, 86), (33, 81), (47, 80), (52, 85), (50, 92), (46, 97), (31, 97), (27, 92)); A('.', (54, 76), (59, 75), (61, 79), (60, 84), (56, 85), (55, 81))
# ---- the water.  From the Lea, over the edge, and round the town
R('~', 7, (46, -4), (46, 21)); A('~', (-1, 14), (43, 14), (43, 17), (-1, 17)); A('~', (40, 15), (50, 15), (50, 22), (40, 22))
A('~', (39, 22), (50, 22), (53, 25), (54, 31), (51, 36), (47, 40), (43, 42), (43, 46), (37, 46), (37, 43), (32, 41), (31, 37), (33, 33), (33, 30), (38, 27))
# through the sluices; and what the foundry adds, out of the east wall
A('~', (37, 45), (43, 45), (43, 50), (42, 56), (43, 62), (40, 64), (38, 67), (32, 67), (32, 65), (30, 61), (31, 53), (35, 49)); A('~', (40, 64), (59, 64), (59, 67), (40, 67)); R('~', 6, (35, 63), (35, 71))
# the sump: it lies there
A('%', (25, 70), (45, 70), (50, 72), (53, 76), (57, 80), (55, 84), (59, 88), (57, 97), (50, 97), (52, 91), (50, 87), (51, 83), (48, 81), (38, 80), (33, 81), (31, 85), (27, 88), (29, 93), (26, 97), (17, 97), (15, 90), (19, 86), (24, 81), (23, 76))
d.g[13, 0:43] = '.'; d.g[17, 0:40] = '.'
# ---- ways
R('_', 5, (37, -3), (37, 6)); R('_', 4, (37, 5), (33, 9), (24, 11), (21, 11), (21, 12), off='~'); R('_', 3, (39, 6), (56, 6), (59, 9), off='~')
R('_', 4, (21, 22), (21, 30), (25, 34), (30, 34), off='~'); R('_', 3, (52, 34), (57, 35), (57, 41), (53, 43), off='~'); R('_', 2, (21, 32), (16, 32), off='~'); R('_', 2, (24, 35), (24, 43), (30, 42), off='~')
G = lambda k, *p: A(k, *p, on='.')
G('l', (50, 7), (54, 8), (57, 13), (50, 9)); G('l', (24, 7), (32, 4), (32, 7), (28, 9)); G('"', (14, 33), (19, 33), (18, 39), (14, 38)); G('"', (58, 32), (61, 31), (61, 40), (59, 42)); G('w', (43, 58), (47, 59), (54, 61), (53, 63), (43, 63))
G('w', (24, 50), (29, 47), (31, 50), (26, 54), (22, 55)); G('w', (11, 78), (15, 79), (17, 83), (16, 88), (11, 84)); G('w', (55, 76), (59, 75), (60, 77), (57, 78)); G('w', (30, 90), (33, 92), (34, 97), (30, 97))
COVER = d.text()
# ------------------------------------------------ what's in the water
q = {k: Canvas(74, 96, '.') for k in 'bry'}; Q = lambda k, *p: q[k].area(k, *p)                                                        # one sheet to a colour: where two lie over each other they mix
Q('b', (-1, 13), (42, 13), (43, 22), (42, 27), (47, 33), (46, 39), (44, 43), (44, 63), (41, 64), (41, 69), (30, 69), (30, 45), (28, 40), (28, 24), (38, 21), (40, 17), (-1, 17)); Q('r', (62, 63), (62, 69), (34, 69), (35, 64), (38, 61), (42, 60), (44, 63))
Q('b', (31, 69), (36, 69), (36, 74), (31, 79), (28, 84), (24, 89), (24, 97), (20, 97), (20, 89), (25, 83), (28, 75)); Q('r', (34, 69), (39, 69), (44, 74), (51, 77), (54, 82), (56, 89), (55, 97), (53, 97), (53, 88), (51, 81), (44, 77), (36, 75))
Q('y', (34, 81), (36, 79), (40, 77), (43, 79), (46, 78), (50, 80), (50, 83), (34, 83)); Q('y', (15, 88), (19, 87), (21, 92), (21, 97), (15, 97)); Q('y', (24, 91), (30, 90), (30, 97), (25, 97))
KEY = dict(l='tg_lime', w='tg_ash')
h = Sketch(74, 96, 60, rock('moss'), "0-95| 0", COVER, KEY, wood=['tr_oak', 'nt_lime', 'tr_oak2'], wood2={'&': ['nt_olive', 'tr_oak2', 'nt_olive'], '@': ['nt_pine_a', 'nt_olive', 'nt_pine_a'], '$': ['x_dead_char', 'x_pine_char', 'x_dead_ash']}, water=('auto', 'Still water', 'rejuvenation'), pond=('auto', 'Cave Pool', 'pf'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='moss')
for k, v in {'A': 10, '8': 8, '6': 6, '3': 3, '0': 0}.items(): h.ht[z.g == k] = v
h.settle(); h.ridges = True
flat = np.isin(h.ht, (0, 3, 6, 10)); h.wild &= flat; h.others = [(m & flat, v) for m, v in h.others]
q['b'].g[66:68, 37:42] = q['b'].g[62:66, 41:44] = '.'          # a bank tile takes one colour: these take the red
h.green[70:] = True; h.dyes = {k: q[k].g == k for k in 'bry'}
h.keep(633, (47, 51, 55, 59))
# ---- steps and bridges
h.flight(19, 18, 4, 4, 'moss'); h.flight(51, 44, 4, 3, 'moss'); h.flight(18, 67, 4, 3, 'moss')
h.planks(19, 13, 22, 17, 'pier'); h.planks(42, 5, 50, 7, 'pier'); h.planks(29, 33, 53, 35, 'pier'); h.planks(29, 56, 43, 58, 'pier'); h.planks(35, 26, 42, 32, 'pier'); h.planks(18, 82, 32, 84, 'pier'); h.planks(49, 83, 57, 84, 'pier'); h.planks(36, 90, 44, 94, 'pier')
# ---- the ground dies on the way down: grass, then earth, then cinders; and what grows on it with it
GRASS = {t for r_ in K.SH_GRASS for t in r_}
def under(L):
    Sketch.under(h, L); g = {K.P1('wf_g%02d' % i): K.P1('wf_e%02d' % i) for i in range(47)}
    for y, x in np.argwhere((h.ht > 3) & (h.ht < 9)): L[0, y, x] = K.P1('gr_worn%d%d' % (y % 2, x % 2)) if int(L[0, y, x]) in GRASS else L[0, y, x]
    for y, x in np.argwhere(h.ht <= 3):
        t = int(L[0, y, x]); L[0, y, x] = K.P1('%s_f%d' % ('E' if h.ht[y, x] else 'L', (x * 3 + y * 5) % 4)) if t in GRASS else g.get(t, t)
def brush(L, ts):
    w, hedge = h.wild, h.hedge
    for m, k in ((h.ht > 3, None), ((h.ht <= 3) & (h.ht > 0), 'dry'), (h.ht == 0, 'char')): h.wild = w & m; h.hedge = [K.P1(t) if isinstance(t, str) else t for t in themes.TINT['hedge_' + k]] if k else hedge; Sketch.brush(h, L, ts)
    h.wild, h.hedge = w, hedge
h.under, h.brush = under, brush
P = h.put
P('pf_signpost', 41, 3); P('pf_signpost', 36, 86); P('pf_shrine', 43, 49)
# ---- the canal: Zenith paves its edges and shuts them
for y in (13, 17): h.raws += [(0, x, y, K.P1('lm_pave0' if x % 5 else 'lm_pave2')) for x in range(0, 43 if y == 13 else 40) if not 19 <= x <= 22]; P('pf_barricade', 3, y)
# ---- the dam: every morning Zenith takes it out, and every night it's there again
for x, y in ((28, 14), (29, 15), (28, 16), (30, 14), (31, 16)): P('nt_log', x, y)
P('nt_log', 25, 9); P('nt_log', 32, 12)
# ---- ladder-town.  The roofs are copper, and the nearer the falls the longer they've been wet: brown, turning, green
h.house('gl_shed', 15, 30); P('gl_flat1', 18, 35); h.house('dp79', 27, 24); h.house('dp30', 33, 24); h.house('dp29', 38, 30); h.house('dp79', 57, 29)
h.raws += [(2, 30, y, K.P1('cv_ladder_q')) for y in (26, 27)]             # (there was one at 34, 44 to 46 too: it went straight past the Bog Steps)
P('hb_washline', 25, 28); h.tile('dl_post', (45, 42), (49, 42)); h.tile('dl_cloth_b0', (46, 42), (48, 42)); h.tile('dl_cloth_b1', (47, 42)); P('hb_barrel2', 25, 40); P('hb_barrels', 60, 29); P('hb_barrel2', 19, 29); P('fw_brazier', 20, 33); P('fw_brazier', 24, 32); P('hb_boat1', 43, 30); P('hb_keg', 36, 31); P('hb_barrel2', 36, 28); P('hb_boat3', 33, 37)
# ---- the sluices
for x in (31, 34, 37, 40): h.tile('cv_sluice_hi', (x, 56))
h.raws += [(2, x, 59, K.P1('cv_race%d' % (x % 2))) for x in (31, 32, 34, 35, 37, 38, 40, 41)]
P('eb_wheel0', 34, 47)
# ---- the sluice wall: the room is the only way through it.  The keeper's shed stands against it on the cliff side, and there's a fence from it to the river (Claude, 2026-12-30: you could walk round the puzzle on both sides)
P('gl_shed', 56, 50)
for x in (41, 42, 43, 44, 45, 46): P('wr_pal_h', x, 55)
for x in (60, 61, 62): P('wr_pal_h', x, 54)
P('eb_intake', 57, 61); h.raws += [(2, 59, y, K.P1('cv_pit0')) for y in (64, 65, 66)]
P('pf_p_net', 27, 60); h.tile('lm_junk0', (23, 63), (24, 63)); h.tile('lm_junk2', (24, 65), (25, 65)); h.tile('lm_junk3', (28, 63), (29, 63)); P('cv_cart', 21, 63)
# ---- the lift
P('hb_crane', 45, 87); P('hb_wheelhouse', 32, 88); P('hb_crates4', 32, 94); P('hb_boxes', 45, 93); P('pf_lantern', 37, 88); h.raws += [(z_, x, 95, K.P1('cv_pit0') if z_ == 0 else 0) for x in range(36, 45) for z_ in (0, 1, 2)]
P('cv_pump', 39, 83); P('cv_pump', 41, 83); P('hb_boat4', 53, 92)
for n, x, y in (('x_dead_char', 29, 73), ('x_dead_char', 43, 75), ('x_dead_ash', 25, 78), ('x_dead_char', 21, 90), ('x_dead_ash', 53, 87), ('x_pine_char', 47, 72), ('x_dead_char', 19, 94), ('x_dead_char', 13, 73), ('x_pine_char', 58, 83)): h.tree(n, x, y)
for x, y in ((24, 4), (57, 11), (16, 40)): P('x_boulder_moss', x, y)
for n, x, y in (('nt_log', 22, 56), ('nt_log', 21, 57), ('nt_log', 23, 57), ('hb_boat2', 20, 78), ('cv_drift', 21, 74), ('hb_barrel', 22, 75), ('hb_barrel2', 17, 72)): P(n, x, y)
# ------------------------------------------------ who lives here
L = h.life
L('SWANNA', 44, 3, 'swims', [(47, 2), (47, 4), (44, 4)], why="keeps her young above the footbridge.  They have been told once")
L('DUCKLETT', 45, 2, 'swims', [(48, 1), (48, 3), (45, 3)], why='does as his mother does')
L('DUCKLETT', 46, 11, 'swims', [(45, 13), (47, 11)], face='down', why="has gone past the bridge to see what the noise is")
L('TYMPOLE', 48, 9, 'swims', [(48, 12), (48, 8)], why='was hatched here, in clean water.  His mother is two floors down')
L('BIBAREL', 27, 13, 'stands', face='down', why='is damming the canal.  It gets taken out every morning')
L('BIDOOF', 30, 12, 'walks', [(33, 11), (30, 12)], why='brings logs')
L('BIDOOF', 34, 15, 'swims', [(36, 15), (33, 15)], face='left', why='holds the other end')
L('MACHOP', 36, 8, 'walks', [(33, 9), (28, 11), (23, 11)], why='carries clean water down to the town, two trips a day')
L('GOLDEEN', 50, 25, 'swims', [(51, 29), (49, 24)], why="keeps to the stripe that's still clear.  It was wider last year")
L('PALPITOAD', 34, 40, 'swims', [(38, 41), (42, 38), (38, 36)], why="has gone blue and doesn't mind")
L('PURRLOIN', 31, 23, 'stands', face='right', why='watches the Goldeen from the shelf and waits for the stripe to get narrower')
L('CHATOT', 27, 31, 'stands', face='right', why="says 'Down's a copper, up's a silver' to everybody who comes off the stairs")
L('LITWICK', 45, 53, 'stands', face='up', why="sits with the lanterns by the falls.  It's the only one of them that lights itself")
L('TINKATINK', 25, 61, 'stands', face='left', why='sorts what comes over the falls: copper, brass, and hers')
L('STUNFISK', 26, 55, 'sleeps', why='lies on the path like something somebody dropped')
L('SEISMITOAD', 37, 77, 'swims', [(41, 78), (34, 76)], why='sits in the middle of it up to the eyes and has never felt better')
L('MUK', 27, 86, 'swims', [(23, 88), (22, 93), (25, 86)], why='was a Grimer when they dug the canal')
L('GRIMER', 53, 80, 'swims', [(51, 77), (54, 82)], why="keeps to the red, which has more in it")
h.tile('lm_junk1', (20, 75)); h.tile('lm_junk3', (19, 79))
L('GRIMER', 16, 77, 'grazes', why='goes through what the river left on the bank')
L('KOFFING', 48, 77, 'flies', [(40, 74), (30, 79), (40, 81)], why='goes over the sump with its mouth open')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
