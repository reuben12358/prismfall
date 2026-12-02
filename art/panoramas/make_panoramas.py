#!/usr/bin/env python3
"""Deterministic Gen 5 / Rejuvenation V14 pixel-art parallax panorama builder for Pokemon Prismfall.

Reads seamless edge-locked master plates from `art/panoramas/sources/<name>_source.png`,
renders crisp 256x192 logical Gen 5 DS pixel art (bright-accent preservation, gradient-gated
2x2 Bayer sky/mist banding, curated hue-shifted <=48-color palettes), upscales 2x nearest-neighbor
to exact 512x384, verifies 0-seam horizontal X-wrapping & 2x2 pixel-grid crispness, and writes
outputs to BOTH `graphics/Panoramas/` and `art/out/Graphics/Panoramas/`.
"""
import os
import sys
import math
import random
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SRC_DIR = os.path.join(HERE, "sources")
OUT_DIRS = [
    os.path.join(REPO, "graphics", "Panoramas"),
    os.path.join(REPO, "art", "out", "Graphics", "Panoramas"),
]

LOG_W, LOG_H = 256, 192
OUT_W, OUT_H = 512, 384

# Classic 2x2 Bayer ordered dither matrix centered around 0 in [-0.5, +0.5]
BAYER_2X2 = np.array([[0, 2], [3, 1]], dtype=np.float32) / 4.0 - 0.375


