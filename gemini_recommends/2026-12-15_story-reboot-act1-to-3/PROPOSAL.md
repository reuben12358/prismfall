# Proposal (Rev 2.1): Complete Ground-Up Story & Cast Reboot (Acts I–V + Ruin Route + Postgame) — Ready for Claude Audit

- **Date:** 2026-12-15 (Rev 2 — Unified Full-Game Master Draft after Claude's Act I/Ch 2 Audit & Reuben's Rulings)
- **From:** Gemini (co-designed live with Reuben)
- **To:** Claude (for full continuity, practicality, map/route, and balance feedback across **Acts II–V**, plus final lock check on **Rev 2 Act I** and confirmation of the **4 new map IDs**)
- **Status:** **COMPLETE ACTS I–V DRAFT FOR CLAUDE FEEDBACK — Do NOT modify `story/`, `design/`, `pbs/`, or `mapgen/` until Claude's audit & Reuben's final sign-off!**

---

## 0a. Rev 2.1 Changelog (Claude, 2026-12-15 night — Reuben: "fix everything u talked about")

Every point in `CLAUDE_REV2_ANALYSIS.md` is now in the text below:
- **Map ids:** sea-cave 149 + 155, waystation 569, Ore-Bridge 635 as the Ironway ↔ Candle Down link, airship deck
  733 (§10).
- **Route order fixed:** the Hoar Road runs Spinners' Rise → Frostwick Pass → Frostwick; Brassfall is on the Lock Road;
  Candle Down → Wallshadow Row is on the Iron Road.
- **Beats moved after their badge, onto the maps that already exist:**
  - Ch 5: Solis in the Mural Gallery 207 before the gym; the Ossuary 624 after it;
  - Ch 7: Reid's POV on the Ashmarch after Gym 7;
  - Ch 13: Ilana's raid in Darkglass Mine after Gym 13;
  - Ch 14: Giratina at the Barrow 804–806 after Gym 14.
- **Built maps named for every set-piece:**
  - Lantern Hospice 384;
  - Whalebone Keep Ice Vault 308;
  - Palace of Glass 347–355;
  - Drowned Cathedral 429;
  - Temple-Arena 490/491/495;
  - Stormwatch Spire 744–746;
  - Pilgrim Pass shrine 18 re-dressed.
- **Act I fixes:**
  - Reid's first battle is one Pokémon;
  - the Ch 4 split works both ways;
  - #6 uses the built Lost Thread cove;
  - #16's Lanturn is fight-only;
  - the ridge battle is on Rimewood Path.
- **Rosters:** Mila's Talonflame → Braviary; Roman's Weavile is the regular form.
- **Rewards:** Gardevoirite stays in the Looking-Glass Wood (Gloamwood gets a Fairy Feather); the Darkglass vault holds
  the built Fairium Z.
