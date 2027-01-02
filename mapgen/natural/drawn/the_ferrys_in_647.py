"""The Ferry's In (647): the arch on the spit by the wharf, at Lake Sallow.
What it is: the lower landing.  There's a stage up top with people queueing at it for a ferry that isn't coming.
What's happened since: it came.  It came in under here on a Thursday, to the minute, and the crust grew over the lake behind it that same night.  It's been in ever since.
The big thing: a great white steamer, tied up at a quay in a cave, with all its lights on and the gangway down.  And the queue, which is ropes, up and down and up again, for about two hundred people, and there's nobody in it.  You have to go
all the way round.
Who's here: a Golett on the gate, who'll want to see your ticket.  A Numel who carries the bags.  A Flaaffy on the lamp at the end of the quay.  Two Drifloon tied to the rail, for the look of it.  And a Slowpoke up on deck, the only one who ever
got on.  He did think it was quiet.
0 all of it.
Where things are: the candy's on the quay, in lost property; the scale's by the capstan; the lens is at the end of the quay, where you'd look out for a ferry."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Ferry's In"
W, H = 30, 30; P1 = K.P1
MOVED = {(22, 15): (26, 13), (21, 10): (22, 15), (15, 13): (6, 14)}                       # in this order: one goes where another was
A = lambda *p: Canvas(W, H, '.').area('#', *p); R = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1)); d = Canvas(W, H, '#')
room = A((5, 9), (7, 6), (10, 4), (20, 4), (24, 6), (27, 7), (28, 10), (28, 15), (26, 17), (22, 17), (22, 24), (17, 25), (17, 27), (14, 27), (14, 25), (8, 24), (8, 17), (5, 16), (4, 14))
way = A((-1, 8), (2, 8), (2, 12), (-1, 12))                                                            # the end of the channel it came up, the far side of the crust
d.g[room | way] = '.'; floor = d.g == '.'
d.area('~', (4, 9), (7, 6), (10, 4), (20, 4), (24, 6), (27, 7), (28, 10), (28, 13), (4, 13), on='.'); d.area('~', (-1, 8), (2, 8), (2, 12), (-1, 12), on='.')
h = Sketch(W, H, 57, rock('sand'), "0-29| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='sand', shade='e', hedge='dry', ground=[[P1('S_f1'), P1('S_f0')], [P1('S_f3'), P1('S_f1')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('E_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 14 + i, 26, P1('st_sand%d' % i)) for i in range(3)] + [(z, x, 27, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the quay, the ship, and the gangway
h.planks(5, 13, 26, 15, 'pier'); h.planks(13, 12, 14, 12, 'pier'); P(('ap_ship', 9, 8))
# ---- the queue: in by the bottom, along, back, along
T('lm_bars_l', (8, 21), (10, 19), (8, 17)); T('lm_bars_m', *[(x, 21) for x in range(9, 19)], *[(x, 19) for x in range(11, 21)], *[(x, 17) for x in range(9, 19)]); T('lm_bars_r', (19, 21), (21, 19), (19, 17))
# ---- what you have on a quay
P(('hb_posts2', 8, 11), ('hb_posts3', 18, 11), ('pf_wlamp', 7, 12), ('pf_wlamp', 17, 12), ('pf_wlamp', 23, 12), ('lm_kiosk', 23, 15), ('lm_news', 21, 13), ('hb_crates4', 8, 14), ('hb_barrel2', 5, 12), ('pf_logbench', 10, 23), ('pf_logbench', 18, 23), ('cs_wrock0', 22, 8), ('cs_wrock2', 24, 10), ('cs_wrock1', 7, 9), ('hb_boat4', 20, 6)); T('hb_rope', (9, 13), (18, 13)); T('hb_buoy', (12, 13), (15, 13))
T('S_rubble0', (20, 23), (6, 16)); T('S_rubble1', (11, 22), (26, 16))
L('GOLETT', 19, 16, face='right', why="will need to see your ticket.  Has needed to since Thursday")
L('NUMEL', 11, 15, face='down', why="carries the bags.  Hasn't seen a bag")
L('FLAAFFY', 27, 14, face='up', why="does the lamp at the end, so they can find the way in")
L('DRIFLOON', 12, 12, 'flies', [(12, 12)], face='down', why="tied to the rail, for the look of it"); L('DRIFLOON', 15, 12, 'flies', [(15, 12)], face='down', why="the same, other side")
L('SLOWPOKE', 15, 10, 'flies', [(15, 10)], face='right', turns=False, why="got on.  Did think it was quiet")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
