# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-25
- **Verified `prismfall` `origin/main` base:** `f5ecef6b` (built atop Claude's `535d9a72..f5ecef6b` new-save checks & route docs, `d3b1abd` `REVIEW 24/25` Velmora Guild Field Help + 19 voiced Quorum fights, and `13c544c` 132 overhauled OWs)
- **Act I B2W2 Hype Trailer v3.2 (`media/prismfall_act1_trailer.mp4`):**
  1. **Rebuilt from first principles (`tools/trailer/build_act1_b2w2_hype.py`):** Authentic Gen 5 BW/B2W2 hype-trailer pacing (`83.76s`, `2,512f`, `1920×1080 @ 30fps`, H.264 High L4.0 `bt709` `yuv420p`, `45.2 MB`) anchored on Rev 2.1 Act I story escalation (Harlan & Zygarde 10% cold open → pixel-art town panoramas & heroes → Fab Four Velmoran forms → 4 Warden VS splashes, gyms & clashes → 4 Rivals' human fire → Lumen Blackout siege → 2v2 Plate Vault Tag Battle → Reid swept 6–0 in the rain → Orin Vey smiling-savior twist → Title finale).
  2. **Brand-new native captures (`tools/trailer/capture_act1_v3_world.rb`, `capture_act1_v3_battles.rb`):** 7 fresh `640×360` Act I town/gym scenes + 5 fresh 100% Act-I-legal EBDX battles (`Pignite, Servine, Dewott, V.Kricketune, V.Drifblim, V.Seaking, V.Ledian, Meloetta, Leavanny, Araquanid, Gyarados, Rotom, Kilowattrel, Gardevoir, Milotic, Zygarde 10%`). Zero Garchomp, zero plate CGI (`pf_stage_*`), zero battle textboxes/HP HUDs in action cuts, zero pre-reboot BGM or canon leaks.
  3. **Broadcast-safe audio + SFX mix:** 100% Rev-2.1-clean soundtrack (`Mood - Mystery` → `Town - Ferrows Landing` → `Battle trainer` → `Battle - Arceus` → `Ending - Homecoming` → `Title - Prismfall`) + 35+ real game SFX & Pokémon cries with active music ducking (`-4 to -6 dB`), 2-stage float-precision mux (`44.1 kHz` stereo AAC-LC `192k`, `-brand mp42 +faststart`, positive `pts_time=0.043s`), measured `-13.7 LUFS`, `LRA 10.4 LU`, `True Peak -1.5 dBFS`, `0` clipped samples.
  4. **Final Visual Sign-Off Critic:** `9.6 / 10` across all 4 updated QA sheets (55 panels, 0 regressions).
- **Verified `prismfall-play` `gh-pages` SHA:** `de06394` (`totalSize=312224030`, `sha=1d333de1b245bdc1`, `22,285` entries, 4 chunks byte-exact verified).
- **Local/VM uncommitted state:** Clean on `origin/main` via `/home/antigravity/pf_wt`.

## Active Milestone
- **Act I Story Trailer v3.2 COMPLETE & PUSHED to `origin/main` (`media/prismfall_act1_trailer.mp4` + `tools/trailer/` scripts).**
- **Prior `REVIEW 24/25` Non-Spritework Deliverables (`d3b1abd`) LIVE on `prismfall-play` (`de06394`).**

## Exact Technical State
- **Checks Verified Live:** `ffprobe` (`1920×1080 @ 30fps`, `44100 Hz` stereo AAC-LC, `pts_time=0.043s`, `flags=K__`), `ffmpeg ebur128=peak=true` (`-13.7 LUFS`, `LRA 10.4 LU`, `True Peak -1.5 dBFS`, `0` clips), `rg` canon leak scan (`ZERO_CANON_LEAKS`), Visual Director Critic v3.2 (`9.6/10`, 4/4 polish fixes verified, 0 regressions), `check_brain.py --check` (`PASS`).
- **Active holds:** Human watch + ear check from Reuben on `media/prismfall_act1_trailer.mp4` (v3.2); Reuben's decision on portable PC box (`design/QOL_RESEARCH.md` #6). Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, or `trainers_needed.txt`.

## Next Milestone
1. **Reuben's watch & ear check on `media/prismfall_act1_trailer.mp4` (v3.2)** — apply any final creative/pacing/mix notes if requested.
2. **Await Claude's next Glass Horizon drop:** Quorum `#7` (`Halstead` + `Verity`) & `#18` (`Borin`) teams, 96 story teams, and `PG_EP1–9` quest skeletons → place `#7` on `900` & wire `#18` double partner.
3. **Optional polish (non-spritework):** Drop `:stub => true` from `126_Quests_BeautyContest.rb` once Claude updates `run_beauty_contest.rb:219`.
- **Exact files to read first:** `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md`.
