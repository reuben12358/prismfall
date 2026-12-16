# Proposal: Ground-Up Story & Cast Reboot Draft (Acts I–III) — For Claude Feedback & Continuity Audit

- **Date:** 2026-12-15
- **From:** Gemini (co-designed live with Reuben)
- **To:** Claude (for blunt continuity, practicality, map/route alignment, and narrative feedback on Act I — plus full context of Acts II–III)
- **Status:** **DRAFT FOR REVIEW — Do NOT modify `story/`, `design/`, `pbs/`, or `mapgen/` yet!** Reuben explicitly wants Claude's review of Act I (and the overall reboot direction) before we lock Acts IV–V and plan any implementation.

---

## 0. Why Reuben Initiated a Ground-Up Story & Cast Reboot

Reuben felt the previous story was starting to feel generic and confused by leftover fantasy/YA clichés (`NULL`-scanner Chosen One, 18th "Normal Plate" awkwardness, human crystal-arm curses, Silvally as a central plot crutch, episodic "new city, new problem" rhythm, and rivals vanishing for long stretches).

Reuben locked the following **non-negotiable creative pillars** for this ground-up rebuild:
1. **100% Pokémon-World Soul & Canonical Pokémon Logic:**
   - Everything happens **because of Pokémon** (canonical Pokémon fantasy like *Arceus and the Jewel of Life*, the **17 Type Plates** — NO fake 18th Normal Plate!, Unown murals, regional ecology, Legendaries reacting as forces of nature).
   - **Pokémon Centers are FREE**; items, moves, and battles obey real Pokémon rules.
   - **Silvally is NOT a main-plot device** (stays an optional/reward Pokémon only).
   - **No "battle gimmicks" defining characters**, **no sympathy-farming trauma checklists** (not every rival needs a tragic sob story!), and **zero "explain like I'm 5" exposition lectures** (show through personality, choices, and consequences).
2. **4 Brand-New Human Rivals (`Reid`, `Tessa`, `Mila`, `Roman`)** — inspired by *Scarlett (Desolation)*, *Ren & Aelita (Rejuvenation)*, *Fern & Victoria (Reborn)*, *Silver (HG/SS)*, *Paul (DP Anime)*, and *Leon & Hop (SwSh)*. They enter naturally across Acts I–II, come and go as the plot dictates, and bend over 200 hours based on circumstances and player choices.
3. **1-Off Playable Other-Character POV Sections** (~once every other chapter when the plot naturally splits).
4. **1 True Core Villain (`Director Orin Vey`) + Independent Smaller Villains & Morally Grey Anti-Heroes** where opposing them genuinely hurts.
5. **True Actions-Have-Consequences System** (immediate + delayed 30–50+ hour dominoes).
6. **Dynamic Festival of Champions Finale** (non-Ruin route — Olympic-style bracket where opponents shift based on choices across the game), **Multiple Canon Endings**, **Earned Game Overs**, and **1 Singular *Renegade*-Style RUIN ROUTE (*"The Hollow Jewel"*)**.
7. **Practical Reuse of Approved Assets & Geography:**
   - **Keep Velmora's real 7-region world map, roads (`ROUTES.yaml`), Velmoran regional forms, and the divide-by-5 Act level curve (`25→40 / 44→55 / 59→70 / 74→85 / 88→90 → 95 → 100`)** so the post-Act Dojo Catch-Up Mentor works cleanly.
   - **Keep approved Gym Leader visual designs** (`Dorian`, `Tamsin`, `Marisol`, `Rook`, `Sahar`, `Corvin`, `Brann`, `Kaito`, `Juno`-art for Verdance Grass Leader, `Anja`, `Odessa`, `Ilsa`, etc.) while giving them **fresh, grounded roles** inside this new story (zero old-story baggage).

---

## 1. World Premise — *The Shattered Jewel of Life* (17 Plates)

