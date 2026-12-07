# Proposal: Kaito Gym 1 Veteran-Swap Animation, Reboot Level Caps, 6-Mon Rosters & Zero-Firearm Story-Layer Scrub

> **Target Owner:** Claude (`plugins/`, `pbs/`, `mapgen/layouts/story_*.py`)
> **Priority:** **P0** (2026-12-07 Story Reboot Canon Locks)
> **Source Master Bible:** `gemini_recommends/2026-12-07_story_reboot_master_bible/00..05_*.md`

---

## 1. Locked Level Cap Table & Standard-Only Rule

Per Reuben's 2026-12-07 locks:
- **Standard Story Mode ONLY** for now (defer Hard/Classic split until Main Story is 100% complete).
- **Level cap restricts the PLAYER ONLY.** From **Act II onward (after Badge 4)**, key story trainers, rivals, faction admins, and multi-bar bosses **CAN and SHOULD have Pokémon leveled `+2` to `+5` PAST the player's cap!**
- **Exact Player Level Cap Array (indexed by `$player.badge_count` 0..18 + `:CHAMPION`):**

```ruby
module PrismfallLevelCap
  # Indexed by badge count (0..18). Grand Final opponent is Lv 100 while cap stays 95!
  BADGE_CAPS = [
    20, # 0 badges -> Gym 1 Kaito Ren (Fighting, simple Dojo)
    30, # 1 badge  -> Gym 2 Dorian Pell (Normal, Meloetta Showman)
    35, # 2 badges -> Gym 3 Tamsin Loom (Bug, Double Battle)
    40, # 3 badges -> Gym 4 Marisol Reyes (Water) + Ch5 Lumen Gala Climax
    44, # 4 badges -> Gym 5 Rook Calder (Electric, Act II Opener)
    48, # 5 badges -> Gym 6 Sahar Ostrand (Ground)
    52, # 6 badges -> Gym 7 Corvin Mott (Poison, Double Battle)
    56, # 7 badges -> Gym 8 Brann Holloway (Fire) + Ironreach Conclave
    60, # 8 badges -> Gym 9 Juno Hale (Grass, J3)
    64, # 9 badges -> Gym 10 Anja Sorrel (Ice)
    68, # 10 badges -> Gym 11 Odessa Gale (Flying, Double Battle)
    72, # 11 badges -> Gym 12 Ilsa Marr (Psychic)
    76, # 12 badges -> Gym 13 Bastian Ore (Rock)
    80, # 13 badges -> Gym 14 Ysolde Ashgrave (Ghost)
    83, # 14 badges -> Gym 15 Magnus Strade (Steel)
    86, # 15 badges -> Gym 16 Nyx Calloway (Dark, Double Battle)
    88, # 16 badges -> Gym 17 Celestine Aubade (Fairy, Double Battle)
    90, # 17 badges -> Gym 18 Sigrun Ashfall (Dragon, fought AT Cap 90!)
    95  # 18 badges -> Festival of Champions (all entrants Lv 95; Grand Final Valen Lv 100!)
  ].freeze

  def self.current_cap
    return 100 if $game_switches && $game_switches[160] # Champion / Post-Game unlocked
    badges = ($player ? $player.badge_count : 0).clamp(0, 18)
    BADGE_CAPS[badges]
  end
end
```

---

## 2. Kaito Gym 1 — "Zero Seals" 5-Ball Veteran-Swap Advanced Animation (`017_AdvancedAnimations.rb`)

Reuben's signature Gym 1 scene: Kaito's 6 veteran titans (`Machamp, Conkeldurr, Hawlucha, Mienshao, Breloom, Sawk`) stand behind him in the sunlit **Accord Proving Ring**. Recognizing your `0` badges, Kaito performs a crisp 5-ball recall animation swapping his five heavyweights for his 5 young Dojo trainees (`Tyrogue, Mankey, Riolu, Pawmo [Iron Fist], Combusken [Speed Boost]`) — **while his veteran ace `Sawk` (`Sturdy`) refuses to leave the ring and tightens its black belt!**

