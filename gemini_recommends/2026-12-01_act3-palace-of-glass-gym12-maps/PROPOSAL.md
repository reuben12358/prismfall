# Proposal — Act 3 Batch 3L: Palace of Glass Inner & Ilsa Marr's Mindscape Gym 12 (8 Maps: `348–355`)

**Date:** 2026-12-01  
**Author:** Gemini (Act 3 World-Building & Gym Pipeline)  
**Scope:** `348` (Hall of Mirrors), `349` (Veiled Throne), `355` (Undercroft of Echoes), and `350–354` (Lucent Athenaeum Mindscape Gym 12 — Warden Ilsa Marr).  
**Critic Certification (Pass 2):** **CERTIFIED GOLD PASS — `8 / 8` Maps PASS · `0` P0 · `0` P1 · Mean `9.26 / 10`** (`348: 9.1`, `349: 9.4`, `350: 9.2`, `351: 9.3`, `352: 9.4`, `353: 9.2`, `354: 9.4`, `355: 9.1`).  
**Build & Runtime Proof:**
- `build.py --strict --only 348 349 350 351 352 353 354 355` -> **`8 maps; 0 warnings`** (all `GATE ok` on `350, 351, 352`)
- `verify.py roundtrip` -> **`8/8` byte-identical**
- Independent Python two-walker BFS proofs (including exhaustive `2,719`-state `0`-softlock proof on `352`) & 5-reader liar uniqueness proof -> **4/4 PASS**
- Authentic `/usr/bin/ruby` Essentials v21.1 harness directly against compiled `Map348/350/351/352.rxdata` -> **7/7 PASS** (`@bumping && !was_bumping` wall-bump edge trigger, `8/8` `ThoughtTile` `trigger=0 + through=False`, `0` softlocks, `const_set` module scoping, monotonic non-moonwalking `348` lag), `0` events with `trigger == 0 && through == true` across all 8 maps, `0` bare `return` keywords
- Zero Claude-owned paths touched (`plugins/`, `pbs/`, `story/`, `tools/`, `design/`, `audio/gemini_cc0/`, `mapgen/ruby/`)

---

## 1. Delivered Maps (`8` Maps)

