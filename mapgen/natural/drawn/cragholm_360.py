"""Cragholm (360).
1. What you'd tell a friend: they live in the holes they dug.  The stone that came out of the mountain is the front of the Lamp Galleries, the bridge and everybody's doorstep, and the town square is a shelf of planks with an inn
   hanging under it.
2. The big thing: the climb.  Quarry, square, Face Street, the two horns, and the mountain going on up over them; a river comes down the split between the horns, goes under the long bridge, through the middle of the town and off
   the edge into the cistern.  You can follow one set of rails from the lift to the furnace without lifting your eyes.
WHAT IT IS BUILT OF.  What they dug out, and the timber that holds it up, and you can tell who did which:
   in the rock    Face Street: two fronts of cut stone with the mountain for a back wall.  Behind the doors it's just old seam, swept out.  Same hands did the bridge and the Galleries.
   on the rock    the same stone squared up small, under the same orange clay tile, because the clay comes out with it.  Eight-sided huts are lamp huts: one at every way in, and you hand your lamp in there.
   on timber      every stair, and the square: it's planks on props, and the front of the props has been boarded up, windowed and let.  That's the Caravaneers' Rest, with a skull off the Vertebrae over the door.
   not theirs     a green tin shed by the lift.  The Deep Works brought it up the hill in eleven pieces and put it up in a day, and the town has never said a word about it, which is how you know.
NOBODY ELSE HAS the Lamp Galleries: a whole cliff cut into a front, two round towers, and a great arch over the door with the lamps burning in it, so the last shift can see where up is.
3. Who lives here: the ones who work the ore down (a queue for the cage, a Machoke on the bridge, a Lairon for a counterweight, a Copperajah with the bars), the ones who live off it (two Aron who are eating the rails), and the ones
   with somebody down there (a Growlithe on the square, a Yamper on the step of an office that's been shut since Tuesday).
4. The small places: the split, where an Onix has slept since before the town; the tables on the edge of the square, with your feet over the drop; the gem-cutter's hole in the wall; the house on the lip with the best view in
   Ossaria and no fence; the last of the good stone, two blocks of it, that the cutters keep not starting on.
Heights: 4 the quarry, 8 the town, 10 the shelf under the east horn, 12 the two horns, 20 as far up as anybody's been."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
z = Canvas(88, 74, '0'); Z = z.area
HT = dict(zip('0123456789ABCDEFGHIJK', range(21)))
# ------------------------------------------------ the skirts of it, that nobody walks on
Z('2', (-1, -1), (89, -1), (89, 52), (88, 64), (87, 71), (82, 76), (10, 76), (5, 70), (2, 60), (0, 54), (-1, 46))
# ------------------------------------------------ the quarry, and the bench they cut it back to on the east side
Z('4', (-1, -1), (89, -1), (89, 44), (86, 52), (87, 63), (85, 69), (79, 72), (62, 73), (49, 73), (28, 73), (25, 74), (14, 74), (9, 70), (4, 62), (3, 52), (-1, 40))
Z('6', (-1, -1), (89, -1), (89, 62), (83, 62), (83, 56), (77, 56), (77, 52), (62, 52), (62, 48), (18, 48), (5, 52), (3, 48), (2, 40), (-1, 34))
# ------------------------------------------------ the town
Z('8', (2, -1), (86, -1), (86, 34), (85, 44), (80, 48), (74, 51), (70, 50), (66, 47), (60, 47), (60, 49), (56, 49), (56, 51), (36, 51), (36, 49), (33, 49), (32, 51), (28, 51), (27, 52), (8, 52), (4, 48), (3, 41), (3, 28), (2, 20))
# ------------------------------------------------ the shelf under the east horn, and the two horns
Z('A', (-1, -1), (44, -1), (44, 25), (33, 25), (33, 26), (20, 26), (20, 27), (9, 27), (5, 26), (2, 20), (-1, 18)); Z('A', (51, -1), (89, -1), (89, 24), (86, 28), (78, 28), (71, 27), (71, 25), (66, 25), (66, 26), (55, 26), (51, 25), (51, 8))
Z('C', (1, -1), (44, -1), (44, 25), (33, 25), (33, 26), (20, 26), (20, 27), (9, 27), (8, 24), (5, 20), (4, 8)); Z('C', (51, -1), (86, -1), (85, 8), (86, 21), (71, 21), (71, 25), (66, 25), (66, 26), (54, 26), (51, 25))
Z('C', (38, -1), (56, -1), (55, 6), (49, 7), (43, 7), (38, 6))
# ---- the mountain over the two of them
Z('F', (6, -1), (39, -1), (38, 7), (31, 8), (19, 8), (15, 7), (10, 11), (6, 8)); Z('I', (4, -1), (37, -1), (36, 3), (29, 5), (20, 5), (14, 4), (9, 6), (5, 5))
Z('F', (55, -1), (85, -1), (84, 8), (82, 12), (73, 12), (73, 14), (56, 14), (55, 10)); Z('K', (56, -1), (83, -1), (82, 6), (79, 8), (74, 9), (56, 9))
# ------------------------------------------------ what lies on it
d = Canvas(88, 74, '.'); A = d.area; R = d.run
E = lambda *p: A('=', *p)                                                                              # where people have worn the rock down to dust
E((10, 12), (18, 9), (32, 9), (36, 12), (37, 17), (30, 18), (16, 17)); E((8, 30), (16, 29), (27, 30), (33, 28), (35, 29), (35, 37), (28, 40), (22, 39), (15, 38), (8, 35)); E((39, 25), (43, 24), (43, 29), (39, 29)); E((52, 27), (66, 27), (80, 29), (82, 34), (81, 42), (76, 45), (60, 44), (54, 44)); E((56, 15), (84, 15), (84, 19), (70, 21), (56, 21)); E((73, 21), (84, 21), (84, 26), (73, 26)); E((7, 42), (15, 42), (16, 47), (7, 47))
R('~', 3, (47.5, -4), (47.5, 9), (47.5, 25)); A('~', (44, 24), (50, 24), (51, 27), (49, 29), (45, 31), (43, 30)); R('~', 2, (44, 31), (31, 31), (27, 32), (27, 42), (22, 44), (21, 46)); R('~', 4, (21, 44), (21, 54))
A('~', (9, 55), (14, 53), (23, 53), (22, 60), (18, 62), (11, 62), (8, 59))
# ---- the streets: the lift yard, along the horns, Face Street and the lane off it, the west road, the square, down to the quarry
A('_', (22, 8), (27, 8), (28, 13), (26, 16), (20, 16), (21, 12)); R('_', 3, (12.5, 18.5), (22, 17.5), (30, 18.5), (37.5, 19)); R('_', 3, (21.5, 18), (21.5, 28)); R('_', 3, (37.5, 18), (37.5, 40)); A('_', (38, 18), (41, 18), (41, 21), (38, 21))
A('_', (53, 18), (57, 18), (57, 21), (53, 21)); R('_', 3, (55.5, 19), (57.5, 17.5), (62, 17), (69, 17.5), (83, 18)); A('_', (60, 15), (69, 15), (69, 18), (60, 18)); R('_', 3, (68.5, 18), (68.5, 40)); R('_', 2, (75, 17), (75, 18))
R('_', 3, (37, 27.5), (24, 27.5), (20, 28.5), (12, 28.5)); R('_', 2, (14, 28), (14, 37)); R('_', 3, (-2, 36.5), (12, 36.5), (22, 38.5), (32, 39.5), (40, 40)); R('_', 3, (20.5, 34), (20.5, 38)); R('_', 2, (10.5, 33), (10.5, 37)); R('_', 4, (30, 37), (30, 39)); R('_', 2, (17, 37), (17, 47)); R('_', 2, (17, 47), (9, 47)); R('_', 2, (10.5, 45), (10.5, 47))
A('_', (39, 34), (43, 32), (51, 32), (54, 36), (56, 38), (56, 43), (39, 43)); R('_', 4, (50, 40), (62, 40), (74, 40.5), (77, 40)); R('_', 3, (34.5, 40), (34.5, 52), (35.5, 58), (40, 63), (44.5, 66), (44.5, 76)); R('_', 3, (58.5, 40), (58.5, 57), (53, 62), (45, 65)); R('_', 3, (58, 61), (64, 64), (77, 66)); R('_', 3, (66.5, 61), (66.5, 65)); R('_', 2, (38, 64), (28, 64), (24, 67), (19, 70))
R('_', 3, (46.5, 53), (46.5, 66))
G = lambda k, *p: A(k, *p, on='.=')
G('r', (39, 26), (42, 25), (43, 29), (39, 29)); G('r', (51, 26), (56, 26), (55, 30), (50, 31)); G('r', (71, 43), (80, 42), (80, 44), (76, 47), (71, 46)); G('r', (26, 42), (32, 42), (32, 46), (25, 47)); G('r', (22, 32), (26, 32), (26, 37), (23, 37)); G('r', (5, 39), (16, 39), (16, 41), (5, 41))
G('y', (7, 65), (12, 64), (16, 66), (16, 70), (11, 69)); G('y', (60, 67), (66, 67), (71, 70), (62, 71), (58, 70)); G('y', (79, 64), (84, 63), (84, 68), (80, 70), (77, 70), (77, 68)); G('y', (48, 67), (53, 66), (56, 68), (54, 70), (48, 70)); G('y', (23, 69), (28, 67), (32, 68), (31, 70), (25, 71)); G('y', (24, 53), (31, 53), (31, 57), (28, 59), (24, 57)); G('y', (70, 53), (75, 53), (76, 56), (72, 57)); G('y', (37, 54), (42, 54), (42, 57), (40, 60), (38, 58))
COVER = d.text()
KEY = dict(r='tg_rust', y='tg_straw')
G4 = [[23799, 23800], [23801, 23802]]
h = Sketch(88, 74, 60, rock('rust'), "0-73| 0", COVER, KEY, water=('auto', 'Still water', 'rejuvenation'), steps='rust', shade='e', hedge='dry', ground=G4, roads=[('street', 'slate'), ('patch', 'E_floorpatch_')])
for k, v in HT.items(): h.ht[z.g == k] = v
# ---- the last of the good stone, cut square, with a step in it where they stopped, and what's come off it standing by the crane
h.raise_(5, h.box(49, 55, 53, 58)); h.raise_(6, h.box(50, 55, 53, 57)); h.raise_(5, h.box(62, 50, 66, 52))
h.settle(); h.ridges = True; h.rocky = h.ht > 4
P = h.put
# ------------------------------------------------ stone: a square of a real piece at a time, with the rock behind it
ROCK, DARK = h.F['rock']['c'], K.STAMPS['pf_minemouth']['layers'][1][1][1]                            # what's behind a wall, and what's inside a hole
tiles = lambda n, c, r: [t for t in (l[r][c] for l in K.STAMPS[n]['layers']) if t]
def lay(n, c, r, x, y, under=ROCK, z=1):
    """one square of a piece; z 1: it's a wall, z 2: you can see past the edge of it, and what was drawn there stays"""
    t = tiles(n, c, r)
    if z == 2: h.raws.append((2, x, y, t[-1])); return
    h.raws += [(0, x, y, under), (1, x, y, t[0]), (2, x, y, t[1] if len(t) > 1 else 0)]
