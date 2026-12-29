#!/usr/bin/env python3
"""Gemini's one page for v8, held to the code (Claude, 2026-12-28; an outside review found the same ending under two names in three documents).

story/V8_SPEC.md is the only spec: which routes and endings there are, what they're called, how you get them, which open the post-game, what is built. The
page is Gemini's and nobody here edits it. This reads the plugins, the plugins' tables and the COMPILED maps, and says where the page, or one that quotes it, claims
something that isn't in the game. (There was a second page, design/V8_SPEC.md, for one day. What it had about the code is in BUILT and PAPER below, and
what it said about players is in design/ENDINGS.md.)

    python3 -I tools/audit/v8_spec.py            everything that doesn't match
    python3 -I tools/audit/v8_spec.py --check    exit 1 if the spec says "built" of something that isn't, gives a wrong number or name, or one of OUR pages is wrong
    python3 -I tools/audit/v8_spec.py --theirs   only what's waiting for Gemini: file, line, and what it should say

WAITING is the list we have already sent them. A line on it doesn't fail the check, and when they've put it right the check says to take it off.
Maps are read as the player gets them (maps_out/Data): on 2026-12-28 a layer had two sets of lines in it that another layer had written over, and no
player had heard them for a day while three documents said "built".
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

SPEC = 'story/V8_SPEC.md'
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
    seven = re.search(r'outer_autonomy >= (\d+)', read('plugins/Prismfall Core/099_EarnedEnding.rb')).group(1)
    return {'throne_weight': '/'.join(str(n) for n in sorted(weight)), 'tip': D['tip'], 'offers': D['offers'], 'offer_weight': D['favour'], 'story_weight_most': R['story_w_max'],
            'ignition_plates': D['ignition_at'], 'plates_always_lost': len(D['always']), 'seven_ways': seven, 'histories': format(a, ','),
            'land': pc(R['by_lead']['land'], a), 'people': pc(R['by_lead']['people'], a), 'sums': pc(R['by_lead']['sums'], a),
            'nobody_turned_out': pc(R['r1']['1D'], a), 'door_open': pc(R['r1']['1E_elig'], a), 'throne_turns': pc(R['flips'], a), 'throne_any': pc(R['picks_all'], a),
            'route_2_gate': pc(R['r2_elig'], a), '2A': pc(R['r2_2a'], R['r2_elig']), '2B': pc(R['r2_2b'], R['r2_elig']),
            'route_3_gate': pc(R['r3_elig'], a), '3A': pc(R['r3_3a'], R['r3_elig']), '3B': pc(R['r3_3b'], R['r3_elig']), '4B_bond': pc(R['r4_4b'], a), '4A_locked': pc(R['r4_4a_locked'], a)}


B, C, F = 'plugins/Prismfall Bosses/', 'plugins/Prismfall Core/', 'plugins/Prismfall Field Effects/'

# Every BUILT row of the ledger (section 2), by a few words of it, and what a player would have to be able to meet: [(a map's number or a file, words)]
BUILT = [
    ('18-Gym Reboot Spine', [(C + '001_Config.rb', r'index: 18,.*cap: 90'), (C + '001_Config.rb', r'index: 1,.*cap: 25'), (C + '001_Config.rb', r'FESTIVAL_CAP\s*= 95'),
                             (C + '001_Config.rb', r'FESTIVAL_FINALE_CAP\s*= 100')]),
    ('No Ch20 menu', [(491, r'EarnedEnding\.kind =='), (C + '085_WhoYouBecome.rb', r'LAST')]),
    ('Covering for Reid asks Frostwick', [(308, r'rb_ch10_reid_back'), (C + '083_*.rb', r'rb_ch10_reid_back')]),
    ('Dynamic `082` Festival', [(491, r'FestivalWeb\.round\(%d\)' % n) for n in (1, 2, 3, 4)]),
    ('*The Eighteen*', [(B + '122_*.rb', r'setBattleRule\("field", :ALTAR_FLOOR\)'), (491, r"The eighteenth type never needed one: Normal is Arceus's own"), (491, r'Eighteen\.battle')]),
    ('*The Eighteenth Door*', [(491, r':ch20_door, :alone'), (100, r'pf_credits_roll'), (100, r'pf_roads_not_taken'), (100, r'EarnedEnding\.empty_ring\?')]),
    ('Ilana Ch1/4/6/8 scenes', [(149, r'rb_anom_1'), (160, r'rb_anom_2'), (180, r'rb_anom_3'), (952, r'rb_ch4_vault'), (220, r'rb_ilana_ch6_seen'), (635, r'rb_ilana_ch8_seen'),
                                (180, r'Beliefs\.leaning'), (680, r'Beliefs\.leaning'), (920, r'Official verdict'), (B + '128_*.rb', r'STORY_ACE_BREAKS')]),
    ('Speech box name plate', [('plugins/Prismfall Cutscenes/013_Speech_NamePlate.rb', r'def ')]),
]
# What the page calls proposed, queued or planned, and we have built since: when a row's words turn up, Gemini gets told to move it.
LATER = [
    ('2-speaker Ch4/Ch8 drift', 'the drift rewrites, all but two sets', 680, r'daring every town to stand'),
    ('Ch7 Ilana+Gardevoir scene', 'Lake Sallow', 641, r'rb_ilana_ch7_sallow'),
    ('Ch9 Prism Falls shared Antumbra beat', 'Prism Falls', 681, r'rb_anom_prism'),
    ('philosophy-reactive Altar Floor', 'a line before the Dawn', 'plugins/Prismfall Cutscenes/028_*.rb', r'BeforeTheDawn'),
    ('Ruin cold floor', 'the cold Altar Floor', F + '150_*.rb', r'goes cold on the stone'),
    ('late comedy beats', 'the five comedy beats', 405, r'rb_ch15_rail'),
    ('Ch19 Mirror Moment', 'the mirror', C + '085_WhoYouBecome.rb', r':ch19_mirror'),
    ('Lead Pok', 'the lead Pokemon beats', C + '*.rb', r'pf_lead_name'),
    ('Dr. Solis Ch15', 'Dr. Solis beside the Ruin player', 429, r'\\\\pf\[SOLIS'),
    ('Route II (Accord Oversight)', 'Route II', C + '059_*.rb', r'The Unchained Sky'),
    ('Route III (Behind the Glass)', 'Route III', C + '059_*.rb', r'Spring Behind the Glass'),
    ('`4B` unpardoned recoil', '4B', C + '059_*.rb', r'The Unforgiven Dawn'),
]
# Things the page takes for granted and that are in nobody's mouth yet (AUDIT.md): these are the asks. [(what, words, maps)]
PAPER = [
    ("Orin's forty years: that he drained the Tide Stone (the manifest in Mirefen, the ledger at the throne, Celestine's logs, and Orin saying so)", r'(?i)forty (years|winters) ago', (220, 349, 451, 491)),
    ('the order to blast the Gates, on every route', r'(?i)standing order|blast the gates', None),
    ('what Zygarde has done for the seam for twelve years', r'(?i)holds? the seam|cells? in(to)? the seam', None),
]


def words_of(where):
    """a compiled map's bytes as text, or a plugin's code without its comments"""
    if isinstance(where, int):
        path = os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % where)
        return open(path, 'rb').read().decode('utf-8', 'replace') if os.path.exists(path) else ''
    return '\n'.join(re.sub(r'(?m)^\s*#.*$', '', open(f, encoding='utf-8').read()) for f in glob.glob(os.path.join(ROOT, where)))


def new_story_maps():
    """every map with an event of the new story on it"""
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'maps_out', 'Data', 'Map[0-9][0-9][0-9].rxdata'))):
        if b'RB ' in open(f, 'rb').read(): out.append(int(f[-10:-7]))
    return out


def shown(cell): return re.sub(r'[*`]', '', cell).strip()


def check_spec(text, names, by_belief, num):
    """[(line, what is wrong)] in Gemini's page, and [what they can move to BUILT]"""
    T, bad, since = tables(text), [], []
    lines = text.splitlines()
    at = lambda words: next((i for i, l in enumerate(lines, 1) if words in l), 0)
    ends = {shown(r[0]): r for r in T.get('1 Code', []) if len(r) >= 6}
    built = {code: r for code, r in ends.items() if shown(r[5]).startswith('BUILT')}
    if not built: return [(0, 'no table of endings under "## 1."')], []
    title = {n.upper(): n for n in names}
    cards = dict(re.findall(r'title "([^"]+)"\s*\n\s*text "([^"]+)"', read(C + '053_StoryReboot.rb').replace('\\u2014', '\u2014')))
    for code, r in built.items():
        n = title.get(shown(r[1]))
        here = at('| **%s**' % code)
        if not n: bad.append((here, '%s is called built, and Core 059 has no "%s"' % (code, shown(r[1])))); continue
        if names[n] != shown(r[4]).startswith('YES'): bad.append((here, '%s %s the post-game (Core 059)' % (n, 'opens' if names[n] else "doesn't open")))
        card = next((t for k, t in cards.items() if k.endswith(n.upper())), '')
        if card != shown(r[2]): bad.append((here, 'the card under "%s" says "%s" (Core 053)' % (n, card)))
        m = re.search(r'Beliefs\.lead == :(\w+)', r[3])
        if m and by_belief.get(m.group(1)) != n: bad.append((here, '%s goes to %s (Core 099)' % (m.group(1), by_belief.get(m.group(1)))))
    for n in set(names) - {title.get(shown(r[1])) for r in built.values()}: bad.append((at('## 1.'), '"%s" is in the game (Core 059) and not built on the page' % n))
    for b, n in by_belief.items():
        if not any(title.get(shown(r[1])) == n and 'Beliefs.lead == :%s' % b in r[3] for r in built.values()): bad.append((at('## 1.'), ':%s leads to "%s" (Core 099)' % (b, n)))
    # the numbers, wherever it gives them
    pct = r'`([\d.]+%)`'
    for key, rx in {'people': r'`:people` ' + pct + r' \u00b7 `:sums`', 'sums': r'\u00b7 `:sums` ' + pct + r' \u00b7 `:land`', 'land': r'\u00b7 `:land` ' + pct + r' \u00b7', 'throne_turns': r'throne flips ' + pct,
                    'throne_any': r'throne picks all 3 ' + pct, 'histories': r'\*\*`([\d,]+)` surviving\*\*', 'nobody_turned_out': r'variation inside `1A\u20131C`\) ' + pct,
                    'door_open': r'White Banner assumed\) ' + pct, 'route_2_gate': pct + r' eligible', '2A': r'`2A` ' + pct, '2B': r'`2B` ' + pct, 'route_3_gate': pct + r' belief-eligible',
                    '3A': r'`3A` ' + pct, '3B': r'`3B` ' + pct, '4B_bond': r'bond-eligible ' + pct, 'tip': r'`TIP >= (\d+)`', 'story_weight_most': r'max story weight `(\d+)/',
                    'throne_weight': r'Throne weight `(\d+)`'}.items():
        found = [(text[:m.start()].count('\n') + 1, m.group(1)) for m in re.finditer(rx, text)]
        if not found: bad.append((at('## 4.'), 'I can\'t find its number for %s any more (it is %s)' % (key, num[key])))
        bad += [(i, '%s is %s, not %s' % (key, num[key], v)) for i, v in found if v != str(num[key])]
    for n, b in (('1A Open Sky', 'land'), ('1B Seven Hearths', 'people'), ('1C Quiet Vigil', 'sums')):
        m = re.search('`%s` ' % n + pct, text)
        if m and m.group(1) != num[b]: bad.append((text[:m.start()].count('\n') + 1, '%s is %s: the Empty Ring replaces nothing, so its 2.9%% are inside these three' % (n, num[b])))
    floor = [re.search(r'\| the %s \| \d+%% \| (\d+)%%' % t, read('design/THE_EIGHTEEN.md')).group(1) for t in ('Tide', 'Eclipse', 'Dawn')]
    for m in re.finditer(r'`(\d+/\d+/\d+)%?`', text):
        if m.group(1) != '/'.join(floor): bad.append((text[:m.start()].count('\n') + 1, 'the three teams are beaten %s%% of the time (design/THE_EIGHTEEN.md)' % '/'.join(floor)))
    # what it says a player can meet
    rows = T.get('2 System / Content', [])
    known = set()
    for r in rows:
        if not shown(r[1]).startswith('BUILT'): continue
        what = next((b for b in BUILT if b[0] in r[0]), None)
        if not what: bad.append((at(r[0][:40]), 'called built, and nothing here knows how to look for it: add it to BUILT in %s' % os.path.basename(__file__))); continue
        known.add(what[0])
        for where, rx in what[1]:
            if not re.search(rx, words_of(where)): bad.append((at(r[0][:40]), 'called built, and "%s" is not on %s' % (rx.replace('\\', ''), 'map %d' % where if isinstance(where, int) else where)))
    for name, _ in BUILT:
        if name not in known: since.append('the row "%s" is gone from section 2, or not called built any more' % name)
    for words, what, where, rx in LATER:
        r = next((r for r in rows if words in r[0]), None)
        if r and not shown(r[1]).startswith('BUILT') and re.search(rx, words_of(where)): since.append('%s: line %d says %s, and it is in the game now' % (what, at(r[0][:40]), shown(r[1])))
    return bad, since


