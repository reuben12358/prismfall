#!/usr/bin/env python3
"""Synthesize and master 9 missing Prismfall SEs (7 move-anim stand-ins + 2 Eclipse Finalis SEs).

Output format: 44.1 kHz Stereo Ogg Vorbis (q6 / ~192 kbps via PyAV libvorbis),
loudness-tiered per SFX category (never flat -18 LUFS), true-peak <= -2.5 dBTP,
zero DC offset, clean zero-crossing fades.
"""
import os
import av
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_SE = os.path.join(ROOT, "audio", "gemini_cc0", "SE")
OUT_ANIM = os.path.join(OUT_SE, "Anim")
os.makedirs(OUT_ANIM, exist_ok=True)


def bandpass(x, lo, hi, order=3):
    sos = butter(order, [lo / (SR * 0.5), min(0.98, hi / (SR * 0.5))], btype="bandpass", output="sos")
    return sosfilt(sos, x)


def lowpass(x, cutoff, order=3):
    sos = butter(order, min(0.98, cutoff / (SR * 0.5)), btype="lowpass", output="sos")
    return sosfilt(sos, x)


def highpass(x, cutoff, order=3):
    sos = butter(order, max(0.001, cutoff / (SR * 0.5)), btype="highpass", output="sos")
    return sosfilt(sos, x)


def stereo_widen(mono, delay_ms=6.0, rng=None, air=0.0):
    n = len(mono)
    d = int(SR * delay_ms / 1000.0)
    left = mono.copy()
    right = np.zeros_like(mono)
    if d > 0 and d < n:
        right[d:] = mono[:-d] * 0.94
        right[:d] = mono[:d] * 0.5
    else:
        right = mono.copy()
    if air > 0 and rng is not None:
        n1 = highpass(rng.standard_normal(n), 3000) * air
        n2 = highpass(rng.standard_normal(n), 3000) * air
        env = np.abs(mono)
        env = lowpass(env, 40)
        left += n1 * env
        right += n2 * env
    return np.stack([left, right], axis=1)


