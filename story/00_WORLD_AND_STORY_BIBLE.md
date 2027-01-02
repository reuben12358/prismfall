# POKÉMON PRISMFALL — Canonical World & Story Bible

> **Status: SINGLE LIVING CANON (2026-12-29).** Replaces the legacy world/lore sections of `story/00_OVERVIEW.md`,
> `story/01_WORLD_LORE.md`, and `story/02_FACTIONS.md` (now archived with banners). Read beside **`CANON.md`** (ground
> truth) and **`design/V8_SPEC.md`** (the single code-verified v8 specification; checked by `tools/audit/v8_spec.py`).
> - **Built today:** Story Reboot Rev 2.1 (`story/50`–`70_REBOOT_SCRIPT_*.md`, `mapgen/layouts/story_reboot_ch1..20.py`,
>   Core `052/053/079/082–085/099/100`, Field Effects `150`, Bosses `122/134/137`).
> - **Story that ships:** **v8 *The Living Jewel*** — locked in **`design/V8_SPEC.md`** (`gemini_recommends/REVIEW.md` is
>   historical changelog only). Where prose and live code disagree on what is built today, live code wins.

---

## 1. World Soul & Premise (*The Living Jewel*)

1. **100% Pokémon-Native World Law:** Velmora runs strictly through Pokémon, Moves, Battle Fields, Type Plates,
   Mega Evolution, Z-Crystals (*Choir Glass*), and Pokédex ecology/myth. **Zero** Earth firearms, rifles, bullets,
   harpoon guns, mundane explosives, or Chosen-One bloodlines/scanners exist anywhere in this world.
2. **Arceus & The Living Jewel (Canonical One-Sentence Thesis):**
   *Arceus gave Velmora the Jewel, and through The Eighteen it tests whether Velmora can hold what it was given.*
   - **Seventeen Plates, Eighteen Types:** Seventeen Type Plates anchor regional Imprints across Velmora; the
     eighteenth type needs no Plate because **Normal is Arceus's own** (spoken at the Altar before the Tide:
     *"Seventeen Plates. The eighteenth type never needed one: Normal is Arceus's own."*).
   - **Battle Fields Are Literal Geography:** Each Plate saturates its surrounding landscape with its elemental Imprint.
     Standing on Cindervault's volcanic floor, Saltmere's Grand Stage, or Lake Rime changes combat because the land
     itself is charged. Terrains and Seeds are temporary/condensed micro-Imprints.
