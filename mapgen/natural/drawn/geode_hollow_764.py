"""Geode Hollow (764).  The idea: a lock is the colour of its key.  You see both locks from the shore before you've done anything: rose columns on the bridge, blue-green ones across the way north.  The
rose prism's up in the west, the green one's over the water in the east, and the crystals get bigger the nearer you come to the one that made them.
THE BIG THING  It's the inside of a geode, and you can see that it is: the walls go round it in bands, violet, white, violet, blue, the way a cut agate does, and there's a black lake where the middle was.
The west wall puts an arm out into the lake, and the bridge goes through a gap in it: that's the first lock, a gate in a rib of agate with the lake sheer on its far side.  Nobody swims round it.  The water off
the north wall stops in its own pool up there; it doesn't come over the edge, because what comes over an edge can be climbed.
Small places: Tamsen's camp, with a row of samples sorted by colour and one gone; the two prisms, each on its own step; the gate in the rib, where the lamps stop; and what the Sableye did with the one that's gone.
1 the floor and the lake, 2 the prisms' steps, 3 the north chamber; then the bands, and rock for ever."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(54, 50, '#')
# ---- the way in, and the camp
d.area('.', (23, 43), (27, 43), (27, 51), (23, 51)); d.area('.', (19, 35), (28, 33), (28, 38), (28, 41), (29, 44), (27, 47), (22, 47), (20, 44), (18, 39))
# ---- the west: a shore, and the prism's step behind it
d.area('.', (5, 28), (8, 24), (13, 22), (17, 24), (20, 28), (24, 28), (27, 31), (28, 35), (20, 37), (18, 40), (14, 39), (10, 41), (6, 37), (4, 32))
# ---- the east, the same turned round
d.area('.', (35, 21), (41, 19), (46, 20), (50, 25), (50, 31), (47, 35), (45, 40), (41, 39), (38, 41), (36, 36), (35, 31))
# ---- round the north of the lake to the second lock
d.area('.', (23, 21), (38, 21), (39, 27), (35, 27), (34, 26), (23, 26), (22, 24))
# ---- the north chamber
d.area('.', (24, 16), (28, 16), (28, 22), (24, 22)); d.area('.', (16, 13), (20, 9), (24, 8), (36, 8), (39, 11), (39, 14), (37, 17), (36, 19), (28, 19), (22, 19), (17, 17))
# ---- the lake, that fills the middle and goes south under the bridge; and the rib, from the west wall to the south one, with the bridge through it
d.area('.', (24, 23), (37, 23), (37, 34), (28, 34), (28, 40), (26, 36), (26, 31), (24, 29)); d.area('~', (25, 24), (34, 24), (37, 27), (36, 31), (35, 35), (35, 38), (33, 41), (31, 41), (31, 30), (28, 27), (25, 26))
d.area('#', (20, 25), (25, 26), (28, 27), (31, 30), (31, 31), (27, 31), (24, 29), (20, 29)); d.area('#', (28, 34), (31, 34), (31, 42), (28, 42))
d.area('~', (8, 35), (13, 34), (16, 36), (15, 39), (11, 40), (8, 38)); d.area('~', (39, 35), (44, 35), (46, 36), (43, 39), (39, 39), (37, 37))
d.run('~', 3, (33, -2), (33, 12)); d.area('~', (32, 9), (36, 9), (37, 12), (35, 15), (32, 15), (31, 12))
# ---- where Tamsen walks, and as far as she's walked
d.run('_', 3, (25, 52), (25, 45), (25, 38), (25, 34), (28, 32), on='.'); d.run('_', 2, (24, 34), (19, 32), (17, 31), on='.')
COVER = d.text()
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(54, 50, 57, rock('slate'), "0-49| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'S_floorpatch_')], steps='night', ground=G4, hedge='night')
ground = h.c != '#'; ground[:8, 31:36] = False; low = np.ones((50, 54), int)
low[:20] = 3; low[20] = 2; low[20:27, 38:] = 2; low[22:30, :21] = 2; low[17:20, 38:] = 2                                                       # the north chamber stands two up, each prism one
iy, ix = ND.distance_transform_edt(~ground, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ground, low, np.minimum(low[iy, ix] + far, 8)); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~ground; h.wet &= h.c == '~'
h.flight(24, 19, 4, 2, 'night'); h.flight(16, 29, 2, 1, 'night'); h.flight(40, 26, 2, 1, 'night')
# ---- the bands.  Every line of the wall is its own stone, and past the last of them it's dark
BAND = {1: 'night', 2: 'chalk', 3: 'night', 4: 'ice', 5: 'slate', 6: 'night'}
def late(L, was=h.late):
    lo = h.F['rock']['nw']; R = h.pieces
    for y, x in np.argwhere(~ground):
        n = int(far[y, x]); hi = K.STAMPS['rk_' + BAND.get(n, 'night')]['layers'][1][0][0]
        for z in (0, 1):
            if lo <= L[z, y, x] < lo + 48: L[z, y, x] += hi - lo
        if (x, y) not in R and h.ht[y, x] >= 8 and not h.wet[y, x] and not h.fell[y, x]: L[0, y, x] = K.P1('S_m%d%s' % (min(3, max(0, n - 6)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))
    was(L)
h.late = late
h.planks(27, 31, 36, 33, 'pier')
def cr(colour, *at):
    """a crystal: t tall, e a small one, c a cluster; y is the row it stands on"""
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- rose: nothing much on the shore, more by the steps, and up there a wall of it
h.put('cr_pink_t', 8, 26); h.put('cr_pink_e', 9, 26); h.put('cr_pink_t', 14, 24); h.put('cr_pink_e', 15, 24)
cr('pink', ('t', 11, 23), ('t', 12, 23), ('t', 10, 25), ('e', 13, 25), ('t', 16, 25), ('t', 17, 26), ('e', 18, 27), ('t', 6, 27), ('e', 7, 28), ('c', 5, 28), ('c', 16, 27), ('t', 19, 28), ('e', 5, 31), ('e', 4, 32), ('c', 6, 34), ('t', 5, 35), ('c', 19, 30), ('e', 7, 38), ('c', 17, 38), ('c', 20, 34), ('e', 19, 41))
# ---- and the other
h.put('gd_spire', 41, 20); h.put('gd_spire', 46, 22)
cr('teal', ('t', 40, 21), ('t', 43, 20), ('t', 44, 21), ('e', 45, 22), ('t', 48, 24), ('e', 39, 23), ('c', 39, 25), ('c', 47, 25), ('t', 49, 26), ('c', 45, 25), ('e', 49, 29), ('t', 50, 31), ('c', 48, 33), ('e', 47, 35), ('c', 37, 28), ('e', 38, 28), ('c', 36, 35), ('e', 37, 39), ('c', 45, 38))
# ---- the locks, each in its own colour
cr('pink', ('t', 30, 30), ('t', 29, 29), ('t', 30, 35), ('t', 29, 35), ('e', 29, 37)); cr('teal', ('t', 23, 21), ('t', 28, 21), ('t', 23, 23), ('e', 29, 21))
# ---- the stairwell, that's neither
h.put('pf_minemouth', 25, 5); cr('clear', ('t', 24, 8), ('t', 28, 8), ('e', 22, 9), ('e', 30, 8), ('c', 20, 10), ('c', 18, 12), ('t', 17, 14), ('e', 18, 17), ('c', 37, 12), ('t', 37, 15), ('e', 34, 16), ('c', 21, 17))
# ---- the camp: the samples, laid out by colour.  There's one gone
for c, x, y in (('red', 19, 37), ('orange', 20, 37), ('yellow', 21, 37), ('green', 22, 37), ('blue', 20, 39), ('purple', 21, 39), ('pink', 22, 39)): cr(c, ('c', x, y))
for n, x, y in (('wr_tent_w', 21, 41), ('hb_boxes', 27, 39), ('cv_tools', 23, 40), ('pf_signpost', 21, 44), ('wr_firering', 28, 42)): h.put(n, x, y)
# ---- lamps, to the end of the bridge.  She took one over, and it went out
for n, x, y in (('cv_lamp_on', 27, 44), ('cv_lamp_on', 23, 34), ('cv_lamp_on', 25, 29), ('cv_lamp_on', 15, 30), ('cv_lamp_off', 37, 29)): h.put(n, x, y)
# ---- and here it is
h.tile('cv_nest', (46, 30)); cr('teal', ('c', 47, 30)); h.tile('hb_glint0', (46, 31), (44, 30)); h.tile('hb_glint1', (47, 31)); h.tile('hb_glint0', (12, 37), (29, 25)); h.tile('hb_glint1', (34, 29), (41, 37))
h.tile('S_rubble0', (21, 31), (38, 32), (26, 22), (20, 14), (43, 28)); h.tile('S_rubble1', (9, 33), (38, 26), (30, 17), (42, 32), (22, 31))
# ---- who lives in it
h.life('CARBINK', 13, 27, 'sleeps', face='down', why='in with the rose quartz, where you would never pick it out')
h.life('SABLEYE', 38, 35, 'bolts', face='left', why='has seen the lamp go out on the bridge before, and thinks it knows what that means')
h.life('NOSEPASS', 41, 30, 'stands', face='up', why='points at the green prism.  It will point at the rose one when that has been struck')
h.life('KLEFKI', 30, 23, 'stands', face='left', why='in front of the second lock.  It has tried them all')
h.life('TYNAMO', 28, 25, 'swims', path=[(34, 25), (34, 28)], face='right', why='goes across the black water and lights it up')
h.life('TYNAMO', 32, 39, 'swims', path=[(32, 35)], face='up', why='up the south arm as far as the bridge')
h.life('GLIMMET', 19, 13, 'stands', face='right', why='growing')
h.life('GLIMMET', 21, 15, 'stands', face='left', why='growing next to it')
h.life('WOOBAT', 20, 11, 'flies', path=[(30, 11), (30, 16), (20, 16)], face='right', why='round the north chamber, a hand off the wall')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
