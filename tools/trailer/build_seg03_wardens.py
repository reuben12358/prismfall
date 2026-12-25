#!/usr/bin/env python3
"""
Pokémon Prismfall — Modular Trailer Segment 3 (v2): FOUR ACT I WARDENS
(Accelerating ~12.5s Beat-Locked B2W2 Marlon-Style Reveals — Hidden Pokémon, ZERO Text!)

Upgrades from v1 -> v2:
  1. Beat-locked accelerating escalation (~12.53s @ 172.3 BPM):
     Dorian 3.47s (establish) -> Tamsin 3.13s (tighten) -> Marisol 2.80s (accelerate) -> Rook 3.13s (climax)
  2. ZERO dead air: skips slow black-silhouette pullbacks and frozen statue tail holds,
     adds subtle kinetic camera push-in (1.00x -> 1.045x) + 3f touchdown micro-shake on Rook!
  3. Crisp FULL-BLEED 1920x1080 VS Cut-Ins: extends clean edge horizontal rails & band colors
     razor-sharp across 1920px (ZERO Gaussian-blur pillarboxes!).
  4. Punched-in framing on Tamsin's sunlit dais (eliminates dark left web void) & tighter
     upper-body focus on Marisol's Poké Ball lift.
  5. Varied per-Warden musical SFX accents + hard cyan-white impact flash slam-cut out on Rook!

Output:
  media/trailer_segments/seg03_four_wardens.mp4 (1920x1080 @ 30fps, 44.1kHz stereo AAC-LC)
  /tmp/pf_seg03_qa/seg03_v2_qa.jpg              (4x4 visual QA contact sheet)
"""

import glob
import math
import os
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw

W, H, FPS = 1920, 1080, 30
SR = 44100

REPO = "/home/antigravity/reuben12358/prismfall"
GYM_DIR = "/tmp/pf_seg03_gyms"
WAR_DIR = "/tmp/pf_seg03_wardens"
AUDIO_GAME = "/home/antigravity/pf_engine_run/game/Audio"
AUDIO_BANK = f"{REPO}/audio"
CC0_SE = f"{REPO}/audio/gemini_cc0/SE"

OUT_MP4 = f"{REPO}/media/trailer_segments/seg03_four_wardens.mp4"
QA_SHEET = "/tmp/pf_seg03_qa/seg03_v2_qa.jpg"


# ---------------------------------------------------------------------------
# Visual Helpers
# ---------------------------------------------------------------------------
def make_vignette(strength: float = 0.22) -> np.ndarray:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx = (xx - W * 0.5) / (W * 0.5)
    dy = (yy - H * 0.5) / (H * 0.5)
    r2 = np.clip(dx * dx * 0.72 + dy * dy * 0.92, 0.0, 2.0)
    mask = 1.0 - strength * np.clip((r2 - 0.52) / 0.95, 0.0, 1.0) ** 1.5
    return mask[:, :, None]


VIG_SOFT = make_vignette(0.18)
VIG_ARENA = make_vignette(0.24)

_CLIP_LIST_CACHE = {}


def clip_files(root: str, name: str) -> list:
    k = (root, name)
    if k not in _CLIP_LIST_CACHE:
        _CLIP_LIST_CACHE[k] = sorted(glob.glob(f"{root}/{name}/f_*.png"))
    return _CLIP_LIST_CACHE[k]


def ease_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1.0 - (1.0 - t) ** 3


def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def load_gym_frame(clip: str, f_idx: int, crop_box=None, zoom_t: float = 0.0) -> np.ndarray:
    fs = clip_files(GYM_DIR, clip)
    p = fs[min(max(0, f_idx), len(fs) - 1)]
    im = Image.open(p).convert("RGB")
    if crop_box is not None:
        im = im.crop(crop_box)
    # 4x NEAREST base BEFORE fractional push-in zoom -> zero 1-frame sharpness pop & razor-sharp pixel art!
    base = im.resize((im.width * 4, im.height * 4), Image.NEAREST)
    z = 1.0 + 0.04 * ease_out(zoom_t)
    cw, ch = base.width / z, base.height / z
    cx0 = (base.width - cw) * 0.5
    cy0 = (base.height - ch) * 0.45
    out_im = base.crop((cx0, cy0, cx0 + cw, cy0 + ch)).resize((W, H), Image.LANCZOS)
    arr = np.asarray(out_im, dtype=np.float32) * VIG_SOFT
    return np.clip(arr, 0, 255).astype(np.uint8)


