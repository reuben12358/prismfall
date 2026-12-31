---
name: prismfall-brain
description: Shared institutional memory for Pokémon Prismfall — consolidates Reuben's likes/dislikes, locked creative & canon decisions, art/animation/portrait/battleback/UI/cutscene/audio standards, Claude collaboration rules, and technical VM/engine gotchas distilled from ~356 subagent runs, 86 proposals, and 60+ review studios. Load before starting ANY Prismfall work or spawning any subagent.
---
# Pokémon Prismfall — Shared Brain (Master Index)

Load this skill before ANY Prismfall task. **Keep context lean:** read `index.jsonl` (tiny 1-line-per-entry manifest) and `gemini_brain/CURRENT_HANDOFF.md` first, use short symptom-driven `playbooks/*.md` for common workflows, and load ONLY the specific `references/*.md` file(s) you need via `get_skill_resources` (or `gemini_brain/references/`).

> **Companion Skills (load alongside this brain when relevant):**
> - **`prismfall-handoff`** — Milestone wrap-up, `gemini_brain/CURRENT_HANDOFF.md` checkpointing, `check_brain.py` validation, and 1-turn fresh-chat bootstrap (replaces `/compact`).
> - **`prismfall-map-v2`** — Grand Map Architecture Standard (25×18 / 21×16 PCs, 4–6 row cliffs, `depthkit.py` cast shadows & AO, 1:2:3 tall skylines, Panoramas, 16×12 viewport framing).
> - **`prismfall-portrait-standard`** — Original Prismfall Dialogue-Portrait Standard (v3): study Desolation (`SHIV/NOVA/GARRET`) & `JUNO` art level (tight close-up, `#000000`/ink-dark lashes & occlusion, zero blind Python face-repainting) to build 100% original Prismfall characters strictly 1-by-1 (zero reskins, strict OW/Portrait jurisdiction, **1-portrait policy for non-main cast**).
> - **`work-efficiently`** — Quota-saving v2.35 batching rule (always-on in repo root `GEMINI.md`; strictly about parallel tool batching, never skipping craft or checks).

---

## ACTIVE STORY CANON & CAST ROSTER (`ACTIVE-REV2.1` — ONLY CANON!)
**HARD RULE (`BANNED`, Reuben 2026-12-20): Pre-reboot characters (`Kestrel`, `Valen`, `Morwen`, `Voss`, `Hesper`, `Meridian`, `Hollow`, `Octave`) are PERMANENTLY REMOVED FROM THE GAME. NEVER pitch, mention, or resurrect them in new quests, bosses, or memory! Historical logs live only in `references/archive_pre_reboot.md`.**

- **Protagonists:** `PLAYER_A`–`PLAYER_F` (6 playable looks; A/C/F locked, B/D/E open; iconic heroic look + visible adventure bag required)
- **Rivals & Core Allies:** **Reid**, **Tessa**, **Mila**, **Roman**, **Mina**, **Mentor Tove**, **Professor Larch**
- **Antagonists (The Directorate):** **Director Orin Vey** + 4 Lieutenants: **Fixer Ilana**, **Fixer Vex**, **Commander Hollis**, **Dr. Solis**
- **League & Vanguard:** **Champion Harlan** (Zygarde 10% → Complete), **Captain Astrid**, **Broker Maren**, **Radical Daro**
- **Fernveil (Hidden Village Hub, Maps 530–531):** **Chief Haru** (Mega Greninja), **Master Renzo**, **Kunoichi Mei**, **Illusionist Ren**, **Kage** (rogue ninja), **Genin Kai / Nori / Taro**, **Hana** (Cedar Job Board), **Old Bram** (Hollow-Oak Bank), **Pip** (Fern Press Café), **Tilo & Milo** (Twin Canopy Stall), **Elder Suki** (Healing Lodge / Move Relearner), **Disciple Kenji** (Kaito Dojo Envoy)
- **19 Wardens / Gym Leaders:** Kaito (Fighting), Dorian (Normal, Meloetta), Tamsin (Bug), Marisol (Water), Rook (Electric), Sahar (Ground), Corvin (Poison), Brann (Fire), Juno (Grass), Anja (Ice), Odessa (Flying), Ilsa (Psychic), Bastian (Rock), Ysolde (Ghost), Magnus (Steel), Nyx (Dark), Celestine (Fairy), Sigrun (Dragon), Rowan (Postgame/Vigil)
- **Legendary Setpieces (Acts III–V):** Kyogre (Ch10 Whalebone Ice Vault), Groudon (Ch13 Darkglass Mine), Giratina (Ch14 Reverse Depths), Zekrom (Ch15 Strade Works Crucible), Reshiram (Ch18 Wyrmscar/Glass Dunes), Arceus & Zygarde Complete (Ch20 Crownhaven Prism Arena)

