#===============================================================================
# Prismfall - plan the boss wave: new wild boss encounters per chapter (Claude, 2026-12-21)
#   PRISM_RUN_DIR=<private run copy> ruby tools/content/plan_bosses.rb [--write] [--keep]
#   --keep: the wave as registered now (placed and voiced by ID): only the Shedinja rule is applied to its moves
#
# Reuben, 2026-12-21: "as u said, we need both, so do both!" (boss fights per chapter against Rejuvenation's,
# design/benchmarks/boss_fights.json). Part two: new encounters. PLAN below is how many each chapter gets: enough that
# the story's running average of boss fights stays above Rejuvenation's at every chapter, spread so no chapter is bare.
#
# For each slot it picks, from the maps of that chapter (design/maps.json: segment = chapter - 1; dungeons first, then
# routes and Bleed zones) that have wild Pokemon and no boss yet, a fully evolved, non-legendary species from that
# map's own wild table that is not already a boss anywhere, the strongest first (base stat total), at a stage it can be
# at that level. Level: the chapter's cap (Chapter n is walked toward Gym n's cap; 95 from Chapter 19); in Act I,
# where the team is still climbing, the middle of the chapter's climb. Moves: its level-up moves by then and its
# TM / tutor moves (legal on a trainer's Pokemon too), the
# two strongest STAB attacks, the strongest other type, and a set-up or recovery move if it has one. Velmoran species
# are form 1, as in the wild. The break does a thing of the boss's type (weather, terrain, hazards, a stat).
# --write writes plugins/Prismfall Bosses/127_Boss_Wave.rb (the registry) and design/BOSS_WAVE.md (Gemini's brief:
# where each could go). Names, intros and placement are Gemini's.
#===============================================================================
load File.expand_path("../harness/boot.rb", __dir__)
require "json"
ROOT = File.expand_path("../..", __dir__)

# New bosses per chapter: with the story's own (tools/audit/boss_count.rb, 60 on Standard), every chapter's running
# total stays at least two above Rejuvenation's (design/benchmarks/boss_fights.json), so one fight moved or cut
# doesn't put a chapter behind.
PLAN = { 1 => 4, 2 => 3, 3 => 1, 4 => 1, 5 => 1, 6 => 1, 7 => 1, 8 => 1, 9 => 1, 10 => 1, 11 => 1, 12 => 1, 13 => 1,
         14 => 2, 15 => 8, 16 => 5, 17 => 5, 18 => 2, 19 => 4, 20 => 2 }.freeze

maps = JSON.parse(File.read(File.join(ROOT, "design", "maps.json")))["maps"]
# maps that already hold a boss (the boss scan, 2026-12-21) and the gyms
TAKEN = [155, 521, 552, 548, 561, 628, 300, 308, 785, 403, 406, 806, 845, 865, 525, 146, 561, 263, 664, 248, 703, 560,
         528, 460].freeze

# wild species per map, from the game's encounter tables
wild = Hash.new { |h, k| h[k] = [] }
cur = nil
File.readlines(File.join(ROOT, "pbs", "encounters.txt")).each do |l|
  if l =~ /^\[(\d+)(?:,\d+)?\]/
    cur = $1.to_i
  elsif cur && l =~ /^\s*\d+,\s*([A-Z0-9_]+)/
    wild[cur] << $1.to_sym
  end
end

used = Prismfall::Bosses.ids.reject { |id| id.to_s.start_with?("WAVE_C") }.map { |id| Prismfall::Bosses.get(id)[:species] }   # not this wave's own.flat_map { |s| s.is_a?(Hash) ? s.values : [s] }.compact
used += Prismfall::EventMons.ids.map { |i| Prismfall::EventMons.get(i) }.select { |d| d[:kind] == :boss }.map { |d| d[:species] }
used = used.map { |s| s.to_s.to_sym }.uniq

