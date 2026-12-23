#===============================================================================
# What the road's held items and TMs are worth (Claude, 2026-12-23): a fought run's own fights, again, with and without.
#   PRISM_RUN_DIR=<private run dir> PRISM_OUT=<file.json> ruby tools/harness/run_gear_compare.rb <real_battles.jsonl> [...]
#
# A whole run with gear against a whole run without it (design/ACTS45_DIFFICULTY.md, runs G and R) says little: the two
# were days apart and the game changed between them. This takes run G's own record (RB_KIT=1, 020_RealBattles.rb): every
# trainer it met, with the party it had walking in (species, levels, moves). Each fight is fought again on the same
# field, SEEDS times twice, from the same seeds:
#   gear   the items the walker's own rule would have handed out from what it had picked up by then, its TMs kept
#   bare   nothing held; a move a TM taught is swapped for the best level-up move the species has by that level
# Natures are neutral and IVs 15 in both. Partner fights, side stories (someone else's team) and wild bosses are left
# out; so are the memories of a first fight.
# Two more arms ask what does change it (ARMS=cover,side):
#   cover  gear, and each Pokemon knows the four attacks that cover the most types from what it can learn by that level
#          (the walker keeps its four strongest, which is how a Venusaur ends up with four Grass moves)
#   side   cover, with what the side maps, quests, kingdoms and shops hand out by that chapter too, held items and TMs
#          (design/benchmarks/road_kit.json, every source and not only the road's)
#   ARMS=gear,bare   SEEDS=3   ONLY=named|ordinary   PART=0/2 (every second fight, to split the work over two processes)
#===============================================================================
require "json"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
class Player < Trainer
  def skill_level; 100; end
end

