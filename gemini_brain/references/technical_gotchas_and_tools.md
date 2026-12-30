# Technical Gotchas, QA Commands & Tool Inventory
**Status:** `ACTIVE-REV2.1` | **Playbooks:** `playbooks/ruby_compile_and_api.md`, `playbooks/media_budget_and_subagents.md`

Hard-won debugging lessons distilled from ~1,720 subagent task logs and repo integration audits. Read this BEFORE writing scripts or running QA so you never hit the same bug twice.

---

## 1. Python & Shell Environment Gotchas
- **Two Python interpreters on this VM:**
  - **`/usr/bin/python3`** — has `PyYAML` (`yaml`), `PIL`, `numpy`, etc. **ALWAYS use `/usr/bin/python3 -I`** for `mapgen/build.py`, `mapgen/reach.py`, `tools/check_map_events.py`, `tools/check_art_wiring.py`.
  - **`/opt/pyenv/shims/python3`** — has **Playwright** (`playwright`), lacks system `yaml`. Use this for studio HTML QA screenshots.
- **NEVER run broad `rg` over `/home/antigravity/pf_engine_run/`** — it hangs crawling thousands of unpacked assets/sprites. Scope searches to `/home/antigravity/pf_wt` or specific subdirectories.
- **Glob map files as `Map[0-9]*.rxdata`** (never `Map*.rxdata`, which matches `MapInfos.rxdata`!).
- **Path gotchas:**
  - Maps catalog is `design/maps.json` (NOT `mapgen/data/maps.json`).
  - `render.render_map` does NOT exist — render map previews via `mapgen/build.py` (drop `--no-preview` → `maps_out/previews/NNN_*.png`).
  - Never hard-code `/home/antigravity/pf_engine_run` in `mapgen/layouts/*.py`; always use `os.environ.get('PRISMFALL_GFX', ...)`.

---

