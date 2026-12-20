#!/usr/bin/env python3
"""Builds exact 1:1 Pokemon Black 2 / White 2 Champion Iris VS UI & VFX assets
for 512x384 (2x native Nintendo DS 256x192) — rebuilt cleanly from scratch against
the 64-frame real DS capture.

Assets generated into graphics/EBDX/VS/:
  - iris_vs_v.png / iris_vs_s.png (60x76): sleek bold dynamic B2W2 glyphs with
      sampled top-to-bottom gradient #073ff8 -> #057efa -> #0898fd -> #5ecef1,
      crisp white inner outline + crisp dark navy-black (#060a18) outer rim.
  - iris_vs_v_white.png / iris_vs_s_white.png (60x76): pure solid white silhouettes
      used during the initial giant top/bottom zoom-in -> first center clash!
  - iris_vs_dot.png (24x24): neat round circular period matching DS proportions.
  - iris_bolt0..5.png (128x384): 6 frames of smooth, luminous, organic white-core /
      soft-bloomed cyan-blue plasma lightning undulating down the center seam x=256.
  - iris_shockwave.png (320x320): soft-bloomed white-cyan reveal plasma shockwave
      cloud (expands & dissipates completely 2.16-2.56s; NO permanent starburst!).
  - iris_flare.png (96x96): soft optical white-cyan lens-flare orb (3-4 transient
      blooms during 2.18-2.54s; ZERO hard pixel diamonds!).

Usage:
    python3 -I tools/vs/make_iris_vs_assets.py
"""
import math
import os
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'graphics', 'EBDX', 'VS')

# Sampled verbatim from real DS B2W2 Champion Iris footage
VS_GRAD = [
    (7, 63, 248),     # #073ff8 top
    (8, 88, 248),     # #0858f8 upper-mid
    (5, 126, 250),    # #057efa mid
    (3, 135, 251),    # #0387fb lower-mid
    (8, 152, 253),    # #0898fd lower
    (94, 206, 241),   # #5ecef1 bottom highlight
]


def grad_color(t):
    t = max(0.0, min(1.0, t))
    f = t * (len(VS_GRAD) - 1)
    i = min(len(VS_GRAD) - 2, int(f))
    u = f - i
    a, b = VS_GRAD[i], VS_GRAD[i + 1]
    return tuple(int(round(a[k] + (b[k] - a[k]) * u)) for k in range(3))


def outline_mask(mask_img, white_r=1.35, black_r=2.55):
    """Returns (colored_rgba, pure_white_rgba) on native grid with crisp white inner + dark navy outer rim."""
    w, h = mask_img.size
    m = mask_img.load()
    filled = [(x, y) for y in range(h) for x in range(w) if m[x, y] > 128]
    if not filled:
        empty = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        return empty, empty.copy()
    y0 = min(y for _, y in filled)
    y1 = max(y for _, y in filled)
    span = max(1, y1 - y0)

    wr2 = white_r * white_r
    br2 = black_r * black_r
    max_step = int(math.ceil(black_r))

    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    wh = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = out.load()
    wpx = wh.load()
    for y in range(h):
        for x in range(w):
            if m[x, y] > 128:
                r, g, b = grad_color((y - y0) / span)
                px[x, y] = (r, g, b, 255)
                wpx[x, y] = (255, 255, 255, 255)
                continue
            min_d2 = 9999.0
            for dy in range(-max_step, max_step + 1):
                ny = y + dy
                if 0 <= ny < h:
                    for dx in range(-max_step, max_step + 1):
                        nx = x + dx
                        if 0 <= nx < w and m[nx, ny] > 128:
                            d2 = dx * dx + dy * dy
                            if d2 < min_d2:
                                min_d2 = d2
            if min_d2 <= wr2:
                px[x, y] = (255, 255, 255, 255)
                wpx[x, y] = (255, 255, 255, 255)
            elif min_d2 <= br2:
                px[x, y] = (6, 10, 24, 255)
    return out, wh


def draw_thick_curve(draw, pts, radius):
    for a, b in zip(pts, pts[1:]):
        steps = max(int(math.hypot(b[0] - a[0], b[1] - a[1]) * 3), 1)
        for s in range(steps + 1):
            x = a[0] + (b[0] - a[0]) * s / steps
            y = a[1] + (b[1] - a[1]) * s / steps
            draw.ellipse([x - radius, y - radius, x + radius, y + radius], fill=255)


