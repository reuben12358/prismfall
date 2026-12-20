# Fernveil — The Hidden Village & Ninja Questline ("The Veil of Leaves")

Design and handoff specification for the Hub Town (`design/HUB_TOWN.md`, `plugins/Prismfall Core/062_Hub.rb`).

- **Village Name:** **Fernveil** (`Prismfall::Hub::NAME = "Fernveil"`)
- **Maps:**
  - **Map 530 — Fernveil** (Outdoor forest-canopy hub reached from **Gossamer Wood, Map 524**, via the hidden five-mark path after Gym 2; Fly Point registered).
  - **Map 531 — Fernveil Pokémon Center** (Timber healing lodge with Nurse Joy, PC storage, and Elder Suki the Move Relearner).

---

## 1. Hub Facilities (Live on Map 530 & Map 531)

| Facility | NPC / Object | Script Call | Notes |
|---|---|---|---|
| **Job Board** | Board Keeper **Hana** + Cedar Notice Board | `pf_hub_board` / `pf_hub_rank` | Rescues, outlaws, deliveries; ranks Normal → Master |
| **Hollow-Oak Bank** | Clerk **Old Bram** | `pf_hub_bank` | Savings protected against blackout fees (`054_BlackoutFee.rb`) |
| **Pip's Fern Press** (Juice Bar) | **Pip** | `pf_hub_cafe` | 3 berries → EV or friendship drink |
| **Twin Canopy Stall** (Shop) | Brothers **Tilo & Milo** | `pf_hub_shop` | Stock scales with Board Rank + Badges (Heart Scales at Gold+) |
| **Kaito Dojo Envoy** | **Disciple Kenji** | `Prismfall::KaitoDojos.talk_envoy(530)` | EV training & spars (`044_KaitoDojos.rb`) |
| **Healing & PC Storage** | Nurse Joy & PC (Map 531) | Standard Essentials heal + PC | Full restore + item/Pokémon storage |
| **Move Relearner** | **Elder Suki** (Map 531) | `pbRelearnMoveScreen` (1 Heart Scale) | Relearn forgotten moves |

---

## 2. The Cast & Trainer Classes (for Claude's `pbs/trainer_types.txt` & `pbs/trainers.txt`)

Stand-in sprites (`NPC 05`–`NPC 26` / `trainer_NINJA_BOY` etc.) cover them until art is drawn.

| Role | Name | Proposed Trainer Type | Part | Notes |
|---|---|---|---|---|
| Board Keeper | **Hana** | — (NPC) | Hub | Warm, brisk, keeps the rank bell polished |
| Bank Clerk | **Old Bram** | — (NPC) | Hub | Retired wood-carver; never loses a coin |
| Juice-Bar Keeper | **Pip** | — (NPC) | Hub | Energetic berry brewer with purple-stained sleeves |
| Twin Shopkeepers | **Tilo & Milo** | — (NPC) | Hub | Finish each other's sentences; Kecleon-style banter |
| Move Relearner | **Elder Suki** | — (NPC) | Hub | Remembers every technique taught under the ferns |
| Academy Master | **Master Renzo** | — (NPC) | I–V | Runs the Academy courtyard; records Entrance Test facts |
| Academy Students (×3) | **Kai**, **Nori**, **Taro** | `NINJA_GENIN` ("Fernveil Genin") | I | Act I Entrance Test (Lv 18–20, post-Gym 2) |
| Village Partner | **Mei** | `NINJA_KUNOICHI` ("Fernveil Kunoichi") | II | Act II stealth run + doubles ally; recorded as `:partner` |
| Rogue Ninja | **Kage** | `NINJA_ROGUE` ("Leaf-Breaker") | III | Act III Isenmar chase boss (Lv 55–58, post-Gym 9) |
| Copy-Ninja | **Ren** | `NINJA_PHANTOM` ("Copy-Ninja") | IV | Act IV Clone Gauntlet (`pf_clone_gauntlet(:fernveil_copy, [:NINJA_PHANTOM, "Ren", 0])`) |
| Village Chief | **Chief Haru** | `NINJA_CHIEF` ("Fernveil Chief") | V | Act V / Post-game succession fight (Lv 84–88, boss rules) |

---

## 3. Five-Part Questline ("The Veil of Leaves")

### Part I — The Five Marks (Act I, after Gym 2 / Badge 2)
- **Trigger:** A **Sealed Leaf Scroll** pinned to a stump in **Gossamer Wood (524)** (visible once `$player.badge_count >= 2`).
- **Beat 1 (The Hunt):** Five carved leaf-marks hide on five silver-birches around Gossamer Wood (524). Finding all five (`pfm_set(:fv_marks_found)`) parts the dense bramble curtain on Gossamer Wood's eastern hollow, revealing the hidden footpath into **Fernveil (Map 530)**.
- **Beat 2 (Welcome to Fernveil):** **Chief Haru** greets the player at the Lantern Gate. All Hub services (Job Board, Bank, Juice Bar, Twin Shop, Pokémon Center, Fly Point) unlock immediately.
- **Beat 3 (Academy Entrance Test):** **Master Renzo** invites the player to earn their Leaf Ribbon in the Academy Courtyard by defeating three students back to back: **Genin Kai**, **Genin Nori**, and **Genin Taro**.
  - **Gauntlet facts recorded at test start:**
    - `Prismfall::CloneGauntlet.record(:academy_lead, $player.party[0].species)`
    - `Prismfall::CloneGauntlet.record(:academy_badges, $player.badge_count)`
  - **Reward (Claude):** Leaf Ribbon flag + early utility reward (e.g. `SMOKEBALL` + `EXPCANDYS` ×3).

