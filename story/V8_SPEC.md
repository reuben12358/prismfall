# Pokémon Prismfall — Frozen v8 Specification (`The Living Jewel`)

> **SINGLE AUTHORITATIVE SPEC (2026-12-28).** Every story doc (`story/00_WORLD_AND_STORY_BIBLE.md`,
> `docs/STORY_REVIEW_PACKET_V8.md`, `CANON.md` §3) quotes this file. `gemini_recommends/REVIEW.md` is a chronological
> changelog of rulings and pushbacks, never a spec. Where prose and live code disagree on what is **built today**,
> live code (`plugins/`, `pbs/`, `mapgen/layouts/`) wins; for what **ships**, this spec wins.
> **Synced to repo state:** `origin/main` `f7f9e013` (2026-12-28).

---

## 1. Canonical Ending Names, Mapping & Post-Game Matrix

There is **no Ch 20 ending menu** (`Core 099`, built). On Route I, `Prismfall::Beliefs.lead` (`Core 085`) selects the
ending directly; all three Route I endings are equals with non-ranking subtitles (`Core 053`, built). All four routes
close on **The Eighteen** (`Bosses 122`) on **The Altar Floor** (`Field Effects 150`, built), followed by the
epilogue, skippable credits roll (`Core 100` / `PF-67`, built), and **The Roads Not Taken** (`Core 100`, built).

| Code | Canonical Card Title | Subtitle (`Core 053`) | Route & Selection Rule | Glass Horizon Post-Game (`S160`) | Status (`f7f9e013`) |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **1A** | **THE OPEN SKY** | *Unbound Plates — Postgame Cap 100 Unlocked* | Route I · `Beliefs.lead == :land` | **YES** | **BUILT** (`dcfe4a6`) |
| **1B** | **THE SEVEN HEARTHS** | *Shared Winter — Postgame Cap 100 Unlocked* | Route I · `Beliefs.lead == :people` | **YES** | **BUILT** (`dcfe4a6`) |
| **1C** | **THE QUIET VIGIL** | *Standing Watch — Postgame Cap 100 Unlocked* | Route I · `Beliefs.lead == :sums` | **YES** | **BUILT** (`dcfe4a6`) |
| **2A** | **THE UNCHAINED SKY** | *Oversight Broken — Postgame Cap 100 Unlocked* | Route II · `lead != :sums \|\| turned_out >= 2` | **YES** | **PLANNED (Step 5 · Prove-or-Fold)** |
| **2B** | **THE COLD BALANCE** | *Marshal Seal — Postgame Cap 100 Unlocked* | Route II · `lead == :sums && turned_out <= 1` | **YES** | **PLANNED (Step 5 · Prove-or-Fold)** |
| **3A** | **SPRING BEHIND THE GLASS** | *Three Open Gates — Postgame Cap 100 Unlocked* | Route III · Player & Ilana hold the Gates together | **YES** | **PLANNED (Step 5)** |
| **3B** | **THE CANDLE THAT REMEMBERS** | *One Shut Door — Postgame Cap 100 Unlocked* | Route III · Ilana's chosen sacrifice vs. player alternative | **YES** | **PLANNED (Step 5)** |
| **4A** | **THE HOLLOW JEWEL** | *Empty Plinth — No Road Back* | Route IV (Ruin) · `kind: :bad` | **NO** | **BUILT** (fights/pier; Solis Ch15–20 Step 4) |
| **4B** | **THE UNFORGIVEN DAWN** | *Cold Rain — No Road Back* | Route IV (Ruin) · `kind: :bad` (unpardoned recoil variation) | **NO** | **PLANNED (Step 4)** |

*Notes locked by ruling (`REVIEW 71–76`, `FEEDBACK_V2` triage):*
- **Total endings: 9** (`1A, 1B, 1C, 2A, 2B, 3A, 3B, 4A, 4B`). Retired draft names (*Living Migration*, *Eighteenth
  Altar*, *Borrowed Crown*, *The Watch*, *The Hearths*, *The Reckoning*) are permanently superseded.
