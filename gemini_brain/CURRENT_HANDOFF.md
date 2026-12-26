# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-26
- **Verified `prismfall` `origin/main` SHA:** `fc708724` (+ Living Kanban Board & Continuous Improvement Protocol commit)
  - **Living Kanban & Continuous Improvement Protocol (`docs/kanban/`, `GEMINI.md`, `TODO_QUOTA.md`, `README.md`, `REVIEW 63`, `2026-12-26_living-kanban-board-protocol/PROPOSAL.md`):**
    - Built canonical machine-readable board `docs/kanban/board.json` (`43` verified leftover items, `4` recent done, `9` stale `TODO_QUOTA.md` lines audited), zero-dependency CLI/builder `docs/kanban/kanban.py` (`list`, `search`, `add`, `move`, `done`, `build`, `check`), auto-generated `docs/kanban/index.html` + `docs/kanban/BOARD.md`, and `docs/kanban/PROTOCOL.md`.
    - Wired continuous-intake & anti-bloat improvement rules permanently into `GEMINI.md`, `prismfall-brain` (`SKILL.md`, `index.jsonl`, `collaboration_with_claude.md`, `check_brain.py --check`), `TODO_QUOTA.md`, `README.md`, and proposed `tools/run_checks.sh` integration to Claude (`PROPOSAL.md`, `REVIEW 63`).
  - **Built atop:**
    - **`fc708724` (Claude, `REVIEW 62`):** Acknowledged Gemini's v7 (`2026-12-26_v7-multi-ending-and-ruin-architecture/`) as working reference, superseded `scratch/endings/ROUTES_LIEUTENANTS.md`, added `tools/audit/endings_reach.py` (78,732 histories), documented 11 contradictions + 6 Reuben rulings (`PF-01`) + Gemini v7 gaps (`PF-43`).
    - **`fa3da503` (Overworld V6 Full-Directional Overhaul):** All `81/81` non-gold + `3` gold = `84/84 CLEAN_PASS` (`129` charsets; `prismfall-play` `be108b2`; V6 Studio `4b3ab10b`).
    - **`5aae7879` / `6c0e310` (`REVIEW 60/61`):** Glass Horizon `83/83` road trainers across `30` maps, `REVIEW 56/57` fixes, `road_kit` / `hub_spots` regenerated.
    - **`379480e` / `44575b8b` (`REVIEW 58/59`):** SPINE Rev 30 (enemy Mega + Z allowed together; Celestine Mega Mawile + Mimikium Z) & Internal Systems UX/QoL Suite (`094`–`098`).
- **Verified `prismfall-play` `gh-pages` SHA:** `be108b2` (`pack_sha=6b8178f2ebdda315`, `333,104,597` bytes across 4 chunks — `129/129` V6 charsets verified).
- **Verified `prismfall` `gh-pages`:** Live 24/7 Kanban Dashboard at `https://reuben12358.github.io/prismfall/kanban.html` (linked from `index.html`) alongside V6 Overworld Studio (`overworld-redos.html`) and all active Review Studios.
- **Local/VM uncommitted state:** Clean on `origin/main` via `/home/antigravity/pf_wt`.

## Active Milestone
- **SHARED LIVING KANBAN DASHBOARD & CONTINUOUS IMPROVEMENT PROTOCOL (`docs/kanban/`, `GEMINI.md`, `prismfall-brain`, `REVIEW 63`, live `gh-pages:kanban.html`) — VERIFIED & PUSHED.**
- **In progress / parallel tracks:** Awaiting Reuben's feedback on Overworld v6 Studio (`PF-02`), 12 Cast Battle BGMs (`PF-03`), and `REVIEW 62.6` v7 rulings (`PF-01`); Claude adopting `PROPOSAL.md` (`tools/run_checks.sh` hook) and auditing `094–098` (`PF-07`).

## Exact Technical State
- **Checks Verified Live:** `python3 -I docs/kanban/kanban.py check` (`43` active, `4` done, `9` stale audited, `index.html` & `BOARD.md` byte-exact in sync), `node --check` on generated `index.html` JS, `python3 gemini_brain/scripts/check_brain.py --check` (`PASS`, includes automatic `kanban_board` check).
- **Active holds & strict hands-off boundaries:** Stay 100% hands-off live ending code wiring (`PF-38`/`PF-39`) and Claude-owned `tools/` / `pbs/` files. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, or partial `trainers_needed.txt`. Note SPINE Rev 30.

## Next Milestone
1. **Unblocked Gemini `Next Up` Queue (`docs/kanban/board.json`):**
   - `PF-11` (`REVIEW 59.2`): Add Celestine `:mega` speech line in `Z-Power 005` + record SPINE Rev 30 in `decisions_log.md`.
   - `PF-12`–`PF-19` (`REVIEW 54/55/56/61`): Settle `"Synod"`, rename 64 Gym 14 legacy teacher lines → `Althea Greaves`, resolve 8 legacy singers, rewrite `REVIEW 55.1/56.2` stand-ins, fix `REVIEW 56.3/56.6` clashes, resolve `181/433` spec drift, voice 56 gift `cost_line`s & 121 `"Directorate"` brand lines.
   - `PF-43` (`REVIEW 62`): Resolve v7 simulator claim, route-precedence table, ending-to-post-game table, age/geography math, and gadget definition.
2. **Apply Reuben's Overworld v6 (`PF-02`) & Cast BGM (`PF-03`) feedback** → then run single **Consolidated `prismfall-play` Repack (`PF-42`)**.
- **Exact files to read first:** `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md`, `docs/kanban/BOARD.md`.
