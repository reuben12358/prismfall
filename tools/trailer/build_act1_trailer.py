#!/usr/bin/env python3
"""Pokémon Prismfall — Act I Official Story Teaser Trailer ("Before the Ice Breaks") [v2].

Built from a frame-by-frame forensic study of Janichroma's Pokémon Rejuvenation
v13 ("Vague Clarity"), v13.5 ("Karma Files"), and v14 ("Farewell Concert") teasers,
and refined through a 28-beat ruthless film-editor Visual QA pass:
  - Native 1920x1080 16:9 full-bleed cinema framing, 30fps, 76.0s runtime.
  - 100% Active Story Reboot Rev 2.1 Act I canon (Ch 1-4: Ferrow's Landing ->
    Saltmere -> Briarwick -> Frostwick -> Ebbmouth -> Lumen City Plate Vault 952).
    ZERO pre-reboot names or assets.
  - 100% SHOW, DON'T TELL: zero marketing bullet lists, zero stat/feature boasts,
    zero PowerPoint character-bio cards, zero narrator lore-dumps.
  - Zero floating square portrait stickers, zero mid-air chopped torsos (all VS busts
    grounded flush to y=1080), zero perspective mismatches, exact center-locked
    Golden 8-Point Sunburst & Tide-Stone-to-Zap-Vault monolith match cuts.
"""
import math
import multiprocessing as mp
import os
import subprocess
import wave

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, "art", "out", "Graphics")
SE_CC0 = os.path.join(ROOT, "audio", "gemini_cc0", "SE")
BGS_CC0 = os.path.join(ROOT, "audio", "gemini_cc0", "BGS")
AUDIO_BANK = "/tmp/pf_audio_bank"
CLEAN_MAPS = "/tmp/pf_act1_audit/clean_maps"
OUT_TMP = "/tmp/pf_act1_trailer"
OUT_MP4 = os.path.join(ROOT, "media", "prismfall_act1_trailer.mp4")

W, H = 1920, 1080
FPS = 30
DURATION = 76.0
N_FRAMES = int(DURATION * FPS)
SR = 44100

FONT_SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
FONT_SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
FONT_SERIF_ITAL = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
FONT_SANS_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_MONO_REG = "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"
FONT_MONO_BOLD = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"


def load_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


F_SERIF_LG = load_font(FONT_SERIF_REG, 56)
F_SERIF_MD = load_font(FONT_SERIF_BOLD, 42)
F_SERIF_SM = load_font(FONT_SERIF_REG, 32)
F_SERIF_ITAL = load_font(FONT_SERIF_ITAL, 40)
F_MONO_XL = load_font(FONT_MONO_BOLD, 38)
F_MONO_LG = load_font(FONT_MONO_BOLD, 32)
F_MONO_MD = load_font(FONT_MONO_BOLD, 26)
F_MONO_SM = load_font(FONT_MONO_BOLD, 23)
F_STAMP = load_font(FONT_SANS_BOLD, 30)
F_MICRO_TITLE = load_font(FONT_SANS_REG, 28)
F_MICRO_SUB = load_font(FONT_SERIF_REG, 26)
F_MICRO_URL = load_font(FONT_MONO_REG, 25)


def clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))


def ease_out(t):
    t = clamp(t)
    return 1.0 - (1.0 - t) ** 3


def ease_in_out(t):
    t = clamp(t)
    return 3 * t * t - 2 * t * t * t


def decode_audio_stereo(path, sr=SR):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(sr), "pipe:1"]
    raw = subprocess.check_output(cmd)
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def build_audio_mix(out_wav):
    """Master the 76.0s stereo soundtrack (~ -15 LUFS, <= -1.8 dBTP, 0 clips, pure silence vacuum)."""
    total_samples = int(DURATION * SR)
    mix = np.zeros((total_samples, 2), dtype=np.float32)

    def add_clip(path, start_s, gain=1.0, fade_in=0.02, fade_out=0.08, src_start=0.0, max_dur=None):
        if not os.path.exists(path):
            print(f"  [AUDIO WARN] Missing: {path}")
            return
        arr = decode_audio_stereo(path)
        s0 = int(src_start * SR)
        seg = arr[s0:].copy()
        if max_dur is not None:
            seg = seg[: int(max_dur * SR)]
        n = len(seg)
        if n <= 0:
            return
        if fade_in > 0:
            fi = min(n, int(fade_in * SR))
            seg[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32)[:, None]
        if fade_out > 0:
            fo = min(n, int(fade_out * SR))
            seg[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)[:, None]
        d0 = int(start_s * SR)
        d1 = min(total_samples, d0 + n)
        if d1 > d0 and d0 >= 0:
            mix[d0:d1] += seg[: d1 - d0] * gain

    # --- ACT I AUDIO: WARMTH -> MYSTERY -> RUPTURE ---
    add_clip(os.path.join(BGS_CC0, "Saltmere Harbor.ogg"), 0.0, gain=0.26, fade_in=0.8, fade_out=2.0, max_dur=16.5)
    add_clip(os.path.join(SE_CC0, "Ferry Foghorn.ogg"), 0.5, gain=0.58, fade_in=0.1, fade_out=0.8, max_dur=4.2)
    add_clip(os.path.join(AUDIO_BANK, "Audio/BGM/Intro - Last Ferry.ogg"), 2.2, gain=0.82, fade_in=1.5, fade_out=2.2, src_start=0.0, max_dur=19.2)

    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/Cries/LAPRAS.ogg"), 5.2, gain=0.28, fade_in=0.02, fade_out=0.25)

    # 19.6 - 35.0s: Eerie Mood - Mystery.ogg under Tide Stone / Exhibition Hall / Tessa Manifest
    add_clip(os.path.join(AUDIO_BANK, "Audio/BGM/Mood - Mystery.ogg"), 19.6, gain=0.88, fade_in=1.5, fade_out=0.35, src_start=0.0, max_dur=15.5)
    add_clip(os.path.join(BGS_CC0, "Wind - Isenmar.ogg"), 16.5, gain=0.28, fade_in=0.3, fade_out=0.5, max_dur=3.2)
    add_clip(os.path.join(SE_CC0, "Ring Glass Harmonic.ogg"), 21.8, gain=0.46, fade_in=0.05, fade_out=0.5, max_dur=2.8)
    add_clip(os.path.join(SE_CC0, "Heartbeat Sub-Pulse.ogg"), 27.4, gain=0.58, fade_in=0.02, fade_out=0.3)
    add_clip(os.path.join(SE_CC0, "Glitch Tear Static.ogg"), 32.70, gain=0.40, fade_in=0.01, fade_out=0.12, max_dur=0.42)

    # --- THE RUPTURE (35.2 - 42.2s) & ACT II CLIMAX (42.2 - 63.2s) ---
    # Instrumental Battle - Voss.ogg (0.0-7.0s Hit->Breath->Hit->Breath; 7.0-28.0s 166.7 BPM climax -> natural dead drop!)
    add_clip(os.path.join(AUDIO_BANK, "Audio/BGM/Battle - Voss.ogg"), 35.2, gain=0.92, fade_in=0.01, fade_out=0.18, src_start=0.0, max_dur=28.15)

    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/PC close.ogg"), 35.18, gain=0.76, fade_in=0.005, fade_out=0.05)
    add_clip(os.path.join(SE_CC0, "Mirror Crack.ogg"), 37.55, gain=0.72, fade_in=0.01, fade_out=0.15, max_dur=1.4)
    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/PC close.ogg"), 39.18, gain=0.80, fade_in=0.005, fade_out=0.05)
    add_clip(os.path.join(SE_CC0, "PF_SFX_VoidErase.ogg"), 39.20, gain=0.68, fade_in=0.01, fade_out=0.25, max_dur=1.5)

    # Act II Climax SFX synced to exact visual cuts
    add_clip(os.path.join(SE_CC0, "Glass Shatter Burst.ogg"), 42.20, gain=0.76, fade_in=0.005, fade_out=0.15)
    add_clip(os.path.join(SE_CC0, "PF_SFX_TitanLightning.ogg"), 42.25, gain=0.62, fade_in=0.01, fade_out=0.25, max_dur=1.8)
    add_clip(os.path.join(SE_CC0, "PF_SFX_FlashStep_Sonido.ogg"), 46.98, gain=0.58, fade_in=0.005, fade_out=0.10)
    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/Anim/Teleport.ogg"), 47.70, gain=0.55, fade_in=0.005, fade_out=0.12)

    # 6 staggered Poké Ball recall chimes for Reid's 6-0 shattering (48.45 .. 49.55s)
    for k in range(6):
        add_clip(os.path.join(AUDIO_BANK, "Audio/SE/Battle recall.ogg"), 48.45 + k * 0.21, gain=0.50 + k * 0.03, fade_in=0.004, fade_out=0.04, max_dur=0.25)

    add_clip(os.path.join(SE_CC0, "VS Cutin Lightning.ogg"), 51.50, gain=0.64, fade_in=0.005, fade_out=0.15)
    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/Cries/MILOTIC.ogg"), 57.10, gain=0.36, fade_in=0.01, fade_out=0.12, max_dur=0.8)
    add_clip(os.path.join(SE_CC0, "PF_SFX_EyeLockFlash.ogg"), 57.60, gain=0.70, fade_in=0.005, fade_out=0.12)
    add_clip(os.path.join(SE_CC0, "Glass Shatter Burst.ogg"), 60.80, gain=0.76, fade_in=0.005, fade_out=0.18)
    add_clip(os.path.join(SE_CC0, "PF_SFX_AuraBurst.ogg"), 60.85, gain=0.58, fade_in=0.01, fade_out=0.22)
    add_clip(os.path.join(SE_CC0, "PF_Bell_Break.ogg"), 62.60, gain=0.78, fade_in=0.005, fade_out=0.22, max_dur=0.75)

    # --- ACT III AUDIO: 2.7s PURE DIGITAL-ZERO SILENCE (63.45 - 66.15s) -> MICRO-TITLE -> STINGER ---
    z0, z1 = int(63.45 * SR), int(66.15 * SR)
    ramp = int(0.08 * SR)
    mix[z0 - ramp : z0] *= np.linspace(1.0, 0.0, ramp, dtype=np.float32)[:, None]
    mix[z0:z1] = 0.0

    add_clip(os.path.join(AUDIO_BANK, "Audio/BGM/Ending - Homecoming.ogg"), 66.2, gain=0.86, fade_in=0.65, fade_out=2.2, src_start=0.0, max_dur=8.4)
    add_clip(os.path.join(SE_CC0, "Heartbeat Sub-Pulse.ogg"), 71.00, gain=0.72, fade_in=0.005, fade_out=0.2)
    add_clip(os.path.join(SE_CC0, "Ring Glass Harmonic.ogg"), 71.15, gain=0.52, fade_in=0.01, fade_out=0.4, max_dur=1.4)

    # Clean RMS-targeted soft-knee mastering (~ -15.0 LUFS, peak <= -1.8 dBFS, 0 clipping!)
    active = np.abs(mix) > 1e-4
    rms_active = float(np.sqrt(np.mean(mix[active] ** 2))) + 1e-6
    # Target active RMS ~ 0.175 (~ -15.1 dBFS) with soft-knee ceiling at -1.8 dBFS
    gain_master = 0.178 / rms_active
    mix = mix * gain_master
    ceil_lin = 10 ** (-1.8 / 20.0)
    # Soft-clip strictly above 0.72 * ceil_lin so dynamic punch stays clean
    mix = ceil_lin * np.tanh(mix / ceil_lin)
    mix[z0:z1] = 0.0

    pcm16 = np.clip(mix * 32767.0, -32767, 32767).astype(np.int16)
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm16.tobytes())
    print(f"Mastered stereo Act I trailer audio: {out_wav} ({DURATION:.1f}s)")


