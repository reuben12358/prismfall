#!/usr/bin/env python3
"""One table of truth for v8, held to the code (Claude, 2026-12-28; an outside review found the same ending under two names in three documents).

design/V8_SPEC.md says which routes and endings there are, what they're called, how you get them, which open the post-game, what field each fight is on, and
what is built. This reads the plugins and the story layers and says where that page, or one of ours that repeats it, is wrong.

    python3 -I tools/audit/v8_spec.py            everything that doesn't match, ours and Gemini's
    python3 -I tools/audit/v8_spec.py --check    exit 1 if the spec, one of OURS or one of THEIRS is wrong. Until 2027-01-02 Gemini's two were counted and never
                                                 failed; the third outside review said zero drift was a favour and not a rule, and Gemini's own check fails on it too
    python3 -I tools/audit/v8_spec.py --theirs   only Gemini's: file, line, and what it should say

A `built` row of section 5 has to find its words in the file; a `paper` row must not find them, so building a thing makes you say so.
A row about something people say is best looked for on the COMPILED map (maps_out/Data): on 2026-12-28 two sets of lines were in a layer that another layer
had written over, and nobody had heard them for a day while three documents said built.
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import endings_reach as ER         # noqa: E402
import endings_v7_audit as V7      # noqa: E402

SPEC = 'design/V8_SPEC.md'
OURS = ['CANON.md', 'design/ENDINGS.md', 'design/WHO_YOU_BECOME.md', 'design/THE_EIGHTEEN.md', 'design/RUIN_ROUTE.md']
THEIRS = ['story/00_WORLD_AND_STORY_BIBLE.md', 'docs/STORY_REVIEW_PACKET_V8.md']


def read(path): return open(os.path.join(ROOT, path), encoding='utf-8').read()


def tables(text):
    """{first header cell + section number: [row cells]}: every table under a '## N.' heading"""
    out, section, head = {}, '0', None
    for line in text.splitlines():
        m = re.match(r'## (\d+)\.', line)
        if m: section, head = m.group(1), None
        if not line.startswith('|'): head = None; continue
        cells = [c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', line.strip().strip('|'))]
        if head is None: head = '%s %s' % (section, cells[0]); out.setdefault(head, []); continue
        if not set(''.join(cells)) <= set('-: '): out[head].append(cells)
    return out


def ledger():
    """the endings the game has: {name: opens the post-game}, and {belief: name}"""
    src = read('plugins/Prismfall Core/059_RebootLedger.rb')
    ids = {i: (n, k) for i, n, k in re.findall(r':(END_RB_\w+)\s*=>\s*\{\s*:name => "([^"]+)",\s*:kind => :(\w+)', src)}
    by = dict(re.findall(r':(\w+) => :(\w+)', re.search(r'BY_BELIEF = \{(.*?)\}', read('plugins/Prismfall Core/099_EarnedEnding.rb')).group(1)))
    return {n: k != 'bad' for n, k in ids.values()}, {b: ids['END_RB_' + e.upper()][0] for b, e in by.items()}


def numbers():
    """the spec's section 3, from the live tables"""
    D = ER.load()
    weight = {n for by in D['weights']['ch12_throne'].values() for n in by.values()}
    R = V7.run_enumeration(D, max(weight), 'pre_throne_then_latest')
    pc = lambda n, d: '%.1f%%' % (100.0 * n / d)
    a = R['alive']
    F = ER.fire(D)                          # who leads in the end: after the fire, each answer there as likely as the next
    seven = re.search(r'outer_autonomy >= (\d+)', read('plugins/Prismfall Core/099_EarnedEnding.rb')).group(1)
    C = ER.characters(D)                    # the player who has a character, which is what section 3 leads with: a third, half, most and nearly all of their answers on purpose
    own = {'player_' + b: ' / '.join('%.0f' % C[b, m][1] for m in ER.MOSTLY) + '%' for b in ER.BELIEFS}
    return {**own, 'throne_weight': '/'.join(str(n) for n in sorted(weight)), 'tip': D['tip'], 'offers': D['offers'], 'offer_weight': D['favour'], 'story_weight_most': R['story_w_max'],
            'ignition_plates': D['ignition_at'], 'plates_always_lost': len(D['always']), 'seven_ways': seven, 'histories': format(a, ','),
            'land': pc(F['after']['land'], 3 * a), 'people': pc(F['after']['people'], 3 * a), 'sums': pc(F['after']['sums'], 3 * a),
            'fire_owned': pc(F['own'], a), 'fire_turns': pc(F['back'], a),
            'nobody_turned_out': pc(R['r1']['1D'], a), 'door_open': pc(R['r1']['1E_elig'], a), 'throne_turns': pc(R['flips'], a), 'throne_any': pc(R['picks_all'], a),
            'route_2_gate': pc(R['r2_elig'], a), '2A': pc(R['r2_2a'], R['r2_elig']), '2B': pc(R['r2_2b'], R['r2_elig']),
            'route_3_gate': pc(R['r3_elig'], a), '3A': pc(R['r3_3a'], R['r3_elig']), '3B': pc(R['r3_3b'], R['r3_elig']), '4B_bond': pc(R['r4_4b'], a), '4A_locked': pc(R['r4_4a_locked'], a)}


