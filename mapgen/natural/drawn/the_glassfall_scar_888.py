"""The Glassfall Scar (888).  The idea: it was a wave, and it's still breaking.
The big thing: the wave.  It came over the wall at the corner, ran down across the square and stopped; the front of it is still there, as high as a house, steep the way it was going and long behind.  Where it ran the stone went dark
and stayed dark.  Where it didn't, the Festival's still set out, ten years on: nobody's been let in to take it down.
One stone in the dark is clean.  There are eight people round it, and that's all eight of them here: the other thirty-two are under the garden's rail (489).
Who's here: very little, and it keeps its voice down.  A Drifloon that somebody tied to a table for a minute.
Small places: the hollow behind the wave, where Edda's people keep what they carry; the basin, half of it gone the colour of the glass; the choir's stand; the bell; the street out, shut; and the roofs of the next street down, where
they've got the washing out.
What it's built of: it's a street of Lower Crownhaven, and it was nobody's in particular.  The same pale stone houses with arched windows as the rest of the lower town, two of them with the curtains still as they were; a garden wall
that the wave went through; and over the edge of the square the roofs of the street below, purple and slate and stone, where they've had ten years to get used to it.
Its own building: the house that isn't there.
0 the square; the wall 5, the wave 3 and 6 where it came over."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 40, 38; P1 = K.P1; PALE_, DUSK = themes.TINT['street_pale'][0], themes.TINT['street_dusk'][0]
# ---- how high.  The wall of the caldera, that was here before: along the top, and the east side with the tear in it
U = Canvas(W, H, '0'); e = lambda k, *p: U.area(k, *p)
e('1', (-2, -2), (42, -2), (42, 8), (37, 8), (34, 7), (28, 7), (24, 6), (-2, 6)); e('2', (-2, -2), (42, -2), (42, 7), (38, 7), (35, 6), (27, 6), (23, 5), (-2, 5)); e('3', (-2, -2), (42, -2), (42, 6), (39, 6), (36, 5), (34, 4), (30, 5), (26, 5), (21, 4), (-2, 4))
e('4', (-2, -2), (42, -2), (42, 4), (38, 4), (35, 3), (32, 2), (29, 2), (27, 3), (20, 3), (-2, 3)); e('5', (-2, -2), (42, -2), (42, 3), (39, 3), (35, 1), (32, 0), (28, 0), (25, 2), (-2, 2))
e('1', (38, -2), (42, -2), (42, 18), (38, 18)); e('1', (38, 22), (42, 22), (42, 40), (38, 40)); e('1', (39, 16), (42, 16), (42, 24), (39, 24)); e('2', (39, -2), (42, -2), (42, 17), (39, 17)); e('2', (39, 23), (42, 23), (42, 40), (39, 40))
# ---- what came over it, in at the corner, and ran down across the hollow
G = Canvas(W, H, '0'); g = lambda k, *p: G.area(k, *p)
g('1', (-2, -2), (17, -2), (16, 4), (14, 7), (12, 8), (9, 8), (6, 9), (4, 9), (3, 11), (3, 14), (2, 16), (2, 20), (-2, 20)); g('2', (-2, -2), (16, -2), (15, 4), (13, 6), (10, 7), (8, 7), (5, 8), (3, 8), (2, 10), (2, 14), (1, 16), (1, 20), (-2, 20))
g('3', (-2, -2), (15, -2), (14, 3), (12, 5), (9, 6), (6, 6), (4, 7), (1, 8), (1, 13), (-2, 14)); g('4', (-2, -2), (14, -2), (13, 2), (11, 4), (7, 5), (3, 5), (0, 7), (0, 10), (-2, 10)); g('5', (-2, -2), (12, -2), (11, 2), (7, 3), (3, 4), (-2, 6)); g('6', (-2, -2), (9, -2), (8, 1), (4, 2), (-2, 4))
# ---- and the front of it, where it stopped: steep the way it was going, and long behind.  The top line gives out at the bend and comes back lower down
g('1', (28, 12), (28, 15), (27, 17), (25, 19), (16, 19), (14, 20), (13, 21), (12, 23), (12, 25), (10, 27), (7, 28), (-2, 28), (-2, 18), (4, 19), (7, 19), (10, 18), (12, 16), (14, 14), (16, 12))
g('2', (26, 14), (26, 16), (25, 18), (15, 18), (15, 16), (17, 14)); g('2', (-2, 20), (4, 21), (12, 21), (11, 23), (11, 24), (9, 26), (6, 27), (-2, 27))
g('3', (24, 15), (24, 17), (18, 17), (18, 15)); g('3', (-2, 23), (4, 23), (7, 23), (9, 22), (10, 23), (10, 24), (8, 25), (5, 26), (-2, 26))
gl = G.g.astype(int); hts = np.maximum(U.g.astype(int), gl); GLASS = (gl > 0) & (gl >= U.g.astype(int))
# ---- the square.  Dark is where the glass ran; pale is where it didn't
d = Canvas(W, H, '.'); P = lambda k, *p, **q: d.area(k, *p, **q)
P('=', (22, 8), (40, 8), (40, 40), (9, 40), (9, 34), (12, 31), (13, 27), (17, 28), (21, 28), (24, 27), (28, 27), (32, 27), (33, 26), (32, 24), (29, 23), (30, 19), (30, 13), (27, 12), (24, 12), (22, 11))
P('~', (4, 29), (10, 29), (10, 31), (12, 31), (12, 30), (15, 30), (15, 33), (13, 35), (6, 35), (4, 33))
P('`', (31, 15), (34, 14), (38, 14), (38, 18), (35, 17), (32, 18), (31, 17), on='='); P('"', (34, 15), (38, 15), (38, 17), (35, 17), (34, 16), on='`')            # the front gardens, ten years on
P('`', (33, 31), (38, 32), (38, 35), (32, 35), (32, 33), on='='); P('"', (34, 32), (38, 33), (38, 35), (33, 35), (33, 33), on='`')
for x, y in ((36, 27), (27, 9), (17, 30), (23, 11)): d.g[y, x] = 'f'       # and ten years of weeds, on this side only
COVER = d.text(); KEY = dict(f=['nt_fern0', 'nt_fern1'])
class Scar(Sketch):
    """two rocks, both of them the old sheets' own: the wall in the pale one and the wave in the dark one.  The map says which square is which"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); c = self.F['rock']['c']
        for y, x in np.argwhere(GLASS):
            if L[0, y, x] == c: L[0, y, x] = DARK['rock']['c']
            k = R.get((int(x), int(y)))
            if k and not wet[y, x]: L[1, y, x] = DARK['rock'][k]
        return R, fl
