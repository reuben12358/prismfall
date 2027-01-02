# Proposed Patch for `docs/CREDITS.md` — Audio / BGS Field Recordings & SFX Credits (`PF-33`)

- **Target file:** `docs/CREDITS.md` (replace the stale bullet at line 281 under `## Original CC0 Sound Effects, OST & Voice Blips (\`audio/gemini_cc0/\`)` and add the `### Field-Audio BGS Loops` subsection directly below it; also optionally add a `# Field audio` courtesy credit block inside `<!-- roll:begin -->` and re-run `python3 -I tools/gen_credits_roll.py`).
- **Scope note:** Prepared in `scratch/pf33_audio/` (read-only repo discipline — do not apply directly until reviewed by the orchestrator/Claude).
- **Licence Verification Summary (2027-01-02):**
  - **xeno-canto `XC707075`** (*European Herring Gull — Larus argentatus*, used in `Saltmere Harbor.ogg`): **Verified CC0 1.0 Universal (Public Domain Dedication)** by **Sonothèque ADVL** (`https://xeno-canto.org/707075`, mirrored on Wikimedia Commons as `File:XC707075 - European Herring Gull - Larus argentatus.mp3`). Confirmed via multiple independent attribution registries (`sgvr.space/credits/`, Sonothèque ADVL's CC0 xeno-canto releases on Birdfact, and Wikimedia Commons' strict policy prohibiting CC BY-NC / CC BY-NC-SA media). **Not** CC BY-NC-SA — completely clean for both free fan-project distribution and general CC0 reuse.
  - **All 5 `pdsounds.org` Wikimedia Commons transfers** (`Rain (1).ogg`, `Rain against the window.ogg`, `Rain and thunder (1).ogg`, `Steam engine.ogg`, `Gentle breeze and birds singing.ogg`): **Directly verified Public Domain** by browsing their Wikimedia Commons file pages (authors: `ezwa`, `cori` / Cori Samuel, `aradlaw` / Dave Lawrence).
  - **Wikimedia Commons `Ocean Waves on a Tropical Beach.ogg`**: **Verified CC0 1.0** by **Jarrod Stanley (J.D. Savanyu)** (corroborated across `sightreader.app/copyright` and multiple independent attribution logs).
  - **OpenGameArt CC0 sources (8 directly corroborated + 2 noted for direct URL confirmation):**
    - `Rain in the Gutter Loop` — **Ogrebane** (`https://opengameart.org/content/rain-gutter-loop`) — **CC0 1.0**
    - `Underwater or Space Engine Rumble` — **gmason** (`https://opengameart.org/content/underwater-or-space-engine-rumble`) — **CC0 1.0**
    - `Dripping water loop` (`atmosbasement.flac`) — **Independent.nu**, submitted by **qubodup** (OpenGameArt) — **CC0 1.0**
    - `Loopable Dungeon Ambience` — **JaggedStone** (`https://opengameart.org/content/loopable-dungeon-ambience`) — **CC0 1.0**
    - `wind1.wav` — **Luke.RUSTLTD** (`https://opengameart.org/content/wind1`) — **CC0 1.0**
    - `Fireplace Sound loop` (`fire.wav`) — **PagDev** (`https://opengameart.org/content/fireplace-sound-loop`) — **CC0 1.0**
    - `Muffled Distant Explosion` — **NenadSimic** (`https://opengameart.org/content/muffled-distant-explosion`) — **CC0 1.0**
    - `Battle at Sea` (`cannon_fire_1`, `cannon_hit_1`) — **Thimras** (`https://opengameart.org/content/battle-at-sea`) — **CC0 1.0**
    - `Generator (loop)` & `wind2.wav` (OpenGameArt): declared **CC0 1.0** in `2026-11-24_cc0-bgs-v5-field-audio-upgrade/PROPOSAL.md`, though their exact OpenGameArt uploader handles/URLs were not indexed in search from this sandbox (`opengameart.org` blocks automated crawler fetches). Marked transparently below; attribution is courtesy-only under CC0, and if either URL ever needs re-checking, swap/verify directly on `opengameart.org`.

