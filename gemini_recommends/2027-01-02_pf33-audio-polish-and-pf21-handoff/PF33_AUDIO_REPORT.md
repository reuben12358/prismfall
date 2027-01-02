# PF-33 Audio Polish Report — BGS Loops, Licences, SFX Loudness Tiers & Kestrel BGM

- **Date:** 2027-01-02
- **Scope:** Read-only audit of `/home/antigravity/reuben12358/prismfall/audio/gemini_cc0/` (`9 BGS`, `98 SE` incl. `SE/Anim/`, and `Battle - Kestrel.ogg`), with all re-mastered audio outputs, scripts, and credit patches staged in `scratch/pf33_audio/`.
- **Honesty Note (Audio QA Law):** All audio metrics below were measured programmatically via `ffprobe`, `ffmpeg` EBU R128 (`ebur128=peak=true`), `volumedetect`, and decoded `f32le` PCM analysis. The agent cannot hear audio; Reuben's ear check remains the final subjective sign-off.
- **Repo Safety:** Zero edits made inside `/home/antigravity/reuben12358/prismfall` or `/home/antigravity/pf_wt` (`git status` unchanged).

---

## 1. BGS Audit & Re-Mastering (`audio/gemini_cc0/BGS/*.ogg`)

### Key Discovery from Primary-Source Inspection
The current repo files for `Drip - Nadir.ogg`, `Gossamer Deepwood.ogg`, and `War - Distant Battle.ogg` match commit `2026-12-06_drip_nadir_loop_fix` (not the original `2026-11-24` v5 20.000 s files). While that Dec 6 pass fixed the original ~12 dB wrap drop on `Drip - Nadir.ogg`, it introduced two regressions:
1. **Shortened loop lengths & lost metadata tags:** Overlap-cropping shrank `Drip - Nadir.ogg` to **`14.500 s` (`639,450` samples)** (cropped twice: `20s → 17s → 14.5s`) and `Gossamer Deepwood.ogg` / `War - Distant Battle.ogg` to **`17.500 s` (`771,750` samples)**, and stripped `TITLE`/`ARTIST`/`LICENSE` Vorbis comments.
2. **Under-leveled loudness:** `Drip - Nadir.ogg` dropped to **`-20.6 LUFS`** (`-1.1 LU` below target) and `Gossamer Deepwood.ogg` dropped to **`-20.8 LUFS`** (`-1.3 LU` below target), failing the `-19.5 ± 0.3 LUFS` BGS standard.

### Fix Applied (`scratch/pf33_audio/BGS/` — 3 Re-Mastered Loops)
Re-built all 3 failing loops from the pristine `20.000 s` (`882,000` sample) `2026-11-24` v5 field recordings using:
- Broad raised-cosine ambient-bed smoothing across the original `t=0` seam (eliminating the `4.69 dB` / `4.52 dB` / `3.36 dB` internal floor step before rotating).
- Sample-exact circular rotation (`np.roll`) to an optimal steady-state zero-crossing wrap point (preserving **100% of all `882,000` samples = `20.000 s`** with zero overlap shrinkage).
- Iterative loudness calibration to **`-19.5 ± 0.1 LUFS`** with gentle transparent soft-knee peak control (`TP <= -2.1 dBTP` post-Vorbis), encoded via `oggenc -q 6` (`44.1 kHz` Stereo Ogg Vorbis q6) with exact `LOOPSTART=0`, `LOOPLENGTH=882000`, `TITLE`, `ARTIST`, and `LICENSE` Vorbis tags.
- The other **6 BGS loops** (`Glassfall Bleed`, `Lava - Ashkaar`, `Machinery - Zenith`, `Rain`, `Saltmere Harbor`, `Wind - Isenmar`) already pass every spec cleanly and were left untouched (zero unnecessary re-encode).

### Before vs. After Table — All 9 BGS Loops

