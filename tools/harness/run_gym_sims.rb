#===============================================================================
# Prismfall gym simulations with ONLY what the player can have (Reuben, 2026-12-14: "using ONLY the pokemon available
# to you in the availability listed above, run simulations to see whether the teams would make them or not").
#   PRISM_RUN_DIR=<run dir> PRISM_COMPILE=1 ruby tools/harness/run_gym_sims.rb
# Real Essentials v21.1 battle code + Prismfall plugins (fields, bosses, Megas, Z-moves), AI on both sides, Standard.
#
# The challenger's pool for Gym n is every row of design/pokemon_by_badge.csv whose stage comes before Gym n
# (tools/availability/stages.py), minus legendaries and the other 26 starters' lines, minus anything whose strength band
# (design/pokemon_strength.csv: Smogon's peak tier since Gen 4) isn't allowed yet: D from Act I, C from Act II, B Act
# III, A Act IV, S Act V. A Pokemon whose evolution is banded too high stays unevolved. Plus one of the 27 starters
# (exempt from the floors, evolved by level), picked by seed.
# The teams are round 4's (tools/harness/winrates_r4.rb, WR4.party) with this pool in place of its catch list:
#   TYPICAL   the starter at the cap plus catches drawn by (final BST / 450)^4 with a penalty for a type already on the
#             team, cap - 0..2, random natures, IVs 5-25, EVs from battling, the best attacks over level-up moves and the
#             main-path TMs out by then, berries / boosters / a Leftovers or Life Orb by badges, a Mega 6 in 10 times
#             when a stone is out and the Ring is in hand
#   PREPARED  the starter plus five of the six best answers to that Warden's actual team (both ways, field-weighted),
#             all at the cap, IVs 20-31, EVs, moves chosen against that team with every TM out, role items, one Mega
#             and one Z-crystal once the Ring is in hand
# Six Pokemon from Gym 1 on, as BALANCE.md section 9 (PRISM_SMALL_EARLY=1: 3 at Gym 1, 4 at Gym 2, 5 at Gyms 3-4).
# Standard; WR4's healing items in the Bag.
#   PRISM_GYMS=1,2,3   PRISM_SEEDS=12   PRISM_STYLES=TYPICAL,PREPARED   PRISM_FLOORS=0 (no band floors: the baseline)
#   PRISM_DESIGN_DIR=dir (pokemon_by_badge.csv and pokemon_strength.csv from there, e.g. git show 99a10d0:design/...)
#   PRISM_SHOW_TEAMS=2 (print the first N teams per gym)
# Writes docs/GYM_SIMS.md (or PRISM_OUT/GYM_SIMS.md) and gym_sims.json.
#===============================================================================
require "json"
require "csv"
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
load File.join(HARNESS_DIR, "winrates_r4.rb")

ROOT = File.expand_path("../..", HARNESS_DIR)
OUT_DIR = ENV["PRISM_OUT"] || File.join(ROOT, "docs")
FileUtils.mkdir_p(OUT_DIR)
GYMS_RUN = (ENV["PRISM_GYMS"] || (1..18).to_a.join(",")).split(",").map(&:to_i)
SEEDS = (ENV["PRISM_SEEDS"] || "12").to_i
STYLES = (ENV["PRISM_STYLES"] || "TYPICAL,PREPARED").split(",").map { |s| s.strip.upcase.to_sym }
FLOORS_ON = ENV["PRISM_FLOORS"] != "0"
SHOW = (ENV["PRISM_SHOW_TEAMS"] || "0").to_i

class Player < Trainer
  def skill_level; 100; end
end
# The challenger spends the healing items it carries (battle.ally_items[0], mirrored in $bag), as in run_winrates.rb.
class Battle
  alias __gymsims__pbConsumeItemInBag pbConsumeItemInBag unless method_defined?(:__gymsims__pbConsumeItemInBag)
  def pbConsumeItemInBag(item, idxBattler)
    if pbOwnedByPlayer?(idxBattler) && @ally_items && @ally_items[0]
      i = @ally_items[0].index(item)
      @ally_items[0].delete_at(i) if i
      $bag.add(item) if !$bag.has?(item)
    end
    __gymsims__pbConsumeItemInBag(item, idxBattler)
  end
end

module Harness
  def self.set_badges(count)
    $player.badges = Array.new([$player.badges.length, 18].max) { |i| i < count }
  end
end

