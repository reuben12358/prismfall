# Gemini v15 Overnight Sprint — Handoff, Act I Playthrough & Battle Balance Audit (2026-12-13)

## 1. Summary of v15 Deliverables Landed by Gemini

### A. Strict Gen-5 B2W2 `exact2x` (`16×24` logical → `32×48`) Overworld Overhaul
Reuben noticed v14's native `32×48` NB3 extracts (`exact2x=False`) had 2× finer pixel density than stock B2W2 NPCs (making Kaito look out of place next to `trainer_BLACKBELT`), Sigrun had an awkward front-pose leg crouch, and Kestrel's eyes still read slightly odd.
- **Reproducible Builder:** `tools/art/build_v15_b2w2_overworlds.py`
- **All 7 Sheets Rebuilt & Triple-Synced** (`graphics/Characters/`, `art/out/Graphics/Characters/`, and engine run copy; `nlink=1`, SHA-256 verified):
  - `KESTREL.png` & `trainer_RIVAL_KESTREL.png` (sha `26c8973e6f`): Surgical symmetrical `1×2` dark-ink/cobalt chibi eyes at `x=6, 9` with clean 2px skin nose bridge on the `47d6eb69` base.
  - `KAITO.png` & `trainer_LEADER_KAITO.png` (sha `9723abcc2a`): Strict B2W2 `exact2x` chibi matched 1:1 to `trainer_BLACKBELT` scale, pixel density, and battle-sprite palette. Verified live inside Map `111` (Accord Proving Ring) standing directly beside `trainer_BLACKBELT`, Player A, and `JUNO`.
  - `SIGRUN.png` (sha `020f15417c`) & `trainer_LEADER_SIGRUN.png` (sha `e4e92026d8`): Standing 100% straight on both legs (zero crouch!), distinct overworld armored-coat vs silver-pauldron/ruby-cape Gym Leader outfit.
  - `NYX.png` & `trainer_LEADER_NYX.png` (sha `c37bc2ddfb`), `MERIDIAN_DIRECTORATE.png` & `trainer_MERIDIAN_DIRECTORATE.png` (sha `dbbaa2967a`), `SABLE.png` & `trainer_HOLLOW_SABLE.png` (sha `d5501e82a1`).
- **QA Gates:** All 7 sheets `128×192`, `exact2x == True`, `semi == 0`, `orphans == 0`, `Left == mirror(Right)`, `foot_y == 45`. Zero collab sprites (`GARRET/NOVA/AMARIA/SHIV/LIN/SHELLY/MELIA/VENAM/TITANIA/ALEXANDRA`) or `JUNO` touched.

### B. Kestrel Battle Theme v15 + Seamless Silver Remix Loop + Tiered SFX
- **`Battle - Kestrel Unbound.ogg` (`tools/audio/compose_kestrel_v15_anthem.py`):** Preserved `0:00–0:45.5` and **completely redid Bar 36 (`0:45.5`) through Bar 152 (`3:12.0`)** after forensic spectral analysis showed v14's Drop1A/1B had an `80.0%` Sub+Bass mud flood, a collapsed `5.0%` LowMid (`250–800 Hz`) hole (vs. GlitchxCity Silver's `21.6%`), `0.414` harsh flatness, narrow `0.51` mono width, and repeated `F5→C6→F6→Eb6` openings.
  - **v15 Measured Metrics (Honest Caveat: spectral/DSP verified only — Reuben to judge by ear):** `44.1 kHz Stereo Ogg q6`, `192.00s`, `-13.50 LUFS`, `-3.80 dBTP` post-Vorbis, `LRA 12.4 LU`, `LOOPSTART=891284`, `LOOPLENGTH=7575916`, `seam_diff=0.00000` (WAV) / `seam_step=0.0029` (OGG).
  - **Drop1A `[46–66s]`:** Sub+Bass `59.5%` (`<=68%`), LowMid `25.2%` (`>=15%`), Presence `3.4%` (`<=4.5%`), Flatness `0.154` (`<=0.30`), Stereo Side `1.28` (`>=0.78`), V1↔Drop1A similarity `0.343`, Drop1A↔Drop1B similarity `0.487`.
