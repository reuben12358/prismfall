#!/usr/bin/env python3
"""map_faults.py - go through every built map and list what's wrong with it (Reuben, 2026-12-14: "go thru every single
map in the game and focus on finding faults in it").

Reads maps_out/Data/Map*.rxdata with the safe pure-Python reader and the passability model of mapgen/reach.py (the
engine's own rules), plus the specs, PBS and the audio/graphics folders. Faults the other checks already own are left
to them (check_map_events: methods, items, trainers, graphics, transfer targets, Ruby; reach.py: events out of reach on
a map; break_hunt: event logic; validate_*: PBS). These are the ones nothing else looked at:

  unreached   a map the player can never get to from the new game, even with every field move (the
              tools/audit/field_reach.py walk), and why: no door leads in, or the door that does is cut off on its own
              map (only the map behind it leads back to it), or only a puzzle/script the walk can't follow does
  land        a transfer that puts the player off the map or inside something solid
  fly         a Fly spot (town map) or HealingSpot (blackout / Fly target) off the map or inside something solid
  void        a tile the player can walk onto that has no graphic on any layer (the player walks on black)
  badtile     a tile id past the end of its tileset
  overlap     two visible, solid events standing on the same tile with no condition between them
  text        a shown message that is a stage direction ("(...)" or "[...]"), a placeholder, a debug leak, mojibake, a
              broken \\pf[...] tag or code, an empty box
  audio       a BGM / BGS / ME / SE the map plays that isn't in the game
  encounter   a wild table nothing can trigger (Land with no grass and not a cave, Water with no water) or grass on a
              route with no Land table, or a table for a map that isn't built
  edge        map connections that don't agree with each other, or whose walkable edge runs into nothing
  door        an event named or drawn as a door / stairs / ladder / exit that has no transfer on any page

    python3 -I tools/audit/map_faults.py [--map N ...] [--kind KIND] [--all] [--summary]
Lines: `KIND map NNN "name": message`; [low] ones only with --all.  Exit 0 always (a hunting tool)."""
import argparse, collections, glob, json, os, re, sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, 'mapgen')
sys.path.insert(0, MAPGEN)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reach as R  # noqa: E402

KINDS = {}
BASE = '/home/claude/ref/ebdx_renovation'          # the base project, read as data (file names only)
GRASS = {2, 10, 14}                                 # Grass, TallGrass, SootGrass: land encounters
SURF = {5, 6, 7}                                    # DeepWater, StillWater, Water
DOORISH = re.compile(r'\b(door|doorway|stair|stairs|staircase|ladder|exit|entrance|warp|gate to|way out|lift)\b', re.I)
PLACEHOLDER = re.compile(r'\b(TODO|TBD|FIXME|XXX+|PLACEHOLDER|lorem ipsum|WIP|NYI|not yet implemented)\b|\?\?\?\?', re.I)
DEBUG = re.compile(r'(?<![\w$#{])(?:S\d{3}\b|V\d{3}\b|[$]game_\w+|pfm?_\w+\(|Map ?\d{3}\b|\(\d{3}\)|switch \d+|variable \d+|(?<![\w:]):[A-Z][A-Z0-9_]{2,}\b)')
MOJIBAKE = re.compile(r'Ã.|â€|Â |ï¿½|\ufffd')
CODES = re.compile(r'\\(?:pfb?\[[^\]]*\]|[A-Za-z]+\[[^\]]*\]|PN|pn|n|G|wt\[\d+\]|wtnp\[\d+\]|\.|\||!|\^|<|>|ts\[\d*\]|c\[\d+\]|b|r|l)')


def load_specs():
    out = []
    for f in sorted(glob.glob(os.path.join(MAPGEN, 'specs', '*.yaml'))):
        for d in yaml.safe_load_all(open(f, encoding='utf-8')):
            if isinstance(d, dict) and 'id' in d: out.append(d)
    return out


