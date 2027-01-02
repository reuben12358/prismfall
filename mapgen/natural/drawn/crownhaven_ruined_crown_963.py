"""Crownhaven, the Ruined Crown (963).
ONE SENTENCE   It's the top of the capital the moment after it broke, and it hasn't finished falling: the summit has come apart in pieces, and the court is still standing on them in glass, in its rows, watching.
THE BIG THING  The crack.  It comes in at the top right, goes under the King's floor and down between the court and the garden, and out at the bottom left, with nothing in it.  Half the crown is on one side of
               it and half on the other.  The way over is the grand stair, which was half way down when everything stopped.
WHO            What the King collected, and what looks after it.  None of it has been let go.
SMALL PLACES   1. the gate, in two halves, a guard still on each      2. the court, in glass, and who's looking for a face in it      3. the southern pylon and the Chain
               4. the King's garden, torn off with the lawn still mown, and his collection stood out on it      5. the ring
               6. the eighteen pylons: count them.  Seven where they were, the rest on their way down
WHAT IT'S BUILT OF   the capital: the gate is the same white arch between two round towers as the one you came in by down the hill (stw_), only it's been pulled in half and the halves have drifted; and the tower that went over the edge
               is one of the palace's own two (stw_tower_step), so you can see where you are, and how much of it has gone.
The heights are only for the ink: each piece has a rim on three sides and hangs down in the dark on the fourth."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 48, 44
T4 = lambda *n: [K.P1(x) for x in n]
FLOOR = dict(plaza=T4('lm_plaza0', 'lm_plaza1', 'lm_plaza1', 'lm_plaza0'), pave=T4('lm_pave0', 'lm_pave1', 'lm_pave2', 'lm_pave3'), low=T4('lm_low0', 'lm_low1', 'lm_low2', 'lm_low3'), lawn=[K.SH_GRASS[0][0], K.SH_GRASS[0][1], K.SH_GRASS[1][0], K.SH_GRASS[1][1]])
lv = np.zeros((H, W), int); fl = np.full((H, W), '', object); shape = lambda p: Canvas(W, H, '.').area('#', *p)
def piece(top, ground, crown, *under):
    """a piece of the summit: the floor on it, then what hangs under it, a line at a time, each drawn by hand"""
    for n, p in enumerate(under, 1): m = shape(p); lv[m] = np.maximum(lv[m], top - n)
    m = shape(crown); lv[m] = np.maximum(lv[m], top); fl[m] = ground
# ---- the gate's piece, and the garden that's still hanging on to it by a corner
piece(6, 'low', [(12, 38), (16, 35.5), (20, 35), (33, 34), (38, 36.5), (36, 40), (30, 40), (28, 42), (28.5, 45), (10, 45), (9, 42)], [(28, 39), (36, 38.5), (36, 41), (31, 41.5), (29, 45)], [(30, 40), (35, 40), (33, 43), (30, 44)], [(31, 42), (33.5, 42), (31.5, 45)])
piece(6, 'lawn', [(30, 26), (32, 23.5), (36, 24), (38, 22), (43, 22.5), (46, 26), (45.5, 31), (42, 33), (39, 33.5), (37, 38), (32, 37), (31, 33), (28.5, 29)],
      [(38, 31), (46, 29), (45.5, 33), (42, 34), (39.5, 35), (38, 38)], [(40, 33), (45, 32), (44, 34.5), (41, 35.5)])
# ---- the court, and the King's floor over it
piece(6, 'pave', [(2, 26), (6, 23.5), (10, 22), (13, 23.5), (17, 21), (28, 21), (29, 25), (27.5, 29), (24, 30.5), (18, 31), (15, 29.5), (9, 30.5), (4, 30)],
      [(3, 28), (9, 29.5), (15, 28.5), (18, 30), (27, 28), (27.5, 30.5), (24, 32), (18, 32), (14, 31), (9, 32), (4, 31)], [(4, 30), (13, 30), (13.5, 32.5), (9, 33.5), (4.5, 32.5)], [(5, 32), (12, 31.5), (11, 35), (6, 34.5)], [(6, 34), (11, 33.5), (9, 38), (7, 37)], [(7, 36), (9.5, 36), (8, 41)], [(18, 31), (21, 31), (20, 34)])
piece(9, 'plaza', [(8, 11.5), (12, 7), (16, 5.5), (19, 3.5), (27, 4), (29, 6), (28.5, 8.5), (31, 10), (35, 8.5), (38, 11), (37, 15), (34, 18), (30, 18), (27.5, 20), (17, 20), (13, 18.5), (9, 17.5), (7, 14)],
      [(8, 15), (13, 17), (17, 19), (27, 19), (30, 17), (37, 13), (37.5, 16), (34, 19), (30, 19.5), (28, 21), (17, 21), (12, 20), (9, 19)], [(9, 18), (13, 18.5), (17, 20), (28, 20), (31, 18), (36.5, 16), (35, 19.5), (31, 20.5), (28, 22), (17, 22), (12, 21), (10, 20)],
      [(30, 18), (35, 18), (34, 21), (31, 22)], [(31, 20), (34, 19.5), (32, 24)], [(9, 19), (13, 19), (12, 22)])
# ---- the bits, on their way somewhere: a corner of the ring, the other half of the gate, somebody's tower, somebody's bench
piece(5, 'plaza', [(34, 2), (37, 0.5), (42, 1), (43, 4), (40, 6), (35, 5)], [(35, 4), (43, 3), (42, 6), (39, 7.5), (35.5, 6)], [(37, 6), (41, 5.5), (39, 9)])
piece(5, 'pave', [(0, 12), (3, 10), (7, 11), (6.5, 16), (3, 17.5), (0, 16)], [(0, 15), (6.5, 15), (5, 18), (1, 18)], [(1, 17), (5, 17), (3.5, 20)], [(2, 18), (4, 18), (3, 22)])
piece(5, 'low', [(36.5, 41), (40, 40), (46, 40.5), (46.5, 45), (36, 45)])
piece(5, 'low', [(1, 40), (4, 39), (7, 41), (5, 43), (2, 43)], [(1.5, 42), (6.5, 41), (4, 45)])
piece(5, 'lawn', [(41, 12), (45, 11), (47, 14), (44, 16.5), (41, 15.5)], [(41, 14), (47, 13), (45, 17.5), (42, 17)], [(42.5, 16), (45, 16), (43.5, 19.5)])
# ---- the carpet, from the gate to the ring, and the garden walk
CARPET = [(x, y) for y in (*range(36, 44), *range(22, 30), *range(16, 19)) for x in range(21, 26)]
walk_ = Canvas(W, H, '.'); walk_.run('=', 2, (33, 37), (34, 33), (32, 30), (33, 27), (37, 25)); WALK = (walk_.g == '=')
d = Canvas(W, H, '.')
h = Sketch(W, H, 55, rock('sand'), "0-43| 0", d.text(), {}, water=('auto', 'Sea deep', 'rejuvenation'), steps='sand', shade='n')
h.ridges = True; g = fl != ''
h.ht = lv.copy(); rl = h.roles(); h.ht[:] = 0
ROCK = {9: rock('sand'), 8: rock('sand'), 7: rock('brown'), 6: rock('sand'), 5: rock('sand'), 4: rock('brown'), 3: rock('night'), 2: rock('night'), 1: rock('night')}
SKY = [K.P1('lm_deep0'), K.P1('lm_deep3')]
STAR = {(3, 4): 1, (9, 2): 4, (13, 1): 2, (31, 2): 5, (45, 8): 1, (39, 12): 2, (30, 7): 4, (1, 7): 5, (5, 21): 2, (1, 33): 1, (15, 34): 4, (47, 20): 2, (39, 19): 1, (26, 33): 5, (17, 33): 2, (0, 37): 4, (46, 35): 5, (23, 1): 1, (6, 6): 2, (40, 9): 4, (37, 20): 5, (2, 24): 4, (29, 32): 1, (47, 1): 2, (8, 43): 5, (14, 3): 5, (33, 6): 2, (10, 36): 1}
STEPS_ = {(x, y) for y in (19, 20, 21) for x in range(21, 26)} | {(x, y) for x0, x1, y in ((21, 25, 29), (21, 25, 30), (21, 25, 31), (21, 24, 32), (22, 25, 33), (21, 25, 34), (21, 25, 35)) for x in range(x0, x1 + 1)}
def ink():
    s2 = shapes(WALK & g)
    for y in range(H):
        for x in range(W):
            n = int(lv[y, x]); sky = K.P1('lm_deep%d' % STAR[x, y]) if (x, y) in STAR else SKY[(x * 7 + y * 3) % 2]
            if (x, y) in STEPS_: h.raws += [(0, x, y, sky if n == 0 else FLOOR['pave'][0]), (1, x, y, K.P1('st_sand%d' % (0 if (x - 1, y) not in STEPS_ else 2 if (x + 1, y) not in STEPS_ else 1))), (2, x, y, 0)]; continue
            if n == 0: h.raws += [(0, x, y, sky), (1, x, y, 0), (2, x, y, 0)]; continue
            r = rl.get((x, y)); near = lv[max(0, y - 1):y + 2, max(0, x - 1):x + 2]; f = ROCK[n]; top = FLOOR[fl[y, x]][(y % 2) * 2 + x % 2] if g[y, x] else f['rock']['c']
            if r: h.raws += [(0, x, y, sky if (near == 0).any() else top), (1, x, y, f['rock'][r])]
            elif (x, y) in CARPET: h.raws.append((0, x, y, K.P1('lm_carpet_' + ('w' if x == 21 else 'e' if x == 25 else 'c'))))
            elif WALK[y, x]: h.raws += [(0, x, y, top), (1, x, y, themes.TINT['street_warm'][0] + int(s2[y, x]))]
            else: h.raws.append((0, x, y, top))
ink()
def half(cols, x, y):
    """as much of the arch as is left on this side: its parapet, its curve, and then nothing"""
    for i, c in enumerate(cols):
        h.bit('stw_bridge_land', 0, 0, (x + i, y))
        for r in (0, 1): h.bit('stw_arch_flat', c, r, (x + i, y + 1 + r))
half((0, 1), 19, 38); half((3, 4), 39, 39)
for n, x, y in (# the ring, the glass he came through, and the pylons that are still where they were
                ('lm_sun', 21, 11), ('lm_core', 22, 6), ('mn_mirror', 20, 8), ('mn_mirror', 26, 8), ('lm_pylon', 14, 13), ('lm_pylon', 11, 8), ('lm_pylon', 17, 4), ('lm_pylon', 26, 3), ('lm_pylon', 30, 9), ('lm_pylon_off', 34, 11), ('lm_pylon_off', 30, 13),
                ('lm_pylon_off', 36, 0), ('lm_pylon_off', 39, 1), ('lm_pylon', 3, 10), ('lm_pylon', 17, 22), ('lm_pylon_off', 41, 29),
                ('lm_fixed1', 18, 12), ('lm_fixed4', 28, 12), ('lm_banner', 19, 20), ('lm_banner', 27, 20),
                # what he's collected that isn't alive
                ('mn_trunk', 10, 13), ('mn_trunk', 11, 13), ('mn_trunk_open', 9, 14), ('cr_yellow_c', 12, 13), ('cr_yellow_c', 10, 15), ('lm_cradle_plate', 13, 11), ('mn_armour', 10, 11), ('mn_bust', 17, 16),
                # the colonnade, what there is of it
                ('nr_col', 32, 10), ('nr_colfall', 32, 16), ('S_rubble1', 35, 16),
                # the court, in its rows.  One of them had started to move
                ('lm_fixed2', 8, 23), ('lm_fixed0', 10, 23), ('lm_fixed3', 12, 23), ('lm_fixed2', 14, 23), ('lm_fixed4', 6, 25), ('lm_fixed1', 8, 26), ('lm_fixed7', 10, 26), ('lm_fixed5', 13, 24), ('lm_fixed3', 5, 27), ('lm_fixed0', 27, 22), ('lm_fixed4', 27, 25),
                ('fw_brazier', 20, 27),
                # the gate, and the half of it that has stayed
                ('stw_tower_round', 17, 36), ('stw_tower_round', 41, 37), ('stw_wall_ruin', 10, 39), ('stw_rubble', 20, 41), ('stw_rubble', 27, 37), ('stw_rubble', 38, 42), ('nr_ruin', 26, 38), ('nr_col', 34, 37), ('mn_shards', 27, 40), ('mn_shards', 15, 42),
                # the garden: the fountain has stopped in the air, and the hedges are still square
                ('lm_fountain', 37, 24), ('lm_topiary', 31, 27), ('lm_topiary', 31, 30), ('lm_topiary', 36, 29), ('lm_topiary', 36, 32), ('lm_topiary', 34, 24), ('lm_topiary', 44, 24), ('lm_planter3', 38, 31), ('nt_azalea0', 43, 27), ('nt_azalea1', 43, 29), ('lm_bench', 34, 34), ('nt_azalea0', 32, 35),
                # the bits
                ('stw_tower_step', 1, 32), ('lm_tree', 43, 11), ('lm_bench', 4, 15), ('mn_statue', 1, 13), ('mn_shards', 40, 3),
                # the crack, where it has got into the stone
                *[('gd_crack%d' % k, x, y) for k, x, y in ((0, 26, 18), (1, 28, 16), (0, 33, 14), (1, 36, 11), (1, 20, 18), (1, 26, 24), (0, 27, 27), (1, 19, 29), (0, 16, 28), (1, 7, 28), (0, 4, 27), (0, 27, 35), (1, 30, 36), (0, 14, 39), (1, 13, 41), (0, 30, 29), (1, 33, 32), (0, 42, 41), (1, 37, 3), (0, 26, 42), (1, 20, 25), (1, 24, 9))],
                *[('lm_bleed%d' % k, x, y) for k, x, y in ((0, 21, 10), (1, 25, 9), (2, 24, 10), (0, 20, 10), (1, 26, 11), (2, 18, 9), (0, 28, 6), (1, 16, 11))]): h.put(n, x, y)
# ---- and what has gone over: six more pylons, four of the court, a lamp, a chair for somebody important
for n, x, y in (('lm_pylon_off', 39, 17), ('lm_pylon_off', 45, 5), ('lm_pylon', 10, 0), ('lm_pylon_off', 31, 1), ('lm_pylon', 15, 32), ('lm_pylon_off', 45, 18), ('lm_pylon_off', 44, 36), ('lm_fixed6', 28, 31), ('lm_fixed5', 12, 36), ('lm_fixed2', 7, 38), ('lm_fixed7', 39, 9), ('nr_colfall', 5, 7), ('lm_junk0', 27, 33), ('mn_chandelier', 23, 1), ('mn_plinth', 47, 34), ('nr_col', 8, 42)): adrift(h, n, x, y)
L = h.life
L('GOLURK', 14, 42, face='down', why='guards this half of the gate')
L('GOLURK', 44, 42, face='down', why="guards that half of the gate.  It has noticed that it's further away than it was, and nobody has told it what to do about that")
L('FURFROU_7', 3, 14, face='right', why='was told to wait by the bench.  It is waiting.  It can see her from there, in the second row')
L('YAMASK', 7, 24, 'flies', [(9, 25), (11, 24), (12, 27), (9, 28), (6, 27)], why='goes along the rows holding up its mask to every face, to see if it fits')
L('AEGISLASH', 19, 15, face='right', why="the King's own.  It hasn't been put down in three hundred years")
L('DOUBLADE', 27, 16, face='left', why='the same, on his other side')
L('GHOLDENGO', 12, 15, face='right', why='keeps the treasury, and is most of it')
L('GIMMIGHOUL_1', 11, 16, 'walks', [(16, 16)], why='brings the coins back one at a time when they roll')
L('GIMMIGHOUL_1', 19, 17, face='left', why='has found one that rolled')
L('SABLEYE', 33, 14, face='right', why='has eaten the light out of that pylon and is looking at the next')
L('ARCANINE_1', 33, 30, face='down', why='in the collection.  Nobody outside has seen one like it for three hundred years')
L('SAMUROTT_1', 36, 27, face='left', why='in the collection, next along')
L('DECIDUEYE_1', 39, 30, face='right', why='in the collection, and has its back to the others')
L('LILLIGANT_1', 44, 26, face='left', why='in the collection.  She practises when she thinks nobody can see')
L('GOODRA_1', 35, 36, face='down', why='in the collection.  Has got as far as the end of the lawn, and stopped at the edge of it from habit')
L('UNOWN_17', 8, 35, 'flies', [(8, 36)], why='R')
L('UNOWN_20', 10, 35, 'flies', [(10, 36)], why='U')
L('UNOWN_8', 12, 35, 'flies', [(12, 36)], why='I')
L('UNOWN_13', 14, 35, 'flies', [(14, 36)], why='N')
L('SOLROCK', 18, 9, 'flies', [(23, 5), (29, 9), (29, 15), (18, 16)], why="goes round the ring the way the sun did, in the King's day")
L('LUNATONE', 29, 15, 'flies', [(18, 16), (18, 9), (23, 5), (29, 9)], why='goes round opposite it')
L('CHANDELURE', 27, 30, 'flies', [(27, 34), (19, 34), (19, 30)], why='hangs over the broken stair and lights it, for whatever people are worth to it')
