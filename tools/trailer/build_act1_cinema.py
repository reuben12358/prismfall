#!/usr/bin/env python3
"""Render Pokémon Prismfall — Act I Theatrical Anime Story Teaser ("Before the Ice Breaks").

Rebuilt from scratch using:
  1. 16 cohesive 16:9 theatrical 2D anime story keyframes (anchored to canonical Rev 2.1 cast art)
  2. ONE unified orchestral-electronic score (`Battle - Kestrel Unbound.ogg` 0.0..71.8s)
     whose natural whisper -> swell -> breath dip -> massive drop drives every single beat
     without jarring multi-track switches, plus surgical SFX and a 2.7s digital-zero vacuum
  3. Headless Google Chrome (Playwright) rendering `act1_cinema.html` frame-stepped at
     exact 1920x1080 30fps with subpixel camera motion, live Canvas VFX (rain, blizzard,
     petals, lightning), and crisp anti-aliased SVG vector typography & motifs.
"""
import base64
import json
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
KEYFRAMES_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/ed326160-9b10-4304-89a3-33a9ef9995f3/scratch/act1_keyframes"
HTML_PATH = os.path.join(ROOT, "tools", "trailer", "act1_cinema.html")
OUT_TMP = "/tmp/pf_act1_cinema"
OUT_MP4 = os.path.join(ROOT, "media", "prismfall_act1_trailer.mp4")

W, H = 1920, 1080
FPS = 30
DURATION = 82.0
N_FRAMES = int(DURATION * FPS)
SR = 44100


