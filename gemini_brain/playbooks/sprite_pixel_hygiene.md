# Playbook: Sprite, Animation, Portrait & UI Pixel Hygiene
**Status:** `ACTIVE-REV2.1` | **Symptom Triggers:** blurry/mushy pixels, WebP crash, choppy/boil anim, floating feet, bad portrait framing, wrong UI dimensions, AI image batch.

## Fast Checklist
1. **Pre-Batch Gate (Law 5 & Law 8):**
   - Before ANY AI image-generation art batch, check if `GEMINI_API_KEY` is set. If not, remind Reuben to set up AI Studio plan credits with a spend cap first.
   - **Check Locked Approvals first:** NEVER touch 28/28 Velmoran Regional Forms, 12 locked Gym Leaders (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`), `PLAYER_A/C/F`, `JUNO` portraits/OW, `prismfall_velmora.png`, or 7 locked Forefathers cameos (`Shelly, Amaria, Titania, Lin, Shiv, Nova, Garret`).
   - **ABSOLUTE ZERO CODE-GENERATED PIXEL ART LAW (2026-12-31):** ONLY NanoBanana (`generate_image`) or an equivalent visual image-generation tool may create or edit pixel art! NEVER use Python, PIL (`putpixel`, `ImageDraw`), grid/ASCII stamps, coordinate dicts, or per-character `extract_<name>.py` painting scripts. Unpack sheets ONLY via the single frozen read-only (`chmod 444`) blind mechanical slicer (`slice_nanobanana_sheet.py` / `extract_flipbook_4x4.py`). Fix ANY visual flaw ONLY in NanoBanana.
2. **Universal Pixel-Art Hygiene Gate (every pixel PNG):**
   - `exact2x == True` (drawn at `1×`, doubled `2×` nearest-neighbour), `semi_alpha == 0` (hard alpha `0` or `255`), `orphans == 0`.
   - **Real PNG magic bytes (`\x89PNG\r\n\x1a\n`)** — NEVER WebP renamed `.png` (crashes `mkxp-z`).
   - Lowercase `.png` extension only.
3. **B2W2 Battle Front Strips (`2560×160` 16f or `3840×160` 24f ON 1s @ `15.0 fps`, `80×80` native `exact2x`):**
   - Generate coherent multi-frame sheets (`3×3` overlapping pairs or `4×4` flipbooks) in NanoBanana (`generate_image`) and slice strictly with the ONE frozen blind mechanical slicer (ZERO code pixel painting, ZERO synthetic pixel-count assertions, ZERO mid-action `×2` 6fps stutter, ZERO `head_cx = 40` floor skating).
   - Visual benchmark QA beside `ROOK #1`, `BRANN #1`, `TAMSIN`, Portrait & VS Cut-In; live-motion preview studio sign-off from Reuben BEFORE pushing to `origin/main`.
4. **Overworlds (`128×192`, `4×4` of `32×48` = `16×24` logical `exact2x`):**
   - `foot_y == 45`, `Left == mirror(Right)` (`0.0%` pixel diff), hue-shifted colored outlines (`0` pure `#000000`), no side-profile beak noses.
   - Protagonist `Walk`/`Run`: inspect full 8-row roster sheet side-by-side (`May/Leaf/Red/PLAYER_A–F`); Run MUST have forward head-tilt parity; all `PLAYER_A–F` MUST visibly carry an adventure bag.
5. **5-Frame Back Throws (`800×160`):**
   - Anchor on official B/W back templates (`M/official_bw_back_kit/`); use Cyan `#00FFFF` key for magenta/pink/crimson outfits.
   - Trace throwing hand `F1→F5` explicitly — **zero** mid-throw hand swaps.
6. **Portraits (`96×96`, `48×48` native) & UI Parity:**
   - **Non-main cast = ONE portrait (`ID.png`)**; only `CAST` in `014_Portraits.rb` gets expression packs. Desolation close-up 3/4 (`>= 79%` opaque fill).
   - Exact stock UI dimensions: `UI/statuses.png` = `44×144` (9 rows), `UI/Battle/icon_statuses.png` = `44×128` (8 rows), EBDX `moveSelButtons.png` = `396×1406`.
   - Natural field battlebacks = **100% padless** (zero painted rings).
7. **Visual QA (0 MiB Main-Thread Law):**
   - Inspect ONLY inside focused subagents via compact JPEG proof sheets (`80–180 KB`), listing any anatomy/silhouette flaws first before passing.
