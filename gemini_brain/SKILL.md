---
name: prismfall-brain
description: Shared institutional memory for Pokémon Prismfall — consolidates Reuben's likes/dislikes, locked creative & canon decisions, art/animation/portrait/battleback/UI/cutscene/audio standards, Claude collaboration rules, and technical VM/engine gotchas. Load before starting ANY Prismfall work or spawning any subagent.
---
# Pokémon Prismfall — Shared Brain (Master Index)

Load this skill before ANY Prismfall task. **Keep context lean:** read `index.jsonl` and `gemini_brain/CURRENT_HANDOFF.md` first, use symptom-driven `playbooks/*.md`, and load ONLY the specific `references/*.md` file(s) needed via `get_skill_resources` (or `gemini_brain/references/`).

> **Companion Single-Source Standards (load on demand):**
> - **`CANON.md` & `design/V8_SPEC.md`** — Built vs. v8 story ground truth (verified against live code by `tools/audit/v8_spec.py --check`).
> - **`prismfall-portrait-standard` (v3.1)** — Sole authority for Original Dialogue Portraits (base neutral `ID.png` first, Desolation/`JUNO` craft level, Greyscale Inner-Face Same-Face Gate, Periodic-Mixel Gate, strict OW/Portrait jurisdiction, 1-by-1 solo craft).
> - **`prismfall-map-v2`** — Grand Map Architecture Standard (`25×18` / `21×16` PCs, 4–6 row cliffs, `depthkit.py` cast shadows & AO, 1:2:3 skylines, Panoramas, `16×12` viewport framing, `PF-76` `mapgen/natural/` lock).
> - **`docs/kanban/PROTOCOL.md`** — Shared Gemini + Claude Living Kanban & Continuous Improvement protocol (`python3 -I docs/kanban/kanban.py`).

---

## ACTIVE STORY CANON & CAST ROSTER (`ACTIVE-REV2.1` — ONLY CANON!)
**HARD RULE (`BANNED`, Reuben 2026-12-20): Pre-reboot characters (`Kestrel`, `Valen`, `Morwen`, `Voss`, `Hesper`, `Meridian`, `Hollow`, `Octave`) are PERMANENTLY REMOVED FROM THE GAME. NEVER pitch, mention, or resurrect them in new quests, bosses, or memory! Historical logs live only in `references/archive_pre_reboot.md`.**

- **Protagonists:** `PLAYER_A`–`PLAYER_F` (6 playable looks; A/C/F locked, B/D/E open; iconic heroic look + visible adventure bag required)
- **Rivals & Core Allies:** **Reid**, **Tessa**, **Mila**, **Roman**, **Mina**, **Mentor Tove**, **Professor Larch**
- **Antagonists (The Directorate):** **Director Orin Vey** + 4 Lieutenants: **Fixer Ilana**, **Fixer Vex**, **Commander Hollis**, **Dr. Solis**
- **League & Vanguard:** **Champion Harlan** (Zygarde 10% → Complete), **Captain Astrid**, **Broker Maren**, **Radical Daro**
- **Fernveil (Hidden Village Hub, Maps 530–531):** **Chief Haru** (Mega Greninja), **Master Renzo**, **Kunoichi Mei**, **Illusionist Ren**, **Kage** (rogue ninja), **Genin Kai / Nori / Taro**, **Hana** (Cedar Job Board), **Old Bram** (Hollow-Oak Bank), **Pip** (Fern Press Café), **Tilo & Milo** (Twin Canopy Stall), **Elder Suki** (Healing Lodge / Move Relearner), **Disciple Kenji** (Kaito Dojo Envoy)
- **19 Wardens / Gym Leaders (Built Order — `001_Config.rb`):** 1 Dorian (Normal, `25`), 2 Tamsin (Bug, `30`), 3 Marisol (Water, `35`), 4 Rook (Electric, `40`), 5 Sahar (Ground, `44`), 6 Corvin (Poison, `48`), 7 Brann (Fire, `52`), 8 Kaito (Fighting, `55`), 9 Juno (Grass, `59`), 10 Anja (Ice, `63`), 11 Odessa (Flying, `67`), 12 Ilsa (Psychic, `70`), 13 Bastian (Rock, `74`), 14 Ysolde (Ghost, `78`), 15 Magnus (Steel, `82`), 16 Nyx (Dark, `85`), 17 Celestine (Fairy, `88`), 18 Sigrun (Dragon, `90`), Rowan (Postgame/Vigil)
- **Legendary Setpieces (Acts III–V):** Kyogre (Ch10 Whalebone Ice Vault), Groudon (Ch13 Darkglass Mine), Giratina (Ch14 Reverse Depths), Zekrom (Ch15 Strade Works Crucible), Reshiram (Ch18 Wyrmscar/Glass Dunes), Arceus & Zygarde Complete (Ch20 Crownhaven Prism Arena)

