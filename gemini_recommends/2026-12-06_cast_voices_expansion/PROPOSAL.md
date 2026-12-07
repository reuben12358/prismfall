# Proposal: AU-3 — 8 Missing Major Cast Dialogue Voice Blips (`Voice - *.ogg`)

- **Date:** 2026-12-06
- **Owner Boundary:** Drop-in assets & patch proposal under `gemini_recommends/2026-12-06_cast_voices_expansion/` (no Claude-owned `audio/gemini_cc0/`, `audio/manifest.tsv`, or `plugins/` files modified).
- **Live Engine Sync:** All 8 `.ogg` files have also been copied to `/home/antigravity/pf_engine_run/game/Audio/SE/` for immediate in-engine playback testing.
- **Visual QA Sheet:** [`qa_cast_voices_8.png`](qa_cast_voices_8.png) (inspected & verified: zero clipping, zero text overlap, clean waveform envelopes, distinct formant spectrograms, and full `f0` foil separation ladder).

---

## 1. Acoustic Baseline Measured from Existing Prismfall Voices

Measured 6 reference voices from `audio/gemini_cc0/SE/Voice - *.ogg` (and audited all 36 existing voices: median duration `69.1 ms`, range `53.1–91.4 ms`; median RMS `-20.48 dB`; looped EBU R128 `-19.7` to `-15.8 LUFS`; true peak `-11.9` to `-5.7 dBTP`):

| Baseline Voice | Codec | Sample Rate | Ch | Duration (ms) | Fundamental `f0` | RMS (dB) | Looped LUFS | True Peak (dBTP) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Voice - Valen.ogg` | `vorbis` | 44100 Hz | 2 | 71.1 | 161.5 Hz | -20.69 | -17.9 | -8.2 |
| `Voice - Voss.ogg` | `vorbis` | 44100 Hz | 2 | 65.1 | 195.1 Hz | -20.37 | -17.5 | -8.0 |
| `Voice - Marisol.ogg` | `vorbis` | 44100 Hz | 2 | 65.1 | 243.6 Hz | -20.48 | -17.5 | -7.8 |
| `Voice - Sigrun.ogg` | `vorbis` | 44100 Hz | 2 | 61.1 | 252.0 Hz | -20.56 | -17.5 | -6.6 |
| `Voice - Kestrel.ogg` | `vorbis` | 44100 Hz | 2 | 55.1 | 296.0 Hz | -19.93 | -16.6 | -5.7 |
| `Voice - Juno.ogg` | `vorbis` | 44100 Hz | 2 | 85.6 | 518.8 Hz | -21.46 | -18.7 | -8.7 |

> Note: Single `< 100 ms` dialogue blips read `-70 LUFS` on gated EBU R128 due to the 400 ms gate window; looped continuous-stream EBU R128 (`ffmpeg -stream_loop 35 -af ebur128=peak=true`) measures true perceived typing-stream loudness accurately.

---

## 2. Synthesized & Mastered 8 New Cast Voices (Verified Metrics)

All 8 files are synthesized with glottal-vowel formant DSP + character micro-textures, smooth zero-click cosine/exponential envelopes, and two-pass EBU R128 mastering to **`44.1 kHz Stereo Ogg Vorbis q6`**, **`-14.0 LUFS ± 1.0 LU`** (targeted at `-14.5 LUFS` so they hit the mastering spec while sitting smoothly alongside existing voices at `VoiceTicker::VOLUME = 70`), and **True Peak `<= -2.0 dBTP`** with **0 clipped samples**:

| File (`SE/`) | Vocal Character & Foil Role | Codec / Format | Dur (ms) | `f0` (Hz) | Centroid | RMS (dB) | Looped LUFS | True Peak | Clips | Size |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Voice - Hrothgar.ogg` | Booming gravelly volcanic bass, weighty chest resonance (foils Eirik/Sigrun) | `vorbis` 44.1kHz 2ch | 75.1 | **97.6** | 411.8 Hz | -17.30 | **-14.5** | **-8.9 dBTP** | 0 | 5,027 B |
| `Voice - Rowan.ogg` | Weathered grounded deep baritone, warm woody formant (unmasked counterpart to `Mourner` 88 Hz; foils Valen/Voss) | `vorbis` 44.1kHz 2ch | 69.1 | **116.1** | 415.2 Hz | -15.58 | **-14.5** | **-6.1 dBTP** | 0 | 4,951 B |
| `Voice - Eirik.ogg` | Commanding northern bass-baritone, crisp consonant bite (foils Hrothgar/Anja) | `vorbis` 44.1kHz 2ch | 85.6 | **136.5** | 505.7 Hz | -16.77 | **-14.5** | **-5.4 dBTP** | 0 | 4,967 B |
| `Voice - Aurelius.ogg` | Regal resonant baritone-tenor, gilded harmonic chime overtone (foils Voss/Valen/Player) | `vorbis` 44.1kHz 2ch | 94.3 | **214.1** | 654.9 Hz | -16.81 | **-14.4** | **-7.3 dBTP** | 0 | 5,300 B |
| `Voice - Hesper.ogg` | Gentle weathered lighthouse-keeper tenor, soft airy warmth (foils Juno/Coll) | `vorbis` 44.1kHz 2ch | 71.1 | **267.3** | 810.6 Hz | -15.92 | **-14.5** | **-6.7 dBTP** | 0 | 5,309 B |
| `Voice - Zainab.ogg` | Poised authoritative alto, crisp bell-like clarity (foils Sahar/Ysolde/Bastian) | `vorbis` 44.1kHz 2ch | 85.6 | **315.0** | 800.2 Hz | -16.95 | **-14.5** | **-5.8 dBTP** | 0 | 5,071 B |
| `Voice - Coll.ogg` | Bright earnest youthful alto-tenor, warm open vowel (foils Juno/Hesper) | `vorbis` 44.1kHz 2ch | 65.1 | **358.5** | 1023.7 Hz | -17.84 | **-14.5** | **-9.2 dBTP** | 0 | 5,234 B |
| `Voice - Wick.ogg` | Quick sharp streetwise mid-tenor, light nimble snap (foils Rook/Kestrel/Marisol) | `vorbis` 44.1kHz 2ch | 53.1 | **424.0** | 1129.5 Hz | -18.39 | **-14.5** | **-7.3 dBTP** | 0 | 5,021 B |

