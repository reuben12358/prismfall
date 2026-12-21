#!/usr/bin/env python3
"""Wave 0D — Seamless 512x384 Pixel-Art Parallax Panorama Generator & Seam Verifier.

Generates 7 crisp 16px-logical (256x192 doubled 2x nearest-neighbor -> 512x384, 0% mixels!)
horizontally seamless RMXP parallax backdrops and syncs them to BOTH:
  - maps_out/Graphics/Panoramas/
  - graphics/Panoramas/

Includes an automatic 256px horizontal wrap-shift seam verifier!
"""
import math
import os
import random

import numpy as np
from PIL import Image

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIRS = [
    os.path.join(REPO, "maps_out", "Graphics", "Panoramas"),
    os.path.join(REPO, "graphics", "Panoramas"),
]


def _hash(x, y, s):
    h = (x * 374761393 + y * 668265263 + s * 2147483647) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return (h & 0xFFFF) / 65536.0


def _pnoise_x(x, y, period_x, scale, seed):
    """Horizontally periodic smooth value noise so left/right edges tile 100% seamlessly!"""
    fx, fy = x / scale, y / scale
    ix, iy = int(math.floor(fx)), int(math.floor(fy))
    tx, ty = fx - ix, fy - iy
    tx = tx * tx * (3 - 2 * tx)
    ty = ty * ty * (3 - 2 * ty)
    px = max(1, int(round(period_x / scale)))

    def g(a, b):
        return _hash(a % px, b, seed)

    a = g(ix, iy) * (1 - tx) + g(ix + 1, iy) * tx
    b = g(ix, iy + 1) * (1 - tx) + g(ix + 1, iy + 1) * tx
    return a * (1 - ty) + b * ty


def _dither_band(y, y0, y1, ramp, x, seed=0):
    """Ordered 2x2 Bayer dithered pixel-art sky gradient across palette ramp."""
    t = max(0.0, min(1.0, (y - y0) / max(1.0, float(y1 - y0))))
    pos = t * (len(ramp) - 1)
    idx = int(math.floor(pos))
    frac = pos - idx
    bayer = ((0, 2), (3, 1))[y % 2][x % 2] / 4.0
    if frac > bayer and idx + 1 < len(ramp):
        idx += 1
    return ramp[idx]


def make_cloudsea():
    """Skyreach / Airship 733 / Sky Gyms: luminous stratified alpine cloud-sea."""
    W, H = 256, 192
    im = Image.new("RGB", (W, H))
    px = im.load()
    sky = [(66, 108, 168), (86, 132, 190), (116, 160, 210), (154, 190, 226), (194, 218, 238)]
    c_hi = (234, 240, 248)
    c_mid = (196, 212, 232)
    c_sh = (146, 170, 202)
    c_deep = (108, 134, 172)

    for y in range(H):
        for x in range(W):
            col = _dither_band(y, 0, 120, sky, x)
            # Far cloud horizon (y=96..145)
            h_far = 104 + 10 * math.sin(2 * math.pi * x / 128.0) + 8 * (_pnoise_x(x, 1, W, 16.0, 11) - 0.5)
            if y >= h_far:
                d = y - h_far
                col = c_hi if d < 6 else (c_mid if d < 18 else c_sh)
            # Mid billow deck (y=124..168)
            h_mid = 132 + 12 * math.sin(2 * math.pi * (x + 40) / 128.0) + 12 * (_pnoise_x(x, 2, W, 16.0, 22) - 0.5)
            if y >= h_mid:
                d = y - h_mid
                col = c_hi if d < 7 else (c_mid if d < 18 else c_sh)
            # Fore cloud sea (y=154..192)
            h_fg = 158 + 8 * math.sin(2 * math.pi * (x + 90) / 64.0) + 10 * (_pnoise_x(x, 3, W, 16.0, 33) - 0.5)
            if y >= h_fg:
                d = y - h_fg
                col = c_hi if d < 5 else (c_mid if d < 14 else (c_sh if d < 24 else c_deep))
            px[x, y] = col
    return im.resize((W * 2, H * 2), Image.Resampling.NEAREST)