# The furthest it can have evolved by +level+ (a level evolution at its level, any other kind from Lv 35), so a boss is
# never a stage it couldn't be at that level.
LEVEL_EVOS = %i[Level LevelMale LevelFemale LevelDay LevelNight LevelMorning LevelAfternoon LevelEvening LevelNoWeather
                LevelSun LevelRain LevelSnow LevelSandstorm LevelCycling LevelSurfing LevelDiving LevelDarkness
                LevelDarkInParty AttackGreater AtkDefEqual DefenseGreater Silcoon Cascoon Ninjask Shedinja].freeze
def final_forms(sp, level = 100)
  d = GameData::Species.get(sp) rescue nil
  return [] if !d
  evos = (d.get_evolutions(true) rescue []).select do |e|
    LEVEL_EVOS.include?(e[1]) ? (e[2].is_a?(Integer) && e[2] <= level) : level >= 35
  end
  return [sp] if evos.empty?
  evos.map { |e| e[0] }.uniq.flat_map { |e| final_forms(e, level) }.uniq
end

def legendary?(sp)
  d = GameData::Species.get(sp)
  (d.flags & %w[Legendary Mythical UltraBeast Paradox]).any?
end

def bst(sp); d = GameData::Species.get(sp); d.base_stats.values.sum; end

# Act I's team is still climbing to the cap (tools/audit/exp_budget.py: Chapter 1 from 5 to 19, 2 from 21 to 30, 3 from
# 31 to 35, 4 from 36 to 40): its optional bosses sit mid-chapter, as the orchard Heracross (10) and the Ariados (27) do.
ACT1_LEVEL = { 1 => 14, 2 => 27, 3 => 33, 4 => 38 }.freeze
def cap_for(ch); return ACT1_LEVEL[ch] if ACT1_LEVEL[ch]; ch >= 19 ? 95 : Prismfall.gym(ch)[:cap]; end

VELMORA = defined?(Prismfall::VelmoraForms) ? Prismfall::VelmoraForms::SPECIES : []
SETUP = %i[SWORDSDANCE DRAGONDANCE CALMMIND NASTYPLOT BULKUP QUIVERDANCE SHELLSMASH COIL IRONDEFENSE AGILITY
           ROOST RECOVER SLACKOFF MILKDRINK MOONLIGHT MORNINGSUN SYNTHESIS SHOREUP SOFTBOILED WORKUP GROWTH
           HONECLAWS CURSE AMNESIA COTTONGUARD TAILGLOW GEOMANCY VICTORYDANCE].freeze

# attacks a boss shouldn't lean on: two turns, a recharge, a self-KO, a delay, or no use in a boss's hands
AWKWARD = %i[FIRSTIMPRESSION FAKEOUT SKYATTACK SOLARBEAM SOLARBLADE FLY DIG DIVE BOUNCE PHANTOMFORCE SHADOWFORCE RAZORWIND SKULLBASH
             METEORBEAM FREEZESHOCK ICEBURN GEOMANCY HYPERBEAM GIGAIMPACT BLASTBURN HYDROCANNON FRENZYPLANT
             ROCKWRECKER ROAROFTIME PRISMATICLASER ETERNABEAM EXPLOSION SELFDESTRUCT MISTYEXPLOSION FINALGAMBIT
             MEMENTO FUTURESIGHT DOOMDESIRE LASTRESORT FOCUSPUNCH BELCH SNORE UPROAR STRUGGLE SPITUP
             DREAMEATER SYNCHRONOISE FLING NATURALGIFT STEELBEAM MINDBLOWN STEELROLLER ICESPINNER].freeze

