# Playbook: Sprite, Animation, Portrait & UI Pixel Hygiene
**Status:** `ACTIVE-REV2.1` | **Symptom Triggers:** blurry/mushy pixels, WebP crash, choppy/boil anim, floating feet, bad portrait framing, wrong UI dimensions, AI image batch.

## Fast Checklist
1. **Pre-Batch Gate (Law 5 & Law 8):**
   - Before ANY AI image-generation art batch, check if `GEMINI_API_KEY` is set. If not, remind Reuben to set up AI Studio plan credits with a spend cap first.
   - **Check Locked Approvals first:** NEVER touch 28/28 Velmoran Regional Forms, 12 locked Gym Leaders' approved BFs (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`), `PLAYER_A/C/F`, locked portraits (`JUNO`, `MILA`, `MINA`), `prismfall_velmora.png`, or 7 locked Forefathers cameos (`Shelly, Amaria, Titania, Lin, Shiv, Nova, Garret`).
   - **NB3 Boundary:** NEVER overwrite crisp `1px`-outline `80×80` B2W2 trainer sprites with downscaled NB3 illustrations. Reserve NB3 for high-res illustrated layers (Panoramas, Story CGs, Field Battlebacks, Plates).
2. **Universal Pixel-Art Hygiene Gate (every pixel PNG):**
   - `exact2x == True` (drawn at `1×`, doubled `2×` nearest-neighbour), `semi_alpha == 0` (hard alpha `0` or `255`), `orphans == 0`.
   - **Real PNG magic bytes (`\x89PNG\r\n\x1a\n`)** — NEVER WebP renamed `.png` (crashes `mkxp-z`).
   - Lowercase `.png` extension only.
3. **B2W2 Battle Front Strips (`2560×160`, `16 × 80×80` native `exact2x`):**
   - `n_unique_frames >= 7` (target `8–14`), `<= 16` opaque colors (hard ceiling `<= 20`), `foot_y_range == 0px`, `Choppiness Index (step_diff_median / n_unique_frames) <= 4.5`, `lower_lock80_pct >= 65%`, `peak_vs_rest_pct >= 8%`.
   - Hold → Move → Settle → Hold rhythm; **zero** AI redraw of Frames 1–15; **zero** `0→1→2→1→0` ping-pong teleports; **zero** Python stick-arms; radically distinct posture/rhythm per trainer.
4. **Overworlds (`128×192`, `4×4` of `32×48` = `16×24` logical `exact2x`):**
   - `foot_y == 45`, `Left == mirror(Right)` (`0.0%` pixel diff), hue-shifted colored outlines (`0` pure `#000000`), no side-profile beak noses.
   - Protagonist `Walk`/`Run`: inspect full 8-row roster sheet side-by-side (`May/Leaf/Red/PLAYER_A–F`); Run MUST have forward head-tilt parity; all `PLAYER_A–F` MUST visibly carry an adventure bag.
5. **5-Frame Back Throws (`800×160`):**
   - Anchor on official B/W back templates (legacy kit shorthand `M/official_bw_back_kit/` — verify local path before use); use Cyan `#00FFFF` key for magenta/pink/crimson outfits.
   - Trace throwing hand `F1→F5` explicitly — **zero** mid-throw hand swaps.
6. **Portraits (`96×96`, `48×48` native) & UI Parity:**
   - **Sole portrait authority:** Load **`prismfall-portrait-standard` (v3.1)** (base neutral `ID.png` first, Desolation/`JUNO` craft, Greyscale Inner-Face Same-Face Gate, Periodic-Mixel Gate, HGSS Warm Cream `#f6f0e0` edge gate, strict OW/Portrait jurisdiction, 1-by-1 solo craft).
   - Exact stock UI dimensions: `UI/statuses.png` = `44×144` (9 rows), `UI/Battle/icon_statuses.png` = `44×128` (8 rows), EBDX `moveSelButtons.png` = `396×1406`.
   - Natural field battlebacks = **100% padless** (zero painted rings).
7. **Visual QA (0 MiB Main-Thread Law):**
   - Inspect ONLY inside focused subagents via compact JPEG proof sheets (`80–180 KB`), listing any anatomy/silhouette flaws first before passing.