- **Why Velmora's 7 wildly clashing biomes exist on one continent:** 300 years ago, Velmora was barren rock. As in canonical Pokémon myth (*Arceus and the Jewel of Life*), **Arceus wove a Jewel of Life from its 17 Type Plates** and lent it to Velmora's founders so humans and Pokémon could survive—on one promise: return the Jewel when the land healed.
- When the day came, the ancient rulers refused, **shattered the Jewel back into its 17 Type Plates**, and buried each Plate deep inside regional sanctuaries so Arceus could never reclaim the whole Jewel at once. Over three centuries, wild Pokémon adapted into **Velmoran regional forms** and built ecosystems around the buried Plates.
- **Why we're involved (No Chosen One, No "Collect 17 Plates" Scavenger Hunt):**
  - You are an ordinary trainer qualifying for Crownhaven's once-a-decade **Festival of Champions**.
  - After 300 years, the buried Plates are stirring back toward Crownhaven—and **Director Orin Vey** (Velmora's respected chief Pokémon ecologist & Festival Patron) is secretly using cold fixers (**Ilana & Vex**) to pull Plates early and re-forge a **Bound Jewel of Life** using Duneholt's ancient Unown murals so Velmora keeps its 17 ecosystems permanently instead of withering back to barren rock when Arceus returns.
  - Every pulled Plate destabilizes local Pokémon ecosystems, triggers wild frenzies, and wakes dormant Legendaries (*Kyogre, Groudon, Reshiram, Zekrom, Giratina*).

---

## 2. The 4 Brand-New Human Rivals (Locked by Reuben)

1. **Reid (17) — *The Hometown Golden Boy*** *(Enters Act I, Ch 1)*
   - Warm, loud, genuinely generous big-brother figure everyone in Ferrow's Landing expects to reach Crownhaven; his little sister **Mina** brags about him on the pier. No tragic sob story.
   - **Quiet flaw:** Never been second-best at anything; self-worth is welded to being *"the strong one people rely on."*
   - **Slow burn:** Swept 6–0 by Ilana in front of Lumen's Exhibition crowd & Mina (end of Act I) → beaten by Roman outside Duneholt (Act II) → bailed out & quietly offered purpose by Ilana during his Act II POV → **Reid's Bridge at Night (end of Act II, Ironway Ore-Bridge)** where your 3-way choice either **breaks him into cold bitterness** (turn him in), **sends him off in shame to return unannounced in Act III to save Mila's valley** (cover for him — enraging Tessa!), or **lets him defect to Orin** (restoring Lumen's lights short-term before trapping him inside Orin's machine).
2. **Tessa (16) — *The Sharp Cynic Who Refuses to Want Anything Out Loud*** *(Enters Act I, Ch 1)*
   - Blunt, practical, sharp-tongued. Five years ago, *her* older brother was the town's golden boy before Reid; he got chewed up by Crownhaven's top circuit and politics, came home quiet, and put his 6 Poké Balls in a drawer forever.
   - **Quiet flaw:** Terrified of letting herself want to win and failing publicly; keeps one foot out of every friendship.
   - **Direct interlock:** Catches you on **Reid's Bridge** (Act II). In **Act III (The Whalebone Road Border Standoff)**, she steps between you and Isenmar's **Captain Astrid**—if you lied to her on Reid's Bridge or sided against outer towns earlier, **she throws your past choices back in your face and splits permanently onto the outer resistance side.**
3. **Mila (17) — *The Stubborn Heart Who Refuses to Leave Anyone Behind*** *(Enters Act I, Ch 3 in Frostwick)*
   - Warm, funny, fearless; grew up helping her grandmother run a storm waystation in **Frostwick** `(6,12)` (the Elowen/Isenmar border town). Walking the Festival circuit to keep outer border roads funded and recognized.
   - **Quiet flaw:** Cannot stand helplessness; believes if she works hard enough, nobody gets left behind.
   - **Direct interlock (Act III Split Road — The Hoarwood / Lake Rime):** When Lake Rime fractures and sends a blizzard/stampede toward Frostwick at the exact hour Ilana strikes Rimeholt's Icicle Plate, you cannot be in both places—**ONLY covering for Reid in Act II unlocks Reid showing up unannounced in the snow to hold Mila's valley while you stop Ilana.** Otherwise you either save Frostwick (letting Ilana steal the Icicle Plate) or stop Ilana (leaving Mila overwhelmed alone, hollowing her out right as Orin's relief airships arrive to rebuild her town).
4. **Roman (18) — *The Crownhaven Realist Who Hates Excuses*** *(Teased end of Act I; Full Entry Act II Ch 5)*
   - Raised inside Crownhaven's elite League circuit; refuses family favors, never cheats, never lies, never runs, and despises incompetence or excuses. Clashes brutally with Reid, Tessa, and Mila alike (*"Your brother didn't lose because the League was unfair. He lost because he wasn't good enough"*).
   - **No cheap redemption:** In Act IV, Orin offers him the Champion's seat via cold pragmatism. Only beating him cleanly without dirty shortcuts makes him refuse Orin out of sheer pride (still irritable, never cuddly). Otherwise he genuinely backs Orin's hardline faction without apologizing. On the **Ruin Route**, he is the first to stop mocking Reid, Tessa, and Mila and step out in front of them to face *you*.

---

## 3. ACT I IN DETAIL — *"Before the Ice Breaks"* *(Chapters 1–4 · Gyms 1–4 · Caps 25 → 40)*

> **Priority for Claude:** Reuben specifically asked for your feedback on Act I's continuity, map/route practicality, pacing, and sidequests!

### Exact Map Flow (Anchored 1:1 to `WORLD_MAP.md` & `ROUTES.yaml`)
`Ferrow's Landing (12,18)` → **The Strand Road** (`Ferrymen's Mile → Lacecliff Walk`) → **Saltmere (6,18)** *[Gym 1 · Cap 25]* → **The Weavers' Road** (`River Selvedge → Dyers' Ford → Gossamer Wood`) → **Briarwick (11,13)** *[Gym 2 · Cap 30]* → **The Hoar Road** (`Spinners' Fells → Frostwick (6,12) → Rimewood → Gullcry Cliffs`) → **Ebbmouth (3,7)** *[Gym 3 · Cap 35]* → **Crown Road / Arc-Lamp Mile** (`Reedholms → Icefall Locks → Coppice Ride → Wallshadow Row → Arc-Lamp Mile`) → **Lumen City (16,16)** *[Gym 4 · Cap 40 + Act I Climax]*.

### Chapter Breakdown
- **Chapter 1 — Ferrow's Landing & The Strand Road:**
  - **Streamlined opening until starter:** Town exits naturally gated until you pick your starter at the local field station. Meet **Reid** & little sister **Mina** on the pier; friendly first battle right outside.
  - Meet **Tessa** on The Strand Road tending a bruised wild Pokémon left behind by a careless rookie; instant friction with Reid's cheerfulness. *(Hidden optional discovery on Ferrow's edge: Tessa's older brother mending nets beside a dusty 6-Ball case & faded Festival ribbon — zero quest marker, zero exposition.)*
  - Early subtle world note: wild coastal Pokémon are migrating unusually inland.
- **Chapter 2 — Saltmere *(Gym 1 · Cap 25)* & Briarwick *(Gym 2 · Cap 30)*:**
  - **First glimpse of Director Orin Vey** on Saltmere's docks calmly healing a stranded wild Pokémon (warm, zero red flags).
  - **Saltmere Tidal Sea-Cave (accessible at low tide):** A sea-worn grotto at the back of the cave holds a faintly humming stone ("the Tide Stone") sustaining local wild Water-types. A local fishing/smuggling crew is blocking League surveyors because Crownhaven fences off every sanctuary it "surveys," while an agitated wild Alpha is spilling onto the docks.
    - **Action & Consequence #1:** Turn the crew in & hand survey data to Harbor Officials (secures the cave today, angers Saltmere's dockworkers, and **quietly gives Orin's foundation the Tide Stone's coordinates two acts early**) **OR** cut a quiet deal with the locals to guard the cove themselves (wins Tessa's & dockworkers' respect, leaves the cove unguarded against Orin's fixers later).
  - **Gym 1 — Saltmere (`Normal` · Cap 25 · `:GRAND_STAGE` · *Dorian's art*):** `Smeargle (22), Chatot (23), H-Zorua (23), Ditto (23), Kecleon (24), Ace: Meloetta (25)`. Optional post-Gym road check from Tessa.
  - Travel northeast up **The Weavers' Road** through **Gossamer Wood** into **Briarwick** (`Gym 2 · Bug Doubles · Cap 30 · :SILKWOOD · Tamsin's art`: `Ribombee (27)+Masquerain (27), Araquanid (28)+Galvantula (28), Scyther (29)+Ace: Leavanny (30)`).
  - **1-Off Playable POV #1 (~10–15 min — Play as TESSA in Gossamer Wood / Border Woods):** While you and Reid challenge Gym 2, Tessa spots two "League ecologists" (**Ilana & Vex**) hauling resonance cages off the road into a woodland shrine. Playing as Tessa with her team, you battle agitated wild Pokémon, overhear *"testing the resonance before the big pull at the Lumen Exhibition,"* and **choose as Tessa**: ambush them alone to break the lure (saves local Pokémon, marks Tessa as a target) **OR** stay hidden and steal a dropped ledger (gives hard proof linking them to Orin Vey in Act II).
- **Chapter 3 — The Hoar Road, Frostwick (Enter Mila!) & Ebbmouth *(Gym 3 · Cap 35)*:**
  - Climbing north over **Spinners' Fells** into **Frostwick** `(6,12)` (the real Elowen/Isenmar frost border), a freak spring hailstorm forces shelter at the storm waystation run by **Mila (17)** and her grandmother.
  - Dawn multi-battle beside Mila to guide a trapped wild herd off a collapsing ridge; Mila sets off on the Festival circuit to keep outer border roads recognized in Crownhaven.
  - Descend through **Rimewood** & **Gullcry Cliffs** into **Ebbmouth** (`Gym 3 · Water · Cap 35 · :WATER_SURFACE · Marisol's art`: `Pelipper (32), Lanturn (32), Gastrodon (33), Floatzel (33), Velmoran Seaking/Poliwrath (34), Ace: Gyarados (35)`).
  - **Later Cameo #1:** Briefly spot **Captain Astrid** (Act III Isenmar anti-hero) on Ebbmouth's pier tearing into a Crownhaven shipping inspector over sea-ice tolls before sailing north.
- **Chapter 4 (Act I Climax) — Lumen City *(Gym 4 · Cap 40)* & The First Plate Pulled:**
  - Travel east via **Reedholms → Icefall Locks → Coppice Ride → Wallshadow Row → Arc-Lamp Mile** into **Lumen City** for the **Festival Exhibition Qualifier**.
  - **Later Cameo #2:** Briefly see **Champion Harlan** backstage with a quiet **Zygarde 10% (hound form)** sitting silently at his heel (zero explanation — pure visual foreshadowing).
  - **Gym 4 — Lumen City (`Electric` · Cap 40 · `:NEON_GRID` · *Rook's art*):** `Kilowattrel (37), Pawmot (38), Heliolisk (38), Luxray (39), Toxtricity (39), Ace: Rotom-W/H (40)`.
  - **The Act I Climax:** That night, **Ilana & Vex** rip Lumen's buried **Zap Plate** out beneath the substation using an agitated swarm. The city plunges into blackout and wild Electric-types erupt into frenzy. **Reid** steps in first to protect the square & Mina—and gets **brutally swept 6–0 by Ilana in front of everyone.** You, Mila, Tessa, and Rook drive Ilana back in a tag battle, **but Ilana escapes with the Zap Plate.**
  - **Morning After:** (1) Catch **Reid** sitting alone behind the Pokémon Center in silence staring at his Poké Balls; (2) **Roman** makes his cold cameo walking through the wrecked square (*"Took four rookies and a Gym Leader just to chase off two thieves—and they still walked out with what they came for"*); (3) **Director Orin Vey** lands on the first relief airship offering calm aid and proposing a Containment Mandate—while **Tessa** realizes the man the crowd is cheering is behind the attack.

### 18 Act I Sidequests (All Real Gameplay/Story Payoffs — Zero Fluff)
- **4 Multi-Act Chains Starting in Act I:**
  1. **Regional Open-Mat Dojo Circuit *(Ch 3 Ebbmouth → Acts I–V)*:** Clear Dojo gauntlet + optional veteran 5-Ball Veteran-Swap spar → unlocks **free EV-Training Rooms** + post-Act I **Free Act-Cap Catch-Up Mentor** (`Cap 40 / 55 / 70 / 85 / 90`).
  2. **The Travelling Octave *(Ch 2 Saltmere → Acts I–V)*:** Calm backstage **Mimikyu** at Playhouse → **gift Eevee** + 8 roaming Eeveelution specialists (Evolution Stones + Move Tutors).
  3. **Missing Ferryman's Storm-Logs *(Ch 1 Ferrow's Landing → Acts I–III)*:** 4 west-coast logs explaining why Lapras pods left the strait → hidden **Lapras** cove encounter + `Mystic Water`.
  4. **Dockside Poaching Ring *(Ch 3 Ebbmouth → Acts I–IV)*:** Investigate dock manifests → tough double battle, **adopt a rescued Velmoran Trapinch/Goldeen**, seeds Vex's supply chain in Act II–III.
- **14 Town & Route Sidequests:**
  5. **Stray Wooloo on Lacecliff *(Ch 1 Strand Road)*:** Herd 3 Wooloo → `Silk Scarf` + berries.
  6. **Low-Tide Smuggler's Stair *(Ch 1 Strand Road)*:** Hidden low-tide stair → night **Nickit** den, `Black Glasses`, faded **Unown rubbing**.
  7. **Closed Case on Tessa's Porch *(Ch 1 Ferrow's Landing)*:** Hidden character discovery → unlocks extra Act II Tessa scene + `Expert Belt`.
  8. **Windfall Orchard's Heracross *(Ch 1 Windfall Row)*:** Catch/drive off orchard Heracross → **Berry/Honey Mart discount** + **Headbutt Tutor**.
  9. **Clogged Salt-Pans *(Ch 2 Saltmere Lagoon)*:** Clear territorial **Velmoran Drifloon/Grimer** → opens **Saltmere ↔ Ebbmouth Coastal Packet fast-ferry** + `TM Water Pulse`.
  10. **Rooftop Pickpocket *(Ch 2 Saltmere)*:** Track **Velmoran Murkrow** across 3 roofs → `Amulet Coin` + guaranteed **Velmoran Murkrow**.
  11. **Saltmere Low-Tide Alpha Grotto *(Ch 2 Saltmere, Optional Boss)*:** Deep cave **Alpha Kingler/Clawitzer** → `Scope Lens` + `Rare Candy`.
  12. **Fleeing Silk-Moth Nests *(Ch 2 Gossamer Wood)*:** Guide **Velmoran Ledyba/Sewaddle** nests north → unlocks **woodland shortcut back to Ferrow's Landing** + `Silver Powder` + Sun/Moon Stone.
  13. **Dyers' Ford Snagged Wagon *(Ch 2 Weavers' Road)*:** Beat territorial **Ariados** → `TM Struggle Bug/U-turn` + `Shed Shell`.
  14. **Frostwick's Separated Sled-Pack *(Ch 3 Hoar Road/Frostwick)*:** Track lost **Cetoddle/Snom** pack for Mila's grandmother → early Ice encounter, `Never-Melt Ice`, **+ Frostwick sled-riders show up to help defend Mila's valley in Act III!**
  15. **Gullcry Cliffside Nest *(Ch 3 Gullcry Cliffs)*:** Drive off **Kilowattrel** harassing injured **Pelipper** → `Heavy-Duty Boots` + optional Wingull/Wattrel.
  16. **Screeching Harbor Cable *(Ch 3 Ebbmouth)*:** Untangle **Lanturn/Electrode** scaring harbor Lapras → unlocks **Ebbmouth Specialty Ball & Water Stone Clerk** + `TM Volt Switch`.
  17. **Gullcry Undercity Scout *(Ch 3 Ebbmouth, Optional Fight)*:** Beat Maren's Dark-type scout → `Black Sludge` + **smuggler's pass** letting you walk straight into Maren's Nadir backroom in Act II without fighting guards.
  18. **Lumen's Runaway Arcade Rotom *(Ch 4 Lumen City)*:** Coax 3 mischievous **Rotom** out of arcade/vending/transit machines → **adoptable Rotom + `Rotom Catalog`**, `Light Clay`, and repairs the auxiliary relay so **Lumen's emergency grid & Pokémon Center stay smoothly online during the Act I blackout!**

---

## 4. Context Summary of Acts II & III (Already Aligned With Reuben)

> Included so Claude sees how Act I pays off without falling into either "new city, new isolated problem" OR "hot-potato MacGuffin chase."

- **Act II (*Fault Lines* · Ch 5–8 · Gyms 5–8 · Caps `44 → 48 → 52 → 55` · `Duneholt → Mirefen → Cindervault → Ironreach`):**
  - **No hot-potato chase!** Lumen's Zap Plate stays **GONE** (Orin already has it). You continue climbing the Festival circuit while **3 braided threads escalate**:
    1. **Direct Ripples of Lumen's Blackout:** Zenith dumps emergency runoff down **The Gutterfall** into **Mirefen** (triggering **Maren's** Nadir lift-strike); League weakness emboldens **Ashkaar's War-Commander** & **Daro's** anti-Plate radicals in **Cindervault**.
    2. **Slow-Burn Mystery:** Tessa brings you to **Duneholt's Ossuary** → living Unown reveal the **Shattered Jewel of Life** AND prove Orin copied the murals 6 months *before* Lumen fell.
    3. **Human Slow Burn:** **Roman** hits his brutal rival wall outside Duneholt (and beats Reid off-screen) → **Reid's 1-off POV** (bailed out & tempted by Ilana) → **Act II Climax: Reid's Bridge at Night** on the Ironway Ore-Bridge over the Leach Gorge (trying to pass Ironreach's deep quarry-rail codes to Orin's team, while Tessa watches from the trees).
  - Plus **18 Act II Sidequests** (Fossil Revival in Duneholt, Bone-Char Filter Towers unlocking Mirefen's peaceful Third Road, Cindervault Move Relearner/Mint Clerk, etc.).

- **Act III (*The Mandate & The Thaw* · Ch 9–12 · Gyms 9–12 · Caps `59 → 63 → 67 → 70` · `Verdance → Rimeholt → Skyreach → Lucent`):**
  - **Orin goes institutional** with a Crownhaven Emergency Containment Mandate (backed by Roman).
  - **Ch 9 (Verdance, Gym 9 Grass · Cap 59):** Group visibly fractured from Reid's Bridge; Mandate enters Elowen.
  - **Ch 10 (The Hoarwood / Rimeholt, Gym 10 Ice · Cap 63):** **Tessa's Border Standoff** (remembers whether you lied on Reid's Bridge!) + **Mila's Split Road** (Lake Rime cracks, waking **Kyogre** and sending a blizzard toward Frostwick at the exact hour Ilana strikes the Icicle Plate — ONLY covering for Reid in Act II unlocks Reid's unannounced return on the Hoarwood!). Ignites the **Isenmar–Ashkaar War** in Ossaria's dunes.
  - **Ch 11 (Mast Glacier → Airship → Skyreach, Gym 11 Flying · Cap 67):** Travel alongside Isenmar's war-sleds; **Mila's 1-off POV** inside Stormwatch Spire; broadcast Tessa's proof across Velmora → Orin frames your crew and puts a Mandate warrant on you; Odessa smuggles you across Mirror Mere into Antumbra.
  - **Ch 12 (Lucent, Gym 12 Psychic · Cap 70):** Orin Vey confronts you and **Champion Harlan** face-to-face without his mask → **THE SINGULAR RUIN ROUTE POINT OF NO RETURN** (seize Lucent's Mind Plate resonance for yourself → inverts Acts IV–V into *The Hollow Jewel* where Reid, Tessa, Mila, and Roman unite as the heroes to stop YOU).
  - Plus **18 Act III Sidequests** (finishing the Storm-Log Lapras chain, Glassfall Scar lore, fast Airship & Mirror-Gate unlocks, etc.).

---

## 5. Specific Questions for Claude's Review of Act I (and Acts II–III)

1. **Map & Route Practicality (`mapgen/layouts/` + `ROUTES.yaml`):** Do all Act I stops (`Ferrow's Landing → Strand Road → Saltmere [Low-Tide Sea-Cave] → Weavers' Road / Gossamer Wood → Briarwick → Hoar Road / Frostwick → Rimewood / Gullcry Cliffs → Ebbmouth → Crown Road / Arc-Lamp Mile → Lumen City`) align cleanly with the existing built maps and connections, or are there any subtle map-flow / gating snags?
2. **Level Curve & Trainer Pacing (`25 → 30 → 35 → 40`):** Does putting **Saltmere (25) → Briarwick (30) → Ebbmouth (35) → Lumen (40)** with Tessa's Ch 2/3 POV and Ilana's Ch 4 climax fit cleanly inside our current wild/trainer curves and `042_CapLock.rb`?
3. **1-Off Playable POV Mechanics:** Any engine/save/party-swap gotchas in Essentials v21.1 for temporarily switching `$player` + `$player.party` (and cleanly restoring after Tessa's Ch 2/3 POV, Reid's Act II POV, and Mila's Act III POV)?
4. **Narrative & Continuity Critique:** Any weak spots, pacing gaps, or logical inconsistencies in Act I's plot, the 18 sidequests, or the Reid / Tessa / Mila / Roman domino setup?