# Act I's bosses know their level-up moves only, as the act's other bosses do (the orchard Heracross, the Kilowattrel):
# measured 2026-12-21, a Lv 14 Kricketune or Squawkabilly with TM attacks beat every Chapter 1 team (0 of 24 won).
def moves_for(sp, form, level, tms = true)
  d = GameData::Species.get_species_form(sp, form)
  learn = d.moves.select { |l, _m| l <= level }.map { |_l, m| m }
  learn = (learn + d.tutor_moves).uniq if tms   # TM / tutor: legal on a trainer's Pokemon too
  info = learn.map { |m| GameData::Move.get(m) }.reject { |m| AWKWARD.include?(m.id) }
  dmg = info.select { |m| m.category != 2 && m.power.to_i > 1 && m.accuracy.to_i >= 70 }
  strong = dmg.select { |m| m.power.to_i >= 60 }
  dmg = strong if strong.size >= 2
  phys = d.base_stats[:ATTACK] >= d.base_stats[:SPECIAL_ATTACK]   # the side it hits harder from
  rate = lambda do |m|
    side = ((m.category == 0) == phys) ? 1.0 : 0.6
    m.power.to_i * [m.accuracy.to_i, 100].min / 100.0 * (d.types.include?(m.type) ? 1.5 : 1.0) * side
  end
  stab = dmg.select { |m| d.types.include?(m.type) }.sort_by { |m| -rate.call(m) }
  picks = []
  stab.each { |m| picks << m if picks.none? { |p| p.type == m.type } && picks.size < 2 }   # one per type first
  stab.each { |m| picks << m if picks.size < 2 && !picks.include?(m) && picks.none? { |p| p.type == m.type && p.category == m.category } }
  other = dmg.reject { |m| d.types.include?(m.type) }.sort_by { |m| -rate.call(m) }.first
  picks << other if other
  stup = info.find { |m| SETUP.include?(m.id) }
  picks << stup if stup
  (stab + dmg.sort_by { |m| -rate.call(m) }).each { |m| picks << m if picks.size < 4 && !picks.include?(m) }
  # still short (a low level's few moves): its weaker attacks, then its status moves, the latest learned first
  weak = info.select { |m| m.category != 2 && m.power.to_i > 1 }.sort_by { |m| -rate.call(m) }
  weak.each { |m| picks << m if picks.size < 4 && !picks.include?(m) }
  info.select { |m| m.category == 2 }.reverse.each { |m| picks << m if picks.size < 4 && !picks.include?(m) }
  picks.first(4).map(&:id)
end

def break_for(types)
  t = types.first
  e = { :cure_status => true, :reset_stats => :negative }
  case t
  when :FIRE     then e[:weather] = :Sun
  when :WATER    then e[:weather] = :Rain
  when :ICE      then e[:weather] = :Hail
  when :ROCK, :GROUND then e[:weather] = :Sandstorm
  when :GRASS    then e[:terrain] = :Grassy
  when :ELECTRIC then e[:terrain] = :Electric
  when :PSYCHIC  then e[:terrain] = :Psychic
  when :FAIRY    then e[:terrain] = :Misty
  when :DRAGON, :FIGHTING then e[:stats] = { :ATTACK => 1, :SPEED => 1 }
  when :FLYING, :BUG then e[:stats] = { :SPEED => 1, :SPECIAL_ATTACK => 1 }
  when :STEEL, :NORMAL then e[:stats] = { :DEFENSE => 1, :SPECIAL_DEFENSE => 1 }
  else e[:stats] = { :ATTACK => 1, :SPECIAL_ATTACK => 1 }
  end
  e
end

# An ability that would end the fight or the boss's turn on its own (Emergency Exit and Wimp Out run a wild Pokemon away
# at half HP; Truant skips every other turn; Defeatist halves it at half HP, its second bar): a boss takes another of
# its own, and a species with nothing else is passed over.
BAD_ABILITY = %i[EMERGENCYEXIT WIMPOUT TRUANT DEFEATIST SLOWSTART KLUTZ STALL RUNAWAY ZENMODE].freeze
def boss_ability(sp, form)
  d = GameData::Species.get_species_form(sp, form)
  (d.abilities + d.hidden_abilities).uniq.find { |a| !BAD_ABILITY.include?(a) }
end

