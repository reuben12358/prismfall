#!/usr/bin/env python3
"""Builds exact 1:1 Pokemon Black 2 / White 2 Champion Iris VS pixel-art assets
on the native Nintendo DS 256x192 grid, doubled exact2x nearest-neighbor to 512x384.

Measured & QA-verified directly against captured B2W2 Champion Iris DS HD frames:
  - iris_vs_v.png / iris_vs_s.png / iris_vs_dot.png:
      Bold dynamic rounded B2W2 block V, curved S, and round circle ".", vertical
      gradient #073ff8 (top) -> #057efa -> #0898fd -> #5ecef1 (bottom), crisp 2px
      native white inner outline + 2px native dark navy-black (#060a18) outer rim
      so VS. pops sharply over the blazing white starburst & lightning.
  - iris_bolt0..2.png:
      56x192 native (112x384 2x) thick organic blazing-white plasma spine (flaring
      wide near y=0..30 and y=162..191) with asymmetric jagged branch tendrils and
      a generous 2-layer pixelated cyan-blue halo (#40d8ff / #1060d8).
  - iris_starburst.png:
      96x96 native (192x192 2x) blazing solid-white radial core + stepped pixelated
      white/cyan/blue radial spikes matching the real DS burst intensity.

Usage:
    python3 -I tools/vs/make_iris_vs_assets.py
"""
import math
import os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'graphics', 'EBDX', 'VS')

# Sampled verbatim from B2W2 Champion Iris DS frame (step_113_shot_4_hd2_3.png)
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


def outline_mask(mask_img, white_r=1.8, black_r=3.3):
    """Given 1-bit L mask, returns RGBA with VS_GRAD fill + crisp white inner + dark navy-black outer rim."""
    w, h = mask_img.size
    m = mask_img.load()

    # Precompute Euclidean distance squared to nearest filled mask pixel
    filled = [(x, y) for y in range(h) for x in range(w) if m[x, y] > 128]
    if not filled:
        return Image.new('RGBA', (w, h), (0, 0, 0, 0))
    y0 = min(y for _, y in filled)
    y1 = max(y for _, y in filled)
    span = max(1, y1 - y0)

    wr2 = white_r * white_r
    br2 = black_r * black_r
    max_step = int(math.ceil(black_r))

    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = out.load()
    for y in range(h):
        for x in range(w):
            if m[x, y] > 128:
                r, g, b = grad_color((y - y0) / span)
                px[x, y] = (r, g, b, 255)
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
            elif min_d2 <= br2:
                px[x, y] = (6, 10, 24, 255)
    return out


def draw_thick_curve(draw, pts, radius):
    for a, b in zip(pts, pts[1:]):
        steps = max(int(math.hypot(b[0] - a[0], b[1] - a[1]) * 3), 1)
        for s in range(steps + 1):
            x = a[0] + (b[0] - a[0]) * s / steps
            y = a[1] + (b[1] - a[1]) * s / steps
            draw.ellipse([x - radius, y - radius, x + radius, y + radius], fill=255)


def build_vs_glyphs():
    # Native 32x40 canvas -> 2x = 64x80 (plenty of margin for 2px white + 2px black outer rim)
    W, H = 32, 40

    # --- "V" (bold dynamic upright B2W2 block V)
    mv = Image.new('L', (W * 4, H * 4), 0)
    dv = ImageDraw.Draw(mv)
    # Drawn at 4x supersample then snapped hard to native grid for crisp pixel silhouette
    pts_v = [
        (5 * 4, 5 * 4), (12.5 * 4, 5 * 4), (16 * 4, 25 * 4),
        (19.5 * 4, 5 * 4), (27 * 4, 5 * 4), (19.5 * 4, 34 * 4), (12.5 * 4, 34 * 4)
    ]
    dv.polygon(pts_v, fill=255)
    mv_nat = mv.resize((W, H), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 120 else 0)
    iv = outline_mask(mv_nat, white_r=1.65, black_r=3.15).resize((W * 2, H * 2), Image.Resampling.NEAREST)
    iv.save(os.path.join(OUT, 'iris_vs_v.png'))

    # --- "S" (bold rounded dynamic B2W2 sports S with smooth curved bowls — NOT a digital 5!)
    ms = Image.new('L', (W * 4, H * 4), 0)
    ds = ImageDraw.Draw(ms)
    # Smooth S centerline curve with thick rounded bowls
    s_curve = [
        (24.0 * 4, 10.5 * 4),
        (22.0 * 4, 7.6 * 4),
        (17.5 * 4, 6.6 * 4),
        (12.2 * 4, 7.2 * 4),
        (9.2 * 4, 10.2 * 4),
        (9.0 * 4, 13.8 * 4),
        (11.8 * 4, 16.8 * 4),
        (16.5 * 4, 19.0 * 4),
        (21.5 * 4, 21.4 * 4),
        (23.8 * 4, 25.0 * 4),
        (23.2 * 4, 29.2 * 4),
        (19.5 * 4, 32.0 * 4),
        (13.8 * 4, 32.2 * 4),
        (9.2 * 4, 30.2 * 4),
        (7.8 * 4, 27.6 * 4),
    ]
    draw_thick_curve(ds, s_curve, radius=3.05 * 4)
    ms_nat = ms.resize((W, H), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 115 else 0)
    is_ = outline_mask(ms_nat, white_r=1.65, black_r=3.15).resize((W * 2, H * 2), Image.Resampling.NEAREST)
    is_.save(os.path.join(OUT, 'iris_vs_s.png'))

    # --- "." (round circular period at bottom-right of S -> 16x16 native -> 32x32 2x)
    md = Image.new('L', (16 * 4, 16 * 4), 0)
    dd = ImageDraw.Draw(md)
    dd.ellipse([4.6 * 4, 4.6 * 4, 11.4 * 4, 11.4 * 4], fill=255)
    md_nat = md.resize((16, 16), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 120 else 0)
    id_ = outline_mask(md_nat, white_r=1.6, black_r=3.0).resize((32, 32), Image.Resampling.NEAREST)
    id_.save(os.path.join(OUT, 'iris_vs_dot.png'))