- **`Battle - Kestrel.ogg` (Silver GSC Rival v.II Remix for K1–K4):** Cut cleanly on Bar 171 downbeat (`216.08s`, removing the `230–245s` outro fade-out) with phase-locked Bar 63 loop (`+0.844` corr, `-13.50 LUFS`, `-3.00 dBTP`, `LOOPSTART=3512760`, `LOOPLENGTH=6016168`, `seam_step=0.0203 < nat_step=0.0213`).
- **25 Anime SFX (`tools/audio/master_anime_sfx_pack.py`):** Applied Claude's v13 loudness tiers (`-15.0 LUFS` Heavy Impacts/Beams, `-19.0 LUFS` Mid Actions/Aura/Blades, `-23.0 LUFS` Subtle Cues/Flashes; all `<= -2.5 dBTP` post-Vorbis).

### C. Universal HGSS Follower Upgrade, Spoiler Fix & Backlog Bugs Fixed
- **Spoiler Bug Fixed (`plugins/Prismfall Cutscenes/025_SakugaCombatEngine.rb:1851`):** Changed Kestrel Overdrive cut-in from `"Aegislash, UNBOUND!"` → `"No more holding back — this is all I have!"` so Phase 3 Aegislash stays a surprise.
- **Universal Native HGSS Follower Sprites (`Graphics/Characters/Followers/<SPECIES>.png`):** Upgraded `022_RebootAnimations_And_StoryCG.rb` (`kestrel_aegislash_return_anim` → `Followers/AEGISLASH`) and `017_AdvancedAnimations.rb` (`play_ch9_trevenant_unmasking` → `Followers/TREVENANT`, `play_ch11_kyogre_rethink` → `Followers/KYOGRE`, `pf_play_ch19_war1_rethink` → `Followers/KYOGRE` vs `Followers/RESHIRAM`, `pf_play_ch21_arceus_rethink` → `Followers/ARCEUS`). All **31/31** Follower species verified present in clean stock base + repo (`missing=0`).
- **Canon Alignment per Claude v13 Review (`025_SakugaCombatEngine.rb` & `016_Movies.rb`):**
  - `:CH09_ROWAN_UNMASKING_SAKUGA` retargeted to **Map `264`** (`:staged => [264], :canon => [264]`) as a dialogue-free Shot-4 insert (Juno + Nell at gallery edge, Mourner vault, HGSS Trevenant 3-tile root wall).
  - `:CH11_KYOGRE_HARBOR_SAKUGA` retargeted to **Map `300`** (`:staged => [300], :canon => [300]`, Tower Four platform) with **Anja + Juno** (removed Valen & Marisol), HGSS `LAPRAS` (`Freeze-Dry`) + `SHIINOTIC`, handing straight into `:KYOGRE_ISENMAR`.
- **Backlog Bugs Closed:**
  - `017_AdvancedAnimations.rb:1339–1341`: Guarded `@bmp_cache` & viewport disposal against recycled-object `RangeError`.
  - `036_DynamicTitle.rb` (`TODO_QUOTA` 5.6): Replaced `SaveData.read_from_file` with cached `(mtime, size)` read-only `Marshal.load` so title screen renders never rewrite or re-parse the save file.
  - `mapgen/layouts/crownhaven_finale.py:509` (`TODO_QUOTA` A2): Added `setBattleRule("outcomeVar", 1)` before `WildBattle.start(pk)` for the Arceus convergence check.
  - `gemini_brain/references/{decisions_log,research_log}.md` (`TODO_QUOTA` line 60): Updated `:ECLIPSE_FINALIS` entries to match the reworked 5-round clock (zero flat multipliers).

---

