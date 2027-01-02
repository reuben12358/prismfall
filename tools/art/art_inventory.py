#!/usr/bin/env python3
"""art_inventory.py : what on the PF Rejuv sheet was made by code, what is a real drawing, and how much of the game each covers.  (Claude 2027-01-01)

Reuben's rule (2027-01-01): no pixel art made by code.  This makes and changes no picture.  It reads the sheet, the stamp tables, the
tools that wrote them, the sheet's history in git and every drawn map, and writes:

    mapgen/data/art_inventory.json      for tools (tools/art/install_piece.py reads it)
    design/ART_INVENTORY.md             for people
    docs/art_inventory/*.png            one contact sheet a family, and the stand-in candidates, side by side   (--no-pictures skips them)
    gemini_recommends/2027-01-01_real-art-for-every-code-made-piece/REQUEST.md     one row a piece

    python3 -I tools/art/art_inventory.py [--no-pictures]

Safe to run again after more maps are drawn: every count comes from mapgen/data/raw/*.npy and mapgen/natural/done.txt as they stand.

How a tile is judged.  Nothing is assumed from a name:
  * the sheet as rcompose.py first pasted it from the games is in git (PRISTINE below).  A tile that is the same today is real art as it came.
  * a tile whose outline is the same but whose colours differ was recoloured by mapgen/gen5_reskin.py, which went over the whole sheet.
  * a tile that one of our tools lists as its own (house_tiles.json, house_roofs.json, natural_tints.json, rj_custom.json, stamps_rjc.json)
    belongs to that tool; a kit's piece whose outline changed since was redrawn, and is a plate if it equals art/tileset_plates/NAME.png.
The games' own folders (mapgen/rref.py GAMES) are not on this machine, so "against its source" means against that first copy in git."""
import collections, contextlib, glob, importlib, io, json, math, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(ROOT, 'mapgen', 'data')
sys.path[:0] = [os.path.join(ROOT, 'mapgen'), os.path.join(ROOT, 'mapgen', 'layouts')]
SHEET = os.path.join(ROOT, 'graphics', 'Tilesets', 'PF Rejuv.png'); REL = 'graphics/Tilesets/PF Rejuv.png'
CACHE = os.environ.get('ART_CACHE', '/tmp/prismfall_art'); NT = 28560
# The first commit that holds the sheet.  Its maps_out copy is the sheet exactly as rcompose.py pasted it together; its graphics copy had
# already been through gen5_reskin.py (same outlines, every colour moved).  Later commits overwrite both.
PRISTINE = ('de80f2ed', 'maps_out/Graphics/Tilesets/PF Rejuv.png')
OUT_JSON = os.path.join(D, 'art_inventory.json'); OUT_MD = os.path.join(ROOT, 'design', 'ART_INVENTORY.md'); PICS = os.path.join(ROOT, 'docs', 'art_inventory')
REQ = os.path.join(ROOT, 'gemini_recommends', '2027-01-01_real-art-for-every-code-made-piece'); LEDGER = os.path.join(D, 'real_art.json')

# class: (family for people, who made it, how, code-made?)   None = not known from the repo
CLASSES = collections.OrderedDict([
    ('as_came',   ('Real art, as it came', 'the source game', 'untouched', False)),
    ('installed', ('Real art, put in by install_piece.py', 'tools/art/install_piece.py', 'a picture cut into its tiles, no pixel changed', False)),
    ('real',      ('Real art, recoloured by the whole-sheet regrade', 'the source game, then mapgen/gen5_reskin.py', 'a real drawing recoloured', False)),
    ('ported',    ('Real art ported from tileset 33, recoloured by the regrade', 'mapgen/rcustom.py (copies), then gen5_reskin.py', 'a real drawing recoloured', False)),
    ('copy',      ('Real tiles copied to a second number', 'tools/art/hand_bits.py', 'a real drawing copied; only its walk flags differ', False)),
    ('plate',     ('Plates from 2026-12-02 (art/tileset_plates)', 'made outside the repo and pasted in by Gemini', 'not known from the repo: a model or a script', None)),
    ('houses',    ('Houses painted by tools/art/houses', 'tools/art/houses/*.py through hand_houses.py', 'painted from nothing', True)),
    ('shadow',    ('Ground shadows', 'tools/art/hand_houses.py', 'a see-through shape made from nothing', True)),
    ('kit',       ('Kit drawings', 'the kits (rdraw, tdraw, ndraw, gdraw, cdraw, mdraw, ldraw)', 'drawn from nothing', True)),
    ('kit_redrawn', ('Kit pieces redrawn since', 'a later pass (see the commit named)', 'redrawn by a script, or a plate that was changed after', True)),
    ('recolour',  ('Real art recoloured by rcustom.py', 'mapgen/rcustom.py (snowify, chalkify, silkwrap, dyegrass)', 'a real drawing recoloured', True)),
    ('roofs',     ('Log houses with recoloured roofs', 'tools/art/house_roofs.py', 'a real drawing recoloured', True)),
    ('tints',     ('Rock, trees and paving recoloured', 'tools/art/tint_natural.py', 'a real drawing recoloured', True)),
    ('bits',      ('Small things from hand_bits.py', 'tools/art/hand_bits.py', 'see each piece', True)),
    ('retired',   ('Old house fronts, on no map any more', 'kits and plates, replaced by tools/art/houses', 'left on the sheet, unused', True)),
    ('changed',   ('Real tiles whose outline changed', 'see the commit named', 'a real drawing altered', True)),
    ('unknown',   ('Nobody claims it', 'see the commit named', 'not known', None))])
