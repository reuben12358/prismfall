#!/usr/bin/env python3
"""
Pokémon Prismfall — Original Act I Story Trailer ("Before the Ice Breaks")
100% original show-don't-tell cinema built directly from Story Reboot Rev 2.1 Act I
and native live mkxp-z 640x360 widescreen + EBDX combat captures.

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
AUDIO_BANK = "/tmp/pf_audio_bank/Audio"
CC0_SE = "/home/antigravity/reuben12358/prismfall/audio/gemini_cc0/SE"
LOGO_PATH = "/home/antigravity/reuben12358/prismfall/art/out/Graphics/Titles/prismfall_logo.png"
OUT_MP4 = "/home/antigravity/reuben12358/prismfall/media/prismfall_act1_trailer.mp4"
QA_DIR = "/tmp/pf_trailer_qa"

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


# ---------------------------------------------------------------------------
# Precomputed masks & assets
# ---------------------------------------------------------------------------
def make_vignette(strength: float = 0.20, bottom_kill: bool = False, tr_quiet: bool = False) -> np.ndarray:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W * 0.5) / (W * 0.5)
    ny = (yy - H * 0.5) / (H * 0.5)
    r2 = nx * nx + ny * ny
    vig = 1.0 - strength * np.clip((r2 - 0.55) / 1.15, 0.0, 1.0) ** 1.6
    if bottom_kill:
        # Reach 100% solid midnight by y = H - 36 to completely eliminate bottom reef-foam edge
        by = np.clip((yy - (H - 132)) / 96.0, 0.0, 1.0)
        vig *= (1.0 - 1.0 * (by ** 1.55))
    if tr_quiet:
        # Gently quiet asymmetric top-right pier stub on twilight bay
        tx = np.clip((xx - 1340.0) / 580.0, 0.0, 1.0)
        ty = np.clip((260.0 - yy) / 260.0, 0.0, 1.0)
        vig *= (1.0 - 0.72 * (tx ** 1.4) * (ty ** 1.3))
    return vig[:, :, None]


def make_title_center_scrim() -> np.ndarray:
    """Soft centered elliptical dark dimming mask behind Title + Subtitle + CTA lockup."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx = (xx - W * 0.5) / 800.0
    dy = (yy - 560.0) / 380.0
    d2 = dx * dx + dy * dy
    scrim = np.exp(-1.50 * d2) * 0.58
    return scrim[:, :, None]


def make_scrim_mask() -> np.ndarray:
    """Feathered dark scrim along bottom 268px for crisp YouTube-safe subtitle legibility."""
    yy = np.arange(H, dtype=np.float32)[:, None]
    alpha = np.clip((yy - (H - 270)) / 245.0, 0.0, 1.0) ** 1.45 * 0.78
    return alpha[:, :, None]


