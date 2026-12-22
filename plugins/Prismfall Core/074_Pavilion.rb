#===============================================================================
# Prismfall Core - 074 The Prism Pavilion, Driftwood Bastion's battle facility (973; Claude, 2026-12-22)
#-------------------------------------------------------------------------------
# Gemini's spec (PROPOSAL.md 6) and lines (Core 072), on the Concordance Spire's engine (Core 064): its pool of sets,
# its team rules, its battles and its BP (V623). What is the Pavilion's own:
#   Singles Streak     three or six; Doubles Streak: four or six. Flat Lv. 50, or Open: the other side at Lv. 100 and
#                      yours as they are. Ten bouts to a set; the tenth is a named Pavilion Boss on their home field.
#   Prism Field-Draft  five bouts on one Field Effect, which is named, and written in your Field Notes, before you
#                      pick your six (the PC is there for it).
#   Rental Showcase    twelve teams of six made for the Pavilion (Core 075)
#   Sovereign Rush     all 36 bosses, in four legs of nine; opens after the epilogue (Trials 147)
# The 240 trainers: 48 to a tier, each with the same six Pokemon every time you meet them. The tier climbs with the
# streak: bouts 1-10, 11-20, 21-30, 31-40, 41 and on.
#
#   Script: pf_pavilion_desk      the Steward (pf_spire_desk on map 973 comes here too)
#   Script: pf_pavilion_counter   the Quartermaster's BP counter    pf_pavilion_tutor   10 BP a move
#   Script: pf_pavilion_rush      the Sovereign Rush by itself (Mentor Tove)
#===============================================================================
module Prismfall
  module Pavilion
    MAP    = 973
    SET    = 10
    TIER_SIZE = 48
    MODES = {
      :singles     => { :label => "Singles Streak",    :line => :mode_singles,     :counts => [3, 6], :double => false, :bp => 0 },
      :doubles     => { :label => "Doubles Streak",    :line => :mode_doubles,     :counts => [4, 6], :double => true,  :bp => 4 },
      :field_draft => { :label => "Prism Field-Draft", :line => :mode_field_draft, :counts => [6],    :double => false, :bp => 3, :set => 5 },
      :rental      => { :label => "Rental Showcase",   :line => :mode_rental,      :counts => [6],    :double => false, :bp => 2 }
    }.freeze
    DRAFT_FIELDS = [:NEON_GRID, :SWAMP, :GLASS_DUNES, :STARLIGHT, :CHESS_BOARD, :MIRROR_ARENA, :VOLCANIC, :INVERSE,
                    :FROZEN_LAKE, :FAIRY_TALE].freeze

    # The 36 bosses' teams: Gemini's ids => [type, name, version] in pbs/trainers.txt. Every level is set at the door.
    BOSS_TEAMS = {
      :DORIAN => [:LEADER_DORIAN, "Dorian", 98], :TAMSIN => [:LEADER_TAMSIN, "Tamsin", 98], :MARISOL => [:LEADER_MARISOL, "Marisol", 98],
      :ROOK => [:LEADER_ROOK, "Rook", 98], :SAHAR => [:LEADER_SAHAR, "Sahar", 98], :CORVIN => [:LEADER_CORVIN, "Corvin", 98],
      :BRANN => [:LEADER_BRANN, "Brann", 98], :KAITO => [:LEADER_KAITO, "Kaito", 98], :JUNO => [:RIVAL_JUNO, "Juno", 95],
      :ANJA => [:LEADER_ANJA, "Anja", 98], :ODESSA => [:LEADER_ODESSA, "Odessa", 98], :ILSA => [:LEADER_ILSA, "Ilsa", 98],
      :BASTIAN => [:LEADER_BASTIAN, "Bastian", 98], :YSOLDE => [:LEADER_YSOLDE, "Ysolde", 98], :MAGNUS => [:LEADER_MAGNUS, "Magnus", 98],
      :NYX => [:LEADER_NYX, "Nyx", 98], :CELESTINE => [:LEADER_CELESTINE, "Celestine", 98], :SIGRUN => [:LEADER_SIGRUN, "Sigrun", 98],
      :REID => [:RIVAL_REID, "Reid", 62], :TESSA => [:RIVAL_TESSA, "Tessa", 62], :MILA => [:RIVAL_MILA, "Mila", 62],
      :ROMAN => [:RIVAL_ROMAN, "Roman", 62], :MINA => [:COOLTRAINER_F, "Mina", 62], :HARLAN => [:CHAMPION_HARLAN, "Harlan", 62],
      :HARU => [:NINJA_CHIEF, "Haru", 0], :ASTRID => [:CAPTAIN_ASTRID, "Astrid", 1], :MAREN => [:BROKER_MAREN, "Maren", 62],
      :DARO => [:RADICAL_DARO, "Daro", 62], :SHELLY => [:FESTIVAL_SHELLY, "Shelly", 2], :GARRET => [:FESTIVAL_GARRET, "Garret", 2],
      :AMARIA => [:FESTIVAL_AMARIA, "Amaria", 2], :TITANIA => [:FESTIVAL_TITANIA, "Titania", 2], :SHIV => [:FESTIVAL_SHIV, "Shiv", 2],
      :LIN => [:FESTIVAL_LIN, "Lin", 1], :NOVA => [:FESTIVAL_NOVA, "Nova", 1], :TOVE => [:BLACKBELT, "Tove", 62]
    }.freeze

    # The Quartermaster's counter: what the Pavilion pays its regulars with (Gemini's prices).
    COUNTER = [[:ABILITYPATCH, 50], [:GOLDBOTTLECAP, 40], [:BOTTLECAP, 15], [:CHOICEBAND, 20], [:CHOICESPECS, 20], [:CHOICESCARF, 20],
               [:LIFEORB, 20], [:LEFTOVERS, 20], [:FOCUSSASH, 20], [:ASSAULTVEST, 20], [:HEAVYDUTYBOOTS, 20]].freeze
    MINT_BP  = 15
    TUTOR_BP = 10
    RUSH_LEG = 9
    RUSH_BP  = 25          # for each leg of the Sovereign Rush

    class << self
      def spire; return Prismfall::Spire; end
      def voice; return Prismfall::GlassHorizonVoice; end
      def ask(text, choices, cancel = -1); return spire.ask(text, choices, cancel); end
      def confirm(text); return spire.confirm(text); end
      def say(text); Array(text).each { |t| spire.say(t) }; end
      def line(key, *args); return voice.pavilion_line(key, *args); end

      def store
        c = Prismfall.state.custom
        c[:pavilion] = {} if !c[:pavilion].is_a?(Hash)
        s = c[:pavilion]
        s[:records] ||= {}
        s[:bosses]  ||= {}
        s[:rush]    ||= 0
        return s
      end

      # A streak for each way to play: [mode, level, count]
      def record(mode, level, count)
        return store[:records]["#{mode}_#{level}_#{count}"] ||= { :streak => 0, :best => 0, :sets => 0 }
      end

      def open?; return spire.open?; end
      def rush_open?; return defined?(Prismfall::GlassHorizon) && Prismfall::GlassHorizon.finished? ? true : false; end

      #-------------------------------------------------------------------------
      # The 240
      #-------------------------------------------------------------------------
      # Who is in the Pavilion never changes: the Spire's trainer types and names, dealt out once, 48 to a tier.
      def roster
        @roster ||= begin
          all = spire::CHALLENGERS.select { |t, _c| GameData::TrainerType.exists?(t) }
                                  .flat_map { |t, c| c[:names].map { |n| [t, n, c[:types]] } }.sort_by { |t, n, _ty| "#{t}#{n}" }
          all.shuffle(random: Random.new(240)).first(TIER_SIZE * 5).each_slice(TIER_SIZE).to_a
        end
      end

      def tier_for(streak); return [streak / 10 + 1, 5].min; end

      # Skill by tier; the bosses and the top two tiers play at the best.
      def skill(tier); return [70, 80, 90, 100, 100][tier - 1]; end

      # Trainer i of a tier with their own six (the same every time); n of them come, the last one always.
      def trainer(tier, i, n, level, rng)
        type, name, types = roster[tier - 1][i]
        foe = NPCTrainer.new(name, type)
        foe.id = $player.make_foreign_ID
        six = spire.draw_sets(6, tier, Random.new(tier * 1000 + i), types)
        picked = (n >= 6) ? six : (six[0..-2].sample(n - 1, random: rng) + [six[-1]])
        picked.each { |s| foe.party << spire.build(s, level, foe) }
        spire.ring!(foe)
        return spire.expert(foe, skill(tier))
      end

      def boss_ids; return voice::PAVILION_BOSSES.keys.sort_by { |id| voice::PAVILION_BOSSES[id][:rank] }; end
      def boss_for(set_no); return boss_ids[(set_no - 1) % 36]; end

      # A boss with n Pokemon at a level: the ace, and the strongest of the rest. -> [trainer, field]
      def boss(id, n, level)
        type, name, ver = BOSS_TEAMS[id]
        foe = pbLoadTrainer(type, name, ver)
        raise ArgumentError, "The Pavilion has no team for #{id}" if !foe
        ace = foe.party.last
        rest = foe.party[0..-2]
        rest = rest.sort_by { |p| -p.species_data.base_stat_total }.first(n - 1).sort_by { |p| foe.party.index(p) } if n < foe.party.length
        team = rest + [ace]
        team.each do |p|
          p.level = level
          p.prismfall_boss_id = nil
          GameData::Stat.each_main { |s| p.iv[s.id] = Pokemon::IV_STAT_LIMIT }
          p.calc_stats
          p.heal
        end
        foe.party.replace(team)
        foe.items = []
        Prismfall::Bosses.make_boss(team.last, :PAVILION_BOSS_ACE) if defined?(Prismfall::Bosses) && Prismfall::Bosses.exists?(:PAVILION_BOSS_ACE)
        spire.ring!(foe)
        return [spire.expert(foe), voice::PAVILION_BOSSES[id][:field]]
      end

      #-------------------------------------------------------------------------
      # Battles
      #-------------------------------------------------------------------------
      def fight(foe, double, field)
        setBattleRule("canLose")
        setBattleRule("noExp")
        setBattleRule("noMoney")
        setBattleRule("noBagItems")
        setBattleRule(double ? "double" : "single")
        setBattleRule("field", field || "none") if defined?(FieldEffects)
        return TrainerBattle.start(foe) ? true : false
      end

      def boss_bout(id, count, level, double, field = nil, rush: false)
        foe, home = boss(id, count, level)
        v = voice::PAVILION_BOSSES[id]
        say(line(:boss_incoming, rush ? v[:rank] : SET, v[:rank], v[:title])) if !rush
        say(rush ? v[:boss_rush] : v[:intro])
        won = fight(foe, double, field || home)
        say(won ? v[:player_win] : v[:player_lose])
        beat(id) if won
        return won
      end

      # A boss beaten, in whatever mode. The thirty-sixth is the Prism Sovereign's ribbon.
      def beat(id)
        store[:bosses][id] = true
        return if store[:sovereign] || !boss_ids.all? { |b| store[:bosses][b] }
        store[:sovereign] = true
        @ceremony_due = true
      end

      def ceremony
        return if !@ceremony_due
        @ceremony_due = false
        say(line(:ribbon_ceremony))
        $player.party.each { |p| p.giveRibbon(:PRISMSOVEREIGN) if !p.egg? } if GameData::Ribbon.exists?(:PRISMSOVEREIGN)
        say("Your party received the Prism Sovereign Ribbon!")
      end

      def pays(mode, count, cleared, wins, sets_before)
        return wins if !cleared
        base = (MODES[mode][:set] || SET) == SET ? 10 : 6
        return base + [sets_before, 10].min + MODES[mode][:bp] + ((count == 6 && mode != :rental) ? 4 : 0)
      end

      #-------------------------------------------------------------------------
      # A set, and the next one
      #-------------------------------------------------------------------------
      # The draft's field: the ten in turn, starting where this trainer's record stands.
      def draft_field(sets); return DRAFT_FIELDS[sets % DRAFT_FIELDS.length]; end

      # The field is named and goes into the Field Notes before the six are chosen. false: not this one.
      def show_field(field)
        name = defined?(FieldEffects) ? FieldEffects::FieldNotes.field_label(field) : field.to_s
        say(line(:mode_field_draft, name))
        FieldEffects::FieldNotes.data[field] ||= { :count => 0 } if defined?(FieldEffects)
        loop do
          case ask("What first?", ["Choose my six", "Read the field's notes", "Use the PC", "Not now"], 3)
          when 0 then return true
          when 1 then say(FieldEffects::FieldNotes.effect_lines(field).join("\n")) if defined?(FieldEffects)
          when 2 then open_pc
          else return false
          end
          return true if defined?(Harness) && spire.answers.empty?
        end
      end

      def open_pc
        return if defined?(Harness)
        pbFadeOutIn { PokemonStorageScreen.new(PokemonStorageScene.new, $PokemonStorage).pbStartScreen(0) }
      end

      def rental_choice(level)
        ids = voice::RENTAL_TEAMS.keys.select { |id| RENTALS[id] }
        loop do
          i = ask("Whose team?", ids.map { |id| voice::RENTAL_TEAMS[id][:title] } + ["Never mind"], ids.length)
          return nil if i.nil? || i < 0 || i >= ids.length
          say(voice::RENTAL_TEAMS[ids[i]][:blurb])
          return rental(ids[i], level) if confirm("#{RENTALS[ids[i]].map { |s| GameData::Species.get(s[:species]).name }.join(', ')}. Take them?")
        end
      end

      def rental(id, level); return RENTALS[id].map { |s| spire.build(s, level, $player) }; end

      # One challenge: set after set until a loss or a stop. -> bouts won
      def run(mode, count, level, seed: nil)
        m = MODES[mode] or raise ArgumentError, "Unknown Pavilion mode #{mode.inspect}"
        rng = Random.new(seed || rand(1 << 30))
        rec = record(mode, level, count)
        length = m[:set] || SET
        backup = $player.party
        total = 0
        saved = []
        begin
          loop do
            field = nil
            if mode == :field_draft
              field = draft_field(rec[:sets])
              break if !show_field(field)
            end
            if total == 0 || mode == :field_draft
              $player.party = backup
              spire.restore(saved)
              saved = []
              team = (mode == :rental) ? rental_choice(level) : spire.choose_team(count)
              if !team
                say(spire.line(:need_team, count)) if mode != :rental
                break
              end
              saved = team.map { |p| [p, p.exp] } if mode != :rental
              team.each { |p| p.level = 50; p.calc_stats; p.heal } if mode != :rental && level == 50
              $player.party = team
            end
            wins, lost = 0, false
            order = {}
            length.times do |b|
              tier = tier_for(rec[:streak])
              order[tier] ||= (0...TIER_SIZE).to_a.shuffle(random: rng)
              $player.heal_party
              if b == length - 1 && mode != :field_draft
                won = boss_bout(boss_for(rec[:sets] + 1), count, level, m[:double])
              else
                foe = trainer(tier, order[tier].shift, count, level, rng)
                say(spire.line(:battle, b + 1, length, foe.full_name))
                won = fight(foe, m[:double], field)
              end
              $player.heal_party
              (lost = true; break) if !won
              wins += 1
              total += 1
              rec[:streak] += 1
              rec[:best] = [rec[:best], rec[:streak]].max
            end
            gain = pays(mode, count, !lost, wins, rec[:sets])
            spire.add_bp(gain)
            if lost
              say(spire.line(:set_lost, m[:label], rec[:streak], gain, spire.bp))
              rec[:streak] = rec[:sets] = 0
              break
            end
            rec[:sets] += 1
            say(spire.line(:set_cleared, m[:label], rec[:streak], gain, spire.bp))
            break if !confirm(spire.line(:go_on, rec[:streak]))
          end
        ensure
          $player.party = backup
          spire.restore(saved)
          $player.heal_party
        end
        ceremony
        return total
      end

      # All 36 with six at Lv. 100, healed in between, in four legs of nine. A leg won stays won; a loss goes back to
      # the start of its leg.
      def rush
        if !rush_open?
          say("Mentor Tove: The Sovereign Rush waits for you. Finish what you started out there first.")
          return 0
        end
        say(line(:mode_boss_rush))
        leg = store[:rush] % 4
        return 0 if !confirm("Leg #{leg + 1} of 4: nine bosses, six against six, no items from the Bag. Begin?")
        backup = $player.party
        team = spire.choose_team(6)
        return 0 if !team
        won = 0
        begin
          $player.party = team
          boss_ids[leg * RUSH_LEG, RUSH_LEG].each do |id|
            $player.heal_party
            break if !boss_bout(id, 6, 100, false, nil, :rush => true)
            won += 1
          end
        ensure
          $player.party = backup
          $player.heal_party
        end
        if won == RUSH_LEG
          store[:rush] += 1
          spire.add_bp(RUSH_BP)
          say("Leg #{leg + 1} is yours. You earned #{RUSH_BP} BP (you have #{spire.bp}).")
        end
        ceremony
        return won
      end

      #-------------------------------------------------------------------------
      # The desk, the counter, the tutor
      #-------------------------------------------------------------------------
      def desk
        return say(line(:closed)) if !open?
        loop do
          modes = MODES.keys
          cmds = modes.map { |k| MODES[k][:label] } + ["Sovereign Rush", "Records", "Rules", "Leave"]
          i = ask(line(:welcome), cmds, cmds.length - 1)
          if i < modes.length
            start(modes[i])
          elsif cmds[i] == "Sovereign Rush" then rush
          elsif cmds[i] == "Records" then records
          elsif cmds[i] == "Rules" then rules
          else
            return
          end
          return if defined?(Harness) && spire.answers.empty?
        end
      end

      def start(mode)
        m = MODES[mode]
        say(line(m[:line])) if mode != :field_draft
        level = [50, 100][ask("Which level?", ["Flat Lv. 50", "Open Lv. 100", "Back"], 2)]
        return if !level
        count = m[:counts][0]
        if m[:counts].length > 1
          count = m[:counts][ask("How many Pokémon?", m[:counts].map { |n| "#{n} each" } + ["Back"], m[:counts].length)]
          return if !count
        end
        run(mode, count, level)
      end

      def records
        rows = store[:records].map do |k, r|
          mode, level, count = k.match(/\A(.+)_(\d+)_(\d+)\z/).captures
          "#{MODES[mode.to_sym][:label]}, Lv. #{level}, #{count} each: streak #{r[:streak]}, best #{r[:best]}."
        end
        rows = ["No streaks yet."] if rows.empty?
        rows.each { |r| say(r) }
        say("Pavilion Bosses beaten: #{store[:bosses].length} of 36. You have #{spire.bp} BP.")
      end

      def rules
        say(["Flat: everyone at Lv. 50. Open: the other side at Lv. 100, and yours at their own levels.",
             "No Legendary, Mythical or Ultra Beast Pokémon; one of each species; no two holding the same item.",
             "No items from the Bag. Your team is healed between bouts.",
             "A set is ten bouts, and the tenth is a Pavilion Boss on their own field. A Field-Draft set is five.",
             "Your streak runs from set to set until you lose."])
      end

      def counter
        say(line(:bp_exchange, spire.bp))
        goods = COUNTER.select { |it, _c| GameData::Item.exists?(it) }
        loop do
          cmds = goods.map { |it, c| "#{GameData::Item.get(it).name} (#{c} BP)" } + ["A Nature Mint (#{MINT_BP} BP)", "Leave"]
          i = ask("You have #{spire.bp} BP.", cmds, cmds.length - 1)
          return if i.nil? || i < 0 || i >= goods.length + 1
          item, cost = goods[i] || [mint_choice, MINT_BP]
          if !item then next
          elsif spire.bp < cost then say("That's more BP than you have.")
          elsif pbReceiveItem(item) then spire.add_bp(-cost)
          end
          return if defined?(Harness) && spire.answers.empty?
        end
      end

      def mint_choice
        list = PF_MINTS.select { |m| GameData::Item.exists?(m) }
        i = ask("Which one?", list.map { |m| GameData::Item.get(m).name } + ["Never mind"], list.length)
        return (i && i >= 0) ? list[i] : nil
      end

      # Ten BP for a move the species can be taught and doesn't know.
      def tutor_moves(pk)
        return [] if !pk || pk.egg? || pk.shadowPokemon?
        return GameData::Species.get_species_form(pk.species, pk.form).tutor_moves.uniq.reject { |m| pk.hasMove?(m) }
      end

      def tutor
        return say("A lesson is #{TUTOR_BP} BP. You have #{spire.bp}.") if spire.bp < TUTOR_BP
        return if !confirm("A lesson in any move your Pokémon can be taught: #{TUTOR_BP} BP. You have #{spire.bp}. Who's it for?")
        pbChoosePokemon(1, 3, proc { |pk| !tutor_moves(pk).empty? })
        idx = $game_variables[1].to_i
        return if idx < 0
        pk = $player.party[idx]
        moves = tutor_moves(pk).sort_by { |m| GameData::Move.get(m).name }
        i = ask("Which move?", moves.map { |m| GameData::Move.get(m).name } + ["None"], moves.length)
        return if i.nil? || i < 0 || i >= moves.length
        spire.add_bp(-TUTOR_BP) if pbLearnMove(pk, moves[i])
      end
    end
  end
end

def pf_pavilion_desk;    return Prismfall::Pavilion.desk;    end
def pf_pavilion_rush;    return Prismfall::Pavilion.rush;    end
def pf_pavilion_counter; return Prismfall::Pavilion.counter; end
def pf_pavilion_tutor;   return Prismfall::Pavilion.tutor;   end

# Driftwood Bastion's desk was placed with the Spire's call; on that map it's the Pavilion's.
alias __pf_pavilion_spire_desk pf_spire_desk
def pf_spire_desk(&legacy)
  return Prismfall::Pavilion.desk if $game_map && $game_map.map_id == Prismfall::Pavilion::MAP
  return __pf_pavilion_spire_desk(&legacy)
end
