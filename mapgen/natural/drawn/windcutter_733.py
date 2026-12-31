"""The airship Windcutter, her deck (733).
1. What it is: a ship with two hulls and a hole down the middle, so that you can see how high you are the whole way.
2. The one big thing: the two hulls themselves, side by side, bows to the north.  Port carries the post; starboard steers and makes the steam; there's a bridge deck slung between them with the cabin on it, and all
   of it hangs on six lines from a silk envelope you only ever see the tail of.
3. Who lives here: the crew.  Every one of them has a job, and one of them's got on by mistake.
4. Small places: the lightning rod on the port bow; the wheel; the stokehold; the brake, on its chain between the two sterns; and off to starboard the Directorate's ship, with its ramp already down on the rail.
What happens: the boarding (story_reboot_ch11).  You and Mila are by the port rail; they come over the starboard one, along rows 9 to 12, and go back the same way.  So those rows are clear from rail to rail."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 34, 22
P1 = K.P1


class Ship(Sketch):
    """nothing here but what's put here: shapes with a floor and a side, over the sky"""
    def late(self, L):
        super().late(L); L[:, :, :] = 0; L[1] = 505
        for m, floor, side in self.hulls:
            for y, x in np.argwhere(m): L[:, y, x] = floor(x, y), 0, 0
            for y, x in np.argwhere(m):
                if y + 1 < self.H and m[y + 1, x]: continue
                w, e = not (x and m[y, x - 1]), not (x + 1 < self.W and m[y, x + 1])
                for k, s in enumerate(side):
                    if y + 1 + k < self.H and not any(q[y + 1 + k, x] for q, _, _ in self.hulls): L[:, y + 1 + k, x] = 0, P1(s + ('w' if w else 'e' if e else 'm')) if not s.startswith('=') else P1(s[1:]), 505
    def paint(self):
        super().paint()
        for z, x, y, t in self.last_:
            if 0 <= x < self.W and 0 <= y < self.H: self.out[z, y, x] = t
        return self.out


def shape(*rows):
    """rows: (first row, last row, first column, last column)"""
    m = np.zeros((H, W), bool)
    for y0, y1, x0, x1 in rows: m[max(0, y0):y1 + 1, x0:x1 + 1] = True
    return m
d = Canvas(W, H, '.')
h = Ship(W, H, 51, rock('chalk'), "0-21| 0", d.text(), {}, water=('auto', 'Ocean', 'rejuvenation'), steps='chalk')
WAIVE = {(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)}                                                         # the boarding's own trigger, off in the sky
h.hulls = []; h.last_ = []; h.ridges = True
WOOD = [P1('N_f%d' % i) for i in range(4)]; dark = lambda x, y: WOOD[(x * 3 + y * 5 + x * y) % 4]; pale = lambda x, y: 7973; iron = lambda x, y: P1('lm_grate_off') if 30 <= x <= 32 else P1('lm_grate')
PORT = shape((0, 0, 7, 7), (1, 1, 6, 8), (2, 3, 5, 9), (4, 16, 4, 10), (17, 17, 5, 9)); STAR = shape((0, 0, 24, 24), (1, 1, 23, 25), (2, 3, 22, 26), (4, 16, 21, 27), (17, 17, 22, 26)); MID = shape((7, 13, 11, 20)); FOE = shape((3, 3, 31, 31), (4, 5, 30, 32), (6, 18, 29, 33)); RAMP = shape((9, 12, 28, 28))
h.hulls += [(PORT, dark, ('N_face', 'N_base', 'Q_lip')), (STAR, dark, ('N_face', 'N_base', 'Q_lip')), (MID, pale, ('=pr_leg1',)), (FOE, iron, ('Q_face', 'Q_base')), (RAMP, lambda x, y: P1('lm_grate'), ())]
R = h.last_
# ---- the rails: timber down the sides, a turned one across each stern, brass at the bow
for x0, x1 in ((4, 10), (21, 27)):
    for y in range(4, 17):
        inner = 7 <= y <= 13
        if not (inner and x0 == 21): R.append((2, x0, y, 3480))
        if not (inner and x1 == 10) and not (x1 == 27 and 9 <= y <= 12): R.append((2, x1, y, 3487))
    for y in (2, 3): R += [(2, x0 + 1, y, 3480), (2, x1 - 1, y, 3487)]
    R += [(2, x0 + 2, 1, 3480), (2, x1 - 2, 1, 3487)] + [(2, x, 17, P1('lm_railing_' + ('w' if x == x0 + 1 else 'e' if x == x1 - 1 else 'm'))) for x in range(x0 + 1, x1)]
