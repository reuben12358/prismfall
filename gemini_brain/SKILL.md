---
name: prismfall-brain
description: Shared institutional memory for Pokémon Prismfall — consolidates Reuben's likes/dislikes, locked creative & canon decisions, art/animation/portrait/battleback/UI/cutscene/audio standards, Claude collaboration rules, and technical VM/engine gotchas distilled from ~356 subagent runs, 86 proposals, and 60+ review studios. Load before starting ANY Prismfall work or spawning any subagent.
---
# Pokémon Prismfall — Shared Brain (Master Index)

Load this skill before ANY Prismfall task. **Keep context lean:** read `index.jsonl` (tiny 1-line-per-entry manifest) and `gemini_brain/CURRENT_HANDOFF.md` first, use short symptom-driven `playbooks/*.md` for common workflows, and load ONLY the specific `references/*.md` file(s) you need via `get_skill_resources` (or `gemini_brain/references/`).

> **Companion Skills (load alongside this brain when relevant):**
> - **`prismfall-handoff`** — Milestone wrap-up, `gemini_brain/CURRENT_HANDOFF.md` checkpointing, `check_brain.py` validation, and 1-turn fresh-chat bootstrap (replaces `/compact`).
> - **`prismfall-map-v2`** — Grand Map Architecture Standard (25×18 / 21×16 PCs, 4–6 row cliffs, `depthkit.py` cast shadows & AO, 1:2:3 tall skylines, Panoramas, 16×12 viewport framing).
> - **`prismfall-portrait-standard`** — Desolation FaceWindowVX close-up 3/4 portrait style & **1-portrait policy for non-main cast**.
> - **`work-efficiently`** — Quota-saving v2.35 batching rule (also always-on in repo root `GEMINI.md` and Law 28 below).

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
  - `playbooks/media_budget_and_subagents.md` — 0 MiB main-thread media law, subagents (`<= 2`, JPEG proofs), `nohup`, milestone rotation.
- **Domain References (`references/`):** `user_preferences.md`, `art_and_animation_standards.md`, `maps_and_world_craft.md`, `cutscenes_dialogue_audio.md`, `collaboration_with_claude.md`, `technical_gotchas_and_tools.md`, `decisions_log.md`, `research_log.md` *(plus `archive_pre_reboot.md` — `BANNED` historical archive ONLY)*.

---

## Workspace & Paths Cheat Sheet
- **Repo (working copy — often messy):** `/home/antigravity/reuben12358/prismfall` (always-on `GEMINI.md` at root)
- **Clean push worktree (always push via this):** `/home/antigravity/pf_wt` (`git -C /home/antigravity/pf_wt fetch origin` before staging/committing/pushing).
- **Repo Brain Mirror & Live Handoff:** `gemini_brain/`, `gemini_brain/index.jsonl`, and `gemini_brain/CURRENT_HANDOFF.md` (validate with `python3 gemini_brain/scripts/check_brain.py --check`).
- **Live engine runner (Essentials v21.1 + EBDX + Gen 9 Pack, `512×384`):** `/home/antigravity/pf_engine_run/game/`
- **Aesthetic north star:** **Gen 5 Black 2/White 2** + **Pokémon Rejuvenation V14** craft + **Pokémon Desolation** dialogue portraits + **`@haopanyo`** animated stage tableaux.

---

## Top Non-Negotiable Laws (Read Every Time)

### Ownership, Git & Collaboration
1. **Respect Claude-owned paths:** Coordinate changes to `plugins/`, `pbs/`, `story/` (plot/switches/hooks), `design/`, `tools/`, `audio/gemini_cc0/`, `mapgen/ruby/` via Claude's explicit handoffs in `gemini_recommends/REVIEW.md` / `TODO_QUOTA.md` or new `gemini_recommends/YYYY-MM-DD_<topic>/PROPOSAL.md`.
2. **Only claim what is pushed.** Never announce assets or fixes as "installed" until pushed to `origin/main` and verified.
3. **Sync every graphic asset** as independent copies (`nlink == 1`, SHA-256 identical) in `graphics/...`, `art/out/Graphics/...` (and `/home/antigravity/pf_engine_run/game/Graphics/...` if present).
4. **Always commit `mapgen/data/raw/*.npy` with map changes**, never hard-code `/home/antigravity/pf_engine_run` in layouts (`os.environ.get('PRISMFALL_GFX', ...)`), and never stage `MapInfos.rxdata`, `021_QuietWard.rb`, or partial-build `maps_out/trainers_needed.txt` shrinkage.
5. **Subagents never run `git`**; the parent orchestrator verifies, commits, and pushes via `/home/antigravity/pf_wt`. Keep `<= 2` active subagents (`<= 1` doing mapgen at a time).