def part_of(n, x, y, cols, rows, under=ROCK, z=1):
    for j, r in enumerate(rows):
        for i, c in enumerate(cols):
            if tiles(n, c, r): lay(n, c, r, x + i, y + j, under, z)
def course(x0, x1, y, r):
    """one course of plain wall.  r: 0 the coping, 1 the blocks, 2 the foot"""
    for x in range(x0, x1 + 1): lay('stt_wall_m', 0, r, x, y)
def hole(x, y): h.raws.extend([(0, x, y, DARK), (1, x, y, 0), (2, x, y, 0)])
# ---- the Lamp Galleries: the middle stands four courses over the sides; the arch, with the lamps in it; the way in under it
for y, r in ((4, 0), (5, 1), (6, 1), (7, 1)): course(61, 67, y, r)
for y, r in ((8, 0), (9, 1), (10, 1), (11, 1), (12, 1), (13, 1), (14, 2)): course(58, 60, y, r); course(61, 67, y, max(r, 1)); course(68, 70, y, r)
for x in (63, 64, 65):
    for y in (7, 8): hole(x, y); h.raws.append((1, x, y, tiles('fw_brazier', 0, y - 7)[0]))
part_of('stt_arch_great', 62, 6, range(5), (0,), DARK); part_of('stt_arch_great', 62, 9, range(5), (3, 4), DARK); part_of('stt_arch_great', 62, 7, (0,), (1, 2), DARK); part_of('stt_arch_great', 66, 7, (4,), (1, 2), DARK); part_of('stt_arch_great', 63, 7, (1, 2, 3), (1, 2), z=2)
for y in (12, 13, 14): hole(64, y)
part_of('stt_gate_open', 63, 12, (0,), (0, 1, 1), DARK); part_of('stt_gate_open', 65, 12, (2,), (0, 1, 1), DARK); part_of('stt_gate_open', 64, 12, (1,), (0, 1), z=2)
for x in (58, 68): part_of('stt_wall_windows', x, 9, (3, 4, 5), (0, 1)); part_of('stt_wall_windows', x, 12, (0, 1, 2), (0, 1))
for x in (61, 67): part_of('stt_wall_drain', x, 12, (0,), (0, 1, 2)); part_of('stt_wall_windows', x, 9, (6,), (0, 1))
for x in (56, 71):
    for j, r in enumerate((0, 1, 2, 3, 2, 3, 2, 3, 4, 5)):
        for c in (0, 1): lay('stt_tower_round', c, r, x + c, 5 + j, z=2)