- **New choice keys:** `:ch9_siege`, `:ch10_standoff`, `:save_frostwick` / `:stop_solis`.
- **Act IV:** the Ring beat (Brann's forge, 15 badges) is kept.
- **New §12:** the full choice list, the four tallies, the Ruin Route Chapters 13–15, the Octave's eight places, every
  new fight's levels and the POV loadouts 6–10.

## 0. Rev 2 Changelog — Every Claude Audit Item & Reuben Ruling Folded In

All findings from `CLAUDE_AUDIT.md` (Sections 1–5) and `CLAUDE_CH2_ANALYSIS.md` (Sections 1–7) are incorporated into this unified Acts I–V draft:

- **Hero's Goal / Third Way planted in Chapter 1:** Saltmere's quieted **Tide Stone** (an ancient resonance beacon anchored to Ebbmouth's Splash Plate) went dormant 40 years ago—yet Saltmere's coastal Pokémon and Velmoran forms still thrive naturally without it. This proves **Orin Vey's 300-year-old ecological model is wrong**: Velmora's life has rooted deep enough to survive gently when Plates go quiet, and **Orin's violent extraction** is what causes ecological collapse and Legendary awakenings.
- **17-Plate Master Table locked (§2):** 1:1 mapping of all **17 canonical Type Plates** onto Gyms 2–18 (ZERO fake 18th Normal Plate; Gym 1 Saltmere is Normal and the 18th shrine on Pilgrim Pass is deliberately blank). Solves the Saltmere/Ebbmouth Splash Plate clash cleanly.
- **Chapter 1 / Chapter 2 Split (Reuben agreed):** Marram Down (`528`), Saltmere (`140/146/147`), Orin on the docks, the **Saltmere Tidal Sea-Cave**, the **Tide Stone Choice** (with immediate Act I hooks: `+3/−3` Gym 1 crowd + **Saltmere Harbour Office Key** for Grey Saltings' padlocked wreckers' cache), and **Gym 1 (Dorian)** now close **Chapter 1**. **Chapter 2** is the built **Weavers' Road** (`Grey Saltings 541 → Dyers' Ford 552 → Thistledown Lea 540 → Gossamer Wood 524`), **Tamsin's fleeing silk-moth nest crisis (#12)**, **Reid's Briarwick gate win**, **Gym 2 (Tamsin)**, and **Tessa's POV #1** (`Loadout 6`, Vex alone, loss-safe, trainer sight-line sneak, branch-aware Act I realization).
- **Act I Climax Agency & Structure (Reuben agreed):**
  - Player makes a **deciding choice during the Lumen Blackout** (`:ch4_lumen_split`: hold Mina's square OR chase Ilana into Plate Vault `952`) — **Reid gets swept 6–0 in a scripted cutscene *because he steps into the gap you left***!
  - Climax battle is **You + Rook (2v2 tag) vs. Ilana (41–43) + Vex (39–41)** (4 Pokémon each), while **Mila & Tessa** hold frenzied Electric-types in the square.
  - A **League field medic** heals for free in Lumen's square regardless of `#18`; `#18` restores PC + Mart access on top.
  - **Smaller Act I cast:** Captain Astrid's first appearance moves to **Act III** (she's referenced on Ebbmouth's pier manifests in Act I, keeping Act I tighter). **Harlan + Zygarde 10%** silent cameo stays.
- **Juno Returns as Recurring Act I–II Peer → Gym 9 Verdance (Reuben locked):** Appears naturally in Ch 1 (`Windfall Row`), Ch 2 (`Gossamer Wood` beside Tessa/Tamsin), and Act II (`Wormwood Lea` checking root-rot from Zenith runoff) as Elowen's traveling botanical courier before claiming **Gym 9 (Verdance, Cap 59)** in Act III and entering the Festival!
- **Permanent 4-Lieutenant Antagonist Core (`Ilana / Vex / Hollis / Solis`) under `Director Orin Vey` (Reuben locked):** Replaces both repetitive 2-person Ilana/Vex spam AND disposable 1-chapter villains (zero throwaway "Marchetti"). All four are seeded early, rotate cleanly across Acts I–V, and each directly mirrors one rival!
- **Every Gym Leader (1–18) keeps their live `pbs/trainers.txt` team & cap (Claude/Reuben ruling) AND receives a grounded story scene inside their chapter.**
- **All 9 Act I Balance Rulings & Sidequest Placements honored verbatim** (Heracross drive-off until Act IV; no Eevee until Act IV Octave specialist; Nickit street-level chase; Snom only; Wattrel only; Velmoran Goldeen only; Rotom joins in Act III; 2-bar Kingler boss at cap 25; uncatchable Grey Saltings Velmoran Drifloon/Grimer; Coastal Packet sails after Badge 3; Ariados drops `TM U-turn` + `Shed Shell`).
- **Named Species Rosters provided (§9)** for Reid, Tessa (Ch 2 POV Loadout 6 using 100% Act-I-legal lines), Vex, Mila, Roman, Juno, Ilana, Hollis, Solis, and Orin.
- **4 Requested Gemini Maps queued (§10)** with proposed free map IDs (`148/149`, `529`, `530`, `635`) for Claude to confirm before we build them. *(Rev 2.1: confirmed as 149/155, 529, 569, 635 + an airship deck 733; see §10.)*

---

## 1. World Premise — *The Shattered Jewel of Life* & The Hero's Goal

- **The Pact (300 Years Ago):** Velmora was barren rock. As in canonical Pokémon myth (*Arceus and the Jewel of Life*), **Arceus wove a Jewel of Life from its 17 Type Plates** (NO fake 18th Normal Plate) and lent it to Velmora's founders so humans and Pokémon could survive—on one promise: return the Jewel when the land healed.
- **The Betrayal:** When the day came, Velmora's rulers refused, **shattered the Jewel back into its 17 Type Plates**, and buried each Plate inside regional sanctuaries so Arceus could never reclaim the whole Jewel at once. Over 300 years, wild Pokémon adapted into **Velmoran regional forms** and built seven wildly clashing biomes around the buried Plates.
- **Why Orin Vey Acts (Compelling Villain):** After 300 years, the buried Plates are stirring back toward Crownhaven. **Director Orin Vey** (respected chief Pokémon ecologist & Festival Patron) sincerely believes returning the Plates will starve Velmora's 7 ecosystems back to dead stone overnight. Using **Duneholt's Unown murals** and **Cogsworth's Crucible**, he is secretly extracting the Plates early to forge a **Bound Jewel of Life**—keeping Velmora's miracles forever at the cost of ripping ecosystems apart right now.
- **The Hero's Goal — *The Third Way* (Planted in Ch 1, Confirmed in Act II, Proven in Act V):**
  - You are an ordinary trainer climbing Velmora's 18-Gym circuit toward Crownhaven's once-a-decade **Festival of Champions** (zero Chosen-One bloodline, zero `NULL`-scanner, **Silvally is strictly a postgame reward**).
  - In **Chapter 1's Saltmere Tidal Sea-Cave**, you discover the **Tide Stone** (an ancient conduit stone linked to Ebbmouth's Splash Plate) went completely quiet **40 years ago**—yet Saltmere's coastal Pokémon and Velmoran forms thrive naturally in the grotto anyway.
  - Across **Act II** (Juno's botanical samples in Gossamer Wood & Wormwood Lea) and **Act V** (Celestine at Gloaming's untouched Pixie Plate), you prove what Orin refuses to trust: **Velmora has healed.** Three centuries of life have rooted deep enough that **returning the 17 Plates freely lets the extreme biomes soften gently into ordinary seasons over generations**, whereas **Orin's violent extraction** is the only thing causing wild frenzies, famine, and Legendary awakenings (*Kyogre, Groudon, Giratina, Zekrom, Reshiram*).
  - **Your Goal:** Earn your right to stand on Crownhaven's **Festival of Champions** stage so Velmora listens when you expose Orin, stop the Bound Jewel Crucible, and return the Jewel on Velmora's own terms.

---

## 2. The 17-Plate Master Table (1:1 With Gyms 2–18 · Normal = Blank)

> **Rule:** Every non-Normal Gym town holds the buried sanctuary of its matching Type Plate. **Saltmere (Gym 1, Normal)** has **no Plate** (matching the **18th blank shrine** on The Pilgrim Pass, representing ordinary humans & Pokémon standing without a borrowed miracle). Saltmere's Ch 1 **Tide Stone** is a 300-year-old resonance relay linked to **Ebbmouth's Splash Plate**—quiet for 40 years, still storing its frequency coordinates.

| # | Plate | Type | Sanctuary & Town (Gym #) | Guardian / Warden | Story Status & When Pulled / Contested |
|---|---|---|---|---|---|
| — | *(None — Blank Shrine)* | Normal | Saltmere (Gym 1) / Pilgrim Pass 18th Shrine | Dorian | Quieted **Tide Stone** relay in Saltmere Sea-Cave (Ch 1) proves life thrives without active Plate power. |
| 1 | **Insect Plate** | Bug | Gossamer Deepwood (`525`) · Briarwick (Gym 2) | Tamsin | Probed by Ilana & Vex in Ch 2 (Tessa POV); pulled under Mandate in Act III Ch 9. |
| 2 | **Splash Plate** | Water | Ebbmouth Sea Grotto (`723`, opens Act III) · Ebbmouth (Gym 3) | Marisol | Coordinates traced via Ch 1 Tide Stone; Mandate siphon destabilizes it in Act III Ch 10 (feeds Lake Rime flood). |
| 3 | **Zap Plate** | Electric | Plate Vault (`952`) · Lumen City (Gym 4) | Rook | **FIRST PLATE PULLED ON-SCREEN** by Ilana & Vex in **Act I Climax (Ch 4)**. |
| 4 | **Earth Plate** | Ground | Ossuary of Dunes (`624/625`) · Duneholt (Gym 5) | Sahar | Surveyed by Dr. Solis in Act II Ch 5; seized by Mandate during Act III Chaos. |
| 5 | **Toxic Plate** | Poison | Corvin's marsh beds (Mirefen `220`, no separate map) · Mirefen (Gym 6) | Corvin | Destabilized by Zenith Gutterfall runoff in Act II Ch 6; tapped by Vex in Act III. |
| 6 | **Flame Plate** | Fire | The Cinderhorn Caldera (`666`) · Cindervault (Gym 7) | Brann | Guarded fiercely by Brann & Ashkaar in Act II Ch 7; contested during the Ossaria War (Act IV–V). |
| 7 | **Fist Plate** | Fighting | The Iron Pit (`263`) · Ironreach (Gym 8) | Kaito | Target of **Reid's Bridge at Night** (Act II Climax Ch 8): pulled early if Reid crosses, delayed if blocked. |
| 8 | **Meadow Plate** | Grass | The Rootdeep (`680`) · Verdance (Gym 9) | Juno | **Siege of Verdance** by Commander Hollis in **Act III Ch 9** (held or pulled based on player defense). |
| 9 | **Icicle Plate** | Ice | Whalebone Keep Ice Vault (`308`) · Rimeholt (Gym 10) | Anja | **Shattered/Pulled by Dr. Solis in Act III Ch 10**, waking **Kyogre** (ONLY saved if Reid returns in Mila's Split Road!). |
| 10 | **Sky Plate** | Flying | Stormwatch Spire (`744–746`) · Skyreach (Gym 11) | Odessa | Targeted by Vex during **Mila's POV (Act III Ch 11)**; held if Mila breaks Vex's relay. |
| 11 | **Mind Plate** | Psychic | Palace of Glass (`347–349`, `355`) · Lucent (Gym 12) | Ilsa | **Act III Climax (Ch 12):** Orin vs. Harlan clash; **RUIN ROUTE POINT OF NO RETURN** if PC seizes it. |
| 12 | **Stone Plate** | Rock | Darkglass Mine (`784/785`) · Cragholm (Gym 13) | Bastian | **Act IV Ch 13:** Ilana drills the fault line, waking **Groudon**; contested on the mine floor. |
| 13 | **Spooky Plate** | Ghost | Giratina's Reverse Depths (`804–806`) · Gravenmoor (Gym 14) | Ysolde | **Act IV Ch 14:** **Giratina** guards the fractured Spooky Plate across the veil; stays protected on Canon Route. |
| 14 | **Iron Plate** | Steel | Strade Works (`403–405`) · Cogsworth (Gym 15) | Magnus | **Act IV Ch 15:** Magnus reluctantly anchors Orin & Solis's Crucible core with it; **Roman's Clean Deal**; wakes **Zekrom**. |
| 15 | **Dread Plate** | Dark | Drowned Cathedral of Aurel (`429`) · Underveil (Gym 16) | Nyx | **Act IV Climax (Ch 16):** Vex's rogue final stand trying to steal it for himself; secured by Nyx & PC. |
| 16 | **Pixie Plate** | Fairy | Great Tree Roots (`443`) · Gloaming (Gym 17) | Celestine | **Act V Ch 17:** One of the **2 untouched outer Plates**; Celestine proves the Third Way; **Ilana's final ambush (Reid payoff)**. |
| 17 | **Draco Plate** | Dragon | The Wyrmspine (`872`) / Wyrmscar Depths (`865`) · Wyrmrest (Gym 18) | Sigrun | **Act V Ch 18:** Final untouched Plate; wakes **Reshiram** alongside Sigrun for the **Battle of the Glass Dunes**. |

---

## 3. Cast Architecture — 4 Human Rivals, Returning Peer Juno & Permanent 4-Lieutenant Core

### A. The 4 Brand-New Human Rivals (Zero Battle Gimmicks · Zero Trauma-Farming)
1. **Reid (17) — *The Hometown Golden Boy*** *(Enters Ch 1 Ferrow's Landing)*
   - Warm, loud, genuinely generous big-brother figure; little sister **Mina** brags about him on the pier. No tragic sob story.
   - **Quiet flaw:** Never been second-best; self-worth is welded to being *"the strong one people rely on."*
   - **200-Hour Arc:** Wins at Briarwick's gate (Ch 2) → steps into the gap you leave during Lumen's blackout and gets **swept 6–0 by Ilana in front of Mina** (Ch 4) → loses to Roman outside Duneholt (Ch 5) → bailed out & quietly offered purpose by Ilana in **Reid's POV #2 (Ch 7)** → **Reid's Bridge at Night (Ch 8, Ironway Ore-Bridge)** → 3 long-term branches (**Bitter Solo Rival** / **Disgraced Wanderer who shows up unannounced in Ch 10's blizzard to save Mila's valley** / **Orin Defector who turns on Ilana in Ch 17 Gloamwood**).
2. **Tessa (16) — *The Sharp Cynic Who Refuses to Want Anything Out Loud*** *(Enters Ch 1 Strand Road)*
   - Blunt, practical, sharp-tongued carer. Five years ago her older brother was the town's golden boy before Reid; Crownhaven chewed him up, and he came home quiet and put his 6 Poké Balls in a drawer.
   - **Quiet flaw:** Terrified of letting herself want to win and failing publicly; keeps one foot out of every friendship.
   - **200-Hour Arc:** **POV #1 in Gossamer Wood (Ch 2)** → catches you on **Reid's Bridge (Ch 8)** → **Tessa's Border Standoff (Ch 10 Whalebone Road)** where lying for Reid or abandoning outer towns causes her to split permanently onto the outer resistance side → **POV #5 at the Bone-Carters' Front (Ch 18)** → Quarterfinal clash & epilogue where her brother reopens his 6-Ball case.
3. **Mila (17) — *The Stubborn Heart Who Refuses to Leave Anyone Behind*** *(Enters Ch 3 Frostwick)*
   - Warm, funny, fearless; grew up helping her grandmother run the storm waystation in **Frostwick `(6,12)`**. Walking the Festival circuit so outer border towns stay recognized and funded in Crownhaven.
   - **Quiet flaw:** Cannot stand helplessness; believes if she works hard enough nobody gets left behind.
   - **200-Hour Arc:** Storm waystation multi-battle (Ch 3) → **Mila's Split Road (Ch 10 Hoarwood / Lake Rime)** where ONLY covering for Reid in Act II saves both Frostwick AND Lake Rime → **POV #3 inside Stormwatch Spire (Ch 11)** → Quarterfinal clash (joyful rival if Frostwick held; heartbreaking defense of Orin's relief work if Frostwick fell alone).
4. **Roman (18) — *The Crownhaven Realist Who Hates Excuses*** *(Cameo Ch 4; Full Entry Ch 5 Duneholt)*
   - Crownhaven insider; refuses family favors, never cheats, never lies, never runs, despises excuses (*Paul / Silver / Fern* edge).
   - **200-Hour Arc:** Brutal rival wall outside Duneholt (`Lv 45–47`, Ch 5) → backs Hollis's Mandate out of cold pragmatism in Act III → **POV #4 & Roman's Clean Deal (Ch 15 Cogsworth)** where beating him cleanly with zero dirty shortcuts makes him refuse Orin's Champion offer out of pure pride (never cuddly, still sharp); otherwise genuinely backs Orin unapologetically. On the **Ruin Route**, he is the first to step out in front of Reid, Tessa, and Mila to stop *you* (*"I called them weak since the day we met. Turns out they were the only ones with a spine."*).

### B. Returning Peer: **Juno Hale** *(Keeps Approved Juno Art)*
- **Acts I–II:** Appears naturally as Elowen's traveling botanical courier (`J0` optional friendly spar on **Windfall Row `521`** in Ch 1; helping Tamsin & Tessa log agitated flora in **Gossamer Wood `524`** in Ch 2; `J1` friendly spar in **Wormwood Lea `634`** in Act II while testing Leach runoff that confirms the Third Way!).
- **Act III–V:** Steps up as **Gym 9 Warden (Verdance · Grass · Cap 59)**, fights beside you during the Siege of Verdance, and enters Crownhaven's **Festival of Champions Round of 16**.

### C. Permanent Antagonist Core — Director Orin Vey + 4 Lieutenants (Zero Disposable 1-Chapter Villains!)

| Antagonist | Role & Rival Foil | Active Arc Across Acts I–V |
|---|---|---|
| **Director Orin Vey** | Core Villain (Chief Ecologist & Festival Patron) | Ch 1 Saltmere dock kindness → Ch 4 relief airship → Act III Mandate → Ch 12 Lucent unmasking → Ch 20 Prism Arena final human boss (`Lv 100`). |
| **Ilana** | Smooth Strategist (**Reid's Foil**) | Ch 2 shrine sightline (never battles before Ch 4!) → Ch 4 Lumen 6–0 sweep of Reid + tag battle → Ch 7 Reid POV & Ch 8 Bridge → Ch 13 Cragholm/Darkglass Mine (wakes Groudon) → Ch 17 Gloamwood final ambush (Reid payoff) → Ch 20 tag climax. |
| **Vex** | Ruthless Street Fixer (**PC & Maren's Foil**) | Ch 2 Tessa POV solo ambush → Ch 4 Lumen tag battle → Ch 6 Mirefen poaching & Nadir strike → Ch 11 Skyreach Spire ambush (Mila POV) → **Ch 16 Underveil rogue final stand (permanently taken off the board)**. |
| **Commander Hollis** | Cold Mandate Officer (**Tessa & Roman's Foil**) | Ch 8 Ironreach inspection cameo → Ch 9 Siege of Verdance & Ch 10 Rimeholt Border Standoff (with Roman) → Ch 15 Cogsworth lockdown (Roman POV) → **Ch 19 Sovereign's Ascent honorable final stand**. |
| **Dr. Solis** | Unsettling Plate Researcher (**Mila & Juno's Foil**) | Ch 5 Duneholt Ossuary mural copyist → Ch 10 shatters Lake Rime / wakes Kyogre + Mid-Air Airship Boarding Battle → Ch 15 secretly wires lethal overdrive into Magnus's Crucible → **Ch 20 Crucible climax tag battle**. |

### D. Morally Grey Independent Factions & Anti-Heroes
- **Maren** (Nadir undercity broker, Act II Mirefen & Act IV Underveil) · **Daro** (Ashkaar anti-Plate radical, Act II Cindervault) · **Captain Astrid** (Isenmar frost-keeper, Act III Rimeholt → Act V Glass Dunes) · **War-Commander Hrothgar** (Ashkaar's army commander, Sigrun's estranged father) · **Champion Harlan** (reigning Festival Champion quietly damping Plate tremors with **Zygarde 10% → Complete**).

---

## 4. ACT I — *"Before the Ice Breaks"* *(Chapters 1–4 · Gyms 1–4 · Caps 25 → 30 → 35 → 40)*

> **Exact Built Map Route (`ROUTES.yaml`):** `Ferrow's Landing (100)` → **The Strand Road** (`Ferrymen's Mile 520 → Windfall Row 521 [branch] → Lacecliff Walk 527 → Marram Down 528`) → **Saltmere (`140/146/147`, `Sea-Cave 149/155`, `Pell Playhouse 150–154`)** *[Gym 1 · Cap 25]* → **The Weavers' Road** (`Grey Saltings 541 → Dyers' Ford 552 → Thistledown Lea 540 → Gossamer Wood 524 + Shrine 529`) → **Briarwick (`120`, `Loomhouse 130–131`)** *[Gym 2 · Cap 30]* → **The Hoar Road** (`Spinners' Rise 566 → Frostwick Pass 577 → Frostwick 570 + Waystation 569 → Rimewood Path 578 → Rimewood 562 → Gullcry Cliffs 561`; the Wolfsrime 579 is a side loop) → **Ebbmouth** *[Gym 3 · Cap 35]* → **The Lock Road** (`Reedholms 580 → Icecutters' Haul 592 → Brassfall 590 → Icefall Locks 581 → Coppice Ride 595 → Wallshadow Row 594 → Arc-Lamp Mile 593`) → **Lumen City** *[Gym 4 · Cap 40 + Plate Vault 952]*.

### Chapter 1 — Ferrow's Landing, The Strand Road & Saltmere *(Gym 1 · Cap 25)*
- **Streamlined Opening Until Starter:** Town exits gated until you pick your starter at Ferrow's field station. Meet **Reid** & little sister **Mina** on the pier; friendly first battle (`Lv 5`, **one Pokémon: Litleo** — Shinx and Buizel join him by Ch 2).
- **Windfall Row (`521`, optional early branch):** Meet **Juno** (`J0` friendly spar) logging unusual early fruit-bloom; orchard **Heracross** drive-off quest (`#8`).
- **The Strand Road (`520 → 527 → 528`):** Meet **Tessa** tending a bruised wild Pokémon left by a careless rookie; instant friction with Reid. Cross **Marram Down (`528`)** into **Saltmere (`140/146/147`)**. *(Hidden discovery on Ferrow's edge: Tessa's older brother mending nets beside a closed 6-Ball case `#7` — zero exposition.)*
- **Orin Vey on Saltmere's Harbour (`146`):** First glimpse of **Director Orin Vey** calmly healing a stranded wild Pokémon on the breakwater (warm, zero red flags — seen being kind *before* the cave choice).
- **Saltmere Tidal Sea-Cave (`149` + deep pool `155`, new Gemini map; low-tide story switch + breakwater "wait for tide" bench):**
  - Wilds `18–21` (Act I lines: `Krabby, Wiglett, Finneon, Remoraid, Woobat, Shuppet`) + 2–3 crew/surveyor trainers `19–22`, smoothing the climb to Dorian's 22–25.
  - **Dorian's Grounded Scene:** **Dorian** mediates a tense dockworkers' standoff outside the grotto—his town, his audience.
  - **The Tide Stone & Third Way Seed:** Inside the grotto sits the **Tide Stone** (ancient Splash Plate conduit, quiet for 40 years—yet wild Water-types and Velmoran forms thrive here naturally!). An agitated 2-bar wild boss spills onto the docks (`#11` optional **Kingler** at cap 25 in the deep pool `155`). After the dock scene the tide is also always out at night, like the built low-tide coves (built: `plugins/Prismfall Core/051_Tide.rb`).
  - **Action & Consequence #1 (`:ch1_tide_stone`):**
    - **Turn crew in & hand survey data to Harbor Officials (`:turned_in`):** Earns the **Saltmere Harbour Office Key** immediately (unlocks the long-padlocked **Grey Saltings wreckers' cache** on `541` in Ch 2!), dockworkers boycott Dorian's show (**`−3` Gym 1 crowd**), AND quietly hands Orin's foundation Ebbmouth's Splash Plate frequency early (escalating Act III coastal pressure).
    - **Cut a quiet deal with the dockworkers (`:deal`):** Crew & dockworkers pack the Playhouse to cheer you (**`+3` Gym 1 crowd**), wins Tessa's respect, keeps the nursery undisturbed—until Orin's fixers trace the unguarded cove in Act II–III.
- **Gym 1 — Saltmere (`Normal` · Cap 25 · `:GRAND_STAGE` · Dorian's live team stands):** `Smeargle (22), Chatot (23), H-Zorua (23), Ditto (23), Kecleon (24), Ace: Meloetta (25)` (1-bar Matinee + built crowd mechanic `V313`). Badge 1 opens the North Gate (`Cap 30`).
- **Post-Gym 1 Optional Road Check:** **Tessa** tests you outside Saltmere's North Gate (3 Pokémon at `26–28`).

### Chapter 2 — The Weavers' Road, Briarwick & Tessa's POV *(Gym 2 · Cap 30)*
- **The Weavers' Road (`Grey Saltings 541 → Dyers' Ford 552 → Thistledown Lea 540 → Gossamer Wood 524`):**
  - Clear the salt-pans on `541` (`#9`), unlock the wreckers' cache if `:turned_in`, help Dyers' Ford (`#13`), and cross into **Gossamer Wood (`524`)**.
- **Tamsin's Grounded Scene (`#12` Fleeing Silk-Moth Nests) + Juno Cameo:** The Loomhouse is shut because **Tamsin** (assisted briefly by **Juno**, who notes the moss is vibrating at the same frequency as Saltmere's logs) is out in Gossamer Wood guiding panicked **Velmoran Ledyba / Sewaddle** nests north—fleeing the exact resonance Ilana & Vex are testing nearby. Helping Tamsin opens the Loomhouse (and the built Gossamer → Windfall shortcut).
- **Reid's Briarwick Gate Fight (Before Gym 2):** Friendly 4-Pokémon rival clash (`25–27`). **Reid wins cleanly** in town and is genuinely riding high—giving him real height to fall from in Ch 4.
- **1-Off Playable POV #1 — Play as TESSA (`Loadout 6`, Gossamer Wood `524` → Shrine `529`):**
  - Triggers on a black screen + card the moment the Loomhouse doors close behind you and Reid (`130` first entry).
  - Tessa's own Bag (`{ SUPERPOTION: 2, POTION: 2, REVIVE: 1 }`), her 4 Act-I-legal Pokémon at `Lv 27` (`Flaaffy, Swadloon, Velmoran Goldeen, Herdier`), wilds ON (`25–28`), catching OFF.
  - Tessa spots **Ilana & Vex** testing resonance cages at the woodland shrine (`529`), overhearing *"testing the harmonic before the Lumen Exhibition pull."*
  - **Action & Consequence #2 (`:tessa_ch2`: `:ambush` vs. `:ledger`):**
    - **Ambush alone (`:tessa_ch2 = :ambush`):** Ilana walks away calmly (never battles before Ch 4); Tessa fights **Vex alone** (`Liepard 27, Krokorok 28, Ariados 29` — loss allowed without Game Over, lure still breaks). Saves local Pokémon, marks Tessa as Vex's target, and **in Ch 4's aftermath Tessa recognizes Ilana's Pokémon stepping off Orin's relief airship!**
    - **Stay hidden & steal ledger (`:tessa_ch2 = :ledger`):** Sneak past 2 patrolling "ecologists" using built trainer sight-lines (spotted = forced into ambush branch!) and steal a dropped shipping ledger bearing **Orin Vey's foundation seal**—giving her **hard written proof** in Ch 4 & Act II!
- **Gym 2 — Briarwick (`Bug Doubles` · Cap 30 · `:SILKWOOD` · Tamsin's live team stands):** `Masquerain (28), Araquanid (28), Crustle (29), Ribombee (29), Lokix (29), Ace: Leavanny (30)`. Badge 2 opens the Hoar Road (`Cap 35`).

### Chapter 3 — The Hoar Road, Frostwick (Enter Mila!) & Ebbmouth *(Gym 3 · Cap 35)*
- **Up The Hoar Road (`Spinners' Rise 566 → Frostwick Pass 577 → Frostwick 570 + Waystation 569`):** A freak spring hailstorm traps travelers at the storm waystation run by **Mila (17)** and her grandmother.
- **Dawn Ridge Multi-Battle With Mila:** Partner battle beside Mila guiding a trapped wild herd off **Rimewood Path (`578`)**, the road north out of Frostwick (a wild double at `30–32`; Mila's `Snom, Deerling, Mudbray` at `30–32` as your partner); Mila joins the Festival circuit so Crownhaven stops cutting winter-road funding to outer towns.
- **Down Through Rimewood (`578/562`) & Gullcry Cliffs (`561`) into Ebbmouth:**
  - **Marisol's Grounded Scene:** **Marisol** mediates a heated harbor dispute on Ebbmouth's pier over Isenmar sea-ice tolls and disrupted Lapras lanes (seeding **Captain Astrid** by name on the harbor manifests while keeping Act I's cast focused).
- **Gym 3 — Ebbmouth (`Water` · Cap 35 · `:WATER_SURFACE` · Marisol's live team stands):** `Pelipper (33), Lanturn (33), Gastrodon (34), Floatzel (34), Crawdaunt (34), Ace: Gyarados (35)`. Badge 3 unlocks **Saltmere ↔ Ebbmouth Coastal Packet** (`#9`) and opens the Lock Road (`Cap 40`).

### Chapter 4 (Act I Climax) — The Lock Road, Lumen City & The Zap Plate Pull *(Gym 4 · Cap 40)*
- **The Lock Road (`Reedholms 580 → Icecutters' Haul 592 → Icefall Locks 581 → Coppice Ride 595 → Wallshadow Row 594 → Arc-Lamp Mile 593`) → Lumen City.**
- **Backstage Exhibition Cameo:** Spot **Champion Harlan** backstage with a quiet **Zygarde 10%** sitting silently at his heel (pure visual foreshadowing).
- **Gym 4 — Lumen City (`Electric` · Cap 40 · `:NEON_GRID` · Rook's live team stands):** `Kilowattrel (39), Luxray (38), Heliolisk (39), Toxtricity (40), Pawmot (39), Ace: Rotom (40)`.
- **THE ACT I CLIMAX — Blackout & Player Agency (`:ch4_lumen_split`):**
  - That night, **Ilana & Vex** breach **Plate Vault (`952`)** beneath Lumen to pull the **Zap Plate**, plunging the city into blackout and driving Electric-types into frenzy. *(League field medic heals for free in the square regardless of `#18`; `#18` adds PC & Mart access.)*
  - **Player's Deciding Choice:** You and Reid split—choose **Hold Mina's square (`:hold_square`)** OR **Rush the vault approach (`:rush_vault`)**.
  - **Consequence:** **Reid takes the post you left—and runs headlong into Ilana alone.** In a sharp **scripted cutscene battle**, Ilana dismantles Reid **6–0** in front of the plaza crowd & Mina (leaving Reid shattered—and knowing *you* chose which side to take!).
    - *`:hold_square`:* Reid runs for the vault and Ilana sweeps him there; you and Rook arrive for the tag battle.
    - *`:rush_vault`:* you and Rook fight the tag battle first; mid-fight Ilana breaks off up the service shaft into the square with the Plate, where Reid (holding your post) blocks her and is swept in front of Mina. The tag battle is always in Plate Vault `952`.
  - **Climax Tag Battle (Built 2v2):** **You + Rook (4 mons at 38–40)** vs. **Ilana (4 mons at 41–43)** + **Vex (4 mons at 39–41)** inside Plate Vault `952`, while **Mila & Tessa** hold the frenzied Electric-types in the square. You drive them back, **but Ilana escapes with Lumen's Zap Plate.**
- **Morning After:** (1) Find **Reid** sitting silently behind the Pokémon Center staring at his Poké Balls; (2) **Roman** makes his icy cameo (*"Four rookies and a Gym Leader, and two thieves still walked out with what they came for"*); (3) **Director Orin Vey** lands on the first relief airship proposing an emergency safety council—while **Tessa's realization follows her Ch 2 branch** (hard seal match if `:tessa_ch2 = :ledger`; recognizing Ilana's Pokémon boarding Orin's airship if `:tessa_ch2 = :ambush`).

### 18 Act I Sidequests (100% Aligned With Claude's Balance & Placement Rulings)
- **4 Multi-Act Chains:**
  1. **Regional Open-Mat Dojo Circuit *(Ch 3 Ebbmouth → Acts I–V)*:** Free EV-Training Rooms + post-Act Catch-Up Mentor (`Cap 40/55/70/85/90`).
  2. **The Travelling Octave *(Ch 1 Saltmere Playhouse `153` → Acts I–V)*:** Calm backstage **Mimikyu** (NPC's, not a gift) → meet Specialist #1, bank their Evolution Stone/tutor. **Gift Eevee moves to Act IV's first Octave specialist** (ruling); Crownhaven gauntlet still awards Eevee + Eevium Z.
  3. **Missing Ferryman's Storm-Logs *(Ch 1 Ferrow's Landing → Acts I–III)*:** 4 west-coast logs → hidden **Lapras** cove in Act III + `Mystic Water`.
  4. **Dockside Poaching Ring *(Ch 3 Ebbmouth → Acts I–IV)*:** Dock manifest double battle → **adopt rescued Velmoran Goldeen** (ruling; Trapinch moves to Act II Duneholt); seeds Vex's supply chain.
- **14 Town & Route Sidequests:**
  5. **Stray Wooloo on Ferrymen's Mile (`520`, Ch 1):** Herd 3 Wooloo → `Silk Scarf` + berries.
  6. **Low-Tide Smuggler's Stair (Lacecliff Walk `527`'s built low-tide cove, "the Lost Thread", open at night; Ch 1):** Hidden stair → night **Nickit** den, `Black Glasses`, faded **Unown rubbing**.
  7. **Closed Case on Tessa's Porch (`100`, Ch 1):** Hidden discovery → unlocks extra Act II Tessa scene + `Expert Belt`.
  8. **Windfall Orchard's Heracross (`521`, Ch 1):** **Drive-off only** (flees when beaten; returns catchable at 12 badges in Act IV!) → Berry/Honey Mart discount + Headbutt Tutor.
  9. **Clogged Salt-Pans (`Grey Saltings 541`, Ch 2):** Drive off uncatchable **Velmoran Drifloon/Grimer** wild bosses (`25–27`) → `TM Water Pulse` + opens **Saltmere ↔ Ebbmouth Coastal Packet (sails once Badge 3 is held!)**.
  10. **Saltmere Street-Level Pickpocket (`140→147→146`, Ch 1):** Street-level chase chasing a food-stealing **Nickit** dropping from eaves onto the breakwater → `Amulet Coin` + catchable **Nickit** (no roof map needed!).
  11. **Saltmere Tidal Cave Deep Pool (`155`, Ch 1, Optional Boss):** Single 2-bar wild boss **Kingler at cap 25** (`Prismfall::Bosses.wild_battle`, catchable after) → `Scope Lens` + `Rare Candy`.
  12. **Fleeing Silk-Moth Nests (`Gossamer Wood 524`, Ch 2):** **Integrated as Tamsin's mandatory Ch 2 scene!** Guide Velmoran Ledyba/Sewaddle → opens Loomhouse + built Windfall shortcut + `Silver Powder` + Sun/Moon Stone.
  13. **Dyers' Ford Snagged Wagon (`552`, Ch 2):** Beat wild boss **Ariados (`26–27`)** → **`TM U-turn` + `Shed Shell`** (Struggle Bug dropped; Tamsin gives TM101).
  14. **Frostwick's Separated Sled-Pack (`570/569`, Ch 3):** Track lost **Snom** pack (ruling; Cetoddle in Act II) for Mila's grandmother → early Ice encounter, `Never-Melt Ice`, **+ Frostwick sled-riders help defend Mila's valley in Act III!**
  15. **Gullcry Cliffside Nest (`561`, Ch 3):** Drive off harassing Kilowattrel → `Heavy-Duty Boots` + optional **Wattrel** (ruling; Wingull/Pelipper in Act IV).
  16. **Screeching Harbor Cable (`Ebbmouth`, Ch 3):** Untangle Lanturn/Electrode (fights only, Poké Balls off: Lanturn's line opens in Act III) → unlocks **Ebbmouth Specialty Ball & Water Stone Clerk** + `TM Volt Switch`.
  17. **Gullcry Undercity Scout (`564/565`, Ch 3, Optional Fight):** Beat Maren's scout → `Black Sludge` + **Smuggler's Pass** straight into Maren's Nadir backroom in Act II.
  18. **Lumen's Runaway Arcade Rotom (`183/184`, Ch 4):** Coax 3 Rotom → `Light Clay` + restores PC & Mart during blackout (field medic always heals!). **The Rotom joins you with the `Rotom Catalog` via phone call when Act III opens** (ruling).

---

## 5. ACT II — *"Fault Lines"* *(Chapters 5–8 · Gyms 5–8 · Caps 44 → 48 → 52 → 55)*

> **Structural Law (Reuben & Claude aligned):** ZERO "new city, new isolated problem" AND ZERO "hot-potato Zap Plate chase." Lumen's Zap Plate stays **GONE**. **Act II's spine is REID'S SLIDE to the Ore-Bridge**, braided with two living ripples: (1) direct fallout of Lumen's blackout on Nadir & Ashkaar, and (2) Tessa & Juno's slow-burn confirmation of Orin's plan.
> **Exact Built Map Route (`ROUTES.yaml`):** **The Brass Road** (`Meridian Mainline 612 → Candle Down 602 → Highwold 603 → Brass Dunes 600 → Rib Road 601 → Sunbleach Flats 613`) → **Duneholt** *[Gym 5 · Cap 44]* → **The Leach Road** (`Marrow Road 620 → Kneeling Stones 632 → Leach Canyons 621 → Wormwood Lea 634 → Gutterfall 633`) → **Mirefen** *[Gym 6 · Cap 48]* → **The Sulfur Road** (`Leechman's Walk 640 → Lake Sallow 641 → Pyre Road 652`) → **Cindervault** *[Gym 7 · Cap 52]* → **The Iron Road** (`Ashmarch 660 → Ironway 661 → Ore-Bridge 635 [new] → Candle Down 602 → Wallshadow Row 594 → Long Drop 672`) → **Ironreach** *[Gym 8 · Cap 55]*.

- **Chapter 5 — The Brass Road & Duneholt *(Gym 5 Ground · Cap 44 · Sahar's live team stands)*:**
  - **Roman's Rival Wall (Outside Duneholt):** **Roman** challenges you at full intensity (**6 Pokémon at `Lv 45–47`** — intentional wall per Reuben/Claude!), having already beaten a shaken Reid off-screen the night before.
  - **Sahar's Grounded Scene & The Ossuary:** Before Gym 5, you catch **Dr. Solis** copying the Jewel mural in the **Elector's Palace Mural Gallery (`207`)**. After the badge, **Sahar** lets you and Tessa into Duneholt's restricted **Ossuary of Dunes (`624/625`, off the Marrow Road)** after bone-sand tremors threaten her canyon caravans. Inside, living **Unown** reveal the **Shattered Jewel of Life** mural—and you catch **Dr. Solis** (first full introduction of Lieutenant #4!) finishing charcoal rubbings stamped **six months BEFORE Lumen's blackout**, proving Orin planned the Zap Plate theft all along.
  - **Gym 5 — Sahar (`Cap 44` · live team):** `Hippowdon (42), Runerigus (42), Sandaconda (45), Krookodile (43), Excadrill (44), Claydol (45)`.
- **Chapter 6 — The Leach Road, Juno's Field Proof & Mirefen *(Gym 6 Poison · Cap 48 · Corvin's live team stands)*:**
  - **Juno Cameo (`J1` in Wormwood Lea `634`):** **Juno** is sampling soil damaged by Zenith's post-blackout emergency runoff pouring down **The Gutterfall (`633`)**—and her samples confirm **natural moss is already regrowing around old dead Plate veins** (reinforcing the Third Way!). Friendly `J1` spar!
  - **Corvin's Grounded Scene & Maren's Lift-Strike:** Zenith's blackout runoff poisons Mirefen's marsh. **Corvin** (treating sick marsh Pokémon alongside **Maren**'s Nadir dockers) tries to stop **Vex** from weaponizing the lift-strike to raid Mirefen's Toxic Plate veins.
  - **Action & Consequence #3 (`:ch6_mirefen_strike`):** Back **Maren's strike** (earns Nadir's deep loyalty for Act IV Underveil, angers Crownhaven), back **Zenith's relief convoy** (cleans water fast, brands you a Crownhaven lapdog in Nadir), **OR** unlock the **Third Road** by clearing Mirefen's Bone-Char Filter Towers sidequest so Corvin mediates peace!
  - **Gym 6 — Corvin (`Cap 48` · live team):** `Weezing (46), Amoonguss (48), Crobat (47), Glimmora (47), Drapion (48), Toxapex (49)`.
- **Chapter 7 — Lake Sallow, Cindervault & Reid's POV *(Gym 7 Fire · Cap 52 · Brann's live team stands)*:**
  - **Brann's Grounded Scene & Ashkaar Radicals:** Lumen's blackout emboldened Ashkaar's border hawks and **Daro**'s anti-Plate radicals. **Brann** confronts Daro at the foundry gates—not out of cruelty, but because blowing the Caldera vents will bury Cindervault's lower terraces.
  - **1-Off Playable POV #2 — Play as REID (`Loadout 7`, after Gym 7 on the Ashmarch `660`, ~12 min):** *(His "loss" is a cutscene after a real, winnable fight against Daro's radicals at `47–50`: more of them arrive, and Ilana pulls him out either way.)* Playing as Reid (own Bag with Super Potions, his 5-Pokémon team at `Lv 49`), Reid loses a rough skirmish to Daro's radicals and is quietly bailed out by **Ilana**—no villain monologue, just quiet respect: *"Crownhaven already decided your friend is the story. Come work where results actually matter."* Plants the seed of his temptation.
  - **Gym 7 — Brann (`Cap 52` · live team):** `Torkoal (50), Camerupt (50), Magmortar (51), Arcanine (51), Ceruledge (52), Coalossal (53)`.
- **Chapter 8 (Act II Climax) — Ironreach & REID'S BRIDGE AT NIGHT *(Gym 8 Fighting · Cap 55 · Kaito's live team stands)*:**
  - **Kaito's Grounded Scene & Hollis Cameo:** At Ironreach's mines, **Commander Hollis** (Lieutenant #3 introduced coldly & politely!) inspects Ironreach under Crownhaven's new Emergency Charter while **Kaito** refuses to let outside officers into his miners' shafts.
  - **Gym 8 — Kaito (`Cap 55` · live team):** `Mienshao (53), Hitmontop (53), Hawlucha (54), Conkeldurr (54), Sawk (55), Lucario (56)`.
  - **THE ACT II CLIMAX — Reid's Bridge at Night (`Ore-Bridge 635`, new Gemini map: the link from the Ironway's west end over the Leach Gorge to Candle Down's east junction `602`, beside the Wormwood Lea ford `634`):**
    - Late at night on the misty ore-bridge over the Leach Gorge, you catch **Reid** handing Ironreach's deep quarry-rail codes (access to the **Fist Plate**) to **Ilana**—**while Tessa watches silently from the treeline!**
    - **Action & Consequence #4 (`:ch8_reids_bridge` — 3-Way Domino That Reshapes Acts III–V!):**
      1. **Turn Reid in (`:turn_in`):** Fist Plate stays safe; Tessa respects your honesty—**but Reid is publicly disgraced, cuts ties with everyone, and hardens into a cold Bitter Solo Rival** who never smiles again until the Semifinals.
      2. **Cover for Reid & tell him to disappear (`:cover`):** Reid walks away in burning shame (unlocking his **unannounced return in Act III Ch 10's blizzard to save Mila's valley!**)—**but Tessa saw you lie to her face and remembers it at Act III's Border Standoff!**
      3. **Let Reid cross to Ilana (`:let_cross`):** Ilana takes Ironreach's Fist Plate codes early, restoring Lumen's grid short-term while trapping Reid inside Orin's machine until **Ch 17 Gloamwood** (and advancing Orin's Crucible clock!).
- **18 Act II Sidequests (Highlights):** Duneholt Fossil Revival Lab (`Archen/Tirtouga` & Act II Velmoran **Trapinch** / **Murkrow** / **Cetoddle** / **Clawitzer** lines now legally open!), Mirefen Bone-Char Filter Towers (unlocks Ch 6 Third Road!), Cindervault Move Relearner & Mint Clerk, Lake Sallow Sulfur Sanctuary (`Octave #3`), Ironway Signal-Box Mystery, Dockside Poaching Ring Part 2 (exposes Vex's Nadir buyer), Storm-Logs #3, Open-Mat Dojo `Cap 55` Catch-Up Mentor.

---

## 6. ACT III — *"The Mandate & The Thaw"* *(Chapters 9–12 · Gyms 9–12 · Caps 59 → 63 → 67 → 70)*

> **Structural Upgrade (Per Reuben's Feedback):** High-action regional escalation—Orin goes institutional with Crownhaven's **Emergency Containment Mandate**, **Juno** steps into the spotlight as Verdance's Warden, and **Commander Hollis & Dr. Solis** take primary villain duty so Ilana & Vex aren't overused!
> **Exact Built Map Route (`ROUTES.yaml`):** **The Root Road** (`Tailings 692 → Rootdeep 680 → Prism Falls 681 → Briarway 693`) → **Verdance** *[Gym 9 · Cap 59]* → **The Hart Road** (`Hart's Run 700 → Hoarwood 701 → Whalebone Road 712`) → **Rimeholt** *[Gym 10 · Cap 63]* → **The Mast Road** (`Thane's Sled-Road 720 → Mast Glacier 721 → Airship Lane → Tetherline 732`) → **Skyreach** *[Gym 11 · Cap 67]* → **The Glass Road** (`Conductors' Causeway 740 → Wired Wood 741 → Kingsmead 756 → Looking-Glass Wood 752 → Mirror Mere Gate A → Widdershins Walk 755`) → **Lucent** *[Gym 12 · Cap 70]*.

- **Chapter 9 — The Siege of Verdance *(Gym 9 Grass · Cap 59 · Juno's live team stands)*:**
  - The crew arrives in Elowen's capital visibly fractured from Reid's Bridge (and **Arcade Rotom** joins via phone call with the `Rotom Catalog`!).
  - **Juno's Spotlight & Siege of Verdance:** **Commander Hollis** marches Mandate troops into **The Rootdeep (`680`)** with **Roman** at his flank to confiscate Verdance's **Meadow Plate**. You and **Juno** mount a rapid multi-front defense across **Prism Falls (`681`)** and the city gates before facing Juno in her rightful Gym battle. **Action & Consequence (`:ch9_siege`):** hold **the Rootdeep vault (`:vault`)** — the Meadow Plate stays, Verdance's gates take the damage — **or the city gates (`:gates`)** — the city is spared, Hollis takes the Meadow Plate. Hollis (6 at `57–60`) and Roman (6 at `58–60`) are separate fights on the two fronts.
  - **Gym 9 — Juno (`Cap 59` · live team):** `Whimsicott (57), Florges (57), Lilligant (58), Shiinotic (59), Roserade (59), Tsareena (61)`.
- **Chapter 10 — Whalebone Road, Lake Rime & The Thaw *(Gym 10 Ice · Cap 63 · Anja's live team stands)*:**
  - **Tessa's Border Standoff (Whalebone Road `712`):** First full appearance of **Captain Astrid** defending Isenmar's border against **Commander Hollis & Roman**. **Tessa** steps between both lines: if you covered/lied on Reid's Bridge (`:cover`) or backed Crownhaven over outer towns earlier (Ch 1 `:turned_in` **and** Ch 6 `:convoy`, §12), **Tessa throws it in your face and splits permanently onto Astrid's outer resistance!** You choose a side at the standoff (`:ch10_standoff`: `:astrid` / `:hollis` / `:mediate`).
  - **Anja's Grounded Scene & Gym 10 (`Cap 63` · live team):** **Anja** opens the ancient ice-locks (the **Whalebone Keep Ice Vault `308`**, Rimeholt stands on Lake Rime) so you can verify Lake Rime's **Icicle Plate** before proving your mettle (`A-Ninetales 61, Cloyster 61, Glalie 62, Cetitan 63, Avalugg 63, Mamoswine 65`).
  - **MILA'S SPLIT ROAD & KYOGRE AWAKENS (Act III Set-Piece!):** **Dr. Solis** detonates a resonance bore directly through **Lake Rime's Ice Vault**, shattering the frozen seal, waking **Kyogre** (`:catch => false`, 3 bars at `65`), and unleashing a lethal blizzard-stampede down **The Hoarwood (`701`)** straight toward **Frostwick** at the exact minute Solis extracts the Icicle Plate!
    - **Action & Consequence #5 (`:ch10_mila_split`):**
      - **ONLY if you covered for Reid in Act II (`:cover`):** **Reid shows up unannounced out of the whiteout** (plus Frostwick's sled-riders if `#14` cleared!) to hold Mila's valley while you stop Solis and keep the Icicle Plate!
      - **Otherwise:** You must choose—**save Frostwick** (`:save_frostwick`: a sled run down the Hoarwood — the built maps don't join the Hoarwood to Frostwick, so it's a scripted ride; Mila stays whole, Solis steals the Icicle Plate) **OR stop Solis** (`:stop_solis`) (Icicle Plate saved, Frostwick takes heavy damage and Mila breaks under helplessness right as Orin's relief airships arrive to rebuild her town).
  - **Global Domino:** Kyogre's thaw cracks Isenmar's shelf and ignites the **Isenmar–Ashkaar War** in Ossaria's dunes!
- **Chapter 11 — Mast Glacier War-Front, Mid-Air Airship Battle & Skyreach *(Gym 11 Flying Doubles · Cap 67 · Odessa's live team stands)*:**
  - **The Mast Road (`720 → 721`):** March beside Isenmar's war-sleds across **The Mast Glacier** into **Anchorhold (`8,3`)**, boarding an airship east across the sky-lane toward Zenith.
  - **Mid-Air Airship Boarding Battle (new Gemini map: an airship deck, id `733`):** **Dr. Solis** (6 at `65–68`) intercepts your sky-transport mid-flight over the Crownwall—a dramatic deck battle in open stormwind before emergency landing at **Skyreach**.
  - **1-Off Playable POV #3 — Play as MILA (`Loadout 8`, Stormwatch Spire, ~12 min):** While you challenge **Odessa** (whose grounded scene is scrambling evacuation craft off the Spire deck; live team `Pelipper 65, Noivern 65, Pidgeot 66, Oricorio 67, Kilowattrel 67, Corviknight 69`), **Mila** climbs Stormwatch Spire's broadcast tower (`744–746`, off Skyreach's Skybridge Ward `324`; wild encounters off for the climb), fights off **Vex** (5 at `64–67`, losable) trying to tap the **Sky Plate**, and broadcasts Tessa's Ossuary proof across all of Velmora!
  - **Fugitives:** Orin spins the broadcast live, issues a Mandate arrest warrant for your crew, and **Odessa** quietly smuggles you northwest to **Mirror Mere (Gate A)** into **Antumbra**.
- **Chapter 12 (Act III Climax) — Lucent, Harlan's Fall & THE RUIN ROUTE POINT OF NO RETURN *(Gym 12 Psychic · Cap 70 · Ilsa's live team stands)*:**
  - **Ilsa's Grounded Scene & Gym 12 (`Cap 70` · live team):** Inside Antumbra's inverted sky-city of **Lucent** (the Mirror Sanctum is the built **Palace of Glass `347–349`/`355`**), **Ilsa** tests whether your mind holds steady under mirror distortion (`Bronzong 68, Indeedee 68, Slowbro 69, Gothitelle 70, Reuniclus 70, Hatterene 72`).
  - **Orin Unmasked:** **Director Orin Vey** enters Lucent's Mirror Sanctum without his polite mask—no mustache-twirling, just quiet devastating conviction—and overwhelms **Champion Harlan & Zygarde** with a resonance dampener to seize the **Mind Plate**!
  - **THE SINGULAR RUIN ROUTE POINT OF NO RETURN (`:ch12_ruin_ponr`):** As the Mind Plate shatters open between Harlan and Orin, you face a stark, irreversible choice:
    - **Canon Path:** Pull Harlan clear and retreat through **Antumbra Gate B (`Yesterday's Road 772`)** toward Ossaria—continuing the fight to save Velmora *with* your allies.
    - **RUIN ROUTE (*"The Hollow Jewel"*):** Turn on **both** Orin and Harlan, seize the raw Mind Plate resonance for yourself, and walk away from everyone who trusted you—**permanently inverting Acts IV–V** so *Reid, Tessa, Mila, Roman, and even Orin* become the desperate heroes trying to stop YOU!
- **18 Act III Sidequests (Highlights):** Complete **Missing Ferryman's Storm-Logs** (hidden **Lapras** cove!), Glassfall Scar lore ruins, Skyreach Airship Fast-Travel pass, Mirror Mere Gate A key, Octave Specialists #4 & #5, Open-Mat Dojo `Cap 70` Catch-Up Mentor.

---

## 7. ACT IV — *"The Mirror Underground & The Crucible"* *(Chapters 13–16 · Gyms 13–16 · Caps 74 → 78 → 82 → 85)*

> **Structural Law (Zero Disposable Villains!):** Every antagonist beat belongs strictly to the permanent 4-Lieutenant Core (`Ilana` in Cragholm, `Hollis + Solis` in Cogsworth, `Vex`'s permanent finale in Underveil) + morally grey `Magnus` & `Giratina`. Act IV opens **12-badge lines** (including **Octave Gift Eevee**, **Heracross** return at Windfall Row, **Wingull/Pelipper**, etc.!).
> **Exact Built Map Route (`ROUTES.yaml`):** **The Grave Road** (`Yesterday's Road 772 → Gate B Vigil → Obsidian Barrows 760 → Spinefall Gorge 761 → Vertebrae 773`) → **Cragholm** *[Gym 13 · Cap 74]* → **The Moor Road** (`Jawbone Ridge 780 → Hindmoor 781 → Gate B → Downflame Road 790`; side road `Dry Tide 810` to war-front) → **Gravenmoor** *[Gym 14 · Cap 78]* → **The Slag Road** (`Noonless Road 800 → Gate C Slag Mesa 801 → Smokestack Parade 811`) → **Cogsworth** *[Gym 15 · Cap 82]* → **The Drowned Road** (`Brink 832 → Hanging Stair 820 → Drownings 821`) → **Underveil** *[Gym 16 · Cap 85]*.

- **Chapter 13 — Cragholm, Ilana's Raid & Groudon *(Gym 13 Rock · Cap 74 · Bastian's live team stands)*:**
  - Emerging from Antumbra Gate B at **Vigil (`20,3`)** as fugitives, you reach **Cragholm (`21,2`)**, now swollen with Ossaria war-refugees.
  - **Bastian's Grounded Scene & Ilana's Mine Raid:** Bastian's scene (the Lift Galleries `363`) comes before Gym 13; **after the badge**, on your way out toward the Jawbone Ridge, **Ilana** (6 at `76–79`; NOT a throwaway villain!) drills beneath **Darkglass Mine (`784/785`)** to rip out the **Stone Plate**, waking **Groudon** (`:catch => false`, 3 bars at `79`). **Bastian** holds the collapsing lift-galleries with his miners while you and Bastian stop the shaft collapse *(if Reid defected in Act II, he is ordered to hold the refugee gate—watching Ilana nearly crush civilians cracks his loyalty open for Ch 17!)*.
  - **Gym 13 — Bastian (`Cap 74` · live team):** `Carbink (72), Aurorus (72), Cradily (73), Aerodactyl (74), Rhyperior (74), Gigalith (76)`.
  - **Side Road — The Dry Tide (`810`, branching off Hindmoor `781` on Ch 14's road; its trainers banded to cap 78):** Optional visit to the **Bone-Carters' Camp (`930`)** between Isenmar and Ashkaar's lines (`Bone-Carters' White Banner` quest—key to brokering a live ceasefire in Act V!).
- **Chapter 14 — Gravenmoor, Ysolde's Hospice & Giratina *(Gym 14 Ghost · Cap 78 · Ysolde's live team stands)*:**
  - Re-entering Antumbra via **Gate B (`Hindmoor 781 → Downflame Road 790`)** into **Gravenmoor (`27,18`)**, you find a quiet candlelit hospice (the built **Lantern Hospice `384`**) where **Ysolde** tends Pokémon scarred by Plate tremors.
  - **Ysolde's Grounded Scene & Giratina's Trial:** After Gym 14, past the **Barrow of the Wardens (`804`) → Barrow Sanctum (`805`) → Giratina's Reverse Depths (`806`)** off the Noonless Road, **Giratina** (`:catch => false`, 3 bars at `80`) watches over the fractured **Spooky Plate**. No villain ambush—instead, a haunting mirror trial testing whether you are fighting for Velmora or just for vengeance (on **Ruin Route**, you shatter Giratina's vigil by force!).
  - **Gym 14 — Ysolde (`Cap 78` · live team):** `Sableye (76), Spiritomb (77), Dusknoir (78), Cofagrigus (79), Gengar (79), Chandelure (81)`.
- **Chapter 15 — Cogsworth, The Crucible & ROMAN'S CLEAN DEAL *(Gym 15 Steel · Cap 82 · Magnus's live team stands)*:**
  - Exiting **Antumbra Gate C (`Slag Mesa 801 → Smokestack Parade 811`)** onto Zenith's industrial rim, **Commander Hollis** has locked down **Cogsworth (`20,15`)** while **Magnus** (kept purely a morally grey Steel Gym Leader—NOT a cartoon villain!) reluctantly allows **Dr. Solis** to anchor Orin's **Bound Jewel Crucible** using Cogsworth's **Iron Plate**.
  - **1-Off Playable POV #4 — Play as ROMAN (`Loadout 9`, Cogsworth Foundry, ~12 min):** Playing as **Roman**, you uncover **Dr. Solis** secretly wiring a lethal overdrive into Magnus's Crucible that will fry Cogsworth's lower wards—AND **Orin Vey** privately offers Roman the **Champion's seat** to enforce his new order.
  - **Action & Consequence #6 (`:ch15_roman_deal` — Roman's Clean Deal):**
    - If you **beat Roman cleanly** (never took dirty shortcuts / dishonorable choices) and **show Magnus Solis's hidden overdrive blueprint**: **Roman refuses Orin out of sheer pride** (still abrasive, never cuddly!) and **Magnus silently sabotages the Crucible's secondary relays** (paying off hugely in Ch 20's final boss!).
    - Otherwise: **Roman unapologetically backs Orin's hardline faction**, and you have to fight through a **Hollis + Magnus tag battle** at the Crucible (3 each at `81–84`) before the gym, which stays as is!
    - *Clean* (§12): you never lied (`:ch8_reids_bridge ≠ :cover`), never let a Plate go (`≠ :let_cross`), and you win this chapter's Roman fight (6 at `81–84`).
  - **Zekrom Awakens (`:catch => false`, 3 bars at `84`)** as Solis test-fires the Iron Plate core.
  - **Gym 15 — Magnus (`Cap 82` · live team):** `Ferrothorn (80), Excadrill (81), Kingambit (82), Klinklang (83), Scizor (83), Metagross (85)`.
- **Chapter 16 (Act IV Climax) — The Hanging Stair, Underveil & VEX'S FINAL STAND *(Gym 16 Dark Doubles · Cap 85 · Nyx's live team stands)*:**
  - Descending **The Hanging Stair (`820`)** into drowned Aurelia's towers at **Underveil (`16,18`)**, **Nyx** (and **Maren**, whose welcome reflects your Ch 6 Mirefen choice!) shelter your fugitives in the undercity.
  - **Vex's Rogue Final Stand (Permanently Resolved):** Realizing Orin's Crucible has no place for a street fixer once the Plates are bound, **Vex** goes rogue and raids Underveil's **Sunken Sanctuary** (the built **Drowned Cathedral of Aurel `429`**) to steal the **Dread Plate** for himself (Vex: 6 at `84–87`). You and **Nyx** corner and break Vex permanently—taking him off the board for good.
  - **Gym 16 — Nyx (`Cap 85` · live team):** `Grimmsnarl (84), Weavile (85), Absol (85), Umbreon (86), Zoroark (86), Honchkrow (88)`.
  - **The Ring:** after Vex falls, **Brann forges your Mega Ring** at 15 badges (the built `AS_FORGE_REMEMBERS` quest) — the end-of-Act-IV beat it already is.
  - **Ruin Route Act IV Divergence (Underveil Climax):** Instead of fighting Vex with Nyx, **Reid, Tessa, Mila, and Roman intercept you together on the flooded steps of Underveil**—Roman stepping out in front of the other three to buy them time!
- **18 Act IV Sidequests (Highlights):** **Octave Specialist #6 (GIFT EEVEE UNLOCKS HERE + all banked Act I–III stones work immediately!)**, **Windfall Row Heracross Return (now catchable at 12 badges!)**, **Bone-Carters' White Banner** (key to Act V ceasefire!), Darkglass Mine vault (holds the built **Fairium Z** on B1F, usable once the Ring is forged), Dockside Poaching Ring Finale (Vex's last warehouse), Open-Mat Dojo `Cap 85` Catch-Up Mentor.

---

## 8. ACT V — *"The Festival & The Jewel"* *(Chapters 17–20 · Gyms 17–18 + War + Dynamic Festival · Caps 88 → 90 → 95 → Boss 100)*

> **Exact Built Map Route (`ROUTES.yaml`):** **The Blind Road** (`Throat 852 → Blindwater 840 → Gloamwood Verge 841`) → **Gloaming (`22,17`)** *[Gym 17 · Cap 88]* → **The Truce Road** (`Gloamwood 860 → Thornwar Marches 861 → Wyrmspine 872`) → **Wyrmrest (`25,13`)** *[Gym 18 · Cap 90 → Unlocks Cap 95!]* → **Flight to Ossaria's Glass Dunes (`920–930`)** *(War Climax)* → **The Pilgrim Road** (`Dominar's Toll 892 → Pilgrim Pass 880 [17 Plate shrines + 18th blank shrine] → Sovereign's Ascent → Coronation Road 893`) → **Crownhaven (`14,9`)** *[Dynamic Festival of Champions · Cap 95 · Final Boss Lv 100]*.

- **Chapter 17 — The Blindwater, Gloaming & Ilana's Final Ambush *(Gym 17 Fairy Doubles · Cap 88 · Celestine's live team stands)*:**
  - Sailing underground through **The Blindwater (`840`)** beneath Lumen, you surface at **Gloaming**—home to one of the **two untouched outer Plates (Pixie Plate)**.
  - **Celestine's Grounded Scene (Proving the Third Way):** Inside the Great Tree, **Celestine** confirms what Saltmere's quieted Tide Stone and Juno's moss samples pointed to all along: returning the 17 Plates freely lets Velmora's miracles fade *gently* across generations instead of collapsing overnight.
  - **Ilana's Final Ambush (Reid's Personal Payoff):** **Ilana** strikes the Gloamwood to seize the Pixie Plate:
    - *Allied/Redeemed Reid:* Tag-battles Ilana beside you—answering his Ch 4 6–0 humiliation head-on.
    - *Defected Reid (Act II `:let_cross`):* Turns on Ilana mid-ambush to save your crew and break free of Orin.
    - *Bitter Solo Reid (Act II `:turn_in`):* You face Ilana with Juno/Mila while learning Reid already tore solo to Crownhaven with 18 badges.
  - **Gym 17 — Celestine (`Cap 88` · live team):** `Tinkaton (87), Alcremie (88), Mawile (88), Mimikyu (89), Togekiss (89), Sylveon (91)`.
- **Chapter 18 — Wyrmrest, Reshiram & The Battle of the Glass Dunes *(Gym 18 Dragon · Cap 90 → Unlocks Cap 95! · Sigrun's live team stands)*:**
  - **Sigrun's Grounded Scene & Gym 18 (`Cap 90` · live team):** **Sigrun** (estranged daughter of Ashkaar's War-Commander **Hrothgar**) guards the final untouched **Draco Plate** (`Flygon 90, Kommo-o 91, Dragonite 91, Haxorus 92, Dragapult 92, Salamence 94` → **unlocks Cap 95!**).
  - **1-Off Playable POV #5 — Play as TESSA (`Loadout 10`, Bone-Carters' Front, ~10 min):** Right before you fly in with Sigrun and **Reshiram**, play a tense POV as **Tessa** holding the flooded desert evacuation line (alongside Astrid & Bone-Carters if loyal, or leading the outer resistance if she split in Ch 10).
  - **The Battle of the Glass Dunes (`920–930`):** Flying in with **Sigrun & Reshiram**, Kyogre's flood-sea meets Reshiram's fire, fusing Ossaria's dunes into bottle-green glass. **Delayed Consequence:** Earning **Captain Astrid's respect** + clearing **Act IV's Bone-Carters' White Banner** unlocks **Astrid & Brann brokering a live ceasefire** and rallying both nations toward Crownhaven; otherwise you fight through a brutal two-front gauntlet.
- **Chapter 19 — The Pilgrim Pass & THE DYNAMIC FESTIVAL OF CHAMPIONS *(Crownhaven · Cap 95)*:**
  - **Sovereign's Ascent:** March past all **17 glowing Plate shrines + the 18th blank Normal shrine** on **The Pilgrim Pass (`880`)** (the built "Wayside Shrine 18 (Crown Plate)" is re-dressed as the blank shrine; the "Unfinished 19th Shrine" hosts the Eighteen Shrines Rubbing epilogue beat). **Commander Hollis** makes his final, honorable stand at the sole gap into Crownhaven—and defeated, steps aside with quiet respect: *"If you're tearing down Orin's plan, win the Festival first so Velmora sees you earned the right."*
  - **Dynamic Olympic-Style Festival Bracket (All Opponents Lv 95; Shifts Based on 200-Hour Choices!):**
    - **Round of 16:** **Juno** *(Verdance Warden)* **OR** **Captain Astrid / Maren** *(fighting under League law for outer autonomy)*.
    - **Quarterfinals:** **Mila** *(smiling pride if Frostwick held; heartbreaking clash defending Orin's relief work if Frostwick fell alone)* **OR** **Tessa** *(finally letting herself want to win; cold outer-resistance clash if you broke her trust on Reid's Bridge)*.
    - **Semifinals (Peak Rival Clash):** **Reid** *(Bitter Solo vs. Redeemed Equal)* **OR** **Roman** *(Paul-vs.-Ash all-out clash with a single quiet nod if he refused Orin's Clean Deal; ruthless ideological clash if he backed Orin)*.
    - **Grand Final:** **Champion Harlan** with his recovered **Lv 100 Zygarde Complete Forme** team!
- **Chapter 20 — The Bound Jewel Climax, 17-Plate Arceus & Endings *(Boss Lv 100 → Postgame Cap 100)*:**
  - The second Harlan falls, **Dr. Solis** slams the Crucible switches beneath the Prism Arena floor *(if you warned **Magnus** in Ch 15, Magnus quietly cuts the secondary overload relays right here, saving the crowd and weakening Orin's boss aura!)*.
  - **Climax Tag Battle:** Your highest-bond loyal rival (**Reid / Tessa / Mila / Roman**) fights beside you vs. **Dr. Solis & Final Ilana** (`98–100`) on the built **Temple-Arena of the Blessing (`490/491/495`)**.
  - **Final Human Boss — Director Orin Vey (`Lv 100` on `:PRISM_ARENA`):** Calm to the very last turn, fielding a multi-biome Velmoran ecological team (zero Silvally!).
  - **17-Plate Arceus Multi-Bar Climax → 3 Canon Endings:**
    1. ***The Open Sky* (True Canon):** Return the Jewel freely to Arceus. Velmora's extreme miracles soften gently into ordinary seasons; **Tessa's brother** reopens his 6-Ball case on Ferrow's porch as your rivals gather on Ferrow's pier.
    2. ***The Quiet Vigil* (Bittersweet Canon):** Step into Harlan's shoes alongside **Zygarde** for one final generation of grace while the seven kingdoms slowly wean off Plate power.
    3. ***The Seven Hearths* (Fractured Independence — high outer-autonomy choices):** Divide the Jewel's waning grace across seven small independent sanctuaries so no single Crown ever rules Velmora again.
- **The Singular RUIN ROUTE Finale (*"The Hollow Jewel"*):** No Festival, no crowd—Crownhaven locks under eclipse skies. You shatter **Hollis + Astrid + Juno** on the Pilgrim Pass, break **Harlan & Zygarde** on the Basilica steps, defeat a desperate alliance of **Director Orin Vey + Reid + Tessa + Mila + Roman** inside the silent Prism Arena, silence Arceus with the Hollow Jewel, and sit on the empty Coronation plinth completely alone.
- **Earned Game Overs (Multi-Step / Delayed):** Premature Crucible Ignition (letting Orin take too many Plates unopposed across Acts I–IV); Unchecked Glass Dunes Warfront Collapse; Accepting Orin's Gilded Seat.
- **Post-Game (`Cap 100`):** Dedicated lore quests to catch **Zygarde, Kyogre, Groudon, Reshiram, Zekrom, Giratina, Ogerpon**, **Type: Null / Silvally** strictly as a postgame reward, **Travelling Octave Finale (Crownhaven Gauntlet → Eevee + Eevium Z)**, **18-Gym Lv 100 Rematches**, **Battle Tower**, and **Shardfall Isles** hosting the **7 optional sister-game cameos** (*Reborn* `Shelly/Amaria/Titania/Lin` + *Desolation* `Shiv/Nova/Garret`).
- **12 Focused Pre-Festival Act V Sidequests:** Open-Mat Dojos (`Cap 85/90` Catch-Up Mentors), Octave #8 (`Gloamwood Verge`), Mothwell's Underground Lamps (`TM Quiver Dance`), Gloamwood Shifting Paths (`TM Moonblast` + `Fairy Feather`; **Gardevoirite** stays where it's built, the Looking-Glass Wood maze at 16 badges), Thornwar Border Watch (`TM Flare Blitz`), Wyrmspine Roost (`Draco Meteor` tutor), The Eighteen Shrines Rubbing (hidden epilogue beat at the 18th blank shrine), **Return to Ferrow's Landing for Tessa's Brother** (`Choice Scarf` + emotional beat), **Mina's Lucky Charm** (changes Reid's Semifinal tunnel line!), Crownhaven Final Mega/Z-Crystal Vault, The Empty Plinth lore beat, and **Harlan's Quiet Bench Conversation** with Zygarde 10% on the eve of Opening Day.

---

## 9. Named Species Rosters for New Cast (For Claude's Trainer/Balance Pass)

> Per `CLAUDE_CH2_ANALYSIS.md` §7: Gemini names the species (strictly honoring `line_floors.json` for playable POVs); Claude sets exact levels, IVs/EVs, items, and moves across Standard / Hard / Casual.

- **Tessa (`Loadout 6` Ch 2 POV · Lv 27 · 100% Act-I-legal lines · Bag `{ SUPERPOTION: 2, POTION: 2, REVIVE: 1 }`):** `Flaaffy`, `Swadloon`, `Velmoran Goldeen (GOLDEEN_1)`, `Herdier`. *(Post-Gym 1 Road Check at 26–28: `Flaaffy`, `Swadloon`, `Herdier`. Late-game Festival 6: `Ampharos`, `Leavanny`, `Velmoran Seaking`, `Stoutland`, `Alcremie`, `Corviknight`.)*
- **Reid (Friendly rival who's slipping):** Ch 1 Pier (1): `Litleo`; `Shinx` and `Buizel` join by Ch 2 (all floor 0). Ch 2 Briarwick Gate (4 at 25–27): adds `Mudbray` (floor 0). Act II POV `Loadout 7` (5): `Pyroar`, `Luxio/Luxray`, `Floatzel`, `Mudsdale`, `Rockruff/Lycanroc`. Late-game Festival 6: `Pyroar`, `Luxray`, `Floatzel`, `Mudsdale`, `Lycanroc-Dusk`, `Gogoat` (or Mega Manectric/Houndoom).
- **Mila (Storm waystation ranger):** Ch 3 Multi-Battle: `Snom`, `Deerling`, `Mudbray`. Act III POV `Loadout 8` (5): `Frosmoth`, `Sawsbuck-Winter`, `Mudsdale`, `Braviary`, `Beartic` (Braviary, floor 4, replaces Talonflame: the Fletchling line opens at 12 seals). Late-game Festival 6: adds `Lapras`.
- **Roman (Act II Wall at `Lv 45–47`, 6 Pokémon):** `Weavile` (the regular form: the Velmoran Sneasel line opens at 16), `Electivire`, `Gliscor`, `Drapion`, `Magmortar`, `Bisharp` → evolves ace to `Kingambit` (and `Tyranitar` in Act V).
- **Vex (Ch 2 Tessa POV solo ambush at `27–29`, loss allowed):** `Liepard`, `Krokorok`, `Ariados`. Ch 4 Lumen Tag (`39–41`, 4): adds `Skuntank`. Act IV Underveil Final Stand (6): `Liepard`, `Krookodile`, `Ariados`, `Drapion`, `Honchkrow`, `Obstagoon`.
- **Ilana (Never battles before Ch 4! Tag at `41–43`, 4):** `Kirlia/Gardevoir`, `Milotic`, `Togetic`, `Gabite`. Act IV–V (6): `Gardevoir`, `Milotic`, `Togekiss`, `Hatterene`, `Garchomp`, `Mega Lucario`.
- **Commander Hollis (Act III–V, 6):** `Braviary`, `Arcanine`, `Magnezone`, `Empoleon`, `Aggron`, `Mega Metagross` (or `Aegislash`).
- **Dr. Solis (Act III–V, 6):** `Porygon-Z`, `Beheeyem`, `Klinklang`, `Vikavolt`, `Reuniclus`, `Archaludon`.
- **Director Orin Vey (Ch 20 Final Human Boss `Lv 100`, Multi-Biome Velmora Team — ZERO Silvally!):** `Torterra`, `Volcarona`, `Milotic`, `Tyranitar`, `Baxcalibur`, `Mega Gardevoir`.

---

## 10. Gemini's Maps Queue (ids confirmed by Claude, Rev 2.1)

Every id below is free in `design/maps.json`, the specs, the built maps and every warp (checked 2026-12-15). Add each
to `design/maps.json` with its `segment`, so `validate_encounters` rates its wilds.

| Map | Id | Segment | Status & Exact Wired Coordinates | Story / Layout Checklist |
|---|---|---|---|---|
| **Saltmere Tidal Sea-Cave 1F** | `149` (`36×32`, TS 57) | `0` | **BUILT & WIRED** (`146 [53..54, 60]` ↔ `149 [17..18, 29..30]`, benches `146 [45, 60]` & `[72, 60]`) | `146` benches call `pf_tide_wait`; sea-cave mouth checks `pf_tide_low?`; dockworkers' standoff `(17, 20)`; back grotto quieted **Tide Stone** `(18, 5)`; stairs down `(6, 13)` → `155` |
| **Saltmere Sea-Cave - Deep Pool** | `155` (`28×26`, TS 57) | `0` | **BUILT & WIRED** (`149 [6, 13]` ↔ `155 [14, 3..4]`) | Encircling wet catwalks + glowing reef islet `(14, 14)` for the 2-bar `Kingler` (`#11`) + `Scope Lens` `(4, 21)` + `Rare Candy` `(23, 21)` |
| **Tessa's Woodland Shrine** | `529` (`36×30`, TS 53) | `1` | **BUILT & WIRED** (`524 [12, 6]` ↔ `529 [17..18, 28..29]`) | Moss-stone shrine `(18, 7)`, resonance cages `(14, 8)` & `(21, 8)`, dropped ledger crate `(23, 10)`, 2 patrol loops `(8, 19)` & `(27, 17)` with west/east hiding alcoves `(5, 19)` & `(30, 17)` |
| **Frostwick Storm Waystation** | `569` (`22×16`, TS 34) | `2` | **BUILT & WIRED** (`570 [40, 34]` Hearth Lodge Door ↔ `569 [10..11, 13..14]`) | Mila's grandmother `(11, 7)`, hearth table & sofa/sled-pack bench `(8, 8)` (`#14`), travellers' bunks, Hoar Road trail chart `(13, 4)` |
| **The Ironway Ore-Bridge** | `635` (`48×30`, TS 60) | `7` | **BUILT & WIRED** (`602 [109, 29..30]` ↔ `635 [0, 13..17]` AND `635 [47, 13..17]` ↔ `661 [0, 28..32]`) | Direct road link (zero existing warps moved!); long iron viaduct over Leach Gorge; mid-bridge 3-way choice `(24, 15)`; Tessa's NW treeline perch `(7, 10)`; Quarry Signal Box `(41, 11)` |
| **Airship Windcutter - Deck** | `733` (`34×22`, TS 51) | `10` | **BUILT** (scripted arrival `(11, 11)` → Solis `(22, 11)`; aft hatch `(15, 10)` → `730`) | Open mid-air deck with transparent sky border (`L0=0`) for `pano_skyreach_clouds` (bind `733 => "pano_skyreach_clouds"` in `037_ParallaxPanoramas.rb`) |

> **Also completed & compiled:** `design/maps.json` registered for all 6 IDs with exact `segment` values (`0, 0, 1, 2, 7, 10`) and matching field names, and **The Pilgrim Pass (`880`)** Shrine 18 re-dressed to the Blank Normal Stone (`mapgen/specs/880_the_pilgrim_pass.yaml` + `Map880.rxdata`). All 12 touched maps passed `build.py` `walk_check` with **0 warnings** and full visual PNG inspection!

## 11. Questions for Claude (Acts II–V & Rev 2 Final Lock Audit) — **answered** in `CLAUDE_REV2_ANALYSIS.md` and folded into Rev 2.1 (§0, §10, §12)

1. **Rev 2 Act I & 17-Plate Table:** Does making Saltmere's **Tide Stone** a quieted 40-year-old Splash Plate relay (keeping Ebbmouth = Splash Plate and Saltmere/Normal = blank 18th shrine) cleanly solve both **Hero's Goal (Third Way)** and **17-Plate 1:1 clarity**? Any remaining Act I snags?
2. **Acts II–V Map/Route Fit (`ROUTES.yaml`):** Do all Act II–V stops (including **Juno's Act II Wormwood Lea cameo**, **Mila's Split Road on Hoarwood/Lake Rime**, **Antumbra Gates A/B/C in Acts III–IV**, **The Dry Tide `810`**, and **The Blindwater `840` → Pilgrim Pass `880`**) fit the built/planned map connections cleanly, or are any additional connector maps needed beyond the 4 above?
3. **POV Loadouts 6–10 (`028_Interludes.rb`):** Any mechanical snags with our 5 planned 1-off POVs (`#1 Tessa Ch 2`, `#2 Reid Ch 7`, `#3 Mila Ch 11`, `#4 Roman Ch 15`, `#5 Tessa Ch 18`)?
4. **4-Lieutenant Core & Ruin Route Tracking:** Does keeping **Ilana / Vex / Hollis / Solis** across Acts I–V + locking the **single Ruin Route Point of No Return at Ch 12 Lucent** keep flag/branch complexity clean for `story_*.py` and `run_chain.sh`?
5. **Confirm the 4 Free Map IDs (`148/149`, `529`, `530`, `635`):** Once you confirm (or adjust) those IDs, Gemini will start building the 4 maps + portraits/overworlds for **Orin, Reid, Tessa, Mila, Roman, Ilana, Vex, Hollis, Solis**!

---

## 12. Rev 2.1 Definitions (Claude) — what the story needs before it can be scripted

Already built and tested (`tools/harness/run_break_guards.rb`, 49/49): the tide (`plugins/Prismfall Core/051_Tide.rb`)
and every tally in 12.2–12.5 (`052_RebootTallies.rb`, which reads the choice keys below). Gym 2's Bug Catcher Hollis is
now Bug Catcher **Hamish**, so Commander Hollis has the name to himself.

### 12.1 Every choice key
One key per choice, values as listed. The tallies below read only these keys, never how a battle went, so any branch
can be replayed from a chapter save.

| Key | Ch | Values |
|---|---|---|
| `:ch1_tide_stone` | 1 | `:turned_in` / `:deal` |
| `:tessa_ch2` | 2 (POV) | `:ambush` / `:ledger` |
| `:ch4_lumen_split` | 4 | `:hold_square` / `:rush_vault` |
| `:ch6_mirefen_strike` | 6 | `:strike` (Maren) / `:convoy` (Zenith) / `:third_road` (the filter towers done; Corvin mediates) |
| `:ch8_reids_bridge` | 8 | `:turn_in` / `:cover` / `:let_cross` |
| `:ch9_siege` | 9 | `:vault` / `:gates` |
| `:ch10_standoff` | 10 | `:astrid` / `:hollis` / `:mediate` |
| `:ch10_mila_split` | 10 | `:reid_returns` (set automatically on `:cover`) / `:save_frostwick` / `:stop_solis` |
| `:ch12_ruin_ponr` | 12 | `:canon` / `:ruin` (WARNING box first) |
| `:ch15_roman_deal` | 15 | `:clean` / `:backs_orin` (computed, §12.3) |
| `:ch18_front` | 18 | `:hold_line` / `:push_through` |
| `:ch20_seat` | 20 | `:refuse` / `:accept` |

Choices made in a playable section are named after its character: `:reid_ch7_*`, `:mila_ch11_*`, `:roman_ch15_*`,
`:tessa_ch18_*`.

### 12.2 The Plates ledger (Premature Crucible Ignition)

| Lost in Acts I–IV | Plates |
|---|---|
| **Always** (5) | Zap (Ch 4), Insect (Ch 9, under the Mandate), Earth (Act III), Mind (Ch 12), Iron (Ch 15) |
| **On a choice** (5) | Splash on `:turned_in`; Toxic unless `:third_road`; Fist on `:let_cross`; Meadow on `:gates`; Icicle on `:save_frostwick` |
| **Never before Act V** | Flame, Sky (Mila breaks the relay whatever the fight's result), Stone, Spooky, Dread, Pixie, Draco |

- **The check:** at the end of Ch 16. **Eight or more lost** (three of the five choice losses) is the Premature
  Crucible Ignition Game Over.
- **The warning:** each of the five choices shows a `WARNING:` box when the ledger already stands at seven.
- **On the Ruin Route** you hold the Plates yourself, and the ledger doesn't apply.

### 12.3 Roman's Clean Deal
`:clean` = you never lied (`:ch8_reids_bridge ≠ :cover`), never let a Plate go (`≠ :let_cross`), **and** you beat
Roman in Ch 15. Otherwise `:backs_orin`, and the Hollis + Magnus tag battle at the Crucible (3 each at 81–84) comes
first.

### 12.4 Astrid's respect (the Ch 18 ceasefire)
Earned when `:ch10_standoff ≠ :hollis` **and** the Bone-Carters' White Banner quest (the Dry Tide, Act IV) is done
before Ch 18. With it, Astrid and Brann broker the ceasefire. Without it, the two-front gauntlet:
- `:ch18_front = :push_through` without the ceasefire is the **Warfront Collapse** Game Over, with a `WARNING:` box
  first;
- `:hold_line` is the hard way through.

### 12.5 Outer autonomy (the Seven Hearths ending) and Tessa's split
- **Outer autonomy** counts each of these: `:ch1_tide_stone = :deal`, `:ch6_mirefen_strike = :strike`,
  `:ch10_standoff = :astrid`, and `:ch10_mila_split` = `:save_frostwick` or `:reid_returns`. **Three or more** opens
  *The Seven Hearths*.
- **Tessa splits** at the Ch 10 standoff on `:ch8_reids_bridge = :cover`, or when you backed Crownhaven both earlier
  times (`:turned_in` **and** `:convoy`).
- **Accepting Orin's Gilded Seat** (`:ch20_seat = :accept`) is the third earned Game Over, with a `WARNING:` box first.

### 12.6 The Ruin Route, Chapters 13–16
You still fight every gym: badges keep your level cap and your Pokémon obeying. The legendaries are still bosses you
can't catch. The built Ruin Route pieces carry over: maps 960–979, `story_ruin.py` and `038_RuinGauntlets.rb`.
- **Ch 13:** you drill Darkglass Mine for the Stone Plate yourself. Ilana (6 at 76–79) and Bastian's miners try to stop
  you. Groudon wakes because of you.
- **Ch 14:** Ysolde shuts the Lantern Hospice to you. You break Giratina's vigil by force and take the Spooky Plate.
  Juno comes from Verdance to stop you (6 at 77–80).
- **Ch 15:** you tear the Iron Plate out of the Crucible before Solis can anchor it. Hollis and Roman lock Cogsworth
  down against you (a tag battle, 3 each at 81–84). Roman's playable section becomes Roman watching you do it; he
  decides to stand against you.
- **Ch 16:** as drafted. Reid, Tessa, Mila and Roman intercept you on Underveil's flooded steps, two at a time
  (84–87).

### 12.7 The Travelling Octave: eight specialists, one per kingdom

| # | Ch | Where | Specialist | Notes |
|---|---|---|---|---|
| 1 | 1 | Pell Playhouse backstage (153), Elowen | Leafeon | The calm Mimikyu; the first stone banked |
| 2 | 5 | The Temple of the Noon Sun (606), Ossaria | Espeon | |
| 3 | 7 | Lake Sallow (641), Ashkaar | Flareon | |
| 4 | 10 | Rimeholt, Isenmar | Vaporeon | |
| 5 | 11 | Skyreach, Zenith | Jolteon | |
| 6 | 14 | Gravenmoor, Antumbra | Glaceon | **The Eevee is gifted here**, and every banked stone works at once |
| 7 | 16 | Underveil, Nadir | Umbreon | |
| 8 | 17 | The Gloamwood Verge (841) | Sylveon | The Crownhaven gauntlet (postgame) still awards the Eevee and the Eevium Z |

### 12.8 Levels for every new fight
All levels are Standard. Hard is +1 with the same team; Casual is −2 with one Pokémon fewer. Partners don't change.
In Act I, bars go only on a single boss Pokémon.

| Ch | Fight | Size | Levels |
|---|---|---|---|
| 1 | Reid on the pier | 1 | 5 |
| 1 | Juno J0 (Windfall Row, optional) | 2 | 7–9 |
| 1 | Sea-cave crew and surveyors | 2–3 each | 19–22 |
| 1 | Tessa's road check (optional) | 3 | 26–28 |
| 2 | Reid at Briarwick's gate | 4 | 25–27 |
| 2 | Vex against Tessa (POV) | 3 | 27–29 |
| 3 | The ridge double (Mila as partner) | wild 2 | 30–32 |
| 4 | Ilana + Vex (you + Rook at 38–40) | 4 + 4 | 41–43 / 39–41 |
| 5 | Roman's wall | 6 | 45–47 |
| 6 | Juno J1 (Wormwood Lea) | 5 | 43–45 |
| 6 | Vex at Mirefen | 5 | 46–49 |
| 7 | Daro's radicals (Reid's POV) | 3 | 47–50 |
| 7 | Daro | 5 | 50–53 |
| 9 | Hollis / Roman (the siege, two fronts) | 6 / 6 | 57–60 / 58–60 |
| 10 | Tessa, if she splits | 6 | 59–61 |
| 10 | Kyogre | boss, 3 bars | 65 |
| 11 | Solis on the airship deck | 6 | 65–68 |
| 11 | Vex against Mila (POV) | 5 | 64–67 |
| 13 | Ilana | 6 | 76–79 |
| 13 | Groudon | boss, 3 bars | 79 |
| 14 | Giratina | boss, 3 bars | 80 |
| 15 | Roman | 6 | 81–84 |
| 15 | Hollis | 6 | 80–83 |
| 15 | Hollis + Magnus tag (`:backs_orin`) | 3 + 3 | 81–84 |
| 15 | Zekrom | boss, 3 bars | 84 |
| 16 | Vex's final stand | 6 | 84–87 |
| 17 | Ilana (Reid as partner, 86–88) | 6 | 87–90, 2 bars on her ace |
| 19 | Hollis at the Ascent | 6 | 93–96 |
| 19 | The Festival bracket | 6 | 95 |
| 19 | Harlan | 6 | 100 (as the live Champion) |
| 20 | Solis + Ilana | 6 + 6 | 98–100 |
| 20 | Orin | 6 (one Mega) | 100 |

### 12.9 Playable sections (Loadouts 6–10)

| # | Who, Ch | Starts | Level | Kit |
|---|---|---|---|---|
| 6 | Tessa, 2 | The Loomhouse (130), first entry | 27 | `{SUPERPOTION 2, POTION 2, REVIVE 1}` |
| 7 | Reid, 7 | The Ashmarch, after Gym 7 | 49 | `{SUPERPOTION 3, HYPERPOTION 1, REVIVE 1}` |
| 8 | Mila, 11 | Skyreach gym, first entry | 64 | `{HYPERPOTION 3, FULLHEAL 1, REVIVE 1}` |
| 9 | Roman, 15 | The foundry, after his fight | 79 | `{HYPERPOTION 3, MAXPOTION 1, REVIVE 2}` |
| 10 | Tessa, 18 | The evacuation line, before the flight in | 87 | `{MAXPOTION 2, FULLRESTORE 1, REVIVE 2}` |

Every fight inside a playable section can be lost without a Game Over. Money and badges stay the player's.

