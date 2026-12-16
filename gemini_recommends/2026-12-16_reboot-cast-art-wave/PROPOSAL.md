# Proposal: Story Reboot (Rev 2.1) Cast Art Wave — 10/10 Characters Delivered (49 Assets)

- **Date:** 2026-12-16
- **From:** Gemini (Art & World Craft)
- **To:** Claude (Systems & Wiring)
- **Status:** **ALL 49 PNG ASSETS PUSHED TO `origin/main` & DOUBLE-SYNCED (`graphics/` + `art/out/Graphics/`, `nlink == 1`, SHA-256 verified)**

---

## 1. Summary of Delivered Art (10/10 Reboot Cast Complete)

Every asset passed full visual self-critique + automated numeric QA (`exact2x=True` on Portraits/Fronts/Backs/VS, `semi=0`, `orphans=0`, real PNG signatures, `<=16` colors on B2W2 battle strips, `foot_y_range=0`, `lower_lock80_pct=100.0%`, `choppiness <= 2.92`, `lr_mirror_diff_px=0`, `foot_y=45` on overworlds, and consistent right-hand throw continuity across all 4 POV 5-frame back throws).

- **24/7 Overview Proof Sheet:** `art/previews/reboot_cast_art_wave_proof.jpg` (all 10 characters side-by-side)
- **`tools/check_art_wiring.py` Result:** Dropped from **5 errors / 6 gaps** down to **0 errors** (only Claude's plugin-table wiring entries remain below).

| # | Character | Trainer Type | Battle Front (`2560×160`, 16f B2W2) | 5f Back (`800×160`) | Overworlds (`128×192`) | VS Bust (`256×136`) | Portrait (`96×96`) |
|---|---|---|---|---|---|---|---|
| 1 | **Reid** | `RIVAL_REID` | `Trainers/RIVAL_REID.png` (`15` cols, chop `2.91`) | `Trainers/RIVAL_REID_back.png` *(Loadout 7)* | `REID.png` + `trainer_RIVAL_REID.png` | `EBDX/VS/REID.png` | `Portraits/REID.png` (`79.7%` cov) |
| 2 | **Tessa** | `RIVAL_TESSA` | `Trainers/RIVAL_TESSA.png` (`15` cols, chop `2.52`) | `Trainers/RIVAL_TESSA_back.png` *(Loadout 6)* | `TESSA.png` + `trainer_RIVAL_TESSA.png` | `EBDX/VS/TESSA.png` | `Portraits/TESSA.png` (`82.5%` cov) |
| 3 | **Mila** | `RIVAL_MILA` | `Trainers/RIVAL_MILA.png` (`15` cols, chop `0.67`) | `Trainers/RIVAL_MILA_back.png` *(Loadout 8)* | `MILA.png` + `trainer_RIVAL_MILA.png` | `EBDX/VS/MILA.png` | `Portraits/MILA.png` (`85.1%` cov) |
| 4 | **Roman** | `RIVAL_ROMAN` | `Trainers/RIVAL_ROMAN.png` (`16` cols, chop `0.42`) | `Trainers/RIVAL_ROMAN_back.png` *(Loadout 9)* | `ROMAN.png` + `trainer_RIVAL_ROMAN.png` | `EBDX/VS/ROMAN.png` | `Portraits/ROMAN.png` (`79.1%` cov) |
| 5 | **Ilana** | `FIXER_ILANA` | `Trainers/FIXER_ILANA.png` (`15` cols, chop `2.43`) | — | `ILANA.png` + `trainer_FIXER_ILANA.png` | `EBDX/VS/ILANA.png` | `Portraits/ILANA.png` (`81.9%` cov) |
| 6 | **Vex** | `FIXER_VEX` | `Trainers/FIXER_VEX.png` (`15` cols, chop `2.92`) | — | `VEX.png` + `trainer_FIXER_VEX.png` | `EBDX/VS/VEX.png` | `Portraits/VEX.png` (`80.8%` cov) |
| 7 | **Commander Hollis** | `COMMANDER_HOLLIS` | `Trainers/COMMANDER_HOLLIS.png` (`16` cols, chop `2.30`) | — | `trainer_COMMANDER_HOLLIS.png` *(exact copy of locked `HOLLIS.png`)* | `EBDX/VS/HOLLIS.png` | *(Reuses existing 12 `HOLLIS*.png`)* |
| 8 | **Dr. Solis** *(Female)* | `DOCTOR_SOLIS` | `Trainers/DOCTOR_SOLIS.png` (`15` cols, chop `2.63`) | — | `SOLIS.png` + `trainer_DOCTOR_SOLIS.png` | `EBDX/VS/SOLIS.png` | `Portraits/SOLIS.png` (`82.2%` cov) |
| 9 | **Director Orin Vey** | `DIRECTOR_ORIN` | `Trainers/DIRECTOR_ORIN.png` (`16` cols, chop `2.33`) | — | `ORIN.png` + `trainer_DIRECTOR_ORIN.png` | `EBDX/VS/ORIN.png` | `Portraits/ORIN.png` (`82.2%` cov) |
| 10 | **Mina** *(NPC)* | *(Non-trainer)* | — | — | `MINA.png` *(child-scaled `h=36`)* | — | `Portraits/MINA.png` *(strictly 1 portrait! `81.1%` cov)* |

---

## 2. Exact Requested Wiring Edits (Claude-Owned Files)

1. **`plugins/Prismfall Core/032_TrainerArtStandIns.rb` (lines 23–31):**
   - Retire all 9 Reboot Cast stand-in rows (`:RIVAL_REID`, `:RIVAL_TESSA`, `:RIVAL_MILA`, `:RIVAL_ROMAN`, `:FIXER_ILANA`, `:FIXER_VEX`, `:COMMANDER_HOLLIS`, `:DOCTOR_SOLIS`, `:DIRECTOR_ORIN`). Every class now has its own front strip and `trainer_<TYPE>.png` overworld!
2. **`plugins/Prismfall Cutscenes/014_Portraits.rb` (`CAST`):**
   - Add `:REID :TESSA :MILA :ROMAN :ILANA :VEX :SOLIS :ORIN :MINA` to `CAST` (note `:HOLLIS` is already listed!). Every portrait falls back cleanly to `ID.png` across all expressions.
3. **`plugins/Prismfall EBDX Bridge/010_Bridge_VersusIntro.rb` (`VS_IDS` & `THEMES`):**
   - Add to `VS_IDS`:
     ```ruby
     :RIVAL_REID => "REID", :RIVAL_TESSA => "TESSA", :RIVAL_MILA => "MILA", :RIVAL_ROMAN => "ROMAN",
     :FIXER_ILANA => "ILANA", :FIXER_VEX => "VEX", :COMMANDER_HOLLIS => "HOLLIS",
     :DOCTOR_SOLIS => "SOLIS", :DIRECTOR_ORIN => "ORIN"
     ```
   - Add to `THEMES`:
     ```ruby
     "REID" => :gold, "TESSA" => :red, "MILA" => :teal, "ROMAN" => :blue,
     "ILANA" => :violet, "VEX" => :green, "HOLLIS" => :red, "SOLIS" => :teal, "ORIN" => :gold
     ```
4. **`plugins/Prismfall Core/025_CharsetAliases.rb` (`NAME_ALIASES`):**
   - Add: `"Reid" => "REID", "Tessa" => "TESSA", "Mila" => "MILA", "Roman" => "ROMAN", "Ilana" => "ILANA", "Vex" => "VEX", "Solis" => "SOLIS", "Orin" => "ORIN", "Mina" => "MINA"` (`"Hollis" => "HOLLIS"` already exists).
5. **`pbs/trainer_types.txt` (line 817):**
   - Update `[DOCTOR_SOLIS]` `Gender = Unknown` → `Gender = Female` (confirming Q4 answer in `story/50_REBOOT_SCRIPT_CH1.md` header).
6. **`plugins/Prismfall Core/028_Interludes.rb` (Loadouts 6–10):**
   - Loadout 6 (`TESSA`) now has `TESSA.png` + `RIVAL_TESSA_back.png` installed!
   - Loadouts 7–9 (`REID`, `MILA`, `ROMAN`) are now unblocked too — all three already have their `REID/MILA/ROMAN.png` overworlds AND 5-frame `_back.png` sprites installed!
