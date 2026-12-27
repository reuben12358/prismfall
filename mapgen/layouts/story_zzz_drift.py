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

Run it after anything that rewrites those two scenes (story_reboot_ch4, story_zzz_who_you_become).
"""
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, IF  # noqa: F401  (for LINES)
from story_zzz_early_faces import spec_of

# Gemini's (SCRIPTBOOK A.1). Every line has to be true of everybody who can hear it, so five of them were trimmed to what all of those
# histories have done (Claude): "land" after Chapter 4 is always both the docks and the woods; "people" isn't always the dark square.
LINES = {
    'after Chapter 4': {
        'people': [P('TESSA', 'neutral', "Someone's cornered in front of you, and you jump right in. Never mind who slips out back."),
                   N('Tessa', "Good reflex. Just don't let it bleed us dry before we've got proof.")],
        'sums': [P('TESSA', 'deadpan', "You don't blink when a choice gets ugly. You go for the proof, whatever wins later."),
                 N('Tessa', "Roman would call it smart. Me? Just make sure you remember who we're doing this for.")],
        'land': [P('TESSA', 'neutral', "You keep handing the call back to the folks who actually live there. Docks, woods, all of it."),
                 N('Tessa', "Half these hotshots want to run Velmora. You'd rather clear the pests and get off their turf.")],
        'level': [P('TESSA', 'neutral', "Still can't read you. One stop you're diving in headfirst, the next you're playing it cold."),
                  N('Tessa', "Might be the only thing keeping us alive once Orin stops smiling for the crowd.")],
    },
    'after Chapter 8': {
        'people': [P('TESSA', 'serious', "Eight towns in, and you still go to whoever's right in front of you. Nearly every time."),
                   N('Tessa', "Gets harder to catch everybody once the boots march. Don't snap your own spine doing it.")],
        'sums': [P('TESSA', 'deadpan', "You keep cutting the deal that wins, and you swallow the fallout. Cold math, steady hands."),
                 N('Tessa', "Scares me how close that looks to Orin's desk. Don't start sounding like him up ahead.")],
        'land': [P('TESSA', 'serious', "You keep kicking the lock off and refusing to play boss, even when they hand you the chair."),
                 N('Tessa', "Hell of a gamble with Orin's troops on the march. Somebody's about to make us pay for it.")],
        'level': [P('TESSA', 'neutral', "Eight badges in, and you still refuse to pick one lane. Part reckless, part ice-cold."),
                  N('Tessa', "Maybe that's why Hollis can't pin your pattern down yet. Keep him guessing.")],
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
    else:
        main()
