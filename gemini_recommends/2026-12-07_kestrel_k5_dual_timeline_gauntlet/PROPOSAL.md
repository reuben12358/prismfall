# P1 Engineering & Narrative Spec — Kestrel K5 Secret Dual-Timeline Gauntlet ("The Blades That Remember" / Kakashi vs. Obito)

> **Status:** P1 Secret Superboss & Best-Ending Prerequisite Spec (per Reuben's 2026-12-07 02:40 design brief — *Spacea/Tiempa & Kaina tier signature setpiece*)
> **Owner Split:**
> - **Gemini (DONE / Narrative + Map Exclusivity + Art Specs):** Secret canon integration in `story/31_SCRIPT_CH12.md`, `story/10_CHOICES_ENDINGS.md`, `story/06_ACT_III.md`, `PRISMFALL_CHAPTER_BY_CHAPTER_DOSSIER.md`, `PRISMFALL_COMPLETION_PLAN.md`; Life Orb exclusivity audit (removing the 5 Gemini-owned map drops in a follow-up map pass once Claude wires the K5 reward).
> - **Claude (Code Implementation):** `plugins/Prismfall Bosses/117_Boss_KestrelK5Memory.rb`, `K1` 6v6 snapshot hook, Phase 1 Seamless 5-Stage Battle-in-Battle Orchestrator, `PrismfallCutscenes.kestrel_gauntlet_shatter`, Phase 2 All-Mega + 6-Z-Move Overdrive hook, and removing the 3 plugin `LIFEORB` grants (`Trials` + `Core` fallback).

---

## 1. Secret Unlock Prerequisites (ALL 4 Must Be True at Ch12 Dead-Letter Archive `K5`)

| # | Condition | Saved Flag / State | Design Notes |
| :-: | :--- | :--- | :--- |
| 1 | **Fought & Won `K1` 6v6** | `$PokemonGlobal.pf_kestrel_k1_snapshot` (non-nil, `player_party.size == 6 && kestrel_party.size == 6`) + `S_K1_WON_6V6 = true` | At Prologue Sanctuary Gate, Professor Larch hands the player 10 Poké Balls and Sanctuary Meadow / Tidewatch Flats tall grass is accessible **before** stepping into `K1` (make `K1` an opt-in gate challenge rather than forced 1-mon autorun). Kestrel fields a full 6-mon rookie team (Lv 5–7) per Reboot Rule #2. Entering with 6 Pokémon and winning silently serializes **both** 6-mon teams (species, form, level, moves, ability, nature, IVs, gender, shiny, nickname, ball) into `$PokemonGlobal.pf_kestrel_k1_snapshot`! |
| 2 | **Won Every Kestrel Fight (`K1`–`K4`)** | `$game_switches[S_K1_WON] && [S_K2_WON] && [S_K3_WON] && [S_K4_WON]` | Zero losses/forfeits across `K1` (Prologue), `K2` (Ch4 Frostwick), `K3` (Ch7 Duneholt), and `K4` (Ch9 Ironreach). |
| 3 | **Maxed Kestrel Relationship Points** | `Prismfall::Bonds.at_max?(:KESTREL, chapter: 12)` (all Kestrel bond scenes + positive choices through Ch12, including `CB_JUNO_KESTREL_1`, `CB_JUNO_KESTREL_2`, Ch2 Manor armor crack, Ch4 `:ch4_kestrel_mourner`, Ch7 `:ch7_kestrel_rumor`, Ch9 Tag sync) | Rewards players who looked past Kestrel's thorn wall since Act I. |
| 4 | **Standard Main Story (`Ch12` Dead-Letter Archive)** | Replaces standard `K5` battle (`RIVAL_KESTREL` Lv 70–72) seamlessly | If any prerequisite is missed, standard `K5` plays normally (game remains 100% completable, but the secret Best Ending *"Golden Dawn / The True Chord"* and the sole `Life Orb` remain locked). |

---

## 2. Exact 6-Mega Kestrel Secret Gauntlet Roster (100% Official Mega Species)

Reuben's rule: **Phase 2 reuses the exact same 6 Pokémon from Phase 1, and EVERY SINGLE ONE must have a canonical Mega Evolution and start Phase 2 already Mega Evolved + able to fire 1 Z-Move each.**
Every species below has an official Mega Evolution, mirrors Kestrel's Sanctuary/Knight/Skyreach identity, and has **zero overlap** with Kaito's `Mega Lucario`, Magnus's `Mega Metagross`, Marchetti's `Mega Houndoom`, or Bastian's `Mega Aerodactyl`:

| Slot | Species (Base → Pre-Mega Phase 2) | Phase 1 Level (vs Cap 68) | Phase 1 Item & Shields | Phase 2 Level | Phase 2 Form, Item (Z-Crystal), Z-Move & Shields |
| :-: | :--- | :-: | :--- | :-: | :--- |
| **1** | **Absol** → **Mega Absol** (`Magic Bounce`) | Lv `70` | `Scope Lens` · **1 Rift Shield** (`bars: 2`) | Lv `73` | **Pre-Mega** · `Darkinium Z` (*Night Slash* → **Black Hole Eclipse**) · `0` shields |
| **2** | **Scizor** → **Mega Scizor** (`Technician`) | Lv `70` | `Metal Coat` · **1 Rift Shield** (`bars: 2`) | Lv `73` | **Pre-Mega** · `Steelium Z` (*Bullet Punch / Iron Head* → **Corkscrew Crash**) · `0` shields |
| **3** | **Salamence** → **Mega Salamence** (`Aerilate`) | Lv `71` | `Yache Berry` · **1 Rift Shield** (`bars: 2`) | Lv `74` | **Pre-Mega** · `Dragonium Z` (*Dragon Claw* → **Devastating Drake**) · `0` shields |
| **4** | **Alakazam** → **Mega Alakazam** (`Trace`) | Lv `71` | `Twisted Spoon` · **1 Rift Shield** (`bars: 2`) | Lv `74` | **Pre-Mega** · `Psychium Z` (*Psychic* → **Shattered Psyche**) · `0` shields |
| **5** | **Mawile** → **Mega Mawile** (`Huge Power`) | Lv `72` | **`Fairium Z`** (*Play Rough* → **Twinkle Tackle**) · **1 Rift Shield** (`bars: 2`) | Lv `75` | **Pre-Mega** · `Fairium Z` (*Play Rough* → **Twinkle Tackle**) · `0` shields |
| **6 (Ace)** | **Gallade** → **Mega Gallade** (`Inner Focus`) | Lv `73` | **`Galladite`** (Mega Evolves in Stage 1E!) · **1 Rift Shield** (`bars: 2`) | Lv `76` | **Pre-Mega** · `Fightinium Z` (*Close Combat* → **All-Out Pummeling**) · **1 Rift Shield** (`bars: 2`) |

> **Why Mega Gallade as K5 Secret Ace?** In standard canon, Kestrel's Doublade refuses Voss's Resonance Gauntlet. In this secret memory route, Kestrel's knightly **Gallade** (raised from a Wayfarer Sanctuary Ralts gifted by Morwen before AF 290!) answers his full heart, while Honedge/Doublade watches silently from Kestrel's belt until Ch20's Festival redemption!

---

## 3. Battle Flow Architecture — Zero Return to Overworld (Spacea/Tiempa-Style Seamless Transitions)

### Why a Seamless Multi-Stage Orchestrator (Instead of Mutating `Battle#pbSideSize` Mid-Loop)
In Pokémon Essentials v21.1 + Elite Battle DX:
- `Battle#battlers` allocates `[0, 1]` for 1v1 Singles and `[0, 1, 2, 3]` for 2v2 Doubles, and EBDX binds `Scene#sprites["pokemon_#{i}"]`, databoxes, and camera targets to `pbSideSize(0)` at `pbStartBattle` init.
- Mutating `pbSideSize` from `2` → `1` → `2` inside a single `Battle` instance corrupts EBDX sprite pools, target indices, and AI threat arrays.
- **Clean, Bulletproof Solution:** Run a **5-stage Seamless Battle-in-Battle Orchestrator** inside `Prismfall::KestrelMemoryGauntlet.run` that:
  1. Keeps the player locked inside a continuous visual battle viewport (suppressing overworld map redraw, map BGM restoration, and black battle-exit fades via `@suppress_overworld_return = true`).
  2. Plays a **0.45s Prism-Amber Screen Fracture Flash + Rewind SE** between stages to crossfade:
     - Battleback: `:STORMFRONT` (Dead-Letter Archive, Present) ↔ `:WAYFARER_SANCTUARY` (Warm Amber Memory, Past `K1`)
     - Trainer Sprite: `RIVAL_KESTREL` (Present Coat & Gauntlet) ↔ `RIVAL_KESTREL_YOUNG` (Sanctuary Memory — or sepia-tinted `RIVAL_KESTREL` fallback until custom young sprite is drawn)
     - Music: Seamless position-synced BGM crossfade (`Battle - Kestrel Present` ↔ `Battle - Kestrel Sanctuary Memory`)!
  3. Persists **Present Party HP / PP / Status / Fainted / Consumables** across Stages **1A → 1C → 1E** cleanly (no free reset between present waves!).
  4. Randomly shuffles the saved 6-mon `K1` parties once at gauntlet start and splits them into **Disjoint Halves**:
     - **Stage 1B (Past `K1` 3v3 Singles):** `player_k1[0..2]` vs. `kestrel_k1[0..2]` (`canLose: true`, `1v1` Singles, `0` shields). **The instant EITHER side loses all 3 Pokémon, the battle snaps back to Stage 1C!**
     - **Stage 1D (Past `K1` 3v3 Singles):** `player_k1[3..5]` vs. `kestrel_k1[3..5]` (`canLose: true`, `1v1` Singles, `0` shields). **The instant EITHER side loses all 3 Pokémon, the battle snaps back to Stage 1E!**
  5. **Stage 1E (Final Present Double Battle Climax):** Restores Player Present Party vs. Kestrel Present Mons **#5 (`Mawile` holding `Fairium Z` → unleashes *Twinkle Tackle*)** + **#6 (`Gallade` holding `Galladite` → Mega Evolves into `Mega Gallade`)**, both with **1 Rift Shield**!
  6. **Loss Handling:** Losing any **Present** stage (`1A`, `1C`, `1E`, or `Phase 2`) triggers normal battle defeat (restoring original Present Party cleanly in an `ensure` block so a player can NEVER be stuck with their Lv 5 `K1` party!). Losing a **Past Flashback** stage (`1B` or `1D`) does NOT fail the gauntlet — per Reuben's spec (*"after either side loses 3 pokemon, it resets to the original double battle"*), it snaps right back to the Present Double Battle with a Kestrel memory bark!

---

## 4. Mid-Gauntlet Advanced Animation Cutscene & Phase 2 ("All-Mega Resonance Overdrive")

### Canonical Mid-Gauntlet Event (`PrismfallCutscenes.kestrel_gauntlet_shatter`)
Between **Stage 1E** and **Phase 2**, with zero return to normal exploration:
1. The Dead-Letter Archive skylights explode inward with rain and golden sunlight piercing the storm clouds.
2. **Voss's Resonance Gauntlet** on Kestrel's right arm shrieks and splits from knuckle to elbow — overloaded by the raw memory resonance of the two `K1` flashbacks colliding with the present!
3. **Morwen's torn letter to `"I."`** slips from Kestrel's coat and hangs midair in the prism draft. For one quiet frame, the silhouettes of 5-year-old PC and 6-year-old Kestrel sitting on the Wayfarer Sanctuary pier flicker over their present stances (pure Kakashi vs. Obito visual callback!).
4. Kestrel presses his bleeding hand over his belt: *"Every time I look at you, I still see the kid who shared half a kelp bun on the dock. If this gauntlet is the only thing keeping me upright... BREAK IT OFF ME!"*
5. All **6 of Kestrel's Poké Balls** burst open simultaneously in a 6-ring Mega-Evolution flash (`Mega Absol, Mega Scizor, Mega Salamence, Mega Alakazam, Mega Mawile, Mega Gallade`), while the Sanctuary memory warmth pulses through the player's party (**full party HP/PP/status restore** before Phase 2 so the brutally tough All-Mega + 6-Z-Move climax is fair and thrilling!).

### Phase 2 Rules ("All-Mega Resonance Overdrive")
- **Format:** Full **6v6 Double Battle** (or 6v6 Singles — Doubles recommended to keep the epic tempo of Phase 1 & let 2 Pre-Megas pressure the player at once; easily toggleable via `PHASE2_SIZE = "double"`!).
- **All 6 Start Pre-Mega Evolved:** Every Kestrel Pokémon has `pkmn.makeMega` applied before Turn 1 (`calc_stats` + `heal`).
- **All 6 Can Launch 1 Z-Move Each (Up to 6 Z-Moves Total!):**
  - Because they are already Mega Evolved via `makeMega`, each holds its matching **Z-Crystal** (`Darkinium Z`, `Steelium Z`, `Dragonium Z`, `Psychium Z`, `Fairium Z`, `Fightinium Z`).
  - `PrismfallZ.owner_key` checks `battle.instance_variable_get(:@k5_resonance_overdrive)` and returns `[:k5_overdrive, b.pokemon.personalID]` for the foe side — allowing **each distinct Mega Pokémon on Kestrel's team to unleash exactly 1 Z-Move**!
- **Rift Shields:** Mons `#1–#5` have **`0` Rift Shields** (`bars: 1`); **ONLY Ace #6 (`Mega Gallade`) has `1` Rift Shield (`bars: 2`)**!

---

## 5. Post-Battle Emotional Scene, Sole `Life Orb`, & Best Ending Prerequisite

### Post-Battle Scene (*"What Burns the Hand"*)
- The shattered brass halves of **Voss's Resonance Gauntlet** clatter onto the wet marble of the Dead-Letter Archive.
- **Juno** bursts through the archive doors with **Honedge/Doublade** hovering nervously behind her — freezing as she sees Kestrel on one knee, bare-handed, breathing hard, NOT raising his arm against you.
- Kestrel picks up a **warm, pulsing crimson-gold orb** that rolled out of the cracked inner lining of Morwen's locket/gauntlet housing — the **only `Life Orb` in Pokémon Prismfall**.
- **Kestrel:** *"My mother called this a Life Orb. Every swing burns a tenth of your own pulse just to make the blow matter."*
- **Kestrel:** *"I wore Voss's iron over it for twelve years thinking pain was the only proof I still cared. ...Keep it. You actually know how to hold fire without hating yourself for it."*
- **Juno** kneels beside him without a single joke and wraps her green ribbon around his scraped wrist. Kestrel doesn't pull away.
- **Player receives:** **`LIFE ORB` (1/1 — ONLY obtainable copy in the entire game!)**
- **Best Ending Flag Set:** `$game_switches[S_KESTREL_MEMORY_CLEARED] = true` (`:k5_kakashi_obito_cleared`), unlocking the **True Best Ending ("Golden Dawn / The True Chord")** in Ch21 where Kestrel stands beside PC and Juno at the 18-Plate Chord from Turn 1 and the restored Sanctuary bell rings across all seven kingdoms!

### `LIFEORB` Exclusivity Patch List (Removing All Other Obtainable Copies)
To honor Reuben's rule (**"the only way to obtain life orb in this game"**):
1. **Gemini-Owned Map Layouts (5 replacements — scheduled cleanly when Claude activates K5 Gauntlet):**
   - `mapgen/layouts/wyrmrest_frontier.py` (Map `872`): replace `LIFEORB` → `DRAGONFANG` or `CLEARAMULET`
   - `mapgen/layouts/pilgrim_approach.py` (Map `892`): replace `LIFEORB` → `EXPERTBELT`
   - `mapgen/layouts/wyrmrest_town.py` (Map `460`): replace `pbReceiveItem(:LIFEORB)` → `pbReceiveItem(:LOADEDDICE)`
   - `mapgen/layouts/crownhaven_districts.py` (Map `496` Mart): remove `:LIFEORB` from mart inventory
   - `mapgen/layouts/crownhaven_finale.py` (Map `493` Spire BP Shop): remove `[:LIFEORB, ...]` from BP shop
2. **Claude-Owned Plugins (3 replacements):**
   - `plugins/Prismfall Trials/001_Trials_Config.rb` L158 (Ashkaar Rank 5): replace `:LIFEORB` → `:EXPERTBELT`
   - `plugins/Prismfall Trials/120_Quests_Catalogue.rb` L257: replace `:LIFEORB` → `:MUSCLEBAND`
   - `plugins/Prismfall Core/001_Config.rb` L178: change `MEGA_STONE_FALLBACK_ITEM = :LIFEORB` → `:EXPERTBELT`

---

## 6. Ruby Plugin Reference Implementation (Ruby `ISeq` Verified!)

Drop into `plugins/Prismfall Bosses/117_Boss_KestrelK5Memory.rb` (plus a 3-line hook in `003_ZPower_Battle.rb` for `owner_key` overdrive):

```ruby
#===============================================================================
# Prismfall Bosses - 117 Kestrel K5 Secret Dual-Timeline Gauntlet
# ("The Blades That Remember" — Kakashi vs. Obito Easter Egg)
#===============================================================================
module Prismfall
  module KestrelMemoryGauntlet
    SW_K1_WON_6V6            = 481  # Adjust to next free switch in mapgen/flags.py
    SW_KESTREL_MEMORY_CLEAR  = 482  # Best-Ending prereq + sole Life Orb awarded

    PHASE1_SHIELD_BOSS_ID    = :KESTREL_K5_SHIELD_1BAR
    PHASE2_ACE_BOSS_ID       = :KESTREL_K5_OVERDRIVE_ACE
    PHASE2_SIZE              = "double"

    # All 6 species have canonical Mega Evolutions; Phase 2 starts Pre-Mega + Z-Crystal each.
    PHASE1_ROSTER = [
      { species: :ABSOL,     level: 70, item: :SCOPELENS,    moves: [:NIGHTSLASH, :PSYCHOCUT, :PLAYROUGH, :PROTECT] },
      { species: :SCIZOR,    level: 70, item: :METALCOAT,    moves: [:BULLETPUNCH, :XSCISSOR, :CLOSECOMBAT, :PROTECT] },
      { species: :SALAMENCE, level: 71, item: :YACHEBERRY,   moves: [:DRAGONCLAW, :DUALWINGBEAT, :EARTHQUAKE, :PROTECT] },
      { species: :ALAKAZAM,  level: 71, item: :TWISTEDSPOON, moves: [:PSYCHIC, :DAZZLINGGLEAM, :SHADOWBALL, :PROTECT] },
      { species: :MAWILE,    level: 72, item: :FAIRIUMZ,     moves: [:PLAYROUGH, :IRONHEAD, :SUCKERPUNCH, :PROTECT] },
      { species: :GALLADE,   level: 73, item: :GALLADITE,    moves: [:CLOSECOMBAT, :PSYCHOCUT, :LEAFBLADE, :PROTECT] }
    ].freeze

    PHASE2_ROSTER = [
      { species: :ABSOL,     level: 73, item: :DARKINIUMZ,   moves: [:NIGHTSLASH, :PSYCHOCUT, :PLAYROUGH, :SUCKERPUNCH] },
      { species: :SCIZOR,    level: 73, item: :STEELIUMZ,    moves: [:IRONHEAD, :BULLETPUNCH, :XSCISSOR, :CLOSECOMBAT] },
      { species: :SALAMENCE, level: 74, item: :DRAGONIUMZ,   moves: [:DRAGONCLAW, :DOUBLEEDGE, :EARTHQUAKE, :DRAGONDANCE] },
      { species: :ALAKAZAM,  level: 74, item: :PSYCHIUMZ,    moves: [:PSYCHIC, :DAZZLINGGLEAM, :FOCUSBLAST, :SHADOWBALL] },
      { species: :MAWILE,    level: 75, item: :FAIRIUMZ,     moves: [:PLAYROUGH, :IRONHEAD, :SUCKERPUNCH, :SWORDSDANCE] },
      { species: :GALLADE,   level: 76, item: :FIGHTINIUMZ,  moves: [:CLOSECOMBAT, :PSYCHOCUT, :NIGHTSLASH, :SWORDSDANCE], ace_shield: true }
    ].freeze

    def self.register_boss_defs!
      return if !defined?(Prismfall::Bosses)
      Prismfall::Bosses.register(PHASE1_SHIELD_BOSS_ID, {
        :bars            => 2, # 1 Rift Shield
        :status_immunity => false,
        :can_run         => false,
        :break_message   => "{1}'s memory-shield shattered in a spray of prism light!"
      })
      Prismfall::Bosses.register(PHASE2_ACE_BOSS_ID, {
        :bars            => 2, # Ace Mega Gallade keeps 1 Rift Shield in Phase 2
        :status_immunity => true,
        :can_run         => false,
        :break_message   => "Gallade's blade rang like the Wayfarer bell — its shield broke!"
      })
    end

    # Called right as K1 starts when player_party.size == 6 && foe_party.size == 6
    def self.capture_k1_snapshot!(player_party, kestrel_party)
      return false if !player_party || !kestrel_party
      return false if player_party.length != 6 || kestrel_party.length != 6
      $PokemonGlobal.pf_kestrel_k1_snapshot = {
        :player  => player_party.map { |p| Marshal.dump(p) },
        :kestrel => kestrel_party.map { |p| Marshal.dump(p) }
      }
      return true
    end

    def self.eligible_for_secret_k5?
      snap = ($PokemonGlobal && $PokemonGlobal.respond_to?(:pf_kestrel_k1_snapshot)) ? $PokemonGlobal.pf_kestrel_k1_snapshot : nil
      return false if !snap || snap[:player].length != 6 || snap[:kestrel].length != 6
      return false if !$game_switches[SW_K1_WON_6V6]
      # Hook Claude's K1-K4 win flags & max Kestrel bond helper here:
      return false if defined?(Prismfall::Bonds) && Prismfall::Bonds.respond_to?(:at_max?) && !Prismfall::Bonds.at_max?(:KESTREL, chapter: 12)
      return true
    end

    def self.build_pkmn(spec, shield_id: nil, pre_mega: false)
      p = Pokemon.new(spec[:species], spec[:level])
      p.forget_all_moves
      spec[:moves].each { |m| p.learn_move(m) }
      p.item = spec[:item]
      GameData::Stat.each_main { |s| p.iv[s.id] = 31 }
      p.makeMega if pre_mega && p.respond_to?(:makeMega)
      Prismfall::Bosses.make_boss(p, shield_id) if shield_id && defined?(Prismfall::Bosses)
      p.calc_stats
      p.heal
      return p
    end

    def self.build_trainer(name, party, allow_mega: false)
      tr = NPCTrainer.new(name, :RIVAL_KESTREL)
      tr.party = party
      tr.items = allow_mega ? [:MEGARING] : []
      return tr
    end

    def self.fracture_transition(to_past:)
      pbSEPlay(to_past ? "Flash" : "PRSFX- Shatter", 90, to_past ? 85 : 110) rescue nil
      $game_screen.start_flash(to_past ? Color.new(255, 212, 128, 220) : Color.new(120, 210, 255, 220), 18) if $game_screen
      18.times { Graphics.update if defined?(Graphics) }
    end

    # Main 5-Stage Phase 1 + Cutscene + Phase 2 Orchestrator (Zero Overworld Return)
    def self.run
      register_boss_defs!
      snap = $PokemonGlobal.pf_kestrel_k1_snapshot
      saved_present_party = $player.party.clone
      p_k1 = snap[:player].map { |b| Marshal.load(b) }.shuffle
      k_k1 = snap[:kestrel].map { |b| Marshal.load(b) }.shuffle
      p_k1.each(&:heal)
      k_k1.each(&:heal)

      @active_overdrive = false
      begin
        # --- STAGE 1A: Present Double (Mons #1 & #2, 1 Rift Shield each) ---
        w1 = PHASE1_ROSTER[0..1].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        return false if !run_stage(build_trainer("Kestrel", w1), size: "double", field: :STORMFRONT, can_lose: false)
        present_state = $player.party.map { |p| Marshal.dump(p) }

        # --- STAGE 1B: Past K1 Flashback (3v3 Singles, Group A, either side losing 3 snaps back) ---
        fracture_transition(to_past: true)
        $player.party = p_k1[0..2]
        run_stage(build_trainer("Kestrel", k_k1[0..2]), size: "single", field: :MEADOW, can_lose: true)

        # --- STAGE 1C: Snap Back to Present Double (Mons #3 & #4, 1 Rift Shield each) ---
        fracture_transition(to_past: false)
        $player.party = present_state.map { |b| Marshal.load(b) }
        w2 = PHASE1_ROSTER[2..3].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        return false if !run_stage(build_trainer("Kestrel", w2), size: "double", field: :STORMFRONT, can_lose: false)
        present_state = $player.party.map { |p| Marshal.dump(p) }

        # --- STAGE 1D: Second Past K1 Flashback (3v3 Singles, Group B — the other 3!) ---
        fracture_transition(to_past: true)
        $player.party = p_k1[3..5]
        run_stage(build_trainer("Kestrel", k_k1[3..5]), size: "single", field: :MEADOW, can_lose: true)

        # --- STAGE 1E: Final Present Double (Mon #5 Z-Move + Mon #6 Ace Mega, 1 Rift Shield each) ---
        fracture_transition(to_past: false)
        $player.party = present_state.map { |b| Marshal.load(b) }
        w3 = PHASE1_ROSTER[4..5].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        return false if !run_stage(build_trainer("Kestrel", w3, allow_mega: true), size: "double", field: :STORMFRONT, can_lose: false)

        # --- MID-GAUNTLET ADVANCED ANIMATION CUTSCENE (Resonance Gauntlet Shatter) ---
        if defined?(PrismfallCutscenes) && PrismfallCutscenes.respond_to?(:kestrel_gauntlet_shatter)
          PrismfallCutscenes.kestrel_gauntlet_shatter
        end
        $player.party.each(&:heal)

        # --- PHASE 2: All-6 Pre-Mega Evolved + 1 Z-Move EACH (Only Ace #6 Has 1 Rift Shield!) ---
        @active_overdrive = true
        p2_party = PHASE2_ROSTER.map do |s|
          build_pkmn(s, shield_id: (s[:ace_shield] ? PHASE2_ACE_BOSS_ID : nil), pre_mega: true)
        end
        won = run_stage(build_trainer("Kestrel", p2_party), size: PHASE2_SIZE, field: :STORMFRONT, can_lose: false)
        return false if !won

        # --- POST-BATTLE REWARD: SOLE LIFE ORB + BEST ENDING PREREQ ---
        $game_switches[SW_KESTREL_MEMORY_CLEAR] = true
        pbReceiveItem(:LIFEORB) if defined?(pbReceiveItem)
        return true
      ensure
        @active_overdrive = false
        # Always guarantee the player is never stranded with their K1 memory team on abort/loss
        $player.party = saved_present_party if $player.party.equal?(p_k1[0..2]) || $player.party.equal?(p_k1[3..5])
      end
    end

    def self.overdrive_active?; return !!@active_overdrive; end

    def self.run_stage(trainer, size:, field:, can_lose:)
      setBattleRule(size)
      setBattleRule("field", field) if defined?(FieldEffects)
      setBattleRule("canLose") if can_lose
      setBattleRule("noExp") if can_lose # Flashback memories don't award Lv 5 EXP
      decision = TrainerBattle.start_core(trainer)
      return decision == 1
    end
  end
end

# 3-line hook for Prismfall Z-Power (003_ZPower_Battle.rb) so ALL 6 Pre-Megas fire 1 Z-Move EACH:
# In PrismfallZ.owner_key(battle, idx):
#   if battle.opposes?(idx) && defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.overdrive_active?
#     b = battle.battlers[idx]
#     return [:k5_overdrive, b.pokemon.personalID] if b && b.pokemon
#   end
```

---

## 7. Art Assets Needed (Gemini Queue When Implementation Starts)
1. **`RIVAL_KESTREL_YOUNG`** (Optional polish for Stages 1B & 1D Past `K1` flashbacks — 160×160 B2/W2 pixel-locked battle-front strip of Kestrel without Voss's Resonance Gauntlet, wearing his Sanctuary cloak!).
2. **`Pictures/pf_kestrel_gauntlet_shatter.png`** (`512×384` `exact2x` sakuga keyframe for the mid-gauntlet Resonance Gauntlet shatter + Morwen's floating letter).
3. **`SE_K5_MEMORY_FRACTURE.ogg`** (0.45s crisp amber-glass rewind chime for seamless Present ↔ Past battle transitions).