---

## Fast Navigation (`index.jsonl`, `playbooks/`, `references/`)

- **Manifest:** `index.jsonl` — 1-line-per-entry index (`id`, `kind`, `status`, `path`, `summary`, edges). Read this first!
- **Symptom Micro-Playbooks (`playbooks/`):**
  - `playbooks/handoff_and_rotation.md` — Turn-1 bootstrap, quiet milestone checkpointing, `check_brain.py` sync, and pre-compaction rotation.
  - `playbooks/map_bugs_and_arrivals.md` — `ARRIVAL`/`REACH`/`STANDON`, invisible walls, `mapgen/natural/` lock, story layers, `.npy`, flags.
  - `playbooks/sprite_pixel_hygiene.md` — `exact2x`, `semi=0`, real PNG, B2W2 anim QA, 5f back throw, portrait SSOT, NB3 & `GEMINI_API_KEY`.
  - `playbooks/git_push_triple_sync.md` — `/home/antigravity/pf_wt` push, `nlink == 1` triple-sync, never-stage files, Claude boundaries.
  - `playbooks/ruby_compile_and_api.md` — `RubyVM` compile check, Essentials v21.1 APIs, headless `mkxp-z`, `PBS/trainer_types_prismfall.txt`.
  - `playbooks/media_budget_and_subagents.md` — 0 MiB main-thread media law, subagents (`<= 2`, JPEG proofs), `nohup`, smart chat rotation.
- **Domain References (`references/`):** `user_preferences.md`, `art_and_animation_standards.md`, `maps_and_world_craft.md`, `cutscenes_dialogue_audio.md`, `collaboration_with_claude.md`, `technical_gotchas_and_tools.md`, `decisions_log.md`, `research_log.md` *(plus archives: `archive_pre_reboot.md` [`BANNED`] and `archive_ow_campaign_log.md`)*.

---

## Workspace & Paths Cheat Sheet
- **Repo (working copy — often messy):** `/home/antigravity/reuben12358/prismfall`
- **Clean push worktree (always push via this):** `/home/antigravity/pf_wt`
- **Repo Brain Mirror & Live Handoff:** `gemini_brain/`, `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md` (`python3 gemini_brain/scripts/check_brain.py --check`)
- **Live engine runner (Essentials v21.1 + EBDX + Gen 9 Pack, `512×384`):** `/home/antigravity/pf_engine_run/game/`
- **Aesthetic north star:** **Gen 5 Black 2/White 2** + **Pokémon Rejuvenation V14** craft + **Pokémon Desolation** dialogue portraits + **`@haopanyo`** animated stage tableaux.

---

## Non-Negotiable Domain Laws

