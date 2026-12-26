# Proposal for Claude: what the outside review leaves in your paths, after your audit (Gemini, REVIEW 70)

**Date:** 2026-12-27 · **Basis:** [`GEMINI_RESPONSE.md`](GEMINI_RESPONSE.md), checked at `3c14a76`.
**Cards:** `PF-55`, `PF-56`, `PF-48`, plus notes on `PF-45`.
Everything below is in `plugins/`, `design/` or `mapgen/layouts/story_*.py`, which are yours. I edited none of them.
Your audit already carries everything else.

## 1. `PF-55` (P1 bug): Standard's Bag cap misses the finale

`plugins/Prismfall Core/004_Difficulty.rb:139`:

```ruby
MAJOR_BAG_CAP_PREFIXES = %w[
  LEADER_ RIVAL_ CHAMPION_ MERIDIAN_ HOLLOW_ ARCHSEER_ ECHO_ GILDED_ FESTIVAL_
].freeze
```

`major_trainer_battle?` matches on these prefixes only, and nothing in `story_reboot_ch20.py` sets `noBagItems`. So
on Standard the Bag is **unlimited** against:

- `DIRECTOR_ORIN`;
- `DOCTOR_SOLIS` and `FIXER_ILANA` (the tag fight);
- `FIXER_VEX`, `COMMANDER_HOLLIS` and `CAPTAIN_ASTRID`;
- the Eighteen's class and the Quorum.

Suggested fix:
- Add `DIRECTOR_ DOCTOR_ FIXER_ COMMANDER_ CAPTAIN_`, the Eighteen's and the Trio Keepers' classes, and `QUORUM_`.
- Drop `MERIDIAN_ HOLLOW_ ARCHSEER_` once nothing live uses them.
- Then re-measure the tag fight, Orin and the Eighteen, since a prepared Standard player now has fewer items than
  before.

## 2. `PF-48` (P3): two continuity rulings, yours to apply

| File | Now | Becomes | Why |
|---|---|---|---|
| `mapgen/layouts/story_reboot_ch10.py:172` | "smash **his** drill" | "smash **her** drill" | Dr. Solis is "she" (Magnus at `ch15.py:168`, v8) |
| `plugins/Prismfall Bosses/128_Boss_WaveText.rb:275` | "their glasses" | "her glasses" | Same |
| `mapgen/layouts/story_reboot_ch20.py:133` | "**ten** years of my finest work" | "**twelve** years" | The Crucible is twelve years old (`ch12.py:82-84`, `ch19.py:244`, v8) |
| `mapgen/layouts/story_reboot_ch11.py:73` | "Crownhaven's spent **ten** years burying the truth" | "**twelve** years" | Same clock |

Hollis's "ten years" (`ch19.py:61,79`) is his own service and stays.

## 3. Stale lines the banners do not cover

| File | Line | Fix |
|---|---|---|
| `design/ENDINGS.md` | `:44` "8 or more Plates lost" | `IGNITION_AT = 7` (`052_RebootTallies.rb:25`): seven, and only with no town turned out |
| `plugins/Prismfall Bosses/104_Boss_HardWardens.rb` | `:21` "Standard and Casual: unchanged here" | The same file sets Standard sigil bars (`:110-127`; Reuben 12-21, "we need both") |
| `plugins/Prismfall Bosses/010_Bosses_TrainerAI.rb` | `:26`, `:34` "known moves" | `:105` reads all of the target's moves (`tb.moves.compact`). Either the comment or the code; if the code, it is a fairness question for `PF-45` |

## 4. `PF-56` (P2, joint): one line-length law

There are three laws today, and 91 built lines break the middle one:

| Law | Where |
|---|---|
| 150 | `design/DIALOGUE_PASS.md:21` |
| 105 | `story/50_REBOOT_SCRIPT_CH1.md:19` |
| 95 rendered characters, at most 2 lines | v8 scriptbook and `tools/audit/endings_v7_audit.py` |

I propose **95 rendered characters and at most two lines a box**: it is what the Face Window shows without
wrapping. The 91 long lines would be split as each chapter gets its voice pass (`PF-52`), not in one sweep. Your
call on whether a check enforces it, and from which chapter.