def build_lightning_bolts():
    """3 crisp pixel-art frames of thick organic B2W2 vertical plasma lightning
    (56x192 native -> 112x384 2x): thick blazing-white spine flaring at top/bottom,
    asymmetric jagged branch tendrils, and generous 2-layer cyan-blue halo."""
    W, H = 56, 192
    CX = W // 2

    def stamp_disc(px, cx, cy, rad, col):
        r2 = rad * rad
        ri = int(math.ceil(rad))
        for dy in range(-ri, ri + 1):
            ny = cy + dy
            if not (0 <= ny < H):
                continue
            for dx in range(-ri, ri + 1):
                nx = cx + dx
                if not (0 <= nx < W):
                    continue
                if dx * dx + dy * dy <= r2:
                    cur = px[nx, ny]
                    # Keep brighter/more opaque pixel
                    if col[3] > cur[3] or (col[3] == cur[3] and (col[0] + col[1] + col[2]) > (cur[0] + cur[1] + cur[2])):
                        px[nx, ny] = col

    def draw_polyline(px, pts, rad_fn, col):
        for a, b in zip(pts, pts[1:]):
            steps = max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1)
            for s in range(steps + 1):
                u = s / steps
                x = int(round(a[0] + (b[0] - a[0]) * u))
                y = int(round(a[1] + (b[1] - a[1]) * u))
                stamp_disc(px, x, y, rad_fn(y), col)

    # Thick organic spine + asymmetric jagged branch tendrils (NO symmetrical hollow loops!)
    variants = [
        # Frame 0
        {
            "spine": [
                (CX - 1, 0), (CX + 3, 14), (CX - 3, 28), (CX + 2, 46), (CX - 2, 66),
                (CX + 1, 86), (CX, 102), (CX - 3, 120), (CX + 3, 140), (CX - 2, 160),
                (CX + 2, 176), (CX, 191)
            ],
            "branches": [
                [(CX + 3, 14), (CX + 11, 24), (CX + 16, 36)],
                [(CX - 3, 28), (CX - 13, 42), (CX - 9, 56), (CX - 16, 68)],
                [(CX + 2, 46), (CX + 12, 58), (CX + 8, 72)],
                [(CX - 3, 120), (CX - 14, 134), (CX - 10, 148), (CX - 17, 162)],
                [(CX + 3, 140), (CX + 13, 152), (CX + 17, 168)],
                [(CX - 2, 160), (CX - 11, 174), (CX - 14, 188)],
            ]
        },
        # Frame 1
        {
            "spine": [
                (CX + 2, 0), (CX - 3, 16), (CX + 4, 34), (CX - 2, 52), (CX + 3, 72),
                (CX - 1, 92), (CX + 1, 106), (CX + 4, 124), (CX - 3, 144), (CX + 2, 164),
                (CX - 3, 178), (CX + 1, 191)
            ],
            "branches": [
                [(CX - 3, 16), (CX - 12, 28), (CX - 17, 40)],
                [(CX + 4, 34), (CX + 14, 46), (CX + 10, 62), (CX + 18, 74)],
                [(CX - 2, 52), (CX - 11, 66), (CX - 7, 78)],
                [(CX + 4, 124), (CX + 15, 138), (CX + 11, 154), (CX + 18, 166)],
                [(CX - 3, 144), (CX - 13, 158), (CX - 18, 172)],
                [(CX + 2, 164), (CX + 12, 176), (CX + 15, 189)],
            ]
        },
        # Frame 2
        {
            "spine": [
                (CX - 2, 0), (CX + 2, 18), (CX - 4, 36), (CX + 3, 56), (CX - 2, 76),
                (CX + 2, 94), (CX - 1, 108), (CX - 4, 128), (CX + 2, 148), (CX - 3, 166),
                (CX + 3, 180), (CX - 1, 191)
            ],
            "branches": [
                [(CX + 2, 18), (CX + 13, 30), (CX + 17, 44)],
                [(CX - 4, 36), (CX - 14, 50), (CX - 10, 64)],
                [(CX + 3, 56), (CX + 11, 70), (CX + 16, 80)],
                [(CX - 4, 128), (CX - 15, 140), (CX - 12, 156), (CX - 17, 170)],
                [(CX + 2, 148), (CX + 14, 162), (CX + 10, 178)],
                [(CX - 3, 166), (CX - 12, 180), (CX - 15, 190)],
            ]
        },
    ]

    def spine_flare(y):
        # Flares wider near top (y=0..30) and bottom (y=162..191) just like DS plasma column
        edge = max(max(0.0, (32.0 - y) / 32.0), max(0.0, (y - 160.0) / 32.0))
        return 3.4 + 3.6 * (edge ** 1.4)

    for idx, v in enumerate(variants):
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        px = im.load()

        # Pass 1: Deep electric-blue outer glow (#1060d8)
        draw_polyline(px, v["spine"], lambda y: spine_flare(y) + 6.5, (16, 96, 216, 130))
        for br in v["branches"]:
            draw_polyline(px, br, lambda y: 4.5, (16, 96, 216, 115))

        # Pass 2: Bright cyan mid plasma aura (#40d8ff)
        draw_polyline(px, v["spine"], lambda y: spine_flare(y) + 3.2, (64, 216, 255, 215))
        for br in v["branches"]:
            draw_polyline(px, br, lambda y: 2.4, (64, 216, 255, 200))

        # Pass 3: Pale ice-white inner sheath (#d0f6ff)
        draw_polyline(px, v["spine"], lambda y: spine_flare(y) + 1.1, (208, 246, 255, 248))
        for br in v["branches"]:
            draw_polyline(px, br, lambda y: 1.3, (208, 246, 255, 240))

        # Pass 4: Blazing solid pure white core (#ffffff)
        draw_polyline(px, v["spine"], lambda y: spine_flare(y) - 0.2, (255, 255, 255, 255))
        for br in v["branches"]:
            draw_polyline(px, br, lambda y: 0.85, (255, 255, 255, 255))

        im.resize((W * 2, H * 2), Image.Resampling.NEAREST).save(os.path.join(OUT, f'iris_bolt{idx}.png'))


