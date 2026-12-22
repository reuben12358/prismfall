#===============================================================================
# The Concordance Spire's pool, from the game's own trainers (Claude, 2026-12-22)
#   PRISM_RUN_DIR=<private run copy> ruby tools/facility/gen_spire_pool.rb [--write]
#
# The Spire's challengers (plugins/Prismfall Core/064_Spire.rb) field sets the game's own trainers already use: every
# Pokemon on a trainer at Lv 70 or higher that holds an item and knows four moves, once per distinct set (species,
# form, item, ability, nature, moves). Legendary, Mythical and Ultra Beast Pokemon are left out (the Spire's rule, for
# both sides). Each set's tier, the band the streak climbs through: its species' base stat total (TIER_BST), one up
# from a Hard team or at Lv 95+, one down from a Casual team or below Lv 80.
# Its EVs: the trainer's own if it gave them, else 252 / 252 / 4 by its nature and moves (spread_for).
#
# The challengers themselves: every trainer class that isn't a story character or villain (STORY_TYPES,
# NOT_CHALLENGERS, and a class with one name is a character), with the names the game gives it, and the types its own
# teams use (a challenger brings sets of those types when it can).
#
# --write writes plugins/Prismfall Core/065_SpirePool.rb; without it, prints the counts.
#===============================================================================
load File.join(__dir__, "..", "harness", "boot.rb")
ROOT = File.expand_path("../..", __dir__)
OUT = File.join(ROOT, "plugins", "Prismfall Core", "065_SpirePool.rb")

BANNED_FLAGS = %w[Legendary Mythical UltraBeast].freeze
STORY_TYPES = /\A(LEADER_|RIVAL_|CHAMPION_|DIRECTOR_|CAPTAIN_|FESTIVAL_|ARCEUS|ELITE|ADMIN|BOSS|DOCTOR_|FIXER_|
                  PROFESSOR|POKEMONTRAINER|PLAYER|PARTNER|KESTREL|VALEN|DAMIEN|DOMINAR|SOVEREIGN|.*_OFFICER\z|.*_MARSHAL)/x
TIER_BST = [[1, 0, 484], [2, 485, 499], [3, 500, 524], [4, 525, 579], [5, 580, 9999]].freeze   # about a fifth each

MAIN_STATS = %i[HP ATTACK DEFENSE SPECIAL_ATTACK SPECIAL_DEFENSE SPEED].freeze
def tier_of(bst); TIER_BST.find { |_t, lo, hi| bst.between?(lo, hi) }[0]; end

PHYS_NATURES = %i[LONELY BRAVE ADAMANT NAUGHTY JOLLY HASTY IMPISH CAREFUL].freeze
SPEC_NATURES = %i[MODEST MILD QUIET RASH TIMID NAIVE BOLD CALM].freeze
BULK_NATURES = { :BOLD => :DEFENSE, :IMPISH => :DEFENSE, :RELAXED => :DEFENSE, :LAX => :DEFENSE,
                 :CALM => :SPECIAL_DEFENSE, :CAREFUL => :SPECIAL_DEFENSE, :SASSY => :SPECIAL_DEFENSE,
                 :GENTLE => :SPECIAL_DEFENSE }.freeze

def spread_for(sp, nature, moves)
  phys = moves.count { |m| GameData::Move.get(m).category == 0 }
  spec = moves.count { |m| GameData::Move.get(m).category == 1 }
  atk = if PHYS_NATURES.include?(nature) && !SPEC_NATURES.include?(nature) then :ATTACK
        elsif SPEC_NATURES.include?(nature) && !PHYS_NATURES.include?(nature) then :SPECIAL_ATTACK
        elsif phys != spec then (phys > spec ? :ATTACK : :SPECIAL_ATTACK)
        else (sp.base_stats[:ATTACK] >= sp.base_stats[:SPECIAL_ATTACK] ? :ATTACK : :SPECIAL_ATTACK)
        end
  ev = Hash[MAIN_STATS.map { |s| [s, 0] }]
  if BULK_NATURES[nature]
    ev[:HP] = 252; ev[BULK_NATURES[nature]] = 252; ev[atk] = 4
  else
    ev[atk] = 252; ev[:SPEED] = 252; ev[:HP] = 4
  end
  ev
end

