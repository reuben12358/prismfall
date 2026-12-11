#!/usr/bin/env python3
"""Objective loop-seam QA for mkxp-z looped Oggs (agent can't listen — numbers only).
Decodes the Ogg, reads LOOPSTART/LOOPLENGTH, compares the wrap step (sample LE-1 -> LS)
against the distribution of ordinary adjacent-sample diffs, and HF energy at the seam.
Also writes an 8 s wrap clip (4 s before loop end + 4 s after loop start) as MP3 for Reuben."""
import json, subprocess, sys, pathlib
import numpy as np

SR = 44100

def tags(p):
    j = json.loads(subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format",
                                   "-show_streams", str(p)], capture_output=True, text=True).stdout)
    t = {}
    for src in [j.get("format", {}).get("tags", {})] + [s.get("tags", {}) for s in j.get("streams", [])]:
        for k, v in (src or {}).items():
            t[k.upper()] = v
    return int(t["LOOPSTART"]), int(t["LOOPLENGTH"])

def decode(p):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(p), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2)

def main(p, clip_dir=None):
    p = pathlib.Path(p)
    ls, ll = tags(p)
    a = decode(p)
    le = ls + ll
    mono = a.mean(axis=1)
    d = np.abs(np.diff(mono))
    step = abs(mono[ls] - mono[le - 1])
    hf = np.abs(np.diff(d))
    # HF energy in a 64-sample window spanning the virtual seam
    seam = np.concatenate([mono[le - 32:le], mono[ls:ls + 32]])
    hf_seam = np.abs(np.diff(np.diff(seam))).max()
    # Natural reference: the intro->loop transition (LS-1 -> LS) heard on the first pass.
    nat = mono[ls - 32:ls + 32]
    nat_step = abs(mono[ls] - mono[ls - 1])
    hf_nat = np.abs(np.diff(np.diff(nat))).max()
    rms = lambda x: float(np.sqrt(np.mean(x ** 2)))
    w = int(0.25 * SR)
    res = {
        "file": p.name, "frames": len(a), "dur_s": round(len(a) / SR, 2),
        "LOOPSTART": ls, "LOOPLENGTH": ll, "loop_end_in_file": bool(le <= len(a)),
        "seam_step": round(float(step), 4),
        "diff_p99": round(float(np.percentile(d, 99)), 4), "diff_p999": round(float(np.percentile(d, 99.9)), 4),
        "nat_step": round(float(nat_step), 4), "hf_nat": round(float(hf_nat), 4),
        "hf_seam": round(float(hf_seam), 4), "hf_p995": round(float(np.percentile(hf, 99.5)), 4),
        "rms_pre_end": round(rms(mono[le - w:le]), 3), "rms_post_start": round(rms(mono[ls:ls + w]), 3),
        "peak_dbfs": round(float(20 * np.log10(np.abs(a).max() + 1e-9)), 2),
    }
    # A seam is clean if the wrap is no harsher than ordinary signal OR than the natural intro->loop transition.
    step_lim = max(res["diff_p999"], res["nat_step"] * 1.25)
    hf_lim = max(res["hf_p995"] * 1.5, res["hf_nat"] * 1.25, 0.05)
    res["seam_ok"] = bool(res["loop_end_in_file"] and res["seam_step"] <= step_lim and res["hf_seam"] <= hf_lim)
    res["true_peak_ok"] = bool(res["peak_dbfs"] <= -1.5)
    print(json.dumps(res))
    if clip_dir:
        clip = np.concatenate([a[le - 4 * SR:le], a[ls:ls + 4 * SR]])
        out = pathlib.Path(clip_dir) / (p.stem.replace(" ", "_") + "_wrap8s.mp3")
        subprocess.run(["ffmpeg", "-y", "-v", "quiet", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-b:a", "192k", str(out)], input=clip.astype(np.float32).tobytes(), check=True)
        print("wrap clip ->", out)
    return res

if __name__ == "__main__":
    cd = sys.argv[sys.argv.index("--clips") + 1] if "--clips" in sys.argv else None
    files = [x for x in sys.argv[1:] if not x.startswith("--") and x != cd]
    bad = [r["file"] for r in (main(f, cd) for f in files) if not (r["seam_ok"] and r["true_peak_ok"])]
    print("SEAM QA:", "ALL OK" if not bad else f"FAIL {bad}")
    sys.exit(1 if bad else 0)
