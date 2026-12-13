#!/usr/bin/env python3
"""Master the Iconic Anime SFX Pack (44.1 kHz Stereo Ogg q6, -1.5 dBTP, silence-trimmed)."""
import os
import shutil
import subprocess
import wave
import json
import numpy as np

RAW_DIR = "/tmp/anime_sfx_wav"
REPO_SE = "/home/antigravity/pf_wt/audio/gemini_cc0/SE"
ENGINE_SE = "/home/antigravity/pf_engine_run/game/Audio/SE"
PREVIEW_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/anime_sfx"

# (raw_key, output_base_name, max_dur_s, trim_start_s, category, source_label)
PACK = [
    ("ff_boom_1",             "PF_SFX_FireForce_Boom",        3.2, 0.0,  "Impact",    "Fire Force — Yasumasa Koyama Sub-Bass Boom"),
    ("ff_boom_2",             "PF_SFX_FireForce_Shockwave",   3.2, 0.0,  "Impact",    "Fire Force — Heavy Shockwave Drop"),
    ("ff_punch",              "PF_SFX_FireForce_Punch",       2.4, 0.0,  "Impact",    "Fire Force — Heavy Melee Sub-Punch"),
    ("jojo_timestop_novoice", "PF_SFX_TimeStop",              2.7, 0.0,  "Time",      "JoJo — Time Stop Bass Warp (No Voice)"),
    ("jojo_time_resumes",     "PF_SFX_TimeResume",            1.7, 0.0,  "Time",      "JoJo — Time Resume Snap"),
    ("jojo_the_hand",         "PF_SFX_SpaceScrape",           1.2, 0.0,  "Spatial",   "JoJo — Spatial Scrape (The Hand)"),
    ("jojo_king_crimson_2",   "PF_SFX_TimeSkip",              0.9, 0.0,  "Time",      "JoJo — Time Skip Fracture"),
    ("jojo_killer_queen",     "PF_SFX_DetonateClick",         0.3, 0.0,  "Trigger",   "JoJo — Detonate Trigger Click"),
    ("jojo_stand_summon",     "PF_SFX_StandSummon",           1.9, 0.0,  "Summon",    "JoJo — Spirit / Ace Summon Whoosh"),
    ("jjk_black_flash",       "PF_SFX_BlackFlash",            2.6, 0.0,  "Impact",    "JJK — Black Flash Distortion Crack"),
    ("jjk_hollow_purple_nv",  "PF_SFX_VoidErase",             3.2, 0.0,  "Beam",      "JJK — Void Erasure Pulse (No Voice)"),
    ("bleach_sonido",         "PF_SFX_FlashStep_Sonido",      1.5, 0.0,  "Speed",     "Bleach — Sonido Flash-Step"),
    ("bleach_cero",           "PF_SFX_CeroBeam",              3.8, 0.0,  "Beam",      "Bleach — Cero Charge & Blast"),
    ("dbz_teleport_2",        "PF_SFX_InstantTransmission",   0.9, 0.0,  "Speed",     "DBZ — Instant Transmission Blink"),
    ("dbz_aura_burst",        "PF_SFX_AuraBurst",             2.0, 0.0,  "Aura",      "DBZ — Explosive Aura Ignition"),
    ("dbz_ui_1note",          "PF_SFX_UltraStinger",          0.7, 0.0,  "Stinger",   "DBS — Ultra Instinct Dramatic Stinger"),
    ("op_conquerors_haki",    "PF_SFX_WillpowerWave",         3.0, 0.0,  "Aura",      "One Piece — Conqueror's Pressure Wave"),
    ("op_obs_haki",           "PF_SFX_PrecogFlash",           1.8, 0.0,  "Eye",       "One Piece — Observation Precog Flash"),
    ("op_arm_haki",           "PF_SFX_ArmorHarden",           1.8, 0.0,  "Buff",      "One Piece — Armament Harden Clang"),
    ("aot_titan_lightning",   "PF_SFX_TitanLightning",        3.2, 0.0,  "Transform", "AoT — Transformation Sky-Lightning"),
    ("naruto_sharingan",      "PF_SFX_EyeLockFlash",          1.9, 0.0,  "Eye",       "Naruto — Sharingan Eye-Lock Zing"),
    ("katana_parry",          "PF_SFX_SwordParry",            1.0, 0.0,  "Blade",     "Anime / Katana — Razor Steel Parry"),
    ("katana_schwing",        "PF_SFX_SwordUnsheathe",        1.6, 0.0,  "Blade",     "Anime — Blade Unsheathe Ring"),
    ("jojo_muda",             "PF_SFX_MudaMuda",              3.0, 0.0,  "Flurry",    "JoJo — Muda Muda Rapid Punch Flurry (Approved Comedy Exception)"),
    ("jojo_ora",              "PF_SFX_OraOra",                3.0, 0.0,  "Flurry",    "JoJo — Ora Ora Rapid Punch Flurry (Approved Comedy Exception)"),
]