def build_vs_glyphs():
    # Sleeker, sharper native 30x38 canvas -> 2x = 60x76
    W, H = 30, 38

    # --- "V" (sleek dynamic B2W2 V)
    mv = Image.new('L', (W * 4, H * 4), 0)
    dv = ImageDraw.Draw(mv)
    pts_v = [
        (5.0 * 4, 4.5 * 4), (11.5 * 4, 4.5 * 4), (15.0 * 4, 24.5 * 4),
        (18.5 * 4, 4.5 * 4), (25.0 * 4, 4.5 * 4), (18.2 * 4, 33.0 * 4), (11.8 * 4, 33.0 * 4)
    ]
    dv.polygon(pts_v, fill=255)
    mv_nat = mv.resize((W, H), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 120 else 0)
    iv, iv_w = outline_mask(mv_nat, white_r=1.35, black_r=2.55)
    iv.resize((W * 2, H * 2), Image.Resampling.NEAREST).save(os.path.join(OUT, 'iris_vs_v.png'))
    iv_w.resize((W * 2, H * 2), Image.Resampling.NEAREST).save(os.path.join(OUT, 'iris_vs_v_white.png'))

    # --- "S" (sleek curved B2W2 sports S)
    ms = Image.new('L', (W * 4, H * 4), 0)
    ds = ImageDraw.Draw(ms)
    s_curve = [
        (22.2 * 4, 9.6 * 4),
        (20.4 * 4, 6.8 * 4),
        (16.2 * 4, 5.8 * 4),
        (11.4 * 4, 6.5 * 4),
        (8.6 * 4, 9.5 * 4),
        (8.5 * 4, 13.0 * 4),
        (11.2 * 4, 16.0 * 4),
        (15.6 * 4, 18.2 * 4),
        (20.2 * 4, 20.6 * 4),
        (22.2 * 4, 24.2 * 4),
        (21.6 * 4, 28.4 * 4),
        (18.2 * 4, 31.0 * 4),
        (12.8 * 4, 31.2 * 4),
        (8.6 * 4, 29.2 * 4),
        (7.4 * 4, 26.8 * 4),
    ]
    draw_thick_curve(ds, s_curve, radius=2.65 * 4)
    ms_nat = ms.resize((W, H), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 115 else 0)
    is_, is_w = outline_mask(ms_nat, white_r=1.35, black_r=2.55)
    is_.resize((W * 2, H * 2), Image.Resampling.NEAREST).save(os.path.join(OUT, 'iris_vs_s.png'))
    is_w.resize((W * 2, H * 2), Image.Resampling.NEAREST).save(os.path.join(OUT, 'iris_vs_s_white.png'))

    # --- "." (neat round circular period -> 12x12 native -> 24x24 2x)
    md = Image.new('L', (12 * 4, 12 * 4), 0)
    dd = ImageDraw.Draw(md)
    dd.ellipse([3.6 * 4, 3.6 * 4, 8.4 * 4, 8.4 * 4], fill=255)
    md_nat = md.resize((12, 12), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 120 else 0)
    id_, _ = outline_mask(md_nat, white_r=1.3, black_r=2.4)
    id_.resize((24, 24), Image.Resampling.NEAREST).save(os.path.join(OUT, 'iris_vs_dot.png'))


def build_plasma_lightning():
    """6 smooth frames of luminous soft-bloomed white-core / cyan-blue plasma lightning
    (128x384 RGBA) — matches the real DS smooth glowing undulating plasma seam with
    wispy branches/loops and ZERO clunky hard-edged blue cutouts."""
    W, H = 128, 384
    CX = W // 2

    def eval_curve(phase, amp_scale=1.0, freq_mul=1.0):
        pts = []
        for y in range(0, H + 8, 8):
            yy = min(H - 1, y)
            # Keep anchored tightly near center x=64 at very top/bottom & center VS
            env = 0.65 + 0.35 * math.sin(yy / H * math.pi)
            dx = (
                math.sin(yy * 0.032 * freq_mul + phase) * 9.0
                + math.sin(yy * 0.088 * freq_mul - phase * 1.7) * 5.2
                + math.cos(yy * 0.17 * freq_mul + phase * 2.3) * 2.4
            ) * env * amp_scale
            pts.append((CX + dx, yy))
        return pts

    for idx in range(6):
        ph = idx * (2.0 * math.pi / 6.0)
        main_a = eval_curve(ph, 1.0, 1.0)
        main_b = eval_curve(ph + 2.1, 1.35, 1.18)
        # Wispy upper & lower secondary plasma tendrils (gentle open forks)
        branches = []
        for by_start, by_end, side, bph in [
            (40, 152, -1, ph + 0.5),
            (56, 168,  1, ph + 2.4),
            (224, 336, -1, ph + 1.3),
            (240, 356,  1, ph + 3.7),
        ]:
            bpts = []
            span = by_end - by_start
            for s in range(13):
                u = s / 12.0
                y = by_start + span * u
                arch = math.sin(u * math.pi) * (14.0 + 7.0 * math.sin(bph + u * 3.0)) * side
                zig = math.sin(u * 14.0 + bph * 2.0) * 3.5
                bpts.append((CX + arch + zig, y))
            branches.append(bpts)

        # Layer 1: Wide soft electric-blue outer plasma glow
        g_out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d_out = ImageDraw.Draw(g_out)
        d_out.line(main_a, fill=(24, 128, 255, 185), width=22, joint='curve')
        d_out.line(main_b, fill=(32, 168, 255, 130), width=14, joint='curve')
        for br in branches:
            d_out.line(br, fill=(28, 150, 255, 115), width=8, joint='curve')
        # Subtle brighter flare near center seam (y=180..228) and top/bottom entry
        d_out.ellipse([CX - 34, 166, CX + 34, 242], fill=(48, 190, 255, 95))
        g_out = g_out.filter(ImageFilter.GaussianBlur(radius=9.0))

        # Layer 2: Mid bright ice-cyan sheath
        g_mid = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d_mid = ImageDraw.Draw(g_mid)
        d_mid.line(main_a, fill=(108, 232, 255, 235), width=11, joint='curve')
        d_mid.line(main_b, fill=(136, 240, 255, 185), width=6, joint='curve')
        for br in branches:
            d_mid.line(br, fill=(116, 234, 255, 180), width=4, joint='curve')
        g_mid = g_mid.filter(ImageFilter.GaussianBlur(radius=3.5))

        # Layer 3: Blazing white hot plasma core
        g_core = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d_core = ImageDraw.Draw(g_core)
        d_core.line(main_a, fill=(255, 255, 255, 255), width=5, joint='curve')
        d_core.line(main_b, fill=(235, 252, 255, 220), width=3, joint='curve')
        for br in branches:
            d_core.line(br, fill=(245, 254, 255, 235), width=2, joint='curve')
        g_core = g_core.filter(ImageFilter.GaussianBlur(radius=0.8))

        comp = Image.alpha_composite(g_out, g_mid)
        comp = Image.alpha_composite(comp, g_core)
        comp.save(os.path.join(OUT, f'iris_bolt{idx}.png'))