# ---- Face Street, the old front (west) and the newer one
for y, r in ((21, 0), (22, 1), (23, 1), (24, 1), (25, 1), (26, 2)): course(9, 19, y, r)
for y, r in ((20, 0), (21, 1), (22, 1), (23, 1), (24, 1), (25, 2)): course(23, 34, y, r)
part_of('stt_wall_windows', 10, 22, (6,), (0, 1)); part_of('stt_wall_windows', 12, 22, (3, 4, 5), (0, 1)); part_of('stt_wall_windows', 17, 22, (6, 7), (0, 1))
part_of('stt_wall_doors', 10, 25, (0, 1, 2), (0, 1)); part_of('stt_wall_doors', 14, 25, (6,), (0, 1)); part_of('stt_wall_doors', 16, 25, (0, 1, 2), (0, 1))
part_of('stt_wall_windows', 24, 21, (0, 1, 2), (0, 1)); part_of('stt_wall_windows', 28, 21, (6,), (0, 1)); part_of('stt_wall_windows', 30, 21, (3, 4, 5), (0, 1)); part_of('stt_wall_windows', 34, 21, (7,), (0, 1))
part_of('stt_wall_doors', 24, 24, (0, 1, 2), (0, 1)); part_of('stt_wall_doors', 32, 24, (6,), (0, 1)); hole(29, 25); hole(29, 24); part_of('stt_wall_doors', 28, 24, (3,), (0, 1), DARK); part_of('stt_wall_doors', 30, 24, (5,), (0, 1), DARK); part_of('stt_wall_doors', 29, 24, (4,), (0, 1), z=2)
# ---- the long bridge: paved like the street, a parapet each side of you, and three arches standing in the split
h.raws += [(1, x, y, themes.TINT['street_slate'][0]) for x in (38, 56) for y in (18, 19, 20)]
for x in range(39, 56):
    c = (x - 43) % 10
    for y in range(17, 22): h.raws += [(0, x, y, themes.TINT['street_slate'][0]), (1, x, y, 0), (2, x, y, 0)]
    h.raws.append((2, x, 17, tiles('stt_bridge_land', 0, 0)[0]))
    for r in range(4):
        if tiles('stt_bridge_land', c, r): lay('stt_bridge_land', c, r, x, 21 + r, z=2)