# Reuben, 2026-12-19: "every major fight in the game after the availability of shedinja needs to have some way to not
# get cheesed by a shedinja" (tools/harness/run_shedinja.rb: Lv 70 and up). A boss at that level without an answer to
# Wonder Guard trades its weakest move for the best answer it can learn: a hit of a type Shedinja is weak to, else
# damage that isn't a hit (Stealth Rock, Toxic, Will-O-Wisp ...), else a move that takes Wonder Guard away (Gastro
# Acid, Worry Seed, Simple Beam, Entrainment; not Skill Swap, which fails against Wonder Guard). Its other moves stay as they are.
SHED_SE = %i[FIRE FLYING ROCK GHOST DARK].freeze
SHED_INDIRECT = %i[STEALTHROCK TOXIC WILLOWISP SANDSTORM TOXICSPIKES SPIKES LEECHSEED POISONPOWDER PERISHSONG DESTINYBOND].freeze
SHED_PIERCE = %i[MOLDBREAKER TERAVOLT TURBOBLAZE SANDSTREAM].freeze
SHED_ABILITY = %i[GASTROACID WORRYSEED SIMPLEBEAM ENTRAINMENT].freeze   # take Wonder Guard away: the last resort
def shedinja_answer?(moves, ability, types)
  return true if SHED_PIERCE.include?(ability)
  moves.any? do |m|
    md = GameData::Move.get(m)
    SHED_INDIRECT.include?(m) || SHED_ABILITY.include?(m) || %i[SUNSTEELSTRIKE MOONGEISTBEAM PHOTONGEYSER].include?(m) ||
      (m == :CURSE && types.include?(:GHOST)) || (md.category != 2 && md.power.to_i > 1 && SHED_SE.include?(md.type))
  end
end

def with_shedinja_answer(sp, form, level, moves, ability, tms = true)
  d = GameData::Species.get_species_form(sp, form)
  return moves if level < 70 || shedinja_answer?(moves, ability, d.types)
  learn = d.moves.select { |l, _m| l <= level }.map { |_l, m| m }
  learn = (learn + d.tutor_moves).uniq if tms
  learn = (learn + d.egg_moves + (GameData::Species.get(d.get_baby_species).egg_moves rescue [])).uniq if tms   # its egg moves too, for this
  info = learn.map { |m| GameData::Move.get(m) }.reject { |m| AWKWARD.include?(m.id) || moves.include?(m.id) }
  phys = d.base_stats[:ATTACK] >= d.base_stats[:SPECIAL_ATTACK]
  rate = lambda { |m| m.power.to_i * [m.accuracy.to_i, 100].min / 100.0 * (d.types.include?(m.type) ? 1.5 : 1.0) * (((m.category == 0) == phys) ? 1.0 : 0.6) }
  hit = info.select { |m| m.category != 2 && m.power.to_i > 1 && SHED_SE.include?(m.type) }.max_by { |m| rate.call(m) }
  ans = hit || (SHED_INDIRECT + SHED_ABILITY).map { |id| info.find { |m| m.id == id } }.compact.first
  return moves if !ans   # nothing it can learn: run_shedinja reports it
  mds = moves.map { |m| GameData::Move.get(m) }
  stab = mds.select { |m| m.category != 2 && d.types.include?(m.type) }
  out = mds.reject { |m| stab.length == 1 && stab.include?(m) }   # never its only STAB
  weakest = out.min_by { |m| m.category == 2 ? -1 : rate.call(m) }   # a status move first, then the weakest hit
  return moves.map { |m| m == weakest.id ? ans.id : m }
end

slots = []
if ARGV.include?("--keep")
  # The wave as it is (Gemini placed and voiced it by ID): species, level, ability and map kept; only the Shedinja rule
  # applied to its moves
  Prismfall::Bosses.ids.select { |i| i.to_s.start_with?("WAVE_C") }.sort.each do |id|
    b = Prismfall::Bosses.get(id)
    ch = id.to_s[/WAVE_C(\d+)/, 1].to_i
    desc = b[:description].to_s
    mname, mid = desc[/suggested for (.*) \((\d+)\)/, 1], desc[/\((\d+)\)/, 1].to_i
    m = maps.find { |x| x["id"] == mid } || {}
    mname = m["name"] || mname   # the map's own name now, not the one it had when the wave was written
    sp, form = b[:species], b[:form].to_i
    types = GameData::Species.get_species_form(sp, form).types
    slots << { :ch => ch, :map => mid, :map_name => mname, :kind => m["kind"], :field => b[:field], :species => sp,
               :form => form, :level => b[:level], :ability => b[:ability], :types => types,
               :moves => with_shedinja_answer(sp, form, b[:level], b[:moves], b[:ability], ch >= 5), :id_keep => id }
  end
