#!/usr/bin/env python3
"""Build Pokémon Prismfall Official Teaser Trailer — Rejuvenation V13.5 / V14 Style.

Emulates Pokémon Rejuvenation's iconic version-trailer grammar (V12 / V13 / V13.5 / V14):
  - Scene 1 (0.0 - 7.8s):  Eerie atmospheric cold open, refracted prism shards, sparse gold/white
                           cryptic captions timed to Foundry Bell tolls.
  - Scene 2 (7.8 - 14.5s): Duality split-frames (Lumen Concourse vs Lowlight, Duneholt vs Cindervault)
                           with chromatic glitch tears & blinding eye-flash drop setup.
  - Scene 3 (14.5 - 22.5s): Monumental glowing Prismfall Octagram Crest + rapid beat-synced cycling
                           of all 6 Protagonist silhouettes (PLAYER_A..F) with live artwork masked
                           inside the silhouettes (Rejuv V14 Interceptor signature!).
  - Scene 4 (22.5 - 35.0s): Sleek animated Character Portfolio / Dossier Cards with mid-shot
                           expression flashes (neutral -> angry/shocked/smug on beat!) across the
                           active Rev 2.1 cast (REID, TESSA, MILA, ROMAN, ROOK, SIGRUN, NYX,
                           KAITO, ANJA, ORIN, SOLIS, AURELIUS, HARLAN — ZERO retired cast!).
  - Scene 5 (35.0 - 47.5s): Rapid beat-synced crisp integer-scaled camera pans across our newly
                           overhauled Wave 0-5 hero maps (Lumen Concourse, Tetherline, Mast Glacier,
                           The Hart's Run Chalk Geoglyph, Duneholt, Cindervault, Pilgrim Pass).
  - Scene 6 (47.5 - 58.0s): EBDX VS Splash cut-ins + live HD Field Battleback & Multi-Bar Boss
                           Shield-Break climax (Velmora Regional Forms + Eclipse Aegislash!).
  - Scene 7 (58.0 - 68.0s): Rejuv signature dead-stop silence + final cryptic line -> Glass Shatter
                           explosive reveal of Official Prismfall Logo + Play-In-Browser End Slate!

Output: 1280x720 30fps H.264 + AAC 192kbps MP4 + 12-beat Visual QA contact sheet.
"""
import glob
import math
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, "art", "out", "Graphics")
SE_DIR = os.path.join(ROOT, "audio", "gemini_cc0", "SE")
PREV_DIR = os.path.join(ROOT, "maps_out", "previews")
TRAILER_TMP = "/tmp/pf_trailer"
AUDIO_TMP = os.path.join(TRAILER_TMP, "audio")
RGSS_ROOT = "/tmp/pf_repack/root"

W, H = 1280, 720
FPS = 30
DURATION = 68.0
N_FRAMES = int(DURATION * FPS)
SR = 44100

FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
FONT_ITAL = "/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf"
FONT_MONO = "/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


F_TITLE_LG = font(FONT_BOLD, 62)
F_TITLE_MD = font(FONT_BOLD, 44)
F_SUB = font(FONT_BOLD, 24)
F_SERIF_LG = font(FONT_SERIF, 46)
F_SERIF_MD = font(FONT_SERIF, 32)
F_CARD_NAME = font(FONT_BOLD, 48)
F_CARD_ROLE = font(FONT_ITAL, 22)
F_LOC = font(FONT_BOLD, 28)
F_LOC_SUB = font(FONT_MONO, 16)
F_HUD = font(FONT_BOLD, 22)
F_HUD_SM = font(FONT_BOLD, 16)
F_URL = font(FONT_MONO, 26)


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
    arr = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()
    return arr


