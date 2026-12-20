# Archived Pre-Reboot Lore, Retired Characters & Scrapped Cameos
**Status:** `ARCHIVED-PRE-REBOOT` (`BANNED` for new Rev 2.1 work — historical reference ONLY!)

> **HARD RULE (Reuben, 2026-12-20):** Everything in this archive belongs to retired pre-reboot continuity (`Kestrel`, `Valen`, `Morwen`, `Voss`, `Hesper`, `Meridian`, pre-reboot `Hollow` faction, `Octave`) or scrapped Rejuvenation-exclusive cameos (`Venam`, `Melia`, `Alexandra`, purged `c4cf93e3`). **NEVER** pitch, reference, or resurrect these characters or beats in new Rev 2.1 quests, bosses, dialogue, music, or stage art. Retained here solely so historical commit logs, legacy scripts, and technical engineering lessons remain traceable without polluting active brain files.

---

## 1. Retired Pre-Reboot Cast & Factions (Superseded by Story Reboot Rev 2.1)
- **Retired Characters:** `Kestrel` (former rival, "Lone Blade", K1–K8, Past Kestrel), `Champion Valen` (former Champion, replaced by **Champion Harlan** + Zygarde), `Morwen` (Kestrel's deceased sister / Morwen's Ring / Aegislash "Morwen" / Map 485 AF 290 archive), `Voss` (former antagonist, replaced by **Director Orin Vey**), `Hesper`, `Octave`, and pre-reboot faction grunts/admins (`HOLLOW_ADMIN`, `HOLLOW_WICK`, `HOLLOW_SABLE`, `HOLLOW_TEO`, `HOLLOW_THISTLE`, `HOLLOW_MOURNER`, `HOLLOW_GRUNT_M/F`, `MERIDIAN_DIRECTORATE`, `MERIDIAN_QUENT`, `MERIDIAN_ADMIN`, `Hollow Cathedral` legacy field label).
- **Superseded Story/Canon Notes:**
  - Kestrel's bespoke class `"Lone Blade"` (2026-11-22), Kestrel Mega-only-after-Morwen's-Ring rule, `END_GOLDEN_DAWN` Kestrel bond check, Day-6 `K8` continuity, Ch5 Valen Spire Sakuga (`:CH05_VALEN_SPIRE_SAKUGA`), Ch17 Nyx vs. Meridian Golurk framing, Ch05/Ch15/Ch20 pre-reboot CG captions (`cg_ch05_valen_glove_off`, `cg_ch15_morwen_nursery_echo`, `cg_ch20_valen_audience`), and pre-reboot difficulty notes referencing Valen/Voss/Quent/Kestrel.
  - Pre-reboot sprite forensic examples (`RIVAL_KESTREL`, `MERIDIAN_QUENT`, `MERIDIAN_DIRECTORATE`, `HOLLOW_*`) and legacy sprite locks (`CHAMPION_VALEN`, `ECHO_MORWEN`, `HOLLOW_*`) — all technical lessons remain preserved in active `art_and_animation_standards.md`.

---

## 2. Archived Pre-Reboot Act V Kestrel Gauntlet (`v4`–`v9`, 2026-12-09 to 2026-12-13)
*(Historical record of `117_Boss_KestrelK5Memory.rb` & `022_RebootAnimations_And_StoryCG.rb`; technical engine patterns like `:ECLIPSE_FINALIS`, live snapshot curtain `z = 100_020`, `PartyLineupEBDX#party`, `015_Bridge_DoublesAnimFix.rb`, and `025_SakugaCombatEngine.rb` remain active in `decisions_log.md` / `cutscenes_dialogue_audio.md`.)*
- **v4–v6:** Hidden Map `485` Sunken Reflection Vault / Basilica Crypts encounter (strictly pre-Festival `S156=OFF`, switches `970/971`), forced Set Mode, 4 live Present↔Past timeline conversions (`1A → 1B → 1C → 1D → 1E` with Kakashi-vs-Obito 12-strip glass-shear), 3-act Rejuv Damien/Nym intermission (`Adv Anim #1 → Pic Text Shatter CG → Adv Anim #2 → UNBOUND BLADE VS cut-in`), Phase 2 `6v6` Singles, and Phase 3 immediate continuation with Aegislash ("Morwen") using live mid-battle `MegaEvolution2` into `PF_AEGISLASH_ECLIPSE_{SHIELD,BLADE}`.
- **v7–v9:** Deterministic Past K1 split `[0,2,4]` / `[1,3,5]`, `[RIVAL_KESTREL_OVERDRIVE]` VS cut-in (`EBDX/VS/KESTREL_OVERDRIVE.png`), Tiempa-inspired battle refusal without literal time rewind, 3-shield-pip `bars: 3` Aegislash, Kestrel-only dialogue (no Juno), and suppression of empty EBDX `pbShowOpponent` textbox on `pbEndOfBattle`.
- **v10–v11:** Live Map `485`/`482` animations (`play_k5_overdrive_anim_1`/`_2`) using `act_k5_kestrel_unbound.png` + `pf_vfx_k5_orbs.png`; Kestrel Overdrive cut-in spoiler-free caption `"No more holding back — this is all I have!"`.

