#===============================================================================
# Prismfall Core - 060 The Tracker: hunt one Pokemon in the grass (Claude, 2026-12-19)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-19: "i liked this one concept from boundless black where there is a dex nav and it allows u to
# hunt the same pokemon in the grass, we should have a variation of that mechanic in our game".
#
# Pause menu > Tracker (once you have the Pokedex). Pick a Pokemon you have seen that lives on this map, in its grass
# or its cave. One patch near you starts to rustle. Walk into it and that Pokemon is there, every time (a Repel does
# not stop it). Beat it or catch it and the chain grows, and another patch stirs a few steps away.
#
#   The chain breaks if you run from the tracked Pokemon or lose to it, or leave the map.
#   Run or ride a bike within two steps of the patch and it slips away to another (the chain holds).
#   A patch left alone for 40 steps goes still and another stirs.
#
#   What the chain is worth (each encounter rolls afresh):
#     chain   5+  1 IV at 31      10+  2      20+  3      30+  4
#     chain   1+  hidden ability (if it has one): 1% a link, at most 25%
#     chain   1+  one egg move in place of a move: 2% a link, at most 50%
#     chain   1+  a shiny patch (it sparkles): a Shiny Charm roll for every 5 links, at most 8
#
# Levels are the map's own, so the cap is never passed, and only what lives on the map can be tracked, so nothing
# arrives early. Not in a side story (someone else's party) or with a partner.
#
# The HUD line and the menu are plain text: art and wording are Gemini's (REVIEW.md, 2026-12-19). Turn it on or off
# for a story beat with Prismfall::Tracker.locked = true / false (saved).
#===============================================================================
class PokemonGlobalMetadata
  attr_accessor :pf_tracker      # { :map, :species, :lo, :hi, :chain, :best => { species => chain }, :locked }
end