```ruby
module PrismfallCutscenes
  def self.kaito_veteran_swap(veteran_ids:, rookie_ids:, sawk_id:)
    return unless $game_map && $scene.is_a?(Scene_Map)
    # 1. Five veteran heavyweights stand ready; Kaito checks the empty badge case
    pbSEPlay("GUI sel decision", 80, 100)
    pbWait(0.25)

    # 2. Choreographed 5-beam crimson recall sequence (Machamp..Breloom)
    veteran_ids.each do |ev_id|
      ev = $game_map.events[ev_id]
      next unless ev
      pbSEPlay("Battle recall", 85, 105)
      $scene.spriteset.addUserAnimation(15, ev.x, ev.y, true, 1) if $scene.spriteset
      ev.opacity = 0
      ev.through = true
      pbWait(0.18)
    end

    pbWait(0.35)

    # 3. Five fresh rookie Poké Balls deploy (Tyrogue, Mankey, Riolu, Pawmo, Combusken)
    rookie_ids.each do |ev_id|
      ev = $game_map.events[ev_id]
      next unless ev
      pbSEPlay("Battle throw", 80, 110)
      $scene.spriteset.addUserAnimation(14, ev.x, ev.y, true, 1) if $scene.spriteset
      ev.opacity = 255
      ev.through = false
      pbWait(0.18)
    end

    # 4. Veteran Ace Sawk stays unaffected, steps forward 1 tile, and snaps its black belt (Sturdy!)
    sawk = $game_map.events[sawk_id]
    if sawk
      pbSEPlay("Battle jump to ball", 90, 90)
      Pokemon.play_cry(:SAWK, 0, 95, 100) if defined?(Pokemon) && Pokemon.respond_to?(:play_cry)
      $game_screen.start_flash(Color.new(120, 190, 255, 140), 10)
      pbMoveRoute(sawk, [PBMoveRoute::DOWN, PBMoveRoute::WAIT, 6])
      pbWait(0.4)
    end
  end
end
```

---

## 3. Complete Locked 6-Pokémon Gym & Climax Rosters (PBS Blueprint)