# =============================================================================
# GRAPHIC / CINEMA HELPERS (1920x1080 FULL-BLEED)
# =============================================================================

def load_rgba(path):
    return Image.open(path).convert("RGBA")


def fit_cover(im, tw, th, resample=Image.NEAREST):
    rw, rh = tw / im.width, th / im.height
    s = max(rw, rh)
    nw, nh = int(math.ceil(im.width * s)), int(math.ceil(im.height * s))
    r = im.resize((nw, nh), resample)
    x0 = (nw - tw) // 2
    y0 = (nh - th) // 2
    return r.crop((x0, y0, x0 + tw, y0 + th))


def fit_cover_zoom(im, tw, th, zoom=1.0, pan_x=0.0, pan_y=0.0, resample=Image.NEAREST):
    rw, rh = tw / im.width, th / im.height
    s = max(rw, rh) * zoom
    nw, nh = int(math.ceil(im.width * s)), int(math.ceil(im.height * s))
    r = im.resize((nw, nh), resample)
    cx = nw / 2.0 + pan_x * (nw - tw) * 0.5
    cy = nh / 2.0 + pan_y * (nh - th) * 0.5
    x0 = int(clamp(cx - tw / 2.0, 0, max(0, nw - tw)))
    y0 = int(clamp(cy - th / 2.0, 0, max(0, nh - th)))
    return r.crop((x0, y0, x0 + tw, y0 + th))


def pan_map_cinema(im_map, u, p0, p1, view_w=512, view_h=288):
    cx = p0[0] + (p1[0] - p0[0]) * u
    cy = p0[1] + (p1[1] - p0[1]) * u
    x0 = int(clamp(cx - view_w / 2.0, 0, max(0, im_map.width - view_w)))
    y0 = int(clamp(cy - view_h / 2.0, 0, max(0, im_map.height - view_h)))
    crop = im_map.crop((x0, y0, min(im_map.width, x0 + view_w), min(im_map.height, y0 + view_h)))
    return crop.resize((W, H), Image.NEAREST)


def slice_anim_stage(sheet, n_frames=8):
    fw = sheet.width // n_frames
    return [sheet.crop((i * fw, 0, (i + 1) * fw, sheet.height)).convert("RGB") for i in range(n_frames)]


def trim_alpha(im):
    bb = im.getbbox()
    return im.crop(bb) if bb else im


def make_silhouette(im_rgba, color=(255, 255, 255, 255)):
    a = im_rgba.split()[3]
    hard_a = a.point(lambda p: 255 if p > 96 else 0)
    out = Image.new("RGBA", im_rgba.size, (0, 0, 0, 0))
    out.paste(Image.new("RGBA", im_rgba.size, color), (0, 0), hard_a)
    return out


def make_ilana_gold_watch_sil(im_rgba):
    """Pure white silhouette of VS:ILANA with a crisp dark silhouette inset carving out
    ONLY her blazing golden pocket watch so it pops unmistakably in 0.2s!"""
    arr = np.array(im_rgba, dtype=np.uint8)
    a = arr[:, :, 3] > 96
    r, g, b = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int)
    # Pocket watch cluster sits around x=54..102, y=82..120
    hh, ww = a.shape
    yy, xx = np.mgrid[0:hh, 0:ww]
    watch_box = (xx >= 50) & (xx <= 108) & (yy >= 78) & (yy <= 126)
    is_gold = a & watch_box & (r > 180) & (g > 130) & (b < 120) & ((r - b) > 65)

    # Dilate is_gold by 2px in native sprite coords to create a razor-crisp pitch-black contrast halo!
    halo = np.zeros_like(is_gold)
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            if dx * dx + dy * dy <= 5:
                shifted = np.roll(np.roll(is_gold, dy, axis=0), dx, axis=1)
                halo |= shifted

    out = np.zeros_like(arr)
    out[a] = [244, 244, 248, 255]
    out[a & halo] = [10, 10, 14, 255]
    out[is_gold] = [255, 210, 56, 255]
    return Image.fromarray(out, "RGBA")


def paste_bottom_anchored(canvas, im_rgba, cx, scale=6, y_nudge=0):
    """Anchor ANY half-body VS bust flush to the bottom frame edge (y=1080) — ZERO floating torsos!"""
    im_s = im_rgba.resize((im_rgba.width * scale, im_rgba.height * scale), Image.NEAREST)
    x0 = cx - im_s.width // 2
    y0 = H - im_s.height + y_nudge
    canvas.alpha_composite(im_s, (x0, y0))
    return x0, y0, im_s.width, im_s.height