def check_spec(T, names, by_belief, num):
    bad = []
    ends = {r[0]: r for r in T['1 Id'] if len(r) >= 5 and r[3] in ('yes', 'no')}
    built = {r[1]: r[3] == 'yes' for r in ends.values() if r[4] == 'built'}
    for n in sorted(set(built) ^ set(names)):
        bad.append('ending "%s" is %s' % (n, 'built in the spec and not in Core 059' if n in built else 'in Core 059 and not built in the spec'))
    for n in set(built) & set(names):
        if built[n] != names[n]: bad.append('"%s" %s the post-game (Core 059)' % (n, 'opens' if names[n] else "doesn't open"))
    for b, n in by_belief.items():
        if not any(r[1] == n and '`:%s` leads' % b in r[2] for r in ends.values()): bad.append('%s leads to "%s" (Core 099)' % (b, n))
    said = {re.sub('`', '', r[0]): r[1] for r in T['3 Key']}
    for k in num:
        if k in said and said[k] != str(num[k]): bad.append('%s is %s, not %s' % (k, num[k], said[k]))
    for k in set(said) - set(num): bad.append('no number called %s' % k)
    eighteen = re.search(r'setBattleRule\("field", :(\w+)\)', read('plugins/Prismfall Bosses/122_Boss_ArceusEighteen.rb'))
    row = next(r for r in T['4 Fight'] if r[0] == 'the Eighteen')
    if not eighteen or row[1] != '`%s`' % eighteen.group(1): bad.append('the Eighteen is fought on %s (Bosses 122), not %s' % (eighteen and eighteen.group(1), row[1]))
    fields = '\n'.join(open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(ROOT, 'plugins', 'Prismfall Field Effects', '*.rb')))
    for r in T['4 Fight']:
        if not re.search(r'register\(\s*:%s\b' % r[1].strip('`'), fields): bad.append('no field called %s' % r[1])
    for what, state, look, where in T['5 What']:
        what, look = what.replace('**', ''), look.strip('`')
        files = [f for w in re.findall(r'`([^`]+)`', where) for f in (glob.glob(os.path.join(ROOT, w)) or ['?' + w])]
        gone = [f for f in files if f.startswith('?')]
        if gone: bad.append('%s: no such file as %s' % (what, gone[0][1:])); continue
        text = '\n'.join(re.sub(r'(?m)^\s*#.*$', '', open(f, encoding='utf-8', errors='replace').read()) for f in files)
        found = re.search(look, text) if state == 'paper' else look in text
        if state == 'built' and not found: bad.append('%s: the spec says built, and "%s" is not in %s' % (what, look, where))
        if state == 'paper' and found: bad.append('%s: the spec says paper, and "%s" is in %s. Built now?' % (what, found.group(0), where))
    return bad