def make_whisper_scrim() -> np.ndarray:
    """Subtle feathered bottom-left corner gradient for 'Velmora · Spring' whisper."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    fx = np.clip((680.0 - xx) / 680.0, 0.0, 1.0) ** 1.25
    fy = np.clip((yy - (H - 255.0)) / 255.0, 0.0, 1.0) ** 1.25
    return (fx * fy * 0.72)[:, :, None]


VIG_SOFT = make_vignette(0.20)
VIG_BATTLE = make_vignette(0.12)
VIG_TITLE = make_vignette(0.30, bottom_kill=True, tr_quiet=True)
TITLE_CENTER_SCRIM = make_title_center_scrim()
SUB_SCRIM = make_scrim_mask()
WHISPER_SCRIM = make_whisper_scrim()


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


F_QUOTE = load_font(SERIF_REG, 48)
F_QUOTE_SM = load_font(SERIF_REG, 44)
F_SUB = load_font(SERIF_REG, 42)
F_ATTR = load_font(SANS_REG, 24)
F_WHISPER = load_font(SERIF_REG, 30)
F_SUBTITLE_ACT = load_font(SERIF_REG, 32)
F_CTA = load_font(SANS_BOLD, 24)
F_URL = load_font(SANS_REG, 22)


def prepare_logo() -> Image.Image:
    """Exact 2x integer nearest-neighbor Prismfall logo with clean feathered ambient shadow."""
    raw = Image.open(LOGO_PATH).convert("RGBA")
    lw, lh = raw.size  # 336 x 177
    up = raw.resize((lw * 2, lh * 2), Image.NEAREST)  # 672 x 354
    pad = 48
    canvas = Image.new("RGBA", (up.width + pad * 2, up.height + pad * 2), (0, 0, 0, 0))
    alpha = up.split()[3]
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sh_fill = Image.new("RGBA", up.size, (3, 5, 14, 220))
    shadow.paste(sh_fill, (pad, pad + 10), alpha)
    shadow = shadow.filter(ImageFilter.GaussianBlur(16))
    canvas = Image.alpha_composite(canvas, shadow)
    canvas.paste(up, (pad, pad), up)
    return canvas


LOGO_IMG = prepare_logo()


# ---------------------------------------------------------------------------
# Frame loaders (pixel-exact nearest-neighbor upscaling, zero black pillars!)
# ---------------------------------------------------------------------------
_CLIP_CACHE = {}


def list_frames(folder: str):
    if folder not in _CLIP_CACHE:
        fs = sorted(glob.glob(os.path.join(folder, "f_*.png")))
        if not fs:
            raise FileNotFoundError(f"No frames in {folder}")
        _CLIP_CACHE[folder] = fs
    return _CLIP_CACHE[folder]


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
    """Exact 4x integer nearest-neighbor from verified 480x270 crop -> 1920x1080."""
    fs = list_frames(os.path.join(LIVE_ROOT, clip_name))
    p = fs[max(0, min(len(fs) - 1, idx))]
    im = Image.open(p).convert("RGB").crop(box).resize((W, H), Image.NEAREST)
    arr = np.asarray(im, dtype=np.float32) * VIG_BATTLE
    return np.clip(arr, 0, 255).astype(np.uint8)


def _extend_band_wings(src_band: np.ndarray, bright_side: str) -> np.ndarray:
    """
    Seamlessly extend a horizontal VS bar band (h x 512 x 3) to (h x 640 x 3)
    keeping center 512px (x=64..576) 100% pixel-exact untouched:
    - Dark obsidian wing: smooth blend into pure dark obsidian (zero jagged sawtooth tiling)
    - Bright speedline wing: 1D horizontal extrusion of outermost 4px speedlines + smooth outer fade
      (zero vertical picket-fence seams!).
    """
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
        r_vig = 0.78 + 0.22 * (ramp_r ** 0.7)
        out[:, 576:640, :] = r_streak * r_vig
    else:
        l_seam = np.clip((np.arange(64, dtype=np.float32) - 54.0) / 10.0, 0.0, 1.0)[None, :, None]
        l_streak = left_col * l_seam + left_edge * (1.0 - l_seam)
        l_vig = 0.78 + 0.22 * (ramp_l ** 0.7)
        out[:, 0:64, :] = l_streak * l_vig
        r_w = np.clip((22.0 - np.arange(64, dtype=np.float32)) / 22.0, 0.0, 1.0)[None, :, None] ** 1.5
        out[:, 576:640, :] = obsidian * (1.0 - r_w) + right_col * r_w

    return np.clip(out, 0, 255).astype(np.uint8)


def load_ebdx_vs_widescreen(clip_name: str, idx: int) -> np.ndarray:
    """
    Full-bleed 1920x1080 B2W2 VS slash with ZERO text/head clipping, ZERO tiling seams,
    and 100% 1:1 pixel-exact center "VS." emblem:
    - Top/bottom starburst bands (y=0..28, 331..360): smoothly widen 512 -> 640 (BICUBIC).
    - Center divider band (y=162..197): lock center "VS." core (x=192..340 -> 256..404)
      1:1 pixel-exact; widen ONLY the outer starburst wings (0..192 -> 0..256, 340..512 -> 404..640)!
    - Top & bottom VS bar bands (y=28..162, 197..331): center 512px stays 100% pixel-exact;
      outer 64px wings use smooth obsidian + pure horizontal speedline extrusion.
    - Upscale exact 3x NEAREST -> 1920x1080!
    """
    fs = list_frames(os.path.join(LIVE_ROOT, clip_name))
    p = fs[max(0, min(len(fs) - 1, idx))]
    im = Image.open(p).convert("RGB").crop((0, 12, 512, 372))
    src = np.asarray(im, dtype=np.uint8)  # 360 x 512 x 3

    out640 = np.empty((360, 640, 3), dtype=np.uint8)

    # 1. Top & bottom radial starburst bands -> clean 1.25x horizontal widen
    for y0, y1 in ((0, 28), (331, 360)):
        band_im = Image.fromarray(src[y0:y1, :, :], "RGB").resize((640, y1 - y0), Image.BICUBIC)
        out640[y0:y1, :, :] = np.asarray(band_im, dtype=np.uint8)

    # 2. Center divider band (y=162..197): 1:1 pixel-exact VS emblem + stretched outer wings ONLY
    y0, y1 = 162, 197
    bh = y1 - y0
    out640[y0:y1, 256:404, :] = src[y0:y1, 192:340, :]
    out640[y0:y1, 0:256, :] = np.asarray(
        Image.fromarray(src[y0:y1, 0:192, :], "RGB").resize((256, bh), Image.BICUBIC), dtype=np.uint8
    )
    out640[y0:y1, 404:640, :] = np.asarray(
        Image.fromarray(src[y0:y1, 340:512, :], "RGB").resize((236, bh), Image.BICUBIC), dtype=np.uint8
    )

    # 3. Top VS bar (y=28..162): dark left / bright speedline right
    out640[28:162, :, :] = _extend_band_wings(src[28:162, :, :], bright_side="right")

    # 4. Bottom VS bar (y=197..331): bright teal left / dark right
    out640[197:331, :, :] = _extend_band_wings(src[197:331, :, :], bright_side="left")

    up = Image.fromarray(out640, "RGB").resize((W, H), Image.NEAREST)
    arr = np.asarray(up, dtype=np.float32) * VIG_BATTLE
    return np.clip(arr, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------------------
# Clean Cinema Typography Overlays (Prestige Serif, Curly Quotes, Zero Slop)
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


def composite_subtitle(frame: np.ndarray, text: str, alpha: float) -> np.ndarray:
    if alpha <= 0.01:
        return frame
    sc = SUB_SCRIM * alpha
    f = frame.astype(np.float32) * (1.0 - sc)
    base = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    a255 = int(round(248 * alpha))
    sa255 = int(round(220 * alpha))
    bbox = dr.textbbox((0, 0), text, font=F_SUB)
    tw = bbox[2] - bbox[0]
    tx = (W - tw) // 2
    ty = H - 148  # Safe above YouTube scrubber bar & statue base
    dr.text((tx + 1, ty + 3), text, font=F_SUB, fill=(4, 6, 12, sa255))
    dr.text((tx, ty), text, font=F_SUB, fill=(246, 242, 234, a255))
    out = Image.alpha_composite(base, ov).convert("RGB")
    return np.asarray(out, dtype=np.uint8)


def composite_location_whisper(frame: np.ndarray, text: str, alpha: float) -> np.ndarray:
    """Minimalist bottom-left hairline location whisper with soft feathered corner scrim."""
    if alpha <= 0.01:
        return frame
    sc = WHISPER_SCRIM * alpha
    f = frame.astype(np.float32) * (1.0 - sc)
    base = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    a = int(round(238 * alpha))
    sa = int(round(225 * alpha))
    x, y = 78, H - 104
    dr.text((x + 1, y + 2), text, font=F_WHISPER, fill=(4, 6, 12, sa))
    dr.text((x, y), text, font=F_WHISPER, fill=(246, 240, 228, a))
    dr.line([(x, y + 44), (x + int(64 * alpha), y + 44)], fill=(224, 194, 130, int(215 * alpha)), width=2)
    return np.asarray(Image.alpha_composite(base, ov).convert("RGB"), dtype=np.uint8)


def render_quote_card(lines: list, attribution: str, alpha: float, warm: bool = True) -> np.ndarray:
    """Stark prestige-cinema quote intertitle on deep midnight-ink canvas."""
    bg_col = (7, 8, 13) if warm else (4, 5, 8)
    im = Image.new("RGBA", (W, H), (*bg_col, 255))
    if alpha > 0.01:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(ov)
        a = int(round(244 * alpha))
        a_attr = int(round(218 * alpha))
        line_h = 74
        total_h = len(lines) * line_h
        y0 = (H - total_h) // 2 - 28
        col = (242, 236, 222, a) if warm else (240, 242, 248, a)
        attr_col = (214, 206, 194, a_attr) if warm else (202, 210, 224, a_attr)
        font = F_QUOTE if len(lines) == 1 else F_QUOTE_SM
        for i, ln in enumerate(lines):
            draw_tracked_text(dr, W // 2, y0 + i * line_h, ln, font, col)
        ry = y0 + total_h + 28
        rw = int(54 * alpha)
        rule_col = (210, 182, 126, int(180 * alpha)) if warm else (164, 178, 204, int(165 * alpha))
        dr.line([(W // 2 - rw, ry), (W // 2 + rw, ry)], fill=rule_col, width=1)
        draw_tracked_text(dr, W // 2, ry + 22, attribution, F_ATTR, attr_col, tracking=7)
        im = Image.alpha_composite(im, ov)
    return np.asarray(im.convert("RGB"), dtype=np.uint8)


def render_title_frame(bg_arr: np.ndarray, t_since_title: float, fade_out_alpha: float = 1.0) -> np.ndarray:
    """
    Official Title Finale over live shimmering Ferrow twilight bay:
    - Soft centered elliptical scrim active FROM logo bloom (clears rock behind 'BREAKS'!)
    - Exact 2x nearest-neighbor prismfall_logo.png gently rising into place
    - Clean tracked 'ACT I · BEFORE THE ICE BREAKS' + shadowed 'PLAYABLE NOW' + shadowed URL
    """
    la = ease_out((t_since_title - 0.15) / 1.35) * fade_out_alpha
    # Dim center water/rock smoothly right as the title rises so every letter pops cleanly
    dim = TITLE_CENTER_SCRIM * la
    bg_dim = np.clip(bg_arr.astype(np.float32) * (1.0 - dim), 0, 255).astype(np.uint8)

    base = Image.fromarray(bg_dim, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    if la > 0.01:
        lift = int(round((1.0 - ease_out((t_since_title - 0.15) / 1.45)) * 18))
        logo = LOGO_IMG.copy()
        if la < 0.999:
            r, g, b, a = logo.split()
            a = a.point(lambda p: int(p * la))
            logo = Image.merge("RGBA", (r, g, b, a))
        lx = (W - logo.width) // 2
        ly = 210 + lift
        ov.alpha_composite(logo, (lx, ly))

    sa = ease_in_out((t_since_title - 1.10) / 0.95) * fade_out_alpha
    if sa > 0.01:
        sy = 648
        rw = int(116 * sa)
        dr.line([(W // 2 - rw, sy - 22), (W // 2 + rw, sy - 22)], fill=(204, 214, 236, int(155 * sa)), width=1)
        draw_tracked_text(dr, W // 2, sy + 2, "ACT I  \u00b7  BEFORE THE ICE BREAKS", F_SUBTITLE_ACT, (4, 6, 14, int(220 * sa)), tracking=6)
        draw_tracked_text(dr, W // 2, sy, "ACT I  \u00b7  BEFORE THE ICE BREAKS", F_SUBTITLE_ACT, (242, 244, 250, int(248 * sa)), tracking=6)

    ca = ease_in_out((t_since_title - 2.45) / 0.90) * fade_out_alpha
    if ca > 0.01:
        cy = 776
        draw_tracked_text(dr, W // 2, cy + 2, "PLAYABLE NOW", F_CTA, (4, 6, 14, int(215 * ca)), tracking=9)
        draw_tracked_text(dr, W // 2, cy, "PLAYABLE NOW", F_CTA, (232, 206, 148, int(245 * ca)), tracking=9)
        # Crisp shadowed URL line
        draw_tracked_text(dr, W // 2, cy + 46, "reuben12358.github.io/prismfall-play", F_URL, (4, 6, 14, int(205 * ca)), tracking=2)
        draw_tracked_text(dr, W // 2, cy + 44, "reuben12358.github.io/prismfall-play", F_URL, (206, 216, 234, int(232 * ca)), tracking=2)

    out = Image.alpha_composite(base, ov).convert("RGB")
    return np.asarray(out, dtype=np.uint8)


def blend(a: np.ndarray, b: np.ndarray, t: float) -> np.ndarray:
    t = max(0.0, min(1.0, t))
    if t <= 0.0:
        return a
    if t >= 1.0:
        return b
    return (a.astype(np.float32) * (1.0 - t) + b.astype(np.float32) * t).astype(np.uint8)


def fade_from_black(a: np.ndarray, t: float, bg=(5, 7, 12)) -> np.ndarray:
    t = max(0.0, min(1.0, t))
    if t >= 1.0:
        return a
    b = np.full_like(a, bg, dtype=np.float32)
    return (b * (1.0 - t) + a.astype(np.float32) * t).astype(np.uint8)


# ---------------------------------------------------------------------------
# Master Timeline (Exact 30fps Frame Table — ZERO Freeze Frames, 100% Live!)
# ---------------------------------------------------------------------------
def build_timeline_plan():
    T = []
    cur = 0

    def add(dur_f, name, **kw):
        nonlocal cur
        seg = {"name": name, "s": cur, "e": cur + dur_f, "d": dur_f, **kw}
        T.append(seg)
        cur += dur_f
        return seg

    # MOVEMENT I — SPRING ON THE COAST
    add(88, "w01_dovetail", kind="wide", clip="w01_dovetail", fade_in=18, whisper=("Velmora  \u00b7  Spring", 14, 72))
    add(87, "w02_ferrow_pier", kind="wide", clip="w02_ferrow_pier", xfade_prev=10)
    add(87, "w03_saltmere_orin", kind="wide", clip="w03_saltmere_orin", xfade_prev=10, fade_out=12)
    add(114, "q1_orin_balance", kind="quote",
        lines=["\u201cEverything in Velmora leans on an old balance.", "When it shifts, the small Pok\u00e9mon feel it first.\u201d"],
        attr="ORIN VEY", warm=True)

    # MOVEMENT II — OUT OF SEASON & THE SUBTERRANEAN HUM
    add(87, "w04_frostwick_blizzard", kind="wide", clip="w04_frostwick_blizzard", fade_in=6)
    add(86, "w05_ebbmouth_fog", kind="wide", clip="w05_ebbmouth_fog")
    add(86, "w06_gossamer_shrine", kind="wide", clip="w06_gossamer_shrine", xfade_prev=8)
    add(95, "w07_lumen_blackout", kind="wide", clip="w07_lumen_blackout",
        subtitle=("\u201cSomebody\u2019s cutting straight into Plate Vault 952.\u201d", 46, 94))

    # MOVEMENT III — LIGHTS OUT IN LUMEN · LIVE EBDX COMBAT CLIMAX
    add(57, "e01_dorian_hat", kind="ebdx", clip="clip08_ebdx_dorian", f0=185, box=(16, 12, 496, 282), flash_in=4)
    add(90, "e02_dorian_flame", kind="ebdx", clip="clip08_ebdx_dorian", f0=872, box=(16, 18, 496, 288))
    add(36, "e03_tamsin_vs", kind="ebdx_vs", clip="clip09_ebdx_tamsin", f0=74)
    add(36, "e04_rook_vs", kind="ebdx_vs", clip="clip07_ebdx_rook", f0=100)
    add(48, "e05_rook_dclaw", kind="ebdx", clip="clip07_ebdx_rook", f0=562, box=(16, 14, 496, 284))
    add(87, "w08_vault_standoff", kind="wide", clip="w08_vault_standoff")
    add(57, "e06_tag_tbolt", kind="ebdx", clip="clip10_ebdx_vault_tag", f0=292, box=(16, 16, 496, 286))
    add(68, "e07_tag_flame_ko", kind="ebdx", clip="clip10_ebdx_vault_tag", f0=422, box=(16, 16, 496, 286))

    # MOVEMENT IV — SIX TO ZERO IN THE RAIN -> MUSIC CUTS DEAD!
    add(96, "w09_reid_rain", kind="wide", clip="w09_reid_rain",
        subtitle=("\u201cYou stood in the doorway. That\u2019s all it took.\u201d", 34, 93), fade_out=10)
    add(12, "dark_breath", kind="black")
    add(93, "w10_reid_bench", kind="wide", clip="w10_reid_bench", fade_in=14)

    # MOVEMENT V — THE SMILING SAVIOR · 4-BEAT KULESHOV · 1.8s SILENCE · TITLE
    add(94, "w11_morning_orin", kind="wide", clip="w11_morning_orin", xfade_prev=10)
    # 4-beat silent Kuleshov callback (clean pre-flash Vault + crisp 1.35x punch-in on Orin/Tessa!)
    add(15, "k1_orin_breakwater", kind="wide_slice", clip="w03_saltmere_orin", f0=48, shutter=2)
    add(15, "k2_gossamer_raid", kind="wide_slice", clip="w06_gossamer_shrine", f0=50, shutter=2)
    add(15, "k3_vault_ilana", kind="wide_slice", clip="w08_vault_standoff", f0=22, shutter=2)
    add(15, "k4_morning_tessa", kind="wide_slice", clip="w11_morning_orin", f0=74, shutter=2, punch_box=(80, 45, 560, 315))
    add(108, "q2_orin_dark", kind="quote",
        lines=["\u201cNo city in Velmora should ever wake up in the dark again.\u201d"],
        attr="ORIN VEY", warm=False, hold_black_tail=24)
    add(210, "w12_title_finale", kind="title", clip="w12_dusk_coast")

    return T, cur


# ---------------------------------------------------------------------------
# Authentic 5-Movement Prismfall Soundtrack & Sample-Exact SFX Master (48kHz)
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
    """Transparent tanh soft-knee ceiling above `knee`, capped strictly at `ceil` (<= -1.7 dBFS)."""
    ax = np.abs(x)
    over = ax > knee
    if not np.any(over):
        return x
    head = ceil - knee
    out = x.copy()
    excess = (ax[over] - knee) / head
    out[over] = np.sign(x[over]) * (knee + head * np.tanh(excess))
    return out


def build_audio_master(plan: list, total_frames: int, out_wav: str):
    total_s = total_frames / FPS
    by = {s["name"]: s for s in plan}
    t_of = lambda name, off_f=0: (by[name]["s"] + off_f) / FPS

    n_samples = int(round(total_s * SR))
    master = np.zeros((n_samples, 2), dtype=np.float32)

    # --- MOVEMENT I: Warm Coastal Arrival ---
    t_m2 = t_of("w04_frostwick_blizzard")
    ferry = load_audio(f"{AUDIO_BANK}/BGM/Intro - Last Ferry.ogg", 0.0, t_m2 + 0.3)
    mix_at(master, ferry, 0.0, gain_db=-3.0, fi_s=1.1, fo_s=0.45)

    harbor = load_looped_audio(f"{AUDIO_BANK}/BGS/Saltmere Harbor.ogg", t_of("q1_orin_balance") + 0.6)
    mix_at(master, harbor, 0.0, gain_db=-16.0, fi_s=0.9, fo_s=1.2)

    # --- MOVEMENT II: Seasons Breaking & Escalating Subterranean Hum ---
    t_m3 = t_of("e01_dorian_hat")
    m2_dur = t_m3 - t_m2
    myst = load_audio(f"{AUDIO_BANK}/BGM/Mood - Mystery.ogg", 2.8, m2_dur + 0.1)
    mix_at(master, myst, t_m2, gain_db=-2.5, fi_s=0.15, fo_s=0.20)

    wind_dur = t_of("w06_gossamer_shrine") - t_m2 + 0.4
    wind = load_looped_audio(f"{AUDIO_BANK}/BGS/Wind - Isenmar.ogg", wind_dur)
    mix_at(master, wind, t_m2, gain_db=-11.5, fi_s=0.12, fo_s=0.7)

    t_hum0 = t_of("w06_gossamer_shrine")
    hum_dur = t_m3 - t_hum0
    hum1 = load_looped_audio(f"{AUDIO_BANK}/BGS/Glassfall Bleed.ogg", hum_dur, lowpass_hz=260)
    hum2 = load_looped_audio(f"{AUDIO_BANK}/BGS/Machinery - Zenith.ogg", hum_dur, lowpass_hz=210)
    ramp_hum = np.linspace(0.28, 1.25, len(hum1), dtype=np.float32)[:, None]
    mix_at(master, hum1 * ramp_hum, t_hum0, gain_db=-11.0, fi_s=0.6, fo_s=0.15)
    mix_at(master, hum2 * ramp_hum, t_hum0, gain_db=-13.0, fi_s=0.8, fo_s=0.15)

    t_snap1 = t_of("w07_lumen_blackout", 26)
    t_snap2 = t_of("w07_lumen_blackout", 39)
    det_click = load_audio(f"{CC0_SE}/PF_SFX_DetonateClick.ogg")
    bell_brk = load_audio(f"{CC0_SE}/PF_Bell_Break.ogg")
    bass_imp = load_audio(f"{CC0_SE}/Void Eat Bass Implosion.ogg")
    mix_at(master, det_click, t_snap1, gain_db=-3.5)
    mix_at(master, det_click, t_snap2, gain_db=-2.5)
    mix_at(master, bell_brk, t_snap2, gain_db=-7.5, fo_s=0.4)
    mix_at(master, bass_imp, t_snap2, gain_db=-5.0, fo_s=0.3)

    rain_blk = load_looped_audio(f"{AUDIO_BANK}/BGS/Rain.ogg", t_m3 - t_snap2 + 0.1)
    mix_at(master, rain_blk, t_snap2, gain_db=-12.5, fi_s=0.18, fo_s=0.15)

    # --- MOVEMENT III: Blistering Live EBDX Combat Climax ---
    t_m4 = t_of("w09_reid_rain")
    m3_dur = t_m4 - t_m3
    battle_bgm = load_audio(f"{AUDIO_BANK}/BGM/Battle trainer.ogg", 0.0, m3_dur)
    mix_at(master, battle_bgm, t_m3, gain_db=-1.5, fi_s=0.04, fo_s=0.04)

    vs_sfx = load_audio(f"{CC0_SE}/VS Cutin Lightning.ogg")
    titan_sfx = load_audio(f"{CC0_SE}/PF_SFX_TitanLightning.ogg")
    bflash_sfx = load_audio(f"{CC0_SE}/PF_SFX_BlackFlash.ogg")
    # Rebalanced SFX transients so master reaches -16.0 LUFS cleanly without peak starvation
    mix_at(master, vs_sfx, t_of("e03_tamsin_vs", 2), gain_db=-7.5)
    mix_at(master, vs_sfx, t_of("e04_rook_vs", 2), gain_db=-7.0)
    mix_at(master, titan_sfx, t_of("w08_vault_standoff", 45), gain_db=-6.5, fo_s=0.5)
    mix_at(master, bflash_sfx, t_of("e07_tag_flame_ko", 48), gain_db=-5.0, fo_s=0.25)

    # --- MOVEMENT IV: MUSIC CUTS DEAD! Cold Rain + Double Poké Ball Recall Chimes ---
    t_bench = t_of("w10_reid_bench")
    rain_reid = load_looped_audio(f"{AUDIO_BANK}/BGS/Rain.ogg", t_bench - t_m4 + 0.6)
    mix_at(master, rain_reid, t_m4, gain_db=-8.5, fi_s=0.08, fo_s=0.9)

    recall_sfx = load_audio(f"{AUDIO_BANK}/SE/Battle recall.ogg")
    mix_at(master, recall_sfx, t_of("w09_reid_rain", 9), gain_db=-2.5)
    mix_at(master, recall_sfx, t_of("w09_reid_rain", 22), gain_db=-2.5)

    # --- MOVEMENT IVb & V: Sparse Solo Piano (Ending - Homecoming.ogg) ---
    t_title = t_of("w12_title_finale")
    t_sil_start = t_title - 1.80
    piano_dur = max(0.5, t_sil_start - t_bench)
    piano = load_audio(f"{AUDIO_BANK}/BGM/Ending - Homecoming.ogg", 0.0, piano_dur)
    mix_at(master, piano, t_bench, gain_db=+0.8, fi_s=0.45, fo_s=0.75)

    k_pulse = load_audio(f"{CC0_SE}/Void Eat Bass Implosion.ogg", 0.0, 0.35, lowpass_hz=150)
    for kname in ("k1_orin_breakwater", "k2_gossamer_raid", "k3_vault_ilana", "k4_morning_tessa"):
        mix_at(master, k_pulse, t_of(kname, 0), gain_db=-10.5, fi_s=0.01, fo_s=0.22)

    # ENFORCE EXACT 1.80s DIGITAL-ZERO SILENCE right before Title drop
    s_sil0 = int(round(t_sil_start * SR))
    s_sil1 = int(round(t_title * SR))
    s_fade = int(round(0.08 * SR))
    if s_sil0 > s_fade:
        master[s_sil0 - s_fade : s_sil0] *= np.linspace(1.0, 0.0, s_fade, dtype=np.float32)[:, None]
    master[s_sil0:s_sil1] = 0.0

    # --- OFFICIAL TITLE DROP: Title - Prismfall.ogg + quiet twilight waves ---
    title_dur = total_s - t_title
    title_bgm = load_audio(f"{AUDIO_BANK}/BGM/Title - Prismfall.ogg", 0.0, title_dur)
    mix_at(master, title_bgm, t_title, gain_db=-0.5, fi_s=0.18, fo_s=1.35)
    twilight_sea = load_looped_audio(f"{AUDIO_BANK}/BGS/Saltmere Harbor.ogg", title_dur)
    mix_at(master, twilight_sea, t_title, gain_db=-18.5, fi_s=0.6, fo_s=1.4)

    # Measure integrated LUFS, push cleanly to -16.0 LUFS with transparent soft-knee ceiling (-1.8 dBFS)
    tmp_raw = "/tmp/pf_audio_pre.wav"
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
    gain_lin = 10.0 ** (delta_db / 20.0)
    master = soft_knee_limit(master * gain_lin, knee=0.68, ceil=0.81)
    # Re-assert exact digital-zero silence samples
    master[s_sil0:s_sil1] = 0.0

    write_wav_16bit(out_wav, master)
    print(f"AUDIO MASTERED: pre_LUFS={i_lufs:.2f} -> gain={delta_db:+.2f} dB, peak={20*math.log10(float(np.max(np.abs(master)))+1e-9):.2f} dBFS, sil=[{t_sil_start:.2f}s..{t_title:.2f}s] exact_zero={bool(np.all(master[s_sil0:s_sil1]==0))}")
    return t_sil_start, t_title


def write_wav_16bit(path: str, stereo: np.ndarray):
    import wave
    clipped = np.clip(stereo, -0.999, 0.999)
    pcm = (clipped * 32767.0).astype("<i2")
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


# ---------------------------------------------------------------------------
# Render Frame Sequence -> Direct FFmpeg Pipe (Zero Disk Bloat, 30.000fps)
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
        return render_quote_card(seg["lines"], seg["attr"], min(fi, fo), warm=seg.get("warm", True))

    if kind == "wide":
        arr = load_wide_frame(seg["clip"], local_f)
        if "whisper" in seg:
            wtxt, ws, we = seg["whisper"]
            if ws <= local_f <= we:
                wa = min(ease_in_out((local_f - ws) / 12.0), ease_in_out((we - local_f) / 14.0))
                arr = composite_location_whisper(arr, wtxt, wa)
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
        arr = load_ebdx_crop(seg["clip"], seg["f0"] + local_f, seg["box"])
        if seg.get("flash_in", 0) > 0 and local_f < seg["flash_in"]:
            w_t = 1.0 - (local_f / float(seg["flash_in"]))
            white = np.full_like(arr, (220, 240, 255))
            arr = blend(arr, white, w_t * 0.75)
        return arr

    if kind == "ebdx_vs":
        return load_ebdx_vs_widescreen(seg["clip"], seg["f0"] + local_f)

    if kind == "title":
        t_s = local_f / float(FPS)
        if local_f < 135:
            bg = load_wide_frame(seg["clip"], local_f, vig=VIG_TITLE)
        else:
            bg = load_wide_frame(seg["clip"], 134, vig=VIG_TITLE)
        dark_bg = np.full((H, W, 3), (5, 7, 14), dtype=np.uint8)
        if t_s > 3.5:
            dt = ease_in_out((t_s - 3.5) / 1.4)
            bg = blend(bg, dark_bg, dt * 0.88)
        if local_f < 17:
            bg = fade_from_black(bg, ease_in_out(local_f / 16.0), bg=(4, 5, 8))
        fo = 1.0
        if local_f >= d - 36:
            fo = ease_in_out((d - 1 - local_f) / 35.0)
            bg = fade_from_black(bg, fo, bg=(4, 5, 8))
        return render_title_frame(bg, t_s, fade_out_alpha=fo)

    raise ValueError(f"Unknown kind: {kind}")


def main():
    os.makedirs(os.path.dirname(OUT_MP4), exist_ok=True)
    os.makedirs(QA_DIR, exist_ok=True)

    plan, total_frames = build_timeline_plan()
    total_s = total_frames / FPS
    print(f"=== BUILDING ORIGINAL PRISMFALL ACT I TRAILER (POLISHED): {total_frames} frames ({total_s:.2f}s @ {FPS}fps) ===")
    for s in plan:
        print(f"  {s['s']/FPS:5.2f}s - {s['e']/FPS:5.2f}s ({s['d']:3d}f) : {s['name']}")

    wav_path = "/tmp/pf_act1_original_audio.wav"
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
        if seg["name"] == "w07_lumen_blackout":
            qa_targets.add(seg["s"] + 26)
            qa_targets.add(seg["s"] + 62)
        elif seg["name"] == "w09_reid_rain":
            qa_targets.add(seg["s"] + 9)
            qa_targets.add(seg["s"] + 58)
        elif seg["name"] == "w12_title_finale":
            qa_targets.add(seg["s"] + 50)
            qa_targets.add(seg["s"] + 115)
            qa_targets.add(seg["s"] + 150)

    fullres_targets = {
        "full_dovetail_whisper": (next(s["s"] for s in plan if s["name"] == "w01_dovetail") + 42),
        "full_tamsin_vs": (next(s["s"] for s in plan if s["name"] == "e03_tamsin_vs") + 18),
        "full_rook_vs": (next(s["s"] for s in plan if s["name"] == "e04_rook_vs") + 18),
        "full_vault_standoff": (next(s["s"] for s in plan if s["name"] == "w08_vault_standoff") + 30),
        "full_quote_orin1": (next(s["s"] for s in plan if s["name"] == "q1_orin_balance") + 55),
        "full_reid_rain_sub": (next(s["s"] for s in plan if s["name"] == "w09_reid_rain") + 60),
        "full_k3_vault": (next(s["s"] for s in plan if s["name"] == "k3_vault_ilana") + 6),
        "full_k4_punch": (next(s["s"] for s in plan if s["name"] == "k4_morning_tessa") + 6),
        "full_title_logo": (next(s["s"] for s in plan if s["name"] == "w12_title_finale") + 100),
        "full_title_cta": (next(s["s"] for s in plan if s["name"] == "w12_title_finale") + 145),
    }
    fullres_rev = {v: k for k, v in fullres_targets.items()}

    prev_tail_frames = {}
    global_f = 0
    for idx, seg in enumerate(plan):
        xf = seg.get("xfade_prev", 0)
        prev_seg = plan[idx - 1] if idx > 0 else None
        for lf in range(seg["d"]):
            frame = render_segment_frame(seg, lf)
            if xf > 0 and lf < xf and prev_seg is not None:
                prev_last = prev_tail_frames[prev_seg["name"]]
                frame = blend(prev_last, frame, ease_in_out((lf + 1) / float(xf + 1)))
            if lf == seg["d"] - 1:
                prev_tail_frames[seg["name"]] = frame

            proc.stdin.write(frame.tobytes())

            if global_f in qa_targets:
                qa_frames[global_f] = (seg["name"], frame.copy())
            if global_f in fullres_rev:
                Image.fromarray(frame, "RGB").save(os.path.join(QA_DIR, f"{fullres_rev[global_f]}.jpg"), "JPEG", quality=92)
            global_f += 1

    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg failed with code {rc}")

    ordered = sorted(qa_frames.items())
    chunk = math.ceil(len(ordered) / 3)
    for si in range(3):
        sub = ordered[si * chunk : (si + 1) * chunk]
        if not sub:
            continue
        cols = 2
        rows = math.ceil(len(sub) / cols)
        tw, th = 560, 315
        sheet = Image.new("RGB", (cols * tw + 12, rows * (th + 22) + 8), (16, 16, 20))
        dr = ImageDraw.Draw(sheet)
        for k, (gf, (nm, arr)) in enumerate(sub):
            r, c = k // cols, k % cols
            im = Image.fromarray(arr, "RGB").resize((tw, th), Image.LANCZOS)
            x0 = 4 + c * (tw + 4)
            y0 = 4 + r * (th + 22)
            sheet.paste(im, (x0, y0 + 18))
            dr.text((x0 + 4, y0 + 2), f"t={gf/FPS:5.2f}s (f={gf:4d}) | {nm}", fill=(240, 240, 240))
        sp = os.path.join(QA_DIR, f"trailer_qa_{si+1}.jpg")
        sheet.save(sp, "JPEG", quality=86)
        print(f"WROTE {sp} ({os.path.getsize(sp)} bytes)")

    print("\n=== FINAL MP4 AUDIT ===")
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
        ("Mvt1_Spring", 1.0, 12.0),
        ("Mvt2_HumStorm", 12.8, 24.0),
        ("Mvt3_EBDX_Climax", 24.5, 40.0),
        ("Mvt4_Rain_Recall", 40.5, 43.4),
        ("Mvt5_Piano_Orin", 44.0, 52.0),
        ("Mvt5_Silence", t_sil0 + 0.05, t_sil1 - 0.05),
        ("Mvt5_Title", t_sil1 + 0.5, total_s - 1.5),
    ]:
        seg = x[int(a_s * SR) : int(b_s * SR)]
        rms = 20 * math.log10(float(np.sqrt(np.mean(seg ** 2) + 1e-12)))
        pk = 20 * math.log10(float(np.max(np.abs(seg)) + 1e-12))
        print(f"  {label:18s} ({a_s:4.1f}s..{b_s:4.1f}s): RMS={rms:6.1f} dBFS | Peak={pk:6.1f} dBFS")


if __name__ == "__main__":
    main()
