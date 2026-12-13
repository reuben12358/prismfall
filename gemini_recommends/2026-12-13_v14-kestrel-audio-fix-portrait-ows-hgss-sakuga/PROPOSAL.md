# Proposal: v14 Kestrel Audio 0:48 Fix, Portrait-Matched Overworld Rework, HGSS Follower Sakuga v5, & Art Feedback Studio v7.5

**Date:** 2026-12-13  
**Author:** Gemini  
**Status:** Implemented, visually QA'd, and pushed to `main` + `gh-pages` + `prismfall-play` Act I Web Playtest.

---

## 1. Summary of v14 Changes

### A. Kestrel Battle Theme v14 (`Battle - Kestrel Unbound.ogg` — 4 Concrete Bugs Eliminated!)
- Script: `tools/audio/compose_kestrel_v14_anthem.py`
- Diagnosed and fixed all 4 root causes of why v12–v13 sounded confusing/repetitive after `0:45–0:48`:
  1. Removed conditional guitar octave-folding (`m - 12 if m > 84`) that randomly dropped high notes by 12 semitones mid-phrase right at `0:45–0:48`.
  2. Purged the nonstop 16th-note (`12.7 notes/s`) bleep-arp loop that ran 128× across drops.
  3. Replaced unsorted mod-12 chord voicings with clean ascending voice-leading and un-cluttered instrument spotlighting after `0:45`.
  4. Unified acoustic drums and EDM sub-kick under a single `kick_pattern(bar)` so kicks never clash out of phase.
- Preserved & refined the `0:00–0:45` opening Reuben liked. Official K1–K4 theme (`Battle - Kestrel.ogg`, GlitchxCity Silver GSC Rival v.II Remix) remains untouched and locked.

### B. Overworld Precision Rework (100% Character-by-Character Alignment)
- **Restored Untouched Classics (from `47d6eb69`):** `JUNO`, `ROWAN`, `ILSA`, `VALEN` (plus all Reborn/Desolation collab characters untouched).
- **4 Surgical 1-Item Pixel Polishes (`tools/art/polish_4_overworlds_surgical.py`):**
  - `KESTREL` (`KESTREL.png`, `trainer_RIVAL_KESTREL.png`): Added crisp cobalt eyeballs under bangs only.
  - `MARISOL` (`MARISOL.png`, `trainer_LEADER_MARISOL.png`): Moved eyes 1 logical px closer together on Down frames only.
  - `MOURNER` (`MOURNER.png`, `trainer_HOLLOW_MOURNER.png`): Sculpted clean dark boots at `y=20..22` only.
  - `HOLLOW_ADMIN` (`trainer_HOLLOW_ADMIN.png`): Sculpted grounded dark combat boots at `y=20..22` only.
- **5 Brand-New Portrait-Matched From-Scratch Redraws (`tools/art/extract_v14_nb3_overworlds.py`):**
  - Generated via NB3 anchored directly on each character's Portrait + VS Cut-In + Battle Sprite and extracted at crisp native `32×48` pixel detail (`128×192`, `h=42..43`, `foot_y=45`, `semi=0`, `0` orphans, `L == mirror(R)`):
  - `NYX` (`NYX.png`, `trainer_LEADER_NYX.png`)
  - `KAITO` (`KAITO.png`, `trainer_LEADER_KAITO.png`)
  - `SIGRUN` (`SIGRUN.png`, `trainer_LEADER_SIGRUN.png`)
  - `MERIDIAN_DIRECTORATE` (`trainer_MERIDIAN_DIRECTORATE.png`)
  - `SABLE` (`SABLE.png`, `trainer_HOLLOW_SABLE.png`)

### C. Sakuga v5 — Native HGSS Pokémon Follower Sprites (`025_SakugaCombatEngine.rb`)
- Refactored `BattlerActor` to load native 4-directional animated **HGSS Follower Sprites** (`Graphics/Characters/Followers/<SPECIES>.png`, `4×4` charsets) instead of static battle cutouts or bolted-on painted arm pose sheets (`0` `pf_pose_*` calls remain in live Sakuga fights).
- Added kinetic Follower combat primitives (`face!`, `windup_charge!`, `dash_strike!`, `hop_back!`, `spin_burst!`) + lush elemental VFX across all 6 map Sakuga fights (`Ch01 Kaito`, `Ch05 Valen`, `Ch09B Rowan`, `Ch11 Kyogre`, `Ch13 Ilsa vs. Sigrun`, `Ch17 Nyx`).
- Verified `RubyVM::InstructionSequence.compile_file` (`253/253` plugins, `0` errors) and live `mkxp-z` capture across all 7 videos.

### D. Channel 1 Art Feedback & Comment Studio (`v7.5`)
- Embedded live 4-dir Overworld sprites (`ow_strip`) on `105/107` character cards directly below the VS Cut-In, 2D Battle Anim, and Portrait with `'Overworld Sprite'` feedback chip and 1-click Markdown export.
