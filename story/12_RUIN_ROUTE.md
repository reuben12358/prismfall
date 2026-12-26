# Story Bible 12: The Ruin Route — "Seven Crowns, Zero Light" *(P3 ACTIVE PRODUCTION SPEC)*

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> [!IMPORTANT]
> **UN-PARKED & LOCKED FOR P3 PRODUCTION (2026-12-07).**
> Replaces the parked placeholder with the complete two-phase **Altered Act IV ("The Hollow Mask") → Full Act V Ruin Route ("Seven Crowns, Zero Light")** architecture:
> - **Game-Over Ledger Gated:** Triggering canonical Story Game Overs (`Prismfall_Ledger.txt`) is required to unlock both tiers — because the protagonist *remembers* Velmora's dead timelines through their colorless Glassfall scar.
> - **Gauntlet-Driven:** Seven signature multi-battle, no-mercy **Ruin Gauntlets** (3 in Altered Act IV, 4 in Act V Ruin Route) replace polite League duels as the seven kingdoms fight back together.
> - **100% Pokémon-Native:** Strictly Pokémon, Plates, Imprints, Synchro-Collars, Plate Splitters, and Legendary awakenings — zero Earth firearms.

---

## 1. Core Premise & Ulterior Motive

Across Acts I–III, the Unimprinted protagonist witnesses the rot beneath every banner in Velmora — Elowen's royal privilege, Meridian's Lattice debt traps, Nadir's flooded sump, Ashkaar's war pride, Isenmar's failing heat-debt, Ossaria's sold bedrock, and Crownhaven's caged god — **and** through the cross-save **Game Over Ledger**, experiences firsthand how every road Velmora offers ends in a grave (`GO_HOMEWARD`, `GO_ORCHARD`, `GO_CURTAIN_CALL`, `GO_LOYAL`, `GO_LOOKING_BACK`, `GO_WILLING`, `GO_THE_THRONE`).

- **Main Route PC:** *"The Plates are cracked because people are afraid. I'll earn all 18 Seals, bridge the kingdoms, and free Arceus so Velmora can heal."*
- **Ruin Route PC:** *"Every path Velmora permits ends in a cage or a grave. Patch one kingdom and two others bleed to pay for it. All seven crowns have to fall simultaneously so nobody can ever rebuild the Chain."*
- **Tone:** Cold, strategic, psychologically devastating — *never* cartoonish cruelty. Your Pokémon are fiercely loyal, and until the end of Act IV you stay polite and hyper-competent while quietly nudging every kingdom's existing fault line two degrees past collapse.

---

## 2. Two-Tier Unlock Rules (Game Over Ledger + Silent Seeds)

### The 8 Silent Act I–III Ruin Seeds (`012_Narrative_Data.rb`)
Tracked silently from existing Acts I–III choices (`Prismfall.ruin_seed_count`, 0–8):

| # | Derived Flag | Ch | Condition (Existing Core Choices) | Early / Midpoint Tell |
| :-: | :--- | :-: | :--- | :--- |
| 1 | `:RUIN_SEED_BRIARWICK` | Ch3 | `choice(:ch2_matriarch) == :silence && choice(:ch2_tamsin) == :keep_secret` | Tamsin's banners stop fluttering; Juno asks why camp feels colder. |
| 2 | `:RUIN_SEED_EBBMOUTH` | Ch4 | `!flag(:TEO_SAVED)` | Ebbmouth strike cripples Isenmar salt; Kestrel watches you silently. |
| 3 | `:RUIN_SEED_LUMEN` | Ch5 | `choice(:ch5_lowlight_testimony) == :mourner` | Valen's Mandate passes early; Wenlow stops pouring tea for you. |
| 4 | `:RUIN_SEED_MIREFEN` | Ch8 | `choice(:ch7_ledger) == :name_him \|\| !flag(:CORVIN_FREED)` | Mirefen infirmary empties underground; UI gold dims toward slate. |
| 5 | `:RUIN_SEED_CALDERA` | Ch9A | `choice(:ch8_caldera) == :dampers && choice(:ch8_lightstone) == :dominar` | Cindervault sky turns ash-amber; Kaito warns about unrestrained blows. |
| 6 | `:RUIN_SEED_THAW` | Ch11 | `flag(:ANJA_EXPOSED)` | Rimeholt ice never stabilizes; Marisol goes cold on the Circular. |
| 7 | `:RUIN_SEED_WAR_SPARK` | Ch11 | `choice(:war_warning) == :silent` | Larch pulls you aside in Skyreach: *"Both sides hate each other twice as much the morning after."* |
| 8 | `:RUIN_SEED_TRIBUNAL` | Ch13 | `choice(:ch13_rowan_testimony) == :condemn && !flag(:KAITO_TESTIFIED)` | Mirror Mere puddles show your reflection smiling half a beat early. |