- **`1D` (Empty Ring) & `1E` (The Eighteenth Door) are variations INSIDE `1A`/`1B`/`1C`, NOT separate endings** (`Core 099`, built):
  - **`1D` (`EarnedEnding.empty_ring?`):** Triggered when `turned_out.empty?` and you survived Ch 16. Never replaces
    your earned ending card or Altar act — it changes the Altar witness, hides Reid/Mila/Juno at the pier (leaving
    Roman & Tessa), and leaves the net-mender's Ball case latched on Tessa's porch. Across all `51,030` reachable
    histories, `empty_ring?` is **89.2% `:sums`**, `6.4%` `:people`, and only `4.4%` `:land` (`64 / 51,030 = 0.13%`),
    because `:strike` and `:juno` are `:land` acts that bring Nadir & Verdance out (`052_RebootTallies.rb:42-46`).
  - **`1E` (`EarnedEnding.door_open?`):** Triggered when all 3 towns turned out + honest bridge + Astrid's respect.
    Framed strictly as **communal trust** (trusting your partner + the 3 towns' people to clear both stand doors while
    you hold the choke point against Dr. Solis 4-mon → Ilana 4-mon with no rest between — the opposite of fatal solo
    ego in Ch4/Ch8/Ch10 Game Overs).
- **Post-Game (`Glass Horizon`, `S160`):** Opened by Routes I–III (`1A–3B`). Map `977` is the sole catchable post-game
  Arceus. **`4A` and `4B` are both `kind: :bad` with zero post-game** (settled permanently — never reopen).

---

## 2. Built vs. Planned Implementation Ledger (`f7f9e013`)

| System / Content | Status | Live File / Proposal Reference |
| :--- | :--- | :--- |
| 18-Gym Reboot Spine (`Cap 25 → 90`), Festival (`95`), Post-Game (`100`) | **BUILT** | `001_Config.rb`, `story_reboot_ch1..20.py` |
| No Ch20 menu (`Beliefs.lead` → `1A/1B/1C`), Throne weight `2` + pre-throne tie-break | **BUILT** | `085_WhoYouBecome.rb`, `099_EarnedEnding.rb` |
| Covering for Reid asks Frostwick (`:rb_ch10_reid_back` separate deed) | **BUILT** | `052_RebootTallies.rb`, `story_reboot_ch10.py` |
| Dynamic `082` Festival (4 fights R16→F; Harlan outside R1/R2 quarter; no forced finalist) | **BUILT** | `082`–`084_FestivalWeb*.rb`, `FESTIVAL_WEB.md` |
| *The Eighteen* (all 18 types fixed) on *The Altar Floor* (`7/12/1%`) + 79-char Normal line | **BUILT** | `122_Boss_ArceusEighteen.rb`, `150_Field_AltarFloor.rb` |
| *The Eighteenth Door* (`1E`), *The Roads Not Taken* (`100`), scrolling credits roll | **BUILT** | `099`, `100_RoadsNotTaken.rb`, `story_reboot_ch20.py` |
| Ilana Ch1/4/6/8 scenes, 3 Act I anomaly sightings, active `:land` choices, Ch20 actions & piers, Ch18 camp breather, 15 `STORY_ACE_BREAKS`, 20 profanity/impact upgrades | **BUILT** | `dcfe4a6`, `story_zzz_sightings.py`, `story_zzz_drift.py`, `128_Boss_WaveText.rb` |
| Speech box name plate + narrow face (`95` chars = clean 2 rows) | **BUILT** | `72ea5964` (`PF-71`), `tools/audit/line_length.py` |
| Active-land + 2-speaker Ch4/Ch8 drift rewrites, Ch7 Ilana+Gardevoir scene, Ch9 Prism Falls shared Antumbra beat, Ch19 Mirror Moment, species-agnostic Lead Pokémon beats, philosophy-reactive Altar Floor / Ruin cold floor, late comedy beats | **PROPOSED (Step 3B)** | `gemini_recommends/2026-12-28_external-feedback-v2/PROPOSAL.md` |
| Route I Ch12, Ch18 (`26` lines), Ch14 (`31` lines), Ch19 expansion + Festival Web 2-speaker voice overhaul | **QUEUED (Step 3B)** | `PF-62` Pass 2, `PF-52`, `PF-40`, `PF-63` backdrop |
| **Route IV (Ruin) Step 4:** Dr. Solis Ch15–20 companion arc, visible next-chapter Vex harm, Ch16 mirror staging, `4B` unpardoned recoil scene | **PLANNED (Step 4)** | `PF-39` |
| **Route II (Accord Oversight) Step 5:** Ch5 opt-in, Ch15, Ch20 — **gated by Prove-or-Fold prototype** | **PLANNED (Step 5)** | `PF-38` (see §3) |
| **Route III (Behind the Glass) Step 5:** Ch9 Prism Falls, Ch14 Gravenmoor, Ch20 Mirror Mere (`742`) | **PLANNED (Step 5)** | `PF-38` (see §3) |

