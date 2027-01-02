#!/usr/bin/env python3
"""real_chars.py : the things that stand on a map and can change, cut off real sheets.  (Claude 2027-01-02)

Reuben: "no pixel art to be made by code... i need real art which is either created with existing assets or with new assets."  The levers, lamps, tablets and crates of the puzzles were drawn by a script.  This draws nothing: it takes whole
drawings off the artists' sheets (real_kit.py's SHEETS and its rules: 16-dot art doubled, the paper taken away), stands them in the middle of a frame with their feet at the bottom, and lays the frames out as a character sheet,
four across and four down.  A row is a state (PrismfallPuzzles::Box shows it on the map): the event looks down for the first, left for the second, right for the third, up for the fourth.

    python3 -I tools/art/real_chars.py           writes graphics/Characters/NAME.png for every entry of mapgen/data/real_chars.json
    python3 -I tools/art/real_chars.py --check   says if one isn't what the table makes

mapgen/data/real_chars.json, a name: {what, frame [w, h], rows: [[part, ...] x 1 to 4 (the last one is used for any row not given)]}.  A part is [sheet, x, y, w, h, lift]: a box on the artist's sheet in that sheet's own dots, and how many dots
of ours it stands above the foot of the frame (0 if left out); parts are laid one on another, the first at the back: an orb on a stand.  `columns`: each row's four frames in turn, for more than four states."""
import json, os, sys
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import real_kit as K
TABLE, OUT = os.path.join(ROOT, 'mapgen', 'data', 'real_chars.json'), os.path.join(ROOT, 'graphics', 'Characters'); _S = {}


def cut(part):
    k, x, y, w, h = part[:5]
    if k.endswith('.png'): return Image.open(os.path.join(ROOT, k)).convert('RGBA').crop((x, y, x + w, y + h)), (part[5] if len(part) > 5 else 0)
    if k not in _S:
        s = K.sheet(k); _S[k] = s if isinstance(s, Image.Image) else Image.fromarray(np.asarray(s))
    z = K.SHEETS[k][1]; return _S[k].convert('RGBA').crop((x * z, y * z, (x + w) * z, (y + h) * z)), (part[5] if len(part) > 5 else 0)


def frame(parts, size):
    f = Image.new('RGBA', tuple(size), (0, 0, 0, 0))
    for p in parts:
        i, lift = cut(p); b = i.getbbox(); i = i.crop(b)
        f.alpha_composite(i, ((size[0] - i.width) // 2 // 2 * 2, size[1] - i.height - lift))
    return f


def make(e):
    w, h = e['frame']; out = Image.new('RGBA', (w * 4, h * 4), (0, 0, 0, 0))
    if e.get('columns'):
        for r in range(4):
            for c in range(4): cells = e['columns'][min(r, len(e['columns']) - 1)]; out.paste(frame(cells[min(c, len(cells) - 1)], (w, h)), (c * w, r * h))
    else:
        for r in range(4):
            f = frame(e['rows'][min(r, len(e['rows']) - 1)], (w, h))
            for c in range(4): out.paste(f, (c * w, r * h))
    return out


if __name__ == '__main__':
    bad = 0; T = json.load(open(TABLE, encoding='utf-8'))
    for n, e in T.items():
        f = os.path.join(OUT, n + '.png'); i = make(e)
        if '--check' in sys.argv: bad += not os.path.exists(f) or np.asarray(Image.open(f).convert('RGBA')).tobytes() != np.asarray(i).tobytes()
        else: i.save(f)
    print('real_chars: %s (%d)' % ('FAIL, %d differ' % bad if bad else 'ok', len(T))); sys.exit(bool(bad))