def unsaid():
    """the PAPER list: what still nobody says"""
    every = new_story_maps()
    out = []
    for what, rx, maps in PAPER:
        found = [m for m in (maps or every) if re.search(rx, words_of(m))]
        out.append('%s: %s' % (what, 'said now, on %s. Take it off PAPER' % found if found else 'in nobody\'s mouth yet'))
    return out


# What we've told them about their page (REVIEW, our reply to 91). [(words on the line, what it should say)]
WAITING = [
    (r'credits roll \(`Core 100`', 'the credits are Core 102 and 103; Core 100 is the roads not taken'),
    (r'`95` chars = clean 2 rows', '95 characters usually fit two rows, not always (REVIEW 76.1: 83% of lines that long do); tools/audit/line_length.py measures them'),
    (r'Ch18 \(`26` lines\), Ch14 \(`31` lines\)', "Chapter 18 has 53 lines and Chapter 14 has 34, with today's jokes in: the 26 was my broken counter, not your mistake. Chapter 14 is the thinnest late chapter, not 18"),
    (r'`>= 1` Act I/shared Antumbra sighting', "with Prism Falls counted this is met by nearly everybody who gets to Chapter 9 (the only way round is Lanternroot's root-arch), so it's no longer a gate: the beliefs and following Ilana are"),
    (r"Orin's physical evidence in Ch1/Ch6/Ch12", "only Chapter 1's is in the game (the Tide Stone's log stops), and it doesn't say who did it. Nobody mentions the Gate-blast order on any road"),
    (r"Harlan's eve bench before Ch20", 'the bench is the night before the Festival: Chapter 19, step 1. After the Festival it goes straight to Chapter 20'),
    (r'reading `\$player.able_party', "a line can name who's out in front, never say what it did or feels (Reuben's ruling, in your user_preferences.md since 2026-12-22)"),
    (r'`1A Open Sky` `25\.9%`', '26.1, 38.0 and 35.9%: the Empty Ring is inside the three, so it takes nothing from them'),
]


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
        (re.compile(r'his sin surfaces via physical evidence'), 'not in the game yet: Chapter 1 says the Tide Stone went quiet, and nobody ever says Orin did it (PAPER, in this file)'),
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
    if 'design/V8_SPEC.md' in read(path): bad.append((0, 'design/V8_SPEC.md is gone: the page is %s' % SPEC))
    if path in ('CANON.md', 'design/ENDINGS.md') and SPEC not in read(path): bad.append((0, 'it has to send people to %s' % SPEC))
    return bad


