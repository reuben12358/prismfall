# Pokémon Map Design & 2D Pixel-Art Environment Architecture: Independent Benchmark Study

> **Scope & Independence Mandate:** This study is a pure, ground-up benchmark of mainline Pokémon games (Generations 3–9), the most visually acclaimed Pokémon fangames and ROM hacks, and battle-tested 2D pixel-art level-design craft from Nintendo/Game Freak, the RMXP/Pokémon Essentials community (Eevee Expo / Relic Castle, PokéCommunity, RebornEvo), and professional top-down pixel-art environment practice. Every observation is concrete—grounded in tiles, pixels, value contrast, silhouettes, sightlines, and the `512×384` (`16×12` tile at `32×32px`) RPG Maker XP / Essentials camera frame.

---

## Table of Contents

1. [Part 1: Mainline Pokémon Games — Evolution & Peak Craft](#part-1-mainline-pokémon-games--evolution--peak-craft)
   - [1.1 Generation 3 (RSE / FRLG)](#11-generation-3-rse--frlg--biome-contrast-elevation-grammar--water-mastery)
   - [1.2 Generation 4 (DPPt / HGSS)](#12-generation-4-dppt--hgss--architectural-silhouette-tile-depth--atmospheric-palettes)
   - [1.3 Generation 5 (BW / B2W2)](#13-generation-5-bw--b2w2--peak-2d25d-pixel-art-craft)
   - [1.4 Generations 6–9 (XY / ORAS / SM–USUM / SwSh / PLA / SV)](#14-generations-69-xy--oras--smusum--swsh--pla--sv--non-grid-organicism-bioluminescence--landmark-triangulation)
2. [Part 2: Visually Acclaimed Pokémon Fangames & ROM Hacks](#part-2-visually-acclaimed-pokémon-fangames--rom-hacks)
   - [2.1 Pokémon Rejuvenation (v13.5+ Rebuilds)](#21-pokémon-rejuvenation-v135-rebuilds)
   - [2.2 Pokémon Desolation](#22-pokémon-desolation)
   - [2.3 Pokémon Reborn (E19 Rebuilds)](#23-pokémon-reborn-e19-rebuilds)
   - [2.4 Standout Fangames & ROM Hacks (Insurgence, Xenoverse, Uranium, Tectonic, Unbound, Gaia, Emerald Seaglass, Odyssey)](#24-standout-fangames--rom-hacks)
3. [Part 3: Exhaustive Craft Taxonomy — Failure Modes vs. Masterwork Patterns](#part-3-exhaustive-craft-taxonomy--failure-modes-vs-masterwork-patterns)
   - [A. Grid-Breaking & Organic Geometry](#a-grid-breaking--organic-geometry)
   - [B. Verticality, Elevation & Cliff Architecture](#b-verticality-elevation--cliff-architecture)
   - [C. Ground, Value Hierarchy & Color Discipline](#c-ground-value-hierarchy--color-discipline)
   - [D. Path & Circulation Hierarchy](#d-path--circulation-hierarchy)
   - [E. Vegetation & Ecological Realism](#e-vegetation--ecological-realism)
   - [F. Architecture, Urban Composition & Scale](#f-architecture-urban-composition--scale)
   - [G. Water, Coasts, Rivers & Bridges](#g-water-coasts-rivers--bridges)
   - [H. Caves, Dungeons & Ruins](#h-caves-dungeons--ruins)
   - [I. Lighting, Atmosphere, Weather & Parallax](#i-lighting-atmosphere-weather--parallax)
   - [J. Micro-Storytelling & Lived-In Details](#j-micro-storytelling--lived-in-details)
   - [K. 512×384 Viewport Framing & Spatial Pacing](#k-512384-viewport-framing--spatial-pacing)
4. [Part 4 (Section L): Master 30-Point Diagnostic Checklist & Scoring Rubric](#part-4-section-l-master-30-point-diagnostic-checklist--scoring-rubric)

---

## Part 1: Mainline Pokémon Games — Evolution & Peak Craft

### 1.1 Generation 3 (RSE / FRLG) — Biome Contrast, Elevation Grammar & Water Mastery

Generation 3 established the enduring grammar of 2D Pokémon readability: **crisp 1-pixel dark outlines on interactive sprites**, **deliberate biome palette shifts from route to route**, and **spatial storytelling built on limited 16×16 tiles**. Where Gen 1 (e.g., Pallet Town's rigid rectangle of twin symmetrical houses) betrayed the raw tile grid, Gen 2 (New Bark Town's staggered shoreline and asymmetrical tree mass) began breaking the box, and Gen 3 Weaponized elevation, weather, and water to make every settlement instantly identifiable from a single screen.

#### Signature Case Studies

- **Fortree City (RSE) — Multi-Layer Canopy Verticality:**
  - **What works:** Houses are perched atop thick tree trunks 2–3 tiles above the forest floor, linked by narrow elevated rope-and-plank bridges. The player navigates *two distinct altitude planes* in the same viewport—walking under bridges on the damp forest floor and crossing over their own earlier path above.
  - **Craft takeaway:** True verticality doesn't require 3D; it requires **overlapping traversal planes**, **drop shadows directly beneath suspended walkways**, and **visual teasing** (spotting the Secret Base market or Gym entrance from a lower floor before finding the ladder up).
- **Sootopolis City (RSE) — Crater Amphitheater & Radial Terraces:**
  - **What works:** Sootopolis uses a dramatic **concentric bowl geometry**: high white-limestone crater walls ring a deep turquoise caldera lake, with terraced stairways climbing steeply on both the west and east arcs. White stucco houses step upward along the terraced rings, maximizing contrast against the dark-blue crater water and shadowed rock strata.
  - **Craft takeaway:** Dramatic arrival framing matters. Because you surface from an underwater cavern into the basin, your first viewport is a **framed vertical panorama**—water in foreground, stepped white houses mid-ground, towering crater walls & Cave of Origin crowning the north horizon.
- **Pacifidlog Town (RSE) — Constrained Modular Geometry over Void:**
  - **What works:** Built entirely from lashed timber rafts bobbing on open ocean tiles, Pacifidlog turns *negative space* (deep shimmering water) into the map's primary texture. Narrow 2-tile log causeways force intentional routing while every house feels physically anchored to floating pilings rather than pasted onto grass.
  - **Craft takeaway:** Constraining walkable ground over an expressive medium (water, chasm, clouds) creates instant silhouette drama—every step feels exposed and memorable.
- **Routes 119 & 120 (RSE) — Layered Weather, Reflections & Ecological Strata:**
  - **What works:** Route 119 shifts seamlessly from ankle-high grass to **waist-high dense grass** (impassable by bike, visually taller and darker), punctuated by **sky-reflecting rain puddles** that mirror clouds and sprites, wooden boardwalk bridges spanning white-water cascades, and multi-tier cliff switchbacks leading up to the Weather Institute. Route 120 pairs misty rain with ancient standing stones, sunken reflection pools, and Acro Bike rail-bridges over treetops.
  - **Craft takeaway:** Ground variety is not random tile noise—it is **functional ecological layering**. Puddles break flat grass monotony while adding motion/reflection; elevated plank bridges over rivers let the player *see* the terrain drop beneath them.
- **Mt. Chimney & Jagged Pass (RSE) — Diagonal Massing & Ledge Funnels:**
  - **What works:** Instead of orthogonal horizontal ledges, Jagged Pass sculpts dark volcanic basalt into jagged diagonal switchbacks, ash-dusted pockets, and asymmetric one-way jump lanes. Dark charcoal-brown ground makes warm volcanic vents, orange lava rims, and player sprites pop effortlessly.
  - **Craft takeaway:** One-way ledges create **asymmetric flow** (a tense, winding climb up via Cable Car/caves vs. a breezy, kinetic hop-down descent).
- **Lilycove City (RSE) — The Textbook 10-Locality Urban Zoning Study:**
  - Highlighted by veteran Essentials mappers as one of Game Freak's finest compact town layouts, Lilycove packs **10 distinct functional localities** into one tightly proportioned map without empty dead zones:
    1. **Poké Center near the west route entrance** (weary travelers heal immediately on arrival).
    2. **Main street axis** leading past the Contest Hall (visible across the street while walking the northern curb—two POIs always in frame).
    3. **Central tavern/cove plaza** acting as a visual breathing pause between commercial and coastal zones.
    4. **High-elevation Department Store & Museum terrace**—placing the Museum atop the city's highest cliff visually communicates cultural prestige via elevation alone.
    5. **Isolated eccentric cliffside house** reached via ledge jumps overlooking the northern sea.
    6. **Layered Gulf Beach** transitioning cleanly `grass -> sand -> pale shallow water -> deep sea`.
    7. **Shipyard separated to the south-east** (keeping swimmers and industrial piers logically apart) on the same maritime axis as the **protruding Lighthouse Cape**—which visually stretches into the ocean to give the city an unforgettable map silhouette.
- **FRLG Contrast Discipline:** FireRed/LeafGreen perfected **low-frequency, warm-muted grass and stone grounds** paired with slightly higher-contrast architectural roofs and dark-outlined sprites. Every walkable border (curb, fence, shore) reads instantaneously in <0.2 seconds.

---

### 1.2 Generation 4 (DPPt / HGSS) — Architectural Silhouette, Tile Depth & Atmospheric Palettes

Generation 4 introduced hybrid 2.5D perspective (tilted 3D building geometry projected over crisp pixel textures) and mastered **seasonal/atmospheric color scripting**, **architectural framing**, and **multi-biome dungeon progression**.

#### Signature Case Studies

- **Bellchime Trail (HGSS) — Color Framing & Leading-Line Theater:**
  - **What works:** A short, razor-focused transitional path flanked tightly by vermilion, amber, and gold autumn maples. Fallen leaves litter the warm stone flagstones; canopy edges encroach from both left and right, compressing the horizontal frame into a **natural proscenium tunnel** that draws the eye straight north toward the towering vertical silhouette of Bell Tower.
  - **Craft takeaway:** Tightening corridor margins with warm high-chroma foliage before opening onto a grand vertical landmark creates a textbook **"compression -> release" wow moment**.
- **Ecruteak City (HGSS) — Material Cohesion & Visual Contrast of Ruins vs. Living Heritage:**
  - **What works:** Warm ochre earthen streets, dark cedar timber walls, and slate-tiled gabled roofs unify the entire town under a historical Kyoto-inspired palette. The stark contrast between the scorched, skeletal Burned Tower (charred dark timber, broken floor joists) in the northwest and the pristine, crimson-and-gold Bell Tower in the northeast tells centuries of history purely through tile palettes and silhouettes.
- **Canalave City (DPPt) — Water Bisection & Masonry Quay Depth:**
  - **What works:** A deep navigable canal cuts vertically down the center of the city, crossed by a mechanical drawbridge. Stone embankment walls rise 2–3 tiles above the water line, giving the waterfront tangible architectural weight rather than a flat blue strip touching grass. The towering Canalave Library anchors the western bank as an unmistakable skyline focal point across the water.
- **Hearthome City (DPPt) — Civic Plaza Geometry & Ceremonial Axes:**
  - **What works:** Broad light-stone paving framed by low hedges, topiaries, and floral parterres signals a wealthy cultural hub. Buildings are set back around an open central square rather than crowded randomly, with the ornate Contest Hall and Foreign Building anchoring formal north-south sightlines.
- **Snowpoint City (DPPt) — High-Luminance Snow Readability:**
  - **What works:** Pure `#FFFFFF` snow destroys sprite readability and causes eye fatigue. Snowpoint keeps base snow in **cool pale blue-gray mid-high values** with soft lavender-blue shadows under roofs and pines, letting dark evergreen silhouettes, warm cedar walls, and glowing amber windows carve sharp focal contrast—culminating in the monumental stone facade of Snowpoint Temple at the northern crest.
- **Mt. Coronet (DPPt) — Multi-Strata Dungeon Identity:**
  - **What works:** Rather than 15 identical gray cave rooms, Mt. Coronet functions as Sinnoh's geographic spine with **five distinct visual strata**: (1) damp lower basalt caverns with bridges, (2) subterranean turquoise waterfall basins, (3) blizzard-swept exterior mountain ridges where the player breaks back into open sky, (4) crumbling ancient archway tunnels, and (5) the open-air marble-and-pillar ruins of Spear Pillar. Players always know *where* they are inside the mountain by color temperature and light alone.
- **Distortion World (DPPt) — Spatial Drama Over Parallax Void:**
  - **What works:** Floating stone platforms suspended over an endless drifting cloud-and-void backdrop with reversed waterfalls and angled gravity planes. Even translated into pure 2D RMXP, the lesson holds: **high-contrast foreground islands framed against a deep, desaturated parallax abyss** generate immediate awe.

---

### 1.3 Generation 5 (BW / B2W2) — Peak 2D/2.5D Pixel-Art Craft

Black, White, Black 2, and White 2 represent the absolute zenith of 2D/2.5D pixel-art worldbuilding in mainline Pokémon. Every location has a **bespoke architectural vocabulary**, **seasonal palette harmony**, **diegetic life**, and **dramatic camera-and-elevation choreography**.

#### Signature Case Studies

- **Castelia City — Vertical Canyons & Spatial Compression:**
  - **What works:** Skyscrapers tower vertically off the top of the frame, creating dramatic street canyons where light shafts slice between shadowed towers. Five finger piers jut rhythmically into the harbor (giving immediate waterfront orientation), wide commercial avenues converge on a lush green Central Plaza fountain (providing visual relief from concrete), and narrow dimly lit back alleys (like Narrow Street) introduce gritty contrast, graffiti, dumpsters, and hidden vignettes.
  - **Craft takeaway:** Even in a metropolis, **contrast open green plazas against tight vertical canyons and intimate side alleys** so the city breathes.
- **Village Bridge — The Gold Standard of Lived-In Layering:**
  - **What works:** A massive weathered masonry bridge spans a wide river valley, but *people live inside and beneath its arches*. Cottages tuck into the bridge's underside, terraced grass banks step down to the river where children play and trainers battle, wooden piers jut into the current, and individual NPC musicians (guitar, vocals, percussion, flute) stand in distinct pockets—dynamically adding their instrument stem to the BGM as you walk past them.
  - **Craft takeaway:** **Architectural integration with terrain** (building *into* cliffs, bridges, and riverbanks instead of stamping boxes on flat meadows) plus **micro-pockets of lived-in domesticity** (laundry, gardens, benches, small shops tucked under arches) makes a map unforgettable.
- **Humilau City (B2W2) — Coastal Stilts, Coral Reefs & 4-Band Water Depth:**
  - **What works:** Raised timber boardwalks zigzag gracefully across crystal-clear tropical shallows. Beneath the walkways, the sea displays **multi-band bathymetry**: white shoreline foam -> luminous pale cyan sandbars -> vibrant turquoise shallows speckled with coral clusters -> deep marine indigo drop-offs. Crisp cast shadows fall from the stilts and boardwalk planks directly onto the reef below, locking the height read immediately.
- **Undella Town & Bay — Curved Coastal Setbacks & Seasonal Identity:**
  - **What works:** A sweeping crescent beach hugs Undella Bay, with red-roofed villas stepped organically along the cliffside promenade above the sand. In summer vs. off-season, NPC density, lighting warmth, and ambient life shift noticeably—proving how much **seasonal palette & human activity** shape mood.
- **Marine Tube (B2W2) — Atmospheric Lighting & Overhead Silhouette Theater:**
  - **What works:** A dark dry concrete floor anchors player readability while an arched translucent glass canopy bathes the corridor in cool undulating cyan caustics, with dark silhouettes of Wailord and Mantine gliding overhead.
  - **Craft takeaway:** Keep the **walkable floor visually calm and grounded** while letting **background/overhead lighting and moving silhouettes** carry the spectacle.
- **Lentimas Town & Reversal Mountain (B2W2) — Terracotta Desolation & Hollow-Volcano Strata:**
  - **What works:** Lentimas sits on a dusty ochre plateau surrounded by layered red-rock canyon walls and weathered adobe/corrugated-iron silhouettes. Reversal Mountain's hollow interior shifts color temperature dramatically by version (molten amber magma rivers vs. steaming slate-blue subterranean aquifers), proving how **color-coded hazard/elemental floors** give dungeons instant personality.
- **Virbank City & Complex (B2W2) — Industrial Grit & Alleyway Discovery:**
  - **What works:** Desaturated concrete, rusted steel catwalks, chain-link fences, shipping containers, venting smokestacks, and oil-stained docks establish an unmistakable blue-collar harbor tone. Tucked down an alleyway, a warm neon-lit live-music venue (Roxie's Gym) creates a thrilling **cool-industrial exterior -> warm neon-pocket focal contrast**.
- **Floccesy Ranch (B2W2) — Pastoral Non-Urban Geometry:**
  - **What works:** Instead of straight city roads, worn irregular dirt trails meander between split-rail timber fences, rolling stepped grassy terraces, hay bales, water troughs, and a prominent red-roofed barn landmark.
- **Routes 19–23 (B2W2) — Seasonal Foliage & Multi-Tier Cliff Progression:**
  - **What works:** Routes 19–23 showcase B2W2's mature route choreography: thick deciduous tree canopies shifting across spring/summer/autumn/winter palettes, dramatic multi-tier cliff staircases, ruined stone terraces, rushing waterfalls framing Route 23's ascent, and frequent **sightline teases** where you spot elevated bridge crossings or hidden item alcoves minutes before unlocking the route up to them.
- **N's Castle — Monumental Scale & Axial Framing:**
  - **What works:** A long grand stair ascent flanked by towering gothic pillars forces the player's gaze upward toward a soaring symmetrical facade. Deep slate-stone shadows frame luminous stained glass and stark geometric halls, shifting from cold monumental grandeur to intimate, cluttered, emotionally revealing bedrooms (N's playroom).

---

### 1.4 Generations 6–9 (XY / ORAS / SM–USUM / SwSh / PLA / SV) — Non-Grid Organicism, Bioluminescence & Landmark Triangulation

Even though Gen 6–9 moved into full 3D, their **environmental composition laws** translate directly back into elite 2D pixel-art mapping:

- **Alola (SM / USUM — Hau'oli, Konikoni, Seafolk Village) — True Non-Grid Organic Coastal Curvature:**
  - Streets curve gently along natural bays instead of snapping to 90° rectangles. Seafolk Village clusters bright coral-and-teal houseboats around stepped wooden boardwalk piers; Konikoni packs colorful market stalls, hanging lanterns, flower planters, and stepped alleys into a hillside gorge.
  - **2D Translation:** Use **staggered 1–2 tile diagonal offsets**, **angled piers**, **grouped market awnings**, and **terraced stairs** to destroy grid rigidity in 2D tilemaps.
- **Ballonlea & Glimwood Tangle (SwSh) — Bioluminescent Value Contrast:**
  - Glimwood Tangle plunges the ambient environment into a **deep, low-value indigo-violet forest shadow** so that **bioluminescent cyan, magenta, and warm gold mushrooms** act as glowing breadcrumbs along winding dark-soil paths. Ballonlea's fairy-tale cottages nestle into colossal glowing fungi beneath an unbroken purple canopy.
  - **2D Translation:** Darken ambient ground & canopy value by 35–45% and shift shadows toward cool indigo; reserve pure high-luminance saturated colors *exclusively* for glowing mushrooms, crystal veins, and warm cottage windows so they glow without needing harsh neon spam.
- **Kalos & Galar Distinct City Identities:**
  - **Laverre City (XY):** Autumn amber leaves, misty marsh boardwalks, colossal gnarled tree housing the Gym—an immediate cohesive fairy-tale mood.
  - **Coumarine City (XY):** Split vertically between a coastal harbor below and a cliffside residential ridge above, joined by a dramatic monorail—making vertical topography the city's core identity.
  - **Stow-on-Side (SwSh):** Sandstone canyon walls carved directly into tiered cliff dwellings with vibrant patterned market awnings lining the central courtyard.
  - **Circhester (SwSh):** Cool snow-draped stone terraces anchored by a steaming central turquoise hot-spring bathhouse and warm red-brick Victorian facades.
- **Hisui & Paldea (PLA / SV) — Landmark Triangulation & Biome Temperature Coding:**
  - **Landmark Triangulation:** From almost any vista in Hisui, Mt. Coronet's jagged peak (or Cobalt Coastlands' volcanic island / Snowpoint Temple) anchors the horizon so the player navigates by *visual sightlines* rather than staring at a minimap.
  - **Biome Temperature Coding:** Warm terracotta/ochre plateaus, cool misty teal marshes, pale lavender highlands, lush emerald valleys—every zone owns a **distinct hue-temperature signature** readable in half a second.

---

## Part 2: Visually Acclaimed Pokémon Fangames & ROM Hacks

### 2.1 Pokémon Rejuvenation (v13.5+ Rebuilds)

Developed in RPG Maker XP / Pokémon Essentials by Jan and the Rejuvenation team, v13–v13.5+ represents the pinnacle of what RMXP's 3-layer tile engine + parallax + event overlays can achieve when pushed with modern art direction.

- **East Gearen City & Neo East Gearen:**
  - Early East Gearen establishes gritty industrial-harbor identity through **dense multi-block urban districts**, railway tracks, piers, power-plant infrastructure, recessed plazas, and color-coded streetway/district accents that help players build a mental map quickly.
  - *Crucial Renovation Lesson (East Gearen -> Neo East Gearen):* Players praised Rejuvenation's architectural glow-up, yet community critiques highlighted an essential level-design truth: **when renovating a beloved city, preserve recognizable emotional landmark footprints** (signature shops, plazas, sewer entrances, iconic street color lines) rather than replacing them with sterile, unrecognizable offices.
- **Grand Dream City (GDC):**
  - The benchmark for multi-district RMXP metropolises. Rather than one sprawling homogeneous concrete grid, GDC fractures into **visually distinct thematic wards**—Central Square (monumental plaza & fountains), Judicial District (formal marble & symmetry), Night Market / Back-Alleys (tight warm-lit stalls, neon accents, cool dusk ambient tones), Scholar District (leafy academic courtyards), and Festival Plaza.
  - Uses **multi-height building facades (4–7 tiles tall)**, elevated skywalks/stairs, dense lamp-post lighting pools, and parallax sky/cityscape edges to shatter RMXP's flat-tabletop feel.
- **Terajuma Island & Kakori Village:**
  - Masterclass in **tropical verticality & ecological layering**. Kakori Village doesn't sit on a flat green rectangle—its timber-and-thatch structures cling to terraced volcanic slopes overlooking a deep turquoise bay, wrapped in layered palm canopies, hanging vines, wooden footbridges, and waterfall vistas.
- **Goldenleaf Town & Wispy Ruins:**
  - Cohesive **autumnal melancholy**: burnt-amber trees, fallen leaf scatter, desaturated mossy stonework, subtle misty fog overlays, and an elevated gothic manor hill that looms over the town's northern skyline.
- **Kristiline Town:**
  - Frozen coastal settlement using **translucent ice sheets layered over visible dark water**, snow-draped roofs, and a cool glacier-blue screen tint offset by warm golden window/lantern glows—an exemplary warm-vs-cool contrast study.
- **Sheridan Village:**
  - Highland terraced village featuring steep stone stairways, cherry-blossom petals, stepped highland streams, and traditional timber rooflines framed against mountain vistas.
- **Amethyst Cave & River's End (Peak Interconnected Dungeon Design):**
  - Widely cited by fans as one of the best-designed interconnected dungeons in any Pokémon game (mainline or fangame). Instead of linear gray corridors, Amethyst Cave layers **glowing violet crystal spires**, subterranean riverbanks, multi-tier cliffs, ancient Garufan ruin chambers, and **Metroidvania-style progressive visual foreshadowing**: on your first visit you *see* sealed ledges, waterfalls, and deep crystal chambers across chasms, creating intense curiosity when you return later with Rock Smash, Surf, and Rock Climb.
- **Valor Mountain:**
  - Combines dramatic **volcanic chasm parallax backdrops**, narrow multi-elevation catwalks, and **elemental mood-shifting states** (shifting the cavern's entire visual palette and traversal routes between fiery magma, tranquil crystal, and frigid ice).

**Core RMXP Technical Craft Learned from Rejuvenation:**
1. **Tall Multi-Tier Cliffs (3–6 tiles high)** with distinct rock strata, overhanging lip tiles, and cast ground shadows at the base.
2. **Parallax Panoramas** behind elevated bridges, mountain summits, and caverns so voids feel bottomless instead of solid black.
3. **Non-Rectangular Diagonal Paths** sculpted with 45° border tiles, grass encroachments, and stepped stones.
4. **Custom Atmospheric Overlays** (subtle soft-light fogs, sunbeams, localized warm light glows over streetlamps and doorways).

---

### 2.2 Pokémon Desolation

Desolation is revered within the RebornEvo ecosystem for **cinematic mood, disciplined lighting, atmospheric interiors, and grounded socioeconomic worldbuilding**.

- **Cellia City (Docks, South, Central, North, Manor, Undercity):**
  - Shows how **architectural materials and street density tell a class story** without a line of dialogue. Cellia Docks features salt-weathered planks, cargo crates, cranes, and choppy harbor water; Cellia South/Central tighten into warm brick-and-cobble commercial alleys; Cellia North and Manor open into wrought-iron gates, manicured hedges, wide stone drives, and stately silhouettes; Cellia Undercity drops into claustrophobic pipes, damp grates, and harsh pools of artificial light.
- **Blackview City:**
  - A crumbling southeastern industrial metropolis built like a **textured, grimy labyrinth**: scrap metal piles, cracked asphalt, dark weathered masonry, and **diegetic neighborhood markers painted on homes** so residents (and players) can navigate the tangle. Beneath its café lies the **Blackview Fight Club**—a moody basement with scattered bar tables surrounding a central **sunken battle sandpit** lit from above, demonstrating how **sunken floor geometry + warm spotlight contrast** turn a simple interior into a cinematic set piece.
- **Addenfall Woods & Silver Rise:**
  - Dense, multi-canopy forest corridors where overlapping treetops cast cool dark-green pools across the forest floor, broken by warm dappled clearings and mossy logs. Silver Rise pairs stark rocky ascents and cavern openings with brooding overcast lighting and elevated overlook ledges.

**Core Craft Learned from Desolation:**
- **Shadow Grounding & Ambient Restraint:** Desolation rarely floods a map with flat, maximum-saturation daylight. By pulling ambient ground values slightly darker and cooler, every warm doorway light, café window, fire barrel, and character sprite acquires rich cinematic depth.
- **Cinematic Arrival Framing:** Entering a major district or hidden interior consistently frames the room's signature landmark or mood anchor directly along the arrival sightline.

---

### 2.3 Pokémon Reborn (E19 Rebuilds)

Reborn's Episode 19 revamps transformed early-era RMXP maps into a showcase of **environmental storytelling, navigable clutter discipline, and dramatic city-wide transformation contrast**.

- **Ward-by-Ward Storytelling:** Every ward of Reborn City has an immediate visual thesis—**Peridot** (polluted neon-green canals, smokestacks, cracked pavement), **Obsidia** (shattered asphalt split open by giant encroaching roots and vines, plus the claustrophobic multi-floor Obsidia Slums), **Coral** (misty harbor piers and lighthouse), **Onyx** (crisp paved trainer academy courtyards), **Beryl** (ruined highway bridge suspended over a dark forest chasm), and **Byxbysion Wasteland** (twisted toxic-purple flora and broken masonry).
- **Environmental Clutter vs. Navigable Lanes:** In E19, broken bricks, weeds, trash, puddles, and scorch marks densely dress the margins and alley corners, *while main circulation lanes remain visually continuous and 2–3 tiles wide* so players never snag on invisible decorative debris.
- **Elevation Terraces, Tourmaline Desert & Underground Railnet:**
  - **Tourmaline Desert** breaks flat-sand monotony with wind-sculpted dune cliffs, sunken oasis pools, wrecked trains, and tall ruined towers acting as visual triangulation beacons across open sand.
  - **Underground Railnet** uses rusted iron tracks as natural leading lines and visually distinct dark cracked wall patches as clear, fair affordances for Rock Smash secrets.
- **Transformation Contrast (Ruined -> Renovated Reborn City):**
  - Reborn's greatest mapping triumph: when the city is restored, the **spatial skeleton and landmark placements stay familiar**, while palettes shift from ash-gray/rust to clean stone/emerald parklands, broken roads heal into manicured boulevards (such as revamped Obsidia Park), and new NPC vignettes populate previously empty ruins. Players *feel* their impact because their mental map stays intact while the world blooms.

---

### 2.4 Standout Fangames & ROM Hacks

| Title | Engine / Era | Signature Visual & Level-Design Mastery | Actionable Craft Takeaway |
| :--- | :--- | :--- | :--- |
| **Pokémon Xenoverse** | RMXP / Essentials (Gen 5 hybrid) | Custom high-craft Gen-5-inspired tilesets; diagonal **sunbeams / volumetric light shafts** and soft bloom; shimmering water reflections & multi-frame shoreline foam; sweeping "wow moment" vista arrivals; deeply detailed interiors with directional window light. | Pair crisp Gen-5-scale architecture with **subtle directional light shafts** and **water reflections** to elevate static tilemaps into living scenes—without letting glow overlays wash out sprite outlines. |
| **Pokémon Insurgence** | RMXP / Essentials | Strong biome-and-cult visual identities (volcanic fortresses, ancient shrines, snowy towns); readable stylized overworld clarity; high-personality interiors and Secret Base customization. *(Critical lesson from retrospectives: several older routes and dungeons suffer from overly wide, sparse flat corridors.)* | Distinct thematic color/prop motifs make regions memorable, but **never sacrifice compact spatial tension** for sheer map dimensions. |
| **Pokémon Uranium** | RMXP / Essentials | Sharp **industrial-vs-tropical** biome contrast across Tandor (sun-drenched archipelago beaches & jungles vs. stark hazard-striped nuclear facilities and fallout zones), paired with weather-driven atmosphere. | Use **macro biome contrast** (organic coastal warmth vs. cold geometric industry) to give regional progression dramatic visual rhythm. |
| **Pokémon Tectonic** | RMXP / Essentials (Modern) | Contemporary Essentials craft: non-grid organically curving trails, rich ecological ground clutter, multi-elevation cliffwork, disciplined color-value separation, and compact exploration loops with zero wasted empty screenfuls. | Every 16×12 viewport should contain **layered elevation, organic trail curvature, and an active visual focal point**—never blank grass filler. |
| **Pokémon Unbound** | GBA ROM Hack (FireRed base) | Widely voted the #1 GBA ROM hack map architecture: steep snow peaks, pine forests, coastal towns, and dark industrial mines in Borrius; custom Gen-4/5-styled tiles fitted to GBA constraints; **dynamic day/night lighting** where windows and streetlamps actually switch on at dusk; multi-tier dungeons with memorable landmarks. | Proves that **disciplined tile economy + dynamic warm night lighting + dramatic elevation contrasts** outperform bloated uncoordinated tilesets. |
| **Pokémon Gaia** | GBA ROM Hack (FireRed base) | Authentic Nintendo-grade restraint: pristine **value hierarchy**, calm breathable negative space, cohesive classical/archaeological ruin motifs woven across towns and routes, zero over-cluttered "tile vomit." | **Restraint is a superpower.** Well-proportioned negative space around crisp focal buildings reads far more professionally than stuffing every spare tile with random props. |
| **Pokémon Emerald Seaglass** | GBA ROM Hack (Emerald base) | Reimagines Hoenn in an expanded GBC-meets-GBA pastel/jewel-tone aesthetic: **extraordinary palette cohesion**, muted low-noise grounds, bold high-contrast sprite outlines, and luminous water/foliage tints. | **Palette harmony and figure-ground separation matter more than pixel resolution.** A cohesive 4-tone muted ground with crisp sprites looks breathtaking at any resolution. |
| **Pokémon Odyssey** | GBA ROM Hack (FireRed base) | Etrian-Odyssey-inspired **Stratum dungeon architecture**: each Yggdrasil Stratum owns an unmistakable biome palette (emerald canopy, azure crystal grotto, autumn highlands, volcanic depths), sinuous non-rectangular paths, multi-tier vista ledges, and rich micro-vignettes. | Treat every major dungeon or region zone as a **distinct visual Stratum** with its own signature ground hue, wall material, flora, and focal props so zero areas blur together. |

---

## Part 3: Exhaustive Craft Taxonomy — Failure Modes vs. Masterwork Patterns

Every pattern below is calibrated for 2D top-down 3/4-perspective Pokémon maps (specifically RMXP/Essentials' `32×32px` tile grid and `512×384` / `16×12` tile viewport, while remaining universal across GBA/NDS pixel-art mapping).

---

### A. Grid-Breaking & Organic Geometry

#### Core Law
A tilemap runs on a square grid, **but the player should never *feel* the square grid** in organic environments—and even in formal urban grids, irregular setbacks, cutouts, and natural borders must prevent the map from reading like a spreadsheet or Lego diorama.

#### Amateur / Procedural Failure Modes
- **The Box-Room Exterior:** Drawing a rectangular outer border of trees/cliffs first, then dropping rectangular grass patches and rectangular houses inside it (the "Pallet Town Lego box" trap).
- **90-Degree Path Elbows:** Roads and trails that travel in rigid straight lines and snap at sharp 90° corners with uniform 2-tile width from start to finish.
- **Edges-In Mapping:** Painting the map perimeter first and trying to fill inward; this locks the map into a boxy frame and leaves awkward empty voids in the center.
- **Blind Mirror Symmetry:** Placing identical trees, flower beds, rocks, or houses symmetrically on the left and right halves of a natural route or residential town, making the environment look machine-generated.
- **Flat Straight Shorelines & Cliffs:** Water banks or rock walls running in unbroken 15-tile horizontal/vertical ruler lines.

#### Masterwork Patterns
- **Inside-Out Construction (Barebone First, Decorate Last):** Start at the map's core focal point with 3–5 bare ground tiles (walkable path, elevation tier, water, blocked mass). Playtest the flow *before* placing a single flower or barrel; wrap the natural outer borders organically around the playable silhouette afterward.
- **Natural Terrain Before Architecture:** Sculpt cliffs, rivers, coasts, and forest peninsulas *before* placing city buildings so the settlement visibly adapts to geography (curving around a cove, stepping up a ridge) rather than geography looking trimmed to fit a square town.
- **Focal Symmetry + Organic Asymmetry:** Reserve strict bilateral symmetry *only* for monumental civic/ceremonial focal axes (a cathedral entrance, a League Hall staircase, a grand plaza fountain). Surround even symmetrical monuments with **asymmetrical foliage, varied flanking setbacks, and natural terrain irregularity**.
- **Staggered Building Setbacks:** Offset neighboring houses by 1–3 tiles vertically (Y-axis) and vary lot widths/depths rather than lining all doors on a single horizontal scanline.
- **Stepped Diagonal & Irregular Sculpting:** Break every straight cliff, shoreline, or forest edge every **3–5 tiles** with a 1–2 tile jog, diagonal corner tile, jutting rock outcrop, or recessed cove. In dirt paths, taper widths naturally (`2 -> 3 -> 2 -> 4` at junctions) using grass-encroachment transition tiles.
- **Golden Ratio Compositional Anchoring:** When a map feels stiff or overly centered, offset the primary landmark or pond toward the ~1/3 or ~2/3 compositional intersections rather than dead center.

---

### B. Verticality, Elevation & Cliff Architecture

#### Core Law
An outdoor Pokémon map must **never feel like a flat tabletop**. Even coastal plains and starter towns need at least **two distinct altitude planes** (e.g., lowered shoreline/river basin + town terrace + elevated overlook ridge); mountainous or dramatic maps should stack **3–4 readable elevation tiers**.

#### Amateur / Procedural Failure Modes
- **1-Tile "Speed-Bump" Cliffs:** Using single-tile-tall rock ledges everywhere, which read like low garden curbs rather than real geological elevation.
- **Floating / Ungrounded Cliff Bases:** Cliff walls meeting grass or sand with a razor-sharp clean pixel seam and zero cast shadow or talus/pebble transition, making rock look pasted on top of the floor.
- **Zero Depth Planes:** Everything sits on one uniform plane—no foreground overhang, no mid-ground plateau, no lower vista or distant parallax backdrop.
- **Unconnected Terrace Geometry:** Overlapping an upper cliff terrace onto a lower rock face without proper angled transition/triangle junction tiles, leaving raw clipped edges.
- **Dead-Black Map Voids on Elevated Maps:** High cliffs or skywalks bordered by solid `#000000` empty canvas instead of a sky/cloud/valley parallax panorama.

#### Masterwork Patterns
- **Multi-Row Cliff Height Ratios:** Scale cliff face height to match narrative weight:
  - Subtle terrain terrace / embankment: **2 tiles** of rock face.
  - Standard outdoor route / town ridge: **3–4 tiles** of rock face.
  - Dramatic canyon, crater, mountain vista, or grand overlook: **4–6+ tiles** of rock face with stratified bands or fissures breaking vertical tiling repetition.
- **Wall-Base Ambient Occlusion (AO) & Cast Shadows:** Ground every vertical cliff face, retaining wall, and building foundation with a **conservative 1-tile-max drop shadow / wall-base AO strip** (darkened, slightly cool-shifted tint at ~25–40% opacity or palette-stepped darker ground tile), plus occasional small pebbles/tufts tucked into base crevices. Never cast unrealistically long 3-tile shadows that collide messily with sprites and walkways.
- **3-Plane Depth Composition (FG / MG / BG):**
  - *Foreground:* Overhanging tree canopies, upper-tier cliff rims, or bridge railings crossing above/below the player.
  - *Midground:* The crisp, fully readable walkable plane with clear shadows and landmarks.
  - *Background:* Lower terraced valleys, distant rooftops/waterfalls visible below an overlook, or a **scrolling parallax panorama** (clouds, sea horizon, canyon abyss, distant mountain silhouettes) behind high ledges.
- **Vista Overlooks & Rewarding Bridges:** Designate specific cliff promontories with low wooden railings, benches, or clear sightlines looking out over water, town roofs, or later routes. Pair elevation shifts with substantial **stone stairs (2–3 tiles wide)**, **wooden ramps**, **cantilevered bridges**, and **one-way jump ledges** for crisp vertical choreography.
- **Proper Angled & Terrace Connectors:** Use 45° diagonal cliff corners and dedicated ground-meeting triangle tiles wherever a higher cliff terrace meets a lower rock face (as formalized in top-down pixel tileset engineering).

---

### C. Ground, Value Hierarchy & Color Discipline

#### Core Law — The #1 Visual Law of 2D RPGs
**Ground must recede; sprites, architecture, and focal props must pop.** If the player character or an NPC does not separate from the ground within 100 milliseconds—even in grayscale—you have a **value and saturation hierarchy failure**, not a drawing failure.

#### Amateur / Procedural Failure Modes
- **Radioactive / High-Chroma Ground:** Neon `#00FF00` grass or harsh high-contrast cobblestone grids that fight the player's eyes and drown out character sprites.
- **Noisy Checkerboard / High-Frequency Texture Spam:** Filling every walkable tile with busy pebbles, bright blades, or dark brick mortar outlines so the floor vibrates visually when the camera scrolls.
- **Sterile Single-Tile Plastic Floor:** Repeating one identical flat tile across 40 tiles with zero tonal variation, wear, or organic texture transitions.
- **Busy-Next-to-Busy Collision:** Placing a high-frequency pebble dirt tile directly beside an equally noisy dense grass tile without negative space or clean edge transitions.
- **Disconnected Biome Palettes:** Mixing mismatched tileset rips (e.g., hyper-saturated Gen 3 neon grass + desaturated Gen 5 concrete buildings + black-outlined RPG Maker RTP trees) so assets look collaged from different games.

#### Masterwork Patterns
- **Strict Value & Saturation Hierarchy (The "Squint / Grayscale Test"):**
  - **Walkable Ground:** Low internal contrast (narrow value band of 2–3 closely spaced steps), desaturated by ~15–25% relative to interactive sprites (referencing Slynyrd's empirical background-readability adjustment: **Saturation −20, Contrast −15, Brightness +10 to +15** for receding background layers).
  - **Architecture & Large Terrain Masses (Roofs, Cliffs, Tree Canopies):** Medium-high value contrast with grounded dark bases and readable directional lighting.
  - **Interactive Entities (Player, NPCs, Overworld Pokémon, Item Balls, Doors, Signs):** Highest local contrast, crisp dark outlines, and cleanest chroma accents so the eye snaps to them instantaneously.
- **Texture Frequency Contrast & Negative Space:** Pair a **calm, airy primary ground** (mostly smooth tone with subtle soft tufts) against **sparser textured accent variants** (3–4 subtle grass variants: ~70% calm base, ~20% light tuft, ~8% clover/pebble, ~2% flower/leaf). As Slynyrd's tile design law states: *avoid letting key texture clusters touch across tile seams, and never put a busy texture next to another busy texture without breathing room*.
- **Hue-Shifted Cohesive Palettes (Zero Pure Black/White Neutrals):** Shift shadows gently toward **cool hues (blue/indigo/purple)** and highlights toward **warm hues (yellow/cream/peach)** within a unified biome temperature. Keep rocks sharing closely related earthy undertones with the local soil so boulders feel geologically born from the terrain.
- **Natural Ground Wear & Micro-Transitions:** Add subtle dirt wear at doorways, stair bottoms, path bends, and bench feet; soften grass-to-dirt and sand-to-grass boundaries with irregular feathered transition tiles; place occasional sky-tinted puddles and canopy/eave shadow patches to anchor vertical forms to the ground.

---

### D. Path & Circulation Hierarchy

#### Core Law
A player must be able to distinguish **where they are supposed to walk**, **where optional exploration branches**, and **what is blocked** in **under 0.2 seconds** without bumping into invisible walls or second-guessing decorative tiles.

#### Amateur / Procedural Failure Modes
- **Monolithic Single-Path Type:** Using the exact same 2-tile dirt or pavement tile for a capital city's main avenue, a side alley, a farmhouse driveway, and a mountain trail.
- **Bottleneck Whiplash:** Giving the player a grand 7-tile-wide road and suddenly choking them through an awkward 1-tile gap between a fence and a tree (breaks movement rhythm and feels cramped).
- **Buildings Plopped Directly on Roads:** Placing building footprints overlapping active street tiles with zero sidewalk, curb, or setback apron.
- **Ambiguous Collision Affordance:** Low rocks, thick bushes, or dark shadow tiles that look walkable but block movement—or conversely, raised curbs/logs that look solid but are passable.
- **Cramped City Mazes on the Critical Path:** Forcing players to snake through a labyrinth of residential backyards just to cross from the west gate to the Pokémon Center or east exit.

#### Masterwork Patterns
- **3-Tier Circulation Hierarchy:**
  1. **Primary Arteries (Main Avenues / Trade Roads):** `3–4` tiles wide; crisp paved stone, brick, or bordered cobble; edged with curbs, low stone trim, lampposts, or crosswalks; direct, intuitive sightlines connecting entrances to major landmarks (Poké Center, Gym, Guild/HQ, Plaza).
  2. **Secondary Side Lanes / Alleys:** `2` tiles wide; slightly narrower material (worn cobble, packed gravel, wooden boardwalk) branching smoothly off the main artery toward shops, residential clusters, and optional sidequests (the Goldenrod City rule: *keep the main spine clean; hide complexity in optional offshoots*).
  3. **Tertiary Organic Trails / Wilderness Paths:** `1–2` tiles wide (widening to `3` at clearings); irregular worn dirt, stepping stones, or damp forest mulch with feathered grass edges.
- **Two-Layer Metropolis Paving:** In large cities (like Saffron or Rejuvenation's GDC), lay a **base pedestrian pavement/plaza layer** that buildings sit cleanly upon, then paint the **distinct road/avenue layer** on top with curbs and crosswalks connecting primary landmarks. Break vast concrete expanses with **irregular grass garden cutouts** around building foundations and central park squares.
- **Natural Junction Widening & Stair Landings:** Widen paths by 1–2 tiles wherever two routes intersect, at every doorway apron, and at the top and bottom of every staircase (minimum 2-tile clear landing before turning) so movement flows effortlessly.
- **Consistent Passable Corridor Rhythm:** Maintain smooth width transitions (e.g., `4 -> 3 -> 2` tiles via gradual tapers, never `7 -> 1`). Keep main city traversal lanes uncluttered (≥2 tiles clear width between decorative props and NPCs).

---

### E. Vegetation & Ecological Realism

#### Core Law
Real ecosystems grow in **layered vertical strata and organic clusters governed by sunlight, moisture, and shelter**—never in uniform marching rows or solid wallpaper borders.

#### Amateur / Procedural Failure Modes
- **"Tree Wallpaper" Rectangles:** Surrounding an entire map with a solid, unvaried 3-tile-thick rectangular wall of identical cloned trees with perfectly straight inner edges.
- **Polka-Dot Scattering:** Placing single trees, bushes, or flowers at uniform 3-tile intervals across an open lawn like wallpaper dots.
- **Single-Layer Flora:** Only placing full-sized trees + uniform rectangular tall-grass squares, with zero intermediate shrubs, saplings, fallen leaves, stumps, or ground-cover gradients.
- **Botanical Absurdity:** Placing tropical palms next to alpine pines on a desert cliff, or growing lush wildflowers in the middle of a heavily trafficked cobblestone road.
- **Unshaded Floating Canopies:** Stacking overlapping trees without darkened trunk/ground shadows underneath, or omitting top-canopy overlap tiles on Layer 3 so sprites awkwardly clip over treetops.

#### Masterwork Patterns
- **The 5-Layer Ecological Flora Stack:**
  1. **Tall Canopy Overlap (Layer 3 / Priority):** Overlapping crowns of primary trees creating lush depth and overhead framing; sprites pass cleanly *behind* upper crown tiles.
  2. **Mid-Height Trees & Species Accents:** Mix 2–3 biome-authentic species (e.g., dense oak + slender pine + flowering accent tree, or varied palette swaps of a clean base canopy). Note Slynyrd's silhouette rule: *use symmetrical, visually stable shapes for repeating forest masses, and save unique asymmetrical hero trees (gnarled oaks, weeping willows, cherry-blossom centerpieces) for rare focal POIs*.
  3. **Understory Shrubs, Ferns, Logs & Stumps:** Tuck low bushes, berry shrubs, fallen moss logs, and tree stumps *tightly against tree trunks, fence corners, and cliff bases*—where shade-tolerant undergrowth actually thrives.
  4. **Encounter Tall Grass & Wildflower Patches:** Shape tall grass into **organic asymmetric glades** hugging forest margins, water banks, or recessed alcoves rather than rigid `4×4` squares dropped in the center of a road. Pair tall grass edges with 1–2 accent flower tufts.
  5. **Micro Ground Litter:** Sparse fallen petals, autumn leaves, pinecones, exposed roots, or clover tufts near canopy edges to blend trunks organically into the earth.
- **Odd-Numbered Organic Clustering (3 / 5 / 7 Rule):** Group trees, bushes, flowers, and rocks in tight uneven clusters of **3, 5, or 7** with varying spacing (a large anchor + medium neighbor + small satellite) separated by clean open negative space.
- **Irregular Forest Margins & Jutting Peninsulas:** Carve forest borders with staggered canopy depths—push tree peninsulas 2–4 tiles inward to divide large areas into intimate pockets, recess hidden alcoves 2–3 tiles deep for secret items, and feather edges with saplings/shrubs so the forest transitions naturally into clearings.
- **Style Consistency Lock:** Never mix rigid Game-Freak-style tiled tree blocks with painterly organic scattered trees in the same map; commit cleanly to one ecological grammar per project.

---

### F. Architecture, Urban Composition & Scale

#### Core Law
Towns and interiors must feel **physically inhabited, proportionally believable to the chibi sprite scale (`1 tile ≈ 2–3 real-world steps`), and architecturally unified per district**—never like a handful of isolated miniature houses scattered randomly across an empty green field.

#### Amateur / Procedural Failure Modes
- **Isolated Houses in a Grass Vacuum:** Dropping 4 identical small houses 10 tiles apart in a huge empty grass meadow connected by skinny straight lines.
- **Flat-Roofline Monotony:** Every building in a city having the exact same height (`3` tiles) and footprint width (`4` tiles), producing a boring horizontal bar skyline.
- **Naked Wall-to-Ground Seams:** Building walls dropping straight onto bare grass/pavement with zero foundation trim, zero cast shadow, and zero human-scale attachments.
- **Giant Empty Interior Boxes:** An `18×14` house or Pokémon Center interior with a tiny desk in the back wall, 2 potted plants in the corners, and 150 tiles of barren blank carpet in the middle (forcing the player to take the real-world equivalent of 20–30 paces just to cross a bedroom!).
- **Random Rainbow Roofs:** Giving adjacent houses unrelated garish neon colors with no regional material logic.
- **Door Fatigue vs. Ghost Town:** Making every single building in a 25-building metropolis enterable with copy-pasted empty interiors—OR giving a cozy 5-house village zero enterable homes.

#### Masterwork Patterns
- **1:2:3 Skyline Silhouette Variation:** Vary architectural massing deliberately across every urban vista:
  - **Tier 1 (Small / Intimate — 3–4 tiles tall):** Cottages, market kiosks, boathouses, sheds, residential homes.
  - **Tier 2 (Medium / Civic — 5–6 tiles tall):** Inns, cafés, shops, guildhalls, Poké Centers, apartment blocks.
  - **Tier 3 (Grand / Landmark — 7–10+ tiles tall):** Gyms, museums, clocktowers, corporate HQs, lighthouses, temples, cathedrals.
  - Place Tier 3 landmarks at **elevated terraces, central plazas, or axial road terminations** so they anchor the city's silhouette from multiple screens away.
- **Building Clustering & Urban Fabric:** Group residential and commercial structures into cohesive blocks (1–2 tile alleys or shared courtyards between neighbors) to create convincing street walls and enclosed plazas, leaving deliberate open green parks or waterfront promenades for contrast.
- **Grounding Attachments (Anchoring Walls to Life):** Dress building facades and perimeter footprints with functional attachments: **striped awnings over shopfronts, balconies, chimneys, window boxes, hanging signs, mailboxes, bicycle racks, stacked crates, trash bins, planters, low hedges, and warm streetlamps** flanking doorways.
- **Unified Regional Material & Roof Harmony:** Give each town/district a **coherent 2–3 material architectural DNA** (e.g., coastal whitewashed plaster + terracotta/slate roofs; mountain dark cedar + copper patina; industrial weathered brick + corrugated steel). Reserve one distinct accent hue for functional civic buildings (e.g., Poké Center crimson/teal roof) so players spot healing hubs instantly.
- **Smart Metropolis Filler Buildings:** In large cities (Saffron, Castelia, GDC), distribute **3–5 primary landmarks** evenly to give every quadrant purpose, pick **5–8 meaningful enterable secondary interiors**, and deliberately use **doorless architectural filler buildings** to build dense believable skyline mass without exhausting players with empty clone rooms.
- **Compact Chibi-Scale Interiors (Zero Dead Floor Space):**
  - Size rooms tightly to their real function: a cozy house living room is **`8×7` to `11×9` tiles**; a shop or café is **`10×8` to `14×10`**; only monumental halls (Grand Pokémon Centers, Museums, Gyms, Palaces) justify `18×14+`—and even then, **subdivide the floor into purposeful zones** using rugs, sunken/raised platforms, display cases, counters, seating islands, columns, and indoor planters.
  - Dress the **north wall continuously** (windows casting angled light pools onto the floor, framed art/maps, bookshelves, clocks, wall sconces, noticeboards—never 8 consecutive tiles of blank wallpaper).
  - Use **asymmetric lived-in clutter** (an angled chair pulled slightly out, a mug on a side table, stacked books, a pet Pokémon bed beside a hearth, an indoor rug anchoring the seating group).

---

### G. Water, Coasts, Rivers & Bridges

#### Core Law
Water is a **three-dimensional transparent medium with depth, movement, shoreline erosion, and light reflection**—never a flat opaque blue rectangle stamped inside grass.

#### Amateur / Procedural Failure Modes
- **Flat Monochrome Blue Pools:** Single-color water autotiles meeting dry grass at a harsh 1-pixel razor line with zero bank, sand, shallows, or foam.
- **Bath-Tub Rectangles:** Rectangular ponds and straight canal-like "natural" rivers with constant 3-tile width and zero bends, sandbars, or eddies.
- **Floating Bridges:** Bridges spanning water with no vertical pilings/piers touching the water surface and zero cast shadow underneath, making them look like stickers taped over blue paint.
- **Stiff Waterfall Strips:** A flat scrolling blue rectangle pasted down a cliff with no top crest curvature, no white aerated mist at the bottom, and no darkened plunge pool.
- **Over-Noisy Fast Water Animation:** High-contrast white squiggles strobing rapidly across every tile, fatiguing the eye.

#### Masterwork Patterns
- **The 5-Band Layered Shoreline:**
  1. **Wet Shore / Eroded Bank:** Slightly darker damp sand, pebbles, timber bulkheads, or vertical grassy embankment (`1` tile drop with exposed earth/stone) framing the water edge.
  2. **Animated Shoreline Foam & Reeds:** Gentle slow-pulsing white crest foam along coastal edges; cattails, reeds, and mossy shoreline rocks tucked into river bends and coves.
  3. **Luminous Shallows (`1–2` tiles wide):** Translucent lighter cyan/aqua band showing subtle submerged sand or pebbles beneath.
  4. **Mid-Depth Water:** Calm mid-tone hue with gentle interconnected caustic/ripple blobs (Slynyrd's water craft: *low-contrast wavy blob network, subtle 1px highlights + shadow offset 2px below, calm 2–3 frame animation with a 50% opacity crossfade frame so motion glides smoothly rather than strobing*).
  5. **Deep Water / Reef Trench:** Darker saturated marine/indigo zone in offshore seas, crater lakes, or deep river centers—doubling as a visual affordance for Dive spots or impassable deep-ocean borders.
- **Natural Hydrology & Maritime Dressing:** Give rivers organic S-curves (widening at bends/basins, narrowing through rocky gorges) and logical sources (flowing *from* mountain waterfalls/springs *to* lakes or the sea—never starting and ending nowhere). Populate water with **half-submerged rocks, wooden pilings, lily pads, floating buoys, moored rowboats, cantilevered piers, and coastal lighthouses**.
- **Complete Waterfall Anatomy:** Every waterfall needs four visual parts: (1) an **upper water reservoir/stream** feeding it, (2) a **curved white-foamed crest lip** over the cliff edge, (3) **vertical aerated plunge columns** with subtle cliff-shadow borders on the left/right edges, and (4) a **frothing mist-and-spray basin** expanding outward into a darker plunge pool at the base.
- **Bridge Height & Shadow Read:** Anchor every bridge with **stone abutments or wooden pilings** meeting the bank and water, add **side railings/posts** to define silhouette, and place a **distinct dark cast shadow on the water 1–2 tiles directly below the span**—the wider the offset between bridge and shadow, the higher the bridge feels above the river.

---

### H. Caves, Dungeons & Ruins

#### Core Law
A great Pokémon dungeon is **an architectural journey with shifting spatial rhythm, readable verticality, and distinct landmark chambers**—never a dark gray oval maze of copy-pasted corridors.

#### Amateur / Procedural Failure Modes
- **"Flat Dark Gray Oval Rooms":** Single-elevation brown/gray blobs linked by narrow tunnels where every screen looks identical and players rely solely on trial-and-error to orient themselves.
- **Uniform Ambient Lighting (Or Pitch-Black Frustration):** Either flat uniformly lit gray rock with zero depth/atmosphere, OR pitch-black Flash darkness with zero visual guides or lighting pools.
- **Unreadable Ceiling/Wall Massing:** Rock ceiling fill using the exact same brightness/texture as the walkable floor, making it hard to tell solid wall mass from open floor at a glance.
- **Disorienting Multi-Floor Ladders:** Placing ladders arbitrarily across B1F/B2F/1F with zero spatial correspondence so players lose all mental geometry of the cave.
- **Zero Environmental Purpose:** Empty rock corridors with nothing telling the player *what* this cave is (a flooded mine? a volcanic magma tube? an ancient crystal shrine? an ice glacier?).

#### Masterwork Patterns
- **Depth-of-Mass Wall Separation:** Make impassable solid rock/ceiling mass **significantly darker and lower-contrast** than the walkable cavern floor (and clearly framed by a crisp lighter rim/bevel edge on top of cliff walls). Walkable stone should stay clearly mid-valued and calm; recessed chasm voids drop near-black or reveal a misty subterranean parallax below.
- **Multi-Elevation Cavern Architecture:** Layer every dungeon with **elevated catwalks, wooden mine trestles, stepped stone terraces, subterranean bridges spanning glowing magma or turquoise underground rivers, and chasm overlooks** where the player can spot lower floors or treasure ledges beneath them.
- **Distinct Chamber Identity & Signature Focal Landmarks:** Give every major room or stratum a unique visual anchor so no two rooms blur together:
  - *Crystal / Geode Chamber:* Glowing amethyst/emerald crystal spires casting colored light pools onto wet cavern floors.
  - *Subterranean Grotto:* Overhead **skylight/fissure sunbeams** illuminating an underground mossy pool and glowing fungi.
  - *Abandoned Mine:* Iron rail tracks (natural leading lines), timber support beams, ore carts, lantern posts at rhythmic 5–7 tile intervals, cracked rock-smashable side seams.
  - *Ancient Ruins:* Fallen fluted columns, moss-choked mosaic tiles, carved braziers, glowing runic reliefs, and sunken staircases.
- **1:1 Vertical Spatial Correspondence:** Follow Game Freak's classic multi-floor mapping discipline: align staircases and ladders roughly **1:1 in X/Y coordinate space** across adjacent floors (`1F -> B1F -> B2F`) whenever possible so the player builds an accurate 3D mental model of the dungeon.
- **Environmental Wayfinding & Fair Secret Tells:** Use rhythmic wall-mounted torches/lanterns, rail tracks, glowing moss trails, or water currents to gently lead the eye along the primary route, while signaling optional secrets with subtle consistent visual tells (cracked dark wall seams, recessed alcoves, partially visible bridge ends).

---

### I. Lighting, Atmosphere, Weather & Parallax

#### Core Law
Lighting is not an afterthought filter slapped over a finished map—it is **directed contrast between ambient tone and focal light pools** that creates mood, time-of-day immersion, and instant visual hierarchy.

#### Amateur / Procedural Failure Modes
- **Over-Aggressive Screen Tint / Muddy Fog:** Applying heavy 50% opacity gray/blue fog or extreme RGB screen tints that crush contrast, turn white sprites gray, and wash out readability.
- **Unmotivated Random Glows:** Sticking bright additive lens-flare circles randomly across a bright midday meadow where light pools wouldn't physically register.
- **Conflicting Shadow Directions:** Trees casting shadows to the bottom-right, buildings casting shadows straight down, and cliffs casting shadows to the left on the same map.
- **Static Dead Air:** Zero environmental motion—no drifting petals, water shimmer, cloud shadows, chimney smoke, flickering lamp halos, or subtle weather particles.

#### Masterwork Patterns
- **Single Consistent Light Direction:** Establish one project-wide light vector (classic Pokémon 3/4 standard: **top-left to bottom-right** or **overhead slightly front-tilted**). Keep cast ground shadows conservative (`≤1` tile offset) and unified across cliffs, trees, buildings, and props.
- **Warm Focal Pools vs. Cool Ambient Tone (The Cinematic Golden Rule):**
  - In dusk, night, twilight forests, caves, snowy towns, and gritty cities, pull the ambient map tint slightly **cool and desaturated** (slate blue, deep indigo, overcast teal).
  - Anchor every **streetlamp, shop window, doorway, brazier, campfire, and lantern** with a soft, warm **2700K–3500K amber-gold additive light pool** (`15–35%` opacity feathered radial glow) on the ground and adjacent wall. This instantly turns every settlement into a cozy, screenshot-worthy haven and naturally guides player navigation at night.
- **Restrained Volumetric Overlays:** Use diagonal **sunbeams / god-rays** sparingly in forest glades, cathedral windows, and cave fissures at low additive opacity (`12–25%`), always angled consistently with the light source and never blocking dark sprite outlines. Use scrolling mist/cloud-shadow fogs at `10–20%` opacity so depth breathes without muddying pixel crispness.
- **District & Time-of-Day Tone Shifts:** Differentiate adjacent districts subtly via color temperature (e.g., misty cool-blue harbor docks -> warm golden sandstone market plaza -> crisp cool-emerald alpine overlook) and ensure dusk/night transitions dynamically illuminate building windows and streetlamps (the Unbound/Desolation standard).
- **Parallax Panoramas on Elevated & Edge Maps:** On cliff overlooks, skybridges, mountaintops, coastal horizons, and deep abyssal caverns, render a **multi-tone desaturated parallax backdrop** (distant mountain ridges, drifting cloud banks, starry abyss, sunlit ocean horizon) with a slower scroll rate to sell staggering depth beyond the tile grid.

---

### J. Micro-Storytelling & Lived-In Details

#### Core Law
Every prop and NPC must pass the **Plausibility & Purpose Test**: *"Would a real person put this here, or could this plant realistically grow here—and what quiet story does it whisper about the people and Pokémon who live in this space?"*

#### Amateur / Procedural Failure Modes
- **Random Prop Soup:** Sprinkling crates, barrels, logs, and flowers randomly in the middle of open grass or intersections just to "fill empty space."
- **Zombie NPC Scattering:** Standing 6 unrelated NPCs spaced evenly across an empty lawn staring straight south with zero context or interaction with their surroundings.
- **Benches Facing Walls:** Placing park benches facing directly into a hedge, blank brick wall, or facing away from the scenic lake/plaza right behind them.
- **Dead Prop Worlds (Zero Pokémon Presence):** Overworld cities where Pokémon only exist inside invisible random-encounter grass patches, with zero visible Pokémon helping workers, napping near cafés, or perched on rooftops.

#### Masterwork Patterns
- **Purposeful Environmental Vignettes:** Build tiny 3×3 to 5×4 tile storytelling clusters that reveal local economy, culture, and daily life:
  - *Harbor / Coastal:* Weathered fish crates + coiled rope + drying nets + a moored skiff + a Wingull perched on a piling + a fisherman leaning over the pier edge.
  - *Market / Café Street:* Striped stall awnings + fruit/berry crates + chalkboard menu + two small round tables with chairs angled inward + a warm string of lanterns overhead.
  - *Residential Back-Alley / Courtyard:* Laundry lines stretched between eaves + potted herb boxes beneath windows + a bicycle parked by a wooden fence + a small flower patch interrupting concrete pavement + a dog/cat Pokémon napping on a sunny stoop.
  - *Construction / Industrial:* Half-built wooden scaffolding + stacked beams + warning cones + dirt scuff patches + a Machop/Timburr assisting a worker.
  - *Scenic Overlook:* A wooden bench **explicitly oriented toward the actual vista** (water, lighthouse, canyon, monument), flanked by a waste bin or low lantern post.
- **Purposeful NPC Sightlines & Choreography:** Group NPCs into believable micro-scenes—two neighbors facing each other in conversation outside a house, a shopper browsing a market stall, a hiker resting by a trail signpost, a child chasing a small Pokémon around a fountain, a guard flanking a formal gate. Ensure NPCs never silently block 1-tile chokepoints.
- **Weathered Imperfection:** Add subtle cracks in older masonry with tiny weeds sprouting from seams, worn dirt tracks cutting diagonally across lawn corners where locals take shortcuts, and mossy discoloration near damp waterlines.

---

### K. 512×384 Viewport Framing & Spatial Pacing

#### Core Law
**Never judge a map from the zoomed-out RMXP editor.** The player *only ever experiences your world through a `512×384` (`16×12` tile) camera window* centered on their sprite. Every single screenful must compose like an intentional illustration—especially every arrival warp, route entrance, and landmark reveal.

#### Amateur / Procedural Failure Modes
- **The Editor-View Illusion Trap:** Zooming out in RMXP makes a sprawling 70×50 map look "balanced," while inside the `16×12` player viewport the player walks across **2–3 consecutive completely empty screenfuls** seeing zero landmarks, zero elevation changes, and zero POIs.
- **Black-Void Border Leaks:** Forgetting that an Essentials camera displays **8 tiles left/right and 6 tiles up/down** from the player—leaving raw black off-map space visible whenever the player approaches a map edge (unless connected cleanly to an adjacent map).
- **Unframed / Blind Warp Arrivals:** Stepping out of a door, cave exit, or route gate into a blank grass wall, the back of a house, or an awkward cramped corner with no visible forward lead.
- **Linear Hallway Syndrome:** Routes that are single straight tunnels with zero elevation variety, zero optional branches, zero visual foreshadowing, and zero loops/shortcuts back to earlier towns.
- **Repeating Screen Fatigue:** Two or more consecutive `16×12` viewports showing identical flat terrain with no distinct landmark, elevation shift, or biome accent.

#### Masterwork Patterns
- **The 2-POI Sightline Rule (Compact Mapping Law):** From almost any walkable tile on an outdoor map, the player's `16×12` viewport should frame **at least two Points of Interest (or one active POI + a clear leading line toward the next)**—whether a building facade, bridge, waterfall, cliff overlook, distinctive hero tree, pond, shrine, or NPC vignette. If a screenful contains only flat grass and a straight tree border, **compress the map** rather than stuffing artificial junk into the void.
- **Mandatory 8×6 Edge Padding (RMXP/Essentials Spec):** Every non-connecting map edge must carry **≥8 tiles of visual border padding horizontally (X)** and **≥6 tiles vertically (Y)** (trees, ocean, cliffs, city skyline, or parallax vista) so the player never glimpses raw black map boundaries.
- **Every Entrance = A Framed "Postcard Shot":** Design every single warp landing (leaving a house, stepping out of a Pokémon Center, exiting a cave, entering a town from a route, stepping off a ferry) specifically inside a `16×12` bounding box:
  - Frame left and right margins with foreground anchors (trees, lamp posts, cliffs, building corners).
  - Lead the eye directly from the player's feet along a path/bridge/staircase toward the area's **signature landmark** (lighthouse, Gym facade, waterfall, central plaza, distant peak).
  - Place healing hubs (Poké Center / Inn) either near the city's primary arrival entrance or visibly framed within the first few steps (the Lilycove / traveler-logic rule).
- **Visual Teasing & Foreshadowing:** Show the player what they *cannot yet reach* across a 3-tile river, atop a 4-tile cliff, or behind a low iron fence—an item ball, a glowing ruin entrance, a Gym tower, or an elevated bridge—creating magnetic forward curiosity (mastered in Hoenn Routes 119–120 and Rejuvenation's Amethyst Cave).
- **Exploration Loops, Shortcuts & Rewarding Alcoves:**
  - Every route should balance **mandatory engagement** (tall grass OR trainer sightlines—never a zero-gameplay empty walk) with **optional risk-reward loops** (an elevated side ridge, a surfable cove, a hidden berry glade, or a tucked alcove holding an item or rare encounter).
  - Include **one-way ledge shortcuts or unlockable gates** allowing smooth return trips to heal without tediously re-grinding tall grass.
- **Instant Mental-Map Orientation:** Give every quadrant of a large town or route a **distinct silhouette landmark and color accent** (e.g., red-roofed Harbor Warehouse south, turquoise Fountain Plaza center, tall Ivory Museum atop north cliffs, autumn Shrine Park east) so players navigate naturally by visual memory without opening a map.

---

## Part 4 (Section L): Master 30-Point Diagnostic Checklist & Scoring Rubric

This rubric is designed for **brutally honest, evidence-based auditing** of any 2D Pokémon map (outdoor routes, towns/cities, caves/dungeons, or interiors) inside a `512×384` (`16×12` tile) viewport.

### Scoring Scale
- **`0` = Fail:** Clear amateur/procedural defect present; harms visual credibility, readability, or playfeel.
- **`1` = Partial / Passable:** Functional baseline met, but lacks craft depth, polish, or consistency; visible room to elevate.
- **`2` = Masterwork:** Indistinguishable from peak mainline (Gen 4–5) or elite fangame (Rejuvenation v13.5 / Desolation / Unbound / Odyssey) craft; screenshot-worthy.

**Maximum Score:** `60 / 60`

| Grade Tier | Score Band | Verdict & Action Standard |
| :--- | :--- | :--- |
| **S-Tier (Benchmark Masterwork)** | **54–60** | Player stops to screenshot; zero critical flaws; ready to ship as flagship showcase. |
| **A-Tier (Strong / Polished)** | **45–53** | High-craft playable map; minor targeted polish pass only. |
| **B-Tier (Passable / Flat)** | **34–44** | Functional but visually forgettable or unevenly detailed; needs structured craft retrofit. |
| **C-Tier (Amateur / Procedural)** | **22–33** | Boxy, flat, noisy, or empty; requires major architectural overhaul. |
| **D-Tier (Rebuild Required)** | **0–21** | Fundamental layout, scale, readability, or boundary failures; rebuild inside-out. |

### Automatic Red-Flag Caps (Instant Tier Ceiling)
Regardless of total points, **any** of the following critical defects caps a map at **C-Tier (max 33/60)** until fixed:
1. **Black Edge Leak:** Raw off-map black void visible inside a `16×12` viewport on a non-interior map (missing 8×6 border padding or parallax).
2. **Figure-Ground Readability Failure:** Walkable ground brightness/saturation/noise overpowers sprites or makes walkable vs. blocked tiles ambiguous.
3. **Flat Tabletop Outdoor Map:** An outdoor route or settlement with zero elevation tiers, zero depth cues, and 100% single-plane flat geometry.
4. **Giant Empty Box Interior:** An interior with >40% barren, unzoned blank floor space and sparse wall dressing.
5. **Unframed / Dead Arrival:** Primary warp/entrance drops the player into a cramped blind corner, wall face, or completely featureless screenful.

---

### The 30 Diagnostic Criteria

#### Group 1: Geometry, Organicism & Verticality (Items 1–6)
| # | Criterion | `0` (Fail) | `1` (Partial) | `2` (Masterwork) |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Non-Rectangular Silhouette** | Map boundary, clearings, or grass patches form rigid straight boxes/rectangles. | Some irregular bends, but perimeter or key zones still feel noticeably boxy. | Organic sculpted perimeter, stepped diagonals, and natural coves/peninsulas throughout; grid is invisible. |
| **2** | **Organic Asymmetry vs. Focal Symmetry** | Cloned left-right mirror symmetry on natural terrain/towns, OR chaotic messy misalignment at formal monuments. | Mostly asymmetrical, with occasional robotic repetition in trees, rocks, or building spacing. | Intentional focal symmetry reserved strictly for grand monuments; natural surroundings and building setbacks are organically asymmetrical. |
| **3** | **Multi-Tier Verticality** | Single completely flat ground plane across the entire outdoor map (or flat single-floor dungeon). | One minor 1-tile ledge or decorative bump, still largely reading as flat. | 2–4 crisp altitude planes (terraces, sunken basins, bridges, stairs, overlooks) with real traversal or sightline payoff. |
| **4** | **Cliff Height & Geological Integrity** | 1-tile "curb" cliffs everywhere, broken terrace seams, or pasted-on rock strips. | 2-tile cliffs with decent continuity, minimal stratification or diagonal variety. | 3–6 tile tall cliffs scaled to drama, stratified faces, 45° corners, proper terrace connectors, and natural geological cohesion. |
| **5** | **Wall-Base AO & Grounding Shadows** | Cliffs, buildings, trees, and bridges lack base shadows and look pasted onto the ground. | Partial shadows present, or inconsistent directions/overly long shadows clashing with sprites. | Unified light direction; crisp conservative (≤1 tile) cast shadows & wall-base AO grounding every vertical mass cleanly. |
| **6** | **3-Plane Depth & Parallax Framing** | Zero foreground overlaps and zero distant background cues; black edge voids on high ground. | Occasional canopy overlap or distant cliff edge, limited sense of height/depth. | Clear FG (canopy/railings) + MG (playable crisp plane) + BG (lower vistas or desaturated sky/sea/abyss parallax panorama). |

#### Group 2: Ground, Value Hierarchy & Circulation (Items 7–12)
| # | Criterion | `0` (Fail) | `1` (Partial) | `2` (Masterwork) |
| :-: | :--- | :--- | :--- | :--- |
| **7** | **Figure-Ground Value Separation** | Ground is too bright, neon-saturated, or high-contrast; sprites blend into the floor. | Sprites readable in most areas, but certain bright/noisy ground patches compete visually. | Ground calmly muted/low-contrast; sprites, doorways, and interactive POIs pop immediately (passes grayscale squint test). |
| **8** | **Ground Texture Frequency & Variety** | Either a single flat plastic tile repeated endlessly OR noisy checkerboard clutter across every tile. | 2–3 ground variants used, though repetition seams or busy-next-to-busy patches remain visible. | Balanced ~70% calm base + ~30% subtle organic variants, zero grid seams, crisp negative space contrasting accent wear/puddles. |
| **9** | **Biome Palette Cohesion** | Clashing mismatched tileset styles/saturations with no unified color temperature. | Mostly cohesive assets with 1–2 jarring off-palette buildings, trees, or props. | 100% harmonized hue-shifted biome palette (cool shadows, warm highlights); rocks, soil, water, and architecture belong to one world. |
| **10** | **3-Tier Path Hierarchy** | Single uniform road tile everywhere, or jagged 90° ruler elbows with no borders/transitions. | Main vs. side paths distinguished, but edges feel abrupt or junctions lack widening. | Clear hierarchy (3–4t primary avenues -> 2t side lanes -> 1–2t feathered organic trails), natural plaza widening, and crisp curbs/crosswalks. |
| **11** | **Instant `<0.2s` Collision Affordance** | Decorative props look walkable when solid (or vice versa); player snags on ambiguous tiles. | Main lane clear, but 1–2 edges, bushes, ledges, or clutter tiles cause minor snagging/confusion. | Walkable vs. blocked reads effortlessly at sprint speed; consistent corridor rhythm without jarring 7→1 tile bottlenecks. |
| **12** | **Ground Wear & Edge Feathering** | Razor-sharp grass/dirt/stone seams and untouched spotless doorways/stair bases. | Basic transition tiles used on roads, little environmental wear at high-traffic points. | Feathered soil transitions, subtle doorway/stair/bench wear, irregular garden cutouts breaking large city pavement. |

#### Group 3: Ecology, Architecture & Interiors (Items 13–18)
| # | Criterion | `0` (Fail) | `1` (Partial) | `2` (Masterwork) |
| :-: | :--- | :--- | :--- | :--- |
| **13** | **Multi-Layer Ecological Flora** | Solid rectangular "tree wallpaper" borders and bare square grass boxes; polka-dot flowers. | Trees staggered somewhat with basic bushes/flowers, but still feels thin or uniform. | Full 5-layer stack (canopy overlap -> varied mid trees -> understory shrubs/logs -> organic grass glades -> petals/roots) in 3/5/7 clusters. |
| **14** | **Skyline Variation (1:2:3 Rule)** | All buildings share identical height/width in a flat horizontal row. | Slight height variation between regular houses and 1 larger landmark. | Deliberate 1:2:3 height hierarchy (intimate cottages -> mid civic/shops -> towering landmark silhouettes) anchored on elevated or axial focal points. |
| **15** | **Urban Clustering & Natural Setbacks** | Isolated houses stranded in vast empty grass lawns, OR buildings overlapping active roads. | Reasonable spacing and sidewalks, though blocks feel somewhat rigid or sparse. | Believable street walls, cozy courtyards/alleys, staggered 1–3t Y-setbacks, unified regional roof/material DNA, smart metropolis filler buildings. |
| **16** | **Architectural Grounding Props** | Bare boxy facades with zero awnings, signs, planters, chimneys, lamps, or foundation trim. | Basic signs/mailboxes present, walls still feel somewhat plain or uniform. | Rich functional facade attachments (awnings, balconies, flower boxes, crates, lamps, chimneys, hedges) seamlessly anchoring architecture to street life. |
| **17** | **Interior Proportion & Zoning** *(N/A for pure outdoor; score outdoor spatial scale instead)* | Giant barren floor box (>40% empty) with bare walls and unrealistic travel distances. | Reasonably sized room with basic furniture, but sparse wall decor or awkward empty center. | Snug chibi-proportioned room (or clearly zoned grand hall via rugs/counters/columns/levels), continuous wall dressing, warm window/lamp pools, lived-in clutter. |
| **18** | **Plausibility & Scale Consistency** | Oversized/undersized assets mixed randomly; implausible prop/plant placement. | Mostly consistent scale, with occasional decorative filler placed without clear reason. | Strict chibi-scale consistency (`1 tile ≈ 2–3 steps`); every natural and man-made object passes the real-world plausibility test. |

#### Group 4: Water, Dungeons & Atmospheric Lighting (Items 19–24)
| # | Criterion | `0` (Fail) | `1` (Partial) | `2` (Masterwork) |
| :-: | :--- | :--- | :--- | :--- |
| **19** | **Water Bathymetry & Shorelines** *(If no water, audit equivalent hazard/terrain edge)* | Flat monochrome blue rectangle touching dry grass with zero bank, shallows, or props. | Basic shoreline autotile and occasional rock/lily pad, minimal depth layering. | Layered shoreline (wet bank/reeds -> gentle foam -> luminous shallows -> mid ripples -> deep zone), logical hydrology, piers/pilings/boats. |
| **20** | **Bridges & Waterfalls** *(If absent, audit stairs/transitions)* | Sticker-like bridge with no piers/shadows; flat blue strip waterfall with no crest or mist basin. | Functional bridge railings and basic waterfall animation, weak height/shadow read. | Bridges anchored by piers + offset dark water shadow selling height; waterfalls with upper feed, foamed crest, shadowed sides, mist spray & plunge basin. |
| **21** | **Dungeon / Chamber Identity** *(For caves/ruins; for towns/routes, score district/locality variety)* | Generic gray oval rooms or one homogeneous zone where every screen blurs together. | 1–2 mild visual features, but sub-areas still look largely repetitive. | Distinct themed localities/chambers with unmistakable focal landmarks (crystals, ruins, rails, plazas, harbors, overlooks) and 1:1 floor logic. |
| **22** | **Depth-of-Mass & Hazard Clarity** *(Especially dungeons/cliffs)* | Solid wall/ceiling mass blends visually with walkable floor; traps/ledges/secrets unreadable. | Walls mostly separated, minor visual ambiguity in dark corners or secret tells. | Crisp dark-mass wall framing with lit rim bevels; walkable floor calm and clear; fair, consistent visual tells for interactive/secret elements. |
| **23** | **Directional Lighting & Warm/Cool Contrast** | Flat uniform unlit look OR muddy over-tinted fog/random neon glows hurting readability. | Basic day/night tint or occasional lamp glow without strong focal contrast. | Disciplined cool-ambient vs. warm-focal glow pools (windows, lamps, hearths), restrained sunbeams/mist (`12–25%`), crisp sprite readability preserved. |
| **24** | **Environmental Motion & Life** | 100% static frozen pixels; zero animated water, foliage, smoke, reflections, or weather. | Standard animated water/flowers only. | Rich subtle living motion (calm water shimmer, drifting petals/mist, swaying signs/flags, chimney smoke, puddles/reflections, warm flickering light). |

#### Group 5: Storytelling, Viewport Composition & Spatial Pacing (Items 25–30)
| # | Criterion | `0` (Fail) | `1` (Partial) | `2` (Masterwork) |
| :-: | :--- | :--- | :--- | :--- |
| **25** | **Environmental Micro-Vignettes** | Zero storytelling clusters; empty lawns or random barrel/flower spam. | 1–2 small decorative touches, mostly generic filler. | Memorable 3×3–5×4 lived-in vignettes (docks, market tables, laundry lines, vista-facing benches, Pokémon working/napping) whispering local lore. |
| **26** | **Purposeful NPC Placement & Sightlines** | NPCs scattered randomly in empty lawns staring blankly south, or blocking tight paths. | NPCs placed near paths/shops, mostly static solo standers. | NPCs grouped in purposeful micro-scenes (conversing, shopping, fishing, guarding, resting) with natural sightlines and clean movement clearance. |
| **27** | **Postcard Arrival Framing (`16×12` Check)** | Warp/route entry lands on a blank wall, cramped corner, or empty grass screenful. | Functional entry with visible path forward, lacks strong visual composition. | Every warp/entrance lands on a framed `16×12` postcard shot with foreground margins, leading lines, and an immediate focal landmark. |
| **28** | **2-POI Sightline Density (Zero Dead Screens)** | Player walks across ≥1 full `16×12` screenful of featureless repeating ground/borders. | Mostly engaging, with 1–2 sparse transitional stretches. | Every walkable `16×12` frame contains ≥2 active POIs or a clear landmark/leading-line handoff; compact zero-bloat pacing. |
| **29** | **Border Padding & Viewport Integrity** | Raw black off-map void visible near edges, or jarring cut-off trees/buildings at transitions. | Mostly padded, minor edge peek at extreme corners. | Full `≥8` tile X / `≥6` tile Y border padding (or seamless map connections / parallax sky) with zero visual leaks anywhere. |
| **30** | **Visual Teasing, Loops & Orientation** | Pure linear hallway with zero optional alcoves, zero foreshadowing, and poor landmark orientation. | Basic optional item branch or one-way ledge, modest sense of place. | Magnetic visual teasing across cliffs/rivers, rewarding exploration loops & return shortcuts, mandatory route engagement, and effortless mental-map landmarks. |
