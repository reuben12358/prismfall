"""The Festival Grounds, the Court of Eight Pavilions (499).
What it is: every country was given a slice of the same field and told to make itself at home, and every one of them brought its own ground.  You can walk round the whole of Velmora here in a minute and a half.
The big thing: the wheel.  A fountain at the hub, one white road round, and seven slices with a chalk line between each and the next: grass, snow, ash, brick, violet stone, sand-coloured flags, black glass; and the host's own terrace
across the top, up some steps, because it's the host.  They brought their own trees as well.  Some of them brought a hill.
What it's built of: eight towns.  Each of them sent the kind of house it lives in, and not its best one: Elowen's thatch (hg59), Isenmar's with the snow still on it (ms7), a war tent, a goat-hair tent, an arcade off a street in Lumen with
the lamps going round (ap_arcade), two flat-topped blocks out of Lowlight that nobody's sure arrived empty (hg110, hg112), and a violet front with a black door (ap_nightclub).  The host's two halls are its own pale stone, one drawing used
twice (mz2), because the host is being fair.
Its one thing nobody else has: that they're all in one field.
Who's here: whoever each of them thought would make a good impression.
The small places: the chalk line on the west side, where a tent's come over it and two Pokemon are standing toe to toe about it; the ice, with somebody asleep on it; the band; the well nobody's allowed to say is dry.
Heights: 0 the field, 3 the terrace, 2 the hills they brought."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P1 = K.P1
# ---- whose ground is whose.  Two corners of every slice are on the hub
G = Canvas(60, 44, 'h'); S = lambda ch, *p: G.area(ch, *p)
S('e', (-1, 8), (16, 10), (22, 15), (30, 24), (22, 25), (-1, 25)); S('i', (-1, 25), (22, 25), (30, 24), (23, 30), (16, 33), (-1, 33)); S('a', (-1, 33), (17, 33), (24, 29), (30, 24), (23, 38), (21, 45), (-1, 45))
S('n', (21, 45), (23, 37), (30, 24), (37, 37), (39, 45)); S('u', (39, 45), (37, 36), (30, 24), (37, 29), (43, 32), (61, 32), (61, 45)); S('o', (61, 32), (43, 32), (37, 29), (30, 24), (38, 24), (61, 24)); S('z', (61, 24), (38, 24), (30, 24), (38, 15), (45, 10), (61, 8))
G.area('n', (22, 33), (26, 31), (38, 31), (39, 45), (21, 45), on='h'); G.area('i', (14, 24), (22, 24), (22, 33), (14, 33), on='h')
TILES = dict(i=['sn_g0', 'sn_g1', 'sn_g2', 'sn_g3'], a=['S_f0', 'S_f1', 'S_f2', 'S_f3'], n=['lm_low0', 'lm_low1', 'lm_low2', 'lm_low3'], o=['lm_plaza0', 'lm_plaza1'], z=['Z_f0', 'Z_f1', 'Z_f2', 'Z_f3'])
FLOOR = {k: [P1(n) for n in v] for k, v in TILES.items()}; FLOOR['u'] = [themes.TINT['street_dusk'][0] + v for v in (0, 48, 0, 49)]; ICE = P1('gd_ice_00')
class Fair(Dyed):
    """everybody's own ground, right up to the line and under their own trees"""
    def under(self, L):
        super().under(L)
        for y, x in np.argwhere(~self.wet & ~self.rocky):
            f = FLOOR.get(G.g[y, x])
            if f: L[0, y, x] = f[(x * 3 + y * 5 + x * y) % len(f)]
            if G.g[y, x] == 'i' and RINK[y, x]: L[0, y, x] = ICE
    def brush(self, L, ts):
        """and each its own hedge.  The brush shuts the doors too, so it only gets those the last time round"""
        w, doors, green = self.wild, self.knock, self.hedge; self.knock = ()
        for k, tint in dict(i='snow', a='char', n='ash', u='night', o='dry', z='glass').items(): self.wild, self.hedge = w & (G.g == k), [K.P1(t) if isinstance(t, str) else t for t in themes.TINT['hedge_' + tint]]; super().brush(L, ts)
        self.wild, self.hedge, self.knock = w & ~np.isin(G.g, list('ianuoz')), green, doors; super().brush(L, ts); self.wild = w
