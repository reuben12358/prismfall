#!/usr/bin/env python3
"""Measure the energy arc of a track (what a "drop" does, in numbers).

    /usr/bin/python3 -I tools/audio/analyze_track_arc.py <audio> [--win 1.0] [--json out.json]

Per window: RMS dBFS, band energies (sub <60, low 60-250, lowmid 250-1k, mid 1-4k, high 4-12k),
spectral centroid, spectral-flux onset density, stereo side/mid ratio. Plus global tempo (onset
autocorrelation) and a key guess (Krumhansl profiles). This is measurement only; it does not judge taste.
"""
import argparse
import json
import subprocess
import sys

import numpy as np

SR = 22050
BANDS = [("sub", 20, 60), ("low", 60, 250), ("lowmid", 250, 1000), ("mid", 1000, 4000), ("high", 4000, 12000)]
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)


def stft_mag(mono, n=2048, hop=512):
    win = np.hanning(n)
    frames = 1 + (len(mono) - n) // hop
    idx = np.arange(n)[None, :] + hop * np.arange(frames)[:, None]
    return np.abs(np.fft.rfft(mono[idx] * win, axis=1)), hop


def tempo(flux, hop):
    fps = SR / hop
    f = flux - flux.mean()
    ac = np.correlate(f, f, mode="full")[len(f) - 1:]
    lo, hi = int(fps * 60 / 200), int(fps * 60 / 70)
    lag = lo + int(np.argmax(ac[lo:hi]))
    return 60.0 * fps / lag


def key_guess(mag, freqs):
    chroma = np.zeros(12)
    valid = (freqs > 55) & (freqs < 2000)
    pcs = (np.round(12 * np.log2(freqs[valid] / 440.0)) + 9) % 12
    e = (mag[:, valid] ** 2).sum(axis=0)
    for pc in range(12):
        chroma[pc] = e[pcs == pc].sum()
    best = None
    for r in range(12):
        for name, prof in (("major", MAJ), ("minor", MIN)):
            c = np.corrcoef(np.roll(prof, r), chroma)[0, 1]
            if best is None or c > best[0]:
                best = (c, f"{NOTES[r]} {name}")
    return best[1], float(best[0])


def analyze(path, win_s=1.0):
    st = load(path)
    mono = st.mean(axis=1)
    side = (st[:, 0] - st[:, 1]) / 2
    mag, hop = stft_mag(mono)
    freqs = np.fft.rfftfreq(2048, 1 / SR)
    flux = np.maximum(np.diff(mag, axis=0), 0).sum(axis=1)
    flux = np.concatenate([[0], flux])
    fpw = max(1, int(round(win_s * SR / hop)))
    rows = []
    nwin = len(mag) // fpw
    thr = np.median(flux) + 1.5 * np.std(flux)
    for w in range(nwin):
        sl = slice(w * fpw, (w + 1) * fpw)
        m = mag[sl]
        p = (m ** 2).sum(axis=0)
        tot = p.sum() + 1e-12
        a, b = int(w * win_s * SR), int((w + 1) * win_s * SR)
        rms = np.sqrt(np.mean(st[a:b] ** 2) + 1e-12)
        mid_rms = np.sqrt(np.mean(mono[a:b] ** 2) + 1e-12)
        side_rms = np.sqrt(np.mean(side[a:b] ** 2) + 1e-12)
        fl = flux[sl]
        onsets = int(((fl[1:-1] > fl[:-2]) & (fl[1:-1] >= fl[2:]) & (fl[1:-1] > thr)).sum())
        row = {"t": round(w * win_s, 2), "rms_db": round(20 * np.log10(rms), 2),
               "centroid": round(float((p * freqs).sum() / tot), 1),
               "onsets_per_s": round(onsets / win_s, 2),
               "side_mid": round(float(side_rms / mid_rms), 3)}
        for name, lo, hi in BANDS:
            sel = (freqs >= lo) & (freqs < hi)
            row[name + "_db"] = round(10 * np.log10(p[sel].sum() / tot + 1e-12), 2)
        rows.append(row)
    k, kc = key_guess(mag, freqs)
    return {"path": path, "duration": round(len(mono) / SR, 2), "tempo_est": round(tempo(flux, hop), 2),
            "key_guess": k, "key_corr": round(kc, 3), "win_s": win_s, "rows": rows}


def summarize(res, sections=None):
    rows = res["rows"]
    print(f"{res['path']}\n  duration {res['duration']}s  tempo~{res['tempo_est']}  key~{res['key_guess']} ({res['key_corr']})")
    print("   t    rms   sub   low  lmid   mid  high  cent  ons  width")
    for r in rows:
        print(f"{r['t']:5.0f} {r['rms_db']:6.1f} {r['sub_db']:5.1f} {r['low_db']:5.1f} {r['lowmid_db']:5.1f} "
              f"{r['mid_db']:5.1f} {r['high_db']:5.1f} {r['centroid']:5.0f} {r['onsets_per_s']:4.1f} {r['side_mid']:5.2f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("--win", type=float, default=1.0)
    ap.add_argument("--json")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    res = analyze(a.audio, a.win)
    if not a.quiet:
        summarize(res)
    if a.json:
        json.dump(res, open(a.json, "w"), indent=1)