| BGS File | State | Samples (Dur) | Loop Tags | LUFS | TP (dBTP) | Sample Pk | Wrap Jump | 1s Start → End (Δ1s) | Δ0.5s | Δ0.1s | Status |
|---|---|---:|---|---:|---:|---:|---:|---|---:|---:|---|
| `Drip - Nadir.ogg` | Before (Repo Dec 6) | 639450 (14.500s) | `0/639450` | -20.60 | -2.40 | -2.63 | 0.00909 | -28.00 → -27.57 (0.43 dB) | 0.10 | 0.56 | FAIL (dur/LUFS) |
| **`Drip - Nadir.ogg`** | **After (v5.1 PF-33)** | **882000 (20.000s)** | **`0/882000`** | **-19.50** | **-2.10** | **-4.32** | **0.00071** | **-24.66 → -24.19 (0.47 dB)** | **0.59** | **0.05** | **PASS (fixed)** |
| `Glassfall Bleed.ogg` | Repo (Unchanged) | 882000 (20.000s) | `0/882000` | -19.50 | -6.80 | -6.80 | 0.00553 | -20.39 → -22.65 (2.26 dB) | 1.00 | 0.05 | PASS (keep) |
| `Gossamer Deepwood.ogg` | Before (Repo Dec 6) | 771750 (17.500s) | `0/771750` | -20.80 | -2.20 | -2.20 | 0.00258 | -18.19 → -17.02 (1.17 dB) | 0.08 | 0.87 | FAIL (dur/LUFS) |
| **`Gossamer Deepwood.ogg`** | **After (v5.1 PF-33)** | **882000 (20.000s)** | **`0/882000`** | **-19.60** | **-3.00** | **-2.98** | **0.00323** | **-21.12 → -21.13 (0.01 dB)** | **0.21** | **1.31** | **PASS (fixed)** |
| `Lava - Ashkaar.ogg` | Repo (Unchanged) | 882000 (20.000s) | `0/882000` | -19.40 | -2.40 | -2.41 | 0.00596 | -19.82 → -20.59 (0.77 dB) | 1.83 | 2.49 | PASS (keep) |
| `Machinery - Zenith.ogg` | Repo (Unchanged) | 882000 (20.000s) | `0/882000` | -19.60 | -6.70 | -6.69 | 0.00100 | -20.06 → -20.24 (0.17 dB) | 0.23 | 2.39 | PASS (keep) |
| `Rain.ogg` | Repo (Unchanged) | 882000 (20.000s) | `0/882000` | -19.70 | -5.10 | -5.49 | 0.02599 | -22.75 → -23.24 (0.49 dB) | 0.66 | 0.27 | PASS (keep) |
| `Saltmere Harbor.ogg` | Repo (Unchanged) | 882000 (20.000s) | `0/882000` | -19.60 | -7.60 | -7.59 | 0.01190 | -22.18 → -22.38 (0.20 dB) | 0.04 | 0.28 | PASS (keep) |
| `War - Distant Battle.ogg` | Before (Repo Dec 6) | 771750 (17.500s) | `0/771750` | -19.80 | -2.10 | -2.09 | 0.00946 | -22.60 → -22.29 (0.31 dB) | 0.29 | 0.13 | FAIL (dur/LUFS) |
| **`War - Distant Battle.ogg`** | **After (v5.1 PF-33)** | **882000 (20.000s)** | **`0/882000`** | **-19.60** | **-3.00** | **-3.05** | **0.00333** | **-20.44 → -20.51 (0.07 dB)** | **0.18** | **1.62** | **PASS (fixed)** |
| `Wind - Isenmar.ogg` | Repo (Unchanged) | 882000 (20.000s) | `0/882000` | -19.60 | -5.80 | -5.81 | 0.01474 | -22.55 → -21.92 (0.63 dB) | 0.48 | 1.62 | PASS (keep) |

*(Reference: the original `2026-11-24` v5 `Drip - Nadir.ogg` had `-29.87 → -18.19 dB` [`Δ1s = 11.68 dB`], `TP = -1.70 dBTP`; `Gossamer Deepwood.ogg` had `-22.08 → -25.37 dB` [`Δ1s = 3.29 dB`], `TP = -1.90 dBTP`; `War - Distant Battle.ogg` had `Δ1s = 2.11 dB`, `Δ0.1s = 3.36 dB`, `TP = -2.00 dBTP`. All three v5.1 outputs also verified clean at the rotated internal old-seam point: `100ms` internal step `1.22–1.52 dB`.)*

