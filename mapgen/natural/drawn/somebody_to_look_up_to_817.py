"""Somebody to Look Up To (817): the west mouth on the step, on the Slag Mesa.
What it is: a hole in the tip, where the good scrap ends up because it's heavy.
What's happened since: the Magnemite haven't got anybody big.  Everybody else has somebody big.  So they've made one.
The big thing: him.  He's as high as the cave.  Mine carts for boots, two pillars for legs, a furnace front for a chest, and a strongroom door for a face, so he's got one eye, like they have.  One arm's up.  He's waving.  They talked
about that for a week.
Who's here: two Magneton, doing the shoulders.  A Magnemite who's holding up a bolt and has been told it isn't time for the bolt.  A Klang and a Klink, who are being his hands till they find some.  A Meowth who's selling them the parts, and where he gets them
from is the other side of the same robot.  An Excadrill who did the legs, stood back with her head on one side.  And the Slag-Core, who's going to be the hat, and who's just thought of something.  Nobody's said how he starts.
0 all of it.
Where things are: the candy's what they're going to give him when he wakes up; the elixir's with the Meowth's stock; the stone's in the scrap they couldn't think what to do with."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Somebody to Look Up To"
W, H = 38, 26; P1 = K.P1
MOVED = {(28, 6): (23, 16), (8, 11): (7, 15), (23, 7): (32, 15), (10, 12): (19, 18)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 10), (6, 8), (12, 7), (14, 6), (25, 6), (27, 7), (32, 8), (35, 11), (35, 16), (32, 18), (25, 19), (21, 21), (21, 23), (18, 23), (18, 21), (12, 20), (6, 19), (3, 16))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (14, 9), (25, 9), (25, 16), (22, 19), (21, 23), (18, 23), (17, 19), (14, 16), on='.')
h = Sketch(W, H, 57, rock('night'), "0-25| 0", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='night', shade='e', hedge='ash', ground=[[P1('S_f1'), P1('S_f0')], [P1('S_f3'), P1('S_f1')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
crag = A((12, 0), (27, 0), (27, 5), (12, 5))                                                             # the rock goes up as far as he does
him = []                                                                                               # every square of him, laid last of all
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3) & ~crag): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
    for x, y, t in him:
        if L[1, y, x]: L[2, y, x] = t
        else: L[1, y, x], L[2, y, x] = t, 505
h.late = late
h.raws += [(1, 18 + i, 22, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def part(name, x, y, c0=0, r0=0, w=None, n=None):
    """a piece of him, or part of a piece: from its column c0, row r0"""
    S = K.STAMPS[name]
    for j in range(n or S['h']):
        for i in range(w or S['w']):
            t = max(int(S['layers'][z][r0 + j][c0 + i]) for z in range(3))
            if t: him.append((x + i, y + j, t))
part('lm_vault', 18, 2); part('lm_speaker', 17, 3); part('lm_speaker', 21, 3)                          # his head, and his ears
part('wl_engine', 17, 5, 0, 3, 5, 2); part('wl_steel', 17, 7, 0, 3, 5, 2)                              # his chest, and his stomach
part('nt_birch_h', 14, 6); part('nt_birch_v', 14, 7); part('nt_birch_h2', 22, 6); part('nt_birch_v', 24, 3)        # his arms.  The left one's up
part('pillar_clay', 17, 9); part('pillar_clay', 20, 9); part('cv_cart', 16, 13); part('cv_cart', 17, 13); part('cv_cart', 20, 13); part('cv_cart', 21, 13)       # his legs, and his boots
# ---- what they've used to get up there
P(('cv_ladder', 16, 9), ('hb_crane', 25, 8), ('hb_barrel', 23, 11), ('hb_barrel', 15, 12)); T('hb_rope', (24, 13)); T('cv_tools', (14, 14), (23, 13)); T('mn_rafter', (12, 10), (12, 11)); T('lm_cables', (16, 8), (22, 8))
# ---- the Meowth's pitch: one of everything
P(('pf_stall1', 5, 10), ('hb_boxes', 8, 10), ('lm_gen', 4, 13)); T('lm_gearbox', (9, 12)); T('lm_junk1', (8, 13)); T('lm_junk2', (9, 14), (11, 13)); T('lm_vent', (10, 13)); T('hb_keg', (4, 15))
# ---- and what they couldn't think what to do with
B = rock('basalt')
for a, b in ((31, 10), (33, 12), (29, 9)):
    for i, t in enumerate(B['big']): T(t, (a + i % 2, b + i // 2))
T(B['heap'][0], (31, 12), (34, 15)); T(B['heap'][1], (33, 14), (29, 11), (30, 13)); P(('lm_arclamp_off', 30, 15), ('lm_rack', 33, 10), ('cr_grey_t', 28, 15)); T('cr_grey_c', (32, 16), (29, 17)); T('cv_cart', (28, 13)); T('lm_junk2', (31, 14))
T('S_rubble0', (11, 15), (26, 17), (8, 17), (12, 8)); T('S_rubble1', (13, 17), (29, 7), (5, 17), (27, 14)); T('S_rock0', (10, 18)); P(('S_stal', 11, 6), ('S_stal', 4, 8), ('S_stal', 27, 17))
L('MAGNETON', 15, 5, 'flies', [(15, 5)], face='right', turns=False, why="doing that shoulder"); L('MAGNETON', 22, 5, 'flies', [(22, 5)], face='left', turns=False, why="doing this one.  They've done them at different heights and aren't speaking")
L('KLANG', 14, 10, 'flies', [(14, 10)], face='down', turns=False, why="is being his hand until they find one"); L('KLINK', 24, 2, 'flies', [(24, 2)], face='down', turns=False, why="is being the other one.  Says it's very high up")
L('MAGNEMITE', 17, 15, face='up', why="has a bolt ready.  Has been told it isn't time for the bolt")
L('EXCADRILL', 22, 16, face='up', why="did the legs.  One's shorter.  She's hoping it's the floor")
L('MEOWTH_2', 6, 12, face='right', why="sells them the parts.  Gets most of them round the back of him at night")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
