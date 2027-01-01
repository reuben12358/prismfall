# P1 Canon Polish, Stand-In Battle Voices & Open Rulings (`PF-13`, `PF-14`, `PF-15`, `PF-16`, `PF-20`)

**Date:** 2027-01-01 · **Author:** Gemini · **Status:** `READY_FOR_CLAUDE` (zero rush — wire behind `PF-76` or bundle opportunistically with PBS / layer passes)
**Zero toe-stepping:** Every Gemini-owned map, spec, layout, and `story_zzz_directorate_words.json` fix from **`PF-13`**, **`PF-16`**, and **`PF-19`** is ALREADY applied, rebuilt, and verified on `origin/main` in **REVIEW 96**. This document contains **only** the Claude-owned PBS / plugin / `story_*.py` / harness pieces plus Gemini's definitive canon rulings for **`PF-14`** and **`PF-20`**.

---

## 1. `PF-15` — All 20 Remaining Stand-In `LoseText` Lines (`pbs/trainers.txt`)
*(Each trainer has `Standard / Hard / Casual` variants sharing one `LoseText`. Every line is `<= 85` chars, zero em-dashes, zero pre-reboot leaks, zero theme-word bloat.)*

### 1.1 `REVIEW 55.1` — Quest Ambush Pair (`pbs/trainers.txt`, called by `123b_Quests_Cat_Nadir_Ashkaar.rb`)
*(Note: Rask's old stand-in echoed `123b:537` `"Crazy dog... keep the tin!"` almost verbatim — rewritten cleanly to feed into his retreat!)*

| Trainer Block (`v` / Hard / Casual) | `pbs/trainers.txt` Lines | New `LoseText` (exact replacement) |
|---|---|---|
| `[ASHKAAR_SOLDIER_M,Deserter Rask,56]` (`56/156/256`) | `63398, 63426, 63458` | `Mutt bites harder than my old sergeant. Take the rations and choke on 'em.` |
| `[ASHKAAR_EMBER_RIDER,Poacher Krell,57]` (`57/157/257`) | `63490, 63518, 63550` | `Tch. A clutch that imprints on a stranger won't fetch copper in Duneholt anyway.` |

### 1.2 `REVIEW 56.2` — Gym 14 Edric (`392` Dead Nave, `pbs/trainers.txt`)
| Trainer Block | Lines | New `LoseText` |
|---|---|---|
| `[LANTERN_ACOLYTE,Edric]` (`0/100/200`) | `29216, 29231, 29246` | `Steady wick through both halves of the nave. Go on down to the Requiem Crypt.` |

### 1.3 `REVIEW 56.2` — Gym 15 Cogsworth House Trainers (`411`/`412`, `v81/181/281`)
| Trainer Block | Lines | New `LoseText` |
|---|---|---|
| `[ENGINEER,Brace,81]` (`81/181/281`) | `53417, 53436, 53455` | `Gauge never even redlined on your end. Unclip and head up the gantry.` |
| `[SUPERNERD,Garrod,81]` (`81/181/281`) | `53541, 53560, 53579` | `Two switches synced on the first pass? Okay, fine, you read the schematic better.` |
| `[SCIENTIST,Thora,81]` (`81/181/281`) | `53603, 53623, 53643` | `The coils stayed in phase. My squad's the part that blew a fuse.` |
| `[SUPERNERD,Nim,81]` (`81/181/281`) | `53668, 53687, 53706` | `Breaker tripped before my Ace even warmed up. Magnus is gonna roast my logs.` |
| `[COOLTRAINER_M,Galen,81]` (`81/181/281`) | `53730, 53749, 53768` | `Floor check cleared. Stamp your own slip; I've got repairs to write up.` |

### 1.4 `REVIEW 56.2` — Gym 16 Underveil House Trainers (`431`/`432`, `v81/181/281`)
| Trainer Block | Lines | New `LoseText` |
|---|---|---|
| `[BURGLAR,Tully,81]` (`81/181/281`) | `53903, 53922, 53941` | `Clean hands, quick feet. Didn't even leave me a pocket to pick.` |
| `[BURGLAR,Latch,81]` (`81/181/281`) | `53965, 53983, 54001` | `Fair knock, fair toll. Take the lantern and leave my lockpicks alone.` |
| `[GAMBLER,Jeb,81]` (`81/181/281`) | `54023, 54042, 54061` | `Five-to-one against a surface kid and I still ate dirt. Douse Lantern Two.` |
| `[ROCKER,Bragi,81]` (`81/181/281`) | `54085, 54104, 54123` | `Lost the downbeat halfway through bar two. Your set, kid.` |
| `[LADY,Rosamund,81]` (`81/181/281`) | `54147, 54171, 54195` | `Genuine cut, zero paste. I cannot afford another round with you.` |
| `[COOLTRAINER_F,Lucasta,81]` (`81/181/281`) | `54303, 54322, 54341` | `You didn't blink at the sleight once. Nyx is going to enjoy this.` |

### 1.5 `REVIEW 56.2` — Gym 18 Weighing Hall (`471`–`473`) + Valdr + Bell-Ringer Peal (`870`)
| Trainer Block | Lines | New `LoseText` |
|---|---|---|
| `[COOLTRAINER_F,Isolde,83]` (`83/183/283`) | `32528, 32549, 32573` | `Sure boots on wet basalt. Watch the lava ebb when you cross the spine.` |
| `[ASHKAAR_EMBER_RIDER,Vharn,83]` (`83/183/283`) | `38207, 38228, 38259` | `Took our full thermal draft and didn't buckle. Climb on up.` |
| `[ASHKAAR_EMBER_RIDER,Ashild,83]` (`83/183/283`) | `38423, 38444, 38475` | `Cool head under chained fire. Go try your luck with Ingrid's statues.` |
| `[ASHKAAR_EMBER_RIDER,Kessa,83]` (`83/183/283`) | `38633, 38654, 38685` | `Alright, you earned the ridge. Let the stone dragons weigh you next.` |
| `[ASHKAAR_EMBER_RIDER,Valdr]` (`0/100/200`) | `38702, 38718, 38744` | `Walked clean across Ashkaar's furnace without flinching. Scale A is yours.` |
| `[GENTLEMAN,Peal]` (`0/100/200`) | `38755, 38776, 38807` | `Clear bronze right to the rim! My Bronzong hasn't rung like that in years.` |

---

## 2. `PF-13` — Claude Remainder to Drop `Morwen` Globally (`new_story_text_allowed.rb:9`)
Gemini has already scrubbed **every live reboot `Morwen` string** across all 7 Gemini-owned maps (`380, 383, 384, 390, 393, 804, 893` — preserving internal `"Morwen's echo"` event IDs, `pf_echo_follow` args, and `sprite: MORWEN` so `027_Gravenmoor.rb:477` and `run_story_hooks.rb` never break!). Only **3 Claude-owned items** remain before `new_story_text_allowed.rb:9` can drop `(?:Warden\s)?Morwen(?:\sVane)?(?:'s)?`:

1. **`pbs/trainers.txt:1679, 1726, 1773`** (`[LEADER_YSOLDE,Ysolde]`, `0/100/200`):
   - Replace `LoseText = The candles are still lit. ...Morwen would have liked you.`
   - With: `LoseText = The candles are still lit. ...Althea would have liked you.`
2. **`mapgen/layouts/story_ch15.py:640, 652` → re-run `story_reboot_gyms45.py` + rebuild `394`:**
   - Replace `"Morwen taught me in this room."` → `"Althea taught me in this room."`
   - Replace `"There. Morwen's room has a new name in it."` → `"There. Althea's room has a new name in it."`
3. **`tools/harness/new_story_text_allowed.rb:9`:**
   - Drop `(?:Warden\s)?Morwen(?:\sVane)?(?:'s)? |` from `ALLOWED_WORDS` once #1 and #2 land (and optionally drop `[929, "Observer Tobin", "Dr. Quent"]` on `:24`, since Gemini just scrubbed `929` in REVIEW 96!).

---

## 3. `PF-16` — Claude Remainder (PBS / Plugin / `story_*.py` Name & Continuity Fixes)
Gemini has already fixed **every Gemini-owned `PF-16` item** (`Oath Seal`, `Drake Seal`, `Ember-Rider` speaker tags across `461/472/473/872/892`, `929` Observer Tobin + The rim Ruin-aware branch, and `499` Larch Sliver Stall `/4`). Only **4 Claude-owned items** remain:

1. **Duplicate `Bersi` (`[ISENMAR_TRENCHER, Bersi]` vs Bersi Gullsong):**
   - Rename `[ISENMAR_TRENCHER, Bersi]` (`0/100/200`) → **`[ISENMAR_TRENCHER, Halvor]`** in `pbs/trainers.txt:37511, 37532, 37563` and `tools/trainer_gen/gen.py:2041, 2072, 2082`.
   - Once renamed in PBS, ping Gemini (or patch via `story_zzz_new_story_lines.py`) to swap `TrainerBattle.start(:ISENMAR_TRENCHER, "Bersi")` → `"Halvor"` on `921_skaldfast_outer_walls.yaml:194` (`batch6c_war_fortresses.py:773-774`) and `920_rimed_sands.yaml:70` (`war_craft.py:767` / `war.py:357`).
2. **`Rocker Vex` vs `Fixer Vex`:**
   - Rename `[ROCKER, Vex]` (`0/100/200`) → **`[ROCKER, Jett]`** in `pbs/trainers.txt:29327, 29348, 29369`, `tools/trainer_gen/routes.py:936-937`, `tools/harness/winrates_reboot.rb:325`, and `mapgen/layouts/story_ch16.py:788` (+ rebuild `801`).
   - Also remove `"Vex"` from `:ROCKER` names in **`plugins/Prismfall Core/065_SpirePool.rb:1080`** (replace with `"Jett"` or `"Kip"`) so Concordance Spire never spawns a random `"Rocker Vex"`.
3. **Ch 18 Road Timeline-Safe `LoseText` (`864` / `872` before Glass Dunes):**
   - Currently `[ASHKAAR_EMBER_RIDER,Vharn]` (`v0/100/200`, `L38067..38119`), `[ASHKAAR_EMBER_RIDER,Kessa]` (`v0/100/200`, `L38493..38545`), and `[ASHKAAR_SOLDIER_M,Soldier,2]` (`v2/102/202`, `L36108..36147`) speak of the Glass Dunes clash on `864`/`872` *before* it happens. Proposed timeline-safe replacements (usable both before and after the clash):
     - **`Vharn` (`0/100/200`):** `Heat like that holds a ridge against anything. Pass through.`
     - **`Kessa` (`0/100/200`):** `Good wings, sharper timing. The summit's earned its next challenger.`
     - **`Soldier, 2` (`2/102/202`):** `Ash in my boots and bruised pride. Go on, Marshal's road is ahead.`
     *(Keep `v84` Ch 19 Pilgrim Pass lines as-is — by Ch 19 the Glass Dunes battle HAS happened!)*
4. **Keepers' Cairn Ch 17 Gate on Ch 19 Map (`890`):**
   - In **`mapgen/layouts/story_reboot_trio_keepers.py:10, 24, 69, 75, 81`**: change `CH17 = {'var': ['STORY_CHAPTER', 17]}` → `CH19 = {'var': ['STORY_CHAPTER', 19]}` and rebuild `890`, preventing Ch 18 cap-90 players from stumbling into Lv 95–100 Keepers early.

---

## 4. `PF-14` — Gemini Definitive Canon Ruling: The Octave / Choristers (`REVIEW 55.5`, `55.8`, Map `606` Duplicate Fix)

**Ruling (Option A — Keep the 8 Reboot Stone-Banking Encounters Under "Travelling Choir", Scrub Player-Facing `"Octave"`, Retire Duplicate Legacy `113_Quests_Octave.rb` NPCs on `S195`):**

1. **Keep the 8 Reboot Travelling Chorister encounters (`147, 606, 641, 300, 324, 380, 420, 841`), Festival Web hooks, and Lv 75 5×31 Eevee payoff**, because `pbs/trainer_types.txt:525` already displays `:OCTAVE_SINGER` cleanly as **`Chorister`** and the stone-banking loop is fun across Acts I–IV.
2. **Scrub the banned word `"Octave"` from all player-facing reboot text** in `story_reboot_ch1/5/7/10/11/14/16/17.py` and `084_FestivalWeb_Words.rb`:
   - Rename *"the Travelling Octave"* → ***"the Travelling Choir"***; speaker tags `"Octave Singer (Noon/Sulfur/Tide/Gale/Frost/Moon/Ribbon)"` → **`"Chorister (Noon/Sulfur/Tide/Gale/Frost/Moon/Ribbon)"`**.
   - **Bonus bug fix (`story_reboot_ch14.py:128`):** Change `"six stones paid in full!"` → **`"five banked stones paid in full!"`** (only Leaf, Sun, Fire, Water, Thunder are banked before #6; #7 Moon arrives in Ch 16).
   - Keep internal Ruby method/flag keys (`octave_bank`, `:octave_four`, `:octave_all`) intact so saves/tests never break.
3. **Retire duplicate legacy `113_Quests_Octave.rb` NPCs on `S195` (`057_RebootOldStory.rb` / `story_sidequests_reboot.py`):**
   - **Kills a live Map `606` bug** where legacy `Sona` (`OCTAVE_SONA`, Espeon) and reboot `RB Octave #2 (Noon)` (Espeon) currently stand simultaneously on Map `606`!
   - Retire on `S195`: `Sona` (`606`), `Noct` (`220`), `Forte` (`240`), `Vesper` (`140, 143, 340, 489`), and `Carol` (`489`) — along with `CR_OCTAVE` (whose Lv 70 Eevee duplicates the Reboot Choir's Lv 75 Eevee anyway).
4. **Keep `AN_OCTAVE_STILL_WATER` (`Lento` on Mirror Mere `742`)** as a standalone Mirror Mere Chorister duel — rename event display / talk references from `"Eevee Octave"` to **`"Choir of Glass"`** (no `"Octave"` shown to the player).

---

## 5. `PF-20` — Gemini Definitive Canon Rulings (`REVIEW 55.9(b)` & `56.8`)

### 5.1 Optional-Area `_n` Quantities (`REVIEW 56.8`) — **KEEP 1-PER-BALL (Do NOT Change `rpg.py`/`build.py`)**
- Primary-source audit of `design/content/optional_areas.yaml` (`165` caves, `495` rows) proved that **167/167 `_n > 1` rows are 100% consumables** totaling **256 extra units — 211 of which are extra Exp. Candies** (`EXPCANDYS/M/L/XL`).
- Per Reuben's *"too many freebies"* / *"keep it hard!"* lock, **keep 1 item per ball** (zero changes needed in `mapgen/build.py` or `mapgen/rpg.py`). Optionally normalize `optional_areas.yaml` quantities to `1` whenever `plan_areas.py` next runs so docs match built maps cleanly.

### 5.2 Chapter 13 Empty Roads (`REVIEW 55.9(b)`) — **Keep `772` Eerie, Add 8 Road Trainers Across `760`, `761`, `773`**
- **Ruling:** Keep **`772` Yesterday's Road** deliberately trainer-free (`0` trainers — the eerie time-loop quiet fits Antumbra's toll road!).
- Fill the pacing trough across the other 3 Ch 13 roads (**`2 → 10` trainers**, matching the `13–37` rhythm of every other chapter): **`+3` on `760` Obsidian Barrows**, **`+3` on `761` Spinefall Gorge**, **`+2` on `773` The Vertebrae**.
- Ready-to-stat **Lv 68–71** trainer roster (`8` new `pbs/trainers.txt` blocks; once Claude adds the PBS blocks, Gemini will place them on BFS-verified tiles without touching `PF-76` terrain `.npy` files!):

| Map | Class & Name | Suggested Lv 68–71 Core | Intro (Gemini Voice) | LoseText (PBS) | After |
|---|---|---|---|---|---|
| `760` Obsidian Barrows | `CHANNELER, Marenne` | Chandelure, Cursola, Runerigus | `Marenne: Walk softly between the barrow stones. The embers here answer every footstep.` | `You stepped clean over the ash-line. Even the lamps bowed.` | `Keep to the basalt ridge south if you're bound for Spinefall.` |
| `760` Obsidian Barrows | `HIKER, Torben` | Coalossal, Claydol, Garganacl | `Torben: Barrow slate cuts boots to ribbons! Let's see if your team holds better leather.` | `Solid stance! Better traction than half the survey crews.` | `My pack-donkey won't go past Yesterday's Road. Smart beast.` |
| `760` Obsidian Barrows | `HEXMANIAC, Nessa` | Polteageist, Zoroark-H, Mimikyu | `Nessa: Did you hear the bell ring before you crossed the stile? It wasn't the cathedral.` | `Oh, lovely. You didn't even flinch when the shadow shifted.` | `Antumbra keeps its echoes stacked neat, if you don't kick the cairns.` |
| `761` Spinefall Gorge | `BLACKBELT, Halrik` | Annihilape, Hariyama, Falinks | `Halrik: Wind cuts straight down Spinefall! Spar with me or freeze in your tracks!` | `Hah! Now that's heat worth climbing a gorge for!` | `Careful on the narrow bridge ahead; gusts push sideways.` |
| `761` Spinefall Gorge | `RANGER_F, Kaia` | Flygon, Kilowattrel, Gliscor | `Kaia: Gorge patrol! Every trainer headed for Antumbra's crypts gets a readiness check.` | `Clear pass. Your squad reads the wind faster than mine.` | `Watch the scree slopes; wild packs hunt along the ledges.` |
| `761` Spinefall Gorge | `RUINMANIAC, Oswin` | Golurk, Bronzong, Bastiodon | `Oswin: These gorge pillars predate the Concord by five centuries! Care to test old stone?` | `Cracked right down the seam! What a clean strike.` | `Most folks hurry past without looking up at the relief carvings.` |
| `773` The Vertebrae | `ENGINEER, Varek` | Magnezone, Revavroom, Klingklang | `Varek: Spire Deep-Works maintenance shift! Clear the cable deck or battle for right of way!` | `Cable's clear, line's yours. Don't trip the tension winch.` | `Half these relay struts hum louder every week since the drills started.` |
| `773` The Vertebrae | `COOLTRAINER_M, Ronan` | Tyranitar, Noivern, Excadrill | `Ronan: Every ridge from Cragholm to the Barrows meets right here. Show me your climb.` | `Sharp pace. You'll take Antumbra's crypts in stride.` | `Heal up before Gravenmoor; Ysolde doesn't waste a single turn.` |

---

## 6. Clean Note on `PF-62` & `PF-17`
- **`PF-62` (`v9 Step-3 Scriptbook`):** Archived `done` in REVIEW 96 (`dcfe4a6` wired Pass 1; `PF-63/77/78/79` delivered Altar Floor + Ch 14/18/19 + Campfire Mirror; tiny residual Ch 12 companion beat stays parked under **`PF-52`** per REVIEW 94's Hard Wiring-First Cap).
- **Zero conflict with `PF-76`:** None of the Gemini direct map fixes in REVIEW 96 modify `.npy` ground files or `mapgen/natural/` (`tools/audit/map_shape.py --check` stays 100% green).