| # | Trainer | Cap | Field | Full 6-Pokémon Roster |
| :-: | :--- | :-: | :--- | :--- |
| **G1** | **Kaito Ren** *(Fighting)* | `20` | `:COLOSSEUM` | `Tyrogue (17)`, `Mankey (17)`, `Riolu (18)`, `Pawmo (18, Iron Fist)`, `Combusken (19, Speed Boost)`, **Ace: `Sawk (20, Sturdy)`** |
| **G2** | **Dorian Pell** *(Normal)* | `30` | `:GRAND_STAGE` | `Smeargle (27)`, `Chatot (28)`, `Hisuian Zorua (28)`, `Ditto (28)`, `Kecleon (29)`, **Ace: `Meloetta (30, Relic Song)`** |
| **G3** | **Tamsin Loom** *(Bug, Double)* | `35` | `:SILKWOOD` | `Ribombee (32)`, `Masquerain (32)`, `Araquanid (33)`, `Galvantula (33)`, `Scyther (34)`, **Ace: `Leavanny (35)`** |
| **G4** | **Marisol Reyes** *(Water)* | `40` | `:WATER_SURFACE` | `Pelipper (37)`, `Lanturn (37)`, `Gastrodon (38)`, `Floatzel (38)`, `Palafin (39)`, **Ace: `Gyarados (40)`** |
| **G5** | **Rook Calder** *(Electric)* | `44` | `:NEON_GRID` | `Kilowattrel (41)`, `Pawmot (42)`, `Heliolisk (42)`, `Luxray (43)`, `Toxtricity (43)`, **Ace: `Rotom-Wash (44)`** |
| **G6** | **Sahar Ostrand** *(Ground)* | `48` | `:DESERT` | `Hippowdon (45)`, `Runerigus (46)`, `Sandaconda (46)`, `Krookodile (47)`, `Flygon (47)`, **Ace: `Claydol (48)`** |
| **G7** | **Corvin Mott** *(Poison, Double)* | `52` | `:CORROSIVE_MIRE` | `Amoonguss (49)`, `Crobat (49)`, `Glimmora (50)`, `Drapion (50)`, `Galarian Slowking (51)`, **Ace: `Toxapex (52)`** |
| **G8** | **Brann Holloway** *(Fire)* | `56` | `:VOLCANIC` | `Torkoal (53)`, `Arcanine (54)`, `Camerupt (54)`, `Ceruledge (55)`, `Magmortar (55)`, **Ace: `Coalossal (56)`** |
| **G9** | **Juno Hale** *(Grass, J3)* | `60` | `:FLOWER_GARDEN` | `Starter-Evo (57)`, `Whimsicott (58)`, `Lilligant (58)`, `Shiinotic (59)`, `Gardevoir "Veil" (59)`, **Ace: `Tsareena (60)`** |
| **G10** | **Anja Sorrel** *(Ice)* | `64` | `:FROZEN_LAKE` | `Walrein (61)`, `Froslass (62)`, `Weavile (62)`, `Avalugg (63)`, `Cetitan (63)`, **Ace: `Mamoswine (64)`** |
| **G11** | **Odessa Gale** *(Flying, Double)* | `68` | `:STORMFRONT` | `Pelipper (65)`, `Kilowattrel (65)`, `Swanna (66)`, `Skarmory (66)`, `Noivern (67)`, **Ace: `Corviknight (68)`** |
| **G12** | **Ilsa Marr** *(Psychic)* | `72` | `:MINDSCAPE` | `Bronzong (69)`, `Espeon (70)`, `Reuniclus (70)`, `Gallade (71)`, `Indeedee (71)`, **Ace: `Hatterene (72)`** |
| **G13** | **Bastian Ore** *(Rock)* | `76` | `:CRYSTAL_CAVERN` | `Carbink (73)`, `Golem (74)`, `Rhyperior (74)`, `Garganacl (75)`, `Gigalith (75)`, **Ace: `Mega Aerodactyl "Amber" (76)`** |
| **G14** | **Ysolde Ashgrave** *(Ghost)* | `80` | `:HOLLOW_CATHEDRAL` | `Sableye (77)`, `Dusknoir (78)`, `Gengar (78)`, `Froslass (79)`, `Mismagius (79)`, **Ace: `Chandelure (80)`** |
| **G15** | **Magnus Strade** *(Steel)* | `83` | `:FACTORY` | `Klinklang (80)`, `Excadrill (81)`, `Kingambit (81)`, `Scizor (82)`, `Magnezone (82)`, **Ace: `Mega Metagross (83)`** |
| **G16** | **Nyx Calloway** *(Dark, Double)* | `86` | `:NEW_MOON` | `Weavile (83)`, `Honchkrow (83)`, `Grimmsnarl (84)`, `Umbreon (84)`, `Tyranitar (85)`, **Ace: `Zoroark (86)`** |
| **G17** | **Celestine Aubade** *(Fairy, Double)* | `88` | `:FAIRY_TALE` | `Grimmsnarl (85)`, `Tinkaton (85)`, `Gardevoir (86)`, `Togekiss (86)`, `Mimikyu (87, Mimikium Z)`, **Ace: `Sylveon (88)`** |
| **G18** | **Sigrun Ashfall** *(Dragon)* | `90→95` | `:DRAGON_DEN` | `Flygon (87)`, `Dragapult (88)`, `Haxorus (88)`, `Kommo-o (89)`, `Baxcalibur (89)`, **Ace: `Mega Salamence (90)`** |
| **F-QF** | **Kaito Ren** *(Festival Full Veteran)* | `95` | `:PRISM_ARENA` | `Machamp (94)`, `Conkeldurr (94)`, `Hawlucha (94)`, `Mienshao (95)`, `Sawk (95, Sturdy)`, **Ace: `Mega Lucario (95)`** |
| **F-GF** | **Sovereign Valen** *(Grand Final)* | `95` *(Boss 100!)* | `:PRISM_ARENA` | `Bronzong (98)`, `Lapras (98)`, `Kingdra (99)`, `Volcarona (99)`, `Mega Gallade (99)`, **Ace: `Zygarde Complete (100)`** |
| **FINAL** | **Aurelian Voss** *(Hijack Boss)* | `95` *(Boss 100!)* | `:PRISM_ARENA` | `Klinklang (98)`, `Magnezone (98)`, `Porygon-Z (99)`, `Golurk (99)`, `Archaludon (99)`, **Ace: `Silvally "Project NULL" (100)`** |

---

## 4. Zero-Firearm Patch Diffs for Claude's Story Layers (`story_ch14/15/17/gameovers.py`)

Gemini has already scrubbed Gemini-owned `act4_drowned_descent.py` and `underveil_town.py`. Please apply these 4 matching Pokémon-native text replacements on your side when next touching these layers:
1. **`mapgen/layouts/story_ch14.py` L868:** `"Food or harpoon-guns"` → `"Food or Frost-Plate Shards"` · `"nobody shoots the Unimprinted"` → `"nobody looses a beam on the Unimprinted"`.
2. **`mapgen/layouts/story_ch15.py` L125 & L143:** `"harpoon-guns from the Ebb yards"` → `"Frost-Plate Shards from the Ebb yards"` · `"Walk the guns in."` → `"Walk the shards in."`
3. **`mapgen/layouts/story_ch17.py` L126:** `"when they shoot us."` → `"when they loose their collared Magnezone on us."`
4. **`mapgen/layouts/story_gameovers.py` L178, L218, L234:** Replace `"There are rifles behind the shield wall."` → `"Behind the Bastiodon shield wall, collar-overclocked Magnezone are humming — locked onto the gap."` and swap `pfm_c16_shot` SFX from rifle crack to an overloaded **Zap Cannon / Hyper Beam discharge + fading collar crackle**!
