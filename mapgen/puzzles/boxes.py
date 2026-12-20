"""Puzzle boxes: small optional puzzles set into the world, each a proved state machine (Claude, 2026-12-20).

Reuben, 2026-12-20: "at every point i would love for us to have more content than reborn/rejuv at their respective
peaks, ensure this is happening" (tools/audit/content_by_chapter.py measures it). A box is a handful of devices on an
existing map (lamps, dials, bells, levers, pedestals, statues, a shrine) and a plaque that states its rule; solving it
pays an item or a Pokemon (design/CONTENT_BY_CHAPTER.md). Seven families, each a Reborn / Rejuvenation staple:

  toggle    lamps that switch themselves and their neighbours (Reborn's Corey, Lights Out)
  dials     dials that turn their neighbours too; set the plaque's symbols (Rejuvenation's statue rotation)
  sequence  ring the bells in the order the plaque gives by what each bell looks like (Reborn's Hardy, notes)
  levers    reversible levers that raise or lower several bars; bring every bar to the mark (Reborn's Shelly)
  swaps     levers that swap two pedestals' tokens; put the tokens in order (Rejuvenation's Kecleon board)
  logic     statues that all speak, and exactly one tells the truth (or lies); find the key (Reborn's Serra:
            a wrong pick hurts your team)
  riddle    a shrine asks a riddle with four answers (Rejuvenation's quiz show; a wrong answer hurts too)

The plan (mapgen/puzzles/boxes_plan.json, written by tools/content/plan_boxes.py: maps, cells, parameters, rewards) is
the one source: this module proves every box from it and writes the engine's data (Puzzles 009 reads
PrismfallPuzzles::BOXES); mapgen/layouts/story_zzz_boxes.py places the events. Every box is on Reset Puzzle.
"""
import json
import os
from .core import machine

HERE = os.path.dirname(os.path.abspath(__file__))
PLAN = os.path.join(HERE, 'boxes_plan.json')


def load_plan():
    if not os.path.exists(PLAN): return []
    return json.load(open(PLAN, encoding='utf-8'))['boxes']


# ---- the families' moves (the engine, Puzzles 009, does exactly this) ----------------------------------------------
def actions(b):
    f, p = b['family'], b['params']
    if f == 'toggle':
        def act(s):
            out = []
            for i, links in enumerate(p['links']):
                t = list(s)
                for j in links: t[j] ^= 1
                out.append(('lamp %d' % (i + 1), tuple(t)))
            return out
        return act, (lambda s: all(s))
    if f == 'dials':
        k = p['k']

        def act(s):
            out = []
            for i, links in enumerate(p['links']):
                t = list(s)
                for j in links: t[j] = (t[j] + 1) % k
                out.append(('dial %d' % (i + 1), tuple(t)))
            return out
        return act, (lambda s: list(s) == p['target'])
    if f == 'sequence':
        order = p['order']

        def act(s):
            pos = s[0]
            if pos >= len(order): return []
            return [('bell %d' % (i + 1), ((pos + 1,) if order[pos] == i else (0,))) for i in range(len(p['looks']))]
        return act, (lambda s: s[0] == len(order))
    if f == 'levers':
        n = len(p['target'])

        def act(s):
            h, d = list(s[:n]), list(s[n:])
            out = []
            for i, bars in enumerate(p['links']):
                delta = -1 if d[i] else 1
                if any(not 0 <= h[j] + delta <= p['top'] for j in bars): continue
                nh = list(h)
                for j in bars: nh[j] += delta
                nd = list(d); nd[i] = 1 - nd[i]
                out.append(('lever %d %s' % (i + 1, 'up' if d[i] else 'down'), tuple(nh + nd)))
            return out
        return act, (lambda s: list(s[:n]) == p['target'])
    if f == 'swaps':
        def act(s):
            out = []
            for i, (a, c) in enumerate(p['pairs']):
                t = list(s); t[a], t[c] = t[c], t[a]
                out.append(('lever %d' % (i + 1), tuple(t)))
            return out
        return act, (lambda s: list(s) == sorted(s))
    raise ValueError(f)


def truth(stmt, key):
    kind, x = stmt
    return {'me': key == x, 'not_me': key != x, 'is': key == x, 'not': key != x}[kind]


