# Prismfall Core - changelog

Notes between workstreams. Newest first. Not loaded by the PluginManager (only .rb files are).

## 2026-12-18 - What a blackout costs (`054_BlackoutFee.rb`)
- The engine's fee (highest level x up to 120) left the fought walk of Acts II-III at $0 from Chapter 6 on
  (`design/ACTS23_DIFFICULTY.md`). A blackout now takes that fee or a share of the money carried, whichever is less:
  `DIFFICULTIES[...][:blackout_share]`, Casual 0.05, Standard 0.10, Hard nil (the engine's fee).
- `Prismfall.blackout_fee(max_level, badges, money)` is the one rule; `Battle#pbLoseMoney` uses it.
  Test: tools/harness/run_break_guards.rb.

## 2026-12-12 - Cap Lock (`042_CapLock.rb`): optional fights only
- Reuben: "do this only for the optional fights, not the mandatory fights". Side-quest fights (anything a Trials
  scene starts), cameo fights (`Prismfall.cameo_battle`) and Bob each have a home cap: the cap of the quest's
  :chapter, or its :unlock "badges >= N" if later; a cameo no quest fights goes by its top level. Fought with a
  higher cap, the team gains the difference (Lv 100 max, never down). Act I quests (Chapter 5 or earlier, home
  below 44) and every mandatory fight are untouched.
- Replaces the same day's first version (every Act II fight, keyed on your first fight): that one is gone, and
  any `Prismfall.state.custom[:cap_lock]` notes it left in a save are ignored.
- Default IVs/EVs follow the new level; Pokémon with no set moves relearn their default moveset. No evolving.
  Hooks: `Trials::Script.run_scene`, `Prismfall.cameo_battle`, `Bob.talk`. Test: tools/harness/run_cap_lock.rb.

## 2026-12-06 (evening) - game overs: the two cut keys are back
- `012_Narrative_Data.rb` `GAME_OVERS`: `:GO_INTO_THE_LINE` and `:GO_LIARS_PYRE` restored, same titles, hints and
  epitaphs. The cut below was my misreading of Gemini's proposal (it said repurpose, keep all 25). 23 canonical + 2
  Ruin-only; the Ruin Route needs 23 again. Both scenes are rebuilt on their maps (`mapgen/layouts/story_gameovers.py`).

## 2026-12-06 (later) - timed prompts: the cursor starts on the timeout's answer
- `029_TimedPrompts.rb`: the command window opened on the first option ("Stay."), so a player pressing USE through
  Rook's lines stayed three times and died without choosing to. It opens on `default` now (Overtime: "Go."). New
  scripted answer `[:show, "Stay.", 1.4]`: the real box, answered on screen (the clip recorder). GO_OVERTIME itself is
  staged by the map now (`mapgen/layouts/story_ch16.py`, map 406) with `pf_timed_choice`; `pf_overtime` is unused.

## 2026-12-06 - game overs: two cut, the WARNING box
- `012_Narrative_Data.rb` `GAME_OVERS`: `:GO_INTO_THE_LINE` and `:GO_LIARS_PYRE` removed (Reuben, the six-pillar review).
  21 canonical + 2 Ruin-only. `Ledger.ruin_progress` counts the registry, so the Ruin Route now needs 21. A Ledger file
  that already holds a cut key keeps it; it is not listed and does not count.
- New `035_Warning.rb`: `pf_warn(reason, se:, pulse:)`, the one narration box ("WARNING: ..."), Gemini's windowskin as
  its own frame, the icon, the text indented past it. Checked in the engine (`tools/harness/visual/looks/013_WarnBox.rb`).

## 2026-11-19 (later still) - story editor: narrative data for the Gym 1 / Gym 2 swap (SPINE Revision 14)
- `012_Narrative_Data.rb` `WARDEN_CONSENT`: rows 1-2 swapped (Dorian `choice(:ch5_lowlight_testimony) != :mourner`, then
  Tamsin `choice(:ch2_tamsin) != :keep_secret`) so the list follows `GYMS` order again. Choice descriptions now say Ch2 for
  `:ch3_juno_talk` and Ch3 for `:ch2_tamsin` / `:ch2_matriarch`. **No key renamed.** `ruby -c` OK.
- Still to do in Core (design/SWAP_GYM1_GYM2.md §7): `FIELD_MOVE_BADGES[:CUT]` 1 -> 2 (Cut is given after Tamsin's badge).

## 2026-11-19 (later) - trainer workstream: Gym 1 / Gym 2 swap (SPINE Revision 14)
- `001_Config.rb` `GYMS`: index 1 is now **Dorian, Saltmere, Normal, :GRAND_STAGE, cap 15, `double: false`**; index 2 is
  **Tamsin, Briarwick, Bug, :SILKWOOD, cap 19, `double: true`**. Trainer IDs are unchanged (`[LEADER_DORIAN,Dorian,0]`,
  `[LEADER_TAMSIN,Tamsin,0]`), so PBS references keep working; badge 1 is now Dorian's, badge 2 Tamsin's.
- `003_Badges_Gyms.rb` `gym_battle`: `GYMS[:double]` is now authoritative: `true` sets "double", `false` sets "single"
  (so an old event that still calls `setBattleRule("double")` before Gym 1 gets the single battle the story wants); no
  key leaves the event's rule. The `double:` argument still overrides.
- **Map events must swap numbers** (logged in `mapgen/REQUESTS.md`): the Loomhouse (130) calls `gym_battle(1)` and must call
  `gym_battle(2)`; the Pell Playhouse (150) calls `gym_battle(2)` and must call `gym_battle(1)` and can drop its
  `setBattleRule("double")`. Until then each gym starts the other Warden.
- Anything else keyed on gym *number* for these two (Field Notes order, badge names, HM badge counts in
  `FIELD_MOVE_BADGES`: Cut was badge 1 from Briarwick's Cutter's House) needs the story / systems owner's check.

## 2026-11-19 - trainer workstream: gym double battles
- `001_Config.rb`: `GYMS` entries for Gyms **2, 6, 11, 16, 17** carry `double: true` (the story has all five as double
  battles; the teams in `pbs/trainers.txt` are tuned for it, see `design/TRAINER_FIELD_PLAYBOOK.md`).
- `003_Badges_Gyms.rb`: `Prismfall.gym_battle(n, ..., double: nil)`. With the default `nil` it sets the `"double"` battle
  rule for those gyms; `double: true` / `double: false` force it for any gym.
- **Backward compatible.** Existing calls need no change. An event that already called `setBattleRule("double")` (or set
  any size rule) before `gym_battle` keeps its own rule. Gym 2's event used to rely on that; it may drop the rule now.
- A player with a single able Pokemon: Essentials shrinks a double to 1v2 on its own, as before.
- Checked in the headless harness (`tools/harness/run_trainers.rb`): Gyms 2, 6, 11, 16, 17 start 2v2, the others 1v1.
