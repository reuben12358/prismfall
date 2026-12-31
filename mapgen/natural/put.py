"""put.py ID ... : put drawn maps (natural/drawn/NAME_ID.py) into the game: proves each one first, writes its ground, its tileset and who lives there, then says what to build.  (Claude 2026-12-28)"""
import glob, importlib, os, re, sys
_M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, _M); sys.path.insert(0, os.path.join(_M, 'natural', 'drawn'))
from natural.prove import *
from natural import life
sys.path.insert(0, os.path.join(_M, 'natural', 'drawn'))                       # the drawing in this tree, not a draft of the same name (prove.py looks in MAP_DRAFTS first)


def spec(mid):
    """the map's spec, by the id inside it: 548's file is called 525_deepwood_cocoonfall"""
    return [q for q in glob.glob(os.path.join(_M, 'specs', '*.yaml')) if re.search(r'(?m)^id: *%d\b' % mid, open(q, encoding='utf-8').read())][:1]


def shift(t, x, y, a, b):
    """whatever stands at (x, y) in a side cave's spec, put at (a, b)"""
    B = re.split(r'(?m)^(?=- type: )', t); at = r'(?m)^  at: *\[ *%d, *%d *\]' % (x, y); k = [i for i, c in enumerate(B) if re.search(at, c)]
    if len(k) != 1: raise SystemExit('%d things at (%d, %d) in the spec' % (len(k), x, y))
    B[k[0]] = re.sub(at, '  at: [%d, %d]' % (a, b), B[k[0]], count=1); return ''.join(B)


def put(mid, force=False):
    f = glob.glob(os.path.join(_M, 'natural', 'drawn', '*_%d.py' % mid))[0]; m = importlib.import_module(os.path.basename(f)[:-3]); h = m.h; out = h.paint(); import house_swap; out = house_swap.at_home(out, mid)
    mv, new = getattr(m, 'MOVED', None), getattr(m, 'NAME', None)
    if (mv or new) and '_oa_' not in ''.join(spec(mid)): raise SystemExit('%d moves or renames things, and only the side caves may (their specs are ours, no story layer reads them)' % mid)
    msg, _ = check(h, mid, mv, getattr(m, 'WAIVE', ())); say = [l for l in msg if not l.startswith(('SHUT 0', 'CUT OFF 0'))]; bad = [l for l in say if not l.startswith('NOTHING TO SEE')]
    for l in say: print(mid, l)
    if bad and not force: print(mid, 'NOT put in'); return False
    import passguard; a = anchor(mid); passguard.guard(out, h.tid, [(e[0], e[1]) for e in a['events']], 'map %d' % mid)
    r = os.path.join(_M, 'data', 'raw', '%d.npy' % mid); old = np.load(r); np.save(r, out.astype(old.dtype))
    sp = spec(mid)[0]; s = open(sp, encoding='utf-8').read(); t = re.sub(r'(?m)^tileset: *\d+', 'tileset: %d' % h.tid, s, count=1)
    for (x, y), (a, b) in (mv or {}).items():                                # MOVED = {(old square): (new square)}, and safe to run twice
        if re.search(r'(?m)^  at: *\[ *%d, *%d *\]' % (x, y), t): t = shift(t, x, y, a, b)
    if new: old = re.search(r'(?m)^name: *(.+)$', t)[1]; t = re.sub(r'(?m)^name: .+$', lambda _: 'name: ' + new, t, count=1); t = t.replace('{Name: %s,' % old, '{Name: "%s",' % new)
    if t != s: open(sp, 'w', encoding='utf-8').write(t)
    life.save(mid, getattr(h, 'alive', []))                            # who lives there: data/life/ID.yaml, which build.py turns into events
    print(mid, 'put in', out.shape, 'tileset', h.tid, '%d Pokemon' % len(getattr(h, 'alive', []))); return True


if __name__ == '__main__': sys.exit(0 if all([put(int(i), '--force' in sys.argv) for i in sys.argv[1:] if i.isdigit()]) else 1)