def logic_answers(p):
    """the statues the key can be under, given the statements and the rule"""
    n = len(p['statements'])
    want = 1 if p['rule'] == 'one_truth' else n - 1
    return [k for k in range(n) if sum(truth(st, k) for st in p['statements']) == want]


def prove(b):
    f = b['family']
    name = 'box %s (%s, map %d)' % (b['id'], f, b['map'])
    if f in ('logic', 'riddle'):
        if f == 'logic':
            ans = logic_answers(b['params'])
            ok = ans == [b['params']['answer']]
            return ok, ['%s %s: one statue fits the rule (%s)' % ('ok  ' if ok else 'FAIL', name, ans)]
        ok = 0 <= b['params']['answer'] < len(b['params']['choices'])
        return ok, ['%s %s: riddle with %d answers' % ('ok  ' if ok else 'FAIL', name, len(b['params']['choices']))]
    act, goal = actions(b)
    start = tuple(b['params']['start'])
    if goal(start): return False, ['FAIL %s: solved at the start' % name]
    ok, out = machine(name, start, act, goal, moves=b['params'].get('moves'))
    return ok, out


def shortest(b):
    """shortest solution length (the planner uses it to pick parameters)"""
    from collections import deque
    act, goal = actions(b)
    start = tuple(b['params']['start'])
    dist = {start: 0}; q = deque([start])
    while q:
        s = q.popleft()
        if goal(s): return dist[s]
        for _l, t in act(s):
            if t not in dist: dist[t] = dist[s] + 1; q.append(t)
    return None


def solve_path(b):
    """the devices to use, in order, for a shortest solution (the harness plays it through the engine)"""
    f, p = b['family'], b['params']
    if f == 'logic': return [p['answer']]
    if f == 'riddle': return [0]
    from collections import deque
    act, goal = actions(b)
    start = tuple(p['start'])
    back = {start: None}; q = deque([start])
    while q:
        s = q.popleft()
        if goal(s):
            path = []
            while back[s]: s, n = back[s]; path.append(n)
            return path[::-1]
        for lab, t in act(s):
            if t not in back: back[t] = (s, int(lab.split()[1]) - 1); q.append(t)
    return None


def boxes_ok():
    bad, lines = 0, []
    for b in load_plan():
        ok, out = prove(b)
        if ok and b.get('solution') != solve_path(b):
            ok, out = False, out + ['FAIL box %s: the solution in the plan is not the proved one' % b['id']]
        bad += 0 if ok else 1; lines += out
    return bad == 0, lines or ['ok   puzzle boxes: none planned']


EXTRA = [boxes_ok]
CHECKS = []
BOXES = [{'id': b['id'], 'map': b['map'], 'chapter': b['chapter'], 'prefix': 'Box %s ' % b['id'], 'mon': b.get('mon')}
         for b in load_plan()]
ROOMS = {}


def rb(v):
    if isinstance(v, bool): return 'true' if v else 'false'
    if v is None: return 'nil'
    if isinstance(v, (int, float)): return repr(v)
    if isinstance(v, str): return '"' + v.replace('\\', '\\\\').replace('"', '\\"').replace('#{', '\\#{') + '"'
    if isinstance(v, (list, tuple)): return '[' + ', '.join(rb(x) for x in v) + ']'
    if isinstance(v, dict): return '{ ' + ', '.join(':%s => %s' % (k, rb(x)) for k, x in v.items()) + ' }'
    raise TypeError(v)


def _ruby():
    plan = load_plan()
    if not plan: return ''
    L = ['# Puzzle boxes (mapgen/puzzles/boxes.py from boxes_plan.json): the engine is Puzzles 009.',
         'module PrismfallPuzzles',
         '  BOXES = {} if !const_defined?(:BOXES)']
    for b in plan:
        d = {'family': b['family'], 'map': b['map'], 'chapter': b['chapter'], 'name': b['name'], 'theme': b['theme'],
             'params': b['params'], 'texts': b['texts'], 'reward': b['reward']}
        L.append('  BOXES[:%s] = %s' % (b['id'], rb(d)))
    L += ['  BOXES.each do |id, b|',
          '    room(:"box_#{id}", { :name => b[:name], :map => b[:map], :home => false,',
          '                         :reset => { :proc => proc { PrismfallPuzzles::Box.reset(id) } } })',
          '  end if respond_to?(:room)',
          'end']
    return '\n'.join(L) + '\n'


RUBY = _ruby()