end
PLAN.each do |ch, n|
  break if ARGV.include?("--keep")
  seg = [ch - 1, 18].min   # Chapter 20 is fought on Chapter 19's maps (Crownhaven); segment 19 is the post-game
  cands = maps.select { |m| m["segment"] == seg && %w[dungeon route bleed_zone].include?(m["kind"]) && !TAKEN.include?(m["id"]) && !wild[m["id"]].empty? && !slots.any? { |x| x[:map] == m["id"] } }
  cands = cands.sort_by { |m| [%w[dungeon bleed_zone route].index(m["kind"]), -wild[m["id"]].uniq.size] }
  picked = 0
  cands.each do |m|
    break if picked >= n
    pool = wild[m["id"]].uniq.flat_map { |s| final_forms(s, cap_for(ch)) }.uniq.reject { |s| legendary?(s) || used.include?(s) || !boss_ability(s, VELMORA.include?(s) ? 1 : 0) }
    next if pool.empty?
    sp = pool.max_by { |s| bst(s) }
    form = VELMORA.include?(sp) ? 1 : 0
    lv = cap_for(ch)
    types = GameData::Species.get_species_form(sp, form).types
    slots << { :ch => ch, :map => m["id"], :map_name => m["name"], :kind => m["kind"], :field => m["field"],
               :species => sp, :form => form, :level => lv,
               :moves => with_shedinja_answer(sp, form, lv, moves_for(sp, form, lv, ch >= 5), boss_ability(sp, form), ch >= 5),
               :ability => boss_ability(sp, form), :types => types }
    used << sp
    picked += 1
  end
  STDERR.puts "WARN chapter #{ch}: only #{picked} of #{n} slots found" if picked < n
end

slots.each_with_index do |s, i|
  s[:id] = s[:id_keep] || "WAVE_C%02d_%s" % [s[:ch], s[:species]]
  puts format("SLOT ch%-2d %-28s %-10s %-3d %s | %s (%d) %s", s[:ch], s[:id], s[:species], s[:level], s[:moves].join("/"),
              s[:map_name], s[:map], s[:field])
end

