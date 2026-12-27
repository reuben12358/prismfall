"""Everybody the Festival's web can send who had no team at its level (Claude, 2026-12-23; plugins/Prismfall Core/082-084).

  python3 -I tools/content/festival_web.py [--check]      writes version 95 / 195 / 295 of each at the end of pbs/trainers.txt

The Wardens bring the six of their rematch (version 98), Maren, Daro and Larch the six they fight with after the story (62), and
the two marshals the four they had on the Glass Dunes with two more, trained up like everybody else's (IVs 31; EVs on Hard). The
rivals, Astrid (1) and Harlan (1) had theirs already. Levels are the Festival's: 95 on Standard, 96 on Hard, 90 on Casual, and
six Pokemon on every difficulty. No Mega for Maren, Daro, Larch or the marshals: the story gives them no ring (MEGA_EVOLUTION.md
6.3, run_mega.rb). What each says on losing is short: their scene (084) does the talking.
"""
import os, re, sys

P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'pbs', 'trainers.txt')
HEAD, TAIL = '#--- The Festival web (tools/content/festival_web.py) ---', '#--- end: the Festival web ---'
LAST = '# === The post-game story trainers. GENERATED'
WARDENS = {'Dorian': 'Exquisite. I had that coming.', 'Tamsin': 'Oh! Oh no. Oh, well done!', 'Marisol': 'Ha! Right over the side!', 'Rook': 'Chat, do NOT clip that!',
           'Sahar': 'That will look very good in the sand.', 'Corvin': 'Yes, all right. I felt that.', 'Brann': 'Hah. It holds.', 'Kaito': 'HA! What a hit!',
           'Anja': 'One. That\'s one for you.', 'Odessa': 'And... down we go!', 'Ilsa': 'I did not predict that.', 'Bastian': 'There goes the roof.',
           'Ysolde': 'Quietly, now. There.', 'Magnus': 'That was not in the plans.', 'Nyx': 'Oh, you are expensive.', 'Celestine': 'That was wonderful. Truly.', 'Sigrun': 'Down! She\'s down! HA!'}
SRC = [('LEADER_' + n.upper(), n, 98, l, []) for n, l in WARDENS.items()] + [
    ('BROKER_MAREN', 'Maren', 62, 'Well, the dock pool just paid out on you.', []),
    ('RADICAL_DARO', 'Daro', 62, 'Burned right through. Ha!', []),
    ('LARCH', 'Larch', 62, 'Oh my. Oh, well done, well done.', []),
    # the Marshals: until 2026-12-26 their Glass Dunes sheets had four and the other two were added here. They fight the
    # Dunes with all six now (pbs/trainers.txt), so there is nothing to add.
    ('ASHKAAR_OFFICER', 'Ember-Marshal Kael', 0, 'Tch. Again.', []),
    ('ISENMAR_OFFICER', 'Flood-Marshal Yrsa', 0, 'Shields down. You have it.', [])]
LEVEL = {0: 95, 100: 96, 200: 90}
# Casual: untrained stats first (IV 20, EV 0, as on every Casual team of Acts IV-V), then as many levels down as it takes to win
# about 85% (tools/content/tune_casual.py FW_..., 2026-12-23). Six Pokemon and the same moves for everybody.
CASUAL = {'Dorian': 85, 'Tamsin': 81, 'Marisol': 83, 'Rook': 89, 'Brann': 88, 'Kaito': 89, 'Anja': 87, 'Odessa': 84, 'Ilsa': 88,
          'Ysolde': 89, 'Magnus': 78, 'Nyx': 87, 'Celestine': 87, 'Sigrun': 78, 'Maren': 85, 'Daro': 84, 'Larch': 82, 'Ember-Marshal Kael': 89}
