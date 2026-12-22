#!/usr/bin/env python3
"""Build Pokémon Prismfall — Act I Hybrid Story Trailer ("Before the Ice Breaks").

Zero AI-anime slideshows. Zero SVG clipart. Zero monotonous battle-music walls.
Architecture:
  1. Rejuvenation v13.5 ("Karma Files") tactile warm-stone (#A4A5A0) Ecological Directorate
     terminal -> uniform phosphor whiteout -> true 3D projected #FFFFFF vector node void ->
     3-plane edge-bleeding #939089 matte dossiers with REAL crisp Desolation pixel portraits.
  2. 100% REAL LIVE-CAPTURED mkxp-z 30fps footage (512x384 integer 3x nearest-neighbor = 1536x1080):
     8 verified Reboot Rev 2.1 overworld story clips + 4 live animated EBDX battles (Dorian,
     Tamsin VS, Rook, and the Plate Vault 952 2v2 Partner Tag Battle vs. Ilana & Vex).
  3. Multi-movement dynamic Prismfall OST soundtrack (quiet eerie terminal -> lyrical rising
     Act I journey -> Lumen breaker snaps -> heartbeat rupture -> 12s EBDX combat climax ->
     instant cut to rain & recall chimes -> ominous morning betrayal -> 2.3s digital silence ->
     quiet solo piano title).
"""
import base64
import glob
import multiprocessing as mp
import os
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, "art", "out", "Graphics")
SE_CC0 = os.path.join(ROOT, "audio", "gemini_cc0", "SE")
BGS_CC0 = os.path.join(ROOT, "audio", "gemini_cc0", "BGS")
AUDIO_BANK = "/tmp/pf_audio_bank"
CLIPS_DIR = "/tmp/pf_live_clips"
HTML_PATH = os.path.join(ROOT, "tools", "trailer", "act1_v135_hybrid.html")
OUT_TMP = "/tmp/pf_act1_hybrid"
OUT_MP4 = os.path.join(ROOT, "media", "prismfall_act1_trailer.mp4")

W, H = 1920, 1080
FPS = 30
DURATION = 66.0
N_FRAMES = int(DURATION * FPS)  # 1,980 exact 30fps frames
SR = 44100


# =============================================================================
# EXACT LIVE MKXP-Z CLIP TIMELINE MAP (Start_s, End_s, Clip_Dir, Start_Frame, End_Frame, Telemetry_Label)
# Every battle slice verified by Live EBDX Battle Footage Editor; overworld slices verified by v3 QA!
# =============================================================================
LIVE_SEGMENTS = [
    # Act 2B: Living World of Velmora -> Lumen Blackout (20.6 .. 34.0s)
    (20.60, 23.00, "clip01_ferrow_pier",      0,  58, "FILE 01 // FERROW PIER"),
    (23.00, 25.60, "clip02_orin_breakwater",  0,  64, "FILE 02 // SALTMERE"),
    (25.60, 28.00, "clip03_frostwick_hail",   0,  54, "FILE 03 // FROSTWICK"),
    (28.00, 30.50, "clip04_gossamer_shrine",  0,  38, "FILE 04 // GOSSAMER"),
    (30.50, 34.00, "clip06_lumen_blackout",  16,  68, "FILE 05 // LUMEN"),

    # Act 4: Explosive 12.0s Live EBDX Combat & Plate Vault 952 Climax (36.8 .. 48.8s) — 100% TEXTBOX-FREE!
    (36.80, 39.40, "clip08_ebdx_dorian",    872, 990, "GYM 01 // GRAND STAGE"),
    (39.40, 40.70, "clip09_ebdx_tamsin",     68, 128, "GYM 02 // SILKWOOD"),
    (40.70, 41.75, "clip07_ebdx_rook",       96, 148, "GYM 04 // NEON GRID"),
    (41.75, 43.10, "clip07_ebdx_rook",      564, 608, "GYM 04 // NEON GRID"),
    (43.10, 44.80, "clip10_vault_ow",         0,  38, "VAULT 952 // ZAP SPUR"),
    (44.80, 46.70, "clip10_ebdx_vault_tag", 288, 356, "VAULT 952 // TAG BREACH"),
    (46.70, 48.80, "clip10_ebdx_vault_tag", 416, 496, "VAULT 952 // TAG BREACH"),

    # Act 5A: Quiet Rainy Defeat -> Morning Betrayal (48.8 .. 54.2s)
    (48.80, 51.40, "clip11a_reid_square",     8,  54, "CONCOURSE // 02:14"),
    (51.40, 54.20, "clip11b_morning_orin",    0,  36, "CONCOURSE // 07:40"),
]