### 1-Second RMS Profiles (20 s) — 3 Re-Mastered BGS Loops
- **`Drip - Nadir.ogg`** (rotated from v5 `t = 12.10s`, internal old-seam `100ms` Δ = `1.48 dB`):
  `[-24.66, -23.6, -27.68, -23.58, -27.21, -26.87, -18.64, -22.05, -28.42, -20.72, -19.76, -28.53, -27.17, -23.53, -22.41, -23.91, -19.77, -20.97, -22.02, -24.19]`
- **`Gossamer Deepwood.ogg`** (rotated from v5 `t = 2.27s`, internal old-seam `100ms` Δ = `1.52 dB`):
  `[-21.12, -16.0, -19.43, -15.69, -16.44, -16.27, -19.95, -15.51, -16.53, -19.86, -23.74, -21.84, -21.33, -24.02, -25.65, -26.52, -27.29, -22.99, -22.45, -21.13]`
- **`War - Distant Battle.ogg`** (rotated from v5 `t = 12.22s`, internal old-seam `100ms` Δ = `1.22 dB`):
  `[-20.44, -20.92, -23.56, -17.71, -21.93, -22.69, -21.82, -22.77, -23.23, -16.73, -22.01, -22.01, -22.16, -22.38, -19.67, -22.46, -22.16, -22.75, -23.49, -20.51]`

---

## 2. BGS Source Licence Audit (`XC707075` & All 15 Field Sources)

- **xeno-canto `XC707075` (*European Herring Gull — Larus argentatus*, in `Saltmere Harbor.ogg`):** **VERIFIED `CC0 1.0 Universal` (Public Domain Dedication)** by **Sonothèque ADVL** (`https://xeno-canto.org/707075`, mirrored on Wikimedia Commons as `File:XC707075 - European Herring Gull - Larus argentatus.mp3`).
  - Corroborated via `sgvr.space/credits/` (`Sonothèque ADVL · European Herring Gull (XC707075) · CC0 1.0`), Birdfact (`Sonothèque ADVL` xeno-canto `CC0 1.0` releases), multiple independent attribution credits, and Wikimedia Commons' strict ban on `CC BY-NC` / `CC BY-NC-SA` uploads.
  - **Result:** NOT `CC BY-NC-SA` — 100% CC0 clean.
- **Wikimedia Commons `pdsounds.org` recordings (5 files):** Directly browsed and confirmed **Public Domain** on Wikimedia Commons (`File:Rain (1).ogg` by `ezwa`, `File:Rain against the window.ogg` by `cori` / Cori Samuel, `File:Rain and thunder (1).ogg` by `ezwa`, `File:Steam engine.ogg` by `aradlaw` / Dave Lawrence, `File:Gentle breeze and birds singing.ogg` by `ezwa`).
- **Wikimedia Commons `File:Ocean Waves on a Tropical Beach.ogg`:** Confirmed **CC0 1.0** by **Jarrod Stanley (J.D. Savanyu)** (`sightreader.app/copyright` + independent credits).
- **OpenGameArt CC0 sources:** 8 stems corroborated with exact author & URL (**Ogrebane** `rain-gutter-loop`, **gmason** `underwater-or-space-engine-rumble`, **Independent.nu / qubodup** `Dripping water loop / atmosbasement.flac`, **JaggedStone** `loopable-dungeon-ambience`, **Luke.RUSTLTD** `wind1`, **PagDev** `fireplace-sound-loop`, **NenadSimic** `muffled-distant-explosion`, **Thimras** `battle-at-sea`), all **CC0 1.0**. Two remaining OpenGameArt stems (`Generator (loop)` and companion `wind2.wav`) were declared CC0 1.0 in the v5 build proposal; their exact OpenGameArt uploader handles were not directly crawlable from this sandbox and are flagged transparently in `credits_bgs_patch.md`.
- **Drafted `docs/CREDITS.md` patch:** Saved to `scratch/pf33_audio/credits_bgs_patch.md` (replaces the outdated "8 Character Voice Blips, and 3 re-looped BGS ambiences" line with the complete 9-loop Field-Audio BGS provenance table, updated 36-blip / 37-custom-SE / 25-anime-SE inventory, and optional scrolling-roll courtesy line).

---

## 3. SFX Audit & Loudness-Tier Mastering (`audio/gemini_cc0/SE/` & `SE/Anim/`)

