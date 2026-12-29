"""Leechman's Walk (640).

ONE SENTENCE   There is no road across this bog, there's a plank, and every plank is a bit more rotten than the last.
THE BIG THING  The mere: black-green water from the drowned wood in the north-west to the bottom of the map, with nobody's plank across the middle of it.  What there is to stand on is lumps of peat
               round the outside of it, and a mossy bank (the only high ground, corner to corner behind the far side) that the caverns open in.
WHO            Leech-gatherers, who keep up the planks nearest their own door and no others.  Everything that likes it wet: Wooper following Clodsire, Grimer in the deep part, Phantump in the
               drowned wood, a Skuntank on what it was that smelled.
SMALL PLACES   1. the gatherers' yard: new timber at the landing, leeches in barrels, the last lamp that's lit   2. the old Walk, that goes out east past the wallow and stops, with its posts going on
               without it   3. the first leechman's grave, on a lump you only get to by stepping stones, and the lilies are fresh   4. the peat cutting, square because people did it
               5. the wagon that came as far as the bog from the other side and stopped, and what's eating it   6. a hut with no plank to it, on purpose
0 the mire, 3 the bank."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(78, 56, '~'); R = lambda *p: d.area('.', *p); W = lambda *p: d.area('#', *p); P = lambda *p: d.area('~', *p); G = lambda k, *p: d.area(k, *p, on='.')
# ---- the wood round the edge: whole in the west and north, and going under toward the middle
W((-1, -1), (48, -1), (43, 3), (37, 5), (33, 4), (29, 8), (24, 7), (21, 9), (17, 8), (14, 13), (10, 12), (8, 17), (4, 18), (5, 22), (2, 25), (3, 31), (-1, 32))
W((-1, 39), (4, 41), (6, 44), (10, 46), (11, 49), (15, 50), (14, 57), (-1, 57)); W((25, 57), (27, 54), (31, 52), (35, 54), (40, 53), (43, 57)); W((57, 57), (60, 53), (65, 52), (68, 48), (73, 46), (74, 40), (79, 37), (79, 57))
# ---- the bank, and what lies under it
W((36, -1), (79, -1), (79, 23), (74, 21), (69, 22), (66, 19), (62, 18), (44, 18), (39, 10))
R((41, 26), (43, 20), (45, 17), (62, 17), (67, 19), (66, 22), (64, 26), (62, 27), (62, 30), (58, 30), (56, 32), (50, 32), (48, 30), (45, 31), (41, 31))
R((46, 18), (46, 11), (48, 8), (52, 9), (56, 6), (60, 8), (61, 13), (61, 15), (50, 15), (50, 18))
R((67, 26), (70, 22), (74, 21), (79, 23), (79, 34), (75, 35), (73, 36), (69, 35), (66, 33), (66, 29))
# ---- the lumps, one after another
R((-1, 30), (3, 29), (6, 31), (9, 31), (10, 33), (14, 34), (14, 37), (11, 38), (8, 38), (7, 40), (3, 42), (-1, 40))
R((19, 34), (22, 33), (24, 35), (23, 38), (26, 40), (24, 42), (20, 39), (19, 37))
R((28, 32), (31, 29), (34, 30), (36, 32), (36, 36), (35, 39), (34, 42), (30, 42), (28, 39)); W((29, 28), (35, 28), (37, 32), (35, 33), (28, 33))
R((12, 22), (16, 20), (20, 20), (22, 22), (20, 24), (21, 26), (18, 28), (14, 27), (12, 25))
R((39, 35), (45, 35), (48, 33), (51, 34), (55, 35), (59, 37), (60, 40), (57, 43), (51, 45), (46, 44), (43, 41), (39, 40)); d.g[36, 52:54] = '~'; d.g[37, 51:55] = '~'; d.g[38, 50:55] = '~'; d.g[39, 50:55] = '~'; d.g[40, 51:54] = '~'; d.g[41, 51:53] = '~'      # the wallow, which nobody dug
R((21, 44), (25, 44), (28, 46), (25, 49), (21, 48))
R((14, 51), (17, 50), (22, 51), (26, 53), (27, 57), (13, 57))
R((63, 41), (66, 39), (71, 40), (71, 45), (67, 47), (64, 45))
# ---- tussocks
R((31, 17), (34, 16), (37, 18), (35, 21), (32, 20)); R((26, 23), (29, 22), (30, 25), (27, 26)); R((33, 47), (36, 46), (38, 48), (35, 50)); R((45, 48), (49, 48), (50, 51), (46, 51)); R((54, 47), (57, 47), (57, 48), (59, 48), (59, 50), (56, 50), (56, 49), (54, 49)); R((36, 24), (39, 24), (39, 27), (37, 27), (37, 26), (36, 26))
# ---- the peat cutting: what's been taken off, and the holes it left
G('=', (54, 19), (65, 19), (65, 24), (62, 26), (57, 26), (57, 22), (54, 22)); d.g[19:21, 61:65] = '~'; d.g[23:25, 60:63] = '~'
# ---- what grows: green on the wood's side, dead sedge on the lake's
G('"', (-1, 37), (4, 36), (8, 38), (4, 42), (-1, 42)); G('"', (-1, 29), (4, 29), (7, 31), (3, 33), (-1, 33)); G('"', (12, 20), (17, 19), (16, 23), (13, 26), (11, 25)); G('"', (17, 25), (21, 24), (21, 27), (16, 28)); G('"', (32, 36), (37, 35), (37, 40), (33, 43), (32, 40))
G('"', (42, 19), (46, 18), (50, 18), (50, 21), (46, 24), (42, 24)); G('"', (49, 24), (53, 23), (56, 26), (55, 28), (50, 28)); G('"', (47, 8), (57, 5), (61, 8), (61, 11), (56, 10), (47, 10)); G('t', (56, 36), (61, 37), (60, 41), (56, 43)); G('t', (43, 41), (50, 43), (57, 42), (52, 46), (45, 45))
G('t', (72, 21), (79, 22), (79, 25), (71, 25), (69, 24)); G('t', (69, 31), (79, 31), (76, 36), (68, 36)); G('"', (14, 50), (17, 49), (18, 53), (17, 57), (13, 57)); G('"', (22, 50), (28, 52), (28, 57), (23, 57)); G('"', (21, 46), (26, 47), (26, 49), (21, 49))
COVER = d.text(); KEY = dict(t='tg_straw')
PEAT = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f2'), K.P1('E_f3')]]
h = Sketch(78, 56, 57, rock('moss'), "0-55| 0", COVER, KEY, wood=['nt_pine_a', 'nt_olive', 'nt_pine_a'], water=('auto', 'Sea Cave', 'pf'), steps='moss', shade='e', ground=PEAT, roads=[None, ('patch', 'wf_e')])
edge(h, 1, (0, -1), (37, 0), (38, 3), (40, 6), (41, 10), (43, 13), (44, 16), (64, 16), (67, 15), (70, 17), (73, 18))
edge(h, 2, (0, -1), (39, 1), (41, 5), (42, 9), (44, 12), (45, 15), (63, 15), (65, 12), (69, 11), (72, 14), (75, 15))
edge(h, 3, (0, -1), (41, 2), (43, 7), (45, 11), (46, 14), (60, 14), (62, 11), (64, 8), (70, 8), (73, 11), (76, 12))
h.settle(); h.wet &= h.ht == 0; h.flight(46, 14, 3, 3, 'moss')
h.put('pf_minemouth', 55, 15); h.raws += [(1, 56, 17, 22778), (2, 56, 17, 0)]
SEA = RC.vauto('pf', 'Sea Cave', 0); MUD = K.P1('cv_mud0')
def board(t, *cells, under=SEA):
    """one board on one square, with what it lies over"""
    for x, y in cells: h.raws += ([(0, x, y, under)] if h.c[y, x] == '~' else []) + [(1, x, y, K.P1(t)), (2, x, y, 0)]; h.clear(x, y, x, y)
# ---- the Walk, and every length of it is older than the last.  New, with legs and a handrail's worth of beam:
board('bw_h', *[(x, y) for x in range(14, 19) for y in (35, 36)]); h.raws += [(2, x, 34, PIER[0][0 if x == 14 else 2 if x == 18 else 1]) for x in range(14, 19)] + [(2, x, 37, PIER[3][0 if x == 14 else 2 if x == 18 else 1]) for x in range(14, 19)]
# mended:
board('tb_stair_m', *[(x, y) for x in (24, 25, 26, 27) for y in (35, 36)])
# not mended:
board('cv_raft_t', (36, 36), (37, 36), (38, 36), under=MUD); board('cv_raft_b', (36, 37), (37, 37), (38, 37), under=MUD)
# before there was sawn timber:
h.put('pf_stairs_log', 42, 31); h.clear(42, 31, 44, 34)
# whatever floated by:
board('cv_raft_m', (62, 28), (63, 28), (64, 29), (64, 30), (66, 30), under=MUD); h.tile('pf_stepstone0', (63, 29), (65, 30))
# south to the fen, and north to the grave
board('tb_stair_l', (23, 41), (23, 42), (23, 43), (22, 48), (22, 49), (22, 50)); board('tb_stair_r', (24, 41), (24, 42), (24, 43), (23, 48), (23, 49), (23, 50)); h.tile('pf_stepstone0', (21, 32), (20, 31), (20, 29), (19, 28)); h.tile('pf_stepstone1', (21, 31), (20, 30), (19, 29), (18, 28))
# the old Walk
board('cv_raft_m', (60, 38), (61, 38), (61, 37), (63, 36), (65, 34), under=MUD)
# ---- the drowned wood: it was all giants once, then ordinary trees, then this
for x, y in ((23, 9), (16, 13), (32, 14)): h.put('nt_stump_big', x, y)
for n, x, y in (('x_dead_ash', 9, 15), ('x_dead_char', 12, 17), ('x_dead_char', 20, 15), ('x_dead_ash', 21, 12), ('x_dead_char', 27, 12), ('x_dead_char', 29, 9), ('x_dead_ash', 26, 16), ('x_dead_char', 29, 19), ('x_dead_char', 36, 9), ('x_dead_ash', 38, 13), ('x_dead_char', 23, 20), ('x_dead_ash', 7, 21), ('x_dead_char', 34, 26), ('x_dead_char', 40, 48), ('x_dead_ash', 53, 51), ('x_dead_char', 12, 43), ('x_dead_char', 55, 47)): h.tree(n, x, y)
# ---- reeds, in the water, where it's slack: (row, from, to)
for y, x0, x1 in ((19, 13, 16), (18, 14, 15), (25, 4, 7), (24, 5, 6), (28, 4, 8), (27, 4, 6), (22, 31, 34), (21, 30, 31), (19, 30, 30), (18, 30, 30), (26, 28, 29), (28, 14, 16), (27, 39, 40), (28, 39, 40), (29, 40, 40), (43, 32, 35), (44, 33, 34), (41, 27, 29), (42, 28, 29), (45, 43, 46), (46, 45, 49), (47, 46, 48), (45, 56, 58), (44, 57, 58), (36, 70, 74), (37, 71, 73), (31, 64, 65), (32, 65, 65), (24, 64, 66), (47, 13, 17), (48, 14, 16), (49, 28, 29), (50, 27, 30), (51, 28, 30), (52, 45, 47), (39, 62, 64), (46, 62, 64), (47, 63, 65), (8, 32, 35), (7, 33, 35), (15, 40, 42), (16, 41, 42), (40, 7, 9), (41, 7, 8)):
    for x in range(x0, x1 + 1): h.wet[y, x] and h.c[y, x] == '~' and h.tile(6926, (x, y))
# ---- things, and why
for n, x, y in (('pf_signpost', 7, 34), ('pf_wlamp', 13, 32), ('hb_plank', 9, 37), ('hb_boat2', 10, 39), ('hb_post1', 13, 39),                                      # the landing: timber for the next mending
                ('hb_keg', 21, 37), ('hb_boat3', 15, 39) if 0 else ('hb_keg', 20, 37),                                                                       # Gil's bait, and what he's caught
                ('gl_shed', 30, 28), ('hb_barrel2', 34, 33), ('hb_barrel2', 34, 34) if 0 else ('hb_barrel2', 29, 32), ('pf_p_net', 28, 33) if 0 else ('hb_fish', 31, 37), ('hb_washline', 29, 40), ('pf_wlamp', 35, 33), ('hb_boat1', 30, 42),   # the yard
                ('wr_tent_bone', 47, 33), ('wr_firering', 46, 36), ('wr_sacks', 50, 35), ('x_boulder_moss', 39, 38), ('hb_barrel', 55, 39),                       # Brakk's camp; what the marsh gas throws up
                ('hb_post1', 61, 34), ('hb_post2', 63, 37), ('hb_post1', 63, 32), ('hb_post2', 65, 35), ('cv_drift', 62, 41), ('cv_drift', 65, 38),                 # the old Walk
                ('pf_roadstone', 17, 21), ('nt_lily', 16, 21), ('nt_lily', 18, 21),                                                                          # the first leechman
                ('pf_signpost', 53, 19), ('cv_lamp_off', 58, 17), ('pf_sledge', 57, 21), ('cv_tools', 60, 22), ('wr_sandbags', 55, 23), ('wr_sandbags', 56, 23), ('wr_sandbags', 55, 24), ('wr_sandbags', 56, 24), ('wr_sandbags', 65, 21), ('wr_sandbags', 65, 22),   # the cutting: turves stacked to dry
                ('pf_logbench', 51, 10), ('pf_logbench', 54, 10), ('x_boulder_moss', 50, 17),                                                                  # where the gatherers meet
                ('pf_signpost', 69, 25), ('pf_wagon', 73, 23), ('hb_boxes', 76, 23), ('hb_keg', 72, 26),                                                       # as far as a wheel goes
                ('hb_shed', 66, 41), ('hb_washline', 68, 42), ('hb_boat4', 61, 43), ('cv_lamp_on', 65, 42), ('wr_stakes', 65, 40), ('wr_stakes', 66, 40), ('wr_stakes', 68, 40), ('wr_stakes', 69, 40),   # the neighbour
                ('pf_signpost', 16, 51), ('cv_lamp_off', 24, 51), ('cv_lamp_off', 45, 31), ('cv_lamp_off', 61, 26)): h.put(n, x, y)
h.tile('wr_rut0', (76, 27), (77, 28)); h.tile('wr_rut1', (75, 27), (76, 28))
for n, x, y in (('nt_olive', 34, 17), ('nt_pine_a', 27, 23), ('nt_pine_a', 34, 47), ('nt_olive', 46, 48), ('nt_pine_a', 48, 49), ('nt_olive', 72, 34), ('x_dead_bone', 69, 33), ('x_dead_bone', 75, 32), ('nt_pine_a', 6, 31), ('nt_pine_a', 13, 24), ('nt_olive', 69, 45), ('nt_pine_a', 44, 20), ('nt_olive', 41, 21), ('nt_pine_a', 25, 46)): h.tree(n, x, y)
# ---- who lives here
L = h.life
L('HOUNDSTONE', 19, 22, 'sleeps', face='left', why="it was the first leechman's, and nobody's told it")
L('PHANTUMP', 25, 14, 'flies', [(28, 15), (30, 12), (27, 9)], why='out of the big stumps, round and round them'); L('PHANTUMP', 19, 18, 'flies', [(16, 18), (14, 15), (18, 11), (20, 13)], why='the other one')
L('GRIMER', 22, 28, 'swims', [(26, 28), (26, 30), (23, 31), (23, 28)], why='the middle of the mere is his'); L('GRIMER', 38, 21, 'swims', [(38, 18), (36, 14), (32, 12), (36, 22)], why='and hers')
L('YANMA', 24, 25, 'flies', [(31, 26), (37, 22), (30, 15), (23, 19)], why='hunting over open water'); L('CARNIVINE', 29, 24, 'stands', face='down', why='waiting with its mouth open')
L('SEVIPER', 38, 25, 'stands', face='right', why='has been staring at the Zangoose since morning'); L('ZANGOOSE', 41, 25, 'stands', face='left', why='has been staring back; two squares of water, and neither will swim')
L('WHISCASH', 25, 38, 'swims', [(26, 38), (26, 39)], why="eats Gil's bait and then Gil's float")
L('WOOPER_1', 52, 38, 'swims', [(53, 38), (53, 39), (52, 39)], why="the Clodsire's youngest"); L('WOOPER_1', 49, 39, 'stands', face='right', why='daring itself to jump in'); L('WOOPER_1', 47, 38, 'grazes', why='won\'t leave its mother')
L('SKUNTANK', 48, 41, 'sleeps', why='lies next to the gland; it smells of home'); L('STUNKY', 46, 42, 'grazes', why='hers'); L('STUNKY', 50, 43, 'bolts', why='hers, the nervous one')
L('TOEDSCOOL', 52, 22, 'walks', [(48, 22), (48, 27), (46, 27)], why='two in a file, on an errand of their own'); L('TOEDSCOOL', 53, 22, 'walks', [(49, 22), (48, 26), (47, 26)], why='the second in the file')
L('GULPIN', 72, 23, 'stands', face='right', why='eating the wagon'); L('GULPIN', 76, 25, 'stands', face='left', why='eating the wagon from the other end'); L('SWALOT', 74, 25, 'sleeps', why='has eaten the Mudsdale\'s harness') if 0 else None
L('CROAGUNK', 67, 44, 'stands', face='up', why="the neighbour's; it's what you get instead of a doorbell"); L('BELLSPROUT', 23, 52, 'grazes', why='drinking'); L('SHROODLE', 9, 36, 'bolts', face='down', why='painting the new timber')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
