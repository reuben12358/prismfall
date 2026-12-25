#!/usr/bin/env python3
"""
Pokémon Prismfall — Act I Hype Story Trailer ("Before the Ice Breaks") · v3 B2W2 Edition
Built from first principles on Gen 5 Black/White & Black 2/White 2 hype trailer grammar:
  - ZERO pre-reboot BGM, ZERO Garchomp, ZERO plate CGI, ZERO dry lore lectures!
  - 100% Act-I-relevant Pokémon (Gen 5 starters Pignite/Servine/Dewott, S-tier Fab Four
    Velmoran Regional Forms Kricketune/Drifblim/Seaking/Ledian, and Act I canon aces
    Meloetta/Leavanny/Gyarados/Rotom/Gardevoir/Milotic/Zygarde 10%).
  - Plays into Prismfall's biggest visual strengths:
      1. S-tier Pixel-Art Town Panoramas & Story CG (Ferrow, Saltmere, Briarwick,
         Rimeholt Fjord, Lumen Harbor Night w/ blackout, Crownhaven, Breakwater CG)
      2. Brand-new native 640x360 widescreen gym & town captures (Saltmere, Briarwick,
         Playhouse, Loomhouse, Tessa POV Shrine, Tidelock Pool, Circuit Gym)
      3. S-tier Desolation Dialogue Portraits paired with razor-sharp verbatim Act I lines
      4. S-tier EBDX VS Cut-Ins & 16-frame B2W2 Animated Trainers + Protagonist Trio
      5. 100% HUD-free Act-I-legal EBDX battle action (zero textboxes, zero Garchomp)
      6. Seamless commercial Titles/title.png finale
  - Full Pokémon-authentic soundtrack + 35+ real game SFX & Pokémon cries with active
    music ducking, mastered to -13.5 LUFS, 2-stage clean MP4 mux (44.1kHz AAC-LC 192k,
    extradata_size=2, pts=0.000, -brand mp42, +faststart) for universal audio playback!

Output: media/prismfall_act1_trailer.mp4 (1920x1080 @ 30.000fps)
"""
import glob
import math
import os
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FPS = 30
W, H = 1920, 1080
SR = 44100  # 44.1 kHz standard universal AAC-LC compatibility (2-byte AudioSpecificConfig)

WIDE_V3 = "/tmp/pf_wide_v3"
WIDE_V2 = "/tmp/pf_wide_clips"
EBDX_V3 = "/tmp/pf_ebdx_v3"
GFX_ROOT = "/home/antigravity/pf_engine_run/game/Graphics"
AUDIO_GAME = "/home/antigravity/pf_engine_run/game/Audio"
AUDIO_BANK = "/tmp/pf_audio_bank/Audio"
CC0_SE = "/home/antigravity/reuben12358/prismfall/audio/gemini_cc0/SE"
OUT_MP4 = "/home/antigravity/reuben12358/prismfall/media/prismfall_act1_trailer.mp4"
QA_DIR = "/tmp/pf_trailer_v3_qa"

SERIF_REG = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
SERIF_BOLD = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SANS_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def ease_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1.0 - (1.0 - t) ** 3


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


F_HERO_BIG = load_font(SANS_BOLD, 74)
F_HERO_MED = load_font(SANS_BOLD, 46)
F_KICKER = load_font(SANS_BOLD, 24)
F_TYPE = load_font(SANS_BOLD, 22)
F_SPEAKER = load_font(SANS_BOLD, 28)
F_DIALOG = load_font(SERIF_BOLD, 38)
F_DIALOG_SM = load_font(SERIF_BOLD, 34)
F_QUOTE = load_font(SERIF_BOLD, 50)
F_ATTR = load_font(SANS_BOLD, 24)
F_WHISPER = load_font(SANS_BOLD, 28)
F_SUB_ACT = load_font(SERIF_BOLD, 32)
F_CTA = load_font(SANS_BOLD, 24)
F_URL = load_font(SANS_BOLD, 27)


# ---------------------------------------------------------------------------
# Reusable Masks & Commercial Title Key Art
# ---------------------------------------------------------------------------
def make_vignette(strength: float = 0.18) -> np.ndarray:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W * 0.5) / (W * 0.5)
    ny = (yy - H * 0.5) / (H * 0.5)
    r2 = nx * nx + ny * ny
    vig = 1.0 - strength * np.clip((r2 - 0.55) / 1.15, 0.0, 1.0) ** 1.6
    return vig[:, :, None]


VIG_SOFT = make_vignette(0.18)
VIG_BATTLE = make_vignette(0.11)


def build_seamless_title_keyart() -> Image.Image:
    src = Image.open(f"{GFX_ROOT}/Titles/title.png").convert("RGB")
    fg = src.resize((1440, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.1, percent=70, threshold=3))
    fg_arr = np.asarray(fg, dtype=np.float32)

    l_strip = Image.fromarray(np.clip(fg_arr[:, 6:26, :].mean(axis=1, keepdims=True), 0, 255).astype(np.uint8).repeat(24, axis=1), "RGB")
    r_strip = Image.fromarray(np.clip(fg_arr[:, 1414:1434, :].mean(axis=1, keepdims=True), 0, 255).astype(np.uint8).repeat(24, axis=1), "RGB")
    l_prof = np.asarray(l_strip.filter(ImageFilter.GaussianBlur(30)), dtype=np.float32)[:, 12:13, :]
    r_prof = np.asarray(r_strip.filter(ImageFilter.GaussianBlur(30)), dtype=np.float32)[:, 12:13, :]

    # Keep twilight navy edge luminance matched to title.png sky (zero dark pillarbox bars!)
    twilight = np.array([12.0, 18.0, 36.0], dtype=np.float32)[None, None, :]
    out = np.empty((H, W, 3), dtype=np.float32)
    ramp_l = (np.linspace(0.0, 1.0, 240, dtype=np.float32) ** 1.15)[None, :, None]
    ramp_r = (np.linspace(1.0, 0.0, 240, dtype=np.float32) ** 1.15)[None, :, None]
    out[:, 0:240, :] = twilight * (0.28 * (1.0 - ramp_l)) + l_prof * (1.0 - 0.28 * (1.0 - ramp_l))
    out[:, 1680:1920, :] = twilight * (0.28 * (1.0 - ramp_r)) + r_prof * (1.0 - 0.28 * (1.0 - ramp_r))

    fw = 120
    out[:, 240:1680, :] = fg_arr
    fl = (np.linspace(0.0, 1.0, fw, dtype=np.float32) ** 1.25)[None, :, None]
    fr = (np.linspace(1.0, 0.0, fw, dtype=np.float32) ** 1.25)[None, :, None]
    out[:, 240 : 240 + fw, :] = l_prof * (1.0 - fl) + fg_arr[:, :fw, :] * fl
    out[:, 1680 - fw : 1680, :] = r_prof * (1.0 - fr) + fg_arr[:, -fw:, :] * fr

    rng = np.random.RandomState(42)
    for _ in range(48):
        sx = int(rng.choice([rng.randint(18, 232), rng.randint(1688, 1902)]))
        sy = int(rng.randint(24, 520))
        b = float(rng.uniform(115, 200))
        out[sy : sy + 2, sx : sx + 2, :] = np.clip(out[sy : sy + 2, sx : sx + 2, :] + np.array([b * 0.85, b * 0.92, b]), 0, 255)

    yy = np.arange(H, dtype=np.float32)[:, None, None]
    bot = np.clip((yy - 825.0) / 100.0, 0.0, 1.0) ** 1.35 * 0.88
    out = out * (1.0 - bot) + np.array([4.0, 6.0, 12.0], dtype=np.float32) * bot
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


TITLE_KEYART_IMG = build_seamless_title_keyart()

# ---------------------------------------------------------------------------
# Caches & Asset Loaders
# ---------------------------------------------------------------------------
_CLIP_CACHE = {}
_IMG_CACHE = {}
_BG_CACHE = {}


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


