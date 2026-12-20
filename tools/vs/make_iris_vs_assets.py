#!/usr/bin/env python3
"""Builds exact 1:1 Pokemon Black 2 / White 2 Champion Iris VS UI & VFX assets
natively at Nintendo DS 1x pixel resolution (256x192 space), then scales crisp
nearest-neighbor 2x (exact2x -> 512x384) so EVERY layer shares the exact DS pixel grid!

Assets generated into graphics/EBDX/VS/ (and mirrored to art/out/Graphics/EBDX/VS/):
  - iris_vs_v.png / iris_vs_s.png (64x80, native 32x40): chunky glossy metallic
      B2W2 sky-blue->cobalt pixel letters with crisp dark inner bevel + solid
      opaque white outer pixel rim (matching DS s113_#6 & 58_#2).
  - iris_vs_v_white.png / iris_vs_s_white.png (64x80, native 32x40): pure solid
      white silhouettes for the initial giant plunge.
  - iris_vs_dot.png (24x24, native 12x12): crisp glossy period with solid white rim.
  - iris_bolt0..5.png (128x384, native 64x192): 6 frames of SHARP, JAGGED, ANGULAR
      crackling DS pixel-art electric bolts with hollow diamond loops & tight cyan
      pixel halo (NO blurry vertical glow rectangle!).
  - iris_shockwave.png (320x320, native 160x160): ragged, billowing spiky pixel-art
      white-cyan plasma burst (leaves both trainers' faces cleanly visible!).
  - iris_ring.png (192x192, native 96x96): crisp pixel-art expanding cyan-white
      energy ring burst behind VS. during mid-hold pulse (s113_#5).
  - iris_flare.png (96x96, native 48x48): crisp pixel-art 4-ray optical star-flare
      for reveal sparkles & mid-hold front center VS. spark (s113_#7).
  - iris_space_tile.png (512x384, native 256x192 seamlessly tileable): dense DS
      pixel-art Milky Way nebula & starfield for continuous diagonal streaming!

Usage:
    python3 -I tools/vs/make_iris_vs_assets.py
"""
import math
import os
import random
import shutil
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'graphics', 'EBDX', 'VS')
MIRROR = os.path.join(ROOT, 'art', 'out', 'Graphics', 'EBDX', 'VS')

# Glossy B2W2 VS metallic blue-cyan palette (top shine -> deep cobalt -> bright bottom)
VS_GRAD = [
    (118, 224, 255),  # bright glossy top highlight
    (28, 150, 255),   # vivid electric blue
    (12, 82, 245),    # deep rich royal cobalt core
    (10, 128, 252),   # bright mid-lower blue
    (96, 214, 252),   # sky-cyan bottom gleam
]


def grad_color(t):
    t = max(0.0, min(1.0, t))
    f = t * (len(VS_GRAD) - 1)
    i = min(len(VS_GRAD) - 2, int(f))
    u = f - i
    a, b = VS_GRAD[i], VS_GRAD[i + 1]
    return tuple(int(round(a[k] + (b[k] - a[k]) * u)) for k in range(3))


def save_2x(img_1x, filename):
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(MIRROR, exist_ok=True)
    w, h = img_1x.size
    img_2x = img_1x.resize((w * 2, h * 2), Image.Resampling.NEAREST)
    p1 = os.path.join(OUT, filename)
    p2 = os.path.join(MIRROR, filename)
    img_2x.save(p1)
    if os.path.exists(p2):
        os.unlink(p2)
    shutil.copyfile(p1, p2)


