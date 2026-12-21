# Deep Visual Art Study 02 — RMXP / Pokémon Essentials Fangame Craft
## Pokémon Rejuvenation v13.5/v14, Pokémon Desolation Ep 5–7, Pokémon Reborn E19.5 vs. Pokémon Prismfall (`ts=50–61`)

**Analyst:** Deep Visual Art Analyst B (RMXP / Pokémon Essentials Fangame Craft Specialist)  
**Date:** 2026-12-21  
**Methodology:** Direct visual inspection (`view_file`) of 22 real external screenshots from Pokémon Rejuvenation, Pokémon Desolation, and Pokémon Reborn E19.5 (official wikis, official Rebornevo devblogs, BigJRA E19.5 guide), direct visual inspection of 11 rendered Prismfall maps (`ts=50–61`) plus 2×/4× zoomed tileset & autotile contact sheets generated in `/tmp/art_study_b/crops/`, and Python pixel forensics across all 6 Prismfall tileset sheets, all 49 autotiles, and all 660 built `.rxdata` maps in `maps_out/Data/`. Zero guessing; every claim below is tied to a visually inspected image or a measured pixel/metadata readout.

---

## Executive Summary: The 6 Smoking Guns Separating Prismfall from Rejuvenation v13.5 / Desolation Parity

Prismfall already owns **six authentic, full-resolution Rejuvenation & Reborn tileset sheets** fused inside `maps_out/Graphics/Tilesets/PF Rejuv.png` (`Goldenleaf Forrest`, `Sheridan_2`, `Route 4`, `Kristiline Town (Frozen)`, Reborn `Route4`, `Aevium Past`), plus 11,200 custom tiles (`rj_custom.png`) and a verified 22-tile shadow/AO library in `mapgen/layouts/depthkit.py`. Yet visually, Prismfall's custom towns, cities, caves, snowlands, and volcanic maps still read as **procedural mapgen** rather than Jan/Zumi/Caz masterpieces. Pixel forensics uncovered **six exact, measurable root causes**:

1. **The "Calm Ground, Expressive Props" Law Is Broken by 2.4×–7.1×:**  
   In Rejuvenation (`Kristiline`, `West Gearen`, `Amethyst Cave`, `Sheridan_2` grass), Desolation (`Astraciel Wildwood`, `Blackview`, `Dusk Exterior`), and Reborn E19.5 (`Opal Ward`, `Agate Circus`), walkable ground surfaces sit at **tiny within-tile contrast (`std_L = 4.0–10.7`)** and calm 16×16 block roughness (`r25 = 4.2–10.7`). Prismfall's custom ground tiles scream beneath character sprites:
   - `PF lm_pave0..7` (Lumen City marble, `id=24367..24373, 26051..26054`): **`L = 183–187 ± 32–37`, `DR = 96.3–98.5`** (**7.1×** the `std_L` of Rejuvenation's `SH_GRASS` at `±4.7` and **5.0×** the `std_L` of Rejuvenation's own white paving `RJ White path2.png` at `±6.7`).
   - `PF Saltmere Cobbles.png`: **`std_L = 37.5`** (`DR` > 100) vs Rejuvenation's street gravel `RJ Gravel(G)` at **`std_L = 9.5`**.
   - `PF F_f0` (Thistledown Manor foyer checkerboard, `id=24035`): **`std_L = 76.6, DR = 195.4`**.
   - `PF180 Lumen Concourse` has ground-quartile roughness **`r25 = 21.7` (`r50 = 32.8`)**, more than **3× rougher** than Desolation (`r25 = 6.4–6.7`) and **2.4× rougher** than Rejuvenation's `West Gearen` (`r25 = 9.0`).

2. **Flagship Exterior Hubs Have 0.00% Cast Shadow & AO Deployment Despite Owning `depthkit.py`:**  
   A repo-wide scan of all **660 `.rxdata` maps** reveals that while `depthkit.py` verified 22 translucent shadow/AO tiles (`17093..17111`, `14429..14447`, `24033`, `25851`), **0% of Prismfall's headline outdoor hubs use them**: `Map100 Ferrow` (0), `Map120 Briarwick` (0), `Map140 Saltmere` (0), `Map160 Ebbmouth` (0), `Map180 Lumen Concourse` (0), `Map181 Lumen Lowlight` (0), `Map300 Rimeholt` (0), `Map527 Lacecliff` (0). Even worse, **`Map180 Lumen Concourse` paints opaque marble slabs (`24367..24376`, `26051..26054`) on BOTH Layer 0 and Layer 1 (`L1 = 85.8%` occupied!)**, leaving no free Layer-1 slot for ground-priority shadows! Meanwhile, every building in Rejuvenation `East Gearen`, `West Gearen`, and `Neo Gearen` casts a crisp 1–1.5 tile translucent east/south drop shadow under benches and walkways.

3. **5 Derived Water/Magma Autotiles Are Flat 1-Color MS-Paint Fills (`u = 1`, `std_L = 0.0`):**  
   In `mapgen/rcompose.py` (lines 95–112), `PF Salt Lake`, `PF Sea Cave`, `PF Cave Pool`, `PF Lock Water`, and **`PF Magma`** were derived by palette-swapping `RB Still water grey.png`, whose center 32×32 fill is a **single flat solid RGB pixel (`u=1`, `std_L=0.0`)**. Consequently, Cindervault Tap Chamber's molten magma pit (`Map255`) is a **static flat orange paint-bucket fill (`RGB=[240,122,40], std_L=0.0`)** even though a real 4-frame animated 16-color cellular `Lava.png` (`384×128, L=69.6±29.4`) sits in the exact same `Autotiles/` folder!

4. **Derived Road Autotiles Carry a "Radioactive Mint Halo" Across Biomes (Including the War Desert!):**  
   `PF Gravel Spring.png` copied `RJ DirtDark`'s bright pastel mint verge `(168, 216, 160)` and `(112, 200, 160)` (`L=195, H=115°`) onto grey gravel. Against Sheridan's darker olive grass (`RGB=[96,141,58], L=125.5, H=92°`), this creates a glowing **+70 luminance mint ring** around every path in `Map120 Briarwick`—and even more glaringly, **`Map926 The Glass Dunes` uses `PF Gravel Spring` inside a scorched desert**, painting neon mint-green grass rims onto tan sand! The exact same teal-mint verge bug appears on `PF Saltmere Cobbles.png` and `PF Saltmere Flags.png` (both visibly verified at 2× in `/tmp/art_study_b/crops/autotiles_2x_sheet.png`).

5. **Procedural Recoloring (`snowify` / `chalkify`) & High-Contrast Value Cliffs Fracture Material Harmony:**  
   - `rcustom.py:snowify()` boosts foliage greens to blinding white (`L~245`) while darkening rock to dark navy (`L~45`), exploding `PF aks_snow_cliff_face` (`id=18363`) to **`std_L = 86.7, DR = 190.1`** (2.5× the contrast variance of its Rejuvenation parent `ak_cliff_face` at `std_L = 34.6`).
   - `rcustom.py:chalkify()` skips green pixels on `akc_chalk_cliff_face` (`id=23365`), leaving vivid neon-olive moss (`p90S = 59.6%`) hanging off pale pink-white chalk cliffs.
   - `Map140 Saltmere` pairs Tidelock Gym's dark blue-grey lock stone (`23973/23974`, `L=68–70`) directly against Lumen marble (`24367`, `L=187`)—a **`ΔL = 117` luminance cliff** (Rejuvenation keeps road-to-sidewalk separation at `ΔL = 35–45`). Similarly, `Map180 Lumen Concourse` slams `lm_plaza0` (`L=209.8`) against `lm_road0` (`L=51.4`)—a **`ΔL = 158.4` cliff**!
   - `PF544 Brinecut Mine` uses near-black ceiling mass (`L=13–30`) against bright pink-white striped walls (`S_facem`, `L=125.6±50.8`), creating **`stdL = 66.9, DR = 194.7`**—double Rejuvenation `Amethyst Cave`'s harmonious plum-to-slate **`stdL = 32.8, DR = 101.3`**.

6. **Event-Layer Radial Lighting, Dappled Canopy Fogs, and Non-Repeating Architectural Silhouettes Are Missing Outdoors:**  
   Rejuvenation v13.5/v14 (`East Gearen`, `Neo High Rise`, `Goldenleaf`, `Sheridan`, `rj135_02`), Desolation (`Astraciel Wildwood`, `Keneph Bar`, `Dusk Exterior`, `Antique Shop`), and Reborn E19.5 (`Agate Circus`, `Opal Ward`) make RPG Maker XP feel like a modern indie RPG through **layered translucent event-layer glow sprites** (2–3 concentric warm halos over lanterns, windows, chandeliers), **dappled canopy shadow/leaf fog overlays**, **multi-tier organic cliffs (3–6 rows, never straight rulers)**, and **stepped asymmetrical rooflines with rooftop storytelling** (AC units, skylights, balconies with patio chairs, awnings, alleys). Prismfall actually began using radial lamp glows inside `Map171 Tidelock` and `Map546 Thistledown Manor`—but omitted them completely from exterior cities like `Map180 Lumen City` ("Ten Years of Light"!) and `Map140 Saltmere`.

---

## Part 1 — How Rejuvenation v13.5/v14, Desolation Ep 5–7, and Reborn E19.5 Achieve Visual Jaw-Drop in 3-Layer RMXP

RPG Maker XP only gives mappers **3 tile layers (`z=0, 1, 2`)**, a **tileset priority bit (`0..5`)**, **7 autotile slots per tileset**, **1 Panorama layer**, **1 Fog layer**, **Screen Tone (`R, G, B, Gray`)**, and **Event graphics** (which can use additive/translucent blending and arbitrary sprite sizes). Every jaw-dropping map in the Rebornevo trio exploits these exact constraints systematically.