### Character Art, Portraits & Cameos
6. **Non-main cast = ONE portrait (`ID.png`).** Only main cast in `014_Portraits.rb` gets expression sets. Desolation close-up 3/4 framing (`>= 79%` opaque fill).
7. **Cameo art locks & Rejuv compliance:** Never touch the 7 compliant Forefathers cameos (`Shelly`, `Amaria`, `Titania`, `Lin` [Reborn] + `Shiv`, `Nova`, `Garret` [Desolation]), the 60 cameo OW sprites, `EBDX/VS/<NAME>.png`, or pre-existing `JUNO` art. (`BANNED`: Rejuv named NPCs `Venam`, `Melia`, `Alexandra` permanently purged `c4cf93e3`; Rejuv `tilesets/autotiles` remain ALLOWED.)
8. **Personalized, basic, cool, SLOW B2W2 battle animations from default pose:** Game Freak B2W2 Movement-Economy (`1–2` postures, `0px` foot/head drift, pixel-locked body, `hold → move → settle → hold`), radically distinct silhouettes/rhythms per trainer (zero generic sways or repeated Poké Ball templates; never copy mainline poses 1:1).
9. **Strict pixel-art hygiene & NB3 boundary:** Native resolution doubled `exact2x` nearest-neighbour, hard alpha (`0` or `255`, `semi == 0`), `0` orphan pixels, OW `Left == mirror(Right)` (`foot y=45`), real PNG (NEVER WebP renamed `.png`). Never overwrite crisp `1px`-outline `80×80` trainer sprites with downscaled NB3 illustrations; reserve NB3 for high-res illustrated layers (Panoramas, Story CGs, Field Battlebacks, Plates). Maintain balanced ~50/50 gender ratios, cast diversity, and visible adventure bags on all playable protagonists.
10. **Never alter `prismfall_velmora.png`** (Town Map). Note: `:FLOODED_DUNES` is scrapped (`:WATER_SURFACE` carries Ch19).

### World, Maps & UI
11. **Follow `prismfall-map-v2` on every map:** `25×18` / `21×16` Grand PCs, `4–6`-row cliffs, `depthkit.py` cast shadows & AO, sculpted interior voids, organic coastlines, `16×12` camera framing.
12. **Respect Claude's story layers (`story_*.py`):** Always re-run layers before building; preserve event names and walkable arrival/actor tiles.
13. **Zero invisible walls & zero `STANDON` / `REACH` / `ARRIVAL` bugs.**
14. **Exact stock UI sizes** matching base files (`UI/statuses.png` = `44×144`, `UI/Battle/icon_statuses.png` = `44×128`, EBDX `moveSelButtons.png` = `396×1406`).
15. **Battlebacks stay padless on natural fields** (pass `WARN_RING`) and Frozen-Lake-aligned on arenas. Stage tableaux follow `@haopanyo` low-angle 3/4 framing (`256×192` native `exact2x` `512×384`, `0` boil static architecture).

### Cutscenes, Dialogue & Audio
16. **In-engine cutscenes only — ZERO `.ogv` movies.**
17. **Expressive Dialogue = "Natural Restraint":** Portraits `0px` static, `<= 3` earned emotes per conversation, `:context` auto-facing.
18. **Never paraphrase canon scripts & ZERO `(bracketed stage directions)` inside spoken dialogue boxes.**
19. **Soundtrack law:** Battle music = authentic Pokémon/RPG battle music; audio files MUST be `44.1 kHz Stereo Ogg Vorbis q6` (`-14 LUFS`, `<= -2.0 dBTP` master, exact `LOOPSTART`/`LOOPLENGTH`).