### A. Canon, Ownership & Git Discipline
1. **Active Canon & Purged Bans (`ACTIVE-REV2.1`):** Follow `CANON.md` + `design/V8_SPEC.md`. Pre-reboot cast (`Kestrel, Valen, Morwen, Voss, Hesper, Meridian, Hollow, Octave`) and Rejuvenation named NPCs/tracks/Battle UI/Aevian/Rift/Karma/Crests (`Venam, Melia, Alexandra`) are **PERMANENTLY BANNED** (`c4cf93e3`). Rejuv `tilesets/autotiles` remain **ALLOWED** (never delete).
2. **Claude Ownership & Repo Boundaries:** Never edit Claude-owned paths (`plugins/`, `pbs/`, `story/` plot/switches/hooks, `design/`, `tools/`, `audio/gemini_cc0/`, `mapgen/ruby/`, `mapgen/flags.yaml`, `mapgen/puzzles/`, `mapgen/build.py`, `mapgen/rcompose.py`, `mapgen/layouts/story_*.py`, `mapgen/natural/`, `CANON.md`) without explicit handoff — propose via `gemini_recommends/YYYY-MM-DD_<topic>/PROPOSAL.md`. Never add GitHub Actions workflows without asking.
3. **Clean Push, Never-Stage & Truthfulness:** Subagents NEVER run `git`; push ONLY via `/home/antigravity/pf_wt` and report completion only after push + SHA verification. Always commit `mapgen/data/raw/*.npy` with map edits; never hard-code `/home/antigravity/pf_engine_run`; NEVER stage `maps_out/Data/MapInfos.rxdata`, `mapgen/ruby/021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, or partial-build `maps_out/trainers_needed.txt` shrinkage.
4. **Independent Graphic Triple-Sync:** Sync updated graphics as independent copies (`nlink == 1`, matching SHA-256) in `graphics/...`, `art/out/Graphics/...`, and `/home/antigravity/pf_engine_run/game/Graphics/...` (if present).

### B. Character Art, Sprites, Portraits & Locks
5. **Locked Approvals (`DO NOT ALTER`):** Never alter: 28/28 Velmoran Regional Forms (Waves 1–3), 12 locked Gym Leaders' approved BFs (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`; only `DORIAN, TAMSIN, MARISOL, SAHAR, JUNO, ODESSA, SIGRUN` open), Protagonists `PLAYER_A`, `PLAYER_C`, `PLAYER_F`, locked portraits **`JUNO`, `MILA`, `MINA`**, the 7 compliant Forefathers cameos (`Shelly, Amaria, Titania, Lin` [Reborn] + `Shiv, Nova, Garret` [Desolation] + 60 cameo OWs & `EBDX/VS/<NAME>.png`), or `prismfall_velmora.png`.
6. **B2W2 Battle Animation Craft:** Poised, SLOW B2W2 battle animations anchored on default pose (`1–2` postures, `0px` foot/head drift, pixel-locked body, `hold → move → settle → hold`, zero AI redraw on Frames 1–15, zero Python stick-arms, distinct silhouettes/rhythms per trainer).
7. **Pixel-Art Hygiene & Cast Craft:** `exact2x` nearest-neighbour, hard alpha (`semi == 0`), `0` orphan pixels, OW `Left == mirror(Right)` (`foot y=45`), real PNG magic bytes (NEVER WebP renamed `.png`), balanced gender/cast diversity, visible adventure bags on `PLAYER_A–F`.
8. **AI Image / NB3 Boundary & API-Key Gate:** Check `GEMINI_API_KEY` before ANY AI image-generation batch (if unset, remind Reuben to set up AI Studio credits with a spend cap). Never overwrite crisp `1px`-outline `80×80` B2W2 trainer sprites with downscaled NB3 illustrations — reserve NB3 for high-res layers (Panoramas, Story CGs, Field Battlebacks, Plates).
9. **OW/Portrait Jurisdiction, 1-by-1 Solo Craft & Portrait Standard v3.1:** OW/Portrait lane edits **ONLY** `graphics/Characters/` and `graphics/Portraits/` (**NEVER** `graphics/Trainers/` or displaying Battle Fronts in OW/Portrait studios). Craft strictly **1 character at a time** (zero factories/pack scripts/batch artist subagents). For all dialogue portrait rules (base neutral `ID.png` first, Desolation/`JUNO` craft grammar, Greyscale Inner-Face Same-Face Gate, Periodic-Mixel Gate, Warm Cream `#f6f0e0`), **`prismfall-portrait-standard` (v3.1) is the sole source of truth**.

