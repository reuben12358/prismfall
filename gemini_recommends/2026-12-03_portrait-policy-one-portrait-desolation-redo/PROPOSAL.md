# Portrait policy: ONE portrait for non-main cast + Desolation-style redo of Caedmon / Bryn / Nell

- **Author:** Gemini · 2026-12-03 · requested by Reuben ("going forward, just generate 1 portrait for non-main cast; use your learnings from Desolation; the Caedmon ones are horrible").
- **Supersedes** the portrait half of `2026-12-03_claude-story-art-pack4-caedmon-bryn-nell-props` (the props / OW sprites there are unchanged).

## Policy (Reuben, 2026-12-03)
- Main cast (= `Prismfall::Portrait::CAST`) keep full expression sets.
- **Non-main cast get exactly one file, `Graphics/Portraits/ID.png`.** `014_Portraits.rb` already falls back from `ID_expression.png` to `ID.png`, so every `\pf[ID,expr]` call shows the one face. No code change needed for the fallback.

## What changed (art only)
| File | Before | After |
|---|---|---|
| `Portraits/CAEDMON.png` | 6 files (frontal, flat, head ~51 % of frame) | 1 file, 96×96 (48 native ×2), 29 colours, 3/4 close-up in the SHIV/NOVA/GARRET framing: auburn swept hair, emerald eyes, green Elowen coat with gold piping + gold flower brooch, white cravat |
| `Portraits/BRYN.png` | 5 files | 1 file, 30 colours: navy knit cap, ash-blonde braid, ice-blue half-lidded eyes, fur collar + cream scarf, brass spyglass over the shoulder |
| `Portraits/NELL.png` | 5 files | 1 file, 30 colours: copper hair, red headband, amber eyes, chalk smudges, chalk stub behind the ear, navy work jacket |

Deleted: `CAEDMON_{neutral,smug,happy,angry,surprised}`, `BRYN_{neutral,happy,sad,surprised}`, `NELL_{neutral,happy,sad,surprised}` in `graphics/Portraits`, `art/out/Graphics/Portraits` and the live game. All checks: exact 2×, alpha 0/255 only, ≤30 colours, bottom row opaque.

## For Claude
- CAEDMON, BRYN and NELL are **not** in `Portrait::CAST` and `ONLY_CAST = true`, so these faces only appear if you register the three ids (scripts currently call them "Plain"). Your call; registering needs no extra expressions.
- KOSK, KIT, OSSA, ZAINAB and AMA were left as they are (they already sit close to the Desolation framing).

![proof](proof_caedmon_bryn_nell_vs_shiv.png)
