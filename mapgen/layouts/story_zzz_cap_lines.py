"""Each Warden's badge line quotes the next cap: kept in step with the cap table (2026-12-14).

Reuben, 2026-12-14: "redo the level caps", "starting acts with a level cap that is divisible by 5". Every Warden from
Dorian to Juno says, as the badge changes hands, that "Pokémon up to level N will heed you", and N had drifted through
three cap curves: Dorian said thirty-five, Tamsin forty, Kaito forty-seven. This layer reads the caps from
plugins/Prismfall Core/001_Config.rb (GYMS) and rewrites N in those lines to the cap the new badge opens, the next
Warden's, in words. Nothing else in the line changes, and nothing else in the spec.

It runs last (story_zzz_*), after the layouts and layers that write these lines (story_ch4.py 174, Gemini's
circuit_gym.py 193, story_ch6.py 213, story_ch7.py 233, Gemini's ironreach_gym.py 274, verdance 293) and after any of
them regenerates a spec. Re-runnable: a line that already says the right number is left alone. Changing a cap in GYMS
and running this again updates every line. Dorian's (154) and Tamsin's (131) are the exception: build.py remakes those
two puzzle rooms from mapgen/gen_playhouse.py and gen_loomhouse.py, so their number lives in the generators' text
(set there 2026-12-14); this layer still checks them and prints a line if they drift.

    python3 -I layouts/story_zzz_cap_lines.py && python3 -I build.py 154 131 174 193 213 233 274 293 --no-preview
"""
import glob, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yaml
import storylayer as SL

TAG = 'cap_lines'
CONFIG = os.path.join(SL.HERE, '..', 'plugins', 'Prismfall Core', '001_Config.rb')
# map -> badges held once its Warden's badge is handed over (so the line quotes GYMS[that][:cap], the next Warden's)
BADGE_MAPS = {154: 1, 131: 2, 174: 3, 193: 4, 213: 5, 233: 6, 274: 8, 293: 9}
LINE = re.compile(r"(Pokémon up to level )([a-z]+(?:-[a-z]+)?|\d+)(?=('ll| will))")

ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen ' \
       'seventeen eighteen nineteen'.split()
TENS = {2: 'twenty', 3: 'thirty', 4: 'forty', 5: 'fifty', 6: 'sixty', 7: 'seventy', 8: 'eighty', 9: 'ninety'}


def words(n):
    if n < 20: return ONES[n]
    if n == 100: return 'a hundred'
    t, o = divmod(n, 10)
    return TENS[t] + ('-' + ONES[o] if o else '')


def caps():
    src = open(CONFIG, encoding='utf-8').read()
    found = {int(i): int(c) for i, c in re.findall(r'\{ index: (\d+),[^}]*?cap: (\d+)', src)}
    if sorted(found) != list(range(1, 19)): raise SystemExit('story_zzz_cap_lines: GYMS has %s' % sorted(found))
    return [found[i] for i in range(1, 19)]


def retext(x, want, hits):
    if isinstance(x, str):
        new = LINE.sub(lambda m: m.group(1) + want, x)
        if new != x: hits.append((LINE.search(x).group(2), want))
        return new
    if isinstance(x, list): return [retext(v, want, hits) for v in x]
    if isinstance(x, dict): return {k: retext(v, want, hits) for k, v in x.items()}
    return x


def main():
    cap = caps()
    done = set()
    for path in sorted(glob.glob(os.path.join(SL.HERE, 'specs', '*.yaml'))):
        text = open(path, encoding='utf-8').read()
        if 'up to level' not in text: continue
        chunks = text.split('\n---\n')
        changed = False
        for i, chunk in enumerate(chunks):
            doc = yaml.safe_load(chunk)
            if not doc or doc.get('id') not in BADGE_MAPS: continue
            mid = doc['id']
            want = words(cap[BADGE_MAPS[mid]])
            hits = []
            evs = retext(doc.get('events') or [], want, hits)
            done.add(mid)
            real = [h for h in hits if h[0] != h[1]]
            if not real: continue
            lines = chunk.split('\n')
            k = max(n for n, l in enumerate(lines) if l.startswith('events:'))
            chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
            changed = True
            print('map %d: %s' % (mid, ', '.join('"%s" -> "%s"' % h for h in real)))
        if changed: open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
    missing = sorted(set(BADGE_MAPS) - done)
    if missing: print('story_zzz_cap_lines: no badge line found on map(s) %s' % missing)


if __name__ == '__main__':
    main()