def resolve_live_frame(t, clip_cache):
    """Map trailer timestamp t -> (file://png_path, telemetry_label, timecode) or (None, '', '')."""
    for s0, s1, cname, f0, f1, lbl in LIVE_SEGMENTS:
        if s0 <= t < s1:
            files = clip_cache[cname]
            f0_c = min(f0, len(files) - 1)
            f1_c = min(f1, len(files) - 1)
            u = (t - s0) / max(1e-6, (s1 - s0))
            idx = int(round(f0_c + u * (f1_c - f0_c)))
            idx = max(0, min(len(files) - 1, idx))
            tc = f"TC {int(t // 60):02d}:{int(t % 60):02d}:{int((t % 1) * FPS):02d}"
            return f"file://{files[idx]}", lbl, tc
    return None, "", ""


def decode_audio_stereo(path, sr=SR):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(sr), "pipe:1"]
    raw = subprocess.check_output(cmd)
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def build_audio_mix(out_wav):
    """Dynamic multi-movement score matching every emotional shift (ZERO flat battle wall!)."""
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

    def add_synth_click(start_s, freq=1280.0, dur=0.022, gain=0.16):
        n = int(dur * SR)
        tt = np.arange(n, dtype=np.float32) / SR
        env = np.exp(-tt * 140.0)
        sig = (np.sin(2.0 * np.pi * freq * tt) * 0.65 + np.sin(2.0 * np.pi * freq * 2.1 * tt) * 0.35) * env * gain
        d0 = int(start_s * SR)
        d1 = min(total_samples, d0 + n)
        if d1 > d0 and d0 >= 0:
            mix[d0:d1, 0] += sig[: d1 - d0]
            mix[d0:d1, 1] += sig[: d1 - d0]

    # --- MOVEMENT 1: TACTILE TERMINAL COLD OPEN (0.0 .. 14.8s) ---
    # 1.0s CRT deflection snap + gentle high harmonic hum
    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/PC open.ogg"), 1.00, gain=0.28, fade_in=0.005, fade_out=0.12, max_dur=0.45)
    add_clip(os.path.join(AUDIO_BANK, "Audio/BGM/Mood - Mystery.ogg"), 1.80, gain=0.34, fade_in=1.2, fade_out=0.6, src_start=2.0, max_dur=10.5)
    # Crisp subtle typewriter keyclicks (4.30..5.50s and 6.72..7.50s)
    for k in range(18):
        add_synth_click(4.32 + k * 0.068, freq=1420 + (k % 3) * 90, dur=0.018, gain=0.09)
    for k in range(11):
        add_synth_click(6.74 + k * 0.072, freq=1360 + (k % 2) * 110, dur=0.018, gain=0.09)
    # 11.15s Focus reticle lock + 12.15s heavy Bakelite ACCESS depress -> 1.3s dead tension!
    add_synth_click(11.15, freq=1840, dur=0.032, gain=0.20)
    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/GUI sel decision.ogg"), 12.15, gain=0.38, fade_in=0.003, fade_out=0.05)
    # 13.5..14.8s Phosphor overexposure harmonic bloom
    add_clip(os.path.join(SE_CC0, "Ring Glass Harmonic.ogg"), 13.45, gain=0.42, fade_in=0.35, fade_out=0.30, max_dur=1.65)

    # --- MOVEMENT 2: 3D NODE VOID + LIVING VELMORA JOURNEY (14.8 .. 32.15s) ---
    # Lyrical, emotional, rising score — NOT battle music!
    add_clip(os.path.join(AUDIO_BANK, "Audio/BGM/Mood - Kestrel Dawn.ogg"), 14.75, gain=0.80, fade_in=0.35, fade_out=0.12, src_start=3.5, max_dur=17.45)
    add_clip(os.path.join(BGS_CC0, "Saltmere Harbor.ogg"), 20.60, gain=0.16, fade_in=0.3, fade_out=0.4, max_dur=5.0)
    add_clip(os.path.join(BGS_CC0, "Wind - Isenmar.ogg"), 25.60, gain=0.22, fade_in=0.15, fade_out=0.3, max_dur=2.4)

    # --- LUMEN BLACKOUT BREAKER SNAPS (32.15 .. 34.0s) ---
    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/PC close.ogg"), 32.15, gain=0.78, fade_in=0.003, fade_out=0.04)
    add_clip(os.path.join(SE_CC0, "PF_SFX_VoidErase.ogg"), 32.20, gain=0.52, fade_in=0.01, fade_out=0.20, max_dur=1.2)
    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/PC close.ogg"), 32.72, gain=0.82, fade_in=0.003, fade_out=0.05)
    add_clip(os.path.join(BGS_CC0, "Rain.ogg"), 32.75, gain=0.30, fade_in=0.15, fade_out=0.25, max_dur=1.4)

    # --- MOVEMENT 3: BINARY POLARITY RUPTURE & HEARTBEAT DROP (34.0 .. 36.8s) ---
    add_clip(os.path.join(SE_CC0, "Heartbeat Sub-Pulse.ogg"), 34.00, gain=0.66, fade_in=0.004, fade_out=0.15)
    add_clip(os.path.join(SE_CC0, "Heartbeat Sub-Pulse.ogg"), 34.85, gain=0.72, fade_in=0.004, fade_out=0.15)
    add_clip(os.path.join(SE_CC0, "VS Cutin Lightning.ogg"), 34.85, gain=0.36, fade_in=0.005, fade_out=0.15, max_dur=0.65)
    add_clip(os.path.join(SE_CC0, "Heartbeat Sub-Pulse.ogg"), 35.75, gain=0.82, fade_in=0.004, fade_out=0.18)

    # --- MOVEMENT 4: 12.0s KINETIC EBDX COMBAT & VAULT 952 CLIMAX (36.8 .. 48.8s ONLY!) ---
    add_clip(os.path.join(AUDIO_BANK, "Audio/BGM/Battle - Kestrel Unbound.ogg"), 36.80, gain=0.84, fade_in=0.04, fade_out=0.08, src_start=46.0, max_dur=12.05)
    add_clip(os.path.join(SE_CC0, "Glass Shatter Burst.ogg"), 36.80, gain=0.62, fade_in=0.003, fade_out=0.18)
    add_clip(os.path.join(SE_CC0, "VS Cutin Lightning.ogg"), 39.40, gain=0.46, fade_in=0.005, fade_out=0.12)
    add_clip(os.path.join(SE_CC0, "PF_SFX_TitanLightning.ogg"), 44.80, gain=0.58, fade_in=0.005, fade_out=0.22, max_dur=1.6)

    # --- MOVEMENT 5: INSTANT CUT TO QUIET RAIN + RECALL CHIMES -> MORNING BETRAYAL (48.8 .. 57.2s) ---
    # 100% faithful to Ch4 canon: "no music, only faint rain and recall chimes"!
    add_clip(os.path.join(BGS_CC0, "Rain.ogg"), 48.80, gain=0.40, fade_in=0.08, fade_out=0.45, max_dur=2.75)
    for k in range(3):
        add_clip(os.path.join(AUDIO_BANK, "Audio/SE/Battle recall.ogg"), 49.05 + k * 0.58, gain=0.56 + k * 0.05, fade_in=0.003, fade_out=0.05, max_dur=0.35)
    # 51.4..57.15s: Stark quiet ominous drone for Orin's morning arrival & Tessa cross-match!
    add_clip(os.path.join(AUDIO_BANK, "Audio/BGM/Dungeon - Ruins.ogg"), 51.35, gain=0.46, fade_in=0.55, fade_out=0.10, src_start=4.0, max_dur=5.82)
    add_clip(os.path.join(SE_CC0, "PF_SFX_EyeLockFlash.ogg"), 54.85, gain=0.66, fade_in=0.004, fade_out=0.14)
    add_clip(os.path.join(SE_CC0, "PF_Bell_Break.ogg"), 57.02, gain=0.72, fade_in=0.003, fade_out=0.15, max_dur=0.25)

    # --- 2.3s PURE DIGITAL-ZERO SILENCE VACUUM (57.22 .. 59.48s) ---
    z0, z1 = int(57.22 * SR), int(59.48 * SR)
    ramp = int(0.05 * SR)
    mix[z0 - ramp : z0] *= np.linspace(1.0, 0.0, ramp, dtype=np.float32)[:, None]
    mix[z0:z1] = 0.0

    # --- MOVEMENT 6: WHISPERED SOLO PIANO TITLE & CTA (59.5 .. 66.0s) ---
    add_clip(os.path.join(AUDIO_BANK, "Audio/BGM/Ending - Homecoming.ogg"), 59.52, gain=0.80, fade_in=0.55, fade_out=2.1, src_start=0.0, max_dur=6.3)

    # Clean RMS-targeted soft-knee mastering (~ -14.5 LUFS, <= -1.8 dBFS, 0 clipping, true dynamics!)
    active = np.abs(mix) > 1e-4
    rms_active = float(np.sqrt(np.mean(mix[active] ** 2))) + 1e-6
    mix = mix * (0.155 / rms_active)
    ceil_lin = 10 ** (-1.8 / 20.0)
    mix = ceil_lin * np.tanh(mix / ceil_lin)
    mix[z0:z1] = 0.0

    pcm16 = np.clip(mix * 32767.0, -32767, 32767).astype(np.int16)
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm16.tobytes())
    print(f"Mastered dynamic multi-movement soundtrack: {out_wav} ({DURATION:.1f}s)")