module GymSims
  # tools/availability/stages.py, in Ruby
  def self.next_gym(seg)   # a segment is the badges held there (2026-12-14: Dorian is Gym 1 again, Kaito Gym 8)
    return 20 if seg >= 19
    return 19 if seg >= 18
    seg + 1
  end
  def self.act_of(seg)
    return 6 if seg >= 19
    (seg <= 3) ? 1 : (seg <= 7) ? 2 : (seg <= 11) ? 3 : (seg <= 15) ? 4 : 5
  end
  # the last stretch of the story before Gym n
  def self.last_stage(n)
    (0..18).select { |s| next_gym(s) <= n }.max
  end
  FLOOR_STAGE = { "S" => 16, "A" => 12, "B" => 8, "C" => 4, "D" => 0, "V" => 0 }

  # PRISM_DESIGN_DIR: read the two tables from another folder (the baseline runs on the distribution before the move)
  DESIGN = ENV["PRISM_DESIGN_DIR"] || File.join(ROOT, "design")
  ROWS = CSV.read(File.join(DESIGN, "pokemon_by_badge.csv"), headers: true).map(&:to_h)
  STRENGTH = CSV.read(File.join(DESIGN, "pokemon_strength.csv"), headers: true).map { |r| [r["id"], r] }.to_h
  BAND = STRENGTH.transform_values { |r| r["band"] }
  BY_NAME = ROWS.map { |r| [r["pokemon"], r] }.to_h
  PARENT = ROWS.select { |r| r["how"] == "evolution" }.map { |r| [r["pokemon"], r["where"].sub(/\Afrom /, "").strip] }.to_h
  CHILDREN = Hash.new { |h, k| h[k] = [] }
  PARENT.each { |c, p| CHILDREN[p] << c }
  STARTERS = ROWS.select { |r| r["how"] == "starter" }.map { |r| r["id"].to_sym }.sort

  def self.species_form(id)
    sp, form = id.split("_")
    [sp.to_sym, form.to_i]
  end

  def self.allowed?(row, stage)
    return false if row["legendary"] == "yes" || row["how"] == "starter"
    return false if STRENGTH[row["id"]] && STRENGTH[row["id"]]["starter"] == "yes"   # the other 26 starters' lines
    return false if row["stage"].to_i > stage
    return true if !FLOORS_ON
    band = BAND[row["id"]] || "D"
    FLOOR_STAGE.fetch(band, 0) <= stage
  end

  # pool for Gym n: allowed rows; families: root -> the allowed members, most evolved last
  def self.pool(n)
    st = last_stage(n)
    rows = ROWS.select { |r| allowed?(r, st) }
    names = rows.map { |r| r["pokemon"] }
    roots = names.reject { |nm| PARENT[nm] && names.include?(PARENT[nm]) }
    fams = roots.map do |root|
      line = [root]
      frontier = [root]
      until frontier.empty?
        nxt = frontier.flat_map { |nm| CHILDREN[nm].select { |c| names.include?(c) } }
        line += nxt
        frontier = nxt
      end
      line.map { |nm| BY_NAME[nm] }
    end
    [rows, fams]
  end

  def self.evolve(species, level)
    loop do
      nxt = GameData::Species.get(species).get_evolutions.find do |_sp, method, param|
        GameData::Evolution.get(method).id == :Level && param.to_i <= level
      end
      break if !nxt
      species = nxt[0]
    end
    species
  end

  def self.eff(atk_type, def_types)
    Effectiveness.calculate(atk_type, *def_types).to_f / Effectiveness::NORMAL_EFFECTIVE_MULTIPLIER
  end

  # the move list a player would keep: by score, three attacks and the best other move
  def self.moves_for(pk, level, foe_types = nil)
    learned = pk.species_data.moves.select { |lv, _m| lv <= level }.map { |_lv, m| m }.uniq.reverse
    score = lambda do |m|
      mv = GameData::Move.get(m)
      next 0 if mv.power.to_i <= 1
      s = mv.power * (pk.types.include?(mv.type) ? 1.5 : 1.0) * ((mv.accuracy.to_i == 0) ? 100 : mv.accuracy) / 100.0
      s *= foe_types.sum { |ft| eff(mv.type, ft) } / foe_types.size.to_f if foe_types && !foe_types.empty?
      s
    end
    attacks = learned.select { |m| score.call(m) > 0 }.sort_by { |m| -score.call(m) }
    keep = []
    attacks.each { |m| keep << m if keep.size < 3 && keep.none? { |k| GameData::Move.get(k).type == GameData::Move.get(m).type } }
    attacks.each { |m| keep << m if keep.size < 3 && !keep.include?(m) }
    rest = learned.reject { |m| keep.include?(m) || WR4_FILLER.include?(m) }
    keep += rest.first(4 - keep.size)
    keep += (learned - keep).first(4 - keep.size) if keep.size < 4
    keep
  end
  WR4_FILLER = [:GROWL, :LEER, :TAILWHIP, :BABYDOLLEYES, :SANDATTACK, :SMOKESCREEN, :SWEETSCENT, :STRINGSHOT, :SPLASH,
                :HARDEN, :WITHDRAW, :DEFENSECURL, :CHARM, :PLAYNICE, :HELPINGHAND, :FOCUSENERGY, :ODORSLEUTH,
                :CAMOUFLAGE, :SCARYFACE, :SCREECH, :CONFIDE, :COPYCAT, :WORKUP, :TEARFULLOOK, :MIMIC].freeze

  def self.make(id, level, rng, prepared, foe_types, evolve_line: false)
    sp, form = species_form(id)
    sp = evolve(sp, level) if evolve_line
    pk = Pokemon.new(sp, level)
    pk.form = form if form > 0 && !evolve_line
    GameData::Stat.each_main do |s|
      pk.iv[s.id] = prepared ? 20 + rng.rand(12) : 5 + rng.rand(21)
      pk.ev[s.id] = prepared ? 85 : 0
    end
    pk.nature = GameData::Nature.keys.sample(random: rng)
    pk.ability_index = rng.rand(2)
    pk.forget_all_moves
    moves_for(pk, level, prepared ? foe_types : nil).reverse.each { |m| pk.learn_move(m) }
    pk.calc_stats
    pk
  end

  # the Warden's actual team (for PREPARED picks and for the report)
  def self.foe_party(n)
    g = Prismfall.gym(n)
    v = g[:rival_battle] ? Prismfall::Rival.version_for(g[:rival_battle]) : (g[:version] || 0)
    tr = pbLoadTrainer(g[:trainer_type], g[:trainer_name], v) rescue nil
    tr ? tr.party : []
  end

  def self.bst(row)
    sp, form = species_form(row["id"])
    GameData::Species.get_species_form(sp, form).base_stats.values.sum
  end

  def self.matchup(row, foes)
    sp, form = species_form(row["id"])
    d = GameData::Species.get_species_form(sp, form)
    off = foes.sum { |f| d.types.map { |t| eff(t, f.types) }.max }
    dfn = foes.sum { |f| f.types.map { |t| eff(t, d.types) }.max }
    bst = d.base_stats.values.sum
    off - 0.6 * dfn + bst / 120.0
  end

  # the round-4 fight record for Gym n
  def self.fight(n)
    g = Prismfall.gym(n)
    size = ENV["PRISM_SMALL_EARLY"] == "1" ? ({ 1 => 3, 2 => 4, 3 => 5, 4 => 5 }[n] || 6) : 6   # six from Gym 1, as BALANCE.md section 9
    f = WR4.gym(n, n - 1, size)
    f.merge(:double => !!g[:double])
  end

  # what WR4.party draws from: the pool's final allowed members (leaves of each family), weight 10 each
  def self.install_pool(n)
    _rows, fams = pool(n)
    leaves = fams.flat_map do |f|
      names = f.map { |r| r["pokemon"] }
      f.reject { |r| CHILDREN[r["pokemon"]].any? { |c| names.include?(c) } }
    end
    syms = leaves.map { |r| r["id"].to_sym }.select { |sym| GameData::Species.exists?(sym) }
    $gym_sims_pool = syms.map { |sym| [sym, 10.0] }.to_h
  end

  def self.team(n, style, seed)
    rng = Random.new(seed + 7)
    starter = STARTERS[rng.rand(STARTERS.size)]
    f = fight(n)
    party = WR4.party("G#{n}", f, [starter], seed, style == :PREPARED, :STANDARD)
    mega = party.find { |pk| pk.item && GameData::Item.get(pk.item_id).is_mega_stone? }&.species
    [party, starter, mega]
  end
