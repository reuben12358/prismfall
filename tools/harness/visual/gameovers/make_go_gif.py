#!/usr/bin/env python3
"""One game-over clip: the PNG frames of a capture (tools/harness/visual/gameovers/010_GameOverClips.rb, one frame
per STEP_MS of game time) -> docs/gameovers/go_<key>.gif, 512x384, <= 2 MB.

  python3 -I make_go_gif.py FRAMES_DIR OUT.gif [--ms 100] [--max-mb 2.0]

Frames are never redrawn. Consecutive frames that differ by less than a blinking text arrow are shown once, for
their summed time (a held message is one frame), and anything still on screen longer than --hold-ms is cut to it.
If the file is over the limit, it is rebuilt with fewer colours, then with every other moving frame dropped."""
import argparse, glob, os, sys
from PIL import Image, ImageChops


def changed(a, b):
    box = ImageChops.difference(a, b).getbbox()
    if box is None:
        return 0
    d = ImageChops.difference(a.crop(box), b.crop(box)).convert("L").point(lambda v: 255 if v > 24 else 0)
    return d.histogram()[255]


def load(frames_dir, ms, hold_ms, same_px):
    files = sorted(glob.glob(os.path.join(frames_dir, "*.png")) + glob.glob(os.path.join(frames_dir, "*.bmp")))
    kept, durs = [], []
    for f in files:
        im = Image.open(f).convert("RGB")
        if im.size != (512, 384):
            im = im.resize((512, 384), Image.NEAREST)
        if kept and changed(kept[-1], im) < same_px:
            durs[-1] += ms
            continue
        kept.append(im); durs.append(ms)
    durs = [min(d, hold_ms) for d in durs]
    return files, kept, durs


def build(out, frames, durs, colors):
    n = len(frames)
    pick = frames[::max(1, n // 24)][:30]
    sheet = Image.new("RGB", (512 * 6, 384 * ((len(pick) + 5) // 6)))
    for i, im in enumerate(pick):
        sheet.paste(im, (512 * (i % 6), 384 * (i // 6)))
    pal = sheet.quantize(colors=colors, method=Image.Quantize.MEDIANCUT)
    q = [im.quantize(palette=pal, dither=Image.Dither.NONE) for im in frames]
    q[0].save(out, save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=False, disposal=1)
    return os.path.getsize(out)


def thin(frames, durs, long_ms):
    """drop every other frame of a moving stretch (frames shown for less than long_ms), keeping the time"""
    f2, d2 = [], []
    skip = False
    for im, d in zip(frames, durs):
        if d < long_ms and f2 and d2[-1] < long_ms * 3 and not skip:
            d2[-1] += d; skip = True
            continue
        skip = False
        f2.append(im); d2.append(d)
    return f2, d2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frames"); ap.add_argument("out")
    ap.add_argument("--ms", type=int, default=100)
    ap.add_argument("--hold-ms", type=int, default=3200)
    ap.add_argument("--same-px", type=int, default=500)
    ap.add_argument("--max-mb", type=float, default=2.0)
    a = ap.parse_args()
    files, frames, durs = load(a.frames, a.ms, a.hold_ms, a.same_px)
    if not frames:
        sys.exit("no frames in %s" % a.frames)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    limit = a.max_mb * 1e6
    note = ""
    for colors, thinning in ((160, 0), (112, 0), (112, 1), (80, 1), (64, 2), (48, 3)):
        fr, du = frames, durs
        for _ in range(thinning):
            fr, du = thin(fr, du, 250)
        size = build(a.out, fr, du, colors)
        note = "%d colours, thinned x%d" % (colors, thinning)
        if size <= limit:
            break
    print("wrote %s: %d captured -> %d shown, %.1f s, %.2f MB (%s)%s" % (
        a.out, len(files), len(fr), sum(du) / 1000.0, size / 1e6, note, "" if size <= limit else "  STILL OVER THE LIMIT"))


if __name__ == "__main__":
    main()