def load_static_assets():
    mapping = {
        "p_reid":          os.path.join(ART, "Portraits", "REID_neutral.png"),
        "p_tessa":         os.path.join(ART, "Portraits", "TESSA_neutral.png"),
        "p_tessa_shocked": os.path.join(ART, "Portraits", "TESSA_shocked.png"),
        "p_mila":          os.path.join(ART, "Portraits", "MILA_neutral.png"),
        "p_orin":          os.path.join(ART, "Portraits", "ORIN_neutral.png"),
        "p_orin_smug":     os.path.join(ART, "Portraits", "ORIN_smug.png"),
        "logo":            os.path.join(ART, "Titles", "prismfall_logo.png"),
    }
    missing = [k for k, p in mapping.items() if not os.path.exists(p)]
    if missing:
        raise FileNotFoundError(f"Missing official game assets: {missing}")
    return {k: f"file://{p}" for k, p in mapping.items()}


def load_clip_cache():
    cache = {}
    for _, _, cname, _, _, _ in LIVE_SEGMENTS:
        if cname in cache:
            continue
        fs = sorted(glob.glob(os.path.join(CLIPS_DIR, cname, "*.png")))
        if not fs:
            raise FileNotFoundError(f"Missing live mkxp-z frames in {os.path.join(CLIPS_DIR, cname)}")
        cache[cname] = fs
    return cache