# ------------------------------------------------ timber: the square's edge, the front under it, and the porch
deck, wall = (2, 6), (3, 9)
def tim(c, r, x, y):
    t = tiles('gl_gym', c, r); b = tiles('gl_gym', *(deck if r < 8 or r > 12 else wall))[0]; t = [b] + [v for v in t if v != b]; h.raws.extend([(0, x, y, t[0]), (1, x, y, t[1] if len(t) > 1 else 0), (2, x, y, t[2] if len(t) > 2 else 0)])
for x in range(39, 54):
    for y in (43, 44, 51, 52): tim(*deck, x, y)
    for y, r in ((45, 7), (46, 8), (47, 9), (48, 9), (49, 9), (50, 12)): tim(1 if x == 39 else 8 if x == 53 else 3 if r != 12 else 2, r, x, y)                    # two posts, and boards between them
for x in (45, 46, 47):
    for y, r in ((48, 10), (49, 11), (50, 12)): tim(x - 42, r, x, y)                                   # the skull, and the door under it
for x, c in ((41, 2), (43, 2), (49, 6), (50, 7), (52, 2)):
    for y, r in ((47, 9), (49, 11)): tim(c, r, x, y)
for y, r in ((50, 12), (51, 13)): tim(7, r, 51, y)                                                     # its lamp
for x in range(39, 54):
    if not 45 <= x <= 47: tim(0 if x == 39 else 8 if x == 53 else 2 if x == 44 else 6 if x == 48 else 1, 15, x, 53)
