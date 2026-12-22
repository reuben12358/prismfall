#!/usr/bin/env python3
"""
Pokémon Prismfall — Act I Story Trailer ("Before the Ice Breaks") · Master Cut v2.1
100% original, beat-locked (95.0 BPM) prestige pixel-art cinema built around
Story Reboot Rev 2.1 Act I using ALL of Prismfall's signature visual crafts:
  - 4x pixel-art Act I Panoramas & Story CG with cinematic vertical tilts
    (Ferrow Coast, Saltmere Cliffs, Saltmere Breakwater, Lumen Harbor Night
    with monotonic sky-masked blackout & red spire beacons!)
  - 8-frame animated @haopanyo Stage Tableaus (Tide Stone, Plate Vault 952 Zap Plate)
  - 16-frame animated B2W2 Trainer Showcases with dynamic getbbox() lighting,
    silhouette-hugging rim glow, and perspective Panorama backdrops
  - Player-free sweeping live 640x360 mkxp-z world glides + refreshed 60e4137 story scenes
  - Full-bleed 4x live EBDX combat + 1:1 "VS."-locked widescreen B2W2 splashes
  - Single continuous 95.0 BPM symphonic build -> blackout suspension -> climax drop,
    shattered once into cold rain + recalls + sparse piano + 1.65s digital-zero silence
    -> seamless commercial-grade Titles/title.png key-art finale!

Output: media/prismfall_act1_trailer.mp4 (1920x1080 @ 30.000fps, H.264 crf 17, 48kHz AAC)
"""
import glob
import math
import os
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FPS = 30
W, H = 1920, 1080
SR = 48000

WIDE_ROOT = "/tmp/pf_wide_clips"
LIVE_ROOT = "/tmp/pf_live_clips"
GFX_ROOT = "/home/antigravity/pf_engine_run/game/Graphics"
AUDIO_BANK = "/tmp/pf_audio_bank/Audio"
CC0_SE = "/home/antigravity/reuben12358/prismfall/audio/gemini_cc0/SE"
OUT_MP4 = "/home/antigravity/reuben12358/prismfall/media/prismfall_act1_trailer.mp4"
QA_DIR = "/tmp/pf_trailer_v2_qa"

SERIF_REG = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
SERIF_BOLD = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SANS_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# Exact measured musical beat grid of our continuous 95.0 BPM symphonic spine
BEAT_S = 0.631579  # 95.00 BPM (1 bar = 2.5263s)


def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def ease_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1.0 - (1.0 - t) ** 3


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


F_QUOTE = load_font(SERIF_REG, 48)
F_QUOTE_SM = load_font(SERIF_REG, 44)
F_SUB = load_font(SERIF_REG, 42)
F_ATTR = load_font(SANS_REG, 24)
F_WHISPER = load_font(SERIF_REG, 30)
F_CAST_NAME = load_font(SERIF_BOLD, 64)
F_CAST_ROLE = load_font(SANS_REG, 22)
F_SUBTITLE_ACT = load_font(SERIF_REG, 30)
F_CTA = load_font(SANS_BOLD, 23)
F_URL = load_font(SANS_REG, 20)


# ---------------------------------------------------------------------------
# Precomputed Masks & Seamless Commercial Title Key Art (ZERO double-exposure!)
# ---------------------------------------------------------------------------
def make_vignette(strength: float = 0.20) -> np.ndarray:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W * 0.5) / (W * 0.5)
    ny = (yy - H * 0.5) / (H * 0.5)
    r2 = nx * nx + ny * ny
    vig = 1.0 - strength * np.clip((r2 - 0.55) / 1.15, 0.0, 1.0) ** 1.6
    return vig[:, :, None]


def make_scrim_mask() -> np.ndarray:
    yy = np.arange(H, dtype=np.float32)[:, None]
    alpha = np.clip((yy - (H - 285)) / 255.0, 0.0, 1.0) ** 1.40 * 0.86
    return alpha[:, :, None]


def make_whisper_scrim() -> np.ndarray:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    fx = np.clip((680.0 - xx) / 680.0, 0.0, 1.0) ** 1.25
    fy = np.clip((yy - (H - 255.0)) / 255.0, 0.0, 1.0) ** 1.25
    return (fx * fy * 0.74)[:, :, None]


VIG_SOFT = make_vignette(0.20)
VIG_BATTLE = make_vignette(0.12)
SUB_SCRIM = make_scrim_mask()
WHISPER_SCRIM = make_whisper_scrim()


def build_seamless_title_keyart_hi() -> Image.Image:
    """
    Commercial-grade 16:9 presentation of Graphics/Titles/title.png (512x384 painted key art),
    built slightly oversized (2000x1125) to allow a silky 1.00x -> 1.035x Lanczos push-in!
    - ZERO stretched full-copy BG (kills all ghosted duplicate cliffs/crystals & bent auroras!)
    - Outer 240px wings built cleanly from vertically blurred edge-column twilight gradients
      fading smoothly to cinema obsidian (4,5,8) with delicate pinprick stars.
    - Light UnsharpMask on the Lanczos-upscaled 1440x1080 center key art so the metallic
      Pokémon PRISMFALL bevels pop sharply.
    """
    src = Image.open(f"{GFX_ROOT}/Titles/title.png").convert("RGB")
    fg = src.resize((1440, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.1, percent=70, threshold=3))
    fg_arr = np.asarray(fg, dtype=np.float32)

    # Sample smooth vertical edge profiles from outermost 16px columns (x=6..22 and x=1418..1434)
    l_strip = Image.fromarray(np.clip(fg_arr[:, 6:22, :].mean(axis=1, keepdims=True), 0, 255).astype(np.uint8).repeat(24, axis=1), "RGB")
    r_strip = Image.fromarray(np.clip(fg_arr[:, 1418:1434, :].mean(axis=1, keepdims=True), 0, 255).astype(np.uint8).repeat(24, axis=1), "RGB")
    l_prof = np.asarray(l_strip.filter(ImageFilter.GaussianBlur(26)), dtype=np.float32)[:, 12:13, :]  # (H, 1, 3)
    r_prof = np.asarray(r_strip.filter(ImageFilter.GaussianBlur(26)), dtype=np.float32)[:, 12:13, :]

    obsidian = np.array([4.0, 5.0, 8.0], dtype=np.float32)[None, None, :]
    out = np.empty((H, W, 3), dtype=np.float32)

    # Smooth wing gradients: fade from edge profile at x=240/1680 into pure obsidian at x=0/1920
    ramp_l = (np.linspace(0.0, 1.0, 240, dtype=np.float32) ** 1.45)[None, :, None]
    ramp_r = (np.linspace(1.0, 0.0, 240, dtype=np.float32) ** 1.45)[None, :, None]
    out[:, 0:240, :] = obsidian * (1.0 - ramp_l * 0.72) + l_prof * (ramp_l * 0.72)
    out[:, 1680:1920, :] = obsidian * (1.0 - ramp_r * 0.72) + r_prof * (ramp_r * 0.72)

    # Blend center 1440px plate with tight 76px horizontal feather (zero ghosting!)
    fw = 76
    out[:, 240:1680, :] = fg_arr
    # Left feather x=240..316
    fl = (np.linspace(0.0, 1.0, fw, dtype=np.float32) ** 1.35)[None, :, None]
    l_edge_fill = obsidian * 0.28 + l_prof * 0.72
    out[:, 240 : 240 + fw, :] = l_edge_fill * (1.0 - fl) + fg_arr[:, :fw, :] * fl
    # Right feather x=1604..1680
    fr = (np.linspace(1.0, 0.0, fw, dtype=np.float32) ** 1.35)[None, :, None]
    r_edge_fill = obsidian * 0.28 + r_prof * 0.72
    out[:, 1680 - fw : 1680, :] = r_edge_fill * (1.0 - fr) + fg_arr[:, -fw:, :] * fr

    # Subtle matching pinprick stars in the dark upper wings (y=20..520, x<230 or x>1690)
    rng = np.random.RandomState(42)
    for _ in range(38):
        sx = int(rng.choice([rng.randint(18, 228), rng.randint(1692, 1902)]))
        sy = int(rng.randint(24, 520))
        b = float(rng.uniform(110, 195))
        out[sy : sy + 2, sx : sx + 2, :] = np.clip(out[sy : sy + 2, sx : sx + 2, :] + np.array([b * 0.85, b * 0.92, b]), 0, 255)

    # Bottom footer dark scrim starting cleanly below Crownhaven's golden viaduct arches (y=820..920)
    yy = np.arange(H, dtype=np.float32)[:, None, None]
    bot = np.clip((yy - 820.0) / 100.0, 0.0, 1.0) ** 1.35 * 0.88
    out = out * (1.0 - bot) + np.array([4.0, 6.0, 12.0], dtype=np.float32) * bot

    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


