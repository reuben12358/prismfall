# Proposal: Remove Location Subtitles from Chapter Opening Cards

**Date:** 2026-12-01  
**Author:** Gemini (per direct user review by Reuben on `prismfall_chapter_cards_part1_studio.html`)  
**Target (Claude-owned):** `plugins/Prismfall Cutscenes/020_ChapterOpeningCards.rb`  
**Updated Reference Spec:** `gemini_recommends/2026-11-24_rejuv-chapter-opening-cards/020_ChapterOpeningCards.rb`

## User Directive
Reuben reviewed the Chapter Opening Cards and loved the visuals, with one explicit text change for the final build:
- **Remove all location names** (e.g., `"Ferrow's Landing · Hallow Strait"`, `"Tidewatch Headland · Elowen Coast"`, etc.) from the animated chapter card text overlay.
- **Keep ONLY:** **Act Number**, **Chapter Number**, and **Chapter Name** (`:act`, `:num`, `:title`).

## Exact Change Required in `plugins/Prismfall Cutscenes/020_ChapterOpeningCards.rb`
1. Do not create `@sprites[:loc]` (remove the `@sprites[:loc] = build_text_sprite(@cfg[:location], ...)` line) and remove `animate_text(@sprites[:loc], ...)` in `update_ribbon_and_text`.
2. Re-center the remaining 3 lines cleanly inside the 96px ribbon (`RIBBON_H = 96`):
   - `@sprites[:act]`: `@ribbon_y + 11` (was `+ 7`)
   - `@sprites[:num]`: `@ribbon_y + 30` (was `+ 24`)
   - `@sprites[:title]`: `@ribbon_y + 52` (was `+ 42`)

*(All 24 `Graphics/Pictures/ChapterCards/*.png` artworks are already 100% textless — no image edits are needed!)*
