#!/usr/bin/env python3
"""
Generate authentic Nintendo DS (Pokemon Black 2 / White 2 Champion Iris) 1:1
native pixel-art assets for `011_Bridge_FestivalIrisVS.rb` (v6 — audited 1:1).

All art is rendered natively at 1x Nintendo DS pixel resolution (256x192 screen
space) and upscaled with exact 2x NEAREST-NEIGHBOR so every pixel sits cleanly
on the 512x384 Essentials v21.1 grid.

v6 fixes all 10 forensic visual diffs caught side-by-side against real DS B2W2:
  - Upright (0-deg slant) tall condensed blocky `VS.` with THICK 2px PURE-BLACK
    OUTER OUTLINE surrounding a 1px PURE-WHITE INNER BEVEL (matching DS exact order!)
  - Soft, organic, billowing pure silvery-white vertical plasma column
    (`iris_bolt0..5.png`, 0% saturated neon cyan, ZERO chain-link X-lattice!)
  - Soft rounded cloudy pure-white glow orb (`iris_shockwave.png`, ZERO spiky
    12-ray starburst sticker!) + soft silvery-white cloud pulse (`iris_ring.png`)
  - Soft-glowing pure white 4-point diamond sparkle (`iris_flare.png`)
  - Hyper-dense dusty fine-grained Milky Way starfield (`iris_space_tile.png`,
    2,400+ clustered dust specks + subtle galactic veil)
"""
import math
import os
import random
import shutil
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'graphics', 'EBDX', 'VS')
MIRROR = os.path.join(ROOT, 'art', 'out', 'Graphics', 'EBDX', 'VS')
GAME_SYNC = '/home/antigravity/pf_engine_run/game/Graphics/EBDX/VS'

