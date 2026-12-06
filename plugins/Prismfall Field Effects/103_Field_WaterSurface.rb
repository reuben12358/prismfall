#===============================================================================
# WATER_SURFACE - Gym 3 (Water), Ebbmouth in Isenmar. Open water and two-way
# currents. Swimmers ride the waves, current races across the surface, flames
# hiss into steam, and the ground is far below. Dive (or Gravity) takes the
# battle Underwater; deep cold freezes it (FROZEN_LAKE); sludge taints it
# (CORROSIVE_MIRE). Family: Elemental.
#
# The sea over sand (the Bone Sands, the Ch19 war): when this water came in over a
# DESERT or the GLASS_DUNES during the battle (Kyogre's deluge, a sea-storm, floods)
# the drowned sand is still under it. The white fire fuses it to glass (GLASS_DUNES)
# even when the water snuffs the flame, and a hard sun burns the sea off again and
# leaves the Desert's Superbloom. A lake or the open sea has no sand to give back:
# none of this applies there. (This replaces the scrapped FLOODED_DUNES field:
# Reuben, 2026-12-06.)
#===============================================================================
FieldEffects.register(:WATER_SURFACE, (lambda do
  big_ice = [:BLIZZARD, :SHEERCOLD, :GLACIATE, :ICEBEAM, :FREEZEDRY]
  white_fire = [:BLUEFLARE, :FUSIONFLARE]
  searing    = [:ERUPTION, :BLASTBURN, :MAGMASTORM, :BURNUP, :OVERHEAT, :ARMORCANNON, :VCREATE]
  # Kept on the battle, not in the field's own state: it has to outlast a freeze and a thaw.
  over_sand  = lambda { |battle| battle.instance_variable_get(:@fe_sea_over_sand) ? true : false }
  sand_rule  = proc { |battle, *_rest| over_sand.call(battle) }
  came_in = proc { |battle, old_id|
    battle.instance_variable_set(:@fe_sea_over_sand, true) if [:DESERT, :GLASS_DUNES].include?(old_id)
    FieldEffects.state(battle)[:sun_rounds] = 0
  }
  # Sun burns the sea off the sand: two rounds of sun, or one of extremely harsh sunlight.
  burn_off = proc { |battle|
    next if FieldEffects.current(battle) != :WATER_SURFACE || !over_sand.call(battle)
    st = FieldEffects.state(battle)
    weather = battle.pbWeather
    if ![:Sun, :HarshSun].include?(weather)
      st[:sun_rounds] = 0
      next
    end
    st[:sun_rounds] = (st[:sun_rounds] || 0) + ((weather == :HarshSun) ? 2 : 1)
    if st[:sun_rounds] < 2
      battle.pbDisplay(FieldEffects.format("The sun is burning the flood-sea off the dunes..."))
      next
    end
    if battle.change_field(:DESERT, "The sun burned the flood-sea off the sand... and the soaked dunes burst into a superbloom!")
      battle.set_field_stage(2, "")
    end
  }
  {
    :name          => "Water Surface",
    :backdrop      => "field_water_surface",
    :family        => :elemental,
    :intro_message => "The battle is taking place on the open water!",
    :description   => "Swimmers ride the currents, electricity races across the surface and flames hiss into steam. Nothing touches the ground.",
    :notes         => ["Water x1.5. Electric x1.5 against grounded targets. Fire x0.5 against grounded targets (it hisses into steam).",
                       "Torrent, Swift Swim, Hydration, Rain Dish and Dry Skin act as if it were raining.",
                       "Whirlpool x2 (and more accurate); Water Pledge x1.5; Dive, Wave Crash, Brine, Aqua Step, Flip Turn, Anchor Shot x1.3; Muddy Water, Surging Strikes x1.2.",
                       "Ground moves and hazards sink: Earthquake, Magnitude, Bulldoze, Dig, Fissure, Stomping Tantrum, Spikes, Toxic Spikes, Stealth Rock fail.",
                       "Grounded non-Water Pokemon wade at x0.75 Speed. Water attacks may sweep grounded non-Water targets along (Speed -1).",
                       "The cool water soothes grounded Pokemon's burns. Water Absorb sips 1/16 HP a turn. Water Compaction +1 Def, Propeller Tail +1 Speed on entry.",
                       "Rain lasts 3 turns longer, Misty Terrain 2 turns longer. Grassy Terrain can't take root.",
                       "Dive (on the turn it strikes) or Gravity -> Underwater. 3 big ice moves -> Frozen Lake. 2 Sludge Waves (or Acid Spray) poison the water -> Corrosive Mire.",
                       "The sea over sand (when it came in over a Desert or the Glass Dunes this battle): Blue Flare or Fusion Flare (or 2 other searing moves: Eruption, Blast Burn, Overheat, V-create...) fuse the drowned sand into the Glass Dunes, even when the water snuffs the flame. 2 rounds of sun (1 of extremely harsh sunlight) burn the sea off and leave the Desert's Superbloom.",
                       "Elemental Seed: +1 Speed and Aqua Ring."],
    :nature_power  => :WHIRLPOOL,
    :camouflage    => :WATER,
    :secret_power  => 5,
    :activate_abilities => [:TORRENT, :SWIFTSWIM, :HYDRATION, :RAINDISH, :DRYSKIN],
    :type_mods     => { :WATER => 1.5 },
    :type_messages => { :WATER => "{1} rode the waves into the attack!" },
    :move_mods     => { :WHIRLPOOL => 2.0, :WATERPLEDGE => 1.5, :DIVE => 1.3, :WAVECRASH => 1.3, :BRINE => 1.3,
                        :AQUASTEP => 1.3, :FLIPTURN => 1.3, :ANCHORSHOT => 1.3, :MUDDYWATER => 1.2,
                        :SURGINGSTRIKES => 1.2 },
    :move_messages => { :WHIRLPOOL  => "The whirlpool grew into a maelstrom!",
                        :WAVECRASH  => "{1} rode a breaking wave into the foe!",
                        :AQUASTEP   => "{1} danced across the crests of the waves!",
                        :DIVE       => "{1} burst up from the deep!" },
    :damage_mods   => [
      { :types => [:ELECTRIC], :category => :damaging, :target => { :grounded => true }, :mult => 1.5,
        :message => "The current raced across the water!" },
      { :types => [:FIRE], :category => :damaging, :target => { :grounded => true }, :mult => 0.5,
        :message => "The flames hissed into steam on the waves..." }
    ],
    :accuracy_mods => [{ :moves => [:WHIRLPOOL], :mult => 1.25 }],
    :move_fails    => [
      { :moves => [:EARTHQUAKE, :MAGNITUDE, :FISSURE, :BULLDOZE, :DIG, :STOMPINGTANTRUM, :SPIKES, :TOXICSPIKES,
                   :STEALTHROCK],
        :message => "{2} sank beneath the waves without a trace!" }
    ],
    :added_effects => [
      { :types => [:WATER], :category => :damaging, :chance => 20, :stats => { :SPEED => -1 },
        :target => { :grounded => true, :not_types => [:WATER] },
        :message => "{1} was swept along by the current!" }
    ],
    :speed_mods    => [
      { :battlers => { :grounded => true, :not_types => [:WATER], :not_abilities => [:SWIFTSWIM, :SURGESURFER] },
        :mult => 0.75 }
    ],
    :on_entry      => [
      { :battlers => { :abilities => [:WATERCOMPACTION] }, :stats => { :DEFENSE => 1 },
        :message => "{1} packed itself tight against the swell!" },
      { :battlers => { :abilities => [:PROPELLERTAIL] }, :stats => { :SPEED => 1 },
        :message => "{1} churned through the water!" }
    ],
    :end_of_round  => [
      { :battlers => { :grounded => true, :status => [:BURN] }, :cure_status => true,
        :message => "The cool water soothed {1}'s burn!" },
      { :battlers => { :abilities => [:WATERABSORB] }, :heal => 1/16r, :message => "{1} soaked up the spray." }
    ],
    :weather       => { :extend => { :Rain => 3 } },
    :terrain       => { :block => [:Grassy], :block_message => "Nothing can take root on open water!",
                        :extend => { :Misty => 2 } },
    :transitions   => [
      # Dive takes the battle down on the turn it strikes (Reborn), so that hit is the transform strike (x1.3) and one
      # Dive is one change. Surfacing again is not a strike (104_Field_Underwater.rb): the bonus is one-way, no Dive loop.
      { :moves => [:DIVE], :strike_turn => true, :to => :UNDERWATER, :message => "The battle plunged beneath the waves!" },
      { :moves => [:GRAVITY], :to => :UNDERWATER, :message => "Gravity dragged the whole battle under the surface!" },
      { :moves => big_ice, :category => :damaging, :to => :FROZEN_LAKE, :uses => 3,
        :progress_message => "Ice is spreading across the water... ({1} more)",
        :message => "The water froze solid! The battle is on the ice now!" },
      { :moves => [:SLUDGEWAVE, :ACIDSPRAY], :to => :CORROSIVE_MIRE, :uses => 2, :even_if_failed => true,
        :progress_message => "Sludge is spreading through the water... ({1} more)",
        :message => "The water turned to bubbling toxic murk!" },
      # the sea over sand only (see the header)
      { :id => :white_fire, :moves => white_fire, :to => :GLASS_DUNES, :even_if_failed => true, :condition => sand_rule,
        :message => "The white fire flashed the flood-sea to steam and fused the drowned sand into glass!" },
      { :id => :glassing, :moves => searing, :to => :GLASS_DUNES, :uses => 2, :even_if_failed => true, :condition => sand_rule,
        :progress_message => "Steam roars up as the drowned sand starts to glaze... ({1} more)",
        :message => "The heat boiled the flood-sea away and fused the dunes into steaming glass!" }
    ],
    :hooks         => { :on_start => came_in, :end_of_round => burn_off },
    :seed => { :item => :ELEMENTALSEED, :stats => { :SPEED => 1 }, :effects => [:aqua_ring],
               :message => "{1}'s {2} wrapped it in a veil of seawater!" }
  }
end).call)