---

## Fast Navigation (`index.jsonl`, `playbooks/`, `references/`)

- **Manifest:** `index.jsonl` — 1-line-per-entry index (`id`, `kind`, `status`, `path`, `summary`, edges). Read this first instead of opening large `.md` files!
- **Symptom Micro-Playbooks (`playbooks/`):**
  - `playbooks/map_bugs_and_arrivals.md` — `ARRIVAL`/`REACH`/`STANDON`, invisible walls, story layers, `.npy`, flags.
  - `playbooks/sprite_pixel_hygiene.md` — `exact2x`, `semi=0`, real PNG, B2W2 anim QA, 5f back throw, 1-portrait, NB3 & `GEMINI_API_KEY`.
  - `playbooks/git_push_triple_sync.md` — `/home/antigravity/pf_wt` push, `nlink == 1` triple-sync, never-stage files, Claude boundaries.
  - `playbooks/ruby_compile_and_api.md` — `RubyVM` compile check, Essentials v21.1 APIs, headless `mkxp-z`, `PBS/trainer_types_prismfall.txt`.
  - `playbooks/media_budget_and_subagents.md` — 0 MiB main-thread media law, subagents (`<= 2`, JPEG proofs), `nohup`, smart chat rotation.
- **Domain References (`references/`):** `user_preferences.md`, `art_and_animation_standards.md`, `maps_and_world_craft.md`, `cutscenes_dialogue_audio.md`, `collaboration_with_claude.md`, `technical_gotchas_and_tools.md`, `decisions_log.md`, `research_log.md` *(plus `archive_pre_reboot.md` — `BANNED` historical archive ONLY)*.

---

## Workspace & Paths Cheat Sheet
- **Repo (working copy — often messy):** `/home/antigravity/reuben12358/prismfall` (always-on `GEMINI.md` at root)
- **Clean push worktree (always push via this):** `/home/antigravity/pf_wt` (`git -C /home/antigravity/pf_wt fetch origin` before staging/committing/pushing).
- **Repo Brain Mirror & Live Handoff:** `gemini_brain/`, `gemini_brain/index.jsonl`, and `gemini_brain/CURRENT_HANDOFF.md` (validate with `python3 gemini_brain/scripts/check_brain.py --check`).
- **Live engine runner (Essentials v21.1 + EBDX + Gen 9 Pack, `512×384`):** `/home/antigravity/pf_engine_run/game/`
- **Aesthetic north star:** **Gen 5 Black 2/White 2** + **Pokémon Rejuvenation V14** craft + **Pokémon Desolation** dialogue portraits + **`@haopanyo`** animated stage tableaux.

---