### C. World, Maps, Battlebacks & UI
10. **Grand Map Architecture & `PF-76` Lock (`prismfall-map-v2`):** `25×18` / `21×16` Grand PCs (`pckit.py`), `4–6`-row cliffs, `depthkit.py` shadows & AO, sculpted voids, Panoramas, `16×12` camera framing. **NEVER** re-run old layout scripts on maps in `mapgen/natural/done.txt` or `standard.txt`.
11. **Story Layers & Reachability Integrity:** Re-run Claude's `story_*.py` layers before building; preserve event names and walkable arrival/actor tiles. Zero invisible walls, zero walkable props, `build.py --strict` + `reach.py` clean (`0` `STANDON`/`REACH`/`ARRIVAL`).
12. **Exact Stock UI Parity:** Match stock dimensions (`UI/statuses.png` = `44×144`, `UI/Battle/icon_statuses.png` = `44×128`, EBDX `moveSelButtons.png` = `396×1406`). Use `Prismfall::InternalUI.font` / `font_to_fit` and `[C]` key hints on UI work.
13. **Battlebacks & `@haopanyo` Tableaus:** Natural field battlebacks stay 100% padless (`WARN_RING` clean); `:FLOODED_DUNES` scrapped (`:WATER_SURFACE` carries Ch19). Stage tableaus follow `@haopanyo` low-angle 3/4 framing (`256×192` native `exact2x` `512×384`, `0` boil static architecture).

### D. Cutscenes, Dialogue & Audio
14. **In-Engine Cutscenes & Expressive Restraint:** ZERO `.ogv` movies — live `mkxp-z` choreography (`017_AdvancedAnimations.rb` / `025_SakugaCombatEngine.rb`) + single-frame Story CGs only. Portraits sit `0px` static, `<= 3` earned emotes/conversation, `:context` auto-facing.
15. **Dialogue Fidelity, Line Law & `WARNING:`-Only Narration:** Render `story/*.md` verbatim inside map layouts/playscripts; spoken dialogue elevation happens ONLY during deliberate, Claude-coordinated `story/*.md` passes (never touching plot outcomes, switches, choices, trainers, items, or coordinates). Enforce `<= 95` rendered chars / `<= 2` lines (`tools/audit/line_length.py`). ZERO `(bracketed stage directions)` or narration boxes in gameplay dialogue (only `WARNING: <reason>` allowed; full-bleed `cg_*.png` plates are the sole exception). Never imply the story knows which Pokémon the player uses.
16. **Audio & Soundtrack Law:** Battles keep authentic Pokémon/RPG battle music. Every audio file MUST be `44.1 kHz Stereo Ogg Vorbis q6` (`-14.0 LUFS` BGM, `<= -2.0 dBTP` master, sample-exact `LOOPSTART`/`LOOPLENGTH`; Essentials ignores `.mp3`). Report audio honestly as measured/spectrogram-audited only (agent cannot hear).

### E. Engine QA, Media Budget & Living Workflow
17. **0 MiB Main-Thread Media Budget (24 MiB Cap) & Subagent Isolation:** NEVER `view_file` images/videos or call `generate_image` in the main thread. Keep `<= 2` active subagents (`<= 1` mapgen); inspect visuals inside subagents via compact JPEG proofs (`80–180 KB`).
18. **Ruby Compile & Essentials v21.1 API Discipline:** Compile-check Ruby via `RubyVM::InstructionSequence.compile_file` (never `ruby -c` alone). Use v21.1 APIs (`$bag.has?(:ITEM)`, `Pokemon.play_cry(:SPECIES)`, `pfm_has?(:STORY_ITEM)`, strict boolean `IF(...)`, check `decision == 1` after `WildBattle.start`).
19. **Review Studios, Living Kanban & Research Capture:** Sync studios in Channels 1–5 (zero 1-off pages; `< 19.5 MB` local / full-res `gh-pages`). Follow `docs/kanban/PROTOCOL.md` (`python3 -I docs/kanban/kanban.py`, publish `kanban.html` to `gh-pages` when updated). Distill research into `references/research_log.md`, sync `prismfall-brain` via `update_skill`, mirror to `gemini_brain/`, and run `check_brain.py --check`.