end

# The pool goes in where round 4 reads its catch list; a catch from it is already the most evolved form allowed, so it
# isn't evolved further (the starter, not in the pool, evolves as round 4 evolves it).
module WR4
  class << self
    alias __gymsims__evolve evolve unless method_defined?(:__gymsims__evolve)
    def catch_list(_b, _prepared)
      $gym_sims_pool.dup
    end
    def evolve(sym, level, b, rng)
      return sp_data(sym) if $gym_sims_pool && $gym_sims_pool.key?(sym)
      __gymsims__evolve(sym, level, b, rng)
    end
  end
end
module WR
  STARTERS = {} unless const_defined?(:STARTERS)
end

Harness.new_game_state
RESULTS = []
ERRORS = []
Prismfall::Difficulty.set(:STANDARD)
GYMS_RUN.each do |n|
  g = Prismfall.gym(n)
  rows, fams = GymSims.pool(n)
  GymSims.install_pool(n)
  WR4.instance_variable_set(:@cache, {})
  st = GymSims.last_stage(n)
  STYLES.each do |style|
    runs = (1..SEEDS).map do |s|
      seed = 70_000 + n * 1009 + s * 101 + style.to_s.sum
      party, starter, mega = GymSims.team(n, style, seed)
      Prismfall.record_starter(starter)
      Harness.set_badges(n - 1)
      Prismfall::LevelCap.set_override(g[:cap])
      $player.party = party
      bag = WR4::BAG[WR4.bag_for(n - 1)].dup   # Standard's healing items
      $bag.clear if $bag.respond_to?(:clear)
      bag.each { |it| $bag.add(it) }
      $bag.add(:MEGARING) if n - 1 >= PrismfallMega::RING_BADGES
      if s <= SHOW
        puts "  Gym #{n} #{style} s#{s}: " + party.map { |pk| "#{pk.species}#{pk.form > 0 ? "_#{pk.form}" : ''} #{pk.level}#{pk.item_id ? " @#{pk.item_id}" : ''} #{pk.moves.map(&:id).join('/')}" }.join(" | ")
      end
      log = Harness.run_battle("Gym #{n} #{style} seed #{s}", :seed => seed, :setup => proc { |b| b.ally_items = [bag.dup] }) do
        Prismfall.gym_battle(n, :can_lose => true)
      end
      Prismfall::LevelCap.clear_override
      b = log.battle
      foe_left = b ? b.pbParty(1).count { |pk| pk && !pk.fainted? } : nil
      mine_left = b ? b.pbParty(0).count { |pk| pk && !pk.fainted? } : nil
      log.errors.each { |e| ERRORS << e.merge(:name => log.title) }
      if ENV["PRISM_KEEP_LOGS"] == "1" || log.errors.any?
        FileUtils.mkdir_p(File.join(OUT_DIR, "gym_sim_logs"))
        File.write(File.join(OUT_DIR, "gym_sim_logs", "gym#{n}_#{style}_s#{s}.txt"),
                   "LOGIC-TEST OUTPUT (headless harness). Not a game screenshot.\n\n" + log.text)
      end
      { :outcome => log.outcome, :turns => log.turns, :foe_left => foe_left, :mine_left => mine_left, :mega => mega,
        :party => party.map { |pk| "#{pk.species}#{pk.form > 0 ? "_#{pk.form}" : ''} #{pk.level}" } }
    end
    wins = runs.count { |r| r[:outcome] == 1 }
    row = { :gym => n, :warden => g[:trainer_name], :type => g[:type], :field => g[:field], :double => !!g[:double],
            :cap => g[:cap], :stage => st, :act => GymSims.act_of(st), :style => style, :floors => FLOORS_ON,
            :pool => rows.size, :families => fams.size, :runs => runs.size, :wins => wins,
            :avg_turns => (runs.sum { |r| r[:turns].to_i } / runs.size.to_f).round(1),
            :foe_left_on_loss => (l = runs.reject { |r| r[:outcome] == 1 }).empty? ? 0 : (l.sum { |r| r[:foe_left].to_i } / l.size.to_f).round(2),
            :mine_left_on_win => (w = runs.select { |r| r[:outcome] == 1 }).empty? ? 0 : (w.sum { |r| r[:mine_left].to_i } / w.size.to_f).round(2),
            :crashed => runs.count { |r| r[:outcome].nil? }, :megas => runs.count { |r| r[:mega] },
            :teams => runs.first(3).map { |r| r[:party].join(", ") } }
    RESULTS << row
    puts format("Gym %2d %-9s %-8s won %2d/%-2d  pool %3d (%3d families)  %.1f turns  foe left on loss %.2f  mine left on win %.2f%s",
                n, g[:trainer_name], style, wins, runs.size, rows.size, fams.size, row[:avg_turns], row[:foe_left_on_loss],
                row[:mine_left_on_win], row[:crashed] > 0 ? "  CRASHED #{row[:crashed]}" : "")
    $stdout.flush
  end
end

tag = FLOORS_ON ? "" : "_baseline"
File.write(File.join(OUT_DIR, "gym_sims#{tag}.json"), JSON.pretty_generate(RESULTS))
puts "errors: #{ERRORS.size}"
ERRORS.uniq { |e| [e[:class], e[:message]] }.first(6).each { |e| puts "  #{e[:name]}: #{e[:class]}: #{e[:message]} (#{Array(e[:backtrace]).first})" }