---

## 3. Archived Pre-Reboot Kestrel OST Iteration History (`v7`–`v15`, 2026-12-10 to 2026-12-13)
*(All general spectral, mixing, loop-seam, and DSP engineering standards extracted from these iterations remain active in `cutscenes_dialogue_audio.md` and `research_log.md`.)*
- **Music Split History:** `youtu.be/9heoRINbo0o` reference; GlitchxCity Silver GSC Rival v.II Remix (`Battle - Kestrel.ogg`, `LOOPSTART=3512760 / LOOPLENGTH=6016168`); brief Madame X remix test (`2026-12-10`, retired `2026-12-11` for original composition; false "ear-verified" claim corrected `2026-12-11`).
- **Original Composition Lineage:**
  - `v7`: FluidR3_GM 174 BPM (`Battle - Kestrel Last Stand.ogg`, diagnosed thin/tinny GM highs).
  - `v8`: Hybrid numpy/scipy + MuseScore_General_Full.sf3 170 BPM (`sub 41.7% / bass 27.8% / mid 25.1%`).
  - `v9`: 3-track suite (`compose_kestrel_v9_ost.py`: `Battle - Kestrel Echoes.ogg`, `Battle - Kestrel Last Stand.ogg`, `Mood - Kestrel Dawn.ogg`) + `tools/audio/check_loop_seams.py`.
  - `v10–v11`: Unified `Battle - Kestrel Unbound.ogg` (`compose_kestrel_v10_theme.py` 180 BPM; `v11` 176 BPM calibrated to GlitchxCity Top-3).
  - `v12–v15`: Ground-up 190 BPM `Fm → Gm +2st` 8-movement anthem (`compose_kestrel_v12_reboot.py` → `v13` → `v14` octave-folding/arp/kick-phase fixes → `v15` spectral warmth rebuild hitting `59.5%` Sub+Bass, `25.2%` LowMid, `0.154` Flatness, `1.28` Side, `-13.50 LUFS`, `LRA 12.4 LU`).

---

## 4. Archived Scrapped Rejuvenation-Exclusive Cameos (Purged `c4cf93e3`, 2026-12-06)
*(Per `https://rejuvenationgame.com/asset-usage-permissions`, Rejuvenation named NPCs, custom tracks, Battle UI, Aevian/Rift/Karma Pokémon, and Crests are strictly disallowed; all 172 `VENAM`, `MELIA`, and `ALEXANDRA` files were permanently purged. Only the 7 Reborn/Desolation Forefathers cameos — `Shelly`, `Amaria`, `Titania`, `Lin`, `Shiv`, `Nova`, `Garret` — remain active.)*
- **Scrapped Melia Form Audit (`2026-12-05`):** Audited 5 official V13.5/V14 forms (`trainer009`, `trainer165` Classic, `CharPosterMelia_2`, `trainer231` Archetype, `CharPosterMelia_4` Karma Files V14) + Squarespace CDN reference URLs.
- **Scrapped Alexandra Audit (`2026-12-05`):** `CharPosterAlexandra` Option A portrait + `vsPlayer198` cut-in + V5–V7 animation passes.
- **Scrapped Venam Audit (`2026-12-05`):** Updated late-game biker `trainer179` / `vsTrainer179` + eye-iris fix + Rejuv theme removal.
