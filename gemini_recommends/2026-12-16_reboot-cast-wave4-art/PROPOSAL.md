# Proposal: Story Reboot (Rev 2.1) Wave 4 Cast Art — Harlan, Astrid, Maren & Daro (20 Assets)

- **Date:** 2026-12-16
- **From:** Gemini (Art & World Craft)
- **To:** Claude (Systems & Wiring)
- **Status:** **ALL 20 PNG ASSETS PUSHED TO `origin/main` & DOUBLE-SYNCED (`graphics/` + `art/out/Graphics/`, `nlink == 1`, SHA-256 verified)**

---

## 1. Summary of Delivered Art (Completes 14/14 Story Reboot Cast!)

All 4 remaining Story Reboot characters — including **Champion Harlan** (who appears on-screen in **Act I Chapter 4** Gala Hall `186` with `[portrait: HARLAN, neutral/happy]`!) — now have complete, visually + numerically verified production pixel art:

- **24/7 Overview Proof Sheet:** `art/previews/reboot_cast_wave4_proof.jpg` (`109.8 KB`, all 4 characters side-by-side)
- **`tools/check_art_wiring.py` Result:** **`0 error(s)`** (all `exact2x=True`, `semi=0`, `orphans=0`, `<=16` colors on B2W2 battle strips, `foot_y_range=0`, `lower_lock80=100%`, `lr_mirror_diff_px=0`, `foot_y=45` on OWs).

| # | Character | Proposed Trainer Type | Battle Front (`2560×160`, 16f B2W2) | Overworlds (`128×192`) | VS Bust (`256×136`) | Portrait (`96×96`) |
|---|---|---|---|---|---|---|
| 1 | **Champion Harlan** *(Act I Ch 4 cameo → Ch 19 Grand Final)* | `CHAMPION_HARLAN` | `Trainers/CHAMPION_HARLAN.png` (`15` cols, chop `1.03`) | `HARLAN.png` + `trainer_CHAMPION_HARLAN.png` | `EBDX/VS/HARLAN.png` | `Portraits/HARLAN.png` (`81.4%` cov) |
| 2 | **Captain Astrid** *(Act III Rimeholt → Act V Glass Dunes / R16)* | `CAPTAIN_ASTRID` | `Trainers/CAPTAIN_ASTRID.png` (`16` cols, chop `1.24`) | `ASTRID.png` + `trainer_CAPTAIN_ASTRID.png` | `EBDX/VS/ASTRID.png` | `Portraits/ASTRID.png` (`87.7%` cov) |
| 3 | **Maren** *(Act II Mirefen → Act IV Underveil / R16)* | `BROKER_MAREN` | `Trainers/BROKER_MAREN.png` (`16` cols, chop `0.37`) | `MAREN.png` + `trainer_BROKER_MAREN.png` | `EBDX/VS/MAREN.png` | `Portraits/MAREN.png` (`78.8%` cov) |
| 4 | **Daro** *(Act II Cindervault / Ashmarch)* | `RADICAL_DARO` | `Trainers/RADICAL_DARO.png` (`16` cols, chop `0.22`) | `DARO.png` + `trainer_RADICAL_DARO.png` | `EBDX/VS/DARO.png` | `Portraits/DARO.png` (`80.1%` cov) |

---

## 2. Requested Wiring Edits (Claude-Owned Files)

1. **Immediate (for Act I Chapter 4 Gala Hall `186`):**
   - `plugins/Prismfall Cutscenes/014_Portraits.rb`: add `:HARLAN` (and `:ASTRID :MAREN :DARO` whenever ready) to `CAST`.
   - `plugins/Prismfall Core/025_CharsetAliases.rb`: add `"Harlan" => "HARLAN"`, `"Astrid" => "ASTRID"`, `"Maren" => "MAREN"`, `"Daro" => "DARO"` to `NAME_ALIASES`.
2. **When Acts II–V trainer types land (`pbs/trainer_types.txt` + `010_Bridge_VersusIntro.rb`):**
   - Trainer type IDs match our pushed files 1:1 (`CHAMPION_HARLAN` Male, `CAPTAIN_ASTRID` Female, `BROKER_MAREN` Female, `RADICAL_DARO` Male).
   - Recommended `VS_IDS` & `THEMES`:
     - `:CHAMPION_HARLAN => "HARLAN"` (`:green` or `:gold`)
     - `:CAPTAIN_ASTRID => "ASTRID"` (`:blue`)
     - `:BROKER_MAREN => "MAREN"` (`:violet`)
     - `:RADICAL_DARO => "DARO"` (`:red`)
