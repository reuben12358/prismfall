"""Out of Reach (769): the mouth in the rib of agate by the bridge, in Geode Hollow.
What it is: the inside of the rib.  The lake's got in under it, and there's one lump left standing in the middle, all over rose quartz.
What's happened since: a Sableye eats gems.  A Carbink's a gem.  So the Carbink went and lived on the island, and a Sableye can't swim.
The big thing: four fat Carbink on a heap of pink crystal in the middle of black water, and all round the shore every Sableye in the place, each with a plan.
The plans, from the door and round to the left: a jetty, that's one plank short, and there are no more planks; three of them stood on each other's heads; stones, that have got as far as the third stone; a run up off the ledge, which
he's been thinking about since Tuesday; and one who hasn't got a plan and only likes looking.
Who else: a Chinchou that'd take anybody across who asked it nicely.  They've never asked.
0 the shore, 1 the ledge.  Nothing pink grows on the shore.  They've had it.
Where things are: the candy's on the end of the jetty, where somebody put it down to scratch his head; the elixir's with the stones; the scarf's up on the ledge, and it was going to be a parachute."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Out of Reach"
W, H = 30, 26; P1 = K.P1
MOVED = {(10, 7): (8, 11), (6, 14): (24, 16), (16, 9): (26, 6)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 9), (6, 9), (6, 7), (8, 5), (18, 5), (19, 4), (26, 4), (28, 6), (28, 13), (26, 15), (26, 17), (24, 20), (17, 20), (17, 23), (14, 23), (14, 21), (9, 21), (7, 19), (4, 19), (2, 16))
d.g[room] = '.'; floor = d.g == '.'
d.area('~', (8, 5), (18, 5), (18, 6), (21, 6), (23, 8), (23, 13), (22, 15), (19, 15), (17, 18), (12, 18), (10, 16), (9, 14), (7, 14), (7, 7))
d.area('.', (12, 9), (15, 8), (18, 8), (18, 12), (16, 13), (13, 13), (11, 12), (11, 10))                                       # the island
h = Sketch(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='night', shade='e', hedge='night', ground=[[P1('S_f1'), P1('S_f0')], [P1('S_f3'), P1('S_f1')]], ease=False)
low = np.zeros((H, W), int); low[A((23, 3), (30, 3), (30, 11), (25, 11), (23, 9))] = 1
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, low[iy, ix] + np.minimum(far, 4)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor; h.wet &= h.ht == 0
BAND = {1: 'night', 2: 'chalk', 3: 'night', 4: 'ice'}
def late(L, was=h.late):
    lo = h.F['rock']['nw']; R = h.pieces
    for y, x in np.argwhere(~floor):
        hi = K.STAMPS['rk_' + BAND.get(min(4, int(far[y, x])), 'night')]['layers'][1][0][0]
        for z in (0, 1):
            if lo <= L[z, y, x] < lo + 48: L[z, y, x] += hi - lo
        if (x, y) not in R and far[y, x] >= 4: L[0, y, x] = P1('S_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))
    was(L)
h.late = late
h.flight(25, 10, 2, 1, 'night')
h.raws += [(1, 14 + i, 22, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 23, (P1('S_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- the island.  All the pink there is
cr('pink', ('t', 14, 9), ('t', 15, 9), ('e', 13, 10), ('t', 16, 10), ('t', 14, 11), ('t', 15, 11), ('e', 17, 10), ('c', 12, 11), ('c', 16, 11), ('c', 13, 12))
# ---- the jetty, as far as the planks went
h.planks(6, 11, 9, 11, 'pier'); T('hb_rope', (4, 12)); T('cv_tools', (3, 12)); P(('fw_wood', 3, 10))
# ---- the stones
T('cs_wrock0', (21, 14)); T('cs_wrock1', (20, 13)); T('cs_wrock2', (21, 13)); T('S_rock0', (24, 17), (23, 18)); T('S_rock1', (24, 18)); P(('S_stal', 25, 14),)
# ---- the run up, chalked out by the same foot going back and forth
T('S_rubble0', (24, 8), (26, 9), (7, 17), (12, 19), (20, 7)); T('S_rubble1', (25, 6), (4, 15), (19, 18), (25, 13)); T('S_rock0', (3, 14), (11, 19)); P(('S_stal', 27, 11),)
cr('clear', ('e', 3, 17), ('c', 22, 19), ('c', 9, 19), ('e', 27, 8), ('e', 20, 5), ('c', 7, 15)); cr('blue', ('c', 5, 17), ('e', 18, 19), ('t', 19, 5), ('t', 2, 11), ('c', 22, 6))
L('CARBINK', 15, 12, face='down', why="says good morning to each of them by name"); L('CARBINK', 11, 11, face='left', why="has counted the planks.  It knew before they did")
L('CARBINK', 17, 11, face='right', why="watching the stones.  At this rate it's got eleven years"); L('CARBINK', 15, 8, 'flies', [(15, 8)], face='down', why="asleep on the top of the heap with its mouth open, which they all think is a bit much")
L('SABLEYE', 9, 11, face='right', why="the jetty was its idea.  It hadn't counted the planks")
L('SABLEYE', 8, 17, face='right', why="at the bottom, and it wants to get down now"); L('SABLEYE', 8, 16, 'flies', [(8, 16)], face='right', why="in the middle"); L('SABLEYE', 8, 15, 'flies', [(8, 15)], face='right', why="on the top.  It can see everything from here except how this helps")
L('SABLEYE', 22, 16, 'walks', [(22, 18)], face='up', why="stones.  It fetches one, drops it in, has a look, and goes for the next")
L('SABLEYE', 24, 7, face='left', why="is going to take a run at it.  It's only working out which foot")
L('SABLEYE', 15, 19, face='up', why="hasn't got a plan.  Just likes looking")
L('CHINCHOU', 13, 15, 'swims', [(18, 14), (11, 14)], face='right', why="would take anybody across who asked it nicely")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