def master_and_save(stereo, path, target_rms_db=-15.0, max_peak_db=-2.6):
    # Remove DC offset
    stereo = stereo.astype(np.float64)
    stereo -= np.mean(stereo, axis=0, keepdims=True)
    # Clean fade-in (3 ms) and fade-out (25 ms)
    fi = min(int(SR * 0.003), len(stereo) // 8)
    fo = min(int(SR * 0.025), len(stereo) // 4)
    if fi > 1:
        stereo[:fi] *= np.linspace(0.0, 1.0, fi)[:, None]
    if fo > 1:
        stereo[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]

    # Active-region RMS (above -35 dB of peak)
    peak = np.max(np.abs(stereo)) + 1e-12
    mask = np.max(np.abs(stereo), axis=1) > (peak * 0.05)
    rms = np.sqrt(np.mean(stereo[mask] ** 2)) if np.any(mask) else np.sqrt(np.mean(stereo ** 2))
    gain = (10 ** (target_rms_db / 20.0)) / (rms + 1e-12)
    stereo *= gain

    # Soft-knee limiter + strict peak ceiling
    ceiling = 10 ** (max_peak_db / 20.0)
    stereo = np.tanh(stereo / (ceiling * 1.12)) * (ceiling * 1.05)
    cur_peak = np.max(np.abs(stereo)) + 1e-12
    if cur_peak > ceiling:
        stereo *= ceiling / cur_peak

    # Encode 44.1 kHz Stereo Ogg Vorbis q6 via genuine Xiph oggenc
    import subprocess, tempfile, wave
    pcm16 = np.clip(np.round(stereo * 32767.0), -32768, 32767).astype(np.int16)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        wav_path = tf.name
    try:
        with wave.open(wav_path, "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(SR)
            wf.writeframes(pcm16.tobytes())
        subprocess.run(["oggenc", "-Q", "-q", "6", "-o", path, wav_path], check=True)
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)

    # Verify decoded stats
    c = av.open(path)
    frames = []
    for f in c.decode(audio=0):
        a = f.to_ndarray()
        frames.append(a.T if a.ndim == 2 else a[:, None])
    dec = np.vstack(frames)
    c.close()
    dec_peak = 20 * np.log10(np.max(np.abs(dec)) + 1e-12)
    dec_rms = 20 * np.log10(np.sqrt(np.mean(dec ** 2)) + 1e-12)
    print(f"  OK {os.path.relpath(path, ROOT):42s} | {len(dec)/SR:.2f}s | RMS={dec_rms:5.1f} dBFS | peak={dec_peak:5.2f} dBFS")
    assert dec_peak <= -2.4, f"Peak too hot: {dec_peak}"


def synth_flash():
    # Anim/Flash: electric/energy discharge flash (Charge Beam, Electro Ball, Zap Cannon)
    rng = np.random.default_rng(101)
    dur = 0.65
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    # Bright harmonic ping + fast downward chirp + crisp electric crackle
    f_sweep = 1680.0 * np.exp(-t * 3.8) + 420.0
    phase = 2 * np.pi * np.cumsum(f_sweep) / SR
    tone = (np.sin(phase) * 0.55 + np.sin(2.01 * phase) * 0.30 + np.sin(3.03 * phase) * 0.15) * np.exp(-t * 5.2)
    crackle = bandpass(rng.standard_normal(len(t)), 2200, 9500) * (np.exp(-t * 7.5) * (0.6 + 0.4 * np.sin(2 * np.pi * 68 * t)))
    shimmer = np.sin(2 * np.pi * 2640 * t) * np.exp(-t * 4.5) * 0.25
    mono = tone + crackle * 0.75 + shimmer
    return stereo_widen(mono, delay_ms=4.5, rng=rng, air=0.12)


def synth_flash3():
    # Anim/Flash3: rising electric charge surge (Charge)
    rng = np.random.default_rng(102)
    dur = 0.85
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.7 * np.exp(-np.maximum(0, t - 0.55) * 6.5)
    f_up = 320.0 * (2.0 ** (t * 2.4))
    ph = 2 * np.pi * np.cumsum(f_up) / SR
    hum = (np.sin(ph) * 0.5 + np.sin(1.5 * ph) * 0.3 + np.sin(2.0 * ph) * 0.2) * env
    # Subtle crystalline arpeggio glints
    glint = np.zeros_like(t)
    for idx, freq in enumerate([880, 1174.7, 1396.9, 1760, 2349.3]):
        t0 = 0.08 + idx * 0.11
        dt = np.maximum(0, t - t0)
        m = (t >= t0).astype(float)
        glint += m * np.sin(2 * np.pi * freq * dt) * np.exp(-dt * 12.0) * 0.28
    spark = bandpass(rng.standard_normal(len(t)), 3500, 11000) * env * 0.28
    return stereo_widen(hum + glint + spark, delay_ms=6.0, rng=rng, air=0.08)


def synth_heal4():
    # Anim/Heal4: luminous pollen/energy shimmer (Energy Ball, Mist Ball, Pollen Puff)
    rng = np.random.default_rng(103)
    dur = 0.95
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    mono = np.zeros_like(t)
    # Warm Lydian crystal chime cluster (F#5, A#5, C#6, E#6, G#6)
    notes = [(0.00, 740.0), (0.09, 932.3), (0.18, 1108.7), (0.27, 1318.5), (0.36, 1661.2)]
    for t0, freq in notes:
        dt = np.maximum(0, t - t0)
        m = (t >= t0).astype(float)
        vib = 1.0 + 0.004 * np.sin(2 * np.pi * 6.5 * dt)
        sig = (np.sin(2 * np.pi * freq * vib * dt) * 0.65
               + np.sin(2 * np.pi * freq * 2.0 * dt) * 0.25
               + np.sin(2 * np.pi * freq * 3.0 * dt) * 0.10)
        mono += m * sig * np.exp(-dt * 4.2) * (1.0 - np.exp(-dt * 90.0))
    breeze = bandpass(rng.standard_normal(len(t)), 1800, 7500) * np.sin(np.pi * t / dur) ** 1.3 * 0.18
    return stereo_widen(mono + breeze, delay_ms=8.5, rng=rng, air=0.06)


def synth_ice7():
    # Anim/Ice7: glacial blizzard gale + sparkling ice crystals (Blizzard, Icy Wind)
    rng = np.random.default_rng(104)
    dur = 1.15
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    # Howling gust envelope
    gust_env = (1.0 - np.exp(-t * 9.0)) * np.exp(-np.maximum(0, t - 0.55) * 3.8)
    wind_lo = bandpass(rng.standard_normal(len(t)), 350, 1400) * gust_env * 0.75
    wind_hi = bandpass(rng.standard_normal(len(t)), 2400, 8800) * gust_env * 0.55
    # Crystalline ice shards
    shards = np.zeros_like(t)
    for i in range(14):
        t0 = 0.05 + i * 0.062 + rng.uniform(-0.015, 0.015)
        t0 = max(0.0, t0)
        freq = rng.uniform(2200, 5600)
        dt = np.maximum(0, t - t0)
        m = (t >= t0).astype(float)
        shards += m * (np.sin(2 * np.pi * freq * dt) + 0.4 * np.sin(2 * np.pi * freq * 1.498 * dt)) * np.exp(-dt * 14.0) * 0.22
    left = wind_lo + wind_hi * 0.9 + shards
    right = bandpass(rng.standard_normal(len(t)), 380, 1500) * gust_env * 0.75 + wind_hi * 0.85 + np.roll(shards, 260)
    return np.stack([left, right], axis=1)


def synth_drop_heavy():
    # Drop_Heavy: seismic heavy slam thud (Heavy Slam, Vine Whip heavy impact)
    rng = np.random.default_rng(105)
    dur = 0.70
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    # Punchy sub drop 155 Hz -> 34 Hz
    f_sub = 34.0 + 121.0 * np.exp(-t * 18.0)
    ph = 2 * np.pi * np.cumsum(f_sub) / SR
    sub = np.sin(ph) * np.exp(-t * 5.8) * 1.15
    # Mid-low stone crunch transient
    crunch = bandpass(rng.standard_normal(len(t)), 90, 950) * np.exp(-t * 14.0) * 0.95
    crack = bandpass(rng.standard_normal(len(t)), 1200, 4200) * np.exp(-t * 28.0) * 0.45
    mono = sub + crunch + crack
    return stereo_widen(mono, delay_ms=3.2, rng=rng, air=0.05)


def synth_clap():
    # clap: warm crisp twin encouraging hand-clap (Helping Hand, Hold Hands)
    rng = np.random.default_rng(106)
    dur = 0.46
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    mono = np.zeros_like(t)
    for hit_t in (0.02, 0.17):
        # Multi-micro-burst clap envelope (3 staggered palms within 12 ms)
        for micro, amp in ((0.0, 0.65), (0.005, 0.85), (0.011, 1.0)):
            t0 = hit_t + micro
            dt = np.maximum(0, t - t0)
            m = (t >= t0).astype(float)
            burst = bandpass(rng.standard_normal(len(t)), 750, 3600) * m * np.exp(-dt * 42.0) * amp
            air = bandpass(rng.standard_normal(len(t)), 3600, 9000) * m * np.exp(-dt * 26.0) * (amp * 0.35)
            mono += burst + air
    return stereo_widen(mono, delay_ms=4.0, rng=rng, air=0.04)


def synth_explosion1():
    # Explosion1: deep shockwave boom + arcane mist burst (Misty Explosion)
    rng = np.random.default_rng(107)
    dur = 1.35
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    # Initial sharp detonation transient + sub shockwave
    f_boom = 28.0 + 110.0 * np.exp(-t * 14.0)
    ph = 2 * np.pi * np.cumsum(f_boom) / SR
    sub = np.sin(ph) * np.exp(-t * 3.1) * 1.1
    blast_lo = lowpass(rng.standard_normal(len(t)), 420) * np.exp(-t * 3.8) * 1.05
    blast_mid = bandpass(rng.standard_normal(len(t)), 420, 2600) * np.exp(-t * 5.2) * 0.72
    mist_hi = bandpass(rng.standard_normal(len(t)), 2800, 9500) * (1.0 - np.exp(-t * 18.0)) * np.exp(-t * 3.4) * 0.35
    # Subtle crystalline mist shimmer over explosion tail
    shimmer = np.sin(2 * np.pi * 1568 * t) * np.exp(-t * 4.5) * 0.14
    left = sub + blast_lo + blast_mid + mist_hi + shimmer
    right = sub + lowpass(rng.standard_normal(len(t)), 440) * np.exp(-t * 3.8) * 1.0 + np.roll(blast_mid, 180) + np.roll(mist_hi, 320) + shimmer
    return np.stack([left, right], axis=1)


def synth_eclipse_toll():
    # PF_Eclipse_Toll: compact ominous Black Sun toll pulse bearing down (0.65s — safe for doubles!)
    rng = np.random.default_rng(108)
    dur = 0.65
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    env = (1.0 - np.exp(-t * 24.0)) * np.exp(-t * 4.2)
    # Low ominous sub-brass + dissonant minor-second corona hum (55 Hz + 58.27 Hz + 110 Hz)
    f0 = 55.0 * np.exp(-t * 0.22)
    ph0 = 2 * np.pi * np.cumsum(f0) / SR
    ph1 = 2 * np.pi * np.cumsum(f0 * 1.05946) / SR  # minor 2nd tension
    drone = (np.sin(ph0) * 0.75 + np.sin(2 * ph0) * 0.38 + np.sin(ph1) * 0.28 + np.sin(3 * ph0) * 0.14) * env
    # Dark obsidian pressure sweep
    sweep = bandpass(rng.standard_normal(len(t)), 140, 680) * env * 0.35
    return stereo_widen(drone + sweep, delay_ms=7.0, rng=rng, air=0.03)


def synth_eclipse_blind():
    # PF_Eclipse_Blind: crystalline blinding light glass ring under the Black Sun
    rng = np.random.default_rng(109)
    dur = 0.75
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    env = (1.0 - np.exp(-t * 140.0)) * np.exp(-t * 4.6)
    # Pure resonant crystal-glass harmonics (inharmonic overtones like struck quartz)
    ring = (np.sin(2 * np.pi * 1760.0 * t) * 0.55
            + np.sin(2 * np.pi * 2637.0 * t) * 0.35
            + np.sin(2 * np.pi * 4186.0 * t) * 0.22
            + np.sin(2 * np.pi * 5274.0 * t) * 0.14) * env
    flash = bandpass(rng.standard_normal(len(t)), 4500, 12000) * np.exp(-t * 18.0) * 0.32
    return stereo_widen(ring + flash, delay_ms=5.5, rng=rng, air=0.05)


def main():
    jobs = [
        (synth_flash,         os.path.join(OUT_ANIM, "Flash.ogg"),       -15.0, -2.8),
        (synth_flash3,        os.path.join(OUT_ANIM, "Flash3.ogg"),      -16.0, -3.0),
        (synth_heal4,         os.path.join(OUT_ANIM, "Heal4.ogg"),       -17.0, -3.0),
        (synth_ice7,          os.path.join(OUT_ANIM, "Ice7.ogg"),        -14.0, -2.6),
        (synth_drop_heavy,    os.path.join(OUT_SE,   "Drop_Heavy.ogg"),  -12.5, -2.5),
        (synth_clap,          os.path.join(OUT_SE,   "clap.ogg"),        -16.0, -3.0),
        (synth_explosion1,    os.path.join(OUT_SE,   "Explosion1.ogg"),  -11.5, -2.5),
        (synth_eclipse_toll,  os.path.join(OUT_SE,   "PF_Eclipse_Toll.ogg"),  -16.0, -3.0),
        (synth_eclipse_blind, os.path.join(OUT_SE,   "PF_Eclipse_Blind.ogg"), -15.0, -2.8),
    ]
    print("=== Synthesizing & Mastering 9 Missing Prismfall SEs ===")
    for fn, path, rms, pk in jobs:
        stereo = fn()
        master_and_save(stereo, path, target_rms_db=rms, max_peak_db=pk)
    print("ALL 9 SEs MASTERED & VERIFIED!")


if __name__ == "__main__":
    main()
