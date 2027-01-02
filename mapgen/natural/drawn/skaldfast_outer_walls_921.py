"""Skaldfast, the Outer Walls (921).
What you'd tell a friend: the wall's made of ice.  Every night the dragons melt some of it into the moat, and every morning the garrison pumps the moat back up on to the wall.
The one big thing: that wall, from the top of the map to the bottom.  On this side of it it's snow, and on the other side it's desert; the moat between is all wall that's been melted.
What they live on: what comes over the glacier on sleds, at night, with the lamps shuttered: grain, milk powder, salt fish.
What's hung out to dry: fish, and very small clothes.  There's a creche.
Where everyone passes: the skald's fire, half-way between the stairs and the gate, and the medic's cauldron.
What's behind the houses: the glacier.  It leans over the keep, and the south-west corner of it has been cut away in blocks, because that's what the wall is.
Where the town gives up: over the bridge.  There was another gate out there.
Small places: the sled yard, and the stones behind the stable, of which one is new; the quarry; the two pumps and the chain of buckets; the creche; the tower the Charizard caught; the Avalugg that's filling in for a piece of wall.
Everything faces east.  Heights: 0 the yard, the moat and the sand, 4 the keep's terrace and the top of the wall, then glacier.
WHAT IT'S BUILT OF.  Two walls.  The old one is the keep: yellow stone, dragged in off the sand side three hundred years ago when nobody was at war with the sand, and it's a street stood on end: windows, doors, a smithy's arch,
   forty families and a garrison, all in the thickness of one wall with the glacier for a back.  The terrace under it is the same stone and has rooms in it too.  The new one is ice, and gets made again every morning.
   The stone one's been hit as well: the east end is down to half its height and there's a bite out of the terrace, and nobody can dry mortar in this, so they've stacked logs in the hole.
The one building nobody else has: the keep, from end to end.
Tileset 56, the desert's, because the sand is the Rimed Sands' own; so there's no packed snow, and the ways are mud."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P = K.P1

d = Canvas(80, 60, '.')
# ---- the moat, and the sump inside the wall where some of it comes back through
d.run('~', 6, (71, -3), (70, 10), (69, 18), (66, 25), (66, 44), (64, 51), (60, 63)); d.area('~', (59, -3), (70, -3), (70, 12), (67, 24), (66, 32), (58, 32), (58, 24)); d.area('~', (60, 38), (66, 38), (66, 46), (60, 46)); d.area('%', (41, 48), (49, 48), (50, 50), (48, 52), (43, 53), (40, 51))
# ---- outside it, the sand
d.area('s', (73, -3), (83, -3), (83, 63), (62, 63), (66, 52), (68, 45), (68, 25), (71, 18), (72, 10), on='.')
# ---- inside, where nothing white lasts: the road through, the yard, the lane to the pumps, the path to the quarry, the keep's terrace, the top of the wall
M = lambda w, *p: d.run('_', w, *p, on='.')
M(5, (-2, 35.5), (62, 35.5)); d.area('_', (31, 30), (36, 28), (45, 28), (50, 31), (52, 34), (51, 40), (48, 42), (40, 42), (34, 40), (29, 38), (28, 33), on='.'); M(4, (40, 20), (40, 34)); M(3, (48, 38), (51, 42), (50, 46), (40, 47))
d.area('_', (9, 32), (12, 30), (21, 30), (25, 33), (24, 39), (19, 41), (12, 41), (8, 38), on='.'); M(3, (16, 38), (18, 43), (16, 48), (11, 48)); M(3, (21, 15.5), (31, 15.5), (40, 14.5), (52, 15), (57, 14.5)); M(2, (57.5, 31), (57.5, 34)); M(2, (30, 40), (31, 45))
COVER = d.text()
KEY = {}
h = Sketch(80, 60, 56, rock('ice'), "0-59| 0", COVER, KEY, water=('auto', 'Ocean', 'rejuvenation'), roads=[('patch', 'E_floorpatch_')], steps='slate', shade='s', hedge='snow', ground=10395, sand='Sand shore', pond=('auto', 'Sea(Grass)', 'rejuvenation'))
# ---- 0 the yard, the moat and the sand; 4 the keep's terrace and the top of the wall; then the glacier
mass(h, 0, 4, (13, -4), (67, -4), (67, 12), (66, 18), (63, 24), (62, 32), (52, 32), (52, 25), (50, 22), (16, 22), (13, 18))
mass(h, 0, 4, (52, 38), (62, 38), (62, 45), (61, 51), (57, 63), (42, 63), (45, 57), (50, 51), (52, 47))
mass(h, 4, 6, (-4, -4), (57, -4), (57, 2), (54, 6), (49, 8), (46, 9), (34, 9), (30, 7), (18, 8), (15, 12), (12, 16), (-4, 18))
mass(h, 0, 8, (-4, 10), (12, 14), (10, 20), (6, 24), (7, 29), (3, 32), (-4, 32)); mass(h, 0, 6, (-4, 39), (4, 39), (7, 42), (6, 46), (10, 50), (21, 50), (24, 53), (34, 52), (38, 55), (46, 57), (44, 63), (-4, 63))
# ---- dunes out there
SAND = h.c == 's'
mass(h, 0, 3, (74, -4), (84, -4), (84, 26), (79, 27), (76, 24), (75, 14)); mass(h, 0, 3, (72, 44), (77, 42), (84, 43), (84, 63), (66, 63), (69, 52))
h.settle(); h.ht = sum(ND.binary_opening(np.pad(h.ht >= n, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2].astype(int) for n in range(1, 14)); h.settle()       # no spur one tile thin
h.wet &= h.ht == 0; h.rocky |= (h.ht > 4) & ~SAND
R = h.roles(); G = rock('sand')
ice_ = Canvas(80, 60, '.'); ICED = ice_.area('#', (74, 20), (77, 18), (79, 19), (82, 17), (82, 29), (74, 29)) | ice_.area('#', (69, 41), (82, 41), (82, 48), (78, 47), (75, 49), (73, 47), (69, 48))                       # where the Glaceon got at the dunes: frozen a yard deep
h.raws += [(1, x, y, (h.F if ICED[y, x] else G)['rock'][r]) for (x, y), r in R.items() if SAND[y, x]]
h.raws += [(0, int(x), int(y), h.F['rock']['c']) for y, x in np.argwhere(SAND & ICED & (h.ht > 0)) if (x, y) not in R or R[x, y] not in ('s', 'sw', 'se')]
# ---- the terrace is stone, and older than the rest of it
def stone(n, r, x, y, *cs, z=2):
    """squares of one real piece, row r of it, columns cs, set down one after another from (x, y); None leaves one out"""
    for i, c in enumerate(cs):
        if c is None: continue
        t = max(K.STAMPS['stt_' + n]['layers'][q][r][c] for q in range(3)); assert t, (n, r, c)
        if n == 'wall_doors' and r == 1 and c == 4: h.raws += [(1, x + i, y, t), (2, x + i, y, 505)]                  # the arches are deep and dark and somebody's, and nobody walks in
        else: h.raws.append((z, x + i, y, t))
# the terrace: coping, three courses, and what's let into them.  A stable's arch and a bite out of the coping in the west, a store's door and its windows nearer the stair, windows over the smokehouse
stone('wall_m', 0, 15, 18, *[0] * 23); stone('wall_m', 0, 42, 18, *[0] * 9)
for y, q in ((19, 1), (20, 1), (21, 2)): stone('wall_m', q, 15, y, *[0] * 23); stone('wall_m', q, 42, y, *[0] * 9)
for q in (0, 1): stone('wall_ruin', q, 15, 18 + q, 0, 1, 2, 3, 4, 5, 6); stone('wall_doors', q, 23, 20 + q, 3, 4, 5); stone('wall_windows', q, 32, 19 + q, 0, 1, 2, 6); stone('wall_windows', q, 44, 19 + q, 3, 4, 5); stone('wall_windows', q, 49, 19 + q, 6)
h.flight(38, 18, 4, 4, 'slate'); h.flight(57, 28, 2, 4, 'slate')
h.planks(61, 33, 69, 37, 'pier'); h.planks(40, 46, 50, 47, 'pier')
T = lambda n, *q: [h.tile(n, p) for p in q]
def put(*q):
    for n, x, y in q: h.put(n, x, y)
# ---- the keep's own front, and the halls beside it, right under the ice
# five courses, from the square tower in the west to where it's broken; the arch as wide as it ever was; and over the arch another floor, where the captain lives
P_ = None
put(('stt_tower_sq', 23, 7)); h.raws += [(1, x, y, 7973) for x in (23, 24, 25) for y in (7, 8, 9)]
stone('wall_m', 0, 26, 7, *[0] * 24)
for y, q in ((8, 1), (9, 1), (10, 1), (11, 2)): stone('wall_m', q, 26, y, *[0] * 10); stone('wall_m', q, 44, y, *[0] * 6)
for y in (8, 9): stone('wall_m', 1, 36, y, *[0] * 8)
for q in (0, 1):
    stone('wall_windows', q, 27, 8 + q, 3, 4, 5, P_, 0, 1, 2, P_, 6); stone('wall_doors', q, 27, 10 + q, 0, 1, 2, P_, 6, P_, 3, 4, 5)
    stone('wall_windows', q, 37, 8 + q, 6, P_, P_, P_, P_, 6)
    stone('wall_windows', q, 45, 8 + q, 0, 1, 2, P_, 6); stone('wall_doors', q, 45, 10 + q, 3, 4, 5, P_, 6)
    stone('arch_flat', q, 36, 10 + q, 0, 1, 2, 2, 2, 2, 3, 4)
stone('wall_m', 1, 33, 7, *[0] * 14, z=1); stone('wall_m', 0, 33, 4, *[0] * 14)
for y in (5, 6): stone('wall_m', 1, 33, y, *[0] * 14)
for q in (0, 1): stone('wall_windows', q, 33, 5 + q, P_, 6, P_, 3, 4, 5, P_, 0, 1, 2, P_, 6, P_, P_)
# the east end: the coping's gone and so are two courses, and what came down is still lying there
for q in (0, 1): stone('wall_ruin', q, 50, 9 + q, 0, 1, 2, 3, 4, 5, 6)
stone('wall_m', 2, 50, 11, *[0] * 7)
RUB = lambda *q: [h.raws.append((2, x, y, max(K.STAMPS['stt_rubble']['layers'][z][k][0] for z in range(3)))) for k, x, y in q]                                        # one stone, or three
RUB((1, 52, 12), (0, 54, 13), (0, 50, 13), (1, 16, 22), (0, 18, 23), (1, 20, 22), (0, 15, 23))
put(('fw_brazier', 35, 12), ('fw_brazier', 44, 12), ('wr_ban_ise', 32, 12), ('wr_ban_ise', 47, 12), ('wr_ban_ise', 34, 1), ('wr_ban_ise', 45, 1))
# the houses that aren't in a wall: the scouts' hut, the stable, the mess with its great round flue, the levy's loft over the smokehouse, the creche
for q in (('kf_flat', 18, 13), ('ca1', 11, 29), ('ms7', 28, 29), ('ca0', 47, 29), ('ms23', 29, 44)): h.house(*q)
# ---- the parapet: blocks of clear ice, stood along the brink with a gap to look through
for x, y in ((62, 0), (62, 2), (62, 4), (62, 6), (62, 8), (62, 10), (61, 15), (61, 17), (59, 20), (58, 26)): put(('cr_clear_t', x, y))
for x, y in ((58, 41), (58, 43), (57, 48), (56, 50), (55, 53), (54, 55)): put(('cr_clear_t', x, y))
put(('wr_trebuchet', 58, 9), ('x_boulder_ice', 57, 7), ('x_boulder_ice', 59, 6), ('hb_barrel2', 59, 22), ('hb_barrel2', 56, 17), ('fw_brazier', 56, 12), ('wr_ban_ise', 55, 21))
# ---- the tower the Charizard caught.  It was round and it had a roof.  It still smells of it
put(('stt_bastion', 54, 42)); RUB((1, 57, 47), (0, 53, 46), (1, 59, 46), (0, 55, 48)); T('wr_ember0', (56, 43), (58, 47)); T('wr_ember2', (57, 43), (56, 47)); put(('fw_smoke_a', 56, 41), ('fw_smoke_a', 57, 40))
# ---- pumps: out of the sump and up to the wall, bucket by bucket, till there's a wall again
put(('cv_pump', 43, 46), ('cv_pump', 47, 46), ('hb_barrel2', 51, 40), ('hb_barrel2', 52, 43), ('hb_barrel', 50, 48), ('hb_barrel2', 55, 31), ('hb_barrel2', 39, 45))
# ---- the quarry: this is what the wall is before it's a wall
for x, y in ((8, 43), (9, 43), (10, 43), (8, 46), (9, 46), (12, 45), (13, 45), (20, 46), (21, 47)): put(('cr_clear_t', x, y))
put(('hb_crane', 22, 41), ('fw_sled', 14, 43), ('fw_sled', 19, 48), ('x_boulder_ice', 7, 48), ('x_boulder_ice', 11, 48), ('x_boulder_ice', 24, 49), ('hb_shed', 19, 40))
for x, y in ((13, 49), (17, 49)): h.raws += [(2, x, y + j, int(max(K.STAMPS['lm_ladder']['layers'][z][j][0] for z in range(3)))) for j in (0, 1)]
# ---- the sled yard; and the stones behind the stable, of which one is new
put(('fw_sled', 9, 39), ('fw_sled', 11, 31), ('hb_boxes', 21, 31), ('hb_crates4', 18, 24), ('pf_hayrick', 19, 28), ('pf_hayrick', 17, 29), ('cv_lamp_off', 6, 31), ('cv_lamp_off', 6, 38), ('cv_lamp_off', 25, 31), ('fw_stone', 9, 21), ('fw_stone', 11, 20), ('fw_stone', 13, 21), ('fw_stone', 10, 18), ('wr_ban_ise', 12, 18), ('fw_wood', 33, 27), ('fw_wood', 33, 26), ('fw_wood', 34, 28), ('fw_wood', 17, 22))
T('wr_sacks', (22, 33), (23, 33), (23, 32), (18, 26), (21, 27))
# ---- the skald's fire; the cauldron, and the end of the queue for it
put(('pf_logbench', 32, 32), ('pf_logbench', 36, 33)); T('wr_firering', (34, 33), (48, 38)); T('pf_p_vat_y', (47, 38))
# ---- fish, and the spears
put(('fw_rack', 42, 24), ('fw_rack', 42, 27), ('fw_rack', 45, 30), ('wr_rack', 50, 29), ('wr_rack', 51, 14), ('hb_barrel', 30, 11), ('hb_barrel2', 49, 12), ('fw_wood', 21, 13), ('fw_wood', 21, 12), ('hb_boxes', 26, 12))
# ---- the creche
put(('pf_p_laundry', 34, 40), ('fw_sled', 35, 45), ('hb_barrel', 33, 42)); T('fw_pal_h', (34, 46), (35, 46), (36, 46), (37, 46)); T('fw_pal_v', (38, 41), (38, 42)); T('wr_sacks', (28, 43))
# ---- the levy, in the only corner left
put(('wr_tent_w', 26, 48), ('wr_tent_b', 30, 48), ('wr_tent_w', 34, 48), ('wr_ban_ise', 29, 47), ('wr_rack', 33, 48), ('hb_barrel', 38, 49)); T('wr_firering', (33, 51), (29, 50))
# ---- over the bridge: where the other gate was
# it stood across the road from dune to dune, and both towers went outwards: one's a shell, the other's a heap
put(('stt_tower_sq', 74, 28))
for q in (0, 1): stone('wall_ruin', q, 74, 41 + q, 0, 1, 2, 3, 4, 5)
stone('wall_m', 2, 74, 43, *[0] * 6); RUB((0, 76, 33), (1, 78, 32), (1, 76, 44), (0, 73, 43), (1, 73, 39), (0, 78, 40))
put(('hb_post1', 62, 38), ('hb_post1', 65, 38), ('hb_post1', 68, 38), ('fw_brazier', 60, 31), ('pf_signpost', 69, 37), ('wr_treb_broken', 71, 28), ('wr_tower_wreck', 70, 40), ('wr_ban_ise_t', 70, 30), ('wr_bonecart', 73, 24), ('wr_ban_bone', 72, 23))
T('wr_sandbags', (71, 32), (72, 32), (73, 32), (73, 38), (74, 38), (75, 39)); T('wr_stakes', (78, 29), (77, 28), (79, 30), (79, 39), (78, 38)); T('wr_bones0', (74, 29), (72, 36)); T('wr_bones1', (77, 38),); T('wr_ember1', (72, 33), (75, 30), (70, 34)); T('wr_ember0', (76, 37), (71, 38))
T('wr_frost0', (70, 32), (73, 36), (72, 22)); T('wr_frost1', (71, 35), (74, 40), (69, 26)); T('wr_frost2', (75, 34), (71, 20), (68, 45), (73, 41))
# ---- on the moat: this morning's wall
T('fw_floe0', (71, 5), (70, 14), (66, 30), (64, 41), (65, 45), (61, 55)); T('fw_floe1', (69, 9), (68, 20), (67, 24), (65, 47), (62, 52), (45, 50)); T('fw_icy0', (60, 31), (56, 31), (53, 31)); T('fw_drift0', (45, 11), (30, 17), (43, 41), (26, 41)); T('fw_drift1', (22, 25), (37, 26), (27, 42)); T('fw_tracks0', (15, 16), (55, 16), (59, 18), (24, 40)); T('fw_tracks1', (40, 43), (35, 43), (20, 45), (14, 24))
put(('x_boulder_ice', 70, 11), ('x_boulder_ice', 65, 28), ('x_boulder_ice', 63, 48))
# ---- who's here
L = h.life
W_ = 'up full and down empty, from the pump to the top of the wall, since it got light'
L('MACHOKE', 50, 42, 'walks', [(50, 38), (57, 34)], face='up', why=W_); L('GOLDUCK', 51, 37, 'walks', [(57, 33)], face='right', why=W_); L('BIBAREL', 57, 27, 'walks', [(57, 18)], face='up', why=W_)
L('BLASTOISE', 59, 13, 'stands', face='right', why='puts it on in coats, thin, one after another'); L('GLACEON', 60, 16, 'stands', face='right', why='breathes on it before it can run')
L('CRYOGONAL', 63, 14, 'flies', [(63, 5), (65, 12), (62, 24)], face='down', why='down the outside, over and over, where nobody can stand')
L('AVALUGG', 58, 21, 'sleeps', face='right', why='there was some wall here on Thursday. It is filling in')
L('BEARTIC', 10, 45, 'walks', [(15, 46)], face='right', why='cuts them out of the glacier with its claws, near enough square'); L('CRABOMINABLE', 11, 47, 'stands', face='down', why='knocks the corners off'); L('CUBCHOO', 15, 44, 'stands', face='left', why='was told to watch and learn')
L('MUDSDALE', 18, 37, 'stands', face='left', why='came over the glacier last night and goes back tonight'); L('PERRSERKER', 22, 34, 'stands', face='left', why='counts the sacks in. There was one short, and it has a good idea who')
L('SNEASEL', 20, 26, 'bolts', face='up', why='it was that one'); L('SWINUB', 20, 30, 'grazes', why='the Mamoswine\'s, in the hay')
Q_ = 'in the queue for soup'
L('SNORUNT', 45, 39, 'stands', face='right', why=Q_); L('SWINUB', 43, 39, 'stands', face='right', why=Q_); L('PILOSWINE', 41, 39, 'stands', face='right', why=Q_); L('MUNCHLAX', 39, 39, 'stands', face='right', why=Q_ + ', for the third time')
L('FALINKS', 44, 36, 'walks', [(38, 36), (38, 34), (44, 34)], face='left', why='drills all day. Nobody has asked them to; they were doing it when they came')
C_ = 'one of the children\'s'
L('SMOOCHUM', 35, 42, 'grazes', why=C_); L('SPHEAL', 36, 44, 'stands', face='left', why=C_ + ', and at the moment the ball'); L('SNOM', 34, 43, 'stands', face='right', why=C_); L('MILTANK', 30, 46, 'stands', face='right', why='the creche would shut without her')
L('STOUTLAND', 30, 31, 'sleeps', face='right', why='under the skald\'s bench. It knows all of them by heart'); L('KRICKETOT', 37, 32, 'stands', face='left', why='keeps time')
L('MIGHTYENA', 16, 23, 'sleeps', face='left', why='the new one is its trainer\'s'); L('SKARMORY', 55, 6, 'flies', [(60, 2), (66, 8), (60, 14)], face='right', why='the wall\'s own, and the only one of ours that goes up at all')
L('MANDIBUZZ', 74, 31, 'flies', [(77, 35), (73, 40), (70, 35)], face='right', why='round and round over where the gate was. It isn\'t on anybody\'s side')
L('CHARIZARD', 79, 17, 'stands', face='left', why='on the dune, exactly as far away as the trebuchet can\'t throw'); L('VULLABY', 72, 27, 'stands', face='right', why='under the carter\'s flag, being polite')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
