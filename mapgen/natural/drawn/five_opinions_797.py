"""Five Opinions (797): the mouth at the west end of the north gallery, in the Darkglass Mine, with the bones outside it.
What it is: there's something dead in the floor.  The men came down on it driving the drift and dug round it, out of politeness, and when they'd dug all the way round it they stopped.
The big thing: the whole of it, lying on its side from one wall to the other, head, ribs, legs and tail.  Anybody with eyes can see what it is.
What's happened since: some Deino moved in.  A Deino can't see.  It finds out what a thing is by biting it.
Who's here: one's got the tail, and says it's a rope.  One's got the back leg, and says it's a tree.  One's put its head in the eye, and says it's a cave, and quite a nice one.  And there's a Zweilous up on the backbone who's got two
opinions by itself.  That's five.  A Sableye can see perfectly well what it is and isn't going to say.  An Excadrill who did the digging would like to know if it can stop.
0 all of it.
Where things are: the candy's in between two ribs; the ether's in between two more, underneath; the fang's out of its own mouth."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Five Opinions"
W, H = 38, 26; P1 = K.P1
MOVED = {(27, 6): (20, 8), (9, 11): (24, 13), (13, 9): (5, 13)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); d = Canvas(W, H, '#')
room = A((1, 12), (2, 7), (5, 5), (12, 5), (13, 4), (19, 4), (20, 3), (28, 3), (29, 5), (33, 6), (35, 8), (36, 11), (36, 18), (33, 20), (27, 20), (26, 21), (21, 21), (21, 23), (18, 23), (18, 20), (12, 20), (10, 21), (5, 21), (3, 19), (1, 18))
# ---- the animal: the backbone, the ribs, the legs, the tail, and the head, with an eye in it and its mouth open
spine = S(3, (12, 11), (17, 10), (23, 10), (28, 11.4)) | S(2, (28, 12), (30, 13), (32, 14.6))
ribs = S(2, (15, 10), (14, 7)) | S(2, (18, 9), (17.6, 6)) | S(2, (22, 9), (22, 6)) | S(2, (25, 10), (26, 7)) | S(2, (18, 11), (18, 16)) | S(2, (22, 11), (22, 15))
legs = S(2, (27, 12), (27, 15), (29, 17)) | S(2, (14, 12), (14, 15), (12, 17))
head = A((6, 8), (10, 7), (13, 9), (13, 13), (11, 15), (8, 15), (7, 13)) | S(2, (8, 9), (4, 10)) | S(2, (9, 15), (4, 15))
eye = np.zeros((H, W), bool); eye[10:12, 9:11] = True
bone = (spine | ribs | legs | head) & ~eye
floor = room & ~bone; d.g[floor] = '.'
d.area('_', (4, 17), (12, 17), (20, 17), (26, 18), (30, 19), (26, 21), (21, 21), (21, 23), (18, 23), (18, 20), (8, 20), (4, 19), on='.'); d.area('_', (27, 4), (32, 6), (35, 10), (35, 14), (32, 12), (28, 9), on='.')
class Bones(Dyed):
    """what's in the floor lies on it as one thing, in its own colour, with its own edge"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); keep = self.ht, self.bad; m = self.bone
        self.ht = np.where(m, np.minimum(ND.distance_transform_cdt(np.pad(m, 1), 'chessboard')[1:-1, 1:-1], 2), 0); F = rock('bone')['rock']
        for y, x in np.argwhere(m): L[1, y, x] = 0
        for y, x in np.argwhere(self.ht > 1): L[0, y, x] = F['c']
        for (x, y), k in self.roles().items():
            if m[y, x]: L[1, y, x] = F[k]; L[0, y, x] = F['c'] if self.ht[y, x] > 1 else self.ground[y % 2][x % 2]
        self.ht, self.bad = keep; return R, fl
h = Bones(W, H, 57, rock('rust'), "0-25| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='rust', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
h.bone = bone & room; solid = ~room
far = ND.distance_transform_cdt(np.pad(solid, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(solid, np.minimum(far, 3), 0); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(solid & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
    for y, x in np.argwhere(h.bone & (L[2] == 0)): L[2, y, x] = 505                                            # nobody climbs on it
h.late = late
h.raws += [(1, 18 + i, 22, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- what the men left, when they'd got all the way round it and looked at each other
P(('cv_lamp_off', 11, 4), ('cv_lamp_on', 17, 18), ('cv_lamp_on', 22, 18), ('L_stal', 3, 6), ('L_stal', 35, 9)); T('cv_tools', (24, 19)); T('wr_sacks', (25, 19)); T('hb_rope', (23, 19)); P(('hb_crates4', 29, 19),)
T('L_rubble0', (5, 7), (20, 5), (31, 9), (12, 19), (25, 15)); T('L_rubble1', (2, 13), (28, 6), (20, 14), (16, 17), (34, 18)); T('L_rock0', (16, 6), (6, 19)); T('L_rock1', (24, 5), (16, 14)); cr('grey', ('t', 30, 6), ('e', 2, 11), ('c', 34, 8), ('c', 13, 5), ('e', 4, 20), ('c', 33, 19))
L('DEINO', 33, 15, face='left', why="has got the tail.  It's a rope"); L('DEINO', 30, 17, face='left', why="has got the back leg.  It's a tree, and somebody ought to tell them there's no sun")
L('DEINO', 9, 11, 'flies', [(9, 11)], face='left', why="has got its head in the eye.  It's a cave, and quite a nice one, and it might take it")
L('ZWEILOUS', 23, 11, 'flies', [(23, 11)], face='down', why="on the backbone.  One says it's a wall.  The other says it's a ladder, lying down")
L('SABLEYE', 14, 19, face='up', why="can see perfectly well what it is, and isn't going to say")
L('EXCADRILL', 27, 8, face='down', why="did the digging.  Would like to know if it can stop")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
