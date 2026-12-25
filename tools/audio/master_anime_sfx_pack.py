#!/usr/bin/env python3
"""Master the Iconic Anime SFX Pack (44.1 kHz Stereo Ogg q6, -1.5 dBTP, silence-trimmed)."""
import os
import shutil
import subprocess
import wave
import json
import numpy as np

RAW_DIR = "/tmp/anime_sfx_wav"
REPO_SE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "audio", "gemini_cc0", "SE")
ENGINE_SE = os.environ.get("PRISMFALL_GAME_SE", "")
PREVIEW_DIR = os.environ.get("PRISMFALL_AUDIO_PREVIEWS", os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "tmp_audio_scratch", "previews", "anime_sfx"))

# (raw_key, output_base_name, max_dur_s, trim_start_s, category, target_lufs, source_label)
# Loudness tiers per Claude v13 Audio Review:
#   -15.0 LUFS: heavy impacts / explosions / beams
#   -19.0 LUFS: mid actions / aura bursts / blades / time warps / flurries
#   -23.0 LUFS: subtle cues / clicks / quick eye flashes / stingers
# All clips strictly <= -2.0 dBTP post-Vorbis!
PACK = [
    ("ff_boom_1",             "PF_SFX_FireForce_Boom",        3.2, 0.0,  "Impact",    -15.0, "Fire Force — Yasumasa Koyama Sub-Bass Boom"),
    ("ff_boom_2",             "PF_SFX_FireForce_Shockwave",   3.2, 0.0,  "Impact",    -15.0, "Fire Force — Heavy Shockwave Drop"),
    ("ff_punch",              "PF_SFX_FireForce_Punch",       2.4, 0.0,  "Impact",    -15.0, "Fire Force — Heavy Melee Sub-Punch"),
    ("jojo_timestop_novoice", "PF_SFX_TimeStop",              2.7, 0.0,  "Time",      -19.0, "JoJo — Time Stop Bass Warp (No Voice)"),
    ("jojo_time_resumes",     "PF_SFX_TimeResume",            1.7, 0.0,  "Time",      -19.0, "JoJo — Time Resume Snap"),
    ("jojo_the_hand",         "PF_SFX_SpaceScrape",           1.2, 0.0,  "Spatial",   -19.0, "JoJo — Spatial Scrape (The Hand)"),
    ("jojo_king_crimson_2",   "PF_SFX_TimeSkip",              0.9, 0.0,  "Time",      -19.0, "JoJo — Time Skip Fracture"),
    ("jojo_killer_queen",     "PF_SFX_DetonateClick",         0.3, 0.0,  "Trigger",   -23.0, "JoJo — Detonate Trigger Click"),
    ("jojo_stand_summon",     "PF_SFX_StandSummon",           1.9, 0.0,  "Summon",    -19.0, "JoJo — Spirit / Ace Summon Whoosh"),
    ("jjk_black_flash",       "PF_SFX_BlackFlash",            2.6, 0.0,  "Impact",    -15.0, "JJK — Black Flash Distortion Crack"),
    ("jjk_hollow_purple_nv",  "PF_SFX_VoidErase",             3.2, 0.0,  "Beam",      -15.0, "JJK — Void Erasure Pulse (No Voice)"),
    ("bleach_sonido",         "PF_SFX_FlashStep_Sonido",      1.5, 0.0,  "Speed",     -19.0, "Bleach — Sonido Flash-Step"),
    ("bleach_cero",           "PF_SFX_CeroBeam",              3.8, 0.0,  "Beam",      -15.0, "Bleach — Cero Charge & Blast"),
    ("dbz_teleport_2",        "PF_SFX_InstantTransmission",   0.9, 0.0,  "Speed",     -23.0, "DBZ — Instant Transmission Blink"),
    ("dbz_aura_burst",        "PF_SFX_AuraBurst",             2.0, 0.0,  "Aura",      -19.0, "DBZ — Explosive Aura Ignition"),
    ("dbz_ui_1note",          "PF_SFX_UltraStinger",          0.7, 0.0,  "Stinger",   -23.0, "DBS — Ultra Instinct Dramatic Stinger"),
    ("op_conquerors_haki",    "PF_SFX_WillpowerWave",         3.0, 0.0,  "Aura",      -19.0, "One Piece — Conqueror's Pressure Wave"),
    ("op_obs_haki",           "PF_SFX_PrecogFlash",           1.8, 0.0,  "Eye",       -23.0, "One Piece — Observation Precog Flash"),
    ("op_arm_haki",           "PF_SFX_ArmorHarden",           1.8, 0.0,  "Buff",      -19.0, "One Piece — Armament Harden Clang"),
    ("aot_titan_lightning",   "PF_SFX_TitanLightning",        3.2, 0.0,  "Transform", -15.0, "AoT — Transformation Sky-Lightning"),
    ("naruto_sharingan",      "PF_SFX_EyeLockFlash",          1.9, 0.0,  "Eye",       -23.0, "Naruto — Sharingan Eye-Lock Zing"),
    ("katana_parry",          "PF_SFX_SwordParry",            1.0, 0.0,  "Blade",     -19.0, "Anime / Katana — Razor Steel Parry"),
    ("katana_schwing",        "PF_SFX_SwordUnsheathe",        1.6, 0.0,  "Blade",     -19.0, "Anime — Blade Unsheathe Ring"),
    ("jojo_muda",             "PF_SFX_MudaMuda",              3.0, 0.0,  "Flurry",    -19.0, "JoJo — Muda Muda Rapid Punch Flurry (Approved Comedy Exception)"),
    ("jojo_ora",              "PF_SFX_OraOra",                3.0, 0.0,  "Flurry",    -19.0, "JoJo — Ora Ora Rapid Punch Flurry (Approved Comedy Exception)"),
]