def build_audio_mix(out_wav):
    """Master a 68.0s stereo soundtrack matching Rejuvenation V13.5/V14 trailer pacing."""
    total_samples = int(DURATION * SR)
    mix = np.zeros((total_samples, 2), dtype=np.float32)

    def add_clip(arr, start_s, gain=1.0, fade_in=0.02, fade_out=0.08, src_start=0.0, max_dur=None):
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

    # 1. Cold open (0.0 - 14.5s): Atmospheric Title - Prismfall.ogg
    bgm_open = decode_audio_stereo(os.path.join(AUDIO_TMP, "title_prismfall.ogg"))
    add_clip(bgm_open, 0.0, gain=0.72, fade_in=0.8, fade_out=0.35, src_start=0.0, max_dur=14.6)

    # 2. High-octane orchestral/electronic drop (14.5 - 58.0s): climax_unbound.ogg
    #    Find its peak-energy drop onset after 20s so the trailer hits full adrenaline at 14.5s!
    bgm_drop = decode_audio_stereo(os.path.join(AUDIO_TMP, "climax_unbound.ogg"))
    # Compute 0.5s window RMS energy to pick an iconic high-energy entry point (~32s into track)
    win = SR // 2
    rms = np.sqrt(np.mean(bgm_drop[: len(bgm_drop) // win * win].reshape(-1, win, 2) ** 2, axis=(1, 2)))
    # Search 18s..60s for strongest sustained entrance
    best_idx = 36 + int(np.argmax(rms[36:120]))
    drop_src = max(0.0, best_idx * 0.5 - 0.1)
    print(f"Selected climax drop src_start={drop_src:.2f}s (rms={rms[best_idx]:.3f})")
    add_clip(bgm_drop, 14.5, gain=0.82, fade_in=0.06, fade_out=0.20, src_start=drop_src, max_dur=43.6)

    # 3. End slate swell (60.2 - 68.0s): triumphant return of Title - Prismfall.ogg
    add_clip(bgm_open, 60.2, gain=0.80, fade_in=0.15, fade_out=1.6, src_start=18.0, max_dur=7.8)

    # 4. Bespoke Prismfall anime SFX accents (timed to exact visual transitions!)
    sfx_events = [
        ("PF_Foundry_Bell.ogg",          1.15, 0.72),
        ("PF_Foundry_Bell.ogg",          4.60, 0.55),
        ("Glitch Tear Static.ogg",       7.80, 0.52),
        ("Glitch Tear Static.ogg",      11.10, 0.48),
        ("PF_SFX_EyeLockFlash.ogg",     14.05, 0.78),
        ("Glass Shatter Burst.ogg",     14.48, 0.85),
        ("PF_SFX_AuraBurst.ogg",        14.55, 0.65),
        ("PF_SFX_FlashStep_Sonido.ogg", 22.50, 0.62),
        ("Ace Eye-Flash Zing.ogg",      24.30, 0.58),
        ("Ace Eye-Flash Zing.ogg",      27.40, 0.58),
        ("VS Cutin Lightning.ogg",      30.40, 0.62),
        ("PF_SFX_TimeResume.ogg",       35.00, 0.65),
        ("VS Cutin Lightning.ogg",      47.50, 0.78),
        ("PF_SFX_FireForce_Punch.ogg",  51.80, 0.72),
        ("PF_Bell_Break.ogg",           53.40, 0.82),
        ("Glass Shatter Burst.ogg",     53.45, 0.70),
        ("PF_SFX_VoidErase.ogg",        57.95, 0.82),
        ("Glass Shatter Burst.ogg",     60.18, 0.85),
        ("PF_Badge_Chord_18.ogg",       60.25, 0.72),
    ]
    for fn, ts, g in sfx_events:
        p = os.path.join(SE_DIR, fn)
        if os.path.exists(p):
            s = decode_audio_stereo(p)
            add_clip(s, ts, gain=g, fade_in=0.005, fade_out=0.05)

    # Soft-clip + normalize to -1.5 dBFS cleanly
    peak = float(np.max(np.abs(mix))) + 1e-6
    target = 10 ** (-1.5 / 20.0)
    mix = np.tanh((mix / peak) * 1.12) * target
    pcm16 = np.clip(mix * 32767.0, -32767, 32767).astype(np.int16)
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm16.tobytes())
    print(f"Mastered stereo trailer audio: {out_wav} ({DURATION:.1f}s)")


def load_rgba(path):
    return Image.open(path).convert("RGBA")


def slice_strip_frame(im, frame_idx=0):
    """Properly slice a single frame from a horizontal B2W2/EBDX sprite strip (never squish!)."""
    w, h = im.size
    if w >= h * 2:
        n = max(1, round(w / h))
        fw = w // n
        i = frame_idx % n
        return im.crop((i * fw, 0, (i + 1) * fw, h))
    return im


def trim_alpha(im):
    bb = im.getbbox()
    return im.crop(bb) if bb else im


def scale_nearest(im, factor):
    return im.resize((max(1, int(im.width * factor)), max(1, int(im.height * factor))), Image.NEAREST)


def fit_cover(im, tw, th, resample=Image.LANCZOS):
    rw, rh = tw / im.width, th / im.height
    s = max(rw, rh)
    nw, nh = int(math.ceil(im.width * s)), int(math.ceil(im.height * s))
    r = im.resize((nw, nh), resample)
    x0 = (nw - tw) // 2
    y0 = (nh - th) // 2
    return r.crop((x0, y0, x0 + tw, y0 + th))


def draw_centered_text(draw, text, y, fnt, fill=(245, 245, 250), shadow=(6, 8, 16), tracking=0):
    if tracking <= 0:
        bb = draw.textbbox((0, 0), text, font=fnt)
        tw = bb[2] - bb[0]
        x = (W - tw) // 2
        if shadow:
            draw.text((x + 3, y + 3), text, font=fnt, fill=shadow)
        draw.text((x, y), text, font=fnt, fill=fill)
        return
    # Manual letter-spacing for cinematic Rejuv-style typography!
    widths = [draw.textbbox((0, 0), ch, font=fnt)[2] for ch in text]
    tot = sum(widths) + tracking * max(0, len(text) - 1)
    x = (W - tot) // 2
    for ch, cw in zip(text, widths):
        if shadow:
            draw.text((x + 3, y + 3), ch, font=fnt, fill=shadow)
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += cw + tracking


def draw_prism_crest(canvas, cx, cy, radius, angle_deg, glow_col=(245, 196, 81), accent_col=(90, 215, 255), alpha=1.0):
    """Draw a radiant rotating geometric Prismfall Octagram & Crowned Shard Crest."""
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    a_main = int(220 * clamp(alpha))
    a_soft = int(95 * clamp(alpha))
    # Outer concentric rings
    for rr, w_px, col in [
        (radius * 1.12, 3, (*accent_col, a_soft)),
        (radius * 1.00, 4, (*glow_col, a_main)),
        (radius * 0.72, 2, (*accent_col, a_main)),
    ]:
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=col, width=w_px)
    # Rotating octagram (two offset squares)
    for rot_off, col in [(0, (*glow_col, a_main)), (45, (*accent_col, a_main))]:
        pts = []
        for k in range(4):
            ang = math.radians(angle_deg + rot_off + k * 90)
            pts.append((cx + math.cos(ang) * radius, cy + math.sin(ang) * radius))
        d.polygon(pts, outline=col, width=4)
    # Central faceted prism diamond rays
    for k in range(8):
        ang = math.radians(-angle_deg * 0.7 + k * 45)
        x1 = cx + math.cos(ang) * (radius * 0.25)
        y1 = cy + math.sin(ang) * (radius * 0.25)
        x2 = cx + math.cos(ang) * (radius * 1.28)
        y2 = cy + math.sin(ang) * (radius * 1.28)
        d.line([(x1, y1), (x2, y2)], fill=(*glow_col, a_soft), width=2)
    # Soft glow pass
    glow = overlay.filter(ImageFilter.GaussianBlur(radius=7))
    canvas.alpha_composite(glow)
    canvas.alpha_composite(overlay)


def draw_prism_particles(canvas, t, seed=42, count=36, palette=((245, 196, 81), (95, 220, 255), (255, 120, 180))):
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    rng = np.random.RandomState(seed)
    xs = rng.uniform(0, W, count)
    ys = rng.uniform(0, H, count)
    sp = rng.uniform(18, 62, count)
    sz = rng.uniform(3, 10, count)
    ph = rng.uniform(0, math.tau, count)
    for i in range(count):
        px = (xs[i] + math.sin(t * 0.7 + ph[i]) * 24) % W
        py = (ys[i] - t * sp[i]) % H
        al = int(75 + 95 * (0.5 + 0.5 * math.sin(t * 2.4 + ph[i])))
        col = palette[i % len(palette)]
        r = sz[i]
        pts = [(px, py - r), (px + r * 0.65, py), (px, py + r), (px - r * 0.65, py)]
        d.polygon(pts, fill=(*col, al))
    canvas.alpha_composite(overlay)


def apply_glitch(im_rgb, strength=1.0, seed=0):
    arr = np.array(im_rgb, dtype=np.uint8)
    rng = np.random.RandomState(seed)
    shift = int(10 * strength)
    if shift > 0:
        out = arr.copy()
        out[:, shift:, 0] = arr[:, :-shift, 0]
        out[:, :-shift, 2] = arr[:, shift:, 2]
        # Horizontal tear slices
        for _ in range(int(7 * strength)):
            y0 = rng.randint(0, H - 24)
            bh = rng.randint(4, 22)
            dx = rng.randint(-28, 29)
            out[y0 : y0 + bh] = np.roll(out[y0 : y0 + bh], dx, axis=1)
        return Image.fromarray(out)
    return im_rgb


def apply_letterbox(im, bar_h=56):
    if bar_h <= 0:
        return im
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, bar_h], fill=(6, 8, 14))
    d.rectangle([0, H - bar_h, W, H], fill=(6, 8, 14))
    return im