### Part II — Shadow of the Canopy (Act II, after Gym 5 / Badge 5)
- **Trigger:** Talk to **Kunoichi Mei** in Fernveil's Academy Courtyard (`$player.badge_count >= 5` and Part I done).
- **Beat 1:** Directorate timber-scouts have been mapping the canopy near the Briarwick border. Mei brings you on a quick stealth sweep (reusing Tessa's shrine vision-cone sneaking) to slip past their lanterns and cut their signal stakes.
- **Beat 2:** Cornered at the ridge, you and **Kunoichi Mei** fight a Doubles Battle against two Directorate Recon operatives.
  - **Gauntlet fact recorded:**
    - `Prismfall::CloneGauntlet.record(:partner, "Kunoichi Mei", decoys: ["Genin Kai", "Genin Nori", "Master Renzo", "Chief Haru"])`
- **Reward (Claude):** Act II utility reward (e.g. **Expert Belt** or **Smoke Ball** + **Exp. Candy M ×3**; **Froakie moved to Start of Act IV per Reuben 2026-12-19**).

### Part III — The Stolen Scroll (Act III, after Gym 9 / Badge 9)
- **Trigger:** Alarm bells ring in Fernveil (`$player.badge_count >= 9` and Part II done). **Master Renzo** reports that **Leaf-Breaker Kage**, a former student, stole the **Forbidden Scroll of Dew** and fled north into Isenmar.
- **Chase (3 stops):**
  1. **Ebbmouth Pier (160):** A dockhand saw a hooded runner leaping roof-to-roof toward the snow road.
  2. **The Whalebone Road (712):** Kage's smoke-bomb decoy triggers a brief ambush line and points east to Rimeholt.
  3. **Rimeholt Thane's Harbour (300):** Corner Kage on the ice quay — battle `[NINJA_ROGUE, "Kage", 0]`.
- **Resolution:** Return the Scroll to Chief Haru in Fernveil. **Reward (Claude):** TM U-turn / Shadow Sneak or Wise Glasses / Muscle Band.

### Part IV — Five Shadows, One Truth (Act IV: Start → Badge 12, Finale → Badge 15)
- **Opening Gift — Start of Act IV (`$player.badge_count >= 12` / Ch13, after Part III):** **Chief Haru** entrusts Fernveil's stream-raised **Froakie** (`EventMons` gift) as your Act IV partner before the Directorate's inner-circuit push begins *(moved from Act II per Reuben 2026-12-19 — pending Claude's balance sign-off on Torrent vs Protean at 12 badges)*.
- **Trigger — Clone Gauntlet (`$player.badge_count >= 13` / Act IV, or Badge 15 finale):** **Illusionist Ren** challenges the player in Fernveil's central square (`$player.badge_count >= 13` and Part III done).
- **Mechanic:** Calls `pf_clone_gauntlet(:fernveil_copy, [:NINJA_PHANTOM, "Ren", 0])` (already built in `062_Hub.rb`!). Five copies stand in the square; four lie about your own journey (first partner, Academy lead, Academy badges, Mei as stealth partner, current badges) while only the true Ren tells the truth.
- **Reward — End of Act IV (`$player.badge_count >= 15`, Ch16, alongside Brann's Mega Ring):** **Greninjite (`:GRENINJITE`)** + rank points bonus *(per Reuben 2026-12-19 — pending Claude's balance check vs `S_MEGA_BADGES = 16` / Gym 16 Nyx, plus bumping the harness/`ref/ebdx/PBS` to Gen 9 Pack 3.3.8 per `design/MEGA_EVOLUTION.md §3.5`)*. If Ren is beaten at Badges 13–14 before the Mega Ring is forged, Chief Haru holds the humming heartstone until Badge 15 (or Ren's gauntlet unlocks at Badge 15).

### Part V — The Leaf Crown (Act V / Post-game, after Gym 17 / Badge 17)
- **Trigger:** **Chief Haru** waits beneath the Elder Fern Shrine at the north end of Fernveil (`$player.badge_count >= 17` and Part IV done).
- **Fight:** Full 6v6 succession battle `[NINJA_CHIEF, "Haru", 0]` (boss-tuned ninja squad with Greninja / Mega Greninja ace + Shedinja coverage per `run_shedinja.rb`).
- **Reward (Claude):** Fernveil's heirloom held item (e.g. **Focus Sash** / **Loaded Dice** or bespoke village charm) + title "Shadow of Fernveil" in Chief Haru's dialogue.

---

## 4. Open Balance & Tooling Check for Claude (Reuben 2026-12-19)
1. **Froakie at Start of Act IV (Badge 12, Ch13):** Froakie is already one of the 27 Lv 5 starters (`001_Config.rb`), while non-starter Greninja sits at floor 16 (`design/line_floors.json`, S-band via XY Uber Protean). Does giving **Froakie** (Torrent vs Protean?) at **12 badges** fit Act IV balance (Gyms 13 Bastian Rock, 14 Ysolde Ghost, 15 Magnus Steel)?
2. **Greninjite at End of Act IV (Badge 15, Ch16, alongside Brann's Mega Ring):** Does **Mega Greninja** at 15 badges fit Act IV/V balance (against Gym 16 Nyx Dark and rule `S_MEGA_BADGES = 16`), or should it wait for 16 badges?
3. **Gen 9 Pack 3.3.8 harness bump:** `:GRENINJITE` is a Legends Z-A stone already in the shipped 3.3.8 base (`design/MEGA_EVOLUTION.md §3.5`); confirm when the harness/`ref/ebdx/PBS` moves from 3.2.5 → 3.3.8 so `:GRENINJITE` compiles cleanly.