def load_wav(path):
    with wave.open(path, "rb") as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        n = w.getnframes()
        raw = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    return sr, raw.reshape(-1, ch)


def save_wav(path, sr, data):
    pcm = np.clip(data * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(data.shape[1])
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def process_clip(raw_key, out_name, max_dur, trim_start):
    src = os.path.join(RAW_DIR, f"{raw_key}.wav")
    sr, x = load_wav(src)
    if trim_start > 0:
        x = x[int(trim_start * sr):]

    # Trim leading/trailing silence below -46 dB
    env = np.max(np.abs(x), axis=1)
    thresh = 10 ** (-46.0 / 20.0)
    nz = np.where(env > thresh)[0]
    if len(nz) > 0:
        s0 = max(0, int(nz[0]) - int(0.010 * sr))
        s1 = min(len(x), int(nz[-1]) + int(0.060 * sr))
        x = x[s0:s1]

    # Cap max duration with smooth cosine fade-out
    max_smp = int(max_dur * sr)
    if len(x) > max_smp:
        x = x[:max_smp].copy()
        fade = min(int(0.18 * sr), len(x) // 4)
        t = np.linspace(0, np.pi / 2, fade, dtype=np.float32)
        x[-fade:] *= np.cos(t)[:, None]
    else:
        fade = min(int(0.04 * sr), len(x) // 8)
        if fade > 8:
            t = np.linspace(0, np.pi / 2, fade, dtype=np.float32)
            x[-fade:] *= np.cos(t)[:, None]

    # 3ms anti-click fade-in
    fin = min(int(0.003 * sr), len(x) // 10)
    if fin > 4:
        x[:fin] *= np.linspace(0, 1, fin, dtype=np.float32)[:, None]

    # DC remove
    x = x - np.mean(x, axis=0, keepdims=True)

    # Normalize peak to -1.5 dBFS (clean, punchy SE ceiling)
    pk = float(np.max(np.abs(x))) + 1e-9
    target_pk = 10 ** (-1.5 / 20.0)
    x = x * (target_pk / pk)

    tmp_wav = f"/tmp/anime_sfx_master/{out_name}.wav"
    save_wav(tmp_wav, sr, x)

    # Encode 44.1 kHz Stereo Ogg Vorbis q6 with 25Hz highpass
    repo_ogg = os.path.join(REPO_SE, f"{out_name}.ogg")
    eng_ogg = os.path.join(ENGINE_SE, f"{out_name}.ogg")
    prev_mp3 = os.path.join(PREVIEW_DIR, f"{out_name}.mp3")

    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", tmp_wav,
        "-af", "highpass=f=25,alimiter=limit=-1.5dB:attack=2:release=30",
        "-ar", "44100", "-ac", "2", "-c:a", "libvorbis", "-q:a", "6",
        repo_ogg
    ], check=True)
    shutil.copy2(repo_ogg, eng_ogg)

    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", repo_ogg,
        "-c:a", "libmp3lame", "-b:a", "192k", prev_mp3
    ], check=True)

    dur = len(x) / float(sr)
    return {"name": out_name, "dur": round(dur, 2), "ogg_kb": round(os.path.getsize(repo_ogg) / 1024, 1)}


def main():
    os.makedirs("/tmp/anime_sfx_master", exist_ok=True)
    os.makedirs(REPO_SE, exist_ok=True)
    os.makedirs(ENGINE_SE, exist_ok=True)
    os.makedirs(PREVIEW_DIR, exist_ok=True)
    manifest = []
    for raw_key, out_name, max_dur, trim_start, cat, label in PACK:
        info = process_clip(raw_key, out_name, max_dur, trim_start)
        info["category"] = cat
        info["label"] = label
        manifest.append(info)
        print(f"MASTERED {out_name:30s} dur={info['dur']:4.2f}s  {info['ogg_kb']:5.1f}KB  [{cat}] {label}")
    with open(os.path.join(PREVIEW_DIR, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    print(f"\nTOTAL MASTERED: {len(manifest)} iconic anime SFX -> {REPO_SE} & {ENGINE_SE}")


if __name__ == "__main__":
    main()
