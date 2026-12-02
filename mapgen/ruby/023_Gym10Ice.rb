#===============================================================================
# Prismfall Maps - 023 Gym 10 (the Lake Hall, Rimeholt): ice cracks and sliding ice blocks
# (mapgen/ruby/023_Gym10Ice.rb, copied by build.py)
#-------------------------------------------------------------------------------
# Gemini's runtime for maps 310-315 (gemini_recommends/2026-12-01_act3-rimeholt-gym10-vault-depths §4), promoted from
# the bootstrap event "Gym10IceRuntime" on those maps (it is guarded by `unless defined?(::PrismfallGym10)`, so with
# this file loaded it does nothing). Read before installing: no shell, no file access, no Prismfall code disabled.
# One change: a crack is an event named exactly "Crack x,y". The bootstrap matched the PREFIX "Crack", which also
# caught 312's "Crackwalk Cleared Trigger" on the exit tile (18, 7): walking back over the exit dropped you into the
# grotto. The proof (mapgen/puzzles/lakehall.py) models exactly these rules.
#   * Essentials' pbSlideOnIce runs first on every step; then a crack: intact -> cracked (A); cracked (A) or broken
#     (B) -> you fall (A becomes B) to 316 and its ladder brings you back to the room's start; plugged (C) stops a slide.
#   * push_block: USE on a "Block N" while standing still slides it over Ice until something stops it; on a broken
#     crack it sinks and plugs it (C). Liv's reset_room puts cracks, blocks and you back.
#===============================================================================
module PrismfallGym10
  CRACK_NAME = /\ACrack \d+,\d+\z/
  ROOMS      = [310, 311, 312, 315]

  module_function

  def crack?(ev);      return ev && ev.name.to_s =~ CRACK_NAME;                                             end
  def crack_at(x, y);  return $game_map.events.values.find { |e| e.x == x && e.y == y && crack?(e) };        end
  def cracks;          return $game_map.events.values.select { |e| crack?(e) };                              end

  def queue_fall(mid, ev_id, shattered); @pending_fall = [mid, ev_id, shattered]; end

  def consume_fall
    f = @pending_fall
    @pending_fall = nil
    return f
  end

  def tile_passable_ice?(x, y, d)
    return false if !$game_map || !$game_map.valid?(x, y)
    bit = (1 << ((d / 2) - 1)) & 0x0f
    [2, 1, 0].each do |i|
      tid = $game_map.data[x, y, i]
      next if tid == 0
      pas = $game_map.passages[tid]
      return false if (pas & bit) != 0 || (pas & 0x0f) == 0x0f
      return true if $game_map.priorities[tid] == 0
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
      cr = crack_at(ev.x, ev.y)
      next if !cr || !PrismfallPuzzles.self_switch(cr, "B") || PrismfallPuzzles.self_switch(cr, "C")
      PrismfallPuzzles.set_self_switch(cr, "A", false)
      PrismfallPuzzles.set_self_switch(cr, "B", false)
      PrismfallPuzzles.set_self_switch(cr, "C", true)
      PrismfallPuzzles.set_self_switch(ev, "A", true)
      pbSEPlay("Battle damage weak", 90, 95)
      $game_map.need_refresh = true
      $game_map.refresh
      break
    end
    pfp_save(save_key, block_names) if n > 0
    return n
  end

  def reset_room(fx, fy, save_key = nil, block_homes = [])
    @pending_fall = nil
    pbFadeOutIn do
      $PokemonGlobal.ice_sliding = false if $PokemonGlobal
      $game_player.walk_anime = true if $game_player
      cracks.each { |ce| ["A", "B", "C"].each { |k| PrismfallPuzzles.set_self_switch(ce, k, false) } }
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

  # 315's safety lines (layouts/story_ch11.py): back to the room's start with the room as it is (the proof found the
  # west channel, x 4 rows 5-10, holds you once the blocks are moved: no fall, no Liv).
  def safety_line(fx, fy)
    pbFadeOutIn do
      $PokemonGlobal.ice_sliding = false if $PokemonGlobal
      $game_player.walk_anime = true if $game_player
      $game_player.moveto(fx, fy)
      $game_player.direction = 8
      $game_player.straighten
    end
  end
end

EventHandlers.add(:on_step_taken, :prismfall_gym10_cracks, proc { |event|
  next if !$scene.is_a?(Scene_Map) || event != $game_player || !$game_map
  mid = $game_map.map_id
  next if !PrismfallGym10::ROOMS.include?(mid)
  cr = PrismfallGym10.crack_at($game_player.x, $game_player.y)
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
