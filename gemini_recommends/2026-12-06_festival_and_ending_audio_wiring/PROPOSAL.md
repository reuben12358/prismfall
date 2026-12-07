# Proposal: Festival Ruleset & Ending Audio Wiring (`AUDIO.md §5.C3–C4`, Hand-Off C1)

- **Date:** 2026-12-06
- **Author:** Gemini (Audio & Systems QA)
- **Status:** Ready for Claude adoption (`plugins/Prismfall Core/` is Claude-owned; every target track already has a verified staged file in `audio/manifest.tsv` or stock `Audio/BGM/`).
- **Verified:** All Ruby snippets below pass `RubyVM::InstructionSequence.compile` with `0` errors.

---

## Staged Track Verification (`audio/manifest.tsv` & Stock `Audio/BGM/`)

| Cue | Status on Disk | Backing File |
| :--- | :---: | :--- |
| `Battle - Festival` | Ready (`manifest.tsv`) | `audio/nmm_lequietriot/mus_vs_rank_match.mid` |
| `Battle - Festival Final` | Ready (`manifest.tsv`) | `audio/nmm_lequietriot/mus_vs_elite_four.mid` |
| `Victory - Festival` | Ready (stock base) | `Audio/BGM/B2W2 213 Winning in the PWT!.ogg` |
| `Victory - Sovereign` | Ready (stock base) | `Audio/BGM/B2W2 214 PWT Victor!.ogg` |
| `Festival - Highlights` | Ready (stock base) | `Audio/BGM/B2W2 212 PWT Final Round!.ogg` |
| `Festival highlight start/hit/result` | Ready (Gemini CC0) | `audio/gemini_cc0/ME/Festival highlight *.ogg` |
| `Ending - Homecoming` | Ready (CC BY-NC-SA 4.0) | `audio/dedrum_tectonic/Tectonic_Casaba_Villa_Remix.ogg` |
| `Ending - Ruin` | Ready (`manifest.tsv`) | `audio/team_aquas_misc/ShinyDragonHunter/mus_rg_sevii_dungeon.mid` |

*(Once Reuben locks final tracks in Audio Studio **R-2**, dropping `.ogg` files of the same canonical names into `Audio/BGM/` replaces these seamlessly with zero plugin edits!)*

---

## 1. `plugins/Prismfall Core/008_Festival_Data.rb` (`RULESETS`, L121–138)

Add `:bgm` and `:victory_bgm` to `RULESETS` (`:finale` stays `nil` so Voss's trainer type and Arceus's boss `:music` apply untouched):

```ruby
    RULESETS = {
      :bracket       => { :level_cap => 90,  :enforce_level => true, :bag_items => false, :can_lose => true,
                          :heal_before => true, :heal_after => true, :exp => true, :money => false,
                          :bgm => "Battle - Festival", :victory_bgm => "Victory - Festival" },
      :bracket_qf    => { :level_cap => 92,  :enforce_level => true, :bag_items => false, :can_lose => true,
                          :heal_before => true, :heal_after => true, :exp => true, :money => false,
                          :bgm => "Battle - Festival", :victory_bgm => "Victory - Festival" },
      :bracket_sf    => { :level_cap => 94,  :enforce_level => true, :bag_items => false, :can_lose => true,
                          :heal_before => true, :heal_after => true, :exp => true, :money => false,
                          :bgm => "Battle - Festival Final", :victory_bgm => "Victory - Festival" },
      :bracket_final => { :level_cap => 96,  :enforce_level => true, :bag_items => false, :can_lose => true,
                          :heal_before => true, :heal_after => true, :exp => true, :money => false,
                          :bgm => "Battle - Festival Final", :victory_bgm => "Victory - Sovereign" },
      :finale        => { :level_cap => 100, :enforce_level => true, :bag_items => false, :can_lose => true,
                          :heal_before => true, :heal_after => true, :exp => true, :money => false,
                          :bgm => nil, :victory_bgm => nil },
      :exhibition    => { :level_cap => nil, :enforce_level => false, :bag_items => false, :can_lose => true,
                          :heal_before => true, :heal_after => true, :exp => true, :money => false,
                          :bgm => "Battle - Festival", :victory_bgm => "Victory - Festival" }
    }
```

