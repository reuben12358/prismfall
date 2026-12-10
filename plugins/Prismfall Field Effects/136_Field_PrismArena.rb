#===============================================================================
# PRISM_ARENA - Crownhaven, the Festival of Champions finale (hijack + Arceus).
# The 18 Plates hang in a ring overhead, and since 2026-12-09 they ANSWER THE
# TRAINERS (Reuben: "rework it to be something unique"; before, the arena only
# borrowed the gym fields on a 3-round timer nobody could touch):
#   FLARE     Each Plate flares once for each side: the first damaging move of
#             each type a side lands in the battle is x1.3 and lights that Plate
#             on the side's ring ([:prism][:lit][side]). A side has a ring when a
#             Trainer stands behind it; a wild boss (Arceus) has none.
#   ASCEND    A knockout makes the Plate of the blow ascend: at the end of that
#             round the arena borrows that type's GYM field, until the next
#             knockout. Each Plate ascends once per battle ([:prism][:spent]).
#   CHORD     A side that has lit six Plates rings them, once: its active Pokemon
#             recover 1/4 HP and lose their lowered stats.
# That is :mode :answer, the default. The old timer is still here for whoever
# sets an order: a boss with :prism_order (Arceus: three fields per bar, turning
# every :interval rounds, announced ahead) runs exactly as before (:mode :custom),
# and set_order.call(battle, nil, :curated) asks for the old tour of all eighteen.
# Built on the :borrow mechanism (like :BLEED); works with whichever gym fields
# are registered (missing ones are skipped).
#-------------------------------------------------------------------------------
# BOSS / STORY CONTRACT  (Arceus's type follows the ascendant Plate)
#   FieldEffects.state(battle)[:prism] -> Hash, present while PRISM_ARENA is the
#   current field (nil otherwise):
#     :field        gym field ID currently borrowed (nil during the opening)
#     :type         that field's gym type (SPINE table); :NORMAL when none
#     :plate        that type's Plate item; :LEGENDPLATE when none
#     :next_field, :next_type, :next_plate   what the next turn brings
#     :rounds_left  end-of-rounds until the next turn
#     :rotation     number of turns so far
#     :interval     rounds per turn (default 3). WRITABLE - applied from the next turn
#     :telegraph    rounds of warning before a turn (default 1; at most :interval - 1).
#                   WRITABLE. 2 = "begins to glow... In two turns", then "glows brighter"
#                   the round before (Bosses :prism_telegraph; Arceus on Casual, BALANCE.md section 7)
#     :type_map     { gym_field_id => type },  :plate_map { type => plate item }
#     :turn         lambda { |battle| } - turn the Plates NOW (announced, re-types
#                   Multitype). Use this rather than FieldEffects.rotate_borrowed,
#                   e.g. when a boss HP bar breaks.
#     :order        the gym fields the arena is cycling through now (default: the
#                   curated order below), :mode  :answer (default: knockouts choose,
#                   no timer) / :curated / :gym_order / :custom (timed, as before)
#     :lit          { 0 => [types], 1 => [types] } the Plates each side has flared
#     :spent        [types] the Plates that have ascended (each ascends once)
#     :chord        { 0 => bool, 1 => bool } whether the side has rung its chord
#     :pending      the gym field that ascends at the end of this round, or nil
#     :gym_order    the 18 gym fields in GYM order (Core's GYMS: Grand Stage,
#                   Silkwood, Water Surface ... Dragon's Den)
#     :set_order    lambda { |battle, fields, mode = :custom, start = nil| } - cycle
#                   only among `fields`, from the first one (or from `start`, a field
#                   of the list, then on in list order), starting with the NEXT turn
#                   (call :turn afterwards to go there at once). The True Finale uses it:
#                   bar k of Arceus holds the Plates of gyms 3k-2..3k, so within a
#                   bar the arena cycles those three fields in gym order (Bosses
#                   :prism_order, design/BALANCE.md section 7). nil/[] = back to
#                   :answer; nil/[] with mode :curated = the timed tour of all eighteen.
#   FieldEffects.prism_state(battle) is a frozen SUMMARY for read-only callers;
#   anything that turns the Plates or writes :interval needs the live Hash above.
#   The hash is updated BEFORE the engine rotates, so a handler on
#   :prismfall_field_overlay_changed already sees the new :type/:plate.
#   Battlers with Multitype are re-typed automatically (pbChangeTypes) on every
#   turn and on entry; the boss plugin only has to swap Arceus's form/sprite.
#   Judgment (and Nature Power -> Judgment) takes the ascendant Plate's type.
# (Helpers inside the lambda so they don't leak into TOPLEVEL_BINDING.)
#===============================================================================
FieldEffects.register(:PRISM_ARENA, (lambda do
  # Curated order: the starter triangle opens, Dragon's Den is the climax and the
  # Grand Stage the curtain call. No two consecutive types (wrap-around included)
  # share a weakness, so no single counter-type covers two turns in a row - the
  # player has to re-plan every turn, and so does the attuned boss.
  order = [:VOLCANIC, :WATER_SURFACE, :FLOWER_GARDEN, :NEON_GRID, :FROZEN_LAKE, :COLOSSEUM,
           :DESERT, :CORROSIVE_MIRE, :STORMFRONT, :MINDSCAPE, :SILKWOOD, :CRYSTAL_CAVERN,
           :HOLLOW_CATHEDRAL, :NEW_MOON, :FAIRY_TALE, :FACTORY, :DRAGONS_DEN, :GRAND_STAGE]
  types = { :SILKWOOD => :BUG, :GRAND_STAGE => :NORMAL, :WATER_SURFACE => :WATER, :NEON_GRID => :ELECTRIC,
            :DESERT => :GROUND, :CORROSIVE_MIRE => :POISON, :VOLCANIC => :FIRE, :COLOSSEUM => :FIGHTING,
            :FLOWER_GARDEN => :GRASS, :FROZEN_LAKE => :ICE, :STORMFRONT => :FLYING, :MINDSCAPE => :PSYCHIC,
            :CRYSTAL_CAVERN => :ROCK, :HOLLOW_CATHEDRAL => :GHOST, :FACTORY => :STEEL, :NEW_MOON => :DARK,
            :FAIRY_TALE => :FAIRY, :DRAGONS_DEN => :DRAGON }.freeze
  plates = { :BUG => :INSECTPLATE, :NORMAL => :BLANKPLATE, :WATER => :SPLASHPLATE, :ELECTRIC => :ZAPPLATE,
             :GROUND => :EARTHPLATE, :POISON => :TOXICPLATE, :FIRE => :FLAMEPLATE, :FIGHTING => :FISTPLATE,
             :GRASS => :MEADOWPLATE, :ICE => :ICICLEPLATE, :FLYING => :SKYPLATE, :PSYCHIC => :MINDPLATE,
             :ROCK => :STONEPLATE, :GHOST => :SPOOKYPLATE, :STEEL => :IRONPLATE, :DARK => :DREADPLATE,
             :FAIRY => :PIXIEPLATE, :DRAGON => :DRACOPLATE }.freeze
  interval = 3
  flare    = 1.3    # the first damaging move of each type a side lands
  chord_at = 6      # Plates a side lights before its chord rings
  # Gym order (the True Finale's locks): Core's GYMS when it is loaded, else the SPINE Rev 14 table.
  gym_order = lambda do
    list = (defined?(Prismfall::GYMS) ? Prismfall::GYMS.sort_by { |g| g[:index] }.map { |g| g[:field] } : nil)
    list = nil if !list || list.length != 18 || !list.all? { |f| types[f] }
    list || [:GRAND_STAGE, :SILKWOOD, :WATER_SURFACE, :NEON_GRID, :DESERT, :CORROSIVE_MIRE, :VOLCANIC, :COLOSSEUM,
             :FLOWER_GARDEN, :FROZEN_LAKE, :STORMFRONT, :MINDSCAPE, :CRYSTAL_CAVERN, :HOLLOW_CATHEDRAL, :FACTORY,
             :NEW_MOON, :FAIRY_TALE, :DRAGONS_DEN]
  end

  prism     = lambda { |battle| FieldEffects.state(battle)[:prism] }
  item_name = lambda { |item| GameData::Item.get(item).name }
  ascendant = lambda { |battle| (pr = prism.call(battle)) && pr[:field] ? pr : nil }
  # A side has a ring of Plates when a Trainer stands behind it (0 = the player's side, 1 = the other).
  ringed    = lambda { |battle, side| (side == 0) ? true : !(battle.opponent.nil? || battle.opponent.empty?) }
  plate_of  = lambda { |type| item_name.call(plates[type]) }

  # The field the engine's sequential rotation picks `ahead` turns from now.
  peek = lambda do |battle, ahead|
    spec = FieldEffects.current_definition(battle)&.[](:borrow)
    next nil if !spec
    pool = FieldEffects.borrow_pool(battle, spec)
    next nil if pool.empty?
    pool[(battle.fe_state[:borrow_cursor] + ahead) % pool.length]
  end

  set_current = lambda do |pr, field|
    pr[:field] = field
    pr[:type]  = (field && types[field]) || :NORMAL
    pr[:plate] = (field && plates[pr[:type]]) || :LEGENDPLATE
  end

  set_next = lambda do |pr, field|
    pr[:next_field] = field
    pr[:next_type]  = field && types[field]
    pr[:next_plate] = field && plates[types[field]]
  end

  # Narrow (or restore) the cycle. The next turn takes fields[0] (or `start`, then on in list order); nothing
  # changes until then.
  set_order = lambda do |battle, fields, mode = :custom, start = nil|
    pr = prism.call(battle)
    next false if !pr || !FieldEffects.field_is?(battle, :PRISM_ARENA)
    list = Array(fields).select { |f| types[f] && FieldEffects.exists?(f) }
    if list.empty? && mode != :curated      # no order: back to the default, the trainers' knockouts choose
      battle.fe_state[:borrow_pool]   = nil
      battle.fe_state[:borrow_cursor] = 0
      pr[:order]   = order.dup
      pr[:mode]    = :answer
      pr[:pending] = nil
      set_next.call(pr, nil)
      next true
    end
    list = order if list.empty?             # :curated: the timed tour of all eighteen
    battle.fe_state[:borrow_pool]   = (mode == :curated) ? nil : list.dup
    battle.fe_state[:borrow_cursor] = (start && list.index(start)) || 0
    pr[:order]   = list.dup
    pr[:mode]    = mode
    pr[:pending] = nil
    set_next.call(pr, peek.call(battle, 0))
    true
  end

  attune = lambda do |battle, battler|
    pr = ascendant.call(battle)
    next false if !pr || battler.fainted? || !battler.hasActiveAbility?(:MULTITYPE)
    next false if battler.pbTypes == [pr[:type]]
    battler.pbChangeTypes(pr[:type])
    battle.pbDisplay(FieldEffects.format("{1}'s Multitype resonated with the {2}! It became the {3} type!",
                                         battler.pbThis, item_name.call(pr[:plate]),
                                         GameData::Type.get(pr[:type]).name))
    true
  end

  # (The lambdas added on 2026-12-09 declare block-locals after the `;`: plugins are evaluated in TOPLEVEL_BINDING, so
  # a plain local here would BE any top-level local of the same name, a test script's `side` for one.)
  # :answer mode. The Plate of `field`'s type ascends: the arena borrows that gym field until the next one does.
  ascend = lambda do |battle, field; pr, actual|
    pr = prism.call(battle)
    next false if !pr || !field || !types[field] || !FieldEffects.exists?(field)
    next false if !FieldEffects.field_is?(battle, :PRISM_ARENA)
    battle.fe_state[:borrow_pool]   = [field]
    battle.fe_state[:borrow_cursor] = 0
    pr[:rotation] += 1
    pr[:pending]   = nil
    pr[:spent] << types[field] if !pr[:spent].include?(types[field])
    set_current.call(pr, field)
    set_next.call(pr, nil)
    battle.pbDisplay(FieldEffects.format("The {1} ascends! The arena becomes the {2}!",
                                         item_name.call(pr[:plate]), FieldEffects.name_of(field)))
    FieldEffects.rotate_borrowed(battle)
    actual = battle.fe_state[:borrowed].first
    set_current.call(pr, actual) if actual != field   # Shouldn't happen; stay truthful if it does
    battle.allBattlers.each { |b| attune.call(battle, b) }
    true
  end

  # Six Plates lit by one side ring together, once: its active Pokemon recover and steady themselves.
  chord = lambda do |battle, side; pr, team, did|
    pr = prism.call(battle)
    next false if !pr || pr[:chord][side]
    pr[:chord][side] = true
    team = battle.allSameSideBattlers(side).reject { |b| b.fainted? }
    next false if team.empty?
    battle.pbDisplay(FieldEffects.format("Six Plates ring together! A chord sounds for {1}!", team.first.pbTeam(true)))
    team.each do |b|
      did = false
      if b.canHeal?
        b.pbRecoverHP([b.totalhp / 4, 1].max)
        did = true
      end
      GameData::Stat.each_battle do |st|
        next if b.stages[st.id] >= 0
        b.stages[st.id] = 0
        did = true
      end
      battle.pbDisplay(FieldEffects.format("{1} was steadied by the chord!", b.pbThis)) if did
    end
    true
  end

  turn = lambda do |battle; upnext|
    pr = prism.call(battle)
    next false if !pr || !FieldEffects.field_is?(battle, :PRISM_ARENA)
    if pr[:mode] == :answer   # a boss forcing the Plates (a bar break): the next Plate of the tour that has not ascended
      upnext = order.find { |f| FieldEffects.exists?(f) && f != pr[:field] && !pr[:spent].include?(types[f]) }
      next (upnext ? ascend.call(battle, upnext) : false)
    end
    upcoming = peek.call(battle, 0)
    next false if !upcoming
    pr[:rotation]   += 1
    pr[:rounds_left] = pr[:interval]
    set_current.call(pr, upcoming)
    set_next.call(pr, peek.call(battle, 1))
    battle.pbDisplay(FieldEffects.format("The Plates turn! The {1} blazes, and the arena becomes the {2}!",
                                         item_name.call(pr[:plate]), FieldEffects.name_of(upcoming)))
    FieldEffects.rotate_borrowed(battle)
    actual = battle.fe_state[:borrowed].first
    if actual != upcoming   # Shouldn't happen; stay truthful if it does
      set_current.call(pr, actual)
      set_next.call(pr, peek.call(battle, 0))
    end
    battle.allBattlers.each { |b| attune.call(battle, b) }
    true
  end

  {
    :name          => "Prism Arena",
    :backdrop      => "field_prism_arena",
    :family        => :magical,
    :intro_message => "The eighteen Plates blaze in a ring above Crownhaven's arena!",
    :description   => "The Festival finale. The eighteen Plates answer the trainers: each flares once for each side, and a knockout makes the Plate of the blow ascend.",
    :notes         => ["Flare: the first damaging move of each type your side lands is x1.3 and lights that Plate for your side. Each Plate flares once for each side.",
                       "Ascend: a knockout makes the Plate of the blow ascend. After that turn the arena takes on that type's gym field, until the next knockout. Each Plate ascends once.",
                       "Chord: the side that lights six Plates rings them, once. Its active Pokémon recover 1/4 HP and lose their lowered stats.",
                       "Against Arceus the Plates turn by its own order, three to a bar, announced a turn ahead. It has no ring of its own.",
                       "Multitype Pokémon take the ascendant Plate's type; Judgment and Nature Power strike with it.",
                       "Super-effective hits on Pokémon of the ascendant type x1.2. Holding the ascendant Plate heals 1/16 HP a turn.",
                       "Tri Attack x1.3, Prismatic Laser x1.2. Borrowed fields never transform the arena."],
    :nature_power  => :JUDGMENT,
    :camouflage    => :NORMAL,
    :secret_power  => 0,
    # The Plates are moved by the hooks below (a knockout in :answer mode, the timer in the
    # timed modes), which keep :prism in sync; the engine's own timer is parked.
    :borrow        => { :pool => order, :order => :sequential, :count => 1, :interval => 999,
                        :start_immediately => false },
    :move_mods     => { :TRIATTACK => 1.3, :PRISMATICLASER => 1.2 },
    :move_messages => { :PRISMATICLASER => "The Plates' light refracted through the beam!" },
    :damage_mods   => [
      # Flare - a Plate that has not answered this side yet lends its light to the blow
      { :category => :damaging, :mult => flare,
        :condition => proc { |battle, user, target, move, type; pr, side|
          pr = prism.call(battle)
          next false if !pr || !user || !type || !plates[type]
          side = user.idxOwnSide
          ringed.call(battle, side) && !pr[:lit][side].include?(type)
        } },
      # Dissonance - the fairness lever against an attuned boss
      { :category => :damaging, :mult => 1.2, :message => "{2} struck a dissonant chord with the ascendant Plate!",
        :condition => proc { |battle, user, target, move, type|
          pr = ascendant.call(battle)
          next false if !pr || !target || !type
          target.pbHasType?(pr[:type]) && Effectiveness.super_effective_type?(type, pr[:type])
        } }
    ],
    :end_of_round  => [
      { :battlers => { :condition => proc { |battle, b|
          pr = ascendant.call(battle)
          pr && b.hasActiveItem?(pr[:plate])
        } },
        :heal => 1/16r, :message => "{1}'s Plate resonated with the arena!" }
    ],
    :hooks         => {
      :on_start => proc { |battle, old_id|
        pr = { :rounds_left => interval, :rotation => 0, :interval => interval, :telegraph => 1,
               :type_map => types, :plate_map => plates, :turn => turn,
               :order => order.dup, :mode => :answer, :gym_order => gym_order.call, :set_order => set_order,
               :lit => { 0 => [], 1 => [] }, :spent => [], :chord => { 0 => false, 1 => false }, :pending => nil,
               :flare => flare, :chord_at => chord_at }
        set_current.call(pr, nil)
        FieldEffects.state(battle)[:prism] = pr
        set_next.call(pr, nil)
      },
      # A damaging move that landed: its Plate flares for the side (once), and a knockout sets it to ascend.
      :after_move => proc { |battle, user, targets, move, _num_hits; pr, type, hit, side, field|
        pr = prism.call(battle)
        next if !pr || !user || !move || !move.damagingMove?
        type = move.calcType
        next if !type || !plates[type]
        hit = Array(targets).select { |t| t && !t.damageState.unaffected && t.damageState.calcDamage.to_i > 0 }
        next if hit.empty?
        side = user.idxOwnSide
        if ringed.call(battle, side) && !pr[:lit][side].include?(type)
          pr[:lit][side] << type
          battle.pbDisplay(FieldEffects.format("The {1} flared for {2}!", plate_of.call(type), user.pbTeam(true)))
          if pr[:lit][side].length >= chord_at
            chord.call(battle, side)
          elsif pr[:lit][side].length == chord_at - 1 && !pr[:chord][side]
            battle.pbDisplay(FieldEffects.format("Five Plates burn for {1}. One more rings the chord!", user.pbTeam(true)))
          end
        end
        next if pr[:mode] != :answer || !hit.any? { |t| t.fainted? }
        field = types.key(type)
        next if !field || !FieldEffects.exists?(field) || field == pr[:field] || pr[:spent].include?(type)
        pr[:pending] = field
        set_next.call(pr, field)
        battle.pbDisplay(FieldEffects.format("The {1} rises over the fallen! After this turn, the arena becomes the {2}!",
                                             plate_of.call(type), FieldEffects.name_of(field)))
      },
      :on_entry => proc { |battle, battler| attune.call(battle, battler) },
      :end_of_round => proc { |battle|
        pr = prism.call(battle)
        next if !pr
        actual = battle.fe_state[:borrowed].first
        if pr[:mode] == :answer   # no timer: the Plate a knockout raised this round ascends now
          if actual != pr[:field]   # Someone rotated outside :turn - resync
            set_current.call(pr, actual)
            battle.allBattlers.each { |b| attune.call(battle, b) }
          end
          ascend.call(battle, pr[:pending]) if pr[:pending]
          next
        end
        if actual != pr[:field]   # Someone rotated outside :turn - resync
          set_current.call(pr, actual)
          set_next.call(pr, peek.call(battle, 0))
          pr[:rounds_left] = pr[:interval]
          battle.allBattlers.each { |b| attune.call(battle, b) }
        end
        pr[:rounds_left] -= 1
        # Rounds of warning (writable :telegraph, 1 by default): the glow starts that many rounds ahead.
        lead = [[pr[:telegraph].to_i, 1].max, [pr[:interval].to_i - 1, 1].max].min
        if pr[:rounds_left] <= 0
          pr[:rounds_left] = pr[:interval] if !turn.call(battle)
        elsif pr[:next_field] && pr[:rounds_left] == lead
          msg = (lead == 1) ? "The {1} begins to glow... After the next turn, the arena becomes the {2}!" :
                              "The {1} begins to glow... In {3} turns, the arena becomes the {2}!"
          battle.pbDisplay(FieldEffects.format(msg, item_name.call(pr[:next_plate]), FieldEffects.name_of(pr[:next_field]),
                                               pr[:rounds_left]))
        elsif pr[:next_field] && pr[:rounds_left] == 1
          battle.pbDisplay(FieldEffects.format("The {1} glows brighter... After the next turn, the arena becomes the {2}!",
                                               item_name.call(pr[:next_plate]), FieldEffects.name_of(pr[:next_field])))
        end
      },
      :base_type => proc { |battle, user, move, type|
        pr = ascendant.call(battle)
        (pr && move.id == :JUDGMENT) ? pr[:type] : nil
      }
    },
    :seed => { :item => :MAGICALSEED, :stats => { :SPECIAL_ATTACK => 1, :SPECIAL_DEFENSE => 1 },
               :message => "{1}'s {2} refracted the light of the Plates!" }
  }
end).call)

module FieldEffects
  # The ring as a HUD would draw it (read-only; nil off the Prism Arena). Types are in Plate order.
  #   :mode      :answer / :curated / :custom
  #   :ascendant the type whose gym field the arena has taken on (nil = the arena's own light); :field is that field
  #   :pending   the field that rises at the end of this turn (nil = none)
  #   :lit       { 0 => [types the player's side has flared], 1 => [the foe's] }; a side with no ring stays []
  #   :spent     types that have ascended already (they do not ascend again)
  #   :chord     { 0 => rung?, 1 => rung? }, :chord_at Plates needed
  def self.prism_ring(battle)
    pr = (self.state(battle) || {})[:prism]
    return nil if !pr || self.current(battle) != :PRISM_ARENA
    return { :mode => pr[:mode], :ascendant => (pr[:field] ? pr[:type] : nil), :field => pr[:field], :pending => pr[:pending],
             :lit => { 0 => pr[:lit][0].dup, 1 => pr[:lit][1].dup }, :spent => pr[:spent].dup,
             :chord => pr[:chord].dup, :chord_at => pr[:chord_at] }
  end
end