def messages(pg):
    """Every message a page shows: (text, where). Text commands (101 + 401 continuation lines), choices, and the
    _INTL("...") / plain string literal of pbMessage / pbConfirmMessage calls in scripts."""
    lst = pg.list; i = 0
    while i < len(lst):
        c = lst[i]
        if c.code == 101:
            txt = [str(c.parameters[0])]; j = i + 1
            while j < len(lst) and lst[j].code == 401: txt.append(str(lst[j].parameters[0])); j += 1
            yield ' '.join(txt), 'text'
            i = j; continue
        if c.code == 102:
            for ch in c.parameters[0] or []: yield str(ch), 'choice'
        i += 1
    s = R.scripts(pg)
    for mm in re.finditer(r'\bpb(?:Message|ConfirmMessage|ConfirmMessageSerious)\(\s*(?:_INTL\()?\s*"((?:[^"\\]|\\.)*)"', s):
        yield mm.group(1).replace('\\\\', '\\'), 'script'


def visible_text(t):
    t = re.sub(r'\[(?:emote|pose|act|portrait|bubble):[^\]]*\]\s?', '', t, flags=re.I)   # 014 / 018 inline tags
    t = re.sub(r'\\pf[epa]\[[^\]]*\]', '', t)
    t = CODES.sub('', t)
    t = re.sub(r'\\\\', '', t)
    return t.strip()


def audio_names():
    have = collections.defaultdict(set)
    for kind in ('BGM', 'BGS', 'ME', 'SE'):
        for d in (os.path.join(BASE, 'Audio', kind), os.path.join(ROOT, 'audio', kind), '/home/claude/run_trhA/Audio/' + kind):
            if os.path.isdir(d):
                for f in os.listdir(d): have[kind].add(os.path.splitext(f)[0].lower())
        # SE subfolders ("Anim/Water1")
        sd = os.path.join(BASE, 'Audio', kind)
        if os.path.isdir(sd):
            for dp, dn, fn in os.walk(sd):
                rel = os.path.relpath(dp, sd)
                for f in fn:
                    if rel != '.': have[kind].add((rel + '/' + os.path.splitext(f)[0]).lower())
    man = os.path.join(ROOT, 'audio', 'manifest.tsv')
    if os.path.exists(man):
        for line in open(man, encoding='utf-8'):
            p = line.rstrip('\n').split('\t')
            if len(p) >= 3 and p[1] in ('BGM', 'BGS', 'ME', 'SE'): have[p[1]].add(p[2].lower())
    return have


def fallback(kind, name, have):
    """What plugins/Prismfall Core/050_SoundFallbacks.rb plays for a missing sound, or None."""
    src = open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '050_SoundFallbacks.rb'), encoding='utf-8').read()
    if kind == 'SE':
        for k, f, n in re.findall(r'"([^"]+)"\s*=>\s*\["(SE|ME)",\s*"([^"]+)"\]', src):
            if k == name and n.lower() in have[f]: return '%s "%s"' % (f, n)
        alt = name[5:] if name.startswith('Anim/') else 'Anim/' + name
        if alt.lower() in have['SE']: return 'SE "%s"' % alt
        mm = re.match(r'Cries/(.+)_\d+$', name)
        if mm and ('cries/' + mm.group(1).lower()) in have['SE']: return 'SE "Cries/%s"' % mm.group(1)
    if kind == 'BGS':
        for k, n in re.findall(r'"([^"]+)"\s*=>\s*"([^"]+)"', src):
            if k == name and n.lower() in have['BGS']: return 'BGS "%s"' % n
    return None


def portrait_ids():
    d = os.path.join(ROOT, 'graphics', 'Portraits')
    ids = set()
    if os.path.isdir(d):
        for f in os.listdir(d):
            ids.add(os.path.splitext(f)[0].split('_')[0].upper())
            ids.add(os.path.splitext(f)[0].upper())
    return ids


