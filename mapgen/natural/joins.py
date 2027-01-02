"""joins.py [NAME_ID or path/to/NAME_ID.py ...] : do the roads meet the steps and the decks?  Prints every flight of steps whose road is a tile off, or wider or narrower than it is.  (Claude 2026-12-28)"""
import importlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, '..'), os.path.join(HERE, '..', 'layouts'), os.path.join(HERE, 'drawn')]
def runs(row, x, w):
    out, i = [], 0
    while i < len(row):
        if row[i]:
            j = i
            while j < len(row) and row[j]: j += 1
            if i <= x + w and j >= x: out.append((i, j - i))
            i = j
        else: i += 1
    return out
if __name__ == '__main__':
    std = [l.split()[0] for l in open(os.path.join(HERE, 'standard.txt'), encoding='utf-8') if l[:1].isdigit()]
    names = sys.argv[1:] or [f[:-3] for i in std for f in os.listdir(os.path.join(HERE, 'drawn')) if f.endswith('_%s.py' % i)]
    n = 0
    for name in names:
        if name.endswith('.py'): sys.path.insert(0, os.path.dirname(os.path.abspath(name))); name = os.path.basename(name)[:-3]      # a draft: the file you name, not the one that's in the game
        h = importlib.import_module(name).h
        if not hasattr(h, 'c'): continue                                                          # a room: no roads in it
        road = h.c == '_'
        for x, y, w, k, *_ in h.flights:
            for side, r in (('above', y - 1), ('below', y + k)):
                if not 0 <= r < h.H: continue
                for a, b in runs(road[r], x, w):
                    if b <= 6 and (a, b) != (x, w): n += 1; print('%-26s steps x%d w%d, row %d: road %s x%d w%d' % (name, x, w, y, side, a, b))
    print('joins: %d of the roads miss their steps' % n)