sets = {}
challengers = Hash.new { |h, k| h[k] = { :names => [], :types => Hash.new(0) } }
GameData::Trainer.each do |t|
  story = t.trainer_type.to_s =~ STORY_TYPES
  t.pokemon.each do |pk|
    sp = GameData::Species.get_species_form(pk[:species], pk[:form].to_i) rescue nil
    next if !sp
    challengers[t.trainer_type][:types][sp.types[0]] += 1 if !story
    next if pk[:level].to_i < 70 || !pk[:item] || !pk[:moves] || pk[:moves].compact.length < 4
    next if (sp.flags & BANNED_FLAGS).any?
    moves = pk[:moves].compact.first(4)
    nature = pk[:nature] || :HARDY
    key = [sp.species, sp.form, pk[:item], pk[:ability], nature, moves.sort]
    next if sets[key]
    ev = pk[:ev] ? Hash[MAIN_STATS.map { |s| [s, pk[:ev][s].to_i] }] : nil
    ev = spread_for(sp, nature, moves) if !ev || ev.values.sum == 0
    # its tier: the species' base stat total, one up for a set from a Hard team or a Lv 95+ one, one down for a
    # Casual team's or one below Lv 80 (a Lilligant with Quiver Dance from a Warden's Hard team is no first-battle set)
    q = 0
    q += 1 if (t.version >= 100 && t.version < 200) || pk[:level].to_i >= 95
    q -= 1 if t.version >= 200 || pk[:level].to_i < 80
    sets[key] = { :species => sp.species, :form => sp.form, :item => pk[:item], :ability => pk[:ability],
                  :nature => nature, :moves => moves, :ev => ev, :types => sp.types.uniq,
                  :tier => [[tier_of(sp.base_stat_total) + q, 1].max, 5].min,
                  :from => "#{t.trainer_type} #{t.real_name} #{t.version}" }
  end
  next if story || t.version != 0
  challengers[t.trainer_type][:names] << t.real_name if !challengers[t.trainer_type][:names].include?(t.real_name)
end
# a class of one name is a character (Zara, the Sump Baron); the Hollow and the Meridian are the story's villains
NOT_CHALLENGERS = /\A(HOLLOW_|MERIDIAN_|DIRECTORATE|CHAMPION|GILDED_|GILDER_|REFLECTION|RIVAL|TRIO_KEEPER|NINJA_CHIEF|PUNK_|SUMP_|OCTAVE_VESPER)/
challengers.select! { |k, v| v[:names].length >= 2 && !v[:types].empty? && k.to_s !~ NOT_CHALLENGERS }
list = sets.values.sort_by { |s| [s[:tier], s[:species].to_s, s[:form], s[:from]] }
by_tier = list.group_by { |s| s[:tier] }.transform_values(&:size)
puts "sets: #{list.size} (by tier: #{by_tier.sort.to_h}); challenger types: #{challengers.size} " \
     "(#{challengers.values.sum { |v| v[:names].size }} names)"

if ARGV.include?("--write")
  ev_s = lambda { |ev| "{ " + ev.map { |k, v| ":#{k} => #{v}" }.join(", ") + " }" }
  o = []
  o << "#==============================================================================="
  o << "# The Concordance Spire's pool (generated by tools/facility/gen_spire_pool.rb; do not edit by hand)"
  o << "# SETS: #{list.size} sets the game's own trainers use at Lv 70+ (item, four moves), by tier #{by_tier.sort.to_h}."
  o << "# CHALLENGERS: the trainer types that aren't story characters, their names and the types their teams use."
  o << "#==============================================================================="
  o << "module Prismfall"
  o << "  module Spire"
  o << "    SETS = ["
  list.each do |s|
    o << "      { :species => :#{s[:species]}, :form => #{s[:form]}, :item => :#{s[:item]}, :ability => #{s[:ability] ? ":#{s[:ability]}" : 'nil'}, " \
         ":nature => :#{s[:nature]}, :moves => [#{s[:moves].map { |m| ":#{m}" }.join(', ')}], :ev => #{ev_s.call(s[:ev])}, " \
         ":types => [#{s[:types].map { |t| ":#{t}" }.join(', ')}], :tier => #{s[:tier]}, :from => #{s[:from].inspect} },"
  end
  o << "    ].freeze"
  o << "    CHALLENGERS = {"
  challengers.sort_by { |k, _v| k.to_s }.each do |type, v|
    tops = v[:types].sort_by { |_t, n| -n }.first(3).map { |t, _n| ":#{t}" }.join(', ')
    o << "      :#{type} => { :names => #{v[:names].first(12).inspect}, :types => [#{tops}] },"
  end
  o << "    }.freeze"
  o << "  end"
  o << "end"
  File.write(OUT, o.join("\n") + "\n")
  puts "wrote #{OUT.sub(ROOT + '/', '')} (#{File.size(OUT)} bytes)"
end
