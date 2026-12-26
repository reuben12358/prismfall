#!/usr/bin/env python3
"""Plan the errands: short side quests on each chapter's maps (Claude, 2026-12-20).

Reuben, 2026-12-20: "at every point i would love for us to have more content than reborn/rejuv at their respective
peaks, ensure this is happening". tools/audit/content_by_chapter.py found side quests short in most chapters; QUOTA
closes it with errands in the style of Reborn's and Rejuvenation's help requests, each a real Trials quest (quest log,
the kingdom's board points, a reward):
  fetch    bring N of an item every Poke Mart sells (pckit DEFAULT_MART_ITEMS)
  show     show a Pokemon of a species the player can catch by then
  type     show a Pokemon of a type
  deliver  carry something to a second person on another map of the chapter, then report back
  find     look for something lost on another map of the chapter (it shows only while you search), bring it back
design/content/errands.yaml is the one source: who, where, what, and every line. This tool fills what an entry leaves
out (maps and cells by plan_boxes.py's picker, items, species, types, rewards) and writes it back, then writes
plugins/Prismfall Trials/128_Quests_Errands.rb (the quests) and 160_Talk_Errands.rb (their talk rows);
mapgen/layouts/story_zzz_errands.py places the people and the lost things. --skeleton adds entries for any quota left.

    python3 -I tools/content/plan_errands.py [--skeleton] [--strict]
"""
import csv
import json
import os
import random
import sys
import zlib

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import plan_boxes as PB    # noqa: E402
import plan_events as PE   # noqa: E402

ROOT = PB.ROOT
SRC = os.path.join(ROOT, 'design', 'content', 'errands.yaml')
QUESTS_RB = os.path.join(ROOT, 'plugins', 'Prismfall Trials', '128_Quests_Errands.rb')
TALK_RB = os.path.join(ROOT, 'plugins', 'Prismfall Trials', '160_Talk_Errands.rb')
# the 2026-12-20 side-quest shortfall per chapter
QUOTA = {1: 11, 2: 11, 3: 10, 5: 8, 7: 9, 8: 4, 9: 2, 10: 9, 11: 3, 12: 18, 14: 16, 15: 11, 16: 1, 17: 11, 18: 2}
KINDS = ['fetch', 'show', 'deliver', 'find', 'type']
MART = ['POKEBALL', 'GREATBALL', 'ULTRABALL', 'POTION', 'SUPERPOTION', 'HYPERPOTION', 'ANTIDOTE', 'PARALYZEHEAL',
        'AWAKENING', 'BURNHEAL', 'ICEHEAL', 'SUPERREPEL', 'ESCAPEROPE']
TYPES = ['NORMAL', 'FIRE', 'WATER', 'GRASS', 'ELECTRIC', 'ICE', 'FIGHTING', 'POISON', 'GROUND', 'FLYING', 'PSYCHIC',
         'BUG', 'ROCK', 'GHOST', 'DRAGON', 'DARK', 'STEEL', 'FAIRY']
NEEDS = {'fetch': ['offer', 'waiting', 'done', 'after'], 'show': ['offer', 'waiting', 'done', 'after'],
         'type': ['offer', 'waiting', 'done', 'after'], 'deliver': ['offer', 'waiting', 'handoff', 'done', 'after'],
         'find': ['offer', 'waiting', 'found', 'done', 'after']}
TRIAL = {'Elowen': 'ELOWEN', 'Isenmar': 'ISENMAR', 'Zenith': 'ZENITH', 'Ashkaar': 'ASHKAAR', 'Ossaria': 'OSSARIA',
         'Nadir': 'NADIR', 'Antumbra': 'ANTUMBRA', 'Crownhaven': 'CROWNHAVEN'}


def load():
    if not os.path.exists(SRC): return []
    ers = (yaml.safe_load(open(SRC, encoding='utf-8')) or {}).get('errands') or []
    seen = set()
    for e in ers:
        if e['id'] in seen: raise SystemExit('plan_errands: %s is in errands.yaml twice' % e['id'])
        seen.add(e['id'])
    return ers