### Critical Architecture Finding (Why We Aligned to Claude's Exact Locked Scale)
Auditing all **98 `.ogg` files** in `audio/gemini_cc0/SE/` revealed four distinct cohorts:
1. **25 Iconic Anime SFX (`PF_SFX_*.ogg`)** — **ALREADY MASTERED** via `tools/audio/master_anime_sfx_pack.py` to **Claude's exact v12/v13 specification (`REVIEW.md:1250–1252` & `cutscenes_dialogue_audio.md:27`)**:
   - **Tier 3 (Heavy Impacts / Explosions / Beams):** `-15.0 LUFS` (`-16` to `-14`, measured `-15.2` to `-15.0`)
   - **Tier 2 (Mid Actions / Blades / Auras / Time Warps):** `-19.0 LUFS` (`-20` to `-18`, measured `-19.2` to `-19.0`)
   - **Tier 1 (Subtle Cues / Eye-Flashes / Clicks / Stingers):** `-23.0 LUFS` (`-24` to `-22`, measured `-23.2` to `-23.0`; 138 ms `DetonateClick` active RMS `-19.7 dB`)
   - All `TP <= -2.5 dBTP`. **Left untouched** (zero redundant lossy re-encoding!).
2. **36 Character Voice Blips (`Voice - *.ogg`, `53–91 ms`)** — **ALREADY BALANCED & APPROVED (`REVIEW.md:102`)**:
   - All `44.1 kHz` Stereo, active RMS `-20.29` to `-18.10 dBFS` (`2.19 dB` tight spread), `volumedetect` mean `-21.5` to `-19.0 dB`, `TP` `-11.9` to `-5.7 dBTP` (EBU R128 returns `-70.0 LUFS` solely due to `< 400 ms` gating). **Left untouched.**
3. **37 Custom / Move-Anim / v4.3 SEs (`SE/*.ogg` & `SE/Anim/*.ogg`)** — **UNBALANCED & CONTAINING REAL DEFECTS:**
   - Severe tier inversions: `Anim/Ice7.ogg` blared at **`-9.7 LUFS`**, `Anim/Flash3.ogg` at `-13.0`, `Anim/Heal4.ogg` at `-13.5`, `Chapter Card Prismatic Wipe.ogg` at `-13.8`, `Ring Glass Harmonic.ogg` at `-13.9`, and `Ace Eye-Flash Zing.ogg` at `-14.5`, while heavy impacts like `Anim/ZPower.ogg` (`-19.5`), `Beam break.ogg` (`-17.6`), `Drop_Heavy.ogg` (`-17.5`), `Field Shatter.ogg` (`-17.1`), `Explosion1.ogg` (`-16.7`), `Boss Shield Break.ogg` (`-16.4`), and `PF_Mask_Crack.ogg` (`-27.3`, nearly inaudible!) sat far quieter.
   - Hot True Peaks violating `<= -1.0 dBTP` / `<= -2.0 dBTP`: `Boss Shield Break.ogg` (**`-0.4 dBTP`**), `VS Cutin Lightning.ogg` (**`-0.7 dBTP`**), `PF_K5_Memory_Fracture.ogg` (`-1.0 dBTP`), `Directorate Rifle Crack.ogg` (`-1.1 dBTP`), `Glass Shatter Burst.ogg` (`-1.1 dBTP`), `Beam break.ogg` (`-1.2 dBTP`), `Beam fire.ogg` (`-1.3 dBTP`), `Mirror Crack.ogg` (`-1.5 dBTP`), `Ace Eye-Flash Zing.ogg` (`-1.5 dBTP`), `Impact Hitstop Boom.ogg` (`-1.6 dBTP`), `Field Shatter.ogg` (`-1.7 dBTP`).
   - Format violation: `PF_K5_Memory_Fracture.ogg` was **Mono (`1 ch`)** instead of `44.1 kHz Stereo`.

**Unifying ALL 37 custom/v4.3 SEs onto Claude's locked `-15 / -19 / -23 LUFS` (`TP <= -2.0 dBTP`) tier system** makes the entire 98-file `SE/` library 100% cohesive against `-14.0 LUFS` BGM and `-19.5 LUFS` BGS without re-encoding the 61 already-compliant files! Processing used `4×` oversampled (`176.4 kHz`) lookahead true-peak limiting (`ffmpeg alimiter`, `attack=1.5ms`, `release=35ms`) followed by `oggenc -q 6` (`44.1 kHz` Stereo) to preserve crisp transient punch with zero brickwalling or Nyquist clipping.

