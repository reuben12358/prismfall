"""The Wired Wood (741).  The idea: two things cross here and neither looks at the other.  The wires go dead straight, north to south and west to east, a pylon every nine paces down a lane cut
one tree wide; the stream and the road go the way water and feet do.  Up on its bank there's an orchard planted in rows, half of it for bees and half for bees made of brass.  Where the current
passes the grass has gone violet, and only there.  0 the stream's side, 4 the orchard.

Who lives here: half of it runs on the wire, and the other half steps over it.
The small places: the gap in the west line, where the cable's down and three Charjabug have lined up end to end and are doing its job; the orchard, blossom on the one hand and copper on the other
with a glasshouse between them and a Vespiquen who won't say which bees are hers; the picnic, on the wrong stump; and the big stump by the road, which is a house."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(80, 84, '#'); R = lambda *p: d.area('.', *p)
# ---- in from Verdigris, and the first meeting of road and wire
R((-2, 13), (6, 11), (16, 11), (24, 12), (32, 17), (40, 18), (47, 20), (47, 27), (38, 28), (30, 27), (22, 24), (12, 23), (6, 26), (-2, 26)); R((22, 26), (31, 27), (34, 34), (42, 34), (44, 40), (40, 44), (26, 43), (22, 36))
# ---- the orchard's bank
R((50, 11), (55, 10), (57, 15), (67, 15), (68, 10), (74, 11), (74, 25), (64, 28), (62, 38), (55, 38), (54, 28), (49, 26))
# ---- the hollow in the west, and the wood's middle
R((9, 45), (18, 42), (28, 43), (40, 42), (52, 40), (62, 40), (72, 38), (77, 43), (75, 50), (64, 51), (52, 50), (44, 52), (44, 58), (38, 64), (32, 60), (32, 52), (24, 52), (24, 60), (20, 65), (10, 62), (8, 54)); R((38, 58), (48, 60), (60, 60), (62, 65), (52, 68), (40, 66))
# ---- south
R((22, 66), (34, 66), (42, 70), (45, 76), (43, 86), (32, 86), (31, 78), (24, 74))
# ---- the lanes: cut, not grown
d.g[0:80, 33:35] = np.where(d.g[0:80, 33:35] == '#', '.', d.g[0:80, 33:35]); d.g[47:50, 0:80] = np.where(d.g[47:50, 0:80] == '#', '.', d.g[47:50, 0:80])
# ---- the stream, with a pool in it where it turns
d.run('~', 3, (83, 28), (74, 31), (66, 33), (58, 36), (50, 36), (49, 40), (50, 47), (54, 53), (54, 57), (46, 61), (36, 65), (26, 67), (16, 66), (8, 69), (-3, 70), off=''); d.area('~', (44, 34), (52, 32), (58, 35), (57, 41), (50, 43), (45, 41))
# ---- the road
d.run('_', 4, (-3, 18), (8, 18), (18, 18), (26, 21), (28, 28), (27, 36), (24, 42), (21, 48), (21, 55), (25, 61), (30, 68), (36, 74), (38, 80), (38, 87), off='~'); d.run('_', 2, (27, 36), (38, 38), (46, 45), (56, 44), (70, 46), off='~'); d.run('_', 2, (58, 44), (59, 36), (60, 30), (60, 25), (63, 23), (63, 20), off='~'); d.run('_', 2, (37, 73), (42, 68), (48, 65), (58, 65), off='~')
# ---- what grows.  Violet along the wires
G = lambda k, *p: d.area(k, *p, on='.')
G('v', (31, 17), (37, 16), (42, 18), (44, 21), (38, 22), (31, 21)); G('v', (31, 24), (36, 23), (38, 26), (35, 34), (31, 32)); G('v', (30, 39), (36, 40), (40, 43), (30, 44)); G('v', (35, 47), (43, 47), (44, 52), (41, 56), (39, 60), (35, 55)); G('v', (10, 46), (18, 46), (18, 51), (11, 52)); G('v', (24, 50), (32, 50), (32, 53), (27, 54)); G('v', (62, 47), (76, 48), (74, 50), (64, 51))
G('"', (0, 12), (8, 11), (15, 12), (12, 15), (0, 15)); G('"', (0, 22), (8, 21), (17, 22), (24, 26), (14, 24), (6, 26), (0, 26)); G('"', (22, 27), (25, 28), (25, 38), (22, 36)); G('"', (9, 54), (14, 52), (19, 56), (17, 60), (11, 62)); G('"', (23, 69), (28, 70), (32, 76), (27, 75)); G('"', (39, 71), (44, 74), (44, 82), (41, 82)); G('"', (31, 78), (35, 80), (35, 84), (32, 84)); G('"', (50, 49), (60, 48), (61, 50), (54, 51))
G('l', (39, 24), (46, 23), (46, 27), (40, 28)); G('l', (38, 34), (42, 34), (43, 38), (40, 37)); G('l', (61, 40), (70, 39), (75, 42), (70, 43), (62, 42)); G('l', (40, 60), (47, 60), (60, 60), (61, 62), (48, 62), (42, 62))
G('g', (50, 21), (56, 22), (58, 27), (50, 26)); G('g', (66, 22), (74, 21), (74, 24), (66, 27))
COVER = d.text()
KEY = dict(v='tg_violet', g='tg_gold', l='tg_lime')
h = Sketch(80, 84, 53, rock('slate'), "0-83| 0", COVER, KEY, wood=['nt_teal_a', 'nt_teal_b', 'nt_teal_a'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate')
mass(h, 0, 4, (45, -4), (84, -4), (84, 25), (76, 29), (66, 31), (52, 31), (46, 28), (43, 20), (43, 6)); mass(h, 0, 3, (-4, -4), (18, -4), (16, 5), (8, 8), (-4, 9))
h.ridges = True; h.settle(); h.wet &= h.ht == 0
h.flight(59, 27, 2, 4, 'slate'); h.planks(23, 63, 30, 69, 'pier'); h.planks(46, 43, 53, 45, 'pier'); h.planks(58, 32, 61, 38, 'pier'); h.planks(49, 49, 53, 49, 'pier')
# ---- the wires.  One line down, one line across; a cable on the ground from foot to foot, over the road, and over the water on a plank that everybody uses
DOWN = (1, 10, 19, 28, 37, 46, 55); ACROSS = (3, 12, 24, 42, 54, 66, 74)
for y in DOWN: h.put('lm_pylon', 33, y)
for x in ACROSS: h.put('lm_pylon', x, 46)
CV, CH = K.P1('lm_cable_v'), K.P1('lm_cable_h'); down = [y for y in range(0, 63) if not any(a <= y < a + 4 for a in DOWN)]
h.raws += [(2, 33, y, CV) for y in down]; h.raws += [(2, x, 49, CH) for x in range(80) if x not in (28, 29, 30) and not any(a <= x < a + 2 for a in (*ACROSS, 33))]
def ivy(*at):
    for x, y in at: h.put('mn_ivy0', x, y, 99); h.put('mn_ivy1', x + 1, y + 1, 99)
ivy((33, 20), (33, 29), (42, 47), (54, 47), (12, 47), (33, 11))                                         # the wood's side of the argument
def tree(x, y): h.tree('nt_teal_a', x, y)
# ---- the orchard: blossom in rows to the left, copper in rows to the right, and the glasshouse with its back to the wood in between
h.put('lb_arcade', 56, 16)
for x, y in ((50, 13), (53, 13), (50, 17), (53, 17), (50, 21)): h.tree('nt_blossom', x, y)
for x, y in ((68, 12), (71, 12), (68, 16), (71, 16), (71, 20)): h.tree('x_tree_rust', x, y)
h.tile('hb_keg', (53, 25), (54, 25), (55, 25)); h.tile('lm_junction_on', (67, 23), (68, 24)); h.tile('lm_gearbox', (70, 24))      # hives, of both sorts
for n, x, y in (('pf_signpost', 52, 23), ('pf_stonebench', 57, 22), ('lm_gen', 72, 22), ('hb_barrel2', 55, 20)): h.put(n, x, y)
# ---- the picnic: a cloth, a basket, and the stump you shouldn't sit on
for i, t in enumerate(('nw', 'n', 'ne')): h.tile('mn_rugR_' + t, (19 + i, 13))
for i, t in enumerate(('sw', 's', 'se')): h.tile('mn_rugR_' + t, (19 + i, 14))
h.put('nt_stump', 23, 13); h.tile('lm_junk0', (21, 13)); h.tile('lm_junction_on', (25, 14))
# ---- the box-hunter's boxes, by the wire, open
h.tile('lm_junction', (36, 34), (40, 33)); h.tile('lm_junction_on', (38, 33)); h.tile('lm_splice', (35, 30))
# ---- the clamp that's come loose, and what somebody left there to mend it with
for n, x, y in (('gw_spool', 40, 20), ('cv_tools', 42, 20), ('gw_spool', 30, 47), ('hb_boxes', 67, 42), ('cv_tools', 71, 42)): h.put(n, x, y)
# ---- the big stump, which is let: a door on the road side, washing out, a bed of something green
for n, x, y in (('nt_stump_big', 11, 53), ('pf_p_laundry', 14, 54), ('nt_log', 9, 58), ('hb_keg', 10, 57)): h.put(n, x, y)
h.tile(5638, (14, 57)); h.tile(4939, (15, 57)); h.tile(5630, (14, 58)); h.tile(5639, (15, 58))
# ---- signs and lamps: where the ways part, and at the bridges
for n, x, y in (('pf_signpost', 6, 15), ('pf_signpost', 34, 78), ('pf_wlamp', 31, 34), ('pf_wlamp', 22, 60), ('pf_wlamp', 31, 70), ('pf_wlamp', 45, 40), ('pf_wlamp', 62, 37), ('hb_boat1', 55, 34)): h.put(n, x, y)
for n, x, y in (('nt_reed1', 46, 37), ('nt_reed1', 47, 38), ('nt_reed1', 56, 40), ('nt_reed1', 55, 55), ('nt_reed1', 35, 64), ('nt_reed1', 36, 64), ('nt_reed1', 12, 66), ('nt_reed1', 70, 31), ('x_boulder_slate', 49, 31), ('x_boulder_slate', 21, 65), ('x_boulder_slate', 64, 33), ('x_boulder_slate', 48, 40), ('x_boulder_slate', 41, 66), ('x_boulder_slate', 50, 57)): h.put(n, x, y)
for x, y in ((3, 12), (12, 12), (39, 18), (41, 25), (22, 33), (36, 30), (15, 60), (17, 49), (29, 52), (41, 54), (37, 57), (64, 41), (72, 40), (56, 49), (56, 60), (25, 72), (42, 77), (29, 41), (10, 23)): tree(x, y)
# ---- who's here
C_ = 'the cable is down between these two posts, and the three of them have closed up nose to tail and are carrying it'
for x in (28, 29, 30): h.life('CHARJABUG', x, 49, 'stands', face='right', why=C_)
L_ = 'comes to the foot of the post to charge up, with its mother across the road'
h.life('SHINX', 32, 39, 'sleeps', why=L_); h.life('LUXIO', 31, 37, 'stands', face='right', why=L_)
B_ = 'on the blossom side'
h.life('COMBEE', 52, 20, 'flies', [(54, 14), (51, 16), (56, 24)], why=B_); h.life('COMBEE', 55, 23, 'flies', [(52, 15), (54, 19), (53, 24)], why=B_); h.life('COMBEE', 63, 22, 'flies', [(60, 23), (53, 20), (55, 25)], why='takes it all back to the queen')
K_ = 'on the copper side: turns on its own axis from tree to tree and does what the others do'
h.life('KLINK', 70, 19, 'flies', [(72, 14), (69, 14), (67, 22)], why=K_); h.life('KLINK', 72, 24, 'flies', [(70, 18), (72, 18), (68, 23)], why=K_)
J_ = 'nests in the warm of the junction box'
h.life('JOLTIK', 40, 34, 'stands', face='up', why=J_); h.life('JOLTIK', 37, 34, 'stands', face='left', why=J_); h.life('JOLTIK', 41, 35, 'bolts', face='left', why=J_)
h.life('DEDENNE', 23, 15, 'stands', face='up', why='has both hands on the stump and its eyes shut'); h.life('GREEDENT', 18, 14, 'bolts', face='right', why='has got as far as the edge of the cloth')
h.life('MAUSHOLD', 14, 56, 'stands', face='down', why='at home'); h.life('TANDEMAUS', 16, 59, 'grazes', why='the two eldest, out to play')
h.life('SAWSBUCK', 38, 53, 'stands', face='left', why='grazes the violet under the wire; its antlers crackle'); h.life('DEERLING', 40, 51, 'grazes', why='with the big one')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
