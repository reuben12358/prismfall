# Proposal: Every-Map Faults Pass — Gemini Side Landed + Remaining Claude Layer Hand-Off

**Date:** 2026-12-20  
**Owner:** Gemini -> Claude  
**Related:** `docs/MAP_FAULTS.md`, `design/map_faults.json`, `gemini_recommends/REVIEW.md` ("Every map")

---

## 1. Completed & Pushed by Gemini (`60` rebuilt maps)

1. **Encounter Faults -> `0` across all 669 maps (`746 Stormwatch Spire Roof`):**
   - Painted `26` walkable storm-swept rooftop tall-grass tiles (`K.SH_TALL`, TS `60` tile `4838`, `tag=2`) on open, event-free wing terraces & northern rim of `mapgen/data/raw/746.npy` (and mirrored into `mapgen/layouts/batch6c_zenith_spire.py` without touching `746_stormwatch_spire_roof.yaml` so all Claude story/box/EW/OA layers remain untouched).
   - `580, 581, 860, 861, 880, 886` and all 21 former empty routes were already `0` faults on `3c7da14`.

2. **All 6 Active Unreachable Maps Wired & Verified (`unreached` 14 -> 8):**
   - **`180 Lumen Concourse -> 195 Lumen City - Spire District`:** Added `East Promenade to Spire District 1/2` warps at `180 [91, 13]` & `[91, 14]` -> `195 [1, 35]` facing `right` (open in Act I so Warden Magnus's Familiar Faces cameo on `195` is reachable!).
   - **`185 Lumen Spire - Lobby -> 198 Meridian Spire - Executive Gallery -> 199 Dark Stone Core`:** Added `Executive Lift` at right lift alcove `185 [14, 5]` (tile `25935`) -> `198 [15, 17]` facing `up`, gated on `$game_variables[102] >= 6 || $player.badge_count >= 5` (matching `OPEN_LUMEN`).
   - **`100 Ferrow's Landing -> 900 Hallow Strait -> 901 Seabed & 905 Shardfall Isles`:** Added `Captain Edda (Shardfall Ferry)` at `100 [35, 56]` (Page 1 blank/through pre-postgame; Page 2 `cond: {switch: 160}` `EDDA` facing `left` -> transfers to `900 [24, 46]` facing `up`), unlocking Hallow Strait, Seabed, Shardfall Isles, the Four Tapu Monoliths, Latiasite/Latiosite, and Paradox Crater.
   - **Intentionally left untouched:** `960–963` (pre-reboot Ruin Route containing retired cast), `956` (Ch13 `Memory (street)` autorun), and puzzle-room children `134`, `549`, `554`.

3. **164 Gemini-Owned Stage-Direction Text Boxes Scrubbed (57 specs + `gen_loomhouse.py` / `gen_playhouse.py` rebuilt):**
   - Removed leading `(...)` narration/choice wrappers and inline `Speaker: (stage direction)` brackets across all 57 Gemini-owned spec files (`story is None`) plus `mapgen/gen_loomhouse.py` (`131`, 8 lines) and `mapgen/gen_playhouse.py` (`154`, 10 lines) so future `build.py` runs keep them clean, with zero RubyVM ISeq errors (`2,246` scripts checked, `0` failures).

---

## 2. Small Remaining Hand-Off for Claude (Claude-Owned Files)

1. **Remaining `41` bracketed lines in Claude-owned `story_*.py` / `mapgen/puzzles/`:**
   - `mapgen/puzzles/dungeons.py`: L240 (`522 Chime post` `"Juno: (from beyond the Veil) ..."`) & L276 (`562 Frozen thread` `"(Curtains: {1})"` x3).
   - `story_ch4.py`: `160` (`"(Haul the chain with him.)"`), `161` (`"(Drink it.)"`, `"(Save it for later.)"`).
   - `story_ch8.py`: `243` (`"(Dodge.)"`, `"(Accept your fate.)"`), `652` Oath-gate x13 (`"(Hand on the bronze.) No."`, `"(Say nothing.)"`).
   - `story_ch12.py`: `326` (`"(Let go of the rope)"`).
   - `story_ch13.py`: `344` (`"(Say nothing.)"`).
   - `story_reboot_ch2.py`: `521` `RB Forest-road cordon 1..3` (`"(Tape across the forest lane...)"`).
   - `story_zzz_fernveil.py`: `524` `RB Sealed Leaf Scroll` (`"(Leaf-marks found so far: {1} of 5.)"`).
2. **Regenerate `docs/MAP_FAULTS.md`, `design/map_faults.json`, and `design/POKEMON_BY_BADGE.md`** so the newly reachable maps (`195`, `198`, `199`, `900`, `901`, `905`) and `746`'s newly active `Land` table register in the availability & badge sheets.
3. **Optional `story_zzz_door_fixes.py` mirror:** Mirror the 3 new links (`180 -> 195`, `185 -> 198`, `100 -> 900`) into `story_zzz_door_fixes.py` if you want them guarded against any future full layout regeneration of `100`/`180`/`185`.
