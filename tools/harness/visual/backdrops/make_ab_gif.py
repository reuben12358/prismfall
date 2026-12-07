#!/usr/bin/env python3
"""Labelled real-engine transition captures: half-speed GIFs and an aligned keyframe strip.

Frame dumps come from run_backdrop_stills.sh (BD_TRANSITIONS / BD_MOVES dump every 2nd engine frame, 33 ms).

  gif:  python3 -I make_ab_gif.py gif <dumps> <out.gif> --t0 N --from A --to B --title "..." --tag BEFORE
                                      [--phases "0:impact;0.2:front;..."] [--ms 66]
                                      [--segments "A:B:STEP:MS;..."]  variable speed (dumps A..B, every STEP-th, MS each)
                                      [--events <demo.log>]           caption each frame with the last battle message
  pair: python3 -I make_ab_gif.py pair <before dumps> <after dumps> <out.gif> --t0 N --from S --to E --title "..."
                                      [--t0b N] [--phases ...] [--before-label ".."] [--after-label ".."]
        BEFORE | AFTER side by side, frame-synced on the field change (t0 / t0b), one caption bar for both
  keys: python3 -I make_ab_gif.py keys <out.png> --times "-0.1,0.1,0.3" --row "LABEL|<dumps>|t0" [--row ...]
                                      [--section "HEADING"] (between rows, in order) [--palette]

--t0 is the dump index where the field change starts (t = 0); every frame is captioned with its time from t0
and, with --phases, the phase it is in. Frames are never retouched: the caption is a bar below the frame.
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
ENGINE = ("REAL ENGINE CAPTURE - mkxp-z 2.4.2 (Linux, Xvfb + Mesa llvmpipe) - Essentials v21.1 + Elite Battle: DX "
          "+ Prismfall plugins - every 2nd engine frame")
DUMP_S = 2 / 60.0


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()


F_S, F_B, F_TAG = font("DejaVuSans.ttf", 10), font("DejaVuSans-Bold.ttf", 12), font("DejaVuSans-Bold.ttf", 15)


def arg(args, k, default=None):
    return args[args.index(k) + 1] if k in args else default


def frames(d):
    return [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith((".bmp", ".png"))]


def phase_of(phases, t):
    cur = ""
    for start, name in phases:
        if t >= start:
            cur = name
    return cur


def wrap(text, fnt, width):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def caption(im, tag, title, t, phase, speed, bar=None):
    """Frame + caption bar below it (tag, title, time and phase, engine line); returns (image, bar height)."""
    w, h = im.size
    tl = wrap(title, F_B, w - 100)
    pl = wrap("t = %+.2f s%s" % (t, ("  |  " + phase) if phase else ""), F_B, w - 12)
    el = wrap(ENGINE + " - " + speed, F_S, w - 12)
    need = 6 + max(22, 16 * len(tl)) + 4 + 16 * len(pl) + 2 + 12 * len(el) + 4
    bar = max(bar or 0, need)
    out = Image.new("RGB", (w, h + bar), (16, 18, 24))
    out.paste(im, (0, 0))
    d = ImageDraw.Draw(out)
    col = (255, 120, 110) if tag.upper().startswith("BEFORE") else (120, 240, 170)
    tx = 6
    if tag:
        d.rectangle([0, h, 86, h + 24], fill=(40, 30, 34) if col[0] > 200 else (24, 44, 34))
        d.text((6, h + 4), tag, font=F_TAG, fill=col)
        tx = 94
    for i, line in enumerate(tl):
        d.text((tx, h + 5 + 16 * i), line, font=F_B, fill=(255, 210, 110))
    y = h + 6 + max(22, 16 * len(tl)) + 4
    for line in pl:
        d.text((6, y), line, font=F_B, fill=(235, 235, 235)); y += 16
    y += 2
    for line in el:
        d.text((6, y), line, font=F_S, fill=(150, 156, 170)); y += 12
    return out, need


def parse_phases(args):
    phases = []
    for p in (arg(args, "--phases", "") or "").split(";"):
        if ":" in p:
            s, n = p.split(":", 1)
            phases.append((float(s), n))
    return phases


def speed_name(ms, step=1):
    real = step * DUMP_S * 1000 / ms            # engine time shown per GIF time
    if abs(real - 0.5) < 0.02:
        return "half speed"
    if abs(real - 1) < 0.02:
        return "real time"
    return "%.2gx speed" % real


def log_events(path):
    """'@N text' lines of a BD_MOVES demo.log -> [(dump, text)] in order (split per battle by the caller's range)."""
    out = []
    for line in open(path, encoding="utf-8", errors="replace"):
        line = line.strip()
        if line.startswith("@") and " " in line:
            n, text = line[1:].split(" ", 1)
            if n.isdigit():
                out.append((int(n), text))
    return out


def make_gif(args):
    src, out = args[1], args[2]
    t0, a, b = int(arg(args, "--t0")), int(arg(args, "--from")), int(arg(args, "--to"))
    title, tag = arg(args, "--title", ""), arg(args, "--tag", "")
    ms = int(arg(args, "--ms", 66))
    phases = parse_phases(args)
    base = int(arg(args, "--base", 0))          # dump index of the first file in <dumps> (pruned dump folders)
    segs = []
    for sg in (arg(args, "--segments", "") or "").split(";"):
        if sg.count(":") == 3:
            sa, sb, st, sm = (int(v) for v in sg.split(":"))
            segs.append((sa, sb, st, sm))
    if not segs:
        segs = [(a, b, 1, ms)]
    events = log_events(arg(args, "--events")) if arg(args, "--events") else []
    events = [(n, t) for n, t in events if a - 400 <= n <= b]
    allf = frames(src)
    plan = []                                    # (dump index, ms, speed label)
    for sa, sb, st, sm in segs:
        for i in range(sa, sb + 1, st):
            plan.append((i, sm, speed_name(sm, st)))

    def phase_at(i, t):
        p = phase_of(phases, t)
        ev = [txt for n, txt in events if n <= i]
        if ev:
            p = (p + "  |  " if p else "") + "message: " + ev[-1]
        return p
    bar = 0
    for i, sm, sp in plan:
        t = (i - t0) * DUMP_S
        bar = max(bar, caption(Image.new("RGB", (512, 4)), tag, title, t, phase_at(i, t), sp)[1])
    caps, durs = [], []
    for i, sm, sp in plan:
        t = (i - t0) * DUMP_S
        caps.append(caption(Image.open(allf[i - base]).convert("RGB"), tag, title, t, phase_at(i, t), sp, bar)[0])
        durs.append(sm)
    q = [c.quantize(192, dither=Image.NONE) for c in caps]
    q[0].save(out, save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=False)
    print(out, len(q), "frames", os.path.getsize(out) // 1024, "KB")


def make_pair(args):
    """BEFORE | AFTER side by side, synced on the field change, each panel labelled above, one caption bar."""
    srcb, srca, out = args[1], args[2], args[3]
    t0 = int(arg(args, "--t0"))
    t0b = int(arg(args, "--t0b", t0))
    s, e = int(arg(args, "--from")), int(arg(args, "--to"))       # dump offsets from t0
    title = arg(args, "--title", "")
    lb = arg(args, "--before-label", "BEFORE: EBDX colour fade")
    la = arg(args, "--after-label", "AFTER: staged in-room transition")
    ms = int(arg(args, "--ms", 66))
    phases = parse_phases(args)
    fb, fa = frames(srcb), frames(srca)
    head = 22
    caps = []
    bar = 0
    for o in range(s, e + 1):
        t = o * DUMP_S
        bar = max(bar, caption(Image.new("RGB", (1024, 4)), "", title, t, phase_of(phases, t), speed_name(ms))[1])
    for o in range(s, e + 1):
        t = o * DUMP_S
        ib = Image.open(fb[max(0, min(t0b + o, len(fb) - 1))]).convert("RGB")
        ia = Image.open(fa[max(0, min(t0 + o, len(fa) - 1))]).convert("RGB")
        w, h = ib.size
        top = Image.new("RGB", (2 * w + 4, h + head), (16, 18, 24))
        top.paste(ib, (0, head))
        top.paste(ia, (w + 4, head))
        d = ImageDraw.Draw(top)
        d.rectangle([0, 0, w, head - 1], fill=(40, 30, 34))
        d.rectangle([w + 4, 0, 2 * w + 4, head - 1], fill=(24, 44, 34))
        d.text((6, 4), lb, font=F_B, fill=(255, 120, 110))
        d.text((w + 10, 4), la, font=F_B, fill=(120, 240, 170))
        caps.append(caption(top, "", title, t, phase_of(phases, t), speed_name(ms), bar)[0])
    q = [c.quantize(192, dither=Image.NONE) for c in caps]
    q[0].save(out, save_all=True, append_images=q[1:], duration=ms, loop=0, optimize=False)
    print(out, len(q), "frames", os.path.getsize(out) // 1024, "KB")


def make_keys(args):
    out = args[1]
    times = [float(x) for x in arg(args, "--times").split(",")]
    items = [(k, args[i + 1]) for i, k in enumerate(args) if k in ("--row", "--section")]
    rows = [v.split("|") for k, v in items if k == "--row"]
    nsec = sum(1 for k, _ in items if k == "--section")
    title = arg(args, "--title", "")
    tw, th = 256, 192
    head, lab, sech = 30, 150, 24
    sheet = Image.new("RGB", (lab + tw * len(times), head + 16 + len(rows) * (th + 6) + nsec * sech + 16), (16, 18, 24))
    d = ImageDraw.Draw(sheet)
    d.text((6, 6), title, font=F_B, fill=(255, 210, 110))
    for j, t in enumerate(times):
        d.text((lab + j * tw + 4, head), "t = %+.2f s" % t, font=F_B, fill=(235, 235, 235))
    y = head + 16
    for kind, val in items:
        if kind == "--section":
            d.rectangle([0, y + 2, sheet.width, y + sech - 4], fill=(40, 42, 56))
            d.text((6, y + 5), val, font=F_B, fill=(255, 210, 110))
            y += sech
            continue
        label, src, t0 = val.split("|")[:3]
        base = int(val.split("|")[3]) if val.count("|") >= 3 else 0
        fs = frames(src)
        lines = label.split("\\n")
        col = (255, 120, 110) if lines[0].upper().startswith("BEFORE") else (120, 240, 170)
        for li, line in enumerate(lines):
            d.text((6, y + 6 + li * 16), line, font=F_B if li == 0 else F_S, fill=col if li == 0 else (200, 204, 214))
        for j, t in enumerate(times):
            i = int(round(int(t0) + t / DUMP_S)) - base
            i = max(0, min(i, len(fs) - 1))
            sheet.paste(Image.open(fs[i]).convert("RGB").resize((tw, th), Image.LANCZOS), (lab + j * tw, y))
        y += th + 6
    d.text((6, sheet.height - 14), ENGINE, font=F_S, fill=(150, 156, 170))
    if "--palette" in args:                       # 256-colour PNG: a third of the size, no visible loss at this scale
        sheet = sheet.quantize(256, method=Image.MEDIANCUT, dither=Image.NONE)
    sheet.save(out, optimize=True)
    print(out, sheet.size)


if __name__ == "__main__":
    {"gif": make_gif, "pair": make_pair, "keys": make_keys}[sys.argv[1]](sys.argv[1:])