def make_vignette():
    yy, xx = np.mgrid[0:H, 0:W]
    nx = (xx - W / 2) / (W / 2)
    ny = (yy - H / 2) / (H / 2)
    r2 = np.clip(nx * nx + ny * ny, 0.0, 2.0)
    a = np.clip((r2 - 0.55) * 145, 0, 175).astype(np.uint8)
    rgba = np.zeros((H, W, 4), dtype=np.uint8)
    rgba[:, :, 0] = 6; rgba[:, :, 1] = 8; rgba[:, :, 2] = 16; rgba[:, :, 3] = a
    return Image.fromarray(rgba, "RGBA")


def load_map_crop_source(mid):
    """Render a 100% CLEAN, ZERO-DEBUG-BOX cinematic map plate directly from raw .npy + TileCache!"""
    cache_dir = os.path.join(TRAILER_TMP, "clean_maps")
    os.makedirs(cache_dir, exist_ok=True)
    out_p = os.path.join(cache_dir, f"{mid}.png")
    if os.path.exists(out_p):
        return Image.open(out_p).convert("RGB")

    sys.path.insert(0, os.path.join(ROOT, "mapgen"))
    import render as R
    import yaml

    spec_p = sorted(glob.glob(os.path.join(ROOT, "mapgen", "specs", "**", f"{mid}_*.yaml"), recursive=True))[0]
    spec = yaml.safe_load(open(spec_p, encoding="utf-8"))
    tid = int(spec["tileset"])
    arr = np.load(os.path.join(ROOT, "mapgen", "data", "raw", f"{mid}.npy"))
    _, H_m, W_m = arr.shape
    tc = R.TileCache(R.tilesets()[tid])
    im = Image.new("RGBA", (W_m * 32, H_m * 32), (10, 14, 24, 255))
    for z in range(3):
        for y in range(H_m):
            for x in range(W_m):
                t_id = int(arr[z, y, x])
                if t_id > 0:
                    tile = tc.tile(t_id)
                    if tile is not None:
                        im.alpha_composite(tile, (x * 32, y * 32))
    rgb = im.convert("RGB")
    rgb.save(out_p)
    return rgb


def pan_map_frame(im_map, u, start_xy, end_xy, zoom_px_w=640, zoom_px_h=360):
    """Crisp nearest-neighbor integer-scaled pan across an overhauled Prismfall map."""
    cx = start_xy[0] + (end_xy[0] - start_xy[0]) * u
    cy = start_xy[1] + (end_xy[1] - start_xy[1]) * u
    x0 = int(clamp(cx - zoom_px_w / 2, 0, max(0, im_map.width - zoom_px_w)))
    y0 = int(clamp(cy - zoom_px_h / 2, 0, max(0, im_map.height - zoom_px_h)))
    crop = im_map.crop((x0, y0, min(im_map.width, x0 + zoom_px_w), min(im_map.height, y0 + zoom_px_h)))
    return crop.resize((W, H), Image.NEAREST)