def draw_four_point_glint(canvas, cx, cy, arm=85, col=(255, 224, 92)):
    """Crisp anime 4-point specular star glint (used on Ilana's golden pocket watch)."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    w_thin = max(4, arm // 12)
    # Horizontal & vertical razor diamond spikes
    d.polygon([(cx - arm, cy), (cx, cy - w_thin), (cx + arm, cy), (cx, cy + w_thin)], fill=(*col, 240))
    d.polygon([(cx, cy - arm), (cx + w_thin, cy), (cx, cy + arm), (cx - w_thin, cy)], fill=(*col, 240))
    # Bright white inner core
    r2 = int(arm * 0.45)
    d.polygon([(cx - r2, cy), (cx, cy - 3), (cx + r2, cy), (cx, cy + 3)], fill=(255, 254, 242, 255))
    d.polygon([(cx, cy - r2), (cx + 3, cy), (cx, cy + r2), (cx - 3, cy)], fill=(255, 254, 242, 255))
    canvas.alpha_composite(ov.filter(ImageFilter.GaussianBlur(radius=6)))
    canvas.alpha_composite(ov)


def draw_tracked_centered(draw, text, y, fnt, fill=(240, 240, 244), tracking=0, cx=W // 2, shadow=None):
    if tracking <= 0:
        bb = draw.textbbox((0, 0), text, font=fnt)
        tw = bb[2] - bb[0]
        x = cx - tw // 2
        if shadow:
            draw.text((x + 2, y + 2), text, font=fnt, fill=shadow)
        draw.text((x, y), text, font=fnt, fill=fill)
        return
    widths = [draw.textbbox((0, 0), ch, font=fnt)[2] for ch in text]
    tot = sum(widths) + tracking * max(0, len(text) - 1)
    x = cx - tot // 2
    for ch, cw in zip(text, widths):
        if shadow:
            draw.text((x + 2, y + 2), ch, font=fnt, fill=shadow)
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += cw + tracking


def draw_sunburst_crest(canvas, cx, cy, radius, angle_deg=0.0, col=(218, 176, 78), alpha=230, glow=True, split_dx=0):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    c_main = (*col, int(alpha))
    c_soft = (*col, int(alpha * 0.48))

    d.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], outline=c_main, width=max(2, int(radius * 0.032)))
    r_in = radius * 0.84
    d.ellipse([cx - r_in, cy - r_in, cx + r_in, cy + r_in], outline=c_soft, width=max(1, int(radius * 0.016)))

    pts = []
    for k in range(16):
        ang = math.radians(angle_deg + k * 22.5)
        if k % 4 == 0:
            rr = radius * 0.94
        elif k % 2 == 0:
            rr = radius * 0.68
        else:
            rr = radius * 0.28
        pts.append((cx + math.cos(ang) * rr, cy + math.sin(ang) * rr))
    d.polygon(pts, fill=(*col, int(alpha * 0.22)), outline=c_main, width=max(2, int(radius * 0.022)))

    rd = radius * 0.20
    d_pts = [(cx, cy - rd), (cx + rd * 0.72, cy), (cx, cy + rd), (cx - rd * 0.72, cy)]
    d.polygon(d_pts, fill=c_main)

    if split_dx > 0:
        left = ov.crop((0, 0, cx, H))
        right = ov.crop((cx, 0, W, H))
        ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ov2.alpha_composite(left, (-split_dx, -int(split_dx * 0.12)))
        ov2.alpha_composite(right, (cx + split_dx, int(split_dx * 0.12)))
        ov = ov2

    if glow:
        canvas.alpha_composite(ov.filter(ImageFilter.GaussianBlur(radius=6)))
    canvas.alpha_composite(ov)


def draw_film_grain(im_rgb, strength=7, seed=0, scratches=False):
    rng = np.random.RandomState(seed % 9973)
    noise = rng.randint(-strength, strength + 1, (H // 2, W // 2, 1), dtype=np.int16)
    noise = np.repeat(np.repeat(noise, 2, axis=0), 2, axis=1)
    arr = np.clip(np.array(im_rgb, dtype=np.int16) + noise, 0, 255).astype(np.uint8)
    if scratches:
        for _ in range(3):
            sx = rng.randint(60, W - 60)
            arr[:, sx : sx + 2] = np.clip(arr[:, sx : sx + 2].astype(int) + 26, 0, 255).astype(np.uint8)
    return Image.fromarray(arr)


def make_vignette(strength=175, radius_start=0.52):
    yy, xx = np.mgrid[0:H, 0:W]
    nx = (xx - W / 2) / (W / 2)
    ny = (yy - H / 2) / (H / 2)
    r2 = np.clip(nx * nx + ny * ny, 0.0, 2.2)
    a = np.clip((r2 - radius_start) * strength, 0, 205).astype(np.uint8)
    rgba = np.zeros((H, W, 4), dtype=np.uint8)
    rgba[:, :, 0] = 5; rgba[:, :, 1] = 6; rgba[:, :, 2] = 10; rgba[:, :, 3] = a
    return Image.fromarray(rgba, "RGBA")


def draw_particles(canvas, t, count=36, seed=7, col=(235, 240, 255), vx=18.0, vy=-36.0, size_lo=2, size_hi=6, alpha_max=150):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    rng = np.random.RandomState(seed)
    xs = rng.uniform(0, W, count)
    ys = rng.uniform(0, H, count)
    sp = rng.uniform(0.6, 1.5, count)
    sz = rng.uniform(size_lo, size_hi, count)
    ph = rng.uniform(0, math.tau, count)
    for i in range(count):
        px = (xs[i] + t * vx * sp[i] + math.sin(t * 1.1 + ph[i]) * 18) % W
        py = (ys[i] + t * vy * sp[i]) % H
        al = int(alpha_max * (0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 2.2 + ph[i]))))
        r = sz[i]
        d.ellipse([px - r, py - r, px + r, py + r], fill=(*col, al))
    canvas.alpha_composite(ov)


def draw_hail(canvas, t, count=140, seed=55):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    rng = np.random.RandomState(seed)
    xs = rng.uniform(0, W, count)
    ys = rng.uniform(0, H, count)
    sp = rng.uniform(550, 950, count)
    ln = rng.uniform(14, 32, count)
    for i in range(count):
        px = (xs[i] - t * sp[i] * 0.72) % W
        py = (ys[i] + t * sp[i]) % H
        d.line([(px, py), (px - ln[i] * 0.65, py + ln[i])], fill=(235, 245, 255, 175), width=2)
    canvas.alpha_composite(ov)


def draw_jagged_crack(canvas, x0, y0, x1, y1, progress, seed=19, col=(255, 214, 88), width=5):
    if progress <= 0.01:
        return
    rng = np.random.RandomState(seed)
    segs = 14
    pts = [(x0, y0)]
    for k in range(1, segs):
        u = k / segs
        bx = x0 + (x1 - x0) * u
        by = y0 + (y1 - y0) * u
        jx = rng.uniform(-22, 22)
        jy = rng.uniform(-16, 16)
        pts.append((bx + jx, by + jy))
    pts.append((x1, y1))
    n_draw = max(2, int(len(pts) * clamp(progress)))
    sub = pts[:n_draw]
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.line(sub, fill=(*col, 235), width=width + 4)
    d.line(sub, fill=(255, 252, 235, 255), width=max(2, width - 1))
    canvas.alpha_composite(ov.filter(ImageFilter.GaussianBlur(radius=4)))
    canvas.alpha_composite(ov)


def draw_pokeball_icon(draw, cx, cy, r, lit=True, flash=0.0):
    if lit:
        top_c = (218, 56, 66, 255)
        bot_c = (238, 238, 244, 255)
        ring_c = (18, 20, 28, 255)
        btn_c = (255, 252, 245, 255)
    else:
        top_c = (44, 46, 56, 220)
        bot_c = (30, 32, 40, 220)
        ring_c = (12, 14, 18, 255)
        btn_c = (54, 56, 66, 220)
    if flash > 0.05:
        top_c = (255, int(75 + 170 * flash), int(75 + 170 * flash), 255)
        bot_c = (255, int(210 + 45 * flash), int(210 + 45 * flash), 255)
        btn_c = (255, 255, 255, 255)
    draw.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=top_c, outline=ring_c, width=4)
    draw.pieslice([cx - r, cy - r, cx + r, cy + r], 0, 180, fill=bot_c, outline=ring_c, width=4)
    draw.rectangle([cx - r + 2, cy - 5, cx + r - 2, cy + 5], fill=ring_c)
    br = int(r * 0.28)
    draw.ellipse([cx - br - 3, cy - br - 3, cx + br + 3, cy + br + 3], fill=ring_c)
    draw.ellipse([cx - br + 2, cy - br + 2, cx + br - 2, cy + br - 2], fill=btn_c)


def draw_zygarde_hex_eyes(canvas, progress, pulse_ring=0.0):
    """PURE, RAZOR-CLEAN Rejuv v13-style stinger: glowing emerald hex-eyes + 6-node hex ring (0 stray lines!)."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    cx, cy = W // 2, H // 2

    def hex_pts(x, y, rx, ry):
        return [
            (x - rx, y),
            (x - rx * 0.5, y - ry),
            (x + rx * 0.5, y - ry),
            (x + rx, y),
            (x + rx * 0.5, y + ry),
            (x - rx * 0.5, y + ry),
        ]

    open_u = ease_out(progress)
    eye_dx = 136
    rx = 52
    ry = max(3, int(28 * open_u))
    al = int(255 * clamp(progress * 2.2))
    for side in (-1, 1):
        ex = cx + side * eye_dx
        d.polygon(hex_pts(ex, cy, rx, ry), fill=(48, 255, 168, al))
        d.polygon(hex_pts(ex, cy, rx * 0.52, max(2, ry * 0.52)), fill=(228, 255, 242, al))

    if pulse_ring > 0.01:
        ru = ease_out(pulse_ring)
        rad = 170 + ru * 175
        cal = int(225 * (1.0 - ru * 0.30))
        for k in range(6):
            ang = math.radians(k * 60 + 30)
            hx = cx + math.cos(ang) * rad
            hy = cy + math.sin(ang) * rad * 0.72
            d.polygon(hex_pts(hx, hy, 24, 19), outline=(72, 255, 178, cal), width=3)
            d.polygon(hex_pts(hx, hy, 10, 8), fill=(72, 255, 178, int(cal * 0.65)))

    canvas.alpha_composite(ov.filter(ImageFilter.GaussianBlur(radius=11)))
    canvas.alpha_composite(ov)


def place_portrait_framed(canvas, port_im, cx, cy, scale=4, border_col=(218, 176, 78), alpha=1.0):
    p = port_im.resize((port_im.width * scale, port_im.height * scale), Image.NEAREST)
    pw, ph = p.size
    x0, y0 = cx - pw // 2, cy - ph // 2
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    pad = 12
    od.rectangle([x0 - pad, y0 - pad, x0 + pw + pad, y0 + ph + pad],
                 fill=(8, 10, 16, int(245 * alpha)), outline=(*border_col, int(220 * alpha)), width=2)
    if alpha < 0.99:
        pa = p.split()[3].point(lambda v: int(v * alpha))
        p = p.copy()
        p.putalpha(pa)
    ov.alpha_composite(p, (x0, y0))
    canvas.alpha_composite(ov)


