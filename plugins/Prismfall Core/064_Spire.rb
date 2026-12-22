#===============================================================================
# Prismfall - the Concordance Spire's battle facility (Claude, 2026-12-22)
#
# Reuben, 2026-12-21: "u should also compare across reborn for the post game stuff, that is the caliber of quests we
# are looking for in the post game" (REVIEW 17: Reborn's Battle Pavilion runs sets of battles with a boss to end each;
# we had a three-bout streak). Gemini built the Spire (493 Lobby, 494 Arena; mapgen/layouts/crownhaven_finale.py):
# its desk, its BP (V623) and the BP Exchange Clerk who spends it, the three-bout streak and the Warden's Gauntlet.
# This is the facility behind the desk:
#
#   Tower: singles   bring three of your own          Tower: doubles   bring four of your own
#   Factory          rent three of six the Spire offers (a tier above the set's challengers); after each win you may
#                    trade one for one of the beaten team's
#
#   - everyone fights at Lv 50 (yours put back after the set, Exp. and all); no Legendary, Mythical or Ultra Beast
#     Pokemon, one of each species, no two holding the same item; no Bag items, no Exp., no prize money; healed between
#   - a set is seven battles. Battles 1-6 are challengers from across Velmora: the game's own trainer classes and
#     names, with sets the game's own trainers use (065_SpirePool.rb). Their tier climbs with the set and, in the
#     Tower, inside it; their skill climbs with the set (70, 85, then the best: the boss AI).
#   - battle 7 is a Warden: set 1 Dorian, set 2 Tamsin ... set 18 Sigrun, then round again, at Lv 50 on their own gym's
#     field, their ace a boss (two bars). The first round they bring the team you met at their gym (so the Spire
#     climbs as the journey did); the second round on, their Gauntlet team (version 98).
#   - the streak runs across sets and visits until a loss ends it. BP for a set: 5, +1 for every set cleared before
#     it in this streak (up to +10), +3 in doubles, +2 in the Factory, +3 with random fields (the Spire draws each
#     battle's field from the gyms' and the Ladder's). A lost set pays one BP for each battle won in it.
#
# Events:  pf_spire_desk { <the desk's own menu> }   the desk: the three modes, records, rules, the random-fields
#          option, and "Other challenges" (the block: the three-bout streak and the Warden's Gauntlet)
#          pf_spire(:tower_single / :tower_double / :factory)   one challenge
# The lines are plain and functional: Gemini's to voice (LINES, Prismfall::Spire.voice).
#===============================================================================
module Prismfall
  module Spire
    LEVEL = 50
    SET_LENGTH = 7
    V_BP = 623     # the Spire's BP (Gemini, crownhaven_finale.py): won here, spent at the BP Exchange Clerk
    S_OPEN = 160   # the Festival is over: the Spire opens (the desk's own gate)
    BANNED_FLAGS = %w[Legendary Mythical UltraBeast].freeze
    MODES = {
      :tower_single => { :label => "Tower: singles (bring three)", :count => 3, :double => false, :rental => false, :bp => 0 },
      :tower_double => { :label => "Tower: doubles (bring four)",  :count => 4, :double => true,  :rental => false, :bp => 3 },
      :factory      => { :label => "Factory (rent three)",         :count => 3, :double => false, :rental => true,  :bp => 2 }
    }.freeze
    RENTAL_OFFER = 6
    RANDOM_FIELD_BP = 3

    LINES = {
      :closed      => "The Spire's challenges open once the Festival of Champions is over.",
      :welcome     => "The Spire's challenges. Which will you take?",
      :rules       => ["Everyone fights at level 50, and your Pokémon go back to their own levels after the set.",
                       "No Legendary, Mythical or Ultra Beast Pokémon; one of each species; no two holding the same item.",
                       "No items from the Bag. Your team is healed between battles.",
                       "A set is seven battles. The seventh is a Warden of Velmora.",
                       "Your streak runs from set to set until you lose."],
      :need_team   => "You need {1} Pokémon that may enter the Spire.",
      :battle      => "Battle {1} of {2}: {3} steps up!",
      :warden      => "Battle {1} of {2}: Warden {3} waits at the top of the Spire!",
      :set_cleared => "Set cleared! Your {1} streak is {2}. You earned {3} BP (you have {4}).",
      :set_lost    => "Your {1} streak ends at {2}. You earned {3} BP for this set (you have {4}).",
      :go_on       => "Your streak is {1}. Take on the next set?",
      :rent_pick   => "Choose a rental ({1} of {2}).",
      :swap_offer  => "Trade one of your rentals for one of {1}'s team?",
      :fields      => "Random fields: {1}. (On, each battle's field is drawn at random, for {2} more BP a set.)"
    }
    @voice = {}

    @answers = []   # scripted answers for headless tests: indices for menus, true / false for confirms

    class << self
      attr_accessor :answers

      def voice(key, text); @voice[key] = text; end
      def line(key, *args)
        text = @voice[key] || LINES[key]
        args.each_with_index { |a, i| text = text.gsub("{#{i + 1}}", a.to_s) }
        return text
      end

      def store
        c = Prismfall.state.custom
        c[:spire] = {} if !c[:spire].is_a?(Hash)
        s = c[:spire]
        s[:modes] ||= {}
        MODES.each_key { |m| s[:modes][m] ||= { :streak => 0, :best => 0, :sets => 0 } }
        s[:random_fields] = false if s[:random_fields].nil?
        return s
      end

      def record(mode); return store[:modes][mode]; end
      def bp; return $game_variables[V_BP].to_i; end
      def add_bp(n); $game_variables[V_BP] = bp + n; end
      def open?; return $game_switches[S_OPEN] ? true : false; end

      #-------------------------------------------------------------------------
      # Asking (headless tests answer from @answers)
      def ask(text, choices, cancel = -1)
        return @answers.shift if !@answers.empty?
        return (cancel >= 0 ? cancel : 0) if defined?(Harness)
        return pbMessage(_INTL(text), choices.map { |c| _INTL(c) }, cancel)
      end

      def confirm(text)
        return @answers.shift ? true : false if !@answers.empty?
        return true if defined?(Harness)
        return pbConfirmMessage(_INTL(text))
      end

      def say(text)
        return if defined?(Harness)
        pbMessage(_INTL(text))
      end

      #-------------------------------------------------------------------------
      # Who may enter
      def allowed_species?(pkmn)
        return false if !pkmn || pkmn.egg?
        return (pkmn.species_data.flags & BANNED_FLAGS).empty?
      end

      def valid_team?(team)
        return false if team.any? { |p| !allowed_species?(p) }
        return false if team.map(&:species).uniq.length != team.length
        items = team.map(&:item_id).compact
        return items.uniq.length == items.length
      end

      def eligible
        return $player.party.select { |p| allowed_species?(p) }
      end

      # The entry screen's rules: count Pokemon, none Legendary, Mythical or Ultra Beast, one of each species, no two
      # holding the same item
      def entry_rules(count)
        rules = PokemonRuleSet.new
        rules.setNumber(count)
        rules.addPokemonRule(SpireEntryRestriction.new)
        rules.addTeamRule(SpeciesClause.new)
        rules.addTeamRule(ItemClause.new)
        return rules
      end

      # Your team: the entry screen (count Pokemon, the Spire's rules), or for tests the first that fit
      def choose_team(count)
        if defined?(Harness) || !@answers.empty?
          team = []
          eligible.each { |p| team << p if team.length < count && valid_team?(team + [p]) }
          return team.length == count ? team : nil
        end
        rules = entry_rules(count)
        ret = nil
        pbFadeOutIn do
          scene = PokemonParty_Scene.new
          screen = PokemonPartyScreen.new(scene, $player.party)
          ret = screen.pbPokemonMultipleEntryScreenEx(rules)
        end
        return (ret && ret.length == count) ? ret : nil
      end

      #-------------------------------------------------------------------------
      # The pool
      # The Tower's challengers climb a tier in each set's back half (battles 4-6). The Factory's stay at the set's
      # tier: your rentals are a tier above it (rental_tier), the edge a rental team needs.
      def tier_for(set_no, battle_no, factory = false)
        t = set_no + (battle_no >= 4 && !factory ? 1 : 0)
        return [[t, 1].max, 5].min
      end

      def build(set, level = LEVEL, owner = nil)
        pkmn = Pokemon.new(set[:species], level, owner, false)
        if set[:form].to_i != 0
          pkmn.forced_form = set[:form] if MultipleForms.hasFunction?(set[:species], "getForm")
          pkmn.form_simple = set[:form]
        end
        pkmn.item = set[:item]
        pkmn.forget_all_moves
        set[:moves].each { |m| pkmn.learn_move(m) }
        pkmn.ability = set[:ability] if set[:ability]
        pkmn.nature = set[:nature] if set[:nature]
        GameData::Stat.each_main do |s|
          pkmn.iv[s.id] = Pokemon::IV_STAT_LIMIT
          pkmn.ev[s.id] = (set[:ev] || {})[s.id].to_i
        end
        pkmn.calc_stats
        pkmn.heal
        return pkmn
      end

      # n sets of a tier, one species each and no two holding one item; those sharing a type with `types` first
      def draw_sets(n, tier, rng, types = [], avoid = [])
        pool = SETS.select { |s| s[:tier] == tier }
        pool = SETS.select { |s| (s[:tier] - tier).abs <= 1 } if pool.length < n * 3
        # one species at a time, then one of its sets: a species the game's trainers use often isn't drawn more often
        by_species = pool.group_by { |s| s[:species] }
        themed = by_species.keys.select { |sp| by_species[sp].any? { |s| (s[:types] & types).any? } }
        picks = []
        fits = lambda { |s| !avoid.include?(s[:species]) && picks.none? { |p| p[:species] == s[:species] || p[:item] == s[:item] } }
        take = lambda do |species_list, upto|
          species_list.shuffle(random: rng).each do |sp|
            break if picks.length >= upto
            sets = by_species[sp].shuffle(random: rng)
            s = sets.find { |x| fits.call(x) }
            picks << s if s
          end
        end
        take.call(themed, (n + 1) / 2)   # about half the team the challenger's own types
        take.call(by_species.keys, n)
        return picks
      end

      # A challenger's skill climbs with the streak: 70 in the first set, 85 in the second, the best (the boss AI's,
      # Bosses 010) from the third. The Wardens always play at the best.
      def challenger_skill(set_no); return [55 + 15 * set_no, 100].min; end

      def challenger(set_no, battle_no, count, rng, avoid = [], factory = false)
        types = CHALLENGERS.keys.select { |t| GameData::TrainerType.exists?(t) }
        type = types[rng.rand(types.length)]
        c = CHALLENGERS[type]
        name = c[:names][rng.rand(c[:names].length)]
        trainer = NPCTrainer.new(name, type)
        trainer.id = $player.make_foreign_ID
        draw_sets(count, tier_for(set_no, battle_no, factory), rng, c[:types], avoid).each { |s| trainer.party << build(s, LEVEL, trainer) }
        ring!(trainer)
        return expert(trainer, challenger_skill(set_no))
      end

      # A trainer whose team holds a Mega Stone or a Z-Crystal carries the ring, as the story's trainers carry it in
      # their PBS (Mega 004): the engine lets a trainer Mega Evolve only with a ring among its items.
      def ring!(trainer)
        ring = defined?(PrismfallMega::RING) ? PrismfallMega::RING : :MEGARING
        return trainer if !GameData::Item.exists?(ring)
        held = trainer.party.map { |p| p.item_id }.compact.map { |i| GameData::Item.get(i) }
        return trainer if held.none? { |it| it.flags.include?("MegaStone") || it.flags.include?("ZCrystal") }
        trainer.items = (Array(trainer.items) + [ring]).uniq
        return trainer
      end

      def expert(trainer, skill = 100)
        trainer.define_singleton_method(:skill_level) { skill }
        return trainer
      end

      def warden_for(set_no); return (set_no - 1) % 18 + 1; end

      # Battle 7: Gym n's Warden at Lv 50 on their gym's field, their ace last and a boss. The first time round (sets
      # 1-18) they bring the team you met at their gym (its Standard version), so the Spire climbs as the journey
      # did; from set 19 on, their Gauntlet team (version 98; Juno's as the Gauntlet takes it).
      def warden_version(set_no)
        g = Prismfall.gym(warden_for(set_no))
        type, name = g[:trainer_type], g[:trainer_name]
        if set_no <= 18
          return Prismfall::Rival.version_for(g[:rival_battle]) if g[:rival_battle]   # Juno's gym is a rival battle
          return g[:version] || 0
        end
        return 98 if GameData::Trainer.exists?(type, name, 98)
        return (Prismfall::Rival.version_for(6) rescue 60)
      end

      def warden(set_no, count)
        g = Prismfall.gym(warden_for(set_no))
        type, name = g[:trainer_type], g[:trainer_name]
        ver = warden_version(set_no)
        trainer = pbLoadTrainer(type, name, ver) || pbLoadTrainer(type, name, 0)
        party = trainer.party.select { |p| allowed_species?(p) }
        party = trainer.party.dup if party.length < count
        ace = party.last
        rest = (party - [ace]).sort_by { |p| -p.species_data.base_stat_total }
        team = []
        (rest + [ace]).reverse.each { |p| team << p if team.length < count && team.none? { |q| q.species == p.species } }
        team = team.reverse
        team.each { |p| p.level = LEVEL; p.calc_stats; p.heal }
        trainer.party.replace(team)
        Prismfall::Bosses.make_boss(team.last, :SPIRE_WARDEN_ACE) if defined?(Prismfall::Bosses) && Prismfall::Bosses.exists?(:SPIRE_WARDEN_ACE)
        ring!(trainer)
        return [expert(trainer), g[:field]]
      end

      # The fields a random-field battle may draw: the eighteen gyms' and the Grounds Ladder's
      def random_fields
        list = (1..18).map { |n| (Prismfall.gym(n) || {})[:field] }
        list += Prismfall::GroundsLadder::ROSTER.map { |r| Array(r[:field])[0] } if defined?(Prismfall::GroundsLadder)
        return list.compact.uniq.select { |f| f != :NONE && defined?(FieldEffects) && FieldEffects.exists?(f) }
      end

      def random_field(rng)
        list = random_fields
        return list.empty? ? nil : list[rng.rand(list.length)]
      end

      #-------------------------------------------------------------------------
      # The challenge
      def flatten(team)
        saved = team.map { |p| [p, p.exp] }
        team.each { |p| p.level = LEVEL; p.calc_stats; p.heal }
        return saved
      end

      def restore(saved)
        saved.each { |p, exp| p.exp = exp; p.calc_stats; p.heal }
      end

      def fight(foe, mode, field)
        setBattleRule("canLose")
        setBattleRule("noExp")
        setBattleRule("noMoney")
        setBattleRule("noBagItems")
        setBattleRule(MODES[mode][:double] ? "double" : "single")
        if field && defined?(FieldEffects)
          setBattleRule("field", field)
        elsif defined?(FieldEffects)
          setBattleRule("field", "none")   # the Spire's own floor: no field but the battle's
        end
        return TrainerBattle.start(foe) ? true : false
      end

      # Six rentals a tier above the set's challengers, three taken
      def rental_tier(set_no); return tier_for(set_no + 1, 1); end

      def rentals(set_no, rng)
        offer = draw_sets(RENTAL_OFFER, rental_tier(set_no), rng).map { |s| build(s, LEVEL, $player) }
        team = []
        while team.length < MODES[:factory][:count]
          left = offer - team
          names = left.map { |p| "#{p.name} @ #{p.item ? p.item.name : '-'}" }
          i = ask(line(:rent_pick, team.length + 1, MODES[:factory][:count]), names, -1)
          i = 0 if i.nil? || i < 0 || i >= left.length
          team << left[i]
        end
        return team
      end

      def swap(team, foe)
        return if !confirm(line(:swap_offer, foe.name))
        mine = ask("Which of yours goes?", team.map(&:name) + ["Keep my team"], team.length)
        return if mine.nil? || mine < 0 || mine >= team.length
        theirs = ask("Which of theirs comes?", foe.party.map(&:name) + ["Keep my team"], foe.party.length)
        return if theirs.nil? || theirs < 0 || theirs >= foe.party.length
        incoming = foe.party[theirs]
        return if team.each_with_index.any? { |p, k| k != mine && (p.species == incoming.species || (p.item_id && p.item_id == incoming.item_id)) }
        incoming.owner = Pokemon::Owner.new_from_trainer($player) rescue nil
        incoming.level = LEVEL; incoming.calc_stats; incoming.heal
        team[mine] = incoming
      end

      def bp_for(mode, cleared, wins, sets_before)
        return wins if !cleared
        return 5 + [sets_before, 10].min + MODES[mode][:bp] + (store[:random_fields] ? RANDOM_FIELD_BP : 0)
      end

      # One challenge. Returns the battles won.
      def run(mode, seed: nil)
        m = MODES[mode]
        raise ArgumentError, "Unknown Spire mode #{mode.inspect}" if !m
        rng = Random.new(seed || (rand(1 << 30)))
        rec = record(mode)
        backup = $player.party
        team = m[:rental] ? rentals(rec[:sets] + 1, rng) : choose_team(m[:count])
        if !team
          say(line(:need_team, m[:count]))
          return 0
        end
        saved = m[:rental] ? [] : flatten(team)
        total = 0
        begin
          $player.party = team
          loop do
            set_no = rec[:sets] + 1
            wins = 0
            lost = false
            SET_LENGTH.times do |b|
              battle_no = b + 1
              if battle_no == SET_LENGTH
                foe, field = warden(set_no, m[:count])
                say(line(:warden, battle_no, SET_LENGTH, foe.name))
              else
                foe = challenger(set_no, battle_no, m[:count], rng, team.map(&:species), m[:rental])
                field = nil
                say(line(:battle, battle_no, SET_LENGTH, foe.full_name))
              end
              field = random_field(rng) if store[:random_fields]
              $player.heal_party
              won = fight(foe, mode, field)
              $player.heal_party
              if !won
                lost = true
                break
              end
              wins += 1
              total += 1
              rec[:streak] += 1
              rec[:best] = rec[:streak] if rec[:streak] > rec[:best]
              swap(team, foe) if m[:rental] && battle_no < SET_LENGTH
            end
            gain = bp_for(mode, !lost, wins, rec[:sets])
            add_bp(gain)
            if lost
              say(line(:set_lost, m[:label], rec[:streak], gain, bp))
              rec[:streak] = 0
              rec[:sets] = 0
              break
            end
            rec[:sets] += 1
            say(line(:set_cleared, m[:label], rec[:streak], gain, bp))
            break if !confirm(line(:go_on, rec[:streak]))
            team = rentals(rec[:sets] + 1, rng) if m[:rental]
            $player.party = team
          end
        ensure
          $player.party = backup
          restore(saved)
          $player.heal_party
        end
        return total
      end

      #-------------------------------------------------------------------------
      # The desk
      def desk(&legacy)
        if !open?
          legacy ? legacy.call : say(line(:closed))
          return
        end
        loop do
          modes = MODES.keys
          cmds = modes.map { |k| MODES[k][:label] }
          cmds += ["Other challenges", "Records", "Rules", "Random fields: #{store[:random_fields] ? 'on' : 'off'}", "Cancel"]
          i = ask(line(:welcome), cmds, cmds.length - 1)
          if i < modes.length
            run(modes[i])
            return
          end
          case cmds[i]
          when "Other challenges" then legacy.call if legacy; return
          when "Records"
            modes.each { |k| r = record(k); say("#{MODES[k][:label]}: streak #{r[:streak]}, best #{r[:best]}.") }
            say("You have #{bp} BP.")
          when "Rules" then (@voice[:rules] || LINES[:rules]).each { |l| say(l) }
          when /\ARandom fields/
            store[:random_fields] = !store[:random_fields]
            say(line(:fields, store[:random_fields] ? "on" : "off", RANDOM_FIELD_BP))
          else
            return
          end
          return if defined?(Harness) && @answers.empty?
        end
      end
    end
  end
end

# The entry screen's rule: no Legendary, Mythical or Ultra Beast Pokemon (and no eggs)
class SpireEntryRestriction
  def isValid?(pkmn); return Prismfall::Spire.allowed_species?(pkmn); end
end

def pf_spire_desk(&legacy); Prismfall::Spire.desk(&legacy); end
def pf_spire(mode, **opts); return Prismfall::Spire.run(mode, **opts); end