### Before vs. After Table — 37 Re-Mastered SE Files (`scratch/pf33_audio/SE/`)

| SE File | Tier | Target LUFS | Ch | Dur | Before LUFS → After LUFS | Before TP → After TP | Gain | Notes |
|---|---|---:|---|---:|---|---|---:|---|
| `Anim/Ice7.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 1.15s | -9.7 → **-15.2** | -3.4 → **-8.1** dBTP | -5.3 dB | Blizzard gale move SE (was -9.7 LUFS, way too hot) |
| `Anim/ZPower.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 1.65s | -19.5 → **-15.2** | -2.5 → **-2.1** dBTP | +5.7 dB | Z-Power unleash surge (was -19.5 LUFS, too quiet) |
| `Beam break.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 2.38s | -17.6 → **-15.2** | -1.2 → **-2.2** dBTP | +6.7 dB | Beam clash break detonation (was -17.6 LUFS / -1.2 dBTP) |
| `Beam clash.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 1.80s | -13.1 → **-15.0** | -4.2 → **-6.0** dBTP | -1.9 dB | Twin-beam clash climax (was -13.1 LUFS) |
| `Beam fire.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 1.45s | -13.6 → **-15.1** | -1.3 → **-2.8** dBTP | -1.4 dB | Legendary beam fire (was -13.6 LUFS / -1.3 dBTP) |
| `Boss Shield Break.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 1.60s | -16.4 → **-15.2** | -0.4 → **-2.3** dBTP | +2.3 dB | Multi-bar boss shield shatter (was -16.4 LUFS / -0.4 dBTP hot!) |
| `Directorate Rifle Crack.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 0.68s | -14.5 → **-15.2** | -1.1 → **-2.2** dBTP | +0.8 dB | Ch16 gunshot climax (was -14.5 LUFS / -1.1 dBTP hot!) |
| `Drop_Heavy.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 0.70s | -17.5 → **-15.1** | -3.6 → **-2.3** dBTP | +2.8 dB | Heavy Slam seismic impact (was -17.5 LUFS) |
| `Explosion1.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 1.35s | -16.7 → **-15.2** | -2.8 → **-2.2** dBTP | +1.7 dB | Misty Explosion detonation (was -16.7 LUFS) |
| `Field Shatter.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 1.69s | -17.1 → **-15.1** | -1.7 → **-2.2** dBTP | +2.1 dB | Battlefield collapse shatter (was -17.1 LUFS / -1.7 dBTP) |
| `Glass Shatter Burst.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 1.35s | -16.2 → **-15.1** | -1.1 → **-2.3** dBTP | +1.9 dB | Major glass explosion burst (was -16.2 LUFS / -1.1 dBTP) |
| `Impact Hitstop Boom.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 0.85s | -13.5 → **-14.9** | -1.6 → **-2.8** dBTP | -1.5 dB | Heavy hitstop sub-bass boom (was -13.5 LUFS / -1.6 dBTP) |
| `PF_K5_Memory_Fracture.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 1→2 | 0.48s | -13.8 → **-14.9** | -1.0 → **-5.2** dBTP | -4.2 dB | Memory timeline fracture (was MONO 1ch, -13.8 LUFS / -1.0 dBTP) |
| `VS Cutin Lightning.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 1.10s | -13.8 → **-15.1** | -0.7 → **-2.2** dBTP | -1.2 dB | B2W2 VS cut-in lightning slam (was -13.8 LUFS / -0.7 dBTP hot!) |
| `Void Eat Bass Implosion.ogg` | T3 (Heavy Impact/Climax) | -15.0 | 2 | 1.90s | -13.6 → **-15.0** | -2.2 → **-3.6** dBTP | -1.4 dB | Dark void implosion climax (was -13.6 LUFS) |
| `Anim/Flash.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 0.65s | -14.6 → **-19.1** | -3.0 → **-7.8** dBTP | -4.4 dB | Electric discharge move SE (was -14.6 LUFS) |
| `Anim/Flash3.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 0.85s | -13.0 → **-19.0** | -5.8 → **-11.5** dBTP | -6.0 dB | Rising electrostatic charge move SE (was -13.0 LUFS) |
| `Anim/Heal4.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 0.95s | -13.5 → **-19.0** | -6.3 → **-11.5** dBTP | -5.5 dB | Energy Ball / Mist Ball / Pollen Puff move SE (was -13.5 LUFS) |
| `Beam charge.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 1.98s | -13.9 → **-19.0** | -4.0 → **-9.0** dBTP | -5.1 dB | Beam charge build-up before Beam fire (was -13.9 LUFS) |
| `Crowd cheer.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 2.54s | -15.4 → **-19.1** | -5.4 → **-8.7** dBTP | -3.6 dB | Arena/quay crowd cheer (was -15.4 LUFS) |
| `Crowd gasp.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 0.95s | -14.2 → **-19.0** | -3.7 → **-8.4** dBTP | -4.5 dB | Arena crowd gasp reaction (was -14.2 LUFS) |
| `Ferry Foghorn.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 2.80s | -14.0 → **-19.0** | -3.0 → **-7.9** dBTP | -5.0 dB | Harbor ferry foghorn cue (was -14.0 LUFS) |
| `Glass Quench.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 1.90s | -14.0 → **-19.0** | -5.9 → **-10.8** dBTP | -5.0 dB | Glass Dunes field quench transition (was -14.0 LUFS) |
| `Glitch Tear Static.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 0.75s | -13.6 → **-19.1** | -4.8 → **-10.1** dBTP | -5.4 dB | Bleed/Ruin static glitch tear (was -13.6 LUFS) |
| `Mirror Crack.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 0.65s | -18.5 → **-19.2** | -1.5 → **-2.4** dBTP | -0.5 dB | Sharp crystalline crack (was -18.5 LUFS / -1.5 dBTP hot) |
| `PF_Badge_Chord_18.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 3.60s | -16.0 → **-19.0** | -2.6 → **-5.5** dBTP | -3.0 dB | 18-badge Lydian glass-harp chord (was -16.0 LUFS) |
| `PF_Bell_Break.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 2.10s | -21.4 → **-19.1** | -2.8 → **-2.6** dBTP | +2.4 dB | Crystalline bell shatter (was -21.4 LUFS, too quiet) |
| `PF_Eclipse_Blind.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 0.75s | -13.8 → **-19.0** | -3.7 → **-9.0** dBTP | -5.2 dB | Eclipse blinding light ring (was -13.8 LUFS) |
| `PF_Foundry_Bell.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 3.20s | -16.0 → **-19.0** | -2.4 → **-5.3** dBTP | -3.0 dB | Bronze foundry bell toll (was -16.0 LUFS) |
| `PF_Mask_Crack.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 1.45s | -27.3 → **-20.1** | -3.6 → **-2.3** dBTP | +11.0 dB | Porcelain mask fracture (was -27.3 LUFS, nearly silent!) |
| `Prism Arena Swell.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 2.35s | -14.0 → **-19.0** | -4.4 → **-9.3** dBTP | -5.0 dB | Plates turning arena swell (was -14.0 LUFS) |
| `clap.ogg` | T2 (Standard Action/Foley) | -19.0 | 2 | 0.46s | -16.4 → **-19.2** | -4.3 → **-7.0** dBTP | -2.6 dB | Encouraging twin hand-clap move SE (was -16.4 LUFS) |
| `Ace Eye-Flash Zing.ogg` | T1 (Subtle/UI/Chime) | -23.0 | 2 | 0.70s | -14.5 → **-23.1** | -1.5 → **-10.2** dBTP | -8.5 dB | Quick eye-flash zing matching PF_SFX_EyeLockFlash (was -14.5 LUFS / -1.5 dBTP) |
| `Chapter Card Prismatic Wipe.ogg` | T1 (Subtle/UI/Chime) | -23.0 | 2 | 2.40s | -13.8 → **-23.1** | -2.8 → **-12.1** dBTP | -9.2 dB | Chapter opening card wipe chime over silent fade (was -13.8 LUFS) |
| `Heartbeat Sub-Pulse.ogg` | T1 (Subtle/UI/Chime) | -23.0 | 2 | 0.95s | -15.3 → **-23.0** | -2.1 → **-9.8** dBTP | -7.7 dB | Subtle tension heartbeat pulse (was -15.3 LUFS) |
| `PF_Eclipse_Toll.ogg` | T1 (Subtle/UI/Chime) | -23.0 | 2 | 0.65s | -17.8 → **-22.9** | -6.7 → **-11.8** dBTP | -5.2 dB | Turn-end Black Sun toll pulse in doubles (was -17.8 LUFS) |
| `Ring Glass Harmonic.ogg` | T1 (Subtle/UI/Chime) | -23.0 | 2 | 3.40s | -13.9 → **-23.0** | -2.7 → **-11.9** dBTP | -9.1 dB | Delicate ring harmonic chime in dialogue scenes (was -13.9 LUFS) |

