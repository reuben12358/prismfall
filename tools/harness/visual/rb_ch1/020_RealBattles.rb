#===============================================================================
# DEV-ONLY: the reboot walked with every battle FOUGHT (Claude, 2026-12-16: Act I; 2026-12-18: Acts II-III too,
# ACT1_FROM=act2 from the fought Act I's own end save, legs rb16-rb23 of 030_RebootActs23.rb).
#   RB_REAL=1 bash tools/harness/visual/intro/run_intro.sh --capture .../010_RebootCh1Walk.rb --plan rbch1walk
# 010's walker auto-wins battles (it checks the story's flow). With RB_REAL=1 it loads this file and nothing is
# skipped: every battle runs through the real battle code with the engine's AI on the player's side
# (battle.controlPlayer, skill RB_SKILL, default 100) on the engine's own no-visuals scene (tools/harness/log_scene.rb),
# so EXP, level-ups, level-up moves, evolutions, the level cap, money and losses are the game's own.
#
# The player this models (a first-time player on Standard, neither rushing nor grinding):
#   * fights every sight trainer on each map of the walked road (events named "Trainer(n)"), once;
#   * meets RB_WILDS (4) wild Pokémon on each map with grass or a cave table, from the map's own table;
#   * catches: while the party is under six, throws Poké Balls at the first wild of a new species on each map
#     (after one turn of fighting); buys Poké Balls and potions in each town with the money it has;
#   * heals at every town with a Pokémon Center, and before each Gym Leader (walks back to the Center);
#   * uses potions between battles (under half HP) and up to three in a battle;
#   * a new move replaces the weakest one when it is stronger; nothing is taught by TM (RB_KIT=1: see below);
#   * with six in the party it still catches a clearly stronger wild species (base stats 40 above its weakest
#     member's): Ultra Balls from the fifth badge, thrown from the first turn; the weakest goes to the PC
#     (RB_UPGRADE=0: the six it has are the six it keeps).
# RB_KIT=1, a third model (Claude, 2026-12-22): it also takes what the road hands out (design/benchmarks/road_kit.json,
# tools/audit/road_kit.rb): on the first visit to a map, its item balls and gifts (not a Gym's TM: the Leader's event
# gives that for real), two berries from each berry plant, and one of each held item its Marts sell when the money
# is spare (three times the price). Before each battle every Pokemon without an item gets the best it has: a Life
# Orb, Leftovers, Expert Belt, Assault Vest or a Choice item (no status move), Focus Sash, its STAB type booster,
# Shell Bell, a berry. Each TM goes to every member, highest level first, that can learn it and is stronger for it
# (TMs are reusable, Core 067; a single-use one would go to the first only).
# When it loses a fight the story does not let it lose: it is healed (the blackout), pays the blackout's money,
# trains on the last grass it saw (RB_GRIND real wild battles) and tries again; after RB_TRIES losses the fight is
# marked a WALL and passed, so the rest of the act can still be measured.
# Every attempt is a line in Captures/real_battles.jsonl; the full logs of the losses, the rivals and the Leaders are in
# Captures/real_logs/. tools/audit/act1_difficulty.py turns the file into the report.
#===============================================================================
require "json"
load "/home/claude/prismfall/tools/harness/log_scene.rb"

