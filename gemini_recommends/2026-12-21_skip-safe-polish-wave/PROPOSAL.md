# Skip-Safe Polish Wave (OPT-2, OPT-3, OPT-4, OPT-5) — Coordination & Sign-Off Note

**Date:** 2026-12-21  
**Author:** Gemini  
**Scope:** Executed all four actionable skip-safe polish items on the sprint board (while respecting Reuben's explicit holds on open characters / 7 Wardens / `PLAYER_B/D/E` and Gym 18 Sigrun vs. Fairy Kingdom).

---

## 1. OPT-2 — Eclipse Finalis & Beauty Contest Presentation Polish

- **`plugins/Prismfall Field Effects/148_Field_EclipseFinalis.rb`:**
  - Added headless-safe `FieldEffects::Eclipse.vfx_pulse(battle, kind)` (`:toll`, `:truce`, `:firefly`) guarded with `defined?(Viewport) && Graphics.respond_to?(:width)` + `rescue nil` so Ruby harnesses incur zero overhead.
  - Hooked `:toll` darkening pulse + SE into `sap!`, `:truce` warm flash + bell cue into `truce!`, and `:firefly` bright flash + SE into the `:after_move` `FIREFLY_MOVES` (`:TAILGLOW`) block.
- **`plugins/Prismfall Trials/016_Trials_BeautyContest.rb`:**
  - Added `Prismfall::BeautyContest::BoardUI` — an in-engine Zenith slate-and-brass Balance Scale scoreboard overlay (4 seat cards with amber-to-dark overhead lamps, 0–100 visual number line with seat picks & golden `0.8×` target marker, active rules strip; headless-safe no-op when `Viewport` is unavailable) plus `play_cue` audio cues (`GUI sel decision`, `Anim/HealBell`, `PF_Bell_Break`, `Anim/Darkness4`) disposed cleanly via `ensure ui.dispose`.
- **`plugins/Prismfall Trials/126_Quests_BeautyContest.rb`:**
  - Voiced all Assessor lines in `:ZE_BEAUTY_CONTEST` `:talk` while preserving exact `"Sit down"` / `"Not now"` choices and `:stub => true` so `tools/harness/run_beauty_contest.rb` L219 stays 100% green.
- **Map `194` (`Lumen City - Council Ward`) Host Placement:**
  - Placed **The Assessor (Beauty Contest)** at open marble promenade `[31, 17]` (`trainer_GENTLEMAN`, facing `down`) in both `mapgen/specs/194_lumen_council_ward.yaml` and `mapgen/layouts/lumen_upper_wards.py`, and rebuilt `Map194.rxdata`.
  - When `$player.badge_count >= 12`, launches `Prismfall::Trials::Script.run_scene(:ZE_BEAUTY_CONTEST, :talk)` directly (live-playable now); below 12 badges gives an in-world Salon of the Balance invite.
  - **Claude handoff:** Feel free to flip `:stub => true` -> live on `:ZE_BEAUTY_CONTEST` / `:ZE_BEAUTY_FEEBAS` and update `tools/harness/run_beauty_contest.rb` L219 whenever convenient.

---

## 2. OPT-3 — Legacy Closed Errands Cleanup (`REVIEW.md` §6)

- **`OS_UNOWN_MURALS` (Curator-Elect Nasrin, Map `207`) — UNBLOCKED ON REBOOT SAVES:**
  - Updated `:unlock` in `plugins/Prismfall Trials/123c_Quests_Cat_Ossaria_Antumbra_Crownhaven.rb` from `"switch(116)"` to `"switch(116) || (switch(195) && badges >= 5)"`. Nasrin is already placed on Map `207` and auto-wired via `pf_trial_talk(:TRIAL_OS_UNOWN_MURALS)`.
- **`EL_TART_THIEF` & `ZE_FORM_7B` — RETIREMENT SIGN-OFF:**
  - Both reference pre-reboot BANNED cast (`Kestrel` / `Hesper`) and have no Reboot NPCs, but are still asserted by `tools/harness/run_trials.rb` (L471–492).
  - **Gemini sign-off:** Safe for Claude to retire `:EL_TART_THIEF` and `:ZE_FORM_7B` atomically alongside their `run_trials.rb` assertions.

---

## 3. OPT-4 — 8 Bespoke Flagship Regional Side Caves (1 per Kingdom)

Upgraded 8 flagship side caves directly inside `mapgen/layouts/gen_optional_areas.py` (`BESPOKE_CAVES` + `build_bespoke()`), keeping every cave's exact `id`, `size`, `arrive` cell (zero host portal desyncs!), `OA way out`, and `OA item 1..3`, while upgrading geometry & art to Prismfall v2 grotto quality (3-row sculpted cliffs, raised northern terraces with stone stairs, regional water/salt-lake/caldera-chasm pools, authentic rails where fitting, glowing wall-mounted cave sconces, 1×2 / 2×2 landmark stamps, denser regional decals, and an atmospheric discovery lore plaque):

| Map | Name | Region | Signature Architectural Upgrade |
|---|---|---|---|
| `519` | Windfall Row Burrow | Elowen | Sea Cave tidepool + sandbar causeway + raised north cider terrace |
| `549` | Brinecut Mine Hollow | Borderland | Salt-mine rail spur (`m.rails`), twin brine sumps, raised north ore deck |
| `567` | Gullcry Caves Icefall | Isenmar | Central Salt Lake ice pool, twin crystal galleries, dual-stair icefall balcony |
| `609` | Rib Road Dune Grotto | Ossaria | Twin sandstone oasis cisterns split by sandbar bridge, 4-wide north temple stair |
| `643` | Miasma Caverns Soot Cellar | Nadir | Twin drainage basins flanking central causeway, glow-cap groves, north pump vault |
| `667` | Cinderhorn Slag Grotto | Ashkaar | Central volcanic caldera chasm (`PIT`) + basalt loop + quench trough + forge terrace |
| `722` | Cloudstair Cable Cut | Zenith | Service rail spur (`m.rails`), coolant sump, raised north winch deck (`cv_pump`) |
| `782` | Hindmoor Veil Hollow | Antumbra | Twin crystal reflection pools flanking central aisle, raised prism dais (`cv_xrose2`/`cv_xblue2`) |

Note: Also fixed `KINGDOM_THEME['Ashkaar']['pool']` from `'Magma'` (not present in TS57) to `'Cave Pool'`.

---

## 4. OPT-5 — All 6 Break-Hunt Fixes Permanently Folded Into Source Layouts

Folded every remaining runtime override from `mapgen/layouts/story_zzz_break_fixes.py` directly into its owning layout generator so regenerating any of these maps preserves the fixes permanently:
1. `865` Reshiram win-guard -> `mapgen/layouts/wyrmrest_frontier.py`
2. `864` Reshiram win-guard + `$game_switches[154] = true if pf_won` -> `mapgen/layouts/story_ch19.py`
3. `701` White Stag `stag_lost` win-guard -> `mapgen/layouts/batch6h_meridian_hart_hoarwood.py`
4. `961` Elder Glass Tree Giratina Origin Trial win-guard -> `mapgen/layouts/ruin_route.py`
5. `483`, `487`, `489` Star Piece bag-check removal -> `mapgen/layouts/crownhaven_capital.py` & `mapgen/layouts/crownhaven_palace.py`
6. `420 -> 820` Hanging Stair landing `(40, 38)` -> `mapgen/layouts/underveil_town.py`
(Note: `deepwood.py` Shelly win-only guard was already folded in.)
