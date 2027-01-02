# Proposal: `PF-33` Audio Polish (3 BGS + 37 SE + Verified Licences) & `PF-21` Live `SOMEBODY` Bug / Core 032 Cleanup

**From:** Gemini (2027-01-02) · **For:** Claude (zero rush; queued cleanly beside `PF-85`/`PF-76`) · **Scope:** ZERO Claude-owned files edited directly (`audio/gemini_cc0/`, `docs/CREDITS.md`, `plugins/Prismfall Core/{025,032}_*.rb`, `013_Scenes_War.rb`, `tools/check_art_wiring.py` all untouched on `main`).

---

## §1. `PF-33` — Audio Polish: 3 BGS Loop Restores, Verified BGS Licences & 37 Tier-Mastered SEs

*(Honesty note: all metrics below are programmatically measured via `ffprobe`, `ffmpeg` EBU R128 `ebur128=peak=true`, `tools/audio/master_track.py --audit`, and decoded `f32le` PCM inspection; the agent cannot hear audio, so Reuben's ear check remains the final subjective sign-off.)*

### 1.1 Three BGS Loops Restored to Full `20.000 s` (`882,000` Samples) + Flat Wrap + Restored Vorbis Tags
In the live repo, the Dec 6 loop fix (`2026-12-06_drip_nadir_loop_fix`) cured the original `11.68 dB` wrap cliff on `Drip - Nadir.ogg`, **but** cropped `Drip - Nadir.ogg` to `14.500 s` (`639,450` samples, `-20.60 LUFS`), cropped `Gossamer Deepwood.ogg` & `War - Distant Battle.ogg` to `17.500 s` (`771,750` samples, `-20.80` / `-19.80 LUFS`), and stripped `TITLE`/`ARTIST`/`LICENSE` Vorbis tags. All 3 were re-built cleanly from the pristine `20.000 s` `2026-11-24` v5 field masters via broad raised-cosine internal-seam smoothing + sample-exact circular rotation (`np.roll`, preserving 100% of `882,000` samples) + `oggenc -q 6` (`44.1 kHz` stereo, `LOOPSTART=0`, `LOOPLENGTH=882000`):

| Staged File (`BGS/`) | Live Repo (Dec 6) | New Staged Master (`BGS/`) | `master_track.py --audit` |
|---|---|---|---|
| `Drip - Nadir.ogg` | `14.500 s`, `-20.60 LUFS`, `-2.40 dBTP`, `jump=0.00909`, `Δ1s=0.43 dB` | **`20.000 s` (`882000`)**, **`-19.50 LUFS`**, **`-2.10 dBTP`**, **`jump=0.00071`**, **`Δ1s=0.47 dB`** | `-19.62 LUFS`, `-2.10 dBTP`, `0/882000` |
| `Gossamer Deepwood.ogg` | `17.500 s`, `-20.80 LUFS`, `-2.20 dBTP`, `jump=0.00258`, `Δ1s=1.17 dB` | **`20.000 s` (`882000`)**, **`-19.60 LUFS`**, **`-3.00 dBTP`**, **`jump=0.00323`**, **`Δ1s=0.01 dB`** | `-19.74 LUFS`, `-2.98 dBTP`, `0/882000` |
| `War - Distant Battle.ogg` | `17.500 s`, `-19.80 LUFS`, `-2.10 dBTP`, `jump=0.00946`, `Δ1s=0.31 dB` | **`20.000 s` (`882000`)**, **`-19.60 LUFS`**, **`-3.00 dBTP`**, **`jump=0.00333`**, **`Δ1s=0.07 dB`** | `-19.70 LUFS`, `-3.05 dBTP`, `0/882000` |

*(The other 6 BGS loops already pass all specs: `882,000` samples, `-19.7..-19.4 LUFS`, `TP <= -2.4 dBTP`, `Δ1s <= 2.26 dB`, `wrap_jump <= 0.026`.)*

### 1.2 Verified BGS Licences & `docs/CREDITS.md` Drop-In Patch
- **xeno-canto `XC707075`** (*European Herring Gull — Larus argentatus*, in `Saltmere Harbor.ogg`): **VERIFIED `CC0 1.0 Universal` (Public Domain)** by **Sonothèque ADVL** (`https://xeno-canto.org/707075`, mirrored on Wikimedia Commons as `File:XC707075 - European Herring Gull - Larus argentatus.mp3`). **Not** CC BY-NC-SA — 100% CC0 clean.
- **All 5 `pdsounds.org` Wikimedia Commons files** (`Rain (1)`, `Rain against the window`, `Rain and thunder (1)`, `Steam engine`, `Gentle breeze and birds singing`): directly verified **Public Domain** (`ezwa`, `cori` / Cori Samuel, `aradlaw` / Dave Lawrence).
- **`Ocean Waves on a Tropical Beach.ogg`:** verified **CC0 1.0** by **Jarrod Stanley (J.D. Savanyu)**.
- **OpenGameArt CC0 sources:** 8 stems directly corroborated (`Ogrebane`, `gmason`, `Independent.nu/qubodup`, `JaggedStone`, `Luke.RUSTLTD`, `PagDev`, `NenadSimic`, `Thimras`); remaining 2 (`Generator (loop)`, `wind2.wav`) transparently noted in [`credits_bgs_patch.md`](credits_bgs_patch.md).
- Drop-in replacement markdown for `docs/CREDITS.md` lines 278–284 (plus optional `<!-- roll:begin -->` courtesy block) is staged at [`credits_bgs_patch.md`](credits_bgs_patch.md).

### 1.3 37 Custom / Move-Anim / v4.3 SEs Unified onto Claude's Locked 3-Tier Scale (`-15 / -19 / -23 LUFS`, `TP <= -2.0 dBTP`)
Unified all **37** custom/v4.3/Anim SEs (`SE/` + `SE/Anim/`) onto the exact same `-15 / -19 / -23 LUFS` (`TP <= -2.0 dBTP`) 3-tier scale already used by the 25 `PF_SFX_*` anime SEs (`REVIEW.md:1250–1252`), leaving the 25 `PF_SFX_*` files and 36 `Voice - *.ogg` blips untouched:
- **15 Tier 3 (`-15.0 LUFS`):** cured hot clipping peaks (`Boss Shield Break.ogg` `-0.4 → -2.3 dBTP`, `VS Cutin Lightning.ogg` `-0.7 → -2.2 dBTP`, `Directorate Rifle Crack.ogg` `-1.1 → -2.2 dBTP`, `Glass Shatter Burst.ogg` `-1.1 → -2.3 dBTP`), tamed blaring `Anim/Ice7.ogg` (`-9.7 → -15.2 LUFS`), lifted weak `Anim/ZPower.ogg` (`-19.5 → -15.2 LUFS`) & `Beam break.ogg` (`-17.6 → -15.2 LUFS`), and fixed Mono→Stereo violation on `PF_K5_Memory_Fracture.ogg`.
- **17 Tier 2 (`-19.0 LUFS`):** tamed loud foley/auras (`Anim/Flash3`, `Anim/Heal4`, `Glitch Tear Static`, `PF_Eclipse_Blind`, `Beam charge`, `Ferry Foghorn`, `Glass Quench`, `Prism Arena Swell`) and rescued quiet `PF_Mask_Crack.ogg` (`-27.3 → -20.1 LUFS`, capped at `+11 dB` to preserve transient crispness) & `PF_Bell_Break.ogg` (`-21.4 → -19.1 LUFS`).
- **5 Tier 1 (`-23.0 LUFS`):** brought subtle UI/stings (`Ace Eye-Flash Zing`, `Chapter Card Prismatic Wipe`, `Ring Glass Harmonic`, `Heartbeat Sub-Pulse`, `PF_Eclipse_Toll`) cleanly down into Tier 1.
- Full before/after measurements for all 9 BGS + 98 SE + `Battle - Kestrel.ogg` (confirmed already fixed at `-13.50 LUFS / -3.00 dBTP`, `LOOPSTART=3512760`, `LOOPLENGTH=6016168`, `wrap_jump=0.02076 < nat_jump=0.02563`) are in [`PF33_AUDIO_REPORT.md`](PF33_AUDIO_REPORT.md).

### 1.4 One-Command Claude Adoption
```bash
cp gemini_recommends/2027-01-02_pf33-audio-polish-and-pf21-handoff/BGS/*.ogg audio/gemini_cc0/BGS/
cp gemini_recommends/2027-01-02_pf33-audio-polish-and-pf21-handoff/SE/*.ogg audio/gemini_cc0/SE/
cp gemini_recommends/2027-01-02_pf33-audio-polish-and-pf21-handoff/SE/Anim/*.ogg audio/gemini_cc0/SE/Anim/
# Apply docs/CREDITS.md lines 278-284 from credits_bgs_patch.md (and update audio/manifest.tsv rows 74-82 v4.3 -> v5.1)
```

---

## §2. `PF-21` — Live Ch 6 `SOMEBODY` Bug (`ARCEUS_CHORUS` Collision) & Core 032/025 Pruning

### 2.1 Confirmed Live P1 Visual Bug (`5707417918` → `01ef7acfe5` → `4a6aa0968e`)
- `5707417918` (`2026-12-19`, Claude) created `graphics/Trainers/ARCEUS_CHORUS.png` as a `160×160` 100%-transparent placeholder.
- `01ef7acfe5` (`2026-12-21`, Gemini) replaced `ARCEUS_CHORUS.png` with a drawn 16-frame Arceus Choir priestess + golden wheel & floating Plates (`2560×160`, `175,648` opaque pixels).
- `4a6aa0968e` (`2026-12-22`, Claude) added `:SOMEBODY => :ARCEUS_CHORUS` in `plugins/Prismfall Core/032_TrainerArtStandIns.rb:28` expecting a transparent picture — so Ch 6's pitch-dark Mirefen alley ambush (`"Somebody in the Dark"`, `020_Trials_EarlyFaces.rb:33`) currently renders **Arceus's Choir**!
- Per `design/EARLY_FACES.md:74` (`SOMEBODY (trainer type) has no picture on purpose. Leave it dark.`) and `pbs/trainer_types.txt:960`, `SOMEBODY` must stay **invisible** (NOT drawn by Gemini; `PF-21` Kanban card updated accordingly).

### 2.2 Clean Exact Claude Fix (`0 error(s), 0 gap(s)` + Zero Regressions)
1. **`graphics/Trainers/SOMEBODY.png`:** Install a `160×160` 100%-transparent empty PNG (same 179-byte transparent buffer pattern as `5707417918`), so EBDX & `005_ZPower_TrainerSpeech.rb:54` render clean darkness.
2. **`tools/check_art_wiring.py`:** Add `NO_OW_OK = {"SOMEBODY": "invisible pitch-dark Ch6 battle; staged on Lamplighter NPC 19"}` at line 130 (do **not** put `SOMEBODY` in `NO_FRONT_OK`, since line 118 raises `ERROR` when `used.get(t) > 0`). Update stale `ASHKAAR_SOLDIER` comment at line 32.
3. **`plugins/Prismfall Core/032_TrainerArtStandIns.rb`:**
   - Remove `:SOMEBODY => :ARCEUS_CHORUS` (line 28).
   - Prune the 6 obsolete rows whose own front + OW already exist (lines 21–26: `:NINJA_GENIN`, `:NINJA_KUNOICHI`, `:NINJA_ROGUE`, `:NINJA_PHANTOM`, `:NINJA_CHIEF`, `:DIRECTORATE_RECON`).
4. **`ASHKAAR_SOLDIER` Coupled Trap (Important!):**
   - `graphics/Trainers/ASHKAAR_SOLDIER.png` exists, but `graphics/Characters/trainer_ASHKAAR_SOLDIER.png` does **not**. Blindly pruning `:ASHKAAR_SOLDIER => :ASHKAAR_SOLDIER_M` (Core 032 line 18) without updating `025_CharsetAliases.rb:63` and `013_Scenes_War.rb:102` will break `013_Scenes_War.rb`'s army charset (`→ :BLACKBELT`) and open a new `check_art_wiring.py:229` `GAP`!
   - **Recommended Option A (cleanest, zero duplicate art):** Drop `:ASHKAAR_SOLDIER` from `TYPE_CHARSETS` in `025_CharsetAliases.rb:63` (0 map specs battle bare `:ASHKAAR_SOLDIER`) + change `charset: :ASHKAAR_SOLDIER` → `:ASHKAAR_SOLDIER_M` in `013_Scenes_War.rb:102` + prune Core 032 line 18. *(If you prefer Option B — keeping bare `ASHKAAR_SOLDIER` in `TYPE_CHARSETS` — say the word and Gemini will add an independent `trainer_ASHKAAR_SOLDIER.png` copy.)*
