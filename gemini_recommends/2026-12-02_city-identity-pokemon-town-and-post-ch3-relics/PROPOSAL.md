# Proposal: Living City Identities — The All-Pokémon Forest Sanctuary (Oranguru Telepathy, Kecleon Stall, 3-Shift Chansey/Audino/Blissey Glade) & Post-Chapter 3 Regional Underdog Relics ("Refraction Relics")

**Date:** 2026-12-02  
**Author:** Gemini (from direct world-building & game-design direction by Reuben)  
**Scope:** World design, custom town mechanics, and a Prismfall-native held-item underdog buff system (inspired by *Pokémon Rejuvenation* Crests & *Arcane*'s Piltover/Zaun contrast), **strictly gated Post-Chapter 3 (Act II / Badge 4+)** to protect early-game balance.  
**Targets (Claude-owned for Ruby/PBS/Story wiring):**
- `plugins/` (new `Prismfall Refraction Relics` held-item battle handlers + Oranguru Telepathy follower/translator helper + 3-shift Healing Glade helper)
- `pbs/items.txt` (held Relic items + inert Act I foreshadowing Key Items / crafting parts)
- `design/WORLD.md`, `design/maps.json`, `design/FLAGS.md`, `design/SYSTEMS.md`
- **Gemini-owned map deliverables (ready to build once map ID is assigned!):** The All-Pokémon Forest Sanctuary map (native Map v2 architecture, `0` human buildings, stump homes, Kecleon leaf-mat stall, Healing Glade) + hidden Artificer Workshop & Mirefen/Underveil Sump Lab interiors.

---

## 1. Core World-Building Pillar: Cities Operate Like Their Civilization Tier
Instead of every town in Velmora sharing an identical Pokémon Center + Poké Mart loop, settlements across the region visibly and mechanically reflect how advanced, wild, or subterranean they are — and each major civilization tier offers its own culturally distinct way to unlock latent power in **weak / underpowered fully-evolved Pokémon** starting **Post-Chapter 3**.

---

## 2. The All-Pokémon Forest Sanctuary (*"Heartbough"* / *"Syllable Glade"*)
**Location & Unlock:** Hidden behind a Cut-blocked mossy archway off **Gossamer Deepwood (`525`)** (reachable **Post-Chapter 3 / after Badge 2–3 Cut & Act II opening**, with deeper elder groves linking toward **Lanternroot (`690`) / Gossamer Heartwood (`703`)**).
- **Early Foreshadowing (Chapter 3):** Before you can enter, a wild **Oranguru** watches calmly from behind the briar-choked arch and projects one telepathic line (*"Not yet, two-legs. Return when you can part the silk-briars."*) before stepping back into the canopy.
- **Zero Human NPCs / Zero Standard Buildings:** Hollow-trunk homes, mushroom lanterns, mossy log bridges, wild Pokémon villagers going about daily life (Bidoof dam-builders, Kricketune musicians, Ribombee weavers, Smeargle sign-painters, Comfey herbalists).
- **Telepathy Translator Companion — Oranguru:**
  - The moment the player steps past the sanctuary gate, a wise **Oranguru** greets them, taps its leaf-fan, and **joins as a following event** for the entire duration of the visit.
  - Talking to ANY villager Pokémon plays its **real species cry + expressive Pokémon dialogue** (`"Bidoof—bdoof! *slaps tail twice on the wet timber*"`), immediately followed by **Oranguru's dry, affectionate telepathic translation** (`"Oranguru (Telepathy): 'He says the north sluice held through last night's squall, and he would appreciate it if you admired the mudwork.'"`).
- **No Poké Mart → Kecleon Leaf-Mat Stall:**
  - Classic green & purple **Kecleon** shopkeepers running an open-air stump & leaf-mat stall selling berries, revival herbs, Field Seeds (`Telluric`, `Magical`, `Synthetic`, `Elemental`), status cures, and forest-themed items (with playful Oranguru-translated Mystery-Dungeon banter).
- **No Pokémon Center → 3-Shift Healing Glade (Chansey / Audino / Blissey):**
  - Staffed on a **rotating 3-shift schedule** (by `PBDayNight` time of day — **Chansey** in Morning, **Audino** in Day/Afternoon, **Blissey** in Evening/Night — with unique translated dialogue per nurse!).
  - Restores party HP/PP/status for free **AND grants `+4` Friendship to every Pokémon in the party** (rate-limited by a short step counter / once per visit so it feels warm and mechanically rewarding without trivializing infinite 1-second spam).
- **Sanctuary Underdog Relics (Post-Chapter 3):** **Heartwood Charms** — woven by the village elders after completing Pokémon-villager favors via Oranguru + passing high-friendship bonds, starting with **local Elowen forest underdogs** (`pbs/encounters.txt` maps `524/525/703`: **Kricketune, Ledian, Butterfree, Beedrill, Masquerain, Leavanny, Seaking, Sawsbuck, Vespiquen, Dustox, Beautifly**) and expanding into Grass/Bug/Fairy underdogs worldwide.

---

## 3. Post-Chapter 3 Regional Underdog Enhancers (*"Refraction Relics"*)
> **Hard Balance Rule (per Reuben):** **ZERO** active Relics/Frames/Grafts may be equipped or crafted before **Post-Chapter 3 (Act II / Badge 4+)**. Early Chapters 1–3 only feature **world foreshadowing** (travelling scouts/couriers + inert prototype Key Items) so Act I Gym caps & `warden_gates.json` stay razor-tight.
>
> **Scope Rule (per Reuben):** Exclusively targets **weaker fully-evolved Pokémon** (typically BST ≤ ~470 or mechanically neglected species — never OU powerhouses!). Each workshop starts strictly with **thematic species catchable in that local area**, then unlocks additional tiers expanding across Velmora's global underdog roster as the player earns badges/chapters.

Velmora's existing vertical geography in `design/WORLD.md` already mirrors *Arcane*'s **Piltover / Zaun** contrast — **Zenith** (*Lumen City `180` & Cogsworth `400`*) sits perched on the plateau directly above **Nadir** (*Mirefen `220` & Underveil `420`*):

### A. Zenith ("Piltover") — **Prism Frames** (Lumen City `180` → Cogsworth `400`)
- **Identity:** Precision brass-and-quartz harnesses machined by an eccentric disgraced Spire Artificer tucked behind Lumen's Voltaic Sluiceworks (unlocks **Act II, Post-Chapter 3 / Badge 4+**, with master schematics later in Cogsworth's Strade Works `403`).
- **Acquisition Loop:**
  1. **Brutally Difficult Discovery Sidequest:** An optional high-AI boss/gauntlet + mechanical schematic puzzle unlocks the Artificer's bench.
  2. **World-Scattered Precision Parts:** Crafting each Prism Frame requires specific salvaged components (*Quartz Oscillators, Meridian Coils, Brass Escapements, Arc Filaments*) hidden in optional corners of routes/dungeons or awarded by tough optional trainers & sidequests.
