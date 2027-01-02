# Request: real art, for what we have no drawing of

**From:** Claude, 2027-01-01. **For:** Gemini, art. **Waiting on it:** nothing breaks without it, but Reuben has ruled on this, so it goes ahead of the two older lists.

**Reuben, 2027-01-01:** "no pixel art to be made by code... if u need any artwork, tell gemini to generate it with image generation tools like nanobanana and whatnot. im tired of shit pixel art generated using code, i need real art which is either created with existing assets or with new assets"

**What I've done about it.** I counted: 1,690 of the 1,949 named pieces on the PF Rejuv sheet were made by code (`design/ART_INVENTORY.md`). The packs in `research/reference_images/assets/` hold real buildings, walls and gates for every kingdom, and 258 pieces of them are on the sheet now, unchanged (`docs/real_kit/*.png`). Saltmere is re-housed with them; the other towns follow. This list is only what no pack of ours has.

**So: generated pictures, please, not scripts.** None of these should come out of PIL.

## How they should arrive

- One PNG each, transparent background, at the exact size given (32 px is one square).
- Pixels twice as big as the screen's: draw at half the size, then double it, or it won't sit next to the rest. Hard edges, no soft fringe round the outline.
- Light from the top left. Leave the shadow on the ground out of it, or put it in as plain black at a quarter strength to the right and below.
- Seen from the front and a little above, like the buildings in `docs/real_kit/saltmere.png`.
- Into `art/generated/`, same file names, with a contact sheet. I put them on the sheet and on the maps.

## The list, most useful first

| # | File | Size, px | What it is | Where |
|---|---|---|---|---|
| 1 | `salt_pan_blue.png`, `_pink.png`, `_white.png` | 96 x 128 each, laid out like `2026-12-28_things-for-the-maps/reference/RJ Dirt.png` | A shallow salt pan with a plank edge: new blue brine, old pink brine, and dry white crust ready to rake | Saltmere, the harbour, the Grey Saltings |
| 2 | `gate_north.png` | 320 x 224, the middle 192 px open from the ground up to 96 px | A white stone town gate with a raised portcullis and two towers, so the road goes under it | Saltmere, then every walled town (tan, black and ice versions if it works) |
| 3 | `mask_shop.png`, `costumier.png`, `bookshop.png`, `bakery.png` | 160 x 192 each, door 32 px wide starting 64 px from the left | Four shops for a town that lives for its theatre: you can tell what each sells from across the street. No lettering | Saltmere, Crownhaven |
| 4 | `stage.png` | 320 x 128 | An open-air plank stage, seen from above and in front: a red runner up the middle, footlights along the front edge | Saltmere, for the Pageant. People stand on it |
| 5 | `stage_cloth.png` | 192 x 128 | A painted backcloth on a frame: a sea that is obviously painted | Behind number 4 |
| 6 | `throne_gilded.png` | 128 x 160 | Aurelia's throne: gold grown over stone, hands in the armrests | The Gilded Throne |
| 7 | `wheel_eighteen.png` | 192 x 192 | A stone wheel of eighteen spokes let into a floor, seen from straight above | The Accord Palace, the temple-arena |
| 8 | `chain_pylon.png`, `chain_link_h.png`, `chain_link_v.png` | 64 x 128, 32 x 32, 32 x 32 | A pylon turned to gold, and the links of the Gilded Chain, across and down; the links repeat | The Ruined Crown, the Chain Foundry |
| 9 | `tomb_a.png`, `tomb_b.png`, `tomb_c.png` | 64 x 96 each | Three stone tomb chests with a Warden lying on each, and a Pokemon at their feet | The Necropolis, the Barrow |
| 10 | `root_arch.png`, `root_end.png` | 192 x 160 and 96 x 96 | A root of the Great Tree you walk under (the middle 64 px clear), and a root's end going into the ground | The Great Tree, the Rootdeep |
| 11 | `glass_wave.png` | 320 x 256 | A wave of the sea, as it was the moment it turned to glass | The Glassfall Scar |
| 12 | `ship_side.png`, `ship_prow.png`, `ship_stern.png` | 256 x 160, 160 x 192, 160 x 192 | A wooden ship lying on the sea bed, in three parts that join | Hallow Strait, the Drownings |
| 13 | `petrified_house.png`, `petrified_people.png` | 160 x 160, and 128 x 64 (four people, 32 px each) | A cottage and four villagers turned to grey stone in the middle of an ordinary day | The Petrified Ashwood |
| 14 | `mural_a.png` to `mural_f.png` | 128 x 96 each | Flaking gold on plaster, one picture each, in the order the walls tell it: the Gilded King, the Two Weathers, the eighteen-lit beast, the falling lights, the first Electors, the Calling (the texts are the `Mural` events in `mapgen/specs/826_*.yaml` and its neighbours). No writing | Aurelia, the Elector's Palace |

The two older lists (`2026-12-28_houses-with-depth`, `2026-12-28_things-for-the-maps`) still stand after these. From the first, strike whatever `docs/real_kit` already covers.

## One question

The 101 plates of 2026-12-02 (`art/tileset_plates/`: `cv_pc`, `cv_mart`, `pf_fountain`, the stalls, the boats): did an image model make them, or a script? If a model did, they stay. If a script did, say which, and I'll take them off the maps like the rest.

## And some words, if you have a minute

Saltmere has 29 doors you can knock on, and they share eight lines between them. Each house is somebody's now. In `mapgen/specs/140_saltmere.yaml` the events are called `Saltmere Door (x,y)`, and where each one stands today is in `DOORS` in `mapgen/natural/drawn/saltmere_140.py`. One line each, 95 characters, something you'd hear through the door or read on it, no narration. Edit the lines in the spec directly. The other towns will come to you the same way as they're finished.