BITS = [('vb_', 'a real drawing cut up and put together, with bells drawn by code'), ('gd_spire_rose', 'a code-made piece recoloured'), ('st_', 'a real drawing recoloured'),
        ('mix_', 'a see-through wash made from nothing'), ('dy_', 'a see-through wash made from nothing'), ('wf_', 'real ground darkened by code'), ('rk_', 'a real drawing recoloured'),
        ('bs_', 'a code-made piece recoloured'), ('tg_', 'a real drawing recoloured')]
KITS = [('rdraw.py', 'rdraw', 'pieces'), ('rdraw.py', 'rdraw', 'pieces_late'), ('rdraw.py', 'rdraw', 'pieces_late2'), ('gdraw.py', 'gdraw', 'pieces'), ('ndraw.py', 'ndraw', 'pieces'),
        ('cdraw.py', 'cdraw', 'pieces'), ('mdraw.py', 'mdraw', 'pieces'), ('ldraw.py', 'ldraw', 'pieces'), ('tdraw.py', 'tdraw', 'city_pieces')]


def git(*a, text=False): return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=text).stdout
def cut(img):
    """a sheet as [tile, 32, 32, 4], tile 0 being id 384"""
    a = np.array(img.convert('RGBA')); rows = min(a.shape[0] // 32, NT // 8); out = np.zeros((NT, 32, 32, 4), np.uint8)
    out[:rows * 8] = a[:rows * 32].reshape(rows, 32, 8, 32, 4).transpose(0, 2, 1, 3, 4).reshape(rows * 8, 32, 32, 4); return out
def at(rev, path): return cut(Image.open(io.BytesIO(git('show', '%s:%s' % (rev, path)))))


def pristine():
    p = os.path.join(CACHE, 'pristine_%s.npy' % PRISTINE[0]); os.makedirs(CACHE, exist_ok=True)
    if not os.path.exists(p): np.save(p, at(*PRISTINE))
    return np.load(p)


def history():
    """for every tile, the last commit that changed it: (index into commits), and the commits [hash, date, subject]"""
    revs = [l.split('|', 2) for l in git('log', '--format=%h|%ad|%s', '--date=short', '--reverse', '--', REL, text=True).strip().split('\n')]
    pj, pn = os.path.join(CACHE, 'hist.json'), os.path.join(CACHE, 'hist.npy'); done, last = [], np.full(NT, -1, np.int16)
    if os.path.exists(pj) and os.path.exists(pn):
        d = json.load(open(pj))
        if d == [r[0] for r in revs][:len(d)]: done, last = d, np.load(pn)
    prev = at(done[-1], REL).reshape(NT, -1) if done else None
    for i in range(len(done), len(revs)):
        a = at(revs[i][0], REL).reshape(NT, -1); ch = (a != prev).any(1) if prev is not None else a.any(1); last[ch] = i; prev = a
    json.dump([r[0] for r in revs], open(pj, 'w')); np.save(pn, last); return last, revs


def ints(v):
    """every tile number inside a nest of lists and dicts"""
    if isinstance(v, bool): return
    if isinstance(v, int):
        if 384 <= v < 384 + NT: yield v
    elif isinstance(v, dict):
        for x in v.values(): yield from ints(x)
    elif isinstance(v, (list, tuple)):
        for x in v: yield from ints(x)


def kit_names(names):
    """which kit draws each name: found by asking each kit for its pieces (nothing is written).  A kit that can't run here is named by elimination"""
    got, failed = {}, []
    for label, mod, fn in KITS:
        try:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()): ns = list(getattr(importlib.import_module(mod), fn)())
        except BaseException as e: failed.append('%s %s() (%s)' % (label, fn, type(e).__name__)); continue
        for n in ns: got.setdefault(n, label)
    rest = 'tdraw.py' if any(f.startswith('tdraw.py') for f in failed) and len([f for f in failed if not f.startswith('gdraw')]) == 1 else 'a kit that could not be run here'
    return {n: got.get(n, rest + ' (by elimination)') for n in names}, failed


def chapters():
    """the first chapter whose script touches a map: mapgen/layouts/story_reboot_chN.py, then design/WALKTHROUGH.md"""
    ch = {}
    for f in glob.glob(os.path.join(ROOT, 'mapgen', 'layouts', 'story_reboot_ch*.py')):
        n = int(re.search(r'ch(\d+)\.py', f)[1])
        for m in re.findall(r"patch\('(\d{3})", open(f, encoding='utf-8').read()): ch[int(m)] = min(ch.get(int(m), 99), n)
    p = os.path.join(ROOT, 'design', 'WALKTHROUGH.md')
    if os.path.exists(p):
        for sec in re.split(r'(?m)^## Chapter ', open(p, encoding='utf-8').read())[1:]:
            n = re.match(r'(\d+)', sec)
            if n:
                for m in re.findall(r'`(\d{3})`', sec): ch.setdefault(int(m), int(n[1]))
    return ch


def text_of(ev):
    """what an event says, first page: its name and the first words"""
    S = lambda v: v if isinstance(v, str) else v.decode('utf-8', 'replace') if isinstance(v, bytes) else ''
    out = []
    for pg in ev.pages[:1]:
        for c in pg.list:
            if c.code in (101, 401): out.append(S(c.parameters[0]))
            elif c.code in (355, 655): out += re.findall(r'_INTL\(\\?"((?:[^"\\]|\\.)*)"', S(c.parameters[0]))
    t = re.sub(r'\\[a-zA-Z]+\[[^\]]*\]|\\n|\\\\|\\"', ' ', ' '.join(out)); return S(ev.name), re.sub(r'\s+', ' ', t).strip()