| ID | Name | Size | Tileset | Field | Highlights |
|---:|---|---|---|---|---|
| **348** | Palace of Glass - Hall of Mirrors | `41×17` | TS 59 | `:INVERSE` | Sweeping east–west ivory-and-gold mirrored gallery, fluted colonnade, royal blue medallion runner, 3 hanging chandeliers, 4 north mirror alcoves with eerie **lagging reflection** shades (`pf_reflection_shade.png` gliding 2 steps behind player via `PrismfallHallMirrors`), Synod Attendants, hidden `STARPIECE`, locked West Exit `(1,8)→347 (18,10,down)` & East Arch `(39,8)→349 (13,25,up)`. |
| **349** | Palace of Glass - Veiled Throne | `27×27` | TS 59 | `:INVERSE` | Monumental void-sculpted octagonal Antumbra royal court, cohesive ivory-gold elevated dais climbed by 5-wide white marble stairs, **Archseer Imre Dask (`DASK.png`)** with mirrored Festival delegation & badge-reactive dialogue, formal semicircular ring of **6 crimson Veiled Synod seats** & 6 robed Synod Elders, concentric cyan marble inlays, mud-free mirror basins, South Arch `(13,26)→348 (38,8,left)`. |
| **355** | Palace of Glass - Undercroft of Echoes | `33×31` | TS 57 | `:INVERSE` | Subterranean crypt of reflections of the dead beneath the Palace: dark slate bridges over `PF Sea Cave` mirror-water basins, raised North Sanctum altar with haunted mirror, twin statues, intact braziers, echoing fallen scholar shades (`pf_reflection_shade.png`), canonical trainer **`[CHANNELER, Ione]`**, visible `SPELLTAG`, hidden `DUSKSTONE` (`L2==0`), locked South Exit Stair `(16,29)→347 (28,19,down)`. |
| **350** | Lucent Gym - Entrance ("Reading Room" — TEACH) | `21×17` | TS 59 | `:MINDSCAPE` | Identical 5×5 twin obsidian panes separated by a glowing cyan mirror spine & mud-free sapphire moats; exact **4-step BFS** (`U U U L`) teaching mirrored movement & simultaneous dual-plate lock (`S362`), Gym Guide, canonical trainer **`[SUPERNERD, Bede]`**, locked South Exit `(10,16)→340 (35,17,down)`, North Portal `(10,4)→351`. |
| **351** | Lucent Gym - Puzzle Room 1 ("Mirror Hall" — TWIST) | `29×25` | TS 59 | `:MINDSCAPE` | **EXACT canonical 9×9×2 board** from `design/GYM_PUZZLES.md` (`your pane @(2,8)`, `reflection pane @(18,8)`), high-contrast ivory-gold walls on dark obsidian floor; independent Python BFS & live Ruby harness prove **exact 26-step shortest path** (`U U R R R R U R R U U U L L L L L L D R R U R U U L`) unlocking `S360`, Apprentice Ada with all 3 canonical hints + reset + skip, Reset & Return Crystals, canonical trainers **`[PSYCHIC_M, Caspian]`** & **`[PSYCHIC_F, Cassia]`**. |
| **352** | Lucent Gym - Puzzle Room 2 ("Swap Atrium" — COMBINE) | `29×25` | TS 59 | `:MINDSCAPE` | Two 9×9 panes combining **Swap Pads** (`pf_swap_pad.png`) & **Thought Tiles** (`pf_thought_tile.png`, `through: false` solid to Player / 100% walkable to Reflection): Goal P sealed in a Thought-Tile pocket, Goal Q ringed by Thought Tiles; proven **20-step solution** (`U U U R* D L D L L L U U* U L L L U L L R`, 2 swaps) + **UNSOLVABLE without swap** + **UNSOLVABLE if Thought Tiles blocked reflection**, 3 Reset Crystals (South Foyer, P-pocket, Pane B — 0 softlocks!), Apprentice Ada, canonical trainers **`[PSYCHIC_M, Leander]`** & **`[PSYCHIC_F, Orla]`**, framed East Side Door `(27,20)→353`. |
| **353** | Lucent Gym - Puzzle Room 3 ("The Quiet Room" — MASTERY) | `29×25` | TS 59 | `:MINDSCAPE` | Optional Mastery chamber off `352` (off critical path), void-sculpted into a serene `17×13` Athenaeum Inner Sanctum + candlelit antechamber hosting canonical trainer **`[CHANNELER, Morgane]`**; 5 sealed glass doors, 5 Athenaeum Readers (A–E) with exact canonical statements, wall rule *"Exactly two readers lie."* Python uniqueness proof verifies **Door 4 is UNIQUE** (liars C & D); wrong doors sigh & reset cleanly to `(14,22)`; Door 4 reveals Ilsa's unsent letter to Valen + awards **`2× MAGICALSEED`** + **`TWISTEDSPOON`** + sets **`S363` (`G12_QUIET_DONE`)**. |
| **354** | Lucent Gym - Warden Arena | `21×17` | TS 59 | `:MINDSCAPE` | Void-sculpted octagonal Hall of Mirrors over mud-free deep sapphire mirror-water, cohesive sleek glass `TER` dais & white marble steps, **Warden Ilsa Marr (`ILSA.png`)** single battle `Prismfall.gym_battle(pfm_gym(:LEADER_ILSA), double: false)`, awards **Badge 12 (Candour Badge)** + **TM29 (Psychic)** + sets **`V134 = 5`**, Quiet Room `S363` reaction dialogue, animated golden-cyan Return Mirror Pad `(16,12)→350 (10,15,down)`. |

---

## 2. Custom Pixel-Art Overworld Sprites Added
Saved identically to BOTH `graphics/Characters/` and `art/out/Graphics/Characters/`:
- **`pf_mirror_plate.png`** (`128×128` RGBA, `32×32/cell`): 4-row mirror pressure plate sheet (`down`=unpressed silver-indigo, `left`=energized gold-cyan cleared, `right`=sapphire Goal P, `up`=amethyst Goal Q).
- **`pf_swap_pad.png`** (`128×128` RGBA, `32×32/cell`): animated twin counter-rotating cyan & magenta swap rune pad (`down`), plus golden-cyan Mindscape Return Warp Pad (`left`, used in `354`).
- **`pf_thought_tile.png`** (`128×128` RGBA, `32×32/cell`): animated shimmering amethyst-violet crystalline psychic Thought Tile barrier (`through: false` to Player, walkable to Reflection).
- **`pf_reflection_pc.png`** (`128×192` RGBA, `32×48/cell`, exact `PLAYER_A.png` proportions): gleaming ice-silver & mirror-cyan translucent reflection of the PC with crisp rim highlights across all 4 directions & walk frames.
- **`pf_reflection_shade.png`** (`128×192` RGBA, `32×48/cell`, exact `PLAYER_A.png` proportions): eerie smoky indigo-violet spectral silhouette used for `348` lagging alcove reflections & `355` fallen scholar echoes.

