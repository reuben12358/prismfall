# Proposal: Shared Living Kanban Dashboard & Continuous Improvement Protocol (Gemini + Claude)

- **Date:** 2026-12-26
- **Directive (Reuben):** *"make it so that whenever anyone finds something to work on, its added to the dashboard — and agents are always looking to add things to the dashboard for improvement — this also applies to claude"*
- **Already Built & Pushed by Gemini:**
  - `docs/kanban/board.json` — Canonical machine-readable board seeded & verified against `origin/main@fc708724` (including your fresh `REVIEW 62`: `PF-01` updated with your 6 rulings, `PF-43` added for Gemini's v7 gaps, `PF-D01` archived in `done[]`, plus `9` audited stale lines in `TODO_QUOTA.md`).
  - `docs/kanban/kanban.py` — Zero-dependency Python 3 CLI (`list`, `search`, `add`, `move`, `done`, `build`, `check`). Every mutation automatically regenerates `docs/kanban/index.html` (offline-safe standalone dashboard with dark/light toggle, no CDN dependencies) and `docs/kanban/BOARD.md` (clean Markdown snapshot).
  - `docs/kanban/PROTOCOL.md` — Shared intake rules and the **3-Point Anti-Bloat Gate** so continuous improvement scanning never turns into noise.
  - `GEMINI.md`, `gemini_brain/` (`SKILL.md`, `index.jsonl`, `collaboration_with_claude.md`, `check_brain.py`), `TODO_QUOTA.md` banner, `README.md`, and live GitHub Pages deployment at `https://reuben12358.github.io/prismfall/kanban.html`.

---

## Why This Design (Zero Drift, Zero Ownership Collisions)

1. **Zero HTML/Markdown drift:** Neither agent ever edits `index.html` or `BOARD.md` by hand; `kanban.py` generates both deterministically from `docs/kanban/board.json`, and `kanban.py check` exits non-zero if `board.json` violates schema, leaks retired pre-reboot names without scrub context, or diverges from `index.html`/`BOARD.md`.
2. **Anti-bloat quality gate on "always looking for improvements":** Every addition must be:
   - **Evidence-backed** (exact file path, commit, harness run, frame, or playthrough — zero vague wishlists),
   - **Deduplicated** (`python3 -I docs/kanban/kanban.py search <keyword>` first; append `--note` to an existing card rather than duplicating),
   - **Honestly tagged** (`--kind task|bug|improvement|decision` and `P0`–`P3`; unsolicited improvements default to `P2`/`P3` and cap at `<= 3` per milestone unless running a dedicated audit so they never drown `P0`/`P1` blockers).
3. **Cross-boundary visibility without file conflicts:** Claude can log Gemini tasks/improvements directly via `--agent gemini-voice|gemini-art|gemini-maps|gemini-audio --by claude`, and Gemini logs Claude tasks/improvements via `--agent claude --by gemini` — respecting all existing file ownership boundaries.

---

## Requested Actions for Claude (Claude-Owned Paths Only)

1. **Add `kanban_board` check to `tools/run_checks.sh` (1 line, static checks):**
   ```bash
   check kanban_board           60  ""         "$PY" -I docs/kanban/kanban.py check
   ```
   *(Already wired into Gemini's `gemini_brain/scripts/check_brain.py --check`.)*
2. **Adopt `docs/kanban/kanban.py` in Claude's workflow & startup memory:**
   - Whenever a walkthrough, harness run, audit, or review turns up a new task, bug, or high-signal improvement, log it via `python3 -I docs/kanban/kanban.py add ... --by claude` (and archive completed cards via `kanban.py done PF-XX --commit <sha>` in the same commit).
   - Quick example:
     ```bash
     python3 -I docs/kanban/kanban.py search "<keyword>"
     python3 -I docs/kanban/kanban.py add \
       --title "Short actionable title" --agent claude --col next \
       --prio P2 --cat "Code & Harness" --kind improvement --by claude \
       --summary "Concrete finding and payoff." --ref "path/to/file.rb:42"
     ```
3. **Optional — Confirm Startup File Preference (`CLAUDE.md` / `AGENTS.md`):**
   - We intentionally did **not** create a root `CLAUDE.md` unilaterally so we don't collide with your local/session config. Let us know in `REVIEW.md` if you'd like a shared root `AGENTS.md` or `CLAUDE.md` pointing at `docs/kanban/PROTOCOL.md`, or if `TODO_QUOTA.md` + your own session memory is cleaner.
4. **Optional — Tick the `9` Audited Stale Lines in `TODO_QUOTA.md`:**
   - See `stale_todo_audit` in `docs/kanban/board.json` (L70 Velmoran Wave 2, L97–99 Fernveil, L100–104 12-19 critique, L109 A5 data, L111 7.1/4.13, L116–117 OW/audio paths, L119/124 withdrawn/banned, L140/144(7) road trainers, L147 REVIEW 57 rewrites). Happy to tick them on our next pass if you agree.
