#!/usr/bin/env python3
"""How much story each chapter tells: the lines, scenes, people and choices of the main road (Claude, 2026-12-26; PF-53).

An outside review pointed out that DENSITY_STANDARD.md had a floor for trainers and fights and none for story, which is where the
late chapters are thinnest. This counts it, and the floor is in that document now.

    python3 -I tools/audit/story_by_chapter.py            the table
    python3 -I tools/audit/story_by_chapter.py --check    exit 1 if a chapter has fewer lines or scenes than the committed baseline
    python3 -I tools/audit/story_by_chapter.py --floor    exit 1 if a chapter is under the floor, and by how much
    python3 -I tools/audit/story_by_chapter.py --write    write the baseline (after a voice pass adds to a chapter)
tools/audit/content_by_chapter.py prints the same table in design/CONTENT_BY_CHAPTER.md.

What counts: a line somebody says ("Name: ..." or a face box) in an event a story layer of the reboot put on a built map's spec
(LAYERS), once a chapter however many tiles or branches repeat it. The Ruin route's own lines are counted apart. A scene is a page
with four lines or more. The second table is the five friends: how many lines each has in a chapter and in how many scenes, over every branch, so it's the most
anybody can meet and not what one player does. Not counted: town talk, errands, quests, the Wardens' house trainers, the Festival's lines (Core 084: about
twenty of 522 are heard in one story) and the words inside cutscenes (Core 016, 017)."""
import glob
import json
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = os.path.join(ROOT, 'design', 'benchmarks', 'story_baseline.json')
CHAPTERS = range(1, 21)
FLOOR = {'lines': 80, 'scenes': 6, 'people': 6}
# reboot_chN is chapter N; these are placed on the chapter their map belongs to
LAYERS = {'who_you_become', 'early_faces', 'reboot_gyms', 'reboot_gyms45', 'tipping_point', 'new_story_lines', 'drift', 'reboot_roads',
          'rival_memory', 'sightings', 'sakuga'}
FRIENDS = ['Tessa', 'Reid', 'Mila', 'Roman', 'Juno']
WATCHED = FRIENDS + ['Ilana']          # not one of the five, but Route III needs you to know her by Chapter 9 (Gemini, PF-77 section 9)
SAID = re.compile(r'^(?:\\pf\[[^\]]*\])?\s*([A-Z][\w.\'’ -]{0,30}|\?\?\?): (.+)', re.S)
SKIP = {'script', 'comment', 'move', 'se', 'sprite', 'name', 'story', 'type', 'at', 'var', 'tone', 'bgm', 'me', 'picture', 'cond', 'if'}
# the questions that ask which road you're on. A flag with "ruin" in its name isn't one: it's only ever asked inside a Ruin branch.
ROAD = re.compile(r'(!?)\s*Prismfall::Tallies\.ruin\?|choice\(:ch12_ruin_ponr\)\s*(==|!=)\s*:ruin|pfm_get\(:rb_epilogue\)\s*(==|!=)\s*:ruin')


def road(cond):
    """(what `cond` says of the branch it opens, what it says of the else): True the Ruin route, False the main road, None either"""
    cond = str(cond).strip()
    m = ROAD.search(cond)
    if not m: return None, None
    yes = m.group(1) != '!' and '!=' not in (m.group(2), m.group(3))
    if m.span() == (0, len(cond)): return yes, not yes
    if cond.startswith('!('): return None, yes                 # !(a && !ruin && b): the else is all of it
    if '||' in cond: return None, not yes                      # ruin || a: only the else knows
    return yes, None                                           # a && !ruin: the else might only be missing a


def page_road(event, page):
    """a page that's only there on one of the two roads: by its name, or by the condition in its first comment"""
    if 'Ruin' in str(event.get('name')): return True
    for c in page.get('commands') or []:
        if isinstance(c, dict) and str(c.get('comment', '')).startswith('Condition: '):
            return bool(road(c['comment'][len('Condition: '):])[0])
    return False


def spoken(x, ruin=False):
    """(who, line, on the Ruin route) for everything said in a list of commands"""
    if isinstance(x, str):
        m = SAID.match(x)
        if m: yield m.group(1), m.group(2).strip(), ruin
    elif isinstance(x, list):
        for y in x: yield from spoken(y, ruin)
    elif isinstance(x, dict):
        then, other = road(x['if']) if 'if' in x else (None, None)
        for k, v in x.items():
            if k in SKIP: continue
            said = {'then': then, 'else': other}.get(k)
            yield from spoken(v, ruin if said is None else said)


def chapters_of_maps():
    return {m['id']: m.get('segment') for m in json.load(open(os.path.join(ROOT, 'design', 'maps.json'), encoding='utf-8'))['maps']}