module GearCompare
  BEST = %i[LIFEORB LEFTOVERS EXPERTBELT ASSAULTVEST CHOICEBAND CHOICESPECS FOCUSSASH]
  BERRY = %i[SITRUSBERRY LUMBERRY ORANBERRY]
  BOOST = { :NORMAL => :SILKSCARF, :FIRE => :CHARCOAL, :WATER => :MYSTICWATER, :GRASS => :MIRACLESEED,
            :ELECTRIC => :MAGNET, :ICE => :NEVERMELTICE, :FIGHTING => :BLACKBELT, :POISON => :POISONBARB,
            :GROUND => :SOFTSAND, :FLYING => :SHARPBEAK, :PSYCHIC => :TWISTEDSPOON, :BUG => :SILVERPOWDER,
            :ROCK => :HARDSTONE, :GHOST => :SPELLTAG, :DRAGON => :DRAGONFANG, :DARK => :BLACKGLASSES,
            :STEEL => :METALCOAT, :FAIRY => :FAIRYFEATHER }
  module_function

  def boost; return BOOST; end

  def score(id, pk)
    d = GameData::Move.get(id)
    return 0 if d.category == 2
    acc = d.accuracy.to_i == 0 ? 100 : d.accuracy
    return d.power * acc / 100.0 * (pk.types.include?(d.type) ? 1.5 : 1)
  end

  # the walker's rule (kit_item_for), against a bag kept as a Hash
  def pick(pk, bag)
    has = proc { |i| bag[i].to_i > 0 }
    status = pk.moves.any? { |m| GameData::Move.get(m.id).category == 2 }
    phys = pk.attack >= pk.spatk
    BEST.each do |it|
      next if !has.call(it) || (it == :ASSAULTVEST && status)
      next if (it == :CHOICEBAND || it == :CHOICESPECS) && (status || (it == :CHOICEBAND) != phys)
      return it
    end
    stab = pk.moves.map { |m| GameData::Move.get(m.id) }.select { |d| d.category != 2 && pk.types.include?(d.type) }.max_by(&:power)
    return boost[stab.type] if stab && boost[stab.type] && has.call(boost[stab.type])
    return :SHELLBELL if has.call(:SHELLBELL)
    return BERRY.find { |b| has.call(b) }
  end

  def mon(row)
    pk = Pokemon.new(row[0].to_sym, row[1])
    pk.nature = :HARDY
    GameData::Stat.each_main { |s| pk.iv[s.id] = 15; pk.ev[s.id] = 0 }
    pk.ability_index = 0
    pk.moves.clear
    row[4].each { |m| pk.moves << Pokemon::Move.new(m.to_sym) if GameData::Move.exists?(m.to_sym) }
    pk.calc_stats
    pk.heal
    return pk
  end

  # nothing a TM taught: the best level-up move by that level takes its place
  def untaught(pk, taught)
    pk.moves.each_with_index do |m, i|
      next if !taught[[pk.species, m.id]]
      learn = pk.getMoveList.select { |l, _mv| l <= pk.level }.map { |_l, mv| mv }.uniq - pk.moves.map(&:id)
      best = learn.select { |mv| score(mv, pk) > 0 }.max_by { |mv| score(mv, pk) }
      best ? pk.moves[i] = Pokemon::Move.new(best) : pk.moves.delete_at(i)
    end
    return pk
  end

  SLOW = /SkipNextTurn|TwoTurnAttack|UserFaints|UserLosesHalf|FailsIf|MultiTurnAttackConfuse|AttackTwoTurnsLater|OneHitKO/i
  TYPES = %i[NORMAL FIRE WATER GRASS ELECTRIC ICE FIGHTING POISON GROUND FLYING PSYCHIC BUG ROCK GHOST DRAGON DARK STEEL FAIRY]

  # the four attacks that cover the most: each turn the one that adds most to the best hit on each of the 18 types
  def cover!(pk, tms)
    pool = pk.getMoveList.select { |l, _mv| l <= pk.level }.map { |_l, mv| mv } + pk.moves.map(&:id) + tms.select { |mv| pk.compatible_with_move?(mv) }
    pool = pool.uniq.select { |mv| d = GameData::Move.get(mv); d.category != 2 && d.power.to_i > 1 && d.function_code.to_s !~ SLOW }
    hit = pool.to_h do |mv|
      d = GameData::Move.get(mv)
      stat = (d.category == 0 ? pk.attack : pk.spatk) / [pk.attack, pk.spatk].max.to_f
      [mv, TYPES.map { |t| score(mv, pk) * stat * Effectiveness.calculate(d.type, t) / Effectiveness::NORMAL_EFFECTIVE_MULTIPLIER }]
    end
    best, chosen = Array.new(TYPES.length, 0.0), []
    4.times do
      left = pool - chosen                                    # one attack of a type while there is another type to add
      other = left.reject { |m| chosen.any? { |c| GameData::Move.get(c).type == GameData::Move.get(m).type } }
      mv = (other.empty? ? left : other).max_by { |m| hit[m].each_with_index.sum { |v, i| [v - best[i], 0].max } + hit[m].sum / 100 } or break
      chosen << mv
      best = best.each_with_index.map { |b, i| [b, hit[mv][i]].max }
    end
    return if chosen.empty?
    pk.moves.clear
    chosen.each { |mv| pk.moves << Pokemon::Move.new(mv) }
  end

  KIT_ROWS = JSON.parse(File.read(File.expand_path("../../design/benchmarks/road_kit.json", __dir__)))["sources"]

  def side_bag(chapter)
    bag = Hash.new(0)
    KIT_ROWS.each { |r| bag[r["id"].to_sym] += (r["where"].to_s.end_with?("(mart)") ? 1 : [r["n"].to_i, 1].max) if r["kind"] == "held" && r["ch"] <= chapter }
    return bag
  end

  def side_tms(chapter)
    return KIT_ROWS.select { |r| r["kind"] == "tm" && r["ch"] <= chapter }.map { |r| r["id"].to_sym }.uniq.select { |mv| GameData::Move.exists?(mv) }
  end

  # the fights, each with the held items and TMs the walker had by then
  def fights(paths)
    out = []
    bag, held, taught = Hash.new(0), {}, {}
    paths.each do |path|
      File.foreach(path) do |line|
        r = JSON.parse(line)
        case r["kind"]
        when "kit" then r["got"].each { |k, n| bag[k.to_sym] += n }
        when "kit_tm" then taught[[r["to"].to_sym, GameData::Item.get(r["tm"].to_sym).move]] = true
        when "trainer"
          next if r["interlude"]
          party = r["before"].map { |b| mon(b) }
          here = party.map(&:species)
          held.keys.each { |sp| bag[held.delete(sp)] += 1 if !here.include?(sp) }        # benched: its item is free again
          party.sort_by { |pk| -pk.level }.each do |pk|
            next if held[pk.species]
            it = pick(pk, bag) or next
            bag[it] -= 1
            held[pk.species] = it
          end
          if r["try"] == 1 && !r["partner"] && r["title"] !~ /stage:/
            out << { :row => r, :held => held.dup, :taught => taught.dup }
          end
          held.keys.each { |sp| held.delete(sp) if BERRY.include?(held[sp]) }            # a berry is eaten
        end
      end
    end
    return out
  end

  def run(f, arm, seed)
    r = f[:row]
    Harness.set_badges(r["badges"])
    Prismfall::LevelCap.set_override(r["cap"]) if r["cap"]
    $player.party = r["before"].map do |b|
      pk = mon(b)
      untaught(pk, f[:taught]) if arm == :bare
      cover!(pk, arm == :side ? side_tms(r["chapter"]) : f[:taught].keys.map { |_sp, mv| mv }.uniq) if [:cover, :side].include?(arm)
      pk.item = f[:held][pk.species] if [:gear, :cover].include?(arm) && f[:held][pk.species]
      pk
    end
    if arm == :side
      bag = side_bag(r["chapter"])
      $player.party.sort_by { |pk| -pk.level }.each { |pk| it = pick(pk, bag) or next; bag[it] -= 1; pk.item = it }
    end
    if r["title"] =~ BIG_RE then $player.party = $player.party.sort_by { |pk| -pk.level } end
    $bag.clear if $bag.respond_to?(:clear)
    args = r["title"].scan(%r{([A-Z][A-Z0-9_]+)/([^/]+?)(?:/(\d+))?(?=/[A-Z][A-Z0-9_]+/|\z)}).map { |t, n, v| [t.to_sym, n, v.to_i] }
    log = Harness.run_battle("#{r['title']} #{arm} s#{seed}", :seed => seed) {
      setBattleRule("canLose")
      setBattleRule("field", r["field"].to_sym) if r["field"].to_s != ""
      setBattleRule("double") if r["double"]
      TrainerBattle.start(*args.flatten(1))
    }
    Prismfall::LevelCap.clear_override
    return [log.outcome, log.errors.length]
  end
  BIG_RE = /LEADER_|RIVAL_|FIXER_|RADICAL_|COMMANDER_|DOCTOR_|CHAMPION_|DIRECTOR_|CAPTAIN_|ARCEUS_/
