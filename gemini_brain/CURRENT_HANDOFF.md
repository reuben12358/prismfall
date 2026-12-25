# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-25
- **Verified `prismfall` `origin/main` SHA:** `da70de9` (+ this handoff refresh)
  - **`da70de9` — Image-First v3 Full 62-Character Overworld Rebuild (`87` charsets / `174` independent `nlink==1` PNGs, `62/62 HOLISTIC_CLEAN_PASS`) + Anti-Shortcut Craft Law:**
    1. Permanently retired shared ASCII-doll factories (`pf_ow_engine_v2.py` / `pf_cls_lib.py`) and locked the 5 **Anti-Shortcut Craft & QA Guardrails** into `GEMINI.md` and `art_and_animation_standards.md` §11 (vertical slice first, Row-1 benchmark-adjacent + solid-black silhouette lineup QA, anti-clone IoU cap `<= 0.85`, default-FAIL adversarial critic, single clean deploy).
    2. Rebuilt ALL **62/62** characters via the proven **Image-First v3 Pipeline** (`generate_image` anchored on `JUNO / GARRET / NOVA / SHIV` + canonical Battle Front/Portrait → exact `13×13` super-pixel extraction → `13–23` color directional-lit pixel-surgical polish, compact `1×2` HGSS/Desolation eyes, `0px` head boil, alternating `1v3` strides, strict 4-connected `comps == 1` on all `992/992` cells, wider `18×24`/`20×24` `exact2x` cells for heavyweights/capes/staffs/golem, 3D-consistent handedness on all 10 asymmetric prop classes): **13/13 Main Cast** (`25` sheets, avg IoU `0.744`, `0/78 > 0.85`), **12/12 Gym Leaders** (`24` sheets, avg IoU `0.764`, `0/66 > 0.85`), and **37/37 Trainer Classes** (`38` sheets, avg IoU `0.723`, `0/666 > 0.85` — down from `290` clone pairs `>= 0.90` & `5` `1.000` clones; combined `1,891` pairs avg **`0.736`**).
  - **`aae873b` — Act I B2W2 Hype Trailer v3.2 (`media/prismfall_act1_trailer.mp4`):** `83.76s`, `1920×1080 @ 30fps`, `45.2 MB`, 7 fresh `640×360` town/gym scenes + 5 Act-I-legal EBDX battles, 35+ SFX & cries (`-13.7 LUFS`, `TP -1.5 dBFS`, `0` clips), Visual Critic `9.6/10`.
  - **Built atop:** Claude's `535d9a72..f5ecef6b` new-save checks & route docs, and `d3b1abd` `REVIEW 24/25` Velmora Guild Field Help + 19 voiced Quorum fights.
- **Verified `prismfall-play` `gh-pages` SHA:** `e77c58f` (synced live atop `de06394` to `prismfall` `da70de9`; `totalSize=312217238`, `sha=e1c71bc6f15e3c18`, `22,285` entries, 4 `<85 MiB` chunks byte-exact verified; `index-Sqz_CQUQ.js` + `index.html` + `parts.json` cache-busted; round-trip decryption verified **`87/87` Image-First v3 charsets + `6/6` untouched controls SHA-256 MATCH**).
- **Local/VM uncommitted state:** Clean on `origin/main` via `/home/antigravity/pf_wt`.

## Active Milestone
- **ALL 62 IMAGE-FIRST V3 OVERWORLDS (`da70de9`, `62/62 HOLISTIC_CLEAN_PASS`, `87` charsets / `174` PNGs) + `prismfall-play` LIVE SYNC (`e77c58f`) + ACT I TRAILER v3.2 (`aae873b`) COMPLETE & PUSHED.**
- **In progress / partial:** None.

## Exact Technical State
- **Checks Verified Live:** `verify_v3_strict` (`62/62 PASS`, `992/992` cells `exact2x=True`, `semi=0`, `orphans=0`, `4-conn comps==1`, `blk=0.0%`, `head_boil=0px`), full anti-clone IoU (`0/78`, `0/66`, `0/666` pairs `> 0.85`; combined `1,891` pairs avg `0.736`), Adversarial Holistic Lineup QA (`62/62 HOLISTIC_CLEAN_PASS` directly beneath `JUNO/GARRET/NOVA/SHIV`), `174/174` independent `nlink==1` PNG SHA-256 sync PASS, `check_art_wiring.py` (`0 error(s)`), `Game.rgss3a` round-trip (`87/87` v3 charsets + `6/6` untouched controls SHA-256 match, chunk reassembly `e1c71bc6f15e3c18`), `check_brain.py --check` (`PASS`).
- **Active holds:** Human watch + ear check from Reuben on `media/prismfall_act1_trailer.mp4` (v3.2); Reuben's decision on portable PC box (`design/QOL_RESEARCH.md` #6). Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, or `trainers_needed.txt`.

## Next Milestone
1. **Reuben's check on the live `prismfall-play` v3 overworlds (`e77c58f`) & Act I trailer v3.2 (`aae873b`)** — apply any targeted creative notes if requested.
2. **Await Claude's next Glass Horizon drop:** Quorum `#7` (`Halstead` + `Verity`) & `#18` (`Borin`) teams, 96 story teams, and `PG_EP1–9` quest skeletons → place `#7` on `900` & wire `#18` double partner.
3. **Optional polish (non-spritework):** Drop `:stub => true` from `126_Quests_BeautyContest.rb` once Claude updates `run_beauty_contest.rb:219`.
- **Exact files to read first:** `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md`.