### Verification, QA & Workflow
20. **0 MiB inline media in main thread (24 MiB Thread-Brick Law):** Visually inspect output ONLY inside focused subagents (`<= 2` active) via compact JPEG proof sheets (`~80–180 KB`). NEVER `view_file` images/videos or call `generate_image` in the main orchestrator thread.
21. **Compile-check Ruby scripts properly** via `RubyVM::InstructionSequence.compile_file` (never rely on `ruby -c` alone).
22. **Essentials v21.1 API discipline:** `$bag.has?(:ITEM)`, `Pokemon.play_cry(:SPECIES)`, `pfm_has?(:STORY_ITEM)`, strict boolean `IF(...)`, check `decision == 1` after `WildBattle.start`.
23. **Studio Sync, Remote VM & Research Capture:** Keep review studios synced in Channels 1–5 (zero 1-off pages; 100% inline base64 images + `< 19.5 MB` local / full-res `gh-pages`). Never tell Reuben to open `localhost` or paste/upload files. Distill any research request into `references/research_log.md`, re-save `prismfall-brain`, mirror to `gemini_brain/`, and run `check_brain.py --check`.
24. **Be concise, use clickable `file://` links**, and do NOT re-summarize an artifact in chat after writing it.
25. **Locked Approvals (`LOCKED` — DO NOT ALTER):** All 28/28 Velmoran Regional Forms (Waves 1–3), 12 approved Gym Leaders (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`; only `DORIAN, TAMSIN, MARISOL, SAHAR, JUNO, ODESSA, SIGRUN` open), and Protagonists `PLAYER_A`, `PLAYER_C`, `PLAYER_F`.
26. **NB3 Plan-Credits Reminder (Law 33):** Before ANY AI image-generation art batch, check whether `GEMINI_API_KEY` is set; if not, remind Reuben to set up AI Studio credits with a spend cap first. Never add GitHub Actions workflows without asking.
27. **Active Canon Law (`BANNED` list, 2026-12-20):** ONLY use Story Reboot Rev 2.1 cast & lore above. Pre-reboot characters (`Kestrel`, `Valen`, `Morwen`, `Voss`, `Hesper`, `Meridian`, `Hollow`, `Octave`) are permanently removed and MUST NEVER be referenced for new content.
28. **Work Efficiently (v2.35 Batching Rule, 2026-12-20):** Every turn re-sends the whole conversation, so batch: in each turn, issue in parallel every independent search, read and edit or write you need next. Run all independent search operations at once; read all needed files (data, documents, references, source) in the same turn; read whole files within the max limit of your tool to read files, otherwise substantial ranges per read, plus the top of the file (for headers) if you may edit it; create or edit all files in one turn. In the shell, chain dependent steps with && and independent checks with ; so execution, validation, and status or diff checks happen in a single command across all affected targets; when a command fails, fix all reported errors before re-running. Never one call per turn; never repeat a search or re-read content you already know that hasn't changed. Working efficiently never means skipping checks to save turns; don't re-run passing tests or diffs without new edits.
29. **Durable Memory & Smart Chat Rotation (No Routine `/compact`, updated 2026-12-21):** Never rely on `/compact` as normal workflow on Prismfall (lossy compaction erodes hard locks, ownership paths, `S1xx`/`V1xx` IDs, sprite dimensions, sync status, and subtle review feedback). Keep durable state in skills (`prismfall-brain`, `prismfall-handoff`) and `gemini_brain/CURRENT_HANDOFF.md`. **Work continuously across multiple milestones in the same chat** (do NOT force a chat switch after every milestone!): after each pushed milestone, silently/cleanly update `CURRENT_HANDOFF.md` (+ `check_brain.py --check`) and keep going. **Proactively warn Reuben and provide a 1-line fresh-chat starter prompt ONLY when the thread is genuinely getting heavy / close to compaction** (or if Reuben explicitly asks to wrap up). Use `/compact` ONLY as an emergency measure to finish pushing mid-task before rotating.
30. **Uncompromising Craft, Authentic Research & Honest Pushback (`LOCKED`, 2026-12-21 — always-on in `GEMINI.md`):** Never take shortcuts, never skimp on details, and always give 100% effort. **Quality over speed, always** — bad/rushed work is net-negative rework. On **every** research request, do 100% authentic first-principles due diligence against primary sources, real files/code/frames/data, and trade-offs — NEVER cut corners or hand back shallow "glossaries". **Never be a yes-man:** push back, disagree directly when Reuben's premise, plan, or call is flawed/suboptimal, explain why with evidence, and advocate for what is genuinely best.