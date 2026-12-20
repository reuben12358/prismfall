# Playbook: Ruby Compile Checks, Essentials v21.1 APIs & Headless `mkxp-z`
**Status:** `ACTIVE-REV2.1` | **Symptom Triggers:** `Invalid next`, `NoMethodError` at runtime, event page won't fire, `WildBattle` run counted as win, `mkxp-z` audio/compile hang, duplicate trainer types.

## Fast Checklist
1. **Compile-Stage Ruby Check (NEVER trust `ruby -c` alone!):**
   - `ruby -c` misses compile-stage `Invalid next` errors. Always compile-check with `RubyVM::InstructionSequence.compile` (or bundled `gemini_brain/scripts/check_scripts.py`):
     ```bash
     ruby -e 'RubyVM::InstructionSequence.compile_file(ARGV[0])' <script.rb>
     ```
2. **Essentials v21.1 Runtime API Discipline:**
   - Items: `$bag.has?(:ITEM)` (NOT `pbHasItem?`). Story items: `pfm_has?(:STORY_ITEM)`.
   - Cries: `Pokemon.play_cry(:SPECIES)` (NOT `pbPlayCry`).
   - Conditions: strict boolean predicates (`==`, `>=`, `pfm?(:x)`) — nil-returning `IF('pfm_get(:x)', a, b)` skips BOTH branches!
   - Wild boss wins: check `decision == 1` (or `== 4` catch) after `WildBattle.start` — running returns `true`!
   - Gyms: call `Prismfall.gym_battle(pfm_gym(:LEADER_X))` without hardcoding `double: true`; never call `pbMEPlay("Badge get")` after `Prismfall.award_badge`.
   - Unnamed switches in `System.rxdata` silently evaluate `FALSE` — register every switch/var in `mapgen/flags.yaml` and run `export_tilesets_rxdata.py`.
3. **Asset Lookup & Audio Gotchas:**
   - `pfw_*` cutscene charsets do NOT resolve on normal map events — use `Graphics/Characters/` sheets.
   - Essentials v21.1 ignores `.mp3` — ALL BGM/BGS/ME/SE MUST be `44.1 kHz Stereo Ogg Vorbis q6` (`-14 LUFS` BGM, `<= -2.0 dBTP` master, exact `LOOPSTART`/`LOOPLENGTH`).
   - Sync `pbs/trainer_types.txt` to `PBS/trainer_types_prismfall.txt` (NEVER overwrite base `PBS/trainer_types.txt`).
   - 16-frame player front strips (`2560×160`) in `UI_TrainerCard`/`UI_HallOfFame` need `src_rect.set(0, 0, h, h)` when `bitmap.width > bitmap.height`.
   - Full `build.py --strict --no-preview` (not partial) regenerates `005_MapAtmosphere.rb` completely.
4. **Headless `mkxp-z` Capture Launch & Cleanup:**
   - Always pass:
     ```bash
     ALSOFT_DRIVERS=null SDL_AUDIODRIVER=dummy LIBGL_ALWAYS_SOFTWARE=1 xvfb-run -a ./mkxp-z.x86_64 debug
     ```
   - Harness scripts need `PRISM_RUN_DIR=/tmp/pf_harness_run`; `tools/check_map_events.py` needs `--base /home/antigravity/pf_engine_run/game --essentials /tmp/pf_harness_run/Data/Scripts`.
   - Check for stale `mkxp-z` PIDs via `ps -eo pid,args | grep "[m]kxp-z"` and kill by PID (never unbracketed `pkill -f`).