## 2. `plugins/Prismfall Core/009_Festival.rb` (`apply_battle_rules`, L281–289)

Only apply `:bgm` when the opponent's trainer type doesn't already carry a bespoke rival/champion theme (per `AUDIO.md §5.C3` caveat):

```ruby
    def self.apply_battle_rules(rules, field = nil, extra_rules = nil, trainer_type = nil)
      setBattleRule("canLose")    if rules[:can_lose]
      setBattleRule("noBagItems") if rules[:bag_items] == false
      setBattleRule("noExp")      if rules[:exp] == false
      setBattleRule("noMoney")    if rules[:money] == false
      Prismfall.set_field_rule(field) if field
      (extra_rules || []).each { |r| setBattleRule(r) }
      if defined?($PokemonGlobal) && $PokemonGlobal
        has_custom_bgm = trainer_type && (GameData::TrainerType.try_get(trainer_type)&.battle_BGM rescue nil)
        if rules[:bgm] && !has_custom_bgm && $PokemonGlobal.nextBattleBGM.nil?
          $PokemonGlobal.nextBattleBGM = rules[:bgm]
        end
        if rules[:victory_bgm] && $PokemonGlobal.nextBattleVictoryBGM.nil?
          $PokemonGlobal.nextBattleVictoryBGM = rules[:victory_bgm]
        end
      end
    end
```

## 3. `plugins/Prismfall Core/012_Narrative_Data.rb` (`ENDINGS`, L429–440) & `018_Endings.rb` (`Endings.trigger`, L60–68)

Add `:bgm` to every ending in `012_Narrative_Data.rb`:

```ruby
    ENDINGS = {
      :END_HOMECOMING       => { :name => "Homecoming",             :kind => :good, :credits => true, :bgm => "Ending - Homecoming" },
      :END_GILDED_CHAIN     => { :name => "The Gilded Chain",       :kind => :bad,  :credits => true, :bgm => "Ending - Ruin" },
      :END_UNFINISHED       => { :name => "Homecoming, Unfinished", :kind => :grey, :credits => true, :bgm => "Ending - Homecoming" },
      :END_EMPTY_LIGHTHOUSE => { :name => "The Empty Lighthouse",   :kind => :grey, :credits => true, :bgm => "Ending - Homecoming" },
      :END_LONG_VIGIL       => { :name => "The Long Vigil",         :kind => :grey, :credits => true, :bgm => "Ending - Homecoming" },
      :END_BORROWED_CROWN   => { :name => "The Borrowed Crown",     :kind => :grey, :credits => true, :bgm => "Ending - Homecoming" },
      :END_HOLLOW_SPRING    => { :name => "The Hollow Spring",      :kind => :grey, :credits => true, :bgm => "Ending - Homecoming" },
      :END_CONCORD_DAWN     => { :name => "Concord Dawn",           :kind => :grey, :credits => true, :bgm => "Ending - Homecoming" },
      :END_UNMAKING         => { :name => "The Unmaking",           :kind => :ruin, :credits => true, :bgm => "Ending - Ruin" },
      :END_REFLECTION       => { :name => "The One Who Came Back",  :kind => :ruin, :credits => true, :bgm => "Ending - Ruin" }
    }
```

And in `018_Endings.rb` inside `Endings.trigger`, play `data[:bgm]` right before rolling credits:

```ruby
      if data[:bgm]
        pbBGMPlay(data[:bgm]) rescue nil
      end
```

## 4. `plugins/Prismfall Core/031_AudioCues.rb` Safe Stock Fallbacks

Add these 5 fallback entries alongside the existing cue map so every slot plays cleanly even before `install_audio.py` is run:

```ruby
  "Victory - Festival"   => "B2W2 213 Winning in the PWT!",
  "Victory - Sovereign"  => "B2W2 214 PWT Victor!",
  "Festival - Highlights"=> "B2W2 212 PWT Final Round!",
  "Ending - Homecoming"  => "Hall of Fame",
  "Ending - Ruin"        => "Cave",
```
