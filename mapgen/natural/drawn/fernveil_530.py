"""Fernveil (530), drawn by Aster.

WHAT IT IS.  You're a Pokemon here, and everything is the size it is when you're a Pokemon.  The village stands on the stump of the biggest tree there ever was.  Its streets are the rings.  The
forest all round it, taller than any house, is grass.  That's what you'd tell a friend: count the streets and you know how old it was.
THE BIG THING.  The stump.  You go up the bark by two steps cut in it, and walk in toward the year it was planted.
WHO LIVES HERE.  Only Pokemon, and all of them have been told to act natural.  A Froakie on a roof.  Somebody sweeping who has been sweeping the same place since you came in.
SMALL PLACES.  The shoot: the stump has put out one, on the north side, and the Elder sits by it.  The dojo with its posts.  The bank in a knot-hole.  The pool where the wood has gone soft.  The
corner where the smoke bombs are practised, downwind.
0 the ground, among the grass; 2 the stump."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
WAIVE = {(18, 14), (17, 15), (19, 15)}                                                                # the lodge had no walls before; now its door is in one
d = Canvas(38, 32, '#')
TOP = [(2.5, 13), (4.5, 8), (9, 3.5), (16, 1.5), (25, 2), (31, 4.5), (34.5, 9), (35.5, 16), (34, 22), (29, 26), (22, 28), (15, 28), (7, 27.5), (4, 24), (2.5, 19)]
d.area('.', *TOP); d.area('=', (4.5, 13), (6.3, 8.7), (10.5, 5), (16.5, 3), (25, 3.5), (30.3, 6), (33, 10.5), (34, 16), (32, 21.5), (27.5, 25), (21, 26.5), (15, 26.5), (8, 25.5), (5.5, 22.5), (4.3, 18.5))
d.area('.', (16, 27), (22, 27), (23, 33), (15, 33))
# ---- where the wood has gone soft and holds the rain; and where it has split, drying, from the rim to the third ring
d.area('%', (28, 13), (31, 13), (32, 15), (31, 17), (28, 17), (27, 15)); d.area('.', (23, 20.5), (26, 21), (33, 23), (32, 26), (27, 24.5), (24, 22.5))
# ---- the rings.  They aren't quite round and they aren't quite in the middle: it was a tree
d.run('_', 2, (20, 24.5), (12, 24.5), (7.5, 22), (6, 18), (6, 13), (8, 8.5), (12, 5.5), (15, 4.8), (17, 5.8), (20, 5.8), (22, 4.8), (26, 5.2), (29, 7.5), (31.5, 11), off='~%'); d.run('_', 2, (32, 18), (30.5, 21), (28, 22), off='~%.')
d.run('_', 2, (19, 18.5), (14, 19), (11.5, 16), (12, 12), (15, 10), (20, 10), (24, 11.5), (25.5, 15), (23.5, 18.5), (19, 18.5), off='~%')
d.run('_', 2, (19, 24), (19, 16), off='~%'); d.run('_', 2, (18.5, 10), (18.5, 5), off='~%'); d.run('_', 2, (11, 16), (6, 16), off='~%'); d.run('_', 2, (25, 13), (28, 11), (29, 8), off='~%'); d.run('_', 2, (24, 18), (28, 21), off='~%.'); d.run('_', 4, (19, 33), (19, 25), off='~%')
d.g[31, :18] = '#'; d.g[31, 20:] = '#'                    # two squares at the gate, and no way round it: it's the gate that changes you
COVER = d.text()
hi = Canvas(38, 32, '0'); hi.area('1', *TOP); hi.area('2', (3.5, 13), (5.5, 8.5), (9.8, 4.3), (16.5, 2.4), (25, 2.8), (30.6, 5.4), (33.6, 9.5), (34.5, 16), (33, 21.5), (28.3, 25), (21.5, 27), (15.5, 27), (7.3, 26.5), (4.8, 23.5), (3.5, 19))
KEY = {}
h = Sketch(38, 32, 53, rock('brown'), "0-31| 0", COVER, KEY, wood=['pf_bamboo'], pitch=(2, 2), lean=(0, 1), roads=[('auto', 'DirtDark', 'rejuvenation'), ('auto', 'Dirt', 'rejuvenation')], steps='brown', pond=('auto', 'Still water', 'rejuvenation'))
h.ht = hi.g.astype(int); h.settle()
h.flight(17, 26, 4, 2, 'brown')
h.house('gl_flat1', 18, 15)
for n, x, y in (
# ---- the gate: two scrolls, a sign, and the lantern by the old shell
                ('hb_banner', 15, 28), ('hb_banner', 22, 28), ('pf_signpost', 16, 25), ('pf_lantern', 17, 21),
# ---- the lodge: a pot by the door, the washing
                ('mn_palm', 20, 16), ('hb_washline', 21, 12), ('hb_barrel2', 14, 14),
# ---- the board
                ('pf_signpost', 13, 17), ('pf_lantern', 11, 18),
# ---- the bank, in a knot
                ('nt_stump_big', 8, 12), ('hb_boxes', 7, 17), ('hb_keg', 10, 18),
# ---- the press, and the stall
                ('pf_stall2', 24, 16), ('hb_cask', 27, 18) if 0 else ('hb_cask', 23, 16), ('pf_stall4', 29, 19), ('sh_crates', 32, 17), ('pf_lantern', 26, 21) if 0 else ('hb_keg', 32, 20),
# ---- the dojo
                ('hb_post1', 24, 6), ('hb_post1', 26, 7) if 0 else ('hb_post1', 22, 6), ('mn_dummy', 29, 8), ('wr_rack', 31, 10), ('hb_posts2', 27, 6), ('hb_banner', 30, 5),
# ---- the shoot, and the Elder's lamps
                ('pf_lantern', 16, 5), ('pf_lantern', 20, 5), ('pf_stonebench', 13, 7),
# ---- the smoke corner, the link tutor's, and other people's front doors
                ('nt_stump_big', 14, 20), ('nt_stump_big', 22, 20), ('hb_shed', 9, 6), ('fw_rack', 9, 21) if 0 else ('hb_tables', 9, 21),
# ---- the pool
                ('nt_lily', 29, 14), ('nt_reed1', 31, 15), ('hb_plank', 25, 24) if 0 else ('nt_reed1', 27, 13)): h.put(n, x, y)
h.tree('nt_lime2', 17, 3)
for x, y in ((18, 6), (18, 17), (15, 25), (11, 20)): h.put('pf_glow', x, y)
for t, *at in ((5658, (26, 23), (28, 24)), (4939, (24, 21) if 0 else (30, 24), (29, 24)), (5639, (27, 23), (25, 22)), ('nt_fern0', (31, 23), (5, 11), (34, 14), (12, 3), (23, 3), (6, 25)), ('nt_fern1', (32, 24), (28, 4), (33, 11)), (4941, (16, 17), (21, 17)), ('cv_fung1', (4, 15), (33, 20), (11, 14)), ('cv_fung0', (3, 17), (10, 26), (26, 26))): h.tile(t, *at)
# ---- who lives here
for who, x, y, does, path, face, why in (
    ('FROAKIE', 16, 10, 'flies', ((17, 10), (18, 10)), 'right', 'on the roof. Nobody is on the roof'), ('FROGADIER', 24, 8, 'stands', (), 'up', 'works at the post, two hundred a day'),
    ('MINCCINO', 20, 21, 'walks', ((20, 23),), 'down', "has been sweeping the same three boards since you came in. That's the look-out"), ('MIENFOO', 24, 10, 'stands', (), 'right', 'bows'), ('MIENFOO', 26, 10, 'stands', (), 'left', 'bows back. Neither will be the first to stop'),
    ('KOFFING', 6, 21, 'stands', (), 'right', "teaches smoke. Class is held downwind"), ('GRIMER', 8, 21, 'stands', (), 'left', 'top of the class'), ('SNEASEL', 27, 23, 'bolts', (), 'left', 'was behind you'),
    ('SCYTHER', 22, 8, 'stands', (), 'right', 'marks the class. Very fairly, with both arms'), ('TEDDIURSA', 25, 19, 'stands', (), 'up', "third juice. Says it's training"), ('AIPOM', 12, 21, 'walks', ((10, 19) if 0 else (12, 23), (18, 23)), 'right', 'lights the lamps, and doubles as the post'),
    ('POLIWAG', 29, 16, 'swims', ((30, 14),), 'right', 'learning to walk on water. So far it swims'), ('CUBONE', 14, 24, 'sleeps', (), 'right', "is on guard at the gate shrine, and will tell you so if you wake it"), ('SEWADDLE', 9, 9, 'stands', (), 'right', "is a leaf. It's the only one that has fooled anybody"),
    ('TINKATINK', 29, 12, 'stands', (), 'left', "mends the practice blades, and makes them bigger")): h.life(who, x, y, does, path, face, why)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
