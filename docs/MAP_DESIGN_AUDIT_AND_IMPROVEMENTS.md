# Pokémon Prismfall — Full-World Independent Map Design Audit & Improvement Blueprint (All 669 Maps)

**Date:** 2026-12-21  
**Benchmark Standard:** [docs/MAP_DESIGN_BENCHMARK_STUDY.md](MAP_DESIGN_BENCHMARK_STUDY.md) (independent study of Gen 3–9 mainline Pokémon + Rejuvenation v13.5+, Desolation, Reborn E19, Insurgence, Xenoverse, Unbound, Gaia, Emerald Seaglass, Odyssey — 15 Visual Laws, 30-Point `0–60` Diagnostic Rubric, and 5 Automatic Red-Flag Caps)  
**Scope:** All **669 maps** in `maps_out/Data/Map*.rxdata` audited quantitatively, with **517 full-map rendered previews** and **40 1:1 `512×384` (`16×12` tile) player-camera viewport crops** visually inspected by **7 independent domain critics** (zero sugarcoating, zero rubber-stamping).

---

## 1. World-Wide Honest Scorecard

| Domain | Scope | Maps Audited | Mean Score (`/60`) | Tier Breakdown (`S / A / B / C / D`) | Red-Flag Capped | Full Report |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Domain 1** | Elowen & Borderland Outdoors | 23 | **27.6** (C) | `0 / 0 / 4 / 16 / 3` | ~18 / 23 | [domain_1_elowen_borderland.md](map_audit/domain_1_elowen_borderland.md) |
| **Domain 2** | Isenmar & Ossaria Outdoors | 46 | **27.2** (C) | `0 / 0 / 9 / 27 / 10` | 28 / 46 (61%) | [domain_2_isenmar_ossaria.md](map_audit/domain_2_isenmar_ossaria.md) |
| **Domain 3** | Nadir & Ashkaar Outdoors | 41 | **25.6** (C) | `0 / 0 / 5 / 26 / 10` | 33 / 41 (81%) | [domain_3_nadir_ashkaar.md](map_audit/domain_3_nadir_ashkaar.md) |
| **Domain 4** | Zenith & Lumen Outdoors | 28 | **23.9** (Low C) | `0 / 0 / 0 / 17 / 11` | 27 / 28 (96%) | [domain_4_zenith_lumen.md](map_audit/domain_4_zenith_lumen.md) |
| **Domain 5** | Antumbra, Crownhaven & Endgame Outdoors | 63 | **25.7** (C) | `0 / 0 / 11 / 33 / 19` | 50 / 63 (79%) | [domain_5_antumbra_crownhaven_endgame.md](map_audit/domain_5_antumbra_crownhaven_endgame.md) |
| **Domain 6A** | All 18 Gyms + 5 Special Arenas | 88 | **33.4** (C+/B-) | `0 / 4 / 2 / 12 / 0` *(by gym)* | 11 / 18 gyms | [domain_6_gyms_and_pokecenters.md](map_audit/domain_6_gyms_and_pokecenters.md) |
| **Domain 6B** | All 36 Pokémon Centers | 36 | **38.6** (B) | `0 / 9 / 23 / 3 / 1` | 4 / 36 PCs | [domain_6_gyms_and_pokecenters.md](map_audit/domain_6_gyms_and_pokecenters.md) |
| **Domain 7A** | Story Dungeons, Spires & Caves | 103 | **~28** (C) | ~18 B+/A, ~45 C/B, ~20+ D (`6–14`) | High | [domain_7_dungeons_interiors_oa_caves.md](map_audit/domain_7_dungeons_interiors_oa_caves.md) |
| **Domain 7B** | Civic, House, Mart & Guild Interiors | 100 | **~32** (C+/B-) | `36/100` >65% bare; `14–45` range | ~36 / 100 | [domain_7_dungeons_interiors_oa_caves.md](map_audit/domain_7_dungeons_interiors_oa_caves.md) |
| **Domain 7C** | 160 Optional Side Caves (`152` proc + `8` bespoke) | 160 | **13.0** proc / **~30** bespoke | `152` D-Tier (`13/60`), `8` C-Tier (`27–33`) | 152+ / 160 | [domain_7_dungeons_interiors_oa_caves.md](map_audit/domain_7_dungeons_interiors_oa_caves.md) |

