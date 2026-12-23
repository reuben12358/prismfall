"""proofcache: remember a slow proof's result while its inputs are unchanged (the step-level Gym 8 search and the
Gym 9 Glasshouse take minutes; build.py runs every proof on every build).  The key is the proof's name plus an md5 of
its module's source and the built maps it reads; any change to either re-runs the proof.  One file for every proof:
mapgen/puzzles/proof_cache.json (only the latest key per proof is kept)."""
import hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'maps_out', 'Data')
PATH = os.path.join(HERE, 'proof_cache.json')
# New proofs go here, on this machine only (gitignored). Until 2026-12-23 they went into the shared file, which nobody may
# commit, so everybody threw them away before a push and every build proved the same puzzles again: five to eight minutes a time.
LOCAL = os.path.join(HERE, 'proof_cache.local.json')


def cached(name, module_file, mids, fn):
    h = hashlib.md5(open(module_file, 'rb').read())
    for mid in mids:
        p = os.path.join(OUT, 'Map%03d.rxdata' % mid)
        h.update(open(p, 'rb').read() if os.path.exists(p) else b'-')
    key = h.hexdigest()
    for path in (LOCAL, PATH):
        hit = _load(path).get(name)
        if hit and hit.get('key') == key:
            return hit['ok'], hit['lines'] + ['  (cached: the module and maps %s are unchanged since this was proved)' % ','.join(map(str, mids))]
    ok, lines = fn()
    data = _load(LOCAL)
    data[name] = {'key': key, 'ok': ok, 'lines': lines}
    with open(LOCAL + '.tmp', 'w') as f:
        json.dump(data, f, indent=1, sort_keys=True)
    os.replace(LOCAL + '.tmp', LOCAL)
    return ok, lines


def _load(path):
    try:
        with open(path) as f: return json.load(f)
    except (OSError, ValueError):
        return {}


# --- every other proof -------------------------------------------------------------------------------------------------
# remember() notes which files a proof opened while it ran (built maps, specs, data). While those and the puzzles' own source
# are the same, the answer is too. A proof may be handed a map an earlier proof in this process already loaded, so each one
# is charged with everything opened so far: too much is safe, too little isn't.
_opened = {}


def _md5(path):
    try:
        with open(path, 'rb') as f: return hashlib.md5(f.read()).hexdigest()
    except OSError:
        return '-'


def _source():
    h = hashlib.md5()
    up = os.path.dirname(HERE)
    for f in sorted(os.path.join(HERE, x) for x in os.listdir(HERE) if x.endswith('.py')) + [os.path.join(up, x) for x in ('rmarshal.py', 'reach.py', 'render.py')]:
        h.update(_md5(f).encode())
    return h.hexdigest()


def remember(name, fn):
    """fn() -> (ok, lines), or what was said last time if nothing it reads has changed"""
    import builtins
    root = os.path.dirname(os.path.dirname(HERE))
    src = remember.src = getattr(remember, 'src', None) or _source()
    hit = _load(LOCAL).get('run:' + name)
    if hit and hit.get('src') == src and all(_md5(os.path.join(root, p)) == m for p, m in hit['files'].items()):
        return hit['ok'], hit['lines']
    real = builtins.open

    def watched(file, mode='r', *a, **k):
        if isinstance(file, (str, os.PathLike)) and 'w' not in mode and 'a' not in mode:
            p = os.path.abspath(os.fspath(file))
            if p.startswith(root + os.sep) and not p.endswith(('.py', '.pyc')) and os.path.basename(p) not in ('proof_cache.json', 'proof_cache.local.json'):
                _opened[os.path.relpath(p, root)] = None
        return real(file, mode, *a, **k)
    builtins.open = watched
    try:
        ok, lines = fn()
    finally:
        builtins.open = real
    data = _load(LOCAL)
    data['run:' + name] = {'src': src, 'ok': bool(ok), 'lines': lines, 'files': {p: _md5(os.path.join(root, p)) for p in _opened}}
    with open(LOCAL + '.tmp', 'w') as f:
        json.dump(data, f, indent=1, sort_keys=True)
    os.replace(LOCAL + '.tmp', LOCAL)
    return ok, lines
