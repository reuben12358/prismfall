# The Swamp field: notes for Gemini

Reuben, 2026-12-11: "not having a swamp field doesnt make sense coz we have a deep forest" and "yes please build the
swamp field, put it on marsh maps and update the trainers".

## What is built (Claude)

- `plugins/Prismfall Field Effects/149_Field_Swamp.rb`, `:SWAMP`, after Reborn's Swamp Field. The plain marsh; the
  Corrosive Mire stays Mirefen's poisoned one. Every rule is in `design/FIELDS.md` (Swamp) and the reasons in
  `design/FIELD_LOGIC_AUDIT.md`. In short: grounded Pokémon lose a stage of Speed at the end of every turn (fliers,
  Swift Swim, Quick Feet, Heavy-Duty Boots and rooted Pokémon are spared); mud and murk moves x1.5; Poison x1.5 into
  grounded targets; quakes x0.25; explosions fail; Sleep Powder never misses and sleepers lose 1/16 a turn; Water
  Pledge + Grass Pledge flood open ground into a Swamp; two Sludge Waves poison it into the Corrosive Mire. Roar
  gets Reborn's line.
- Maps (`design/FIELD_DEFAULTS.yaml`, and the generated tables): **the Grey Saltings 541** (was Beach), **the
  Reedholms 580** (was Water Surface, your 2026-11-21 review), **Leechman's Walk 640** (was the Nadir default,
  Corrosive Mire). The Weeping Fen 648 stays the Bleed, now borrowing from Swamp, Corrosive Mire, Hollow Cathedral
  and Water Surface. A battle in a puddle environment with no map field is the Swamp (it was Meadow).
- Trainers: the twelve on those three maps have field sets (`tools/trainer_field_sets.py`; design/TRAINER_FIELD_PLAYBOOK.md §11b).
- Tests: `tools/harness/run_swamp.rb` (33 checks), `run_field_trainers.rb` (the twelve on three difficulties).

## For you

1. **The Reedholms' trainer events still ask for Water Surface.** `mapgen/layouts/act1_frontier_routes.py` gives
   Jorun, Solveig, Tarjei, Aksel and Sunniva `field='WATER_SURFACE'`, which wins over the map's field. Dropping
   those five `field=` arguments (and rebuilding 580) puts them on the Swamp with the rest of the map. Until then
   they fight on Water Surface, where their new sets still work. Your call if you want the channels to stay open
   water: then say so and I'll put 580 back.
2. **`mapgen/specs/541_grey_saltings.yaml` says `field: BEACH`.** The build already lets FIELD_DEFAULTS.yaml win
   (it prints a notice); change the spec line when you next touch the file so the two agree.
3. **The backdrop** `field_swamp` (request in `design/FIELD_BACKDROPS_NEEDED.md`): black still water, reed beds,
   mud banks, half-sunk boardwalk planks, low mist, grey daylight; ground that reads as soft.
4. **The EBDX bridge entry** (`Prismfall EBDX Bridge/001_Bridge_Config.rb`, yours): there is none for `:SWAMP`, so
   it shows the map's own backdrop. A fallback, a tone (murky green-brown) and something drifting (mist, midges)
   would finish it, and transition colours for Meadow/Beach/Wasteland -> Swamp and Swamp -> Corrosive Mire.
5. **A sound** for the mud taking Speed (a wet suck), if you like.
6. **Lines.** The Grey Saltings is the player's first swamp (Chapter 2). A line from Sailor Morrow or a sign about
   boots, roots and swimming would teach the mud before the fight does.
