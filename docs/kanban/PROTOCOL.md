# Pokémon Prismfall — Shared Living Kanban & Continuous Improvement Protocol

**Directive (Reuben, 2026-12-26):**
> *"Make it so that whenever anyone finds something to work on, it's added to the dashboard — and agents are always looking to add things to the dashboard for improvement. This also applies to Claude."*

**Canonical Source of Truth:** `docs/kanban/board.json`
**CLI / Builder / Validator:** `python3 -I docs/kanban/kanban.py` (Python 3 stdlib only, zero external dependencies)
**Auto-Generated Views:** `docs/kanban/index.html` (also published 24/7 at `https://reuben12358.github.io/prismfall/kanban.html`) and `docs/kanban/BOARD.md`.

---

## 1. Mandatory Rules for Every Agent (Gemini, Claude & Subagents)

1. **Log Everything You Discover (Same Commit):**
   Whenever you uncover a bug, continuity error, missing asset, balance issue, spec/layer drift, unvoiced stand-in, or concrete gameplay/visual/UX improvement during ANY task, audit, walkthrough, or test run — **add it to `docs/kanban/board.json` via `kanban.py add`** (never bury it only inside a long chat reply or leave it untracked).
2. **Proactively Scan for High-Signal Improvements:**
   Every agent should actively keep an eye out while touching files, maps, sprites, audio, plugins, or harnesses for genuine opportunities that elevate Pokémon Prismfall toward **Gen 5 B2W2 + Reborn + Rejuvenation V14** polish.
3. **3-Point Anti-Bloat Quality Gate (No Idea Spam!):**
   Every newly added item MUST pass all three bars:
   - **Evidence-backed:** Grounded in a real file path, commit, harness run, frame/screenshot, or gameplay observation (zero vague wishlists or invented busywork).
   - **Deduplicated:** Run `python3 -I docs/kanban/kanban.py search <keyword>` first. If a card already covers the area, enrich it with `kanban.py move <ID> <col> --note "..."` instead of creating a duplicate.
   - **Honestly Tagged & Capped:** Always pass `--kind task|bug|improvement|decision` and an honest priority (`P0`–`P3`). Speculative improvements default to `P2` or `P3` so they NEVER crowd out `P0`/`P1` blockers, and unsolicited `improvement` additions are capped at **<= 3 per milestone** (unless running a dedicated audit).
4. **Update Status in the Same Commit You Finish Work:**
   - Starting a card → `kanban.py move PF-XX active`
   - Handing off a baton (e.g., Gemini → Claude or waiting on Reuben) → `kanban.py move PF-XX next --agent claude --note "..."`
   - Completing & pushing a card → `kanban.py done PF-XX --commit <sha> --note "..."`
   - Never hand-edit `docs/kanban/index.html` or `docs/kanban/BOARD.md` — `kanban.py` regenerates both automatically, and `kanban.py check` fails if they drift.
5. **Subagents Report Discoveries Back:**
   Subagents never run `git`. Instead, every subagent includes a brief `## Discovered Work / Improvements` section in its final report (with exact file paths & evidence) so the parent orchestrator logs valid items via `kanban.py add` before pushing.
6. **Respect Path Ownership Boundaries:**
   Logging a card for the other agent (`--agent claude` or `--agent gemini-*`) is ALWAYS allowed and encouraged — it is how cross-boundary bugs and improvement ideas stay visible without stepping on each other's files.

---

## 2. Quick CLI Reference

```bash
# Search before adding (prevent duplicates)
python3 -I docs/kanban/kanban.py search "Celestine"

# List your lane's active & next-up work
python3 -I docs/kanban/kanban.py list --agent claude
python3 -I docs/kanban/kanban.py list --agent gemini-all

# Add a newly discovered improvement, bug, task, or decision
python3 -I docs/kanban/kanban.py add \
  --title "Short, concrete title" \
  --agent claude \
  --col next \
  --prio P2 \
  --cat "Code & Harness" \
  --kind improvement \
  --by claude \
  --summary "One-sentence summary of what was spotted and why it matters." \
  --detail "Exact file:line evidence and proposed fix." \
  --ref "plugins/Prismfall Core/094_PrismNav.rb:42"

# Move column / reassign agent / add note
python3 -I docs/kanban/kanban.py move PF-11 active --note "Started voicing pass"

# Mark done & archive (in the same commit or immediate follow-up)
python3 -I docs/kanban/kanban.py done PF-11 --commit <sha> --note "Verified and pushed"

# Verify zero schema/canon/HTML/Markdown drift
python3 -I docs/kanban/kanban.py check
```

---

## 3. Sync with `TODO_QUOTA.md` and GitHub Pages

- **`TODO_QUOTA.md`:** Keep `TODO_QUOTA.md` concise and link/reference `PF-NN` IDs so neither list contradicts the other.
- **`gh-pages` Live Dashboard:** After updating `docs/kanban/board.json`, Gemini publishes `docs/kanban/index.html` to `gh-pages:kanban.html` (`https://reuben12358.github.io/prismfall/kanban.html`) during milestone syncs.
- **Automated Gate:** `check_brain.py --check` validates `kanban.py check` automatically on Gemini's side, and `2026-12-26_living-kanban-board-protocol/PROPOSAL.md` proposes adding `kanban.py check` to Claude's `tools/run_checks.sh`.
