"""Whalebone Keep, the Ice Vault (308).
WHO BUILT IT   Whoever found the hole.
WHAT IT'S FOR  Keeping the hole open, so that what's under the ice can breathe, and keeping the lamps lit, so that it stays asleep.  That's what a Thane's for.  Being king came after.
THE BIG THING  The breathing hole, and a lamp round it for every Thane there's been.  One of them's out.
THE PLAN       A stair down, the gallery with the bowls in it, and then the ice house, which is round because it was cut round the hole.  Two little strongrooms, one behind a slab and one behind a boulder.  A neck, three wide,
               that everybody has to go through; and the door to the Depths.
TWO SIDES      The left's the family's: a bench to do your skates up on, and tea.  The right's Dr. Solis's: a crane, a lot of wire, and a platform out over the water.
WHAT STAYED    Row 10 and row 11, where the boxes are; the slab, the boulder and what's behind them.  The neck's narrower than it was, so that nobody walks round the scene at row 22."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 33, 33; P1 = K.P1
f = np.full((H, W), ' ')
def row(k, y, *runs):
    for x0, x1 in runs: f[y, x0:x1 + 1] = k
# ---- the landing, the stair, the gallery
row('s', 3, (15, 17)); row('s', 4, (15, 17)); row('s', 5, (13, 19)); row('s', 6, (12, 20)); row('s', 7, (12, 20)); row('s', 8, (15, 17)); row('s', 9, (15, 17)); row('s', 10, (10, 22)); row('s', 11, (10, 22))
# ---- the ice house: round, by eye
row('i', 12, (9, 23)); row('i', 13, (9, 23)); row('i', 14, (8, 24)); row('i', 15, (8, 24)); row('i', 16, (8, 24)); row('i', 17, (8, 24)); row('i', 18, (8, 24)); row('i', 19, (9, 23)); row('i', 20, (10, 22)); row('i', 21, (11, 21))
# ---- the slab and the boulder, and the two strongrooms
row('s', 16, (7, 7), (25, 25)); row('s', 14, (3, 5), (27, 29)); row('s', 15, (3, 6), (26, 29)); row('s', 16, (3, 6), (26, 29)); row('s', 17, (3, 6), (26, 30)); row('s', 18, (4, 6), (26, 29))
# ---- the neck, and the door to the Depths
row('s', 22, (15, 17)); row('s', 23, (15, 17)); row('s', 24, (13, 19)); row('s', 25, (12, 20)); row('s', 26, (11, 21)); row('s', 27, (11, 21)); row('s', 28, (12, 20)); row('s', 29, (13, 19)); row('s', 30, (15, 17))
ROOM = dict(s=(['L_f0', 'L_f1', 'L_f0', 'L_f2'], 2), i=(['wf_s00'], 3))
# ---- the hole
hole = np.zeros((H, W), bool)
for y, a, b in ((14, 15, 17), (15, 14, 18), (16, 13, 19), (17, 13, 19), (18, 14, 18), (19, 15, 17)): hole[y, a:b + 1] = True
hole[18, 16:18] = hole[19, 16:18] = hole[17, 17] = False
d = Canvas(W, H, '.'); d.g[hole] = '~'
h = Sketch(W, H, 57, rock('basalt'), "0-32| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='basalt', ground=P1('wf_s00')); h.wild[:] = False
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
NIGHT = bit('wl_cream', 1, 1)
def build(TRIM):
    """floors, the stone that stands over them, and the dark with the top of a wall round it: real pieces, the way natural/rooms.py lays them"""
    fl = f != ' '; wall = {}; S = rooms.STONE[TRIM]; ins = lambda x, y: 0 <= x < W and 0 <= y < H and bool(fl[y, x] or (x, y) in wall)
    for y, x in np.argwhere(fl):
        for j in range(ROOM[f[y, x]][1]):
            if y - 1 - j < 0 or fl[y - 1 - j, x]: break
            wall.setdefault((int(x), int(y) - 1 - j), (j, ROOM[f[y, x]][1], int(x), int(y)))
    def ground(x, y):
        F = ROOM[f[y, x]][0]; t = F[(x + y * 3) % len(F)]; return t if isinstance(t, int) else P1(t)
    for y in range(H):
        for x in range(W):
            if fl[y, x]: h.raws.append((0, x, y, ground(x, y))); continue
            if (x, y) in wall:
                j, n, a, b = wall[x, y]; t = bit(*S['foot']) if j == 0 else bit(*S['top'][0 if (x - 1, y) not in wall and not fl[y, x - 1] else 2 if (x + 1, y) not in wall and not fl[y, x + 1] else 1]) if j == n - 1 else bit(*S['face'])
                h.raws += [(0, x, y, ground(a, b) if j == 0 else NIGHT), (1, x, y, t), (2, x, y, 505)]; continue
            side = [ins(*q) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y))]; name = ''.join(k for k, q in zip('nswe', side) if q) or next((k for k, q in zip(('SE', 'SW', 'NE', 'NW'), ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))) if ins(*q)), None)
            near = next((q for q in ((x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)) if 0 <= q[0] < W and 0 <= q[1] < H and fl[q[1], q[0]]), None)
            h.raws += [(0, x, y, ground(*near) if near and name else NIGHT), (1, x, y, bit(*S[name]) if name else 0), (2, x, y, 505)]
build('water')
h.raws = [r for r in h.raws if not (r[0] == 0 and hole[r[2], r[1]])]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
STEP = bit('stw_stair_long', 1, 1)
h.raws += [(0, x, y, STEP) for x in (15, 16, 17) for y in (3, 4, 8, 9)] + [(0, x, y, P1('wf_s00')) for x in (15, 16, 17) for y in (22, 23, 29, 30)]
# ================================ THE HOLE, and the lamps.  The one by the crane's out
for x, y in ((18, 12), (19, 14), (20, 16), (19, 18), (13, 18)): h.put('cv_lamp_on', x, y)
h.put('cv_lamp_off', 13, 14)
P(('fw_stone', 12, 12), ('fw_stone', 20, 12), ('fw_stone', 12, 19), ('fw_stone', 20, 19))                                     # the four it listens to
# ================================ HERS: a platform, a crane, and whatever it is that hums
h.raws += [(0, x, y, P1('lm_grate')) for x, y in ((17, 17), (16, 18), (17, 18), (16, 19), (17, 19))]
P(('hb_crane', 10, 13), ('lm_gen', 9, 12), ('lm_monitors', 9, 18), ('lm_cradle_cold', 18, 19))
# ================================ THEIRS: a bench to do your skates up on, and tea
P(('pf_stonebench', 22, 19), ('mn_coat', 23, 13), ('hb_cask', 24, 17)); T('mn_tea', (23, 15)); T('fw_drift0', (9, 20)); T('fw_drift1', (22, 20)); T('fw_drift2', (8, 14))
# ================================ the landing, where the fish goes when there's too much of it, and the gallery
P(('hb_barrels', 20, 5), ('hb_barrel2', 19, 4), ('hb_fish', 12, 5), ('wr_ban_ise', 14, 3)); T('hb_keg', (22, 10))
# ================================ the two strongrooms
P(('x_boulder_ice', 3, 16), ('cr_clear_t', 5, 13), ('cr_clear_e', 6, 17), ('cr_teal_t', 29, 14), ('cr_teal_e', 27, 13), ('hb_boxes', 28, 17)); T('cr_clear_c', (3, 15)); T('cr_teal_c', (30, 17))
# ================================ THE DOOR TO THE DEPTHS.  Somebody sits here and listens to it
P(('pf_roadstone', 14, 27), ('pf_roadstone', 18, 27), ('fw_skull', 12, 25), ('pf_stonebench', 18, 25), ('pf_whalebone', 11, 25), ('pf_whalebone', 21, 25), ('pf_whalebone', 12, 27), ('pf_whalebone', 20, 27), ('cr_blue_t', 14, 28), ('cr_blue_e', 18, 28))
h.raws += [(1, x, 31, P1('cr_blue_c')) for x in (15, 16, 17)]
# ================================ who's here
L('LAMPENT', 12, 15, 'flies', [(12, 15)], face='right', why="has lit all the others.  It's going to have a word with whoever put a crane there")
L('DRILBUR', 9, 15, face='right', why="is Dr. Solis's drill.  It's a temporary position")
L('CUBCHOO', 22, 13, 'walks', [(22, 17)], face='down', why="learning to skate, as far as the bench and back")
L('SNORUNT', 22, 19, 'flies', [(22, 19)], face='left', why="won't skate.  It's minding the bench")
L('MISDREAVUS', 11, 20, 'flies', [(11, 20)], face='right', why="sings the low one to the stone, and waits, and the stone sings it back")
L('CRYOGONAL', 18, 24, 'flies', [(18, 24)], face='left', why="has come this far and no further, every day for three hundred years")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
