"""The Rootdeep (680).
ONE SENTENCE   The wood is on the other side of the ceiling: you never see a tree down here, only what holds it up, and the road is a root.  You walk up one to get to the next hall, and up another to get out.
THE BIG THING  The two great roots.  One comes down out of the middle hall into the bottom one, to the right; the other comes down out of the lift hall into the middle one, to the left.  Each is a ramp with
               the grain running along it, and it's the only way up.
WHO            Whatever lives on wood, on what grows on dead wood, or in the holes it leaves.  And, at the very bottom, the one tree there is.
SMALL PLACES   1. the lift, and the people who won't go up in it      2. the ore-road the roots have taken back      3. the root that bleeds, in the east grotto
               4. the ring of mushrooms, and who dances in it      5. the brazier, and what's asleep round it      6. the crypt: where every root on the map is going, and what they've grown round
9 the lift hall, 6 the middle, 3 the bottom, 0 the crypt; the rock is three lines up from wherever you stand, and a root is three lines up from the floor it lies on."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 72, 130
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); X = lambda *p: d.area('#', *p)
# ---- the way to Mothwell, and the lift hall
R((29, -1), (40, -1), (41, 5), (44, 9), (44, 17), (28, 17), (28, 12), (30, 7)); R((22, 18), (28, 16), (45, 16), (51, 17), (57, 19), (62, 23), (63, 28), (58, 32), (53, 36), (50, 41), (49, 47), (26, 47), (21, 43), (17, 40), (16, 34), (19, 29), (17, 23))
# ---- the middle hall
R((9, 53), (13, 50), (21, 49), (28, 47), (50, 47), (56, 46), (63, 48), (66, 54), (65, 60), (60, 65), (55, 70), (50, 74), (47, 84), (36, 83), (27, 83), (23, 80), (14, 80), (6, 77), (7, 69), (4, 64), (5, 58))
# ---- the bottom one, and the grotto off it
R((28, 86), (38, 84.5), (48, 87), (53, 83), (52, 78), (56, 76.5), (64, 76.5), (69, 81), (70, 88), (71, 94), (73, 95), (73, 101.5), (66, 104), (56, 104), (46, 105), (28, 105), (25, 101), (18, 98), (11, 95), (9, 90), (14, 86), (22, 87))
X((40, 18), (44, 15.5), (51, 16.5), (49, 19.5), (43, 20.8), (40, 20.8))                                                                                   # the spur the black site is behind
# ---- the crypt, which isn't under anything in particular; it's where they were all going
R((18, 109), (24, 107), (41, 107), (49, 109), (52, 114), (50, 121), (44, 125), (34, 128), (24, 127), (15, 123), (11, 117), (13, 112))
# ---- where the drips have got to
d.area('~', (12, 90), (16, 88), (21, 90), (22, 93), (18, 95), (13, 94))
d.area('~', (2, 63), (6, 61.5), (9, 63), (11, 65), (15, 65), (15, 69), (11, 69), (9, 71), (2, 71), on='.')                                                              # and this one's across the way: nobody gets round behind the root with dry feet
G = lambda k, *p: d.area(k, *p, on='.')
G('l', (16, 34), (20, 30), (22, 34), (20, 39), (24, 42), (26, 46), (20, 43), (16, 39)); G('l', (55, 18), (60, 22), (63, 28), (59, 30), (55, 26)); G('l', (40, 40), (46, 38), (46, 43), (41, 45)); G('l', (41, 5), (44, 10), (44, 15), (42, 15), (39, 9))
G('l', (6, 58), (11, 52), (15, 51), (12, 56), (10, 61), (5, 61)); G('l', (59, 47), (64, 49), (67, 55), (65, 60), (61, 64), (62, 57), (63, 52)); G('l', (37, 47), (43, 47), (42, 51), (40, 55), (38, 53)); G('l', (24, 68), (30, 62), (35, 60), (34, 66), (28, 72), (25, 73)); G('l', (30, 81), (35, 78), (39, 78), (42, 80), (43, 84), (30, 84)); G('l', (8, 72), (13, 74), (12, 76), (7, 75))
G('l', (30, 85), (35, 85), (34, 90), (31, 92)); G('l', (42, 92), (50, 88), (53, 93), (53, 98), (46, 99), (43, 96)); G('l', (62, 77), (67, 79), (69, 84), (66, 84), (63, 80)); G('l', (66, 87), (70, 88), (72, 95), (67, 94)); G('l', (9, 90), (14, 86), (21, 86), (17, 88), (12, 90)); G('l', (56, 101), (66, 102), (66, 104), (56, 104))
G('g', (29, 110), (34, 108), (41, 111), (43, 117), (40, 122), (33, 123), (27, 121), (25, 116)); G('l', (13, 111), (20, 109), (22, 113), (17, 117), (12, 117)); G('l', (24, 124), (30, 123), (31, 128), (23, 127)); G('l', (37, 123), (45, 121), (46, 124), (38, 127))
d.area('.', (29, 113), (33, 111), (38, 113), (40, 117), (37, 120), (31, 120), (28, 117), on='g')                                                                                      # nobody treads there but whoever lives there
COVER = d.text()
KEY = dict(l='tg_lime', g='tg_gold', p='tg_pink')
h = Sketch(W, H, 57, rock('moss'), "0-129| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), steps='moss', shade='e', ground=[[23799, 23800], [23801, 23802]])
g = h.c != '#'
for i in range(3): edge(h, 9 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 42, 0), (12, 44, 0), (24, 46, 0), (36, 45, 0), (46, 44, 1), (53, 42, 1), (61, 39, 1))])
for i in range(3): edge(h, 6 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 85, 0), (10, 83, 0), (22, 82, 0), (42, 81, 1), (47, 77, 1), (50, 74, 1), (54, 71, 1), (59, 68, 1), (64, 65, 1))])
for i in range(3): edge(h, 3 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 108, 0), (10, 106, 0), (20, 104, 0), (43, 104, 1), (51, 106, 1), (58, 109, 1))])
floor = h.ht.copy(); far = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht += np.minimum(far, 3)
# ---- the two great ones.  Each is a ramp where it hangs between two halls, and a road where it lies in the floor of the upper one, all the way back to the wall it came down
wood = np.zeros((H, W), bool); C_ = lambda w, *p: Canvas(W, H, '.').run('#', w, *p)
def ramp(top, *lines):
    for n, m in enumerate(lines): h.ht[m] = np.maximum(h.ht[m], top - len(lines) + 1 + n); wood[m] = True
one = [(46, 77), (50, 81), (55, 85), (58.5, 88), (59, 95)]; two = [(33, 43), (33, 47), (31, 52), (27, 57), (23, 62), (19, 66), (18, 69)]
ramp(6, C_(10, *one), C_(8, *one), C_(6, *one)); ramp(9, C_(10, *two), C_(8, *two), C_(6, *two))
bark = C_(6, (47, 78), (49, 73), (53, 67), (56, 61)) | C_(5, (56, 61), (58, 55), (57, 50), (58, 45)) | C_(6, (33, 44), (35, 38), (37, 33)) | C_(5, (37, 33), (36, 27), (36, 17)) | C_(4, (36, 34), (29, 33), (24, 29), (22, 24), (22, 16)) | C_(4, (38, 33), (46, 31), (52, 26), (53, 20), (53, 14)); bark &= g
pale = C_(5, (57, 66), (58, 71), (57, 74)) | C_(3, (57, 74), (57, 75.5))                                                                                          # the one that bleeds is another tree's: white
# ---- the lesser ones lie on top of the floor and go over the edges with it
def lies(up, w, *p):
    m = C_(w, *p); lo = floor + up; h.ht[m] = np.maximum(h.ht[m], np.where(g[m] | wood[m], lo[m], lo[m] + np.minimum(far[m], 3))); wood[m] = True
lies(1, 6, (74, 29), (64, 33), (56, 36), (50, 40), (47, 45), (48, 51), (45, 55)); lies(2, 4, (74, 29), (64, 33), (56, 36), (50, 40), (47, 45), (48, 51)); lies(1, 5, (56, 50), (58, 45), (62, 39), (68, 35), (75, 33)); lies(2, 3, (58, 46), (62, 39), (68, 35), (75, 33)); lies(1, 5, (45, 55), (47, 59), (48, 63)); lies(1, 4, (48, 62), (46, 66), (42, 69))
lies(1, 6, (-3, 76), (6, 78), (14, 79), (20, 79), (22, 78)); lies(1, 5, (22, 77), (27, 80), (28, 85), (25, 91), (26, 97), (24, 103), (25, 108), (27, 112)); lies(2, 4, (-3, 76), (6, 78), (14, 79), (20, 79), (22, 78)); lies(2, 3, (22, 77), (27, 80), (28, 85), (25, 91), (26, 97), (24, 103), (25, 108))
lies(1, 5, (75, 113), (64, 109), (54, 105), (48, 105), (46, 109), (43, 112)); lies(2, 3, (75, 113), (64, 109), (54, 105), (48, 105), (46, 109)); lies(1, 5, (-3, 123), (9, 120), (16, 120), (22, 118)); lies(2, 3, (-3, 123), (9, 120), (17, 120)); lies(1, 5, (35, 133), (34, 128), (33, 125)); lies(2, 3, (35, 133), (34, 128)); lies(1, 5, (75, 124), (62, 121), (52, 118), (46, 118)); lies(2, 3, (75, 124), (62, 121), (52, 118)); m = pale; h.ht[m] = np.maximum(h.ht[m], np.where(far[m] > 0, h.ht[m] + 1, 4)); wood |= m
h.ridges = True; h.settle(); h.rocky[:] = False; h.wild[:] = False; h.wet &= h.ht == floor
h.flight(16, 71, 4, 3, 'brown'); h.flight(57, 97, 4, 3, 'brown'); h.flight(35, 104, 4, 3, 'moss')
rl = h.roles(); BROWN, BONE = rock('brown'), rock('bone'); bs = shapes(bark | wood)
# ---- the floors: worked earth at the top, black and wet at the bottom, and in the crypt, grass
slate_ = Canvas(W, H, '.').area('L', (12, 84), (50, 84), (54, 78), (68, 75), (74, 90), (74, 97), (62, 101), (54, 104), (20, 104), (10, 97)) & g; ls = shapes(slate_); turf = Canvas(W, H, '.').area('T', (15, 111), (24, 107), (34, 108), (43, 108), (49, 112), (47, 121), (40, 125), (26, 126), (15, 121)) & g; ts_ = shapes(~turf)
L4 = [K.P1('L_f%d' % i) for i in range(4)]
def inside():
    st = {(x + i, y + j) for x, y, w, n, _ in h.flights for i in range(w) for j in range(n)}
    for y in range(H):
        for x in range(W):
            r = rl.get((x, y))
            if (x, y) in st: r = None
            if wood[y, x]: h.raws.append((0, x, y, K.P1('E_floorpatch_00')))
            elif bark[y, x]: h.raws.append((1, x, y, K.P1('E_floorpatch_%02d' % bs[y, x])) if bs[y, x] else (0, x, y, K.P1('E_floorpatch_00')))
            elif not g[y, x] and far[y, x] >= 3: h.raws.append((0, x, y, K.P1('E_m3a' if (x + y) % 2 else 'E_m3b')))
            elif turf[y, x]: h.raws.append((0, x, y, int(K.SH_GRASS[y % 2][x % 2])))
            elif slate_[y, x] and h.c[y, x] != '~': h.raws.append((1, x, y, K.P1('L_floorpatch_%02d' % ls[y, x])) if ls[y, x] and h.c[y, x] == '.' and not r else (0, x, y, L4[(y % 2) * 2 + x % 2]))
            if r and wood[y, x]: h.raws.append((1, x, y, (BONE if pale[y, x] else BROWN)['grass'][r]))
inside()
# ---- and what holds them up: a trunk that comes down the wall out of the dark.  (x, the row its feet are on, how much of it you can see)
T2 = K.STAMPS['pf_g_tree2']['layers']
def trunk(x, y, n):
    for j in range(n):
        s = max(3, 5 - j)
        for i in (0, 1):
            X, Y = x + i, y - j
            if not 0 <= Y < H: continue
            dark = not g[Y, X] and far[Y, X] >= 3; h.raws += [(1 if dark else 2, X, Y, int(T2[1][s][1 + i]))]
for t in ((21, 20, 9), (24, 19, 7), (18, 23, 10), (52, 19, 8), (55, 20, 10), (12, 52, 7), (9, 55, 9), (62, 78, 7)): trunk(*t)
# ---- the lift, and what's kept of the workings round it
h.lay(680, 30, 12, 46, 26, only=['lm_lift', 'pf_minemouth', 'pf_signpost'])
for x, y, n in ((21, 20, 9), (24, 19, 7), (18, 23, 10), (52, 19, 8), (55, 20, 10), (12, 52, 7), (9, 55, 9), (62, 78, 7)):
    for i in (0, 1):
        for j in (0, 1): h.raws.append((2, x + i, y - n + 1 + j, K.P1('E_shadow')))                         # the dark has the top of it
def rail(k, *at): h.raws.extend((2, x, y, K.P1('cv_rail_' + k)) for x, y in at)
rail('v', *[(36, y) for y in range(19, 29)]); rail('end', (36, 29)); rail('h', *[(x, 102) for x in range(30, 72)]); rail('h', *[(x, 98) for x in range(18, 23)])
for n, x, y in (('pf_signpost', 64, 94), ('fw_brazier', 31, 94), ('cv_lamp_on', 56, 98), ('cv_lamp_on', 62, 98), ('cv_lamp_on', 15, 72), ('cv_lamp_on', 21, 72), ('cv_lamp_on', 34, 103), ('cv_lamp_on', 39, 103)): h.put(n, x, y)
for n, x, y in (# the lift: the yard, and everything people brought with them and then didn't take up
                ('hb_crane', 29, 9), ('hb_crates4', 29, 15), ('hb_barrel2', 28, 14), ('cv_cart', 36, 27), ('cv_lamp_on', 33, 14), ('cv_lamp_on', 39, 14), ('cv_post', 32, 5), ('cv_post', 39, 5),
                ('hb_boxes', 26, 21), ('hb_boxes2', 28, 20), ('hb_washline', 24, 22), ('wr_firering', 27, 25), ('pf_logbench', 28, 27), ('wr_sacks', 25, 24), ('hb_keg', 30, 21),
                ('E_rock0', 53, 30), ('E_rubble0', 50, 32), ('E_rubble1', 52, 32), ('x_boulder_moss', 52, 28),
                # what grows on roots
                ('cv_fung1', 23, 33), ('cv_fung1', 24, 32), ('cv_fung0', 49, 21), ('cv_fung0', 57, 24), ('cv_fung0', 27, 39), ('cv_shelf', 38, 49), ('cv_shelf', 37, 51), ('cv_shelf', 30, 60), ('cv_shelf', 26, 65), ('cv_shelf', 24, 68), ('cv_shelf', 48, 53), ('cv_shelf', 49, 64), ('cv_shelf', 21, 78), ('cv_shelf', 27, 90), ('cv_shelf', 28, 95), ('cv_shelf', 50, 88), ('cv_shelf', 53, 93),
                # the ring
                ('cv_fung0', 57, 52), ('cv_fung0', 59, 51), ('cv_fung0', 61, 52), ('cv_fung0', 62, 54), ('cv_fung0', 61, 56), ('cv_fung0', 59, 57), ('cv_fung0', 57, 56), ('cv_fung0', 56, 54),
                # the ore-road, and what stopped on it
                ('cv_cart', 47, 102), ('cv_cart', 50, 102), ('cv_cart', 20, 98), ('E_rubble0', 44, 101), ('S_rock0', 45, 103), ('hb_crates4', 42, 100), ('cv_tools', 41, 99), ('cv_fung0', 47, 101), ('cv_fung1', 51, 101), ('cv_lamp_on', 69, 94), ('cv_lamp_on', 69, 101),
                # round the brazier
                ('pf_logbench', 33, 97), ('wr_sacks', 29, 93), ('hb_barrel2', 33, 92),
                # the drips
                ('L_stal', 11, 94), ('L_stal', 20, 86), ('L_stal', 23, 93), ('L_stal', 40, 87), ('L_stal', 63, 88), ('x_boulder_slate', 22, 88), ('E_stal', 31, 76), ('E_stal', 33, 75), ('E_stal', 32, 77), ('E_stal', 17, 31), ('E_stal', 47, 40),
                # the root that bleeds: what ran out of it has set
                ('cr_red_c', 58, 78), ('cr_red_e', 59, 77), ('cr_red_c', 56, 78), ('cv_tools', 61, 80), ('nt_log', 64, 85),
                # the crypt
                ('pf_glow', 32, 114), ('pf_glow', 35, 115), ('pf_glow', 33, 117), ('pf_g_tree2', 32, 110), ('nt_azalea1', 37, 117), ('nt_azalea0', 38, 115), ('nt_lily', 30, 116), ('nt_fern0', 31, 115), ('nt_fern1', 36, 120), ('nt_shrub1', 28, 119), ('cv_fung0', 20, 116), ('cv_fung0', 22, 115), ('cv_fung0', 45, 122), ('cv_fung0', 47, 113), ('x_boulder_moss', 44, 116)): h.put(n, x, y)
L = h.life
L('PARASECT', 23, 36, 'grazes', why='the mushroom goes where the wood is softest, and takes the rest of it along')
L('KOMALA', 53, 34, 'sleeps', why='asleep with its arms round the biggest log it has ever had')
L('BIBAREL', 40, 71, face='up', why="has been at the end of this root for a month")
L('BIDOOF', 38, 71, face='right', why='gets the shavings')
L('TREVENANT', 54, 22, face='down', why="stands very still between two trunks and hopes nobody counts them")
L('BRAMBLIN', 31, 50, 'walks', [(26, 58), (20, 65)], why='blown down the root by the draught from the lift, and up again by the draught from the tunnel')
L('SHIINOTIC', 59, 59, face='up', why="leads the dance")
L('MORELULL', 55, 56, face='right', why='is in the dance')
L('MORELULL', 63, 56, face='left', why='is in the dance, and going the wrong way round')
L('FOONGUS', 12, 60, face='down', why="sits in the corner being something you'd want to pick up")
L('TOEDSCOOL', 50, 68, 'bolts', face='left', why='runs away on two legs, and very fast')
L('TOEDSCRUEL', 52, 66, 'bolts', face='left', why='runs away after it')
L('BOLDORE', 45, 73, face='down', why='stuck half way out of the floor for years, and no longer minds')
L('ONIX', 40, 95, 'sleeps', why="has lain down along the ore-road, and everybody takes it for another root")
L('HARIYAMA', 32, 98, face='up', why='warms its hands at the brazier, one and then the other')
L('LIEPARD', 34, 95, 'sleeps', why='has the warm side')
L('MABOSTIFF', 30, 97, 'sleeps', why="came in with somebody who went up in the lift")
L('TYMPOLE', 15, 91, 'swims', [(20, 92), (17, 94)], why='sings back to the drips')
L('TYMPOLE', 19, 93, 'swims', [(14, 93), (16, 90)], why='sings the other part')
L('DRUDDIGON', 66, 86, 'sleeps', why='likes the grotto because nobody else goes near the root that bleeds')
L('TORTERRA', 33, 116, 'sleeps', why="lay down here before the roots came through, and its tree went on growing.  It's the only one you'll see down here, and every root on the map is on its way to it")
L('GROTLE', 31, 118, 'sleeps', face='right', why='lies as close as it can get')
L('TURTWIG', 35, 118, face='left', why='waiting for one of them to wake up')
L('CUTIEFLY', 36, 113, 'flies', [(37, 110), (33, 109), (30, 112), (33, 114)], why="found the one tree, and isn't going to tell anybody")
L('DUGTRIO', 34, 7, face='down', why='dug under the north ravine, which is why it came down, and would rather not talk about it')
L('DIGLETT', 31, 9, face='right', why='was digging with it')
L('DIGLETT', 37, 10, face='left', why='says it was the other one')
L('LILLIPUP', 25, 26, face='up', why="somebody's, sitting by the boxes.  As far as it knows this is where they live now")
L('VOLBEAT', 44, 25, 'flies', [(48, 29), (44, 33), (40, 29)], why='writes his name in the dark, over and over')
L('ILLUMISE', 47, 31, 'flies', [(43, 28), (45, 24), (50, 27)], why='pretends not to be able to read it')
L('NINCADA', 38, 61, face='left', why='has its nose in the great root and has not taken it out for years')
L('NINCADA', 37, 66, face='left', why='the same, a bit further down the same root')
L('NINJASK', 40, 58, 'flies', [(44, 65), (36, 72), (30, 64), (36, 54)], why='got out of its shell this morning and has not stopped since')
L('SURSKIT', 7, 64, 'swims', [(11, 67), (8, 69)], why='skates on the only flat water for a mile')
L('GRAVELER', 54, 100, 'walks', [(47, 100)], why='rolls along where the carts used to, and rolls back')