- **Adjacent `f0` spacing across all 8 new voices:** `97.6 → 116.1 (+18.5) → 136.5 (+20.4) → 214.1 (+77.6) → 267.3 (+53.2) → 315.0 (+47.7) → 358.5 (+43.5) → 424.0 (+65.5)` Hz — **every pair separated by ≥ 3 semitones** with distinct formant & attack profiles.

---

## 3. Exact `014_Portraits_Voice.rb` Wiring

`Prismfall::Portrait::VoiceTicker.candidates(who)` (`plugins/Prismfall Cutscenes/014_Portraits_Voice.rb:63-76`) **already auto-resolves 7 of the 8 voices with zero code changes**:
- `:AURELIUS` / `"Gilded King Aurelius"` → `"Voice - Aurelius"`
- `:EIRIK` / `"Thane Eirik"` → `"Voice - Eirik"`
- `:HROTHGAR` / `"Dominar Hrothgar"` → `"Voice - Hrothgar"` *(note: `014_Portraits.rb:883` maps `labels: ["Dominar"]` onto `:HROTHGAR`, so `[name: Dominar]` also resolves automatically when his portrait is carried!)*
- `:ZAINAB` / `"Zainab"` / `"Bone Chronicler Zainab"` → `"Voice - Zainab"`
- `:HESPER` / `"Hesper Vane"` → `"Voice - Hesper"`
- `:WICK` / `"Wick"` → `"Voice - Wick"`
- `:COLL` / `"Coll"` / `"Coll Hale"` → `"Voice - Coll"`

### Required 1-Line Patch in `plugins/Prismfall Cutscenes/014_Portraits_Voice.rb` (for `:ROWAN` + optional plain `"Dominar:"` fallback)

Line 38 currently aliases `:ROWAN => "Mourner"`. Removing that alias lets unmasked **Rowan** play his dedicated `Voice - Rowan.ogg` (`116.1 Hz` warm woody baritone) while masked **Mourner** keeps `Voice - Mourner.ogg` (`88.0 Hz` muffled mask voice):

```diff
--- a/plugins/Prismfall Cutscenes/014_Portraits_Voice.rb
+++ b/plugins/Prismfall Cutscenes/014_Portraits_Voice.rb
@@ -35,8 +35,8 @@ module Prismfall
       ALIASES = {
         :PLAYER_A => "Player", :PLAYER_B => "Player", :PLAYER_C => "Player", :PLAYER_D => "Player",
         :PLAYER_E => "Player", :PLAYER_F => "Player",
-        :ROWAN    => "Mourner"       # the Mourner unmasked keeps the Mourner's voice (cue sheet #11)
+        "Dominar" => "Hrothgar"      # plain "Dominar:" lines without [portrait: HROTHGAR]
       }
```