## 2. Ruby, Essentials v21.1 & EBDX Engine Gotchas
1. **`ruby -c` MISSES `"Invalid next"`!** `next` outside a loop/block fails at **compile stage**, not parse stage. Always verify event scripts by wrapping in `def _pf_check; <code>; end` and running `RubyVM::InstructionSequence.compile(src)`! (Bundled checker: `scripts/check_scripts.py` inside `prismfall_brain/`).
2. **Essentials v21.1 deprecated/missing calls (our maps bypass RMXP's script compiler!):**
   - `pbHasItem?(:X)` → **DOES NOT EXIST** at runtime. Use **`$bag.has?(:X)`** for PBS items, or **`pfm_has?(:X)`** for Prismfall story items (e.g. `:SPLITTER_CASING`, not `:SPLITTERCASING`).
   - `pbPlayCry(:SPECIES)` → **DOES NOT EXIST** in v21.1. Use **`Pokemon.play_cry(:SPECIES)`**.
   - `pfm_gym_win` → **DOES NOT EXIST**; drop it.
3. **Unnamed switches silently disable event pages:** In Essentials v21.1, a page conditioned on switch `N` NEVER activates if `system_prismfall.txt` / `System.rxdata` has no name for switch `N`. Every switch/variable MUST be registered in `mapgen/flags.yaml` AND `export_tilesets_rxdata.py` run before captures/packaging!
4. **Nil-returning `IF` conditions skip BOTH branches:** `IF('pfm_get(:x)', a, b)` evaluates nil and executes neither branch! Always use strict boolean predicates (`==`, `>=`, `pfm?(:x)`).
5. **`WildBattle.start` returns `true` when the player RUNS!** Never gate a boss win on `if WildBattle.start(...)` alone — check the battle decision (`decision == 1` win, or `== 4` catch) so running doesn't count as winning!
6. **WebP disguised as `.png` crashes `mkxp-z`!** Always verify magic bytes (`\x89PNG\r\n\x1a\n`) on every graphic asset before shipping (14 cameo charsets crashed map 525 until re-saved as real PNGs).
7. **Essentials ignores `.mp3`:** All BGM/BGS/ME/SE MUST be `.ogg` (Vorbis, 44.1 kHz stereo).
8. **`pfw_*` cutscene charsets do NOT resolve on maps:** They live in `Plugins/Prismfall Cutscenes/Graphics/Characters/`, which normal map events don't read — causing invisible solid NPCs! Always use real `Graphics/Characters/` sheets (`trainer_ASHKAAR_SOLDIER_M/F`, `trainer_ISENMAR_SOLDIER_M/F`, `EIRIK`, etc.) in map specs.
9. **EBDX Shiny & `.PNG` quirks:** Case-sensitive `.PNG` breaks lookups (use lowercase `.png`); EBDX Bridge `011` handles `FrontShiny` → `Front shiny` fallback and Gen 6–9 floaters.
10. **Gen 9 Pack status rows:** Adds Drowsy (5) + Frostbite (6) → `statuses.png` MUST be `44×144` (9 rows) and `icon_statuses.png` MUST be `44×128` (8 rows).
11. **`mkxp-z` under `xvfb` hang:** Engine can ignore `SIGTERM` after battle messages crawl under xvfb — kill the `[p]fcap-display` / `[p]fcap-engine` PID (always bracket `[p]` in `pkill -f` so the shell doesn't kill itself!) if a harness hangs.
12. **EBDX `2560×160` 16-frame player front strips (`PLAYER_A–F`):** Vanilla `UI_TrainerCard` (`PokemonTrainerCard_Scene#pbStartScene`) and `UI_HallOfFame` (`HallOfFame_Scene#createTrainerBattler`) load `player_front_sprite_filename` without cropping `src_rect` to `h × h` (1 frame), causing 4 copies of the player to spill across the screen! Always crop `src_rect.set(0, 0, h, h)` when `bitmap.width > bitmap.height`.
13. **Live EBDX Battle Capture Hooks:** EBDX overrides `pbCommandMenuEx` (`@commandWindow.refreshCommands(idxBattler); @commandWindow.showPlay`) and `pbFightMenu` (`@fightWindow.battler = battler; @fightWindow.generateButtons; @fightWindow.showPlay`). In headless `mkxp-z` capture scripts, stub `Battle::Scene#pbDisplayPaused` so intro text never blocks on key input.
14. **Character Art Studio HTML JSON Key:** `prismfall_character_art_review_studio.html` reads the live battle animation strip from **`tr_strip`** (NOT `anim`!). Also `build.py` auto-generates `maps_out/Plugins/Prismfall Maps/005_MapAtmosphere.rb` (`MAP_FOGS` & `MAP_TONES`) from spec `fog:`/`tone:` dicts — run a full `build.py --strict --no-preview` (never partial) when updating map fogs so `005_MapAtmosphere.rb` stays complete.

---

## 3. Essential Build & QA Commands
Run from `/home/antigravity/pf_wt` (or target checkout):

```bash
# 1. Strict map build (add --no-preview for speed; drop for PNG previews)
PRISMFALL_GFX=/home/antigravity/pf_engine_run/game/Graphics \
  /usr/bin/python3 -I mapgen/build.py --strict --no-preview <map_ids>

# 2. Full map reachability + STANDON check (no rebuild needed)
/usr/bin/python3 -I mapgen/reach.py [map_ids]

# 3. Static event audit (MUST pass --base and --essentials for real checks).
#    --essentials MUST be the EXTRACTED Scripts folder (e.g. /tmp/pf_harness_run/Data/Scripts,
#    created by tools/harness runs). Pointing it at pf_engine_run/base yields ~7,000 false errors.
/usr/bin/python3 -I tools/check_map_events.py \
  --base /home/antigravity/pf_engine_run/game \
  --essentials /tmp/pf_harness_run/Data/Scripts

# 4. Art wiring audit (0 errors target)
/usr/bin/python3 -I tools/check_art_wiring.py

# 5. Gym puzzle exhaustive proofs
/usr/bin/python3 -I mapgen/puzzle_check.py

# 6. Tileset export check (packaging gate)
/usr/bin/python3 -I mapgen/export_tilesets_rxdata.py --check

# 7. Map audio check
/usr/bin/python3 -I mapgen/map_audio.py --check

# 8. Trainer PBS validation & 900-species coverage
/usr/bin/python3 -I tools/validate_trainers.py
/usr/bin/python3 -I tools/trainer_gen/coverage.py

# 9. Audio mastering & LUFS/loop audit
/usr/bin/python3 -I tools/audio/master_track.py --audit <file.ogg>

# 10. Visual QA on studios (Playwright)
/opt/pyenv/shims/python3 <playwright_qa_script.py>
```

---

## 4. Key Reusable Kits & Tools in Brain / Repo
- **Map Craft Kits:** `mapgen/layouts/pckit.py` (25×18 / 21×16 Grand Regional PCs), `mapgen/layouts/depthkit.py` (auto cast shadows & wall-base AO), `mapgen/layouts/storylayer.py` (idempotent event upsert), `mapgen/gen5_reskin.py` + `tools/overlay_reskin.py`.
- **Official B/W Back-Throw Kit & Studio Archives:** Legacy shorthand `M/` (`M/official_bw_back_kit/`, `M/prismfall_studio_hub.md`, `M/scratch/archived_studios/`) referred to prior conversation artifact directories — verify actual local paths before referencing.
- **Ruby Compile-Stage Checker:** `gemini_brain/scripts/check_scripts.py` (ISeq compile check, exits non-zero on failures).
15. **Headless `mkxp-z` Audio & Plugin Compile Gotcha:** Always pass **`ALSOFT_DRIVERS=null SDL_AUDIODRIVER=dummy LIBGL_ALWAYS_SOFTWARE=1`** AND **`./mkxp-z.x86_64 debug`** when launching `mkxp-z` under `xvfb-run`! Without `ALSOFT_DRIVERS=null`, OpenAL Soft blocks on a hidden `"Could not detect an available audio device."` modal; without `debug`, deleting `Data/PluginScripts.rxdata` will refuse to recompile plugins and hang on a missing-file dialog.
16. **Agent tool calls are killed at ~10 minutes (exit -1).** Run long jobs (mkxp-z captures, OST renders, video encodes, standalone builds) fully detached: `(nohup sh -c '<cmd> > log 2>&1; echo "EXIT $?" >> log' >/dev/null 2>&1 &)`, then poll the log for a completion marker.
17. **`pkill -f <pattern>` kills its own shell** (exit 143) because the pattern appears in the shell's command line. List with `ps -eo pid,args | grep "[p]attern"` and `kill <pid>` explicitly. Also check for stale `mkxp-z` engines from earlier sessions before a capture — on the 2-core VM they silently halve capture speed.
18. **Single-map mapgen build API** (when `build.py --strict` for everything would time out): `/usr/bin/python3 -I`, `sys.path.insert(0, "pf_wt/mapgen")`, `import build as B, rmarshal as M, render as R`, `ctx = B.Ctx()`; output lands in `pf_wt/maps_out/Data/`. (`ctx={}`, `import rxdata`, `marshal_rx`, `render_map.py` are all wrong.) Hand-edit `005_MapAtmosphere.rb` tones only for that map, then sync to the engine.
19. **Harness run dir:** `tools/harness/run_eclipse_finalis.rb` needs `PRISM_RUN_DIR=/tmp/pf_harness_run` (its `Plugins` symlink to the live repo + engine plugins), otherwise `Errno::ENOENT Data/Scripts`.
20. **Audio QA is measurement-only — the agent cannot hear.** BGM rules: 44.1 kHz stereo Ogg q6, exact `LOOPSTART`/`LOOPLENGTH` tags, master true-peak ceiling **-2.0 dBTP** (Vorbis decode overshoots ~0.3 dB; target decoded peak ≤ -1.5), seam-check with `tools/audio/check_loop_seams.py` (relative to the natural `LS-1 → LS` transition), and ship 8s wrap clips so Reuben can judge by ear.
21. **Hard 24 MiB Cumulative Inline Media Cap (`mediaresolve: request inline media budget exceeded: 25165824`, Incident 2026-12-16):** Shipped silently in Antigravity v1.5.31 / 2.40.1. Every image/video opened via `view_file` or pasted into chat accumulates across ALL historical `messages[]` in that conversation; once total bytes exceed `25,165,824` (24 MiB), **every subsequent turn (even plain text) permanently fails** (and `/compact` preserves attached media snapshots, so it cannot unbrick an over-limit thread). **Mandatory fix:** keep the main orchestrator thread at **0 MiB inline media**; delegate ALL `generate_image` and visual `view_file` work to small focused subagents (`2–3` assets/characters each, `<= 2` active concurrently); inside subagents, inspect ONLY compact script-rendered **JPEG QA proof sheets (~80–180 KB)** rather than raw multi-MB PNGs; stay in-chat across milestones (refreshing `CURRENT_HANDOFF.md` after each push) and proactively rotate only when approaching compaction (`GEMINI.md`).
