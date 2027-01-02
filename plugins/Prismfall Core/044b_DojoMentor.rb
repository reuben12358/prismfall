#===============================================================================
# Prismfall Core - 044b The dojo mentor: catch-up training to the last act's cap (2026-12-14)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-14: "I want a trainer inside each of the dojo's who will bring each pokemon up to the previous level
# cap for you for free if you complete a sidequest post act 1" (and so: "make the acts end at the divide by 5 level
# cap"). Every act now ends on a multiple of 5 (Rook 40, Kaito 55, Ilsa 70, Nyx 85, Sigrun 90; GYMS in 001_Config.rb).
#
# Mentor Tove stands on the Kaito Proving Dojo floor (044_KaitoDojos.rb stages every city's dojo on map 111; she is
# added at (16, 13), the open tile that mirrors the Quartermaster at (7, 13) and the Sparring Master at (13, 13)), so
# every city's dojo has her.
#   * Before four badges (Act I not over): one line, nothing else.
#   * Then she offers Open Mats (SQ_OPEN_MATS, Trials 139): win the Sparring Master's Tactical Martial Spar or Full
#     Six-Stance Bout in three different cities' dojos (044 calls record_spar_win), then tell her.
#   * Once it is done: every party Pokémon below the last finished act's cap is raised to it, free, as a real level-up
#     (pbChangeLevel: the stat window, the level-up moves on the way, the evolution check). Never past the current cap.
# The last finished act's cap: 40 from four badges, 55 from eight, 70 from twelve, 85 from sixteen, 90 from eighteen,
# 95 (the Festival's) once you are Champion.
# Lines are functional; the Creative Director is welcome to rewrite them.
#===============================================================================
module Prismfall
  module DojoMentor
    QUEST        = :SQ_OPEN_MATS
    CITIES       = 3                    # different cities' sparring floors to hold
    ACT_END_GYMS = [4, 8, 12, 16, 18]   # the last Warden of each act
    EVENT_ID     = 9820
    X, Y, DIR    = 16, 13, 4            # facing the floor's centre
    CHARSET      = "TOVE"
    NAME         = "Mentor Tove"

    # Stands in for the party screen pbChangeLevel expects (it refreshes and updates whatever scene it is given).
    class LevelScene
      def pbRefresh; end
      def pbUpdate; end
    end

    def self.badges
      return (Prismfall.respond_to?(:badge_count)) ? Prismfall.badge_count.to_i : 0
    end

    # The cap the last finished act ended at, or nil while Act I is still going.
    def self.target_level
      if defined?(Prismfall::LevelCap) && Prismfall::LevelCap.finale_unlocked?
        target = FESTIVAL_CAP
      else
        last = ACT_END_GYMS.select { |g| badges >= g }.last
        return nil if !last
        target = Prismfall.gym(last)[:cap]
      end
      if defined?(Prismfall::LevelCap) && Prismfall::LevelCap.enabled?
        target = [target, Prismfall::LevelCap.current].min
      end
      return target
    end

    def self.trials?
      return defined?(Prismfall::Trials) && Prismfall::Trials.exists?(QUEST)
    end

    def self.unlocked?
      return trials? && Prismfall::Trials.done?(QUEST)
    end

    # The city whose dojo you are in (the Envoy's map), or nil outside one.
    def self.city_map
      return nil if !defined?(Prismfall::KaitoDojos) || !Prismfall::KaitoDojos.in_regional_dojo?
      return $PokemonGlobal.pf_dojo_return[:map_id].to_i
    end

    def self.cities_won
      return [] if !trials?
      return Prismfall::KaitoDojos::CITY_ENVOYS.keys.select { |mid| Prismfall::Trials.flag(QUEST, "won_#{mid}") }
    end

    # 044's Sparring Master calls this after a won Tactical Martial Spar or Full Six-Stance Bout.
    def self.record_spar_win(mid = city_map)
      return false if !mid || !trials? || !Prismfall::Trials.active?(QUEST)
      return false if Prismfall::Trials.flag(QUEST, "won_#{mid}")
      Prismfall::Trials.set_flag(QUEST, "won_#{mid}", true)
      n = cities_won.length
      Prismfall::Trials.set_step(QUEST, :report) if n >= CITIES
      return true
    end

    # Party Pokémon the training would raise: not eggs, not Shadow Pokémon, below the target.
    def self.trainees(target)
      return [] if !$player || !target
      return $player.party.select do |pk|
        pk && !pk.egg? && !(pk.respond_to?(:shadowPokemon?) && pk.shadowPokemon?) && pk.level < target
      end
    end

    # Raises each trainee to the target through the engine's own level-up (pbChangeLevel). Returns how many.
    def self.train_party(target = target_level)
      list = trainees(target)
      scene = LevelScene.new
      list.each { |pk| pbChangeLevel(pk, target, scene) }
      return list.length
    end

    def self.say(text)
      pbMessage("\\pf[TOVE,neutral]" + _INTL("{1}: {2}", NAME, text))
    end

    def self.talk
      target = target_level
      if !trials? || target.nil?
        say(_INTL("Kaito's rule: the open mats teach, they don't carry. Finish your first act, four Warden Seals, and come see me."))
        return
      end
      if unlocked?
        offer_training(target)
        return
      end
      if !Prismfall::Trials.active?(QUEST)
        say(_INTL("Four seals. Your first act's done."))
        say(_INTL("Kaito made every hall the same promise: hold the sparring floor in three cities, and any mentor in any dojo will train your team up to where your last act ended. Lv. {1}, today. Free.", target))
        if pbConfirmMessage(_INTL("Take on the Open Mats?"))
          Prismfall::Trials.start(QUEST)
          say(_INTL("Win the Sparring Master's Tactical Spar or the Six-Stance Bout. Three different cities. Then find me, in any of them."))
        else
          say(_INTL("The mats aren't going anywhere."))
        end
        return
      end
      won = cities_won
      if won.length < CITIES
        names = won.map { |mid| Prismfall::KaitoDojos::CITY_ENVOYS[mid][:city] }
        say(_INTL("Mats held: {1} of {2}. {3}", won.length, CITIES,
                  names.empty? ? _INTL("None yet.") : _INTL("{1}.", names.join(", "))))
        say(_INTL("Win the Sparring Master's Tactical Spar or the Six-Stance Bout in another city's dojo."))
        return
      end
      say(_INTL("Three cities, three floors held. That's the Open Mats done."))
      Prismfall::Trials.complete(QUEST)
      offer_training(target)
    end

    def self.offer_training(target)
      list = trainees(target)
      if list.empty?
        say(_INTL("Everyone's at Lv. {1} or past it already. Go finish the next act.", target))
        return
      end
      say(_INTL("Your last act ended at Lv. {1}. {2} of your team are under it.", target, list.length))
      if pbConfirmMessage(_INTL("Train them up to Lv. {1}?", target))
        n = train_party(target)
        say(_INTL("{1} trained up to Lv. {2}. On the house. Kaito's rule.", n, target))
      else
        say(_INTL("Any time. Any dojo."))
      end
    end

    # On the dojo floor (map 111 while a city's dojo is open), after 044 has staged its masters.
    def self.place(game_map)
      return if !game_map || !defined?(Prismfall::KaitoDojos)
      return if game_map.map_id != Prismfall::KaitoDojos::DOJO_MAP_ID || !Prismfall::KaitoDojos.in_regional_dojo?
      rpg = Prismfall::KaitoDojos.build_event(EVENT_ID, NAME, X, Y, CHARSET, DIR, 0, "Prismfall::DojoMentor.talk")
      game_map.events[EVENT_ID] = Game_Event.new(game_map.map_id, rpg, game_map)
    end
  end

  module KaitoDojos
    class << self
      if !method_defined?(:__pf_mentor_populate_map)
        alias __pf_mentor_populate_map populate_map
        def populate_map(game_map)
          __pf_mentor_populate_map(game_map)
          Prismfall::DojoMentor.place(game_map)
        end
      end
    end
  end
end