def outline_vs_ds(mask_img, dark_r=1.15, white_r=2.35):
    """Chunky glossy B2W2 glyph: metallic blue fill + crisp dark navy inner contour + solid opaque white outer pixel rim."""
    w, h = mask_img.size
    m = mask_img.load()
    filled = [(x, y) for y in range(h) for x in range(w) if m[x, y] > 128]
    if not filled:
        empty = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        return empty, empty.copy()
    y0 = min(y for _, y in filled)
    y1 = max(y for _, y in filled)
    span = max(1, y1 - y0)

    dr2 = dark_r * dark_r
    wr2 = white_r * white_r
    max_step = int(math.ceil(white_r))

    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    wh = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = out.load()
    wpx = wh.load()
    for y in range(h):
        for x in range(w):
            if m[x, y] > 128:
                u = (y - y0) / span
                r, g, b = grad_color(u)
                # Diagonal specular glint band across upper-left interior
                if 0.14 <= u <= 0.28 and (x + y) % 2 == 0:
                    r = min(255, r + 55)
                    g = min(255, g + 45)
                    b = min(255, b + 20)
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
            if min_d2 <= dr2:
                px[x, y] = (8, 18, 56, 255)
                wpx[x, y] = (255, 255, 255, 255)
            elif min_d2 <= wr2:
                px[x, y] = (255, 255, 255, 255)
                wpx[x, y] = (255, 255, 255, 255)
    return out, wh


def draw_thick_curve(draw, pts, radius):
    for a, b in zip(pts, pts[1:]):
        steps = max(int(math.hypot(b[0] - a[0], b[1] - a[1]) * 3), 1)
        for s in range(steps + 1):
            x = a[0] + (b[0] - a[0]) * s / steps
            y = a[1] + (b[1] - a[1]) * s / steps
            draw.ellipse([x - radius, y - radius, x + radius, y + radius], fill=255)


def build_vs_glyphs():
    # Chunkier, punchier native 32x40 -> 2x = 64x80
    W, H = 32, 40

    # --- "V" (bold dynamic slightly italicized B2W2 V)
    mv = Image.new('L', (W * 4, H * 4), 0)
    dv = ImageDraw.Draw(mv)
    pts_v = [
        (4.2 * 4, 4.5 * 4), (11.6 * 4, 4.5 * 4), (15.6 * 4, 25.0 * 4),
        (19.8 * 4, 4.5 * 4), (27.4 * 4, 4.5 * 4), (19.6 * 4, 34.8 * 4), (11.8 * 4, 34.8 * 4)
    ]
    dv.polygon(pts_v, fill=255)
    mv_nat = mv.resize((W, H), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 118 else 0)
    iv, iv_w = outline_vs_ds(mv_nat, dark_r=1.15, white_r=2.30)
    save_2x(iv, 'iris_vs_v.png')
    save_2x(iv_w, 'iris_vs_v_white.png')

    # --- "S" (chunky sweeping B2W2 S)
    ms = Image.new('L', (W * 4, H * 4), 0)
    ds = ImageDraw.Draw(ms)
    pts_s = [
        (25.2 * 4, 9.6 * 4), (21.2 * 4, 6.4 * 4), (14.4 * 4, 6.2 * 4),
        (8.6 * 4, 9.4 * 4),  (7.8 * 4, 14.4 * 4), (11.4 * 4, 18.2 * 4),
        (17.8 * 4, 20.0 * 4),(23.6 * 4, 22.8 * 4),(24.8 * 4, 27.8 * 4),
        (21.2 * 4, 32.8 * 4),(14.2 * 4, 33.8 * 4),(7.4 * 4, 31.2 * 4),
        (5.6 * 4, 28.2 * 4)
    ]
    draw_thick_curve(ds, pts_s, radius=3.55 * 4)
    ms_nat = ms.resize((W, H), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 118 else 0)
    is_, is_w = outline_vs_ds(ms_nat, dark_r=1.15, white_r=2.30)
    save_2x(is_, 'iris_vs_s.png')
    save_2x(is_w, 'iris_vs_s_white.png')

    # --- "." (crisp glossy period 12x12 -> 24x24)
    md = Image.new('L', (48, 48), 0)
    dd = ImageDraw.Draw(md)
    dd.ellipse([13, 13, 35, 35], fill=255)
    md_nat = md.resize((12, 12), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 120 else 0)
    id_, _ = outline_vs_ds(md_nat, dark_r=1.05, white_r=2.15)
    save_2x(id_, 'iris_vs_dot.png')


def _plot_jagged_seg(grid, w, h, x0, y0, x1, y1, val):
    """Crisp Bresenham-style pixel line onto integer energy grid (1=outer blue, 2=cyan, 3=white core)."""
    steps = max(int(max(abs(x1 - x0), abs(y1 - y0)) * 2), 1)
    for i in range(steps + 1):
        u = i / steps
        x = int(round(x0 + (x1 - x0) * u))
        y = int(round(y0 + (y1 - y0) * u))
        if 0 <= x < w and 0 <= y < h:
            if val > grid[y][x]:
                grid[y][x] = val