module Prismfall
  module Tracker
    SPOT_MIN    = 3         # a patch stirs 3 to 7 steps away
    SPOT_MAX    = 7
    SPOT_STEPS  = 40        # it goes still after this many steps
    SPOOK_RANGE = 2
    PULSE       = 48        # frames between rustles
    IV_STEPS    = [[30, 4], [20, 3], [10, 2], [5, 1]]

    class << self
      attr_accessor :spot        # { :x, :y, :steps, :shiny } on the current map, or nil
      attr_accessor :pending     # true from the step into the patch to the end of that battle
      attr_accessor :note        # a short word for the HUD ("slipped away") and its timer
      attr_accessor :note_timer
    end

    def self.data
      return nil if !$PokemonGlobal
      return ($PokemonGlobal.pf_tracker ||= { :best => {} })
    end

    def self.locked;        return data ? !!data[:locked] : false; end
    def self.locked=(v);    data[:locked] = v ? true : false if data; end
    def self.tracking?;     d = data; return d && d[:species] && d[:map] == ($game_map&.map_id); end
    def self.target;        return tracking? ? data[:species] : nil; end
    def self.chain;         return tracking? ? data[:chain].to_i : 0; end

    def self.available?
      return false if !$player || !$player.has_pokedex || locked
      return false if $game_variables && $game_variables[119].to_i != 0       # a side story
      return false if $PokemonGlobal.partner
      return true
    end

    # The encounter tables this map has right now (time of day, the badge tiers), grass and cave.
    def self.tables
      return [] if !$PokemonEncounters
      time = pbGetTimeNow
      ret = []
      [:Land, :Cave].each do |base|
        t = $PokemonEncounters.find_valid_encounter_type_for_time(base, time)
        next if !t
        list = $PokemonEncounters.instance_variable_get(:@encounter_tables)[t]
        ret.push([base, list]) if list && !list.empty?
      end
      return ret
    end

    # [[species, lo, hi, :Land/:Cave], ...]: what lives here, seen or not
    def self.candidates
      seen = {}
      tables.each do |base, list|
        list.each do |chance, sp, lo, hi|
          k = sp
          if seen[k]
            seen[k][1] = [seen[k][1], lo].min
            seen[k][2] = [seen[k][2], hi].max
          else
            seen[k] = [sp, lo, hi, base]
          end
        end
      end
      return seen.values
    end

    def self.start(species)
      c = candidates.find { |x| x[0] == species }
      return false if !c || !$player.seen?(species)
      d = data
      d[:map] = $game_map.map_id
      d[:species] = species
      d[:lo] = c[1]
      d[:hi] = c[2]
      d[:base] = c[3]
      d[:chain] = 0
      new_spot
      return true
    end

    def self.stop
      d = data
      return if !d
      d[:species] = nil
      d[:map] = nil
      d[:chain] = 0
      self.spot = nil
      self.pending = false
    end

    def self.break_chain
      d = data
      d[:chain] = 0 if d
    end

    def self.grow_chain
      d = data
      d[:chain] = d[:chain].to_i + 1
      d[:best][d[:species]] = [d[:best][d[:species]].to_i, d[:chain]].max
    end

    def self.cave?
      return data && data[:base] == :Cave
    end

    def self.spot_ok?(x, y)
      return false if !$game_map.valid?(x, y)
      return false if x == $game_player.x && y == $game_player.y
      return false if !$game_map.passable?(x, y, 0)
      return false if $game_map.events.values.any? { |e| e.x == x && e.y == y && !e.through && e.character_name.to_s != "" }
      terrain = $game_map.terrain_tag(x, y)
      return true if cave? && !terrain.land_wild_encounters && !terrain.can_surf
      return terrain.land_wild_encounters && terrain.shows_grass_rustle
    end

    def self.shiny_rolls(n = chain)
      return [n / 5, 8].min
    end

    def self.new_spot
      self.spot = nil
      return if !tracking?
      80.times do
        dx = rand(-SPOT_MAX..SPOT_MAX)
        dy = rand(-SPOT_MAX..SPOT_MAX)
        next if [dx.abs, dy.abs].max < SPOT_MIN
        x = $game_player.x + dx
        y = $game_player.y + dy
        next if !spot_ok?(x, y)
        shiny = false
        shiny_rolls.times { shiny = true if rand(65_536) < Settings::SHINY_POKEMON_CHANCE }
        self.spot = { :x => x, :y => y, :steps => SPOT_STEPS, :shiny => shiny, :pulse => 0 }
        return
      end
    end

    def self.on_spot?
      s = spot
      return tracking? && s && $game_player.x == s[:x] && $game_player.y == s[:y]
    end

    def self.say(word)
      self.note = word
      self.note_timer = 120
    end

    def self.step
      return if !tracking?
      if !available?
        stop
        return
      end
      new_spot if !spot
      s = spot
      return if !s
      dist = [($game_player.x - s[:x]).abs, ($game_player.y - s[:y]).abs].max
      if dist > 0 && dist <= SPOOK_RANGE && ($PokemonGlobal.bicycle || $game_player.can_run?)
        say(_INTL("slipped away"))
        new_spot
        return
      end
      s[:steps] -= 1
      if s[:steps] <= 0
        say(_INTL("went still"))
        new_spot
      end
    end

    def self.frame
      return if !tracking? || !spot || !$scene.is_a?(Scene_Map) || !$scene.spriteset
      return if $game_temp.in_menu || $game_temp.message_window_showing
      s = spot
      s[:pulse] = s[:pulse].to_i - 1
      return if s[:pulse] > 0
      s[:pulse] = PULSE
      id = if s[:shiny] then Settings::RUSTLE_SHINY_ANIMATION_ID
           elsif cave? then Settings::DUST_ANIMATION_ID
           else Settings::RUSTLE_NORMAL_ANIMATION_ID
           end
      $scene.spriteset.addUserAnimation(id, s[:x], s[:y], true, 1)
    end

    # The bonuses, on the Pokemon the patch gave
    def self.apply(pkmn)
      n = chain
      ivs = (IV_STEPS.find { |min, _k| n >= min } || [0, 0])[1]
      stats = []
      GameData::Stat.each_main { |s| stats.push(s.id) }
      stats.shuffle.first(ivs).each { |s| pkmn.iv[s] = Pokemon::IV_STAT_LIMIT }
      if n > 0 && rand(100) < [n, 25].min
        hidden = pkmn.species_data.hidden_abilities
        pkmn.ability_index = 2 if hidden && !hidden.empty?
      end
      if n > 0 && rand(100) < [n * 2, 50].min
        egg = pkmn.species_data.get_egg_moves rescue []
        egg = egg.reject { |m| pkmn.hasMove?(m) }
        if !egg.empty?
          if pkmn.numMoves < Pokemon::MAX_MOVES
            pkmn.learn_move(egg.sample)
          else
            pkmn.moves[pkmn.numMoves - 1] = Pokemon::Move.new(egg.sample)
          end
        end
      end
      pkmn.shiny = true if spot && spot[:shiny]
      pkmn.calc_stats
    end

    def self.menu
      if !tracking? && candidates.empty?
        pbMessage(_INTL("The brush is still—no wild Pokémon range this ground."))
        return
      end
      list = candidates.sort_by { |c| GameData::Species.get(c[0]).name }
      cmds = []
      ids = []
      if tracking?
        cmds.push(_INTL("Stop tracking {1}", GameData::Species.get(target).name))
        ids.push(:stop)
      end
      list.each do |sp, lo, hi, _base|
        best = data[:best][sp].to_i
        if $player.seen?(sp)
          label = _INTL("{1}  Lv. {2}-{3}", GameData::Species.get(sp).name, lo, hi)
          label += _INTL("  (best {1})", best) if best > 0
          cmds.push(label)
          ids.push(sp)
        else
          cmds.push(_INTL("???"))
          ids.push(nil)
        end
      end
      cmds.push(_INTL("Cancel"))
      ids.push(:cancel)
      loop do
        i = pbMessage(_INTL("Which Pokémon will you track?"), cmds, cmds.length - 1)
        pick = ids[i]
        return if pick == :cancel
        if pick == :stop
          stop
          return
        end
        if pick.nil?
          pbMessage(_INTL("You haven't spotted that species in the wild yet."))
          next
        end
        start(pick)
        pbMessage(_INTL("Close by, a tuft of grass rustles...")) if spot && !cave?
        pbMessage(_INTL("Close by, loose pebbles shift in the dark...")) if spot && cave?
        pbMessage(_INTL("Nothing stirs within reach. Step into clearer ground and try again.")) if !spot
        return
      end
    end
  end