### The Blunt Independent Verdict
Right now, **Prismfall has a handful of genuinely strong rooms** (`154 Pell Auditorium` **54/60 S-Tier**; `361 Cragholm PC` **51/60**, `201 Duneholt PC` **50/60**, `481 Crownhaven PC` **50/60**; `Pell Playhouse 48`, `Loomhouse 47`, `544–545 Brinecut Mine 47`, `564–565 Gullcry Caves 46`, `Tidelock 46`), **but NOT A SINGLE outdoor map out of all 201 currently clears A-Tier (`45+/60`)**! The highest outdoor maps top out around `37–41/60` (`220 Mirefen 41`, `440 Gloaming 40`, `120 Briarwick 39`, `280 Verdance 39`, `820 Hanging Stair 38`, `260 Ironreach 38`, `570 Frostwick 38`, `100 Ferrow's Landing 37`), while **~78% of outdoor maps trigger at least one Automatic Red-Flag Cap** (`≤33/60`).

The encouraging news: **almost all of the "million flaws" trace back to 10 shared systemic root causes** in our tilesets, generators, lighting pipeline, and layout kits. Fixing those 10 root causes uplifts **hundreds of maps at once** before we even begin bespoke hero-map redraws.

---

## 2. The 10 Systemic Root Causes (Across All 669 Maps)

### Root Cause #1 — `0 / 669` Maps Use Parallax Panoramas (Black/Star-Void Edge Leaks Everywhere)
- **Telemetry:** `has_pano = False` on **all 669 maps** (every single sky-citadel, cliff overlook, airship deck, caldera rim, chasm gym, and endgame peak!).
- **Visual Impact:** Skyreach (`320–326`), Lumen elevated wards (`180–196`), Cloudstair/Tetherline (`724–732`), `733 Airship Windcutter` (raw `#000000` black void!), Cindervault/Pyre Keep (`240–249`), Concordance Spire (`498`), Ruined Crown (`963`), and Skyreach/Cogsworth/Underveil Gyms all drop off into flat repeating black/star-dot wallpaper — instantly triggering **Red-Flag Cap #1 (Black Edge Leak)**.
- **Fix:** Wire 6–8 seamless `512×384` scrolling `Graphics/Panoramas/` backdrops (cloud-sea, Lumen night skyline, twilight chasm/abyss, Ashkaar volcanic caldera glow, Crownhaven mountain horizon, Antumbra glass-veil sky) into map specs + `build.py` and replace static star-void border fills with transparent abyss edges.

### Root Cause #2 — Global Figure-Ground & Luminance Failures (Fails Grayscale Squint Test)
Every single outdoor domain independently flagged the **exact same 6 tileset value bugs**:
1. **Blinding `#F8FCFF`/`#FFFFFF` Snow & Ice (`ts=52`, `742` Mirror Mere):** `dom_l0` reaches `96–97.8%` pure glare on all Isenmar snow maps (`300–314`, `460`, `560s`, `701`, `710`, `712`, `720`, `721`, `730`, `921`, `922`) — washing out sprites and UI. *(Benchmark: DPPt Snowpoint & Rejuvenation Kristiline cool snow down 12–18% into soft periwinkle-grey with lavender-blue shadows.)*
2. **Blinding White/Cream Marble & Brick (`ts=55`, `ts=60`):** Lumen (`180/194–196`), Lucent (`340–347`), Crownhaven (`480–499`), and `672 Long Drop` have near-identical 85–90% luminance on upper terraces, cliff faces, stairs, and lower plazas — destroying tier separation.
3. **Vibrating High-Frequency Noisy Grounds:** `400 Cogsworth` (black soot-dots on white brick), `360 Cragholm` (zebra-striped clutter), `420–425 Underveil` (speckled static mud), `773/811/861/880` (noisy brick stripes), and `640/641/648` (muddled swamp noise) violate Law #1 (`ground must be calmer than sprites`).
4. **Flat MS-Paint `#FF6A00` Plastic Lava (`ts=61`, `ts=59`):** Zero dark cooled basalt crust, zero incandescent yellow-white core, zero bank heat-glow across Ashkaar (`650–673`, `801`, `811`, `927`), Gym 18 (`470–474`), and `664–665` Cinderhorn.
5. **Lime-Green Meadow Grass Pasted Beside Lava & Stone:** Bright Elowen tall grass (`ts=53`) pasted directly onto Ashkaar volcanic basalt (`652, 660, 663, 666, 670, 673`) and Zenith grey stone plazas (`724, 726, 740, 748, 755`).
6. **Neon-Mint Road-Edge Autotile Halos (`ts=53`):** Visible glowing lime-mint seam borders where dirt/stone roads meet darker olive grass across ~12 Elowen/Borderland maps.