def build_jagged_pixel_bolts():
    """6 frames of SHARP, JAGGED, ANGULAR crackling DS pixel-art lightning (64x192 native -> 128x384).
    Features crisp elbows, hollow diamond split-loops with dark space pockets inside,
    and tight quantized cyan-cobalt pixel halo (ZERO blurry wide gradient bar!)."""
    W, H = 64, 192
    CX = W // 2

    for f in range(6):
        rng = random.Random(7100 + f * 97)
        core = [[0] * W for _ in range(H)]

        # 2 intertwined angular jagged main bolts that split into hollow diamond loops and rejoin!
        for strand in range(2):
            pts = [(CX + rng.randint(-3, 3), 0)]
            y = 0
            while y < H - 1:
                step_y = rng.randint(7, 15)
                y = min(H - 1, y + step_y)
                # Sharp zig-zag elbow amplitude wider near top/bottom and around mid forks
                spread = 11 if strand == 0 else 14
                # Bias opposite sides occasionally so hollow dark-space diamond pockets form!
                side = (-1 if (y // 16 + strand + f) % 2 == 0 else 1)
                x = CX + side * rng.randint(2, spread) + rng.randint(-3, 3)
                x = max(5, min(W - 6, x))
                pts.append((x, y))

            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                _plot_jagged_seg(core, W, H, x0, y0, x1, y1, 3)
                # Subtle 2px thickness on primary strand core
                if strand == 0:
                    _plot_jagged_seg(core, W, H, x0 + 1, y0, x1 + 1, y1, 3)

            # Sharp secondary jagged forks & crackling spurs jumping off elbows
            for (px, py) in pts[1:-1]:
                if rng.random() < 0.58:
                    dir_x = -1 if px < CX else 1
                    fx1 = max(3, min(W - 4, px + dir_x * rng.randint(4, 11)))
                    fy1 = max(2, min(H - 3, py + rng.randint(-7, 9)))
                    _plot_jagged_seg(core, W, H, px, py, fx1, fy1, 2)
                    if rng.random() < 0.55:
                        fx2 = max(2, min(W - 3, fx1 + dir_x * rng.randint(2, 7)))
                        fy2 = max(2, min(H - 3, fy1 + rng.randint(-6, 8)))
                        _plot_jagged_seg(core, W, H, fx1, fy1, fx2, fy2, 1)

        # Build crisp quantized DS pixel halo around the jagged core (distance <= 3.6px native ONLY!)
        img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        px = img.load()
        # Precompute occupied coordinates for tight pixel-distance lookup
        lit_pts = [(x, y, core[y][x]) for y in range(H) for x in range(W) if core[y][x] > 0]
        # Build quick spatial lookup via 2D dilation
        dist_tier = [[0] * W for _ in range(H)]
        # Tier 4 = pure white core, 3 = hot ice-cyan (1px), 2 = electric cyan-blue (2px), 1 = deep cobalt edge (3px)
        for x, y, v in lit_pts:
            if v == 3:
                dist_tier[y][x] = 4
            elif v == 2:
                dist_tier[y][x] = max(dist_tier[y][x], 3)
            else:
                dist_tier[y][x] = max(dist_tier[y][x], 2)

        def dilate(src, target_in, target_out, offsets):
            dst = [row[:] for row in src]
            for y in range(H):
                for x in range(W):
                    if src[y][x] >= target_in:
                        for dx, dy in offsets:
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < W and 0 <= ny < H and dst[ny][nx] < target_out:
                                dst[ny][nx] = target_out
            return dst

        cross4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        box8 = cross4 + [(-1, -1), (1, -1), (-1, 1), (1, 1)]
        dist_tier = dilate(dist_tier, 4, 3, cross4)
        dist_tier = dilate(dist_tier, 3, 2, box8)
        dist_tier = dilate(dist_tier, 2, 1, cross4)

        PAL = {
            4: (255, 255, 255, 255),
            3: (158, 244, 255, 245),
            2: (46, 178, 255, 195),
            1: (18, 86, 224, 110),
        }
        for y in range(H):
            for x in range(W):
                t = dist_tier[y][x]
                if t > 0:
                    px[x, y] = PAL[t]

        # Crisp scattered pixel sparks right beside the bolt (1x1 & 2x2 DS sparks)
        for _ in range(18):
            sx = CX + rng.randint(-19, 19)
            sy = rng.randint(4, H - 5)
            if 0 <= sx < W and dist_tier[sy][sx] == 0:
                px[sx, sy] = (230, 252, 255, 235) if rng.random() < 0.6 else (96, 220, 255, 190)

        save_2x(img, f'iris_bolt{f}.png')


def build_ragged_pixel_shockwave():
    """Ragged, billowing, spiky DS pixel-art plasma burst (160x160 native -> 320x320).
    Leaves outer corners & trainers' faces cleanly visible around jagged energy spikes!"""
    S = 160
    C = S / 2.0
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    px = img.load()
    rng = random.Random(31415)
    # 18 irregular spike lobes so the blast feels explosive & ragged, NEVER a circular radial ball!
    lobes = [(i * (2 * math.pi / 18) + rng.uniform(-0.1, 0.1), rng.uniform(0.68, 1.0)) for i in range(18)]

    for y in range(S):
        for x in range(S):
            dx = x - C
            dy = y - C
            r = math.hypot(dx, dy)
            ang = math.atan2(dy, dx)
            # Multi-frequency jagged plasma boundary radius
            mod = (
                0.70
                + 0.14 * math.sin(ang * 7.0 + 0.4)
                + 0.11 * math.cos(ang * 11.0 - 0.9)
                + 0.08 * math.sin(ang * 17.0 + 1.5)
                + 0.05 * math.cos(ang * 23.0)
            )
            # Add sharp spike tips
            for la, amp in lobes:
                da = abs((ang - la + math.pi) % (2 * math.pi) - math.pi)
                if da < 0.18:
                    mod += (1.0 - da / 0.18) ** 2 * 0.22 * amp

            max_r = (S * 0.48) * mod
            u = r / max(1.0, max_r)
            # Ordered 2x2 Bayer dither threshold for authentic DS pixel-art stepped banding!
            bayer = ((x & 1) * 2 + (y & 1) * 3) % 4
            dith = (bayer - 1.5) * 0.04
            ud = u + dith

            if ud < 0.50:
                px[x, y] = (255, 255, 255, 255)
            elif ud < 0.72:
                px[x, y] = (216, 250, 255, 245)
            elif ud < 0.89:
                px[x, y] = (88, 218, 255, 215)
            elif ud < 1.00:
                px[x, y] = (32, 138, 252, 145)
            elif ud < 1.06:
                px[x, y] = (20, 82, 232, 75)

    save_2x(img, 'iris_shockwave.png')


def build_pixel_ring():
    """Compact, SOLID-FILLED glowing white-cyan DS plasma cloud pulse hugging tightly behind VS.
    (matching real DS s113_#5 — NOT a hollow hula-hoop ring!) (96x96 native -> 192x192)."""
    S = 96
    C = S / 2.0
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    px = img.load()
    for y in range(S):
        for x in range(S):
            dx, dy = x - C, y - C
            # Slightly wider horizontally to hug behind "VS."
            r = math.hypot(dx * 0.86, dy * 1.05)
            ang = math.atan2(dy, dx)
            mod = 0.84 + 0.10 * math.sin(ang * 8.0 + 0.3) + 0.07 * math.cos(ang * 13.0 - 0.7)
            u = r / max(1.0, 36.0 * mod)
            bayer = ((x & 1) * 2 + (y & 1) * 3) % 4
            ud = u + (bayer - 1.5) * 0.045
            if ud < 0.46:
                px[x, y] = (255, 255, 255, 255)
            elif ud < 0.68:
                px[x, y] = (196, 246, 255, 235)
            elif ud < 0.86:
                px[x, y] = (76, 206, 255, 185)
            elif ud < 1.00:
                px[x, y] = (26, 118, 248, 105)
    save_2x(img, 'iris_ring.png')


def build_pixel_flare():
    """Crisp DS pixel-art 4-ray optical star-flare (48x48 native -> 96x96)."""
    S = 48
    C = S / 2.0
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    px = img.load()
    for y in range(S):
        for x in range(S):
            dx, dy = abs(x - C), abs(y - C)
            r = math.hypot(dx, dy)
            # Core orb + crisp horizontal/vertical star rays + subtle diagonal rays
            core = max(0.0, 1.0 - r / 9.5) ** 1.6
            ray_h = max(0.0, 1.0 - dx / 22.0) * max(0.0, 1.0 - dy / 2.4)
            ray_v = max(0.0, 1.0 - dy / 22.0) * max(0.0, 1.0 - dx / 2.4)
            d1 = abs(dx - dy)
            ray_d = max(0.0, 1.0 - r / 13.0) * max(0.0, 1.0 - d1 / 1.8) * 0.55
            val = min(1.0, core + ray_h * 0.92 + ray_v * 0.92 + ray_d)
            if val > 0.72:
                px[x, y] = (255, 255, 255, 255)
            elif val > 0.44:
                px[x, y] = (184, 244, 255, 230)
            elif val > 0.22:
                px[x, y] = (72, 184, 255, 165)
            elif val > 0.10:
                px[x, y] = (28, 102, 232, 95)
    save_2x(img, 'iris_flare.png')


def build_space_tile():
    """Seamlessly tileable DS pixel-art Milky Way starfield (256x192 native -> 512x384).
    Scrolls diagonally down-left behind trainers and translucent cyan banners!"""
    W, H = 256, 192
    img = Image.new('RGBA', (W, H), (2, 2, 8, 255))
    px = img.load()

    # Subtle dithered diagonal Milky Way galactic nebula band (seamlessly periodic in W & H!)
    for y in range(H):
        ty = y / H
        for x in range(W):
            tx = x / W
            # Diagonal periodic wave (period matches W, H cleanly!)
            w1 = math.sin((tx + ty) * 2.0 * math.pi)
            w2 = math.cos((tx * 2.0 - ty) * 2.0 * math.pi + 0.8)
            w3 = math.sin((tx * 3.0 + ty * 2.0) * 2.0 * math.pi - 0.5)
            neb = max(0.0, 0.35 + 0.32 * w1 + 0.20 * w2 + 0.13 * w3)
            bayer = ((x & 1) * 2 + (y & 1) * 3) % 4
            n = neb + (bayer - 1.5) * 0.08
            if n > 0.78:
                px[x, y] = (14, 18, 52, 255)
            elif n > 0.62:
                px[x, y] = (8, 10, 32, 255)
            elif n > 0.48:
                px[x, y] = (4, 5, 18, 255)

    rng = random.Random(202605)
    # 520 crisp DS pixel stars across deep space + clustered galactic dust!
    star_cols = [
        (255, 255, 255, 255),
        (206, 234, 255, 255),
        (140, 196, 255, 255),
        (255, 224, 182, 255),
        (194, 168, 255, 255),
        (96, 134, 210, 255),
    ]
    for i in range(520):
        sx = rng.randrange(W)
        sy = rng.randrange(H)
        col = star_cols[i % len(star_cols)]
        px[sx, sy] = col
        # Brighter 2px & tiny DS pixel cross-stars (~9% of stars)
        if i % 11 == 0:
            px[(sx + 1) % W, sy] = (140, 198, 255, 255)
            px[(sx - 1) % W, sy] = (140, 198, 255, 255)
            px[sx, (sy + 1) % H] = (140, 198, 255, 255)
            px[sx, (sy - 1) % H] = (140, 198, 255, 255)
            px[sx, sy] = (255, 255, 255, 255)
        elif i % 19 == 0:
            px[(sx + 1) % W, sy] = col

    save_2x(img, 'iris_space_tile.png')


def main():
    build_vs_glyphs()
    build_jagged_pixel_bolts()
    build_ragged_pixel_shockwave()
    build_pixel_ring()
    build_pixel_flare()
    build_space_tile()
    print("Generated and dual-mirrored ALL native DS 1x->exact2x iris_* VFX assets!")


if __name__ == '__main__':
    main()