TITLE_KEYART_IMG = build_seamless_title_keyart_hi()


# ---------------------------------------------------------------------------
# Asset Caches & Pixel-Exact Loaders
# ---------------------------------------------------------------------------
_CLIP_CACHE = {}
_IMG_CACHE = {}


def list_frames(folder: str):
    if folder not in _CLIP_CACHE:
        fs = sorted(glob.glob(os.path.join(folder, "f_*.png")))
        if not fs:
            raise FileNotFoundError(f"No frames in {folder}")
        _CLIP_CACHE[folder] = fs
    return _CLIP_CACHE[folder]


def load_cached_img(path: str, mode: str = "RGB") -> Image.Image:
    key = (path, mode)
    if key not in _IMG_CACHE:
        _IMG_CACHE[key] = Image.open(path).convert(mode)
    return _IMG_CACHE[key]


def load_wide_frame(clip_name: str, idx: int, vig: np.ndarray = VIG_SOFT, punch_box: tuple = None) -> np.ndarray:
    fs = list_frames(os.path.join(WIDE_ROOT, clip_name))
    p = fs[max(0, min(len(fs) - 1, idx))]
    im = Image.open(p).convert("RGB")
    if punch_box is not None:
        im = im.crop(punch_box)
    im = im.resize((W, H), Image.NEAREST)
    arr = np.asarray(im, dtype=np.float32) * vig
    return np.clip(arr, 0, 255).astype(np.uint8)


def load_ebdx_crop(clip_name: str, idx: int, box: tuple) -> np.ndarray:
    fs = list_frames(os.path.join(LIVE_ROOT, clip_name))
    p = fs[max(0, min(len(fs) - 1, idx))]
    im = Image.open(p).convert("RGB").crop(box).resize((W, H), Image.NEAREST)
    arr = np.asarray(im, dtype=np.float32) * VIG_BATTLE
    return np.clip(arr, 0, 255).astype(np.uint8)


def _extend_band_wings(src_band: np.ndarray, bright_side: str) -> np.ndarray:
    bh = src_band.shape[0]
    out = np.empty((bh, 640, 3), dtype=np.float32)
    out[:, 64:576, :] = src_band.astype(np.float32)
    ramp_l = np.linspace(0.0, 1.0, 64, dtype=np.float32)[None, :, None]
    ramp_r = np.linspace(1.0, 0.0, 64, dtype=np.float32)[None, :, None]
    obsidian = np.array([7.0, 9.0, 14.0], dtype=np.float32)[None, None, :]
    left_edge = src_band[:, 0:4, :].astype(np.float32).mean(axis=1, keepdims=True)
    right_edge = src_band[:, 508:512, :].astype(np.float32).mean(axis=1, keepdims=True)
    left_col = src_band[:, 0:1, :].astype(np.float32)
    right_col = src_band[:, 511:512, :].astype(np.float32)
    if bright_side == "right":
        l_w = np.clip((np.arange(64, dtype=np.float32) - 42.0) / 22.0, 0.0, 1.0)[None, :, None] ** 1.5
        out[:, 0:64, :] = obsidian * (1.0 - l_w) + left_col * l_w
        r_seam = np.clip(1.0 - np.arange(64, dtype=np.float32) / 10.0, 0.0, 1.0)[None, :, None]
        r_streak = right_col * r_seam + right_edge * (1.0 - r_seam)
        out[:, 576:640, :] = r_streak * (0.78 + 0.22 * (ramp_r ** 0.7))
    else:
        l_seam = np.clip((np.arange(64, dtype=np.float32) - 54.0) / 10.0, 0.0, 1.0)[None, :, None]
        l_streak = left_col * l_seam + left_edge * (1.0 - l_seam)
        out[:, 0:64, :] = l_streak * (0.78 + 0.22 * (ramp_l ** 0.7))
        r_w = np.clip((22.0 - np.arange(64, dtype=np.float32)) / 22.0, 0.0, 1.0)[None, :, None] ** 1.5
        out[:, 576:640, :] = obsidian * (1.0 - r_w) + right_col * r_w
    return np.clip(out, 0, 255).astype(np.uint8)