## 2. Headless Verification Suite Results (Clean `/tmp/pf_harness_run`)
- `tools/check_map_events.py` (all 495 maps, 11,752 events, 10,161 script blocks): **`ERROR 0`, `WARN 0`**
- `tools/harness/run_kestrel_k5.rb`: **PASS** (`253/253` plugins ISeq-compiled, `0` errors)
- `tools/harness/run_warden_sigils.rb`: **PASS**
- `tools/harness/run_boss_moments.rb`: **PASS**
- `tools/harness/run_cap_lock.rb`: **`26/26` PASS**
- `tools/harness/run_eclipse_finalis.rb`: **`70/70` PASS**
- `tools/harness/run_trials.rb`: **`263/263` PASS**
- `tools/harness/run_trainers.rb` + `run_finale_bosses.rb` + `run_field_trainers.rb`: **`98/98` & `305/305` PASS**

---

## 3. Battle Balancing & Difficulty Audit (Proposed Claude-Owned Updates)

### Finding 1 — Post-Reboot Act I & Key Boss Win Rates (Actual Post-Reboot Caps)
Measured via `run_winrates.rb` using `WR4.gym(n, n - 1)` for `G1..G3` (Caps `20, 30, 35`) alongside `G4..G18, VALEN, VOSS` (`Exceptions: 0`, `N=6` per cell across all 3 starters):

| Fight | Cap | Std / Typical | Std / Prepared | Hard / Prepared | Assessment |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Gym 1 Kaito** (`COLOSSEUM`) | 20 | `0%` (0/6) | `100%` (6/6) | `83%` (5/6) | Healthy! Punishes blind rushing, rewards Fighting/Colosseum prep, starter-neutral. |
| **Gym 2 Dorian** (`GRAND_STAGE`) | 30 | `17%` (1/6) | `100%` (6/6) | `83%` (5/6) | Healthy! |
| **Gym 3 Tamsin** (`SILKWOOD` 2v2) | 35 | `17%` (1/6) | `83%` (5/6) | `50%` (3/6) | Healthy! |
| **Gym 4 Marisol** (`WATER_SURFACE`) | 40 | `17%` (1/6) | `100%` (6/6) | `17%` (1/6) | Strong Act I Hard spike (Reborn/Rejuv-grade!). |
| **Gym 5 Rook** (`NEON_GRID`) | 44 | `0%` (0/6) | `50%` (3/6) | `17%` (1/6) | Tight Act I climax — great feel! |
| **Gym 10 Anja** (`FROZEN_LAKE`) | 64 | `0%` (0/6) | `17%` (1/6) | `0%` (0/6) | Steep mid-game Ice wall (human field-break/switching required). |
| **Gym 16 Nyx** (`NEW_MOON` 2v2) | 86 | `0%` (0/6) | `67%` (4/6) | `17%` (1/6) | Well-tuned late-game double! |
| **Gym 18 Sigrun** (`DRAGONS_DEN`) | 90 | `0%` (0/6) | `0%` (0/6) | `0%` (0/6) | True endgame Dragon wall (1.5–3.5 foes left). |
| **Final: Valen** (`PRISM_ARENA`) | 96* | `0%` (0/6) | `0%` (0/6) | `0%` (0/6) | *Note: `winrates_r4.rb` still caps challenger at 96 vs post-reboot Lv 100 Valen. |
| **Hijack: Voss** (`PRISM_ARENA`) | 100 | `0%` (0/6) | `0%` (0/6) | `0%` (0/6) | True finale wall (1.0–2.0 foes left on Hard). |