*(Note on `PF_Mask_Crack.ogg`: intentionally capped at `+11.0 dB` gain so its razor-sharp porcelain crack transient is NOT brickwall-crushed; raised `+7.2 LU` from `-27.3` to `-20.1 LUFS` at `-2.3 dBTP` — cleanly audible while keeping organic crack dynamics.)*

### Already-Compliant SE Files Left Untouched (61 / 98 Files)

| Cohort | Count | Format | Measured Loudness / RMS | Measured TP Range | Action |
|---|---:|---|---|---|---|
| `PF_SFX_*` Tier 3 Heavy (`FireForce_*`, `BlackFlash`, `CeroBeam`, `TitanLightning`, `VoidErase`) | 7 | 44.1 kHz 2ch | `-15.2` to `-15.0 LUFS` | `-5.8` to `-2.5 dBTP` | Keep (PASS) |
| `PF_SFX_*` Tier 2 Mid (`ArmorHarden`, `AuraBurst`, `FlashStep_Sonido`, `MudaMuda`, `OraOra`, `SpaceScrape`, `StandSummon`, `SwordParry`, `SwordUnsheathe`, `TimeResume`, `TimeSkip`, `TimeStop`, `WillpowerWave`) | 13 | 44.1 kHz 2ch | `-19.2` to `-19.0 LUFS` | `-14.6` to `-2.7 dBTP` | Keep (PASS) |
| `PF_SFX_*` Tier 1 Subtle (`EyeLockFlash`, `InstantTransmission`, `PrecogFlash`, `UltraStinger`, 138 ms `DetonateClick`) | 5 | 44.1 kHz 2ch | `-23.2` to `-23.0 LUFS` (`DetonateClick` actRMS `-19.7 dB`) | `-17.4` to `-6.8 dBTP` | Keep (PASS) |
| `Voice - *.ogg` Character Speech Blips (`53–91 ms`) | 36 | 44.1 kHz 2ch | actRMS `-20.3` to `-18.1 dB` (mean `-21.5` to `-19.0 dB`) | `-11.9` to `-5.7 dBTP` | Keep (PASS) |