---

## 3. Four-Route Architecture, Gates & Scope Rules

One shared 18-Gym road; each alternate route owns **three chapters** (split chapter, one unique middle chapter, its own
Ch 20). Non-owned chapters keep the **same maps and fights**, changing only **1–3 reaction lines** where company differs
(never rewriting 15 chapters of Acts II–IV).

| Route | Owned Chapters | Entry Gate & Design Lock | Finale Structure |
| :--- | :--- | :--- | :--- |
| **Route I — The Open Road** | Default (`Ch1–20`) | Always open; Ch12/19/20 deepened first (Step 3). | Orin (`Lv 100`) → *The Eighteen* → `1A / 1B / 1C` (+ `1D`/`1E`). |
| **Route IV — The Ruin Route** | **Ch12, Ch16, Ch20** | `Core 079` `TIP >= 8` (explicit Vex offers + cold calls; 0–1 offers can never tip) + claiming the Mind Plate at Ch12 (overrides Routes I–III). **Dr. Solis** walks with you from Ch15. Harlan holds Coronation Gate (`495`). | Friends → Orin → *The Eighteen* (cold Altar Floor) → `4A` or `4B` (`:bad`, no post-game). |
| **Route II — Accord Oversight** | **Ch5, Ch15, Ch20** | **Explicit Ch5 opt-in** (unlocked at `Act I sums >= 3`, never forced invisibly; can walk away at Ch5 or break at Ch12). **HARD PROVE-OR-FOLD GATE (2026-12-28):** Prototype Ch5 + Ch15 first and playtest against `:sums` Route I. If it does not feel unmistakably distinct (working inside Orin's Directorate with friends opposing you), **fold its best beats into Route I `:sums` and cut Route II cleanly**. | `2A` Orin + Roman mirror → *The Eighteen*; `2B` Mila + Tessa bar crates → *The Eighteen*. |
| **Route III — Behind the Glass** | **Ch9, Ch14 (Gravenmoor), Ch20 (Mirror Mere `742`)** | **Rebalanced Gate (2026-12-28):** `>= 1` Act I/shared Antumbra sighting (was `>= 2`; plus a required-path Ch9 Prism Falls mirror tremor so exploration luck never blocks a belief-aligned player) + `Ch1–8 land+people >= 5` + choosing to follow Ilana at Prism Falls (`681`). Ch13 Vex raids Darkglass; Ch17 Hollis takes Pixie Plate; Harlan dropped from Ch20. **`3B` Agency Lock:** Ilana's Anchor sacrifice is decided by a real player/Ilana choice against a costly alternative, never a silent tally verdict alone. | Dr. Solis single → You + Ilana vs Orin + Hollis → *The Eighteen* → `3A` or `3B`. |

*Shared Locks Across Routes:*
- Blind-submission Game Overs stay on Route I (`Ch12 :GO_RB_ORIN_COMPACT`, `Ch20 :GO_RB_GILDED_SEAT`).
- Dynamic `082` Festival (4 fights: R16 → QF → SF → Final; healed between rounds) runs on Routes I–III.
- Core lore facts (including the Crownhaven Gate-blast standing order and Orin's physical evidence in Ch1/Ch6/Ch12)
  surface on every route; their meaning changes by route.
- **Ilana's Arc Lock:** Born in Gravenmoor; knows the standing Gate-blast order and wants it never invoked; sincerely
  wrong about Phase One in Ch8 (`635`); plus **one required pre-Ch9 relationship scene with her Gardevoir** on Lake
  Sallow (`641`, Ch7) unrelated to Directorate business so players have a relationship to lose before Ch9.
- **Ch19 Mirror Moment (`PROPOSED Step 3B`):** On Processional Plaza (`495`, Harlan's eve bench before Ch20), Harlan
  names the shape of who you became without naming axes and lets you **confirm your path** OR **defy his read at a
  cost** (a single deliberate counterweight shift of `+2` to another philosophy, recorded on *The Roads Not Taken* —
  never a cheap Ch20 menu).
- **Species-Agnostic Lead Pokémon Beats (`PROPOSED Step 3B`):** One brief beat at Ch12 (post-throne) and one at Ch20
  (pre-Eighteen) reading `$player.able_party[0].name` (never assuming species!) so the player's own partner anchors the
  climax.
- **The Eighteen Philosophy Response (`PROPOSED Step 3B`):** Keep Claude's measured `7/12/1%` 3×6 teams intact; add
  philosophy-reactive Altar pre-wave lines (`:land / :people / :sums / :ruin`), and on **Ruin** have the Altar Floor
  withhold its benevolent Tide/Eclipse/Dawn gifts (ecological recoil — Arceus offers a thief nothing).

---

## 4. Exact Combinatorial Reachability Bounds (`51,030` Histories)

> **Methodology Warning (`FEEDBACK_V2` §2.3):** Every percentage below is an exact **combinatorial reachability bound**
> over all `52,488` valid new-save histories (`1,458` = `2.8%` Premature Ignition Game Over; **`51,030` surviving**;
> verified by `tools/audit/endings_reach.py` & `tools/audit/endings_v7_audit.py`). These prove no path is broken or
> dead — they are **NOT** predictions of human player distributions (which come only from playtesting).

- **Beliefs (`085`, `throne=2` + pre-throne tie-break):** `:people` `38.0%` · `:sums` `35.9%` · `:land` `26.1%` ·
  throne flips `33.9%` · throne picks all 3 `5.4%`.
- **Route I (`51,030` surviving):** `1A Open Sky` `25.9%` · `1B Seven Hearths` `37.9%` · `1C Quiet Vigil` `33.3%` ·
  `empty_ring?` (`1D` variation inside `1A–1C`) `2.9%` (`1,458`: `89.2%` `:sums`, `6.4%` `:people`, `4.4%` `:land`) ·
  `door_open?` (`1E` eligible upper bound, White Banner assumed) `5.1%` (`2,592`).
- **Route II (eligibility `Act I sums >= 3`):** `24.9%` eligible → `2A` `72.8%` / `2B` `27.2%`.
- **Route III (`Ch1–8 land+people >= 5`):** `69.4%` belief-eligible (selection driven by Ch9 Prism Falls choice + `>= 1`
  sighting) → `3A` `65.9%` / `3B` `34.1%` *(pre-choice-agency baseline)*.
- **Route IV (Ruin):** `079` max story weight `4/8` (`0–1` Vex offers can never tip); `4B` bond-eligible `55.5%`.
- **Festival Web (`082`):** The opponent your road points to reaches the Final in `52.4%` of histories; Harlan never
  appears before the semi-final.