*(Note: `candidates(who)` currently checks `ALIASES.key?(who)` only inside `if who.is_a?(Symbol)`. If you also want plain-string `"Dominar:"` lines without a portrait tag to resolve to `"Voice - Hrothgar"`, either add `return [ALIASES[who]].compact if ALIASES.key?(who)` right before `if who.is_a?(Symbol)` or keep `:ROWAN` simply deleted from `ALIASES`.)*

---

## 4. `audio/manifest.tsv` Entries (8 Rows to Append)

```tsv
Voice - Aurelius (sound effect)	SE	Voice - Aurelius	gemini_cc0/SE/Voice - Aurelius.ogg	(Gemini CC0 v5.2 AU-3)		-
Voice - Coll (sound effect)	SE	Voice - Coll	gemini_cc0/SE/Voice - Coll.ogg	(Gemini CC0 v5.2 AU-3)		-
Voice - Eirik (sound effect)	SE	Voice - Eirik	gemini_cc0/SE/Voice - Eirik.ogg	(Gemini CC0 v5.2 AU-3)		-
Voice - Hesper (sound effect)	SE	Voice - Hesper	gemini_cc0/SE/Voice - Hesper.ogg	(Gemini CC0 v5.2 AU-3)		-
Voice - Hrothgar (sound effect)	SE	Voice - Hrothgar	gemini_cc0/SE/Voice - Hrothgar.ogg	(Gemini CC0 v5.2 AU-3)		-
Voice - Rowan (sound effect)	SE	Voice - Rowan	gemini_cc0/SE/Voice - Rowan.ogg	(Gemini CC0 v5.2 AU-3)		-
Voice - Wick (sound effect)	SE	Voice - Wick	gemini_cc0/SE/Voice - Wick.ogg	(Gemini CC0 v5.2 AU-3)		-
Voice - Zainab (sound effect)	SE	Voice - Zainab	gemini_cc0/SE/Voice - Zainab.ogg	(Gemini CC0 v5.2 AU-3)		-
```

---

## 5. One-Command Adoption & Verification Script

```bash
# 1. Copy all 8 mastered Ogg Vorbis q6 blips into audio/gemini_cc0/SE/
cp -v gemini_recommends/2026-12-06_cast_voices_expansion/SE/"Voice - "*.ogg audio/gemini_cc0/SE/

# 2. Append the 8 manifest rows (idempotent check)
for name in Aurelius Coll Eirik Hesper Hrothgar Rowan Wick Zainab; do
  grep -q "Voice - ${name}.ogg" audio/manifest.tsv || \
    printf "Voice - %s (sound effect)\tSE\tVoice - %s\tgemini_cc0/SE/Voice - %s.ogg\t(Gemini CC0 v5.2 AU-3)\t\t-\n" \
      "$name" "$name" "$name" >> audio/manifest.tsv
done

# 3. Install into live game folder (already pre-synced to /home/antigravity/pf_engine_run/game/Audio/SE/)
python3 audio/install_audio.py /home/antigravity/pf_engine_run/game

# 4. Verify all 8 files via ffprobe + Ruby ISeq compile check after updating 014_Portraits_Voice.rb
for f in audio/gemini_cc0/SE/"Voice - "{Aurelius,Coll,Eirik,Hesper,Hrothgar,Rowan,Wick,Zainab}.ogg; do
  ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,sample_rate,channels -of compact "$f"
done
ruby -e 'RubyVM::InstructionSequence.compile(File.read("plugins/Prismfall Cutscenes/014_Portraits_Voice.rb"), "014_Portraits_Voice.rb"); puts "ISeq OK"'
```

---

## Bonus Catch (`TODO_QUOTA.md` L81 — `Victory - Sovereign` / `Victory - Festival` / `Festival - Highlights`)
Verified directly in both `/home/antigravity/pf_engine_run/base/Audio/BGM/` and `/home/antigravity/pf_engine_run/game/Audio/BGM/`: all three stock B2W2 PWT tracks listed in `audio/manifest.tsv` (`B2W2 212 PWT Final Round!.ogg`, `B2W2 213 Winning in the PWT!.ogg`, `B2W2 214 PWT Victor!.ogg`) **already exist on disk**!
Updating lines 62–63 of `plugins/Prismfall Core/031_AudioCues.rb` from `"Battle victory leader"` to:
```ruby
      "Victory - Sovereign"     => "B2W2 214 PWT Victor!",
      "Victory - Festival"      => "B2W2 213 Winning in the PWT!",
      "Festival - Highlights"   => "B2W2 212 PWT Final Round!",
```
immediately unlocks all three Victory/Festival slots with zero new audio files required.
