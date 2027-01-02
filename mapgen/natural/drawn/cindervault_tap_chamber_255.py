"""Cindervault, the Tap Chamber (255).
WHO BUILT IT   The Hearthguild, three hundred years ago, by hand: a round hole with the fire on one side and a way for the lake to come in on the other, for the day somebody needed to put one on the other.  Then the Directorate came and drove
               a tap through it in a fortnight.
WHAT IT'S FOR  Now?  Rimeholt's heating.
THE BIG THING  The pipe.  It comes out of one wall and goes into the other, straight over everything that was here, and in the middle of it there's a leg that goes down into the fire.
THE PLAN       Roundish, because that's how it comes out when it's you that's digging; and then one corner of it's square, and that's the Directorate's.
TWO SIDES      West: the old sluice, the channel down from it that's been dry so long it's silted, and Wick, with a hose.  East: steel floor, a lot of dials, two soldiers, and the lever nobody's to look at.
WHAT STAYED    The lever (18,9) and the floor in front of it, (17..20,10), and the two squares either side; and everywhere the scene walks: row 14, columns 12 to 14 down to the stair, column 17."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 27, 21; P1 = K.P1
d = Canvas(W, H, '#'); A = lambda k, *p, **o: d.area(k, *p, **o)
# ---- the old hole, and the two ways on
A('.', (9, 8), (17, 8), (20, 10), (20, 15), (18, 17), (15, 18), (11, 18), (7, 17), (5, 14), (6, 10)); A('.', (3, 10), (6, 10), (6, 14), (3, 14)); d.g[17:20, 12:15] = '.'; d.g[19, 11:16] = '.'; d.g[18:20, 11:15] = '.'
# ---- the new corner
d.g[8:14, 16:22] = '.'
# ---- the fire: the pool the tap's in, and where it's cracked the floor getting there
d.g[9:14, 10:17] = '~'; d.g[9, 10] = '.'; d.g[13, 10] = '.'; d.g[13, 16] = '.'
A('~', (1, 15), (4, 15), (5, 17), (3, 19), (1, 19)); A('~', (22, 15), (26, 14), (26, 18), (23, 18))
wall = d.g == '#'
h = Sketch(W, H, 61, rock('basalt'), "0-20| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), steps='basalt', shade='e', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(wall, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(wall, np.minimum(far, 3), 0); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = wall
def late(L, was=h.late):
    for y, x in np.argwhere(wall & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ================================ THE DIRECTORATE'S CORNER: steel, square
h.raws += [(0, x, y, P1('fl_tread')) for x in range(16, 22) for y in range(8, 14)]
T('cv_lever_l', (18, 9)); T('lm_alarm_on', (19, 9)); P(('lm_monitors', 20, 8), ('lm_gen', 19, 11), ('lm_rack', 21, 11), ('hb_boxes', 20, 13))
P(('lm_arclamp', 16, 11),)
# ================================ THE PIPE.  In at one side of the mountain and out at the other, and a leg down into the fire
PIPE = {(x, y): t for x in range(W) for y, t in ((6, 7415), (7, 7423))}
PIPE.update({(13, 6): 7413, (14, 6): 7414, (13, 7): 7421, (14, 7): 7422, (13, 8): 7453, (14, 8): 7454, (13, 9): 7453, (14, 9): 7454, (13, 10): 7453, (14, 10): 7454, (13, 11): 7453, (14, 11): 7454, (13, 12): 7469, (14, 12): 7470})
def late(L, was=h.late):
    was(L)
    for (x, y), t in PIPE.items():
        if y < 8: L[0, y, x], L[1, y, x] = t, 0
        else: L[0, y, x] = L[1, y, x] or L[0, y, x]; L[1, y, x] = t
        L[2, y, x] = 505
    for c in (0, 1, 2):                                                                                       # the mouth the lake's supposed to come out of
        for r, y in ((5, 9), (6, 10)): L[0, y, 3 + c] = P1('L_f0'); L[1, y, 3 + c] = bit('stw_channel', c, r); L[2, y, 3 + c] = 505
h.late = late
T(7447, (9, 8), (16, 8))                                                                                      # what it stands on
T('wr_dial', (11, 8))                                                                                         # and how it's doing
WAIVE = ((17, 7), (18, 7), (20, 8), (14, 11))                                                                 # wall, wall, wall and fire: they were shut before as well
# ================================ THE SLUICE.  Lake Sallow's on the other side of that.  The channel's silted up
silt = np.zeros((H, W), bool); silt[11:13, 4:6] = True; silt[12:14, 5:8] = True; silt[11:13, 7:10] = True; sh = shapes(silt); h.raws += [(1, int(x), int(y), P1('L_floorpatch_%02d' % sh[y, x])) for y, x in np.argwhere(silt & ~wall)]
T('cv_gate_shut', (4, 11)); P(('cv_pump', 7, 9), ('cv_lamp_on', 6, 15)); T('hb_rope', (7, 12)); T('cv_tools', (8, 16)); T('wr_sacks', (3, 13))
# ---- what's come down since the pipe went in
P(('x_boulder_basalt', 9, 16),); T('L_rubble0', (18, 15), (10, 15)); T('L_rubble1', (12, 17), (19, 15)); T('L_rock1', (17, 16))
# ================================ who's here
L('WOOPER', 6, 13, face='right', why="is sitting on the hose.  It's the only thing in here that isn't hot")
L('CHARJABUG', 20, 12, 'flies', [(21, 13)], face='left', why="is the battery.  It's on a contract")
L('DIGLETT', 10, 15, face='up', turns=False, why="came up to see what all the noise was, and is reconsidering")
L('SLUGMA', 11, 11, 'flies', [(11, 12)], face='right', why="lived in this pool before there was anything in it, and doesn't go near that end")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
