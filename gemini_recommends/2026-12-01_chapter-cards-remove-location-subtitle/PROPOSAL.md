# Proposal: Chapter Opening Cards Polish (No Location Subtitles, Drop Fallmorn, Fix Gilded King Header)

**Date:** 2026-12-01  
**Author:** Gemini (per direct user review by Reuben on `prismfall_chapter_cards_part1_studio.html` & `part2`)  
**Target (Claude-owned):** `plugins/Prismfall Cutscenes/020_ChapterOpeningCards.rb`  
**Updated Reference Spec:** `gemini_recommends/2026-11-24_rejuv-chapter-opening-cards/020_ChapterOpeningCards.rb`

## User Directives
Reuben reviewed all Chapter Opening Cards and requested three clean final-build tweaks:
1. **Remove all location names** (e.g., `"Ferrow's Landing · Hallow Strait"`, `"Tidewatch Headland · Elowen Coast"`, etc.) from the animated chapter card text overlay — **keep ONLY Act Number, Chapter Number, and Chapter Name** (`:act`, `:num`, `:title`).
2. **Remove the Post-Game Fallmorn chapter card (`:CH22` / `ch22_postgame_fallmorn`)** — not needed in the final build (remove `:CH22` entry and `:POSTGAME`/`:FALLMORN` aliases).
3. **Clean up the Ruin Route / Gilded King chapter (`:CH23`):**
   - Top eyebrow (`:act`): `"RUIN ROUTE"` (remove `"· GILDED KING"`)
   - Second line (`:num`): `"GILDED KING"` (replace the duplicate `"RUIN ROUTE"`)
   - Title (`:title`): `"Every Type and None"`

## Exact Changes Required in `plugins/Prismfall Cutscenes/020_ChapterOpeningCards.rb`
1. Remove `@sprites[:loc]` creation and `animate_text(@sprites[:loc], ...)` in `update_ribbon_and_text`.
2. Re-center the remaining 3 lines cleanly inside `RIBBON_H = 96`:
   - `@sprites[:act]`: `@ribbon_y + 11`
   - `@sprites[:num]`: `@ribbon_y + 30`
   - `@sprites[:title]`: `@ribbon_y + 52`
3. Remove `:CH22` (`ch22_postgame_fallmorn`) and its `:FALLMORN`/`:POSTGAME` aliases.
4. Set `:CH23[:act] = "RUIN ROUTE"` and `:CH23[:num] = "GILDED KING"`.

*(All `Graphics/Pictures/ChapterCards/*.png` artworks are already 100% textless — zero PNG edits needed!)*