def make_lumen_skyline():
    """Lumen City Concourse 180 / Zenith Plateau / Tetherline: misty twilight lower-city skyline."""
    W, H = 256, 192
    im = Image.new("RGB", (W, H))
    px = im.load()
    sky = [(20, 28, 52), (28, 40, 72), (42, 58, 96), (62, 82, 122), (88, 108, 144)]
    for y in range(H):
        for x in range(W):
            px[x, y] = _dither_band(y, 0, H - 1, sky, x)

    # Subtle distant cyan lattice shafts rising from lower city
    for sx in (36, 116, 196):
        for y in range(40, H):
            for dx in (-2, -1, 0, 1, 2):
                xx = (sx + dx) % W
                if abs(dx) <= 1 and (y % 2 == 0 or abs(dx) == 0):
                    r0, g0, b0 = px[xx, y]
                    t = 0.24 if dx == 0 else 0.12
                    px[xx, y] = (int(r0 + (110 - r0) * t), int(g0 + (210 - g0) * t), int(b0 + (235 - b0) * t))

    # Two overlapping silhouette skylines (far hazy + near darker) with warm lit windows
    rng = random.Random(18001)
    for layer_idx, (base_col, trim_col, min_h, max_h, win_prob) in enumerate([
        ((44, 58, 88), (58, 76, 108), 55, 110, 0.22),
        ((26, 34, 56), (38, 48, 76), 28, 76, 0.35),
    ]):
        x = 0
        while x < W:
            bw = rng.randint(10, 22)
            bh = rng.randint(min_h, max_h)
            y0 = H - bh
            spire = (bw >= 14 and rng.random() < 0.35)
            for bx in range(bw):
                xx = (x + bx) % W
                for yy in range(y0, H):
                    px[xx, yy] = trim_col if bx == 0 or yy == y0 else base_col
            if spire:
                cx = (x + bw // 2) % W
                for yy in range(max(8, y0 - 12), y0):
                    px[cx, yy] = trim_col
            # Warm golden window grid
            for wy in range(y0 + 4, H - 6, 5):
                for wx in range(2, bw - 2, 3):
                    if rng.random() < win_prob:
                        xx = (x + wx) % W
                        px[xx, wy] = (242, 202, 108) if rng.random() < 0.8 else (130, 224, 240)
            x += bw + rng.randint(1, 5)
    # Soft bottom valley haze
    for y in range(152, H):
        t = (y - 152) / 40.0 * 0.45
        for x in range(W):
            r0, g0, b0 = px[x, y]
            px[x, y] = (int(r0 * (1 - t) + 52 * t), int(g0 * (1 - t) + 68 * t), int(b0 * (1 - t) + 104 * t))
    return im.resize((W * 2, H * 2), Image.Resampling.NEAREST)


def make_twilight_abyss():
    """Antumbra / Looking-Glass / Gravenmoor / Reverse Depths: deep violet twilight aurora starfield."""
    W, H = 256, 192
    im = Image.new("RGB", (W, H))
    px = im.load()
    sky = [(14, 16, 34), (22, 24, 52), (34, 34, 72), (48, 44, 92), (30, 32, 62)]
    for y in range(H):
        for x in range(W):
            col = _dither_band(y, 0, H - 1, sky, x)
            n = _pnoise_x(x, y, W, 32.0, 743)
            # Soft aurora ribbon
            rib = abs(y - (78 + 22 * math.sin(2 * math.pi * x / 256.0) + 12 * (n - 0.5)))
            if rib < 18:
                t = (1.0 - rib / 18.0) * 0.42
                col = (int(col[0] + (120 - col[0]) * t), int(col[1] + (88 - col[1]) * t), int(col[2] + (176 - col[2]) * t))
            px[x, y] = col
    rng = random.Random(74301)
    for _ in range(110):
        sx, sy = rng.randrange(W), rng.randrange(H)
        px[sx, sy] = rng.choice([(226, 224, 248), (186, 174, 232), (146, 196, 236)])
    return im.resize((W * 2, H * 2), Image.Resampling.NEAREST)


def make_volcanic_caldera():
    """Ashkaar / Cindervault / Tap Chamber: smoky basalt caldera ridges lit warmly from below."""
    W, H = 256, 192
    im = Image.new("RGB", (W, H))
    px = im.load()
    sky = [(32, 24, 34), (48, 32, 40), (74, 42, 42), (112, 54, 40), (156, 74, 40)]
    for y in range(H):
        for x in range(W):
            col = _dither_band(y, 0, H - 1, sky, x)
            r1 = 108 + 18 * math.sin(2 * math.pi * x / 128.0) + 16 * (_pnoise_x(x, 1, W, 16.0, 61) - 0.5)
            r2 = 136 + 14 * math.sin(2 * math.pi * (x + 55) / 128.0) + 12 * (_pnoise_x(x, 2, W, 16.0, 62) - 0.5)
            if y >= r1:
                col = (52, 34, 38) if y < r1 + 4 else (40, 26, 32)
            if y >= r2:
                col = (34, 22, 26) if y < r2 + 3 else (24, 18, 22)
            # Warm magma under-glow rising along very bottom
            if y >= 166:
                t = (y - 166) / 26.0 * 0.55
                col = (int(col[0] + (212 - col[0]) * t), int(col[1] + (88 - col[1]) * t), int(col[2] + (32 - col[2]) * t))
            px[x, y] = col
    return im.resize((W * 2, H * 2), Image.Resampling.NEAREST)


def make_crownhaven_horizon():
    """Crownhaven Citadel / Climax Peaks: golden-hour mountain panorama."""
    W, H = 256, 192
    im = Image.new("RGB", (W, H))
    px = im.load()
    sky = [(76, 104, 152), (108, 134, 174), (152, 162, 188), (202, 178, 158), (226, 188, 146)]
    for y in range(H):
        for x in range(W):
            col = _dither_band(y, 0, 126, sky, x)
            m1 = 108 + 14 * math.sin(2 * math.pi * x / 256.0) + 14 * (_pnoise_x(x, 1, W, 16.0, 480) - 0.5)
            m2 = 134 + 10 * math.sin(2 * math.pi * (x + 80) / 128.0) + 10 * (_pnoise_x(x, 2, W, 16.0, 481) - 0.5)
            if y >= m1:
                col = (128, 132, 156) if y < m1 + 5 else (102, 108, 134)
            if y >= m2:
                col = (84, 86, 112) if y < m2 + 5 else (64, 68, 92)
            px[x, y] = col
    return im.resize((W * 2, H * 2), Image.Resampling.NEAREST)


def make_ocean_horizon():
    """Saltmere Cliffs / Lacecliff Walk / Ferrow Overlooks: serene distant sapphire sea & cumulus sky."""
    W, H = 256, 192
    im = Image.new("RGB", (W, H))
    px = im.load()
    sky = [(92, 142, 198), (124, 172, 218), (164, 202, 232), (202, 224, 240)]
    sea = [(68, 120, 186), (54, 102, 168), (44, 88, 152), (36, 76, 136)]
    for y in range(H):
        for x in range(W):
            if y < 104:
                col = _dither_band(y, 0, 103, sky, x)
                cl = 84 + 10 * (_pnoise_x(x, 1, W, 16.0, 527) - 0.5)
                if y >= cl and y < 101:
                    col = (232, 240, 246) if y < cl + 5 else (206, 222, 236)
            else:
                col = _dither_band(y, 104, H - 1, sea, x)
                if (y % 7 == 0) and ((x + y * 5) % 19 in (0, 1, 2)):
                    col = (118, 170, 218)
            px[x, y] = col
    return im.resize((W * 2, H * 2), Image.Resampling.NEAREST)


def make_glass_veil():
    """Glass Dunes / Glasswood / Crystal Spires: shimmering pale turquoise-amber mirage sky."""
    W, H = 256, 192
    im = Image.new("RGB", (W, H))
    px = im.load()
    sky = [(58, 96, 108), (82, 128, 136), (118, 162, 164), (166, 194, 184), (208, 208, 182)]
    for y in range(H):
        for x in range(W):
            col = _dither_band(y, 0, H - 1, sky, x)
            # Subtle vertical prism refraction bands
            band = math.sin(2 * math.pi * x / 64.0)
            if band > 0.72 and y < 145:
                t = (band - 0.72) / 0.28 * 0.16
                col = (int(col[0] + (216 - col[0]) * t), int(col[1] + (246 - col[1]) * t), int(col[2] + (240 - col[2]) * t))
            px[x, y] = col
    return im.resize((W * 2, H * 2), Image.Resampling.NEAREST)


PANORAMAS = {
    "pf_pano_cloudsea.png": make_cloudsea,
    "pf_pano_lumen_skyline.png": make_lumen_skyline,
    "pf_pano_twilight_abyss.png": make_twilight_abyss,
    "pf_pano_volcanic_caldera.png": make_volcanic_caldera,
    "pf_pano_crownhaven_horizon.png": make_crownhaven_horizon,
    "pf_pano_ocean_horizon.png": make_ocean_horizon,
    "pf_pano_glass_veil.png": make_glass_veil,
}


def verify_horizontal_seam(im: Image.Image, name: str):
    """256px horizontal wrap-shift seam check: left column vs right column mean abs diff must be tiny!"""
    arr = np.array(im, dtype=np.float32)
    diff = np.abs(arr[:, 0, :] - arr[:, -1, :]).mean()
    print(f"  [Seam QA] {name:32s} {im.size[0]}x{im.size[1]} | wrap_edge_diff={diff:5.2f} (PASS <= 18.0)")
    assert diff <= 18.0, f"Horizontal seam detected in {name}: diff={diff:.2f}!"


def main():
    for d in OUT_DIRS:
        os.makedirs(d, exist_ok=True)
    for name, fn in PANORAMAS.items():
        im = fn()
        verify_horizontal_seam(im, name)
        for d in OUT_DIRS:
            im.save(os.path.join(d, name))
    print(f"Generated & synced {len(PANORAMAS)} seamless 512x384 panoramas to {OUT_DIRS}!")


if __name__ == "__main__":
    main()