def decode_audio_stereo(path, sr=SR):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(sr), "pipe:1"]
    raw = subprocess.check_output(cmd)
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def build_audio_mix(out_wav):
    """Master ONE cohesive 82.0s musical arc (Battle - Kestrel Unbound 0..71.8s + surgical SFX + 2.7s silence + quiet piano tail)."""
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

    # --- ONE UNIFIED SCORE (0.0s .. 71.8s): Battle - Kestrel Unbound.ogg ---
    # Natural energy arc:
    #   0-10s  whisper atmospheric open (0.024-0.032) -> Dovetail, Ferrow Pier
    #   10-20s rising emotional wonder  (0.040-0.083) -> Tessa, Orin Breakwater, Frostwick Blizzard
    #   20-36s steady ominous pulse     (0.115-0.125) -> Tide Stone, Gossamer Wood, Harlan, Manifest
    #   36-46s breath dip & grand swell (0.066->0.159)-> Lumen Blackout, Seal Split, Whisper Line
    #   46-71.8s relentless climax      (0.229-0.258) -> Zap Vault, Flashes, Reid 6-0, Airship, Orin Payoff!
    add_clip(
        os.path.join(AUDIO_BANK, "Audio/BGM/Battle - Kestrel Unbound.ogg"),
        0.0, gain=0.92, fade_in=0.6, fade_out=0.14, src_start=0.0, max_dur=71.85
    )

    # Subtle diegetic atmospheres & surgical SFX
    add_clip(os.path.join(BGS_CC0, "Saltmere Harbor.ogg"), 0.0, gain=0.18, fade_in=0.6, fade_out=1.8, max_dur=10.0)
    add_clip(os.path.join(SE_CC0, "Ferry Foghorn.ogg"), 0.6, gain=0.44, fade_in=0.15, fade_out=0.9, max_dur=3.8)
    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/Cries/LAPRAS.ogg"), 4.2, gain=0.22, fade_in=0.02, fade_out=0.25)
    add_clip(os.path.join(BGS_CC0, "Wind - Isenmar.ogg"), 17.0, gain=0.22, fade_in=0.2, fade_out=0.5, max_dur=3.3)
    add_clip(os.path.join(SE_CC0, "Ring Glass Harmonic.ogg"), 20.6, gain=0.34, fade_in=0.05, fade_out=0.6, max_dur=3.0)
    add_clip(os.path.join(SE_CC0, "Heartbeat Sub-Pulse.ogg"), 29.8, gain=0.46, fade_in=0.02, fade_out=0.3)

    # Lumen Blackout breaker snaps + Seal Split + Rain ambience
    add_clip(os.path.join(BGS_CC0, "Rain.ogg"), 36.0, gain=0.22, fade_in=0.3, fade_out=0.4, max_dur=3.5)
    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/PC close.ogg"), 37.58, gain=0.74, fade_in=0.004, fade_out=0.04)
    add_clip(os.path.join(SE_CC0, "PF_SFX_VoidErase.ogg"), 37.62, gain=0.58, fade_in=0.01, fade_out=0.25, max_dur=1.4)
    add_clip(os.path.join(SE_CC0, "Mirror Crack.ogg"), 39.80, gain=0.66, fade_in=0.01, fade_out=0.15, max_dur=1.4)
    add_clip(os.path.join(AUDIO_BANK, "Audio/SE/PC close.ogg"), 41.05, gain=0.76, fade_in=0.004, fade_out=0.05)

    # 46.0s MASSIVE DROP SFX (Zap Vault thunderclap!)
    add_clip(os.path.join(SE_CC0, "Glass Shatter Burst.ogg"), 46.00, gain=0.72, fade_in=0.004, fade_out=0.18)
    add_clip(os.path.join(SE_CC0, "PF_SFX_TitanLightning.ogg"), 46.05, gain=0.60, fade_in=0.01, fade_out=0.25, max_dur=2.0)
    add_clip(os.path.join(SE_CC0, "VS Cutin Lightning.ogg"), 50.20, gain=0.52, fade_in=0.005, fade_out=0.12)

    # 6 staggered Poké Ball recall chimes for Reid's 6-0 shattering (53.80 .. 55.10s) + Rain under collapse
    for k in range(6):
        add_clip(os.path.join(AUDIO_BANK, "Audio/SE/Battle recall.ogg"), 53.80 + k * 0.26, gain=0.52 + k * 0.03, fade_in=0.004, fade_out=0.04, max_dur=0.26)
    add_clip(os.path.join(BGS_CC0, "Rain.ogg"), 55.5, gain=0.26, fade_in=0.2, fade_out=0.4, max_dur=3.4)

    # Tessa unmasking & Orin payoff SFX
    add_clip(os.path.join(SE_CC0, "PF_SFX_EyeLockFlash.ogg"), 65.50, gain=0.68, fade_in=0.004, fade_out=0.12)
    add_clip(os.path.join(SE_CC0, "Glass Shatter Burst.ogg"), 67.60, gain=0.62, fade_in=0.004, fade_out=0.18)
    add_clip(os.path.join(SE_CC0, "PF_Bell_Break.ogg"), 71.35, gain=0.78, fade_in=0.004, fade_out=0.20, max_dur=0.50)

    # --- 2.7s PURE DIGITAL-ZERO SILENCE VACUUM (71.85 .. 74.50s) ---
    z0, z1 = int(71.85 * SR), int(74.50 * SR)
    ramp = int(0.06 * SR)
    mix[z0 - ramp : z0] *= np.linspace(1.0, 0.0, ramp, dtype=np.float32)[:, None]
    mix[z0:z1] = 0.0

    # Quiet poignant piano motif under micro-title + Zygarde stinger
    add_clip(os.path.join(AUDIO_BANK, "Audio/BGM/Ending - Homecoming.ogg"), 74.55, gain=0.84, fade_in=0.55, fade_out=2.1, src_start=0.0, max_dur=7.2)
    add_clip(os.path.join(SE_CC0, "Heartbeat Sub-Pulse.ogg"), 78.20, gain=0.68, fade_in=0.004, fade_out=0.2)
    add_clip(os.path.join(SE_CC0, "Ring Glass Harmonic.ogg"), 78.32, gain=0.48, fade_in=0.01, fade_out=0.4, max_dur=1.4)

    # Clean RMS-targeted soft-knee mastering (~ -14.5 LUFS, <= -1.8 dBFS, 0 clipping)
    active = np.abs(mix) > 1e-4
    rms_active = float(np.sqrt(np.mean(mix[active] ** 2))) + 1e-6
    mix = mix * (0.175 / rms_active)
    ceil_lin = 10 ** (-1.8 / 20.0)
    mix = ceil_lin * np.tanh(mix / ceil_lin)
    mix[z0:z1] = 0.0

    pcm16 = np.clip(mix * 32767.0, -32767, 32767).astype(np.int16)
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm16.tobytes())
    print(f"Mastered cohesive stereo soundtrack: {out_wav} ({DURATION:.1f}s)")


