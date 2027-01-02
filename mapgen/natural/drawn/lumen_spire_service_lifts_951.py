"""The Lumen Spire, the Service Lifts (951).
WHO BUILT IT   Miners, in AF 118, to get the stone up.  There wasn't a tower yet.
WHAT IT'S FOR  Getting the trolleys down.
THE BIG THING  The winding gear.  The newest building in the world hangs off a mine hoist that was here before it was.  Every floor of the Spire's got a lift with a brass door and a dial, and this is what's on the other end of it.
THE PLAN       A steel landing, hung on the side of the old shaft.  Where the steel stops there's a step down, and it's the stone of the sun tower, and the stair that goes with it.
WHO'S BEEN     Whoever forced the gate (12,7).  They came up, and didn't wipe their feet.
WHAT STAYED    Column 10 from the lift to the stair; the people by the rail (6,10) and under the gear (14,13).
The same house as 185, 186, 198, 983, 940, 952 and 199.  952's at the bottom of the stair."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 21, 17
WAIVE = ((9, 6), (11, 6))                                                                                     # the wall each side of the lift door
f = plan(W, H); box(f, 'e', 2, 7, 18, 11)                                                                     # the landing
g = plan(W, H); box(g, 'o', 8, 13, 17, 14); box(g, 'o', 7, 15, 14, 15); box(g, 'o', 9, 16, 11, 16)               # the old floor under it
h = Sketch(W, H, 60, rock('chalk'), "0-16| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_tread')); h.wild[:] = False
stone(h, g, dict(o=(['fl_flag'], 2)), 'tan'); under = [q for q in h.raws if q[2] > 12]; h.raws.clear()
papered(h, f, dict(e=('steel', ['fl_tread'], 4)), 'wl_steel'); h.raws[:] = under + [q for q in h.raws if q[2] < 12 or q[2] == 12 and q[1] in (0, 1, 19, 20)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)
# ---- where the steel stops: the edge of it, and three treads down
for x in range(2, 19): h.raws += [(0, x, 12, bit('wl_steel', x % 5, 4)), (1, x, 12, 0), (2, x, 12, 505)]
for x in (9, 10, 11): h.raws += [(1, x, 12, P1('lm_stair_' + 'lmr'[x - 9])), (2, x, 12, 0)]
# ================================ THE SHAFT, on the left.  It goes all the way down, and you can see the old wall of it going with it
for x in (2, 3, 4):
    for y in (7, 8, 9, 10):
        rail = {10: (4508, 4509, 4510), 9: (4500, 4501, 4502)}.get(y, (0, 0, 4517))[x - 2]; h.raws += [(0, x, y, {7: 22460, 8: 22463}.get(y, 7465)), (1, x, y, rail), (2, x, y, 505)]
# ================================ THE LIFT YOU CAME DOWN IN, AND WHAT PULLS IT
h.raws += [(0, 10, 6, P1('lm_pdoor_open')), (2, 10, 6, 0)]; T('wr_dial', (10, 5)); T('mn_sconce', (9, 5), (11, 5))
P(('mine_hoist', 12, 0), ('mine_gen', 5, 5), ('lm_rack', 18, 6)); T('lm_gearbox', (8, 6)); T('lm_vent', (3, 5), (17, 5)); T('hb_bollard1', (17, 10))
# ================================ WHAT GOES UP AND DOWN ON IT
P(('lm_bar', 6, 11), ('hb_boxes', 17, 7)); T('lm_junk0', (12, 11), (18, 11)); P(('mine_tub_full', 13, 10),)
# ================================ THE OLD STONE.  What the miners left, in the corner they left it in
T('cv_tools', (17, 13)); T('hb_rope', (16, 14)); P(('stt_rubble', 8, 13), ('cv_lamp_on', 12, 13)); T(5147, (16, 13))
# ================================ who's here
L('GURDURR', 15, 11, face='up', why="came with the gear.  It knows how it ought to sound")
L('KLINK', 14, 2, 'flies', [(14, 2)], face='down', why="isn't part of it.  It's only trying it on")
L('RATTATA', 8, 10, face='down', why="meets the trolley on its way down.  There's always half a cake")
L('NOIBAT', 3, 8, 'flies', [(4, 9), (2, 9)], face='down', why="lives down the shaft.  The hum's about right for it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