TP_CEILING_DB = -2.2  # Ensures strictly <= -2.0 dBTP post-Vorbis!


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


def measure_lufs_tp(path):
    import re
    r = subprocess.run(
        ["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    i = re.findall(r"I:\s+(-?[\d.]+)\s+LUFS", r.stderr)
    tp = re.findall(r"Peak:\s+(-?[\d.]+)\s+dBFS", r.stderr)
    return (float(i[-1]) if i else -70.0), (float(tp[-1]) if tp else -70.0)


def process_clip(raw_key, out_name, max_dur, trim_start, target_lufs):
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

    # First normalize peak to -3.0 dBFS to establish safe baseline, then measure EBU R128
    pk = float(np.max(np.abs(x))) + 1e-9
    x = x * (10 ** (-3.0 / 20.0) / pk)

    tmp_wav = f"/tmp/anime_sfx_master/{out_name}.wav"
    save_wav(tmp_wav, sr, x)

    # Measure current EBU R128 loudness (for very short clips < 0.45s, fall back to active RMS - 0.7 dB)
    cur_lufs, _ = measure_lufs_tp(tmp_wav)
    if cur_lufs <= -65.0:
        rms_db = float(20.0 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9))
        cur_lufs = rms_db - 0.7

    gain_db = max(-18.0, min(14.0, target_lufs - cur_lufs))
    x = x * (10 ** (gain_db / 20.0))
    # Soft-clip / lookahead safety if gain pushed above -2.3 dBFS
    ceil_lin = 10 ** (-2.3 / 20.0)
    if float(np.max(np.abs(x))) > ceil_lin:
        x = np.tanh(x / ceil_lin) * ceil_lin
    save_wav(tmp_wav, sr, x)

    # Encode 44.1 kHz Stereo Ogg Vorbis q6 with 25Hz highpass & true-peak limiter <= -2.2 dB
    repo_ogg = os.path.join(REPO_SE, f"{out_name}.ogg")
    eng_ogg = os.path.join(ENGINE_SE, f"{out_name}.ogg")
    prev_mp3 = os.path.join(PREVIEW_DIR, f"{out_name}.mp3")

    def encode_with_gain(extra_db):
        af = f"highpass=f=25,volume={extra_db:.2f}dB,alimiter=limit={TP_CEILING_DB:.1f}dB:attack=1.5:release=30:level=disabled"
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-i", tmp_wav,
            "-af", af,
            "-ar", "44100", "-ac", "2", "-c:a", "libvorbis", "-q:a", "6",
            repo_ogg
        ], check=True)
        return measure_lufs_tp(repo_ogg)

    lufs_fin, tp_fin = encode_with_gain(0.0)
    # One refinement pass for exact target LUFS & strict TP <= -2.0 dBTP!
    if lufs_fin > -65.0:
        adj = target_lufs - lufs_fin
        if tp_fin + adj > -2.1:
            adj = min(adj, -2.15 - tp_fin)
        if abs(adj) > 0.35:
            lufs_fin, tp_fin = encode_with_gain(adj)
    if tp_fin > -2.0:
        lufs_fin, tp_fin = encode_with_gain(-2.2 - tp_fin)

    if os.path.exists(eng_ogg):
        os.unlink(eng_ogg)
    shutil.copyfile(repo_ogg, eng_ogg)

    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", repo_ogg,
        "-c:a", "libmp3lame", "-b:a", "192k", prev_mp3
    ], check=True)

    dur = len(x) / float(sr)
    return {
        "name": out_name,
        "dur": round(dur, 2),
        "ogg_kb": round(os.path.getsize(repo_ogg) / 1024, 1),
        "target_lufs": target_lufs,
        "lufs": round(lufs_fin, 2),
        "tp_dBTP": round(tp_fin, 2),
    }


def main():
    os.makedirs("/tmp/anime_sfx_master", exist_ok=True)
    os.makedirs(REPO_SE, exist_ok=True)
    os.makedirs(ENGINE_SE, exist_ok=True)
    os.makedirs(PREVIEW_DIR, exist_ok=True)
    manifest = []
    for raw_key, out_name, max_dur, trim_start, cat, tgt_lufs, label in PACK:
        info = process_clip(raw_key, out_name, max_dur, trim_start, tgt_lufs)
        info["category"] = cat
        info["label"] = label
        manifest.append(info)
        print(
            f"MASTERED {out_name:30s} dur={info['dur']:4.2f}s  "
            f"I={info['lufs']:6.1f} (tgt {tgt_lufs:5.1f})  TP={info['tp_dBTP']:5.1f} dBTP  "
            f"{info['ogg_kb']:5.1f}KB  [{cat}]"
        )
        assert info["tp_dBTP"] <= -2.0, f"TP too hot on {out_name}: {info['tp_dBTP']}"
    with open(os.path.join(PREVIEW_DIR, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    print(f"\nTOTAL MASTERED: {len(manifest)} iconic anime SFX -> {REPO_SE} & {ENGINE_SE}")


if __name__ == "__main__":
    main()

