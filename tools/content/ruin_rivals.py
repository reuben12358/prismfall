"""The Ruin route's own rival fights of Act IV, built for their fields (Claude, 2026-12-22).

  python3 -I tools/content/ruin_rivals.py [--check]        writes pbs/trainers.txt, Standard (v) and Hard (v+100)

A prepared team beat them 70-97% of the time (Juno in the Hollow Cathedral 97%), on the route that should be the hardest
in the game. They are fought on the Ruin route only, so the road to Orin doesn't change. Species, levels and words stay;
what changes is the plan: held items, EVs, IVs of 31, and moves for the field each is fought on. Casual (v+200) is left
as it was. Hard's own jobs: HARD, below.
"""
import os, re, sys

P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'pbs', 'trainers.txt')
FAST_S, FAST_P, WALL, BULK_P, BULK_S = '4,0,0,252,252,0', '4,252,0,252,0,0', '252,0,252,0,4,0', '252,252,0,0,4,0', '252,0,0,4,252,0'
FR = 'MEGARING,FULLRESTORE,FULLRESTORE'
# (type, name, version): (items or None, [(species, moves, ability, item, nature, EVs)] in the order they come out)
TEAMS = {
    # the Hollow Cathedral: Hyper Voice (Pixilate) x1.3 in the nave. Reuben, 2026-12-22: "dont ease trainers on ruin route"
    ('RIVAL_JUNO', 'Juno', 7): (FR, [
        ('WHIMSICOTT', 'ENCORE,MOONBLAST,TAILWIND,SHADOWBALL', 'PRANKSTER', 'FOCUSSASH', 'TIMID', FAST_S),
        ('SHIINOTIC', 'SPORE,STRENGTHSAP,MOONBLAST,GIGADRAIN', 'EFFECTSPORE', 'LEFTOVERS', 'BOLD', WALL),
        ('TSAREENA', 'POWERWHIP,HIGHJUMPKICK,PLAYROUGH,KNOCKOFF', 'QUEENLYMAJESTY', 'LIFEORB', 'JOLLY', FAST_P),
        ('SINISTCHA', 'MATCHAGOTCHA,SHADOWBALL,STRENGTHSAP,CALMMIND', 'HEATPROOF', 'LEFTOVERS', 'BOLD', WALL),
        ('LILLIGANT', 'QUIVERDANCE,PETALDANCE,SLEEPPOWDER,POLLENPUFF', 'OWNTEMPO', 'MAGICALSEED', 'TIMID', FAST_S),
        ('GARDEVOIR', 'HYPERVOICE,PSYSHOCK,MYSTICALFIRE,CALMMIND', 'TRACE', 'GARDEVOIRITE', 'TIMID', FAST_S)]),
    # the New Moon, two at a time: Tailwind and sand, then Dark at x1.5
    ('RIVAL_ROMAN', 'Roman', 5): (FR, [
        ('TYRANITAR', 'ROCKSLIDE,CRUNCH,LOWKICK,PROTECT', 'SANDSTREAM', 'TYRANITARITE', 'ADAMANT', BULK_P),
        ('ELECTIVIRE', 'WILDCHARGE,DARKESTLARIAT,CROSSCHOP,ICEPUNCH', 'MOTORDRIVE', 'EXPERTBELT', 'JOLLY', FAST_P),
        ('KINGAMBIT', 'KOWTOWCLEAVE,SUCKERPUNCH,IRONHEAD,SWORDSDANCE', 'SUPREMEOVERLORD', 'BLACKGLASSES', 'ADAMANT', BULK_P)]),
    ('RIVAL_TESSA', 'Tessa', 3): (None, [
        ('CORVIKNIGHT', 'TAILWIND,BRAVEBIRD,IRONHEAD,ROOST', 'MIRRORARMOR', 'LEFTOVERS', 'IMPISH', WALL),
        ('STOUTLAND', 'RETALIATE,CRUNCH,SUPERPOWER,PLAYROUGH', 'INTIMIDATE', 'CHOICEBAND', 'ADAMANT', FAST_P),
        ('AMPHAROS', 'THUNDERBOLT,DAZZLINGGLEAM,POWERGEM,VOLTSWITCH', 'STATIC', 'ASSAULTVEST', 'MODEST', BULK_S)]),
    # the New Moon again: snow for Beartic, a Skill Link Mega Heracross
    ('RIVAL_REID', 'Reid', 4): (FR, [
        ('LUXRAY', 'WILDCHARGE,CRUNCH,ICEFANG,PLAYROUGH', 'INTIMIDATE', 'EXPERTBELT', 'JOLLY', FAST_P),
        ('HERACROSS', 'PINMISSILE,ROCKBLAST,CLOSECOMBAT,PROTECT', 'GUTS', 'HERACRONITE', 'ADAMANT', BULK_P),
        ('STOUTLAND', 'RETALIATE,CRUNCH,PLAYROUGH,WILDCHARGE', 'INTIMIDATE', 'CHOICEBAND', 'ADAMANT', FAST_P)]),
    ('RIVAL_MILA', 'Mila', 2): (None, [
        ('FROSMOTH', 'SNOWSCAPE,BLIZZARD,AIRSLASH,QUIVERDANCE', 'ICESCALES', 'FOCUSSASH', 'TIMID', FAST_S),
        ('BEARTIC', 'ICICLECRASH,SUPERPOWER,AQUAJET,CRUNCH', 'SLUSHRUSH', 'LIFEORB', 'ADAMANT', FAST_P),
        ('SAWSBUCK', 'HORNLEECH,DOUBLEEDGE,THROATCHOP,SWORDSDANCE', 'SAPSIPPER', 'SILKSCARF', 'JOLLY', FAST_P)]),
    # the Eighteen Gates, on the mountain: Hyper Voice x1.2, and an orchard's Hydrapple for the Fire and Steel everybody brings
    ('RIVAL_JUNO', 'Juno', 8): (FR, [
        ('WHIMSICOTT', 'ENCORE,MOONBLAST,TAILWIND,SHADOWBALL', 'PRANKSTER', 'FOCUSSASH', 'TIMID', FAST_S),
        ('HYDRAPPLE=SHIINOTIC', 'NASTYPLOT,DRAGONPULSE,EARTHPOWER,GIGADRAIN', 'REGENERATOR', 'LEFTOVERS', 'BOLD', WALL),
        ('TSAREENA', 'POWERWHIP,HIGHJUMPKICK,KNOCKOFF,TRIPLEAXEL', 'QUEENLYMAJESTY', 'LIFEORB', 'JOLLY', FAST_P),
        ('SINISTCHA', 'MATCHAGOTCHA,SHADOWBALL,STRENGTHSAP,CALMMIND', 'HEATPROOF', 'LEFTOVERS', 'BOLD', WALL),
        ('LILLIGANT', 'QUIVERDANCE,PETALDANCE,SLEEPPOWDER,POLLENPUFF', 'OWNTEMPO', 'MAGICALSEED', 'TIMID', FAST_S),
        ('GARDEVOIR', 'HYPERVOICE,PSYSHOCK,MYSTICALFIRE,CALMMIND', 'TRACE', 'GARDEVOIRITE', 'TIMID', FAST_S)]),
    # Chapters 19-20, four and four ('X=Y': X at Y's level, beside it or in its place). The Gates: Shell Smash and Water Spout behind Isenmar's wall
    ('COMMANDER_HOLLIS', 'Hollis', 4): (FR, [
        ('ARCANINE', 'FLAREBLITZ,EXTREMESPEED,WILLOWISP,PROTECT', 'INTIMIDATE', 'SITRUSBERRY', 'ADAMANT', BULK_P),
        ('MAGNEZONE=EMPOLEON', 'THUNDERBOLT,FLASHCANNON,VOLTSWITCH,PROTECT', 'STURDY', 'CHOPLEBERRY', 'MODEST', BULK_S),
        ('EMPOLEON', 'HYDROPUMP,FLASHCANNON,ICEBEAM,GRASSKNOT', 'COMPETITIVE', 'LEFTOVERS', 'MODEST', BULK_S),
        ('METAGROSS', 'METEORMASH,KNOCKOFF,EARTHQUAKE,BULLETPUNCH', 'CLEARBODY', 'METAGROSSITE', 'ADAMANT', BULK_P)]),
    ('CAPTAIN_ASTRID', 'Astrid', 2): (None, [
        ('CLOYSTER', 'SHELLSMASH,ICICLESPEAR,ROCKBLAST,LIQUIDATION', 'SKILLLINK', 'WHITEHERB', 'JOLLY', FAST_P),
        ('AVALUGG', 'AVALANCHE,BODYPRESS,HEAVYSLAM,RECOVER', 'STURDY', 'LEFTOVERS', 'IMPISH', WALL),
        ('WALREIN=CLOYSTER', 'BLIZZARD,SURF,YAWN,PROTECT', 'THICKFAT', 'SITRUSBERRY', 'MODEST', BULK_S),
        ('WAILORD', 'WATERSPOUT,ICEBEAM,HYDROPUMP,HEAVYSLAM', 'WATERVEIL', 'CHOICESCARF', 'MODEST', FAST_S)]),
    # the Prism Arena: Decorate and Tailwind for the pair, Aurora Veil and Blizzard in a snow that doesn't stop
    ('RIVAL_TESSA', 'Tessa', 4): (FR.replace('MEGARING,', ''), [
        ('ALCREMIE=AMPHAROS', 'DECORATE,DAZZLINGGLEAM,MYSTICALFIRE,PROTECT', 'AROMAVEIL', 'LEFTOVERS', 'BOLD', WALL),
        ('AMPHAROS', 'THUNDERBOLT,DAZZLINGGLEAM,POWERGEM,VOLTSWITCH', 'STATIC', 'ASSAULTVEST', 'MODEST', BULK_S),
        ('STOUTLAND', 'RETALIATE,CRUNCH,SUPERPOWER,PLAYROUGH', 'INTIMIDATE', 'CHOICEBAND', 'ADAMANT', FAST_P),
        ('CORVIKNIGHT', 'TAILWIND,BRAVEBIRD,IRONHEAD,ROOST', 'MIRRORARMOR', 'LEFTOVERS', 'IMPISH', WALL)]),
    ('RIVAL_MILA', 'Mila', 4): ('MEGARING', [
        ('FROSMOTH', 'AURORAVEIL,BLIZZARD,AIRSLASH,QUIVERDANCE', 'ICESCALES', 'FOCUSSASH', 'TIMID', FAST_S),
        ('BEARTIC', 'ICICLECRASH,SUPERPOWER,AQUAJET,CRUNCH', 'SLUSHRUSH', 'LIFEORB', 'ADAMANT', FAST_P),
        ('SAWSBUCK=BEARTIC', 'HORNLEECH,DOUBLEEDGE,THROATCHOP,SWORDSDANCE', 'SAPSIPPER', 'SILKSCARF', 'JOLLY', FAST_P),
        ('ABOMASNOW', 'BLIZZARD,WOODHAMMER,ROCKSLIDE,ICESHARD', 'SNOWWARNING', 'ABOMASITE', 'QUIET', BULK_S)]),
    # Roman stands in front (Gliscor heals what it takes), Reid hits
    ('RIVAL_ROMAN', 'Roman', 6): (None, [
        ('GLISCOR', 'TAILWIND,HIGHHORSEPOWER,KNOCKOFF,PROTECT', 'POISONHEAL', 'TOXICORB', 'IMPISH', WALL),
        ('WEAVILE', 'ICICLECRASH,NIGHTSLASH,ICESHARD,LOWKICK', 'PRESSURE', 'FOCUSSASH', 'JOLLY', FAST_P),
        ('ELECTIVIRE=GLISCOR', 'WILDCHARGE,DARKESTLARIAT,CROSSCHOP,ICEPUNCH', 'MOTORDRIVE', 'EXPERTBELT', 'JOLLY', FAST_P),
        ('KINGAMBIT', 'KOWTOWCLEAVE,SUCKERPUNCH,IRONHEAD,SWORDSDANCE', 'SUPREMEOVERLORD', 'BLACKGLASSES', 'ADAMANT', BULK_P)]),
    ('RIVAL_REID', 'Reid', 6): (FR, [
        ('LUXRAY', 'WILDCHARGE,CRUNCH,ICEFANG,PLAYROUGH', 'INTIMIDATE', 'EXPERTBELT', 'JOLLY', FAST_P),
        ('FLOATZEL=LUXRAY', 'WAVECRASH,ICESPINNER,CRUNCH,AQUAJET', 'WATERVEIL', 'LIFEORB', 'JOLLY', FAST_P),
        ('STOUTLAND', 'RETALIATE,CRUNCH,PLAYROUGH,WILDCHARGE', 'INTIMIDATE', 'CHOICEBAND', 'ADAMANT', FAST_P),
        ('HERACROSS', 'PINMISSILE,ROCKBLAST,CLOSECOMBAT,PROTECT', 'GUTS', 'HERACRONITE', 'ADAMANT', BULK_P)]),
}
# Hard is roles, not numbers (Gemini, REVIEW 71.5): what each of them does on Hard that they don't on Standard.
# {fight: {species: ({move: the move in its place}, item or None)}}
HARD = {
    ('RIVAL_JUNO', 'Juno', 7): {'TSAREENA': ({'PLAYROUGH': 'RAPIDSPIN'}, None)},                  # her side of the nave stays clean, and she's faster for it
    ('RIVAL_JUNO', 'Juno', 8): {'TSAREENA': ({'TRIPLEAXEL': 'RAPIDSPIN'}, None)},
    ('RIVAL_ROMAN', 'Roman', 5): {'KINGAMBIT': ({'SWORDSDANCE': 'TAUNT'}, None)},                 # goaded into Sucker Punch
    ('RIVAL_ROMAN', 'Roman', 6): {'WEAVILE': ({'LOWKICK': 'TAUNT'}, None)},
    ('RIVAL_TESSA', 'Tessa', 3): {'CORVIKNIGHT': ({'IRONHEAD': 'TAUNT'}, None)},                  # Tailwind and Taunt: nobody else sets anything up
    ('RIVAL_TESSA', 'Tessa', 4): {'CORVIKNIGHT': ({'IRONHEAD': 'TAUNT'}, None)},
    ('RIVAL_MILA', 'Mila', 2): {'BEARTIC': ({'AQUAJET': 'TAUNT'}, None)},                         # first in the snow
    ('RIVAL_MILA', 'Mila', 4): {'BEARTIC': ({'AQUAJET': 'TAUNT'}, None)},
    ('RIVAL_REID', 'Reid', 4): {'LUXRAY': ({'PLAYROUGH': 'VOLTSWITCH'}, None)},                   # Intimidate, and out again
    ('RIVAL_REID', 'Reid', 6): {'LUXRAY': ({'PLAYROUGH': 'VOLTSWITCH'}, None), 'FLOATZEL': ({'ICESPINNER': 'FLIPTURN'}, None)},
    ('COMMANDER_HOLLIS', 'Hollis', 4): {'MAGNEZONE': ({'PROTECT': 'REFLECT'}, 'LIGHTCLAY')},      # he holds a line: a wall in front of whoever comes next
    ('CAPTAIN_ASTRID', 'Astrid', 2): {'AVALUGG': ({'HEAVYSLAM': 'RAPIDSPIN'}, None)},
}

