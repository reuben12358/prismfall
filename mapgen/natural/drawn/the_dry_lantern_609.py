"""The Dry Lantern (609), off the Rib Road.
What it is: the drivers' cistern.  The water's gone down, and every lot of drivers has cut the stair one flight deeper after it.  There's a queue for what's left.
What made it: people, with chisels, three times.  The first flight's wide and square and somebody was proud of it.  The second's half as wide.  The last is two people wide and not straight, and was done in a hurry by thirsty men.
Since: everything that lives up on the road has found it.  They queue.
Who's here: a Klawf at the water, taking its time.  Behind it, waiting, in the order they came: a Silicobra, a Sandshrew and a Rockruff, and the Rockruff can't stand still.  Under the wall by the door, where the lanterns stand, a
Flaaffy asleep with its tail alight: the drivers' rule is leave one lantern dry for the next man, and it's counted as one.
Where things are: the candy at the far end of the top landing, past the stair, where you'd only go to look.  The scale on the first bottom, that was under water when it was dropped.  The seed on the damp by the water: the one place a seed would try.
3 the floor you come in on, 2 and 1 the old bottoms, 0 the water."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Dry Lantern"
MOVED = {(11, 6): (24, 7), (27, 6): (23, 12), (7, 12): (20, 21)}
W, H = 38, 34; P1 = K.P1; C = lambda: Canvas(W, H, '.')
d = C()
d.area('~', (16, 20), (18, 20), (18, 22), (16, 22))
# ---- damp, as far as it still gets
d.area('_', (16, 19), (20, 19), (21, 21), (19, 22), (16, 22), off='~')
# ---- where feet have gone, six hundred years of them: in at the door, round by the west, to the head of the stair
d.area('=', (18, 26), (21, 26), (21, 31), (18, 31)); d.area('=', (11, 25), (20, 25), (20, 27), (11, 27)); d.area('=', (11, 8), (13, 8), (13, 26), (11, 26)); d.area('=', (11, 7), (22, 7), (22, 9), (11, 9))
h = Dyed(W, H, 57, rock('sand'), "0-33| 5", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'cs_wet_'), ('patch', 'E_floorpatch_')], steps='sand', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]], ease=False)
box = lambda x0, y0, x1, y1: C().area('#', (x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
# ---- the floor you come in on: the door, the landing with the stone and the lantern shelf, the way round by the west side, and the top of the stair
top = box(18, 28, 20, 30) | box(14, 24, 24, 28) | box(10, 9, 12, 26) | box(10, 24, 14, 26) | box(10, 6, 25, 9)
# ---- the first bottom: wide, square, and somebody was proud of it
first = box(15, 10, 24, 14)
# ---- the second: half as wide, and over to one side, where the rock was softer
second = box(19, 15, 23, 18)
# ---- the last: two people wide at the step, and not straight
last = C().area('#', (16, 19), (21, 19), (21, 21), (19.4, 22), (16, 22))
floor = top | first | second | last
h.ht[:] = 5; h.ht[top] = 3; h.ht[first] = 2; h.ht[second] = 1; h.ht[last] = 0
# ---- the back wall's the high one
h.ht[C().area('#', (8, 0), (28, 0), (28, 3), (22, 4), (12, 3.4), (8, 4))] = 7
h.settle(); h.ridges = True; h.rocky = ~floor; h.wet &= h.ht == 0
h.flight(16, 9, 6, 1, 'sand'); h.flight(20, 14, 3, 1, 'sand'); h.flight(19, 18, 2, 1, 'sand')
# ---- past the wall it's the hill, and dark
far = ND.distance_transform_cdt(~floor, 'chessboard')
for y, x in np.argwhere(far > 2): h.raws += [(0, int(x), int(y), P1('E_m%d%s' % (min(3, (far[y, x] - 3) // 2), 'ab'[int((x * 5 + y * 3) % 7 < 2)]))), (1, int(x), int(y), 0), (2, int(x), int(y), themes.SEAL)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- by the door: the stone with the drivers' mark on it, and the lanterns against the wall
P(('pf_roadstone', 17, 27), ('cv_lamp_off', 23, 23), ('cv_lamp_off', 24, 23))
# ---- what the water's left behind it on the way down: a rope that doesn't reach any more, the troughs at the top that it used to fill, what people threw in for luck, a bucket, and the picks of the last lot
T('hb_rope', (15, 8)); T('mn_trough_l', (17, 6), (23, 6)); T('mn_trough_r', (18, 6)); T('hb_glint0', (17, 11), (21, 13)); T('hb_glint1', (19, 12), (16, 13)); T('hb_keg', (23, 15)); T('cv_tools', (22, 18))
L = h.life
L('KLAWF', 18, 21, 'stands', face='left', turns=False, why='at the water, taking its time')
L('SILICOBRA', 18, 20, 'stands', face='left', turns=False, why='next')
L('SANDSHREW', 22, 17, 'stands', face='down', turns=False, why='after the snake.  Keeping its place')
L('ROCKRUFF', 18, 12, 'walks', path=[(17, 12)], face='right', why="last, and can't stand still")
L('FLAAFFY', 22, 25, 'sleeps', face='down', why='asleep beside the lanterns with its tail alight.  The rule is leave one lantern dry, and the drivers count it as one')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
