#!/usr/bin/env python3
"""
Pokémon Prismfall — Modular Trailer Segment 3: FOUR ACT I WARDENS
(B2W2 Marlon-Style Reveals — Hidden Pokémon, ZERO Onscreen Text, 100% Real Engine Footage!)

Each Warden gets a crisp 3-beat authentic B2W2 reveal (~4.6–4.8s each, ~18.8s total):
  1. Live 640x360 Gym Interior Walk-Up (Avery striding up to face the Warden)
  2. Native B2W2 VS Split-Screen Cut-In (full unclipped 512x384 + seamless themed warp wings)
  3. Live 100% HUD-Free Full-Arena 16-Frame Entrance Pose (zero party balls, zero textboxes,
     zero Pokémon spoiled — Dorian hat tip, Tamsin tall moth-cloak unfurl, Marisol Poké Ball
     lift, Rook aerial parkour drop landing dead-center on NEON_GRID!)

Output:
  media/trailer_segments/seg03_four_wardens.mp4 (1920x1080 @ 30fps, 44.1kHz stereo AAC-LC)
  /tmp/pf_seg03_qa/seg03_final_qa.jpg           (compact visual QA contact sheet)
"""

import glob
import math
import os
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H, FPS = 1920, 1080, 30
SR = 44100

REPO = "/home/antigravity/reuben12358/prismfall"
GYM_DIR = "/tmp/pf_seg03_gyms"
WAR_DIR = "/tmp/pf_seg03_wardens"
AUDIO_GAME = "/home/antigravity/pf_engine_run/game/Audio"
AUDIO_BANK = f"{REPO}/audio"
CC0_SE = f"{REPO}/audio/gemini_cc0/SE"

OUT_MP4 = f"{REPO}/media/trailer_segments/seg03_four_wardens.mp4"
QA_SHEET = "/tmp/pf_seg03_qa/seg03_final_qa.jpg"


# ---------------------------------------------------------------------------
# Visual Helpers
# ---------------------------------------------------------------------------
def make_vignette(strength: float = 0.24) -> np.ndarray:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx = (xx - W * 0.5) / (W * 0.5)
    dy = (yy - H * 0.5) / (H * 0.5)
    r2 = np.clip(dx * dx * 0.72 + dy * dy * 0.92, 0.0, 2.0)
    mask = 1.0 - strength * np.clip((r2 - 0.52) / 0.95, 0.0, 1.0) ** 1.5
    return mask[:, :, None]


VIG_SOFT = make_vignette(0.20)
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


def load_gym_frame(clip: str, f_idx: int) -> np.ndarray:
    fs = clip_files(GYM_DIR, clip)
    p = fs[min(max(0, f_idx), len(fs) - 1)]
    im = Image.open(p).convert("RGB")
    # Crisp 3x pixel-art upscale (640x360 -> 1920x1080 exact integer multiple!)
    im = im.resize((W, H), Image.NEAREST)
    arr = np.asarray(im, dtype=np.float32) * VIG_SOFT
    return np.clip(arr, 0, 255).astype(np.uint8)


def load_vs_widescreen(clip: str, f_idx: int) -> np.ndarray:
    """Fits full unclipped 512x384 B2W2 VS screen at full 1080p height (1440x1080) with
    seamless blurred radial-energy side wings so ZERO text is ever clipped!"""
    fs = clip_files(WAR_DIR, clip)
    p = fs[min(max(0, f_idx), len(fs) - 1)]
    src = Image.open(p).convert("RGB")  # 512x384

    # Seamless mirrored + blurred horizontal energy wings matching the exact band colors
    bg = src.resize((W, H), Image.BILINEAR).filter(ImageFilter.GaussianBlur(24))
    bg_arr = np.asarray(bg, dtype=np.float32) * 0.72

    # Crisp 1440x1080 center panel (exact 4:3 -> 1080p height, zero vertical crop!)
    fg = src.resize((1440, 1080), Image.NEAREST)
    fg_arr = np.asarray(fg, dtype=np.float32)

    out = bg_arr.copy()
    x0 = (W - 1440) // 2  # 240
    # Soft 28px feather on left & right seams so bands flow smoothly into the warp wings
    feather = 28
    alpha = np.ones((H, 1440, 1), dtype=np.float32)
    ramp = np.linspace(0.0, 1.0, feather, dtype=np.float32)[None, :, None]
    alpha[:, :feather, :] = ramp
    alpha[:, -feather:, :] = ramp[:, ::-1, :]

    out[:, x0 : x0 + 1440, :] = out[:, x0 : x0 + 1440, :] * (1.0 - alpha) + fg_arr * alpha
    return np.clip(out, 0, 255).astype(np.uint8)