### Root Cause #3 — Missing Cast Shadows & Wall-Base Ambient Occlusion (`ao_tiles = 0` on 100+ Outdoor Maps)
- **Telemetry:** `ao_tiles = 0` on **38/46** Isenmar/Ossaria maps, **32/63** Antumbra/Crownhaven maps (including **100% of Crownhaven `480–499`**!), **21/41** Nadir/Ashkaar maps, **18/23** Elowen maps, and **100% of `ts=60` Zenith/Lumen urban maps**!
- **Visual Impact:** Buildings, cliffs, trees, and statues look pasted onto flat paper like stickers; bridges across every kingdom (`580/581/590/220/860`) float over monochrome blue bathtub water with zero piers, pilings, or water cast-shadows.
- **Fix:** Run a unified `depthkit.py` global AO & NW-key-light cast-shadow pass (1-tile east drop shadow + 1-tile south wall/cliff-foot AO, bridge shadow bands, zero passability regressions) across ALL outdoor tilesets (`ts=52, 53, 55, 56, 58, 60, 61`).

### Root Cause #4 — Literal Broken/Corrupted Tile Stamps, Scatter-On-Road Bugs & Sync Defects (Immediate Fixes!)
Our 1:1 `512×384` viewport & preview inspection caught concrete visual/data bugs that must be patched first:
- **`750 Verdigris` & `753 Glassmere`:** Corrupted open-wall tavern stamp + floating vertical shadow bar copy-pasted verbatim into BOTH maps.
- **`730 Anchorhold`:** Opaque white rectangular bounding boxes behind trees (alpha/transparency defect).
- **`672 The Long Drop`:** Twin waterfalls terminate flat onto dry white brick with zero plunge basins.
- **`681 Prism Falls`, `690 Lanternroot`, `698 Hollow Sanctuary`, `700 The Hart's Run`:** Procedural boulder/twig/pebble scatter spammed directly onto walkable roads, plazas, and water (`681` "chickenpox water" + boulder sitting in the middle of the path).
- **`541`:** Half-sliced ship stamp + floating 1-tile waterfalls; **`525`:** floating curtains/banners; **`698`:** sliced tree crowns; **`527`:** ocean seam; **`528`:** vertical stripe artifact; **`160/167`:** detached floating waterwheels; **`743/752`:** mint-green diagonal checkerboard lawn glitch; **`743/753`:** north-inverted bridge shadows & black lake strips; **`688/750/742`:** hard rectangular tree/boulder clipping.
- **`282 Verdance Mart`:** **`0` events** (empty shop with no clerk!).
- **`Map261.rxdata` (`Ironreach PC`):** Stale `100%` clone of `Map401` out of sync with `261_ironreach_pc.yaml`.
- **`102, 122, 142, 162, 572`:** `ts=0` metadata quirk in spec catalog (verify built tileset integrity).

### Root Cause #5 — Severe Route Scale Bloat & Empty `512×384` Player Viewports
- **Telemetry:** Dozens of outdoor routes span **`36–62.5` screens** (`603 Highwold`, `662 Cinderglass Barrens`, `672 Long Drop`, `681 Prism Falls`, `692 Tailings`, `700 Hart's Run`, `701 Hoarwood`, `712 Whalebone Road`, `720 Thane's Sled-Road`, `721 Mast Glacier`, `732 Tetherline`, `740 Conductors' Causeway`, `755 Widdershins Walk`, `773 Vertebrae`, `811 Smokestack Parade`, `880 Pilgrim Pass`) with only `0.6–1.5` events per screen and `65–82%` bare ground!
- **1:1 Viewport Verdict:** When viewed at real `16×12` player camera zoom, these routes serve up 3–5 consecutive screenfuls of barren repeating ground with **zero** Points of Interest — completely failing the **2-POI Sightline Law**.
- **Fix:** Do NOT sprinkle random rocks onto bloated maps. **Compress oversized routes by 35–45%** around 2–3 unmistakable namesake setpieces (e.g., actual overhead whalebone arches on `712`, frozen ship masts jutting through ice on `721`, real stepped canal locks on `581`, giant ash-tree ribs on `663`).