def load_clip_frame(root: str, clip_name: str, idx: int, vig: np.ndarray = VIG_SOFT, crop_box: tuple = None) -> np.ndarray:
    fs = list_frames(os.path.join(root, clip_name))
    p = fs[max(0, min(len(fs) - 1, idx))]
    im = Image.open(p).convert("RGB")
    if crop_box is not None:
        im = im.crop(crop_box)
    im = im.resize((W, H), Image.NEAREST)
    arr = np.asarray(im, dtype=np.float32) * vig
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
    fs = list_frames(os.path.join(EBDX_V3, clip_name))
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
    out640[y0:y1, 0:256, :] = np.asarray(Image.fromarray(src[y0:y1, 0:192, :], "RGB").resize((256, bh), Image.BICUBIC), dtype=np.uint8)
    out640[y0:y1, 404:640, :] = np.asarray(Image.fromarray(src[y0:y1, 340:512, :], "RGB").resize((236, bh), Image.BICUBIC), dtype=np.uint8)
    out640[28:162, :, :] = _extend_band_wings(src[28:162, :, :], bright_side="right")
    out640[197:331, :, :] = _extend_band_wings(src[197:331, :, :], bright_side="left")
    up = Image.fromarray(out640, "RGB").resize((W, H), Image.NEAREST)
    return np.clip(np.asarray(up, dtype=np.float32) * VIG_BATTLE, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------------------
# VISUAL GRAMMAR 1: S-Tier Pixel-Art Town Panoramas + Monotonic Blackout
# ---------------------------------------------------------------------------
def _apply_monotonic_skyline_blackout(src_arr: np.ndarray, dt: float) -> np.ndarray:
    sh, sw, _ = src_arr.shape
    yy = np.arange(sh, dtype=np.float32)[:, None]
    city_mask = np.clip((yy - 110.0) / 45.0, 0.0, 1.0)[:, :, None]
    L = 0.299 * src_arr[:, :, 0] + 0.587 * src_arr[:, :, 1] + 0.114 * src_arr[:, :, 2]

    if dt < 0.08:
        emissive = np.clip((L - 72.0) / 60.0, 0.0, 1.0)[:, :, None] * city_mask
        surge = np.array([180.0, 234.0, 255.0], dtype=np.float32)[None, None, :]
        return src_arr * (1.0 - 0.68 * emissive) + surge * (0.68 * emissive)

    L_dead = 11.0 + 18.0 * np.tanh(L / 75.0)
    scale = (L_dead / np.maximum(L, 1.0))[:, :, None]
    gray = L[:, :, None]
    desat = src_arr * 0.24 + gray * 0.76
    city_dead = desat * scale * np.array([0.78, 0.86, 1.16], dtype=np.float32)[None, None, :]

    if dt < 0.14:
        return (src_arr * 0.86) * (1.0 - city_mask) + (src_arr * 0.48 + city_dead * 0.52) * city_mask

    out = (src_arr * 0.76) * (1.0 - city_mask) + city_dead * city_mask
    for bx, by in ((254, 132), (156, 174), (378, 218)):
        if 0 <= by < sh - 2 and 0 <= bx < sw - 2:
            out[by : by + 2, bx : bx + 2, :] = np.array([220.0, 44.0, 50.0], dtype=np.float32)
    return out


def render_pano_tilt(rel_path: str, t: float, y_start: int, y_end: int, x_start: int = 16, x_end: int = 16,
                     blackout_at: float = None) -> np.ndarray:
    im = load_cached_img(f"{GFX_ROOT}/{rel_path}", "RGB")
    src_arr = np.asarray(im, dtype=np.float32)
    if blackout_at is not None and t >= blackout_at:
        src_arr = _apply_monotonic_skyline_blackout(src_arr, t - blackout_at)
    et = ease_in_out(t)
    x0 = max(0, min(512 - 480, int(round((x_start + (x_end - x_start) * et) / 2.0)) * 2))
    y0 = max(0, min(384 - 270, int(round((y_start + (y_end - y_start) * et) / 2.0)) * 2))
    crop = Image.fromarray(np.clip(src_arr, 0, 255).astype(np.uint8), "RGB").crop((x0, y0, x0 + 480, y0 + 270))
    arr = np.asarray(crop.resize((W, H), Image.NEAREST), dtype=np.float32) * VIG_SOFT
    return np.clip(arr, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------------------
# VISUAL GRAMMAR 2: Desolation Portrait + Punchy RPG Dialogue Overlay (S-TIER!)
# ---------------------------------------------------------------------------
def composite_portrait_dialogue(frame: np.ndarray, portrait_fn: str, speaker: str, lines: list,
                                accent_rgb: tuple, alpha: float, side: str = "left") -> np.ndarray:
    if alpha <= 0.01:
        return frame
    base = Image.fromarray(frame, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    # Sleek translucent obsidian glass bar along lower edge (y=792..1030)
    bar_x0, bar_y0, bar_x1, bar_y1 = 110, 796, W - 110, 1024
    a_bg = int(round(218 * alpha))
    a_fg = int(round(250 * alpha))
    a_acc = int(round(235 * alpha))

    dr.rounded_rectangle([bar_x0, bar_y0, bar_x1, bar_y1], radius=16, fill=(8, 11, 20, a_bg),
                         outline=(*accent_rgb, int(190 * alpha)), width=3)
    # Top accent glow bar
    dr.rectangle([bar_x0 + 18, bar_y0, bar_x1 - 18, bar_y0 + 4], fill=(*accent_rgb, a_acc))

    # Crisp 2x Desolation portrait (96x96 -> 192x192 nearest-neighbor!) seated cleanly in frame
    p_path = f"{GFX_ROOT}/Portraits/{portrait_fn}"
    port = load_cached_img(p_path, "RGBA").resize((192, 192), Image.NEAREST)
    # Apply fade alpha to portrait
    if alpha < 0.99:
        pa = port.split()[3].point(lambda v: int(v * alpha))
        port = port.copy()
        port.putalpha(pa)

    px = bar_x0 + 22 if side == "left" else bar_x1 - 214
    py = bar_y0 + 18
    # Soft parchment-tinted dark portrait well so pale hair & outlines pop sharply
    dr.rounded_rectangle([px - 4, py - 4, px + 196, py + 196], radius=10,
                         fill=(22, 26, 38, int(235 * alpha)), outline=(*accent_rgb, a_acc), width=2)
    ov.alpha_composite(port, (px, py))

    tx = (px + 226) if side == "left" else (bar_x0 + 40)
    # Speaker nameplate badge
    sb = dr.textbbox((0, 0), speaker, font=F_SPEAKER)
    sw = sb[2] - sb[0]
    dr.rounded_rectangle([tx, bar_y0 + 22, tx + sw + 34, bar_y0 + 64], radius=8,
                         fill=(*accent_rgb, int(225 * alpha)))
    dr.text((tx + 17, bar_y0 + 28), speaker, font=F_SPEAKER, fill=(8, 10, 16, a_fg))

    # Dialogue text (1 or 2 crisp verbatim lines!)
    font = F_DIALOG if len(lines) == 1 else F_DIALOG_SM
    ty0 = bar_y0 + (98 if len(lines) == 1 else 84)
    lh = 52
    for i, ln in enumerate(lines):
        dr.text((tx + 2, ty0 + i * lh + 2), ln, font=font, fill=(3, 5, 10, int(220 * alpha)))
        dr.text((tx, ty0 + i * lh), ln, font=font, fill=(246, 244, 238, a_fg))

    return np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)


# ---------------------------------------------------------------------------
# VISUAL GRAMMAR 3: B2W2 Kinetic Velmoran Regional Form Reveal!
# ---------------------------------------------------------------------------
def get_blurred_pano(rel_path: str, tint_rgb: tuple, dark: float = 0.34) -> np.ndarray:
    key = (rel_path, tint_rgb, dark)
    if key not in _BG_CACHE:
        im = load_cached_img(f"{GFX_ROOT}/{rel_path}", "RGB").crop((16, 42, 496, 312)).resize((W, H), Image.BICUBIC)
        im = im.filter(ImageFilter.GaussianBlur(10))
        arr = np.asarray(im, dtype=np.float32) * dark
        tint = np.array(tint_rgb, dtype=np.float32)[None, None, :]
        arr = arr * 0.68 + tint * 0.32
        arr *= make_vignette(0.35)
        _BG_CACHE[key] = np.clip(arr, 0, 255).astype(np.uint8)
    return _BG_CACHE[key]


def render_regional_form_card(species_png: str, title: str, types: list, type_colors: list,
                              accent_rgb: tuple, bg_pano: str, local_f: int, total_f: int,
                              side: str = "right") -> np.ndarray:
    bg = get_blurred_pano(bg_pano, tuple(c * 0.28 for c in accent_rgb), dark=0.38).copy()
    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    # Kinetic B2W2 diagonal slash band + moving speed streaks!
    t = local_f / float(max(1, total_f - 1))
    ent = ease_out(local_f / 6.0)
    if side == "right":
        poly = [(int(860 - 60 * ent), 0), (W, 0), (W, H), (int(660 - 60 * ent), H)]
    else:
        poly = [(0, 0), (int(1120 + 60 * ent), 0), (int(920 + 60 * ent), H), (0, H)]
    dr.polygon(poly, fill=(*accent_rgb, 62))
    # Crisp bright slash border
    if side == "right":
        dr.line([(int(860 - 60 * ent), 0), (int(660 - 60 * ent), H)], fill=(*accent_rgb, 235), width=6)
    else:
        dr.line([(int(1120 + 60 * ent), 0), (int(920 + 60 * ent), H)], fill=(*accent_rgb, 235), width=6)

    # Horizontal anime speedlines across the band
    for si in range(9):
        sy_line = 90 + si * 110
        offset = int((local_f * (28 + (si % 3) * 14) + si * 170) % 1400)
        x_a = (840 + offset) % W if side == "right" else (W - ((offset + 200) % W))
        dr.line([(x_a - 220, sy_line), (x_a + 180, sy_line)], fill=(255, 255, 255, 42), width=3)

    # Load 160x160 Velmoran Regional Form at razor-sharp 4x (640x640)!
    sp_raw = load_cached_img(f"{GFX_ROOT}/Pokemon/Front/{species_png}", "RGBA")
    scale_mult = 4 if sp_raw.width >= 140 else 6
    sp_w, sp_h = sp_raw.width * scale_mult, sp_raw.height * scale_mult
    sp = sp_raw.resize((sp_w, sp_h), Image.NEAREST)

    bob = int(round(math.sin(t * math.pi * 2.0) * 10))
    slide = int(round((1.0 - ent) * (90 if side == "right" else -90)))
    sx = (1050 if side == "right" else 200) + slide + (640 - sp_w) // 2
    sy = 210 + bob + (640 - sp_h) // 2

    # Crisp silhouette rim glow
    rim_a = sp.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda p: int(p * 0.48))
    rim = Image.new("RGBA", sp.size, (*accent_rgb, 255))
    rim.putalpha(rim_a)
    ov.alpha_composite(rim, (sx, sy))
    ov.alpha_composite(sp, (sx, sy))

    # Crisp B2W2 hype typography on opposite side
    tx = 160 if side == "right" else 1080
    ty = 340
    ta = ease_out(local_f / 4.0)
    # Kicker pill: VELMORAN FORM
    dr.rounded_rectangle([tx, ty - 54, tx + 296, ty - 14], radius=6, fill=(*accent_rgb, int(235 * ta)))
    dr.text((tx + 16, ty - 48), "VELMORAN FORM", font=F_KICKER, fill=(8, 10, 16, int(250 * ta)))
    # Species bold name
    dr.text((tx + 3, ty + 4), title, font=F_HERO_BIG, fill=(4, 6, 12, int(230 * ta)))
    dr.text((tx, ty), title, font=F_HERO_BIG, fill=(250, 248, 242, int(252 * ta)))
    # Dual Type Badges
    bx = tx
    by = ty + 106
    for tname, tcol in zip(types, type_colors):
        tb = dr.textbbox((0, 0), tname, font=F_TYPE)
        tw = (tb[2] - tb[0]) + 42
        dr.rounded_rectangle([bx, by, bx + tw, by + 44], radius=8, fill=(*tcol, int(235 * ta)),
                             outline=(255, 255, 255, int(190 * ta)), width=2)
        dr.text((bx + 21, by + 9), tname, font=F_TYPE, fill=(255, 255, 255, int(250 * ta)))
        bx += tw + 16

    # Brief white-flash pop on frame 0..2 for kinetic B2W2 punch
    out = np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.float32)
    if local_f < 3:
        ft = (3 - local_f) / 3.0 * 0.35
        out = out * (1.0 - ft) + 255.0 * ft
    return np.clip(out, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------------------
# VISUAL GRAMMAR 4: Kinetic B2W2 Character / Champion / Hero Trio Showcase
# ---------------------------------------------------------------------------
def render_harlan_zygarde_hook(local_f: int, total_f: int) -> np.ndarray:
    """
    Cold Hook (B2W2 N-in-the-fog mystery energy!):
    Dark luminous Lumen night horizon + crisp 6x Zygarde 10% (emerald glow!)
    + S-tier Harlan Desolation portrait + verbatim underground-hum warning.
    """
    t = local_f / float(max(1, total_f - 1))
    bg = render_pano_tilt("Panoramas/pano_lumen_harbor_night.png", t * 0.45, 58, 36)
    # Darken slightly for emerald mystery mood
    bg = np.clip(bg.astype(np.float32) * 0.48, 0, 255).astype(np.uint8)
    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    # Zygarde 10% (96x96 -> 576x576 integer 6x nearest-neighbor!) emerging from shadow
    zyg = load_cached_img(f"{GFX_ROOT}/Pokemon/Front/ZYGARDE_1.png", "RGBA").resize((576, 576), Image.NEAREST)
    ent = ease_out(local_f / 22.0)
    zx = int(680 + (1.0 - ent) * 40)
    zy = 135

    # Emerald hexagon energy pulse mid-shot (f=42..64)
    pulse = max(0.0, math.sin(max(0.0, min(1.0, (local_f - 36) / 26.0)) * math.pi))
    rim_a = zyg.split()[3].filter(ImageFilter.GaussianBlur(18)).point(lambda p: int(p * (0.35 + 0.50 * pulse)))
    rim = Image.new("RGBA", zyg.size, (72, 245, 162, 255))
    rim.putalpha(rim_a)
    ov.alpha_composite(rim, (zx, zy))
    ov.alpha_composite(zyg, (zx, zy))

    # Subtle glowing emerald hex rings expanding behind Zygarde on pulse
    if pulse > 0.05:
        rad = int(170 + (1.0 - pulse) * 180)
        cx, cy = zx + 290, zy + 290
        pts = [(cx + int(rad * math.cos(a)), cy + int(rad * math.sin(a))) for a in [k * math.pi / 3.0 for k in range(6)]]
        dr.polygon(pts, outline=(96, 255, 180, int(185 * pulse)), width=4)

    arr = np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)
    # S-tier Harlan portrait dialogue bar!
    da = min(ease_out((local_f - 8) / 10.0), ease_out((total_f - 1 - local_f) / 10.0))
    arr = composite_portrait_dialogue(
        arr, "HARLAN.png", "CHAMPION HARLAN",
        ["\u201cGround under this city\u2019s humming louder than it did ten years ago.\u201d"],
        (82, 224, 156), da, side="left",
    )
    if local_f < 14:
        arr = fade_from_black(arr, ease_in_out(local_f / 14.0))
    return arr