text = open(P, encoding='utf-8').read()
new = text
for (tt, nm, v), (items, team) in TEAMS.items():
    for ver in (v, v + 100):
        head = '[%s,%s,%d]\n' % (tt, nm, ver)
        i = new.index(head)
        j = new.index('\n#---', i) if '\n#---' in new[i:] else len(new)
        k = new.find('\n[', i + 1)
        j = min(x for x in (j, k) if x > 0)
        old = new[i:j]
        lose = re.search(r'^LoseText = .*$', old, re.M).group(0)
        have = re.search(r'^Items = .*$', old, re.M)
        level = {m.group(1): (m.group(2), re.search(r'^ *Form = \d+$', m.group(3), re.M))
                 for m in re.finditer(r'^Pokemon = (\w+),(\d+)\n((?:    .*\n?)*)', old + '\n', re.M)}
        for t in team:                       # 'X=Y': a new Pokemon, at Y's level (it has its own once written)
            sp, _, like = t[0].partition('=')
            if like: level.setdefault(sp, (level[like if like in level else sp][0], None))
        assert {t[0].partition('=')[0] for t in team} <= set(level), (head, level)
        out = [head.strip(), lose]
        if items or have: out.append('Items = ' + items if items else have.group(0))
        for sp, moves, ab, item, nat, ev in team:
            sp = sp.partition('=')[0]
            swap, holds = HARD.get((tt, nm, v), {}).get(sp, ({}, None)) if ver == v + 100 else ({}, None)
            assert set(swap) <= set(moves.split(',')), (tt, nm, v, sp, swap)
            moves, item = ','.join(swap.get(m, m) for m in moves.split(',')), holds or item
            out.append('Pokemon = %s,%s' % (sp, level[sp][0]))
            if level[sp][1]: out.append(level[sp][1].group(0))
            out += ['    Moves = ' + moves, '    Ability = ' + ab, '    Item = ' + item, '    Nature = ' + nat,
                    '    IV = 31', '    EV = ' + ev]
        new = new[:i] + '\n'.join(out) + new[j:]