def load_ebdx_vs_widescreen(clip_name: str, idx: int) -> np.ndarray:
    """Verified 1:1 'VS.'-locked full-bleed 1920x1080 B2W2 VS splash."""
    fs = list_frames(os.path.join(LIVE_ROOT, clip_name))
    p = fs[max(0, min(len(fs) - 1, idx))]
    src = np.asarray(Image.open(p).convert("RGB").crop((0, 12, 512, 372)), dtype=np.uint8)
    out640 = np.empty((360, 640, 3), dtype=np.uint8)
    for y0, y1 in ((0, 28), (331, 360)):
        out640[y0:y1, :, :] = np.asarray(
            Image.fromarray(src[y0:y1, :, :], "RGB").resize((640, y1 - y0), Image.BICUBIC), dtype=np.uint8
        )
    y0, y1 = 162, 197
    bh = y1 - y0
    out640[y0:y1, 256:404, :] = src[y0:y1, 192:340, :]
    out640[y0:y1, 0:256, :] = np.asarray(
        Image.fromarray(src[y0:y1, 0:192, :], "RGB").resize((256, bh), Image.BICUBIC), dtype=np.uint8
    )
    out640[y0:y1, 404:640, :] = np.asarray(
        Image.fromarray(src[y0:y1, 340:512, :], "RGB").resize((236, bh), Image.BICUBIC), dtype=np.uint8
    )
    out640[28:162, :, :] = _extend_band_wings(src[28:162, :, :], bright_side="right")
    out640[197:331, :, :] = _extend_band_wings(src[197:331, :, :], bright_side="left")
    up = Image.fromarray(out640, "RGB").resize((W, H), Image.NEAREST)
    return np.clip(np.asarray(up, dtype=np.float32) * VIG_BATTLE, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------------------
# VISUAL GRAMMAR #1: 4x Pixel-Art Panorama & Story CG Tilts (w/ Monotonic Blackout!)
# ---------------------------------------------------------------------------
def _apply_monotonic_skyline_blackout(src_arr: np.ndarray, dt: float) -> np.ndarray:
    """
    Applies a physically grounded, strictly monotonic blackout directly in 512x384 source space
    (ZERO luminance inversion / ZERO solarization / ZERO muddy horizon clouds!):
    - Sky/clouds (y < 110) dim gently by 0.78 (light pollution drops) while staying starry & clean
    - City skyline & water reflections (y >= 155, smooth transition 110..155) compress
      monotonically into cold midnight-slate silhouettes + 3 tiny red aviation spire beacons!
    """
    sh, sw, _ = src_arr.shape
    yy = np.arange(sh, dtype=np.float32)[:, None]
    city_mask = np.clip((yy - 110.0) / 45.0, 0.0, 1.0)[:, :, None]  # 0 in sky, 1 in city & harbor

    L = 0.299 * src_arr[:, :, 0] + 0.587 * src_arr[:, :, 1] + 0.114 * src_arr[:, :, 2]

    if dt < 0.08:
        # Power surge masked strictly to bright city emissives (never washes the whole sky!)
        emissive = np.clip((L - 72.0) / 60.0, 0.0, 1.0)[:, :, None] * city_mask
        surge = np.array([175.0, 228.0, 255.0], dtype=np.float32)[None, None, :]
        return src_arr * (1.0 - 0.65 * emissive) + surge * (0.65 * emissive)

    # Strictly monotonic luminance crush for city + water reflections:
    # L=20 -> 15.6, L=65 -> 23.6, L=180 -> 28.7, L=240 -> 29.0 (NEVER inverts!)
    L_dead = 11.0 + 18.0 * np.tanh(L / 75.0)
    scale = (L_dead / np.maximum(L, 1.0))[:, :, None]
    gray = L[:, :, None]
    desat = src_arr * 0.24 + gray * 0.76
    city_dead = desat * scale * np.array([0.78, 0.86, 1.16], dtype=np.float32)[None, None, :]

    if dt < 0.14:
        # Brief dying flicker (halfway extinguished)
        sky_dim = src_arr * 0.86
        city_flick = src_arr * 0.48 + city_dead * 0.52
        return sky_dim * (1.0 - city_mask) + city_flick * city_mask

    # City power DEAD: starry sky gently dims (less light pollution), skyline goes dark slate
    sky_dead = src_arr * 0.76
    out = sky_dead * (1.0 - city_mask) + city_dead * city_mask

    # Subtle prestige touch: 3 tiny 2x2 red aviation warning beacons snapped to exact spire/bridge tips
    for bx, by in ((254, 132), (156, 174), (378, 218)):
        if 0 <= by < sh - 2 and 0 <= bx < sw - 2:
            out[by : by + 2, bx : bx + 2, :] = np.array([215.0, 42.0, 48.0], dtype=np.float32)

    return out


def render_pano_tilt(rel_path: str, t: float, y_start: int, y_end: int, x_start: int = 16, x_end: int = 16,
                     blackout_at: float = None) -> np.ndarray:
    im = load_cached_img(f"{GFX_ROOT}/{rel_path}", "RGB")
    src_arr = np.asarray(im, dtype=np.float32)

    if blackout_at is not None and t >= blackout_at:
        src_arr = _apply_monotonic_skyline_blackout(src_arr, t - blackout_at)

    et = ease_in_out(t)
    x0 = int(round((x_start + (x_end - x_start) * et) / 2.0)) * 2
    y0 = int(round((y_start + (y_end - y_start) * et) / 2.0)) * 2
    x0 = max(0, min(512 - 480, x0))
    y0 = max(0, min(384 - 270, y0))
    crop = Image.fromarray(np.clip(src_arr, 0, 255).astype(np.uint8), "RGB").crop((x0, y0, x0 + 480, y0 + 270))
    up = crop.resize((W, H), Image.NEAREST)
    arr = np.asarray(up, dtype=np.float32) * VIG_SOFT
    return np.clip(arr, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------------------
# VISUAL GRAMMAR #2: 8-Frame Animated @haopanyo Stage Tableaus (4x Full-Bleed!)
# ---------------------------------------------------------------------------
def render_stage_tableau(rel_path: str, local_f: int, total_f: int, y_start: int, y_end: int,
                         anim_fps: float = 8.0, flash_end: bool = False,
                         tight_crop: tuple = None) -> np.ndarray:
    sheet = load_cached_img(f"{GFX_ROOT}/{rel_path}", "RGB")
    fidx = int((local_f / float(FPS)) * anim_fps) % 8
    fx_base = fidx * 512

    if tight_crop is not None:
        cx0, cy0, cx1, cy1 = tight_crop
        crop = sheet.crop((fx_base + cx0, cy0, fx_base + cx1, cy1)).resize((W, H), Image.NEAREST)
    else:
        t = local_f / float(max(1, total_f - 1))
        et = ease_in_out(t)
        y0 = int(round((y_start + (y_end - y_start) * et) / 2.0)) * 2
        y0 = max(0, min(384 - 270, y0))
        crop = sheet.crop((fx_base + 16, y0, fx_base + 496, y0 + 270)).resize((W, H), Image.NEAREST)

    arr = np.asarray(crop, dtype=np.float32) * VIG_SOFT
    if flash_end and local_f >= total_f - 6:
        ft = (local_f - (total_f - 6)) / 5.0
        white = np.array([225.0, 244.0, 255.0], dtype=np.float32)[None, None, :]
        arr = arr * (1.0 - ft * 0.72) + white * (ft * 0.72)
    return np.clip(arr, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------------------
# VISUAL GRAMMAR #3: 16-Frame Animated B2W2 Character Showcases (Dynamic Lighting!)
# ---------------------------------------------------------------------------
_BG_PLATE_CACHE = {}


def get_moody_backdrop(bg_spec: tuple, tint_rgb: tuple) -> np.ndarray:
    key = (bg_spec, tint_rgb)
    if key not in _BG_PLATE_CACHE:
        kind, src_ref = bg_spec
        if kind == "pano":
            im = load_cached_img(f"{GFX_ROOT}/{src_ref}", "RGB").crop((16, 42, 496, 312)).resize((W, H), Image.BICUBIC)
        elif kind == "wide":
            fs = list_frames(os.path.join(WIDE_ROOT, src_ref))
            im = Image.open(fs[len(fs) // 2]).convert("RGB").resize((W, H), Image.BICUBIC)
        else:
            fs = list_frames(os.path.join(LIVE_ROOT, src_ref))
            im = Image.open(fs[min(len(fs) - 1, 200)]).convert("RGB").crop((16, 16, 496, 286)).resize((W, H), Image.BICUBIC)
        im = im.filter(ImageFilter.GaussianBlur(14))
        arr = np.asarray(im, dtype=np.float32) * 0.34
        tint = np.array(tint_rgb, dtype=np.float32)[None, None, :]
        arr = arr * 0.72 + tint * 0.28
        arr *= make_vignette(0.45)
        _BG_PLATE_CACHE[key] = np.clip(arr, 0, 255).astype(np.uint8)
    return _BG_PLATE_CACHE[key]


def render_b2w2_showcase(trainer_png: str, name: str, role: str, accent_rgb: tuple,
                         bg_spec: tuple, local_f: int, total_f: int,
                         f_start: int = 0, f_end: int = 15, side: str = "right",
                         quote: str = None, text_free: bool = False) -> np.ndarray:
    """
    Prestige animated B2W2 showcase with:
    - Dynamic sprite `getbbox()` centering (locks glow & shadow to Rook's crouch and every pose!)
    - Wide imperceptible atmospheric wash + true sprite-alpha silhouette rim glow (ZERO disco-ball orb!)
    - Crisp grounded contact shadow right beneath actual feet
    - Fast 3f text snap on rapid 1-beat cuts & optional text-free mode (for Kuleshov!)
    """
    bg = get_moody_backdrop(bg_spec, tuple(c * 0.20 for c in accent_rgb)).copy()
    sheet = load_cached_img(f"{GFX_ROOT}/Trainers/{trainer_png}", "RGBA")
    t = local_f / float(max(1, total_f - 1))
    fidx = max(0, min(15, f_start + int(round(min(1.0, t * 1.15) * (f_end - f_start)))))
    sprite_raw = sheet.crop((fidx * 160, 0, (fidx + 1) * 160, 160))
    bb = sprite_raw.getbbox() or (24, 12, 136, 156)
    bx0, by0, bx1, by1 = bb
    sprite = sprite_raw.resize((640, 640), Image.NEAREST)

    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    slide = int(round((1.0 - ease_out(local_f / 8.0)) * (32 if side == "right" else -32)))
    if text_free:
        # Center character cleanly on frame for silent Kuleshov callback!
        sx = (W - 640) // 2
    else:
        sx = (1040 if side == "right" else 240) + slide
    sy = 210

    # Live body center & feet coordinates in 1080p space!
    body_cx = sx + (bx0 + bx1) * 2
    body_cy = sy + (by0 + by1) * 2
    foot_y = sy + by1 * 4
    body_hw = max(120, int((bx1 - bx0) * 2.1))

    # Layer 1: Wide imperceptible half-screen atmospheric wash (NO circular disc!)
    wash = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    wdr = ImageDraw.Draw(wash)
    wdr.ellipse([body_cx - 460, body_cy - 500, body_cx + 460, body_cy + 500], fill=(*accent_rgb, 44))
    wash = wash.filter(ImageFilter.GaussianBlur(115))
    ov = Image.alpha_composite(ov, wash)

    # Layer 2: Crisp grounded contact shadow directly under actual feet
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sdr = ImageDraw.Draw(sh)
    sdr.ellipse([body_cx - body_hw, foot_y - 16, body_cx + body_hw, foot_y + 24], fill=(3, 5, 10, 195))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    ov = Image.alpha_composite(ov, sh)

    # Layer 3: Silhouette-hugging rim glow derived directly from the sprite's alpha channel!
    sp_alpha = sprite.split()[3].filter(ImageFilter.GaussianBlur(18))
    rim_alpha = sp_alpha.point(lambda p: int(p * 0.34))
    rim_img = Image.new("RGBA", sprite.size, (*accent_rgb, 255))
    rim_img.putalpha(rim_alpha)
    ov.alpha_composite(rim_img, (sx, sy))

    # Layer 4: Razor-sharp exact 4x nearest-neighbor B2W2 sprite!
    ov.alpha_composite(sprite, (sx, sy))

    if not text_free:
        fade_f = 3.0 if total_f <= 24 else 6.0
        ta = ease_out(local_f / fade_f)
        dr = ImageDraw.Draw(ov)
        tx = 220 if side == "right" else 1040
        ty = 395 if quote is None else 335
        dr.text((tx + 2, ty + 3), name, font=F_CAST_NAME, fill=(4, 6, 12, int(225 * ta)))
        dr.text((tx, ty), name, font=F_CAST_NAME, fill=(246, 243, 236, int(248 * ta)))
        rw = int(118 * ease_out(local_f / (fade_f + 2.0)))
        dr.line([(tx, ty + 84), (tx + rw, ty + 84)], fill=(*accent_rgb, int(235 * ta)), width=2)
        rx = tx
        for ch in role:
            dr.text((rx + 1, ty + 104), ch, font=F_CAST_ROLE, fill=(4, 6, 12, int(195 * ta)))
            dr.text((rx, ty + 102), ch, font=F_CAST_ROLE, fill=(216, 220, 232, int(230 * ta)))
            rx += dr.textbbox((0, 0), ch, font=F_CAST_ROLE)[2] + 4

        if quote:
            # Start Harlan's quote early (local_f=2) so all 12 words have comfortable read time
            qa = ease_in_out((local_f - 2) / 8.0)
            if qa > 0.01:
                qy = ty + 168
                for qi, qline in enumerate(quote):
                    dr.text((tx + 1, qy + qi * 54 + 2), qline, font=F_SUB, fill=(4, 6, 12, int(215 * qa)))
                    dr.text((tx, qy + qi * 54), qline, font=F_SUB, fill=(240, 236, 226, int(244 * qa)))

    return np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)


# ---------------------------------------------------------------------------
# Clean Cinema Typography Overlays
# ---------------------------------------------------------------------------
def draw_tracked_text(draw: ImageDraw.ImageDraw, cx: int, y: int, text: str, font, fill, tracking: int = 0):
    if tracking <= 0:
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        draw.text((cx - tw // 2, y), text, font=font, fill=fill)
        return
    widths = [draw.textbbox((0, 0), ch, font=font)[2] for ch in text]
    total = sum(widths) + tracking * max(0, len(text) - 1)
    x = cx - total // 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + tracking


def composite_subtitle(frame: np.ndarray, text: str, alpha: float, lines_override: list = None) -> np.ndarray:
    if alpha <= 0.01:
        return frame
    sc = SUB_SCRIM * alpha
    f = frame.astype(np.float32) * (1.0 - sc)
    base = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    a255 = int(round(250 * alpha))
    sa255 = int(round(238 * alpha))
    lns = lines_override if lines_override else [text]
    ty0 = H - 148 - (len(lns) - 1) * 52
    for i, ln in enumerate(lns):
        bbox = dr.textbbox((0, 0), ln, font=F_SUB)
        tw = bbox[2] - bbox[0]
        tx = (W - tw) // 2
        ty = ty0 + i * 54
        # Crisp multi-offset dark shadow for effortless legibility over marble/snow/rain
        dr.text((tx, ty + 3), ln, font=F_SUB, fill=(3, 5, 10, sa255))
        dr.text((tx + 2, ty + 2), ln, font=F_SUB, fill=(3, 5, 10, int(sa255 * 0.8)))
        dr.text((tx, ty), ln, font=F_SUB, fill=(246, 242, 234, a255))
    return np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)


def composite_location_whisper(frame: np.ndarray, text: str, alpha: float) -> np.ndarray:
    if alpha <= 0.01:
        return frame
    sc = WHISPER_SCRIM * alpha
    f = frame.astype(np.float32) * (1.0 - sc)
    base = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    a = int(round(240 * alpha))
    sa = int(round(228 * alpha))
    x, y = 78, H - 104
    dr.text((x + 1, y + 2), text, font=F_WHISPER, fill=(4, 6, 12, sa))
    dr.text((x, y), text, font=F_WHISPER, fill=(246, 240, 228, a))
    # Clean gold rule matching 'Velmora' word width (116px)
    dr.line([(x, y + 44), (x + int(116 * alpha), y + 44)], fill=(224, 194, 130, int(218 * alpha)), width=2)
    return np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)


def render_quote_card(lines: list, attribution: str, alpha: float) -> np.ndarray:
    im = Image.new("RGBA", (W, H), (4, 5, 8, 255))
    if alpha > 0.01:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(ov)
        a = int(round(244 * alpha))
        a_attr = int(round(218 * alpha))
        line_h = 74
        total_h = len(lines) * line_h
        y0 = (H - total_h) // 2 - 28
        font = F_QUOTE if len(lines) == 1 else F_QUOTE_SM
        for i, ln in enumerate(lines):
            draw_tracked_text(dr, W // 2, y0 + i * line_h, ln, font, (240, 242, 248, a))
        ry = y0 + total_h + 28
        rw = int(54 * alpha)
        dr.line([(W // 2 - rw, ry), (W // 2 + rw, ry)], fill=(164, 178, 204, int(165 * alpha)), width=1)
        draw_tracked_text(dr, W // 2, ry + 22, attribution, F_ATTR, (202, 210, 224, a_attr), tracking=7)
        im = Image.alpha_composite(im, ov)
    return np.asarray(im.convert("RGB"), dtype=np.uint8)


def render_title_finale(local_f: int, total_f: int) -> np.ndarray:
    """
    Commercial-grade Title Finale:
    - ZERO blocky tile-water double exposure! Blooms directly out of obsidian black (4,5,8)
      into seamless full-bleed `Titles/title.png` Crownhaven key art over 0.90s synced to
      `Title - Prismfall.ogg` with a silky 1.00x -> 1.035x Lanczos push-in!
    - Clean footer placed strictly below Crownhaven's golden viaduct arches (y=880..1012).
    """
    t_s = local_f / float(FPS)
    t_norm = local_f / float(max(1, total_f - 1))

    # Silky 1.00x -> 1.035x slow cinema push-in via Lanczos crop
    zoom = 1.0 + 0.035 * ease_out(t_norm)
    cw = W / zoom
    ch = H / zoom
    cx0 = (W - cw) * 0.5
    cy0 = (H - ch) * 0.42  # Slightly anchor upward so golden spire stays majestically framed
    im_z = TITLE_KEYART_IMG.crop((cx0, cy0, cx0 + cw, cy0 + ch)).resize((W, H), Image.LANCZOS)
    bg = np.asarray(im_z, dtype=np.uint8)

    # Smooth 0.90s (27f) bloom directly out of obsidian black right on beat 0!
    if local_f < 27:
        bg = fade_from_black(bg, ease_in_out(local_f / 26.0), bg=(4, 5, 8))

    # Smooth 1.3s (39f) fade out at end
    fo = 1.0
    if local_f >= total_f - 39:
        fo = ease_in_out((total_f - 1 - local_f) / 38.0)
        bg = fade_from_black(bg, fo, bg=(4, 5, 8))

    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    # Hairline (y=880) + ACT I · BEFORE THE ICE BREAKS (y=894) — cleanly below golden viaduct arches!
    sa = ease_in_out((t_s - 1.10) / 0.85) * fo
    if sa > 0.01:
        rw = int(112 * sa)
        dr.line([(W // 2 - rw, 880), (W // 2 + rw, 880)], fill=(214, 222, 240, int(160 * sa)), width=1)
        draw_tracked_text(dr, W // 2, 896, "ACT I \u00b7 BEFORE THE ICE BREAKS", F_SUBTITLE_ACT, (4, 6, 14, int(230 * sa)), tracking=5)
        draw_tracked_text(dr, W // 2, 894, "ACT I \u00b7 BEFORE THE ICE BREAKS", F_SUBTITLE_ACT, (244, 246, 252, int(248 * sa)), tracking=5)

    # PLAYABLE NOW (y=954) + URL (y=990)
    ca = ease_in_out((t_s - 2.15) / 0.80) * fo
    if ca > 0.01:
        draw_tracked_text(dr, W // 2, 956, "PLAYABLE NOW", F_CTA, (4, 6, 14, int(225 * ca)), tracking=9)
        draw_tracked_text(dr, W // 2, 954, "PLAYABLE NOW", F_CTA, (238, 210, 148, int(246 * ca)), tracking=9)
        draw_tracked_text(dr, W // 2, 992, "reuben12358.github.io/prismfall-play", F_URL, (4, 6, 14, int(215 * ca)), tracking=2)
        draw_tracked_text(dr, W // 2, 990, "reuben12358.github.io/prismfall-play", F_URL, (214, 222, 240, int(236 * ca)), tracking=2)

    return np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)


def blend(a: np.ndarray, b: np.ndarray, t: float) -> np.ndarray:
    t = max(0.0, min(1.0, t))
    if t <= 0.0:
        return a
    if t >= 1.0:
        return b
    return (a.astype(np.float32) * (1.0 - t) + b.astype(np.float32) * t).astype(np.uint8)


def fade_from_black(a: np.ndarray, t: float, bg=(4, 5, 8)) -> np.ndarray:
    t = max(0.0, min(1.0, t))
    if t >= 1.0:
        return a
    b = np.full_like(a, bg, dtype=np.float32)
    return (b * (1.0 - t) + a.astype(np.float32) * t).astype(np.uint8)


# ---------------------------------------------------------------------------
# BEAT-LOCKED 95.0 BPM MASTER TIMELINE (ZERO freezes, ZERO duplicates!)
# ---------------------------------------------------------------------------
def build_timeline_plan():
    T = []
    cur = 0

    def add_until(end_s: float, name: str, **kw):
        nonlocal cur
        end_f = int(round(end_s * FPS))
        dur_f = max(1, end_f - cur)
        seg = {"name": name, "s": cur, "e": end_f, "d": dur_f, **kw}
        T.append(seg)
        cur = end_f
        return seg

    def add_frames(dur_f: int, name: str, **kw):
        nonlocal cur
        seg = {"name": name, "s": cur, "e": cur + dur_f, "d": dur_f, **kw}
        T.append(seg)
        cur += dur_f
        return seg

    # ACT A — QUIET COASTAL OPENING (0.00s -> 10.10s | ZERO frame freezes!)
    add_until(3.90, "p01_ferrow_coast", kind="pano", rel="Panoramas/pano_ferrow_coast.png",
              y0=14, y1=102, fade_in=20, whisper=("Velmora  \u00b7  Spring", 18, 98))
    add_until(7.57, "w14_ferrow_glide", kind="wide", clip="w14_ferrow_glide", xfade_prev=12)  # exact 110f!
    add_until(10.10, "p02_saltmere_cliffs", kind="pano", rel="Panoramas/pano_saltmere_cliffs.png",
              y0=12, y1=86, xfade_prev=10)

    # ACT B — THE PULSE BEGINS: SEASONS BREAK & HUM RISES (10.10s -> 24.94s)
    add_until(13.89, "p03_breakwater_orin", kind="pano", rel="Pictures/cg_ch02_saltmere_breakwater_a.png",
              y0=12, y1=12, x0=0, x1=32, xfade_prev=10,
              sub_lines=([
                  "\u201cEverything in Velmora leans on an old balance.",
                  "When it shifts, the small Pok\u00e9mon feel it first.\u201d"
              ], 10, 106))
    add_until(16.42, "t01_tide_stone", kind="tableau", rel="Pictures/pf_stage_ch01_tide_stone_anim.png",
              y0=88, y1=88, anim_fps=8.0)
    add_until(18.95, "w04_frostwick_blizzard", kind="wide", clip="w04_frostwick_blizzard")
    add_until(20.84, "w05_ebbmouth_fog", kind="wide", clip="w05_ebbmouth_fog")
    add_until(22.74, "w06_gossamer_shrine", kind="wide", clip="w06_gossamer_shrine")
    add_until(24.94, "c01_harlan_hum", kind="b2w2", trainer="CHAMPION_HARLAN.png",
              name_lbl="HARLAN", role="VELMORA CHAMPION", accent=(98, 206, 152),
              bg=("pano", "Panoramas/pano_lumen_harbor_night.png"), f0=0, f1=15, side="right",
              quote=["\u201cGround under this city\u2019s", "humming louder than it did", "ten years ago.\u201d"])

    # ACT C — COMPOSER SUSPENSION -> MONOTONIC LUMEN BLACKOUT -> ZAP VAULT CRESCENDO (24.94s -> 35.35s)
    add_until(27.47, "w15_lumen_dusk_glide", kind="wide", clip="w15_lumen_dusk_glide", xfade_prev=8)
    add_until(29.40, "p04_lumen_skyline_blackout", kind="pano", rel="Panoramas/pano_lumen_harbor_night.png",
              y0=96, y1=40, blackout_at=0.60)
    add_until(32.53, "w07_lumen_blackout", kind="wide", clip="w07_lumen_blackout",
              subtitle=("\u201cSomebody\u2019s cutting straight into Plate Vault 952.\u201d", 36, 92))  # exact 94f!
    # Full reveal tilt: opens cleanly on catwalk (y0=102) and tilts smoothly up to full Zap Plate + crown (y1=36)!
    add_until(35.35, "t02_zap_vault_rise", kind="tableau", rel="Pictures/pf_stage_ch04_zap_vault_anim.png",
              y0=102, y1=36, anim_fps=10.0, flash_end=True)

    # ACT D — MASSIVE 95.0 BPM BEAT-LOCKED CLIMAX DROP! (35.35s -> 57.46s)
    b0 = 35.35
    add_until(b0 + 2 * BEAT_S, "c02_rook_parkour", kind="b2w2", trainer="LEADER_ROOK.png",
              name_lbl="ROOK", role="LUMEN CIRCUIT WARDEN", accent=(96, 212, 255),
              bg=("ebdx", "clip07_ebdx_rook"), f0=1, f1=15, side="right")
    add_until(b0 + 4 * BEAT_S, "e04_rook_vs", kind="ebdx_vs", clip="clip07_ebdx_rook", f0=100)
    add_until(b0 + 6 * BEAT_S, "e05_rook_dclaw", kind="ebdx", clip="clip07_ebdx_rook", f0=562, box=(16, 14, 496, 284))
    add_until(b0 + 8 * BEAT_S, "e03_tamsin_vs", kind="ebdx_vs", clip="clip09_ebdx_tamsin", f0=74)
    add_until(b0 + 12 * BEAT_S, "e02_dorian_flame", kind="ebdx", clip="clip08_ebdx_dorian", f0=876, box=(16, 18, 496, 288))

    # RAPID 1-BEAT (0.63s = 19f) ANIMATED B2W2 CAST SHOWCASES — ALL PERSPECTIVE PANORAMAS!
    add_until(b0 + 13 * BEAT_S, "c03_reid", kind="b2w2", trainer="RIVAL_REID.png",
              name_lbl="REID", role="FERROW CIRCUIT RIVAL", accent=(242, 148, 72),
              bg=("pano", "Panoramas/pano_ferrow_coast.png"), f0=10, f1=15, side="left")
    add_until(b0 + 14 * BEAT_S, "c04_tessa", kind="b2w2", trainer="RIVAL_TESSA.png",
              name_lbl="TESSA", role="FIELD INVESTIGATOR", accent=(226, 76, 86),
              bg=("pano", "Panoramas/pano_briarwick_canopy.png"), f0=6, f1=15, side="right")
    add_until(b0 + 15 * BEAT_S, "c05_mila", kind="b2w2", trainer="RIVAL_MILA.png",
              name_lbl="MILA", role="FROSTWICK RIVAL", accent=(130, 214, 178),
              bg=("pano", "Panoramas/pano_rimeholt_fjord.png"), f0=3, f1=14, side="left")
    add_until(b0 + 16 * BEAT_S, "c06_roman", kind="b2w2", trainer="RIVAL_ROMAN.png",
              name_lbl="ROMAN", role="VETERAN CHALLENGER", accent=(148, 170, 228),
              bg=("pano", "Panoramas/pano_saltmere_cliffs.png"), f0=4, f1=15, side="right")
    add_until(b0 + 17 * BEAT_S, "c07_vex", kind="b2w2", trainer="FIXER_VEX.png",
              name_lbl="VEX", role="DIRECTORATE FIXER", accent=(176, 206, 98),
              bg=("pano", "Panoramas/pf_pano_clockwork_depths.png"), f0=1, f1=12, side="left")
    add_until(b0 + 18 * BEAT_S, "c08_ilana", kind="b2w2", trainer="FIXER_ILANA.png",
              name_lbl="ILANA", role="DIRECTORATE FIXER", accent=(168, 196, 232),
              bg=("wide", "w08_vault_standoff"), f0=2, f1=15, side="right")

    # PLATE VAULT 952 CLIMAX + 2v2 TAG BATTLE + 100% FRESH DE-DUPLICATED CLIMAX HAMMER!
    add_until(b0 + 22.5 * BEAT_S, "w08_vault_standoff", kind="wide", clip="w08_vault_standoff")
    add_until(b0 + 25.5 * BEAT_S, "e06_tag_tbolt", kind="ebdx", clip="clip10_ebdx_vault_tag", f0=292, box=(16, 16, 496, 286))
    add_until(b0 + 29.0 * BEAT_S, "e07_tag_flame_ko", kind="ebdx", clip="clip10_ebdx_vault_tag", f0=422, box=(16, 16, 496, 286))

    # 100% zero-overlap final crescendo hammer straight into 57.46s (flux=849 PEAK!)
    add_until(b0 + 30.0 * BEAT_S, "h1_dorian_sonic", kind="ebdx", clip="clip08_ebdx_dorian", f0=954, box=(16, 18, 496, 288))
    add_until(b0 + 31.0 * BEAT_S, "h2_ebdx_blitz", kind="ebdx", clip="clip07_ebdx_rook", f0=507, box=(16, 14, 496, 284))
    add_until(b0 + 32.0 * BEAT_S, "h3_vault_trio_punch", kind="wide_slice", clip="w08_vault_standoff", f0=24,
              punch_box=(140, 34, 500, 236))
    # Tight 2x dramatic punch-in directly onto the overcharging Zap Plate -> blinding white-cyan peak!
    add_until(57.46, "h4_zap_impact", kind="tableau", rel="Pictures/pf_stage_ch04_zap_vault_anim.png",
              y0=46, y1=46, anim_fps=16.0, flash_end=True, tight_crop=(112, 46, 400, 208))

    # ACT E — DEAD CUT TO RAIN & HEARTBREAK (57.46s -> 64.17s)
    add_frames(96, "w09_reid_rain", kind="wide", clip="w09_reid_rain",
               subtitle=("\u201cYou stood in the doorway. That\u2019s all it took.\u201d", 34, 93), fade_out=10)
    add_frames(12, "dark_breath", kind="black")
    add_frames(93, "w10_reid_bench", kind="wide", clip="w10_reid_bench", fade_in=14)

    # ACT F — THE SMILING SAVIOR · SILENT TEXT-FREE KULESHOV · 1.65s SILENCE · COMMERCIAL TITLE!
    add_frames(94, "w11_morning_orin", kind="wide", clip="w11_morning_orin", xfade_prev=10)
    # 4-beat silent text-free Kuleshov callback (clean 15f rhythm, zero edge NPC clipping!)
    add_frames(15, "k1_orin_breakwater", kind="b2w2", trainer="DIRECTOR_ORIN.png",
               name_lbl="", role="", accent=(224, 194, 130),
               bg=("pano", "Pictures/cg_ch02_saltmere_breakwater_a.png"), f0=4, f1=12, side="right",
               text_free=True)
    add_frames(15, "k2_gossamer_raid", kind="wide_slice", clip="w06_gossamer_shrine", f0=50, shutter=2)
    add_frames(15, "k3_zap_theft", kind="tableau", rel="Pictures/pf_stage_ch04_zap_vault_anim.png",
               y0=58, y1=58, anim_fps=12.0, tight_crop=(56, 56, 456, 281))
    add_frames(15, "k4_morning_tessa", kind="wide_slice", clip="w11_morning_orin", f0=74, shutter=2,
               punch_box=(96, 66, 544, 318))
    # THE SINGLE PURE-BLACK SCREEN IN THE ENTIRE TRAILER + 1.65s exact digital-zero silence!
    add_frames(108, "q2_orin_dark", kind="quote",
               lines=["\u201cNo city in Velmora should ever wake up in the dark again.\u201d"],
               attr="ORIN VEY", hold_black_tail=24)
    # Commercial-Grade Seamless Title Finale (240f = 8.00s!)
    add_frames(240, "w12_title_finale", kind="title")

    return T, cur


# ---------------------------------------------------------------------------
# Cohesive Single-Spine Symphonic Master + Sample-Exact SFX (48kHz Stereo)
# ---------------------------------------------------------------------------
def load_audio(path: str, start_s: float = 0.0, dur_s: float = None, lowpass_hz: int = None) -> np.ndarray:
    cmd = ["ffmpeg", "-v", "error"]
    if start_s > 0:
        cmd += ["-ss", f"{start_s:.4f}"]
    cmd += ["-i", path]
    if dur_s is not None:
        cmd += ["-t", f"{dur_s:.4f}"]
    if lowpass_hz:
        cmd += ["-af", f"lowpass=f={lowpass_hz},highpass=f=32"]
    cmd += ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    raw = subprocess.check_output(cmd)
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def load_looped_audio(path: str, dur_s: float, lowpass_hz: int = None) -> np.ndarray:
    base = load_audio(path, 0.0, None, lowpass_hz=lowpass_hz)
    need = int(round(dur_s * SR))
    if len(base) >= need:
        return base[:need]
    out = np.zeros((need, 2), dtype=np.float32)
    xf = min(int(0.5 * SR), len(base) // 4)
    step = len(base) - xf
    pos = 0
    first = True
    while pos < need:
        chunk = base.copy()
        if not first and xf > 0:
            ramp = np.linspace(0.0, 1.0, xf, dtype=np.float32)[:, None]
            chunk[:xf] *= ramp
            end_prev = min(pos + xf, need)
            n_ov = end_prev - pos
            out[pos:end_prev] *= (1.0 - ramp[:n_ov])
        take = min(len(chunk), need - pos)
        out[pos : pos + take] += chunk[:take]
        pos += step
        first = False
    return out


def env_fade(n: int, fi_s: float = 0.0, fo_s: float = 0.0) -> np.ndarray:
    e = np.ones(n, dtype=np.float32)
    fi = min(n, int(round(fi_s * SR)))
    fo = min(n, int(round(fo_s * SR)))
    if fi > 0:
        e[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32) ** 1.3
    if fo > 0:
        e[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32) ** 1.5
    return e[:, None]


def mix_at(master: np.ndarray, clip: np.ndarray, t_s: float, gain_db: float = 0.0, fi_s: float = 0.0, fo_s: float = 0.0):
    s0 = int(round(t_s * SR))
    if s0 >= len(master) or len(clip) == 0:
        return
    take = min(len(clip), len(master) - s0)
    if take <= 0:
        return
    seg = clip[:take] * (10.0 ** (gain_db / 20.0)) * env_fade(take, fi_s, fo_s)
    master[s0 : s0 + take] += seg


def soft_knee_limit(x: np.ndarray, knee: float = 0.68, ceil: float = 0.82) -> np.ndarray:
    ax = np.abs(x)
    over = ax > knee
    if not np.any(over):
        return x
    head = ceil - knee
    out = x.copy()
    out[over] = np.sign(x[over]) * (knee + head * np.tanh((ax[over] - knee) / head))
    return out


def write_wav_16bit(path: str, stereo: np.ndarray):
    import wave
    pcm = (np.clip(stereo, -0.999, 0.999) * 32767.0).astype("<i2")
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def resolve_symphonic_spine_path() -> str:
    cands = sorted(glob.glob(f"{AUDIO_BANK}/BGM/*Unbound*.ogg"))
    if not cands:
        raise FileNotFoundError("Primary symphonic BGM asset not found in audio bank")
    return cands[0]


def build_audio_master(plan: list, total_frames: int, out_wav: str):
    total_s = total_frames / FPS
    by = {s["name"]: s for s in plan}
    t_of = lambda name, off_f=0: (by[name]["s"] + off_f) / FPS

    n_samples = int(round(total_s * SR))
    master = np.zeros((n_samples, 2), dtype=np.float32)

    # 1. ONE CONTINUOUS 95.0 BPM SYMPHONIC SPINE (0.00s -> 57.46s)
    t_rain = t_of("w09_reid_rain")
    spine = load_audio(resolve_symphonic_spine_path(), 10.08, t_rain)
    n_intro = min(len(spine), int(10.1 * SR))
    spine[:n_intro] *= np.linspace(1.75, 1.15, n_intro, dtype=np.float32)[:, None]
    mix_at(master, spine, 0.0, gain_db=-1.0, fi_s=0.90, fo_s=0.04)

    harbor = load_looped_audio(f"{AUDIO_BANK}/BGS/Saltmere Harbor.ogg", 13.8)
    mix_at(master, harbor, 0.0, gain_db=-17.5, fi_s=0.8, fo_s=1.8)

    t_frost = t_of("w04_frostwick_blizzard")
    wind = load_looped_audio(f"{AUDIO_BANK}/BGS/Wind - Isenmar.ogg", t_of("w06_gossamer_shrine") - t_frost + 0.5)
    mix_at(master, wind, t_frost, gain_db=-14.0, fi_s=0.15, fo_s=0.6)

    t_hum0 = t_of("c01_harlan_hum")
    t_drop = t_of("c02_rook_parkour")
    hum_dur = t_drop - t_hum0
    hum = load_looped_audio(f"{AUDIO_BANK}/BGS/Glassfall Bleed.ogg", hum_dur, lowpass_hz=230)
    mix_at(master, hum * np.linspace(0.30, 1.30, len(hum), dtype=np.float32)[:, None], t_hum0, gain_db=-12.5, fi_s=0.6, fo_s=0.12)

    det_click = load_audio(f"{CC0_SE}/PF_SFX_DetonateClick.ogg")
    bell_brk = load_audio(f"{CC0_SE}/PF_Bell_Break.ogg")
    bass_imp = load_audio(f"{CC0_SE}/Void Eat Bass Implosion.ogg")
    vs_sfx = load_audio(f"{CC0_SE}/VS Cutin Lightning.ogg")
    titan_sfx = load_audio(f"{CC0_SE}/PF_SFX_TitanLightning.ogg")
    bflash_sfx = load_audio(f"{CC0_SE}/PF_SFX_BlackFlash.ogg")

    t_sky_blk = t_of("p04_lumen_skyline_blackout", int(by["p04_lumen_skyline_blackout"]["d"] * 0.60))
    mix_at(master, det_click, t_sky_blk, gain_db=-3.0)
    mix_at(master, bass_imp, t_sky_blk, gain_db=-7.5, fo_s=0.35)

    t_snap1 = t_of("w07_lumen_blackout", 26)
    t_snap2 = t_of("w07_lumen_blackout", 39)
    mix_at(master, det_click, t_snap1, gain_db=-4.0)
    mix_at(master, det_click, t_snap2, gain_db=-3.0)
    mix_at(master, bell_brk, t_snap2, gain_db=-8.5, fo_s=0.4)

    rain_blk = load_looped_audio(f"{AUDIO_BANK}/BGS/Rain.ogg", t_drop - t_snap2 + 0.1)
    mix_at(master, rain_blk, t_snap2, gain_db=-14.0, fi_s=0.15, fo_s=0.25)

    mix_at(master, titan_sfx, t_drop, gain_db=-7.5, fo_s=0.5)
    mix_at(master, vs_sfx, t_of("e04_rook_vs", 2), gain_db=-8.5)
    mix_at(master, vs_sfx, t_of("e03_tamsin_vs", 2), gain_db=-8.5)
    mix_at(master, titan_sfx, t_of("w08_vault_standoff", 45), gain_db=-7.5, fo_s=0.45)
    mix_at(master, bflash_sfx, t_of("h4_zap_impact", 2), gain_db=-5.0, fo_s=0.18)

    # 2. DEAD CUT TO COLD RAIN + DOUBLE POKÉ BALL RECALLS
    t_bench = t_of("w10_reid_bench")
    rain_reid = load_looped_audio(f"{AUDIO_BANK}/BGS/Rain.ogg", t_bench - t_rain + 0.7)
    mix_at(master, rain_reid, t_rain, gain_db=-8.5, fi_s=0.06, fo_s=0.9)

    recall_sfx = load_audio(f"{AUDIO_BANK}/SE/Battle recall.ogg")
    mix_at(master, recall_sfx, t_of("w09_reid_rain", 9), gain_db=-2.5)
    mix_at(master, recall_sfx, t_of("w09_reid_rain", 22), gain_db=-2.5)

    # 3. SPARSE SOLO PIANO CODA -> 1.65s EXACT DIGITAL-ZERO SILENCE
    t_title = t_of("w12_title_finale")
    t_sil_start = t_title - 1.65
    piano = load_audio(f"{AUDIO_BANK}/BGM/Ending - Homecoming.ogg", 0.0, max(0.5, t_sil_start - t_bench))
    mix_at(master, piano, t_bench, gain_db=+1.0, fi_s=0.40, fo_s=0.70)

    k_pulse = load_audio(f"{CC0_SE}/Void Eat Bass Implosion.ogg", 0.0, 0.35, lowpass_hz=150)
    for kn in ("k1_orin_breakwater", "k2_gossamer_raid", "k3_zap_theft", "k4_morning_tessa"):
        mix_at(master, k_pulse, t_of(kn, 0), gain_db=-10.5, fi_s=0.01, fo_s=0.22)

    s_sil0 = int(round(t_sil_start * SR))
    s_sil1 = int(round(t_title * SR))
    s_fade = int(round(0.08 * SR))
    if s_sil0 > s_fade:
        master[s_sil0 - s_fade : s_sil0] *= np.linspace(1.0, 0.0, s_fade, dtype=np.float32)[:, None]
    master[s_sil0:s_sil1] = 0.0

    # 4. OFFICIAL TITLE DROP: Title - Prismfall.ogg
    title_dur = total_s - t_title
    title_bgm = load_audio(f"{AUDIO_BANK}/BGM/Title - Prismfall.ogg", 0.0, title_dur)
    mix_at(master, title_bgm, t_title, gain_db=-0.5, fi_s=0.14, fo_s=1.40)

    tmp_raw = "/tmp/pf_audio_v2_pre.wav"
    write_wav_16bit(tmp_raw, soft_knee_limit(master, knee=0.72, ceil=0.85))
    res = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", tmp_raw, "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    i_lufs = -16.0
    for ln in res.stderr.splitlines():
        if "I:" in ln and "LUFS" in ln and "Summary" not in ln:
            parts = ln.strip().split()
            for j, tok in enumerate(parts):
                if tok == "I:" and j + 1 < len(parts):
                    try:
                        i_lufs = float(parts[j + 1])
                    except ValueError:
                        pass
    delta_db = -16.0 - i_lufs
    master = soft_knee_limit(master * (10.0 ** (delta_db / 20.0)), knee=0.68, ceil=0.81)
    master[s_sil0:s_sil1] = 0.0

    write_wav_16bit(out_wav, master)
    print(f"AUDIO V2.1 MASTERED: pre_LUFS={i_lufs:.2f} -> gain={delta_db:+.2f} dB, peak={20*math.log10(float(np.max(np.abs(master)))+1e-9):.2f} dBFS, sil=[{t_sil_start:.2f}s..{t_title:.2f}s] exact_zero={bool(np.all(master[s_sil0:s_sil1]==0))}")
    return t_sil_start, t_title


# ---------------------------------------------------------------------------
# Frame Renderer Dispatch
# ---------------------------------------------------------------------------
def render_segment_frame(seg: dict, local_f: int) -> np.ndarray:
    kind = seg["kind"]
    d = seg["d"]

    if kind == "black":
        return np.full((H, W, 3), (4, 5, 8), dtype=np.uint8)

    if kind == "quote":
        hold_tail = seg.get("hold_black_tail", 0)
        vis_d = d - hold_tail
        if local_f >= vis_d:
            return np.full((H, W, 3), (4, 5, 8), dtype=np.uint8)
        fi = ease_in_out(local_f / 14.0)
        fo = ease_in_out((vis_d - 1 - local_f) / 14.0)
        return render_quote_card(seg["lines"], seg["attr"], min(fi, fo))

    if kind == "pano":
        t = local_f / float(max(1, d - 1))
        arr = render_pano_tilt(
            seg["rel"], t, seg["y0"], seg["y1"],
            x_start=seg.get("x0", 16), x_end=seg.get("x1", 16),
            blackout_at=seg.get("blackout_at"),
        )
        if "whisper" in seg:
            wtxt, ws, we = seg["whisper"]
            if ws <= local_f <= we:
                wa = min(ease_in_out((local_f - ws) / 12.0), ease_in_out((we - local_f) / 14.0))
                arr = composite_location_whisper(arr, wtxt, wa)
        if "sub_lines" in seg:
            lns, ss, se = seg["sub_lines"]
            if ss <= local_f <= se:
                sa = min(ease_in_out((local_f - ss) / 10.0), ease_in_out((se - local_f) / 12.0))
                arr = composite_subtitle(arr, "", sa, lines_override=lns)
        if seg.get("fade_in", 0) > 0 and local_f < seg["fade_in"]:
            arr = fade_from_black(arr, ease_in_out(local_f / float(seg["fade_in"])))
        return arr

    if kind == "tableau":
        return render_stage_tableau(
            seg["rel"], local_f, d, seg["y0"], seg["y1"],
            anim_fps=seg.get("anim_fps", 8.0),
            flash_end=seg.get("flash_end", False),
            tight_crop=seg.get("tight_crop"),
        )

    if kind == "b2w2":
        return render_b2w2_showcase(
            seg["trainer"], seg["name_lbl"], seg["role"], seg["accent"],
            seg["bg"], local_f, d, f_start=seg.get("f0", 0), f_end=seg.get("f1", 15),
            side=seg.get("side", "right"), quote=seg.get("quote"),
            text_free=seg.get("text_free", False),
        )

    if kind == "wide":
        arr = load_wide_frame(seg["clip"], local_f)
        if "subtitle" in seg:
            stxt, ss, se = seg["subtitle"]
            if ss <= local_f <= se:
                sa = min(ease_in_out((local_f - ss) / 8.0), ease_in_out((se - local_f) / 10.0))
                arr = composite_subtitle(arr, stxt, sa)
        if seg.get("fade_in", 0) > 0 and local_f < seg["fade_in"]:
            arr = fade_from_black(arr, ease_in_out(local_f / float(seg["fade_in"])))
        if seg.get("fade_out", 0) > 0 and local_f >= d - seg["fade_out"]:
            arr = fade_from_black(arr, ease_in_out((d - 1 - local_f) / float(seg["fade_out"])))
        return arr

    if kind == "wide_slice":
        shutter = seg.get("shutter", 0)
        if shutter > 0 and local_f >= d - shutter:
            return np.full((H, W, 3), (4, 5, 8), dtype=np.uint8)
        return load_wide_frame(seg["clip"], seg["f0"] + local_f, punch_box=seg.get("punch_box"))

    if kind == "ebdx":
        return load_ebdx_crop(seg["clip"], seg["f0"] + local_f, seg["box"])

    if kind == "ebdx_vs":
        return load_ebdx_vs_widescreen(seg["clip"], seg["f0"] + local_f)

    if kind == "title":
        return render_title_finale(local_f, d)

    raise ValueError(f"Unknown kind: {kind}")


def main():
    os.makedirs(os.path.dirname(OUT_MP4), exist_ok=True)
    os.makedirs(QA_DIR, exist_ok=True)

    plan, total_frames = build_timeline_plan()
    total_s = total_frames / FPS
    print(f"=== BUILDING PRESTIGE BEAT-LOCKED ACT I TRAILER V2.1: {total_frames} frames ({total_s:.2f}s @ {FPS}fps) ===")
    for s in plan:
        print(f"  {s['s']/FPS:5.2f}s - {s['e']/FPS:5.2f}s ({s['d']:3d}f) : {s['name']} [{s['kind']}]")

    wav_path = "/tmp/pf_act1_v2_audio.wav"
    t_sil0, t_sil1 = build_audio_master(plan, total_frames, wav_path)

    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", wav_path,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "256k", "-ar", str(SR),
        "-movflags", "+faststart",
        "-shortest",
        OUT_MP4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    qa_frames = {}
    qa_targets = set()
    for seg in plan:
        mid = (seg["s"] + seg["e"]) // 2
        qa_targets.add(mid)
        if seg["name"] == "p04_lumen_skyline_blackout":
            qa_targets.add(seg["s"] + 12)
            qa_targets.add(seg["e"] - 5)
        elif seg["name"] == "w12_title_finale":
            qa_targets.add(seg["s"] + 28)
            qa_targets.add(seg["s"] + 120)
            qa_targets.add(seg["s"] + 185)

    by = {s["name"]: s for s in plan}
    fullres_targets = {
        "v21_ferrow_pano": by["p01_ferrow_coast"]["s"] + 62,
        "v21_breakwater_sub": by["p03_breakwater_orin"]["s"] + 58,
        "v21_harlan_b2w2": by["c01_harlan_hum"]["s"] + 34,
        "v21_skyline_dead": by["p04_lumen_skyline_blackout"]["e"] - 4,
        "v21_lumen_sub": by["w07_lumen_blackout"]["s"] + 64,
        "v21_zap_vault_top": by["t02_zap_vault_rise"]["e"] - 10,
        "v21_rook_parkour": by["c02_rook_parkour"]["s"] + 20,
        "v21_tessa_b2w2": by["c04_tessa"]["s"] + 12,
        "v21_mila_b2w2": by["c05_mila"]["s"] + 12,
        "v22_h2_ebdx_fresh": by["h2_ebdx_blitz"]["s"] + 9,
        "v21_h3_vault_trio": by["h3_vault_trio_punch"]["s"] + 9,
        "v21_h4_zap_punch": by["h4_zap_impact"]["s"] + 24,
        "v21_k1_orin_silent": by["k1_orin_breakwater"]["s"] + 7,
        "v21_k4_tessa_clean": by["k4_morning_tessa"]["s"] + 7,
        "v21_title_keyart": by["w12_title_finale"]["s"] + 135,
    }
    fullres_rev = {v: k for k, v in fullres_targets.items()}

    prev_tail = {}
    gf = 0
    for idx, seg in enumerate(plan):
        xf = seg.get("xfade_prev", 0)
        prev_seg = plan[idx - 1] if idx > 0 else None
        for lf in range(seg["d"]):
            frame = render_segment_frame(seg, lf)
            if xf > 0 and lf < xf and prev_seg is not None:
                frame = blend(prev_tail[prev_seg["name"]], frame, ease_in_out((lf + 1) / float(xf + 1)))
            if lf == seg["d"] - 1:
                prev_tail[seg["name"]] = frame
            proc.stdin.write(frame.tobytes())
            if gf in qa_targets:
                qa_frames[gf] = (seg["name"], frame.copy())
            if gf in fullres_rev:
                Image.fromarray(frame, "RGB").save(os.path.join(QA_DIR, f"{fullres_rev[gf]}.jpg"), "JPEG", quality=92)
            gf += 1

    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg failed with code {rc}")

    ordered = sorted(qa_frames.items())
    chunk = math.ceil(len(ordered) / 4)
    for si in range(4):
        sub = ordered[si * chunk : (si + 1) * chunk]
        if not sub:
            continue
        cols = 2
        rows = math.ceil(len(sub) / cols)
        tw, th = 560, 315
        sheet = Image.new("RGB", (cols * tw + 12, rows * (th + 22) + 8), (16, 16, 20))
        dr = ImageDraw.Draw(sheet)
        for k, (fnum, (nm, arr)) in enumerate(sub):
            r, c = k // cols, k % cols
            im = Image.fromarray(arr, "RGB").resize((tw, th), Image.LANCZOS)
            x0 = 4 + c * (tw + 4)
            y0 = 4 + r * (th + 22)
            sheet.paste(im, (x0, y0 + 18))
            dr.text((x0 + 4, y0 + 2), f"t={fnum/FPS:5.2f}s (f={fnum:4d}) | {nm}", fill=(240, 240, 240))
        sp = os.path.join(QA_DIR, f"v21_qa_sheet_{si+1}.jpg")
        sheet.save(sp, "JPEG", quality=85)
        print(f"WROTE {sp} ({os.path.getsize(sp)} bytes)")

    print("\n=== FINAL V2.1 MP4 AUDIT ===")
    info = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate,sample_rate,channels", "-of", "compact", OUT_MP4],
        text=True,
    )
    print(info.strip())
    eb = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", OUT_MP4, "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    for ln in eb.stderr.splitlines():
        if any(k in ln for k in ("Integrated loudness:", "I:", "LRA:", "Peak:", "Threshold:")) and "t:" not in ln:
            print(" ", ln.strip())

    raw_mp4 = subprocess.check_output(["ffmpeg", "-v", "error", "-i", OUT_MP4, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"])
    x = np.frombuffer(raw_mp4, dtype=np.float32).reshape(-1, 2)
    clips = int(np.sum(np.abs(x) >= 0.999))
    sil_seg = x[int((t_sil0 + 0.05) * SR) : int((t_sil1 - 0.05) * SR)]
    sil_rms = 20 * math.log10(float(np.sqrt(np.mean(sil_seg ** 2) + 1e-12)))
    print(f"  MP4_CLIPS={clips} | SILENCE_WINDOW({t_sil0:.2f}s..{t_sil1:.2f}s)_RMS={sil_rms:.1f} dBFS")
    for label, a_s, b_s in [
        ("ActA_CoastalOpen", 1.0, 10.0),
        ("ActB_PulseMystery", 10.5, 24.5),
        ("ActC_BlackoutRise", 25.5, 35.0),
        ("ActD_95BPM_Climax", 35.5, 57.2),
        ("ActE_Rain_Recall", 57.7, 60.5),
        ("ActF_Piano_Orin", 61.5, 70.5),
        ("ActF_Silence", t_sil0 + 0.05, t_sil1 - 0.05),
        ("ActF_Title", t_sil1 + 0.5, total_s - 1.5),
    ]:
        seg = x[int(a_s * SR) : int(b_s * SR)]
        rms = 20 * math.log10(float(np.sqrt(np.mean(seg ** 2) + 1e-12)))
        pk = 20 * math.log10(float(np.max(np.abs(seg)) + 1e-12))
        print(f"  {label:18s} ({a_s:4.1f}s..{b_s:4.1f}s): RMS={rms:6.1f} dBFS | Peak={pk:6.1f} dBFS")


if __name__ == "__main__":
    main()
