#!/usr/bin/env python3
"""
Forensic Audio Benchmark: GlitchxCity Golden-Standard Battle Remixes vs. Kestrel Theme v10.

Runs under `/usr/bin/python3 -I` (numpy, scipy, PIL, ffmpeg).
Computes:
  - Duration, estimated BPM, Integrated LUFS, True Peak (4x oversampled dBTP),
    Sample Peak (dBFS), Crest Factor (dB), Stereo Width (Side/Mid RMS & L-R corr)
  - 6-band spectral energy breakdown (% power AND dB rel total):
      sub (20-90 Hz), bass (90-250 Hz), low-mid (250-800 Hz),
      mid (800-2500 Hz), pres (2500-6000 Hz), air (6000-20000 Hz)
  - Structural section map (4-second RMS & sub-energy arc: intro length, drops,
    breakdown depth & length, second climax lift)
  - Soundbyte / Foley Event Detection (isolated transients, narrowband chimes,
    pre-drop chasm hits & breakdown SFX cues)
  - Visual comparison PNG: `/tmp/glitch_study/glitchxcity_vs_v10_benchmark.png`
  - Markdown report: `/tmp/glitch_study/ANALYSIS.md`
"""
import json
import math
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import signal

SR = 44100
BANDS = [
    ("sub", 20, 90),
    ("bass", 90, 250),
    ("low_mid", 250, 800),
    ("mid", 800, 2500),
    ("pres", 2500, 6000),
    ("air", 6000, 20000),
]

TRACKS = [
    ("Silver (GSC Rival v.II)", "/tmp/glitch_study/01_silver.wav", True),
    ("Corbeau (Legends Z-A)", "/tmp/glitch_study/02_corbeau.wav", True),
    ("Rogue Mega (Legends Z-A)", "/tmp/glitch_study/03_rogue_mega.wav", True),
    ("Rogue Mega Rayquaza", "/tmp/glitch_study/04_rayquaza.wav", True),
    ("Rival Gladion (S/M)", "/tmp/glitch_study/05_gladion.wav", True),
    ("Legends Z-A Rival", "/tmp/glitch_study/06_za_rival.wav", True),
    ("Kestrel v10 (Baseline)", os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "audio", "gemini_cc0", "BGM", "Battle - Kestrel Unbound.ogg"), False),
]


def decode_stereo(path):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
        capture_output=True, check=True,
    ).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)