def load_arena_frame(clip: str, f_idx: int, y0: int, y1: int) -> np.ndarray:
    """Full-bleed 16:9 crop (512x288) of the HUD-free EBDX live arena -> 1920x1080."""
    fs = clip_files(WAR_DIR, clip)
    p = fs[min(max(0, f_idx), len(fs) - 1)]
    im = Image.open(p).convert("RGB").crop((0, y0, 512, y1))
    # High-craft sharp upscale (512x288 -> 1920x1080 is 3.75x: NEAREST 4x then subtle LANCZOS preserves crisp pixels!)
    im = im.resize((2048, 1152), Image.NEAREST).resize((W, H), Image.LANCZOS)
    arr = np.asarray(im, dtype=np.float32) * VIG_ARENA
    return np.clip(arr, 0, 255).astype(np.uint8)


def flash_impact(arr: np.ndarray, local_f: int, peak: float = 0.55, dur: int = 4) -> np.ndarray:
    if local_f >= dur:
        return arr
    ft = ((dur - local_f) / float(dur)) ** 1.6 * peak
    return np.clip(arr.astype(np.float32) * (1.0 - ft) + 255.0 * ft, 0, 255).astype(np.uint8)


def fade_black(arr: np.ndarray, alpha: float) -> np.ndarray:
    alpha = max(0.0, min(1.0, alpha))
    if alpha >= 1.0:
        return arr
    return np.clip(arr.astype(np.float32) * alpha, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------------------
# Timeline Plan (~18.80s @ 30fps, 564f — ZERO Text, 100% Pure In-Engine!)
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

    # WARDEN 1 — DORIAN (Pell Playhouse Grand Stage)
    add(38, "dorian_gym", kind="gym", clip="g01_dorian_walk", f0=6, fade_in=5)
    add(24, "dorian_vs", kind="vs", clip="w01_dorian", f0=94, flash=True)
    add(82, "dorian_arena", kind="arena", clip="w01_dorian", f0=186, y0=24, y1=312)

    # WARDEN 2 — TAMSIN (Loomhouse Silkwood Canopy — tall pre-5f066167 moth-cloak unfurl!)
    add(34, "tamsin_gym", kind="gym", clip="g02_tamsin_walk", f0=6)
    add(23, "tamsin_vs", kind="vs", clip="w02_tamsin", f0=94, flash=True)
    add(81, "tamsin_arena", kind="arena", clip="w02_tamsin", f0=186, y0=24, y1=312)

    # WARDEN 3 — MARISOL (Tidelock Gym Warden's Pool)
    add(34, "marisol_gym", kind="gym", clip="g03_marisol_walk", f0=8)
    add(23, "marisol_vs", kind="vs", clip="w03_marisol", f0=94, flash=True)
    add(81, "marisol_arena", kind="arena", clip="w03_marisol", f0=186, y0=24, y1=312)

    # WARDEN 4 — ROOK (Circuit Gym Neon Grid — explosive mid-air parkour drop!)
    add(36, "rook_gym", kind="gym", clip="g04_rook_walk", f0=8)
    add(24, "rook_vs", kind="vs", clip="w04_rook", f0=94, flash=True)
    add(84, "rook_arena", kind="arena", clip="w04_rook", f0=208, y0=36, y1=324, fade_out=8)

    return T, cur


# ---------------------------------------------------------------------------
# Audio Mastering (44.1kHz Stereo, Active Music Ducking, Broadcast-Safe Peak)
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


def load_audio(path: str, start_s: float = 0.0, dur_s: float = None) -> np.ndarray:
    cmd = ["ffmpeg", "-v", "error"]
    if start_s > 0:
        cmd += ["-ss", f"{start_s:.4f}"]
    cmd += ["-i", path]
    if dur_s is not None:
        cmd += ["-t", f"{dur_s:.4f}"]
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
    s0 = max(0, int(round((t_s - 0.03) * SR)))
    s1 = min(len(duck_env), int(round((t_s + dur_s + 0.12) * SR)))
    if s1 <= s0:
        return
    target = 10.0 ** (dip_db / 20.0)
    n = s1 - s0
    atk = min(n // 3, int(0.04 * SR))
    rel = min(n // 3, int(0.12 * SR))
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
                fo_s: float = 0.05, duck_db: float = -4.5):
        clip = load_audio(resolve_se(rel_se), 0.0, dur_s)
        mix_at(sfx, clip, t_s, gain_db=gain_db, fi_s=0.004, fo_s=fo_s)
        if duck_db < 0:
            apply_duck(duck, t_s, min(0.55, len(clip) / float(SR)), dip_db=duck_db)

    # Energetic Pokémon Battle Theme driving the 4-Warden showcase
    bgm = load_audio(resolve_bgm("Battle trainer.ogg"), 0.0, total_s)
    mix_at(music, bgm, 0.0, gain_db=-1.0, fi_s=0.14, fo_s=0.45)

    # 1. DORIAN — Playhouse crowd murmur -> VS slash -> top-hat flourish glint!
    add_sfx("Crowd cheer.ogg", t_of("dorian_gym", 2), gain_db=-5.0, dur_s=1.1, fo_s=0.35, duck_db=-2.5)
    add_sfx("VS Cutin Lightning.ogg", t_of("dorian_vs", 0), gain_db=+2.2, duck_db=-5.5)
    add_sfx("Ace Eye-Flash Zing.ogg", t_of("dorian_arena", 38), gain_db=+1.8, duck_db=-4.5)

    # 2. TAMSIN — VS slash -> silken cloak unfurl whoosh!
    add_sfx("VS Cutin Lightning.ogg", t_of("tamsin_vs", 0), gain_db=+2.2, duck_db=-5.5)
    add_sfx("Anim/gust.ogg", t_of("tamsin_arena", 30), gain_db=+0.8, dur_s=0.85, fo_s=0.25, duck_db=-4.0)

    # 3. MARISOL — VS slash -> crisp Poké Ball grip/flourish + subtle tide shimmer!
    add_sfx("VS Cutin Lightning.ogg", t_of("marisol_vs", 0), gain_db=+2.2, duck_db=-5.5)
    add_sfx("Anim/Bubble2.ogg", t_of("marisol_arena", 18), gain_db=-1.5, dur_s=0.75, fo_s=0.25, duck_db=-3.0)
    add_sfx("Battle throw.ogg", t_of("marisol_arena", 38), gain_db=+1.5, dur_s=0.45, fo_s=0.12, duck_db=-4.0)

    # 4. ROOK — VS slash -> electric drop surge + parkour touchdown BOOM (f236 -> local off=28)!
    add_sfx("VS Cutin Lightning.ogg", t_of("rook_vs", 0), gain_db=+2.4, duck_db=-5.5)
    add_sfx("PF_SFX_TitanLightning.ogg", t_of("rook_arena", 6), gain_db=+1.8, dur_s=0.85, fo_s=0.22, duck_db=-5.0)
    add_sfx("Impact Hitstop Boom.ogg", t_of("rook_arena", 28), gain_db=+3.0, dur_s=0.65, fo_s=0.20, duck_db=-6.0)

    master = music * duck[:, None] + sfx

    # Loudness-master cleanly to -13.5 LUFS
    tmp_raw = "/tmp/pf_seg03_pre.wav"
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
    print(f"SEG03 AUDIO MASTERED: pre_LUFS={i_lufs:.2f} -> gain={delta_db:+.2f} dB")


def render_frame(seg: dict, lf: int) -> np.ndarray:
    kind = seg["kind"]
    d = seg["d"]
    if kind == "gym":
        arr = load_gym_frame(seg["clip"], seg["f0"] + lf)
    elif kind == "vs":
        arr = load_vs_widescreen(seg["clip"], seg["f0"] + lf)
    elif kind == "arena":
        arr = load_arena_frame(seg["clip"], seg["f0"] + lf, seg["y0"], seg["y1"])
    else:
        raise ValueError(kind)

    if seg.get("flash"):
        arr = flash_impact(arr, lf, peak=0.45, dur=3)
    if seg.get("fade_in", 0) > 0 and lf < seg["fade_in"]:
        arr = fade_black(arr, ease_in_out((lf + 1) / float(seg["fade_in"])))
    if seg.get("fade_out", 0) > 0 and lf >= d - seg["fade_out"]:
        arr = fade_black(arr, ease_in_out((d - 1 - lf) / float(seg["fade_out"])))
    return arr


def main():
    os.makedirs(os.path.dirname(OUT_MP4), exist_ok=True)
    os.makedirs(os.path.dirname(QA_SHEET), exist_ok=True)

    plan, total_frames = build_plan()
    print(f"=== BUILDING SEGMENT 3 (FOUR ACT I WARDENS): {total_frames}f ({total_frames/FPS:.2f}s @ {FPS}fps) ===")
    for s in plan:
        print(f"  {s['s']/FPS:5.2f}s - {s['e']/FPS:5.2f}s ({s['d']:2d}f) : {s['name']} [{s['kind']}]")

    wav_path = "/tmp/pf_seg03_audio.wav"
    tmp_vid = "/tmp/pf_seg03_video.mp4"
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

    # Capture 4 QA checkpoints per Warden (16 panels total = 4x4 grid!):
    # [Gym walk, VS splash, Arena pose peak, Arena heroic hold]
    qa_targets = {}
    for seg in plan:
        if seg["kind"] == "gym":
            qa_targets[seg["s"] + seg["d"] // 2] = seg["name"]
        elif seg["kind"] == "vs":
            qa_targets[seg["s"] + 10] = seg["name"]
        elif seg["kind"] == "arena":
            qa_targets[seg["s"] + 42] = seg["name"] + "_pose"
            qa_targets[seg["s"] + seg["d"] - 12] = seg["name"] + "_hold"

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
        raise RuntimeError("Seg03 video encode failed")

    # Stage 2: Clean float-precision broadcast-safe MP4 mux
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

    # Save 4x4 QA contact sheet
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
    sheet.save(QA_SHEET, "JPEG", quality=86)
    print(f"WROTE {OUT_MP4} ({os.path.getsize(OUT_MP4)} bytes)")
    print(f"WROTE {QA_SHEET} ({os.path.getsize(QA_SHEET)} bytes)")


if __name__ == "__main__":
    main()