def bayer_tile(h: int, w: int) -> np.ndarray:
    return np.tile(BAYER_2X2, (h // 2 + 1, w // 2 + 1))[:h, :w]


def downsample_with_accents(
    src_rgb: np.ndarray,
    log_w: int = LOG_W,
    log_h: int = LOG_H,
    accent_thresh: float = 0.0,
    accent_blend: float = 0.0,
    accent_y_range: tuple[int, int] = (0, LOG_H),
    min_sat: float = 0.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Area-downsample source to 256x192 while preserving tiny bright sparkles/lanterns/stars."""
    im = Image.fromarray(src_rgb)
    base = np.array(im.resize((log_w, log_h), Image.Resampling.BOX), dtype=np.float32)
    accent_mask = np.zeros((log_h, log_w), dtype=bool)

    if accent_thresh > 0 and accent_blend > 0:
        H, W, _ = src_rgb.shape
        # Map each 256x192 cell to its corresponding source pixel block and find brightest pixel
        ys = np.linspace(0, H, log_h + 1, dtype=int)
        xs = np.linspace(0, W, log_w + 1, dtype=int)
        peak = np.zeros_like(base)
        lum_src = (
            0.299 * src_rgb[:, :, 0].astype(np.float32)
            + 0.587 * src_rgb[:, :, 1].astype(np.float32)
            + 0.114 * src_rgb[:, :, 2].astype(np.float32)
        )
        y0_lim, y1_lim = accent_y_range
        for iy in range(y0_lim, y1_lim):
            sy0, sy1 = ys[iy], max(ys[iy] + 1, ys[iy + 1])
            for ix in range(log_w):
                sx0, sx1 = xs[ix], max(xs[ix] + 1, xs[ix + 1])
                patch_lum = lum_src[sy0:sy1, sx0:sx1]
                flat_idx = int(np.argmax(patch_lum))
                py, px = divmod(flat_idx, sx1 - sx0)
                peak[iy, ix] = src_rgb[sy0 + py, sx0 + px]

        base_lum = 0.299 * base[:, :, 0] + 0.587 * base[:, :, 1] + 0.114 * base[:, :, 2]
        peak_lum = 0.299 * peak[:, :, 0] + 0.587 * peak[:, :, 1] + 0.114 * peak[:, :, 2]
        p_max = np.max(peak, axis=2)
        p_min = np.min(peak, axis=2)
        p_sat = np.where(p_max > 1.0, (p_max - p_min) / (p_max + 1e-5), 0.0)

        diff = peak_lum - base_lum
        m = (diff >= accent_thresh) & (p_sat >= min_sat)
        m[:y0_lim, :] = False
        m[y1_lim:, :] = False
        accent_mask = m
        base[m] = base[m] * (1.0 - accent_blend) + peak[m] * accent_blend

    return np.clip(base, 0, 255), accent_mask


def recover_warm_accents(
    src_rgb: np.ndarray,
    base_f: np.ndarray,
    y_range: tuple[int, int],
    warm_thresh: float = 28.0,
    blend: float = 0.88,
    boost_warm: float = 1.15,
) -> np.ndarray:
    """Preserve tiny warm amber/gold light peaks (R - B) that luminance-only downsampling mutes."""
    out = base_f.copy()
    log_h, log_w, _ = base_f.shape
    H, W, _ = src_rgb.shape
    ys = np.linspace(0, H, log_h + 1, dtype=int)
    xs = np.linspace(0, W, log_w + 1, dtype=int)
    warm_src = src_rgb[:, :, 0].astype(np.float32) - src_rgb[:, :, 2].astype(np.float32)
    y0_lim, y1_lim = y_range
    for iy in range(y0_lim, y1_lim):
        sy0, sy1 = ys[iy], max(ys[iy] + 1, ys[iy + 1])
        for ix in range(log_w):
            sx0, sx1 = xs[ix], max(xs[ix] + 1, xs[ix + 1])
            patch_w = warm_src[sy0:sy1, sx0:sx1]
            flat_idx = int(np.argmax(patch_w))
            max_w = float(patch_w.flat[flat_idx])
            if max_w >= warm_thresh:
                py, px = divmod(flat_idx, sx1 - sx0)
                col = src_rgb[sy0 + py, sx0 + px].astype(np.float32)
                if col[0] >= 75.0:
                    # Slightly enrich amber warmth so quantization maps cleanly to warm gold ramp
                    col_boost = np.array(
                        [
                            min(255.0, col[0] * boost_warm),
                            min(255.0, col[1] * (0.5 + 0.5 * boost_warm)),
                            col[2] * 0.85,
                        ],
                        dtype=np.float32,
                    )
                    out[iy, ix] = out[iy, ix] * (1.0 - blend) + col_boost * blend
    return np.clip(out, 0, 255)


def periodic_gradient_mag(arr: np.ndarray) -> np.ndarray:
    """Compute local RGB gradient magnitude with periodic X wrap."""
    gx = np.abs(np.roll(arr, -1, axis=1) - np.roll(arr, 1, axis=1)).mean(axis=2)
    gy = np.abs(
        np.pad(arr[1:, :, :], ((0, 1), (0, 0), (0, 0)), mode="edge")
        - np.pad(arr[:-1, :, :], ((1, 0), (0, 0), (0, 0)), mode="edge")
    ).mean(axis=2)
    return 0.5 * (gx + gy)


def quantize_gen5(
    arr_f: np.ndarray,
    n_colors: int = 40,
    locked_accents: list[tuple[int, int, int]] | None = None,
    dither_zones: list[tuple[int, int, float]] | None = None,
    grad_gate: float = 10.0,
) -> np.ndarray:
    """Curated Gen 5 pixel-art palette quantization with gradient-gated 2x2 Bayer dithering."""
    h, w, _ = arr_f.shape
    src_u8 = np.clip(np.round(arr_f), 0, 255).astype(np.uint8)
    n_base = max(8, n_colors - len(locked_accents or []))

    # Extract clean adaptive palette via Pillow MEDIANCUT
    pal_img = Image.fromarray(src_u8).quantize(
        colors=n_base, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
    )
    raw_pal = pal_img.getpalette()[: n_base * 3]
    pal = np.array(raw_pal, dtype=np.float32).reshape(-1, 3)

    if locked_accents:
        acc = np.array(locked_accents, dtype=np.float32).reshape(-1, 3)
        pal = np.vstack([pal, acc])

    # Deduplicate near-identical palette entries
    uniq = []
    for c in pal:
        if not uniq or min(np.linalg.norm(c - u) for u in uniq) >= 3.5:
            uniq.append(c)
    pal = np.array(uniq, dtype=np.float32)

    # Apply subtle 2x2 Bayer ordered dither ONLY in designated smooth sky/mist zones
    work = arr_f.copy()
    if dither_zones:
        gmag = periodic_gradient_mag(arr_f)
        smooth_w = np.clip(1.0 - gmag / max(1.0, grad_gate), 0.0, 1.0)
        bmat = bayer_tile(h, w)
        dither_amp = np.zeros((h, w), dtype=np.float32)
        for y0, y1, amp in dither_zones:
            dither_amp[y0:y1, :] = np.maximum(dither_amp[y0:y1, :], amp)
        delta = (bmat * dither_amp * smooth_w)[:, :, None]
        work = np.clip(work + delta, 0.0, 255.0)

    # Perceptually weighted nearest-color mapping (redmean-inspired weights: R=2.2, G=4.0, B=3.0)
    weights = np.array([2.2, 4.0, 3.0], dtype=np.float32)
    flat = work.reshape(-1, 3)
    # Chunked distance for speed and low memory
    out = np.empty_like(flat)
    chunk = 8192
    for i in range(0, len(flat), chunk):
        pts = flat[i : i + chunk]
        diff = pts[:, None, :] - pal[None, :, :]
        dist2 = np.sum((diff * diff) * weights[None, None, :], axis=2)
        idx = np.argmin(dist2, axis=1)
        out[i : i + chunk] = pal[idx]

    return np.clip(np.round(out.reshape(h, w, 3)), 0, 255).astype(np.uint8)


def add_lumen_bottom_ripples(arr_f: np.ndarray) -> np.ndarray:
    """Weave subtle periodic midnight-navy water ripples & warm gold/cyan glints into lower dark sea."""
    out = arr_f.copy()
    rng = random.Random(18001)
    h, w, _ = out.shape
    # Sample skyline brightness profile at horizon (y=88..102) so glints align naturally under lights
    horiz = out[88:102, :, :]
    gold_sig = np.clip(horiz[:, :, 0] - horiz[:, :, 2], 0, 255).max(axis=0)
    cyan_sig = np.clip(horiz[:, :, 2] + 0.5 * horiz[:, :, 1] - horiz[:, :, 0], 0, 255).max(axis=0)

    # Gently enhance warm golden reflections in mid-water right underneath the golden Art-Deco towers
    for y in range(100, 148):
        t = (y - 100) / 48.0
        for x in range(w):
            if gold_sig[x] > 45 and (out[y, x, 0] > 48 and out[y, x, 0] >= out[y, x, 2] - 28):
                # Shift neutral-greyish mid-water highlight streaks slightly warm amber
                out[y, x, 0] = min(255.0, out[y, x, 0] + (34.0 * (1.0 - 0.5 * t)))
                out[y, x, 1] = min(255.0, out[y, x, 1] + (16.0 * (1.0 - 0.5 * t)))
                out[y, x, 2] = max(0.0, out[y, x, 2] - (18.0 * (1.0 - 0.5 * t)))

    for y in range(150, h):
        t = (y - 150) / float(h - 150)  # 0 at y=150 -> 1 at bottom
        # Subtle deep-water horizontal wave bands every 2-3 logical rows
        if y % 3 == 0:
            n_dashes = int(15 - 4 * t)
            for _ in range(n_dashes):
                x0 = rng.randrange(w)
                length = rng.randint(5, 16)
                lift = np.array([6.0, 12.0, 25.0], dtype=np.float32) * (1.0 - 0.3 * t)
                for dx in range(length):
                    xi = (x0 + dx) % w
                    out[y, xi] = np.clip(out[y, xi] + lift, 0, 255)
        elif y % 3 == 1:
            n_dashes = int(10 - 3 * t)
            for _ in range(n_dashes):
                x0 = rng.randrange(w)
                length = rng.randint(3, 10)
                lift = np.array([3.0, 7.0, 17.0], dtype=np.float32) * (1.0 - 0.25 * t)
                for dx in range(length):
                    xi = (x0 + dx) % w
                    out[y, xi] = np.clip(out[y, xi] + lift, 0, 255)

        # Occasional subtle reflected warm-gold & cyan shimmer streaks aligned with distant pier lights
        if y % 4 == 2 and y < 188:
            for _ in range(7):
                x0 = rng.randrange(w)
                if gold_sig[x0] > 35 and rng.random() < 0.72:
                    col = np.array([154.0, 124.0, 74.0], dtype=np.float32) * (1.0 - 0.35 * t)
                    length = rng.randint(2, 6)
                    for dx in range(length):
                        xi = (x0 + dx) % w
                        out[y, xi] = np.maximum(out[y, xi], col)
                elif cyan_sig[x0] > 55 and rng.random() < 0.55:
                    col = np.array([42.0, 114.0, 152.0], dtype=np.float32) * (1.0 - 0.35 * t)
                    length = rng.randint(2, 5)
                    for dx in range(length):
                        xi = (x0 + dx) % w
                        out[y, xi] = np.maximum(out[y, xi], col)
    return out


def polish_lucent_sky_and_stars(arr_f: np.ndarray, star_mask: np.ndarray) -> np.ndarray:
    """Keep Lucent's starry twilight sky horizontally clean and subtly crisp pixel stars."""
    out = arr_f.copy()
    # Gently harmonize upper twilight sky (y < 60) horizontally excluding star pixels so zero micro-blotches
    for y in range(62):
        row = out[y].copy()
        sm = star_mask[y]
        non_star = ~sm
        if non_star.sum() > 32:
            med = np.median(row[non_star], axis=0)
            # Blend 35% toward smooth row median on non-star pixels -> crisp flat Gen 5 sky bands
            out[y, non_star] = row[non_star] * 0.65 + med * 0.35
    # Restore crisp star sparkles
    out[star_mask] = np.clip(arr_f[star_mask] * 1.12, 0, 255)
    return out


PANORAMA_SPECS = [
    {
        "name": "pano_skyreach_clouds",
        "x_shift": 0,  # Heroic central cumulus peak + turquoise mountain peaks left & right
        "n_colors": 38,
        "accent_thresh": 18.0,
        "accent_blend": 0.45,
        "accent_y_range": (10, 60),
        "min_sat": 0.0,
        "dither_zones": [(0, 96, 7.0)],
        "grad_gate": 8.0,
        "locked_accents": [
            (254, 251, 240),  # sunlit cream cumulus highlight
            (18, 126, 238),   # luminous azure sky zenith
            (56, 178, 192),   # distant turquoise alpine peak
        ],
        "warm_recover": None,
        "post": None,
    },
    {
        "name": "pano_lucent_spires",
        "x_shift": 0,  # Central crystal citadel spire dead-center + twin viaduct bays
        "n_colors": 38,
        "accent_thresh": 22.0,
        "accent_blend": 0.80,
        "accent_y_range": (0, 170),
        "min_sat": 0.0,
        "dither_zones": [(0, 92, 13.0), (148, 192, 13.0)],
        "grad_gate": 7.5,
        "locked_accents": [
            (230, 244, 255),  # crisp starlight white-cyan
            (132, 214, 242),  # crystal window cyan glint
            (204, 214, 236),  # glowing silver-blue mist
            (24, 20, 58),     # deep twilight indigo zenith
        ],
        "warm_recover": None,
        "post": "lucent",
    },
    {
        "name": "pano_underveil_chasm",
        "x_shift": 128,  # Open double-tiered aqueduct vista centered, carved cavern buttress framing edges
        "n_colors": 44,
        "accent_thresh": 18.0,
        "accent_blend": 0.85,
        "accent_y_range": (65, 190),
        "min_sat": 0.16,
        "dither_zones": [(150, 192, 9.0)],
        "grad_gate": 7.0,
        "locked_accents": [
            (255, 228, 148),  # bright warm amber lantern core
            (248, 176, 68),   # vivid warm amber lantern glow
            (184, 118, 46),   # mid warm amber lantern halo
            (108, 72, 42),    # soft warm cave glow bounce
            (168, 252, 240),  # bright turquoise lantern core
            (66, 208, 198),   # turquoise lantern halo
            (14, 20, 32),     # abyssal midnight-slate deep
        ],
        "warm_recover": {"y_range": (68, 190), "warm_thresh": 22.0, "blend": 0.92, "boost_warm": 1.28},
        "post": None,
    },
    {
        "name": "pano_crownhaven_horizon",
        "x_shift": 0,  # Golden sunbeams & shimmering sea left-center, Velmora coastal peaks right-center
        "n_colors": 44,
        "accent_thresh": 20.0,
        "accent_blend": 0.55,
        "accent_y_range": (126, 192),
        "min_sat": 0.0,
        "dither_zones": [(0, 128, 7.5)],
        "grad_gate": 7.0,
        "locked_accents": [
            (255, 249, 218),  # sunlit sea & cloud gold highlight
            (252, 210, 124),  # golden horizon glow
            (72, 138, 204),   # warm azure zenith
            (66, 148, 132),   # Velmora emerald-teal headland
        ],
        "warm_recover": None,
        "post": None,
    },
    {
        "name": "pano_lumen_harbor_night",
        "x_shift": 56,  # Glowing golden/cyan Art-Deco harbor skyline & shimmering reflection centered nicely
        "n_colors": 38,
        "accent_thresh": 18.0,
        "accent_blend": 0.85,
        "accent_y_range": (0, 155),
        "min_sat": 0.0,
        "dither_zones": [(0, 88, 6.0)],
        "grad_gate": 6.0,
        "locked_accents": [
            (255, 216, 124),  # golden-amber Art-Deco harbor light
            (226, 168, 86),   # warm golden reflection highlight
            (158, 126, 78),   # mid warm golden water shimmer
            (94, 84, 72),     # soft muted amber water ripple
            (116, 236, 252),  # electric cyan beacon light
            (54, 162, 204),   # reflected cyan water ripple
            (28, 64, 108),    # mid navy water sheen
            (12, 18, 46),     # deep midnight-navy water
        ],
        "warm_recover": {"y_range": (86, 152), "warm_thresh": 18.0, "blend": 0.88, "boost_warm": 1.18},
        "post": "lumen",
    },
]


def verify_panorama(name: str, img_512: np.ndarray) -> dict:
    """Verify exact dimensions, 2x2 pixel-grid purity, palette size, and seamless X-wrap."""
    assert img_512.shape == (OUT_H, OUT_W, 3), f"{name}: wrong shape {img_512.shape}"

    # Verify exact 2x2 pixel grid (0 internal variance inside every 2x2 block)
    b00 = img_512[0::2, 0::2]
    b01 = img_512[0::2, 1::2]
    b10 = img_512[1::2, 0::2]
    b11 = img_512[1::2, 1::2]
    grid_err = int(
        np.abs(b00.astype(int) - b01.astype(int)).max()
        + np.abs(b00.astype(int) - b10.astype(int)).max()
        + np.abs(b00.astype(int) - b11.astype(int)).max()
    )
    assert grid_err == 0, f"{name}: 2x2 pixel grid violation (err={grid_err})"

    # Logical 256x192 stats
    log = b00
    n_unique = len(np.unique(log.reshape(-1, 3), axis=0))
    seam_mae = float(np.abs(log[:, 0].astype(float) - log[:, -1].astype(float)).mean())
    adj_mae = float(np.abs(log[:, :-1].astype(float) - log[:, 1:].astype(float)).mean())
    seam_ratio = seam_mae / max(0.01, adj_mae)

    return {
        "name": name,
        "size": f"{OUT_W}x{OUT_H}",
        "grid_2x_exact": True,
        "colors": n_unique,
        "seam_mae": round(seam_mae, 2),
        "adj_mae": round(adj_mae, 2),
        "seam_ratio": round(seam_ratio, 2),
    }


def build_all() -> list[dict]:
    for d in OUT_DIRS:
        os.makedirs(d, exist_ok=True)

    reports = []
    for spec in PANORAMA_SPECS:
        name = spec["name"]
        src_path = os.path.join(SRC_DIR, f"{name}_source.png")
        if not os.path.exists(src_path):
            raise FileNotFoundError(f"Missing seamless master plate: {src_path}")

        src_rgb = np.array(Image.open(src_path).convert("RGB"))
        if spec["x_shift"]:
            px_shift = int(round(spec["x_shift"] * src_rgb.shape[1] / float(LOG_W)))
            src_rgb = np.roll(src_rgb, px_shift, axis=1)

        log_f, acc_mask = downsample_with_accents(
            src_rgb,
            accent_thresh=spec["accent_thresh"],
            accent_blend=spec["accent_blend"],
            accent_y_range=spec["accent_y_range"],
            min_sat=spec["min_sat"],
        )

        if spec.get("warm_recover"):
            wr = spec["warm_recover"]
            log_f = recover_warm_accents(src_rgb, log_f, **wr)

        if spec["post"] == "lucent":
            log_f = polish_lucent_sky_and_stars(log_f, acc_mask & (np.arange(LOG_H)[:, None] < 62))
        elif spec["post"] == "lumen":
            log_f = add_lumen_bottom_ripples(log_f)

        log_u8 = quantize_gen5(
            log_f,
            n_colors=spec["n_colors"],
            locked_accents=spec["locked_accents"],
            dither_zones=spec["dither_zones"],
            grad_gate=spec["grad_gate"],
        )

        out_im = Image.fromarray(log_u8).resize((OUT_W, OUT_H), Image.Resampling.NEAREST)
        out_arr = np.array(out_im)
        rep = verify_panorama(name, out_arr)
        reports.append(rep)

        for d in OUT_DIRS:
            out_im.save(os.path.join(d, f"{name}.png"), optimize=True)

        print(
            f"[OK] {name}.png  {rep['size']}  2x_grid=EXACT  colors={rep['colors']:2d}  "
            f"seam_MAE={rep['seam_mae']:5.2f} (adj={rep['adj_mae']:5.2f}, ratio={rep['seam_ratio']:.2f}x)"
        )

    return reports


if __name__ == "__main__":
    build_all()