def measure_lufs_and_tp(path):
    r = subprocess.run(
        ["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    ilufs = re.findall(r"I:\s+(-?[\d.]+)\s+LUFS", r.stderr)
    lra = re.findall(r"LRA:\s+(-?[\d.]+)\s+LU", r.stderr)
    tp = re.findall(r"Peak:\s+(-?[\d.]+)\s+dBFS", r.stderr)
    return (
        float(ilufs[-1]) if ilufs else float("nan"),
        float(lra[-1]) if lra else float("nan"),
        float(tp[-1]) if tp else float("nan"),
    )


def estimate_bpm(mono):
    # Downsample to 22050 for fast onset strength envelope
    ds = mono[::2]
    sr2 = SR // 2
    n = 1024
    hop = 256
    frames = 1 + (len(ds) - n) // hop
    win = np.hanning(n)
    idx = np.arange(n)[None, :] + hop * np.arange(frames)[:, None]
    mag = np.abs(np.fft.rfft(ds[idx] * win, axis=1))
    # Log-compressed spectral flux (robust to loudness shifts)
    lmag = np.log1p(10.0 * mag)
    flux = np.maximum(np.diff(lmag, axis=0), 0.0).sum(axis=1)
    flux = flux - np.mean(flux)
    fps = sr2 / hop
    ac = np.correlate(flux, flux, mode="full")[len(flux) - 1:]
    # Search lags corresponding to 110..200 BPM (battle music octave)
    lo = max(1, int(round(fps * 60.0 / 205.0)))
    hi = min(len(ac) - 1, int(round(fps * 60.0 / 105.0)))
    best_lag = lo + int(np.argmax(ac[lo:hi]))
    bpm = 60.0 * fps / best_lag
    # Check if half-lag (2x tempo) has strong harmonic support if bpm < 130
    if bpm < 130 and best_lag // 2 >= lo:
        half_lag = best_lag // 2
        if ac[half_lag] > 0.72 * ac[best_lag]:
            bpm = 60.0 * fps / half_lag
    return round(float(bpm), 1)


def compute_6band(mono):
    freqs, psd = signal.welch(mono, SR, nperseg=8192, noverlap=4096)
    valid = (freqs >= 20) & (freqs <= 20000)
    tot = float(np.sum(psd[valid])) + 1e-18
    pct = {}
    rel_db = {}
    for name, lo, hi in BANDS:
        m = (freqs >= lo) & (freqs < hi)
        e = float(np.sum(psd[m]))
        pct[name] = round(100.0 * e / tot, 2)
        rel_db[name] = round(10.0 * math.log10(e / tot + 1e-18), 2)
    return pct, rel_db


def compute_arc_4s(st, mono):
    win = int(4.0 * SR)
    nwin = len(mono) // win
    arc = []
    # Pre-filter sub 20-90 Hz
    sos_sub = signal.butter(4, [20 / (SR / 2), 90 / (SR / 2)], btype="band", output="sos")
    sub_sig = signal.sosfilt(sos_sub, mono)
    sos_hi = signal.butter(2, 2500 / (SR / 2), btype="high", output="sos")
    hi_sig = signal.sosfilt(sos_hi, mono)
    for w in range(nwin):
        a, b = w * win, (w + 1) * win
        rms = float(np.sqrt(np.mean(st[a:b] ** 2) + 1e-18))
        sub_r = float(np.sqrt(np.mean(sub_sig[a:b] ** 2) + 1e-18))
        hi_r = float(np.sqrt(np.mean(hi_sig[a:b] ** 2) + 1e-18))
        m_r = float(np.sqrt(np.mean(mono[a:b] ** 2) + 1e-18))
        s_r = float(np.sqrt(np.mean(((st[a:b, 0] - st[a:b, 1]) * 0.5) ** 2) + 1e-18))
        arc.append({
            "t": w * 4,
            "rms_db": round(20 * math.log10(rms), 2),
            "sub_db": round(20 * math.log10(sub_r), 2),
            "hi_db": round(20 * math.log10(hi_r), 2),
            "width": round(s_r / (m_r + 1e-12), 3),
        })
    return arc


def analyze_structure(arc):
    rms = np.array([r["rms_db"] for r in arc])
    sub = np.array([r["sub_db"] for r in arc])
    ts = np.array([r["t"] for r in arc])
    p90_rms = float(np.percentile(rms, 90))
    p85_sub = float(np.percentile(sub, 85))

    # Intro length: first window where both RMS is within 3.5 dB of p90 AND sub is within 5 dB of p85
    intro_s = 0
    for r in arc:
        if r["rms_db"] >= p90_rms - 3.5 and r["sub_db"] >= p85_sub - 5.0:
            intro_s = r["t"]
            break

    # Detect drops: local jumps in (rms + sub) >= 4.5 dB from previous 1-2 windows into high energy
    drops = []
    for i in range(2, len(arc)):
        prev_min_sub = min(sub[i - 1], sub[i - 2])
        prev_min_rms = min(rms[i - 1], rms[i - 2])
        if (sub[i] - prev_min_sub >= 5.0 or rms[i] - prev_min_rms >= 3.5) and rms[i] >= p90_rms - 3.0:
            if not drops or (ts[i] - drops[-1]["t"]) >= 16:
                drops.append({
                    "t": int(ts[i]),
                    "rms_jump": round(float(rms[i] - prev_min_rms), 1),
                    "sub_jump": round(float(sub[i] - prev_min_sub), 1),
                })

    # Detect breakdowns: contiguous regions after intro (before last 12s) where sub < p85_sub - 5.5 OR rms < p90_rms - 4.0
    breakdowns = []
    in_brk = False
    b_start = 0
    for i, r in enumerate(arc):
        if r["t"] < max(12, intro_s + 8) or r["t"] > ts[-1] - 12:
            if in_brk:
                breakdowns.append((b_start, int(r["t"])))
                in_brk = False
            continue
        low = (r["sub_db"] < p85_sub - 5.5) or (r["rms_db"] < p90_rms - 4.0)
        if low and not in_brk:
            in_brk = True
            b_start = int(r["t"])
        elif not low and in_brk:
            breakdowns.append((b_start, int(r["t"])))
            in_brk = False
    if in_brk:
        breakdowns.append((b_start, int(ts[-1])))

    brk_summaries = []
    for a_t, b_t in breakdowns:
        seg = [r for r in arc if a_t <= r["t"] < b_t]
        if not seg:
            continue
        min_rms = min(r["rms_db"] for r in seg)
        min_sub = min(r["sub_db"] for r in seg)
        brk_summaries.append({
            "start_s": a_t,
            "end_s": b_t,
            "len_s": b_t - a_t,
            "rms_dip_db": round(p90_rms - min_rms, 1),
            "sub_dip_db": round(p85_sub - min_sub, 1),
        })

    # Climax comparison: first half vs second half peak 4s RMS
    mid = len(rms) // 2
    first_half_peak = float(np.max(rms[:mid])) if mid > 0 else float(np.max(rms))
    second_half_peak = float(np.max(rms[mid:])) if mid < len(rms) else float(np.max(rms))

    return {
        "intro_s": int(intro_s),
        "p90_rms_db": round(p90_rms, 2),
        "p85_sub_db": round(p85_sub, 2),
        "drops": drops,
        "breakdowns": brk_summaries,
        "climax_lift_db": round(second_half_peak - first_half_peak, 2),
    }


def detect_soundbytes(mono, bpm):
    """Detect sharp transient / narrowband / isolated FX / foley cues in intros, chasms, and breakdowns.
    Uses 0.1s resolution STFT: flags events where either:
      (A) Low-sub exposed window (sub < median-8dB) has sharp mid/pres/air transient burst OR narrowband chime peakiness,
      (B) High-frequency transient / pitch-chime spike (> 2.8 sigma above local spectral flux & narrowband kurtosis).
    """
    n = 2048
    hop = 1024  # ~23.2 ms
    frames = 1 + (len(mono) - n) // hop
    win = np.hanning(n)
    idx = np.arange(n)[None, :] + hop * np.arange(frames)[:, None]
    mag = np.abs(np.fft.rfft(mono[idx] * win, axis=1))
    freqs = np.fft.rfftfreq(n, 1.0 / SR)
    pwr = mag ** 2 + 1e-18

    sub_e = pwr[:, (freqs >= 20) & (freqs < 100)].sum(axis=1)
    fx_band = pwr[:, (freqs >= 800) & (freqs < 10000)]
    fx_e = fx_band.sum(axis=1)
    sub_db = 10 * np.log10(sub_e)
    fx_db = 10 * np.log10(fx_e)

    # Spectral peakiness (tonality / chime / beep / cry indicator) in 800-8000 Hz
    peakiness = fx_band.max(axis=1) / (fx_band.mean(axis=1) + 1e-18)
    # High-band flux
    lfx = np.log1p(20.0 * np.sqrt(fx_band))
    flux = np.concatenate([[0.0], np.maximum(np.diff(lfx, axis=0), 0.0).sum(axis=1)])

    # Local median baseline (~4 seconds = ~172 frames)
    from scipy.ndimage import uniform_filter1d
    loc_flux = uniform_filter1d(flux, size=172)
    loc_std = np.sqrt(uniform_filter1d((flux - loc_flux) ** 2, size=172) + 1e-9)
    flux_z = (flux - loc_flux) / (loc_std + 1e-6)

    sub_p75 = np.percentile(sub_db, 75)
    exposed = sub_db < (sub_p75 - 8.5)
    fx_audible = fx_db > (np.percentile(fx_db, 50) - 10.0)

    # Candidate frames: isolated/exposed transient OR strong narrowband chime/sfx spike
    cand = (
        (exposed & fx_audible & ((flux_z > 2.4) | (peakiness > 65.0)))
        | ((flux_z > 4.2) & (peakiness > 55.0))
    )

    # Cluster nearby frames within 1.5s into distinct soundbyte events
    fps = SR / hop
    events = []
    last_t = -99.0
    for f_i in np.where(cand)[0]:
        t_s = f_i / fps
        if t_s - last_t < 1.8:
            continue
        dom_bin = np.argmax(fx_band[f_i])
        dom_hz = float(freqs[(freqs >= 800) & (freqs < 10000)][dom_bin])
        kind = "exposed_fx" if exposed[f_i] else "chime_accent"
        events.append({
            "t_s": round(t_s, 1),
            "dom_hz": int(round(dom_hz)),
            "peakiness": round(float(peakiness[f_i]), 1),
            "flux_z": round(float(flux_z[f_i]), 1),
            "kind": kind,
        })
        last_t = t_s

    dur_s = len(mono) / SR
    bar_s = 4.0 * 60.0 / max(bpm, 60.0)
    avg_bars = round((dur_s / max(1, len(events))) / bar_s, 1) if events else 999.0
    return {
        "count": len(events),
        "exposed_count": sum(1 for e in events if e["kind"] == "exposed_fx"),
        "avg_spacing_bars": avg_bars,
        "sample_timestamps": [e["t_s"] for e in events[:14]],
        "events": events,
    }


def analyze_track(label, path, is_glitch):
    st = decode_stereo(path)
    dur = len(st) / SR
    mono = 0.5 * (st[:, 0] + st[:, 1])
    side = 0.5 * (st[:, 0] - st[:, 1])

    rms = float(np.sqrt(np.mean(st ** 2) + 1e-18))
    rms_db = 20.0 * math.log10(rms)
    peak_db = 20.0 * math.log10(float(np.max(np.abs(st))) + 1e-18)
    crest_db = peak_db - rms_db

    mid_rms = float(np.sqrt(np.mean(mono ** 2) + 1e-18))
    side_rms = float(np.sqrt(np.mean(side ** 2) + 1e-18))
    stereo_width = side_rms / (mid_rms + 1e-12)
    corr = float(np.corrcoef(st[:, 0], st[:, 1])[0, 1])

    lufs, lra, tp_db = measure_lufs_and_tp(path)
    bpm = estimate_bpm(mono)
    pct, rel_db = compute_6band(mono)
    arc = compute_arc_4s(st, mono)
    struct = analyze_structure(arc)
    sfx = detect_soundbytes(mono, bpm)

    return {
        "label": label,
        "path": path,
        "is_glitch": is_glitch,
        "dur_s": round(dur, 1),
        "bpm": bpm,
        "lufs": round(lufs, 2),
        "lra": round(lra, 2),
        "tp_db": round(tp_db, 2),
        "peak_db": round(peak_db, 2),
        "rms_db": round(rms_db, 2),
        "crest_db": round(crest_db, 2),
        "stereo_width": round(stereo_width, 3),
        "lr_corr": round(corr, 3),
        "bands_pct": pct,
        "bands_rel_db": rel_db,
        "structure": struct,
        "soundbytes": sfx,
        "arc": arc,
    }, mono


def render_spectrogram_tile(mono, w, h):
    f, t, Z = signal.spectrogram(mono, SR, nperseg=2048, noverlap=1024)
    Z = 10.0 * np.log10(Z + 1e-14)
    fl = np.geomspace(28, 16000, h)
    idx = np.clip(np.searchsorted(f, fl), 0, len(f) - 1)
    img = Z[idx][::-1]
    mx = np.percentile(img, 99.7)
    img = np.clip((img - (mx - 80.0)) / 80.0, 0.0, 1.0)
    ci = np.linspace(0, img.shape[1] - 1, w).astype(int)
    img = img[:, ci]
    # Magma-inspired crisp palette
    r = np.clip((img ** 0.65) * 255, 0, 255)
    g = np.clip((img ** 1.65) * 215, 0, 255)
    b = np.clip(np.sin(img * math.pi) * 165 + (img ** 3) * 90, 0, 255)
    rgb = np.stack([r, g, b], axis=2).astype(np.uint8)
    return Image.fromarray(rgb)


def render_benchmark_png(results, monos, out_path):
    W = 1340
    # 4 spectrograms (Silver, Corbeau, Rogue Mega, Kestrel v10) + 6-band bar chart + summary table
    spec_indices = [0, 1, 2, 6]
    spec_h = 138
    spec_w = 1220
    pad_x = 95
    top_y = 42
    row_gap = 28

    chart_top = top_y + len(spec_indices) * (spec_h + row_gap) + 26
    chart_h = 250
    H = chart_top + chart_h + 44

    im = Image.new("RGB", (W, H), (14, 16, 22))
    dr = ImageDraw.Draw(im)

    dr.text(
        (20, 12),
        "GLITCHXCITY GOLD STANDARD vs. KESTREL v10 BASELINE  |  Spectrograms, Arcs & 6-Band Spectral Profile",
        fill=(240, 244, 255),
    )

    max_dur = max(results[i]["dur_s"] for i in spec_indices)

    for row_k, idx in enumerate(spec_indices):
        res = results[idx]
        mono = monos[idx]
        y0 = top_y + row_k * (spec_h + row_gap)
        # Scale width proportionally to duration so short vs epic length is immediately visible!
        pw = max(120, int(round(spec_w * (res["dur_s"] / max_dur))))
        tile = render_spectrogram_tile(mono, pw, spec_h)
        im.paste(tile, (pad_x, y0))
        # Dark frame for full max_dur timeline
        dr.rectangle([pad_x, y0, pad_x + spec_w, y0 + spec_h], outline=(70, 78, 96))

        # Overlay 4s RMS curve (cyan) & sub curve (gold)
        arc = res["arc"]
        if len(arc) > 1:
            pts_rms = []
            pts_sub = []
            for r in arc:
                xx = pad_x + int((r["t"] + 2.0) / max_dur * spec_w)
                yr = y0 + spec_h - int(np.clip((r["rms_db"] + 42.0) / 42.0, 0, 1) * (spec_h - 8)) - 4
                ys = y0 + spec_h - int(np.clip((r["sub_db"] + 48.0) / 48.0, 0, 1) * (spec_h - 8)) - 4
                pts_rms.append((xx, yr))
                pts_sub.append((xx, ys))
            dr.line(pts_rms, fill=(100, 240, 255), width=2)
            dr.line(pts_sub, fill=(255, 210, 70), width=1)

        # Mark drops (red) and soundbyte events (green ticks)
        for d in res["structure"]["drops"]:
            xx = pad_x + int(d["t"] / max_dur * spec_w)
            dr.line([(xx, y0), (xx, y0 + spec_h)], fill=(255, 85, 85), width=2)
            dr.text((xx + 3, y0 + 2), f"DROP {d['t']}s", fill=(255, 140, 140))
        for ev in res["soundbytes"]["events"][:18]:
            xx = pad_x + int(ev["t_s"] / max_dur * spec_w)
            dr.line([(xx, y0 + spec_h - 14), (xx, y0 + spec_h)], fill=(90, 255, 140), width=2)

        # Header & Y-axis labels
        hdr = (
            f"{res['label']}  |  {res['dur_s']:.0f}s  |  ~{res['bpm']:.0f} BPM  |  "
            f"{res['lufs']:.1f} LUFS  |  Crest {res['crest_db']:.1f} dB  |  Width {res['stereo_width']:.2f}  |  "
            f"SFX cues: {res['soundbytes']['count']} (exposed {res['soundbytes']['exposed_count']})"
        )
        col = (255, 165, 120) if not res["is_glitch"] else (180, 225, 255)
        dr.text((pad_x, y0 - 15), hdr, fill=col)
        dr.text((10, y0 + 4), "16kHz", fill=(150, 155, 170))
        dr.text((10, y0 + spec_h // 2 - 6), "700Hz", fill=(150, 155, 170))
        dr.text((10, y0 + spec_h - 14), "30Hz", fill=(150, 155, 170))

        # 30s time ticks
        for sec in range(0, int(max_dur) + 1, 30):
            xx = pad_x + int(sec / max_dur * spec_w)
            dr.line([(xx, y0), (xx, y0 + spec_h)], fill=(55, 60, 72))
            if row_k == len(spec_indices) - 1:
                dr.text((xx + 2, y0 + spec_h + 3), f"{sec}s", fill=(175, 180, 195))

    # Legend for spectrograms
    dr.text(
        (pad_x, top_y + len(spec_indices) * (spec_h + row_gap) + 6),
        "Overlays: Cyan = 4s RMS | Gold = 4s Sub (20-90Hz) | Red line = Drop | Green bottom tick = Detected FX/Soundbyte event",
        fill=(185, 195, 210),
    )

    # Bottom: 6-band spectral comparison chart (dB rel total power, range -28 to 0 dB)
    dr.text(
        (pad_x, chart_top - 18),
        "6-BAND SPECTRAL BALANCE (dB rel. Total Power)  —  GlitchxCity 6-Track Mean vs. Gold Top-3 vs. Kestrel v10",
        fill=(240, 244, 255),
    )
    glitch_res = [r for r in results if r["is_glitch"]]
    v10 = results[6]
    series = [
        ("Glitch Mean (6)", {b[0]: float(np.mean([r["bands_rel_db"][b[0]] for r in glitch_res])) for b in BANDS}, (95, 200, 255)),
        ("Silver v.II", results[0]["bands_rel_db"], (120, 240, 165)),
        ("Corbeau Z-A", results[1]["bands_rel_db"], (255, 215, 95)),
        ("Rogue Mega", results[2]["bands_rel_db"], (205, 145, 255)),
        ("Kestrel v10", v10["bands_rel_db"], (255, 95, 95)),
    ]

    # Chart box
    bx0, by0, bx1, by1 = pad_x, chart_top + 10, pad_x + 840, chart_top + chart_h
    dr.rectangle([bx0, by0, bx1, by1], fill=(20, 23, 31), outline=(75, 82, 100))
    db_min, db_max = -28.0, 0.0
    for db in (0, -5, -10, -15, -20, -25):
        yy = by1 - int((db - db_min) / (db_max - db_min) * (by1 - by0))
        dr.line([(bx0, yy), (bx1, yy)], fill=(45, 50, 64))
        dr.text((bx0 - 44, yy - 6), f"{db:3d} dB", fill=(160, 168, 185))

    group_w = (bx1 - bx0) / len(BANDS)
    bar_w = int((group_w - 22) / len(series))
    band_labels = [
        "Sub\n20-90", "Bass\n90-250", "LowMid\n250-800",
        "Mid\n800-2.5k", "Pres\n2.5k-6k", "Air\n6k-20k",
    ]
    for bi, (bname, _, _) in enumerate(BANDS):
        gx = bx0 + int(bi * group_w) + 11
        for si, (sname, sdict, scol) in enumerate(series):
            val = float(np.clip(sdict[bname], db_min, db_max))
            bar_h = int((val - db_min) / (db_max - db_min) * (by1 - by0))
            x0 = gx + si * bar_w
            x1 = x0 + bar_w - 2
            y_top = by1 - bar_h
            dr.rectangle([x0, y_top, x1, by1], fill=scol)
            if si in (0, 4):
                dr.text((x0, max(by0 + 2, y_top - 12)), f"{val:.1f}", fill=scol)
        dr.text((gx + 10, by1 + 6), band_labels[bi].replace("\n", " "), fill=(215, 222, 235))

    # Legend + Delta summary on right side
    lx = bx1 + 22
    ly = by0 + 6
    dr.text((lx, ly), "SERIES LEGEND", fill=(235, 240, 250))
    ly += 18
    for sname, _, scol in series:
        dr.rectangle([lx, ly + 2, lx + 14, ly + 12], fill=scol)
        dr.text((lx + 22, ly), sname, fill=(220, 226, 238))
        ly += 18

    ly += 14
    dr.text((lx, ly), "V10 vs GLITCH MEAN (DELTA dB)", fill=(255, 200, 130))
    ly += 18
    gmean = series[0][1]
    for bname, _, _ in BANDS:
        dv = v10["bands_rel_db"][bname] - gmean[bname]
        flag = "HOT!" if dv > 2.0 else ("LOW!" if dv < -2.0 else "OK")
        col = (255, 110, 110) if abs(dv) > 2.0 else (130, 240, 155)
        dr.text((lx, ly), f"{bname:7s}: {dv:+5.1f} dB  ({flag})", fill=col)
        ly += 16

    im.save(out_path)


def write_markdown(results, out_md):
    glitch = [r for r in results if r["is_glitch"]]
    v10 = results[-1]
    g_mean_dur = np.mean([r["dur_s"] for r in glitch])
    g_mean_lufs = np.mean([r["lufs"] for r in glitch])
    g_mean_crest = np.mean([r["crest_db"] for r in glitch])
    g_mean_width = np.mean([r["stereo_width"] for r in glitch])
    g_mean_bands_db = {b[0]: np.mean([r["bands_rel_db"][b[0]] for r in glitch]) for b in BANDS}
    g_mean_bands_pct = {b[0]: np.mean([r["bands_pct"][b[0]] for r in glitch]) for b in BANDS}

    lines = [
        "# GlitchxCity Golden-Standard Battle Remixes — Forensic Audio Analysis",
        "",
        "## 1. Global Metrics Table (6 GlitchxCity Benchmarks vs. Kestrel v10)",
        "",
        "| Track | Dur (s) | BPM | LUFS | LRA | TP (dB) | Crest (dB) | Width (S/M) | Intro (s) | Drops (s) | SFX Cues (Exp) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|",
    ]
    for r in results:
        drops_str = ", ".join(f"{d['t']}s (+{d['sub_jump']}dB)" for d in r["structure"]["drops"][:4]) or "none"
        lines.append(
            f"| {r['label']} | {r['dur_s']:.1f} | {r['bpm']:.0f} | {r['lufs']:.1f} | {r['lra']:.1f} | "
            f"{r['tp_db']:.1f} | {r['crest_db']:.1f} | {r['stereo_width']:.2f} | "
            f"{r['structure']['intro_s']}s | {drops_str} | "
            f"{r['soundbytes']['count']} ({r['soundbytes']['exposed_count']}) |"
        )
    lines.append(
        f"| **GlitchxCity 6-Track Mean** | **{g_mean_dur:.1f}** | — | **{g_mean_lufs:.1f}** | — | — | "
        f"**{g_mean_crest:.1f}** | **{g_mean_width:.2f}** | — | — | — |"
    )

    lines += [
        "",
        "## 2. 6-Band Spectral Balance (dB rel. Total Power & % Energy)",
        "",
        "| Track | Sub (20-90) | Bass (90-250) | Low-Mid (250-800) | Mid (800-2.5k) | Pres (2.5k-6k) | Air (6k-20k) |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in results:
        cells = [f"{r['bands_rel_db'][b[0]]:+.1f} dB ({r['bands_pct'][b[0]]:.1f}%)" for b in BANDS]
        lines.append(f"| {r['label']} | " + " | ".join(cells) + " |")
    cells_m = [f"**{g_mean_bands_db[b[0]]:+.1f} dB ({g_mean_bands_pct[b[0]]:.1f}%)**" for b in BANDS]
    lines.append("| **GlitchxCity Mean** | " + " | ".join(cells_m) + " |")
    cells_d = [f"{v10['bands_rel_db'][b[0]] - g_mean_bands_db[b[0]]:+.1f} dB" for b in BANDS]
    lines.append("| **Kestrel v10 Delta vs Mean** | " + " | ".join(cells_d) + " |")

    lines += [
        "",
        "## 3. Structural Breakdowns & Soundbyte/Foley Timing",
        "",
    ]
    for r in results:
        brks = ", ".join(
            f"{b['start_s']}-{b['end_s']}s ({b['len_s']}s, sub -{b['sub_dip_db']}dB)"
            for b in r["structure"]["breakdowns"]
        ) or "none"
        lines.append(
            f"- **{r['label']}**: Intro `{r['structure']['intro_s']}s`, "
            f"Breakdowns: {brks}, Climax lift: `{r['structure']['climax_lift_db']:+.1f} dB`, "
            f"Soundbytes: `{r['soundbytes']['count']}` (~every `{r['soundbytes']['avg_spacing_bars']}` bars) "
            f"at `{r['soundbytes']['sample_timestamps']}`"
        )

    with open(out_md, "w") as f:
        f.write("\n".join(lines) + "\n")


def main():
    results = []
    monos = []
    for label, path, is_glitch in TRACKS:
        if not os.path.exists(path):
            print(f"MISSING: {path}", file=sys.stderr)
            sys.exit(1)
        print(f"Analyzing: {label} ({path}) ...", flush=True)
        res, mono = analyze_track(label, path, is_glitch)
        results.append(res)
        monos.append(mono)

    with open("/tmp/glitch_study/metrics.json", "w") as f:
        json.dump(results, f, indent=2)
    render_benchmark_png(results, monos, "/tmp/glitch_study/glitchxcity_vs_v10_benchmark.png")
    write_markdown(results, "/tmp/glitch_study/ANALYSIS.md")
    print("WROTE /tmp/glitch_study/ANALYSIS.md & /tmp/glitch_study/glitchxcity_vs_v10_benchmark.png")


if __name__ == "__main__":
    main()