### Tier 1 — Altered Act IV Unlock (`S194 RUIN_ACT4_ACTIVE`, End of Ch13 Lucent Fault)
- **Game Over Ledger Gate (`Ledger.act4_ruin_unlocked?`):**
  - **`>= 8` canonical Game Overs** recorded in `Prismfall_Ledger.txt` **including `:GO_LOOKING_BACK`** (Ch13 Mirror Mere — you literally met the Glass), **OR** full `Ledger.ruin_unlocked?` (`23/23` across saves).
- **Seed Gate:** `ruin_seed_count >= 5` (or full `Ledger.ruin_unlocked?` on NG+ replay).
- **Trigger Choice (`Map 743` / Lucent Fault, Ch13):** Choose **"Keep the Fault's Splinter (Walk Behind the Mask)"** → sets `ruin_act4_active = true` (`S194`). You keep your polite traveler cover in public while Act IV transforms behind closed doors.

### Tier 2 — Full Act V Ruin Route Hard Point of No Return (`S193 RUIN_ROUTE_ACTIVE`, End of Ch17 Drowned Aurelia)
- **Game Over Ledger Gate (`Ledger.act5_ruin_unlocked?`):**
  - **`>= 13` canonical Game Overs** in `Prismfall_Ledger.txt` **including at least 2 Act IV Game Overs** (`GO_WILLING`, `GO_ECHO`, `GO_OVERTIME`, `GO_INTO_THE_LINE`, `GO_THE_THRONE`), **OR** full `Ledger.ruin_unlocked?`.
- **Act IV Prerequisite:** `ruin_act4_active == true` AND all 3 Altered Act IV Gauntlets cleared (`:RG1_CRAGHOLM`, `:RG2_GRAVENMOOR`, `:RG3_CROSSFIRE`).
- **Hard Point of No Return (`Map 826` — Drowned Aurelia Sun Court):**
  - Voss realizes too late you leaked both Zenith and Nadir codes; **Gilded King Aurelius** speaks through the AF 0 mirror, mocking Voss and naming your dead timelines; **Juno & Kestrel** catch you red-handed at the airlock.
  - Choose **"Drop the Mask — Break All Seven Crowns"** → `Prismfall.start_ruin_route` (`S193 = true`, `title_ruin.png`, Quest Log rewrites to *"Seven Crowns, Zero Light"*). **All of Act V (Ch 18–21) becomes the Full Ruin Route.**

---

## 3. Altered Act IV — "The Hollow Mask" (Chapters 14–17, `S194`)

You still wear the rising-contender mask in public, while systematically detonating Ossaria, Antumbra, Zenith, and Nadir behind the scenes — surviving **3 multi-bout gauntlets**:

| Chapter | Kingdom | Altered Act IV Plot Shift | Ruin Gauntlet |
| :--- | :--- | :--- | :--- |
| **Ch14** | **Ossaria** (Maps `360, 783`) | Cut a shadow pact with Kassan & Marchetti; collapse Cragholm's seams and wake **Primordial Groudon unchecked** (`:DESERT → :VOLCANIC`), scorching Duneholt's caravan roads. | **Gauntlet 1 — Cragholm Collapse (`:RG1_CRAGHOLM`, 4 bouts, no heal):** Miners' Vanguard → Foreman Squad → **Ruin Bastian (`v96`, `:DARK_CRYSTAL`, Lv 78–80)** → **Unleashed Groudon (`:GROUDON_UNDERSANDS`, 3 bars)**. |
| **Ch15** | **Antumbra** (Map `380`) | Shatter Gravenmoor's Requiem Bells to rip the Dead Phase open, spilling **Giratina's Distortion** into Antumbra; Aurelius first notices you through the thinning Veil. | **Gauntlet 2 — Gravenmoor Requiem (`:RG2_GRAVENMOOR`, 3 bouts, no heal):** Synod Bell-Ringers → Mourner's Choir → **Ruin Ysolde (`v96`, `:HOLLOW_CATHEDRAL → :INVERSE`, Lv 82–84)**. |
| **Ch16–17** | **Zenith & Nadir** (Maps `400, 432, 826`) | Feed Meridian telemetry to the Sump Barons *and* Hollow safe-houses to Voss, igniting open Pokémon war between Cogsworth and Underveil — culminating at Drowned Aurelia (`Map 826`). | **Gauntlet 3 — Zenith–Nadir Crossfire (`:RG3_CROSSFIRE`, 4 bouts, partial heal after Bout 2):** Directorate Strike Squad → Sump Baron Double → **Ruin Magnus (`v1`, `:FACTORY`, Lv 83–86)** → **Ruin Nyx (`v1`, `:NEW_MOON + INVERSE`, Lv 85–88)**. |

---

## 4. Full Act V Ruin Route — "Seven Crowns, Zero Light" (Chapters 18–21, `S193`)

**The Festival of Champions is CANCELLED.** Martial law locks Crownhaven. All seven kingdoms know what you are and throw **4 desperate, multi-stage gauntlets** to stop you:

| Chapter | Kingdom | Act V Ruin Route Plot | Ruin Gauntlet |
| :--- | :--- | :--- | :--- |
| **Ch18** | **Elowen** (Maps `443, 454`) | With the Lattice dead and Bleed flooding out of Lucent's Fault, Gloamwood fractures. **Juno** ambushes you in heartbreak at the Bride Grove; **Celestine** — unable to lie — fights a losing war in truth. | **Gauntlet 4 — The Dying Fairy Tale (`:RG4_GLOAMWOOD`, 4 bouts, no full heal):** Thornguard Phalanx (Double) → Tamsin & Elowen Remnant → **Ruin Juno (`v96`, w/ Ogerpon, `:FLOWER_GARDEN → :WASTELAND`, Lv 87–90)** → **Ruin Celestine (`v1`, `:FAIRY_TALE → :INVERSE`, Lv 88–92)**. |
| **Ch19** | **Ashkaar & Isenmar** (Map `926`) | No armistice. You leak stolen hydro-charts to Hrothgar and fire-seals to Eirik so **Reshiram & Primal Kyogre** collide head-on, shattering the Dunes into `:BLEED`. **Sigrun & Marisol** ally against *you*. | **Gauntlet 5 — Dry Tide Collision (`:RG5_GLASS_DUNES`, 4 bouts, partial heal after Bout 2):** Ashkaar Pyre Vanguard (`:VOLCANIC`) → Isenmar Frost Wall (`:FROZEN_LAKE`) → **Sigrun (`v1`) & Marisol (`v96`) Emergency Alliance (Double Warden Boss on `:GLASS_DUNES`, Lv 90–94)** → **Dual-Legend Bleed Clash (`:KYOGRE_GLASS_DUNES`, 3 bars, `:BLEED`)**. |
| **Ch20** | **Crownhaven** (Maps `482, 483, 490`) | **Siege of the Eighteen Gates.** Refugees choke the Pilgrim Road. Dorian stages one defiant Night of Masques before Aurelius cracks the mirror. At the Hall of Eighteen Doors, **Kestrel** leads the surviving heroes' last stand. | **Gauntlet 6 — The Gate of Heroes (`:RG6_EIGHTEEN_GATES`, 4 bouts, partial heal after Bout 2):** Wardguard Line (Double) → **Ruin Dorian Encore (`v96`, `:GRAND_STAGE`, Lv 92–95)** → **Ruin Kaito (`v96`, Mega Lucario, `:COLOSSEUM`, Lv 93–96)** → **Kestrel Vane — Hero's Last Stand (`v96`, Full 6-Mon Mega+Z, `:PRISM_ARENA`, Lv 94–97; upgrades into the ALL Lv 100 Secret Act 5 Dual-Timeline Memory Gauntlet `route: :ruin` — 9-beat Stage 1A battle start w/ Resonance Guard buff, 5 split Present/**Past Kestrel** cuts, tragic full-screen Gauntlet Shatter CG + 6-orb surge, and Phase 2 `6v6 SINGLES` All-Mega+Boost+6-Z Overdrive — when undefeated K1–K7 + K1 6v6 win, awarding `:LIFEORB` before `RG7_FINAL_CROWN`!)**. |
| **Ch21** | **Temple-Arena** (Map `491`) | **Throne of Zero Light.** Broken Sovereign Valen defends the last Plate alone. When the Crown hits the floor, **Gilded King Aurelius** steps out of the mirror — and you decide whether to take his pact or shatter *even him*. | **Gauntlet 7 — The Final Crown (`:RG7_FINAL_CROWN`, 3-Stage Boss Gauntlet, heal before Aurelius):** **Broken Sovereign Valen (`v1`, Lv 96–100, `:PRISM_ARENA`)** → **Gilded King Aurelius (`v0`, Lv 96–100, `:PRISM_ARENA + INVERSE`)** → **Judgment Arceus (`:ARCEUS_JUDGMENT`, 7-bar Boss with Giratina Origin partner)**. |

---

## 5. The Two Ruin Endings & Post-Game Consequence

1. **`END_REFLECTION` — *"The Gilded Throne"* (`choice(:ruin_walk) == :reflection`):**
   - Accept the Mirror Pact with Gilded King Aurelius (or step aside as your Reflection claims the seat), break Judgment Arceus alongside Giratina (Origin), and lock Velmora in eternal glass peace — no more wars because no kingdom can ever move again.
2. **`END_UNMAKING` — *"Zero Light / The Unimprinted World"* (Default Ruin Mastermind Ending — Refuse Even Aurelius):**
   - Defeat Valen, Gilded King Aurelius, **and** Judgment Arceus. Shatter all 18 Plates simultaneously into colorless dust, **erasing Imprints from Velmora forever**. The seven crowns fall; Kestrel and Juno stand across the ruined Ring in a silent, terrifyingly *equal* world — free of gods, unable to forgive what you burned to give them that freedom.
3. **Post-Game Fallout (`S265 RUIN_WORLD`, `R.scope == :ruin`):**
   - `PG_ARCEUS` (The Convergence) is permanently sealed on Ruin saves — you broke the Ring, so you live in the world you built.
   - `title_ruin.png` remains permanently active on the title screen.