def build_reveal_shockwave_and_flare():
    """Soft-bloomed reveal plasma shockwave (320x320) & soft optical lens-flare orb (96x96)."""
    # 1. Reveal shockwave cloud (2.16-2.56s ONLY — dissipates completely during VS hold!)
    S = 320
    C = S / 2.0
    sw = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    px = sw.load()
    for y in range(S):
        for x in range(S):
            dx, dy = x - C, y - C
            r = math.hypot(dx, dy) / (S * 0.48)
            if r >= 1.0:
                continue
            ang = math.atan2(dy, dx)
            # Soft organic cloud billows + gentle radial rays (NO cartoon jagged triangles!)
            billow = 0.88 + 0.12 * math.sin(ang * 7.0) + 0.08 * math.cos(ang * 11.0 + 0.9)
            u = r / billow
            if u >= 1.0:
                continue
            core = max(0.0, 1.0 - (u / 0.55) ** 1.8)
            halo = max(0.0, 1.0 - u ** 1.45)
            # Soft white core transitioning smoothly into luminous cyan-blue plasma cloud
            rr = int(round(45 + 210 * core))
            gg = int(round(195 + 60 * core))
            bb = 255
            aa = int(round(255 * min(1.0, core * 0.9 + halo * 0.85)))
            px[x, y] = (rr, gg, bb, aa)
    sw = sw.filter(ImageFilter.GaussianBlur(radius=3.0))
    sw.save(os.path.join(OUT, 'iris_shockwave.png'))

    # 2. Soft optical lens-flare orb (96x96 — smooth white orb + translucent cyan halo + soft glint)
    F = 96
    FC = F / 2.0
    fl = Image.new('RGBA', (F, F), (0, 0, 0, 0))
    fpx = fl.load()
    for y in range(F):
        for x in range(F):
            dx, dy = x - FC, y - FC
            r = math.hypot(dx, dy) / (F * 0.46)
            if r >= 1.0:
                continue
            core = max(0.0, 1.0 - (r / 0.36) ** 1.9)
            halo = max(0.0, 1.0 - r ** 1.7)
            # Delicate horizontal/vertical optical diffraction streak
            streak = (
                math.exp(-abs(dy) * 0.42) * math.exp(-abs(dx) * 0.06)
                + math.exp(-abs(dx) * 0.42) * math.exp(-abs(dy) * 0.06)
            ) * 0.48
            v = min(1.0, core + halo * 0.55 + streak * (1.0 - r))
            if v <= 0.01:
                continue
            w_mix = min(1.0, core * 1.15 + streak * 0.7)
            rr = int(round(90 + 165 * w_mix))
            gg = int(round(220 + 35 * w_mix))
            bb = 255
            aa = int(round(255 * v))
            fpx[x, y] = (rr, gg, bb, aa)
    fl = fl.filter(ImageFilter.GaussianBlur(radius=1.0))
    fl.save(os.path.join(OUT, 'iris_flare.png'))


def main():
    os.makedirs(OUT, exist_ok=True)
    build_vs_glyphs()
    build_plasma_lightning()
    build_reveal_shockwave_and_flare()
    # Clean up deprecated permanent starburst sticker if still present
    old_sb = os.path.join(OUT, 'iris_starburst.png')
    if os.path.exists(old_sb):
        os.remove(old_sb)
    print('make_iris_vs_assets: built clean 1:1 B2W2 VS UI & plasma VFX assets in', OUT)


if __name__ == '__main__':
    main()
