"""The Accord Palace, the Gallery of Plates (488).
What it is: eighteen stands, and nothing on any of them.  When they brought the Plates here they brought a cartload of home with each one, to stand it in: sand, lake ice, a square of marsh.  The Plates went.  The cartloads are still here, and somebody dusts them.
The big thing: the two rows of bays, nine little countries a side, every one with a window of its own.  The first bay has nothing in it at all, and never has had.
The other thing: the floor drops a step in the middle, and there's one gold stand down there by itself.  Everything in the room looks at it.
Who's here: a class of infants, being shown what isn't there; what came in with the marsh; what keeps the ice.
The small places: the two mirrors, with a stand between them and so a stand in each, for as far as you can see; the keeper's end, where the things they carry them out on are under sheets till the next Festival; bay one."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P1 = K.P1; T = lambda t: P1(t) if isinstance(t, str) else int(t)
d = Canvas(49, 23, 'x')
def room(x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = '.'
room(4, 6, 44, 19); room(1, 10, 3, 13); room(23, 20, 25, 22)
h = Sketch(49, 23, 59, rock('chalk'), "0-22| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='chalk', ground=T('lm_plaza0'))
IN = h.c == '.'
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, T(t) if t else 0))
def lay(x, y, *ts):
    for z in range(3): ink(z, ts[z] if z < len(ts) else 0, (x, y))
for y, x in np.argwhere(~IN):
    x, y = int(x), int(y); g = lambda a, b: 0 <= a < 49 and 0 <= b < 23 and bool(IN[b, a]); lay(x, y, 'Y_mP', 'Y_Nm' if g(x, y - 1) else 'Y_E' if g(x + 1, y) else 'Y_W' if g(x - 1, y) else 'Y_mP')
for x in range(4, 45):
    for j, r in enumerate(('lip', 'face', 'face', 'base')): lay(x, 2 + j, 'Y_mP', 'Y_%s%s' % (r, 'w' if x == 4 else 'e' if x == 44 else 'm'))
for x in (1, 2, 3):
    for j, r in enumerate(('lip', 'face', 'base')): lay(x, 7 + j, 'Y_mP', 'Y_%s%s' % (r, 'w' if x == 1 else 'm'))
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def floor(x0, y0, x1, y1, *ts):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): lay(x, y, *ts)
# ---- the step down.  Dark stone, a kerb round it, and a candle at each corner
WELL = {9: (13, 35), 10: (11, 37), 11: (10, 38), 12: (11, 37), 13: (13, 35)}; inw = lambda x, y: y in WELL and WELL[y][0] <= x <= WELL[y][1]
for y, (a, b) in WELL.items():
    for x in range(a, b + 1): lay(x, y, 'lm_kerbN' if not inw(x, y - 1) else 'lm_kerbS' if not inw(x, y + 1) else 'lm_kerbW' if x == a else 'lm_kerbE' if x == b else 'T_f%d' % ((x * 3 + y) % 4))
put(('lm_cradle_plate', 24, 10), ('mn_candelabra', 11, 8), ('mn_candelabra', 37, 8), ('mn_candelabra', 11, 12), ('mn_candelabra', 37, 12), ('lm_bench', 14, 15), ('lm_bench', 18, 15), ('lm_bench', 29, 15), ('lm_bench', 33, 15))
# ---- the stands, and a pillar between every two
NORTH = (6, 10, 14, 18, 24, 30, 34, 38, 42); SOUTH = (6, 10, 14, 18, 20, 29, 33, 37, 41)
put(*[('lm_cradle_cold', x, 6) for x in NORTH], *[('lm_cradle_cold', x, 16) for x in SOUTH], *[('lm_pillar', x, 5) for x in (4, 8, 12, 16, 20, 27, 32, 36, 40, 44)], *[('lm_pillar', x, 15) for x in (4, 8, 12, 16, 22, 26, 31, 35, 39, 43)])
put(*[('mn_window_bare', x, 3) for x in NORTH])
# ---- the north bays.  1 Normal: nothing.  That is the whole of it
floor(9, 6, 11, 7, 'H_f1'); put(('pf_p_silk', 9, 5), ('gw_cocoons', 11, 5))                                        # 2 Insect: Briarwick, off the looms
floor(13, 6, 15, 7, 'T_f0', 'dye_blue0'); put(('hb_post1', 13, 5), ('hb_buoy', 15, 6))                             # 3 Splash: Ebbmouth, a piece of the Ebb and something to tie up to
floor(17, 6, 19, 7, 28600); put(('lm_arclamp', 17, 4), ('lm_gearbox', 19, 6))                                      # 4 Zap: Lumen, and the first lamp it ever lit
floor(21, 6, 26, 7, 28400, 'dye_yellow0', 'dye_yellow1'); put(('wr_well', 21, 5), ('wr_ban_bone', 26, 4))          # 5 Earth: Duneholt, a well and the sand it was under
floor(28, 6, 31, 7, 'gd_floor_00'); put(('gd_pool2', 28, 5)); h.tile('cv_fung0', (31, 6))                          # 6 Toxic: Mirefen, a square of the marsh
floor(33, 6, 35, 7, 'lm_low0'); put(('cv_tools', 33, 6), ('lm_gearbox', 35, 6)); h.tile('wr_ember0', (35, 7))      # 7 Flame: Cindervault, the smith's corner
floor(37, 6, 39, 7, 28500); put(('mn_dummy', 37, 5), ('hb_rope', 39, 6))                                           # 8 Fist: Ironreach, from over the Pit
floor(41, 6, 43, 7, 5094); h.tile(5639, (41, 6), (43, 6), (43, 7))                                                 # 9 Meadow: Verdance.  It's the only one that needs watering
# ---- the south bays.  A stand is two squares of solid stone and its card is on the foot, so these nine are read from inside: you step round into the cartload, and (x, 18) is kept clear in every one
floor(5, 17, 7, 19, 'gd_ice_00'); put(('x_boulder_ice', 4, 18))                             # 10 Icicle: Lake Rime, cut out with a saw
floor(9, 17, 11, 19, 28400, 'dye_blue0'); put(('pf_sigpole', 9, 16)); h.tile('fw_gust0', (10, 18), (11, 19))       # 11 Sky: Skyreach, a signal mast and what it signals in
floor(13, 17, 15, 19, 28549); put(('mn_mirror', 13, 17), ('mn_mirror', 15, 17))                                    # 12 Mind: Lucent, two glasses facing
floor(17, 17, 19, 19, 'T_f2'); put(('cr_teal_t', 16, 18), ('cr_clear_t', 17, 18))         # 13 Stone: Cragholm, out of the deep seams
floor(20, 17, 21, 19, 'cv_mud0'); put(('gl_lamp', 21, 17), ('mn_grave_l', 21, 19), ('mn_grave_r', 22, 19))      # 14 Spooky: Gravenmoor, barrow earth and the lantern
floor(27, 17, 30, 19, 'lm_grate'); put(('lm_gen', 27, 18), ('lm_gearbox', 30, 19))                                 # 15 Iron: Cogsworth, off the foundry floor
floor(32, 17, 34, 19, 'T_f0', 'dye_red0', 'dye_blue0'); h.tile('pf_lstring0', (32, 18)); h.tile('pf_lstring1', (33, 18)); h.tile('pf_lstring2', (34, 18)); h.tile('cv_fung0', (32, 19))      # 16 Dread: Underveil, the Moon Market's lanterns
floor(36, 17, 38, 19, 5094, 'dye_blue1'); put(('mn_harp', 36, 17), ('nt_azalea2', 38, 18))                         # 17 Pixie: Gloaming, at dusk, and what the Hymn was played on
floor(40, 17, 42, 19, 'lm_low0'); put(('fw_brazier', 40, 17), ('x_boulder_basalt', 42, 18))                        # 18 Draco: Wyrmrest, the brazier
# ---- the keeper's end, and the way in from the Throne Room
put(('mn_sheet_table', 43, 9), ('mn_sheet_tall', 44, 13), ('mn_trunk_open', 44, 12), ('mn_armour', 4, 8), ('mn_armour', 4, 13))
# ---- who's here
L = h.life
L('WATCHOG', 6, 10, 'stands', face='left', why='counts everybody in from the Throne Room, and out again')
L('KLEFKI', 22, 10, 'flies', path=((20, 11), (22, 12)), face='right', why='has the key to a case with nothing in it, and checks')
L('ORANGURU', 29, 11, 'stands', face='left', why='has brought the infants to see the Plates.  There are no Plates.  It is explaining'); L('HAPPINY', 27, 11, 'stands', face='right', why='is listening'); L('AZURILL', 26, 12, 'stands', face='right', why='is listening'); L('BUDEW', 27, 10, 'stands', face='right', why='is looking at the grass in bay nine, right down the room')
L('VANILLITE', 6, 19, 'stands', face='up', why='is why the ice has not melted in three hundred years.  It is not the same Vanillite')
L('WOOPER', 29, 7, 'stands', face='down', why='came in with the marsh, by mistake, and has been fed ever since'); L('MEOWTH', 22, 7, 'sleeps', why='sleeps in the sand, which is warm, and is why there are paw marks in an exhibit')
if __name__ == '__main__': h.paint(); print(len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
