#===============================================================================
# Prismfall Core - 062 The hub town (Reuben, 2026-12-19: "we need like an actual town (kinda like treasure town from
# pmd, different name ofc) / maybe this is where the village hidden in the leaves happens..?"). Claude, 2026-12-19.
#-------------------------------------------------------------------------------
# The systems of the hidden village; the map, its name, its people and every line are Gemini's (design/HUB_TOWN.md).
# Her events call these:
#   pf_hub_board          the Job Board (PMD's bulletin and outlaw boards): take, list and hand in jobs
#   pf_hub_bank           the bank: money kept here is not lost to a blackout
#   pf_hub_cafe           the juice bar: three of a berry -> a drink for one Pokemon (EVs, friendship)
#   pf_hub_shop           the twin shop: stock grows with the Job Board rank and the badges
#   pf_hub_rank           the rank and the points to the next one (for the board keeper's lines)
#   pf_clone_gauntlet(:key, [trainer_type, name, version])   five copies, one real (below)
#
# Jobs (PMD's three kinds): RESCUE (a lost Pokemon waits on a map you have been to), OUTLAW (a wild Pokemon gone bad,
# fought as a boss and not catchable), DELIVER (bring items to the board). Rescues and outlaws are set down at
# generated open cells (063_HubSpots.rb, tools/audit/hub_spots.py) on maps the player has visited, so every job can
# be reached; the event exists only while the job is taken. Six jobs on the board, four taken at once; the board
# refills each day and with each badge. Points raise the rank (Normal .. Master); each rank pays once and opens stock.
#===============================================================================
class PokemonGlobalMetadata
  attr_accessor :pf_hub      # { :bank, :points, :paid_ranks, :board, :taken, :next_id, :stamp, :clone, :facts, :done }
end