module RealRun
  OUT       = File.expand_path("Captures")          # the test game's own folder (two copies can run side by side)
  LOG       = File.join(OUT, "real_battles.jsonl")
  LOGDIR    = File.join(OUT, "real_logs")
  WILDS     = (ENV["RB_WILDS"] || 4).to_i
  TRIES     = (ENV["RB_TRIES"] || 4).to_i
  GRIND     = (ENV["RB_GRIND"] || 6).to_i
  SKILL     = (ENV["RB_SKILL"] || 100).to_i
  TRAINERS  = ENV["RB_TRAINERS"] != "0"       # RB_TRAINERS=0: only the trainers the road itself walks into
  CATCH     = ENV["RB_CATCH"] != "0"
  UPGRADE   = ENV["RB_UPGRADE"] != "0"        # a full party still catches a clearly stronger species and benches its weakest
  UP_MARGIN = (ENV["RB_UP_MARGIN"] || 40).to_i
  # RB_STYLE=team (default): the weakest able Pokémon leads and, when the foe out-levels it, switches to the strongest
  # on the first turn (switch-training, how a team is raised without an Exp. All). RB_STYLE=carry: the strongest leads.
  STYLE     = (ENV["RB_STYLE"] || "team")
  EXPALL    = ENV["RB_EXPALL"] == "1"         # force the Exp. All's effect on (Larch hands one over in the reboot's Chapter 1 now, so it is on anyway)
  KIT       = ENV["RB_KIT"] == "1"            # takes and uses the held items and TMs the road hands out (above)
  HANG      = (ENV["RB_HANG"] || 40).to_i     # seconds without a battle line, or a message, before a battle counts as hung
  KIT_FILE  = File.expand_path("../../../../design/benchmarks/road_kit.json", __dir__)
  KIT_ORDER = %i[LIFEORB LEFTOVERS EXPERTBELT ASSAULTVEST CHOICEBAND CHOICESPECS FOCUSSASH].freeze
  KIT_BOOST = { :NORMAL => :SILKSCARF, :FIRE => :CHARCOAL, :WATER => :MYSTICWATER, :GRASS => :MIRACLESEED,
                :ELECTRIC => :MAGNET, :ICE => :NEVERMELTICE, :FIGHTING => :BLACKBELT, :POISON => :POISONBARB,
                :GROUND => :SOFTSAND, :FLYING => :SHARPBEAK, :PSYCHIC => :TWISTEDSPOON, :BUG => :SILVERPOWDER,
                :ROCK => :HARDSTONE, :GHOST => :SPELLTAG, :DRAGON => :DRAGONFANG, :DARK => :BLACKGLASSES,
                :STEEL => :METALCOAT, :FAIRY => :FAIRYFEATHER }.freeze
  KIT_BERRIES = %i[SITRUSBERRY LUMBERRY ORANBERRY].freeze
  TOWNS     = [100, 140, 120, 570, 160, 590, 180]        # a Pokémon Center and a Mart (Act I; later towns: town?)
  BIG       = /LEADER_|RIVAL_|FIXER_|RADICAL_|COMMANDER_|DOCTOR_|CHAMPION_|DIRECTOR_|CAPTAIN_|ARCEUS_/   # the story's named fights: the best leads, the log is kept
  HEALS     = [:POTION, :SUPERPOTION, :HYPERPOTION]
  @seen = {}; @n = 0; @last_grass = nil; @own_wild = false; @catching = false; @battle = nil; @events = []
  @n = File.foreach(LOG).count if File.exist?(LOG) && !ENV["ACT1_FROM"].to_s.empty?   # a resumed walk goes on numbering

  class << self
    attr_accessor :battle, :catching, :upgrading, :own_wild, :last_grass, :foes0, :swap_to, :big

    def on?; return ENV["RB_REAL"] == "1"; end

    # a battle that stops producing lines (or messages) for RB_HANG s (40) is stuck: its backtrace goes to Captures/real_hang_<n>.txt and
    # the battle is abandoned (recorded as a hang), so one bad interaction doesn't cost the run
    def beat; @beat = Time.now; end
    def watchdog
      return if @dog
      main = Thread.current
      @dog = Thread.new do
        loop do
          sleep 5
          next if !@in_fight || !@beat || Time.now - @beat < HANG
          File.write(File.join(OUT, "real_hang_#{@n}.txt"), (main.backtrace || []).first(80).join("\n")) rescue nil
          @beat = Time.now
          main.raise(RuntimeError, "RealRun: battle hung")
        end
      end
    end

    def note(kind, h = {})
      Dir.mkdir(OUT) rescue nil
      row = { :n => (@n += 1), :kind => kind, :map => ($game_map.map_id rescue 0),
              :map_name => (pbGetMapNameFromId($game_map.map_id) rescue "?"),
              :badges => ($player.badge_count rescue 0), :cap => (Prismfall::LevelCap.current rescue nil),
              :money => ($player.money rescue 0), :chapter => $game_variables[102] }.merge(h)
      File.open(LOG, "a") { |f| f.puts(JSON.generate(row)) }
      return row
    end

    def party_rows(party = $player.party)
      return party.map { |pk| [pk.species.to_s, pk.level, pk.hp, pk.totalhp, pk.moves.map { |m| m.id.to_s }] }
    end

    def party_text
      return $player.party.map { |pk| "#{pk.speciesName} #{pk.level}" }.join(", ")
    end

    def interlude?; return (pf_interlude? rescue false); end

    #--- a stronger species met in the grass: caught, and the weakest of the six goes to the PC ----------------------
    def bst(species); return GameData::Species.get(species).base_stats.values.sum; end
    def ball; return [:ULTRABALL, :GREATBALL, :POKEBALL].find { |b| $bag.has?(b) }; end
    def weakest_index; return $player.party.each_index.min_by { |k| bst($player.party[k].species) }; end

    def upgrade?(species)
      return false if !UPGRADE || !CATCH || interlude? || $player.party.length < 6 || !ball || $player.owned?(species)
      return bst(species) >= bst($player.party[weakest_index].species) + UP_MARGIN
    end

    def swap_in_catch(species)
      found = nil
      $PokemonStorage.maxBoxes.times do |b|
        $PokemonStorage.maxPokemon(b).times do |i|
          pk = $PokemonStorage[b, i]
          found = [b, i, pk] if pk && pk.species == species
        end
      end
      return if !found
      b, i, pk = found
      k = weakest_index
      old = $player.party[k]
      return if bst(pk.species) < bst(old.species) + UP_MARGIN
      $PokemonStorage[b, i] = old
      pk.heal
      $player.party[k] = pk
      note("upgrade", :in => [pk.species, pk.level, bst(pk.species)], :out => [old.species, old.level, bst(old.species)], :party => party_rows)
      DemoRun.log("REAL upgrade: #{pk.species} #{pk.level} joins, #{old.species} #{old.level} to the PC; party #{party_text}")
    end

    #--- the town: the Center and the Mart ---------------------------------------------------------------------------
    def best_potion
      return :HYPERPOTION if $player.badge_count >= 5
      return :SUPERPOTION if $player.badge_count >= 1
      return :POTION
    end

    # Acts II-III: any map with a Pokémon Center's door on it
    def town?(map_id)
      return true if TOWNS.include?(map_id)
      return false if map_id < 200 || map_id != $game_map.map_id
      return $game_map.events.values.any? { |e| e.name =~ /Pok[eé]\s*(mon)?\s*Cent(er|re)|\bPC\s+door\b/i }   # "Ironreach PC Door", "Poke Center door"
    end

    def town
      $player.heal_party
      bought = {}
      buy = proc do |item, want|
        price = GameData::Item.get(item).price
        n = [want - $bag.quantity(item), $player.money / [price, 1].max].min
        next if n <= 0
        $bag.add(item, n); $player.money -= n * price; bought[item] = n
      end
      buy.call(:POKEBALL, 8) if CATCH && $player.party.length < 6
      buy.call(($player.badge_count >= 5) ? :ULTRABALL : :GREATBALL, 6) if CATCH && UPGRADE && $player.party.length >= 6 && $player.money >= 12000
      pot = best_potion
      budget = ($player.money * 0.7).to_i
      n = [[budget / GameData::Item.get(pot).price, 8 - $bag.quantity(pot)].min, 0].max
      if n > 0
        $bag.add(pot, n); $player.money -= n * GameData::Item.get(pot).price; bought[pot] = n
      end
      note("town", :bought => bought, :party => party_rows)
      DemoRun.log("REAL town #{$game_map.map_id}: healed; bought #{bought.inspect}; $#{$player.money}; party #{party_text}")
    end

    # between battles: a potion on anything under half HP
    def patch_up
      return if interlude?
      $player.party.each do |pk|
        next if pk.fainted? || pk.hp * 2 >= pk.totalhp
        item = HEALS.reverse.find { |i| $bag.has?(i) }
        break if !item
        $bag.remove(item)
        pk.hp = [pk.hp + { :POTION => 20, :SUPERPOTION => 60, :HYPERPOTION => 120 }[item], pk.totalhp].min
      end
    end

    # too hurt to go on: back to the last Center (a walk, not a blackout)
    def retreat_if_hurt
      return if interlude? || $player.party.empty?
      able = $player.able_pokemon_count
      hp = $player.party.sum(&:hp).to_f / [$player.party.sum(&:totalhp), 1].max
      return if able * 2 > $player.party.length && hp >= 0.4 && !($player.party.length == 1 && hp < 0.5)
      $player.heal_party
      @retreats = @retreats.to_i + 1
      note("retreat", :party => party_rows)
    end

    # team style: who leads this battle
    def line_up(big = false)
      return if interlude? || $player.party.length < 2
      able = $player.party.reject { |pk| pk.fainted? || pk.egg? }
      return if able.length < 2
      @big = big
      weak = (big || STYLE != "team") ? able.max_by(&:level) : able.min_by(&:level)   # a Leader or a boss: the best leads
      i = $player.party.index(weak)
      $player.party[0], $player.party[i] = $player.party[i], $player.party[0] if i && i > 0
    end

    #--- the first visit to a map: its wild Pokémon and its trainers ------------------------------------------------
    def enc_type(map_id = $game_map.map_id)
      data = GameData::Encounter.get(map_id, $PokemonGlobal.encounter_version) rescue nil
      return nil if !data
      [:Land, :Cave].each do |base|
        t = $PokemonEncounters.find_valid_encounter_type_for_time(base, pbGetTimeNow) rescue nil
        t = base if !t || !data.types[t]
        return t if data.types[t] && !data.types[t].empty?
      end
      return nil
    end

    def wild(map_id, try_catch)
      t = enc_type(map_id)
      return false if !t
      enc = ($PokemonEncounters.choose_wild_pokemon_for_map(map_id, t) rescue nil)
      return false if !enc
      retreat_if_hurt
      @own_wild = true
      @catching = try_catch && CATCH && $player.party.length < 6 && $bag.has?(:POKEBALL) && !$player.owned?(enc[0])
      @upgrading = try_catch && upgrade?(enc[0])
      @catching ||= @upgrading
      full = $player.party.length >= 6
      $PokemonSystem.sendtoboxes = 1 if full          # "send it to a Box" without the menu; swap_in_catch does the swap
      out = WildBattle.start(enc[0], enc[1])
      swap_in_catch(enc[0]) if full && @upgrading && $player.owned?(enc[0])
      return true
    ensure
      @own_wild = false; @catching = false; @upgrading = false
    end

    # what the run remembers goes in the save (a walk resumed from a checkpoint is still one player's game)
    def memo; return ($PokemonGlobal.instance_variable_get(:@rb_real) || $PokemonGlobal.instance_variable_set(:@rb_real, { :seen => {}, :grass => nil })); end
    GRASS_BY_BADGE = { 0 => 528, 1 => 541, 2 => 578, 3 => 580, 4 => 593 }    # only until the save has seen grass of its own

    def visit(map_id)
      return if !on? || memo[:seen][map_id] || interlude? || $player.party.empty?
      return if DemoRun.w_busy?
      memo[:seen][map_id] = true
      town if town?(map_id)
      pick_up(map_id) if KIT
      if enc_type(map_id)
        memo[:grass] = map_id
        WILDS.times { |i| wild(map_id, true); DemoRun.w_settle; patch_up }
      end
      return if !TRAINERS
      $game_map.events.values.sort_by(&:id).each do |e|
        next if e.name !~ /trainer\(\d+\)/i || $game_self_switches[[map_id, e.id, "A"]]      # "Trainer(4)", "Fisherman Gil Trainer(4)"
        next if !e.list || e.list.none? { |c| c.code == 355 && c.parameters[0].to_s.include?("Battle.start") } &&
                           e.list.none? { |c| c.code == 111 && c.parameters[1].to_s.include?("Battle.start") }
        break if $player.able_pokemon_count == 0
        retreat_if_hurt
        e.start
        DemoRun.w_settle(40000)
        patch_up
        break if $game_map.map_id != map_id
      end
    end

    #--- RB_KIT: what the road hands out, held and taught ----------------------------------------------------------
    def kit_rows; return (@kit_rows ||= JSON.parse(File.read(KIT_FILE))["sources"]); end

    def tm_item(move)
      @tm_items ||= begin
        h = {}
        GameData::Item.each { |it| h[it.move] ||= it.id if it.move && it.id.to_s =~ /\ATM\d/ }
        h
      end
      return @tm_items[move.to_sym]
    end

    def pick_up(map_id)
      ch = [$game_variables[102].to_i, 1].max
      got = {}
      picked = (memo[:picked] ||= {})
      kit_rows.each do |r|
        next if !%w[held tm].include?(r["kind"]) || r["ch"] > ch
        next if r["where"].to_s[/\A\d+/].to_i != map_id && r["outside"] != map_id
        next if r["gym"] && r["kind"] == "tm"                       # the Leader's own event gives it
        key = [r["where"], r["id"]]
        next if picked[key]
        item = r["kind"] == "tm" ? tm_item(r["id"]) : r["id"].to_sym
        next if !item || !GameData::Item.exists?(item)
        where = r["where"].to_s
        if where.end_with?("(mart)")
          price = GameData::Item.get(item).price
          next if $bag.has?(item) || price <= 0 || $player.money < price * 3
          $player.money -= price
          n = 1
        elsif where.end_with?("(berry plant)")
          n = 2
        else
          next if r["kind"] == "tm" && !where.end_with?("(item ball)") && $bag.has?(item)   # a story gift already given
          n = [[r["n"].to_i, 1].max, 9].min
        end
        picked[key] = true
        $bag.add(item, n)
        got[item] = got[item].to_i + n
      end
      return if got.empty?
      note("kit", :got => got.transform_keys(&:to_s))
      DemoRun.log("REAL kit #{map_id}: #{got.map { |k, v| "#{k} x#{v}" }.join(', ')}")
    end

    def kit_item_for(pk)
      status = pk.moves.any? { |m| GameData::Move.get(m.id).category == 2 }
      phys = pk.attack >= pk.spatk
      KIT_ORDER.each do |it|
        next if !$bag.has?(it)
        next if it == :ASSAULTVEST && status
        next if (it == :CHOICEBAND || it == :CHOICESPECS) && (status || (it == :CHOICEBAND) != phys)
        return it
      end
      stab = pk.moves.map { |m| GameData::Move.get(m.id) }.select { |d| d.category != 2 && pk.types.include?(d.type) }.max_by(&:power)
      return KIT_BOOST[stab.type] if stab && KIT_BOOST[stab.type] && $bag.has?(KIT_BOOST[stab.type])
      return :SHELLBELL if $bag.has?(:SHELLBELL)
      return KIT_BERRIES.find { |b| $bag.has?(b) }
    end

    def equip!
      return if !KIT || interlude?
      team = $player.party.reject(&:egg?).sort_by { |pk| -pk.level }
      tms = $bag.pockets.flatten(1).map { |it, _q| it }.select { |it| GameData::Item.exists?(it) && GameData::Item.get(it).is_machine? }
      tms.uniq.each do |tm|                                                  # TMs: the strongest member it helps
        mv = GameData::Item.get(tm).move
        d = mv && GameData::Move.try_get(mv)
        next if !d || d.category == 2 || d.power.to_i <= 1
        next if GameData::Item.get(tm).is_HM?
        used_up = GameData::Item.get(tm).consumed_after_use?
        team.each do |pk|
          next if !pk.compatible_with_move?(d.id) || pk.hasMove?(d.id)
          next if pk.numMoves >= 4 && forget_index(pk, d.id) < 0
          if pk.numMoves < 4 then pk.learn_move(d.id) else pk.moves[forget_index(pk, d.id)] = Pokemon::Move.new(d.id) end
          note("kit_tm", :tm => tm.to_s, :to => pk.species.to_s)
          if used_up
            $bag.remove(tm)
            break
          end
        end
      end
      team.each do |pk|
        next if pk.item_id
        it = kit_item_for(pk) or next
        $bag.remove(it)
        pk.item = it
      end
    end

    #--- one battle, as many times as it takes ---------------------------------------------------------------------
    def title(mod, args)
      flat = args.flatten
      return "wild " + flat.select { |a| a.is_a?(Symbol) || a.is_a?(Integer) }.each_slice(2).map { |s, l| "#{s} #{l}" }.join(" + ") if mod == WildBattle
      staged = flat.select { |a| a.is_a?(NPCTrainer) }           # a fight in stages hands the battle its own trainers
      return staged.map { |t| "#{t.trainer_type}/#{t.name}/stage:#{(Prismfall::RivalMemory.stage rescue nil) || t.party.length}" }.join(" + ") if !staged.empty?
      return flat.select { |a| a.is_a?(Symbol) || a.is_a?(String) || a.is_a?(Integer) }.join("/")
    end

    def blackout_money
      top = $player.party.map(&:level).max || 1
      lost = Prismfall.blackout_fee(top)             # the game's own rule (Core 054)
      $player.money -= lost
      return lost
    end

    def grind
      @last_grass = memo[:grass] || GRASS_BY_BADGE[[$player.badge_count, 4].min]
      return 0 if !@last_grass
      cap = (Prismfall::LevelCap.current rescue 100)
      n = 0
      GRIND.times do
        break if $player.party.all? { |pk| pk.level >= cap }
        $player.heal_party if $player.able_pokemon_count == 0 || $player.party.first.fainted?
        break if !wild(@last_grass, true)
        n += 1
      end
      $player.heal_party
      return n
    end

    # RB_SEED_MEMORY=1: a save made before Bosses 123 has no record of the first fight with each rival. For a run that
    # starts late, write the record a real playthrough makes in Chapter 1: the party's starter at level 5 against the
    # rival's first team. A test fixture for the walker only; the game never does this.
    def seed_memory
      @seeded = true
      return if !ENV["RB_SEED_MEMORY"] || !defined?(Prismfall::RivalMemory)
      store = ($PokemonGlobal.pf_first_fights ||= {})
      baby = $player.party.map { |pk| GameData::Species.get(pk.species).get_baby_species }
      starter = baby.find { |sp| [:BULBASAUR, :CHARMANDER, :SQUIRTLE, :ROWLET, :LITTEN, :POPPLIO].include?(sp) } || baby.first
      Prismfall::RivalMemory::RIVALS.each do |type|
        next if store[type]
        name = type.to_s.sub("RIVAL_", "").capitalize
        first = (1..6).map { |v| (pbLoadTrainer(type, name, v) rescue nil) }.compact.min_by { |t| t.party.map(&:level).max }
        next if !first
        store[type] = { :player => [Marshal.dump(Pokemon.new(starter, 5))], :rival => first.party.map { |pk| Marshal.dump(pk) }, :chapter => 1 }
        DemoRun.log("REAL seeded the first fight with #{name}: #{starter} 5 against #{first.party.map { |pk| "#{pk.species} #{pk.level}" }.join(', ')}")
      end
    end

    def fight(mod, args)
      seed_memory if !@seeded
      rules0 = $game_temp.battle_rules.dup
      can_lose0 = !!rules0["canLose"]
      outvar = rules0["outcomeVar"] || 1
      name = title(mod, args)
      own = @own_wild
      if !own && mod == WildBattle && ($game_temp.encounter_type rescue nil)      # a random encounter on the walk itself
        own = true
        @catching = CATCH && $player.party.length < 6 && $bag.has?(:POKEBALL) && !interlude?
      end
      leader = name =~ /LEADER_/
      $player.heal_party if leader && !interlude?          # back to the Center before the Leader
      retreat_if_hurt if !own && !can_lose0 && !$PokemonGlobal.partner
      tries = 0
      outcome = 0
      loop do
        tries += 1
        # a fight in stages hands the battle its own trainer objects: in the game a lost stage ends the event and the
        # next try loads the team afresh; here the same objects are fought again, so they are healed first
        args.flatten.each { |a| a.party.each(&:heal) if a.is_a?(NPCTrainer) }
        $game_temp.battle_rules.clear
        rules0.each { |k, v| $game_temp.battle_rules[k] = v }
        setBattleRule("canLose")
        log = Harness::BattleLog.new("#{name} (map #{$game_map.map_id}, try #{tries})")
        Harness.current_log = log
        before = party_rows
        @battle = nil; @foes0 = []; @swap_to = nil
        equip! if KIT
        gym = (pbGetMapNameFromId($game_map.map_id).to_s =~ /Gym|Playhouse/) ? true : false   # in a gym the best leads
        line_up(!!(leader || gym || name =~ BIG || (mod == WildBattle && !own)))
        hung = false
        begin
          watchdog; beat; @in_fight = true
          outcome = mod.real_start_core(*args)
        rescue RuntimeError => e
          raise if e.message !~ /battle hung/
          hung = true
          log.add("!! HUNG: no line for 40 s; backtrace in real_hang_#{@n}.txt", "")
          $game_temp.clear_battle_rules; $game_temp.in_battle = false
          $player.heal_party
          outcome = 1; $game_variables[outvar] = 1
        ensure
          @in_fight = false
        end
        Harness.current_log = nil
        b = @battle
        foes = @foes0
        name = "wild " + foes.map { |sp, l| "#{sp} #{l}" }.join(" + ") if mod == WildBattle
        pf = log.lines.count { |l| l.include?("xx fainted:") && l.include?("(player)") }
        ff = log.lines.count { |l| l.include?("xx fainted:") && l.include?("(foe)") }
        row = note(own ? "wild" : (mod == WildBattle ? "boss" : "trainer"),
                   :title => name, :try => tries, :outcome => outcome, :turns => (b ? b.turnCount : 0),
                   :before => before, :after => party_rows, :foes => foes, :player_faints => pf, :foe_faints => ff,
                   :can_lose => can_lose0, :partner => !!$PokemonGlobal.partner, :interlude => interlude?,
                   :double => (b ? !b.singleBattle? : false), :field => ((b.field_effect rescue nil)),
                   :errors => log.errors.length, :catch => @catching, :hung => hung)
        keep = hung || !own && (outcome != 1 || leader || name =~ BIG || mod == WildBattle) || !log.errors.empty?
        if keep
          Dir.mkdir(LOGDIR) rescue nil
          File.write(File.join(LOGDIR, format("%03d_%s_try%d.txt", row[:n], name.gsub(/[^A-Za-z0-9]+/, "_")[0, 50], tries)), log.text)
        end
        DemoRun.log("REAL HUNG #{name}: abandoned and passed") if hung
        res = { 1 => "WON", 2 => "LOST", 3 => "fled", 4 => "CAUGHT", 5 => "draw" }[outcome] || outcome.to_s
        DemoRun.log("REAL #{res} #{name} try #{tries} turns #{row[:turns]} faints #{pf}/#{before.length} | party #{party_text} | foes #{foes.map { |s, l| "#{s} #{l}" }.join(', ')}")
        break if [1, 3, 4].include?(outcome)
        if can_lose0 && !own                               # a fight that is offered again after a loss (Core 058, Bosses 122)
          @lost_again ||= Hash.new(0)
          if (@lost_again[name] += 1) >= TRIES
            note("wall", :title => name, :tries => @lost_again[name])
            DemoRun.log("REAL WALL #{name}: lost #{@lost_again[name]} times; passed so the rest can be measured")
            @lost_again[name] = 0
            $player.heal_party
            outcome = 1
            $game_variables[outvar] = 1
            break
          end
        end
        break if can_lose0 || own                          # the story goes on after this loss / a wild Pokémon: the Center
        lost = blackout_money
        if tries >= TRIES
          note("wall", :title => name, :tries => tries)
          DemoRun.log("REAL WALL #{name}: lost #{tries} times; passed so the rest can be measured")
          $player.heal_party
          outcome = 1
          $game_variables[outvar] = 1
          break
        end
        g = grind
        note("retry", :title => name, :lost_money => lost, :grind_battles => g, :party => party_rows)
        DemoRun.log("REAL retry #{name}: blackout -$#{lost}, #{g} grind battles; party #{party_text}")
      end
      if own && [2, 5].include?(outcome)
        blackout_money
        $player.heal_party
      end
      @catching = false if !@own_wild
      patch_up if own && !@own_wild
      return outcome
    end

    # which move goes when a fifth is offered (index, or -1 to pass)
    def move_score(id, pkmn)
      m = GameData::Move.get(id)
      return 35 if m.category == 2
      pw = (m.power <= 1) ? 60 : m.power
      pw *= 1.5 if pkmn.types.include?(m.type)
      pw *= [(m.accuracy == 0 ? 100 : m.accuracy), 100].min / 100.0
      return pw
    end

    def forget_index(pkmn, new_move)
      scores = pkmn.moves.map { |m| move_score(m.id, pkmn) }
      i = scores.index(scores.min)
      return (move_score(new_move, pkmn) > scores[i]) ? i : -1
    end
  end
end

if RealRun.on?
  File.delete(RealRun::LOG) if File.exist?(RealRun::LOG) && ENV["ACT1_FROM"].to_s.empty?

  EventHandlers.add(:on_start_battle, :real_run_exp_all, proc { $player.has_exp_all = true if RealRun::EXPALL })

  class Player < Trainer
    def skill_level; return RealRun::SKILL; end
  end

  # a message after the battle (an evolution's, a move learned) is a sign of life too: on a loaded machine an evolution
  # scene can take longer than the watchdog's wait, and a raise in the middle of its message left the game stuck
  alias rr_pbMessageDisplay pbMessageDisplay unless defined?(rr_pbMessageDisplay)
  def pbMessageDisplay(*args, &block)
    RealRun.beat
    return rr_pbMessageDisplay(*args, &block)
  end

  # no transition to draw: the battle has no visuals
  def pbBattleAnimation(*_args)
    yield if block_given?
  end

  [TrainerBattle, WildBattle].each do |mod|
    class << mod
      alias real_start_core start_core unless method_defined?(:real_start_core)
      def start_core(*args); return RealRun.fight(self, args); end
    end
  end

  module BattleCreationHelperMethods
    class << self
      alias real_prepare_battle prepare_battle unless method_defined?(:real_prepare_battle)
      def prepare_battle(battle)
        real_prepare_battle(battle)
        battle.controlPlayer = true
        RealRun.battle = battle
        RealRun.foes0 = battle.pbParty(1).compact.map { |pk| [pk.species.to_s, pk.level] }
        if battle.ally_items && !RealRun.interlude?
          mine = []
          RealRun::HEALS.reverse_each { |i| [$bag.quantity(i), 3 - mine.length].min.times { mine << i } }
          battle.ally_items[0] = mine
        end
      end
    end
  end

  class Battle
    alias real_pbConsumeItemInBag pbConsumeItemInBag unless method_defined?(:real_pbConsumeItemInBag)
    def pbConsumeItemInBag(item, idxBattler)
      if pbOwnedByPlayer?(idxBattler) && @ally_items && @ally_items[0] && (i = @ally_items[0].index(item))
        @ally_items[0].delete_at(i)
      end
      real_pbConsumeItemInBag(item, idxBattler)
    end
  end

  # The engine AI plays the player's side, and its "should I switch out?" is not how a person plays: a confused lead is
  # swapped out and back turn after turn (Ruin Maniac Lucan's Shedinja beat six Pokemon at full health that way, 43
  # turns, with Bite and Night Slash unused on the bench). From 2026-12-18 the player's side stays in and attacks; it
  # still switches when every move it has is useless (the AI's own "terrible moves" switch), and on turn one in the
  # team style below. RB_SWITCHY=1 gives the old behaviour (Act I's report of 12-16 was measured with it).
  class Battle::AI
    alias real_pbChooseToSwitchOut pbChooseToSwitchOut unless method_defined?(:real_pbChooseToSwitchOut)
    def pbChooseToSwitchOut(terrible_moves = false)
      if !terrible_moves && ENV["RB_SWITCHY"] != "1" && @user && !@battle.opposes?(@user.index) && @battle.pbOwnedByPlayer?(@user.index)
        return false
      end
      return real_pbChooseToSwitchOut(terrible_moves)
    end

    alias real_pbDefaultChooseEnemyCommand pbDefaultChooseEnemyCommand unless method_defined?(:real_pbDefaultChooseEnemyCommand)
    def pbDefaultChooseEnemyCommand(idxBattler)
      ball = RealRun.upgrading ? RealRun.ball : :POKEBALL
      if RealRun.catching && @battle.wildBattle? && !@battle.opposes?(idxBattler) && ball && $bag.has?(ball) &&
         (@battle.turnCount >= 1 || RealRun.upgrading)             # an upgrade is not hit first: at these levels one hit is the knock-out
        foe = @battle.allOtherSideBattlers(idxBattler).first
        if foe && !foe.fainted?
          @battle.pbRegisterItem(idxBattler, ball, foe.index)
          return
        end
      end
      # team style, turn one: the out-levelled lead goes back for the strongest (both were in the fight: both earn)
      if RealRun::STYLE == "team" && !RealRun.big && @battle.turnCount == 0 && !@battle.opposes?(idxBattler) && @battle.pbOwnedByPlayer?(idxBattler) &&
         !RealRun.interlude? && @battle.singleBattle?
        me = @battle.battlers[idxBattler]
        foe = @battle.allOtherSideBattlers(idxBattler).first
        party = @battle.pbParty(0)
        best = party.each_index.select { |i| party[i] && party[i].able? && i != me.pokemonIndex && @battle.pbCanSwitchIn?(idxBattler, i) }
                    .max_by { |i| party[i].level }
        if foe && best && party[best].level > me.level && foe.level > me.level + 1 && @battle.pbCanSwitchOut?(idxBattler)
          return if @battle.pbRegisterSwitch(idxBattler, best)
        end
      end
      real_pbDefaultChooseEnemyCommand(idxBattler)
    end
  end

  class Harness::LogScene
    alias real_pbDisplayMessage pbDisplayMessage unless method_defined?(:real_pbDisplayMessage)
    def pbDisplayMessage(msg, brief = false); RealRun.beat; real_pbDisplayMessage(msg, brief); end
    alias pbDisplay pbDisplayMessage
    alias real_pbBeginCommandPhase pbBeginCommandPhase unless method_defined?(:real_pbBeginCommandPhase)
    def pbBeginCommandPhase; RealRun.beat; real_pbBeginCommandPhase; end
    def pbForgetMove(pkmn, new_move); return RealRun.forget_index(pkmn, new_move); end
    # the engine's timed waits (an ability splash's one second) run on the walker's virtual clock: a frame a call
    def pbUpdate(_cw = nil)
      DemoRun.instance_variable_set(:@frame, DemoRun.instance_variable_get(:@frame).to_i + 1) if DemoRun.virtual_clock
    end
    def pbNameEntry(*_a); return ""; end
  end

  # level-up moves outside battle (an evolution's)
  alias real_pbForgetMove pbForgetMove unless defined?(real_pbForgetMove)
  def pbForgetMove(pkmn, new_move); return RealRun.forget_index(pkmn, new_move); end

  class << DemoRun
    alias real_w_go w_go unless method_defined?(:real_w_go)
    def w_go(*chain)
      chain.each do |to|
        real_w_go(to)
        RealRun.visit($game_map.map_id)
      end
    end
  end
end