def render_title_hook_slam(local_f: int, total_f: int) -> np.ndarray:
    """Early punchy B2W2 title sting over Crownhaven Horizon with dark cinema scrim + drop shadows."""
    t = local_f / float(max(1, total_f - 1))
    bg = render_pano_tilt("Panoramas/pano_crownhaven_horizon.png", t, 30, 88)
    bg = np.clip(bg.astype(np.float32) * 0.50, 0, 255).astype(np.uint8)
    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    a = min(ease_out(local_f / 6.0), ease_out((total_f - 1 - local_f) / 8.0))
    # Soft dark horizontal cinema scrim so gold kicker & subtitle pop sharply over bright clouds
    dr.rectangle([0, 326, W, 650], fill=(6, 9, 18, int(156 * a)))
    dr.line([(0, 326), (W, 326)], fill=(120, 210, 255, int(120 * a)), width=2)
    dr.line([(0, 650), (W, 650)], fill=(242, 210, 140, int(120 * a)), width=2)

    draw_tracked_text(dr, W // 2, 372, "SEVEN KINGDOMS  \u00b7  EIGHTEEN GYMS", F_KICKER, (4, 6, 12, int(235 * a)), tracking=8)
    draw_tracked_text(dr, W // 2, 369, "SEVEN KINGDOMS  \u00b7  EIGHTEEN GYMS", F_KICKER, (248, 220, 152, int(252 * a)), tracking=8)
    draw_tracked_text(dr, W // 2, 434, "POK\u00c9MON PRISMFALL", F_HERO_BIG, (4, 6, 12, int(240 * a)), tracking=6)
    draw_tracked_text(dr, W // 2, 430, "POK\u00c9MON PRISMFALL", F_HERO_BIG, (252, 250, 246, int(255 * a)), tracking=6)
    rw = int(280 * ease_out(local_f / 10.0))
    dr.line([(W // 2 - rw, 534), (W // 2 + rw, 534)], fill=(120, 224, 255, int(240 * a)), width=3)
    draw_tracked_text(dr, W // 2, 562, "ONE FESTIVAL OF CHAMPIONS", F_HERO_MED, (4, 6, 12, int(235 * a)), tracking=5)
    draw_tracked_text(dr, W // 2, 558, "ONE FESTIVAL OF CHAMPIONS", F_HERO_MED, (240, 246, 255, int(248 * a)), tracking=5)

    out = np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.float32)
    if local_f < 4:
        ft = (4 - local_f) / 4.0 * 0.55
        out = out * (1.0 - ft) + 255.0 * ft
    return np.clip(out, 0, 255).astype(np.uint8)


def render_protagonist_trio_showcase(local_f: int, total_f: int) -> np.ndarray:
    """Shows off our locked playable protagonists (PLAYER_A, PLAYER_C, PLAYER_F) with clean header clearance!"""
    bg = get_blurred_pano("Panoramas/pano_ferrow_coast.png", (42, 74, 118), dark=0.42).copy()
    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    # Diagonal adventure band lowered cleanly below headline (y=188..146 at top!)
    dr.polygon([(0, 196), (W, 148), (W, 910), (0, 968)], fill=(12, 20, 36, 140))
    dr.line([(0, 196), (W, 148)], fill=(116, 214, 255, 225), width=4)
    dr.line([(0, 968), (W, 910)], fill=(246, 206, 126, 225), width=4)

    t = local_f / float(max(1, total_f - 1))
    ent = ease_out(local_f / 10.0)
    trio = [
        ("PLAYER_C.png", 260, -28, 0.62, (118, 228, 220), 92),
        ("PLAYER_A.png", 680, 0, 0.38, (130, 216, 255), 54),
        ("PLAYER_F.png", 1100, 28, 0.62, (246, 196, 124), 92),
    ]
    for fn, bx, dx, rim_str, rim_col, wash_a in trio:
        sh = load_cached_img(f"{GFX_ROOT}/Trainers/{fn}", "RGBA")
        nf = max(1, sh.width // sh.height)
        fidx = min(nf - 1, int(round(t * (nf - 1))))
        sp = sh.crop((fidx * sh.height, 0, (fidx + 1) * sh.height, sh.height)).resize((560, 560), Image.NEAREST)
        x = int(bx + dx * (1.0 - ent))
        y = 252
        wash = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(wash).ellipse([x + 30, y + 20, x + 530, y + 540], fill=(*rim_col, wash_a))
        ov = Image.alpha_composite(ov, wash.filter(ImageFilter.GaussianBlur(68)))
        rim_a = sp.split()[3].filter(ImageFilter.GaussianBlur(15)).point(lambda p, s=rim_str: int(p * s))
        rim = Image.new("RGBA", sp.size, (*rim_col, 255))
        rim.putalpha(rim_a)
        ov.alpha_composite(rim, (x, y))
        ov.alpha_composite(sp, (x, y))

    # Crisp headline cleanly ABOVE the diagonal band at y=58 (ZERO line intersection!)
    dr = ImageDraw.Draw(ov)
    a = ease_out(local_f / 8.0)
    draw_tracked_text(dr, W // 2, 62, "CHOOSE YOUR HERO  \u00b7  START THE CIRCUIT", F_HERO_MED, (4, 6, 12, int(235 * a)), tracking=6)
    draw_tracked_text(dr, W // 2, 58, "CHOOSE YOUR HERO  \u00b7  START THE CIRCUIT", F_HERO_MED, (250, 248, 242, int(252 * a)), tracking=6)
    return np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)


def render_hero_throw_clash(local_f: int, total_f: int) -> np.ndarray:
    """100% HUD-free B2W2 battle throw: PLAYER_A_back 5-frame Poké Ball throw vs roaring Gyarados!"""
    bg = get_blurred_pano("Panoramas/pano_saltmere_cliffs.png", (32, 82, 142), dark=0.45).copy()
    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    t = local_f / float(max(1, total_f - 1))
    # Dynamic diagonal split clash arena
    dr.polygon([(0, 440), (W, 180), (W, H), (0, H)], fill=(12, 24, 48, 148))
    dr.line([(0, 440), (W, 180)], fill=(116, 224, 255, 240), width=6)
    for si in range(8):
        y_ln = 160 + si * 110
        ox = int((local_f * 42 + si * 210) % 2100) - 200
        dr.line([(ox, y_ln), (ox + 340, y_ln - 48)], fill=(255, 255, 255, 48), width=3)

    # Opposing roaring Gyarados upper-right (6x crisp!)
    gyar = load_cached_img(f"{GFX_ROOT}/Pokemon/Front/GYARADOS.png", "RGBA").resize((576, 576), Image.NEAREST)
    gx = int(1090 - ease_out(local_f / 10.0) * 45)
    gy = 85 + int(math.sin(t * math.pi * 2.0) * 10)
    g_rim = Image.new("RGBA", gyar.size, (82, 188, 255, 255))
    g_rim.putalpha(gyar.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda p: int(p * 0.48)))
    ov.alpha_composite(g_rim, (gx, gy))
    ov.alpha_composite(gyar, (gx, gy))

    # PLAYER_A_back 5-frame Poké Ball throw bottom-left (4x = 640x640, full head/torso/arm!)
    bk = load_cached_img(f"{GFX_ROOT}/Trainers/PLAYER_A_back.png", "RGBA")
    fidx = min(4, int(t * 5.2))
    sp = bk.crop((fidx * 160, 0, (fidx + 1) * 160, 160)).resize((640, 640), Image.NEAREST)
    px = int(150 + ease_out(local_f / 10.0) * 45)
    py = H - 640
    p_rim = Image.new("RGBA", sp.size, (255, 224, 128, 255))
    p_rim.putalpha(sp.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda p: int(p * 0.42)))
    ov.alpha_composite(p_rim, (px, py))
    ov.alpha_composite(sp, (px, py))

    out = np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.float32)
    if local_f < 3:
        ft = (3 - local_f) / 3.0 * 0.4
        out = out * (1.0 - ft) + 255.0 * ft
    return np.clip(out, 0, 255).astype(np.uint8)


def render_dual_tag_throw(local_f: int, total_f: int) -> np.ndarray:
    """100% HUD-free B2W2 Back-to-Back 2v2 Tag Throw: PLAYER_A_back + LEADER_ROOK_back synchronized!"""
    bg = get_blurred_pano("Panoramas/pano_lumen_harbor_night.png", (30, 86, 132), dark=0.38).copy()
    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    t = local_f / float(max(1, total_f - 1))
    ent = ease_out(local_f / 8.0)
    # High-voltage cyan-gold diagonal tag slash (generous ~55px clearance below banner!)
    dr.polygon([(0, 224), (W, 148), (W, H), (0, H)], fill=(12, 26, 46, 140))
    dr.line([(0, 224), (W, 148)], fill=(92, 228, 255, 245), width=6)
    for si in range(9):
        y_ln = 180 + si * 98
        ox = int((local_f * 54 + si * 190) % 2100) - 200
        dr.line([(ox, y_ln), (ox + 380, y_ln - 28)], fill=(120, 232, 255, 65), width=4)

    # Synchronized 5-frame throws side-by-side (ZERO decapitation, ZERO HP boxes!)
    fidx = min(4, int(t * 5.2))
    p_sh = load_cached_img(f"{GFX_ROOT}/Trainers/PLAYER_A_back.png", "RGBA")
    r_sh = load_cached_img(f"{GFX_ROOT}/Trainers/LEADER_ROOK_back.png", "RGBA")
    p_sp = p_sh.crop((fidx * 160, 0, (fidx + 1) * 160, 160)).resize((640, 640), Image.NEAREST)
    r_sp = r_sh.crop((fidx * 160, 0, (fidx + 1) * 160, 160)).resize((640, 640), Image.NEAREST)

    for sp, bx, dx, col in ((p_sp, 290, -50, (255, 212, 108)), (r_sp, 980, 50, (86, 224, 255))):
        x = int(bx + dx * (1.0 - ent))
        y = H - 640
        rim = Image.new("RGBA", sp.size, (*col, 255))
        rim.putalpha(sp.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda p: int(p * 0.50)))
        ov.alpha_composite(rim, (x, y))
        ov.alpha_composite(sp, (x, y))

    draw_tracked_text(dr, W // 2, 52, "2v2 PARTNER TAG BATTLE", F_HERO_MED, (4, 6, 12, int(235 * ent)), tracking=8)
    draw_tracked_text(dr, W // 2, 48, "2v2 PARTNER TAG BATTLE", F_HERO_MED, (124, 232, 255, int(252 * ent)), tracking=8)

    out = np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.float32)
    if local_f < 3:
        ft = (3 - local_f) / 3.0 * 0.45
        out = out * (1.0 - ft) + 255.0 * ft
    return np.clip(out, 0, 255).astype(np.uint8)


def render_dual_fixers_stage(local_f: int, total_f: int) -> np.ndarray:
    """100% HUD-free Dual Antagonist Reveal: FIXER_ILANA + FIXER_VEX animated side-by-side!"""
    bg = get_blurred_pano("Panoramas/pano_lumen_harbor_night.png", (52, 40, 88), dark=0.36).copy()
    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    t = local_f / float(max(1, total_f - 1))
    ent = ease_out(local_f / 7.0)
    dr.polygon([(0, 120), (W, 200), (W, 920), (0, 840)], fill=(18, 16, 34, 155))
    dr.line([(0, 120), (W, 200)], fill=(184, 216, 94, 235), width=5)
    dr.line([(0, 840), (W, 920)], fill=(176, 198, 248, 235), width=5)

    for fn, bx, dx, col in (
        ("FIXER_VEX.png", 320, -60, (184, 216, 94)),
        ("FIXER_ILANA.png", 980, 60, (176, 198, 248)),
    ):
        sh = load_cached_img(f"{GFX_ROOT}/Trainers/{fn}", "RGBA")
        fidx = min(15, 2 + int(round(t * 13)))
        sp = sh.crop((fidx * 160, 0, (fidx + 1) * 160, 160)).resize((620, 620), Image.NEAREST)
        x = int(bx + dx * (1.0 - ent))
        y = 220
        # Bright contrasting halo behind dark coats!
        wash = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(wash).ellipse([x + 60, y + 40, x + 560, y + 580], fill=(*col, 72))
        ov = Image.alpha_composite(ov, wash.filter(ImageFilter.GaussianBlur(70)))
        rim = Image.new("RGBA", sp.size, (*col, 255))
        rim.putalpha(sp.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda p: int(p * 0.55)))
        ov.alpha_composite(rim, (x, y))
        ov.alpha_composite(sp, (x, y))

    dr = ImageDraw.Draw(ov)
    draw_tracked_text(dr, W // 2, 54, "THE DIRECTORATE FIXERS", F_HERO_MED, (4, 6, 12, int(235 * ent)), tracking=8)
    draw_tracked_text(dr, W // 2, 50, "THE DIRECTORATE FIXERS", F_HERO_MED, (242, 244, 252, int(250 * ent)), tracking=8)
    return np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)


def render_ilana_milotic_flash(local_f: int, total_f: int) -> np.ndarray:
    """100% HUD-free Ch.4 Twist Kuleshov flash: FIXER_ILANA + MILOTIC (matches Cries/MILOTIC.ogg!)."""
    bg = get_blurred_pano("Panoramas/pano_lumen_harbor_night.png", (72, 92, 138), dark=0.35).copy()
    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    # Milotic (6x crisp!) coiling right beside Ilana (full-body animated!)
    mil = load_cached_img(f"{GFX_ROOT}/Pokemon/Front/MILOTIC.png", "RGBA").resize((576, 576), Image.NEAREST)
    il_sh = load_cached_img(f"{GFX_ROOT}/Trainers/FIXER_ILANA.png", "RGBA")
    fidx = min(15, 6 + local_f // 2)
    il = il_sh.crop((fidx * 160, 0, (fidx + 1) * 160, 160)).resize((600, 600), Image.NEAREST)

    m_rim = Image.new("RGBA", mil.size, (132, 224, 248, 255))
    m_rim.putalpha(mil.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda p: int(p * 0.52)))
    ov.alpha_composite(m_rim, (860, 210))
    ov.alpha_composite(mil, (860, 210))

    i_rim = Image.new("RGBA", il.size, (198, 212, 252, 255))
    i_rim.putalpha(il.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda p: int(p * 0.52)))
    ov.alpha_composite(i_rim, (410, 230))
    ov.alpha_composite(il, (410, 230))

    out = np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.float32)
    if local_f < 2:
        out = out * 0.55 + 255.0 * 0.45
    return np.clip(out, 0, 255).astype(np.uint8)


def render_b2w2_rival_card(trainer_png: str, portrait_fn: str, speaker: str, role: str,
                           quote_lines: list, accent_rgb: tuple, bg_pano: str,
                           local_f: int, total_f: int, f0: int = 0, f1: int = 15,
                           side: str = "right") -> np.ndarray:
    """High-energy unified full-body animated B2W2 character beat + Desolation portrait + punchy quote!"""
    bg = get_blurred_pano(bg_pano, tuple(c * 0.28 for c in accent_rgb), dark=0.38).copy()
    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    ent = ease_out(local_f / 6.0)
    if side == "right":
        dr.polygon([(920, 0), (W, 0), (W, H), (740, H)], fill=(*accent_rgb, 68))
        dr.line([(920, 0), (740, H)], fill=(*accent_rgb, 235), width=5)
    else:
        dr.polygon([(0, 0), (1040, 0), (860, H), (0, H)], fill=(*accent_rgb, 68))
        dr.line([(1040, 0), (860, H)], fill=(*accent_rgb, 235), width=5)

    slide = int(round((1.0 - ent) * (64 if side == "right" else -64)))
    sheet = load_cached_img(f"{GFX_ROOT}/Trainers/{trainer_png}", "RGBA")
    t = local_f / float(max(1, total_f - 1))
    fidx = max(0, min(15, f0 + int(round(min(1.0, t * 1.15) * (f1 - f0)))))
    sp = sheet.crop((fidx * 160, 0, (fidx + 1) * 160, 160)).resize((600, 600), Image.NEAREST)
    sx = (1080 if side == "right" else 220) + slide
    sy = 160

    # Soft luminous aura behind sprite so dark outfits (Tessa/Roman/Vex/Ilana) pop sharply!
    wash = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(wash).ellipse([sx + 40, sy + 20, sx + 560, sy + 560], fill=(*accent_rgb, 84))
    ov = Image.alpha_composite(ov, wash.filter(ImageFilter.GaussianBlur(72)))

    rim_a = sp.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda p: int(p * 0.54))
    rim = Image.new("RGBA", sp.size, (*accent_rgb, 255))
    rim.putalpha(rim_a)
    ov.alpha_composite(rim, (sx, sy))
    ov.alpha_composite(sp, (sx, sy))

    # Name & role badge on opposite upper-mid side
    dr = ImageDraw.Draw(ov)
    tx = 160 if side == "right" else 1040
    ty = 260
    ta = ease_out(local_f / 5.0)
    dr.text((tx + 3, ty + 4), speaker, font=F_HERO_BIG, fill=(4, 6, 12, int(235 * ta)))
    dr.text((tx, ty), speaker, font=F_HERO_BIG, fill=(248, 246, 240, int(252 * ta)))
    dr.rectangle([tx, ty + 92, tx + int(180 * ta), ty + 97], fill=(*accent_rgb, int(240 * ta)))
    dr.text((tx, ty + 114), role, font=F_KICKER, fill=(224, 230, 244, int(242 * ta)))

    arr = np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)
    arr = composite_portrait_dialogue(arr, portrait_fn, speaker, quote_lines, accent_rgb, ta,
                                      side="left" if side == "right" else "right")
    return arr


# ---------------------------------------------------------------------------
# Typography Helpers & Title Finale
# ---------------------------------------------------------------------------
def draw_tracked_text(draw: ImageDraw.ImageDraw, cx: int, y: int, text: str, font, fill, tracking: int = 0):
    if tracking <= 0:
        bbox = draw.textbbox((0, 0), text, font=font)
        draw.text((cx - (bbox[2] - bbox[0]) // 2, y), text, font=font, fill=fill)
        return
    widths = [draw.textbbox((0, 0), ch, font=font)[2] for ch in text]
    total = sum(widths) + tracking * max(0, len(text) - 1)
    x = cx - total // 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + tracking


def composite_location_tag(frame: np.ndarray, text: str, alpha: float) -> np.ndarray:
    if alpha <= 0.01:
        return frame
    base = Image.fromarray(frame, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    tb = dr.textbbox((0, 0), text, font=F_WHISPER)
    tw = tb[2] - tb[0]
    x, y = 64, 56
    dr.rounded_rectangle([x - 18, y - 10, x + tw + 22, y + 44], radius=8,
                         fill=(8, 11, 20, int(196 * alpha)), outline=(232, 202, 134, int(210 * alpha)), width=2)
    dr.text((x, y), text, font=F_WHISPER, fill=(248, 244, 236, int(248 * alpha)))
    return np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)


def render_quote_card(lines: list, attribution: str, alpha: float) -> np.ndarray:
    im = Image.new("RGBA", (W, H), (4, 5, 8, 255))
    if alpha > 0.01:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(ov)
        a = int(round(248 * alpha))
        lh = 76
        y0 = (H - len(lines) * lh) // 2 - 20
        for i, ln in enumerate(lines):
            draw_tracked_text(dr, W // 2, y0 + i * lh, ln, F_QUOTE, (246, 246, 250, a))
        if attribution:
            ry = y0 + len(lines) * lh + 26
            rw = int(68 * alpha)
            dr.line([(W // 2 - rw, ry), (W // 2 + rw, ry)], fill=(224, 194, 130, int(185 * alpha)), width=2)
            draw_tracked_text(dr, W // 2, ry + 20, attribution, F_ATTR, (214, 220, 234, int(225 * alpha)), tracking=8)
        im = Image.alpha_composite(im, ov)
    return np.asarray(im.convert("RGB"), dtype=np.uint8)


def render_title_finale(local_f: int, total_f: int) -> np.ndarray:
    t_s = local_f / float(FPS)
    t_norm = local_f / float(max(1, total_f - 1))
    zoom = 1.0 + 0.04 * ease_out(t_norm)
    cw, ch = W / zoom, H / zoom
    cx0, cy0 = (W - cw) * 0.5, (H - ch) * 0.42
    bg = np.asarray(TITLE_KEYART_IMG.crop((cx0, cy0, cx0 + cw, cy0 + ch)).resize((W, H), Image.LANCZOS), dtype=np.uint8)
    if local_f < 22:
        bg = fade_from_black(bg, ease_in_out(local_f / 21.0), bg=(4, 5, 8))
    fo = 1.0
    if local_f >= total_f - 34:
        fo = ease_in_out((total_f - 1 - local_f) / 33.0)
        bg = fade_from_black(bg, fo, bg=(4, 5, 8))

    base = Image.fromarray(bg, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    sa = ease_in_out((t_s - 0.85) / 0.70) * fo
    if sa > 0.01:
        rw = int(126 * sa)
        dr.line([(W // 2 - rw, 878), (W // 2 + rw, 878)], fill=(224, 232, 246, int(175 * sa)), width=2)
        draw_tracked_text(dr, W // 2, 896, "ACT I \u00b7 BEFORE THE ICE BREAKS", F_SUB_ACT, (4, 6, 14, int(235 * sa)), tracking=5)
        draw_tracked_text(dr, W // 2, 894, "ACT I \u00b7 BEFORE THE ICE BREAKS", F_SUB_ACT, (246, 248, 254, int(250 * sa)), tracking=5)

    ca = ease_in_out((t_s - 1.75) / 0.65) * fo
    if ca > 0.01:
        draw_tracked_text(dr, W // 2, 956, "PLAYABLE NOW", F_CTA, (4, 6, 14, int(230 * ca)), tracking=10)
        draw_tracked_text(dr, W // 2, 954, "PLAYABLE NOW", F_CTA, (244, 214, 146, int(250 * ca)), tracking=10)
        draw_tracked_text(dr, W // 2, 995, "reuben12358.github.io/prismfall-play", F_URL, (4, 6, 14, int(235 * ca)), tracking=2)
        draw_tracked_text(dr, W // 2, 992, "reuben12358.github.io/prismfall-play", F_URL, (240, 246, 255, int(248 * ca)), tracking=2)

    return np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)


def blend(a: np.ndarray, b: np.ndarray, t: float) -> np.ndarray:
    t = max(0.0, min(1.0, t))
    if t <= 0.0: return a
    if t >= 1.0: return b
    return (a.astype(np.float32) * (1.0 - t) + b.astype(np.float32) * t).astype(np.uint8)


def fade_from_black(a: np.ndarray, t: float, bg=(4, 5, 8)) -> np.ndarray:
    t = max(0.0, min(1.0, t))
    if t >= 1.0: return a
    b = np.full_like(a, bg, dtype=np.float32)
    return (b * (1.0 - t) + a.astype(np.float32) * t).astype(np.uint8)


# ---------------------------------------------------------------------------
# MASTER B2W2 HYPE TIMELINE (~78.5s @ 30fps) — ZERO PLATE CGI, ZERO GARCHOMP!
# ---------------------------------------------------------------------------
def build_timeline_plan():
    T = []
    cur = 0

    def add(dur_f: int, name: str, **kw):
        nonlocal cur
        seg = {"name": name, "s": cur, "e": cur + dur_f, "d": dur_f, **kw}
        T.append(seg)
        cur += dur_f
        return seg

    # =========================================================================
    # MOVEMENT I — COLD HOOK & PIXEL-ART WORLD LAUNCH (0.00s -> 15.20s)
    # =========================================================================
    add(96, "m1_harlan_hook", kind="harlan_hook")                                    # 0.00-3.20s: Harlan + Zygarde 10% mystery pulse!
    add(54, "m1_title_slam", kind="title_slam")                                      # 3.20-5.00s: Bold early title hook over Crownhaven!
    add(66, "m1_pano_ferrow", kind="pano", rel="Panoramas/pano_ferrow_coast.png",
        y0=16, y1=96, loc="FERROW\u2019S LANDING", xfade_prev=8)                     # 5.00-7.20s: Ferrow coast sunset pixel art!
    add(54, "m1_protag_trio", kind="protag_trio")                                    # 7.20-9.00s: Locked Protagonists A/C/F!
    add(54, "m1_pano_saltmere", kind="pano", rel="Panoramas/pano_saltmere_cliffs.png",
        y0=10, y1=88, loc="SALTMERE", xfade_prev=6)                                  # 9.00-10.80s: S-tier Saltmere cliffs!
    add(44, "m1_saltmere_town", kind="clip", root=WIDE_V3, clip="s03_saltmere_sweep", f0=8)  # 10.80-12.27s: BRAND-NEW Saltmere plaza glide!
    add(44, "m1_pano_briarwick", kind="pano", rel="Panoramas/pano_briarwick_canopy.png",
        y0=16, y1=94, loc="BRIARWICK")                                               # 12.27-13.73s: Briarwick ancient forest canopy!
    add(44, "m1_briarwick_town", kind="clip", root=WIDE_V3, clip="s05_briarwick_sweep", f0=6)  # 13.73-15.20s: BRAND-NEW S-tier Briarwick glide!

    # =========================================================================
    # MOVEMENT II — VELMORAN FORMS + 4 WARDENS + RIVALS (15.20s -> 42.20s)
    # =========================================================================
    # Fab Four S-tier Velmoran Regional Forms rapid B2W2 hype showcase!
    add(34, "m2_vf_kricketune", kind="regional", sp="KRICKETUNE_1.png", title="KRICKETUNE",
        types=["BUG", "STEEL"], tcols=[(124, 178, 52), (132, 148, 172)],
        accent=(226, 76, 86), bg="Panoramas/pano_saltmere_cliffs.png", side="right")
    add(34, "m2_vf_drifblim", kind="regional", sp="DRIFBLIM_1.png", title="DRIFBLIM",
        types=["ELECTRIC", "FLYING"], tcols=[(234, 184, 42), (108, 168, 236)],
        accent=(92, 198, 255), bg="Panoramas/pano_crownhaven_horizon.png", side="left")
    add(34, "m2_vf_seaking", kind="regional", sp="SEAKING_1.png", title="SEAKING",
        types=["WATER", "ICE"], tcols=[(58, 142, 236), (118, 214, 232)],
        accent=(84, 186, 255), bg="Panoramas/pano_rimeholt_fjord.png", side="right")
    add(34, "m2_vf_ledian", kind="regional", sp="LEDIAN_1.png", title="LEDIAN",
        types=["BUG", "FIGHTING"], tcols=[(124, 178, 52), (206, 68, 58)],
        accent=(238, 92, 74), bg="Panoramas/pano_briarwick_canopy.png", side="left")

    # 100% HUD-free PLAYER_A_back Poké Ball windup & throw vs. roaring Gyarados!
    add(30, "m2_player_throw", kind="hero_throw")

    # WARDEN 1: DORIAN — VS Splash -> Playhouse -> Pignite Flamethrower + Meloetta Relic Song!
    add(26, "m2_vs_dorian", kind="ebdx_vs", clip="b01_dorian_meloetta", f0=96)
    add(34, "m2_playhouse", kind="clip", root=WIDE_V3, clip="s04_playhouse_stage", f0=18)
    add(36, "m2_pignite_flame", kind="clip", root=EBDX_V3, clip="b01_dorian_meloetta",
        f0=512, crop_box=(16, 14, 496, 284), vig=VIG_BATTLE)
    add(46, "m2_meloetta_relic", kind="clip", root=EBDX_V3, clip="b01_dorian_meloetta",
        f0=620, crop_box=(16, 14, 496, 284), vig=VIG_BATTLE)

    # WARDEN 2: TAMSIN — VS Splash -> Loomhouse Canopy -> V.Drifblim Air Slash (f603..620) + Leavanny Leaf Blade hitstop (f822..831)!
    add(24, "m2_vs_tamsin", kind="ebdx_vs", clip="b02_tamsin_leavanny", f0=96)
    add(30, "m2_loomhouse", kind="clip", root=WIDE_V3, clip="s06_loomhouse_canopy",
        f0=25, crop_box=(0, 0, 610, 343))
    add(18, "m2_drifblim_slash", kind="clip", root=EBDX_V3, clip="b02_tamsin_leavanny",
        f0=603, crop_box=(16, 14, 496, 284), vig=VIG_BATTLE)
    add(16, "m2_leavanny_leaf", kind="clip", root=EBDX_V3, clip="b02_tamsin_leavanny",
        frame_seq=[822, 823, 824, 824, 825, 825, 825, 826, 826, 826, 827, 827, 828, 829, 830, 831],
        crop_box=(16, 14, 496, 284), vig=VIG_BATTLE)

    # WARDEN 3: MARISOL — VS Splash -> S-tier Tidelock Pool -> Gyarados Hurricane vs Servine!
    add(24, "m2_vs_marisol", kind="ebdx_vs", clip="b03_marisol_gyarados", f0=96)
    add(34, "m2_tidelock", kind="clip", root=WIDE_V3, clip="s09_tidelock_pool", f0=18)
    add(42, "m2_gyarados_gale", kind="clip", root=EBDX_V3, clip="b03_marisol_gyarados",
        f0=516, crop_box=(16, 14, 496, 284), vig=VIG_BATTLE)

    # WARDEN 4: ROOK — VS Splash -> Circuit Gym -> Rotom Thunderbolt striking V.Seaking!
    add(24, "m2_vs_rook", kind="ebdx_vs", clip="b04_rook_rotom", f0=96)
    add(30, "m2_circuit_gym", kind="clip", root=WIDE_V3, clip="s10_circuit_gym", f0=24)
    add(38, "m2_rotom_tbolt", kind="clip", root=EBDX_V3, clip="b04_rook_rotom",
        f0=427, crop_box=(16, 14, 496, 284), vig=VIG_BATTLE)

    # RIVALS & RISING TENSION — Human Heart, Fire & Conspiracy Seed! (All 16-frame full-body animated!)
    add(56, "m2_rival_reid", kind="rival_card", trainer="RIVAL_REID.png", portrait="REID_happy.png",
        speaker="REID", role="FERROW CIRCUIT RIVAL",
        quote=["\u201cIf you\u2019re that sharp on day one, this circuit\u2019s gonna be fun!\u201d"],
        accent=(244, 152, 74), bg="Panoramas/pano_ferrow_coast.png", f0=6, f1=15, side="right")

    add(46, "m2_frostwick_storm", kind="clip", root=WIDE_V2, clip="w04_frostwick_blizzard", f0=12,
        loc="FROSTWICK \u00b7 FREAK SPRING HAILSTORM")
    add(60, "m2_rival_mila", kind="rival_card", trainer="RIVAL_MILA.png", portrait="MILA_angry.png",
        speaker="MILA", role="FROSTWICK WAYSTATION",
        quote=["\u201cNobody in the capital looks north of Briarwick\u2014", "unless someone forces them to!\u201d"],
        accent=(110, 224, 186), bg="Panoramas/pano_rimeholt_fjord.png", f0=2, f1=15, side="left")

    add(40, "m2_tessa_shrine", kind="clip", root=WIDE_V3, clip="s07_tessa_shrine", f0=22,
        loc="GOSSAMER WOODLAND SHRINE")
    add(60, "m2_rival_tessa", kind="rival_card", trainer="RIVAL_TESSA.png", portrait="TESSA_angry.png",
        speaker="TESSA", role="FIELD INVESTIGATOR",
        quote=["\u201cRemember my face all you want.", "I sure as hell won\u2019t forget yours.\u201d"],
        accent=(234, 78, 88), bg="Panoramas/pano_briarwick_canopy.png", f0=4, f1=15, side="right")

    add(54, "m2_rival_roman", kind="rival_card", trainer="RIVAL_ROMAN.png", portrait="ROMAN_smug.png",
        speaker="ROMAN", role="CROWNHAVEN REALIST",
        quote=["\u201cDon\u2019t bring speeches. Bring six real Pok\u00e9mon.\u201d"],
        accent=(146, 174, 238), bg="Panoramas/pano_saltmere_cliffs.png", f0=4, f1=15, side="left")

    # =========================================================================
    # MOVEMENT III — LUMEN BLACKOUT & 2v2 PLATE VAULT CLIMAX (42.20s -> 60.40s)
    # =========================================================================
    add(56, "m3_skyline_blackout", kind="pano", rel="Panoramas/pano_lumen_harbor_night.png",
        y0=92, y1=40, blackout_at=0.48, loc="LUMEN CITY")
    add(76, "m3_lumen_blackout", kind="clip", root=WIDE_V2, clip="w07_lumen_blackout", f0=14,
        dark_grade=0.52, blackout_grid=True,
        portrait_bar=("ROOK_angry.png", "WARDEN ROOK",
                      ["\u201cDrop that Plate! You just knocked half a million people into the dark!\u201d"],
                      (82, 214, 255), "left", 18, 74))

    # 100% HUD-free Dual Fixers Vex & Ilana reveal + full-body animated Fixer cards!
    add(28, "m3_fixers_intro", kind="dual_fixers")
    add(44, "m3_vex_card", kind="rival_card", trainer="FIXER_VEX.png", portrait="VEX_smug.png",
        speaker="FIXER VEX", role="DIRECTORATE ENFORCER",
        quote=["\u201cTwo-on-two in the dark? Don\u2019t mind if I do!\u201d"],
        accent=(184, 216, 94), bg="Panoramas/pano_lumen_harbor_night.png", f0=1, f1=14, side="right")
    add(46, "m3_ilana_card", kind="rival_card", trainer="FIXER_ILANA.png", portrait="ILANA_neutral.png",
        speaker="FIXER ILANA", role="DIRECTORATE STRATEGIST",
        quote=["\u201cWell played, Warden. It doesn\u2019t change the outcome.\u201d"],
        accent=(172, 198, 242), bg="Panoramas/pano_lumen_harbor_night.png", f0=2, f1=15, side="left")

    # BACK-TO-BACK 2v2 TAG CLIMAX (100% Act-I-legal, ZERO Garchomp, ZERO HP HUD!)
    add(56, "m3_vault_standoff", kind="clip", root=WIDE_V2, clip="w08_vault_standoff", f0=10)
    add(30, "m3_dual_throw", kind="dual_throw")
    add(44, "m3_kilo_tbolt", kind="clip", root=EBDX_V3, clip="b05_vault_tag_fresh",
        f0=289, crop_box=(16, 14, 496, 284), vig=VIG_BATTLE)
    add(88, "m3_gardevoir_blast", kind="clip", root=EBDX_V3, clip="b05_vault_tag_fresh",
        f0=410, crop_box=(16, 14, 496, 284), vig=VIG_BATTLE)
    add(28, "m3_dewott_surf", kind="clip", root=EBDX_V3, clip="b05_vault_tag_fresh",
        f0=545, crop_box=(16, 14, 496, 284), vig=VIG_BATTLE)
    add(30, "m3_vault_flash", kind="clip", root=WIDE_V2, clip="w08_vault_standoff", f0=42,
        crop_box=(120, 36, 520, 261), flash_end=True)

    # =========================================================================
    # MOVEMENT IV — 6-0 HEARTBREAK & SMILING SAVIOR TWIST (60.40s -> 73.13s)
    # =========================================================================
    add(66, "m4_reid_rain", kind="clip", root=WIDE_V2, clip="w09_reid_rain", f0=10,
        portrait_bar=("ILANA_neutral.png", "ILANA",
                      ["\u201cSix. Clean sweep. You stood in the doorway\u2014that\u2019s all it took.\u201d"],
                      (172, 198, 242), "right", 14, 62), fade_out=8)
    add(74, "m4_reid_bench", kind="clip", root=WIDE_V2, clip="w10_reid_bench", f0=8, fade_in=10,
        portrait_bar=("REID_sad.png", "REID",
                      ["\u201cSix to zero. Didn\u2019t even scratch her first Pok\u00e9mon.\u201d"],
                      (244, 152, 74), "left", 10, 70))

    # Morning after: Orin Vey's relief ship + warm deceptive applause!
    add(78, "m4_morning_orin", kind="clip", root=WIDE_V2, clip="w11_morning_orin", f0=6, xfade_prev=10,
        portrait_bar=("ORIN_neutral.png", "DIRECTOR ORIN VEY",
                      ["\u201cNo city in Velmora should ever wake up in the dark again.\u201d"],
                      (230, 198, 128), "right", 12, 74))

    # MIRROR CRACK! 3-shot chilling Kuleshov flashback -> Tessa's gut-punch realization!
    add(16, "m4_flash_breakwater", kind="pano", rel="Pictures/cg_ch02_saltmere_breakwater_a.png", y0=12, y1=12)
    add(14, "m4_flash_shrine", kind="clip", root=WIDE_V3, clip="s07_tessa_shrine", f0=42)
    add(18, "m4_flash_fixers", kind="ilana_milotic")
    add(66, "m4_tessa_twist", kind="clip", root=WIDE_V2, clip="w11_morning_orin", f0=72,
        crop_box=(96, 64, 544, 316),
        portrait_bar=("TESSA_angry.png", "TESSA",
                      ["\u201cThe man handing out emergency lamps is the exact man", "who paid to steal the Zap Plate.\u201d"],
                      (234, 78, 88), "left", 4, 64))

    # Single pure-black silence sting (1.80s)
    add(54, "m4_final_sting", kind="quote",
        lines=["\u201cRefuse to let him write the ending.\u201d"], attr="", hold_black_tail=14)

    # =========================================================================
    # MOVEMENT V — TRIUMPHANT COMMERCIAL TITLE FINALE (73.13s -> 81.13s)
    # =========================================================================
    add(240, "m5_title_finale", kind="title")

    return T, cur


# ---------------------------------------------------------------------------
# FULL POKÉMON SOUNDTRACK + 35+ REAL GAME SFX WITH ACTIVE MUSIC DUCKING!
# ---------------------------------------------------------------------------
def resolve_bgm(name: str) -> str:
    for d in (f"{AUDIO_GAME}/BGM", f"{AUDIO_BANK}/BGM"):
        p = f"{d}/{name}"
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"Missing BGM: {name}")


def resolve_se(rel: str) -> str:
    for d in (f"{AUDIO_GAME}/SE", CC0_SE, f"{AUDIO_BANK}/SE"):
        p = f"{d}/{rel}"
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"Missing SE: {rel}")


def resolve_bgs(name: str) -> str:
    for d in (f"{AUDIO_GAME}/BGS", f"{AUDIO_BANK}/BGS"):
        p = f"{d}/{name}"
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"Missing BGS: {name}")


def load_audio(path: str, start_s: float = 0.0, dur_s: float = None, lowpass_hz: int = None) -> np.ndarray:
    cmd = ["ffmpeg", "-v", "error"]
    if start_s > 0:
        cmd += ["-ss", f"{start_s:.4f}"]
    cmd += ["-i", path]
    if dur_s is not None:
        cmd += ["-t", f"{dur_s:.4f}"]
    if lowpass_hz:
        cmd += ["-af", f"lowpass=f={lowpass_hz},highpass=f=35"]
    cmd += ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    raw = subprocess.check_output(cmd)
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def load_looped_audio(path: str, dur_s: float) -> np.ndarray:
    base = load_audio(path)
    need = int(round(dur_s * SR))
    if len(base) >= need:
        return base[:need]
    out = np.zeros((need, 2), dtype=np.float32)
    xf = min(int(0.4 * SR), len(base) // 4)
    step = len(base) - xf
    pos = 0
    first = True
    while pos < need:
        chunk = base.copy()
        if not first and xf > 0:
            ramp = np.linspace(0.0, 1.0, xf, dtype=np.float32)[:, None]
            chunk[:xf] *= ramp
            ep = min(pos + xf, need)
            out[pos:ep] *= (1.0 - ramp[: ep - pos])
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
        e[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32) ** 1.2
    if fo > 0:
        e[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32) ** 1.4
    return e[:, None]


def mix_at(bus: np.ndarray, clip: np.ndarray, t_s: float, gain_db: float = 0.0, fi_s: float = 0.0, fo_s: float = 0.0):
    s0 = int(round(t_s * SR))
    if s0 >= len(bus) or len(clip) == 0:
        return
    take = min(len(clip), len(bus) - s0)
    if take <= 0:
        return
    seg = clip[:take] * (10.0 ** (gain_db / 20.0)) * env_fade(take, fi_s, fo_s)
    bus[s0 : s0 + take] += seg


def apply_duck(duck_env: np.ndarray, t_s: float, dur_s: float, dip_db: float = -5.5):
    """Smoothly dips music bus so SFX & Pokémon cries punch crystal clear!"""
    s0 = max(0, int(round((t_s - 0.04) * SR)))
    s1 = min(len(duck_env), int(round((t_s + dur_s + 0.14) * SR)))
    if s1 <= s0:
        return
    target = 10.0 ** (dip_db / 20.0)
    n = s1 - s0
    atk = min(n // 3, int(0.045 * SR))
    rel = min(n // 3, int(0.14 * SR))
    curve = np.full(n, target, dtype=np.float32)
    if atk > 0:
        curve[:atk] = np.linspace(1.0, target, atk, dtype=np.float32)
    if rel > 0:
        curve[-rel:] = np.linspace(target, 1.0, rel, dtype=np.float32)
    duck_env[s0:s1] = np.minimum(duck_env[s0:s1], curve)


def soft_knee_limit(x: np.ndarray, knee: float = 0.72, ceil: float = 0.87) -> np.ndarray:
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


def build_audio_master(plan: list, total_frames: int, out_wav: str):
    total_s = total_frames / FPS
    by = {s["name"]: s for s in plan}
    t_of = lambda name, off_f=0: (by[name]["s"] + off_f) / FPS

    n_samples = int(round(total_s * SR))
    music = np.zeros((n_samples, 2), dtype=np.float32)
    sfx = np.zeros((n_samples, 2), dtype=np.float32)
    duck = np.ones(n_samples, dtype=np.float32)

    def add_sfx(rel_se: str, t_s: float, gain_db: float = 0.0, dur_s: float = None,
                fo_s: float = 0.04, duck_db: float = -4.5):
        clip = load_audio(resolve_se(rel_se), 0.0, dur_s)
        mix_at(sfx, clip, t_s, gain_db=gain_db, fi_s=0.004, fo_s=fo_s)
        if duck_db < 0:
            apply_duck(duck, t_s, min(0.55, len(clip) / float(SR)), dip_db=duck_db)

    # -------------------------------------------------------------------------
    # 1. MUSIC BUS — 100% REV-2.1-CLEAN AUTHENTIC POKÉMON PRISMFALL SOUNDTRACK
    # -------------------------------------------------------------------------
    t_slam = t_of("m1_title_slam")
    t_ferrow = t_of("m1_pano_ferrow")
    t_battle = t_of("m2_vf_kricketune")
    t_blk_sky = t_of("m3_skyline_blackout")
    t_blk_cut = t_of("m3_skyline_blackout", int(by["m3_skyline_blackout"]["d"] * 0.48))
    t_arceus = t_of("m3_fixers_intro")
    t_rain = t_of("m4_reid_rain")
    t_morn = t_of("m4_morning_orin")
    t_crack = t_of("m4_flash_breakwater")
    t_sting = t_of("m4_final_sting")
    t_title = t_of("m5_title_finale")

    # 0.00 -> 3.20s: Mysterious Harlan & Zygarde 10% pulse (loud & present right from 0.0s!)
    m_myst = load_audio(resolve_bgm("Mood - Mystery.ogg"), 0.0, t_slam + 0.15)
    mix_at(music, m_myst, 0.0, gain_db=+1.5, fi_s=0.20, fo_s=0.10)

    # 3.20 -> 15.20s: Bright, energetic coastal adventure (Town - Ferrows Landing.ogg at lively section!)
    m_town = load_audio(resolve_bgm("Town - Ferrows Landing.ogg"), 4.0, t_battle - t_slam + 0.20)
    mix_at(music, m_town, t_slam, gain_db=+1.8, fi_s=0.12, fo_s=0.18)

    # 15.20 -> blackout snap: AUTHENTIC HIGH-ENERGY POKÉMON BATTLE THEME (Battle trainer.ogg!)
    m_btl = load_audio(resolve_bgm("Battle trainer.ogg"), 0.0, t_blk_cut - t_battle + 0.04)
    mix_at(music, m_btl, t_battle, gain_db=-1.2, fi_s=0.04, fo_s=0.03)

    # Fixers -> Plate Vault 2v2 Climax: MASSIVE BOSS BATTLE DROP (Battle - Arceus.ogg!)
    m_boss = load_audio(resolve_bgm("Battle - Arceus.ogg"), 0.0, t_rain - t_arceus + 0.04)
    mix_at(music, m_boss, t_arceus, gain_db=-0.8, fi_s=0.04, fo_s=0.03)

    # Morning After: Deceptively warm solo piano (Ending - Homecoming.ogg) -> HARD CUT at Mirror Crack!
    m_piano = load_audio(resolve_bgm("Ending - Homecoming.ogg"), 10.0, t_crack - t_morn + 0.03)
    mix_at(music, m_piano, t_morn, gain_db=+2.5, fi_s=0.35, fo_s=0.03)

    # Finale: Triumphant Title - Prismfall.ogg!
    m_title = load_audio(resolve_bgm("Title - Prismfall.ogg"), 0.0, total_s - t_title)
    mix_at(music, m_title, t_title, gain_db=+2.0, fi_s=0.08, fo_s=1.20)

    # -------------------------------------------------------------------------
    # 2. RICH AMBIENCE + 35+ REAL GAME SOUND EFFECTS & POKÉMON CRIES!
    # -------------------------------------------------------------------------
    # Movement I: Harlan/Zygarde pulse -> Title Slam -> Foghorn + Lapras Cry!
    add_sfx("Heartbeat Sub-Pulse.ogg", 0.35, gain_db=+1.0, duck_db=-3.0)
    add_sfx("Ace Eye-Flash Zing.ogg", t_of("m1_harlan_hook", 38), gain_db=+1.5, duck_db=-5.0)
    add_sfx("PF_SFX_FireForce_Boom.ogg", t_slam, gain_db=+2.5, dur_s=1.1, fo_s=0.25, duck_db=-6.0)
    add_sfx("VS Cutin Lightning.ogg", t_slam + 0.02, gain_db=+0.5, duck_db=-4.0)
    add_sfx("Ferry Foghorn.ogg", t_ferrow + 0.15, gain_db=+1.5, dur_s=2.0, fo_s=0.35, duck_db=-4.5)
    add_sfx("Cries/LAPRAS.ogg", t_ferrow + 1.15, gain_db=+2.0, duck_db=-4.5)
    harbor_bgs = load_looped_audio(resolve_bgs("Saltmere Harbor.ogg"), 6.0)
    mix_at(sfx, harbor_bgs, t_ferrow, gain_db=-11.5, fi_s=0.3, fo_s=0.8)
    add_sfx("Battle throw.ogg", t_of("m1_protag_trio", 6), gain_db=+1.5, duck_db=-4.0)

    # Movement II: Fab Four Velmoran Regional Forms (each with signature SFX + Cry!)
    add_sfx("PF_SFX_SwordUnsheathe.ogg", t_of("m2_vf_kricketune", 2), gain_db=+2.0, duck_db=-5.0)
    add_sfx("Cries/KRICKETUNE.ogg", t_of("m2_vf_kricketune", 10), gain_db=+2.5, duck_db=-5.0)

    add_sfx("Anim/Charge_Beam.ogg", t_of("m2_vf_drifblim", 2), gain_db=+1.5, dur_s=0.7, duck_db=-5.0)
    add_sfx("Cries/DRIFBLIM.ogg", t_of("m2_vf_drifblim", 10), gain_db=+2.5, duck_db=-5.0)

    add_sfx("Anim/Ice1.ogg", t_of("m2_vf_seaking", 2), gain_db=+2.0, dur_s=0.7, duck_db=-5.0)
    add_sfx("Cries/SEAKING.ogg", t_of("m2_vf_seaking", 10), gain_db=+2.5, duck_db=-5.0)

    add_sfx("PF_SFX_FireForce_Punch.ogg", t_of("m2_vf_ledian", 2), gain_db=+2.0, dur_s=0.7, duck_db=-5.0)
    add_sfx("Cries/LEDIAN.ogg", t_of("m2_vf_ledian", 10), gain_db=+2.5, duck_db=-5.0)

    # Player Poké Ball Throw vs. Gyarados
    add_sfx("Battle throw.ogg", t_of("m2_player_throw", 6), gain_db=+3.0, duck_db=-5.5)
    add_sfx("Battle ball hit.ogg", t_of("m2_player_throw", 22), gain_db=+2.5, duck_db=-4.5)

    # 4 Wardens: VS Slash -> Arena -> Move VFX + Cry!
    add_sfx("VS Cutin Lightning.ogg", t_of("m2_vs_dorian", 1), gain_db=+2.0, duck_db=-5.5)
    add_sfx("Crowd cheer.ogg", t_of("m2_playhouse", 4), gain_db=-2.0, dur_s=1.2, fo_s=0.3, duck_db=-3.5)
    add_sfx("Anim/Fire3.ogg", t_of("m2_pignite_flame", 2), gain_db=+2.0, dur_s=1.0, duck_db=-5.0)
    add_sfx("Cries/PIGNITE.ogg", t_of("m2_pignite_flame", 8), gain_db=+1.5, duck_db=-4.0)
    add_sfx("Ring Glass Harmonic.ogg", t_of("m2_meloetta_relic", 2), gain_db=+2.5, dur_s=1.2, duck_db=-5.5)
    add_sfx("Anim/HyperBeam.ogg", t_of("m2_meloetta_relic", 10), gain_db=+1.5, dur_s=1.1, duck_db=-5.0)

    add_sfx("VS Cutin Lightning.ogg", t_of("m2_vs_tamsin", 1), gain_db=+2.0, duck_db=-5.5)
    add_sfx("Anim/gust.ogg", t_of("m2_drifblim_slash", 2), gain_db=+2.0, dur_s=0.7, duck_db=-5.0)
    add_sfx("Battle damage super.ogg", t_of("m2_drifblim_slash", 10), gain_db=+2.5, duck_db=-5.5)
    add_sfx("Cries/LEAVANNY.ogg", t_of("m2_leavanny_leaf", 1), gain_db=+2.2, duck_db=-4.5)
    add_sfx("PF_SFX_SwordUnsheathe.ogg", t_of("m2_leavanny_leaf", 4), gain_db=+2.5, duck_db=-5.5)

    add_sfx("VS Cutin Lightning.ogg", t_of("m2_vs_marisol", 1), gain_db=+2.0, duck_db=-5.5)
    add_sfx("Cries/GYARADOS.ogg", t_of("m2_gyarados_gale", 2), gain_db=+3.0, duck_db=-6.0)
    add_sfx("Anim/Bubble2.ogg", t_of("m2_gyarados_gale", 14), gain_db=+1.5, dur_s=0.9, duck_db=-4.5)

    add_sfx("VS Cutin Lightning.ogg", t_of("m2_vs_rook", 1), gain_db=+2.0, duck_db=-5.5)
    add_sfx("Cries/ROTOM.ogg", t_of("m2_rotom_tbolt", 1), gain_db=+2.5, duck_db=-5.5)
    add_sfx("PF_SFX_TitanLightning.ogg", t_of("m2_rotom_tbolt", 4), gain_db=+2.5, dur_s=1.1, fo_s=0.2, duck_db=-6.0)
    add_sfx("Battle damage super.ogg", t_of("m2_rotom_tbolt", 18), gain_db=+2.5, duck_db=-5.0)

    # Rivals & Rising Tension SFX
    add_sfx("Cries/LITLEO.ogg", t_of("m2_rival_reid", 8), gain_db=+2.0, duck_db=-4.5)
    bliz_bgs = load_looped_audio(resolve_bgs("Wind - Isenmar.ogg"), 2.8)
    mix_at(sfx, bliz_bgs, t_of("m2_frostwick_storm"), gain_db=-6.5, fi_s=0.1, fo_s=0.4)
    add_sfx("Cries/SNOM.ogg", t_of("m2_rival_mila", 8), gain_db=+2.0, duck_db=-4.0)
    add_sfx("Anim/Charge_Beam.ogg", t_of("m2_tessa_shrine", 4), gain_db=+0.5, dur_s=0.8, duck_db=-4.0)
    add_sfx("PF_SFX_EyeLockFlash.ogg", t_of("m2_rival_tessa", 4), gain_db=+2.0, duck_db=-5.0)
    add_sfx("PF_SFX_EyeLockFlash.ogg", t_of("m2_rival_roman", 4), gain_db=+1.5, duck_db=-4.5)

    # Movement III: MASSIVE BLACKOUT SLAM -> 2v2 PLATE VAULT CLIMAX!
    add_sfx("PC close.ogg", t_blk_cut - 0.04, gain_db=+3.0, duck_db=0.0)
    add_sfx("PF_SFX_DetonateClick.ogg", t_blk_cut, gain_db=+3.0, duck_db=0.0)
    add_sfx("Glass Shatter Burst.ogg", t_blk_cut + 0.05, gain_db=+2.0, dur_s=1.0, duck_db=0.0)
    add_sfx("Void Eat Bass Implosion.ogg", t_blk_cut + 0.02, gain_db=+2.5, dur_s=1.4, fo_s=0.3, duck_db=0.0)
    rain_blk = load_looped_audio(resolve_bgs("Rain.ogg"), t_arceus - t_blk_cut + 0.3)
    mix_at(sfx, rain_blk, t_blk_cut + 0.1, gain_db=-7.0, fi_s=0.1, fo_s=0.3)
    add_sfx("Crowd gasp.ogg", t_of("m3_lumen_blackout", 14), gain_db=+1.5, duck_db=0.0)

    # Boss Drop & 2v2 Tag Battle SFX!
    add_sfx("PF_SFX_FireForce_Boom.ogg", t_arceus, gain_db=+2.0, dur_s=0.9, duck_db=-5.0)
    add_sfx("Battle throw.ogg", t_of("m3_dual_throw", 3), gain_db=+3.0, duck_db=-5.0)
    add_sfx("Battle throw.ogg", t_of("m3_dual_throw", 10), gain_db=+2.5, duck_db=-4.0)
    add_sfx("Cries/KILOWATTREL.ogg", t_of("m3_kilo_tbolt", 1), gain_db=+2.5, duck_db=-5.5)
    add_sfx("PF_SFX_TitanLightning.ogg", t_of("m3_kilo_tbolt", 5), gain_db=+2.5, dur_s=1.1, duck_db=-6.0)
    add_sfx("Cries/GARDEVOIR.ogg", t_of("m3_gardevoir_blast", 4), gain_db=+2.5, duck_db=-5.5)
    add_sfx("Anim/HyperBeam.ogg", t_of("m3_gardevoir_blast", 24), gain_db=+2.0, dur_s=1.4, duck_db=-5.5)
    add_sfx("Impact Hitstop Boom.ogg", t_of("m3_gardevoir_blast", 58), gain_db=+3.0, duck_db=-6.0)
    add_sfx("Cries/DEWOTT.ogg", t_of("m3_dewott_surf", 1), gain_db=+2.5, duck_db=-5.5)
    add_sfx("Anim/Bubble2.ogg", t_of("m3_dewott_surf", 6), gain_db=+2.0, dur_s=0.8, duck_db=-5.0)
    add_sfx("PF_SFX_BlackFlash.ogg", t_of("m3_vault_flash", 10), gain_db=+3.5, dur_s=0.9, duck_db=-6.0)
    add_sfx("Anim/Flash2.ogg", t_of("m3_vault_flash", 18), gain_db=+2.0, dur_s=0.6, duck_db=-5.0)

    # Movement IV: Cold Rain + 3 Recall Chimes -> Airship + Applause -> MIRROR CRACK TWIST!
    rain_sad = load_looped_audio(resolve_bgs("Rain.ogg"), t_morn - t_rain + 0.4)
    mix_at(sfx, rain_sad, t_rain, gain_db=-6.5, fi_s=0.05, fo_s=0.6)
    add_sfx("Heartbeat Sub-Pulse.ogg", t_rain + 0.15, gain_db=+1.5, duck_db=0.0)
    add_sfx("Battle recall.ogg", t_of("m4_reid_rain", 8), gain_db=+2.5, duck_db=0.0)
    add_sfx("Battle recall.ogg", t_of("m4_reid_rain", 22), gain_db=+2.5, duck_db=0.0)
    add_sfx("Battle recall.ogg", t_of("m4_reid_rain", 36), gain_db=+2.5, duck_db=0.0)

    add_sfx("Fly.ogg", t_morn + 0.10, gain_db=-1.0, dur_s=1.2, fo_s=0.3, duck_db=-3.0)
    add_sfx("Crowd cheer.ogg", t_morn + 0.70, gain_db=-2.5, dur_s=1.7, fo_s=0.4, duck_db=-3.0)

    # MIRROR CRACK + Milotic Cry + Heartbeat into Digital-Zero Silence before Title!
    add_sfx("Mirror Crack.ogg", t_crack, gain_db=+3.5, duck_db=0.0)
    add_sfx("Cries/MILOTIC.ogg", t_of("m4_flash_fixers", 2), gain_db=+1.5, duck_db=0.0)
    add_sfx("Heartbeat Sub-Pulse.ogg", t_of("m4_tessa_twist", 4), gain_db=+2.0, duck_db=0.0)

    # Movement V: Title Bloom Prism Swell!
    add_sfx("Prism Arena Swell.ogg", t_title - 0.12, gain_db=+1.5, dur_s=1.8, fo_s=0.4, duck_db=-3.0)

    # Combine Ducked Music + Crisp SFX!
    master = music * duck[:, None] + sfx

    # Clean 0.90s dramatic digital-zero silence right before the Title Bloom!
    t_sil0 = t_title - 0.90
    s_sil0 = int(round(t_sil0 * SR))
    s_sil1 = int(round((t_title - 0.14) * SR))
    s_fade = int(round(0.06 * SR))
    if s_sil0 > s_fade:
        master[s_sil0 - s_fade : s_sil0] *= np.linspace(1.0, 0.0, s_fade, dtype=np.float32)[:, None]
    master[s_sil0:s_sil1] = 0.0

    # Loudness-master to punchy -13.5 LUFS (universal YouTube/trailer loudness!)
    tmp_raw = "/tmp/pf_v3_audio_pre.wav"
    write_wav_16bit(tmp_raw, soft_knee_limit(master, knee=0.72, ceil=0.88))
    res = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", tmp_raw, "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    i_lufs = -13.5
    for ln in res.stderr.splitlines():
        if "I:" in ln and "LUFS" in ln and "Summary" not in ln:
            parts = ln.strip().split()
            for j, tok in enumerate(parts):
                if tok == "I:" and j + 1 < len(parts):
                    try:
                        i_lufs = float(parts[j + 1])
                    except ValueError:
                        pass
    delta_db = -13.5 - i_lufs
    master = soft_knee_limit(master * (10.0 ** (delta_db / 20.0)), knee=0.66, ceil=0.80)
    master[s_sil0:s_sil1] = 0.0

    write_wav_16bit(out_wav, master)
    pk_db = 20 * math.log10(float(np.max(np.abs(master))) + 1e-9)
    print(f"AUDIO V3.1 MASTERED ({SR}Hz): pre_LUFS={i_lufs:.2f} -> gain={delta_db:+.2f} dB, peak={pk_db:.2f} dBFS")
    return t_sil0, t_title - 0.14


# ---------------------------------------------------------------------------
# Frame Renderer Dispatch
# ---------------------------------------------------------------------------
def render_segment_frame(seg: dict, local_f: int) -> np.ndarray:
    kind = seg["kind"]
    d = seg["d"]

    if kind == "harlan_hook":
        return render_harlan_zygarde_hook(local_f, d)
    if kind == "title_slam":
        return render_title_hook_slam(local_f, d)
    if kind == "protag_trio":
        return render_protagonist_trio_showcase(local_f, d)
    if kind == "hero_throw":
        return render_hero_throw_clash(local_f, d)
    if kind == "dual_throw":
        return render_dual_tag_throw(local_f, d)
    if kind == "dual_fixers":
        return render_dual_fixers_stage(local_f, d)
    if kind == "ilana_milotic":
        return render_ilana_milotic_flash(local_f, d)
    if kind == "regional":
        return render_regional_form_card(
            seg["sp"], seg["title"], seg["types"], seg["tcols"],
            seg["accent"], seg["bg"], local_f, d, side=seg.get("side", "right"),
        )
    if kind == "rival_card":
        return render_b2w2_rival_card(
            seg["trainer"], seg["portrait"], seg["speaker"], seg["role"],
            seg["quote"], seg["accent"], seg["bg"], local_f, d,
            f0=seg.get("f0", 0), f1=seg.get("f1", 15),
            side=seg.get("side", "right"),
        )
    if kind == "ebdx_vs":
        return load_ebdx_vs_widescreen(seg["clip"], seg["f0"] + local_f)
    if kind == "pano":
        t = local_f / float(max(1, d - 1))
        arr = render_pano_tilt(
            seg["rel"], t, seg["y0"], seg["y1"],
            x_start=seg.get("x0", 16), x_end=seg.get("x1", 16),
            blackout_at=seg.get("blackout_at"),
        )
        if "loc" in seg:
            la = min(ease_out(local_f / 8.0), ease_out((d - 1 - local_f) / 8.0))
            arr = composite_location_tag(arr, seg["loc"], la)
        return arr
    if kind == "clip":
        if "frame_seq" in seg:
            seq = seg["frame_seq"]
            src_f = seq[min(local_f, len(seq) - 1)]
        else:
            src_f = seg.get("f0", 0) + local_f
        arr = load_clip_frame(
            seg["root"], seg["clip"], src_f,
            vig=seg.get("vig", VIG_SOFT), crop_box=seg.get("crop_box"),
        )
        if "dark_grade" in seg:
            dg = float(seg["dark_grade"])
            fa = arr.astype(np.float32)
            if seg.get("blackout_grid"):
                # Suppress lit cyan road circuit strips so the powered-down Lumen grid reads as a real blackout!
                cyan_mask = (fa[:, :, 2] > 128.0) & (fa[:, :, 1] > 124.0) & (fa[:, :, 0] < 108.0)
                fa[cyan_mask] *= np.array([0.46, 0.34, 0.38], dtype=np.float32)
                # Desaturate 32% into cold midnight navy
                luma = 0.299 * fa[:, :, 0] + 0.587 * fa[:, :, 1] + 0.114 * fa[:, :, 2]
                fa = fa * 0.68 + luma[:, :, None] * 0.32
            tint = np.array([dg * 0.84, dg * 0.92, min(1.0, dg * 1.16)], dtype=np.float32)
            arr = np.clip(fa * tint[None, None, :], 0, 255).astype(np.uint8)
        if "loc" in seg:
            la = min(ease_out(local_f / 8.0), ease_out((d - 1 - local_f) / 8.0))
            arr = composite_location_tag(arr, seg["loc"], la)
        if "portrait_bar" in seg:
            pfn, spk, lns, acc, side, ps, pe = seg["portrait_bar"]
            if ps <= local_f <= pe:
                pa = min(ease_out((local_f - ps) / 6.0), ease_out((pe - local_f) / 6.0))
                arr = composite_portrait_dialogue(arr, pfn, spk, lns, acc, pa, side=side)
        if seg.get("flash_end") and local_f >= d - 8:
            ft = (local_f - (d - 8)) / 7.0
            arr = np.clip(arr.astype(np.float32) * (1.0 - ft * 0.85) + 255.0 * (ft * 0.85), 0, 255).astype(np.uint8)
        if seg.get("fade_in", 0) > 0 and local_f < seg["fade_in"]:
            arr = fade_from_black(arr, ease_in_out(local_f / float(seg["fade_in"])))
        if seg.get("fade_out", 0) > 0 and local_f >= d - seg["fade_out"]:
            arr = fade_from_black(arr, ease_in_out((d - 1 - local_f) / float(seg["fade_out"])))
        return arr
    if kind == "quote":
        hold_tail = seg.get("hold_black_tail", 0)
        vis_d = d - hold_tail
        if local_f >= vis_d:
            return np.full((H, W, 3), (4, 5, 8), dtype=np.uint8)
        fi = ease_in_out(local_f / 8.0)
        fo = ease_in_out((vis_d - 1 - local_f) / 8.0)
        return render_quote_card(seg["lines"], seg["attr"], min(fi, fo))
    if kind == "title":
        return render_title_finale(local_f, d)
    raise ValueError(f"Unknown kind: {kind}")


def main():
    os.makedirs(os.path.dirname(OUT_MP4), exist_ok=True)
    os.makedirs(QA_DIR, exist_ok=True)

    plan, total_frames = build_timeline_plan()
    total_s = total_frames / FPS
    print(f"=== BUILDING ACT I B2W2 HYPE TRAILER V3: {total_frames}f ({total_s:.2f}s @ {FPS}fps) ===")
    for s in plan:
        print(f"  {s['s']/FPS:5.2f}s - {s['e']/FPS:5.2f}s ({s['d']:3d}f) : {s['name']} [{s['kind']}]")

    wav_path = "/tmp/pf_v3_audio.wav"
    tmp_vid = "/tmp/pf_v3_video.mp4"
    t_sil0, t_sil1 = build_audio_master(plan, total_frames, wav_path)

    # STAGE 1: Clean video-only H.264 encode (zero rawvideo+wav timestamp skew!)
    v_cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.0",
        "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        tmp_vid,
    ]
    proc = subprocess.Popen(v_cmd, stdin=subprocess.PIPE)

    qa_frames = {}
    qa_targets = set()
    for seg in plan:
        mid = (seg["s"] + seg["e"]) // 2
        qa_targets.add(mid)
        if seg["name"] == "m3_skyline_blackout":
            qa_targets.add(seg["e"] - 4)
        elif seg["name"] == "m5_title_finale":
            qa_targets.add(seg["s"] + 135)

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
            gf += 1

    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("Video encode failed")

    # STAGE 2: Universal clean MP4 mux (44.1kHz AAC-LC 192k, broadcast-safe true peak <= -1.5 dBTP, pts>0, mp42 + faststart!)
    mux_cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-i", tmp_vid, "-i", wav_path,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy",
        "-c:a", "aac", "-profile:a", "aac_low", "-ar", str(SR), "-ac", "2", "-b:a", "192k",
        "-af", "aformat=sample_fmts=fltp,highpass=f=28,lowpass=f=18500,alimiter=limit=-2.4dB:attack=1.5:release=35:level=disabled,aresample=async=1:first_pts=0",
        "-avoid_negative_ts", "make_zero",
        "-brand", "mp42", "-movflags", "+faststart",
        "-shortest",
        OUT_MP4,
    ]
    subprocess.check_call(mux_cmd)

    # Generate 4 compact JPEG QA sheets across the entire trailer
    ordered = sorted(qa_frames.items())
    chunk = math.ceil(len(ordered) / 4)
    for si in range(4):
        sub = ordered[si * chunk : (si + 1) * chunk]
        if not sub: continue
        cols = 2
        rows = math.ceil(len(sub) / cols)
        tw, th = 560, 315
        sheet = Image.new("RGB", (cols * tw + 12, rows * (th + 22) + 8), (16, 16, 20))
        dr = ImageDraw.Draw(sheet)
        for k, (fnum, (nm, arr)) in enumerate(sub):
            r, c = k // cols, k % cols
            im = Image.fromarray(arr, "RGB").resize((tw, th), Image.LANCZOS)
            x0, y0 = 4 + c * (tw + 4), 4 + r * (th + 22)
            sheet.paste(im, (x0, y0 + 18))
            dr.text((x0 + 4, y0 + 2), f"t={fnum/FPS:5.2f}s (f={fnum:4d}) | {nm}", fill=(242, 242, 248))
        sp = os.path.join(QA_DIR, f"v3_qa_sheet_{si+1}.jpg")
        sheet.save(sp, "JPEG", quality=84)
        print(f"WROTE {sp} ({os.path.getsize(sp)} bytes)")

    # Final audio/video verification report
    print("\n=== FINAL V3 MP4 & AUDIO COMPATIBILITY AUDIT ===")
    info = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration,size,format_name:stream=codec_name,profile,width,height,r_frame_rate,sample_rate,channels,extradata_size,start_pts",
         "-of", "compact", OUT_MP4],
        text=True,
    )
    print(info.strip())
    raw_mp4 = subprocess.check_output(["ffmpeg", "-v", "error", "-i", OUT_MP4, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"])
    x = np.frombuffer(raw_mp4, dtype=np.float32).reshape(-1, 2)
    clips = int(np.sum(np.abs(x) >= 0.999))
    print(f"MP4_SAMPLES={len(x)} ({len(x)/SR:.2f}s), CLIPS={clips}")
    for s in range(0, int(len(x) / SR), 5):
        seg = x[s * SR : (s + 5) * SR]
        rms = 20 * math.log10(float(np.sqrt(np.mean(seg ** 2) + 1e-12)))
        pk = 20 * math.log10(float(np.max(np.abs(seg)) + 1e-12))
        print(f"  {s:2d}-{s+5:2d}s: RMS={rms:6.1f} dBFS | PK={pk:6.1f} dBFS")


if __name__ == "__main__":
    main()
