"""Temple-Arena of the Blessing: the Processional Plaza (495).
What it is: a parade ground on the one day in ten years there's a parade.  It isn't a square, it's a bowl: grass banks with white risers curve down round it on both sides, so whoever gets here late can still
see over whoever got here early.
The big thing: the horseshoe, and the red carpet coming up the middle of it from the south gate, up the steps to the Arena's door.
Who's here: under eleven of the eighteen banners there's a Pokemon of that banner's type, sitting there as if it had been asked to.  Nobody asked them.  The others have somewhere to be: Fire is
two Rapidash at the front of the parade, Grass is the Ludicolo behind them, Flying's overhead, Fighting and Water are up on the banks, Normal is a Snorlax that came early for a place at the front, and
nobody's seen Dark (it's one of the people in the crowd).
What it's built of: the Arena is a wall.  It's as long as the plaza is wide, white, as high as three people, with windows in it (stw_wall_windows) and a door at each end (stw_gate_door) for people who have a seat; and in the middle, where
the ring would have had its gate, they built a church on the front of it (dp66), because it was a temple before it was an arena and the priests wouldn't move.
Its one building: that.  Blue dome, two white towers, nothing either side of it but the wall.
The small places: the eighteen banners, each one the colours of its own country; the steps, kept clear, and the bench at the side of them; the stalls behind the banks; rugs on the grass, one with somebody else's Teddiursa on it;
strings of lanterns from one side to the other for when it gets dark; the sun let into the floor.  0 the floor, 1 and 2 the banks, 3 the terrace."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 50, 40
def shape(*pts): return Canvas(W, H, '.').area('#', *pts)
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
R((-2, 17), (3, 14), (3, 11), (47, 11), (47, 16), (49, 20), (49, 29), (47, 32), (47, 38), (30, 38), (30, 42), (21, 42), (21, 39), (4, 39), (2, 36), (2, 24), (-2, 24))
# ---- the bowl: floor, then a bank, then another, and the terrace all the way round the top
floor = shape((15, 21), (35, 21), (38, 24), (38, 30), (42, 34), (45, 36), (45, 42), (4, 42), (4, 36), (8, 34), (13, 30), (13, 24)); one = shape((13, 20), (37, 20), (41, 23), (41, 29), (45, 33), (47, 35), (52, 35), (52, 42), (-2, 42), (-2, 35), (2, 35), (5, 33), (10, 29), (10, 23)); two = shape((11, 19), (39, 19), (44, 22), (44, 28), (49, 32), (52, 33), (52, 42), (-2, 42), (-2, 32), (1, 32), (7, 28), (7, 22))
P2 = lambda k, m: d._put(k, m, '.', None)
P2('_', shape((19, 21), (32, 21), (32, 24), (35, 26), (35, 31), (32, 33), (32, 37), (31, 38), (31, 42), (20, 42), (20, 38), (19, 37), (19, 33), (16, 31), (16, 26), (19, 24))); P2('_', shape((-2, 14), (47, 14), (47, 18), (6, 18), (6, 23), (-2, 23)))
COVER = d.text()
h = Sketch(W, H, 53, rock('chalk'), "0-39| 0", COVER, {}, wood=['nt_blossom'], pitch=(3, 2), water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk', shade='g')
h.ridges = True; h.ht[:] = 3; h.ht[two] = 2; h.ht[one] = 1; h.ht[floor] = 0
h.ht[32:35, 6:10] = h.ht[32:35, 42:46] = 1; h.ht[29:32, 4:8] = h.ht[29:32, 44:48] = 2; h.settle()          # a landing at the end of each bank, to climb up by
h.flight(23, 18, 5, 3, 'chalk')
for x, y in ((7, 34), (43, 34), (5, 31), (45, 31)): h.flight(x, y, 2, 1, 'chalk')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the Arena: the long wall, six courses; the windows of the gallery behind it; a door for the Wardens at one end and for the crowned heads at the other, both shut till the bell; the temple in the middle between its towers
def wall(x0, x1):
    h.clear(x0, 8, x1, 13)
    for x in range(x0, x1 + 1):
        for y, r in ((8, 0), (9, 1), (10, 1), (11, 1), (12, 1), (13, 2)): h.raws += [(1, x, y, max(K.STAMPS['stw_wall_m']['layers'][z][r][0] for z in range(3))), (2, x, y, 0)]
def set_in(n, cols, x, y):
    """a window, a door, a buttress, let into the wall"""
    L_ = K.STAMPS[n]['layers']
    for i, c in enumerate(cols):
        for r in range(K.STAMPS[n]['h']): h.raws.append((1, x + i, y + r, max(L_[z][r][c] for z in range(3))))
wall(5, 20); wall(30, 45)
WIN, TWIN = ('stw_wall_windows', (0, 1, 2)), ('stw_wall_windows', (3, 4, 5))
for (n, c), x in ((WIN, 6), (TWIN, 14), (WIN, 17), (WIN, 31), (TWIN, 34), (WIN, 42)): set_in(n, c, x, 10)
for x in (9, 13, 37, 41): set_in('stw_wall_drain', (0,), x, 11)
for x in (10, 38): set_in('stw_gate_door', (0, 1, 2), x, 11)
for x in (20, 29): h.put('stw_tower_round', x, 8)
for x in (4, 45): h.put('stw_tower_round', x, 9)
h.clear(21, 8, 29, 13); h.house('dp66', 25, 13); h.knock = [(11, 13), (39, 13)]
# ---- the carpet, from the gate to the door, and the sun let into the floor half way along it
C = lambda k, *at: h.tile('lm_carpet_' + k, *at)
for y0, y1 in ((21, 25), (31, 37), (14, 17)):
    for y in range(y0, y1 + 1):
        v = 'n' if y == y0 else 's' if y == y1 else ''
        C(v + 'w', (23, y)); C(v + 'e', (27, y)); C(v or 'c', (24, y), (25, y), (26, y))
h.raws += [(1, 23 + i, 26 + j, 24395 + 5 * j + i) for j in range(5) for i in range(5)]
# ---- eighteen banners, and whose they are
ELOWEN, ISENMAR, ZENITH, OSSARIA, NADIR, ASHKAAR, ANTUMBRA = 'fw_ban_e', 'wr_ban_ise', 'lm_bannerlamp', 'wr_ban_bone', 'hb_banner', 'wr_ban_ash', 'lm_bannerlamp_w'
for n, x, y in ((ELOWEN, 7, 15), (ELOWEN, 15, 15), (ISENMAR, 17, 15), (ZENITH, 18, 23), (OSSARIA, 18, 27), (NADIR, 18, 31), (ASHKAAR, 18, 35), (NADIR, 20, 36), (ELOWEN, 15, 36),
                (ISENMAR, 32, 15), (ZENITH, 34, 15), (ANTUMBRA, 42, 15), (OSSARIA, 32, 23), (ANTUMBRA, 32, 27), (ZENITH, 32, 31), (NADIR, 32, 35), (ELOWEN, 30, 36), (ASHKAAR, 35, 36)): h.put(n, x, y - K.STAMPS[n]['h'] + 1)
# ---- lanterns from side to side
for y in (24, 32):
    for x in range(19, 32): h.tile('pf_lstring%d' % ((x + y) % 3), (x, y))
P(('dl_post', 18, 24), ('dl_post', 32, 24), ('dl_post', 18, 32), ('dl_post', 32, 32))
# ---- the steps, and the bench at the side of them
P(('lm_statue', 20, 21), ('lm_statue', 29, 21), ('pf_stonebench', 29, 17), ('fw_brazier', 22, 15), ('fw_brazier', 28, 13), ('topiary', 13, 12), ('topiary', 9, 12), ('topiary', 37, 12), ('topiary', 41, 12))
P(('pf_morris', 20, 29), ('pf_signpost', 6, 18), ('lm_planter3', 9, 17), ('lm_planter3', 19, 17), ('lm_planter3', 36, 17))
# ---- rugs on the grass, for whoever isn't lucky enough to be a banner
def rug(k, x, y, w=3):
    for i in range(w):
        e = 'w' if i == 0 else 'e' if i == w - 1 else ''
        h.tile('mn_rug%s_n%s' % (k, e), (x + i, y)); h.tile('mn_rug%s_s%s' % (k, e), (x + i, y + 1))
rug('B', 12, 33); rug('R', 34, 25, 4); rug('G', 35, 32); rug('B', 41, 36); rug('G', 15, 22)
# ---- behind the banks: something to eat
P(('pf_stall0', 1, 24), ('lm_noodles', 3, 26), ('pf_stall3', 45, 22), ('pf_stall1', 45, 25), ('hb_barrel2', 4, 24), ('hb_crates4', 44, 19), ('pf_stall4', 4, 35), ('pf_stall2', 46, 36))
T('nt_blossom', (2, 14), (46, 14), (10, 37), (13, 38), (36, 38)); T('nt_tree_pink', (5, 23), (0, 29), (48, 29))
L = h.life
for who, x, y, f, why in (('LEAVANNY', 14, 16, 'down', 'Bug'), ('CUBCHOO', 32, 16, 'down', 'Ice'), ('NATU', 41, 16, 'down', 'Psychic, and it was here before the banner was'), ('PIKACHU', 17, 24, 'right', 'Electric'), ('HIPPOPOTAS', 17, 28, 'right', 'Ground'), ('CROAGUNK', 17, 32, 'right', 'Poison'),
                          ('ROGGENROLA', 33, 24, 'left', 'Rock'), ('MIMIKYU', 33, 28, 'left', 'Ghost, and it got dressed up'), ('ARON', 33, 32, 'left', 'Steel'), ('TOGEPI', 29, 36, 'left', 'Fairy'), ('AXEW', 36, 36, 'left', 'Dragon')): L(who, x, y, 'stands', face=f, why='sitting under the banner of its own type: ' + why)
L('RAPIDASH', 24, 35, 'walks', [(24, 35), (24, 22)], face='up', why='the parade: there is nobody under the Fire banner, because they are here'); L('RAPIDASH', 26, 35, 'walks', [(26, 35), (26, 22)], face='up', why='the parade: the other one of the pair'); L('LUDICOLO', 25, 37, 'walks', [(25, 37), (25, 26)], face='up', why='the parade: the music')
L('SNORLAX', 15, 28, 'sleeps', face='right', why='Normal. It came early for a place at the front'); L('TEDDIURSA', 13, 34, 'stands', face='right', why='on somebody else\'s rug, with somebody else\'s lunch')
L('PANGORO', 7, 26, 'stands', face='right', why='Fighting: on the back bank, seeing over everybody'); L('PANCHAM', 10, 26, 'stands', face='right', why='on the front bank, so that it can see')
L('EXPLOUD', 42, 25, 'stands', face='left', why='on the back bank, and you can still hear it'); L('MARILL', 39, 28, 'stands', face='left', why='Water: on the front bank, small ones at the front')
L('DRIFBLIM', 4, 22, 'flies', [(4, 22), (6, 25), (3, 27)], why='people keep trying to buy it'); L('TOGEKISS', 20, 19, 'flies', [(20, 19), (31, 22), (30, 30), (19, 27)], why='Flying: over the parade, all the way round')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