end

module Harness
  def self.set_badges(count)
    $player.badges = Array.new([$player.badges.length, 18].max) { |i| i < count }
  end
end

def gear_compare_main
  Harness.new_game_state
  Prismfall::Difficulty.set(:STANDARD)
  seeds = (ENV["SEEDS"] || "3").to_i
  part, of = (ENV["PART"] || "0/1").split("/").map(&:to_i)
  list = GearCompare.fights(ARGV)
  list.select! { |f| (f[:row]["title"] =~ GearCompare::BIG_RE ? "named" : "ordinary") == ENV["ONLY"] } if ENV["ONLY"]
  puts "#{list.length} fights, #{list.count { |f| !f[:held].empty? }} with something held; #{seeds} seeds each, #{ENV["ARMS"] || "gear,bare"}"
  arms = (ENV["ARMS"] || "gear,bare").split(",").map(&:to_sym)
  out = File.open(ENV["PRISM_OUT"] || "gear_compare.jsonl", "a")
  list.each_with_index do |f, i|
    next if i % of != part
    r = f[:row]
    res = {}
    arms.each { |arm| res[arm] = (1..seeds).map { |s| GearCompare.run(f, arm, 7000 + i * 31 + s) } }
    w = res.transform_values { |x| x.count { |o, _e| o == 1 } }
    row = { :i => i, :chapter => r["chapter"], :map => r["map"], :title => r["title"], :named => !!(r["title"] =~ GearCompare::BIG_RE),
            :held => f[:held], :first_try => r["outcome"], :seeds => seeds, :errors => res.values.flatten(1).sum { |_o, e| e } }.merge(w)
    out.puts(JSON.generate(row)); out.flush
    puts format("Ch%-2d %-44s %s of %d%s", r["chapter"], r["title"][0, 44], w.map { |a, n| "#{a} #{n}" }.join("  "), seeds, row[:errors] > 0 ? "  ERRORS #{row[:errors]}" : "")
    puts "   " + $player.party.map { |pk| "#{pk.species}@#{pk.item_id} #{pk.moves.map(&:id).join('/')}" }.join(" | ") if ENV["SHOW"]
  end
end
gear_compare_main