def main():
    pics = '--no-pictures' not in sys.argv
    import rmarshal as M
    now = cut(Image.open(SHEET)); P = pristine(); last, revs = history()
    vis = now[..., 3].reshape(NT, -1).any(1); visp = P[..., 3].reshape(NT, -1).any(1); same = (now == P).reshape(NT, -1).all(1)
    alpha_same = ((now[..., 3] > 0) == (P[..., 3] > 0)).reshape(NT, -1).all(1)
    parts = json.load(open(os.path.join(D, 'rj_compose.json')))['parts']; part_of = np.empty(NT, object)
    for k, v in parts.items(): part_of[v['offset'] - 384:v['offset'] - 384 + v['tiles']] = k
    reg = json.load(open(os.path.join(ROOT, 'maps_out', 'tilesets_prismfall.json'))); ts = {t['id']: t for t in reg}; flags = next(t for t in reg if t['tileset_name'] == 'PF Rejuv')
    T = json.load(open(os.path.join(D, 'house_tiles.json'))); led = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}

    # ---- every named piece
    pieces = collections.OrderedDict(); loose = collections.OrderedDict()
    for fn in ('stamps_rj.json', 'stamps_rjc.json', 'house_roofs.json'):
        for k, v in json.load(open(os.path.join(D, fn)), object_pairs_hook=collections.OrderedDict).items():
            if isinstance(v, dict) and v.get('layers'): pieces[k] = dict(w=v['w'], h=v['h'], layers=v['layers'], door=v.get('door'), src=v.get('src'), file=fn)
            elif k.startswith('_'): loose[k] = sorted(set(ints(v)))
    nt = json.load(open(os.path.join(D, 'natural_tints.json'))); tint = set(ints(nt))
    for k, v in (nt.get('stamps') or {}).items():
        if isinstance(v, dict) and v.get('layers') and k not in pieces: pieces[k] = dict(w=v['w'], h=v['h'], layers=v['layers'], door=v.get('door'), src=['tint_natural'], file='natural_tints.json')
    for top in ('kits', 'tiles'):
        for k, v in (nt.get(top) or {}).items(): loose['tint_natural %s %s' % (top, k)] = sorted(set(ints(v)))
    rc = json.load(open(os.path.join(D, 'rj_custom.json'))); base = parts['pf']['offset']
    loose['rcustom snow (rj_custom.json)'] = sorted({base + v for v in rc.get('snow', {}).values() if isinstance(v, int)})
    ported = {base + v for v in rc.get('map33', {}).values() if isinstance(v, int)} | {base + v for v in rc.get('singles', {}).values() if isinstance(v, int)}
    for k in ('_ship_dovetail', '_ship_moored', '_singles'): ported |= set(loose.get(k, ()))
    recol = set(loose['rcustom snow (rj_custom.json)'])
    for k in ('_snow', '_chalk', '_dyegrass', '_silk', '_snow2'): recol |= set(loose.get(k, ()))
    house = {t for g in T['new'].values() for r in g for t in r if t}; shade = set(T['shade']); old = {t for g in T['old'].values() for r in g for t in r if t} - house
    kit_own, roofs, bits, copies = {}, set(), {}, set()
    for n, p in pieces.items():
        ids = set(ints(p['layers'])); s = (p['src'] or [''])[0]; p['ids'] = sorted(ids)
        if p['file'] == 'house_roofs.json':
            if s == 'rejuvenation': roofs |= ids
            elif n.startswith(('cw_', 'pr_')): copies |= ids
            else:
                for t in ids: bits[t] = next((h for k, h in BITS if n.startswith(k)), 'see tools/art/hand_bits.py')
        elif s in ('pf33', 'pf33x'): ported |= ids
        elif s in ('pf33-snow', 'chalk'): recol |= ids
        elif s in ('rdraw', 'own'):
            for t in ids: kit_own.setdefault(t, n)
    kitof, failed = kit_names([n for n, p in pieces.items() if (p['src'] or [''])[0] == 'rdraw'])

    # ---- plates: a piece that is the plate, cell for cell
    plate = set(); cell = lambda t: now[t - 384]
    for n, p in pieces.items():
        f = os.path.join(ROOT, 'art', 'tileset_plates', n + '.png')
        if not os.path.exists(f): continue
        a = np.array(Image.open(f).convert('RGBA'))
        if a.shape[:2] != (p['h'] * 32, p['w'] * 32): continue
        for l in p['layers']:
            for r in range(p['h']):
                for c in range(p['w']):
                    t = l[r][c]
                    if t >= 384 and (cell(t) == a[r * 32:r * 32 + 32, c * 32:c * 32 + 32]).all(): plate.add(t)

    # ---- every tile
    cls = np.empty(NT, object); held = {int(t) for v in led.values() for t in v.get('tiles', ())}
    for i in np.where(vis)[0]:
        t = int(i) + 384; real_part = part_of[i] != 'pf'
        cls[i] = ('installed' if t in held else 'as_came' if same[i] else 'shadow' if t in shade else 'houses' if t in house else 'roofs' if t in roofs else 'copy' if t in copies else 'bits' if t in bits
                  else 'tints' if t in tint else 'recolour' if t in recol else 'retired' if t in old and not (real_part and visp[i]) else 'ported' if t in ported and alpha_same[i]
                  else 'plate' if t in plate else ('kit' if alpha_same[i] and visp[i] else 'kit_redrawn') if t in kit_own else ('real' if alpha_same[i] else 'changed') if real_part and visp[i]
                  else 'ported' if t in ported else 'unknown')

    # ---- sets: forty-eight shapes of one ground are one thing to draw
    groups = collections.defaultdict(list)
    for n, p in pieces.items():
        m = re.match(r'^(.*?)(\d{2})$', n)
        if m and p['w'] == p['h'] == 1 and len(p['ids']) == 1: groups[m[1]].append((int(m[2]), n))
    sets = collections.OrderedDict()
    for pre, mem in groups.items():
        if len(mem) < 12: continue
        mem.sort(); lo, hi = mem[0][0], mem[-1][0]; n = hi - lo + 1; name = '%s%02d-%02d' % (pre, lo, hi); by = dict(mem); h = math.ceil(n / 8)
        grid = [[pieces[by[lo + r * 8 + c]]['ids'] if lo + r * 8 + c in by else [] for c in range(8)] for r in range(h)]
        sets[name] = dict(w=8, h=h, door=None, src=pieces[mem[0][1]]['src'], file=pieces[mem[0][1]]['file'], ids=sorted({t for _, m_ in mem for t in pieces[m_]['ids']}), cells=grid, members=[m_ for _, m_ in mem], kind='set', first=mem[0][1])
    gone = {m for s in sets.values() for m in s['members']}; items = collections.OrderedDict()
    for n, p in pieces.items():
        if n in gone: continue
        p['cells'] = [[[l[r][c] for l in p['layers'] if l[r][c] >= 384] for c in range(p['w'])] for r in range(p['h'])]; p['kind'] = 'piece'; p['first'] = n; items[n] = p
    items.update(sets)
    owned = {t for p in items.values() for t in p['ids']}
    for k, v in loose.items():
        v = [t for t in v if t not in owned and vis[t - 384]]
        if v: items[k] = dict(w=min(8, len(v)), h=math.ceil(len(v) / 8), door=None, src=None, file='', ids=v, cells=[[[v[r * 8 + c]] if r * 8 + c < len(v) else [] for c in range(min(8, len(v)))] for r in range(math.ceil(len(v) / 8))], kind='loose', first=k); owned |= set(v)
    for k in CLASSES:                                            # what no table names
        v = [int(i) + 384 for i in np.where(cls == k)[0] if int(i) + 384 not in owned]
        if v: items['(unnamed) %s' % k] = dict(w=8, h=0, door=None, src=None, file='', ids=v, cells=[], kind='unnamed', first='')

    # ---- the maps
    hand = set()
    for l in open(os.path.join(ROOT, 'mapgen', 'natural', 'done.txt'), encoding='utf-8'):
        w = l.split()
        if len(w) >= 3 and w[0].isdigit() and w[2] == 'hand': hand.add(int(w[0]))
    chap = chapters(); NID = 384 + NT; names = list(items); arrs = [np.array(items[n]['ids']) for n in names]; need = [max(1, math.ceil(.6 * len(a))) for a in arrs]
    sq = np.zeros((len(names), 2), np.int64); on = [[] for _ in names]; tile_sq = np.zeros((NID, 2), np.int64); auto = collections.defaultdict(lambda: [0, 0, 0, 0]); other = collections.Counter(); maps_n = [0, 0]
    door_tile = {i: [t for t in items[n]['cells'][items[n]['door'][1]][items[n]['door'][0]]] for i, n in enumerate(names) if items[n].get('door') and items[n]['kind'] == 'piece' and items[n]['door'][1] < items[n]['h'] and items[n]['door'][0] < items[n]['w']}
    quotes = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(D, 'raw', '*.npy')), key=lambda f: int(os.path.basename(f)[:-4]) if os.path.basename(f)[:-4].isdigit() else 0):
        mid = os.path.basename(f)[:-4]
        if not mid.isdigit(): continue
        mid = int(mid); mp = os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % mid)
        if not os.path.exists(mp): continue
        a = np.load(f).astype(np.int64); m = M.load_file(mp); t_ = ts.get(m.tileset_id)
        if not t_ or t_['tileset_name'] != 'PF Rejuv': other[t_['tileset_name'] if t_ else '?'] += int((a > 0).sum()); continue
        h_ = mid in hand; maps_n[0] += 1; maps_n[1] += h_; cm = np.bincount(a.ravel(), minlength=NID)[:NID]; tile_sq[:, 0] += cm; tile_sq[:, 1] += cm * h_
        for s in range(1, 8):
            k = int(cm[s * 48:s * 48 + 48].sum())
            if k: q = auto[t_['autotile_names'][s - 1]]; q[0] += k; q[1] += k * h_; q[2] += 1; q[3] += h_
        ev = None
        for i, ar in enumerate(arrs):
            c = cm[ar]
            if (c > 0).sum() < need[i]: continue
            k = int(c.sum()); sq[i, 0] += k; sq[i, 1] += k * h_; on[i].append(mid)
            if i in door_tile and len(quotes[i]) < 2 and door_tile[i]:
                if ev is None: ev = {(e.x, e.y): e for e in m.events.values()}
                for z, y, x in np.argwhere(np.isin(a, door_tile[i]))[:6]:
                    for dy in (0, 1):
                        e = ev.get((int(x), int(y) + dy))
                        if e:
                            nm, tx = text_of(e)
                            if tx and (mid, tx[:150]) not in quotes[i] and len(quotes[i]) < 2: quotes[i].append((mid, ('%s: ' % nm if nm else '') + tx[:150]))

    # ---- each piece, judged by its tiles
    P1 = lambda t: (flags['passages'][t], flags['priorities'][t])
    share = collections.defaultdict(list)
    for n in names:
        if items[n]['kind'] in ('piece', 'set'):
            for t in items[n]['ids']: share[t].append(n)
    out = []
    for i, n in enumerate(names):
        p = items[n]; c = collections.Counter(cls[t - 384] for t in p['ids'] if vis[t - 384]); k = c.most_common(1)[0][0] if c else 'unknown'
        fam, who, how, code = CLASSES[k]; li = max((int(last[t - 384]) for t in p['ids']), default=-1)
        if k in ('kit', 'kit_redrawn'):
            kk = kitof.get(p['first'], 'a kit'); who = 'mapgen/' + kk
            if k == 'kit': how = 'assembled from textures sampled off real sheets, with structure drawn by code' if kk.startswith('tdraw') else 'drawn from nothing'
        if k == 'bits': how = bits.get(p['ids'][0], how)
        walk = [''.join('.' if not cc else '#' if any(P1(t)[0] & 15 == 15 for t in cc) else '^' if all(P1(t)[1] > 0 for t in cc) else '_' for cc in row) for row in p['cells']]
        ch = min((chap[m_] for m_ in on[i] if m_ in chap), default=None); nm_, nh_ = len(on[i]), sum(m_ in hand for m_ in on[i])
        pr = 4 if not nm_ else 1 if (ch or 99) <= 3 or nm_ >= 20 else 2 if (ch or 99) <= 8 or nm_ >= 6 else 3
        sh = sorted({o for t in p['ids'] for o in share.get(t, ()) if o != n})
        out.append(dict(name=n, kind=p['kind'], cls=k, family=fam, maker=who, how=how, code_made=code, w=p['w'], h=p['h'], px=[p['w'] * 32, p['h'] * 32], door=p.get('door'), walk=walk, cells=p['cells'],
                        n_tiles=len(p['ids']), mixed={a: b for a, b in c.items() if a != k}, shared_with=sh[:8], members=p.get('members'), maps=on[i], n_maps=nm_, n_maps_hand=nh_, squares=int(sq[i, 0]), squares_hand=int(sq[i, 1]),
                        chapter=ch, priority=pr, last_change=dict(commit=revs[li][0], date=revs[li][1], subject=revs[li][2][:110]) if li >= 0 else None, quotes=[dict(map=a, text=b) for a, b in quotes.get(i, [])],
                        two_in_a_cell=any(len(cc) > 1 for row in p['cells'] for cc in row), standins=[]))
    code = [o for o in out if o['code_made'] and o['kind'] in ('piece', 'set')]

    # ---- real pieces that could stand in: ours first, then the other sheets we hold
    cand = [dict(name=o['name'], w=o['w'], h=o['h'], door=o['door'], where='PF Rejuv sheet (%s)' % o['family'], o=o) for o in out if o['kind'] == 'piece' and o['cls'] in ('real', 'ported', 'as_came') and o['w'] * o['h'] >= 4]
    bad33 = [(v['offset'], v['offset'] + v['tiles'], k) for k, v in json.load(open(os.path.join(D, 'compose_offsets.json'))).items() if re.search(r'slate|moss|red|custom|materials|dovetail|ship', k)]
    for fn in ('stamps.json', 'stamps_t.json', 'stamps_v.json', 'stamps_w.json'):
        for k, v in json.load(open(os.path.join(D, fn))).items():
            if not (isinstance(v, dict) and v.get('layers') and v.get('tileset') in ts) or v['w'] * v['h'] < 4: continue
            ids = set(int(x) for l in v['layers'] for r in l for x in r if x >= 384)
            if v['tileset'] == 33 and any(a <= t < b for t in ids for a, b, _ in bad33): continue          # the slate, moss and red copies are recolours, and the custom blocks are drawn
            cand.append(dict(name=k, w=v['w'], h=v['h'], door=v.get('door'), where='%s sheet (tileset %d, %s)' % (ts[v['tileset']]['tileset_name'], v['tileset'], fn), ext=v))
    n_st = 0
    for o in code:
        if o['kind'] != 'piece' or o['w'] * o['h'] < 4 or not o['n_maps']: continue
        for c in cand:
            if (c['w'], c['h']) == (o['w'], o['h']):
                fit = 'same size, same door' if o['door'] and c['door'] and list(c['door']) == list(o['door']) else 'same size, no door' if not o['door'] and not c['door'] else 'same size, door not recorded: look' if o['door'] and not c['door'] else None
            elif o['door'] and c['door'] and c['w'] <= o['w'] and c['h'] <= o['h'] and 0 <= o['door'][0] - c['door'][0] <= o['w'] - c['w'] and c['door'][1] + o['h'] - c['h'] == o['door'][1]: fit = 'smaller, door on the same square'
            else: fit = None
            if fit: o['standins'].append(dict(name=c['name'], where=c['where'], w=c['w'], h=c['h'], door=c['door'], fit=fit))
        o['standins'].sort(key=lambda s: (not s['fit'].endswith('same door'), s['fit'].startswith('smaller'), s['name'])); n_st += bool(o['standins'])

    # ---- the sums
    fam = collections.OrderedDict()
    for k, (f, who, how, cm_) in CLASSES.items():
        idx = np.where(cls == k)[0] + 384
        if len(idx): fam[k] = dict(family=f, maker=who, how=how, code_made=cm_, tiles=int(len(idx)), squares=int(tile_sq[idx, 0].sum()), squares_hand=int(tile_sq[idx, 1].sum()), pieces=sum(o['cls'] == k and o['kind'] in ('piece', 'set') for o in out))
    tot = [int(tile_sq[384:, 0].sum()), int(tile_sq[384:, 1].sum())]; au = [int(sum(v[0] for v in auto.values())), int(sum(v[1] for v in auto.values()))]
    check = collections.OrderedDict()
    for k, v in parts.items():
        s = slice(v['offset'] - 384, min(v['offset'] - 384 + v['tiles'], NT)); c = collections.Counter(x for x in cls[s] if x)
        check[k] = dict(source=('%s, %s' % (v.get('game'), v.get('sheet'))) if v.get('game') else 'ours', cells=s.stop - s.start, drawn_in_first_copy=int(visp[s].sum()), identical_today=int((same[s] & vis[s]).sum()),
                        same_outline_new_colours=int((visp[s] & alpha_same[s] & ~same[s]).sum()), outline_changed=int((visp[s] & ~alpha_same[s]).sum()), blank_then_filled=int((~visp[s] & vis[s]).sum()), today=dict(c))
    autos = []
    for nme, v in sorted(auto.items(), key=lambda q: -q[1][0]):
        f = os.path.join(ROOT, 'graphics', 'Autotiles', nme + '.png'); f2 = os.path.join(ROOT, 'maps_out', 'Graphics', 'Autotiles', nme + '.png'); first = git('log', '--format=%h', '--reverse', '--', 'maps_out/Graphics/Autotiles/%s.png' % nme, text=True).split()
        a = np.array(Image.open(f).convert('RGBA')) if os.path.exists(f) else None; b = np.array(Image.open(io.BytesIO(git('show', '%s:maps_out/Graphics/Autotiles/%s.png' % (first[0], nme)))).convert('RGBA')) if first else None
        st = 'no first copy in git' if b is None or a is None else 'the same as its first copy' if a.shape == b.shape and (a == b).all() else 'changed since its first copy'
        autos.append(dict(name=nme, ours=nme.startswith('PF '), state=st, same_in_both_folders=bool(os.path.exists(f) and os.path.exists(f2) and open(f, 'rb').read() == open(f2, 'rb').read()), squares=v[0], squares_hand=v[1], maps=v[2], maps_hand=v[3]))
    J = dict(note='Written by tools/art/art_inventory.py. What is code-made on the PF Rejuv sheet, and how much of the game it covers.', head=git('rev-parse', '--short', 'HEAD', text=True).strip(), pristine='%s:%s' % PRISTINE,
             maps=dict(all=maps_n[0], hand=maps_n[1], on_other_sheets=dict(other)), squares=dict(sheet=tot, autotiles=au), families=fam, check=check, autotiles=autos, kits_not_run=failed,
             counts=dict(pieces=sum(o['kind'] in ('piece', 'set') for o in out), code_made=len(code), code_made_on_a_map=sum(bool(o['n_maps']) for o in code), maps_with_code_made=len({m_ for o in code for m_ in o['maps']}),
                         with_standin=n_st, plates=sum(o['cls'] == 'plate' and o['kind'] in ('piece', 'set') for o in out)), pieces=out)
    json.dump(J, open(OUT_JSON, 'w'), separators=(',', ':')); write_md(J); write_request(J)
    if pics: pictures(J, now, cand, ts)
    c = J['counts']; print('art_inventory: %d pieces, %d code-made (%d on a map, on %d of %d maps), %d plates, %d with a real stand-in candidate; kits not run: %s' % (c['pieces'], c['code_made'], c['code_made_on_a_map'], c['maps_with_code_made'], maps_n[0], c['plates'], c['with_standin'], failed or 'none'))


