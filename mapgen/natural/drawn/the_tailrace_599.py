"""The Tailrace (599): the hole in the floor of the Voltaic Sluiceworks, on the east side.
What it is: the way the water went out.  It came down off the dam, through the wheels, and away down here, and it hasn't since AF 291.
What made it: the company, with a boring machine and a great deal of stone.  One long bend, and then the other way, as smooth as a pipe, with a kerb.
The big thing: the two wheels, stopped, at the top of it; and the last of the water, lying down the middle in puddles, each one smaller than the one above, and each one with a light in it.
Who's here: Tadbulb, one to a puddle, and it went by size.  Then one of them went and grew up.  A Trubbish and a Grimer on the outside of the bend, where everything that floats fetched up.  And a Hoothoot on the gate, which is waiting
for the water to come back, because it liked the noise.
0 the race, 2 the gate-keeper's landing.
Where things are: the ball's in the rubbish on the bend; the candy's in the gate-keeper's box; the stone's behind the wheels, where the water threw it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Tailrace"
W, H = 30, 30; P1 = K.P1
MOVED = {(10, 7): (7, 18), (18, 8): (26, 9), (22, 11): (8, 8)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); d = Canvas(W, H, '#')
race = A((7, 7), (20, 7), (20, 12), (18, 14), (16, 15), (6, 15), (6, 11), (7, 11)) | S(9, (11, 15), (9.6, 17), (10.6, 20)) | S(8, (10.6, 20), (14, 22)) | A((13, 22), (18, 22), (18, 25), (13, 25))
land = A((16, 3), (27, 3), (28, 5), (28, 11), (22, 11), (22, 7), (16, 7))
d.g[race | land] = '.'; d.g[25:27, 14:17] = '.'; floor = d.g != '#'
side = ND.distance_transform_cdt(np.pad(race, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; d.g[race & (side <= 2) & floor & (np.arange(H)[:, None] > 9)] = '_'                # the kerb: a path down either side of it, for the man with the rake
for p in (((9, 9), (17, 9), (17, 12), (15, 13), (9, 13)), ((10, 15), (14, 15), (14, 17), (11, 17), (10, 16.6)), ((8, 19), (11, 19), (11, 21), (8, 21)), ((12, 21), (14, 21), (14, 23), (12, 23))): d.area('~', *p, on='.')
d.g[25:27, 14:17] = '_'
h = Dyed(W, H, 57, rock('night'), "0-29| 0", d.text(), {}, water=('auto', 'Sea Cave', 'pf'), roads=[('street', 'slate')], steps='night', shade='n', hedge='night', ground=[[P1('L_f0'), P1('L_f1')], [P1('L_f3'), P1('L_f2')]], ease=False)
gap = lambda m: ND.distance_transform_cdt(~np.pad(m, 1), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, np.where(land, 2, 0), np.minimum(np.minimum(gap(land & floor) + 2, gap(race & floor)), 4)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.flight(18, 5, 2, 2, 'night')
P(('eb_wheel0', 10, 7), ('eb_wheel1', 13, 7))
# ---- the gate-keeper's landing: the wheel you turned to let it out, his box, his stove, and a bench to watch it from
P(('eb_intake', 23, 4), ('hb_tables', 25, 7), ('pf_logbench', 22, 9), ('pf_sigpole', 21, 4), ('lm_arclamp_off', 16, 3)); T('cv_sluice_hi', (22, 5)); T('hb_rope', (27, 9)); T('hb_keg', (27, 7)); T('cv_lever_l', (21, 6))
# ---- the outside of the bend, where everything that floats fetched up
P(('nt_log', 6, 17), ('hb_cask', 6, 18), ('lm_arclamp_off', 18, 10)); T('lm_junk0', (7, 15)); T('lm_junk3', (6, 16)); T('lm_junk2', (8, 16), (7, 21)); T('cs_wrack0', (9, 18), (13, 18)); T('cs_wrack1', (11, 20), (9, 14)); T('cs_wrack2', (15, 21), (14, 14))
T('L_rubble0', (8, 10), (10, 22), (17, 7)); T('L_rubble1', (16, 14), (11, 18), (20, 9)); T('L_rock1', (18, 8), (16, 23)); P(('L_stal', 7, 8),)
L('TADBULB', 14, 11, 'swims', [(11, 11)], face='left', why="got here last and got the best one, and it's still trying to work out how")
L('TADBULB', 12, 15, 'swims', [(11, 15)], face='down', why="second biggest"); L('TADBULB', 9, 20, 'swims', [(9, 19)], face='down', why="third.  Can touch both sides")
L('BELLIBOLT', 13, 21, 'swims', [(13, 22)], face='down', turns=False, why="has the smallest.  It fitted when he moved in")
L('TRUBBISH', 10, 17, 'grazes', face='down', why="is sorting it.  It's been sorting it since 291"); L('GRIMER', 13, 19, face='right', why="floated down with the last of the water and is still very slightly moving")
L('HOOTHOOT', 16, 3, 'flies', [(16, 3)], face='down', why="liked the noise.  Is waiting for it to come back on")
L('PHANTUMP', 18, 9, face='left', why="looks at the wheels.  Used to be one of their trees")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
