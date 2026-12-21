# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-20
- **Verified `prismfall` `origin/main` SHA:** `3fc6c94` (`feat(maps): Every-Map Faults Pass — 0 encounter faults (746 grass), wire 6 active unreached maps (195/198/199/900/901/905), scrub 164 Gemini stage-direction boxes`)
- **Verified `prismfall-play` `gh-pages` SHA:** `c0de050` — **Full World Web Playtest Edition** live at `https://reuben12358.github.io/prismfall-play/` (Option A Gen 9 Pack 3.3.8 + EBDX 3.1, all 669 maps, Fernveil + PMD, 63 synced battle fields, 163 audio tracks, 297 MB / 4 chunks)
- **Local/VM uncommitted state:** Clean after push via `/home/antigravity/pf_wt`
- **Triple-sync status:** No graphics edited this milestone (`tools/check_art_wiring.py`: `0 error(s), 1 gap(s)`)

## Active Milestone
- **Just finished & pushed (`3fc6c94`, 124 files):**
  1. **Encounter Faults -> `0` across all 669 maps:** Painted `26` storm-swept rooftop tall-grass tiles (`K.SH_TALL`, TS `60` tile `4838`, `tag=2`) on `746 Stormwatch Spire Roof` (`mapgen/data/raw/746.npy` + `mapgen/layouts/batch6c_zenith_spire.py`, preserving all Claude story/box/EW/OA layers on `746_stormwatch_spire_roof.yaml`).
  2. **All 6 Active Unreachable Maps Wired & Reachable (`unreached` `14 -> 8`):**
     - `180 -> 195` (`East Promenade to Spire District 1/2` at `[91, 13..14]` -> `195 [1, 35]`, open in Act I for Magnus Familiar Faces cameo).
     - `185 -> 198 -> 199` (`Executive Lift` at `185 [14, 5]` -> `198 [15, 17]`, opens at `STORY_CHAPTER >= 6 || badge_count >= 5`).
     - `100 -> 900 -> 901/905` (`Captain Edda (Shardfall Ferry)` at `100 [35, 56]` -> `900 [24, 46]`, Page 2 `cond: {switch: 160}`, unlocking Hallow Strait, Seabed, Shardfall Isles, Four Tapu Monoliths, Latiasite/Latiosite, Paradox Crater).
  3. **164/164 Gemini-Owned Stage-Direction Text Boxes Scrubbed:** Cleaned all 57 affected specs + `mapgen/gen_loomhouse.py` (`131`) & `mapgen/gen_playhouse.py` (`154`); rebuilt all 60 maps cleanly (`MapNNN.rxdata`).
  4. **Claude Hand-Off Filed:** `gemini_recommends/2026-12-20_every-map-faults-pass/PROPOSAL.md` lists the 41 remaining bracketed lines in Claude-owned `mapgen/puzzles/dungeons.py` and `story_*.py` + regenerating `docs/MAP_FAULTS.md` / `design/map_faults.json` / `design/POKEMON_BY_BADGE.md`.
- **In progress / partial:** None.

## Exact Technical State
- **Checks verified on `3fc6c94`:**
  - `tools/audit/map_faults.py --kind encounter`: **`0 finding(s) on 669 map(s)`**.
  - `tools/audit/map_faults.py --kind unreached`: **`8 finding(s)`** (ONLY puzzle children `134/549/554`, Ch13 autorun `956`, and intentionally unlinked pre-reboot Ruin Route `960–963`).
  - `tools/audit/map_faults.py --kind text --map <60 edited>`: **`0` Gemini findings** (only `5` Claude `story:` lines remain on `160/344/521`).
  - `mapgen/reach.py <60 edited>`: **`0 REACH problem(s) on exact maps`** (`0` `STANDON`, `0` `ARRIVAL`).
  - `RubyVM::InstructionSequence.compile`: **`2,246` scripts across `60` specs, `0` failures**.
  - `mapgen/map_audio.py --check`: **`669` maps, `0` warnings**; `mapgen/export_tilesets_rxdata.py --check`: up to date; `tools/check_art_wiring.py`: **`0 error(s), 1 gap(s)`**.
- **Active locks & VM notes:**
  - `GEMINI_API_KEY` is **UNSET** in this VM (remind Reuben to set AI Studio credits + spend cap before any NB3 AI image batch, Law 26).
  - `BANNED` pre-reboot cast (`Kestrel/Valen/Morwen/Voss/Hesper/Meridian/Hollow/Octave`) & scrapped Rejuv cameos (`Venam/Melia/Alexandra`) permanently removed — Rev 2.1 cast ONLY.
  - Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `mapgen/puzzles/proof_cache.json`, or partial `trainers_needed.txt`.
  - Locked approvals: 28/28 Velmoran forms, 12 Gym Leaders (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`), `PLAYER_A/C/F`, 7 Forefathers cameos.

## Next Milestone
- **Next target (highest-impact open `(Gemini)` waves):**
  1. **Web Playable Refresh (`prismfall-play`) OR Playtest Feedback:** Rebuild & deploy `prismfall-play` once Claude lands stand-in retirement / remaining `MAP_FAULTS` tweaks (now includes the 13 Fernveil sprites + 60 fixed maps + 6 newly reachable maps + `746` grass), or address any Reuben web playtest feedback.
  2. **Voice Pass Wave (`114_Quests_Megas.rb` Ring-Day / Blacksmith's Pride / Forge Remembers, `128_Quests_Errands.rb`, `140_BadgeTier_Rumours.rb`)** or **Fernveil Part II Stealth Map**.
  3. **Character Art Rethink Wave 2:** 7 remaining Gym Leaders (`DORIAN, TAMSIN, MARISOL, SAHAR, JUNO, ODESSA, SIGRUN`) or `PLAYER_B/D/E`.
- **Exact files to read/edit first:** `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md`, `gemini_recommends/REVIEW.md` tail.
- **Open decisions / blockers:** None.