def load_assets():
    """Preload all verified active Rev 2.1 assets into memory for lightning-fast 30fps rendering."""
    A = {}
    A["vignette"] = make_vignette()

    # Title layers
    A["bg_ruin"] = fit_cover(Image.open(os.path.join(ART, "Titles", "bg_ruin.png")).convert("RGB"), W, H, Image.NEAREST)
    A["bg_main"] = fit_cover(Image.open(os.path.join(ART, "Titles", "bg.png")).convert("RGB"), W, H, Image.NEAREST)
    A["bg_acts"] = [
        fit_cover(Image.open(os.path.join(ART, "Titles", fn)).convert("RGB"), W, H, Image.NEAREST)
        for fn in ["bg.png", "bg_act2.png", "bg_act3.png", "bg_act4.png", "bg_act5.png", "bg_act6.png"]
    ]
    A["logo"] = load_rgba(os.path.join(ART, "Titles", "prismfall_logo.png"))

    # 6 Protagonist silhouettes (PLAYER_A..F)
    protags = []
    for ch in ["PLAYER_A", "PLAYER_B", "PLAYER_C", "PLAYER_D", "PLAYER_E", "PLAYER_F"]:
        im = load_rgba(os.path.join(ART, "Trainers", f"{ch}.png"))
        fr = trim_alpha(slice_strip_frame(im, 0))
        s = max(2, round(430 / max(1, fr.height)))
        protags.append(scale_nearest(fr, s))
    A["protags"] = protags

    # Character Dossier Cards (100% Active Rev 2.1 Cast — ZERO retired names!)
    def load_char_card(name, title, trainer_fn, port_base, alt_expr, accent):
        tr = load_rgba(os.path.join(ART, "Trainers", trainer_fn))
        p_norm = load_rgba(os.path.join(ART, "Portraits", f"{port_base}_neutral.png")) if os.path.exists(os.path.join(ART, "Portraits", f"{port_base}_neutral.png")) else load_rgba(os.path.join(ART, "Portraits", f"{port_base}.png"))
        alt_p = os.path.join(ART, "Portraits", f"{port_base}_{alt_expr}.png")
        p_alt = load_rgba(alt_p) if os.path.exists(alt_p) else p_norm
        return dict(name=name, title=title, tr=tr, p_norm=p_norm, p_alt=p_alt, accent=accent)

    A["cards"] = [
        load_char_card("REID",       "RIVAL · BRIARWICK",       "RIVAL_REID.png",      "REID",     "angry",   (88, 196, 255)),
        load_char_card("TESSA",      "RIVAL · SALTMERE",        "RIVAL_TESSA.png",     "TESSA",    "shocked", (255, 132, 178)),
        load_char_card("MILA",       "RIVAL · LUMEN",           "RIVAL_MILA.png",      "MILA",     "smug",    (132, 232, 168)),
        load_char_card("ROMAN",      "RIVAL · DUNEHOLT",        "RIVAL_ROMAN.png",     "ROMAN",    "angry",   (245, 176, 82)),
        load_char_card("ROOK",       "WARDEN OF SALTMERE",      "LEADER_ROOK.png",     "ROOK",     "angry",   (255, 118, 92)),
        load_char_card("SIGRUN",     "WARDEN OF ISENMAR",       "LEADER_SIGRUN.png",   "SIGRUN",   "angry",   (112, 220, 255)),
        load_char_card("NYX",        "WARDEN OF UNDERVEIL",     "LEADER_NYX.png",      "NYX",      "smug",    (190, 125, 255)),
        load_char_card("KAITO",      "PROVING DOJO MASTER",     "LEADER_KAITO.png",    "KAITO",    "angry",   (255, 198, 72)),
        load_char_card("DIR. ORIN",  "THE DIRECTORATE",         "DIRECTOR_ORIN.png",   "ORIN",     "angry",   (255, 86, 106)),
        load_char_card("DR. SOLIS",  "PRISM RESEARCHER",        "DOCTOR_SOLIS.png",    "SOLIS",    "shocked", (110, 235, 225)),
        load_char_card("AURELIUS",   "GILDED SOVEREIGN",        "GILDED_AURELIUS.png", "AURELIUS", "smug",    (255, 206, 84)),
        load_char_card("HARLAN",     "VELMORA CHAMPION",        "CHAMPION_HARLAN.png", "HARLAN",   "neutral", (245, 235, 185)),
    ]

    # Clean, ZERO-DEBUG-BOX Hero Map Plates!
    A["maps"] = {
        mid: load_map_crop_source(mid)
        for mid in [180, 181, 194, 200, 240, 700, 721, 732, 880]
    }

    # EBDX VS Cards & Battle Assets
    A["vs_cards"] = [
        ("GILDED AURELIUS", load_rgba(os.path.join(ART, "EBDX", "VS", "AURELIUS.png")), (245, 196, 81)),
        ("DIRECTOR ORIN",   load_rgba(os.path.join(ART, "EBDX", "VS", "ORIN.png")) if os.path.exists(os.path.join(ART, "EBDX", "VS", "ORIN.png")) else load_rgba(os.path.join(ART, "EBDX", "VS", "HARLAN.png")), (255, 88, 108)),
        ("WARDEN SIGRUN",   load_rgba(os.path.join(ART, "EBDX", "VS", "SIGRUN.png")) if os.path.exists(os.path.join(ART, "EBDX", "VS", "SIGRUN.png")) else load_rgba(os.path.join(ART, "EBDX", "VS", "CORVIN.png")), (105, 215, 255)),
        ("WARDEN ROOK",     load_rgba(os.path.join(ART, "EBDX", "VS", "ROOK.png")) if os.path.exists(os.path.join(ART, "EBDX", "VS", "ROOK.png")) else load_rgba(os.path.join(ART, "EBDX", "VS", "BRANN.png")), (255, 128, 86)),
    ]
    A["bb_bleed"] = fit_cover(Image.open(os.path.join(ART, "EBDX", "Battlebacks", "battlebg", "field_bleed_hd.png")).convert("RGB"), W, H, Image.LANCZOS)
    A["bb_crystal"] = fit_cover(Image.open(os.path.join(ART, "EBDX", "Battlebacks", "battlebg", "field_crystal_cavern_hd.png")).convert("RGB"), W, H, Image.LANCZOS)
    A["bb_ashen"] = fit_cover(Image.open(os.path.join(ART, "EBDX", "Battlebacks", "battlebg", "field_ashen_waste_hd.png")).convert("RGB"), W, H, Image.LANCZOS)

    A["mon_eclipse"] = load_rgba(os.path.join(ART, "EBDX", "Battlers", "Front", "PF_AEGISLASH_ECLIPSE_BLADE.png"))
    A["mon_flygon"]  = load_rgba(os.path.join(ART, "EBDX", "Battlers", "Front", "FLYGON_1.png"))
    A["mon_honch"]   = load_rgba(os.path.join(ART, "EBDX", "Battlers", "Front", "HONCHKROW_1.png"))
    back_p = os.path.join(RGSS_ROOT, "Graphics", "Pokemon", "Back", "LUCARIO.png")
    if not os.path.exists(back_p):
        back_p = os.path.join(ART, "EBDX", "Battlers", "Front", "DRIFBLIM_1.png")
    A["mon_ally"] = load_rgba(back_p)
    return A


