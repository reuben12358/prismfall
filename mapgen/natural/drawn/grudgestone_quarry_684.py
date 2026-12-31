"""Grudgestone Quarry (684).
1. What you'd tell a friend: when two people in Ironreach fall out, each of them cuts a stone there with the other one's name on it.  Nobody's ever been to fetch one back.
2. The big thing: the hole.  They took everything out but the ledges they stood on, and the pillar in the middle with the derrick on it; what's at the bottom is water, and you can't get down to it.
3. Who lives here: everything here is having it out with something: two Hariyama with the same block from opposite sides, two Pawmo about who started it, two Basculin with the pillar between them.  And the ones
   that aren't: a Druddigon asleep on the seam, a Swoobat that goes round and round over the drop.
4. The small places: the stones; the two at the head of the stair that somebody has turned round to face each other, with a light between them and something to sit on; the block; the hiker's tent.
The puzzle: four spans on cables.  They stay on the squares they were on, and so do the levers.  Under them there's a drop now and not a pond: in the old map you could swim round all of it.
Heights: 0 the water, 4 the ledges, 7 the top of the rock."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
far = lambda m: ND.distance_transform_cdt(np.pad(~m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
# ------------------------------------------------ what was left standing
g = Canvas(55, 51, '.'); G = lambda *p: g.area('g', *p)
G((25, 53), (25, 48), (21, 47), (20, 44), (21, 41), (23, 39), (23, 36), (19, 35), (19, 30), (21, 28), (21, 25), (24, 23), (31, 23), (33, 25), (33, 28), (36, 30), (36, 35), (32, 37), (32, 39), (36, 40), (36, 43), (33, 46), (30, 48), (30, 53))    # the pillar, and the way in
G((25, 6), (30, 6), (31, 8), (33, 10), (32, 13), (30, 17), (25, 17), (23, 13), (23, 9), (24, 7))                     # the head of the stair
G((6, 10), (8, 8), (12, 7), (14, 9), (14, 13), (12, 16), (9, 16), (6, 14))                                          # the seam
G((9, 20), (12, 20), (14, 23), (13, 27), (15, 28), (16, 29), (16, 34), (13, 36), (10, 34), (8, 30), (7, 26), (7, 22))         # the slate ledge
G((39, 28.6), (40, 26), (42, 23), (43, 20), (47, 21), (49, 25), (49, 31), (48, 35), (44, 37), (39, 35))               # the derrick bench
stand = g.g == 'g'
# ------------------------------------------------ the hole they're standing in
o = Canvas(55, 51, '#'); o.area('.', (4, 9), (8, 6), (13, 5), (16, 8), (20, 9), (23, 6), (25, 5), (30, 5), (33, 7), (37, 11), (42, 11), (47, 14), (50, 19), (51, 26), (50, 35), (47, 39), (49, 43), (45, 47), (37, 47), (33, 47), (31, 49), (31, 53), (24, 53), (24, 49), (20, 48), (14, 48), (8, 46), (5, 41), (7, 36), (7, 30), (5, 25), (4, 17))
d = Canvas(55, 51, '.')
COVER = d.text()
F = lambda fam: [K.P1('%s_f%d' % (fam, i)) for i in range(4)]
h = Sketch(55, 51, 57, rock('grey'), "0-50| 0", COVER, {}, water=('auto', 'Sea Cave', 'pf'), pond=('auto', 'Cave Pool', 'pf'), steps='grey', shade='e', hedge='char', floor=F('L'))
h.ht = np.where(o.g == '#', 7, np.clip(5 - far(stand), 0, 4)); h.settle(); h.ridges = True; h.rocky = (h.ht > 0) & ~stand
h.wet = (h.ht == 0)
# ---- it gets darker going down
FAM = {n: K.STAMPS['rk_' + n]['layers'][1][0][0] for n in ('grey', 'slate', 'basalt')}
def rock_(L, wet):
    r = Sketch.rock(h, L, wet)
    for y, x in np.argwhere((h.ht > 0) & (h.ht != 4)):
        to = FAM['basalt']
        for k in (0, 1):
            if FAM['grey'] <= L[k, y, x] < FAM['grey'] + 48: L[k, y, x] += to - FAM['grey']
    return r
h.rock = rock_
for y, x in np.argwhere(stand): h.raws.append((0, int(x), int(y), F('S')[(x * 3 + y * 5) % 4]))
P = h.put
# ---- the levers, on the squares they were on, and the derrick each one belongs to
for x, y, k in ((24, 29, 'l'), (10, 23, 'l'), (27, 24, 'l'), (29, 29, 'r'), (44, 24, 'r')): h.tile('cv_lever_' + k, (x, y))
P('hb_crane', 21, 24); P('hb_crane', 7, 20); P('hb_crane', 45, 20); P('hb_crane', 29, 22)
# ---- a lamp at both ends of every span, so that you can see there's meant to be a way over
for x, y in ((15, 28), (19, 29), (35, 29), (39, 28), (8, 14), (12, 14), (8, 20), (12, 20), (25, 15), (29, 15), (25, 22), (24, 6), (31, 7), (31, 46), (23, 46)): P('cv_lamp_on', x, y)
P('pf_minemouth', 26, 3); P('fw_brazier', 22, 43); P('pf_signpost', 24, 45)
# ---- the block in the middle, that two of them have been at from both sides since the spring
h.ht[31:35, 24:28] = 5; h.rocky |= h.box(24, 31, 27, 34)
P('cv_tools', 24, 36); P('x_boulder_grey', 26, 36)
# ---- the stones: one for every quarrel.  They face the one they're about, if there was room
for x, y in ((21, 41), (23, 41), (20, 43), (24, 40), (32, 42), (34, 43), (33, 45), (31, 35), (33, 34), (21, 29), (30, 37), (24, 38), (10, 33), (12, 33), (47, 32), (41, 33), (43, 35)): P('pf_roadstone', x, y)
P('pf_roadstone', 26, 12); P('pf_roadstone', 28, 12); P('pf_glow', 27, 13); P('hb_keg', 27, 14)                       # and two that somebody has turned round to face each other, with a light between them and something to sit on
# ---- the hiker's tent, the seam, and what they load on the bench
P('wr_tent_w', 8, 27); P('hb_barrel2', 13, 24); P('cr_yellow_t', 13, 8); P('cr_orange_e', 6, 10); P('cr_yellow_c', 13, 13); P('cr_orange_t', 7, 8); P('cv_tools', 9, 8)
h.tile('cv_rail_h', *[(x, 25) for x in range(41, 46)]); h.tile('cv_cart', (44, 25), (45, 25)); P('x_boulder_grey', 42, 22); P('hb_crates4', 45, 28); P('hb_barrel', 48, 25)
# ------------------------------------------------ who lives here
L = h.life
L('HARIYAMA', 23, 33, 'stands', face='right', why='is going through the block from this side'); L('HARIYAMA', 28, 33, 'stands', face='left', why="is going through the block from the other side.  Whoever gets there first was right")
L('MACHAMP', 24, 27, 'stands', face='left', why='works the big derrick.  He could do it with one hand, and uses all four so that nobody thinks he is showing off')
L('STONJOURNER', 22, 40, 'stands', face='down', why="isn't one of the stones, but somebody has cut a name on it")
L('HOUNDOOM', 28, 45, 'stands', face='left', why="is the foreman's, and has never forgotten anybody either")
L('PAWMO', 26, 26, 'stands', face='right', why='is having it out with the other one'); L('PAWMO', 28, 26, 'stands', face='left', why='says it was the other one who started it')
L('BOLDORE', 27, 38, 'grazes', why='lives on the dust'); L('ROGGENROLA', 29, 40, 'grazes', why='lives on the dust the Boldore leaves')
L('DRUDDIGON', 11, 13, 'sleeps', why='sleeps on the seam, which is why nobody has ever finished it')
L('DRAPION', 11, 32, 'stands', face='up', why="came up over the edge last night for what the hiker drops, and hasn't gone back down")
L('LIEPARD', 47, 30, 'sleeps', why='lies where she can see both bridges'); L('GRAVELER', 42, 34, 'sleeps', why='rolled as far as the edge and thought better of it')
L('SWOOBAT', 33, 21, 'flies', [(18, 21), (17, 38), (36, 40)], why='goes round the pillar, out over the drop')
L('BASCULIN', 9, 43, 'swims', [(14, 44), (10, 41)], why="has been down there since before the water was"); L('BASCULIN', 43, 44, 'swims', [(41, 42), (46, 42)], why="is on the other side of the pillar from the other one, and that is how they like it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