---

## 3. Canonical Flags to Merge into `mapgen/flags.yaml` (`0` Collisions)
Specs use exact integer IDs so `mapgen/flags.yaml` was not touched by this batch. Please merge:
```yaml
switches:
  360: G12_HALL          # 351 Mirror Hall cleared (north gate unlocked)
  361: G12_ATRIUM        # 352 Swap Atrium cleared (north gate unlocked)
  362: G12_GALLERY       # 350 Reading Room teach cleared (north gate unlocked)
  363: G12_QUIET_DONE    # 353 The Quiet Room Mastery cleared (Ilsa reaction + unsent letter)
variables:
  360: G12_RESETS        # Gym 12 mirror reset counter (Apprentice Ada hint tiers 0/1/2+)
```
*(Existing flags referenced: `S301 PUZZLE_SKIP`, `V134 CH13_STEP` set to `>= 5` upon defeating Ilsa in `354`.)*

---

## 4. Locked Cross-Batch Warp Parity (Batch 3K `340 / 347` ↔ Batch 3L `348 / 350 / 355`)
Cross-batch exits use `pbRgssExists?("Data/MapNNN.rxdata")` guarded runtime transfers so `build.py --strict` yields `0` warnings pre-merge and transfers natively with zero edits once Batch 3K is present:
- **`348` `(1, 7..9)` centered at `(1, 8)`** → `347` `(18, 10)` facing `down` | Arrival on `348` from `347`: `(2, 8)` facing `right` (passable, clear, no event)
- **`355` `(15..17, 29)` centered at `(16, 29)`** → `347` `(28, 19)` facing `down` | Arrival on `355` from `347`: `(16, 28)` facing `up` (passable, clear, no event)
- **`350` `(9..11, 16)` centered at `(10, 16)`** → `340` `(35, 17)` facing `down` | Arrival on `350` from `340`: `(10, 15)` facing `up` (passable, clear, no event)

---

## 5. Recommended Claude Drop-In Plugin Module (`mapgen/ruby/020_Gym12Mirror.rb`)

### Why Essentials v21.1 Needed Dedicated Mirror & Wall-Bump Desync Support
During Python BFS verification of canonical `351 Mirror Hall` (`design/GYM_PUZZLES.md` L1451–1464), we proved mathematically that **`351` is unsolvable if the Reflection only moves on `:on_step_taken`**: steps `5, 6, 14–19, 22, 24, 25` require **wall-bump desyncs** where the player presses a direction into a wall (`p_blk=True`) and stays put while the Reflection still takes its mirrored step `(-dx, dy)`. In stock Essentials v21.1, blocked movement calls `Game_Player#move_generic` without firing `:on_step_taken`.

### Works Out-of-the-Box Today + Zero-Conflict Drop-In for `mapgen/ruby/`
Maps `350, 351, 352` embed a save/reload-proof `parallel` bootstrap (`Gym12MirrorRuntime` at `(0, 0)`) guarded by `unless defined?(::PrismfallGym12)` (and `348` embeds `HallOfMirrorsRuntime` guarded by `unless defined?(::PrismfallHallMirrors)`), so Gym 12 and the Hall of Mirrors work **100% live immediately**. Whenever Claude promotes this into `mapgen/ruby/020_Gym12Mirror.rb`, the map-event bootstrap automatically becomes a zero-cost no-op:

```ruby
#===============================================================================
# Prismfall Maps - 020 Gym 12 Lucent Mindscape Mirror, Swap Pad & Thought Tiles
#===============================================================================
module PrismfallGym12
  ROOMS = {
    350 => {
      :a => [3, 6, ["#######", "#.....#", "#...P.#", "#.....#", "#.....#", "#.....#", "#######"]],
      :b => [11, 6, ["#######", "#.....#", "#.Q...#", "#.....#", "#.....#", "#.....#", "#######"]],
      :p_start => [8, 11],
      :r_start => [12, 11],
      :goal_p => [7, 8],
      :goal_q => [13, 8],
      :clear_sw => 362,
      :clear_msg => "The mirrored plates chime in unison! 'See? It's only you, the other way round.' The north glass gate slides open!"
    },
    351 => {
      :a => [2, 8, ["#########", "#.##..P.#", "#...#...#", "#.....###", "#.#.....#", "#...###.#", "#...#..##", "#...#...#", "#########"]],
      :b => [18, 8, ["#########", "#......Q#", "#...#..##", "#.......#", "#....##.#", "#.##..#.#", "#...##.##", "###.....#", "#########"]],
      :p_start => [3, 15],
      :r_start => [25, 15],
      :goal_p => [8, 9],
      :goal_q => [25, 9],
      :clear_sw => 360,
      :clear_msg => "Both glass plates ring together across the Mirror Hall! The north gate slides open!"
    },
    352 => {
      :a => [2, 8, ["#########", "#.###.P.#", "#...#...#", "#...#TTT#", "#.S.....#", "#.##.##.#", "#.......#", "#..#....#", "#########"]],
      :b => [18, 8, ["#########", "#....#T##", "#...#TQT#", "#....TT.#", "#.S..#..#", "#..#....#", "#.....#.#", "#....#..#", "#########"]],
      :p_start => [3, 15],
      :r_start => [25, 15],
      :goal_p => [8, 9],
      :goal_q => [24, 10],
      :clear_sw => 361,
      :clear_msg => "Mind and reflection lock into harmony! The Swap Atrium's north glass gate slides open!"
    }
  }

  module_function

  def room_cfg(mid = ($game_map ? $game_map.map_id : nil))
    ROOMS[mid]
  end

  def cell_char(cfg, x, y)
    res = nil
    [:a, :b].each do |pk|
      ox, oy, grid = cfg[pk]
      lx = x - ox
      ly = y - oy
      if ly >= 0 && ly < grid.length && lx >= 0 && lx < grid[0].length
        res = [pk, grid[ly][lx]]
      end
    end
    res
  end

  def in_pane_interior?(cfg, x, y)
    c = cell_char(cfg, x, y)
    if c
      pk = c[0]
      ox, oy, grid = cfg[pk]
      lx = x - ox
      ly = y - oy
      lx > 0 && lx < grid[0].length - 1 && ly > 0 && ly < grid.length - 1
    else
      false
    end
  end

  def refl_walkable?(cfg, x, y)
    c = cell_char(cfg, x, y)
    c ? (c[1] != "#") : false
  end

  def swap_blocked_dest?(cfg, x, y)
    c = cell_char(cfg, x, y)
    c ? (c[1] == "T" || c[1] == "Q") : true
  end

  def is_swap_pad?(cfg, x, y)
    c = cell_char(cfg, x, y)
    c ? (c[1] == "S") : false
  end

  def mirror_dir(d)
    (d == 4) ? 6 : ((d == 6) ? 4 : d)
  end

  def dir_delta(d)
    case d
    when 2 then [0, 1]
    when 4 then [-1, 0]
    when 6 then [1, 0]
    when 8 then [0, -1]
    else [0, 0]
    end
  end

  def clear_moved_event(mid, ev)
    if ev && defined?($PokemonMap) && $PokemonMap
      $PokemonMap.movedEvents.delete([mid, ev.id]) if $PokemonMap.respond_to?(:movedEvents) && $PokemonMap.movedEvents
      $PokemonMap.erasedEvents.delete([mid, ev.id]) if $PokemonMap.respond_to?(:erasedEvents) && $PokemonMap.erasedEvents
    end
  end

  def snap_reflection(mid)
    cfg = ROOMS[mid]
    if cfg && $game_map && $game_map.map_id == mid
      refl = PrismfallPuzzles.event("Reflection")
      if refl
        rx, ry = cfg[:r_start]
        clear_moved_event(mid, refl)
        refl.moveto(rx, ry)
        refl.direction = 8
        refl.straighten if refl.respond_to?(:straighten)
      end
    end
  end

  def reset_room(mid, move_player = true, count_reset = true)
    cfg = ROOMS[mid]
    if cfg && $game_map && $game_map.map_id == mid
      $game_variables[360] = $game_variables[360].to_i + 1 if count_reset
      px, py = cfg[:p_start]
      rx, ry = cfg[:r_start]
      refl = PrismfallPuzzles.event("Reflection")
      if refl
        clear_moved_event(mid, refl)
        refl.moveto(rx, ry)
        refl.direction = 8
        refl.straighten if refl.respond_to?(:straighten)
      end
      if move_player && $game_player
        $game_player.moveto(px, py)
        $game_player.direction = 8
        $game_player.straighten if $game_player.respond_to?(:straighten)
      end
      @prev_map = mid
      @prev_pos = $game_player ? [$game_player.x, $game_player.y] : [px, py]
      $game_map.need_refresh = true
      $game_map.refresh
    end
  end

  def check_goal(mid, cfg, refl)
    sw = cfg[:clear_sw]
    if !$game_switches[sw] && $game_player && refl
      gp = cfg[:goal_p]
      gq = cfg[:goal_q]
      if $game_player.x == gp[0] && $game_player.y == gp[1] && refl.x == gq[0] && refl.y == gq[1]
        $game_switches[sw] = true
        pbSEPlay("Ring Glass Harmonic", 95, 105) rescue pbSEPlay("Anim/HealBell", 90, 110)
        $game_map.need_refresh = true
        $game_map.refresh
        pbMessage(_INTL(cfg[:clear_msg]))
      end
    end
  end

  def apply_mirror_move(mid, cfg, dx, dy, player_moved)
    refl = PrismfallPuzzles.event("Reflection")
    if refl && $game_player
      mdx = -dx
      mdy = dy
      mdir = (mdx < 0) ? 4 : ((mdx > 0) ? 6 : ((mdy < 0) ? 8 : 2))
      refl.direction = mdir
      nrx = refl.x + mdx
      nry = refl.y + mdy
      refl.moveto(nrx, nry) if refl_walkable?(cfg, nrx, nry)
      if player_moved && is_swap_pad?(cfg, $game_player.x, $game_player.y)
        if swap_blocked_dest?(cfg, refl.x, refl.y)
          pbSEPlay("Player bump", 75, 115) rescue nil
        else
          px, py = $game_player.x, $game_player.y
          rx, ry = refl.x, refl.y
          pdir = $game_player.direction
          rdir = refl.direction
          $game_player.moveto(rx, ry)
          $game_player.direction = mirror_dir(pdir)
          refl.moveto(px, py)
          refl.direction = mirror_dir(rdir)
          pbSEPlay("Ring Glass Harmonic", 80, 125) rescue pbSEPlay("Exclaim", 80, 115)
          @prev_pos = [$game_player.x, $game_player.y]
        end
      end
      check_goal(mid, cfg, refl)
    end
  end

  def on_enter_map
    if $game_map && ROOMS[$game_map.map_id]
      mid = $game_map.map_id
      snap_reflection(mid)
      @prev_map = mid
      @prev_pos = $game_player ? [$game_player.x, $game_player.y] : nil
    end
  end

  def on_player_step
    if $game_map && $game_player && ROOMS[$game_map.map_id]
      mid = $game_map.map_id
      cfg = ROOMS[mid]
      curr = [$game_player.x, $game_player.y]
      if @prev_map != mid || !@prev_pos
        @prev_map = mid
        @prev_pos = curr
      else
        prev = @prev_pos
        @prev_pos = curr
        dx = curr[0] - prev[0]
        dy = curr[1] - prev[1]
        prev_in = in_pane_interior?(cfg, prev[0], prev[1])
        curr_in = in_pane_interior?(cfg, curr[0], curr[1])
        if (!prev_in && curr_in) || (prev_in && !curr_in)
          snap_reflection(mid) if !$game_switches[cfg[:clear_sw]]
        elsif prev_in && curr_in && (dx.abs + dy.abs == 1)
          apply_mirror_move(mid, cfg, dx, dy, true)
        end
      end
    end
  end

  def on_player_bump(dir)
    if $game_map && $game_player && ROOMS[$game_map.map_id]
      mid = $game_map.map_id
      cfg = ROOMS[mid]
      if in_pane_interior?(cfg, $game_player.x, $game_player.y)
        dx, dy = dir_delta(dir)
        if dx.abs + dy.abs == 1
          @prev_map = mid
          @prev_pos = [$game_player.x, $game_player.y]
          apply_mirror_move(mid, cfg, dx, dy, false)
        end
      end
    end
  end
end

if defined?(Game_Player) && Game_Player.method_defined?(:move_generic) && !Game_Player.method_defined?(:pf_g12_move_generic)
  class Game_Player
    alias pf_g12_move_generic move_generic
    def move_generic(dir, turn_enabled = true)
      ox = @x
      oy = @y
      was_bumping = @bumping
      pf_g12_move_generic(dir, turn_enabled)
      PrismfallGym12.on_player_bump(dir) if @x == ox && @y == oy && @bumping && !was_bumping
    end
  end
end

EventHandlers.add(:on_enter_map, :prismfall_gym12_enter, proc { |_old_map_id|
  PrismfallGym12.on_enter_map
})

EventHandlers.add(:on_step_taken, :prismfall_gym12_mirror, proc { |event|
  if defined?($scene) && $scene.is_a?(Scene_Map) && event == $game_player && $game_map
    PrismfallGym12.on_player_step
  end
})
```