def encounters():
    out = collections.defaultdict(set)
    path = os.path.join(ROOT, 'pbs', 'encounters.txt')
    cur = None
    for line in open(path, encoding='utf-8-sig'):
        m = re.match(r'^\[(\d+)(?:\s*,\s*\d+)?\]', line)
        if m: cur = int(m.group(1)); continue
        m = re.match(r'^([A-Z][A-Za-z]+)\s*$', line)
        if m and cur is not None: out[cur].add(m.group(1))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--map', type=int, nargs='*')
    ap.add_argument('--kind')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--summary', action='store_true')
    ap.add_argument('--md', help='also write the findings as a Markdown report to this path')
    a = ap.parse_args()
    specs = load_specs()
    by_id = {s['id']: s for s in specs}
    RC = R.Reach(specs)
    maps = RC.maps
    sel = sorted(m for m in maps if not a.map or m in a.map)
    out = []

    def report(kind, mid, msg, conf='high'):
        if a.kind and kind != a.kind: return
        if conf != 'high' and not a.all: return
        out.append((kind, mid, '%-9s map %03d "%s": %s%s' % (kind, mid, by_id.get(mid, {}).get('name', '?'), msg,
                                                            '' if conf == 'high' else '  [low]')))

    def standable(mid, x, y):
        V = RC.view(mid)
        if not V.valid(x, y): return False
        if V.ok(x, y, 0, True): return True
        # the tile of a door / warp event: the engine puts the player on it and they step off
        return any(R.is_door(e) or any(c.code == 201 for p in e.pages for c in p.list) for e in V.at.get((x, y), []))

    # ---- unreached --------------------------------------------------------------------------------------------
    if not a.kind or a.kind == 'unreached':
        import field_reach as F
        W = F.World()
        fb = F.field_badges()
        seeds = sorted(W.rc.seeds.get(109)) or [(10, 10)]
        visited, _traps, done = W.explore(frozenset(fb), (109, seeds[0][0], seeds[0][1], 'new game'))
        # plugin code that moves the player onto a map by number (a fall in a puzzle, a dojo)
        plug = {}
        for f in glob.glob(os.path.join(ROOT, 'plugins', '**', '*.rb'), recursive=True) + \
                glob.glob(os.path.join(MAPGEN, 'ruby', '*.rb')):
            t = open(f, encoding='utf-8', errors='replace').read()
            for mm in re.finditer(r'player_new_map_id\s*=\s*(\d+)', t): plug[int(mm.group(1))] = os.path.basename(f)
        swaps_in = collections.defaultdict(list)
        for mid, m in maps.items():
            for ev, tm, fix in R.swaps(m): swaps_in[tm].append(mid)
        for mid in sel:
            if mid in visited or mid == 990: continue                    # 990: the developer test arena
            ins = [(src, ev) for src in maps for ev, tm, x, y in W.exits.get(src, []) if tm == mid and src != mid]
            from_reached = [(src, ev) for src, ev in ins if src in visited]
            if mid in plug:
                report('unreached', mid, 'only %s moves the player here (a scripted fall or ride the walk can\'t follow)'
                       % plug[mid], 'low'); continue
            if swaps_in.get(mid) or any(RC.why(src) for src, _ in from_reached):
                report('unreached', mid, 'only through a puzzle room (%s) the walk can\'t model'
                       % ', '.join(str(s) for s in sorted(set(swaps_in.get(mid, []) + [s for s, _ in from_reached]))), 'low')
                continue
            if from_reached:
                src, ev = from_reached[0]
                report('unreached', mid, 'the way in, "%s" on map %d (%s) at %d,%d, is cut off on that map: no walk from '
                       'its other entrances gets to it' % (ev.name, src, by_id.get(src, {}).get('name', '?'), ev.x, ev.y))
            elif ins:
                report('unreached', mid, 'only reached from maps that are themselves unreachable (%s)'
                       % ', '.join(sorted({str(s) for s, _ in ins})))
            else:
                report('unreached', mid, 'nothing in the game leads here (no door, warp, edge, dive spot or script)')

    # ---- per map ----------------------------------------------------------------------------------------------
    have_audio = audio_names() if (not a.kind or a.kind == 'audio') else None
    pids = portrait_ids()
    enc = encounters()
    global KINDS
    try:
        d = json.load(open(os.path.join(ROOT, 'design', 'maps.json'), encoding='utf-8'))
        items = d if isinstance(d, list) else d.get('maps', d)
        if isinstance(items, dict): items = [dict(v, id=k) for k, v in items.items()]
        KINDS = {int(m['id']): m.get('kind') for m in items if str(m.get('id', '')).isdigit()}
    except (OSError, ValueError):
        KINDS = {}
    for mid in sel:
        m = maps[mid]; V = RC.view(mid); spec = by_id.get(mid, {})
        npass = len(V.pas)
        # badtile / void
        if not a.kind or a.kind in ('badtile', 'void'):
            bad = 0
            for z in range(3):
                for y in range(V.H):
                    for x in range(V.W):
                        t = int(V.L[z, y, x])
                        if t >= npass: bad += 1
            if bad: report('badtile', mid, '%d tile(s) past the end of tileset %d (%d tiles)' % (bad, m.tileset_id, npass))
            if not a.kind or a.kind == 'void':
                seen, _start = RC.solve(mid)
                void = sorted((x, y) for (x, y) in seen if V.valid(x, y) and all(int(V.L[z, y, x]) == 0 for z in range(3)))
                if void:
                    report('void', mid, '%d walkable tile(s) with nothing drawn, e.g. %s' % (len(void), ', '.join('%d,%d' % c for c in void[:4])),
                           'low' if RC.why(mid) else 'high')
        # land
        if not a.kind or a.kind == 'land':
            for ev, pg, tm, x, y in R.transfers(m):
                tm = mid if tm is None else tm
                if tm not in maps: continue
                T = RC.view(tm)
                if not T.valid(x, y):
                    report('land', mid, '"%s" at %d,%d sends the player to %d,%d on map %d, off the map (%dx%d)' % (
                        ev.name, ev.x, ev.y, x, y, tm, T.W, T.H))
                elif not standable(tm, x, y) and not (T.water(x, y) and re.search(r'surf|dive|Surface', ev.name + R.scripts(pg), re.I)):
                    report('land', mid, '"%s" at %d,%d puts the player inside something solid at %d,%d on map %d (%s)' % (
                        ev.name, ev.x, ev.y, x, y, tm, by_id.get(tm, {}).get('name', '?')), 'low' if RC.why(tm) else 'high')
        # overlap
        if not a.kind or a.kind == 'overlap':
            for (x, y), evs in V.at.items():
                solid = [e for e in evs if e.pages and not R.has_cond(e.pages[0]) and not e.pages[0].through and
                         (e.pages[0].graphic.character_name or e.pages[0].graphic.tile_id > 0)]
                if len(solid) > 1:
                    report('overlap', mid, '%s stand on the same tile %d,%d' % (' and '.join('"%s"' % e.name for e in solid), x, y))
        # door
        if not a.kind or a.kind == 'door':
            for ev in m.events.values():
                if not DOORISH.search(re.sub(r'\([^)]*\)|^Echo \d+:.*|^Lift \w+$', '', ev.name or '')): continue
                if re.search(r'sign|plaque|guard|keeper|clerk|attendant|man\b|woman|girl|boy', ev.name, re.I): continue
                cs = [p.graphic.character_name for p in ev.pages if p.graphic.character_name]
                if cs and not any(re.search(r'door|stair|ladder|gate|lift|hatch|warp', c, re.I) for c in cs): continue
                has = any(c.code == 201 for p in ev.pages for c in p.list) or any(
                    re.search(r'player_new_map_id|moveto|pfp_ride|pfp_swap_map|transfer|warp|pfm_il3', R.scripts(p)) for p in ev.pages)
                if not has:
                    shows = any(p.list and len(p.list) > 1 for p in ev.pages)
                    report('door', mid, '"%s" at %d,%d is named like a way through but never moves the player%s' % (
                        ev.name, ev.x, ev.y, '' if shows else ' (and does nothing)'), 'high' if not shows else 'low')
        # text (not on the developer test arena, which names its fields on purpose)
        if (not a.kind or a.kind == 'text') and mid != 990:
            seen_t = set()
            for ev in m.events.values():
                for pi, pg in enumerate(ev.pages):
                    for raw, where in messages(pg):
                        key = (ev.id, raw)
                        if key in seen_t: continue
                        seen_t.add(key)
                        v = visible_text(raw)
                        tag = '"%s" p%d' % (ev.name, pi + 1)
                        short = (v[:70] + '...') if len(v) > 70 else v
                        if where != 'choice' and not v and not re.search(r'\\(se|me|wt|wtnp)\[', raw):
                            report('text', mid, '%s shows an empty message box' % tag, 'low'); continue
                        body = re.sub(r'^[^:]{1,40}:\s*', '', v) if re.match(r'^[^:(\[]{1,40}:\s', v) else v
                        if re.match(r'^\s*[(\[]', body) and not re.match(r'^\s*\[\s*[A-Z ]+\s*\]', body):
                            report('text', mid, '%s shows a stage direction in a box: "%s"' % (tag, short))
                        if PLACEHOLDER.search(v):
                            report('text', mid, '%s placeholder text: "%s"' % (tag, short))
                        dm = DEBUG.search(re.sub(r'#\{[^}]*\}', '', v))
                        if dm:
                            i0 = max(0, dm.start() - 30)
                            report('text', mid, '%s debug text shown to the player (%s): "...%s..."' % (tag, dm.group(0), v[i0:dm.end() + 30]))
                        if MOJIBAKE.search(raw):
                            report('text', mid, '%s broken characters (mojibake): "%s"' % (tag, short))
                        if re.search(r'\\pfb?\[[^\]]*$', raw) or re.search(r'(?<!\\)\\(?![A-Za-z.|!^<>\\\[])', raw):
                            report('text', mid, '%s broken message code: "%s"' % (tag, raw[:70]), 'low')
                        if v.count('"') % 2 == 1 or v.count('\u201c') != v.count('\u201d'):
                            report('text', mid, '%s unbalanced quotes: "%s"' % (tag, short), 'low')
                        if '  ' in v.strip():
                            report('text', mid, '%s doubled space: "%s"' % (tag, short), 'low')
                        for pm in re.finditer(r'\\pfb?\[\s*([A-Za-z0-9_]+)', raw):
                            pid = pm.group(1).upper()
                            if pid not in pids and not pid.startswith('PLAYER'):
                                report('text', mid, '%s speaker %s has no portrait art (a silhouette or the trainer '
                                       'sprite stands in)' % (tag, pid), 'low')
        # audio
        if have_audio is not None:
            plays = []
            if getattr(m, 'autoplay_bgm', False) and m.bgm and m.bgm.name: plays.append(('BGM', m.bgm.name, 'map BGM'))
            if getattr(m, 'autoplay_bgs', False) and m.bgs and m.bgs.name: plays.append(('BGS', m.bgs.name, 'map BGS'))
            for ev in m.events.values():
                for pg in ev.pages:
                    for c in pg.list:
                        k = {241: 'BGM', 245: 'BGS', 249: 'ME', 250: 'SE'}.get(c.code)
                        if k and c.parameters and getattr(c.parameters[0], 'name', ''):
                            plays.append((k, c.parameters[0].name, '"%s"' % ev.name))
                    for mm in re.finditer(r'\bpb(SE|BGM|ME|BGS)Play\(\s*"([^"]+)"', R.scripts(pg)):
                        plays.append((mm.group(1), mm.group(2), '"%s"' % ev.name))
            missing = collections.OrderedDict()
            for k, name, who in plays:
                if name.lower() not in have_audio[k] and os.path.splitext(name)[0].lower() not in have_audio[k]:
                    missing.setdefault((k, name), who)
            for (k, name), who in missing.items():
                fb = fallback(k, name, have_audio)
                if fb: report('audio', mid, '%s plays %s "%s", which isn\'t in the game (050_SoundFallbacks plays %s)'
                              % (who, k, name, fb), 'low')
                else: report('audio', mid, '%s plays %s "%s", which isn\'t in the game' % (who, k, name))
        # encounters
        if not a.kind or a.kind == 'encounter':
            types = enc.get(mid, set())
            tags = collections.Counter()
            for y in range(V.H):
                for x in range(V.W):
                    for z in (2, 1, 0):
                        t = int(V.L[z, y, x])
                        if t == 0: continue
                        tg = V.tag(t)
                        if tg in (0, 13, 15): continue
                        tags[tg] += 1; break
            seen, _st = RC.solve(mid)
            grass_reached = sum(1 for (x, y) in seen if V.valid(x, y) and any(
                V.tag(int(V.L[z, y, x])) in GRASS for z in (2, 1, 0) if int(V.L[z, y, x])))
            land = {t for t in types if t.startswith('Land')}
            if land and 'Cave' not in types and grass_reached == 0:
                report('encounter', mid, 'has a %s table but no grass the player can walk in: nothing ever appears'
                       % '/'.join(sorted(land)))
            water_cells = sum(tags[t] for t in SURF)
            if 'Water' in types and water_cells == 0:
                report('encounter', mid, 'has a Water table but no surfable water')
            outdoor = (spec.get('metadata') or {}).get('Outdoor')
            if grass_reached >= 12 and not land and 'Cave' not in types and outdoor:
                route = KINDS.get(mid) == 'route'
                report('encounter', mid, '%d tiles of grass the player walks through, and no Land table: the grass is '
                       'empty%s' % (grass_reached, ' on a route' if route else ''), 'high' if route else 'low')
    # encounter tables for maps that don't exist
    if (not a.kind or a.kind == 'encounter') and not a.map:
        for emid in sorted(enc):
            if emid not in maps: report('encounter', emid, 'pbs/encounters.txt has a table for map %d, which isn\'t built' % emid)

    # ---- fly spots --------------------------------------------------------------------------------------------
    if not a.kind or a.kind == 'fly':
        tm = os.path.join(ROOT, 'pbs', 'town_map.txt')
        for line in open(tm, encoding='utf-8'):
            if not line.startswith('Point'): continue
            f = [v.strip() for v in line.split('=', 1)[1].split(',')]
            if len(f) >= 7 and f[4] and f[5] and f[6]:
                fm, fx, fy = int(f[4]), int(f[5]), int(f[6])
                if fm not in maps: report('fly', fm, 'the town map\'s "%s" flies to map %d, which isn\'t built' % (f[2], fm)); continue
                if a.map and fm not in a.map: continue
                if not standable(fm, fx, fy):
                    report('fly', fm, 'the town map\'s "%s" Fly spot %d,%d is off the map or inside something solid' % (f[2], fx, fy))
        for s in specs:
            hs = (s.get('metadata') or {}).get('HealingSpot')
            if not hs or (a.map and s['id'] not in a.map): continue
            hm, hx, hy = int(hs[0]), int(hs[1]), int(hs[2])
            if hm not in maps: report('fly', s['id'], 'HealingSpot points at map %d, which isn\'t built' % hm)
            elif not standable(hm, hx, hy):
                report('fly', s['id'], 'HealingSpot %d,%d on map %d (where a blackout or Fly lands) is off the map or '
                       'inside something solid' % (hx, hy, hm))

    # ---- edges ------------------------------------------------------------------------------------------------
    if not a.kind or a.kind == 'edge':
        decl = collections.defaultdict(list)
        for s in specs:
            for c in s.get('connections', []) or []:
                d = c['dir'][0].upper()
                decl[(s['id'], d, c['to'])].append((int(c.get('offset', 0)), int(c.get('to_offset', 0))))
        for (aid, d, bid), offs in sorted(decl.items()):
            back = {'N': 'S', 'S': 'N', 'W': 'E', 'E': 'W'}[d]
            rev = decl.get((bid, back, aid))
            if rev and (rev[0][1], rev[0][0]) != offs[0] and aid < bid:
                report('edge', aid, 'its %s edge to map %d says offsets %d/%d, but map %d says %d/%d back: the build keeps '
                       'one, so one side lines up wrong' % (d, bid, offs[0][0], offs[0][1], bid, rev[0][0], rev[0][1]))
            if aid not in maps or bid not in maps or (a.map and aid not in a.map and bid not in a.map): continue
            A, B = RC.view(aid), RC.view(bid)
            off = offs[0][1] - offs[0][0]
            seenA, _ = RC.solve(aid)
            edge = [(x, 0) for x in range(A.W)] if d == 'N' else [(x, A.H - 1) for x in range(A.W)] if d == 'S' else \
                [(0, y) for y in range(A.H)] if d == 'W' else [(A.W - 1, y) for y in range(A.H)]
            dead = []
            for (x, y) in edge:
                if (x, y) not in seenA: continue
                along = x if d in 'NS' else y
                t = along + off
                lim = B.W if d in 'NS' else B.H
                if not (0 <= t < lim):
                    dead.append(along); continue
                bx, by = (t, B.H - 1) if d == 'N' else (t, 0) if d == 'S' else (B.W - 1, t) if d == 'W' else (0, t)
                if not B.ok(bx, by, 0, True): dead.append(along)
            if dead:
                report('edge', aid, '%d tile(s) of its walkable %s edge (at %s) step onto nothing or a wall on map %d (%s)'
                       % (len(dead), d, ','.join(str(v) for v in dead[:6]) + ('...' if len(dead) > 6 else ''), bid,
                          by_id.get(bid, {}).get('name', '?')), 'low')

    order = ['unreached', 'land', 'fly', 'void', 'badtile', 'door', 'edge', 'overlap', 'encounter', 'audio', 'text']
    out.sort(key=lambda r: (order.index(r[0]) if r[0] in order else 99, r[1]))
    if a.md:
        write_md(a.md, out, len(sel))
        if not a.map and not a.kind:
            dead = {'unreached': sorted(mid for k, mid, line in out if k == 'unreached' and not line.endswith('[low]')),
                    'dead_tables': {str(mid): sorted(re.search(r'has an? ([\w/]+) table', line).group(1).split('/'))
                                    for k, mid, line in out if k == 'encounter' and 'table but no' in line
                                    and re.search(r'has an? ([\w/]+) table', line)}}
            json.dump(dead, open(os.path.join(ROOT, 'design', 'map_faults.json'), 'w'), indent=1, sort_keys=True)
    if a.summary:
        c = collections.Counter(k for k, _, _ in out)
        for k in order:
            if c[k]: print('%-9s %d' % (k, c[k]))
    else:
        for _, _, line in out: print(line)
    print('map_faults: %d finding(s) on %d map(s)' % (len(out), len(sel)))


