"""Due North (763): the mouth at the very top of Geode Hollow, in the back wall of the north chamber.
What it is: a Nosepass points north, and now and then it goes there.  Half an inch a year, flat out, and it never looks where it's going.  They've been coming through here since before the crystals.  This is as far as there is.
The big thing: the floor.  Long straight scrapes, side by side, from one end of it to the other, and at the top of every one there's a Nosepass with its nose against the wall.
What's happened since: one of them's wearing a way through.  It's four yards in.  One met a rock on the way and is taking the matter up with that.  And one got to the wall, grew up, and found it had three spare noses: that's the scrape that
turns round and comes back.
Who's here: seven of them.  The one who came back.  A Carbink asleep dead ahead of one that's still on its way; there's no hurry, it's got till about the year 340.  And a Sableye who's been watching that one since breakfast and
swears it moved.
0 all of it.  The walls are the same bands as outside.
Where things are: the candy's by the Sableye, who's settled in; the elixir's behind the rock that one's pushing; the sunstone's up the slot, past the nose of the one that's winning, and it'll get there itself in about ninety years."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Due North"
W, H = 34, 34; P1 = K.P1
MOVED = {(26, 18): (12, 22), (7, 21): (27, 12), (20, 20): (18, 4)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((4, 14), (9, 14), (9, 11), (20, 11), (20, 8), (28, 8), (28, 9), (30, 10), (30, 19), (29, 20), (29, 22), (31, 23), (31, 26), (25, 26), (23, 27), (19, 28), (19, 31), (16, 31), (16, 28), (13, 27), (11, 25), (7, 24), (5, 22), (5, 19), (3, 18), (3, 15))
slot = np.zeros((H, W), bool); slot[4:12, 17:20] = True                                                       # the one who's winning
lump = A((24, 15), (26, 14), (29, 14), (29, 17), (27, 18), (24, 18)) | A((8, 17), (10, 17), (10, 20), (8, 20))      # the one who's met a rock; and a rock nobody's met
d.g[(room | slot) & ~lump] = '.'; floor = d.g == '.'
h = Sketch(W, H, 57, rock('slate'), "0-33| 0", d.text(), {}, steps='night', shade='e', hedge='night', ground=[[P1('S_f1'), P1('S_f0')], [P1('S_f3'), P1('S_f1')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 4)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
# ---- the bands: every line of the wall's its own stone, and past the last of them it's dark
BAND = {1: 'night', 2: 'chalk', 3: 'night', 4: 'ice'}
def late(L, was=h.late):
    lo = h.F['rock']['nw']; R = h.pieces
    for y, x in np.argwhere(~floor):
        hi = K.STAMPS['rk_' + BAND.get(int(h.ht[y, x]), 'night')]['layers'][1][0][0]
        for z in (0, 1):
            if lo <= L[z, y, x] < lo + 48: L[z, y, x] += hi - lo
        if (x, y) not in R and h.ht[y, x] >= 4: L[0, y, x] = P1('S_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))
    was(L)
h.late = late
h.raws += [(1, 16 + i, 30, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 31, (P1('S_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
# ---- the scrapes.  One Nosepass wide, and as straight as anything you've ever seen
cut = np.zeros((H, W), bool)
for x, y0, y1 in ((6, 14, 22), (11, 11, 22), (13, 11, 16), (15, 20, 26), (18, 6, 27), (22, 9, 25), (25, 18, 24), (28, 9, 12)): cut[y0:y1 + 1, x] = True
cut[9, 22:26] = True; cut[9:13, 25] = True                                                                    # the one that turned round
s = shapes(cut); h.raws += [(1, int(x), int(y), P1('S_floorpatch_%02d' % s[y, x])) for y, x in np.argwhere(cut)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- what grows along the sides, where nobody's ever been through
cr('clear', ('t', 4, 15), ('e', 7, 14), ('c', 4, 18), ('c', 7, 21), ('e', 10, 23), ('t', 29, 13), ('c', 28, 22), ('t', 30, 24), ('c', 24, 25), ('e', 20, 27))
cr('blue', ('e', 5, 14), ('t', 9, 16), ('c', 7, 18), ('e', 29, 19), ('e', 20, 12), ('t', 29, 23), ('c', 13, 25))
cr('clear', ('t', 21, 18), ('c', 21, 20), ('e', 23, 18), ('c', 23, 19))                                        # and one somebody went straight through
# ---- what they've pushed along in front of them, and up to the sides of the slot
T('S_rock0', (16, 12), (20, 14), (12, 24)); T('S_rock1', (24, 21), (8, 22), (16, 25)); T('S_rubble0', (17, 11), (19, 9), (12, 13), (25, 20), (14, 23)); T('S_rubble1', (19, 16), (27, 20), (13, 18), (17, 21), (24, 12)); P(('S_stal', 11, 24),)
# ---- who's got there
L('NOSEPASS', 6, 14, face='up', turns=False, why="got here in the spring of the year 61.  Hasn't noticed"); L('NOSEPASS', 11, 11, face='up', turns=False, why="next along"); L('NOSEPASS', 13, 11, face='up', turns=False, why="hatched in the room, so it hadn't far to come")
L('NOSEPASS', 18, 6, face='up', turns=False, why="is winning.  Four yards into the wall and still going"); L('NOSEPASS', 28, 9, face='up', turns=False, why="has the corner")
L('NOSEPASS', 25, 18, face='up', turns=False, why="met a rock.  It's the rock that'll have to move")
L('NOSEPASS', 15, 20, face='up', turns=False, why="still on its way.  It's getting up speed for the last bit")
L('PROBOPASS', 25, 12, face='down', why="got to the wall, grew up, and found it had three noses that'd point anywhere it liked.  It's going back to tell everybody it knows")
L('CARBINK', 15, 13, 'sleeps', face='down', why="asleep in the way of the one that's coming.  It's got till about the year 340")
L('SABLEYE', 12, 20, face='right', why="has been watching that one since breakfast.  It swears it moved")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