end

#-------------------------------------------------------------------------------
# The engine: the patch always gives an encounter, and it is the tracked Pokemon
#-------------------------------------------------------------------------------
class PokemonEncounters
  alias __pf_tracker_encounter_triggered? encounter_triggered? unless method_defined?(:__pf_tracker_encounter_triggered?)
  def encounter_triggered?(enc_type, repel_active = false, triggered_by_step = true)
    return true if triggered_by_step && Prismfall::Tracker.on_spot? && !$game_system.encounter_disabled
    return __pf_tracker_encounter_triggered?(enc_type, repel_active, triggered_by_step)
  end

  alias __pf_tracker_allow_encounter? allow_encounter? unless method_defined?(:__pf_tracker_allow_encounter?)
  def allow_encounter?(enc_data, repel_active = false)
    return true if enc_data && Prismfall::Tracker.pending
    return __pf_tracker_allow_encounter?(enc_data, repel_active)
  end
end

EventHandlers.add(:on_wild_species_chosen, :prismfall_tracker,
  proc { |encounter|
    tr = Prismfall::Tracker
    next if !encounter || !tr.on_spot?
    d = tr.data
    encounter[0] = d[:species]
    encounter[1] = rand(d[:lo]..d[:hi])
    $game_temp.force_single_battle = true
    tr.pending = true
  }
)