def load_vs_fullbleed(clip: str, f_idx: int, local_f: int) -> np.ndarray:
    """Extends the crisp 512x384 B2W2 VS screen edge-to-edge across 1920x1080:
    - Top (y=0..112) & bottom (y=968..1080) starburst strips stretch smoothly 1440->1920 (ZERO corner seams!)
    - Middle (y=112..968) extends crisp black rails & band colors from the true outer 2px border with a 16px feather."""
    fs = clip_files(WAR_DIR, clip)
    p = fs[min(max(0, f_idx), len(fs) - 1)]
    src = Image.open(p).convert("RGB")  # 512x384
    fg_im = src.resize((1440, 1080), Image.NEAREST)
    fg = np.asarray(fg_im, dtype=np.float32)

    out = np.empty((H, W, 3), dtype=np.float32)
    pad = (W - 1440) // 2  # 240px left & right

    # 1. Middle band & black-rail zone (y=112..968): true outer 2px extension + smooth 16px feather
    left_edge = fg[:, :2, :].mean(axis=1)     # (1080, 3)
    right_edge = fg[:, -2:, :].mean(axis=1)   # (1080, 3)
    out[:, :pad, :] = left_edge[:, None, :]
    out[:, pad : pad + 1440, :] = fg
    out[:, pad + 1440 :, :] = right_edge[:, None, :]

    f_w = 16
    ramp = np.linspace(0.0, 1.0, f_w, dtype=np.float32)[None, :, None]
    out[112:968, pad : pad + f_w, :] = (
        left_edge[112:968, None, :] * (1.0 - ramp) + fg[112:968, :f_w, :] * ramp
    )
    out[112:968, pad + 1440 - f_w : pad + 1440, :] = (
        fg[112:968, -f_w:, :] * (1.0 - ramp) + right_edge[112:968, None, :] * ramp
    )

    # 2. Top (y=0..112) & bottom (y=968..1080) starburst zones: smooth continuous 1440->1920 stretch!
    top_strip = fg_im.crop((0, 0, 1440, 112)).resize((W, 112), Image.LANCZOS)
    bot_strip = fg_im.crop((0, 968, 1440, 1080)).resize((W, 112), Image.LANCZOS)
    out[:112, :, :] = np.asarray(top_strip, dtype=np.float32)
    out[968:, :, :] = np.asarray(bot_strip, dtype=np.float32)

    # Subtle outer vignette framing the 1920px horizon cleanly
    xx = np.arange(W, dtype=np.float32)
    edge_vig = 1.0 - 0.14 * np.clip((np.abs(xx - W * 0.5) - 700.0) / 260.0, 0.0, 1.0) ** 1.5
    out *= edge_vig[None, :, None]
    return np.clip(out, 0, 255).astype(np.uint8)


def load_arena_frame(clip: str, f_idx: int, crop_box: tuple, zoom_t: float = 0.0,
                     zoom_end: float = 1.045, shake_y: int = 0) -> np.ndarray:
    """Full-bleed 16:9 crop of the HUD-free EBDX live arena with kinetic push-in & optional impact shake."""
    fs = clip_files(WAR_DIR, clip)
    p = fs[min(max(0, f_idx), len(fs) - 1)]
    x0, y0, x1, y1 = crop_box
    im = Image.open(p).convert("RGB").crop((x0, y0, x1, y1))

    # Crisp 4x nearest-neighbor base BEFORE fractional push-in zoom (keeps pixels razor-sharp!)
    base = im.resize((im.width * 4, im.height * 4), Image.NEAREST)
    z = 1.0 + (zoom_end - 1.0) * ease_out(zoom_t)
    cw = base.width / z
    ch = base.height / z
    cx0 = (base.width - cw) * 0.5
    cy0 = (base.height - ch) * 0.48
    if shake_y != 0:
        cy0 = max(0.0, min(base.height - ch, cy0 + shake_y * 2.0))
    out_im = base.crop((cx0, cy0, cx0 + cw, cy0 + ch)).resize((W, H), Image.LANCZOS)
    arr = np.asarray(out_im, dtype=np.float32) * VIG_ARENA
    return np.clip(arr, 0, 255).astype(np.uint8)