### 1.1 Pokémon Rejuvenation v13.5 / v14 (Jan, Zumi, & Team)
Direct visual inspection of 11 official Rejuvenation maps (`East Gearen`, `West Gearen`, `Neo High Rise Rooftop`, `Neo Gearen Close-up`, `Axis High University`, `Goldenleaf Town`, `Sheridan Village`, `Kakori Village`, `Kristiline Town`, `Terajuma Jungle`, `Amethyst Cave`, `Valor Mountain`, `Akuwa Town`) reveals five signature craft pillars:

1. **Controlled Value Hierarchy & Quiet Ground Planes:**
   - In `rejuv_dev_05` (Neo Gearen close-up, 1:1 native pixels), the sidewalk uses soft silver-blue diagonal diamond pavers with a **within-tile luminance delta of only ~12–15 points**, separated from the slate-blue roadway (`ΔL ≈ 35–42`) by a clean 2px light curb + 1px dark shadow bevel.
   - In `rejuv_Goldenleaf_Town`, the warm autumn grass (`L ≈ 160–175`) sits *brighter* than the cool muted gravel roads (`L ≈ 135`), while dark timber roofs and multi-hue trees frame the street edges—the player sprite always sits on a calm, low-frequency plane (`r25 = 7.3–19.2`).
   - In `rejuv_Amethyst_Cave`, the cavern ceiling `mass` is **muted dusty rose-plum (`L ≈ 160`, `std_L = 6.2`)**, NOT pitch black (`L = 13`). That single choice keeps global dynamic range tight (`DR = 101.3`, `stdL = 32.8`), allowing the darker purple crystal-studded walls and deep crevices to read with sculptural 3D relief instead of collapsing into harsh black-vs-white silhouettes.
2. **Multi-Tier Organic Verticality (3–6 Stacked Terraces) & Color-Matched Mood States:**
   - `rejuv_Valor_Mountain` proves the power of **unified biome palette grading**: across Calm (warm sandstone + teal water), Angry (rosy-crimson cliffs + cellular orange-red magma), and Sad (glacier-blue cliffs + diagonal-sheen ice), the **entire cliff/bridge/stair/ceiling ramp shifts color temperature toward the central hazard**, selling reflected light without a single shader.
   - `rejuv_Goldenleaf_Town`, `rejuv_Sheridan_Village`, `rejuv_Kakori_Village`, and `rejuv_Akuwa_Town` never terminate a map with a flat 1-row cliff. Cliffs stack **3–6 tiers high** with ragged horizontal jogs, recessed alcoves holding individual trees/graves, waterfalls cutting cleanly through the rock, and timber bridges spanning gorges.
   - `rejuv_Neo_High_Rise_Rooftop` creates vertigo inside 2D RMXP by pairing **12-tile tall glass-windowed skyscraper walls** below 6 walkable rooftops linked by narrow steel catwalks—each rooftop telling its own micro-story (pool deck, concert stage, botanical park, café terrace, HVAC deck).
3. **Mandatory East/South Cast Drop Shadows on Layer 1 (`pri=0`):**
   - In `rejuv_East_Gearen_City`, `rejuv_West_Gearen_City`, and `rejuv_dev_05`, **every building, apartment block, wall, and elevated bridge** casts a crisp 1 to 1.5 tile translucent cool-grey drop shadow to its east (and/or south). Because the shadow sits at `pri=0` on Layer 1 (or between ground and props), benches, signs, and the player sprite render **on top of the shadow** cleanly.
   - In `rejuv_Terajuma_Jungle`, deep tree clusters receive dark translucent canopy-understory shadow fills (`L ≈ 25–40`), creating dramatic light-vs-shadow pockets that guide the eye toward the sunlit central river valley.
4. **4–5 Species Staggered Foliage Tapestry:**
   - Rejuvenation almost never paints a forest with one tree species. `Goldenleaf` mixes 5 autumn canopies (gold, amber, sage, rust-pink, pine); `Kristiline` mixes coral-pink, periwinkle-blue, orchid-purple, and seafoam trees; `Axis High University` mixes pink cherry, emerald oak, deep spruce, and jade broadleaf; `Akuwa` mixes pink blossom, teal broadleaf, mint oak, and dark spruce. Trees tuck right up against building walls and cliff lips so buildings feel embedded in the world.
5. **Non-Repeating Architectural Silhouettes & Rooftop Depth:**
   - Compare `rejuv_East_Gearen_City` / `rj234` (in `compare_140_vs_rejuv234_r3.png`) against Prismfall's `Saltmere` and `Lumen Concourse`: Rejuvenation buildings vary in **width, height (1 to 5 stories), setback depth, roof profile (gable, flat parapet, stepped annex, raised deck)**, and rooftop props (AC units, twin silos, skylights, satellite dishes, patio tables, rooftop trees).

### 1.2 Pokémon Desolation Ep 5–7 (Caz, Ruby, Posty, Twoslashes)
Direct inspection of 10 official Desolation screenshots (`deso_dev_03` Dusk Exterior, `04` Lab, `06` Antique Shop, `07` Clinic, `08` Keneph Resort Bar, `deso_ld_00/02/04/06` Astraciel Wildwood, `deso_imm_00` Blackview Rain) plus Desolation's own published tutorial (*"The Art of Level Design: A Step-by-Step Tutorial"*, `rebornevo.com/deso/desodev/records/the-art-of-level-design-a-step-by-step-tutorial-r22/`) reveals Desolation's distinct superpower—**atmospheric cohesion and cozy environmental storytelling**:

1. **Unified Dusk/Mood Palette & Ultra-Low Ground Roughness (`r25 = 6.4–6.7`):**
   - Desolation intentionally lowers global luminance (`meanL = 61.5–91.6` outdoors, `34.4` in bars) and wraps outlines in **warm burgundy-plum or cool slate-indigo** (`blk% = 0.00–0.10%`!).
   - Ground tiles in `Astraciel Wildwood` and `Dusk Exterior` have **`r25 = 6.6–6.7`** (almost flat matte color punctuated only by 3-pixel grass ticks), so the player sprite, flowers, mushrooms, and wooden lanterns leap off the screen.
2. **Event-Layer Stepped Radial Glows & Dappled Canopy Shadows:**
   - In `deso_ld_00` (`Astraciel Wildwood`), wooden path lanterns emit **2-ring translucent warm cream/peach halos** spanning 4×4 tiles directly *over* both grass and adjacent tree crowns (`Always on Top` / high-Z Event sprite with partial opacity or Additive blend).
   - In `deso_dev_03`, diagonal **dappled tree-canopy shadows and drifting leaves** (tiled `Fog` graphic with slow `sx/sy` scroll) sweep across rooftops, walls, and ground alike, instantly unifying disparate sprites into one living forest lighting pass.
   - In `deso_imm_00` (`Blackview City`), wet charcoal herringbone paving (`meanS = 18.9%`, `r25 = 6.4`) + rain particle streaks + ground splash animations + recessed concrete canal lip create instant noir atmosphere.
3. **Asymmetrical, Lived-In Interior Coziness (`deso_dev_06`, `07`, `08`):**
   - Look at `deso_dev_06` (Antique Shop): L-shaped asymmetrical room silhouette (NOT a plain rectangle!), pale warm plank floor with faint mortar seams (`r25 = 11.3`), rich muted slate-teal runner rug, and **lived-in prop clutter**—framed paintings leaned diagonally against bookshelves, stray letters and teacups on desks, grandfather clock, antique globe, potted jars, and crisp wall-base shadow strips.
   - Look at `deso_dev_08` (Keneph Resort Bar): deep indigo-plum stone tiles + warm peach-gold neon wall sign + booth seating + soft radial ambient light pools.
4. **Primary-Source Desolation Mapping Workflow (from `deso_ld_text.txt`):**
   - **Never align trees in Gen-3 rectangular rows** (*"unlike the original Gen 3 games how they just perfectly line up, I really am not a fan of it... it's a bit tacky"* — always stagger bottom trunks organically first, then add overlapping crowns).
   - **Always design transition biomes** between contrasting areas by blending trees/vegetation from both tilesets progressively across the map.
   - **Always run an "Out-of-Bounds Abyss Check"** hugging all 4 map borders so the player never sees black map-edge void outdoors (whereas indoors, black void frames intimate spaces—and multi-room maps must pad spacing so adjacent interiors never peek into the 512×384 viewport).

### 1.3 Pokémon Reborn E19 / E19.5 (Amethyst, Cass, & Team)
Direct visual inspection of `reborn_e19_06` (`Agate Circus`), `reborn_e195_hidden001` (`Opal/Peridot Ward`), and `reborn_e195_hidden015` (`Obsidia Slums`) reveals Reborn's mastery of **tonal restraint and narrative decay**:

1. **Extreme Saturation Discipline (`meanS = 15.8–18.4%`, `p90S = 25.0%`):**
   - In `Opal Ward` (`reborn_e195_hidden001`), Reborn strips urban saturation down to **`meanS = 15.8%`** (`meanL = 95.6 ± 35.2, DR = 118.5`). Because the city itself is muted slate, rusted brick, and murky olive-tan canal water, **any colorful NPC, Pokémon sprite, glowing crystal, or restored park patch becomes an immediate focal magnet**.
2. **Layered Micro-Decal Storytelling on Layer 1/2:**
   - Reborn breaks up repeating city blocks using sparse Layer-1/2 overlays: shattered glass sparkles, wall cracks, rusted chain-link infill between buildings, manhole covers, crumpled newspapers, graffiti tags, busted windows, and rubble piles—never repeating the same decal on a rhythmic grid.