def main(argv):
    names, by_belief = ledger()
    num = numbers()
    text = read(SPEC)
    lines = text.splitlines()
    waiting = [(i, says, rx) for rx, says in WAITING for i, l in enumerate(lines, 1) if re.search(rx, l)]
    fixed = [says for rx, says in WAITING if not any(re.search(rx, l) for l in lines)]
    sent = {i for i, _s, _r in waiting}
    hits, since = check_spec(text, names, by_belief, num)
    show = lambda path, hits: ['%s%s: %s' % (path, ':%d' % i if i else '', says) for i, says in hits]
    wrong = show(SPEC, [h for h in hits if h[0] not in sent])
    for path in OURS: wrong += show(path, check_doc(path, num, by_belief))
    theirs = show(SPEC, [(i, says) for i, says, _r in waiting]) + [x for path in THEIRS for x in show(path, check_doc(path, num, by_belief))]
    if '--check' not in argv:
        print('\n'.join(theirs))
        print('\n'.join('BUILT SINCE  ' + x for x in since) or 'nothing built since they wrote it')
        print('\n'.join('UNSAID  ' + x for x in unsaid()))
        print('\n'.join('PUT RIGHT  %s (take it off WAITING)' % x for x in fixed) or 'nothing on the waiting list has been put right yet')
    if '--theirs' not in argv: print('\n'.join('WRONG  ' + w for w in wrong) or 'the spec and our own pages match the code')
    print('v8_spec: %s (%d wrong; %d lines waiting for Gemini, %d things built since)' % ('FAIL' if wrong else 'ok', len(wrong), len(theirs), len(since)))
    return 1 if wrong and '--check' in argv else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