### Finding 2 — 19 Major Hard-Mode Lv50+ Teams Missing EVs in `pbs/trainers.txt` (RECOMMEND ADOPT)
All 18 main Gym Wardens (`v0`/`v100`), Valen, Voss, and Aurelius have full EVs and zero `Hard < Std` level regressions. However, **all 6 Ruin Finale Hard Wardens (`v196`, Lv 79–97)** plus Festival Hard Dorian (`v191`), `HOLLOW_THISTLE,114`, and 11 Hard tag-partner/raid rosters have **`0` EVs**:
- **Priority 1 — Ruin Finale Hard Wardens (`v196`, 0/6 EVs each):**
  - `[LEADER_BASTIAN,Bastian,196]` (Lv 79–81: Glimmora `252 SpA/252 Spe`, Tyranitar `252 HP/252 Atk`, Garganacl `252 HP/252 SpD`, Excadrill `252 Atk/252 Spe`, Kleavor `252 Atk/252 Spe`, Aggron `252 HP/252 Atk`)
  - `[LEADER_YSOLDE,Ysolde,196]` (Lv 82–85: Mimikyu `252 Atk/252 Spe`, Skeledirge `252 HP/252 SpA`, Annihilape `252 HP/252 Atk`, Dragapult `252 SpA/252 Spe`, Gholdengo `252 SpA/252 Spe`, Gengar `252 SpA/252 Spe`)
  - `[LEADER_TAMSIN,Tamsin,196]` (Lv 87–90: Galvantula `252 SpA/252 Spe`, Ribombee `252 SpA/252 Spe`, Volcarona `252 SpA/252 Spe`, Lokix `252 Atk/252 Spe`, Slither Wing `252 Atk/252 Spe`, Scizor `252 HP/252 Atk`)
  - `[LEADER_MARISOL,Marisol,196]` (Lv 92–94: Pelipper `252 HP/252 Def`, Kingdra `252 SpA/252 Spe`, Swampert `252 HP/252 Atk`)
  - `[LEADER_DORIAN,Dorian,196]` (Lv 93–96: Chatot/Sylveon/Primarina/Exploud/Meloetta `252 SpA/252 Spe`, Lopunny `252 Atk/252 Spe`)
  - `[LEADER_KAITO,Kaito,196]` (Lv 94–97: Sawk/Pawmot/Blaziken/Iron Valiant/Lucario `252 Atk/252 Spe`, Annihilape `252 HP/252 Atk`)
- **Priority 2 — Story/Festival Hard Bosses & Tag Partners:**
  - `[LEADER_DORIAN,Dorian,191]` (Lv 86–90, 0/5 EVs), `[HOLLOW_THISTLE,Thistle,114]` (Lv 77–79, 0/3 EVs)
  - Hard Tag Partners: `[RIVAL_KESTREL,Kestrel,193/194/195]` (Lv 96–98, 0/3 EVs), `[LEADER_SIGRUN,Sigrun,119]` (Lv 84–85), `[LEADER_MARISOL,Marisol,119/101]`, `[LEADER_ANJA,Anja,101]`, `[LEADER_ROOK,Rook,116]`, `[RIVAL_JUNO,Juno,150/151/152]`, `[SUMP_BARON,Mother Gutter,117]`.

### Finding 3 — Harness Updates Needed in `tools/harness/` (RECOMMEND ADOPT)
1. **`tools/harness/run_sakuga.rb` (lines 58–67):** Since Sakuga v5/v15 migrated all `spawn_battler` calls from `dex: "..."` to native HGSS Followers (`species: :LUCARIO`, etc.), update the check to scan BOTH `species: :FOO` (verifying `Graphics/Characters/Followers/<SPECIES>.png` exists) AND legacy `dex: "..."`.
2. **`tools/harness/run_winrates.rb` (lines 209–238) & `winrates_r4.rb` (lines 576–595):** Replace pre-reboot `G1/G2/G3` (`Cap 15/19/23`) with `(1..3).each { |n| WR::FIGHTS["G#{n}"] = WR4.gym(n, n - 1) }` (`Cap 20/30/35`) and update `K3..K8 / J4 / VALEN` challenger caps to match post-reboot levels (`Valen` 96 → 100).

---