if ARGV.include?("--write")
  act1 = lambda { |ch| ch <= 4 }
  rb = []
  rb << "#==============================================================================="
  rb << "# Prismfall Bosses - 127 The boss wave: new wild boss encounters, by chapter (generated by tools/content/plan_bosses.rb)"
  rb << "#-------------------------------------------------------------------------------"
  rb << "# Reuben, 2026-12-21: \"as u said, we need both, so do both!\" (design/benchmarks/boss_fights.json). Registered here;"
  rb << "# Gemini places each on its map with Prismfall::Bosses.wild_battle(:ID), its name and its lines (design/BOSS_WAVE.md)."
  rb << "# One Pokemon each, so Act I's may have a shield too (Reuben: \"no fights before ending of act 1 needs shields unless"
  rb << "# its a singular boss pokemon\"): two bars on Standard and Hard in every chapter, as the Saltmere Kingler; one on Casual."
  rb << "# Not catchable: each is driven off. Do not edit by hand: change the generator and run it with --write."
  rb << "#"
  rb << "# Their names and lines are Gemini's, in a file of its own loaded after this one (128 or later):"
  rb << "#   Prismfall::Bosses.dress(:WAVE_C05_SANDACONDA, :nickname => \"...\", :intro => [\"...\"], :break_message => \"...\")"
  rb << "# dress takes text only (DRESS_KEYS), so regenerating this file never loses it."
  rb << "#==============================================================================="
  rb << ""
  rb << "module Prismfall"
  rb << "  module Bosses"
  rb << "    DRESS_KEYS = [:name, :nickname, :intro, :break_message, :description].freeze"
  rb << "    def self.dress(id, text)"
  rb << "      raise ArgumentError, \"Unknown boss \#{id.inspect}\" if !exists?(id)"
  rb << "      bad = text.keys - DRESS_KEYS"
  rb << "      raise ArgumentError, \"dress(:\#{id}) takes text only, not \#{bad.inspect}\" if !bad.empty?"
  rb << "      return register(id, get(id).reject { |k, _v| k == :id }.merge(text))"
  rb << "    end"
  rb << "  end"
  rb << "end"
  slots.each do |s|
    bars = "{ :CASUAL => 1, :STANDARD => 2, :HARD => 2 }"   # Act I too: a lone boss Pokemon may have a shield
    mults = if act1.call(s[:ch])   # the Saltmere Kingler's shape: below the cap, so a little more HP
              "{ :CASUAL => { :HP => 1.0 }, :STANDARD => { :HP => 1.1 }, :HARD => { :HP => 1.2, :SPEED => 1.05 } }"
            else
              "{ :CASUAL => { :HP => 0.9 }, :STANDARD => { :HP => 1.0 }, :HARD => { :HP => 1.1, :SPEED => 1.05 } }"
            end
    rb << ""
    rb << "Prismfall::Bosses.register(:#{s[:id]}, {"
    rb << "  :species       => :#{s[:species]},"
    rb << "  :form          => #{s[:form]}," if s[:form] != 0
    rb << "  :level         => #{s[:level]},"
    rb << "  :moves         => [#{s[:moves].map { |m| ":#{m}" }.join(', ')}],"
    rb << "  :ability       => :#{s[:ability]},"
    rb << "  :bars          => #{bars},"
    rb << "  :stat_mults    => #{mults},"
    rb << "  :catch         => false,"
    rb << "  :can_lose      => true,"
    rb << "  :field         => :#{s[:field]}," if s[:field]
    rb << "  :break_message => \"{1} shrugs off the blow!\","
    rb << "  :on_break      => #{break_for(s[:types]).inspect.gsub('=>', ' => ')},"
    rb << "  :description   => \"Boss wave, Chapter #{s[:ch]}: suggested for #{s[:map_name]} (#{s[:map]}); optional, driven off, not catchable\""
    rb << "})"
  end
  File.write(File.join(ROOT, "plugins", "Prismfall Bosses", "127_Boss_Wave.rb"), rb.join("\n") + "\n")
  md = ["# The boss wave: new boss encounters, by chapter (for Gemini)", "",
        "Reuben, 2026-12-21: \"as u said, we need both, so do both!\" Every chapter's running average of boss fights has to",
        "stay above Rejuvenation's (`design/benchmarks/boss_fights.json`). The story's own fights now count where their aces",
        "are bosses (Wardens from Gym 5, the rivals and villains from Act II). These new encounters close the rest.",
        "", "Each boss below is registered (`plugins/Prismfall Bosses/127_Boss_Wave.rb`) and has a test. What's left is yours:",
        "put it on its map with `Prismfall::Bosses.wild_battle(:ID)` on a page a reboot save sees (an `RB ` event), one",
        "time only (a map flag), and give it a name, an intro and a line for its break, in a file of yours loaded after",
        "127 (for example `128_Boss_WaveText.rb`): `Prismfall::Bosses.dress(:ID, :nickname => \"...\", :intro => [\"...\"],",
        "  :break_message => \"...\")`. The map is a suggestion: any map of the same chapter works, and a different species",
        "of the same map's wild table too (tell me, and I'll rebuild it). `tools/audit/boss_count.rb` counts each one as",
        "soon as it is on a built map, in the chapter its map (or its page's chapter condition) puts it.",
        "", "| Ch | ID | Species | Lv | Moves | Suggested map |", "|---|---|---|---|---|---|"]
  slots.each { |s| md << "| #{s[:ch]} | `#{s[:id]}` | #{s[:species]}#{s[:form] != 0 ? ' (Velmoran)' : ''} | #{s[:level]} | #{s[:moves].join(', ')} | #{s[:map]} #{s[:map_name]} (#{s[:kind]}#{s[:field] ? ', ' + s[:field].to_s : ''}) |" }
  File.write(File.join(ROOT, "design", "BOSS_WAVE.md"), md.join("\n") + "\n")
  puts "wrote #{slots.size} bosses"
end
