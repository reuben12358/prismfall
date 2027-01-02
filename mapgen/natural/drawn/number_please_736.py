"""Number Please (736): the manhole by the foot of the stair, in the lobby of Stormwatch Spire.
What it is: the telephone exchange.  Every wire in Zenith comes down the Spire and ends up in here.  If you've ever rung anybody, it was through this room.
What's happened since: in 288 the company put in a machine and let the girls go.  The machine lasted till the Thursday.  Nobody's ever rung up to complain, because it's all still working.
The big thing: the board.  It goes the whole length of the wall and it's as high as the ceiling, and there's somebody at every bit of it with a plug in each hand.
And every one of them's listening in.
Who's here: a Bellibolt, in the middle, in charge.  She's got the Governor.  Going along: a Galvantula, who can do eight at once; a Pawmo, who's got a quarrel in Brink and is enjoying it; a Heliolisk, putting people through to the
wrong aunt; a Luxray, who can see who it is; a Boltund, who barks.  An Electrode, who can't hold the plugs and does the speaking clock.  And on the couch by the door, a Delibird, who's been on hold since the winter.
0 all of it.
Where things are: the candy's on the Bellibolt's desk, nearly; the ether's round the back of the spare rack; the ice is the Delibird's.  It was for somebody's birthday."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
NAME = 'Number Please'
W, H = 34, 34; P1 = K.P1
MOVED = {(25, 7): (15, 21), (5, 11): (31, 18), (10, 10): (9, 26)}
box = lambda x0, y0, x1, y1: Canvas(W, H, '.').area('#', (x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
floor = box(5, 12, 28, 23) | box(6, 24, 13, 27) | box(14, 24, 24, 26) | box(16, 27, 18, 30) | box(29, 15, 31, 20)
h = Sketch(W, H, 57, rock('slate'), "0-33| 0", "0-33| 0 .*34", {}, shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False); h.ridges = True
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
def papered(floor, paper, boards, high=2):
    """a room somebody built: the floor, its walls `high` squares tall, and the tops of them, all in one real set"""
    wall = {}
    for y, x in np.argwhere(floor):
        if y and not floor[y - 1, x]:
            for k in range(high):
                if y - 1 - k >= 0 and not floor[y - 1 - k, x]: wall[int(x), int(y) - 1 - k] = 4 if k == 0 else 3
    inn = lambda x, y: 0 <= x < W and 0 <= y < H and (bool(floor[y, x]) or (x, y) in wall)
    for y in range(H):
        for x in range(W):
            if floor[y, x]: t = (P1(boards), 0, 0)
            elif (x, y) in wall: t = (bit(paper, x % 5, wall[x, y]), 0, 505)
            else:
                side = tuple(int(inn(*q)) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)))
                at = rooms.EDGE[side] if any(side) else next((p for p, q in zip(((5, 3), (6, 3), (5, 4), (6, 4)), ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))) if inn(*q)), (1, 1)); t = (bit(paper, *at), 0, 505)
            h.raws += [(z, x, y, t[z]) for z in (0, 1, 2)]
papered(floor, 'wl_slate', 'fl_tread', 3)
h.raws += [(z, x, 31, (bit('wl_slate', 1, 1), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.raws += [(1, 17, y, P1('mn_ladder')) for y in (30, 31)]                                                    # and up the ladder
# ---- the board
P(*[('lm_rack', x, 10) for x in (5, 8, 9, 12, 13, 20, 21, 24, 25, 28)], *[('lm_monitors', x, 10) for x in (6, 10, 14, 16, 18, 22, 26)]); T('lm_poster0', (8, 9), (21, 9)); T('lm_poster2', (25, 9)); T('lm_poster1', (12, 9))
# ---- and the two short ones, for abroad
P(('lm_rack', 6, 18), ('lm_monitors', 7, 18), ('lm_monitors', 9, 18), ('lm_rack', 11, 18), ('lm_rack', 22, 18), ('lm_monitors', 23, 18), ('lm_monitors', 25, 18), ('lm_rack', 27, 18))
# ---- what it all hangs off: a wire from each, along, and out through the wall
T('lm_cable_v', *[(x, y) for x in (7, 11, 15, 19, 23, 27) for y in (14, 15)]); T('lm_cable_h', *[(x, 16) for x in range(6, 31)]); P(('lm_gearbox', 31, 16), ('lm_gearbox', 5, 16))
# ---- her desk
P(('lm_desk', 14, 20), ('lm_desk', 16, 20), ('lm_desk', 18, 20), ('lm_speaker', 13, 19), ('lm_plant', 20, 19)); T('lm_gearbox', (14, 19))
# ---- where you wait
P(('lm_couch', 7, 25), ('lm_couch', 10, 25), ('lm_news', 6, 23), ('lm_plant', 13, 23), ('lm_plant', 6, 26), ('lm_rack', 30, 14), ('hb_boxes', 30, 18))
for x in range(7, 13):
    for y, k in ((26, 'n'), (27, 's')): h.raws.append((1, x, y, P1('lm_carpet_' + (k + 'w' if x == 7 else k + 'e' if x == 12 else k))))
P(('lm_speaker', 23, 23), ('lm_arclamp', 15, 24), ('lm_arclamp', 19, 24)); T('lm_vent', (28, 23), (5, 22))
L('GALVANTULA', 7, 13, face='up', why="can do eight at once.  Is doing eight at once"); L('PAWMO', 11, 13, face='up', why="has got a quarrel in Brink, and is enjoying it"); L('HELIOLISK', 15, 13, face='up', why="is putting somebody through to the wrong aunt")
L('LUXRAY', 19, 13, face='up', why="can see who it is"); L('BOLTUND', 23, 13, face='up', why="barks.  They all think it's the line"); L('MANECTRIC', 27, 13, face='up', why="has gone very quiet and is holding the plug with both feet")
L('PAWMOT', 8, 21, face='up', why="does abroad.  Doesn't speak it"); L('VIKAVOLT', 25, 21, face='up', why="does abroad, on the night side")
L('BELLIBOLT', 17, 19, face='down', why="runs it.  She's got the Governor, and he's got his mother")
L('ELECTRODE', 22, 24, face='down', why="can't hold the plugs, so it does the speaking clock.  At the third stroke everybody steps back")
L('DELIBIRD', 8, 25, 'flies', [(8, 25)], face='down', why="has been on hold since the winter.  It knows the tune now")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