def _render_worker(args):
    worker_id, start_fi, end_fi, static_urls, clip_cache, frames_dir = args
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            args=[
                "--no-sandbox", "--disable-gpu-sandbox", "--disable-dev-shm-usage",
                "--allow-file-access-from-files", "--enable-webgl",
                "--use-gl=angle", "--use-angle=swiftshader",
            ],
        )
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        page.goto(f"file://{HTML_PATH}", wait_until="load")
        page.evaluate("async (urls) => await window.initAssets(urls)", static_urls)
        cdp = page.context.new_cdp_session(page)
        for fi in range(start_fi, end_fi):
            out_f = os.path.join(frames_dir, f"f_{fi:05d}.jpg")
            if os.path.exists(out_f) and os.path.getsize(out_f) > 1024:
                continue
            t = fi / FPS
            live_url, lbl, tc = resolve_live_frame(t, clip_cache)
            page.evaluate("async ([t, u, l, tc]) => await window.renderFrame(t, u, l, tc)", [t, live_url, lbl, tc])
            res = cdp.send("Page.captureScreenshot", {"format": "jpeg", "quality": 96})
            with open(out_f, "wb") as f:
                f.write(base64.b64decode(res["data"]))
            if (fi - start_fi) % 150 == 0:
                print(f"  [worker {worker_id}] frame {fi}/{end_fi} ({t:.1f}s)", flush=True)
        browser.close()
    return worker_id


