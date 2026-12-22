"""The early fights with later characters: their teams (Claude, 2026-12-22; design/EARLY_FACES.md).

  python3 -I tools/content/early_faces.py [--check]        writes pbs/trainers.txt: Standard (5), Hard (105), Casual (205)

Reuben, 2026-12-22: "what are your thoughts on 'later characters' cameo-ing early? ... making these characters use lesser
pokemon (ex: solaris on the mountain in reborn) or we can nerf their teams (like saki's-tag fight in chapter 8 when her
gym is much much later) / these are ideas, dont do them as in, draw upon them for inspiration".
The one to fear brings one Pokemon; the one to like brings the wrong team; and the story has a reason for it. Each team is
what that Warden's gym team was before (Togepi, Eevee), or the part of it that could be here (one dragon).
"""
import os, re, sys

P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'pbs', 'trainers.txt')
V = 5
P_FAST, S_FAST, WALL, P_BULK, S_BULK = '4,252,0,252,0,0', '4,0,0,252,252,0', '252,0,252,0,4,0', '252,252,0,0,4,0', '252,0,0,4,252,0'
HEAD = '# The early fights with later characters (tools/content/early_faces.py writes these; design/EARLY_FACES.md)'
TAIL = '# end of the early fights'
# (type, name): (lose text, [(species, level, form, moves, ability, item, nature, Hard EVs)])
TEAMS = [
    # Ch3, the Gullcry cliffs (cap 35): one dragon, far over your level
    ('LEADER_SIGRUN', 'Sigrun', '...She\'ll sulk about that all the way north.', [
        ('SALAMENCE', 50, None, 'DRAGONCLAW,CRUNCH,EARTHQUAKE,DRAGONDANCE', 'MOXIE', 'SITRUSBERRY', 'ADAMANT', P_FAST)]),
    # Ch5, Duneholt's bazaar (cap 44): lake ice in a desert, the whole sled of it. They melt (Trials 020), so they hit first and hard
    ('LEADER_ANJA', 'Anja', 'Buy the ice or don\'t. It won\'t keep.', [
        ('NINETALES', 47, 1, 'FREEZEDRY,DAZZLINGGLEAM,HYPNOSIS,NASTYPLOT', 'SNOWCLOAK', 'WIDELENS', 'TIMID', S_FAST),
        ('GLALIE', 47, None, 'FREEZEDRY,CRUNCH,ICESHARD,EXPLOSION', 'INNERFOCUS', 'FOCUSSASH', 'HASTY', P_FAST),
        ('FROSLASS', 47, None, 'ICEBEAM,SHADOWBALL,WILLOWISP,DESTINYBOND', 'CURSEDBODY', 'EXPERTBELT', 'TIMID', S_FAST),
        ('CLOYSTER', 47, None, 'SHELLSMASH,ICICLESPEAR,RAZORSHELL,ICESHARD', 'SKILLLINK', 'WHITEHERB', 'ADAMANT', P_FAST),
        ('BEARTIC', 48, None, 'ICICLECRASH,CLOSECOMBAT,AQUAJET,ROCKSLIDE', 'SWIFTSWIM', 'LIFEORB', 'ADAMANT', P_FAST),
        ('PILOSWINE', 50, None, 'EARTHQUAKE,ICICLECRASH,ICESHARD,ROCKSLIDE', 'THICKFAT', 'EVIOLITE', 'ADAMANT', P_BULK)]),
    # Ch6, Mirefen with the lamps out (cap 48): Nyx, never named. Every Pokemon of hers is "???"
    ('SOMEBODY', 'in the Dark', '...You looked around instead of up.', [
        ('SNEASEL', 50, None, 'FAKEOUT,KNOCKOFF,ICESHARD,ICICLECRASH', 'INNERFOCUS', 'EVIOLITE', 'JOLLY', P_FAST),
        ('ZOROARK', 51, None, 'NIGHTDAZE,FLAMETHROWER,SLUDGEBOMB,NASTYPLOT', 'ILLUSION', 'LIFEORB', 'TIMID', S_FAST),
        ('MURKROW', 50, None, 'TAILWIND,FOULPLAY,THUNDERWAVE,ROOST', 'PRANKSTER', 'EVIOLITE', 'IMPISH', WALL),
        ('ABSOL', 51, None, 'KNOCKOFF,SUCKERPUNCH,PLAYROUGH,SWORDSDANCE', 'SUPERLUCK', 'SCOPELENS', 'JOLLY', P_FAST),
        ('UMBREON', 52, None, 'FOULPLAY,YAWN,MOONLIGHT,PROTECT', 'SYNCHRONIZE', 'LEFTOVERS', 'CALM', WALL)]),
    # Ch8, Ironreach (cap 55), a tag with Kaito beside you: half-built machines and old rocks
    ('LEADER_MAGNUS', 'Magnus', 'Prototype. It was a prototype.', [
        ('KLANG', 57, None, 'SHIFTGEAR,GEARGRIND,WILDCHARGE,PROTECT', 'CLEARBODY', 'EVIOLITE', 'ADAMANT', P_BULK),
        ('PAWNIARD', 57, None, 'IRONHEAD,NIGHTSLASH,SUCKERPUNCH,SWORDSDANCE', 'DEFIANT', 'EVIOLITE', 'ADAMANT', P_BULK),
        ('FERROSEED', 57, None, 'LEECHSEED,GYROBALL,THUNDERWAVE,PROTECT', 'IRONBARBS', 'EVIOLITE', 'RELAXED', WALL),
        ('METANG', 60, None, 'METEORMASH,ZENHEADBUTT,BULLETPUNCH,ROCKSLIDE', 'CLEARBODY', 'EVIOLITE', 'ADAMANT', P_BULK)]),
    ('LEADER_BASTIAN', 'Bastian', 'Hah! Half my good ear, that was worth.', [
        ('CARBINK', 57, None, 'STEALTHROCK,MOONBLAST,POWERGEM,REFLECT', 'STURDY', 'LEFTOVERS', 'BOLD', WALL),
        ('BOLDORE', 57, None, 'ROCKSLIDE,EARTHPOWER,EXPLOSION,SANDSTORM', 'STURDY', 'EVIOLITE', 'BRAVE', P_BULK),
        ('AMAURA', 57, None, 'BLIZZARD,ANCIENTPOWER,THUNDERWAVE,EARTHPOWER', 'SNOWWARNING', 'EVIOLITE', 'MODEST', S_BULK),
        ('RHYDON', 60, None, 'ROCKSLIDE,HIGHHORSEPOWER,MEGAHORN,PROTECT', 'LIGHTNINGROD', 'EVIOLITE', 'ADAMANT', P_BULK)]),
    ('LEADER_KAITO', 'Kaito', 'Good. We learned something.', [
        ('PAWMOT', 53, None, 'WILDCHARGE,CLOSECOMBAT,ICEPUNCH,MACHPUNCH', 'IRONFIST', 'LIFEORB', 'JOLLY', P_FAST),
        ('PRIMEAPE', 53, None, 'CLOSECOMBAT,RAGEFIST,ICEPUNCH,UTURN', 'DEFIANT', 'EVIOLITE', 'JOLLY', P_FAST),
        ('BLAZIKEN', 54, None, 'FLAREBLITZ,CLOSECOMBAT,PROTECT,STONEEDGE', 'SPEEDBOOST', 'LIFEORB', 'ADAMANT', P_FAST)]),
    # Ch10, Rimeholt's sled market (cap 63): a story for the children. The Togepi and the Eevee grow up by Gym 17
    ('LEADER_CELESTINE', 'Celestine', '...And they all went home. That\'s where we stop tonight.', [
        ('TINKATINK', 67, None, 'KNOCKOFF,PLAYROUGH,THUNDERWAVE,ENCORE', 'MOLDBREAKER', 'EVIOLITE', 'ADAMANT', P_BULK),
        ('MILCERY', 67, None, 'ACIDARMOR,DAZZLINGGLEAM,RECOVER,ENTRAINMENT', 'SWEETVEIL', 'EVIOLITE', 'BOLD', WALL),
        ('CLEFFA', 67, None, 'ENCORE,THUNDERWAVE,DAZZLINGGLEAM,PSYSHOCK', 'MAGICGUARD', 'EVIOLITE', 'BOLD', WALL),
        ('EEVEE', 69, None, 'LASTRESORT,DOUBLEEDGE,QUICKATTACK,YAWN', 'ADAPTABILITY', 'SILKSCARF', 'JOLLY', P_FAST),
        ('TOGEPI', 70, None, 'NASTYPLOT,DAZZLINGGLEAM,METRONOME,SOFTBOILED', 'SERENEGRACE', 'EVIOLITE', 'BOLD', WALL)]),
    # Ch11, Skyreach's bridge ward (cap 67): the ten-percent dog, whose cells pull back together twice, and he stops it
    # himself (Trials 020). A chapter later
    # Orin's Dampener takes it apart in front of you
    ('CHAMPION_HARLAN', 'Harlan', 'That\'s enough. Good dog.', [
        ('ZYGARDE', 85, 1, 'THOUSANDARROWS,CRUNCH,STONEEDGE,DRAGONDANCE', 'AURABREAK', 'YACHEBERRY', 'JOLLY', P_FAST)]),
]