def render_split_portrait_panel(port_left, port_right, col_l, col_r, bg_im, alpha=1.0):
    """Sleek symmetric obsidian cinema-matte split panels (replaces raw floating squares over sky!)."""
    canvas = Image.new("RGBA", (W, H), (8, 10, 15, 255))
    # Subtle deeply dimmed backdrop texture in outer margins only
    dim_bg = ImageEnhance.Brightness(bg_im).enhance(0.18).filter(ImageFilter.GaussianBlur(radius=4)).convert("RGBA")
    canvas.alpha_composite(dim_bg)

    # Two symmetric dark obsidian cinema pillars side by side with thin hairline rules
    pw, ph = 520, 620
    gap = 64
    lx0 = W // 2 - gap // 2 - pw
    rx0 = W // 2 + gap // 2
    y0 = (H - ph) // 2

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    a_pan = int(242 * alpha)
    # Left panel
    d.rectangle([lx0, y0, lx0 + pw, y0 + ph], fill=(10, 12, 18, a_pan), outline=(*col_l, int(210 * alpha)), width=2)
    d.rectangle([lx0 + 14, y0 + 14, lx0 + pw - 14, y0 + ph - 14], outline=(*col_l, int(75 * alpha)), width=1)
    # Right panel
    d.rectangle([rx0, y0, rx0 + pw, y0 + ph], fill=(10, 12, 18, a_pan), outline=(*col_r, int(210 * alpha)), width=2)
    d.rectangle([rx0 + 14, y0 + 14, rx0 + pw - 14, y0 + ph - 14], outline=(*col_r, int(75 * alpha)), width=1)
    # Thin vertical center divider
    d.line([(W // 2, y0 - 40), (W // 2, y0 + ph + 40)], fill=(218, 176, 78, int(110 * alpha)), width=1)

    for px_c, port in [(lx0 + pw // 2, port_left), (rx0 + pw // 2, port_right)]:
        ps = port.resize((port.width * 4, port.height * 4), Image.NEAREST)
        if alpha < 0.99:
            pa = ps.split()[3].point(lambda v: int(v * alpha))
            ps = ps.copy()
            ps.putalpha(pa)
        ov.alpha_composite(ps, (px_c - ps.width // 2, y0 + (ph - ps.height) // 2))

    canvas.alpha_composite(ov)
    return canvas


def draw_document_card(canvas, header, subline, body_lines, seal_alpha=245, tone="warm", opacity=1.0, stamp_text=None):
    """High-legibility diegetic antique registration slip / Directorate shipping manifest (v2 crisp ink!)."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    cw, ch = 1220, 610
    x0, y0 = (W - cw) // 2, (H - ch) // 2

    if tone == "warm":
        paper = (236, 228, 210, int(246 * opacity))
        ink = (22, 19, 16, int(252 * opacity))
        sub_ink = (76, 62, 42, int(240 * opacity))
        frame_c = (164, 128, 56, int(240 * opacity))
        crest_c = (196, 146, 44)
    else:
        paper = (218, 215, 208, int(248 * opacity))
        ink = (18, 20, 26, int(255 * opacity))
        sub_ink = (68, 56, 42, int(245 * opacity))
        frame_c = (112, 98, 74, int(240 * opacity))
        crest_c = (206, 152, 42)

    d.rectangle([x0 + 12, y0 + 14, x0 + cw + 12, y0 + ch + 14], fill=(0, 0, 0, int(145 * opacity)))
    d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=paper, outline=frame_c, width=3)
    d.rectangle([x0 + 16, y0 + 16, x0 + cw - 16, y0 + ch - 16], outline=frame_c, width=1)

    for cx_c, cy_c, sx, sy in [
        (x0 + 26, y0 + 26, 1, 1), (x0 + cw - 26, y0 + 26, -1, 1),
        (x0 + 26, y0 + ch - 26, 1, -1), (x0 + cw - 26, y0 + ch - 26, -1, -1),
    ]:
        d.line([(cx_c, cy_c), (cx_c + sx * 42, cy_c)], fill=frame_c, width=2)
        d.line([(cx_c, cy_c), (cx_c, cy_c + sy * 42)], fill=frame_c, width=2)

    draw_tracked_centered(d, header, y0 + 58, F_MONO_XL if tone != "warm" else F_SERIF_MD, fill=ink, tracking=5)
    d.line([(x0 + 120, y0 + 122), (x0 + cw - 120, y0 + 122)], fill=frame_c, width=2)
    if subline:
        draw_tracked_centered(d, subline, y0 + 144, F_MONO_SM, fill=sub_ink, tracking=4)

    for idx, ln in enumerate(body_lines):
        f_use = F_SERIF_ITAL if tone == "warm" else F_MONO_LG
        draw_tracked_centered(d, ln, y0 + 220 + idx * 58, f_use, fill=ink, tracking=2)

    # Crimson SEALED ink stamp in top-right (v13.5 classified dossier punch!)
    if stamp_text:
        st_im = Image.new("RGBA", (260, 86), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st_im)
        scol = (168, 30, 38, int(225 * opacity))
        sd.rectangle([6, 6, 254, 80], outline=scol, width=4)
        sd.rectangle([12, 12, 248, 74], outline=scol, width=1)
        bb = sd.textbbox((0, 0), stamp_text, font=F_STAMP)
        sd.text(((260 - (bb[2] - bb[0])) // 2, 24), stamp_text, font=F_STAMP, fill=scol)
        st_rot = st_im.rotate(-12, expand=True, resample=Image.BICUBIC)
        ov.alpha_composite(st_rot, (x0 + cw - st_rot.width - 36, y0 + 36))

    # Golden 8-point Directorate sunburst wax crest centered cleanly at bottom
    draw_sunburst_crest(ov, W // 2, y0 + ch - 108, 62, angle_deg=0.0, col=crest_c,
                        alpha=int(seal_alpha * opacity), glow=False)

    canvas.alpha_composite(ov)


# =============================================================================
# PRELOAD ASSETS (ONCE PER WORKER PROCESS)
# =============================================================================
ASSETS = None


def init_worker():
    global ASSETS
    A = {}
    A["vig"] = make_vignette(175, 0.50)
    A["vig_soft"] = make_vignette(125, 0.56)

    A["stage_tide"] = slice_anim_stage(Image.open(os.path.join(ART, "Pictures/pf_stage_ch01_tide_stone_anim.png")), 8)
    A["stage_vault"] = slice_anim_stage(Image.open(os.path.join(ART, "Pictures/pf_stage_ch04_zap_vault_anim.png")), 8)

    A["pano_ferrow"] = Image.open(os.path.join(ART, "Panoramas/pano_ferrow_coast.png")).convert("RGB")
    A["pano_saltmere"] = Image.open(os.path.join(ART, "Panoramas/pano_saltmere_cliffs.png")).convert("RGB")
    A["pano_briarwick"] = Image.open(os.path.join(ART, "Panoramas/pano_briarwick_canopy.png")).convert("RGB")
    A["pano_lumen"] = Image.open(os.path.join(ART, "Panoramas/pano_lumen_harbor_night.png")).convert("RGB")
    A["bb_stage"] = Image.open(os.path.join(ART, "EBDX/Battlebacks/battlebg/field_grand_stage_hd.png")).convert("RGB")
    A["airship"] = load_rgba(os.path.join(ART, "Pictures/pf_meridian_airship.png"))
    A["logo"] = load_rgba(os.path.join(ART, "Titles/prismfall_logo.png"))

    A["maps"] = {}
    for mid in [100, 146, 149, 154, 160, 186, 570, 952]:
        A["maps"][mid] = Image.open(os.path.join(CLEAN_MAPS, f"{mid}.png")).convert("RGB")

    A["port"] = {}
    for k in [
        "REID_happy", "REID_panic", "REID_sad",
        "TESSA_neutral", "TESSA_shocked", "TESSA_serious",
        "MILA_happy", "MILA_serious",
        "ROMAN_deadpan", "MINA",
    ]:
        A["port"][k] = load_rgba(os.path.join(ART, "Portraits", f"{k}.png"))

    A["vs"] = {}
    A["vs_sil_w"] = {}
    A["vs_sil_b"] = {}
    for k in ["ORIN", "ILANA", "VEX", "HARLAN", "REID", "TESSA", "MILA", "ROMAN",
              "DORIAN", "TAMSIN", "MARISOL", "ROOK", "PLAYER_A", "PLAYER_C", "PLAYER_F"]:
        im = load_rgba(os.path.join(ART, "EBDX/VS", f"{k}.png"))
        A["vs"][k] = im
        A["vs_sil_w"][k] = make_silhouette(im, (245, 245, 248, 255))
        A["vs_sil_b"][k] = make_silhouette(im, (10, 12, 18, 255))
    A["ilana_watch_sil"] = make_ilana_gold_watch_sil(A["vs"]["ILANA"])

    A["mon"] = {}
    for sp in ["MILOTIC", "GARDEVOIR"]:
        p = os.path.join(AUDIO_BANK, "Graphics/Pokemon/Front", f"{sp}.png")
        A["mon"][sp] = trim_alpha(load_rgba(p))

    ASSETS = A


# =============================================================================
# FRAME RENDERER (76.0s STORY-FIRST ACT I TRAILER — v2 POLISHED CUT)
# =============================================================================

def render_frame(fi):
    A = ASSETS
    t = fi / FPS

    # -------------------------------------------------------------------------
    # 0.0 - 2.6s: FEARLESS COLD PITCH-BLACK OPEN
    # -------------------------------------------------------------------------
    if t < 2.6:
        return Image.new("RGB", (W, H), (0, 0, 0))

    # -------------------------------------------------------------------------
    # 2.6 - 7.8s: DIEGETIC OPENING ARTIFACT — DECENNIAL FESTIVAL REGISTRATION
    # -------------------------------------------------------------------------
    if t < 7.8:
        lt = t - 2.6
        bg = fit_cover_zoom(A["pano_ferrow"], W, H, zoom=1.06 + 0.05 * (lt / 5.2), pan_x=-0.1 + 0.2 * (lt / 5.2), resample=Image.NEAREST)
        bg = ImageEnhance.Brightness(bg).enhance(0.24 + 0.14 * ease_out(lt / 2.2)).convert("RGBA")
        draw_particles(bg, t, count=26, seed=11, col=(255, 232, 198), vx=22, vy=-18, alpha_max=105)

        op = clamp(lt / 0.9) * clamp((5.2 - lt) / 0.85)
        if op > 0.02:
            draw_document_card(
                bg,
                header="VELMORA FESTIVAL CIRCUIT",
                subline="DECENNIAL REGISTRATION  ·  SPRING",
                body_lines=[
                    "Eighteen Badges.",
                    "Crownhaven, Autumn Equinox.",
                ],
                seal_alpha=245,
                tone="warm",
                opacity=op,
            )
        bg.alpha_composite(A["vig"])
        out = draw_film_grain(bg.convert("RGB"), strength=5, seed=fi)
        if lt < 0.7:
            out = ImageEnhance.Brightness(out).enhance(lt / 0.7)
        return out

    # -------------------------------------------------------------------------
    # 7.8 - 16.5s: WARMTH, WONDER & THE HUMAN WORLD (v2: ZERO floating stickers!)
    # -------------------------------------------------------------------------
    if t < 16.5:
        lt = t - 7.8
        # 7.8 - 10.6s: Recropped Ferrow's Landing (cherry blossoms & golden village!) -> Saltmere Cliffs
        if lt < 2.8:
            u = lt / 2.8
            if u < 0.52:
                u1 = u / 0.52
                base = pan_map_cinema(A["maps"][100], ease_in_out(u1), (860, 620), (1260, 440), 544, 306).convert("RGBA")
                draw_particles(base, t, count=28, seed=17, col=(255, 196, 214), vx=35, vy=22, size_lo=3, size_hi=6, alpha_max=150)
            else:
                u2 = (u - 0.52) / 0.48
                base = fit_cover_zoom(A["pano_saltmere"], W, H, zoom=1.02 + 0.08 * ease_out(u2), pan_x=0.12 - 0.24 * u2, resample=Image.NEAREST).convert("RGBA")
                draw_particles(base, t, count=20, seed=19, col=(255, 240, 200), vx=16, vy=-14, alpha_max=95)
            base.alpha_composite(A["vig_soft"])
            return base.convert("RGB")

        # 10.6 - 12.6s: Pell Playhouse crimson velvet aisle -> Clean luminous Grand Stage w/ golden spotlights!
        if lt < 4.8:
            u = (lt - 2.8) / 2.0
            if u < 0.48:
                u1 = u / 0.48
                base = pan_map_cinema(A["maps"][154], ease_in_out(u1), (400, 620), (400, 340), 480, 270).convert("RGBA")
            else:
                u2 = (u - 0.48) / 0.52
                base = fit_cover_zoom(A["bb_stage"], W, H, zoom=1.04 + 0.08 * ease_out(u2), pan_y=-0.06, resample=Image.LANCZOS).convert("RGBA")
                # Volumetric diagonal golden theater spotlight shafts (ZERO floating sticker!)
                beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                bd = ImageDraw.Draw(beam)
                bd.polygon([(W * 0.22, 0), (W * 0.40, 0), (W * 0.64, H), (W * 0.34, H)], fill=(255, 232, 162, 42))
                bd.polygon([(W * 0.62, 0), (W * 0.78, 0), (W * 0.66, H), (W * 0.38, H)], fill=(255, 232, 162, 36))
                base.alpha_composite(beam.filter(ImageFilter.GaussianBlur(radius=22)))
                draw_particles(base, t, count=34, seed=21, col=(255, 228, 145), vx=10, vy=-26, alpha_max=140)
            base.alpha_composite(A["vig_soft"])
            return base.convert("RGB")

        # 12.6 - 16.5s: Symmetric Obsidian Split Panels (Reid+Mina, Tessa+Mila) -> Warm Golden-Hour Orin Mirror!
        u = (lt - 4.8) / 3.9
        if u < 0.33:
            u1 = u / 0.33
            al = clamp(u1 / 0.18) * clamp((1.0 - u1) / 0.18)
            bg = render_split_portrait_panel(
                A["port"]["REID_happy"], A["port"]["MINA"],
                (242, 196, 98), (242, 196, 98),
                fit_cover(A["pano_ferrow"], W, H, Image.NEAREST), alpha=al
            )
        elif u < 0.65:
            u2 = (u - 0.33) / 0.32
            al = clamp(u2 / 0.18) * clamp((1.0 - u2) / 0.18)
            bg = render_split_portrait_panel(
                A["port"]["TESSA_neutral"], A["port"]["MILA_happy"],
                (214, 92, 102), (118, 218, 178),
                fit_cover(A["pano_ferrow"], W, H, Image.NEAREST), alpha=al
            )
        else:
            # Warm Golden-Hour Director Orin Vey at Saltmere Harbour — bottom-anchored mirror of his 61.5s climax!
            u3 = (u - 0.65) / 0.35
            if u3 < 0.38:
                u3a = u3 / 0.38
                bg = pan_map_cinema(A["maps"][146], ease_in_out(u3a), (1320, 1280), (1440, 1180), 544, 306).convert("RGBA")
            else:
                u3b = (u3 - 0.38) / 0.62
                al = clamp(u3b / 0.22)
                harb = fit_cover_zoom(A["pano_saltmere"], W, H, zoom=1.12, pan_x=-0.10, resample=Image.NEAREST)
                bg = ImageEnhance.Brightness(harb).enhance(0.45).filter(ImageFilter.GaussianBlur(radius=4)).convert("RGBA")
                # Subtle warm golden glow behind Orin (foreshadowing the sunburst halo at 61.5s!)
                draw_sunburst_crest(bg, W // 2, H // 2 - 40, 290, angle_deg=t * 4.0, col=(245, 206, 112), alpha=int(85 * al), glow=True)
                paste_bottom_anchored(bg, A["vs"]["ORIN"], W // 2, scale=6)
                draw_particles(bg, t, count=22, seed=25, col=(255, 232, 168), vx=14, vy=-22, alpha_max=115)

        bg.alpha_composite(A["vig"])
        return bg.convert("RGB")

    # -------------------------------------------------------------------------
    # 16.5 - 25.5s: PALETTE WHIPLASH & THE CRACKS BENEATH THE ICE
    # -------------------------------------------------------------------------
    if t < 25.5:
        lt = t - 16.5
        if lt < 2.7:
            u = lt / 2.7
            if u < 0.60:
                # Blinding snow-white Frostwick frost tree shifted 45px left (zero clipped roof edge!) + snow & hail
                u1 = u / 0.60
                base = pan_map_cinema(A["maps"][570], ease_in_out(u1), (1065, 620), (1260, 480), 544, 306).convert("RGBA")
                draw_hail(base, t, count=145, seed=31)
                draw_particles(base, t, count=48, seed=32, col=(255, 255, 255), vx=-60, vy=55, size_lo=3, size_hi=6, alpha_max=185)
                lan = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ld = ImageDraw.Draw(lan)
                lr = 155 + int(16 * math.sin(t * 7.0))
                ld.ellipse([W * 0.72 - lr, H * 0.68 - lr, W * 0.72 + lr, H * 0.68 + lr], fill=(255, 198, 92, 68))
                base.alpha_composite(lan.filter(ImageFilter.GaussianBlur(radius=36)))
            else:
                u2 = (u - 0.60) / 0.40
                base = pan_map_cinema(A["maps"][160], ease_in_out(u2), (900, 1220), (1180, 1100), 544, 306).convert("RGBA")
                draw_particles(base, t, count=55, seed=33, col=(220, 240, 255), vx=-45, vy=38, size_lo=2, size_hi=5, alpha_max=150)
            base.alpha_composite(A["vig_soft"])
            return base.convert("RGB")

        if lt < 4.5:
            u = (lt - 2.7) / 1.8
            base = fit_cover_zoom(A["pano_briarwick"], W, H, zoom=1.04 + 0.08 * u, pan_x=0.1 - 0.2 * u, resample=Image.NEAREST).convert("RGBA")
            draw_particles(base, t, count=46, seed=35, col=(245, 232, 148), vx=25, vy=-85, size_lo=3, size_hi=6, alpha_max=165)
            if 0.45 < u < 0.85:
                base = ImageChops.offset(base, int(5 * math.sin(fi * 2.1)), 0)
            base.alpha_composite(A["vig"])
            return base.convert("RGB")

        u = (lt - 4.5) / 4.5
        if u < 0.20:
            u1 = u / 0.20
            base = pan_map_cinema(A["maps"][149], ease_out(u1), (576, 560), (576, 360), 480, 270).convert("RGBA")
            base.alpha_composite(A["vig"])
            return base.convert("RGB")
        else:
            u2 = (u - 0.20) / 0.80
            st = A["stage_tide"][int(t * 6.5) % 8]
            base = fit_cover_zoom(st, W, H, zoom=1.00 + 0.09 * ease_in_out(u2), pan_y=-0.04, resample=Image.NEAREST).convert("RGBA")
            draw_particles(base, t, count=24, seed=39, col=(145, 245, 255), vx=6, vy=-18, size_lo=2, size_hi=5, alpha_max=120)
            base.alpha_composite(A["vig_soft"])
            return base.convert("RGB")

    # -------------------------------------------------------------------------
    # 25.5 - 35.0s: THE CONSPIRACY CLUE (v2: CLEAN Sunburst Floor -> Dedicated Harlan Beat -> Crisp Manifest -> Tessa Acting!)
    # -------------------------------------------------------------------------
    if t < 35.0:
        lt = t - 25.5
        # 25.5 - 27.3s: 100% CLEAN 186 Exhibition Hall centered DEAD-ON the golden sunburst mosaic (457, 334)!
        if lt < 1.8:
            u = lt / 1.8
            vw = int(512 - 96 * ease_in_out(u))
            vh = int(vw * 9 / 16)
            base = pan_map_cinema(A["maps"][186], ease_in_out(u), (457, 365), (457, 334), vw, vh).convert("RGBA")
            base.alpha_composite(A["vig_soft"])
            return base.convert("RGB")

        # 27.3 - 28.8s: Dedicated Prestige Dark-Framed Bottom-Anchored Beat for Champion Harlan + subtle emerald hex pulse!
        if lt < 3.3:
            u = (lt - 1.8) / 1.5
            bg = Image.new("RGBA", (W, H), (8, 11, 16, 255))
            # Subtle emerald hexagonal glow pulsing once in the dark obsidian window behind Harlan
            pulse = math.sin(clamp((u - 0.20) / 0.65) * math.pi)
            if pulse > 0.02:
                hx_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                hd = ImageDraw.Draw(hx_ov)
                for ox, oy, rr in [(W // 2 - 420, 320, 44), (W // 2 + 430, 380, 52), (W // 2 + 340, 230, 28)]:
                    pts = [(ox + rr * math.cos(math.radians(k * 60)), oy + rr * math.sin(math.radians(k * 60))) for k in range(6)]
                    hd.polygon(pts, outline=(56, 255, 168, int(190 * pulse)), width=3)
                bg.alpha_composite(hx_ov.filter(ImageFilter.GaussianBlur(radius=7)))
                bg.alpha_composite(hx_ov)
            paste_bottom_anchored(bg, A["vs"]["HARLAN"], W // 2, scale=6)
            bg.alpha_composite(A["vig"])
            return bg.convert("RGB")

        # 28.8 - 32.0s: High-Legibility Diegetic Directorate Manifest + Crimson SEALED Stamp!
        if lt < 6.5:
            u = (lt - 3.3) / 3.2
            bg = Image.new("RGBA", (W, H), (14, 15, 20, 255))
            mist = ImageEnhance.Brightness(fit_cover(A["pano_briarwick"], W, H, Image.NEAREST)).enhance(0.18).convert("RGBA")
            bg.alpha_composite(mist)
            op = clamp(u / 0.16) * clamp((1.0 - u) / 0.16)
            draw_document_card(
                bg,
                header="ECOLOGICAL DIRECTORATE — FIELD MANIFEST",
                subline="AUTHORIZATION: LUMEN EXHIBITION",
                body_lines=[
                    "CONSIGNMENT: THREE RESONANCE RIGS",
                    "DESTINATION: PLATE VAULT 952 — ZAP SPUR",
                ],
                seal_alpha=250,
                tone="cold",
                opacity=op,
                stamp_text="SEALED",
            )
            bg.alpha_composite(A["vig"])
            return draw_film_grain(bg.convert("RGB"), strength=9, seed=fi, scratches=(u > 0.65))

        # 32.0 - 35.0s: Tessa silent acting (neutral -> bottom-anchored Ilana/Vex angled crimson flash -> shocked -> serious)
        u = (lt - 6.5) / 3.0
        if 0.24 <= u < 0.37:
            flash_bg = Image.new("RGBA", (W, H), (244, 244, 248, 255))
            paste_bottom_anchored(flash_bg, A["vs_sil_b"]["ILANA"], int(W * 0.29), scale=5)
            paste_bottom_anchored(flash_bg, A["vs_sil_b"]["VEX"], int(W * 0.72), scale=5)
            # Dynamic angled crimson brushstroke slash (replaces rigid horizontal bar!)
            fd = ImageDraw.Draw(flash_bg)
            fd.polygon([(0, H * 0.56), (W, H * 0.38), (W, H * 0.42), (0, H * 0.59)], fill=(196, 28, 44, 232))
            return draw_film_grain(flash_bg.convert("RGB"), strength=12, seed=fi, scratches=True)

        # Clean obsidian dark ground behind Tessa (zero square-on-circle collision!)
        bg = Image.new("RGBA", (W, H), (8, 10, 16, 255))
        if u < 0.24:
            port_k, bcol, sc = "TESSA_neutral", (186, 146, 86), 4
        elif u < 0.72:
            port_k, bcol, sc = "TESSA_shocked", (236, 72, 84), 5
        else:
            port_k, bcol, sc = "TESSA_serious", (214, 92, 102), 5
        place_portrait_framed(bg, A["port"][port_k], W // 2, H // 2, scale=sc, border_col=bcol, alpha=1.0)
        bg.alpha_composite(A["vig"])
        return bg.convert("RGB")

    # -------------------------------------------------------------------------
    # 35.0 - 42.2s: THE RUPTURE & THE ABYSS (Synced to Battle - Voss.ogg 0.0..7.0s)
    # -------------------------------------------------------------------------
    if t < 42.2:
        lt = t - 35.0
        if lt < 2.2:
            # Brighter initial Lumen neon skyline (~0.92) -> violent breaker snap blackout!
            base = fit_cover_zoom(A["pano_lumen"], W, H, zoom=1.04 + 0.04 * (lt / 2.2), resample=Image.NEAREST)
            if lt >= 0.20:
                arr = np.array(base, dtype=np.float32)
                flicker = 0.42 if (0.20 <= lt < 0.34 and (fi % 2 == 0)) else 0.22
                arr *= flicker
                base = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
            base = base.convert("RGBA")
            base.alpha_composite(A["vig"])
            return base.convert("RGB")

        if lt < 5.2:
            u = (lt - 2.2) / 3.0
            bg = Image.new("RGBA", (W, H), (4, 5, 8, 255))
            if u < 0.67:
                cu = clamp((u - 0.10) / 0.50)
                draw_sunburst_crest(bg, W // 2, H // 2, 200, angle_deg=0.0, col=(238, 192, 76), alpha=238, glow=True)
                draw_jagged_crack(bg, W // 2 - 28, H // 2 - 245, W // 2 + 32, H // 2 + 245, cu, seed=71, col=(255, 220, 96), width=5)
            else:
                su = (u - 0.67) / 0.33
                al = int(238 * (1.0 - su * 0.85))
                draw_sunburst_crest(bg, W // 2, H // 2, 200, angle_deg=0.0, col=(238, 192, 76), alpha=al,
                                    glow=False, split_dx=int(14 + ease_out(su) * 155))
                if su < 0.15:
                    fl = Image.new("RGBA", (W, H), (255, 232, 150, int(115 * (1.0 - su / 0.15))))
                    bg.alpha_composite(fl)
            return bg.convert("RGB")

        # 40.2 - 42.2s: Whisper line in pitch black (+15% mobile legibility!)
        u = (lt - 5.2) / 2.0
        bg = Image.new("RGB", (W, H), (0, 0, 0))
        al = clamp(u / 0.24) * clamp((1.0 - u) / 0.20)
        if al > 0.02:
            d = ImageDraw.Draw(bg)
            c = int(242 * al)
            draw_tracked_centered(d, "You stood in the doorway.", H // 2 - 18, F_SERIF_SM, fill=(c, c, c), tracking=7)
        return bg

    # -------------------------------------------------------------------------
    # 42.2 - 63.2s: ACT II CLIMAX — 21.0s SYNCED TO BATTLE - VOSS 7.0..28.0s!
    # -------------------------------------------------------------------------
    if t < 63.2:
        lt = t - 42.2

        # 42.2 - 44.8s: THE MONOLITH MATCH CUT (ch01_tide_stone -> ch04_zap_vault_anim!)
        if lt < 2.6:
            if lt < 0.36:
                st = A["stage_tide"][int(t * 8) % 8]
                return fit_cover_zoom(st, W, H, zoom=1.08, pan_y=-0.04, resample=Image.NEAREST)
            u = (lt - 0.36) / 2.24
            st = A["stage_vault"][int(t * 14) % 8]
            base = fit_cover_zoom(st, W, H, zoom=1.02 + 0.10 * ease_out(u), pan_y=-0.04, resample=Image.NEAREST)
            if u < 0.12:
                base = Image.blend(Image.new("RGB", (W, H), (255, 245, 200)), base, u / 0.12)
            if u < 0.28:
                shx = int(12 * math.sin(fi * 3.1) * (1.0 - u / 0.28))
                shy = int(8 * math.cos(fi * 2.7) * (1.0 - u / 0.28))
                base = ImageChops.offset(base, shx, shy)
            return base

        # 44.8 - 48.45s: RAPID-FIRE B&W/GOLD SILHOUETTE MONTAGE (ALL BUSTS BOTTOM-ANCHORED FLUSH TO y=1080!)
        if lt < 6.25:
            st_t = lt - 2.6
            if st_t < 0.72:
                bg = Image.new("RGBA", (W, H), (0, 0, 0, 255))
                pk = ["PLAYER_A", "PLAYER_C", "PLAYER_F"][int(st_t / 0.24) % 3]
                paste_bottom_anchored(bg, A["vs_sil_w"][pk], W // 2, scale=6)
                return bg.convert("RGB")
            if st_t < 1.44:
                u = (st_t - 0.72) / 0.72
                bg = Image.new("RGBA", (W, H), (246, 246, 248, 255))
                paste_bottom_anchored(bg, A["vs_sil_b"]["VEX"], W // 2 + int(45 * (1.0 - ease_out(u))), scale=6)
                draw_jagged_crack(bg, 110, H - 160, W - 110, 140, ease_out(u * 1.4), seed=91, col=(235, 168, 32), width=10)
                return bg.convert("RGB")
            if st_t < 2.16:
                # ILANA white silhouette anchored flush to y=1080 + crisp dark inset + blazing golden pocket watch glint!
                u = (st_t - 1.44) / 0.72
                bg = Image.new("RGBA", (W, H), (0, 0, 0, 255))
                ix0, iy0, _, _ = paste_bottom_anchored(bg, A["ilana_watch_sil"], W // 2 - int(35 * (1.0 - ease_out(u))), scale=6)
                # Pocket watch native center = (77, 107) -> exact screen coordinate!
                wx = ix0 + 77 * 6
                wy = iy0 + 107 * 6
                draw_four_point_glint(bg, wx, wy, arm=int(64 + 34 * math.sin(u * math.pi)), col=(255, 214, 62))
                return bg.convert("RGB")
            if st_t < 2.88:
                u = (st_t - 2.16) / 0.72
                base = pan_map_cinema(A["maps"][952], ease_out(u), (400, 440), (400, 220), int(480 - 90 * u), int(270 - 50 * u)).convert("RGBA")
                base.alpha_composite(A["vig"])
                return base.convert("RGB")
            u = (st_t - 2.88) / 0.77
            bg = Image.new("RGBA", (W, H), (4, 6, 12, 255))
            gd = ImageDraw.Draw(bg)
            rr = int(90 + ease_out(u) * 520)
            gd.ellipse([W // 2 - rr, H // 2 - rr, W // 2 + rr, H // 2 + rr], outline=(255, 226, 112, int(235 * (1.0 - u * 0.5))), width=8)
            g_sil = make_silhouette(A["mon"]["GARDEVOIR"], (248, 248, 255, 255))
            gs = g_sil.resize((g_sil.width * 4, g_sil.height * 4), Image.NEAREST)
            bg.alpha_composite(gs, (W // 2 - gs.width // 2 - 140, H // 2 - gs.height // 2))
            px, py = W // 2 + 150, H // 2 - int(u * 40)
            pl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            pd = ImageDraw.Draw(pl)
            pd.rectangle([px - 44, py - 68, px + 44, py + 68], fill=(255, 214, 72, 255), outline=(255, 252, 232, 255), width=4)
            bg.alpha_composite(pl.filter(ImageFilter.GaussianBlur(radius=14)))
            bg.alpha_composite(pl)
            return bg.convert("RGB")

        # 48.45 - 51.50s: REID'S 6-0 SHATTERING (6 balls -> 0.42s REID_panic -> large REID_sad!) + MILA + ROMAN
        if lt < 9.30:
            st_t = lt - 6.25
            if st_t < 2.05:
                bg = Image.new("RGBA", (W, H), (6, 8, 14, 255))
                if st_t < 1.26:
                    dead_n = int(st_t / 0.21)
                    d = ImageDraw.Draw(bg)
                    spacing = 176
                    sx0 = W // 2 - int(spacing * 2.5)
                    for k in range(6):
                        local_k = st_t - k * 0.21
                        is_lit = k >= dead_n
                        fl = clamp(1.0 - abs(local_k) / 0.12) if 0.0 <= local_k < 0.16 else 0.0
                        draw_pokeball_icon(d, sx0 + k * spacing, H // 2, 54, lit=is_lit, flash=fl)
                    return bg.convert("RGB")
                elif st_t < 1.66:
                    # 0.40s visceral REID_panic beat right as the 6th Poké Ball dies!
                    place_portrait_framed(bg, A["port"]["REID_panic"], W // 2 + int(7 * math.sin(fi * 3.4)), H // 2, scale=5, border_col=(232, 72, 82), alpha=1.0)
                    bg.alpha_composite(A["vig"])
                    return bg.convert("RGB")
                else:
                    # Larger REID_sad (scale=5!) above the 6 dimmed Poké Balls!
                    place_portrait_framed(bg, A["port"]["REID_sad"], W // 2, H // 2 - 72, scale=5, border_col=(104, 132, 168), alpha=1.0)
                    d = ImageDraw.Draw(bg)
                    sx0 = W // 2 - int(112 * 2.5)
                    for k in range(6):
                        draw_pokeball_icon(d, sx0 + k * 112, H // 2 + 275, 29, lit=False)
                    bg.alpha_composite(A["vig"])
                    return bg.convert("RGB")

            if st_t < 2.55:
                bg = Image.new("RGBA", (W, H), (8, 14, 22, 255))
                pk = "MILA_happy" if (st_t - 2.05) < 0.16 else "MILA_serious"
                place_portrait_framed(bg, A["port"][pk], W // 2, H // 2, scale=5, border_col=(118, 212, 232), alpha=1.0)
                draw_hail(bg, t, count=70, seed=61)
                bg.alpha_composite(A["vig"])
                return bg.convert("RGB")

            bg = Image.new("RGBA", (W, H), (14, 16, 22, 255))
            paste_bottom_anchored(bg, A["vs_sil_b"]["ROMAN"], W // 2 + 300, scale=6)
            place_portrait_framed(bg, A["port"]["ROMAN_deadpan"], W // 2 - 220, H // 2, scale=5, border_col=(140, 152, 178), alpha=1.0)
            bg.alpha_composite(A["vig"])
            return bg.convert("RGB")

        # 51.50 - 53.00s: COLOR BREAKTHROUGH — Faction & Warden VS Busts Flush to y=1080!
        if lt < 10.80:
            st_t = lt - 9.30
            flash_cast = [
                ("DORIAN",  (228, 86, 118)),
                ("TAMSIN",  (132, 218, 120)),
                ("MARISOL", (82, 186, 245)),
                ("ROOK",    (255, 208, 72)),
                ("VEX",     (186, 108, 245)),
                ("ILANA",   (242, 198, 86)),
            ]
            idx = min(len(flash_cast) - 1, int(st_t / 0.25))
            ck, acc = flash_cast[idx]
            bg = Image.new("RGBA", (W, H), (4, 5, 10, 255))
            draw_sunburst_crest(bg, int(W * 0.26), H // 2, 230, angle_deg=t * 14.0, col=(185, 146, 56), alpha=78, glow=False)
            d = ImageDraw.Draw(bg)
            d.polygon([(W * 0.42, 0), (W, 0), (W, H), (W * 0.34, H)], fill=(*acc, 36))
            d.line([(W * 0.42, 0), (W * 0.34, H)], fill=(*acc, 225), width=4)
            paste_bottom_anchored(bg, A["vs"][ck], int(W * 0.67), scale=5)
            return bg.convert("RGB")

        # 53.00 - 56.20s: ORIN'S RELIEF AIRSHIP SOARING OVER PANO_LUMEN_NIGHT -> PUSH-IN ONTO SUNBURST CREST!
        # (Fixes v1 side-view-on-top-down-wall bug completely!)
        if lt < 14.00:
            u = (lt - 10.80) / 3.20
            # Side-view perspective: darkened dawn-mist Lumen Harbor skyline below!
            sky = fit_cover_zoom(A["pano_lumen"], W, H, zoom=1.04 + 0.14 * ease_in_out(u), pan_y=-0.08, resample=Image.NEAREST)
            sky = ImageEnhance.Color(sky).enhance(0.52)
            sky = ImageEnhance.Brightness(sky).enhance(0.68).convert("RGBA")
            # Cool misty morning haze layer over city below
            haze = Image.new("RGBA", (W, H), (140, 162, 190, 42))
            sky.alpha_composite(haze)

            # Airship glides cleanly into upper-center skyline, then camera pushes smoothly toward its hull sunburst!
            ship = A["airship"]
            zoom_ship = 1.9 + 1.15 * ease_in_out(clamp((u - 0.35) / 0.65))
            ss = ship.resize((int(ship.width * zoom_ship), int(ship.height * zoom_ship)), Image.NEAREST)
            # Hull crest pixel on native ship is (264, 109) -> steer it straight toward screen center (W//2, H//2)!
            crest_local_x = int(264 * zoom_ship)
            crest_local_y = int(109 * zoom_ship)
            target_cx = int(W * 0.34 + ease_in_out(u) * (W * 0.16))
            target_cy = int(H * 0.36 + ease_in_out(u) * (H * 0.14))
            sx = target_cx - crest_local_x
            sy = target_cy - crest_local_y
            sky.alpha_composite(ss, (sx, sy))
            draw_particles(sky, t, count=24, seed=77, col=(220, 232, 248), vx=22, vy=10, alpha_max=90)
            sky.alpha_composite(A["vig"])
            return sky.convert("RGB")

        # 56.20 - 59.00s: THE KULESHOV KNOCKOUT (Airship Hull Sunburst -> Manifest Sunburst Conspiracy Web -> Milotic -> Tessa Shock!)
        if lt < 16.80:
            st_t = lt - 14.00
            if st_t < 0.45:
                # Tight crop centered dead-on the airship's riveted hull crest (264, 109)!
                ship = A["airship"]
                crop = ship.crop((164, 53, 364, 165)).resize((W, H), Image.NEAREST)
                bg = ImageEnhance.Contrast(crop).enhance(1.15).convert("RGBA")
                draw_sunburst_crest(bg, W // 2, H // 2, 175, angle_deg=0.0, col=(245, 202, 82), alpha=235, glow=True)
                bg.alpha_composite(A["vig"])
                return bg.convert("RGB")
            if st_t < 0.95:
                # High-contrast v13.5 Karma-Files Conspiracy Web matching the exact sunburst center!
                bg = Image.new("RGBA", (W, H), (222, 218, 210, 255))
                d = ImageDraw.Draw(bg)
                # Thin radial conspiracy node lines connecting the 4 evidence points to the sunburst!
                nodes = [
                    (W // 2 - 520, H // 2 - 260),
                    (W // 2 + 520, H // 2 - 260),
                    (W // 2 - 520, H // 2 + 260),
                    (W // 2 + 520, H // 2 + 260),
                ]
                for nx, ny in nodes:
                    d.line([(W // 2, H // 2), (nx, ny)], fill=(64, 58, 50, 165), width=2)
                    d.ellipse([nx - 10, ny - 10, nx + 10, ny + 10], outline=(168, 34, 42, 235), width=3)
                draw_sunburst_crest(bg, W // 2, H // 2, 175, angle_deg=0.0, col=(204, 148, 34), alpha=250, glow=False)
                draw_tracked_centered(d, "ECOLOGICAL DIRECTORATE  ·  GOSSAMER WOOD", H // 2 - 280, F_MONO_XL, fill=(22, 20, 18), tracking=4)
                draw_tracked_centered(d, "LUMEN EXHIBITION  ·  ZAP PLATE SPUR", H // 2 + 232, F_MONO_XL, fill=(154, 26, 34), tracking=4)
                return draw_film_grain(bg.convert("RGB"), strength=9, seed=fi, scratches=True)
            if st_t < 1.45:
                # 0.50s Subliminal Flash: Ilana (bottom-anchored!) + Milotic in cold river mist!
                bg = Image.new("RGBA", (W, H), (14, 22, 32, 255))
                mil = A["mon"]["MILOTIC"]
                ms = mil.resize((mil.width * 5, mil.height * 5), Image.NEAREST)
                bg.alpha_composite(ms, (W // 2 + 80, H - ms.height + 20))
                paste_bottom_anchored(bg, A["vs"]["ILANA"], W // 2 - 240, scale=5)
                bg.alpha_composite(Image.new("RGBA", (W, H), (180, 220, 240, 52)))
                bg.alpha_composite(A["vig"])
                return draw_film_grain(bg.convert("RGB"), strength=10, seed=fi)
            u = (st_t - 1.45) / 1.35
            bg = Image.new("RGBA", (W, H), (8, 10, 16, 255))
            place_portrait_framed(bg, A["port"]["TESSA_shocked"], W // 2, H // 2, scale=5, border_col=(236, 72, 84), alpha=1.0)
            if u < 0.14:
                return Image.blend(Image.new("RGB", (W, H), (255, 250, 240)), bg.convert("RGB"), u / 0.14)
            bg.alpha_composite(A["vig"])
            return bg.convert("RGB")

        # 59.00 - 63.20s: FULL-COLOR ORIN VEY PAYOFF (ONE regal centered bottom-anchored VS:ORIN — ZERO double-Orin!)
        st_t = lt - 16.80
        if st_t < 1.80:
            u = st_t / 1.80
            bg_v = int(6 + 26 * ease_out(u))
            bg = Image.new("RGBA", (W, H), (bg_v, bg_v, bg_v + 6, 255))
            draw_sunburst_crest(bg, W // 2, H // 2 - 40, 260 + 50 * ease_out(u), angle_deg=u * 35.0,
                                col=(228, 184, 76), alpha=int(85 + 135 * u), glow=True)
            paste_bottom_anchored(bg, A["vs_sil_w"]["ORIN"], W // 2, scale=6, y_nudge=int(90 * (1.0 - ease_out(u))))
            return bg.convert("RGB")

        if st_t < 3.60:
            # FULL-COLOR CLIMAX PAYOFF! ONE centered regal VS:ORIN flush to y=1080 framed by golden sunburst halo!
            u = (st_t - 1.80) / 1.80
            bg = Image.new("RGBA", (W, H), (12, 11, 16, 255))
            draw_sunburst_crest(bg, W // 2, H // 2 - 40, 325, angle_deg=35.0 + u * 16.0,
                                col=(245, 202, 86), alpha=225, glow=True)
            paste_bottom_anchored(bg, A["vs"]["ORIN"], W // 2, scale=6)
            draw_particles(bg, t, count=34, seed=95, col=(255, 224, 120), vx=10, vy=-26, alpha_max=135)
            bg.alpha_composite(A["vig"])
            out = bg.convert("RGB")
            if u < 0.14:
                out = Image.blend(Image.new("RGB", (W, H), (255, 248, 220)), out, u / 0.14)
            return out

        # 62.60 - 63.20s: INVERTED IMPACT AFTERIMAGE — bottom-anchored Orin silhouette split by golden Zap crack!
        u = (st_t - 3.60) / 0.60
        bg = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        paste_bottom_anchored(bg, A["vs_sil_w"]["ORIN"], W // 2, scale=6)
        draw_jagged_crack(bg, W // 2 - 44, 60, W // 2 + 48, H - 40, ease_out(u * 2.2), seed=103, col=(255, 214, 72), width=7)
        return bg.convert("RGB")

    # -------------------------------------------------------------------------
    # 63.2 - 76.0s: ACT III — DEAD SILENCE -> MICRO-TITLE -> CLEAN ZYGARDE STINGER -> TAG
    # -------------------------------------------------------------------------
    if t < 66.2:
        return Image.new("RGB", (W, H), (0, 0, 0))

    if t < 71.0:
        u = (t - 66.2) / 4.8
        al = clamp(u / 0.22) * clamp((1.0 - u) / 0.14)
        bg = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        draw_particles(bg, t, count=18, seed=111, col=(210, 225, 245), vx=6, vy=-14, size_lo=1.5, size_hi=3.0, alpha_max=int(70 * al))

        logo = A["logo"]
        lw = 460
        lh = int(logo.height * (lw / logo.width))
        lg = logo.resize((lw, lh), Image.LANCZOS)
        la = lg.split()[3].point(lambda v: int(v * al))
        lg.putalpha(la)
        bg.alpha_composite(lg, ((W - lw) // 2, H // 2 - lh // 2 - 40))

        d = ImageDraw.Draw(bg)
        c = int(242 * al)
        cg = int(214 * al)
        draw_tracked_centered(d, "ACT I  ·  BEFORE THE ICE BREAKS", H // 2 + 112, F_MICRO_SUB, fill=(c, c, cg), tracking=9)
        return bg.convert("RGB")

    if t < 72.2:
        u = (t - 71.0) / 1.2
        bg = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        draw_zygarde_hex_eyes(bg, progress=clamp(u / 0.45), pulse_ring=clamp((u - 0.42) / 0.58))
        return bg.convert("RGB")

    if t < 74.2:
        u = (t - 72.2) / 2.0
        al = clamp(u / 0.18) * clamp((1.0 - u) / 0.22)
        bg = Image.new("RGB", (W, H), (0, 0, 0))
        d = ImageDraw.Draw(bg)
        c = int(242 * al)
        c2 = int(198 * al)
        draw_tracked_centered(d, "PLAYABLE NOW", H // 2 - 34, F_MICRO_TITLE, fill=(c, c, c), tracking=12)
        draw_tracked_centered(d, "reuben12358.github.io/prismfall-play", H // 2 + 20, F_MICRO_URL, fill=(c2, c2, min(255, int(c2 * 1.12))), tracking=2)
        return bg

    return Image.new("RGB", (W, H), (0, 0, 0))


def _render_chunk(indices):
    out = []
    for fi in indices:
        im = render_frame(fi)
        out.append((fi, im.tobytes()))
    return out


def main():
    os.makedirs(OUT_TMP, exist_ok=True)
    os.makedirs(os.path.dirname(OUT_MP4), exist_ok=True)

    wav_path = os.path.join(OUT_TMP, "act1_audio.wav")
    build_audio_mix(wav_path)

    print("Auditing mastered audio levels...")
    res = subprocess.run(
        ["ffmpeg", "-i", wav_path, "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True
    )
    tail_lines = [ln.strip() for ln in res.stderr.splitlines() if ln.strip().startswith(("I:", "LRA:", "Peak:", "Threshold:"))]
    for ln in tail_lines:
        print(" ", ln)

    # Verify pure digital-zero silence vacuum (63.5..66.1s)
    with wave.open(wav_path, "rb") as wf:
        raw = wf.readframes(wf.getnframes())
    pcm = np.frombuffer(raw, dtype=np.int16).reshape(-1, 2)
    sil_max = int(np.max(np.abs(pcm[int(63.5 * SR) : int(66.1 * SR)])))
    clips = int(np.sum(np.abs(pcm) >= 32766))
    print(f"Silence vacuum max sample (63.5-66.1s): {sil_max} | Clipped samples: {clips}")

    # Capture 28 key-beat QA frames covering EVERY v2 fix + scene!
    qa_times = [
        4.8, 8.8, 10.0, 11.8, 13.4, 16.0,
        17.6, 20.0, 23.2, 26.5, 28.1, 30.5,
        32.8, 33.6, 36.2, 38.4, 41.2, 42.9,
        45.8, 46.6, 49.2, 49.9, 50.3, 54.6,
        56.8, 61.5, 62.9, 68.5, 71.8, 73.2,
    ]
    qa_set = {int(round(ts * FPS)): ts for ts in qa_times}
    captured = {}

    cmd = [
        "ffmpeg", "-y", "-v", "warning",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS), "-i", "pipe:0",
        "-i", wav_path,
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        OUT_MP4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    workers = min(4, os.cpu_count() or 2)
    chunk_size = 32
    chunks = [list(range(i, min(N_FRAMES, i + chunk_size))) for i in range(0, N_FRAMES, chunk_size)]
    print(f"Rendering v2 {N_FRAMES} frames ({W}x{H} @ {FPS}fps, {DURATION:.1f}s) across {workers} workers...")

    with mp.Pool(workers, initializer=init_worker) as pool:
        rendered = 0
        for batch in pool.imap(_render_chunk, chunks):
            for fi, raw in batch:
                proc.stdin.write(raw)
                if fi in qa_set:
                    captured[fi] = (qa_set[fi], Image.frombytes("RGB", (W, H), raw))
                rendered += 1
            if rendered % 320 < chunk_size or rendered == N_FRAMES:
                print(f"  rendered {rendered}/{N_FRAMES} frames ({rendered / FPS:.1f}s / {DURATION:.1f}s)", flush=True)

    proc.stdin.close()
    rc = proc.wait()
    assert rc == 0, f"ffmpeg failed with rc={rc}"
    sz_mb = os.path.getsize(OUT_MP4) / (1024 * 1024)
    print(f"Encoded Full-HD Act I Trailer v2: {OUT_MP4} ({sz_mb:.2f} MiB)")

    ordered = [captured[k] for k in sorted(captured)]
    for si, part in enumerate([ordered[:15], ordered[15:]]):
        nc, nr = 5, 3
        cw, ch = 320, 180
        sh = Image.new("RGB", (nc * cw, nr * ch), (10, 12, 18))
        d = ImageDraw.Draw(sh)
        for idx, (ts, im) in enumerate(part):
            r, c = divmod(idx, nc)
            th = im.resize((cw, ch), Image.LANCZOS)
            sh.paste(th, (c * cw, r * ch))
            d.rectangle([c * cw + 4, r * ch + 4, c * cw + 104, r * ch + 22], fill=(8, 10, 16))
            d.text((c * cw + 8, r * ch + 7), f"t = {ts:5.2f}s", fill=(245, 206, 98))
        qp = os.path.join(OUT_TMP, f"act1_v2_qa_sheet_{si + 1}.jpg")
        sh.save(qp, "JPEG", quality=82)
        print(f"Saved v2 QA sheet {si + 1}: {qp} ({os.path.getsize(qp):,} bytes, {len(part)} beats)")


if __name__ == "__main__":
    main()
