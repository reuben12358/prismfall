"""Cinder Cape Warfort (927).
ONE SENTENCE   It's a runway with a fort built round it: the dragons live in the cliff at one end, the sea's at the other, and everything else on the cape has to look both ways and cross.
THE BIG THING  The run.  A burnt strip from the lairs in the west to the two iron ramps in the east, as wide as a wing on each side, dead level, with nothing standing on it.  The road from the gate to the keep
               crosses it, and there's a man there whose whole job is that.
WHO            Dragons, whoever feeds dragons, whoever wants to be a dragon, and whoever eats what dragons leave.
SMALL PLACES   1. the lairs, and what's outside each door      2. the crossing      3. the little ramp, where the Bagon practise      4. the smithy yard and the bonfire
               5. the gate and the fire ditch, with its sluice      6. the signal terrace      7. the two iron ramps
0 the sea and the ditch, 1 the signal terrace, 2 the run and the yards, 4 the keep's hill, up to 8 the crag behind it.

WHAT IT IS BUILT OF   Stone where it's meant to stay, canvas where it isn't.  The wall at the south gate goes from one edge of the rock to the other now; it used to be a palisade.
NOBODY ELSE HAS   The Citadel Keep: a stone box with a walk round the roof, a square tower at each corner of its front, and a black dragon on top of it that isn't one of theirs.  Nobody put it there.  The box was built
               round it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 80, 60
lv = np.zeros((H, W), int); kind = np.full((H, W), 'u', object); m_ = lambda p: Canvas(W, H, '.').area('#', *p)
def land(k, n, *polys):
    """ground of one kind, n lines up, by its corners"""
    for p in polys: m = m_(p); kind[m & (lv < n)] = k; lv[m] = np.maximum(lv[m], n)
# ---- the cape: red cinder, slumped into the sea on the east.  The signal terrace is the lowest line of it
land('u', 1, [(-1, -1), (52, -1), (54, 2.5), (60, 5), (61, 9), (65, 11.5), (66, 16), (65, 20), (67.5, 24), (66, 28), (67, 33), (63.5, 35), (62, 38.5), (63.5, 42), (60, 46.5), (54, 48.5), (49, 47), (45.5, 43), (46, 40), (-1, 40)])
land('u', 2, [(-1, -1), (51, -1), (52.5, 3.5), (58.5, 6), (60, 10), (63.5, 12.5), (64.5, 17), (64, 21), (66, 25), (64.5, 29), (65, 32.5), (61, 34.5), (56, 37), (48, 37), (44, 39), (-1, 39)])
land('u', 3, [(-1, -1), (50, -1), (51, 5), (49, 9), (50, 14), (48, 18), (44, 19), (42, 20.8), (35, 20.8), (35, 20), (13, 20), (12, 21), (8, 20.5), (6, 25), (7, 31), (4, 35), (5, 39), (-1, 39)]); land('u', 4, [(-1, -1), (49, -1), (50, 5), (47.5, 9), (48.5, 13), (46.5, 16.5), (43, 17.5), (41, 19.8), (36, 19.8), (35, 19), (27, 19), (24, 17.8), (20, 17.8), (18, 19), (12, 19), (8, 18), (5, 22), (4.5, 27), (5.5, 31), (2.5, 34), (3, 39), (-1, 39)])
land('u', 5, [(-1, -1), (49, -1), (47, 3), (41, 4.5), (36, 3.5), (24, 4), (17, 6), (11, 5.5), (10, 11), (7, 16), (4, 20), (3, 26), (4, 30), (1, 34), (1.5, 39), (-1, 39)]); land('u', 6, [(-1, -1), (47, -1), (44, 2), (38, 3), (33, 2), (22, 2.5), (16, 4.5), (9, 4), (8.5, 10), (5, 15), (2, 19), (1.5, 25), (2, 29), (-1, 33)])
land('u', 7, [(-1, -1), (26, -1), (17, 1), (12, 2.5), (6, 2), (4, 6.5), (2, 10), (-1, 12)]); land('u', 8, [(-1, -1), (10, -1), (7, 1), (2, 1.5), (0.5, 5), (-1, 6)])
# ---- the gate's own rock, which is the end of the Wyrmtongue
land('b', 1, [(12, 43), (37, 43), (39.5, 47), (37, 51), (39, 56), (38, 61), (12, 61), (14, 55), (11, 50)]); land('b', 2, [(13, 44), (36, 44), (38, 47), (35.5, 51.5), (37.5, 56), (36.5, 61), (13.5, 61), (15.5, 55), (12.5, 50)])
# ---- the stones that stick up out of the sea there
land('s', 1, [(3, 43), (7, 42.5), (9, 45), (7, 48), (3, 47.5), (1, 45)], [(5, 53), (9, 51.5), (11, 54), (9, 57.5), (5, 57)], [(-1, 50), (2, 50), (3, 53), (0, 55), (-1, 55)])
land('s', 1, [(70, 4), (74, 3), (76, 6), (73, 9), (70, 8)], [(47, 53), (51, 51), (55, 53), (53, 57), (48, 57)], [(72, 45), (76, 44), (77, 48), (73, 49.5)], [(68, 54), (71, 53.5), (72, 57), (68, 57.5)])
d = Canvas(W, H, '~'); d.area('%', (-1, 38), (39, 38), (41, 44), (39, 49), (30, 45), (13, 46), (14, 61), (-1, 61)); fire = d.g == '%'; d.g[lv > 0] = '.'
# ---- the run, and the road that has to cross it
F = lambda k, *p: d.area(k, *p, on='.')
F('=', (8, 21.5), (20, 20.8), (27, 22), (45, 21), (53, 17.5), (68, 17), (68, 22), (60, 23), (60, 27), (68, 27), (68, 32), (55, 32), (45, 29), (28, 29), (18, 30), (10, 28), (7, 25))
d.run('_', 6, (25, 61), (25, 45), on='.'); d.run('_', 4, (25, 45), (25, 35), (27, 32), (30, 29), on='.'); d.run('_', 6, (31, 21), (31, 16), on='.'); d.run('_', 3, (33, 34), (42, 34), (49, 34), (52, 36), (52, 41), (54, 44), on='.'); d.run('_', 3, (25, 36), (19, 35), (13, 35), on='.')
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (9, 9), (14, 6), (22, 5), (23, 8), (17, 13), (12, 17), (8, 17)); G('r', (36, 4), (46, 4), (49, 7), (45, 7), (38, 5.5)); G('a', (18, 13), (24, 11), (24, 17), (19, 17)); G('r', (51, 1), (54, 4), (59, 7), (62, 13), (59, 14), (55, 9), (51, 7)); G('a', (49, 13), (53, 12), (55, 15), (51, 18), (45, 20), (47, 17))
G('r', (6, 30), (11, 30), (14, 32), (11, 37), (5, 38), (5, 33)); G('a', (34, 30), (45, 30), (53, 33), (57, 33), (55, 35), (48, 32.5), (36, 32.5)); G('r', (58, 33), (64, 32), (61, 34.5), (56, 36.5), (53, 36.5)); G('r', (46, 40), (50, 39), (50, 44), (52, 47), (49, 46.5), (46, 43)); G('r', (57, 38), (61, 38), (62.5, 42), (58, 46), (56, 47), (57, 42)); G('a', (39, 36), (48, 35.5), (47, 37), (41, 38))
G('a', (13, 45), (18, 45), (18, 50), (15, 52), (13, 49)); G('a', (31, 45), (36, 45), (37, 47), (34, 52), (32, 49)); G('o', (15, 55), (20, 56), (20, 61), (14, 61)); G('a', (29, 56), (36, 55), (36, 61), (31, 61))
COVER = d.text(); KEY = dict(a='tg_ash', r='tg_rust', o='tg_red')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]; g4 = [G4[0][0], G4[0][1], G4[1][0], G4[1][1]]
h = Sketch(W, H, 61, rock('rust'), "0-59| 0", COVER, KEY, water=('auto', 'Sea deep', 'rejuvenation'), pond=('auto', 'Magma', 'pf'), roads=[('street', 'iron'), ('patch', 'L_floorpatch_')], steps='rust', shade='n', ground=G4)
h.ht = lv.copy(); h.ridges = True; h.settle(); lv = h.ht; h.wet = np.isin(h.c, ['~', '%']) & (lv == 0)
h.flight(28, 18, 6, 2, 'rust'); h.flight(50, 36, 4, 1, 'rust')
FAM = dict(u=rock('rust'), b=rock('basalt'), s=rock('basalt')); rl = h.roles(); SEA, FIRE = RC.vauto('rejuvenation', 'Sea deep', 0), RC.vauto('pf', 'Magma', 0); L4 = [K.P1('L_f%d' % i) for i in range(4)]
IRON = {(x, y) for y in range(38, 45) for x in range(23, 27)} | {(x, y) for y in (*range(18, 22), *range(28, 32)) for x in range(62, 75)}
def ink():
    st = {(x + i, y + j) for x, y, w, n, _ in h.flights for i in range(w) for j in range(n)}
    for y in range(H):
        for x in range(W):
            if (x, y) in IRON: h.raws += [(0, x, y, K.P1('lm_grate')), (1, x, y, 0), (2, x, y, 0)]; continue
            f = FAM[kind[y, x]]
            if lv[y, x] == 0: h.raws.append((1, x, y, FIRE if fire[y, x] else SEA)); continue
            if (x, y) in st: continue
            r = rl.get((x, y)); near = lv[max(0, y - 1):y + 2, max(0, x - 1):x + 2] == 0; hot = fire[max(0, y - 1):y + 2, max(0, x - 1):x + 2]; bare = lv[y, x] >= 5 or kind[y, x] == 's'; top = L4[(y % 2) * 2 + x % 2] if kind[y, x] == 'b' else g4[(y % 2) * 2 + x % 2]
            if r: h.raws += [(0, x, y, (FIRE if (near & hot).any() else SEA) if near.any() and lv[y, x] == 1 else f['rock']['c'] if bare else top), (1, x, y, f['rock' if bare or near.any() else 'grass'][r])]
            elif bare: h.raws.append((0, x, y, f['rock']['c']))
            elif kind[y, x] == 'b': h.raws.append((0, x, y, top))
ink()
# ---- what holds the ramps up, and keeps you on them
for y0 in (22, 32): h.raws += [(2, x, y0, K.P1('pr_leg%d' % (1 if x % 3 else 0))) for x in range(66, 75)]
h.raws += [(2, x, y, 505) for x in range(64, 76) for y in (17, 27) if lv[y, x] == 0] + [(2, 75, y, 505) for y in (*range(17, 23), *range(27, 33))] + [(2, x, y, 505) for x, y in ((64, 22), (65, 22), (64, 32), (65, 32), (66, 22), (66, 32)) if lv[y, x] == 0]
h.raws.append((2, 61, 39, 505))
sq = lambda n, c, r: max(l[r][c] for l in K.STAMPS[n]['layers'])                                       # one square of a piece
def stone(cells, z=1): h.raws += [(z, x, y, sq(*p)) for (x, y), p in cells.items() if sq(*p)]
M, W_, C_ = 'stt_wall_m', 'stt_wall_windows', 'stt_wall_corners'
# the Keep: the walk round its roof, the roof, and the front of it with the way in
keep = {(26, 4): (C_, 2, 2), (35, 4): (C_, 1, 2)}; keep.update({(x, 4): (C_, 3, 2) for x in range(27, 35)})
for y in (5, 6, 7): keep.update({(26, y): ('stt_wall_v2', 0, 0), (35, y): ('stt_wall_v', 0, 0)}); keep.update({(x, y): ('td10', 1, 1) for x in range(27, 35)})
for y, r in ((8, 0), (9, 1), (10, 1), (11, 1), (12, 1), (13, 2)): keep.update({(x, y): ('stt_wall_w' if x == 26 else 'stt_wall_e' if x == 35 else M, 0, r) for x in range(26, 36)})
keep.update({(x0 + c, 9 + r): (W_, k + c, r) for x0, k in ((27, 3), (32, 3)) for c in (0, 1, 2) for r in (0, 1)})
way = {(29 + i, 11 + r): ('stt_arch_wide', c, r) for i, c in enumerate((0, 1, 3, 4)) for r in (0, 1, 2)}
stone({k: p for k, p in keep.items() if k not in way}); stone(way, 2)
h.raws += [(z, x, y, t) for x in (29, 30, 31, 32) for y in (11, 12, 13) for z, t in ((0, sq('gl_tower', 2, 4)), (1, 505 if x in (30, 31) else 0))]      # you can see into it as far as the dark
# the south gate, as wide as the road, and the wall either side of it
stone({(x, y): (M, 0, r) for x in (*range(14, 19), *range(31, 36)) for y, r in ((49, 0), (50, 1), (51, 1), (52, 2))}, 2)
stone({(21 + i, y): p for i, c in enumerate((0, 1, 2, 2, 2, 2, 3, 4)) for y, p in ((49, ('stt_bridge_land', 0, 0)), (50, ('stt_arch_wide', c, 0)), (51, ('stt_arch_wide', c, 1)), (52, ('stt_arch_wide', c, 2)))}, 2)
for n, x, y in (# the keep, the guard round it and the Quartermaster's pile
                ('stt_tower_sq', 23, 9), ('stt_tower_sq', 36, 9), ('dragon_black', 29, 2), ('wr_ban_ash', 27, 14), ('wr_ban_ash', 34, 14), ('wr_wartent', 13, 8), ('fw_brazier', 18, 10), ('fw_brazier', 12, 10), ('wr_tally', 18, 13),
                ('wr_supply', 36, 14), ('hb_boxes2', 39, 12), ('hb_crates4', 35, 17), ('hb_barrel2', 43, 14), ('wr_sacks', 40, 16), ('wr_sacks', 41, 16),
                # the barracks: two ranks of two, because it's an army
                ('wr_tent_r', 41, 5), ('wr_tent_r', 45, 5), ('wr_tent_r', 41, 10), ('wr_tent_r', 45, 10), ('wr_rack', 44, 6), ('wr_rack', 44, 11),
                # the lairs
                ('nt_cave_sh', 9, 18), ('nt_cave_sh', 14, 17), ('nt_cave_sh', 20, 16), ('cv_nest', 8, 21), ('cv_nest', 13, 20), ('wr_bones0', 17, 21), ('wr_bones1', 12, 22), ('wr_bones0', 19, 20),
                # the crossing
                ('wr_picket', 27, 20), ('wr_picket', 34, 20), ('wr_picket', 27, 30), ('wr_picket', 33, 30), ('cv_nest', 19, 21),
                # the high corner: launch control, the wind, and where the Bagon land
                ('hb_wheelhouse', 54, 9), ('pf_sigpole', 58, 14), ('hb_washline', 53, 7), ('wr_sacks', 50, 14), ('wr_sacks', 51, 14), ('wr_sacks', 50, 15), ('wr_sacks', 51, 15), ('wr_sacks', 52, 15), ('pf_logbench', 57, 12),
                # between the ramps
                ('pf_signpost', 60, 25), ('pf_beacon', 61, 23), ('wr_ban_ash', 63, 23), ('hb_barrel2', 62, 26),
                # the smithy yard: engines this side of the road, wagons that side
                ('wr_trebuchet', 36, 30), ('wr_trebuchet', 40, 30), ('wr_treb_broken', 44, 35), ('sh_campfire', 28, 34), ('wr_supply', 38, 35), ('hb_crates4', 40, 37), ('x_boulder_rust', 47, 30), ('x_boulder_rust', 49, 31), ('cv_tools', 43, 32), ('lm_gen', 35, 36),
                # the medic, and dinner
                ('wr_tent_w', 21, 31), ('wr_tent_bone', 16, 31), ('hb_tables', 12, 33), ('hb_washline', 8, 32), ('wr_tripod', 15, 36), ('hb_barrel2', 11, 36), ('hb_keg', 11, 34),
                # the ditch
                *[('wr_stakes', x, 37) for x in (6, 7, 8, 9, 10, 11, 12, 13, 17, 18, 19, 20, 21, 22, 28, 29, 30, 31, 32, 33, 34)], ('cv_sluice', 14, 37), ('cv_sluice', 16, 37), ('wr_picket', 22, 35), ('wr_picket', 27, 36),
                # the gate
                ('stt_tower_round', 19, 47), ('stt_tower_round', 29, 47), ('pf_signpost', 28, 46), ('wr_sandbags', 19, 46), ('wr_sandbags', 20, 46), ('hb_boxes', 32, 47), ('wr_rack', 17, 47),
                ('pf_wagon', 28, 57), ('hb_boxes', 31, 57), ('wr_supply', 18, 57), ('fw_brazier', 21, 55), ('fw_brazier', 28, 54),
                # the signal terrace
                ('wr_dial', 54, 42), ('hb_keg', 55, 42), ('wr_telegraph', 48, 40), ('wr_telegraph', 57, 40), ('wr_telegraph', 60, 38), ('hb_shed', 50, 43), ('lm_gen', 56, 45), ('pf_stonebench', 58, 45), ('cv_lamp_on', 50, 37), ('cv_lamp_on', 55, 37),
                # stone at the foot of things
                ('x_boulder_rust', 7, 27), ('x_boulder_rust', 45, 18), ('x_boulder_rust', 51, 3), ('x_boulder_basalt', 14, 46), ('x_boulder_basalt', 35, 49),
                ('cs_wrockb0', 66, 13), ('cs_wrockb0', 68, 35), ('cs_wrockb1', 65, 47), ('cs_wrockb0', 44, 47), ('cs_wrockb1', 42, 54), ('cs_wrockb0', 56, 2), ('cs_wrockb1', 77, 38), ('cs_wrockb0', 63, 7),
                ('fw_smoke_a', 39, 38), ('fw_smoke_a', 41, 40), ('fw_smoke_w', 40, 42), ('fw_smoke_a', 39, 45), ('fw_smoke_w', 41, 44),
                *[('wr_rut%d' % (k % 2), x, y) for k, (x, y) in enumerate(((29, 22), (31, 22), (29, 23), (31, 23), (29, 24), (31, 24), (28, 25), (30, 25), (28, 26), (30, 26), (28, 27), (30, 27), (27, 28), (29, 28)))],
                *[('wr_ember%d' % (k % 3), x, y) for k, (x, y) in enumerate(((13, 24), (18, 26), (24, 23), (36, 24), (40, 27), (44, 23), (48, 26), (52, 21), (55, 29), (58, 20), (60, 30)))],
                *[('gd_crack%d' % (k % 2), x, y) for k, (x, y) in enumerate(((37, 26), (46, 28), (51, 24), (56, 22), (61, 18), (62, 31), (20, 24)))]): h.put(n, x, y)
for n, x, y in (('x_dead_char', 1, 22), ('x_dead_ash', 7, 12), ('x_dead_char', 24, 2), ('x_pine_rust', 38, 1), ('x_pine_rust', 41, 1)): h.tree(n, x, y)
for n, x, y in (('cv_nest', 3, 8), ('x_boulder_rust', 5, 9), ('x_boulder_rust', 15, 5), ('x_boulder_rust', 30, 1), ('fw_smoke_a', 4, 41), ('fw_smoke_a', 9, 49), ('fw_smoke_w', 2, 56)): h.put(n, x, y)
L = h.life
L('DRAMPA', 5, 7, face='right', why='flew in the last war.  Comes up here every morning to watch them do it wrong')
L('DARUMAKA', 4, 45, face='right', why='about to jump')
L('DARUMAKA', 6, 46, face='left', why='says it is easy')
L('DARUMAKA', 7, 54, face='up', why='has jumped, and now has to jump back')
L('DRUDDIGON', 16, 21, 'sleeps', why='lives at the second door, and lies outside it because he no longer fits')
L('SHELGON', 11, 21, face='right', why="sits in the first door.  Isn't coming out until it can come out properly")
L('NOIVERN', 22, 20, 'sleeps', why='has the third door.  Flies nights')
L('DUNSPARCE', 24, 21, face='left', why='has put its name down for the next door that comes free.  It has been told, but it has not listened')
L('VULLABY', 13, 23, face='down', why='collects what the lairs throw out')
L('SALAMENCE', 47, 24, 'flies', [(64, 26), (77, 30), (77, 10), (62, 4), (50, 20)], why='round and in again: the last of the morning flight')
L('BAGON', 45, 14, face='right', why='next off the edge.  It has never worked yet')
L('BAGON', 44, 14, face='right', why='next after that')
L('BAGON', 52, 14, 'sleeps', why='has been.  Is having a lie down on the sacks')
L('CYCLIZAR', 32, 32, 'walks', [(31, 28), (31, 22)], why='runs messages from the gate to the keep, and looks both ways')
L('GIBLE', 41, 15, face='down', why="has a sack of the Quartermaster's and is not giving it back")
L('ARMAROUGE', 43, 8, face='down', why='drills the recruits')
L('CHARCADET', 43, 9, face='up', why='a recruit')
L('CHARCADET', 45, 9, face='left', why='a recruit, looking the wrong way')
L('CONKELDURR', 35, 31, face='right', why='winds the engines')
L('GEODUDE', 37, 33, face='up', why='has volunteered.  It wants to see the sea')
L('JANGMOO', 29, 33, face='down', why='drums on its own scales by the fire, badly')
L('JANGMOO', 31, 33, face='down', why='drums on its own scales by the fire, worse')
L('SMEARGLE', 19, 34, face='up', why="paints the legion's mark on anything that stands still")
L('AXEW', 16, 36, face='down', why='sharpens its tusks on the stakes, and is nearly through')
L('HOUNDOOM', 6, 36, 'walks', [(10, 35), (14, 35)], why='goes along the ditch and back.  Nobody comes over the ditch')
L('KLEFKI', 27, 46, face='down', why='has the key of the gate, and of everything else')
L('STOUTLAND', 26, 55, face='down', why='has stood at this gate for eleven years')
L('HERDIER', 23, 55, face='down', why='has stood at it for two')
L('LILLIPUP', 24, 56, 'grazes', why='started today')
L('LUXIO', 57, 44, face='left', why='keeps the telegraph going when the engine stops')
L('CORVISQUIRE', 49, 42, face='right', why='sits under the wire and hears everything first')
L('GYARADOS', 71, 25, 'swims', [(77, 25), (77, 35), (68, 36), (69, 25)], why='goes round under the ramps, for the ones that do not make it')
L('DRAGALGE', 64, 45, 'swims', [(68, 41), (72, 42), (68, 50)], why='nobody up there has noticed it.  It has noticed them')
