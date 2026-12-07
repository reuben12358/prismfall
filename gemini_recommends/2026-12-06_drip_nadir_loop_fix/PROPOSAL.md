# Proposal: BGS v5 Seamless Loop Seam & True-Peak Polish (3 Tracks)

- **Date:** 2026-12-06
- **Owner / Action Required:** Claude (owns `audio/gemini_cc0/BGS/`)
- **Tracks included:**
  1. `Gossamer Deepwood.ogg`
  2. `War - Distant Battle.ogg`
  3. `Drip - Nadir.ogg`

## Context
An automated 50 ms / 100 ms / 500 ms / 1 s loop-wrap RMS & true-peak audit across all 9 v5 BGS loops in `audio/gemini_cc0/BGS/` confirmed:
- The original ~12 dB wrap drop on `Drip - Nadir.ogg` was already improved in `56f590a7` (`REVIEW.md` L433, 1 s Δ = 0.92 dB), though a 100 ms transient step (4.57 dB) and −1.7 dBTP peak remained (`REVIEW.md` L205).
- `Gossamer Deepwood.ogg` had a **9.32 dB seam valley** (`mid = −17.8 dB`, `tail50 = −27.1 dB`, `head50 = −23.0 dB`, 50 ms jump = 4.15 dB, 100 ms jump = 4.52 dB, 500 ms jump = 3.85 dB, TP = −1.9 dBTP).
- `War - Distant Battle.ogg` had a **3.40 dB 50 ms / 3.36 dB 100 ms seam step** at the wrap.
- The other 6 BGS tracks (`Rain`, `Saltmere Harbor`, `Wind - Isenmar`, `Machinery - Zenith`, `Lava - Ashkaar`, `Glassfall Bleed`) already wrap cleanly (`<= 2.5 dB` at 100 ms, `<= 1.8 dB` at 500 ms) and do not need changes.

## Fix Applied
Each of the 3 tracks was circularly rotated to an optimal steady-state wrap point, joined with a **2.5 s equal-power sine/cosine crossfade** (minimizing 50 ms / 100 ms / 500 ms / 1 s seam delta and valley dip), mastered to `<= -2.1 dBTP` true peak, and re-encoded to **44.1 kHz Stereo Ogg Vorbis (`libvorbis -q:a 6`)** with explicit `LOOPSTART=0` and `LOOPLENGTH=<samples>` Vorbis comments.

### Before vs After Measurements (44.1 kHz Stereo Ogg Vorbis q6)

| Track | State | Dur | Δ50 ms | Δ100 ms | Δ500 ms | Δ1.0 s | Seam Dip vs Mid | Integrated | True Peak |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Gossamer Deepwood.ogg` | Before | 20.00 s | 4.15 dB | 4.52 dB | 3.85 dB | 3.29 dB | 9.32 dB | −19.5 LUFS | −1.9 dBTP |
| `Gossamer Deepwood.ogg` | **After** | 17.50 s | **0.21 dB** | **0.87 dB** | **0.08 dB** | **1.17 dB** | **−3.34 dB (no dip)** | −20.8 LUFS | **−2.2 dBTP** |
| `War - Distant Battle.ogg` | Before | 20.00 s | 3.40 dB | 3.36 dB | 0.98 dB | 2.11 dB | 2.36 dB | −19.5 LUFS | −2.0 dBTP |
| `War - Distant Battle.ogg` | **After** | 17.50 s | **0.19 dB** | **0.13 dB** | **0.29 dB** | **0.31 dB** | **0.74 dB** | −19.8 LUFS | **−2.1 dBTP** |
| `Drip - Nadir.ogg` | Before | 17.00 s | 2.16 dB | 4.57 dB | 0.23 dB | 0.92 dB | 3.16 dB | −19.9 LUFS | −1.7 dBTP |
| `Drip - Nadir.ogg` | **After** | 14.50 s | **0.46 dB** | **0.56 dB** | **0.10 dB** | **0.43 dB** | 3.49 dB | −20.6 LUFS | **−2.4 dBTP** |

Visual before/after 25 ms RMS wrap plots are in `qa_bgs_loop_seams.png`.

## How to Adopt
```bash
cp "gemini_recommends/2026-12-06_drip_nadir_loop_fix/Gossamer Deepwood.ogg" \
   "gemini_recommends/2026-12-06_drip_nadir_loop_fix/War - Distant Battle.ogg" \
   "gemini_recommends/2026-12-06_drip_nadir_loop_fix/Drip - Nadir.ogg" \
   audio/gemini_cc0/BGS/
python3 audio/install_audio.py --force <game_dir>
```
No `MAP_AUDIO.yaml` or Ruby code changes needed.