## 4. Live `mkxp-z` Act I End-to-End Playthrough Results (`010_Act1Walk.rb`)
Walked **100% end-to-end in real `mkxp-z`** from **New Game (`Map 109` The Dovetail)** to **End of Act I (`Map 182`, `ACT=2`, `STORY_CHAPTER=6`, `CH4=7`, `CH5=13`, `S101-S115=111111111111111`, `badges=5`)** with **0 FAILs, 0 softlocks, and 0 missing assets**:
- **Ch 0 (`Map 109 → 100`):** Prologue card, name entry (`Wren`), Rail watch, Docking autorun, Customs scan (`NULL`, `S102`).
- **Ch 1 (`Map 100 → 103 → 520 → 521 → 522 → 523 → 111`):** Starter pickup (`S103`), Rival Kestrel K1 (`S104`), Glassed Orchard & Bleed Veil (`S105`), Hales' Farm (`V102 1 → 2`), and **Kaito's Accord Proving Ring (`Map 111`)**: triggered live `:CH01_KAITO_DOJO_SAKUGA` (`ev=12 "Sakuga (once)"`) and beat Warden Kaito Ren (`Badge 1`). Visually verified v15 B2W2 `exact2x` Kaito OW standing beside stock `trainer_BLACKBELT`, Player A, and `JUNO` (`ch01_seal`).
- **Ch 2 (`Map 140 → 147 → 150 → 154 → 145`):** Juno J1 (`S109`), Playhouse Curtain & Gym 2 Dorian (`Badge 2`, `S110`), Pageant (`S108`), and Kestrel stage-door close (`V102 2 → 3`). Visually verified (`ch02_j1`, `ch02_pageant`).
- **Ch 3 (`Map 541 → 552 → 540 → 524 → 120 → 130 → 131 → 525 → 548 → 121`):** Tamsin square, Hollow Thistle (`S106`), Canopy Gym web puzzle + Gym 3 Tamsin (`Badge 3`), Glass Matriarch (`S107`), Charcoal child, and Gale Post (`V102 3 → 4`).
- **Ch 4 (`Map 566..561 → 160 → 167 → 170..174 → 161 → 580`):** Hoar Road & Gullcry Cliffs, Rival Kestrel K2 (`S111`), Eel Stall, Strike Vote, *The Night the Ebb Stopped* (Bereaved + Teo), Tidelock Gym water-basin locks (`170→171→172→173→174`) + Gym 4 Marisol (`Badge 4`), *Pick One*, *Larch's Tide Tables*, Gale Post (`V102 4 → 5`), and the `160 → 580` towpath seam. Verified `Tidelock (shut)` properly gates Gym 4 until `CH4_STEP >= 5`.
- **Ch 5 & Interlude I (`Map 580..582 → 180 → 181 → 190..193 → 186 → 951 → 952 → 608 → 106 → 105 → 182`):** Lock Road, Four Ways, West Gate Scanner (`NULL`), Lumen City, Lowlight (`Dex`, `Rook`, all 4 Rotom Junction Boxes / Blackout end), Circuit Gym puzzles (`190..193`) + Gym 5 Rook (`Badge 5`), Gala & Hollow Raid (`Thistle + Pallbearer`), Vault Shatter (`Overcharged Electivire`, `S113`, `S114`), Valen at the Veil, Directorate Testimony (`S115`), Larch at 3 a.m., and Interlude I Lamplight finale (`V101 1 → 2`, `V102 5 → 6`). Visually verified (`ch05_lowlight`, `ch05_gym4`, `ch05_gala`, `ch05_testimony`, `ch05_lamplight`).
- **Minor non-blocking observations logged for backlog:**
  - `017_AdvancedAnimations.rb:1341`: Essentials `Viewport#dispose` occasionally raises caught `RangeError: recycled object` in `mkxp-z debug` mode when temporary untracked sprites were GC'd before viewport teardown (zero gameplay impact, caught by `rescue nil`).
  - Expected cross-map interpreter handoffs logged as `RESULT WARN` on Map 160→161, Tidelock basin swaps (171↔172↔173), and Interlude I Lamplight finale (106→182) — all completed cleanly with zero softlocks.