EventHandlers.add(:on_wild_pokemon_created, :prismfall_tracker,
  proc { |pkmn|
    tr = Prismfall::Tracker
    next if !tr.pending || !tr.tracking? || pkmn.species != tr.target
    tr.apply(pkmn)
  }
)

EventHandlers.add(:on_wild_battle_end, :prismfall_tracker,
  proc { |species, _level, decision|
    tr = Prismfall::Tracker
    next if !tr.pending
    tr.pending = false
    next if !tr.tracking?
    if [1, 4].include?(decision) && species == tr.target
      tr.grow_chain
    else
      tr.break_chain
    end
    tr.new_spot
  }
)

EventHandlers.add(:on_player_step_taken, :prismfall_tracker, proc { Prismfall::Tracker.step })
EventHandlers.add(:on_enter_map, :prismfall_tracker,
  proc { |_old| Prismfall::Tracker.stop if Prismfall::Tracker.data && Prismfall::Tracker.data[:species] }
)
EventHandlers.add(:on_frame_update, :prismfall_tracker, proc { Prismfall::Tracker.frame })

#-------------------------------------------------------------------------------
# The HUD line: "Tracking Zorua  chain 7"
#-------------------------------------------------------------------------------
class Spriteset_Global
  alias __pf_tracker_initialize initialize unless method_defined?(:__pf_tracker_initialize)
  def initialize
    @pf_tracker_hud = Sprite.new(@@viewport2)
    @pf_tracker_hud.bitmap = Bitmap.new(Graphics.width, 28)
    @pf_tracker_hud.z = 99_000
    @pf_tracker_hud.y = 4
    @pf_tracker_key = nil
    __pf_tracker_initialize
  end

  alias __pf_tracker_dispose dispose unless method_defined?(:__pf_tracker_dispose)
  def dispose
    if @pf_tracker_hud
      @pf_tracker_hud.bitmap&.dispose
      @pf_tracker_hud.dispose
      @pf_tracker_hud = nil
    end
    __pf_tracker_dispose
  end

  alias __pf_tracker_update update unless method_defined?(:__pf_tracker_update)
  def update
    __pf_tracker_update
    return if !@pf_tracker_hud || @pf_tracker_hud.disposed?
    tr = Prismfall::Tracker
    on = tr.tracking? && !$game_temp.in_battle
    tr.note_timer = tr.note_timer.to_i - 1 if tr.note_timer.to_i > 0
    note = (tr.note_timer.to_i > 0) ? tr.note : nil
    key = on ? [tr.target, tr.chain, note] : nil
    @pf_tracker_hud.visible = on && !$game_temp.message_window_showing
    return if key == @pf_tracker_key
    @pf_tracker_key = key
    bmp = @pf_tracker_hud.bitmap
    bmp.clear
    return if !on
    text = _INTL("Tracking {1}   chain {2}", GameData::Species.get(tr.target).name, tr.chain)
    text += "   (" + note + ")" if note
    pbSetSmallFont(bmp)
    w = bmp.text_size(text).width + 20
    bmp.fill_rect(6, 0, w, 24, Color.new(16, 16, 28, 190))
    pbDrawTextPositions(bmp, [[text, 16, 4, :left, Color.new(232, 228, 240), Color.new(0, 0, 0)]])
  end
end

MenuHandlers.add(:pause_menu, :prismfall_tracker, {
  "name"      => _INTL("Tracker"),
  "order"     => 15,
  "condition" => proc { next Prismfall::Tracker.available? && !Prismfall::Tracker.tables.empty? },
  "effect"    => proc { |menu|
    pbPlayDecisionSE
    menu.pbHideMenu if menu.respond_to?(:pbHideMenu)
    Prismfall::Tracker.menu
    next true
  }
})