---

## 4. `Battle - Kestrel.ogg` Loop-Tag & Fade Audit (`TODO_QUOTA.md:120`)

- **Status:** **EXISTS AND ALREADY FIXED** (the `TODO_QUOTA.md:120` item from v13 is resolved in the current repo!).
- **Active Rev 2.1 Usage:** Still live in-game — `plugins/Prismfall Core/031_AudioCues.rb:65` maps `"Battle - Reid" => "Battle - Kestrel"` (Rival Reid's battle theme).
- **Measured Specs (`audio/gemini_cc0/BGM/Battle - Kestrel.ogg`):**
  - Format: `44100 Hz`, `2 ch` Stereo Ogg Vorbis, `9,528,928` samples (`216.075 s` — cleanly trimmed before the old 237–245 s fade-out).
  - Vorbis Loop Tags: `LOOPSTART=3512760` (`79.654 s`), `LOOPLENGTH=6016168` (`136.421 s`; `LOOPSTART + LOOPLENGTH = 9,528,928 == EOF`).
  - Loudness: **`-13.50 LUFS`**, `LRA = 2.10 LU`, **`TP = -3.00 dBTP`**.
  - Loop Seam Integrity: `wrap_jump = 0.02076` (smaller than the natural adjacent transition `nat_jump = 0.02563` at `LS-1 → LS`, and `0.31×` of local `p95 = 0.06678`), tail 1s RMS (`-14.97 dB`) vs loop-start 1s RMS (`-15.29 dB`) = **`0.32 dB` match** (zero fade-out).
- **Action Required:** None on the audio file; `TODO_QUOTA.md:120` can mark the Kestrel loop-tag note resolved.

---

## 5. Output Manifest (`scratch/pf33_audio/`)

- `BGS/` — 3 re-mastered `20.000 s` (`882,000` sample) Ogg Vorbis q6 loops (`Drip - Nadir.ogg`, `Gossamer Deepwood.ogg`, `War - Distant Battle.ogg`)
- `SE/` (including `SE/Anim/`) — 37 tier-mastered `44.1 kHz` Stereo Ogg Vorbis q6 files
- `credits_bgs_patch.md` — verified drop-in replacement block for `docs/CREDITS.md`
- `PF33_AUDIO_REPORT.md` — this report
- Scripts & raw data: `audit_all.py`, `remaster_bgs.py`, `remaster_se.py`, `verify_outputs.py`, `audit_before.json`, `bgs_after.json`, `se_after.json`

### Independent Tool Cross-Check (`tools/audio/master_track.py --audit`)
- `scratch/pf33_audio/BGS/` passed `master_track.py --audit` (`3/3` loop-tagged `0/882000`, `44100 Hz`, `20.0 s`):
  - `Drip - Nadir.ogg`: `-19.62 LUFS`, `-2.10 dBTP`
  - `Gossamer Deepwood.ogg`: `-19.74 LUFS`, `-2.98 dBTP`
  - `War - Distant Battle.ogg`: `-19.70 LUFS`, `-3.05 dBTP`
  - Loudness spread: `0.1 dB` (all inside `-19.5 ± 0.3 LUFS` and `<= -2.0 dBTP`).

### Drop-In Installation Commands (for Orchestrator / Claude — owns `audio/gemini_cc0/`)
```bash
# 1. Copy 3 re-mastered 20s BGS loops
cp scratch/pf33_audio/BGS/*.ogg audio/gemini_cc0/BGS/
# 2. Copy 37 tier-mastered SE files (preserving Anim/ subdirectory)
cp -r scratch/pf33_audio/SE/* audio/gemini_cc0/SE/
# 3. Re-install into engine & verify
python3 audio/install_audio.py --force <game_dir>
```

---

## 6. Discovered Work / Improvements
1. **`ME` / `BGM` True-Peak Outliers (`audio/gemini_cc0/`):** Running `tools/audio/master_track.py --audit` across the rest of the library surfaced two tracks exceeding the `-2.0 dBTP` ceiling: `ME/Festival highlight result.ogg` (`-13.52 LUFS`, **`-1.57 dBTP`**) and `BGM/Mood - Kestrel Dawn.ogg` (`-16.29 LUFS`, **`-1.77 dBTP`**). Both could be trimmed cleanly below `-2.0 dBTP` in a tiny follow-up pass.
2. **Stale Audio Manifest & Quota Metadata:** `audio/manifest.tsv` rows 74–82 still label the 9 BGS loops as `(Gemini CC0 v4.3)` instead of v5/v5.1 field recordings, row 175 still lists outdated stats (`-13.6 LUFS / -4.2 dBTP`, missing loop-tag status) for `Battle - Kestrel.ogg`, and `TODO_QUOTA.md:120` still lists `Battle - Kestrel.ogg` fade-out/missing loop tags as open even though the repo file is already trimmed and seamlessly loop-tagged (`LOOPSTART=3512760`, `LOOPLENGTH=6016168`).
3. **Remaining `Core 050_SoundFallbacks.rb` Stock-SE Aliases (41 of 45):** Out of 45 entries in `plugins/Prismfall Core/050_SoundFallbacks.rb`, 4 (`PF_Foundry_Bell`, `PF_Bell_Break`, `PF_Mask_Crack`, `PF_Badge_Chord_18`) already have native custom `.ogg` files in `audio/gemini_cc0/SE/`, while 41 map/move/cutscene SEs still fall back to stock Essentials sounds (e.g., `Heal`, `Potion`, `Anim/Barrier`, `Phone`, `Anim/Darkness4`). Note: Kanban `PF-33` mentions auditing `Core 050_SoundFallbacks` as optional custom-SE follow-up work.


