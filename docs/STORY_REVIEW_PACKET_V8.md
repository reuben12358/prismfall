# Pokémon Prismfall — Complete Story & Multi-Ending Architecture (`v8` External Review Packet)

> **Purpose of this document:** A complete, self-contained narrative dossier for **Pokémon Prismfall** (an original 18-Gym Pokémon fangame built in Pokémon Essentials v21.1, designed around the branching-craft ambitions of *Fate/stay night*, *Detroit: Become Human*, *Cyberpunk 2077*, *Pokémon Reborn*, and *Pokémon Rejuvenation*'s Renegade Route).
> **Share this file (or its raw GitHub URL) directly with any external reviewer or AI agent** — it requires zero prior knowledge of the codebase and concludes with an **Adversarial Critique Prompt** built to surface genuine flaws rather than politeness.
>
> **Status: QUOTES `design/V8_SPEC.md` (Synced 2026-12-31 · hard-gated by `check_brain.py` against `tools/audit/v8_spec.py --theirs`).** Reuben ruled that v8 *The Living Jewel* ships (`CANON.md` §3). **Route I & Step-3 Pass 1 are BUILT (`b5455ba`..`dcfe4a6`):** `Beliefs.lead` picks Route I's ending with no menu (`Core 099`), `:ch12_throne` weighs 2 + pre-throne tie-break, covering for Reid asks Frostwick, Ch4/Ch8 drift lines (`story_zzz_drift.py`), active `:land` acts, Ilana's Ch1/4/6/8 scenes & 3 Act I sightings (`story_zzz_sightings.py`), Route I Ch20 acts & distinct piers, `1D`/`1E` variations, *The Altar Floor* (`Field Effects 150`), scrolling credits, and *The Roads Not Taken* (`Core 100`) are all live. **Orin's 40-year evidence (Ch6/12/17/20), Gate-blast order, Zygarde's seam, Route IV Solis/`4B` (Step 4), and Routes II/III (Step 5) are paper (`design/V8_SPEC.md`).** For how real players experience the game, lead with `tools/audit/endings_reach.py --player` (**88–95%** of in-character players land on their own ending); exact percentages over all **51,030** surviving new-save histories (`tools/audit/endings_v7_audit.py`) are combinatorial reachability bounds, NOT player distributions.
> **Which document is which:** `CANON.md` at the repository root and **`design/V8_SPEC.md`** (the single code-verified v8 spec). **Historical changelog of rulings:** `gemini_recommends/REVIEW.md`. **Outside reviews & audits:** `gemini_recommends/2026-12-26_external-feedback/`, `2026-12-28_external-feedback-v2/`, and `2026-12-31_external-feedback-v3/`.

---

## 0. Read This First — What Is Built vs. What This Packet Describes

| | Built in the game today | v8, the story that ships (paper — not built yet) |
|---|---|---|
| **Road** | Route I, Ch 1–20 (`mapgen/layouts/story_reboot_ch1.py` … `ch20.py`), with Ruin branches inline | Routes II (owns Ch 5, 15, 20) and III (owns Ch 9, 14, 20), sharing the main road elsewhere with a handful of changed lines (`design/V8_SPEC.md` §2); Route IV's Step-4 deltas |
| **Choices & tallies** | `085_WhoYouBecome.rb` (11 choices; **throne weight 2 + tie-break**), `052_RebootTallies.rb`, `079_TippingPoint.rb`, 3 Act I sightings (`story_zzz_sightings.py`), Ch4/Ch8 drift (`story_zzz_drift.py`) | Approved Ch 18 Rimed Sands Campfire Mirror (`:ch18_fire` w/ diegetic defiance cost, paper); Step 4 `ch16_hesitated` / `ch20_dropped_plates`; Step 5 Route II/III flags |
| **Festival** | Dynamic 16-entrant single-elimination web (`082`–`084`; 4 player fights with heals between rounds) | Same web on Routes I–III; Ruin's Ch 19 Truce Blockade |
| **Finale** | Tag fight (or `1E` solo choke point) → Orin → *The Eighteen* (`122`) on *The Altar Floor* (`150`) | Route II (`GLASS_DUNES`), III (`MIRROR_ARENA`), and IV (`4B`) Ch 20s before *The Eighteen* |
| **Endings** | **No menu (`Core 099`):** `Beliefs.lead` selects `1A The Open Sky` (`:land`), `1B The Seven Hearths` (`:people`), or `1C The Quiet Vigil` (`:sums`) with Altar acts, piers, `1D`/`1E` inside, credits, and *The Roads Not Taken* (`100`); Ruin `4A The Hollow Jewel` (`:bad`) | **9 total endings (`design/V8_SPEC.md` §1):** adds Route II (`2A/2B`), Route III (`3A/3B`), and Ruin `4B The Unforgiven Dawn` (`:bad`, no post-game) |
| **Characters & truths** | Ilana's Gravenmoor tie is built on screen (Ch 6 & 8; `story_zzz_sightings.py`, `ch8.py`); Ch 1 notes Saltmere's Tide Stone went quiet 40 years ago | Orin's 40-yr secret (escalating Ch 6 anomaly → Ch 12 accusation → Ch 17 proof → Ch 20 ownership), Gate-blast order choice, Zygarde's seam, Ch 7 Ilana+Gardevoir scene, Ch 9 Prism Falls Route III turn, Step 4 Solis Ruin arc |

**Do NOT cite these superseded documents as the game's story.** They are older canons and drafts still in the repo, each now bannered:
- `story/03`–`46` (the story before the December reboot); `story/00`–`02` only for minor place flavor (superseded by `story/00_WORLD_AND_STORY_BIBLE.md`);
- the story section of `design/SPINE.md` (its numbered revisions still bind);
- `design/CHAPTER_BEATS.md`, `design/STORY_WEAK_SPOTS.md`, `design/NARRATIVE_KEYS.md`;
- `design/ROUTES_FOUR.md`, `design/ROUTES.md`, `design/ENDINGS_WRITTEN.md`, `design/ENDINGS_PITCH.md`, `design/RUIN_OUTLINE.md`, `scratch/endings/`.

---

## 1. Non-Negotiable Creative & Mechanical Constraints

Any critique or redesign suggestion must respect these hard locks:
1. **100% Pokémon-Universe Soul:** Everything revolves around trainers, Pokémon, bonds, Gyms, Legendaries, and regions—not cyberpunk tropes or human-politics cosplay with Pokémon tacked on.
2. **Zero Regional-Form Lore:** Velmora's regional forms exist purely as fun gameplay "what-ifs"—they are NEVER cited as plot causes, stakes, or genocide threats.
3. **Zero Pokémon Mind-Control / Bond-Override Gadgets:** No collars, neural clamps, brainwashing chips, or ball-hijackers mounted on Pokémon. Large stationary industrial/conduit infrastructure already built into the region (the Crownhaven Crucible, Strade Works conduits, Orin's battlefield Resonance Dampener that suppresses ambient Mega/Z/Ability energy in the air) is allowed—never devices overriding a Pokémon's will.
4. **"The Story Never Knows Which Pokémon You Use":** Cutscenes and branches read player *choices, deeds, and relationships*, never party species/level/friendship checks.
5. **All 18 Gym Battles (`Cap 25 → 95`) Preserved on Every Route** + **Zero Main-Story Legendary Captures** (Legendaries open for capture in the 9-episode *Glass Horizon* post-game).
6. **Dynamic 16-Entrant Festival Finale (Ch 19):** On Routes I, II, and III, the Festival bracket (4 player fights, R16 → QF → SF → Final, healed between rounds) and Grand Final opponent are computed dynamically from a live relationship/deed web (`082_FestivalWeb.rb`)—**no hardcoded default Champion final boss**.
7. **Signature Final Boss — *The Eighteen* (Ch 20):** Three consecutive 6-Pokémon teams of Arceus Type-Plate forms (`Tide`, `Eclipse`, `Dawn`), each with 1 break bar on **The Altar Floor** (`Field Effects 150`, 3 stages, Multitype exempt, live), closing Chapter 20 on all four routes.
8. **Zero Pre-Warnings Before Game Overs:** Earned Game Overs fire without pop-up warning modals (mitigated cleanly by automatic per-chapter saves).

---

## 2. World, Timeline & Cast Primer

### Velmora's Geography & Seven Kingdoms (Geography v2, `design/GEOGRAPHY_V2_STORY_FIXES.md` §0)
- **Elowen** (the middle, bordering every kingdom: from the south-west coast where the game starts — **Ferrow's Landing**, **Saltmere**, **Briarwick** — through **Verdance** to the Gloamwood and **Gloaming** in the south-east). **Crownhaven**, the capital and Temple-Arena, sits at Elowen's heart inside the Crownwall.
- **Zenith** (the southern plateau, the City Above; borders Elowen only — **Lumen City** on its south brink, **Skyreach** and **Cogsworth** with its **Strade Works** on its east side).
- **Nadir** (beneath Zenith, same footprint — **Mirefen**'s marsh, **Ironreach** under the west rim, **Underveil** under the south cliff).
- **Ossaria** (the north: bone sands along the north coast and the crags — **Duneholt**, the **Ossuary of Dunes**, **Cragholm**; the war is fought in its western dunes, **the Glass Dunes**).
- **Ashkaar** (the east: volcanic ridges and dragon highlands — **Cindervault**, **Wyrmrest Citadel**).
- **Isenmar** (the west and north-west: the frozen sea — **Rimeholt** on Lake Rime, **Ebbmouth** on the west coast, and **Frostwick** on the pass from Elowen).
- **Antumbra** (behind the glass, reached through three Mirror Gates: A at **Mirror Mere** in Elowen, B at the Grave Glass in Ossaria, C at the Slagglass on the Slag Mesa — **Lucent**, **Gravenmoor**). Governed by Archseer Imre Dask and **the Veiled Synod** (Antumbra's regional council).

### The Premise & Two Hidden Truths (Two Live Clocks: 40 Years & 12 Years)
Three centuries ago, human wars weaponizing Legendaries (**Kyogre, Groudon, Zekrom, Reshiram**) scorched Velmora. **Arceus** parted the **Jewel of Life** into **17 Type Plates** scattered across the seven kingdoms (leaving **Saltmere** Gym 1 Normal and the **18th Pilgrim Pass Shrine** blank) so Velmora could rebuild in partnership with Pokémon.

1. **Bombshell #1 — Orin Vey's 40-Year Sin & the 12-Year Bleed *(Ch 1 log built; Ch 6 anomaly → Ch 12 accusation → Ch 17 proof → Ch 20 ownership paper)*:**
   - **40 years ago:** Landlocked Zenith froze dark during a bitter famine while sea-ice choked Elowen's ports. A 20-year-old **Orin Vey** secretly tapped Saltmere's coastal **Tide Stone** to keep winter grain barges moving up the Elowen–Zenith pass. The conduit went dormant on impact, cracking the Jewel's first seal.
   - **12 years ago:** The slow fracture finally surfaced across all seven kingdoms—all **17 Plates began bleeding quieter every winter**. Now 60, Director Orin Vey refuses to gamble millions of human and Pokémon lives on unproven hope (and hides his own guilt), spending 12 years quietly building the **Crownhaven Crucible** to **rebind the Jewel** by force. *Crucial character rule:* **Orin Vey never draws a single Poké Ball before Chapter 20 on any route**—until then he acts solely as a cool, terrifyingly plausible civic administrator.
2. **Bombshell #2 — Harlan's Zygarde & Antumbra's Mirror Seam *(paper — queued for all routes)*:**
   - Three centuries ago, **Giratina** folded **Antumbra** behind Gates A/B/C as a living Distortion shock-absorber.
   - For **12 years** (since the fracture reached the surface), **Champion Harlan's Zygarde** has quietly lent roaming Cells into Antumbra's cracks to keep the mirror seam steady—explaining why Zygarde rests at 10% backstage in Act I while still able to recall Complete Forme for a single decisive crisis in Ch 19/20.

### Core Cast
- **Five Rivals / Companions:**
  - **Reid** (orange jacket; loyal, hot-blooded, protects his little sister **Mina**; falters in Lumen & on Reid's Bridge in Ch 8 if the player covers for him or abandons him).
  - **Tessa** (red scarf; sharp, guarded; her older brother **Ellis** quit battling five years ago after Crownhaven's finals broke his nerve, leaving his 6-Ball case latched shut on Ferrow's porch).
  - **Mila** (Frostwick highland runner; fiercely protective of her grandmother and northern towns; leads the Ch 11 Stormwatch Spire broadcast).
  - **Roman** (methodical Accord/engineering prodigy from Zenith; values evidence, accountability, and structural answers over slogans).
  - **Juno** (compassionate childhood friend & Verdance field naturalist).
- **Directorate & Accord Leadership:**
  - **Director Orin Vey** (60; calm civic architect hiding a 40-year mistake; wants to rebind the Jewel).
  - **Champion Harlan** (12-year reigning Accord Champion; held the fragile balance alongside Orin until Orin crossed the line; partner: Zygarde).
  - **Ilana** (silky Directorate envoy—secretly born in Antumbra's Gravenmoor; knows Crownhaven's standing order to blast the Mirror Gates if cracks reach Elowen *(order currently paper)*).
  - **Dr. Solis** (clinical Directorate ecologist & Crucible architect; obsessed with data over human cost).
  - **Hollis** (unyielding Directorate enforcement marshal).
  - **Vex** (smiling black-market fixer who tempts the player with 5 lucrative, seemingly victimless offers between Ch 5 and Ch 11—every offer secretly ruins someone standing in the next chapter).
- **Key Late-Story Wardens:** **Ilsa** (Lucent Psychic Warden who wears earmuffs to mute others' thoughts), **Ysolde** (Gravenmoor Ghost Warden running Lantern Hospice), **Celestine** (Gloaming Fairy Warden holding Saltmere's 40-year logs), **Magnus** (Cogsworth Steel Warden), **Sigrun** (Wyrmrest Dragon Warden), **Astrid** (Isenmar fleet commander).

---

## 3. Hidden Moral Engine (All 11 Live Choices · In-Character Player Splits & 51,030-History Reachability Bounds)

Across Acts I–III (`Ch 1–12`), the player answers **11 non-obvious story decisions** (3 in Act I + 8 in Ch 6–12; no meter shown!). Each quietly shapes three live systems:
1. **Who You Become (`085_WhoYouBecome.rb`):** Tallies three philosophies—**`:people`** (*"I'll look after them"*), **`:sums`** (*"Somebody has to do the sums"*), and **`:land`** (*"It isn't up to us"*). For **in-character players** (`tools/audit/endings_reach.py --player` — answering one philosophy on purpose half the time and anyhow the rest), **88–95%** land on their own ending, Route III's belief gate admits **91%** of kind/local players vs **18%** of `:sums` players, and dedicated `:sums` runs trigger `1D` Empty Ring in **25%–100%** of Quiet Vigils. With `:ch12_throne` at weight **2** + pre-throne tie-break (live in `085`), combinatorial reachability bounds across all 51,030 uniform histories are **`:people` 38.0% / `:sums` 35.9% / `:land` 26.1%** (throne flips `33.9%`, 3-way flips `5.4%`).
2. **Coalition & Plate Ledger (`052_RebootTallies.rb`):** Tracks how many Plates Orin seizes and which three regional coalitions (`Nadir`, `Verdance`, `Frostwick`) actually **turn out** to hold Orin's Crucible down in Ch 16. If **nobody turns out AND `7+` Plates were lost** (`2.8%` of all `52,488` histories), Orin fires the Crucible early → **Premature Ignition Game Over** (zero kind-player trap: helping towns brings them out in Ch 16!).
3. **The Tipping Point (`079_TippingPoint.rb` — Ruin Gate):** `TIP = 8`. Vex's 5 offers (`Ch 5, 6, 7, 9, 11`) each add `+2`; four cold story choices (`:rush_vault +1`, `:let_cross +2`, `:cover +1`, `:hollis +1`) sum to at most **`4/8`**. Therefore:
   - `0` Vex offers → max `4/8` (**cannot** tip by accident).
   - `1` Vex offer → max `6/8` (**cannot** tip by accident).
   - Reaching `8+` requires **2 to 4 deliberate Vex deals** + choosing `[Claim the Mind Plate for Yourself]` at Ch 12's Veiled Throne.

---

## 4. Act-by-Act, Chapter-by-Chapter Breakdown of All Four Routes

### Shared Act I (`Ch 1–4` · Gyms 1–4 · Identical Across All 4 Routes)
- **Ch 1 (Ferrow's Landing & Saltmere — Gym 1 Dorian, Cap 25):** Discover Saltmere's Tide Stone *"went dormant forty years ago"*. Choice `:ch1_tide_stone` (turn conduit notes in to Directorate vs. strike local harbor deal). **Mirror Anomaly #1** (`149` Sea-Cave): spot **Ilana** silently logging hairline glass-static with her Gardevoir.
- **Ch 2 (Briarwick & Gossamer Wood — Gym 2 Tamsin, Cap 30):** Caught poaching/transport cages at Tessa's shrine. Choice `:ch2_moths` (free the moths `:them`, wait for cart to gather `:proof`, or alert `:tamsin`) & `:tessa_ch2`.
- **Ch 3 (Ebbmouth — Gym 3 Marisol, Cap 35):** Harbour blockade; Tessa's guarded past with **Ellis** surfaces on the coast. **Mirror Anomaly #2** (`160` Ebbmouth): **Ysolde** examining a shadow-cracked lantern on the road to the gym.
- **Ch 4 (Lumen City — Gym 4 Rook, Cap 40):** Directorate exhibition snaps into a riot. Choice `:ch4_lumen_split` (`:hold_square` beside Reid vs. `:rush_vault` for evidence). Backstage glimpse of **Harlan & 10% Zygarde**. **Mirror Anomaly #3** (`180` Lumen Arcade): **Ilsa** clutching her earmuffs against a hairline mirror hum.

---

### Route I — *The Open Road* (Default Spine · Built)
*The core journey across Velmora. Both blind-submission Game Overs (`Ch 12 :GO_RB_ORIN_COMPACT`, `Ch 20 The Gilded Seat`) remain active traps if you surrender to Orin's permanent Crucible.*

- **Ch 5–8 (Act II — Ossaria, Nadir, Ashkaar · Gyms 5–8: Sahar 44, Corvin 48, Brann 52, Kaito 55):** Refuse/miss Route II; navigate Mirefen strike (`:ch6_mirefen_strike`), Vex's early offers (`Ch 5, 6, 7`), and **Reid's Bridge (`:ch8_reids_bridge`)** where Reid's nerve cracks under Directorate pressure (`:turn_in`, `:cover`, or `:let_cross`).
- **Ch 9–11 (Act III — Verdance, Isenmar, Skyreach · Gyms 9–11: Juno/Verdance 59, Anja 63, Odessa 67):** Verdance siege (`:ch9_siege`), border standoff (`:ch10_standoff`), Frostwick vs. Solis (`:ch10_mila_split`), **Kyogre** wakes (`:ch10_kyogre`), and Mila's Stormwatch Spire broadcast (`:ch11_broadcast`: expose Reid's slip `:all`, `:spare` him, or let `:mila` decide).
- **Ch 12 (Lucent — Gym 12 Ilsa, Cap 70 · Veiled Throne):** Orin activates his stationary Resonance Dampener against Harlan and Zygarde. Choose `:ch12_throne` (`:harlan`, `:plate`, or `:zygarde`).
- **Ch 13–18 (Act IV — Antumbra, Ossaria, Zenith, Nadir, Gloaming, Wyrmrest · Gyms 13–18: Bastian 74, Ysolde 78, Magnus 82, Nyx 85, Celestine 88, Sigrun 90):**
  - Ch 14: **Giratina** tears Gravenmoor's floor (`806`).
  - Ch 15: **Zekrom** breaks loose in Cogsworth's Strade Works (`403`).
  - Ch 16: Orin attempts **Premature Crucible Ignition** in Underveil — the coalitions you stood with (`turned_out`) physically hold it down (or `Premature Ignition Game Over` if nobody comes and `7+` Plates were lost!).
  - Ch 17: **Celestine** breaks **Bombshell #1** with Saltmere's 40-year fracture logs *(paper — queued to wire)*.
  - Ch 18: **Reshiram** & the Isenmar–Ashkaar truce on the Glass Dunes, followed by the Rimed Sands camp breather.
- **Ch 19 (Crownhaven — Dynamic 16-Entrant Festival, Cap 95):** Driven live by **`082_FestivalWeb.rb`** (4 player fights, R16 → QF → SF → Final, healed between rounds; no hardcoded Harlan final!). *(Optional **Off-Ramp I — The Unopened Case**: talk to Ellis in Pilgrims' Quarter `497` and walk away from Crownhaven's crown altogether.)*
- **Ch 20 (Altar Stage `491` — Diverging Assault → Orin Vey → *The Eighteen*):**
  - Your assault team & route into the Altar Stage diverge by your accumulated philosophy (`:people` *Hearth March*, `:land` *Wild Stampede*, `:sums` *Inside Coup*, `turned_out.empty?` *Empty Ring*, or `1E` *The Eighteenth Door*).
  - **Orin Vey (`Lv 100`)** confesses his 40-year Saltmere sin *(confession lines paper — queued to wire)*, offers `:ch20_seat` (accepting = *The Gilded Seat* Game Over), and draws his **very first Poké Ball** when refused.
  - ***The Eighteen* (`122`, `field = :ALTAR_FLOOR`, 3×6 Arceus)** descends on *The Altar Floor* (`Field Effects 150`).
- **3 Route I Endings + 2 Inside Variations + Playable Early-Spring Epilogue on `Ferrow's Landing (100)` Pier:**
  1. **`1A — The Open Sky` (`:land`, 26.1% combinatorial):** Arceus unbinds the 17 Plates into living regional circulation across Velmora's wild ecosystems & outer islands.
  2. **`1B — The Seven Hearths` (`:people`, 38.0% combinatorial):** Place an empty Poké Ball on the Blank 18th Stone; Crucible heat shuts off, dormant Plates return to the wilds, and the towns that turned out survive winter shoulder-to-shoulder.
  3. **`1C — The Quiet Vigil` (`:sums`, 35.9% combinatorial):** Having defeated Orin's permanent cage and passed *The Eighteen*, you accept a temporary one-generation **Accord Stewardship** with Harlan's Zygarde while your friends sail out on the *Dovetail*.
  4. **`1D` Inside Variation — *The Empty Ring* (`turned_out.empty?`, 2.9% combinatorial; 25%–100% of dedicated `:sums` players' Quiet Vigils — alters witness & pier inside `1A/1B/1C`, replaces nothing):** Cold, skill-only victory alone; Ellis leaves his 6-Ball case latched shut on Ferrow's porch.
  5. **`1E` Inside Variation — *The Eighteenth Door* (`turned_out == 3 && roman_clean? && astrid_respect?` = `5.1%` upper bound + optional choice to send your friend to clear the stands while you hold the choke point vs. 4-mon Solis → 4-mon Ilana):** Zero casualties across the breach; inside variation atop `1A/1B/1C`, replaces nothing.

---

### Route II — *Accord Oversight* (Splits Ch 5 · Paper — Step 5)
- **Earned Multi-Choice Entry (`24.9%` combinatorial; `62%–78%` of intentional `:sums` players):** Act I **`Beliefs.score[:sums] >= 3`** (**`:proof`** in Ch 2 **AND** at least one of the survey `:turned_in` in Ch 1 and the vault `:rush_vault` in Ch 4; survey + vault alone come to 2) **AND** saying yes to Orin with Roman in `Ossuary of Dunes (624/625)`. Orin opens his real seismic ledger, confesses his 40-year Saltmere sin early, and you & Roman enter a provisional **Accord Oversight Compact** to audit containment from inside (NOT blind surrender!).
- **Owns 3 Chapters (Ch 5, Ch 15, Ch 20) — Shared Road Elsewhere:** Does NOT re-stage Acts II–IV; non-owned chapters play on the shared road with only a handful of changed reaction lines where company differs (`design/V8_SPEC.md` §2; all 18 Gyms and Vex's 5 offers remain live).
- **Ch 15 (`403` Strade Works) & Ch 19:** Your own friends (**Juno, Mila, Tessa, Reid**) oppose your containment cordons. In Ch 15, Solis secretly wires the rail to drain **Zekrom** dry with Orin's sign-off *(Optional **Off-Ramp II — The Siphoned Rail**: pull the emergency breaker early)*. Ch 19 runs the dynamic `082` Festival under cold Marshal Accord stares before Orin breaks quarantine onto the Glass Dunes.
- **Ch 20 (`The Glass Dunes 926`, `:GLASS_DUNES` → *The Eighteen*) — Earned Multi-Choice Culmination:**
  - **`2A — The Unchained Sky` (`72.8%` of Route II histories: whenever it isn't `2B`):** Orin realizes you sabotaged his monopoly from within to protect the towns; beat **Orin Vey (`Lv 100`)** + **`1v1` Mirror Duel vs. Roman (`Lv 100`)** → ***The Eighteen*** (Roman / Mila / Orin voice waves `0 / 1 / 2`).
  - **`2B — The Cold Balance` (`27.2%` of Route II histories: `lead == :sums && turned_out.length <= 1`):** You and Roman depose Orin's unilateral Crucible monopoly yourselves to lock the Plates under a strict **Marshal Accord Seal**; **Mila (`Lv 100`)** and **Tessa** bar the crates on the glass → beat Mila → ***The Eighteen***; Tessa leaves her Trainer Card on the emerald glass forever.

---

### Route III — *Behind the Glass* (Splits Ch 9 · Paper — Step 5)
- **Earned Multi-Choice Entry:** `>= 2` Act I Mirror Anomalies (**Ilana `149`**, **Ysolde `160` Ebbmouth Ch 3**, **Ilsa `180` Lumen Ch 4** — Lumen getting 12 fountain trigger tiles with Route III so walking the road hits 2/3 cleanly) **AND** accumulated Ch 1–8 **`Beliefs.score[:land] + Beliefs.score[:people] >= 5`** (`69.4%` combinatorial upper bound; **91%** of kind/local players vs **18%** of `:sums` players!) **AND** not on Route II **AND** following **Ilana** from `Prism Falls (681)` into `Lucent (340)`.
- **Owns 3 Chapters (Ch 9, Ch 14, Ch 20) — Shared Road Elsewhere:** Non-owned chapters play on the shared road with a handful of changed lines (`design/V8_SPEC.md` §2; all 18 Gyms and Vex's 5 offers remain live).
  - **Ilana** drops her Directorate mask: she was born in Gravenmoor, and Crownhaven's 300-year standing order is to **blast Gates A/B/C shut** if cracks reach Elowen—burying Antumbra's towns and Ysolde's Lantern Hospice (home to a wounded, mirror-scarred wild **Shuppet** that never joins your party).
  - Ch 12 (`349`): Saving `:ch12_throne == :zygarde` directly preserves Zygarde's Core and keeps Antumbra's seam frayed instead of torn wide open.
  - Ch 14 (`806`): **Giratina** strikes at the mid-route turning point, revealing the seam's true depth. *(Optional **Off-Ramp III — The Still Mirror**: seal the inner Barrow Sanctum `805` early to buy a fragile truce.)*
- **Ch 19 (Dynamic `082` Festival):** Full mainland dynamic Festival runs cleanly—then right as the Grand Final concludes, hairline purple cracks burst into `Looking-Glass Wood (752)`.
- **Ch 20 (`Mirror Mere 742`, `:MIRROR_ARENA` → *The Eighteen*) — Earned Multi-Choice Culmination:**
  - Defeat **Dr. Solis (`1v1`)** on the bank → team up with **Ilana (`2v2`) against Orin + Hollis** (Harlan has no fixed fight on Route III; `design/V8_SPEC.md` §2) → clear ***The Eighteen*** (Ilsa / Ysolde / Ilana voice waves `0 / 1 / 2`) to prove the mended glass can hold all 17 Plates!
  - **`3A — Spring Behind the Glass` (`65.9%` of Route III histories: `:ch12_throne == :zygarde || (turned_out.length >= 2 && astrid_respect?)`):** Either Zygarde's saved Core OR the rallied mainland coalitions brace Gates A/B/C from outside so Ilana survives and all three Gates open into sunlit sky-bridges.
  - **`3B — The Candle That Remembers` (`34.1%` of Route III histories: whenever it isn't `3A`):** With nobody outside strong enough to hold the Gates, you evacuate Ilsa, Ysolde's hospice Pokémon, and the Shuppet while **Ilana locks herself inside the Antumbra Conduit Anchor (`806`)** so Elowen suffers no storm.

---

### Route IV — *Ruin* (Splits Ch 12 · `4A` Built; Solis Ch 15–20 & `4B` Paper — Step 4)
- **Entry (Zero Pokémon-Control Gadgets · Zero Accidents):** Live `079` `Tipping.weight >= 8` (requires `2–4` Vex offers; Vex offers remain live on Routes I, II, AND III!) **AND** explicitly choosing **`[Claim the Mind Plate for Yourself]`** at Ch 12 `Veiled Throne (349)` (universal override from Routes I, II, or III!).
- **Ch 12–14 (Covert Dread — Nobody Knows Yet):**
  - Ch 12 (`Lucent 340` hallway): **Ilsa** pulls off her earmuffs and freezes reading *your* mind (*"Why is yours completely still—like someone counting pieces on a board?"*).
  - Ch 14 (`Lantern Hospice 384`): With zero sci-fi collars—only stolen Plates cold in your bag—every resting Ghost-type shrinks quietly behind the cots from YOU as Ysolde shields a shivering Litwick.
- **Ch 15 (`Strade Works 403` — Playable Roman POV Unmasking → World Recoils!):**
  - You briefly play as **Roman** auditing Magnus's missing relays—and catch **your own silent protagonist** tearing Cogsworth's Iron Plate bare-handed out of the Crucible! **Dr. Solis** walks beside you from Ch 15 *(paper — Step 4)*.
  - The mask drops completely: Pokémon Centers go eerily silent, town music turns hollow, wild encounter grass stops rustling (**`"The tall grass won't stir."`**), and you fight full **Gym 15 Magnus (`413`)** as a hated thief.
- **Ch 16 (`Underveil 420` & `Drowned Cathedral 429`):**
  - **Reid's High-Bond Breakdown (`420`):** Cites *only* choices you actually made (`:cover`, `:spare`, or your Acts I–III acts of care).
  - Minutes later inside `429`, live **`:ZOROARK_CATHEDRAL`** rises wearing the faces of your four beaten friends—shattering **Vex's** nerve so badly he flees Velmora for good (`Sump Docks 424`).
- **Ch 17–19 (Gyms 17–18 + Ch 19 Truce Blockade):** Celestine & Sigrun defend their shrines at full lethality (`134_Boss_RuinRoute.rb` rules); instead of a Festival in Ch 19, **Dominar Hrothgar, Astrid, Hollis, Juno, and Sigrun** form a desperate five-way blockade.
- **Ch 20 (`495` Processional Plaza & `491` Altar Stage):**
  - **`4A — The Hollow Jewel` (`kind: :bad` — NO POST-GAME · Built):** Locked automatically for cold pre-Ruin histories (`44.5%` where `people < 7` and not `cover && spare`), OR answering `"You were useful, Reid."` in Ch 16, OR refusing to drop the Plates on `495`. Fight **Harlan (`495`) → Orin + All Four Rivals (`491`) → *The Eighteen* descending to REVOKE VELMORA**. You win—and inherit a gray, windless noon on `Ferrow's Landing (100)` pier where Wingull bolt, grass won't stir, Growlithe pulls Mina back inside, and **Dr. Solis** leaves on the last boat *(Solis pier exit paper — Step 4)*.
  - **`4B — The Unforgiven Dawn` (`kind: :bad` — NO POST-GAME · Paper — Step 4):** Available ONLY if you built genuine pre-Ruin bond (`people >= 7 || (cover && spare)` — `55.5%` overall, stricter among ruthless tippers) **AND** hesitated in Ch 16 (`"Stay out of my way, Reid."`) **AND** threw your stolen Plates down onto the wet stone of `495` → **Dr. Solis (`Lv 98`, snapping in fury) → Orin (`Lv 100`) → *The Eighteen* Trial of Atonement** → cold gray rain outdoors on `Coronation Road (893)`. Mila walks past silently; Reid can't meet your eyes; Tessa refuses to forgive you (*"Just... stay in the daylight where I can see you."*).

---

## 5. Exact Route Precedence & Post-Game (`Glass Horizon`) Matrices

### Pairwise Route Precedence (`design/V8_SPEC.md`)
| Pair | Interaction |
|---|---|
| **I vs. II** | Ch 5 `Ossuary`: accept Oversight Compact (`sums >= 3`: `:proof` + survey or vault) → **Route II**; decline → **Route I**. |
| **I vs. III** | Ch 9 `Prism Falls`: follow Ilana (`anomalies >= 2` + `land+people >= 5`, not on II) → **Route III**; stay → **Route I**. |
| **II vs. III** | **Mutually exclusive:** entering **Route II** in Ch 5 disables Ilana's Ch 9 Route III invite. |
| **I / II / III vs. IV (Ruin)** | **Universal Override:** Vex's 5 offers (`079`) remain live across Routes I, II, AND III; at Ch 12 `Veiled Throne`, if `Tipping.weight >= 8` and you choose `[Claim the Mind Plate]`, **Route IV (Ruin)** overrides whichever route you were on. |
| **Route I Variations (`1D` / `1E`)** | `Beliefs.lead` picks `1A / 1B / 1C` directly (no menu). **`1D` (`empty_ring?`) and `1E` (`door_open?`) change what you see *inside* your earned ending — they replace nothing and have no precedence over `1A/1B/1C`** (`design/V8_SPEC.md` §1). |

### Ending → *Glass Horizon* Post-Game (`S160`: 9 Episodes, 69 Legends, `977` Sole Catchable Arceus)
| Ending | Plates Present? | `977` Arceus Present? | Player Free? | Who Is Missing? | Opens Post-Game? |
|---|---|---|---|---|---|
| **`1A` The Open Sky** | Yes (unbound into living circulation) | Yes | Yes | None | **YES** |
| **`1B` The Seven Hearths** | Yes (dormant in wilds; tap shut off) | Yes | Yes | None | **YES** |
| **`1C` The Quiet Vigil** | Yes (Accord wind-down stewardship) | Yes (field steward) | Yes | None | **YES** |
| **`1D` Variation** (*Empty Ring*) | Inside `1A/1B/1C` | Yes | Yes | Reid/Mila/Juno absent at pier | **YES** (same as `1A–1C`) |
| **`1E` Variation** (*Eighteenth Door*) | Inside `1A/1B/1C` | Yes | Yes | None | **YES** (same as `1A–1C`) |
| **`2A` The Unchained Sky** | Yes (Crucible dismantled on Dunes) | Yes | Yes | None | **YES** |
| **`2B` The Cold Balance** | Yes (mainland seal; Quorum on islands) | Yes | Yes | None (Tessa estranged) | **YES** |
| **`3A` Spring Behind the Glass** | Yes (Gates open as sky-bridges) | Yes | Yes | None (Ilana survives) | **YES** |
| **`3B` The Candle That Remembers** | Yes (seam held from inside) | Yes | Yes | **Ilana** (0 post-game scenes) | **YES** |
| **`4A` The Hollow Jewel** | No (hoarded in silence) | No | No | Region recoils; Solis leaves | **NO** (`kind: :bad`, settled) |
| **`4B` The Unforgiven Dawn** | Yes (dropped on `495`) | No post-game | Unpardoned | Cold rain on `893`; friends distant | **NO** (`kind: :bad`, settled) |

---

## 6. Sample Playable Dialogue Scenes (RPG Maker XP Face-Window Safe: `<= 2` Lines, `<= 95` Chars)

**Route I Ch 20 — Orin's Confession (`491`):**
> **ORIN VEY:** *"Forty winters ago, Zenith froze and ice choked Elowen's ports. I tapped Saltmere's Tide Stone."*
> **ORIN VEY:** *"It cracked the Jewel. Twelve years it's bled because of me—I'll bind it before we starve!"*

**Route II Ch 12 — Harlan Confronting You Beside Orin (`349`):**
> **HARLAN:** *"Twelve years ago he stood right where you stand, swearing one temporary ledger saved everyone."*

**Route IV Ch 12 — Ilsa Freezing in Lucent Hallway (`340`):**
> **ILSA:** *"Wait... don't step closer. Your friends' minds are loud with worry for this whole region..."*
> **ILSA:** *"Why is yours completely still—like someone counting pieces on a board?"*

**Route IV Ch 16 — Reid's High-Bond Breakdown (`420`):**
> **REID:** *"On that bridge, you lied to Tessa for me. On the air, you kept my name clean for Mina's sake!"*
> **REID:** *"Was ANY of that real—or were we just the easiest friends on the road to keep quiet?!"*

**Route IV Ending `4A` — Dr. Solis Leaving Ferrow's Pier (`100`):**
> **DR. SOLIS:** *"You out-muscled every Warden, every friend, and Arceus itself. Not a wild cry left in Velmora."*
> **DR. SOLIS:** *"Funny... even the Wingull avoid my ledger now. Keep your quiet kingdom. My work here is done."*

**Route IV Ending `4B` — Tessa in the Rain (`893`):**
> **TESSA:** *"I don't forgive you. Dropping those Plates won't erase what you did to Reid—or what we trusted."*
> **TESSA:** *"Just... stay in the daylight where I can see you. Don't you dare walk back into the dark."*

---

## 7. Copy-Paste Adversarial Critique Prompt (For External Agents)

Paste this prompt along with this document into any external AI agent or narrative review thread:

```text
Act as a ruthless, senior narrative director who has shipped branching RPGs (Fate/stay night,
Detroit: Become Human, Cyberpunk 2077, Baldur's Gate 3, Pokémon Reborn/Rejuvenation).
Do NOT flatter or summarize. Tear into this Pokémon Prismfall v8 story architecture honestly:

1. Pokémon-Universe Authenticity: Where does the story still feel like generic sci-fi/anime/politics
   with Pokémon bolted on, and where does it genuinely earn being a Pokémon story?
2. Character Agency & Motivation: Do Orin Vey, Harlan, Ilana, Roman, Mila, Tessa, and Reid make
   believable, emotionally coherent decisions on ALL 4 routes? Flag any character who bends out of
   character just to serve plot math.
3. Branching & Culmination Craft: Do Routes II, III, and IV feel genuinely earned by cumulative
   choices rather than gimmick switches? Is Route II (owning Ch 5, 15, and 20, with shared road
   elsewhere) distinct enough from Route I (:sums), or should its best beats fold into Route I?
4. Emotional Payoff & Pacing: Which beats hit hardest, which feel melodramatic or under-earned, and
   does 4B ("The Unforgiven Dawn") strengthen or undercut 4A ("The Hollow Jewel")?
5. Top 5 Surgical Improvements: Give me the 5 highest-leverage concrete fixes you would make before
   the remaining v8 routes and late chapters get wired.
```
