"""Vex on the Ruin route, Chapter 16: he has the Dread Plate and a boat (Claude, 2026-12-23; story_zzz_ruin_endings.py).

  python3 -I tools/content/ruin_vex.py [--check]        writes FIXER_VEX "Vex" 6 / 106 / 206 at the end of pbs/trainers.txt

His own crew, at the levels of his last stand on the road to Orin (version 5), built for the New Moon (Dark x1.5) and for a
thief: his rule (Bosses 134) takes what yours are holding, so what's left is your moves. Casual fights them gently.
"""
import os, sys

P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'pbs', 'trainers.txt')
HEAD, TAIL = '#--- Vex on the Ruin route (tools/content/ruin_vex.py) ---', '#--- end: Vex on the Ruin route ---'
FAST_P, BULK_P = '4,252,0,252,0,0', '252,252,0,0,4,0'
TEAM = [
    ('LIEPARD', 84, 'FAKEOUT,ENCORE,KNOCKOFF,UTURN', 'PRANKSTER', 'FOCUSSASH', 'JOLLY', FAST_P),
    ('KROOKODILE', 85, 'EARTHQUAKE,CRUNCH,STONEEDGE,GUNKSHOT', 'INTIMIDATE', 'LIFEORB', 'JOLLY', FAST_P),
    ('SKUNTANK', 85, 'POISONJAB,SUCKERPUNCH,PLAYROUGH,FIREBLAST', 'AFTERMATH', 'SITRUSBERRY', 'ADAMANT', BULK_P),
    ('DRAPION', 86, 'SWORDSDANCE,NIGHTSLASH,POISONJAB,EARTHQUAKE', 'SNIPER', 'SCOPELENS', 'JOLLY', FAST_P),
    ('HONCHKROW', 86, 'BRAVEBIRD,SUCKERPUNCH,HEATWAVE,ROOST', 'MOXIE', 'LIFEORB', 'ADAMANT', FAST_P),
    ('OBSTAGOON', 87, 'OBSTRUCT,FACADE,KNOCKOFF,CLOSECOMBAT', 'GUTS', 'FLAMEORB', 'ADAMANT', BULK_P),
]


def block(off):
    out = ['[FIXER_VEX,Vex,%d]' % (6 + off), "LoseText = Okay! Okay. Take it. Take it!"]
    if off < 200: out.append('Items = FULLRESTORE,FULLRESTORE')
    for sp, lv, moves, ab, item, nat, ev in TEAM:
        out += ['Pokemon = %s,%d' % (sp, lv - 2 if off == 200 else lv + 1 if off == 100 else lv), '    Moves = ' + moves, '    Ability = ' + ab,
                '    Item = ' + item, '    Nature = ' + nat, '    IV = %d' % (8 if off == 200 else 31), '    EV = ' + ('0' if off == 200 else ev)]
    return '\n'.join(out + ['#-------------------------------'])


body = '\n'.join([HEAD, '#-------------------------------'] + [block(o) for o in (0, 100, 200)] + [TAIL])
text = open(P, encoding='utf-8').read()
if HEAD in text:
    i, j = text.index(HEAD), text.index(TAIL) + len(TAIL)
    new = text[:i] + body + text[j:]
else:
    for o in (6, 106, 206): assert '[FIXER_VEX,Vex,%d]' % o not in text
    new = text.rstrip('\n') + '\n' + body + '\n'
if '--check' in sys.argv:
    print('ruin_vex:', 'in step' if new == text else 'pbs/trainers.txt differs: run it without --check')
    sys.exit(new != text)
open(P, 'w', encoding='utf-8').write(new)
print('ruin_vex: 3 teams written')
