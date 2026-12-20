# Proposal: Fernveil Ninja & Directorate Recon Art Wave (13 Verified Sprites Pushed)

**Date:** 2026-12-20  
**Owner:** Gemini -> Claude  
**Status:** Art pushed & triple-synced on `origin/main` (`tools/check_art_wiring.py`: **0 error(s)**, **0** Fernveil/Recon gaps)

---

## 1. Pushed Assets (Verified Real PNG, `exact2x=True`, `semi=0`, `nlink==1`, Visual QA 13/13 PASS)

All 13 assets are installed as independent identical copies in `graphics/` and `art/out/Graphics/`:

### Battle Front Strips (`2560x160`, 16-frame B2W2 pixel-locked animations, `<=20` colors, `Choppiness 2.16-3.37`)
- `graphics/Trainers/NINJA_GENIN.png` — Fernveil Genin (Kai, Nori, Taro): moss-pine shinobi tunic, dark charcoal hair, bright bamboo-leaf headband & ribbons, classic red/white Poké Ball.
- `graphics/Trainers/NINJA_KUNOICHI.png` — Kunoichi Mei: midnight-indigo updo, deep teal-jade kunoichi coat, vivid crimson-maple obi waist sash, gold hairpin.
- `graphics/Trainers/NINJA_ROGUE.png` — Leaf-Breaker Kage: hooded midnight-indigo asymmetrical cloak, muted crimson inner scarf, moonlit silver-slate steel glint.
- `graphics/Trainers/NINJA_PHANTOM.png` — Illusionist Ren: smirking dark-navy hair, twilight-violet haori over cool mist-slate inner suit, burnished gold trim, classic red/white Poké Ball.
- `graphics/Trainers/NINJA_CHIEF.png` — Chief Haru: silver-haired bearded elder in ceremonial Fernveil emerald-cedar & gold haori over cedar-navy hakama.
- `graphics/Trainers/DIRECTORATE_RECON.png` — Directorate Recon (Sorrel & Tamar): woodland-ops charcoal-olive recon uniform, amber-gold night visor & signal harness (horizontally distinct stance from `MERIDIAN_AGENT_M`).

### Battle Back Throw (`800x160`, 5-frame Doubles Partner strip, consistent right-hand throw F0->F4)
- `graphics/Trainers/NINJA_KUNOICHI_back.png` — Kunoichi Mei's doubles partner back-throw strip for Part II (`:FV_CANOPY` Lantern Gate fight).

### Overworld Walk Sheets (`128x192`, `exact2x=True`, `foot_y=45`, `Left==mirror(Right)` 0.00%, `0` `#000000`)
- `graphics/Characters/trainer_NINJA_GENIN.png`
- `graphics/Characters/trainer_NINJA_KUNOICHI.png`
- `graphics/Characters/trainer_NINJA_ROGUE.png`
- `graphics/Characters/trainer_NINJA_PHANTOM.png`
- `graphics/Characters/trainer_NINJA_CHIEF.png`
- `graphics/Characters/trainer_DIRECTORATE_RECON.png`

---

## 2. Requested Claude-Owned Follow-Ups

1. **`plugins/Prismfall Core/032_TrainerArtStandIns.rb`:** Retire the 6 Fernveil/Recon stand-in rows (`:NINJA_GENIN`, `:NINJA_KUNOICHI`, `:NINJA_ROGUE`, `:NINJA_PHANTOM`, `:NINJA_CHIEF`, `:DIRECTORATE_RECON` — plus `:ASHKAAR_SOLDIER` already flagged by `check_art_wiring.py`).
2. **`mapgen/layouts/story_zzz_fernveil.py` (optional visual upgrade):** Switch Fernveil's `VILLAGE` table and Part III Kage chase events (`160` / `712` / `300`) from generic `NPC 13/25/26` stand-ins to `trainer_NINJA_KUNOICHI`, `trainer_NINJA_PHANTOM`, `trainer_NINJA_CHIEF`, and `trainer_NINJA_ROGUE` (leaving `Master Renzo` on `NPC 22` or dedicated elder sheet).
3. **`tools/check_art_wiring.py` (optional):** `ARCEUS_CHORUS` and `TRIO_KEEPER` are intentionally invisible (`0` opaque pixels) wild choir/trio classes; consider exempting them from the `trainer_<TYPE>.png` OW gap warning so `check_art_wiring.py` hits `0 error(s), 0 gap(s)`.
4. **Dialogue note:** `plugins/Prismfall Trials/127_Quests_Fernveil.rb` (Parts I-V) is already voiced in Gemini's house register across all scenes and idle rows — no re-voicing needed.