for x, c in ((45, 3), (46, 4), (47, 5)): tim(c, 15, x, 53); tim(c, 16, x, 54)
for x0 in (40, 49):                                                                                    # the tables
    for c in (4, 5, 6, 7):
        for r in (5, 6): tim(c, r, x0 + c - 4, r + 38)
# ---- and every stair: planks, three wide
def stair(x, y, n=4):
    h.flight(x, y, 3, n, 'rust'); h.raws += [(2, x + i, y + j, tiles('pf_stairs_plank', i, j)[0]) for j in range(n) for i in range(3)]
for p in ((36, 21), (20, 22), (67, 21), (33, 45), (57, 45), (80, 19, 2)): stair(*p)
h.flight(43, 71, 3, 2, 'rust')
h.planks(0, 35, 7, 37, 'pier'); h.planks(25, 37, 28, 40, 'pier'); h.planks(35, 30, 39, 32, 'pier')
# ------------------------------------------------ the houses: clay tile on squared stone, each with its back to the rock
for n, x, y in (('dp71', 12, 16), ('dv3', 32, 15), ('dv3', 75, 16),                                     # the company's tin; the lamp hut at the lift, and the keepers' at the Galleries
                ('dv3', 10, 33), ('ap_pcred', 20, 34), ('gl_martblue', 30, 37), ('dv11', 61, 35), ('dp79', 75, 37), ('dp87', 10, 44),              # the lamp hut on the west road, the Lamp-House, the assay office with its shutters down, the house on the lip
                ('dv4', 75, 24), ('hg77', 66, 60), ('dp87', 75, 62), ('dv4', 19, 68)): h.house(n, x, y)     # the shelf; the foundry, which has to be brick; the assay shed; the hoist house
