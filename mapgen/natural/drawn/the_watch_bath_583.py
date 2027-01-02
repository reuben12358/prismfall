"""The Watch Bath (583): the hole beside the frozen fall at the head of Frostwick Pass, with the lantern by the door.
What it is: the watch on the pass have stood in that wind every night for three hundred years, and this is what they did about it.  There's a heap of stones, and something to keep it hot; there's a bench; and when you can't bear it any
more there's a pool of snowmelt next door, and you go in that.
What made it: soldiers, with spades, so it's square where they could be bothered.  The pool they didn't make.  It's the foot of the fall you walked past outside, and this is the back of it.
The big thing: the two of them side by side, the hottest room in Isenmar and the coldest water, and twelve steps between.
Who's here: the watch's Houndoom, who breathes on the stones, and is the only one allowed to.  A Cubchoo on the bench whose nose has stopped running, for the first time ever.  A Stantler who won't be moved.  A Buneary who did the
pool, and is sorry.  And at the inner door a Bergmite, who was told he'd like it.
0 the bath, 1 the pool.
Wants: a thick white fog on this map in the game (fog: opacity 90 or so), because there's no steam in the kit any more.
Where things are: one's under the bench, where things go; one's on the far side of the pool, so you have to walk round it; the thunderstone's with the coats, and somebody'll want it back."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Watch Bath"
W, H = 38, 34; P1 = K.P1
MOVED = {(8, 6): (6, 18), (30, 10): (33, 13), (25, 8): (22, 24)}
d = Canvas(W, H, '#'); R = lambda ch, *p, **k: d.area(ch, *p, **k); box = lambda ch, x0, y0, x1, y1: d.g.__setitem__((slice(y0, y1 + 1), slice(x0, x1 + 1)), ch)
box('.', 5, 12, 15, 20); box('.', 16, 17, 17, 19)                                                     # the bath, and its door
box('.', 18, 15, 23, 25); box('.', 18, 26, 20, 30)                                                    # where you leave your coat; and the way in
R('.', (22, 9), (26, 8), (34, 8), (35, 10), (35, 16), (32, 19), (26, 19), (24, 17), (24, 15), (22, 14))    # round the pool, which nobody squared
d.area('~', (26, 8), (32, 8), (33, 10), (33, 12), (31, 15), (28, 16), (26, 14), (25, 11))
floor = d.g != '#'
R('_', (22, 9), (26, 8), (26, 10), (24, 12), (22, 13), on='.'); R('_', (32, 8), (35, 8), (35, 12), (33, 11), on='.')       # the cold end
h = Dyed(W, H, 57, rock('grey'), "0-33| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'wf_s')], steps='grey', shade='n', hedge='snow', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = 3
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 30, P1('st_grey%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
h.planks(5, 12, 15, 20)
P = lambda *t: [h.put(*q) for q in t]; T = lambda n, *at: h.tile(n, *at); L = h.life; G = rock('slate')
P(('fw_fall', 27, 4))
# ---- the stones, in the corner, and the bench round from them to the door
for a, b in ((5, 12), (8, 12), (5, 15)):
    for i, t in enumerate(G['big']): T(t, (a + i % 2, b + i // 2))
T(G['heap'][1], (7, 14), (5, 14)); T(G['heap'][0], (6, 14)); P(('fw_brazier', 7, 12),)
P(('hb_plank', 10, 12), ('pf_logbench', 14, 12), ('hb_barrel2', 15, 14), ('hb_plank', 7, 20), ('gl_lamp', 14, 18)); T('hb_keg', (11, 14))
# ---- coats, pikes, and whose it is
P(('mn_coat', 18, 21), ('mn_coat', 18, 23), ('wr_rack', 23, 20), ('fw_ban_i', 22, 15), ('pf_logbench', 21, 23)); T('hb_rope', (23, 25)); T('wr_sacks', (22, 25))
# ---- wet feet, there and back
T('fw_tracks1', (25, 17), (23, 18), (21, 17), (19, 18), (27, 18))
P(('pf_stonebench', 32, 17), ('cr_clear_e', 34, 8), ('cr_clear_e', 23, 9), ('L_stal', 35, 10), ('pf_wlamp', 25, 16))
T('cr_clear_c', (22, 11), (33, 9)); T('S_rock1', (35, 15), (22, 13), (20, 25)); T('S_rubble0', (34, 16), (18, 26), (30, 18)); T('S_rubble1', (20, 28), (23, 15))
L('HOUNDOOM', 8, 15, face='left', why="the watch's.  Breathes on the stones when they go dull.  Nobody else is allowed to, after last time")
L('CUBCHOO', 11, 12, 'flies', [(11, 12)], face='down', why="on the bench, feet not touching the floor.  Its nose has stopped running for the first time ever, and it doesn't know what to do with its hands")
L('DELIBIRD', 14, 12, 'flies', [(14, 12)], face='down', why="came in to deliver something and was told to shut the door")
L('STANTLER', 12, 17, 'sleeps', face='left', why="came in out of the wind on Tuesday")
L('BERGMITE', 19, 19, face='left', why="was told he'd like it.  Has got as far as the door, and there's already a puddle")
L('BUNEARY', 28, 17, face='down', why="did the pool.  It was a dare")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