def save(ers):
    head = ('# Errands: short side quests (tools/content/plan_errands.py fills maps, cells, items, species and rewards; the\n'
            '# lines are written here, by Claude, for Gemini to voice). kind: fetch | show | type | deliver | find.\n'
            '# offer: the ask (a list); waiting: if you come back without it; done: on turning it in; after: later talks;\n'
            '# handoff: the person you deliver to; found: what you see when you find the lost thing.\n')
    body = yaml.dump({'errands': ers}, sort_keys=False, allow_unicode=True, width=150, default_flow_style=False)
    open(SRC, 'w', encoding='utf-8').write(head + body)


def place(by, specs, gone, cache, taken, load_n, seg, ch, kinds, rng, avoid=None):
    cands = [mid for mid, m in by.items() if m.get('segment') == seg and m.get('kind') in kinds and mid in specs
             and mid not in PB.GENERATED and mid != avoid
             and os.path.exists(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % mid))]
    rng.shuffle(cands)
    def key(x):                  # under the cap: towns first; over it: the least crowded first
        n = load_n.get(x, 0)
        return (n >= PE.PER_MAP, n if n >= PE.PER_MAP else 0, 0 if by[x].get('kind') == 'town' else 1, n)
    for mid in sorted(cands, key=key):
        if mid not in cache: cache[mid] = PB.open_cells(mid, ch, gone.get(mid, set()))
        m, arr, common = cache[mid]
        cells = PB.find_row(m, arr, common, taken.get(mid, set()), 1)
        if cells:
            taken.setdefault(mid, set()).add(cells[0])
            load_n[mid] = load_n.get(mid, 0) + 1
            return mid, list(cells[0])
    return None, None


def asks_too_early(ers):
    """Errands that ask for a species or a type nobody can catch in the wild by their chapter (chapter n is played
    with n - 1 badges). The planner only picks what is catchable, but the tables move afterwards: Shinx left the
    early grass when the badge tiers came in and a Chapter 1 kid went on asking for one (REVIEW 46)."""
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'design', 'pokemon_by_badge.csv'), encoding='utf-8')))
    sp, ty = {}, {}
    for r in rows:
        if not r['how'].startswith('wild'): continue
        b = int(r['badges'])
        k = r['id'].split('_')[0]; sp[k] = min(sp.get(k, 99), b)
        for t in r['types'].upper().split('/'): ty[t] = min(ty.get(t, 99), b)
    bad = []
    for e in ers:
        b = e['chapter'] - 1
        if e['kind'] == 'show' and sp.get(e.get('species'), 99) > b:
            bad.append('%s (Chapter %d, %s): %s is in the wild from badge %s' % (e['id'], e['chapter'], e.get('giver'), e['species'], sp.get(e['species'], 'never')))
        if e['kind'] == 'type' and ty.get(e.get('type'), 99) > b:
            bad.append('%s (Chapter %d, %s): no wild %s type before badge %s' % (e['id'], e['chapter'], e.get('giver'), e['type'], ty.get(e['type'], 'never')))
    return bad


