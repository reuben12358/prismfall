"""Underveil, the Barons' Stair (425).
1. What it is: a street that's all steps, up a slot in the rock to the top of the bell tower.  The light comes down it from the crack, and it gets as far as the Directorate's boots.
2. The one big thing: the edge of the light.  It crosses the middle landing on a slant, and the shield line stands on one side of it and everybody else, with a lantern each, on the other.
3. Who lives here: up in the light, whoever could climb: the houses have grown until they reached it.  In the middle nobody has a Pokemon out, because they said they wouldn't, and only the Directorate has.
   Down at the bottom, everything that's waiting for it to be over.
4. Small places: the garden on the roof, and the bees that found it; the beans the shield line is standing in; the bedsheet; the winch that brings up what won't go up a stair; the game the children were called in from.
Heights: 0 the gate's landing, 2 the winch, 4 the statues, 7 the middle, 11 the belfry."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 36, 52
class Lit(Sketch):
    """the same city, and wherever self.lit says so it's in the light: the rock's bone, the paving's warm, and the bare ground is dust at the edge of it and grass in the middle"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); a, b = self.F['rock']['nw'], rock('bone')['rock']['nw']
        for y, x in np.argwhere(self.lit):
            for z in (0, 1):
                if a <= L[z, y, x] < a + 48: L[z, y, x] += b - a
        return R, fl
    def under(self, L):
        super().under(L); flat = self.two(self.lit & ~self.cl & ~self.wet & ~self.rocky); near = ND.binary_dilation(~self.lit, np.ones((3, 3)))
        green = self.two(flat & ~near); pale = flat & ~green; s = shapes(pale | self.cl | self.wet | self.rocky); by = ND.binary_dilation(green, np.ones((3, 3)))
        for y, x in np.argwhere(flat):
            if by[y, x]: L[0, y, x] = K.SH_GRASS[y % 2][x % 2]
            if pale[y, x]: L[1, y, x] = L[1, y, x] or K.P1('S_floorpatch_%02d' % s[y, x])
        self.isgreen = green
    def brush(self, L, ts):
        super().brush(L, ts)
        for x, y in getattr(self, 'knock', ()): L[1, y, x] = L[2, y, x] or L[1, y, x]; L[2, y, x] = 505              # a door you knock at: there, and shut
        a, b = themes.TINT['street_dusk'][0], themes.TINT['street_warm'][0]
        for z, y, x in np.argwhere((L >= a) & (L < a + 51)):
            if self.lit[y, x]: L[z, y, x] = b + min(int(L[z, y, x]) - a, 48)
        for z, y, x in np.argwhere(L == self.water):                                                     # out in the middle, where there's no bank to match, the light goes down into the water
            if self.lit[y, x]: L[z, y, x] = RC.vauto('rejuvenation', 'Still water', 0)