def choices(x):
    if isinstance(x, dict):
        for k, v in x.items():
            if k == 'script': yield from re.findall(r'pf_choose\(:(\w+)', str(v))
            else: yield from choices(v)
    elif isinstance(x, list):
        for y in x: yield from choices(y)


def count():
    seg = chapters_of_maps()
    tab = {c: {'lines': set(), 'ruin': set(), 'people': set(), 'scenes': set(), 'choices': set(), 'friends': {w: [set(), set()] for w in WATCHED}} for c in CHAPTERS}
    for f in sorted(glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '*.yaml'))):
        text = open(f, encoding='utf-8').read()
        if 'story:' not in text: continue
        for doc in yaml.load_all(text, Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader)):
            for e in (doc or {}).get('events') or []:
                for p in e.get('pages') or []:
                    tag = str(p.get('story') or e.get('story') or '')
                    m = re.match(r'reboot_ch(\d+)$', tag)
                    ch = int(m.group(1)) if m else (seg.get(doc['id'], -9) or 0) + 1 if tag in LAYERS else None
                    if ch not in tab: continue
                    cmds = p.get('commands') or []
                    said = list(spoken(cmds, page_road(e, p)))
                    t = tab[ch]
                    main = [(w, l) for w, l, r in said if not r]
                    t['lines'] |= {l for _w, l in main}
                    t['ruin'] |= {l for _w, l, r in said if r}
                    t['people'] |= {w for w, _l in main}
                    t['choices'] |= set(choices(cmds))
                    here = frozenset(l for _w, l in main)
                    if len(here) >= 4: t['scenes'].add(here)
                    for w, l in main:
                        if w not in WATCHED: continue
                        t['friends'][w][0].add(l)
                        if len(here) >= 4: t['friends'][w][1].add(here)
    for t in tab.values():
        t['ruin'] -= t['lines']
        t['words'] = sum(len(re.sub(r'\\\w+(\[[^\]]*\])?', '', l).split()) for l in t['lines'])
    return tab


def numbers(tab):
    size = lambda k, v: v if k == 'words' else {w: (len(l), len(s)) for w, (l, s) in v.items()} if k == 'friends' else len(v)
    return {c: {k: size(k, v) for k, v in tab[c].items()} for c in CHAPTERS}


def table(n):
    out = ['| Ch | lines | scenes | people | story choices | the Ruin route\'s own lines |', '|---|---|---|---|---|---|']
    for c in CHAPTERS:
        r = n[c]
        cell = lambda k: ('%d' if r[k] >= FLOOR[k] else '**%d**') % r[k]
        out.append('| %d | %s | %s | %s | %d | %s |' % (c, cell('lines'), cell('scenes'), cell('people'), r['choices'], r['ruin'] or '-'))
    tot = {k: sum(n[c][k] for c in CHAPTERS) for k in ('lines', 'scenes', 'choices', 'ruin', 'words')}
    out.append('| all | %d | %d | | %d | %d |' % (tot['lines'], tot['scenes'], tot['choices'], tot['ruin']))
    return out, tot


def friends(n):
    """who of the five you can meet on the main road, and Ilana, chapter by chapter: lines, and how many scenes they're in"""
    out = ['| Ch | %s | of the five |' % ' | '.join(WATCHED), '|---' * (len(WATCHED) + 2) + '|']
    for c in CHAPTERS:
        f = n[c]['friends']
        out.append('| %d | %s | %d |' % (c, ' | '.join('%d in %d' % f[w] if f[w][0] else '-' for w in WATCHED), sum(1 for w in FRIENDS if f[w][0])))
    return out


def under(n):
    return [(c, k, FLOOR[k] - n[c][k]) for c in CHAPTERS for k in FLOOR if n[c][k] < FLOOR[k]]


def main(argv):
    n = numbers(count())
    if '--write' in argv:
        json.dump({str(c): {k: n[c][k] for k in ('lines', 'scenes')} for c in CHAPTERS}, open(BASE, 'w'), indent=1)
        print('story_by_chapter: baseline written')
        return 0
    if '--check' in argv:
        base = json.load(open(BASE, encoding='utf-8'))
        bad = [(c, k, base[str(c)][k], n[c][k]) for c in CHAPTERS for k in base[str(c)] if n[c][k] < base[str(c)][k]]
        for c, k, was, now in bad: print('BELOW BASELINE ch%d %s: %d (was %d)' % (c, k, now, was))
        print('story_by_chapter: %s (%d lines on the main road, %d cells under the floor)' % ('FAIL' if bad else 'ok', sum(n[c]['lines'] for c in CHAPTERS), len(under(n))))
        return 1 if bad else 0
    rows, tot = table(n)
    print('\n'.join(rows)); print('%d words' % tot['words']); print(); print('\n'.join(friends(n)))
    if '--floor' in argv:
        for c, k, gap in under(n): print('UNDER ch%d %s: %d to go' % (c, k, gap))
        return 1 if under(n) else 0
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