WHY = {
    'unreached': 'Maps the player can never reach from a new game, even with every field move.',
    'land': 'Transfers that put the player off the map or inside something solid.',
    'fly': 'Fly spots and HealingSpots off the map or inside something solid.',
    'void': 'Walkable tiles with nothing drawn on them.',
    'badtile': 'Tiles past the end of their tileset.',
    'door': 'Events named or drawn as a way through that never move the player.',
    'edge': 'Map connections that disagree, or walkable edges that lead into nothing.',
    'overlap': 'Two visible solid events on one tile.',
    'encounter': 'Wild tables nothing can trigger, and grass with no wild Pokemon.',
    'audio': 'Sounds the maps play that are not in the game.',
    'text': 'Messages the player sees that break the house rules or show developer shorthand.',
}


def write_md(path, out, nmaps):
    order = list(WHY)
    high = [r for r in out if not r[2].endswith('[low]')]
    low = [r for r in out if r[2].endswith('[low]')]
    L = ['# Map faults', '',
         'Generated by `python3 -I tools/audit/map_faults.py --all --md docs/MAP_FAULTS.md` over the %d built maps '
         '(maps_out/Data). Re-run it after map work; fixed lines drop out. "Low" lines are likely harmless or need a '
         'person to judge.' % nmaps, '', '| Kind | Faults | Low |', '|---|---|---|']
    for k in order:
        h = sum(1 for r in high if r[0] == k); l_ = sum(1 for r in low if r[0] == k)
        if h or l_: L.append('| %s | %d | %d |' % (k, h, l_))
    for title, rows in (('Faults', high), ('Low', low)):
        L += ['', '## ' + title]
        for k in order:
            rs = [r for r in rows if r[0] == k]
            if not rs: continue
            if title == 'Low' and k == 'door':
                L += ['', '### door (%d)' % len(rs), '', 'Doors that only say they are locked (houses you can\'t enter). By '
                      'design as far as the maps show; listed by `--kind door --all`.']
                continue
            if title == 'Low' and k == 'audio':
                c = collections.Counter(re.search(r'plays (\w+ "[^"]+"), which.*?plays ([^)]*)\)', r[2]).groups()
                                        for r in rs if re.search(r'plays (\w+ "[^"]+"), which.*?plays ([^)]*)\)', r[2]))
                L += ['', '### audio (%d)' % len(rs), '', 'Missing sounds the maps play; 050_SoundFallbacks.rb plays a stock '
                      'sound instead. Make the real file to replace the stand-in.', '', '| Asked for | Plays | Uses |',
                      '|---|---|---|']
                L += ['| %s | %s | %d |' % (a_, b_, n) for (a_, b_), n in c.most_common()]
                continue
            L += ['', '### %s (%d)' % (k, len(rs)), '', WHY[k], '']
            for _, mid, line in rs:
                mm = re.match(r'\S+\s+map \d+ "([^"]*)": (.*)$', line)
                nm, body = (mm.group(1), mm.group(2)) if mm else ('', line)
                body = re.sub(r'\s+\[low\]$', '', body)
                L.append('- **%03d %s**: %s' % (mid, nm, body.replace('|', '/')))
    open(path, 'w', encoding='utf-8').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
