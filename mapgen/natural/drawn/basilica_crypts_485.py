"""The Basilica Crypts (485).

ONE SENTENCE   They've all been put as near to her as they could get.
THE BIG THING  The water.  It was here first.  They put a princess beside it, and then everybody else wanted to be beside the princess, so the church's stone comes down the stairs, and gets as far as her, and stops.
               Past her it's the cave it always was, and black water that keeps still, and fires on the far side of it with their lights lying in it.
               Her writing's on the far side of her tomb.  To read it you stand with your back to the water, and that's how half the Choir's been past every week and never seen there was anything there.
WHO            Things that don't mind waiting.  Most of them have picked somebody to wait with.
SMALL PLACES   1. where Valen isn't: a stone under a dust sheet, and the samples still out on the floor, because the Council never could agree on it   2. eighteen candles for eighteen Wardens   3. the archive, and
               the box that's been opened next to the box that hasn't   4. the Keeper's bit of shore, with a bench   5. the taper"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# , paving that's looked after   . paving that isn't   : the cave's own floor   ~ water   ^ marble steps   # rock
ROWS = '''
#####################################
#####################################
#####################################
#####################################
#####################################
#############,,,,^^^,,,,#############
############,,,,,^^^,,,,,############
############,,,,,,,,,,,,,############
#############,,,,,,,,,,,#############
################^^^^^################
################^^^^^################
################^^^^^################
##########,,,,,,,,,,,,,,,,,##########
##########,,,,,,,,,,,,,,,,,##########
##########,,,,,,,,,,,,,,,,,##########
###,,,,,##,,,,,,,,,,,,,,,,,#,,,,,,,##
##,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,##
##,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,##
##,,,,,,,######,,,,,,,,,,,,,,,,,,,,##
##,,,,,,,######,,,,,,,,,,,,#,,,,,,,##
##,,,,,,,######,,,,,,,,,,,,#,,,,,,,##
###,,,,,##,,,,,,,,,,,,,,,,,#,,,,,,,##
##########,,,,,,,,,,,,,,,,.##########
##########.,,,,,,,,,,,,,,..##########
##########..,,,,,,,,,,,,..:##########
##########:..,,,,,,,,,,,.::##########
####:::::::::.,,,,,,,,,.:::~~~~~~~###
###:::::::::::.,,,,,,,.::~~~~~~~~~~##
###:::::::~~~:.,,,,,,,.:~~~~~~~~~~~##
###::::::~~~~::..,,,..::~~~~~~~~~~~##
###:::::~~~~~~::.....::~~~~~~~~~~::##
###:::::~~~~~~~:::.:::~~~~~~~~~~:::##
####:::~~~~~~~~~::::::~~~~~~~~~~:::##
####::~~~~~~~~~~~::::~~~~~~~~~~~~::##
#####:~~~~~~~~~~~:::~~~~~~~~~~~~~~~##
######~~~~~~~~~~:::~~~~~~~~~~~~~~~~##
######~~~~~~~~~::::~~~~~~~~~~~~~~~~~#
#####~~~~~~~~~~::::~~~~~~~~~~~~~~~~~#
####~~~~~~~~~~~:::::~~~~~~~~~~~~~~~~#
####~~~~~~~~::::::::::~~~~~~~~~~~~~~#
####~~~~~~:::::::::::::~~~~~~~~~~~~##
####~~~~~~::::::::::::::~~~~~~~~~~~##
#####~~~~~::::::::::::::::~~~~~~~~###
#####~~~~~::::::::::::::::~~~~~~~####
######~~~~~:::::::::::::::~~~~~~#####
#######~~~~::::::::::::::~~~~~~######
#########~~~~:::::::::::~~~~~~~######
##########~~~~~~::::~~~~~~~~~~#######
############~~~~~~~~~~~~~~~~#########
###############~~~~~~~~##############
#####################################
#####################################'''.split('\n')[1:]
G = [list(r) for r in ROWS]; assert len(G) == 52 and all(len(r) == 37 for r in G), [(i, len(r)) for i, r in enumerate(G) if len(r) != 37]
d = Canvas(37, 52, '.'); d.g[np.array(G) == '~'] = '~'; COVER = d.text(); PALE = themes.TINT['street_pale'][0]
h = Sketch(37, 52, 59, rock('slate'), "0-51| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), steps='slate', ground=PALE)
at = lambda x, y: G[y][x] if 0 <= x < 37 and 0 <= y < 52 else '#'
def ink(z, t, *cells):
    for x, y in cells: h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else int(t)))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- the rock, and what's been built up against it: the church's stone as far as the end of the hall, and after that nothing
for y in range(52):
    for x in range(37):
        if at(x, y) != '#': continue
        up, dn, lf, rt = (at(x + a, y + b) != '#' for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0))); k = next((j for j in (1, 2, 3) if at(x, y + j) != '#'), 0); kit = 'lmw' if y < 23 else 'L'
        ink(0, 'Y_mP' if y < 23 else 'L_m2a', (x, y)); ink(2, 0, (x, y))
        if k and all(at(x, y + j) == '#' for j in range(k)):
            same = lambda a: all(at(a, y + j) == '#' for j in range(k)) and at(a, y + k) != '#'
            ink(1, '%s_%s%s' % (kit, ('base', 'face', 'lip')[k - 1], 'm' if same(x - 1) and same(x + 1) else 'w' if not same(x - 1) else 'e'), (x, y))
        else: trim = 'Y' if y < 23 else 'L'; ink(1, trim + '_Nm' if up else trim + '_E' if rt else trim + '_W' if lf else 'Y_mP' if y < 23 else 'L_m2b', (x, y))
# ---- the floors
for y in range(52):
    for x in range(37):
        if at(x, y) == ':' or at(x, y) == '~' != h.c[y, x]: ink(0, 'L_f%d' % ((x * 3 + y * 5) % 4), (x, y))
        if at(x, y) == '^': ink(0, 'lm_stair_' + ('l' if at(x - 1, y) != '^' else 'r' if at(x + 1, y) != '^' else 'm'), (x, y))
        if at(x, y) == '.': ink(0, 'T_f%d' % ((x + y) % 4), (x, y))
for x in (17, 18, 19): ink(0, 'Y_mP', (x, 2), (x, 3), (x, 4)); ink(1, 'Y_mP', (x, 3)); ink(1, 'lm_stair_' + 'lmr'[x - 17], (x, 4))
# the carpet.  It stops where she is
for y in range(12, 26):
    for x in (17, 18, 19): ink(1, 'mn_rugB_' + ({12: 'n', 25: 's'}.get(y, '') + {17: 'w', 19: 'e'}.get(x, '') or 'c'), (x, y))
# ---- a tomb: a slab you could lie down on, and a front to it
def tomb(x0, x1, y, front='lmw_base'):
    for x in range(x0, x1 + 1):
        e = 'w' if x == x0 else 'e' if x == x1 else 'm'; t = e.replace('m', '')
        ink(1, 'mn_dt_n' + t, (x, y - 2)); ink(1, 'mn_dt_' + (t or 'c'), (x, y - 1)); ink(1, front + e, (x, y)); ink(2, 0, (x, y - 2), (x, y - 1), (x, y))
# Aldric, who said soon: himself, and a clock that's stopped
tomb(11, 13, 14); P(('mn_bust', 12, 11), ('mn_clock', 10, 12))
# the two after him got the floor, either side of the carpet, and everybody walks on them
for x in (15, 21): ink(0, 'T_f0', (x, 12)); ink(0, 'T_f2', (x, 13))
# Seraphina, who stopped the singing
tomb(22, 24, 14); P(('mn_harp', 25, 12)); h.tile('mn_web_r', (26, 12))
# Corrigan's only got a wall
P(('mn_case_l', 11, 20), ('mn_case_m', 12, 20), ('mn_case_r', 13, 20))
# where Valen isn't
P(('mn_sheet_table', 23, 19)); h.tile('mn_dt_c', (22, 21)); h.tile('T_f1', (23, 21)); h.tile('S_f0', (24, 21)); h.tile('F_f0', (25, 21)); P(('mn_trunk', 26, 20))
# Maren
tomb(15, 20, 28, 'Y_face'); P(('mn_statue', 15, 25), ('mn_statue', 20, 25), ('mn_candelabra', 13, 24), ('mn_candelabra', 22, 24), ('mn_orchid', 14, 29), ('mn_orchid', 21, 29)); h.tile('mn_petals', (15, 30), (19, 30), (17, 31))
# ---- eighteen Wardens
# (three candles to a stand, and six stands)
P(('lm_statue', 4, 13), *[('mn_candelabra', x, y) for x, y in ((3, 14), (6, 14), (7, 14), (2, 17), (2, 19), (4, 20))])
# ---- the archive
P(('mn_books2', 29, 14), ('mn_books2', 32, 14), ('mn_trunk_open', 31, 18), ('mn_console', 33, 20), ('mn_candelabra', 28, 20))
# ---- candles for the Wardens, at the foot of the stairs
h.put('mn_sideboard2', 21, 5); h.tile('mn_dt_cand', (21, 5))
# ---- the Keeper's shore
P(('pf_logbench', 5, 27), ('cv_lamp_on', 4, 26))
# ---- the far side
for y, x0, x1 in ((40, 16, 20), (41, 15, 21), (42, 15, 21), (43, 15, 21), (44, 16, 20)):                          # somebody paved a bit of it once, round, and gave up on the rest
    for x in range(x0, x1 + 1): ink(0, 'T_f%d' % ((x * 3 + y) % 4), (x, y))
h.tile('wr_ember0', (16, 41), (20, 43)); h.tile('wr_ember1', (20, 41), (16, 43)); h.tile('wr_ember2', (18, 40), (17, 44))
P(('fw_brazier', 11, 39), ('fw_brazier', 22, 40), ('fw_brazier', 12, 44), ('fw_brazier', 24, 42), ('fw_brazier', 21, 45))
def glow(x, y): h.raws.extend((2, x + i, y + j, K.STAMPS['pf_glow']['layers'][2][j][i]) for i in (0, 1) for j in (0, 1))
for x, y in ((8, 41), (24, 40), (9, 45), (27, 43), (22, 47)): glow(x, y)                                           # the fires, lying in the water
ink(1, K.STAMPS['mn_bust']['layers'][1][1][0] or K.STAMPS['mn_bust']['layers'][2][1][0], (18, 45)); ink(2, 'mn_dt_cand', (18, 44))
# what's in the water: two pillars that were going to hold up some more church
P(('nr_col', 25, 29), ('nr_col', 28, 28), ('nr_colfall', 26, 32), ('L_stal', 7, 36), ('L_stal', 32, 41), ('L_stal', 30, 44), ('L_stal', 4, 31), ('L_stal', 12, 26), ('cr_clear_t', 34, 30), ('cr_clear_c', 33, 33), ('cr_clear_e', 32, 30)); h.tile('L_rock0', (15, 33), (13, 46), (26, 26), (6, 32)); h.tile('L_rubble0', (17, 35), (14, 31), (11, 26), (22, 45)); h.tile('L_rubble1', (18, 34), (16, 38), (24, 26), (13, 42))
# ---- who's here
L = h.life
L('NOIBAT', 14, 7, 'stands', face='up', why="can hear the Choir through the ceiling")
L('KLEFKI', 15, 16, 'stands', face='right', why="is the Keeper's keys")
L('SNOM', 14, 21, 'sleeps', face='left', why="under the stone of the one who wrote about winter")
L('COFAGRIGUS', 11, 23, 'stands', face='right', why="has got in line. There's one more tomb in here than there are Sovereigns, and nobody's counted")
L('MISDREAVUS', 26, 15, 'stands', face='up', why="knows the third verse, and does it at night over the one who banned it")
L('MIMIKYU', 25, 18, 'stands', face='left', why="saw a sheet with something under it, and thought it had found another one")
L('HOUNDSTONE', 23, 23, 'sleeps', face='right', why="guards a grave. Nobody's had the heart to tell it there's no one in this one")
L('GOLETT', 8, 19, 'stands', face='left', why="was told to stand by the Wardens until they came back")
L('YAMASK', 5, 18, 'stands', face='up', why="has a face with it, and is trying to work out if it was one of these")
L('SPINARAK', 30, 16, 'stands', face='up', why="has been across the front of the books since the last time anybody wanted one")
L('GIMMIGHOUL', 33, 18, 'stands', face='down', why="is the other box. It saw what they did to the first one")
L('SABLEYE', 29, 21, 'stands', face='right', why="can tell there's a stone in there, and can't get the lid off")
L('NOSEPASS', 24, 27, 'stands', face='up', why="points north. It's the only thing down here with its back to her on purpose")
L('QUAGSIRE', 7, 30, 'stands', face='right', why="is waiting for a ripple")
L('SURSKIT', 11, 34, 'swims', [(9, 36)], face='right', why="gets right across and doesn't make one")
L('RELICANTH', 28, 37, 'swims', [(25, 35), (31, 39)], face='left', why="was here before the spring had anybody's name on it")
L('CHINCHOU', 13, 38, 'swims', [(12, 37)], face='right', why="the two lights under the causeway; this is the one on the left"); L('CHINCHOU', 21, 35, 'swims', [(22, 36)], face='left', why="and this is the one on the right")
L('CARBINK', 33, 32, 'stands', face='left', why="in with the clear ones, and passing for one")
L('WOOBAT', 24, 32, 'flies', [(27, 35), (22, 38)], face='down', why="the only thing that ever goes over")
L('VENOMOTH', 19, 44, 'flies', [(17, 44), (18, 43)], face='left', why="round the taper. The taper's always a new one, and it has never seen who does it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