# ---------------------------------------------------------------- for people
def pct(a, b): return '%.1f%%' % (100.0 * a / b) if b else '-'
def rank(J): return sorted([o for o in J['pieces'] if o['code_made'] and o['kind'] in ('piece', 'set')], key=lambda o: (o['priority'], -o['n_maps'], -o['squares']))


def write_md(J):
    S, A = J['squares']['sheet'], J['squares']['autotiles']; tot = [S[0] + A[0], S[1] + A[1]]; c = J['counts']; L = []
    L += ['# What on the sheet is real art, and what code made', '',
          'Written by `python3 -I tools/art/art_inventory.py` at `%s`; run it again after maps change. The table for tools is `mapgen/data/art_inventory.json`, the pictures are in `docs/art_inventory/`.' % J['head'], '',
          'It counts the **PF Rejuv** sheet, which %d drawn maps use (%d of them drawn by hand). %s' % (J['maps']['all'], J['maps']['hand'], ('Maps on other sheets are not counted piece by piece: ' + ', '.join('%s (%d squares)' % kv for kv in J['maps']['on_other_sheets'].items()) + '.') if J['maps']['on_other_sheets'] else ''), '',
          '## The numbers', '', '- %d named pieces and sets. **%d are code-made**, %d of those stand on a map, and %d of the %d maps have at least one.' % (c['pieces'], c['code_made'], c['code_made_on_a_map'], c['maps_with_code_made'], J['maps']['all']),
          '- %d more are plates pasted in on 2026-12-02 (`art/tileset_plates/`). No script in the repo draws them, so the repo cannot say whether a model or a script made them. Gemini knows.' % c['plates'],
          '- %d of the code-made pieces that are on a map have at least one real drawing of the right size already in our hands (see Stand-ins).' % c['with_standin'], '',
          'Share of placed squares (a square is one tile on one layer of one map; autotiles are the water, paths and shores):', '', '| What | Tiles on the sheet | Squares, all maps | Share | Squares, hand-drawn | Share |', '|---|---:|---:|---:|---:|---:|']
    for k, f in J['families'].items(): L.append('| %s | %d | %d | %s | %d | %s |' % (f['family'], f['tiles'], f['squares'], pct(f['squares'], tot[0]), f['squares_hand'], pct(f['squares_hand'], tot[1])))
    L += ['| Autotiles (see below) | | %d | %s | %d | %s |' % (A[0], pct(A[0], tot[0]), A[1], pct(A[1], tot[1])), '',
          '## Is the real art as it came?', '', 'The games\' own folders are not on this machine, so each part is set against the sheet as `rcompose.py` first pasted it (`%s`).' % J['pristine'],
          '"Same outline, new colours" is what `mapgen/gen5_reskin.py` did when it went over the whole sheet; "blank then filled" is an empty cell one of our tools has since used.', '',
          '| Part | Source | Drawn cells | Identical today | Same outline, new colours | Outline changed | Blank then filled |', '|---|---|---:|---:|---:|---:|---:|']
    for k, v in J['check'].items(): L.append('| `%s` | %s | %d | %d | %d | %d | %d |' % (k, v['source'], v['drawn_in_first_copy'], v['identical_today'], v['same_outline_new_colours'], v['outline_changed'], v['blank_then_filled']))
    L += ['', '## Autotiles', '', '| Name | Ours | Against its first copy in git | Squares | Maps |', '|---|---|---|---:|---:|'] + ['| %s | %s | %s | %d | %d |' % (a['name'], 'yes' if a['ours'] else '', a['state'], a['squares'], a['maps']) for a in J['autotiles']]
    L += ['', '## The code-made pieces that matter most', '', 'Priority 1: on a map by Chapter 3, or on twenty maps or more. 2: by Chapter 8, or on six or more. 3: the rest that are used. 4: on no map, so nothing needs drawing until a map wants it.', '',
          '| # | Piece | Size | Made by | How | Maps | Hand-drawn | Squares | First chapter | Pri |', '|---:|---|---|---|---|---:|---:|---:|---:|---:|']
    R = rank(J)
    for i, o in enumerate(R[:60]): L.append('| %d | `%s` | %dx%d | %s | %s | %d | %d | %d | %s | %d |' % (i + 1, o['name'], o['w'], o['h'], o['maker'], o['how'], o['n_maps'], o['n_maps_hand'], o['squares'], o['chapter'] or '', o['priority']))
    L += ['', 'By priority: ' + ', '.join('%d at priority %d' % (sum(o['priority'] == k for o in R), k) for k in (1, 2, 3, 4)) + '. The full list is in the JSON and in the request to Gemini.', '',
          '## Stand-ins', '', 'A real drawing we already hold with the same footprint (and for a building the same door square), or a smaller one whose door lands on the same square. Nothing is installed. Pictures: `docs/art_inventory/standins_*.png`.', '',
          '| Piece | Size | Door | Maps | Candidates |', '|---|---|---|---:|---|']
    for o in [o for o in R if o['standins']][:80]: L.append('| `%s` | %dx%d | %s | %d | %s |' % (o['name'], o['w'], o['h'], o['door'] or '', o['n_maps'], '; '.join('`%s` (%s)' % (s['name'], s['fit']) for s in o['standins'][:5]) + (' and %d more' % (len(o['standins']) - 5) if len(o['standins']) > 5 else '')))
    L += ['', '## What this cannot tell you', '', '- Who drew the 2026-12-02 plates. They are counted apart, neither as code-made nor as real.',
          '- Anything about the other sheets (interiors, the Halls). They went through the same regrade and have drawn blocks of their own; they want the same inventory.',
          '- Whether a stand-in suits the place. The sizes and doors are checked; the choice is a person\'s.']
    if J['kits_not_run']: L.append('- Which kit drew a piece, where the kit could not be run here (%s): those are named by elimination.' % '; '.join(J['kits_not_run']))
    os.makedirs(os.path.dirname(OUT_MD), exist_ok=True); open(OUT_MD, 'w', encoding='utf-8').write('\n'.join(L) + '\n')