3. **Nighttime Event-Layer Lamp Halos + Ground Vignettes (`Agate Circus`):**
   - `reborn_e19_06` combines **3-ring concentric lamp glow sprites** (`blend_type = Add` / translucent white-lavender over purple dusk ground) with **soft dark shadow halos tucked under booths, fences, and carnival games**, yielding `r25 = 4.2, r50 = 6.7`—calm, legible, and glowing.

---

## Part 2 — Quantitative Pixel Forensics: Reference Games vs. Prismfall (`ts=50–61`)

### 2.1 Whole-Scene Comparative Forensics (Real Reference Maps vs. Prismfall Rendered Maps)
All metrics computed via Python (`numpy` / `PIL`, Rec.709 luminance `L = 0.2126R + 0.7152G + 0.0722B`, HSV saturation `S%`, `DR = p95(L) - p05(L)`, `r25/r50/r75` = 25th/50th/75th percentile of 16×16-pixel block `std(L)`, excluding pure-black void `L ≤ 8`):

| Scene / Map | Resolution | `meanL` | `stdL` | `DR` (p95−p05) | `meanS%` | `p90S%` | `blk%` | `wht%` | `r25` (Ground Roughness) | `r50` (Median) | `r75` (Detail) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **REJUV East Gearen City** | 2400×1271 | 112.4 | 47.8 | 165.9 | 24.1 | 55.7 | 0.13 | 0.19 | 18.5 | 28.0 | 46.3 |
| **REJUV West Gearen City** | 1472×1856 | 115.7 | 40.3 | 146.1 | 21.8 | 44.7 | 0.10 | 0.07 | **9.0** | 20.5 | 39.1 |
| **REJUV Neo Close-up** | 471×484 | 160.8 | 41.2 | 128.9 | 24.0 | 49.7 | 0.00 | 0.63 | **10.7** | 26.1 | 40.9 |
| **REJUV Goldenleaf Town** | 1184×1088 | 145.0 | 45.2 | 153.2 | 47.6 | 73.8 | 0.01 | 0.00 | 16.9 | 35.6 | 45.5 |
| **REJUV Sheridan Village** | 1152×2176 | 146.1 | 71.9* | 221.5* | 44.5 | 71.4 | 0.01 | 20.3* | **7.3** | 30.1 | 44.8 |
| **REJUV Kakori Village** | 1139×741 | 123.0 | 40.3 | 117.6 | 39.2 | 53.3 | 0.03 | 0.06 | 19.2 | 31.9 | 38.7 |
| **REJUV Kristiline Town** | 1847×1381 | 141.0 | **37.8** | **118.8** | 47.0 | 67.6 | 0.00 | 0.04 | **7.9** | **13.1** | 30.1 |
| **REJUV Amethyst Cave** | 1520×1040 | 142.9 | **32.8** | **101.3** | 30.1 | 39.7 | 0.00 | 0.32 | **6.2** | **6.2** | 21.0 |
| **REJUV Valor Mountain** | 800×2160 | 112.7 | 44.4 | 129.0 | 50.2 | 75.6 | 0.28 | 0.01 | 12.3 | 16.9 | 33.1 |
| **DESO Exterior Dusk** | 1511×1127 | 61.5 | **30.2** | **103.9** | 48.7 | 72.2 | 0.10 | 0.00 | **6.6** | **11.4** | 21.0 |
| **DESO Astraciel Wildwood** | 1513×1133 | 91.6 | **32.2** | **97.2** | 36.9 | 55.9 | 0.00 | 0.00 | **6.7** | **10.5** | 15.7 |
| **DESO Blackview Rain** | 1024×768 | 65.1 | 39.0 | 105.1 | **18.9** | 58.4 | 2.42 | 1.96 | **6.4** | **13.4** | 18.2 |
| **DESO Antique Shop** | 2034×1526 | 126.5 | 56.7 | 154.4 | 28.9 | 36.7 | 0.00 | 0.01 | **11.3** | **15.4** | 40.8 |
| **DESO Keneph Resort Bar** | 2030×1518 | 34.4 | 39.6 | 112.3 | 75.9 | 100.0 | 0.06 | 0.00 | **0.4** | **5.5** | 19.3 |
| **REBORN E19.5 Opal Ward** | 2863×665 | 95.6 | **35.2** | **118.5** | **15.8** | **25.0** | — | — | **10.5** | **15.5** | 28.4 |
| **REBORN E19.5 Slums** | 1650×1085 | 30.9 | **31.8** | **81.0** | **18.4** | 46.7 | — | — | **1.1** | **14.0** | 19.2 |
| **REBORN Agate Circus (top 72%)** | 772×423 | 66.3 | 45.8 | 153.1 | 37.6 | 60.3 | — | — | **4.2** | **6.7** | — |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **PF100 Ferrow (ts=51)** | 2176×1920 | 115.1 | 45.2 | 165.2 | 50.7 | 71.5 | 0.05 | 0.00 | 8.5 | 21.4 | 31.4 |
| **PF120 Briarwick (ts=50)** | 2304×2048 | 102.7 | 42.3 | 143.3 | 58.3 | 72.7 | 0.00 | 0.02 | 12.9 | 22.5 | 31.1 |
| **PF140 Saltmere (ts=55)** | 2816×2304 | 126.0 | **60.7** | **179.0** | 30.7 | 66.7 | 0.08 | 0.01 | **16.7** | **28.7** | 41.0 |
| **PF160 Ebbmouth (ts=52)** | 1920×1728 | **162.1** | **70.4** | **199.4** | 28.2 | 72.7 | 0.00 | 0.11 | 8.3 | 16.5 | 48.8 |
| **PF171 Tidelock (ts=58)** | 960×832 | 78.3 | 48.7 | 164.5 | 22.8 | 42.3 | **7.53** | 0.01 | 9.3 | 24.3 | 32.5 |
| **PF180 Lumen Concourse (ts=60)** | 3072×2304 | 127.2 | **70.3** | **201.4** | 30.8 | 71.7 | 0.00 | 0.00 | **21.7** | **32.8** | 46.1 |
| **PF181 Lumen Lowlight (ts=60)** | 1920×1408 | 108.8 | **63.6** | **203.1** | 26.5 | 56.5 | 0.00 | 0.00 | **19.7** | **24.5** | 36.4 |
| **PF255 Tap Chamber (ts=61)** | 864×672 | 47.7 | 42.4 | 135.1 | 52.3 | 82.6 | 0.00 | 0.00 | 8.6 | 11.6 | 26.1 |
| **PF300 Rimeholt (ts=52)** | 1472×1280 | **173.8** | **66.0** | **191.9** | 24.4 | 55.6 | 0.00 | 0.02 | 8.0 | 14.9 | 47.9 |
| **PF527 Lacecliff (ts=56)** | 4480×2048 | 138.6 | 46.0 | 155.5 | 52.2 | 72.7 | 0.00 | 0.01 | 8.1 | 16.7 | 34.8 |
| **PF544 Brinecut Mine (ts=57)** | 1536×1216 | 106.1 | **66.9** | **194.7** | 21.0 | 40.9 | 1.17 | 0.00 | 9.7 | **19.3** | 37.4 |
| **PF546 Thistledown Manor (ts=59)** | 1792×1280 | 56.9 | 53.3 | 167.7 | 42.3 | 55.2 | **14.81** | 0.00 | 1.9 | **22.6** | 33.6 |
| **PF926 Glass Dunes (ts=56)** | 1920×1536 | 144.9 | **58.5** | 168.8 | 42.2 | 64.6 | 0.48 | 0.04 | 9.9 | 18.6 | 37.3 |

*\*Note: `REJUV Sheridan` wiki composite includes white outer padding margins (`wht%=20.3%`), inflating its raw `stdL/DR`; its walkable ground quartile `r25=7.3` reflects the true in-map grass.*

**Key Quantitative Takeaways:**
- **Reference target envelope:** Rejuvenation, Desolation, and Reborn E19.5 maps live inside **`stdL = 30–48`**, **`DR = 97–166`**, and **`r25 = 4.2–11.3`** (calm ground!).
- **Prismfall overshoot:** Prismfall's custom-art hubs (`Saltmere`, `Lumen Concourse`, `Lumen Lowlight`, `Ebbmouth`, `Rimeholt`, `Brinecut`) blow straight past that envelope into **`stdL = 60.7–70.4`** and **`DR = 179–203`**—with `Lumen Concourse` hitting **`r25 = 21.7, r50 = 32.8`**, the noisiest urban ground plane in the entire dataset. Notice that Prismfall's **best-behaved maps** (`PF100 Ferrow`: `stdL=45.2, r25=8.5`; `PF120 Briarwick`: `stdL=42.3`; `PF527 Lacecliff`: `stdL=46.0, r25=8.1`) are the exact maps that rely most heavily on authentic Rejuvenation ground tiles!

---

### 2.2 Whole-Sheet & Sub-Part Forensics (`maps_out/Graphics/Tilesets/` & `PF Rejuv.png`)

