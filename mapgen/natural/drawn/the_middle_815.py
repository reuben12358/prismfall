"""The Middle (815): the mouth in the corner by the Durant, on the north gallery of the Darkglass Mine.
What it is: an Onix made this.  It went through here before there was a mine, or a road, or anybody, and it hasn't finished going.
The big thing: it comes out of the wall, every stone of it as big as a cart, goes right across the cave, turns round, comes all the way back and goes out through the wall again.  That's the middle.  Nobody's seen the front.  There was a
man used to say he'd seen the back.
What's happened since: it moves a yard or so most winters, and everybody gets up and shifts over.
Who's here: an Onix, a small one, who's been waiting by the hole it comes out of.  He thinks it might be his dad.  Two Durant who use it for a road.  A Crustle who's had its eye on the fourth one along.  And a Sableye, who went round the other
side in March for something, and it moved.  The company ran a line through here once.  There's a tub each side of it.
0 all of it.
Where things are: the candy's along the back, by the little one; the ether's in the crook of the bend; the sunstone's been under it, and it's only just come out the other side."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Middle"
W, H = 34, 34; P1 = K.P1
MOVED = {(10, 7): (9, 6), (10, 16): (28, 12), (14, 18): (11, 21)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((4, 6), (8, 5), (19, 5), (21, 4), (27, 4), (29, 6), (31, 9), (31, 15), (29, 17), (29, 21), (27, 23), (23, 24), (21, 27), (19, 28), (19, 31), (16, 31), (16, 27), (12, 26), (9, 27), (6, 26), (6, 21), (4, 19), (3, 13), (3, 8))
# ---- it.  Every stone of it, by its top left corner, from where it comes in to where it goes out
STONES = ((-1, 8), (3, 9), (7, 8), (11, 9), (15, 8), (19, 9), (23, 11), (21, 15), (17, 16), (13, 15), (9, 16), (6, 19), (2, 21), (-1, 24))
worm = np.zeros((H, W), bool)
for x, y in STONES: worm[max(0, y):y + 4, max(0, x):x + 4] = True
floor = room & ~worm; d.g[floor] = '.'
d.run('_', 6, (3, 11), (12, 11), (21, 11), (26, 13), (23, 18), (15, 18), (9, 19), (5, 23), on='.')                          # the last yard it moved
RING = (('nw', 'n', 'n', 'ne'), ('w', 'nw', 'ne', 'e'), ('w', 'sw', 'se', 'e'), ('sw', 's', 's', 'se'))                                      # one stone: a shoulder all round, and a top to it
class Laid(Dyed):
    """one long thing that lies over the floor and through the wall, a stone at a time, every stone with its own edge"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); F = rock('grey')['rock']
        for x, y in STONES:
            for j in range(4):
                for i in range(4):
                    a, b = x + i, y + j
                    if not (0 <= a < self.W and 0 <= b < self.H): continue
                    L[0, b, a] = F['c'] if 0 < i < 3 and 0 < j < 3 else self.ground[b % 2][a % 2]; L[1, b, a] = F[RING[j][i]]
        return R, fl
h = Laid(W, H, 57, rock('rust'), "0-33| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='rust', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
h.it = worm; solid = ~(room | worm); h.roads = [(k, m & floor) for k, m in h.roads]
far = ND.distance_transform_cdt(np.pad(~(room | worm), 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(solid, np.minimum(far, 3), 0); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(solid & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
    for y, x in np.argwhere(worm & (L[2] == 0)): L[2, y, x] = 505                                              # you can't climb on it.  Try it and see
h.late = late
h.raws += [(1, 16 + i, 30, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- the line they laid through here one good winter; and where it's had to stop
T('cv_rail_v', *[(17, y) for y in (29, 28, 27, 26, 25, 24, 23, 22, 21, 14, 13, 12, 7, 6)]); T('cv_rail_end', (17, 5)); T('cv_cart', (17, 21), (17, 6))
P(('cv_frame', 16, 24), ('cv_lamp_on', 14, 25), ('cv_lamp_off', 22, 4), ('cv_lamp_off', 20, 21)); T('mn_rafter', (20, 20), (14, 13), (19, 14)); T('cv_tools', (19, 23)); P(('cv_post', 28, 15), ('hb_boxes', 24, 4))
# ---- what it's brought down, one winter and another
T('L_rubble0', (11, 6), (20, 13), (25, 20), (10, 22), (28, 8)); T('L_rubble1', (21, 7), (8, 24), (12, 13), (26, 17), (29, 12)); T('L_rock0', (27, 11), (12, 21), (9, 25)); T('L_rock1', (22, 21), (14, 6), (6, 14)); P(('L_stal', 30, 8), ('L_stal', 7, 24))
cr('grey', ('t', 27, 6), ('e', 30, 14), ('c', 28, 20), ('c', 11, 5), ('e', 12, 25), ('c', 25, 22), ('t', 5, 16), ('c', 4, 14))
L('ONIX', 5, 7, face='left', why="is waiting for the front.  He thinks it might be his dad")
L('DURANT', 13, 10, 'flies', [(22, 10), (25, 13), (15, 17), (25, 13)], face='right', why="it's a good road, once you're up"); L('DURANT', 21, 16, 'flies', [(11, 17), (25, 13), (17, 10), (25, 13)], face='left', why="the same, going home")
L('CRUSTLE', 15, 20, face='up', why="has had its eye on that one for a while.  South facing.  It'd want carrying")
L('SABLEYE', 11, 14, face='down', why="went round the other side in March, for something, and it moved")
L('BOLDORE', 24, 7, face='down', why="says you can hear it breathe if you put your ear to it.  It has its ear to the wrong wall")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
