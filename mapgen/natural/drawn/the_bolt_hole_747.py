"""The Bolt Hole (747): the other hole with a ladder in it, on the second floor of Stormwatch Spire.
What it is: the furniture store, under the stairs.  The Spire was built to be hit by lightning, and it is, a good deal, and every time it is the whole place jumps.
What's happened since: there are some who don't care for thunder.  They found the store.  They've built a den.
The big thing: the den.  Every sofa, rug, cushion and table in the place, pulled into a ring, with rugs hung up for the back of it, the lamps lit, and somebody at the piano, so as not to hear.
Who's in it: a Zebstrika, a Galvantula, a Pawmot with its paws over its ears, a Kilowattrel with its head under its wing, an Eelektrik behind the lamp, and a Klinklang on the piano, which is a good deal of piano.  They're all electric.  They'd rather you didn't mention it.
There's an Electrode, who's as frightened as anybody, and has been asked if he'd mind sitting over there.
0 all of it.
Where things are: the candy's in the den, going round; the ether's half under the dust sheet; the belt's the Pawmot's, who's very brave as a rule."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
NAME = "The Bolt Hole"
W, H = 38, 30; P1 = K.P1
MOVED = {(10, 7): (17, 15), (13, 10): (29, 12), (30, 14): (20, 18)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); box = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
floor = box(5, 9, 27, 20) | box(28, 11, 33, 18) | box(5, 21, 12, 22) | box(17, 21, 21, 23) | box(18, 24, 20, 26)
h = Sketch(W, H, 57, rock('slate'), "0-29| 0", "0-29| 0 .*38", {}, shade='n', hedge='night', ground=P1('fl_plank'), ease=False); h.ridges = True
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
            if floor[y, x]: h.raws.append((0, x, y, P1(boards))); continue
            if (x, y) in wall: t = (bit(paper, x % 5, wall[x, y]), 0, 505)
            else:
                side = tuple(int(inn(*q)) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)))
                at = rooms.EDGE[side] if any(side) else next((p for p, q in zip(((5, 3), (6, 3), (5, 4), (6, 4)), ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))) if inn(*q)), (1, 1)); t = (bit(paper, *at), 0, 505)
            h.raws += [(z, x, y, t[z]) for z in (0, 1, 2)]
papered(floor, 'wl_slate', 'fl_plank')
h.raws += [(1, 19, y, P1('mn_ladder')) for y in (26, 27)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the den.  The rugs first, for the back of it
P(('hb_rugline', 10, 9), ('hb_rugline2', 13, 9), ('hb_rugline', 16, 9), ('hb_rugline2', 19, 9), ('hb_rugline', 22, 9))
P(('mn_books2', 9, 11), ('mn_books2', 24, 11)); T('mn_chairR_right', (10, 13), (10, 15)); T('mn_chair_right', (10, 14)); T('mn_chairR_left', (24, 13), (24, 14)); T('mn_chair_left', (24, 15))
P(('mn_sofa', 9, 16), ('mn_sofaG', 11, 16), ('mn_sofa', 13, 16), ('mn_bench', 15, 16), ('lm_couch', 19, 16), ('lm_couch', 21, 16), ('mn_bench', 23, 16))
for y in range(11, 16):
    for x in range(12, 23): k = ('n' if y == 11 else 's' if y == 15 else '') + ('w' if x == 12 else 'e' if x == 22 else ''); h.raws.append((1, x, y, P1('mn_rugR_' + (k or 'c'))))
P(('mn_piano', 16, 11), ('hb_lamp2', 12, 11), ('hb_lamp2', 22, 11)); T('mn_tea', (15, 12)); T('mn_table_s', (21, 14)); T('mn_dt_cand', (11, 14)); T('mn_hatboxes', (13, 15), (20, 11)); T('mn_dt_plate', (15, 15))
# ---- what's left in the store, which is what nobody could lift
P(('sh_crates', 5, 9), ('mn_china', 7, 8), ('mn_books', 26, 8), ('hb_boxes', 31, 11), ('hb_tables', 5, 21), ('mn_sheet_piano', 28, 10), ('mn_console', 31, 17), ('lm_plant', 33, 14), ('sh_crates', 5, 16)); T('mn_trunk', (9, 20), (8, 20)); T('wr_sacks', (27, 20)); T('mn_dch_left', (26, 19)); T('mn_dch_down', (11, 21)); T('mn_dch_right', (27, 18)); T('cv_tools', (22, 20))
# ---- over there
P(('mn_mat', 30, 15),)
T('mn_tea', (32, 14))
L('KLINKLANG', 17, 13, face='up', turns=False, why="on the piano.  It's a good deal of piano"); L('ZEBSTRIKA', 19, 14, face='left', why="is only in here because the others were"); L('GALVANTULA', 14, 14, 'flies', [(14, 14)], face='right', why="has got hold of somebody's paw with four of its own")
L('PAWMOT', 20, 13, face='down', why="paws over its ears.  Very brave, as a rule"); L('KILOWATTREL', 13, 13, face='down', turns=False, why="head under its wing"); L('EELEKTRIK', 22, 14, 'flies', [(22, 14)], face='left', why="behind the lamp.  Somebody said metal draws it, and it's working out what's metal")
L('ELECTRODE', 30, 15, 'flies', [(30, 15)], face='left', why="is as frightened as anybody.  They asked it very nicely if it'd mind sitting over there"); L('PAWMO', 18, 18, face='down', why="isn't scared.  It's holding the door")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