# Casual keeps as many Pokemon as Standard ("the casual mode for boss fights should still have full teams"): the ones the
# teams above gained, gently
for (tt, nm, v), (items, team) in TEAMS.items():
    head = '[%s,%s,%d]\n' % (tt, nm, v + 200)
    if head not in new: continue
    for sp, moves, ab, item, nat, ev in team:
        sp, _, like = sp.partition('=')
        i = new.index(head); j = new.index('\n#---', i)
        old = new[i:j]
        if not like or 'Pokemon = %s,' % sp in old or old.count('Pokemon = ') >= len(team): continue
        m = re.search(r'^Pokemon = %s,(\d+)\n(?:    .*\n?)*' % like, old + '\n', re.M)
        add = '\n'.join(['Pokemon = %s,%s' % (sp, m.group(1)), '    Moves = ' + moves, '    Ability = ' + ab, '    Item = SITRUSBERRY',
                         '    Nature = HARDY', '    IV = 10', '    EV = 0'])
        at = i + m.start()
        new = new[:at] + add + '\n' + new[at:]
if '--check' in sys.argv:
    print('ruin_rivals:', 'in step' if new == text else 'pbs/trainers.txt differs: run it without --check')
    sys.exit(new != text)
open(P, 'w', encoding='utf-8').write(new)
print('ruin_rivals: %d teams written' % (2 * len(TEAMS)))