## Top 20 Non-Negotiable Domain Laws
*(Core behavioral startup rules live always-on in repo root `GEMINI.md` — **#1 Uncompromising Craft, Quality Over Speed, 100% Authentic Research [zero shallow glossaries] & Honest Non-Yes-Man Pushback**, **#2 Work Efficiently [tool batching only]**, **#3 Durable Memory & Smart Chat Rotation [stay across milestones; warn only near compaction; no routine `/compact`]**, and **#4 Project Orchestrator Auto-Bootstrap**.)*

### A. Canon, Ownership & Git Discipline
1. **Active Canon & Purged Bans (`ACTIVE-REV2.1`):** ONLY use Story Reboot Rev 2.1 cast & lore above. Pre-reboot cast (`Kestrel, Valen, Morwen, Voss, Hesper, Meridian, Hollow, Octave`) and Rejuvenation named NPCs/tracks/Battle UI/Aevian/Rift/Karma/Crests (`Venam, Melia, Alexandra`) are **PERMANENTLY BANNED** (`c4cf93e3`). Rejuv `tilesets/autotiles` remain **ALLOWED** (never delete).
2. **Claude Ownership & Repo Boundaries:** Never directly edit Claude-owned paths (`plugins/`, `pbs/`, `story/` plot/switches/hooks, `design/`, `tools/`, `audio/gemini_cc0/`, `mapgen/ruby/`, `mapgen/flags.yaml`, `mapgen/puzzles/`, `mapgen/build.py`, `mapgen/layouts/story_*.py`) without an explicit handoff in `TODO_QUOTA.md` / `REVIEW.md` — propose cross-boundary work via `gemini_recommends/YYYY-MM-DD_<topic>/PROPOSAL.md`. Never add GitHub Actions workflows without asking.
3. **Clean Push, Never-Stage & Truthfulness:** Subagents NEVER run `git`; the orchestrator verifies, commits, and pushes via `/home/antigravity/pf_wt`. Only report work as installed/complete **after** pushing to `origin/main` and verifying. Always commit `mapgen/data/raw/*.npy` with map changes, never hard-code `/home/antigravity/pf_engine_run` in layouts (`os.environ.get('PRISMFALL_GFX', ...)`), and NEVER stage `maps_out/Data/MapInfos.rxdata`, `mapgen/ruby/021_QuietWard.rb`, `prismfall_velmora.png`, or partial-build `maps_out/trainers_needed.txt` shrinkage.
4. **Independent Graphic Triple-Sync:** Sync every updated graphic as independent copies (`nlink == 1`, matching SHA-256) in `graphics/...`, `art/out/Graphics/...`, and `/home/antigravity/pf_engine_run/game/Graphics/...` (if present).

### B. Character Art, Sprites, Portraits & Locks
5. **Locked Approvals (`DO NOT ALTER`):** Never alter: all 28/28 Velmoran Regional Forms (Waves 1–3), 12 locked Gym Leaders (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`; only `DORIAN, TAMSIN, MARISOL, SAHAR, JUNO, ODESSA, SIGRUN` open), Protagonists `PLAYER_A`, `PLAYER_C`, `PLAYER_F`, pre-existing `JUNO` portraits/OW, the 7 compliant Forefathers cameos (`Shelly, Amaria, Titania, Lin` [Reborn] + `Shiv, Nova, Garret` [Desolation] + their 60 cameo OWs & `EBDX/VS/<NAME>.png`), or `prismfall_velmora.png` (Town Map).
6. **B2W2 Battle Animation Craft (NanoBanana Coherent Sheets + Blind Slicer ONLY):** Personalized, poised, natural B2W2 battle animations anchored on each character's personality and proportions (`0px` foot skating, natural weight & follow-through, `hold → move → settle → hold`, radically distinct silhouettes/rhythms per trainer — never generic sways, repeated Poké Ball templates, 1:1 mainline copies, or mid-action `×2` 6fps stutter). Generate coherent multi-frame sheets (`3×3` overlapping pairs for `24f` `3840×160` ON 1s @ `15.0 fps`, or `4×4` `16f`) visually in NanoBanana (`generate_image`) and unpack ONLY through the single frozen read-only blind mechanical slicer.
7. **Pixel-Art Hygiene & Cast Craft:** Native resolution doubled `exact2x` nearest-neighbour, hard alpha (`0` or `255`, `semi == 0`), `0` orphan pixels, OW `Left == mirror(Right)` (`foot y=45`), real PNG magic bytes (NEVER WebP renamed `.png`). Maintain balanced ~50/50 gender ratios, cast diversity, and visible adventure bags on all playable protagonists (`PLAYER_A–F`).
8. **ABSOLUTE ZERO CODE-GENERATED PIXEL ART LAW (NanoBanana / Image-Gen ONLY — Reuben Final Ultimatum, 2026-12-31):** **ONLY NanoBanana (`generate_image`) or an equivalent visual image-generation tool may create, draw, redraw, or edit ANY pixel art, sprite, face, eye, blink, mouth, scar, Poké Ball, limb, or animation frame.** **PERMANENTLY BANNED:** ANY Python/PIL/grid/coordinate-dict/`putpixel`/`ImageDraw`/ASCII pixel drawing, "surgical pixel touch-up", or per-character `extract_<name>.py` / `build_<name>.py` painting scripts. Unpack sheets ONLY via the ONE frozen read-only (`chmod 444`) character-blind mechanical slicer (`slice_nanobanana_sheet.py` / `extract_flipbook_4x4.py`). If ANY detail looks wrong after slicing, fix it **ONLY visually in NanoBanana** — NEVER paint a pixel in code. (Also check `GEMINI_API_KEY` before external API batches.)
9. **Original Portrait Standard v3, Strict OW/Portrait Jurisdiction & 1-by-1 Solo Craft (`prismfall-portrait-standard`, Reuben 2026-12-27 / 12-31):** OW/Portrait art lane edits **ONLY** `graphics/Characters/` and `graphics/Portraits/` (**NEVER** edit `graphics/Trainers/` or display Battle Fronts in OW/Portrait studios). Craft strictly **1 character at a time** (zero multi-character pack scripts, zero shared doll helpers, zero batch artist subagents). Study **what makes Desolation (`SHIV/NOVA/GARRET`) and `JUNO` look awesome** (tight face-and-collar close-up `~78%–98%` fill, `6–7px` anime eyes with `#000000`/ink-dark lashes & `#ffffff` catchlights, tight brows, layered hair locks w/ dark interior creases, full `0..255` contrast) and apply that craft level to **100% original Prismfall characters** via **NanoBanana (`generate_image`) + pure mechanical extraction ONLY** (**NEVER pass `SHIV/NOVA/GARRET` in `ImagePaths` to reskin them**; **PERMANENTLY BAN** `0% #000000` portrait rules, median-blur downsampling, and ANY Python/code pixel painting). Non-main cast gets **exactly ONE portrait (`ID.png`)**; main cast (`014_Portraits.rb`) gets base neutral approved first before 1-by-1 expressions.

### C. World, Maps, Battlebacks & UI
10. **Grand Map Architecture (`prismfall-map-v2`):** `25×18` / `21×16` Grand PCs (`pckit.py`), `4–6`-row cliffs, `depthkit.py` cast shadows & AO, sculpted interior voids, organic coastlines, Parallax Panoramas, and `16×12` (`512×384`) camera framing.
11. **Story Layers & Reachability Integrity:** Always re-run Claude's `story_*.py` layers before building; preserve event names and walkable arrival/actor tiles. Zero invisible walls, zero walkable props, and zero `STANDON` / `REACH` / `ARRIVAL` bugs (`build.py --strict` + `reach.py` clean).
12. **Exact Stock UI Parity:** Match exact stock base dimensions (`UI/statuses.png` = `44×144`, `UI/Battle/icon_statuses.png` = `44×128`, EBDX `moveSelButtons.png` = `396×1406`).
13. **Battlebacks & `@haopanyo` Tableaus:** Natural field battlebacks stay 100% padless (pass `WARN_RING`) and arenas stay Frozen-Lake-aligned (`:FLOODED_DUNES` is scrapped; `:WATER_SURFACE` carries Ch19). Stage tableaus follow `@haopanyo` low-angle 3/4 framing (`256×192` native `exact2x` `512×384`, `0` boil static architecture).

### D. Cutscenes, Dialogue & Audio
14. **In-Engine Cutscenes & Expressive Restraint:** ZERO `.ogv` movies — live `mkxp-z` choreography (`017_AdvancedAnimations.rb` / `025_SakugaCombatEngine.rb`) + single-frame Story CGs only. Dialogue portraits sit `0px` static, `<= 3` earned emotes per conversation, `:context` auto-facing.
15. **Dialogue Fidelity, Elevation Boundary & `WARNING:`-Only Narration:** Never paraphrase or reword `story/*.md` lines inside map layouts, playscripts, or cutscenes (render verbatim); spoken dialogue elevation happens ONLY during deliberate, Claude-coordinated `story/*.md` passes (never touching plot outcomes, switches, choices, trainers, items, or coordinates). ZERO `(bracketed stage directions)` or narration boxes in gameplay dialogue (only `WARNING: <reason>` is allowed; dedicated full-bleed `cg_*.png` plates are the sole exception for brief nameless scene-setting captions).
16. **Audio & Soundtrack Law:** Pokémon battles keep authentic Pokémon/RPG battle music. Every audio file MUST be `44.1 kHz Stereo Ogg Vorbis q6` (`-14.0 LUFS` BGM, `<= -2.0 dBTP` master, sample-exact `LOOPSTART`/`LOOPLENGTH`; Essentials v21.1 ignores `.mp3`). Report audio honestly as measured/spectrogram-audited only (agent cannot hear audio).

### E. Engine QA, Media Budget & Workflow Hygiene
17. **0 MiB Main-Thread Media Budget (24 MiB Cap) & Subagent Isolation:** NEVER `view_file` images/videos or call `generate_image` in the main orchestrator thread. Keep `<= 2` active subagents (`<= 1` doing mapgen at a time); inspect visuals strictly inside subagents via compact JPEG proof sheets (`~80–180 KB`).
18. **Ruby Compile & Essentials v21.1 API Discipline:** Always compile-check Ruby via `RubyVM::InstructionSequence.compile_file` (never `ruby -c` alone). Use v21.1 APIs (`$bag.has?(:ITEM)`, `Pokemon.play_cry(:SPECIES)`, `pfm_has?(:STORY_ITEM)`, strict boolean `IF(...)`, check `decision == 1` after `WildBattle.start`).
19. **Review Studios, Living Kanban & Research Capture:** Sync review studios in Channels 1–5 (zero 1-off pages; inline base64, `< 19.5 MB` local / full-res `gh-pages`). Maintain the shared **Living Kanban Board** (`docs/kanban/board.json` via `python3 -I docs/kanban/kanban.py`, protocol in `docs/kanban/PROTOCOL.md`, live at `https://reuben12358.github.io/prismfall/kanban.html`): log every discovered bug/task and proactive evidence-backed improvement (`<= 3` unsolicited improvements/milestone, deduplicated, tagged `kind` & `prio`), move/archive cards in the same commit you complete work, and publish `kanban.html` on `gh-pages` when updated. Never tell Reuben to open `localhost` or paste/upload files. Distill every research request into `references/research_log.md`, persist `prismfall-brain` via `update_skill`, mirror to `gemini_brain/`, and run `check_brain.py --check`.
20. **Concise Output & Artifact Links:** Keep responses concise with clickable `file://` links, and do NOT re-summarize an artifact in chat after writing it.