def main():
    os.makedirs(OUT_TMP, exist_ok=True)
    frames_dir = os.path.join(OUT_TMP, "frames")
    os.makedirs(frames_dir, exist_ok=True)
    os.makedirs(os.path.dirname(OUT_MP4), exist_ok=True)

    static_urls = load_static_assets()
    clip_cache = load_clip_cache()
    print(f"Verified {len(clip_cache)} live mkxp-z clip directories & {len(static_urls)} official game assets.")

    wav_path = os.path.join(OUT_TMP, "act1_hybrid_audio.wav")
    build_audio_mix(wav_path)

    # Audit mastered audio + per-movement dynamics!
    res = subprocess.run(
        ["ffmpeg", "-i", wav_path, "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    print("Audio mastering telemetry:")
    for ln in res.stderr.splitlines():
        s = ln.strip()
        if s.startswith(("I:", "LRA:", "Peak:", "Threshold:")):
            print(" ", s)
    with wave.open(wav_path, "rb") as wf:
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).reshape(-1, 2)
    sil_max = int(np.max(np.abs(pcm[int(57.3 * SR) : int(59.4 * SR)])))
    clips = int(np.sum(np.abs(pcm) >= 32766))
    print(f"Silence vacuum max (57.3-59.4s): {sil_max} | Clipped samples: {clips}")
    # Print per-movement RMS to PROVE genuine dynamics (no monotonous wall!)
    for lbl, a, b in [
        ("Terminal (2-12s)", 2, 12), ("Hold Lock (12.3-13.4s)", 12.3, 13.4),
        ("Journey (16-31s)", 16, 31), ("EBDX Climax (37-48.5s)", 37, 48.5),
        ("Rainy Defeat (49-51.3s)", 49, 51.3), ("Betrayal (52-57s)", 52, 57),
        ("Silence (57.3-59.4s)", 57.3, 59.4), ("Piano Title (60-65s)", 60, 65),
    ]:
        seg = pcm[int(a * SR) : int(b * SR)].astype(np.float32) / 32768.0
        rms = float(np.sqrt(np.mean(seg ** 2)))
        print(f"  RMS {lbl:26s}: {rms:.4f}")

    # Render all 1,980 Full-HD 30fps frames across 4 headless Chrome workers!
    n_workers = 4
    span = (N_FRAMES + n_workers - 1) // n_workers
    jobs = [
        (wi, wi * span, min(N_FRAMES, (wi + 1) * span), static_urls, clip_cache, frames_dir)
        for wi in range(n_workers)
    ]
    print(f"Rendering {N_FRAMES} frames ({W}x{H} @ {FPS}fps, {DURATION:.1f}s) in {n_workers} Chrome workers...")
    with mp.Pool(n_workers) as pool:
        pool.map(_render_worker, jobs)

    # Encode Full-HD H.264 MP4 (crf 18 for crisp nearest-neighbor pixel art!) + AAC 192k
    cmd = [
        "ffmpeg", "-y", "-v", "warning",
        "-framerate", str(FPS),
        "-i", os.path.join(frames_dir, "f_%05d.jpg"),
        "-i", wav_path,
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        OUT_MP4,
    ]
    subprocess.check_call(cmd)
    sz_mb = os.path.getsize(OUT_MP4) / (1024 * 1024)
    print(f"Encoded Full-HD Hybrid Act I Trailer: {OUT_MP4} ({sz_mb:.2f} MiB)")

    # Assemble 2 compact 15-beat QA sheets (30 beats across entire 66.0s!)
    qa_times = [
        1.15, 3.0, 5.6, 9.8, 11.6,
        14.1, 16.0, 17.6, 19.2, 21.8,
        24.2, 26.8, 29.2, 31.4, 33.2,
        34.4, 35.3, 37.6, 39.9, 41.8,
        43.8, 45.6, 47.6, 50.0, 52.8,
        55.0, 56.2, 58.2, 61.2, 64.4,
    ]
    for si, times in enumerate([qa_times[:15], qa_times[15:]]):
        nc, nr = 5, 3
        cw, ch = 320, 180
        sh = Image.new("RGB", (nc * cw, nr * ch), (8, 10, 14))
        d = ImageDraw.Draw(sh)
        for idx, ts in enumerate(times):
            fi = min(N_FRAMES - 1, int(round(ts * FPS)))
            im = Image.open(os.path.join(frames_dir, f"f_{fi:05d}.jpg")).resize((cw, ch), Image.LANCZOS)
            r, c = divmod(idx, nc)
            sh.paste(im, (c * cw, r * ch))
            d.rectangle([c * cw + 4, r * ch + 4, c * cw + 104, r * ch + 22], fill=(6, 8, 12))
            d.text((c * cw + 8, r * ch + 7), f"t = {ts:5.2f}s", fill=(245, 206, 98))
        qp = os.path.join(OUT_TMP, f"hybrid_qa_sheet_{si + 1}.jpg")
        sh.save(qp, "JPEG", quality=85)
        print(f"Saved hybrid QA sheet {si + 1}: {qp} ({os.path.getsize(qp):,} bytes)")


if __name__ == "__main__":
    main()
