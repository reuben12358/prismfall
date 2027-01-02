"""The Loser's Bench (686): the hole in the middle of the ring, at the bottom of Grudgestone Quarry.
What it is: where the water off the fall goes.  And there's always been a bench.
What's happened since: whoever wins goes up the steps, and everybody shouts.  Whoever loses comes down here.  Nobody upstairs talks about it, and everybody upstairs has sat on it.
The big thing: one long bench, with its back to the door, and a black pool in front of it, so that you've got something to look at and you needn't look at anybody.
Who's here: a Crabominable, at the far end, who lost.  A Pawmo, who beat it, and has come down to say something, and got this far.  And the Whiscash out of the pool upstairs, who always knows who's going to win.  It comes up, looks, and
goes down again.
0 all of it.
Small places: the hooks where people leave their wraps, the bucket, and the one lamp, which is behind you.
Where things are: the scale's been left on the end of the bench for whoever's next; the candy's round the far side, where you'd walk if you had to walk; the seed's by the water."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Loser's Bench"
W, H = 30, 30; P1 = K.P1
MOVED = {(6, 7): (25, 7), (12, 10): (8, 18), (17, 11): (4, 16)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
d.g[A((3, 14), (5, 10), (5, 7), (20, 7), (20, 6), (26, 6), (27, 8), (27, 14), (25, 16), (25, 22), (21, 23), (17, 23), (17, 27), (14, 27), (14, 22), (6, 22), (3, 20))] = '.'
d.area('~', (5, 7), (20, 7), (23, 9), (24, 12), (22, 15), (16, 16), (9, 15.4), (5, 14)); d.g[0:9, 8:11] = '~'
floor = d.g != '#'
d.area('_', (6, 16), (20, 16), (21, 18), (20, 20), (7, 20), (6, 18), on='.')                            # worn, this side of it
h = Dyed(W, H, 57, rock('grey'), "0-29| 0", d.text(), {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'S_floorpatch_')], steps='grey', shade='n', hedge='ash', ground=[[P1('L_f0'), P1('L_f1')], [P1('L_f3'), P1('L_f2')]], ease=False)
land = floor.copy(); land[:7, 8:11] = False; far = ND.distance_transform_cdt(np.pad(~land, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(land, 0, np.minimum(far, 4 - (np.arange(H)[:, None] > 15))); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~land
h.raws += [(1, 14 + i, 26, P1('st_grey%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the bench
P(*[('pf_stonebench', x, 17) for x in (9, 11, 13, 15, 17)])
# ---- hooks, a bucket, a lamp, and somewhere to put your stick
P(('mn_coat', 5, 19), ('mn_coat', 7, 20), ('hb_barrel2', 22, 17), ('gl_lamp', 20, 20), ('wr_rack', 24, 17)); T('wr_sacks', (21, 18), (4, 20)); T('hb_rope', (23, 20))
T('cs_wrock0', (12, 9), (20, 11)); T('cs_wrock1', (7, 12)); T('cs_wrock2', (15, 8), (16, 13))
T('fw_tracks1', (16, 24), (17, 21), (18, 19)); T('L_rubble0', (25, 13), (12, 21), (4, 18)); T('L_rubble1', (24, 15), (22, 21), (15, 22)); T('L_rock1', (26, 9), (3, 19), (10, 21)); T('L_rock0', (24, 21), (26, 12)); P(('L_stal', 25, 10), ('S_stal', 4, 12), ('S_stal', 23, 6))
L('CRABOMINABLE', 10, 17, 'flies', [(10, 17)], face='up', turns=False, why="lost.  Is looking at the water")
L('PAWMO', 16, 19, face='left', why="won.  Came down to say well fought.  Got this far, and is trying to think how it goes")
L('WHISCASH', 13, 12, 'swims', [(18, 10), (10, 13)], face='down', turns=False, why="always knows who's going to win.  Comes up, looks, and goes down again")
L('SKUNTANK', 25, 14, 'sleeps', face='left', why="lost in the spring.  Likes it down here now")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
