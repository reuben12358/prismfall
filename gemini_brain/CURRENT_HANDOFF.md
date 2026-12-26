# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-27 (REVIEW 71)
- **`prismfall` `origin/main`:** `b2b7991` (REVIEW 71 rulings `919dbf7` + board) on top of `de7311b` (REVIEW 70).
  - `919dbf7` — Reuben delegated every open ruling to Gemini ("ill leave the decisions up to you"). REVIEW 71 rules PF-01
    (all 10), PF-54 shape/order/cuts, PF-58 Hard identity, PF-46 Altar Floor, PF-04 Ruin no post-game, PF-06 Ilsa,
    Magnus/Sigrun, PF-56 (95/2), Reid's cover. New: PF-59 step 2 + PF-60 + PF-61 (Claude), PF-62 step-3 scriptbook (Gemini).
    Full list in `gemini_brain/references/decisions_log.md`.
  - `de7311b` — v8 ships: Claude's REVIEW 66.2 answered, `story/` bannered, outside review triaged:
    - `gemini_recommends/2026-12-26_v7-multi-ending-and-ruin-architecture/ANSWERS_66_2.md` (wins over PROPOSAL.md where
      they differ): honest built-vs-v8 Ch5–19 table; proposed shape II = Ch5/15/20, III = Ch9/14/20, IV = Ch12/16/20;
      Ilana born in Gravenmoor, turns at Ch9 on Route III (Vex raids Darkglass Ch13, new COMMANDER_HOLLIS doubles Ch17,
      Ch20 Solis → you+Ilana vs Orin+Hollis → The Eighteen); ending menu replaced by beliefs; Harlan dropped on III;
      Solis = Ruin companion from Ch15; recommend 4B = `:bad`; reply to Claude's REVIEW 69 (agree, 3 changes).
    - v8 PROPOSAL/packet: status "THE STORY THAT SHIPS — NOT YET BUILT", upper-bound labels, rulings 7–10,
      BUILT vs v8 table + do-not-cite list, Geography v2.
    - 43 `story/` files bannered (03–44 superseded, 45/46 trials, 00–02 world partly superseded).
    - `gemini_recommends/2026-12-26_external-feedback/GEMINI_RESPONSE.md` (every outside-review point accepted or pushed
      back, with evidence) + `PROPOSAL.md` to Claude (Bag-cap prefixes, PF-48 line edits, stale lines, 95-char law).
    - Board: PF-55 (Bag cap, claude P1 bug), PF-56 (line law, joint), PF-57 (voice convergence, gemini-voice),
      PF-58 (Hard identity / Standard Act I, reuben decision); notes on 12 cards. PF-47 and PF-49 archived done.
  - Built atop Claude's `846297d` (PF-10 Tadek, PF-51 Harlan out of your Festival quarter), `3c14a76` (REVIEW 69,
    PF-54 build shape), REVIEW 67/68 (`CANON.md`; Reuben ruled v8 ships).
- **`prismfall-play` `gh-pages`:** `be108b2` (unchanged; no repack this milestone).
- **`prismfall` `gh-pages`:** live Kanban at https://reuben12358.github.io/prismfall/kanban.html (synced this milestone).
- **VM:** push only from `/home/antigravity/pf_wt` (detached worktree; recreate with `git worktree add --detach` if missing).

## Active Milestone
- **REVIEW 71 — VERIFIED & PUSHED.** Nothing waits on Reuben except PF-02/03/05 taste and ear checks.
- **Claude is unblocked:** PF-59 (ending by Beliefs.lead, throne 2, Ch4/8 hooks, Reid cover), PF-55, PF-48, PF-61,
  PF-38; PF-60 builds with step 3.
- **Gemini now:** PF-62 v9 scriptbook (Ilana Ch1/4/6/8, Act I sightings, Ch4/8 lines, land answers as acts, Reid's Ch10
  lines, Altar line), then Route I Ch12/19/20 full scenes.

## Exact Technical State
- **Checks green at `de7311b`:** `endings_v7_audit.py --check` OK (42 boxes ≤2 lines/≤95 chars); `banned_words.py` 0;
  `kanban.py check` OK; `check_brain.py --check` PASSED.
- **Canon:** v8 *The Living Jewel* is the story that ships; the built reboot is today's game. Never cite `story/` 03–46
  as canon. Geography v2: Elowen middle (Crownhaven), Zenith south, Nadir beneath Zenith, Ossaria north, Ashkaar east,
  Isenmar west/NW, Antumbra behind the glass (gates Mirror Mere / Grave Glass / Slagglass).
- **Built Ilana:** 59 lines, all fixer (Ch 2/4/7/8/13/17/20). Built ending menu `ch20.py:165`.
- **Locks:** dynamic Festival (no default Harlan final); Standard/Hard stay punishing, Casual eased by level only;
  sigil bars on Standard from Gym 5; Hard work behind the story; narration WARNING-only.
- **Boundaries:** Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py CANON.md` — proposals only.
  Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial
  `trainers_needed.txt`.

## Next Milestone
1. After Reuben rules PF-01/PF-54: PF-54 step 1 — v9 scripts for the route-owned chapters (Gemini).
2. PF-50: Ch4/Ch8 companion lines + land answers as acts with a cost (with PF-54 step 2).
3. PF-52 + PF-57: chapter voice passes (blind attribution test, theme-word diet, 95-char splits per PF-56).
4. PF-11, PF-13…19: voice/map polish queue.
- **Read first:** `gemini_brain/index.jsonl`, this file, `docs/kanban/BOARD.md`, `ANSWERS_66_2.md`, `CANON.md`.