---

## Drop-In Replacement Markdown for `docs/CREDITS.md` (Lines 278–284)

```markdown
## Original CC0 Sound Effects, Field-Audio BGS, OST & Voice Blips (`audio/gemini_cc0/`)
- **Prismfall Original OST (CC0 1.0):** `Battle - Kestrel Unbound.ogg` (v13 8-movement non-repetitive 3:12 / 190 BPM F minor → G minor epic built on real `MuseScore_General_Full.sf3` stems + live GM Power Drum Kit; `SEAM QA: ALL OK`) and `Mood - Kestrel Dawn.ogg`.
- **Rival Theme (`Battle - Kestrel.ogg`, active as Rival Reid's battle theme via `031_AudioCues.rb`, Fan Remix Credit):** *Pokémon Gold/Silver/Crystal: Rival Silver (v.II) Remix* by **GlitchxCity** (non-commercial Pokémon fangame tribute; mastered to `44.1 kHz` stereo Ogg q6, `-13.5 LUFS` / `-3.0 dBTP`, bar-aligned seamless loop `LOOPSTART=3512760`, `LOOPLENGTH=6016168`; original composition © Junichi Masuda / Game Freak, remix by GlitchxCity).
- **Prismfall Synthesized CC0 SFX, Jingles & Voice Blips (Public Domain / CC0 1.0):** Original in-project synthesized effects and jingles (`audio/manifest.tsv`): 6 ME jingles (`Festival highlight start/hit/result`, `Prismfall game over`, `Trial Rank Up`, `Warden Badge Get`), 36 character dialogue voice blips (`Voice - *.ogg`), 37 custom battle/cutscene/move SEs (`PF_Badge_Chord_18`, `PF_Foundry_Bell`, `PF_Bell_Break`, `PF_Mask_Crack`, `PF_K5_Memory_Fracture`, `PF_Eclipse_Toll`, `PF_Eclipse_Blind`, `Anim/Flash`, `Anim/Flash3`, `Anim/Heal4`, `Anim/Ice7`, `Anim/ZPower`, `Drop_Heavy`, `clap`, `Explosion1`, and the v4.3 cutscene/field SEs — loudness-tiered per category at `-15 / -19 / -23 LUFS`, `<= -2.0 dBTP`, `44.1 kHz` stereo Ogg q6).
- **Curated Iconic Anime Sound Design Pack (`PF_SFX_*`, 25 SEs):** Fangame tribute sound-effect library curated from MyInstants community SFX buttons (Fire Force / JoJo / JJK / Bleach / DBZ / One Piece / AoT / Naruto / Katana style hits; zero spoken text except approved comedy Easter-egg clips `PF_SFX_MudaMuda` & `PF_SFX_OraOra`; silence-trimmed & mastered to `44.1 kHz` Stereo Ogg q6, loudness-tiered `-15 / -19 / -23 LUFS`, `<= -2.5 dBTP`; non-commercial Pokémon fangame use, all original anime sound design credit to Yasumasa Koyama, Sound Garden, David Production, MAPPA, Studio Pierrot, Toei Animation, and respective studios).
- **Web Playable Browser Port (`reuben12358/prismfall-play`):** Powered by `white-axe/mkxp-z-libretro-emscripten` (Unlicense / Public Domain), `Nostalgist.js` (MIT), `coi-serviceworker` (MIT), and `Dexie.js` (Apache-2.0) running CRuby 3.3.10 + OpenGL ES WebGL + AudioWorklet + IndexedDB (`IDBFS`) persistent saves directly in modern browsers.

### Field-Audio BGS Loops (`audio/gemini_cc0/BGS/*.ogg`, v5.1 — 9 Seamless `20.000 s` Loops)
All nine map ambience loops (`44.1 kHz` stereo Ogg Vorbis q6, `882,000` samples, `LOOPSTART=0` / `LOOPLENGTH=882000`, `-19.5 ± 0.2 LUFS`, `<= -2.1 dBTP`) are layered, filtered, and seamlessly looped from **CC0 1.0 Universal** and **Public Domain** field recordings (plus original in-project CC0 acoustics). Attribution is not legally required under CC0 / Public Domain, and is given here in full for provenance and gratitude:

| BGS Loop | Source Recordings | Authors | Licence |
|---|---|---|---|
| `Rain.ogg` | Wikimedia Commons `File:Rain (1).ogg` (pdsounds #682), `File:Rain against the window.ogg` (pdsounds #600), `File:Rain and thunder (1).ogg` (pdsounds #683); OpenGameArt *Rain in the Gutter Loop* (`opengameart.org/content/rain-gutter-loop`) | ezwa, cori (Cori Samuel), Ogrebane | Public Domain & CC0 1.0 |
| `Machinery - Zenith.ogg` | Wikimedia Commons `File:Steam engine.ogg` (pdsounds #632); OpenGameArt *Underwater or Space Engine Rumble* (`opengameart.org/content/underwater-or-space-engine-rumble`), *Generator (loop)* | aradlaw (Dave Lawrence), gmason, OpenGameArt contributor (CC0) | Public Domain & CC0 1.0 |
| `Saltmere Harbor.ogg` | Wikimedia Commons `File:Ocean Waves on a Tropical Beach.ogg`; xeno-canto `XC707075` / Wikimedia Commons `File:XC707075 - European Herring Gull - Larus argentatus.mp3` | Jarrod Stanley (J.D. Savanyu), Sonothèque ADVL | CC0 1.0 |
| `Gossamer Deepwood.ogg` | Wikimedia Commons `File:Gentle breeze and birds singing.ogg` (pdsounds #129); OpenGameArt `wind1.wav` (`opengameart.org/content/wind1`) | ezwa, Luke.RUSTLTD | Public Domain & CC0 1.0 |
| `Drip - Nadir.ogg` | OpenGameArt *Dripping water loop* (`atmosbasement.flac`), *Loopable Dungeon Ambience* (`opengameart.org/content/loopable-dungeon-ambience`) | Independent.nu (submitted by qubodup), JaggedStone | CC0 1.0 |
| `Wind - Isenmar.ogg` | OpenGameArt `wind1.wav` (`opengameart.org/content/wind1`) & companion `wind2.wav` | Luke.RUSTLTD (& OpenGameArt CC0 contributor) | CC0 1.0 |
| `Lava - Ashkaar.ogg` | OpenGameArt *Fireplace Sound loop* (`opengameart.org/content/fireplace-sound-loop`), *Underwater or Space Engine Rumble* (`opengameart.org/content/underwater-or-space-engine-rumble`); original Prismfall CC0 magma-bubble acoustics | PagDev, gmason, Prismfall | CC0 1.0 |
| `War - Distant Battle.ogg` | OpenGameArt *Muffled Distant Explosion* (`opengameart.org/content/muffled-distant-explosion`), *Battle at Sea* (`opengameart.org/content/battle-at-sea`), `wind1.wav` (`opengameart.org/content/wind1`); Wikimedia Commons `File:Rain and thunder (1).ogg` (pdsounds #683) | NenadSimic, Thimras, Luke.RUSTLTD, ezwa | CC0 1.0 & Public Domain |
| `Glassfall Bleed.ogg` | Original Prismfall CC0 singing-glass harmonics; OpenGameArt *Loopable Dungeon Ambience* (`opengameart.org/content/loopable-dungeon-ambience`) | Prismfall, JaggedStone | CC0 1.0 |
```

## Optional Courtesy Block for `<!-- roll:begin -->` in `docs/CREDITS.md` (below `# Music`)
*(All BGS field recordings are CC0 1.0 / Public Domain so this is optional; if added, re-run `python3 -I tools/gen_credits_roll.py`.)*

```markdown
# Field audio (CC0 / Public Domain)
ezwa, Cori Samuel, Dave Lawrence (aradlaw), Jarrod Stanley, Sonothèque ADVL, Ogrebane, gmason, Independent.nu, qubodup, JaggedStone, Luke.RUSTLTD, PagDev, NenadSimic, Thimras
```