def main():
    ers = load()
    if '--check' in sys.argv:                  # reads only: nothing is planned or written
        bad = asks_too_early(ers)
        for b in bad: print('ASKS TOO EARLY: ' + b)
        print('plan_errands --check: %d errands, %d ask for something not catchable yet' % (len(ers), len(bad)))
        sys.exit(1 if bad else 0)
    by = PB.maps_json()
    specs = PB.spec_index()
    gone = PB.H.retired()
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'design', 'pokemon_by_badge.csv'), encoding='utf-8')))
    wild_by = {}
    types_by = {}
    for r in rows:
        if r['how'].startswith('wild'):
            wild_by.setdefault(int(r['badges']), set()).add(r['id'].split('_')[0])   # party_has checks the species, any form
            for t in r['types'].upper().split('/'): types_by.setdefault(int(r['badges']), set()).add(t)
    if '--skeleton' in sys.argv:
        for ch, n in sorted(QUOTA.items()):
            have = sum(1 for e in ers if e['chapter'] == ch)
            for i in range(have, n):
                # the number in an id is only a name (ER_C01_11 is a Chapter 2 errand), so take the first one nobody has:
                # reusing a written errand's id would replace it with a blank
                used = {e['id'] for e in ers}
                k = next(j for j in range(1, 1000) if 'ER_C%02d_%d' % (ch, j) not in used)
                ers.append({'id': 'ER_C%02d_%d' % (ch, k), 'kind': KINDS[(i + ch) % len(KINDS)], 'chapter': ch})
    rng = random.Random(20261222)
    taken, load_n, cache = {}, {}, {}
    wave = (yaml.safe_load(open(PE.SRC, encoding='utf-8')) or {}).get('events') or []
    for e in wave:
        taken.setdefault(e['map'], set()).add(tuple(e['cell'])); load_n[e['map']] = load_n.get(e['map'], 0) + 1
    for e in ers:
        for k in ('giver', 'to', 'lost'):
            if e.get(k + '_map'):
                taken.setdefault(e[k + '_map'], set()).add(tuple(e[k + '_cell'])); load_n[e[k + '_map']] = load_n.get(e[k + '_map'], 0) + 1
    shown = set()
    for e in ers:
        ch, b, kind = e['chapter'], e['chapter'] - 1, e['kind']
        if not e.get('giver_map'):
            e['giver_map'], e['giver_cell'] = place(by, specs, gone, cache, taken, load_n, b, ch, PE.PEOPLE, rng)
            if not e['giver_map']: raise SystemExit('plan_errands: no cell for %s' % e['id'])
            e['giver_spec'] = specs[e['giver_map']]
        if kind == 'deliver' and not e.get('to_map'):
            e['to_map'], e['to_cell'] = place(by, specs, gone, cache, taken, load_n, b, ch, PE.PEOPLE, rng, avoid=e['giver_map'])
            if not e['to_map']: raise SystemExit('plan_errands: nowhere to deliver for %s' % e['id'])
            e['to_spec'] = specs[e['to_map']]
        if kind == 'find' and not e.get('lost_map'):
            e['lost_map'], e['lost_cell'] = place(by, specs, gone, cache, taken, load_n, b, ch, PE.WILD | PE.PEOPLE, rng,
                                                  avoid=e['giver_map'])
            if not e['lost_map']: raise SystemExit('plan_errands: nowhere to lose it for %s' % e['id'])
            e['lost_spec'] = specs[e['lost_map']]
        if kind == 'fetch' and not e.get('item'):
            e['item'] = MART[zlib.crc32(e['id'].encode()) % len(MART)]
            e['qty'] = 2 + zlib.crc32(e['id'].encode()) % 3
        if kind == 'show' and not e.get('species'):
            near = sorted((wild_by.get(b, set()) | wild_by.get(b - 1, set())) - shown) or sorted(set().union(*[wild_by.get(k, set()) for k in range(b + 1)]) - shown)
            e['species'] = rng.choice(near); shown.add(e['species'])
        if kind == 'type' and not e.get('type'):
            have = sorted(set().union(*[types_by.get(k, set()) for k in range(b + 1)]))
            e['type'] = rng.choice(have)
        theme = PB.theme_of(by[e['giver_map']])
        e.setdefault('trial', TRIAL.get(theme, 'ELOWEN'))
        if not e.get('reward'):
            items = [list(x) for x in PB.ITEMS[ch][:1]]
            e['reward'] = {'money': 300 + 150 * b, 'items': items}
        e.setdefault('giver', '')
        e.setdefault('sprite', 'NPC %02d' % (1 + zlib.crc32((e['id'] + 'g').encode()) % 29))
        if kind == 'deliver':
            e.setdefault('to', '')
            e.setdefault('to_sprite', 'NPC %02d' % (1 + zlib.crc32((e['id'] + 't').encode()) % 29))
        e.setdefault('title', '')
        e.setdefault('summary', '')
        for k in NEEDS[kind]:
            e.setdefault(k, [] if k == 'offer' else '')
    save(ers)
    write_rb(ers, by)
    blank = [e['id'] for e in ers if not all(e.get(k) for k in NEEDS[e['kind']] + ['giver', 'title', 'summary'])
             or (e['kind'] == 'deliver' and not e.get('to'))]
    print('plan_errands: %d errands (%s); %d still need their lines' % (len(ers), ', '.join(
        '%d %s' % (sum(1 for e in ers if e['kind'] == k), k) for k in KINDS), len(blank)))
    for b in asks_too_early(ers): print('ASKS TOO EARLY: ' + b)
    if blank and '--strict' in sys.argv: sys.exit(1)


