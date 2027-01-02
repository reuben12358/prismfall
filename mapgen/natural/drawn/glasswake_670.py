"""Glasswake (670).

ONE SENTENCE   A river of fire came down through here once and stopped, and it is still lying where it stopped, black and shining and as wide as a harbour, and the town that grew up on its two banks
               has been cutting it up and selling it ever since.
THE BIG THING  The wake.  It comes out of the hills still red, meets the weir, and is black from there on: past the Grand Kiln, over the edge in a fall that never landed, out into the pool where the
               market stands, and away west, where it goes round one small house on both sides and into Ossaria's sand.
WHO            Whoever has a use for glass, or for fire, or likes to look at itself.
SMALL PLACES   1. the weir, red on one side and black on the other   2. the sand yard, where one of the heaps has been there longer than the others   3. the orphans' garden, behind the Center
               4. Furnace Row, two stacks and one smoke, since the levy   5. the Black-Mirror Market, out on the glass   6. the Vein, where they cut it, bench by bench   7. the house the fire went round
STREETS        The Kiln's terrace, from the sand yard to the guild and over the glass between.  The Bank, a glazier, a potter and the bottle kiln they share, with their backs to the road and their doors to the glass.
               The war road, west to the camp and east to the spit, that has to cross the glass like everybody else.
0 the glass and everything on its level, 1 the Bank and the island, 3 the Kiln's terrace; the Vein is 1, 2 and 4.

WHAT IT IS BUILT OF   Black clay and black stone, Ashkaar's, because the fire was here first.  The one house that isn't is the weigh-house in the sand yard, which is pale mud with a yellow cloth out: that one belongs to the
               Prince-Elector of Duneholt, and so does the man in it, and so does every grain he weighs.
NOBODY ELSE HAS   The Grand Kiln: three drums of stone one on top of another, with a mouth at the bottom you can see the fire through.  And across the glass from it the Guild, with two great dishes on its roof, which are
               the biggest mirrors anybody here ever got away with."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 76, 56
d = Canvas(W, H, '#'); A = d.area; P = lambda w, *p: d.run('_', w, *p, on='.'); T = lambda w, *p: d.run('+', w, *p, on='.')
# ---- the Kiln's terrace, from the sand yard to the quarryman's
A('.', (8, 11), (13, 5), (24, 4), (34, 7), (55, 7), (57, 4), (64, 5), (72, 8), (76, 11), (76, 22), (8, 22), (7, 17))
# ---- the low ground on both banks
A('.', (-1, 26), (6, 26), (9, 22), (16, 21), (76, 20), (76, 33), (57, 33), (57, 46), (76, 46), (72, 49), (66, 52), (56, 53), (48, 54), (41, 57), (34, 57), (33, 53), (20, 53), (10, 57), (-1, 57))
A('.', (57, 31), (76, 31), (76, 47), (57, 47))
# ---- the fire, and what it turned into
A('~', (41, -1), (53, -1), (54, 2), (52, 4), (52, 8), (46, 8), (46, 6), (42, 6), (37, 6), (36, 4), (38, 3), (40, 1))
d.g[8:21, 46:52] = '='
A('=', (45, 21), (52, 21), (55, 25), (54, 30), (52, 34), (55, 38), (56, 44), (53, 49), (47, 52), (34, 52), (27, 49), (21, 51), (14, 55), (-1, 56), (-1, 33), (6, 34), (12, 38), (16, 43), (27, 44), (35, 45), (38, 42), (38, 37), (41, 32), (43, 27))
A('.', (3, 39), (8, 39), (11, 42), (11, 47), (8, 51), (3, 51), (2, 47), (2, 42))
A('`', (4, 41), (8, 41), (9, 43), (9, 47), (8, 49), (4, 49), (3, 46))
# ---- the streets
P(2, (10, 17), (22, 17), (33, 17), (45, 17)); P(2, (52, 16.5), (64, 16.5), (73, 17)); P(3, (22.5, 16), (22.5, 24)); P(3, (38.5, 16), (38.5, 27)); P(2, (11.5, 16), (11.5, 17)); P(3, (72.5, 17), (72.5, 27))
P(3, (44, 28.5), (22, 28.5), (13, 28.5)); T(3, (12, 28.5), (6, 29.5), (-1, 29)); d.g[27:32, 34:42] = '_'; d.g[32:36, 36:41] = '_'; d.g[36:39, 36:39] = '_'; P(3, (54, 28.5), (64, 28), (76, 28)); T(4, (38, 57), (38, 49)); P(2, (15, 41), (33, 41)); P(2, (22, 41), (22, 29)); P(2, (24.5, 41), (24.5, 40)); P(2, (30.5, 41), (30.5, 40))
T(3, (55, 48), (62, 48), (70, 48)); T(2, (59, 48), (59.5, 44), (72, 44))
A('.', (12, 51), (18, 50), (22, 52), (20, 55), (13, 55))                                              # the sand has started to come over it
COVER = d.text(); KEY = {}
EARTH4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f2'), K.P1('E_f3')]]
CUT = np.zeros((H, W), bool); CUT[31:47, 57:] = True; CUT[18:21, 46:52] = True                           # where they've cut into it, and where it went over the edge
SAND = np.zeros((H, W), bool)
class Glass(Dyed):
    """the same lines, but a face in the glass itself is black, and shines"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); g = lambda n: K.P1('gdc_' + n)
        for (x, y), k in R.items():
            if not CUT[y, x] or k != 's': continue
            n = 0
            while 's' in R.get((x, y - n - 1), '') and CUT[y - n - 1, x]: n += 1
            low = 's' in R.get((x, y + 1), '') and CUT[min(y + 1, H - 1), x]; row = 'lip' if not n else 'face' if low else 'base'
            L[1, y, x] = g(row + 'm')
        return R, fl
    def late(self, L):
        a = K.P1('gd_floor_00'); full = {int(L[1, y, x]) for y, x in ((45, 45), (28, 47))}                 # no two panes of it the same
        for y, x in np.argwhere(np.isin(L[1], list(full)) & (self.c == '=')): L[1, y, x] = K.P1('gd_g%d' % ((x * 5 + y * 3 + x * y // 7 + (y * y + x) // 5) % 4))
        super().late(L)
h = Glass(W, H, 61, rock('night'), "0-55| 0", COVER, KEY, wood=['x_dead_char', 'x_pine_char', 'x_dead_char'], water=('auto', 'Magma', 'pf'), roads=[('street', 'dusk'), ('patch', 'gd_floor_'), ('patch', 'E_floorpatch_')], steps='night', shade='e', hedge='char', ground=EARTH4)
# the terrace's edge
edge(h, 3, (0, 16), (8, 18), (31, 20), (44, 18), (54, 17), (63, 18), (70, 19)); edge(h, 2, (0, 17), (7, 19), (30, 21), (45, 19), (55, 18), (62, 19), (69, 20)); edge(h, 1, (0, 18), (6, 20), (29, 22), (46, 20), (56, 19), (61, 20), (68, 21))
# the hills it came out of, and the notch
edge(h, 4, (0, 9), (6, 6), (13, 3), (24, 4), (34, -1), (55, 3), (60, 4), (68, 6)); edge(h, 5, (0, 8), (5, 5), (12, 2), (25, 3), (33, -1), (56, 2), (61, 3), (69, 5)); edge(h, 6, (0, 7), (4, 4), (11, 1), (26, 2), (32, -1), (57, 1), (62, 2), (70, 4))
# the Bank, and the island
h.ht[32:36, 13:34] = 1; h.ht[36:43, 13:36] = 1
h.ht[d.area('?', (3, 40), (8, 40), (10, 42), (10, 47), (8, 50), (3, 50), (2, 47), (2, 42))] = 1
# the Vein
m = d.area('?', (57, 47), (57, 38), (59, 36), (61, 34), (65, 33), (68, 31), (76, 31), (76, 47)); far = ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
cap = np.array([4 if y < 39 else 3 if y < 40 else 2 if y < 43 else 1 for y in range(H)])[:, None]; h.ht[m] = np.minimum(far, cap)[m]; h.ht[34:43, :63] = np.minimum(h.ht[34:43, :63], 2); h.ht[34:43, :66] = np.minimum(h.ht[34:43, :66], 3)
# sand: what's been delivered, and what comes by itself
for b in ((7, 9, 9, 11), (15, 10, 17, 12)): SAND |= h.box(*b); h.ht[h.box(*b)] = 4
for p in (((2, 23), (6, 21), (11, 22), (13, 24), (9, 26), (3, 25)), ((12, 51), (18, 50), (22, 52), (20, 55), (13, 55))): m = d.area('?', *p); SAND |= m; h.ht[m] = np.maximum(h.ht[m], 1)
h.dyed = [(SAND, 'sand')]; h.rocky |= SAND; h.wild &= ~SAND
h.settle()
for x, y, w, n in ((21, 18, 3, 3), (37, 20, 3, 3), (71, 19, 3, 3), (27, 42, 3, 1), (21, 32, 2, 1), (4, 49, 3, 1), (59, 46, 3, 1), (72, 42, 2, 1)): h.flight(x, y, w, n, 'night')
h.bridge(45, 5, 52, 8, 'stone')
for n, x, y in (('td6', 11, 15), ('ap_pcred', 22, 15), ('tn1', 31, 15), ('ap_lab2', 58, 15),           # the weigh-house; the blowing shop, next the Kiln; the Guild
                ('tn2', 58, 26),                                                                       # Furnace Row, what's left of it
                ('tk3', 16, 38), ('tn0', 28, 39), ('hg64', 5, 47)): h.house(n, x, y)                    # the Bank: the glazier, the potter; and the house the fire went round
h.put('stt_tower_round', 32, 34); h.put('pillar_black', 64, 18); h.put('pillar_black', 66, 18)         # the bottle kiln; the two stacks
DOORS = {(11, 15): (11, 15), (24, 39): (28, 39), (30, 39): (16, 38), (5, 47): (5, 47)}
sq = lambda n, c, r: max(l[r][c] for l in K.STAMPS[n]['layers'])                                       # one square of a piece
# the Grand Kiln: a stepped tower, and a round-topped mouth in the foot of it with the fire behind
MOUTH = {(38 + c, 14 + r): sq('stt_gate_low', c, r) for c in (0, 1, 2) for r in (0, 1)}; FIRE = RC.vauto('pf', 'Magma', 0)
h.raws += [(1, 37 + c, 6 + r, sq('stt_tower_step', c, r)) for c in range(5) for r in range(10) if sq('stt_tower_step', c, r) and (37 + c, 6 + r) not in ((39, 14), (39, 15))]
h.raws += [(2, x, y, t) for (x, y), t in MOUTH.items() if x != 39] + [(z, 39, y, t) for y in (14, 15) for z, t in ((0, FIRE), (1, MOUTH[39, y]), (2, 505))]
h.knock = [(58, 15)]
# ---- things, and why
for n, x, y in (('wr_bonecart', 7, 13), ('hb_boxes', 16, 13), ('pf_pcsign', 18, 14),                                                                                    # the sand yard: carted in, weighed, tipped
                ('mn_rocking', 16, 6), ('hb_washline', 19, 4), ('pf_planter0', 14, 5), ('pf_planter2', 25, 7),                                    # the orphans' garden
                ('cr_teal_c', 27, 13), ('cr_clear_c', 28, 13), ('cr_clear_t', 28, 10), ('cr_teal_e', 27, 12), ('cr_clear_c', 26, 14), ('cr_teal_c', 29, 14), ('cr_clear_e', 29, 11), ('gd_shard2', 28, 14),      # the cullet: everything that came out wrong
                ('hb_boxes', 42, 14), ('lm_window', 44, 14), ('lm_window', 45, 14), ('hb_crates4', 32, 18), ('cv_cart', 42, 19), ('cv_tools', 41, 18),                                      # the Kiln's step
                ('lm_viewer', 53, 13), ('lm_viewer', 62, 12), ('mn_mirror', 63, 14), ('mn_mirror', 65, 14), ('pf_stonebench', 63, 11), ('hb_boxes', 67, 14),                                 # the guild tries things out before it buys them
                ('hb_crane', 70, 9), ('x_boulder_violet', 67, 9), ('x_boulder_violet', 74, 10), ('cv_cart', 70, 15), ('cr_grey_t', 73, 11), ('cr_grey_e', 69, 13),                                                 # the quarryman's yard
                ('pf_wagon', 10, 24), ('wr_tent_bone', 16, 22), ('hb_rugline', 13, 26), ('wr_firering', 15, 25), ('hb_boxes', 19, 22), ('hb_keg', 14, 23),                                                         # the caravan from Ossaria, waiting to be weighed
                ('pf_beacon', 28, 22), ('pf_logbench', 26, 25), ('pf_logbench', 29, 25), ('pf_logbench', 31, 23), ('cv_tools', 30, 23), ('hb_barrel2', 27, 23), ('lm_window', 34, 24), ('lm_window', 35, 24),           # where six people used to blow glass
                ('hb_keg', 55, 26), ('pf_logbench', 59, 27),                                                                                                      # Furnace Row
                ('wr_ban_ash', 69, 24), ('wr_ban_ash', 75, 23), ('fw_brazier', 70, 25), ('hb_keg', 74, 24), ('wr_sandbags', 66, 30), ('wr_sandbags', 67, 30), ('wr_supply', 67, 24),                                                  # the gate for the spit
                ('wr_ban_ash', 5, 26), ('fw_brazier', 4, 31), ('wr_sandbags', 8, 31), ('wr_sandbags', 9, 31),                                                                                                                           # the gate for the camp
                ('pf_signpost', 34, 32), ('hb_barrel2', 13, 37), ('hb_washline', 24, 32), ('pf_lantern', 23, 37), ('pf_lantern', 34, 38), ('hb_keg', 31, 39),                # the Bank
                ('pf_stall4', 46, 42), ('pf_stall1', 51, 40), ('lm_stall_c', 41, 40), ('mn_mirror', 44, 42), ('mn_mirror', 45, 42), ('mn_mirror', 49, 42), ('hb_rugline2', 50, 46), ('hb_boxes', 43, 41), ('lm_viewer', 54, 41), ('pf_signpost', 41, 49), ('pf_lantern', 44, 48), ('pf_lantern', 40, 45),    # the market
                ('lm_window', 53, 22), ('lm_window', 54, 22), ('lm_window', 55, 23), ('hb_barrel2', 53, 25),                                                                                                     # the annealing rack, and who keeps it warm
                ('hb_crane', 66, 47), ('cr_grey_t', 62, 48), ('cr_grey_t', 63, 48), ('cr_grey_e', 64, 49), ('cv_cart', 60, 48), ('cv_cart', 61, 44), ('cv_tools', 67, 44), ('lm_ladder', 68, 38), ('gd_spire', 73, 38), ('gd_shard0', 62, 39), ('gd_shard1', 69, 43), ('gd_shard2', 66, 40), ('gd_shard2', 64, 44), ('gd_shard0', 58, 42), ('x_boulder_violet', 71, 48),    # the Vein
                ('hb_washline', 6, 41), ('pf_planter1', 7, 48), ('hb_keg', 3, 47)): h.put(n, x, y)
for n, x, y in (('x_tree_glass', 42, 23), ('x_pine_glass', 53, 11), ('x_tree_glass', 54, 32), ('x_pine_glass', 44, 11), ('x_pine_glass', 56, 35), ('x_tree_glass', 55, 47), ('x_pine_glass', 32, 51), ('x_tree_glass', 28, 52), ('x_pine_glass', 10, 34), ('x_tree_glass', 12, 34), ('x_pine_glass', 23, 51),
                ('x_tree_glass', 66, 35), ('x_pine_glass', 70, 35), ('x_tree_glass', 73, 35), ('x_dead_char', 26, 9), ('x_pine_char', 62, 5), ('x_dead_char', 66, 11), ('x_dead_char', 60, 31), ('x_dead_char', 25, 22), ('x_dead_char', 28, 7), ('x_pine_char', 72, 31)): h.tree(n, x, y)
for x, y in ((39, 4), (40, 2), (32, 32), (64, 16)): h.put('fw_smoke_a', x, y)                           # one smoke on Furnace Row; there should be two
for n, x, y in (('gd_spill0', 7, 27), ('gd_spill1', 11, 27), ('gd_spill0', 4, 30), ('gd_spill1', 16, 25), ('gd_spill0', 17, 49), ('gd_spill1', 21, 49), ('gd_spill1', 11, 50), ('gd_spill0', 22, 51), ('gd_spill0', 13, 10), ('gd_spill1', 11, 9), ('gd_spill1', 14, 12), ('gd_spill0', 1, 37), ('gd_spill1', 0, 42), ('gd_spill0', 1, 48), ('gd_spill1', 3, 53),
                ('gd_crack0', 48, 9), ('gd_crack1', 49, 10), ('gd_crack0', 47, 11), ('gd_rope0', 50, 13), ('gd_rope1', 47, 15), ('gd_rope2', 49, 17), ('gd_rope1', 48, 24), ('gd_rope0', 46, 30), ('gd_rope2', 49, 35), ('gd_sheen0', 47, 27), ('gd_sheen1', 44, 36), ('gd_sheen2', 51, 33), ('gd_sheen3', 38, 47), ('gd_sheen0', 30, 47), ('gd_sheen2', 24, 46), ('gd_sheen1', 18, 47), ('gd_sheen3', 14, 42), ('gd_sheen2', 48, 48), ('gd_sheen0', 7, 36), ('gd_crack0', 66, 41), ('gd_crack1', 64, 41)): h.put(n, x, y)
# ---- who lives here
L = h.life
L('PALOSSAND', 13, 8, 'stands', face='down', why='has been one of the heaps since spring; the men have started stacking round it'); L('NUMEL', 16, 17, 'stands', face='left', why='waiting for the cart to be weighed')
L('KANGASKHAN', 17, 8, 'stands', face='down', why='came to help the Orphan-Keeper for a day'); L('CUBONE', 20, 7, 'sleeps', why='sleeps better out here'); L('PHANPY', 23, 6, 'grazes', why='one of the smaller ones'); L('MAGBY', 15, 8, 'stands', face='up', why='wants a go on the horse')
L('CARBINK', 29, 15, 'stands', face='down', why='sitting in the broken glass, being valuable, waiting for somebody to notice'); L('CARKOL', 33, 17, 'walks', [(26, 17)], face='left', why='fuel; brings itself')
L('SLUGMA', 48, 7, 'stands', face='down', why='on the weir, looking at the black side, where its grandmother went'); L('ELGYEM', 64, 12, 'stands', face='up', why='is what they saw through the telescope last Tuesday; it came to see who was looking')
L('GEODUDE', 71, 15, 'stands', face='right', why="the Quarryman's"); L('GEODUDE', 74, 13, 'stands', face='down', why="the Quarryman's as well"); L('GOLETT', 66, 16, 'walks', [(53, 16)], face='left', why='carries slabs from the crane to the guild, and does not drop them')
L('CAMERUPT', 18, 26, 'sleeps', face='left', why='walked here from Duneholt with a wagon on'); L('TRAPINCH', 11, 28, 'stands', face='up', why='came in with the sand'); L('HOUNDOOM', 8, 28, 'stands', face='right', why="the Watchman's")
L('ROLYCOLY', 30, 24, 'stands', face='up', why='next to the cold furnace, ready')
L('MRMIME', 38, 46, 'walks', [(33, 47)], face='right', why='carrying a big pane, very carefully; there is no pane'); L('SUDOWOODO', 44, 45, 'stands', face='up', why='has never seen a tree that good-looking'); L('ESPURR', 50, 44, 'stands', face='left', why='has been staring at the same mirror since they opened, and the mirror is going to blink first')
L('BRONZOR', 48, 44, 'stands', face='down', why='one of the mirrors is not a mirror')
L('ONIX', 73, 44, 'stands', face='left', why='does the first cut'); L('RHYHORN', 64, 51, 'walks', [(58, 49)], face='left', why='pulls what Onix cuts'); L('GOLETT', 71, 45, 'walks', [(62, 45)], face='left', why='the second shift; there has only ever been one shift')
L('VIBRAVA', 30, 44, 'flies', [(8, 37), (20, 53), (44, 34)], why='likes the noise its wings make over the glass'); L('TORKOAL', 8, 46, 'sleeps', face='down', why='it lives here; it has not occurred to anybody that this may be why the fire went round')
L('MUDBRAY', 66, 26, 'stands', face='right', why='in front of the supply wagon, ready since dawn'); L('GIBLE', 61, 50, 'stands', face='up', why='has bitten the slab, and is thinking about it')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
