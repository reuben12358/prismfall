"""A friend says back to you who you are turning into, before Chapter 12 decides anything (PF-50; REVIEW 71.3).

Nothing between Chapter 1 and the Festival told the player what the decisions were adding up to. Two places can now, each a line or
two from whoever is beside you, picked by `Prismfall::Beliefs.leaning` (Core 085):

    after Chapter 4   Lumen, the morning after (180). Tessa, once Orin's lamps are lit and before she says where the road goes.
                      Three answers given: 67% of histories lean somewhere.
    after Chapter 8   the Rootdeep, after Rook's call (680). Tessa again, beside you, before Juno's name comes up.
                      Five answers given: 85%.

THE LINES ARE GEMINI'S. LINES below: `people`, `sums` and `land` for somebody who is leaning, `level` for somebody who isn't.
A list left empty is a player who hears nothing, and with all four empty the scene is exactly what it was. Say what the player DOES;
never name the three. 95 characters (tools/audit/line_length.py). Then:

    cd mapgen && python3 -I layouts/story_zzz_drift.py && python3 -I build.py 180 680 --no-preview
    python3 -I layouts/story_zzz_drift.py --selftest      stand-in words, nothing written: does it still fit the scenes?
    python3 -I layouts/story_zzz_drift.py --built         exit 1 if a compiled map hasn't got them: from the day they were written (2026-12-27) until
                                                          the 28th the Rootdeep's never reached the game, because who_you_become writes that scene again after this

It has to run after anything that rewrites those two scenes. story_reboot_ch4 comes before it by name; story_zzz_who_you_become doesn't, so that one runs it.
"""
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, IF  # noqa: F401  (for LINES)
from story_reboot_ch13 import TURN
from story_zzz_early_faces import spec_of

# Gemini's (PROPOSAL 2026-12-28, section 1, over SCRIPTBOOK A.1). Every line has to be true of everybody who can hear it: `land` after Chapter 4 is always
# both the docks and the woods. After Chapter 8 `people` and `sums` are still the scriptbook's: the new ones have Tessa answer something Rook said about
# you on the phone, and he doesn't say it (nor would he, in most of those stories: Mirefen's barges came home to Lumen empty). They're waiting for his line.
# Mila's four are the ones of REVIEW 94: she used to cheer for you, and now she minds. Two places changed so they're true of everybody who hears them: you can lean
# towards people without having held the square (the moths are enough), and nobody has heard of Hollis before Chapter 8.
YOU = lambda d: TURN('player', d)
MILA_IN = [YOU('right'), TURN('RB Mila (morning)', 'left')]                 # she's on your other side
LINES = {
    'after Chapter 4': {
        'people': [P('TESSA', 'neutral', "Someone's pinned in front of you, and you dive straight in. Doesn't matter who slips out."),
                   *MILA_IN, IF('pf_chose?(:ch4_lumen_split, :hold_square)',
                                [P('MILA', 'angry', "Glad you held that square, \\PN. Stop diving under falling beams like we have spares!")],
                                [P('MILA', 'angry', "Glad you're in one piece, \\PN. Stop diving under falling beams like we have spares!")]), YOU('left')],
        'sums': [P('TESSA', 'deadpan', "You didn't blink once back there. Proof first, clean cut, swallow the mess after."),
                 *MILA_IN, P('MILA', 'sad', "Roman would clap for that. Just promise me you won't leave Frostwick off the math."), YOU('left')],
        'land': [P('TESSA', 'deadpan', "Docks, woods, both times you kicked the lock off and told the locals to hold their own turf."),
                 *MILA_IN, P('MILA', 'serious', "Gutsy, kicking Crownhaven's locks off. Just know they take that out on the towns, not you."), YOU('left')],
        'level': [P('TESSA', 'neutral', "Still can't pin you down. Half reckless sprint, half cold ledger."),
                  *MILA_IN, P('MILA', 'angry', "Honestly, \\PN? Half reckless, half cold. I can't tell who shows up if Frostwick calls!"), YOU('left')],
    },
    'after Chapter 8': {
        'people': [P('TESSA', 'neutral', "Eight towns in, and you still go to whoever's right in front of you. Nearly every time."),
                   N('Tessa', "Gets harder to catch everybody once the boots march. Don't snap your own spine doing it.")],
        'sums': [P('TESSA', 'deadpan', "You keep cutting the deal that wins, and you swallow the fallout. Cold math, steady hands."),
                 N('Tessa', "Scares me how close that looks to Orin's desk. Don't start sounding like him up ahead.")],
        'land': [P('TESSA', 'deadpan', "You keep burning the Directorate's scripts and daring every town to stand on its own spine."),
                 N('Tessa', "Guts for days, \\PN. Just remember, Hollis brings columns when a town says no.")],      # "armored columns": nobody has any here
        'level': [P('TESSA', 'neutral', "Eight badges in, and Rook's chat still can't agree if you're a hero or a mercenary."),
                  N('Tessa', "Good. Keep Hollis guessing till we reach Verdance's bridge.")],
    },
}
# where: (map, event, its layer's tag, the line it goes in front of)
WHERE = {
    'after Chapter 4': (180, 'RB Morning after', "Next road west leads to Duneholt"),
    'after Chapter 8': (680, 'RB Mandate Call', "Juno just stepped into Verdance's mantle"),
}
ASK = 'Prismfall::Beliefs.leaning'