### Root Cause #6 — Mid/Late-Game Copy-Paste & Clone Factory Collapse
- **Gyms 1–4 vs Gyms 10–18:** Early gyms are bespoke (`Pell Playhouse 48`, `Loomhouse 47`, `Tidelock 46`, `Circuit 45`, `L2 ≈ 17%`). Starting around Gym 6 and collapsing hard in Gyms 10–18, rooms turn into oversized `29×25` bare boxes (`62–79.2%` bare, `1.2–2.5%` L2 in `371, 451, 471–473, 431, 311–315`) + a 14× recycled Warden Arena blueprint. Forensic cross-gym overlap: **`390 Gravenmoor ↔ 450 Gloaming` (`92.3%`)**, **`313 Rimeholt ↔ 354 Lucent` (`80.1%`)**, **`410 Cogsworth ↔ 430 Underveil` (`76.1%`)**!
- **Pokémon Centers (23/36 Clones + 4 Undersized):** 18 `pckit` PCs share `83–100%` identical L1+L2 occupancy (`241↔421`, `461↔871↔891`, `731↔751` = `100%` occupancy clones; `711↔731` = `94.4%` exact match), 5 PCs share the generic cream template, and **4 PCs fail size/void checks** (`611 Copperdune 15×11` [smaller than 1 screen!], `101 Ferrow's 20×17`, `121 Briarwick 20×17`, `571 Frostwick 45%` black px).
- **Crownhaven & Route Clones:** Crownhaven (`480–499`, `893`) stamps the **exact same circular golden medallion across 19 maps** with identical twin square ponds; `790 Downflame Road` & `800 Noonless Road` are near-identical horizontal-stripe clones; `289/308/318/355` dungeons clone one cruciform cross (`65–78%` bare); `644–645/664–665/684–685` story caves reuse one flat `55×51` paint-bucket lava/water rectangle (`6–14/60` D-Tier!).