def load_asset_data_uris():
    """Map all 16 anime keyframes + logo into fast file:// URLs for Chrome."""
    mapping = {
        "shot01":  os.path.join(KEYFRAMES_DIR, "shot01_dovetail_ferry.png"),
        "shot02":  os.path.join(KEYFRAMES_DIR, "shot02_reid_mina_pier.png"),
        "shot03":  os.path.join(KEYFRAMES_DIR, "shot03_tessa_wingull.png"),
        "shot04":  os.path.join(KEYFRAMES_DIR, "shot04_orin_breakwater.png"),
        "shot05":  os.path.join(KEYFRAMES_DIR, "shot05_mila_frostwick.png"),
        "shot06":  os.path.join(KEYFRAMES_DIR, "shot06_tide_stone_cave.png"),
        "shot07":  os.path.join(KEYFRAMES_DIR, "shot07_gossamer_ambush.png"),
        "shot08":  os.path.join(KEYFRAMES_DIR, "shot08_harlan_zygarde.png"),
        "shot09a": os.path.join(KEYFRAMES_DIR, "shot09a_lumen_lit.png"),
        "shot09b": os.path.join(KEYFRAMES_DIR, "shot09b_lumen_blackout.png"),
        "shot10":  os.path.join(KEYFRAMES_DIR, "shot10_zap_vault_heist.png"),
        "shot11":  os.path.join(KEYFRAMES_DIR, "shot11_reid_collapse.png"),
        "shot12":  os.path.join(KEYFRAMES_DIR, "shot12_roman_morning.png"),
        "shot13":  os.path.join(KEYFRAMES_DIR, "shot13_orin_airship.png"),
        "shot14a": os.path.join(KEYFRAMES_DIR, "shot14a_tessa_realization.png"),
        "shot14b": os.path.join(KEYFRAMES_DIR, "shot14b_orin_payoff.png"),
        "logo":    os.path.join(ART, "Titles", "prismfall_logo.png"),
    }
    missing = [k for k, p in mapping.items() if not os.path.exists(p)]
    if missing:
        raise FileNotFoundError(f"Missing required keyframes: {missing}")
    return {k: f"file://{p}" for k, p in mapping.items()}


def _render_worker(args):
    worker_id, start_fi, end_fi, asset_urls, frames_dir = args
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
        # Preload every single image into Chrome's decoded image cache so zero blank frames ever happen!
        page.evaluate(
            """async (urls) => {
                window.initAssets(urls);
                await Promise.all(Object.values(urls).map(u => new Promise((res, rej) => {
                    const im = new Image();
                    im.onload = () => res();
                    im.onerror = (e) => rej(new Error("Failed loading " + u));
                    im.src = u;
                })));
            }""",
            asset_urls,
        )
        cdp = page.context.new_cdp_session(page)
        for fi in range(start_fi, end_fi):
            out_f = os.path.join(frames_dir, f"f_{fi:05d}.jpg")
            if os.path.exists(out_f) and os.path.getsize(out_f) > 1024:
                continue
            t = fi / FPS
            page.evaluate("t => window.renderAt(t)", t)
            # Capture high-quality JPEG via CDP (super fast, visually lossless at q=95 for H.264 feed!)
            res = cdp.send("Page.captureScreenshot", {"format": "jpeg", "quality": 95})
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

    asset_urls = load_asset_data_uris()

    wav_path = os.path.join(OUT_TMP, "act1_cinema_audio.wav")
    build_audio_mix(wav_path)

    # Audit mastered audio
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
    sil_max = int(np.max(np.abs(pcm[int(71.9 * SR) : int(74.45 * SR)])))
    clips = int(np.sum(np.abs(pcm) >= 32766))
    print(f"Silence vacuum max (71.9-74.45s): {sil_max} | Clipped samples: {clips}")

    # Render all 2,460 Full-HD frames across 4 headless Chrome workers!
    n_workers = 4
    span = (N_FRAMES + n_workers - 1) // n_workers
    jobs = [
        (wi, wi * span, min(N_FRAMES, (wi + 1) * span), asset_urls, frames_dir)
        for wi in range(n_workers)
    ]
    print(f"Rendering {N_FRAMES} frames ({W}x{H} @ {FPS}fps, {DURATION:.1f}s) in {n_workers} headless Chrome workers...")
    with mp.Pool(n_workers) as pool:
        pool.map(_render_worker, jobs)

    # Encode Full-HD H.264 MP4 + AAC 192kbps
    cmd = [
        "ffmpeg", "-y", "-v", "warning",
        "-framerate", str(FPS),
        "-i", os.path.join(frames_dir, "f_%05d.jpg"),
        "-i", wav_path,
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        OUT_MP4,
    ]
    subprocess.check_call(cmd)
    sz_mb = os.path.getsize(OUT_MP4) / (1024 * 1024)
    print(f"Encoded Full-HD Theatrical Act I Trailer: {OUT_MP4} ({sz_mb:.2f} MiB)")

    # Assemble 2 compact 15-beat QA sheets (30 beats across entire 82.0s!)
    qa_times = [
        4.6, 8.2, 11.8, 15.2, 18.4,
        22.2, 26.2, 30.2, 34.0, 36.8,
        38.4, 40.6, 41.6, 44.0, 47.4,
        50.5, 51.7, 52.9, 54.6, 57.0,
        59.8, 62.8, 65.1, 66.6, 69.5,
        71.55, 76.2, 78.8, 80.2, 81.5,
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
        qp = os.path.join(OUT_TMP, f"cinema_qa_sheet_{si + 1}.jpg")
        sh.save(qp, "JPEG", quality=82)
        print(f"Saved cinema QA sheet {si + 1}: {qp} ({os.path.getsize(qp):,} bytes)")


if __name__ == "__main__":
    main()
