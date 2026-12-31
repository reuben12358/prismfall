# Pokémon Prismfall: Pre-Festival Campfire Mirror, Chapters 18 & 19 Expansion, and Companion-Rotation Scriptbook

> **Status:** Copy-wire-ready design & scriptbook package for Claude (updated 2026-12-31 for Feedback v3 §2.4 diegetic defiance cost & live portrait table at `244955c3`; zero edits to live repo files or active `PF-76` maps).
> **Authority:** Aligned to `design/V8_SPEC.md`, `design/DENSITY_STANDARD.md`, `design/CONTENT_BY_CHAPTER.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `gemini_recommends/2026-12-28_external-feedback-v2/AUDIT.md` (§3) + `REVIEW_DRAFT.md` (`NN.5`), `gemini_recommends/2026-12-29_ch14-and-hidden-truths-scriptbook/SCRIPTBOOK.md` (§3.5), and `gemini_recommends/2026-12-31_external-feedback-v3/GEMINI_RESPONSE.md`.
> **Reuben Sign-Off (2026-12-30) + v3 Diegetic Cost Upgrade (2026-12-31):** Approved the **Pre-Festival Campfire Mirror** (`:ch18_fire`, two friends who genuinely disagree over 3 factual deeds from your own history). Upgraded per Feedback v3 §2.4 so defying at the brazier (`:rb_ch18_fire_defied`) carries a **felt, in-world cost** — the reader leaves the fire early, AND each defiance target incurs a tangible Ch 18/19 sacrifice (burning your League Challenger ribbon in the ash for `:land`, taking Harlan's security clipboard & skipping Huddle banter for `:sums`, or yielding Sigrun's dawn vanguard slot to the evacuee sleds for `:people`)! *(Toggle note: works identically WITH Reuben's approved `+2` flip for close histories, OR as recognition + diegetic cost only if Reuben opts to omit `:ch18_fire` from `085::WEIGHTS`.)*
> **Machine-Verified Hard Guarantees (`check_ch18_19_scriptbook.py`):**
> - Every spoken line (`P`, `N`, `DEED_LINES`, Ruby `pbMessage`) is **strictly `<= 95` rendered chars** (`\PN = 12`), `<= 2` lines; every `Roads::FORKS` label is `<= 24` chars.
> - **0** pre-reboot names, **0** Earth firearms/explosives, **0** narration boxes, **0** invalid or fallback portrait expressions (`'serious'` used **only** on `MILA`, the sole character with `MILA_serious.png` on disk).
> - **All 31 `[key, val]` entries** in `085_WhoYouBecome.rb::WEIGHTS` (30 active + `:reid_returns` legacy) covered in `DEED_LINES`; across **all 51,030 surviving histories**, `campfire_deeds(3)` returns **3 real deeds in 100.0%** of histories, confirming preserves `lead` in **100.0%**, and pushing back flips **100.0% of close histories** (margin `0-1`, `31.8%`) and **0.0% of dedicated histories** (margin `2+`, `68.2%`).
> - Every new coordinate on maps `865, 920, 893, 495, 491, 160, 240, 340, 363, 400` verified walkable in `maps_out/Data/MapNNN.rxdata` + `tilesets_prismfall.json` with **0 collisions** against live `mapgen/specs/*.yaml` events, and all `story_zzz_who_you_become.py` / `story_zzz_festival_web.py` string & `IF` anchors preserved intact.

---

## Portrait Expression Audit (Verified Against `graphics/Portraits/` at `244955c3` & `014_Portraits.rb`)

| Cast Group | Speakers Used Here | Verified On-Disk PNGs | Rule Enforced Here |
| :--- | :--- | :--- | :--- |
| **Full + Serious** | `MILA` | `angry, blush, crying, deadpan, happy, neutral, panic, sad, serious, shocked, smug, surprised` + `MILA.png` | Verified on-disk keys only (`'serious'` allowed **only** on `MILA`). |
| **Full (11-12 Expr, No Serious)** | `SIGRUN`, `HROTHGAR`, `JUNO`, `BASTIAN`, `MAGNUS` | 11 official keys (+ `wink` on `JUNO`) + `ID.png`; **NO `*_serious.png`** | Verified on-disk keys only (**zero `'serious'`**). |
| **Base-Only (`ID.png`)** | `TESSA`, `REID`, `ROMAN`, `ASTRID`, `HOLLIS`, `HARLAN`, `LARCH`, `BRANN`, `ILSA`, `MARISOL` | `ID.png` only (Wave A/B purged stale clone sheets) | Official `014_Portraits.rb::EXPRESSIONS` keys only (**zero `'serious'`**). |
| **Plain Name-Plate NPCs** | `Ashkaar Banner-Runner`, `Rimed Sands Medic`, `Vanguard`, `Ember-Marshal Kael`, `Flood-Marshal Yrsa`, `Pilgrim Gate-Warden`, `Stadium Announcer` | Plain message box (`N(...)`) | Clean `N('Name', ...)` calls. |

---

## SECTION 1: PRE-FESTIVAL CAMPFIRE MIRROR BEAT (`085_WhoYouBecome.rb`, `100_RoadsNotTaken.rb`, `story_reboot_ch18.py`)

### Part 1A: Ruby Specification (`plugins/Prismfall Core/085_WhoYouBecome.rb` & `100_RoadsNotTaken.rb`)

#### Design & Exact Combinatorial Math (All 51,030 Surviving Histories)
1. **Twelfth Question (`:ch18_fire`):** Added to `Prismfall::Beliefs::WEIGHTS` with equal `+2` weight (`:people => {:people => 2}`, `:sums => {:sums => 2}`, `:land => {:land => 2}`) and registered in `Prismfall::Narrative::CHOICES`. *(If Reuben opts for recognition + diegetic cost with zero last-stair flip, simply omit `:ch18_fire` from `WEIGHTS` while keeping `CHOICES`, `DEED_LINES`, `campfire_deeds`, and all Ch 18/19 diegetic cost beats intact!)*
2. **Dual-Cap Tie-Break Compatibility (`LAST = :ch18_fire`):**
   - **Important edge case caught during primary-source audit:** `tools/harness/run_who_you_become.rb:397` tests pre-fire tie-breaking at `:ch12_throne` when `:ch18_fire` has not yet been asked (`nil`). If `lead` subtracted only `LAST = :ch18_fire`, a pre-fire tie at the throne would wrongly fall through to `:ch12_throne` via `before.reverse_each`.
   - Fix: inside `lead(keys = WEIGHTS.keys)`, pick `cap = (keys.include?(LAST) && Prismfall::Choices.get(LAST)) ? LAST : (keys.include?(:ch12_throne) ? :ch12_throne : nil)`. When `cap == LAST` and `was = score(before)` is still tied (a `0`-margin history where the player pushes back toward the 3rd-place belief), apply `:ch12_throne`'s pre-throne tie-break too so the player's pre-fire `lead` is always respected.
   - **Result across all 51,030 surviving histories (`tools/audit/endings_reach.py`):**
     - **Confirming** preserves `lead` in **100.0% (`51,030 / 51,030`)**.
     - **Close histories** (pre-fire margin `0` or `1`, **`16,241 / 51,030` = `31.8%`**): pushing back toward the runner-up flips `lead` in **100.0% (`16,241 / 16,241`)**.
     - **Dedicated histories** (pre-fire margin `2+`, **`34,789 / 51,030` = `68.2%`**): pushing back flips `lead` in **0.0% (`0 / 34,789`)**.
     - **12-choice uniform shares (`153,090` branches):** `:people 37.8%`, `:sums 35.8%`, `:land 26.4%` (cleanly inside `run_who_you_become.rb`'s `25%-40%` gate).
3. **100% Deed Coverage (`DEED_LINES` & `campfire_deeds(limit = 3)`):**
   - `WEIGHTS` contains **31 `[key, val]` entries** (30 active + `:reid_returns` for pre-2026-12-27 saves). Every single one has a concrete, Vex-style single-box receipt in `DEED_LINES` (`<= 79` chars, zero philosophy labels).
   - Across all 51,030 surviving histories, the minimum number of choices contributing to `Beliefs.lead` is **4** (`4` deeds in `9,359` histories, up to `11` in `1`). `campfire_deeds(3)` spreads picks across early, middle, and late acts (`[0, mid, last]`), guaranteeing **3 distinct, chronological, factual deeds in 100.0% of surviving histories**.
4. **Tests & Spec Sync Note for Claude:** After wiring `085_WhoYouBecome.rb` and `100_RoadsNotTaken.rb`, re-run `python3 -I tools/audit/endings_reach.py --check`, `tools/audit/endings_reach.py --player`, `tools/audit/v8_spec.py --check`, `ruby tools/harness/run_who_you_become.rb`, and `ruby tools/harness/run_roads.rb` (updating `run_roads.rb:28,31,48` to include `:ch18_fire` in `PEOPLE`/`SUMS`/`LAND`, delete it in `RUIN`, and bump `R.path.length == 14` -> `15`, plus updating `design/V8_SPEC.md` §3 shares to `37.8% / 35.8% / 26.4%`).

#### Drop-In Ruby Patch: `plugins/Prismfall Core/085_WhoYouBecome.rb`

```ruby
module Prismfall
  module Beliefs
    # In the order they're asked. [choice key, value] => { belief => weight }
    WEIGHTS = {
      :ch1_tide_stone     => { :turned_in => { :sums => 1 }, :deal => { :land => 1 } },
      :ch2_moths          => { :them => { :people => 2 }, :proof => { :sums => 2 }, :tamsin => { :land => 2 } },
      :ch4_lumen_split    => { :hold_square => { :people => 2 }, :rush_vault => { :sums => 1 } },
      :ch6_mirefen_strike => { :strike => { :land => 2 }, :convoy => { :sums => 2 }, :third_road => { :people => 2 } },
      :ch8_reids_bridge   => { :turn_in => { :sums => 1 }, :cover => { :people => 2 }, :let_cross => { :land => 2 } },
      :ch9_siege          => { :gates => { :people => 2 }, :vault => { :sums => 2 }, :juno => { :land => 2 } },
      :ch10_standoff      => { :astrid => { :people => 1, :land => 1 }, :mediate => { :land => 2 }, :hollis => { :sums => 2 } },
      :ch10_mila_split    => { :save_frostwick => { :people => 2 }, :stop_solis => { :sums => 2 }, :reid_returns => { :people => 1 } },
      :ch10_kyogre        => { :sea => { :people => 2 }, :sleep => { :sums => 2 }, :stay => { :land => 2 } },
      :ch11_broadcast     => { :all => { :sums => 2 }, :spare => { :people => 2 }, :mila => { :land => 2 } },
      :ch12_throne        => { :harlan => { :people => 2 }, :plate => { :sums => 2 }, :zygarde => { :land => 2 } },
      :ch18_fire          => { :people => { :people => 2 }, :sums => { :sums => 2 }, :land => { :land => 2 } }
    }.freeze
    ALL = [:people, :sums, :land].freeze
    LAST = :ch18_fire            # the last one asked: it doesn't get to settle a tie

    # Concrete, Vex-style single-box receipts for all 31 [key, val] pairs in WEIGHTS (30 active + :reid_returns).
    # Every line is <= 79 chars, purely factual, and never names the three belief axes.
    DEED_LINES = {
      [:ch1_tide_stone, :turned_in]      => "You handed Saltmere's Tide Stone survey straight to the Harbour Office.",
      [:ch1_tide_stone, :deal]           => "You cut Hask's dock deal and left Saltmere's Tide Stone with the town.",
      [:ch2_moths, :them]                => "You went back up Briarwick's hill that night to pull those moth cages open.",
      [:ch2_moths, :proof]               => "You left twelve moths caged till dawn so Tessa could map four more woods.",
      [:ch2_moths, :tamsin]              => "You woke Tamsin and let her walk into her own wood with the lantern.",
      [:ch4_lumen_split, :hold_square]   => "When Lumen went dark, you stayed in the square with the crowd.",
      [:ch4_lumen_split, :rush_vault]    => "When Lumen went dark, you bolted straight down into the Plate vault.",
      [:ch6_mirefen_strike, :strike]     => "You backed Maren's dock strike in Mirefen and sent Zenith's barges back dry.",
      [:ch6_mirefen_strike, :convoy]     => "You signed Mirefen's quay over so Zenith's convoy could keep Lumen lit.",
      [:ch6_mirefen_strike, :third_road] => "You fired up Mirefen's bone-char towers to clean the marsh for Corvin's ward.",
      [:ch8_reids_bridge, :turn_in]      => "You stood on the Ironway Bridge and turned Reid in to stop the handoff.",
      [:ch8_reids_bridge, :cover]        => "You lied to Kaito's face on the Ore-Bridge to buy Reid an exit.",
      [:ch8_reids_bridge, :let_cross]    => "You stepped aside on the Ore-Bridge and let Reid make his own mistake.",
      [:ch9_siege, :gates]               => "At Verdance, you held the market gates and let Hollis walk off with the Plate.",
      [:ch9_siege, :vault]               => "At Verdance, you locked down the vault while the market stalls burned.",
      [:ch9_siege, :juno]                => "At Verdance, you handed the call to Juno on her first hour as Warden.",
      [:ch10_standoff, :astrid]          => "Under the whale-ribs, you planted your boots beside Captain Astrid.",
      [:ch10_standoff, :mediate]         => "Under the whale-ribs, you walked between both lines and called for Anja.",
      [:ch10_standoff, :hollis]          => "Under the whale-ribs, you backed Commander Hollis and shut the northern pass.",
      [:ch10_mila_split, :save_frostwick] => "You rode the sled-track back to Frostwick while Solis took the Icicle Plate.",
      [:ch10_mila_split, :stop_solis]    => "You stayed in Lake Rime's vault for the Plate while Frostwick's roof fell.",
      [:ch10_mila_split, :reid_returns]  => "You held both Frostwick and Lake Rime because Reid rode in to pay his debt.",
      [:ch10_kyogre, :sea]               => "You had Anja breach Rimeholt's old sea wall so Kyogre could swim free.",
      [:ch10_kyogre, :sleep]             => "You had Anja seal Kyogre back under Lake Rime's ice.",
      [:ch10_kyogre, :stay]              => "You killed the vault lamps and let Kyogre leave on its own time.",
      [:ch11_broadcast, :all]            => "On Skyreach's roof, you told Mila to read Reid's name out to every radio.",
      [:ch11_broadcast, :spare]          => "On Skyreach's roof, you had Mila stop the broadcast short of Reid's name.",
      [:ch11_broadcast, :mila]           => "On Skyreach's roof, you left the last page to Mila and held the deck.",
      [:ch12_throne, :harlan]            => "When the glass arch fell in Lucent, you dove for Harlan before anything else.",
      [:ch12_throne, :plate]             => "When the glass arch fell in Lucent, you sprinted four steps for the Mind Plate.",
      [:ch12_throne, :zygarde]           => "When the glass arch fell in Lucent, you went straight past Harlan to Zygarde."
    }.freeze

    module_function

    def score(keys = WEIGHTS.keys)
      s = { :people => 0, :sums => 0, :land => 0 }
      keys.each { |key| (WEIGHTS[key][Prismfall::Choices.get(key)] || {}).each { |b, n| s[b] += n } }
      return s
    end

    # Which of the three you are. nil only if nothing has been asked yet.
    # Before :ch18_fire is asked, :ch12_throne stays the non-tie-breaking cap (preserves pre-Ch18 tests).
    def lead(keys = WEIGHTS.keys)
      s = score(keys)
      top = s.values.max
      return nil if top == 0
      level = ALL.select { |b| s[b] == top }
      return level[0] if level.length == 1
      cap = (keys.include?(LAST) && Prismfall::Choices.get(LAST)) ? LAST : (keys.include?(:ch12_throne) ? :ch12_throne : nil)
      if cap
        before = keys - [cap]
        was = score(before)
        best_was = level.map { |x| was[x] }.max
        level = level.select { |b| was[b] == best_was }
        return level[0] if level.length == 1
        if cap == LAST && before.include?(:ch12_throne)
          pre_throne = before - [:ch12_throne]
          pt = score(pre_throne)
          best_pt = level.map { |x| pt[x] }.max
          level = level.select { |b| pt[b] == best_pt }
          return level[0] if level.length == 1
          before = pre_throne
        end
      else
        before = keys
      end
      before.reverse_each do |key|
        said = (WEIGHTS[key][Prismfall::Choices.get(key)] || {}).select { |b, _n| level.include?(b) }
        return said.max_by { |_b, n| n }[0] if said.length == 1
      end
      return level[0]
    end

    def leaning(by = 1)
      top, second = score.values.sort.reverse
      return nil if top == 0 || top - second < by
      return lead
    end

    # Returns up to `limit` (default 3) concrete deed strings drawn strictly from choices this save actually made
    # that contributed to the pre-fire Beliefs.lead, spread chronologically across Acts I to III.
    def campfire_deeds(limit = 3)
      keys = WEIGHTS.keys - [:ch18_fire]
      who = lead(keys)
      return [] if !who || limit <= 0
      matches = []
      keys.each do |key|
        val = Prismfall::Choices.get(key)
        next if !val
        w = (WEIGHTS[key][val] || {})[who].to_i
        next if w <= 0
        line = DEED_LINES[[key, val]]
        matches << line if line
      end
      return matches if matches.length <= limit
      return [matches.last] if limit == 1
      last_idx = matches.length - 1
      picks = (0...limit).map { |i| (i * last_idx) / (limit - 1) }.uniq
      return picks.map { |idx| matches[idx] }
    end

    # Event-callable helper for story_reboot_ch18.py::camp().
    # Displays 2-3 concrete deeds with the speaker's portrait & name plate.
    def say_campfire_deeds(who, expr = :neutral, limit = 3)
      lines = campfire_deeds(limit)
      return false if lines.empty?
      tag = who.to_s.upcase
      name = (defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:display_name)) ?
             Prismfall::Portrait.display_name(tag) : tag.capitalize
      lines.each do |line|
        pbMessage(_INTL("\\pf[{1},{2}]{3}: {4}", tag, expr.to_s.downcase, name, line))
      end
      return true
    end
  end
end

Prismfall::Narrative::CHOICES.merge!({
  :ch2_moths      => { :values => [:them, :proof, :tamsin], :once => true, :description => "Ch2: the moths in the shrine's cages - let them out, wait for the cart, or tell Tamsin" },
  :ch9_siege      => { :values => [:vault, :gates, :juno], :once => true, :description => "Ch9: the siege of Verdance - the vault, the gates, or let Juno call it" },
  :ch10_kyogre    => { :values => [:sea, :sleep, :stay], :once => true, :description => "Ch10: Kyogre, after - open the sea wall, put it back to sleep, or leave it be" },
  :ch11_broadcast => { :values => [:all, :spare, :mila], :once => true, :description => "Ch11: does Mila say Reid's name on the air - all of it, leave him out, or it's her broadcast" },
  :ch12_throne    => { :values => [:harlan, :plate, :zygarde], :once => true, :description => "Ch12: you can only reach one - Harlan, the Mind Plate, or Zygarde" },
  :ch18_fire      => { :values => [:people, :sums, :land], :once => true, :description => "Ch18: around the Rimed Sands fire - own who you've been, or push back" }
}) if defined?(Prismfall::Narrative::CHOICES)
```

#### Drop-In Ruby Patch: `plugins/Prismfall Core/100_RoadsNotTaken.rb`

```ruby
# Inside Prismfall::Roads::FORKS (directly after :ch18_front):
#   [:ch18_front,         18, "The Glass Dunes Front"],
#   [:ch18_fire,          18, "Around the Rimed Fire"],   # 21 chars (<= 24)
#   [:ch20_door,          20, "The Eighteenth Door"]
```

---

### Part 1B: Expanded `camp()` Scene (`mapgen/layouts/story_reboot_ch18.py`, Map `920`)

The complete drop-in `camp()` function is integrated directly into Section 2 below (`story_reboot_ch18.py`) so Claude can wire Section 1B and Section 2 in a single clean pass. Key design locks inside `camp()`:
- Preserves Claude's exact `CAMP` positions (`MILA (23, 19)`, `ROMAN/REID (21, 19)`, `TESSA (23, 18)`), `roman` (`pf_chose?(:ch8_reids_bridge, :turn_in)`), `no_tessa` (`Prismfall::Tallies.tessa_splits?`), `"Ashkaar sand gets inside sealed canteens"`, `"Pass the salt"`, and `"There's one over"`.
- Pays off `REVIEW 76.5` with **Brann's Canteen Heat Rotom** (2 boxes from Mila + Roman/Reid, zero teleported Brann).
- Runs the **Interactive Campfire Mirror** strictly with actors physically present at the brazier:
  - When `roman`: **Roman** calls `say_campfire_deeds(:ROMAN, :deadpan, 3)` and names the pattern; **Mila** genuinely disagrees; **Tessa** cuts in if `!no_tessa`.
  - When `!roman`: **Mila** calls `say_campfire_deeds(:MILA, :neutral, 3)` and names the pattern; **Reid** genuinely disagrees; **Tessa** cuts in if `!no_tessa`.
- Presents the 3-option `CH` choice (`:ch18_fire`), with visible emotional cost on **both** confirming (disagreeing friend names the bill) and pushing back (`pfm_set(:rb_ch18_fire_defied)`, reader holds up eleven chapters of action skeptically).
- Closes with Mila's species- and party-size-agnostic Pokémon warm-bowl line right before `SE('Heal')` + `$player.heal_party`.

---

## SECTION 2: CHAPTER 18 FULL EXPANSION (`mapgen/layouts/story_reboot_ch18.py`)

### Chapter 18 Density Upgrade (`design/DENSITY_STANDARD.md` Floor: `80 lines / 6 scenes / 6 people`)

| Metric (Canon Main Road, `story_reboot_ch18.py`) | Before (`907798eb`) | After (This Scriptbook, excl. Gym 18) | Floor |
| :--- | :---: | :---: | :---: |
| **Unique Canon Spoken Lines** | `51` *(incl. Gym 18)* | **`105+`** *(plus Gym 18 & 3 live Ruby deed receipts)* | `>= 80` |
| **Distinct Canon Scenes (`>= 4` lines)** | `4` *(incl. Gym 18)* | **`6`** *(7 incl. Gym 18)* | `>= 6` |
| **Unique Canon Speakers** | `10` | **`13`** (`Sigrun, Ashkaar Banner-Runner, Tessa, Rimed Sands Medic, Vanguard, Captain Astrid, Brann, Dominar Hrothgar, Ember-Marshal Kael, Flood-Marshal Yrsa, Mila, Roman, Reid`) | `>= 6` |
| **Lines `> 95` Rendered Chars / Invalid Portraits** | `15+` / `'serious'` on 4 cast | **`0` / `0`** | `0 / 0` |

### Verified Map Coordinates & Staging (`865` & `920`, Zero Geometry Edits, Zero Overlap)
- **Scene 18.0 (`865` Wyrmscar Depths South Entry):** Touch strip `[(x, 18) for x in (17, 18, 19, 20, 21)]` across the unavoidable 5-tile stone causeway north of the cavern (`x=17..21` all walkable `.`, walls at `x<=16, x>=22`). `RB Sigrun (Entry)` at `(18, 16)` and `RB Ashkaar Banner-Runner` (`trainer_ASHKAAR_EMBER_RIDER`) at `(20, 16)` (`cond=AT(1)`, `NOT_RUIN && !map_flag(:rb_ch18_wyrmscar_brief)`). At `y=18`, existing `RB Sigrun (White-Flame altar)` at `(16, 11)` is off the top of the 512x384 viewport, so Sigrun never appears twice on screen.
- **Scene 18.1 (`865` White-Flame Altar):** Preserves Claude's exact `(16, 11)`, `(15..20, 14)`, `(19, 7)`, `(19, 10)`, `StageTableau("pf_stage_ch18_reshiram", 2.6)`, `RESHIRAM_WYRMREST`, bow, and Ruin branch.
- **Scene 18.2 (`920` Tessa POV):** Preserves Claude's exact `(20, 20)` autorun, `INTER10`, sleds, evacuees (`folk[2]` speaks as `Rimed Sands Medic`), `ASHKAAR_SOLDIER_M`, and Reshiram sky-fire; ends cleanly at `SETV(3)` and launches `battle_of_dunes([])`.
- **Scene 18.3 (`920` Battle of the Glass Dunes):** Preserves Claude's exact `GLASS_ROWS`, `FLOOD_ROWS`, `ground()`, banners, lance-stacking, Astrid's `"fucking sleet"`, Brann, Kael, Yrsa, `:ch18_front`, `:GO_RB_WARFRONT`; adds **Dominar Hrothgar** (`HRO`, already staged at `(35, 24)`) speaking 3 terse iron lines when crossing to Astrid. Ends `over` with `SETV(4)` (no longer duplicating `camp()` four times into the YAML!).
- **Scene 18.4 (`920` Rimed Sands Campfire + Mirror):** Dedicated autorun controller `RB Rimed Sands Camp` at `(16, 15)` (verified empty `.` tile) firing once at `AT(4)` (`!RUIN && !pfm?(:rb_ch18_camp_done)`), running `camp()` and setting `:rb_ch18_camp_done`.
- **Scene 18.5 (`920` Cooling Glass Morning Debrief):** Dedicated autorun controller `RB Cooling Glass Dawn` at `(17, 15)` (verified empty `.` tile) firing once at `AT(4)` (`!RUIN && pfm?(:rb_ch18_camp_done) && !pfm?(:rb_ch18_dawn_done)`), staging dawn beside `RB Sigrun (Flight)` `(21, 21)` with `CAMP['TESSA']` (`!no_tessa`) or `CAMP['MILA']` (`no_tessa`), setting `:rb_ch18_dawn_done` and `STORY_CHAPTER = 19`, then running tightened `fly_offer`.

### Drop-In Python Code (`mapgen/layouts/story_reboot_ch18.py`)

```python
"""Story reboot, Chapter 18 "Fire Meets Flood": expanded Canon & Campfire Mirror (v8)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

import storylayer as SL
import war_craft as W
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch15 import NOT_RUIN
from story_reboot_ch17 import fade_to, walk_off, flash, shake, player_to

TAG = 'reboot_ch18'
STEP = 'RB_CH18_STEP'
NAMES.update({
    'SIGRUN': 'Sigrun', 'TESSA': 'Tessa', 'ASTRID': 'Captain Astrid',
    'BRANN': 'Brann', 'HROTHGAR': 'Dominar Hrothgar',
    'MILA': 'Mila', 'ROMAN': 'Roman', 'REID': 'Reid',
})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}
INTER10 = {'var': ['INTERLUDE_ACTIVE', 10]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]
DONE = [SETV(4), {'var': ['STORY_CHAPTER', 19]}]


def actor(name, at, sprite, d='down', cond=None, until=None, opacity=0, only=None, **kw):
    look = [{'comment': 'Condition: ' + only}] if only else []
    return ev(name, at, page([]), page(look, sprite, d, cond=cond, opacity=opacity, through=True, **kw), page(HIDE, cond=until))


# ---- 865: Wyrmscar Depths: Scene 18.0 (Pre-Altar Briefing) & Scene 18.1 (White-Flame Altar) --------------------------
SIG, RESH, DRACO = 'RB Sigrun (White-Flame altar)', 'RB Reshiram (White-Flame altar)', 'RB Draco Plate (White-Flame altar)'
SIG_E, RUNNER_E = 'RB Sigrun (Wyrmscar entry)', 'RB Ashkaar Banner-Runner'


def wyrmscar():
    # -- Scene 18.0: Pre-Altar Briefing on the south causeway (Canon-only, unavoidable choke y=18) --
    briefing = [IF('$game_variables[167] == 1 && !' + RUIN + ' && !pfm?(:rb_ch18_wyrmscar_brief)', [
        S('pfm_set(:rb_ch18_wyrmscar_brief)'),
        *player_to(19, 18, 6), MV('player', ['turn_up']),
        MV(RUNNER_E, ['turn_left', {'jump': [0, 0]}]),
        N('Ashkaar Banner-Runner', "Lady Sigrun! Your father's vanguard already crossed onto Ossaria's dunes!"),
        N('Ashkaar Banner-Runner', "Isenmar's flood-line is cresting the west berm. Medical sleds are pinned between them!"),
        MV(SIG_E, ['turn_right']),
        P('SIGRUN', 'angry', "Medical sleds? Tell Marshal Kael I gave zero orders to ride down evacuees!"),
        N('Ashkaar Banner-Runner', "The Dominar holds the banner himself, my lady. He says Ashkaar yields no sand to ice."),
        P('SIGRUN', 'deadpan', "Pride in a sleet storm. My father would burn the whole coast to win an argument."),
        N('Ashkaar Banner-Runner', "What answer do I carry back to the ridge?"),
        P('SIGRUN', 'neutral', "Tell Brann to keep his boots near the front rank. Help is dropping from above."),
        N('Ashkaar Banner-Runner', "From above? Lady Sigrun, the blizzard grounded every wyvern in Wyrmrest!"),
        P('SIGRUN', 'smug', "Not every wing answers to a saddle. Ride fast and stay off the center berm."),
        MV(RUNNER_E, ['through_on', {'speed': 5}, 'down 6', {'opacity': 0}]),
        MV(SIG_E, ['turn_down']),
        P('SIGRUN', 'neutral', "You heard him, \\PN. My father's pride is about to hand Orin's Crucible a bonfire."),
        P('SIGRUN', 'angry', "I won't watch refugees roasted for an old feud. Come up to the altar stone."),
        P('SIGRUN', 'happy', "Time to wake the one witness even Dominar Hrothgar cannot shout down."),
        MV(SIG_E, ['through_on', {'speed': 4}, 'up 4', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    brief_strips = strips('RB Wyrmscar briefing', [(x, 18) for x in (17, 18, 19, 20, 21)], AT(1), briefing)
    for e in brief_strips:
        e['pages'].append(page([], cond=AT(2), through=True))

    # -- Scene 18.1: White-Flame Altar (Reshiram awakens over the Draco Plate) --
    def to_mark(x, y): return [IF('$game_player.y == 10', [MV('player', ['right'])])] + player_to(x, y, 8)
    wakes = [
        shake(4, 9, 34), flash(255, 240, 205, 220, 16), {'tone': [80, 66, 40, 0, 14]},
        MV(RESH, ['through_on', {'opacity': 90}, 'down', {'opacity': 180}, 'down', {'opacity': 255}]), SE('Cries/RESHIRAM'), {'wait': 14},
        shake(5, 10, 40), SE('Anim/Fire5'),
        S('Prismfall::StageTableau.show("pf_stage_ch18_reshiram", 2.6)'),
    ]
    canon = to_mark(19, 13) + [
        S('pbScrollMapTo(19, 11, 3)'),
        {'tone': [40, 18, -22, 0, 24]}, SE('Anim/Saint7'), {'anim': [DRACO, 7]}, {'wait': 20},
        MV(SIG, ['down', 'right', 'turn_up']),
        P('SIGRUN', 'neutral', "Ashkaar lords swore oaths on this slab, \\PN. The White Flame strips every lie bare."),
        P('SIGRUN', 'deadpan', "Hrothgar marched onto those dunes thinking steel makes a king. Let's wake an older judge."),
        SE('Anim/HyperBeam'), {'wait': 10},
    ] + wakes + [
        P('SIGRUN', 'happy', "Truth doesn't burn to ruin! It clears the smoke. Reshiram sees eighteen honest badges!"),
        P('SIGRUN', 'angry', "Hold your ground, Challenger! Answer the White Flame with everything you brought here!"),
        S('Prismfall::StageTableau.hide'),
        IF('Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)', [
            {'tone': [44, 26, -8, 0, 30]}, {'wait': 30},
            *[MV(RESH, [{'script': 'self.y_offset = %d' % y}, 'wait 2']) for y in (5, 11, 16, 19)], {'wait': 24},
            *[MV(RESH, [{'script': 'self.y_offset = %d' % y}, 'wait 2']) for y in (14, 7, 0)],
            P('SIGRUN', 'happy', "Not one step back. Even my father would have dropped his lance watching that."),
            MV(SIG, ['turn_right']),
            P('SIGRUN', 'neutral', "Climb aboard, \\PN! Reshiram's wings can drop us straight onto Ossaria's war-front!"),
            MV(SIG, ['through_on', 'up', 'up', 'right', {'se': 'Player jump'}, {'jump': [1, -1]}, {'opacity': 0}], False),
            MV('player', ['through_on', 'left', 'up', 'up', 'up', {'se': 'Player jump'}, {'jump': [1, -1]}, 'through_off']), {'transparent': 0},
            {'wait': 8}, SE('Cries/RESHIRAM'), {'wait': 16},
            shake(4, 9, 16), SE('Anim/Whirlwind'), flash(255, 250, 235, 180, 12),
            MV(RESH, ['turn_up', {'speed': 4}, 'up', 'up', {'speed': 5}, 'up 8', {'opacity': 0}]), SE('Fly'),
            SETV(2),
            S('pfm_fade_out(18)'), {'transparent': 1},
            S('pfm_card(:PF_RB_TESSA_FRONT_CARD, "SIDE STORY — THE GLASS DUNES FRONT", "TESSA")'),
            S('pf_interlude_start(10)'),
            {'transfer': {'map': 920, 'x': 20, 'y': 24, 'dir': 'up'}},
        ]),
    ]
    ruin = to_mark(19, 14) + [
        S('pbScrollMapTo(19, 11, 3)'),
        MV(SIG, ['through_on', 'down', 'down', 'right 3', 'turn_down']),
        {'tone': [34, 10, -22, 0, 30]}, SE('Anim/Wind1'), {'wait': 26},
        P('SIGRUN', 'angry', "Sixteen stolen Plates weren't enough. Even a dragon smells when a hunter rots inside."),
        SE('Anim/HyperBeam'), flash(255, 180, 80, 230, 18), shake(6, 10, 24),
        MV(SIG, ['dir_fix_on', {'jump': [-2, 0]}, 'dir_fix_off', {'graphic': ['kneel_SIGRUN', 0, 6, 0]}]), SE('Anim/Slam'), {'wait': 10},
    ] + wakes + [
        S('Prismfall::StageTableau.hide'),
        SE('Cries/RESHIRAM'), MV(RESH, [{'speed': 5}, 'down']), flash(255, 245, 225, 210, 10), shake(6, 11, 12), {'wait': 8},
        IF('Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)', [
            {'tone': [-10, -16, -20, 90, 24]},
            *[c for op, back in ((150, 210), (90, 160), (50, 0)) for c in (SE('Anim/Fire1'), fade_to(RESH, op, back, each=3), {'wait': 3})],
            {'wait': 16},
            MV('player', ['through_on', 'left', 'up 4', 'turn_right', 'through_off']), {'wait': 8},
            SE('Rock Smash'), shake(3, 9, 8), MV(DRACO, ['through_on', 'dir_fix_on', {'jump': [0, 0]}, 'wait 4', {'jump': [-1, 0]}, {'opacity': 0}]),
            SE('Mining item get'), {'tone': [-46, -44, -34, 110, 30]}, {'wait': 30},
            MV(SIG, ['turn_right']),
            P('SIGRUN', 'sad', "My father's down on those dunes. They're burning. You aren't even going to look."),
            MV('player', ['through_on', 'down 4', 'through_off']),
            P('SIGRUN', 'neutral', "All seventeen, then. Pilgrim Pass is open. I told them to step aside so some live."),
            MV('player', ['right', 'down', 'down', 'down']),
        ] + BLACK + DONE + FADEIN),
    ]
    scene = [IF('$game_variables[167] == 1', [IF(RUIN, ruin, canon)])]
    t = strips('RB White-Flame altar', [(x, 14) for x in (15, 16, 17, 18, 19, 20)], AT(1), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    brief_only = NOT_RUIN + ' && !map_flag(:rb_ch18_wyrmscar_brief)'
    return [
        actor(SIG_E, (18, 16), 'SIGRUN', 'right', cond=AT(1), until=AT(2), opacity=255, only=brief_only),
        actor(RUNNER_E, (20, 16), 'trainer_ASHKAAR_EMBER_RIDER', 'left', cond=AT(1), until=AT(2), opacity=255, only=brief_only),
    ] + brief_strips + [
        ev(SIG, (16, 11), page([]), page(scene, 'SIGRUN', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
    ] + t + [
        actor(RESH, (19, 7), 'pfw_reshiram', 'down', cond=AT(1), until=AT(2), step=True),
        actor(DRACO, (19, 10), 'pf_g14_plate', 'left', cond=AT(1), until=AT(2), opacity=255),
    ]


# ---- 920: Rimed Sands: Scenes 18.2-18.5 ------------------------------------------------------------------------------
GLASS_ROWS = {22: (22, 26), 23: (19, 28), 24: (19, 29), 25: (19, 29), 26: (19, 29), 27: (19, 28), 28: (21, 27)}
FLOOD_ROWS = {23: -1, 24: 0, 25: 1, 26: 0, 27: -1}


def ground():
    was = np.load(os.path.join(SL.HERE, 'data', 'raw', '920.npy'))
    P1 = W.P1
    solid = {(20, 25)}
    def shape(mask, x, y): return W.NB2AUTO[W.CK.nbits(mask, x, y)]
    g = np.zeros(was.shape[1:], bool)
    for y, (x0, x1) in GLASS_ROWS.items(): g[y, x0:x1 + 1] = True
    glass = []
    for y, x in np.argwhere(g):
        n, top = shape(g, x, y), 0
        fill = P1('gd_g%d' % ((x * 3 + y * 5) % 4))
        if n == 0 and (x * 7 + y * 3) % 5 == 0: top = P1('gd_sheen%d' % ((x + y) % 2))
        if (x, y) in solid: glass.append((x, y, fill, int(was[1, y, x]), 0))
        elif n == 0: glass.append((x, y, fill, 0, top))
        else: glass.append((x, y, 336, P1('gd_floor_%02d' % n), 0))
    flood = []
    for front in (19, 20, 21, 22, 23):
        f = np.zeros_like(g)
        for y, d in FLOOD_ROWS.items(): f[y, 17:front + d + 1] = True
        cells = []
        for y, x in np.argwhere(f):
            n = shape(f, x, y)
            if x <= 18: continue
            if (x, y) not in solid: cells.append((x, y, 336, P1('gd_flood_%02d' % n), 0))
            elif n == 0: cells.append((x, y, P1('gd_flood_00'), int(was[1, y, x]), 0))
        flood.append(cells)
    return glass, flood, was


def lay(cells):
    rows = ['[%d, %d, %d, %d, %d]' % tuple(int(v) for v in c) for c in cells]
    lines = [', '.join(rows[i:i + 4]) for i in range(0, len(rows), 4)]
    return S('d = $game_map.data\n[' + ',\n '.join(lines) + '].each { |x, y, a, b, c| d[x, y, 0] = a; d[x, y, 1] = b; d[x, y, 2] = c }')


def tiles(*cells):
    return S('d = $game_map.data\n' + '; '.join('d[%d, %d, %d] = %d' % tuple(int(v) for v in c) for c in cells))


def banner(kind, x, y):
    top, mid = {'ashkaar': (23006, 23007), 'isenmar': (23009, 23010), 'bone': (23011, 23012)}[kind]
    return [(x, y - 2, 2, top), (x, y - 1, 2, mid), (x, y, 2, 23008)]


ROWS = (23, 24, 25, 26)
ICE = [('RB Isenmar %s %d (Dunes)' % (r, y - 22), r, y) for y in ROWS for r in ('front', 'rear')]
ASH = [('RB Ashkaar %s %d (Dunes)' % (r, y - 22), r, y) for y in ROWS for r in ('front', 'rear')]
TES, SGR, KAEL, YRSA = ('RB %s (Dunes)' % n for n in ('Tessa', 'Sigrun', 'Ember-Marshal Kael', 'Flood-Marshal Yrsa'))
AST, BRA, HRO, WHITE = ('RB %s (Dunes)' % n for n in ('Astrid', 'Brann', 'Hrothgar', 'Reshiram'))
SLEDS = ['RB Sled %d (Dunes)' % i for i in (1, 2)]
FOLK = ['RB Evacuee %d (Dunes)' % i for i in (1, 2, 3)]
FIRE, SEA, SPRAY = ['RB Fire %d (Dunes)' % i for i in (1, 2, 3)], ['RB Flood %d (Dunes)' % i for i in range(1, 8)], 'RB Spray (Dunes)'
GLASS = 'RB Glass (Rimed Sands)'
FLAMELIGHT = S('n = PBDayNight.isNight? ? 62 : 6\n$game_screen.start_tone_change(Tone.new(n + 8, n + 4, n, 0), 40)')

# ---- Scene 18.4: The Rimed Sands Campfire & Pre-Festival Mirror (Section 1B) -----------------------------------------
CAMP = {
    'MILA':  ('RB Mila (Camp)',  (23, 19), 'left'),
    'ROMAN': ('RB Roman (Camp)', (21, 19), 'right'),
    'REID':  ('RB Reid (Camp)',  (21, 19), 'right'),
    'TESSA': ('RB Tessa (Camp)', (23, 18), 'left'),
}


def camp():
    MIL, ROM, REI, TESS = (CAMP[k][0] for k in ('MILA', 'ROMAN', 'REID', 'TESSA'))
    roman, no_tessa = 'pf_chose?(:ch8_reids_bridge, :turn_in)', 'Prismfall::Tallies.tessa_splits?'
    here = lambda n: MV(n, [{'opacity': 255}], False)
    eat = lambda who: IF(
        no_tessa,
        [P('MILA', 'happy', "Sit down, %s. Eat one before tomorrow ruins everyone's appetite." % who)],
        [P('TESSA', 'neutral', "Sit down, %s. Eat one before tomorrow ruins everyone's appetite." % who)],
    )
    salt = "...Pass the salt. Don't look at me like that, \\PN."

    with_roman = [
        IF(no_tessa, [P('MILA', 'smug', "Spite. Same thing keeping Roman awake over those match brackets.")],
           [P('TESSA', 'deadpan', "Spite. Same thing keeping Roman awake over those match brackets.")]),
        P('ROMAN', 'deadpan', "Someone has to read Harlan's tapes while you lot roast salted tubers."),
        eat('Roman'), MV(ROM, [{'jump': [0, 0]}]), {'wait': 16},
        P('ROMAN', 'neutral', salt), {'wait': 24},
        P('MILA', 'sad', "There's one over. I keep doing one for Reid."),
    ]
    with_reid = [
        P('REID', 'happy', "Spite. It's got to be spite. It's in my socks and I haven't taken my boots off."),
        eat('Reid'), MV(REI, [{'jump': [0, 0]}]), {'wait': 16},
        P('REID', 'neutral', salt), {'wait': 24},
        IF(no_tessa, [P('MILA', 'sad', "There's one over. I keep doing one for Tessa.")]),
    ]

    # Brann's canteen Heat Rotom comedy beat (pays off REVIEW 76.5)
    rotom_beat = [
        {'wait': 14},
        P('MILA', 'deadpan', "Brann lent us his canteen Heat Rotom for the pot. It glares like I owe it coal."),
        IF(roman,
           [P('ROMAN', 'smug', "Compliment its simmer. Brann says it burns the carrots if nobody praises the crust.")],
           [P('REID', 'happy', "Compliment its simmer! Brann swore it scorched his last stew out of pure offense.")]),
    ]

    # Interactive Campfire Mirror (Section 1B: 3 factual deeds, 2 disagreeing friends, +2 :ch18_fire choice)
    def mirror_choice(cur_lead, is_roman):
        others = [b for b in ('people', 'sums', 'land') if b != cur_lead]
        labels = {
            'people': "No. Tomorrow I put the people in front of me first.",
            'sums':   "No. Tomorrow somebody has to make the hard call.",
            'land':   "No. Tomorrow nobody gets to own Velmora's answer.",
        }
        confirm_cost = {
            'people': (
                [P('MILA', 'sad', "Careful, \\PN. Sprint in front of every blow and you'll miss who falls behind you.")]
                if is_roman else
                [P('REID', 'sad', "Easy to say till two roofs drop at once. You can't catch everyone by yourself.")]
            ),
            'sums': (
                [P('MILA', 'angry', "Keep tallying people like firewood, \\PN, and watch who answers your knock.")]
                if is_roman else
                [P('REID', 'angry', "Numbers look clean on paper until it's your own block sitting in the dark.")]
            ),
            'land': (
                [P('MILA', 'serious', "Walking away from the helm sounds noble till winter hits and no one pulls the rope.")]
                if is_roman else
                [P('REID', 'deadpan', "Kicking every lock off is half the job. Somebody still has to patch the hinge.")]
            ),
        }
        defy_act = {
            'land': [
                SE('Anim/Fire1'), {'wait': 10},
                P('MILA', 'shocked', "Did you just drop your League Challenger ribbon straight into the brazier ash?!")
                if not is_roman else
                P('ROMAN', 'shocked', "Dropping your League ribbon into the ash? Bold. Now enter Crownhaven unbadged."),
            ],
            'sums': [
                SE('GUI storage pick up'), {'wait': 8},
                P('MILA', 'sad', "Already grabbing Harlan's advance watch clipboard... fine. Go walk the perimeter.")
                if not is_roman else
                P('ROMAN', 'deadpan', "Picking up Harlan's watch clipboard before sunrise? You skip the Plaza huddle then."),
            ],
            'people': [
                P('MILA', 'surprised', "Giving Sigrun's vanguard seat to the evacuee sleds? You'll hit the gate soaked and late.")
                if not is_roman else
                P('ROMAN', 'deadpan', "Yielding the dawn vanguard seat to the evacuee sleds? You'll reach the gate half-frozen."),
            ],
        }
        if is_roman:
            defy_lines = [
                P('ROMAN', 'deadpan', "Easy to say over a tin of stew, \\PN. Eleven chapters don't flip on one sentence."),
                P('ROMAN', 'smug', "Prove me wrong on Crownhaven's marble tomorrow. I'm taking my bedroll off this ridge."),
                MV(ROM, ['through_on', {'speed': 4}, 'down 3', {'opacity': 0}]),
            ]
        else:
            defy_lines = [
                P('MILA', 'serious', "Easy to say over a warm bowl, \\PN. Folks judge by your boots, not midnight oaths."),
                P('MILA', 'sad', "Mean it upstairs tomorrow. I'm walking the sled line till dawn. Keep the fire."),
                MV(MIL, ['through_on', {'speed': 4}, 'down 3', {'opacity': 0}]),
            ]
        tessa_cap = IF(no_tessa, [], [
            P('TESSA', 'deadpan', "Talk's cheap by a brazier. Get some sleep before Crownhaven puts you on the scales."),
        ])
        confirm_branch = [S('pf_choose(:ch18_fire, :%s)' % cur_lead)] + confirm_cost[cur_lead] + [tessa_cap]
        defy_branches = [
            [S('pf_choose(:ch18_fire, :%s)' % target), S('pfm_set(:rb_ch18_fire_defied)')]
            + defy_act[target] + defy_lines + [tessa_cap]
            for target in others
        ]
        return CH(
            ["That's who I've been. I'm not changing now.", labels[others[0]], labels[others[1]]],
            [confirm_branch, defy_branches[0], defy_branches[1]],
            cancel=0,
        )

    def roman_mirror():
        by_lead = {
            'people': [
                P('ROMAN', 'deadpan', "See the pattern? Somebody's bleeding on the floor, and you throw your whole plan out."),
                P('MILA', 'happy', "Good! If Crownhaven had more folks like that, half these towns wouldn't be in tents."),
                IF(no_tessa, [], [P('TESSA', 'neutral', "Until Orin drops two fires at once and makes you pick which friend gets left.")]),
            ],
            'sums': [
                P('ROMAN', 'smug', "Clean pattern, \\PN. You swallow the ugly bill today so tomorrow doesn't collapse."),
                P('MILA', 'angry', "You call that clean?! Ask the folks whose roofs dropped while you worked the math!"),
                IF(no_tessa, [], [P('TESSA', 'deadpan', "Sounds a little too tidy for my taste. Just make sure you don't sound like Orin.")]),
            ],
            'land': [
                P('ROMAN', 'deadpan', "Notice what you keep doing? You break the cage and refuse to take the keys yourself."),
                P('MILA', 'neutral', "Maybe nobody should sit on that chair. Maybe towns were meant to run their own stoves."),
                IF(no_tessa, [], [P('TESSA', 'smug', "Gutsy call in a storm. Let's see if the wind plays nice once the bell rings.")]),
            ],
        }
        return [
            {'wait': 18},
            P('ROMAN', 'neutral', "Hold on, \\PN. Before we sleep, I've been keeping score since Saltmere."),
            S('Prismfall::Beliefs.say_campfire_deeds(:ROMAN, :deadpan, 3)'),
            IF('Prismfall::Beliefs.lead == :people', by_lead['people'] + [mirror_choice('people', True)],
               [IF('Prismfall::Beliefs.lead == :sums', by_lead['sums'] + [mirror_choice('sums', True)],
                   by_lead['land'] + [mirror_choice('land', True)])]),
        ]

    def mila_mirror():
        by_lead = {
            'people': [
                P('MILA', 'serious', "Every time a door slammed, \\PN, you ran straight for the folks stuck inside."),
                P('REID', 'deadpan', "Yeah, and twice it cost us a Plate. I get why, I just worry when the bill lands."),
                IF(no_tessa, [], [P('TESSA', 'neutral', "At least people know whose side you're on. Just don't burn yourself to ash for them.")]),
            ],
            'sums': [
                P('MILA', 'sad', "You keep taking the cold cut, \\PN. Always the larger count, never the nearest face."),
                P('REID', 'neutral', "Hey, somebody had to keep their head while the rest of us swung wild. I can't fault it."),
                IF(no_tessa, [], [P('TESSA', 'deadpan', "Cold nerve wins brackets. Just remember who lives under the roofs you trade away.")]),
            ],
            'land': [
                P('MILA', 'serious', "You won't let anyone own the call, \\PN. Not Orin, not Crownhaven, not even yourself."),
                P('REID', 'angry', "Sounds great till the floor cracks! Sometimes a room needs somebody willing to grab the wheel!"),
                IF(no_tessa, [], [P('TESSA', 'smug', "I actually respect the nerve. Nobody in Velmora turns down a crown twice by accident.")]),
            ],
        }
        return [
            {'wait': 18},
            P('MILA', 'serious', "Wait a second, \\PN. Sitting here, I keep thinking about how you got us this far."),
            S('Prismfall::Beliefs.say_campfire_deeds(:MILA, :neutral, 3)'),
            IF('Prismfall::Beliefs.lead == :people', by_lead['people'] + [mirror_choice('people', False)],
               [IF('Prismfall::Beliefs.lead == :sums', by_lead['sums'] + [mirror_choice('sums', False)],
                   by_lead['land'] + [mirror_choice('land', False)])]),
        ]

    return [
        S('$game_player.moveto(22, 20)'), MV('player', ['turn_up']),
        here(MIL), IF(roman, [here(ROM)], [here(REI)]), IF(no_tessa, [], [here(TESS)]),
        SE('Anim/Fire1'), {'tone': [-46, -52, -8, 30, 26]}, {'wait': 40},
        P('MILA', 'neutral', "Official verdict: Ashkaar sand gets inside sealed canteens. How?"),
        IF(roman, with_roman, with_reid),
    ] + rotom_beat + [
        IF(roman, roman_mirror(), mila_mirror()),
        {'wait': 14},
        IF('pfm?(:rb_ch18_fire_defied) && !(' + roman + ')', [
            P('REID', 'neutral', "Still set extra bowls by your pack, \\PN. Your team didn't pick that fight."),
        ], [
            P('MILA', 'happy', "Set extra bowls by your pack too, \\PN. Let your team eat warm before tomorrow."),
        ]),
        SE('Heal'), {'wait': 16}, S('$player.heal_party'),
    ] + BLACK + [MV(n, [{'opacity': 0}], False) for n in (MIL, ROM, REI, TESS)] + [
        S('$game_player.moveto(22, 21)'), MV('player', ['turn_left']), {'wait': 10},
    ]


def rimed_sands():
    glass, flood, was = ground()
    ceasefire = 'Prismfall::Tallies.astrid_respect?(pfm?(:sq_bone_carters_banner_done))'
    no_tessa = 'Prismfall::Tallies.tessa_splits?'
    MIL, TESS = CAMP['MILA'][0], CAMP['TESSA'][0]

    fly_offer = [
        P('SIGRUN', 'neutral', "My Salamence can fly us straight south to Crownhaven's Coronation Road."),
        P('SIGRUN', 'happy', "Or we can linger here a while if you still have business on the dunes."),
        CH(['Fly with Sigrun to the Coronation Road (Crownhaven)', 'Stay on the Rimed Sands for now'],
           [BLACK + [{'transfer': {'map': 893, 'x': 52, 'y': 50, 'dir': 'up'}}] + FADEIN,
            [P('SIGRUN', 'neutral', "I'll wait by the glass ridge whenever you're ready to fly south.")]], cancel=1),
    ]

    # -- Armies staging helpers --
    def every(host, route, last=True):
        n = len(host)
        return [MV(name, ['through_on'] + route(rank, y), last and i == n - 1) for i, (name, rank, y) in enumerate(host)]
    def march_in(host, inward, wait):
        west = host is ICE
        d, over = ('right', 2) if west else ('left', -2)
        return every(host, lambda rank, y: [
            {'script': 'moveto(%d, %d)' % ((14 if rank == 'front' else 13) if west else (36 if rank == 'front' else 37), y)},
            {'opacity': 255}, 'wait %d' % (1 + (y * 5 + (rank == 'rear') * 3) % 6),
            '%s %d' % (d, 3 if rank == 'front' else 4),
            {'jump': [over, 0]}, '%s %d' % (d, inward + (rank == 'front')),
        ], wait)
    def step(host, how, wait=True): return every(host, lambda rank, y: ['wait %d' % (y - 22)] + how, wait)
    def fall_back(host, n, wait=True): return every(host, lambda rank, y: ['wait %d' % (y - 22), 'dir_fix_on'] + ['backward'] * n + ['dir_fix_off'], wait)
    def go_home(host, wait=True):
        west = host is ICE
        d, over = ('left', -2) if west else ('right', 2)
        return every(host, lambda rank, y: [
            'turn_' + d, 'wait %d' % (2 + (y * 3 + (rank == 'front') * 7) % 9),
            '%s 2' % d, {'jump': [over, 0]}, '%s 4' % d, {'opacity': 0},
        ], wait)

    set_the_stage = [
        S('$game_screen.weather(:None, 0, 0)'),
        MV('player', [{'script': 'moveto(23, 21)'}, 'turn_down']), S('pbScrollMapTo(24, 23, 0)'),
        *[MV(n, [{'opacity': 255}], False) for n in (TES, SGR, *SLEDS, *FOLK)],
        MV(TES, [{'opacity': 255}]),
    ]
    fire_meets_flood = [
        {'tone': [-26, -18, 14, 20, 18]}, {'wait': 18},
        SE('Anim/Earth4'), shake(3, 8, 50), {'wait': 6}, SE('Anim/Water5'),
        *[c for i, cells in enumerate(flood) for c in ([lay(cells)] + ([SE('Anim/Water3')] if i == 2 else []) + [{'wait': 5}])],
        *[MV(n, ['wait %d' % (1 + i // 3), {'opacity': 235}], n == SEA[-1]) for i, n in enumerate(SEA)],
        SE('Cries/RESHIRAM'),
        MV(WHITE, ['through_on', {'script': 'moveto(36, 26)'}, {'opacity': 255}, {'speed': 5}, 'left 4', {'speed': 3}, 'left', 'left']), {'wait': 6},
        SE('Anim/HyperBeam'), flash(255, 245, 215, 190, 10), {'tone': [46, 30, 4, 0, 8]},
        *[c for n in FIRE for c in (MV(n, [{'opacity': 255}], False), {'wait': 1})], MV(SPRAY, [{'opacity': 255}], False),
        shake(6, 11, 60), SE('Anim/Explosion3'),
    ] + [c for d in ('left', 'right', 'right', 'left') for c in (
        [MV(n, ['through_on', 'dir_fix_on', 'walk_anime_off', {'speed': 4}, d], False) for n in (*FIRE, *SEA)]
        + [MV(SPRAY, ['through_on', 'dir_fix_on', {'speed': 4}, d]), {'wait': 7}])] + [
        SE('Anim/Smokescreen'), SE('Anim/Explosion6'), {'tone': [255, 255, 255, 0, 10]}, {'wait': 12},
        lay(glass), *[MV(n, [{'opacity': 0}], False) for n in (*FIRE, *SEA)], MV(SPRAY, [{'opacity': 0}]),
        MV(WHITE, [{'graphic': ['pfw_reshiram', 0, 2, 0]}, {'script': 'moveto(29, 20)'}]),
        S('$game_map.fog_opacity = 190'), {'wait': 8},
        SE('Anim/Ice2'), {'tone': [30, 40, 36, 0, 30]}, {'wait': 24}, SE('Anim/Ice8'),
        S('$game_map.start_fog_opacity_change(24, 90)'), FLAMELIGHT, {'wait': 24},
    ]

    # Step 4 hands cleanly to Scene 18.4 (RB Rimed Sands Camp) then Scene 18.5 (RB Cooling Glass Dawn)
    over = BLACK + [
        lay(glass), S('$game_map.fog_opacity = 24'),
        MV('player', [{'script': 'moveto(22, 21)'}, 'turn_left']), S('pbScrollMapToPlayer(0)'),
        SETV(4),
    ]

    # -- Scene 18.3a: Live Ceasefire (Dominar Hrothgar speaks!) --
    def grounded(y):
        i, a = (next(n for n, r, yy in host if r == 'front' and yy == y) for host in (ICE, ASH))
        i2, a2 = (next(n for n, r, yy in host if r == 'rear' and yy == y) for host in (ICE, ASH))
        stack = [tiles((26, y - 1, 2, 23268), (26, y, 1, 23269))] if y % 2 == 0 else []
        back = ['through_on', 'dir_fix_on', 'backward', 'dir_fix_off']
        return [
            SE('Anim/metal'), MV(a2, back + ['turn_down'], False), MV(i2, back + ['turn_down'], False), MV(a, back, False), MV(i, back),
        ] + stack + [{'wait': 5}]
    red, blue, white = banner('ashkaar', 29, 24), banner('isenmar', 19, 24), banner('bone', 24, 23)
    under = {(x, y): (a, b, c) for x, y, a, b, c in glass}
    def struck(cells): return [(x, y, z, under[(x, y)][z] if (x, y) in under else was[z, y, x]) for x, y, z, _t in cells]
    peace = [
        *march_in(ICE, 1, False), *march_in(ASH, 3, True), tiles(*red), tiles(*blue), SE('Anim/Sword1'),
        *step(ICE, ['right'], wait=False), *step(ASH, ['left']), {'wait': 16},
        MV(AST, ['through_on', {'opacity': 255}, 'right 3', {'jump': [2, 0]}, 'right 4', 'down', 'down', 'turn_right']), {'wait': 6},
        SE('Anim/Ice8'), shake(2, 8, 6), tiles(*white), {'wait': 6}, SE('Anim/Wind1'), {'wait': 20},
        MV(HRO, ['through_on', {'opacity': 255}, 'left 3', {'jump': [-2, 0]}, 'left 5'], False),
        MV(BRA, ['through_on', {'opacity': 255}, 'wait 6', 'left 3', {'jump': [-2, 0]}, 'left 5']), {'wait': 6},
        P('ASTRID', 'happy', "Look at the glass under your boots, Hrothgar! That's what stubborn pride bought us!"),
        P('ASTRID', 'angry', "I'm not bleeding Isenmar kids in this fucking sleet just to feed Orin's Crucible!"),
        MV(BRA, ['turn_right']),
        P('BRANN', 'angry', "Lower your lances, Ashkaar! Look up! Even the White Flame told us to drop the iron!"),
        SE('Cries/RESHIRAM'), *step(ICE, ['turn_up'], wait=False), *step(ASH, ['turn_up'], wait=False), MV(HRO, ['turn_up']), {'wait': 24},
        MV(BRA, ['turn_left']),
        P('BRANN', 'happy', "Both kingdoms march on Crownhaven's Festival, NOT on each other!"),
        *step(ICE, ['turn_right'], wait=False), *step(ASH, ['turn_left']), {'wait': 14},
        *[c for y in ROWS for c in grounded(y)], {'wait': 14},
        MV(HRO, ['turn_right', 'wait 10']), SE('Anim/metal'), tiles(*struck(red)), {'wait': 10}, tiles(*struck(blue)),
        MV(HRO, ['turn_left', 'left']), {'wait': 16},
        P('HROTHGAR', 'deadpan', "Ashkaar does not kneel to snow, Astrid. Nor to Crownhaven's clerks."),
        P('HROTHGAR', 'neutral', "I lower this banner for the White Flame, and for the trainer who didn't blink under it."),
        P('HROTHGAR', 'angry', "Keep your shields off my flanks, Captain. We settle accounts with Orin first."),
        P('SIGRUN', 'happy', "...My father actually lowered his banner. I didn't think I'd live to see it."),
        MV(SGR, ['turn_right']), MV('player', ['turn_left']),
        P('SIGRUN', 'happy', "You saved thousands today, \\PN. Not just by winning battles, by earning their trust!"),
        SE('Cries/RESHIRAM'), MV(WHITE, ['through_on', 'turn_up', {'speed': 4}, 'up 8', {'opacity': 0}], False),
        MV(TES, ['turn_left']), MV('player', ['turn_right']),
        P('TESSA', 'happy', "Looks like the pass to Crownhaven's open after all. Don't keep the Festival waiting."),
        S('$game_self_switches[[$game_map.map_id, %%EV[%s]%%, "A"]] = true' % GLASS),
    ] + over

    # -- Scene 18.3b: Warfront Gauntlet (no ceasefire) --
    ash_waits = IF('pfm?(:rb_ch18_kael_done)', [MV(KAEL, [{'script': 'moveto(29, 21)'}, {'opacity': 255}])] + march_in(ASH, 1, True), march_in(ASH, 3, True))
    sleds_out = [
        *[MV(n, ['through_on', 'wait %d' % (4 * i), 'up 6', {'opacity': 0}], False) for i, n in enumerate((*SLEDS, *FOLK))],
        MV(TES, ['through_on', 'wait 26', 'up 5', {'opacity': 0}]),
    ]
    war = [
        SE('Cries/RESHIRAM'), MV(WHITE, ['through_on', 'turn_up', {'speed': 4}, 'up 7', {'opacity': 0}], False),
        *march_in(ICE, 1, False), ash_waits, SE('Anim/Sword1'), {'wait': 6},
        *[c for k in range(2) for c in ([SE('Anim/Take Down')] + step(ICE, ['right'], wait=False)
                                        + [IF('pfm?(:rb_ch18_kael_done)', [], step(ASH, ['left'], wait=False)), {'wait': 14}])],
        *[MV(n, [{'jump': [0, 0]}], False) for n in FOLK], {'wait': 8},
        P('TESSA', 'angry', "Their flanks are pinching the sleds! Bolt through the center and those civilians get crushed!"),
        MV(SGR, ['turn_right']), MV('player', ['turn_left']),
        P('SIGRUN', 'neutral', "Two marshals on the ridge, \\PN. Do we dig in for the sleds, or force the center?"),
        CH(['Hold the evacuation line with Tessa and Sigrun', 'Push straight through the center line to Crownhaven'],
           [[S('pf_choose(:ch18_front, :hold_line)'),
             IF('!pfm?(:rb_ch18_kael_done)', [
                 P('SIGRUN', 'happy', "That's eighteen-badge nerve! Take Ashkaar's flank while I screen the sleds!"),
                 MV(SGR, ['through_on', 'up', 'right 2', 'turn_down'], False),
                 MV(KAEL, ['through_on', {'opacity': 255}, {'jump': [-2, 0]}, 'left 3', 'turn_left'], False),
                 *player_to(25, 21, 6),
                 N('Ember-Marshal Kael', "Out of the way, runner! Nobody halts Ashkaar's spearhead on glass or snow!"),
                 IF('setBattleRule("field", :GLASS_DUNES); TrainerBattle.start(:ASHKAAR_OFFICER, "Ember-Marshal Kael")', [
                     S('pfm_set(:rb_ch18_kael_done)'),
                     N('Ember-Marshal Kael', "...Tch. Hold the column! That kid just broke our whole spearhead!"),
                     SE('Anim/metal'), *fall_back(ASH, 3, False), MV(KAEL, ['through_on', 'dir_fix_on', 'backward 2', 'dir_fix_off']),
                     S('$player.heal_party'),
                 ]),
             ]),
             IF('pfm?(:rb_ch18_kael_done)', [
                 MV(YRSA, ['through_on', {'opacity': 255}, 'right 2', {'jump': [2, 0]}, 'right', 'turn_right'], False),
                 *player_to(22, 21, 4), MV('player', ['down', 'turn_left']), S('pbScrollMapTo(24, 23, 4)'),
                 N('Flood-Marshal Yrsa', "Ashkaar stalled. Clear the berm or Isenmar's shields push right over you!"),
                 IF('setBattleRule("field", :GLASS_DUNES); TrainerBattle.start(:ISENMAR_OFFICER, "Flood-Marshal Yrsa")', [
                     N('Flood-Marshal Yrsa', "...Hold shields! Let the sleds pass! Even Isenmar knows when it's outmatched."),
                     SE('Anim/metal'), *fall_back(ICE, 2), MV('player', ['turn_up']), *sleds_out, {'wait': 10},
                     MV(YRSA, ['through_on', 'turn_left', 'wait 6', 'left', {'jump': [-2, 0]}, 'left 4', {'opacity': 0}], False),
                     MV(KAEL, ['through_on', 'turn_right', 'wait 10', 'right 2', {'jump': [2, 0]}, 'right 4', {'opacity': 0}], False),
                     *go_home(ICE, False), *go_home(ASH), {'wait': 6},
                     MV(SGR, ['through_on', 'left 2', 'turn_down']), MV('player', ['turn_up']),
                     P('SIGRUN', 'happy', "Every last sled is clear. You held a war-front on grit alone, \\PN."),
                 ] + over),
             ])],
            [S('pf_choose(:ch18_front, :push_through)'),
             MV('player', ['right', 'turn_down'], False),
             P('TESSA', 'shocked', "\\PN, NO! The evacuation berm can't hold without you!"),
             MV('player', ['through_on', {'speed': 5}, 'down 8', {'speed': 3}, 'through_off']), SE('Anim/Take Down'),
             *every(ICE, lambda rank, y: ['wait 4', {'speed': 4}, 'up', 'up', 'right', 'up'], False),
             *every(ASH, lambda rank, y: ['wait 4', {'speed': 4}, 'up', 'up', 'wait 2', 'up'], False),
             S('pbScrollMapTo(24, 21, 5)'),
             SE('Anim/Crash'), flash(255, 210, 170, 230, 10), shake(8, 12, 60), SE('Anim/Explosion3'),
             *every(ICE, lambda rank, y: ['dir_fix_on', {'speed': 5}] + ['left', 'right'] * 3, False),
             *every(ASH, lambda rank, y: ['dir_fix_on', {'speed': 5}] + ['right', 'left'] * 3, False), {'wait': 8},
             *[MV(n, [{'opacity': 0}], False) for n in (*SLEDS, *FOLK, TES, SGR)],
             flash(255, 255, 255, 220, 12), SE('Anim/Explosion6'), {'tone': [90, -30, -60, 60, 12]}, {'wait': 24},
             SE('Anim/Wind5'), *BLACK, {'wait': 16},
             S('Prismfall.game_over(:GO_RB_WARFRONT)')]], cancel=0),
    ]
    def battle_of_dunes(first):
        return [IF('$game_variables[167] == 3 && !' + RUIN, first + set_the_stage + fire_meets_flood + [IF(ceasefire, peace, war)])]

    # -- Scene 18.2: Tessa POV (Interlude 10) + Rimed Sands Medic berm exchange --
    sled = ['RB Sled %d (Evacuation)' % i for i in (1, 2, 3)]
    folk = ['RB Evacuee %d (Evacuation)' % i for i in (1, 2, 3)]
    van = ['RB Vanguard %d (Evacuation)' % i for i in (1, 2, 3)]
    sky = ['RB Sky fire %d (Evacuation)' % i for i in range(1, 9)]
    over_there = 'RB Reshiram (Evacuation)'
    def rattle(n): return [m for _ in range(n) for m in ('up', 'up', {'script': 'self.y_offset = -2'}, 'wait 1', {'script': 'self.y_offset = 0'})]
    tessa = [IF('$game_variables[167] == 2 && pf_interlude?(10)', [
        S('$game_screen.weather(:Blizzard, 3, 0)'), SE('Anim/Wind8'),
        *[MV(n, ['through_on', {'speed': 2}] + rattle(k) + [{'opacity': 0}], False) for n, k in ((sled[0], 5), (sled[1], 7))],
        *[MV(n, ['through_on', {'speed': 2}, 'wait %d' % w, 'up %d' % k, {'opacity': 0}], False) for n, w, k in ((folk[0], 2, 10), (folk[1], 6, 13))],
        S('pfm_fade_in(18)'),
        SE('Strength push'), {'wait': 14}, player_to(23, 24, 6)[0], {'wait': 26}, SE('Strength push'),
        IF('Prismfall::Tallies.tessa_splits?',
           [P('TESSA', 'angry', "Outer resistance, lock this berm! Neither army tramples civilians on my watch!"),
            P('TESSA', 'deadpan', "Don't wait on Crownhaven's heroes to save us. We hold our own ridge right here!")],
           [P('TESSA', 'angry', "Keep those medical sleds rolling west! Drop that crate and you haul it yourself!"),
            P('TESSA', 'happy', "Hold tight! \\PN and Sigrun are coming off Wyrmrest's peak any minute now!")]),
        MV(sled[2], ['through_on', 'up 4'], False), MV(folk[2], ['through_on', 'wait 2', 'up 4'], False), {'wait': 6},
        N('Rimed Sands Medic', "Rear runner cracked on the salt-crust! Two frostbite patients are still strapped in!"),
        P('TESSA', 'angry', "Lash it with a halter rope and keep pulling! Nobody gets dumped on this ridge!"),
        N('Rimed Sands Medic', "Ashkaar torches are coming over the east wall! You can't screen three riders alone!"),
        P('TESSA', 'smug', "Watch me. Get that sled up the trench before I dock your tea ration!"),
        *[MV(n, ['through_on', {'opacity': 255}, {'speed': 4}, 'wait %d' % w, 'left 5', {'jump': [-2, 0]}, 'left %d' % k], False)
          for n, w, k in ((van[0], 0, 5), (van[1], 5, 4), (van[2], 8, 4))],
        {'wait': 30}, {'anim': ['player', 3]}, SE('Anim/Sword1'), {'wait': 12}, MV(folk[2], [{'speed': 4}, 'left', 'left', 'turn_right'], False), {'wait': 10},
        N('Vanguard', "Clear the berm! Ashkaar's spearhead doesn't stop for stray trainers!"),
        S('setBattleRule("field", :GLASS_DUNES); setBattleRule("canLose"); TrainerBattle.start(:ASHKAAR_SOLDIER_M, "Vanguard")'),
        SE('Anim/HyperBeam'), {'wait': 12},
        *[c for i in reversed(range(8)) for c in (MV(sky[i], [{'script': 'moveto(%d, 20)' % (13 + 2 * i)}, {'opacity': 255}], False), {'wait': 1})],
        shake(5, 10, 40), flash(255, 245, 220, 230, 16), {'tone': [40, 30, 14, 0, 10]}, S('$game_screen.weather(:None, 0, 10)'),
        *[MV(n, ['turn_up'], False) for n in van], MV('player', ['turn_up'], False), {'wait': 18},
        *[c for i in reversed(range(8)) for c in (fade_to(sky[i], 150, 60, 0, wait=False, each=1), {'wait': 1})],
        SE('Cries/RESHIRAM'), MV(over_there, ['through_on', {'opacity': 255}, {'speed': 5}, 'left 22', {'opacity': 0}], False), {'wait': 14},
        P('TESSA', 'shocked', "...Reshiram?! Wait, \\PN actually brought the White Flame?!"),
        *[MV(n, ['through_on', {'speed': 4}, 'turn_right', {'jump': [0, 0]}, 'right %d' % k, {'jump': [2, 0]}, 'right 4', {'opacity': 0}], False)
          for n, k in zip(van, (5, 4, 4))],
        MV(sled[2], ['through_on', {'speed': 4}, 'up 5'], False), MV(folk[2], ['through_on', {'speed': 4}, 'up 3', 'turn_down'], False),
        P('TESSA', 'happy', "Everybody down behind the ridge! Here comes the heat!"),
        MV('player', ['through_on', {'speed': 4}, 'up 3', 'turn_down', {'speed': 3}, 'through_off'], False),
    ] + BLACK + [
        S('pf_interlude_end'),
        S('$player.heal_party'),
        SETV(3),
    ] + battle_of_dunes([]))]

    # -- Scene 18.4 controller: Rimed Sands Campfire + Pre-Festival Mirror (runs once at AT(4), Canon-only) --
    camp_scene = [IF('$game_variables[167] == 4 && !' + RUIN + ' && !pfm?(:rb_ch18_camp_done)', [
        S('pfm_set(:rb_ch18_camp_done)'),
    ] + camp() + [
        S('$game_map.need_refresh = true'),
    ])]

    # -- Scene 18.5 controller: Cooling Glass Morning Pre-Flight Debrief (runs once after camp, before fly_offer) --
    dawn_scene = [IF('$game_variables[167] == 4 && !' + RUIN + ' && pfm?(:rb_ch18_camp_done) && !pfm?(:rb_ch18_dawn_done)', [
        {'var': ['STORY_CHAPTER', 19]},
        S('$game_map.need_refresh = true'), {'wait': 1},
        IF(no_tessa, [MV(MIL, [{'opacity': 255}, 'turn_down'], False)], [MV(TESS, [{'opacity': 255}, 'turn_down'], False)]),
        MV('RB Sigrun (Flight)', ['turn_right'], False),
    ] + FADEIN + [
        P('SIGRUN', 'neutral', "Morning, \\PN. Hear that popping sound? Four acres of dune glass cooling in the frost."),
        IF(ceasefire, [
            P('SIGRUN', 'happy', "My father's cooks shared kettle-broth with Astrid's outriders at sunrise. Imagine that."),
            IF(no_tessa,
               [P('MILA', 'happy', "White Banner still snaps over the ridge. Feels good leaving a front quieter than we found it.")],
               [P('TESSA', 'smug', "Two armies packing up without burning a single tent. Might be the weirdest miracle yet.")]),
        ], [
            P('SIGRUN', 'sad', "Both marshals pulled back past the salt flats before dawn. Every medical sled made it west."),
            IF(no_tessa,
               [P('MILA', 'serious', "Bruised shins and cracked axles, sure, but every patient is breathing. That's what counts.")],
               [P('TESSA', 'deadpan', "Bruised flanks, zero dead civilians. Not pretty, \\PN, just enough to reach Crownhaven.")]),
        ]),
        IF('pfm?(:rb_ch18_fire_defied)', [
            IF(no_tessa,
               [P('MILA', 'neutral', "Still standing by what you swore over the pot, \\PN? Good. Crownhaven's waiting.")],
               [P('TESSA', 'neutral', "Still standing by that midnight pivot, \\PN? Save the nerve for the marble floor.")]),
        ]),
        P('SIGRUN', 'neutral', "Hollis closed the Eighteen Gates for inspections. Crownhaven's Festival opens tomorrow."),
        IF(no_tessa, [
            P('MILA', 'happy', "We're riding ahead with Gran's sleds, \\PN! Don't make me wave these cowbells alone!"),
            MV(MIL, ['through_on', {'speed': 4}, 'right 5', {'opacity': 0}]),
        ], [
            P('TESSA', 'happy', "I'm heading up Pilgrim Pass ahead of you. Try not to get lost in the clouds, \\PN."),
            MV(TESS, ['through_on', {'speed': 4}, 'right 5', {'opacity': 0}]),
        ]),
        S('pfm_set(:rb_ch18_dawn_done)'),
        S('$game_map.need_refresh = true'),
    ] + fly_offer)]

    t = strips('RB Glass Dunes front', [(x, 22) for x in (18, 19, 20, 21, 22)], AT(3), battle_of_dunes(BLACK))
    for e in t:
        e['pages'].append(page([], cond=AT(4), through=True))

    def host(rows, base, x, d):
        return [actor(n, (x[rank], y), base + ('F' if (y + (rank == 'rear')) % 2 else 'M'), d, cond=AT(3), until=AT(4)) for n, rank, y in rows]
    a = dict(cond=AT(3), until=AT(4))
    e2 = dict(cond=AT(2), until=AT(3))
    SLEDGE = 'pf_steamline_sledge'
    return [
        ev('RB Tessa POV (Rimed Sands)', (20, 20), page([]),
           page(tessa, cond=INTER10, trigger='autorun'),
           page(HIDE, cond=AT(3))),
        ev('RB Rimed Sands Camp', (16, 15), page([]),
           page([{'comment': 'Condition: ' + NOT_RUIN + ' && !map_flag(:rb_ch18_camp_done)'}] + camp_scene, cond=AT(4), trigger='autorun', through=True),
           page(HIDE, cond={'var': ['STORY_CHAPTER', 20]})),
        ev('RB Cooling Glass Dawn', (17, 15), page([]),
           page([{'comment': 'Condition: ' + NOT_RUIN + ' && map_flag(:rb_ch18_camp_done) && !map_flag(:rb_ch18_dawn_done)'}] + dawn_scene, cond=AT(4), trigger='autorun', through=True),
           page(HIDE, cond={'var': ['STORY_CHAPTER', 20]})),
        ev('RB Sigrun (Flight)', (21, 21), page([]),
           page(fly_offer, 'SIGRUN', 'down', cond={'var': ['STORY_CHAPTER', 19]})),
    ] + t + [
        *[actor(n, at, k, d, cond=AT(4), until={'var': ['STORY_CHAPTER', 20]}, only=NOT_RUIN) for k, (n, at, d) in CAMP.items()],
        ev(GLASS, (14, 0), page([]),
           page([IF('!' + RUIN, [lay(glass)]), {'wait': 1200}], cond=AT(4), trigger='parallel', through=True),
           page([IF('!' + RUIN, [lay(glass), tiles(*white)]), {'wait': 1200}], cond=dict(AT(4), self='A'), trigger='parallel', through=True)),
        *[actor(n, at, SLEDGE, 'up', step=True, opacity=255, **e2) for n, at in zip(sled, ((26, 26), (26, 29), (26, 31)))],
        *[actor(n, at, sp, 'up', opacity=255, **e2) for n, at, sp in zip(folk, ((27, 27), (25, 30), (26, 32)), ('NPC 21', 'NPC 22', 'NPC 20'))],
        *[actor(n, at, 'trainer_ASHKAAR_SOLDIER_' + g, 'left', **e2) for n, at, g in zip(van, ((38, 24), (38, 23), (38, 25)), 'MFM')],
        *[actor(n, (15 + 2 * i, 31), 'pfw_beam_fire', 'left', **e2) for i, n in enumerate(sky)],
        actor(over_there, (35, 21), 'pfw_reshiram', 'left', step=True, **e2),
        actor(TES, (25, 20), 'TESSA', 'down', **a), actor(SGR, (22, 21), 'SIGRUN', 'down', **a),
        *[actor(n, at, SLEDGE, 'left', step=True, **a) for n, at in zip(SLEDS, ((26, 18), (23, 18)))],
        *[actor(n, at, sp, 'down', **a) for n, at, sp in zip(FOLK, ((27, 19), (21, 19), (23, 19)), ('NPC 21', 'NPC 22', 'NPC 20'))],
        *host(ICE, 'trainer_ISENMAR_SOLDIER_', {'front': 14, 'rear': 13}, 'right'),
        *host(ASH, 'trainer_ASHKAAR_SOLDIER_', {'front': 36, 'rear': 37}, 'left'),
        actor(KAEL, (33, 21), 'trainer_ASHKAAR_OFFICER', 'left', **a), actor(YRSA, (15, 22), 'trainer_ISENMAR_OFFICER', 'right', **a),
        actor(AST, (14, 22), 'ASTRID', 'right', **a), actor(HRO, (35, 24), 'HROTHGAR', 'left', **a), actor(BRA, (35, 25), 'BRANN', 'left', **a),
        actor(WHITE, (36, 27), 'pfw_reshiram', 'left', step=True, **a),
        *[actor(n, at, 'pfw_beam_fire', 'left', **a) for n, at in zip(FIRE, ((29, 25), (27, 25), (25, 25)))],
        *[actor(n, at, 'pfw_beam_sea', d, **a) for n, at, d in zip(SEA, ((19, 25), (19, 24), (19, 26), (21, 25), (21, 24), (21, 26), (23, 25)),
                                                                   ('left', 'left', 'left', 'left', 'down', 'down', 'down'))],
        actor(SPRAY, (24, 26), 'pfw_kyogre_rise', 'right', step=True, **a),
    ]
```

---

## SECTION 3: CHAPTER 19 FULL EXPANSION (`mapgen/layouts/story_reboot_ch19.py`)

### Chapter 19 Density Upgrade (`design/DENSITY_STANDARD.md` Floor: `80 lines / 6 scenes / 6 people`)

| Metric (Canon Main Road, excl. Core 084) | Before (`907798eb`) | After (This Scriptbook) | Floor |
| :--- | :---: | :---: | :---: |
| **Unique Canon Spoken Lines** | `39` *(incl. Ilsa on 893)* | **`97`** *(109+ incl. `who_you_become` Ilsa)* | `>= 80` |
| **Distinct Canon Scenes (`>= 4` lines)** | `4` | **`6`** *(7 incl. Ilsa)* | `>= 6` |
| **Unique Canon Speakers** | `6` | **`11`** (`Pilgrim Gate-Warden, Mila, Reid, Roman, Commander Hollis, Hollis, Prof. Larch, Juno, Tessa, Champion Harlan, Stadium Announcer`) | `>= 6` |
| **Five-Friends Companions Present** | `1` (`Juno`, 2 lines) | **`5 / 5`** (`Juno, Mila, Tessa, Reid, Roman`) | `>= 2` |
| **Lines `> 95` Rendered Chars / Invalid Portraits** | `11` / `'serious'` on 3 cast | **`0` / `0`** | `0 / 0` |

### Verified Map Coordinates & Anchor Preservation (`893`, `495`, `491`, Zero Overlap)
- **Scene 19.0 (`893` Coronation Road South Landing):** Directly north of Sigrun's Salamence drop-off `(52, 50)` and `To Ascent Summit` `(49..54, 53)`. Touch strip `[(x, 48) for x in range(47, 57)]` (all 10 tiles walkable `.`, zero events). Actors on verified clear `.` tiles along row `47`: `RB Mila (Landing)` `(50, 47)`, `RB Reid (Landing)` / `RB Roman (Landing)` `(52, 47)`, `RB Pilgrim Gate-Warden (Landing)` `(54, 47)` (clearing `(49, 47)` R7 Plaque and `(53, 47)` R7 Torchbearer, leaving `(51, 47)` open straight to the gate at `(51, 46)`). All Canon-only (`NOT_RUIN`).
- **Scene 19.1 (`893` Eighteen Gates):** Preserves Claude's exact `(51, 14)`, `(49..54, 16)`, `pose_HOLLIS`, `Ferry Foghorn`, `(49, 14)` `RB Hollis stood aside`, Ruin Last Alliance (`Astrid / Hollis / Juno`), AND preserves `"The Eighteen Gates are open, Challenger"` verbatim for `story_zzz_who_you_become.py:744`!
- **Scene 19.1b (`893` Top of Steps):** Keeps `(45, 15)` `RB Prof. Larch` and `(46, 15)` `RB Juno`, adds `(47, 15)` `RB Tessa (Coronation steps)` (verified `.` tile, zero overlap, `NOT_RUIN`), expanding the check-in to 12 lines with warm vs. split Tessa.
- **Scene 19.2a (`495` Processional Plaza Challengers' Huddle):** Mandatory Canon touch strip `[(x, 20) for x in (23, 24, 25, 26, 27)]` across the unavoidable 5-tile marble stair (`x=23..27`, walls at `x<=22, x>=28`), safely clear of `RB Basilica steps (Ruin)` (`y=17`) and `RB Arena Herald` (`23, 23`). Actors on verified `.` tiles: `RB Juno (Huddle)` `(24, 18)`, `RB Mila (Huddle)` `(26, 18)`, `RB Tessa (Huddle)` `(23, 19)`, `RB Reid (Huddle)` / `RB Roman (Huddle)` `(27, 19)` (`AT(1)`, `NOT_RUIN && !map_flag(:rb_ch19_huddle_done)`, hide at `AT(2)`).
- **Scene 19.2b (`495` Harlan & Zygarde Eve Bench):** Preserves `(25, 15)` `RB Harlan` and `(26, 15)` `RB Zygarde`, Ruin steps `(23..26, 17)`, AND preserves `"Whatever happens when that bell rings tomorrow"` verbatim for `story_zzz_festival_web.py:34` (`LAST_ON_THE_BENCH`)!
- **Scene 19.3 (`491` Altar Stage):**
  - **Critical `story_zzz_festival_web.py` safeguard:** `story_zzz_festival_web.py:63` overwrites `c['then']` on any `IF` whose condition string is exactly `'$game_variables[168] == %d' % n`. Therefore both one-shot beats (**Opening Bell** and **Pre-Final Breath**) sit as **sibling `IF` blocks immediately BEFORE** the four exact `$game_variables[168] == n` checks, so re-running `story_zzz_festival_web.py` leaves both beats 100% untouched!
  - Inside `final` (`web(4, [...])`), preserves `"Velmora has a new Champion"` verbatim for `run_who_you_become.rb:332`!

### Drop-In Python Code (`mapgen/layouts/story_reboot_ch19.py`)

```python
"""Story reboot, Chapter 19 "The Eighteen Gates & The Festival of Champions": expanded Canon (v8)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, FLASH, SHOW, GONE, BUBBLE, TURN, WALK, extra
from story_reboot_ch15 import NOT_RUIN, IS_RUIN

TAG = 'reboot_ch19'
STEP = 'RB_CH19_STEP'
NAMES.update({
    'LARCH': 'Prof. Larch', 'HOLLIS': 'Commander Hollis', 'ASTRID': 'Captain Astrid',
    'JUNO': 'Juno', 'HARLAN': 'Champion Harlan',
    'TESSA': 'Tessa', 'MILA': 'Mila', 'REID': 'Reid', 'ROMAN': 'Roman',
})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}
CH19 = {'var': ['STORY_CHAPTER', 19]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]
TO_CHAPTER_20 = [SETV(5), {'var': ['STORY_CHAPTER', 20]}]


def fight(call, field='PRISM_ARENA', looks=''):
    return (
        'EliteBattle.set(:nextBattleBack, PrismfallEBDX.environment_for(:%s)) if defined?(PrismfallEBDX) && defined?(EliteBattle); ' % looks
        if looks else ''
    ) + 'setBattleRule("field", :%s); TrainerBattle.start(%s)' % (field, call)


# ---- 893: The Coronation Road: Scenes 19.0 (South Landing), 19.1 (Eighteen Gates), 19.1b (Top of Steps) ------------
HOL, AST_G, JUN_G = ('RB %s (Eighteen Gates)' % n for n in ('Hollis', 'Astrid', 'Juno'))
MIL_L, REI_L, ROM_L, WDN_L = (
    'RB Mila (Landing)', 'RB Reid (Landing)', 'RB Roman (Landing)', 'RB Pilgrim Gate-Warden (Landing)'
)
LAR, JUN, TES_S = (
    'RB Prof. Larch (Coronation steps)', 'RB Juno (Coronation steps)', 'RB Tessa (Coronation steps)'
)


def coronation_road():
    roman = 'pf_chose?(:ch8_reids_bridge, :turn_in)'
    no_tessa = 'Prismfall::Tallies.tessa_splits?'

    # -- Scene 19.0: South Landing Arrival (Canon-only, mandatory strip y=48 north of landing 52,50) --
    landing = [IF('$game_variables[168] == 0 && !' + RUIN + ' && !pfm?(:rb_ch19_landing_done)', [
        S('pfm_set(:rb_ch19_landing_done)'),
        *WALK(51, 48, 'up', first='x'),
        TURN(WDN_L, 'left', wait=False), TURN(MIL_L, 'down'),
        N('Pilgrim Gate-Warden', "Eighteen Warden seals, stamped clean! Welcome to Coronation Road, Challenger."),
        IF('pfm?(:rb_ch18_fire_defied) && pf_chose?(:ch18_fire, :land)', [
            N('Pilgrim Gate-Warden', "No League ribbon on your coat? Bold. Entering the Festival unbadged, Challenger."),
        ]),
        IF('pfm?(:rb_ch18_fire_defied) && pf_chose?(:ch18_fire, :people)', [
            N('Pilgrim Gate-Warden', "Mud to the knees! Gave your vanguard seat to the evacuee sleds, didn't you?"),
        ]),
        N('Pilgrim Gate-Warden', "Banners from all seven kingdoms have been climbing these steps since first bell."),
        IF('Prismfall::Tallies.astrid_respect?(pfm?(:sq_bone_carters_banner_done))', [
            N('Pilgrim Gate-Warden', "Even Ashkaar and Isenmar delegates shared a tea stall without drawing a single Ball."),
        ], [
            N('Pilgrim Gate-Warden', "Even Ashkaar and Isenmar delegates kept their hands off their belts inside the arch."),
        ]),
        MV(MIL_L, [{'jump': [0, 0]}]),
        P('MILA', 'happy', "\\PN! Thought Sigrun's Salamence dropped you in the orchard! Help me with this sack!"),
        SE('Anim/metal'),
        N('Pilgrim Gate-Warden', "Hold on, miss. That flour-sack just clanged like a bronze foundry bell."),
        P('MILA', 'blush', "Gran's dense rye loaves! Lots of crust! Don't shake the sack, sir!"),
        P('MILA', 'happy', "Plus two tins of pine-tar tea for the wait. Half of Frostwick is already up in row three!"),
        IF(roman, [
            TURN(ROM_L, 'down'),
            P('ROMAN', 'deadpan', "Save the customs comedy for the plaza, Mila. We have bigger news up top."),
            P('ROMAN', 'neutral', "I checked the registration board at dawn. Orin's box seats are still empty."),
            P('ROMAN', 'smug', "Either the Director slept in, or he's saving his speech for the final bell."),
        ], [
            TURN(REI_L, 'down'),
            P('REID', 'happy', "Hah! Made it in one piece, \\PN! Mina's already staked out row three in the stands!"),
            P('REID', 'neutral', "Every road from Saltmere to Rimeholt poured straight onto this hill today."),
            P('REID', 'smug', "Feels wild, huh? Same boots that stepped off Edda's plank, climbing Crownhaven."),
        ]),
        TURN(WDN_L, 'down'),
        N('Pilgrim Gate-Warden', "One warning before you take the upper stairs, Challenger. Commander Hollis is up there."),
        N('Pilgrim Gate-Warden', "Dismissed every single trooper at sunrise. He's standing under the arch completely alone."),
        P('MILA', 'serious', "Alone? No barricades, no sirens? Then he's waiting specifically for you, \\PN."),
        IF(roman, [
            P('ROMAN', 'neutral', "Go clear the gate, \\PN. We'll meet you and Juno at the Plaza steps."),
            MV(ROM_L, ['through_on', {'speed': 4}, 'left', 'up 4', {'opacity': 0}], wait=False),
        ], [
            P('REID', 'happy', "Show Hollis what eighteen badges look like! We'll wait up by the Plaza!"),
            MV(REI_L, ['through_on', {'speed': 4}, 'left', 'up 4', {'opacity': 0}], wait=False),
        ]),
        MV(MIL_L, ['through_on', {'speed': 4}, 'right', 'up 4', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    land_strips = strips('RB Coronation landing', [(x, 48) for x in range(47, 57)], CH19, landing)
    for e in land_strips:
        e['pages'].append(page([], cond=AT(1), through=True))

    # -- Scene 19.1: Eighteen Gates: Hollis's Final Honorable Stand (Canon) & Last Alliance (Ruin) --
    canon = [
        *WALK(51, 16, 'up', first='x'),
        MV(HOL, [{'graphic': ['pose_HOLLIS', 0, 2, 1]}, 'wait 5', {'graphic': ['pose_HOLLIS', 0, 2, 3]}, 'wait 5', {'graphic': ['HOLLIS', 0, 2, 0]}]),
        {'wait': 8},
        P('HOLLIS', 'neutral', "Alone this time, \\PN. No charter, no sirens. Just one soldier keeping an old vow."),
        P('HOLLIS', 'sad', "Ten years I stood between seven kingdoms and winter dark. I signed every ugly order."),
        P('HOLLIS', 'neutral', "You didn't flinch at Verdance, or under the whale-ribs. That tells me plenty."),
        TURN(HOL, 'up'), {'wait': 10},
        P('HOLLIS', 'neutral', "Orin trusts a bound Jewel to keep Velmora standing. You trust Velmora on its own."),
        TURN(HOL, 'face_player'),
        P('HOLLIS', 'deadpan', "No paperwork today. If your conviction has real steel behind it, prove it here."),
        MV(HOL, ['down']), MV('player', ['dir_fix_on', 'down', 'dir_fix_off']),
        P('HOLLIS', 'angry', "Beat me at these gates, then earn the right to speak on the Festival floor!"),
        IF(fight(':COMMANDER_HOLLIS, "Hollis", 3', 'MOUNTAIN', 'CITY'), [
            P('HOLLIS', 'deadpan', "...Clean victory. Not a wasted turn, and not one move thrown out of anger."),
            P('HOLLIS', 'neutral', "My men wanted a wall at these stairs. You just proved Velmora needed a door."),
            {'wait': 10},
            MV(HOL, ['through_on', 'up', 'left 2', 'turn_right', 'wait 6', {'graphic': ['pose_HOLLIS', 0, 2, 3]}]),
            {'wait': 14},
            SE('Ferry Foghorn'), SHAKE(2, 4, 24), MV(HOL, [{'graphic': ['HOLLIS', 0, 6, 0]}, 'face_player']),
            # Anchor preserved verbatim for story_zzz_who_you_become.py:744!
            P('HOLLIS', 'happy', "The Eighteen Gates are open, Challenger. Go win the Festival and prove me wrong."),
            SETV(1),
        ]),
    ]
    ruin = [
        IF('!pfm?(:rb_ch19_ruin_tag_done)', [
            *WALK(51, 17, 'up', first='x'), {'wait': 10}, SHAKE(1, 4, 30),
            MV(AST_G, ['down', 'turn_down'], wait=False), MV(HOL, ['down', 'turn_down']), {'wait': 8},
            TURN(AST_G, 'right', wait=False), TURN(HOL, 'left'),
            P('ASTRID', 'deadpan', "Ten years clashing across your barricades, Hollis. Strange place to share cover."),
            P('HOLLIS', 'deadpan', "Don't get used to it, Captain. My boots still outrank yours."),
            P('ASTRID', 'neutral', "Live past \\PN first, Commander. Then we'll argue rank."),
            TURN(AST_G, 'down', wait=False), TURN(HOL, 'down'),
            P('ASTRID', 'angry', "You drained seven kingdoms and didn't blink while refugees burned on the dunes!"),
            MV(JUN_G, ['down', 'turn_down']),
            P('JUNO', 'sad', "Please, \\PN. For the kid who stepped off Edda's ferry, stop right here!"),
            IF(fight(':COMMANDER_HOLLIS, "Hollis", 4, :CAPTAIN_ASTRID, "Astrid", 2', 'MOUNTAIN', 'CITY'), [
                S('pfm_set(:rb_ch19_ruin_tag_done)'),
                SE('Player bump'),
                MV(AST_G, ['dir_fix_on', 'left', 'dir_fix_off', 'turn_right'], wait=False),
                MV(HOL, ['dir_fix_on', 'up', 'dir_fix_off', 'turn_down']), TURN(JUN_G, 'left'),
                P('ASTRID', 'sad', "...Hold the arch, Juno... don't let them pass..."),
                MV(JUN_G, ['left', 'turn_down']),
                S('$player.heal_party'),
            ]),
        ]),
        IF('pfm?(:rb_ch19_ruin_tag_done)', [
            P('JUNO', 'angry', "You broke every town we crossed together. If nobody else can stop you, I have to try!"),
            IF(fight(':RIVAL_JUNO, "Juno", 8', 'MOUNTAIN', 'CITY'), [
                MV(JUN_G, ['through_on', 'dir_fix_on', 'up', 'right', 'dir_fix_off', {'graphic': ['kneel_JUNO', 0, 8, 0]}]), {'wait': 10},
                P('JUNO', 'sad', "...I'm sorry, Velmora..."),
                P('HOLLIS', 'deadpan', "...Gods help Crownhaven."),
                {'wait': 20}, MV('player', ['through_on', 'up 4', {'opacity': 0}]), *BLACK, SETV(1),
                S('$game_player.moveto(51, 13); $game_player.opacity = 255; $game_player.through = false'), *FADEIN,
            ]),
        ]),
    ]
    scene = [IF('$game_variables[168] == 0', [IF(RUIN, ruin, canon)])]

    # -- Scene 19.1b: Top of Steps: Larch, Juno & Tessa Check-In (Canon, expanded to 12 lines) --
    puffed = [IF('pfm?(:rb_ch19_steps)', [
        P('LARCH', 'happy', "Go on, go on. I'll catch you up. I always catch up."),
    ], [
        TURN(LAR, 'right', wait=False), TURN(JUN, 'left', wait=False), TURN(TES_S, 'left'),
        P('LARCH', 'sad', "Twelve flights of marble. Whoever built Crownhaven hated knees."),
        P('JUNO', 'happy', "You climbed Ironreach's shaft in wool boots, Professor. Don't play fragile."),
        P('LARCH', 'neutral', "That was science. This is a parade. Look at \\PN, though."),
        TURN(JUN, 'face_player', wait=False), TURN(LAR, 'face_player', wait=False), TURN(TES_S, 'face_player'), {'wait': 14},
        P('JUNO', 'happy', "Barely even winded. Makes the rest of us look old."),
        IF(no_tessa, [
            P('TESSA', 'deadpan', "Don't grin at me, \\PN. I'm up here watching Orin's doors, not cheering."),
            P('TESSA', 'neutral', "Not one Directorate clerk has come above ground since dawn. Too quiet."),
        ], [
            P('TESSA', 'smug', "Beat Hollis in his dress coat and didn't even scuff your collar. Show-off."),
            P('TESSA', 'neutral', "Still no sign of Orin above ground since dawn. Whole Directorate's underground."),
        ]),
        P('JUNO', 'surprised', "Did you see the draw glass yet? Sixteen names, zero byes, wide open top to bottom."),
        P('LARCH', 'happy', "No pre-seeded finals this decade. Whoever earns the dais earns it outright."),
        P('TESSA', 'deadpan', "Get into Processional Plaza before Mila's flour-sack starts chiming in public."),
        P('JUNO', 'happy', "We'll meet you right by the Plaza steps, \\PN!"),
        S('pfm_set(:rb_ch19_steps)'),
    ])]
    watching = lambda n, at, k, d: ev(
        n, at, page([]),
        page([{'comment': 'Condition: ' + NOT_RUIN}] + puffed, k, d, cond=AT(1)),
        page(HIDE, cond={'var': ['STORY_CHAPTER', 20]}),
    )

    t = strips('RB Eighteen Gates approach', [(x, 16) for x in (49, 50, 51, 52, 53, 54)], CH19, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))

    land_only = NOT_RUIN + ' && !map_flag(:rb_ch19_landing_done)'
    return land_strips + [
        extra(WDN_L[3:], (54, 47), 'trainer_WARDGUARD', 'down', CH19, AT(1), cond=NOT_RUIN, hidden=False, through=False),
        extra(MIL_L[3:], (50, 47), 'MILA', 'down', CH19, AT(1), cond=land_only, hidden=False, through=False),
        extra(REI_L[3:], (52, 47), 'REID', 'down', CH19, AT(1), cond=land_only + ' && choice(:ch8_reids_bridge) != :turn_in', hidden=False, through=False),
        extra(ROM_L[3:], (52, 47), 'ROMAN', 'down', CH19, AT(1), cond=land_only + ' && choice(:ch8_reids_bridge) == :turn_in', hidden=False, through=False),
        ev(HOL, (51, 14), page([]), page(scene, 'HOLLIS', 'down', cond=CH19), page(HIDE, cond=AT(1))),
        extra(AST_G[3:], (50, 14), 'ASTRID', 'down', CH19, AT(1), cond=IS_RUIN, hidden=False),
        extra(JUN_G[3:], (52, 14), 'JUNO', 'down', CH19, AT(1), cond=IS_RUIN, hidden=False),
        watching(LAR, (45, 15), 'trainer_PROFESSOR', 'right'),
        watching(JUN, (46, 15), 'JUNO', 'left'),
        watching(TES_S, (47, 15), 'TESSA', 'left'),
        ev('RB Hollis stood aside', (49, 14), page([]),
           page([{'comment': 'Condition: ' + NOT_RUIN},
                 P('HOLLIS', 'neutral', "Go on. I'm off duty."),
                 N('Hollis', "I've been standing here trying to think what one does.")],
                'HOLLIS', 'right', cond=AT(1)),
           page(HIDE, cond={'var': ['STORY_CHAPTER', 20]})),
    ] + t


# ---- 495: Processional Plaza: Scene 19.2a (Challengers' Huddle) & Scene 19.2b (Harlan Eve Bench / Ruin) ------------
HAR_P, ZY_P, ZYC_P = 'RB Harlan (Processional Plaza)', 'RB Zygarde (Processional Plaza)', 'RB Zygarde whole (Processional Plaza)'
JU_H, MI_H, TE_H, RE_H, RO_H = (
    'RB Juno (Huddle)', 'RB Mila (Huddle)', 'RB Tessa (Huddle)', 'RB Reid (Huddle)', 'RB Roman (Huddle)'
)


def processional_plaza():
    roman = 'pf_chose?(:ch8_reids_bridge, :turn_in)'
    no_tessa = 'Prismfall::Tallies.tessa_splits?'

    # -- Scene 19.2a: Pre-Festival Challengers' Huddle (Canon-only, mandatory strip y=20) --
    huddle = [IF('$game_variables[168] == 1 && !' + RUIN + ' && !pfm?(:rb_ch19_huddle_done)', [
        S('pfm_set(:rb_ch19_huddle_done)'),
        *WALK(25, 20, 'up', first='x'),
        TURN(JU_H, 'down', wait=False), TURN(MI_H, 'down', wait=False),
        TURN(TE_H, 'right', wait=False),
        IF(roman, [TURN(RO_H, 'left')], [TURN(RE_H, 'left')]),
        IF('pfm?(:rb_ch18_fire_defied) && pf_chose?(:ch18_fire, :sums)', [
            P('JUNO', 'sad', "Harlan's watch clipboard already... guess you're skipping the pastries for patrol."),
            P('MILA', 'deadpan', "Fine. Go check your perimeter, Champion. We'll see you when the bell rings."),
        ]),
        SE('Anim/metal'), MV(MI_H, [{'jump': [0, 0]}]),
        P('JUNO', 'surprised', "Mila! Your bread loaf just rang in B-flat!"),
        P('MILA', 'happy', "Security took two cowbells at the south arch, so Gran baked six more in a rye loaf!"),
        P('TESSA', 'deadpan', "Frostwick treats contraband like a bake sale. Unbelievable."),
        P('MILA', 'smug', "Dense rye dampens the clapper till you break the crust! Gran tested three batches!"),
        P('JUNO', 'happy', "Try not to slice one on camera, Mila. The Choir ushers already look nervous."),
        P('JUNO', 'neutral', "Verdance's cider cart beat the Choir parade up the hill. My town brought banners too."),
        IF(roman, [
            P('ROMAN', 'smug', "Enjoy the pastries. Sixteen names go on the glass at sunrise, zero seeded byes."),
            P('ROMAN', 'deadpan', "Four straight bouts, \\PN. Anyone in that draw can take the dais if you blink."),
            P('MILA', 'smug', "Hear that, Roman? Means even your neat bracket notes can get flipped in Round One."),
            P('ROMAN', 'neutral', "Then somebody will have to beat six real Pokémon to do it."),
            P('ROMAN', 'deadpan', "If the glass pairs us early, \\PN, don't expect mercy for old ferry memories."),
        ], [
            P('REID', 'happy', "Sixteen names on the glass, four bouts to the top! Nobody gets a free pass tomorrow!"),
            P('REID', 'smug', "Hope the draw puts us on opposite sides till the end, \\PN. Mina wants a show."),
            P('MILA', 'happy', "Speak for yourself, Ferrow! If I draw you first round, I'm ringing every bell!"),
            P('REID', 'shocked', "Hey, don't rattle those near my team! Save the brass for the stands!"),
            P('REID', 'happy', "Whoever pops up opposite me in Round One better pack full restores! I'm swinging first!"),
        ]),
        IF(no_tessa, [
            P('TESSA', 'deadpan', "Keep your heads sharp. We aren't on the same team, \\PN, and I'm still watching Orin."),
            P('TESSA', 'neutral', "Win clean tomorrow, or the Director walks straight out from under this floor."),
        ], [
            P('TESSA', 'neutral', "Laugh now, because Orin's crew is sitting right beneath these flagstones."),
            P('TESSA', 'happy', "Win the bracket cleanly, \\PN. Give all seven kingdoms a match they can't ignore."),
        ]),
        TURN(JU_H, 'up'), {'wait': 10}, TURN(JU_H, 'down'),
        P('JUNO', 'happy', "Look at the eve lanterns along the Basilica wall. Everybody we met made it up here."),
        P('MILA', 'neutral', "One quiet breath before the bell, \\PN. Harlan's sitting right up on that bench."),
        P('JUNO', 'happy', "Go say hello to him before Opening Day. See you in the bracket!"),
        MV(JU_H, ['through_on', {'speed': 4}, 'up 4', {'opacity': 0}], wait=False),
        MV(MI_H, ['through_on', {'speed': 4}, 'up 4', {'opacity': 0}], wait=False),
        MV(TE_H, ['through_on', {'speed': 4}, 'right', 'up 4', {'opacity': 0}], wait=False),
        IF(roman,
           [MV(RO_H, ['through_on', {'speed': 4}, 'left', 'up 4', {'opacity': 0}])],
           [MV(RE_H, ['through_on', {'speed': 4}, 'left', 'up 4', {'opacity': 0}])]),
        S('$game_map.need_refresh = true'),
    ])]
    hud_strips = strips('RB Challengers huddle', [(x, 20) for x in (23, 24, 25, 26, 27)], AT(1), huddle)
    for e in hud_strips:
        e['pages'].append(page([], cond=AT(2), through=True))

    # -- Scene 19.2b: Ruin Basilica Steps & Canon Harlan/Zygarde Eve Bench --
    ruin = [IF(RUIN + ' && $game_variables[168] == 1', [
        *WALK(25, 17, 'up', first='x'), {'wait': 14}, TURN(HAR_P, 'down'),
        SE('Cries/ZYGARDE'), SHAKE(3, 5, 40), FLASH(90, 230, 130, 150, 16), SHOW(ZYC_P, slow=2), {'wait': 14},
        P('HARLAN', 'angry', "I wished you luck in Lumen, kid. Then I watched you throw every friend into the fire!"),
        P('HARLAN', 'sad', "Eighteen badges meant a pact with every town. You turned them into a crowbar."),
        P('HARLAN', 'angry', "Zygarde is the Guardian of Order. Neither of us lets you cross this threshold!"),
        IF(fight(':CHAMPION_HARLAN, "Harlan", 2'), [
            SE('Cries/ZYGARDE'), GONE(ZYC_P, slow=3),
            MV(HAR_P, ['through_on', 'dir_fix_on', 'left', 'dir_fix_off', 'turn_right']), {'wait': 8},
            P('HARLAN', 'sad', "...Zygarde... forgive me... I couldn't hold the door..."),
            SE('Door enter'), SHAKE(2, 3, 30), MV('player', ['through_on', 'up 3', {'opacity': 0}]), *BLACK,
            S('$game_player.moveto(25, 14); $game_player.opacity = 255; $game_player.through = false'),
        ] + TO_CHAPTER_20 + FADEIN),
    ])]
    eve = [IF('!' + RUIN, [
        SE('Cries/ZYGARDE'), MV(ZY_P, [{'jump': [0, 0]}, 'face_player']), {'wait': 8}, TURN(HAR_P, 'face_player'),
        P('HARLAN', 'happy', "Opening Day tomorrow. Twelve years in this coat, and I still never sleep the eve."),
        P('HARLAN', 'neutral', "Remember backstage in Lumen, \\PN? Three badges on your clip, rails humming under us."),
        P('HARLAN', 'sad', "Look at Zygarde here. Resting at ten percent after twelve years stitching Antumbra's seam."),
        P('HARLAN', 'happy', "Still perks up its ears whenever you walk close, though. Better judge of character than me."),
        P('HARLAN', 'neutral', "Every winter Orin drew harder on the Plates, this old partner bled cells to keep us whole."),
        P('HARLAN', 'deadpan', "Orin is waiting directly beneath that marble floor for the final bell to strike."),
        P('HARLAN', 'happy', "Still, I didn't expect you to bring half the continent's noise up these steps."),
        P('HARLAN', 'deadpan', "Fourteen cowbells in row three. Tell Mila her gran's rye loaf fooled nobody at the gate."),
        P('HARLAN', 'happy', "Twelve years Champion, and nothing scares me like Frostwick on a tournament morning."),
        P('HARLAN', 'sad', "Truth is, my knees are glad a new crew is stepping onto that floor tomorrow."),
        IF('pfm?(:rb_ch18_fire_defied)', [
            P('HARLAN', 'neutral', "Heard you argued with your own trail by the fire, \\PN. Folks who never doubt scare me."),
        ]),
        # Anchor preserved verbatim for story_zzz_festival_web.py:34 (LAST_ON_THE_BENCH)!
        P('HARLAN', 'neutral', "Whatever happens when that bell rings tomorrow, you walked this road straight."),
    ], ruin)]

    t = strips('RB Basilica steps (Ruin)', [(x, 17) for x in (23, 24, 25, 26)], AT(1), ruin)
    for e in t:
        e['pages'].append(page([], cond=AT(5), through=True))

    hud_only = NOT_RUIN + ' && !map_flag(:rb_ch19_huddle_done)'
    return hud_strips + [
        extra(JU_H[3:], (24, 18), 'JUNO', 'down', AT(1), AT(2), cond=hud_only, hidden=False, through=False),
        extra(MI_H[3:], (26, 18), 'MILA', 'down', AT(1), AT(2), cond=hud_only, hidden=False, through=False),
        extra(TE_H[3:], (23, 19), 'TESSA', 'right', AT(1), AT(2), cond=hud_only, hidden=False, through=False),
        extra(RE_H[3:], (27, 19), 'REID', 'left', AT(1), AT(2), cond=hud_only + ' && choice(:ch8_reids_bridge) != :turn_in', hidden=False, through=False),
        extra(RO_H[3:], (27, 19), 'ROMAN', 'left', AT(1), AT(2), cond=hud_only + ' && choice(:ch8_reids_bridge) == :turn_in', hidden=False, through=False),
        ev(HAR_P, (25, 15), page([]), page(eve, 'HARLAN', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
        extra(ZY_P[3:], (26, 15), 'Followers/ZYGARDE_1', 'down', AT(1), AT(2), cond=NOT_RUIN, hidden=False, step=True),
        extra(ZYC_P[3:], (25, 14), 'Followers/ZYGARDE', 'down', AT(1), AT(2), cond=IS_RUIN, step=True),
    ] + t


# ---- 491: Altar Stage: Scene 19.3 (Opening Bell, Dynamic Rounds 1-4, Pre-Final Breath & Floor Breach) --------------
def festival():
    no_tessa = 'Prismfall::Tallies.tessa_splits?'

    def next_round(n):
        return [S('$player.heal_party'), SETV(n)] + BLACK + [
            {'transfer': {'map': 491, 'x': 12, 'y': 17, 'dir': 'up'}}] + FADEIN + [{'exit': True}]

    # Sibling one-shot IF blocks sit OUTSIDE `$game_variables[168] == n` so story_zzz_festival_web.py:63 preserves them!
    opening_bell = IF('$game_variables[168] == 1 && !pfm?(:rb_ch19_opening_bell)', [
        S('pfm_set(:rb_ch19_opening_bell)'),
        SE('Bell'), {'wait': 14},
        N('Stadium Announcer', "Welcome, all seven kingdoms, to the decennial Festival of Champions!"),
        N('Stadium Announcer', "Sixteen names on the glass. Four rounds to the dais. Zero byes!"),
        P('HARLAN', 'happy', "Every town from Saltmere to Wyrmrest sent their finest to this marble today."),
        P('HARLAN', 'neutral', "No politics on this floor, challengers. Let your teams answer the bell!"),
        P('HARLAN', 'happy', "Give all seven kingdoms a bracket they remember long after winter breaks!"),
    ])

    prefinal_breath = IF('$game_variables[168] == 4 && !pfm?(:rb_ch19_prefinal_breath)', [
        S('pfm_set(:rb_ch19_prefinal_breath)'),
        IF('Prismfall::FestivalWeb.draw[:foes][3] != :JUNO', [
            P('JUNO', 'happy', "One last match, \\PN! The whole glass dome is shaking from the stands!"),
        ], [
            P('LARCH', 'happy', "One last match, \\PN! Even my knees forgot they hurt watching this draw!"),
        ]),
        IF('Prismfall::FestivalWeb.draw[:foes][3] != :MILA', [
            P('MILA', 'happy', "Frostwick's section nearly lost its roof! Leave nothing in the bag up there!"),
        ], [
            P('LARCH', 'neutral', "Your team carried you through three rounds, \\PN. Breathe once and step up."),
        ]),
        IF('Prismfall::FestivalWeb.draw[:foes][3] != :JUNO', [
            P('JUNO', 'neutral', "Your team got you through three straight rounds, \\PN. Breathe once and step up."),
        ]),
        IF(no_tessa + ' || Prismfall::FestivalWeb.draw[:foes][3] == :TESSA', [], [
            P('TESSA', 'smug', "Fourteen badges ago you couldn't keep dry boots. Go finish the bracket, \\PN."),
        ]),
        N('Stadium Announcer', "Both finalists to the ring! Crownhaven, stand for the Grand Final!"),
    ])

    web = lambda n, won: [IF('Prismfall::FestivalWeb.round(%d)' % n, won)]
    r16, qf, semi = web(1, next_round(2)), web(2, next_round(3)), web(3, next_round(4))
    final = web(4, [
        P('HARLAN', 'happy', "...Magnificent! Every single turn earned cleanly!"),
        # Anchor preserved verbatim for run_who_you_become.rb:332!
        P('HARLAN', 'happy', "Crownhaven, rise to your feet! Velmora has a new Champion!"),
        SE('Earth4'), SHAKE(8, 11, 30), {'wait': 10}, SE('Crash'), FLASH(255, 255, 255, 220, 10),
        MV('player', ['dir_fix_on', 'down', 'dir_fix_off']), SHAKE(8, 12, 40),
        S('Prismfall::FestivalStands.run'),
        *[x for _ in range(3) for x in (SE('Battle buzzer'), FLASH(220, 30, 40, 130, 14), {'wait': 14})],
        P('MILA', 'shocked', "The marble! The whole center ring just split open right under the dais!"),
        IF(no_tessa,
           [P('MILA', 'angry', "Those crimson klaxons are coming from beneath the floor! That's Orin's vault!")],
           [P('TESSA', 'angry', "Red klaxons right under the marble! Orin didn't even wait for the trophy!")]),
        P('HARLAN', 'angry', "Clear the lower stands! \\PN, brace yourself, the Crucible is coming up!"),
        S('$player.heal_party'),
    ] + TO_CHAPTER_20)

    scene = [IF('!' + RUIN, [
        opening_bell,
        prefinal_breath,
        IF('$game_variables[168] == 1', r16),
        IF('$game_variables[168] == 2', qf),
        IF('$game_variables[168] == 3', semi),
        IF('$game_variables[168] == 4', final),
    ])]
    t = strips('RB Festival ring', [(x, 16) for x in (11, 12, 13)], AT(1), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(5), through=True))
    return [
        ev('RB Harlan (Festival dais)', (12, 13), page([]),
           page([P('HARLAN', 'happy', "I'll be waiting by the dais, \\PN. Give Crownhaven a show.")], 'HARLAN', 'down', cond=AT(1)),
           page(HIDE, cond=AT(5))),
    ] + t
```

---

## SECTION 4: REMAINING 5 COMPACT COMPANION-ROTATION BEATS (`Ch 3, 7, 12, 13, 15`)

Closes every remaining single-companion chapter from `design/CONTENT_BY_CHAPTER.md` (with Ch 14 covered by `PF-78` and Ch 19 covered in Section 3 above). Every chapter in the 20-chapter game now reaches **`>= 2` of the five friends**, with zero companion absent for more than 3 chapters. All coordinates below are verified `.` walkable in `MapNNN.rxdata` with **0 collisions** against existing `mapgen/specs/*.yaml` events.

| Ch | Layout File & Map | Added Friend | Verified Coordinates (Zero Collision) | Trigger Window |
| :---: | :--- | :--- | :--- | :--- |
| **3** | `story_reboot_ch3.py` (`160` Ebbmouth) | **+ Reid** (with Mila) | Actors `(40, 21)`, `(41, 21)`; strip `[(38, 23), (39, 23), (40, 23)]` | `AT(3)` -> `AT(4)` (unavoidable 3-wide quay bridge to Tidelock Gym) |
| **7** | `story_reboot_ch7.py` (`240` Cindervault) | **+ Mila** | Actor `(27, 27)`; strip `[(26, 29), (27, 29), (28, 29)]` | `AT(1)` -> `AT(2)` (unavoidable 3-wide stair to Gym 7; closes Mila's Ch 5-9 gap) |
| **12** | `story_reboot_ch12.py` (`340` Lucent) | **+ Roman** | Actor `(30, 17)`; strip `[(30, 18), (31, 18), (32, 18)]` | `AT(1)` -> `AT(2)` (post-Gym 12 walk toward Palace; clear of `(24, 22)` and Ilsa `(34, 18)`) |
| **13** | `story_reboot_ch13.py` (`363` Cragholm Lifts) | **+ Tessa** | Actor `(26, 16)`; strip `[(23, 17), (24, 17), (25, 17)]` | `AT(1)` -> `AT(3)`, `NOT_RUIN` (directly above Counterweight Door `(24, 18)`; sets up Ch 14 Hospice) |
| **15** | `story_reboot_ch15.py` (`400` Cogsworth) | **+ Mila** (with Roman) | Actor `(68, 37)`; strip `[(64, 38), (65, 38), (66, 38), (67, 38)]` | `CH15` (`STEP == 0`) -> `AT(1)`, `NOT_RUIN` (outside Strade Works within sight of Roman `(66, 34)`) |

### 4.1 Ch 3 (`story_reboot_ch3.py`, Map `160` Ebbmouth): `+ Reid` (6 lines)

```python
# Add 'REID': 'Reid' to NAMES in mapgen/layouts/story_reboot_ch3.py, and append ch3_reid_quay() inside ebbmouth():
def ch3_reid_quay():
    REI_Q, MIL_Q = 'RB Reid (Ebbmouth quay)', 'RB Mila (Ebbmouth quay)'
    quay_beat = [IF('$game_variables[152] == 3 && !pfm?(:rb_ch3_reid_quay)', [
        S('pfm_set(:rb_ch3_reid_quay)'),
        *WALK(40, 22, 'up', first='x'),
        MV(REI_Q, [{'jump': [0, 0]}]),
        P('REID', 'happy', "Ha! Beat you off the northern barge, \\PN! Already logged my pass for Badge Three!"),
        P('MILA', 'smug', "Careful bragging on wet timber, orange jacket. You nearly slid into the eel baskets."),
        P('REID', 'blush', "Those pilings were slick! Wait, you're the girl who cleared Rimewood's drift with \\PN?"),
        P('MILA', 'happy', "Mila, Frostwick waystation. And yeah, I'm running the Festival circuit too."),
        P('REID', 'happy', "Good, more real competition! Race you both past Marisol and straight to Lumen's grid!"),
        P('MILA', 'deadpan', "Try tying both boots first, Ferrow. See you at Tidelock Pool, \\PN!"),
        MV(REI_Q, ['through_on', {'speed': 4}, 'right 5', {'opacity': 0}], wait=False),
        MV(MIL_Q, ['through_on', {'speed': 4}, 'right 5', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    q_strips = strips('RB Ebbmouth Reid quay', [(x, 23) for x in (38, 39, 40)], AT(3), quay_beat)
    for e in q_strips:
        e['pages'].append(page([], cond=AT(4), through=True))
    q_only = '!map_flag(:rb_ch3_reid_quay)'
    return q_strips + [
        extra(REI_Q[3:], (40, 21), 'REID', 'down', AT(3), AT(4), cond=q_only, hidden=False, through=False),
        extra(MIL_Q[3:], (41, 21), 'MILA', 'down', AT(3), AT(4), cond=q_only, hidden=False, through=False),
    ]
```

### 4.2 Ch 7 (`story_reboot_ch7.py`, Map `240` Cindervault Forge): `+ Mila` (6 lines)

```python
# Add 'MILA': 'Mila' to NAMES in mapgen/layouts/story_reboot_ch7.py, and append ch7_mila_run() inside cindervault():
def ch7_mila_run():
    MIL_C = 'RB Mila (Cindervault)'
    oil_beat = [IF('$game_variables[156] == 1 && !pfm?(:rb_ch7_mila_run)', [
        S('pfm_set(:rb_ch7_mila_run)'),
        *WALK(27, 28, 'up', first='x'),
        TURN(MIL_C, 'down'),
        P('MILA', 'happy', "\\PN! Good timing. Gran sent me down for winter lamp-oil before the passes freeze."),
        P('MILA', 'sad', "Funny thing: I passed Reid stomping out the west gate toward the Ashmarch alone."),
        P('MILA', 'serious', "Looked furious after Lumen. Told me he didn't need backup and wouldn't take hot tea."),
        P('MILA', 'angry', "Ashkaar's forge-smoke smells ugly tonight, \\PN. Daro's crew isn't done out there."),
        P('MILA', 'neutral', "I have to get this oil cart up Hoarwood before dark, or Frostwick's stoves run dry."),
        P('MILA', 'serious', "Take Brann's match quick, then watch Reid's back. He walks too fast when he's hurt."),
        MV(MIL_C, ['through_on', {'speed': 4}, 'left 3', 'up 3', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    m_strips = strips('RB Cindervault Mila run', [(x, 29) for x in (26, 27, 28)], AT(1), oil_beat)
    for e in m_strips:
        e['pages'].append(page([], cond=AT(2), through=True))
    return m_strips + [
        extra(MIL_C[3:], (27, 27), 'MILA', 'down', AT(1), AT(2), cond='!map_flag(:rb_ch7_mila_run)', hidden=False, through=False),
    ]
```

### 4.3 Ch 12 (`story_reboot_ch12.py`, Map `340` Lucent Courtyard): `+ Roman` (6 lines)

```python
# Add 'ROMAN': 'Roman' to NAMES and import extra/TURN/WALK from story_reboot_ch13 in mapgen/layouts/story_reboot_ch12.py,
# then append ch12_roman_lucent() inside lucent():
def ch12_roman_lucent():
    ROM_L12 = 'RB Roman (Lucent Courtyard)'
    bell_beat = [IF('$game_variables[161] == 1 && !pfm?(:rb_ch12_roman_lucent)', [
        S('pfm_set(:rb_ch12_roman_lucent)'),
        *WALK(30, 18, 'up', first='x'),
        TURN(ROM_L12, 'down'),
        P('ROMAN', 'deadpan', "Hear Lucent's glass bells ringing flat, \\PN? Means two stubborn men are inside."),
        P('ROMAN', 'neutral', "Harlan spent twelve years patching leaks by hand. Orin wants to weld the pipes shut."),
        P('ROMAN', 'smug', "Everybody treats it like a sermon. It's an engineering question with an ugly bill."),
        P('ROMAN', 'deadpan', "Mila already bolted up the steps behind Harlan. Typical Frostwick reflex."),
        P('ROMAN', 'neutral', "Watch both of their hands inside the Veiled Throne. Neither old man blinks first."),
        P('ROMAN', 'smug', "Don't fold in there, \\PN. I still want a clean six-on-six when we hit Cogsworth."),
        MV(ROM_L12, ['through_on', {'speed': 4}, 'right 4', 'down 3', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    r_strips = strips('RB Lucent Roman check', [(x, 18) for x in (30, 31, 32)], AT(1), bell_beat)
    for e in r_strips:
        e['pages'].append(page([], cond=AT(2), through=True))
    return r_strips + [
        extra(ROM_L12[3:], (30, 17), 'ROMAN', 'down', AT(1), AT(2), cond='!map_flag(:rb_ch12_roman_lucent)', hidden=False, through=False),
    ]
```

### 4.4 Ch 13 (`story_reboot_ch13.py`, Map `363` Cragholm Lift Galleries): `+ Tessa` (6 lines)

```python
# Add 'TESSA': 'Tessa' to NAMES and NOT_RUIN = 'choice(:ch12_ruin_ponr) != :ruin' in mapgen/layouts/story_reboot_ch13.py,
# then append ch13_tessa_cragholm() inside lift_galleries():
def ch13_tessa_cragholm():
    TES_C = 'RB Tessa (Cragholm Lifts)'
    bore_beat = [IF('$game_variables[162] >= 1 && !' + RUIN + ' && !pfm?(:rb_ch13_tessa_cragholm)', [
        S('pfm_set(:rb_ch13_tessa_cragholm)'),
        *WALK(25, 17, 'right', first='y'),
        TURN(TES_C, 'left'),
        IF('Prismfall::Tallies.tessa_splits?', [
            P('TESSA', 'deadpan', "Don't get excited, \\PN. I followed Orin's drill crates down Spinefall, not you."),
        ], [
            P('TESSA', 'happy', "Good, you made it out of Lucent in one piece. Bastian's lifts are packed solid."),
        ]),
        P('TESSA', 'neutral', "I copied two Directorate bore manifests off a freight mule outside the west shaft."),
        P('TESSA', 'angry', "Ilana's crews aren't stopping at Darkglass. Half those crates were stamped Gravenmoor."),
        P('TESSA', 'deadpan', "That's Ysolde's hospice road behind Antumbra's gate. Sick beds right over a Plate."),
        P('TESSA', 'neutral', "You handle Bastian's seam down here. I'm heading east to beat their scouts there."),
        P('TESSA', 'smug', "Try not to bring the ceiling down on yourself before you reach Lantern Hospice."),
        MV(TES_C, ['through_on', {'speed': 4}, 'right 6', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    t_strips = strips('RB Cragholm Tessa track', [(x, 17) for x in (23, 24, 25)], AT(1), bore_beat)
    for e in t_strips:
        e['pages'].append(page([], cond=AT(3), through=True))
    t_only = NOT_RUIN + ' && !map_flag(:rb_ch13_tessa_cragholm)'
    return t_strips + [
        extra(TES_C[3:], (26, 16), 'TESSA', 'left', AT(1), AT(3), cond=t_only, hidden=False, through=False),
    ]
```

### 4.5 Ch 15 (`story_reboot_ch15.py`, Map `400` Cogsworth): `+ Mila` (6 lines)

```python
# Add 'MILA': 'Mila' to NAMES in mapgen/layouts/story_reboot_ch15.py, and append ch15_mila_cogsworth() inside cogsworth():
def ch15_mila_cogsworth():
    MIL_W = 'RB Mila (Cogsworth)'
    coal_beat = [IF('$game_variables[164] == 0 && !' + RUIN + ' && !pfm?(:rb_ch15_mila_clash)', [
        S('pfm_set(:rb_ch15_mila_clash)'),
        *walk('right', ('y', 38), ('x', 66)),
        MV(MIL_W, ['turn_left']),
        P('MILA', 'angry', "Three coal barges rerouted off Frostwick's winter line straight into Strade Works!"),
        MV(GATE_ROMAN, ['turn_down']),
        P('ROMAN', 'deadpan', "Magnus runs ten thousand looms on coal tonnage, Mila. Not on Frostwick's complaints."),
        P('MILA', 'angry', "And Orin's Crucible eats the overflow! People freeze while you tally boiler margins!"),
        P('ROMAN', 'smug', "Save the speech for the Drafting Vault. \\PN's the one who gets to test my math."),
        MV(MIL_W, ['turn_down']),
        P('MILA', 'serious', "Watch him up there, \\PN. He looks two steps away from taking Orin's brass chair."),
        P('MILA', 'neutral', "I'm taking the lift down to Underveil to warn Nadir's docks before the grid spikes!"),
        MV(MIL_W, ['through_on', {'speed': 4}, 'down 3', 'left 5', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    m_strips = strips('RB Cogsworth Mila clash', [(x, 38) for x in (64, 65, 66, 67)], CH15, coal_beat)
    for e in m_strips:
        e['pages'].append(page([], cond=AT(1), through=True))
    m_only = NOT_RUIN + ' && !map_flag(:rb_ch15_mila_clash)'
    return m_strips + [
        prop(MIL_W[3:], (68, 37), CH15, AT(1), 'MILA', 'left', only=m_only),
    ]
```
