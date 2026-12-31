"""put.py ID ... : put drawn maps (natural/drawn/NAME_ID.py) into the game: proves each one first, writes its ground, its tileset and who lives there, then says what to build.  (Claude 2026-12-28)"""
import glob, importlib, os, re, sys
_M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, _M); sys.path.insert(0, os.path.join(_M, 'natural', 'drawn'))
from natural.prove import *
from natural import life
sys.path.insert(0, os.path.join(_M, 'natural', 'drawn'))                       # the drawing in this tree, not a draft of the same name (prove.py looks in MAP_DRAFTS first)


def put(mid, force=False):
    f = glob.glob(os.path.join(_M, 'natural', 'drawn', '*_%d.py' % mid))[0]; m = importlib.import_module(os.path.basename(f)[:-3]); h = m.h; out = h.paint(); import house_swap; out = house_swap.at_home(out, mid)
    if getattr(m, 'MOVED', None): raise SystemExit('%d moves things: use move.py first' % mid)
    msg, _ = check(h, mid, None, getattr(m, 'WAIVE', ())); say = [l for l in msg if not l.startswith(('SHUT 0', 'CUT OFF 0'))]; bad = [l for l in say if not l.startswith('NOTHING TO SEE')]
    for l in say: print(mid, l)
    if bad and not force: print(mid, 'NOT put in'); return False
    import passguard; a = anchor(mid); passguard.guard(out, h.tid, [(e[0], e[1]) for e in a['events']], 'map %d' % mid)
    r = os.path.join(_M, 'data', 'raw', '%d.npy' % mid); old = np.load(r); np.save(r, out.astype(old.dtype))
    sp = glob.glob(os.path.join(_M, 'specs', '%d_*.yaml' % mid))[0]; s = open(sp, encoding='utf-8').read(); t = re.sub(r'(?m)^tileset: *\d+', 'tileset: %d' % h.tid, s, count=1)
    if t != s: open(sp, 'w', encoding='utf-8').write(t)
    life.save(mid, getattr(h, 'alive', []))                            # who lives there: data/life/ID.yaml, which build.py turns into events
    print(mid, 'put in', out.shape, 'tileset', h.tid, '%d Pokemon' % len(getattr(h, 'alive', []))); return True


if __name__ == '__main__': sys.exit(0 if all([put(int(i), '--force' in sys.argv) for i in sys.argv[1:] if i.isdigit()]) else 1)
