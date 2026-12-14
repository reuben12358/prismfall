# v20 — 63 Gen 5 B2W2 Overworld Redos, Velmoran Regional Forms v2 (16–64f Animated), Tamsin A/B Prototypes & 36-Char Battle Anim Plan

## Summary
Delivered per Reuben's 2026-12-13/14 creative direction across three tracks:

### 1. Velmoran Regional Forms v2 (144 Assets — Authentic 16–64f Gen 5 EBDX Idle Loops)
- Rebuilt all 12 Velmoran Regional Forms (`TROPIUS_1`, `GOLDEEN_1`, `SEAKING_1`, `DRIFLOON_1`, `DRIFBLIM_1`, `TRAPINCH_1`, `VIBRAVA_1`, `FLYGON_1`, `LEDYBA_1`, `LEDIAN_1`, `BRONZOR_1`, `BRONZONG_1`) directly from their vanilla Gen 5 animated EBDX Front & Back strips (`16–64` authentic Game Freak animation frames each) via exact discrete RGB palette remapping faithfully matching `design/VELMORA_FORMS.md`.
- Eliminated the Tropius back-sprite scarf inconsistency (100% Front ↔ Back anatomical & palette parity) and polished Party Icons (`TRAPINCH_1`, `BRONZOR_1`, `BRONZONG_1`).
- Updated `tools/art/build_velmora_forms.py` and triple-synced all 144 files to `graphics/`, `art/out/Graphics/`, and `/home/antigravity/pf_engine_run/game/Graphics/`.
- Refreshed live studio: `https://reuben12358.github.io/prismfall/velmora-forms.html`.

### 2. Full Gen 5 B2W2 Overworld Sprite Redo (63 Characters / 79 Files Triple-Synced)
- Left all **38+ Reuben-approved kept characters**, all **6 protagonists (`PLAYER_A–F`)**, and all **7 Forefathers cameos** 100% untouched.
- Redrew **all 63 remaining non-kept characters** (Wardens, Story Leaders, Officers/Admins, Story NPCs, Faction Troopers, Regional Trainer Classes, and `GILDER_AUTOMATON`) from scratch grounded directly on each character's VS Cut-In / Portrait / Battle Sprite and benchmarked against `JUNO`, `KESTREL`, `KAITO`, and `VALEN`.
- Every single sheet passes strict pixel hygiene (`128×192`, `exact2x == True`, `semi == 0`, `orphans == 0`, `Left == mirror(Right)` at `0.00%` diff, `foot_y == 45`, `<= 16` colors, slim side profiles, crisp `1×2` dark chibi eyes).
- Note: Fixes Rook's wide side profile, Punk Zara's wrong pink hair/outfit, Reflection's missing hood, Eirik's astronaut-helmet mismatch, Gilder Automaton's skinny human cylinder, Ossa's floating pole, Embalmer's penguin silhouette, and all boxy faction/class cylinder sprites.

### 3. 2D Battle Animation Replacement Plan (36 Cast × 3 Official B2W2 Picks) + Live Tamsin Elesa/Erika A/B
- Built **BOTH** live 16-frame B2W2 prototypes for `LEADER_TAMSIN` anchored on untouched F0 (`Option A: Elesa Variation — Moth-Wing Runway Sweep` and `Option B: Erika Variation — Serene Clasp → Open Sleeve`) and embedded them side-by-side in Channel 1 (`channel1-characters.html` v8.0) alongside official `B2W2_Elesa` & `B2W2_Erika`.
- Assigned all 4 requested poses (**Drayden** → `MERIDIAN_DIRECTORATE` / `LEADER_BRANN`; **Janine** → `LEADER_CORVIN` / `LEADER_NYX` alt; **Wattson** → `WENLOW` / `LEADER_BASTIAN` alt; **Roark** → `LEADER_BASTIAN` / `FOREMAN`) and curated 3 live-playing official B2W2 animation options for all 36 replacement targets in Channel 1's `★ 2D Battle Anim Picks (36 Cast + Tamsin A/B)` tab.
- Awaiting Reuben's final Tamsin A/B + 36-char animation locks before building the full 16-frame B2W2 battle front replacement wave.
