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
SPREAD = {'ADAMANT': '4,252,0,252,0,0', 'JOLLY': '4,252,0,252,0,0', 'MODEST': '4,0,0,252,252,0', 'TIMID': '4,0,0,252,252,0', 'IMPISH': '252,4,252,0,0,0', 'BOLD': '252,0,252,0,0,4'}
text = open(P, encoding='utf-8').read()
body_free = text
if HEAD in text: body_free = text[:text.index(HEAD)] + text[text.index(TAIL) + len(TAIL):]


def level(nm, off): return CASUAL.get(nm, LEVEL[off]) if off == 200 else LEVEL[off]


def block(tt, nm, ver, lose, extra, off):
    v = ver + (100 if off == 100 else 0)          # Hard starts from their Hard team; Casual from the Standard six
    head = '[%s,%s%s]\n' % (tt, nm, ',%d' % v if v else '')
    src = body_free[body_free.index('\n' + head) + 1:]
    src = src[:src.index('\n#---')].split('\n')[1:]
    items = [l for l in src if l.startswith('Items = ')]
    out = ['[%s,%s,%d]' % (tt, nm, 95 + off), 'LoseText = ' + lose]
    marshal = tt.endswith('_OFFICER')              # their Glass Dunes sheets carry their own items; the Festival's are below
    if items and off < 200 and not marshal: out.append(items[0])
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
        out.append('Items = FULLRESTORE')
        for m in mons:
            nature = next(l.split('= ')[1] for l in m if l.startswith('    Nature'))
            if not any(l.startswith('    IV') for l in m):         # Hard's sheets have theirs placed since 2026-12-27
                m += ['    IV = 31'] + (['    EV = ' + SPREAD[nature]] if off == 100 else [])
    assert len(mons) == 6, (tt, nm, off, len(mons))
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