R += [(2, x, 7, P1('lm_railing_m')) for x in (11, 12, 13, 17, 18, 19, 20)] + [(2, x, 13, P1('lm_railing_m')) for x in range(11, 21)]
def line(x, y0, y1): R.extend(q for y in range(y0, y1 + 1) for q in ((0, x, y, 0), (1, x, y, P1('cv_chain')), (2, x, y, 505)))
def on(name, x, y, z=2): R.append((z, x, y, P1(name)))
# ---- the envelope: Gossamer silk, sewn at Skyreach.  You see the tail of it
for y, x0, x1 in ((0, 11, 20), (1, 11, 20), (2, 12, 19), (3, 14, 17)):
    for x in range(x0, x1 + 1): R += [(0, x, y, P1('gw_bridge_s' if y == 3 or (y == 2 and x in (12, 13, 18, 19)) or (y == 1 and x in (11, 20)) else 'gw_bridge_m')), (1, x, y, P1('L_shadow') if y > 1 or x in (11, 20) else 0), (2, x, y, 505)]
line(14, 4, 6); line(17, 4, 6); line(10, 0, 3); line(21, 0, 3); line(4, 0, 3); line(27, 0, 3); line(12, 3, 6); line(19, 3, 6)
# ---- the cabin: a table, eight hammocks and the way below
h.lay(733, 14, 8, 16, 11)
# ---- port: the post, and wherever there's room between it, whoever's paid
for n, x, y in (('hb_crates4', 5, 5), ('hb_boxes', 8, 13), ('hb_boxes', 5, 14), ('gw_spool', 5, 7), ('lm_bench', 7, 16), ('hb_barrel2', 9, 5), ('pf_bellpost', 18, 6)): h.put(n, x, y)
h.tile('wr_sacks', (7, 14), (7, 15), (8, 15), (9, 15), (6, 6), (5, 9)); h.tile('hb_rope', (9, 7), (18, 12)); h.tile('hb_bollard0', (6, 3), (8, 3), (23, 3), (25, 3)); h.tile('mn_trap', (7, 9))
# ---- starboard: the wheel, the telegraph, the plate; and the stokehold, which is the warm end
for n, x, y in (('cv_pump', 24, 5), ('lm_gen', 22, 14), ('hb_barrel2', 26, 14), ('hb_cask', 26, 7)): h.put(n, x, y)
h.tile('cv_lever_l', (23, 6)); h.tile('cv_cart', (24, 15), (25, 15)); h.tile('cv_tools', (25, 16)); h.tile('wr_dial', (27, 9)); h.tile('hb_rope', (22, 4))
for x, y in ((22, 12), (23, 13), (22, 10)): h.put('lm_steam%d' % (y % 2), x, y, 99)
# ---- lights in the stern, a lamp each quarter, and the lifebuoys, which are for ditching and have been used
for x in (6, 8, 23, 25): R += [(1, x, 18 + j, int(K.STAMPS['lm_window']['layers'][1][j][0] or K.STAMPS['lm_window']['layers'][2][j][0])) for j in (0, 1)]
for x, y in ((12, 13), (19, 13), (13, 7)): R += [(1, x, y, P1('lm_railing_m')), (2, x, y, P1('hb_buoy'))]
# ---- the Directorate's: no lines, no envelope.  It's held up by what it's got strapped to the corners
R += [(1, 31, y, P1('lm_strip_v_on')) for y in range(5, 17)]
for n, x, y in (('lm_cam', 30, 6), ('lm_monitors', 32, 14), ('lm_junk0', 29, 16)): h.put(n, x, y)
R += [q for x, y, k in ((2, 6, 0), (12, 18, 1), (18, 20, 2), (1, 17, 1), (28, 20, 0)) for q in ((1, x, y, P1('fw_gust%d' % k)), (2, x, y, 505))]
# ---- the crew
L = h.life
L('TOGEDEMARU', 7, 0, 'stands', face='up', why='the lightning rod.  It volunteered')
L('EMPOLEON', 25, 8, 'stands', face='up', why='the mate: stands behind whoever has the wheel and looks at the horizon as if it owed him money') 
L('PASSIMIAN', 24, 7, 'stands', face='up', why='has the wheel'); P_ = 'deckhand: they do whatever the one at the wheel shouts, all at once'
L('PASSIMIAN', 9, 9, 'stands', face='up', why=P_); L('PASSIMIAN', 13, 9, 'stands', face='left', why=P_)
L('CARKOL', 24, 16, 'stands', face='up', why='feeds the boilers, and is looked at by the boilers')
L('SWELLOW', 15, 5, 'flies', [(12, 1), (16, 0), (19, 4)], why='the pilot: goes ahead, comes back, and says what the wind is doing')
line(15, 15, 16); L('WAILMER', 15, 18, 'flies', [(15, 19)], why='the brake.  They pay it out over the stern on a chain and it breathes in')
L('QUAXLY', 20, 8, 'stands', face='right', why='swabs the deck; has just seen the state of their boots')
L('SNORUNT', 6, 16, 'sleeps', why='asleep in the warm behind the crates.  Got on at Anchorhold to have a look round')
L('SQUAWKABILLY', 5, 12, 'stands', face='right', why='calls the watches: right number of bells, wrong time of day')
G_ = 'one of the two holding the Directorate\'s ship up; it has not been asked how long for'
L('MAGNEZONE', 29, 5, 'flies', [(29, 4)], why=G_); L('MAGNEZONE', 33, 19, 'flies', [(33, 20)], why=G_)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
