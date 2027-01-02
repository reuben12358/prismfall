"""After You (656): the arch on the west bank, by the truce line on the Ironway.
What it is: a crack.  It goes right across, and it goes a long way down, and there's one plank over it.
What's happened since: a Throh got to this end of the plank, and a Sawk got to the other, and it was the same moment.
The big thing: the crack, with the plank over the middle of it, and nobody on the plank.  One each end, stood a step back, to let the other have it.  They've both been very well brought up.  Behind each of them there's everybody who was behind him.
Who's here: the Throh and the Sawk.  This side, a Flamigo who's on his other leg now, a Cyclizar who's got to be somewhere, and a Baltoy.  That side, a Golett who's rusted a bit, a Druddigon who has made a remark, and a Salandit.  A Drifloon,
who's been over and back eleven times and can't see the difficulty.
There's another way round.  It's about ten steps to the right.  Nobody likes to say.
0 all of it.
Where things are: the candy's with the tea things, on this side, that somebody brought on the second day; the elixir's over there by the bench, where somebody's been sat; the powder's round the other way, where nobody's been."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "After You"
W, H = 34, 34; P1 = K.P1
MOVED = {(8, 11): (9, 23), (21, 7): (13, 8), (13, 10): (29, 12)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 11), (6, 8), (10, 6), (20, 5), (24, 7), (29, 8), (31, 11), (31, 19), (29, 23), (24, 26), (20, 27), (19, 31), (16, 31), (16, 27), (10, 26), (5, 24), (3, 20))
crack = A((-1, 15), (6, 14), (11, 15), (16, 14), (21, 13), (25, 14), (26, 16), (24, 18), (20, 18), (16, 19), (11, 20), (6, 20), (-1, 20))
d.g[room | crack] = '.'; d.area('_', (2, 4), (32, 4), (32, 17), (27, 17), (26, 14), (21, 13), (16, 14), (11, 15), (6, 14), (2, 15), on='.')
h = Hung(W, H, 57, rock('brown'), "0-33| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
open_ = room | crack; far = ND.distance_transform_cdt(np.pad(~open_, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.sky = crack; h.ht = np.where(open_, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~open_; h.roads = [(k, m & ~crack) for k, m in h.roads]
def late(L, was=h.late):
    was(L)
    for y, x in np.argwhere(~open_ & (far > 3)): L[0, y, x], L[1, y, x] = P1('E_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    for y, x in np.argwhere(crack): L[0, y, x] = P1('E_m3a')
h.late = late
h.raws += [(1, 16 + i, 30, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 31, (P1('E_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
# ---- the plank
h.iron = [(1, 17, 13, P1('cv_raft_t'))] + [(1, 17, y, P1('cv_raft_m')) for y in (14, 15, 16, 17)] + [(1, 17, 18, P1('cv_raft_b'))]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- this side: tea, since it looked like being a while
P(('pf_stall2', 6, 21), ('pf_logbench', 10, 22), ('pf_logbench', 12, 24), ('hb_barrel2', 5, 21), ('fw_ban_e', 15, 18), ('nt_log', 25, 22), ('nt_boulder', 27, 20), ('E_stal', 7, 11), ('E_stal', 30, 9)); T('hb_keg', (9, 22)); T('nt_fern1', (4, 19), (22, 25), (28, 22), (14, 26), (12, 21), (24, 20)); T('gr_tuft1', (21, 21), (26, 23), (7, 24), (23, 22)); T('E_rock1', (21, 23), (29, 18))
# ---- that side: what blows in off the burnt end
P(('wr_ban_ash', 19, 9), ('x_dead_char', 23, 7), ('pf_stonebench', 12, 9), ('hb_boxes', 9, 9), ('x_boulder_basalt', 27, 9)); T('tg_ash', (5, 12), (6, 12), (6, 11), (7, 12), (27, 13), (28, 13), (28, 14), (22, 11), (23, 11)); T('tg_rust', (10, 12), (11, 12), (12, 12), (25, 11), (14, 7)); T('S_rubble0', (15, 12), (29, 15), (9, 11)); T('S_rubble1', (20, 11), (13, 6), (29, 10)); T('mn_trunk', (11, 10))
T('E_rubble0', (19, 21), (10, 20), (29, 21)); T('E_rubble1', (15, 23), (26, 19), (18, 28))
L('SAWK', 17, 11, face='down', turns=False, why="no, no.  After you"); L('THROH', 17, 20, face='up', turns=False, why="no, please.  After you")
L('GOLETT', 17, 9, face='down', why="next.  Has rusted a bit"); L('DRUDDIGON', 17, 7, face='down', why="has made a remark"); L('SALANDIT', 20, 6, face='left', why="has asked what they're queueing for.  Nobody at this end knows")
L('FLAMIGO', 17, 22, face='up', why="next.  Is on his other leg now"); L('CYCLIZAR', 17, 24, face='up', why="has got to be somewhere.  Had got to be"); L('BALTOY', 17, 26, face='up', why="the back of it.  You're behind him")
L('DRIFLOON', 21, 15, 'flies', [(21, 11), (21, 19)], face='down', why="over and back, over and back.  Can't see the difficulty")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
