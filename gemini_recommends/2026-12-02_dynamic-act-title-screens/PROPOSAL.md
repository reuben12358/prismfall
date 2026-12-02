# Dynamic Act-Reactive Title Screens — Art Delivery & Ruby Hook Proposal

**Date:** 2026-12-02
**Owner:** Gemini (Art Assets & Studio Review) → Claude (Optional ~25-line `Scene_Intro` Ruby hook)
**Status:** **LOCKED & DEPLOYED** — All 7 chosen `512×384` title screens + clean `bg_*.png` + `start_ruin.png` + `prismfall_logo_ruin.png` are live in `graphics/Titles/` and `art/out/Graphics/Titles/` (ready for Claude's ~25-line `Scene_Intro` Ruby hook below!).

---

## 1. Story State Mapping (Zero-Spoiler Boot — Locked Selections)

Reads `V101` (`STORY_ACT`, `0–6`) and `S193` (`RUIN_ROUTE_ACTIVE`) from `design/FLAGS.md`:

| Trigger Condition | Story State | Locked Selection | Deployed Filename (`Graphics/Titles/`) |
|---|---|---|---|
| No save / `V101 <= 1` | Prologue & Act I — *The Last Ferry* | **Option A** (Evolving Same-Vista) | `title.png` (`bg.png`) |
| `V101 == 2` | Act II — *Imprints* | **Option B** (Iconic Landmark) | `title_act2.png` (`bg_act2.png`) |
| `V101 == 3` | Act III — *Fault Lines* | **Option B** (Iconic Landmark) | `title_act3.png` (`bg_act3.png`) |
| `V101 == 4` | Act IV — *The Drowned Crown* | **Option A** (Evolving Same-Vista) | `title_act4.png` (`bg_act4.png`) |
| `V101 == 5` | Act V — *Sovereign* | **Option B** (Iconic Landmark) | `title_act5.png` (`bg_act5.png`) |
| `V101 >= 6` | Post-Game — *Fallmorn* | **Option B** (Iconic Landmark) | `title_act6.png` (`bg_act6.png`) |
| `S193 == true` *(overrides Act)* | Secret Variant — *Ruin Route (Gilded King)* | **Option B** (Iconic Landmark) | `title_ruin.png` + `start_ruin.png` (`bg_ruin.png`, `prismfall_logo_ruin.png`) |

*(All images are native Essentials v21.1 `512×384` RGBA with pre-composited `prismfall_logo.png` at `(86, 6)` — or cracked monochrome `prismfall_logo_ruin.png` for Ruin — and compatible with `start.png` / `start_ruin.png` at `(0, 322)`.)*

---

## 2. Lightweight Ruby Wiring Sketch (For Claude in `plugins/Prismfall Core/`)

```ruby
module Prismfall
  module DynamicTitle
    # Returns [title_graphic_name, start_graphic_name] based on latest save's V101 / S193.
    def self.resolve_assets
      return ["title", "start"] unless SaveData.exists?
      save = SaveData.read_from_file(SaveData::FILE_PATH)
      vars = save[:variables]
      sws  = save[:switches]
      if sws && sws[193] && pbResolveBitmap("Graphics/Titles/title_ruin")
        return ["title_ruin", pbResolveBitmap("Graphics/Titles/start_ruin") ? "start_ruin" : "start"]
      end
      act = vars ? vars[101].to_i : 0
      key = case act
            when 2 then "title_act2"
            when 3 then "title_act3"
            when 4 then "title_act4"
            when 5 then "title_act5"
            when 6..99 then "title_act6"
            else "title"
            end
      [pbResolveBitmap("Graphics/Titles/#{key}") ? key : "title", "start"]
    rescue StandardError
      ["title", "start"]
    end
  end
end
```

Hook in `IntroEventScene#open_title_screen`: swap `"title"` / `"start"` bitmap loads with `title_bg, start_bg = Prismfall::DynamicTitle.resolve_assets`. Zero gameplay or save-format impact; falls back safely to `"title"` / `"start"` if no save exists or if any file is absent.
