"""The Tailings (692).
ONE SENTENCE   It's three hundred years of what the mines didn't want, and it's in order: by the city the heaps are still smoking, half way along the kids sledge on them, and at the far end there's a wood
               on one and nobody remembers it was ever a heap.
THE BIG THING  The heaps.  Each is the colour of the mine it came out of, each leans on the next, and the biggest, the white one, is in the middle with a run worn down its front.  The road gets through at
               their feet, wherever they've left it room.
WHO            Whoever eats what's left in it, whoever plays on it, and whoever has moved in since.
SMALL PLACES   1. the run, and the barrier at the bottom of it      2. the engine house, buried to the eaves in the oldest heap      3. the end of the tip line, where a cart has gone over
               4. the salvager's fire, and the queue for scraps      5. the old pond, which has cleared      6. the mouth of the gorge, and somebody shouting down it
0 the ground, up to 7 the white heap."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 100, 70
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
# ---- the way through: in from the Rootdeep, round the pond, under the white heap, out to the city
R((-1, 19), (5, 20), (10, 18), (12, 14), (17, 13), (23, 13.5), (26, 17), (31, 21), (37, 22), (40, 26), (43, 30), (50, 29), (60, 29), (68, 29), (75, 27), (80, 21), (81, 14), (87, 13), (87, 21), (90, 27), (90, 31), (95, 31.5), (101, 31), (101, 40), (95, 40), (89, 42), (87, 47), (88, 54), (86, 60), (86, 71), (78, 71), (78, 63), (79, 56), (80, 48), (77, 42), (71, 41), (65, 44), (62, 49), (62, 58), (59, 65), (53, 68), (43, 67), (43, 62), (55, 62), (56, 56), (53, 51), (49, 49.5), (47, 45), (47, 41), (43, 40), (38, 40.5), (35.5, 44), (36, 50), (32, 55), (24, 55), (19, 51), (13, 49), (9, 43), (10, 36), (16, 32), (17, 28), (8, 28), (-1, 29))
# ---- the pond, which has cleared, and the two that haven't
d.area('~', (17, 34), (22, 33), (26, 35), (30, 40), (31, 45), (27, 48), (21, 46), (15, 44), (12, 40), (14, 37)); d.area('%', (63, 40), (67, 37.5), (73, 38), (75, 40), (70, 41), (66, 43), (63, 44)); d.area('%', (88, 43), (91, 40), (97, 39.5), (98, 42), (93, 44), (90, 47), (87, 47))
# ---- the city's road as far as anybody mended it, the line from the quarry, and what's left of the way to the Coliseum
d.run('_', 4, (35, 32), (41, 33), (52, 34), (64, 33), (74, 34), (84, 35), (95, 35), on='.'); d.run('_', 5, (95, 35.5), (102, 35.5), on='.')
d.run('=', 3, (39, 36), (42, 38.5), (47, 38.5), (51, 36.5), on='.'); d.run('=', 4, (58, 37), (58, 46), (60, 52), (59, 60), (55, 64), (49, 64), on='.')
d.run('+', 4, (83, 37), (85, 44), (84.5, 48), on='.'); d.run('+', 4, (83.5, 52), (82, 58), (82, 62), on='.'); d.run('+', 5, (82.5, 65), (82.5, 72), on='.')
d.area('#', (49, 40), (52, 39), (54, 41), (53, 45), (50, 45), (48, 43)); d.area('#', (41, 27), (49, 28.5), (50, 32), (48, 35), (45, 37), (42, 36), (40, 33))                                                                                         # what has come down on it
G = lambda k, *p: d.area(k, *p, on='.')
G('a', (59, 29), (66, 28.5), (66, 30), (61, 31)); G('a', (72, 28), (79, 23), (81, 20), (82, 25), (77, 31), (72, 31)); G('y', (33, 23), (38, 22), (41, 27), (41, 31), (36, 30)); G('y', (47, 45), (49, 46), (52, 49.5), (56, 52), (56, 56), (52, 51.5), (48, 50))
G('r', (88, 24), (91, 28), (90, 33), (86, 33), (85, 28)); G('r', (96, 31), (101, 31), (101, 33), (96, 33)); G('a', (62, 45), (65, 44), (62, 50), (62, 57), (60.5, 58), (61, 50)); G('a', (78, 49), (80.5, 49), (80, 58), (78, 58)); G('r', (87, 47), (88, 53), (86, 60), (86, 64), (85, 60), (86, 52))
G('"', (8, 33), (12, 32), (15, 32), (12, 36), (11, 40), (12, 45), (9, 43), (9, 36)); G('"', (17, 48), (21, 48), (24, 50), (22, 53), (18, 51)); G('"', (28, 50), (32, 46), (35, 44), (36, 50), (32, 55), (27, 55)); G('"', (0, 18.5), (6, 19), (10, 18), (13, 15), (13, 19), (7, 21), (0, 21)); G('"', (21, 13), (26, 17), (29, 20), (26, 21), (22, 18))
COVER = d.text()
KEY = dict(r='tg_rust', a='tg_ash', y='tg_straw')
h = Sketch(W, H, 58, rock('grey'), "0-69| 0", COVER, KEY, wood=['nt_dark_sh', 'nt_round_sh', 'nt_dark_sh'], water=('auto', 'Cave Pool', 'pf'), pond=('auto', 'Cave Pool', 'pf'), roads=[('street', 'iron'), ('patch', 'S_floorpatch_'), ('street', 'pale')], steps='grey', shade='g')
g = h.c != '#'; h.ht[~g] = 1; col = np.full((H, W), 'moss', object)
def base(c, *p): col[Canvas(W, H, '.').area('#', *p)] = c
def heap(c, *rings):
    """one heap: its colour and its lines, every one of them by hand.  The first ring is the second line up: what lies under that belongs to whoever lay there first"""
    for n, p in enumerate(rings, 2):
        m = Canvas(W, H, '.').area('#', *p) & ~g; m &= h.ht <= n; h.ht[m] = n; col[m] = c
# whose foot it is, where they meet
base('brown', (25, -1), (52, -1), (44, 14), (43, 26), (39, 30), (30, 23), (24, 13)); base('brown', (23, 55), (32, 51), (36, 38), (49, 38), (49, 49), (62, 50), (58, 71), (20, 71)); base('chalk', (39, 37), (39, 30), (43, 27), (60, 18), (81, 14), (82, 30), (50, 38)); base('rust', (72, -1), (101, -1), (101, 33), (84, 33), (84, 15), (80, 15))
base('basalt', (61, 36), (81, 38), (82, 57), (77, 60), (61, 60)); base('slate', (55, 71), (57, 65), (61, 59), (81, 57), (81, 71)); base('sand', (86, 38), (101, 38), (101, 71), (86, 71))
# the oldest: two of them, slumped wide, with a wood on
heap('moss', [(-2, -2), (28, -2), (27, 5), (28, 10), (25, 12), (12, 12), (8, 16), (-2, 17)], [(-2, -2), (24, -2), (24, 2.5), (13, 3), (10, 7), (5, 12), (-2, 12)], [(-2, -2), (9, -2), (7, 3), (-2, 5)])
heap('moss', [(-2, 31), (7, 31), (8, 37), (7, 45), (12, 51.5), (19, 53.5), (23, 55), (26, 60), (24, 71), (-2, 71)], [(-2, 36), (4, 36), (5, 47), (10, 55), (17, 60), (17, 71), (-2, 71)], [(-2, 46), (3, 50), (9, 60), (10, 71), (-2, 71)])
# the brown one, that nobody bothers with
heap('brown', [(29, 3), (33, -2), (43, -2), (41, 8), (40, 18), (36, 20), (31, 17), (29, 10)], [(31, 5), (35, 1), (40, 5), (38, 15), (35, 17), (32, 13)], [(33, 7), (36, 4), (38, 8), (36, 13), (34, 12)])
# the white one, and what has come down off it on to the road
heap('chalk', [(43, 27), (43, 16), (46, 5), (52, -2), (76, -2), (80, 5), (81, 14), (76, 23), (67, 27), (50, 27)], [(46, 23), (46, 14), (50, 4), (57, -2), (69, -2), (75, 6), (76, 13), (72, 21), (64, 24.5), (52, 25)],
     [(49, 20), (49, 12), (53, 4), (60, 0), (67, 1), (72, 7), (72, 13), (68, 19), (62, 22), (54, 22.5)], [(52, 17), (52, 11), (56, 5), (62, 2), (67, 5), (69, 10), (66, 16), (60, 19), (55, 19.5)], [(55, 14), (56, 8), (61, 4.5), (65, 7), (65, 12), (61, 16), (57, 16)], [(58, 11), (60, 7), (63, 8), (62, 12), (59, 13)])
heap('chalk', [(43, 28), (47, 29), (48, 32), (46, 34), (43, 34)])
# the tip: a long one, because it was made off the end of a line, a cart at a time
heap('brown', [(37, 47), (38, 43), (41, 42), (44.5, 43), (45, 47), (48, 51.5), (53, 53), (54.5, 57), (52, 60), (43, 60), (39, 55)], [(38.5, 47), (40, 43.5), (43, 44), (43.5, 48), (46, 52.5), (51, 55), (52, 57), (49, 59), (44, 58.5), (40.5, 54)])
base('slate', (47, 38), (55, 38), (55, 46), (47, 46)); heap('slate', [(50, 41), (52, 40), (53, 41.5), (52, 44), (50, 43.5)])
# the black one, still hot
heap('basalt', [(64, 50), (68, 43.5), (74, 42), (78, 47), (78, 54), (75, 60), (68, 61), (64, 57)], [(66, 50), (69, 45.5), (73, 44), (76, 48), (76, 53), (73, 58), (68, 58.5), (66, 55)], [(68, 50), (70, 47), (73, 46.5), (74.5, 50), (73, 55), (69, 55.5)], [(70, 50), (72, 48.5), (73, 51), (71, 53)])
heap('slate', [(55, 72), (57, 66), (62, 59.5), (66, 62.5), (70, 62.5), (75, 61), (79, 57.5), (79, 72)], [(64, 68), (68, 66), (73, 68), (73, 72), (63, 72)])
# the red one and the yellow one, that came out of the same hole on different days
heap('rust', [(88, 11), (87, 4), (91, -2), (102, -2), (102, 28), (95, 29), (92, 24), (89, 18)], [(91, 11), (93, 4), (102, -1), (102, 24), (96, 24), (92, 18)], [(94, 11), (96, 6), (102, 4), (102, 20), (97, 20)], [(97, 11), (102, 8), (102, 16), (98, 16)])
heap('sand', [(90, 48), (95, 43), (102, 42), (102, 72), (88, 72), (89, 62), (90, 55)], [(92, 51), (96, 46), (102, 46), (102, 70), (92, 69), (91, 61)], [(94, 53), (98, 49), (102, 50), (102, 66), (95, 65), (94, 59)], [(97, 55), (102, 53), (102, 61), (97, 60)])
heap('brown', [(29, 72), (30, 63), (37, 61), (41, 65), (43, 72)], [(33, 72), (34, 65), (38, 65), (40, 72)])
h.ridges = True; h.settle(); h.rocky[:] = False; h.wet = np.isin(h.c, ['~', '%']) & (h.ht == 0); h.dyes = {'y': h.c == '%', 'r': (h.c == '%') & h.box(80, 36, 99, 50)}
ROCK = {n: rock(n) for n in ('moss', 'brown', 'chalk', 'basalt', 'slate', 'rust', 'sand', 'grey')}; E4 = [23799, 23800, 23801, 23802]; rl = h.roles()
h.wild = (col == 'moss') & (h.ht >= 2)
# ---- the ground is what fell off, brown and bare; the grass has only got as far as the old pond.  The way in from the Rootdeep is still trodden
bare = Canvas(W, H, '.').area('E', (-1, 21.5), (6, 22), (13, 21.5), (16.5, 19.5), (17, 14), (20, 13), (20, 18), (22.5, 21.5), (28, 24), (33, 26), (34, 30), (80, 11), (88, 11), (101, 20), (101, 70), (40, 70), (34, 56), (37, 40), (33, 34), (27, 30), (21, 25), (14, 25), (6, 27), (-1, 27)); bs = shapes(bare)
# ---- the run
run = Canvas(W, H, '.').area('r', (54, 17.5), (57, 17), (58, 20), (57.5, 24), (58, 27), (59, 30), (53, 30), (53, 26), (54, 22)); rs = shapes(run)
def spoil():
    for y in range(H):
        for x in range(W):
            if run[y, x]: h.raws += [(0, x, y, ROCK['chalk']['rock']['c'] if h.ht[y, x] else E4[(y % 2) * 2 + x % 2]), (1, x, y, K.P1('S_floorpatch_%02d' % rs[y, x]))]; continue
            if h.ht[y, x] == 0:
                if not bare[y, x]: continue
                if bs[y, x] and h.c[y, x] == '.': h.raws.append((1, x, y, K.P1('E_floorpatch_%02d' % bs[y, x])))
                else: h.raws.append((0, x, y, E4[(y % 2) * 2 + x % 2]))
                continue
            r = rl.get((x, y))
            if not r:
                if not h.wild[y, x]: h.raws.append((0, x, y, ROCK[col[y, x]]['rock']['c']))
                continue
            dx = {'e': 1, 'w': -1}.get(r[-1], 0) if r not in ('n', 's') else 0; dy = 1 if 's' in r else -1 if 'n' in r else 0; a, b = min(max(x + dx, 0), W - 1), min(max(y + dy, 0), H - 1)
            low = ROCK[col[b, a]]['rock']['c'] if h.ht[b, a] else E4[(y % 2) * 2 + x % 2] if bare[b, a] else int(K.SH_GRASS[y % 2][x % 2])
            h.raws += [(0, x, y, low), (1, x, y, ROCK[col[y, x]]['rock'][r])]
spoil()
# ---- the engine house: they tipped on it until it was gone, all but the roof.  A long low boiler-house with its two flues, and the engine bay standing up at the end of it with the brass wheel over the door, and the door's under the
# heap (Marl: a real one; the wall is cut off at the sills, where the ground is)
top = dict(K.STAMPS['dp38']); top['h'] = 5; top['layers'] = [l[:5] for l in top['layers']]; top.pop('door', None); K.STAMPS['ta_eaves'] = top
h.put('ta_eaves', 14, 6); h.raws.append((1, 18, 13, ROCK['moss']['door']))
h.put('pf_minemouth', 48, 59); h.raws += [(1, 49, 61, 22778), (2, 49, 61, 0)]
# ---- rails: the one out of the quarry, and the old one along the top of the tip.  It stops where the tip stops
def rail(z, k, *at): h.raws.extend((z, x, y, K.P1('cv_rail_' + k)) for x, y in at)
rail(2, 'v', (49, 62), *[(59, y) for y in range(39, 63)]); rail(2, 'ne', (49, 63)); rail(2, 'h', *[(x, 63) for x in range(50, 59)]); rail(2, 'nw', (59, 63)); rail(2, 'end', (59, 38))
rail(2, 'h', *[(x, 56) for x in range(45, 49)], (43, 52)); rail(2, 'ne', (44, 56), (42, 52), (41, 48)); rail(2, 'v', (44, 55), (44, 54), (44, 53), (42, 51), (42, 50), (42, 49), (41, 47), (41, 46), (41, 45)); rail(2, 'sw', (44, 52), (42, 48))
# ---- how the black one can be told from a hill
for i, (x, y) in enumerate(((66, 47), (69, 45), (73, 45), (76, 50), (70, 49), (73, 52), (68, 53), (71, 57), (66, 55), (74, 57), (77, 53), (64, 52))): h.raws.append((2, x, y, K.P1('gd_crack%d' % (i % 2))))
for n, x, y in (('fw_smoke_a', 71, 47), ('fw_smoke_a', 70, 45), ('fw_smoke_a', 72, 44), ('fw_smoke_a', 67, 49), ('fw_smoke_a', 75, 48),
                ('pf_signpost', 50, 30), ('pf_signpost', 90, 35), ('pf_signpost', 46, 61), ('pf_signpost', 79, 62),
                # the bottom of the run: the barrier, and what has been over it
                ('pf_barricade', 51, 31), ('pf_barricade', 53, 31), ('pf_barricade', 55, 31), ('pf_barricade', 58, 31), ('pf_sledge', 52, 29), ('pf_sledge', 58, 36), ('cv_tools', 58, 30), ('fw_tracks0', 55, 21), ('fw_tracks0', 56, 23), ('fw_tracks0', 55, 25), ('fw_tracks0', 56, 27), ('fw_tracks0', 54, 27),
                # the slump, and the wagon that was on the road
                ('pf_wagon', 45, 35), ('wr_picket', 38, 35), ('wr_picket', 51, 37), ('cv_tools', 48, 39), ('x_boulder_salt', 39, 34), ('x_boulder_salt', 49, 36), ('x_boulder_salt', 60, 30), ('x_boulder_salt', 77, 28),
                # the end of the tip line
                ('cv_cart', 43, 41), ('hb_crane', 47, 51), ('x_boulder_earth', 42, 39), ('S_rubble0', 44, 41),
                # the engine house, and who looks after it
                ('x_boulder_moss', 23, 12), ('pf_sigpole', 60, 7), ('x_boulder_slate', 54, 66), ('x_boulder_basalt', 63, 58), ('x_boulder_basalt', 76, 56), ('x_boulder_moss', 13, 9), ('nt_shrub0', 21, 10), ('nt_shrub1', 15, 14), ('nt_dark_sh', 13, 5), ('nt_shrub0', 16, 6), ('nt_shrub1', 18, 5), ('hb_boxes', 21, 14), ('lm_junk0', 20, 16),
                # the old pond
                ('pf_stonebench', 22, 31), ('nt_reed1', 14, 35), ('nt_reed1', 15, 34), ('nt_reed1', 13, 36), ('nt_reed1', 31, 43), ('nt_reed1', 32, 42), ('nt_reed1', 30, 46), ('nt_reed1', 20, 47), ('nt_reed1', 19, 47), ('nt_shrub1', 24, 30), ('nt_shrub0', 11, 42), ('nt_log', 16, 48), ('cv_cart', 13, 27), ('nt_lily', 13, 25), ('nt_azalea1', 14, 26),
                ('x_boulder_moss', 16, 30), ('x_boulder_moss', 29, 54), ('nt_stump', 6, 28), ('nt_shrub0', 32, 23), ('nt_shrub1', 27, 34),
                # the salvager
                ('sh_campfire', 64, 30), ('wr_tent_bone', 69, 29), ('lm_junk1', 68, 34), ('hb_boxes2', 72, 30), ('hb_barrel2', 74, 30), ('lm_junk2', 63, 29), ('lm_junk0', 62, 29),
                # the sifting
                ('cv_tools', 52, 45), ('hb_boxes', 52, 46), ('lm_junk0', 47, 46), ('lm_junk2', 47, 48), ('hb_keg', 54, 45),
                # the quarry's yard
                ('cv_cart', 53, 63), ('cv_cart', 55, 63), ('cv_cart', 59, 47), ('hb_crates4', 50, 66), ('hb_shed', 44, 63), ('hb_barrel2', 47, 65), ('cv_lamp_on', 52, 60), ('cv_lamp_on', 47, 60), ('cv_lamp_on', 56, 37),
                # out to the city
                ('x_dead_char', 77, 38), ('x_dead_char', 64, 35), ('x_dead_ash', 86, 38), ('cv_cart', 85, 22), ('S_rubble1', 86, 23), ('S_rubble0', 84, 24), ('x_boulder_rust', 84, 14), ('x_boulder_rust', 88, 29), ('cv_barn', 90, 40), ('lm_arclamp', 95, 30), ('lm_arclamp', 95, 37), ('fw_smoke_a', 62, 38), ('fw_smoke_a', 67, 42),
                # the way to the Coliseum: it had columns once
                ('nr_col', 80, 57), ('nr_col', 86, 57), ('nr_col', 80, 65), ('nr_col', 86, 65), ('nr_colfall', 86, 53), ('nr_ruin', 78, 60), ('S_rubble1', 83, 50), ('S_rubble0', 85, 50), ('S_rubble1', 82, 63), ('x_boulder_basalt', 79, 47), ('x_boulder_salt', 87, 59), ('nr_col', 86, 61)): h.put(n, x, y)
for n, x, y in (('nt_round_sh', 26, 31), ('nt_dark_sh', 17, 31), ('nt_round_sh', 30, 47), ('nt_round_sh', 33, 44), ('nt_dark_sh', 25, 52), ('nt_round_sh', 30, 35), ('nt_dark_sh', 10, 16)): h.tree(n, x, y)
L = h.life
L('ROLYCOLY', 56, 20, 'walks', [(56, 28)], why='down the run on its own wheel, and then it has to walk back up')
L('ROLYCOLY', 57, 18, face='down', why='next')
L('ROLYCOLY', 60, 32, 'sleeps', why='went over the barrier, and is having a lie down')
L('EXCADRILL', 46, 38, face='up', why="digging for the rest of the wagon.  Somebody told it the wagon was full")
L('GURDURR', 40, 37, face='right', why='was sent to clear the road, and is working out where to start')
L('TRUBBISH', 64, 33, face='right', why="front of the queue for whatever the salvager doesn't want")
L('TRUBBISH', 62, 33, face='right', why='behind it in the queue')
L('MEOWTH_2', 70, 33, face='left', why="minds the salvager's good pile, and has a claw on it")
L('ARON', 51, 47, face='left', why="eats what the super nerd has sorted, in the order he sorted it")
L('ARON', 48, 47, face='right', why='the same, from the other end')
L('NOSEPASS', 55, 42, face='up', why="points north all day.  The super nerd keeps his magnets well away from it")
L('COPPERAJAH', 57, 57, 'walks', [(57, 46)], why="brings the ore up out of the quarry.  It's what there isn't any of in the heaps")
L('TORKOAL', 61, 44, 'sleeps', why='lies as near to the black heap as the road lets it: it is warm there')
L('LARVESTA', 79, 45, 'grazes', why='goes over the hot clinker, looking for the bit that is still alight')
L('KLANG', 17, 16, face='down', why='goes round when the flywheels under the hill go round, and nobody has turned those for three hundred years')
L('KLINK', 19, 17, face='down', why='goes round when the other one does')
L('AZUMARILL', 19, 38, 'swims', [(25, 38), (28, 42), (24, 45), (18, 42)], why="takes her two round the pond.  Her mother's mother wouldn't have put a foot in it")
L('MARILL', 17, 38, 'swims', [(23, 38), (27, 41), (23, 44), (17, 42)], why='first after her')
L('AZURILL', 16, 40, 'swims', [(21, 38), (26, 40), (22, 44), (17, 41)], why='and the small one, last')
L('GOGOAT', 9, 29, face='right', why='keeps the ledge of the old heap cropped')
L('SKIDDO', 12, 30, 'grazes', why='learning to')
L('HIPPOPOTAS', 88, 57, 'sleeps', why='thinks it is in a desert')
L('MASCHIFF', 83, 55, face='left', why='has smelt something in the ground here, and is about to start digging')
L('WHISMUR', 84, 66, face='down', why='shouts down the gorge, and waits.  It always gets an answer')
L('MINCCINO', 52, 34, 'walks', [(57, 34)], why="sweeps the chalk off the road.  It has the heap to do after that")
L('ROGGENROLA', 82, 31, 'walks', [(82, 40)], why="three of them, off one heap and on to the next.  They haven't noticed there's a road")
L('ROGGENROLA', 82, 30, 'walks', [(82, 39)], why='the second of the three')
L('ROGGENROLA', 82, 29, 'walks', [(82, 38)], why='the third, who is only following')
L('MACHOKE', 56, 65, face='up', why='loads the carts')
L('TIMBURR', 54, 65, face='right', why='hands him the next one')
L('LEAVANNY', 29, 32, face='right', why="cuts coats for the small ones out of what grows here now")
L('SEWADDLE', 31, 33, face='left', why='is being measured')
L('SEWADDLE', 30, 31, face='up', why='has got its coat on, and it is a bit big')
L('BUNNELBY', 5, 20, 'bolts', face='right', why='lives under the oldest heap, and was here before the wood was')
L('BUNNELBY', 7, 20, 'bolts', face='left', why='goes when the other one goes')