def flash_overlay(arr: np.ndarray, strength: float, tint=(255, 255, 255)) -> np.ndarray:
    s = max(0.0, min(1.0, strength))
    if s <= 0.001:
        return arr
    t_arr = np.array(tint, dtype=np.float32)[None, None, :]
    return np.clip(arr.astype(np.float32) * (1.0 - s) + t_arr * s, 0, 255).astype(np.uint8)


def fade_black(arr: np.ndarray, alpha: float) -> np.ndarray:
    alpha = max(0.0, min(1.0, alpha))
    if alpha >= 1.0:
        return arr
    return np.clip(arr.astype(np.float32) * alpha, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------------------
# Accelerating Beat-Locked Timeline Plan (362f = 12.07s @ 30fps, 172.3 BPM!)
#   Dorian 3.47s -> Tamsin 3.13s -> Marisol 2.80s -> Rook 2.67s (Climax Slam!)
# ---------------------------------------------------------------------------
def build_plan():
    T = []
    cur = 0

    def add(dur_f: int, name: str, **kw):
        nonlocal cur
        seg = {"name": name, "s": cur, "e": cur + dur_f, "d": dur_f, **kw}
        T.append(seg)
        cur += dur_f
        return seg

    # WARDEN 1 — DORIAN (Establish: 104f = 3.47s)
    add(26, "dorian_gym", kind="gym", clip="g01_dorian_walk", f0=18, fade_in=4)
    add(21, "dorian_vs", kind="vs", clip="w01_dorian", f0=96, flash_in=True)
    add(57, "dorian_arena", kind="arena", clip="w01_dorian", f0=203,
        crop_box=(0, 24, 512, 312), zoom_end=1.045, flash_in=True)

    # WARDEN 2 — TAMSIN (Tighten: 94f = 3.13s — punched-in off dark left web void!)
    add(21, "tamsin_gym", kind="gym", clip="g02_tamsin_walk", f0=14,
        crop_box=(144, 16, 624, 286))
    add(18, "tamsin_vs", kind="vs", clip="w02_tamsin", f0=96, flash_in=True)
    add(55, "tamsin_arena", kind="arena", clip="w02_tamsin", f0=206,
        crop_box=(32, 32, 480, 284), zoom_end=1.055, flash_in=True)

    # WARDEN 3 — MARISOL (Accelerate: 84f = 2.80s — upper-center punch-in on Poké Ball lift!)
    add(18, "marisol_gym", kind="gym", clip="g03_marisol_walk", f0=20)
    add(16, "marisol_vs", kind="vs", clip="w03_marisol", f0=96, flash_in=True)
    add(50, "marisol_arena", kind="arena", clip="w03_marisol", f0=208,
        crop_box=(26, 26, 486, 285), zoom_end=1.05, flash_in=True)

    # WARDEN 4 — ROOK (Climax Slam: 80f = 2.67s — explosive aerial drop -> 0.5s power hold -> hard cyan slam-out!)
    add(16, "rook_gym", kind="gym", clip="g04_rook_walk", f0=24)
    add(18, "rook_vs", kind="vs", clip="w04_rook", f0=96, flash_in=True)
    add(46, "rook_arena", kind="arena", clip="w04_rook", f0=210,
        crop_box=(0, 36, 512, 324), zoom_end=1.06, flash_in=True,
        shake_at=26, slam_out_cyan=True)

    return T, cur


# ---------------------------------------------------------------------------
# Audio Mastering (Beat-Locked Main Drop of Battle trainer.ogg + Varied SFX!)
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


def load_audio(path: str, start_s: float = 0.0, dur_s: float = None, pitch_st: float = 0.0) -> np.ndarray:
    cmd = ["ffmpeg", "-v", "error"]
    if start_s > 0:
        cmd += ["-ss", f"{start_s:.4f}"]
    cmd += ["-i", path]
    if dur_s is not None:
        cmd += ["-t", f"{dur_s:.4f}"]
    if abs(pitch_st) > 0.05:
        factor = 2.0 ** (pitch_st / 12.0)
        cmd += ["-af", f"asetrate={int(round(SR * factor))},aresample={SR}"]
    cmd += ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    raw = subprocess.check_output(cmd)
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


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


def apply_duck(duck_env: np.ndarray, t_s: float, dur_s: float, dip_db: float = -4.5):
    s0 = max(0, int(round((t_s - 0.025) * SR)))
    s1 = min(len(duck_env), int(round((t_s + dur_s + 0.10) * SR)))
    if s1 <= s0:
        return
    target = 10.0 ** (dip_db / 20.0)
    n = s1 - s0
    atk = min(n // 3, int(0.035 * SR))
    rel = min(n // 3, int(0.10 * SR))
    curve = np.full(n, target, dtype=np.float32)
    if atk > 0:
        curve[:atk] = np.linspace(1.0, target, atk, dtype=np.float32)
    if rel > 0:
        curve[-rel:] = np.linspace(target, 1.0, rel, dtype=np.float32)
    duck_env[s0:s1] = np.minimum(duck_env[s0:s1], curve)


def soft_knee_limit(x: np.ndarray, knee: float = 0.66, ceil: float = 0.80) -> np.ndarray:
    ax = np.abs(x)
    over = ax > knee
    if not np.any(over):
        return x
    head = ceil - knee
    out = x.copy()
    out[over] = np.sign(x[over]) * (knee + head * np.tanh((ax[over] - knee) / head))
    return out


def write_wav_16bit(path: str, stereo: np.ndarray):
    pcm = (np.clip(stereo, -0.999, 0.999) * 32767.0).astype("<i2")
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def build_audio(plan: list, total_frames: int, out_wav: str):
    total_s = total_frames / FPS
    by = {s["name"]: s for s in plan}
    t_of = lambda name, off_f=0: (by[name]["s"] + off_f) / FPS

    n_samples = int(round(total_s * SR))
    music = np.zeros((n_samples, 2), dtype=np.float32)
    sfx = np.zeros((n_samples, 2), dtype=np.float32)
    duck = np.ones(n_samples, dtype=np.float32)

    def add_sfx(rel_se: str, t_s: float, gain_db: float = 0.0, dur_s: float = None,
                fo_s: float = 0.05, duck_db: float = -4.5, pitch_st: float = 0.0):
        clip = load_audio(resolve_se(rel_se), 0.0, dur_s, pitch_st=pitch_st)
        mix_at(sfx, clip, t_s, gain_db=gain_db, fi_s=0.004, fo_s=fo_s)
        if duck_db < 0:
            apply_duck(duck, t_s, min(0.45, len(clip) / float(SR)), dip_db=duck_db)

    # Drop straight into the high-energy main chorus of Battle trainer.ogg (t=8.36s = bar 7 downbeat!)
    bgm = load_audio(resolve_bgm("Battle trainer.ogg"), 8.36, total_s)
    mix_at(music, bgm, 0.0, gain_db=-1.2, fi_s=0.08, fo_s=0.04)

    # 1. DORIAN — Theater spotlight swell -> crisp VS slash -> top-hat glint!
    add_sfx("Crowd cheer.ogg", t_of("dorian_gym", 0), gain_db=-5.5, dur_s=0.80, fo_s=0.25, duck_db=-2.0)
    add_sfx("VS Cutin Lightning.ogg", t_of("dorian_vs", 0), gain_db=+1.8, dur_s=0.55, fo_s=0.12, duck_db=-5.0, pitch_st=0.0)
    add_sfx("Ring Glass Harmonic.ogg", t_of("dorian_arena", 0), gain_db=-1.5, dur_s=0.75, fo_s=0.25, duck_db=-3.0)
    add_sfx("Ace Eye-Flash Zing.ogg", t_of("dorian_arena", 26), gain_db=+2.0, duck_db=-4.5)

    # 2. TAMSIN — Silken blade snap (+2st pitch!) -> moth-cloak gust!
    add_sfx("PF_SFX_SwordUnsheathe.ogg", t_of("tamsin_vs", 0), gain_db=+2.2, dur_s=0.50, fo_s=0.12, duck_db=-5.0, pitch_st=+2.0)
    add_sfx("Anim/gust.ogg", t_of("tamsin_arena", 16), gain_db=+1.2, dur_s=0.75, fo_s=0.20, duck_db=-4.0)

    # 3. MARISOL — Heavy coastal tide clash (-1.5st pitch!) -> Poké Ball snap!
    add_sfx("VS Cutin Lightning.ogg", t_of("marisol_vs", 0), gain_db=+1.4, dur_s=0.48, fo_s=0.12, duck_db=-4.5, pitch_st=-2.0)
    add_sfx("Anim/Bubble2.ogg", t_of("marisol_arena", 4), gain_db=+0.2, dur_s=0.60, fo_s=0.18, duck_db=-3.5)
    add_sfx("Battle throw.ogg", t_of("marisol_arena", 20), gain_db=+2.0, dur_s=0.38, fo_s=0.10, duck_db=-4.5)

    # 4. ROOK — High-voltage surge -> exact touchdown BOOM (lf=26 = f236!) -> electric slam-cut out!
    add_sfx("PF_SFX_TitanLightning.ogg", t_of("rook_vs", 0), gain_db=+1.8, dur_s=0.62, fo_s=0.15, duck_db=-5.0)
    add_sfx("PF_SFX_EyeLockFlash.ogg", t_of("rook_arena", 2), gain_db=+1.5, dur_s=0.45, fo_s=0.12, duck_db=-4.0)
    add_sfx("Impact Hitstop Boom.ogg", t_of("rook_arena", 26), gain_db=+3.4, dur_s=0.65, fo_s=0.18, duck_db=-6.5)
    add_sfx("PF_SFX_BlackFlash.ogg", t_of("rook_arena", 39), gain_db=+2.6, dur_s=0.28, fo_s=0.04, duck_db=-5.0)

    master = music * duck[:, None] + sfx

    tmp_raw = "/tmp/pf_seg03_v2_pre.wav"
    write_wav_16bit(tmp_raw, soft_knee_limit(master, knee=0.70, ceil=0.85))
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
    write_wav_16bit(out_wav, master)
    print(f"SEG03 V2 AUDIO MASTERED: pre_LUFS={i_lufs:.2f} -> gain={delta_db:+.2f} dB")


def render_frame(seg: dict, lf: int) -> np.ndarray:
    kind = seg["kind"]
    d = seg["d"]
    t = lf / float(max(1, d - 1))

    if kind == "gym":
        arr = load_gym_frame(seg["clip"], seg["f0"] + lf, crop_box=seg.get("crop_box"), zoom_t=t)
    elif kind == "vs":
        arr = load_vs_fullbleed(seg["clip"], seg["f0"] + lf, lf)
    elif kind == "arena":
        shake_y = 0
        if "shake_at" in seg:
            dt = lf - seg["shake_at"]
            if dt == 0: shake_y = 8
            elif dt == 1: shake_y = -6
            elif dt == 2: shake_y = 4
            elif dt == 3: shake_y = -2
        arr = load_arena_frame(
            seg["clip"], seg["f0"] + lf, seg["crop_box"],
            zoom_t=t, zoom_end=seg.get("zoom_end", 1.045), shake_y=shake_y,
        )
        if "shake_at" in seg and lf in (seg["shake_at"], seg["shake_at"] + 1):
            arr = flash_overlay(arr, 0.30 if lf == seg["shake_at"] else 0.14, tint=(180, 245, 255))
    else:
        raise ValueError(kind)

    if seg.get("flash_in") and lf < 3:
        arr = flash_overlay(arr, ((3 - lf) / 3.0) ** 1.5 * 0.48)
    if seg.get("fade_in", 0) > 0 and lf < seg["fade_in"]:
        arr = fade_black(arr, ease_in_out((lf + 1) / float(seg["fade_in"])))
    if seg.get("slam_out_cyan") and lf >= d - 5:
        u = (lf - (d - 5)) / 4.0
        if lf == d - 1:
            arr = np.full((H, W, 3), (225, 250, 255), dtype=np.uint8)
        else:
            arr = flash_overlay(arr, 0.18 + 0.78 * (u ** 1.4), tint=(160, 242, 255))
    return arr


def main():
    os.makedirs(os.path.dirname(OUT_MP4), exist_ok=True)
    os.makedirs(os.path.dirname(QA_SHEET), exist_ok=True)

    plan, total_frames = build_plan()
    print(f"=== BUILDING SEGMENT 3 V2 (ACCELERATING B2W2 CUT): {total_frames}f ({total_frames/FPS:.2f}s @ {FPS}fps) ===")
    for s in plan:
        print(f"  {s['s']/FPS:5.2f}s - {s['e']/FPS:5.2f}s ({s['d']:2d}f) : {s['name']} [{s['kind']}]")

    wav_path = "/tmp/pf_seg03_v2_audio.wav"
    tmp_vid = "/tmp/pf_seg03_v2_video.mp4"
    build_audio(plan, total_frames, wav_path)

    v_cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.0",
        "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        tmp_vid,
    ]
    proc = subprocess.Popen(v_cmd, stdin=subprocess.PIPE)

    qa_targets = {}
    for seg in plan:
        if seg["kind"] == "gym":
            qa_targets[seg["s"] + seg["d"] // 2] = seg["name"]
        elif seg["kind"] == "vs":
            qa_targets[seg["s"] + seg["d"] // 2] = seg["name"]
        elif seg["kind"] == "arena":
            qa_targets[seg["s"] + seg["d"] // 2] = seg["name"] + "_mid"
            qa_targets[seg["s"] + seg["d"] - 6] = seg["name"] + "_end"

    qa_imgs = []
    gf = 0
    for seg in plan:
        for lf in range(seg["d"]):
            frame = render_frame(seg, lf)
            proc.stdin.write(frame.tobytes())
            if gf in qa_targets:
                qa_imgs.append((gf, qa_targets[gf], frame.copy()))
            gf += 1

    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("Seg03 v2 video encode failed")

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

    tw, th = 420, 236
    cols = 4
    rows = math.ceil(len(qa_imgs) / cols)
    sheet = Image.new("RGB", (cols * tw + 20, rows * (th + 22) + 12), (16, 18, 24))
    dr = ImageDraw.Draw(sheet)
    for k, (fnum, nm, arr) in enumerate(qa_imgs):
        r, c = k // cols, k % cols
        im = Image.fromarray(arr, "RGB").resize((tw, th), Image.LANCZOS)
        x0, y0 = 6 + c * (tw + 3), 6 + r * (th + 22)
        sheet.paste(im, (x0, y0 + 18))
        dr.text((x0 + 4, y0 + 2), f"t={fnum/FPS:4.2f}s | {nm}", fill=(244, 244, 250))
    sheet.save(QA_SHEET, "JPEG", quality=88)
    print(f"WROTE {OUT_MP4} ({os.path.getsize(OUT_MP4)} bytes)")
    print(f"WROTE {QA_SHEET} ({os.path.getsize(QA_SHEET)} bytes)")


if __name__ == "__main__":
    main()