| Tileset / Part | Dimensions / Rows | Coverage | `meanL ± stdL` | `DR` | `meanS%` | `p90S%` | `blk%` | Semi-Alpha px | Notes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `PF Rejuv.png` — **`gl`** (`Goldenleaf Forrest`) | rows 0..555 (4448t) | 48.9% | 100.6 ± 53.2 | 165.0 | 45.5% | 78.0% | 3.28% | 5,056 | Authentic Rejuv autumn town/forest |
| `PF Rejuv.png` — **`sh`** (`Sheridan_2`) | rows 556..805 (2000t) | 48.7% | 97.9 ± 60.0 | 187.9 | 49.4% | 75.0% | 3.47% | 880 | Authentic Rejuv spring village/cliffs |
| `PF Rejuv.png` — **`ak`** (`Route 4`) | rows 806..989 (1472t) | 52.9% | 116.7 ± 58.1 | 184.3 | 36.1% | 67.1% | 1.08% | 2,766 | Authentic Rejuv coastal cliffs/trees |
| `PF Rejuv.png` — **`kf`** (`Kristiline Frozen`) | rows 990..1257 (2144t) | 60.5% | 138.0 ± 66.0 | 200.4 | 29.5% | 53.1% | 0.08% | 4,292 | Authentic Rejuv frozen town |
| `PF Rejuv.png` — **`rb4`** (Reborn `Route4`) | rows 1258..1388 (1048t) | 24.1% | 124.9 ± 60.8 | 185.5 | 23.9% | 45.7% | 0.66% | 1,706 | Authentic Reborn mountain/pines |
| `PF Rejuv.png` — **`ap`** (`Aevium Past`) | rows 1389..2169 (6248t) | 65.3% | 112.0 ± 56.9 | 190.5 | 35.4% | 68.0% | 3.52% | 11,870 | Authentic Rejuv city/shadow tiles |
| `PF Rejuv.png` — **`pf`** (`rj_custom.png`) | rows 2170..3569 (11200t) | 58.4% | 109.1 ± **64.0** | **206.4** | 41.4% | 70.7% | 0.71% | **37,212** | Prismfall procedural/drawn kits (`rdraw/tdraw/cdraw/mdraw/ldraw/ndraw/gdraw`) |
| `PF Rejuv Halls.png` (`ts=54`) | 256×11552 (361r) | 62.6% | 92.8 ± 68.1 | 226.0 | 30.6% | 62.0% | **8.90%** | ~16,200 | High pure-black outline/void share |
| `Prismfall City.png` (`ts=33`) | 256×93856 (2933r) | 60.8% | 136.1 ± 69.3 | 221.8 | 30.2% | 68.1% | 2.27% | ~228,148 | Legacy Tectonic/Gearen mix |
| `Prismfall Interior.png` (`ts=34`) | 256×33440 (1045r) | 56.5% | 113.1 ± 70.0 | 237.3 | 25.8% | 62.5% | **7.26%** | ~112,404 | 96 interiors, 0% shadow tiles |
| `Prismfall Outside.png` (`ts=30`) | 256×32928 (1029r) | 78.1% | 154.6 ± 73.6 | 205.5 | 24.3% | 66.7% | 2.18% | ~193,912 | Legacy Tectonic outside |
| `Prismfall Wilds.png` (`ts=40`) | 256×90400 (2825r) | 69.2% | 144.8 ± 69.2 | 212.3 | 25.1% | 58.4% | 2.36% | ~466,520 | Legacy wilds composite |

**Pixel-Grid Discipline Win:** Across **all 40+ sampled tiles** in `PF Rejuv.png` (`gl/sh/ak/kf/rb4/ap/pf`), `mixel_pct = 0.0%`! Prismfall's 16px-logical → 2× nearest-neighbor pipeline in `rdraw/tdraw/cdraw/mdraw/ldraw/ndraw/gdraw` keeps crisp 2× pixel art everywhere except TWO legacy autotiles: **`Lavafall.png` (`mixel_pct = 98.4%, u = 116, semiA = 833` — blurry bilinear-scaled 1× soup!)** and `RJ KristilineWatersFrozen.png` (`2.7%` mixel on shoreline froth).

---

### 2.3 Tile-by-Tile Forensics Across Prismfall Tilesets (`ts=52, 53, 55, 56, 57, 58, 59, 60, 61`)