def drift(said):
    if not any(said.values()): return []
    out = list(said['level'])
    for who in ('land', 'sums', 'people'): out = [IF('%s == :%s' % (ASK, who), list(said[who]), out)]
    return out


def put(cmds, words, new, hits):
    out = []
    for c in cmds:
        if isinstance(c, dict):
            if str(c.get('if', '')).startswith(ASK): continue                      # ours, from last time
            c = dict(c, **{k: put(c[k], words, new, hits) for k in ('then', 'else') if isinstance(c.get(k), list)})
        elif isinstance(c, str) and words in c:
            out += new; hits.append(c)
        out.append(c)
    return out


def words(said): return [c for c in said if isinstance(c, str)]


def built(lines=LINES):
    """what the compiled maps are missing: they're what gets played"""
    gone = []
    for when, (mid, _name, _w) in WHERE.items():
        data = open(os.path.join(SL.HERE, os.pardir, 'maps_out', 'Data', 'Map%03d.rxdata' % mid), 'rb').read()
        gone += ['%s (%d): %s' % (when, mid, t) for said in lines[when].values() for t in words(said) if t.split(': ', 1)[1].encode('utf-8') not in data]
    return gone


def main(lines=LINES, write=True):
    done = []
    for when, (mid, name, words) in WHERE.items():
        path = os.path.join(SL.HERE, 'specs', spec_of(mid))
        doc = next(d for d in yaml.safe_load_all(open(path, encoding='utf-8')) if d and d.get('id') == mid)
        ev = next(e for e in doc['events'] if e.get('name') == name)
        hits = []
        new = dict(ev, pages=[dict(p, commands=put(p.get('commands') or [], words, drift(lines[when]), hits)) for p in ev['pages']])
        if len(hits) != 1: raise SystemExit('story_zzz_drift: %s: %d lines have %r, not 1 (did the scene change? then change it here)' % (name, len(hits), words))
        done.append((when, new))
        if write and new != ev:
            tag = ev['story']
            SL.patch(spec_of(mid), mid, [new if e.get('name') == name else e for e in doc['events'] if e.get('story') == tag], tag=tag)
    print('story_zzz_drift: %s' % ', '.join('%s: %d of 4 lines written' % (w, sum(1 for v in lines[w].values() if v)) for w in WHERE))
    return done


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        trial = {w: {k: [P('TESSA', 'neutral', '%s, %s' % (w, k))] for k in ('people', 'sums', 'land', 'level')} for w in WHERE}
        for when, e in main(trial, write=False):
            text = str(e['pages'])
            bad = [k for k in ('people', 'sums', 'land', 'level') if text.count('%s, %s' % (when, k)) != 1]
            if bad or text.count(ASK) != 3: raise SystemExit('story_zzz_drift: FAIL: %s: %s' % (when, bad))
        print('story_zzz_drift: selftest ok')
    elif '--built' in sys.argv:
        gone = built()
        print('\n'.join(gone + ['story_zzz_drift: %s' % ('FAIL: %d lines are not on the compiled maps' % len(gone) if gone else 'all of them are on the compiled maps')]))
        sys.exit(1 if gone else 0)
    else:
        main()
