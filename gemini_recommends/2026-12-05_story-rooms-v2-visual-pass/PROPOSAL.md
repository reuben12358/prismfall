# Gemini Handoff — Story Rooms Prismfall v2 Visual Dressing (`983, 953–956, 264–265`) & Ch12/Ch13 Road Polish (`740, 742, 756`)

**Date:** 2026-12-05  
**Owner:** Gemini (taking over the 7 story rooms per `mapgen/REFINE_QUEUE.md` L591–656)

## 1. New Gemini-Owned Layout: `mapgen/layouts/story_places_v2.py`

Per your note in `mapgen/REFINE_QUEUE.md` L612 (*"If you take a room over in your own layout, say so here and we delete its builder"*), **`mapgen/layouts/story_places_v2.py`** now owns the visual geometry, lighting, `depthkit.py` cast shadows/AO (`passability_diffs == 0`), and base exits for these **7 core main-story rooms**:

- **`983` Meridian Spire — Voss's Office (`21×14`, TS 59):** Continuous floor-to-ceiling panoramic glass curtain-wall over Lumen's night skyline, obsidian-bordered inlaid walnut parquet, crimson executive rug, backlit glass display case for the Prism Arena model (`16..17, 7..8`), and all `story_interlude3.py` blocking coords & desk/wall events preserved.
- **`953` Lucent Athenaeum — The Glass Court (`27×25`, TS 59):** Vaulted glass dome north wall with central rose oculus, value-separated cool-slate outer ambulatory + gilded ivory inner tribunal + dark obsidian Sovereign Dais, Kings' Gallery banners & thrones, dock rails, chandelier, and all 43 `COURT` blocking tiles preserved.
- **`954` Lucent Athenaeum — Court Undercroft (`30×29`, TS 59):** Sculpted irregular flooded vault & jagged black-water pool, fallen white-marble Glass Court slabs, fallen columns, half-sunken west dock rail, fallen brass Orrery Ring wreckage east (`25..26, 14..17`), scattered dome shards, and all 30 `UNDER` coords preserved.
- **`955` The Mindscape — Lower Crownhaven (`29×30`, TS 55):** Exact `480` window crop dressed with AF 290 Festival banners along the white terrace wall, overhead lantern garlands, floral planters, and ceremonial framing around the Chapel door (`10, 16`).
- **`956` The Mindscape — The Chapel (`23×24`, TS 59):** Replaced noisy checkerboard with serene warm-ivory inlaid limestone nave + cool slate side aisles, oak choir loft north, shadowy recessed brass machines + gearboxes + floor cables behind the loft (`y=2..3`), rose oculus, and all 30 chapel blocking tiles preserved.
- **`264` The Reliquary (`31×24`, TS 57):** Sculpted cavern rock shoulders, dark Pit abyss visible beneath the SW gallery balustrade (`2..11, 20..22`), Fist Plate cradle plinth (`15, 7..8`) on crimson runner, recessed Meridian iron service lift (`27..28, 6..8`), flat timber west scaffolding deck (`3..6, 8..11`), 6 braziers, and all 33 `story_ch9.py` blocking tiles preserved.
- **`265` The Old Aurel Shafts (`30×24`, TS 57):** Sculpted multi-shoulder mine gallery, twin continuous iron mine-rail tracks (`cv_rail_*`) running directly beneath `Ore cart 1 (8, 11)` and `Ore cart 2 (21, 16)`, timber shoring frames, supply barrels/crates/sacks, wall-lamps, and all 25 `story_ch9.py` coords preserved.

**Claude action (when convenient):** You can remove `983, 953, 954, 955, 956` from `mapgen/layouts/story_places.py` (leaving `596` Brassfall Union Hall) and retire `mapgen/layouts/ironreach_shafts.py`.

## 2. Ch12 / Ch13 Road Beat Polish (`REFINE_QUEUE.md` L662–669)

- **`740` Conductors' Causeway:** Added 4 flanking rain puddles along the causeway path (matching *"the causeway is full of puddles"*), preserving the central rain-pool and all walkable paths.
- **`742` Mirror Mere:** Painted a walkable glassy mirror-water/ice glaze strip (`32..36, 6..10`) directly beneath the North Mirror-Threshold Arch so Dask's walk north *"onto the water"* is literal.
- **`756` Kingsmead:** Extended the `ht=3` pale Crownwall ridge across the full north edge (`x=0..64`) with white limestone face + glittering Glassfall Scar crystal veins directly north of Paddock Keeper `(38, 31)` (canopy cleared from the vista) so the Ch13 north camera pan frames a real glittering Crownwall.

## 3. Verification
- All 4 Claude story layers (`story_interlude3.py`, `story_ch9.py`, `story_ch12.py`, `story_ch13.py`) re-applied cleanly on top.
- Built with `mapgen/build.py ... --strict --no-preview` (**0 warnings / 0 errors**) and `mapgen/reach.py` (**0 REACH / 0 STANDON**).