def render_frame(fi, A):
    t = fi / FPS

    # =========================================================================
    # SCENE 1 (0.0 - 7.8s): Eerie Atmospheric Cold Open (Rejuv V14 Dread Hook)
    # =========================================================================
    if t < 7.8:
        bg = ImageEnhance.Brightness(A["bg_ruin"]).enhance(0.24 + 0.08 * math.sin(t * 0.9))
        dx = int(18 * math.sin(t * 0.3))
        bg = ImageChops.offset(bg, dx, 0).convert("RGBA")
        draw_prism_crest(bg, W // 2, H // 2, 185 + 12 * math.sin(t * 1.1), t * 14,
                         glow_col=(245, 196, 81), accent_col=(105, 195, 255), alpha=0.22 * clamp(t / 1.5))
        draw_prism_particles(bg, t, seed=11, count=28)
        d = ImageDraw.Draw(bg)
        if 1.1 <= t < 4.4:
            al = clamp((t - 1.1) / 0.5) * clamp((4.4 - t) / 0.5)
            c = int(245 * al)
            draw_centered_text(d, "EVERY LIGHT CASTS A FRACTURE.", H // 2 - 22, F_SERIF_LG,
                               fill=(c, int(c * 0.95), int(c * 0.85)), tracking=6)
        elif 4.6 <= t < 7.65:
            al = clamp((t - 4.6) / 0.45) * clamp((7.65 - t) / 0.45)
            c = int(245 * al)
            draw_centered_text(d, "EVERY OATH HAS A PRICE.", H // 2 - 22, F_SERIF_LG,
                               fill=(c, int(c * 0.86), int(c * 0.62)), tracking=6)
        bg.alpha_composite(A["vignette"])
        out = apply_letterbox(bg.convert("RGB"), 64)
        if t < 0.7:
            out = ImageEnhance.Brightness(out).enhance(t / 0.7)
        return out

    # =========================================================================
    # SCENE 2 (7.8 - 14.5s): Duality Split-Frames + Glitch Heartbeat
    # =========================================================================
    if t < 14.5:
        if t < 11.1:
            u = (t - 7.8) / 3.3
            top_im = pan_map_frame(A["maps"][180], u, (900, 620), (1320, 680), 640, 360)
            bot_im = pan_map_frame(A["maps"][181], u, (1120, 560), (680, 740), 640, 360)
            lbl_top, lbl_bot = "THE CONCOURSE", "THE LOWLIGHT"
        else:
            u = (t - 11.1) / 3.4
            top_im = pan_map_frame(A["maps"][200], u, (520, 620), (960, 700), 640, 360)
            bot_im = pan_map_frame(A["maps"][240], u, (920, 620), (500, 760), 640, 360)
            lbl_top, lbl_bot = "DUNEHOLT", "CINDERVAULT"

        comp = Image.new("RGB", (W, H), (8, 10, 18))
        comp.paste(top_im.crop((0, 0, W, H // 2)), (0, 0))
        comp.paste(bot_im.crop((0, H // 2, W, H)), (0, H // 2))
        if (7.8 <= t < 8.12) or (11.1 <= t < 11.40) or (12.85 <= t < 13.15):
            comp = apply_glitch(comp, strength=1.35, seed=fi)

        comp = comp.convert("RGBA")
        d = ImageDraw.Draw(comp)
        d.rectangle([0, H // 2 - 4, W, H // 2 + 4], fill=(245, 196, 81, 240))
        d.rectangle([0, H // 2 - 1, W, H // 2 + 1], fill=(255, 255, 255, 255))
        d.rectangle([0, H // 2 - 58, W, H // 2 - 8], fill=(8, 12, 22, 155))
        d.rectangle([0, H // 2 + 8, W, H // 2 + 54], fill=(8, 12, 22, 155))
        if t < 13.0:
            draw_centered_text(d, lbl_top, H // 2 - 46, F_SUB, fill=(245, 215, 130), tracking=8)
            draw_centered_text(d, lbl_bot, H // 2 + 16, F_SUB, fill=(140, 215, 255), tracking=8)
        else:
            veil = Image.new("RGBA", (W, H), (6, 8, 16, int(195 * clamp((t - 13.0) / 0.5))))
            comp.alpha_composite(veil)
            d = ImageDraw.Draw(comp)
            draw_centered_text(d, "WHO HOLDS THE PRISM WHEN THE SKY BREAKS?", H // 2 - 18, F_SUB,
                               fill=(255, 245, 220), tracking=5)

        comp.alpha_composite(A["vignette"])
        out = apply_letterbox(comp.convert("RGB"), 60)
        if t >= 14.08:
            fl = ease_out((t - 14.08) / 0.42)
            out = Image.blend(out, Image.new("RGB", (W, H), (255, 252, 240)), fl)
        return out

    # =========================================================================
    # SCENE 3 (14.5 - 22.5s): Symbolic Prism Crest + 6 Protagonist Silhouettes
    # =========================================================================
    if t < 22.5:
        lt = t - 14.5
        beat_dur = 0.6667
        beat_idx = int(lt / beat_dur)
        beat_u = (lt % beat_dur) / beat_dur

        bg_act = A["bg_acts"][beat_idx % len(A["bg_acts"])]
        base = ImageEnhance.Brightness(bg_act).enhance(0.32 + 0.14 * (1.0 - beat_u)).convert("RGBA")

        sw = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sw)
        r_ring = 140 + ease_out(beat_u) * 440
        al_ring = int(170 * (1.0 - beat_u))
        sd.ellipse([W // 2 - r_ring, H // 2 - r_ring, W // 2 + r_ring, H // 2 + r_ring],
                   outline=(110, 225, 255, al_ring), width=5)
        base.alpha_composite(sw)

        draw_prism_crest(base, W // 2, H // 2, 220 + 18 * (1.0 - beat_u), lt * 42,
                         glow_col=(245, 196, 81), accent_col=(95, 220, 255), alpha=0.92)

        sp = A["protags"][beat_idx % 6]
        sc = 1.0 + 0.08 * (1.0 - ease_out(beat_u))
        sp_s = sp.resize((int(sp.width * sc), int(sp.height * sc)), Image.NEAREST)
        alpha_mask = sp_s.split()[3]

        # Uniform moody cosmic/act sky fill strictly inside silhouette (zero bright raw pixel bleed!)
        fill_src = ImageEnhance.Brightness(A["bg_acts"][(beat_idx + 3) % len(A["bg_acts"])]).enhance(0.85)
        ox = int((lt * 140) % W)
        fill_pan = ImageChops.offset(fill_src, ox, 0).crop((
            (W - sp_s.width) // 2, (H - sp_s.height) // 2,
            (W + sp_s.width) // 2, (H + sp_s.height) // 2
        )).convert("RGBA")
        rim = Image.new("RGBA", (sp_s.width + 16, sp_s.height + 16), (0, 0, 0, 0))
        rim.paste(Image.new("RGBA", sp_s.size, (255, 225, 120, 230)), (8, 8), alpha_mask)
        rim = rim.filter(ImageFilter.GaussianBlur(radius=5))

        px = (W - sp_s.width) // 2
        py = (H - sp_s.height) // 2 + 12
        base.alpha_composite(rim, (px - 8, py - 8))
        sil_core = Image.new("RGBA", sp_s.size, (12, 16, 34, 245))
        sil_art = Image.blend(sil_core, fill_pan, 0.42)
        base.paste(sil_art, (px, py), alpha_mask)

        draw_prism_particles(base, t, seed=33, count=42)
        d = ImageDraw.Draw(base)
        if lt < 4.0:
            draw_centered_text(d, "SIX VOICES · ONE FRACTURED REGION", H - 102, F_SUB, fill=(245, 210, 120), tracking=7)
        else:
            draw_centered_text(d, "CHOOSE YOUR PATH THROUGH VELMORA", H - 102, F_SUB, fill=(140, 230, 255), tracking=7)

        base.alpha_composite(A["vignette"])
        out = apply_letterbox(base.convert("RGB"), 52)
        if lt < 0.35:
            out = Image.blend(Image.new("RGB", (W, H), (255, 252, 240)), out, ease_out(lt / 0.35))
        return out

    # =========================================================================
    # SCENE 4 (22.5 - 35.0s): Character Portfolio / Dossier Cards
    # =========================================================================
    if t < 35.0:
        lt = t - 22.5
        group_dur = 3.125
        g_idx = min(3, int(lt / group_dur))
        gu = (lt - g_idx * group_dur) / group_dur
        group_titles = [
            "THE RIVALS OF VELMORA",
            "BONDS TESTED IN GLASSLIGHT",
            "WARDENS & THE DIRECTORATE",
            "ARCHITECTS OF THE PRISMFALL",
        ]
        cards = A["cards"][g_idx * 3 : g_idx * 3 + 3]

        bg = ImageEnhance.Brightness(A["bg_acts"][(g_idx + 1) % 6]).enhance(0.22).convert("RGBA")
        draw_prism_crest(bg, W // 2, H // 2, 260, t * 22, glow_col=cards[1]["accent"], accent_col=(245, 196, 81), alpha=0.28)
        draw_prism_particles(bg, t, seed=44 + g_idx, count=30)

        card_w, card_h = 340, 440
        gap = 36
        start_x = (W - (card_w * 3 + gap * 2)) // 2
        expr_flash = (gu >= 0.56)
        just_shifted = (0.56 <= gu < 0.64)

        for ci, cinfo in enumerate(cards):
            slide_u = ease_out((gu - ci * 0.06) / 0.22)
            cy_off = int((1.0 - slide_u) * (180 if ci % 2 == 0 else -180))
            cx = start_x + ci * (card_w + gap)
            cy = 152 + cy_off

            card = Image.new("RGBA", (card_w, card_h), (14, 18, 30, 238))
            cd = ImageDraw.Draw(card)
            acc = cinfo["accent"]
            cd.rectangle([0, 0, card_w, 8], fill=(*acc, 255))
            cd.rectangle([0, card_h - 6, card_w, card_h], fill=(*acc, 220))
            cd.rectangle([0, 0, card_w - 1, card_h - 1], outline=(*acc, 185), width=2)
            cd.polygon([(0, 120), (card_w, 40), (card_w, 220), (0, 300)], fill=(*acc, 32))

            port = cinfo["p_alt"] if expr_flash else cinfo["p_norm"]
            port_s = scale_nearest(port, 2)
            px = (card_w - port_s.width) // 2
            py = 24
            cd.rectangle([px - 4, py - 4, px + port_s.width + 4, py + port_s.height + 4],
                         fill=(8, 10, 18, 255), outline=(*acc, 230), width=2)
            card.alpha_composite(port_s, (px, py))

            tr_fr = trim_alpha(slice_strip_frame(cinfo["tr"], fi // 4))
            sc_t = max(1, min(2, int(118 / max(1, tr_fr.height))))
            tr_s = scale_nearest(tr_fr, sc_t)
            card.alpha_composite(tr_s, ((card_w - tr_s.width) // 2, 230 + (120 - tr_s.height) // 2))

            bb_n = cd.textbbox((0, 0), cinfo["name"], font=F_CARD_NAME)
            cd.text(((card_w - (bb_n[2] - bb_n[0])) // 2 + 2, 346), cinfo["name"], font=F_CARD_NAME, fill=(6, 8, 16, 255))
            cd.text(((card_w - (bb_n[2] - bb_n[0])) // 2, 344), cinfo["name"], font=F_CARD_NAME, fill=(248, 246, 240, 255))
            bb_r = cd.textbbox((0, 0), cinfo["title"], font=F_CARD_ROLE)
            cd.text(((card_w - (bb_r[2] - bb_r[0])) // 2, 400), cinfo["title"], font=F_CARD_ROLE, fill=(*acc, 255))

            if just_shifted:
                card = Image.blend(card, Image.new("RGBA", card.size, (255, 250, 235, 255)), 0.45)

            bg.alpha_composite(card, (cx, cy))

        d = ImageDraw.Draw(bg)
        draw_centered_text(d, group_titles[g_idx], 74, F_SUB, fill=(245, 206, 102), tracking=9)
        bg.alpha_composite(A["vignette"])
        out = apply_letterbox(bg.convert("RGB"), 48)
        if just_shifted:
            out = apply_glitch(out, strength=0.75, seed=fi)
        return out

    # =========================================================================
    # SCENE 5 (35.0 - 47.5s): Grand World Tour (100% Clean Plates & Player Copy!)
    # =========================================================================
    if t < 47.5:
        lt = t - 35.0
        tour = [
            (180, "LUMEN CONCOURSE",   "CAPITAL OF ZENITH · GRAND PLAZA",         (960, 520),  (1620, 720), 640, 360),
            (732, "THE TETHERLINE",    "SKYWAY ARCHIPELAGO · ABOVE THE CLOUDS",   (620, 480),  (1320, 560), 640, 360),
            (721, "THE MAST GLACIER",  "ISENMAR FROZEN WRECKS",                   (960, 1450), (1160, 2200), 640, 360),
            (700, "THE HART'S RUN",    "ANCIENT CHALK GEOGLYPH · HIGHWOLD",       (1940, 380), (2280, 460), 960, 540),
            (200, "DUNEHOLT BAZAAR",   "SANDSTONE TERRACE CITY",                  (460, 520),  (1060, 880), 640, 360),
            (240, "CINDERVAULT FORGE", "BASALT CRUCIBLE TERRACES",                (520, 540),  (1040, 880), 640, 360),
        ]
        seg_dur = 12.5 / len(tour)
        idx = min(len(tour) - 1, int(lt / seg_dur))
        u = (lt - idx * seg_dur) / seg_dur
        mid, loc_name, loc_sub, p0, p1, zw, zh = tour[idx]

        frame = pan_map_frame(A["maps"][mid], ease_in_out(u), p0, p1, zw, zh).convert("RGBA")
        frame.alpha_composite(A["vignette"])
        draw_prism_particles(frame, t, seed=70 + idx, count=18)

        slide = ease_out(u / 0.25)
        bx = int(-340 + 382 * slide)
        by = H - 134
        d = ImageDraw.Draw(frame)
        d.rectangle([bx, by, bx + 490, by + 78], fill=(10, 14, 26, 225))
        d.rectangle([bx, by, bx + 8, by + 78], fill=(245, 196, 81, 255))
        d.rectangle([bx, by, bx + 490, by + 78], outline=(245, 196, 81, 140), width=2)
        d.text((bx + 24, by + 12), loc_name, font=F_LOC, fill=(250, 248, 240, 255))
        d.text((bx + 24, by + 48), loc_sub, font=F_LOC_SUB, fill=(135, 220, 255, 255))

        d.rectangle([W - 495, 26, W - 36, 62], fill=(10, 14, 26, 185))
        d.text((W - 476, 34), "THE VELMORA REGION · 669 HANDCRAFTED MAPS", font=F_LOC_SUB, fill=(245, 206, 102, 255))

        out = frame.convert("RGB")
        if u < 0.08:
            out = Image.blend(Image.new("RGB", (W, H), (255, 250, 238)), out, u / 0.08)
        return out

    # =========================================================================
    # SCENE 6 (47.5 - 58.0s): EBDX VS Cut-Ins + Live Multi-Bar Boss Shield-Break!
    # =========================================================================
    if t < 58.0:
        lt = t - 47.5
        if lt < 3.7:
            v_dur = 3.7 / 4.0
            vi = min(3, int(lt / v_dur))
            vu = (lt - vi * v_dur) / v_dur
            v_name, v_im, v_col = A["vs_cards"][vi]

            bg = Image.new("RGBA", (W, H), (10, 12, 22, 255))
            d = ImageDraw.Draw(bg)
            d.polygon([(0, 180), (W, 100), (W, 540), (0, 620)], fill=(*v_col, 48))
            d.polygon([(0, 240), (W, 180), (W, 470), (0, 530)], fill=(*v_col, 195))
            d.line([(0, 240), (W, 180)], fill=(255, 255, 255, 240), width=5)
            d.line([(0, 530), (W, 470)], fill=(255, 255, 255, 240), width=5)

            vs_s = scale_nearest(v_im, max(2, round(320 / max(1, v_im.height))))
            sx = int(W * 0.56 - (1.0 - ease_out(vu / 0.35)) * 280)
            sy = (H - vs_s.height) // 2
            bg.alpha_composite(vs_s, (sx, sy))

            d.text((88, 250), "VS", font=F_TITLE_LG, fill=(10, 12, 22, 255))
            d.text((84, 246), "VS", font=F_TITLE_LG, fill=(255, 250, 235, 255))
            d.text((86, 336), v_name, font=F_TITLE_MD, fill=(10, 12, 22, 255))
            d.text((82, 332), v_name, font=F_TITLE_MD, fill=(255, 255, 255, 255))
            d.text((84, 396), "MULTI-BAR WARDEN & BOSS BATTLES", font=F_LOC_SUB, fill=(20, 24, 38, 255))

            out = bg.convert("RGB")
            if vu < 0.12:
                out = Image.blend(Image.new("RGB", (W, H), (255, 255, 255)), out, vu / 0.12)
            return out

        bu = (lt - 3.7) / 6.8
        if bu < 0.34:
            arena = A["bb_crystal"]
            foe_sheet = A["mon_flygon"]
            foe_name = "VELMORAN FLYGON"
            foe_lvl = "Lv.68"
            field_lbl = "CRYSTAL CAVERN FIELD"
            shields_left = 3
            shatter_fx = False
        else:
            arena = A["bb_bleed"]
            foe_sheet = A["mon_eclipse"]
            foe_name = "ECLIPSE AEGISLASH"
            foe_lvl = "Lv.82"
            field_lbl = "BLEED FRACTURE FIELD · 46 WILD BOSSES"
            shatter_t = (t - 53.4)
            shields_left = 2 if shatter_t < 0 else 1
            shatter_fx = (0.0 <= shatter_t < 0.75)

        bg = arena.copy().convert("RGBA")
        shx = int(14 * math.sin(fi * 2.7)) if shatter_fx else 0
        shy = int(10 * math.cos(fi * 3.1)) if shatter_fx else 0

        foe_fr = trim_alpha(slice_strip_frame(foe_sheet, fi // 2))
        sc_f = max(2, round(270 / max(1, foe_fr.height)))
        foe_s = scale_nearest(foe_fr, sc_f)
        bob = int(6 * math.sin(t * 5.0))
        fx = int(W * 0.64 - foe_s.width // 2) + shx
        fy = int(H * 0.44 - foe_s.height // 2) + bob + shy

        aura = Image.new("RGBA", (foe_s.width + 24, foe_s.height + 24), (0, 0, 0, 0))
        acol = (255, 95, 130, 210) if shatter_fx else (120, 225, 255, 175)
        aura.paste(Image.new("RGBA", foe_s.size, acol), (12, 12), foe_s.split()[3])
        aura = aura.filter(ImageFilter.GaussianBlur(radius=9))
        bg.alpha_composite(aura, (fx - 12, fy - 12))
        bg.alpha_composite(foe_s, (fx, fy))

        ally_fr = trim_alpha(slice_strip_frame(A["mon_ally"], fi // 3))
        sc_a = max(2, round(220 / max(1, ally_fr.height)))
        ally_s = scale_nearest(ally_fr, sc_a)
        bg.alpha_composite(ally_s, (165 + shx // 2, H - ally_s.height - 68 + shy // 2))

        d = ImageDraw.Draw(bg)
        hx, hy = 58 + shx // 2, 54 + shy // 2
        d.rectangle([hx, hy, hx + 460, hy + 106], fill=(12, 16, 28, 232))
        d.rectangle([hx, hy, hx + 460, hy + 106], outline=(245, 196, 81, 235), width=3)
        d.text((hx + 18, hy + 12), f"{foe_name}   {foe_lvl}", font=F_HUD, fill=(252, 248, 238, 255))
        hp_frac = 0.78 if bu < 0.34 else (0.14 if t < 53.4 else 0.92)
        d.rectangle([hx + 18, hy + 48, hx + 436, hy + 68], fill=(32, 36, 48, 255), outline=(90, 100, 125, 255), width=2)
        bar_col = (245, 86, 98, 255) if hp_frac < 0.25 else (82, 228, 152, 255)
        d.rectangle([hx + 20, hy + 50, hx + 20 + int(414 * hp_frac), hy + 66], fill=bar_col)
        d.text((hx + 18, hy + 76), "BOSS SHIELDS:", font=F_HUD_SM, fill=(245, 206, 102, 255))
        for si in range(3):
            sx = hx + 166 + si * 34
            sy = hy + 84
            filled = si < shields_left
            pts = [(sx, sy - 9), (sx + 10, sy), (sx, sy + 9), (sx - 10, sy)]
            d.polygon(pts, fill=(105, 225, 255, 255) if filled else (45, 50, 66, 255), outline=(245, 245, 255, 255))

        d.rectangle([W - 500, 54, W - 48, 96], fill=(12, 16, 28, 220), outline=(105, 225, 255, 200), width=2)
        d.text((W - 482, 66), field_lbl, font=F_HUD_SM, fill=(140, 230, 255, 255))

        if t >= 53.4:
            sb_u = clamp((t - 53.4) / 0.35)
            d.rectangle([0, H - 148, W, H - 62], fill=(14, 10, 22, int(230 * sb_u)))
            d.rectangle([0, H - 148, W, H - 143], fill=(255, 95, 115, 255))
            d.rectangle([0, H - 67, W, H - 62], fill=(245, 196, 81, 255))
            draw_centered_text(d, "SHIELD SHATTERED!  ·  46 WILD BOSSES & CUSTOM FIELDS", H - 122, F_SUB,
                               fill=(255, 242, 205), tracking=5)

        draw_prism_particles(bg, t, seed=99, count=36)
        bg.alpha_composite(A["vignette"])
        out = bg.convert("RGB")
        if shatter_fx and (t - 53.4) < 0.22:
            out = Image.blend(Image.new("RGB", (W, H), (255, 245, 230)), out, (t - 53.4) / 0.22)
        if t > 57.65:
            out = ImageEnhance.Brightness(out).enhance(clamp((58.0 - t) / 0.35))
        return out

    # =========================================================================
    # SCENE 7 (58.0 - 68.0s): Rejuv Signature Silence -> Logo & Play-In-Browser
    # =========================================================================
    if t < 60.2:
        bg = Image.new("RGB", (W, H), (5, 7, 13))
        d = ImageDraw.Draw(bg)
        u = (t - 58.0) / 2.2
        al = clamp(u / 0.25) * clamp((1.0 - u) / 0.20)
        c = int(245 * al)
        if u < 0.55:
            draw_centered_text(d, "THE STAGE IS SET.", H // 2 - 22, F_SERIF_LG, fill=(c, c, int(c * 0.92)), tracking=10)
        else:
            draw_centered_text(d, "THE PRISM FALLS.", H // 2 - 22, F_SERIF_LG, fill=(c, int(c * 0.82), int(c * 0.42)), tracking=12)
        return bg

    lt = t - 60.2
    bg = ImageEnhance.Brightness(A["bg_main"]).enhance(0.68).convert("RGBA")
    draw_prism_crest(bg, W // 2, H // 2 - 58, 235, lt * 18,
                     glow_col=(245, 196, 81), accent_col=(105, 225, 255), alpha=0.58)
    draw_prism_particles(bg, t, seed=123, count=48)

    logo = A["logo"]
    sc_l = min(860 / max(1, logo.width), 300 / max(1, logo.height))
    pop = 1.0 + 0.14 * (1.0 - ease_out(lt / 0.45))
    lw, lh = int(logo.width * sc_l * pop), int(logo.height * sc_l * pop)
    logo_s = logo.resize((lw, lh), Image.LANCZOS)
    bg.alpha_composite(logo_s, ((W - lw) // 2, 132 + (240 - lh) // 2))

    d = ImageDraw.Draw(bg)
    cta_a = ease_out((lt - 0.5) / 0.6)
    if cta_a > 0.02:
        d.rectangle([W // 2 - 430, 448, W // 2 + 430, 598], fill=(10, 14, 26, int(222 * cta_a)))
        d.rectangle([W // 2 - 430, 448, W // 2 + 430, 598], outline=(245, 196, 81, int(230 * cta_a)), width=2)
        draw_centered_text(d, "PLAY FREE IN YOUR BROWSER NOW", 470, F_SUB,
                           fill=(245, 206, 102), tracking=6)
        draw_centered_text(d, "reuben12358.github.io/prismfall-play", 516, F_URL,
                           fill=(130, 228, 255), tracking=2)
        draw_centered_text(d, "669 HANDCRAFTED MAPS  ·  46 WILD BOSSES  ·  18 WARDENS", 560, F_HUD_SM,
                           fill=(210, 218, 232), tracking=3)

    bg.alpha_composite(A["vignette"])
    out = bg.convert("RGB")
    if lt < 0.38:
        out = Image.blend(Image.new("RGB", (W, H), (255, 252, 240)), out, ease_out(lt / 0.38))
    if t > 66.5:
        out = ImageEnhance.Brightness(out).enhance(clamp((68.0 - t) / 1.5))
    return out


def main():
    os.makedirs(TRAILER_TMP, exist_ok=True)
    os.makedirs(os.path.join(ROOT, "media"), exist_ok=True)

    wav_path = os.path.join(TRAILER_TMP, "audio_mix.wav")
    build_audio_mix(wav_path)

    print("Loading active Rev 2.1 visual assets...")
    A = load_assets()

    out_mp4 = os.path.join(ROOT, "media", "prismfall_trailer_rejuv_style.mp4")
    cmd = [
        "ffmpeg", "-y", "-v", "warning",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS), "-i", "pipe:0",
        "-i", wav_path,
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        out_mp4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    # Capture 12 key-beat QA frames for our isolated Visual QA critic!
    qa_times = [2.5, 9.2, 12.2, 15.6, 19.2, 24.8, 30.8, 36.2, 42.2, 48.2, 54.0, 62.5]
    qa_frames = {int(ts * FPS): ts for ts in qa_times}
    captured = []

    for fi in range(N_FRAMES):
        im = render_frame(fi, A)
        if fi in qa_frames:
            captured.append((qa_frames[fi], im.copy()))
        proc.stdin.write(im.tobytes())
        if fi % 300 == 0:
            print(f"  rendered {fi}/{N_FRAMES} frames ({fi / FPS:.1f}s / {DURATION:.1f}s)")

    proc.stdin.close()
    rc = proc.wait()
    assert rc == 0, f"ffmpeg failed with rc={rc}"
    print(f"Encoded HD trailer: {out_mp4} ({os.path.getsize(out_mp4) / 1024 / 1024:.2f} MiB)")

    # Assemble 4x3 Visual QA contact sheet (compact JPEG <= 500 KB)
    cw, ch = 360, 202
    sheet = Image.new("RGB", (cw * 4, ch * 3), (10, 12, 20))
    draw = ImageDraw.Draw(sheet)
    for idx, (ts, fr) in enumerate(captured):
        r, c = divmod(idx, 4)
        th = fr.resize((cw, ch), Image.LANCZOS)
        sheet.paste(th, (c * cw, r * ch))
        draw.rectangle([c * cw + 4, r * ch + 4, c * cw + 115, r * ch + 22], fill=(10, 14, 24))
        draw.text((c * cw + 8, r * ch + 7), f"t = {ts:4.1f}s", fill=(245, 196, 81))
    qa_out = os.path.join(TRAILER_TMP, "trailer_qa_sheet.jpg")
    sheet.save(qa_out, "JPEG", quality=82)
    print(f"Saved Trailer Visual QA sheet: {qa_out} ({os.path.getsize(qa_out):,} bytes)")


if __name__ == "__main__":
    main()
