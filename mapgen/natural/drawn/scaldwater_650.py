"""Scaldwater (650).

ONE SENTENCE   Two countries that are getting ready to kill each other share one bath, so they leave their swords at the top and go down it a step at a time until they can stand the water, and each other.
THE BIG THING  The steps: a hillside of white stone that the spring has built by itself, where one cliff comes apart into four and each piece holds up a pool.  Boiling at the top, by the bathhouse, and yellow;
               and it runs out of one end of each pool into the next until it gets to the lake and you could put a baby in it.
WHO            Everybody, with nothing on but a towel.  Elowen's people camp on the west side under green, the legion on the east under red, and the Pokemon get in with whoever they like.
SMALL PLACES   1. the sword racks at the top of the steps, and a Pawniard who can't come in because he's all steel   2. the spring   3. the middle pool, where there's about to be a fight about a towel
               4. the two camps, each with its back to the wood and its front to the other one   5. the lantern garden, red maples and five lanterns   6. the ferry stage, and the end of the low bath's jetty
0 the lake and the camps, 1 to 3 the pools, 4 the shelf the town is on.

WHAT IT IS BUILT OF   Half and half.  West of the steps it's Elowen: thatch, dark timber, a well.  East of them it's Ashkaar: tan clay, terracotta, red cloth.
NOBODY ELSE HAS   The Truce Baths, which are two houses: one for each country, side by side, with the same orange tiles, the same sliding windows and the same number of steps to the water.  They were measured.  They are
               measured again every spring."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 74, 56
d = Canvas(W, H, '#'); A = d.area; S = lambda w, *p: d.run('_', w, *p, on='.')
# ---- the shelf along the top
A('.', (6, 16), (14, 15), (20, 14), (21, 9), (28, 9), (30, 11), (36, 10), (43, 8), (52, 9), (54, 14), (63, 14), (64, 11), (69, 11), (71, 15), (68, 19), (56, 20), (46, 21), (30, 22), (20, 21), (10, 20), (5, 19))
# ---- the hillside, and everything under it
A('.', (18, 20), (30, 20), (46, 19), (58, 20), (58, 28), (56, 40), (50, 46), (30, 46), (22, 40), (18, 30))
A('.', (1, 32), (4, 27), (10, 25), (17, 23), (22, 34), (30, 42), (48, 42), (56, 32), (60, 23), (66, 24), (75, 27), (75, 34), (69, 36), (66, 40), (68, 47), (63, 51), (63, 57), (53, 57), (52, 51), (47, 48), (28, 46), (23, 50), (20, 57), (12, 57), (11, 49), (6, 46), (8, 41), (6, 36))
# ---- the water: the spring, and then out of one end of every pool into the next
A('~', (46, 8), (49, 8), (51, 11), (51, 14), (49, 17), (46, 16), (44, 13), (44, 10)); d.g[16:22, 47:49] = '~'; A('~', (36, 22), (51, 22), (49, 24), (45, 24), (43, 25), (37, 25), (35, 24)); d.g[24:29, 36:38] = '~'
A('~', (28, 28), (31, 27), (42, 27), (43, 29), (34, 29), (32, 32), (29, 32)); d.g[28:35, 41:43] = '~'; A('~', (30, 35), (35, 34), (49, 34), (49, 36), (46, 38), (30, 38)); d.g[36:45, 30:32] = '~'
A('~', (27, 44), (33, 43), (44, 43), (49, 46), (50, 51), (54, 53), (54, 57), (21, 57), (22, 52), (25, 48))
A('.', (11, 22), (16, 22), (18, 28), (11, 28)); A('.', (38, 48), (42, 47), (44, 50), (41, 52), (38, 51))
# ---- the streets
S(3, (8, 17.5), (24, 17.5), (40, 17.5), (46, 18.5), (60, 17.5), (66, 17)); S(2, (9, 18), (9, 15)); S(3, (24.5, 17), (24.5, 16)); d.g[18:20, 26:29] = '_'; S(3, (39.5, 18), (39.5, 16)); S(3, (60.5, 18), (60.5, 16)); S(3, (13.5, 18), (13.5, 24)); S(3, (62.5, 18), (62.5, 25))
S(3, (76, 30.5), (68, 30.5), (61, 32), (57, 38), (50, 42), (38, 42), (28, 42), (22, 39), (18, 33), (13.5, 28), (13.5, 23)); S(3, (62.5, 24), (62.5, 31)); d.g[23:26, 61:64] = '_'; S(2, (4, 33), (12, 33), (18, 33)); S(4, (16, 57), (16, 50), (18, 45), (23, 41)); S(2, (55, 40), (58, 46), (64, 46), (64, 44)); S(2, (58, 46), (57, 52)); S(2, (66, 28), (66, 31))
G = lambda *p: d.area('"', *p, on='.')
G((3, 34), (10, 35), (9, 40), (11, 46), (7, 46), (7, 38)); G((20, 42), (26, 45), (23, 49), (19, 49), (19, 47)); G((66, 34), (71, 33), (68, 38), (66, 37)); G((52, 46), (56, 47), (56, 51), (53, 53), (50, 48)); G((64, 45), (68, 45), (65, 51), (62, 50)); G((50, 9), (54, 11), (54, 16), (50, 17)); G((62, 14), (70, 12), (70, 17), (66, 16))
COVER = d.text(); KEY = {}
h = Sketch(W, H, 60, rock('chalk'), "0-55| 0", COVER, KEY, wood=['nt_pine_a', 'nt_pine_b', 'nt_pine_a'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
edge(h, 4, (0, 19), (20, 20), (30, 21), (46, 20), (56, 19)); edge(h, 3, (0, 20), (19, 21), (21, 22), (23, 23), (25, 24), (28, 25), (32, 26), (45, 25), (49, 24), (51, 23), (53, 22), (55, 21), (57, 20))
edge(h, 2, (0, 21), (18, 22), (20, 24), (21, 26), (23, 28), (25, 30), (28, 32), (32, 33), (46, 32), (50, 30), (52, 28), (54, 26), (55, 24), (56, 22), (58, 21)); edge(h, 1, (0, 22), (17, 23), (18, 25), (19, 28), (21, 31), (23, 34), (25, 36), (26, 38), (27, 39), (29, 40), (47, 39), (50, 37), (52, 34), (54, 31), (56, 27), (57, 24), (59, 22))
h.settle(); white = ((h.ht < 4) & (h.ht > 0)) & ~h.wet; h.rocky |= white; h.wild &= ~white
for x, y, w, n in ((26, 20, 3, 1), (28, 25, 3, 1), (46, 32, 3, 1), (38, 40, 3, 1), (12, 19, 3, 4), (61, 19, 3, 4)): h.flight(x, y, w, n, 'chalk')
for b in ((35, 25, 38, 25), (40, 30, 43, 31), (29, 38, 32, 39), (29, 41, 32, 43), (33, 43, 35, 49), (20, 50, 24, 53)): h.planks(*b, 'pier')
h.dyes = {'y': h.wet & h.box(30, 0, 60, 25)}
# ---- who has which door: Elowen's thatch and timber on one side, Ashkaar's brick and slate on the other, and the bathhouse is nobody's
h.put('sh_inn', 7, 5)
for n, x, y in (('ap_pcred', 24, 15), ('ap_tiled', 32, 15), ('ap_tiled', 38, 15),                       # the baths: theirs, and theirs
                ('tk2', 59, 15), ('hg67', 66, 25), ('tk6', 64, 44),                                    # the hiring hall, with the recruiter's table under its awning; the soap-maker; whoever's out for the day
                ('hg59', 4, 31)): h.house(n, x, y)
h.knock = [(38, 15), (59, 15)]                                                                        # a plaque by a shut door
DOORS = {(9, 14): (9, 14), (4, 31): (4, 31), (64, 44): (64, 44)}
# ---- things, and why
for n, x, y in (('pf_pcsign', 19, 14), ('pf_stonebench', 28, 16), ('hb_washline', 41, 12), ('hb_keg', 43, 14), ('hb_barrel2', 43, 15),                          # the bathhouse and its towels
                ('wr_rack', 23, 19), ('wr_rack', 24, 19), ('wr_rack', 25, 19), ('wr_rack', 29, 19), ('wr_rack', 30, 19),                                                                    # steel stops here
                ('pf_signpost', 28, 34), ('hb_washline', 29, 22), ('hb_keg', 27, 30), ('pf_stonebench', 45, 28), ('hb_keg', 33, 31), ('pf_stonebench', 34, 39), ('hb_keg', 43, 39), ('hb_washline', 51, 30),
                ('wr_tent_w', 10, 35), ('wr_tent_b', 14, 36), ('wr_tent_w', 11, 39), ('fw_ban_e', 17, 35), ('fw_ban_e', 9, 37), ('sh_campfire', 14, 40), ('hb_boxes', 16, 34), ('hb_washline', 9, 42),          # Elowen's camp
                ('pf_well', 9, 29), ('fw_wood', 1, 31), ('hb_keg', 9, 32), ('wr_tent_r', 58, 34), ('wr_tent_r', 62, 33), ('wr_ban_ash', 61, 34), ('wr_ban_ash', 57, 34), ('wr_firering', 61, 38), ('wr_supply', 58, 40), ('wr_rack', 65, 32), ('hb_crates4', 58, 43),   # the legion's
                ('pf_stall0', 70, 25), ('pf_stall3', 57, 28), ('hb_boxes', 60, 28), ('gl_lamp', 62, 27), ('gl_lamp', 71, 27),                                                                 # soap, and eggs boiled in the spring
                ('gl_lamp', 20, 36), ('gl_lamp', 26, 43), ('gl_lamp', 52, 43), ('gl_lamp', 12, 18), ('gl_lamp', 64, 18), ('pf_stonebench', 13, 47), ('pf_stonebench', 17, 47),                                                   # the lantern garden
                ('pf_signpost', 19, 51), ('hb_boat2', 25, 52), ('hb_boat1', 26, 50), ('hb_posts2', 36, 47), ('hb_buoy', 36, 50), ('pf_shrine', 40, 48), ('pf_stonebench', 58, 50), ('hb_boat3', 50, 54), ('x_boulder_salt', 53, 24), ('x_boulder_salt', 21, 25), ('x_boulder_salt', 51, 35)): h.put(n, x, y)
for n, x, y in (('nt_tree_red', 52, 12), ('nt_pine_red', 52, 17), ('nt_tree_red', 11, 43), ('nt_pine_red', 14, 43), ('nt_tree_red', 19, 43), ('nt_pine_red', 10, 48), ('nt_tree_red', 20, 47), ('nt_pine_red', 42, 49),
                ('nt_pine_a', 20, 16), ('nt_pine_b', 54, 46), ('nt_pine_a', 52, 50), ('nt_pine_b', 60, 48), ('nt_pine_a', 55, 43), ('nt_pine_b', 67, 35), ('nt_pine_a', 24, 48), ('nt_pine_b', 7, 41), ('nt_pine_a', 64, 12), ('nt_pine_b', 69, 13), ('nt_pine_a', 59, 24), ('nt_pine_b', 16, 25)): h.tree(n, x, y)
for x, y in ((48, 10), (49, 12), (47, 13), (39, 20), (44, 20)): h.put('fw_smoke_w', x, y)                                                                                             # it boils here
for x, y in ((31, 28), (40, 27), (35, 35), (43, 35)): h.put('lm_steam0', x, y)                                                                                                                # and only steams here
# ---- who lives here, and who's only in for a soak
L = h.life
L('PAWNIARD', 27, 18, 'stands', face='down', why='steel stops at the top step, and it is steel all the way through'); L('INDEEDEE', 34, 17, 'walks', [(24, 18), (34, 17), (44, 17)], why='carries towels from the bathhouse, for ever')
L('MANKEY', 34, 22, 'sleeps', why='the only way it ever sleeps'); L('MANKEY', 34, 23, 'sleeps', why='the same'); L('PRIMEAPE', 33, 22, 'sleeps', why='their mother; do not splash')
L('DARUMAKA', 52, 21, 'stands', face='left', why='seeing how long it can stand next to the hot one') ; L('MAGMAR', 33, 30, 'stands', face='right', why='is holding both towels and not saying anything')
L('POLIWHIRL', 30, 29, 'swims', [(30, 31), (30, 28), (40, 28)], why='does lengths'); L('QUAGSIRE', 34, 28, 'swims', [(35, 28)], why='has been in since Tuesday'); L('CHARMELEON', 44, 31, 'stands', face='right', why="the legion's; staring"); L('IVYSAUR', 46, 31, 'stands', face='left', why="Elowen's; staring back; they will share the soap in the end")
L('SNORLAX', 38, 36, 'swims', [(39, 36)], face='down', why='when it got in, the pool below filled up'); L('MARILL', 44, 36, 'swims', [(46, 36), (42, 35)], why='bobbing'); L('AZUMARILL', 34, 36, 'swims', [(36, 35)], why='keeping an eye on the bobbing'); L('PSYDUCK', 47, 35, 'swims', [(47, 36)], why='for once nothing hurts')
L('MEDITITE', 34, 48, 'stands', face='down', why='at the end of the jetty, where it is quiet'); L('LAPRAS', 45, 53, 'swims', [(28, 54), (45, 54)], why='the ferry is suspended, so it is doing what it can'); L('SWANNA', 38, 46, 'swims', [(45, 47), (44, 45)], why='a pair, keeping their distance from the Lapras'); L('SWANNA', 39, 45, 'swims', [(46, 47), (45, 45)], why='the other of the pair')
L('SAWSBUCK', 12, 34, 'grazes', why="Elowen's camp came on it"); L('BELLOSSOM', 13, 49, 'stands', face='right', why='practising, by lantern'); L('BELLOSSOM', 18, 49, 'stands', face='left', why='practising the other half'); L('CHERUBI', 8, 44, 'bolts', why='under the maples')
L('GROWLITHE', 60, 33, 'stands', face='down', why='on guard over a line of tents with nobody in them'); L('RAPIDASH', 65, 36, 'grazes', why="an officer's"); L('MUNCHLAX', 57, 30, 'stands', face='up', why='eggs, boiled in the spring, two for one'); L('BIDOOF', 28, 45, 'swims', [(28, 47), (27, 46)], why='is looking at the jetty in a way the bath-keeper does not like')
L('WOOPER', 50, 43, 'grazes', why='waiting to be old enough for the middle pool')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