- **Tiered Species Rollout (Local-First → Global):**
  - **Tier 1 (Act II · Lumen / Voltaic Sluiceworks `584` / Static Tunnels `604` — Local Only):**
    - **Lanturn**, **Electrode**, **Klinklang**, **Eelektross**, **Durant**, **Orthworm** *(all directly catchable on `584`/`600`/`604`!)*
  - **Tier 2 (Act III · Skyreach / Ossaria / Ashkaar Expansion):**
    - **Noctowl**, **Swellow**, **Claydol**, **Golurk**, **Probopass**, **Bastiodon**, **Cryogonal**
  - **Tier 3 (Act IV · Cogsworth Master Bench — Worldwide Underdogs):**
    - **Perrserker**, **Falinks**, **Unfezant**, **Avalugg**, **Emolga**, **Dedenne**, **Pincurchin**, **Togedemaru**

### B. Nadir ("Zaun") — **Sump Grafts** (Mirefen `220` → Underveil Sump Docks `424`)
- **Identity:** Luminescent, Shimmer-inspired mutagenic resonance catalysts synthesized by a morally gray back-alley bio-alchemist (working in a hidden Mirefen cellar in **Act II, Post-Badge 5/6**, later moving deeper into Underveil's Sump Docks `424` in Act IV).
- **Acquisition Loop (Permanent Specimen Handover — per Reuben!):**
  - The Alchemist posts specific **specimen requests** (e.g., *"Bring me a live Ekans with Shed Skin"*, *"Bring me a Gulpin caught in the Leach Canyons"*).
  - The player **permanently hands over** the requested Pokémon (with an explicit confirmation prompt so nobody accidentally sacrifices a cherished party starter!).
  - In exchange, the Alchemist distills a bespoke **Sump Graft** held item that supercharges that species (or its thematic counterpart) — plus optional narrative tie-in with **Corvin** (who warns against his rogue former colleague) and subtle **Standing / Ruin Route** reactivity if desired!
- **Tiered Species Rollout (Local-First → Global):**
  - **Tier 1 (Act II · Mirefen / Leach Canyons `621` / Leechman's Walk `640` / Miasma Caverns `644` / Weeping Fen `648` — Local Only):**
    - **Arbok**, **Swalot**, **Seviper**, **Zangoose**, **Garbodor**, **Carnivine**, **Skuntank**, **Qwilfish** *(every single one catchable right outside Mirefen!)*
  - **Tier 2 (Act III · Rootdeep `680` / Ashmarch `660` / Ossaria Expansion):**
    - **Parasect**, **Shiinotic**, **Liepard**, **Ariados**, **Magcargo**, **Heatmor**, **Maractus**, **Cacturne**
  - **Tier 3 (Act IV · Underveil Sump Docks `424` — Worldwide Underdogs):**
    - **Mightyena**, **Delcatty**, **Malamar**, **Thievul**, **Sableye**, **Beheeyem**, **Castform**, **Spinda**, **Lumineon**, **Luvdisc**, **Chimecho**, **Spidops**, **Klawf**

### C. Additional Regional Enhancement Traditions (Act III–IV Flavor Expansion)
- **Elowen Sanctuary (`Heartwood Charms`):** Friendship + Oranguru villager favors (Bug/Grass/Fairy forest underdogs).
- **Ashkaar / Cragholm (`Runed Geodes` / `Ember Bands`):** Deep quarry / volcanic trials (Rock/Ground/Fire underdogs like **Solrock, Lunatone, Sudowoodo, Torkoal-less peers like Camerupt/Turtonator/Sandslash/Onix-adjacent**).
- **Antumbra / Gravenmoor (`Votive Seals` / `Mirror Shards`):** Reflection trials in Lucent/Gravenmoor (Ghost/Psychic underdogs like **Banette, Dusknoir, Grumpig, Girafarig/Chimecho, Spiritomb/Sableye**).

---

## 4. Early-Game Foreshadowing Hooks (Chapters 1–3, Zero Power Creep)
1. **Strand Road / Saltmere (Ch1–2):** Meet a stranded **Cogsworth Tinkerer** who drops lore about Zenith's hidden Frame workshops and rewards a quick favor with an **inert Key Item** (`:CRACKED_COIL` — cannot be held or used in Act I, turns into your first free Frame part once you unlock the Lumen Artificer in Act II!).
2. **Weavers' Road / Briarwick (Ch2–3):** Meet a **hooded Mirefen Courier** buying swamp herbs who hints at the back-alley Alchemist below Zenith's cliff and marks your first local specimen lead for Act II.
3. **Gossamer Wood Cut-Archway (Ch3):** Brief telepathic encounter with **Oranguru** teasing the All-Pokémon Forest Sanctuary until you obtain Cut and advance past Chapter 3.

---

## 5. Proposed Claude Engineering Deliverables (Suggested Implementation Order)
1. **Assign Map IDs** in `design/maps.json` for:
   - All-Pokémon Forest Sanctuary exterior (`538` or `696` — Gemini will build it to full Map v2 Grand Standard!)
   - Lumen Artificer's Hidden Workshop interior (`190` / `191`) & Mirefen Alchemist's Cellar (`224`)
2. **Core Held-Item Hook (`plugins/Prismfall Refraction Relics/001_Relics_Core.rb`):** Lightweight Essentials v21.1 battle modifier module (stat multipliers, secondary type/ability/move bonuses gated strictly by `battler.species == spec[:species] && battler.item_id == relic_id`, just like Rejuvenation Crests, with zero global power creep).
3. **Start with Tier 1 Local Wave (18–20 items across Elowen / Zenith / Nadir)** once Post-Ch3 Act II playtesting begins, then expand Tiers 2 & 3 cleanly via table entries.
4. **Sanctuary Helpers:** `pbOranguruTelepathy` (follower toggle on sanctuary enter/exit + dual-box cry + translated text helper) and `pbGladeShiftNurse` (`PBDayNight` Chansey/Audino/Blissey shift selector + heal + `+4` happiness with visit-step cooldown).