### Root Cause #7 — Biome & Architectural Tileset Clashes
- European Tudor/Victorian cottages placed on **Duneholt desert sand (`200`)** and **Cindervault lava ledges (`240`)**.
- **`621 Leach Canyons` & `632 Kneeling Stones`** read as mirrored green suburban parks instead of Ossarian canyons/monoliths.
- **Ossaria desert routes (`600, 601, 612, 613, 620`)** clone flat brown rectangular mesa boxes instead of wind-carved dunes, sandstone erosion, and lush oasis contrast.
- **Gym 18 Wyrmrest (`470–474`)** and **Crownhaven climax peaks (`498, 886, 963`)** feel visually anticlimactic (barren `1.4%` L2 orange-lava boxes and small flat starry-void pads instead of N's Castle / Distortion World / Sootopolis grandeur).

### Root Cause #8 — Rigid Grid-Locked Geometry, Ruler-Straight Stripes & Mirror Symmetry
- **Telemetry:** **204 non-OA maps** have `mirror_pct ≥ 25%` (up to `67.6%` on `635`, `66%` on legacy caves, `61%` on `426/429`, `58.2%` on `922 Skaldfast`).
- Edge-to-edge 0° horizontal cliff bands & 60–120t straight brick stripes (`140/146/147`, `681`, `690`, `693`, `698`, `700`, `773`, `811`, `861`, `880`); Lumen (`180/181/194`) backs cloned townhouse rows with flat 5–8t "roof wallpaper" slabs; `658 Lantern Isle` uses a polka-dot ocean rock grid; rectangular 90° bathtub ponds appear everywhere (including `643/722/782` of our own 8 bespoke OA caves!).

### Root Cause #9 — Empty Box Interiors, Greybox Vaults & 160 Flat Optional Side Caves
- **`940–945` Puzzle Vaults:** Literally `100%` bare (`L1=0%, L2=0%`) greybox rooms.
- **`36/100` Civic/House Interiors exceed `65%` bare:** `531 Fernveil Healing Lodge` is `90.6%` bare (`14/60`); `20×16` coastal homes (`104–107, 110, 123–126, 144, 148, 168`) are giant empty plank barns with ugly off-center black voids instead of cozy `10×9–13×10` chibi rooms.
- **152 Procedural OA Caves (`13/60` D-Tier):** 100% flat single-elevation ovals (`uniq_l0 == 12` — configured `pool` autotiles are dead unused code!), `73.7%` bare, `3.8%` L2, `0` fog/tone/pano, 4 kingdoms collapsed onto palette `'L'`.
- **Honest Self-Critique on Our 8 Bespoke OA Caves (`27–33/60` C-Tier):** Better than procedural, but **all 8 repeat the exact same straight north-terrace + central-bowl silhouette** (actually raising `mirror_pct` to `29.4%`!), use 90° `m.box` bathtub pools (`643/722/782`), put tan dirt in `667 Cinderhorn`, and lack fog/tone/catwalks/waterfalls.

### Root Cause #10 — Missing Warm-vs-Cool Atmospheric Lighting & Micro-Storytelling Vignettes
- Almost zero warm `2700K–3500K` golden glow pools under streetlamps, café awnings, hearth windows, or volcanic braziers against cool night/twilight/snow/cavern ambients (especially missed in Underveil `420–425`, Gloaming `440`, Lumen Lowlight `181`, Isenmar snow towns, and `Pell Playhouse 150–154`).
- Outdoor towns and plazas frequently scatter lone NPCs and symmetrical benches in open stone instead of 3×3–5×4 lived-in vignettes (dock crates, vista-facing benches, café clusters, laundry lines, conversing NPCs, overworld Pokémon interacting with props).

---

## 3. Prioritized 5-Wave World Uplift Roadmap (Highest Visual ROI First)

### Wave 0 — Emergency Surgical Fixes (Highest Impact-Per-Hour; Fixes 200+ Maps at Once)
1. **Fix literal broken/corrupted visual bugs:** `750/753` corrupted tavern + floating shadow bar, `730` white tree alpha boxes, `672` waterfalls landing on dry brick, `681/690/698/700` boulder/pebble scatter on roads & water, `541` sliced ship & floating waterfalls, `525` floating curtains, `698` sliced tree crowns, `527` seam, `528` vertical stripe, `160/167` detached waterwheels, `743/752` mint checkerboard glitch, `282 Verdance Mart` (`0` events), and recompile stale `Map261.rxdata`.
2. **Tileset value & material surgery (lifts ~250 maps in one shot!):**
   - Cool/darken `ts=52` snow & `742` ice by 12–18% with lavender-blue shadows (kill blinding white glare).
   - Darken `ts=55`/`ts=60` cream marble/brick by 15–20% and calm noisy mud/brick patterns (`400, 360, 420–425, 773, 811, 861, 880`).
   - Overhaul `ts=61`/`ts=59` flat `#FF6A00` lava into dark basalt-crusted magma with bright core & rim glow; add charred ash-scrub tall grass to replace lime-green Elowen grass in Ashkaar.
   - Fix `ts=53` neon-mint road-edge autotile seam halos.
3. **Global `depthkit.py` AO, cast-shadow & bridge-piling pass:** Eliminate `ao_tiles=0` across all 100+ zero-AO outdoor maps and add piers + water cast-shadows to every bridge.
4. **Ship 6–8 reusable `512×384` scrolling Parallax Panoramas:** Instantly cure `CAP-1` (Black/Star-Void Edge Leak) across Skyreach, Lumen/Cloudstair/Tetherline, Airship `733`, Cindervault/Caldera, Crownhaven climax peaks, and Sky/Chasm Gyms!

### Wave 1 — Worst D-Tier Rebuilds & Undersized Rooms (Biggest Embarrassment Eliminators)
1. **Rebuild the 4 undersized/black-void Pokémon Centers:** `611 Copperdune (15×11)`, `101 Ferrow's Landing (20×17)`, `121 Briarwick (20×17)`, `571 Frostwick` (45% black px) + expand `pckit.py` from 1 floorplan into 4–5 regional layouts (promote `461 Wyrmrest PC` to `25×18`).
2. **Emergency rebuild of the 15 D-Tier legacy story dungeons (`6–14/60`):** `644–645 Miasma`, `664–665 Cinderhorn`, `684–685 Grudgestone`, `680 Rootdeep`, `840 Blindwater`, `704–705`, `784–785`, and decorate the `100%`-bare `940–945` puzzle vaults.
3. **Rebuild D-Tier outdoor landmarks & shrines:** `530 Fernveil (11/60)`, `529 Tessa's Woodland Shrine (14/60)`, `531 Fernveil Healing Lodge (14/60, 90.6% bare)`, `666 Cinderhorn Caldera (15/60)`, `673`, `635`, `927 Cinder Cape Warfort (15/60)`, and `811 Smokestack Parade (15/60)`.

### Wave 2 — Late-Game Gym Overhaul (Lifting Gyms 6–18 to Match Gyms 1–4's A-Tier Craft)
1. **Overhaul the 5 worst Gyms first:** `430–434 Underveil (24/60)`, `470–474 Wyrmrest Final Gym 18 (26/60)`, `450–454 Gloaming (26/60)`, `270–274 Ironreach (26/60)`, `350–354 Lucent (27/60)`.
2. **Break all 3 forensic cross-gym clone pairs (`390↔450`, `313↔354`, `410↔430`) and the 14× Warden Arena blueprint:** Shrink empty `29×25` boxes into tight themed puzzle chambers (`L2 ≥ 15%`), add parallax/fog/stage-lighting (pushing `150–154 Pell Playhouse` straight to **S-Tier**!).

### Wave 3 — Route Compression, De-Cloning & Biome Identity
1. **Compress the ~16 bloated 36–62.5 screen treadmill routes by 35–45%** around memorable namesake setpieces (`720, 712, 721, 581, 592, 603, 662, 672, 692, 700, 701, 732, 740, 755, 773, 880`).
2. **De-clone Crownhaven (`480–499`), `790/800` routes, and `289/308/318/355` cruciform dungeons:** Remove the 19× repeated gold medallion, break horizontal wedding-cake symmetry, make climax peaks (`498, 886, 963`) genuinely towering and ruined.
3. **Fix biome & architecture mismatches:** Replace Tudor cottages in Duneholt (`200`) & Cindervault (`240`) with terracotta/basalt architecture; turn `621 Leach Canyons` & `632 Kneeling Stones` from green parks into genuine Ossarian canyons; delete Lumen's flat roof-wallpaper slabs (`180/181/194`).

### Wave 4 — Lighting, Interiors & Optional Side Caves Polish
1. **Universal warm-glow (`2700K` lamp/window halos) & subtle fog/sunbeam pass** across twilight/night/snow/cavern towns (`420–425`, `440`, `181`, Isenmar, Antumbra).
2. **Shrink bloated `20×16` empty plank houses** (`104–107, 123–126, 144, 148, 168`) into centered, cozy `11×9–13×10` chibi rooms with continuous north-wall dressing.
3. **Overhaul `gen_optional_areas.py` for the 160 OA caves:** Replace flat oval carving with 6 asymmetric multi-elevation archetypes (diagonal rivers, chasm bridges, winding cliff switchbacks, sinkhole shafts, flooded ruins, crystal crevices) + de-clone the 8 bespoke caves so none share the same north-terrace/bathtub-pool layout.

---

## 4. Detailed Domain Reports Index
Every single map's individual score (`/60`), tier, triggered Red-Flag Caps, exact visual faults spotted in full-map previews & `512×384` player-camera crops, and concrete map-specific fixes are archived in full:
- [Domain 1 — Elowen & Borderland Outdoors (23 maps)](map_audit/domain_1_elowen_borderland.md)
- [Domain 2 — Isenmar & Ossaria Outdoors (46 maps)](map_audit/domain_2_isenmar_ossaria.md)
- [Domain 3 — Nadir & Ashkaar Outdoors (41 maps)](map_audit/domain_3_nadir_ashkaar.md)
- [Domain 4 — Zenith & Lumen City Outdoors (28 maps)](map_audit/domain_4_zenith_lumen.md)
- [Domain 5 — Antumbra, Crownhaven & Endgame Outdoors (63 maps)](map_audit/domain_5_antumbra_crownhaven_endgame.md)
- [Domain 6 — All 88 Gym Rooms & 36 Pokémon Centers (124 maps)](map_audit/domain_6_gyms_and_pokecenters.md)
- [Domain 7 — Dungeons, Story Caves, Interiors & 160 Optional Side Caves (363 maps)](map_audit/domain_7_dungeons_interiors_oa_caves.md)
