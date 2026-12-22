"""Everybody the Festival's web can send who had no team at its level (Claude, 2026-12-23; plugins/Prismfall Core/082-084).

  python3 -I tools/content/festival_web.py [--check]      writes version 95 / 195 / 295 of each at the end of pbs/trainers.txt

The Wardens bring the six of their rematch (version 98), Maren, Daro and Larch the six they fight with after the story (62), and
the two marshals the four they had on the Glass Dunes with two more. Levels are the Festival's: 95 on Standard, 96 on Hard, 90
on Casual, all six on every difficulty. What each says on losing is short: their scene (084) does the talking.
"""
import os, re, sys

P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'pbs', 'trainers.txt')
HEAD, TAIL = '#--- The Festival web (tools/content/festival_web.py) ---', '#--- end: the Festival web ---'
WARDENS = {'Dorian': 'Exquisite. I had that coming.', 'Tamsin': 'Oh! Oh no. Oh, well done!', 'Marisol': 'Ha! Right over the side!', 'Rook': 'There go my nine coins!',
           'Sahar': 'That will look very good in the sand.', 'Corvin': 'Yes, all right. I felt that.', 'Brann': 'Hah. It holds.', 'Kaito': 'HA! What a hit!',
           'Anja': 'One. That\'s one for you.', 'Odessa': 'And... down we go!', 'Ilsa': 'I did not predict that.', 'Bastian': 'There goes the roof.',
           'Ysolde': 'Quietly, now. There.', 'Magnus': 'That was not in the plans.', 'Nyx': 'Oh, you are expensive.', 'Celestine': 'That was wonderful. Truly.', 'Sigrun': 'Down! She\'s down! HA!'}
SRC = [('LEADER_' + n.upper(), n, 98, l, []) for n, l in WARDENS.items()] + [
    ('BROKER_MAREN', 'Maren', 62, 'Well, the dock pool just paid out on you.', []),
    ('RADICAL_DARO', 'Daro', 62, 'Burned right through. Ha!', []),
    ('LARCH', 'Larch', 62, 'Oh my. Oh, well done, well done.', []),
    ('ASHKAAR_OFFICER', 'Ember-Marshal Kael', 0, 'Tch. Again.', [
        ('PYROAR', 'HYPERVOICE,FLAMETHROWER,DARKPULSE,WILLOWISP', 'MOXIE', 'LIFEORB', 'TIMID'), ('CHARIZARD', 'FLAMETHROWER,AIRSLASH,DRAGONPULSE,FOCUSBLAST', 'BLAZE', 'EXPERTBELT', 'TIMID')]),
    ('ISENMAR_OFFICER', 'Flood-Marshal Yrsa', 0, 'Shields down. You have it.', [
        ('LAPRAS', 'FREEZEDRY,SURF,THUNDERBOLT,ICESHARD', 'WATERABSORB', 'LEFTOVERS', 'MODEST'), ('LUDICOLO', 'GIGADRAIN,HYDROPUMP,ICEBEAM,FAKEOUT', 'SWIFTSWIM', 'ASSAULTVEST', 'MODEST')])]
LEVEL = {0: 95, 100: 96, 200: 90}
text = open(P, encoding='utf-8').read()
body_free = text
if HEAD in text: body_free = text[:text.index(HEAD)] + text[text.index(TAIL) + len(TAIL):]


def block(tt, nm, ver, lose, extra, off):
    v = ver + (100 if off == 100 else 0)          # Hard starts from their Hard team; Casual from the Standard six
    head = '[%s,%s%s]\n' % (tt, nm, ',%d' % v if v else '')
    src = body_free[body_free.index('\n' + head) + 1:]
    src = src[:src.index('\n#---')].split('\n')[1:]
    items = [l for l in src if l.startswith('Items = ')]
    out = ['[%s,%s,%d]' % (tt, nm, 95 + off), 'LoseText = ' + lose]
    if items and off < 200: out.append(items[0])
    elif items and 'MEGARING' in items[0]: out.append('Items = MEGARING')
    mons, cur = [], None
    for l in src:
        m = re.match(r'Pokemon = (\w+),\d+', l)
        if m: cur = ['Pokemon = %s,%d' % (m.group(1), LEVEL[off])]; mons.append(cur)
        elif l.startswith('    ') and cur and not (off == 200 and re.match(r' +(IV|EV) = ', l)): cur.append(l)
    have = {m[0] for m in mons}
    new = [['Pokemon = %s,%d' % (sp, LEVEL[off]), '    Moves = ' + mv, '    Ability = ' + ab, '    Item = ' + it, '    Nature = ' + na] for sp, mv, ab, it, na in extra]
    mons = [m for m in new if m[0] not in have] + mons       # the ace stays last
    assert len(mons) == 6, (tt, nm, off, len(mons))
    return '\n'.join(out + [l for m in mons for l in m] + ['#-------------------------------'])


body = '\n'.join([HEAD, '#-------------------------------'] + [block(*w, o) for w in SRC for o in (0, 100, 200)] + [TAIL])
if HEAD in text: new = text[:text.index(HEAD)] + body + text[text.index(TAIL) + len(TAIL):]
else:
    for tt, nm, *_ in SRC:
        for o in (95, 195, 295): assert '[%s,%s,%d]' % (tt, nm, o) not in text, (tt, o)
    new = text.rstrip('\n') + '\n' + body + '\n'
if '--check' in sys.argv:
    print('festival_web:', 'in step' if new == text else 'pbs/trainers.txt differs: run it without --check')
    sys.exit(new != text)
open(P, 'w', encoding='utf-8').write(new)
print('festival_web: %d teams written' % (3 * len(SRC)))