def rb(v): return PB.B.rb(v)


def say(who, text): return '[%s, :neutral, %s]' % (who, rb(text))


def write_rb(ers, by):
    Q = ['#===============================================================================',
         '# Prismfall Trials - 128 Errands (GENERATED by tools/content/plan_errands.py from design/content/errands.yaml)',
         '#-------------------------------------------------------------------------------',
         '# Short side quests on each chapter\'s maps (Reuben, 2026-12-20: more than Reborn / Rejuvenation at every point):',
         '# fetch an item every Poke Mart sells, show a species or a type, deliver to someone, find something lost. Each',
         '# giver calls pf_trial_talk(:<ID>); the talk rows are in 160_Talk_Errands.rb; story_zzz_errands.py places them.',
         '#===============================================================================',
         'tr = Prismfall::Trials']
    T = ['#===============================================================================',
         '# Prismfall Trials - 160 Talk rows for the errands (GENERATED by tools/content/plan_errands.py; 128 has the quests)',
         '#===============================================================================',
         'tr = Prismfall::Trials',
         'tr::TALK.merge!({']
    for e in ers:
        qid, kind, ch = e['id'], e['kind'], e['chapter']
        who = ':' + qid + '_G'
        name = e['giver']
        steps = {'ask': e['summary']}
        if kind == 'fetch':
            need = 'item_qty(:%s) >= %d' % (e['item'], e['qty'])
            turn = '{ :if => %s, :then => [{ :take => [:%s, %d] }, %s, { :complete => true }], :else => [%s] }' % (
                rb(need), e['item'], e['qty'], say(who, e['done']), say(who, e['waiting']))
        elif kind == 'show':
            turn = '{ :if => %s, :then => [%s, { :complete => true }], :else => [%s] }' % (
                rb('party_has(:%s)' % e['species']), say(who, e['done']), say(who, e['waiting']))
        elif kind == 'type':
            turn = '{ :if => %s, :then => [%s, { :complete => true }], :else => [%s] }' % (
                rb('party_has_type(:%s)' % e['type']), say(who, e['done']), say(who, e['waiting']))
        elif kind == 'deliver':
            steps = {'ask': e['summary'], 'report': 'Tell %s it was delivered.' % name}
            turn = '{ :if => %s, :then => [%s, { :complete => true }], :else => [%s] }' % (
                rb('quest_step(:SELF) == :report'), say(who, e['done']), say(who, e['waiting']))
        else:
            steps = {'ask': e['summary'], 'report': 'Bring it back to %s.' % name}
            turn = '{ :if => %s, :then => [%s, { :complete => true }], :else => [%s] }' % (
                rb('quest_step(:SELF) == :report'), say(who, e['done']), say(who, e['waiting']))
        offer = [say(who, l) for l in e['offer']]
        accept = e.get('accept') or "Thank you. I'll be right here."
        decline = e.get('decline') or "Another time, then."
        offer.append('{ :choice => "Help?", :options => [["I\'ll do it.", [{ :accept => true }, %s]], ["Not now.", [%s]]] }'
                     % (say(who, accept), say(who, decline)))
        scenes = ['    :offer => [%s]' % ', '.join(offer), '    :turnin => [%s]' % turn, '    :after => [%s]' % say(who, e['after'])]
        if kind == 'deliver':
            to = ':' + qid + '_T'
            scenes.append('    :handoff => [%s, { :step => :report }]' % say(to, e['handoff']))
        if kind == 'find':
            scenes.append('    :found => [%s, { :step => :report }]' % rb(e['found']))
        place = by[e['giver_map']]['name'].replace('"', "'")
        reward = '{ :money => %d, :items => [%s] }' % (e['reward']['money'], ', '.join('[:%s, %d]' % (i, n) for i, n in e['reward']['items']))
        Q.append('tr.quest(:%s, {' % qid)
        Q.append('  :trial => :%s, :title => %s, :giver => %s, :map => %d, :where => %s, :rank => 1, :points => 1,'
                 % (e['trial'], rb(e['title']), rb(name), e['giver_map'], rb(place)))
        Q.append('  :chapter => %d, :unlock => %s, :tags => [:errand, :%s], :summary => %s,'
                 % (ch, rb('badges >= %d' % (ch - 1)), kind, rb(e['summary'])))
        Q.append('  :steps => { %s },' % ', '.join(':%s => %s' % (k, rb(v)) for k, v in steps.items()))
        Q.append('  :reward => %s,' % reward)
        Q.append('  :scenes => {')
        Q.append(',\n'.join(scenes))
        Q.append('  } })')
        T.append('  :%s => { :rows => [' % qid)
        T.append('    [:%s, "quest_state(:SELF) == :available", :offer],' % qid)
        T.append('    [:%s, "quest_active(:SELF)", :turnin],' % qid)
        T.append('    [:%s, "quest_done(:SELF)", :after]] },' % qid)
        if kind == 'deliver':
            T.append('  :%s_TO => { :rows => [[:%s, "quest_step(:SELF) == :ask", :handoff]] },' % (qid, qid))
        if kind == 'find':
            T.append('  :%s_LOST => { :rows => [[:%s, "quest_step(:SELF) == :ask", :found]] },' % (qid, qid))
    T.append('})')
    sp = ['tr::SPEAKERS.merge!({'] + ['  :%s_G => %s,' % (e['id'], rb(e['giver'])) for e in ers] + \
         ['  :%s_T => %s,' % (e['id'], rb(e['to'])) for e in ers if e['kind'] == 'deliver'] + ['})']
    Q[8:8] = sp
    open(QUESTS_RB, 'w', encoding='utf-8').write('\n'.join(Q) + '\n')
    write_registry(ers, by)
    open(TALK_RB, 'w', encoding='utf-8').write('\n'.join(T) + '\n')