3. **The Live Clocks (Built Game & v8):**
   - **Calendar:** **AF** = *After the Fall* (300 years since the Prismfall scattered the Plates and founded the seven
     kingdoms and neutral Crownhaven). The story takes place in **AF 300**.
   - **40 Years Ago — The Tide Stone Drift:** Velmora's natural Plate balance began thinning; outer towns felt shorter
     seasons, erratic tides, and harder winters.
   - **12 Years Ago — The Bleed & Orin's Crucible:** Twelve years before the player's ferry docks, **Director Orin
     Vey** launched his Plate-extraction **Crucible** program under the **Directorate**, tapping regional Plates to
     stabilize core power grids and winter clinics. Drawing on the Plates accelerated **the Bleed** — overlapping
     Imprint distortions that drive wild Pokémon into crystalline rages and fray the edges of outer towns and Antumbra.
     *(Commander Hollis's own "ten years" refers strictly to his personal decade in the coat.)*
4. **Who You Are:** You step off the *Dovetail* at Ferrow's Landing as an **ordinary circuit rookie** entering
   Velmora's 18-Warden circuit toward the decennial **Festival of Champions** — no secret heritage, no scanner reading,
   no prophecy, no hardcoded age. Everything you become is earned strictly by what you do on the road.
5. **Choir Glass (Z-Crystals) & Keystone Rings:** Slivers of Crownhaven glass sung over by the Prism Choir and steeped
   in regional Imprints; a Warden's Keystone Ring awakens both Mega Stones and Choir Glass.

---

## 2. Geography v2 — Seven Kingdoms & Neutral Crownhaven

> Authoritative map layout: `design/WORLD_MAP.md`, `design/GEOGRAPHY_V2_STORY_FIXES.md`, `design/PLACE_NAMES.md`, and
> `tools/worldmap/world_data.py`. Roads carry local geographical names (never "Route N").

| Kingdom | Position | Borders (Touch ONLY via Borderlands) | Cities / Gyms / Landmarks |
| :--- | :--- | :--- | :--- |
| **Elowen** (*The Evergreen Crown*) | **Center**, from SW coast to SE Gloamwood | Touches **every** kingdom; ringed around Crownhaven by the Crown Road (*Wallshadow Row, Candle Down, the Highwold, Kingsmead*) | **Ferrow's Landing** (start, Tidewatch Station), **Saltmere** (G1), **Briarwick** (G2), **Verdance** (G9), **Gloaming** (G17); **Prism Falls (681)** on the Root Road |
| **Crownhaven** (*Neutral Capital*) | **Heart of Elowen**, inside the Crownwall | Elowen only (via Pilgrim Pass → Sovereign's Ascent / Coronation Road) | Basilica, Concordance Spire, **Prism Arena & Altar Stage (491)**, Lower Crownhaven |
| **Isenmar** (*The Frozen Sea*) | **West & NW coast** | Elowen (*Rimewood, Hoarwood, Icefall Locks*), Ossaria (*Mast Glacier*). **Never touches Ashkaar or Zenith/Nadir.** | **Ebbmouth** (G3), **Rimeholt** (G10, Lake Rime / Kyogre Ice Vault), **Frostwick** (Hoarwood pass), **Skaldfast** (war fortress), **Anchorhold** (airship moorings) |
| **Zenith** (*The City Above*) | **South plateau** | **Elowen only** (*the 612 rail Mainline, Arc-Lamp Mile, Wired Wood, Slag Mesa*) | **Lumen City** (G4, Act I climax), **Skyreach** (G11, Gale Post airships), **Cogsworth** (G15, Strade Works) |
| **Nadir** (*The City Below*) | **Directly beneath Zenith**, same footprint | Zenith vertically (*Hanging Stair, Drownings*), Elowen (*Rootdeep, Blindwater, Gutterfall*) | **Mirefen** (G6, Corvin's Infirmary & Quiet Ward), **Ironreach** (G8, mines & pit), **Underveil** (G16, drowned Aurelia on the south coast) |
| **Ossaria** (*The Bone Sands*) | **North** desert & canyon coast | Isenmar (*Mast Glacier*), Elowen (*Brass Dunes, Leach Canyons*), Ashkaar (*Cinderglass Barrens*), Antumbra (*Gate B, Grave Glass at Vigil*) | **Duneholt** (G5, Sandglass Palace, Groudon beneath), **Cragholm** (G13, canyon shelter), **The Glass Dunes (926)** (western war front where Kyogre's flood meets Reshiram's fire) |
| **Ashkaar** (*The Dragonfire Dominion*) | **East** volcanic highlands | Ossaria (*Cinderglass Barrens, Glasswake*), Elowen (*Lake Sallow, Ironway, Thornwar Marches*). **Never touches Isenmar or Zenith/Nadir.** | **Cindervault** (G7, Cinderhorn caldera), **Wyrmrest Citadel** (G18, Reshiram's rift), **Cinder Cape Warfort (927)** |
| **Antumbra** (*Kingdom Behind the Glass*) | **Mirrored reverse realm** (inset) | Three Glass Gates: **Gate A** Mirror Mere (Elowen NW), **Gate B** Grave Glass (Vigil, Ossaria), **Gate C** Slagglass (Slag Mesa, Zenith/Elowen) | **Lucent** (G12, Palace of Glass, Veiled Throne `349`), **Gravenmoor** (G14, Hollow Cathedral, Ilana's home town); **Giratina** holds the reverse seam |

### The 18 Accord Wardens & Canonical Progression (`plugins/Prismfall Core/001_Config.rb`)

| Act | Gym | Warden | City | Type | Field | Format | Level Cap |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| **I** | 1 | **Dorian Pell** | Saltmere | Normal | `GRAND_STAGE` | Singles | **25** |
| **I** | 2 | **Tamsin Loom** | Briarwick | Bug | `SILKWOOD` | Doubles | **30** |
| **I** | 3 | **Marisol Reyes** | Ebbmouth | Water | `WATER_SURFACE` | Singles | **35** |
| **I** | 4 | **Rook Calder** | Lumen City | Electric | `NEON_GRID` | Singles | **40** |
| **II** | 5 | **Sahar Ostrand** | Duneholt | Ground | `DESERT` | Singles | **44** |
| **II** | 6 | **Corvin Mott** | Mirefen | Poison | `CORROSIVE_MIRE` | Doubles | **48** |
| **II** | 7 | **Brann Holloway** | Cindervault | Fire | `VOLCANIC` | Singles | **52** |
| **II** | 8 | **Kaito Ren** | Ironreach | Fighting | `COLOSSEUM` | Singles | **55** |
| **III** | 9 | **Juno Hale** | Verdance | Grass | `FLOWER_GARDEN` | Singles | **59** |
| **III** | 10 | **Anja Sorrel** | Rimeholt | Ice | `FROZEN_LAKE` | Singles | **63** |
| **III** | 11 | **Odessa Gale** | Skyreach | Flying | `STORMFRONT` | Doubles | **67** |
| **III** | 12 | **Ilsa Marr** | Lucent | Psychic | `MINDSCAPE` | Singles | **70** |
| **IV** | 13 | **Bastian Ore** | Cragholm | Rock | `CRYSTAL_CAVERN` | Singles | **74** |
| **IV** | 14 | **Ysolde Ashgrave** | Gravenmoor | Ghost | `HOLLOW_CATHEDRAL` | Singles | **78** |
| **IV** | 15 | **Magnus Strade** | Cogsworth | Steel | `FACTORY` | Singles | **82** |
| **IV** | 16 | **Nyx Calloway** | Underveil | Dark | `NEW_MOON` | Doubles | **85** |
| **V** | 17 | **Celestine Aubade** | Gloaming | Fairy | `FAIRY_TALE` | Doubles | **88** |
| **V** | 18 | **Sigrun Ashfall** | Wyrmrest | Dragon | `DRAGONS_DEN` | Singles | **90** |
| **V** | — | **Festival of Champions** | Crownhaven | Dynamic (`082`) | Prism Arena | Singles | **95** |
| **V / PG** | — | **Finale & Glass Horizon** | Altar Stage / Outer | Multi | Altar Floor / Mixed | Mixed | **100** |

*Act level caps end on multiples of 5 (`40 / 55 / 70 / 85 / 90`, Festival `95`, Champion/Post-game `100`).*

---

## 3. Active Factions & Regional Powers

| Power | Leadership & Faces | What They Want & How They Act |
| :--- | :--- | :--- |
| **The Directorate** | **Director Orin Vey**, **Dr. Solis** (lead scientist, female), **Ilana** (fixer), **Vex** (rogue/shadow fixer), **Commander Hollis** (enforcement) | Believes Velmora's outer towns cannot survive the thinning Plates on their own. Extracts Plate output into **the Crucible** to guarantee permanent warmth and order — even at the cost of outer autonomy, forced seizures, and draining Antumbra's seam. |
| **The Accord & Wardens** | **Champion Harlan** (with **Zygarde**) & the 18 Wardens | Neutral stewards sworn to keep the Plates out of royal and corporate hands. Fractured by Act III over whether to resist Orin's emergency mandates or broker survival deals. |
| **The Outer Coalitions** | **Nadir** (Mirefen/Ironreach), **Verdance** (Juno's people), **Frostwick** (Gran & Mila's sled-pack), **Saltmere** dockworkers | Working towns paying the real bill of Plate extraction. If you stood with them across Acts I–III, they **turn out** in Ch16 to hold Orin's Crucible down. |
| **The Bone-Carters** | **Captain Astrid** & border riders | Fierce independent border defense along Isenmar/Ossaria; caught between Hollis's mandates and the Isenmar–Ashkaar war front. |
| **The Veiled Synod** | **Archseer Imre Dask**, Synod Lantern-Priests, Ward Bell-Ringers | Active Antumbra governing council guarding the reverse realm, its mirrors, and the three Glass Gates (`01_WORLD_LORE` regional lore preserved; explicitly active per `PF-12`). |
| **The Warring Crowns** | **Isenmar** (*Flood-Marshal Yrsa*, Thane Sorrel) vs. **Ashkaar** (*Ember-Marshal Kael*, Dominar Hrothgar) | Drawn into a brutal land war across Ossaria's neutral western sands after Lake Rime's glacier shears in Ch10, culminating in the Glass Dunes (`926`). |

---

## 4. Core Cast, Voice Signatures & Sparing Profanity Standard

### Voice Craft Law (`PF-56`, `PF-57`)
- **Box Limit:** Strictly **`<= 95` rendered characters** (counting `\PN` as 12 chars) and **`<= 2` lines** (`tools/audit/line_length.py`; fits cleanly in 2 rows with the dedicated name plate and Power Green Narrow font shipped in `72ea5964` / `PF-71`).
- **Blind-Attribution Rule:** Cover the speaker name on any twenty late-chapter lines; you must still tell Tessa, Reid,
  Mila, Roman, Juno, Ilana, Solis, Orin, and Harlan apart. Avoid theme-word crutches (*lamp, road, promise, sky, light,
  weight, hold, carry*) and overuse of em-dashes (`—`).
- **Natural Flow Over Turn-Taking Punchlines (Reuben, 2027-01-01 — LOCKED):** Dialogue must flow like real people talking inside their own temperament, rhythm, and stakes — **never** characters taking turns tossing setup-and-zinger jabs, sitcom comebacks, or hero-shooter quip tennis. Every line must genuinely fit the speaker's personality: warm, plainspoken, clipped, anxious, blunt, or theatrical only when that specific character actually thinks and talks that way.
- **Narration Rule:** Zero spoken narration boxes telling the player what they feel or did (`WARNING:` mechanical
  alerts only). Show emotion through action, staging, and other people's reactions.

### Sparing, Character-Grounded Profanity Law (Reuben, 2026-12-27)
Characters live in a continent on the edge of war, betrayal, and ecological collapse — not a sanitized Saturday-morning
cartoon. Earned, sparing profanity heightens emotional shock, fury, and grief **precisely because it is rare**.
- **Scarcity & Organic-Voice Law:** Roughly **15–22 earned drops** across the entire 20-chapter game + Ruin route + boss breaks. Zero ambient throwaway swearing, and **never run find-and-replace "profanity passes"** that drop swears into generic thesis sentences — write sharp language organically inside character-specific voice rewrites (`FEEDBACK_V2` §2.7).
- **Peak Ceiling:** Standard sharp tier is `hell / damn / crap / ass / bastard / bullshit / shit`. Reserve at most
  **1–2 heavier drops** across the whole game strictly for catastrophic betrayal or Ruin-route shattering moments.
- **Voice Stratification:**

| Tier | Characters | Voice Signature & Swearing Rule |
| :--- | :--- | :--- |
| **Tier 0 — Never Swears** | **Orin Vey**, **Celestine**, **Ilsa**, **Ysolde**, **Gran**, **Prof. Larch**, **Juno** *(outside extreme Ruin shock)* | Composed, formal, poetic, or maternal. Keeping them spotless makes the room freeze if someone else cracks — or makes Orin's icy politeness scarier than shouting. |
| **Tier 1 — Clinical / Controlled (1 Slip Max)** | **Dr. Solis**, **Ilana**, **Harlan**, **Hollis**, **Roman**, **Brann** | Clipped, analytical, weary, or icy. Swear almost never (`damn`, `hell`, `bastard`, `bullshit`); when Solis mutters *"Damn it"* as Magnus kills her bypass, or Ilana whispers *"shit"* reading the Gravenmoor draw schedule, the mask visibly fractures. |
| **Tier 2 — Blunt / Hot-Blooded (Earned Peaks)** | **Tessa**, **Reid**, **Vex**, **Astrid**, **Rook**, **Mila** *(rare — hits harder when Frostwick burns)* | Earthy, kinetic, street-level, or soldier-blunt. Tessa snaps hard when lied to (`Ch8/10`); Reid panics aloud when roofs fall; Vex needles with amused venom; Astrid talks like a frontline captain; Mila stays warm until someone threatens her home. |

### Living Cast Anchors
- **Tessa:** Sharp-tongued, loyal, keeps score of broken promises; splits with Astrid if you cover Reid's theft or hand both Saltmere and Mirefen to the Directorate.
- **Reid:** Fast, reckless, warm-hearted, runs toward trouble and hates owing people; leaves on all three Ch8 bridge choices, returns on `:cover` (holding Hoarwood pass for an hour) or walks out on Ilana under Cragholm in Ch13.
- **Mila:** Steadfast, grounded in Frostwick and Gran's waystation stove; warm until pushed to the wall, carries the Ch10 Frostwick split and Ch11 broadcast.
- **Roman:** Cold tactician, impatient with speeches (*"Bring six real Pokémon"*), respects results over sentiment; drives the Ch15 Cogsworth deal and Route II's sharp counterweight.
- **Juno:** Verdance's young Warden (Gym 9); earnest, stubborn beneath her gentle manners; fights with Wellspring Ogerpon in her desperate Ruin last stand.
- **Orin Vey:** Never raises his voice; truly believes his Crucible is the only answer to cold winters and dead tides. Fights once in Ch20 (Lv 100). **[PAPER — Ch 14 & Hidden Truths Scriptbook]** His 40-year Saltmere Tide Stone secret surfaces in Ch6, Ch12, Ch17, and Ch20 *(built today: only Ch1's log stamp says the Tide Stone went quiet forty years ago — nobody yet says why or who; see `design/V8_SPEC.md` §5)*.
- **Ilana:** Orin's fixer — **born in Gravenmoor** *(built in Ch6 & Ch8)*; **[PAPER]** knows Crownhaven's standing Gate-blast order *(not yet spoken on screen; queued in the Ch 14 & Hidden Truths Scriptbook)* and works inside the Directorate so it is never carried out. Wrong about the Crucible in Ch8 *(built)*; turns at Prism Falls in Ch9 on Route III *(paper)*.
- **Dr. Solis (female):** Clinical Plate researcher; fascinated by resonance above politics. **[PAPER — Step 4]** Walks beside the **Ruin** player from Ch15 when a Plate answers your bare hand instead of her Crucible; leaves you on the pier in `4A`, fights you for the Plates in `4B`. *(Built today: last seen at Lake Rime on Ruin; `REVIEW 76.1`.)*
- **Vex:** Chaotic shadow fixer offering five incremental Ruin bargains (`079_TippingPoint.rb`); breaks when Ruin goes beyond his fun.
- **Champion Harlan:** Weathered Champion paired with **Zygarde**; weary of holding the realm together, dropped from Route III's Ch20 (`design/V8_SPEC.md` §2), stands at the Coronation gate (`495`) on Route IV as a Champion stopping a thief.

---

## 5. Story Architecture: One Shared Road, Four Routes, Nine Endings

> **Quotes `design/V8_SPEC.md` (single code-verified v8 spec, checked by `tools/audit/v8_spec.py`).** Percentages below are exact **combinatorial reachability bounds** across all **51,030** surviving new-save histories (`tools/audit/endings_reach.py`), NOT player distributions — for in-character player shares see `tools/audit/endings_reach.py --player` (`88–95%` land on their own ending).

### Hidden Moral Engine (`085_WhoYouBecome.rb`, `052_RebootTallies.rb`, `079_TippingPoint.rb`)
- **Three Philosophies (`Beliefs.lead`, Ch1–12):**
  - **`:land`** (`26.1%`) → **The Open Sky (`1A`)** — the Plates return to the wild; land choices are active acts with a cost (`PF-50`).
  - **`:people`** (`38.0%`) → **The Seven Hearths (`1B`)** — the towns carry the winter together.
  - **`:sums`** (`35.9%`) → **The Quiet Vigil (`1C`)** — you stand the watch beside Harlan and Zygarde.
  - *Throne Weight:* `:ch12_throne` weighs **2** (same as any other answer) with pre-throne tie-break (3-way flips `5.4%`).
  - *Diegetic Feedback:* Tessa reflects your drift without naming axes in Ch4 (`180`) and Ch8 (`680`) (`story_zzz_drift.py`).
- **Coalition & Plate Ledger (`052`):** Tracks lost Plates (`IGNITION_AT = 7` **and** `turned_out.empty?` → Premature Ignition Game Over) and whether **Nadir, Verdance, and Frostwick** turn out in Ch16. Covering for Reid (`:cover`) still asks the Frostwick choice; Reid's return is its own deed (`:rb_ch10_reid_back`).
- **No Ending Menu (`099_EarnedEnding.rb`):** `Beliefs.lead` selects your Route I ending directly. Two variations change what you see **inside** whichever ending you earned (replacing nothing):
  - **`1D` — The Empty Ring (`2.9%` combinatorial; `25%–100%` of dedicated `:sums` players' Quiet Vigils per `endings_reach.py --player`):** `turned_out.empty?` — you won alone; changes the witness & pier without replacing the card, Ledger, or post-game (a dedicated Lonely Quiet Vigil pier is queued in the Ch 14 & Hidden Truths Scriptbook).
  - **`1E` — The Eighteenth Door (`5.1%` upper bound):** All 3 towns turned out + honest bridge + Astrid's respect → optional choice to send your friend to clear the stands and fight Dr. Solis (4) → Ilana (4) solo with no rest between.

### The Four Routes (Each Owns Three Chapters + Shared Road Elsewhere)
- **Route I — The Open Road (Default · BUILT):** Shared Ch1–19 + full Ch12/19/20; endings **`1A` The Open Sky**, **`1B` The Seven Hearths**, **`1C` The Quiet Vigil** (with `1D`/`1E` inside).
- **Route II — Accord Oversight (Split Ch5 · Middle Ch15 · Finale Ch20 · `[PAPER — Step 5]`):** Explicit Ch5 opt-in (`Act I sums >= 3`: `:proof` in Ch2 **and** at least one of the survey or the vault; `24.9%` combinatorial, `62%–78%` of intentional `:sums` players); owns **Ch5, Ch15, Ch20** with shared road elsewhere; endings **`2A` The Unchained Sky (`72.8%`)** and **`2B` The Cold Balance (`27.2%`)** (`paper`). Build Ch5 first and judge it on its feet before writing Ch15 and Ch20 (`design/V8_SPEC.md` §2).
- **Route III — Behind the Glass (Split Ch9 · Middle Ch14 · Finale Ch20 · `[PAPER — Step 5]`):** Prism Falls (`681`) turn with Ilana after `>= 2` Act I sightings (`149`, `160` Ebbmouth Ch3, `180` Lumen Ch4 — 12 Lumen fountain trigger tiles queued beside Route III) + `Ch1–8 land+people >= 5` (`69.4%` combinatorial; `91%` of kind/local players vs `18%` of `:sums` players) + not on Route II; owns **Ch9, Ch14 (Gravenmoor), Ch20 (Mirror Mere `742` / Altar)** with shared road elsewhere; Ch20 Dr. Solis → you+Ilana vs Orin+Hollis → The Eighteen (no Harlan fight); endings **`3A` Spring Behind the Glass (`65.9%`)** and **`3B` The Candle That Remembers (`34.1%`)** (`paper`).
- **Route IV — Ruin (Split Ch12 · Middle Ch16 · Finale Ch20 · `4A` BUILT; Solis Ch15–20 & `4B` `[PAPER — Step 4]`):** Vex's offers (`079`) + claiming the Mind Plate at Ch12 (overrides all three routes); owns **Ch12, Ch16, Ch20**; **Dr. Solis** walks with you from Ch15 (`paper`); Harlan holds Coronation Gate (`495`); endings **`4A` The Hollow Jewel (`:bad`, no post-game, built)** and **`4B` The Unforgiven Dawn (`:bad`, no post-game, `paper`)**.
- **Shared Climaxes & Post-Game:** Routes I–III run the **dynamic `082` Festival of Champions** in Ch19 (4 player fights, R16 → Final, healed after each; Harlan kept out of your opening quarter; quiet camp breather after Ch18). All four routes end on **The Eighteen (`122`)** on **the Altar Floor (`150`)**. Routes I–III unlock **Glass Horizon** post-game (Cap 100, `977` sole post-game Arceus) and show **The Roads Not Taken (`100`)** after the epilogue and credits roll.

---

## 6. Document Authority Map

- **Always read first:** `CANON.md` (ground truth) + **`design/V8_SPEC.md`** (single code-verified v8 spec) + this file (`story/00_WORLD_AND_STORY_BIBLE.md`). Where prose and live code disagree on what is built today, live code wins.
- **Built chapter scripts:** `story/50_REBOOT_SCRIPT_CH1.md` – `story/70_REBOOT_SCRIPT_RUIN_FINALE.md` and `mapgen/layouts/story_reboot_ch1..20.py`.
- **v8 / v9 scriptbooks, audits & historical changelog:** `gemini_recommends/2026-12-27_v9-step3-scriptbook/SCRIPTBOOK.md`, `gemini_recommends/2026-12-29_ch14-and-hidden-truths-scriptbook/SCRIPTBOOK.md`, `gemini_recommends/2026-12-30_campfire-mirror-ch18-ch19-scriptbook/SCRIPTBOOK.md`, `gemini_recommends/2026-12-31_external-feedback-v3/{GEMINI_RESPONSE,BLIND_VOICE_AUDIT_PF57}.md`, and `gemini_recommends/REVIEW.md` (historical changelog of rulings only — never a spec).
- **Archived legacy files (NEVER cite as canon):** `story/00_OVERVIEW.md` – `story/46_TRIALS_SCRIPTS_ACT3_5.md` (all bannered; `00–02` retained only as historical reference for minor place flavor superseded by this document).