def write_request(J):
    R = [o for o in rank(J) if o['priority'] < 4]; L = []
    L += ['# Real art for every code-made piece on the sheet', '', 'From Claude to Gemini, 2027-01-01. The table is written by `tools/art/art_inventory.py`; the first section is by hand.', '',
          '## Why', '', 'Reuben ruled on 2027-01-01 that no pixel art is to be made by code: real art only, from existing assets or new ones. %d named pieces on the PF Rejuv sheet were drawn, assembled or recoloured by scripts, and %d of them stand on a map. This asks for a real picture of each, and says exactly how it has to come back so that no map changes.' % (J['counts']['code_made'], J['counts']['code_made_on_a_map']), '',
          'It takes the place of the two requests of 2026-12-28 (`houses-with-depth`, `things-for-the-maps`): what they asked for is in the rows below under the same names.', '',
          '## How to hand a piece back', '', '1. One PNG a piece, named `NAME.png`, in `art/real/`.', '2. Exactly the canvas in the table: squares times 32 pixels. Nothing is scaled, so a picture of any other size is refused.',
          '3. Transparent background. No shadow on the ground: the game lays its own.', '4. The door on the square the table names (column, row, counted from 0 at the top left), at the bottom of that square.',
          '5. Light from the top left, and Rejuvenation\'s density: its art is drawn at 16 pixels a square and doubled, so every dot is 2 by 2 pixels.',
          '6. Keep inside the cells marked in the walk plan. `.` is a cell with no tile: leave it empty. `#` is solid, `^` is above the player (they walk behind it), `_` is walked on.',
          '7. A set (a name ending in a range, like `gd_floor_00-47`) is one PNG eight squares wide, the shapes in number order from the top left: RPG Maker\'s 48 autotile shapes for a ground, in its order.', '',
          'Claude then runs `python3 -I tools/art/install_piece.py NAME art/real/NAME.png`, which cuts the picture into 32-pixel tiles and puts each on the tile number the old one had. It changes no pixel. The maps keep their numbers, so nothing on them moves.', '',
          'The pictures in `docs/art_inventory/` show **what each piece replaces, not a style to copy**. Most of it is the work the rule is there to end.', '',
          '## A pilot first', '', 'Five pieces, one of each kind, to prove the path before the rest: ']
    kinds = [('a small house', lambda o: o['cls'] == 'houses' and o['door'] and o['w'] <= 4), ('a prop', lambda o: o['w'] * o['h'] <= 2 and o['kind'] == 'piece' and o['cls'] in ('kit', 'kit_redrawn')), ('a ground set', lambda o: o['kind'] == 'set'),
             ('a wide building', lambda o: o['door'] and o['w'] >= 8), ('a recoloured real drawing', lambda o: o['cls'] in ('roofs', 'tints', 'recolour') and o['kind'] == 'piece' and o['w'] * o['h'] >= 4)]
    for label, f in kinds:
        o = next((o for o in R if f(o)), None)
        if o: L.append('- `%s` (%s): %d by %d pixels, on %d maps.' % (o['name'], label, o['px'][0], o['px'][1], o['n_maps']))
    L += ['', '## The pieces', '', 'Priority 1: on a map by Chapter 3, or on twenty maps or more. 2: by Chapter 8, or on six or more. 3: the rest. Pieces on no map are left out; `mapgen/data/art_inventory.json` has them.', '',
          '| Pri | File | Canvas (px) | Squares | Door (col,row) | Walk plan, top row first | What it is today | Maps | First ch. | Some of the maps | What the game says at its door |', '|---:|---|---|---|---|---|---|---:|---:|---|---|']
    for o in R:
        q = ' / '.join('"%s" (map %d)' % (x['text'].replace('|', '/'), x['map']) for x in o['quotes']) or ''
        L.append('| %d | `%s.png` | %dx%d | %dx%d | %s | `%s` | %s; %s | %d | %s | %s | %s |' % (o['priority'], o['name'], o['px'][0], o['px'][1], o['w'], o['h'], ('%d,%d' % tuple(o['door'])) if o['door'] else '', ' '.join(o['walk']) if o['w'] * o['h'] <= 120 else 'see the JSON',
                                                                                   CLASSES[o['cls']][0], o['how'], o['n_maps'], o['chapter'] or '', ' '.join(map(str, o['maps'][:10])) + (' ...' if len(o['maps']) > 10 else ''), q))
    os.makedirs(REQ, exist_ok=True); open(os.path.join(REQ, 'REQUEST.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')


# ---------------------------------------------------------------- pictures of what is there (nothing is drawn, only shown)
def show(cells, tile, w, h):
    im = Image.new('RGBA', (max(1, w) * 32, max(1, h) * 32), (0, 0, 0, 0))
    for r, row in enumerate(cells):
        for c, cc in enumerate(row):
            for t in cc: im.alpha_composite(Image.fromarray(tile(t)), (c * 32, r * 32))
    return im


def sheet_of(rows, path, title, width=1800):
    """rows: [(label, image)] laid left to right, wrapping"""
    F = ImageFont.load_default(13); x = y = 4; rh = 0; pos = []
    for lab, im in rows:
        w = max(im.width, int(F.getlength(lab)) + 6) + 10
        if x + w > width: x = 4; y += rh; rh = 0
        pos.append((x, y)); x += w; rh = max(rh, im.height + 24)
    o = Image.new('RGB', (width, y + rh + 24), (86, 90, 98)); d = ImageDraw.Draw(o); d.text((6, y + rh + 4), title, fill=(255, 255, 255), font=F)
    for (lab, im), (x, y) in zip(rows, pos): d.text((x, y), lab, fill=(255, 240, 160), font=F); o.paste(im, (x, y + 18), im)
    o.save(path, optimize=True)


def pictures(J, now, cand, ts):
    os.makedirs(PICS, exist_ok=True); tile = lambda t: now[t - 384]; n = 0
    for f in glob.glob(os.path.join(PICS, '*.png')): os.remove(f)
    for k, (fam, who, how, code) in CLASSES.items():
        ps = sorted([o for o in J['pieces'] if o['cls'] == k and o['kind'] in ('piece', 'set') and o['w'] * o['h'] <= 400], key=lambda o: (-o['squares'], o['name']))
        if not ps or k in ('real', 'as_came'): continue
        for part in range(0, min(len(ps), 360), 120):
            rows = [('%s %dx%d, %d maps' % (o['name'], o['w'], o['h'], o['n_maps']), show(o['cells'], tile, o['w'], o['h'])) for o in ps[part:part + 120]]; n += 1
            sheet_of(rows, os.path.join(PICS, '%s_%d.png' % (k, part // 120 + 1)), '%s. Made by: %s. How: %s. Ranked by squares covered; %d to %d of %d. This is what is there today, not a style to copy.' % (fam, who, how, part + 1, part + len(rows), len(ps)))
    cache = {}
    def ext(c):
        if 'o' in c: return show(c['o']['cells'], tile, c['w'], c['h'])
        v = c['ext']; nm = ts[v['tileset']]['tileset_name']
        if nm not in cache: cache[nm] = np.array(Image.open(os.path.join(ROOT, 'maps_out', 'Graphics', 'Tilesets', nm + '.png')).convert('RGBA'))
        a = cache[nm]; cells = [[[l[r][c_] for l in v['layers'] if l[r][c_] >= 384] for c_ in range(v['w'])] for r in range(v['h'])]
        return show(cells, lambda t: a[(t - 384) // 8 * 32:(t - 384) // 8 * 32 + 32, (t - 384) % 8 * 32:(t - 384) % 8 * 32 + 32] if (t - 384) // 8 * 32 + 32 <= a.shape[0] else np.zeros((32, 32, 4), np.uint8), v['w'], v['h'])
    by = {c['name']: c for c in cand}; R = [o for o in rank(J) if o['standins']]
    for part in range(0, min(len(R), 120), 24):
        rows = []
        for o in R[part:part + 24]:
            rows.append(('NOW %s %dx%d' % (o['name'], o['w'], o['h']), show(o['cells'], tile, o['w'], o['h'])))
            rows += [('  or %s' % s['name'], ext(by[s['name']])) for s in o['standins'][:4] if s['name'] in by]
        sheet_of(rows, os.path.join(PICS, 'standins_%d.png' % (part // 24 + 1)), 'Stand-ins: each code-made piece (NOW) and then the real drawings of the same footprint that we already hold. Nothing is installed.'); n += 1
    print('pictures:', n)


if __name__ == '__main__': main()
