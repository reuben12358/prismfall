"""Every Little Helps (793): the hole in the face by the fall, at the far west end of the Jawbone Ridge.  This is the corner, where the top of the mouth meets the bottom.
What it is: the hinge.  If it ever shuts, that's the road gone, and whoever's on it.  So everybody who goes through brings something to prop it open with.
What made it: whatever it was that owned the jaw.  It's high at the one end and it comes down to nothing at the other.
The big thing: the props.  There's been a road here a long time, so there's all sorts: pillars somebody had the money for, a street lamp, a statue, pit timber, a stack of crates, a bollard, a barrel.  They get shorter all the way in.
Who's here: whoever thought that standing still was the least they could do.  A Steelix, bolt upright.  A Garganacl, who's that shape anyway.  Two Graveler, one on the other.  A Donphan, who does the middle.  And right at the thin end, where
there's only an inch in it, a Phanpy, pushing as hard as it can.
0 all of it.
Where things are: the candy's at the thin end, behind the Phanpy; the ether's at the foot of the statue; the seed's in with what people have left by the door, for anybody who forgot to bring one."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Every Little Helps"
W, H = 30, 30; P1 = K.P1
MOVED = {(6, 7): (3, 15), (9, 10): (15, 13), (12, 7): (17, 21)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 14), (7, 12), (11, 11), (12, 9), (18, 8), (20, 6), (28, 5), (29, 10), (28, 15), (29, 18), (26, 21), (20, 22), (17, 23), (17, 27), (14, 27), (14, 22), (9, 19), (6, 17), (2, 17))
d.g[room] = '.'; floor = room
d.area('_', (11, 14), (18, 13), (25, 14), (26, 18), (19, 19), (17, 21), (17, 25), (14, 25), (14, 19), (10, 16.6), on='.')
h = Sketch(W, H, 57, rock('bone'), "0-29| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='bone', shade='e', hedge='char', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[19:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 26, P1('st_bone%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the back row, tallest first
P(('pillar_black', 24, 5), ('stt_tower_round', 20, 6), ('pillar_clay', 18, 8), ('lm_arclamp', 16, 9), ('lm_statue', 13, 9), ('stw_post_square', 11, 10), ('cv_post', 9, 11), ('hb_post1', 8, 12)); T('lm_bollard', (6, 13)); T('hb_keg', (5, 13)); T('nt_rocks_s0', (4, 14))
# ---- the front row, the same
P(('pillar_clay', 27, 12), ('pillar_clay', 22, 13), ('lm_pillar', 19, 15), ('sh_crates', 16, 15), ('mn_bust', 13, 16), ('cv_post', 11, 15), ('hb_barrel', 9, 15)); T('hb_bollard0', (8, 16)); T('lm_junk0', (6, 16)); T('nt_rocks_s1', (4, 16))
# ---- what people have left by the door
P(('nt_log', 18, 21), ('hb_plank', 19, 20), ('fw_wood', 21, 21)); T('hb_rope', (20, 21)) ; T('S_rubble0', (3, 16), (24, 20), (12, 13)); T('S_rubble1', (7, 14), (26, 11), (15, 23)); T('nt_rocks_s2', (2, 14), (25, 19)); P(('x_boulder_salt', 26, 18),)
T('tg_straw', (22, 7), (23, 6), (23, 7), (27, 6), (28, 6), (28, 7), (28, 8), (27, 18), (28, 17), (27, 19), (23, 21), (24, 21))
L('STEELIX', 25, 16, face='down', turns=False, why="bolt upright, with its head against the roof.  Hasn't been able to look anybody in the face since the autumn")
L('GARGANACL', 20, 19, face='down', turns=False, why="is that shape anyway")
L('GRAVELER', 15, 17, face='down', why="on the bottom"); L('GRAVELER', 15, 16, 'flies', [(15, 16)], face='down', why="on the top.  They swap on Sundays") 
L('DONPHAN', 10, 14, face='left', why="does the middle, and walks it twice a day to see it's still there"); L('PHANPY', 4, 15, face='left', turns=False, why="pushing as hard as it can, where there's only an inch in it.  It's quite sure that it's the only thing holding this up")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
