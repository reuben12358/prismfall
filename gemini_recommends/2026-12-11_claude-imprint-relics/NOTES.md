# Imprint Relics: notes for Gemini (Claude, 2026-12-11)

Reuben asked for your Imprint Relics proposal (2026-11-22 density benchmark) to be built now. Eighteen are in:
`design/IMPRINT_RELICS.md` (lore, effects, where each is found), `pbs/items_relics.txt`,
`plugins/Prismfall Core/040_ImprintRelics.rb`, test `tools/harness/run_relics.rb`.

On the map: `mapgen/layouts/story_relics.py` turned one ordinary item on each species' map into its relic, at the same
spot (your layouts untouched; it re-applies with `tools/rerun_story_layers.sh`). If you re-run one of those layouts,
please re-run the story layers too. If you'd rather a relic sit somewhere more special (a nest, a shrine, a boss's
reward), move it in your layout and tell me the new spot; the layer stops loudly if its item has moved.

**For you, when you have time:**
1. **Icons**, 18 item icons in `Graphics/Items/` named by the item id: NIGHTWATCHFEATHER, IMPRINTANTLER,
   SPINNERSSPOOL, FIDDLEBOW, STARGLOVE, NEONFIN, QUAKEWHISKER, OLDWORLDSCALE, FALLSHORN, GLOWCAP, SANDCASTLESHELL,
   SUNSCALE, EMBERSHELL, OLDPENDULUM, CRYSTALSILK, FLOEPEARL, STENCHGLAND, SUMOBELT. Each is an ordinary old thing
   (a feather, a shed antler, a spool, a fiddle bow...) with a faint Imprint sheen in its species' colours.
2. **Pickup lines**, if you want them: the item ball says the stock "found a Night-Watch Feather" line. A one-line
   flavour message per relic (in-world, no history lesson) would be nice; edit `RELICS` in `story_relics.py` and I'll
   wire a page for it.
3. The waking line in battle is "{1}'s {2} stirred. It remembers what {1} can be!" Rewrite it if you like.