d = Canvas(60, 44, '#')
for ch, k in (('i', 's'), ('a', 'c'), ('n', 'k'), ('u', 'v'), ('o', 'o'), ('z', 't'), ('e', '&')): d.g[G.g == ch] = k
# ---- the field, a rough round
d.area('.', (-1, 19), (3, 17), (5, 12), (6, 9), (11, 8), (14, 10), (15, 3), (26, 2), (27, -1), (33, -1), (34, 2), (45, 2), (46, 10), (50, 8), (55, 9), (56, 14), (57, 20), (58, 27), (57, 33), (56, 39), (51, 42), (40, 43), (30, 43), (18, 43), (8, 43), (3, 40), (2, 33), (2, 26), (-1, 25))
RINK = Canvas(60, 44, '.').area('#', (14, 25), (20, 25), (21, 28), (18, 31), (15, 30), (13, 28))
# ---- the hub, the road round, the way in, the way up
d.area('_', (25, 18), (35, 18), (38, 21), (38, 27), (35, 30), (25, 30), (22, 27), (22, 21)); d.run('_', 3, (-3, 22.5), (23, 22.5)); d.run('_', 3, (37, 22.5), (53, 22.5))
d.run('_', 3, (12, 23), (12, 32.5), (16, 35), (17, 40.5), (30, 41.5), (43, 41), (45, 35), (45, 30.5), (44, 27), (44, 23)); d.run('_', 4, (30, 30), (30, 34)); d.area('~', (39, 34), (43, 34), (43, 38), (40, 38)); d.run('_', 6, (30, -2), (30, 18)); d.run('_', 3, (17, 9.5), (43, 9.5))
COVER = d.text().replace('s*', 'w*').replace('o*', 'y*')
h = Fair(60, 44, 53, rock('chalk'), "0-43| 0", COVER, {}, wood=['nt_blossom', 'nt_tree_pink', 'nt_blossom'], wood2=dict(w=['x_pine_snow', 'x_tree_snow'], c=['x_tree_char', 'x_dead_char'], k=['x_dead_ash'], v=['x_pine_night'], y=['nt_olive'], t=['x_tree_glass']) | {'&': ['tr_oak']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk')
# ---- the host's terrace, and the hills people brought
mass(h, 0, 3, (12, -9), (49, -9), (48, 8), (46, 15), (13, 15), (12, 8)); ICEHILL = mass(h, 0, 2, (-9, 25), (3, 25), (7, 27), (6, 32), (-9, 33)); ASH = mass(h, 0, 2, (-9, 36), (3, 36), (5, 39), (6, 53), (-9, 53)); SAND = mass(h, 0, 2, (56, 24), (69, 24), (69, 32), (54, 32), (53, 27)); NIGHT = mass(h, 0, 2, (54, 35), (69, 33), (69, 53), (56, 53), (54, 42))
h.dyed = [(ICEHILL, 'ice'), (ASH, 'basalt'), (SAND, 'sand'), (NIGHT, 'night')]; HILLS = ICEHILL | ASH | SAND | NIGHT; h.rocky |= HILLS & (h.ht > 0); h.wild &= ~HILLS; h.others = [(m & ~HILLS, v) for m, v in h.others]; h.cleared |= HILLS
h.ridges = True; h.settle(); G.g[(h.ht > 0) & ~HILLS] = 'h'; h.flight(28, 12, 5, 3, 'chalk')
DOORS = []
def known(*who):
    for n, x, y in who: h.house(n, x, y); DOORS.append((x, y))
known(('mz2', 19, 8), ('mz2', 42, 8), ('hg59', 8, 21), ('ms7', 9, 30), ('wr_wartent', 10, 40), ('ap_arcade', 50, 21), ('ap_nightclub', 49, 38), ('hg112', 31, 39), ('hg110', 25, 38)); h.put('wr_tent_bone', 47, 27)
h.knock = DOORS
SIGNS = {'Isenmar Pavilion': (9, 30), 'Crownhaven Host Pavilion E': (42, 8)}                                                                # Antumbra's plate is on the step, at (50, 39), where it was
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
def rug(c, x, y, w, n):
    for j in range(n):
        for i in range(w): k = ('n' if j == 0 else 's' if j == n - 1 else '') + ('w' if i == 0 else 'e' if i == w - 1 else ''); h.raws.append((1, x + i, y + j, P1('mn_rug%s_%s' % (c, k or 'c'))))
RED_, BLUE_, WHITE_, PINK_, GOLD_, MAUVE_ = 4933, 4939, 4941, 5639, 5638, 5646
# ---- the hub
SUN = K.STAMPS['lm_sun']['layers']; h.raws += [(0, 28 + i, 17 + j, int(max(SUN[z][j][i] for z in range(3)))) for j in range(5) for i in range(5)] + [(1, 28 + i, 17 + j, 0) for j in range(5) for i in range(5)]
put(('pf_fountain', 28, 24), ('pf_signpost', 26, 22), ('lm_bannerlamp', 27, 13), ('lm_bannerlamp_w', 33, 13), ('lm_bannerlamp', 24, 27), ('lm_bannerlamp_w', 36, 27))
# ---- the host: lawns, statues, everything in pairs
put(('lm_statue', 24, 5), ('lm_statue', 34, 5), ('topiary', 26, 7), ('topiary', 33, 7), ('lm_planter3', 15, 10), ('lm_planter3', 22, 11), ('lm_planter3', 34, 11), ('pf_logbench', 24, 8), ('pf_logbench', 34, 8)); tree('nt_blossom', (24, 2), (34, 2), (15, 2), (45, 1))
h.tile(WHITE_, (24, 11), (25, 11), (37, 11), (38, 11), (39, 11)); h.tile(BLUE_, (26, 11), (18, 11), (19, 11), (40, 11), (41, 11), (42, 11)); h.tile(GOLD_, (20, 11), (21, 11), (33, 11))
# ---- Elowen: two looms, a line of what came off them, the cider cart, half an orchard
put(('pf_p_loom', 14, 17), ('pf_p_loom', 17, 17), ('hb_dyeline', 14, 14), ('gw_spool', 18, 14), ('pf_wagon', 3, 19), ('hb_cask', 6, 20), ('pf_stall0', 20, 18), ('fw_ban_e', 6, 24), ('fw_ban_e', 13, 15), ('hb_barrel2', 19, 18))
tree('nt_tree_red', (6, 13), (10, 12), (6, 16), (11, 15)); tree('tr_oak', (12, 10), (21, 15)); h.tile(RED_, (4, 12), (5, 12), (4, 13), (12, 13), (13, 13)); h.tile(PINK_, (5, 13), (18, 19), (17, 19), (16, 20), (15, 20), (24, 16), (25, 16)); h.tile(MAUVE_, (9, 11), (10, 11), (9, 14), (14, 20), (23, 17), (24, 17)); h.tile(4838, (7, 10), (7, 11), (8, 11), (9, 10), (5, 10), (5, 11), (6, 11), (6, 10))
# ---- Isenmar: ice enough for a bout, snow-cream, somebody's catch, and an anchor, for size
put(('pf_anchor', 20, 25), ('fw_stall_i', 15, 30), ('fw_wood', 7, 25), ('wr_ban_ise', 5, 30), ('fw_ban_i', 13, 24), ('fw_ban_i', 13, 30)); tree('x_pine_snow', (1, 28), (3, 30))
# ---- Ashkaar: the war tent, the fires, the racks; and one tent peg, over the line
put(('wr_tent_r', 4, 32), ('wr_tent_r', 5, 37), ('fw_brazier', 7, 39), ('fw_brazier', 13, 39), ('wr_ban_ash', 7, 34), ('wr_ban_ash', 14, 40), ('wr_rack', 9, 35), ('wr_rack', 8, 35), ('sh_campfire', 18, 37), ('wr_sacks', 11, 36), ('x_boulder_basalt', 3, 35)); h.tile('wr_ember0', (20, 35), (8, 36), (19, 39)); h.tile('wr_ember1', (21, 39), (6, 41), (17, 36)); tree('x_tree_char', (1, 38), (4, 41))
# ---- Nadir: they brought the street.  And the lamps, and a drain
put(('hb_crates4', 35, 39), ('cv_lamp_on', 27, 36), ('cv_lamp_on', 34, 36), ('hb_barrel2', 36, 37), ('mn_piano', 34, 34), ('hb_barrels', 23, 37)); h.tile('lm_grate', (34, 40), (28, 40)); [h.put('pf_lstring%d' % (x % 3), x, 33, base=90) for x in (27, 28, 33, 34)]
# ---- Antumbra: a sheet of water to look at yourself in, and in case that isn't enough, three glasses
put(('mn_mirror', 47, 35), ('mn_mirror', 53, 35), ('mn_mirror', 55, 36), ('mn_candelabra', 47, 38), ('mn_candelabra', 54, 39), ('pf_stonebench', 40, 39), ('mn_harp', 52, 36)); tree('x_pine_night', (47, 32), (40, 32), (57, 36), (58, 40)); put(('gd_shard0', 42, 34), ('gd_shard1', 39, 37))
# ---- Ossaria: the camp, the carpets, the well
put(('wr_tent_bone', 51, 24), ('wr_tent_bone', 48, 24), ('wr_well', 40, 25), ('wr_ban_bone', 46, 25), ('wr_ban_bone', 53, 28), ('mn_palm_big', 42, 24), ('mn_palm_big', 45, 27), ('mn_palm', 51, 28), ('hb_barrel2', 54, 30), ('x_boulder_sandstone', 56, 31)); rug('R', 39, 27, 4, 3); tree('nt_olive', (57, 25))
# ---- Zenith: a pylon either side, a sign that says what's on, and a tram.  It's a very good tram.  It doesn't go anywhere
put(('lm_pylon', 43, 15), ('lm_pylon', 55, 17), ('lm_tram', 46, 13), ('lm_holo', 41, 17), ('lm_holo', 51, 12), ('lm_stall_b', 37, 18), ('lm_gen', 55, 13), ('lm_bannerlamp_w', 44, 19))
h.raws += [(0, x, 15, P1('lm_strip_h_on')) for x in range(45, 55)] + [(0, 44, y, P1('lm_strip_v_on')) for y in range(16, 21)]
# ---- what's lost, and what's on
put(('pf_stall2', 20, 31), ('lm_kiosk', 37, 31), ('lm_news', 36, 32))
# ---- who's here
L = h.life
L('ARIADOS', 16, 16, 'stands', face='down', why='does the other loom, eight threads at a time'); L('FLAPPLE', 3, 21, 'stands', face='left', why='minds the cider and is a good part of the way down it'); L('SNORLAX', 23, 19, 'stands', face='left', why='has been moved on from every other stall')
L('CETODDLE', 15, 26, 'walks', path=((19, 26),), face='right', why='goes across the ice on its front'); L('CETODDLE', 19, 28, 'walks', path=((15, 28),), face='left', why='comes back the other way'); L('WALREIN', 19, 30, 'sleeps', why='is what they brought to impress people')
L('SNEASEL', 11, 32, 'stands', face='down', why='has its toes on the line'); L('CHARCADET', 11, 34, 'stands', face='up', why='has its toes on the other side of it'); L('TORKOAL', 19, 36, 'stands', face='down', why='is boiling the tea; it is for both of them'); L('NOIVERN', 12, 35, 'flies', path=((22, 32), (18, 42), (6, 40)), face='right', why='is not allowed over anybody else, and keeps forgetting')
L('TOXTRICITY', 37, 35, 'stands', face='down', why='is the band'); L('GARBODOR', 24, 40, 'stands', face='right', why='was asked not to come')
L('GOTHITELLE', 47, 37, 'stands', face='up', why='is in front of the glass and will be some time'); L('POLTEAGEIST', 46, 34, 'stands', face='left', why='takes the tea round')
L('MARACTUS', 40, 28, 'stands', face='right', why='shakes'); L('MARACTUS', 41, 28, 'stands', face='left', why='shakes back'); L('HIPPOWDON', 41, 30, 'stands', face='up', why='has seen the well, and is not going to be the one to say it')
L('MAGNEZONE', 50, 14, 'flies', path=((54, 12), (46, 12)), face='right', why='holds the tram up, so that it hums'); L('TOGEDEMARU', 53, 12, 'sleeps', why='sleeps against the pylon, for the warmth')
L('BISHARP', 26, 15, 'stands', face='down', why='stands at the bottom of the steps and would like to see everybody\'s pass'); L('MRMIME', 39, 9, 'stands', face='right', why='is directing the pageant from behind the director')
L('DRIFLOON', 25, 20, 'flies', path=((35, 19), (34, 27), (26, 26)), face='right', why='got away from the balloon man')
if __name__ == '__main__': h.paint(); print(len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