def block(tt, nm, lose, team, off):
    out = ['[%s,%s,%d]' % (tt, nm, V + off)]
    out.append('LoseText = ' + lose)
    for sp, lv, form, moves, ab, item, nat, ev in team:
        out.append('Pokemon = %s,%d' % (sp, lv - 4 if off == 200 else lv + 1 if off == 100 else lv))
        if tt == 'SOMEBODY': out.append('    Name = ???')
        if form is not None: out.append('    Form = %d' % form)
        out += ['    Moves = ' + moves, '    Ability = ' + ab, '    Item = ' + item, '    Nature = ' + nat,
                '    IV = %d' % {0: 24, 100: 31, 200: 8}[off]]
        if off == 100: out.append('    EV = ' + ev)
        if off == 200: out.append('    EV = 0')
    return '\n'.join(out + ['#-------------------------------'])


body = '\n'.join([HEAD, '#-------------------------------'] + [block(tt, nm, lose, team, off) for tt, nm, lose, team in TEAMS for off in (0, 100, 200)] + [TAIL])
text = open(P, encoding='utf-8').read()
if HEAD in text:
    i, j = text.index(HEAD), text.index(TAIL) + len(TAIL)
    new = text[:i] + body + text[j:]
else:
    for tt, nm, _l, _t in TEAMS:                     # these numbers belong to nobody else
        for off in (0, 100, 200): assert '[%s,%s,%d]' % (tt, nm, V + off) not in text, (tt, V + off)
    new = text.rstrip('\n') + '\n' + body + '\n'
if '--check' in sys.argv:
    print('early_faces:', 'in step' if new == text else 'pbs/trainers.txt differs: run it without --check')
    sys.exit(new != text)
open(P, 'w', encoding='utf-8').write(new)
print('early_faces: %d teams written' % (3 * len(TEAMS)))