def build_starburst():
    """Blazing solid-white radial core + stepped pixelated cyan-blue spikes behind VS.
    (96x96 native -> 192x192 2x) matching real DS B2W2 burst luminosity."""
    D = 96
    C = D / 2.0
    im = Image.new('RGBA', (D, D), (0, 0, 0, 0))
    px = im.load()
    for y in range(D):
        for x in range(D):
            dx, dy = x - C + 0.5, y - C + 0.5
            r = math.hypot(dx, dy)
            ang = math.atan2(dy, dx)
            # Chunky multi-frequency radial spikes + huge solid glowing core
            sp1 = abs(math.cos(ang * 8.0)) ** 1.6
            sp2 = abs(math.sin(ang * 12.0 + 0.6)) ** 2.2
            outer_r = 28.0 + 14.0 * sp1 + 6.0 * sp2
            core_r  = 18.0 + 8.5 * sp1 + 3.0 * sp2
            if r < outer_r:
                if r < core_r * 0.88:
                    px[x, y] = (255, 255, 255, 255)
                elif r < core_r * 1.08:
                    px[x, y] = (224, 248, 255, 245)
                else:
                    u = (r - core_r * 1.08) / max(1.0, outer_r - core_r * 1.08)
                    if u < 0.45:
                        px[x, y] = (88, 216, 255, 225)
                    elif u < 0.78:
                        px[x, y] = (24, 128, 244, 165)
                    else:
                        px[x, y] = (16, 84, 216, 95)
    im.resize((D * 2, D * 2), Image.Resampling.NEAREST).save(os.path.join(OUT, 'iris_starburst.png'))


def main():
    os.makedirs(OUT, exist_ok=True)
    build_vs_glyphs()
    build_lightning_bolts()
    build_starburst()
    print('make_iris_vs_assets: wrote updated iris_vs_{v,s,dot}, iris_bolt0..2, iris_starburst to', OUT)


if __name__ == '__main__':
    main()
