"""Thistledown Manor (546).
ONE SENTENCE   The play's still on.  Every room in the house is set for its scene, the props are where the stage-hands left them, and the furniture has started coming in on cue.
THE BIG THING  The landing.  They took the ceiling out of it for a stage: it has the tallest wall in the house, painted battlements along the back, footlights along the front, and a bell for midnight.  The grand stair is
               the way up onto it, and the hall at the bottom of the stair is the stalls.  There's one seat.
WHO            The cast, who were never told it had closed; the props, who've been in it so long they think they're cast; and the house, which has its own ideas.
SMALL PLACES   1. the green room: four dressing places, and one of them under a sheet (so is his bust in the hall, and his face in the picture)   2. the parlour, which is the Queen's closet, with somebody behind the arras
               3. the conservatory, which is the graveyard: a tree's gone through the roof, and Yorick's been dug up every night for sixty years   4. the hall: the coats nobody came back for, and the garden coming in
               under the door from the conservatory as far as the carpet
The three rooms where the armchairs walk (the gallery, the stair hall, the dining room) are as they were, tile for tile.  Everything else is drawn here.
Upstairs is the top of the page: the gallery, the stage, the green room.  Downstairs: the parlour, the conservatory, the hall, the dining room."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 56, 40; P1 = K.P1
f = np.full((H, W), ' ')
def box(ch, x0, y0, x1, y1): f[y0:y1 + 1, x0:x1 + 1] = ch
# ================================ the floors, room by room.  A letter is a room; what isn't a letter is the dark between
# ---- upstairs: the gallery and its door; the stage; the green room, with the wardrobe up a step at the back
box('g', 3, 9, 18, 13); box('g', 19, 9, 20, 9); box('k', 21, 9, 21, 9)
box('l', 22, 9, 35, 15)
box('r', 38, 9, 52, 13); box('r', 39, 14, 51, 14); box('r', 49, 7, 52, 8); box('r', 36, 12, 37, 12)
# ---- the stair, the hall at the foot of it, and the way through to the front hall
box('s', 27, 16, 30, 18); box('s', 24, 19, 33, 25); box('s', 28, 26, 29, 26)
# ---- the front hall, the front door, and the two ways off it
box('v', 21, 30, 36, 36); box('v', 23, 37, 34, 37); box('v', 28, 27, 29, 29); box('v', 28, 38, 29, 39); box('v', 37, 31, 38, 31); box('v', 19, 34, 20, 34)
# ---- the parlour, and the corner they kept the music in
box('p', 3, 19, 17, 24); box('p', 18, 21, 20, 23); box('p', 10, 25, 11, 25)
# ---- the conservatory: it runs out to a point in the south-west, where the glass was lowest
box('c', 10, 26, 11, 29); box('c', 3, 30, 17, 35); box('c', 3, 36, 16, 36); box('c', 3, 37, 14, 37); box('c', 4, 38, 9, 38); box('c', 18, 34, 18, 34)
# ---- the dining room and the back stair
box('d', 41, 27, 53, 29); box('d', 40, 30, 53, 30); box('d', 39, 31, 53, 31); box('d', 49, 24, 49, 26)
#        room: paper, floor, how many rows of wall stand over it
ROOM = dict(g=('H', 'H', 3), k=('F', 'H', 3), l=('F', 'N', 5), r=('N', 'P', 3), s=('F', 'H', 3), v=('F', 'H', 3), p=('P', 'P', 3), c=('G', 'G', 3), d=('N', 'N', 3))
IN = f != ' '
h = Sketch(W, H, 59, rock('chalk'), "0-39| 0", Canvas(W, H, '.').text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='chalk', ground=P1('H_f0'))
h.wild[:] = False
def floor(k, x, y): v = (x * 7 + y * 13 + (x // 3) * 5) % 9; return P1('%s_f%d' % (ROOM[k][1], 0 if v < 4 else 1 if v < 7 else 2 if v < 8 else 3))
# ---- the walls stand on the row above a floor; which piece goes where is the paper's own business
wall = {}
for x in range(W):
    for y in range(1, H):
        if IN[y, x] and not IN[y - 1, x]:
            k = f[y, x]; n = ROOM[k][2]
            for j in range(1, n + 1):
                if y - j >= 0 and not IN[y - j, x]: wall[x, y - j] = (k, 'base' if j == 1 else 'lip' if j == n else 'face')
edge = {}
for y in range(H):
    for x in range(W):
        if IN[y, x] or (x, y) in wall: continue
        a = f[y, x + 1] if x + 1 < W and IN[y, x + 1] else wall.get((x + 1, y), ' ')[0]; b = f[y, x - 1] if x and IN[y, x - 1] else wall.get((x - 1, y), ' ')[0]
        if a != ' ': edge[x, y] = (a, 'E')
        elif b != ' ': edge[x, y] = (b, 'W')
        elif y and IN[y - 1, x]: edge[x, y] = (f[y - 1, x], 'Nm')
built = IN.copy()
for x, y in list(wall) + list(edge): built[y, x] = True
far = ND.distance_transform_cdt(np.pad(~built, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
def ink(x, y, a, b=0, c=0): h.raws += [(0, x, y, a), (1, x, y, b), (2, x, y, c)]
for y in range(H):
    for x in range(W):
        dark = P1('F_m%d%s' % (min(3, max(0, int(far[y, x]) - 1)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))
        if IN[y, x]: ink(x, y, floor(f[y, x], x, y))
        elif (x, y) in wall:
            k, r = wall[x, y]; first = wall.get((x - 1, y), (0, 0))[1] != r; last = wall.get((x + 1, y), (0, 0))[1] != r
            s = 'm' if first and last else 'w' if first else 'e' if last else ('m1' if (x * 5 + y) % 3 == 0 else 'm')
            ink(x, y, P1('F_m0a') if r == 'lip' else floor(k, x, y), P1('%s_%s%s' % (ROOM[k][0], r, s)))
        elif (x, y) in edge: ink(x, y, dark, P1('%s_%s' % (ROOM[edge[x, y][0]][0], edge[x, y][1])))
        else: ink(x, y, dark)
def rug(c, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.raws.append((1, x, y, P1('mn_rug%s_%s' % (c, (('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')) or 'c'))))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)

# ================================================================ THE STAGE
# the back of it: the company, with one face painted out; the clock, which says twelve; battlements, in canvas; and the watch, who are two suits of armour, the company being short of men
P(('mn_company', 28, 7), ('mn_clock', 23, 8), ('mn_flats', 25, 8), ('mn_armour', 27, 8), ('mn_armour', 30, 8), ('mn_flats', 31, 8), ('mn_flats', 33, 8))
# the front of it
one('mn_footlight', (23, 15), (24, 15), (25, 15), (32, 15), (33, 15), (34, 15)); one('mn_newel', (26, 15), (31, 15))
# the bell they ring for midnight, in the wings; and the one lamp every theatre leaves lit on an empty stage
P(('vb_bell', 22, 11), ('cv_lamp_on', 26, 10))
# the other wing: the flats for the scenes that aren't on, and what the flies are weighted with
P(('mn_flats', 34, 13),); one('wr_sandbags', (35, 10)); one('hb_rope', (34, 10))
one('mn_dust0', (29, 13), (24, 10)); one('mn_dust1', (32, 13), (27, 12)); one('mn_wax', (33, 14), (24, 14))

# ================================================================ THE GREEN ROOM
# four places, in the order they take their bow: the Fool's, with his bells in a hatbox; Laertes's, covered; Dame Rosamund's, and her gown on the stand; the King's
P(('mn_mirror', 39, 8), ('mn_sheet_tall', 42, 8), ('mn_dummy', 44, 8), ('mn_mirror', 45, 8), ('mn_mirror', 48, 8), ('mn_coat', 38, 8))
one('mn_hatboxes', (40, 9)); one('mn_orchid', (46, 9)); one('mn_trunk', (47, 9))
# the wardrobe, up its step
P(('mn_rail', 49, 6), ('mn_rail', 51, 6))
rug('G', 40, 11, 50, 12)
# where they sat between calls
P(('mn_sofaG', 41, 14), ('mn_console', 44, 14)); one('mn_table_s', (40, 14)); one('mn_tea', (43, 14)); one('mn_rocking', (51, 13)); one('mn_trunk_open', (50, 14)); one('mn_wax', (46, 13)); one('mn_dust2', (39, 12), (49, 10))

# ================================================================ THE PARLOUR, which is the closet
P(('mn_window', 5, 16), ('mn_window', 15, 16), ('mn_fire', 9, 18), ('mn_candelabra', 8, 18), ('mn_china', 12, 18), ('mn_books', 14, 18), ('mn_books', 15, 18))
one('mn_portK', (7, 17)); one('mn_portQ', (13, 17)); one('mn_table_s', (17, 19))
P(('gw_drape1', 3, 17),)                                                                                       # the arras
rug('B', 6, 20, 13, 22)
# her chair, and his, that nobody's had the cover off; tea for two
one('mn_chairR_right', (7, 21)); one('mn_sheet_chair', (13, 21)); one('mn_tea', (10, 21)); P(('mn_sofa_up', 9, 22),)
P(('mn_piano', 3, 22), ('mn_sideboard2', 7, 24)); one('mn_globe', (14, 24)); one('mn_petals', (11, 23), (12, 24)); one('mn_dust0', (16, 22), (5, 20))
# the music corner
P(('mn_harp', 19, 20),); one('mn_gramophone', (20, 21))

# ================================================================ THE CONSERVATORY, which is the graveyard
h.tree('tr_oak2', 15, 31)                                                                                      # it went through the roof the winter after they stopped heating the place
one('mn_pane_broken', (14, 28), (13, 28)); one('mn_shards', (14, 30), (13, 33), (16, 34), (12, 30)); one('mn_ivy0', (5, 29), (13, 29)); one('mn_ivy1', (8, 29), (4, 29))
P(('ak_fern', 3, 30), ('mn_fountain', 9, 32), ('nt_sapling', 7, 29), ('nt_shrub0', 3, 32)); one('mn_trough_l', (5, 30)); one('mn_trough_r', (6, 30))
P(('cv_shaft', 6, 29), ('cv_shaft', 11, 33))
# the plot: three stones out of a real churchyard, one for each of them that's gone, and the hole they dig every night
GV = K.STAMPS['gl_graves']['layers']
def stone(kind, x, y): one(int(GV[1][6][kind]), (x, y - 1)); one(int(GV[1][7][kind]), (x, y))                         # one headstone of the row of them: its top, and its foot on (x, y)
stone(3, 4, 38); stone(5, 6, 38); stone(3, 8, 38); stone(5, 3, 36); one(int(GV[2][5][4]), (9, 38))                       # and the pumpkin somebody left
one('mn_soil', (6, 35), (7, 35), (6, 36), (7, 36), (5, 35)); one('mn_leaves0', (9, 36), (12, 35), (4, 34)); one('mn_leaves1', (11, 37), (8, 34), (14, 36)); one('mn_leaves2', (13, 37), (5, 33), (10, 35))
one('gr_tuft0', (15, 35), (14, 34), (12, 36)); one('gr_tuft1', (11, 31), (15, 34), (13, 35)); one('gr_clover0', (14, 33), (16, 36))
P(('mn_bench', 11, 35),)                                                                                       # where you sat to look at the garden, when it was outside

# ================================================================ THE HALL
rug('R', 27, 30, 30, 37)
# tonight, and every night
one('pf_bill0', (23, 28)); one('pf_bill2', (24, 28)); one('pf_bill1', (33, 28)); one('mn_portK', (25, 29))
P(('mn_console', 22, 30), ('mn_candelabra', 26, 29), ('mn_candelabra', 31, 29), ('mn_chandelier', 27, 32))
# the cloakroom.  Four coats and an umbrella, since AF 211
P(('mn_coat', 32, 29), ('mn_coat', 33, 29), ('mn_coat', 34, 29), ('mn_coat', 35, 29)); one('mn_umbrella', (36, 30)); one('mn_webhang', (36, 33))
# the company, in plaster, by the door: three of them, and one they've put a sheet over
P(('mn_bust', 24, 36), ('mn_bust', 26, 36), ('mn_bust', 31, 36), ('mn_sheet_tall', 33, 36))
# the garden: out under the conservatory door, along the skirting, and up through the boards by the carpet
one('gr_tuft0', (19, 34), (22, 33), (25, 33), (24, 35)); one('gr_tuft1', (21, 35), (17, 34), (23, 35)); one('gr_tuft2', (22, 35), (20, 34)); one('gr_clover0', (21, 33), (24, 34)); P(('nt_sapling', 21, 35),)
one('mn_leaves0', (26, 33), (23, 34)); one('mn_leaves1', (22, 34), (25, 35), (18, 34)); one('mn_leaves2', (21, 34), (25, 34), (27, 35)); one('mn_soil', (25, 36), (24, 33)); one('mn_ivy0', (21, 29)); one('mn_ivy1', (22, 29))
one('mn_feet', (28, 36), (29, 35), (28, 34)); one('mn_wax', (30, 31))

h.keep(546, (2, 6, 19, 14), (23, 16, 34, 26), (39, 21, 54, 32))                                               # the three rooms the armchairs walk in
L = h.life
# ---- in the play
L('SMEARGLE', 32, 10, face='up', why='painting the battlements again; the moon is somewhere different every time')
L('DRIFLOON', 33, 7, 'flies', [(33, 5), (33, 7)], why='is the moon in scene one, on a string, and has been let out a little further each year')
L('MIMEJR', 31, 12, face='left', why='understudies Laertes: stands where he stood and waits to be told it is on')
L('HONEDGE', 33, 12, face='down', why='the property sword.  It has been Hamlet\'s, Laertes\'s and the King\'s, and would like a line')
L('LITWICK', 22, 15, face='down', why='the end footlight, and the only one of them that is lit'); L('LITWICK', 35, 15, face='down', why='the other end footlight; it comes on when the first one does')
L('KRICKETUNE', 19, 22, face='up', why='the orchestra, engaged for one night in AF 211 and not yet told it may go')
# ---- dressing
L('MIMIKYU', 48, 10, face='up', why='at the King\'s glass, trying him on.  It has tried all four')
L('DUSTOX', 50, 8, 'flies', [(52, 8), (49, 8)], why='lives in the wardrobe, on Ophelia\'s dress')
# ---- the closet
L('GASTLY', 3, 19, face='right', why='behind the arras, where Polonius stands.  It has been run through a great many times and still finds it funny')
L('SINISTEA', 11, 21, face='left', why='the second cup, poured for Hal, who is late')
# ---- the graveyard
L('GREAVARD', 8, 35, face='left', why='digs the grave for scene three; every night, the same one')
L('VOLTORB', 7, 36, face='up', why='Yorick.  Dug up nightly, held aloft, addressed, and put back')
L('PUMPKABOO', 10, 37, face='left', why='holds the light for the digging.  It is not the pumpkin; it is next to the pumpkin')
L('MURKROW', 16, 30, 'flies', [(14, 29), (17, 33), (16, 30)], why='came in where the glass went, and sits over the plot because somebody ought to')
# ---- front of house
L('CHINGLING', 30, 36, face='up', why='the doorbell.  It rang when you came in, which is the first time since AF 211')
L('SPINARAK', 36, 32, face='up', why='in the cloakroom corner.  It has a ticket for every coat')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