# Built for the ring (2026-12-26). The rematch teams are for the Wardens' own rooms: some for two on two (Wide Guard, Rage Powder, a Helping
# Hand for nobody), some with a Seed the Prism Arena doesn't open (its own is the Magical Seed). A prepared team beat Corvin 67% of the time in
# the final, Ilsa 63, Rook 60, Brann 57 and Odessa 47, where most of them are under 15. Standard and Hard; Casual's levels were tuned to the old sets.
RING = {
    'Corvin': {'WEEZING': dict(Moves='STRANGESTEAM,SLUDGEBOMB,FIREBLAST,THUNDERBOLT', Ability='LEVITATE', Nature='MODEST', Item='EXPERTBELT'),
               # nobody else on it could hurt a Garchomp or a Magnezone
               'AMOONGUSS': dict(Species='NIDOKING', Moves='EARTHPOWER,ICEBEAM,SLUDGEWAVE,THUNDERBOLT', Ability='SHEERFORCE', Item='CHOICESCARF', Nature='TIMID'),
               'CROBAT': dict(Moves='BRAVEBIRD,CROSSPOISON,UTURN,TAUNT', Item='SHARPBEAK'),
               'DRAPION': dict(Moves='SWORDSDANCE,POISONJAB,KNOCKOFF,EARTHQUAKE'),
               'TOXAPEX': dict(Moves='SCALD,TOXIC,RECOVER,BANEFULBUNKER', Ability='REGENERATOR')},
    'Odessa': {'PELIPPER': dict(Moves='HURRICANE,HYDROPUMP,UTURN,ROOST', Ability='DRIZZLE', Item='DAMPROCK'),
               'NOIVERN': dict(Moves='HURRICANE,BOOMBURST,DRACOMETEOR,UTURN'),
               'PIDGEOT': dict(Moves='HURRICANE,HEATWAVE,UTURN,ROOST'),
               'ORICORIO': dict(Moves='REVELATIONDANCE,HURRICANE,CALMMIND,ROOST', Item='MAGICALSEED'),
               'KILOWATTREL': dict(Moves='THUNDER,HURRICANE,VOLTSWITCH,ROOST'),
               'CORVIKNIGHT': dict(Moves='BRAVEBIRD,BODYPRESS,IRONDEFENSE,ROOST')},
    'Ilsa': {'BRONZONG': dict(Moves='STEALTHROCK,TRICKROOM,KNELL,EXPLOSION'),
             'SLOWBRO': dict(Moves='PSYSHOCK,SCALD,ICEBEAM,SLACKOFF', Item='COLBURBERRY'),
             # one Tyranitar's Crunch went through five of them: the Gardevoir she won her own Gym with, and berries for the rest
             'GOTHITELLE': dict(Species='GARDEVOIR', Moves='HYPERVOICE,PSYSHOCK,MYSTICALFIRE,CALMMIND', Ability='TRACE', Item='GARDEVOIRITE', Nature='TIMID', EV='4,0,0,252,252,0'),
             'REUNICLUS': dict(Moves='PSYCHIC,FOCUSBLAST,SHADOWBALL,CALMMIND', Item='COLBURBERRY'),
             'HATTERENE': dict(Item='MAGICALSEED')},
    'Rook': {'HELIOLISK': dict(Item='MAGICALSEED', Moves='THUNDERBOLT,HYPERVOICE,GRASSKNOT,FOCUSBLAST'),
             'TOXTRICITY': dict(Moves='BOOMBURST,OVERDRIVE,SLUDGEBOMB,SHIFTGEAR'),
             'ROTOM': dict(Moves='HYDROPUMP,THUNDERBOLT,WILLOWISP,NASTYPLOT')},
    # everything he had went down to one Garchomp's Earthquake, half of it before it moved: a Mega that flies for the one that crawls, a
    # balloon, a suit of armour out of his own foundry, and the oven from the canteen, which floats
    'Brann': {'TORKOAL': dict(Species='ROTOM', Form=1, Moves='OVERHEAT,THUNDERBOLT,WILLOWISP,VOLTSWITCH', Ability='LEVITATE', Item='LEFTOVERS', Nature='MODEST'),
              'CAMERUPT': dict(Species='CHARIZARD', Moves='FLAMETHROWER,SOLARBEAM,DRAGONPULSE,FOCUSBLAST', Ability='SOLARPOWER', Item='CHARIZARDITEY', Nature='TIMID'),
              'CENTISKORCH': dict(Species='CERULEDGE', Moves='SWORDSDANCE,BITTERBLADE,SHADOWSNEAK,CLOSECOMBAT', Ability='FLASHFIRE', Item='FOCUSSASH', Nature='JOLLY'),
              'MAGMORTAR': dict(Item='AIRBALLOON', Moves='FLAMETHROWER,THUNDERBOLT,FOCUSBLAST,PSYCHIC'),
              'ARCANINE': dict(Moves='FLAREBLITZ,EXTREMESPEED,CLOSECOMBAT,PLAYROUGH', Item='SITRUSBERRY', Ability='INTIMIDATE'),
              'COALOSSAL': dict(Moves='STEALTHROCK,STONEEDGE,EARTHQUAKE,WILLOWISP', Item='FOCUSSASH')},
    'Ysolde': {'GENGAR': dict(Moves='SHADOWBALL,DAZZLINGGLEAM,SLUDGEBOMB,FOCUSBLAST', Item='GENGARITE'), 'SABLEYE': dict(Item='LEFTOVERS'),
               'CHANDELURE': dict(Moves='SHADOWBALL,FLAMETHROWER,ENERGYBALL,CALMMIND', Item='LIFEORB'),   # the ace has bars to spend: Specs held it to one move
               'DUSKNOIR': dict(Moves='SHADOWSNEAK,POLTERGEIST,EARTHQUAKE,ICEPUNCH', Nature='ADAMANT'), 
               'SPIRITOMB': dict(Species='MIMIKYU', Moves='SWORDSDANCE,PLAYROUGH,SHADOWCLAW,SHADOWSNEAK', Ability='DISGUISE', Item='LIFEORB', Nature='JOLLY')},
    'Sahar': {'HIPPOWDON': dict(Moves='EARTHQUAKE,STONEEDGE,SLACKOFF,STEALTHROCK'), 'GARCHOMP': dict(Moves='EARTHQUAKE,DRAGONCLAW,STONEEDGE,FIREFANG'), 'CLAYDOL': dict(Moves='EARTHPOWER,PSYCHIC,ICEBEAM,CALMMIND', Item='LEFTOVERS'),
              'GOLURK': dict(Moves='DYNAMICPUNCH,POLTERGEIST,EARTHQUAKE,STONEEDGE', Ability='NOGUARD', Item='LIFEORB', Nature='ADAMANT'),
              'KROOKODILE': dict(Moves='KNOCKOFF,EARTHQUAKE,STONEEDGE,FIREFANG', Item='CHOICESCARF')},
    # no ring in the story, so no Mega: a sun that hits back, and somebody who lives through the first Earthquake
    'Daro': {'TORKOAL': dict(Moves='STEALTHROCK,ERUPTION,SOLARBEAM,YAWN', Nature='QUIET', Item='SHUCABERRY'), 'CHANDELURE': dict(Item='FOCUSSASH'),
             'MAGMORTAR': dict(Item='AIRBALLOON', Moves='FLAMETHROWER,THUNDERBOLT,FOCUSBLAST,PSYCHIC'), 'HOUNDOOM': dict(Item='LIFEORB'),
             'SALAZZLE': dict(Moves='FLAMETHROWER,SLUDGEWAVE,DRAGONPULSE,NASTYPLOT')},
    'Kaito': {'HAWLUCHA': dict(Item='MAGICALSEED')},                  # it eats it on the way in, and Unburden does the rest
}
# Who comes out first and who comes out last, where the rematch's order isn't the ring's: the last one is the ace, with the bars. By the name in the sheet.
ORDER = {'Brann': ['COALOSSAL', 'ROTOM', 'CERULEDGE', 'MAGMORTAR', 'ARCANINE', 'CHARIZARD']}
# Their EVs are placed on Standard too: a prepared team won 63 to 100% of the first three rounds against these, and 0 to 53% against the rest.
TRAINED = {'Corvin', 'Ilsa', 'Brann', 'Bastian', 'Tamsin', 'Sahar', 'Ysolde', 'Nyx', 'Anja', 'Daro', 'Kaito', 'Odessa', 'Celestine', 'Dorian'}
# Four of them were easier on Hard: their Hard rematch is built for their own room. Theirs is the Standard six with the job below, a level up and with
# Hard's medicine (2026-12-27: Sahar 53% on Hard against 35, Ilsa 58/40, Corvin 47/28, Daro 43/35).
SAME = {'Corvin', 'Ilsa', 'Sahar', 'Daro'}
# Hard is roles (tools/audit/hard_roles.py). The Wardens' and marshals' Hard sheets have theirs; these three fight after the story with their
# Standard sets a level up, so the Festival's say what is different.
HARD = {'Corvin': {'TOXAPEX': 'SCALD,HAZE,RECOVER,BANEFULBUNKER'}, 'Odessa': {'NOIVERN': 'HURRICANE,BOOMBURST,DRACOMETEOR,TAUNT'},
        'Ysolde': {'DUSKNOIR': 'DISABLE,POLTERGEIST,EARTHQUAKE,ICEPUNCH'},
        'Ilsa': {'GARDEVOIR': 'HYPERVOICE,PSYSHOCK,MYSTICALFIRE,TAUNT'}, 'Sahar': {'CLAYDOL': 'EARTHPOWER,PSYCHIC,ICEBEAM,RAPIDSPIN'}, 'Brann': {'MAGMORTAR': 'FLAMETHROWER,THUNDERBOLT,FOCUSBLAST,CLEARSMOG'},
        'Maren': {'KROOKODILE': 'CRUNCH,EARTHQUAKE,TAUNT,FIREFANG'}, 'Larch': {'ROTOM': 'HYDROPUMP,VOLTSWITCH,WILLOWISP,THUNDERBOLT'},
        'Daro': {'SALAZZLE': 'FLAMETHROWER,SLUDGEWAVE,DRAGONPULSE,ENCORE'}}