def write_registry(ers, by):
    """design/content/trial_events_errands.yaml: the errands' events in design/TRIAL_EVENTS.yaml's format (run_trials reads both)"""
    maps = {}

    def add(mid, ev):
        maps.setdefault(mid, {'name': by[mid]['name'], 'events': []})['events'].append(ev)
    for e in ers:
        q = e['id']
        add(e['giver_map'], {'name': 'ER ' + e['giver'], 'key': q, 'near': '(%d,%d)' % tuple(e['giver_cell']), 'sprite': e['sprite'],
                             'trigger': 'action', 'condition': 'var(102) >= %d' % e['chapter'],
                             'note': '%s (128_Quests_Errands.rb); placed by mapgen/layouts/story_zzz_errands.py.' % e['title']})
        if e['kind'] == 'deliver':
            add(e['to_map'], {'name': 'ER ' + e['to'], 'key': q + '_TO', 'near': '(%d,%d)' % tuple(e['to_cell']), 'sprite': e['to_sprite'],
                              'trigger': 'action', 'condition': 'quest_step(:%s) == :ask' % q, 'note': 'receives the delivery for %s.' % q})
        if e['kind'] == 'find':
            add(e['lost_map'], {'name': 'ER lost ' + q, 'key': q + '_LOST', 'near': '(%d,%d)' % tuple(e['lost_cell']),
                                'sprite': 'Object ball', 'trigger': 'action', 'condition': 'quest_step(:%s) == :ask' % q,
                                'note': 'the lost thing for %s.' % q})
    head = '# GENERATED by tools/content/plan_errands.py (the errands\' events, in design/TRIAL_EVENTS.yaml\'s format; run_trials reads both).\n'
    open(os.path.join(ROOT, 'design', 'content', 'trial_events_errands.yaml'), 'w', encoding='utf-8').write(
        head + yaml.dump({'maps': dict(sorted(maps.items()))}, sort_keys=False, allow_unicode=True, width=150))


if __name__ == '__main__':
    main()