module Prismfall
  module Hub
    NAME = "Fernveil"                  # Hidden village hub (design/FERNVEIL_NINJA_ARC.md)
    BOARD_SIZE = 6
    TAKEN_MAX = 4
    BANK_MAX = 9_999_999

    # [rank, points needed, what the rank pays once]
    RANKS = [
      [:NORMAL,  0,    []],
      [:BRONZE,  40,   [[:EXPCANDYM, 3]]],
      [:SILVER,  120,  [[:ABILITYCAPSULE, 1], [:QUICKBALL, 5]]],
      [:GOLD,    260,  [[:PPMAX, 2], [:EXPCANDYL, 3]]],
      [:DIAMOND, 480,  [[:ADAMANTMINT, 1], [:MODESTMINT, 1], [:JOLLYMINT, 1], [:TIMIDMINT, 1]]],
      [:SUPER,   800,  [[:ABILITYPATCH, 1]]],
      [:ULTRA,   1250, [[:EXPCANDYXL, 3], [:BIGNUGGET, 2]]],
      [:HYPER,   1850, [[:LIFEORB, 1], [:FOCUSSASH, 1]]],
      [:MASTER,  2600, [[:ABILITYPATCH, 2], [:COMETSHARD, 3]]]
    ].freeze
    RANK_NAMES = { :NORMAL => "Normal", :BRONZE => "Bronze", :SILVER => "Silver", :GOLD => "Gold", :DIAMOND => "Diamond",
                   :SUPER => "Super", :ULTRA => "Ultra", :HYPER => "Hyper", :MASTER => "Master" }.freeze

    # DELIVER wants, by stars: only what the game hands out (design/benchmarks/road_kit.json, the marts, the berry
    # plants). No map grows a Sitrus, Lum or Leppa Berry and nothing gives an Elixir (2026-12-22), so they are out
    # until one does (REVIEW 20).
    WANTS = {
      1 => [[:ORANBERRY, 3], [:PECHABERRY, 3], [:CHERIBERRY, 3], [:POTION, 3], [:REPEL, 2], [:POKEBALL, 5]],
      2 => [[:ASPEARBERRY, 3], [:SUPERPOTION, 3], [:REVIVE, 1], [:FULLHEAL, 2], [:GREATBALL, 3], [:ESCAPEROPE, 2]],
      3 => [[:HYPERPOTION, 2], [:REVIVE, 3], [:MAXREPEL, 3], [:ULTRABALL, 3], [:ETHER, 2], [:STARDUST, 2]],
      4 => [[:MAXPOTION, 2], [:FULLRESTORE, 1], [:MAXREVIVE, 1], [:ETHER, 4], [:FULLHEAL, 4], [:STARPIECE, 1]]
    }.freeze
    # a job's prize besides money and points, by stars
    PRIZES = {
      1 => [[:EXPCANDYS, 2], [:GREATBALL, 3], [:SUPERPOTION, 2], [:ORANBERRY, 5]],
      2 => [[:EXPCANDYM, 1], [:ULTRABALL, 2], [:HPUP, 1], [:PROTEIN, 1], [:IRON, 1], [:CALCIUM, 1], [:ZINC, 1], [:CARBOS, 1]],
      3 => [[:EXPCANDYM, 2], [:PPUP, 1], [:HEARTSCALE, 2], [:NUGGET, 1], [:FIRESTONE, 1], [:WATERSTONE, 1],
            [:THUNDERSTONE, 1], [:LEAFSTONE, 1], [:MOONSTONE, 1], [:ICESTONE, 1]],
      4 => [[:EXPCANDYL, 1], [:PPUP, 2], [:BIGNUGGET, 1], [:SHINYSTONE, 1], [:DUSKSTONE, 1], [:DAWNSTONE, 1],
            [:SUNSTONE, 1], [:LINKINGCORD, 1], [:RARECANDY, 1]]
    }.freeze

    # the twin shop: [item, rank index it opens at, badges it opens at]
    STOCK = [
      [:POKEBALL, 0, 0], [:POTION, 0, 0], [:REPEL, 0, 0], [:ESCAPEROPE, 0, 0], [:ORANBERRY, 0, 0],
      [:GREATBALL, 0, 2], [:SUPERPOTION, 0, 2], [:FULLHEAL, 0, 2],
      [:QUICKBALL, 1, 2], [:DUSKBALL, 1, 2], [:TIMERBALL, 1, 4], [:EXPCANDYS, 1, 0],
      [:ULTRABALL, 2, 6], [:HYPERPOTION, 2, 6], [:REVIVE, 2, 4], [:SITRUSBERRY, 2, 0], [:EXPCANDYM, 2, 4],
      [:SUPERREPEL, 2, 4], [:HEARTSCALE, 3, 0], [:ETHER, 3, 6], [:LEPPABERRY, 3, 6],
      [:MAXREPEL, 3, 8], [:MAXPOTION, 4, 10], [:ELIXIR, 4, 10], [:EXPCANDYL, 4, 10],
      [:FULLRESTORE, 5, 12], [:MAXREVIVE, 5, 12], [:PPUP, 5, 8], [:LUMBERRY, 5, 0],
      [:ABILITYCAPSULE, 6, 12], [:EXPCANDYXL, 7, 16], [:PPMAX, 8, 16]
    ].freeze

    # Spinda's Fern Press: three of a berry -> [stat it trains, base EVs (+5), friendship]
    # 20% chance of a Rare Drink proc granting +10 EVs instead of +5 EVs!
    JUICES = {
      :ORANBERRY   => [:HP, 5, 3],              :CHERIBERRY => [:ATTACK, 5, 3],
      :ASPEARBERRY => [:DEFENSE, 5, 3],         :CHESTOBERRY => [:SPECIAL_ATTACK, 5, 3],
      :RAWSTBERRY  => [:SPECIAL_DEFENSE, 5, 3], :PECHABERRY => [:SPEED, 5, 3],
      :SITRUSBERRY => [nil, 0, 20]
    }.freeze
    JUICE_COST = 3
    JUICE_RARE_CHANCE = 20   # % chance for a sparkling Rare Drink (+10 EV!)
    JUICE_RARE_EV     = 10

    def self.store
      return {} if !$PokemonGlobal
      h = ($PokemonGlobal.pf_hub ||= {})
      h[:bank] ||= 0; h[:points] ||= 0; h[:paid_ranks] ||= [0]; h[:board] ||= []; h[:taken] ||= []
      h[:next_id] ||= 1; h[:done] ||= 0
      return h
    end

    #--- ranks --------------------------------------------------------------------------------------------------------
    def self.rank_index(points = store[:points])
      idx = 0
      RANKS.each_with_index { |r, i| idx = i if points >= r[1] }
      return idx
    end

    def self.rank_name(idx = rank_index)
      return _INTL(RANK_NAMES[RANKS[idx][0]])
    end

    def self.rank_line
      idx = rank_index
      nxt = RANKS[idx + 1]
      return _INTL("{1} Rank, {2} points.", rank_name(idx), store[:points]) if !nxt
      return _INTL("{1} Rank, {2} points ({3} to {4}).", rank_name(idx), store[:points], nxt[1] - store[:points],
                   rank_name(idx + 1))
    end

    def self.pay_ranks
      h = store
      (1..rank_index).each do |i|
        next if h[:paid_ranks].include?(i)
        h[:paid_ranks] << i
        pbMessage(_INTL("Rank up! The team is now {1} Rank.", rank_name(i)))
        RANKS[i][2].each { |item, qty| pbReceiveItem(item, qty) if GameData::Item.exists?(item) }
      end
    end

    #--- the bank -----------------------------------------------------------------------------------------------------
    def self.bank
      h = store
      loop do
        c = pbMessage(_INTL("You carry ${1}. Saved here: ${2}. Money saved here is not lost if your team falls.",
                            $player.money.to_s_formatted, h[:bank].to_s_formatted),
                      [_INTL("Save money"), _INTL("Take money out"), _INTL("Leave")], 3)
        case c
        when 0
          room = [$player.money, BANK_MAX - h[:bank]].min
          next pbMessage(_INTL("There's nothing to save.")) if room <= 0
          deposit(choose_amount(_INTL("Save how much?"), room))
        when 1
          room = [h[:bank], Settings::MAX_MONEY - $player.money].min
          next pbMessage(_INTL("There's nothing to take out.")) if room <= 0
          withdraw(choose_amount(_INTL("Take out how much?"), room))
        else
          return
        end
      end
    end

    def self.deposit(n)
      h = store
      n = [n.to_i, $player.money, BANK_MAX - h[:bank]].min
      return 0 if n <= 0
      $player.money -= n
      h[:bank] += n
      return n
    end

    def self.withdraw(n)
      h = store
      n = [n.to_i, h[:bank], Settings::MAX_MONEY - $player.money].min
      return 0 if n <= 0
      h[:bank] -= n
      $player.money += n
      return n
    end

    def self.choose_amount(text, max)
      params = ChooseNumberParams.new
      params.setRange(0, max)
      params.setDefaultValue(max)
      params.setCancelValue(0)
      return pbMessageChooseNumber(text, params).to_i
    end

    #--- the juice bar (Spinda's Fern Press: +5 EV base, 20% Rare Drink +10 EV!) -------------------------------------
    def self.cafe
      have = JUICES.keys.select { |b| $bag.quantity(b) >= JUICE_COST }
      return pbMessage(_INTL("Spinda: Three of a berry make one juice! Bring three of a kind and I'll press it fresh!")) if have.empty?
      names = have.map do |b|
        st, ev, _joy = JUICES[b]
        what = st ? _INTL("+{1} {2} EV (chance of +{3} Rare!)", ev, GameData::Stat.get(st).name, JUICE_RARE_EV) : _INTL("a big friendship boost")
        _INTL("{1} ({2})", GameData::Item.get(b).name, what)
      end
      c = pbMessage(_INTL("Spinda: Which berries go into the Fern Press?"), names + [_INTL("Never mind")], names.length + 1)
      return if c < 0 || c >= have.length
      berry = have[c]
      # Inside Fernveil PMD mode, let the player juice their active Rental Squad directly!
      if defined?(PrismfallPMD) && PrismfallPMD.active? && !PrismfallPMD.rental_party.empty?
        squad = PrismfallPMD.rental_party
        choices = squad.map { |p| _INTL("{1} (Lv. {2})", p.name, p.level) } + [_INTL("Cancel")]
        pick = pbMessage(_INTL("Spinda: Who gets this cup?"), choices, choices.length)
        return if pick < 0 || pick >= squad.length
        return drink(squad[pick], berry)
      end
      pbMessage(_INTL("Spinda: Who drinks it?"))
      pbChooseNonEggPokemon(1, 3)
      idx = $game_variables[1]
      pkmn = idx.is_a?(Integer) && idx >= 0 ? $player.party[idx] : nil
      return if !pkmn || pkmn.egg?
      drink(pkmn, berry)
    end

    # the drink itself (headless tests call this; pass rare: true/false to deterministically test procs)
    def self.drink(pkmn, berry, rare: nil)
      st, ev, joy = JUICES[berry]
      return false if !st && joy <= 0
      $bag.remove(berry, JUICE_COST)
      is_rare = rare.nil? ? (st && rand(100) < JUICE_RARE_CHANCE) : (st && !!rare)
      gain_ev = is_rare ? JUICE_RARE_EV : ev
      add = 0
      if st
        total = pkmn.ev.values.sum
        add = [gain_ev, Pokemon::EV_STAT_LIMIT - pkmn.ev[st], Pokemon::EV_LIMIT - total].min
        pkmn.ev[st] += add if add > 0
        pkmn.calc_stats
      end
      pkmn.happiness = [pkmn.happiness + joy, 255].min
      if is_rare && add > 0
        pbSEPlay("Mining found all") rescue nil
        pbMessage(_INTL("✨ RARE DRINK! Spinda's press struck pure nectar! {1} gained +{2} {3} EVs!",
                        pkmn.name, add, GameData::Stat.get(st).name))
      elsif st && add > 0
        pbMessage(_INTL("{1} drank it all! Gained +{2} {3} EVs!",
                        pkmn.name, add, GameData::Stat.get(st).name))
      else
        pbMessage(_INTL("{1} drank it all!", pkmn.name))
      end
      return is_rare ? :rare : true
    end

    #--- the twin shop ------------------------------------------------------------------------------------------------
    def self.stock
      r = rank_index
      b = Prismfall.badge_count
      return STOCK.select { |item, ri, bi| r >= ri && b >= bi && GameData::Item.exists?(item) }.map(&:first)
    end

    def self.shop
      pbPokemonMart(stock)
    end

    #--- the Job Board ------------------------------------------------------------------------------------------------
    def self.stamp
      t = pbGetTimeNow
      return [t.year, t.yday, Prismfall.badge_count]
    end

    def self.job_maps
      vis = ($PokemonGlobal.visitedMaps rescue {}) || {}
      return SPOTS.keys.select { |m| vis[m] && !wild_species(m).empty? }
    end

    def self.wild_species(map_id)
      enc = GameData::Encounter.get(map_id, $PokemonGlobal.encounter_version) rescue nil
      enc ||= (GameData::Encounter.get(map_id, 0) rescue nil)
      return [] if !enc
      out = []
      enc.types.each_value { |slots| slots.each { |s| out << s[1] } }
      return out.uniq.select do |sp|
        d = GameData::Species.get(sp) rescue nil
        d && (d.flags & %w[Legendary Mythical UltraBeast Paradox]).empty?
      end
    end

    def self.stars_now
      b = Prismfall.badge_count
      return b < 4 ? [1, 1, 2] : b < 8 ? [1, 2, 2, 3] : b < 12 ? [2, 3, 3, 4] : [3, 4, 4]
    end

    def self.level_for(stars)
      cap = (Prismfall::LevelCap.current rescue 30)
      return [[cap - 6 + stars * 2, 5].max, cap].min
    end

    def self.new_job(kind, rng)
      h = store
      stars = stars_now.sample(random: rng)
      job = { :id => h[:next_id], :kind => kind, :stars => stars, :state => :open,
              :money => [400, 900, 1800, 3500][stars - 1] + rng.rand(5) * 50, :points => stars * 10 }
      job[:prize] = PRIZES[stars].sample(random: rng)
      h[:next_id] += 1
      if kind == :deliver
        job[:item], job[:qty] = WANTS[stars].sample(random: rng)
        return job
      end
      maps = job_maps
      return nil if maps.empty?
      job[:map] = maps.sample(random: rng)
      job[:x], job[:y] = SPOTS[job[:map]].sample(random: rng)
      job[:species] = wild_species(job[:map]).sample(random: rng)
      job[:level] = level_for(stars)
      job[:points] += 5 if kind == :outlaw
      return job
    end

    def self.refill(force = false)
      h = store
      return if !force && h[:stamp] == stamp && !h[:board].empty?
      h[:stamp] = stamp
      rng = Random.new(stamp.hash ^ h[:next_id])
      h[:board] = []
      kinds = [:rescue, :outlaw, :deliver, :rescue, :outlaw, :deliver]
      kinds.each do |k|
        j = new_job(k, rng) || new_job(:deliver, rng)
        h[:board] << j if j
        break if h[:board].length >= BOARD_SIZE
      end
    end

    def self.job_label(j)
      s = "*" * j[:stars]
      case j[:kind]
      when :rescue  then _INTL("{1} Rescue: a lost {2} on {3}", s, GameData::Species.get(j[:species]).name, map_name(j[:map]))
      when :outlaw  then _INTL("{1} Outlaw: {2} (Lv. {3}) on {4}", s, GameData::Species.get(j[:species]).name, j[:level], map_name(j[:map]))
      else               _INTL("{1} Deliver: {2} x{3}", s, GameData::Item.get(j[:item]).name, j[:qty])
      end
    end

    def self.map_name(id)
      return (pbGetMapNameFromId(id) rescue "Map #{id}")
    end

    def self.take(job)
      h = store
      return false if h[:taken].length >= TAKEN_MAX
      job[:state] = :taken
      h[:board].delete(job)
      h[:taken] << job
      $game_map.need_refresh = true if $game_map
      return true
    end

    def self.ready?(job)
      return job[:state] == :done if job[:kind] != :deliver
      return $bag.quantity(job[:item]) >= job[:qty]
    end

    def self.hand_in(job)
      h = store
      return false if !ready?(job)
      $bag.remove(job[:item], job[:qty]) if job[:kind] == :deliver
      h[:taken].delete(job)
      h[:points] += job[:points]
      h[:done] += 1
      $player.money += job[:money]
      pbMessage(_INTL("Job done! ${1} and {2} points.", job[:money].to_s_formatted, job[:points]))
      item, qty = job[:prize]
      pbReceiveItem(item, qty) if item && GameData::Item.exists?(item)
      pay_ranks
      return true
    end

    def self.board
      refill
      pbMessage(_INTL("The Job Board of {1}. {2}", NAME, rank_line))
      40.times do
        h = store
        ready = h[:taken].select { |j| ready?(j) }
        opts = [_INTL("Take a job"), _INTL("My jobs ({1}/{2})", h[:taken].length, TAKEN_MAX)]
        opts << _INTL("Hand in ({1} ready)", ready.length) if !ready.empty?
        opts << _INTL("Leave")
        c = pbMessage(_INTL("What will you do?"), opts, opts.length)
        case opts[c]
        when _INTL("Take a job")
          next pbMessage(_INTL("The board is bare. New jobs go up tomorrow, or with your next badge.")) if h[:board].empty?
          next pbMessage(_INTL("Your job list is full. Finish one first.")) if h[:taken].length >= TAKEN_MAX
          labels = h[:board].map { |j| job_label(j) }
          k = pbMessage(_INTL("Which job?"), labels + [_INTL("Back")], labels.length + 1)
          next if k < 0 || k >= h[:board].length
          j = h[:board][k]
          pbMessage(_INTL("Taken: {1}.", job_label(j))) if take(j)
        when _INTL("My jobs ({1}/{2})", h[:taken].length, TAKEN_MAX)
          next pbMessage(_INTL("No jobs taken.")) if h[:taken].empty?
          labels = h[:taken].map { |j| job_label(j) + (ready?(j) ? _INTL(" (ready)") : "") }
          k = pbMessage(_INTL("Your jobs."), labels + [_INTL("Back")], labels.length + 1)
          next if k < 0 || k >= h[:taken].length
          j = h[:taken][k]
          if pbConfirmMessage(_INTL("Give up this job?"))
            h[:taken].delete(j)
            $game_map.need_refresh = true if $game_map
          end
        when _INTL("Hand in ({1} ready)", ready.length)
          ready.each { |j| hand_in(j) }
        else
          return
        end
      end
    end

    # a rescue or outlaw event, set down while its job is taken (the map-setup hook below)
    def self.meet(job_id, event_id)
      j = store[:taken].find { |x| x[:id] == job_id }
      return if !j || j[:state] == :done
      name = GameData::Species.get(j[:species]).name
      if j[:kind] == :rescue
        pbSEPlay("Cries/#{j[:species]}") rescue nil
        pbMessage(_INTL("It's the lost {1}! It looks so relieved to see you.", name))
        pbMessage(_INTL("{1} heads home on its own. Report to the Job Board!", name))
        j[:state] = :done
      else
        pbMessage(_INTL("The outlaw {1}! It won't come quietly!", name))
        return if !fight_outlaw(j)
        pbMessage(_INTL("The outlaw {1} is beaten and taken in. Report to the Job Board!", name))
        j[:state] = :done
      end
      ev = $game_map.events[event_id]
      ev&.erase
    end

    def self.outlaw_id(j)
      return :"HUB_OUTLAW_#{j[:id]}"
    end

    def self.fight_outlaw(j)
      id = outlaw_id(j)
      Prismfall::Bosses.register(id, { :species => j[:species], :level => j[:level], :bars => (j[:stars] >= 3 ? 2 : 1),
                                       :ivs => 31, :catch => false, :can_run => true, :can_lose => true,
                                       :name => _INTL("Outlaw {1}", GameData::Species.get(j[:species]).name) })
      pkmn = Prismfall::Bosses.create_pokemon(id)
      Prismfall::Bosses.start_wild(pkmn, id, :can_lose => true)
      won = $game_variables[1] == 1
      $player.heal_party if $game_variables[1] == 2 || $game_variables[1] == 5
      return won
    end

    # events for this map's taken rescue / outlaw jobs (called from :on_game_map_setup)
    def self.inject(map_id, map)
      return if !$PokemonGlobal || !$PokemonGlobal.pf_hub
      jobs = store[:taken].select { |j| j[:map] == map_id && j[:state] != :done && j[:kind] != :deliver }
      return if jobs.empty?
      nid = (map.events.keys.max || 0) + 1
      jobs.each do |j|
        ev = RPG::Event.new(j[:x], j[:y])
        ev.id = nid
        ev.x = j[:x]
        ev.y = j[:y]
        ev.name = "Hub job #{j[:id]}"
        pg = RPG::Event::Page.new
        pg.graphic ||= RPG::Event::Page::Graphic.new
        pg.graphic.character_name = "Followers/#{j[:species]}"
        pg.graphic.direction = 2
        pg.step_anime = true
        pg.trigger = 0
        pg.list = [RPG::EventCommand.new(355, 0, ["Prismfall::Hub.meet(#{j[:id]}, #{nid})"]), RPG::EventCommand.new(0, 0, [])]
        ev.pages = [pg]
        map.events[nid] = ev
        nid += 1
      end
    end
  end

  #=============================================================================
  # The clone gauntlet (the ninja questline, part IV): five copies of one ninja, one real. Each copy says one thing
  # about the player's own road; the copies lie and the real one does not, so one true line finds it. A wrong pick
  # pops the copy and costs a spar with a weaker clone; three wrong picks and the ninja slips away (try again).
  # Facts are the player's own: recorded with CloneGauntlet.record(:key, value) at the moments Gemini's scenes choose
  # (the Academy test's lead, say); the starter and the first Warden beaten are always known.
  #=============================================================================
  module CloneGauntlet
    COPIES = 5
    TRIES = 3

    def self.facts
      h = Prismfall::Hub.store
      return (h[:facts] ||= {})
    end

    # decoys: the wrong answers the copies may claim for this fact (Mei's scene passes the other ninjas' names)
    def self.record(key, value, decoys: nil)
      facts[key.to_sym] = value
      facts[:"#{key}_decoys"] = Array(decoys).map(&:to_s) if decoys && !Array(decoys).empty?
    end

    # [fact text with {1}, the true value, decoys] the player can know
    def self.questions
      qs = []
      info = (Prismfall.state.starter rescue nil)
      st = info.is_a?(Hash) ? info[:species] : nil
      if st
        gen = info[:gen]
        same = ((0..2).map { |s| (Prismfall::Rival.line(gen, s)[0] rescue nil) }.compact rescue [])   # the two it was not
        decoys = (same + %i[CHARMANDER BULBASAUR SQUIRTLE TREECKO TORCHIC MUDKIP]).uniq - [st]
        qs << ["Your first partner was {1}.", species_name(st), decoys.first(4).map { |d| species_name(d) }]
      end
      facts.each do |k, v|
        case k
        when :academy_lead
          others = ($player.party.map(&:species) - [v]).uniq.first(4).map { |d| species_name(d) }
          others += %w[Riolu Zubat Pidgey Rattata].first(4 - others.length) if others.length < 4
          qs << ["When you passed our Academy test, {1} led your team.", species_name(v), others]
        when :academy_badges
          qs << ["You held {1} badges when you came to the Academy.", v.to_s, ((0..8).to_a - [v]).first(4).map(&:to_s)]
        when :partner
          qs << ["When the Directorate's scouts came to the gate, {1} fought beside you.", v.to_s, (facts[:partner_decoys] || %w[Hana Ren Sora Kai])]
        end
      end
      qs << ["You have {1} badges now.", Prismfall.badge_count.to_s,
             ((Prismfall.badge_count - 3)..(Prismfall.badge_count + 3)).to_a.reject { |n| n < 0 || n == Prismfall.badge_count }.map(&:to_s)]
      return qs
    end

    def self.species_name(sp)
      return (GameData::Species.get(sp).name rescue sp.to_s)
    end

    # one round: [index of the real copy, the five lines]
    def self.deal(rng = Random.new)
      qs = questions
      real = rng.rand(COPIES)
      lines = (0...COPIES).map do |i|
        q = qs[i % qs.length]
        val = (i == real) ? q[1] : (q[2] - [q[1]]).sample(random: rng) || q[2].first
        _INTL(q[0], val)
      end
      return [real, lines]
    end

    # the scene: Gemini's event calls this once the copies stand; returns true once the real one is beaten
    def self.run(key, trainer, rng = Random.new)
      tries = 0
      while tries < TRIES
        real, lines = deal(rng)
        lines.each_with_index { |l, i| pbMessage(_INTL("Copy {1}: \"{2}\"", i + 1, l)) }
        c = pbMessage(_INTL("Which one is real?"), (1..COPIES).map { |i| _INTL("Copy {1}", i) }, -1)
        return false if c < 0
        if c == real
          setBattleRule("canLose")
          won = TrainerBattle.start(*trainer)
          (Prismfall::Hub.store[:clone] ||= {})[key] = :won if won
          return won
        end
        tries += 1
        pbMessage(_INTL("Poof! Copy {1} was a fake!", c + 1))
      end
      pbMessage(_INTL("The copies scatter into the leaves. The real one is gone—for now."))
      return false
    end
  end
end

EventHandlers.add(:on_game_map_setup, :prismfall_hub_jobs,
  proc { |map_id, map, _tileset| Prismfall::Hub.inject(map_id, map) }
)

def pf_hub_board;  return Prismfall::Hub.board; end
def pf_hub_bank;   return Prismfall::Hub.bank;  end
def pf_hub_cafe;   return Prismfall::Hub.cafe;  end
def pf_hub_shop;   return Prismfall::Hub.shop;  end
def pf_hub_rank;   return Prismfall::Hub.rank_line; end
def pf_clone_gauntlet(key, trainer); return Prismfall::CloneGauntlet.run(key, trainer); end