h = Scar(W, H, 55, PALE, '0-37| 0', COVER, KEY, water=('auto', 'Ocean', 'rejuvenation'), roads=[('street', 'dusk'), ('street', 'pale')], steps='chalk', floor=[DUSK, DUSK])
h.ht = hts; h.settle(); h.wet &= h.ht == 0; h.rocky |= h.ht > 0
h.dyes = dict(b=Canvas(W, H, '.').area('x', (3, 28), (11, 28), (9, 31), (7, 33), (6, 36), (3, 36)), r=Canvas(W, H, '.').area('x', (3, 28), (11, 28), (9, 31), (7, 33), (6, 36), (3, 36)))      # and half the basin
put = lambda *q: [h.put(n, x, y) for n, x, y in q]
# ---- the eight, where they were; and the one stone it went round
put(('lm_fixed0', 17, 20), ('lm_fixed1', 21, 20), ('lm_fixed2', 15, 22), ('lm_fixed3', 23, 22), ('lm_fixed4', 18, 24), ('lm_fixed5', 21, 24), ('lm_fixed6', 13, 23), ('lm_fixed7', 26, 23))
h.tile('lm_pave0', (19, 21))
# ---- shut up for ten years; and the roofs of the next street down
h.house('mz3', 31, 13); h.house('mz5', 36, 13); h.knock = [(31, 13), (36, 13)]
put(('mz0', 9, 35), ('dp63', 16, 35), ('dp88', 21, 35), ('mz2', 31, 35), ('mz5', 37, 35), ('pf_barricade', 28, 35), ('hb_post1', 30, 34), ('hb_washline', 27, 36))
h.raws += [(0, x, y, PALE_) for x, y in [(x, y) for x in (33, 34, 35) for y in range(8, 14)] + [(x, y) for x in range(9, 40) for y in (35, 36, 37) if h.c[y, x] == '=']]      # the paving goes on under the eaves
h.knock += [(x, 35) for x in range(9, 40) if x not in (28, 29)]                                       # and nobody climbs down onto them
# ---- the Festival, on the side it didn't reach
put(('vb_bell', 31, 28), ('hb_lamp2', 18, 28), ('hb_lamp2', 25, 28), ('pf_p_laundry', 19, 28), ('pf_p_laundry', 22, 28), ('hb_tables', 20, 30), ('pf_p_awning', 20, 30), ('hb_fishstall', 24, 30), ('gl_tables', 35, 28), ('hb_dyeline', 15, 32), ('hb_banner', 30, 31))
h.tile('pf_bill0', (24, 24), (28, 28)); h.tile('pf_bill1', (25, 26))                                   # what the usher was holding; some of it got away
put(('nt_sapling', 37, 14), ('nt_sapling', 22, 33), ('nt_sapling', 32, 33), ('nt_sapling', 37, 25), ('nt_sapling', 25, 10), ('nt_shrub0', 31, 15))
# ---- the choir's stand, what there is of it
h.planks(14, 24, 16, 25); h.tile('nt_rocks_s0', (17, 24), (13, 26)); h.tile('nt_rocks_s2', (16, 26))
# ---- a house that was in the way
put(('stw_wall_ruin', 15, 7), ('stw_rubble', 23, 8))
h.tile('nt_rocks_s1', (19, 8), (20, 9)); h.tile('nt_rocks_s2', (18, 9))
# ---- what Edda's people keep behind the wave, where nobody at the gate can see it
put(('hb_crates4', 6, 10), ('hb_barrel', 4, 12), ('pf_lantern', 12, 9), ('hb_boxes', 9, 15), ('hb_keg', 10, 14), ('sh_crates', 36, 22), ('hb_keg', 35, 22))
# ---- lumps of it that were thrown out ahead; and what's left of the corner house, where it went on down into the town
put(('cr_purple_t', 27, 19), ('cr_pink_t', 28, 20), ('cr_pink_c', 27, 21), ('cr_pink_t', 30, 24), ('cr_purple_t', 31, 23), ('cr_purple_c', 31, 25), ('cr_purple_t', 7, 15), ('cr_pink_e', 8, 16), ('cr_purple_c', 7, 17), ('ak_boulder', 0, 28), ('ak_rock2', 0, 33), ('ak_rock2', 5, 35))
put(('pf_signpost', 33, 18))
L = h.life
L('DRIFLOON', 21, 32, 'stands', face='down', turns=False, why='somebody tied it to the table for a minute and went to look at the lights')
L('RALTS', 19, 23, 'stands', face='up', turns=False, why='won\'t go any nearer to the little space than this'); L('CHIMECHO', 27, 24, 'stands', face='left', turns=False, why='holding the last note of the trumpet')
L('FROSLASS', 22, 26, 'stands', face='up', turns=False, why='stands behind the two who are looking up, and looks where they\'re looking'); L('ROTOM', 26, 29, 'stands', face='left', why='lives in the lamp.  It\'s the only one that ever comes on')
L('PIDOVE', 28, 29, 'bolts', face='left', why='there were crumbs here once'); L('PIDOVE', 30, 29, 'bolts', face='down', why='there were crumbs here once')
L('FEEBAS', 13, 32, 'swims', path=[(10, 33), (12, 33)], face='left', why='keeps to the half that\'s still water-coloured'); L('BUDEW', 33, 16, 'grazes', face='down', why='comes up where the glass isn\'t')
L('CARBINK', 4, 15, 'stands', face='right', why='takes the wave for a relation, and waits for it to say something'); L('KLEFKI', 8, 11, 'stands', face='down', why='has the key to every crate here.  The scout hasn\'t counted')
L('MURKROW', 21, 10, 'flies', path=[(27, 16), (18, 22), (9, 16)], face='right', why='keeps coming down for the shiny thing, and it\'s always all of it')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