#### A. Ground Tiles (Rejuvenation Baseline vs. Prismfall Custom)
| Tile Label | Composite ID (Row, Col) | `meanL ± stdL` | `DR` | Mean RGB | `H°` | `meanS%` | `u` | Verdict |
|---|---|---:|---:|---|---:|---:|---:|---|
| **REJUV `sh_grass_646`** | `5094` (r588, c6) | **125.5 ± 4.7** | **12.1** | `[96, 141, 58]` | 92.4° | 58.9% | 12 | **GOLD STANDARD:** Calm, warm olive-spring grass. |
| **REJUV `ap_road_384`** | `11496` (r1389, c0) | **122.5 ± 4.0** | **0.0** | `[94, 137, 62]` | 94.6° | 55.2% | 4 | **GOLD STANDARD:** Ultra-calm ground base. |
| **REJUV `kf_snow_2475`** (`ts=52`) | `10395` (r1251, c3) | **241.9 ± 8.0** | 20.5 | `[238, 243, 247]` | 201.6° | 3.6% | 2 | **WARNING:** Ultra-high luminance (`241.9`) causes snow glare unless broken up by packed paths (`L=214`) & tree shadows! |
| **PF `gr_dark00`** (`ts=55/50`) | `20299` (r2489, c3) | 99.0 ± 6.1 | 0.2 | `[52, 119, 45]` | 115.0° | 63.1% | 4 | **GOOD:** Calm shaded turf, though hue shifts +22.6° cooler than `SH_GRASS`. |
| **PF `S_f0`** (Salt Cave floor, `ts=57`) | `23601` (r2902, c1) | 61.7 ± 9.0 | 17.1 | `[64, 59, 86]` | 250.1° | 32.0% | 5 | **WAIT:** `S_f0` is cool plum-slate (`L=61.7`), while `S_floorpatch_00` (`23617`) jumps to `L=138.4 ± 28.3` (`ΔL=+76.7`!) creating harsh speckled blotches in Brinecut. |
| **PF `L_f0`** (Slate Cave floor, `ts=57`) | `23700` (r2914, c4) | 61.1 ± 6.8 | 17.7 | `[53, 62, 72]` | 211.3° | 25.8% | 5 | **GOOD:** Calm, moody dark wet slate. |
| **PF `E_f0`** (Earth Cave floor, `ts=57/61`) | `23799` (r2926, c7) | 81.1 ± 11.7 | 37.1 | `[103, 77, 56]` | 27.1° | 46.6% | 5 | **PASSABLE:** Slightly high DR (`37.1`); soften darkest pebble specks by +12L. |
| **PF `T_f0..2`** (Locks floor & **Saltmere street**, `ts=58/55`) | `23972..23974` (r2948, c4–6) | 68.2–70.9 ± 13.3–14.8 | 38.2 | `[57, 70, 86]` | 212.6° | 33.6% | 5 | **MISUSED IN `Map140`:** Good wet lock-hall stone, but dark `L=69` creates a **`ΔL=117` cliff** against `Map140`'s `lm_pave0` plaza (`L=187`)! |
| **PF `F_f0`** (Manor foyer marble, `ts=59`) | `24035` (r2956, c3) | 119.2 ± **76.6** | **195.4** | `[121, 119, 120]` | 235.7° | 14.7% | 22 | **CRITICAL DEFECT:** Screaming black-and-white checkerboard (`DR=195.4`). |
| **PF `H_f0`** (Manor gallery wood, `ts=59`) | `24056` (r2959, c0) | 48.8 ± **21.8** | **62.4** | `[79, 42, 28]` | 15.0° | 63.8% | 4 | **NOISY:** Dark walnut boards have overly deep plank seams (`DR=62.4`). |
| **PF `lm_pave0..7`** (Lumen marble, `ts=60/55`) | `24367..24373`, `26051..26054` | **183–187 ± 32–37** | **96.3–98.5** | `[185, 184, 183]` | 224.2° | 4.8% | 22 | **CRITICAL DEFECT (#1 PRIORITY):** 4px dark mortar grid + bright white bevels = 7.1× noisier than Rejuv grass & 5× noisier than `RJ White path2`! |
| **PF `lm_plaza0`** (Lumen plaza, `ts=60`) | `24376` (r2999, c0) | **209.8** ± 16.7 | 47.2 | `[218, 209, 193]` | 37.8° | 11.8% | 19 | **TOO BRIGHT:** `L=210` clips character readability & clashes (`ΔL=158`) with `lm_road0`. |
| **PF `lm_road0`** (Lumen basalt, `ts=60`) | `24375` (r2998, c7) | **51.4 ± 24.6** | 53.4 | `[49, 51, 62]` | 229.8° | 24.2% | 5 | **TOO DARK + HIGH MORTAR:** `L=51` vs `L=187` sidewalk creates a 135-point luminance abyss! |
| **PF `gd_g0`** (Glass Dunes floor, `ts=56`) | `23059` (r2834, c3) | **40.4 ± 19.3** | 49.2 | `[19, 47, 43]` | 178.3° | 63.5% | 38 | **STARK:** Dark black-green glass (`L=40`) against pale sand (`L=208`) = `ΔL=168` cliff. |

#### B. Cliff & Wall Face Forensics (Rejuvenation Baseline vs. Prismfall Derived/Custom)
| Cliff / Wall Tile | Composite ID | `meanL ± stdL` | `DR` | Mean RGB | `H°` | `meanS%` | `p90S%` | Verdict |
|---|---|---:|---:|---|---:|---:|---:|---|
| **REJUV `sh_cliff_face`** | `6097` | **104.1 ± 24.4** | **67.8** | `[147, 97, 50]` | 29.0° | 67.0% | 73.6% | **GOLD STANDARD:** Tight 5-tone chunky ochre rock. |
| **REJUV `ak_cliff_face`** | `6913` | **95.9 ± 34.6** | **96.1** | `[94, 100, 63]` | 43.0° | 44.2% | 59.6% | **GOLD STANDARD:** Mossy coastal brown-grey cliff. |
| **PF `shs_snow_cliff_face`** (`ts=52`) | `18323` | 92.2 ± 15.5 | 44.5 | `[80, 93, 121]` | 220.7° | 34.0% | 34.5% | **GOOD:** Smooth cool slate-blue snow cliff body (lip `18315` has `stdL=54.7, DR=154.9` — slight edge harshness). |
| **PF `aks_snow_cliff_face`** (`ts=52`) | `18363` | 148.0 ± **86.7** | **190.1** | `[142, 149, 159]` | 222.1° | 15.6% | 33.7% | **CRITICAL DEFECT:** `snowify()` blasts green overhang to `L=245` while crushing rock to `L=45` (`stdL=86.7`!). |
| **PF `akc_chalk_cliff_face`** (`ts=56`) | `23365` | 127.7 ± 28.6 | 84.1 | `[115, 134, 104]` | **143.6°** | 32.1% | **59.6%** | **COLOR BUG:** Un-recolored vivid olive-green grass streaks (`H=144°`) hang down white chalk cliffs. |
| **PF `qy_f1m0` / `rw_f1m0`** (`ts=55`) | `20207` | 98.7 ± **44.3** | **128.4** | `[108, 96, 102]` | 303.3° | 13.9% | 14.8% | **HIGH MORTAR CONTRAST:** Thick dark purple-grey mortar lines double Rejuv's cliff `stdL`. |
| **PF `S_facem`** (Salt Mine cliff, `ts=57`) | `23583` | 125.6 ± **50.8** | **147.0** | `[145, 118, 145]` | 296.4° | 25.7% | 32.6% | **STRIPED:** Horizontal strata jump 147 luminance points per 4px band. |
| **PF `E_facem`** (Earth Cave cliff, `ts=57/61`) | `23781` | 74.0 ± **43.1** | **132.3** | `[100, 69, 48]` | 18.1° | 51.6% | 56.4% | **TOO HIGH CONTRAST:** Voronoi crevices hit `(58,38,34)` while highlights hit `(220,192,146)` (`DR=132` vs `sh_cliff` `DR=68`). |
| **PF `gdc_facem`** (Glass Dune cliff, `ts=56`) | `23163` | 38.1 ± 32.6 | **111.6** | `[20, 44, 40]` | 184.0° | 68.0% | 76.9% | **BARCODE ARTIFACT:** Vertical neon-teal/lime specular stripes on near-black wall. |

#### C. Autotile Forensics (Road, Snow, Water, Lava)
| Autotile File | Size | Center `L ± stdL` | Center `S%` | Center `H°` | `u` | Edge `L` / `S%` | Mixel% / SemiA | Verdict |
|---|---|---:|---:|---:|---:|---|---:|---|
| **`RJ DirtDark.png`** (`ts=50/51/53/55/56/60`) | 96×128 | 135.4 ± 5.0 | 23.2% | 34.9° | 5 | 169.5 / 26.2% | 0% / 0 | **VERGE MISMATCH:** Mint verge (`L=195`) clashes on dark olive `SH_GRASS` (`L=125`). |
| **`RJ Gravel(G).png`** (`ts=53`) | 96×128 | 137.6 ± 9.5 | 5.9% | 33.3° | 5 | 137.8 / 22.3% | 0% / 0 | **GOLD STANDARD (Autumn):** Calm gravel (`stdL=9.5`) + matching ochre verge. |
| **`PF Gravel Spring.png`** (`ts=50/51/55/56/60`) | 96×128 | 137.6 ± 9.5 | 5.9% | 33.3° | 5 | **149.0** / 16.4% | 0% / 0 | **CRITICAL VERGE BUG:** Neon mint rim `(168,216,160)` glows on `SH_GRASS` AND appears inside the **Glass Dunes desert (`Map926`)**! |
| **`RJ White path2.png`** (unused!) | 96×128 | **220.8 ± 6.7** | 3.9% | 210.0° | 3 | 219.9 / 4.2% | 0% / 0 | **GOLD STANDARD:** Proof that bright stone paving needs `stdL < 7`, NOT `33.5`! |
| **`PF Packed Snow.png`** (`ts=52`) | 96×128 | 213.7 ± 8.2 | 10.2% | 228.6° | 4 | 215.3 / 9.7% | 0% / 0 | **GOOD:** Clean `-28L` step below `kf_snow_2475` (`241.9`); slight violet cast (`228.6°`), shift to `208–215°` ice-blue. |
| **`PF Saltmere Cobbles.png`** (`ts=55`) | 96×128 | 140.1 ± **37.5** | 14.2% | 30.3° | 5 | 152.6 / **26.1%** | 0% / 0 | **DOUBLE DEFECT:** Screaming mortar contrast (`stdL=37.5`) + **neon teal-mint grass verge** `(63,176,136)`/`(136,216,184)`! |
| **`PF Saltmere Flags.png`** (`ts=55`) | 96×128 | 182.8 ± **21.4** | 23.5% | 38.1° | 3 | 179.8 / **28.5%** | 0% / 0 | **VERGE BUG:** Warm sandstone flags surrounded by **aqua-mint grass rim**! |
| **`RJ Ocean.png`** (`ts=51/55/56`) | 768×128 | 120.8 ± 7.3 | 66.7% | 217.6° | 2 | 121.4 / 66.3% | 0% / 0 | **GOOD:** Animated 8-frame ocean wave pattern. |
| **`RJ Sea deep.png`** (`ts=51/52/55–61`) | 768×128 | 96.6 ± 9.0 | 70.9% | 216.2° | 2 | 98.8 / 70.5% | 0% / 0 | **GOOD:** Clean `-24L` depth step below `RJ Ocean`. |
| **`PF Frozen Pond.png`** (`ts=52`) | 96×128 | 234.0 ± 5.1 | 10.5% | 204.0° | 2 | 193.5 / 22.3% | 0% / 0 | **GOOD:** Crisp 16-periodic diagonal ice sheen (`_ice()`). |
| **`PF Salt Lake.png`** (`ts=57`) | 96×128 | **206.1 ± 0.0** | 32.4% | 173.3° | **1** | 172.4 / 30.4% | 0% / 0 | **CRITICAL DEFECT:** Flat 1-color mint paint-bucket fill (`stdL=0.0`), zero ripple/shimmer! |
| **`PF Sea Cave.png`** (`ts=57/58`) | 96×128 | **102.4 ± 0.0** | 62.5% | 189.0° | **1** | 72.6 / 53.5% | 0% / 0 | **CRITICAL DEFECT:** Flat 1-color teal fill (`u=1, stdL=0.0`). |
| **`PF Cave Pool.png`** (`ts=57–61`) | 96×128 | **111.5 ± 0.0** | 53.3% | 202.5° | **1** | 78.3 / 52.2% | 0% / 0 | **CRITICAL DEFECT:** Flat 1-color blue fill (`u=1, stdL=0.0`). |
| **`PF Lock Water.png`** (`ts=58`) | 96×128 | **69.2 ± 0.0** | 63.0% | 210.0° | **1** | 63.8 / 47.2% | 0% / 0 | **CRITICAL DEFECT:** Flat 1-color navy fill (`u=1, stdL=0.0`). |
| **`PF Magma.png`** (`ts=61`) | 96×128 | **141.2 ± 0.0** | 83.3% | 24.6° | **1** | 80.5 / 59.3% | 0% / 0 | **CRITICAL DEFECT:** Flat 1-color static orange rectangle (`RGB=[240,122,40], stdL=0.0`)! |
| **`Lava.png`** (in `Autotiles/`, unused by `ts=61`!) | 384×128 | **69.6 ± 29.4** | 95.4% | 4.0° | **16** | 53.7 / 47.1% | 0% / 0 | **GOLD STANDARD ALREADY ON DISK:** 4-frame animated cellular magma (`u=16`)! |
| **`Lavafall.png`** (`ts=30/33/40`) | 480×128 | 85.5 ± 23.0 | 100.0% | 11.9° | **116** | 82.3 / 100% | **98.4% / 833** | **MIXEL DEFECT:** Blurry non-pixel-art 1× asset (98.4% mixels). |

---

## Part 3 — Exact RMXP Craft Architecture: Procedural Mapgen vs. Jan / Zumi / Caz / Amethyst

### 3.1 The 3-Layer + Event + Fog + Panorama Stack Discipline

| RMXP Layer / Channel | What Jan / Zumi / Caz / Amethyst Put Here | What Prismfall Currently Does (Audit Findings) |
|---|---|---|
| **Panorama** (behind Layer 0) | Distant horizon skies, valley mist, ocean depths, skyscraper canyons beneath transparent Layer-0 voids (`Neo High Rise`, cliff overlooks). | `maps_out/Graphics/Panoramas/` **does not even exist!** `rcompose.py:332` hardcodes `panorama=''` for all tilesets 50–61. |
| **Layer 0 (`z=0`, Ground)** | Base terrain ONLY (grass, calm stone paving, water, deep cavern floor, dark mass). Never duplicated onto Layer 1. | `Map180 Lumen Concourse` duplicates `lm_pave0..7` onto **BOTH Layer 0 AND Layer 1** (`L1=85.8%` full!), blocking shadow placement. |
| **Layer 1 (`z=1`, Mid / Ground Overlays)** | Road/dirt autotiles, **translucent cast drop shadows (`pri=0`)**, **wall-base & cliff-base AO strips (`pri=0`)**, curb/gutter trim, puddles, wall cracks, fallen leaves, lower building walls & tree trunks (`pas=15`). | Repo-wide audit of **660 maps**: `ts=50` (0/1), `ts=51` (0/3), `ts=52` (9/32 = 28.1%), `ts=55` (9/40 = 22.5%), `ts=34` (0/96 = 0%), `ts=54` (0/10 = 0%), plus flagship `Map140`, `Map180`, `Map181`, `Map300`, `Map160`, `Map527`, `Map120`, `Map100` all have **0 shadow tiles**! |
| **Layer 2 (`z=2`, Overhead & Details)** | Upper tree canopies (`pri=1..3`), overhanging roof peaks & gables (`pri=1`), streetlamp tops, hanging banners/garlands, bridge rails, rooftop AC units/chimneys/skylights, wall-mounted lamps. | `rkit.py` handles tree crowns well (`L2 = 25–43%`), but building stamps (`lb_*` in Lumen, `tdraw` townhouses in Saltmere) are flat extruded rectangles with identical roof elevations and zero rooftop mechanical/prop clutter. |
| **Event Layer (Sprites & Lighting)** | **Radial lamp/window/chandelier glow sprites** (`blend_type=1` Add or translucent PNGs at `Always on Top`), drifting butterflies/petals/sparks, animated water reflections, parked delivery trucks, chimney smoke, NPC micro-vignettes. | Prismfall has **4 Fog PNGs** (`prismfall_cave`, `prismfall_glass`, `prismfall_seamist`, `prismfall_spores`) and uses `glow@33` circles inside Tidelock/Manor/Tap Chamber, **but 0 radial light events on Lumen City arc lamps, Saltmere quay lamps, or Rimeholt braziers!** |
| **Fog + Screen Tone** | Subtle low-opacity tiled fogs: diagonal sunbeams/dappled canopy shadows (`deso_dev_03`), drifting sea mist, volcanic ash haze, combined with subtle screen tone shifts (`(-15,-10,5,15)` dusk, `(10,0,-15,0)` golden hour). | `render.py` supports `mood(tone, fog)`, and `make_fogs.py` built 4 fogs, yet exterior cities render harsh midday white-on-black without atmospheric unifying fog or dappled canopy overlays. |

### 3.2 Repo-Wide Shadow & AO Adoption Audit (All 660 Maps in `maps_out/Data/`)
Measured directly against `depthkit.ALL_SHADOW_TILES` (`14429..14447, 17093..17111, 17207, 17397, 24033, 25851`) + `EXISTING_AO_TILES` (`23665, 23764, 23863, 23984`):

| Tileset ID & Name | Maps with ≥1 Shadow Tile | Adoption % | Total Shadow Cells | Flagship Gaps |
|---|---:|---:|---:|---|
| `ts=34` Prismfall Interior | 0 / 96 | **0.0%** | 0 | All 96 house/PC/Mart/Gym interiors lack wall-base AO & furniture shadows |
| `ts=50` PF Rejuv Village | 0 / 1 | **0.0%** | 0 | `Map120 Briarwick` (0 shadows) |
| `ts=51` PF Rejuv Coast | 0 / 3 | **0.0%** | 0 | `Map100 Ferrow's Landing` (0 shadows) |
| `ts=52` PF Rejuv Snow | 9 / 32 | **28.1%** | 1,000 | `Map160 Ebbmouth` (0), `Map300 Rimeholt` (0) |
| `ts=53` PF Rejuv Wild | 15 / 23 | 65.2% | 1,266 | 8 wild routes missing shadows |
| `ts=54` PF Rejuv Halls | 0 / 10 | **0.0%** | 0 | Loomhouse / Playhouse / Pageant Hall (0 shadows) |
| `ts=55` PF Rejuv City | 9 / 40 | **22.5%** | 1,306 | `Map140 Saltmere` (0), `Map146/147` Harbor/Old Town |
| `ts=56` PF Rejuv Shore | 18 / 28 | 64.3% | 1,442 | `Map527 Lacecliff Walk` (0) |
| `ts=57` PF Rejuv Cave | 196 / 211 | 92.9% | 6,558 | Strong adoption (`Map544 Brinecut` only has 7 cells = 0.38%) |
| `ts=58` PF Rejuv Locks | 10 / 16 | 62.5% | 556 | `Map171 Tidelock` only 3 cells (0.38%) |
| `ts=59` PF Rejuv Manor | 62 / 75 | 82.7% | 2,552 | `Map546 Thistledown Manor` has 53 cells (2.37%) |
| `ts=60` PF Rejuv Lumen | 61 / 96 | 63.5% | 3,684 | **`Map180 Lumen Concourse` (0) & `Map181 Lowlight` (0)!** |
| `ts=61` PF Rejuv Forge | 32 / 37 | 86.5% | 2,282 | `Map255 Tap Chamber` has 11 cells (1.94%) |

### 3.3 Why Procedural Cities Feel "Monopoly-Board" vs. Rejuvenation/Desolation Towns
Visual comparison of `140_Saltmere.png`, `180_Lumen_City___The_Concourse.png`, and `compare_140_vs_rejuv234_r3.png` against `rejuv_East_Gearen_City.png`, `rejuv_Goldenleaf_Town.png`, and `rejuv_Kakori_Village.PNG` isolates four structural layout habits:
1. **Ruler-Straight Frontage Rows:** `rkit.py:frontage()` packs houses along flat horizontal strips at constant `y`. In `Map140 Saltmere`, the entire north terrace is a 16-building unbroken horizontal wall of identical roof depths. In `East Gearen` and `Goldenleaf`, every 2–3 buildings are broken by **1–2 tile recessed alleys, stepped setbacks (±1–2 tiles in `y`), side-facing garden courtyards, or tall landmark anchors** (twin silos, raised balconies, hedged gardens).
2. **Identical Roof Heights & Zero Rooftop Life:** Saltmere's `tdraw` townhouses and Lumen's `lb_*` mansards share nearly identical 3-tile roof profiles. Rejuvenation mixes **1-story shops, 2-story gabled homes, 3–5 story flat-parapet apartment blocks with AC condensers, pipes, vents, skylights, and fenced rooftop decks**.
3. **Symmetric Empty Plazas:** `Map140 Saltmere`'s central square and `Map180 Lumen Concourse` place symmetrical rings of stalls around a central fountain over huge flat stretches of high-contrast tile (`r25 = 16.7–21.7`). Compare `rejuv_Axis_High_University`: sunken stepped ponds, 3-row multi-hue flower borders, diagonal stairs, and asymmetric side battle courts break up every open expanse within 5–6 tiles.
4. **Hard Biome Seams Without Transition Dressing:** `rkit.py` transitions from road to grass or cobble to plaza via 1-tile autotile edges. Desolation (`deso_ld_text.txt`) and Rejuvenation dress every seam with **curb trim, flower beds, low planter walls, scattered pebbles/tufts, overhanging foliage, and cast ground shadows** so no 32px grid boundary ever looks pasted-on.

---

## Part 4 — Concrete Tileset, Autotile & Stamp-Kit Patch Blueprint

Every fix below gives **exact file paths, tile IDs, and numerical RGB/HSV targets** verified against `PF Rejuv.png`, `maps_out/Graphics/Autotiles/`, and `mapgen/` generators.

### Patch 1 (P0 — Immediate Visual Transformation): Calm Lumen City Marble, Plaza & Basalt (`mapgen/ldraw.py` → `ts=60` & `Map140`)
- **Problem (Measured):**
  - `lm_pave0..7` (`id=24367, 24369, 24371, 24373, 26051..26054`): `L = 183–187 ± 32–37, DR = 96.3–98.5` (dark seam `MARBLE[1]=(160,154,152)` + bright bevel `MARBLE[4]=(242,240,232)` on every 8px course).
  - `lm_plaza0` (`id=24376`): `L = 209.8` vs `lm_road0` (`id=24375`): `L = 51.4 ± 24.6` → **`ΔL = 158.4` cliff!**
  - `Map180` writes marble slabs onto **both Layer 0 and Layer 1**, blocking `depthkit.py` shadows!
- **Exact Prescription (`mapgen/ldraw.py` lines 35–45 & 107–152):**
  1. **Tighten `MARBLE` ground slab contrast by 65%** (matching `RJ White path2.png` `stdL=6.7` & `rejuv_dev_05` sidewalk `ΔL≈14`):
     - Keep `MARBLE` for vertical statues/walls, and add a dedicated `PAVE_MARBLE` ground ramp:
       - Seam/grout: `(166, 164, 160)` (`L=164`, **NOT** `(112,108,114)`)
       - Slab shade: `(184, 181, 175)` (`L=181`)
       - Slab body: `(194, 191, 184)` (`L=191`)
       - Subtle top-left bevel: `(204, 201, 194)` (`L=201`) — **no `242` white highlight stripe on every horizontal seam!**
     - Target tile metrics: **`meanL = 188 ± 7.5, DR ≤ 24`** (down from `±35, DR=98`).
  2. **Lift `BASALT` roadway (`lm_road0`, `id=24375`) and calm its mortar:**
     - Shift `BASALT` for ground roads from `[(40,42,52)..(126,130,144)]` (`L=51±25`) to **`[(88,92,106), (104,108,122), (118,122,136), (132,136,148), (146,150,162)]`** → target **`meanL = 114 ± 9.5`**.
     - Result: Sidewalk (`L=188`) to road (`L=114`) becomes a refined **`ΔL = 74`** (or `L=165` warm travertine plaza vs `L=114` slate road → **`ΔL = 51`**, right inside Rejuvenation's `East/Neo Gearen` `ΔL = 35–55` zone!).
  3. **Fix `Map180` Layer-1 Pollution (`mapgen/layouts/lumen.py` / `lumenkit.py`):**
     - Move all `lm_pave0..7` and `lm_plaza0` fills strictly to **Layer 0 (`z=0`)**. Reserve Layer 1 (`z=1`) for brass inlays, kerbs, `depthkit` cast shadows (`17093..17111`), wall-base AO (`25851`), and decals.

### Patch 2 (P0 — Immediate): Fix All 5 Flat 1-Color Water/Magma Autotiles (`mapgen/rcompose.py` lines 95–112)
- **Problem (Measured):** `PF Magma`, `PF Salt Lake`, `PF Sea Cave`, `PF Cave Pool`, and `PF Lock Water` have **`u = 1, stdL = 0.0`** in their center 32×32 tiles because they recolor `RB Still water grey.png` without a texture function `fn`.
- **Exact Prescription (`mapgen/rcompose.py`):**
  1. **`PF Magma` (`ts=61`, Cindervault Tap Chamber `Map255`):**
     - **Option A (Fastest & Best):** Swap `ts=61` slot 1 from static `PF Magma` to a basalt-rimmed regrade of the **already-owned 4-frame animated `Lava.png` (`384×128, u=16, L=69.6±29.4`)**, keeping `tag=0, pas=15`!
     - **Option B (If staying single-frame):** Add a 16-periodic cellular crust `fn` to `DERIVED['Magma']` (just like `_ice()` on line 57!) combining cooling basalt crust islands `(112, 34, 20)`, glowing molten body `(216, 86, 28)`, and incandescent yellow-orange fissure veins `(252, 178, 64)` → target **`L = 128 ± 26, u = 5`**.
  2. **`PF Salt Lake` (`ts=57`), `PF Sea Cave` (`ts=57/58`), `PF Cave Pool` (`ts=57–61`), `PF Lock Water` (`ts=58`):**
     - Add a 16-periodic ripple/shimmer `fn` (soft horizontal 4–6px wave glints + subtle depth dither, `ΔL = 12–18`, `u = 3–4`) to `_cave_water()` so every pool has `stdL = 5.0–8.0` matching `RJ Ocean` (`±7.3`) and `PF Frozen Pond` (`±5.1`)!
     - Also lower `PF Salt Lake` center luminance from blinding mint `L=206.1` (`150,222,214`) to **`L = 165 ± 7`** (`(118, 186, 182)` body + `(146, 206, 200)` shimmer + `(88, 152, 156)` ripple trough) so brine pools sit naturally inside `Brinecut Mine`.

### Patch 3 (P0 — Immediate): Eliminate the "Radioactive Mint Halo" on Derived Road Autotiles (`mapgen/rcompose.py` lines 72–90)
- **Problem (Measured):**
  - `PF Gravel Spring.png` uses `(168, 216, 160)` (`L=195`) & `(112, 200, 160)` (`L=174`) verge pixels against Sheridan grass (`RGB=[96,141,58], L=125.5, H=92.4°`), creating a `+70L` neon mint border in Briarwick AND green grass rims in the **Glass Dunes desert (`Map926`)**!
  - `PF Saltmere Cobbles.png` (`stdL=37.5`) and `PF Saltmere Flags.png` (`stdL=21.4`) carry bright teal-mint verges (`(63,176,136)` / `(136,216,184)`).
- **Exact Prescription (`mapgen/rcompose.py`):**
  1. **Re-grade `PF Gravel Spring` verge to ACTUAL `SH_GRASS` RGBs:**
     - Replace `(168, 216, 160)` → **`(114, 152, 72)`** (`L=134, H=89°`) and `(112, 200, 160)` → **`(86, 128, 52)`** (`L=110, H=93°`). Verge delta drops from `+70L / +23°` to **`±9L / ±3°`** (seamless blend!).
  2. **Add `PF Gravel Sand` (for `ts=56` Glass Dunes / Coastal Dunes):**
     - Clone `Gravel(G)` with verge mapped to `SANDW` (`(204, 186, 144)` & `(174, 154, 114)`) and use it on `Map926 The Glass Dunes` instead of `PF Gravel Spring`!
  3. **Re-grade `PF Saltmere Cobbles` (`ts=55`) to calm harbour stone + warm grass/curb verge:**
     - Compress its 5 stone tones from `[82..182]` (`stdL=37.5`) to **`[(96,92,90), (112,108,104), (126,122,116), (138,134,126), (150,146,138)]`** → target **`L = 124 ± 11.5`** (matching Rejuvenation/Desolation street roughness!).
     - Replace its teal-mint verge `(86,149,148)/(112,192,191)/(140,202,217)` with either neutral stone curb `(94,90,88)/(130,126,120)/(156,152,144)` (for plaza transitions) or true `SH_GRASS` `(86,128,52)/(104,146,64)/(122,162,78)`.
  4. **Fix `Map140 Saltmere` Street/Plaza Cliff:**
     - Replace `Map140`'s dark `T_f1/T_f2` (`23973/23974`, `L=69`) streets with the newly calmed `PF Saltmere Cobbles` (`L=124±11.5`), and calm `PF Saltmere Flags` (`L=164±9`, removing its aqua-mint rim) → street-to-plaza contrast becomes a textbook **`ΔL = 40`**!

### Patch 4 (P0 — High Impact): Run `depthkit.apply_cast_shadows()` Across ALL Exterior Hubs & Add Interior Wall-Base AO (`ts=50–61`, `ts=34`, `ts=54`)
- **Problem (Measured):** `Map100`, `Map120`, `Map140`, `Map160`, `Map180`, `Map181`, `Map300`, `Map527`, and all 96 `ts=34` interiors have **0.00% shadow/AO tiles**.
- **Exact Prescription:**
  1. Wire `depthkit.apply_cast_shadows(Lr, tid)` into the build pipeline for **every exterior map on `ts=50, 51, 52, 53, 55, 56, 60`** (`Ferrow`, `Briarwick`, `Saltmere`, `Ebbmouth`, `Rimeholt`, `Lacecliff`, `Lumen Concourse`, `Lumen Lowlight`):
     - **East building drop shadow strip** (`17095 → 17103 → 17111`, `pri=0`, `alpha=118`) 1 tile wide along every east wall (`+1.5` tiles for 4+ story Lumen towers using `17102` + `17103`).
     - **South wall-base & cliff-base AO** (`24033` soft `alpha=110` on rural/snow maps; `25851` deeper `alpha=120` on urban/cliff maps) along the foot of every building wall, retaining wall (`qy`/`rw`), and cliff (`sh`/`ak`/`shs`/`akc`/`lmw`).
     - **Water-safe under-bridge shadow** (`14438` / `14429..14447`, `pri=1`, `pas=0`) directly under every river/canal bridge and pier deck.
  2. **Add Event-Layer Radial Light Pools (`Characters/pf_lampglow_*.png`, `blend_type=1` Additive):**
     - Create 3 crisp 16px-logical (2× nearest-neighbor) stepped concentric glow sprites (modeled directly on `deso_ld_00` and `reborn_e19_06`!):
       - `pf_glow_warm_lg.png` (96×96, 3 stepped rings: inner `(255,228,150,a=95)`, mid `(255,184,86,a=52)`, outer `(220,130,60,a=22)`) → attach automatically to every `lm_arclamp`, `gl_lamp`, `hb_lamp2`, and Rimeholt brazier event!
       - `pf_glow_cyan_md.png` (64×64, `(90,230,255)` concentric halo) → attach to Lumen `lm_pylon` / Prism Fountain / Circuit Gym nodes!
       - `pf_glow_window_sm.png` (48×48, warm downward fan) → attach beneath lit night/dusk storefront windows in `Lumen Lowlight` and `Saltmere`!

### Patch 5 (P1): Fix `snowify()`, `chalkify()`, Cave/Manor Value Extremes, and `Lavafall.png` Mixels
1. **`rcustom.py:snowify()` (`PF aks_snow_cliff_face`, `id=18363`, `ts=52`):**
   - Current bug: `stdL = 86.7, DR = 190.1` (blinding white overhang slamming into dark navy rock).
   - Fix: In `snowify()`, clamp snow-cap luminance to `v2 = min(0.92, 0.56 + v * 0.34)` (`L ≤ 228`, matching `PF Packed Snow`) and lift slate rock shadow floor from `v * 0.92` to **`0.22 + v * 0.62`** (`L ≈ 78–155`) → reduces cliff `stdL` from `86.7` to **`~32–38`**, matching authentic Rejuvenation cliffs!
   - Also tone down `ts=52` snow maps (`Map300 Rimeholt`, `Map160 Ebbmouth`) by adding a **cool pale-blue snow-drift variation tile** (`L=226±6`, 15% coverage) over `kf_snow_2475` (`L=241.9`) so snow plains drop from blinding `meanL=174` into `Kristiline`'s comfortable **`meanL=140–150`**!
2. **`rcustom.py:chalkify()` (`PF akc_chalk_cliff_face`, `id=23365`, `ts=56`):**
   - Current bug: `greens=False` leaves vivid olive moss (`H=143.6°, p90S=59.6%`) across white chalk faces.
   - Fix: On `cliff_ak` chalk mode, desaturate overhanging grass tufts slightly (`S *= 0.72`, hue shifted toward coastal sage `105°`) and restrict green caps strictly to the top lip tile (`row 0`, `y < 14px`)—never on mid/base chalk face rows!
3. **`cdraw.py` Cave & Salt Mine Contrast (`ts=57`, `ts=61` — `Map544 Brinecut`, `Map255 Tap Chamber`):**
   - **Learn directly from `rejuv_Amethyst_Cave` (`stdL=32.8, DR=101.3`):**
     - Lift `PAL['S']['mass']` (Brinecut ceiling rock) from pitch-black `[(62,56,70)..(16,13,22)]` to **muted dusty rose-slate `[(112,96,110), (96,82,96), (82,70,84), (70,60,74)]`** (`L ≈ 65–102`, never `L=13`!).
     - Compress `PAL['S']['rock']` (`S_facem`, `id=23583`) from `stdL=50.8, DR=147` to **`[(88,78,96), (116,106,124), (144,134,150), (168,158,172), (190,182,192), (210,204,210)]`** (`DR ≤ 95`), and calm `S_floorpatch_00` (`id=23617`) from `L=138.4±28.3` down to **`L = 94 ± 10`** (within `+32L` of `S_f0` at `L=61.7`, eliminating speckled salt blotches!).
     - Compress `PAL['E']['rock']` (`E_facem`, `id=23781`) shadow crevice from `(58,38,34)` to `(74,50,42)` and peak from `(220,192,146)` to `(186,154,114)` → brings `DR` from `132.3` down into Rejuvenation `sh_cliff`'s `70–88` range!
4. **`mdraw.py` Manor Checkerboard & Wood Floors (`ts=59`, `Map546`):**
   - Compress `F_f0` (`id=24035`, `stdL=76.6, DR=195.4`) dark-vs-light marble checks from `L=42 / L=228` to **muted aged stone `L=105 / L=168`** (`DR ≤ 75`, `stdL ≤ 28`) so NPC sprites and rugs read effortlessly.
   - Soften `H_f0` (`id=24056`) walnut board mortar by `+18L` (`stdL` from `21.8` → `11–13`, matching Desolation `deso_dev_06` plank floors at `r25=11.3`).
5. **`gdraw.py` Glass Dunes Cliffs (`gdc_facem`, `id=23163`):**
   - Replace sharp 1px neon-lime vertical bars with diagonal faceted obsidian bevels using `GLASS[1..4]` (`DR ≤ 65`, `p90S ≤ 55%`).
6. **`Lavafall.png` (`Autotiles/`):**
   - Re-author on the 16px-logical grid and double 2× nearest-neighbor (`mixel_pct = 0.0%, u ≤ 8, semiA = 0`) to remove the 98.4% blurry mixel artifact.

### Patch 6 (P1 — Mapgen / Stamp-Kit Upgrades in `rkit.py` & `tdraw.py` / `ldraw.py`)
1. **Break Monopoly-Row Frontages in `rkit.py:frontage()`:**
   - Add mandatory `setback_jitter = [0, 1, 0, -1]` (varying front wall `y` by ±1 tile between neighboring townhouses) and insert a **1–2 tile alley/pocket-garden/stair break after every 2–3 contiguous buildings** (matching `East Gearen` and `Goldenleaf`).
2. **Add 3 Rooftop Height Tiers & Rooftop Prop Overlays (`tdraw.py`, `ldraw.py`):**
   - Add 1-story flat-roof annex stamps, 4-story stepped tower stamps, and Layer-2 rooftop storytelling decals (AC condensers, vents, skylights, chimney smoke, rooftop planter boxes, clotheslines, water tanks) so no city skyline reads as a single extruded bar.
3. **Add Dappled Canopy & Urban Mist Fog Overlays (`mapgen/layouts/make_fogs.py`):**
   - Author `prismfall_canopy_dapple.png` (diagonal soft olive-indigo dappled leaf shadows, `opacity=45, blend=0` — directly modeled on Desolation `deso_dev_03`) for Briarwick, Gossamer Wood, and Elowen forests, and `prismfall_lumen_haze.png` (subtle warm golden-hour beam fog, `opacity=30, blend=1`) for Lumen City Concourse!
4. **Create `maps_out/Graphics/Panoramas/` for Cliff Overlooks & Lumen Plateau Drops:**
   - Replace flat black `lm_void0-3` edges on Lumen City's zenith plateau (`Map180`) and skyport overlooks (`Map959`) with a true RMXP **Parallax Panorama** showing hazy distant lower-city lights/clouds beneath the balustrade, instantly delivering `Neo High Rise Rooftop` verticality!

---

## Part 5 — Complete Evidence & Visual Inspection Log (Zero Guessing)

### 5.1 External Reference Screenshots Downloaded (`/tmp/art_study_b/refs/`) & Visually Inspected via `view_file`
1. **Rejuvenation — Grand Dream City (Overview):** `rejuv_Grand_Dream_City.png` ← `https://rejuvenation.wiki.gg/images/Grand_Dream_City.png`
2. **Rejuvenation — Axis High University (GDC):** `rejuv_Axis_High_University.png` (1264×1232) ← `https://rejuvenation.wiki.gg/images/Axis_High_University.png`
3. **Rejuvenation — East Gearen City (v13.5):** `rejuv_East_Gearen_City.png` (2400×1271) ← `https://rejuvenation.wiki.gg/images/East_Gearen_City.png`
4. **Rejuvenation — West Gearen City (v13.5):** `rejuv_West_Gearen_City.png` (1472×1856) ← `https://rejuvenation.wiki.gg/images/West_Gearen_City.png`
5. **Rejuvenation — Neo High Rise Rooftop:** `rejuv_Neo_High_Rise_Rooftop.png` (1956×1956) ← `https://rejuvenation.wiki.gg/images/Neo_High_Rise_Rooftop.png`
6. **Rejuvenation — Goldenleaf Town:** `rejuv_Goldenleaf_Town.png` (1184×1088) ← `https://rejuvenation.wiki.gg/images/Goldenleaf_Town.png`
7. **Rejuvenation — Sheridan Village:** `rejuv_Sheridan_Village.png` (1152×2176) ← `https://rejuvenation.wiki.gg/images/Sheridan_Village.png`
8. **Rejuvenation — Kakori Village:** `rejuv_Kakori_Village.PNG` (1139×741) ← `https://rejuvenation.wiki.gg/images/Kakori_Village.PNG`
9. **Rejuvenation — Kristiline Town (Thawed):** `rejuv_Kristiline_Town.png` (1847×1381) ← `https://rejuvenation.wiki.gg/images/Kristiline_Town.png`
10. **Rejuvenation — Terajuma Jungle:** `rejuv_Terajuma_Jungle.png` (800×1520) ← `https://rejuvenation.wiki.gg/images/Terajuma_Jungle.png`
11. **Rejuvenation — Akuwa Town:** `rejuv_Akuwa_Town.png` ← `https://rejuvenation.wiki.gg/images/Akuwa_Town.png`
12. **Rejuvenation — Amethyst Cave:** `rejuv_Amethyst_Cave.png` (1520×1040) ← `https://rejuvenation.wiki.gg/images/Amethyst_Cave.png`
13. **Rejuvenation — Valor Mountain (3 Moods):** `rejuv_Valor_Mountain.png` (800×2160) ← `https://rejuvenation.wiki.gg/images/Valor_Mountain.png`
14. **Rejuvenation — Neo Gearen Close-up & v14 Interior:** `rejuv_dev_05_image.png.4355f24fbce5446a7a5812c1ee414589.png` (471×484) & `rj135_02_jh.png.adcbfd61d3bbde2e3402cb90969071d8.png` (820×609) ← `https://www.rebornevo.com/rejuvdev/records/rejuv-v14-update-dev-blog-10282025-final-update-r74/`
15. **Desolation — Dusk Exterior / Lab / Antique Shop / Clinic / Keneph Resort Bar:** `deso_dev_03/04/06/07/08` (1511×1127 to 2038×1524) ← `https://www.rebornevo.com/deso/desodev/records/time-for-a-holiday-r24/`
16. **Desolation — Astraciel Wildwood & RMXP Layer-Step Tutorial:** `deso_ld_00/02/04/06` + full devblog text `/tmp/art_study_b/analysis/deso_ld_text.txt` ← `https://www.rebornevo.com/deso/desodev/records/the-art-of-level-design-a-step-by-step-tutorial-r22/`
17. **Desolation — Blackview City Rain:** `deso_imm_00_image.png.bc4593d28097e5a1ec8444fefd67c7bb.png` (1024×768) ← `https://www.rebornevo.com/deso/desodev/records/optimisations-immersion-and-frogs-r23/`
18. **Reborn E19.5 — Opal Ward & Obsidia Slums:** `reborn_e195_hidden001.png` (2863×665) & `reborn_e195_hidden015.png` (1650×1085) ← `https://bigjra.github.io/assets/images/reborn/hidden001.png`, `hidden015.png`
19. **Reborn E19 — Agate Circus Night Lighting:** `reborn_e19_06_image.png.8566544726c5c9a74883d5fbd2f7d5d0.png` (772×588) ← `https://www.rebornevo.com/pr/development/records/accessibility-r109/`

### 5.2 Local Prismfall Assets, Previews, Code & Working Crops Inspected
- **Rendered Prismfall Previews Visually Inspected:** `120_Briarwick.png`, `140_Saltmere.png`, `171_Tidelock_Gym___Basins__Low_Water.png`, `180_Lumen_City___The_Concourse.png`, `255_Cindervault___Tap_Chamber.png`, `300_Rimeholt___Thane_s_Harbour.png`, `527_Lacecliff_Walk.png`, `544_Brinecut_Mine_1F.png`, `546_Thistledown_Manor.png`, `926_The_Glass_Dunes.png`, `compare_140_vs_rejuv234_r3.png`.
- **Zoomed Inspection Crops Created & Inspected:** `/tmp/art_study_b/crops/autotiles_2x_sheet.png` (20 autotiles at 2× over real Sheridan grass) and `/tmp/art_study_b/crops/tiles_4x_comparison.png` (28 ground/cliff/shadow tiles from `PF Rejuv.png` at 4×).
- **Tilesets & Autotiles Measured via Python Forensics:** All 6 PNGs in `maps_out/Graphics/Tilesets/` (`PF Rejuv.png` all 7 parts `gl/sh/ak/kf/rb4/ap/pf`, `PF Rejuv Halls.png`, `Prismfall City.png`, `Prismfall Interior.png`, `Prismfall Outside.png`, `Prismfall Wilds.png`), all 49 PNGs in `maps_out/Graphics/Autotiles/`, and all 660 `.rxdata` maps in `maps_out/Data/`.
- **Mapgen Source Code Read:** `mapgen/rcompose.py`, `mapgen/rstamps.py`, `mapgen/rstamps.yaml`, `mapgen/render.py`, `mapgen/rcustom.py`, `mapgen/rdraw.py`, `mapgen/ldraw.py`, `mapgen/cdraw.py`, `mapgen/mdraw.py`, `mapgen/tdraw.py`, `mapgen/ndraw.py`, `mapgen/gdraw.py`, `mapgen/layouts/rkit.py`, `mapgen/layouts/depthkit.py`, `mapgen/data/materials.yaml`, `mapgen/data/rj_compose.json`.