def rules(num):
    """[what an out-of-date line looks like, what it should say]"""
    old = {'Living Migration': 'The Open Sky', 'Eighteenth Altar': 'The Seven Hearths', 'Borrowed Crown': 'The Quiet Vigil', 'Silent Grass': 'The Hollow Jewel'}
    return [(re.compile(k), 'the ending is called %s (74.3)' % v) for k, v in old.items()] + [
        (re.compile(r'field = "none"'), 'the Eighteen is fought on the Altar Floor (71.5, Bosses 122)'),
        (re.compile(r'4B.*(\*\*YES\*\*|opens the post-game)'), '4B has no post-game (71.1, 71.4)'),
        (re.compile(r'throne weight 3\b'), 'the throne weighs %s in the game today' % num['throne_weight']),
        (re.compile(r'A free menu after the last fight|with no menu \(not built'), 'there is no menu: who you became picks it (Core 099)'),
        (re.compile(r'Step-3 scenes are not wired yet|no Antumbra tie spoken'), "step 3's scenes are in the game (REVIEW 76)"),
        (re.compile(r'overrides `1A/1B/1C`|\*\*>\*\* `1D` \(`turned_out.empty\?`\)'), '1D and 1E change what you see inside the ending; they replace nothing (71.1)'),
        (re.compile(r'(?<!\d)69\.1%'), "Route III's belief gate is %s" % num['route_3_gate']),
        (re.compile(r'43\.3%'), '4B is out of reach for %s' % num['4A_locked']),
        (re.compile(r'at least two of `:turned_in`, `:proof`, `:rush_vault`'), 'the proof and at least one of the other two (the survey and the vault come to 2)'),
        (re.compile(r'`147`'), 'the second sighting is in Ebbmouth (160), in Chapter 3'),
        (re.compile(r'833 new lines|Weighed Choices Preserved From Inside'), 'a route owns three chapters and changes a handful of lines elsewhere (71.1, 71.2)'),
        (re.compile(r'his sin surfaces via physical evidence'), 'not in the game yet: Chapter 1 says the Tide Stone went quiet, and nobody ever says Orin did it (V8_SPEC, section 5)'),
        (re.compile(r'The Weight of the Sums|The Shelter Behind the Glass|Route (I|IV) — \*The (Living Jewel|Silent Grass)'), 'the Bible calls the routes The Open Road, Accord Oversight, Behind the Glass and Ruin'),
        (re.compile(r'defeat \*\*Champion Harlan \(`1v1`'), 'Harlan has no fixed fight on Route III; Dr. Solis has the slot (71.2)'),
    ]


def check_doc(path, num, by_belief):
    bad = []
    for i, line in enumerate(read(path).splitlines(), 1):
        bad += [(i, says) for rx, says in rules(num) if rx.search(line)]
    if path == 'design/ENDINGS.md':
        text = read(path)
        for b, n in by_belief.items():
            want = '%.0f%%' % float(num[b].rstrip('%'))
            m = re.search(r'\*\*%s\*\*[^\n]*?\(`:(\w+)` leads, (\d+%%)\)' % re.escape(n), text)
            if not m or m.groups() != (b, want): bad.append((0, '%s: `:%s` leads, %s' % (n, b, want)))
        if '**%s or more**' % num['tip'] not in text: bad.append((0, 'the tipping point is %s' % num['tip']))
        if '%s or more Plates lost' % num['ignition_plates'] not in text: bad.append((0, 'the Crucible goes off early at %s Plates' % num['ignition_plates']))
        code = ''.join(read('plugins/Prismfall Core/%s' % f) for f in ('053_StoryReboot.rb', '058_FatalFights.rb'))
        for t in re.findall(r':GO_RB_\w+\s*=>\s*\{\s*:title\s*=>\s*"([^"]+)"', code):
            if '| %s |' % t not in text: bad.append((0, 'the early ending "%s" is not on the page' % t))
    if path == 'CANON.md' and SPEC not in read(path): bad.append((0, 'it has to send people to %s' % SPEC))
    return bad


def main(argv):
    names, by_belief = ledger()
    num = numbers()
    wrong = ['%s: %s' % (SPEC, w) for w in check_spec(tables(read(SPEC)), names, by_belief, num)]
    show = lambda path, hits: ['%s%s: %s' % (path, ':%d' % i if i else '', says) for i, says in hits]
    for path in OURS: wrong += show(path, check_doc(path, num, by_belief))
    theirs = [x for path in THEIRS for x in show(path, check_doc(path, num, by_belief))]
    if '--theirs' in argv: print('\n'.join(theirs))
    else:
        if '--check' not in argv: print('\n'.join(theirs))
        print('\n'.join('WRONG  ' + w for w in wrong) or 'the spec and our own pages match the code')
    if '--check' in argv and theirs: print('\n'.join('GEMINI ' + x for x in theirs))          # theirs to change, and the run is red until they have
    print('v8_spec: %s (%d of ours wrong; %d lines of Gemini\'s to bring up to date)' % ('FAIL' if wrong or theirs else 'ok', len(wrong), len(theirs)))
    return 1 if (wrong or theirs) and '--check' in argv else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
