# Proposal — Act 3 Batch 3I: Rimeholt Completion, Anja's Frozen Lake Gym 10 & Ice Vault Depths (9 Maps: `309–316, 318`)

**Date:** 2026-12-01  
**Author:** Gemini (Act 3 World-Building & Gym Pipeline)  
**Scope:** `309` (Sinking Quarter), `314` (Net Row), `310–313, 315–316` (Rimeholt Lake Hall — Gym 10, Warden Anja Sorrel), `318` (Whalebone Keep - Ice Vault Depths, Whalesong Cavern & Kyogre's Abyssal Basin).  
**Final Critic Sign-Off (Pass 4):** **`9/9` PASS — Mean `9.11 / 10` (`0` P0, `0` P1)**: `309 (8.9)`, `310 (9.2)`, `311 (9.1)`, `312 (9.1)`, `313 (9.3)`, `314 (8.9)`, `315 (9.2)`, `316 (9.0)`, `318 (9.3)`.  
**Build & Runtime Proof:** `build.py --strict --only 309..318` (`9 maps; 0 warnings`), `verify.py roundtrip` (`9/9` byte-identical), live `/usr/bin/ruby` Essentials v21.1 harness (`7/7` assertions passing directly against compiled `Map312.rxdata`), `0` Claude-owned paths touched.

---

## 1. Delivered Maps (`9` Maps — Completes 100% of Rimeholt, Gym 10 & Whalebone Keep!)

| ID | Name | Tileset | Field | Highlights |
|---:|---|---|---|---|
| **309** | Rimeholt - Sinking Quarter | TS 52 | `:FROZEN_LAKE` | Twin elevated bank stairs clear of NW cottage door, steel-piled Meridian Heat Towers + Harbour Bellpost, diagonal steaming fracture bridges, thaw-reactive NPCs (`S128/V107`), Cameo #5 **Alexandra** ("Crystal Sleep"), unified icy fjord shoreline, full `300↔309` & `304↔309` warp parity. |
| **314** | Rimeholt - Net Row | TS 52 | `:SNOWY_MOUNTAIN` | Stilted Nordic fisher piers over cut Lake Rime fjord leads (`tag==6`), transparent-base wharf gear, clear East Bluff winch crane workpad, canonical Net-Mender & thaw-reactive fisherfolk, full `300↔314` warp parity. |
| **310** | Rimeholt Gym - Entrance ("Boathouse") | TS 59 | `:FROZEN_LAKE` | TEACH room (5-slide `F→E`, optional 2-slide `F→Pearl` teaching single-pass frost cracks), symmetric whale banners & Nordic double-door, deep glacial `RJ Sea deep` moats, Net-Mender crack refreeze option, `HIKER Torkel`. |
| **311** | Rimeholt Gym - Puzzle Room 1 ("Ice Hall") | TS 59 | `:FROZEN_LAKE` | TWIST room (exact 17-slide grid matching `design/GYM_PUZZLES.md`, 5 custom high-contrast `pf_ice_crack.png` cracks, Apprentice Liv at `(22,22)`, `COOLTRAINER_F Annika`, `SWIMMER_M Rurik`, North Landing return sled-rope). |
| **312** | Rimeholt Gym - Puzzle Room 2 ("Crackwalk") | TS 59 | `:FROZEN_LAKE` | COMBINE room (exact 16-action 2-block + 4-crack grid, action-triggered ice block pushing via `PrismfallGym10.push_block`, recessed East Side Door to `315 The Sounding`, `COOLTRAINER_F Saga`, `COOLTRAINER_M Jokull`, Apprentice Liv). |
| **315** | Rimeholt Gym - The Sounding (Mastery) | TS 59 | `:FROZEN_LAKE` | MASTERY room (`21×19`, dark Nordic timber north wall matching `310–313`, exact 33-action / 6-push 3-block + 8-crack grid, Anja's family sounding-line coffer awarding `2× ELEMENTALSEED` + `NEVERMELTICE` + `S352`, Apprentice Liv facing right, carved `pf_roadstone` plaque). |
| **313** | Rimeholt Gym - Warden Arena | TS 59 | `:FROZEN_LAKE` | Warden Anja Sorrel single battle (`Prismfall.gym_battle(pfm_gym(:LEADER_ANJA), double: false)`), awards **Badge 10 (Sounding Badge)** + **TM13 (Ice Beam)** + `V132 = 4`, glowing animated `pf_ice_warp_pad.png` shortcut back to `310`, `0` `tag==12` tiles. |
| **316** | Rimeholt Gym - Under-Ice Grotto | TS 57 | `:FROZEN_LAKE` | Fall cavern beneath Lake Rime (`0` `tag==12`), 2-tile climb-out ladder anchored flush on north glacier cliff `(9, 2..3)` returning via `V351` to `311/312/315` (fallback `310`), dark `PF Sea Cave` meltwater pools, `ICESTONE` + hidden `PEARL`. |
| **318** | Whalebone Keep - Ice Vault Depths | TS 57 | `:FROZEN_LAKE` | Full Whalesong acoustic puzzle cavern (`V561`, `S561–S565`), 4 pitch-coded Song Pillars & 5 sealed ice-wall chokes (proven 0 gate leaks, Pre-Thaw & Post-Thaw dual-state solvable + out-of-order recovery), dramatic 7×3 dark `PF Sea Cave` **Kyogre's Abyssal Basin** with glacier-ice apron & story-reactive Lore Monolith (`S128/V107`, `S129`, `S352`), full `308↔318` warp parity. |

---

## 2. Custom Pixel-Art Overworld Sprites Added
- `graphics/Characters/pf_ice_crack.png` (+ `art/out/Graphics/Characters/`) — `128×128` (`32×32/cell`, draws strictly beneath `$game_player`'s feet):
  - `down` = Intact steel-blue hairline star-crack (high contrast on cyan `10396` ice)
  - `left` = Cracked once (`A`, bold dark-indigo spiderweb — 1 pass left)
  - `right` = Broken hole (`B`, jagged obsidian open-water drop -> `316`)
  - `up` = Plugged rough ice (`C`, frosted rubble plug that halts slides cleanly)
- `graphics/Characters/pf_ice_warp_pad.png` (+ `art/out/Graphics/Characters/`) — `128×128` (`32×32/cell`), 4-frame pulsing Nordic cyan-and-gold frost-rune warp pad for `313 (16, 13)`.

---

## 3. Flags Registered in `mapgen/flags.yaml` (`0` Collisions)
- **Gym 10 Switches:** `G10_HALL (350)`, `G10_CRACKWALK (351)`, `G10_SOUNDING (352)`
- **Gym 10 Variables:** `G10_FALLS (350)`, `G10_RETURN_ROOM (351)`
- **Ice Vault Depths (D13) Switches:** `D13_WALL_LOW (561)`, `D13_WALL_MID (562)`, `D13_WALL_HIGH (563)`, `D13_WALL_WHALE (564)`, `D13_SANCTUM_DOOR (565)`
- **Ice Vault Depths (D13) Variables:** `D13_WHALESONG (561)`

---

## 4. Recommended Claude Drop-In Plugin Module (`mapgen/ruby/019_Gym10Ice.rb`)

### Why Essentials v21.1 Needed Dedicated Ice-Crack & Ice-Block Helpers
During live-engine forensic QA against `Scripts.rxdata` (`Game_Player`, `Game_Character`, `Game_Map`, `Overworld`, `Overworld_Metadata`), two Essentials v21.1 constraints were caught:
1. **`Crack` events (`trigger: touch`) never fire mid-slide:** `pbSlideOnIce` sets `$PokemonGlobal.ice_sliding = true` inside `:on_step_taken` BEFORE `Game_Player#update_event_triggering` L542 aborts on `forced_movement?`.
2. **`Block N` events cannot move on `:Ice` tiles:** `Game_Map#passable?(x, y, d, self_event)` L199–200 returns `false` whenever `terrain.ice` for all non-player events (`self_event != $game_player`), blocking `PrismfallPuzzles.can_shift?` unconditionally.

### Works Right Now Out-of-the-Box + Zero-Conflict Drop-In for `mapgen/ruby/`
Because `mapgen/ruby/` is Claude-owned, we did **not** write `mapgen/ruby/019_Gym10Ice.rb` directly. Instead, Maps `310, 311, 312, 315` include a save/reload-proof `parallel` bootstrap event (`Gym10IceRuntime` at `(0, 0)`) guarded by `unless defined?(::PrismfallGym10)` so Gym 10 plays **100% live immediately**.

Whenever Claude prefers to promote this into `mapgen/ruby/019_Gym10Ice.rb`, simply drop in the module below — the map-event bootstrap automatically becomes a zero-cost no-op with zero double-registration:

```ruby
#===============================================================================
# Prismfall Maps - 019 Gym 10 Frozen Lake Ice Cracks & Sliding Ice Blocks
#===============================================================================
module PrismfallGym10
  module_function

  def queue_fall(mid, ev_id, shattered)
    @pending_fall = [mid, ev_id, shattered]
  end

  def consume_fall
    f = @pending_fall
    @pending_fall = nil
    f
  end

  def tile_passable_ice?(x, y, d)
    return false if !$game_map || !$game_map.valid?(x, y)
    bit = (1 << ((d / 2) - 1)) & 0x0f
    [2, 1, 0].each do |i|
      tid = $game_map.data[x, y, i]
      next if tid == 0
      pas = $game_map.passages[tid]
      return false if (pas & bit) != 0 || (pas & 0x0f) == 0x0f
      return true  if $game_map.priorities[tid] == 0
    end
    return true
  end

  def can_slide_ice_block?(ev, dir)
    dx, dy = PrismfallPuzzles::DIRS[dir] || [0, 0]
    return false if !ev || (dx == 0 && dy == 0)
    nx = ev.x + dx
    ny = ev.y + dy
    return false if !$game_map.valid?(nx, ny)
    return false if !$game_map.terrain_tag(nx, ny).ice
    return false if $game_player.x == nx && $game_player.y == ny
    return false if !tile_passable_ice?(ev.x, ev.y, dir) || !tile_passable_ice?(nx, ny, 10 - dir)
    return false if PrismfallPuzzles.blocked_by_event?(nx, ny, [ev])
    return true
  end

  def push_block(ev, save_key, block_names)
    return 0 if !ev || ($PokemonGlobal && $PokemonGlobal.ice_sliding)
    dir = $game_player.direction
    return 0 if !can_slide_ice_block?(ev, dir)
    pbSEPlay("Strength push", 80, 115)
    n = 0
    while n < 64 && can_slide_ice_block?(ev, dir)
      PrismfallPuzzles.shift(ev, dir)
      PrismfallPuzzles.wait_while { ev.moving? }
      n += 1
      cr = PrismfallPuzzles.event_at(ev.x, ev.y, "Crack")
      if cr && PrismfallPuzzles.self_switch(cr, "B") && !PrismfallPuzzles.self_switch(cr, "C")
        PrismfallPuzzles.set_self_switch(cr, "A", false)
        PrismfallPuzzles.set_self_switch(cr, "B", false)
        PrismfallPuzzles.set_self_switch(cr, "C", true)
        PrismfallPuzzles.set_self_switch(ev, "A", true)
        pbSEPlay("Battle damage weak", 90, 95)
        $game_map.need_refresh = true
        $game_map.refresh
        break
      end
    end
    pfp_save(save_key, block_names) if n > 0
    return n
  end

  def reset_room(fx, fy, save_key = nil, block_homes = [])
    @pending_fall = nil
    pbFadeOutIn do
      $PokemonGlobal.ice_sliding = false if $PokemonGlobal
      $game_player.walk_anime = true if $game_player
      PrismfallPuzzles.events("Crack").each do |ce|
        ["A", "B", "C"].each { |k| PrismfallPuzzles.set_self_switch(ce, k, false) }
      end
      pfp_forget(save_key) if save_key
      mid = $game_map.map_id
      block_homes.each do |bname, bx, by|
        be = PrismfallPuzzles.event(bname)
        next if !be
        PrismfallPuzzles.set_self_switch(be, "A", false)
        if defined?($PokemonMap) && $PokemonMap
          $PokemonMap.movedEvents.delete([mid, be.id]) if $PokemonMap.respond_to?(:movedEvents) && $PokemonMap.movedEvents
          $PokemonMap.erasedEvents.delete([mid, be.id]) if $PokemonMap.respond_to?(:erasedEvents) && $PokemonMap.erasedEvents
        end
        be.moveto(bx, by)
      end
      $game_player.moveto(fx, fy)
      $game_player.direction = 8
      $game_player.straighten
      $game_map.need_refresh = true
      $game_map.refresh
    end
  end
end

EventHandlers.add(:on_step_taken, :prismfall_gym10_cracks, proc { |event|
  next if !$scene.is_a?(Scene_Map) || event != $game_player || !$game_map
  mid = $game_map.map_id
  next if ![310, 311, 312, 315].include?(mid)
  cr = PrismfallPuzzles.event_at($game_player.x, $game_player.y, "Crack")
  next if !cr
  a = PrismfallPuzzles.self_switch(cr, "A")
  b = PrismfallPuzzles.self_switch(cr, "B")
  c = PrismfallPuzzles.self_switch(cr, "C")
  if c
    if $PokemonGlobal && $PokemonGlobal.ice_sliding
      $PokemonGlobal.ice_sliding = false
      $game_player.walk_anime = true
      $game_player.straighten
      pbSEPlay("Player bump", 65, 110)
    end
  elsif a || b
    if $PokemonGlobal
      $PokemonGlobal.ice_sliding = false
      $game_player.walk_anime = true
      $game_player.straighten
    end
    PrismfallGym10.queue_fall(mid, cr.id, a && !b)
  else
    PrismfallPuzzles.set_self_switch(cr, "A", true)
    pbSEPlay("Mirror Crack", 75, 115)
    cr.refresh
  end
})

EventHandlers.add(:on_player_step_taken_can_transfer, :prismfall_gym10_fall, proc { |handled|
  next if handled[0]
  fall = PrismfallGym10.consume_fall
  next if !fall
  mid, ev_id, shattered = fall
  handled[0] = true
  if shattered
    $game_self_switches[[mid, ev_id, "A"]] = false
    $game_self_switches[[mid, ev_id, "B"]] = true
    pbSEPlay("Field Shatter", 85, 105)
    $game_map.need_refresh = true
    $game_map.refresh
    msg = _INTL("The ice gives way!")
  else
    pbSEPlay("Anim/Water2", 85, 100)
    msg = _INTL("You drop through the broken ice hole!")
  end
  $game_variables[350] = $game_variables[350].to_i + 1
  $game_variables[351] = mid
  $PokemonGlobal.ice_sliding = false if $PokemonGlobal
  $game_player.walk_anime = true if $game_player
  pbMessage(msg)
  pbFadeOutIn do
    $game_temp.player_new_map_id    = 316
    $game_temp.player_new_x         = 9
    $game_temp.player_new_y         = 8
    $game_temp.player_new_direction = 2
    $scene.transfer_player
  end
})
```
