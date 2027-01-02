"""The Blindwater (840).
1. What it is: one black lake with the wood on the other side of its ceiling.  You go round the edge of it by lamplight and nobody has ever seen the far side from the near one.
2. The one big thing: the lake, and the roots in it, thick as houses.  One comes out of the west wall and goes right across to the dark in the east; the island in the middle is only where it touches bottom.
   It dives under every path and comes up again the other side, and the boats go through the gaps.  In the south-east the lake runs in among the piers Lumen stands on: square, white, in rows, not from here.
   They're real white stone now (Ford, 2027-01-02), the same as the city they came from, hollow down the middle, and each has had its own three hundred years: a root's found two, one has holes in it, one has a
   boat door, and Piling IV has the box on it between two buttresses.
3. Who lives here: things that don't need eyes.  Deino who find the wall by walking into it, a choir of Poliwag, lights that swim.  And the boat people: a net-mender, a boatwright, a woman who sings to the walls.
4. Small places: the Politoed's rock and the choir in the water under it; the boatwright's yard, with one hauled out; the mushroom garden on Mothwell dock; the lantern on the dry island; Piling IV.
Heights: 0 the floor, three lines of slate up to the dark, two more where a root lies on it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 72, 64
class Rooted(Sketch):
    """the same rock brush, but wherever the drawing says r the rock comes out as root: brown, in the same pieces"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); a, b = self.F['rock']['nw'], rock('brown')['rock']['nw']
        for y, x in np.argwhere(self.root):
            for z in (0, 1):
                if a <= L[z, y, x] < a + 48: L[z, y, x] += b - a
        keep = self.ht, self.bad; self.ht = self.flat                                                    # where one hangs down over the wall it's drawn as one long thing, not cut up by the wall's own lines
        for (x, y), k in self.roles().items():
            if self.over[y, x]: L[1, y, x] = rock('brown')['rock'][k]
        self.ht, self.bad = keep
        for y, x in np.argwhere(self.over & (self.flat > 1)): L[0, y, x] = rock('brown')['rock']['c']
        return R, fl
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
# ---- the shore: in at the west with the river, along the north, round to the dock; and down the west side to the arch
R((-1, 15), (5, 15), (8, 10), (12, 8), (18, 10), (23, 9), (26, 7), (31, 6), (42, 6), (43, 10), (48, 12), (56, 10), (60, 11), (63, 16), (67, 18), (72, 18), (72, 33), (65, 34), (57, 34), (50, 27), (22, 24), (24, 60), (11, 60), (7, 57), (5, 51), (7, 45), (5, 38), (8, 34), (4, 32), (-1, 32))
R((34, 2), (38, 2), (38, 8), (34, 8))
# ---- the lake, and the river that came through the Throat with you
d.area('~', (16, 21), (21, 19), (24, 17), (29, 17), (32, 19), (38, 17), (46, 18), (50, 20), (52, 20), (54, 17), (59, 18), (61, 21), (58, 25), (59, 31), (63, 35), (73, 36), (73, 65), (21, 65), (23, 60), (24, 56), (22, 52), (18, 50), (17, 44), (20, 39), (18, 33), (17, 27))
d.run('~', 4, (-3, 18), (6, 18), (12, 20), (20, 23))
R((31, 30), (34, 28), (40, 28), (43, 31), (42, 34), (38, 37), (34, 37), (31, 34)); R((55, 49), (64, 49), (65, 53), (62, 56), (56, 56), (54, 53)); R((53, 15), (58, 15), (58, 18), (56, 20), (53, 19))
# ---- the roots.  R where it's still up on the rock
r = lambda w, *p: d.run('r', w, *p)
r(5, (-3, 40), (2, 41), (7, 43)); r(4, (15, 45), (19, 43), (24, 42)); r(4, (28, 42), (32, 39)); r(4, (43, 34), (49, 35), (55, 38)); r(5, (61, 40), (67, 41), (75, 39))
r(4, (51, 21), (50, 25), (45, 27), (41, 28)); r(4, (37, 66), (38, 60), (36, 54), (37, 49)); r(4, (27, 66), (28, 62), (30, 57)); d.run('R', 4, (50, -3), (50, 3), (52, 6), (52, 11)); d.run('R', 4, (22, -3), (21, 4), (19, 7), (19, 11)); d.run('R', 5, (68, -3), (66, 5), (70, 12), (76, 14))
# ---- the way round
w = lambda n, *p: d.run('_', n, *p, on='.~' if n == 4 else '.')
w(4, (-3, 24), (6, 24), (10, 24)); w(3, (11, 24), (11, 17), (14, 15), (24, 15), (36, 15), (50, 15), (57, 13), (60, 16), (63, 21), (65, 26)); w(4, (64, 26), (74, 27)); w(4, (36, 14), (36, 4)); w(3, (11, 24), (13, 31), (12, 39), (12, 47), (15, 52)); w(3, (15, 51), (15, 57))
G = lambda k, *p: d.area(k, *p, on='.')
G('l', (6, 13), (8, 9), (13, 8), (16, 10), (12, 13), (9, 15)); G('l', (21, 8), (26, 7), (26, 9), (24, 11), (24, 13), (21, 13)); G('l', (43, 10), (49, 12), (48, 13), (43, 13)); G('l', (58, 11), (62, 12), (64, 17), (68, 18), (72, 18), (72, 22), (66, 22), (62, 17)); G('l', (14, 25), (17, 25), (18, 33), (15, 32))
G('l', (5, 30), (9, 29), (9, 38), (5, 40)); G('l', (5, 49), (8, 49), (8, 53), (12, 57), (11, 60), (7, 58)); G('l', (18, 50), (23, 53), (24, 61), (18, 61), (20, 56)); G('l', (31, 33), (35, 34), (35, 38), (31, 38)); G('l', (54, 52), (57, 52), (58, 57), (54, 57))
G('p', (30, 8), (34, 7), (34, 12), (32, 12)); G('p', (38, 7), (42, 7), (44, 11), (40, 12), (38, 10))
w0 = d.g == '~'; d.g[w0 & ~ND.binary_opening(np.pad(w0, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2] & (ND.convolve((d.g == 'r').astype(int), [[0, 1, 0], [1, 0, 1], [0, 1, 0]]) > 1)] = 'r'                                                     # no slots of water one tile wide between a root and itself
COVER = d.text().replace('r*', '#*').replace('R*', '#*')
KEY = dict(l='tg_lime', p='tg_pink')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Rooted(W, H, 57, rock('slate'), "0-63| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='slate', shade='n', ground=G4)
far = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
lies, hangs = d.g == 'r', d.g == 'R'; stone = far((d.g == '#') | hangs)
h.root = lies | hangs; h.over = hangs; h.flat = np.minimum(far(hangs), 2); h.ht += np.minimum(stone, 3) + np.minimum(far(lies | hangs), 2); h.rocky |= h.root; h.settle(); h.ridges = True; h.wild[:] = False
h.raws += [(0, int(x), int(y), K.P1('L_m%d%s' % (min(3, max(0, (stone[y, x] - 2) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere((stone > 0) & ~(h.flat > 1))]      # the rock goes off into the dark
h.raws += [(0, x, y, K.P1('L_m3a')) for x in range(34, 38) for y in range(2, 5)]
h.planks(9, 17, 12, 22, 'pier'); h.planks(15, 47, 24, 49, 'pier'); h.planks(15, 27, 20, 28, 'pier'); h.planks(58, 23, 61, 31, 'pier'); h.planks(53, 29, 57, 30, 'pier')
POOL = RC.vauto('pf', 'Cave Pool', 0)
def piling(x, y, *marks, dry=False):
    """one of the piers Lumen stands on: white stone, square, five across, and the shaft down the middle of it where the chains hang.  marks: what three hundred years have done to this one, (piece, column, row, x, y)"""
    at = lambda n, c, r, X, Y: h.raws.extend([(1, X, Y, max(K.STAMPS[n]['layers'][z][r][c] for z in range(3))), (2, X, Y, 0)])
    for i in range(5):
        c = 0 if i == 0 else 2 if i == 4 else 1
        for j, r in enumerate((0, 1, 2, 3, 3, 3, 4)):
            if j < 3 or r == 4 and not dry: h.raws.append((0, x + i, y + j, K.P1('L_m3a') if j < 3 else POOL))
            if r == 1 and c == 1: h.raws += [(1, x + i, y + j, 0), (2, x + i, y + j, 505)]
            else: at('stw_tower_sq', c, r, x + i, y + j)
            if j == 0: h.raws.append((2, x + i, y, 505))
    for n, c, r, X, Y in marks: at(n, c, r, X, Y)
piling(47, 45, ('stw_wall_windows', 7, 0, 50, 48), ('stw_wall_windows', 7, 1, 50, 49))                                                                          # a root's found it, and has started up
piling(57, 44, ('stw_wall_drain', 0, 0, 58, 48), ('stw_wall_drain', 0, 1, 58, 49), ('stw_wall_drain', 0, 2, 58, 50), ('stw_wall_drain', 0, 0, 60, 48), ('stw_wall_drain', 0, 1, 60, 49), ('stw_wall_drain', 0, 2, 60, 50), dry=True)      # Piling IV, the only one with ground to stand on, buttressed, and the box on it
piling(67, 45, ('stw_wall_ruin', 1, 1, 68, 49), ('stw_wall_ruin', 4, 1, 70, 48))                                                                                # the one with holes in it
piling(47, 57, *[('stw_gate_open', c, r, 48 + c, 61 + r) for c in range(3) for r in range(3)]); h.raws += [(0, 49, 61, K.P1('L_m3a')), (0, 49, 62, K.P1('L_m3a'))] + [(2, 49, y, 505) for y in (61, 62, 63)]                                                                                                         # a way in for boats, when there were any
piling(57, 58); piling(67, 57, ('stw_wall_windows', 7, 0, 68, 60), ('stw_wall_windows', 7, 1, 68, 61), ('stw_wall_windows', 7, 0, 70, 61), ('stw_wall_windows', 7, 1, 70, 62))
for n, x, y in (('pf_signpost', 8, 22), ('pf_signpost', 31, 13), ('pf_signpost', 65, 22), ('pf_signpost', 19, 53), ('lm_junction', 59, 50), ('fw_brazier', 36, 31),
                ('hb_boat2', 18, 25), ('hb_bollard1', 15, 27), ('cv_lamp_on', 14, 25), ('cv_lamp_on', 8, 16), ('cv_lamp_on', 13, 22), ('hb_keg', 4, 29), ('hb_rope', 5, 30), ('hb_barrel2', 2, 28), ('hb_crates4', 4, 27), ('hb_boxes', 7, 28), ('wr_sacks', 8, 27),             # the west landing
                ('pf_p_net', 28, 8), ('pf_p_net', 25, 10), ('hb_barrel2', 29, 11), ('hb_fish', 20, 16),                                                                                              # nets drying, and what they caught
                ('hb_boat3', 15, 37), ('hb_plank', 14, 33), ('cv_tools', 18, 36), ('hb_crates4', 14, 31),                                                                                          # the boatwright's yard
                ('pf_lantern', 62, 23), ('pf_wlamp', 58, 21), ('pf_wlamp', 58, 26), ('pf_wlamp', 62, 29), ('hb_boat1', 54, 31), ('hb_boat4', 55, 23), ('hb_shed', 67, 21), ('hb_barrel2', 66, 22),      # Mothwell dock
                ('cv_fung0', 64, 31), ('cv_fung1', 65, 31), ('cv_fung0', 66, 31), ('cv_fung1', 67, 31), ('cv_fung0', 68, 31), ('cv_fung1', 64, 32), ('cv_fung0', 65, 32), ('cv_fung1', 66, 32), ('cv_fung0', 67, 32), ('cv_fung1', 68, 32),
                ('x_boulder_moss', 57, 14), ('x_boulder_moss', 54, 17), ('x_boulder_slate', 47, 16), ('x_boulder_slate', 24, 30), ('x_boulder_slate', 33, 44), ('x_boulder_slate', 62, 55),
                ('cv_lamp_on', 39, 12), ('hb_boat4', 26, 27), ('nr_col', 12, 54), ('nr_col', 18, 55), ('gd_shard0', 11, 56), ('gd_shard2', 17, 58), ('gd_shard1', 20, 58), ('lm_bleed0', 14, 58), ('lm_bleed2', 16, 58), ('lm_bleed1', 13, 57),
                ('L_stal', 9, 10), ('L_stal', 10, 9), ('L_stal', 28, 43), ('L_stal', 6, 47), ('L_stal', 6, 50), ('L_stal', 45, 11), ('L_stal', 47, 12), ('L_stal', 60, 12),
                ('cv_shelf', 19, 12), ('cv_fung0', 38, 30), ('cv_fung0', 39, 31), ('cv_fung1', 40, 31), ('cv_fung0', 40, 33), ('L_stal', 33, 29), ('cv_shelf', 23, 43), ('cv_shelf', 24, 42), ('cv_shelf', 26, 43), ('cv_shelf', 45, 28), ('cv_shelf', 48, 27), ('cv_shelf', 46, 36), ('cv_shelf', 47, 35), ('cv_shelf', 53, 39), ('cv_shelf', 64, 42), ('cv_shelf', 66, 43)): h.put(n, x, y)
L = h.life
L('POLIWAG', 54, 21, 'swims', [(55, 21), (55, 22), (54, 22)], why='second row of the choir: it can only do the one note'); L('POLIWAG', 57, 22, 'swims', [(58, 22), (58, 21), (57, 21)], why='the choir, coming in late'); L('POLIWHIRL', 57, 17, face='up', why='learning the part from the Politoed')
L('DEINO', 29, 8 + 2, face='up', why='has just walked into the wall and is thinking about it') if 0 else L('DEINO', 33, 13, face='up', why="smells something sweet up the tunnel and can't find the way in")
L('DEINO', 41, 12, 'walks', [(42, 12), (43, 12), (44, 13), (45, 13), (44, 13), (43, 12)], why='feeling its way along the foot of the wall with its teeth')
L('TOEDSCOOL', 12, 12, 'bolts', why='it was only moss until you came close')
L('MORELULL', 66, 20, 'grazes', why='one of the lights on the bank above the dock'); L('MORELULL', 69, 21, 'grazes', why='another one'); L('SHIINOTIC', 68, 19, face='down', why='the big light they stay near')
L('CHINCHOU', 25, 21, 'swims', [(28, 23), (32, 23), (35, 21), (32, 20), (28, 20)], why='a light that goes round the north end of the lake'); L('CHINCHOU', 23, 22, 'swims', [(25, 24), (29, 25), (33, 23), (30, 20), (25, 20)], why='the light behind it')
L('LANTURN', 43, 53, 'swims', [(41, 50), (43, 46), (45, 43), (43, 49)], why="everyone who sees it takes it for a lamp on the far side")
L('LAPRAS', 55, 26, 'swims', [(54, 26), (54, 25), (55, 25)], why='pulls the Mothwell boat, and hums along with the woman who sings')
L('PARAS', 67, 33, 'grazes', why="eats the gardener's mushrooms while growing two of its own"); L('TIMBURR', 16, 35, face='left', why='holds the plank while the boatwright measures it')
L('MEDITITE', 9, 38, face='right', why='sits with the master with its eyes shut, and is better at it'); L('ZUBAT', 22, 30, 'flies', [(28, 34), (24, 40), (14, 37), (12, 28), (19, 24)], why='knows where every root is and has never seen one')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