SIGNS = {"Caravaneers' Rest Door": (46, 50)}
h.knock = [(12, 16), (75, 16), (10, 33), (61, 35), (75, 37), (66, 60), (75, 62), (19, 68), (46, 50)]
P('stt_tower_step', 78, 5); P('fw_brazier', 80, 4)                                                     # the Spire: the lamp at the top of it is the last thing you lose sight of, going down the Vertebrae
# ---- the lift: two cages, the way in between them, and the fires that mark it
P('pf_minemouth', 23, 5); P('lm_lift', 20, 5); P('lm_lift', 27, 5); P('fw_brazier', 22, 6); P('fw_brazier', 26, 6)
P('pf_signpost', 21, 9); P('pf_signpost', 57, 17); P('pf_signpost', 43, 39); P('pf_signpost', 42, 67); P('wr_tally', 58, 38)
P('hb_crates4', 15, 14); P('hb_barrel2', 18, 14); P('lm_gen', 15, 11); P('pf_barricade', 18, 10); P('pf_barricade', 18, 12)                       # what the Deep Works brought, and where it says you can't go
P('nt_log', 9, 12); P('nt_log', 10, 13); P('nt_log', 8, 13); P('cv_frame', 10, 10)                                                                 # pit props, and one put together
P('x_boulder_rust', 31, 9); P('hb_barrels', 30, 14); P('hb_keg', 34, 15)                                                                           # what came up that wasn't ore; the oil, at the lamp hut
# ---- the ore line: from the cage, over the bridge, down to the square and down again to the furnace
rail = lambda k, *q: h.raws.extend((2, x, y, K.P1('cv_rail_' + k)) for x, y in q)
rail('h', *[(x, 8) for x in range(29, 35)]); rail('sw', (35, 8)); rail('v', *[(35, y) for y in range(9, 20)]); rail('ne', (35, 20)); rail('h', *[(x, 20) for x in range(36, 62)])
P('hb_crane', 62, 18); rail('h', *[(x, 28) for x in range(55, 62)]); rail('se', (54, 28)); rail('v', *[(54, y) for y in range(29, 43)]); P('hb_crane', 54, 40)
rail('v', *[(55, y) for y in range(52, 56)]); rail('ne', (55, 56)); rail('h', *[(x, 56) for x in range(56, 64)])
P('cv_cart', 31, 8); P('cv_cart', 57, 28); P('cv_cart', 60, 56)
# ---- the square: the bell that changes the shift, the stalls, and the tables on the edge of it
P('vb_bell', 46, 29); P('hb_keg', 49, 38); P('pf_stall3', 43, 32); P('pf_stall1', 39, 33); P('pf_stall0', 49, 33); P('hb_boxes', 52, 34); P('hb_barrel2', 42, 32); P('hb_cask', 53, 42); P('pf_logbench', 45, 43)
# ---- lamps, at every stair and where the road turns.  This is the town that makes them
for x, y in ((35, 24), (39, 25), (66, 24), (70, 24), (19, 19), (23, 18), (32, 43), (36, 43), (60, 43), (32, 49), (36, 49), (60, 49), (46, 68), (38, 28), (12, 34), (78, 36), (71, 38), (39, 15), (56, 15), (72, 15), (44, 58), (38, 62)): P('gl_lamp', x, y)
P('fw_brazier', 62, 14); P('fw_brazier', 66, 14)
for n, x, y in (('cr_purple_t', 59, 14), ('cr_blue_e', 60, 14), ('cr_pink_t', 68, 14), ('cr_orange_e', 69, 14), ('cr_teal_c', 58, 15), ('cr_purple_c', 70, 15)): P(n, x, y)
# ---- doorsteps.  Face Street hangs its washing on the front of the mountain
P('pf_p_laundry', 12, 24); P('pf_p_laundry', 30, 23); P('hb_barrel2', 13, 26); P('pf_planter1', 14, 27); P('hb_cask', 27, 25); P('cr_blue_c', 31, 26); P('cr_purple_c', 28, 26); P('pf_logbench', 24, 26); P('cv_tools', 30, 28)
P('hb_washline', 21, 29); P('hb_barrels', 16, 31); P('hb_rope', 8, 34); P('hb_cask', 8, 32); P('pf_planter1', 16, 34); P('hb_barrel2', 34, 35)
P('pf_logbench', 13, 47); P('hb_washline', 13, 42); P('hb_barrel2', 7, 43)                                                                         # the house on the lip
P('hb_washline', 79, 22); P('hb_keg', 73, 24)                                                                            # the shelf
P('hb_barrels', 57, 32); P('hb_barrels', 58, 32); P('hb_tables', 56, 35); P('hb_crates4', 79, 36); P('hb_boxes2', 80, 34); P('x_boulder_rust', 72, 30); P('hb_shed', 80, 29)
# ---- the quarry.  By the good stone: what's been cut off it, and the cutter's things
P('cr_purple_e', 51, 60); P('cr_blue_c', 50, 60); P('cv_tools', 49, 59); P('x_boulder_rust', 41, 59); P('hb_crane', 39, 53); P('stt_post_square', 42, 55); P('stt_post_square', 43, 56); P('stt_rubble', 41, 57); P('x_boulder_rust', 48, 54)
# the foundry: coal on one side, slag on the other, bars in front
for x, y in ((62, 58), (61, 59), (71, 52), (73, 51)): P('x_boulder_basalt', x, y)
P('hb_boxes', 71, 60); P('hb_barrels', 70, 59); P('pf_wagon', 61, 65); P('x_boulder_slate', 81, 59); P('x_boulder_slate', 79, 61); P('x_boulder_slate', 72, 68); P('cv_cart', 80, 64); P('hb_crates4', 70, 63); P('lm_gen', 70, 56); P('hb_barrel2', 79, 57)
# the stables, and the caravans, that go down the Vertebrae before it's light
h.rail(24, 52, 32, 59, gaps=((29, 59), (30, 59))); P('hb_shed', 25, 51); P('pf_hayrick', 30, 53); P('hb_barrel2', 31, 57)
P('pf_wagon', 32, 66); P('pf_wagon', 49, 66); P('hb_boxes', 36, 66); P('sh_campfire', 26, 68); P('wr_tent_bone', 29, 68); P('wr_tent_w', 52, 68); P('hb_boxes2', 37, 51); P('hb_barrels', 49, 51); P('hb_keg', 43, 52)
# the cistern, and the wheel that lifts it
P('eb_wheel0', 16, 52); P('hb_barrel2', 24, 60); P('hb_barrel2', 25, 61); P('cv_pump', 24, 65); P('hb_washline', 12, 64); P('ck_boulder', 41, 72); P('ck_boulder', 46, 72)
for n, x, y in (('x_pine_rust', 82, 40), ('x_tree_rust', 83, 31), ('x_pine_rust', 6, 40), ('x_tree_rust', 70, 46), ('x_pine_rust', 65, 29), ('x_tree_rust', 41, 26), ('x_pine_rust', 52, 27), ('x_tree_rust', 82, 66), ('x_pine_rust', 9, 66), ('x_tree_rust', 43, 11), ('x_pine_rust', 50, 8), ('x_tree_rust', 29, 45), ('x_pine_rust', 24, 34), ('x_tree_rust', 57, 68), ('x_pine_rust', 74, 54)): h.tree(n, x, y)
# ------------------------------------------------ who lives here
L = h.life
# the ore, and the ones it lives on
L('TIMBURR', 19, 9, face='right', why='is first in the queue for the cage.  Nobody goes down before the bell')
L('DRILBUR', 18, 9, face='right', why='is second in the queue, and could have dug it by now')
L('DRILBUR', 17, 10, 'sleeps', why='is third, and has lain down')
L('MACHOKE', 36, 12, 'walks', [(36, 19), (53, 19), (58, 19)], why='walks the tubs over the bridge and comes back for the next')
L('GURDURR', 65, 20, face='left', why='has the brake of the upper crane.  When he sneezes the whole square looks up')
L('ARON', 62, 28, face='left', why='has eaten the last two yards of the rail and is starting on the next')
L('ARON', 63, 27, 'sleeps', why='has had enough rail for today')
L('LAIRON', 56, 43, face='left', why="is the counterweight on the lower crane.  It's a good job: you sit")
L('MAGNEMITE', 59, 55, face='right', why='has stuck itself to the tub and rides in with it')
L('COALOSSAL', 72, 58, face='down', why="stands where the foundry's coal bunker should be, because he is the coal bunker")
L('ROLYCOLY', 62, 54, 'grazes', why='plays in the heap'); L('ROLYCOLY', 73, 55, 'grazes', why='plays in the heap')
L('MAGCARGO', 65, 62, face='up', why='keeps the foundry door warm so that it opens easily')
L('COPPERAJAH', 60, 62, 'walks', [(54, 62), (48, 64), (45, 66)], face='left', why='carries the bars to the head of the stair, where the wagons are')
L('CUFANT', 64, 65, face='left', why='has one bar, and is very careful with it')
# the square
L('SKITTY', 46, 34, face='left', why='sits under the date-bread stall with her mouth open')
L('PIDOVE', 47, 32, 'bolts', why="lives under the bell and has never got used to it"); L('PIDOVE', 48, 33, 'bolts', why='lives under the bell and has never got used to it')
L('LAMPENT', 59, 37, face='down', why="hangs with the lamps outside the lamp-house.  It's on no shift's tally"); L('LITWICK', 57, 37, face='right', why='is with it')
L('GROWLITHE', 40, 36, face='right', why='waits for somebody who went down on the early shift')
L('YAMPER', 76, 39, 'sleeps', why="lies on the step of the locked office.  'Back after lift inspection' was on Tuesday")
L('MACHOP', 48, 38, face='right', why='is arm-wrestling for the last ginger biscuit'); L('MACHOP', 50, 38, face='left', why='is winning')
L('MUNCHLAX', 48, 44, face='right', why='comes with the tables'); L('AUDINO', 23, 36, face='left', why='knows who has been underground by the cough, and has a word with them before they reach the door')
# the water
L('BUIZEL', 46, 26, 'swims', [(48, 25), (46, 28)], why='rides the falls down to the pool and walks back up')
L('PANPOUR', 24, 41, face='down', why="is minding the washing for the miner's wife")
L('CHINCHOU', 14, 57, 'swims', [(18, 58), (12, 59)], why='lights the cistern from underneath.  The keeper pays it in berries'); L('CHINCHOU', 17, 56, 'swims', [(20, 57), (13, 56)], why='is learning to')
L('KLINK', 25, 64, face='left', why='is the third wheel on the hoist.  It only has two')
# Face Street, the shelf, the lip
L('MINCCINO', 18, 27, face='down', why='sweeps the step.  The mountain puts it back'); L('SABLEYE', 33, 26, face='left', why="does the gem-cutter's stock-taking, and his stock"); L('CUBONE', 14, 46, face='down', why='sits with its feet over the drop'); L('GLAMEOW', 80, 25, 'sleeps', why='has the warmest ledge in Cragholm')
L('ONIX', 44, 14, 'sleeps', why='was here before the town.  They dug round him in the second year and he has slept through it since')
L('SKARMORY', 62, 24, 'flies', [(49, 16), (36, 10), (47, 5), (70, 12)], why='goes round the two horns looking for loose metal')
# the quarry and the caravans
L('CONKELDURR', 54, 60, face='left', why='is thinking about where to hit it')
L('ROGGENROLA', 40, 60, 'sleeps', why='has been stacked with the cut stone twice'); L('ROGGENROLA', 39, 60, 'sleeps', why='has been stacked with the cut stone twice')
L('NUMEL', 28, 55, 'sleeps', why='starts at midnight'); L('NUMEL', 27, 57, 'grazes', why='starts at midnight'); L('DONPHAN', 30, 62, face='right', why="won't have a harness on until the lamps are lit"); L('PHANPY', 32, 62, 'grazes', why='rolls down the yard and has to be fetched')
L('DIGLETT', 80, 66, 'bolts', why='comes up in the dry grass, where the ground is soft')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