d = Canvas(W, H, '#'); land = []
def landing(n, *pts): land.append((n, d.area('.', *pts)))
landing(0, (4, 43), (11, 43), (11, 45), (18, 45), (18, 47), (24, 47), (24, 42), (31, 42), (32, 48), (27, 51), (21, 51), (21, 53), (14, 53), (14, 51), (8, 51), (4, 48))
landing(2, (11, 40), (24, 40), (24, 47), (18, 47), (18, 45), (11, 45)); landing(4, (8, 34), (23, 34), (24, 41), (10, 41), (8, 38))
landing(7, (9, 20), (25, 20), (25, 28), (30, 28), (31, 32), (27, 35), (7, 35), (4, 32), (4, 28), (9, 28))
landing(11, (4, 12), (9, 12), (13, 10), (23, 10), (26, 12), (32, 12), (32, 17), (28, 18), (22, 18), (22, 21), (8, 21), (4, 18)); landing(9, (22, 18), (29, 18), (28, 22), (22, 22))
r = lambda w, *p: d.run('_', w, *p, on='.')
r(4, (18, 54), (18, 49), (16, 47), (16, 41)); r(3, (16, 47.5), (9, 46.5)); r(3, (18, 48.5), (24, 48.5), (27, 46.5)); r(4, (16, 42), (21, 42), (21, 36)); r(3, (21, 35.5), (11, 35.5)); r(4, (11, 36), (11, 30)); r(4, (11, 30), (15, 29), (18, 26), (18, 14)); r(3, (18, 15.5), (7, 14.5)); r(3, (18, 15.5), (28, 14.5))
G = lambda k, *p: d.area(k, *p, on='.')
G('v', (4, 28), (8, 28), (7, 31), (4, 32)); G('a', (24, 28), (31, 28), (31, 32), (26, 34), (24, 31)); G('v', (4, 45), (7, 47), (12, 49), (13, 51), (8, 51), (4, 48)); G('a', (22, 50), (28, 48), (32, 45), (32, 48), (27, 51), (22, 51))
COVER = d.text()
KEY = dict(v='tg_violet', a='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Lit(W, H, 60, rock('night'), "0-51| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4)
lit = Canvas(W, H, '.'); lit.area('L', (5, -1), (35, -1), (34, 10), (31, 18), (27, 22), (22, 24), (15, 25), (8, 27), (4, 24), (3, 12)); h.lit = lit.g == 'L'
g = h.c != '#'
for n, m in land: h.ht[m] = n
ix = ND.distance_transform_edt(~g, return_distances=False, return_indices=True); base = h.ht[ix[0], ix[1]]; far = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(g, h.ht, base + np.minimum(far, 3)); lip = ~g & h.lit & (np.arange(H)[:, None] < 11); h.rocky |= ~g & ~lip;                           # the lip of the crack is the greenest place in the city, and nobody can get at it
h.settle(); h.ridges = True; h.wild[:] = False
h.raws += [(0, int(x), int(y), K.P1('L_m%d%s' % (min(3, max(0, (far[y, x] - 1) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere((far > 0) & ~h.lit)]
h.flight(14, 43, 4, 2, 'basalt'); h.flight(19, 39, 4, 2, 'basalt'); h.flight(9, 32, 4, 3, 'basalt'); h.flight(16, 17, 4, 4, 'basalt')
def part(name, x, y, rows):
    """some rows of a tall thing, one under another: a tower with more floors"""
    S = K.STAMPS[name]
    for j, q in enumerate(rows):
        for i in range(S['w']):
            t = [int(S['layers'][z][q][i]) for z in range(3)]; t = [v for v in t if v]
            if t: h.raws.append((2, x + i, y + j, t[-1])); len(t) > 1 and h.raws.append((1, x + i, y + j, t[-2]))
for n, x, y in (('th_z', 7, 13), ('th_am', 28, 13), ('th_ag', 8, 27), ('sp_cloth', 29, 27), ('th_ai', 8, 45), ('th_ac', 26, 45)): h.house(n, x, y)
part('gt_tower', 14, 6, [0, 1, 2, 3, 4, 4, 5]); part('gt_tower', 20, 6, [0, 1, 2, 3, 4, 4, 5]); part('gt_tower', 17, 0, [0, 1, 2, 3, 4, 3, 4, 3, 4, 3, 4, 4, 5]); h.raws.append((2, 18, 12, int(K.STAMPS['th_g']['layers'][1][7][2])))
P1 = K.P1
SHUT = ((7, 13), (28, 13), (8, 27), (29, 27), (8, 45), (26, 45)); h.knock = SHUT                                        # doors you knock at
# ================ the lip: a wood they can all see and nobody can get to
for n, x, y in (('nt_lime2', 9, 1), ('nt_round_sh', 12, 0), ('nt_lime2', 14, 2), ('nt_round_sh', 21, 1), ('nt_lime2', 24, 0), ('nt_round_sh', 26, 2), ('nt_lime2', 29, 1), ('nt_round_sh', 31, 3), ('nt_round_sh', 6, 0), ('nt_lime2', 11, 4), ('nt_round_sh', 23, 4), ('nt_lime2', 31, 0), ('nt_round_sh', 17, -1), ('nt_lime2', 3, -1)): h.tree(n, x, y)
for n, x, y in (('nt_azalea0', 9, 5), ('nt_shrub1', 13, 5), ('nt_shrub0', 26, 5), ('nt_shrub1', 21, 4), ('nt_fern1', 12, 6), ('nt_fern1', 25, 6), ('nt_shrub0', 5, 3)): h.put(n, x, y)
# ================ the top: beds against every wall
soil = np.zeros((H, W), bool); beds = (((9, 12), (12, 13), 5639), ((23, 12), (25, 13), 'nt_fern1'), ((10, 22), (15, 23), None), ((20, 22), (23, 23), None), ((22, 18), (26, 19), 'gr_tuft0'))
for (x0, y0), (x1, y1), what in beds: soil[y0:y1 + 1, x0:x1 + 1] = True
q = shapes(soil); h.raws += [(1, int(x), int(y), P1('E_floorpatch_%02d' % q[y, x])) for y, x in np.argwhere(soil)]
for (x0, y0), (x1, y1), what in beds: h.raws += [(2, x, y, what if isinstance(what, int) else P1(what)) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if what]
# ================ the middle: somebody's beans, and what's left of them
h.raws += [(2, x, y, P1(n)) for n, x, y in (('nt_fern1', 10, 22), ('nt_fern1', 11, 22), ('nt_fern1', 12, 22), ('nt_fern1', 10, 23), ('nt_fern1', 11, 23), ('mn_leaves0', 12, 23), ('mn_feet', 13, 22), ('mn_leaves1', 13, 23), ('mn_feet', 14, 23), ('mn_feet', 15, 23), ('nt_fern1', 22, 22), ('nt_fern1', 23, 22), ('nt_fern1', 23, 23), ('mn_leaves0', 22, 23), ('mn_feet', 21, 22), ('mn_feet', 20, 23), ('mn_leaves2', 21, 23))]
h.raws += [(2, x, y, P1('lm_junk1')) for x, y in ((14, 31), (15, 31), (17, 31), (18, 31), (20, 31), (21, 31), (23, 31), (25, 29), (26, 30), (28, 29), (6, 30), (7, 31), (12, 30), (19, 29))]              # they've put their lanterns down along the drop, so nobody goes over it
for n, x, y in (('lm_arclamp', 12, 19), ('lm_arclamp', 22, 19), ('wr_tally', 15, 29), ('pf_logbench', 27, 31), ('hb_crates4', 4, 29), ('hb_keg', 24, 30), ('pf_lantern', 30, 27), ('pf_lantern', 5, 26)): h.put(n, x, y)
# ================ the winch
for n, x, y in (('hb_crane', 23, 33), ('hb_boxes', 17, 34), ('hb_barrel2', 16, 34), ('pf_lantern', 14, 33), ('pf_lantern', 23, 38)): h.put(n, x, y)
# ================ the bottom: called in
for n, x, y in (('pf_signpost', 14, 46), ('pf_lantern', 11, 44), ('pf_lantern', 14, 49), ('pf_lantern', 20, 49), ('pf_lantern', 30, 44), ('mn_rocking', 22, 49), ('hb_barrel2', 11, 47), ('hb_boxes', 5, 44), ('hb_keg', 24, 46)): h.put(n, x, y)
h.raws += [(1, x, y, P1('cv_chalkx')) for x, y in ((20, 50), (21, 50), (22, 50), (23, 49), (23, 51))]
for x0, x1, y in ((9, 24, 30), (4, 7, 28), (13, 20, 35), (18, 23, 40), (15, 20, 50)):
    for x in range(x0, x1 + 1): h.raws.append((2, x, y, P1('pf_lstring%d' % ((x * 2 + y) % 3))))
h.raws += [(2, x, y, P1('cv_walllamp')) for x, y in ((14, 33), (20, 33), (16, 40), (4, 33), (28, 34), (12, 39))]
L = h.life
L('COMBEE', 8, 5, 'flies', [(10, 12), (12, 11), (24, 12), (12, 11), (10, 12)], why='found the garden on the roof by itself, and then the beds'); L('COMBEE', 7, 6, 'flies', [(11, 13), (9, 11), (8, 4)], why='does the near beds')
L('CHIMECHO', 23, 8, 'flies', [(24, 10), (22, 9)], why='rings when the big bell does, a beat late'); L('CHIMECHO', 13, 8, 'flies', [(12, 10), (13, 11)], why='rings a beat after that'); L('PIDOVE', 10, 15, 'grazes', why='up here there are crumbs with butter on'); L('PIDOVE', 24, 15, 'grazes', why='the same'); L('DELCATTY', 26, 14, 'sleeps', why='has the one step that gets the sun all day')
L('AIPOM', 15, 4, face='down', why='the only thing that has ever been up there; drops nuts on hats'); L('AIPOM', 21, 6, face='down', why='has better aim')
L('MANECTRIC', 13, 21, face='down', why="the Directorate's; the only Pokemon out on this landing are theirs"); L('MANECTRIC', 22, 22, face='down', why="the Directorate's")
L('MACHOP', 19, 36, face='right', why='works the winch, and has stopped to listen'); L('TIMBURR', 12, 36, face='up', why="mends the treads; nobody's let him up to the top ones")
L('GRIMER', 20, 42, face='down', why='where the drips end up'); L('HATENNA', 6, 49, 'bolts', why="can't bear that many people being that upset"); L('GROWLITHE', 25, 47, face='up', why="its person went up to the landing and told it to stay"); L('SKITTY', 24, 49, 'grazes', why="doesn't see why the game had to stop")
L('RATTATA_1', 10, 49, 'bolts', why='a quiet night for people is a good night for rats'); L('RATTATA_1', 11, 50, 'bolts', why='with the first'); L('LITWICK', 28, 47, face='left', why='keeps the light on in the hall for whoever is late')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
