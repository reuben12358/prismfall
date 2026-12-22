"""Cut the big tileset sheets into slices the game can load one at a time (Claude, 2026-12-22).

  python3 -I tools/tileset_slices.py <game>/Graphics         (tools/overlay_reskin.py runs it on every build)

PF Rejuv is 114,240 pixels tall: 117 MB once decoded, and the engine decoded all of it on every map change, and again
for every different tile an event wears. A map uses about a hundred of its 25,000 tiles. With the slices there, Core 077
loads only the ones a map needs (median 15 of 446).

Writes Graphics/Tilesets/slices/<sheet>/NNN.png (64 tiles each: 8 across, 8 down) and index.txt:
    size <bytes> sha1 <...>      of the sheet it was cut from: the game checks the size and uses the whole sheet if it
                                 differs; this tool checks both
    <slice numbers that hold something>            an empty slice has no file
Sheets under MIN_HEIGHT are left whole. A sheet that hasn't changed is skipped.
"""
import hashlib
import os
import shutil
import sys

from PIL import Image

Image.MAX_IMAGE_PIXELS = None
MIN_HEIGHT = 4096
SIDE = 256


def slice_sheet(path, out):
    size = os.path.getsize(path)
    index = os.path.join(out, 'index.txt')
    head = 'size %d sha1 %s' % (size, hashlib.sha1(open(path, 'rb').read()).hexdigest())
    if os.path.isfile(index) and open(index).readline().strip() == head: return None
    if os.path.isdir(out): shutil.rmtree(out)
    os.makedirs(out)
    im = Image.open(path)
    im.load()
    alpha = im.convert('RGBA').getchannel('A')
    have = []
    for n in range((im.height + SIDE - 1) // SIDE):
        box = (0, n * SIDE, SIDE, (n + 1) * SIDE)
        if not alpha.crop(box).getbbox(): continue
        part = im.crop(box)
        kw = {'transparency': im.info['transparency']} if 'transparency' in im.info else {}
        part.save(os.path.join(out, '%03d.png' % n), **kw)
        have.append(n)
    with open(index, 'w') as f:                       # last: a half-written folder has no index and isn't used
        f.write(head + '\n' + ' '.join(map(str, have)) + '\n')
    return len(have)


def run(graphics):
    root = os.path.join(graphics, 'Tilesets')
    made = kept = 0
    names = set()
    for f in sorted(os.listdir(root)):
        path = os.path.join(root, f)
        if not f.endswith('.png'): continue
        with Image.open(path) as im:
            w, h = im.size
        if w != SIDE or h < MIN_HEIGHT: continue
        names.add(f[:-4])
        n = slice_sheet(path, os.path.join(root, 'slices', f[:-4]))
        if n is None: kept += 1
        else: made += 1
    old = os.path.join(root, 'slices')
    for d in os.listdir(old) if os.path.isdir(old) else []:
        if d not in names: shutil.rmtree(os.path.join(old, d))
    print('Tileset slices: %d sheet(s) cut, %d already cut' % (made, kept))


if __name__ == '__main__':
    run(sys.argv[1])