# Authentic B2W2 VS metallic sky-to-royal-blue vertical gradient
VS_GRAD = [
    (152, 232, 255),  # crisp icy sky top highlight
    (52, 168, 255),   # vivid electric sky blue
    (20, 96, 236),    # deep rich royal cobalt core
    (28, 132, 246),   # bright mid-lower blue
    (112, 214, 255),  # sky bottom sheen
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
    if os.path.isdir(os.path.dirname(GAME_SYNC)):
        os.makedirs(GAME_SYNC, exist_ok=True)
        p3 = os.path.join(GAME_SYNC, filename)
        if os.path.exists(p3):
            os.unlink(p3)
        shutil.copyfile(p1, p3)


def outline_vs_ds_real(mask_img, white_r=1.15, black_r=2.95):
    """Exact Real DS B2W2 VS outline order:
      - Interior: metallic sky->cobalt vertical gradient
      - Inner bevel (<= white_r): crisp 1px PURE WHITE (255,255,255)
      - Outer outline (<= black_r): THICK ~2px PURE BLACK (4,6,12)
    Punches razor-sharp off the silvery-white center plasma column!"""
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
                u = (y - y0) / span
                r, g, b = grad_color(u)
                # Subtle crisp horizontal highlight glint near top third
                if 0.12 <= u <= 0.24:
                    r = min(255, r + 38)
                    g = min(255, g + 34)
                    b = min(255, b + 16)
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
                px[x, y] = (4, 6, 14, 255)
                # Pre-reveal white silhouette gets a crisp 1px white edge (no black halo on black void)
                if min_d2 <= 1.8:
                    wpx[x, y] = (232, 240, 255, 255)
    return out, wh


def draw_thick_curve(draw, pts, radius):
    for a, b in zip(pts, pts[1:]):
        steps = max(int(math.hypot(b[0] - a[0], b[1] - a[1]) * 3), 1)
        for s in range(steps + 1):
            x = a[0] + (b[0] - a[0]) * s / steps
            y = a[1] + (b[1] - a[1]) * s / steps
            draw.ellipse([x - radius, y - radius, x + radius, y + radius], fill=255)


def build_vs_glyphs():
    """Upright (0-deg slant!), tall condensed blocky Real DS B2W2 'V', 'S', '.'
    Native 24x38 -> 2x = 48x76. Combined 'VS.' footprint ~48x37px native."""
    W, H = 24, 38

    # --- Upright condensed bold "V" (0-deg italic slant, tall narrow proportions)
    mv = Image.new('L', (W * 4, H * 4), 0)
    dv = ImageDraw.Draw(mv)
    pts_v = [
        (3.8 * 4, 4.0 * 4), (9.0 * 4, 4.0 * 4), (12.0 * 4, 23.8 * 4),
        (15.0 * 4, 4.0 * 4), (20.2 * 4, 4.0 * 4), (14.9 * 4, 33.4 * 4), (9.1 * 4, 33.4 * 4)
    ]
    dv.polygon(pts_v, fill=255)
    mv_nat = mv.resize((W, H), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 118 else 0)
    iv, iv_w = outline_vs_ds_real(mv_nat, white_r=1.15, black_r=2.85)
    save_2x(iv, 'iris_vs_v.png')
    save_2x(iv_w, 'iris_vs_v_white.png')

    # --- Upright condensed blocky "S" (0-deg slant, flat top/bottom bars, crisp upright silhouette)
    ms = Image.new('L', (W * 4, H * 4), 0)
    ds = ImageDraw.Draw(ms)
    pts_s = [
        (18.6 * 4, 9.2 * 4), (17.2 * 4, 6.2 * 4), (12.0 * 4, 5.8 * 4),
        (6.8 * 4, 6.8 * 4),  (5.8 * 4, 10.6 * 4), (6.4 * 4, 14.8 * 4),
        (9.4 * 4, 17.6 * 4), (14.6 * 4, 19.6 * 4), (18.2 * 4, 22.8 * 4),
        (18.4 * 4, 28.0 * 4), (16.2 * 4, 31.8 * 4), (11.6 * 4, 32.6 * 4),
        (6.8 * 4, 31.6 * 4), (5.4 * 4, 28.4 * 4)
    ]
    draw_thick_curve(ds, pts_s, radius=2.75 * 4)
    ms_nat = ms.resize((W, H), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 118 else 0)
    is_, is_w = outline_vs_ds_real(ms_nat, white_r=1.15, black_r=2.85)
    save_2x(is_, 'iris_vs_s.png')
    save_2x(is_w, 'iris_vs_s_white.png')

    # --- Crisp upright square-rounded "." (11x11 native -> 22x22)
    md = Image.new('L', (44, 44), 0)
    dd = ImageDraw.Draw(md)
    dd.rounded_rectangle([14, 14, 30, 30], radius=4, fill=255)
    md_nat = md.resize((11, 11), Image.Resampling.BILINEAR).point(lambda p: 255 if p >= 120 else 0)
    id_, _ = outline_vs_ds_real(md_nat, white_r=1.10, black_r=2.65)
    save_2x(id_, 'iris_vs_dot.png')


def build_silvery_plasma_bolts():
    """6 frames of an ORGANIC, SOFT-BLOOMED, SILVERY-WHITE VERTICAL PLASMA COLUMN
    (64x192 native -> 128x384). Matches real DS B2W2 Champion Iris:
      - 0.0% saturated neon cyan pixels! (hi_mean_RGB ~ (188, 198, 212))
      - Single continuous sinuous billowing silvery-white cosmic energy stream
        with silky wispy tendrils and subtle bright knots (NO chain-link fence X-loops!)."""
    W, H = 64, 192
    CX = W / 2.0

    for f in range(6):
        ph = f * (2.0 * math.pi / 6.0)
        img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        px = img.load()

        for y in range(H):
            ty = y / float(H)
            # Gentle organic sinuous centerline meandering subtly left/right
            center = (
                CX
                + 3.2 * math.sin(ty * 2.0 * math.pi * 1.5 + ph)
                + 1.8 * math.cos(ty * 2.0 * math.pi * 3.0 - ph * 1.4)
                + 1.1 * math.sin(ty * 2.0 * math.pi * 5.0 + ph * 0.7)
            )
            # Organic billowing column width (pinches & swells smoothly like DS cosmic seam)
            half_w = (
                8.2
                + 3.0 * math.sin(ty * 2.0 * math.pi * 2.0 + ph * 1.2)
                + 2.0 * math.cos(ty * 2.0 * math.pi * 4.5 - ph)
                + 1.3 * math.sin(ty * 2.0 * math.pi * 7.0 + ph * 2.0)
            )
            # Secondary silky wisp offset for ethereal plasma turbulence
            wisp_c = (
                CX
                - 4.5 * math.sin(ty * 2.0 * math.pi * 2.5 - ph * 1.1)
                + 2.4 * math.cos(ty * 2.0 * math.pi * 4.0 + ph * 1.6)
            )
            # Subtle hot core knots along the stream
            knot = 0.5 + 0.5 * math.sin(ty * 2.0 * math.pi * 3.0 - ph * 1.5)

            for x in range(W):
                dx = abs(x - center)
                dw = abs(x - wisp_c)

                # Primary smooth Gaussian-like plasma profile + organic ripple
                ripple = 0.90 + 0.10 * math.sin((y * 0.23 + x * 0.18) + ph * 1.3)
                u1 = dx / max(1.0, half_w * ripple)
                e1 = math.exp(-(u1 * u1) * 1.65)

                # Soft secondary wispy veil (keeps it billowing & cloud-like, never geometric!)
                u2 = dw / max(1.0, (half_w * 1.25))
                e2 = 0.42 * math.exp(-(u2 * u2) * 1.5) * (0.65 + 0.35 * math.sin(ty * 19.0 + ph))

                # Fine crisp inner filament spine inside the pure-white core
                u_core = dx / max(1.0, 2.8 + 1.4 * knot)
                e_core = 0.55 * math.exp(-(u_core * u_core) * 1.8)

                val = min(1.0, e1 * 0.92 + e2 + e_core)
                if val < 0.055:
                    continue

                # Silvery-white to cool pearl-slate palette (ZERO saturated cyan!)
                if val >= 0.72:
                    t = min(1.0, (val - 0.72) / 0.28)
                    r = int(round(232 + 23 * t))
                    g = int(round(238 + 17 * t))
                    b = int(round(248 + 7 * t))
                    a = int(round(230 + 25 * t))
                elif val >= 0.35:
                    t = (val - 0.35) / 0.37
                    r = int(round(174 + 58 * t))
                    g = int(round(186 + 52 * t))
                    b = int(round(212 + 36 * t))
                    a = int(round(125 + 105 * t))
                else:
                    t = (val - 0.055) / 0.295
                    r = int(round(128 + 46 * t))
                    g = int(round(142 + 44 * t))
                    b = int(round(176 + 36 * t))
                    a = int(round(16 + 109 * t))

                px[x, y] = (r, g, b, max(0, min(255, a)))

        # Subtle tiny drifting silvery-white stardust sparks right along the column edges
        rng = random.Random(8200 + f * 61)
        for _ in range(14):
            sx = int(round(CX + rng.uniform(-16, 16)))
            sy = rng.randint(4, H - 5)
            if 0 <= sx < W:
                r0, g0, b0, a0 = px[sx, sy]
                if a0 < 160:
                    px[sx, sy] = (242, 246, 255, 220)

        save_2x(img, f'iris_bolt{f}.png')


def build_cloudy_white_shockwave():
    """Soft, rounded, billowing CLOUDY PURE-WHITE GLOW ORB tightly behind VS.
    (96x96 native -> 192x192). Replaces the spiky 12-ray starburst sticker!
    Leaves both trainers' faces and the crisp black starfield 100% clean."""
    S = 96
    C = S / 2.0
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    px = img.load()

    for y in range(S):
        for x in range(S):
            dx = (x - C) * 0.92
            dy = (y - C) * 1.04
            r = math.hypot(dx, dy)
            ang = math.atan2(dy, dx)
            # Gentle soft cloud billows (NEVER sharp spiky laser rays!)
            cloud = (
                0.86
                + 0.07 * math.sin(ang * 5.0 + 0.6)
                + 0.05 * math.cos(ang * 8.0 - 0.4)
                + 0.03 * math.sin(ang * 11.0 + 1.2)
            )
            u = r / max(1.0, 42.0 * cloud)
            if u >= 1.0:
                continue
            val = (1.0 - u) ** 1.45
            # Smooth pearly-white cloud gradient (0% harsh neon cyan)
            if val > 0.55:
                t = (val - 0.55) / 0.45
                r_c = int(round(240 + 15 * t))
                g_c = int(round(244 + 11 * t))
                b_c = int(round(252 + 3 * t))
                a_c = int(round(220 + 35 * t))
            else:
                t = val / 0.55
                r_c = int(round(176 + 64 * t))
                g_c = int(round(188 + 56 * t))
                b_c = int(round(216 + 36 * t))
                a_c = int(round(220 * (t ** 1.15)))
            px[x, y] = (r_c, g_c, b_c, max(0, min(255, a_c)))

    save_2x(img, 'iris_shockwave.png')


def build_pixel_ring():
    """Compact soft silvery-white cloud pulse hugging tightly behind VS.
    (84x84 native -> 168x168, 0% cyan)."""
    S = 84
    C = S / 2.0
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    px = img.load()
    for y in range(S):
        for x in range(S):
            dx, dy = (x - C) * 0.88, (y - C) * 1.06
            r = math.hypot(dx, dy)
            ang = math.atan2(dy, dx)
            mod = 0.88 + 0.07 * math.sin(ang * 6.0 + 0.2) + 0.05 * math.cos(ang * 9.0 - 0.8)
            u = r / max(1.0, 34.0 * mod)
            if u >= 1.0:
                continue
            val = (1.0 - u) ** 1.5
            r_c = int(round(186 + 69 * val))
            g_c = int(round(196 + 59 * val))
            b_c = int(round(220 + 35 * val))
            a_c = int(round(240 * (val ** 1.1)))
            px[x, y] = (r_c, g_c, b_c, max(0, min(255, a_c)))
    save_2x(img, 'iris_ring.png')


def build_diamond_sparkle():
    """Soft-glowing PURE SILVERY-WHITE 4-point diamond sparkle (36x36 native -> 72x72).
    Matches the 6-8 drifting starfield diamond sparkles in Real DS t=3.60s!"""
    S = 36
    C = S / 2.0
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    px = img.load()
    for y in range(S):
        for x in range(S):
            dx, dy = abs(x - C), abs(y - C)
            r = math.hypot(dx, dy)
            # Soft diamond halo + crisp pure-white 4-point rays (ZERO cyan outline!)
            core = max(0.0, 1.0 - r / 6.5) ** 1.7
            diamond = max(0.0, 1.0 - (dx + dy) / 11.0) ** 1.9 * 0.65
            ray_h = max(0.0, 1.0 - dx / 16.5) ** 1.6 * max(0.0, 1.0 - dy / 2.6)
            ray_v = max(0.0, 1.0 - dy / 16.5) ** 1.6 * max(0.0, 1.0 - dx / 2.6)
            val = min(1.0, core + diamond + ray_h * 0.85 + ray_v * 0.85)
            if val < 0.05:
                continue
            r_c = int(round(196 + 59 * val))
            g_c = int(round(204 + 51 * val))
            b_c = int(round(224 + 31 * val))
            a_c = int(round(255 * (val ** 0.95)))
            px[x, y] = (r_c, g_c, b_c, max(0, min(255, a_c)))
    save_2x(img, 'iris_flare.png')


def build_space_tile():
    """Hyper-dense, dusty fine-grained DS Milky Way star cluster (256x192 native -> 512x384).
    Seamlessly periodic in W & H; rich dusty grey-lavender galactic clusters instead of
    sparse white Asteroids polka dots on flat black!"""
    W, H = 256, 192
    img = Image.new('RGBA', (W, H), (2, 2, 6, 255))
    px = img.load()

    # Soft seamless dusty Milky Way galactic veil (diagonal clusters with warm grey-violet dust)
    for y in range(H):
        ty = y / float(H)
        for x in range(W):
            tx = x / float(W)
            w1 = math.sin((tx + ty) * 2.0 * math.pi)
            w2 = math.cos((tx * 2.0 - ty) * 2.0 * math.pi + 0.7)
            w3 = math.sin((tx * 3.0 + ty * 2.0) * 2.0 * math.pi - 0.6)
            w4 = math.cos((tx * 5.0 + ty * 3.0) * 2.0 * math.pi + 1.1)
            neb = max(0.0, 0.34 + 0.30 * w1 + 0.18 * w2 + 0.12 * w3 + 0.08 * w4)
            if neb > 0.38:
                t = min(1.0, (neb - 0.38) / 0.62)
                # Subtle warm smoky violet-indigo galactic haze (matches DS TR~(42,41,47) / BL~(6,5,12))
                r = int(round(2 + 28 * (t ** 1.35)))
                g = int(round(2 + 25 * (t ** 1.40)))
                b = int(round(6 + 38 * (t ** 1.25)))
                px[x, y] = (r, g, b, 255)

    rng = random.Random(202606)

    # 1. Hyper-dense fine dusty star-powder (2,200+ faint specks concentrated along the galactic ribbon!)
    dust_cols = [
        (78, 76, 98),
        (96, 94, 118),
        (118, 114, 138),
        (140, 138, 158),
        (110, 122, 152),
        (158, 150, 166),
    ]
    for _ in range(2200):
        # 75% concentrated into diagonal Milky Way dust lanes, 25% field dust
        if rng.random() < 0.75:
            u = rng.random()
            band_spread = rng.gauss(0.0, 0.14)
            x = int((u * W) % W)
            y = int(((1.0 - u + band_spread) * H) % H)
        else:
            x = rng.randrange(W)
            y = rng.randrange(H)
        c = rng.choice(dust_cols)
        r0, g0, b0, _ = px[x, y]
        px[x, y] = (max(r0, c[0]), max(g0, c[1]), max(b0, c[2]), 255)

    # 2. Medium dusty star knots (340 brighter silver-white / warm-lavender / soft-blue stars)
    mid_cols = [
        (188, 188, 206),
        (214, 210, 224),
        (180, 198, 228),
        (232, 224, 216),
    ]
    for _ in range(340):
        x = rng.randrange(W)
        y = rng.randrange(H)
        c = rng.choice(mid_cols)
        px[x, y] = (c[0], c[1], c[2], 255)
        if rng.random() < 0.30:
            # Tiny 1px soft halo neighbor for dusty cluster texture
            nx = (x + rng.choice([-1, 1])) % W
            r0, g0, b0, _ = px[nx, y]
            px[nx, y] = (max(r0, c[0] // 2), max(g0, c[1] // 2), max(b0, c[2] // 2), 255)

    # 3. ~42 crisp pinpoint highlight stars (small & restrained, NOT huge Asteroids polka dots!)
    for _ in range(42):
        x = rng.randrange(W)
        y = rng.randrange(H)
        px[x, y] = (248, 250, 255, 255)
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = (x + dx) % W, (y + dy) % H
            r0, g0, b0, _ = px[nx, ny]
            px[nx, ny] = (max(r0, 132), max(g0, 138), max(b0, 162), 255)

    save_2x(img, 'iris_space_tile.png')


def main():
    build_vs_glyphs()
    build_silvery_plasma_bolts()
    build_cloudy_white_shockwave()
    build_pixel_ring()
    build_diamond_sparkle()
    build_space_tile()
    print('v6 native 1x->2x B2W2 Champion Iris VS assets built & synced:', OUT)


if __name__ == '__main__':
    main()
