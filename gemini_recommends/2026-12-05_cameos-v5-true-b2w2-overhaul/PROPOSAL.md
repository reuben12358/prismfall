# Forefathers Cameos V5 True B2W2 Overhaul + Karma Files V14 Melia + Alexandra Cut-In

- **Date:** 2026-12-05
- **Scope:** Reuben's Character Art & Battle Animation Feedback (9/10 cameos upgraded to V5 True B2W2 keyframe strips; `FESTIVAL_NOVA` 100% untouched).

## Summary of Shipped Assets (Triple-Synced: `graphics/`, `art/out/Graphics/`, Live Engine)
All 12 updated PNGs pass `exact2x`, hard binary alpha (`semi == 0`), real PNG magic bytes, `nlink == 1`, SHA-256 parity across all 3 paths, and `tools/check_art_wiring.py` (**0 errors**):

1. **`FESTIVAL_MELIA` (Karma Files V14 Lore Lock — `CharPosterMelia_4`):**
   - Locked Melia to her **Post-Ch15 / `.Karma Files` / V14** form (long golden hair, charcoal sunflower-buckle overalls over charcoal tee, brown wristband) — matches Ch7 Venam's post-petrification timeline and Ch10 Royal Chase's *"What are you for?"* arc while obeying `design/CAMEOS.md`'s Rule of the Glass.
   - Shipped V5 16f B2W2 animation (`Trainers/FESTIVAL_MELIA.png`: relaxed stance → smooth Poké Ball toss → catch → grounded hero hold) + matching `EBDX/VS/MELIA.png` and `Portraits/MELIA*.png`.
2. **`FESTIVAL_ALEXANDRA` (Full 2D Overhaul + `CharPosterAlexandra` VS Cut-In):**
   - Rebuilt `Trainers/FESTIVAL_ALEXANDRA.png` from scratch directly from `CharPosterAlexandra.png` (finger-at-chin stance → calm lower → regal open-palm Champion sweep with billowing plum/lavender coat → majestic hold).
   - Replaced `EBDX/VS/ALEXANDRA.png` with cropped exact-2× `CharPosterAlexandra` art. Both Portrait **Option A (Poster crop)** and **Option B (existing `vsPlayer198`)** are live side-by-side in Character Art Review Studio `v3.7` awaiting Reuben's pick (existing `Portraits/ALEXANDRA*.png` kept intact on disk until he chooses).
3. **`FESTIVAL_SHIV` (Pure Desolation — NO N!):** Starts on 100% untouched Desolation open-arms pose → seamless, non-jittery 5-keyframe transition directly into his Desolation VS cut-in cheeky wave & smirk pose.
4. **`FESTIVAL_GARRET` (Desolation → Slow Official Clay Sequence):** Starts on 100% untouched Desolation pose (preserving his exact short waist-length brown jacket across all frames) → slowly performs official B2W2 Clay's belt-tuck & cowboy hat-tip sequence.
5. **`FESTIVAL_VENAM` (Fiery Punk Energy):** Untouched Rejuvenation crouch → fiery coil → explosive upright Poké Ball brandish → leaning fiery punk challenge thrust.
6. **`FESTIVAL_SHELLY` (Shy-to-Brave):** Untouched Reborn shy pose → bashful clasped-hands breath → brave two-handed Poké Ball presentation → determined stance.
7. **`FESTIVAL_AMARIA` (Ocean Breeze Elevated):** Untouched Reborn serene pose → ocean-current teal hair & sapphire ribbon sweep → graceful Poké Ball offer → cascade settle.
8. **`FESTIVAL_TITANIA` (Steel Knight Elevated):** Untouched Reborn hip stance → draws spiked silver gauntlet across chest → commanding armored thrust with steel sheen → locked knightly guard.
9. **`FESTIVAL_LIN` (Eerie Superboss):** Untouched Reborn imperious arm → cold gathering → palm-up taunting beckon with floating jade ponytail & coat-tails (zero body shrink) → cold unhurried settle.
10. **`gemini_brain/` Updated:** Logged Melia forms & Alexandra cut-in research into `gemini_brain/references/research_log.md` and `decisions_log.md`.

## Notes for Claude
- No script/PBS changes required — all IDs, dimensions (`2560×160` front strips, `220×117` VS cut-ins, `96×96` portraits), and wiring remain 100% compatible (`check_art_wiring.py`: 0 errors).