SPREAD = {'ADAMANT': '4,252,0,252,0,0', 'JOLLY': '4,252,0,252,0,0', 'MODEST': '4,0,0,252,252,0', 'TIMID': '4,0,0,252,252,0', 'IMPISH': '252,4,252,0,0,0', 'BOLD': '252,0,252,0,0,4'}
PLACED = {'QUIET': '252,0,4,0,252,0', 'BRAVE': '252,252,4,0,0,0', 'CALM': '252,0,4,0,0,252', 'CAREFUL': '252,4,0,0,0,252', 'RELAXED': '252,0,252,0,0,4', 'SASSY': '252,0,4,0,0,252'}
text = open(P, encoding='utf-8').read()
body_free = text
if HEAD in text: body_free = text[:text.index(HEAD)] + text[text.index(TAIL) + len(TAIL):]


def level(nm, off): return CASUAL.get(nm, LEVEL[off]) if off == 200 else LEVEL[off]


def block(tt, nm, ver, lose, extra, off):
    def sheet(v):
        head = '[%s,%s%s]\n' % (tt, nm, ',%d' % v if v else '')
        src = body_free[body_free.index('\n' + head) + 1:]
        return src[:src.index('\n#---')].split('\n')[1:]
    src = sheet(ver + (100 if off == 100 else 0))          # Hard starts from their Hard team; Casual from the Standard six
    items = [l for l in src if l.startswith('Items = ')]
    if off == 100 and nm in SAME: src = sheet(ver)
    out = ['[%s,%s,%d]' % (tt, nm, 95 + off), 'LoseText = ' + lose]
    marshal = tt.endswith('_OFFICER')              # their Glass Dunes sheets carry their own items; the Festival's are below
    if items and off < 200 and not marshal: out.append(items[0] + (',FULLRESTORE' if nm in ('Daro', 'Maren', 'Larch') and off == 100 else ''))
    elif items and 'MEGARING' in items[0]: out.append('Items = MEGARING')
    mons, cur = [], None
    for l in src:
        m = re.match(r'Pokemon = (\w+),\d+', l)
        if m: cur = ['Pokemon = %s,%d' % (m.group(1), level(nm, off))] + (['    IV = 20', '    EV = 0'] if off == 200 else []); mons.append(cur)
        elif l.startswith('    ') and cur and not (off == 200 and re.match(r' +(IV|EV) = ', l)): cur.append(l)
    have = {m[0] for m in mons}
    new = [['Pokemon = %s,%d' % (sp, level(nm, off))] + (['    IV = 20', '    EV = 0'] if off == 200 else []) + ['    Moves = ' + mv, '    Ability = ' + ab, '    Item = ' + it, '    Nature = ' + na] for sp, mv, ab, it, na in extra]
    mons = [m for m in new if m[0] not in have] + mons       # the ace stays last
    if marshal and off < 200:                                # the marshals came off a battlefield: the Festival's training
        out.append('Items = FULLRESTORE' + (',FULLRESTORE' if off == 100 else ''))
        for m in mons:
            nature = next(l.split('= ')[1] for l in m if l.startswith('    Nature'))
            if not any(l.startswith('    IV') for l in m):         # Hard's sheets have theirs placed since 2026-12-27
                m += ['    IV = 31'] + (['    EV = ' + SPREAD[nature]] if off == 100 else [])
    assert len(mons) == 6, (tt, nm, off, len(mons))
    def put(sp, key, value):
        who = next(m for m in mons if re.match('Pokemon = %s,' % sp, m[0]))
        who[:] = ['    %s = %s' % (key, value) if l.startswith('    %s = ' % key) else l for l in who]
    if off < 200:
        for sp, d in RING.get(nm, {}).items():
            for key, value in d.items():
                if key not in ('Species', 'Form'): put(sp, key, value)
            if 'Species' in d:
                who = next(m for m in mons if re.match('Pokemon = %s,' % sp, m[0]))
                who[0] = who[0].replace(sp, d['Species'])
                who[:] = [l for l in who if not re.match(r' +(Name|Form) = ', l)]
                if 'Form' in d: who.insert(1, '    Form = %d' % d['Form'])
    if nm in TRAINED and (off == 0 or (off == 100 and nm in SAME)):
        for m in mons:
            nature = next(l.split('= ')[1] for l in m if l.startswith('    Nature'))
            m[:] = [l for l in m if not re.match(r' +(IV|EV) = ', l)] + ['    IV = 31', '    EV = ' + PLACED.get(nature, SPREAD.get(nature, '252,0,4,0,252,0'))]
    if off < 200 and nm in ORDER:
        mons.sort(key=lambda m: ORDER[nm].index(re.match(r'Pokemon = (\w+),', m[0])[1]))
    if off == 100:
        for sp, moves in HARD.get(nm, {}).items():
            put(sp, 'Moves', moves)
    return '\n'.join(out + [l for m in mons for l in m] + ['#-------------------------------'])


body = '\n'.join([HEAD, '#-------------------------------'] + [block(*w, o) for w in SRC for o in (0, 100, 200)] + [TAIL])
for tt, nm, *_ in SRC:
    for o in (95, 195, 295): assert '[%s,%s,%d]' % (tt, nm, o) not in body_free, (tt, o)
if HEAD in text: new = text[:text.index(HEAD)] + body + text[text.index(TAIL) + len(TAIL):]
elif LAST in text: new = text[:text.index(LAST)] + body + '\n' + text[text.index(LAST):]      # postgame_trainers.py's block stays the last one
else: new = text.rstrip('\n') + '\n' + body + '\n'
if '--check' in sys.argv:
    print('festival_web:', 'in step' if new == text else 'pbs/trainers.txt differs: run it without --check')
    sys.exit(new != text)
open(P, 'w', encoding='utf-8').write(new)
print('festival_web: %d teams written' % (3 * len(SRC)))
