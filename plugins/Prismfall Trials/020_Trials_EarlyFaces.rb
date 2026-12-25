#===============================================================================
# Prismfall Trials - Early Faces: later characters you fight long before their chapter (design/EARLY_FACES.md)
#
# Reuben, 2026-12-22: "what are your thoughts on 'later characters' cameo-ing early? either on screen or off screen?
# either in the limelight or in the shadows? ... making these characters use lesser pokemon (ex: solaris on the
# mountain in reborn) or we can nerf their teams (like saki's-tag fight ...) / draw upon them for inspiration".
#
# Familiar Faces (018) put ten Wardens in Act I to be passed on the road. These six are fought, one a chapter at most,
# all optional, and losing one is part of it (the story goes on, the party is healed). Each has a handicap that comes
# from who they are, never "they went easy on you":
#   :sigrun     Ch3  one dragon, far over your level. Hurting it counts.
#   :anja       Ch5  lake ice in a desert: her Ice types lose 1/10 of their HP every round.
#   :nyx        Ch6  the lamps go out; every Pokemon is "???" and nobody says who it was.
#   :stonework  Ch8  Magnus and Bastian against you and Kaito: prototypes and old rocks.
#   :celestine  Ch10 a story for the children, and you're the dragon in it: each of yours is a Dragon as well while it's out
#               (Fairies hit it hard).
#               For each little one you knock over, the next comes in a stage braver. The Togepi and the Eevee are her Togekiss and Sylveon at Gym 17.
#   :harlan     Ch11 Zygarde at ten percent. It comes apart twice and runs back together, and he calls it off himself at a third. (Ch12: what Orin does to it.)
# At their gyms they know how it went (KNOWS, once, first thing). Orin is not on the list on purpose: he never shows a
# Pokemon before Chapter 20.
# Teams: tools/content/early_faces.py (version 5). Map events: mapgen/layouts/story_zzz_early_faces.py.
# Every line here and there is a stand-in: Gemini owns the words and the staging.
#===============================================================================
module Prismfall
  module EarlyFaces
    VERSION = 5
    MELT = 10          # Anja's: 1/10 of max HP a round
    CALL_OFF = 3       # Harlan's: at 1/3
    SHOUT = 4          # Celestine's: a stage in both attacks and Speed for each that fell before, up to this
    FIGHTS = {
      :sigrun    => { :foes => [[:LEADER_SIGRUN, "Sigrun"]], :reward => :DRAGONFANG },
      :anja      => { :foes => [[:LEADER_ANJA, "Anja"]], :field => :DESERT, :reward => :NEVERMELTICE },
      :nyx       => { :foes => [[:SOMEBODY, "in the Dark"]], :field => :NEW_MOON, :reward => :BLACKGLASSES },
      :stonework => { :foes => [[:LEADER_MAGNUS, "Magnus"], [:LEADER_BASTIAN, "Bastian"]], :partner => [:LEADER_KAITO, "Kaito"],
                      :field => :COLOSSEUM, :reward => :METALCOAT },
      :celestine => { :foes => [[:LEADER_CELESTINE, "Celestine"]], :field => :FAIRY_TALE, :reward => :EVIOLITE },
      :harlan    => { :foes => [[:CHAMPION_HARLAN, "Harlan"]], :reward => :EXPERTBELT }
    }.freeze
    # the Warden at the gym => which early fight, and what they say by how it went
    KNOWS = {
      [:LEADER_SIGRUN, "Sigrun"]       => [:sigrun, { :won    => "The cliffs at Gullcry. You felled her with rookies and salt-wind at your back. She's been spoiling for this rematch longer than I have.",
                                                      :marked => "The cliffs at Gullcry. You carved a real notch into her hide that day. She wears it like a medal. Now answer the whole wing.",
                                                      :lost   => "The cliffs at Gullcry. One dragon was enough to bury you on the ridge. Let's see how you stand against six." }],
      [:LEADER_ANJA, "Anja"]           => [:anja, { :won  => "You beat them half-thawed in Duneholt's dust. Welcome to the ice, Challenger. Nothing melts in my hall.",
                                                    :lost => "They broke your line while dripping wet in a desert. Now try holding your footing on Lake Rime." }],
      [:LEADER_NYX, "Nyx"]             => [:nyx, { :won  => "Mirefen's dark lane. I killed every lamp and you still read my footwork. Yes, darling, that was me. Shall we dance with the lights half up?",
                                                   :lost => "Mirefen's dark lane. Kept staring up at dead lanterns while the floor shifted under you. Yes, darling, that was me." }],
      [:LEADER_BASTIAN, "Bastian"]     => [:stonework, { :won  => "Ironreach! You and young Kaito rattled our old bones good that day. Let's see what you make of the deep seam at full weight!",
                                                         :lost => "Ironreach! You and young Kaito went down swinging against two old fossils. Hope you brought a sharper pickaxe this time!" }],
      [:LEADER_MAGNUS, "Magnus"]       => [:stonework, { :won  => "Those prototypes you chipped in Ironreach? Every fault you exposed went straight back to the drafting board. Meet the finished line.",
                                                         :lost => "You couldn't scratch my test-bed prototypes in Ironreach. Now you're facing the production run." }],
      [:LEADER_CELESTINE, "Celestine"] => [:celestine, { :won  => "Look closely, dear. Do you recognize these two? So small in the snow, with half the market cheering them on. They grew tall. So did you.",
                                                         :lost => "Look closely, dear. They were knee-high in the snow when they bested the dragon. They still tell that story to every new hatchling." }],
      [:CHAMPION_HARLAN, "Harlan"]     => [:harlan, { :won  => "Ten percent on the bridge at Skyreach, and you pushed him to the rail. You always wondered what the rest of him looked like.",
                                                      :lost => "Ten percent on the bridge at Skyreach was only a handshake. Step forward, Challenger. Meet the rest of Velmora's balance." }]
    }.freeze

    module_function

    def book
      n = Prismfall.state.narrative
      n[:early_faces] = {} if !n[:early_faces].is_a?(Hash)
      return n[:early_faces]
    end

    def result(id); return Prismfall.state ? book[id] : nil; end   # :won / :marked / :lost, or nil
    def fought?(id); return !result(id).nil?; end

    # An event calls this. True when you won. Either way it's over: it never plays twice.
    def fight(id)
      f = FIGHTS[id]
      raise ArgumentError, "No early fight #{id.inspect}" if !f
      @left = nil
      pbRegisterPartner(*f[:partner], VERSION) if f[:partner]
      setBattleRule("canLose")
      setBattleRule("double") if f[:foes].length > 1 || f[:partner]
      setBattleRule("field", f[:field]) if f[:field]
      won = TrainerBattle.start(*f[:foes].flat_map { |t, n| [t, n, VERSION] })
      pbDeregisterPartner if f[:partner]
      book[id] = won ? :won : (id == :sigrun && @left && @left <= 0.5) ? :marked : :lost
      $player.heal_party
      pbReceiveItem(f[:reward]) if book[id] != :lost
      return won
    end

    # An event of the scene leaves with the others (its own page A).
    def gone(name)
      id, _e = $game_map.events.find { |_i, e| e.name == name }
      return if !id
      $game_self_switches[[$game_map.map_id, id, "A"]] = true
      $game_map.need_refresh = true
    end

    # Which early fight this battle is (nil: none).
    def in_battle(battle)
      return nil if !battle || !battle.opponent
      m = battle.instance_variable_get(:@pf_early)
      return m || nil if !m.nil?
      t = battle.opponent[0]
      m = false
      if t && (t.respond_to?(:version) ? t.version.to_i % 100 : 0) == VERSION
        m = FIGHTS.keys.find { |id| FIGHTS[id][:foes][0] == [t.trainer_type, t.name] } || false
      end
      battle.instance_variable_set(:@pf_early, m)
      return m || nil
    end

    def foes(battle); return battle.allOtherSideBattlers(0).select { |b| b && !b.fainted? }; end

    def round_ends(battle)
      return if battle.decision > 0
      return if in_battle(battle) != :anja
      foes(battle).each do |b|
        next if !b.pbHasType?(:ICE) || !b.takesIndirectDamage?
        battle.pbDisplay(_INTL("{1} is melting in the heat!", b.pbThis))
        b.pbReduceHP([b.totalhp / MELT, 1].max)
        b.pbItemHPHealCheck
        b.pbFaint if b.fainted?
      end
    end

    # Harlan stops it: "Good dog." It counts as yours.
    def after_move(battle)
      return if battle.decision > 0 || in_battle(battle) != :harlan
      z = foes(battle).find { |b| b.isSpecies?(:ZYGARDE) && b.hp <= b.totalhp / CALL_OFF }
      st = z && defined?(Prismfall::Bosses) ? Prismfall::Bosses.state_for(z) : nil
      return if !z || (st && st.bars_left > 1)
      FieldEffects::StoryHooks.speak(battle, battle.opponent[0], "Hold it, that's enough. One hit lower and the rest of him wakes up, and I'd rather keep this bridge standing.")
      battle.pbDisplay(_INTL("Harlan called {1} back.", z.pbThis(true)))
      battle.decision = 1
    end

    # In the story you're the dragon, whatever you send out. And the more of the little ones the dragon knocks over, the
    # louder the children shout for the next.
    def entered(battle, idx)
      return if in_battle(battle) != :celestine
      b = battle.battlers[idx]
      return if !b || b.fainted?
      if b.opposes?
        n = [battle.pbParty(1).count { |pk| pk && pk.fainted? }, SHOUT].min
        return if n <= 0
        battle.pbDisplay(_INTL(["The children are shouting for {1}!",
                                "The children stomp their boots and cheer! {1} squares its tiny shoulders!",
                                "Every child on the benches is up on their feet! {1} refuses to blink!",
                                "The whole market square roars at once! {1} stands like the bravest hero in the storybook!"][n - 1], b.pbThis(true).sub(/\Athe opposing /i, "")))
        [:ATTACK, :SPECIAL_ATTACK, :SPEED].each { |s| b.stages[s] = [b.stages[s] + n, 6].min }
        battle.pbCommonAnimation("StatUp", b)
        return
      end
      return if !b.pbOwnedByPlayer? || b.pbHasType?(:DRAGON)
      b.effects[PBEffects::ExtraType] = :DRAGON
      battle.pbDisplay(_INTL("{1} is the dragon now!", b.pbThis))
    end

    def battle_over(battle)
      return if in_battle(battle) != :sigrun
      pk = battle.pbParty(1).compact.first
      @left = pk ? pk.hp.to_f / pk.totalhp : nil
    end

    # First thing at the gym (and Harlan in the Final). The Familiar Face line steps aside for it.
    def recognise(battle)
      return if !battle.opponent || !defined?(FieldEffects::StoryHooks) || battle.instance_variable_get(:@pf_early_said)
      KNOWS.each do |who, (id, lines)|
        next if !fought?(id)
        t = FieldEffects::StoryHooks.opposing_trainer(battle, who, who[0] == :CHAMPION_HARLAN ? [1, 2] : [0]) or next
        battle.instance_variable_set(:@pf_early_said, true)
        FieldEffects::StoryHooks.speak(battle, t, lines[result(id)] || lines[:lost])
        if defined?(Prismfall::FamiliarFaces)
          memo = battle.instance_variable_get(:@prism_familiar) || {}
          Prismfall::FamiliarFaces::CAMEOS.each { |k, c| memo[k] = true if c[:trainer] == who }
          battle.instance_variable_set(:@prism_familiar, memo)
        end
        return
      end
    end
  end
end

# Ten percent of it is still Zygarde: the cells pull back together (Standard twice, Hard three times).
if defined?(Prismfall::Bosses)
  Prismfall::Bosses.register(:EARLY_ZYGARDE, {
    :bars          => { :CASUAL => 1, :HARD => 4, :default => 3 },
    :break_message => "{1} came apart!",
    :on_break      => { :messages => ["...and the cells ran back together. It shook itself, and looked pleased."],
                        :cure_status => true, :reset_stats => :negative, :stats => { :SPEED => 1 }, :item => :YACHEBERRY }
  })
  Prismfall::Bosses.register_trainer_boss(:EARLY_ZYGARDE, {
    :trainer_type => :CHAMPION_HARLAN, :name => "Harlan",
    :versions     => [0, 100, 200].map { |v| v + Prismfall::EarlyFaces::VERSION },
    :slot => :ace, :boss => :EARLY_ZYGARDE
  })
end

class Battle
  alias pf_early_pbOnBattlerEnteringBattle pbOnBattlerEnteringBattle unless method_defined?(:pf_early_pbOnBattlerEnteringBattle)
  def pbOnBattlerEnteringBattle(battler_index, skip_event_reset = false)
    Prismfall::EarlyFaces.recognise(self) if opponent          # before 018's line, which it stands in for
    ret = pf_early_pbOnBattlerEnteringBattle(battler_index, skip_event_reset)
    Array(battler_index).each { |i| Prismfall::EarlyFaces.entered(self, i) }
    return ret
  end

  alias pf_early_pbEndOfRoundPhase pbEndOfRoundPhase unless method_defined?(:pf_early_pbEndOfRoundPhase)
  def pbEndOfRoundPhase
    ret = pf_early_pbEndOfRoundPhase
    Prismfall::EarlyFaces.round_ends(self)
    Prismfall::EarlyFaces.after_move(self)
    return ret
  end

  alias pf_early_pbEndOfBattle pbEndOfBattle unless method_defined?(:pf_early_pbEndOfBattle)
  def pbEndOfBattle
    Prismfall::EarlyFaces.battle_over(self)
    return pf_early_pbEndOfBattle
  end
end

class Battle::Battler
  alias pf_early_pbUseMove pbUseMove unless method_defined?(:pf_early_pbUseMove)
  def pbUseMove(choice, specialUsage = false)
    ret = pf_early_pbUseMove(choice, specialUsage)
    Prismfall::EarlyFaces.after_move(@battle)
    return ret
  end
end
